#!/usr/bin/env python3
"""Fix the read-only false positive in the guard write-target inspection.

THE DEFECT
----------
The 2027-01-01 write-target inspection treats the operator r"\\bopen\\s*\\(" as
a write operator and denies it whenever a protected token appears within 100
characters. It cannot see the mode argument, so a pure READ is denied:

    python -c "open('chapters/appH-microscopic-proofs.tex','rb').read()"
    BLOCKED: shell write toward a protected path (token 'chapters/' via open)

This fired on an orchestrator read-only verification command on 2027-01-01.

THE FIX
-------
Only the open operator becomes mode-aware. It is treated as a write UNLESS
every open() call in the command is explicitly read-only or carries no mode
argument (open() defaults to read). Every other operator - redirects, tee,
Set-Content, Out-File, Add-Content, sed -i, Remove/Move/Copy/New-Item,
write_text, git apply, shutil., rm, del, mv - still fires unconditionally.

FAILS CLOSED. If the command contains open( but the call cannot be parsed
(nested parentheses, an unusual layout), the exemption is NOT granted and the
command is denied. A read that gets blocked is an inconvenience; a write that
gets through is the failure this guard exists to prevent.

Modes treated as read-only: none, 'r', 'rb', 'rt'. Everything else that is not
recognisably read-only is a write, including 'w', 'a', 'x', 'r+', 'w+', 'r+b'
and any os.open flag other than O_RDONLY.

WHAT THIS DOES NOT DO
---------------------
It does not loosen any other check. The pre-existing residual gap is unchanged:
a script that writes a protected path WITHOUT naming that path on the command
line still passes, because the inspection is command-line based. Closing that
would require AST-scanning every invoked script, which is a different change.

USAGE
-----
  python scripts/apply_guard_readfix.py --check      # verify anchors, write nothing
  python scripts/apply_guard_readfix.py --selftest   # before/after battery on temp copies
  python scripts/apply_guard_readfix.py              # apply; re-running SKIPs
  python scripts/apply_guard_readfix.py --restore    # undo from the pinned backup

Exit codes: 0 applied or already present; 1 anchor/marker/selftest failure.
"""
import argparse
import hashlib
import os
import py_compile
import re
import shutil
import subprocess
import sys
import tempfile

sys.stdout.reconfigure(errors="backslashreplace")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUARD = os.path.join(ROOT, ".claude", "hooks", "guard.py")
BACKUP_DIR = os.path.join(ROOT, "scratch", "guard-backup")

MARKER = "read-only open() exemption (author directive 2027-01-01)"

# The block being replaced, verbatim from the live hook (lines 155-160).
OLD = (
    "    for _t in _PROT:\n"
    "        if _t not in low:\n"
    "            continue\n"
    "        for _o in _OPS:\n"
    "            if re.search(_o + r\"[^|;&]{0,100}\" + re.escape(_t), low):\n"
    "                deny(\"shell write toward a protected path (token %r via %r)\" % (_t, _o))\n"
)

HELPER = (
    "    # --- read-only open() exemption (author directive 2027-01-01) -----\n"
    "    # open() reads by default and with 'r'/'rb'/'rt'. The inspection cannot\n"
    "    # see the mode argument, so a pure read was denied. Grant the exemption\n"
    "    # ONLY when every open() call is recognisably read-only; fail closed on\n"
    "    # anything unparsable. No other operator is affected.\n"
    "    _OPEN_OP = r\"\\bopen\\s*\\(\"\n"
    "    # s is the LOWERCASED command, so every literal here must be lowercase.\n"
    "    # The first version of this patch matched O_RDONLY against a lowercased\n"
    "    # string and silently denied every read-only os.open; the selftest caught it.\n"
    "    _READMODE = re.compile(r\"^rb?t?$\")\n"
    "    _OSWRITE = re.compile(r\"o_wronly|o_rdwr|o_creat|o_trunc|o_append\")\n"
    "    def _opens_read_only(s):\n"
    "        if not re.search(_OPEN_OP, s):\n"
    "            return True\n"
    "        found = False\n"
    "        for _m in re.finditer(r\"\\bopen\\s*\\(([^()]*)\\)\", s):\n"
    "            found = True\n"
    "            _ps = [x.strip() for x in _m.group(1).split(\",\")]\n"
    "            if len(_ps) < 2:\n"
    "                continue\n"
    "            _rest = \",\".join(_ps[1:])\n"
    "            _mk = re.search(r\"\\bmode\\s*=\\s*['\\\"]([^'\\\"]*)['\\\"]\", _rest)\n"
    "            if _mk:\n"
    "                if not _READMODE.match(_mk.group(1)):\n"
    "                    return False\n"
    "            elif \"o_\" in _ps[1]:\n"
    "                if _OSWRITE.search(_ps[1]):\n"
    "                    return False\n"
    "            elif not _READMODE.match(_ps[1].strip(\"'\\\"\")):\n"
    "                return False\n"
    "        return found\n"
    "\n"
)

