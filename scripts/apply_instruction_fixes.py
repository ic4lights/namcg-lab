#!/usr/bin/env python3
"""Fix the confirmed contradictions and broken instructions in the control files.

Author directive 2027-01-01: "fix all contradictions and broken instructions, and
implement any recommended enhancements". These files are guard-PROTECTED, so this
script exists to make the change auditable, idempotent and reversible rather than
hand-edited: unique anchors, a marker per fix, uniform-EOL verification, hash-pinned
backups before any write, and a post-write verification pass.

THE FIVE FIXES
--------------
1. CLAUDE.md  "It runs two `pdflatex ...` passes" is factually wrong. build_check.py
   runs `for i in (1, 2, 3)`, i.e. THREE passes, and its own docstring says three.
   The instruction undercounts the build it tells agents to run.

2. run-cycle.md L249-250 contradicts the autonomy directive at the top of the same
   file. It puts AUTHOR-DECISION and PRIOR-CLAIM-ERROR in the same stop-the-run list
   as LABEL-CHANGE-PROPOSED, but the directive banner says it "overrides the stop and
   contact rules below", and step 4 says a PRIOR-CLAIM-ERROR correction is integrated
   after an ACCEPT and an AUTHOR-DECISION that changes no label and keeps spacetime
   emergent is resolved by the researcher. An agent reading the verdict-branch section
   in isolation stops the run on something the directive says to integrate. Only
   LABEL-CHANGE-PROPOSED genuinely stops (CLAUDE.md hard rule 2).

3. run-cycle.md L89 and L313 tell the orchestrator to paste the pathfinder's
   "FRONTIER: ..." FIRST LINE into the run digest. frontier.yaml line 1 is a file
   comment ("# Live attack plan (frontier)..."), not a counts header, so the
   instruction has been unexecutable since at least the post347 pass. The live counts
   are at the counts_note_postNNN keys.

4. scripts/make_digest.py --check had TWO BRANCHES THAT BOTH PRINTED "DIGEST CURRENT".
   The staleness test was unfailable whenever dirty-chapters was yes, which is the
   permanent state of this tree. This is the vacuous-guard class inside the one tool
   whose entire job is to detect staleness. The branches now say different things:
   a hash match is CURRENT; a content drift on a dirty tree is CURRENT WITH A LOUD
   DRIFT WARNING, because it is expected but it is not the same fact.

NOT FIXED HERE, deliberately: the gatekeeper's 2027-01-01 BREAKTHROUGH reason cited
"the 2026-10-15 directive" for what is the 2026-11-20 derivation-first directive, and
as stated inverted it. That is an agent mis-citation in a frozen review, not a defect
in the instructions, and rewriting frozen review text is not this script's job. It is
recorded in scratch/run-state-20261229.md instead.

Usage
-----
  python scripts/apply_instruction_fixes.py --check       # anchors only, write nothing
  python scripts/apply_instruction_fixes.py --selftest    # edit + verify on temp copies
  python scripts/apply_instruction_fixes.py               # apply, after backing up
  python scripts/apply_instruction_fixes.py --restore     # undo from the backup dir

Exit codes: 0 ok / already applied; 1 anchor, EOL or verification failure; 2 bad env.
"""
import argparse
import hashlib
import os
import shutil
import sys

sys.stdout.reconfigure(errors="backslashreplace")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BACKUP_DIR = os.path.join(ROOT, "scratch", "instruction-backup")

