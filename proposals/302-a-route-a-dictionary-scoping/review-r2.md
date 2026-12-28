VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M5 | FLAGS: AUTHOR-DECISION, RESEARCHER-DECISION | PROGRESS: improving | OPEN: 0/3

## Verdict
Round 2 fixes M1–M3 and most of M4, and Result 7 is correct as a fixed-frame statement. Three major scoping defects in the new R1c / O-unify_vac content must be fixed before A-302-1 goes to the author:
- R1c does not say which identifications of Φ's tangent index with the coordinate labels are allowed. Without that, O-unify_vac can become a renaming.
- Result 7's class depends on the choice of Lorentz frame of the matrix labels.
- The book's representative vacuum fails O-unify_vac, so "D/F consumption untouched" is overstated.

## Source reading
**Digest + targeted reads. The r1 full scan is cited as current.**
- **Re-hash.** I re-hashed all 30 `chapters/**/*.tex` files against `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk302\manifest-sha1.txt`: 30/30 match and 0 changed. appH is still `e23308cfbee821b4166329eeada55eaffda6d512`. The r1 full scan (29 files carried forward from gk298, plus the fresh appH delta) therefore still holds.
- **Working tree.** It is clean. The author committed the folder and the pipeline files in `4b77cca` (17:02). `git diff HEAD` is empty.
- **Read fresh this round:**
  - ch03 L68–97, L184–289, L334–368 (eq:Smatrix L143–155);
  - ch04 L70–177 (Repair II, eq:vev-is-frame, def:composite-metric, ass:nondeg);
  - ch17 L684–739;
  - appH L154, L1360, L6712, L8814–8820, L8979–9000, L10213, L10216.
- No file was unreadable.

## Claim under review
Round 2 makes three claims:
- The rescoped Results 1–6.
- **R1c.** With g^(0) := G_ρ(Θ̄), a constant scaffold, clause (K) holds by construction up to a sign s. R1c is consistent with ass:aux-metric and ch03 L75–77, and moves the sign content into O-unify_vac (coupling A to D1).
- **Result 7.** ḡ = c·G_ρ(Θ̄) iff Θ̄/√|Pf| is a δ-orthogonal complex structure with the time row aligned; then c = 1 and the η-time label is spacelike.

**Target.** ch17 L721–723: "Assumption dictionary is derived, or the chains of the other items are re-derived without invoking it. Renaming the same map does not meet this item."

**Current labels:**
- Problem A (appH L16–17): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- Problem E: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label."
- D1 is touched via ch17 L732–737 ("The locked frame and its non-degeneracy on the claimed domain are derived, not assumed").

## Checks performed
**Reproduction pack.**
- `verify_302_r2.py` gives ALL PASS (V1 True, V2 300/300 zeros of which 300 are δ-orthogonal, V3 0/500, V4 True).
- `verify_302.py` still gives ALL PASS.
- There is no payload, so payload_kit, cert, build and citecheck are not applicable.

**Result 7, re-derived by hand.**
- ρK = UᵀηU and det U = 1.
- ḡ = ēᵀηē = 1 − 2mmᵀ with ēᵀē = 1, which is an involution.
- Taking determinants gives c = 1.
- Then UᵀU = 1 + 2uuᵀ − 2mmᵀ, with u = Uᵀe₀.
- The eigenvalue 1 has multiplicity ≥ 2, and spec(−U²) = {a², a², b², b²} with ab = 1. This forces UᵀU = 1, and then m = ±u.
- u is a unit vector and u ⊥ e₀, so ḡ(e₀,e₀) = 1. The η-time label is therefore ḡ-spacelike.
- U² = −1 kills the SD·ASD cross term, so U is ± a unit SD or ASD form.
- The proof is correct. It agrees with appH L8820 at fixed scale, and with L10216(iii) ("g^(0)-time direction strictly spacelike for K").

