#!/usr/bin/env python3
"""Item 256 r2: derive payload_src_r2.tex from payload_src_r1.tex by the five review-r1 edits F1-F5.
Each old passage must occur exactly once in the r1 source (LF). Run from the proposal folder:
    python make_src_r2.py
"""
import hashlib

src = open('payload_src_r1.tex', 'rb').read()
print('r1 src sha1 %s %d B' % (hashlib.sha1(src).hexdigest(), len(src)))
assert b'\r' not in src

EDITS = [
 ('F1',
  rb'''which vanishes through order \(\ell^6\) wherever \(\mathfrak J_{(1)}=0\) near \(p\), and is not zero for directions
with \(\delta\rho=0\) that violate the linearised equation. Directions with \(\delta\rho=0\),''',
  rb'''which vanishes through order \(\ell^6\) wherever \(\mathfrak J_{(1)}=0\) near \(p\), and need not vanish for
directions with \(\delta\rho=0\) that violate the linearised equation near \(p\). Directions with \(\delta\rho=0\),'''),
 ('F2',
  rb'''This is the
extension to bounded regions of the area formula of the paragraph on the Dirichlet-to-Neumann data, and it is not
derived here.''',
  rb'''This
extends the area formula of the paragraph on the Dirichlet-to-Neumann data, stated there for the wedge and
rotation-invariant \(\varpi\), to bounded regions and arbitrary \(\varpi\), and it is not derived here.'''),
 ('F3',
  rb'''\(\mathfrak J_{(1)}\) vanishes at infinity. At the constant block the Yang--Mills part of the equation of motion
vanishes identically.''',
  rb'''\(\mathfrak J_{(1)}\) vanishes at infinity. To first order about flat space the corresponding statement, a linearised
Ricci tensor that vanishes on the Maxwell shell while the Riemann tensor does not, is in~\cite{Rivelles2003}; the
identity above holds about an anisotropic constant block and keeps the term in \(\tau\) and the term in \(J\) off the
shell. At the constant block the Yang--Mills part of the equation of motion vanishes identically.'''),
 ('F4',
  rb'''with \(R_\Pi\) the scalar curvature of the induced metric, for both definitions. The sphere of \(\bar G\) is
critical''',
  rb'''with \(R_\Pi\) the scalar curvature of the induced metric and \(\Delta\) the Laplace--Beltrami operator of the flat
metric that \(\bar G\) induces on \(\Pi\), for both definitions. The sphere of \(\bar G\) is critical'''),
 ('F5',
  rb'''Where the tree-level equation carries a source, as for the one-loop equation of
the paragraph on the response with the tip carried by a displacement of the background, the area term at fixed volume
is proportional to the derivative of the source. Stationarity''',
  rb'''If the linearised equation carries a source,
\(\mathfrak J_{(1)}=s\), as the one-loop equation of the paragraph on the response with the tip carried by a
displacement of the background would in a Poisson limit not taken here, then on \(\delta\rho=0\) the area term at
fixed volume is \(\tfrac{4\pi}{15}\ell^4\partial_1s^1(p)+O(\ell^6)\). Stationarity'''),
]
out = src
for name, old, new in EDITS:
    n = out.count(old)
    assert n == 1, (name, n)
    out = out.replace(old, new, 1)
    print('%s applied (old %d B -> new %d B)' % (name, len(old), len(new)))
assert b'\r' not in out


def wrap(line, width=118):
    # break an over-long source line at spaces outside inline math; TeX output is unchanged
    res = []
    while len(line) > width:
        depth, cut = 0, -1
        for k in range(len(line)):
            if line[k:k + 2] == b'\\(':
                depth += 1
            elif line[k:k + 2] == b'\\)':
                depth -= 1
            elif line[k:k + 1] == b' ' and depth == 0 and k <= width:
                cut = k
        assert cut > 0
        res.append(line[:cut])
        line = line[cut + 1:]
    res.append(line)
    return res


prewrap = out
lines = out.split(b'\n')
out = b'\n'.join([lines[0]] + [x for l in lines[1:] for x in wrap(l)])
assert out.replace(b'\n', b' ') == prewrap.replace(b'\n', b' '), 'wrap must only turn spaces into newlines'
print('wrap: only spaces outside inline math turned into newlines (byte-equal modulo newline/space)')
L = [len(l) for l in out.split(b'\n')[1:]]
print('longest body line %d B' % max(L))
open('payload_src_r2.tex', 'wb').write(out)
print('r2 src sha1 %s %d B' % (hashlib.sha1(out).hexdigest(), len(out)))
