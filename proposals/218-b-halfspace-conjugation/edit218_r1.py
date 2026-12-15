# -*- coding: utf-8 -*-
"""Wording edits to payload_src_r1.tex (draft -> submitted r1). '@' stands for a TeX backslash; bytes([92]) only.
Each edit must match exactly once. Run once; a second run fails by design (old strings gone)."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
BS = bytes([92])
T = lambda s: s.encode('ascii').replace(b'@', BS)
P = os.path.join(HERE, 'payload_src_r1.tex')
s = open(P, 'rb').read()
EDITS = [
    (r'If such a map, composed with a rotation of the matrix index, fixes the background,',
     r'If such a map, composed with an orthogonal map of the matrix index, fixes the background,'),
    (r'positive semidefinite for all @(@theta_1,@theta_2@) (exact).',
     r'positive semidefinite for all nonzero @(@theta_1,@theta_2@) and tangential momenta (exact).'),
    (r'The scalar and ghost sectors carry no index of the block, and the three pairings agree on them. So at constant @(@bar@Theta@) each sector satisfies with @(P_@ast@) the positivity of~@cite{OsterwalderSchrader1973} at the level of its two-point function, on the gauge-invariant probes in the connection sector.',
     r'The scalar and ghost fields carry no index of the block, and the three pairings agree on them; the reflected form of a transverse scalar is positive. So at constant @(@bar@Theta@) the scalar, Dirac and connection sectors satisfy with @(P_@ast@) the positivity of~@cite{OsterwalderSchrader1973} at the level of their two-point functions, on the gauge-invariant probes in the connection sector.'),
    (r'is that reduced density matrix in the scalar and ghost sectors and on the background, and it has',
     r'is that reduced density matrix in the scalar and ghost sectors and on the background of the bosonic sectors, and it has'),
    (r'Along the other directions of the connection sector the statements made there with @(P@) concern a different object;',
     r'Along the other directions of the connection sector, statements made with @(P@) concern a different object;'),
]
for old, new in EDITS:
    o, n = T(old), T(new)
    assert s.count(o) == 1, ('edit anchor not unique/absent', old[:50])
    s = s.replace(o, n)
open(P, 'wb').write(s)
print('EDIT218 applied %d edits; source now %d B' % (len(EDITS), len(s)))
