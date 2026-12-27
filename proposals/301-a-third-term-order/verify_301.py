#!/usr/bin/env python3
"""Package 301 verification.  Run from the repository root:
    python proposals/301-a-third-term-order/verify_301.py            (default set)
    python proposals/301-a-third-term-order/verify_301.py --offdef   (off-default set)
Part S (sympy, exact): S1 s constant along b; S2 a_S Xi_s lambda = Y grad lambda (Y = s a_S b^T A_b);
  S3 factorisation of the pulled-back constraint of item 214 (iv); S4 A_b = 2 + (b.d)^2/3 + O(b^4);
  S5 the variable identity omega0 dX theta0 = 1 + 2 eps s a b^T and its inverse is the pull-back of a omega_X;
  S6 boundary density n~ = (1+eps Y0) n; S7 commutator form of A_b with a half-line is O(b^2) (O(b) cancels).
Part L (lattice, tier-3 numerics): L1 controls (Y=1 zero, antisymmetric zero, teeth); L2 edge localisation;
  L3 identity tilted = dressed - Jacobian (teeth: without Jacobian, transposed map); L4 symmetry relations;
  L5 area coefficient alpha in two discretisations."""
import sys, os
import numpy as np
import sympy as sp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from latcore import S_tilted, S_dressed, d_tilted, vacuum, setup, restrict, constraint_vectors, ent_from, sitewise

OFF = '--offdef' in sys.argv
ok = True
def check(name, cond, info=''):
    global ok
    ok &= bool(cond)
    print('%-58s %s %s' % (name, 'PASS' if cond else 'FAIL', info))

# ------------------------------------------------------------------ S: exact
rng = np.random.default_rng(301 if not OFF else 9301)
def rat(n): return [sp.Rational(int(x), 7) for x in rng.integers(-9, 10, n)]
# theta0 antisymmetric invertible 4x4, q with q1=0 handled by restriction later; generic here
while True:
    t = rat(6)
    th = sp.Matrix([[0, t[0], t[1], t[2]], [-t[0], 0, t[3], t[4]], [-t[1], -t[3], 0, t[5]], [-t[2], -t[4], -t[5], 0]])
    if th.det() != 0: break
