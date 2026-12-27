VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M5 | FLAGS: AUTHOR-DECISION, RESEARCHER-DECISION | PROGRESS: first | OPEN: 0/4

## Verdict
The core mathematics is sound and I re-derived it independently: the positive-mixture lemma, the exact rank-4 Euclidean transfer, the Lorentzian G with R = 2/r², and ω(J) = W_Θ M_ω W_Θ⁻¹. But four major scope and consistency defects remain: the headline overclaims, the lemma's hypothesis is misstated, Result 5 proves an analogue rather than clause (K), and R1 is internally inconsistent. They must be fixed before the core decision A-302-1 goes to the author.

## Source reading
**This was a full scan (rule 3(c), STRUCTURAL package), done by hash carry-forward plus a fresh delta read.**

I re-hashed every file in the current `chapters/**/*.tex` manifest myself: 30 files.
- **29 files are carried forward, not freshly read.** They are byte-identical to the last full scan's manifest, `scratch/gk298/manifest-sha1.txt`, whose read is attested in `scratch/gk298/scan-attestation-1..5-of-5.md`. All 29 SHA-1s match, for example:
  - ch03 `97f4fd9c…` (38011 B)
  - ch04 `8900666d…`
  - ch08 `0bfbb4c6…`
  - ch17 `6da033e1…` (40850 B)
  - the full list is identical to `scratch/gk302/manifest-sha1.txt`.
- **appH changed:** `e23308cfbee821b4166329eeada55eaffda6d512` (1723546 B) now, against `3bc5e5b6…` (1690206 B) at gk298.
  - The backup `scratch/integ298-backup/chapters/appH-microscopic-proofs.tex` hashes to `3bc5e5b6051d0c31bf5d5f2076e27388fffc354c`, as claimed.
  - A Python difflib comparison (CRLF-split) finds exactly one opcode: a 206-line insertion at current L2854–3059 (items 212–215), with no deletions or replacements.
  - I read that delta in full: the slice/momenta/state paragraph, tangency, Gauss law/centre, and the third-term order. Each of these paragraphs disclaims "derive the dictionary assumption" and treats only R-b1 data. Nothing in them bears on clause (K), (C) or (Φ), and nothing contradicts the proposal.

**Targeted passages, read fresh:**
- appH:
  - L15–24 (A ledger label);
  - L94, L120–124, L140;
  - L148–222 (rank-4 point, Weyl pairs, trace, local form, per-order vanishing);
  - L642–646;
  - L1320–1364 (quadratic fluctuations);
  - L2599–2617, L2641;
  - L3061–3088 (Missing step);
  - L3810, L3819–3822;
  - L6700, L6712, L7064, L7457, L7544, L8584, L8694 (consumers of eq:g-from-e);
  - L7278, L7673, L7700–7701, L7789–7790;
  - L7962–7979 (kinetic-tensor signature, fibre average);
  - L8812–8822;
  - L8979–9000;
  - L10213, L10215–10216.
- ch03: L70–95, L186–206, L228–238, L280–290, L343–366.
- ch04: L150–175 (def:composite-metric, eq:g-from-e, ass:nondeg) and L320–345 (ass:lorentzian at L328).
- ch08: L284–316.
- ch17: L390–418 and L683–740.

**Digest:** `make_digest --check` is vacuous on this dirty tree, so I relied on the re-hash instead.

**No unreadable files.**

## Claim under review
**The claim.** Route (a) of Problem A splits into a map clause (M) and a kinetic-matching clause (K), plus the obligations (H), (W), (C), (Err) and (Φ). The proposal claims:
- (M) has a chart-free matrix form through the Jordan/adjoint pair and the 207 calculus.
- (K) is decided by the signature of the contraction: it is negated for positive mixtures of four-coordinate real transfers against η, and holds exactly with a Euclidean contraction, including on the rank-4 point.
- A Lorentzian contraction on the rank-4 point gives an exact transfer onto a curved Lorentzian G.

It then poses core decision A-302-1 (R1, R2 or R0). No payload is proposed.

**Original target** (ch17 L721–723): "Assumption dictionary is derived, or the chains of the other items are re-derived without invoking it. Renaming the same map does not meet this item." Route (a), ch17 L400–402: "specify the Hilbert space, Weyl map, continuum limit, and error at each order in Θ".

