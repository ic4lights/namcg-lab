# Proposal 179-a-rank4-k0-charge-structural, round 2

## Changes from r1

The changes are wording only. The mathematics, the claims, the anchor, the citations, the refs and the bibliography entry are the same as in r1. Each change below was applied exactly once by `edit179_r2.py`, starting from the pinned r1 source (`payload_src_r1.tex`, sha1 `27865790d3efa52cfcf23bd7617f41287f084941`). Stale-text controls confirm that none of the r1 wording survives.

| Finding | Disposition |
|---|---|
| m1 (requirement sentence treated regularity as necessary) | Replaced by the gatekeeper's R1/R2 snippet **verbatim**: the requirement is stated for a von Neumann algebra 𝓜 with Ψ_F cyclic and separating, the classification is said to constrain it only for regular 𝓜, and the equivalence with dΓ_F(k) is stated "For such a regular 𝓜". |
| m2 (BW normalization) | Same snippet: "Equation~\eqref{eq:appB-BW} at \(\kappa=1\)". appB L130–131 defines κ as the surface gravity, "equal to 1 in standard Rindler". |
| m3 (cone control wording) | Replaced by the R3 snippet **verbatim**: "Without the cone the inclusion fails: …". |
| m4 (optional: explicit regularity) | **Adopted**, with one notation change. "satisfies the same regularity" becomes "is regular, in that Ψ_F is cyclic for ⋂_{g∈𝒪_𝓜} Γ_F(π(g)) 𝓜 Γ_F(π(g))^* for some identity neighbourhood 𝒪_𝓜 of G₋". The intersection is set as a display (right-margin discipline). See D-r2-1 for why it is 𝒪_𝓜 and not N. |
| m4 (Fock-cyclicity citation; local γ_k) | Left unchanged, as instructed. The review rates both as acceptable. |

**Exact payload diff r1 → r2** (`diff payload_src_r1.tex payload_src_r2.tex`; all other lines are byte-identical):

```
26c26
< The cone is needed: a support point at \((\varsigma,\upsilon)=(1/2,10)\) is moved to \(\varsigma<0\) by \(b=-\mathrm i/5\).
---
> Without the cone the inclusion fails: a support point at \((\varsigma,\upsilon)=(1/2,10)\) is moved to \(\varsigma<0\) by \(b=-\mathrm i/5\).
46c46,50
< Hence, if a von Neumann algebra \(\mathcal M\) on that Fock space has \(\Psi_{\mathrm F}\) cyclic and separating, satisfies the same regularity, and has \(\ln\Delta_{\mathcal M}=2\pi\mathrm i\,\mathrm d\Gamma_{\mathrm F}(\mathfrak y)\) with \(\mathfrak y\in\mathfrak g_-\), then \(\mathfrak y=\pm E_0+\gamma_2E_2+\gamma_3E_3\) as above.
---
> Hence, if a von Neumann algebra \(\mathcal M\) on that Fock space has \(\Psi_{\mathrm F}\) cyclic and separating, is regular, in that \(\Psi_{\mathrm F}\) is cyclic for
> \[
> \bigcap_{g\in\mathcal O_{\mathcal M}}\Gamma_{\mathrm F}(\pi(g))\,\mathcal M\,\Gamma_{\mathrm F}(\pi(g))^*
> \]
> for some identity neighbourhood \(\mathcal O_{\mathcal M}\) of \(G_-\), and has \(\ln\Delta_{\mathcal M}=2\pi\mathrm i\,\mathrm d\Gamma_{\mathrm F}(\mathfrak y)\) with \(\mathfrak y\in\mathfrak g_-\), then \(\mathfrak y=\pm E_0+\gamma_2E_2+\gamma_3E_3\) as above.
49,50c53,54
< With the normalization of Equation~\eqref{eq:appB-BW}, where a modular Hamiltonian is \(2\pi\) times the boost charge, an identification of \(K_0\) in this sector must therefore show that \(2\pi K_0=-\ln\Delta_{\mathcal M}\) for such an \(\mathcal M\).
< If \(K_0\) is \(\mathrm d\Gamma_{\mathrm F}\) of an operator in the span of \(X_0,X_2,X_3\), this is equivalent to the one-particle identity
---
> With the normalization of Equation~\eqref{eq:appB-BW} at \(\kappa=1\), where a modular Hamiltonian is \(2\pi\) times the boost charge, an identification of \(K_0\) with a modular Hamiltonian in this sector must show that \(2\pi K_0=-\ln\Delta_{\mathcal M}\) for a von Neumann algebra \(\mathcal M\) with \(\Psi_{\mathrm F}\) cyclic and separating; the classification constrains this only when \(\mathcal M\) satisfies the regularity hypothesis.
> For such a regular \(\mathcal M\), if \(K_0\) is \(\mathrm d\Gamma_{\mathrm F}\) of an operator in the span of \(X_0,X_2,X_3\), the identification is equivalent to the one-particle identity
```

