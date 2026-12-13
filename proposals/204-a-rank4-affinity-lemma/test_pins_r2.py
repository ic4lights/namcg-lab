# -*- coding: utf-8 -*-
"""Pin test for proposal 204 round 2: PRE, LF source, CRLF INS, POST, insert-only, BOM/EOL."""
import hashlib, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
CRLF = bytes([13, 10]); BS = bytes([92])
PINS = {
    'PRE': (os.path.join(ROOT, 'chapters', 'appH-microscopic-proofs.tex'),
            'aa4428581812aa9a9b6e1890add03480397f93f7', 1217165),
    'SRC': (os.path.join(HERE, 'payload_src_r2.tex'),
            '3239b01d8aba918d3d4f9a665093f3cf89d537c3', 6637),
    'POST': (os.path.join(HERE, 'appH-spliced-r2.tex'),
             'a109bed8cfac5b23981a67d14e9fbca768553c78', 1223839),
}
INS_SHA1, INS_LEN, INS_CRLF = '029dd5da44a0541c5bde285bfdd8b4127be49230', 6674, 36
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
# review-r1 F1/F2: corrected phrases present once in INS and POST, withdrawn r1 wordings absent; controls fire
POS = [b'the condition ' + BS + b'(T(X)=X' + BS + b') and the kinetic action force the recorded form',
       b'is of the recorded form when it fixes the background and preserves the kinetic action.']
NEGW = [b'the kinetic action alone forces the recorded form',
        b'parameters independent of the configuration is of the recorded form.']
for t in POS:
    assert ins.count(t) == 1 and post.count(t) == 1, 'corrected phrase missing: %r' % t
    assert ins.replace(t, b'', 1).count(t) == 0, 'positive probe vacuous'
for t in NEGW:
    assert ins.count(t) == 0 and post.count(t) == 0, 'withdrawn wording present: %r' % t
    assert (post + t).count(t) == 1, 'negative probe vacuous'
r1 = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
assert all(r1.count(t) == 1 for t in NEGW) and all(r1.count(t) == 0 for t in POS), 'probes do not separate r1 from r2'
print('PASS corrected phrases present (2), withdrawn r1 wordings absent (2); CTRL probes separate r1 from r2')
print('ALL PINS VERIFIED')
