# -*- coding: utf-8 -*-
"""Item 174 r2: checks for the F9 half-sentences.
J1  complex conjugation K obeys K X_k K = (-X_0, -X_1, X_2, X_3) on the realization of appH
    (X_k = i ell E_k, E_0 = zeta.grad + 1, E_1 = zeta_2 d_1 - zeta_1 d_2, E_2 = i zeta_1, E_3 = i zeta_2);
    control: K X_2 K = -X_2 must FAIL.
J2  phase family: for |c| = 1 the fixed space of c K Delta^{1/2} is c^{1/2} L (checked on the fixed-point
    relation of a sample vector, with Delta^{1/2} the continuation used in the payload); control: c^{1/2} replaced by c.
J3  H_- = range of P_{pi/2}: H_psi = {sin(arg(xi) - psi) > 0} with xi = (X_2, X_3) = -ell (zeta_1, zeta_2);
    at psi = pi/2 this is X_2 < 0, i.e. zeta_1 > 0 (sampled); control: psi = -pi/2 gives zeta_1 < 0.
Run: python proposals/174-a-rank4-duflo-moore-modular-object/dm174_r2_J.py"""
import sympy as sp
import math, cmath, random

z1, z2, ell = sp.symbols('zeta1 zeta2 ell', real=True, positive=False)
ell = sp.Symbol('ell', positive=True)
f = sp.Function('f')(z1, z2)
I = sp.I


def E(k, g):
    if k == 0: return z1 * sp.diff(g, z1) + z2 * sp.diff(g, z2) + g
    if k == 1: return z2 * sp.diff(g, z1) - z1 * sp.diff(g, z2)
    if k == 2: return I * z1 * g
    if k == 3: return I * z2 * g


def X(k, g): return I * ell * E(k, g)


def K(g): return sp.conjugate(g)


u, v = sp.symbols('u v', real=True)
g = u + I * v            # generic complex function written as real + i imaginary parts
gu = sp.Function('gu')(z1, z2); gv = sp.Function('gv')(z1, z2)
G = gu + I * gv
sign = [-1, -1, 1, 1]
ok = True
for k in range(4):
    lhs = sp.expand(K(X(k, K(G))))
    rhs = sp.expand(sign[k] * X(k, G))
    res = sp.simplify(lhs - rhs)
    print('J1 k=%d: K X_k K = %+d X_k : %s' % (k, sign[k], 'PASS' if res == 0 else 'FAIL ' + str(res)))
    ok &= (res == 0)
ctrl = sp.simplify(sp.expand(K(X(2, K(G)))) + sp.expand(X(2, G)))
print('CTRL-J1 (K X_2 K = -X_2 claimed): %s' % ('FIRED' if ctrl != 0 else 'DEAD'))
ok &= (ctrl != 0)

# J2: phase family.  Sample psi = i F_f with F_f(w) = int_0^inf f(s) e^{isw} ds, f(s) = s^2 e^{-s} (real, s > 0):
# F_f(w) = 2/(1 - i w)^3.  Delta^{1/2} psi(zeta_1) = e^{i pi} psi(-zeta_1) (continuation through the upper half-plane).
def F(w): return 2 / (1 - 1j * w) ** 3
def psi(w): return 1j * F(w)
def D12(phi): return lambda w: -phi(-w)
def KD(phi): return lambda w: (D12(phi)(w)).conjugate()
pts = [0.3, 1.1, 2.7]
fix = max(abs(KD(psi)(w) - psi(w)) for w in pts)
print('J2a K Delta^{1/2} psi = psi : max err %.1e %s' % (fix, 'PASS' if fix < 1e-14 else 'FAIL'))
ok &= fix < 1e-14
random.seed(3)
for _ in range(3):
    th = random.uniform(0, 2 * math.pi)
    c = cmath.exp(1j * th); r = cmath.exp(0.5j * th)
    phi = lambda w, r=r: r * psi(w)
    err = max(abs(c * KD(phi)(w) - phi(w)) for w in pts)
    phi_bad = lambda w, c=c: c * psi(w)
    err_bad = max(abs(c * KD(phi_bad)(w) - phi_bad(w)) for w in pts)
    print('J2b c=e^{i%.3f}: c K Delta^{1/2}(c^{1/2} psi) = c^{1/2} psi err %.1e %s; CTRL (c psi) err %.2f %s'
          % (th, err, 'PASS' if err < 1e-14 else 'FAIL', err_bad, 'FIRED' if err_bad > 1e-3 else 'DEAD'))
    ok &= err < 1e-14 and err_bad > 1e-3

# J3: P_{pi/2}
def inH(xi2, xi3, ps):
    return math.sin(math.atan2(xi3, xi2) - ps) > 0
L = 0.8
bad = 0; badc = 0
for _ in range(2000):
    a, b = random.uniform(-3, 3), random.uniform(-3, 3)
    xi2, xi3 = -L * a, -L * b
    if abs(a) < 1e-9: continue
    bad += inH(xi2, xi3, math.pi / 2) != (a > 0)
    badc += inH(xi2, xi3, -math.pi / 2) != (a > 0)
print('J3 range P_{pi/2} = {zeta_1 > 0}: mismatches %d %s; CTRL psi=-pi/2 mismatches %d %s'
      % (bad, 'PASS' if bad == 0 else 'FAIL', badc, 'FIRED' if badc > 0 else 'DEAD'))
ok &= bad == 0 and badc > 0
print('ALL R2 J CHECKS PASS' if ok else 'SOME R2 J CHECK FAILED')
