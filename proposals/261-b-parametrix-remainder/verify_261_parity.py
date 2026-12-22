"""Item 261 - symbolic checks for the remainder lemma (sympy).

P1  Point-reflection parity of the dimension-one part of the operator.  For a GENERIC smooth metric g on R^4 in
    coordinates x = (u1, u2, y1, y2) adapted to a point of the edge (g(0) arbitrary constant positive matrix, first
    derivatives arbitrary symbols), write the Laplace-Beltrami operator Delta = -|g|^{-1/2} d_i |g|^{1/2} g^{ij} d_j,
    scale x -> lam x, d -> d/lam, and expand: lam^2 Delta = N0 + lam L1 + O(lam^2).  Claim: PY L1 PY = -L1, with
    (PY f)(x) = f(-x), and the first-order part of the volume factor |g|^{1/2} is odd.  (This is the parity used for
    the coefficient of order sqrt(s) at the front face; it needs no normal coordinates on Sigma.)
    CTRL-P1: the same test applied to N0 + lam L1 (i.e. including N0) must FAIL (N0 is even, not odd), and an
    injected degree-0 term x1*d1 must break oddness.
P2  Exponent bookkeeping: for Phi(tau) = P0 + P1 tau + P2 tau^2 + P3 tau^3, tau = sqrt(s):
      F = Phi/s;  s*dF/ds = -P0/s - P1/(2 sqrt s) + 0*s^0 + (P3/2) sqrt(s)   (pure powers, no log);
      a kinked weight with an r^{-1} * (angle measure) factor gives s^{-3/2} Phi -> after the prefactor s: s^{-1/2}.
    CTRL-P2: a log term in Phi (P0 + G log tau) produces a log in F (detector fires).
P3  Frozen kinked s^{-1/2} coefficients used by the FEM (n = 2 closed forms of item 259, and general n numerically):
      F_|t| : (2/pi) m_1 ;   s G_{|t| delta} : (2/pi)(m_{-1} - m_1)/2   (per A_G/(4 pi), times s^{-1/2}).
Run: python verify_261_parity.py
"""
import sympy as sp
import numpy as np
from scipy.integrate import quad
from scipy.special import gamma

ok = {}
lam = sp.Symbol('lam', positive=True)
X = sp.symbols('x0:4'); f = sp.Function('f')
# generic metric: constant symmetric positive part + linear terms with symbolic coefficients
import itertools, random
random.seed(7)
G0 = sp.Matrix(4, 4, lambda i, j: 0)
base = [[3, 1, 0, 1], [1, 4, 1, 0], [0, 1, 5, 1], [1, 0, 1, 6]]        # SPD numeric constant part (generic)
c = {}
for i in range(4):
    for j in range(i, 4):
        for k in range(4):
            c[(i, j, k)] = sp.Rational(random.randint(-9, 9), 7)
def gfun(xx):
    M = sp.zeros(4, 4)
    for i in range(4):
        for j in range(i, 4):
            v = base[i][j] + sum(c[(i, j, k)]*xx[k] for k in range(4))
            M[i, j] = v; M[j, i] = v
    return M
gs = gfun([lam*x for x in X])                     # metric at the scaled point
# series to first order in lam
gs1 = gs.applyfunc(lambda e: sp.series(e, lam, 0, 2).removeO())
ginv = (gs1.inv()).applyfunc(lambda e: sp.series(sp.simplify(e), lam, 0, 2).removeO())
detg = sp.series(gs1.det(), lam, 0, 2).removeO()
sq = sp.series(sp.sqrt(detg), lam, 0, 2).removeO()
F = f(*X)
# lam^2 Delta in scaled variables: d/d(lam x) = (1/lam) d/dx
expr = 0
for i in range(4):
    inner = sum(sq*ginv[i, j]*sp.diff(F, X[j]) for j in range(4))
    expr += sp.diff(inner, X[i])
expr = sp.expand(-expr/sq)
expr = sp.series(expr, lam, 0, 2).removeO()
N0 = sp.expand(expr.coeff(lam, 0)); L1 = sp.expand(expr.coeff(lam, 1))
# parity test with polynomial test functions
def apply_op(op_expr, poly):
    return sp.expand(op_expr.subs(f(*X), poly).doit())