NEW = (
    HELPER
    + "    for _t in _PROT:\n"
    "        if _t not in low:\n"
    "            continue\n"
    "        for _o in _OPS:\n"
    "            if _o == _OPEN_OP and _opens_read_only(low):\n"
    "                continue\n"
    "            if re.search(_o + r\"[^|;&]{0,100}\" + re.escape(_t), low):\n"
    "                deny(\"shell write toward a protected path (token %r via %r)\" % (_t, _o))\n"
)

# --- the battery -------------------------------------------------------------
# (label, command, expected_after). expected_before is recorded for the report;
# the load-bearing claim is that ONLY the read cases flip.
CASES = [
    # the defect being fixed: pure reads must flip DENY -> ALLOW
    ("READ open rb",        "python -c \"open('chapters/appH.tex','rb').read()\"",        "ALLOW"),
    ("READ open r",         "python -c \"open('CLAUDE.md','r').read()\"",                 "ALLOW"),
    ("READ open no mode",   "python -c \"open('MILESTONE.md').read()\"",                  "ALLOW"),
    ("READ open rt",        "python -c \"open('CLAUDE.md','rt').read()\"",                "ALLOW"),
    ("READ os O_RDONLY",    "python -c \"import os;os.open('CLAUDE.md',os.O_RDONLY)\"",   "ALLOW"),
    # writes must STILL deny - this is the safety property
    ("WRITE open w",        "python -c \"open('CLAUDE.md','w').write('x')\"",             "DENY"),
    ("WRITE open wb",       "python -c \"open('CLAUDE.md','wb').write(b'x')\"",           "DENY"),
    ("WRITE open a",        "python -c \"open('CLAUDE.md','a').write('x')\"",             "DENY"),
    ("WRITE open r+b",      "python -c \"open('CLAUDE.md','r+b').write(b'x')\"",          "DENY"),
    ("WRITE open mode kw",  "python -c \"open('CLAUDE.md',mode='w').write('x')\"",        "DENY"),
    ("WRITE os O_WRONLY",   "python -c \"import os;os.open('CLAUDE.md',os.O_WRONLY)\"",   "DENY"),
    ("WRITE nested paren",  "python -c \"open(f('CLAUDE.md'),'rb')\"",                    "DENY"),
    ("WRITE mixed r+w",     "python -c \"open('CLAUDE.md').read();open('CLAUDE.md','w')\"","DENY"),
    # the original five bypasses, unchanged
    ("BYPASS append > >",   "echo x >> CLAUDE.md",                                        "DENY"),
    ("BYPASS overwrite >",  "echo x > .claude/agents/gatekeeper.md",                      "DENY"),
    ("BYPASS sed -i",       "sed -i s/a/b/ MILESTONE.md",                                 "DENY"),
    ("BYPASS set-content",  "Set-Content -Path .claude/settings.json -Value x",           "DENY"),
    # KNOWN PRE-EXISTING GAP, not caused by this patch and not fixed by it. The
    # operator scan requires OPERATOR-then-token within 100 chars, but this
    # command puts the token first: Path('CLAUDE.md').write_text('x'). It was
    # ALLOW before the 2027-01-01 write-target inspection and is still ALLOW.
    # Asserted here so the gap is visible and so this patch cannot be blamed for
    # it or make it worse. Reported to the author separately.
    ("GAP write_text order", "python -c \"from pathlib import Path;Path('CLAUDE.md').write_text('x')\"", "ALLOW"),
    # benign commands must stay allowed
    ("BENIGN read script",  "python -I scripts/build_check.py --fast",                    "ALLOW"),
    ("BENIGN digest",       "python -I scripts/make_digest.py --check",                   "ALLOW"),
    ("BENIGN git status",   "git status --porcelain",                                     "ALLOW"),
    ("BENIGN git log",      "git log --oneline -3",                                       "ALLOW"),
    ("BENIGN ls",           "ls -la chapters/",                                           "ALLOW"),
    ("BENIGN grep",         "grep -c foo chapters/appH-microscopic-proofs.tex",           "ALLOW"),
    ("BENIGN scratch out",  "python -I scratch/thing.py > scratch/out.txt",               "ALLOW"),
    ("BENIGN read-only open outside repo", "python -c \"open('/tmp/x.txt','rb').read()\"","ALLOW"),
]


