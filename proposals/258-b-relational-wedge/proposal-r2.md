# Proposal 258-b-relational-wedge, round 2

Round 2 answers review-r1 (ACCEPT WITH REQUIRED REVISIONS | none | none | first | OPEN 0/2). The gatekeeper's snippets (a)-(d) and the F3 notation fix are applied **verbatim**. The only addition is a whitespace-only source reflow of one over-long source line, which leaves the typeset text unchanged. I found no snippet to be wrong, and I re-checked each against its source (see "Response to review-r1"). No mathematics in the payload changed. F5 is answered in the pack only. The appH L6944 observation is recorded as a separate follow-up and is not folded in.

## Response to review-r1

| Finding | Severity | Action in r2 | Where |
|---|---|---|---|
| F1 | major | (a): the KSG sentences are replaced verbatim. The KSG polar cap is now named as a Jordan-type cut, so its extensivity is a property of the matrix-basis regulator. The L_UV² form is stated to rest on the proper-time limits, and its persistence under a matrix-algebra regulator is stated as not shown. (b): "with no condition relating the size of D to Θ" is split. The identification needs no condition; dominance of the term needs size(D) ≫ inverse proper-time limits. | payload part (iii), last sentences; *Slice* part, last sentence |
| F2 | major | (c) applied verbatim. "realises … the cut by spectral projections of the coordinate matrices in Section sec:ch6-modular" is withdrawn and replaced by: the projections are those of the commuting J_μ, not of the X^μ named in sec:ch6-modular; a spectral projection of one X^μ gives the blocks treated below. ch06 is untouched. Result, R1 and D3 below are corrected to match. | payload first part, last sentence |
| F3 | minor | `1_{D\times\mathbb R}(J_1,J_3,J_4)` becomes `1_D(J_1,J_3,J_4)` | *Slice* part |
| F4 | minor | (d): "the entropy of 𝒜^J_D, summed …" becomes "the replica entropy of 𝒜^J_D, summed …" | *Slice* part |
| F5 | minor, pack only | No payload action. E1 is strengthened by the new `verify_258_r2_E.py`. It uses a band-limited translation by a **non-integer** shift θ₂\|k₄\|/2 (fractional parts up to 0.32 sites), so the shift is no longer rounded to whole sites. It checks that U_a is real, orthogonal (hence symplectic, acting identically on φ and π) and commutes with the Gaussian operator, and that the shifted half-ring entropy is equal (1e-8). Two controls: an inhomogeneous mass (diff 0.0096 at θ=0.7, −0.0190 at θ=1.3, so the value now depends on θ), and an orthogonal map that does not commute with K (diff 2.0075). This remains a lattice illustration; the planar claim rests on the analytic argument, R4. | pack |
| Observation (appH L6944, Problem G exit (i)) | not a finding | Recorded as a follow-up for a separate Problem G package; no edit here. The r1 wording "realises it without the dictionary" is withdrawn in line with F2. Transfer statement: at the constant block, the Jordan cut gives a dictionary-free spectral cut by the commuting J_μ, which exit (i) can use. | "Remaining open step" |

### r1 → r2 payload diff (LF source)

| # | r1 text | r2 text | Finding |
|---|---|---|---|
| 1 | "…without a chart and without Assumption~\ref{ass:dictionary}, and it realises at this background the cut by spectral projections of the coordinate matrices in Section~\ref{sec:ch6-modular}." | "…without a chart and without Assumption~\ref{ass:dictionary}. Its projections are those of the commuting \(J_\mu\), not of the \(X^\mu\) named in Section~\ref{sec:ch6-modular}; a spectral projection of one \(X^\mu\) on the space on which the matrices act gives the blocks treated below." | F2 (c) |
| 2 | "in the range of \(1_{D\times\mathbb R}(J_1,J_3,J_4)\)" | "in the range of \(1_D(J_1,J_3,J_4)\)" | F3 |
| 3 | "the \(\LUV^2\) term of the entropy of \(\mathcal A^J_D\), summed over the components" | "the \(\LUV^2\) term of the replica entropy of \(\mathcal A^J_D\), summed over the components" | F4 (d) |
| 4 | "for every smooth bounded \(D\), with no condition relating the size of \(D\) to \(\Theta\)." | "for every smooth bounded \(D\). The identification needs no condition relating the size of \(D\) to \(\Theta\); that this term dominates requires the size of \(D\) to be large compared with the inverse proper-time limits." | F1 (b) |
| 5 | "Such an entropy is extensive, as found for regions of the fuzzy sphere defined through the symbol map, where it grows linearly in the matrix size~\cite{KSG}. The entropy of \(\mathcal A^J_D\) is regulated on the cover by the proper-time limit, not by a truncation of the matrix basis, and the extensive growth does not arise there." | snippet (a) verbatim: "…as found on the fuzzy sphere for the polar cap defined through the symbol map, where it grows linearly in the matrix size~\cite{KSG}. That cap is the set of matrix elements \(\lvert m_1\rangle\langle m_2\rvert\) with \(m_1+m_2\) above a threshold, a cut by the Jordan action of a coordinate matrix, so the extensive growth there is a property of the regulator given by the matrix basis. The form of the \(\LUV^2\) term of \(\mathcal A^J_D\) above rests on the proper-time limits of the preceding paragraph; whether it persists when the regulator is supplied by the matrix algebra is not shown." | F1 (a) |
| 6 | line break after "as found" / "in the matrix" | whitespace-only reflow: the 180-character source line produced by splicing snippet (a) is split into lines of 101 and 107 characters; typeset text identical | right-margin hygiene of the source |

