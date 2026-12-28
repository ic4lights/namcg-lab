#!/usr/bin/env python3
"""Package 304 r2, finding M1: which index map of the pair (1,2) preserves which contracting form.
Run from the repository root:
    python proposals/304-a-subproblem2-diamond-identification/verify_304_r2_m1.py [--offdef]
  M1a  boost of the pair (1,2) lies in O(eta), eta = diag(-1,1,1,1); rotation does not (tooth)
  M1b  rotation lies in O(form) for a form that is a multiple of the identity on the pair and block diagonal;
       teeth: a definite but anisotropic form on the pair, and a definite form mixing the pair with index 3
  M1c  truncated Fock: B = ((X1-a)^2-(X2)^2)/(2 theta) gives Ad e^{isB} = boost of (X1-a, X2) on the low block;
       the inverse index boost plus a translation restores the background; tooth: inverse index rotation does not
  M1d  quartic term sum_{IJ} f_IK f_JL tr [X^I,X^J][X^K,X^L] invariant under conjugation + index map + translation
       exactly when the index map is in O(f): boost/eta and rotation/identity pass; rotation/eta and
       rotation/anisotropic-definite fail (teeth)
"""
import sys
import numpy as np
from scipy.linalg import expm

OFF = '--offdef' in sys.argv
s, th, aa, dimF = (0.55, 1.7, -0.8, 160) if OFF else (0.3, 1.0, 0.6, 140)
FAIL = []
def check(n, ok, d=''):
    print(('PASS ' if ok else 'FAIL ') + n + (('  ' + d) if d else '')); (FAIL.append(n) if not ok else None)

def idx_map(kind, t, n=4):
    L = np.eye(n)
    if kind == 'rot':
        L[:2, :2] = [[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]]
    else:
        L[:2, :2] = [[np.cosh(t), np.sinh(t)], [np.sinh(t), np.cosh(t)]]
    return L
def in_O(L, F): return np.allclose(L.T @ F @ L, F, atol=1e-12)

eta = np.diag([-1., 1, 1, 1]); E = np.eye(4); aniso = np.diag([1., 2.3, 1, 1])
mix = np.eye(4); mix[0, 2] = mix[2, 0] = 0.4   # positive definite, mixes index 1 with index 3
check('M1a boost of (1,2) in O(eta) [s=%.2f]' % s, in_O(idx_map('boost', s), eta))
check('M1a-tooth rotation of (1,2) not in O(eta)', not in_O(idx_map('rot', s), eta))
check('M1b rotation of (1,2) in O(identity)', in_O(idx_map('rot', s), E))
check('M1b rotation in O(2.7*1_pair (+) diag(1,1))', in_O(idx_map('rot', s), np.diag([2.7, 2.7, 1, 1])))
check('M1b-tooth rotation not in O(diag(1,2.3,1,1)) (definite, not a multiple of 1 on the pair)',
      not in_O(idx_map('rot', s), aniso), 'eigs>0: %s' % bool(np.all(np.linalg.eigvalsh(aniso) > 0)))
check('M1b-tooth rotation not in O(definite form mixing the pair with index 3)',
      not in_O(idx_map('rot', s), mix), 'eigs>0: %s' % bool(np.all(np.linalg.eigvalsh(mix) > 0)))

# truncated Fock: X1 = sqrt(theta/2)(a+a^dag), X2 = -i sqrt(theta/2)(a-a^dag), [X1,X2] = i theta
n = np.arange(1, dimF); A = np.diag(np.sqrt(n), 1); I = np.eye(dimF)
X1 = np.sqrt(th / 2) * (A + A.T); X2 = -1j * np.sqrt(th / 2) * (A - A.T)
sb = slice(0, 12)
check('M1c [X1,X2] = i theta on the low block', np.allclose((X1 @ X2 - X2 @ X1)[sb, sb], 1j * th * I[sb, sb]))
B = ((X1 - aa * I) @ (X1 - aa * I) - X2 @ X2) / (2 * th)
U = expm(1j * s * B)
Y1 = U @ X1 @ U.conj().T; Y2 = U @ X2 @ U.conj().T
c, sh = np.cosh(s), np.sinh(s)
ok = np.allclose(Y1[sb, sb], (aa * I + c * (X1 - aa * I) - sh * X2)[sb, sb], atol=1e-7) and \
     np.allclose(Y2[sb, sb], (c * X2 - sh * (X1 - aa * I))[sb, sb], atol=1e-7)
check('M1c Ad e^{isB}: X1-a -> cosh(s)(X1-a) - sinh(s) X2, X2 -> cosh(s) X2 - sinh(s)(X1-a) (low block)', ok)
Z1 = c * (Y1 - aa * I) + sh * Y2 + aa * I; Z2 = sh * (Y1 - aa * I) + c * Y2
check('M1c inverse index boost plus translation restores the background (low block)',
      np.allclose(Z1[sb, sb], X1[sb, sb], atol=1e-7) and np.allclose(Z2[sb, sb], X2[sb, sb], atol=1e-7))
W1 = np.cos(s) * (Y1 - aa * I) + np.sin(s) * Y2 + aa * I
check('M1c-tooth inverse index rotation does not restore the background', not np.allclose(W1[sb, sb], X1[sb, sb], atol=1e-3))

# quartic term with a general symmetric form f (index contraction f_IK f_JL)
rng = np.random.default_rng(7 if not OFF else 11); dm = 6
def rh():
    M = rng.normal(size=(dm, dm)) + 1j * rng.normal(size=(dm, dm)); return (M + M.conj().T) / 2
Xs = [rh() for _ in range(4)]
Hh = rh(); w, V = np.linalg.eigh(Hh); Uu = (V * np.exp(1j * w)) @ V.conj().T
def S4(Xs, f):
    C = [[Xs[i] @ Xs[j] - Xs[j] @ Xs[i] for j in range(4)] for i in range(4)]
    return sum(f[i, k] * f[j, l] * np.trace(C[i][j] @ C[k][l]) for i in range(4) for j in range(4)
               for k in range(4) for l in range(4))
def transform(Xs, L):
    Ys = [Uu @ X @ Uu.conj().T for X in Xs]
    Zs = [sum(L[i, j] * Ys[j] for j in range(4)) for i in range(4)]
    Zs[0] = Zs[0] + 0.3 * np.eye(dm); Zs[1] = Zs[1] - 0.2 * np.eye(dm); return Zs
for nm, L, f, expect in (('boost / eta', idx_map('boost', s), eta, True),
                         ('rotation / identity', idx_map('rot', s), E, True),
                         ('rotation / eta (tooth)', idx_map('rot', s), eta, False),
                         ('rotation / diag(1,2.3,1,1) (tooth)', idx_map('rot', s), aniso, False),
                         ('rotation / mixing definite form (tooth)', idx_map('rot', s), mix, False)):
    inv = np.isclose(S4(Xs, f), S4(transform(Xs, L), f), rtol=1e-10)
    check('M1d quartic term %s: invariant=%s (expected %s)' % (nm, inv, expect), inv == expect)
print('\nSUMMARY: %d failures' % len(FAIL) + ('' if not FAIL else ' ' + repr(FAIL)))
print('OFFDEF' if OFF else 'DEFAULT', 'set')
sys.exit(1 if FAIL else 0)
