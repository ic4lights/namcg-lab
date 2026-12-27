# Proposal 296-a-hs-proper-time-replica, round 2

Proposed ordinal 210. Problem A, chain 4, edge A.O1-a. Round 2 answers `review-r1.md` (ACCEPT WITH REQUIRED REVISIONS; wording only, no new physics).

## Response to review-r1

| Finding | Severity | Action in r2 |
|---|---|---|
| 1 (payload (i): restricted-state identity vs regularised cover data; P_ω → P̂_ε link) | major | **Fix A applied verbatim.** One sentence is added after the last sentence of (i). It records two things: the cover-integral data along P̂_ε with the same proper-time limits are a prescription, and the link to P_ω is the linear-functional input of 209 (vi). |
| 2 (payload (iv): first order in \|b\| vs 209 (vi) relative \|b\|²) | major | **Fix B applied verbatim.** The last sentence of (iv) is replaced. It now says three things: H_S′ does not require slow variation on the scale \|b\|; ω then enters at first order in \|b\|, through the odd part of the half-space kernel; and this is not the relative order \|b\|² that 209 finds under slow variation. |
| 3 (H factor-2 ambiguity) | minor | **Fix C applied verbatim.** H is now the trace of the second fundamental form of ∂R in Π, for the outward normal. That is the convention for which δA = ∫H δn, which matches −1/(48π). |
| 4 (sign of Δ_Π) | minor | **Fix D applied verbatim:** "the nonnegative Laplacian of Π". This is consistent with B's Δ_n (appH L3584). |
| 5 (Result §4 overstates) | minor, proposal only | Result §4, the obstruction paragraph and the stale-passage note are reworded to "does not by itself exclude". No payload change. |

**Check of the fixes before applying.** I found no error.
- "item~(vi) of the preceding paragraph": the payload is spliced directly after the 209 paragraph, so that paragraph is the preceding one. Item (vi) there (PRE L2655–2729, range line 67) states the input "the first-order change of the regularised entropy with the cut is the pairing of \dot P_\omega with a kernel".
- "relative order |b|² found there under slow variation": 209 (vi) says "\omega only at relative order \lvert b\rvert^2" (range line 69).
- Fix B adds one bare number, the "2" in \lvert b\rvert^2. That number is already on the number-provenance allow-list.
- Fix A adds no \ref, \cite or \Lambda token, so the r1 token pins still hold: \ref 3, \eqref 1, \cite 1, \Lambda 21, \kappa 5. The generator re-asserts them.

The exact change list is in `diff_r1_r2.txt`. The four payload edits are made mechanically by `fix_r2.py` from the review's quoted strings, with each anchor occurring exactly once.

## Result

H_S, the slow-variation input of item (vi) of the 209 paragraph, is treated in B's cover/proper-time replica scheme at the constant block. The setting is the slice tuple (J₁,J₃,J₄) with b_J ≠ 0 and q₁ = 0, so b₂ = 0 and Ṗ_ω acts on the slice.

1. **(i) Exact first-order reduction.**
   - Every off-diagonal real symmetric cut change T, Ṗ_ω included, is the derivative of O_ε1_RO_εᵀ with O_ε = exp(ε[T,1_R]).
   - As an identity of restricted quasi-free states, the cut change is a change of the operator −∂₂² + OᵀΔ_ΠO (Δ_Π the nonnegative Laplacian) at the fixed Jordan cut 1_R(J). That operator acts sheet-wise inside B's cover construction.
   - **(r2)** The payload now states two inputs explicitly. Taking the regularised replica data along P̂_ε to be the cover integrals of this operator with the same proper-time limits is a prescription. The link to P_ω at first order is the linear-functional input of 209 (vi).
2. **(ii) Exact symmetry lemma.** For a half-space, sheet relabelling (purity, R ↔ Π∖R) combined with the point reflection gives k_n(τ) = −k_n(1−τ). This holds for every n, every transverse b and every |b|Λ, given differentiability.
3. **(iii) Formal value** (Bisognano–Wichmann plus the first law). It is k(τ) = (b·n)²(1−2τ)/(π|b|⁴) in four dimensions and (1−2τ) in two. Both are confirmed symbolically and on lattice/hybrid regulators.
4. **(iv) Consequence for item (vi).** Dimension allows a tangent-half-space kernel of order Λ³ near ∂R.
   - Such a kernel would exceed the area variation by Λℓ.
   - Its |b|²-Taylor remainder would exceed it by Λℓ(|b|Λ)².
   - So **the slow-variation input H_S of (vi) does not by itself exclude these terms.** H_S is insufficient to control the size ordering at finite |b|Λ. This is not a false claim in the merged 209 text (review-r1, finding 2).
   - The lemma removes exactly the half-space part paired with the τ-even weight.
