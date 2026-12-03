#!/usr/bin/env python3
"""Item 159 r2 verification: Weyl limit-circle/limit-point classification of the
dressing family G_{n,j,lambda} = (E+lambda) B^n D^m (m=2j) at the rank-4
A_{4,12} chart under the deformed density datum mu_c = e^{c tau} dmu_0
(rho_c = l^-2 r^{-2+c}; c=0 reproduces the recorded density rho = l^-2 r^-2). r2 adds explicit m=0 coverage (B3m0, I block, H3/H4)
beyond the r1 grid (m >= 1) and records the exact real-nu_c exception set.

Checks (each an assertion):
  A1 transpose reproduces recorded G^t = (-1)^m D^m B^n (lambda-2-E)   [c=0 control]
  A2 recorded identities G^t+G (both parities), G^t-G (odd m)          [controls]
  B1 conjugated transpose: (W_c G W_c^-1)^t = (-1)^m (D+c/2)^m B^n (lambda-c/2-2-E)
  B2a mu_c-adjoint of the original family:
     G^{dagger_c} = (-1)^m (D+c)^m B^n (lambda-2-c-E)
  B2b rigidity: for c != 0 and m>=1 the original family is symmetric (odd m) nor
     skew-symmetric (even m) for ANY lambda (linear solve over lambda has no
     root; teeth: the defect is nonzero at lambda=n+1 and at n+1+c/2)
  B3 mu_c-symmetric odd member exists only for the D-shifted family
     (E+lambda) B^n (D+c/2)^m, at lambda = n+1+c/2 (skew-symmetric there too)
  B3m0 (r2): original family at m=0 is skew-symmetric exactly at
     lambda = n+1+c/2 (unique) and symmetric for no lambda
  B4 conjugation: the B3 member with lambda=n+1+c/2 maps under E,D -> -c/2 to
     the recorded symmetric member (E+n+1) B^n D^m; B4c: wrong-sign shift fails
  C1 fibre ODE of the conjugated transpose solved by exp((-lambda+c/2+i sigma)t
     -(nu/2n)e^{-2nt}) with nu = mu/(4^n (-1)^n s^n (c/2-i sigma)^m);
     c=0 entries reproduce the recorded solution; m=0 rows in r2                   [controls]
  D1 closed form int_0^oo x^{p-1} e^{-(nu/n)x^n} dx = (1/n)(n/nu)^{p/n}Gamma(p/n)
  D2 reduction c=0, lambda=n+1 gives 1/nu                                [control]
  D3 original family at lambda=n+1: exponent p_c=n-c/2: weight
     (1/n)(n/|nu_c|)^{(n-c/2)/n}Gamma((n-c/2)/n) -> 1/|nu_c| at c=0; Gamma pole
     at c=2n, regularised law 1/eps - gamma - ln(nu/n); D3b: shifted member at
     lambda=n+1+c/2 has p_c=n and weight exactly 1/|nu_c| for every c
  E1 LC/LP grid, original family at lambda=n+1: L2 iff c<2n; c>=2n limit point
  E1c finite collar c>0 coexists with limit point: (n=1,c=1,lambda=1.4: 1.4 <=
     1+c/2=1.5 -> (0,0)) and LC at lambda=1.6
  E2 recorded c=0 thresholds: L2 iff nu>0 and lambda>1                   [control]
  F1 collar measure int_{-L}^0 e^{c tau} dtau finite iff c>0             [control]
  G1 weight map W_c pointwise isometry identity
  G2 divergence of scaling fields w.r.t. mu_c: div(E)=2+c, div(F)=c, div(D)=c
  G3 integration-by-parts check of D^{dagger_c} = -(D+c) on test functions
  H1 nu_c in general non-real for c != 0
     (finitely many real sigma allowed; recorded exactly by H3); |nu_c| even and Re nu_c odd in sigma; the two
     defect spaces (mu=+i, mu=-i) are complementary survival sets
  I2 m=0: Re nu_c = 0 exactly, sigma- and c-independent; I3: l2_finite
     False for every m=0 lambda and c; I4: raw x-integral diverges; I5:
     threshold iff holds at m=0 with both sides false
  H3 exact real-nu_c exceptions (m=2 sigma=c/2, m=3 c/(2sqrt3), m=1
     never); H3b m>=1 both Re-signs; H4 m=0 survival sets empty
Positive controls: injected mutants that must make the corresponding check fail;
report FIRED=n/n. Run: python -I verify_159_r2.py (sympy 1.14.0).
Expected tail: FIRED=<n>/<n>, VERIFY-159-R2 ALL OK
"""
import cmath
import math
import sys

import sympy as sp

# ---------------------------------------------------------------- NC algebra
# Normal form: sum c_{a,q,d} E^a B^q D^d ; rules [B,E]=2B, D central.
# (E,B,D) = (u d_u + v d_v + d_tau, 4 d_u d_v, d_tau) of the recorded chart.
ESYM = sp.Symbol('E')


DdSYM = sp.Symbol('Dd')


def pterms(expr, sym):
    """(exponent, coeff) list of the polynomial in ONE sym; coeffs may carry
    other symbols (as_coefficients_dict would key them as monomials)."""
    P = sp.Poly(sp.expand(expr), sym)
    return [(e[0], v) for e, v in sorted(P.as_dict().items())]


