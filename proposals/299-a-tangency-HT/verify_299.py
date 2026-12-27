#!/usr/bin/env python3
"""Package 299 (Problem A, edge A.HT-tangency-resolution-controlled): verification pack.

Run from the repository root (writes nothing; capture stdout to verify_299.out):
    python proposals/299-a-tangency-HT/verify_299.py            # default set
    python proposals/299-a-tangency-HT/verify_299.py --offdef   # off-default parameter set

Objects (item 209 notation, one mode, b_J != 0, q.b = 0):
  kappa(y) = -1/2 (1_R(y) - 1_R(y+b)) cos(q.y) <zeta.dw>_y / <b.dw>_y ,  <f>_y = int_0^1 f(y+u b) du.
Midpoint variables z = y + b/2, W(z) = int_{-1/2}^{1/2} w(z+v b) dv, U(z) = (w(z+b/2)+w(z-b/2))/2:
  <zeta.dw>_y = zeta.dW(z),  <b.dw>_y = b.dW(z) = w(z+b/2)-w(z-b/2),
  crossing  <=>  |U - 1/2| < |b.dW|/2,   kappa = 1/2 cos(q.z) 1_cross zeta.dW / |b.dW|.
Tiers: A symbolic (sympy) per-line lemma; B quadrature of the pairing (2-D, 3-D), resolution-controlled near the
tangency set T = {b.n = 0}; C counterexample teeth; D integrability / sup of kappa; E the visual lead's numbers.
"""
import sys
import numpy as np
import sympy as sp
from scipy import integrate

OFFDEF = '--offdef' in sys.argv
NFAIL = [0]


def check(name, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + name + ('   ' + info if info else ''))
    if not ok:
        NFAIL[0] += 1


GLX, GLW = np.polynomial.legendre.leggauss(48)
AVX, AVW = np.polynomial.legendre.leggauss(24)
AVX, AVW = AVX / 2.0, AVW / 2.0          # nodes on [-1/2, 1/2], weights sum to 1

# ------------------------------------------------------------------------------------------------------------------
# A. Symbolic: per-line interval lemma.  On a transverse line (fixed t), with v = U - 1/2 and f = b.dW / |b| as a
# function of U, the crossing set is |v| < eps |f(1/2+v)| (eps = |b|/2) and the line integral of G/|f| over it is
# eps * (2 G0 + eps^2 * poly(f0, f1, f2, g0, g1, g2) + ...): no eps^1 term and no inverse power of f0.
# ------------------------------------------------------------------------------------------------------------------
print('=== A. symbolic per-line lemma')
e, s = sp.symbols('epsilon s', real=True)
f0, f1, f2, g0, g1, g2 = sp.symbols('f0 f1 f2 g0 g1 g2', real=True)
gfun = 1 + e * f1 * s + e**2 * f0 * f2 * s**2            # f(1/2 + eps f0 s) / f0
Gfun = g0 + e * f0 * s * g1 + e**2 * f0**2 * s**2 * g2  # G(1/2 + eps f0 s)
# endpoints: s = +g(s) and s = -g(s), solved as series in eps
sp_, sm_ = sp.symbols('sp sm')
a1, a2, a3, c1, c2, c3 = sp.symbols('a1 a2 a3 c1 c2 c3')
splus = 1 + a1 * e + a2 * e**2 + a3 * e**3
sminus = -1 + c1 * e + c2 * e**2 + c3 * e**3
eqp = sp.expand(sp.series(splus - gfun.subs(s, splus), e, 0, 4).removeO())
eqm = sp.expand(sp.series(sminus + gfun.subs(s, sminus), e, 0, 4).removeO())
solp = sp.solve([eqp.coeff(e, k) for k in (1, 2, 3)], [a1, a2, a3], dict=True)[0]
solm = sp.solve([eqm.coeff(e, k) for k in (1, 2, 3)], [c1, c2, c3], dict=True)[0]
splus, sminus = splus.subs(solp), sminus.subs(solm)
integrand = sp.expand(sp.series(Gfun / gfun, e, 0, 4).removeO())
anti = sp.integrate(integrand, s)
H = sp.expand(sp.series(anti.subs(s, splus) - anti.subs(s, sminus), e, 0, 3).removeO())   # = (line integral)/eps
h0, h1, h2 = [sp.simplify(H.coeff(e, k)) for k in (0, 1, 2)]
print('  H/eps = %s + eps*(%s) + eps^2*(%s) + O(eps^3)' % (h0, h1, sp.factor(h2)))
check('A1 leading coefficient 2*G0', sp.simplify(h0 - 2 * g0) == 0)
check('A2 no eps^1 term (relative remainder O(|b|^2))', sp.simplify(h1) == 0)
check('A3 eps^2 coefficient polynomial in f0 (no inverse power: uniform as b.dW -> 0)',
      sp.together(h2).as_numer_denom()[1].free_symbols.isdisjoint({f0}), 'h2 = %s' % sp.factor(h2))

