# Proposal 302-a-route-a-dictionary-scoping, round 1  [STRUCTURAL - author only]

**First-line claim.** In route (a), Assumption `ass:dictionary` is two clauses.
- **The map clause** (eq. `eq:dictionary`) already has a matrix-intrinsic, chart-free form on the Hilbert-Schmidt fluctuation space. It is the Jordan/adjoint pair of appH L3810-3822, and the Weyl functional calculus of item 207 extends it off the constant block.
- **The kinetic-matching clause** (ch03 L358-362) is decided by the signature of the matrix-index contraction, not by the transfer:
  - With a Lorentzian contraction, real data and four coordinates, it is negated for every positive mixture of quadratic transfers. This extends the recorded single-transfer no-go.
  - With a Euclidean contraction, it holds exactly, including the density weight, on real self-dual constant Θ and on the noncentral rank-4 stationary point already in the book. On that stationary point the adjoint-scalar transfer is exactly `(2π)^-2 ∫ |∇f|^2 d^4x`, with zero error at every order in ℓ.

Route (a) therefore cannot be completed under the current core: matching to the scaffold g^(0), with a Lorentzian contraction. Every exit that keeps spacetime emergent and is not a renaming is a core decision that couples A to E or to F. No payload is proposed.

## Result / negative result (what is established; no overclaiming)

**Established.** These are exact identities, each checked by a script in this folder. Proofs are in "Research and reasoning".

1. **(R-a decomposition.)** Read from ch03 L345-364, ch17 L393-402 and appH L3061-3067, route (a) has these obligations:
   - map clause (M);
   - kinetic-matching clause (K), including the sign in signature (-,+,+,+);
   - Hilbert space (H), Weyl map (W), continuum limit (C), and error at each order in Θ (Err);
   - the Presentation-A carrier of the field Φ^I_A and of its left action (Φ). Obligation (Φ) is not listed in the audits. It follows from the clause "there exists a slowly varying field Φ^I_A(x)" (ch03 L349-350) together with ch03 L285-289 (eq:Phi-transform "is not derived from Presentation A alone") and appH L642-646 (the printed left action is incompatible with derivations on the rank-4 point).
2. **(Integrated footholds the gatekeeper audit Q6 omits.)** appH L94-140 and L150-222 already supply, in two classes, the following. Neither class meets the dictionary's commutative-condensate premise, and neither treats (K) or (Φ).
   - (H) and (W): an explicit Hilbert space and Weyl map; on the rank-4 point the Weyl pairs are classified up to (α, n).
   - (Err): an explicit per-order error. In the flat Abelian class the first correction is the Θ³ term with coefficient -i/24. On the rank-4 Weyl algebra it is exactly zero at every order.
   - (C): a continuum limit, but only in the flat class, via 't Hooft pairs. appH L166 records that a finite-dimensional Hermitian realization of A_{4,12} has X_2 = X_3 = 0, so the rank-4 class has no finite-N approximant of the same algebra.

   This is discrepancy D-302-1 below.
3. **(207 versus the ch17 Weyl map.)** These are recorded identities, re-checked in S1 and S2. On HS(H), J_μ = ½(L+R)_{X^μ} and ad_μ = (L−R)_{X^μ} satisfy:
   - `[J_μ, J_ν] = ¼ ad_{C^{μν}}`;
   - `[J_μ, ad_ν] = ½(L+R)_{C^{μν}}`.

   At the constant block, the Weyl map W_Θ of rem:ch3-trace-quadratic intertwines J_μ with x^μ and ad_μ with iΘ^{μν}∂_ν (appH L3819-3822). It follows exactly that 207's ω(J) = W_Θ M_ω W_Θ^{-1}, because σ(W_k φ W_k) = e^{ik·x} σ(φ), with phase 0 (S2).

   So at the constant block, 207's calculus is the ch17 Weyl map conjugating multiplication operators. Away from it, the two differ by the Moyal residual (J−M) of appH L2641 (cos(z/2) − 1 = O(Θ²)). Reading this pair as the map clause gives eq:dictionary at A = 0, with no chart and no tuple. It is the matrix-side meaning of "commutative coordinates to leading order": the J_μ commute up to ¼ ad_C.
