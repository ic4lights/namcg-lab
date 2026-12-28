# Proposal 302-a-route-a-dictionary-scoping, round 3  [STRUCTURAL - author only]

**Round 3 is a text-only revision with no payload.** It answers `review-r2.md` (ACCEPT WITH REQUIRED REVISIONS, M5, AUTHOR-DECISION + RESEARCHER-DECISION; findings N1-N3, m1-m6). Results 1-6 are unchanged from r2. Round 3 scopes Result 7 to a fixed identification frame, adds its covariant corollary (Result 7c) with a proof and a script check, writes the anti-renaming guard into R1c, restates the representative-vacuum consequence, and adds `verify_302_r3.py` with the required teeth.

**Change list (r2 to r3).**

| finding | where | change |
|---|---|---|
| N1 | A-302-1 R1c; §3(ii-c); Remaining open step | Admissible identification class written into R1c's exact core changes: the tangent index of Φ is identified with the matrix labels up to O(3,1). The item-1 text gains "an identification chosen so that O-unify_vac holds does not meet this item". New finding recorded: no current core equation couples ē to Θ̄, and under R1c Θ̄ enters eq:Smicro only in ways that do not lift the vacuum degeneracy (§3(ii-c), "Coupling"). R1c steps reordered: the core coupling of ē to Θ̄ ((Φ) is the candidate) now precedes O-unify_vac. |
| N2 | first-line claim; Result 7; new Result 7c; §3(ii-c); A-302-1 | Result 7 scoped to a fixed identification frame, using the review's snippet verbatim. Covariant corollary added with proof (canonical form of a non-null bivector) and checks T3-T6. "Coincides with the Euclidean matching class of Result 5" scoped to the fixed frame. O-unify_vac's Θ̄-side restated covariantly in A-302-1. |
| N3 | §3(ii-c) L10216 engagement; ch03 L75-77 bullet; compatibility table; stale list | ch03 L251-262 (eq:VEV) and appH L6712 added to the R1c stale list. The L10216 engagement now uses the review's snippet verbatim, with one clarifying sentence on what "adapted labels" means (no error found). "D/F consumption … preserved" replaced by "carries over after restatement". |
| m1 | §3(ii-c); register | "holds verbatim" replaced with the review's wording |
| m2 | first-line claim; change table | the M1 sentence now reads "coupling A to E, F or D1"; the M1 note is removed; "verbatim" is not claimed |
| m3 | stale list | the "not verified" entries are closed with the gatekeeper's r2 reading |
| m4 | `verify_302_r3.py` | teeth added: misaligned time row, ē = 1, boosted complex structure, generic \|B\| = \|E\| boosted into the class, B² ≠ E² control, GL(4) vacuity, adapted-label restatement, guard positive controls |
| m5 | Result 7 hypotheses | rephrased: only the identification of Φ's tangent index with the coordinate labels is used |
| m6 | R1c caveat (A-302-1, Author decision needed) | a wrong s excludes R1c at tree level |

**Snippets.** I found no error in either corrected snippet, and both are used verbatim:
- the Result 7 scope snippet, in Result 7 and Result 7c;
- the L10216 engagement snippet, in §3(ii-c).

One sentence is added after the L10216 snippet. It says what "labels adapted to G_ρ(Θ̄)" means, so that the restatement cannot be read as an identification choice that the N1 guard excludes:
- the adapted labels are reached from matrix labels by a δ-rotation that mixes time with space, not by an element of O(3,1);
- the restatement is therefore a change of coordinates applied to every tensor, made after O-unify_vac holds;
- it is not a re-identification of Φ's tangent index (check T7).

**First-line claim (r3).**
- **Map clause.** Unchanged from r2. In route (a), the map clause of `ass:dictionary` (eq:dictionary) can be reformulated without a chart on the Hilbert-Schmidt fluctuation space at A = 0 and constant Θ, using the Jordan/adjoint pair of appH L3819-3822. This is a reformulation, not a derivation of (M).
- **Kinetic-matching clause (K)** (ch03 L358-361) turns on the signature of the matrix-index contraction.
  - Within the four-coordinate class of same-type quadratic transfers and their positive mixtures on real data, clause (K) is not derivable under the current core. Here (K) means matching to the scaffold g^(0) = η in the matrix labels, with a Lorentzian contraction.
  - D > 4 mixtures, loop-induced or non-quadratic transfers, and mixed-sign sectors are not covered and remain open.
  - Each exit surveyed in §3 that keeps spacetime emergent and is not a renaming is a core decision coupling A to E, F or D1 (m2).
  - Its Euclidean analogue (matching to δ) holds exactly, including the density weight. It holds on real self-dual constant Θ and on the noncentral rank-4 stationary point, which is a background outside the commutative-condensate premise. On that point the adjoint-scalar transfer is exactly (2π)^-2 ∫ |∇f|^2 d^4x.