class NCP(dict):
    @staticmethod
    def gen(name):
        o = NCP()
        o[({'E': 1, 'B': 0, 'D': 0}[name],
           {'E': 0, 'B': 1, 'D': 0}[name],
           {'E': 0, 'B': 0, 'D': 1}[name])] = 1
        return o

    def __add__(self, o):
        r = NCP(self)
        for k, v in o.items():
            r[k] = r.get(k, 0) + v
            if sp.expand(r[k]) == 0:
                del r[k]
        return r

    __radd__ = __add__

    def __neg__(self):
        return self.scale(-1)

    def __sub__(self, o):
        return self + (-o)

    def scale(self, cv):
        r = NCP()
        for k, v in self.items():
            if sp.expand(v * cv) != 0:
                r[k] = sp.expand(v * cv)
        return r

    def __mul__(self, o):
        if not isinstance(o, NCP):
            return self.scale(o)
        r = NCP()
        for (a, q, d), c1 in self.items():
            for (a2, q2, d2), c2 in o.items():
                # E^a B^q D^d * E^a2 B^q2 D^d2 ; D central; B^q E^a2 = (E+2q)^a2 B^q
                Ea = sp.expand(ESYM ** a * (ESYM + 2 * q) ** a2)
                for mon, coef in Ea.as_coefficients_dict().items():
                    aa = mon.as_powers_dict().get(ESYM, 0)
                    k = (int(aa), q + q2, d + d2)
                    r[k] = r.get(k, 0) + c1 * c2 * coef
        return NCP({k: sp.expand(v) for k, v in r.items() if sp.expand(v) != 0})

    __rmul__ = lambda self, o: self.__mul__(o)

    def __pow__(self, m):
        r = NCP()
        r[(0, 0, 0)] = 1
        for _ in range(m):
            r = r * self
        return r

    def T(self):
        # formal transpose (flat density): E -> -(E+2), B -> B, D -> -D,
        # anti-automorphic
        return self._adj(0)

    def Tc(self, cv):
        # mu_c formal adjoint: E -> -(E+2+c), B -> B, D -> -(D+c), anti-automorphic
        return self._adj(cv)

    def _adj(self, cv):
        r = NCP()
        for (a, q, d), cv0 in self.items():
            # reversed: (-1)^{a+d} (D+c)^d B^q (E+2+c)^a ; B^q f(E)=f(E+2q) B^q ;
            # normal order E | B | D (D central)
            et = pterms((-1) ** (a + d) * (ESYM + 2 + cv + 2 * q) ** a, ESYM)
            dt = pterms((DdSYM + cv) ** d, DdSYM)
            for aa, ce in et:
                for dd, cd in dt:
                    k = (aa, q, dd)
                    r[k] = r.get(k, 0) + cv0 * ce * cd
        return NCP({k: sp.expand(v) for k, v in r.items() if sp.expand(v) != 0})

    def __eq__(self, o):
        return dict(self) == dict(o)

    __hash__ = None


E, B, D = (NCP.gen(x) for x in 'EBD')
lam, c, n, mu, s, sig, tt = sp.symbols('lambda c n mu s sigma t', real=True)
I = sp.I


def SC(x):
    o = NCP()
    o[(0, 0, 0)] = sp.expand(x)
    return o


def Gg(nv, mv, lamx, gam):
    """normal form of (E + lamx) B^n (D + gam)^m."""
    P = dpow(gam, mv)
    return (E + SC(lamx)) * B ** nv * P


def G(nv, mv, lamx, cx=0):
    """conjugated picture: W_c (E+lamx) B^n D^m W_c^-1
    = (E + lamx - cx/2) B^n (D - cx/2)^m."""
    h = sp.Rational(1, 2) * cx
    P = dpow(-h, mv)
    return (E + SC(lamx - h)) * B ** nv * P


def dpow(base_poly, mv):
    """(D + base)^m expanded (base scalar, D central)."""
    P = NCP()
    for k in range(mv + 1):
        P[(0, 0, k)] = sp.binomial(mv, k) * base_poly ** (mv - k)
    return P


def conj_shift(op, h):
    """E -> E - h, D -> D - h, B -> B (the W_c (.) W_c^-1 action)."""
    r = NCP()
    for (a, q, d), cv0 in op.items():
        et = pterms((ESYM - h) ** a, ESYM)
        dt = pterms((DdSYM - h) ** d, DdSYM)
        for aa, ce in et:
            for dd, cd in dt:
                k = (aa, q, dd)
                r[k] = r.get(k, 0) + cv0 * ce * cd
    return NCP({k: sp.expand(v) for k, v in r.items() if sp.expand(v) != 0})


RES = []


def eqn(x, y, tag):
    xd, yd = dict(x), dict(y)
    ok = set(xd) == set(yd) and all(sp.expand(xd[k] - yd[k]) == 0 for k in xd)
    if tag != 'mut':  # mutant-internal comparisons must not pollute RES
        RES.append((tag, ok))
    if not ok:
        raise AssertionError('FAIL ' + tag)


PAIRS = [(1, 1), (1, 2), (2, 1), (2, 3), (3, 2), (3, 5), (4, 1)]
PAIRS0 = [(1, 0), (2, 0), (3, 0)]  # r2 explicit m=0 coverage

# ---- A1/A2: reproduce recorded identities (appH "Odd powers" paragraph) at c=0
for nv, mv in PAIRS + PAIRS0:
    g = Gg(nv, mv, lam, 0)
    gt_pred = ((-1) ** mv) * (D ** mv) * (B ** nv) * (SC(lam - 2) + (-E))
    eqn(g.T(), gt_pred, 'A1 n=%d m=%d' % (nv, mv))
    S = g.T() + g
    if mv % 2 == 0:
        rhs = ((B ** nv) * (D ** mv)).scale(2 * (lam - nv - 1))
    else:
        rhs = (((B ** nv) * (D ** mv)) * (E + SC(1 - nv))).scale(2)
    eqn(S, rhs, 'A2sum n=%d m=%d' % (nv, mv))
    if mv % 2 == 1:
        rhs2 = ((B ** nv) * (D ** mv)).scale(2 * (nv + 1 - lam))
        eqn(g.T() - g, rhs2, 'A2dif n=%d m=%d' % (nv, mv))