5. **What replaces H_S.** An assumption H_S′ on the response kernel of the Jordan cut 1_R(J) alone, which does not involve ω. Under it:
   - the Λ² term of the first-order cut response is that of 1_{R_ε}(J) at nontangent points, up to a relative error that tends to 0 with |b|Λ;
   - ω enters at relative order |b|Λ·ℓ/ℓ_ω, i.e. at first order in |b| through the odd part of the half-space kernel. **(r2)** This now explicitly differs from 209's relative |b|², which was obtained under slow variation.
6. **Formal regime.** In the formal flat-boundary regime the finite cut response depends on ω through (b·∂)r̂. The ω-independence therefore really rests on |b|L_UV ≪ 1.

**H_S is not derived.** It is replaced by a sharper, ω-free kernel assumption, H_S′. The would-be dominant tangent-half-space term is removed exactly.

## Target and status

Unchanged from r1; re-checked at r2.
- **Problem A** (appH L15–17, verbatim): `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.`
- **Original target** (ch17 `sec:ch17-done`, Problem A item): derive `ass:dictionary`, or re-derive the other critical-path chains without it.
- **Edge:** A.O1-a, the ω-independence of the L_UV² coefficient at first order (209 (vi)).
- **Dependencies:**
  - B's Jordan-cut construction and its area term, with constant proper-time limits;
  - F, for the Λ values;
  - `ass:emergent-op`, for diamonds.
- **Classification:** PROGRAMME-CONDITIONAL. Nothing is DERIVED for the target.
- **Discrepancies:** none between ledger and ch17.

## Source reading

- **Mode:** digest + targeted reads, as in r1.
- **PRE re-pinned at r2:** `chapters/appH-microscopic-proofs.tex` sha1 68740cdb593d055063229cec06e52f3684db9b3a, 1670064 B. This matches both the orchestrator pin and the review pin.
- **Re-read for r2:**
  - `review-r1.md` in full;
  - item (vi) of the 209 paragraph and its closer (PRE L2655–2729), for the Fix A/B references;
  - B's Δ_n definition (L3584), for Fix D.
- **No full scan:** the payload still changes no definition, assumption, scope or status passage. No unreadable files.

## Research and reasoning

The derivations of (i)–(iv), the numerical tier and the fork are **unchanged from proposal-r1.md, "Research and reasoning"**. The gatekeeper re-derived (i), (ii) and (iii) by hand and accepted them. The r2 changes concern only their statement.

- **Fix A (prescription and link).**
  - (i) is a statement about restricted covariances. B's regularised replica data are cover proper-time integrals of an operator, not functionals of the restricted state alone.
  - So defining the data along P̂_ε as the cover integrals of −∂₂² + OᵀΔ_ΠO with the same limits is a prescription. The payload now says so.
  - P̂_ε and P_ω have the same derivative, T = Ṗ_ω. Under 209 (vi)'s linear-functional input (the first-order change is the pairing of the derivative with a kernel), their first-order data therefore agree.
  - That is the existing input of (vi), not a new assumption.
- **Fix B (orders in |b|).**
  - In 209 (vi), slow variation on the scale |b| lets the Poisson expansion push ω to relative |b|².
  - H_S′ allows an O(Λ³) half-space kernel that is not slowly varying on the scale |b|. That such a kernel is generic is shown by (iii): k is linear in τ across the layer.
  - The τ-odd part of r, (½−τ)(b·∂)r̂, then meets that kernel at first order in |b|. This gives relative |b|Λ·ℓ/ℓ_ω.
  - The two statements have different hypotheses and are consistent.
- **Fix C.** With δn = −(ζ·n)cos(q·y) and δA = ∫H δn dA, H must be the trace of the second fundamental form (the sum of the principal curvatures), not their mean. The −1/(48π) coefficient is unchanged and refers to this H.
- **Fix D.** −∂₂² + Δ must be the positive Euclidean operator, so Δ_Π is the nonnegative Laplacian. This is consistent with B's Δ_n (L3584).