a = sp.Matrix(rat(4)); q = sp.Matrix(rat(4))
b = th * q / 2; zeta = th * a
check('S1 q.b = 0 (theta0 antisymmetric)', sp.simplify((q.T * b)[0]) == 0)
y = sp.Matrix(sp.symbols('y0:4', real=True)); tt, eps = sp.symbols('t epsilon', real=True)
s = sp.sin((q.T * y)[0]); c = sp.cos((q.T * y)[0])
sh = lambda f, v: f.subs({y[i]: y[i] + v[i] for i in range(4)}, simultaneous=True)
check('S1 s(y+t b) = s(y)', sp.simplify(sh(s, tt * b) - s) == 0)
lam = sp.exp((sp.Matrix(rat(4)).T * y)[0] / 3) * sp.sin(y[1] - 2 * y[2])
grad = lambda f: sp.Matrix([sp.diff(f, v) for v in y])
Xi = lambda u, f: u * sh(f, b) - sh(u, -b) * sh(f, -b)
lhs = a * Xi(s, lam)
# Y grad lam = s a (b . A_b grad lam); A_b by the fundamental theorem on the segment, checked numerically below
integrand = (b.T * sh(grad(lam), tt * b))[0]
pt = {y[i]: sp.Rational(int(v), 5) for i, v in enumerate(rng.integers(-5, 6, 4))}
num = sp.Integral(integrand.subs(pt), (tt, -1, 1)).evalf(30)
rhs_ftc = (sh(lam, b) - sh(lam, -b)).subs(pt).evalf(30)
check('S2 int_{-1}^{1} b.grad lam(y+tb) dt = lam(y+b)-lam(y-b)', abs(num - rhs_ftc) < 1e-25, '(%.2e)' % abs(num - rhs_ftc))
check('S2 a Xi_s lam = s a (lam(y+b)-lam(y-b)) exactly', sp.simplify((lhs - s * a * (sh(lam, b) - sh(lam, -b))).applyfunc(sp.expand)) == sp.zeros(4, 1))
# S3: d lam + eps Xi_r lam = (1+eps(Y-Xi_h)) d(lam + eps Xi_h lam) + O(eps^2), r = d h + a s, Y d = a Xi_s
h = sp.cos((q.T * y)[0]) * sp.exp(y[3] / 4) + y[0] * y[1] / 5
r = grad(h) + a * s
XiV = lambda u, v: v.applyfunc(lambda comp: 0) if False else sp.Matrix([Xi(u, comp) for comp in v])
Xir = sp.Matrix([Xi(r[i], lam) for i in range(4)])
lhsS3 = grad(lam) + eps * Xir
YD = lambda v: s * a * 0  # placeholder (Y acts on gradients only through a Xi_s)
rhsS3 = grad(lam + eps * Xi(h, lam)) + eps * (a * Xi(s, lam)) - eps * sp.Matrix([Xi(h, g) for g in grad(lam)])
diff3 = (lhsS3 - rhsS3).applyfunc(lambda e: sp.simplify(sp.expand(e)))
check('S3 d+eps Xi_r = (1+eps(Y-Xi_h)) d (1+eps Xi_h) at first order', diff3 == sp.zeros(4, 1))
# S4 segment average expansion in 1D
x, bb = sp.symbols('x b', real=True); F = sp.Function('F')
Ab = sp.integrate(sp.series(F(x + tt * bb), bb, 0, 6).removeO().doit(), (tt, -1, 1))
target = 2 * F(x) + bb**2 / 3 * sp.diff(F(x), x, 2) + bb**4 / 60 * sp.diff(F(x), x, 4)
check('S4 A_b = 2 + (b.d)^2/3 + (b.d)^4/60 + O(b^6)', sp.simplify(sp.expand(Ab.doit() - target)) == 0)
# S5 variable identity
e = eps
dX = sp.eye(4) - e * s * zeta * q.T                      # d_nu X^mu, X = y + eps zeta c
om0 = th.inv()
Mtilt = (om0 * dX * th).applyfunc(sp.expand)
Y0 = 2 * s * a * b.T
check('S5 omega0 (dX) theta0 = 1 + eps*2 s a b^T (delta A = (1+eps Y0) d lam)', (Mtilt - sp.eye(4) - e * Y0).applyfunc(sp.simplify) == sp.zeros(4, 4))
thX = dX * th * dX.T
pull = dX.T * thX.inv() * a                      # pull-back of a.omega_X (up to the common sign)
mine = (sp.eye(4) - e * Y0) * (om0 * a)          # (1 - eps Y0) A, A = omega0 a up to that sign
d5 = (pull - mine).applyfunc(lambda z: sp.series(sp.simplify(z), e, 0, 2).removeO())
check('S5 (1-eps Y0)(omega0 a) = (dX)^T omega_X a to first order', d5.applyfunc(sp.simplify) == sp.zeros(4, 1))
check('S5 (1-eps Y0)(1+eps Y0) d = d + O(eps^2) (flat Gauss law in the new variable)', ((sp.eye(4) - e * Y0) * (sp.eye(4) + e * Y0) - sp.eye(4)).applyfunc(lambda z: sp.expand(z).coeff(e, 1)) == sp.zeros(4, 4))
# restriction to Pi: with b_2 = 0 the Pi-block of Y0 involves only Pi components
nvec = sp.Matrix(rat(4)); nt = (sp.eye(4) + e * Y0).T * 0  # boundary density: E.(M n)
Mn = (sp.eye(4) + e * Y0) * nvec
check('S6 boundary density E.(M n), M n = n + 2 eps s (b.n) a', (Mn - nvec - 2 * e * s * (b.T * nvec)[0] * a).applyfunc(sp.simplify) == sp.zeros(4, 1))
# S7 commutator form of A_b with the half-line {x<0}: <phi,[A_b,1_R]psi> = O(b^2) (polynomial test functions)
phi = 1 + x / 3 + x**2 / 5 if not OFF else 2 - x / 7 + x**3 / 3
psi = 2 - x + x**2 / 7 if not OFF else 1 + x / 2 - x**2 / 9
bp, u = sp.symbols('beta u', positive=True)
# t = u > 0: -int_{-u b}^0 phi(x) psi(x+u b) dx ; t = -u < 0: +int_0^{u b} phi(x) psi(x-u b) dx
Ipos = -sp.integrate(sp.integrate(sp.expand(phi * psi.subs(x, x + u * bp)), (x, -u * bp, 0)), (u, 0, 1))
Ineg = sp.integrate(sp.integrate(sp.expand(phi * psi.subs(x, x - u * bp)), (x, 0, u * bp)), (u, 0, 1))
ser = sp.expand(Ipos + Ineg)
c1, c2 = ser.coeff(bp, 1), ser.coeff(bp, 2)
check('S7 commutator of A_b with 1_R: order-b term cancels, order-b^2 nonzero', c1 == 0 and c2 != 0, '(b^2 coeff %s)' % c2)
# tooth: a one-sided segment [0,1] does not cancel at order b
Ione = -sp.integrate(sp.integrate(sp.expand(phi * psi.subs(x, x + u * bp)), (x, -u * bp, 0)), (u, 0, 1))
check('S7 tooth: one-sided segment leaves an order-b term', sp.expand(Ione).coeff(bp, 1) != 0)

