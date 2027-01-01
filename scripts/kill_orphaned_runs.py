#!/usr/bin/env python3
"""Find and eliminate orphaned computation processes left behind by timed-out
or backgrounded Bash calls.

Recurrence 2027-01-01: three orphans, 38.2 CPU-hours, 8.1 GB of a 30.7 GB machine
pinned, two of them duplicate runs of one script. Each one also held its owning
gatekeeper agent alive long after the review it served had settled (11.4 h and
16.3 h), because a task-notification only fires once an agent has no live
background children.

Why this exists
---------------
`scripts/run_capped.py` kills a child's whole process tree at a cap, but it only
helps a caller that actually uses it. The Bash tool's own timeout does NOT reap
Windows grandchildren: when a backgrounded shell wrapper dies, the python child it
spawned keeps running, holding CPU and memory indefinitely. This script is the
detection-and-elimination net underneath that gap.

Conservative by construction
----------------------------
  * DRY RUN by default. Nothing is killed unless `--apply` is passed.
  * The working directory is the primary evidence: a candidate's resolved `cwd()`
    must be inside this repository. A command line alone cannot tell this repo's
    `scratch/x.py` from another project's, and the 2027-01-01 orphans used
    repo-RELATIVE paths, so cwd is what makes the match trustworthy.
  * When cwd cannot be resolved (AccessDenied), the candidate is reported as
    AMBIGUOUS and is NOT killed unless `--force` is passed.
  * Any process in our own ancestry is excluded, so this can never kill the
    session running it.
  * Shell wrappers are reported but not killed unless `--kill-shells` is passed;
    they idle near 0.01 CPU and killing one could disrupt the harness.
  * `--selftest` spawns REAL processes with cwd inside and outside the repo and
    proves the detector flags the first and spares the second, so a PASS is
    evidence rather than an absence of signal.

Usage
-----
  python scripts/kill_orphaned_runs.py                     # report only
  python scripts/kill_orphaned_runs.py --apply             # kill the eligible set
  python scripts/kill_orphaned_runs.py --apply --kill-shells
  python scripts/kill_orphaned_runs.py --threshold-sec 300
  python scripts/kill_orphaned_runs.py --selftest

Exit codes: 0 clean, or everything eligible was killed; 1 something survived;
2 usage or environment failure.
"""
import argparse
import os
import re
import subprocess
import sys
import time

sys.stdout.reconfigure(errors="backslashreplace")

try:
    import psutil
except ImportError:                                   # pragma: no cover
    print("psutil is required: pip install psutil")
    sys.exit(2)

SHELL_SNAPSHOT_MARKER = ".claude/shell-snapshots"
PYTHON_NAMES = ("python.exe", "pythonw.exe")
SCRIPT_DIR_TOKENS = ("scratch/", "proposals/", "scripts/")


def norm(p):
    return os.path.normcase(os.path.abspath(p)) if p else ""


def under(child, parent):
    """True if child is parent or inside it, compared as normalised absolute paths."""
    if not child or not parent:
        return False
    c, p = norm(child), norm(parent)
    return c == p or c.startswith(p.rstrip(os.sep) + os.sep)


def ancestry(pids, start):
    """Every ancestor PID of start, including start itself."""
    seen, cur = set(), start
    while cur and cur not in seen and cur in pids:
        seen.add(cur)
        cur = pids[cur]
    return seen


def descendants(pids, start):
    kids = {}
    for pid, ppid in pids.items():
        kids.setdefault(ppid, []).append(pid)
    out, stack = set(), [start]
    while stack:
        c = stack.pop()
        for k in kids.get(c, []):
            if k not in out:
                out.add(k)
                stack.append(k)
    return out


def snapshot():
    """{pid: (ppid, name, create_time, cmdline)} for every visible process."""
    out = {}
    for pr in psutil.process_iter(["pid", "ppid", "name", "create_time", "cmdline"]):
        try:
            i = pr.info
            out[i["pid"]] = (i.get("ppid") or 0, (i.get("name") or ""),
                             i.get("create_time") or 0.0, i.get("cmdline") or [])
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            continue
    return out


def resolve_cwd(pid):
    """Best-effort cwd for a PID; None when the OS refuses."""
    try:
        return psutil.Process(pid).cwd()
    except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess, OSError):
        return None


def names_a_script_dir(cmdline):
    low = " ".join(cmdline).lower().replace("\\", "/")
    return any(t in low for t in SCRIPT_DIR_TOKENS)


