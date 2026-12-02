# -*- coding: ascii -*-
# Item 150 r1, script 1: rank-4 background operator identities (appH, paragraph
# "A noncentral rank-4 stationary point of the matrix action").
#
# Verified claims (all as operator identities on Schwartz functions on R^2):
#   (1) X_k = i*ell*E_k satisfy [X_k,X_l] = i*ell*c_{kl}^m X_m with the
#       A_{4,12} brackets: [X0,X2]=i ell X2, [X0,X3]=i ell X3,
#       [X1,X2]=i ell X3, [X1,X3]=-i ell X2, [X0,X1]=[X2,X3]=0.
#   (2) U_theta = e^{i theta X_1/ell} acts by pullback along the plane
#       rotation R_theta and alpha_theta = Ad_{U_theta} obeys
#       alpha_theta(X2) = cos(th) X2 - sin(th) X3,
#       alpha_theta(X3) = sin(th) X2 + cos(th) X3,
#       alpha_theta(X0) = X0, alpha_theta(X1) = X1.
#       Here (U_theta f)(zeta) = f(R_theta zeta), so
#       alpha_theta(X_k) f (z) = X_k (f o R_{-theta}) (R_theta z):
#       ONE application of X_k to the rotated function, evaluated at the
#       rotated point. The 1-jet of g = f o R_{-theta} at y = R_theta z is
#       value f(z), gradient R_theta grad f(z).
#   (3) U_{2pi} = identity on functions; e^{2 pi i X_1/ell} = 1 on the
#       domain of periodic functions (spectrum of X_1 is ell*Z on e^{i n phi});
#       X_1 psi_n = ell n psi_n computed in polar variables.
#   (4) Parameter coverage: (1) and (2) re-checked pointwise in numpy on a
#       concrete complex Schwartz function on a grid of ell, theta, points,
#       via exact 1-jets (brackets use the 2-jet through L1).
#
# Every symbolic bracket check is an identity on an undefined F(zeta1,zeta2);
# the covariance laws are checked symbolically on an explicit quadratic test
# function pF (all four components non-degenerate) and numerically on the grid.
# Positive controls (CTRL-*) inject the wrong sign / wrong operator and MUST be
# detected, otherwise the script fails.
#
# Re-run:  python -I proposals/150-a-dictionary-free-cut/check_cut_covariance_r1.py
# Expected invariant output: last line  CHECK-CUT-COVARIANCE PASS (...).

import time
import numpy as np
import sympy as sp

T0 = time.time()
x1, x2 = sp.symbols('zeta1 zeta2', real=True)
F = sp.Function('F')
ell, th = sp.symbols('ell theta', positive=True, real=True)
n = sp.symbols('n', integer=True)

# X_k = i*ell*E_k as differential/multiplication operators acting on expr:
def X(k, expr):
    if k == 0:   # i*ell*(zeta.grad + 1)
        return sp.I*ell*(x1*sp.diff(expr, x1) + x2*sp.diff(expr, x2) + expr)
    if k == 1:   # i*ell*(zeta2 d1 - zeta1 d2)
        return sp.I*ell*(x2*sp.diff(expr, x1) - x1*sp.diff(expr, x2))
    if k == 2:   # i*ell*(i zeta1)
        return -ell*x1*expr
    if k == 3:   # i*ell*(i zeta2)
        return -ell*x2*expr

def bracket(a, b, expr):
    return sp.expand(X(a, X(b, expr)) - X(b, X(a, expr)))

fails = []
controls = 0

def ts(expr):
    # collapse products/powers of sin(th), cos(th) produced by the two
    # substitutions below (composition R_{-th} o R_th must return to x)
    return sp.trigsimp(sp.expand(sp.expand_trig(expr)))

def expect_zero(name, expr):
    r = ts(expr)
    if r != 0 and not r.equals(0):
        fails.append(name + ': ' + str(r))
        return False
    return True

# ---- (1) bracket table on a generic test function -------------------------
gF = F(x1, x2)
iel = sp.I*ell
table = [
    (0, 2, lambda: iel*X(2, gF)),
    (0, 3, lambda: iel*X(3, gF)),
    (1, 2, lambda: iel*X(3, gF)),
    (1, 3, lambda: -iel*X(2, gF)),
    (0, 1, lambda: 0),
    (2, 3, lambda: 0),
]
for a, b, rhs in table:
    expect_zero('BRACKET[%d,%d]' % (a, b), bracket(a, b, gF) - rhs())
