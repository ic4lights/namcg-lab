# Proposal 174-a-rank4-duflo-moore-modular-object, round 3

## Changes from r2

This round answers the r2 verdict (ACCEPT WITH REQUIRED REVISIONS, `review-r2.md`). Finding 1 is the only required change, and it is the only change: payload L50.

| r2 finding | Class | Action | Edit |
|---|---|---|---|
| 1. L50 names ln h_P "the Plancherel modular Hamiltonian"; under the book's convention H = -ln rho (appB eq:appB-SH, ch06 eq:HD-SD, payload L69 -ln Delta_L) it is -ln h_P | minor, required | **Adopted verbatim**, the gatekeeper's first option. The conjugacy identity [X_0, ln h_P] = 2i ell is unchanged; [X_0, -ln h_P] = -2i ell, so X_0 is conjugate to -ln h_P up to the sign convention of the conjugate pair, as the gatekeeper's snippet states. | L50 |
| 2. Optional: Tr(varrho .) explicit | optional | Not adopted (the review marks it not required; keeping r3 to one line). | none |
| 3. Optional: cross-reference to Problem G exit (i) | optional, declined by the gatekeeper | Not adopted. | none |
| 4. Optional: closer grammar | optional | Not adopted (173 precedent, as in r2). | none |
| 5-8. Outside the proposal (ch13 eq:G-sss sign, label wording, S5 follow-ups) | outside | Not in this package; no file outside the proposal folder is touched. They need separate items. | none |

**The edit (payload_src_r2.tex L50 -> payload_src_r3.tex L50):**
```
- One has \([X_0,\ln h_{\mathrm P}]=2\mathrm i\ell\), so the dilation \(X_0\) is canonically conjugate to the Plancherel modular Hamiltonian.
+ One has \([X_0,\ln h_{\mathrm P}]=2\mathrm i\ell\), so the dilation \(X_0\) is canonically conjugate to the Plancherel modular Hamiltonian \(-\ln h_{\mathrm P}\).
```
- `edit174_r3.py` pins payload_src_r2.tex (36949149..., 9,230 B) and applies the edit exactly once (+23 B).
  - Stale-text check: the r2 wording "Plancherel modular Hamiltonian." is gone and the r3 line occurs exactly once.
  - Three positive controls fire: r2 text restored, r2 text re-injected, r3 text duplicated.
  - Line diff: only L50 changed. Backslashes 695 + 4 = 699.
- `gen_make174_r3.py` derives `make174_r3.py` from the pinned `make174_r2.py` (b1cd51ea..., 16,822 B) by 13 exactly-once replacements:
  - r3 pins and file names;
  - backslash count 699;
  - a new forbidden guard `forbid-stale-L50` with its control;
  - the full corrected L50 as a required token (36 tokens), with a control that flips `-\ln h` to `\ln h`;
  - the bib POST is recomputed and asserted equal to the pinned `bib-spliced-r2.bib` (1acf6e41..., 41,590 B), which is reused unchanged.
- The mathematics, the bib, the anchor, the placement and every other payload line are unchanged from r2.

**r3 hashes:**
- appH: PRE c5f79e808752add37ca0835057272d95c3ca357d (1,080,031 B, re-hashed); INS 634d42dc19b51a7b4ce5b0900f46a44635ab0b36 (9,330 B, 76 CRLF); POST 5ad72b56adba3b04662ad1bac6bd46b6280db95f (1,089,361 B).
- bib: PRE b46df27cd4d8eaa5da7b9d6d3f5f969746e58571 (40,942 B, re-hashed); POST 1acf6e41562218d5eaf3053f09689bea3a2ccc37 (41,590 B), unchanged from r2.
- payload_src_r3.tex: 74fe110c2d5967cf57d4381ad22245acd264e736 (9,253 B).

**Certificate (cert174-r3.out):** rc=[0, 0, 0, 0]; undefined citations 0, undefined references 0, multiply defined 0; bibtex warnings 0; Overfull hbox total 0, > 2.0pt 0, max 0.000pt; 507 pages; probe 'Plancherel modular Hamiltonian': 1; git diff --check rc=0 with its control FIRED; CERT PASS.

The sections below are r2's, with the payload line, the hashes, the scripts and the certificate updated to r3.

## Changes from r1

This round answers the r1 verdict (ACCEPT WITH REQUIRED REVISIONS, `review-r1.md`, with the SME answer folded in). The mathematics is the same as in r1. Every change is wording, scope, notation or citation. All edits were applied byte-wise by `edit174_r2.py`, which starts from the pinned r1 source.
- Source pin: `payload_src_r1.tex`, sha1 bf002bd6..., 8,437 B.
- Each replacement is asserted to apply exactly once.
- A stale-text check confirms that no r1 wording survives and that every r2 wording occurs exactly once.
- For every edit, the stale check has two positive controls: one restores the r1 text, the other re-injects it. Both fire (`edit174-r2.out`).
- No r1 file was edited, and the `rename174*_r1.py` scripts were not re-run.

