"""Item 267: orders of the leading terms and remainders of the diamond first law.

Checks (exact, sympy):
 A  matter moment  int_{ball} xi^0 X  = (4 pi kappa/15) l^4 [X(p) + l^2/14 Lap X(p)] + O(l^8), no odd powers
 B  fixed-volume area change of a first-order 3-metric perturbation:
      dA|_V = -(2pi/15) l^4 R1(p) - (pi/105) l^6 Lap R1(p) + O(l^8), no odd powers, pure gauge -> 0
 C  linearised Gauss: G00^(1) = R1_Sigma/2  => dA|_V = -(4pi/15) l^4 dG00(p) + O(l^6)
 D  ch07 proof: polarisation (S(u,u)=0 all unit timelike u => S=0); axis-independent scalar removed by
    comparing axes, then tracelessness forces T=0 (tooth: T=eta survives without tracelessness)
 E  observation: ball volume coefficient  V = 4pi l^3/3 - (4pi l^5/15)(R_Sigma/6)
Teeth: odd-weighted ball produces l^5; an additive O(l^3) term makes (.)/l^4 diverge; wrong l^6 coefficient fails.
Usage: python orders_check.py   (prints PASS lines, ends with ALL PASS)
"""
import itertools
import sympy as sp

l, kap, r = sp.symbols('ell kappa r', positive=True)
x, y, z = sp.symbols('x y z', real=True)
DEG = 5


def sphere_mono(a, b, c):
    """int_{S^2} x^a y^b z^c dOmega on the unit sphere (exact)."""
    if a % 2 or b % 2 or c % 2:
        return sp.Integer(0)
    ba, bb, bc = [sp.Rational(k + 1, 2) for k in (a, b, c)]
    return 2 * sp.gamma(ba) * sp.gamma(bb) * sp.gamma(bc) / sp.gamma(ba + bb + bc)


def monos(deg):
    return [(a, b, c) for a in range(deg + 1) for b in range(deg + 1) for c in range(deg + 1) if a + b + c <= deg]


def ball_int(poly, weight_r, radius=l):
    """int over ball |x|<radius of poly(x,y,z)*weight_r(r) d^3x, poly polynomial."""
    P = sp.Poly(sp.expand(poly), x, y, z)
    tot = 0
    for (a, b, c), co in P.terms():
        n = a + b + c
        tot += co * sphere_mono(a, b, c) * sp.integrate(r ** (n + 2) * weight_r(r), (r, 0, radius))
    return sp.expand(tot)


def sphere_int(poly, radius=l):
    """int over sphere |x|=radius of poly dA."""
    P = sp.Poly(sp.expand(poly), x, y, z)
    tot = 0
    for (a, b, c), co in P.terms():
        n = a + b + c
        tot += co * sphere_mono(a, b, c) * radius ** (n + 2)
    return sp.expand(tot)


ok = True


def check(name, cond):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name)
    ok = ok and bool(cond)


lap = lambda f: sp.diff(f, x, 2) + sp.diff(f, y, 2) + sp.diff(f, z, 2)
at0 = lambda f: f.subs({x: 0, y: 0, z: 0})

# ---------------- A: matter moment -----------------------------------------
cs = {m: sp.Symbol('c_%d%d%d' % m) for m in monos(DEG)}
X = sum(cs[m] * x ** m[0] * y ** m[1] * z ** m[2] for m in monos(DEG))
xi0 = lambda rr: kap * (l ** 2 - rr ** 2) / (2 * l)   # eq:xi-RNC at t=0
I = ball_int(X, xi0)
Ip = sp.Poly(I, l)
coef = {k: sp.simplify(Ip.coeff_monomial(l ** k)) for k in range(0, 12)}
check('A1 no l^0..l^3 terms', all(coef[k] == 0 for k in range(0, 4)))
check('A2 l^4 coefficient = 4 pi kappa/15 X(p)', sp.simplify(coef[4] - 4 * sp.pi * kap / 15 * at0(X)) == 0)
check('A3 odd powers l^5,l^7,l^9 vanish', all(coef[k] == 0 for k in (5, 7, 9)))
check('A4 l^6 coefficient = (4 pi kappa/15)(1/14) Lap X(p)',
      sp.simplify(coef[6] - 4 * sp.pi * kap / 15 * sp.Rational(1, 14) * at0(lap(X))) == 0)