**Current labels, verbatim:**
- Problem A (appH L16–17): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- Problem E: appH L7790 "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label." and ch17 L412 "OPEN; CRITICAL PATH for the matrix-derived label."

## Checks performed
**Reproduction pack, re-run in the proposal folder:**
- `verify_302.py`: ALL PASS, including the S2c, S4c and S5c controls.
- `s6_detail.py`: det K = −ℓ⁸(x₂²+x₃²)⁴ for time on E₂ and on E₃.
- `s7_kcone_curvature.py`: Ricci tensor supported on the (2,3) block, scalar curvature 2/(x₂²+x₃²).
- No mismatches with the pack.

**My own independent script** (scratchpad `k6.py`, a separate sympy Christoffel/Ricci routine):
- ρK = 1 for weights w = (+,+,+,+).
- For time on E₂ or E₃, ρK = R(φ) ⊕ 1₂ with det −1. For time on E₀, the rotation sits on the (2,3) block.
- G = (ρK)⁻¹ has signature (3,1) at a sample point, G₂₂ = +1, and R = 2/r².

**Re-derived by hand:**
- **Result 4.** K⁰⁰ = |E|². η_{μν}K^{μν} = −tr((ηΘ)²) = 2(|B|²−|E|²). Matching gives Σw|E|² = −c and Σw(|B|²−|E|²) = 2c, so Σw(|E|²+|B|²) = 0. The invariant content is that Σw K⁰⁰ ≥ 0 always, whereas a correct-sign η-match needs K⁰⁰ < 0.
- **Result 5.** By L216 and L184, Σ_k‖[X_k,Q(f)]‖²_HS = (2π)⁻²∫ρ ∂f̄ ΘᵀΘ ∂f. Then L200 (ΘᵀΘ = ℓ²r²·1) and L180 (ρ = ℓ⁻²r⁻²) give (2π)⁻²∫|∇f|². The f are compactly supported in Ω, which is inside L218's polynomial-growth class. All weights equal is stationary (L154, w₀ = w₁).
- **Result 6.** The same computation with diag(w) gives (2π)⁻²∫ ∂f̄ (ρK) ∂f = (2π)⁻²∫√|G| G^{μν}∂f̄∂f, since |det G| = 1.
- **Result 3** is consistent with L3822 ([J_μ, ad_ν] = iΘ^{μν} at the constant block, i.e. ½(L+R)_C with C = iΘ) and L2641.
- **Principal-symbol claim** (exit (iv), L1334):
  - Σ_l w_l ad_l² acts on symbols as Q(D_l² f) (L218), with principal symbol ξᵀ(Θᵀdiag(w)Θ)ξ = K-Laplacian.
  - −2[[X_l,X_k], a_l] = −2iℓc_{lk}{}^m[X_m, a_l] is first order.
  - −[X_k,[X_l,a_l]] is second order and is removed only by the background-gauge term (L1338).
  - So the claim holds for the adjoint scalar and, for gauge fluctuations, in background gauge only (see m6).

**Citations of chapter passages.** Every cited passage exists and says what is quoted, including:
- ch17 L401, L691, L716–718, L723;
- ch03 L75–77, L87–94, L195–204, L233–237, L285–289, L349–362;
- appH L16, L166, L642–646, L3062–3065, L3075–3077, L7700, L8818, L8820 and L10216 (the escapes list, including "overturns Equation eq:g-from-e and the recorded Problem-D and Problem-F consumption").
- Audit Q6 (`reports/graph/a-closure-audit-gk-20261227.md` L104, "no positive foothold") and ledger 207 (L9681, "not the ch17 Weyl map") are confirmed.
- **Exception:** the "D = 5" attribution to L7977 is wrong (m1).

**Not applicable, because there is no payload:** payload_kit, certificate, build, overfull scan, citecheck. There are no new BibTeX entries. The literature in the proposal was read from abstracts only and is not independently verified. Nothing is attributed in manuscript text.

**git status.** Outside the proposal folder, the only modified files are `.claude/agents/visual-bridge.md` (09:25), `chapters/appH-microscopic-proofs.tex` (15:59, integration 215), `reports/ledger.md` (16:00) and `reports/graph/frontier.yaml` (16:05). All four predate the proposal folder (created 16:14–16:20). The proposal folder is untracked and contains only its own four files. The package changed nothing outside its folder.