| Finding | Severity | Outcome | Edit id |
|---|---|---|---|
| 1. Full scan for ordinal 98 | blocking (gatekeeper side) | Not the researcher's to fix. The gatekeeper's S1–S5 passes handle it separately. Nothing done here. | none |
| 2. L45 unscoped "no modular Hamiltonian of a region" | minor | **Done**, using the gatekeeper's text verbatim: "As a modular object of the whole irreducible algebra, \(\varphi_{\mathrm P}\) supplies no modular Hamiltonian of a region." | F2 |
| 3. φ_P defined on positive operators but evaluated on Q_{α,n}(f) | minor | **Done.** After "carried by \(\pi\)" I appended "; for other \(T\) it denotes the same trace whenever \(\mathcal C^{-1}T\,\mathcal C^{-1}\) is trace class, as it is for \(T=Q_{\alpha,n}(f)\) below". The trace-class argument I checked is given under R-F3 below. | F3 |
| 4. "No normal state" | minor | **Done:** now reads "No faithful normal state of the irreducible algebra has …". | F4 |
| 5. "finite exactly when" fails for the zero vector | minor | **Done**, combined with F7: "both sides being finite, for \(\psi_2\neq0\), exactly when \(\psi_1\) lies in the domain of \(\mathcal C\)". | F5 |
| 6. "the Duflo–Moore operator" is ambiguous | minor | **Done, option A.** I fetched and read the arXiv text of Aniello, quant-ph/0302200v3 myself (details under R-F6). New sentence: "… so, in the normalization fixed by this orthogonality relation and this Haar measure, \(\mathcal C\) is the operator called the Duflo--Moore operator of \(\pi\) in~\cite{Aniello2003}, and \(\mathcal C^{-2}\) is what~\cite{DufloMoore1976} call the formal degree of \(\pi\), as stated in~\cite{Aniello2003}." 𝒞 is never called "the formal degree". The statement about DM's convention rests on Aniello, and DM is cited only as the origin of the term. New BibTeX entry `Aniello2003` is arXiv-only; citecheck gives VERIFIED. | F6 |
| 7 (optional). `\phi` collides with item 171's φ | optional | **Adopted.** The orthogonality vectors are renamed ψ→ψ₁ and φ→ψ₂. `\psi_1` and `\psi_2` do not occur in sec:status-A (0 hits), and the collision check now covers them. `\phi` is now absent from the payload, enforced by a guard with a positive control. | F7a, F7b, F5 |
| 8 (optional). "positive-energy translations" | optional | **Adopted:** now "the translations with positive generator". | F8 |
| 9 (optional). J_𝓛 fixed only up to a phase; 𝓗₋ is the range of P_{π/2} | optional | **Adopted**, in three half-sentences (F9a–c). Checked against appH L220–268 and by `dm174_r2_J.py`. Details under R-F9. | F9a, F9b, F9c |
| 10 (optional). Identical closer on five consecutive paragraphs | optional | Kept, following the accepted 171–173 precedent, as the review allows. | none |
| 11. Hard-coded "Chapter~N" (pre-existing, outside this proposal) | minor, separate item | Not touched. It is outside this payload and needs a separate cleanup item. | none |
| 12. Items 170–173 | outside proposal | No action. | none |

Byte deltas for each edit are in `edit174-r2.out`. The payload grows from 8,513 to 9,307 B and its backslash count from 648 to 695.

## Result

**Unchanged from r1** (see proposal-r1.md §Result for the full statement).

On the noncentral rank-4 stationary point (A_{4,12}), using only the matrices:
- an irreducible representation π of G_π = ℂ⋊ℂ^×;
- left Haar measure d²b d²a/|a|⁴ and Δ_G = |a|⁻²;
- 𝒞 = 2π/|ζ|, with φ_P = Tr(𝒞⁻¹·𝒞⁻¹), h_P = 𝒞⁻² = Pf Θ̂/(4π²ℓ⁴) and φ_P∘Q_{α,n} = (2πℓ)⁻⁴ Lebesgue;
- the flow σ_t = Ad U_{2t,0}, with σ_t(X₀) = X₀ + 2ℓt and cubic defect −ℓ³t;
- a bounded negative for hypotheses H1–H4;
- a one-particle standard pair (𝓛, e^{−iaX₂/ℓ}) with modular group e^{2πitX₀/ℓ}, modular conjugation J_𝓛, and modular Hamiltonian 2πW(ζ·p).

r2 adds three things:
- 𝒞⁻² = h_P is DM's formal degree, on a source I read (Aniello, quant-ph/0302200).
- 𝓗₋ is the range of the cut projection P_{π/2} that is already in the manuscript.
- 𝓛 is determined by the matrices up to a unimodular factor.

Problem A remains "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

## Target and status

Unchanged from r1:
- Problem A, appH L16–17: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." ch17 L378 matches.
- Original target: the Missing step at appH L1096–1103.
- Classification: DERIVED bounded sub-lemmas on the rank-4 background, plus a DERIVED bounded negative within H1–H4. Problem A as a whole stays PROGRAMME CONDITIONAL.

## Source reading

**Mode.** Digest plus targeted reads. **This is not a full scan.** Finding 1 assigns the full scan to the gatekeeper.

**Re-hashed before regeneration:**
- appH: sha1 c5f79e808752add37ca0835057272d95c3ca357d, 1,080,031 B. Matches the dispatch pin.
- bib: sha1 b46df27cd4d8eaa5da7b9d6d3f5f969746e58571, 40,942 B. Matches.

**Read in full for r2:**
- review-r1.md
- review-r1-provisional.md
- sme-consult-r1.md
- proposal-r1.md
- payload_src_r1.tex
- bib174.bib
- make174.py
- JOURNAL.md
- appH L218–270: the end of the per-order paragraph and the whole "Dictionary-free rotation-covariant cuts of the rank-4 background" paragraph, for F9.

**sec:status-A was scanned by script** for the candidate symbols `\phi`, `\chi`, `\eta`, `\xi`, `\psi_1`, `\psi_2`, `\psi`, `\varphi`, `P_{\pi/2}` and `P_\psi`:
- `\psi_1`, `\psi_2` and `P_{\pi/2}` have 0 hits.
- `\phi` has 19 hits, from items 168–171, so it is avoided.

## Research and reasoning

R1–R7 and the ranked avenues are **unchanged from r1** (proposal-r1.md). Below is only the reasoning behind the new r2 text.