# numeric cross-check of the lemma with f0 -> 0 (exact roots, adaptive quadrature)
def line_integral(eps, F0, F1=0.7, F2=-0.4, G=(1.3, 0.5, -0.8)):
    f = lambda v: F0 + F1 * v + F2 * v * v
    Gf = lambda v: G[0] + G[1] * v + G[2] * v * v
    # crossing interval endpoints: v = eps f(v) and v = -eps f(v) (F0 > 0, small eps)
    from scipy.optimize import brentq
    vp = brentq(lambda v: v - eps * f(v), 0.0, 1.0, xtol=1e-300, rtol=1e-15)
    vm = brentq(lambda v: v + eps * f(v), -1.0, 0.0, xtol=1e-300, rtol=1e-15)
    val, _ = integrate.quad(lambda v: Gf(v) / abs(f(v)), vm, vp, epsabs=0, epsrel=1e-13, limit=200)
    return val


worst = 0.0
for F0 in (1.0, 1e-2, 1e-4, 1e-6, 1e-9):
    for eps in (0.05, 0.025, 0.0125):
        r = (line_integral(eps, F0) - 2 * eps * 1.3) / eps**3
        worst = max(worst, abs(r))
check('A4 numeric: |line integral - 2 eps G0| / eps^3 bounded for f0 = 1 ... 1e-9', worst < 10.0,
      'max ratio %.4f' % worst)

# ------------------------------------------------------------------------------------------------------------------
# B. Quadrature of the pairing <phi, T_kappa psi> in the transverse-line form, no support restriction.
# Region R = {Q(x) = x.A x < 1}; omega with {omega > 1/2} = R and 1/2 a regular value.
# ------------------------------------------------------------------------------------------------------------------
def make_omega(A, kind, sig=0.25, eta=0.0, evec=None):
    A = np.asarray(A, float)
    if kind == 'tanhQ':                       # profile of the quadratic form
        def om(X):
            Q = np.einsum('...i,ij,...j->...', X, A, X)
            return 0.5 + 0.5 * np.tanh((1 - Q) / (2 * sig))

        def dom(X):
            Q = np.einsum('...i,ij,...j->...', X, A, X)
            sh = 1.0 / np.cosh((1 - Q) / (2 * sig))**2
            return (-0.5 * sh / (2 * sig))[..., None] * 2 * (X @ A)
        return om, dom
    if kind == 'aniso':                       # same R, profile depending on position beyond R
        ev = np.asarray(evec, float)

        def arg(X):
            Q = np.einsum('...i,ij,...j->...', X, A, X)
            return (1 - Q) * (1 + eta * (X @ ev)) / (2 * sig), Q

        def om(X):
            a, _ = arg(X)
            return 0.5 + 0.5 * np.tanh(a)

        def dom(X):
            a, Q = arg(X)
            sh = 1.0 / np.cosh(a)**2
            g = (-2 * (X @ A)) * (1 + eta * (X @ ev))[..., None] + (1 - Q)[..., None] * eta * ev
            return (0.5 * sh / (2 * sig))[..., None] * g
        return om, dom
    if kind == 'cubic':                       # monotone reparametrisation of tanhQ
        def om(X):
            Q = np.einsum('...i,ij,...j->...', X, A, X)
            u = (1 - Q)
            return 0.5 + 0.5 * np.tanh((u + 0.6 * u**3) / (2 * sig))

        def dom(X):
            Q = np.einsum('...i,ij,...j->...', X, A, X)
            u = (1 - Q)
            sh = 1.0 / np.cosh((u + 0.6 * u**3) / (2 * sig))**2
            return (-0.5 * sh * (1 + 1.8 * u**2) / (2 * sig))[..., None] * 2 * (X @ A)
        return om, dom
    raise ValueError(kind)


