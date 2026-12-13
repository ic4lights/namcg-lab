# -*- coding: utf-8 -*-
"""Builds payload_src_r2.tex from payload_src_r1.tex by exactly the three review-r1 edits
(Findings 1, 2, 3); asserts every other byte is unchanged. Backslash built from byte 92."""
import hashlib, os
HERE = os.path.dirname(os.path.abspath(__file__))
BS = bytes([92])
raw1 = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
assert hashlib.sha1(raw1).hexdigest() == 'a116a99239a5647c2dd29e3369b65ccb0b31e0cb'
old11 = (b"The Hilbert--Schmidt fluctuations of the paragraph on quadratic fluctuations carry only this action, "
         b"since there the constant shifts are zero directions that are not Hilbert--Schmidt.\n")
new11 = (b"Modulo constant shifts, which in the paragraph on quadratic fluctuations are zero directions that are "
         b"not Hilbert--Schmidt, the Hilbert--Schmidt fluctuations carry only this action.\n")
old13 = b"Two regularity properties that every element of the class has remove the shift on the full configuration space.\n"
new13 = (b"Two regularity properties that every element of the class has constrain the shift on the full configuration "
         b"space: the first removes " + BS + b"(" + BS + b"mu" + BS + b"), the second the whole shift.\n")
a23 = b"which is of the recorded form and lies in the class.\n"
new23 = a23 + (b"Under the affinity and gauge-covariance properties and the kinetic action, compatibility with finite-rank "
               b"truncation is therefore equivalent to " + BS + b"(" + BS + b"kappa=0" + BS + b").\n")
raw2 = raw1
for o, n in ((old11, new11), (old13, new13), (a23, new23)):
    assert raw2.count(o) == 1, o
    raw2 = raw2.replace(o, n, 1)
# exactly-three-edits check: line-level diff
l1, l2 = raw1.split(b'\n'), raw2.split(b'\n')
assert len(l2) == len(l1) + 1
import difflib
ops = [op for op in difflib.SequenceMatcher(None, l1, l2, autojunk=False).get_opcodes() if op[0] != 'equal']
assert ops == [('replace', 10, 11, 10, 11), ('replace', 12, 13, 12, 13), ('insert', 24, 24, 24, 25)], ops
assert l1[23].endswith(b'lies in the class.') and l2[23] == l1[23]
assert all(b < 128 for b in raw2) and b'\r' not in raw2 and b'\t' not in raw2
for cmd in (b'mu', b'kappa'):
    assert raw2.count(BS + cmd) == raw1.count(BS + cmd) + 1, cmd
# positive control: the backslash count check fires if a backslash were lost
assert (raw2.replace(BS + b'kappa=0', b'kappa=0')).count(BS + b'kappa') != raw1.count(BS + b'kappa') + 1
open(os.path.join(HERE, 'payload_src_r2.tex'), 'wb').write(raw2)
print('SRC r2 sha1 %s  %d B  lines %d  (r1 lines %d); edited lines 11, 13; inserted line 25 after line 24'
      % (hashlib.sha1(raw2).hexdigest(), len(raw2), raw2.count(b'\n'), raw1.count(b'\n')))
print('CTRL backslash-survival count fires on a stripped \\kappa')
