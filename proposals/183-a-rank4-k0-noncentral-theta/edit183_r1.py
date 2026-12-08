r"""Edit payload_src_r1.tex (draft 1, sha1 613d8f9f...) into the submitted r1 source: each replacement
must occur exactly once.  Raw literals only.  Run from the repo root."""
import hashlib
P = 'proposals/183-a-rank4-k0-noncentral-theta/payload_src_r1.tex'
s = open(P, 'rb').read()
assert hashlib.sha1(s).hexdigest() == '613d8f9f3e44fe21adbbba4fec2132f8c16c9382'
R = [
    (rb'so \(\hat\Theta^{-1}\) is densely defined, with the domain of \(\mathcal C\); a vector with \(\psi(0)\neq0\) is not in it,',
     rb'so \(\hat\Theta^{-1}\) is densely defined, and the common domain of its entries is the domain of \(\mathcal C\); a continuous vector with \(\psi(0)\neq0\) is not in it,'),
    (rb'because \(\operatorname{tr}\operatorname{ad}E_0=2\), the non-unimodularity of the paragraph on the matrix trace; at constant \(\Theta\) it vanishes, and all six orders give the same \(K_0\).',
     rb'because \(\operatorname{tr}\operatorname{ad}E_0=2\), the non-unimodularity of the paragraph on the matrix trace.' + b'\n' +
     rb'At constant \(\Theta\) the inverse is a scalar and \(\Theta^{-1}_{kl}[X_k,[X_l,H]]=\tfrac12\Theta^{-1}_{kl}[[X_k,X_l],H]=0\), so all six orders give the same \(K_0\).'),
    (rb'The order is thus a labelled input, the weight \(\mathsf o\), and it acts only through the datum \(S\) and only on symbols with \(u_{20}\neq u_{02}\).',
     rb'Within the reversal-symmetric orders the order is thus a labelled input, the weight \(\mathsf o\), and it acts only through the datum \(S\) and only on symbols with \(u_{20}\neq u_{02}\).'),
    (rb'is half the derivative at \(s=0\) of \(Q\bigl(f(e^sx)\bigr)\), the response of \(H\) to a uniform rescaling of the matrix coordinates, and no inverse of \(\Theta\) enters it.',
     rb'is half the derivative at \(s=0\) of \(Q\bigl(f(e^sx)\bigr)\), the response of the symbol of \(H\) to the rescaling \(x\mapsto e^sx\), and no inverse of \(\Theta\) enters it.' + b'\n' +
     rb'For instance \(\varepsilon\ln\operatorname{Pf}\Theta=2\), so \(K_0[\ln h_{\mathrm P}]=\mathrm i\) for every order.'),
    (rb'With the factor and the inverse as printed, \(K_0\) is therefore \(\mathrm i\) times a symmetric operator, there and here, and the real charge is \(-\mathrm iK_0\); for homogeneous quadratic \(h\) it is \(H_{\mathrm{quad}}\) itself, so the question of which charge \(K_0\) equals is the question of which \(H_{\mathrm{quad}}\) is used.',
     rb'With the factor and the inverse as printed, \(K_0\) is therefore \(\mathrm i\) times a symmetric operator, at constant \(\Theta\) for every order and here for every reversal-symmetric order, and the real charge is \(-\mathrm iK_0\).' + b'\n' +
     rb'At constant \(\Theta\), \(-\mathrm iK_0=H_{\mathrm{quad}}\) for homogeneous quadratic \(h\), so the question left open in the free/Poisson lemma, which charge \(K_0\) equals, is the question of which \(H_{\mathrm{quad}}\) is used.'),
    (rb'for \(H_{\mathrm{quad}}=\mathrm d\Gamma_{\mathrm F}(\mathsf h)\), take \(K_0=\mathrm d\Gamma_{\mathrm F}(K_0[\mathsf h])\).',
     rb'for \(H_{\mathrm{quad}}=\mathrm d\Gamma_{\mathrm F}(\mathsf h)\), second quantized over \(\mathfrak h_{\mathrm{fl}}\), take \(K_0=\mathrm d\Gamma_{\mathrm F}(K_0[\mathsf h])\).'),
    (rb'exactly if every coefficient of \(f-2k\) at \(x_0^ax_1^b\) is homogeneous of degree \(-a-b\) in \((x_2,x_3)\).',
     rb'exactly if every coefficient of \(f+\tfrac2\ell(\pm x_0+\gamma_2x_2+\gamma_3x_3)\) at \(x_0^ax_1^b\) is homogeneous of degree \(-a-b\) in \((x_2,x_3)\).'),
    (rb'The second variation of a single Hermitian fluctuation field has the operator \(\mathcal Y(\mathsf L_w\otimes1)\mathcal Y^*\), with \(\mathsf L_w=\sum_lw_lX_l^2\).',
     rb'Up to its factor, the second variation of a single Hermitian fluctuation field is the quadratic form of \(\mathcal Y(\mathsf L_w\otimes1)\mathcal Y^*\), with \(\mathsf L_w=\sum_lw_lX_l^2\).'),
]
for a, b in R:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
open(P, 'wb').write(s)
print('EDIT183 R1 DONE; src sha1 %s %d B' % (hashlib.sha1(s).hexdigest(), len(s)))