class Setup:
    """2-D or 3-D; b along bhat, the transverse line direction ew (orthogonal to b), passive coords ep (3-D)."""

    def __init__(self, A, bhat, ew, zeta, q, phi, psi, om, dom, inside=None, roots=None):
        self.A = np.asarray(A, float)
        self.bh = np.asarray(bhat, float) / np.linalg.norm(bhat)
        self.ew = np.asarray(ew, float) / np.linalg.norm(ew)
        self.zeta, self.q = np.asarray(zeta, float), np.asarray(q, float)
        self.phi, self.psi, self.om, self.dom = phi, psi, om, dom
        self.inside = inside if inside is not None else (lambda X: np.einsum('...i,ij,...j->...', X, self.A, X) < 1)
        self.roots = roots if roots is not None else self.quad_roots

    def quad_roots(self, base):
        """w with Q(base + w ew) = 1."""
        A, ew = self.A, self.ew
        a = ew @ A @ ew
        bb = 2 * base @ A @ ew
        c = base @ A @ base - 1
        d = bb * bb - 4 * a * c
        if d <= 0:
            return []
        r = np.sqrt(d)
        return [(-bb - r) / (2 * a), (-bb + r) / (2 * a)]

    def kappa_F(self, Z, beta, end_avg=False):
        b = beta * self.bh
        zp, zm = Z + b / 2, Z - b / 2
        up, um = self.om(zp), self.om(zm)
        bdW = up - um
        pts = Z[..., None, :] + AVX[:, None] * b
        dW = np.einsum('k,...ki->...i', AVW, self.dom(pts))
        if end_avg:                                   # tooth: averages over [z, z+b], not centred on z
            pts2 = Z[..., None, :] + (AVX[:, None] + 0.5) * b
            dW = np.einsum('k,...ki->...i', AVW, self.dom(pts2))
        cr = self.inside(zp) != self.inside(zm)
        c = np.cos(Z @ self.q)
        kap = np.where(cr, 0.5 * c * (dW @ self.zeta) / np.where(cr, np.abs(bdW), 1.0), 0.0)
        F = self.phi(zm) * self.psi(zp) + self.phi(zp) * self.psi(zm)
        return kap, F

    def per_line(self, base, beta, wlo=-50, whi=50, end_avg=False, power=None, supk=False):
        """int over the transverse line base + w ew of kappa F (or |kappa|^p, or sup|kappa|)."""
        b = beta * self.bh
        br = sorted(self.roots(base + b / 2) + self.roots(base - b / 2))
        br = [w for w in br if wlo < w < whi]
        edges = [wlo] + br + [whi]
        tot, smax = 0.0, 0.0
        for lo, hi in zip(edges[:-1], edges[1:]):
            if hi - lo <= 0:
                continue
            mid = base + 0.5 * (lo + hi) * self.ew
            if self.inside(mid + b / 2) == self.inside(mid - b / 2):
                continue
            w = 0.5 * (lo + hi) + 0.5 * (hi - lo) * GLX
            Z = base[None, :] + w[:, None] * self.ew[None, :]
            kap, F = self.kappa_F(Z, beta, end_avg)
            if supk:
                smax = max(smax, np.max(np.abs(kap)))
            elif power is None:
                tot += 0.5 * (hi - lo) * np.sum(GLW * kap * F)
            else:
                tot += 0.5 * (hi - lo) * np.sum(GLW * np.abs(kap)**power)
        return smax if supk else tot

    def lead_per_line(self, base, wlo=-50, whi=50):
        """-sum over crossings of base + w ew with dR of cos(q.z) (zeta.n) phi psi / |n.ew| (graph form)."""
        tot = 0.0
        for w in self.roots(base):
            if not (wlo < w < whi):
                continue
            z = base + w * self.ew
            n = self.A @ z
            n = n / np.linalg.norm(n)
            tot += -np.cos(z @ self.q) * (self.zeta @ n) * self.phi(z) * self.psi(z) / abs(n @ self.ew)
        return tot


def gauss(c, wdt):
    c = np.asarray(c, float)
    return lambda X: np.exp(-np.sum((X - c)**2, axis=-1) / (2 * wdt**2))


def pairing_2d(S, beta, tT, tlo, thi, **kw):
    f = lambda t: S.per_line(t * S.bh, beta, **kw)
    a, _ = integrate.quad(f, tlo, tT, epsabs=1e-13, epsrel=1e-11, limit=400)
    c, _ = integrate.quad(f, tT, thi, epsabs=1e-13, epsrel=1e-11, limit=400)
    return a + c


def lead_2d(S, tT, tlo, thi):
    g = lambda t: S.lead_per_line(t * S.bh)
    a, _ = integrate.quad(g, tlo, tT, epsabs=1e-14, epsrel=1e-12, limit=400)
    c, _ = integrate.quad(g, tT, thi, epsabs=1e-14, epsrel=1e-12, limit=400)
    return a + c


def tangency_points(A, bhat):
    u = np.array([-(A @ bhat)[1], (A @ bhat)[0]])
    u = u / np.sqrt(u @ A @ u)
    return u, -u


def slope(bs, es):
    return np.polyfit(np.log(bs), np.log(np.abs(es)), 1)[0]


def order1(bs, es):
    """Fit E = a b + c b^2 (+ d b^4 when 4 points): return a, the coefficient of an O(|b|) error."""
    bs, es = np.asarray(bs), np.asarray(es)
    cols = [bs, bs**2] + ([bs**4] if len(bs) >= 4 else [])
    return np.linalg.lstsq(np.stack(cols, 1), es, rcond=None)[0][0]