- **R1c (r3).** On constant backgrounds, the constant-Θ̄ scaffold exit R1c is consistent in content with ass:aux-metric and with ch03 L75-77, after the scaffold sentence is restated (m1).
  - Under R1c, (K) is true by construction at tree level, up to the fixed sign s.
  - Its sign content becomes the obligation O-unify_vac.
  - In a fixed identification frame, O-unify_vac holds iff Θ̄ is proportional to a δ-orthogonal complex structure with the time row aligned (Result 7).
  - Modulo the O(3,1) label symmetry, the Θ̄-side is the single invariant condition Θ̄_{μν}Θ̄^{μν} = 0 with Pf Θ̄ ≠ 0 (Result 7c).
  - Under unrestricted GL(4) identifications it is vacuous. R1c is therefore meaningful only with the N1 guard (admissible class: matrix labels up to O(3,1)).
  - The alignment cannot be derived until a core coupling of ē to Θ̄ exists. None exists at present; (Φ) is the candidate.
  - The book's representative vacuum eq:VEV fails O-unify_vac in matrix labels for every Θ̄.

No payload is proposed.

## Result / negative result (what is established; no overclaiming)

**Established.** Every item below is an exact identity or proof, checked by a script in this folder.

1-6. **Unchanged from r2** (proposal-r2.md, Results 1-6, with the r1/r2 scoping as accepted by review-r2):
   - (1) the route-(a) obligations (M), (K), (H), (W), (C), (Err), (Φ);
   - (2) the D-302-1 narrowing of audit Q6;
   - (3) the 207 / Weyl-map compatibility and the reformulation of L3819-3822;
   - (4) the positive-mixture no-go for same-type four-coordinate transfers;
   - (5) the Euclidean analogue, including the exact rank-4 transfer (2π)^-2 ∫|∇f|²;
   - (6) the Lorentzian contraction on the rank-4 point, which gives G_ρ = R(φ) ⊕ 1₂ with R = 2/r².

7. **(O-unify_vac lemma, fixed identification frame; N2 and m5 applied.)**

   Hypotheses:
   - Θ̄ is real, antisymmetric, nondegenerate and constant;
   - the matrix-index contraction is η = diag(−1,1,1,1);
   - G_ρ(Θ̄) := (ρK)^{-1} with K = Θ̄ᵀηΘ̄ and ρ = 1/|Pf Θ̄|;
   - ē is a point of the vacuum manifold Φ†Φ = v²𝕀 of eq:V (eq:vacuum-manifold), with the locked block real and normalized by v, so ēᵀē = 1 in the tangent index of Φ.

   The only identification used is that of Φ's tangent index (the index A of Φ^I_A, which carries the δ of Φ†Φ) with the coordinate labels: eq:vev-is-frame, "after the internal and tangent bases have been identified". Result 7 takes this identification in one fixed Lorentz frame of the matrix labels. It does not identify the matrix index with Φ's internal index, which ch03 L196-197 excludes. Put ḡ := ēᵀηē (eq:g-from-e at the vacuum) and m := the time row of ē.

   **Scope (review snippet, verbatim):** "In a fixed identification frame of the matrix labels, ḡ = cG_ρ(Θ̄) (c > 0) iff U is a δ-orthogonal complex structure and ē⁰ = ±Uᵀe₀. Modulo the O(3,1) label symmetry, the condition on Θ̄ is Θ̄_{μν}Θ̄^{μν} = 0, i.e. η_{μν}K^{μν} = 0, with Pf Θ̄ ≠ 0. Under unrestricted GL(4) identifications it is always satisfiable."

   Here U := Θ̄/√|Pf Θ̄|. In the fixed frame:
   - c = 1, and ḡ = G_ρ(Θ̄) = 1 − 2nnᵀ with n = Uᵀe₀ a spatial unit vector, so the η-time label is ḡ-spacelike.
   - The δ-orthogonal complex structures are exactly the real δ-self-dual or anti-self-dual unit bivectors, that is, E = ±B with |E| = 1. **In the fixed frame** the class therefore coincides with the Euclidean matching class of Result 5. This coincidence is not frame-invariant (T3).

   Proof: §3(ii-c), unchanged from r2 and re-derived in review-r2. Checks: `verify_302_r3.py` C0, C1, T1-T3; `verify_302_r2.py` V1-V4.

   Relation to L8820: L8820's class ω̂² = −1 is stated in a fixed frame as well. It is not a prior-claim error (review-r2 N2).

7c. **(Covariant corollary; new in r3, N2.)** Let the identification of Φ's tangent index with the coordinate labels range over the matrix labels up to O(3,1). A label change Λ ∈ O(3,1) acts by Θ̄ → ΛΘ̄Λᵀ, which preserves eq:Smatrix's contraction. Then:
   - (a) There is an admissible frame in which O-unify_vac can hold, i.e. a frame in which Θ̄/√|Pf Θ̄| is a δ-orthogonal complex structure, iff Θ̄_{μν}Θ̄^{μν} = 0. Equivalently η_{μν}K^{μν} = 2(|B|² − |E|²) = 0, with Pf Θ̄ = E·B ≠ 0.
   - (b) In that frame O-unify_vac holds iff, in addition, the time row of the vacuum point ē is ±Uᵀe₀ (the alignment).
   - (c) If the identification may be any GL(4) map, then for every nondegenerate Θ̄ there is an identification making ḡ = G_ρ(Θ̄). The condition is then vacuous.

   Proof: §3(ii-c), "Proof of Result 7c". Checks: `verify_302_r3.py` C0, T3, T4, T5, T6.

