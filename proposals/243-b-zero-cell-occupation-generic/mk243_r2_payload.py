"""Item 243 r2 -- build payload_243_r2.tex from payload_243_r1.tex.

Five exact-substring replacements, each asserted to occur EXACTLY ONCE in the
whole authored source, so every untouched line stays byte-identical to r1:

  L6   correction S2  (review-r1 Finding 2: the false scenario clause)
  L11  correction S1  (review-r1 Finding 1: the false coefficient and endpoint,
                       plus the true summed identity)
  L18  correction S3a (review-r1 Finding 3: qualify the certified-root equation
                       with eta != 0)
  L22  correction S3b (review-r1 Finding 3: qualify the occupancy biconditional
                       and record the eta = 0 exception)
  L24  Finding 4 wording (researcher decision: adopt the review's suggestion)

Output: LF-only, no trailing newline, pure ASCII -- the same authored form as
payload_243_r1.tex, which gen243_r1.py then canonicalises.

Run: python -I mk243_r2_payload.py
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'payload_243_r1.tex')
OUT = os.path.join(HERE, 'payload_243_r2.tex')

R = [
    # ---- S2 (Finding 2) ----------------------------------------------------
    ('S2',
     rb"The identity involves no \(\sigma_j\) and no ray ordering, so on this "
     rb"sub-class the trace at the apex is the single number \(T+T^{-1}\), and "
     rb"the scenario in which the certified roots carry no channel at the bottom "
     rb"of the spectrum because that trace falls below \(2\) is not available to "
     rb"them.",
     rb"The identity involves no \(\sigma_j\) and no ray ordering, so on this "
     rb"sub-class the trace at the apex is the single number \(T+T^{-1}\); when "
     rb"every \(\tau_j\) is positive it cannot fall below \(2\), and the zero "
     rb"channel is certified exactly when \(T=1\), so the bottom channel can "
     rb"still be missing on this sub-class whenever \(T\neq1\), as the uniform "
     rb"counterexample below instantiates."),
    # ---- S1 (Finding 1) ----------------------------------------------------
    ('S1',
     rb"whose second coefficient equals \((\tau_0^2+1)(\tau_1^2+1)/T\), so the "
     rb"trace decreases strictly on \([0,1/2]\), from \(2+(T-1)^2/T\) at "
     rb"\(\mu=0\) to \(-(\tau_0+\tau_1)^2/T\) at \(\mu=1/2\).",
     rb"whose \(\sin^2(\pi\mu)\) coefficient is negative for positive "
     rb"\(\tau_0,\tau_1\), so the trace decreases strictly on \([0,1/2]\), from "
     rb"\(2+(T-1)^2/T\) at \(\mu=0\) to \(2-(\tau_0+\tau_1)^2/T\) at "
     rb"\(\mu=1/2\); the two coefficients \(T+T^{-1}\) and "
     rb"\(\tau_0/\tau_1+\tau_1/\tau_0\) sum to "
     rb"\((\tau_0^2+1)(\tau_1^2+1)/T\)."),
    # ---- S3a (Finding 3) ---------------------------------------------------
    ('S3a',
     rb"so the certified roots solve \(\cosh\eta\,\cos(\pi\mu)=\cos(\pi k/n)\)",
     rb"so for \(\eta\neq0\) the certified roots solve "
     rb"\(\cosh\eta\,\cos(\pi\mu)=\cos(\pi k/n)\)"),
    # ---- S3b (Finding 3) ---------------------------------------------------
    ('S3b',
     rb"The zero cell \((0,1/(2n))\) is occupied exactly when "
     rb"\(\cosh\eta\,\cos(\pi/(2n))<1\), so for every \(n\ge2\)",
     rb"For \(\eta\neq0\) the zero cell \((0,1/(2n))\) is occupied exactly when "
     rb"\(\cosh\eta\,\cos(\pi/(2n))<1\), while at \(\eta=0\) the certified set "
     rb"is the free lattice \(\mu\in\tfrac1n\mathbb{Z}\) recorded above and the "
     rb"open cell is empty, as the recorded datum below instantiates; so for "
     rb"every \(n\ge2\)"),
    # ---- Finding 4 wording -------------------------------------------------
    ('F4',
     rb"the scalar transmission data with the recorded gluings, and the "
     rb"monodromy of the per-ray class",
     rb"the scalar vanishing-jump transmission data together with the recorded "
     rb"gluings, and the monodromy of the per-ray class"),
]

# positive controls: each replacement must be unique, and a corrupted needle
# must NOT be found (proves the matcher is not vacuous).
src = open(SRC, 'rb').read()
print('source %s  %d B  sha1 %s' % (os.path.basename(SRC), len(src),
                                    hashlib.sha1(src).hexdigest()))
assert src.count(b'\r\n') == 0 and all(c < 128 for c in src), 'source form'

out = src
for tag, old, new in R:
    c = out.count(old)
    if c != 1:
        print('FAIL %s: needle occurs %d times (need 1)' % (tag, c))
        sys.exit(1)
    print('  OK   %-4s needle unique; %d B -> %d B' % (tag, len(old), len(new)))
    out = out.replace(old, new, 1)

# ---- positive controls that must FIRE ------------------------------------
print('-- positive controls (each must FIRE) --')
bad = src.replace(R[1][1], R[1][1] + b' ' + R[1][1], 1)
print('  CTRL-needle-duplicated:   %s' % ('FIRED' if bad.count(R[1][1]) != 1 else 'DEAD'))
if bad.count(R[1][1]) == 1:
    sys.exit('CTRL-needle-duplicated is DEAD')
bad2 = src.replace(R[3][1], R[3][1].replace(b'The zero cell', b'The cell'), 1)
print('  CTRL-needle-corrupted:    %s' % ('FIRED' if bad2.count(R[3][1]) == 0 else 'DEAD'))
if bad2.count(R[3][1]) != 0:
    sys.exit('CTRL-needle-corrupted is DEAD')
# the r1 false strings must be GONE from the r2 payload
for tag, gone in (('S1-old', R[1][1]), ('S2-old', R[0][1]), ('S3b-old', R[3][1]),
                  ('F4-old', R[4][1])):
    if gone in out:
        print('  CTRL-%s-survives:    FIRED' % tag)
        sys.exit('%s text survived into the r2 payload' % tag)
    print('  CTRL-%s-survives:    FIRED (absent from r2)' % tag)
# and the r1 false endpoint must not reappear in any form
for probe in (rb"to \(-(\tau_0+\tau_1)", rb"second coefficient equals"):
    if probe in out:
        print('  CTRL-false-%s:       FIRED' % probe[:12].decode())
        sys.exit('r1 false text %r survived' % probe)
    print('  CTRL-false-%s:       FIRED (absent)' % probe[:12].decode())

assert out.count(b'\r\n') == 0, 'r2 payload must be LF-only before canonicalisation'
assert all(c < 128 for c in out), 'r2 payload is not pure ASCII'
assert not out.endswith(b'\n\n'), 'trailing blank line in authored source'
assert out.count(b'\n') == src.count(b'\n'), 'line count changed'
open(OUT, 'wb').write(out)
print('WROTE %s  %d B  sha1 %s  LF=%d' % (os.path.basename(OUT), len(out),
                                          hashlib.sha1(out).hexdigest(),
                                          out.count(b'\n')))
print('delta vs r1: %+d B' % (len(out) - len(src)))