def run_case(name, A, bang, zeta, qmag, kind, wdt, center_shift=(0.0, 0.0), psi_shift=(0.0, 0.0), betas=None,
             eta=0.0, evec=(1.0, 0.0), sig=0.25, tooth=None):
    A = np.asarray(A, float)
    bh = np.array([np.cos(bang), np.sin(bang)])
    ew = np.array([-bh[1], bh[0]])
    TP, _ = tangency_points(A, bh)
    if TP @ ew < 0:
        TP = -TP
    nT = A @ TP / np.linalg.norm(A @ TP)
    if nT @ ew < 0:
        ew = -ew
    om, dom = make_omega(A, kind, sig=sig, eta=eta, evec=evec)
    phi = gauss(TP + np.asarray(center_shift), wdt)
    psi = gauss(TP + np.asarray(center_shift) + np.asarray(psi_shift), 1.15 * wdt)
    S = Setup(A, bh, ew, zeta, qmag * ew, phi, psi, om, dom)
    tT = TP @ bh
    tlo, thi = tT - 7 * wdt, tT + 7 * wdt
    # lines that cross dR only near TP: restrict w to the upper half (the far crossing carries e^{-...} weight)
    L = lead_2d(S, tT, tlo, thi)
    betas = betas or [0.2, 0.1, 0.05, 0.025]
    errs = []
    for be in betas:
        I = pairing_2d(S, be, tT, tlo, thi, end_avg=(tooth == 'end_avg'))
        if tooth == 'drop_window':
            I -= integrate.quad(lambda t: S.per_line(t * bh, be), tT - be / 4, tT + be / 4,
                                epsabs=1e-14, epsrel=1e-11, limit=200)[0]
        errs.append(I - L)
    sl = slope(betas, errs)
    a1 = order1(betas, errs)
    print('  %-34s L=% .10f  E/b^2 = %s  slope %.3f  O(|b|) coeff/|L| = %.2e' % (
        name, L, ' '.join('% .5f' % (x / b**2) for x, b in zip(errs, betas)), sl, abs(a1) / abs(L)))
    return S, L, betas, errs, sl, tT, TP


print('=== B. pairing with smooth vectors centred on a tangency point (no support restriction)')
if not OFFDEF:
    cases = [
        ('B1 ellipse, b along axis, oblique zeta', [[1 / 2.2**2, 0], [0, 1 / 1.3**2]], 0.0, [0.35, 0.60], 2.4,
         'tanhQ', 0.35, (0, 0), (0, 0)),
        ('B2 disc, zeta perp b', [[1, 0], [0, 1]], 0.0, [0.0, 1.0], 1.0, 'tanhQ', 0.3, (0.05, -0.02), (0.1, 0)),
        ('B3 ellipse, oblique b (asym. T)', [[0.5, 0.15], [0.15, 0.9]], 0.4, [0.2, -0.7], 1.7, 'tanhQ', 0.3,
         (0.0, 0.0), (0.07, -0.05)),
        ('B4 ellipse, oblique b, aniso omega', [[0.5, 0.15], [0.15, 0.9]], 0.4, [0.2, -0.7], 1.7, 'aniso', 0.3,
         (0.0, 0.0), (0.07, -0.05)),
    ]
else:
    cases = [
        ('B1o ellipse a=3,c=0.8, steep profile', [[1 / 9.0, 0], [0, 1 / 0.64]], 0.0, [-0.5, 0.9], 3.1, 'tanhQ',
         0.25, (0.03, 0.0), (0.0, 0.04)),
        ('B2o rotated ellipse, cubic profile', [[0.8, -0.3], [-0.3, 0.6]], 1.1, [0.9, 0.3], 0.6, 'cubic', 0.4,
         (-0.05, 0.02), (0.05, 0.05)),
        ('B3o oblique b, aniso eta=0.6', [[0.5, 0.15], [0.15, 0.9]], -0.7, [1.0, 0.1], 2.2, 'aniso', 0.35,
         (0.02, 0.02), (-0.06, 0.0)),
        ('B4o near-gauge zeta (small zeta_perp)', [[1 / 2.2**2, 0], [0, 1 / 1.3**2]], 0.0, [1.0, 0.02], 2.4,
         'tanhQ', 0.35, (0.0, 0.0), (0.0, 0.0)),
    ]
results = {}
for (nm, A, bang, zeta, qm, kind, wdt, cs, ps) in cases:
    extra = dict(eta=0.6 if 'eta=0.6' in nm else 0.5, evec=(0.6, 0.8)) if kind == 'aniso' else {}
    S, L, bs, es, sl, tT, TP = run_case(nm, A, bang, zeta, qm, kind, wdt, cs, ps, **extra)
    results[nm] = (S, L, bs, es, sl, tT, TP)
    a1 = abs(order1(bs, es)) / abs(L)
    check(nm + ': error slope 2, no O(|b|) term (uniform O(|b|^2) through T)',
          1.85 < sl < 2.2 and abs(L) > 1e-3 and a1 < 2e-3, 'slope %.3f, |L| %.4f, O(|b|)/|L| %.1e' % (sl, abs(L), a1))

