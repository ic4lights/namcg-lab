# patch5_docs_final.py -- fills the VERIFY-LINE-PENDING placeholder in
# proposal-r1.md from the green verify_165_r1.out, records the exact verify
# command with -u, and completes the artifact list (pretest2/3, patch3,
# patch4*-docs). Runs AFTER the green run; asserts the placeholder occurs once
# and that the out file contains VERIFY165 PASS with zero FAIL and zero dead
# controls before touching the proposal.
import io
import os
import re

d = os.path.dirname(os.path.abspath(__file__))
out_p = os.path.join(d, "verify_165_r1.out")
pr_p = os.path.join(d, "proposal-r1.md")

o = io.open(out_p, encoding="utf-8", newline="\n").read()
assert "VERIFY165 PASS" in o, "no VERIFY165 PASS in out file"
assert "FAIL=0" in o
bad = re.findall(r"FAIL=([1-9]\d*)", o)
assert not bad, "nonzero FAIL counts: %s" % bad
ctrl = re.search(r"CONTROLS fired=\d+ dead=\d+", o)
assert ctrl and ctrl.group(0).endswith("dead=0"), "controls line: %s" % (ctrl and ctrl.group(0))
blocks = re.findall(r"(V\d+) done PASS=(\d+) FAIL=0", o)
assert len(blocks) == 11, "expected V0..V10 done lines, got %d" % len(blocks)
per = ", ".join("%s %s" % (a, b) for a, b in blocks)
newline = ("Per-block PASS counts (%s); %s; full log verify_165_r1.out"
           % (per, ctrl.group(0)))

s = io.open(pr_p, encoding="utf-8", newline="\n").read()
assert "patch5 applied" not in s


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, "count %d for %r" % (s.count(a), a[:80])
    s = s.replace(a, b)


rep("  `VERIFY165 PASS`, all blocks `FAIL=0`. VERIFY-LINE-PENDING",
    "  `VERIFY165 PASS`, all blocks `FAIL=0`: " + newline + ".")
rep("- `python -I proposals/165-b-nonblock-h2-nonconstant-bg/verify_165_r1.py` ->",
    "- `python -I -u proposals/165-b-nonblock-h2-nonconstant-bg/verify_165_r1.py"
    " > proposals/165-b-nonblock-h2-nonconstant-bg/verify_165_r1.out 2>&1` ->")
rep("- `pretest_165_v89.py` - atom-form pretest for V8/V9 identities.",
    "- `pretest_165_v89.py` - atom-form pretest for V8/V9 identities; "
    "`pretest2_165_v9.py`,\n  `pretest3_165_v9.py` - V9 closed-form pins (profile and general Subs-atom forms).")
rep("- `patch_verify_r1.py`, `patch2_verify_r1.py` - audit trail of verifier corrections.",
    "- `patch_verify_r1.py`, `patch2_verify_r1.py`, `patch3_verify_r1.py` - audit trail of\n"
    "  verifier corrections (patch3 pins the V9 closed form b*F, not b*F^2).\n"
    "- `patch4_docs_v9.py` (failed draft), `patch4b/4c/4d_docs_v9.py` - audit trail of the\n"
    "  V9 formula and P2 sentence corrections to TARGET.md / proposal-r1.md.\n"
    "- `__pycache__/` - py_compile byproduct from the patch scripts; not an artifact.")

s += "<!-- patch5 applied: VERIFY line filled from green verify_165_r1.out -->\n"
io.open(pr_p, "w", encoding="utf-8", newline="\n").write(s)
print("PATCH5 APPLIED |", newline)