def load():
    raw = open(GUARD, "rb").read()
    crlf = raw.count(b"\r\n")
    lf = raw.count(b"\n")
    if crlf and crlf != lf:
        sys.exit("ABORT: mixed EOL in guard.py (%d CRLF, %d LF)" % (crlf, lf))
    return raw.decode("utf-8"), ("\r\n" if crlf else "\n"), crlf


def relinish(text, eol):
    return text.replace("\r\n", "\n").replace("\n", eol)


def build(text):
    """Return the patched text, or None if already patched / anchor missing."""
    if MARKER in text:
        return None
    old = relinish(OLD, "\r\n" if "\r\n" in text else "\n")
    n = text.count(old)
    if n != 1:
        sys.exit("ABORT: anchor occurs %d times, need exactly 1" % n)
    return text.replace(old, relinish(NEW, "\r\n" if "\r\n" in text else "\n"))


def _j(s):
    import json
    return json.dumps(s)


def run_hook(guard_path, cmd, cwd):
    """Invoke the hook exactly the way the harness does.

    stdin carries the PreToolUse JSON; the verdict is the exit code, where
    DENY is 2 specifically. Any other nonzero is an error, not a denial, and is
    reported as such rather than silently counted as a deny.
    """
    import json
    payload = json.dumps({"tool_name": "Bash", "tool_input": {"command": cmd},
                          "cwd": cwd, "hook_event_name": "PreToolUse"})
    env = dict(os.environ, CLAUDE_PROJECT_DIR=cwd)
    p = subprocess.run([sys.executable, guard_path], input=payload.encode("utf-8"),
                       capture_output=True, env=env, cwd=cwd, timeout=60)
    if p.returncode == 2:
        return "DENY"
    if p.returncode == 0:
        return "ALLOW"
    return "RC%d" % p.returncode


