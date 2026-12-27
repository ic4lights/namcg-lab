#!/usr/bin/env python3
"""Package 290 r2: mathematical checks behind items H05 (n=1 lead-in) and W01 (generator convention).
r2: the r1 H03/H04 block and its lowered-index tooth are removed with the items (review-r1 Finding 1).
Run: python proposals/290-batched-corrections-scan202/verify_290_r2.py"""
import sympy as sp

# --- H05: the displayed trace is the recorded n=1 vanishing-jump trace at tau_0=1+d, tau_1=1-d -------------
d, mu = sp.symbols('d mu', real=True)
t0, t1 = 1 + d, 1 - d
T = t0 * t1
c2, s2 = sp.cos(sp.pi * mu) ** 2, sp.sin(sp.pi * mu) ** 2
recorded_n1 = (T + 1 / T) * c2 - (t0 / t1 + t1 / t0) * s2          # appH display following "At n=1 ..."
displayed = c2 * (T + 1 / T) - 2 * (1 + d ** 2) / T * s2            # appH display preceded by the H05 lead-in
print('H05 display - recorded n=1 trace:', sp.simplify(recorded_n1 - displayed))
assert sp.simplify(recorded_n1 - displayed) == 0
s = sp.symbols('s')                                                  # s = sin^2(pi mu)
sol = sp.solve(sp.Eq((1 - s) * (T + 1 / T) - s * 2 * (1 + d ** 2) / T, 2), s)
print('H05 trace=2 root sin^2(pi delta) =', sp.simplify(sol[0]))
assert sp.simplify(sol[0] - d ** 4 / (4 + d ** 4)) == 0
# teeth: at n=2 the product over the 2n=4 rays is T=(1-d^2)^2, so the T=1-d^2 display is not the n=2 trace
print('H05 teeth: (1-d^2)^2 != 1-d^2 for d!=0:', sp.simplify((1 - d ** 2) ** 2 - T) != 0)

# --- W01: D = d - iA is unitary-covariant iff A Hermitian (so T^a Hermitian for real A^a) ------------------
a1, a2, a3 = sp.symbols('a1 a2 a3', real=True)
sx = sp.Matrix([[0, 1], [1, 0]]); sy = sp.Matrix([[0, -sp.I], [sp.I, 0]]); sz = sp.Matrix([[1, 0], [0, -1]])
A_herm = (a1 * sx + a2 * sy + a3 * sz) / 2                              # Hermitian generators sigma/2
X = -sp.I * A_herm                                                     # the generator of D: -iA
print('W01 Hermitian T: -iA anti-Hermitian (unitary connection):', sp.simplify(X + X.H) == sp.zeros(2))
A_anti = sp.I * A_herm                                                 # anti-Hermitian generators i sigma/2
X2 = -sp.I * A_anti
print('W01 teeth, anti-Hermitian T: -iA anti-Hermitian?', sp.simplify(X2 + X2.H) == sp.zeros(2))
assert sp.simplify(X + X.H) == sp.zeros(2) and sp.simplify(X2 + X2.H) != sp.zeros(2)
print('ALL CHECKS PASS')
