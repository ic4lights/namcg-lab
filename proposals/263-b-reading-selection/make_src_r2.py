#!/usr/bin/env python3
"""Item 263 r2: build payload_src_r2.tex from payload_src_r1.tex by applying the review-r1 snippets
(F1+F2, F1 added sentence, F3, F4) verbatim. Each old span must occur exactly once.
Run from the repository root: python proposals/263-b-reading-selection/make_src_r2.py"""
import hashlib
D = 'proposals/263-b-reading-selection/'
src = open(D + 'payload_src_r1.tex', 'rb').read()
assert hashlib.sha1(src).hexdigest() == '93305db62dc750e870ef8ab0d1e7512d3d7fbae0'
EDITS = [
 ('F1+F2',
  rb'''Call an assignment \(c\mapsto\rho_D[c]\) covariant if the state for \((Rc,RD)\) is the image under \(R\) of the state
for \((c,D)\); this holds for every assignment that uses no datum beyond the configuration and the region, in
particular no choice of one half-space. Let a covariant assignment have first-order replica data
\(\sum_r(w_{r,-}F_{r,-}+w_{r,+}F_{r,+})\), with weights that do not depend on \(c\) and sum to \(1\). The difference
''',
  rb'''Call an assignment \((c,D)\mapsto\rho_D[c]\) covariant if the state for \((Rc,RD)\) is the image under \(R\) of the
state for \((c,D)\); this holds for every assignment defined by a rule invariant under \(R\), and fails for a fixed
choice of one half-space. Let a covariant assignment have first-order replica data
\(\sum_r(w_{r,-}F_{r,-}+w_{r,+}F_{r,+})\), with weights that depend neither on \(c\) nor on \(D\) and sum to \(1\).
The difference
'''),
 ('F1-sentence+F3',
  rb'''covariance gives \(\Omega[Rc,RD]=\Omega[c,D]\), so \(\Omega=0\): the data are those of \(\tau_D\). A reading with the
doubled data of one half-space has \(\Omega=F_{r,-}-F_\tau\), which on a ball about \(p\) contains the order-\(\LUV\)
term recorded above and is not zero along the directions recorded there, so no covariant assignment has its data.
''',
  rb'''covariance gives \(\Omega[Rc,RD]=\Omega[c,D]\), so \(\Omega=0\): the data are those of \(\tau_D\).
For weights that depend on \(D\) the same argument applies to regions with \(RD=D\), such as balls about \(p\).
A reading with the doubled data of one half-space has \(\Omega=F_{r,-}-F_\tau\),
which on a ball about \(p\), with the constant proper-time limits used there, contains the order-\(\LUV\) term recorded above
and is not zero along the directions recorded there, so no covariant assignment has its data.
'''),
 ('F4',
  rb'''\emph{Beyond first order.} \(\tau_D\) need not be a positive operator. For two Gaussian modes, one in \(D\) and one
outside, with \(\Psi_+\) obtained from \(\Psi_-\) by reversing the sign of the outer mode, the kernel of \(\tau_D\) is
\(\exp\bigl(-\tfrac12s(x^2+x'^2)-bxx'\bigr)\) with \(b>0\) of second order in the coupling of the two modes, so
\(\tau_D\) has negative eigenvalues and a non-real pseudo-entropy. The difference between the pseudo-entropy and the
mean is of second order''',
  rb'''\emph{Beyond first order.} \(\tau_D\) is not shown to be a positive operator, and a transition matrix of this kind
need not be one. For two Gaussian modes, one in \(D\) and one outside, with \(\Psi_+\) obtained from \(\Psi_-\) by
reversing the sign of the outer mode, the kernel of the transition matrix is
\(\exp\bigl(-\tfrac12q(x^2+x'^2)-bxx'\bigr)\) with \(b>0\) of second order in the coupling of the two modes, so it
has negative eigenvalues and a non-real pseudo-entropy. The difference between the pseudo-entropy and the
mean is of second order'''),
]
out = src
for name, old, new in EDITS:
    assert out.count(old) == 1, name
    out = out.replace(old, new)
    print('applied %-15s old %d B -> new %d B' % (name, len(old), len(new)))
# the review snippets must appear verbatim (whitespace-normalised)
SNIPS = [
 rb'''Call an assignment \((c,D)\mapsto\rho_D[c]\) covariant if the state for \((Rc,RD)\) is the image under \(R\) of the
state for \((c,D)\); this holds for every assignment defined by a rule invariant under \(R\), and fails for a fixed
choice of one half-space. Let a covariant assignment have first-order replica data
\(\sum_r(w_{r,-}F_{r,-}+w_{r,+}F_{r,+})\), with weights that depend neither on \(c\) nor on \(D\) and sum to \(1\).''',
 rb'''For weights that depend on \(D\) the same argument applies to regions with \(RD=D\), such as balls about \(p\).''',
 rb'''which on a ball about \(p\), with the constant proper-time limits used there, contains the order-\(\LUV\) term recorded above''',
 rb'''\emph{Beyond first order.} \(\tau_D\) is not shown to be a positive operator, and a transition matrix of this kind
need not be one. For two Gaussian modes, one in \(D\) and one outside, with \(\Psi_+\) obtained from \(\Psi_-\) by
reversing the sign of the outer mode, the kernel of the transition matrix is
\(\exp\bigl(-\tfrac12q(x^2+x'^2)-bxx'\bigr)\) with \(b>0\) of second order in the coupling of the two modes, so it
has negative eigenvalues and a non-real pseudo-entropy.''',
]
flat = b' '.join(out.split())
for s in SNIPS:
    assert flat.count(b' '.join(s.split())) == 1
print('review-r1 snippets present verbatim (ws-normalised): %d/4' % len(SNIPS))
assert b'b>0' in out and b'b&gt;0' not in out
open(D + 'payload_src_r2.tex', 'wb').write(out)
print('payload_src_r2.tex sha1 %s %d B, max line %d' % (hashlib.sha1(out).hexdigest(), len(out),
      max(len(l) for l in out.split(b'\n'))))