4. **(Positive-mixture no-go; new.)** Hypotheses:
   - four matrix coordinates;
   - real antisymmetric 4×4 bivectors Θ_i;
   - η = diag(−1,1,1,1) on the same four indices;
   - K_i^{μν} = Θ_i^{αμ} η_{αβ} Θ_i^{βν};
   - weights w_i > 0.

   Then Σ_i w_i K_i = c η^{μν} with c real forces every Θ_i = 0. Also K_i(u,u) ≥ 0 for every η-timelike covector u.

   The hypothesis w_i > 0 is necessary: with mixed signs, solutions exist (S4c control). The lemma covers fibre or ensemble averages of four-coordinate transfers. It does not cover D > 4 coordinates. For D = 5, appH L7977 records a fibre-averaged tensor diag(m², ⅓(2ℓ²−m²), …), which is also never proportional to η there.
5. **(Euclidean solvability.)** With a Euclidean contraction δ:
   - every real self-dual or anti-self-dual Θ gives K = |a|² δ exactly (S5);
   - on the rank-4 A_{4,12} stationary point (all w_k = +1, a stationary point by appH L154), ρK = 1 exactly, with ρ = 1/Pf Θ = ℓ^{-2} r^{-2} (S6, S7a).

   Combining the recorded exact identities appH L182-186 (Hilbert-Schmidt pairing), L200 (Θᵀ Θ = ℓ² r² 1) and L216 (commutator identity), for f smooth with compact support in Ω:
   ```
   Σ_k Tr([X_k, Q(f)]† [X_k, Q(f)]) = (2π)^-2 ∫_Ω |∇f|^2 d^4x
   ```
   This holds exactly, at every order in ℓ, and for every Weyl pair Q_{α,n}. The quadratic adjoint-scalar transfer is the flat Euclidean kinetic term in the one-point chart.
6. **(Lorentzian contraction on the same point.)** Put the time label on E_2, the case that makes the point stationary for η (appH L154, L7673(iv)).
   - G := (ρK)^{-1} has |det G| = 1, so the adjoint-scalar transfer is exactly (2π)^{-2} ∫ √|G| G^{μν} ∂f̄ ∂f.
   - G is Lorentzian on all of Ω: G = R(φ) ⊕ 1₂, with R(φ) = [[−cos 2φ, −sin 2φ], [−sin 2φ, cos 2φ]] and φ the polar angle of (x_2, x_3).
   - Its time direction lies in the (x_0, x_1) plane, and the η-time label x_2 is G-spacelike.
   - G is curved: scalar curvature 2/r², with Ricci tensor supported on the (x_2, x_3) block (S7b; Riemann convention as in the script).

**Negative results.**
- Under the current core, route (a)'s clause (K) is not derivable in the four-coordinate quadratic class or in its positive mixtures on real Lorentzian data. Clause (K) is matching to the scaffold g^(0) with η-time, under ass:aux-metric and ass:lorentzian.
- Within the classes read, no integrated or newly derived statement supplies (Φ).

**Not established.**
- That any exit closes the original target.
- The map clause on nonconstant backgrounds beyond the rank-4 Weyl algebra.
- A continuum limit for noncentral classes.
- Any statement about loops.

## Target and status (problem(s), current problem-ledger appendix status/priority, original target, dependencies)

- **Problem A.** appH L15-24 reads: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." Original target: ch17 L721-723, "Assumption dictionary is derived, or the chains of the other items are re-derived without invoking it. Renaming the same map does not meet this item." Route (a) per ch17 L400-402 and appH L3062-3065: "a derivation of Assumption dictionary from the matrix model that specifies the Hilbert space, the Weyl map, the continuum limit and the error at each order in Θ".
- **Dependencies touched.**
  - E (ass:lorentzian; ch17 L411-416; appH L7790 "OPEN, CRITICAL PATH").
  - F (ass:emergent-op; ch08 L286-314; appH L8812-8822).
  - D1 (eq:Phi-transform, ch03 L285-289).
  - N: the kinetic-sign input to the spectral-positivity sublemma (appH L10213 end, L10216).
- **Rule-1 check.** No discrepancy between ch17 L721-723 and appH L17-24 on A's target. ch17 L688-693 says "Problems A and E are not placed in this sequence ... either may be attacked at any point". Result 5/6 shows that A's clause (K) is decided by the signature of the contraction, which is E's premise. This is discrepancy D-302-2.

## Source reading (what was read in full vs skimmed; digest status)

**Digest.** `make_digest --check` printed DIGEST CURRENT, which is vacuous on this dirty tree. The appH pin was re-hashed: SHA-1 `e23308cfbee821b4166329eeada55eaffda6d512`, 1723546 bytes. This matches the pin given in the task.