**Consistency of the m4 wording with the theorem and with 𝓜₀.**
- The m4 condition is (Reg) of Morinelli–Neeb Thm 3.7 as the review transcribed it from p. 29 ("Ω is cyclic for 𝓜_N = ∩_{g∈N} U(g)𝓜U(g)^{−1}"), with U = Γ_F∘π and N = 𝒪_𝓜. Γ_F(π(g)) is unitary, so U(g)^{−1} = Γ_F(π(g))^*.
- 𝓜₀ satisfies it with 𝒪_𝓜 = 𝒪 ∩ G₋. That set is an identity neighbourhood of G₋ because 𝒪 is open and contains the identity. For g ∈ 𝒪 ∩ G₋, the payload's existing sentence gives 𝓜(𝓛_c) ⊂ Γ_F(π(g))𝓜₀Γ_F(π(g))^*, so 𝓜(𝓛_c) lies in the intersection, and Ψ_F is cyclic for 𝓜(𝓛_c). The text therefore asserts nothing new about 𝓜₀.
- "Regular" in the R1 snippet ("satisfies the regularity hypothesis", "For such a regular 𝓜") now points back to the condition just displayed. This removes the r1 ambiguity at its source.

## Result

Unchanged from r1, except the K₀ requirement is now worded as the review asks.
- **Requirement.** Under eq:appB-BW at κ = 1, an identification of K₀ with a modular Hamiltonian in this sector must show 2πK₀ = −ln Δ_𝓜 for some 𝓜 with Ψ_F cyclic and separating.
- **Where the classification applies.** It constrains 𝓜 only when 𝓜 is regular in the stated (Reg) sense. For such 𝓜, and K₀ ∈ dΓ_F(span{X₀, X₂, X₃}), this is equivalent to K₀ = dΓ_F(k) with k = −(1/ℓ)(±X₀ + γ₂X₂ + γ₃X₃) on 𝓗₋.

**Established (exact, unchanged from r1):**
- L1: the Euler elements are ±E₀ + [𝔤,𝔤]. They form two Ad-orbits that no automorphism relates, τ_{E₀} = Ad e^{πE₁} is inner, and 𝔤₋ has the same Euler set.
- L2: hypothesis (b) holds in the Remark 3.2 form, with 𝓛_c (the cone ς > 1 + |υ|) and 𝒪 = {|b| < min(1,|a|)}. It holds for 𝓛 under G₋ and for 𝓛_𝓗 = 𝓛 ⊕ π(0,−1)𝓛 under G_π. Without the cone the inclusion fails, shown by the control (1/2, 10) with b = −i/5.
- L3: (Uni), (M), (Fix), (Mod) and (Reg) of Thm 3.7 hold for (G₋, Γ_F∘π, 𝓜₀, Ψ_F) and for 𝓜₀′.

**Conditional on Morinelli–Neeb Thm 3.1/3.7, unchanged from r1:**
- C1/C2: a regular modular generator in span{X_k} is ±X₀ up to conjugation by translations, and the coefficient 2π/ℓ is fixed.

**Not established, unchanged:**
- H_quad;
- K₀ at noncentral Θ;
- the G₋-intertwiner into a fluctuation one-particle space;
- charges outside span{X_k};
- the vacuum;
- any H_D or U_ent identification.

Problem A stays "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