def classify(repo, threshold_sec, snap=None, now=None):
    """Return (eligible, ambiguous, shells, mine).

    eligible  : old python whose resolved cwd is inside repo, not in our ancestry.
                cwd is the primary evidence. An earlier version also required a
                scratch/|proposals/|scripts/ token in the command line, and the
                selftest caught that as a FALSE NEGATIVE: a `python -c` orphan
                names no script path at all, so the token gate missed a real one.
                The token is now reported as evidence, never used as a gate.
    ambiguous : old python whose cwd the OS refuses to resolve (killed only with --force)
    shells    : stale Claude shell-snapshot wrappers (reported, not killed)
    """
    snap = snap if snap is not None else snapshot()
    now = now if now is not None else time.time()
    ppid_of = {p: v[0] for p, v in snap.items()}
    mine = ancestry(ppid_of, os.getpid())

    eligible, ambiguous, shells = [], [], []
    for pid, (ppid, name, ct, cmd) in snap.items():
        if pid in mine:
            continue
        age = now - ct if ct else None
        if age is None or age < threshold_sec:
            continue
        nl = (name or "").lower()
        if nl in PYTHON_NAMES:
            cwd = resolve_cwd(pid)
            if cwd is None:
                ambiguous.append((pid, age, cmd))
            elif under(cwd, repo):
                eligible.append((pid, age, cmd, cwd, names_a_script_dir(cmd)))
            # else: a different project's python. Leave it alone, whatever its age.
        elif nl == "bash.exe" and SHELL_SNAPSHOT_MARKER in " ".join(cmd):
            shells.append((pid, age, cmd))
    return eligible, ambiguous, shells, mine


def cpu_mem(pid):
    try:
        p = psutil.Process(pid)
        return p.cpu_percent(interval=0.1) / 100.0 * 1.0, p.memory_info().rss / 1024 / 1024
    except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
        return None, None


def kill_tree(pid):
    """Kill a process and its whole tree (psutil.terminate does not reap children)."""
    r = subprocess.run(["taskkill.exe", "/T", "/F", "/PID", str(pid)],
                       capture_output=True, text=True)
    return (r.returncode == 0), ((r.stdout or "") + (r.stderr or "")).strip()[:150]


def show(pid, age, cmd, cwd=None, extra=""):
    c, m = cpu_mem(pid)
    print("  PID %-7d age=%-7.1f min cpu=%-8s rss=%-6s MB %s"
          % (pid, age / 60.0, ("%.0f%%" % (c * 100)) if c is not None else "?",
             ("%.0f" % m) if m is not None else "?", extra))
    print("           cwd=%s" % (cwd or "<unresolvable>"))
    print("           cmd=%s" % (" ".join(cmd)[:180] if isinstance(cmd, list) else str(cmd)[:180]))


def report(eligible, ambiguous, shells, apply, kill_shells, force):
    print("ELIGIBLE orphans (old python, cwd inside this repo): %d" % len(eligible))
    for pid, age, cmd, cwd, tok in sorted(eligible, key=lambda t: -t[1]):
        show(pid, age, cmd, cwd, extra="[names a script dir]" if tok else "[no script path in cmdline]")
    print("AMBIGUOUS (old python, cwd unresolvable; killed only with --force): %d" % len(ambiguous))
    for pid, age, cmd in sorted(ambiguous, key=lambda t: -t[1]):
        show(pid, age, cmd, None)
    print("SHELLS (stale Claude shell wrappers; killed only with --kill-shells): %d" % len(shells))
    for pid, age, cmd in sorted(shells, key=lambda t: -t[1]):
        print("  PID %-7d age=%-7.1f min  cmd=%s" % (pid, age / 60.0, " ".join(cmd)[:120]))

    targets = [(pid, "eligible") for pid, _, _, _, _ in eligible]
    if force:
        targets += [(pid, "ambiguous") for pid, _, _ in ambiguous]

    killed, survived = [], []
    if apply:
        for pid, kind in targets:
            ok, det = kill_tree(pid)
            (killed if ok else survived).append(pid)
            print("  %s %s PID %d  %s" % ("KILLED " if ok else "SURVIVED", kind, pid, det))
        if kill_shells:
            for pid, age, cmd in shells:
                ok, det = kill_tree(pid)
                (killed if ok else survived).append(pid)
                print("  %s shell PID %d  %s" % ("KILLED " if ok else "SURVIVED", pid, det))
    elif targets or (kill_shells and shells):
        print("  DRY RUN: nothing killed. Re-run with --apply%s%s"
              % (" --kill-shells" if shells and not kill_shells else "",
                 " --force" if ambiguous and not force else ""))
    return killed, survived, targets


