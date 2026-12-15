# -*- coding: utf-8 -*-
"""Builds verify211_r2.py from verify211.py (r1, kept unchanged) by exact byte surgery.

Changes: (a) seed and background set selectable by environment (VERIFY_SEED, VERIFY_ALTBG=1) for off-default
runs; (b) new block V9 (review-r1 Finding 1: the fixed-area witness term is the unique x^1-vanishing term, its
stated value holds, the alternative c*x2*x4 term changes it); (c) new block V10 (Finding 3: curl d = Delta_perp
delta omega_34 on Sigma for closed directions, fails for a non-closed one). No backslash appears in the inserted text.
"""
import hashlib, os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'verify211.py'), 'rb').read()
assert hashlib.sha1(src).hexdigest().startswith('4ac039dd'), hashlib.sha1(src).hexdigest()

def rep(s, old, new):
    assert s.count(old) == 1, old
    return s.replace(old, new, 1)

src = rep(src, b"rng = random.Random(211)",
          b"SEED = int(os.environ.get('VERIFY_SEED', '211'))\nrng = random.Random(SEED)\nprint('seed', SEED)")

ALT = b'''
if os.environ.get('VERIFY_ALTBG') == '1':
    BGS = [(Q(3, 4), Q(2, 9), Q(7, 3), Q(-5, 4), Q(1, 7), Q(3, 8), Q(-1, 6), Q(-2, 3)),
           (Q(9, 5), Q(-1, 3), Q(4, 7), Q(2, 9), Q(-7, 3), Q(1, 2), Q(5, 4), Q(-4, 9)),
           (Q(13, 6), Q(5, 2), Q(11, 10), Q(-3, 7), Q(8, 5), Q(-6, 5), Q(1, 3), Q(2, 1)),
           (Q(1, 5), Q(-4, 5), Q(5, 3), Q(6, 7), Q(-1, 9), Q(7, 2), Q(-3, 4), Q(1, 8))]
    print('VERIFY_ALTBG=1: alternative off-default background set')
'''
anchor = b"\nprint('V1 formulas (X) and (E)"
src = rep(src, anchor, ALT + anchor)

NEW = b'''
print('V9 fixed-area witness (review-r1 Finding 1): the added term is the unique x1-vanishing term; teeth')
for k, p in enumerate(BGS):
    Fe, be = bg(*p)
    F0_, b0_, b3_ = sp.Rational(p[0]), sp.Rational(p[2]), sp.Rational(p[3])
    v0 = fixed_volume([0, 0, 0, sp.Rational(1, 2) * r2 * (1 + x3)], Fe, be)
    s_ = sp.Symbol('s')
    h_exact = -sp.integrate(Fe.subs(x1, s_) * (s_**2 + x2**2), (s_, 0, x1)) / (2 * be)
    lam = sp.Symbol('lam')
    h_ser = sp.expand(sp.series(h_exact.subs({x1: lam * x1, x2: lam * x2, x3: lam * x3, x4: lam * x4}), lam, 0, 4)
                      .removeO().subs(lam, 1))
    ok(sp.expand(v0[1] - h_ser) == 0, 'bg %d: fixed_volume adds exactly the x-degree <= 3 Taylor part of '
       'h = -(2b)^-1 int_0^x1 F(s^2+x2^2)(s^2+x2^2) ds (the unique term vanishing at x1 = 0)' % k)
    ok(sp.expand(h_exact.subs(x1, 0)) == 0 and sp.simplify(sp.diff(h_exact, x1) * be + Fe * r2 / 2) == 0,
       'bg %d: h vanishes at x1 = 0 and solves b d_1 h = -F r^2/2 (delta rho = 0) exactly' % k)
    d = data(Fe, be, v0)
    ok(not d['drho'] and d['da'] == 0 and d['DX'] == 0 and d['DE'] == -b3_ / F0_**2 and d['DE'] != 0,
       'bg %d: stated witness value D[E_s] = -d3b/F(0)^2 = %s holds for the x1-vanishing term' % (k, d['DE']))
    for c_ in (sp.Integer(2), sp.Rational(1, 3)):
        v1 = list(v0); v1[1] = sp.expand(v1[1] + c_ * x2 * x4)
        d1 = data(Fe, be, v1)
        ok(not d1['drho'] and d1['da'] == 0 and d1['DX'] == 0 and sp.simplify(d1['DE'] - d1['Epred']) == 0,
           'bg %d c=%s: adding c*x2*x4 keeps closedness, delta rho = 0, delta a = 0, D[X] = 0 and formula (E)' % (k, c_))
        ctl(d1['DE'] != d['DE'] and d1['DE'] == -b3_ / F0_**2 + c_ * b3_ / (2 * F0_**2),
            'bg %d c=%s: the alternative term changes D[E_s] to %s (d_4 shifted by -c); the wording must fix the term' % (k, c_, d1['DE']))

print('V10 curl d = Delta_perp delta omega_34 on Sigma (review-r1 Finding 3)')
def curl_lap(dw):
    z0 = {x1: 0, x2: 0, x3: 0, x4: 0}
    curl = sum(sp.diff(dw[i][3], X[i], x3) - sp.diff(dw[i][2], X[i], x4) for i in (0, 1))
    lap = sp.diff(dw[2][3], x1, 2) + sp.diff(dw[2][3], x2, 2)
    return sp.expand(curl.subs(z0)), sp.expand(lap.subs(z0))
for k, p in enumerate(BGS):
    Fe, be = bg(*p)
    v = fixed_volume(seed_varpi(), Fe, be)
    dw = [[sp.expand(sp.diff(v[n], X[m]) - sp.diff(v[m], X[n])) for n in range(4)] for m in range(4)]
    cu, la = curl_lap(dw)
    ok(cu == la and la != 0, 'bg %d: d_3 d_4 - d_4 d_3 = Delta_perp dw34 = %s at the origin (closed direction)' % (k, la))
    dwn = [row[:] for row in dw]
    dwn[0][3] = dwn[0][3] + x1 * x3; dwn[3][0] = dwn[3][0] - x1 * x3
    cn, ln_ = curl_lap(dwn)
    ctl(cn != ln_, 'bg %d: a non-closed addition x1 x3 to dw14 breaks the identity (closedness used)' % k)
for c_ in (0, 2):
    Fe, be = bg(*BGS[0])
    v0 = fixed_volume([0, 0, 0, sp.Rational(1, 2) * r2 * (1 + x3)], Fe, be)
    v0[1] = sp.expand(v0[1] + c_ * x2 * x4)
    dw = [[sp.expand(sp.diff(v0[n], X[m]) - sp.diff(v0[m], X[n])) for n in range(4)] for m in range(4)]
    cu, la = curl_lap(dw)
    ok(cu == la == 2, 'fixed-area witness c=%d: curl d = Delta_perp dw34 = 2 (invariant under the c*x2*x4 ambiguity)' % c_)
'''
anchor2 = b"\nprint('CONTROLS fired=%d dead=%d' % (CTRL, DEAD))"
src = rep(src, anchor2, NEW + anchor2)
src = rep(src, b'"""Item 211 verification:', b'"""Item 211 verification (round 2; built from verify211.py by build_verify211_r2.py):')
assert bytes([92]) + b'n' not in NEW and bytes([92]) not in ALT
open(os.path.join(HERE, 'verify211_r2.py'), 'wb').write(src)
print('verify211_r2.py written, sha1', hashlib.sha1(src).hexdigest(), len(src), 'B')