**Read in full:**
- `reports/graph/a-closure-audit-gk-20261227.md` and `reports/graph/a-closure-audit-20261227.md`.
- ch17 L370-419 and L680-739.
- ch03 L70-118 and L120-479 (Presentation B, ass:aux-metric, def:matrix-coords, eq:Smatrix, def:matrix-coords-ext, eq:Smicro, ass:frame-lock, eq:Phi-transform, sec:ch3-relate, ass:dictionary, rem:ch3-moyal-check, rem:ch3-trace-quadratic opening).
- ch04 L130-200 (def:composite-metric, eq:g-from-e, ass:nondeg) and L315-345 (ass:lorentzian).
- ch08 L270-320 (ass:emergent-op, rem:ch8-scaffold-vs-emergent).
- ch06 L160-200 (207 echo, def:rhoD).
- appH:
  - L12-146 (A ledger label, free/Poisson, general sector, explicit Weyl data, Θ² dichotomy, pullback selection, chart-blindness);
  - L148-222 (scalarity, rank-4 point, Weyl pairs, trace, local form, per-order vanishing);
  - L2599-2654 (item 207);
  - L3061-3089 (Missing step);
  - L3805-3822 (Jordan/adjoint identities);
  - L8812-8822 (F: four coordinates; metric seen by the operators);
  - L10213 and L10215-10216 (N realization; kinetic-sign no-go);
  - L1327-1336 (rank-4 quadratic fluctuation operator).

**Read partially:**
- appH L642-646: L642 in full; L646 from the defect formula to its end.
- appH L7278-7300 (Steinacker-related paragraph, to L7300).
- appH L7962-7966 (opening of the semi-classical criterion paragraph).
- appH L7673 (E relaxations, one line in full).
- appH L7700-7701 (bifundamental lift and shift symmetry).
- appH L7975-7980 (fibre-averaged kinetic tensor).
- `reports/ledger.md` L9190-9200 (item 258 claim) and a grep for "Weyl map".

**Skimmed or not read:**
- appH 209-215 (L2655-3059). Only the audits' summaries were used; no claim here rests on their content.
- appH L224-2595 beyond the lines above.
- appH L560-640 (header only).
- The ledger 207 entry itself. Its statement that P_ω's calculus "is not the ch17 Weyl map" is quoted from the gatekeeper audit, not verified here.

**This is not a full scan.**

## Core-aspect register delta (aspects examined/changed; file:line; dependents)

Each entry gives what it states, its dependents, and its emergence classification.

- **ass:dictionary, ch03 L345-364.** Map clause L351-357. Matching clause L358-361. Sharpened no-go L362. Cutoff L363.
  - Dependents: every Presentation-B chain (ch03 L366-370); F's heat-kernel attribution (appH L3078-3080); B and F DERIVED gate (ch17 L691-693); N sublemma (appH L10213).
  - Classification: the map clause is emergence-preserving. The matching clause is **emergence-critical**: it ties matrix data to the scaffold g^(0) in (−,+,+,+).
- **ass:aux-metric, ch03 L87-94, with Presentation B at ch03 L73-79.** "The physical metric g is not g^(0) ... a scaffold."
  - Dependents: eq:Smicro, eq:Phi-eom, appH L10213.
  - Classification: emergence-preserving only as long as g^(0) carries no physics. The matching clause requires matrix data to reproduce this scaffold, which creates a tension (D-302-3).
- **def:matrix-coords / eq:NC, ch03 L99-112.** Hermitian X, c-number Θ in the leading IR analysis.
  - Dependents: everything in A; exit (i) contradicts it.
  - Classification: emergence-preserving.
- **def:matrix-coords-ext, ch03 L172-205.** η_IJ contracts matrix indices only. Its Lorentzian signature is "retained as Assumption lorentzian". K = θ g θ; "neither g nor K^{-1} is asserted here to be the emergent metric".
  - Dependents: appH L8820, the kinetic-sign no-go.
  - Classification: emergence-preserving. This is the locus of the R1 decision.
- **eq:Smicro, ch03 L220-237.** The sign correction "is part of the unproved dictionary".
  - Dependents: N (appH L10213), all of ch08.
  - Classification: emergence-critical through g^(0).
- **eq:Phi-transform, ch03 L279-289.** "put in by hand."
  - Dependents: D1, C, obligation (Φ).
  - Classification: undocumented as a route-(a) obligation. It is recorded only as a D-side choice.
- **def:composite-metric / eq:g-from-e, ch04 L157-164.**
  - Dependents: D (appH L6700-6712, L7064, L7457, L7544), F (appH L8584, L8694, L8820), ch06 L92, ch04 L219 and L285.
  - Classification: emergence-preserving. It is what R1 must be shown to agree with.
