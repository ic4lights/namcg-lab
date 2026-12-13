# -*- coding: utf-8 -*-
"""Exact (sympy) verification pack for proposal 202 round 2.

Every check is a function applied to an algebra given by structure constants, and
the teeth re-run the SAME function on wrong data (pipeline teeth; review-r1 F-6).
Section 6 supports the r2 scoping (F-2): which inner automorphisms Ad(exp(sE0+tE1))
and Ad(exp(bE2)) preserve the label form diag(w), for the time index on E2.
"""
import hashlib, itertools, os, sys
import sympy as sp

N_PASS = 0
def check(name, cond):
    global N_PASS
    assert cond, 'FAIL ' + name
    N_PASS += 1
    print('PASS ' + name)

def lie_from(brackets, n):
    c = [[[sp.Integer(0)] * n for _ in range(n)] for _ in range(n)]
    for (i, j), vec in brackets.items():
        for k, v in vec.items():
            c[i][j][k] = sp.Integer(v); c[j][i][k] = -sp.Integer(v)
    return c

def ad(c, i):
    n = len(c)
    return sp.Matrix(n, n, lambda k, j: c[i][j][k])

def br(c, x, y):
    n = len(c)
    return sp.Matrix([sum(x[i] * y[j] * c[i][j][k] for i in range(n) for j in range(n))
                      for k in range(n)])

def jacobi_ok(c):
    n = len(c)
    return all((ad(c, i) * ad(c, j) - ad(c, j) * ad(c, i)
                - sum((c[i][j][k] * ad(c, k) for k in range(n)), sp.zeros(n))) == sp.zeros(n)
               for i in range(n) for j in range(n))

def derived_basis(c):
    n = len(c)
    cols = [sp.Matrix([c[i][j][k] for k in range(n)]) for i in range(n) for j in range(n)]
    return sp.Matrix.hstack(*cols).columnspace()

def is_ideal(c, basis):
    n = len(c); B = sp.Matrix.hstack(*basis); r = B.rank()
    return all(sp.Matrix.hstack(B, ad(c, i) * v).rank() == r for i in range(n) for v in basis)

def centre_dim(c):
    """dim of {y : [e_i, y] = 0 for all i}."""
    n = len(c)
    return len(sp.Matrix([[c[i][j][k] for j in range(n)]
                          for i in range(n) for k in range(n)]).nullspace())

def der_dim(c):
    """dim of {D : D[x,y]=[Dx,y]+[x,Dy]} by exact nullspace of the n^3 x n^2 system."""
    n = len(c); D = sp.Matrix(n, n, sp.symbols('d0:%d' % (n * n)))
    eqs = []
    for i in range(n):
        for j in range(n):
            ei = sp.eye(n)[:, i]; ej = sp.eye(n)[:, j]
            eqs += list(D * br(c, ei, ej) - br(c, D * ei, ej) - br(c, ei, D * ej))
    A = sp.Matrix([[sp.diff(e, s) for s in D] for e in eqs])
    return len(A.nullspace())

def inner_dim(c):
    n = len(c)
    return sp.Matrix.hstack(*[ad(c, i).reshape(n * n, 1) for i in range(n)]).rank()

A412 = lie_from({(0, 2): {2: 1}, (0, 3): {3: 1}, (1, 2): {3: 1}, (1, 3): {2: -1}}, 4)
ABEL = lie_from({}, 4)
SU2 = lie_from({(0, 1): {2: 1}, (1, 2): {0: 1}, (2, 0): {1: 1}}, 3)
BROKEN = lie_from({(0, 2): {2: 2}, (0, 3): {3: 1}, (1, 2): {3: 1}, (1, 3): {2: -1}, (2, 3): {1: 1}}, 4)

print('== 1. Lie structure (manuscript definition of A_{4,12})')
check('A412 Jacobi', jacobi_ok(A412))
check('TEETH broken algebra fails the same Jacobi check', not jacobi_ok(BROKEN))
print('== 2. Derived algebra = span(E2,E3), proper ideal => not simple')
D = derived_basis(A412)
Dm = sp.Matrix.hstack(*D)
check('derived rank 2', len(D) == 2)
check('derived has zero E0,E1 components', Dm[0:2, :] == sp.zeros(2, 2))
check('derived is an ideal', is_ideal(A412, D))
check('TEETH su(2) derived rank 3 (perfect, no proper ideal signal)', len(derived_basis(SU2)) == 3)
check('TEETH span(E0,E2) detected as non-ideal',
      not is_ideal(A412, [sp.eye(4)[:, 0], sp.eye(4)[:, 2]]))
print('== 3. Centre and derivations')
check('centre trivial', centre_dim(A412) == 0)
check('TEETH abelian centre dim 4', centre_dim(ABEL) == 4)
dd = der_dim(A412); di = inner_dim(A412)
check('dim Der = 4 and dim ad = 4 => Der = ad (all inner)', dd == 4 and di == 4)
check('TEETH abelian dim Der = 16 > dim ad = 0 (outer derivations detected)',
      der_dim(ABEL) == 16 and inner_dim(ABEL) == 0)
