# -*- coding: utf-8 -*-
"""Pin test for proposal 207 r1 (kit-independent re-computation of the splice; hashes of every artifact).
Run from the repo root: python -B proposals/207-b-nonblock-h2-kx-sector-mixture/test_pins_r1.py"""
import hashlib, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
h = lambda b: hashlib.sha1(b).hexdigest()
CRLF, BS = bytes([13, 10]), bytes([92])
fails = 0
def chk(c, m):
    global fails
    fails += (not c); print(('ok   ' if c else 'FAIL ') + m)
pre = open(os.path.join(ROOT, 'chapters', 'appH-microscopic-proofs.tex'), 'rb').read()
chk((h(pre), len(pre)) == ('4ece007146c23cf94897b305ad01dff865b43d6b', 1232462), 'live appH == PRE pin 4ece0071 / 1,232,462 B')
src = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
chk((h(src), len(src)) == ('52ecff1991050e0a3832ee143ea86b1a0d7ffcd7', 6168), 'payload_src_r1.tex pin 52ecff19 / 6,168 B (pure LF: %s)' % (b'\r' not in src))
ins = src.rstrip(b'\n').replace(b'\n', CRLF) + CRLF + CRLF
chk((h(ins), len(ins), ins.count(CRLF)) == ('993c298bc02de766c5ce90f7d89973e3a2df16d1', 6218, 49), 'INS (independent CRLF form) pin 993c298b / 6,218 B / 49 CRLF')
anchor = BS + b'paragraph{Nearest published statements and the reduced-action charge mechanism (conditional; not closure).}' + CRLF
chk(pre.count(anchor) == 1, 'anchor heading line occurs once in PRE')
i = pre.index(anchor)
post = pre[:i] + ins + pre[i:]
chk((h(post), len(post)) == ('b3644a02936281f291a0c3fc5f34def93d48c5f8', 1238680), 'POST by slicing pin b3644a02 / 1,238,680 B')
sp_ = open(os.path.join(HERE, 'appH-spliced-r1.tex'), 'rb').read()
chk(sp_ == post, 'appH-spliced-r1.tex == independent slice')
chk(post.count(b'\n') == post.count(CRLF), 'POST has no bare LF')
c = b'Problem~B remains open and PROGRAMME CONDITIONAL.'
chk((pre.count(c), post.count(c)) == (10, 11), 'B closer 10 -> 11')
bad = ins.replace(BS + b'mathsf', b'mathsf', 1)
chk(h(bad) != h(ins), 'CTRL: one removed backslash changes the INS hash (pin has teeth)')
for f in sorted(os.listdir(HERE)):
    if f.endswith(('.py', '.tex', '.txt')) and not f.startswith('appH-spliced'):
        b = open(os.path.join(HERE, f), 'rb').read()
        print('     %-32s sha1 %s %7d B' % (f, h(b), len(b)))
for f, tok in (('verify207_r1-output.txt', 'VERIFY207 PASS'), ('fd207_r1-output.txt', 'FD207 PASS'),
               ('make207_r1-output.txt', 'MAKE207 PASS'), ('cert207_r1-output.txt', 'CERT207 post PASS'),
               ('baseline207_r1-output.txt', 'CERT207 pre PASS')):
    p = os.path.join(HERE, f)
    chk(os.path.exists(p) and tok in open(p, encoding='utf-8', errors='replace').read(), '%s contains %r' % (f, tok))
print('TESTPINS207 %s (fails=%d)' % ('PASS' if fails == 0 else 'FAIL', fails))
