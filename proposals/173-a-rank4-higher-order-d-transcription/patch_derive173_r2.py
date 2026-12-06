# -*- coding: utf-8 -*-
"""Item 173 r2: byte-wise patch of derive173_r2.py (a copy of derive173.py r1, sha1 cd5362c3...) adding the
T3f (1.1*Theta^{-1}) and T3g (index-swapped pairing) positive controls to the T3e leading-word test
(review-r1 Finding 5).  The old block must occur exactly once (stale-text control: re-running on the patched
file must find 0 occurrences and refuse).
Run from the repo root:  python proposals/173-a-rank4-higher-order-d-transcription/patch_derive173_r2.py"""
import hashlib, sys
P = 'proposals/173-a-rank4-higher-order-d-transcription/derive173_r2.py'
src = open(P, 'rb').read()
OLD = b'''for n in (1, 2, 3):
    lead = 0
    for ks in itertools.product(range(4), repeat=n):
        for js in itertools.product(range(4), repeat=n):
            cf = sp.prod([Thinv[ks[i_], js[i_]] for i_ in range(n)])
            if cf == 0:
                continue
            lead += cf*Dword(ks, fw)*Dword(js, gw)
    lead = (-(I/2))**n*lead/factorial(n)
    full = Bn_real(fw.subs(chart), gw.subs(chart), n)
    k_ = 0
    fr = sp.expand(sp.expand(full/(fw*gw).subs(chart)).xreplace(PTS[k_]))
    lr = sp.expand(sp.expand(lead/(fw*gw)).xreplace(XPT[k_]))
    diff = sp.expand(fr - lr)
    deg = sp.Poly(diff, lam).degree() if diff != 0 else -1
    fdeg = sp.Poly(fr, lam).degree()
    report('T3e  B_%d = (1/n!)(-(i/2)Thinv D(x)D)^n + shorter words (deg_lam %d<%d)' % (n, deg, fdeg), fdeg == 2*n and deg <= 2*n - 1)
'''
NEW = b'''PERM = (1, 0, 2, 3)   # r2 control: wrong pairing of the second slot (indices 0 <-> 1)
def lead_word(n, Tinv, perm=(0, 1, 2, 3)):
    lead = 0
    for ks in itertools.product(range(4), repeat=n):
        for js in itertools.product(range(4), repeat=n):
            cf = sp.prod([Tinv[ks[i_], perm[js[i_]]] for i_ in range(n)])
            if cf == 0:
                continue
            lead += cf*Dword(ks, fw)*Dword(js, gw)
    return (-(I/2))**n*lead/factorial(n)
def lead_test(n, lead, full):
    k_ = 0
    fr = sp.expand(sp.expand(full/(fw*gw).subs(chart)).xreplace(PTS[k_]))
    lr = sp.expand(sp.expand(lead/(fw*gw)).xreplace(XPT[k_]))
    diff = sp.expand(fr - lr)
    deg = sp.Poly(diff, lam).degree() if diff != 0 else -1
    fdeg = sp.Poly(fr, lam).degree()
    return fdeg == 2*n and deg <= 2*n - 1, deg, fdeg
for n in (1, 2, 3):
    full = Bn_real(fw.subs(chart), gw.subs(chart), n)
    lead = lead_word(n, Thinv)
    ok, deg, fdeg = lead_test(n, lead, full)
    report('T3e  B_%d = (1/n!)(-(i/2)Thinv D(x)D)^n + shorter words (deg_lam %d<%d)' % (n, deg, fdeg), ok)
    # r2 positive control (review-r1 Finding 5): Theta^{-1} scaled by 11/10 must FAIL at every n
    ok, deg, fdeg = lead_test(n, lead_word(n, sp.Rational(11, 10)*Thinv), full)
    report('T3f  CTRL: 1.1*Thinv leading word (deg_lam %d, must FAIL) n=%d' % (deg, n), ok, expect=False)
    # r2 positive control: index-swapped pairing (0 <-> 1 on the second slot) must FAIL at every n
    ok, deg, fdeg = lead_test(n, lead_word(n, Thinv, PERM), full)
    report('T3g  CTRL: index-swapped Thinv pairing (deg_lam %d, must FAIL) n=%d' % (deg, n), ok, expect=False)
'''
src = src.replace(b'\r\n', b'\n') if b'\r\n' in src and src.count(b'\r\n') == src.count(b'\n') else src
n = src.count(OLD)
print('derive173_r2.py before: sha1 %s, old T3e block count %d' % (hashlib.sha1(src).hexdigest(), n))
if n != 1:
    print('REFUSE: old block must occur exactly once (stale-text control)')
    sys.exit(1)
out = src.replace(OLD, NEW, 1)
assert out.count(NEW) == 1 and out.count(OLD) == 0
assert out.replace(NEW, b'').count(OLD) == 0
open(P, 'wb').write(out)
print('derive173_r2.py after:  sha1 %s' % hashlib.sha1(out).hexdigest())
