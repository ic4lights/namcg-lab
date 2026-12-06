# -*- coding: utf-8 -*-
"""Item 172 operator-level check on L^2(R^2) (two degrees of freedom): for polynomial symbols P of degree
<= 4 and a Schwartz symbol h, the operator W(P)W(h) has the Weyl symbol sum_{n<=deg P} B_n(P,h) (finite
Moyal series). Checked on integral kernels: K_f(z,z') = (2pi)^-2 int f((z+z')/2,p) e^{i p.(z-z')} d^2p,
with W(zeta_j) = multiplication by z_j and W(p_j) = -i d/dz_j acting on the first kernel argument.
Run from the repo root:  python proposals/172-a-rank4-localized-coordinate-symbols/op172.py"""
import sympy as sp
import random
from math import factorial

z1, z2, w1, w2 = sp.symbols('z1 z2 w1 w2', real=True)       # kernel arguments z, z'=w
q1, q2 = sp.symbols('q1 q2', real=True)                       # momentum integration
Z1, Z2, P1, P2 = sp.symbols('Z1 Z2 P1 P2', real=True)         # phase-space symbol variables
a1, a2, b1, b2 = sp.symbols('a1 a2 b1 b2', real=True)
ell = sp.Rational(3, 7)
zs = (sp.Rational(5, 3), sp.Rational(-2, 5)); ps = (sp.Rational(1, 4), sp.Rational(2, 3))   # base point, p_* != 0

def PBs(f, g):
    return sum(sp.diff(f, Zv) * sp.diff(g, Pv) - sp.diff(f, Pv) * sp.diff(g, Zv) for Zv, Pv in ((Z1, P1), (Z2, P2)))

def Bn(f, g, n):
    F = f.subs({Z1: a1, Z2: a2, P1: b1, P2: b2}, simultaneous=True)
    e = F * g
    for _ in range(n):
        e = sp.diff(e, a1, P1) - sp.diff(e, b1, Z1) + sp.diff(e, a2, P2) - sp.diff(e, b2, Z2)
    return sp.expand((sp.I / 2) ** n / factorial(n) * e.subs({a1: Z1, a2: Z2, b1: P1, b2: P2}, simultaneous=True))

def star(f, g, N):
    return sp.expand(sum(Bn(f, g, n) for n in range(N + 1)))

# Schwartz test symbol: Gaussian times a polynomial with zeta-p mixing (no symmetry)
c1, c2, k1, k2 = sp.Rational(1, 2), sp.Rational(-1, 3), sp.Rational(1, 5), sp.Rational(-3, 4)
h = sp.exp(-((Z1 - c1) ** 2 + (Z2 - c2) ** 2) - ((P1 - k1) ** 2 + 2 * (P2 - k2) ** 2) / 2) * (1 + Z1 * P2 - Z2 ** 2 * P1 + P1 ** 2)

import numpy as np
GH_X, GH_W = np.polynomial.hermite.hermgauss(64)
def kernel(f):
    """integrand of K_f(z,w): f((z+w)/2,q) e^{i q.(z-w)}; the q-integral is done numerically in evalK."""
    g = f.subs({Z1: (z1 + w1) / 2, Z2: (z2 + w2) / 2, P1: q1, P2: q2}, simultaneous=True)
    return g * sp.exp(sp.I * (q1 * (z1 - w1) + q2 * (z2 - w2)))

def evalK(I, pt):
    """(2pi)^-2 int I dq by tensor Gauss-Hermite in q - k (the symbols carry the Gaussian factor exp(-(q1-k1)^2/2 - (q2-k2)^2)."""
    e = sp.lambdify((q1, q2), I.subs(pt), 'numpy')
    # nodes: q1 = k1 + sqrt(2) x, q2 = k2 + x ; weights divided by exp(-x^2) (Gaussian is inside the integrand)
    X1, X2 = np.meshgrid(GH_X, GH_X, indexing='ij'); W1, W2 = np.meshgrid(GH_W, GH_W, indexing='ij')
    Q1 = float(k1) + np.sqrt(2) * X1; Q2 = float(k2) + X2
    vals = np.asarray(e(Q1, Q2), dtype=complex) * np.exp(X1 ** 2 + X2 ** 2)
    return np.sum(W1 * W2 * vals) * np.sqrt(2) / (2 * np.pi) ** 2

