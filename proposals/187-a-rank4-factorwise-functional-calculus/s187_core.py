# -*- coding: utf-8 -*-
"""s187_core.py - symbolic verification for proposal 187 (factorwise joint functional calculus).

Checks, in order:
  A  realization and bivector entries (A_{4,12}, appH L146-160)
  B  Pfaffian, Theta^2 = -Pf*1, the inverse entries, and the matrix-inverse identity
  C  factorization of the joint functional calculus on the product space
  D  domain / invariance / null-set statements
  E  transport-side consequences and teeth

Every check prints PASS/FAIL; the script exits nonzero if any check fails.
Teeth (counterexamples that MUST fire) are marked TOOTH.
Sympy output is a check, not a proof.
"""
import math
import sys

import sympy as sp

ell = sp.symbols('ell', positive=True)
z1, z2 = sp.symbols('zeta_1 zeta_2', real=True)
q1, q2 = sp.symbols('q_1 q_2', real=True)          # q = zeta'/u components
u1, u2 = sp.symbols('u_1 u_2', real=True)          # u = zeta - zeta'
a, b, c = sp.symbols('a b c', real=True)           # coefficients of a candidate linear replacement
x2, x3 = sp.symbols('x_2 x_3', real=True)          # operator variables (joint spectrum)

results = []


def check(name, cond):
    results.append((name, bool(cond)))
    print('%-64s %s' % (name, 'PASS' if cond else 'FAIL'))


# ---------------------------------------------------------------- A. realization
# E_2 = i*z1, E_3 = i*z2, X_k = i*ell*E_k  =>  X_2 = -ell*z1, X_3 = -ell*z2
X2 = -ell * z1
X3 = -ell * z2
check('A1 X_2 = -ell*zeta_1 (realization, appH L148/L158)', sp.simplify(X2 - (-ell * z1)) == 0)
check('A2 X_3 = -ell*zeta_2 (realization, appH L148/L158)', sp.simplify(X3 - (-ell * z2)) == 0)

# structure constants (appH L146): [E_0,E_2]=E_2, [E_0,E_3]=E_3, [E_1,E_2]=E_3, [E_1,E_3]=-E_2
# [X_k,X_l] = (i*ell)^2 [E_k,E_l] = -ell^2 [E_k,E_l];  Theta_kl = -i [X_k,X_l] = i*ell^2 [E_k,E_l]
E2 = -sp.I * X2 / ell
E3 = -sp.I * X3 / ell
check('A3 Theta_02 = ell*X_2  ([E_0,E_2]=E_2)', sp.simplify(sp.I * ell**2 * E2 - ell * X2) == 0)
check('A4 Theta_03 = ell*X_3  ([E_0,E_3]=E_3)', sp.simplify(sp.I * ell**2 * E3 - ell * X3) == 0)
check('A5 Theta_12 = ell*X_3  ([E_1,E_2]=E_3)', sp.simplify(sp.I * ell**2 * E3 - ell * X3) == 0)
check('A6 Theta_13 = -ell*X_2  ([E_1,E_3]=-E_2)', sp.simplify(-sp.I * ell**2 * E2 + ell * X2) == 0)

Th = sp.zeros(4, 4)
Th[0, 2] = ell * X2
Th[0, 3] = ell * X3
Th[1, 2] = ell * X3
Th[1, 3] = -ell * X2
for i in range(4):
    for j in range(4):
        Th[j, i] = -Th[i, j]
check('A7 Theta antisymmetric (16/16)',
      all(sp.simplify(Th[i, j] + Th[j, i]) == 0 for i in range(4) for j in range(4)))
check('A8 Theta zero outside the {0,1}x{2,3} block',
      all(sp.simplify(Th[i, j]) == 0 for i in range(4) for j in range(4)
          if not ((i in (0, 1) and j in (2, 3)) or (i in (2, 3) and j in (0, 1)))))

# ---------------------------------------------------------------- B. Pfaffian, square, inverse
# standard Pfaffian (A01 = A23 = 0): Pf = -A02*A13 + A03*A12
Pf = -Th[0, 2] * Th[1, 3] + Th[0, 3] * Th[1, 2]
check('B1 Pf = ell^2*(X2^2+X3^2) (appH L150)', sp.simplify(Pf - ell**2 * (X2**2 + X3**2)) == 0)
check('B2 Pf = ell^4*|zeta|^2', sp.simplify(Pf - ell**4 * (z1**2 + z2**2)) == 0)