- **ass:lorentzian, ch04 L326-331.** Stated for η_AB. ch03 L196 extends it to η_IJ.
  - Dependents: the hypothesis of the kinetic-sign no-go (appH L10216).
  - Classification: emergence-critical. The completion criterion forbids it (ch17 L716-718).
- **ass:emergent-op, ch08 L286-293.** The heat kernel is built on g, not g^(0); discharging it is part of F (ch08 L313-314).
  - Classification: emergence-preserving. R1 converts part of it into a single identification target.
- **Kinetic-sign no-go, appH L10215-10216, and rem:ch3-moyal-check, ch03 L372-447.**
  - Dependents: ch03 L362, N.
  - Classification: a stale scope risk only. It is correct, but stated under ass:lorentzian. Results 4-6 refine its class.

**Changed by this package:** nothing; no payload is proposed.
**Candidate for redaction:** none.

## Research and reasoning (the derivation or obstruction chain; literature checked vs not verified)

### 1. What route (a) must derive, by obligation

Quotations are from the sources, followed by the integrated status of each obligation.

- **(M)** "[X̂_μ, Φ] ↔ iΘ_{μν} D^ν Φ plus higher-derivative corrections in Θ" (ch03 L353-356).
  - Constant block, A = 0: exact via the J/ad intertwining (appH L3819-3822).
  - Fluctuating X = W(y+θ): the order-Θ symbol with its connection-inducing piece, first correction O(Θ³) (appH L120-124).
  - Rank-4 point: exact, with zero corrections (appH L214-222).
  - The printed left action −iA_μ Φ fails on the rank-4 point (appH L642-646). This belongs to obligation (Φ).
- **(K)** "the quadratic commutator term ... is required to generate the kinetic term in eq:Smicro, including its sign in the signature (−,+,+,+); this is a matching condition" (ch03 L358-361). This is negated in the quadratic class (ch03 L362; appH L10216).
- **(H), (W), (C), (Err)** (ch17 L400-402; appH L3063-3065). Partial coverage is listed in Result 2.
- **(Φ)** Existence of "a slowly varying field Φ^I_A(x)" (ch03 L349-350), with the transformation law put in by hand (ch03 L285-289). The bifundamental lifts carry a shift symmetry that forbids a potential (appH L7700). No integrated text constructs Φ from Presentation A.

Not part of route (a): the R-b2 modular identification (appH L3075-3076: "Neither sub-problem is part of the statement of Assumption dictionary").

### 2. Why (K) is the obstruction, and why it is a signature question

- (i) Every quadratic transfer gives the tensor K (appH L10216(i)).
- (ii) Positive-mixture lemma. With E_i = Θ_i^{0j} and B_i = ½ ε Θ_i^{jk}, one has K_i^{00} = |E_i|² and η_{μν} K_i^{μν} = 2(|B_i|² − |E_i|²) (S3). Matching Σ w_i K_i = c η^{μν} on the 00 component and on the trace gives Σ w|E|² = −c and 2Σ w(|B|² − |E|²) = 4c. Hence Σ w(|E|² + |B|²) = 0, so all Θ_i = 0. An overall sign, from the dagger contraction, is absorbed in c. The bound K(u,u) ≥ 0 on η-timelike u follows because u_a(Θu)^a = 0 identically, so Θu is η-orthogonal to a timelike vector and is therefore spacelike or zero (S3).
- (iii) In Euclidean signature, a real self-dual Θ gives N² = −|a|² 1, hence K ∝ δ (S5). This is the real analogue of the complex (anti-)self-dual escape recorded at appH L10216(ii) for η.
- (iv) On the rank-4 point the Euclidean identity Θᵀ Θ = ℓ² r² 1 is recorded at appH L200. With ρ = 1/Pf Θ (appH L180), ρK = 1 exactly. With the exact Hilbert-Schmidt isometry (L186) and the exact commutator identity (L216), the scalar transfer equals (2π)^{-2} ∫ |∇f|² d⁴x. Matching with g^(0) = δ thus holds exactly on a noncentral stationary point. The weight ρ cancels the conformal factor, so this is not only a statement up to a conformal factor.
- (v) With η and time on E_2, the same computation gives the curved Lorentzian G of Result 6.

**Conclusion.** For four real coordinates, the obstruction to (K) is exactly the Lorentzian signature of the contraction (or of g^(0)) combined with the requirement that the matched cone be the η-cone. It is not the quadratic form of the transfer. That premise (ass:lorentzian) is itself excluded from DERIVED chains (ch17 L716-718).

