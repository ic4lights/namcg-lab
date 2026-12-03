#!/usr/bin/env python3
"""Measure the r2 payload draft (src_r2.txt): line widths, inline bodies, token
counts (kit rule: token not followed by a letter), backslash total, display
balance. Prints values to paste into make_payload_r2.py. Read-only."""
import os
import re

BS = chr(92)  # backslash via chr() (transport-safe)
HERE = os.path.dirname(os.path.abspath(__file__))
data = open(os.path.join(HERE, 'src_r2.txt'), 'rb').read()
assert b'\r' not in data, 'draft has CR'
lines = data.split(b'\n')
assert lines[-1] == b'', 'draft must end with single LF'
lines = lines[:-1]
print('lines: %d' % len(lines))
w = [(i + 1, len(l)) for i, l in enumerate(lines) if len(l) > 92]
print('lines over 92 B: %r' % w)
print('max line: %d' % max(len(l) for l in lines))
inl = re.findall(rb'\\\((.*?)\\\)', data, re.S)
mx = max(inl, key=len)
print('inline bodies: %d  max %d B  %r' % (len(inl), len(mx), mx))
print('displays: %d [ / %d ]' % (data.count(b'\\['), data.count(b'\\]')))
bad = [i + 1 for i, l in enumerate(lines) if l.count(b'\\(') != l.count(b'\\)')]
print('unbalanced lines: %r' % bad)
print('backslash total: %d' % data.count(b'\\'))
toks = [BS + t for t in ('mu', 'tau', 'lambda', 'sigma', 'nu', 'psi', 'Gamma',
                         'kappa', 'dagger', 'infty', 'tfrac', 'operatorname',
                         'widetilde', 'mathrm', 'pm', 'neq')]
for t in toks:
    n = len(re.findall(re.escape(t.encode()) + rb'(?![A-Za-z])', data))
    print("TOKEN %-16s %d" % (repr(BS + t[1:]), n))
print('closer count: %d' % data.count(b'do not close Problem~A.'))
print('MEASURE-R2 DONE')