8. **(Representative vacuum; N3, gatekeeper corollary re-checked.)** In matrix labels the representative vacuum ⟨Φ⟩ = vδ (eq:VEV, ch03 L251-262) has ē = 1, so ḡ = η, which is the appH L6712 "coincidence exactly η at ⟨e⟩ = 𝕀".
   - η = cG_ρ(Θ̄) has no solution c for any real nondegenerate Θ̄: by Result 4 with a single transfer, or by Result 7, since m = e₀ is not ±u because u ⊥ e₀.
   - In labels adapted to G_ρ(Θ̄), an aligned vacuum is 𝕀 ⊕ R₃ with R₃ ∈ SO(3), which is δ up to a residual spatial rotation. Those labels are reached from matrix labels by an SO(4) rotation that is not in O(3,1).

   Checks: T2, T7.

**Negative results.**
- Unchanged from r2: under the current core, clause (K) is not derivable in the class of the first-line claim, and R1′ cannot carry eq:g-from-e under the current D/F chain in four coordinates.
- **New (N1).** No current core equation couples the vacuum point ē to Θ̄. eq:Smicro and eq:V do not contain Θ̄ (ch03 L219-243). Under R1c, Θ̄ enters eq:Smicro only through g^(0) = G_ρ(Θ̄). There:
  - in the kinetic term, the term vanishes on constant Φ;
  - in √|det g^(0)|, it equals 1 because |det G_ρ| = 1 (Result 6).

  So the entire vacuum manifold stays degenerate with respect to Θ̄ at tree level. The alignment part of O-unify_vac therefore cannot be derived from the current core, with or without R1c.
- The Θ̄-side condition Θ̄_{μν}Θ̄^{μν} = 0 is not selected by stationarity: every constant Θ̄ solves the equations (review-r2).

**Not established.**
- That any exit closes the original target.
- That anything selects the null class Θ̄_{μν}Θ̄^{μν} = 0, or the alignment.
- The sign s (T1(0); not computed).
- (M) beyond the classes stated; (C) for noncentral classes; anything about loops.

## Target and status (problem(s), current problem-ledger appendix status/priority, original target, dependencies)

- **Problem A.** appH L16-17: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
  - Original target, ch17 L721-723 (re-read this round): "Assumption dictionary is derived, or the chains of the other items are re-derived without invoking it. Renaming the same map does not meet this item."
- **Problem E.** "OPEN; CRITICAL PATH for the matrix-derived label" (unchanged).
- **Dependencies:**
  - E (ass:lorentzian);
  - F (ass:emergent-op);
  - D1, through eq:vev-is-frame, ass:frame-lock and eq:VEV, and through ch17 item 4 ("derived, not assumed");
  - N (appH L10213, L10216).
- **Rule-1 check.** There is no discrepancy between ch17 L721-723 and appH L16-24.

## Source reading (what was read in full vs skimmed; digest status)

**Pins.** I re-hashed all 30 `chapters/**/*.tex` files this round. 30/30 are present in `scratch/gk302/manifest-sha1.txt`, with appH `e23308cf…`, ch03 `97f4fd9c…`, ch04 `8900666d…` and ch17 `6da033e1…`. The manuscript is unchanged since rounds 1 and 2.

**Read in full this round:**
- review-r2.md and proposal-r2.md;
- ch03 L84-96 (ass:aux-metric), L140-158 (eq:Smatrix), L190-200 (def:matrix-coords-ext, the L195-197 clauses), L219-265 (eq:Smicro, sign sentence, eq:V, eq:vacuum-manifold, eq:VEV, ass:frame-lock opening) and L350-368 (ass:dictionary, the L362 no-go sentence);
- ch04 L84-100 (eq:higgs-frame, eq:vev-is-frame) and L150-170 (def:composite-metric, eq:g-from-e);
- appH L6712 (full line) and L10216 (full line, including the escape list);
- ch17 L718-726 (item 1).

**Targeted excerpt:** appH L10213, the class sentence "fixed flat background g^(0) = η".

**Not re-read by me:** appH L154, L1360 and L8979-9000. The m3 closure below rests on review-r2's reading of them and is attributed as such.

**This is not a full scan** (digest + targeted reads).

## Core-aspect register delta (aspects examined/changed; file:line; dependents)

This updates the r2 register; entries not listed are unchanged.

- **ass:aux-metric, ch03 L87-94 (m1).**
  - Under R1c its content is preserved: fixed, flat, not varied.
  - The sentence "g^(0) = η" is restated as g^(0) = G_ρ(Θ̄), equal to η in adapted labels.
  - Classification: emergence-preserving under R1c.
- **eq:vev-is-frame (ch04 L91-95), ass:frame-lock (ch03 L265), eq:VEV (ch03 L251-262).**
  - The identification of Φ's tangent index with the coordinate labels is the locus of O-unify_vac. Its admissible class decides whether O-unify_vac has content (Result 7c):
    - one fixed frame: Result 7;
    - O(3,1): null invariant plus alignment;
    - GL(4): vacuous, i.e. a renaming.
  - eq:VEV's sentence "a basis has been chosen that identifies four internal directions with the tangent directions" is a chosen basis. Under the N1 guard it cannot be used to meet O-unify_vac.
  - Dependents: D1 (ch17 item 4), appH L6712, L8820.
  - Classification: emergence-preserving. Under R1c it is emergence-critical, as the anti-renaming locus.