def selftest(repo, threshold_sec):
    """Spawn REAL processes and prove the detector has teeth in both directions."""
    ok = True

    def chk(name, cond, extra=""):
        nonlocal ok
        print(("PASS " if cond else "FAIL ") + name + (("  | " + str(extra)) if extra else ""))
        ok = ok and bool(cond)

    sleepers = []
    try:
        # positive control: a python inside the repo, past the cap
        p_in = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(120)"],
                                cwd=repo, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        sleepers.append(p_in)
        # negative control: the same python, cwd OUTSIDE the repo
        outside = os.path.join(os.environ.get("TEMP", "/tmp"), "kor-negctl-%d" % os.getpid())
        os.makedirs(outside, exist_ok=True)
        p_out = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(120)"],
                                 cwd=outside, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        sleepers.append(p_out)
        # negative control: a non-python process inside the repo
        p_np = subprocess.Popen(["cmd.exe", "/c", "ping -n 120 127.0.0.1 >nul"],
                                cwd=repo, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        sleepers.append(p_np)

        print("spawned: in-repo pid=%d  out-of-repo pid=%d  non-python pid=%d"
              % (p_in.pid, p_out.pid, p_np.pid))
        print("waiting past the cap (threshold forced to 2 s)...")
        time.sleep(4)

        # threshold forced to 2 s so the spawned processes are genuinely "old"
        el, am, sh, mine = classify(repo, 2)
        epids = {p for p, _, _, _, _ in el}
        print("flagged eligible PIDs: %s" % sorted(epids))
        for pid, age, cmd, cwd, tok in el:
            print("   flagged: pid=%d age=%.1fs cwd=%s script_dir_token=%s cmd=%s"
                  % (pid, age, cwd, tok, " ".join(cmd)[:110]))
        chk("POSITIVE CONTROL: the in-repo sleeper IS flagged (a `python -c` "
            "orphan names no script path, so cwd must carry the evidence alone)",
            p_in.pid in epids, sorted(epids))
        chk("NEGATIVE CONTROL: the out-of-repo sleeper is NOT flagged", p_out.pid not in epids)
        chk("NEGATIVE CONTROL: the non-python process is NOT flagged", p_np.pid not in epids)
        chk("CONTROL: our own PID is excluded via ancestry", os.getpid() in mine)
        chk("CONTROL: no eligible process is in our ancestry",
            not (epids & mine), sorted(epids & mine))

        # the threshold must BIND at a meaningful value, not just be unreachable:
        # these processes are ~5 s old, so a 30 s cap must spare them
        el30, _, _, _ = classify(repo, 30)
        chk("CONTROL: the same live processes are spared when the cap exceeds their age",
            p_in.pid not in {p for p, _, _, _, _ in el30},
            sorted(p for p, _, _, _, _ in el30))
        el2, _, _, _ = classify(repo, 10 ** 9)
        chk("CONTROL: an unreachable threshold flags nothing", el2 == [], len(el2))

        # kill_tree must report failure loudly for a PID that is not alive
        okk, det = kill_tree(999999)
        chk("POSITIVE CONTROL: kill_tree on a dead PID reports FAILURE, not success",
            not okk, det[:90])

        # and it must actually work on a live process (the in-repo sleeper)
        if p_in.pid in epids:
            okk, det = kill_tree(p_in.pid)
            time.sleep(1.5)
            chk("POSITIVE CONTROL: kill_tree terminates a live flagged process",
                okk and not psutil.pid_exists(p_in.pid), det[:90])
            sleepers.remove(p_in)
    finally:
        for p in sleepers:
            try:
                p.kill()
                p.wait(timeout=5)
            except Exception:
                pass

    print()
    print("SELFTEST %s" % ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--threshold-sec", type=int, default=600,
                    help="age above which a repo-script python is an orphan (default 600 = the 10-min hard cap)")
    ap.add_argument("--apply", action="store_true", help="actually kill the eligible set")
    ap.add_argument("--force", action="store_true", help="also kill AMBIGUOUS candidates")
    ap.add_argument("--kill-shells", action="store_true", help="also kill stale shell wrappers")
    ap.add_argument("--selftest", action="store_true", help="run the live positive/negative controls and exit")
    ap.add_argument("--root", default=os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd())
    a = ap.parse_args()

    repo = norm(a.root)
    if not os.path.isdir(repo):
        print("bad root: %s" % a.root)
        return 2
    if a.selftest:
        return selftest(repo, a.threshold_sec)

    snap = snapshot()
    print("repo=%s  threshold=%d s  mode=%s%s  processes seen=%d  psutil=%s"
          % (repo, a.threshold_sec, "APPLY" if a.apply else "DRY-RUN",
             " +force" if a.force else "", len(snap), psutil.__version__))
    el, am, sh, mine = classify(repo, a.threshold_sec, snap)
    print("excluded ancestry PIDs: %s" % sorted(mine))
    killed, survived, targets = report(el, am, sh, a.apply, a.kill_shells, a.force)
    if a.apply and survived:
        print("RESULT: %d killed, %d SURVIVED" % (len(killed), len(survived)))
        return 1
    n = len(targets) + (len(sh) if (a.apply and a.kill_shells) else 0)
    print("RESULT: %s" % ("%d killed" % len(killed) if a.apply and n
                          else ("clean" if not el and not am else "%d eligible, dry run" % len(el))))
    return 0


if __name__ == "__main__":
    sys.exit(main())