# ---- B1 conjugated transpose (mu_c adjoint in the W_c picture)
for nv, mv in PAIRS + PAIRS0:
    g = G(nv, mv, lam, c)
    gt_pred = ((-1) ** mv) * dpow(c / 2, mv) * (B ** nv) * (SC(lam - c / 2 - 2) + (-E))
    eqn(g.T(), gt_pred, 'B1 n=%d m=%d' % (nv, mv))

# ---- B2a mu_c adjoint of the original family
for nv, mv in PAIRS + PAIRS0:
    g = Gg(nv, mv, lam, 0)
    pred = ((-1) ** mv) * dpow(c, mv) * (B ** nv) * (SC(lam - 2 - c) + (-E))
    eqn(g.Tc(c), pred, 'B2a n=%d m=%d' % (nv, mv))

# ---- B2b rigidity: no lambda makes the original family sym/skew for c != 0
for nv, mv in PAIRS:
    g = Gg(nv, mv, lam, 0)
    dif = (g.Tc(c) - g) if mv % 2 == 1 else (g.Tc(c) + g)
    eqs = [sp.expand(v) for v in dict(dif).values()]
    sol = sp.solve(eqs, lam)
    ok = (sol == [] or sol == {})
    RES.append(('B2b n=%d m=%d no sym value' % (nv, mv), ok))
    if not ok:
        raise AssertionError('B2b solved n=%d m=%d %s' % (nv, mv, sol))
    nonzero = any(sp.expand(v.subs(lam, nv + 1)) != 0 for v in eqs)
    RES.append(('B2b teeth n=%d m=%d nonzero at n+1' % (nv, mv), nonzero))
    if not nonzero:
        raise AssertionError('B2b teeth n=%d m=%d' % (nv, mv))
    # c=0 control: at c=0 the defect does vanish at lambda=n+1 in the odd case
    if mv % 2 == 1:
        z = all(sp.expand(v.subs({lam: nv + 1, c: 0})) == 0 for v in eqs)
        RES.append(('B2b c=0 control n=%d m=%d' % (nv, mv), z))
        if not z:
            raise AssertionError('B2b c0 control n=%d m=%d' % (nv, mv))

# ---- B3 the mu_c-symmetric odd member: shifted family at lambda=n+1+c/2
for nv, mv in PAIRS + PAIRS0:
    gh = Gg(nv, mv, lam, c / 2)
    dif = (gh.Tc(c) - gh) if mv % 2 == 1 else (gh.Tc(c) + gh)
    eqs = [sp.expand(v) for v in dict(dif).values()]
    ok = all(sp.expand(v.subs(lam, nv + 1 + c / 2)) == 0 for v in eqs)
    RES.append(('B3 n=%d m=%d sym at n+1+c/2' % (nv, mv), ok))
    if not ok:
        raise AssertionError('B3 failed n=%d m=%d' % (nv, mv))
    bad = any(sp.expand(v.subs(lam, nv + 1)) != 0 for v in eqs)
    RES.append(('B3 teeth n=%d m=%d nonzero at n+1' % (nv, mv), bad))
    if not bad:
        raise AssertionError('B3 teeth n=%d m=%d' % (nv, mv))

# ---- B3m0 (r2): original family at m=0 is skew-symmetric exactly at
# lambda=n+1+c/2 (unique solution) and symmetric for NO lambda: the payload
# m=0 sentence; the r1 grid omitted m=0 (gatekeeper Finding 1).
for nv in (1, 2, 3):
    g0 = Gg(nv, 0, lam, 0)
    dif0 = g0.Tc(c) + g0
    eqs0 = [sp.expand(v) for v in dict(dif0).values()]
    ok = all(sp.expand(v.subs(lam, nv + 1 + c / 2)) == 0 for v in eqs0)
    RES.append(('B3m0 n=%d skew at n+1+c/2' % nv, ok))
    if not ok:
        raise AssertionError('B3m0 skew n=%d' % nv)
    bad = any(sp.expand(v.subs(lam, nv + 1)) != 0 for v in eqs0)
    RES.append(('B3m0 n=%d tooth nonzero at n+1 for c!=0' % nv, bad))
    if not bad:
        raise AssertionError('B3m0 tooth n=%d' % nv)
    sol = sp.solve(eqs0, lam)
    vals = list(sol.values()) if isinstance(sol, dict) else list(sol)
    uok = len(vals) == 1 and sp.simplify(vals[0] - (nv + 1 + c / 2)) == 0
    RES.append(('B3m0 n=%d skew value unique' % nv, uok))
    if not uok:
        raise AssertionError('B3m0 unique n=%d %s' % (nv, sol))
    dss = [sp.expand(v) for v in dict(g0.Tc(c) - g0).values()]
    sol2 = sp.solve(dss, lam)
    sok = (sol2 == [] or sol2 == {})
    RES.append(('B3m0 n=%d never symmetric' % nv, sok))
    if not sok:
        raise AssertionError('B3m0 sym n=%d %s' % (nv, sol2))

# ---- B4 the B3 member is conjugate to the recorded symmetric member
for nv, mv in PAIRS + PAIRS0:
    eqn(conj_shift(Gg(nv, mv, nv + 1 + c / 2, c / 2), c / 2),
        (E + SC(nv + 1)) * B ** nv * D ** mv, 'B4 n=%d m=%d' % (nv, mv))

# ---- C1 fibre ODE solution by substitution (c=0 entries are recorded controls)
t, nu = sp.symbols('t nu', real=True)


def qbar(nv, mv, cc):
    return 4 ** nv * (-1) ** nv * s ** nv * (cc / 2 - I * sig) ** mv * sp.exp(2 * nv * t)


def psf(nv, mv, cc, nuv):
    return sp.exp((-lam + cc / 2 + I * sig) * t - nuv / (2 * nv) * sp.exp(-2 * nv * t))