- **Vacuum degeneracy with respect to Θ̄ (new entry).**
  - No core equation couples ē to Θ̄ (Negative results, N1).
  - Dependents: the O-unify_vac alignment; D1's derived locked frame.
  - Candidate coupling: (Φ).
- **ch17 item 1, L721-723.** Under R1c it gains O-unify_vac together with the admissible class and the anti-renaming sentence (A-302-1).

**Changed by this package:** nothing (no payload). **Candidate for redaction:** none.

## Research and reasoning (the derivation or obstruction chain; literature checked vs not verified)

### 1, 2. Obligations and why (K) is a signature question
Unchanged from r2 §1-§2.

### 3. Exits

(i), (ii′) R2, (iii), (iv) and (v) are unchanged from r2 §3. R1′ (ii-′) is unchanged and not recommended.

**(ii-c) R1c: constant-Θ̄ scaffold (r3).**

- **Definition.** Unchanged. On a constant condensate Θ̄, set g^(0) := G_ρ(Θ̄) = (ρK(Θ̄))^{-1}.
  - It is constant, flat, Lorentzian, fixed and not varied.
  - It is matrix-built.
  - It depends only on the direction of Θ̄.
- **ass:aux-metric (m1).** Content preserved. The sentence g^(0) = η is restated as g^(0) = G_ρ(Θ̄), equal to η in adapted labels.
- **ch03 L75-77 (N3).** "The physical metric g is not g^(0)" is preserved, because R1c identifies no field with g^(0).
  - The vacuum agreement ḡ = G_ρ(Θ̄) is a value, but it is not the value that the book currently records. In matrix labels the representative vacuum eq:VEV gives ḡ = η (appH L6712), and η ≠ cG_ρ(Θ̄) for every Θ̄ (Result 8).
  - Under R1c the agreement must come from a derived vacuum point, not from eq:VEV as written.
- **What (K) becomes.** Unchanged: true by construction at tree level, up to the fixed sign s of eq:Smatrix (T1(0), pending). All sign content moves into O-unify_vac.
- **Admissible identification class (N1, new).** The content of O-unify_vac depends on which identifications of Φ's tangent index with the coordinate labels are allowed (Result 7c):
  - Under GL(4), O-unify_vac is always satisfiable (7c(c)). That is a renaming under ch17 L723.
  - R1c therefore fixes the admissible class as **the matrix labels up to O(3,1)**. This is the label symmetry of eq:Smatrix's η-contraction, which appH L154 already uses.
  - Item 1 states that **an identification chosen so that O-unify_vac holds does not meet this item**.
  - Within that class, O-unify_vac is:
    - the null condition Θ̄_{μν}Θ̄^{μν} = 0, Pf Θ̄ ≠ 0;
    - plus the alignment of the vacuum point's time row with ±Uᵀe₀ in a frame where U is a δ-complex structure.
  - Both must be derived. Neither may be chosen.
- **Coupling (N1, new).** Deriving the alignment presupposes a core coupling of ē to Θ̄.
  - eq:Smicro and eq:V do not contain Θ̄.
  - Under R1c, Θ̄ enters eq:Smicro only through g^(0) = G_ρ(Θ̄). The kinetic term vanishes on constant Φ, and √|det g^(0)| = 1 because |det G_ρ| = 1. So the vacuum manifold stays degenerate with respect to Θ̄ at tree level.
  - No coupling exists at present. (Φ), the Presentation-A carrier of Φ^I_A and of its left action, is the candidate, because it would let Φ see the matrices and hence Θ̄ directly.
  - The R1c steps are reordered accordingly: see "Remaining open step".
- **O-unify_vac (restated covariantly, N2).** The vacuum composite metric ḡ = η_AB ē^A ē^B of eq:g-from-e must be derived to agree with G_ρ(Θ̄), including its time cone. ē is the derived locked vacuum, and the identification lies in the admissible class.
  - Θ̄-side: Θ̄_{μν}Θ̄^{μν} = 0, i.e. η_{μν}K^{μν} = 0, with Pf Θ̄ ≠ 0.
  - ē-side: the alignment.
  - This is state-side content coupling A to D1 (ch17 item 4: locked frame "derived, not assumed").
- **Proof of Result 7** (fixed frame). Unchanged from r2 and re-derived by review-r2.
  - ρK = UᵀηU with det U = 1.
  - ḡ = 1 − 2mmᵀ, so c = 1.
  - UᵀU = 1 + 2uuᵀ − 2mmᵀ. Eigenvalue 1 has multiplicity ≥ 2, and spec(−U²) = {a², a², b², b²} with ab = 1, so UᵀU = 1 and m = ±u.
  - u is a unit vector with u ⊥ e₀.
  - U² = −1 makes U ± a unit δ-SD or ASD bivector.
  - Check C0 confirms ēᵀηē = 1 − 2mmᵀ for every δ-orthogonal ē. So existence in the fixed frame is equivalent to spec G_ρ = (−c, c, c, c). This is the predicate `fixed_frame_exists`, which has positive controls.
