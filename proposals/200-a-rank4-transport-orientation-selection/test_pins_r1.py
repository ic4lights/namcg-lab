# -*- coding: utf-8 -*-
"""Test the needle constructions for make200_r1.py against the payload source.

Each content pin used by the generator must occur EXACTLY ONCE in the LF payload
source; a pin that occurs zero or multiple times would let the generator's
presence guard pass vacuously or the splice mis-anchor.  This is the mechanical
half of the reproduction pack (the generator re-asserts the same pins against
the CRLF payload and proves each has teeth via a removal mutation).

Run:  python -X utf8 proposals/200-a-rank4-transport-orientation-selection/test_pins_r1.py
Expected final line:  ALL PINS MATCH
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')
raw = open('proposals/200-a-rank4-transport-orientation-selection/payload_src_r1.tex', 'rb').read()
BS = bytes([92])

PINS = [
    (BS + b'paragraph{Three recorded candidates for breaking the adjoint-involution exchange', 'heading'),
    (b'does not break the exchange', 'sign-fails'),
    (b'do not break it either', 'label-side-fails'),
    (b'Nor does the raising characterisation', 'raising-dual'),
    (b'These three failures are one mechanism', 'one-mechanism'),
    (b'the group automorphism', 'automorphism'),
    (b'but an input from outside the recorded corpus', 'localization'),
    (b'candidate-by-candidate determination', 'these-are'),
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