# B5 the gauge direction zeta = lambda b: the error is O(|b|^2) by exact oddness
nm = 'B5 gauge zeta || b' if not OFFDEF else 'B5o gauge zeta || b, oblique'
ang = 0.0 if not OFFDEF else 0.4
A5 = [[1 / 2.2**2, 0], [0, 1 / 1.3**2]] if not OFFDEF else [[0.5, 0.15], [0.15, 0.9]]
S, L, bs, es, sl, tT, TP = run_case(nm, A5, ang, [0.8 * np.cos(ang), 0.8 * np.sin(ang)], 2.0, 'tanhQ', 0.35,
                                    (0.3, 0.0), (0.0, 0.0))
check(nm + ': slope 2, no O(|b|) term', 1.85 < sl < 2.2 and abs(order1(bs, es)) / abs(L) < 2e-3,
      'slope %.3f' % sl)

# B6 omega-dependence: two profiles with the same R differ at O(|b|^2), through T (twin of case 3, cubic profile)
key = list(results)[2]
S3, L3, bs3, es3 = results[key][:4]
c3 = cases[2]
S4, L4, bs4, es4 = run_case(c3[0] + ' [cubic twin]', c3[1], c3[2], c3[3], c3[4], 'cubic', *c3[6:])[:4]
d = [x - y for x, y in zip(es3, es4)]
sl = slope(bs3, d)
check('B6 difference of two omega with the same R: at most O(|b|^2) through T (slope >= 2)',
      sl > 1.85 and abs(L3 - L4) < 1e-12 and abs(order1(bs3, d)) < 2e-3 * abs(L3),
      'slope %.3f, leading terms equal: %s' % (sl, abs(L3 - L4) < 1e-12))
if not OFFDEF:   # the bound is attained: tanhQ vs the anisotropic profile of case B4 (same R)
    d2 = [x - y for x, y in zip(es3, results[list(results)[3]][3])]
    sl2 = slope(bs3, d2)
    check('B6b omega-dependence attained at order |b|^2 (tanhQ vs aniso, same R)', 1.8 < sl2 < 2.25,
          'slope %.3f, coefficient %.5f' % (sl2, d2[-1] / bs3[-1]**2))

# B7 per-line (slab) statement: |P(t) - L(t)| <= C |b|^2 uniformly, sampled down to |t - tT| = 1e-6 |b|
S, L, bs, es, sl, tT, TP = results[list(results)[0]]
rows = []
for be in (0.1, 0.05):
    mx = 0.0
    for dt in (1e-6, 1e-4, 1e-2, 0.1, 0.25, 0.5, 1.0, 3.0):
        for sg in (-1, 1):
            t = tT + sg * dt * be
            P = S.per_line(t * S.bh, be)
            Lt = S.lead_per_line(t * S.bh)
            mx = max(mx, abs(P - Lt) / be**2)
    rows.append(mx)
check('B7 per transverse line |P(t)-L(t)|/|b|^2 bounded down to |t-tT| = 1e-6|b| (both |b|)',
      max(rows) < 5.0 and rows[1] < 1.5 * rows[0] + 0.05, 'max ratios %s' % ['%.4f' % r for r in rows])

# B8 slab of half-width delta about T: equals its R_eps value up to C |b|^2 delta, for delta << |b| as well
for be in (0.1,):
    for dl in (0.01 * be, 0.25 * be, be):
        f = lambda t: S.per_line(t * S.bh, be) - S.lead_per_line(t * S.bh)
        v = integrate.quad(f, tT - dl, tT, epsabs=1e-15, limit=200)[0] + \
            integrate.quad(f, tT, tT + dl, epsabs=1e-15, limit=200)[0]
        check('B8 slab delta=%.3g|b|: |slab - R_eps slab| / (|b|^2 delta) bounded' % (dl / be),
              abs(v) / (be**2 * dl) < 5.0, 'ratio %.4f' % (abs(v) / (be**2 * dl)))

