# -*- coding: utf-8 -*-
"""Item 173 r2: derive payload_src_r2.tex from payload_src_r1.tex (pinned) by four byte-wise replacements
(review-r1 Findings 1-4).  Each OLD must occur exactly once in r1 and zero times in the result; each NEW must
occur exactly once in the result (stale-text controls).  Re-applying to the result must refuse.
All literals are raw bytes (backslash-preserving).
Run from the repo root:  python proposals/173-a-rank4-higher-order-d-transcription/edit173_r2.py"""
import hashlib, sys
D = 'proposals/173-a-rank4-higher-order-d-transcription/'
R1_SHA1 = '043888c75e2aac5f4244938dcd73b7524098ccbe'
src = open(D + 'payload_src_r1.tex', 'rb').read()
assert hashlib.sha1(src).hexdigest() == R1_SHA1 and len(src) == 7781, 'r1 source pin'
assert b'\r' not in src
print('payload_src_r1.tex pin OK: sha1 %s %d B' % (R1_SHA1, len(src)))

EDITS = [
 ('F1 leading word modulo shorter words (gatekeeper Corrected snippet, verbatim)',
  rb'''With \(\Theta^{-1}\) the inverse matrix of \(\Theta_{kl}\) on \(\Omega\), one has \(B_1(f,g)=-\tfrac{\mathrm i}{2}(\Theta^{-1})_{kl}\,D_kf\,D_lg\) exactly, and the part of \(B_n\) with \(n\) fields on each factor is
\[
\frac{1}{n!}\Bigl(-\frac{\mathrm i}{2}\,(\Theta^{-1})_{kl}\,D_k\otimes D_l\Bigr)^{n},
\]
all shorter words carrying the coefficients above.
''',
  rb'''With \(\Theta^{-1}\) the inverse matrix of \(\Theta_{kl}\) on \(\Omega\), one has \(B_1(f,g)=-\tfrac{\mathrm i}{2}(\Theta^{-1})_{kl}\,D_kf\,D_lg\) exactly, and, with the coefficients on the left, \(B_n\) differs from
\[
\frac{1}{n!}\Bigl(-\frac{\mathrm i}{2}\,(\Theta^{-1})_{kl}\,D_k\otimes D_l\Bigr)^{n}
\]
by words with fewer than \(n\) fields on at least one factor, all given explicitly by the formulas above.
'''),
 ('F2 window widths tied to item-172 W_{s\',t\'}',
  rb"On a coordinate window \(|z-z_*|\le s'\), \(|w-w_*|\le t'\) with \(s'<r_*\), the suprema are at most",
  rb"On a coordinate window \(\mathcal W_{s',t'}\) of the preceding paragraph, or any coordinate window \(|z-z_*|\le s'\), \(|w-w_*|\le t'\) with widths \(s'<r_*\) and \(t'\), the suprema are at most"),
 ('F3 Euler fields',
  rb'Thus \(\zeta\mathsf Z=D_w/(2\ell)+\bar p\,\mathsf P\) is the sum of two commuting Euler fields, ',
  rb'Thus \(\zeta\mathsf Z=D_w/(2\ell)+\bar p\,\mathsf P\), where \(\zeta\mathsf Z\) and \(\bar p\,\mathsf P\) are commuting Euler fields, '),
 ('F4 truncation sum index k -> q',
  rb'\le2^N\sum_{k=0}^{N}\frac{\|\mathsf Z^k\mathsf P^{N-k}f\|_A\,\bigl\|Q(\mathsf P^k\mathsf Z^{N-k}g)\bigr\|_{\mathrm{HS}}}{k!\,(N-k)!},',
  rb'\le2^N\sum_{q=0}^{N}\frac{\|\mathsf Z^q\mathsf P^{N-q}f\|_A\,\bigl\|Q(\mathsf P^q\mathsf Z^{N-q}g)\bigr\|_{\mathrm{HS}}}{q!\,(N-q)!},'),
]

def apply(s, edits):
    for tag, old, new in edits:
        n = s.count(old)
        if n != 1:
            raise SystemExit('REFUSE %s: OLD occurs %d times (must be exactly 1)' % (tag, n))
        assert new not in s, tag + ': NEW already present'
        s = s.replace(old, new, 1)
        assert s.count(old) == 0 and s.count(new) == 1, tag
        print('applied once: %s (%+d B)' % (tag, len(new) - len(old)))
    return s

out = apply(src, EDITS)
for tag, old, new in EDITS:
    assert b'\\\\' not in new.replace(b'\\\\\n', b''), 'doubled backslash'
    for tok in (rb'\Theta', rb'\mathcal W', rb'\mathsf', rb'\frac', rb'\bar', rb'\sum'):
        if tok in old:
            assert tok in out
# stale-text positive control: re-applying any edit to the result must refuse
for e in EDITS:
    try:
        apply(out, [e])
        raise AssertionError('stale control did not fire for ' + e[0])
    except SystemExit as ex:
        print('CTRL-FIRED stale-text (%s)' % ex)
# stale phrases gone
for stale in (b'carrying the coefficients above', rb'the part of \(B_n\) with', b'is the sum of two commuting Euler fields',
              rb'\sum_{k=0}^{N}', rb'{k!\,(N-k)!}'):
    assert stale not in out, stale
    assert stale in src, b'stale phrase not in r1 (vacuous): ' + stale
print('stale phrases absent from r2 and present in r1: OK')
open(D + 'payload_src_r2.tex', 'wb').write(out)
print('wrote payload_src_r2.tex sha1 %s %d B' % (hashlib.sha1(out).hexdigest(), len(out)))