## Findings
**M1 (major). The headline overclaims.**
- Location: first-line claim and the closing sentence of its first block.
- Re-verified: the no-go holds only for four coordinates, real Θ, transfers of one contraction type, positive weights, and the η-cone imposed in the matrix labels. The proposal itself lists D > 4, loops, non-quadratic terms and mixed signs as open.
- Required action. Replace
  > Route (a) therefore cannot be completed under the current core: matching to the scaffold g^(0), with a Lorentzian contraction. Every exit that keeps spacetime emergent and is not a renaming is a core decision that couples A to E or to F.

  with
  > Within the four-coordinate class of same-type quadratic transfers and their positive mixtures on real data, clause (K) (matching to the scaffold g^(0) = η in the matrix labels, with a Lorentzian contraction) is not derivable under the current core. D > 4 mixtures, loop-induced or non-quadratic transfers, and mixed-sign sectors are not covered and remain open. Each exit surveyed in §3 that keeps spacetime emergent and is not a renaming is a core decision coupling A to E or to F.

**M2 (major). The lemma's hypothesis is misstated.**
- Location: Result 4, §2(ii) ("An overall sign, from the dagger contraction, is absorbed in c"), exit (iv).
- Re-verified: L10216(i) says "plain and dagger contractions give the two overall signs". A positive mixture of plain and dagger transfers is therefore a mixed-sign mixture of K's, and S4c shows those are solvable.
- Required action:
  - Add to the hypotheses of Result 4: "all transfers of one contraction type (all plain or all dagger), so that the overall sign is common".
  - In exit (iv), replace "but realizing them would require blocks with opposite contraction signs. That is a core datum." with "realizing them requires either blocks with opposite contraction signs or a positive mixture of plain and dagger transfers (L10216(i)); no realization in the core is known."

**M3 (major). Result 5 proves an analogue, not clause (K).**
- Location: first line ("With a Euclidean contraction, it holds exactly") and §2(iv) ("Matching with g^(0) = δ thus holds exactly").
- Re-verified:
  - Clause (K) (ch03 L358–361) contains "its sign in the signature (−,+,+,+)".
  - It presupposes the commutative condensate.
  - L166 says the rank-4 background "is not of the commutative form of Assumption dictionary".
- Required action. Replace "With a Euclidean contraction, it holds exactly, including the density weight, …" with "Its Euclidean analogue (matching to δ) holds exactly, including the density weight, on real self-dual constant Θ and on the noncentral rank-4 stationary point, a background outside the commutative-condensate premise of the clause; …".

**M4 (major). R1 is inconsistent as written.**
- Location: §3(ii), A-302-1 R1, T1, compatibility table.
- Re-verified, with one refinement:
  - (a) R1 defines g^(0) := the constant-Θ value of G. On constant backgrounds this is a fixed flat Lorentzian scaffold, consistent with ass:aux-metric ("fixed scaffold, usually taken flat"). But T1 and the table match on the curved, Θ-dependent G (R = 2/r²), which is not "fixed" or "not varied". Refinement: the conflict with ch03 L76 ("The physical metric g is not g^(0)") arises only if O-unify identifies g with G beyond the vacuum value. Numerical coincidence at the vacuum is already recorded (L6712).
  - (b) L10216 records this exit as one that "overturns Equation eq:g-from-e and the recorded Problem-D and Problem-F consumption". L8820 records that G = K⁻¹ is never the embedding g, and that e = ⟨Φ⟩/v forces G = 1 − 2nnᵀ. The proposal relabels all of this as O-unify without engaging either sentence.
  - (c) Under R1, clause (K) becomes true by construction at tree level (L10216 identity (i)). All of its sign content moves into O-unify.
  - (d) O-unify must enter the ch17 item-1 text itself. Otherwise R1 lowers the bar of item 1 (CLAUDE rule 3).
- Required action: state the scaffold definition consistently, either constant-Θ only or as an explicitly Θ-dependent effective metric with ass:aux-metric amended; address the L10216 "overturns" sentence and the L8820 constraint explicitly; add "ch17 item-1 text gains O-unify" to R1's list of exact core changes; state (c) plainly.