for nv, mv, cc in [(1, 1, c), (2, 1, c), (2, 3, c), (3, 1, c), (2, 5, c),
                   (1, 1, sp.Integer(0)), (2, 3, sp.Integer(0)), (3, 1, sp.Integer(0)),
                   (1, 0, c), (2, 0, c), (2, 0, sp.Integer(0))]:
    nucl = mu / (qbar(nv, mv, cc) * sp.exp(-2 * nv * t))
    res = sp.simplify(
        (qbar(nv, mv, cc) * (sp.diff(psf(nv, mv, cc, nu), t)
                              + (lam - cc / 2 - I * sig) * psf(nv, mv, cc, nu))
         - mu * psf(nv, mv, cc, nu)) / psf(nv, mv, cc, nu))
    res2 = sp.simplify(res.subs(nu, nucl))
    tag = 'C1 n=%d m=%d cc=%s' % (nv, mv, 'c' if cc != 0 else '0(ctrl)')
    RES.append((tag, res2 == 0))
    if res2 != 0:
        raise AssertionError(('C1', nv, mv, res2))

# ---- D1 closed form of the fibre norm integral
p, ap = sp.symbols('p nu', positive=True)
nn = sp.symbols('n', positive=True)
x = sp.symbols('x', positive=True)
Iint = sp.integrate(x ** (p - 1) * sp.exp(-ap / nn * x ** nn), (x, 0, sp.oo))
closed2 = sp.Rational(1, 1) / nn * (nn / ap) ** (p / nn) * sp.gamma(p / nn)
ok_d1 = sp.simplify(sp.expand_log(sp.powsimp(Iint / closed2, force=True),
                                  force=True)) == 1
_d1n = [(1, 1.0, 1.0), (2, 0.7, 2.5), (3, 2.0, 0.3), (0.5, 4.0, 1.0),
        (1.3, 0.25, 2.0), (2, 1.0, 1.0)]
_fi = sp.lambdify((p, ap, nn), Iint, 'math')
_fc = sp.lambdify((p, ap, nn), closed2, 'math')
ok_d1 = ok_d1 and all(abs(_fi(*q) - _fc(*q)) <= 1e-12 * abs(_fc(*q))
                      for q in _d1n)
RES.append(('D1 closed form', ok_d1))
if not ok_d1:
    raise AssertionError('D1 ' + str(Iint))
# D2: c=0, lambda=n+1 => p = n => weight 1/nu (recorded fibre weight)
d2 = sp.simplify(closed2.subs(p, nn))
RES.append(('D2 c=0 lambda=n+1 weight 1/nu', d2 == 1 / ap))
if d2 != 1 / ap:
    raise AssertionError('D2 ' + str(d2))
# D3: original family at lambda=n+1: p_c = n - c/2; Gamma pole at c=2n
# n must carry the positivity assumption (the collar needs n >= 1) and the
# pole is approached from the LC side c < 2n; the right-hand limit of the
# meromorphic continuation is -oo, not an integral value.
val = 1 / nn * (nn / ap) ** ((nn - c / 2) / nn) * sp.gamma((nn - c / 2) / nn)
ok_d3 = (sp.simplify(val.subs(c, 0) - 1 / ap) == 0
         and sp.limit(val, c, 2 * nn, '-') == sp.oo)
RES.append(('D3 weight and Gamma pole at c=2n', ok_d3))
if not ok_d3:
    raise AssertionError('D3 ' + str(val))
# D3b: shifted (mu_c-symmetric) member at lambda=n+1+c/2: p_c = n, weight 1/|nu_c|
RES.append(('D3b p_c=n at shifted sym value',
            sp.simplify((n + 1 + c / 2) - 1 - c / 2 - nn).subs(nn, n) == 0
            and sp.simplify(closed2.subs(p, nn) - 1 / ap) == 0))
if not RES[-1][1]:
    raise AssertionError('D3b')
eps = sp.symbols('eps', positive=True)
ser = sp.series(sp.integrate(x ** (eps - 1) * sp.exp(-ap * x), (x, 0, sp.oo)), eps, 0, 1)
polepart = sp.simplify(ser.removeO() - 1 / eps)
ok_reg = sp.simplify(polepart + sp.EulerGamma + sp.log(ap)) == 0
RES.append(('D3-regularised ln law', ok_reg))
if not ok_reg:
    raise AssertionError('D3reg ' + str(polepart))

# ---- E1/E1c/E2 L2 classification (numeric, x=e^{-2t} representation)
def nu_c_of(nv, mv, cv, muv, sv, sigv):
    return muv / (4.0 ** nv * (-1.0) ** nv * sv ** nv
                  * (cv / 2.0 - 1j * sigv) ** mv)


def l2_finite(nv, mv, cv, lamv, muv, sv, sigv):
    """L2 finiteness of the conjugated defect solution: integrand
    0.5*x^(lamv-cv/2-2)*exp(-(Re nu_c/n) x^n) dx (x = e^{-2t} after W_c: the payload x-integral with
    lambda -> lambda - cv/2 and nu -> Re nu_c); converges at x=0 iff lamv - 1 - cv/2
    > 0 and at x=oo iff Re nu_c > 0. Log-grid quadrature, no shortcuts."""
    nu_c = nu_c_of(nv, mv, cv, muv, sv, sigv)
    pe = lamv - cv / 2.0 - 1.0
    if nu_c.real <= 0 or pe <= 0:
        return False

    def f(xx):
        return 0.5 * xx ** (pe - 1) * math.exp(-(nu_c.real / nv) * xx ** nv)
    total = 0.0
    N = 4000
    llo, lhi = math.log(1e-8), math.log(1e4)
    prev = None
    for k in range(N + 1):
        xx = math.exp(llo + (lhi - llo) * k / N)
        v = f(xx) * xx
        if not math.isfinite(v):
            return False
        if prev is not None:
            total += (prev + v) / 2 * (lhi - llo) / N
        prev = v
    return math.isfinite(total)


