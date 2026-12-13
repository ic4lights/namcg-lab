# -*- coding: utf-8 -*-
"""Test the needle constructions for make201_r1.py against the payload source.

Each content pin used by the generator must occur EXACTLY ONCE in the LF payload
source; a pin that occurs zero or multiple times would let the generator's
presence guard pass vacuously or the splice mis-anchor.  This is the mechanical
half of the reproduction pack (the generator re-asserts the same pins against
the CRLF payload and proves each has teeth via a removal mutation).

Run:  python -X utf8 proposals/201-a-rank4-matrix-determined-regulator/test_pins_r1.py
Expected final line:  ALL PINS MATCH
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')
raw = open('proposals/201-a-rank4-matrix-determined-regulator/payload_src_r1.tex', 'rb').read()
BS = bytes([92])

PINS = [
    (BS + b'paragraph{The matrix-determined multiplicity operators are invariant under the family conjugation', 'heading'),
    (b'generate the full multiplication von Neumann algebra', 'family-generation'),
    (b'mixing the two tensor factors', 'mixed-kernel'),
    (b'are trace class, because', 'odd-powers'),
    (b'They do not select a candidate.', 'dont-select'),
    (b'no strict preference for one candidate arises', 'mass-symmetry'),
    (b'exactly symmetric under', 'spectral-symmetry'),
    (b'Apollonius disks', 'apollonius'),
    (b'does not derive the selection within the recorded corpus', 'conclusion'),
    (b'generation theorem for the family multipliers', 'these-are'),
    (b'and close nothing in Problem~A.', 'closer'),
]

ok = True
for needle, label in PINS:
    c = raw.count(needle)
    status = 'OK ' if c == 1 else 'BAD'
    if c != 1:
        ok = False
    print('%s %-24s count=%d  %r' % (status, label, c, needle[:60]))
print('ALL PINS MATCH' if ok else 'PIN MISMATCHES PRESENT')
sys.exit(0 if ok else 1)