# -*- coding: utf-8 -*-
"""Pin test for proposal 206 round 2: PRE, LF source, CRLF INS, POST, insert-only, BOM/EOL."""
import hashlib, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
CRLF = bytes([13, 10]); BS = bytes([92])
PINS = {
    'PRE': (os.path.join(ROOT, 'chapters', 'appH-microscopic-proofs.tex'),
            '4d65cdfa1000ea3c888b2863c7e5e9cd53739d12', 1224169),
    'SRC': (os.path.join(HERE, 'payload_src_r2.tex'),
            'aaf164c044dfe0b7f61ce538eb9fb1253b45965c', 8243),
    'POST': (os.path.join(HERE, 'appH-spliced-r2.tex'),
             '4ece007146c23cf94897b305ad01dff865b43d6b', 1232462),
    'SRC1': (os.path.join(HERE, 'payload_src_r1.tex'),
             '99b021e158c0eed43f45358e2b508bb76fa39d20', 7972),
}
INS_SHA1, INS_LEN, INS_CRLF = '51b44e007b1089e7db046520452f72cc7389c286', 8293, 49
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
# closer count 24 -> 25 and the inserted block sits right after the item-204 closer
C = b'and close nothing in Problem~A.'
assert pre.count(C) == 24 and post.count(C) == 25, (pre.count(C), post.count(C))
prev = post[:j]
assert prev.endswith(b'derive the dictionary assumption, and close nothing in Problem~A.' + CRLF + CRLF)
assert prev[-3000:].count(b'treat other configuration-dependent transformations') == 1, 'not right after the item-204 paragraph'
assert (pre + C).count(C) == 25, 'closer count control vacuous'
print('PASS closer count 24 -> 25; INS follows the item-204 paragraph and its blank line; CTRL count fires')
# r2 clauses present once in POST; withdrawn r1 wordings absent from POST (they are in SRC1)
NEW = [rb'The elements of the class whose \(U\) maps \(\mathcal D_0\) onto itself have both properties, with',
       rb"For \(s\neq0\) and \(\delta\neq0\) the map \(T'_s\) is affine only for linear \(g\), \(g(x)=\gamma x\), and then for \(\gamma\neq0\) its linear part",
       rb'\mathsf f\mapsto\mathsf f+s\gamma\langle u,\mathsf f_2u\rangle\delta',
       rb'taking the same operator in labels \(2\) and \(0\), and then in labels \(2\) and \(1\), shows that',
       rb'also for antiunitary \(U\), because each trace \(\operatorname{Tr}(\mathsf C_p\mathsf C_q)\) of a product of anti-Hermitian operators is real.']
OLD = [rb'The elements of the class that fix \(X\) have both properties',
       rb'is affine only for linear \(g\), and then its linear part',
       rb'the choices \(\mathsf b_2=\mathsf b_0\)']
for w in NEW:
    assert BS + b'(' in w or BS + b'mathsf' in w
    assert pre.count(w) == 0 and post.count(w) == 1 and ins.count(w) == 1, w
    assert post.replace(w, b'', 1).count(w) == 0  # CTRL: removal makes the probe fire
for w in OLD:
    assert data['SRC1'].count(w) == 1, 'probe without teeth: %r' % w   # CTRL: fires on r1
    assert post.count(w) == 0 and pre.count(w) == 0, 'withdrawn wording present: %r' % w
    assert (post + w).count(w) == 1  # CTRL: injection makes the absence check fire
print('PASS r2 clauses present once (%d); withdrawn r1 wordings absent (%d); CTRLs fire' % (len(NEW), len(OLD)))
print('ALL PINS VERIFIED')
