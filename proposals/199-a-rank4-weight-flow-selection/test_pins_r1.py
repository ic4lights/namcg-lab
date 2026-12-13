# -*- coding: utf-8 -*-
"""Test the needle constructions for make199_r1.py against the payload source.
Run:  python -X utf8 proposals/199-a-rank4-weight-flow-selection/test_pins_r1.py
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')
raw = open('proposals/199-a-rank4-weight-flow-selection/payload_src_r1.tex', 'rb').read()
BS = bytes([92])

PINS = [
    (BS + b'paragraph{The weight-flow-side selection reduces to the sign', 'heading'),
    (b'reduces exactly to the sign of', 'sign-reduction'),
    (b'two-element candidate set', 'two-element'),
    (b'antiunitary involution', 'antiunitary'),
    (b'so the involution commutes with the flow', 'commutes'),
    (b'exchanges the two half-spaces', 'exchanges'),
    (b'does not by itself prefer', 'no-preference'),
    (b'These are an exact determination of the candidate-set reduction', 'these-are'),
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