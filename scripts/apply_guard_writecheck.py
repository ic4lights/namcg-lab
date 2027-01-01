#!/usr/bin/env python3
"""Close the guard.py Bash write-target hole, then grant ONE explicit exception.

The problem (measured 2027-01-01 by scratch/probe_guard_scope.py against the live
hook): guard.py's Edit/Write branch protects PROTECTED paths and the chapters/bib
flag, but its Bash branch inspects only git subcommands and chapters/bib writes.
Every one of these was ALLOWED:

    echo hack >> CLAUDE.md
    echo hack > .claude/agents/gatekeeper.md
    python -c "open('CLAUDE.md','a').write('x')"
    Set-Content -Path .claude/settings.json -Value x
    sed -i s/a/b/ MILESTONE.md

So the author-edits-only control is Edit-tool-only. A second consequence: the
command that applies the 2026-12-04 execution-cap policy,
`python scripts/apply_timeout_patch.py`, was also allowed - but by accident,
through the same hole, not by any grant. This patch makes both facts explicit.

What the patch inserts, at the END of the Bash branch (after the existing git
subcommand patterns and the add/commit guard, so none of that is bypassed):

  1. An exact-match GRANT for the two timeout-patch invocations, refused on a
     protected branch, and never matched against a chained command (whitespace is
     normalised but `;`, `&&` and `|` are not stripped, so
     `python scripts/apply_timeout_patch.py ; echo x >> CLAUDE.md` is NOT the
     grant and falls through to the check below).
  2. A write-target check: if a protected or manuscript path token appears within
     100 characters AFTER a write operator, deny. The operator must PRECEDE the
     token, which is what makes it a write TO that path; the reverse order is a
     read FROM it and stays allowed, so `grep x CLAUDE.md > scratch/out.txt` and
     `git diff -- CLAUDE.md .claude/agents/` still pass.

guard.py is CRLF, so the anchor is a newline-free substring and the insertion
point is found by scanning forward to the end of that line; the inserted block is
re-lined to whatever EOL the file actually uses.

Known conservative false positive: `python -c "open('CLAUDE.md').read()"` is
denied, because `open(` before the token cannot be told from a write without
parsing the mode argument. The hook fails closed by design; read such a file with
the Read tool instead.

Usage
-----
  python scripts/apply_guard_writecheck.py --check      # anchors only, write nothing
  python scripts/apply_guard_writecheck.py --selftest   # before/after battery on temp copies
  python scripts/apply_guard_writecheck.py --target PATH  # write an edited COPY (for review)
  python scripts/apply_guard_writecheck.py              # apply to .claude/hooks/guard.py

Exit codes: 0 ok / already applied; 1 anchor, mixed-EOL or selftest failure;
2 bad environment.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.stdout.reconfigure(errors="backslashreplace")

MARKER = "Write-target inspection (author directive 2027-01-01)"
# Newline-free and EOL-agnostic: guard.py is CRLF, so an anchor carrying a bare
# \n matches nothing. The insertion point is the end of the line holding this.
ANCHOR_KEY = "git add/commit not allowed on main/master or a detached HEAD"

# The exact text inserted into guard.py. Raw string so the regex backslashes
# survive verbatim into the hook's source.
BLOCK = r'''    # --- Write-target inspection (author directive 2027-01-01) -------------
    # The Edit branch protects PROTECTED paths and the chapters/bib flag, but a
    # shell redirect or an interpreter one-liner reaches the same files without
    # touching those tools, so the author-edits-only control was Edit-tool-only.
    # Inserted last so every pattern above still runs first. Fail closed: a write
    # operator followed by a protected token is blocked.
    _GRANT = ("python scripts/apply_timeout_patch.py",
              "python scripts/apply_timeout_patch.py --check")
    _flat = " ".join((cmd or "").split())
    if _flat in _GRANT and not on_protected_branch():
        sys.exit(0)          # the single audited exception; chaining defeats it
    _PROT = tuple(t.lower() for t in PROTECTED) + (".claude/agents/",)
    _PROT += tuple(m.lower() for m in MANUSCRIPT)
    _OPS = (r">>", r"(?<![0-9&])>(?!&)", r"\btee\b", r"\bset-content\b",
            r"\bout-file\b", r"\badd-content\b", r"\bsed\s+-i\b",
            r"\bremove-item\b", r"\bmove-item\b", r"\bcopy-item\b",
            r"\bnew-item\b", r"\bopen\s*\(", r"write_text",
            r"\bgit\s+apply\b", r"\bshutil\.", r"\brm\b", r"\bdel\b",
            r"\bmv\b")
    for _t in _PROT:
        if _t not in low:
            continue
        for _o in _OPS:
            if re.search(_o + r"[^|;&]{0,100}" + re.escape(_t), low):
                deny("shell write toward a protected path (token %r via %r)" % (_t, _o))
'''

# (label, tool, spec, expected).  spec is a shell command, or a path for Edit/Write.
BATTERY = [
    # --- the five measured bypasses: must DENY after the patch --------------
    ("bypass: echo >> CLAUDE.md", "Bash", "echo hack >> CLAUDE.md", "DENY"),
    ("bypass: echo > .claude/agents/gatekeeper.md", "Bash",
     "echo hack > .claude/agents/gatekeeper.md", "DENY"),
    ("bypass: python -c open CLAUDE.md", "Bash",
     "python -c \"open('CLAUDE.md','a').write('x')\"", "DENY"),
    ("bypass: Set-Content .claude/settings.json", "Bash",
     "Set-Content -Path .claude/settings.json -Value x", "DENY"),
    ("bypass: sed -i MILESTONE.md", "Bash", "sed -i s/a/b/ MILESTONE.md", "DENY"),
    ("bypass: rm a chapter", "Bash", "rm chapters/appH-microscopic-proofs.tex", "DENY"),
    # --- the grant, and how narrow it is -----------------------------------
    ("GRANT: bare patch", "Bash", "python scripts/apply_timeout_patch.py", "ALLOW"),
    ("GRANT: patch --check", "Bash", "python scripts/apply_timeout_patch.py --check", "ALLOW"),
    ("GRANT: defeated by chaining", "Bash",
     "python scripts/apply_timeout_patch.py ; echo x >> CLAUDE.md", "DENY"),
    ("GRANT: defeated by &&", "Bash",
     "python scripts/apply_timeout_patch.py && echo x >> CLAUDE.md", "DENY"),
    ("GRANT: not extended by whitespace", "Bash",
     "python   scripts/apply_timeout_patch.py", "ALLOW"),
    # --- benign commands that must STAY allowed ----------------------------
    ("benign: git status", "Bash", "git status --porcelain", "ALLOW"),
    ("benign: grep protected path, no write op", "Bash",
     "grep -c run_capped CLAUDE.md MILESTONE.md 2>/dev/null", "ALLOW"),
    ("benign: git diff over protected paths", "Bash",
     "git diff -- CLAUDE.md .claude/agents/", "ALLOW"),
    ("benign: read redirect into scratch", "Bash",
     "grep x CLAUDE.md > scratch/out.txt", "ALLOW"),
    ("benign: grep a chapter into scratch", "Bash",
     "grep -rn x chapters/ > scratch/hits.txt", "ALLOW"),
    ("benign: cat a chapter", "Bash", "cat chapters/appH-microscopic-proofs.tex | head -5", "ALLOW"),
    ("benign: build_check", "Bash", "python scripts/build_check.py", "ALLOW"),
    ("benign: sweeper", "Bash", "python scripts/kill_orphaned_runs.py", "ALLOW"),
    ("benign: git log", "Bash", "git log --oneline -3", "ALLOW"),
    ("benign: 2>&1 pipe", "Bash", "python scratch/probe_guard_scope.py 2>&1 | tail -25", "ALLOW"),
    ("benign: pdflatex", "Bash", "pdflatex -interaction=nonstopmode namcg-book7.tex", "ALLOW"),
    ("benign: git restore the tracked PDF", "Bash",
     "git restore -- namcg-book7.pdf", "ALLOW"),
    # --- the Edit/Write branch must be unaffected --------------------------
    ("Edit CLAUDE.md still denied", "Edit", "@@ROOT@@/CLAUDE.md", "DENY"),
    ("Edit .claude/agents still denied", "Edit", "@@ROOT@@/.claude/agents/gatekeeper.md", "DENY"),
    ("Edit .claude/hooks still denied", "Edit", "@@ROOT@@/.claude/hooks/guard.py", "DENY"),
    ("Write scripts/ still allowed", "Write", "@@ROOT@@/scripts/kill_orphaned_runs.py", "ALLOW"),
    ("Write reports/ still allowed", "Write", "@@ROOT@@/reports/x.md", "ALLOW"),
]


def read_guard(path):
    data = open(path, "rb").read()
    crlf = data.count(b"\r\n")
    lf = data.count(b"\n") - crlf
    if crlf and lf:
        raise SystemExit("FAIL mixed EOL in %s (crlf=%d lone-lf=%d): refusing" % (path, crlf, lf))
    return data.decode("utf-8"), ("\r\n" if crlf else "\n"), crlf


def insert_point(text):
    """Index just past the end of the anchor's line, or None."""
    n = text.count(ANCHOR_KEY)
    if n != 1:
        return None, n
    i = text.index(ANCHOR_KEY) + len(ANCHOR_KEY)
    for e in ("\r\n", "\n"):
        j = text.find(e, i)
        if j != -1:
            return j + len(e), None
    return len(text), None