# B9 3-D (slice dimension): ellipsoid, b along x, Gaussian on a point of the tangency curve
print('=== B9. 3-D ellipsoid (dimension of the slice), tangency curve {x=0}')
A3 = np.diag([1 / 2.0**2, 1 / 1.6**2, 1 / 1.2**2]) if not OFFDEF else np.diag([1 / 2.6**2, 1 / 1.1**2, 1 / 1.4**2])
z3 = np.array([0.3, -0.4, 0.8]) if not OFFDEF else np.array([-0.6, 0.5, 0.5])
q3 = np.array([0.0, 0.0, 1.3])                     # q.b = 0
TP3 = np.array([0.0, 0.0, 1 / np.sqrt(A3[2, 2])])
om3, dom3 = make_omega(A3, 'tanhQ', sig=0.3)
w3 = 0.3
S3d = Setup(A3, [1, 0, 0], [0, 0, 1], z3, q3, gauss(TP3, w3), gauss(TP3 + [0.03, 0.02, 0], 1.1 * w3), om3, dom3)
tx, tw = np.polynomial.legendre.leggauss(40)
yx, yw = np.polynomial.legendre.leggauss(40)


def surf(fun):
    tot = 0.0
    for (lo, hi) in ((-6 * w3, 0.0), (0.0, 6 * w3)):
        for ti, twi in zip(0.5 * (hi - lo) * tx + 0.5 * (hi + lo), 0.5 * (hi - lo) * tw):
            for yi, ywi in zip(6 * w3 * yx, 6 * w3 * yw):
                tot += twi * ywi * fun(np.array([ti, yi, 0.0]))
    return tot


L3d = surf(lambda base: S3d.lead_per_line(base, wlo=0.0, whi=50))
e3 = []
b3 = [0.2, 0.1, 0.05, 0.025]
for be in b3:
    e3.append(surf(lambda base: S3d.per_line(base, be, wlo=0.0, whi=50)) - L3d)
sl = slope(b3, e3)
print('  L = %.10f  E/b^2 = %s' % (L3d, ' '.join('%.5f' % (x / b**2) for x, b in zip(e3, b3))))
a1 = abs(order1(b3, e3)) / abs(L3d)
check('B9 3-D pairing through the tangency curve: slope 2, no O(|b|) term', 1.8 < sl < 2.25 and abs(L3d) > 1e-3
      and a1 < 2e-3, 'slope %.3f, O(|b|)/|L| %.1e' % (sl, a1))

# ------------------------------------------------------------------------------------------------------------------
# C. Counterexample teeth: each must FAIL the uniform-O(|b|^2) test it is aimed at.
# ------------------------------------------------------------------------------------------------------------------
print('=== C. teeth')
c0 = cases[0]
extra = {}
_, L, bs, es, sl, _, _ = run_case('C1 tooth: drop window |t-tT|<|b|/4', *c0[1:], tooth='drop_window')
a1 = abs(order1(bs, es)) / abs(L)
check('C1 dropping the window pairs is detected (O(|b|) term present)', a1 > 2e-2, 'O(|b|)/|L| %.3f' % a1)
_, L, bs, es, sl, _, _ = run_case('C2 tooth: off-centre averages [z,z+b]', *c0[1:], tooth='end_avg')
a1 = abs(order1(bs, es)) / abs(L)
check('C2 off-centre averages are detected (O(|b|) term present)', a1 > 2e-2, 'O(|b|)/|L| %.3f' % a1)

# C3 null-tangency hypothesis: stadium with flat sides parallel to b (T has positive measure)
r0, Ls = 0.8, 1.0
def st_d(X):
    x = np.clip(X[..., 0], -Ls, Ls)
    return np.sqrt((X[..., 0] - x)**2 + X[..., 1]**2) - r0
def st_om(X):
    return 0.5 + 0.5 * np.tanh(-st_d(X) / (2 * 0.2))
def st_dom(X):
    x = np.clip(X[..., 0], -Ls, Ls)
    v = np.stack([X[..., 0] - x, X[..., 1]], -1)
    nv = np.linalg.norm(v, axis=-1)[..., None]
    sh = 1.0 / np.cosh(-st_d(X) / 0.4)**2
    return (-0.5 * sh / 0.4)[..., None] * v / np.maximum(nv, 1e-300)
def st_roots(base):
    t = base[0]
    if abs(t) <= Ls:
        return [-r0, r0]
    if abs(t) - Ls < r0:
        h = np.sqrt(r0**2 - (abs(t) - Ls)**2)
        return [-h, h]
    return []
Sst = Setup(np.eye(2), [1, 0], [0, 1], [0.3, 0.8], [0, 0.0], gauss([0, r0], 0.3), gauss([0.02, r0], 0.33),
            st_om, st_dom, inside=lambda X: st_d(X) < 0, roots=st_roots)
def st_lead(base):
    tot = 0.0
    for w in st_roots(base):
        z = base + w * np.array([0, 1.0])
        x = np.clip(z[0], -Ls, Ls)
        n = np.array([z[0] - x, z[1]]); n /= np.linalg.norm(n)
        tot += -(Sst.zeta @ n) * Sst.phi(z) * Sst.psi(z) / abs(n[1])
    return tot
