# diag_340_r1.py - diagnostic only, not a check of the proposal.
# Loads the helper block of verify_340_r1.py (lines 1..203, everything before the
# 2D model section) and evaluates the Moyal remainder
#     R^mu = h^mu - h_poisson^mu
# for two 4D profiles, so the 4D "controls have teeth" assertion in the
# verification script can use a profile with a genuinely nonzero remainder instead
# of a coincidental cancellation.
#
#   python -I diag_340_r1.py
#
# Expected output: cand1 (the profile previously used by S6c) gives R = 0 for all
# four components (a coincidence of the two theta blocks), while cand2
# (g = z1^3, a = (0, z0^3, 0, 0)) gives R^0 = 9 z0^2 z1^2 - 3/2 != 0 with all other
# components zero, with h^0 = 3/2 - 9 z0^2 z1^2 (hand computation, proposal-r1.md Sec. 4.4).

import io

SRC = io.open("verify_340_r1.py", encoding="utf-8").read().split("\n")
ns = {}
exec(compile("\n".join(SRC[:203]), "verify_340_r1_helpers", "exec"), ns)

symbol_series = ns["symbol_series"]
h_formula = ns["h_formula"]
h_poisson = ns["h_poisson"]
make_theta = ns["make_theta"]
_total_degree = ns["_total_degree"]

import sympy as sp
from sympy import expand

z0, z1, z2, z3 = sp.symbols("z0 z1 z2 z3")
Z = [z0, z1, z2, z3]
TH4 = make_theta(4, [(0, 1), (2, 3)])
NMAX4 = 8


def report(tag, g, a):
    sig = symbol_series(g, a, TH4, Z, NMAX4)
    hf = h_formula(g, a, TH4, NMAX4, Z, 4)
    hp = h_poisson(g, a, TH4, Z, 4)
    R = [expand(sig[mu][2] - hp[mu]) for mu in range(4)]
    hok = all(expand(sig[mu][2] - hf[mu]) == 0 for mu in range(4))
    deg_a = max(_total_degree(x, Z) for x in a)
    print("%s  deg g=%d deg a=%d  h-formula exact: %s" % (tag, _total_degree(g, Z), deg_a, hok))
    print("   h        =", [str(x) for x in hf])
    print("   h_poisson=", [str(x) for x in hp])
    print("   R        =", [str(r) for r in R])
    print("   R nonzero:", any(r != 0 for r in R))
    return R


# cand1: the profile currently used by S6c in the verification script
report("cand1 (current S6c)", z0 ** 2 * z1 + z2 ** 3 / 3 + z3 * z2 ** 2,
       [z0 ** 3, z1 * z2 ** 2, z0 * z1, z2 * z3])

# cand2: single-block profile, hand-checkable (see header)
report("cand2 (teeth)", z1 ** 3, [0, z0 ** 3, 0, 0])