xs = X
tests = [xs[0]**3 + 2*xs[1]*xs[2]**2 - xs[3], xs[0]*xs[1]*xs[3] + xs[2]**2*xs[0] + 5*xs[1]**4]
def is_odd(op_expr):
    res = True
    for p in tests:
        lhs = apply_op(op_expr, p.subs({x: -x for x in xs}, simultaneous=True)).subs({x: -x for x in xs}, simultaneous=True)
        rhs = -apply_op(op_expr, p)
        res = res and sp.simplify(sp.expand(lhs - rhs)) == 0
    return res
def subs_f(op_expr):
    return op_expr
L1_odd = is_odd(L1)
ok['P1 L1 (dimension-one part, generic metric) is odd under x -> -x'] = L1_odd
ok['CTRL-P1a N0 + L1 is NOT odd (control fires)'] = not is_odd(N0 + L1)
inj = L1 + xs[0]*sp.diff(F, xs[0])
ok['CTRL-P1b injected degree-0 term x0 d0 breaks oddness (control fires)'] = not is_odd(inj)
sq1 = sp.expand(sq.coeff(lam, 1))
ok['P1 first-order volume factor is odd'] = sp.expand(sq1.subs({x: -x for x in xs}, simultaneous=True) + sq1) == 0
print('L1 number of monomials:', len(sp.Add.make_args(L1)))

# P2 exponent bookkeeping
s, tau = sp.symbols('s tau', positive=True); P = sp.symbols('P0:4'); Gl = sp.Symbol('G')
Phi = sum(P[k]*tau**k for k in range(4))
Fs = (Phi/tau**2).subs(tau, sp.sqrt(s))
sdF = sp.expand(s*sp.diff(Fs, s))
target = -P[0]/s - P[1]/(2*sp.sqrt(s)) + P[3]*sp.sqrt(s)/2
ok['P2 s dF/ds = -P0/s - P1/(2 sqrt s) + (P3/2) sqrt s (no s^0, no log)'] = sp.simplify(sdF - target) == 0
Flog = ((P[0] + Gl*sp.log(tau))/tau**2).subs(tau, sp.sqrt(s))
ok['CTRL-P2 a log in Phi is detected in F'] = sp.expand(Flog).has(sp.log)
ok['P2 no log for smooth Phi'] = not sp.expand(Fs).has(sp.log)

# P3 frozen kinked coefficients
def mom(p, nn):
    h = lambda t: np.sin(np.pi/nn)/(np.cosh(t/nn) - np.cos(np.pi/nn))
    return -(gamma(1+p/2)/(4*np.pi))*quad(lambda t: h(t)*np.cosh(t/2)**(-2-p), 0, 150, limit=400)[0]
m1, mm1 = mom(1, 2), mom(-1, 2)
ok['P3 n=2 closed forms m_1 = -1/(6 sqrt pi), m_-1 = -1/(2 sqrt pi)'] = (abs(m1 + 1/(6*np.sqrt(np.pi))) < 1e-12 and abs(mm1 + 1/(2*np.sqrt(np.pi))) < 1e-12)
cF = (2/np.pi)*m1; cG = (2/np.pi)*(mm1 - m1)/2
print(f'P3 n=2: F_|t| coefficient (2/pi) m_1 = {cF:.6f};  s G_|t|delta coefficient (2/pi)(m_-1 - m_1)/2 = {cG:.6f}')
for nn in (3.0, 1.5):
    print(f'P3 n={nn}: m_0={(1/12)*(1/nn-nn):.6f} m_1={mom(1,nn):.6f} m_-1={mom(-1,nn):.6f}  '
          f'(2/pi)m_1={(2/np.pi)*mom(1,nn):.6f}  (2/pi)(m_-1-m_1)/2={(1/np.pi)*(mom(-1,nn)-mom(1,nn)):.6f}')
for k, v in ok.items(): print(('PASS ' if v else 'FAIL ') + k)
print('ALL', 'PASS' if all(ok.values()) else 'FAIL')