Every other byte of the payload is identical to r1. `make_payload_r2.py` applies each edit as an exact-once replacement on `payload_src_r1.tex` and asserts count 1; its output is in `make_payload_r2.out`.

**Checks on the snippets before applying them.**
- **(a).** I re-read the KSG body (gatekeeper's pdftotext extract, L513-547). The cap is "the set of matrix elements {⟨m₁|·|m₂⟩ | m₁+m₂ > 2j cos α}" (L547), and the entropy "grows linearly with N" (L16).
  - On HS, J_z|m₁⟩⟨m₂| = ½(L_{L_z}+R_{L_z})|m₁⟩⟨m₂| = ½(m₁+m₂)|m₁⟩⟨m₂|, so the cap is 1_{(j cos α, ∞)}(J_z), a half-line Jordan projection of the coordinate matrix L_z.
  - The snippet is therefore correct, and F1's point holds: the "escape" in r1 was by the regulator hypothesis H_Λ, not by the kind of cut. "The preceding paragraph" in (a) refers, as everywhere in this payload, to the item-257 paragraph, which states the proper-time limits.
- **(b).** The identification and the s⁻¹ heat-trace coefficient are ℓ-independent. Dominance of the Λ²A term over the ℓ-scaled log/finite terms needs Λℓ ≫ 1. Correct as written.
- **(c).** Correct. ch06 L127-129 names spectral projections of X̂^μ. My part (i) shows that a projection 1_I(X¹) gives blocks with no slice field, so "realises" contradicted (i).
- **(d)/F3.** Correct. The ghost and gauge-fixed components give a weighted replica quantity, as in 257. The index set of 1_D is three-dimensional.

## Result

**Established (exact operator algebra; unchanged from r1).** On the fluctuation space (Hilbert-Schmidt matrices φ), set J_μ = ½(L_{X^μ}+R_{X^μ}) and ad_μ = L_{X^μ}−R_{X^μ}. For all matrices, with C^{μν} = [X^μ,X^ν]:

- [J_μ,J_ν] = ¼ad_{C^{μν}};
- [J_μ,ad_ν] = ½(L_C+R_C);
- [ad_μ,ad_ν] = ad_C.

At the constant block C = iΘ is central, so:
- the J_μ commute;
- the Weyl map intertwines J_μ with multiplication by x^μ exactly, and ad_μ with iΘ^{μν}∂_ν;
- the joint spectral projection 1_R(J) is the image of the indicator of R, for every Borel R.

This is a chart-free, dictionary-free cut of the fluctuation space. **Corrected in r2 (F2):** the projections are those of the commuting J_μ (acting on HS), not of the X^μ named in `sec:ch6-modular`. A spectral projection of one X^μ on the space on which the matrices act gives the target-space blocks, which behave differently (part (i)). This package does not claim to realise the ch06 prescription.

**Positive identification (conditional only where item 257 is).** Let D ⊂ Π = {x²=0} be smooth and bounded, and let 𝒜^J_D be generated by the time-zero fields and momenta in the range of 1_D(J₁,J₃,J₄).
- At the constant block, 257's doubled data equal the data.
- 257's ρ_D is therefore the reduced vacuum state on 𝒜^J_D, and its Rényi traces are 257's cover integrals.
- Under H_loc and H_Λ, the L_UV² term of the **replica** entropy (F4) of 𝒜^J_D is A_G(∂D)Σ_s w_s tr𝕀_s Λ_s²/(48π), for every smooth bounded D.

**Corrected in r2 (F1b):** the identification needs no condition relating the size of D to Θ. That this term dominates requires size(D) ≫ the inverse proper-time limits; for Λ ~ L_UV this means ℓ ≫ Θ^{1/2}.

**Selection and target-space comparison (exact plus numerical; unchanged).**
- Only c = 0 in J₁ + c·ad₁ preserves time-zero fields.
- X¹-interval blocks contain no slice field.
- Planar space-space blocks are unitarily equivalent to the Jordan half-space for translation-commuting regularisations.
- MI: block ≤ Jordan, and the ratio h(θ₂/δ²) is non-increasing with h(0) = 1.
- The disc in-in block, with only the matrix basis as cutoff, has S ∝ M.

**Corrected in r2 (F1a): the KSG reading.** The KSG polar cap {|m₁⟩⟨m₂| : m₁+m₂ > 2j cos α} is a half-line projection of J_z, so it is itself a Jordan-type cut. Its extensive entropy is a property of the matrix-basis regulator, not of block-versus-Jordan. Whether the L_UV² form of 𝒜^J_D's entropy survives when the regulator is supplied by the matrix algebra (rather than by the external proper-time limits H_Λ) is **not shown**. It is now the first-ranked open avenue.

**Bounded (nonconstant Θ; unchanged).** [J_μ,J_ν] = ¼ad_C ≠ 0, which is first order in Θ∂Θ in the Poisson limit. The construction needs further data (a constant-Θ canonical pair) and is not constructed.

**Not established.**
- Problem B stays open, and `ass:EE` and stationarity are not derived.
- H_loc and H_Λ remain hypotheses.
- The diamond reading uses `ass:emergent-op` and `ass:lorentzian`.
- Not treated: the gauge invariance and centre of 𝒜^J_D, Moyal/interaction corrections, nonconstant backgrounds.
- The coefficient is F-gated.

## Target and status

- **Problem B, ledger, verbatim:** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **Missing step:** δS_D = 0 for fixed-volume variations, the area contribution, and its relation to the emergent metric.
- **ch17, sequence item 5:** "derive the fixed-volume tensor-block stationarity from the microscopic action".
- **ch17 completion clause:** B is a lemma: `ass:EE` is no longer an assumption, the non-conformal tensor block is included, and `ass:dictionary` is not invoked.
- **ch17:** a derivation still using `ass:dictionary` is DERIVED only after A.
- **appH F-gate:** the coefficient depends on Problem F.
- **Edge:** `B.relational-wedge`, the cut-sector relaxation ranked first in review-257-r2.
- **This package's output is PROGRAMME-CONDITIONAL.**
- **Discrepancies:** none between appH and ch17. The critical-path set A, B, C, D1, E, F, G-derived, N was re-derived in r1 from ch17 L650-712 and the appH ledger labels. r2 changes no passage that bears on it.

## Source reading

- **Mode:** digest + targeted reads (not a full scan). The r1 reading list stands; see proposal-r1.md, "Source reading".
- **Re-read for r2:**
  - review-r1.md in full;
  - payload_src_r1.tex in full;
  - the KSG body extract, L1-30 and L513-561 (cap definition, L547);
  - verify_258.py, E section L97-121.
- **Re-hashed live pins at r2 start and after all runs:**
  - appH sha1 b06c801a20df0400a88c6faff418020fa58f65dc, 1,451,393 B (= PRE);
  - bib sha1 79a2d7dcac7824fde02fadbddb06d0afc9c9e68c, 42,924 B.
  - `git status` is unchanged apart from this folder.
- **Labels used** are unchanged from r1, and the generator re-verifies them:
  - `ass:EE`, `ass:dictionary`, `ass:emergent-op`, `ass:lorentzian`;
  - `eq:LUV-def`, `sec:ch6-modular`, `sec:status-A`.
- **Unreadable files:** none.

## Research and reasoning

The mathematics in R1-R6 of proposal-r1.md is unchanged and was re-derived by the gatekeeper. r2 makes only the following corrections, each tied to a finding.

**R1, correction (F2).** r1's paragraph "Relation to ch06" is withdrawn. ch06 L127-129 speaks of "spectral projections of X̂^μ", that is, of operators on H.
- Read literally, Q = 1_I(X¹) gives target-space blocks QφQ.
- By R3 these contain no time-zero field, so they cannot be the Jordan cut.
- The Jordan projections are projections of different operators, the J_μ on HS(H).
- Whether ch06 should be read as, or amended to, the J-calculus is a definition-level question (3(c)/M5). It is not asserted.

**R2, correction (F1b, F4).**
- **What needs no condition on ℓ.** The identification of 𝒜^J_D's reduced state with 257's ρ_D needs none: at Gaussian order the Jordan cut is exactly local. The s⁻¹ coefficient of the relative heat trace needs none either.
- **Where ℓ enters.** It enters through dominance. The Λ²A(∂D) term dominates the ℓ-scaled logarithmic and finite terms only when Λℓ ≫ 1. For Λ ~ L_UV ~ Θ^{-1/2} this means ℓ ≫ Θ^{1/2}.
- **"Entropy".** For the ghost and gauge-fixed components the summed quantity is 257's weighted replica entropy, not a von Neumann entropy. The payload now says "replica entropy".

**R4, correction (F1a).** From the KSG body (L513-547), the polar cap of angular radius α is the subspace of matrix elements |m₁⟩⟨m₂| with m₁+m₂ > 2j cos α.
- Since L_{L_z}|m₁⟩⟨m₂| = m₁|m₁⟩⟨m₂| and R_{L_z}|m₁⟩⟨m₂| = m₂|m₁⟩⟨m₂|, it follows that J_z|m₁⟩⟨m₂| = ½(m₁+m₂)|m₁⟩⟨m₂|.
- So the cap is 1_{(j cos α, ∞)}(J_z), the fuzzy-sphere analogue of a Jordan half-space for the coordinate L_z ∝ X³.
- KSG's result is therefore that a Jordan-type cut, regulated only by the matrix basis, is extensive (S ∝ N).
- My disc computation tests the FFHS in-in block, not the Jordan cut, so it does not separate the two cuts. Both are extensive when the matrix basis is the only regulator.
- Consequently, the r1 sentence "the Jordan cut escapes it because its regulator is the proper-time limit" was a statement about H_Λ, not about the cut. The L_UV² form rests on H_Λ, and its persistence with a matrix-algebra regulator is open. That is now avenue 1 of "Remaining open step".

**F5 (pack).** `verify_258_r2_E.py` tests the planar-cut equivalence with genuine fractional shifts. On an odd ring, U_a = F⁻¹diag(e^{−ika})F is real (since e^{−ika} is conjugated under k → −k and there is no Nyquist mode) and orthogonal, so it acts identically on φ and π and is symplectic. It is circulant, so it commutes with the circulant Gaussian operator K and fixes the vacuum covariances. The restricted covariances of U_a(half-ring) therefore equal those of the half-ring exactly; the script confirms this to 1e-8. The two controls fire. This is a finite-lattice illustration of the analytic argument (R4 of r1), not a replacement for it.

**Literature.**
- KSG: the r1 abstract-level verification is now upgraded to a body-level check of the cap definition (L547) and the linear growth (L16) in the extract.
- citecheck re-run: `KarczmarekSabellaGarnier2014 VERIFIED doi ok; arxiv ok`.
- FFHS: unchanged (body-verified in r1).

## Claim classification

| # | Claim | Tier |
|---|---|---|
| 1 | Superoperator identities; L = J + ½ad | established (exact, all matrices) |
| 2 | Central Θ: J commute; Weyl intertwining; 1_R(J) is the indicator of R | established (exact) |
| 2′ | The J-projections are not the spectral projections of the X^μ named in ch06; those give target-space blocks (r2, F2) | established (exact, by claim 5) |
| 3 | Jordan of the radial matrix = gf − θ²Δf/4 | established (exact) |
| 4 | Midpoint kernels; c = 0 uniqueness within J₁ + c·ad₁ | established (exact) |
| 5 | X¹-interval blocks contain no slice field | established (exact) |
| 6 | 𝒜^J_D carries 257's ρ_D at the constant block | derivation within the class |
| 7 | L_UV² term of the replica entropy of 𝒜^J_D (r2, F4) | conditional (H_loc, H_Λ); dominance needs Λℓ ≫ 1 (r2, F1b); diamond reading on `ass:emergent-op`/`ass:lorentzian`; coefficient F-gated |
| 8 | Planar blocks unitarily equivalent to Jordan | established (exact); lattice illustration with fractional shifts (r2, F5) |
| 9 | MI ratio h(θ₂/δ²): non-increasing, h(0) = 1 | established (exact) |
| 10 | Disc in-in block S ∝ M with the matrix basis as the only regulator | numerical |
| 11 | The KSG cap is a Jordan-type cut (J_z half-line); its extensivity is a matrix-basis-regulator property (r2, F1a) | established identity (J_z eigenvalue ½(m₁+m₂)) + literature (body-checked) |
| 11′ | The L_UV² form under a matrix-algebra regulator | unresolved (avenue 1) |
| 12 | Nonconstant Θ: defect ¼ad_C; not constructed | established identity + unresolved step |
| 13 | Problem B closure, `ass:EE` derivation | unresolved |

## Proposed changes

**File 1: `chapters/appH-microscopic-proofs.tex`.**
- One new paragraph, inserted immediately before the unique line `\paragraph{The interface-deformed cone operator (model classification; not closure).}` (PRE L2912, count 1). It sits directly after the item-257 paragraph (PRE L2806); the generator asserts this adjacency.
- Nothing is replaced, all existing text is kept, and no label is added.
- Payload: `payload_r2_crlf.tex`, **sha1 246e163bff785f33fe6067e80aa449ccfbce0586, 9,328 B, 103 CRLF**. LF source: `payload_src_r2.tex`, sha1 9099373f1cf9e48f4fe6004b23fa1a17e8df487a, 9,224 B.
- Expected appH POST: **sha1 d7bb58c25fa587bd7c9a46f5735d19cff76e58ee, 1,460,721 B** (= PRE 1,451,393 + INS 9,328). The anchor moves PRE L2912 → POST L3015, and the payload occupies POST L2912-3014.
- The r1 hashes (INS 20529a2e…, POST 5e0fa39c…) are superseded and must not be used.

```latex
\paragraph{A bounded-region subsystem built from the coordinate matrices: the Jordan cut (derivation within the class; not closure).}
The preceding paragraph does not construct a bounded-region subsystem of the matrix algebra. Keep the constant
block \(\Theta^{12}=\theta_1\), \(\Theta^{34}=\theta_2\), the Gaussian order and the bosonic components of the
paragraph on the R\'enyi trace of the constant-\(\Theta\) state, whose fluctuations \(\phi\) are Hilbert--Schmidt
matrices. For a matrix \(A\) write \(L_A\phi=A\phi\) and \(R_A\phi=\phi A\), and for the coordinate matrices
\[
  J_\mu=\tfrac12\bigl(L_{X^\mu}+R_{X^\mu}\bigr),\qquad
  \mathrm{ad}_\mu=L_{X^\mu}-R_{X^\mu}.
\]
For all matrices, with \(C^{\mu\nu}=[X^\mu,X^\nu]\),
\[
  [J_\mu,J_\nu]=\tfrac14\,\mathrm{ad}_{C^{\mu\nu}},\qquad
  [J_\mu,\mathrm{ad}_\nu]=\tfrac12\bigl(L_{C^{\mu\nu}}+R_{C^{\mu\nu}}\bigr),\qquad
  [\mathrm{ad}_\mu,\mathrm{ad}_\nu]=\mathrm{ad}_{C^{\mu\nu}}
\]
(exact), and \(J_\mu\) commutes with \(\phi\mapsto\phi^\dagger\). The \(X^\mu\) have no joint spectral projections
when \(C^{\mu\nu}\neq0\). At the constant block \(C^{\mu\nu}=\mathrm i\Theta^{\mu\nu}\) is central, so the \(J_\mu\)
commute and \([J_\mu,\mathrm{ad}_\nu]=\mathrm i\Theta^{\mu\nu}\). The Weyl map of that paragraph intertwines
\(J_\mu\) with multiplication by \(x^\mu\), since \(\tfrac12(x^\mu\star f+f\star x^\mu)=x^\mu f\) exactly, and
\(\mathrm{ad}_\mu\) with \(\mathrm i\Theta^{\mu\nu}\partial_\nu\). For every Borel set \(R\subset\mathbb R^4\) the
joint spectral projection \(1_R(J)\) is therefore the image of multiplication by the indicator of \(R\). It is a
cut of the fluctuation space defined by the coordinate matrices alone, without a chart and without
Assumption~\ref{ass:dictionary}. Its projections are those of the commuting \(J_\mu\), not of the
\(X^\mu\) named in Section~\ref{sec:ch6-modular}; a spectral projection of one \(X^\mu\) on the space on which the
matrices act gives the blocks treated below.

\emph{Slice.} Take \(x^2\) as the Euclidean time and \(\Pi\) as the slice \(x^2=0\), as in the preceding
paragraph. Then \(\mathrm{ad}_1=\mathrm i\theta_1\partial_2\) generates the translations of that time, and
\(J_1\), \(J_3\), \(J_4\) commute with it. In the variable \(q\) of \(X^1\), a field at \(x^2=0\) has a kernel
that depends on \(q'\) and \(q''\) only through the midpoint \(\tfrac12(q'+q'')\), on which \(J_1\) acts by
multiplication, and a momentum has a kernel with the same support. Among the operators \(J_1+c\,\mathrm{ad}_1\),
which act on the Fourier mode \(e^{\mathrm ik_2x^2}\) as \(x^1-c\,\theta_1k_2\), only \(c=0\) has half-line
spectral projections that map fields at \(x^2=0\) to such fields; \(c=\pm\tfrac12\) gives the left and right
multiplications. For a smooth bounded region \(D\subset\Pi\) let \(\mathcal A^J_D\) be generated by the fields and
momenta at \(x^2=0\) in the range of \(1_D(J_1,J_3,J_4)\), that is, smeared with test functions
supported in \(D\). At the constant block the coefficient data are invariant under \(P\), so the doubled data of the
preceding paragraph are the data, and the state prepared by the half-space is the vacuum of the free fields of
\(G\) on \(\Pi\). The reduced density matrix of that paragraph, with the region \(D\), is therefore the reduced state
of this vacuum on \(\mathcal A^J_D\) in the standard path-integral representation, and its R\'enyi traces are
the cover integrals used there. Under the
hypotheses of that paragraph, namely its local expansion and its proper-time limits, the \(\LUV^2\) term of the
replica entropy of \(\mathcal A^J_D\), summed over the components with the weights \(w_s\) of that paragraph, is
\[
  \frac{A_G(\partial D)}{48\pi}\sum_sw_s\operatorname{tr}\mathbb I_s\,\Lambda_{\mathrm{UV},s}^2
\]
for every smooth bounded \(D\). The identification needs no condition relating the size of \(D\) to \(\Theta\); that
this term dominates requires the size of \(D\) to be large compared with the inverse proper-time limits.

\emph{Blocks of a projection on the space on which the matrices act.} A projection \(Q\) on that space gives the
block \(Q\phi Q\), the subsystem of~\cite{FlissFrenkelHartnollSoni2025}, and, with \(\bar Q=1-Q\), the part
\(\phi-\bar Q\phi\bar Q\) that includes the off-diagonal blocks. Since \(L_{X^\mu}=J_\mu+\tfrac12\mathrm{ad}_\mu\) and
\(R_{X^\mu}=J_\mu-\tfrac12\mathrm{ad}_\mu\), these differ from the Jordan cut. (i) For \(Q=1_I(X^1)\), the
coordinate paired with the Euclidean time, a midpoint kernel supported in \(I\times I\) vanishes for every interval
\(I\neq\mathbb R\). A midpoint kernel that vanishes on \(\bar I\times\bar I\) vanishes for bounded \(I\), and for a
half-line \(I\) it is a field supported in \(I\). So the block \(Q\phi Q\) contains no field at \(x^2=0\), and no
block of this coordinate defines a bounded region of \(\Pi\). (ii) For \(Q=1_{(0,\infty)}(X^3)\) one has
\(L_{X^3}=x^3-\tfrac12\theta_2k_4\) and \(R_{X^3}=x^3+\tfrac12\theta_2k_4\) on the Fourier mode
\(e^{\mathrm ik_4x^4}\), so the block \(Q\phi Q\) and the part with the off-diagonal blocks are the half-spaces
\(x^3>\pm\tfrac12\theta_2\lvert k_4\rvert\), mode by mode. The translation of each mode by
\(\pm\tfrac12\theta_2\lvert k_4\rvert\) along \(x^3\) is a real symplectic map that commutes with the Gaussian
operator and preserves the vacuum, and it carries the Jordan half-space to these blocks. Their restricted states are
therefore unitarily equivalent, and their entropies agree for every regularisation that commutes with the
translations: for this planar cut, adding the off-diagonal blocks does not change the entropy. For a block
\(Q\phi Q\) and a block \(Q'\phi Q'\) with \(Q'=1_{(-\infty,-\delta)}(X^3)\), the same shifts give each mode the
separation \(\delta+\theta_2\lvert k_4\rvert\). Per unit area of the plane, their mutual information is at most that of the Jordan half-spaces
at separation \(\delta\), and the ratio of the two is a non-increasing function of \(\theta_2/\delta^2\) equal to
\(1\) at \(0\). The two cuts therefore need not agree for \(\delta\) of the order of \(\Theta^{1/2}\), the length
\(\LUV^{-1}\) of Equation~\eqref{eq:LUV-def}. (iii) For the disc \(Q=1(N_{34}<M)\) of the transverse plane, with
\(N_{34}\) the number operator of \(X^3+\mathrm iX^4\), the Jordan action of the radial matrix is not a
multiplication: for \(g=(x^3)^2+(x^4)^2\),
\[
  \tfrac12\bigl(g\star f+f\star g\bigr)=gf-\tfrac14\,\theta_2^2\,\Delta f .
\]
For one Fourier mode in \(x^1\), a Gaussian field on the transverse plane, take \(2\theta_2=1\) and add
\(\mu^2=0.01\) to the chains of the paragraph on the replica built from the matrix algebra, with no other cutoff
than the matrix basis. The entropy of \(Q\phi Q\) then grows linearly in \(M\):
\(S/M=0.443\), \(0.451\), \(0.456\), \(0.460\), \(0.463\) for \(M=16,32,64,128,256\), and the slope of
\(\ln S\) against \(\ln M\) is \(1.008\) at the last doubling. Such an entropy is extensive, as found
on the fuzzy sphere for the polar cap defined through the symbol map, where it grows linearly in the matrix
size~\cite{KarczmarekSabellaGarnier2014}. That cap is the set of matrix elements
\(\lvert m_1\rangle\langle m_2\rvert\) with \(m_1+m_2\) above a threshold, a cut by the Jordan action of a coordinate
matrix, so the extensive growth there is a property of the regulator given by the matrix basis. The form of the
\(\LUV^2\) term of \(\mathcal A^J_D\) above rests on the proper-time limits of the preceding paragraph; whether it
persists when the regulator is supplied by the matrix algebra is not shown.

\emph{Nonconstant backgrounds.} When \(C^{\mu\nu}\) is not central, \([J_\mu,J_\nu]=\tfrac14\mathrm{ad}_{C^{\mu\nu}}\)
does not vanish. In the Poisson limit it is a first-order operator with coefficients of order
\(\Theta\,\partial\Theta\). The joint calculus, and with it \(\mathcal A^J_D\), then needs further data, such as
a constant-\(\Theta\) canonical pair of the kind classified for the rank-\(4\) stationary point in
Section~\ref{sec:status-A}, and it is not constructed here.

These statements are for the constant block, the Gaussian order, the bosonic components with \(n_D=0\), the slice
\(x^2=0\) and, for the entropy, the hypotheses of the preceding paragraph. The operator identities are exact, and
the statements on midpoint kernels, on the planar blocks and on the mutual information are derived within this
class. The disc values are numerical, on chains of \(1600\) sites. The region \(D\) is a region of the joint
spectrum of the \(J_\mu\), which the Weyl map identifies with a region of the chart. Its identification with a
diamond of Assumption~\ref{ass:EE}, like that of \(G\) with the emergent metric, uses
Assumption~\ref{ass:emergent-op}, and the reading of \(\Pi\) as a time slice uses Assumption~\ref{ass:lorentzian}.
They do not treat the electric centre of the connection sector, the invariance of \(\mathcal A^J_D\) under the
matrix gauge transformations, Moyal corrections beyond the Gaussian order, nonconstant backgrounds, the logarithmic
and finite terms or the value of the coefficient, which depends on Problem~F, and they do not derive
Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.
```

(The fenced block is the LF source `payload_src_r2.tex`, byte-identical. The splice uses `payload_r2_crlf.tex`.)

**File 2: the bibliography file `namcg.bib`.** Accepted unchanged in review-r1 and reused.
- Append `bib-insert-r2-crlf.bib` as old + CRLF + entry. It is byte-identical to `bib-insert-r1-crlf.bib`: sha1 60ecc30853f7f0026807b06093b13915ae5b7e6b, 388 B.
- PRE: 79a2d7dcac7824fde02fadbddb06d0afc9c9e68c (42,924 B). POST: **512f1c1d1c5cf7470142920e3db3db9e0f2f9619 (43,314 B)**, re-confirmed. The r2 generator asserts it, and `namcg-spliced-r2.bib` is byte-equal to `namcg-spliced-r1.bib`.

```bibtex
@article{KarczmarekSabellaGarnier2014,
  author  = {Karczmarek, Joanna L. and Sabella-Garnier, Philippe},
  title   = {Entanglement Entropy on the Fuzzy Sphere},
  journal = {Journal of High Energy Physics},
  volume  = {2014},
  number  = {3},
  pages   = {129},
  year    = {2014},
  doi     = {10.1007/JHEP03(2014)129},
  eprint  = {1310.8345},
  archivePrefix = {arXiv}
}
```

**Stale passages elsewhere (no edit proposed).**
- **appH L2906 (257):** "do not construct a bounded-region subsystem of the matrix algebra". Still true of that paragraph, and the new paragraph opens by saying so.
- **appH L3719 (139):** "do not treat … wedge subsystems defined by spectral projectors or relational constructions". Still true of that paragraph.
- **appH L6944 (Problem G exit (i)):** a follow-up for a separate Problem G package; see "Remaining open step". Not edited here.

## Verification scripts

All are in `proposals/258-b-relational-wedge/`. The r1 artifacts are kept unchanged.

**New in r2:**

| File | sha1 | Purpose |
|---|---|---|
| `make_payload_r2.py` | e1516085… | applies F1(a), F1(b), F2(c), F4(d), F3 (each count 1) and the whitespace reflow to `payload_src_r1.tex`, giving `payload_src_r2.tex` |
| `make_payload_r2.out` | 1e0f2eca… | |
| `gen_payload_258_r2.py` | f33e928c… | the r1 generator plus r2 guards (see below) |
| `gen_output_r2.txt` | db1de5b4… | |
| `check_quoted_258_r2.py` | e05123dc… | the r1 quote-check pointed at `payload_src_r2.tex` |
| `check_quoted_258_r2.out` | 536a8c60… | byte-identical to the r1 output |
| `verify_258_r2_E.py` | a76c798b… | F5 strengthening |
| `verify_258_r2_E.out` | 38430c98… | |
| `verify_258_r2_E_offdefault.out` | df2d5608… | |
| `cert_258_r2_output.txt` | 3332f0e7… | |
| spliced/CRLF files | | `payload_r2_crlf.tex`, `appH-spliced-r2.tex` (d7bb58c2…), `bib-insert-r2-crlf.bib`, `namcg-spliced-r2.bib` (512f1c1d…) |

**Unchanged from r1 and still valid:**
- `verify_258.py` (6ff87d41…) and `disc_block_258.py` (8635e407…), with their outputs;
- `bib-insert-r1.bib` (b98baaff…).

**r2 generator guards, in addition to all r1 guards:**
- `NEED_R2`: each of the six corrected phrases is present exactly once. This covers snippets (a) ×2, (b), (c) and (d), plus `1_D(J_1,J_3,J_4)`.
- `STALE`: the withdrawn r1 wording is absent:
  - `realises`;
  - `does not arise there`;
  - `regulated on the cover by the proper-time limit`;
  - `with no condition relating the size`;
  - `1_{D\times`;
  - an un-prefixed "entropy of \(\mathcal A^J_D\), summed", matched by a lookbehind regex. I checked separately that this regex fires on r1 and not on r2.
- New injected positive controls: `XCTRL stale` (drops "replica"), `XCTRL stale-realises` (re-inserts "realises"), `XCTRL r2need` (deletes snippet (b)).
- The r1 XCTRLs are kept: backslash-survival, quoted-decimals, missing, forbidden, env-balance.
- The generator also asserts that bib POST equals 512f1c1d…/43,314.

### Reproduction pack

Run everything from the repository root, with each run capped at 5-10 minutes.

1. `python proposals/258-b-relational-wedge/make_payload_r2.py`
   - Expect `F1(a) applied (count 1)`, `F1(b) …`, `F2(c) …`, `F4(d) …`, `F3 …`, `reflow (whitespace only) applied (count 1)`, `wrote payload_src_r2.tex  9224 B`.
   - `payload_src_r2.tex` sha1 is 9099373f1cf9e48f4fe6004b23fa1a17e8df487a.
2. `python proposals/258-b-relational-wedge/gen_payload_258_r2.py`
   - Expect `payload guards: CLEAN`, 23 kit `CTRL-FIRED`, 6 `BCTRL-FIRED`, and 8 `XCTRL-FIRED`: backslash-survival, quoted-decimals, missing, forbidden, stale, stale-realises, r2need, env-balance. That is 37 FIRED and 0 DEAD.
   - `extra guards: CLEAN`
   - `PRE   sha1 b06c801a20df0400a88c6faff418020fa58f65dc  1451393 B`
   - `INS   sha1 246e163bff785f33fe6067e80aa449ccfbce0586  9328 B  CRLF=103`
   - `POST  sha1 d7bb58c25fa587bd7c9a46f5735d19cff76e58ee  1460721 B`
   - `anchor PRE line 2912, POST line 3015`; `payload POST lines 2912-3014`; `POST recomputed independently by slicing: equal`
   - labels / Status / Priority / Completion counts `17 / 11 / 11 / 11` (unchanged)
   - `BIB POST equals the review-r1-accepted value`; `BIB POST sha1 512f1c1d1c5cf7470142920e3db3db9e0f2f9619 43314 B`
3. **Independent POST recomputation** (my own slicing, not the kit). Take PRE[:i] + CRLF(src) + CRLF + PRE[i:], where i is the index of the anchor (count 1).
   - INS: 246e163b… 9,328 B, 103 CRLF.
   - POST: d7bb58c25fa587bd7c9a46f5735d19cff76e58ee, 1,460,721 B, equal to `appH-spliced-r2.tex`.
   - Lone LF 0, lone CR 0, no BOM.
4. `python proposals/258-b-relational-wedge/check_quoted_258_r2.py`
   - Expect `QUOTE-CHECK ALL OK`, `CTRL FIRED`, `CTRL2 FIRED`.
   - The derived values are mu2 0.01, ktr 1600, S/M 0.443…0.463, M 16..256, slope 1.008. The decimal set is unchanged from r1.
5. `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/258-b-relational-wedge/appH-spliced-r2.tex <bib-path>=proposals/258-b-relational-wedge/namcg-spliced-r2.bib --probe "the Jordan cut"`
   - `<bib-path>` is the repository bibliography file, as in r1.
   - Expect hashes d7bb58c2… (1,460,721 B) and 512f1c1d… (43,314 B), and `rc=[0, 0, 0, 0]`.
   - Expect 0 undefined citations/references, 0 multiply defined, `bibtex Warning--: 0`, and `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`.
   - Expect `607 pages`, `probe 'the Jordan cut': 2`, diff-check control `FIRED`, `scratch trees removed: True`, `CERT PASS`.
6. `python proposals/258-b-relational-wedge/verify_258_r2_E.py`
   - Expect 7 PASS and `SUMMARY: 0 failure(s)`.
   - `max |frac shift| = 0.322`
   - `E1f S0=2.9108938425 Sshift=2.9108938425`
   - `E1-CTRL1 diff=0.0096`; `E1-CTRL2 diff=2.0075`
   - Off-default: `--theta 1.3 --L 151` gives 0 failures, frac 0.325, `E1f S0=2.9101644018 Sshift=2.9101644018`, `E1-CTRL1 diff=-0.0190`.
7. `python scripts/citecheck.py proposals/258-b-relational-wedge/bib-insert-r1.bib KarczmarekSabellaGarnier2014`
   - Expect `KarczmarekSabellaGarnier2014 VERIFIED       doi ok; arxiv ok`.
8. **Unchanged r1 runs (math, no payload dependence):**
   - `python proposals/258-b-relational-wedge/verify_258.py`: 23 PASS.
   - `python proposals/258-b-relational-wedge/disc_block_258.py`: byte-identical to `disc_block_258.out`.

## Decisions Taken

- **D1-D2, D4-D5:** as in r1. Jordan calculus is the primary cut; constant block only; MI claims are only monotone and h(0) = 1; FFHS and KSG are cited.
- **D3 (revised, F2).** The paragraph no longer states that the Jordan cut realises the ch06 prescription. It says the J-projections are not the spectral projections of the X^μ named in `sec:ch6-modular`, which give the blocks of part (i).
  - Whether ch06's Presentation-A A_D should be redefined through the J-calculus is a definition-level change (3(c), M5). It remains an optional author/fundamentality question and is not proposed.
- **D6 (new).** Snippets (a)-(d) are applied verbatim. I checked each against its source and found none wrong, so there is no reason to deviate. I added only a whitespace reflow of the source, which leaves the typeset text unchanged.
- **D7 (new, F1).** Ranking of the open avenues. I adopt the gatekeeper's ranking, with the matrix-algebra regulator for the Jordan cut first.
  - Reason: it is the decisive test of whether the L_UV² area form of 𝒜^J_D is a property of the matrix theory or only of H_Λ.
  - A positive outcome supplies derivation-grade input to H_Λ, which 257 and F/N consume.
  - The negative outcome (extensivity, as for KSG's J_z cap) would itself locate the missing ingredient in the regulator.
  - The rank-4 Weyl-pair Jordan cut moves to second: it is positive-aimed but gated on selecting the pair (Problem A).
- **D8 (F5).** E1 is strengthened with a new script, not by editing `verify_258.py`. This keeps the r1 pinned bytes auditable.
- **D9 (Observation).** appH L6944 is recorded as a follow-up, per the orchestrator. It is not folded into this package, and no Problem G text is proposed.

## Milestone assessment

Routine. Not M1: H_loc and H_Λ are inherited, the diamond reading is conditional, the result covers the constant block only, and stationarity is not touched. Not M2. Not a breakthrough candidate.

## Status-label recommendation

- Current critical-path list (ch17, appH ledger): A, B, C, D1, E, F, G-derived, N.
- Affected: Problem B, which stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.
- No change recommended. The payload closes with the single scoped sentence "Problem~B remains open and PROGRAMME CONDITIONAL."

## Author decision needed

None. (Optional, unchanged: whether ch06's Presentation-A A_D should be defined through the commuting J_μ. This would be a definition-level edit and is not proposed.)

## Remaining open step

To close the original target, the following would still be needed:

1. A **regulator supplied by the matrix algebra** for the Jordan cut (relaxes H_Λ).
2. Commuting position operators for **nonconstant backgrounds** (Problem A gate).
3. **H_loc** at the constant block.
4. **Gauge invariance** and the **centre** of 𝒜^J_D.
5. **Moyal and interaction corrections.**
6. The **Lorentzian reading** and the **emergent-metric identification**.
7. **Stationarity** δS_D = 0 for the fixed-volume tensor block.

Ranked open avenues (derivation-first; per review-r1 and D7):

1. **Matrix-algebra regulator for the Jordan cut.** Compute the entropy of 1_D(J) with a cell-count or matrix-basis truncation on the Moyal plane, for the Jordan cut rather than the in-in block.
   - KSG's J_z cap shows extensivity is the risk.
   - A positive result (perimeter law with an L_UV² coefficient) feeds H_Λ, which is F/N-gated.
   - A negative result places the missing ingredient in the regulator.
2. **Jordan cut on the rank-4 Weyl pair** (relaxes constant Θ). The operators commute exactly. Transfers to Problem A, but needs selection of the pair.
3. **H_loc at the constant block.** The flat branched cover over a smooth closed ∂D; possibly reducible to published cone heat-kernel results (SME-checkable).
4. **Gauge invariance and centre of 𝒜^J_D** (Gauss law via ad_μ; T9).
5. **Moyal corrections and interactions beyond Gaussian order.**
6. **Non-product or coherent-state projections on H.** Relaxes the interval-block negative; record only, at the bottom.

**Separate follow-up (not part of this package): Problem G, appH L6944, exit (i).**
- That passage states that the spectral-projection cut of Presentation A is "not a cover path integral … requires a dictionary-type identification … not derived". It is a generic Presentation-A statement, not a prior-claim error (review-r1).
- Transferable finding: at the constant block, the commuting J_μ give a dictionary-free cut whose Rényi traces are cover integrals (claims 2 and 6). Note this is a cut by the J_μ, not by spectral projections of the X^μ (claim 2′).
- A Problem G package should decide how exit (i) is narrowed at the constant block. It must keep its generic statement, and is gated on the same H_loc/H_Λ and constant-Θ limits.

## Special instructions for the gatekeeper

- **Do not let the text assert:**
  - that Problem B, `ass:EE` or stationarity is derived;
  - that the Jordan cut exists for nonconstant Θ;
  - that the Jordan cut realises the ch06 spectral-projection prescription;
  - that the L_UV² form survives a matrix-algebra regulator;
  - that block and Jordan MI differ by a computed amount.
- **Re-check:**
  - **(a)** the r1 → r2 diff is exactly snippets (a)-(d), F3 and the whitespace reflow (`diff payload_src_r1.tex payload_src_r2.tex`);
  - **(b)** the J_z-eigenvalue reading of the KSG cap (L547 of your extract);
  - **(c)** INS/POST by your own slicing;
  - **(d)** that the STALE and NEED_R2 controls fire;
  - **(e)** the certificate on both spliced files.
- **Full-scan triggers:** 3(c) is not triggered. With F2 applied, no reading of a definition is asserted. Next 3(a): ordinal 177.