**Hypotheses of the bounded obstruction (reworded per finding 5).**
- **The obstruction.** The slow-variation input H_S does not by itself exclude a Λ³ half-space kernel.
- **Its hypothesis class:**
  - a generic kernel without symmetry;
  - smooth at the scale |b|;
  - paired over the straddling layer.
- **Relaxations explored:**
  - symmetry, which gives an exact cancellation;
  - the formal regime;
  - other regulators.

**Ranked open avenues** (as in r1, confirmed in review-r1):
1. **Derive H_S′ in B's proper-time scheme.** Route: a frozen-cone parametrix with an insertion linear in K and δL = [Δ_Π,Ξ]. This is the same machinery as C₁ = 0 at L3608–3618. *Positive, derivation-grade.*
2. **The frozen-cone kernel f(τ,|b|Λ) at n→1.** Its odd moment fixes the |b|Λℓ/ℓ_ω rate. The log-rate conjecture stays out of the text.
3. **b₂ ≠ 0.** (i) transfers verbatim; (ii) needs a reflection that is a symmetry of the slice data.
4. **H_T at tangency points.**
5. **|b|Λ ≳ 1.** Lowest priority.

## Claim classification

C1–C12 are as in r1, with two rows updated (C1, C8) and C9 restated:

| # | Claim | Class |
|---|---|---|
| C1 | P̂_ε = O_ε1_RO_εᵀ is a projection with derivative T. O_ε is canonical. The restricted covariances are the vacuum covariances of −∂₂²+OᵀΔ_ΠO (Δ_Π the nonnegative Laplacian) on A^J_R. | Established: exact, an identity of restricted states. Two inputs are now stated in the payload. Reading the regularised data along P̂_ε as cover integrals is a **prescription**. The first-order identification with P_ω uses **209 (vi)'s linear-functional input**. |
| C8 | A Λ³ half-space kernel would exceed the area variation by Λℓ, and its Taylor remainder by Λℓ(\|b\|Λ)². H_S does not by itself exclude them. | Established (dimension/estimate; "allows", not "is"). |
| C9 | Under H_S′, the Λ² cut term is that of 1_{R_ε}(J), with relative error → 0 with \|b\|Λ. ω enters at relative \|b\|Λℓ/ℓ_ω: first order in \|b\|, not 209's \|b\|², which holds under slow variation. | Conditional (PROGRAMME-CONDITIONAL). |

The other rows are unchanged:
- C2, C3: established.
- C4: conditional on differentiability.
- C5, C6: formal.
- C7: numerical tier.
- C10: unresolved.
- C11: conjecture, not in the payload.
- C12: unresolved.

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex` only. Insert one paragraph directly after the item-209 paragraph, immediately before Problem A's Missing step.

- **Anchor** (full, CRLF, occurs exactly once in PRE, at line 2731): `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:`. The short form occurs 9 times, so the full anchor is required.
- **Preceding text:** the 209 closer `…derive the dictionary assumption, and close nothing in Problem~A.`, asserted by the generator.
- **What is kept:** nothing is replaced. The 209 paragraph, including its H_S wording, is untouched.
- **Splice:** canonical `replace(anchor, payload+anchor, 1)`. The payload ends in CRLF CRLF.

```latex
\paragraph{The response of the replica data of the Jordan cut to the first-order change of \(P_\omega\): the tangent half-space cancels (derivation within the class; not closure).}
Keep the notation of the preceding paragraph with the tuple \((J_1,J_3,J_4)\), \(b_J\neq0\) and \(q_1=0\), so that \(b_2=0\) and \(\dot P_\omega\) acts on functions on the slice \(\Pi\) of the Jordan cut of Section~\ref{sec:status-B}.
Work in coordinates of \(\Pi\) in which \(G\) is Euclidean, which the affine covariance of the Weyl functional calculus allows, hold the state of the constant block fixed, and take the cover integrals of that section with constant proper-time limits \(\Lambda_{\mathrm{UV},s}\), of the order of \(\LUV\) of Equation~\eqref{eq:LUV-def}, and \(\Lambda\) the largest of them.
Where \(b\) is transverse to \(\partial R\), a pair \(\{y,y+b\}\) with exactly one point in \(R\) is \(\{z-\tau v,\,z+(1-\tau)v\}\) with \(z\in\partial R\), \(0<\tau<1\) and \(v=\pm b\) pointing out of \(R\) at \(z\).
For a real weight \(w\) on such pairs let \(T_w\) be the real symmetric operator with \((T_w\psi)(y)=w(y)\psi(y+b)+w(y-b)\psi(y-b)\), so that \(\dot P_\omega=T_\kappa\).

