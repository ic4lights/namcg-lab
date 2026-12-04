#!/usr/bin/env python3
"""Run a command under a hard wall-clock cap; kill its whole process tree on expiry.

Why (author directive 2026-12-04): symbolic verification runs in this repo have
hung for hours behind run_in_background and kept re-notifying long after the
reviews they served had settled. Every agent computation now runs under a
predictable minutes-scale cap. This wrapper guarantees the cap holds even when
the child ignores termination signals (it kills the whole process tree) and
prints one machine-visible summary line, so "CAPPED" becomes an honest recorded
outcome instead of an idle wait.

Usage:
  python scripts/run_capped.py --timeout 300 [--grace 10] -- CMD [ARGS...]
  python scripts/run_capped.py --selftest

Exit codes: the child's exit code; 124 if it was capped (killed at timeout);
2 for usage errors. Stdout/stderr of the child are passed through unchanged, so
`... -- python big.py > big.out` behaves exactly like the uncapped run.
"""
import argparse
import os
import subprocess
import sys
import time

EXIT_CAPPED = 124


def kill_tree(proc):
    """Kill proc and all descendants. Windows: taskkill /T /F. POSIX: killpg."""
    if os.name == "nt":
        subprocess.run(
            ["taskkill", "/T", "/F", "/PID", str(proc.pid)],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
    else:
        import signal
        try:
            os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
        except Exception:
            proc.kill()
    try:
        proc.wait(timeout=grace_holder)
    except Exception:
        pass


# tiny holder so kill_tree can wait without a parameter; set in main()
grace_holder = 10


def run_capped(cmd, timeout, grace):
    kwargs = {}
    if os.name != "nt":
        kwargs["start_new_session"] = True
    proc = subprocess.Popen(cmd, **kwargs)
    t0 = time.monotonic()
    while True:
        rc = proc.poll()
        if rc is not None:
            wall = time.monotonic() - t0
            print(f"run_capped: rc={rc} wall={wall:.1f}s", file=sys.stderr)
            return rc
        if time.monotonic() - t0 > timeout:
            kill_tree(proc)
            try:
                proc.wait(timeout=grace)
            except Exception:
                pass
            wall = time.monotonic() - t0
            print(f"run_capped: CAPPED rc={EXIT_CAPPED} wall={wall:.1f}s "
                  f"(timeout={timeout}s, tree killed)", file=sys.stderr)
            return EXIT_CAPPED
        time.sleep(0.25)


def selftest():
    """Positive controls: the cap MUST fire on a sleeper and MUST NOT fire on
    a fast success; a nonzero child code must pass through. (Repo discipline:
    every guard ships a control proving it fires.)"""
    py = sys.executable or "python"
    me = [py, os.path.abspath(__file__)]

    # 1) sleeper past a 3s cap -> 124 and CAPPED on stderr
    r = subprocess.run(
        me + ["--timeout", "3", "--", py, "-c",
              "import time; time.sleep(60)"],
        capture_output=True, text=True, timeout=60)
    assert r.returncode == EXIT_CAPPED, f"cap did not fire: rc={r.returncode}"
    assert "CAPPED" in r.stderr, f"no CAPPED marker: {r.stderr!r}"
    print("SELFTEST 1 OK: cap fired on 60s sleeper at 3s (rc 124, CAPPED marker)")

    # 2) fast success under the cap -> rc 0, no CAPPED marker
    r = subprocess.run(
        me + ["--timeout", "30", "--", py, "-c", "print('child-ok')"],
        capture_output=True, text=True, timeout=60)
    assert r.returncode == 0 and "child-ok" in r.stdout, r
    assert "CAPPED" not in r.stderr, r.stderr
    print("SELFTEST 2 OK: fast child passed through unharmed (rc 0)")

    # 3) nonzero child code passes through
    r = subprocess.run(
        me + ["--timeout", "30", "--", py, "-c", "import sys; sys.exit(7)"],
        capture_output=True, text=True, timeout=60)
    assert r.returncode == 7, f"rc not passed through: {r.returncode}"
    print("SELFTEST 3 OK: child rc=7 passed through")

    print("SELFTEST PASS")
    return 0


def main():
    global grace_holder
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--timeout", type=float, default=300,
                    help="hard wall-clock cap in seconds (default 300; keep <=600 "
                         "per the CLAUDE.md execution-timeout directive)")
    ap.add_argument("--grace", type=float, default=10,
                    help="seconds to wait for the killed tree before giving up")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("cmd", nargs=argparse.REMAINDER)
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    cmd = a.cmd
    if cmd and cmd[0] == "--":
        cmd = cmd[1:]
    if not cmd:
        print("run_capped: no command given (use -- CMD ARGS)", file=sys.stderr)
        return 2
    if a.timeout > 600:
        print("run_capped: NOTE --timeout > 600s exceeds the project hard cap; "
              "split the run instead", file=sys.stderr)
    grace_holder = max(1.0, a.grace)
    return run_capped(cmd, a.timeout, a.grace)


if __name__ == "__main__":
    sys.exit(main())