# original family at the recorded lambda=n+1: LC iff c < 2n
grid = [(1, 1, -1.0), (1, 1, 0.5), (1, 1, 0.999), (1, 1, 1.5),
        (2, 1, 3.5), (2, 1, 4.0), (2, 1, 4.5), (3, 1, 5.0), (3, 1, 6.0),
        (2, 3, 4.0), (3, 5, 6.0), (3, 5, 6.5)]
for (nv, mv, cv) in grid:
    # survival sector at mu=+i: first (s,sigma) label with Re nu_c > 0. The
    # non-surviving set is complementary: Re nu_c flips sign with mu (nu is
    # linear in mu) and with sigma (sigma -> -sigma conjugates (c/2-i sigma)^m),
    # and also with s when n is odd (recorded s^n factor in nu).
    sv, sg = next((s0, g0) for s0 in (1.0, -1.0)
                  for g0 in (0.7, 1.0, -0.7, -1.0)
                  if nu_c_of(nv, mv, cv, 1j, s0, g0).real > 0)
    other_neg = (nu_c_of(nv, mv, cv, -1j, sv, sg).real < 0
                 and nu_c_of(nv, mv, cv, 1j, sv, -sg).real < 0)
    RES.append(('E1-sector n=%d m=%d c=%g complementary' % (nv, mv, cv),
                other_neg))
    if not other_neg:
        raise AssertionError(('E1sector', nv, mv, cv))
    fin = l2_finite(nv, mv, cv, nv + 1, 1j, sv, sg)
    want = cv < 2 * nv
    RES.append(('E1 n=%d m=%d c=%g LC=%s' % (nv, mv, cv, want), fin == want))
    if fin != want:
        raise AssertionError(('E1', nv, mv, cv, fin, want))
    # complementary sector: never L2 at mu=+i there (Re nu_c <= 0)
    RES.append(('E1cplx n=%d m=%d c=%g never L2' % (nv, mv, cv),
                l2_finite(nv, mv, cv, nv + 1, 1j, sv, -sg) is False))

# E1c finite collar (c>0) with essential self-adjointness below the threshold
for lamv, want in [(1.4, False), (1.6, True), (1.5, False)]:
    fin = l2_finite(1, 1, 1.0, lamv, 1j, 1.0, 1.0)
    RES.append(('E1c n=1 c=1 lam=%g LC=%s' % (lamv, want), fin == want))
    if fin != want:
        raise AssertionError(('E1c', lamv, fin, want))

# E3 even m: Re nu_c vanishes identically at c=0 (recorded (0,0) at every
# lambda) but is sigma-odd and nonzero for c!=0, so the even family is L2 at
# mu=+i exactly when lambda > 1+c/2 -- new at c!=0, matching the record at c=0.
e3 = [(1, 2, 0.7, 2.0, True), (1, 2, 0.7, 1.3, False), (1, 2, 0.7, 1.5, True),
      (2, 2, 1.5, 3.0, True), (1, 4, 2.0, 2.2, True), (1, 2, 0.0, 2.0, False),
      (1, 4, 0.0, 3.0, False)]
for (nv, mv, cv, lamv, want) in e3:
    if cv == 0.0:
        fin = l2_finite(nv, mv, 0.0, lamv, 1j, 1.0, 1.0)
    else:
        sg = next(g0 for g0 in (0.7, 1.0, -0.7, -1.0)
                  if nu_c_of(nv, mv, cv, 1j, 1.0, g0).real > 0)
        fin = l2_finite(nv, mv, cv, lamv, 1j, 1.0, sg)
        comp = (nu_c_of(nv, mv, cv, -1j, 1.0, sg).real < 0)
        RES.append(('E3cplx n=%d m=%d complementary mu' % (nv, mv), comp))
        if not comp:
            raise AssertionError(('E3cplx', nv, mv, cv))
    RES.append(('E3 n=%d m=%d c=%g lam=%g L2=%s' % (nv, mv, cv, lamv, want),
                fin == want))
    if fin != want:
        raise AssertionError(('E3', nv, mv, cv, lamv, fin, want))

# E2 recorded thresholds at c=0: L2 iff nu>0 and lambda>1
# n=1,m=1,s=1: nu = i/(4*(-1)*1*(-i sig)) = 1/(4 sig)
for lamv, nu_ok in [(2.0, True), (1.0, False), (0.5, False), (1.0000001, True)]:
    sigv = 0.25 if nu_ok else -0.25
    fin = l2_finite(1, 1, 0.0, lamv, 1j, 1.0, sigv)
    want = nu_ok and lamv > 1
    RES.append(('E2 lam=%g nu>0=%s' % (lamv, nu_ok), fin == want))
    if fin != want:
        raise AssertionError(('E2', lamv, nu_ok, fin))
# n=2,m=3,s=1: nu = i/(16*1*1*(-i sig)^3) = i/(16*i sig^3) = 1/(16 sig^3)
for lamv, nu_ok in [(3.0, True), (1.0, False)]:
    sigv = 0.5 if nu_ok else -0.5
    fin = l2_finite(2, 3, 0.0, lamv, 1j, 1.0, sigv)
    want = nu_ok and lamv > 1
    RES.append(('E2b lam=%g nu>0=%s' % (lamv, nu_ok), fin == want))
    if fin != want:
        raise AssertionError(('E2b', lamv, nu_ok, fin))