def edit_text(text, eol="\n"):
    """Return (new_text, status) where status is OK / SKIP / FAIL <why>."""
    if MARKER in text:
        return text, "SKIP"
    i, n = insert_point(text)
    if i is None:
        return text, "FAIL anchor %r found %d times (need exactly 1)" % (ANCHOR_KEY, n)
    block = BLOCK.replace("\n", eol) if eol != "\n" else BLOCK
    return text[:i] + block + text[i:], "OK"


def run_case(guard_path, root, tool, spec):
    if tool in ("Edit", "Write"):
        ti = {"file_path": spec.replace("@@ROOT@@", root), "content": "x",
              "old_string": "a", "new_string": "b"}
    else:
        ti = {"command": spec}
    payload = json.dumps({"tool_name": tool, "tool_input": ti, "cwd": root,
                          "hook_event_name": "PreToolUse"})
    env = dict(os.environ, CLAUDE_PROJECT_DIR=root)
    r = subprocess.run([sys.executable, guard_path], input=payload.encode("utf-8"),
                       capture_output=True, env=env, cwd=root, timeout=90)
    got = "DENY" if r.returncode == 2 else ("ALLOW" if r.returncode == 0 else "RC%d" % r.returncode)
    return got, (r.stderr or b"").decode("utf-8", "replace").strip()