(i) \emph{Reduction to a change of the operator.} For every real symmetric \(T\) with \(1_RT1_R=0=(1-1_R)T(1-1_R)\), such as \(T_w\), the operator \(\Xi=[T,1_R]\) is real and antisymmetric, and \(\hat P_\epsilon=O_\epsilon1_RO_\epsilon^{\mathrm T}\), with \(O_\epsilon=e^{\epsilon\Xi}\), is a projection with derivative \(T\) at \(\epsilon=0\).
Since \(O_\epsilon\) acts in the same way on the test functions of the fields and of the momenta, it preserves their commutators, and the vacuum of the constant block restricted to the fields and momenta at \(x^2=0\) smeared in the range of \(\hat P_\epsilon\) has the covariances of the vacuum of \(-\partial_2^2+O_\epsilon^{\mathrm T}\Delta_\Pi O_\epsilon\) restricted to \(\mathcal A^J_R\), with \(\Delta_\Pi\) the nonnegative Laplacian of \(\Pi\).
That operator acts at fixed \(x^2\), so within each sheet of the cover, and the change of the cut is a change of the operator at the fixed Jordan cut \(1_R(J)\), inside the cover construction of Section~\ref{sec:status-B}.
This is an identity of restricted states; the regularised replica data along \(\hat P_\epsilon\) are taken to be the cover integrals of this operator with the same proper-time limits, and under the input of item~(vi) of the preceding paragraph, that the first-order change with the cut is the pairing of its derivative with a kernel, they change at first order as those of \(P_\omega\) when \(T=\dot P_\omega\).

(ii) \emph{The half-space.} Let \(R=\{n\cdot y<0\}\).
Relabelling the sheets below \(\Pi\) carries the cover glued cyclically across \(R\) to the cover glued across \(\Pi\setminus R\), for every operator that acts at fixed \(x^2\).
The point reflection \(y\mapsto-y\) of \(\Pi\) at fixed \(x^2\) is an isometry of the constant block that exchanges \(R\) and \(\Pi\setminus R\) and conjugates \(T_w\) into \(T_{w\circ\iota}\), with \(\iota(y)=-y-b\), which maps the pair at \((z,\tau)\) to the pair at \((-z,1-\tau)\).
Hence \(\Xi\) of \(T_w\) goes into minus \(\Xi\) of \(T_{w\circ\iota}\), and the cover integral of every sector, and so every R\'enyi trace, takes the same value on \(\hat P_\epsilon\) for \(w\) as on \(\hat P_{-\epsilon}\) for \(w\circ\iota\).
Suppose that the replica data are differentiable along these families, with first-order change \(\int_{\partial R}\int_0^1w\,k_n\,\mathrm d\tau\,\mathrm d\sigma\); by the translations along \(\partial R\) the density \(k_n\) depends only on \(\tau\), \(b\) and the limits.
Then, exactly,
\[
  k_n(\tau)=-k_n(1-\tau)
\]
for every replica index, every \(b\) transverse to \(\partial R\) and every value of \(\lvert b\rvert\Lambda\): a weight even under \(\tau\mapsto1-\tau\) changes no R\'enyi trace and not the entropy at first order.
Purity and the reflection are both used: for a thermal state of a harmonic chain, or a chain whose mass profile breaks the reflection, the computed density is not antisymmetric.