Lst = integrate.quad(lambda t: st_lead(np.array([t, 0.0])), -2.5, 2.5, points=[-Ls, Ls], limit=400)[0]
Ist = [integrate.quad(lambda t: Sst.per_line(np.array([t, 0.0]), be), -2.5, 2.5, points=[-Ls, Ls],
                      limit=400, epsabs=1e-13)[0] for be in (0.1, 0.05)]
check('C3 stadium (flat side parallel to b): pairing misses the leading term at O(1) -> null-T needed',
      all(abs(I - Lst) > 0.3 * abs(Lst) for I in Ist), 'L=%.5f I=%s' % (Lst, ['%.5f' % x for x in Ist]))

# ------------------------------------------------------------------------------------------------------------------
# D. kappa itself near T: unbounded at every |b|; in L^p for p < 2; not in L^2.
# ------------------------------------------------------------------------------------------------------------------
print('=== D. integrability of kappa near T')
S, L, bs, es, sl, tT, TP = results[list(results)[0]]
be = 0.1
dts = np.array([1e-2, 1e-3, 1e-4, 1e-5]) * be
for p, want in ((1.0, 0.0), (1.5, -0.5), (2.0, -1.0)):
    vals = [S.per_line((tT + dt) * S.bh, be, power=p, wlo=0.0) for dt in dts]
    ex = np.polyfit(np.log(dts), np.log(vals), 1)[0]
    check('D1 per-line int |kappa|^%.1f ~ |t-tT|^(%.1f)' % (p, want), abs(ex - want) < 0.03, 'exponent %.4f' % ex)
sups = [S.per_line((tT + dt) * S.bh, be, supk=True, wlo=0.0) for dt in dts]
ex = np.polyfit(np.log(dts), np.log(sups), 1)[0]
check('D2 sup over crossing pairs of |kappa| on line t grows as |t-tT|^-1 (sup = infinity at fixed |b|)',
      abs(ex + 1) < 0.03, 'exponent %.4f, sup at 1e-5|b|: %.3e' % (ex, sups[-1]))

# ------------------------------------------------------------------------------------------------------------------
# E. the visual lead's numbers, recomputed (its model: ellipse a=2.2 along b, c=1.3, omega = 1/2+1/2 tanh(d/2 sigma),
# sigma = 0.09, d signed distance, zeta = (0.35, 0.60), q = (0, 2.4)); boundary-centred pairs z -+ b/2, z in dR.
# ------------------------------------------------------------------------------------------------------------------
print('=== E. visual lead (model-side) numbers, boundary-centred pairs')
ea, ec, sgm = 2.2, 1.3, 0.09
thg = np.linspace(0, 2 * np.pi, 4001)[:-1]


def ell_sdist(X):
    X = np.atleast_2d(X)
    out = np.empty(len(X))
    for k, x in enumerate(X):
        P = np.stack([ea * np.cos(thg), ec * np.sin(thg)], -1)
        th = thg[np.argmin(np.sum((P - x)**2, -1))]
        for _ in range(30):
            p = np.array([ea * np.cos(th), ec * np.sin(th)])
            dp = np.array([-ea * np.sin(th), ec * np.cos(th)])
            ddp = -p
            g = (p - x) @ dp
            hh = dp @ dp + (p - x) @ ddp
            th -= g / hh
        p = np.array([ea * np.cos(th), ec * np.sin(th)])
        dist = np.linalg.norm(p - x)
        out[k] = dist if (x[0] / ea)**2 + (x[1] / ec)**2 < 1 else -dist
    return out


def om_d(X):
    return 0.5 + 0.5 * np.tanh(ell_sdist(X) / (2 * sgm))


def arc(th):
    return integrate.quad(lambda u: np.hypot(ea * np.sin(u), ec * np.cos(u)), np.pi / 2, th)[0]


zeta_e, q_e = np.array([0.35, 0.60]), np.array([0.0, 2.4])
inside_e = lambda X: (X[..., 0] / ea)**2 + (X[..., 1] / ec)**2 < 1
win, kmax = [], []
for be in (0.03125, 0.0625, 0.125, 0.25, 0.5):
    b = np.array([be, 0.0])
    # window: smallest arc from T=(0,c) at which the boundary-centred pair crosses
    from scipy.optimize import brentq
    cross = lambda th: float(inside_e(np.array([ea * np.cos(th), ec * np.sin(th)]) + b / 2) !=
                             inside_e(np.array([ea * np.cos(th), ec * np.sin(th)]) - b / 2))
    ths = np.pi / 2 - np.linspace(1e-6, 0.5, 20001)
    k0 = np.argmax([cross(t) for t in ths])
    lo, hi = ths[k0 - 1], ths[k0]
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if cross(mid):
            hi = mid
        else:
            lo = mid
    win.append(abs(arc(hi)) / be)
    # |kappa| on boundary-centred pairs just outside the window, kappa with distance-based omega
    thk = hi - np.geomspace(1e-7, 0.3, 300)
    Z = np.stack([ea * np.cos(thk), ec * np.sin(thk)], -1)
    y = Z - b / 2
    uu = (np.arange(16) + 0.5) / 16
    num = np.zeros(len(Z))
    den = om_d(y + b) - om_d(y)
    h = 1e-6
    for u in uu:
        P = y + u * b
        g = np.stack([(om_d(P + [h, 0]) - om_d(P - [h, 0])) / (2 * h),
                      (om_d(P + [0, h]) - om_d(P - [0, h])) / (2 * h)], -1)
        num += (g @ zeta_e) / len(uu)
    ind = inside_e(y).astype(float) - inside_e(y + b).astype(float)
    kap = -0.5 * ind * np.cos(y @ q_e) * num / den
    kmax.append(np.max(np.abs(kap)))