**My own checks** (`C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk302r2.py`, seed 9119):
- **(A)** det(UᵀU) = 1 for 300 random Θ at scales 10⁻² to 10².
- **Teeth:**
  - A complex structure with a perturbed time row fails.
  - The representative vacuum ē = 1 (m = e₀) fails for a complex-structure Θ̄, because u·e₀ = 0.
- **(B)** A complex structure boosted by a random SO(3,1) element is no longer δ-orthogonal. Its invariants stay B²−E² = 0 and E·B = 1, and G_ρ transforms covariantly. Result 7's class is therefore frame-dependent.
- **(C)** 40/40 generic Θ with |B| = |E| and E·B ≠ 0 are boosted into the δ-complex-structure class by least squares.
- **(D)** Control: 20/20 Θ with B² ≠ E² never reach it.

**Covariant reduction.**
- Within η-orthonormal frames of the matrix labels, the Θ̄-side of O-unify_vac is exactly the single invariant condition Θ̄_{μν}Θ̄^{μν} = 0, equivalently η_{μν}K^{μν} = 2(|B|²−|E|²) = 0, with Pf = E·B ≠ 0.
- Proof: a non-null field has a frame with E ∥ B, and there δ-(A)SD means E = ±B, i.e. |E| = |B|.
- Under unrestricted GL(4) identifications O-unify_vac is always satisfiable. Write G_ρ = MᵀηM by Sylvester, take ē = M and h = MᵀM.

**The task's questions:**
- **R1c against ass:aux-metric and ch03 L75–77.** Content is preserved: the scaffold is constant, flat and not varied, and g is not identified with g^(0). The scaffold sentence must still be restated (m1).
- **L10216 "overturns".** This applies only to R1′ for the eq:g-from-e part. The D/F-consumption part applies to R1c in reduced form (N3).
- **L8820.** The handling is correct: the embedding reading is excluded, and the ω̂² = −1 class is recovered up to scale. L8820's own class has the same fixed-frame scope (N2).
- **O-unify in ch17 item 1.** It is present in R1c's exact core changes (A-302-1).
- **"(K) true by construction up to sign s".** Stated explicitly (§3(ii), A-302-1).
- **Renaming or closure by scope.** R1c is neither, but only with the N1 guard. R1c plus the sign s plus a derived O-unify_vac reproduces the physical content of (K): positive energy for the vacuum emergent metric's time cone. Without the guard it is renaming.

**T1 rescope.** Correct. appH L166 puts the rank-4 point outside L349's commutative-condensate premise, so T1 cannot discharge (K).

**T1(0).** eq:Smatrix (L146–148) has only the plain contraction with a fixed coefficient −1/(4g²_YM). The sign s is therefore a fixed, computable datum, consistent with L10216(i). I did not compute it.

**Stale-list passages** (the researcher had not re-read these):
- appH L154 and L1360 (O(3,1) rotations, time on E₂/E₃) and L8979–9000 (η_ab Lorentzian windows) use the matrix-index η, which R1c retains. They are unaffected under R1c and are R2-downstream only.
- L10213's "g^(0) = η" reads correctly in labels adapted to G_ρ(Θ̄).

**Earlier findings.**
- M1 fixed (wording restructured, not byte-verbatim, but content identical; see m2).
- M2 fixed (L70, L281).
- M3 fixed (L30, L94).
- M4 (a) fixed (constant scaffold); (b) partially fixed, with the residual in N3; (c) fixed; (d) fixed but missing its guard, see N1.
- m1–m9 fixed. The index lowering at L58 checks: iΘ^{μν}∂_ν becomes iΘ_{μν}∂^ν.

**git.** The package changed nothing outside its folder. Chapters match the pins.

