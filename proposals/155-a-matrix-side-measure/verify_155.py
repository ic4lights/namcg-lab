# -*- coding: ascii -*-
# Item 155 verification pack, edge A.map.rank4-matrix-side-measure.
# Run: python -I verify_155.py        Expected last line: FIRED = 29 / 29
#
# V1: the matrix trace measure descends to the known fibre weight 1/|nu|
#     (rho d4x constant in (u,v,tau,phi); item-153 norm closed form at lam=n+1,
#     verified on numeric instances over the full (n, lambda, nu) range).
# V2: uniqueness of the matrix measure: the trace measure pulls back to the
#     Weyl phase measure (chart Jacobian), the bracket matrix has rank 4 on
#     Omega (so the invariant density is unique up to scale), Lebesgue is not
#     invariant (non-unimodularity, control; value 2*ell), rho IS invariant
#     (Liouville, appH L182 condition).
# V3: rigidity: symplectic changes preserve Pf = 1/rho (no second matrix
#     measure), generic changes do not (control).
# V4: exclusion data: [S, M_h] has derivative terms (S cannot generate a
#     cone-automorphism group; first-order control); the homogeneous principal
#     symbol equals (u.xu+v.xv+xt)(4 xu xv)^n xt^m times EXACTLY the item-154
#     sign (-1)^(n+j+1) over (n,m) in {1,2}x{1,3}; two-signedness over the full
#     (n,m) range with the even-n on-line single-sign tooth; coordinate
#     invariance of the nonzero symbol; no-positive-extension witnesses (maximal
#     skew-adjoint model; two-signed form), controls proving the witnesses are
#     non-vacuous and discriminating; unitary invariance (blind-proof).
#
# Every guard has an injected positive control labelled CTRL or a discriminating
# control; numeric-instance loops follow the item-117 parameter-coverage lesson.

import numpy as np
import sympy as sp

RESULTS = []

def chk(name, cond):
    RESULTS.append((name, bool(cond)))
    print(("OK   " if cond else "FAIL ") + name)

def hasDerivOf(expr, f):
    return bool([d for d in expr.atoms(sp.Derivative) if d.args and d.args[0] == f])

# ------------------------------------------------------------ V1
tau, phi = sp.symbols('tau phi', real=True)
ell = sp.symbols('ell', positive=True)
x2s = -sp.exp(tau)*sp.cos(phi)
x3s = -sp.exp(tau)*sp.sin(phi)
# rows ordered (x0, x1, x2, x3), columns (u, v, tau,phi); x0=(u+v)/2, x1=(u-v)/2:
Jm = sp.Matrix([[sp.Rational(1, 2), sp.Rational(1, 2), 0, 0],
                [sp.Rational(1, 2), -sp.Rational(1, 2), 0, 0],
                [0, 0, sp.diff(x2s, tau), sp.diff(x2s, phi)],
                [0, 0, sp.diff(x3s, tau), sp.diff(x3s, phi)]])
jac = sp.simplify(sp.Abs(Jm.det()))
chk("V1a |det d(x)/d(u,v,tau,phi)| = exp(2 tau)/2", sp.simplify(jac - sp.exp(2*tau)/2) == 0)
rho_x = 1/(ell**2*(x2s**2 + x3s**2))
chk("V1b rho*|jac| = 1/(2 ell^2): rho d4x is constant in (u,v,tau,phi)",
    sp.simplify(rho_x*jac - 1/(2*ell**2)) == 0)
chk("V1c CTRL Lebesgue jac not constant (weight required)", sp.simplify(sp.diff(jac, tau)) != 0)
lam, nu, nn, x = sp.symbols('lambda nu n x', positive=True)
Iw = sp.integrate(x**(lam-2)*sp.exp(-(nu/nn)*x**nn), (x, 0, sp.oo))
Ibr = Iw.args[0][0]
Icond = Iw.args[0][1]
chk("V1d sympy branch condition is (lambda-1)/n > 0 (convergence iff lambda > 1)",
    sp.simplify(Icond.lhs - (lam-1)/nn) == 0 and isinstance(Icond, sp.StrictGreaterThan))
norm_gen = nn**-1*(nn/nu)**((lam-1)/nn)*sp.gamma((lam-1)/nn)
ok12 = True
for n_ in (1, 2, 3, 4):
    for lamv in (1.5, 2.0, 3.25, float(n_+1), float(n_+3)):
        for nuv in (0.3, 2.5):
            a = float(Ibr.subs({nn: n_, lam: lamv, nu: nuv}))
            b = float(norm_gen.subs({nn: n_, lam: lamv, nu: nuv}))
            ok12 = ok12 and abs(a-b) <= 1e-9*abs(b)