- **Proof of Result 7c.**
  - **Covariance.** For Λ ∈ O(3,1), ΛᵀηΛ = η gives:
    - K(ΛΘ̄Λᵀ) = ΛK(Θ̄)Λᵀ;
    - |Pf(ΛΘ̄Λᵀ)| = |det Λ||Pf Θ̄| = |Pf Θ̄|;
    - G_ρ(ΛΘ̄Λᵀ) = Λ^{-T}G_ρ(Θ̄)Λ^{-1}.

    Relabelling coordinates by Λ maps a vacuum frame e (coordinate components) to eΛ^{-1}. So "O-unify_vac in the frame reached by Λ" is Result 7 applied to Θ̄′ = ΛΘ̄Λᵀ. Θ̄_{μν}Θ̄^{μν} and |Pf| are O(3,1)-invariant (C0, T3).
  - **(a) ⇒.** If Θ̄′/√|Pf| is a δ-orthogonal complex structure, then by Result 7 it is a unit δ-(A)SD bivector, so E′ = ±B′. Hence Θ̄′_{μν}Θ̄′^{μν} = 2(|B′|² − |E′|²) = 0, and by invariance Θ̄_{μν}Θ̄^{μν} = 0.
  - **(a) ⇐.** Pf Θ̄ = E·B ≠ 0, so Θ̄ is a non-null bivector: its two invariants are not both zero.
    - By the canonical form of a non-null real bivector in Minkowski space, there is Λ ∈ SO(3,1) with ΛΘ̄Λᵀ = α e₀∧e₁ + β e₂∧e₃, α, β ≠ 0. This is the standard eigenplane decomposition of the mixed tensor Θ̄η, which has a timelike and a spacelike η-orthogonal invariant 2-plane.
    - In that frame E′ = (α,0,0) and B′ = (β,0,0) are parallel.
    - The invariant gives 2(β² − α²) = Θ̄_{μν}Θ̄^{μν} = 0, so β = ±α and E′ = ±B′.
    - A real bivector with E′ = ±B′ is δ-self-dual or anti-self-dual. It equals |α| times a unit one, and |Pf| = α². So Θ̄′/√|Pf| is a δ-orthogonal complex structure.
    - The residual SO(3) rotations remain available for the alignment.
    - Equivalently, for E × B ≠ 0 a boost along E × B makes E′ ∥ B′. T4 constructs that boost explicitly, by bisection on the rapidity, for 100 generic fields with |B| = |E| and E·B ≠ 0.
  - **(b)** is Result 7 in the frame of (a).
  - **(c)** G_ρ(Θ̄) is symmetric of signature (1,3), so Sylvester's law gives M ∈ GL(4) with MᵀηM = G_ρ. Identify through M and take the vacuum point ē₀ = 1. Then e = M and ḡ = MᵀηM = G_ρ, for every nondegenerate Θ̄, including B² ≠ E² (T6).
  - **Control.** B² ≠ E² is O(3,1)-invariant, so such Θ̄ never reaches the class. T5 checks this: the invariant is preserved under random Λ, and a bounded BFGS minimization over SO(3,1) of ‖UᵀU − 1‖² never falls below 0.5.
- **Engagement with appH L10216 (N3; review snippet, verbatim):** "Under R1c, eq:g-from-e is kept as a definition. The recorded D/F consumption at ⟨e⟩ = 𝕀 carries over after the representative vacuum eq:VEV is restated in labels adapted to G_ρ(Θ̄); in matrix labels that vacuum fails O-unify_vac for every Θ̄."

  *Clarifying sentence (added; not an error in the snippet):*
  - "Labels adapted to G_ρ(Θ̄)" are coordinates y = Mx in which G_ρ(Θ̄) = η.
  - For a complex-structure Θ̄, M can be taken in SO(4) with Mᵀe₀ = u. M is not in O(3,1) (T7).
  - The restatement is therefore a change of coordinates applied to every tensor, including the matrix-index contraction. It is made after O-unify_vac holds for a derived vacuum point, which in those coordinates is 𝕀 ⊕ R₃.
  - It is not a re-identification of Φ's tangent index. A re-identification of that kind would be exactly what the N1 guard excludes.
  - The covariance of constant-scaffold Presentation-B computations, recorded by review-r2, is what carries the D/F consumption over. I have not re-derived each D/F computation. That is for the scan or a later payload round.
- **Engagement with appH L8820 and L8818.** Unchanged from r2. L8820's ω̂² = −1 class has the same fixed-frame scope as Result 7.
- **Classification.** Emergence-preserving. It is not a renaming of the map, **provided** the admissible class and the anti-renaming sentence are part of the item-1 text. Without them R1c is closure by scope (rule 3).

### 4. 209-215 foothold; Literature
Unchanged from r2. The literature remains **not independently verified** beyond abstracts.

## Claim classification (established / conditional / input / conjecture / unresolved)

- **Established:**
  - Results 3-6 (as rescoped);
  - Result 7 in a fixed identification frame;
  - Result 7c (a)-(c);
  - Result 8;
  - the N1 negative: no tree-level coupling of ē to Θ̄ in the current core, nor under R1c.
