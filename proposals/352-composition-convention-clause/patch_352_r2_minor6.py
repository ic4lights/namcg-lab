"""patch_352_r2_minor6.py -- make the pairing convention explicit where the two
rules are defined, per review-r1.md MINOR-6.

The review's point: group D's one-sided rule contracts the derivative indices
with theta_0, while group H's antisymmetrized product pairs them with the
Kronecker delta.  A reader comparing D1 with H3 will otherwise think they share
a pairing.  The conclusions are pairing-independent, but the pack did not say so.

This patch adds a docstring note to each of the two definitions.  It changes no
computation: both docstrings are inert, and the check counts must come out at
100 and 77 exactly as before.  If they do not, the patch is wrong and is reverted.

Idempotent.  RUN:
  python -I scripts/run_capped.py --timeout 120 -- python -I proposals/352-composition-convention-clause/patch_352_r2_minor6.py
"""
import hashlib
import os
import sys

HERE = os.path.join("proposals", "352-composition-convention-clause")
FAILS = []


def say(cond, name, detail=""):
    if not cond:
        FAILS.append(name)
    print(("  OK    " if cond else "  FAIL  ") + name + (("  | " + detail) if detail else ""))


def sha1(p):
    return hashlib.sha1(open(os.path.join(HERE, p), "rb").read()).hexdigest()


# ---------------------------------------------------------------- verify_352_r1.py
P1 = "verify_352_r1.py"
OLD1 = (
    "    THIS IS NOT THE MOYAL / WEYL PRODUCT.  The genuine one is antisymmetrized and\n"
    "    is implemented as moyal_anti in verify_352_r1_weyl.py; see group H there.  The\n"
    "    two agree only when the left factor has no k-dependence.\"\"\"\n"
)
NEW1 = (
    "    THIS IS NOT THE MOYAL / WEYL PRODUCT.  The genuine one is antisymmetrized and\n"
    "    is implemented as moyal_anti in verify_352_r1_weyl.py; see group H there.  The\n"
    "    two agree only when the left factor has no k-dependence.\n"
    "\n"
    "    PAIRING (review-r1.md MINOR-6): the index pairs (al[i], be[i]) below are\n"
    "    contracted with th = theta_0.  moyal_anti in verify_352_r1_weyl.py instead\n"
    "    pairs the SAME index with the Kronecker delta, so D1 and H3 are NOT two\n"
    "    evaluations of one bilinear map and must not be compared as if they were.\n"
    "    What D1 asserts IS pairing-free: for a y-independent left factor every\n"
    "    n>=1 term of THIS rule carries a y-derivative of the left factor, so it\n"
    "    vanishes for every choice of th and the product is pointwise.  D1c is\n"
    "    evaluated at th = theta_0 and its non-vanishing is a statement about that\n"
    "    th, not about the rule in general.  D1e compares the pointwise product\n"
    "    with the directly computed standard symbol, and that comparison uses no\n"
    "    th at all.\n"
    "    \"\"\"\n"
)

# ---------------------------------------------------------------- verify_352_r1_weyl.py
P2 = "verify_352_r1_weyl.py"
OLD2 = (
    "        (partial_k^be partial_y^al f) (partial_y^be partial_k^al g).\"\"\"\n"
)
NEW2 = (
    "        (partial_k^be partial_y^al f) (partial_y^be partial_k^al g).\n"
    "\n"
    "    PAIRING (review-r1.md MINOR-6): the index al is shared by the y-derivative\n"
    "    on f and the k-derivative on g with no theta_0 in between, i.e. the pair is\n"
    "    contracted with the Kronecker delta.  The one-sided rule moyal_ps in\n"
    "    verify_352_r1.py contracts the same positions with theta_0, so group D and\n"
    "    group H are different bilinear maps and a comparison between D1 and H3 is\n"
    "    a comparison of two rules, not of two evaluations of one.  The load-bearing\n"
    "    comparisons in this file (the exact operator product against each rule) are\n"
    "    pairing-free: they are computed from the operators, not from a symbol rule.\n"
    "    \"\"\"\n"
)

for path, old, new, tag in ((P1, OLD1, NEW1, "MINOR-6 note in verify_352_r1.py"),
                            (P2, OLD2, NEW2, "MINOR-6 note in verify_352_r1_weyl.py")):
    print("=" * 78)
    print(tag)
    print("=" * 78)
    print("  pre-edit sha1 %s" % sha1(path))
    b = open(os.path.join(HERE, path), "rb").read()
    t = b.decode("utf-8")
    if new in t:
        say(True, "already applied (idempotent)", "no write")
        continue
    ob = old.encode("utf-8")
    say(b.count(ob) == 1, "the anchor docstring tail occurs exactly once",
        "count=%d" % b.count(ob))
    if b.count(ob) != 1:
        continue
    t2 = t.replace(old, new, 1)
    say(t2 != t, "the docstring changed")
    open(os.path.join(HERE, path), "wb").write(t2.encode("utf-8"))
    print("  post-edit sha1 %s" % sha1(path))

print("")
print("FAILURES: %d" % len(FAILS))
for f in FAILS:
    print("   " + f)
print("VERDICT   : " + ("ALL OK" if not FAILS else "FAILURES PRESENT"))
sys.exit(1 if FAILS else 0)