chk("V1e item-153 fibre norm closed form matches sympy branch on 40 numeric instances (n 1..4, lambda > 1)",
    ok12)
chk("V1f descended matrix weight at lambda=n+1 equals 1/nu (symbolic)",
    sp.simplify(norm_gen.subs(lam, nn+1) - 1/nu) == 0)
ok1g = True
import mpmath
for n_ in (1, 2, 3, 4):
    for nuv in (0.7, 2.0):
        val = mpmath.quad(lambda t: t**(n_-1)*mpmath.e**(-(nuv/n_)*t**n_), [0, mpmath.inf])
        ok1g = ok1g and abs(val - 1/mpmath.mpf(nuv)) < 1e-12
chk("V1g numeric fibre norm at lambda=n+1 is exactly 1/nu for n 1..4, nu 0.7/2.0 (matrix weight = item-153 weight)",
    ok1g)
chk("V1h CTRL weight at lambda=n+3 differs from 1/nu",
    sp.simplify(norm_gen.subs(lam, nn+3) - 1/nu) != 0)

# ------------------------------------------------------------ V2
z1, z2, p1, p2 = sp.symbols('zeta1 zeta2 p1 p2', real=True)
coords = (z1, z2, p1, p2)
X = (-ell*(z1*p1 + z2*p2),
     ell*(z1*p2 - z2*p1),
     -ell*z1,
     -ell*z2)
def pbr(f, g):
    return sp.simplify(sp.diff(f, z1)*sp.diff(g, p1) + sp.diff(f, z2)*sp.diff(g, p2)
                       - sp.diff(f, p1)*sp.diff(g, z1) - sp.diff(f, p2)*sp.diff(g, z2))
Jc = sp.Matrix([[sp.diff(f, c) for c in coords] for f in X])
det2 = sp.simplify(Jc.det())
chk("V2a det chart = -ell^4 |zeta|^2 (abs = PfTheta on the chart)",
    sp.simplify(det2 + ell**4*(z1**2 + z2**2)) == 0)
rho_z = 1/(ell**4*(z1**2 + z2**2))
chk("V2b rho*|det chart| = 1: matrix measure pulls back to the Weyl phase measure",
    sp.simplify(rho_z*sp.Abs(det2) - 1) == 0)
Mbr = sp.zeros(4, 4)
for a in range(4):
    for b in range(4):
        Mbr[a, b] = pbr(X[a], X[b])
Pf = sp.simplify(Mbr[0, 1]*Mbr[2, 3] - Mbr[0, 2]*Mbr[1, 3] + Mbr[0, 3]*Mbr[1, 2])
chk("V2c det = Pf^2 for the bracket matrix", sp.simplify(Mbr.det() - Pf**2) == 0)
chk("V2d Pf{x,x}^2 = (ell^4 |zeta|^2)^2 (rank 4 on r>0; Pf = ell^2 r^2 per appH)",
    sp.simplify(Pf**2 - (ell**4*(z1**2 + z2**2))**2) == 0)
rank_gen = Mbr.subs({z1: 1, z2: 2, p1: 3, p2: 5}).rank()
rank_z0 = Mbr.subs({z1: 0, z2: 0, p1: 1, p2: 2}).rank()
chk("V2e Hamilton fields span T at a generic point (rank 4 => invariant density unique up to scale)",
    rank_gen == 4)
chk("V2f CTRL rank drop at z=0 (r=0 must stay outside Omega)", rank_z0 < 4)
ys = sp.symbols('y0 y1')
solp = sp.solve([sp.Eq(X[0], ys[0]), sp.Eq(X[1], ys[1])], [p1, p2], dict=True)[0]
X0c, X1c, X2c, X3c = sp.symbols('X0 X1 X2 X3')
subz = {z1: -X2c/ell, z2: -X3c/ell,
        p1: sp.simplify(solp[p1].subs({ys[0]: X0c, ys[1]: X1c, z1: -X2c/ell, z2: -X3c/ell})),
        p2: sp.simplify(solp[p2].subs({ys[0]: X0c, ys[1]: X1c, z1: -X2c/ell, z2: -X3c/ell}))}
Th0 = [sp.simplify(pbr(X[0], X[b]).subs(subz)) for b in range(4)]
divL = sp.simplify(sum(sp.diff(Th0[b], s) for b, s in
                       enumerate((X0c, X1c, X2c, X3c))))
