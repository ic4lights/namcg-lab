# -*- coding: utf-8 -*-
"""Pin test for proposal 212 round 1: PRE, LF source, CRLF INS, POST, insert-only, BOM/EOL."""
import hashlib, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
CRLF = bytes([13, 10]); BS = bytes([92])
PINS = {
    'PRE': (os.path.join(ROOT, 'chapters', 'appH-microscopic-proofs.tex'),
            'e79fa4bbed6fdabc0f58a9c15d5349bc021d5146', 1274533),
    'SRC': (os.path.join(HERE, 'payload_src_r1.tex'),
            '838957804b9250266e3cb64136704be13ca72e82', 7767),
    'POST': (os.path.join(HERE, 'appH-spliced-r1.tex'),
             'c7f47afc50fa33a51baa30b05946369be7ca055f', 1282331),
}
INS_SHA1, INS_LEN, INS_CRLF = '42ac0975507ca4e70fd9c61e1763cf842095738c', 7798, 30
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
assert not pinned(pre + b' ', PINS['PRE'][1], PINS['PRE'][2]), 'PRE pin vacuous'
assert not pinned(ins.replace(CRLF, b'\n', 1), INS_SHA1, INS_LEN), 'INS pin vacuous'
bad = post.replace(ins, ins[:-2], 1)
assert bad[:j] + bad[j + len(ins):] != pre, 'insert-only check vacuous'
print('CTRL pin and insert-only checks fire on mutated bytes')
C = b'and close nothing in Problem~A.'
assert pre.count(C) == 28 and post.count(C) == 29, (pre.count(C), post.count(C))
prev = post[:j]
assert prev.endswith(b'derive the dictionary assumption, and close nothing in Problem~A.' + CRLF + CRLF)
assert prev[-4000:].count(b'They do not derive the continuity, the compatibility with finite-rank truncation') == 1, 'not right after the item-210 paragraph'
assert (pre + C).count(C) == 29, 'closer count control vacuous'
print('PASS closer count 28 -> 29; INS follows the item-210 paragraph and its blank line; CTRL count fires')
print('ALL PINS VERIFIED')
