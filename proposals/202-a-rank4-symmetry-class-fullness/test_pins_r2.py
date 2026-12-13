# -*- coding: utf-8 -*-
"""Pin test for proposal 202 round 2: PRE, LF source, CRLF INS, POST, insert-only, BOM/EOL."""
import hashlib, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
CRLF = bytes([13, 10]); BS = bytes([92])
PINS = {
    'PRE': (os.path.join(ROOT, 'chapters', 'appH-microscopic-proofs.tex'),
            '1ef012cd604c93d2ace131e1ed60128f3cc11e93', 1210202),
    'SRC': (os.path.join(HERE, 'payload_src_r2.tex'),
            'f4449fbc7c1e539df379c62ac6b71d855c670444', 2129),
    'POST': (os.path.join(HERE, 'appH-spliced-r2.tex'),
             '6a4d48aff7348091e7a65ffe78fa9bcea3193837', 1212364),
}
INS_SHA1, INS_LEN, INS_CRLF = 'ebf7841b47f976e4cf5b74f72c3165d864202427', 2162, 32
ANCHOR = (BS + b'paragraph{Missing step.}' + CRLF
          + b'An error-controlled identification of the algebraic inclusion generated')
def h(b): return hashlib.sha1(b).hexdigest()
def pinned(data, sha, n): return h(data) == sha and len(data) == n
data = {}
for k, (p, sha, n) in PINS.items():
    data[k] = open(p, 'rb').read()
    assert pinned(data[k], sha, n), 'FAIL %s pin: %s %d' % (k, h(data[k]), len(data[k]))
    assert not data[k].startswith(bytes([0xEF, 0xBB, 0xBF])), 'BOM in ' + k
    print('PASS %-4s sha1 %s  %d B' % (k, sha, n))
src = data['SRC']
assert CRLF not in src and bytes([13]) not in src, 'source is not pure LF'
ins = src.rstrip(b'\n').replace(b'\n', CRLF) + CRLF + CRLF
assert pinned(ins, INS_SHA1, INS_LEN) and ins.count(CRLF) == INS_CRLF
assert ins.replace(CRLF, b'').count(b'\n') == 0 and ins.replace(CRLF, b'').count(bytes([13])) == 0
print('PASS INS  sha1 %s  %d B  CRLF=%d (CRLF-only)' % (INS_SHA1, INS_LEN, INS_CRLF))
pre, post = data['PRE'], data['POST']
j = post.index(ins)
assert post.count(ins) == 1 and post[:j] + post[j + len(ins):] == pre, 'not insert-only'
assert post[j + len(ins):].startswith(ANCHOR) and post.count(ANCHOR) == 1
print('PASS insert-only: POST minus INS == PRE; INS immediately precedes the unique anchor')
# controls: each pin check must fire on mutated bytes
assert not pinned(pre + b' ', PINS['PRE'][1], PINS['PRE'][2]), 'PRE pin vacuous'
assert not pinned(ins.replace(CRLF, b'\n', 1), INS_SHA1, INS_LEN), 'INS pin vacuous'
bad = post.replace(ins, ins[:-2], 1)
assert bad[:j] + bad[j + len(ins):] != pre, 'insert-only check vacuous'
print('CTRL pin and insert-only checks fire on mutated bytes')
print('ALL PINS VERIFIED')