### 3. The recorded exits, with core changes and downstream passages

Each exit lists its core change, its downstream passages, and its classification. "Exit" here means a core-level choice.

- **(i) Complex (anti-)self-dual Θ.**
  - Core change: def:matrix-coords / eq:NC (Hermitian X) and the hermiticity in def:matrix-coords-ext.
  - Downstream: every spectral and trace statement in appH A, which uses self-adjoint k·X (appH L2601), and the cut constructions of B (L3805ff).
  - Classification: **rejected**. It is internally inconsistent with the core's Hilbert-space reading, but not excluded by the emergence invariant. Its real Euclidean shadow is exit R2 below.
- **(ii) The cone of K as the kinetic structure of eq:Smicro ("R1").**
  - Core change: the matching clause of ass:dictionary (ch03 L358-361) and ass:aux-metric's g^(0) (ch03 L87-94). The scaffold becomes the matrix-derived G := (ρK)^{-1}. At constant Θ this is constant and Lorentzian by congruence, so "fixed scaffold, flat" still holds in linear labels.
  - Downstream:
    - D and F consume eq:g-from-e for the Repair II frame (appH L6700-6712, L7064, L7457, L7544, L8584, L8694).
    - ass:emergent-op (ch08 L286-314).
    - The recorded F statements that G is never the embedding g (appH L8820) and that G has the form eq:g-from-e only for the Θ-built coframe e = η^{-1}ω̂, with e = ⟨Φ⟩/v forcing ω̂² = −1 and G = 1 − 2nnᵀ (appH L8820).
    - The four-coordinate count of 3 against 7 gauge-invariant functions (appH L8818), which needs D > 4 (def:matrix-coords-ext).
    - The N sublemma's kinetic-sign input (appH L10213), which becomes a K-time statement.
  - Classification: **emergence-preserving, and not a renaming of the map**. The map clause is untouched. What changes is the metric against which the matching is stated. The original g^(0) target stays negated in class (Result 4 and the recorded no-go). The new obligation (O-unify) carries the content: the composite metric eq:g-from-e agrees with G (with the stated conformal weight) on the claimed domain.
- **(ii′) Euclidean contraction, signature derived ("R2").** This is not in the recorded list. It is the real form of exit (i).
  - Core change: η_IJ → δ_IJ in def:matrix-coords-ext and eq:Smatrix, with ass:lorentzian removed from the contraction. The matching clause's "(−,+,+,+) sign" is then not derivable inside A. It becomes E's target.
  - Downstream:
    - D's Lorentzian selections (time label on E_2/E_3, appH L154, L1360).
    - F's Lorentzian windows (appH L8979-9000).
    - The recorded bound on reconstruction from the Euclidean integral (appH L7673).
    - ch17 L414-416: "Euclidean positivity and a formal Wick rotation do not select it".
  - Classification: emergence-preserving, and (K) holds exactly in class (Result 5). It does not meet the original target, because the (−,+,+,+) sign is part of ass:dictionary. All sign content moves to E, where integrated text records bounded no-gos.
- **(iii) Inserted background tensors.**
  - Core change: a new term with a background tensor T^{μν}. Matching requires T = Θ^{-T} η^{-1} Θ^{-1}: either matrix-built and tuned to cancel Θ (a re-datuming), or external.
  - Downstream: eq:Smatrix.
  - Classification:
    - External T: **excluded** by the emergence invariant, since it is a fundamental metric-type datum.
    - Θ-built T: a stated datum whose sign is free, so it is a renaming of the matching under ch17 L723.
- **(iv) Transfers outside the quadratic class.**
  - Positive mixtures are negated (Result 4).
  - Higher-order terms of eq:Smatrix do not change the tree-level principal symbol of fluctuations, which is ad² and hence the K-Laplacian (rank-4 S_2 at appH L1329-1336). Conjecture, not checked: one-loop induced terms built from that operator inherit the G-cone.
  - Mixed-sign mixtures across blocks are solvable as linear algebra (S4c), but realizing them would require blocks with opposite contraction signs. That is a core datum.
  - Classification: no emergence-preserving, non-renaming realization is known. These options reduce to R1 or to re-datuming.
- **(v) Bare g^(0) insertion.** A re-datuming (appH L10216). If g^(0) is read as physical, it makes the metric fundamental: **excluded**.

### 4. Does the 209-215 P_ω / centre / shift machinery give route (a) a foothold?