- **Conditional:**
  - Under R1c, (K) holds at tree level by construction, up to s. Its physical content is conditional on O-unify_vac in the admissible class.
  - Under R2, (K) holds conditional on E.
  - Under R1c, the D/F consumption carries over after restatement in adapted labels, by covariance. This is the gatekeeper's verified statement, not re-derived per computation here.
- **Input:** the choice among R0, R1c and R2; under R1c, the admissible identification class (an author-level core datum).
- **Conjecture:** that (Φ) supplies a coupling of ē to Θ̄; loop transfers inheriting the K-cone.
- **Unresolved:**
  - s;
  - a core coupling of ē to Θ̄;
  - selection of the null class and of the alignment;
  - (Φ), (M) general, (C);
  - E;
  - D > 4 and mixed-sign transfers.

## Structural impact and compatibility ledger (commitments preserved by derivation / conditionally / at risk; downstream stale passages)

| commitment (source) | R1c (with N1 guard) | R1′ | R2 |
|---|---|---|---|
| metric is emergent (ch03 L75-77, L194; eq:g-from-e) | **preserved by derivation**: g^(0) matrix-built and non-physical; g stays eq:g-from-e | preserved, but g := G_ρ conflicts with ch03 L76 | **preserved by derivation** |
| ass:aux-metric (ch03 L87-94) | **content preserved**; "g^(0) = η" restated as G_ρ(Θ̄), = η in adapted labels | broken | preserved |
| ch17 item 1 (L721-723) | **conditional**: gains O-unify_vac, the admissible class (O(3,1)), and the anti-renaming sentence; also s, (Φ), (M), (C) | conditional, blocked in 4 coordinates | conditional: sign clause moves to E |
| item 4, D1 (L731-736) | **new coupling**: O-unify_vac constrains the derived locked vacuum point; alignment needs a ē-Θ̄ coupling absent from the core | at risk | unchanged |
| representative vacuum eq:VEV (ch03 L251-262), appH L6712 | **changed**: fails O-unify_vac in matrix labels for every Θ̄; must be restated in adapted labels (a coordinate change, not a re-identification) | overturned | unchanged |
| low-energy Lorentzian GR (ch04 L333-340; ch17 E) | conditional on O-unify_vac and E | at risk (L8818) | at risk (L7673; ch17 L414-416) |
| ass:emergent-op (ch08 L286-314) | unchanged (L8820 not discharged) | changed | unchanged |
| D/F consumption of eq:g-from-e (appH L6700-8820) | **carries over after restatement** of eq:VEV in adapted labels (covariance); not "untouched" | overturned (L10216) | at risk (L154, L1360, L8979-9000) |
| N kinetic-sign input (L10213, L10216) | sign s plus O-unify_vac | G_ρ-time statement | Euclidean positivity plus E |

**New obligations:**
- R1c:
  - s (decisive);
  - a core coupling of ē to Θ̄;
  - O-unify_vac (null class plus alignment) within the admissible class;
  - restatement of eq:VEV and L6712.
- R1′ and R2: unchanged from r2.

**Passages that would go stale if R1c were adopted:**
- ch03 L358-361 (matching sentence);
- ch03 L362 (no-go restated for g^(0) = η in matrix labels);
- ch03 L87-94 (scaffold sentence);
- ch03 L233-237 (sign sentence);
- **ch03 L251-262 (eq:VEV and its basis-choice sentence; restated in adapted labels, with the chosen basis not usable to meet O-unify_vac)** (N3);
- **appH L6712 ("coincidence exactly η at ⟨e⟩ = 𝕀"; holds in adapted labels, not in matrix labels)** (N3);
- appH L10216 (engagement per the snippet above);
- ch17 L721-723 (gains O-unify_vac, the admissible class and the anti-renaming sentence).

**Closed (m3), per review-r2's reading; not re-read by me:**
- appH L154, L1360 and L8979-9000 use the matrix-index η that R1c retains. They are unaffected under R1c and are R2-downstream only.
- appH L10213 ("fixed flat background g^(0) = η") is unaffected in content; it reads correctly in labels adapted to G_ρ(Θ̄).

**Under R2:** unchanged from r2. No `\ref` breaks until text changes. Ledger entries affected: 207, 208, and the kinetic-sign no-go item.

## Proposed changes (exact anchors, fenced latex blocks; what is kept; retirement/redaction list)

**None.** This round is text-only. Everything is kept and nothing is redacted. After an author decision, a later payload round would draft:
- the appH conditional paragraph (Results 4-8, no label change);
- for R1c, the exact core sentences of A-302-1, including the admissible class and the anti-renaming sentence of item 1.

Each would carry payload_kit guards and a certificate against the then-current pin.

## Verification scripts (paths and what each checked)