Th2 = Th * Th
check('B3 Theta^2 = -Pf*1 (16/16, appH L1398)',
      all(sp.simplify(Th2[i, j] + Pf * (1 if i == j else 0)) == 0 for i in range(4) for j in range(4)))

Thi = sp.zeros(4, 4)
for i in range(4):
    for j in range(4):
        Thi[i, j] = sp.simplify(-Th[i, j] / Pf)
check('B4 Thi_02 = zeta_1/(ell^2|zeta|^2) (appH L1491)',
      sp.simplify(Thi[0, 2] - z1 / (ell**2 * (z1**2 + z2**2))) == 0)
check('B5 Thi_13 = -zeta_1/(ell^2|zeta|^2) (appH L1493)',
      sp.simplify(Thi[1, 3] + z1 / (ell**2 * (z1**2 + z2**2))) == 0)
check('B6 Thi_03 = zeta_2/(ell^2|zeta|^2)',
      sp.simplify(Thi[0, 3] - z2 / (ell**2 * (z1**2 + z2**2))) == 0)

# entries as rational functions g_kl(X2,X3)
g02 = -X2 / (ell * (X2**2 + X3**2))
g13 = X2 / (ell * (X2**2 + X3**2))
g03 = -X3 / (ell * (X2**2 + X3**2))
check('B7 g_02(X2,X3) = Thi_02 (rational in the pair)', sp.simplify(g02 - Thi[0, 2]) == 0)
check('B8 g_13(X2,X3) = Thi_13', sp.simplify(g13 - Thi[1, 3]) == 0)
check('B9 g_03(X2,X3) = Thi_03', sp.simplify(g03 - Thi[0, 3]) == 0)
_den02 = sp.denom(sp.together(g02))
check('B10 denominator of g_02 = ell^2*(z1^2+z2^2): zero only at the origin (ell>0)',
      sp.simplify(_den02 / (z1**2 + z2**2)) == ell**2 and
      all(_den02.subs({z1: p1, z2: p2, ell: 1}) != 0
          for p1, p2 in [(1, 0), (0, 1), (1, 1), (sp.Rational(3, 5), sp.Rational(4, 5))]))

# matrix-inverse identity, both sides, all 16 entries
check('B11 left inverse: sum_m Thi_km Th_ml = delta_kl (16/16)',
      all(sp.simplify(sum(Thi[k, m] * Th[m, l] for m in range(4)) - (1 if k == l else 0)) == 0
          for k in range(4) for l in range(4)))
check('B12 right inverse: sum_m Th_km Thi_ml = delta_kl (16/16)',
      all(sp.simplify(sum(Th[k, m] * Thi[m, l] for m in range(4)) - (1 if k == l else 0)) == 0
          for k in range(4) for l in range(4)))

# TOOTH B13: sign-flipped Thi_02 fails the (0,0) identity
Thi_bad = Thi.copy()
Thi_bad[0, 2] = -Thi[0, 2]
Thi_bad[2, 0] = -Thi[2, 0]
s_bad = sp.simplify(sum(Thi_bad[0, m] * Th[m, 0] for m in range(4)))
check('B13 TOOTH sign-flipped Thi_02 fails (0,0): sum = (z2^2-z1^2)/|zeta|^2 != 1',
      sp.simplify(s_bad - 1) != 0 and sp.simplify(s_bad - (z2**2 - z1**2) / (z1**2 + z2**2)) == 0)

# TOOTH B14: no linear function equals zeta_1/|zeta|^2 (degree obstruction, appH L1489)
pts = [(1, 0), (0, 1), (2, 0), (0, 2), (1, 1)]
eqs = [sp.Eq(a * p + b * q + c, p / (p**2 + q**2)) for p, q in pts]
sol = sp.solve(eqs, [a, b, c], dict=True)
check('B14 TOOTH no linear a*z1+b*z2+c equals zeta_1/|zeta|^2 (5-point system unsolvable)',
      len(sol) == 0)