(iii) \emph{The formal value.} Without proper-time limits, the first law with the modular Hamiltonian of the half-space given by the Bisognano--Wichmann theorem~\cite{BisognanoWichmann1976}, for the massless scalar in four dimensions, gives
\[
  k(\tau)=\frac{(b\cdot n)^2}{\pi\lvert b\rvert^4}\,(1-2\tau),
\]
and \(1-2\tau\) in two dimensions.
The field at \(y\in R\) becomes \(\phi(y)+\epsilon w(y)\phi(y+b)\); the equal-time correlators of \(\pi\) and of \(\nabla\phi\) at separation \(b\) both equal \(-1/(2\pi^2\lvert b\rvert^4)\), and the jump of \(w\) at the inner edge of the layer contributes through \(\langle\nabla\phi(y)\,\phi(y+b)\rangle\).
For harmonic chains, and for a lattice in the normal direction with continuous transverse momenta, which share the purity and the reflection, the computed densities of the entropy and of the second R\'enyi trace are antisymmetric to about \(10^{-6}\) relative, the accuracy of the finite differences, and agree with these values within \(12\) per cent for \(b\) normal at \(b\cdot n=4\) lattice units, \(4\) per cent at \(7\), and \(0.1\) per cent for \(\lvert b\rvert^2=2(b\cdot n)^2\).
For a flat \(\partial R\), where the area does not change at first order, \(\kappa\) gives the finite change
\[
  -\frac1{12\pi}\int_{\partial R}\cos(q\cdot z)\,\frac{(b\cdot n)^2}{\lvert b\rvert^4}\,(b\cdot\partial)\hat r\,\mathrm d\sigma ,\qquad
  \hat r=\frac{\zeta\cdot\partial\omega}{b\cdot\partial\omega},
\]
up to terms of relative order \(\lvert b\rvert^2\) times the second derivatives of \(\hat r\), which depends on \(\omega\) beyond \(R\) unless \(\hat r\) is constant along \(b\) near \(\partial R\), as when \(\omega\) depends there only on the normal coordinate.

(iv) \emph{The cut term of item (vi) of the preceding paragraph.} Since \(q\cdot b=0\), \(\cos(q\cdot y)\) is constant on each segment, and \(\kappa=-\tfrac12\cos(q\cdot z)\,r\), with \(r\) the ratio of the averages of \(\zeta_J\cdot\partial\omega\) and \(v_J\cdot\partial\omega\) on the segment, which is \(\hat r\) at its midpoint up to \(O(\lvert b\rvert^2)\).
Write \(k_n=\lvert b\cdot n\rvert K_n\), with \(K_n\) the kernel of the response on the pair; dimension allows \(K_n\) of the tangent half-space at \(z\) to be of order \(\Lambda^3\) on pairs within \(\Lambda^{-1}\) of \(\partial R\).
Its pairing with \(\kappa\) would then be of order \(\Lambda^3\lvert\zeta\rvert\) per unit area, larger by \(\Lambda\ell\) than the change of the area term, which is of order \(\Lambda^2\lvert\zeta\rvert/\ell\) for a radius of curvature \(\ell\), and the remainder of the Poisson expansion applied to such a kernel would exceed it by \(\Lambda\ell(\lvert b\rvert\Lambda)^2\); a kernel slowly varying on the scale \(\lvert b\rvert\) does not by itself exclude these terms.
By (ii) the even part in \(\tau\) of the weight, which carries \(\hat r(z)\) and the factor \(\zeta\cdot n\), meets the half-space kernel with zero result at every \(\lvert b\rvert\Lambda\).
Assume that on pairs within a distance small compared with \(\ell\) of \(\partial R\) the kernel of \(1_R(J)\) is that of the tangent half-space, bounded by a multiple of \(\Lambda^3\), plus a part bounded by a multiple of \(\Lambda^2/\ell\) whose pairing with \(T_\kappa\) tends to the derivative along \(1_{R_\epsilon}(J)\) as \(\lvert b\rvert\Lambda\to0\), and let \(\ell_\omega\) be the length on which \(\hat r\) varies near \(\partial R\).
The half-space kernel then enters only through the odd parts in \(\tau\) of \(r\) and of the parametrisation of the layer about the tangent plane, at relative orders \(\lvert b\rvert\Lambda\,\ell/\ell_\omega\) and \(\lvert b\rvert\Lambda\).
Away from the points where \(b\) is tangent to \(\partial R\), the first-order change of the \(\Lambda^2\) term with the cut is therefore that of \(1_{R_\epsilon}(J)\),
\[
  -\frac1{48\pi}\sum_sw_s\operatorname{tr}\mathbb I_s\,\Lambda_{\mathrm{UV},s}^2\int_{\partial R}\cos(q\cdot y)\,(\zeta\cdot n)\,H\,\mathrm dA_G ,
\]
with \(H\) the trace of the second fundamental form of \(\partial R\) in \(\Pi\) for the outward normal, up to a relative error that tends to zero with \(\lvert b\rvert\Lambda\), and \(\omega\) enters it at relative order \(\lvert b\rvert\Lambda\,\ell/\ell_\omega\).
This assumption on the kernel of the Jordan cut alone, which does not involve \(\omega\), takes the place of the slow-variation input of item~(vi) of the preceding paragraph; it does not require the half-space kernel to vary slowly on the scale \(\lvert b\rvert\), and \(\omega\) then enters at first order in \(\lvert b\rvert\), through the odd part of that kernel, and not at the relative order \(\lvert b\rvert^2\) found there under slow variation.