**m1 (minor). The L7977 citation is mislabelled.**
- The tensor diag(m², ⅓(2ℓ²−m²), …) is from "Base coordinates as matrices": four base coordinates with a bivector that depends on the fibre point, averaged with positive weight. That is an instance inside the lemma's class, and a consistency check (K⁰⁰ = m² > 0).
- The actual D = 5 datum in the same line is the five-matrix case of `Steinacker2018BB`: Lorentzian after averaging only for κ² > 1, with two mass parameters.
- Relabel the first as a consistency check, and cite the second as the D > 4 lead.

**m2 (minor). The symbol G clashes with appH.**
- appH L8814 defines G = K⁻¹. The proposal's G is (ρK)⁻¹ = g_ρ⁻¹. Rename it, for example G_ρ.
- The "36 nonzero Riemann components" count depends on the index convention; state the convention or drop the number.

**m3 (minor). D-302-2 and D-302-3 are notes, not discrepancies.**
- ch17 L688–691 grants freedom of order. It does not assert that A and E are logically independent.
- The ass:lorentzian premise of (K) is already explicit at L10216 and ch03 L195–196.
- Presentation B is written on the scaffold, so matching on it is consistent with ch03 L73–77.
- Downgrade both to dependency notes.

**m4 (minor). Result 3 needs scoping.**
- It is compatible with ledger 207, since ω(J) ≠ W_Θ, and the proposal should say so.
- The "chart-free map clause" restates L3819–3822 at A = 0 and constant Θ. It does not derive (M).
- The index placement iΘ^{μν}∂_ν differs from eq:dictionary's iΘ_{μν}D^ν; align it.

**m5 (minor). R1 adds a premise; it does not strengthen one.**
- Replace "it strengthens ass:emergent-op rather than adding a premise" with "it adds the obligation O-unify; L8820 records that ass:emergent-op read with the embedding metric is not discharged."

**m6 (minor). The principal-symbol claim needs its gauge qualifier.**
- I verified the claim above for the adjoint scalar.
- For gauge fluctuations it holds only in background gauge, since the middle term of L1334 is second order.
- In exit (iv), replace "which is ad² and hence the K-Laplacian" with "which for the adjoint scalar, and for gauge fluctuations in the background gauge of L1338, is Σ_l w_l ad_l², with principal symbol the K-quadratic form".
- Keep the literature labelled "not independently verified".

**m7 (minor). D-302-1 is upheld in narrower form.**
- appH L94–140 and L150–222 supply (H), (W), (Err) in two classes, and (C) partially in the flat class. Each passage disclaims deriving the dictionary.
- There is no foothold for (K) or (Φ).
- Record this as a narrowing of an audit report. It is not a `PRIOR-CLAIM-ERROR`.

**m8 (minor, new). Result 4 omits the integrated signature statements.**
- appH L7969(i) already states that Euclidean contractions and their positive averages give positive-semidefinite kinetic tensors. L7969(iii) and L7977 state that fibre averages of (3,1) tensors can change signature.
- Result 4 should cite these. It should also note that L7977 (m² > 2ℓ²) gives a positive mixture that is Lorentzian, with η-time inside its cone but the overall sign reversed.
- This shows that what the lemma excludes is the correct-sign η-match (Σw K⁰⁰ ≥ 0), not Lorentzian signature as such.

**m9 (minor, new). R2's wording is inaccurate.**
- ass:lorentzian (ch04 L328) is stated for η_AB of the condensate. Its extension to η_IJ is ch03 L195–196.
- Replace "Restrict ass:lorentzian to the composite metric" with "delete the clause of def:matrix-coords-ext (ch03 L195–196) that retains the Lorentzian signature of η_IJ as Assumption lorentzian; ass:lorentzian itself is unchanged".

**Incidental, outside this package (not counted).** Existing prose hard-codes chapter numbers: ch03 L78 ("Chapter~8") and ch04 L333 ("Chapter~10"). The manuscript convention is `\ref`. Route this to a future consistency item.

