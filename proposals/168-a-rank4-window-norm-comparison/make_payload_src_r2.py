# make_payload_src_r2.py -- item 168 r2 payload-source supersession (run from repo root):
#   python -I scripts/run_capped.py --timeout 60 -- python -I proposals/168-a-rank4-window-norm-comparison/make_payload_src_r2.py
# Copies payload_src_r1.tex (kept byte-frozen as the r1 audit record) to
# payload_src_r2.tex and applies the single review-r1 finding-1 correction
# (unsourced "3.7" -> sourced "3.66", probe_regime_ratios.log value 3.664962,
# proposal-r1.md D8), as asserted byte surgery at exactly 1 site.
# Prints sha1/size of both files; fails loudly on any pin mismatch.
import sys, os, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))

def sha1(b): return hashlib.sha1(b).hexdigest()

src1 = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
assert sha1(src1) == '1b20ffe49e4d9bd07116cc3066ff196449ead44f', sha1(src1)
assert len(src1) == 5988, len(src1)
assert src1.count(b'3.7') == 1, src1.count(b'3.7')
assert src1.count(b'\\(3.7\\) at') == 1
assert b'3.66' not in src1

src2 = src1.replace(b'\\(3.7\\) at', b'\\(3.66\\) at', 1)
assert len(src2) == len(src1) + 1 == 5989
assert src2.count(b'3.7') == 0 and src2.count(b'3.66') == 1
assert src2.count(b'\\(3.66\\) at') == 1
# everything else byte-identical: the surgery site is the only difference
# positive control on replacement-string lengths (justifies the i+11 / i+10 offsets below)
assert len(b'\\(3.7\\) at') == 10 and len(b'\\(3.66\\) at') == 11, 'surgery string length control'
i = src1.index(b'\\(3.7\\) at')
assert src2[:i] == src1[:i] and src2[i + 11:] == src1[i + 10:], 'surgery leaked outside the site'

out = os.path.join(HERE, 'payload_src_r2.tex')
open(out, 'wb').write(src2)
print('r1 src sha1=%s len=5988 (kept byte-frozen for audit)' % sha1(src1))
print('r2 src sha1=%s len=5989 (+1 B: "3.7" -> "3.66" at exactly 1 site, byte %d)' % (sha1(src2), i))
print('surgery context r1:', src1[i - 60:i + 60])
print('surgery context r2:', src2[i - 60:i + 69])
print('MAKE_PAYLOAD_SRC_R2 OK')
