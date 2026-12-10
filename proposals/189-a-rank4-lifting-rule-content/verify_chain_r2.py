# -*- coding: utf-8 -*-
"""Independent re-check of the r2 byte chain (verification, not origination).

Reconstructs POST = PRE with the r2 payload spliced before the unique two-line
anchor by slicing, and compares head/tail bytes, line positions and the CRLF
discipline against the written appH-spliced-r2.tex. ASCII only.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))

ANCHOR = ('\\paragraph{Missing step.}\r\n'
          'An error-controlled identification of the algebraic inclusion generated'
          ).encode('utf-8')

pre = open(os.path.join(ROOT, 'chapters', 'appH-microscopic-proofs.tex'), 'rb').read()
raw = open(os.path.join(HERE, 'payload_src_r2.tex'), 'rb').read()
payload = raw.replace(b'\r\n', b'\n').rstrip(b'\n') + b'\n\n'
payload = payload.replace(b'\n', b'\r\n')
post = open(os.path.join(HERE, 'appH-spliced-r2.tex'), 'rb').read()

assert hashlib.sha1(pre).hexdigest() == '67f191573f057d2c1afaaee581f2d1b93070e0b6'
assert len(pre) == 1154566
assert pre.count(ANCHOR) == 1, 'anchor not unique in PRE'

i = pre.index(ANCHOR)
expect = pre[:i] + payload + pre[i:]
assert expect == post, 'independent slice reconstruction differs from written POST'
assert hashlib.sha1(post).hexdigest() == 'dedfafa15431f8f63c9b01912d898e59d8a4a84a'
assert len(post) == 1158993
assert len(post) - len(pre) == len(payload) == 4427
assert payload.count(b'\r\n') == 23

j = post.index(ANCHOR)
# the payload is spliced BEFORE the anchor: POST = PRE[:i] + payload + PRE[i:],
# so the PRE head (bytes before the anchor) is preserved verbatim at the front of
# POST, the payload sits between, and the tail from the anchor onward is identical.
assert pre[:i] == post[:i], 'head differs'
assert post[i:j] == payload, 'payload not at the splice point'
assert pre[i:] == post[j:], 'tail differs'
assert post[:i].count(b'\n') + 1 == 1571, 'anchor not at PRE line 1571'
assert post[:j].count(b'\n') + 1 == 1594, 'anchor not at POST line 1594'
assert post.count(ANCHOR) == 1 and post.count(payload) == 1

n_lines = post.count(b'\n') + (0 if post.endswith(b'\n') else 1)
assert n_lines == 5933, 'line count changed: %d' % n_lines
assert post.count(b'\n') == post.count(b'\r\n'), 'bare LF present'
assert post.count(b'\r') == post.count(b'\r\n'), 'bare CR present'
assert not post.startswith(b'\xef\xbb\xbf'), 'BOM present'

assert post.count(b'point, its prescription and its transfer identity, and the lifting rule') == 1
assert post.count(b'the prescription of the paragraph on quadratic fluctuations, '
                  b'the transfer identity of that paragraph') == 0

print('CHAIN OK: POST == PRE[:anchor] + INS + PRE[anchor:] (slice reconstruction)')
print('  PRE  sha1 %s  %d B' % (hashlib.sha1(pre).hexdigest(), len(pre)))
print('  INS  sha1 %s  %d B  CRLF %d' % (hashlib.sha1(payload).hexdigest(), len(payload), payload.count(b'\r\n')))
print('  POST sha1 %s  %d B  %d lines' % (hashlib.sha1(post).hexdigest(), len(post), n_lines))
print('  anchor PRE line 1571 -> POST line 1594; payload POST lines 1571-1593')
print('  head/tail byte-identical; CRLF-only; no BOM; corrected sentence once; old fragment absent')
sys.exit(0)