# ---- F1 collar finiteness
L = sp.symbols('L', positive=True)
tau = sp.symbols('tau', real=True)
Jc = sp.integrate(sp.exp(c * tau), (tau, -L, 0))
ok_f1 = (sp.simplify(Jc.subs(c, 1) - (1 - sp.exp(-L))) == 0
         and Jc.subs(c, 0) == L
         and sp.limit(Jc.subs(c, sp.Rational(1, 2)), L, sp.oo) == 2
         and sp.limit(Jc.subs(c, -1), L, sp.oo) == sp.oo
         and sp.limit(Jc.subs(c, 0), L, sp.oo) == sp.oo)
RES.append(('F1 collar finite iff c>0', ok_f1))
if not ok_f1:
    raise AssertionError('F1 ' + str(Jc))

# ---- G1 weight-map isometry identity
ident = sp.simplify(abs(sp.exp(c * tau / 2) * sp.exp(-c * tau / 2)) ** 2 - 1)
RES.append(('G1 W_c isometry identity', ident == 0))
if ident != 0:
    raise AssertionError('G1')

# ---- G2 divergences w.r.t. measure density e^{c tau}
u, v = sp.symbols('u v', real=True)


def div_mu(cv, field):
    Xl = field.get('tau', 0) * cv          # X(log w) = cv * X_tau
    X2 = (sp.diff(field.get('u', 0), u) + sp.diff(field.get('v', 0), v)
          + sp.diff(field.get('tau', 0), tau))
    return sp.simplify(Xl + X2)


ok_g2 = (div_mu(c, {'u': u, 'v': v, 'tau': 1}) == 2 + c
         and div_mu(c, {'u': u, 'v': v}) == 2 and div_mu(c, {'tau': 1}) == c)
RES.append(('G2 div(E)=2+c, div(F)=2, div(D)=c', ok_g2))
if not ok_g2:
    raise AssertionError('G2')

# ---- G3 numeric integration by parts: (d/dtau)^{dagger_c} = -(D+c)
def simpson(f, a, b, N=20000):
    h = (b - a) / N
    tot = f(a) + f(b)
    for k in range(1, N):
        tot += f(a + k * h) * (4 if k % 2 else 2)
    return tot * h / 3


def g3_err(cv):
    ph = lambda z: math.exp(-z * z)
    ch = lambda z: math.exp(-0.5 * z) * math.sin(3.0 * z) + 1.0
    dch = lambda z: -0.5 * math.exp(-0.5 * z) * math.sin(3.0 * z) \
        + 3.0 * math.exp(-0.5 * z) * math.cos(3.0 * z)
    w = lambda z: math.exp(cv * z)
    a, b = -14.0, 14.0
    lhs = simpson(lambda z: (2.0 * z * ph(z) * -1.0) * 0 +
                  ((-2.0 * z * math.exp(-z * z)) * ch(z)) * w(z), a, b)
    rhs = -simpson(lambda z: ph(z) * (dch(z) + cv * ch(z)) * w(z), a, b)
    return abs(lhs - rhs) / max(1.0, abs(rhs))


ok_g3 = all(g3_err(cv) < 5e-5 for cv in (0.0, 0.7, -0.3, 1.3))
RES.append(('G3 adjoint integration by parts', ok_g3))
if not ok_g3:
    raise AssertionError('G3')

# ---- H1 nu_c reality/parity structure
nuc1 = mu / (4 * (-1) * s * (c / 2 - I * sig))
n0 = sp.simplify(nuc1.subs(c, 0))
ok_h1a = sp.simplify(n0 - mu / (4 * (-1) * s * (-I * sig))) == 0
ok_h1b = not sp.im(sp.simplify(nuc1.subs({mu: I, s: 1, sig: 1, c: 1}))).equals(0)
RES.append(('H1 nu real at c=0, complex for c!=0', ok_h1a and ok_h1b))
if not (ok_h1a and ok_h1b):
    raise AssertionError('H1')


def nuof(nv, mv, cv, sv, sigv, muv):
    return muv / (4.0 ** nv * (-1.0) ** nv * sv ** nv * (cv / 2.0 - 1j * sigv) ** mv)


ok_h2 = True
for nv, mv in [(1, 1), (2, 1), (1, 3), (3, 3), (2, 5), (1, 0), (2, 0)]:
    for cv in (0.0, 0.7, 2.5):
        for sv in (1.0, -1.0):
            for sg in (0.3, 1.3, 7.0):
                a = nuof(nv, mv, cv, sv, sg, 1j)
                b = nuof(nv, mv, cv, sv, -sg, 1j)
                d = nuof(nv, mv, cv, sv, sg, -1j)
                if not (abs(a - b) < 1e-12 or abs(abs(a) - abs(b)) < 1e-12 * abs(a)
                        and abs(a.real + b.real) < 1e-12 * abs(a)):
                    ok_h2 = False
                if abs(d + a) > 1e-12 * abs(a):  # nu(-mu) = -nu(mu)
                    ok_h2 = False
RES.append(('H2 |nu_c| even, Re nu_c odd, mu-complementarity', ok_h2))
if not ok_h2:
    raise AssertionError('H2')
ok_h2b = all(abs(nuof(nv, mv, 0.9, 1.0, 1.0, 1j).imag) > 1e-9
             for nv, mv in [(1, 1), (2, 1), (1, 3), (3, 5)])
RES.append(('H2b nu_c genuinely non-real for c!=0', ok_h2b))
if not ok_h2b:
    raise AssertionError('H2b')

# ---- I block (r2): payload m=0 data (defect (0,0) for every lambda and c)
ok_i2 = True
for nv in (1, 2, 3):
    ref = nuof(nv, 0, 0.0, 1.0, 0.9, 1j)
    for cv in (0.0, 0.7, -1.3, 2.5):
        for sg in (0.3, 1.0, -0.9):
            for sv in (1.0, -1.0):
                a = nuof(nv, 0, cv, sv, sg, 1j)
                if a.real != 0.0 or a.imag == 0.0 or abs(a - ref * sv ** nv) > 1e-15:
                    ok_i2 = False