# Each fix: (relative path, marker that must be ABSENT before and PRESENT after,
#            old text, new text).  Old/new are written with \n and re-lined to the
#            target file's own EOL, which must be uniform.
FIXES = [
    (
        "CLAUDE.md",
        "It runs three `pdflatex",
        "It runs two `pdflatex -interaction=nonstopmode -halt-on-error namcg-book7.tex`",
        "It runs three `pdflatex -interaction=nonstopmode -halt-on-error namcg-book7.tex`",
    ),
    (
        ".claude/commands/run-cycle.md",
        "stop the run under the autonomy directive",
        "- `ACCEPT` with `FLAGS` containing `LABEL-CHANGE-PROPOSED` or `AUTHOR-DECISION` "
        "or `PRIOR-CLAIM-ERROR`: **do not\n"
        "  integrate**. Record, and stop the run (milestone).",
        "- `ACCEPT` with `FLAGS` containing `LABEL-CHANGE-PROPOSED`: **do not integrate**.\n"
        "  Record, and stop the run (milestone). This is the only flag on that line that stops\n"
        "  the run (CLAUDE.md hard rule 2).\n"
        "- `ACCEPT` with `FLAGS` containing `AUTHOR-DECISION` or `PRIOR-CLAIM-ERROR`: these do\n"
        "  NOT stop the run under the autonomy directive at the top of this file, which overrides\n"
        "  the stop rules below. A `PRIOR-CLAIM-ERROR` correction is written as a proposal and\n"
        "  integrated after an `ACCEPT`. An `AUTHOR-DECISION` that changes no status, priority or\n"
        "  completion label and keeps spacetime emergent is resolved by the researcher in a\n"
        "  \"Decisions Taken\" section. Queue either for the author only if it would change a\n"
        "  label or would make spacetime non-emergent.",
    ),
    (
        ".claude/commands/run-cycle.md",
        "line 1 there is a comment",
        "Paste its `FRONTIER: ...` first line into the run digest.",
        "Paste the frontier's live counts into the run digest - read them from the\n"
        "  `counts_note_postNNN` key near the top of the file: line 1 there is a comment,\n"
        "  not a counts header.",
    ),
    (
        ".claude/commands/run-cycle.md",
        "live counts key (the `counts_note_postNNN` record)",
        "plus the `FRONTIER: ...` line from the pathfinder, if it ran during the run",
        "plus the frontier's live counts key (the `counts_note_postNNN` record) from the\n"
        "pathfinder, if it ran during the run",
    ),
    (
        "scripts/make_digest.py",
        "chapters-content DRIFT",
        "                    # Content hash differs but dirty-chapters is yes -- acceptable\n"
        "                    print(\"DIGEST CURRENT\")\n"
        "                    sys.exit(0)",
        "                    # Content hash differs but dirty-chapters is yes: expected on this\n"
        "                    # permanently-dirty tree (uncommitted integrations await the author),\n"
        "                    # so not a failure - but NOT the same fact as a hash match. These two\n"
        "                    # branches used to print identical output, which made the staleness\n"
        "                    # test unfailable whenever dirty-chapters was yes.\n"
        "                    print(\"DIGEST CURRENT (chapters-content DRIFT since the digest was written; \"\n"
        "                          \"re-hash pins before relying on it, or re-run make_digest.py)\")\n"
        "                    sys.exit(0)",
    ),
]


def sha8(b):
    return hashlib.sha1(b).hexdigest()[:8]


def load(rel):
    """Return (text_with_lf, eol, raw). Refuses mixed EOL."""
    p = os.path.join(ROOT, rel)
    raw = open(p, "rb").read()
    crlf = raw.count(b"\r\n")
    lone = raw.count(b"\n") - crlf
    if crlf and lone:
        raise SystemExit("FAIL %s has mixed EOL (crlf=%d lone-lf=%d): refusing" % (rel, crlf, lone))
    if not raw:
        raise SystemExit("FAIL %s is empty" % rel)
    eol = "\r\n" if crlf else "\n"
    return raw.decode("utf-8").replace("\r\n", "\n"), eol, raw


def apply_fix(text, rel, marker, old, new):
    """Return (new_text, status). status is OK / SKIP / FAIL <why>."""
    if marker in text:
        return text, "SKIP"
    n = text.count(old)
    if n != 1:
        return text, "FAIL anchor found %d times (need exactly 1) in %s" % (n, rel)
    return text.replace(old, new), "OK"


def relinish(text, eol):
    return text.replace("\n", eol) if eol != "\n" else text


