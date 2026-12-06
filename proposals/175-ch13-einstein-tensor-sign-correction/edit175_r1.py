#!/usr/bin/env python3
"""Item 175 r1: apply the ch13 eq:G-sss replacement exactly once, with stale-text controls.

Run from the repository root (after make175.py):
    python proposals/175-ch13-einstein-tensor-sign-correction/edit175_r1.py
Reads chapters/ch13-cores-galaxies.tex (pinned PRE) and payload-r1.bin; writes ch13-spliced-r1.tex
into the proposal folder only. Integration = copy ch13-spliced-r1.tex over the chapter after re-pinning PRE.
"""
import os
import sys

sys.path.insert(0, 'scripts')
import payload_kit as pk

HERE = os.path.dirname(os.path.abspath(__file__))
REL = 'chapters/ch13-cores-galaxies.tex'
PRE_SHA1, PRE_LEN = '5518b57e5f55e07325d8eb82c8a5a2b5b9863f98', 17259
NEW_SHA1 = 'dd8931135def1e0a11adbbb543e3728a0bf2e766'  # payload-r1.bin, from make175-r1.out

OLD = rb"  G^\theta{}_\theta" + b"\r\n" + rb"  =-\frac{rf''+2f'}{2r}." + b"\r\n"
REPLACEMENTS = [('eq:G-sss G^theta_theta sign', OLD, open(os.path.join(HERE, 'payload-r1.bin'), 'rb').read())]

pre = pk.read(REL, sha1=PRE_SHA1, length=PRE_LEN)
assert pk.sha1(REPLACEMENTS[0][2]) == NEW_SHA1, 'payload-r1.bin pin mismatch'
assert pre.count(b'\r\n') == pre.count(b'\n') == 409 and not pre.startswith(b'\xef\xbb\xbf')

post = pre
for name, old, new in REPLACEMENTS:
    # stale-text controls: OLD present exactly once, NEW absent, before the edit
    assert post.count(old) == 1, '%s: OLD occurs %d times' % (name, post.count(old))
    assert post.count(new) == 0, '%s: NEW already present' % name
    i = post.index(old)
    print('%s: OLD at PRE line %d' % (name, pk.line_of(post, i)))
    post = pk.replace_once(post, old, new)
    assert post.count(old) == 0 and post.count(new) == 1
    print('%s: applied once; POST line %d' % (name, pk.line_of(post, post.index(new))))

# Positive controls for the exactly-once machinery
for cname, bad in [('duplicate-OLD', pre + OLD), ('missing-OLD', post)]:
    try:
        pk.replace_once(bad, OLD, REPLACEMENTS[0][2])
        fired = False
    except AssertionError:
        fired = True
    print('CTRL-%s replace_once/%s' % ('FIRED' if fired else 'DEAD', cname))
    assert fired
# Re-applying the edit on POST must be rejected (stale-text control)
assert post.count(OLD) == 0
print('CTRL-FIRED stale-text (edit not re-applicable to POST)')

# Byte accounting and locality: only the deleted '-' differs
assert len(post) == len(pre) - 1
j = next(k for k in range(len(post)) if pre[k] != post[k])
assert pre[:j] == post[:j] and pre[j + 1:] == post[j:] and pre[j:j + 1] == b'-'
print('diff: exactly one byte "-" removed at offset %d (line %d)' % (j, pk.line_of(pre, j)))
assert post.count(b'\r\n') == post.count(b'\n') == 409
assert post.count(rb"=-\frac{rf''+2f'}{2r}") == 0 and post.count(rb"=\frac{rf''+2f'}{2r}") == 1
assert post.count(rb"=-\frac{1-f-rf'}{r^2}") == 1  # G^t_t = G^r_r kept

open(os.path.join(HERE, 'ch13-spliced-r1.tex'), 'wb').write(post)
print('PRE   sha1 %s  %d B' % (pk.sha1(pre), len(pre)))
print('POST  sha1 %s  %d B' % (pk.sha1(post), len(post)))
print('wrote ch13-spliced-r1.tex')