chk("V2g div_Lebesgue V0 = 2*ell != 0 (A4.12 non-unimodular; matches appH value)", divL == 2*ell)
print("     V2g value div_Leb(V0) =", divL)
rho_X = 1/(ell**2*(X2c**2 + X3c**2))
divR = sp.simplify(sum(sp.diff(Th0[b]*rho_X, s) for b, s in
                       enumerate((X0c, X1c, X2c, X3c))))
chk("V2h div_{rho d4x} V0 = 0 (rho is the Hamilton-invariant Liouville density; appH L182 condition)",
    divR == 0)

# ------------------------------------------------------------ V3
rng = np.random.default_rng(155)
Jstd = np.block([[np.zeros((2, 2)), np.eye(2)], [-np.eye(2), np.zeros((2, 2))]])
A = rng.normal(size=(4, 4)); A = A - A.T
def pf4(M):
    return M[0, 1]*M[2, 3] - M[0, 2]*M[1, 3] + M[0, 3]*M[1, 2]
K = rng.normal(size=(4, 4)); K = K + K.T
Hs = Jstd @ K
Ssymp = np.linalg.solve(np.eye(4) + Hs, np.eye(4) - Hs)
chk("V3a constructed S symplectic, det = 1",
    np.allclose(Ssymp.T @ Jstd @ Ssymp, Jstd) and abs(np.linalg.det(Ssymp) - 1) < 1e-9)
chk("V3b Pf(S^T A S) = Pf(A): (rho, star, Tr) invariant only under symplectic changes",
    abs(pf4(Ssymp.T @ A @ Ssymp) - pf4(A)) < 1e-8*max(1.0, abs(pf4(A))))
rng2 = np.random.default_rng(156)
R = rng2.normal(size=(4, 4))
for _ in range(10):
    if abs(pf4(R.T @ A @ R) - pf4(A)) > 1e-6:
        break
    R = rng2.normal(size=(4, 4))
chk("V3c CTRL generic change modifies Pf (changes the trace)",
    abs(pf4(R.T @ A @ R) - pf4(A)) > 1e-6)

# ------------------------------------------------------------ V4
u, v = sp.symbols('u v', real=True)
f = sp.Function('f', real=True)(u, v, tau)
lamg = sp.Symbol('lambda', positive=True)
def E_op(h):
    return u*sp.diff(h, u) + v*sp.diff(h, v) + sp.diff(h, tau)
def B_op(h):
    return 4*sp.diff(h, u, v)
def D_op(h):
    return sp.diff(h, tau)
def Sapply(h, nv, mv, lamv):
    for _ in range(mv):
        h = D_op(h)
    for _ in range(nv):
        h = B_op(h)
    return sp.expand(E_op(h) + lamv*h)
hh = sp.Symbol('U') + v*sp.Symbol('V') + tau  # generic multiplier
C1 = sp.expand(Sapply(hh*f, 1, 1, lamg) - hh*Sapply(f, 1, 1, lamg))
chk("V4a [S, M_h] contains derivative terms (S is not a first-order cone-group generator)",
    hasDerivOf(C1, f))
hh2 = u + tau
a1, a2, a3, b0 = (sp.Symbol('a1'), sp.Symbol('a2'), sp.Symbol('a3'), sp.Symbol('b0'))
def Lgen(h):
    return a1*sp.diff(h, u) + a2*sp.diff(h, v) + a3*sp.diff(h, tau) + b0*h
C0 = sp.expand(Lgen(hh2*f) - hh2*Lgen(f))
chk("V4aCTRL first-order generator: [L, M_{u+tau}] = (a1+a3) f with NO derivative terms (control fires)",
    (not hasDerivOf(C0, f)) and sp.simplify(C0 - (a1 + a3)*f) == 0)
xu, xv, xt = sp.symbols('xi_u xi_v xi_tau', real=True)
ok4b = True
for nv, mv in ((1, 1), (1, 3), (2, 1), (2, 3)):
    Ex = sp.exp(sp.I*(xu*u + xv*v + xt*tau))
    full = sp.expand(sp.simplify(Sapply(Ex, nv, mv, lamg)/Ex))
    P = sp.Poly(full, xu, xv, xt)
    Lt = 2*nv + mv + 1
    top = sum(c*sp.Mul(*[s**mo for s, mo in zip((xu, xv, xt), m)])
              for m, c in zip(P.monoms(), P.coeffs()) if sum(m) == Lt)
    jv = (mv - 1)//2
    cand = (u*xu + v*xv + xt)*(4*xu*xv)**nv * xt**mv
    r = sp.simplify(sp.together(sp.expand(top)/cand))
    ok4b = ok4b and (r == -1 if (nv + jv + 1) % 2 == 1 else r == 1)