# Weyl operators of the chart symbols (act on first kernel argument)
def X0(K):   # W(-l zeta.p) = i l (z.grad + 1)
    return sp.I * ell * (z1 * sp.diff(K, z1) + z2 * sp.diff(K, z2) + K)
def X1(K):   # W(l(zeta1 p2 - zeta2 p1)) = -i l (z1 d2 - z2 d1)
    return -sp.I * ell * (z1 * sp.diff(K, z2) - z2 * sp.diff(K, z1))
def X2(K):
    return -ell * z1 * K
x0 = -ell * (Z1 * P1 + Z2 * P2); x1 = ell * (Z1 * P2 - Z2 * P1); x2 = -ell * Z1
# frozen affine a_0 at the base point and its operator
a0 = sp.expand(x0.subs({Z1: zs[0], Z2: zs[1], P1: ps[0], P2: ps[1]}) + sum(
    sp.diff(x0, V).subs({Z1: zs[0], Z2: zs[1], P1: ps[0], P2: ps[1]}) * (V - c) for V, c in ((Z1, zs[0]), (Z2, zs[1]), (P1, ps[0]), (P2, ps[1]))))
def Y0(K):
    cz = [sp.diff(a0, V) for V in (Z1, Z2)]; cp = [sp.diff(a0, V) for V in (P1, P2)]
    const = a0.subs({Z1: 0, Z2: 0, P1: 0, P2: 0})
    return const * K + cz[0] * z1 * K + cz[1] * z2 * K + cp[0] * (-sp.I) * sp.diff(K, z1) + cp[1] * (-sp.I) * sp.diff(K, z2)

Kh = kernel(h)
random.seed(172)
pts = [{z1: sp.Rational(random.randint(-9, 9), 7), z2: sp.Rational(random.randint(-9, 9), 7),
        w1: sp.Rational(random.randint(-9, 9), 7), w2: sp.Rational(random.randint(-9, 9), 7)} for _ in range(4)]

def compare(name, opK, sym, tol=1e-9):
    Ks = kernel(sym)
    worst = 0.0; scale = 0.0
    for pt in pts:
        A = evalK(opK, pt); B = evalK(Ks, pt)
        worst = max(worst, abs(A - B)); scale = max(scale, abs(A))
    ok = worst <= tol * max(1.0, scale)
    print('%-66s max|diff|=%.2e (scale %.2e): %s' % (name, worst, scale, ok), flush=True)
    assert ok
    return Ks

compare('W(x_0)W(h) vs W(x_0*h), x_0*h = sum_{n<=2} B_n', X0(Kh), star(x0, h, 2))
compare('W(x_1)W(h) vs W(x_1*h)', X1(Kh), star(x1, h, 2))
compare('W(x_2)W(h) vs W(x_2*h)', X2(Kh), star(x2, h, 1))
r00 = sp.expand(star(x0, x0, 4) - star(a0, a0, 2))
compare('(X_0X_0-Y_0Y_0)W(h) vs W(r_00*h), r_00*h = sum_{n<=4} B_n (p_*!=0)',
        sp.expand(X0(X0(Kh)) - Y0(Y0(Kh))), star(r00, h, 4))
compare('X_0 X_2 W(h) vs W(x_0*(x_2*h)) (degree-3 composite)', X0(X2(Kh)), star(x0, star(x2, h, 1), 2))
# teeth: dropping B_2 from x_0*h must fail (B_2(x_0,h) != 0 for this h)
try:
    compare('TEETH: W(x_0)W(h) vs W(x_0 h + B_1) (B_2 dropped) must FAIL', X0(Kh), star(x0, h, 1))
    raise SystemExit('teeth did not bite')
except AssertionError:
    print('TEETH bit: dropping beta_0 = B_2(x_0,.) changes the operator')
print('ALL OPERATOR CHECKS PASSED')
