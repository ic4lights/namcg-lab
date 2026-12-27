# Proposal 302-a-route-a-dictionary-scoping, round 2  [STRUCTURAL - author only]

**Round 2 is a text-only revision with no payload.** It answers `review-r1.md` (ACCEPT WITH REQUIRED REVISIONS, M5, AUTHOR-DECISION + RESEARCHER-DECISION) and the journal `scratch/gk302/review-math-r1.md`. The mathematics of Results 3-6 is unchanged. Round 2 rescopes it, restates R1 consistently, and adds one small lemma (Result 7) that engages appH L8820 directly.

**Change list (r1 to r2).**

| finding | where | change |
|---|---|---|
| M1 | first-line claim | replaced verbatim with the review's scoped sentence |
| M2 | Result 4 hypotheses; §2(ii); exit (iv) | "one contraction type" hypothesis added; exit (iv) sentence replaced verbatim |
| M3 | first-line claim; Result 5; §2(iv) | "Euclidean analogue ... outside the commutative-condensate premise" wording, verbatim |
| M4 | §3(ii), A-302-1, T1, compatibility ledger | R1 restated as a **constant-Θ̄ scaffold** (R1c). The Θ-dependent reading is split off as R1′ and not recommended. L10216 "overturns" and L8820 / L8818 engaged explicitly (§3(ii), Result 7). "ch17 item-1 text gains O-unify" added to R1c's exact core changes. (K) stated plainly as true by construction at tree level, with all sign content moved into O-unify. |
| m1 | Result 4 | L7977 tensor relabelled as an in-class consistency check; `Steinacker2018BB` five-matrix case cited as the D > 4 lead |
| m2 | throughout | proposal's G renamed G_ρ := (ρK)^{-1} = g_ρ^{-1}; appH's G = K^{-1} keeps its name; the Riemann component count is dropped |
| m3 | discrepancies | D-302-2 and D-302-3 downgraded to dependency notes N-302-a and N-302-b |
| m4 | Result 3 | compatibility with ledger 207 stated; "chart-free map clause" relabelled a reformulation of L3819-3822; index placement aligned with eq:dictionary |
| m5 | A-302-1 reasons | replaced verbatim |
| m6 | exit (iv) | gauge qualifier inserted verbatim; literature still "not independently verified" |
| m7 | Result 2 | D-302-1 recorded as a narrowing of an audit report, not a PRIOR-CLAIM-ERROR |
| m8 | Result 4 | L7969(i), (iii) and L7977 cited; the lemma excludes the correct-sign η-match, not Lorentzian signature |
| m9 | R2 | wording replaced verbatim |
| new | Result 7, `verify_302_r2.py` | the O-unify_vac lemma: on the vacuum manifold, metric agreement holds iff Θ̄ is proportional to a δ-orthogonal complex structure |

I found no error in any of the review's verbatim snippets. They are used as given. In one place the M1 snippet needs a clarification: see the M1 note after the claim below.

**First-line claim (M1, M3 applied).**
- **Map clause.** In route (a), the map clause of `ass:dictionary` (eq:dictionary) can be reformulated without a chart on the Hilbert-Schmidt fluctuation space at A = 0 and constant Θ. This uses the Jordan/adjoint pair of appH L3819-3822. It is a reformulation, not a derivation of (M).
- **Kinetic-matching clause (K).** Clause (K) (ch03 L358-361) turns on the signature of the matrix-index contraction:
  - Within the four-coordinate class of same-type quadratic transfers and their positive mixtures on real data, clause (K) is not derivable under the current core. Here (K) means matching to the scaffold g^(0) = η in the matrix labels, with a Lorentzian contraction. D > 4 mixtures, loop-induced or non-quadratic transfers, and mixed-sign sectors are not covered and remain open. Each exit surveyed in §3 that keeps spacetime emergent and is not a renaming is a core decision coupling A to E or to F.
  - Its Euclidean analogue (matching to δ) holds exactly, including the density weight. It holds on real self-dual constant Θ and on the noncentral rank-4 stationary point, which is a background outside the commutative-condensate premise of the clause. On that point the adjoint-scalar transfer is exactly (2π)^-2 ∫ |∇f|^2 d^4x, with zero error at every order in ℓ.
- **Round 2 addition.** On constant backgrounds, the constant-Θ̄ form of the effective-metric exit (R1c) is consistent with ass:aux-metric and with ch03 L75-77. Under R1c, (K) is true by construction at tree level. Its sign content becomes the obligation O-unify_vac. For the vacuum manifold of eq:V, identified in matrix labels, O-unify_vac holds iff Θ̄ is proportional to a δ-orthogonal complex structure (Result 7). That obligation couples A to D1.

No payload is proposed.

*M1 note.* Under R1c (§3(ii)) the exit couples A to D1 as well, through the basis identification of eq:vev-is-frame. "Coupling A to E or to F" in the review's sentence is kept verbatim as the r1 survey's description. The D1 coupling is stated separately in §3(ii) and A-302-1.

## Result / negative result (what is established; no overclaiming)

**Established.** Every item below is an exact identity checked by a script in this folder. Proofs are in "Research and reasoning".

1. **(R-a decomposition.)** Read from ch03 L345-364, ch17 L393-402 and appH L3061-3067, route (a) has these obligations:
   - map clause (M);
   - kinetic-matching clause (K), including the sign in signature (−,+,+,+), on the commutative-condensate premise;
   - (H), (W), (C) and (Err);
   - the Presentation-A carrier of Φ^I_A and of its left action (Φ). (Φ) follows from ch03 L349-350 together with ch03 L285-289 and appH L642-646. It is not listed in the audits.