- **For (M), (H) and (W): yes, through 207 only.** ω(J) is a chart-free, tuple-free functional calculus on HS(H) that is unitarily and affinely covariant (appH L2613-2617). At the constant block it equals the ch17 Weyl map conjugating multiplications (Result 3). A route-(a) formulation of (M) on nonconstant backgrounds is: "ad_μ = i(Θ^{μν}∂_ν)(J) + R_μ in the ω(J)-calculus, with R_μ expanded in nested ad_C". This is a target, not a result. Per-order error then means the order in ad_C, which is O(Θ∂Θ) by the exact identity [J,J] = ¼ ad_C.
- **For (K), (C) and (Φ): no.** The slice, state, centre and shift (209-215) are R-b1 modular data. The Missing step says these are not part of the statement of ass:dictionary (appH L3075-3077).

### Literature

Records were fetched, with arXiv abstract and journal reference checked:
- H. Steinacker, "Emergent Geometry and Gravity from Matrix Models: an Introduction", CQG 27 (2010) 133001, DOI 10.1088/0264-9381/27/13/133001, arXiv:1003.4134. In bib as `Steinacker2010`. The abstract says fields "couple to an effective metric".
- H. Steinacker, "Emergent Gravity from Noncommutative Gauge Theory", JHEP 0712:049 (2007), DOI 10.1088/1126-6708/2007/12/049, arXiv:0708.2426. The abstract says fields couple to an effective metric "determined by a dynamical Poisson structure". Not in bib.
- S.-W. Kim, J. Nishimura, A. Tsuchiya, PRL 108 (2012) 011601, DOI 10.1103/PhysRevLett.108.011601, arXiv:1108.1540: a Lorentzian matrix model with an expanding 3+1 universe. Not in bib.

**Not independently verified:**
- the explicit effective-metric formula G ~ θθg and the self-dual coincidence G = g in these papers (only the abstracts were read);
- any loop-induced kinetic sign.

The literature is a lead for R1 (effective-metric reading) and R2 (Euclidean model). It is not evidence for any NAMCG step.

## Claim classification (established / conditional / input / conjecture / unresolved)

- **Established identity/derivation.**
  - Results 3 (re-verification of recorded identities, plus ω(J) = W_Θ M_ω W_Θ^{-1}), 4, 5 and 6. These are exact; scripts S1-S7.
  - The rank-4 Euclidean exact scalar transfer, which combines the recorded identities L182-186, L200 and L216.
- **Conditional.** Under R1, (K) holds in the quadratic class as identity (i) of the no-go, conditional on O-unify for every chain that consumes eq:g-from-e. Under R2, (K) holds exactly in the stated classes, conditional on E.
- **Input.** Under each exit, the choice of contraction signature and of the matched metric is an author-level core datum.
- **Conjecture.**
  - Loop-level transfers inherit the G-cone.
  - The ω(J) formulation of (M) on nonconstant backgrounds, with per-order errors given by nested ad_C.
- **Unresolved.** (Φ); (C) for noncentral classes; O-unify; E; D > 4 mixtures; mixed-sign transfers.

## Structural impact and compatibility ledger (commitments preserved by derivation / conditionally / at risk; downstream stale passages)

The commitments below are taken from the manuscript.

| commitment (source) | R1: G-cone matching | R2: Euclidean contraction |
|---|---|---|
| the metric is emergent (ch03 L75-77, L194; ch04 eq:g-from-e) | **preserved by derivation**: G is built from Θ and the matrix-index contraction, which "adds no fundamental metric" (ch03 L194) | **preserved by derivation** |
| ch17 full-GR matrix-derived criterion (L713-739) | **conditional**: item 1 needs (M) on general backgrounds, (Φ), (C), and new **O-unify**; item 5 (E) still needed for η_IJ | **conditional**: item 1's sign clause moves entirely to item 5 (E) |
| low-energy Lorentzian GR (ch04 L333-340; ch17 E) | **conditional** on O-unify and on D > 4 for the metric dof count (appH L8818) | **at risk**: Lorentzian signature has no derived source; appH L7673 bounds Euclidean reconstruction; ch17 L414-416 |
| ass:emergent-op (ch08 L286-314) | **conditionally strengthened**: it becomes "fluctuations see G", derived at tree level for ad² operators; agreement with g is O-unify | unchanged |
| D/F consumption of eq:g-from-e for the Repair II frame (appH L6700-8820) | **at risk**: needs re-derivation, or a proof that the Repair II frame metric equals G. appH L8820 records a constraint (ω̂² = −1 gives G = 1 − 2nnᵀ) that must be faced | **at risk**: Lorentzian windows and selections (appH L154, L1360, L8979-9000) are re-posed |
| N kinetic-sign input (appH L10213) | becomes a G-time statement; the K-cone sign is derived for G-time | becomes Euclidean positivity plus E |

