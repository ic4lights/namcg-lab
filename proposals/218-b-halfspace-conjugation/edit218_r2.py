# -*- coding: utf-8 -*-
"""Round-2 wording pass for proposal 218: payload_src_r1.tex -> payload_src_r2.tex (r1 file untouched).
Applies review-r1 N1 (qualifier + scope sentence), N2 (two OS keys at both cite sites), N3 (measure of the background),
N4 (matrix-integral clause). '@' stands for a TeX backslash; TeX bytes are built with bytes([92]) only.
Each replacement is asserted exactly-once (exactly-twice for the cite). Writes payload_src_r2.tex and payload_r1_r2.diff.
Run: python proposals/218-b-halfspace-conjugation/edit218_r2.py
"""
import collections, difflib, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
BS = bytes([92])
T = lambda s: s.encode('ascii').replace(b'@', BS)
src = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
assert b'@' not in src and b'\r' not in src
EDITS = [
    ('N1a', T('of the state prepared by @(H_-@) for the whole content. '),
     T('of the state prepared by @(H_-@) for the whole content, in the sense of the doubled integral with the fields '
       'identified across the slice used in the preceding paragraphs. '), 1),
    ('N1b', T('or Moyal corrections. '),
     T('or Moyal corrections. The factorisation of the connection sector at @(@Sigma@), its edge modes and the measure '
       'of the matrix integral are not treated. '), 1),
    ('N2', T('@cite{OsterwalderSchrader1973}'), T('@cite{OsterwalderSchrader1973,OsterwalderSchrader1975}'), 2),
    ('N3', b'from the Euclidean Gaussian measure with a pairing',
     b'from the Euclidean Gaussian measure of the background with a pairing', 1),
    ('N4', b'or for the Gaussian measure beyond its two-point function. ',
     b'or for the Gaussian measure beyond its two-point function, and it is not inherited from a reflection of the '
     b'matrix integral, by the statement on the matrix algebra. ', 1),
]
cmd = lambda b: collections.Counter(re.findall(re.escape(BS) + rb'([A-Za-z]+)', b))
before_bs, before_cmd = src.count(BS), cmd(src)
out = src
for tag, old, new, n in EDITS:
    assert out.count(old) == n, (tag, out.count(old))
    out = out.replace(old, new)
    assert out.count(new) == n, (tag, 'new', out.count(new))
    print('EDIT %-4s applied x%d (backslashes old %d -> new %d per site)' % (tag, n, old.count(BS), new.count(BS)))
after_cmd = cmd(out)
delta = {k.decode(): after_cmd[k] - before_cmd[k] for k in set(after_cmd) | set(before_cmd) if after_cmd[k] != before_cmd[k]}
print('backslashes %d -> %d; command deltas %s' % (before_bs, out.count(BS), sorted(delta.items())))
assert out.count(BS) == before_bs + 3 and delta == {'Sigma': 1}
assert all(c == 10 or 32 <= c < 127 for c in out), 'control or non-ASCII byte'
assert out.count(b'whole content') == 1 and out.count(b'whole content, in the sense of the doubled integral') == 1
open(os.path.join(HERE, 'payload_src_r2.tex'), 'wb').write(out)
d = difflib.unified_diff(src.decode().splitlines(True), out.decode().splitlines(True),
                         'payload_src_r1.tex', 'payload_src_r2.tex', n=0)
open(os.path.join(HERE, 'payload_r1_r2.diff'), 'w', encoding='ascii', newline='\n').write(''.join(d))
print('wrote payload_src_r2.tex (%d B) and payload_r1_r2.diff' % len(out))
