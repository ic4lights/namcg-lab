"""Item 257 round 2: derive payload_src_r2.tex from payload_src_r1.tex by exactly-once replacements
(gatekeeper review-r1 F1 snippets (a),(b), F2 snippet (c), F3, F4 snippet (d), F5).
Run from the proposal folder:  python make_src_r2.py
"""
import hashlib, os
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'payload_src_r1.tex'), 'rb').read().decode('ascii')
assert '\r' not in src
R = [
 ('F1(a)',
  r"""At \(j=0\) the only datum is the value of \(G\) on \(\partial D\), which the doubling leaves continuous. At
\(y\in\partial D\) the frozen model is the \(n\)-sheeted cover of \(\mathbb R^4\) with the constant metric \(G(y)\),
branched over the tangent plane of \(\partial D\), and a linear map carries it to the flat cone of angle \(2\pi n\)
times a plane, with area element \(\mathrm dA_G(y)\).""",
  r"""At \(j=0\) the only datum is the value of \(G\) on \(\partial D\): the doubled metric is the
double of the half-space, continuous across \(\Pi\) in coordinates normal to \(\Pi\), although
in the chart its components with one index normal to \(\Pi\) change sign there. At
\(y\in\partial D\) the frozen model is the \(n\)-sheeted cover of the double of a half-space with
the constant metric \(G(y)\), which is \(\mathbb R^4\) with that metric, branched over the tangent
plane of \(\partial D\), and a linear map carries it to the flat cone of angle \(2\pi n\) times a
plane, with area element \(\mathrm dA_G(y)\)."""),
 ('F1(b)',
  r"""gives the doubled data a kink on \(\Pi\), whose normal is a
preferred direction;""",
  r"""gives the doubled data a kink on \(\Pi\), or a jump of a coefficient of dimension at least one,
and the normal of \(\Pi\) is then a preferred direction;"""),
 ('F2(c)',
  r"""Equations~(48)--(49) of~\cite{Solodukhin2011}. Under""",
  r"""Equations~(48)--(49) of~\cite{Solodukhin2011}
for smooth data, and, for coefficients that jump across the slice, the locality assumption of
the paragraph on the reduced density matrix along directions that break the reflection of the
slice below, here for the closed surface \(\partial D\). Under"""),
 ('F3',
  r"""gives the value \(-0.0108\) at
\(n=2\) in place of \(-\tfrac18\),""",
  r"""gives about \(-0.01\) at \(n=2\), near the
value \(-0.0108\) of the corresponding Bessel problem, in place of \(-\tfrac18\),"""),
 ('F5',
  r"""If the limits depend on the configuration, the frozen model""",
  r"""If the limits depend on the configuration and enter pointwise, the frozen model"""),
 ('F4(d)',
  r"""Under these hypotheses, with constant proper-time limits or limits that depend on \(\rho\) alone, the premise of the
preceding paragraph holds for the replica entropy of this reduced density matrix at order \(\LUV^2\), with the local
expansion assumed above in its place.""",
  r"""Under these hypotheses, with constant proper-time limits, or with limits that depend on \(\rho\)
alone at first order on \(\delta\rho=0\) about the constant block, the local expansion assumed
above takes the place of the premise of the preceding paragraph for the replica entropy of this
reduced density matrix at order \(\LUV^2\)."""),
]
out = src
for tag, old, new in R:
    n = out.count(old)
    assert n == 1, (tag, n)
    out = out.replace(old, new, 1)
    print('%-6s replaced exactly once (%+d B)' % (tag, len(new) - len(old)))
assert out.count('\\') - src.count('\\') == sum(new.count('\\') - old.count('\\') for _, old, new in R)
open(os.path.join(here, 'payload_src_r2.tex'), 'wb').write(out.encode('ascii'))
print('payload_src_r1.tex sha1 %s %d B' % (hashlib.sha1(src.encode()).hexdigest(), len(src)))
print('payload_src_r2.tex sha1 %s %d B' % (hashlib.sha1(out.encode()).hexdigest(), len(out)))