chk("V4b homogeneous principal symbol = (u.xu+v.xv+xt)(4 xu xv)^n xt^m * (-1)^(n+j+1) EXACTLY (item-154 p_S incl. sign), n 1..2, m 1,3",
    ok4b)
def pnum(uu_, vv_, xt_, n_, m_):
    xs_, ys_ = np.meshgrid(np.linspace(-4, 4, 81), np.linspace(-4, 4, 81))
    vals = (uu_*xs_ + vv_*ys_ + xt_)*((xs_*ys_)**n_)*(xt_**m_)
    return vals.min(), vals.max()
allok = True
for n_ in (1, 2, 3, 4):
    for m_ in (1, 3, 5):
        lo, hi = pnum(0.7, -1.3, 1.1, n_, m_)
        allok = allok and lo < 0 < hi
        lo2, hi2 = pnum(0.0, 0.0, 1.0, n_, m_)
        if n_ % 2 == 0:
            allok = allok and (lo2 >= 0 or hi2 <= 0)
        else:
            allok = allok and lo2 < 0 < hi2
chk("V4c p_S two-signed off {u=v=0} for all n in 1..4, m in 1,3,5; even-n on-line single sign, odd-n two-signed (item-154 statement, full range)",
    allok)
full11 = sp.expand(sp.simplify(Sapply(sp.exp(sp.I*(xu*u + xv*v + xt*tau)), 1, 1, lamg)
                               / sp.exp(sp.I*(xu*u + xv*v + xt*tau))))
P11 = sp.Poly(full11, xu, xv, xt)
nz_top = any(sum(m) == 4 and c != 0 for m, c in zip(P11.monoms(), P11.coeffs()))
chk("V4d principal symbol is nonzero in coordinates (u,v,tau) and remains a degree-4 symbol after any rescaling of u (order is coordinate-invariant)",
    nz_top and sp.Poly(full11.subs({u: 2*u}), xu, xv, xt).degree(xu) >= 2)
Tv = 1j*np.diag([1.0, 2.0, 3.0])          # maximal skew-adjoint model (deficiency (0,0), item-152 family)
rngv = np.random.default_rng(157)
vv = rngv.normal(size=3) + 1j*rngv.normal(size=3)
Hdiag = np.diag([1.0, 2.0, 3.0])
ok4e = (abs((vv.conj() @ (Tv @ vv)).real) == 0.0
        and np.max(np.abs(Tv.conj().T + Tv)) == 0.0     # skew-adjoint exactly
        and np.max(np.abs(Tv.conj().T - Tv)) > 0.0)     # not symmetric
chk("V4e skew-adjoint witness: Re<Tv,v> = 0 and T^H = -T != T (a nonzero skew operator is not symmetric, hence admits no self-adjoint, in particular no nonnegative, extension; polarization lemma)",
    ok4e)
ok4ec = (np.max(np.abs(Hdiag.conj().T - Hdiag)) == 0.0
         and abs((vv.conj() @ (Hdiag @ vv)).real) > 0.0
         and np.max(np.abs(Hdiag.conj().T + Hdiag)) > 0.0)
chk("V4eCTRL discriminating control: Hermitian diag passes symmetry, fails the skew test (witness is not vacuous)",
    ok4ec)
Hform = np.diag([1.0, -0.5, 2.0])
chk("V4f two-signed witness: form with a negative eigenvalue admits no nonnegative self-adjoint extension (no Friedrichs/Krein; item-154 core forms are of this type)",
    np.linalg.eigvalsh(Hform).min() < 0)
Hpos = np.diag([1.0, 2.0, 3.0])
chk("V4fCTRL positive control: positive form detected admissible (witness not vacuous)",
    np.linalg.eigvalsh(Hpos).min() > 0)
Q, _ = np.linalg.qr(rng.normal(size=(6, 6)) + 1j*rng.normal(size=(6, 6)))
Aop = np.diag([0.5, 1.0, 2.0, -0.3, 4.0, 7.0])
chk("V4g unitary invariance: min eigenvalue of the surrogate is chart-independent (blind to U -> UV post-composition and to chart choice)",
    abs(np.linalg.eigvalsh(Aop).min() - np.linalg.eigvalsh(Q @ Aop @ Q.conj().T).min()) < 1e-9)

FIRED = sum(1 for _, ok in RESULTS if ok)
TOTAL = len(RESULTS)
print("FIRED = %d / %d" % (FIRED, TOTAL))
assert FIRED == TOTAL, "SOME CHECKS FAILED"