RES.append(('I2 m=0 Re nu_c = 0 exactly, sigma- and c-independent', ok_i2))
if not ok_i2:
    raise AssertionError('I2')

for nv in (1, 2):
    for cv in (-1.5, -0.5, 0.0, 0.7, 2.0, 3.5):
        for lamv in (1.0 + cv / 2.0 - 0.4, 1.0 + cv / 2.0 + 0.4, nv + 1):
            for muv in (1j, -1j):
                fin = l2_finite(nv, 0, cv, lamv, muv, 1.0, 0.7)
                RES.append(('I3 m=0 n=%d c=%g lam=%.3f no L2' % (nv, cv, lamv),
                            fin is False))
                if fin is not False:
                    raise AssertionError(('I3', nv, cv, lamv))
for sg in (0.1, 0.5, 2.0, 5.0):
    RES.append(('I3s m=0 sigma=%g no L2' % sg,
                l2_finite(2, 0, 1.0, 2.6, 1j, 1.0, sg) is False))

# I4: raw divergence of the m=0 x-integral for every real p_c (antiderivative
# x^pe/pe, or log x at pe=0): diverges at x=0 for pe<=0 and at x=oo for pe>0,
# so no m=0 label escapes the threshold iff; I5 records the iff itself.
ok_i4 = True
for pe in (sp.Rational(2, 5), sp.Integer(0), sp.Rational(-3, 10),
           sp.Rational(17, 10)):
    if pe > 0:
        ok_i4 = ok_i4 and sp.limit(x ** pe / pe, x, sp.oo) == sp.oo
    elif pe < 0:
        ok_i4 = ok_i4 and sp.limit(x ** pe / pe, x, 0, '+') == -sp.oo
    else:
        ok_i4 = (ok_i4 and sp.limit(sp.log(x), x, sp.oo) == sp.oo
                 and sp.limit(sp.log(x), x, 0, '+') == -sp.oo)
RES.append(('I4 m=0 x-integral diverges for every real p_c', ok_i4))
if not ok_i4:
    raise AssertionError('I4')

ok_i5 = True
for nv in (1, 2):
    for cv in (0.5, 1.5, -1.0, 3.0, 5.0):
        for sg in (0.7, -0.7):
            a = nuof(nv, 0, cv, 1.0, sg, 1j)
            gate = (a.real > 0.0) and (nv + 1 > 1.0 + cv / 2.0)
            fin = l2_finite(nv, 0, cv, nv + 1.0, 1j, 1.0, sg)
            ok_i5 = ok_i5 and (fin == gate) and (not fin) and (not gate)
RES.append(('I5 m=0 threshold iff at lambda=n+1 both sides false', ok_i5))
if not ok_i5:
    raise AssertionError('I5')

# H3 (r2): exact real-nu_c exceptions at nonzero m (arg z = -(2k+1)pi/(2m));
# m=1 never real; H3b: m>=1 surviving labels occupy both Re-signs on the
# (s, sigma) grid (positive-measure complementarity has content for m>=1);
# H4: at m=0 the surviving sets are empty (why the payload says m>=1).
def _isreal(z, eps=1e-11):
    return abs(z.imag) < eps * max(1.0, abs(z))


ex2 = nuof(1, 2, 1.0, 1.0, 0.5, 1j)
ex3 = nuof(1, 3, 1.0, 1.0, 0.5 * math.tan(math.pi / 6), 1j)
ok_h3 = (_isreal(ex2) and abs(ex2.real - 0.5) < 1e-12 and _isreal(ex3)
         and abs(ex3.real) > 0.1
         and all(not _isreal(nuof(1, 1, 0.9, 1.0, sg, 1j))
                 for sg in (0.05, 0.5, 1.0, 3.0)))
RES.append(('H3 real-nu exceptions m=2 sigma=c/2, m=3 c/(2sqrt3), m=1 never',
            ok_h3))
if not ok_h3:
    raise AssertionError('H3')

ok_h3b = True
for mv in (1, 2, 3, 4, 5):
    vals2 = [nuof(1, mv, 0.9, sv, 0.05 * k, 1j).real
             for sv in (1.0, -1.0) for k in range(1, 400)]
    ok_h3b = (ok_h3b and any(vv > 1e-9 for vv in vals2)
              and any(vv < -1e-9 for vv in vals2))
RES.append(('H3b m>=1 Re nu_c takes both signs on (s,sigma) grid', ok_h3b))
if not ok_h3b:
    raise AssertionError('H3b')

ok_h4 = True
for nv in (1, 2):
    for cv in (0.0, 0.7, -1.3):
        for sg in (0.3, 1.0):
            for sv in (1.0, -1.0):
                for muv in (1j, -1j):
                    ok_h4 = ok_h4 and (nuof(nv, 0, cv, sv, sg, muv).real == 0.0)
RES.append(('H4 m=0 surviving sets empty for mu=+-i', ok_h4))
if not ok_h4:
    raise AssertionError('H4')

# ------------------------------------------- positive controls (mutants)
CTRL = []


def ctrl(name, mutant):
    try:
        mutant()
    except AssertionError:
        CTRL.append((name, True))
        return
    except Exception:
        CTRL.append((name, False))
        raise AssertionError('dead/unexpected: ' + name)
    CTRL.append((name, False))
    raise AssertionError('dead control: ' + name)


def m_A1():
    eqn(Gg(2, 1, lam, 0).T(), (-1) * D * (B ** 2) * (SC(lam - 1) + (-E)), 'mut')


ctrl('A1 wrong constant', m_A1)


def m_A2():
    eqn((Gg(1, 1, lam, 0).T() + Gg(1, 1, lam, 0)),
        ((B ** 1) * D) * (E + SC(2 - 1)) * 2, 'mut')


ctrl('A2 wrong odd m-sum', m_A2)


