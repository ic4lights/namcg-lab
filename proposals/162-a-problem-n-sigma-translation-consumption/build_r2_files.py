# build_r2_files.py -- item 162 round 2. Applies gatekeeper F1/F2 to the
# payload source and derives the r2 generator from the r1 generator by exact
# byte substitution. Fails closed if any expected occurrence count differs.
# Run from repo root: python -I proposals/162-a-problem-n-sigma-translation-consumption/build_r2_files.py
import os
import sys

FOL = os.path.join('proposals', '162-a-problem-n-sigma-translation-consumption') + '/'


def sub(b, old, new, n):
    assert b.count(old) == n, 'count %d != %d for %r' % (b.count(old), n, old[:40])
    return b.replace(old, new)


# ---------------------------------------------------------------- payload_src_r2.tex
src1 = open(FOL + 'payload_src_r1.tex', 'rb').read()
assert b'\r' not in src1, 'r1 source must be LF'
# F1: delete the word "cocycle " (line begins with it)
src2 = sub(src1, b'\ncocycle label of the Weyl-pair classification, carried by the\n',
           b'\nlabel of the Weyl-pair classification, carried by the\n', 1)
# F2: "is the missing step of Problem~D" -> "belongs to Problem~D"
src2 = sub(src2, b'whose derivation is the missing step of Problem~D and\n',
           b'whose derivation belongs to Problem~D and\n', 1)
assert b'cocycle' not in src2
assert b'missing step of Problem~D' not in src2
assert b'belongs to Problem~D' in src2
assert src2.count(b'\n') == src1.count(b'\n'), 'line count changed'
d = len(src1) - len(src2)
assert d == 20, 'expected -20 B, got %d' % d
open(FOL + 'payload_src_r2.tex', 'wb').write(src2)
print('SRC2 wrote %d B (r1 %d B, delta %+d B); cocycle hits %d'
      % (len(src2), len(src1), -d, src2.count(b'cocycle')))

# ---------------------------------------------------------------- make_payload_r2.py
m1 = open(FOL + 'make_payload_r1.py', 'rb').read()
m2 = sub(m1, b'payload_src_r1.tex', b'payload_src_r2.tex', 2)
m2 = sub(m2, b'insert-r1.tex', b'insert-r2.tex', 1)
m2 = sub(m2, b'appH-spliced-r1.tex', b'appH-spliced-r2.tex', 1)
m2 = sub(m2, b'make_payload_r1.py', b'make_payload_r2.py', 2)
m2 = sub(m2, b'round 1', b'round 2', 1)
open(FOL + 'make_payload_r2.py', 'wb').write(m2)
print('GEN2 wrote %d B' % len(m2))