### R-F3. Trace class of 𝒞⁻¹Q_{α,n}(f)𝒞⁻¹
- U_{α,n} = e^{iΛ}, with Λ = α ln|ζ| + nϑ. This is multiplication by a function of ζ, so it commutes with 𝒞 = 2π/|ζ|. Hence 𝒞⁻¹Q_{α,n}(f)𝒞⁻¹ = U_{α,n} 𝒞⁻¹Q(f_δ)𝒞⁻¹ U_{α,n}⁻¹, where f_δ = f(·+δ) still has compact support in Ω.
- Factor 𝒞⁻¹Q𝒞⁻¹ = [𝒞⁻¹(1+|ζ|²)⁻¹] · [(1+|ζ|²)Q(1+|ζ|²)] · [(1+|ζ|²)⁻¹𝒞⁻¹].
  - The outer factors are multiplication by |ζ|/(2π(1+|ζ|²)) ≤ 1/(4π), so they are bounded.
  - In the middle factor, f∘x has compact support in (ζ,p) with ζ ≠ 0, because the chart is a diffeomorphism onto Ω (appH L162). Its Weyl kernel is Schwartz. Multiplying a Schwartz kernel on both sides by polynomials in ζ leaves it Schwartz, so the middle factor is trace class.
- A bounded × trace-class × bounded product is trace class. This is exactly the gatekeeper's argument, re-derived.

### R-F6. What I verified in Aniello, quant-ph/0302200v3
- I downloaded the arXiv PDF (v3, 40 pp.) to a session scratch directory outside the repository, extracted the text with pdftotext, and read §2, Theorem 1 and Proposition 1 with its proof.
- **Theorem 1 (Duflo–Moore, as stated by Aniello).** The setting is a l.c.s.c. group G with left Haar measure μ_G and a square-integrable irreducible U.
  - There is a unique positive self-adjoint injective D_U with A(U) = Dom(D_U).
  - It satisfies ∫_G ⟨ψ₁,U(g)φ₁⟩⟨U(g)φ₂,ψ₂⟩ dμ_G = ⟨ψ₁,ψ₂⟩⟨D_Uφ₂, D_Uφ₁⟩ for φ₁, φ₂ ∈ A(U).
  - D_U is bounded if and only if G is unimodular.
- **The sentence that follows (verbatim from the extraction):** "If U is square integrable, the operator D_U of Theorem 1 -- which we will call the Duflo-Moore operator -- … Duflo and Moore call the square of D_U^{-1} the formal degree of the representation U. Notice that the operator D_U depends on the normalization of the Haar measure μ_G. Indeed, if μ_G is rescaled by a positive constant, then D_U is rescaled by the square root of the same constant."
- **Proposition 1:** U(g)D_U U(g)⁻¹ = Δ_G(g)^{1/2} D_U.
- **Match with the payload.**
  - Set φ₁ = φ₂ = ψ₁ (payload) and ψ₁ = ψ₂ = ψ₂ (payload). Aniello's (6) becomes ∫|⟨π(g)ψ₁,ψ₂⟩|² dg = ‖ψ₂‖²‖D_πψ₁‖², with left Haar measure, which is the payload's display.
  - By the uniqueness in Theorem 1, D_π = 𝒞 for the payload's Haar measure.
  - The semi-invariance weight Δ^{1/2} agrees with the payload's π(g)𝒞π(g)* = Δ_G(g)^{1/2}𝒞, which the gatekeeper verified independently.
  - Hence Aniello calls 𝒞 the Duflo–Moore operator, and DM's formal degree is (𝒞⁻¹)² = 𝒞⁻² = h_P.
  - The "normalization fixed by this orthogonality relation and this Haar measure" clause is exactly Aniello's normalization remark.
- **Wording choices.**
  - The payload attributes the name to Aniello ("called … in~\cite{Aniello2003}"), not to "the wavelet literature", which I did not read beyond Aniello and the SME report.
  - DM's naming is attributed to DM "as stated in~\cite{Aniello2003}", mirroring Aniello's sentence.
  - DM's own text was not read by me either (sciencedirect 403 in r1). **DM's statements remain not independently verified.** In the payload, the statement about DM's convention rests on Aniello.
- **BibTeX.** The arXiv abstract page lists the journal reference Int. J. Geom. Meth. Mod. Phys. 3 (2006) 233–267, but no journal DOI. I did not verify a journal DOI, so the record is arXiv-only (`@misc`, eprint quant-ph/0302200, year 2003 = v1). citecheck: `Aniello2003 VERIFIED arxiv ok`. The key is new: PRE has no "Aniello" string, and POST has 130 keys, all unique.
- **Führ–Mayer (math-ph/0102002) Thm 2.1:** not cited (decision below).
- **Gazeau–Koide–Murenzi:** not cited.

### R-F9. J_𝓛 up to a phase; 𝓗₋ = range P_{π/2}
- **Complex conjugation K and the X_k.** With X_k = iℓE_k, E₀ = ζ·∇ + 1, E₁ = ζ₂∂₁ − ζ₁∂₂, E₂ = iζ₁ and E₃ = iζ₂:
  - K X₀ K = −X₀ and K X₁ K = −X₁, because E₀ and E₁ are real operators and i flips sign.
  - K X₂ K = X₂ and K X₃ K = X₃, because X₂ = −ℓζ₁ and X₃ = −ℓζ₂ are real multiplications.
  - `dm174_r2_J.py` J1 checks all four by sympy on a generic complex function. Its control, K X₂ K = −X₂, FIRES.