## Findings
**N1 (major). Anti-renaming guard missing from R1c's exact core changes.**
- **Location:** A-302-1 R1c; §3(ii-c) "O-unify_vac"; "Remaining open step" R1c.
- **Finding.** The content of O-unify_vac depends on which identifications of Φ's tangent index (the δ of Φ†Φ, eq:vev-is-frame "after the internal and tangent bases have been identified") with the coordinate labels are allowed:
  - Under GL(4) it is always satisfiable, i.e. a renaming under ch17 L723.
  - Under η-orthonormal frames of the matrix labels it is one invariant condition plus an alignment.
  - Under one fixed frame it is Result 7.
- §3(ii) concedes that a chosen identification is a renaming, but the item-1 text does not exclude it.
- Neither eq:Smicro nor eq:V contains Θ̄, so no current core equation couples ē to Θ̄. The alignment can only be derived after (Φ) or another coupling exists, but the R1c order puts O-unify_vac (step 2) before (Φ) (step 3).
- **Reason.** Without the guard, R1c is closure by scope (CLAUDE rule 3).
- **Required action.**
  - Add to R1c's exact core changes the admissible identification class (matrix labels up to O(3,1)).
  - Add to the item-1 text: "an identification chosen so that O-unify_vac holds does not meet this item".
  - Record that deriving the alignment presupposes a core coupling of ē to Θ̄ (none at present; (Φ) is the candidate), and reorder or annotate the R1c steps accordingly.

**N2 (major). Result 7 is stated as frame-invariant but is frame-dependent.**
- **Location:** Result 7 (L104–109), first-line "Round 2 addition", §3(ii-c), A-302-1.
- **Finding.** The iff holds in one fixed Lorentz frame of the matrix labels. A boosted complex structure is not δ-orthogonal (check B). Modulo the O(3,1) label symmetry that appH L154 itself uses, the Θ̄-condition is Θ̄_{μν}Θ̄^{μν} = 0 (checks C and D).
- "Coincides with the Euclidean matching class of Result 5" is likewise a fixed-frame statement. appH L8820's class has the same scope; that is not a prior-claim error, since it is stated in a fixed frame.
- **Required action.** Scope Result 7 to a fixed identification frame, and add the covariant corollary with its proof (an E ∥ B frame exists for a non-null field) and a script check. Restate O-unify_vac's Θ̄-side covariantly in A-302-1.

**N3 (major). The representative vacuum fails O-unify_vac.**
- **Location:** §3(ii-c) "ch03 L75–77" bullet, which treats L6712 as "of the kind"; the L10216 engagement ("leaves every D/F consumption … untouched"; "describes … R1′"); the compatibility table "D/F consumption … preserved"; the stale list.
- **Finding.** By Result 7, the representative vacuum ⟨Φ⟩ = vδ (ch03 L251–262, "used throughout the book") has m = e₀ ⊥ u. In matrix labels it therefore fails O-unify_vac for every Θ̄ (my teeth check). appH L6712 ("coincidence exactly η at ⟨e⟩ = 1") then gives ḡ = η ≠ G_ρ(Θ̄).
- The D/F computations carry over only after the representative vacuum is restated in labels adapted to G_ρ(Θ̄). By covariance of constant-scaffold Presentation-B computations they do carry over, but this is a change.
- **Required action.**
  - Add ch03 L251–262 (eq:VEV) and appH L6712 to the R1c stale list.
  - Replace "applies to R1′ only" with: "for R1c it reduces to restating the representative vacuum in labels adapted to G_ρ(Θ̄); eq:g-from-e is kept as a definition".

**m1 (minor). The scaffold sentence: "verbatim" vs "changed".**
- §3(ii-c) says ass:aux-metric "holds verbatim", while the scaffold sentence is also listed as an exact change.
- Fix: "content preserved; the sentence g^(0) = η is restated as g^(0) = G_ρ(Θ̄), equal to η in adapted labels".

**m2 (minor). The M1 sentence is now incomplete.**
- With R1c it should read "coupling A to E, F or D1". Amend the sentence itself instead of keeping a note, and drop "verbatim" in the change table.

