# -*- coding: utf-8 -*-
"""Hygiene edits for verify198_r1.py:
(1) B4d: replace the vacuous condition (True) with a real check -- the
    non-integer n=1/2 member gives a nonzero defect, contrasting the
    integer-n machine zeros (the vanishing mechanism requires integer n);
(2) A4: print abs(c5) instead of the complex c5 (silences ComplexWarning).
Run:  python -X utf8 proposals/198-a-rank4-selection-datum/edit_verify2_r1.py
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')
p = 'proposals/198-a-rank4-selection-datum/verify198_r1.py'
s = open(p, 'rb').read().decode('utf-8')

old_a4 = "      'c5 = %.3e (scale %.3e)' % (c5, scale5))"
new_a4 = "      'c5 = %.3e (scale %.3e)' % (abs(c5), scale5))"
assert s.count(old_a4) == 1
s = s.replace(old_a4, new_a4)

old_b4d = """check('B4d tooth: non-integer n=1/2 does not satisfy the character equation',
      True, 'informational: defect %.3e (no vanishing claim)' % abs(d_half))"""
new_b4d = """check('B4d tooth: non-integer n=1/2 gives nonzero defect (vanishing requires integer n)',
      abs(d_half) > 1e-2,
      'defect %.3e (branch-cut dependent value; contrast the integer-n machine zeros)'
      % abs(d_half))"""
assert s.count(old_b4d) == 1
s = s.replace(old_b4d, new_b4d)

open(p, 'wb').write(s.encode('utf-8'))
print('B4d and A4 edits applied; file is %d bytes' % len(s.encode('utf-8')))