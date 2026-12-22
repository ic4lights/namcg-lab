#!/usr/bin/env python3
"""Item 254 verification, round 2 additions (F8 and the two-sided block finding of review-r1).

Parts
  F  exact continuation of the ln K coefficient (sympy): per column (1/n) sum_{r,s} -((s-r)/n)^2/4
     = (1/24)(1/n - n); (1 - n d_n) at n=1 gives +1/12; integrated column sum (1/12)(1/n - n) gives 1/6;
     the single-twist blocks alone give the same O(n-1) value (Faulhaber lemma A6 of verify254.py).
  T  two-sided blocks on l-chains (2 theta = 1): first-order-in-T response D1 of the block with offsets
     (1+c_r, 1+c_s) against (1, 1), computed with eigenvectors (exact first-order Duhamel trace, not a
     finite difference); slope per ln K against -(c_s - c_r)^2/4; exact difference converges.
Every check prints PASS/FAIL; every control prints CTRL ... FIRED. Exit code 0 iff all pass.
Run from the repository root:  python proposals/254-b-tip-form-algebra-replica/verify254_r2.py
"""
import sys, time
import numpy as np
import sympy as sp
from scipy.linalg import eigh_tridiagonal

NPASS = 0; NFAIL = 0; NCTRL = 0
def check(name, ok, info=''):
    global NPASS, NFAIL
    if ok: NPASS += 1; print('PASS', name, info)
    else:  NFAIL += 1; print('FAIL', name, info)
def ctrl(name, fired):
    global NCTRL, NFAIL
    if fired: NCTRL += 1; print('CTRL', name, 'FIRED')
    else: NFAIL += 1; print('FAIL control did not fire:', name)
T0 = time.time()

# ------------------------------------------------------------------ Part F: continuation coefficient
print('== Part F: continuation of the ln K coefficient')
n = sp.symbols('n', positive=True)
r, s, k = sp.symbols('r s k', integer=True, nonnegative=True)
def col_coeff(blockcoef):
    # per column: (1/n) * sum_{r,s=0}^{n-1} blockcoef(r,s)
    return sp.simplify(sp.summation(sp.summation(blockcoef(r, s), (r, 0, n - 1)), (s, 0, n - 1)) / n)
def one_minus_ndn(f):
    return sp.simplify((f - n * sp.diff(f, n)).subs(n, 1))
f_two = col_coeff(lambda r, s: -((s - r) / n)**2 / 4)
check('F1 per column (1/n) sum_{r,s} -((s-r)/n)^2/4 = (1/24)(1/n - n)',
      sp.simplify(f_two - (1 / n - n) / 24) == 0, 'got %s' % sp.factor(f_two))
v_two = one_minus_ndn(f_two)
check('F2 (1 - n d_n) at n=1 of (1/24)(1/n - n) = +1/12', v_two == sp.Rational(1, 12), str(v_two))
col_int = sp.simplify(sp.summation(-(k / (2 * n)) * (1 - k / n), (k, 0, n - 1)))
check('F3 integrated column sum (1/12)(1/n - n)', sp.simplify(col_int - (1 / n - n) / 12) == 0, str(sp.factor(col_int)))
v_int = one_minus_ndn(col_int)
check('F4 (1 - n d_n) at n=1 of the column sum = 1/6 (finite, per component)', v_int == sp.Rational(1, 6), str(v_int))
check('F5 value of (1/24)(1/n - n) at n=1 is 0 (only the n-derivative survives)', f_two.subs(n, 1) == 0)
# single-twist blocks only (r=0 or s=0): per column (1/n) * 2 sum_{k=1}^{n-1} -(k/n)^2/4
f_single = sp.simplify(2 * sp.summation(-(k / n)**2 / 4, (k, 1, n - 1)) / n)
v_single = one_minus_ndn(f_single)
check('F6 single-twist blocks alone give the same (1 - n d_n) value +1/12 (Faulhaber lemma)',
      v_single == sp.Rational(1, 12), 'f_single=%s' % sp.factor(f_single))
check('F7 the two agree only at O(n-1): f_two - f_single is O((n-1)^2)',
      sp.simplify(f_two - f_single).subs(n, 1) == 0 and sp.simplify(sp.diff(f_two - f_single, n)).subs(n, 1) == 0
      and sp.simplify(sp.diff(f_two - f_single, n, 2)).subs(n, 1) != 0)
# explicit integers n = 2..6 by direct finite sums (no symbolic summation)
ok = True
for nv in range(2, 7):
    direct = sp.Rational(1, nv) * sum(-sp.Rational(s_ - r_, nv)**2 / 4 for r_ in range(nv) for s_ in range(nv))
    ok &= direct == (sp.Rational(1, nv) - nv) / 24
check('F8 direct finite sums at n=2..6 equal (1/24)(1/n - n)', ok)
# controls: the adjoint-only (equal-offset) coefficient and a wrong normalisation
check('F9 the 1/n column normalisation does not change the O(n-1) value (f(1)=0): (1 - n d_n)(n f) = +1/12',
      one_minus_ndn(sp.simplify(f_two * n)) == sp.Rational(1, 12))
ctrl('F teeth: counting only one side of the single-twist blocks (s=0 only) gives 1/24, not 1/12',
     one_minus_ndn(sp.simplify(sp.summation(-(k / n)**2 / 4, (k, 1, n - 1)) / n)) != sp.Rational(1, 12))
