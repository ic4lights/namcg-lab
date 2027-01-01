"""AST scan of the ok()/ctrl() condition arguments in the 347 verification packs.

Purpose
-------
review-r2 NEW-2 found that `verify_347_r2.py` L106-107 carries a control that
cannot fail:

    ctrl("anchor uniqueness is load-bearing (a one-byte edit destroys it)",
         (b[:-1] + bytes([b[-1] ^ 0x01])).count(ANCHOR) == 1 or True)

`X == 1 or True` is unconditionally true.  This script reproduces that finding
from the AST and then shows that the round-3 pack contains no such candidate.

Why the condition is `args[1]` and not `args[0]`
------------------------------------------------
Both helpers have the signature `ok(name, cond, detail="")` and
`ctrl(name, fired, detail="")`.  The FIRST positional argument is the label
string; the CONDITION is the second.  An earlier draft of this scan inspected
`args[0]`, which is always a string literal, and so reported zero candidates
even on the round-2 pack -- a vacuous scan.  That bug is the reason this file
asserts, on the round-2 pack, that at least one candidate IS found: a scan that
reports nothing on a pack known to contain the defect cannot distinguish
"clean" from "not looking".

What is flagged
---------------
  * `Or` whose values include a truthy constant, or `And` whose values include a
    falsy constant -- the NEW-2 form and its dual.
  * a bare `True` literal in the condition position.

Not flagged, and why
--------------------
  * Symbolic non-vanishing tests such as `sp.simplify(x) != 0`.  These are not
    syntactic tautologies; whether they can fail is a mathematical question
    (review-r2 NEW-4 was exactly that question for one disjunctive control), and
    it is answered by reading the control, not by an AST walk.
  * `assert`-style guards inside the generator; those live in
    `make_payload_347_r3.py` and are covered there by `must_fire`, which
    requires the guarded function to RAISE for the control to count as fired.

Run
---
    cd "C:/Users/redgi/Projects/namcg-lab@gpu"
    python -I proposals/347-presentation-a-algebra-assembly/ast_scan_347_r3.py

Exit code 0 and the printed invariants below are the expected output.  This
script reads files only; it writes nothing and imports nothing from the
repository.
"""

import ast
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# --------------------------------------------------------------------------
# pins: the inputs are read-only and their identity is asserted, so the scan
# cannot silently move to a different file.
# --------------------------------------------------------------------------
EXPECT = {
    "r1": (None, None, 229, 13, 0),
    "r2": (None, None, 274, 25, 2),
    "r3": (None, None, 278, 27, 0),
}

SRC_SHA = {
    "r1": None,
    "r2": "5cceaa47a153f6d13ddc16d10ac6ddcbc7a2d4ff",
    "r3": "8279e28461f8b5ac6671616bf6949c4e084dd042",
}

OUT_SHA = {
    "r2": None,
    "r3": "d810d3143cb01da21348a7d276bf743717f9265e",
}

FAIL = []


def note(ok, msg):
    print("  [%s] %s" % ("PASS" if ok else "FAIL", msg))
    if not ok:
        FAIL.append(msg)


def scan(path):
    """Return (counts, candidates) for the ok()/ctrl() condition arguments."""
    src = open(path, "rb").read()
    tree = ast.parse(src.decode("utf-8"))
    counts = {"ok": 0, "ctrl": 0}
    cands = []
    for n in ast.walk(tree):
        if not (isinstance(n, ast.Call) and isinstance(n.func, ast.Name)):
            continue
        who = n.func.id
        if who not in counts:
            continue
        counts[who] += 1
        if len(n.args) < 2:
            cands.append((who, n.lineno, "fewer than 2 positional args"))
            continue

        def rec(e, depth=0):
            if depth > 12:
                return
            if isinstance(e, ast.BoolOp):
                for v in e.values:
                    rec(v, depth + 1)
                if isinstance(e.op, ast.Or):
                    for v in e.values:
                        if isinstance(v, ast.Constant) and bool(v.value):
                            cands.append((who, e.lineno, "Or with a truthy constant"))
                elif isinstance(e.op, ast.And):
                    for v in e.values:
                        if isinstance(v, ast.Constant) and not bool(v.value):
                            cands.append((who, e.lineno, "And with a falsy constant"))
            elif isinstance(e, ast.Constant) and e.value is True:
                cands.append((who, e.lineno, "bare True literal"))

        rec(n.args[1])
    return src, counts, cands