- `proposals/302-a-route-a-dictionary-scoping/verify_302.py`: unchanged; ALL PASS (re-run this round).
- `proposals/302-a-route-a-dictionary-scoping/verify_302_r2.py`: unchanged; ALL PASS (re-run this round).
- `s6_detail.py` and `s7_kcone_curvature.py`: unchanged.
- **New: `proposals/302-a-route-a-dictionary-scoping/verify_302_r3.py`.**
  - numpy/scipy; seed from argv, default 303; SHA-1 `90035cd58d2533c2aafc20e6682c299a6dc994c5`.
  - Each run takes under 2 min. All three seeds were also run with `-W error::RuntimeWarning`.
  - **ALL PASS for seeds 303, 9119 and 41.**

  Checks (results for seed 303):
  - **C0.** Pf = E·B; Θ_{μν}Θ^{μν} = η_{μν}K^{μν} = 2(|B|² − |E|²); ēᵀηē = 1 − 2mmᵀ for every orthogonal ē.
  - **C1 (positive control).** Complex structure with time row ±u: ḡ = G_ρ, c = 1 (200 cases, scales 10^-2 to 10^2).
  - **T1 (misaligned time row).** Rotating the time row 0.1 off u gives min-over-c residual ≥ 0.022 (200/200 fail).
  - **T2 (ē = 1).** ḡ = η is not cG_ρ for 200 complex structures and 200 generic Θ (min residual 0.717).
  - **T3 (boosted complex structure).** ΛUΛᵀ for random Λ ∈ SO(3,1), 200/200:
    - same invariants (Θ·Θ = 0, |Pf| = 1);
    - G_ρ covariant;
    - not δ-orthogonal;
    - fixed-frame test fails;
    - the inverse label change restores the class;
    - the covariant frame ēΛ^{-1} is not δ-orthogonal.
  - **T4 (generic |B| = |E|, E·B ≠ 0).** An explicit boost along E × B gives E′ ∥ B′, E′ = ±B′, the complex-structure class, and an aligned vacuum with ḡ = G_ρ (100/100). The same Θ fail the fixed-frame test in their original frame (100/100).
  - **T5 (control, B² ≠ E²; 20 fields × 30 random Λ).** The invariant is preserved, and the fixed-frame and complex-structure predicates never fire. Bounded BFGS over SO(3,1) has min ‖UᵀU − 1‖² = 0.512.
  - **T6 (GL(4) vacuity).** A Sylvester M gives ḡ = G_ρ for 200/200 generic Θ.
  - **T7 (adapted labels).** The aligned vacuum becomes 𝕀 ⊕ SO(3) block. The adapted map M ∈ SO(4) satisfies MᵀηM = G_ρ and M ∉ O(3,1).
  - **GUARD.** Each predicate (`fixed_frame_exists`, `is_cs`, `best_c_resid`) is shown to return both outcomes.

## Decisions Taken (routine choices only; core decisions are never taken by you)

- No payload. Both corrected snippets are used verbatim. One clarifying sentence follows the L10216 snippet, and its reason is stated.
- Result 7c is proved by the canonical form of a non-null bivector rather than by an explicit boost-velocity formula. This avoids sign-convention dependence; T4 supplies the explicit construction numerically.
- The ē-Θ̄ coupling observation is recorded as an N1 negative, with its proof (degeneracy of the vacuum manifold with respect to Θ̄ at tree level).

## Milestone assessment (which MILESTONE.md trigger, especially M5, you believe applies and why)

- **M5** is operative: A-302-1/2/3 are structural core decisions for the author.
- M2 applies weakly at most.
- M3 does not apply.
- Not a breakthrough.

## Status-label recommendation (expected: none; report only)

None.
- A stays "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- E and D1 stay OPEN / CRITICAL PATH.
- Nothing is DERIVED.

## Author decision needed (ALWAYS non-empty for F/N: the structural decision, options, and your reasoned recommendation)

The decisions are A-302-1/2/3 in the final section, stated as review-r2 frames them. The default until the author rules is R0.

**Recommendation.** R1c with the N1 guard, conditional on T1(0) returning the correct sign s. The ranking R1c > R0 > R2 > R1′ is defensible only under that condition: R1c ranks above R0 only if T1(0) gives the correct s and the guard is adopted.

**Reasons:**
- R1c touches the one provably obstructed clause.
- It keeps the content of ass:aux-metric and eq:g-from-e as a definition.
- It turns the free sign datum of L10216 into a stated, invariant, state-side target: the null class Θ̄_{μν}Θ̄^{μν} = 0 plus the alignment.

**Honest caveats:**
- **(m6)** s is decisive. An overall sign opposite to eq:Smicro cannot be absorbed while keeping (−,+,+,+), so a wrong s excludes R1c at tree level.
- **(N1)** Without the admissible class (matrix labels up to O(3,1)) and the sentence "an identification chosen so that O-unify_vac holds does not meet this item", R1c is a renaming (Result 7c(c)).
- **(N1)** The alignment cannot be derived until a core coupling of ē to Θ̄ exists. None exists now, so under R1c route (a) also depends on (Φ) or another such coupling.
- **(N3)** R1c changes the book's representative vacuum: eq:VEV and appH L6712 must be restated in adapted labels.
- If the author regards the relocation of the sign question as too close to a renaming even with the guard, R0 is correct and A proceeds by route (b).

**RESEARCHER-DECISION (recorded, not executed).** Dispatch T1(0) now, so that its result accompanies A-302-1. T1(0) computes the sign s of the tree-level transfer on constant Θ̄ for the plain contraction of eq:Smatrix (L146-148, fixed coefficient −1/(4g²_YM)), relative to eq:Smicro. Options:
- (i) T1(0) now, then T1 (recommended by review-r2 and by me);
- (ii) T1(0) only;
- (iii) wait for A-302-1.