# ------------------------------------------------------------------ L: lattice (tier-3)
nn_ = [[0, 0], [0, 1]]; tt_ = [[1, 0], [0, 0]]; off = [[0, 1], [1, 0]]; asym = [[0, 1], [-1, 0]]
ks = (0.5, 1.0) if not OFF else (0.37, 1.9)
sizes = (60, 30) if not OFF else (84, 42)
hstep = 1e-5 if not OFF else 3e-6
for k in ks:
    d_nn = sum(d_tilted(*sizes, k, nn_, h=hstep))
    d_id = d_tilted(*sizes, k, np.eye(2), h=hstep)
    d_as = d_tilted(*sizes, k, asym, h=hstep)
    check('L1 k=%.2f Y=1 leaves the third term zero' % k, max(map(abs, d_id)) < 1e-6, '(%.1e)' % max(map(abs, d_id)))
    check('L1 k=%.2f Y=n n^T nonzero (tooth for the zero above)' % k, abs(d_nn) > 1e-3, '(%.5f)' % d_nn)
    check('L1 k=%.2f antisymmetric Y zero (variant 1, map preserves cut)' % k, max(map(abs, d_as)) < 1e-6)
    d_as2 = d_tilted(*sizes, k, asym, h=hstep, variant=2)
    check('L1 k=%.2f antisymmetric Y nonzero when map breaks cut (tooth)' % k, max(map(abs, d_as2)) > 1e-3, '(%.4f,%.4f)' % d_as2)
    d_tt = sum(d_tilted(*sizes, k, tt_, h=hstep))
    check('L4 k=%.2f L(t t^T) = -L(n n^T) per k' % k, abs(d_tt + d_nn) < 1e-6, '(%.2e)' % (d_tt + d_nn))
    d_off_p = sum(d_tilted(*sizes, k, off, h=hstep)); d_off_m = sum(d_tilted(*sizes, -k, off, h=hstep))
    check('L4 k=%.2f off-diagonal odd under k->-k (angular mean 0)' % k, abs(d_off_p + d_off_m) < 1e-6 and abs(d_off_p) > 1e-4, '(%.4f)' % d_off_p)