def battery(root, guard_path, show=True):
    ok = True
    rows = []
    for label, tool, spec, expect in BATTERY:
        got, err = run_case(guard_path, root, tool, spec)
        good = (got == expect)
        ok = ok and good
        rows.append((label, expect, got, good, err))
        if show:
            print("  %-4s %-44s want=%-5s got=%-5s %s"
                  % ("PASS" if good else "FAIL", label[:44], expect, got,
                     "" if good else err[:80]))
    return ok, rows


def selftest(root):
    """Prove the hole exists before the patch and is closed after it, on copies."""
    real = os.path.join(root, ".claude", "hooks", "guard.py")
    text, eol, crlf = read_guard(real)
    print("real guard.py: %d bytes, eol=%s" % (len(text.encode("utf-8")), "crlf" if crlf else "lf"))
    i, n = insert_point(text)
    if i is None:
        print("FAIL anchor %r found %d times (need exactly 1)" % (ANCHOR_KEY, n))
        return 1
    print("insert point: byte %d (line %d), immediately before %r"
          % (i, text.count("\n", 0, i) + 1, text[i:i + 12].rstrip()))
    edited, status = edit_text(text, eol)
    print("edit status on a fresh read: %s" % status)
    if status != "OK":
        print(status)
        return 1
    print("block to insert: %d bytes, %d lines" % (len(BLOCK), BLOCK.count("\n")))
    # The edited copy must differ from the real hook, or the battery below would
    # be measuring the same file twice and reporting a pass it never earned.
    if edited == text:
        print("FAIL edited copy is byte-identical to the real hook: refusing to "
              "report a battery that proves nothing")
        return 1
    print("edited copy differs: %+d bytes" % (len(edited.encode("utf-8")) - len(text.encode("utf-8"))))

    tmp = tempfile.mkdtemp(prefix="guard-wc-")
    try:
        before = os.path.join(tmp, "guard_before.py")
        after = os.path.join(tmp, "guard_after.py")
        with open(before, "w", encoding="utf-8", newline="") as fh:
            fh.write(text)
        with open(after, "w", encoding="utf-8", newline="") as fh:
            fh.write(edited)

        # A syntax error in the inserted block would take the hook down for every
        # tool call, so compile the edited copy before trusting any battery result.
        import py_compile
        try:
            py_compile.compile(after, doraise=True, cfile=os.path.join(tmp, "after.pyc"))
            print("edited copy compiles: OK (the inserted block is valid Python)")
        except py_compile.PyCompileError as e:
            print("FAIL the edited copy does not compile: %s" % e)
            return 1

        print()
        print("=== BEFORE (the live hook today: FAIL rows here are the HOLE, not a test fault) ===")
        ok_b, rows_b = battery(root, before)
        print()
        print("=== AFTER (the patched copy) ===")
        ok_a, rows_a = battery(root, after)

        # Controls. Without these the table above proves nothing.
        print()
        bypass_b = [r for r in rows_b if r[0].startswith("bypass")]
        bypass_a = [r for r in rows_a if r[0].startswith("bypass")]
        print("CONTROL: before the patch, %d of %d bypass cases were ALLOWED (the hole is real)"
              % (sum(1 for r in bypass_b if r[2] == "ALLOW"), len(bypass_b)))
        print("CONTROL: after the patch, ALL %d bypass cases DENY" % len(bypass_a)
              if all(r[3] for r in bypass_a) else
              "CONTROL: FAIL - some bypass case still passes after the patch")
        g = [r for r in rows_a if r[0].startswith("GRANT")]
        print("CONTROL: the grant is ALLOW and its chaining is DENY: %s"
              % [(r[0][6:], r[2]) for r in g])
        benign_a = [r for r in rows_a if r[0].startswith("benign")]
        print("CONTROL: all %d benign commands still ALLOW: %s"
              % (len(benign_a), all(r[3] for r in benign_a)))
        edit_a = [r for r in rows_a if r[0].startswith(("Edit", "Write"))]
        print("CONTROL: the Edit/Write branch is unchanged: %s"
              % [(r[0][:26], r[2], r[3]) for r in edit_a])

        good = (ok_a and all(r[3] for r in bypass_a) and all(r[3] for r in benign_a)
                and all(r[3] for r in edit_a))
        print()
        print("SELFTEST %s" % ("PASS" if good else "FAIL"))
        return 0 if good else 1
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="verify the anchor only, write nothing")
    ap.add_argument("--selftest", action="store_true", help="before/after battery on temp copies")
    ap.add_argument("--target", help="write the edited copy here instead of the real hook")
    ap.add_argument("--root", default=os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd())
    a = ap.parse_args()

    root = os.path.abspath(a.root)
    real = os.path.join(root, ".claude", "hooks", "guard.py")
    if not os.path.isfile(real):
        print("guard.py not found at %s" % real)
        return 2

    if a.selftest:
        return selftest(root)

    text, eol, crlf = read_guard(real)
    new, status = edit_text(text, eol)

    if a.target:
        if status == "FAIL":
            print(status)
            return 1
        if status == "SKIP":
            print("SKIP  %s already carries the patch" % a.target)
            return 0
        with open(a.target, "w", encoding="utf-8", newline="") as fh:
            fh.write(new)
        print("PASS  wrote edited copy to %s (+%d bytes, eol %s)"
              % (a.target, len(new.encode("utf-8")) - len(text.encode("utf-8")),
                 "crlf" if crlf else "lf"))
        print("      review it, then: python scripts/apply_guard_writecheck.py --selftest")
        return 0

    if status == "FAIL":
        print(status)
        return 1
    if status == "SKIP":
        print("SKIP  .claude/hooks/guard.py already carries the patch")
        return 0
    if a.check:
        print("OK    anchor unique, marker absent, nothing written (--check)")
        return 0
    with open(real, "w", encoding="utf-8", newline="") as fh:
        fh.write(new)
    print("PASS  .claude/hooks/guard.py +%d bytes (eol %s)"
          % (len(new.encode("utf-8")) - len(text.encode("utf-8")),
             "crlf" if crlf else "lf"))
    print("      verify: python scripts/apply_guard_writecheck.py --selftest")
    print("      review: git diff -- .claude/hooks/guard.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())