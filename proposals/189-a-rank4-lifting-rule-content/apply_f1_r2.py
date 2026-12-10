# -*- coding: utf-8 -*-
"""Apply gatekeeper finding F1 (review-r1.md) to the item-189 r1 payload source.

Reads payload_src_r1.tex, replaces the single misattributing fragment on line 2
(the keep-list sentence) with the corrected fragment given verbatim in the
review's Corrected snippet section, and writes payload_src_r2.tex in the same
on-disk form (pure LF, no trailing newline). Nothing else changes; the r1 file
is not written. ASCII only.

Old fragment (line 2):
  ..., the charge K_0 of the paragraph on the charge K_0 at the operator
  bivector of the rank-4 point, the prescription of the paragraph on quadratic
  fluctuations, the transfer identity of that paragraph, and the lifting rule
  and the surviving datum of the paragraph on the modular comparison.

New fragment (line 2):
  ..., the charge K_0 of the paragraph on the charge K_0 at the operator
  bivector of the rank-4 point, its prescription and its transfer identity,
  and the lifting rule and the surviving datum of the paragraph on the
  modular comparison.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

OLD = (b'point, the prescription of the paragraph on quadratic fluctuations, '
       b'the transfer identity of that paragraph, and the lifting rule')
NEW = (b'point, its prescription and its transfer identity, '
       b'and the lifting rule')

R1_SHA1 = '2f640af3c130c065775a4cc53da782f0c7c49b4a'
R1_LEN = 4460


def main():
    src = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
    assert hashlib.sha1(src).hexdigest() == R1_SHA1, 'r1 source pin mismatch'
    assert len(src) == R1_LEN, 'r1 source length mismatch'
    assert src.count(OLD) == 1, 'old fragment occurs %d times (must be exactly once)' % src.count(OLD)
    out = src.replace(OLD, NEW, 1)
    assert len(out) == R1_LEN - len(OLD) + len(NEW), 'byte accounting failed'
    assert b'\r' not in out, 'output is not pure LF'
    assert not out.endswith(b'\n'), 'output must not end with a newline (same form as r1)'
    assert out.count(b'its prescription and its transfer identity') == 1
    assert out.count(b'the prescription of the paragraph on quadratic fluctuations') == 0
    dst = os.path.join(HERE, 'payload_src_r2.tex')
    with open(dst, 'wb') as fh:
        fh.write(out)
    print('payload_src_r2.tex  sha1 %s  %d B  (r1 %d B - %d + %d)'
          % (hashlib.sha1(out).hexdigest(), len(out), R1_LEN, len(OLD), len(NEW)))
    return 0


if __name__ == '__main__':
    sys.exit(main())