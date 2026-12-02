"""Item 148 r2 payload-source generator.  Run from the repo root:
    python proposals/148-b-h8-relational-edge-sector/make_src_r2.py
Copies the bytes of payload_src_r1.tex, replaces exactly ONE sentence (the sentence flagged by review-r1
Finding 1, the DonnellyWall2016 cone-smoothing attribution) with the gatekeeper's mandated replacement
(review-r1.md, 'Corrected snippet'), writes payload_src_r2.tex, and prints sha1/size of both sources plus
the backslash-token counts (rho, kappa, Lambda, LUV, Theta, Sigma and the two cite keys) before and after.
Asserts the expected token deltas: exactly one rho token and one DonnellyWall2016 citation removed, all
other tokens unchanged, with a firing positive control for the counter.  If insert-r2.tex exists (written
by make_payload_r2.py) its token counts are cross-checked against payload_src_r2.tex (idempotent: re-run
after the payload generator to get the cross-check).  No r1 file is modified."""
import hashlib
import os

HERE = 'proposals/148-b-h8-relational-edge-sector'
OLD = (rb"The construction of~\cite{DonnellyWall2016} that produces this sector from the path integral "
       rb"smooths the cone of the metric at regular \(\rho\); with \(\Theta\) the only field this is "
       rb"excluded at first order about constant \(\bar\Theta\) (paragraph on replica prescriptions), so "
       rb"here the electric centre and the normalisation are inputs.")
NEW = (rb"A path-integral construction of this sector by smoothing a cone of the metric is excluded at "
       rb"first order about constant \(\bar\Theta\) with \(\Theta\) the only field (paragraph on replica "
       rb"prescriptions), so here the electric centre and the normalisation are inputs.")

r1 = open(os.path.join(HERE, 'payload_src_r1.tex'), 'rb').read()
assert r1.count(OLD) == 1, 'flagged sentence occurs %d times in r1 source (must be exactly 1)' % r1.count(OLD)
assert NEW not in r1, 'replacement already present in r1 source'
r2 = r1.replace(OLD, NEW, 1)
assert r2 != r1 and len(r2) == len(r1) - len(OLD) + len(NEW)
assert rb'DonnellyWall2016' not in OLD[:30]  # sanity: the citation to be removed is inside OLD
assert r1.count(rb'\cite{DonnellyWall2016}') - r2.count(rb'\cite{DonnellyWall2016}') == 1

TOKENS = [rb'\rho', rb'\kappa', rb'\Lambda', rb'\LUV', rb'\Theta', rb'\Sigma',
          rb'\cite{DonnellyWall2016}', rb'\cite{Solodukhin2011}']
DELTAS = {rb'\rho': -1, rb'\cite{DonnellyWall2016}': -1}


def counts(b):
    return {t.decode('latin-1'): b.count(t) for t in TOKENS}


c1, c2 = counts(r1), counts(r2)
expect = {k: c1[k] + DELTAS.get(t, 0) for k, t in ((t.decode('latin-1'), t) for t in TOKENS)}
assert c2 == expect, 'unexpected token deltas: %r vs %r' % (c2, expect)
# positive control: the counter must notice one more eaten \rho (non-vacuity of the delta check)
mut = counts(r2.replace(rb'\rho', b'ho', 1))
assert mut['\\rho'] == c2['\\rho'] - 1 and all(mut[k] == c2[k] for k in mut if k != '\\rho')
print(r'CTRL-FIRED token counter (\rho -> ho)')

open(os.path.join(HERE, 'payload_src_r2.tex'), 'wb').write(r2)
h = lambda x: hashlib.sha1(x).hexdigest()
print('REPLACEMENT OK (exactly once); OLD %d B -> NEW %d B, delta %+d B' % (len(OLD), len(NEW), len(NEW) - len(OLD)))
print('src r1 %s / %d B' % (h(r1), len(r1)))
print('src r2 %s / %d B' % (h(r2), len(r2)))
for t in TOKENS:
    k = t.decode('latin-1')
    print('tok %-28s r1 %3d -> r2 %3d (delta %+d)' % (k, c1[k], c2[k], c2[k] - c1[k]))
ins = os.path.join(HERE, 'insert-r2.tex')
if os.path.exists(ins):
    ci = counts(open(ins, 'rb').read())
    print('insert-r2.tex token cross-check: ' + ('OK' if ci == c2 else 'MISMATCH %r' % ({k: (ci[k], c2[k]) for k in c2 if ci[k] != c2[k]})))
    assert ci == c2
else:
    print('insert-r2.tex not present yet (re-run after make_payload_r2.py to cross-check)')
print('SRC-R2 OK')
