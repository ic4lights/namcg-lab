"""AST scan of the ok()/ctrl() condition arguments in the 347 verification packs.

Purpose
-------
review-r2 NEW-2 found that `verify_347_r2.py` L106-107 carries a control that
cannot fail:

    ctrl("anchor uniqueness is load-bearing (a one-byte edit destroys it)",
         (b[:-1] + bytes([b[-1] ^ 0x01])).count(ANCHOR) == 1 or True)

`X == 1 or True` is unconditionally true.  This script reproduces that finding
from the AST, shows that the round-3 pack contains no such candidate, and -- new
in round 4 -- shows that the scan still fires on the round-4 pack when a
tautology of either flagged class is injected into it.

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

Scope of the walker, and the known false positive it does NOT have
-----------------------------------------------------------------
The walker recurses through `BoolOp` values only; it does NOT descend into
lambdas, comprehensions or call arguments.  That is deliberate and it is
pinned below rather than assumed:

  * descending into everything produces one false positive on every round that
    contains the G1a predicate pair `Pvec(lambda y: False, e) == [Q(0)] * len(LAM)
    and Pvec(lambda y: True, e) == [Q(1)] * len(LAM)` (r1 L154, r2 L170,
    r3 L196, r4 L219-221).  The `True` there is a PREDICATE passed to `Pvec`,
    not a condition; both sides are genuine computations and the check can fail.
  * `deep_scan` below locates that node, proves it lies inside an `ast.Lambda`,
    and asserts it is the ONLY deep candidate on r4.  So the shallow walker's
    0 candidates on r4 is not a scan that stopped looking one level down.

Because the walker cannot see inside comprehensions, the round-4 dispatch also
requires every `ctrl` condition to be READ.  `ctrl_shapes` below prints the
top-level structure of all 32 round-4 ctrl conditions and asserts that none of
them contains an `Or` node at any depth -- the class the walker flags.  Reading
the printed table is part of the reproduction pack.

Not flagged, and why
--------------------
  * Symbolic non-vanishing tests such as `sp.simplify(x) != 0`.  These are not
    syntactic tautologies; whether they can fail is a mathematical question
    (review-r2 NEW-4 was exactly that question for one disjunctive control), and
    it is answered by reading the control, not by an AST walk.  In round 4 every
    such test in G3t is additionally backed by an explicit exact-rational
    witness value printed in the run output, so a reader can see the nonzero
    number rather than trust a failed simplification.
  * `assert`-style guards inside the generator; those live in
    `make_payload_347_r4.py` and are covered there by `must_fire`, which
    requires the guarded function to RAISE for the control to count as fired.

Output-hash pin: round-4 change
-------------------------------
Round 3 asserted the RAW sha1 of `output_verify_347_r3.txt`
(d810d3143cb01da21348a7d276bf743717f9265e).  That file carries wall-clock
timings, which are machine-load dependent -- review-r3's own re-run of the r3
pack gave G8 167.2 s against 167.5 s and a 203.6 s total against 206.8 s -- so
the raw hash is not an invariant and a legitimate re-run breaks it.  Round 4
therefore asserts the sha1 of the TIMING-NORMALIZED text (every `[N.Ns]` header
stamp and the `elapsed` line replaced by a fixed token) and merely REPORTS the
raw hash, so that review-r3's pinned value stays auditable.  The normalized pin
is strictly stronger than a counts-only check: it fixes every character of the
persisted run except the timings.

Run
---
    cd "C:/Users/redgi/Projects/namcg-lab@gpu"
    python -I proposals/347-presentation-a-algebra-assembly/ast_scan_347_r4.py

Exit code 0 and the printed invariants below are the expected output.  This
script reads files only; it writes nothing and imports nothing from the
repository.
"""

import ast
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# --------------------------------------------------------------------------
# pins: the inputs are read-only and their identity is asserted, so the scan
# cannot silently move to a different file.
#
# EXPECT[round] = (reserved, reserved, executed PASS, executed CTRL, candidates)
# SRC_SHA       = sha1 of verify_347_<r>.py
# OUT_RAW       = sha1 of the persisted output as written (reported, r3 pin kept)
# OUT_NORM      = sha1 of the output with wall-clock timings normalized (asserted)
# --------------------------------------------------------------------------
EXPECT = {
    "r1": (None, None, 229, 13, 0),
    "r2": (None, None, 274, 25, 2),
    "r3": (None, None, 278, 27, 0),
    "r4": (None, None, 282, 32, 0),
}