- **Uniqueness up to a phase.** Suppose J′ is another antiunitary with the same action. Then J⁻¹J′ is unitary and commutes with every X_k, so it commutes with their unitary groups. By irreducibility (appH L164) it is a scalar c with |c| = 1, so J′ = cJ. The modular operator e^{2πitX₀/ℓ} is unchanged.
- **The phase family.** The fixed space of cJΔ^{1/2} is c^{1/2}𝓛:
  - cJΔ^{1/2}(c^{1/2}ψ) = c·c̄^{1/2} JΔ^{1/2}ψ = c^{1/2}ψ.
  - So the phase replaces 𝓛 by a unimodular multiple of itself.
  - J2 checks this on the explicit vector ψ = iF_f with F_f(w) = 2/(1−iw)³ (f(s) = s²e^{−s}) at three random phases; the error is ≤ 2.2e-16. The control c·ψ in place of c^{1/2}ψ FIRES, with error 2.4–3.5.
- **𝓗₋ as a cut range.** The cut paragraph (appH L221–268) defines H_ψ = {ξ ∈ V : sin(φ(ξ) − ψ) > 0} and P_ψ = 1_{H_ψ}(X₂,X₃).
  - At ψ = π/2: sin(φ − π/2) = −cos φ > 0 ⇔ the X₂-component is negative.
  - So P_{π/2} = 1_{(−∞,0)}(X₂), and since X₂ = −ℓζ₁ its range is {ζ₁ > 0} = 𝓗₋.
  - J3 checks this on 2000 random samples with 0 mismatches. The control ψ = −π/2 gives 2000 mismatches, so it FIRES.
  - make174_r2.py asserts that the cut paragraph lies inside sec:status-A before the anchor and that its title is the only "rotation-covariant cuts" in PRE. The textual reference "the paragraph on rotation-covariant cuts" is therefore unambiguous. It follows the same textual-reference style as "the paragraph on Weyl pairs".

## Claim classification

The table is unchanged from r1, plus these rows:

| Claim | Class |
|---|---|
| 𝒞⁻¹Q_{α,n}(f)𝒞⁻¹ is trace class (extension of φ_P) | established (R-F3) |
| 𝒞 is the operator Aniello calls the Duflo–Moore operator, in this normalization | established. Aniello's Theorem 1 was read, and the payload's relation matches its eq. (6) by uniqueness |
| 𝒞⁻² is what DM call the formal degree | established only as a statement in Aniello, which I read. DM's own text is **not independently verified** |
| J_𝓛 is unique up to a phase given its action on the X_k; the phase multiplies 𝓛 by a unimodular scalar | established (R-F9, J1, J2) |
| 𝓗₋ = range P_{π/2} | established (R-F9, J3) |

## Proposed changes

### chapters/appH-microscopic-proofs.tex

**Placement.** Same as r1. One new paragraph goes directly before the unique two-line anchor. That puts it directly after the item-173 closer "…identify the algebraically generated set with \(H_D\) or \(U_{\mathrm{ent}}\), and it closes nothing in Problem~A." and its blank line. make174_r3.py asserts this adjacency.

**Anchor:**
```
\paragraph{Missing step.}<CRLF>
An error-controlled identification of the algebraic inclusion generated
```
The two-line form occurs once in PRE. The single-line form occurs 9 times.

**Kept text.** No existing text is changed or removed.

**Payload.** payload-r3.bin: 9,330 B, CRLF (76 line endings), sha1 634d42dc19b51a7b4ce5b0900f46a44635ab0b36. Its source is payload_src_r3.tex: LF, 9,253 B, sha1 74fe110c2d5967cf57d4381ad22245acd264e736.

