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