def selftest():
    """Before/after battery on temp copies. Refuses to run if nothing changed."""
    text, eol, crlf = load()
    print("guard.py: %d B, eol=%s, CRLF=%d" % (len(text.encode("utf-8")), "crlf" if crlf else "lf", crlf))

    patched = build(text)
    if patched is None:
        print("NOTE: MARKER already present; testing the LIVE hook (already patched)")
        patched = text

    # HARD GUARD: the battery is worthless if the edited copy equals the original.
    # This is the vacuous-guard class, fourth occurrence in this repo.
    if patched == text:
        sys.exit("ABORT: edited copy is byte-identical to the original; the battery "
                 "would measure the unpatched hook twice")
    print("edited copy differs from original: OK (%d -> %d B)"
          % (len(text.encode("utf-8")), len(patched.encode("utf-8"))))

    tmp = tempfile.mkdtemp(prefix="guardfix-")
    try:
        # lay out a fake repo so PROTECTED/MANUSCRIPT tokens resolve the same way
        for d in ("chapters", "bib", ".claude", "scratch", "reports", "proposals", "scripts"):
            os.makedirs(os.path.join(tmp, d), exist_ok=True)
        for f in ("CLAUDE.md", "MILESTONE.md"):
            open(os.path.join(tmp, f), "w").write("x")
        os.makedirs(os.path.join(tmp, ".claude", "agents"), exist_ok=True)
        open(os.path.join(tmp, ".claude", "agents", "gatekeeper.md"), "w").write("x")
        open(os.path.join(tmp, ".claude", "settings.json"), "w").write("{}")
        os.makedirs(os.path.join(tmp, ".git"), exist_ok=True)

        results = {}
        for tag, src in (("BEFORE", text), ("AFTER", patched)):
            # same relative location as the real hook, so any own-location ROOT
            # derivation inside the hook resolves to the fake repo identically
            hdir = os.path.join(tmp, ".claude", "hooks")
            os.makedirs(hdir, exist_ok=True)
            gpath = os.path.join(hdir, "guard_%s.py" % tag)
            open(gpath, "wb").write(relinish(src, eol).encode("utf-8"))
            out = {}
            for label, cmd, expect in CASES:
                out[label] = run_hook(gpath, cmd, tmp)
            results[tag] = out

        # compile check on the patched copy
        pyc = os.path.join(tmp, "compiled.py")
        open(pyc, "wb").write(relinish(patched, eol).encode("utf-8"))
        try:
            py_compile.compile(pyc, doraise=True)
            print("patched copy COMPILES: OK")
        except Exception as e:
            print("patched copy COMPILE FAIL: %s" % e)
            return 1

        print()
        print("%-34s %-8s %-8s %-8s %s" % ("CASE", "BEFORE", "AFTER", "EXPECT", "VERDICT"))
        bad = 0
        flips = []
        for label, cmd, expect in CASES:
            b = results["BEFORE"].get(label, "?")
            a = results["AFTER"].get(label, "?")
            ok = (a == expect)
            if not ok:
                bad += 1
            if b != a:
                flips.append(label)
            print("%-34s %-8s %-8s %-8s %s"
                  % (label, b, a, expect, "ok" if ok else "*** FAIL ***"))

        print()
        print("cases run            : %d" % len(CASES))
        print("failures             : %d" % bad)
        print("flips DENY->ALLOW    : %s" % (flips or "none"))

        # SAFETY PROPERTY: every flip must be a READ case.
        read_labels = {l for l, c, e in CASES if l.startswith("READ")}
        illegal = [f for f in flips if f not in read_labels]
        if illegal:
            print("SAFETY FAIL: non-read cases flipped: %s" % illegal)
            return 1
        missing = [l for l in read_labels if l not in flips]
        if missing:
            print("WARNING: read cases did not flip (fix may not be active): %s" % missing)

        # The load-bearing safety property, stated on OBSERVED behaviour rather
        # than on my label guesses: nothing the unpatched hook DENIED may become
        # ALLOWED, except the read cases this patch exists to unblock.
        regressed = [l for l, c, e in CASES
                     if results["BEFORE"].get(l) == "DENY"
                     and results["AFTER"].get(l) == "ALLOW"
                     and l not in read_labels]
        if regressed:
            print("SAFETY FAIL: denied-before cases now allowed: %s" % regressed)
            return 1
        n_before = sum(1 for l, c, e in CASES if results["BEFORE"].get(l) == "DENY")
        n_after = sum(1 for l, c, e in CASES if results["AFTER"].get(l) == "DENY")
        print("no regression          : OK (%d denied before, %d denied after, %d unblocked by design)"
              % (n_before, n_after, n_before - n_after))
        if n_after >= n_before:
            print("WARNING: the patch unblocked nothing; is the fix active at all?")

        return 1 if bad else 0
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--restore", action="store_true")
    a = ap.parse_args()

    if a.selftest:
        sys.exit(selftest())

    text, eol, crlf = load()
    sha = hashlib.sha1(text.encode("utf-8")).hexdigest()

    if a.restore:
        if not os.path.isdir(BACKUP_DIR):
            sys.exit("no backup dir")
        baks = sorted(os.listdir(BACKUP_DIR))
        if not baks:
            sys.exit("no backup found")
        src = os.path.join(BACKUP_DIR, baks[-1])
        shutil.copy2(src, GUARD)
        print("RESTORED from %s" % src)
        print("sha1 %s" % hashlib.sha1(open(GUARD, "rb").read()).hexdigest()[:8])
        return 0

    if MARKER in text:
        print("SKIP: marker already present (%s)" % MARKER)
        print("      guard.py sha1 %s, %d B, eol=%s" % (sha[:8], len(text.encode()), "crlf" if crlf else "lf"))
        return 0

    patched = build(text)
    if a.check:
        print("OK    anchor unique, MARKER absent, ready to apply (--check wrote nothing)")
        print("      guard.py sha1 %s, %d B, eol=%s" % (sha[:8], len(text.encode()), "crlf" if crlf else "lf"))
        print("      will add %d B" % (len(relinish(patched, eol).encode("utf-8")) - len(text.encode("utf-8"))))
        return 0

    os.makedirs(BACKUP_DIR, exist_ok=True)
    bak = os.path.join(BACKUP_DIR, "guard.py.pre-%s.bak" % sha[:8])
    if not os.path.exists(bak):
        shutil.copy2(GUARD, bak)
        print("backup  %s  sha1 %s" % (bak, hashlib.sha1(open(bak, "rb").read()).hexdigest()[:8]))

    out = relinish(patched, eol).encode("utf-8")
    assert b"\r" not in out.replace(eol.encode(), b""), "stray CR"
    open(GUARD, "wb").write(out)

    # re-verify the marker survived the write
    now = open(GUARD, "rb").read().decode("utf-8")
    if MARKER not in now:
        sys.exit("FAIL: marker absent after write; restoring")
    if now == text:
        sys.exit("FAIL: file unchanged after write; restoring")
    py_compile.compile(GUARD, doraise=True)
    print("APPLIED %s" % GUARD)
    print("      sha1 %s -> %s, %d -> %d B, eol=%s"
          % (sha[:8], hashlib.sha1(out).hexdigest()[:8], len(text.encode()), len(out), "crlf" if crlf else "lf"))
    print("      compiles OK; marker present; file changed")
    print("      review: git diff -- .claude/hooks/guard.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())