```latex
\paragraph{Duflo--Moore operator and modular flows of the rank-\(4\) representation.}
Keep the background, the realization on \(\mathcal H=L^2(\mathbb R^2)\), the Weyl pairs, the unitaries \(U_{\alpha,n}\), the maps \(Q_{\alpha,n}\), the trace, the density \(\rho\) and the set \(\Omega\) of the preceding paragraphs, and read \(\zeta=\zeta_1+\mathrm i\zeta_2\) as a complex number.
Since \(e^{2\pi\mathrm iX_1/\ell}=1\), the unitary groups generated by the \(X_k\) form a representation \(\pi\) of the group \(G_\pi\) of pairs \((b,a)\in\mathbb C\times\mathbb C^{\times}\) with product \((b,a)(b',a')=(b+\bar ab',aa')\), given by
\[
\bigl(\pi(b,a)\psi\bigr)(\zeta)=|a|\,e^{\mathrm i\operatorname{Re}(\bar b\zeta)}\,\psi(a\zeta),
\]
which is irreducible by the paragraph on Weyl pairs; \(e^{sE_0}=\pi(0,e^s)\).
The measure \(\mathrm d^2b\,\mathrm d^2a/|a|^4\) is a left Haar measure, and the modular function is \(\Delta_G(b,a)=|a|^{-2}\), so that \(\Delta_G(e^{sE_0})=e^{-s\operatorname{tr}\operatorname{ad}E_0}\).
For \(\psi_1,\psi_2\in\mathcal H\), the Plancherel theorem in \(b\) and the substitution \(u=a\zeta\) give
\[
\int_{G_\pi}\bigl|\langle\pi(g)\psi_1,\psi_2\rangle\bigr|^2\,\mathrm dg=\|\psi_2\|^2\,\|\mathcal C\psi_1\|^2,
\qquad
\mathcal C=\frac{2\pi}{|\zeta|}=2\pi\ell\,\bigl(X_2^2+X_3^2\bigr)^{-1/2},
\]
both sides being finite, for \(\psi_2\neq0\), exactly when \(\psi_1\) lies in the domain of \(\mathcal C\).
A positive self-adjoint operator is fixed by its quadratic form, so, in the normalization fixed by this orthogonality relation and this Haar measure, \(\mathcal C\) is the operator called the Duflo--Moore operator of \(\pi\) in~\cite{Aniello2003}, and \(\mathcal C^{-2}\) is what~\cite{DufloMoore1976} call the formal degree of \(\pi\), as stated in~\cite{Aniello2003}.
It is unbounded, commutes with \(X_2\) and \(X_3\), and obeys \(\pi(g)\,\mathcal C\,\pi(g)^*=\Delta_G(g)^{1/2}\,\mathcal C\).
The same substitution gives \(\|\mathfrak f\|_{L^2(G_\pi)}=\|\pi(\mathfrak f)\,\mathcal C^{-1}\|_{\mathrm{HS}}\) for \(\mathfrak f\) continuous with compact support on \(G_\pi\), where \(\pi(\mathfrak f)=\int\mathfrak f(g)\,\pi(g)\,\mathrm dg\), so the weight \(\varphi_{\mathrm P}(T)=\operatorname{Tr}(\mathcal C^{-1}T\,\mathcal C^{-1})\) on positive operators is the Plancherel weight carried by \(\pi\); for other \(T\) it denotes the same trace whenever \(\mathcal C^{-1}T\,\mathcal C^{-1}\) is trace class, as it is for \(T=Q_{\alpha,n}(f)\) below.
Its density relative to the trace is \(h_{\mathrm P}=\mathcal C^{-2}\).
The entries \(\ell c_{kl}{}^mX_m\) of the operator bivector that enter its Pfaffian commute, and that Pfaffian is \(\operatorname{Pf}\hat\Theta=\ell^2(X_2^2+X_3^2)\).
For \(f\) smooth with compact support in \(\Omega\), the diagonal of the Weyl kernel and the Jacobian of the chart give, for every Weyl pair,
\[
h_{\mathrm P}=\frac{\operatorname{Pf}\hat\Theta}{4\pi^2\ell^4},
\qquad
\varphi_{\mathrm P}\bigl(Q_{\alpha,n}(f)\bigr)=\frac{1}{(2\pi\ell)^4}\int_\Omega f\,\mathrm d^4x .
\]
The Plancherel weight is therefore the Lebesgue measure of the one-point coordinates, which the paragraph on the matrix trace shows is not closed, and the trace density \(\rho\) is that measure divided by \(\operatorname{Pf}\Theta\).
The modular group of \(\varphi_{\mathrm P}\) is \(\sigma^{\mathrm P}_t=\operatorname{Ad}h_{\mathrm P}^{\mathrm it}\), and \(h_{\mathrm P}^{\mathrm it}=(2\pi)^{-2\mathrm it}\,U_{2t,0}\).
Hence the flow lies in the family \(U_{\alpha,n}\), on its one-parameter subgroup \(n=0\), and, with \(e_0\) the unit vector of \(x_0\),
\[
\sigma^{\mathrm P}_t(X_0)=X_0+2\ell t,\qquad
\sigma^{\mathrm P}_t(X_k)=X_k\ \ (k=1,2,3),\qquad
\sigma^{\mathrm P}_t\bigl(\pi(g)\bigr)=\Delta_G(g)^{\mathrm it}\,\pi(g),
\]
\[
\sigma^{\mathrm P}_t\bigl(Q_{\alpha,n}(f)\bigr)=Q_{\alpha+2t,n}\bigl(f(\cdot+2\ell t\,e_0)\bigr).
\]
For each \(n\), the line of maps \(Q_{\alpha,n}\) is thus a single orbit of the flow composed with translations of \(x_0\).
On symbols of degree at most \(2\) in \((x_0,x_1)\) the flow is exactly that translation, which is the Hamiltonian flow of \(\ln\operatorname{Pf}\Theta\), since \(\{x_k,\ln\operatorname{Pf}\Theta\}=2\ell\,\delta_{k0}\).
Because \(\partial_l\Theta_{kl}=\ell\operatorname{tr}\operatorname{ad}E_k\), one has \(\int_\Omega\{f,g\}\,\mathrm d^4x=-2\ell\int_\Omega g\,\partial_0f\,\mathrm d^4x\) for \(f,g\) of compact support, which is the first-order form of the KMS condition of \(\varphi_{\mathrm P}\).
No Weyl-pair map is covariant under the flow beyond quadratic order: by the cubic formula of the paragraph on Weyl pairs,
\[
\sigma^{\mathrm P}_t\bigl(Q_{\alpha,n}(x_0^3)\bigr)-Q_{\alpha,n}\bigl((x_0+2\ell t)^3\bigr)=-\ell^3t .
\]
As a modular object of the whole irreducible algebra, \(\varphi_{\mathrm P}\) supplies no modular Hamiltonian of a region.
The weight \(\varphi_{\mathrm P}\) is not a state, since \(\varphi_{\mathrm P}(1)=\infty\).
No faithful normal state of the irreducible algebra has \(\sigma^{\mathrm P}\) as its modular group: \(\operatorname{Ad}\varrho^{\mathrm it}=\operatorname{Ad}h_{\mathrm P}^{\mathrm it}\) forces \(\varrho\) to be a positive multiple of \(h_{\mathrm P}\), which is not trace class.
Its generator \(\ln h_{\mathrm P}\) is not in the span of the \(X_k\), acts on \(\pi(G_\pi)\) by the character \(\Delta_G^{\mathrm it}\) rather than by group elements, and on \(\Omega\) its flow is a translation with no fixed point.
A half-sided structure is obtained instead from the matrix data without the weight.
One has \([X_0,\ln h_{\mathrm P}]=2\mathrm i\ell\), so the dilation \(X_0\) is canonically conjugate to the Plancherel modular Hamiltonian \(-\ln h_{\mathrm P}\).
Let \(\mathcal H_-\) be the spectral subspace of \(X_2\) for \((-\infty,0)\), that is \(\zeta_1>0\), which is the range of the projection \(P_{\pi/2}\) of the paragraph on rotation-covariant cuts; it is invariant under \(e^{sE_0}\), \(e^{bE_2}\) and \(e^{bE_3}\), but not under the rotation generated by \(X_1\).
On \(\mathcal H_-\) the generator \(-X_2/\ell\) of \(e^{-\mathrm iaX_2/\ell}\) is positive, and
\[
e^{2\pi\mathrm itX_0/\ell}\,e^{-\mathrm iaX_2/\ell}\,e^{-2\pi\mathrm itX_0/\ell}=e^{-\mathrm i\,e^{-2\pi t}aX_2/\ell}.
\]
Let \(J_{\mathcal L}\) be complex conjugation of functions of \(\zeta\); by irreducibility it is, up to a phase, the only antiunitary with \(J_{\mathcal L}X_kJ_{\mathcal L}=-X_k\) for \(k=0,1\) and \(J_{\mathcal L}X_kJ_{\mathcal L}=X_k\) for \(k=2,3\).
Let \(\mathcal L\subset\mathcal H_-\) be the closed real span of the functions
\[
\mathrm i\int_0^\infty f(\varsigma,\zeta_2/\zeta_1)\,e^{\mathrm i\varsigma\zeta_1}\,\mathrm d\varsigma\qquad(\zeta_1>0),
\]
with \(f\) real, smooth and compactly supported in \((0,\infty)\times\mathbb R\).
Then \(\mathcal L\) is a standard subspace of \(\mathcal H_-\), with modular group \(\Delta_{\mathcal L}^{\mathrm it}=e^{2\pi\mathrm itX_0/\ell}\) and modular conjugation \(J_{\mathcal L}\), and \(e^{-\mathrm iaX_2/\ell}\mathcal L\subset\mathcal L\) for \(a\ge0\).
Indeed, continuing \(e^{s}\psi(e^{s}\zeta)\) from \(s=0\) to \(s=\mathrm i\pi\) through the upper half-plane in \(\zeta_1\), where these functions are bounded and decay, gives \(J_{\mathcal L}\Delta_{\mathcal L}^{1/2}\psi=\psi\), because \(f\) is real.
The operator \(J_{\mathcal L}\Delta_{\mathcal L}^{1/2}\) is a closed antilinear involution, since \(J_{\mathcal L}X_0J_{\mathcal L}=-X_0\), so \(\mathcal L\cap\mathrm i\mathcal L=\{0\}\).
By the Paley--Wiener theorem \(\mathcal L+\mathrm i\mathcal L\) is dense in \(\mathcal H_-\).
It is invariant under the dilations \(e^{2\pi\mathrm itX_0/\ell}\), hence a core for \(\Delta_{\mathcal L}^{1/2}\), so \(\mathcal L\) is the whole fixed space of that involution.
Finally, \(e^{-\mathrm iaX_2/\ell}\) shifts the support of \(f\) by \(a\).
The pair formed by \(\mathcal L\) and the translations with positive generator \(e^{-\mathrm iaX_2/\ell}\) is therefore a standard pair built from the matrices alone; the phase of \(J_{\mathcal L}\) replaces \(\mathcal L\) by a unimodular multiple of itself.
Its modular Hamiltonian \(-\ln\Delta_{\mathcal L}=-2\pi X_0/\ell\) is \(2\pi\) times the Weyl quantization of the hyperbolic quadratic symbol \(\zeta\cdot p\).
The same holds on the spectral subspace \(X_2>0\) with \(a\le0\), and for every direction in the \((X_2,X_3)\)-plane, by conjugation with \(e^{\mathrm i\theta X_1/\ell}\).
These are exact operator identities on \(\mathcal H\), an exact construction of a standard subspace, and exact symbolic and numerical computations.
They are one-particle statements: they do not second-quantize the standard pair to a half-sided modular inclusion of von Neumann algebras, and they do not derive its vacuum from the matrix integral.
The half-line is that of the parameter \(a\), whose unitaries act on \(\Omega\) by the flow of \(D_2\), not a region of \(\Omega\).
They do not relate \(\mathcal L\), \(\varphi_{\mathrm P}\) or their modular groups to the diamond Hamiltonian \(H_D\), to \(U_{\mathrm{ent}}\) or to the emergent geometry, and they give no error control.
They select neither \((\alpha,n)\) nor the ordering datum, do not supply a continuum limit or treat fluctuations, and it closes nothing in Problem~A.
```