T1 is as rescoped in r2: operator metric off the constant block, energy sign, and the noncentral Euclidean analogue. It does not discharge (K).

**Dependency notes:** N-302-a and N-302-b, and the D-302-1 narrowing, are unchanged from r2.

## Remaining open step (what the original target still requires, under old or new core)

- **R0.** (K) is unattainable in the stated class, and A proceeds by route (b). Route (a) is open only via D > 4, loop or non-quadratic transfers, or mixed-sign realizations.
- **R1c (reordered, N1):**
  1. **The sign s (T1(0)).** This step is decisive: a wrong s excludes R1c.
  2. **A core coupling of ē to Θ̄.** None exists; (Φ), the Presentation-A carrier of Φ^I_A, is the candidate. It faces L7700's shift symmetry.
  3. **O-unify_vac in the admissible class:**
     - (3a) select the null class Θ̄_{μν}Θ̄^{μν} = 0, Pf ≠ 0. Stationarity does not select it. It could in principle be attacked before step 2, but no core mechanism is known.
     - (3b) derive the alignment of the locked vacuum point, which presupposes step 2.

     The identification may not be chosen to satisfy either.
  4. Restate eq:VEV and L6712 in adapted labels. This is a coordinate restatement that is valid only after step 3.
  5. (M) on general backgrounds in the ω(J) calculus.
  6. (C).
- **R2.** Euclidean (K) holds in class, and E must derive the signature and the sign.

## Special instructions for the gatekeeper (3(c) full scan required; what must not be asserted)

- **Rule 3(c) is triggered.** A full scan of every current `chapters/**/*.tex` file is mandatory. The pins are unchanged (30/30 in `scratch/gk302/manifest-sha1.txt`), so hash carry-forward plus a delta check is available.
- **Re-derive:**
  - Result 7c (a)-(c), especially the canonical-form step and the covariance G_ρ(ΛΘ̄Λᵀ) = Λ^{-T}G_ρΛ^{-1};
  - the N1 negative (|det G_ρ| = 1, so √|g^(0)| = 1; the kinetic term vanishes on constant Φ);
  - Result 8;
  - the T7 claim that adapted labels are reached by an SO(4) map not in O(3,1).
- **Re-run** `verify_302_r3.py` with a different seed. Check that each tooth fails for the stated reason.
- **Check** that the clarifying sentence after the L10216 snippet does not alter the snippet's content.
- **Do not assert:**
  - that R1c, R1′ or R2 closes A's item;
  - that (K) under R1c is a derivation;
  - that anything selects the null class or the alignment;
  - that (Φ) supplies the ē-Θ̄ coupling;
  - the value of s;
  - that T1 discharges (K);
  - that each D/F computation was re-derived in adapted labels;
  - that the mixture lemma covers D > 4, mixed signs or plain/dagger mixtures;
  - that the literature verifies the effective-metric formula.
- **Test that no emergence commitment is dropped.** In particular, test that the N1 guard makes O-unify_vac non-vacuous: it must not be satisfiable by an identification choice.
- **No files outside the assigned proposals folder were changed.** Round 3 added `proposal-r3.md` and `verify_302_r3.py` only.

## Author decisions

These are stated as review-r2 frames them for after round 3.

**A-302-1.** Choose the matching clause of ass:dictionary (ch03 L358–361):

**R1c.** g^(0) := G_ρ(Θ̄) = (ρK(Θ̄))⁻¹ on a constant condensate.
- It is fixed, flat and not varied, and equals η in labels adapted to it.
- (K) then holds at tree level by construction, up to the fixed sign s of eq:Smatrix (T1(0), pending; a wrong s excludes R1c).
- Item 1 gains O-unify_vac: the derived vacuum composite metric of eq:g-from-e agrees with G_ρ(Θ̄), including its time cone. The tangent index of Φ is identified with the matrix labels up to O(3,1). Equivalently:
  - Θ̄_{μν}Θ̄^{μν} = 0;
  - the locked vacuum's time row is aligned, in a derived and not chosen manner;
  - an identification chosen so that this holds does not meet item 1.
- Exact core changes:
  - the ass:dictionary matching sentence;
  - the ass:aux-metric scaffold sentence;
  - ch17 item 1;
  - ch03 L362 and appH L10216 rescoped to g^(0) = η in matrix labels;
  - the representative vacuum eq:VEV and appH L6712 restated in adapted labels.
- Couples A to D1.

**R2.** δ_IJ contraction in def:matrix-coords-ext and eq:Smatrix. Delete the ch03 L195–196 retention clause; ass:lorentzian is unchanged. The sign content moves to E.

**R0.** Keep the core, and record clause (K) as negated in the stated class.

R1c and R2 change what item 1 requires, or move content between A, E and D1. That is author-level.

**A-302-2.** Whether to add (Φ) to route (a) in the appH Missing step (L3062–3065). Under R1c, (Φ) also gates the O-unify_vac alignment.

**A-302-3.** Whether to add an A–E dependency note at ch17 L688–691. Recommendation: no text change (N-302-a).