2. **(Integrated footholds; D-302-1, recorded as a narrowing per m7.)** The gatekeeper audit Q6 (`reports/graph/a-closure-audit-gk-20261227.md` L104, "no positive foothold") is narrower than stated. appH L94-140 and L150-222 supply the following, in two classes:
   - (H) and (W);
   - (Err): in the flat Abelian class the first correction is Θ³ with coefficient −i/24, and on the rank-4 Weyl algebra it is exactly zero at every order;
   - (C), partially, in the flat 't Hooft class only. appH L166 records that a finite-dimensional Hermitian realization of A_{4,12} has X_2 = X_3 = 0.

   Each of these paragraphs disclaims deriving the dictionary. Neither class meets the commutative-condensate premise. There is no foothold for (K) or (Φ), which is the audit's substantive point.

   This narrows an audit report. It is not a PRIOR-CLAIM-ERROR: the audit is not manuscript text.
3. **(207 versus the ch17 Weyl map; m4 applied.)** These are recorded identities, re-checked in S1 and S2. On HS(H), J_μ = ½(L+R)_{X^μ} and ad_μ = (L−R)_{X^μ} satisfy:
   - [J_μ, J_ν] = ¼ ad_{C^{μν}};
   - [J_μ, ad_ν] = ½(L+R)_{C^{μν}}.

   At the constant block, the Weyl map W_Θ of rem:ch3-trace-quadratic intertwines J^μ with x^μ, and ad^μ = [X̂^μ, ·] with iΘ^{μν}∂_ν (appH L3819-3822). Lowering μ with the scaffold metric gives [X̂_μ, ·] ↔ iΘ_{μν}∂^ν. At A = 0 this is the index placement of eq:dictionary, iΘ_{μν}D^ν.

   It follows exactly that 207's ω(J) = W_Θ M_ω W_Θ^{-1}, because σ(W_k φ W_k) = e^{ik·x} σ(φ) with phase 0 (S2).
   - **Ledger 207 compatibility.** ω(J) ≠ W_Θ: 207's calculus is not the ch17 Weyl map, as ledger 207 records. At the constant block it equals the Weyl map conjugating multiplication operators, so there is no conflict.
   - **Off the constant block,** the two differ by the Moyal residual (J − M) of appH L2641.
   - **Scope.** This pair is a reformulation, at A = 0 and constant Θ, of the content already recorded at appH L3819-3822 and rem:ch3-moyal-check. It does not derive (M).
4. **(Positive-mixture no-go; M2, m1 and m8 applied.)** Hypotheses:
   - four matrix coordinates;
   - real antisymmetric 4×4 bivectors Θ_i;
   - η = diag(−1,1,1,1) on the same four indices;
   - K_i^{μν} = Θ_i^{αμ} η_{αβ} Θ_i^{βν};
   - weights w_i > 0;
   - all transfers of one contraction type (all plain or all dagger), so that the overall sign is common.

   Then Σ_i w_i K_i = c η^{μν} with c real forces every Θ_i = 0. Also K_i(u,u) ≥ 0 for every η-timelike covector u, hence Σ w_i K_i^{00} ≥ 0.

   Scope of the hypotheses:
   - w_i > 0 is necessary: mixed-sign mixtures are solvable (S4c control).
   - By appH L10216(i), plain and dagger contractions give opposite overall signs. A positive mixture of plain and dagger transfers is therefore a mixed-sign mixture and lies outside the lemma.
   - The lemma covers fibre and ensemble averages of four-coordinate same-type transfers. It does not cover D > 4.

   Integrated signature statements:
   - appH L7969(i) already records that Euclidean contractions and their positive averages give positive-semidefinite kinetic tensors.
   - L7969(iii) records that fibre averages of (3,1) tensors can change signature.
   - **Consistency check (in class).** The fibre-averaged tensor of appH L7977, "Base coordinates as matrices", is diag(m², ⅓(2ℓ²−m²), ⅓(2ℓ²−m²), ⅓(2ℓ²−m²)). It is an instance inside the lemma's class, and K⁰⁰ = m² > 0 as the lemma requires. For m² > 2ℓ² it is Lorentzian, with η-time inside its cone but the overall sign reversed. So what the lemma excludes is the correct-sign η-match (Σ w K⁰⁰ ≥ 0), not Lorentzian signature as such.
   - **D > 4 lead (outside the class).** The same line of appH L7977 records the five-matrix case of `Steinacker2018BB`. There the averaged metric is Lorentzian after a change of signature only for κ² > 1, which needs two mass parameters.
5. **(Euclidean analogue; M3 applied.)** With a Euclidean contraction δ:
   - every real self-dual or anti-self-dual Θ gives K = |a|² δ exactly (S5);
   - on the rank-4 A_{4,12} stationary point (all w_k = +1, stationary by appH L154), ρK = 1 exactly, with ρ = 1/Pf Θ = ℓ^{-2} r^{-2} (S6, S7a).

   From appH L182-186 (HS pairing), L200 (ΘᵀΘ = ℓ² r² 1) and L216 (commutator identity), for f smooth with compact support in Ω:
   ```
   Σ_k Tr([X_k, Q(f)]† [X_k, Q(f)]) = (2π)^-2 ∫_Ω |∇f|^2 d^4x
   ```
   This holds exactly, at every order in ℓ, and for every Weyl pair Q_{α,n}.

   It is the Euclidean analogue of (K), matching to δ. The background is outside the commutative-condensate premise of the clause (appH L166). It is not clause (K).
6. **(Lorentzian contraction on the same point; m2 applied.)** Put the time label on E_2 (appH L154, L7673(iv)).
   - G_ρ := (ρK)^{-1} = g_ρ^{-1} (g_ρ as at appH L8814) has |det G_ρ| = 1. The transfer is exactly (2π)^{-2} ∫ √|G_ρ| G_ρ^{μν} ∂f̄ ∂f.
   - G_ρ = R(φ) ⊕ 1₂, with R(φ) = [[−cos 2φ, −sin 2φ], [−sin 2φ, cos 2φ]]. It is Lorentzian on Ω, its time direction lies in the (x_0, x_1) plane, and the η-time label x_2 is G_ρ-spacelike.
   - The scalar curvature is 2/r², and the Ricci tensor is supported on the (x_2, x_3) block (S7b).
   - The same holds with time on E_3. Note that appH's G = K^{-1} differs from G_ρ by the conformal factor ρ.