## Target and status

Unchanged from r1, and re-confirmed at the PRE pins below.
- Problem A (appH `sec:status-A`), verbatim: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." ch17 L378 is consistent.
- Original target: the appH Missing step, an error-controlled identification, for the general matrix model, of the inclusion generated by K₀ with H_D or U_ent.
- Sub-step addressed: appH L45–46, the structural half.
- Classification: PROGRAMME-CONDITIONAL structural sub-lemma.

## Source reading

Digest plus targeted reads; this is not a full scan. The package changes no definition, assumption, scope or status passage.
- **PRE re-hashed.** Both pins match.
  - appH: `90965513e28a9f7c50292fdbce09c8c4dffe3717`, 1,099,215 B.
  - bib: `4dedf199ac2cd2cc2a27206992862d8af826d25c`, 42,375 B.
- **New reads this round:**
  - appB L116–131: eq:appB-BW, where κ is the surface gravity, "equal to 1 in standard Rindler".
  - sec:status-A uses of \(N\): 13, all the matrix size, so the neighbourhood is not called N.
  - sec:status-A uses of \kappa: 30, all with other meanings (structure constant, deformation parameter). κ is not a new symbol in the payload: it occurs once, tied to eq:appB-BW in the same clause.
- review-r1.md was read in full.
- No file was unreadable.

## Research and reasoning

No new mathematics; see r1 §§1–8. The only reasoning added this round is the m4 consistency check in "Changes from r1".

## Claim classification

As in r1, with these rows reworded:

| Claim | Class |
|---|---|
| 2πK₀ = −ln Δ_𝓜 for some 𝓜 with Ψ_F cyclic and separating, as the required identity | conditional on eq:appB-BW at κ = 1 and the L26 reading |
| the classification constrains this only for regular 𝓜 (m4 (Reg) form) | conditional on Morinelli–Neeb Thm 3.7 (read) |
| K₀ = dΓ_F(k) with the displayed k | conditional on regular 𝓜, K₀ ∈ dΓ_F(span{X₀, X₂, X₃}), and the above |
| without the cone the inclusion fails (control) | established (numeric control C2/C6 in r1; gatekeeper reproduced ς = −1.5) |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex` only.
- **Placement.** One new paragraph, inserted directly before the unique two-line anchor, immediately after the item-176 closer "…close nothing in Problem~A.":

```
\paragraph{Missing step.}<CRLF>
An error-controlled identification of the algebraic inclusion generated
```

- The single-line form of the anchor has 9 hits; the two-line form has 1.
- Nothing is removed or replaced in the existing text.
- **Refs (all verified):** `def:rhoD` (ch06), `def:Uent` (ch06), `eq:appB-BW` (appB L125).
- **New labels:** none.
- **Citations:** `MorinelliNeeb2023Euler` ×5.
- **Bib:** unchanged from r1. Append CRLF + `bib179.bib`, giving POST `998b517f4569af2a6923c067ed5ec48f603ab4f3` (42,597 B), which is the r1 artefact `bib-spliced-r1.bib`, reused rather than regenerated.
- **INS** = the CRLF form of the block below plus one blank separator line: `payload-r2.bin`.

```latex
\paragraph{Euler elements of the rank-\(4\) algebra and the charge of its modular flows.}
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
Without the cone the inclusion fails: a support point at \((\varsigma,\upsilon)=(1/2,10)\) is moved to \(\varsigma<0\) by \(b=-\mathrm i/5\).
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
Hence, if a von Neumann algebra \(\mathcal M\) on that Fock space has \(\Psi_{\mathrm F}\) cyclic and separating, is regular, in that \(\Psi_{\mathrm F}\) is cyclic for
\[
\bigcap_{g\in\mathcal O_{\mathcal M}}\Gamma_{\mathrm F}(\pi(g))\,\mathcal M\,\Gamma_{\mathrm F}(\pi(g))^*
\]
for some identity neighbourhood \(\mathcal O_{\mathcal M}\) of \(G_-\), and has \(\ln\Delta_{\mathcal M}=2\pi\mathrm i\,\mathrm d\Gamma_{\mathrm F}(\mathfrak y)\) with \(\mathfrak y\in\mathfrak g_-\), then \(\mathfrak y=\pm E_0+\gamma_2E_2+\gamma_3E_3\) as above.
The algebra \(\mathcal M_0\) realizes the upper sign and its commutant the lower one, with \(J_{\mathcal L}\mathcal L_{\mathrm c}\) in place of \(\mathcal L_{\mathrm c}\).