**New obligations.**
- Under R1: O-unify; D > 4 completion of the dof count; a re-derivation of D/F chains on G.
- Under R2: E must supply both the signature and the kinetic sign.

**Passages that would go stale** (under either exit, if adopted later):
- ch03 L358-362 (matching clause wording);
- ch03 L233-237 (sign sentence);
- ch03 L87-94 (scaffold);
- appH L10216 (consequence and exit sentence);
- ch17 L688-693 (independence of A and E; D-302-2);
- ch03 L194-204 (R1: "neither g nor K^{-1} is asserted to be the emergent metric");
- under R2: def:matrix-coords-ext's η_IJ and every Lorentzian-label passage.

No `\ref` breaks until text is changed. The ledger entries affected are 207, 208 and the kinetic-sign no-go item.

## Proposed changes (exact anchors, fenced latex blocks; what is kept; retirement/redaction list)

**None.** This is a scoping package. Everything in the manuscript is kept. No redaction is proposed.

If the author approves one decision, the minimal later text would be a single conditional paragraph in appH next to the A Missing step, recording Results 4-6 with no label change. It would be drafted in a separate round with payload_kit guards and a certificate against the then-current pin.

## Verification scripts (paths and what each checked)

- `proposals/302-a-route-a-dictionary-scoping/verify_302.py` checks S1-S6. Output: ALL PASS, under 1 min, using sympy, numpy and scipy.
  - S1: J/ad identities on random Hermitian 5×5 matrices, with a wrong-factor control.
  - S2: the constant-Θ two-sided plane-wave phase is 0, with a one-sided control.
  - S3: K^{00}, the η-trace, and K(u,u) ≥ 0 on 2000 timelike samples.
  - S4: the mixture lemma, symbolically and by an infeasible LP over 200 random transfers. S4c control: mixed signs are feasible.
  - S5: Euclidean self-dual and anti-self-dual K ∝ 1, with a Lorentzian control.
  - S6: rank-4 Euclidean Θᵀ Θ = ℓ² r² 1; the Lorentzian K is not ∝ η.
- `proposals/302-a-route-a-dictionary-scoping/s6_detail.py`: symbolic K for time labels E_2 and E_3, and det K = −ℓ⁸ r⁸.
- `proposals/302-a-route-a-dictionary-scoping/s7_kcone_curvature.py`:
  - (a) ρK = 1 for the Euclidean contraction (PASS);
  - (b) G = (ρK)^{-1} for time on E_2, with its Riemann tensor (36 nonzero components), Ricci tensor and scalar curvature 2/r².

## Decisions Taken (routine choices only; core decisions are never taken by you)

- No payload, as the task allows.
- "Four coordinates" is the hypothesis class of the mixture lemma; D > 4 is left open.
- The convention G = (ρK)^{-1} follows appH L8812 (g_ρ = ρK).

## Milestone assessment (which MILESTONE.md trigger, especially M5, you believe applies and why)

- **M5** applies: the package proposes structural core alternatives that need an author decision.
- **M2** may apply in a weak sense: the positive-mixture extension of the recorded no-go. Under the derivation-first directive this is not the headline.
- The stop condition "a choice among materially different designs where the author's preference matters" also applies.
- **M3** does not apply: no merged claim was found wrong. D-302-1 concerns an audit report, not manuscript text.

## Status-label recommendation (expected: none; report only)

None. A remains OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL.

## Author decision needed (Decisions for the author)

**Core decision A-302-1 (the kinetic-matching clause of ass:dictionary, ch03 L358-361).** Choose one:

- **R1 (recommended): G-cone matching.**
  - Restate the matching clause as: the quadratic commutator term generates the kinetic term of eq:Smicro on the matrix-derived metric G = (ρK)^{-1} of def:matrix-coords-ext, with time inside the cone of G.
  - Record that matching to the η-cone of g^(0) is negated in the four-coordinate quadratic class and its positive mixtures.
  - Add the explicit obligation **O-unify**: the composite metric eq:g-from-e of the condensate frame agrees with G on the claimed domain.
  - Exact core changes:
    - the matching sentence of ass:dictionary;
    - the scaffold sentence of ass:aux-metric (g^(0) := the constant-Θ value of G, not η in matrix labels);
    - ch03 L202-204, where the "neither ... asserted" sentence becomes conditional on O-unify.
  - The map clause is unchanged, so this is not a renaming under ch17 L723. A's item stays unmet until (M) on general backgrounds, (Φ), (C) and O-unify are derived.
