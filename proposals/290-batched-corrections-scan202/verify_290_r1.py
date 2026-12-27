#!/usr/bin/env python3
"""Package 290 r1: mathematical checks behind items H03/H04 (index placement), H05 (n=1 lead-in) and W01
(generator convention). Run: python proposals/290-batched-corrections-scan202/verify_290_r1.py"""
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

# --- H03/H04: -Delta_K = h_{mu nu} ad_{x^mu} ad_{x^nu}, K = theta0^T h theta0 (symbols) -------------------
# Weyl symbol of ad_{x^mu} is i theta0^{mu alpha} d_alpha; check on a plane wave e^{i k.y}
th = sp.Matrix(4, 4, lambda i, j: sp.Symbol('th%d%d' % (min(i, j), max(i, j))) * (1 if i < j else -1 if i > j else 0))
h = sp.Matrix(4, 4, lambda i, j: sp.Symbol('h%d%d' % (min(i, j), max(i, j))))
k = sp.Matrix(sp.symbols('k0:4'))
ad = [sp.I * sum(th[m, a] * sp.I * k[a] for a in range(4)) for m in range(4)]   # ad_{x^mu} on e^{ik.y}
lhs = sum(h[m, n] * ad[m] * ad[n] for m in range(4) for n in range(4))
K = th.T * h * th
minus_DeltaK = (k.T * K * k)[0]                                        # -Delta_K e^{iky} = k K k e^{iky}
print('H03/H04 h_{mu nu} ad_{x^mu} ad_{x^nu} - (-Delta_K):', sp.expand(lhs - minus_DeltaK))
assert sp.expand(lhs - minus_DeltaK) == 0
# teeth: reading ad^x_mu literally as ad of the lowered x_mu = h_{mu nu} x^nu gives theta^T h^3 theta, not K
adlow = [sum(h[m, n] * ad[n] for n in range(4)) for m in range(4)]
lhs_low = sum(h[m, n] * adlow[m] * adlow[n] for m in range(4) for n in range(4))
tooth = sp.expand(lhs_low - minus_DeltaK) != 0
print('H03 teeth: lowered-index reading differs from -Delta_K for generic h:', tooth)
assert tooth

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
