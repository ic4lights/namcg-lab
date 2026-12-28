"""Package 313 r2: apply the gatekeeper's four verbatim snippets (review-r1 F1-F5) to payload_src_r1.tex,
each old sentence occurring exactly once, and write payload_src_r2.tex. r1 is not modified.
Run from the repository root."""
import hashlib
HERE = 'proposals/313-a-continuum-window-common-regulator/'
src = open(HERE + 'payload_src_r1.tex', 'rb').read()
R = [
 (rb'At the constant block \(\operatorname{Tr}\mathrm e^{-tH_i}\) is not trace class: per unit volume of the symbols it is \(d_i/(16\pi^2t^2\theta_1^2\theta_2^2)\), that is \(d_i/(4t^2\theta_1\theta_2)\) per state of \(\mathcal H\), whose states have density \(1/(4\pi^2\theta_1\theta_2)\) per unit volume, and the species sum of these vanishes at every \(t\) since \(c_0=0\).',
  rb'At the constant block \(\mathrm e^{-tH_i}\) is not trace class: per unit volume of the symbols its trace is \(d_i/(16\pi^2t^2\theta_1^2\theta_2^2)\), that is \(d_i/(4t^2|\theta_1\theta_2|)\) per state of \(\mathcal H\), whose states have density \(1/(4\pi^2|\theta_1\theta_2|)\) per unit volume, and the sum of these traces with the weights \(w_i\) vanishes at every \(t\) since \(c_0=0\).'),
 (rb'which, integrated against \(-\tfrac12\mathrm e^{-t\varsigma}\,\mathrm dt/t\) over \(t>0\), give the traces \(\tfrac12c_0T_1-2c_2T_2\) of the preceding paragraph.',
  rb'which, integrated against \(-\tfrac12\mathrm e^{-t\varsigma}\,\mathrm dt/t\) over \(t>0\), give formally, since these integrals diverge separately at small \(t\), the traces \(\tfrac12c_0T_1-2c_2T_2\) of the preceding paragraph.'),
 (rb'species \(i\) contributes to the second variation, per unit volume of the symbols,',
  rb'species \(i\) contributes to the second variation, per unit volume of the symbols, \(w_i\) times'),
 (rb'this gives beyond the Gaussian order, in this class and at one loop, its two-point part for the transverse components;',
  rb'this gives beyond the Gaussian order, in this class and at one loop, the reflection positivity of the two-point function of the transverse components, and not that of the measure;'),
]
out = src
for old, new in R:
    assert out.count(old) == 1, old[:60]
    out = out.replace(old, new)
    assert out.count(new) == 1
open(HERE + 'payload_src_r2.tex', 'wb').write(out)
print('r1 sha1 %s %d B' % (hashlib.sha1(src).hexdigest(), len(src)))
print('r2 sha1 %s %d B, 4 replacements each exactly once' % (hashlib.sha1(out).hexdigest(), len(out)))
