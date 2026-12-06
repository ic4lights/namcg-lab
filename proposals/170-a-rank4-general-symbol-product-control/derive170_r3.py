# -*- coding: utf-8 -*-
"""Item 170 r3: derive payload_src_r3.tex from payload_src_r2.tex by one exactly-once replacement
(review-r2 finding 1, verbatim 'Corrected snippet'). r2 source is read-only and hash-pinned. Run from the repo root."""
import hashlib, os, re
D = 'proposals/170-a-rank4-general-symbol-product-control'
src = open(os.path.join(D, 'payload_src_r2.tex'), 'rb').read()
assert hashlib.sha1(src).hexdigest() == '037edd911c7d555888da51309f449040c24daabf' and len(src) == 6703
print('payload_src_r2.tex pinned: sha1 %s %d B' % (hashlib.sha1(src).hexdigest(), len(src)))
H = [
 ('G1', rb'the bound on the error of the truncation at order \(N\) falls as',
        rb'the bound on the error of the truncation at order \(N\), relative to \(\|Q(g)\|_{\mathrm{HS}}\), falls as'),
]
out = src
for tag, old, new in H:
    n = out.count(old)
    assert n == 1, (tag, n)
    out = out.replace(old, new)
    print('HUNK %-4s applied once  (-%d +%d B)' % (tag, len(old), len(new)))
# stale-text check: the unqualified decay sentence must be gone
STALE = rb'order \(N\) falls as'
assert out.count(STALE) == 0, 'stale decay sentence survived'
assert out.count(H[0][2]) == 1
# positive control: the stale detector fires on injected old text
ctrl = out + H[0][1]
assert ctrl.count(STALE) == 1, 'control did not fire'
print('CTRL-FIRED stale-text detector (injected unqualified decay sentence found)')
BS = bytes([92])  # backslash, built without escapes
CMD = re.compile(re.escape(BS) + rb'[A-Za-z]+')
c1 = set(CMD.findall(src)); c2 = set(CMD.findall(out))
assert c1 <= c2, c1 - c2
assert out.count(BS) == src.count(BS) + 5 == src.count(BS) + H[0][2].count(BS) - H[0][1].count(BS), (src.count(BS), out.count(BS))
print('command names r2 subset of r3: OK (%d r2, %d r3); backslashes %d -> %d'
      % (len(c1), len(c2), src.count(BS), out.count(BS)))
assert len(out) - len(src) == len(H[0][2]) - len(H[0][1])
open(os.path.join(D, 'payload_src_r3.tex'), 'wb').write(out)
print('payload_src_r3.tex sha1 %s %d B' % (hashlib.sha1(out).hexdigest(), len(out)))
