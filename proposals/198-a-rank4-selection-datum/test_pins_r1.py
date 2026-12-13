# -*- coding: utf-8 -*-
"""Test the needle constructions for make198_r1.py against the payload source.
Run:  python -X utf8 proposals/198-a-rank4-selection-datum/test_pins_r1.py
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')
raw = open('proposals/198-a-rank4-selection-datum/payload_src_r1.tex', 'rb').read()
BS = bytes([92])
ZETA = bytes([122, 101, 116, 97])  # z e t a

PINS = [
    (BS + b'paragraph{The fourth-order term of the kinetic action', 'heading'),
    (b'so the action is a polynomial of degree four', 'quartic-structure'),
    (b'S_4=-' + BS + b'frac{1}{4g', 'S4-display'),
    (b'the pairs involving the labels', 'sector23-reduction'),
    (BS + b'mathsf q(' + BS + ZETA + b',' + BS + b'eta)+' + BS + b'mathsf q('
     + BS + b'eta,' + BS + ZETA + b')=-1', 'swap-identity'),
    (BS + b'varphi(' + BS + b'mathsf q)' + BS + b'varphi(-1-' + BS + b'mathsf q)='
     + BS + b'lvert' + BS + b'varphi(' + BS + b'mathsf q)' + BS + b'rvert^2=1',
     'trace-cancellation'),
    (b'2' + BS + b'operatorname{Tr}' + BS + b'bigl(' + BS + b'varphi' + BS + b','
     + BS + b'mathsf k_{' + BS + b'mu' + BS + b'nu}^{(2)}' + BS + b','
     + BS + b'Delta_{' + BS + b'mu' + BS + b'nu}' + BS + b'bigr)',
     'quartic-defect-display'),
    (BS + b'frac12' + BS + b'operatorname{Tr}(' + BS + b'Delta' + BS + b'Delta)',
     'sector23-defect'),
    (BS + b'frac{w_2w_3}{2g_{' + BS + b'mathrm{YM}}^2}'
     + BS + b'operatorname{Tr}(' + BS + b'mathsf k_{23}^{(2)}'
     + BS + b'mathsf k_{23}^{(2)}' + b')', 'sector23-s4'),
    (b'invariant under every lifted family member at every order', 'all-orders'),
    (b'invariances select nothing within the lifted family', 'insufficiency'),
    (b'to be sought on the weight-flow or dictionary side', 'redirect'),
    (b'preserved by the lifted family and broken by the recorded witnesses',
     'witness-discrimination'),
    (b'These are an exact fourth-order term', 'these-are'),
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