### bib/namcg.bib (the integrator appends both entries, in this order)

The file bib174_r2.bib is 646 B, CRLF, ASCII, sha1 2c2079635f209939bbe2c7de7edacf0fcf2c2671. POST = PRE + CRLF + bib174_r2.bib.

```bibtex
@article{DufloMoore1976,
  author  = {Duflo, Michel and Moore, Calvin C.},
  title   = {On the regular representation of a nonunimodular locally compact group},
  journal = {Journal of Functional Analysis},
  volume  = {21},
  number  = {2},
  pages   = {209--243},
  year    = {1976},
  doi     = {10.1016/0022-1236(76)90079-3}
}

@misc{Aniello2003,
  author  = {Aniello, P.},
  title   = {Square integrable projective representations and square integrable
             representations modulo a relatively central subgroup ({I}): basic results},
  year    = {2003},
  eprint  = {quant-ph/0302200},
  archivePrefix = {arXiv}
}
```

**citecheck** (`citecheck174-r2.out`), run on ALL entries of bib174_r2.bib:
```
DufloMoore1976               VERIFIED       doi ok
Aniello2003                  VERIFIED       arxiv ok
```
`VERIFIED` means only that the record exists and matches. Support for the specific claim comes from my reading of Aniello §2, Theorem 1 and the following paragraph (R-F6).

### Stale passages elsewhere
None, as in r1.

## Verification scripts

