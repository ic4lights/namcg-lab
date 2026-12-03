#!/usr/bin/env python3
"""Item 158 r2 read-only probe: backslash tokens present in proposal-r1.md."""
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = r'C:\Users\redgi\Projects\namcg-lab@gpu\proposals\158-a-defect-components-matrix-natural-state'
d = open(HERE + r'\proposal-r1.md', 'rb').read()
BS = b'\\'
print('cite?', d.count(BS + b'cite'), 'backslash total', d.count(BS))
t = d.decode('utf-8')
for m in re.finditer(r'.{0,30}' + re.escape('\\') + r'.{0,30}', t):
    print(repr(m.group(0)))