ctrl('F teeth: a linear-in-twist coefficient -(s-r)/(4n) gives a different value (cancels by antisymmetry)',
     one_minus_ndn(col_coeff(lambda r, s: -(s - r) / (4 * n))) != sp.Rational(1, 12))

# ------------------------------------------------------------------ Part T: two-sided blocks
print('== Part T: two-sided blocks (2 theta = 1)')
def blockchain(muL, muR, l, M):
    p0 = max(0, -l); p1 = min(M - 1, M - 1 - l); p = np.arange(p0, p1 + 1); q = p + l
    def XXd(m, kk): return np.where(kk <= M - 2, m[np.minimum(kk, M - 2)]**2, 0.0)
    def XdX(m, kk): return np.where(kk >= 1, m[np.maximum(kk - 1, 0)]**2, 0.0)
    dg = 0.5 * (XXd(muL, p) + XdX(muL, p) + XXd(muR, q) + XdX(muR, q))
    e = -(muL[p[:-1]] * muR[q[:-1]])
    return dg, e
def diagel(dg, e, V):
    out = dg[:, None] * V**2
    if len(e): out[:-1] += 2 * e[:, None] * V[:-1] * V[1:]
    return out.sum(0)
def run2(M, pairs, t, lcut):
    p = np.arange(M - 1); mu0 = np.sqrt(p + 1.0)
    out = {pr: [0.0, 0.0] for pr in pairs}           # [D1, D]
    for l in range(-lcut, lcut + 1):
        d0, e0 = blockchain(mu0, mu0, l, M)
        w0, V = eigh_tridiagonal(d0, e0)
        E = np.exp(-t * w0); base = E.sum()
        for (cr, cs) in pairs:
            dl, el = blockchain(np.sqrt(p + 1.0 + cr), np.sqrt(p + 1.0 + cs), l, M)
            out[(cr, cs)][0] += -t * (E @ diagel(dl - d0, el - e0, V))
            out[(cr, cs)][1] += np.exp(-t * eigh_tridiagonal(dl, el, eigvals_only=True)).sum() - base
    return out
PAIRS = [(0.25, 0.75), (0.75, 0.25), (0.10, 0.60), (0.60, 0.60), (0.00, 0.50)]
KS = (500, 1000, 2000); TT = 8.0; LC = 200
res = {K: run2(K, PAIRS, TT, LC) for K in KS}
for pr in PAIRS:
    D1 = [res[K][pr][0] for K in KS]; Dx = [res[K][pr][1] for K in KS]
    sl = [(D1[i + 1] - D1[i]) / np.log(2) for i in range(2)]
    pred = -(pr[1] - pr[0])**2 / 4
    print('T offsets (1+%.2f,1+%.2f) t=%g D1 at K=500,1000,2000: %.4f %.4f %.4f ; slope per ln K: %.5f %.5f ; '
          'predicted -(c_s-c_r)^2/4=%.5f ; exact D: %.4f %.4f %.4f'
          % (pr[0], pr[1], TT, *D1, *sl, pred, *Dx))
    if pred != 0:
        check('T (%.2f,%.2f) last-doubling slope within 4%% of -(c_s-c_r)^2/4' % pr, abs(sl[1] / pred - 1) < 0.04,
              'ratio %.4f' % (sl[1] / pred))
    else:
        check('T (%.2f,%.2f) adjoint block: |last-doubling slope| < 0.003 (no ln K)' % pr, abs(sl[1]) < 0.003,
              '%.5f' % sl[1])
    dx = [abs(Dx[i + 1] - Dx[i]) for i in range(2)]
    check('T (%.2f,%.2f) exact difference converges in K (changes shrink, last < 0.003)' % pr,
          dx[1] < 0.003 and dx[1] <= dx[0] + 1e-4, 'changes %.5f %.5f' % tuple(dx))
# transpose symmetry and dependence on the difference only
check('T transpose symmetry: (0.25,0.75) and (0.75,0.25) give equal D1 at K=2000',
      abs(res[2000][(0.25, 0.75)][0] - res[2000][(0.75, 0.25)][0]) < 1e-8)
s_a = (res[2000][(0.10, 0.60)][0] - res[1000][(0.10, 0.60)][0]) / np.log(2)
s_b = (res[2000][(0.00, 0.50)][0] - res[1000][(0.00, 0.50)][0]) / np.log(2)
check('T the slope depends on c_s - c_r only: (0.10,0.60) vs (0.00,0.50) within 3%%', abs(s_a / s_b - 1) < 0.03,
      'ratio %.4f' % (s_a / s_b))
ctrl('T teeth: the two-sided slope (0.25,0.75) is NOT -(c_s^2 + c_r^2)/4 (sum-of-squares alternative rejected)',
     abs((res[2000][(0.25, 0.75)][0] - res[1000][(0.25, 0.75)][0]) / np.log(2) / (-(0.75**2 + 0.25**2) / 4) - 1) > 0.2)
ctrl('T teeth: the adjoint block (0.60,0.60) is NOT -c^2/4 per side',
     abs((res[2000][(0.60, 0.60)][0] - res[1000][(0.60, 0.60)][0]) / np.log(2) - (-0.36 / 4)) > 0.05)
print('runtime %.0f s' % (time.time() - T0))
print('SUMMARY: %d PASS, %d FAIL, %d controls fired' % (NPASS, NFAIL, NCTRL))
if NFAIL == 0: print('ALL 254 r2 CHECKS PASSED')
sys.exit(1 if NFAIL else 0)