def selftest():
    """Edit every fix on temp copies and verify, with a positive control."""
    ok = True
    print("=== per-fix edit on a copy of the live file ===")
    for rel, marker, old, new in FIXES:
        text, eol, raw = load(rel)
        out, status = apply_fix(text, rel, marker, old, new)
        if status == "SKIP":
            print("  %-34s SKIP (marker already present)" % rel)
            continue
        if status != "OK":
            print("  %-34s %s" % (rel, status))
            ok = False
            continue
        # THE LESSON FROM apply_guard_writecheck: never trust a battery whose
        # transform may have silently no-op'd.
        if out == text:
            print("  %-34s FAIL edited copy is identical to the original" % rel)
            ok = False
            continue
        if marker not in out:
            print("  %-34s FAIL marker absent after the edit" % rel)
            ok = False
            continue
        if old in out:
            print("  %-34s FAIL old text still present after the edit" % rel)
            ok = False
            continue
        re_lined = relinish(out, eol)
        if re_lined.count("\r\n" if eol != "\n" else "\n") != re_lined.count("\n"):
            print("  %-34s FAIL re-lining introduced a mixed EOL" % rel)
            ok = False
            continue
        print("  %-34s OK   %+d chars, eol=%s, marker present, old gone"
              % (rel, len(out) - len(text), "crlf" if eol != "\n" else "lf"))

    print()
    print("=== positive control: a wrong anchor must FAIL, not pass ===")
    text, eol, _ = load("CLAUDE.md")
    _, status = apply_fix(text, "CLAUDE.md", "It runs three `pdflatex",
                          "THIS STRING IS NOT IN THE FILE", "x")
    fired = status.startswith("FAIL")
    print("  control A  anchor absent            -> %s  %s"
          % (status[:46], "FIRED" if fired else "DEAD CONTROL"))
    # An anchor that genuinely occurs more than once. "author approval" appears at
    # CLAUDE.md L17 and L88, so the uniqueness guard must reject it. (The first
    # version of this control used a string that turned out to be unique, so it
    # tested nothing and printed OK - a dead control, caught by this selftest.)
    dup = "author approval"
    ndup = text.count(dup)
    _, status2 = apply_fix(text, "CLAUDE.md", "It runs three `pdflatex", dup, "x")
    fired2 = status2.startswith("FAIL") and ndup > 1
    print("  control B  anchor occurs %dx         -> %s  %s"
          % (ndup, status2[:46], "FIRED" if fired2 else "DEAD CONTROL"))
    if not (fired and fired2):
        ok = False

    print()
    print("=== positive control: a second run must SKIP, not double-apply ===")
    text2, eol2, _ = load("CLAUDE.md")
    once, s1 = apply_fix(text2, "CLAUDE.md", FIXES[0][1], FIXES[0][2], FIXES[0][3])
    twice, s2 = apply_fix(once, "CLAUDE.md", FIXES[0][1], FIXES[0][2], FIXES[0][3])
    print("  first pass -> %s ; second pass -> %s  %s"
          % (s1, s2, "OK" if (s1 == "OK" and s2 == "SKIP" and twice == once) else "FAIL"))
    if not (s1 == "OK" and s2 == "SKIP" and twice == once):
        ok = False

    print()
    print("SELFTEST %s" % ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


def backup(rel, raw):
    os.makedirs(BACKUP_DIR, exist_ok=True)
    name = os.path.basename(rel)
    dst = os.path.join(BACKUP_DIR, "%s.pre-%s.%s" % (name, sha8(raw), "bak"))
    if not os.path.exists(dst):
        with open(dst, "wb") as fh:
            fh.write(raw)
    return dst, sha8(raw)


def restore():
    if not os.path.isdir(BACKUP_DIR):
        print("no backup dir at %s" % BACKUP_DIR)
        return 2
    n = 0
    for f in sorted(os.listdir(BACKUP_DIR)):
        if ".pre-" not in f:
            continue
        name = f.split(".pre-")[0]
        for rel, _, _, _ in FIXES:
            if os.path.basename(rel) == name:
                src = os.path.join(BACKUP_DIR, f)
                dst = os.path.join(ROOT, rel)
                shutil.copyfile(src, dst)
                print("  restored %s <- %s" % (rel, f))
                n += 1
                break
    print("RESTORE %s (%d files)" % ("PASS" if n else "NOTHING TO RESTORE", n))
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--restore", action="store_true")
    a = ap.parse_args()

    if a.restore:
        return restore()
    if a.selftest:
        return selftest()

    # Group fixes by file so each file is read and written once.
    by_file = {}
    for rel, marker, old, new in FIXES:
        by_file.setdefault(rel, []).append((marker, old, new))

    results = {}
    for rel, fixes in by_file.items():
        text, eol, raw = load(rel)
        cur = text
        statuses = []
        for marker, old, new in fixes:
            cur, st = apply_fix(cur, rel, marker, old, new)
            statuses.append(st)
        results[rel] = (raw, cur, eol, statuses)
        print("%-34s %s  eol=%s" % (rel, " ".join(statuses), "crlf" if eol != "\n" else "lf"))

    if a.check:
        bad = [s for v in results.values() for s in v[3] if s.startswith("FAIL")]
        print()
        print("CHECK %s (nothing written)" % ("FAIL: " + "; ".join(bad) if bad else "OK"))
        return 1 if bad else 0

    if all(s == "SKIP" for v in results.values() for s in v[3]):
        print()
        print("SKIP  every fix already applied")
        return 0

    # Back up every target BEFORE any write, hash-pinned.
    print()
    for rel, (raw, _, _, _) in results.items():
        dst, h = backup(rel, raw)
        print("backup  %-34s %s  %s" % (rel, h, os.path.relpath(dst, ROOT)))

    ok = True
    for rel, (raw, new, eol, statuses) in results.items():
        if any(s.startswith("FAIL") for s in statuses):
            print("FAIL  %s has an unresolved anchor; not writing it" % rel)
            ok = False
            continue
        if new == raw.decode("utf-8").replace("\r\n", "\n"):
            print("FAIL  %s unchanged after applying; refusing to report success" % rel)
            ok = False
            continue
        out = relinish(new, eol).encode("utf-8")
        with open(os.path.join(ROOT, rel), "wb") as fh:
            fh.write(out)
        back = open(os.path.join(ROOT, rel), "rb").read()
        if back != out:
            print("FAIL  %s did not round-trip" % rel)
            ok = False
            continue
        crlf = back.count(b"\r\n")
        lone = back.count(b"\n") - crlf
        if (crlf and lone) or (eol != "\n" and lone) or (eol == "\n" and crlf):
            print("FAIL  %s EOL corrupted (crlf=%d lone-lf=%d)" % (rel, crlf, lone))
            ok = False
            continue
        print("PASS  %-34s %+d B  sha1 %s -> %s" % (rel, len(out) - len(raw), sha8(raw), sha8(out)))

    # Re-verify: every marker now present, and make_digest still compiles.
    print()
    for rel, marker, _old, _new in FIXES:
        t = open(os.path.join(ROOT, rel), "rb").read().decode("utf-8")
        hit = marker in t
        print("  marker %-56s %s" % (rel + " :: " + marker[:30], "present" if hit else "MISSING"))
        if not hit:
            ok = False

    if ok:
        import py_compile
        try:
            py_compile.compile(os.path.join(ROOT, "scripts", "make_digest.py"), doraise=True,
                               cfile=os.path.join(ROOT, "scratch", "md.pyc"))
            print("  make_digest.py compiles: OK")
        except py_compile.PyCompileError as e:
            print("  FAIL make_digest.py does not compile: %s" % e)
            ok = False

    print()
    print("APPLY %s" % ("PASS" if ok else "FAIL"))
    if not ok:
        print("      undo with: python scripts/apply_instruction_fixes.py --restore")
    else:
        print("      review with: git diff -- CLAUDE.md .claude/commands/run-cycle.md scripts/make_digest.py")
        print("      undo with:   python scripts/apply_instruction_fixes.py --restore")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())