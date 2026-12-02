# diff_payload_r1_r2.py -- round-2 delta proof: the r1 -> r2 payload change is
# EXACTLY the three gatekeeper-authorized edit spans (findings 1, 6, 7) and
# nothing else, up to the fixed line-ending normalization. Run:
#   python -I diff_payload_r1_r2.py     (from this folder)
# The finding-1 OLD clause is recovered from the review's quoted sentence and
# the NEW clause from the review's "## Corrected snippet" latex fence, both
# byte-exact (pins: review sha1, old length 276, new sha1 42c3fc63...). Checks:
#   (i)  src2 == src1 with the three replacements applied once (composition);
#   (ii) the finding-1 payload span byte-equals the authorized snippet (LF and
#        CRLF/insert level);
#   (iii) insert-r2 == insert-r1 with the same three replacements (CRLF form);
#   (iv) mutations M1 (extra reword OUTSIDE the spans), M2 (finding-1 swap
#        missing), M3 (authorized span byte-tampered) are each REJECTED.
import hashlib
import re
import sys

sys.path.insert(0, '../../scripts')
import payload_kit as pk                                                   # noqa: E402

FIRED = 0
def ctrl(name, ok):
    global FIRED
    if ok:
        FIRED += 1
        print('CTRL-FIRED', name)
    else:
        raise SystemExit('MUTATION NOT DETECTED (control dead): ' + name)

REV_SHA1 = '202798d0fb7ddbc20627102c103eae0be7868508'
rev = open('review-r1.md', 'rb').read()
assert hashlib.sha1(rev).hexdigest() == REV_SHA1, 'review-r1.md pin mismatch'
m = re.search(rb'the sentence quoted at proposal S2/Result lines 11-12\) "(.*?)" Finding:', rev, re.S)
old1 = m.group(1)
i = rev.find(b'## Corrected snippet')
j = rev.find(b'```latex', i) + len(b'```latex') + 1
k = rev.find(b'\n```', j)
new1 = rev[j:k]
assert len(old1) == 276, len(old1)
assert hashlib.sha1(new1).hexdigest() == '42c3fc6357b2bbc04b8ec66ff3d4e878288fe890'
print('recovered from review: old1 %d B, new1 %d B (authorized-snippet sha1 OK)' % (len(old1), len(new1)))

old2 = rb'complementary half-lines of \(\sigma\)'
new2 = (rb'complementary sets of positive measure in \((s,\sigma)\) '
        rb'(half-lines in \(\sigma\) on each \(s\)-sheet)')
old3 = (rb'then \(U\) would commute with all multiplications \(e^{\mathrm it\sigma}\) '
        rb'and so would decompose over \(\sigma\);')
new3 = (rb'then \(U\) would intertwine the multiplications \(e^{\mathrm it\sigma}\) on the '
        rb'two defect spaces, so after identifying the fibres it would lie in the commutant '
        rb'of the MASA of \(\sigma\)-multiplications and hence decompose over \(\sigma\);')
SPANS = [(old1, new1), (old2, new2), (old3, new3)]

src1 = open('payload_src_r1.tex', 'rb').read()
src2 = open('payload_src_r2.tex', 'rb').read()
ins1 = open('insert-r1.tex', 'rb').read()
ins2 = open('insert-r2.tex', 'rb').read()
assert hashlib.sha1(src1).hexdigest() == '4996fe4b96a2dab9be8fe902846c0403475b679a'
assert hashlib.sha1(ins1).hexdigest() == '7415cf73c7fb6c0c447b1e78fa9d18786fee4a26'

def compose(s):
    for o, n in SPANS:
        s = s.replace(o, n, 1)
    return s

def verify(tag, a, b):
    """b must equal a with each span replaced once, no old span left, each new
    span present once. Returns True iff all hold."""
    for o, n in SPANS:
        if a.count(o) != 1:
            print('%s: old span occurs %d times in r1 side: %r' % (tag, a.count(o), o[:40]))
            return False
        if b.count(o) != 0 or b.count(n) != 1:
            print('%s: span bookkeeping failed for %r (old %d, new %d)' % (tag, o[:40], b.count(o), b.count(n)))
            return False
    if b != compose(a):
        print('%s: composition identity failed' % tag)
        return False
    return True

# (i) LF source level
assert verify('src', src1, src2), 'r1 -> r2 source delta is NOT confined to the three spans'
print('SRC-COMPOSITION-OK: src2 = src1 + exactly the three authorized replacements (no other byte changed)')
# (ii) finding-1 span byte-equals the authorized snippet, at both levels
if src2.count(new1) != 1:
    raise SystemExit('authorized finding-1 snippet not present once in payload_src_r2')
new1_crlf = new1.replace(b'\n', b'\r\n')
if ins2.count(new1_crlf) != 1:
    raise SystemExit('authorized finding-1 snippet (CRLF) not present once in insert-r2')
print('FINDING-1-BYTEEQUAL-OK: payload finding-1 span == review Corrected snippet bytes (LF and CRLF form)')
# (iii) shipped CRLF payload level
if ins2 != pk.to_crlf_payload(src2):
    raise SystemExit('insert-r2 is not the fixed normalization of payload_src_r2')
ins_composed = ins1
for o, n in SPANS:
    ins_composed = ins_composed.replace(o, n.replace(b'\n', b'\r\n'), 1)
if ins_composed != ins2:
    raise SystemExit('insert-r1 -> insert-r2 delta is NOT the three authorized replacements')
print('INSERT-COMPOSITION-OK: insert-r2 = insert-r1 + exactly the three authorized replacements')

# (iv) mutations, each must be rejected
# M1: an extra reword OUTSIDE the three spans (affects neither old nor new span)
outside = rb'unbounded above and below'
assert src2.count(outside) >= 1 and all(outside not in n for _o, n in SPANS)
m1 = src2.replace(outside, outside + b'?', 1)
ctrl('M1-extra-reword-outside-spans', not verify('M1', src1, m1))
# M2: finding-1 swap missing (only findings 6 and 7 applied)
m2 = src1.replace(old2, new2, 1).replace(old3, new3, 1)
ctrl('M2-finding1-swap-missing', not verify('M2', src1, m2))
# M3: authorized span tampered (one byte inside the finding-1 witness value)
m3 = src2.replace(rb'\in\{3Q,Q/2\}', rb'\in\{3P,Q/2\}', 1)
assert m3 != src2
ctrl('M3-authorized-span-tampered', not verify('M3', src1, m3))
print('MUTATIONS-OK: 3/3 unauthorized deltas rejected (M1 extra reword, M2 missing swap, M3 tampered span)')
print('FIRED=%d' % FIRED)
print('ALL PASS')