**m3 (minor). The "not verified" stale-list entries can be closed.**
- Replace "Possibly affected, not verified" with the result above: appH L154, L1360 and L8979–9000 are unaffected under R1c (R2-downstream); L10213 is unaffected in content.

**m4 (minor). The verification script lacks teeth for the new claims.**
- `verify_302_r2.py` has no control for a misaligned time row, ē = 1, or a boosted complex structure. V3 tests only an eigenvalue pattern.
- Add these controls.

**m5 (minor). Result 7's hypothesis wording conflicts with ch03 L196–197.**
- "internal, tangent and coordinate indices identified … matrix labels" conflicts with ch03 L196–197 (the matrix index is not Φ's internal index).
- Result 7 uses only the identification of Φ's tangent index with the coordinate labels. Rephrase.

**m6 (minor). The R1c caveat omits that s is decisive.**
- An overall sign opposite to eq:Smicro cannot be absorbed while keeping (−,+,+,+). A wrong s therefore excludes R1c at tree level. Say so in the R1c caveat.

## Scope of what is established
**Proved (exact):**
- Results 3–6 as rescoped in r1.
- Result 7 in a fixed identification frame.
- **Gatekeeper-verified corollaries:**
  - modulo O(3,1), the condition is Θ̄_{μν}Θ̄^{μν} = 0 with Pf ≠ 0;
  - under GL(4) identifications it is vacuous;
  - the representative vacuum ē = δ fails it in matrix labels.

**Classification.** Everything is a bounded no-go or a conditional/structural sharpening, PROGRAMME-CONDITIONAL; nothing is DERIVED.
- A stays "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- E and D1 stay OPEN / CRITICAL PATH.
- No label change. Not a breakthrough. M5 is the operative trigger.

**Open avenues after the no-go, ranked:**
1. **T1(0):** the sign s, decision-neutral. It is decisive for R1c.
2. **R1c with the N1 guard:** O-unify_vac's Θ̄-condition Θ̄_{μν}Θ̄^{μν} = 0 (stationarity does not select it, since every constant Θ̄ solves the equations), plus an alignment that needs (Φ).
3. **T1:** the operator metric off the constant block (F's ass:emergent-op), and the energy sign.
4. D > 4 fibre averages (`Steinacker2018BB`, L7977).
5. Loop-induced or non-quadratic transfers.
6. Plain/dagger mixed-sign realizations.
7. R2.

**Ranking.** R1c > R0 > R2 > R1′ is defensible only conditionally: R1c ranks above R0 only if T1(0) gives the correct s and the N1 guard is adopted. R1′ last is correct.

## Recommended disposition
Revise in round 3: text-only, no payload. Fix N1–N3 and m1–m6. Then forward A-302-1/2/3 to the author as M5. Nothing is to be integrated.

**RESEARCHER-DECISION.** Dispatch T1(0) now so that its result accompanies A-302-1. Options:
- (i) T1(0) now, then T1 (recommended);
- (ii) T1(0) only;
- (iii) wait for A-302-1.

## Author decisions (as they should go to the author after round 3)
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

## Corrected snippet
These are for the proposal text only; no new physics is involved, and each restates verified content.
- **Result 7 scope:** "In a fixed identification frame of the matrix labels, ḡ = cG_ρ(Θ̄) (c > 0) iff U is a δ-orthogonal complex structure and ē⁰ = ±Uᵀe₀. Modulo the O(3,1) label symmetry, the condition on Θ̄ is Θ̄_{μν}Θ̄^{μν} = 0, i.e. η_{μν}K^{μν} = 0, with Pf Θ̄ ≠ 0. Under unrestricted GL(4) identifications it is always satisfiable."
- **L10216 engagement:** "Under R1c, eq:g-from-e is kept as a definition. The recorded D/F consumption at ⟨e⟩ = 𝕀 carries over after the representative vacuum eq:VEV is restated in labels adapted to G_ρ(Θ̄); in matrix labels that vacuum fails O-unify_vac for every Θ̄."