7. **(O-unify_vac lemma; new in r2, engages appH L8820.)** Hypotheses:
   - Θ̄ is a real, antisymmetric, nondegenerate constant;
   - the matrix-index contraction is η = diag(−1,1,1,1);
   - G_ρ(Θ̄) := (ρK)^{-1}, with ρ = 1/|Pf Θ̄|;
   - ē is a vacuum frame on the vacuum manifold Φ†Φ = v² 1 of eq:V, with the internal index contracted with δ and the locked block real. As in L8820, this gives ēᵀē = 1 in the basis in which the internal, tangent and coordinate indices are identified. That basis is taken to be the matrix labels.

   Put ḡ := ēᵀ η ē (eq:g-from-e at the vacuum). Then:
   - ḡ = c G_ρ(Θ̄) for some real c > 0 iff U := Θ̄/√|Pf Θ̄| is a δ-orthogonal complex structure (UᵀU = 1, U² = −1) and the time row satisfies ē^0 = ±Uᵀe_0.
   - In that case c = 1, and ḡ = G_ρ(Θ̄) = 1 − 2nnᵀ with n = Uᵀe_0, a spatial unit vector. So the η-time label is ḡ-spacelike.
   - The δ-orthogonal complex structures are exactly the real δ-self-dual or anti-self-dual unit bivectors. The O-unify_vac class therefore coincides with the Euclidean matching class of Result 5.

   Proof in §3(ii); `verify_302_r2.py` V1-V4.

   Relation to L8820: L8820 obtains the condition ω̂² = −1 at the fixed scale ℓ from the coframe identification e = η^{-1}ω̂ = ⟨Φ⟩/v. Result 7 obtains the same class, up to scale, from metric agreement alone, without identifying the coframe.

**Negative results.**
- Under the current core, clause (K) is not derivable in the class stated in the first-line claim. Here clause (K) means matching to g^(0) = η in matrix labels, with η-time, under ass:aux-metric and ass:lorentzian.
- In four coordinates, the Θ-dependent effective-metric reading R1′ cannot carry the metric of eq:g-from-e under the current D/F chain:
  - in the embedding reading, by L8820 (pointwise K ≠ c g^{-1});
  - in the coframe reading, by L8820 (ω̂² = −1, with only two of six δΘ directions tangent);
  - by the count of L8818 (3 gauge-invariant functions against 7).

  See §3(ii).
- No integrated or newly derived statement in the classes read supplies (Φ).