def main():
    for r in ("r1", "r2", "r3"):
        vp = os.path.join(HERE, "verify_347_%s.py" % r)
        op = os.path.join(HERE, "output_verify_347_%s.txt" % r)
        if not os.path.exists(vp):
            print("\n== %s: verify_347_%s.py not present, skipped ==" % (r, r))
            continue
        src, counts, cands = scan(vp)
        raw = open(op, "rb").read() if os.path.exists(op) else b""
        out = raw.decode("utf-8", errors="replace")
        npass, nctrl = out.count("[PASS]"), out.count("[CTRL FIRED]")
        e_counts, _, e_pass, e_ctrl, e_cand = EXPECT[r]
        print("\n== %s ==" % r)
        print("  src %d B  sha1 %s" % (len(src), hashlib.sha1(src).hexdigest()))
        print("  AST      ok=%d  ctrl=%d" % (counts["ok"], counts["ctrl"]))
        print("  executed PASS=%d  CTRL=%d" % (npass, nctrl))
        print("  tautology candidates: %d  %s" % (len(cands), cands))
        if SRC_SHA.get(r):
            note(hashlib.sha1(src).hexdigest() == SRC_SHA[r],
                 "%s source hash matches the pinned input" % r)
        if OUT_SHA.get(r):
            note(hashlib.sha1(raw).hexdigest() == OUT_SHA[r],
                 "%s output hash matches the persisted run" % r)
        # ctrl is one-to-one: no control sits inside a loop and none is skipped
        note(counts["ctrl"] == nctrl,
             "%s: static ctrl() sites (%d) equal executed [CTRL FIRED] (%d)"
             % (r, counts["ctrl"], nctrl))
        note(npass == e_pass and nctrl == e_ctrl,
             "%s: executed tallies match the expected %d/%d" % (r, e_pass, e_ctrl))
        note(len(cands) == e_cand,
             "%s: tautology candidates match the expected %d" % (r, e_cand))

    # ---- positive control: the scan MUST find the round-2 defect.  Without
    # this, a scan that silently stopped looking would report a clean r3.
    print("\n== positive control (the scan is not vacuous) ==")
    r2p = os.path.join(HERE, "verify_347_r2.py")
    _, _, c2 = scan(r2p)
    note(any(ln == 107 for _, ln, _ in c2),
         "the r2 candidate is at L107, the dead control review-r2 NEW-2 names")
    note(len(c2) >= 1, "the r2 scan finds at least one candidate (it found %d)" % len(c2))
    # and the same scan on the r3 pack must find none
    r3p = os.path.join(HERE, "verify_347_r3.py")
    _, _, c3 = scan(r3p)
    note(len(c3) == 0, "the r3 scan finds no candidate (NEW-2 is fixed)")
    src3 = open(r3p, "rb").read()
    lines3 = [l for l in src3.decode("utf-8").split("\n") if "or True" in l]
    # the phrase survives only inside the comment that records NEW-2's deletion;
    # it must never appear in executed code.  An earlier draft asserted a
    # self-evident identity here instead, which is itself a tautology.
    note(len(lines3) >= 1 and all(l.lstrip().startswith("#") for l in lines3),
         "every surviving 'or True' mention in r3 lies on a comment line (%d): %r"
         % (len(lines3), [l.strip()[:60] for l in lines3]))

    print("\nfailures: %d" % len(FAIL))
    for m in FAIL:
        print("  FAILED: %s" % m)
    print("AST SCAN %s" % ("PASS" if not FAIL else "FAIL"))
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