print('brackets done %.1fs' % (time.time()-T0))

# CTRL-1: the checker must detect a wrong bracket sign ([X1,X3] with + sign).
bad = sp.expand(bracket(1, 3, gF) - iel*X(2, gF))
if bad == 0:
    fails.append('CTRL-1 did not fire (bracket checker blind)')
else:
    controls += 1

# ---- (2) rotation covariance -------------------------------------------------
# Explicit rotation matrices (no Matrix.inv(): its determinant denominators
# sin^2+cos^2 survive substitution and block the trig collapse).
Rth = sp.Matrix([[sp.cos(th), -sp.sin(th)], [sp.sin(th), sp.cos(th)]])
Rminus = sp.Matrix([[sp.cos(th), sp.sin(th)], [-sp.sin(th), sp.cos(th)]])

# (U_theta f)(zeta) = f(R_theta zeta): pullback along the flow of d/dphi.
# Subs with a dict is SEQUENTIAL, so route both variables through temporary
# symbols to get a genuine simultaneous substitution (a rotated argument must
# not be re-substituted into the image of the other variable).
u1, u2 = sp.symbols('u1 u2')

def rotsub(expr, M):
    y = M*sp.Matrix([x1, x2])
    return expr.subs({x1: u1, x2: u2}).subs({u1: y[0], u2: y[1]})

def U(expr):
    return rotsub(expr, Rth)

def Uinv(expr):
    return rotsub(expr, Rminus)

def alpha(k, expr):
    # alpha_theta(X_k) f = U_theta ( X_k ( U_theta^{-1} f ) ): one X_k action
    return ts(U(X(k, Uinv(expr))))

cs, sn = sp.cos(th), sp.sin(th)
# Covariance on a concrete quadratic test function: exact for every angle,
# all four components nonzero. The general-operator statement is the hand
# computation in the proposal text; the numpy grid re-runs it pointwise.
pF = x1**2 + sp.Rational(3, 7)*x1*x2 - x2**2 + x1
expect_zero('ALPHA(X2)', alpha(2, pF) - (cs*X(2, pF) - sn*X(3, pF)))
expect_zero('ALPHA(X3)', alpha(3, pF) - (sn*X(2, pF) + cs*X(3, pF)))
expect_zero('ALPHA(X0)', alpha(0, pF) - X(0, pF))
expect_zero('ALPHA(X1)', alpha(1, pF) - X(1, pF))
print('covariance done %.1fs' % (time.time()-T0))

# CTRL-2: flipped sign in the covariance ansatz must be detected.
bad = ts(alpha(2, pF) - (cs*X(2, pF) + sn*X(3, pF)))
if bad == 0:
    fails.append('CTRL-2 did not fire (covariance checker blind)')
else:
    controls += 1

# ---- (4) pointwise parameter coverage in numpy -----------------------------
# Concrete Schwartz test function and its exact derivatives:
#   f = G + i H, G = exp(-|zeta-a|^2/2), a=(0.3,-0.7), H = zeta1 zeta2 - 0.5.
def jet2(z1, z2):
    u1, u2 = z1-0.3, z2+0.7
    G = np.exp(-(u1*u1 + u2*u2)/2.0)
    H = z1*z2 - 0.5
    G1, G2 = -u1*G, -u2*G
    return dict(v=G+1j*H, d1=G1+1j*z2, d2=G2+1j*z1,
                d11=(u1*u1-1)*G, d22=(u2*u2-1)*G, d12=u1*u2*G+1j)

# Coefficients of X_k = sum_a1 d1 + a2 d2 + b (with their first derivatives).
def lop_coeffs(k, z1, z2, L):
    il = 1j*L
    if k == 0:
        return dict(a1=il*z1, a2=il*z2, b=il,
                    a11=il, a12=0.0, a21=0.0, a22=il, b1=0.0, b2=0.0)
    if k == 1:
        return dict(a1=il*z2, a2=-il*z1, b=0.0,
                    a11=0.0, a12=il, a21=-il, a22=0.0, b1=0.0, b2=0.0)
    if k == 2:
        return dict(a1=0.0, a2=0.0, b=-L*z1, b1=-L, b2=0.0,
                    a11=0.0, a12=0.0, a21=0.0, a22=0.0)
    if k == 3:
        return dict(a1=0.0, a2=0.0, b=-L*z2, b1=0.0, b2=-L,
                    a11=0.0, a12=0.0, a21=0.0, a22=0.0)