New in r3 (no r2 file was modified):
- **edit174_r3.py.** payload_src_r2 -> payload_src_r3, the single L50 edit, exactly once; 3 stale-text controls FIRED; only L50 changed; backslashes 695 + 4 = 699. Writes payload_src_r3.tex and SRC_PIN_r3.txt. Output: edit174-r3.out.
- **gen_make174_r3.py.** Derives make174_r3.py from the pinned make174_r2.py (13 exactly-once replacements). Output: gen_make174-r3.out.
- **make174_r3.py.** The r3 generator: r2 guards plus `forbid-stale-L50` (control FIRED) and the corrected L50 as required token (control FIRED); bib POST asserted equal to bib-spliced-r2.bib. Writes payload-r3.bin and appH-spliced-r3.tex. Output: make174-r3.out.
- **gen_proposal_r3.py.** Builds this file from proposal-r2.md.
- selftest174-r3.out, cert174-r3.out.

r2 scripts (unchanged, kept for the audit trail):

New in r2. All are in the proposal folder, and none of the r1 files was modified.
- **edit174_r2.py.** Builds payload_src_r1 → payload_src_r2 with byte-wise edits:
  - it pins r1 (bf002bd6…, 8,437 B);
  - 11 edits, each applied exactly once;
  - a stale-text check with 2 positive controls per edit, 22 in total, all FIRED;
  - backslash accounting 648 + 47 = 695;
  - it writes payload_src_r2.tex, SRC_PIN_r2.txt and bib174_r2.bib, and asserts that DufloMoore1976 is byte-identical to r1;
  - output: edit174-r2.out.
- **make174_r2.py.** The generator. Same structure as make174.py, plus:
  - 5 r2 stale-wording forbidden guards (`\phi`, "positive-energy", "This intrinsic modular object", "No normal state", 𝒞 named bare), each with a control, plus 2 more negative controls;
  - a `\neq` escape-survival control;
  - 35 required tokens, with 7 controls;
  - cite set {DufloMoore1976, Aniello2003}, with the 3 citations asserted;
  - 19 symbols in the collision check, including ψ₁, ψ₂ and P_{π/2}, with 5 controls;
  - `\phi` added to the avoided list;
  - 20 reused definitions, including the cut-family definitions, with 2 controls;
  - an assertion on the cut-paragraph position and uniqueness;
  - per-entry bib guards for both entries (6 BCTRL each);
  - output: make174-r2.out.
- **dm174_r2_J.py.** F9 checks J1–J3 with controls (above). Output: dm174_r2_J.out.
- dm174_sym.py was re-run unchanged and ends with `ALL SYMBOLIC CHECKS PASS`.
- dm174_num.py is unchanged from r1. Its mathematics is untouched, so it was not re-run.

### Reproduction pack (run from the repository root)
r3 commands:
```
python proposals/174-a-rank4-duflo-moore-modular-object/edit174_r3.py        # "EDIT L50 applied exactly once (+23 B)", 3 x CTRL-FIRED, r3 sha1 74fe110c...
python proposals/174-a-rank4-duflo-moore-modular-object/gen_make174_r3.py    # make174_r3.py sha1 11d7a3ea2eefe2e88b9c7dd5d7597243282b7d05 17415 B
python proposals/174-a-rank4-duflo-moore-modular-object/make174_r3.py        # INS 634d42dc... 9330 B; POST 5ad72b56... 1089361 B
python scripts/payload_kit.py selftest                                       # SELFTEST PASS (23 positive controls fired; ...)
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/174-a-rank4-duflo-moore-modular-object/appH-spliced-r3.tex bib/namcg.bib=proposals/174-a-rank4-duflo-moore-modular-object/bib-spliced-r2.bib --probe "Duflo" --probe "Aniello" --probe "Plancherel modular Hamiltonian" --probe "standard pair built from the matrices alone"
```
r2 commands (still valid; they reproduce the r2 artifacts):
```
python proposals/174-a-rank4-duflo-moore-modular-object/edit174_r2.py        # 11 x "applied exactly once", 11 x CTRL-FIRED stale-text, r2 sha1 36949149...
python proposals/174-a-rank4-duflo-moore-modular-object/make174_r2.py        # see kit lines below
python proposals/174-a-rank4-duflo-moore-modular-object/dm174_r2_J.py        # last line: ALL R2 J CHECKS PASS
python proposals/174-a-rank4-duflo-moore-modular-object/dm174_sym.py         # last line: ALL SYMBOLIC CHECKS PASS
python scripts/payload_kit.py selftest                                       # SELFTEST PASS (23 positive controls fired; ...)
python scripts/citecheck.py proposals/174-a-rank4-duflo-moore-modular-object/bib174_r2.bib
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/174-a-rank4-duflo-moore-modular-object/appH-spliced-r2.tex bib/namcg.bib=proposals/174-a-rank4-duflo-moore-modular-object/bib-spliced-r2.bib --probe "Duflo" --probe "Aniello" --probe "standard pair built from the matrices alone" --probe "translations with positive generator"
```
Note: `edit174_r2.py` and `make174_r2.py` overwrite their own r2 outputs only, from pinned inputs, so re-running them is idempotent.

