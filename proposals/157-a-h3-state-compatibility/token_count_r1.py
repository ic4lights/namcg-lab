#!/usr/bin/env python3
"""Item 157 r1 token/inline audit (kit-equivalent counts; a check, not a proof)."""
import re
import sys
src = open('payload_src_r1.tex', 'rb').read()
print('bytes %d CR? %s BOM? %s nonascii %s' %
      (len(src), b'\r' in src, src.startswith(b'\xef\xbb\xbf'), any(c > 127 for c in src)))
for tok in ('\\theta', '\\sigma', '\\eta', '\\rho', '\\Sigma', '\\eta(k)', 'U_0', '\\mathrm', '\\ne'):
    print('token %-10s = %d' % (tok, len(re.findall(re.escape(tok.encode()) + rb'(?![A-Za-z])', src))))
mx = 0
bodies = re.findall(rb'\\\((.*?)\\\)', src, re.S)
for m in bodies:
    if len(m) > 61:
        print('LONG', len(m), m)
    mx = max(mx, len(m))
print('inline opens %d closes %d count %d maxinline %d' %
      (src.count(b'\\('), src.count(b'\\)'), len(bodies), mx))
print('MAXINLINE-OK', mx <= 61)
print('closer occurrences', src.count(b'do not close Problem~A.'))
print('ref/cite/label', len(re.findall(rb'\\(?:ref|cite|label|eqref)\{', src)))
bad = []
for p in (b'W\\#', b'W#', b'CWC', b'even in \\sigma', b'theta even in sigma',
          b'Status:', b'Priority:', b'Completion:', b'CRITICAL PATH', b'PROGRAMME CONDITIONAL'):
    if p in src:
        bad.append(p)
print('forbidden-present', bad)
print('trailing-ws', any(re.search(rb'[ \t]\n', ln + b'\n') for ln in src.split(b'\n')))
print('display-bal', src.count(b'\\[') == src.count(b'\\]'))
print('brace-bal', src.count(b'{') - src.count(b'\\{') == src.count(b'}') - src.count(b'\\}'))
