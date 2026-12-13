# -*- coding: utf-8 -*-
"""Payload restructure for proposal 198 r1 (right-margin discipline):
the kit max_inline guard (90 bytes) rejects three inline formulas:
  R1 the commutator expansion (107 B)  -> split into two shorter inlines;
  R2 the (2,3)-sector S_4 reduction (93 B)  -> display;
  R3 the (2,3)-sector quartic defect (140 B) -> display.
Byte surgery on payload_src_r1.tex (LF), raw strings so no escape is involved.
Run:  python -X utf8 proposals/198-a-rank4-selection-datum/edit_payload2_r1.py
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')
p = 'proposals/198-a-rank4-selection-datum/payload_src_r1.tex'
s = open(p, 'rb').read().decode('utf-8')

R1_old = r'''the commutator \(\mathsf K_{\mu\nu}=[X_\mu,X_\nu]=\bar{\mathsf K}_{\mu\nu}+\mathsf k_{\mu\nu}^{(1)}+\mathsf k_{\mu\nu}^{(2)}\) is exact, so'''
R1_new = r'''the commutator \(\mathsf K_{\mu\nu}=[X_\mu,X_\nu]\) decomposes exactly as \(\bar{\mathsf K}_{\mu\nu}+\mathsf k_{\mu\nu}^{(1)}+\mathsf k_{\mu\nu}^{(2)}\), so'''

R2_old = r'''and \(S_4\) reduces to \(-\frac{w_2w_3}{2g_{\mathrm{YM}}^2}\operatorname{Tr}(\mathsf k_{23}^{(2)}\mathsf k_{23}^{(2)})\).'''
R2_new = r'''and \(S_4\) reduces to
\[
-\frac{w_2w_3}{2g_{\mathrm{YM}}^2}\operatorname{Tr}(\mathsf k_{23}^{(2)}\mathsf k_{23}^{(2)}).
\]'''

R3_old = r'''which in the \((2,3)\) sector is \(-\frac{w_2w_3}{g_{\mathrm{YM}}^2}\bigl[\operatorname{Tr}(\varphi\,\mathsf k_{23}^{(2)}\,\Delta)+\frac12\operatorname{Tr}(\Delta\Delta)\bigr]\).'''
R3_new = r'''which in the \((2,3)\) sector is
\[
-\frac{w_2w_3}{g_{\mathrm{YM}}^2}\bigl[\operatorname{Tr}(\varphi\,\mathsf k_{23}^{(2)}\,\Delta)+\frac12\operatorname{Tr}(\Delta\Delta)\bigr].
\]'''

for old, new, tag in [(R1_old, R1_new, 'R1'), (R2_old, R2_new, 'R2'), (R3_old, R3_new, 'R3')]:
    assert s.count(old) == 1, '%s: old string not found exactly once' % tag
    s = s.replace(old, new)
    print('%s applied' % tag)

open(p, 'wb').write(s.encode('utf-8'))
b = s.encode('utf-8')
print('payload now %d bytes, %d newlines' % (len(b), b.count(b'\n')))

# post-check: no inline math body over 90 bytes remains
import re
pat = re.compile(r'\\\((.*?)\\\)', re.S)
longs = [(len(m), m) for m in pat.findall(s) if len(m) > 90]
print('inline bodies over 90 bytes:', len(longs))
for n, m in longs:
    print('  LONG (%d): %r' % (n, m[:80]))
# display balance
print('display balance: \\[ =', s.count('\\['), ' \\] =', s.count('\\]'))