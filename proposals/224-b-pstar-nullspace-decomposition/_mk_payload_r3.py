"""Round-3 surgery: derive payload_src_r3.tex from payload_src_r2.tex byte-safely.

The ONLY change is the review-r2 required revision: payload line-4 clause
  OLD: satisfies all \(81\) residuals identically in \(\theta\)
  NEW: satisfies every residual of the \(P_\ast\) system identically in \(\theta\)
(the unanchored count 81 is removed; no new physics, no new assumptions, no 1+16+64 spelled out).
The r2 payload pin is asserted, the OLD clause must occur exactly once, and the result is verified to
differ from r2 by exactly that one replacement.  This file uses doubled backslashes in bytes literals
so it cannot suffer escape-eating; run once, then superseded.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import payload_kit as pk

R2_SHA = '506b42799630ccea37d32616e5f4db4c03947d4a'
R2_LEN = 3238

OLD = b'satisfies all \\(81\\) residuals identically in \\(\\theta\\)'
NEW = b'satisfies every residual of the \\(P_\\ast\\) system identically in \\(\\theta\\)'

src = open(os.path.join(HERE, 'payload_src_r2.tex'), 'rb').read()
assert hashlib.sha1(src).hexdigest() == R2_SHA, 'r2 payload pin drift: %s' % hashlib.sha1(src).hexdigest()
assert len(src) == R2_LEN, 'r2 payload length drift: %d' % len(src)

assert src.count(OLD) == 1, 'OLD clause count = %d (must be 1)' % src.count(OLD)
assert src.count(NEW) == 0, 'NEW clause already present'

i = src.index(OLD)
out = src[:i] + NEW + src[i + len(OLD):]

# the result must equal r2 with exactly one OLD->NEW replacement, nothing else touched
assert out == src.replace(OLD, NEW, 1), 'replacement disagreement'
assert out.count(NEW) == 1 and out.count(OLD) == 0
assert len(out) - len(src) == len(NEW) - len(OLD), 'length delta mismatch'
# ASCII-only and no CRLF introduced on disk (source stays LF, matching r2)
assert all(c < 128 for c in out), 'non-ascii byte in payload'
assert out.count(b'\r\n') == src.count(b'\r\n') == 0, 'unexpected CRLF in source'

with open(os.path.join(HERE, 'payload_src_r3.tex'), 'wb') as f:
    f.write(out)

# INS = kit-normalised CRLF payload (what the splice actually inserts)
ins = pk.to_crlf_payload(out)
assert ins.startswith(b'\\paragraph{')
assert ins.endswith(b'Problem~B remains open and PROGRAMME CONDITIONAL.\r\n\r\n')

print('r2 payload  sha1 %s  %d B  bare-LF %d' % (R2_SHA, len(src), src.count(b'\n')))
print('r3 payload  sha1 %s  %d B  bare-LF %d' % (pk.sha1(out), len(out), out.count(b'\n')))
print('OLD clause (%d B): %r' % (len(OLD), OLD))
print('NEW clause (%d B): %r' % (len(NEW), NEW))
print('clause delta %+d B' % (len(NEW) - len(OLD)))
print('INS (CRLF)  sha1 %s  %d B  CRLF=%d' % (pk.sha1(ins), len(ins), ins.count(b'\r\n')))
print('MK_PAYLOAD_R3 OK')