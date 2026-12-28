#!/usr/bin/env python3
"""Package 303 r2: apply the four review-r1 snippets (m1-m3) verbatim to payload_src_appH_r1.tex.
Run from the repository root: python proposals/303-a-t1-0-sign-s/apply_snippets_r2.py"""
D = 'proposals/303-a-t1-0-sign-s'
R = [
 (r"with the matrix indices contracted by \(\eta\) as in Equation~\eqref{eq:Smatrix}.",
  r"with the matrix indices contracted by \(\eta\) as in Equation~\eqref{eq:Smatrix}, and with the transverse coordinates of Definition~\ref{def:matrix-coords-ext} vanishing in the background."),
 (r"since the commutator of two Hermitian operators is anti-Hermitian; this identity holds on every Hermitian background.",
  r"since the commutator of two Hermitian operators is anti-Hermitian; this identity holds for all Hermitian \(\bar X^\mu\), not only for constant \(\bar\Theta\)."),
 (r"""In a coordinate frame, the Hamiltonian density of a Lagrangian density \(s\,K'^{ab}\partial_af\,\partial_bf\), with \(K'\) the components of \(K\) in that frame, is bounded below, for \(K'^{00}\neq0\), exactly when \(sK'^{00}>0\) and the spatial block \(sK'^{ij}\) is negative semidefinite.
By Cauchy interlacing that block of \(K'\) has at least two positive eigenvalues, so for the sign of \(S_\varphi\), \(s=+1\), the energy is bounded below in no frame, while for \(s=-1\) it is bounded below in frames adapted to the cone of \(K\).""",
  r"""In a coordinate frame, the Hamiltonian density of a Lagrangian density \(\sigma\,K'^{ab}\partial_af\,\partial_bf\), with \(\sigma=\pm1\) and \(K'\) the components of \(K\) in that frame, is bounded below, for \(K'^{00}\neq0\), exactly when \(\sigma K'^{00}>0\) and the spatial block \(\sigma K'^{ij}\) is negative semidefinite.
By Cauchy interlacing that block of \(K'\) has at least two positive eigenvalues, so for the sign of \(S_\varphi\), \(\sigma=+1\), the energy is bounded below in no frame, while for \(\sigma=-1\) it is bounded below in frames adapted to the cone of \(K\)."""),
 (r"and the rule \(S_E=-\mathrm iS_L\) of Appendix~\ref{app:seeley-dewitt} by which the kinetic term of Equation~\eqref{eq:Smicro} has positive energy, the transferred kinetic form is \(-1\) times the positive-energy form \(-\rho K^{\alpha\beta}\partial_\alpha f\,\partial_\beta f\) built on the cone of \(K\).",
  r"and the weight \(e^{\mathrm iS_L}=e^{-S_E}\) of the rule \(S_E=-\mathrm iS_L\) of Appendix~\ref{app:seeley-dewitt}, under which the kinetic term of Equation~\eqref{eq:Smicro} has positive energy, the transferred kinetic form is \(-(8\pi^2g_{\mathrm{YM}}^2)^{-1}\) times the positive-energy form \(-\rho K^{\alpha\beta}\partial_\alpha f\,\partial_\beta f\) built on the cone of \(K\), a negative multiple."),
]
src = open(D + '/payload_src_appH_r1.tex', 'rb').read().decode('utf-8')
assert '\r' not in src
for i, (old, new) in enumerate(R, 1):
    n = src.count(old)
    print('snippet %d: old occurs %d' % (i, n)); assert n == 1
    src = src.replace(old, new)
open(D + '/payload_src_appH_r2.tex', 'wb').write(src.encode('utf-8'))
for t in ['\\bar', '\\varphi', '\\sigma', 's=', 's\\,', 'sK']:
    print('count %-8s r2 %d' % (t, src.count(t)))