# L2 edge localisation
vals = [sum(d_tilted(N, N // 2, 0.8, nn_)) for N in ((40, 80, 160) if not OFF else (50, 98))]
check('L2 third term independent of chain/region size (edge-localised)', max(vals) - min(vals) < 1e-6, '(%s)' % ', '.join('%.6f' % v for v in vals))
# L3 identity: tilted(omega0) = dressed(omega0 o beta) - Jacobian ; teeth
Yr = [[0.3, 0.7], [0.2, -0.5]] if not OFF else [[-0.4, 0.15], [0.9, 0.25]]
jacs = []
for N in ((40, 80) if not OFF else (48, 96)):
    h = 1e-5
    A1 = S_tilted(N, N // 2, 0.7, Yr, h); B1 = S_tilted(N, N // 2, 0.7, Yr, -h)
    C1 = S_dressed(N, N // 2, 0.7, Yr, h); D1 = S_dressed(N, N // 2, 0.7, Yr, -h)
    lhs = sum((A1[i] - B1[i]) / (2 * h) for i in (0, 1))
    dres = sum((C1[i] - D1[i]) / (2 * h) for i in (0, 1)); jac = (C1[2] - D1[2]) / (2 * h)
    check('L3 N=%d tilted = dressed - Jacobian' % N, abs(lhs - (dres - jac)) < 1e-6, '(%.6f vs %.6f)' % (lhs, dres - jac))
    check('L3 N=%d conditional parts equal' % N, abs((A1[1] - B1[1]) - (C1[1] - D1[1])) / (2 * h) < 1e-6)
    check('L3 N=%d tooth: without Jacobian the identity fails (volume term)' % N, abs(lhs - dres) > 1.0, '(Jacobian %.3f)' % jac)
    # tooth: a non-symplectic dressing (fields by N^T instead of N^{-T}) breaks the identity
    def wrong(eps_):
        Xf, Pf = vacuum(N, 0.7); Rt, Rn = setup(N, N // 2, 1); XR, PR = restrict(Xf, Pf, Rt, Rn)
        Nm = sitewise(Yr, Rt, Rn, eps_)
        Z0 = constraint_vectors(N, N // 2, 0.7, Rt, Rn, np.zeros((2, 2)), 0.0)
        Hc, Sq, r, QZ = ent_from(Z0, Nm.T @ XR @ Nm, Nm.T @ PR @ Nm)
        return Hc + Sq - 0.5 * np.linalg.slogdet(QZ.T @ Nm.T @ Nm @ QZ)[1]
    alt = (wrong(h) - wrong(-h)) / (2 * h)
    check('L3 N=%d tooth: non-symplectic dressing breaks the identity' % N, abs(alt - lhs) > 1e-3, '(%.4f vs %.4f)' % (alt, lhs))
    jacs.append(jac)
check('L3 Jacobian (and dressed-state term) of the order of the volume', len(jacs) < 2 or abs(jacs[1] / jacs[0] - 2) < 0.05,
      '(%s)' % ', '.join('%.3f' % j for j in jacs))
# L5 area coefficient alpha
def alpha(var, npts):
    ks = np.exp(np.linspace(np.log(0.03), np.log(40), npts))
    v = []
    for k in ks:
        N = int(max(60, 10 / k)); N += N % 2
        v.append(d_tilted(N, N // 2, k, nn_, variant=var))
    v = np.array(v); lk = np.log(ks)
    f = lambda col: np.trapezoid(ks**2 * col, lk) / (2 * np.pi) / 2
    return f(v[:, 0]), f(v[:, 1])
npts = 30 if not OFF else 22
for var in (1, 2):
    cC, cQ = alpha(var, npts)
    al = -(cC + cQ) / 2
    print('    variant %d: L(nn) per edge and unit area: classical %.5f conditional %.5f; alpha = %.4f /lattice spacing^2' % (var, cC, cQ, al))
    check('L5 variant %d: alpha nonzero and positive, classical part dominant' % var, al > 1e-3 and abs(cC) > abs(cQ))
print('ALL PASS' if ok else 'SOME FAIL')