- **R2: Euclidean contraction.**
  - Replace η_IJ by δ_IJ in def:matrix-coords-ext and eq:Smatrix.
  - Restrict ass:lorentzian to the composite metric.
  - Transfer the "(−,+,+,+) sign" of the matching clause to E.
  - Exact changes: def:matrix-coords-ext (η_IJ), eq:Smatrix contraction wording (ch03 L139-164), the matching clause, and the Lorentzian-label passages of D and F.
- **R0: keep the core.** Record route (a) as negated for its clause (K) in the four-coordinate quadratic and positive-mixture classes under ass:lorentzian. A is then pursued by route (b) only.

**Recommendation: R1.** The reasons:
- It keeps eq:Smatrix, ass:lorentzian's role and E's framing intact.
- It touches only the clause that is provably obstructed.
- It turns the free sign datum into a derivation target (O-unify) that already has integrated partial content (appH L8820), and it strengthens ass:emergent-op rather than adding a premise.

R2 is cleaner for A in isolation, since (K) holds exactly on an existing stationary point. But it moves the whole sign problem to E, where Euclidean reconstruction is already bounded (appH L7673). R0 is the honest default if the author wants no core change.

**Secondary decisions:**
- **A-302-2.** Whether to add obligation (Φ), the Presentation-A carrier of Φ^I_A, explicitly to route (a)'s statement in the appH Missing step. It is currently implicit in ch03 L349-350.
- **A-302-3.** Whether ch17 L688-693 ("A and E ... either may be attacked at any point") should record that A's clause (K) depends on E's premise (D-302-2).

**Discrepancies for author review:**
- **D-302-1.** The gatekeeper audit Q6 says "Integrated text gives route (a) no positive foothold". appH L94-140 and L150-222 supply (H), (W), (Err) and, in the flat class, (C) partially.
- **D-302-2.** See A-302-3.
- **D-302-3.** The matching clause requires matrix data to reproduce the scaffold g^(0), which ch03 L75-77 declares "not the physical metric".

## Remaining open step (what the original target still requires, under old or new core)

- **Old core (R0).** Clause (K) is unattainable in the stated classes. Route (a) is open only via mixed-sign or D > 4 transfers, neither of which has a known realization. A proceeds by route (b).
- **Under R1.** Two researcher targets, in order:
  - **Smallest follow-up researcher target (T1), decision-neutral and within the current core.** On the rank-4 stationary point, derive the exact Weyl-symbol form of the full Hermitian Hilbert-Schmidt fluctuation operator 𝖣 of appH L1329-1336:
    - principal part equal to the G-Laplacian for both contractions (flat δ for Euclidean; curved G with R = 2/r² for time on E_2);
    - an explicit lower-order flux term from −2[[X_l, X_k], a_l];
    - zero per-order remainder;
    - the sign of the transferred energy for G-time.

    This discharges (K) in R1's and R2's forms on a genuine noncentral stationary point.
  - **T2 (R1).** O-unify on that background: whether G is of eq:g-from-e form for a frame derived from the same matrices (appH L8820 construction).

  After these: (Φ) via a bimodule (off-diagonal block) carrier, facing appH L7700's shift symmetry; (M) on general backgrounds in the ω(J) calculus; (C).
- **Under R2.** T1 (Euclidean half) settles (K) in class. E must then derive the Lorentzian signature and sign.

## Special instructions for the gatekeeper (3(c) full scan required; what must not be asserted)

- **Rule 3(c) is triggered.** A full scan of every current `chapters/**/*.tex` file is mandatory for a verdict on this STRUCTURAL package, even though no payload is proposed.
- **Re-derive** Results 4-6 (scripts S3-S7) and the rank-4 Euclidean transfer identity from appH L182-186, L200 and L216. Check that L216's identity holds for all smooth f of polynomial growth, which covers the compactly supported f used.
- **Do not assert** any of the following:
  - that R1 or R2 closes or meets A's item;
  - that the original g^(0)-matching target is met;
  - that the mixture lemma covers D > 4 or mixed signs;
  - that the literature verifies the effective-metric formula (abstracts only);
  - that 209-215 supply (K), (C) or (Φ).
- **Test that the compatibility ledger does not quietly drop an emergence commitment.** In particular, check that R1's G is built only from matrix data and the matrix-index contraction, and that R2's loss of a Lorentzian source is stated as at risk.
- **No files outside the assigned proposals folder were changed.**