def L1(k, J, z1, z2, L):
    """1-jet (v,d1,d2) of X_k f from the 2-jet J of f."""
    c = lop_coeffs(k, z1, z2, L)
    v = c['a1']*J['d1'] + c['a2']*J['d2'] + c['b']*J['v']
    d1 = (c['a1']*J['d11'] + c['a2']*J['d12'] + c['a11']*J['d1']
          + c['a21']*J['d2'] + c['b1']*J['v'] + c['b']*J['d1'])
    d2 = (c['a1']*J['d12'] + c['a2']*J['d22'] + c['a12']*J['d1']
          + c['a22']*J['d2'] + c['b2']*J['v'] + c['b']*J['d2'])
    return dict(v=v, d1=d1, d2=d2)

def Lval(k, J1, z1, z2, L):
    """value of X_k g at (z1,z2) from the 1-jet J1 of g."""
    c = lop_coeffs(k, z1, z2, L)
    return c['a1']*J1['d1'] + c['a2']*J1['d2'] + c['b']*J1['v']

def close(a, b, scale):
    return abs(a-b) <= 1e-9*scale

rng = np.random.default_rng(150)
pts = [(1.3, -0.7), (-2.1, 0.4), (0.0, 2.5), (-1.0, -1.0),
       (0.25, 0.25), (-0.6, 1.1)]
grid = [(lv, tv) for lv in (0.37, 1.0, 1.4, 2.0*np.pi)
        for tv in (0.0, 0.7, 1.9, 2.0*np.pi-0.4, 6.0)]
grid += [(float(rng.uniform(0.2, 3.0)), float(rng.uniform(0, 6.0)))
         for _ in range(6)]
ngrid = 0
for (Lv, Tv) in grid:
    cth, sth = np.cos(Tv), np.sin(Tv)
    for (p1, p2) in pts:
        ngrid += 1
        J = jet2(p1, p2)
        scale = 1.0 + abs(J['v'])*Lv + Lv*Lv
        # brackets: value of [X_a,X_b] f = X_a(X_b f) - X_b(X_a f)
        for (a, b, ck, sgn) in ((0, 2, 2, 1), (0, 3, 3, 1), (1, 2, 3, 1),
                                (1, 3, 2, -1), (0, 1, None, 0), (2, 3, None, 0)):
            Jb = L1(b, J, p1, p2, Lv)
            lhs = Lval(a, Jb, p1, p2, Lv)
            Ja = L1(a, J, p1, p2, Lv)
            lhs -= Lval(b, Ja, p1, p2, Lv)
            rhs = sgn*1j*Lv*Lval(ck, J, p1, p2, Lv) if ck is not None else 0.0
            if not close(lhs, rhs, scale):
                fails.append('NGRID bracket[%d,%d] L=%g t=%g pt=%s: %.3e'
                             % (a, b, Lv, Tv, (p1, p2), abs(lhs-rhs)))
        # covariance: alpha_theta(X_k f)(z) = X_k (f o R_{-theta})(R_theta z).
        # One X_k action on the 1-jet Jg of g = f o R_{-theta} at y = R_theta z:
        #   Jg = ( f(z), R_theta grad f(z) )   (gradients transform by R_theta).
        w1, w2 = cth*p1 - sth*p2, sth*p1 + cth*p2
        Jg = dict(v=J['v'],
                  d1=cth*J['d1'] - sth*J['d2'],
                  d2=sth*J['d1'] + cth*J['d2'])
        for k in (0, 1):
            lhs = Lval(k, Jg, w1, w2, Lv)
            rhs = Lval(k, J, p1, p2, Lv)
            if not close(lhs, rhs, scale):
                fails.append('NGRID alpha(X%d) fix L=%g t=%g pt=%s: %.3e'
                             % (k, Lv, Tv, (p1, p2), abs(lhs-rhs)))
        v2 = Lval(2, J, p1, p2, Lv)
        v3 = Lval(3, J, p1, p2, Lv)
        for (k, rs, ks) in ((2, cth, -sth), (3, sth, cth)):
            lhs = Lval(k, Jg, w1, w2, Lv)
            rhs = rs*v2 + ks*v3
            if not close(lhs, rhs, scale):
                fails.append('NGRID alpha(X%d) L=%g t=%g pt=%s: %.3e'
                             % (k, Lv, Tv, (p1, p2), abs(lhs-rhs)))
        # CTRL-1b/2b on the same data: wrong signs must miss measurably
        # (evaluated only where the difference is detectable at this point).
        wC = Lval(2, Jg, w1, w2, Lv)
        if abs(2*sth*v3) > 1e-3*scale:
            if abs(wC - (cth*v2 + sth*v3)) < 1e-9*scale:
                fails.append('CTRL-2b did not fire (flipped alpha sign matched)')
            else:
                controls += 1
        bb = Lval(0, L1(2, J, p1, p2, Lv), p1, p2, Lv) \
            - Lval(2, L1(0, J, p1, p2, Lv), p1, p2, Lv)
        if abs(Lv*v2) > 1e-3*scale:
            if abs(bb + 1j*Lv*v2) < 1e-9*scale:
                fails.append('CTRL-1b did not fire (flipped bracket matched)')
            elif abs(bb - 1j*Lv*v2) > 1e-9*scale:
                fails.append('CTRL-1b sanity: correct bracket mismatched too')
            else:
                controls += 1
