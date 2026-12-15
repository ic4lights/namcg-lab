# -*- coding: utf-8 -*-
"""Builds make211_r2.py from make211_r1.py (kept unchanged) by exact byte surgery.

TeX-bearing strings are written with '@' for the backslash and converted with bytes([92]); the r1 generator
already spells TeX backslashes as BS + b'...', so the inserted Python uses BS too.
"""
import hashlib, os
HERE = os.path.dirname(os.path.abspath(__file__))
A = lambda s: s.encode('ascii').replace(b'@', bytes([92]))

def rep(s, old, new, n=1):
    assert s.count(old) == n, (old, s.count(old))
    return s.replace(old, new)

m = open(os.path.join(HERE, 'make211_r1.py'), 'rb').read()
assert hashlib.sha1(m).hexdigest().startswith('0b9855e7')
assert b'@' not in m
m = rep(m, b'Generator for proposal 211 round 1', b'Generator for proposal 211 round 2 (built from make211_r1.py by build_make211_r2.py)')
m = rep(m, b'payload_src_r1.tex', b'payload_src_r2.tex', 3)
m = rep(m, b'pins_r1.txt', b'pins_r2.txt', 2)
m = rep(m, b'appH-spliced-r1.tex', b'appH-spliced-r2.tex', 2)
m = rep(m, b'splice-r1.txt', b'splice-r2.txt', 3)
m = rep(m, b"b'sum', b'gamma'):", b"b'sum', b'gamma', b'Delta', b'perp', b'begin', b'end'):")
m = rep(m, b'backslash counts preserved for 24 commands', b'backslash counts preserved for 28 commands')
m = rep(m, b"    (b'For constant ' + BS",
        b"    (b'the term that vanishes at ' + BS + b'(x^1=0' + BS + b') and restores', 'x1-vanishing-term'),\n"
        b"    (b'=' + BS + b'Delta_' + BS + b'perp' + BS + b'delta' + BS + b'omega_{34}' + BS + b')', 'curl-d'),\n"
        b"    (b'The second integral in the last display therefore equals', 'curl-d-integral'),\n"
        b"    (BS + b'begin{aligned}', 'aligned-split'),\n"
        b"    (b'For constant ' + BS")
NEWGUARD = A(
    "assert payload.count(b'the terms that restore') == 0, 'review-r1 Finding 1 wording still present'\n"
    "assert (payload + b' the terms that restore').count(b'the terms that restore') == 1\n"
    "assert payload.count(BS + b'end{aligned}') == 1 and payload.count(BS + BS + CRLF) == 1\n"
    "print('GUARD  review-r1 F1: ambiguous \"the terms that restore\" absent (CTRL fires); one aligned split with one line break')\n")
m = rep(m, b"OVERCLAIM = [", NEWGUARD + b"OVERCLAIM = [")
assert m.count(b'_r1') == 1, [l for l in m.split(b'\n') if b'_r1' in l]
open(os.path.join(HERE, 'make211_r2.py'), 'wb').write(m)
print('make211_r2.py sha1', hashlib.sha1(m).hexdigest(), len(m))
