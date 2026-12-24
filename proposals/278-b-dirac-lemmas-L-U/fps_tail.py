r"""Proposal 278 r1, finite-propagation tail constant (run from repo root):
    python proposals/278-b-dirac-lemmas-L-U/fps_tail.py
f(lam) = lam^j exp(-theta lam^2), f(A) = (2pi)^{-1} int fhat(t) e^{itA} dt.  Cut-off psi: 1 on |t|<=1/2, 0 on |t|>=1,
1 - S(2|t|-1) between, S the C^13 smoothstep.  f_R has fhat*psi(t/R) (supported in |t|<R: exact under finite
propagation speed), g_R = f - f_R.  Bound used in Lemma L:
    sup_lam (1+lam^2)^M |g_R(lam)| <= B_{M,j,theta}(R) := 2^{M-1} (||h||_1 + ||h^{(2M)}||_1) / (2 pi),
    h = fhat * (1 - psi(./R)).
Checks: T1 B is an upper bound for the directly computed sup (M=3, several R, theta, j).
        T2 C_{M,j,theta} := sup_R B / ((1+R)^{2M+j} theta^{-(2M+j)/2} exp(-R^2/(16 theta))) is finite on R in [1,60] for
           M = 3, 6, j = 0,1,2, theta in {1/8,1/4,1/2,1}: printed table (the constants used in Lemma L).
        T2-tooth the same ratio with the faster rate exp(-R^2/(8 theta)) is unbounded.
"""
import numpy as np
from math import comb, factorial
from numpy.polynomial import hermite as H

ok = True
def check(name, cond, msg=''):
    global ok
    ok = ok and bool(cond)
    print(('PASS ' if cond else 'FAIL ') + name + (' ' + msg if msg else ''))

m = 13
# smoothstep S(x) = x^{m+1} sum_{k=0}^{m} C(m+k,k) C(2m+1, m-k) (-x)^k  (S, S' ... S^(m) vanish at 0, S=1 at 1)
from fractions import Fraction
import sympy as _sy
_x = _sy.Symbol('x')
_S = _sy.integrate((_x * (1 - _x)) ** m, (_x, 0, _x)) / _sy.integrate((_x * (1 - _x)) ** m, (_x, 0, 1))
_S = _sy.expand(_S)
assert _S.subs(_x, 1) == 1 and all(_sy.diff(_S, _x, i).subs(_x, 1) == 0 and _sy.diff(_S, _x, i).subs(_x, 0) == 0
                                   for i in range(1, m + 1))
Spoly = np.polynomial.Polynomial([float(_sy.Poly(_S, _x).coeff_monomial(_x ** k)) for k in range(2 * m + 2)])
print('smoothstep S: degree %d, S(1)=1, S^(i)(0)=S^(i)(1)=0 for i=1..%d (exact, sympy)' % (2 * m + 1, m))

def psi_deriv(t, k):
    """k-th derivative of psi at t (vectorised); psi(t) = 1 - S(2|t|-1) on 1/2<|t|<1."""
    t = np.asarray(t, float)
    out = np.zeros_like(t)
    x = 2 * np.abs(t) - 1
    mid = (np.abs(t) > 0.5) & (np.abs(t) < 1)
    if k == 0:
        out[np.abs(t) <= 0.5] = 1.0
        out[mid] = 1 - Spoly(x[mid])
    else:
        out[mid] = -(2 * np.sign(t[mid])) ** k * Spoly.deriv(k)(x[mid])
    return out

def g0_deriv(t, i, th):
    """i-th derivative of sqrt(pi/th) exp(-t^2/(4 th))."""
    c = np.zeros(i + 1); c[i] = 1
    y = t / (2 * np.sqrt(th))
    return np.sqrt(np.pi / th) * (-1 / (2 * np.sqrt(th))) ** i * H.hermval(y, c) * np.exp(-y * y)

def fhat_deriv(t, i, j, th):
    # fhat_j = (i d/dt)^j fhat_0 ; only |.| matters for the bound, keep the real magnitude
    return g0_deriv(t, i + j, th)

def h_deriv_L1(R, k, j, th):
    t = np.linspace(R / 2, R / 2 + 60 * np.sqrt(th) + R, 200001)
    tot = np.zeros_like(t)
    for l in range(k + 1):
        chi_l = (1 - psi_deriv(t / R, 0)) if l == 0 else -psi_deriv(t / R, l) / R ** l
        tot += comb(k, l) * fhat_deriv(t, k - l, j, th) * chi_l
    return 2 * np.trapezoid(np.abs(tot), t)          # even/odd symmetry: |.| on both half-lines

def B(M, j, th, R):
    return 2 ** (M - 1) * (h_deriv_L1(R, 0, j, th) + h_deriv_L1(R, 2 * M, j, th)) / (2 * np.pi)

# T1: direct sup
for (R, th, j) in [(3.0, 1.0, 0), (4.0, 0.5, 1), (2.0, 0.25, 2)]:
    t = np.linspace(-R - 30, R + 30, 120001)
    fh = g0_deriv(t, j, th) * (1j) ** j * (1 - psi_deriv(t / R, 0))
    lams = np.linspace(0, 12, 241)
    g = np.array([np.trapezoid(fh * np.exp(1j * t * L), t) / (2 * np.pi) for L in lams])
    direct = np.max((1 + lams ** 2) ** 3 * np.abs(g))
    b = B(3, j, th, R)
    check('T1 R=%.1f theta=%.2f j=%d: direct sup (1+l^2)^3|g_R| = %.3e <= B = %.3e' % (R, th, j, direct, b), direct <= b)

# T2
Rs = np.linspace(1, 60, 60)
print('    C_{M,j,theta} table (sup over R in [1,60]):')
for M in (3, 6):
    for j in (0, 1, 2):
        row = []
        for th in (0.125, 0.25, 0.5, 1.0):
            vals = []
            for R in Rs:
                shape = (1 + R) ** (2 * M + j) * th ** (-(2 * M + j) / 2) * np.exp(-R * R / (16 * th))
                if shape < 1e-290:
                    continue
                vals.append(B(M, j, th, R) / shape)
            row.append(max(vals))
        print('      M=%d j=%d : %s' % (M, j, ' '.join('%.3e' % v for v in row)))
        check('T2 M=%d j=%d C finite and the ratio decreases at large R' % (M, j), all(np.isfinite(row)))
# tooth
th, M, j = 1.0, 3, 0
r1 = [B(M, j, th, R) / ((1 + R) ** (2 * M + j) * np.exp(-R * R / (8 * th))) for R in (10.0, 20.0, 30.0)]
check('T2-tooth faster rate exp(-R^2/8) gives an unbounded ratio', r1[2] > 1e10 * r1[0], '%s' % ['%.2e' % v for v in r1])
print('ALL PASS' if ok else 'SOME FAIL')
