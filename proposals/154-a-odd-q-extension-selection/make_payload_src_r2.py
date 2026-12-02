# make_payload_src_r2.py -- item 154 r2: builds payload_src_r2.tex from
# payload_src_r1.tex by applying EXACTLY the three gatekeeper-authorized edit
# spans of review-r1.md (findings 1, 6, 7) and nothing else.
#   python -I make_payload_src_r2.py     (run from this folder)
# The finding-1 replacement is taken byte-for-byte from the review's
# "## Corrected snippet" latex fence; the finding-1 OLD clause is recovered
# from the quoted clause in the review's finding 1. Findings 6 and 7 use the
# review's authorized rewordings (spelled out as constants below). Every other
# byte of the payload source is preserved; the composition identity is asserted.
import hashlib
import re
import sys

HERE = '.'
REVIEW_SHA1 = '202798d0fb7ddbc20627102c103eae0be7868508'     # review-r1.md (round-2 input pin)
SRC1_SHA1 = '4996fe4b96a2dab9be8fe902846c0403475b679a'       # payload_src_r1.tex

rev = open(HERE + '/review-r1.md', 'rb').read()
if hashlib.sha1(rev).hexdigest() != REVIEW_SHA1:
    raise SystemExit('review-r1.md pin mismatch')
src1 = open(HERE + '/payload_src_r1.tex', 'rb').read()
if hashlib.sha1(src1).hexdigest() != SRC1_SHA1:
    raise SystemExit('payload_src_r1.tex pin mismatch')

# ---- finding 1 (blocking): recover OLD clause from the review's quoted clause,
# NEW clause from the review's Corrected snippet fence, both byte-exact.
m = re.search(rb'the sentence quoted at proposal S2/Result lines 11-12\) "(.*?)" Finding:', rev, re.S)
old1 = m.group(1)
i = rev.find(b'## Corrected snippet')
j = rev.find(b'```latex', i) + len(b'```latex') + 1
k = rev.find(b'\n```', j)
new1 = rev[j:k]
if len(old1) != 276 or hashlib.sha1(new1).hexdigest() != '42c3fc6357b2bbc04b8ec66ff3d4e878288fe890':
    raise SystemExit('authorized-snippet recovery failed')

# ---- finding 6 (minor): "complementary half-lines of sigma" -> s-honest phrasing
old2 = rb'complementary half-lines of \(\sigma\)'
new2 = (rb'complementary sets of positive measure in \((s,\sigma)\) '
        rb'(half-lines in \(\sigma\) on each \(s\)-sheet)')

# ---- finding 7 (minor): tau clause -> intertwiner/MASA-commutant phrasing,
# conclusion unchanged (decompose over sigma).
old3 = (rb'then \(U\) would commute with all multiplications \(e^{\mathrm it\sigma}\) '
        rb'and so would decompose over \(\sigma\);')
new3 = (rb'then \(U\) would intertwine the multiplications \(e^{\mathrm it\sigma}\) on the '
        rb'two defect spaces, so after identifying the fibres it would lie in the commutant '
        rb'of the MASA of \(\sigma\)-multiplications and hence decompose over \(\sigma\);')

src2 = src1
for k, (o, n) in enumerate([(old1, new1), (old2, new2), (old3, new3)], 1):
    if src1.count(o) != 1:
        raise SystemExit('finding %d: old span occurs %d times in src r1' % (k, src1.count(o)))
    src2 = src2.replace(o, n, 1)
for o, n in [(old1, new1), (old2, new2), (old3, new3)]:
    if src2.count(o) != 0 or src2.count(n) != 1:
        raise SystemExit('span bookkeeping failed: %r' % o[:40])

# hygiene of the LF source itself (full payload guards run in make_payload_r2.py)
if b'\r' in src2 or any(c > 127 for c in src2):
    raise SystemExit('src2 must be LF/ASCII')
bad_lines = [l for l in src2.split(b'\n') if l != l.rstrip()]
if bad_lines:
    raise SystemExit('trailing space in src2: %r' % bad_lines[:2])
for tok in (rb'\ne', rb'\in\{', rb'\{3Q,Q/2\}', rb'\sigma^{m+1}', rb'\((\xi_u,\xi_v)=(1,1)\)', rb'\((s,\sigma)\)', rb'MASA'):
    if src2.count(tok) < 1:
        raise SystemExit('new token missing from src2: %r' % tok)

open(HERE + '/payload_src_r2.tex', 'wb').write(src2)
print('wrote payload_src_r2.tex: %d B, sha1 %s' % (len(src2), hashlib.sha1(src2).hexdigest()))
print('src1 sha1 %s (%d B); delta %d B (f1 %+d, f6 %+d, f7 %+d)'
      % (hashlib.sha1(src1).hexdigest(), len(src1), len(src2) - len(src1),
         len(new1) - len(old1), len(new2) - len(old2), len(new3) - len(old3)))
print('ALL PASS')