# teeth
wrong = sp.simplify(coef[6] - 4 * sp.pi * kap / 15 * sp.Rational(1, 10) * at0(lap(X)))
check('A-T1 wrong l^6 coefficient (1/10) is rejected', wrong != 0)
Iodd = ball_int(X * (1 + z / l), xi0)          # non-even weight: parity broken
check('A-T2 odd-weighted ball has a nonzero l^5 term', sp.Poly(Iodd, l).coeff_monomial(l ** 5) != 0)
eps = sp.Symbol('epsilon', positive=True)
lim = sp.limit((I + eps * l ** 3) / l ** 4, l, 0)
check('A-T3 additive eps*l^3 remainder makes (.)/l^4 diverge as l->0', lim in (sp.oo, -sp.oo) or lim.has(sp.oo))
check('A-T4 with O(l^6) remainder, (.)/l^4 -> 4 pi kappa X(p)/15',
      sp.simplify(sp.limit((I + eps * l ** 6) / l ** 4, l, 0) - 4 * sp.pi * kap / 15 * at0(X)) == 0)

# ---------------- B: fixed-volume area change --------------------------------
idx = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]
co = {}
H = sp.zeros(3, 3)
for (i, j) in idx:
    hij = 0
    for m in monos(DEG):
        s = sp.Symbol('h%d%d_%d%d%d' % (i, j, *m))
        hij += s * x ** m[0] * y ** m[1] * z ** m[2]
    H[i, j] = hij
    H[j, i] = hij
Xv = [x, y, z]
rr2 = x ** 2 + y ** 2 + z ** 2


def area_vol(Hm):
    trh = Hm[0, 0] + Hm[1, 1] + Hm[2, 2]
    dV = sp.Rational(1, 2) * ball_int(trh, lambda rr: 1)
    # sigma^{ij} h_ij on the sphere |x|=l : (delta_ij - x_i x_j / l^2) h_ij ; x_i x_j h_ij has degree +2 -> divide by l^2
    nn = sum(Xv[i] * Xv[j] * Hm[i, j] for i in range(3) for j in range(3))
    dA = sp.Rational(1, 2) * (sphere_int(trh) - sphere_int(nn) / l ** 2)
    return sp.expand(dV), sp.expand(dA)


dV, dA = area_vol(H)
dAV = sp.expand(dA - 2 / l * dV)      # shift of radius to restore V: dA += 8 pi l dl, dl = -dV/(4 pi l^2)
R1 = sum(sp.diff(H[i, j], Xv[i], Xv[j]) for i in range(3) for j in range(3)) - lap(H[0, 0] + H[1, 1] + H[2, 2])
P = sp.Poly(dAV, l)
cb = {k: sp.expand(P.coeff_monomial(l ** k)) for k in range(0, 10)}
check('B1 no l^0..l^3 terms', all(cb[k] == 0 for k in range(0, 4)))
check('B2 l^4 coefficient = -(2pi/15) R1(p)', sp.expand(cb[4] + 2 * sp.pi / 15 * at0(R1)) == 0)
check('B3 odd powers l^5,l^7 vanish', all(cb[k] == 0 for k in (5, 7)))
check('B4 l^6 coefficient = -(pi/105) Lap R1(p)', sp.expand(cb[6] + sp.pi / 105 * at0(lap(R1))) == 0)
check('B-T1 wrong l^6 coefficient -(pi/70) rejected', sp.expand(cb[6] + sp.pi / 70 * at0(lap(R1))) != 0)
# pure gauge h_ij = d_i v_j + d_j v_i gives zero (sphere critical at fixed volume; R1 gauge invariant)
vs = []
for k in range(3):
    vs.append(sum(sp.Symbol('v%d_%d%d%d' % (k, *m)) * x ** m[0] * y ** m[1] * z ** m[2] for m in monos(4)))
Hg = sp.Matrix(3, 3, lambda i, j: sp.diff(vs[j], Xv[i]) + sp.diff(vs[i], Xv[j]))
dVg, dAg = area_vol(Hg)
check('B5 pure-gauge perturbation: dA|_V = 0 identically', sp.expand(dAg - 2 / l * dVg) == 0)

# ---------------- C: linearised Gauss  G00 = R1_Sigma / 2 ---------------------
t = sp.Symbol('t', real=True)
Y = [t, x, y, z]
eta = sp.diag(-1, 1, 1, 1)
hf = sp.Matrix(4, 4, lambda a, b: sp.Function('h%d%d' % (min(a, b), max(a, b)))(*Y))
trh4 = sum(eta[a, a] * hf[a, a] for a in range(4))
box = lambda f: sum(eta[a, a] * sp.diff(f, Y[a], 2) for a in range(4))
def R1mn(m, n):
    return sp.Rational(1, 2) * (sum(sp.diff(eta[rho, rho] * hf[rho, n], Y[rho], Y[m]) for rho in range(4))
                                + sum(sp.diff(eta[rho, rho] * hf[rho, m], Y[rho], Y[n]) for rho in range(4))
                                - box(hf[m, n]) - sp.diff(trh4, Y[m], Y[n]))
