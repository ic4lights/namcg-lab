# -*- coding: utf-8 -*-
"""Byte-level wording fixes to payload_src_r1.tex during drafting (exactly-once replacements).
TeX backslashes are written as '@' here and converted to bytes([92]); '@' does not occur in the payload."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, 'payload_src_r1.tex')
BS = bytes([92])
T = lambda s: s.encode('ascii').replace(b'@', BS)
src = open(P, 'rb').read()
assert b'@' not in src
EDITS = [
    (T('gives @(16@mathsf A/24@pi@) and no @(@mathsf Y@).'), T('gives @(-16@mathsf A/24@pi@) and no @(@mathsf Y@).')),
    (T('the one for @(R_G@) fails without closedness, and they fail on a non-radial background.'),
     T('the one for @(R_G@) fails without closedness, and both fail on a non-radial background.')),
    (T('The difference @(24@pi(@sigma_{@mathrm{cmp}}-@sigma_{@mathrm{fs}})=@tau_@Omega-@tfrac32@bar a_1^{@mathrm{bos}}@) removes it:'),
     T('The difference of the two replicas, @(24@pi(@sigma_{@mathrm{cmp}}-@sigma_{@mathrm{fs}})@), equals @(@tau_@Omega-@tfrac32@bar a_1^{@mathrm{bos}}@) and removes it:')),
    (T('carried to the fibre by @(a^@mu@mapsto a^@mu@omega_{@mu@nu}@), one finds @(@mathsf D[@tau_@Omega]=-@mathsf D[R_{ijij}]@);'),
     T('carried to the fibre by @(a^@mu@mapsto a^@mu@omega_{@mu@nu}@), exact arithmetic at the backgrounds stated below gives @(@mathsf D[@tau_@Omega]=-@mathsf D[R_{ijij}]@);')),
]
for old, new in EDITS:
    if src.count(new) == 1 and src.count(old) == 0:
        print('already applied:', new[:50]); continue
    assert src.count(old) == 1, (old, src.count(old))
    src = src.replace(old, new, 1)
    print('applied:', new[:60])
assert bytes([13]) not in src and all(c < 128 for c in src)
open(P, 'wb').write(src)
print('payload_src_r1.tex', len(src), 'B')
