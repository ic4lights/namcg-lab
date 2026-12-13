# -*- coding: utf-8 -*-
"""One-line payload edit for proposal 198 r1: narrow the discrimination
sentence from a general reading ("discriminates lifted from non-lifted
members") to the recorded item-195 pattern ("preserved by the lifted family
and broken by the recorded witnesses"), matching the closer, which disclaims
the general non-lifted breaking.  Byte surgery on payload_src_r1.tex (LF).
Run:  python -X utf8 proposals/198-a-rank4-selection-datum/edit_payload_r1.py
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')
p = 'proposals/198-a-rank4-selection-datum/payload_src_r1.tex'
s = open(p, 'rb').read().decode('utf-8')

old = (r"The defect vanishes identically when \(\varphi\) satisfies the cocycle equation, "
       r"hence for every lifted character, and a finite-grid computation gives nonzero values "
       r"for the recorded witnesses \(\varphi=e^{\mathrm is\operatorname{Im}\mathsf q}\) and "
       r"\(\varphi=e^{\mathrm is\tanh(\operatorname{Im}\mathsf q)}\), so the fourth-order term "
       r"also discriminates lifted from non-lifted members.")
new = (r"The defect vanishes identically when \(\varphi\) satisfies the cocycle equation, "
       r"hence for every lifted character, and a finite-grid computation of the defect "
       r"functional gives nonzero values for the recorded witnesses "
       r"\(\varphi=e^{\mathrm is\operatorname{Im}\mathsf q}\) and "
       r"\(\varphi=e^{\mathrm is\tanh(\operatorname{Im}\mathsf q)}\) for explicit Hermitian "
       r"Hilbert--Schmidt fluctuations in the \((2,3)\) sector, so the fourth-order term, "
       r"like the cubic term, is preserved by the lifted family and broken by the recorded "
       r"witnesses.")

assert s.count(old) == 1, 'old sentence not found exactly once'
s = s.replace(old, new)
open(p, 'wb').write(s.encode('utf-8'))
print('payload line 15 replaced; file is %d bytes, %d lines' % (len(s.encode('utf-8')), s.count('\n')))