These are an exact first-order reduction in (i), exact symmetry statements in (ii), a formal value from the first law with lattice and mixed lattice computations in (iii), and a conditional statement in (iv).
They do not derive the local form of the kernel assumed in (iv), its bounds or the rate of convergence, compute the kernel with the proper-time limits, or show that the regularised response approaches the formal value for \(\lvert b\rvert\Lambda\gg1\).
They do not treat the points where \(b\) is tangent to \(\partial R\), modes with \(b_2\neq0\) or \(b_J=0\), the slice, the momenta or the state at first order, the change of the state with the cut held fixed, several Fourier components or orders beyond the first, the electric centre or a gauge-invariant subalgebra, identify the regions with diamonds without Assumption~\ref{ass:emergent-op}, derive the dictionary assumption, and close nothing in Problem~A.
```

**Authoritative bytes:** `payload_appH_r2.crlf.tex` (sha1 4d9c2490131bc70eb050c772cea5848d4c3ba076, 9777 B, 54 CRLF). The LF source is `payload_src_appH_r2.tex` (sha1 4961c5d7c070ef8463289b93d27b479ab66a35c4). The block above is byte-identical to that source; `assemble_proposal_r2.py` asserts this.

- **Stale passages elsewhere:** none are made false.
  - The 209 (vi) supposition of "a kernel that varies slowly on the scale |b|" stays correct as a conditional hypothesis.
  - The new paragraph records three things, by reference to "item (vi) of the preceding paragraph": that this hypothesis does not by itself exclude Λ³ half-space terms, what takes its place, and that the resulting order in |b| differs.
  - (vi) itself is not edited.
- **References** (verified to exist and to be unique; cert 0 undefined):
  - `sec:status-B` ×2;
  - `eq:LUV-def`;
  - `ass:emergent-op`;
  - `\cite{BisognanoWichmann1976}` (bib L267, already cited in appH).

  No new labels and no bib change.

## Verification scripts

- **Unchanged from r1:** `verify_296.py` (sha1 972964c95ca0cc69eafee3a4a3383c59024e964b) and its outputs `verify_296.out` and `verify_296_offdef.out`. The gatekeeper re-ran these and got byte-identical output.
- **`fix_r2.py`** (sha1 979f07c39e51ece9d26fa14be3fac660469cf173). It applies Fixes A–D verbatim to `payload_src_appH_r1.tex`, asserting each anchor count is 1, and writes `payload_src_appH_r2.tex`.
- **`make_payload_r2.py`** (sha1 5f83e67fb6e95775dddf1c4b5a1ecbf84b6415a4). It is `make_payload_r1.py` with r2 file names, plus an r2-fixes guard: every Fix A–D string occurs once and the superseded r1 wording is absent, with its own positive control. It runs these checks in order:
  - PRE pin;
  - full-anchor uniqueness and the 209 context;
  - kit guards (24 controls);
  - backslash survival and its control;
  - status tokens and their control;
  - number provenance and its control;
  - splice and POST;
  - r2-fixes guard and its control.
- **`make_payload_r2.out`** (sha1 2394bd9ebcc0cc9c849bc1a5b3ed4d4d19efc14f): 28 CTRL-FIRED, 0 CTRL-DEAD.
- **Independent POST:** `pre.replace(anchor, ins+anchor, 1)` gives the same sha1 and length as `appH-microscopic-proofs-spliced-r2.tex`. The INS is ASCII, with no BOM, 0 bare LF and 0 bare CR, and ends in CRLF CRLF.
- **`cert-r2.log`** (sha1 539f06776c80714394dce7563af9220fa52324e9).
- **`diff_r1_r2.txt`** (sha1 b530014472012f47011165616fcb2ae991b6f6dd): the exact change list, followed by `diff` of the r1/r2 LF sources.

r1 artifacts are preserved unchanged.

**Reproduction pack.** Run from the repo root; each run takes at most 10 min.

```
python proposals/296-a-hs-proper-time-replica/verify_296.py            -> ALL CHECKS PASS (40)
python proposals/296-a-hs-proper-time-replica/verify_296.py --offdef   -> ALL CHECKS PASS (38)
python proposals/296-a-hs-proper-time-replica/fix_r2.py  (cwd = proposal folder) -> Fix A..D applied (anchor count 1); 9722 B
python proposals/296-a-hs-proper-time-replica/make_payload_r2.py
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/296-a-hs-proper-time-replica/appH-microscopic-proofs-spliced-r2.tex
```

**Expected invariant lines:**

```
PRE 68740cdb593d055063229cec06e52f3684db9b3a 1670064 B
anchor: full Missing-step anchor occurs exactly once (short form occurs 9 times)
anchor context: preceded directly by the item-209 paragraph closer
payload guards: CLEAN   (+24 kit CTRL-FIRED lines)
backslash-survival: CLEAN ; CTRL-FIRED backslash-survival
status/hard-number tokens: CLEAN ; CTRL-FIRED status-tokens
numbers in payload: [b'0', b'0.1', b'1', b'10', b'12', b'2', b'4', b'48', b'6', b'7'] ; unlisted: []
CTRL-FIRED number-provenance
INS 4d9c2490131bc70eb050c772cea5848d4c3ba076 9777 B 54 CRLF
POST 59c058c91ba33917e3c1006ea6f0ef8bf90e58a1 1679841 B (= PRE + INS: True)
insert at PRE line 2731 (before the Missing step of Problem A)
r2 fixes A-D: PRESENT, r1 wording: ABSENT ; CTRL-FIRED r2-fixes
CERT: rc=[0, 0, 0, 0]; undefined citations: 0, undefined references: 0, multiply defined: 0;
      Overfull hbox: total 0, > 2.0pt 0, max 0.000pt; 674 pages; git diff --check rc=0, control FIRED; CERT PASS
