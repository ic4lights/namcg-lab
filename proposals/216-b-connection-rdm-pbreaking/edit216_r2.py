# -*- coding: utf-8 -*-
"""Byte-level r1 -> r2 edit of the proposal-216 payload source (review-r1 M1+m2, M2+m3, m1, and two downstream
consistency edits D1, D2 required by the corrected locality assumption).
'@' stands for a TeX backslash; it is converted with bytes([92]) only.  payload_src_r1.tex contains no '@'.
Every replacement is exactly-once; control bytes and per-command backslash counts are asserted before/after.
Run: python proposals/216-b-connection-rdm-pbreaking/edit216_r2.py
"""
import hashlib, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
BS = bytes([92])
T = lambda s: s.encode('ascii').replace(b'@', BS)
r1 = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
assert hashlib.sha1(r1).hexdigest() == 'e76f080b651b06f93272125234941118a1c96fca' and len(r1) == 8216
assert b'@' not in r1 and b'\r' not in r1

EDITS = [
 ('M1+m2',
  'Assume that the expansion of @(@ell_n[@epsilon@,c_{--}]@) in the proper-time limit @(s@) is a sum of terms '
  '@(s^{(d-2)/2}@) times integrals over @(@Sigma@) of monomials of total dimension @(d@) in the jets at @(@Sigma@) '
  'of @(c@) and of the background, a derivative and a connection counting one and an endomorphism two; this is a '
  'locality assumption of the same kind as the second hypothesis of the preceding paragraph.',
  'Assume that the part of @(@ell_n[@epsilon@,c_{--}]-n@,@ell_1[@epsilon@,c_{--}]@) that does not stay bounded as '
  'the proper-time limit @(s@to0@) is a sum of terms @(s^{(d-2)/2}@) for @(d<2@) and a term in @(@ln s@) for '
  '@(d=2@), each times an integral over @(@Sigma@) of monomials of total dimension @(d@) in the jets at @(@Sigma@) '
  'of @(c@) and of the background, a derivative and a connection counting one and an endomorphism two; this is a '
  'locality assumption analogous to the second hypothesis of the preceding paragraph, here for coefficients that '
  'jump across the slice.'),
 ('D1',
  'The difference therefore has no term of order @(@LUV^2@) and no logarithmic term:',
  'The combination @(@ell_n[@epsilon@,c_{--}]-n@,@ell_1[@epsilon@,c_{--}]@) therefore has no term of order '
  '@(@LUV^2@) and no logarithmic term:'),
 ('D2',
  'the first-order data of @(@rho_D@) at these two orders',
  "the first-order R@'enyi data of @(@rho_D@) at these two orders"),
 ('M2+m3',
  'Along these directions the first of the two hypotheses of the preceding paragraph is therefore derived, at every '
  'order in the cutoff, and with the second, which is unchanged, every value of the first-order logarithmic '
  'functionals of the preceding paragraph is the first-order logarithmic response of the replica partition '
  'function of @(@rho_D@) itself along a rotation-invariant direction.',
  'Along these directions the first of the two hypotheses of the preceding paragraph is therefore derived for the '
  'bosonic sectors, at every order in the cutoff, and with the second, which is unchanged, every value of the '
  'first-order logarithmic functionals of the preceding paragraph at @(n_D=0@), and of their bosonic part for '
  '@(n_D>0@), is the first-order logarithmic response along a rotation-invariant direction of the replicas built '
  'on the doubled data of @(@rho_D@).'),
 ('m1',
  'This extends the reduction of the paragraph on Dirichlet-to-Neumann data, there at order @(@LUV^2@) about '
  'constant @(@bar@Theta@), to radial block backgrounds and to every order in the cutoff.',
  'This extends the reduction of the paragraph on Dirichlet-to-Neumann data from the constant block @(@bar@Theta@) '
  'to radial block backgrounds.'),
]

def cmdcounts(b):
    return {m: n for m, n in ((m, len(re.findall(re.escape(BS) + re.escape(m) + rb'(?![A-Za-z])', b)))
                              for m in set(re.findall(re.escape(BS) + rb'([A-Za-z]+)', b)))}

def ctrl_ok(b):
    return all(c >= 32 or c == 10 for c in b) and all(c < 128 for c in b)

assert ctrl_ok(r1)
c1 = cmdcounts(r1)
src = r1
expect = dict(c1)
for tag, old, new in EDITS:
    o, n = T(old), T(new)
    assert src.count(o) == 1, (tag, src.count(o))
    assert src.count(n) == 0, tag
    src = src.replace(o, n, 1)
    for k, v in cmdcounts(o).items():
        expect[k] = expect.get(k, 0) - v
    for k, v in cmdcounts(n).items():
        expect[k] = expect.get(k, 0) + v
    print('EDIT %-6s exactly once: -%d B +%d B, backslashes %d -> %d' % (tag, len(o), len(n), o.count(BS), n.count(BS)))
expect = {k: v for k, v in expect.items() if v}
c2 = cmdcounts(src)
assert c2 == expect, (c2, expect)
assert ctrl_ok(src) and b'@' not in src and b'\r' not in src
# positive controls: the control-byte and count guards fire on an escape-eaten copy
bad = src.replace(BS + b'rho', bytes([13]) + b'ho', 1)
assert not ctrl_ok(bad) and cmdcounts(bad) != expect
bad = src.replace(BS + b'ln s', b'ln s', 1)
assert cmdcounts(bad) != expect
print('CTRL   control-byte and per-command-count guards fire on rho -> CR and a dropped backslash')
for tag, old, new in EDITS:
    assert src.count(T(old)) == 0 and src.count(T(new)) == 1
print('backslashes %d -> %d; changed command counts: %s' % (r1.count(BS), src.count(BS), ', '.join(
    '%s %d->%d' % (k.decode(), c1.get(k, 0), c2.get(k, 0)) for k in sorted(set(c1) | set(c2)) if c1.get(k, 0) != c2.get(k, 0))))
out = os.path.join(HERE, 'payload_src_r2.tex')
open(out, 'wb').write(src)
print('payload_src_r2.tex sha1 %s %d B (r1 %d B)' % (hashlib.sha1(src).hexdigest(), len(src), len(r1)))