check('TEETH su(2) Der = ad (dim 3) re-run through the same solver', der_dim(SU2) == 3)
print('== 4. Eigenvalues and involution (appH L1259, L1264)')
g0, g1, g2, g3, lam = sp.symbols('g0 g1 g2 g3 lam', real=True)
adE0, adE1, adE2, adE3 = (ad(A412, i) for i in range(4))
check('ad E0 eigenvalues {0,0,1,1}', adE0.eigenvals() == {0: 2, 1: 2})
check('ad E1 eigenvalues {0,0,+i,-i}', adE1.eigenvals() == {0: 2, sp.I: 1, -sp.I: 1})
INV = sp.diag(1, 1, -1, -1)
check('exp(pi ad E1) = diag(1,1,-1,-1)', sp.simplify((sp.pi * adE1).exp() - INV) == sp.zeros(4))
check('exp(i pi ad E0) = diag(1,1,-1,-1)', sp.simplify((sp.I * sp.pi * adE0).exp() - INV) == sp.zeros(4))
check('TEETH wrong involution diag(1,1,1,-1) rejected',
      sp.simplify((sp.pi * adE1).exp() - sp.diag(1, 1, 1, -1)) != sp.zeros(4))
Y = g0 * adE0 + g1 * adE1 + g2 * adE2 + g3 * adE3
cp = sp.expand((lam * sp.eye(4) - Y).det())  # direct det (PurePoly.as_expr drops symbol assumptions)
check('charpoly ad y = lam^2((lam-g0)^2+g1^2)',
      sp.expand(cp - lam**2 * ((lam - g0)**2 + g1**2)) == 0)
check('TEETH charpoly differs from lam^2((lam-g0)^2-g1^2)',
      sp.expand(cp - lam**2 * ((lam - g0)**2 - g1**2)) != 0)
print('== 5. Label-form scoping (F-2): Ad(g) with R^T diag(w) R = diag(w)')
s, t, b2, b3 = sp.symbols('s t b2 b3', real=True)
w = sp.symbols('w0:4', real=True); W = sp.diag(*w)
def preserves(M, wv):
    Wv = sp.diag(*wv)
    R = M.T  # X_k -> R_k^l X_l with Ad(g)E_k = sum_l M[l,k] E_l
    return sp.simplify(R.T * Wv * R - Wv) == sp.zeros(4)
M0 = (s * adE0 + t * adE1).exp().applyfunc(sp.simplify)
check('Ad exp(sE0+tE1) is identity on E0,E1 and e^s Rot(t) on span(E2,E3)',
      sp.simplify(M0 - sp.diag(sp.eye(2), sp.exp(s) * sp.Matrix([[sp.cos(t), -sp.sin(t)],
                                                                [sp.sin(t), sp.cos(t)]]))) == sp.zeros(4))
TIME2 = (1, 1, -1, 1)
check('time index on E2: a=+1 (s=0,t=0) preserves', preserves(M0.subs({s: 0, t: 0}), TIME2))
check('time index on E2: a=-1 (s=0,t=pi) preserves', preserves(M0.subs({s: 0, t: sp.pi}), TIME2))
check('TEETH time index on E2: a=i (t=pi/2) fails', not preserves(M0.subs({s: 0, t: sp.pi / 2}), TIME2))
check('TEETH time index on E2: |a|=2 (s=log 2) fails', not preserves(M0.subs({s: sp.log(2), t: 0}), TIME2))
check('all w_k equal: every |a|=1 (s=0, t symbolic) preserves', preserves(M0.subs({s: 0}), (1, 1, 1, 1)))
check('TEETH all w_k equal: |a|=2 still fails', not preserves(M0.subs({s: sp.log(2), t: 0}), (1, 1, 1, 1)))
MB = (b2 * adE2 + b3 * adE3).exp()
e0 = sp.eye(4)[:, 0]
check('Ad exp(b2E2+b3E3) E0 = E0 + nonzero element of span(E2,E3) for b != 0',
      (MB * e0 - e0)[0:2, :] == sp.zeros(2, 1) and sp.simplify((MB * e0 - e0)[2:, :].norm()) != 0)
for wv in (TIME2, (1, 1, 1, -1), (1, 1, 1, 1)):
    check('b=(1,0) fails to preserve w=%s' % (wv,), not preserves(MB.subs({b2: 1, b3: 0}), wv))
    check('b=(0,1) fails to preserve w=%s' % (wv,), not preserves(MB.subs({b2: 0, b3: 1}), wv))
check('TEETH b=0 preserves (the guard is not vacuous)', preserves(MB.subs({b2: 0, b3: 0}), TIME2))
print('== 6. Pins and payload wording (F-1, F-2)')
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
pre = open(os.path.join(ROOT, 'chapters', 'appH-microscopic-proofs.tex'), 'rb').read()
check('PRE pin sha1 1ef012cd/1210202 B',
      hashlib.sha1(pre).hexdigest() == '1ef012cd604c93d2ace131e1ed60128f3cc11e93' and len(pre) == 1210202)
src = open(os.path.join(HERE, 'payload_src_r2.tex'), 'rb').read()
check('payload_src_r2 pin sha1 f4449fbc/2129 B',
      hashlib.sha1(src).hexdigest() == 'f4449fbc7c1e539df379c62ac6b71d855c670444' and len(src) == 2129)
flat = b' '.join(src.split())
def overclaim(txt):
    return [t for t in (b'is full:', b'bounded fullness theorem', b'absolute within') if t in txt]
def scoped(txt):
    return all(t in txt for t in (b'for the time index on $E_2$ or $E_3$',
                                  b'added when all $w_k$ are equal',
                                  b'an outlined program, not a theorem proved here',
                                  b'remains class-relative'))
check('F-1 no overclaim token in r2 payload', overclaim(flat) == [])
check('F-2 time-index scoping, all-equal exception, outlined-program wording present', scoped(flat))
r1 = b' '.join(open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read().split())
check('TEETH r1 payload trips the overclaim detector', len(overclaim(r1)) >= 2)
check('TEETH r1 payload trips the scoping detector', not scoped(r1))
print('ALL %d CHECKS PASSED' % N_PASS)