Kit and guard lines (from make174-r3.out):
```
payload guards: CLEAN   (CTRL-FIRED x23 kit; forbid-* x16 + 3 negative controls; escape-survival x6; required-tokens 35, x8 controls)
bib guards: CLEAN x2    (BCTRL-FIRED x6 per entry)
notation-collision (19 new symbols ...): CLEAN   CTRL-FIRED (5 injected)
reused-symbol definitions present in sec:status-A (20): CLEAN   CTRL-FIRED (2)
PRE   sha1 c5f79e808752add37ca0835057272d95c3ca357d  1080031 B
INS   sha1 634d42dc19b51a7b4ce5b0900f46a44635ab0b36  9330 B  CRLF=76
POST  sha1 5ad72b56adba3b04662ad1bac6bd46b6280db95f  1089361 B
anchor PRE line 1096, POST line 1172; payload POST lines 1096-1171
BIB PRE 40942 B -> POST 41590 B (sha1 1acf6e41562218d5eaf3053f09689bea3a2ccc37); 130 keys, all unique
bib POST equals the pinned bib-spliced-r2.bib (sha1 1acf6e41..., 41590 B); reused unchanged
```
Certificate (cert174-r3.out, appH-spliced-r3.tex + bib-spliced-r2.bib):
```
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 507 pages
probe 'Duflo': 3; 'Aniello': 1; 'Plancherel modular Hamiltonian': 1; 'standard pair built from the matrices alone': 1
git diff --check rc=0; control FIRED; scratch trees removed: True
CERT PASS
```
**Overfull scan:** no box wider than 2pt, and 0 overfull boxes in total.

**r3 hashes** (r2 INS cb1480dc... 9,307 B and POST 4431d929... 1,089,338 B are superseded):
- appH: PRE c5f79e808752add37ca0835057272d95c3ca357d (1,080,031 B); INS 634d42dc19b51a7b4ce5b0900f46a44635ab0b36 (9,330 B); POST 5ad72b56adba3b04662ad1bac6bd46b6280db95f (1,089,361 B).
- bib: PRE b46df27cd4d8eaa5da7b9d6d3f5f969746e58571 (40,942 B); POST 1acf6e41562218d5eaf3053f09689bea3a2ccc37 (41,590 B).
- Other files: payload_src_r3.tex 74fe110c2d5967cf57d4381ad22245acd264e736; payload_src_r2.tex 36949149245fc9f89d2523f567a5b08b613ac2e8; bib174_r2.bib 2c2079635f209939bbe2c7de7edacf0fcf2c2671.

## Decisions Taken

- **r3, finding 1: the first option, verbatim** ("...the Plancherel modular Hamiltonian \(-\ln h_{\mathrm P}\)."). It names the modular Hamiltonian in the book's convention H = -ln rho, consistent with payload L69. Rejected: the alternative "the generator \(\ln h_{\mathrm P}\) of \(\sigma^{\mathrm P}\)", which is equally correct but duplicates the word "generator" already used at L48.
- **r3, optional findings 2-4: not adopted**, to keep the round to the one required line.
- **F6: option A, not option B.**
  - I read Aniello's text myself and it states the needed sentence. Option A keeps the more informative identification: h_P = 𝒞⁻² is DM's formal degree, and this is what links the Plancherel weight to DM's own object.
  - I narrowed the gatekeeper's snippet from "in the wavelet literature" to "in~\cite{Aniello2003}", because Aniello is the source I actually read.
  - Rejected: option B (less information, though safe), and citing Milad–Taylor (not read by me).
- **Bib record.** arXiv-only `@misc`, because the journal DOI was not verified. The journal reference string shown on the arXiv page was not added, because no identifier for it was checked.
- **Führ–Mayer Thm 2.1 at L18: not cited.** The L18 identity is proved in place. Citing Führ–Mayer would need its own reading and verification and adds no derivation. Kept out to keep the package minimal.
- **F7: ψ₁, ψ₂**, as the gatekeeper suggested. Both are absent from sec:status-A. The bare `\psi` stays for generic vectors elsewhere in the payload, as in r1; the gatekeeper raised no finding on it.
- **F9: all three half-sentences adopted.** They connect the standard pair to the existing dictionary-free cut family (P_{π/2}). That makes the half-sided structure visibly a structure on an already-recorded, chart-free cut, which feeds avenue 4 (spectral-cut subalgebras) of the ranked list.
- **F10: the closer is kept** (precedent).

## Milestone assessment

Routine. The r1 and r2 assessment is unchanged: a sub-lemma on the identification side, not a milestone and not a breakthrough.

## Status-label recommendation

**Current critical-path set,** from ch17 and the ledger at full-GR / matrix-derived scope: A, B, C, D1, E, F, G-derived, N.

**Affected labels:** none. Problem A remains "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

## Author decision needed

None.

## Remaining open step

Unchanged from r1. The Missing step (appH L1096–1103) remains open. On this background the ranked avenues are:
1. second quantization to a von Neumann HSMI;
2. a matrix-derived vacuum from the Gaussian fluctuation operator;
3. K₀ against X₀;
4. restriction to the spectral-cut subalgebras. F9 now makes the link explicit: 𝓗₋ = range P_{π/2}.
5. other backgrounds (bottom).

Beyond these: error control, the general matrix model, and the continuum limit.

## Special instructions for the gatekeeper

- **r3 re-check:** only payload L50 changed (diff in "Changes from r2"); re-run edit174_r3.py, gen_make174_r3.py, make174_r3.py and the certificate; confirm INS 634d42dc... and POST 5ad72b56..., and that the bib POST is the r2 one.
- **R-F6.** Re-read Aniello quant-ph/0302200v3, §2, Theorem 1 and the paragraph after it ("Duflo and Moore call the square of D_U^{-1} the formal degree of the representation U"). Check the orthogonality convention against the payload's display; the vector roles are swapped as stated in R-F6.
- **R-F3 and R-F9.** Check the trace-class argument (R-F3) and the phase-family algebra cJΔ^{1/2}(c^{1/2}ψ) = c^{1/2}ψ (R-F9).
- **Must not be asserted** (r1 list unchanged): no H_D/U_ent identification, no HSMI of von Neumann algebras, no matrix-derived vacuum, no region claim for the a-half-line, and no selection of (α,n), the ordering datum or 𝓛. The phase of J_𝓛 is now stated explicitly.
- **DM's own text is still unread.** Do not upgrade "as stated in Aniello" to a direct verification of DM.
- **Finding 1** (full scan, S1–S5) is still on the gatekeeper side. No researcher action was taken.