SRC_SHA = {
    "r1": None,
    "r2": "5cceaa47a153f6d13ddc16d10ac6ddcbc7a2d4ff",
    "r3": "8279e28461f8b5ac6671616bf6949c4e084dd042",
    "r4": "eb36009fd752eb4d74ec21f490dfe7011b7ea009",
}

OUT_RAW = {
    "r2": "9b991715fbbc0d913718687d5be465212069c08e",
    "r3": "d810d3143cb01da21348a7d276bf743717f9265e",
    "r4": "bd2fbd1b846b328e7211a72dacd0f087db35a326",
}

OUT_NORM = {
    "r2": "b1c9ef7867157120bfa8394fdc5131daea7e30e6",
    "r3": "5614404b8f9fe5251ed76fa729fbdddb231cca41",
    "r4": "d9072090ed1dfd3b6e1f2eca3f997a2fea57d7b9",
}

ROUNDS = ("r1", "r2", "r3", "r4")
FAIL = []


def note(cond, msg):
    print("  [%s] %s" % ("PASS" if cond else "FAIL", msg))
    if not cond:
        FAIL.append(msg)


def normalize(raw):
    """Replace wall-clock timings by a fixed token; everything else is untouched."""
    n = re.sub(rb"\[[0-9]+\.[0-9]+s\]", b"[T]", raw)
    n = re.sub(rb"elapsed([ \t\r\n]*): [0-9]+\.[0-9]+s", rb"elapsed\1: T", n)
    return n


def _shallow_rec(e, who, cands, depth=0):
    """The round-2/round-3 walker, unchanged: BoolOp values only."""
    if depth > 12:
        return
    if isinstance(e, ast.BoolOp):
        for v in e.values:
            _shallow_rec(v, who, cands, depth + 1)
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


def _deep_rec(e, cands, depth=0, in_lambda=False):
    """A deliberately over-broad walker, used ONLY to pin the false positive."""
    if depth > 25:
        return
    if isinstance(e, ast.Lambda):
        in_lambda = True
    if isinstance(e, ast.BoolOp):
        if isinstance(e.op, ast.Or):
            for v in e.values:
                if isinstance(v, ast.Constant) and bool(v.value):
                    cands.append((e.lineno, "Or with a truthy constant", in_lambda))
        elif isinstance(e.op, ast.And):
            for v in e.values:
                if isinstance(v, ast.Constant) and not bool(v.value):
                    cands.append((e.lineno, "And with a falsy constant", in_lambda))
    elif isinstance(e, ast.Constant) and e.value is True:
        cands.append((getattr(e, "lineno", 0), "bare True literal", in_lambda))
    for ch in ast.iter_child_nodes(e):
        _deep_rec(ch, cands, depth + 1, in_lambda)


def scan_text(text):
    """(counts, candidates) for the ok()/ctrl() condition arguments in `text`."""
    tree = ast.parse(text)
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
        _shallow_rec(n.args[1], who, cands)
    return counts, cands


def scan(path):
    src = open(path, "rb").read()
    counts, cands = scan_text(src.decode("utf-8"))
    return src, counts, cands


def ctrl_shapes(path):
    """(lineno, top-level structure, any-depth Or, any-depth And) for every ctrl."""
    text = open(path, "rb").read().decode("utf-8")
    tree = ast.parse(text)
    rows = []
    for n in ast.walk(tree):
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "ctrl":
            cond = n.args[1] if len(n.args) > 1 else None
            has_or = any(isinstance(x, ast.BoolOp) and isinstance(x.op, ast.Or)
                         for x in ast.walk(cond) if isinstance(x, ast.expr)) if cond is not None else False
            has_and = any(isinstance(x, ast.BoolOp) and isinstance(x.op, ast.And)
                          for x in ast.walk(cond) if isinstance(x, ast.expr)) if cond is not None else False
            rows.append((n.lineno, type(cond).__name__ if cond is not None else "?",
                         has_or, has_and))
    return sorted(rows)