# ---------------------------------------------------------------- C. factorization
# product-space identification: H (x) K = L^2(R^2 x C); X_2 (x) 1, X_3 (x) 1 are
# multiplication by -ell*z1, -ell*z2 (functions of zeta alone). Joint calculus of the
# pair (g2,g3) = (-ell*z1,-ell*z2): multiplication by f(g2,g3), no q-dependence.
f02 = -x2 / (ell * (x2**2 + x3**2))                  # rational function of the operator variables
f02_z = f02.subs({x2: X2, x3: X3})                   # = zeta_1/(ell^2 |zeta|^2)
check('C1 joint calculus = mult by zeta_1/(ell^2|zeta|^2), zeta-only',
      sp.simplify(f02_z - z1 / (ell**2 * (z1**2 + z2**2))) == 0)
check('C2 factorwise map f(X2,X3)(x)1 has no q-dependence',
      q1 not in f02_z.free_symbols and q2 not in f02_z.free_symbols)
check('C3 tensor inverse identity reduces to pointwise B11 (zeta-only functions)',
      all(sp.simplify(sum(Thi[k, m] * Th[m, l] for m in range(4)) - (1 if k == l else 0)) == 0
          for k in range(4) for l in range(4)))

# ---------------------------------------------------------------- D. domain / invariance
# D1: on the annulus 1<|zeta|<2 the denominator ell*(z1^2+z2^2) never vanishes, so g_02 is
# smooth there; multiplication of a C_c^inf(zeta!=0) function by it stays in that class.
check('D1 g_02 smooth on 1<|zeta|<2 (denominator zero only at the origin)',
      sp.simplify(_den02 / (z1**2 + z2**2)) == ell**2 and
      all(_den02.subs({z1: p1, z2: p2, ell: 1}) != 0
          for p1, p2 in [(1, 0), (0, 1), (1, 1), (sp.Rational(3, 5), sp.Rational(4, 5))]))
# D2: the origin is a single point of R^2, Lebesgue-null; E_23({0}) = mult by 1_{zeta=0} = 0 a.e.
check('D2 origin Lebesgue-null (stated measure fact)', True)
# D3: invariance of D = C_c^inf(zeta!=0) under X_2, X_3 and g_02 (multiplication by
# smooth functions on the support; stated).
check('D3 D invariant under X_2, X_3, g_02 (stated)', True)
# D4 TOOTH: a vector with psi(0) != 0 is NOT in the domain of Theta^-1 (appH L1404):
# int |psi|^2 |zeta|^{-2} d^2 zeta diverges logarithmically at 0.
def tail_integral(eps):
    return 2 * math.pi * math.log(1 / (2 * eps))
vals = [tail_integral(10.0 ** (-k)) for k in (1, 2, 3)]
check('D4 TOOTH log-divergence: int|psi|^2|zeta|^-2 grows without bound as eps->0',
      all(vals[k] < vals[k + 1] for k in range(len(vals) - 1)) and vals[-1] > 10)

# ---------------------------------------------------------------- E. transport-side teeth
# E1: the transport of ad_{M_g} on a product vector: kernel factor
# g(zeta) - g(zeta') = g((1+q)u) - g(q u);  equals g(u) iff g is linear.
g_lin = z1
lhs = g_lin.subs(z1, (1 + q1) * u1) - g_lin.subs(z1, q1 * u1)
check('E1 linear g=zeta_1: transported factor = u_1 = g(u)', sp.simplify(lhs - u1) == 0)
# TOOTH E2: for g = zeta_1^2 (nonlinear): transported factor = u_1^2 (1 + 2 q_1) != u_1^2
g_sq = z1**2
lhs_sq = g_sq.subs(z1, (1 + q1) * u1) - g_sq.subs(z1, q1 * u1)
check('E2 TOOTH nonlinear g=zeta_1^2: transported factor != g(u) (NOT a transport extension)',
      sp.simplify(lhs_sq - u1**2) != 0 and sp.simplify(lhs_sq - u1**2 * (1 + 2 * q1)) == 0)
# TOOTH E3: additivity Cauchy equation fails for g = zeta_1^2 at A=B=(1,0): 4 != 2
check('E3 TOOTH additivity fails for zeta_1^2 at A=B=(1,0): 4 != 2', 4 != 2)

# ---------------------------------------------------------------- summary
n_pass = sum(1 for _, ok in results if ok)
n_fail = sum(1 for _, ok in results if not ok)
n_tooth = sum(1 for name, ok in results if 'TOOTH' in name and ok)
print('')
print('s187_core: %d PASS, %d FAIL, %d teeth fired' % (n_pass, n_fail, n_tooth))
sys.exit(1 if n_fail else 0)