```

## Decisions Taken

- **Fixes A–D are applied verbatim.** Each was checked against the PRE: the 209 (vi) wording at range lines 67 and 69, and B's Δ_n at L3584. No error was found. Paraphrasing the fixes was rejected because it would only add surface to re-review.
- **The integrated 209 (vi) text is not edited.** This agrees with the review's judgement that neither M3 nor PRIOR-CLAIM-ERROR applies. The new paragraph supplements (vi) and reconciles the order in |b| explicitly.
- **r1 artifacts are kept byte-for-byte**, with new r2 files beside them, so the audit trail stays intact.

## Milestone assessment

Routine. The package gives an exact lemma and a sharpened conditional. No critical-path step is derived, and H_S′ remains an assumption.

## Status-label recommendation

- **Critical-path set** (ch17 + ledger): A, B, C, D1, E, F, G-derived, N.
- **Problem A:** `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.` Unchanged.
- No change is recommended.

## Author decision needed

None.

## Remaining open step

As in r1, three steps remain for (vi):
1. **Derive H_S′ in B's proper-time scheme.** This needs:
   - the curvature-part bound CΛ²/ℓ, with the 1_{R_ε} pairing limit;
   - the half-space bound CΛ³.
2. **H_T** at the tangency points.
3. **Differentiability** of the replica data along the T_w families.

Beyond (vi), Problem A also needs:
- b₂ ≠ 0;
- b_J = 0;
- the state change at fixed cut;
- several modes and second order;
- nonconstant backgrounds;
- the electric centre;
- route (a)/(b) of the Problem A item.

**Ledger wording:** as proposed in review-r1, which already uses "does not by itself exclude".

## Special instructions for the gatekeeper

- **r2 check scope.** Confirm that `diff_r1_r2.txt` shows exactly Fixes A–D and no other payload change. Then re-verify the PRE/INS/POST hashes and the cert line.
- **(iv) must still not be read as deriving H_S or closing (vi).** The Fix B sentence states a different order in |b| under a different hypothesis. It is not a correction of 209.
- **Integrator.** Use the same full anchor and `replace(anchor, payload+anchor, 1)`. Check POST 59c058c91ba33917e3c1006ea6f0ef8bf90e58a1 / 1679841 B, then run `scripts/build_check.py`.