print('  window half-width / |b| (arc, boundary-centred pairs): %s' % ' '.join('%.4f' % w for w in win))
check('E1 window half-width -> |b|/4 (lead: ~0.275|b|, not reproduced)', abs(win[0] - 0.25) < 0.005 and
      all(abs(w - 0.25) < 0.02 for w in win), 'values %s' % ['%.4f' % w for w in win])
bl = np.array([0.03125, 0.0625, 0.125, 0.25, 0.5])
ex = np.polyfit(np.log(bl[:3]), np.log(kmax[:3]), 1)[0]
print('  max|kappa| on boundary-centred pairs: %s ; |b|^2 max|kappa|: %s' %
      (' '.join('%.3e' % k for k in kmax), ' '.join('%.4f' % (k * b * b) for k, b in zip(kmax, bl))))
check('E2 max|kappa| over boundary-centred pairs ~ |b|^-2 (lead: fitted -1.97)', abs(ex + 2) < 0.15,
      'exponent %.3f' % ex)

# ------------------------------------------------------------------------------------------------------------------
# F. Boundary parametrisation outside the window: weight per d(sigma) d(tau) at the pair (z, tau),
# w(tau) = kappa |b.n(z)|, midpoint z + (1/2 - tau) v, v = sign(b.n) b.  Its odd moment relative to its mean is
# -(1/6) II(b,b)/(b.n) x (fraction carried by zeta_perp) + O(|b|^2): R-only, of order |b|/s at arc distance s from T.
# ------------------------------------------------------------------------------------------------------------------
print('=== F. odd part in tau of the boundary weight near T (R-only, ~ |b|/s)')
S, L, bs, es, sl, tT, TP = results[list(results)[0]]
A = S.A
tx_, tw_ = np.polynomial.legendre.leggauss(64)
tx_, tw_ = 0.5 * (tx_ + 1), 0.5 * tw_
Ainv_half = np.linalg.cholesky(np.linalg.inv(A))
def bpoint(th):
    return Ainv_half @ np.array([np.cos(th), np.sin(th)])
th0 = np.arctan2(*(np.linalg.solve(Ainv_half, TP))[::-1])
worst = 0.0
for be in (0.002, 0.001):
    for sarc in (0.03, 0.06, 0.12):
        for sg in (-1, 1):
            th = th0 + sg * sarc / np.linalg.norm(Ainv_half @ np.array([-np.sin(th0), np.cos(th0)]))
            z = bpoint(th)
            n = A @ z; n /= np.linalg.norm(n)
            b = be * S.bh
            v = np.sign(b @ n) * b
            Z = z[None, :] + (0.5 - tx_)[:, None] * v[None, :]
            kap, _ = S.kappa_F(Z, be)
            w = kap * abs(b @ n)
            O = np.sum(tw_ * (1 - 2 * tx_) * w) / np.sum(tw_ * w)
            # curvature of the ellipse at z and II(b_par, b_par)
            dz = Ainv_half @ np.array([-np.sin(th), np.cos(th)])
            ddz = -z
            kc = abs(dz[0] * ddz[1] - dz[1] * ddz[0]) / np.linalg.norm(dz)**3
            bpar = b - (b @ n) * n
            pred = kc * (bpar @ bpar) / abs(b @ n)
            frac = 1.0   # zeta_perp share of the weight -> 1 near T
            ratio = abs(O) / (pred / 6.0)
            worst = max(worst, abs(ratio - 1))
            print('  |b|=%.3f s=%+.2f  O=% .5e  |O|/(II(b,b)/(6|b.n|)) = %.4f   |b|/s = %.3f' %
                  (be, sg * sarc, O, ratio, be / sarc))
check('F1 odd boundary weight = II(b,b)/(6 b.n) in magnitude near T (within 8 per cent)', worst < 0.08,
      'max deviation %.3f' % worst)

print('SUMMARY: %d FAIL' % NFAIL[0])
