#!/usr/bin/env python3
"""Fill pins into make_payload_r2.py: every (old,new) replacement must occur
EXACTLY once, else abort with zero writes. Stage selected by argv[1]."""
import sys

sys.stdout.reconfigure(encoding='utf-8')
F = 'make_payload_r2.py'
stage = sys.argv[1]

A = [
    ("SRC_SHA = '0'", "SRC_SHA = '3e23e6f8e35f5247e55e8eeb1be442afe48efcbd'"),
    ('SRC_SIZE = 0', 'SRC_SIZE = 4361'),
    ('BS_TOTAL = 0', 'BS_TOTAL = 317'),
    ('TOKEN_PINS = {}',
     r"TOKEN_PINS = {b'\\mu': 11, b'\\tau': 6, b'\\lambda': 21, b'\\sigma': 9,"
     r" b'\\nu': 9, b'\\psi': 4, b'\\Gamma': 2, b'\\kappa': 1, b'\\dagger': 4,"
     r" b'\\infty': 3, b'\\tfrac': 10, b'\\operatorname': 6, b'\\widetilde': 2,"
     r" b'\\mathrm': 10, b'\\pm': 1, b'\\neq': 6}"),
]

data = open(F, 'r', encoding='utf-8', newline='').read()
for old, new in A:
    n = data.count(old)
    if n != 1:
        print('ABORT: occurrence %d for %r' % (n, old[:40]))
        sys.exit(1)
    data = data.replace(old, new, 1)
open(F, 'w', encoding='utf-8', newline='').write(data)
print('FILL-%s OK: %d replacements applied' % (stage, len(A)))
