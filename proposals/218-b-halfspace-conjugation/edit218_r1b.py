# -*- coding: utf-8 -*-
"""Second wording pass on payload_src_r1.tex (normalisation-free eigenvalue statement; symbol wording).
'@' stands for a TeX backslash; bytes([92]) only. Each edit must match exactly once; a second run fails by design."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
BS = bytes([92])
T = lambda s: s.encode('ascii').replace(b'@', BS)
P = os.path.join(HERE, 'payload_src_r1.tex')
s = open(P, 'rb').read()
EDITS = [
    (r'That coefficient is Hermitian with eigenvalues @(0@) and @(1/|@theta_1|@), each twice, so the form is positive semidefinite',
     r'That coefficient is Hermitian with the eigenvalue @(0@) twice and one positive eigenvalue twice, so the form is positive semidefinite'),
    (r'The operator at @(@alpha=1@), @(@tfrac12|p|_G^2@) times the identity of the index, is invariant under all three,',
     r'The operator at @(@alpha=1@), with symbol @(@tfrac12|p|_G^2@) times the identity of the index, is invariant under all three,'),
]
for old, new in EDITS:
    o, n = T(old), T(new)
    assert s.count(o) == 1, ('edit anchor not unique/absent', old[:50])
    s = s.replace(o, n)
open(P, 'wb').write(s)
print('EDIT218b applied %d edits; source now %d B' % (len(EDITS), len(s)))
