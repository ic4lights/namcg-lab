"""Second trim: replace the verbatim payload excerpt with a marked excerpt.

The full payload text lives in `payload_src_r1.tex` (2728 B, LF), which
`gen_payload_250.py` pins by sha1 and splices byte-exactly; the proposal
duplicated it in full. This patch keeps a clearly marked EXCERPT (the
paragraph opening, the load-bearing relation, both displays and the scope
sentence) and points at the authority file plus its hash, so the proposal
stays under the 25 KB cap without losing the proposed text anywhere.

Anchors are line-range based and asserted: the span must start with the
```latex fence and end with the closing fence, and the span must contain the
load-bearing equation and the scope sentence.
"""
import hashlib
import pathlib
import re
import sys

D = pathlib.Path(__file__).parent
P = D / 'proposal-r1.md'
raw = P.read_bytes()
text = raw.decode('utf-8')
print('PRE  sha1 %s  %d B' % (hashlib.sha1(raw).hexdigest(), len(raw)))

if text.count('THIS-STRING-DOES-NOT-OCUR-XYZ') != 0:
    print('CTRL ABORT: control anchor unexpectedly present')
    sys.exit(3)

lines = text.split('\n')
starts = [i for i, l in enumerate(lines) if l.strip() == '```latex']
if len(starts) != 1:
    print('PATCH ABORT: found %d ```latex fences (need 1)' % len(starts))
    sys.exit(2)
s = starts[0]
ends = [i for i in range(s + 1, len(lines)) if lines[i].strip() == '```']
if not ends:
    print('PATCH ABORT: no closing fence')
    sys.exit(2)
e = ends[0]
span = '\n'.join(lines[s:e + 1])
if span.count('C_R^L=-C_R^E') < 1:
    print('PATCH ABORT: span does not contain the load-bearing relation')
    sys.exit(2)
if 'Problem~F remains open and PROGRAMME CONDITIONAL.' not in span:
    print('PATCH ABORT: span does not contain the closing scope sentence')
    sys.exit(2)
if not span.startswith('```latex'):
    print('PATCH ABORT: span does not open with the fence')
    sys.exit(2)
print('span: lines %d-%d, %d B; relation occurrences %d' % (s + 1, e + 1, len(span.encode()), span.count('C_R^L=-C_R^E')))
if text.count('THIS-STRING-DOES-NOT-OCUR-XYZ-B') != 0:
    print('CTRL ABORT2'); sys.exit(3)

src = (D / 'payload_src_r1.tex').read_bytes()
sha = hashlib.sha1(src).hexdigest()
print('payload authority: payload_src_r1.tex sha1 %s  %d B' % (sha, len(src)))

EXCERPT = '''```latex
% EXCERPT. The full payload text is payload_src_r1.tex (2728 B LF),
% sha1 @@SHA@@, spliced byte-exactly by gen_payload_250.py; that file is the
% authority, not this excerpt.
\\paragraph{Continuation sign rule for the induced curvature coefficient (conditional; not closure).}
The convention assumed above is checked here against the continuation of
Appendix~\\ref{app:seeley-dewitt}, which adopts \\(S_E=-iS_L\\) under
\\(t=-i\\tau\\); hence \\(S_L=iS_E\\), \\(e^{iS_L}=e^{-S_E}\\),
\\(\\mathrm{d}^4x\\to-i\\,\\mathrm{d}^4x_E\\) and
\\(\\partial_t\\to i\\,\\partial_\\tau\\). [...]
With the universal \\(a_1\\) piece~\\eqref{eq:universal-R} [...],
\\(C_R^E=-\\mathcal N_0(\\LUV^2-\\mu^2)/(192\\pi^2)\\) [...], so the
Euclidean convention assumed above and the Lorentzian
matching~\\eqref{eq:W-EH} are the pair \\(C_R^L=-C_R^E\\) rather than an
independent choice, and
\\[
  \\frac{1}{16\\pi G_{\\mathrm{eff}}}=\\frac{\\mathcal N_0(\\LUV^2-\\mu^2)}{192\\pi^2},
  \\qquad
  G_{\\mathrm{eff}}=\\frac{12\\pi}{\\mathcal N_0(\\LUV^2-\\mu^2)} ,
\\]
in agreement with the bound above. Hence
\\(\\operatorname{sign}G_{\\mathrm{eff}}=\\operatorname{sign}\\mathcal N_0\\)
[...]. The induced coefficient \\(Z_{\\mathrm{ind}}=-3/(4\\pi G_{\\mathrm{eff}}v^2)\\)
of~\\eqref{eq:Z-sigma} is the same in both signatures, so the conformal-factor
sign relative to Lemma~\\ref{lem:msigma} belongs to the induced term and is
not an artefact of the rotation. [...] Problem~F remains open and PROGRAMME CONDITIONAL.
```'''
EXCERPT = EXCERPT.replace('@@SHA@@', sha)

lines[s:e + 1] = EXCERPT.split('\n')
out = '\n'.join(lines).encode('utf-8')
assert out.count(b'\r') == 0, 'CR found: markdown must be LF'
assert b'G_{\\mathrm{eff}}=\\frac{12\\pi' in out, 'display damaged'
assert b'payload_src_r1.tex' in out, 'authority pointer missing'
assert b'Problem~F remains open and PROGRAMME CONDITIONAL.' in out, 'scope sentence missing'
P.write_bytes(out)
print('POST sha1 %s  %d B  (= %.2f KB)  %s' % (
    hashlib.sha1(out).hexdigest(), len(out), len(out) / 1024,
    'UNDER 25 KB' if len(out) < 25600 else 'STILL OVER'))
sys.exit(0 if len(out) < 25600 else 1)