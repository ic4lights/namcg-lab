# -*- coding: utf-8 -*-
"""Check uniqueness of the M2/M3 correction anchors in the current appH (r2, read-only)."""
data = open('chapters/appH-microscopic-proofs.tex', 'rb').read()
tests = {
    'A_L28_is_taken_here': b'is taken here to have Weyl symbol equal to the classical boost/diamond',
    'G_L26_formula': b'K_0=\\frac12\\Theta^{-1\\mu\\nu}\\operatorname{tr}\\bigl(\\hat X_\\mu[\\hat X_\\nu,H_{\\mathrm{quad}}]\\bigr)',
    'H_L1307_identification': b'an identification of \\(K_0\\) with a modular Hamiltonian in this sector must show that \\(2\\pi K_0=-\\ln\\Delta_{\\mathcal M}\\)',
    'F_L1308_dGamma': b'if \\(K_0\\) is \\(\\mathrm d\\Gamma_{\\mathrm F}\\) of an operator in the span of \\(X_0,X_2,X_3\\)',
    'I_L1310_display': b'K_0=\\mathrm d\\Gamma_{\\mathrm F}(k),\\qquad k=-\\frac1\\ell\\bigl(\\pm X_0+\\gamma_2X_2+\\gamma_3X_3\\bigr)',
    'D_L45_weyl_symbol': b'Which of these charges the Weyl symbol of \\(K_0\\) equals',
    'E_L67_semiclassical': b'if the semi-classical symbol of \\(K_0\\) were shown to',
}
for name, a in sorted(tests.items()):
    print('%-24s count=%d' % (name, data.count(a)))