print('numpy grid done (%d parameter-point pairs) %.1fs'
      % (ngrid, time.time()-T0))

# ---- (3) periodicity and spectrum of X_1 -----------------------------------
# U_{2pi} = pullback by rotation of 2pi = identity:
r2pi = ts((U(gF)).subs({th: 2*sp.pi}) - gF)
if r2pi != 0 and not r2pi.equals(0):
    fails.append('U_2pi=Id: ' + str(r2pi))
else:
    controls += 1     # negative control on the substitution machinery:
bad = ts((U(gF)).subs({th: 0.7}) - gF)   # th=0.7 must NOT act as identity
if bad == 0:
    fails.append('U_2pi checker blind (th=0.7 looked like identity)')
# X_1 in polar variables on psi_n = e^{i n phi}: with
#   d/dzeta1 = cos(phi) d/dr - sin(phi)/r d/dphi,
#   d/dzeta2 = sin(phi) d/dr + cos(phi)/r d/dphi,
#   X_1 = i ell (zeta2 d1 - zeta1 d2) = -i ell d/dphi, X_1 psi_n = ell n psi_n.
phi = sp.symbols('phi', real=True)
r = sp.symbols('r', positive=True)
psi = sp.exp(sp.I*n*phi)
dsp = sp.diff(psi, phi)
p1e = -sp.sin(phi)/r*dsp
p2e = sp.cos(phi)/r*dsp
X1polar = sp.simplify((sp.I*ell*(x2*p1e - x1*p2e))
                      .subs({x1: r*sp.cos(phi), x2: r*sp.sin(phi)}))
expect_zero('SPEC X1: X_1 psi_n = ell n psi_n', X1polar - ell*n*psi)
# then exp(2*pi*i*X1/ell) psi = exp(2*pi*i*n) psi = psi for integer n:
expect_zero('PERIODICITY exp(2 pi i n)=1', sp.exp(2*sp.pi*sp.I*n) - 1)
# CTRL-3: a non-integer mode would break periodicity; checker must see it:
bad = sp.simplify(sp.exp(2*sp.pi*sp.I*sp.Rational(1, 2)) - 1)
if bad == 0:
    fails.append('CTRL-3 did not fire (periodicity checker blind)')
else:
    controls += 1
print('periodicity done %.1fs' % (time.time()-T0))

if fails:
    print('FAILURES:')
    for f in fails:
        print(' ', f)
    raise SystemExit(1)
print('CHECK-CUT-COVARIANCE PASS (6 brackets symbolic on generic F, '
      '4 covariance laws symbolic on quadratic pF + numeric, '
      '%d-grid-point parameter coverage, periodicity + polar X1 spectrum; '
      '%d controls fired)' % (ngrid, controls))