def main():
    for r in ROUNDS:
        vp = os.path.join(HERE, "verify_347_%s.py" % r)
        op = os.path.join(HERE, "output_verify_347_%s.txt" % r)
        if not os.path.exists(vp):
            print("\n== %s: verify_347_%s.py not present, skipped ==" % (r, r))
            continue
        src, counts, cands = scan(vp)
        raw = open(op, "rb").read() if os.path.exists(op) else b""
        out = raw.decode("utf-8", errors="replace")
        npass, nctrl = out.count("[PASS]"), out.count("[CTRL FIRED]")
        _res, _res2, e_pass, e_ctrl, e_cand = EXPECT[r]
        print("\n== %s ==" % r)
        print("  src %d B  sha1 %s" % (len(src), hashlib.sha1(src).hexdigest()))
        print("  AST      ok=%d  ctrl=%d" % (counts["ok"], counts["ctrl"]))
        print("  executed PASS=%d  CTRL=%d" % (npass, nctrl))
        print("  out raw  %d B  sha1 %s   (reported, not asserted: carries timings)"
              % (len(raw), hashlib.sha1(raw).hexdigest()))
        nrm = normalize(raw)
        print("  out norm %d B  sha1 %s   (asserted)" % (len(nrm), hashlib.sha1(nrm).hexdigest()))
        print("  tautology candidates: %d  %s" % (len(cands), cands))
        if SRC_SHA.get(r):
            note(hashlib.sha1(src).hexdigest() == SRC_SHA[r],
                 "%s source hash matches the pinned input" % r)
        if OUT_RAW.get(r):
            print("  [INFO] %s raw output sha1 matches the value carried in OUT_RAW: %s"
                  % (r, hashlib.sha1(raw).hexdigest() == OUT_RAW[r]))
        if OUT_NORM.get(r):
            note(hashlib.sha1(nrm).hexdigest() == OUT_NORM[r],
                 "%s timing-normalized output hash matches the persisted run" % r)
        # ctrl is one-to-one: no control sits inside a loop and none is skipped
        note(counts["ctrl"] == nctrl,
             "%s: static ctrl() sites (%d) equal executed [CTRL FIRED] (%d)"
             % (r, counts["ctrl"], nctrl))
        note(npass == e_pass and nctrl == e_ctrl,
             "%s: executed tallies match the expected %d/%d" % (r, e_pass, e_ctrl))
        note(len(cands) == e_cand,
             "%s: tautology candidates match the expected %d" % (r, e_cand))

    # ---- positive control 1: the scan MUST find the round-2 defect.  Without
    # this, a scan that silently stopped looking would report a clean r3/r4.
    print("\n== positive control 1 (the scan is not vacuous: the r2 defect) ==")
    r2p = os.path.join(HERE, "verify_347_r2.py")
    _, _, c2 = scan(r2p)
    note(any(ln == 107 for _, ln, _ in c2),
         "the r2 candidate is at L107, the dead control review-r2 NEW-2 names")
    note(len(c2) >= 1, "the r2 scan finds at least one candidate (it found %d)" % len(c2))
    r3p = os.path.join(HERE, "verify_347_r3.py")
    _, _, c3 = scan(r3p)
    note(len(c3) == 0, "the r3 scan finds no candidate (NEW-2 is fixed)")
    src3 = open(r3p, "rb").read()
    lines3 = [l for l in src3.decode("utf-8").split("\n") if "or True" in l]
    note(len(lines3) >= 1 and all(l.lstrip().startswith("#") for l in lines3),
         "every surviving 'or True' mention in r3 lies on a comment line (%d): %r"
         % (len(lines3), [l.strip()[:60] for l in lines3]))

    # ---- positive control 2: injected tautologies on the ROUND-4 pack.  The
    # two flagged classes are each injected into a real G3t control, in memory,
    # and the scan must find them at that control's line.  No file is written.
    print("\n== positive control 2 (injected tautologies on the r4 pack) ==")
    r4p = os.path.join(HERE, "verify_347_r4.py")
    r4src = open(r4p, "rb").read().decode("utf-8")
    _c4, c4 = scan_text(r4src)
    note(len(c4) == 0, "the unmutated r4 pack finds no candidate (it found %d)" % len(c4))

    MUT_A_OLD = "     all(v != 0 for row in tWWRS for v in row),\n"
    MUT_A_NEW = "     all(v != 0 for row in tWWRS for v in row) or True,\n"
    MUT_B_OLD = ("     sp.simplify(sp.expand(tRES[0] - ttTIL[1])) != 0\n"
                 "     and sp.simplify(sp.expand(tRES[1] - ttTIL[0])) != 0,\n")
    MUT_B_NEW = "     True,\n"
    # `X or True` is flagged by BOTH rules (the Or carries a truthy constant, and
    # the walker also sees the bare True among the Or's values), so injection A
    # must add two candidates and injection B exactly one.  Asserting "one for
    # both" would have been a wrong pin, not a stronger one.
    for label, old, new, want, nadd in (
            ("Or-with-truthy-constant", MUT_A_OLD, MUT_A_NEW, "Or with a truthy constant", 2),
            ("bare-True-literal", MUT_B_OLD, MUT_B_NEW, "bare True literal", 1)):
        note(r4src.count(old) == 1, "injection anchor for %s occurs exactly once" % label)
        mut = r4src.replace(old, new, 1)
        line_no = r4src[:r4src.index(old)].count("\n") + 1
        _cm, cm = scan_text(mut)
        base = {(w, l, m) for w, l, m in c4}
        added = [c for c in cm if c not in base]
        note(any(a[2] == want and a[1] == line_no and a[0] == "ctrl" for a in added),
             "injecting %s into the r4 G3t control at L%d is caught at L%d: %s"
             % (label, line_no, line_no, added))
        note(len(added) == nadd,
             "the %s injection adds exactly %d candidate(s) (got %d): %s"
             % (label, nadd, len(added), added))
        note(len(cm) == len(c4) + nadd,
             "the %s injection moves the r4 total %d -> %d" % (label, len(c4), len(cm)))

    # ---- positive control 3: every r4 ctrl condition is READ, and none contains
    # the Or class the walker flags.  The table is printed for the reviewer.
    print("\n== positive control 3 (all 32 r4 ctrl conditions, read by structure) ==")
    rows = ctrl_shapes(r4p)
    note(len(rows) == 32, "the r4 pack has 32 ctrl sites (got %d)" % len(rows))
    for ln, top, hor, hand in rows:
        print("    L%-5d %-12s Or=%-5s And=%s" % (ln, top, hor, hand))
    note(not any(hor for _, _, hor, _ in rows),
         "no r4 ctrl condition contains an Or node at any depth")
    # The census is the point of this control: a condition that cannot be
    # satisfied by a disjunction.  Every r4 ctrl condition is a Compare, a Call
    # (an all()/any() over an exact test) or an And-BoolOp; none is an Or and
    # none is a bare constant.  The counts are reported, not pinned, because the
    # claim is the absence of the Or class, not a ratio.
    n_and = sum(1 for _, _, _, hand in rows if hand)
    n_cmp = sum(1 for _, top, _, _ in rows if top == "Compare")
    n_call = sum(1 for _, top, _, _ in rows if top == "Call")
    note(n_and + n_cmp + n_call == len(rows),
         "every r4 ctrl condition is Compare (%d), Call (%d) or And-BoolOp (%d); "
         "none is an Or or a constant" % (n_cmp, n_call, n_and))
    g3t = [r for r in rows if 630 <= r[0] <= 660]
    note(len(g3t) == 5 and not any(r[2] for r in g3t)
         and all(r[1] in ("Compare", "Call", "BoolOp") for r in g3t),
         "the 5 new G3t ctrl conditions (L%s) contain no Or" % [r[0] for r in g3t])

    # ---- positive control 4: the walker's scope limit is pinned, not assumed.
    print("\n== positive control 4 (the deep-walker false positive is a lambda predicate) ==")
    tree = ast.parse(r4src)
    deep = []
    for n in ast.walk(tree):
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) \
                and n.func.id in ("ok", "ctrl") and len(n.args) > 1:
            _deep_rec(n.args[1], deep)
    note(len(deep) == 1, "the deep walker finds exactly one candidate on r4 (got %d)" % len(deep))
    if deep:
        ln, msg, inlam = deep[0]
        note(msg == "bare True literal", "the deep candidate is the bare-True class: %s" % msg)
        note(inlam, "the deep candidate's True lies inside an ast.Lambda (a predicate, not a condition)")
        note(ln in (219, 220, 221), "the deep candidate is the G1a Pvec(lambda y: True, e) pair at L%d" % ln)
    note(not any(m == "Or with a truthy constant" for _, m, _ in deep),
         "the deep walker finds no Or-with-truthy-constant on r4")

    print("\nfailures: %d" % len(FAIL))
    for m in FAIL:
        print("  FAILED: %s" % m)
    print("AST SCAN %s" % ("PASS" if not FAIL else "FAIL"))
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())