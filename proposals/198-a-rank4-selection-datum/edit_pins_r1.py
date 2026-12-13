# -*- coding: utf-8 -*-
"""Add the sector23-s4 pin and fix the quartic-structure pin in test_pins_r1.py
and make198_r1.py (file-based to avoid heredoc backslash collapse).
Run:  python -X utf8 proposals/198-a-rank4-selection-datum/edit_pins_r1.py
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

PIN_BLOCK = (
    "    (BS + b'frac{w_2w_3}{2g_{' + BS + b'mathrm{YM}}^2}'\n"
    "     + BS + b'operatorname{Tr}(' + BS + b'mathsf k_{23}^{(2)}'\n"
    "     + BS + b'mathsf k_{23}^{(2)}' + b')', 'sector23-s4'),\n"
)

# --- test_pins_r1.py: insert the new pin after the sector23-defect line ---
p = 'proposals/198-a-rank4-selection-datum/test_pins_r1.py'
s = open(p, 'rb').read().decode('utf-8')
anchor = "     + BS + b'mathsf k_{' + BS + b'mu' + BS + b'nu}^{(2)}'\n"
# the sector23-defect pin ends with a line starting "     + BS + b'frac12'"
anchor2 = "    (BS + b'frac12' + BS + b'operatorname{Tr}(' + BS + b'Delta' + BS + b'Delta)',\n     'sector23-defect'),\n"
assert s.count(anchor2) == 1, 'sector23-defect anchor not found'
s = s.replace(anchor2, anchor2 + PIN_BLOCK)
open(p, 'wb').write(s.encode('utf-8'))
print('test_pins_r1.py: sector23-s4 pin added')

# --- make198_r1.py: fix quartic-structure pin + add sector23-s4 ---
p = 'proposals/198-a-rank4-selection-datum/make198_r1.py'
s = open(p, 'rb').read().decode('utf-8')
old_qs = "(b'is exact, so the action is a polynomial of degree four', 'quartic-structure'),"
new_qs = "(b'so the action is a polynomial of degree four', 'quartic-structure'),"
assert s.count(old_qs) == 1, 'quartic-structure pin not found in make'
s = s.replace(old_qs, new_qs)

# insert the sector23-s4 pin after the sector23-defect pin block
anchor3 = ("    (BS + b'frac12' + BS + b'operatorname{Tr}(' + BS + b'Delta' + BS + b'Delta)',\n"
           "     'sector23-defect'),\n")
assert s.count(anchor3) == 1, 'sector23-defect pin not found in make'
s = s.replace(anchor3, anchor3 + PIN_BLOCK)
open(p, 'wb').write(s.encode('utf-8'))
print('make198_r1.py: quartic-structure fixed, sector23-s4 pin added')