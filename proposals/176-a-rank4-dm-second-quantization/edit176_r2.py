# -*- coding: utf-8 -*-
"""Item 176 r2 payload editor.  Run from the repo root:
    python proposals/176-a-rank4-dm-second-quantization/edit176_r2.py
Reads payload_src_r1.tex (pinned, never modified) and writes payload_src_r2.tex with the three review-r1 changes:
  F1  payload L59 and L67 replaced by the gatekeeper's corrected snippets verbatim (display L68-71 kept);
  F2  L72: clause ", fixed by \(\mathcal L\) and \(\mathcal U_a\) through the kernel above," inserted;
  F3  L43: "is the second quantization of" -> "is \(\mathrm d\Gamma_{\mathrm F}\) of".
Every replacement must apply exactly once to the full line; stale-text controls assert the old text is gone,
the new text is present once, and every other line is byte-identical.  All literals are raw strings."""
import hashlib, os
D = 'proposals/176-a-rank4-dm-second-quantization'
R1_SHA1 = '699d8f362f4339b9e9c6af598d11c512e6a062d3'
src = open(os.path.join(D, 'payload_src_r1.tex'), 'rb').read()
assert hashlib.sha1(src).hexdigest() == R1_SHA1, 'payload_src_r1.tex changed'
assert b'\r' not in src
s = src.decode('ascii')

EDITS = [
 ('F3 L43',
  r"""The modular Hamiltonian \(-\ln\Delta_{\mathcal M_0}\) is the second quantization of \(2\pi\) times the Weyl quantization of \(\zeta\cdot p\) on \(\mathcal H_-\).""",
  r"""The modular Hamiltonian \(-\ln\Delta_{\mathcal M_0}\) is \(\mathrm d\Gamma_{\mathrm F}\) of \(2\pi\) times the Weyl quantization of \(\zeta\cdot p\) on \(\mathcal H_-\).""",
  r"""is the second quantization of \(2\pi\)"""),
 ('F1 L59',
  r"""On \(\mathcal H_-\), where \(X_2\) is invertible,""",
  r"""On the \(g_f\) with \(f\) supported in \((0,1)\times\mathbb R\), which the modular group leaves invariant and which therefore form a core for its generator, and with \(X_2\) invertible on \(\mathcal H_-\),""",
  r"""On \(\mathcal H_-\), where \(X_2\) is invertible,"""),
 ('F1 L67',
  r"""With \(C_{(0,1)}=X_2^{-1}X_0(X_0-\mathrm i\ell)\), which is formally symmetric, the operators \(X_0\), \(X_2\) and \(C_{(0,1)}\) satisfy""",
  r"""With \(C_{(0,1)}=X_2^{-1}X_0(X_0-\mathrm i\ell)\), which is formally symmetric, the operators \(X_2\), \(X_0\) and \(C_{(0,1)}\) leave the span of the \(g_f\) invariant, act there on \(f\) as \(-\mathrm i\ell\,\partial_\varsigma\), \(-\mathrm i\ell\,\varsigma\partial_\varsigma\) and \(-\mathrm i\ell\,\varsigma^2\partial_\varsigma\), and satisfy on it""",
  r"""and \(C_{(0,1)}\) satisfy"""),
 ('F2 L72',
  r"""The operator \(C_{(0,1)}\) is a function of the matrices on \(\mathcal H_-\), but it is not in the span of the \(X_k\), whose Lie algebra is solvable.""",
  r"""The operator \(C_{(0,1)}\) is a function of the matrices on \(\mathcal H_-\), fixed by \(\mathcal L\) and \(\mathcal U_a\) through the kernel above, but it is not in the span of the \(X_k\), whose Lie algebra is solvable.""",
  r"""on \(\mathcal H_-\), but it is not in the span"""),
]
lines_before = s.split('\n')
for tag, old, new, stale in EDITS:
    assert s.count(old + '\n') == 1 and lines_before.count(old) == 1, tag + ': old line not unique as a full line'
    assert s.count(new) == 0, tag + ': new text already present'
    assert s.count(stale) == 1, tag + ': stale marker not unique before edit'
    s = s.replace(old + '\n', new + '\n', 1)
    assert s.count(old + '\n') == 0 and s.count(new + '\n') == 1, tag + ': replacement not exactly once'
    assert s.count(stale) == 0, tag + ': stale text survived'
    print('applied once, stale text gone: %s' % tag)
# stale-text controls must fire: re-inserting any old line is detected
for tag, old, new, stale in EDITS:
    bad = s.replace(new, old, 1)
    assert bad.count(stale) == 1, tag + ': stale control dead'
    print('CTRL-FIRED stale-text %s (old line re-inserted is detected)' % tag)
lines_after = s.split('\n')
assert len(lines_after) == len(lines_before)
changed = [i + 1 for i, (a, b) in enumerate(zip(lines_before, lines_after)) if a != b]
assert changed == [43, 59, 67, 72], changed
print('changed lines (1-based): %s; all other %d lines byte-identical' % (changed, len(lines_before) - 4))
assert lines_after[67:71] == lines_before[67:71] and lines_after[67] == '\\['
print('display after L67 (L68-71) unchanged')
nb1, nb2 = src.count(b'\\'), s.count('\\')
print('backslashes r1 %d -> r2 %d (+%d)' % (nb1, nb2, nb2 - nb1))
assert nb2 - nb1 == sum(n.count('\\') - o.count('\\') for _, o, n, _ in EDITS)
out = s.encode('ascii')
open(os.path.join(D, 'payload_src_r2.tex'), 'wb').write(out)
print('wrote payload_src_r2.tex sha1 %s %d B' % (hashlib.sha1(out).hexdigest(), len(out)))
