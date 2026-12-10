# -*- coding: utf-8 -*-
"""Line patch producing payload_src_r2.tex from payload_src_r1.tex.

M1 (review-r1): the r1 payload line 11 asserted "ad_C = 0, so the combination ...
vanishes on the smooth functions of compact support" - a non-sequitur (ad_C = 0
does not imply C f = 0; C = c*1 is a counterexample to the implication pattern).
The fix inserts route (b), the Y-side route, at the vector level: the vanishing
derivation applied to the Hilbert-Schmidt operator Y(psi (x) e), rewritten by the
transport relation extended by bilinearity, gives Y(C psi (x) e) = 0, and
injectivity of Y with e != 0 forces C psi = 0 on the domain directly.

Every other line of the r1 payload is copied byte-identically. The output is
written CRLF, UTF-8, no BOM (dispatch requirement).

Run from the proposal folder. Idempotent guard: asserts the old line first.
"""
import io
import os

HERE = os.path.dirname(os.path.abspath(__file__))
src = io.open(os.path.join(HERE, 'payload_src_r1.tex'), encoding='utf-8').read()
assert not src.startswith('﻿'), 'r1 source has a BOM'
assert '\r' not in src, 'r1 source is not LF'

lines = src.split('\n')
assert len(lines) == 47, 'expected 47 r1 payload lines, got %d' % len(lines)

OLD = lines[10]
assert OLD.startswith('If \\(B_{kl}=\\sum_mb_{kl}^mX_m\\)'), OLD[:60]
assert 'so the combination' in OLD, 'r1 non-sequitur fragment not found in line 11'

NEW11 = ('If \\(B_{kl}=\\sum_mb_{kl}^mX_m\\) with constant \\(b_{kl}^m\\) defines the same '
         'commutator map, then \\(\\mathrm{ad}_{B_{kl}-\\mathrm i\\hat\\Theta_{kl}}=0\\) on the '
         'fluctuations; applied to the Hilbert--Schmidt operator '
         '\\(\\mathcal Y(\\psi\\otimes\\mathsf e)\\), this gives '
         '\\([C,\\mathcal Y(\\psi\\otimes\\mathsf e)]=0\\) with '
         '\\(C=B_{kl}-\\mathrm i\\hat\\Theta_{kl}\\).')
NEW12 = ('The transport relation, extended by bilinearity to \\(C\\), rewrites this commutator '
         'as \\(\\mathcal Y(C\\psi\\otimes\\mathsf e)\\); its vanishing and the injectivity of '
         '\\(\\mathcal Y\\) with \\(\\mathsf e\\neq0\\) then force \\(C\\psi=0\\) for every '
         '\\(\\psi\\) in the domain of \\(C\\), the smooth functions of compact support in '
         '\\(\\zeta\\neq0\\).')

# sanity: the new lines introduce no process words and no long inline body
for bad in ('researcher', 'gatekeeper', 'integrator', 'orchestrator', 'proposal',
            'as proposed', 'this package', 'round'):
    assert bad not in NEW11.lower() and bad not in NEW12.lower(), bad
import re
for ln in (NEW11, NEW12):
    for m in re.findall(r'\\\((.*?)\\\)', ln, re.S):
        assert len(m.encode('utf-8')) <= 90, (len(m), m)

lines[10:11] = [NEW11, NEW12]
out = '\n'.join(lines)

# the r1 source has no trailing newline; mirror that
assert not out.endswith('\n')
data = out.replace('\n', '\r\n').encode('utf-8')
assert b'\xef\xbb\xbf' != data[:3]
with open(os.path.join(HERE, 'payload_src_r2.tex'), 'wb') as fh:
    fh.write(data)

print('payload_src_r2.tex written: %d B (CRLF=%d), %d lines' % (len(data), data.count(b'\r\n'), len(lines)))