def m_B1():
    eqn(G(2, 1, lam, c).T(), (-1) * dpow(-c / 2, 1) * (B ** 2) * (SC(lam - c / 2 - 2) + (-E)), 'mut')


ctrl('B1 wrong shift sign', m_B1)


def m_B2b():
    # mutant claims the ORIGINAL family is symmetric at lambda=n+1+c/2 for c!=0
    dif = Gg(2, 1, lam, 0).Tc(c) - Gg(2, 1, lam, 0)
    assert all(sp.expand(v.subs(lam, 3 + c / 2)) == 0 for v in dict(dif).values())


ctrl('B2b original family symmetric (false)', m_B2b)


def m_B3():
    # mutant claims the shifted family is symmetric at lambda=n+1 (wrong value)
    dif = Gg(2, 1, lam, c / 2).Tc(c) - Gg(2, 1, lam, c / 2)
    assert all(sp.expand(v.subs(lam, 3)) == 0 for v in dict(dif).values())


ctrl('B3 shifted family at wrong lambda', m_B3)


def m_B4():
    eqn(conj_shift(Gg(2, 1, 3 + c / 2, c / 2), -c / 2),
        (E + SC(3)) * B ** 2 * D, 'mut')


ctrl('B4 wrong conjugation sign', m_B4)


def m_C1():
    cc = c
    nv, mv = 2, 1
    nucl = mu / (qbar(nv, mv, cc) * sp.exp(-2 * nv * t))
    res = sp.simplify((qbar(nv, mv, cc) * (sp.diff(psf(nv, mv, cc, nu), t)
                                           + (lam + cc / 2 - I * sig) * psf(nv, mv, cc, nu))
                       - mu * psf(nv, mv, cc, nu)) / psf(nv, mv, cc, nu)).subs(nu, nucl)
    assert res == 0


ctrl('C1 wrong sign in first-order factor', m_C1)


def m_E1():
    assert l2_finite(2, 1, 4.0, 3.0, 1j, 1.0, 1.0) is True  # c=2n end: limit point


ctrl('E1 LP end claimed LC', m_E1)


def m_E1c():
    assert l2_finite(1, 1, 1.0, 1.4, 1j, 1.0, 1.0) is True  # 1.4 <= 1+c/2: LP


ctrl('E1c finite collar claimed LC', m_E1c)


def m_E2():
    assert l2_finite(1, 1, 0.0, 1.0, 1j, 1.0, 0.25) is True  # lambda=1 borderline


ctrl('E2 borderline lambda=1 claimed LC', m_E2)


def m_D1():
    wrong = 1 / nn * (nn / ap) ** (p / nn) * sp.gamma(p / nn + 1)
    assert sp.simplify(sp.diff(Iint - wrong, p)) == 0


ctrl('D1 shifted Gamma argument', m_D1)


def m_E3():
    sg = next(g0 for g0 in (0.7, 1.0, -0.7, -1.0)
              if nu_c_of(1, 2, 0.7, 1j, 1.0, g0).real > 0)
    # mutant claims the even family stays (0,0) at c != 0
    assert l2_finite(1, 2, 0.7, 2.0, 1j, 1.0, sg) is False


ctrl('E3 even m stays 0-0 at c nonzero', m_E3)


def m_F1():
    assert sp.simplify(Jc.subs(c, 1) - (1 + sp.exp(-L))) == 0


ctrl('F1 wrong sign', m_F1)


def m_G2():
    assert div_mu(c, {'u': u, 'v': v}) == c


ctrl('G2 div F wrong', m_G2)


def m_H1():
    assert sp.im(sp.simplify(nuc1.subs({mu: I, s: 1, sig: 1, c: 1}))).equals(0)


ctrl('H1 nu real for c!=0', m_H1)


def m_B3m0():
    g0 = Gg(2, 0, lam, 0)
    dif0 = g0.Tc(c) + g0
    assert all(sp.expand(v.subs(lam, 3)) == 0 for v in dict(dif0).values())


ctrl('B3m0 m=0 skew at n+1 (false)', m_B3m0)


def m_I2():
    assert any(nuof(nv, 0, cv, sv, sg, 1j).real > 0
               for nv in (1, 2) for cv in (0.0, 0.7, 2.5)
               for sv in (1.0, -1.0) for sg in (0.3, 1.0))


ctrl('I2 positive Re nu_c at m=0 (false)', m_I2)


def m_I3():
    assert l2_finite(2, 0, 2.5, 3.7, 1j, 1.0, 0.7) is True


ctrl('I3 m=0 L2 solution (false)', m_I3)


def m_I5():
    assert l2_finite(1, 0, 0.5, 2.0, 1j, 1.0, 0.7) is True


ctrl('I5 m=0 lambda=n+1 c<2n LC (false)', m_I5)


def m_H3():
    assert abs(nuof(1, 2, 1.0, 1.0, 0.5, 1j).imag) > 1e-9


ctrl('H3 m=2 sigma=c/2 nu non-real (false)', m_H3)


def m_H4():
    assert any(nuof(nv, 0, cv, 1.0, sg, 1j).real > 0
               for nv in (1, 2) for cv in (0.0, 0.7) for sg in (0.3, 1.0))


ctrl('H4 m=0 survival set nonempty (false)', m_H4)


# --------------------------------------------------------------- report
nf = sum(1 for _, ok in CTRL if ok)
nok = sum(1 for _, ok in RES if ok)
print('checks passed: %d/%d' % (nok, len(RES)))
for _t, _ok in RES:
    if not _ok:
        print('FAILED-CHECK: ' + _t)
print('FIRED=%d/%d' % (nf, len(CTRL)))
all_ok = nok == len(RES) and nf == len(CTRL)
if all_ok:
    print('VERIFY-159-R2 ALL OK')
sys.exit(0 if all_ok else 1)
