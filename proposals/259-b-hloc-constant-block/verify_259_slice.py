"""Item 259 - mean curvature of the slice x^2 = 0 on the first-order class of item 256 (exact, sympy).

Setting (appH, paragraph on small balls in a reflection plane): constant block Theta^{12}=th1, Theta^{34}=th2,
omega = omega_bar + eps F, F = d varpi, Theta = omega^{-1} (so dTheta = -Theta F Theta), G^{-1} = Theta Theta^T,
tau = Theta_bar^{ab} F_ab (tau = 0 <=> delta rho = 0), J^nu = Theta_bar^{mu a} d_a dTheta^{mu nu}.
Claim tested: on polynomial varpi (degree <= DEG) with tau = 0 and J = 0 identically, the first-order mean
curvature dK of the slice x^2 = 0 for the metric G is NOT identically zero on the slice (so the order-LUV kink term
of item 259 does not vanish on the item-256 stationarity directions), and it vanishes on directions whose
coefficient data are even under x^2 -> -x^2 (control).  sigma = ln(rho/sqrt G) = -ln rho (sqrt G = rho^2) is
checked symbolically, so kappa_sigma = 0 on tau = 0.
Run: python verify_259_slice.py [--deg 3] [--th1 1] [--th2 2]
"""
import argparse, random
import sympy as sp
ap = argparse.ArgumentParser(); ap.add_argument('--deg', type=int, default=3)
ap.add_argument('--th1', default='1'); ap.add_argument('--th2', default='2'); a = ap.parse_args()
x = sp.symbols('x1:5', real=True); eps = sp.Symbol('eps')
th1, th2 = sp.Rational(a.th1), sp.Rational(a.th2)
Tb = sp.Matrix([[0, th1, 0, 0], [-th1, 0, 0, 0], [0, 0, 0, th2], [0, 0, -th2, 0]])
wb = Tb.inv()
# sqrt G = rho^2 check (generic constant antisymmetric Theta)
tt = sp.symbols('t12 t13 t14 t23 t24 t34')
Tg = sp.Matrix([[0, tt[0], tt[1], tt[2]], [-tt[0], 0, tt[3], tt[4]], [-tt[1], -tt[3], 0, tt[5]], [-tt[2], -tt[4], -tt[5], 0]])
detGinv = sp.factor((Tg*Tg.T).det()); pf = tt[0]*tt[5] - tt[1]*tt[4] + tt[2]*tt[3]
print("det G^{-1} - Pf(Theta)^4 =", sp.simplify(detGinv - pf**4), " (so sqrt G = 1/Pf^2 = rho^2, sigma = -ln rho)")
# polynomial varpi
mons = [sp.Mul(*[x[i]**e[i] for i in range(4)]) for e in
        [(a1, a2, a3, a4) for a1 in range(a.deg+1) for a2 in range(a.deg+1) for a3 in range(a.deg+1) for a4 in range(a.deg+1)
         if 1 <= a1+a2+a3+a4 <= a.deg]]
cs = []; vp = []
for mu in range(4):
    c = sp.symbols(f'c{mu}_0:{len(mons)}'); cs += c; vp.append(sum(ci*mi for ci, mi in zip(c, mons)))
F = sp.Matrix(4, 4, lambda i, j: sp.diff(vp[j], x[i]) - sp.diff(vp[i], x[j]))
dT = -Tb*F*Tb
tau = sum(Tb[i, j]*F[i, j] for i in range(4) for j in range(4))
J = [sum(Tb[m_, al]*sp.diff(dT[m_, nu], x[al]) for m_ in range(4) for al in range(4)) for nu in range(4)]
eqs = []
for expr in [tau] + J:
    P = sp.Poly(sp.expand(expr), *x); eqs += P.coeffs()
sol = sp.solve(eqs, cs, dict=True)[0]
free = [c for c in cs if c not in sol]
print(f"deg {a.deg}: {len(cs)} coefficients, {len(eqs)} equations, solution space dim {len(free)}")
# first-order mean curvature of x^2 = 0: K = div n = (1/sqrt G) d_mu(sqrt G n^mu), n^mu = G^{mu 2}/sqrt(G^{22}),
# linearised directly: G^{-1} = Gb^{-1} + eps M, M = dTheta Tb^T + Tb dTheta^T.
Gbi = Tb*Tb.T; Gb = Gbi.inv(); M = dT*Tb.T + Tb*dT.T
dlnsqrtG = -sp.Rational(1, 2)*sum(Gb[i, j]*M[j, i] for i in range(4) for j in range(4))
g22 = Gbi[1, 1]
dn = [M[mu, 1]/sp.sqrt(g22) - sp.Rational(1, 2)*Gbi[mu, 1]*M[1, 1]/g22**sp.Rational(3, 2) for mu in range(4)]
nb = [Gbi[mu, 1]/sp.sqrt(g22) for mu in range(4)]
dK = sp.expand(sum(sp.diff(dn[mu], x[mu]) for mu in range(4)) + sum(nb[mu]*sp.diff(dlnsqrtG, x[mu]) for mu in range(4)))
dK_sol = sp.expand(dK.subs(sol))
dK_slice = sp.expand(dK_sol.subs(x[1], 0))
print("dK on the slice is identically zero on the solution space:", dK_slice == 0)
# exhibit one direction: random rational values of the free coefficients
random.seed(1)
vals = {c: sp.Rational(random.randint(-3, 3), random.randint(1, 3)) for c in free}
ex = dK_slice.subs(vals)
pt = {x[0]: sp.Rational(1, 3), x[2]: sp.Rational(-1, 2), x[3]: sp.Rational(2, 5)}
print("example: dK at a slice point =", ex.subs(pt))
ok1 = dK_slice != 0 and ex.subs(pt) != 0
# control: P maps omega_bar to -omega_bar, so the coefficient data (G, rho) are P-invariant iff P^*F = -F:
# impose varpi_mu(Px) = -P_mumu varpi_mu(x)  ->  dK must vanish on the slice.
Pm = sp.diag(1, -1, 1, 1)
refl = {x[1]: -x[1]}
evcond = []
for mu in range(4):
    e = sp.expand(vp[mu].subs(refl, simultaneous=True) + Pm[mu, mu]*vp[mu]); evcond += sp.Poly(e, *x).coeffs()
sol2 = sp.solve(eqs + evcond, cs, dict=True)[0]
dK_even = sp.expand(dK.subs(sol2).subs(x[1], 0))
print("control (P-even varpi): dK on slice =", dK_even, "; dim of that space =", len([c for c in cs if c not in sol2]))
ok2 = dK_even == 0
print("PASS dK != 0 on tau=0, J=0" if ok1 else "FAIL dK")
print("PASS control: P-even directions give dK = 0 on the slice" if ok2 else "FAIL control")
print("ALL", "PASS" if ok1 and ok2 else "FAIL")