With the normalization of Equation~\eqref{eq:appB-BW} at \(\kappa=1\), where a modular Hamiltonian is \(2\pi\) times the boost charge, an identification of \(K_0\) with a modular Hamiltonian in this sector must show that \(2\pi K_0=-\ln\Delta_{\mathcal M}\) for a von Neumann algebra \(\mathcal M\) with \(\Psi_{\mathrm F}\) cyclic and separating; the classification constrains this only when \(\mathcal M\) satisfies the regularity hypothesis.
For such a regular \(\mathcal M\), if \(K_0\) is \(\mathrm d\Gamma_{\mathrm F}\) of an operator in the span of \(X_0,X_2,X_3\), the identification is equivalent to the one-particle identity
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
```

(The block above is byte-identical to `payload_src_r2.tex`, sha1 `b0ba34352d99f2cf7b0e06c1c757be915cbcf415`, 11,363 B, LF. This was checked at assembly time.)

**Stale passages elsewhere:** none. The payload is a new paragraph, and no existing passage restates it.

## Verification scripts

All scripts run from the repo root. r1 scripts (`euler179_sym.py`, `emit179_r1.py`, `make179.py`) are unchanged and still reproduce r1. No `fix_*.py` was re-run.

| Script | Purpose |
|---|---|
| `edit179_r2.py` | Pins the r1 source; applies R3, R1/R2 and m4 exactly once each (raw strings); stale-text guard with control; writes `payload_src_r2.tex` |
| `make179_r2.py` | PRE pins, anchor checks, kit guards plus 13 item guards with positive controls, escape-survival, 39 required tokens with 15 controls, stale-r1-wording guard with control, refs/cites, notation collision (15 symbols) with controls, the \(N\)/\kappa notation check, splice; bib POST recomputed and asserted equal to `bib-spliced-r1.bib` |

**Reproduction pack:**

```
python proposals/179-a-rank4-k0-charge-structural/edit179_r2.py
  -> r1 source pin OK: sha1 27865790d3efa52cfcf23bd7617f41287f084941 10896 B
     R3 applied exactly once (old 123 B -> new 141 B)
     R1R2 applied exactly once (old 393 B -> new 634 B)
     m4 applied exactly once (old 38 B -> new 246 B)
     stale-text (6): CLEAN ; CTRL-FIRED stale-text
     backslash count: r1 821 -> r2 859 (delta +38 matches edits)
     payload_src_r2.tex: sha1 b0ba34352d99f2cf7b0e06c1c757be915cbcf415 11363 B

python proposals/179-a-rank4-k0-charge-structural/make179_r2.py   (output saved: make179-r2.out)
  -> payload guards: CLEAN ; 69 CTRL-FIRED lines ; 3 negative controls silent
     escape-survival: CLEAN ; backslash count: source 859 = payload 859
     CTRL-FIRED escape-survival (\bigcap -> control byte) ; (\kappa -> control byte)
     required-tokens (39): CLEAN ; stale-r1-wording (6): CLEAN
     notation-collision (15 new symbols vs sec:status-A of PRE): CLEAN
     plain \(N\) in sec:status-A: 13 uses (matrix size) ... payload uses of \(N\): 0
     \kappa: 30 uses in sec:status-A (other meanings); payload uses it once, tied to eq:appB-BW: True
     BIB ... POST 42597 B (sha1 998b517f4569af2a6923c067ed5ec48f603ab4f3) == bib-spliced-r1.bib
     PRE   sha1 90965513e28a9f7c50292fdbce09c8c4dffe3717  1099215 B
     INS   sha1 271a7b3fcf4e05f63c77197541aa153915be6cc7  11432 B  CRLF=68
     POST  sha1 933c6dcb66bcb2906917f98bc5a52d4cb315f2b0  1110647 B
     anchor PRE line 1255, POST line 1323 ; payload POST lines 1255-1322
     POST recomputed by slicing and by replace(anchor, INS+anchor): OK