**Not established.**
- That any exit closes the original target.
- That any dynamics in the core selects the O-unify_vac class of Result 7. Constant Θ̄ is a solution for every Θ̄, so stationarity does not select it.
- The sign s of the tree-level transfer relative to eq:Smicro for the contraction type of eq:Smatrix (not computed here; it is T1's sign item).
- (M) on nonconstant backgrounds beyond the rank-4 Weyl algebra; (C) for noncentral classes; anything about loops.

## Target and status (problem(s), current problem-ledger appendix status/priority, original target, dependencies)

- **Problem A.** appH L16-17: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
  - Original target, ch17 L721-723: "Assumption dictionary is derived, or the chains of the other items are re-derived without invoking it. Renaming the same map does not meet this item."
  - Route (a), ch17 L400-402 and appH L3062-3065: specify "the Hilbert space, the Weyl map, the continuum limit and the error at each order in Θ".
- **Problem E.** appH L7790 and ch17 L412: "OPEN; CRITICAL PATH for the matrix-derived label."
- **Dependencies touched:**
  - E (ass:lorentzian);
  - F (ass:emergent-op; ch08 L286-314; appH L8812-8822);
  - D1, through eq:Phi-transform (ch03 L285-289) and, under R1c, through the basis identification of eq:vev-is-frame and ass:frame-lock (ch03 L265);
  - N (appH L10213, L10216).
- **Rule-1 check.** There is no discrepancy between ch17 L721-723 and appH L16-24. The former D-302-2 is now note N-302-a (m3): ch17 L688-691 grants freedom of order and does not assert that A and E are logically independent.

## Source reading (what was read in full vs skimmed; digest status)

**Pins.** I re-hashed the pins this round, without relying on the digest:
- appH `e23308cfbee821b4166329eeada55eaffda6d512`;
- ch03 `97f4fd9c…`;
- ch04 `8900666d…`;
- ch08 `0bfbb4c6…`;
- ch17 `6da033e1…`.

All match `scratch/gk302/manifest-sha1.txt`. The manuscript is unchanged since round 1.

**Read in full this round:**
- review-r1.md and scratch/gk302/review-math-r1.md;
- proposal-r1.md;
- appH L8812-8822, including L8814, L8816, L8818 and L8820;
- appH L10213-10216;
- appH L6712, L7969 and L7977 (full lines);
- ch03 L70-95 (Presentation B, ass:aux-metric), L186-206 (def:matrix-coords-ext close), L236-250 (eq:Smicro sign sentence, eq:V, eq:vacuum-manifold), L263-272 (ass:frame-lock) and L343-366 (ass:dictionary);
- ch04 L75-100 (Repair II, eq:higgs-frame, eq:vev-is-frame) and L150-175 (def:composite-metric, eq:g-from-e, ass:nondeg);
- ch17 L683-740 (order paragraph; completion criterion items 1-6).

**Carried from round 1** (read then; pins unchanged): the remaining ranges listed in proposal-r1.md "Read in full".

**Not re-read this round:** appH L154, L1360 and L8979-9000 (D/F Lorentzian-label passages named in the stale list). Their status under R1c is flagged for the gatekeeper scan and is not asserted here.

**This is not a full scan** (digest + targeted reads).

## Core-aspect register delta (aspects examined/changed; file:line; dependents)

This updates the r1 register. Entries not listed are unchanged.

- **ass:dictionary, ch03 L345-364.**
  - The matching clause (L358-361) presupposes the commutative condensate (L349) and contains the (−,+,+,+) sign.
  - Under R1c it is restated on the scaffold G_ρ(Θ̄). It then holds by construction at tree level, up to the fixed overall sign s.
  - Classification: emergence-critical (unchanged).
- **ass:aux-metric, ch03 L87-94.**
  - "fixed scaffold, usually taken flat, g^(0) = η ... not varied."
  - R1c keeps "fixed, flat, not varied". It changes only which flat metric this is in matrix labels: G_ρ(Θ̄), which equals η in coordinates adapted to it.
  - R1′ would break "not varied".
  - Classification: emergence-preserving under R1c.
- **eq:vev-is-frame, ch04 L91-95, and ass:frame-lock, ch03 L265** ("after the internal and tangent bases have been identified").
  - **New in the register.** Under R1c, the basis in which this identification is made carries all of (K)'s sign content (Result 7).
  - Dependents: D1 (ch17 item 4), appH L6712 ("coincidence exactly η at ⟨e⟩ = 1"), L8820.
  - Classification: emergence-preserving, and the locus of O-unify_vac.
- **def:composite-metric / eq:g-from-e, ch04 L157-164.**
  - Retained verbatim under R1c and R2.
  - R1′ overturns its D/F consumption (L10216).
- **def:matrix-coords-ext, ch03 L186-204.**
  - "neither g nor K^{-1} is asserted here to be the emergent metric" remains true under R1c, since G_ρ(Θ̄) is the scaffold and not the emergent metric.
  - Under R2, the L195-196 clause ("its Lorentzian signature is retained as Assumption lorentzian") is deleted (m9).
- **ch17 item 1, L721-723.** Under R1c it gains O-unify_vac (M4(d)).

**Changed by this package:** nothing (no payload). **Candidate for redaction:** none.

## Research and reasoning (the derivation or obstruction chain; literature checked vs not verified)

### 1. What route (a) must derive, by obligation

This section is unchanged from r1 §1, with the m4 index alignment of Result 3. Status of each obligation:
- (M): exact at the constant block (L3819-3822), O(Θ³) in the fluctuating class (L120-124), exact on rank-4 (L214-222).
- (K): negated in class (ch03 L362; appH L10216; Result 4).
- (H), (W), (C), (Err): partial (Result 2).
- (Φ): none.

### 2. Why (K) is the obstruction, and why it is a signature question

- (i) Every quadratic transfer gives K up to factor, overall sign and index placement (appH L10216(i)). Plain and dagger contractions give the two overall signs.
- (ii) **Positive-mixture lemma** (Result 4), for transfers of one contraction type, so that the overall sign is common and absorbed in c.
  - With E_i = Θ_i^{0j} and B_i = ½ε Θ_i^{jk}: K_i^{00} = |E_i|² and η_{μν}K_i^{μν} = 2(|B_i|² − |E_i|²).
  - Matching on 00 gives Σw|E|² = −c. Matching on the trace gives Σw(|B|² − |E|²) = 2c. Hence Σw(|E|² + |B|²) = 0.
  - K(u,u) ≥ 0 on η-timelike u, because Θu is η-orthogonal to u#.
  - A positive mixture of plain and dagger transfers is a mixed-sign mixture of K's and is not covered (S4c).
- (iii) **Euclidean, real self-dual Θ:** K ∝ δ (S5).
- (iv) **Rank-4, Euclidean:** ρK = 1 exactly, and the scalar transfer is (2π)^{-2}∫|∇f|². By M3, this is the Euclidean analogue of (K) on a background outside its commutative-condensate premise.
- (v) **Rank-4, η, time on E_2:** the transfer is on G_ρ (Result 6).

**Conclusion.** In the stated class, the obstruction is the Lorentzian contraction together with the requirement that the matched cone be the η-cone in matrix labels. It is not the quadratic form of the transfer.

### 3. The recorded exits, with core changes and downstream passages

- **(i) Complex (anti-)self-dual Θ.** Rejected. It contradicts eq:NC hermiticity (appH L2601 spectral use).
- **(ii) The cone of K as the kinetic structure (the L10216 escape).** Round 2 splits this exit into R1c and R1′.

  **(ii-c) R1c: constant-Θ̄ scaffold.**
  - **Definition.** On a constant condensate Θ̄ (the commutative-condensate premise of L349), set g^(0) := G_ρ(Θ̄) = (ρK(Θ̄))^{-1}.
    - It is constant, flat, and Lorentzian of signature (−,+,+,+), since K is congruent to η.
    - It is fixed and not varied in the Einstein-Hilbert sense.
    - It is matrix-built from Θ̄ and the matrix-index contraction. By ch03 L194 that contraction "adds no fundamental metric".
    - Since G_ρ is invariant under Θ → λΘ (V4), only the direction of Θ̄ enters.
  - **ass:aux-metric.** "fixed scaffold, usually taken flat" holds verbatim. "g^(0) = η" holds in coordinates adapted to G_ρ(Θ̄). These are in general not the matrix labels in which η_IJ is diagonal.
  - **ch03 L75-77.** "The physical metric g is not g^(0)" is preserved: R1c identifies no field with g^(0). The vacuum coincidence ḡ = g^(0) is a value, of the kind already recorded at appH L6712 ("coincidence exactly η at ⟨e⟩ = 1").
  - **What (K) becomes (M4(c), stated plainly).** Under R1c, clause (K) is true by construction at tree level: it is identity (i) of appH L10216, read on the scaffold G_ρ(Θ̄).
    - The only residue is the overall sign s fixed by the contraction type of eq:Smatrix. s is a fixed core datum, not free. Computing it is T1's sign item, and it is not asserted here.
    - **All of the sign content of (K) moves into O-unify.**
  - **O-unify_vac, the obligation that carries that content.** The vacuum composite metric ḡ = η_AB ē^A ē^B of eq:g-from-e must be derived to agree with G_ρ(Θ̄) up to a positive constant, including its time cone. The vacuum frame ē is the derived locked vacuum of eq:vev-is-frame and ass:frame-lock.
    - If the basis identification is chosen to make this true, the result is a renaming under ch17 L723.
    - If the identification is made in matrix labels, Result 7 shows that O-unify_vac holds iff Θ̄ is proportional to a δ-orthogonal complex structure and ē is aligned with it.
    - O-unify_vac therefore requires a derivation, from the matrix dynamics and the condensate, that selects that class and that alignment. This is state-side content coupling A to D1 (ch17 item 4: the locked frame "derived, not assumed").
  - **Proof of Result 7.**
    - ρK = UᵀηU with U = Θ̄/√|Pf Θ̄|, det U = 1. Since 1 − 2mmᵀ is an involution, ḡ = cG_ρ is equivalent to UᵀηU = c^{-1}(1 − 2mmᵀ) with m := ē^{0}ᵀ.
    - Taking determinants: −1 = −c^{-4}, so c = 1 for c > 0.
    - With η = 1 − 2e_0e_0ᵀ and u := Uᵀe_0, this reads UᵀU = 1 + 2uuᵀ − 2mmᵀ.
    - The right side equals 1 on the orthogonal complement of span(u, m), so the eigenvalue 1 has multiplicity ≥ 2.
    - The left side is −U² for antisymmetric U. Its spectrum is {a², a², b², b²}, with a²b² = (Pf U)² = 1. Multiplicity ≥ 2 for the eigenvalue 1 forces a² = 1 or b² = 1, hence both. So UᵀU = 1 and U² = −1.
    - Then uuᵀ = mmᵀ, so m = ±u. Moreover |u| = 1, and e_0ᵀu = e_0ᵀUᵀe_0 = 0, so u is spatial.
    - Conversely, if U is a complex structure and m = ±u, then UᵀηU = 1 − 2uuᵀ.
    - Antisymmetric U with U² = −1 has vanishing mixed self-dual/anti-self-dual product, so U is ± a unit δ-self-dual or anti-self-dual bivector.
    - Numerics (V2: 300/300 least-squares zeros from random starts are δ-orthogonal up to scale; V3: generic Θ fails) corroborate the proof. They are a check, not the proof.
  - **Engagement with appH L10216** ("taking the cone of K as the kinetic structure of eq:Smicro (overturns eq:g-from-e and the recorded Problem-D and Problem-F consumption)").
    - Under R1c that sentence is not contradicted. It describes the Θ-dependent reading R1′. R1c keeps eq:g-from-e verbatim, keeps Presentation B written on a fixed flat scaffold, and leaves every D/F consumption of g from e = ⟨Φ⟩/v untouched.
    - The cost R1c pays instead is O-unify_vac, placed in ch17 item 1.
    - Beyond the vacuum, the operator-metric content (fluctuations on nonconstant Θ see G_ρ(Θ), Result 6 and L8820 "Metric seen by the operators") stays with F's ass:emergent-op, exactly as now.
    - L8820 records that ass:emergent-op "read with the metric of that embedding reading is not discharged". R1c does not change this.
  - **Engagement with appH L8820:**
    - (1) "G = K^{-1} is not g" pointwise for any real Lorentzian embedding g. Hence O-unify cannot be stated with the embedding metric Φ^T η Φ of def:matrix-coords-ext. R1c states it with the Repair-II composite metric. L8820 itself records that its embedding statement "does not apply to an independent field Φ of Presentation B".
    - (2) "e = ⟨Φ⟩/v forces G = 1 − 2nnᵀ". Result 7 recovers this class, up to scale, from metric agreement alone at the vacuum. Under R1c the coframe identification e = η^{-1}ω̂ is not made, so the scale ω̂² = −1 is not imposed. L8820's "only two of the six directions of δΘ are tangent" concerns fluctuations of Θ along the vacuum manifold under that identification. It obstructs R1′, not R1c, where frame fluctuations are carried by Φ.
  - **Engagement with appH L8818** (3 against 7). The count limits G_ρ(Θ) as the carrier of metric degrees of freedom in four coordinates. Under R1c the metric degrees of freedom are those of Φ in Presentation B, so the count does not obstruct R1c. It does obstruct R1′.
  - **Classification.** Emergence-preserving. It is not a renaming of the map: the map clause is unchanged, and O-unify_vac is a derivation target written into item 1.

  **(ii-′) R1′: Θ-dependent effective metric** (g^(0)(x) := G_ρ(Θ(x)), with ass:aux-metric amended to drop "not varied" and with g identified with G_ρ beyond the vacuum).
  - It conflicts with ch03 L76 ("g is not g^(0)") once O-unify identifies g with G_ρ off the vacuum.
  - L10216's "overturns eq:g-from-e and the recorded Problem-D and Problem-F consumption" applies in full.
  - In four coordinates it is blocked:
    - by L8820 (pointwise impossible in the embedding reading; in the coframe reading, ω̂² = −1 with 2 of 6 directions tangent);
    - by L8818 (3 against 7).
  - It would need D > 4 (def:matrix-coords-ext). Even there, L8820 / ch03 L201-203 keep K^{-1} ≠ induced g for every D ≥ 4.
  - Classification: emergence-preserving (matrix-built), but inconsistent with the current D/F chain in four coordinates. **Not recommended**; listed for completeness.
- **(ii′) R2: Euclidean contraction** (m9 applied).
  - Core change: replace η_IJ by δ_IJ in def:matrix-coords-ext and eq:Smatrix, and delete the clause of def:matrix-coords-ext (ch03 L195-196) that retains the Lorentzian signature of η_IJ as Assumption lorentzian. ass:lorentzian itself is unchanged.
  - The "(−,+,+,+) sign" of the matching clause moves to E.
  - Downstream: D's Lorentzian selections (appH L154, L1360), F's Lorentzian windows (L8979-9000), the bound at L7673, and ch17 L414-416.
  - Classification: emergence-preserving. It does not meet the original target.
- **(iii) Inserted background tensors.** External T is excluded by the emergence invariant. Θ-built T is a renaming.
- **(iv) Transfers outside the quadratic class** (M2 and m6 applied).
  - Positive same-type mixtures are negated (Result 4).
  - Higher-order terms of eq:Smatrix do not change the tree-level principal symbol of the quadratic fluctuation operator. For the adjoint scalar, and for gauge fluctuations in the background gauge of L1338, that operator is Σ_l w_l ad_l², with principal symbol the K-quadratic form (rank-4 S_2 at appH L1329-1338).
  - Conjecture, not checked: one-loop induced terms inherit the K-cone.
  - Mixed-sign mixtures are solvable as linear algebra (S4c). Realizing them requires either blocks with opposite contraction signs or a positive mixture of plain and dagger transfers (L10216(i)); no realization in the core is known.
- **(v) Bare g^(0) insertion.** A re-datuming. If read as physical, it is excluded.

### 4. 209-215 foothold

Unchanged from r1 §4. Items 209-215 supply R-b1 modular data only. They give no foothold for (K), (C) or (Φ).

### Literature

Unchanged from r1. The records were fetched as abstracts only: Steinacker 2010 (`Steinacker2010`), Steinacker 2007 (arXiv:0708.2426), Kim-Nishimura-Tsuchiya 2012. The effective-metric formula and any loop-induced sign are **not independently verified**. Literature is a lead, not evidence. `Steinacker2018BB` is cited only as recorded in appH L7977.

## Claim classification (established / conditional / input / conjecture / unresolved)

- **Established:**
  - Results 3 (reformulation plus ω(J) = W_Θ M_ω W_Θ^{-1}), 4 (in its stated class), 5 (the Euclidean analogue), 6 and 7;
  - the rank-4 exact Euclidean scalar transfer.
- **Conditional:**
  - Under R1c, (K) holds at tree level on constant Θ̄ by construction, up to the fixed sign s. Its physical content is conditional on O-unify_vac.
  - Under R2, (K) holds in the stated classes, conditional on E.
- **Input:** the choice among R0, R1c and R2 (an author-level core datum); under R1c, the basis identification of eq:vev-is-frame until it is derived.
- **Conjecture:** loop transfers inherit the K-cone; the ω(J) formulation of (M) on nonconstant backgrounds.
- **Unresolved:**
  - (Φ), and (C) for noncentral classes;
  - O-unify_vac (selection of the complex-structure class);
  - the sign s;
  - E;
  - D > 4 mixtures and mixed-sign transfers.

## Structural impact and compatibility ledger (commitments preserved by derivation / conditionally / at risk; downstream stale passages)

| commitment (source) | R1c: constant-Θ̄ scaffold | R1′: Θ-dependent | R2: Euclidean contraction |
|---|---|---|---|
| metric is emergent (ch03 L75-77, L194; ch04 eq:g-from-e) | **preserved by derivation**: g^(0) is matrix-built, fixed and non-physical, and g stays eq:g-from-e | preserved (matrix-built), but g := G_ρ conflicts with ch03 L76 | **preserved by derivation** |
| ass:aux-metric, fixed and not varied (ch03 L87-94) | **preserved**: constant and flat; "= η" in adapted coordinates | **broken**: amendment required | preserved |
| ch17 full-GR matrix-derived criterion, item 1 (L721-723) | **conditional**: item 1 gains O-unify_vac; also (M) general, (Φ), (C), and sign s | conditional and blocked in four coordinates | **conditional**: the sign clause moves to item 5 (E) |
| item 4, D1 locked frame (L731-736) | **new coupling**: O-unify_vac is a statement about the derived locked vacuum | at risk (coframe replaced) | unchanged |
| low-energy Lorentzian GR (ch04 L333-340; ch17 E) | **conditional** on O-unify_vac and E (η_IJ Lorentzian still retained) | at risk (L8818, 3 against 7) | **at risk**: no derived Lorentzian source; L7673; ch17 L414-416 |
| ass:emergent-op (ch08 L286-314) | **unchanged**: the beyond-vacuum operator metric G_ρ(Θ) stays F's question (L8820, not discharged) | changed | unchanged |
| D/F consumption of eq:g-from-e (appH L6700-8820) | **preserved**: eq:g-from-e is verbatim; the vacuum value constrained by O-unify_vac | **overturned** (L10216) | at risk (Lorentzian windows L154, L1360, L8979-9000) |
| N kinetic-sign input (appH L10213, L10216) | becomes sign s plus O-unify_vac | becomes a G_ρ-time statement | Euclidean positivity plus E |

**New obligations:**
- R1c: O-unify_vac in ch17 item 1; sign s.
- R1′: D > 4 and the re-derivation of D/F.
- R2: E supplies both the signature and the kinetic sign.

**Passages that would go stale if R1c were adopted:**
- ch03 L358-361 (matching sentence);
- ch03 L362 (the sharpened no-go would be recorded as the statement for g^(0) = η in matrix labels, that is, the negated original form);
- ch03 L87-94 (scaffold sentence);
- ch03 L233-237 (sign sentence);
- appH L10216 (the escape list's "overturns" applies to R1′ only);
- ch17 L721-723 (gains O-unify_vac).

Possibly affected, not verified this round (for the 3(c) scan): appH L154, L1360, L8979-9000 and L10213 ("fixed flat background g^(0) = η").

**Under R2:** def:matrix-coords-ext L195-196, eq:Smatrix wording, and every Lorentzian-label passage.

No `\ref` breaks until text changes. Ledger entries affected: 207, 208, and the kinetic-sign no-go item.

## Proposed changes (exact anchors, fenced latex blocks; what is kept; retirement/redaction list)

**None.** This is a scoping package and round 2 is text-only. Everything is kept and nothing is redacted.

If the author approves one option, a later round would draft:
- one conditional paragraph in appH next to the A Missing step (Results 4-7, no label change);
- for R1c, the exact core sentences of A-302-1 below.

Each would carry payload_kit guards and a certificate against the then-current pin.

## Verification scripts (paths and what each checked)

- `proposals/302-a-route-a-dictionary-scoping/verify_302.py` (S1-S6, unchanged): ALL PASS.
- `proposals/302-a-route-a-dictionary-scoping/s6_detail.py` (unchanged): det K = −ℓ⁸r⁸ for time on E_2 and E_3.
- `proposals/302-a-route-a-dictionary-scoping/s7_kcone_curvature.py` (unchanged): (a) ρK = 1; (b) G_ρ for time on E_2, Ricci tensor and R = 2/r². In r1 the script's "G" is this proposal's G_ρ.
- **New: `proposals/302-a-route-a-dictionary-scoping/verify_302_r2.py`** (numpy/scipy, seed 302, under 1 min). Output: ALL PASS.
  - V1: for 200 random δ-orthogonal complex structures at scales 10^-2 to 10^2, G_ρ = 1 − 2nnᵀ with n = Uᵀe_0 spatial and unit, and an orthogonal vacuum frame with time row n gives ḡ = G_ρ exactly.
  - V2: converse probe. 300/300 least-squares zeros of ρK = 1 − 2mmᵀ are δ-orthogonal up to scale.
  - V3: control. 0/500 generic Θ give G_ρ with Euclidean eigenvalue pattern (−c, c, c, c).
  - V4: G_ρ is scale-invariant.

## Decisions Taken (routine choices only; core decisions are never taken by you)

- No payload, as the task requires. M1, M2 (both parts), M3, m5, m6 and m9 use the review's snippets verbatim.
- R1 is restated as constant-Θ̄ (R1c). The Θ-dependent version is kept as R1′ for the author's information.
- The proposal's G is renamed G_ρ, and the Riemann component count is dropped.
- D-302-2 and D-302-3 are downgraded to notes N-302-a and N-302-b. D-302-1 is recorded as a narrowing.

## Milestone assessment (which MILESTONE.md trigger, especially M5, you believe applies and why)

- **M5** is the operative trigger: structural core alternatives need an author decision (A-302-1).
- **M2** applies at most weakly. The package extends a recorded single-transfer no-go, and Result 7 is a small lemma relocating it.
- **M3** does not apply: D-302-1 concerns an audit report.

## Status-label recommendation (expected: none; report only)

None. A stays "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." E stays OPEN / CRITICAL PATH. Nothing is DERIVED, and this is not a breakthrough.

## Author decision needed (ALWAYS non-empty for F/N: the structural decision, options, and your reasoned recommendation)

The full statements are in the final section, "Author decisions".

**Recommendation.** R1c, with O-unify_vac written into ch17 item 1. R0 is the default until the author rules.

**Reasons:**
- R1c is the smallest consistent change. It touches the one provably obstructed clause, keeps ass:aux-metric's "fixed, flat, not varied", keeps eq:g-from-e and every D/F consumption, and leaves F's ass:emergent-op content where it is.
- It converts the free sign datum of L10216 into a stated state-side derivation target (Result 7: selection of the complex-structure class of Θ̄ and alignment of the locked vacuum).
- It adds the obligation O-unify; L8820 records that ass:emergent-op read with the embedding metric is not discharged.

**Honest caveat.** Under R1c, (K) is true by construction at tree level. The only route-(a) content it contributes is relocating the sign question into O-unify_vac. If the author regards that relocation as too close to a renaming, R0 is the correct choice and A proceeds by route (b).

**Others:** R2 moves all sign content to E, which is already bounded (L7673). R1′ is not recommended.

**Final R ranking:** R1c > R0 > R2 > R1′ (R1′ not recommended; blocked in four coordinates).

**Dependency notes (formerly discrepancies; m3):**
- **N-302-a (formerly D-302-2).** A's clause (K) presupposes E's premise (ass:lorentzian), as is already explicit at appH L10216 and ch03 L195-196. ch17 L688-691 grants freedom of order and does not assert logical independence. No text change is needed.
- **N-302-b (formerly D-302-3).** Presentation B is written on the scaffold g^(0). Matching on it is therefore consistent with ch03 L73-77 ("g is not g^(0)").

**Narrowing (formerly D-302-1; m7).** Audit Q6's "no positive foothold" is too broad for (H), (W), (Err) and part of (C), but correct for (K) and (Φ). This is a report narrowing, not a PRIOR-CLAIM-ERROR.

**RESEARCHER-DECISION (T1; not executed).**
- **T1:** derive the full Hilbert-Schmidt fluctuation operator on the rank-4 point (L1329-1338) in Weyl-symbol form:
  - principal part on G_ρ in background gauge;
  - the explicit flux term from −2[[X_l, X_k], a_l];
  - the per-order remainder;
  - the energy sign for G_ρ-time.
- **Options:** (i) T1 now; (ii) the D > 4 averaged-transfer avenue first; (iii) wait for A-302-1.
- **Recommendation: (i), with T1 rescoped and one item added first:** T1(0), the overall sign s of the tree-level transfer on constant Θ̄ for the contraction type of eq:Smatrix relative to eq:Smicro. T1(0) is decision-neutral, it is the only residue of (K) under R1c, and it is cheap.
- **Rescoping.** The rank-4 point lies outside the commutative-condensate premise (L166). T1 therefore does not discharge (K) in R1c's or R2's form, contrary to r1's wording. What T1 supplies is:
  - evidence on whether the full operator sees G_ρ off the constant block (F's ass:emergent-op);
  - the energy sign;
  - the Euclidean analogue on a noncentral point.

  These feed R1c, R2 and F alike.
- Hold the O-unify_vac selection question (Result 7) until A-302-1 is decided, because its motivation is R1c-specific.

## Remaining open step (what the original target still requires, under old or new core)

- **R0.** (K) is unattainable in the stated class. Route (a) is open only through D > 4, loop or non-quadratic transfers, or mixed-sign realizations, none of which is known. A proceeds by route (b).
- **R1c, in order:**
  1. the sign s (T1(0));
  2. O-unify_vac: derive, from the matrix dynamics and condensate, a constant Θ̄ in the complex-structure class and the alignment of the locked vacuum frame (couples to D1);
  3. (Φ), via a bimodule carrier, facing L7700's shift symmetry;
  4. (M) on general backgrounds in the ω(J) calculus;
  5. (C).
- **R2.** Euclidean (K) holds in class. E must then derive the signature and the sign.

## Special instructions for the gatekeeper (3(c) full scan required; what must not be asserted)

- **Rule 3(c) is triggered.** A full scan of every current `chapters/**/*.tex` file is mandatory. The pins are unchanged from round 1, so hash carry-forward plus a delta check against `scratch/gk302/manifest-sha1.txt` is available.
- **Re-derive:**
  - Result 7 (the eigenvalue proof in §3(ii)); re-run `verify_302_r2.py` with a different seed;
  - the claim that R1c preserves ass:aux-metric and ch03 L75-77;
  - the engagement with L10216, L8820 and L8818.
- **Check the R1c stale list** against appH L154, L1360, L8979-9000 and L10213, which were not re-read this round.
- **Do not assert:**
  - that R1c, R1′ or R2 closes or meets A's item;
  - that (K) under R1c is a derivation (it holds by construction);
  - that O-unify_vac is derived or that anything selects the complex-structure class;
  - the value of s;
  - that T1 discharges (K) in any form;
  - that the mixture lemma covers D > 4, mixed signs or plain/dagger mixtures;
  - that the literature verifies the effective-metric formula.
- **Test that no emergence commitment is dropped**, especially that R1c's g^(0) carries no physics beyond the O-unify_vac value.
- **No files outside the assigned proposals folder were changed.** Round 2 added `proposal-r2.md` and `verify_302_r2.py` only.

## Author decisions

These are the review's framings, updated for round 2. The default until the author rules is R0.

- **A-302-1.** Choose one option for the matching clause of ass:dictionary (ch03 L358-361):
  - **R1 (round 2: R1c, constant-Θ̄ scaffold). Matching on the matrix-derived G_ρ = (ρK)^{-1}.** Requires:
    - a corrected scaffold statement in ass:aux-metric: g^(0) := G_ρ(Θ̄), fixed, flat and not varied, equal to η in coordinates adapted to it;
    - the O-unify obligation, written into the ch17 Problem A item-1 text. In round 2 this is O-unify_vac: the derived vacuum composite metric eq:g-from-e agrees with G_ρ(Θ̄), including its time cone, which by Result 7 in matrix-label identification means a derived complex-structure Θ̄ and an aligned locked vacuum;
    - an explicit answer to appH L10216's "overturns eq:g-from-e" sentence and to L8820. Round 2 gives it in §3(ii): the sentence applies to R1′ and not to R1c; L8820 excludes the embedding reading; L8820's ω̂² = −1 class is recovered by Result 7; L8818 obstructs R1′ only.

    Exact core changes:
    - the matching sentence of ass:dictionary;
    - the scaffold sentence of ass:aux-metric;
    - ch17 item-1 text gains O-unify;
    - ch03 L362 and appH L10216 re-scoped to g^(0) = η in matrix labels.

    Under R1c, clause (K) is true by construction at tree level, and all its sign content moves into O-unify. The Θ-dependent variant R1′ is listed for information and not recommended.
  - **R2.** Euclidean matrix-index contraction δ_IJ in def:matrix-coords-ext and eq:Smatrix. Delete the clause of def:matrix-coords-ext (ch03 L195-196) that retains the Lorentzian signature of η_IJ as Assumption lorentzian; ass:lorentzian itself is unchanged. The "(−,+,+,+) sign" content moves to Problem E.
  - **R0.** Keep the core, and record route (a)'s clause (K) as negated in the stated class.

  R1 and R2 change what "Assumption dictionary is derived" requires (ch17 item 1), or move content between critical-path items: A and E, and, under R1c, A and D1. That is an author-level scope change, not covered by the structural pre-approval.

  Fundamentality recommendation: R1c. Ranking R1c > R0 > R2 > R1′.
- **A-302-2.** Whether to add obligation (Φ), the Presentation-A carrier of Φ^I_A, to route (a) in the appH Missing step (L3062-3065). Unchanged in round 2. Recommendation: yes, as one clause, in a later payload round.
- **A-302-3.** Whether ch17 L688-691 should note that A's clause (K) presupposes E's premise. The review recommends no text change, since this is already explicit at L10216 and ch03 L195-196 (m3, now note N-302-a). Round-2 update: if R1c is adopted, the A-D1 coupling through O-unify_vac is recorded in item 1 itself, so L688-691 still needs no change. Recommendation: no text change.
