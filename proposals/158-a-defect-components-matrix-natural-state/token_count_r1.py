#!/usr/bin/env python3
"""Item 158 r1 token/inline audit: pure delimiter scan, NO regex (a check, not a proof).

Run: python -I token_count_r1.py [payloadfile]   (default payload_src_r1.tex)
"""
import hashlib
import sys

MAX = 53
path = sys.argv[1] if len(sys.argv) > 1 else 'payload_src_r1.tex'
src = open(path, 'rb').read()
print('file %s sha1 %s bytes %d' % (path, hashlib.sha1(src).hexdigest(), len(src)))
print('CR? %s BOM? %s nonascii %s' % (b'\r' in src, src.startswith(b'\xef\xbb\xbf'),
                                      any(c > 127 for c in src)))


def scan_inline(data):
    """Delimiter scan for \\( ... \\) bodies; returns (opens, closes, bodies)."""
    bodies, pos, opens, closes = [], 0, 0, 0
    while True:
        i = data.find(b'\\(', pos)
        if i < 0:
            break
        opens += 1
        j = data.find(b'\\)', i + 2)
        if j < 0:
            break
        closes += 1
        bodies.append(data[i + 2:j])
        pos = j + 2
    return opens, closes, bodies


opens, closes, bodies = scan_inline(src)
mx = 0
mxs = b''
for bdy in bodies:
    if len(bdy) > mx:
        mx, mxs = len(bdy), bdy
    if len(bdy) > MAX:
        print('LONG %d %s' % (len(bdy), bdy))
print('inline opens %d closes %d count %d maxinline %d <=%d %s' %
      (opens, closes, len(bodies), mx, MAX, mx <= MAX))
print('longest body %s' % mxs.decode('latin-1'))
# inline math must not wrap across lines: per-LF-line paren balance
badlines = [n + 1 for n, ln in enumerate(src.split(b'\n')) if ln.count(b'\\(') != ln.count(b'\\)')]
print('inline-split lines %s' % badlines)
print('closer occurrences', src.count(b'do not close Problem~A.'))
print('ref/cite/label/eqref', sum(src.count(t) for t in
      (b'\\ref{', b'\\eqref{', b'\\cite', b'\\label{', b'\\autoref{', b'\\cref{')))
for tok in (b'\\psi', b'\\widehat', b'\\sigma', b'\\nu', b'\\lambda', b'\\Sigma', b'\\theta',
            b'\\eta', b'\\bar', b'\\pm', b'\\in', b'\\ne', b'\\to', b'\\mathrm', b'\\infty'):
    n, c = 0, 0
    while True:
        i = src.find(tok, c)
        if i < 0:
            break
        if not (i + len(tok) < len(src) and src[i + len(tok):i + len(tok) + 1].isalpha()):
            n += 1
        c = i + 1
    print('token %-10s = %d' % (tok.decode('latin-1'), n))
for pat in (b'W#', b'W\\#', b'CWC', b'even in sigma', b'even in \\sigma', b'theta even in sigma',
            b'Status:', b'Priority:', b'Completion:', b'CRITICAL PATH', b'PROGRAMME CONDITIONAL'):
    if pat in src:
        print('FORBIDDEN PRESENT', pat)
print('forbidden scan done')
print('trailing-ws', any(ln.endswith(b' ') or ln.endswith(b'\t') for ln in src.split(b'\n')))
print('display-bal', src.count(b'\\[') == src.count(b'\\]'))
print('brace-bal', src.count(b'{') - src.count(b'\\{') == src.count(b'}') - src.count(b'\\}'))
print('para-start', src.startswith(b'\\paragraph{'))