R1s4 = sum(eta[a, a] * R1mn(a, a) for a in range(4))
G00 = R1mn(0, 0) - sp.Rational(1, 2) * eta[0, 0] * R1s4
R1sig = sum(sp.diff(hf[i, j], Y[i], Y[j]) for i in range(1, 4) for j in range(1, 4)) \
    - sum(sp.diff(hf[k, k], Y[i], 2) for i in range(1, 4) for k in range(1, 4))
check('C1 linearised G00 = R1_Sigma/2 (general h_{mu nu}(t,x))', sp.simplify(G00 - R1sig / 2) == 0)

# ---------------- D: ch07 proof step ------------------------------------------
v1, v2, v3 = sp.symbols('v1 v2 v3', real=True)
S = sp.Matrix(4, 4, lambda a, b: sp.Symbol('S%d%d' % (min(a, b), max(a, b))))
uu = sp.Matrix([1, v1, v2, v3])                     # timelike for |v|<1, scale irrelevant
quad = sp.expand((uu.T * S * uu)[0])
eqs = sp.Poly(quad, v1, v2, v3).coeffs()
sol = sp.solve(eqs, list(S.free_symbols), dict=True)
check('D1 S(u,u)=0 on an open set of timelike u => S=0', len(sol) == 1 and all(v == 0 for v in sol[0].values()))
c0 = sp.Symbol('c0')
# T(u,u) = c0 * (-u.u) for all timelike u (axis-independent scalar)  => T = -c0 eta
eqs2 = sp.Poly(sp.expand(quad - c0 * (1 - v1 ** 2 - v2 ** 2 - v3 ** 2)), v1, v2, v3).coeffs()
sol2 = sp.solve(eqs2, list(S.free_symbols), dict=True)[0]
Ssol = S.subs(sol2)
check('D2 T(u,u) independent of unit axis => T = -c0 eta', sp.simplify(Ssol + c0 * eta) == sp.zeros(4, 4))
trace = sp.simplify(sum(eta[a, a] * Ssol[a, a] for a in range(4)))
check('D3 tracelessness then forces c0=0, T=0', sp.solve(trace, c0) == [0])
check('D-T1 without tracelessness T=eta survives (tooth)', sp.simplify((uu.T * eta * uu)[0] + (1 - v1**2 - v2**2 - v3**2)) == 0)
# leading coefficient of eq:mass-identity in the rest frame of the axis
mT2, T00 = sp.symbols('m_T2 T00')
lead = sp.Poly(ball_int(-mT2 * T00, xi0), l).coeff_monomial(l ** 4)
check('D4 l^4 coefficient of eq:mass-identity = -(4 pi kappa/15) m_T^2 T(u,u)', sp.simplify(lead + 4 * sp.pi * kap / 15 * mT2 * T00) == 0)

# ---------------- E: observation on eq:vol-exp ---------------------------------
Rs = sp.MutableDenseNDimArray.zeros(3, 3, 3, 3)
# constant-curvature-free generic spatial Riemann from a random symmetric Ricci in 3D: R_ikjl = d_ij R_kl ... (3D Riemann
# is fixed by Ricci). Use the 3D identity R_ikjl = g_ij R_kl - g_il R_kj - g_kj R_il + g_kl R_ij - R/2 (g_ij g_kl - g_il g_kj)
Ric = sp.Matrix([[3, 1, 0], [1, -2, 5], [0, 5, 7]]) / 7
Rsc = Ric.trace()
d = sp.eye(3)
def Riem(i, k, j, l_):
    return (d[i, j] * Ric[k, l_] - d[i, l_] * Ric[k, j] - d[k, j] * Ric[i, l_] + d[k, l_] * Ric[i, j]
            - Rsc / 2 * (d[i, j] * d[k, l_] - d[i, l_] * d[k, j]))
Hr = sp.Matrix(3, 3, lambda i, j: -sp.Rational(1, 3) * sum(Riem(i, k, j, m) * Xv[k] * Xv[m] for k in range(3) for m in range(3)))
dVr, _ = area_vol(Hr)
check('E1 RNC ball volume: dV = -(4 pi l^5/15)(R_Sigma/6)', sp.simplify(dVr + 4 * sp.pi * l ** 5 / 15 * Rsc / 6) == 0)
check('E-T1 coefficient R_Sigma/3 rejected', sp.simplify(dVr + 4 * sp.pi * l ** 5 / 15 * Rsc / 3) != 0)
print('ALL PASS' if ok else 'SOME FAIL')
