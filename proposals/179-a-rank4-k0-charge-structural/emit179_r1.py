# -*- coding: utf-8 -*-
"""Writes payload_src_r1.tex (LF, UTF-8, no BOM) from a raw string, so no backslash is eaten.
Run: python proposals/179-a-rank4-k0-charge-structural/emit179_r1.py"""
import os, hashlib
D = os.path.dirname(os.path.abspath(__file__))
SRC = r"""\paragraph{Euler elements of the rank-\(4\) algebra and the charge of its modular flows.}
Keep the background, the representation \(\pi\) of \(G_\pi\) on \(\mathcal H\), the subspace \(\mathcal H_-\), the standard subspace \(\mathcal L\) with its modular data \(\Delta_{\mathcal L}\) and \(J_{\mathcal L}\), the functions \(g_f\) with the labels \((\varsigma,\upsilon)\), and the Fock data \(\Gamma_{\mathrm F}\), \(\mathrm d\Gamma_{\mathrm F}\), \(\Psi_{\mathrm F}\), \(\mathcal M(\mathcal E)\) and \(\mathcal M_0\) of the two preceding paragraphs.
Let \(\mathfrak g\) be the real span of \(E_0,\dots,E_3\), so that \(\pi(\exp\mathfrak y)=e^{\mathfrak y}\) for \(\mathfrak y\in\mathfrak g\), and let \(\mathfrak g_-\) be the span of \(E_0,E_2,E_3\), the Lie algebra of the subgroup \(G_-\) of the \((b,a)\) with \(a>0\), which leaves \(\mathcal H_-\) invariant.
As in~\cite{MorinelliNeeb2023Euler}, \(\mathfrak y\) is an Euler element if \(\operatorname{ad}\mathfrak y\) is nonzero and diagonalizable with eigenvalues in \(\{-1,0,1\}\).
For \(\mathfrak y=\sum_k\gamma_kE_k\), the map \(\operatorname{ad}\mathfrak y\) takes values in the derived algebra \([\mathfrak g,\mathfrak g]\), the span of \(E_2,E_3\), and its eigenvalues are \(0\), \(0\) and \(\gamma_0\pm\mathrm i\gamma_1\).
Real diagonalizability forces \(\gamma_1=0\); if moreover \(\gamma_0=0\), then \(\operatorname{ad}\mathfrak y\) is nilpotent, and nonzero unless \(\mathfrak y=0\); if \(\gamma_0=\pm1\), then \(\operatorname{ad}\mathfrak y\,(\operatorname{ad}\mathfrak y\mp1)=0\).
Hence the Euler elements of \(\mathfrak g\) are exactly the \(\pm E_0+\gamma_2E_2+\gamma_3E_3\), and those of \(\mathfrak g_-\) are the same elements.
For \(\mathfrak w\in[\mathfrak g,\mathfrak g]\) one has \(e^{\operatorname{ad}\mathfrak w}E_0=E_0-\mathfrak w\), while \(E_0\) commutes with \(E_0\) and \(E_1\), so the Euler elements form the two orbits \(\pm E_0+[\mathfrak g,\mathfrak g]\) of the adjoint action of \(G_-\) or of \(G_\pi\).
No automorphism of \(\mathfrak g\) relates the two orbits, since every automorphism preserves \([\mathfrak g,\mathfrak g]\), on which \(\operatorname{ad}E_0\) has the eigenvalue \(1\) and \(\operatorname{ad}(-E_0)\) the eigenvalue \(-1\).
The involution \(e^{\mathrm i\pi\operatorname{ad}E_0}\) fixes \(E_0\) and \(E_1\), reverses \(E_2\) and \(E_3\), and equals \(\operatorname{Ad}e^{\pi E_1}\).
In operator form, \(e^{\mathfrak w}E_0e^{-\mathfrak w}=E_0-\mathfrak w\); for \(\mathfrak w=E_2\) this is \(\mathcal U_1X_0\,\mathcal U_1^*=X_0-X_2\).

Let \(J_{\mathcal H}\) be complex conjugation on \(\mathcal H\), so that \(J_{\mathcal H}e^{\mathfrak y}J_{\mathcal H}=e^{\mathfrak y'}\) with \(\mathfrak y'=e^{\mathrm i\pi\operatorname{ad}E_0}\mathfrak y\), by the signs of \(J_{\mathcal L}X_kJ_{\mathcal L}\).
Since \(J_{\mathcal H}\) commutes with \(e^{2\pi\mathrm itX_0/\ell}\), the pair formed by \(e^{2\pi X_0/\ell}=e^{2\pi\mathrm iE_0}\) and \(J_{\mathcal H}\) is the modular pair of a standard subspace \(\mathcal L_{\mathcal H}\) of \(\mathcal H\), by the correspondence between standard subspaces and such pairs recalled in~\cite{MorinelliNeeb2023Euler}.
Both operators commute with the projection onto \(\mathcal H_-\) and with \(\pi(0,-1)\), so \(\mathcal L_{\mathcal H}=\mathcal L\oplus\pi(0,-1)\mathcal L\), and \(\Delta_{\mathcal L_{\mathcal H}}^{-\mathrm it/2\pi}=e^{tE_0}\).
Let \(\mathcal L_{\mathrm c}\subset\mathcal L\) be the closed real span of the \(g_f\) with \(f\) real and supported compactly in the cone \(\varsigma>1+|\upsilon|\).
It is cyclic in \(\mathcal H_-\): a vector orthogonal to it is, for almost every \(\upsilon\), orthogonal to the \(g_f\) with \(f\) supported in an interval of \(\varsigma\), and vanishes by the holomorphy argument of the preceding paragraph.
Write \((b,a)=(0,a)(b',1)\) with \(b'=b/\bar a\).
On the labels, \((b',1)\) shifts \(\varsigma\) by \(\operatorname{Re}b'+\upsilon\operatorname{Im}b'\), whose modulus is at most \(|b'|(1+|\upsilon|)\), and \((0,a)\) with \(a>0\) multiplies \(\varsigma\) by \(a\).
Hence \(\pi(g)\mathcal L_{\mathrm c}\subset\mathcal L\) for every \(g\in G_-\) in the identity neighbourhood
\[
\mathcal O=\bigl\{(b,a):|b|<\min(1,|a|)\bigr\},
\]
which is invariant under inversion.
Since \(\pi(0,a)\) commutes with both modular operators for every \(a\in\mathbb C^\times\), every \(\pi(g)\) with \(g\in\mathcal O\) maps \(\mathcal L_{\mathrm c}\oplus\pi(0,-1)\mathcal L_{\mathrm c}\) into \(\mathcal L_{\mathcal H}\).
The cone is needed: a support point at \((\varsigma,\upsilon)=(1/2,10)\) is moved to \(\varsigma<0\) by \(b=-\mathrm i/5\).
So \(\mathcal L\), with \(G_-\) acting on \(\mathcal H_-\), and \(\mathcal L_{\mathcal H}\), with \(G_\pi\) acting on \(\mathcal H\), satisfy both hypotheses of the Euler element theorem~\cite[Theorem~3.1]{MorinelliNeeb2023Euler} with the Euler element \(E_0\): the modular group is \(e^{tE_0}\), and a cyclic subspace is mapped into the standard subspace by an identity neighbourhood, which is the equivalent form of the regularity hypothesis in~\cite[Remark~3.2]{MorinelliNeeb2023Euler}; \(\pi\) is injective.
The relation for the modular conjugation that the theorem asserts is the relation for \(J_{\mathcal H}\) above.

The theorem then classifies the charges in the span of the \(X_k\).
Let \(\mathcal B\subset\mathcal H\) be a standard subspace with \(\Delta_{\mathcal B}^{-\mathrm it/2\pi}=e^{t\mathfrak y}\) for some \(\mathfrak y\in\mathfrak g\), such that some identity neighbourhood of \(G_\pi\) maps a cyclic subspace into \(\mathcal B\).
Then \(\mathfrak y\) is an Euler element, \(\mathfrak y=\pm E_0+\gamma_2E_2+\gamma_3E_3\), so that
\[
-\ln\Delta_{\mathcal B}=-\frac{2\pi}{\ell}\bigl(\pm X_0+\gamma_2X_2+\gamma_3X_3\bigr),
\]
and \(\mathfrak y=\pm\operatorname{Ad}(g)E_0\) with \(g=(\mp(\gamma_2+\mathrm i\gamma_3),1)\).
By irreducibility, the antiunitary \(J_{\mathcal B}\) is fixed up to a phase by the relation the theorem asserts, so \(\mathcal B\) is a unimodular multiple of \(\pi(g)\mathcal L_{\mathcal H}\) for the upper sign and of its symplectic complement for the lower sign.
On \(\mathcal H_-\) with \(G_-\) the same argument gives the same formula for \(-\ln\Delta_{\mathcal B}\); there \(\pi\) restricted to \(G_-\) has the multiplicity in \(\upsilon\), so \(J_{\mathcal B}\), and with it \(\mathcal B\), is fixed only up to multiplication by a unimodular function of \(\upsilon\).
In particular no \(cX_0\) with \(c\neq\pm2\pi/\ell\) and no element with a nonzero \(X_1\) component is \(-\ln\Delta\) of such a subspace.
The regularity hypothesis carries this: complex conjugation commutes with \(E_1\) and with \(cE_0\) for real \(c\), and its product with \(\zeta_1\mapsto-\zeta_1\) commutes with \(E_2\), so standard subspaces with modular groups \(e^{tE_1}\), \(e^{tcE_0}\) or \(e^{tE_2}\) exist by the same correspondence, and by the theorem no identity neighbourhood maps a cyclic subspace into them unless \(c=\pm1\).
The Fock sector inherits the classification.
The group \(G_-\) acts on the Fock space over \(\mathcal H_-\) by \(\Gamma_{\mathrm F}\circ\pi\), injectively and fixing \(\Psi_{\mathrm F}\), and \(\ln\Delta_{\mathcal M_0}=2\pi\mathrm i\,\mathrm d\Gamma_{\mathrm F}(E_0)\).
For \(g\in\mathcal O\cap G_-\), the algebra \(\Gamma_{\mathrm F}(\pi(g))\mathcal M_0\Gamma_{\mathrm F}(\pi(g))^*\) equals \(\mathcal M(\pi(g)\mathcal L)\) and contains \(\mathcal M(\mathcal L_{\mathrm c})\), because \(\pi(g^{-1})\mathcal L_{\mathrm c}\subset\mathcal L\).
The vector \(\Psi_{\mathrm F}\) is cyclic for \(\mathcal M(\mathcal L_{\mathrm c})\): the derivatives at \(t=0\) of the vectors \(\mathcal V(t_1h_1+\dots+t_nh_n)\Psi_{\mathrm F}\) with \(h_j\in\mathcal L_{\mathrm c}\) span the symmetric tensors over \(\mathcal L_{\mathrm c}+\mathrm i\mathcal L_{\mathrm c}\), which is dense.
These are the hypotheses of the operator-algebraic form of the theorem~\cite[Theorem~3.7]{MorinelliNeeb2023Euler}.
Hence, if a von Neumann algebra \(\mathcal M\) on that Fock space has \(\Psi_{\mathrm F}\) cyclic and separating, satisfies the same regularity, and has \(\ln\Delta_{\mathcal M}=2\pi\mathrm i\,\mathrm d\Gamma_{\mathrm F}(\mathfrak y)\) with \(\mathfrak y\in\mathfrak g_-\), then \(\mathfrak y=\pm E_0+\gamma_2E_2+\gamma_3E_3\) as above.
The algebra \(\mathcal M_0\) realizes the upper sign and its commutant the lower one, with \(J_{\mathcal L}\mathcal L_{\mathrm c}\) in place of \(\mathcal L_{\mathrm c}\).

With the normalization of Equation~\eqref{eq:appB-BW}, where a modular Hamiltonian is \(2\pi\) times the boost charge, an identification of \(K_0\) in this sector must therefore show that \(2\pi K_0=-\ln\Delta_{\mathcal M}\) for such an \(\mathcal M\).
If \(K_0\) is \(\mathrm d\Gamma_{\mathrm F}\) of an operator in the span of \(X_0,X_2,X_3\), this is equivalent to the one-particle identity
\[
K_0=\mathrm d\Gamma_{\mathrm F}(k),\qquad k=-\frac1\ell\bigl(\pm X_0+\gamma_2X_2+\gamma_3X_3\bigr)\ \text{on }\mathcal H_-,
\]
for real \(\gamma_2,\gamma_3\); for the upper sign and \(\gamma_2=\gamma_3=0\), \(k\) is the Weyl quantization of \(\zeta\cdot p\).
The classification says nothing about charges outside the span of the \(X_k\), such as \(C_{(0,1)}\) or \(\ln h_{\mathrm P}\).
The comparison itself needs data the matrices do not yet supply.
\(H_{\mathrm{quad}}\) is not specified for this background, and the formula for \(K_0\) is written for constant \(\Theta\), whereas here the bivector \(\ell c_{kl}{}^mX_m\) is an operator.
Through the trace, \(K_0\) is a functional of the matrices; for \(H_{\mathrm{quad}}\) quadratic in matrix fluctuations it is a quadratic form on a fluctuation space built from operators on \(\mathcal H\), not from \(\mathcal H\) itself.
A comparison therefore needs a quadratic fluctuation Hamiltonian \(H_{\mathrm{quad}}\) about this background, an isometry from \(\mathcal H_-\) into the one-particle space of the fluctuations that intertwines the actions of \(G_-\) and carries \(\mathcal L\) to the standard subspace of that space, and the one-particle operator of \(K_0\) restricted to its image.
Since the theorem holds for every unitary representation with discrete kernel, the classification applies on that space if \(G_-\) acts there unitarily with discrete kernel and the regularity hypothesis holds there.
These are exact Lie-algebraic and operator computations on \(\mathcal H\), an explicit construction of a cyclic subspace, and applications of the cited theorems.
They do not define \(H_{\mathrm{quad}}\), compute \(K_0\) or compare it with \(X_0\), and they do not derive the vacuum or treat fluctuations.
They do not identify \(\mathcal L_{\mathcal H}\), \(\mathcal M_0\) or their modular Hamiltonians with \(H_D\) of Definition~\ref{def:rhoD} or with \(U_{\mathrm{ent}}\) of Definition~\ref{def:Uent}, do not derive the dictionary assumption, and close nothing in Problem~A.
"""
p = os.path.join(D, 'payload_src_r1.tex')
data = SRC.encode('utf-8')
assert b'\r' not in data and not data.startswith(b'\xef\xbb\xbf')
open(p, 'wb').write(data)
print('wrote %s sha1 %s %d B, %d backslashes' % (p, hashlib.sha1(data).hexdigest(), len(data), data.count(b'\\')))
