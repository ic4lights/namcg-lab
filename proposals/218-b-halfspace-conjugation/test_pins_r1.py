# -*- coding: utf-8 -*-
"""Pin test for proposal 218 round 1: PRE, LF source, CRLF INS, POST, insert-only, BOM/EOL, closer count."""
import hashlib, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
CRLF = bytes([13, 10]); BS = bytes([92])
PINS = {
    'PRE': (os.path.join(ROOT, 'chapters', 'appH-microscopic-proofs.tex'), '30fc1acf7da877a93f1a4fdc0c39f9015a86a272', 1325185),
    'SRC': (os.path.join(HERE, 'payload_src_r1.tex'), '3238addefc1b4069ce12d9ab6dce6b6d2a2a58cc', 8895),
    'POST': (os.path.join(HERE, 'appH-spliced-r1.tex'), 'b88485a5ce66ad554c06a8b445611ac9fd109fb3', 1334098),
}
INS_SHA1, INS_LEN, INS_CRLF = '41b01e1e6c725c3ab500bf9e2098c17b7521d18c', 8913, 17
ANCHOR = (BS + b'paragraph{Nearest published statements and the reduced-action charge mechanism (conditional; not closure).}'
          + CRLF + b'The nearest published analogues compute entanglement')
H217 = BS + b'paragraph{Dirac fields and the reflection of the slice (conditional; not closure).}'
h = lambda b: hashlib.sha1(b).hexdigest()
pinned = lambda d, s, n: h(d) == s and len(d) == n
data = {}
for k, (p, s, n) in PINS.items():
    data[k] = open(p, 'rb').read()
    assert pinned(data[k], s, n), 'FAIL %s pin: %s %d' % (k, h(data[k]), len(data[k]))
    assert not data[k].startswith(bytes([0xEF, 0xBB, 0xBF]))
    print('PASS %-4s sha1 %s  %d B' % (k, s, n))
src = data['SRC']
assert bytes([13]) not in src and all(c >= 32 or c == 10 for c in src)
ins = src.rstrip(b'\n').replace(b'\n', CRLF) + CRLF + CRLF
assert pinned(ins, INS_SHA1, INS_LEN) and ins.count(CRLF) == INS_CRLF and ins.replace(CRLF, b'').count(b'\n') == 0
print('PASS INS  sha1 %s  %d B  CRLF=%d (CRLF-only)' % (INS_SHA1, INS_LEN, INS_CRLF))
pre, post = data['PRE'], data['POST']
j = post.index(ins)
assert post.count(ins) == 1 and post[:j] + post[j + len(ins):] == pre
assert post[j + len(ins):].startswith(ANCHOR) and post.count(ANCHOR) == 1
assert post[:j].endswith(b'Problem~B remains open and PROGRAMME CONDITIONAL.' + CRLF + CRLF)
assert post[max(0, j - 9000):j].count(H217) == 1
print('PASS insert-only; INS directly after the item-217 paragraph, immediately before the unique anchor')
assert not pinned(pre + b' ', *PINS['PRE'][1:]) and not pinned(ins.replace(CRLF, b'\n', 1), INS_SHA1, INS_LEN)
bad = post.replace(ins, ins[:-2], 1)
assert bad[:j] + bad[j + len(ins):] != pre
print('CTRL pin and insert-only checks fire on mutated bytes')
C = b'Problem~B remains open and PROGRAMME CONDITIONAL.'
assert pre.count(C) == 15 and post.count(C) == 16 and (pre + C).count(C) == 16
print('PASS B closer count 15 -> 16; CTRL count fires')
print('ALL PINS VERIFIED')