## Scope of what is established
**Proved (exact identities):**
- the J/ad identities and ω(J) = W_Θ M_ω W_Θ⁻¹ at the constant block;
- the no-go for four coordinates, real Θ, one contraction type and positive weights against the η-cone in matrix labels, with K(u,u) ≥ 0 on η-timelike u and Σw K⁰⁰ ≥ 0;
- Euclidean matching for real (anti-)self-dual Θ;
- the exact rank-4 Euclidean adjoint-scalar transfer (2π)⁻²∫|∇f|², at every order in ℓ and for every Q_{α,n};
- with time on E₂ or E₃, the exact transfer (2π)⁻²∫√|G_ρ| G_ρ^{μν}∂f̄∂f, where G_ρ is Lorentzian, has R = 2/r², has its time in the (x₀,x₁) plane, and makes the η-time label G_ρ-spacelike.

**Classification.** These are bounded no-go and conditional sharpenings. Nothing is DERIVED; everything is PROGRAMME-CONDITIONAL. A stays "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." E stays OPEN / CRITICAL PATH. No label changes. Not a breakthrough. M2 applies at most weakly, since the result extends a recorded single-transfer no-go; M5 is the operative trigger.

**Open avenues, ranked:**
1. **T1, decision-neutral, within the current core.** Derive the full Hilbert-Schmidt fluctuation operator on the rank-4 point (L1329–1338) in Weyl-symbol form:
   - principal part on G_ρ in background gauge;
   - the explicit flux term;
   - the per-order remainder;
   - the energy sign for G_ρ-time.
2. **R1-type effective-metric reading.** Viable only with a consistent scaffold, O-unify written into ch17 item 1, and an answer to L8820's constraint G = 1 − 2nnᵀ and L8818's 3-against-7 count.
3. **D > 4 transfers and fibre averages** (def:matrix-coords-ext; the `Steinacker2018BB` five-matrix signature change recorded at L7977). These are outside the lemma, but ch03 L201 already negates single transfers for every D ≥ 4.
4. **Loop-induced or non-quadratic transfers.**
5. **Mixed-sign sectors** (plain/dagger mixtures). These need a realization in the core.
6. **R2 (Euclidean contraction).** It moves all sign content to E, where L7673 and ch17 L414–416 already bound it.

## Author decisions (stated exactly)
These are to be posed after round 2 fixes M1–M4. Until then the default is R0 (no core change).

- **A-302-1.** Choose one of the following for the matching clause of ass:dictionary (ch03 L358–361):
  - **R1.** Matching on the matrix-derived G_ρ = (ρK)⁻¹. This requires:
    - a corrected scaffold statement in ass:aux-metric;
    - the O-unify obligation, written into the ch17 Problem A item-1 text;
    - an explicit answer to appH L10216's "overturns eq:g-from-e" sentence and to L8820.
  - **R2.** Euclidean matrix-index contraction δ_IJ in def:matrix-coords-ext and eq:Smatrix, with the "(−,+,+,+) sign" content moved to Problem E.
  - **R0.** Keep the core, and record route (a)'s clause (K) as negated in the stated class.

  R1 and R2 change what "Assumption dictionary is derived" requires (ch17 item 1) or move content between critical-path items A and E. That is an author-level scope change, not covered by the structural pre-approval.
- **A-302-2.** Whether to add obligation (Φ), the Presentation-A carrier of Φ^I_A, to route (a) in the appH Missing step (L3062–3065).
- **A-302-3.** Whether ch17 L688–691 should note that A's clause (K) presupposes E's premise. My recommendation is no text change, since this is already explicit at L10216 and ch03 L195–196 (m3).

**RESEARCHER-DECISION.** Whether to dispatch T1 now, before the author rules, since it is decision-neutral and within the core. Options:
- (i) T1 now (recommended; it feeds both R1 and R2 and directly tests the infrared kinetic transfer);
- (ii) the D > 4 averaged-transfer avenue first;
- (iii) wait for A-302-1.

## Recommended disposition
Revise: round 2 is a text-only revision of the proposal file, with no payload.
- Fix M1–M4 and m1–m9 as specified above.
- Then forward A-302-1, A-302-2 and A-302-3 to the author as the M5 milestone.
- Nothing is to be integrated. No manuscript text is proposed, and no label change follows.

Relevant files:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\302-a-route-a-dictionary-scoping\proposal-r1.md
- C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk302\review-math-r1.md
- C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\chapters\ch03-matrix-action.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\chapters\ch17-agenda.tex
- C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\k6.py (independent check)