python scripts/payload_kit.py selftest
  -> SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)

python scripts/payload_kit.py cert <scratch-outside-repo> \
    chapters/appH-microscopic-proofs.tex=proposals/179-a-rank4-k0-charge-structural/appH-spliced-r2.tex \
    bib/namcg.bib=proposals/179-a-rank4-k0-charge-structural/bib-spliced-r1.bib \
    --probe "Euler elements of the rank" --probe "Without the cone the inclusion fails"
  (output saved: cert179-r2.out; run over the current working tree, items 176/178 uncommitted)
  -> 933c6dcb66bcb2906917f98bc5a52d4cb315f2b0 chapters/appH-microscopic-proofs.tex (1110647 B)
     998b517f4569af2a6923c067ed5ec48f603ab4f3 bib/namcg.bib (42597 B)
     sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
     undefined citations: 0, undefined references: 0, multiply defined: 0
     bibtex Warning--: 0
     Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
     Output written: 513 pages
     probe 'Euler elements of the rank': 1 ; probe 'Without the cone the inclusion fails': 1
     git diff --check rc=0 ; control FIRED ; scratch trees removed: True
     CERT PASS
```

The right-margin scan shows 0 Overfull \hbox in total, so none above 2 pt. The R1 snippet's long sentence and the m4 display needed no splitting.

## Decisions Taken

- **D1–D5:** as in r1, unchanged.
- **D-r2-1 (m4 notation).** The neighbourhood is named \(\mathcal O_{\mathcal M}\), not the review's N.
  - Reason: \(N\) occurs 13 times in sec:status-A as the matrix size, so a bare N would collide.
  - Using 𝒪_𝓜 echoes 𝒪, the neighbourhood that realizes the condition for 𝓜₀.
  - Rejected alternatives: N (collision); reusing 𝒪 (wrong, because the condition quantifies over *some* neighbourhood, not the fixed 𝒪).
- **D-r2-2 (m4 layout).** The intersection is set as a display. The inline form would exceed the kit's 90-byte inline limit and risk a margin breach.
- **D-r2-3 (κ).** Kept verbatim from the R1/R2 snippet. κ is used elsewhere in sec:status-A with other meanings, but here it is scoped by "Equation~\eqref{eq:appB-BW} at \(\kappa=1\)" in the same clause, and appB defines it as the surface gravity. No rename.
- **D-r2-4 (m4 citation/notation items).** As instructed, no citation is added for Fock cyclicity, and γ_k is unchanged.

## Milestone assessment

Routine, as in r1 and the r1 review: a PROGRAMME-CONDITIONAL structural sub-lemma.

## Status-label recommendation

None. Problem A is unchanged (OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL). The other critical-path labels (B, C, D1, E, F, G-derived, N) are untouched.

## Author decision needed

None.

## Remaining open step

Unchanged from r1. The avenues, ranked derivation-first:
1. **Fluctuation one-particle space with a G₋ action.** Define H_quad and an intertwiner from 𝓗₋. The classification transfers once (b) is checked there.
2. **K₀ at noncentral Θ.**
3. **The sl(2,ℝ) extension through C_{(0,1)}.**
4. **Other representations of G_π.** Bottom of the list: only the same answer is expected.

## Special instructions for the gatekeeper

- **Confirm the R1/R2 and R3 text is your snippet verbatim.** The required-token lines in `make179_r2.py` contain the two snippet sentences in full.
- **Confirm the m4 display matches (Reg) of Thm 3.7**, and that 𝓜₀ satisfies it with 𝒪_𝓜 = 𝒪 ∩ G₋. See "Changes from r1".
- **Check the scope of κ.** κ appears once, tied to eq:appB-BW.
- **Must not be asserted** (as in r1):
  - that K₀ is computed or equals anything;
  - that regularity is required of a physical identification;
  - that the classification covers charges outside span{X_k};
  - any H_D or U_ent identification.
