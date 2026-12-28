VERDICT: ACCEPT | MILESTONE: M5 | FLAGS: AUTHOR-DECISION | PROGRESS: improving | OPEN: 0/0

## Verdict
All of review-r2's findings (N1–N3, m1–m6) are fixed and both corrected snippets appear verbatim. Results 7c and 8 and the new N1 negative result check out, as does the clarifying sentence after the L10216 snippet. Nothing more is needed in the proposal before A-302-1/2/3 go to the author as M5. A few precision points are left for a later payload round (n1–n4); I have folded them into the forwarded text below.

## Source reading
**Digest + targeted reads. The r1 full scan is cited as current.**
- **Re-hash.** I re-hashed all 30 `chapters/**/*.tex` files against `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk302\manifest-sha1.txt`: 30/30 match, none changed. So the 3(c) full scan done for this STRUCTURAL package in r1, and carried in r2, is still current.
- **Working tree.** `git diff HEAD` is empty. The only untracked files are proposal-r3.md, review-r2.md and verify_302_r3.py.
- **Read fresh this round:**
  - ch03 L84–96, L140–158, L190–200, L215–270 (eq:Smicro, eq:V, eq:vacuum-manifold, eq:VEV, ass:frame-lock) and L350–368;
  - ch04 L84–100 and L150–170;
  - ch17 L718–737;
  - appH L154, L1360, L6712, L10213 and L10216.
- No file was unreadable.

## Claim under review
**Round-3 claims:**
- Result 7, scoped to a fixed identification frame.
- Result 7c, the covariant corollary:
  - (a) the null class Θ̄_{μν}Θ̄^{μν} = 0 with Pf ≠ 0;
  - (b) the alignment;
  - (c) GL(4) vacuity.
- Result 8: the representative vacuum fails O-unify_vac in matrix labels.
- The N1 negative: no core coupling ties ē to Θ̄.
- The N1 guard and the reordered R1c steps.

**Original target.** ch17 L721–723: "Assumption dictionary is derived, or the chains of the other items are re-derived without invoking it. Renaming the same map does not meet this item."

**Current labels:**
- Problem A: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- E: OPEN, CRITICAL PATH for the matrix-derived label.
- D1: ch17 item 4, "The locked frame and its non-degeneracy on the claimed domain are derived, not assumed".

## Checks performed
**Reproduction pack:**
- The SHA-1 of `verify_302_r3.py` is `90035cd58d2533c2aafc20e6682c299a6dc994c5`, matching the pack.
- I ran it with `-W error::RuntimeWarning` on seeds 303, 9119, 41 and my own seed 777. All four give ALL PASS.
- Minimum residuals match the pack: T1 0.0221 / 0.0291 / 0.0231 / 0.0471, T2 0.717 / 0.743 / 0.722 / 0.724, T5 0.512 / 1.61 / 0.624 / 0.715.
- There is no payload, so payload_kit, cert, build and citecheck do not apply.

**Do the tests have teeth?** Yes:
- T1 (misaligned time row), T2 (ē = 1) and T3 (boosted complex structure) are real negatives that fail for the stated reason.
- T4 checks both directions: 100/100 fail in the original frame and pass after the explicit boost.
- T5 is a control on the invariant. It is numerical support for the invariance argument, not a proof.
- T6 shows the vacuity directly.
- GUARD shows that each predicate returns both outcomes.
- **Gap.** T7 does not check det M = +1 or that the matrix contraction transforms. My check T7′ covers both.

**Verbatim snippets.** Proposal L68 and L221 match my r2 snippets character for character.

**Result 7c, re-derived:**
- **Covariance.** For Λ ∈ O(3,1), K(ΛΘ̄Λᵀ) = ΛKΛᵀ and |Pf| is preserved, so G_ρ → Λ^{-T}G_ρΛ^{-1}. Correct.
- **(a) ⇒.** If U is antisymmetric and orthogonal then U² = −1, so U is a unit SD or ASD bivector and E′ = ±B′. The invariant is then zero.
- **(a) ⇐.** Pf = E·B ≠ 0 means the bivector is non-null. The standard canonical form gives a frame with E ∥ B (the invariant timelike/spacelike eigenplanes of Θ̄η). The null invariant then forces β = ±α. Correct.
- **(c).** By Sylvester, MᵀηM = G_ρ, and e = M gives ḡ = G_ρ. Correct.

**Result 8, re-derived.** In matrix labels ē = 1 gives ḡ = η. η = cG_ρ would need K ∝ η, which L10216(ii) excludes. My check R8 also shows it fails for every O(3,1) identification Λ, since ΛᵀηΛ = η. The representative vacuum therefore fails O-unify_vac in the whole admissible class, not only in matrix labels.

**N1 negative, checked against the source.** I compared it with eq:Smicro (ch03 L224–231) and eq:V (L240–244). Neither contains Θ̄, so under R1c Θ̄ enters only through g^(0):
- |det G_ρ| = ρ⁴|det K| = ρ⁴Pf⁴ = 1.
- V does not depend on g^(0).
- The kinetic term vanishes on constant Φ **with A_μ = 0 (pure gauge)**. With a constant non-pure-gauge A it does depend on g^(0): my check gives −134.3 vs −161.2.
- The conclusion holds in the class of appH L10213 (A_μ = 0). It also follows more robustly by symmetry: eq:Smicro is invariant under Φ → UΦW (U(N) on I, U(4) on A), and these act on indices disjoint from the μ that g^(0) contracts. The vacuum manifold is a single orbit, M = vU (appH L10213), so it is Θ̄-degenerate.

**Clarifying sentence (task item 2).** I checked that:
- M ∈ SO(4) with Mᵀe₀ = u gives MᵀηM = 1 − 2uuᵀ = G_ρ and M ∉ O(3,1) (T7′, with det M = +1 attainable).
- My check P: under any passive coordinate change, the O-unify_vac residual transforms covariantly (G_ρ carries density weight through ρ = 1/|Pf|, which drops out for |det M| = 1). A passive change therefore cannot create O-unify_vac.

**Item 3 (N1 negative), item 4 (Result 7c), item 5 (Result 8):** verified as above.

**Item 6, reordered R1c steps.** The steps are now s → core ē–Θ̄ coupling → O-unify_vac (3a null class, 3b alignment) → restatement → (M) → (C). The guard sentence "an identification chosen so that this holds does not meet item 1" is in A-302-1 and in §3(ii-c). The admissible class "matrix labels up to O(3,1)" is in both.

**Item 8, m3.** Proposal L289–291 matches my r2 reading. It is correctly attributed to me and not claimed as the researcher's own reading.

**Item 9.** A-302-1/2/3 at L417–446 match my r2 framing in substance. The T1(0) RESEARCHER-DECISION with options (i)–(iii) is recorded at L369–374.

**Status of earlier findings.** All are closed:
- N1 is closed: admissible class, guard sentence, coupling negative, and reordering.
- N2 is closed: fixed-frame scope and 7c.
- N3 is closed: eq:VEV and L6712 are in the stale list, the "carries over after restatement" wording is used, and the table is fixed.
- m1–m6 are closed: m4 by T1–T7 and GUARD; m6 at L363.

## Findings
**Blocking or major: none.**

The four points below do not change any result. They are for the payload round and I have already put them into the forwarded text.

**n1 (note). The clarifying sentence does not reopen N1, but it needs two qualifiers when it reaches manuscript text.**
- **Why it does not reopen N1.** O-unify_vac is a tensor/density equation. A unimodular passive change moves ḡ and G_ρ together, so the restatement cannot produce O-unify_vac.
- **Qualifier (a).** The change must be unimodular, as SO(4) is; otherwise G_ρ has to be treated as a density.
- **Qualifier (b).** In adapted labels the eq:Smatrix contraction becomes MηMᵀ ≠ η. The admissible class must therefore be defined invariantly, as the frames in which the eq:Smatrix contraction is η, up to O(3,1).
- **Additional point.** Relative to matrix labels, "eq:VEV restated in adapted labels" picks out a different vacuum point (time row u, not e₀). It is a substantive change and is legitimate only once that point has been derived. The proposal says this at L226 and in step 4. The A-302-1 bullet should say it too.

**n2 (note). Guard coverage of the internal index.**
- An internal O(4) rotation of the vacuum point, or equivalently of the internal↔frame identification in eq:vev-is-frame, aligns the time row for any Θ̄ in the complex-structure frame (my check I).
- The text "time row aligned, in a derived and not chosen manner" already excludes this. The forwarded text now also says that the guard covers both identifications of eq:vev-is-frame and the choice of vacuum point.

**n3 (note).** The N1 negative should say "constant Φ with A_μ = 0 (pure gauge)". The U(N)×U(4) symmetry argument is the cleaner proof.

**n4 (note).** T7 should assert det M > 0 to match the "SO(4)" wording. This is cosmetic.

## Scope of what is established
**Proved (exact):**
- Results 3–6 as rescoped.
- Result 7 in a fixed identification frame.
- Result 7c (a)–(c).
- Result 8, which in fact holds in the whole O(3,1) admissible class.
- The N1 negative in the class A_μ = 0 with eq:Smicro and eq:V only.

**Classification.** These are bounded no-go and structural sharpenings, PROGRAMME-CONDITIONAL; nothing is DERIVED.
- A stays "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- E and D1 stay OPEN / CRITICAL PATH.
- There is no label change and this is not a breakthrough.

**Hypothesis class of the N1 negative.** Presentation-B tree level, eq:Smicro + eq:V, A_μ = 0, constant Θ̄ entering only via g^(0). Relaxations that could still help, ranked:
1. T1(0): the sign s, which is decisive for R1c.
2. A core coupling between I (the frame/η index) and the matrix labels. This means breaking the U(N)×U(4)/μ separation; (Φ) is the candidate, subject to the shift symmetry at appH L7700.
3. A selection mechanism for the null class Θ̄_{μν}Θ̄^{μν} = 0. Stationarity does not select it.
4. T1 proper (the operator metric off the constant block).
5. D > 4 fibre averages.
6. Loop or non-quadratic transfers.
7. Mixed plain/dagger signs.
8. R2.

## Recommended disposition
Do not integrate anything (there is no payload). Forward A-302-1/2/3 to the author as M5 with the text below. Carry n1–n4 into any later payload round.

**T1(0) recommendation.** Option (i): dispatch T1(0) now, then T1. T1(0) is decision-neutral and does not depend on A-302-1. Its result, the sign s of the plain eq:Smatrix contraction with coefficient −1/(4g²_YM) relative to eq:Smicro, decides whether R1c is available at all. The author should have it when ruling on A-302-1.

## Author decisions (final text to forward)
**A-302-1. Choose the matching clause of ass:dictionary (ch03 L358–361).** Default until ruled: R0.

**R1c (constant-Θ̄ scaffold).** Set g^(0) := G_ρ(Θ̄) = (ρK(Θ̄))⁻¹ on a constant condensate.
- It is fixed, flat, matrix-built and not varied.
- It equals η in unimodular labels adapted to it.
- (K) then holds at tree level by construction, up to the fixed sign s of eq:Smatrix. T1(0) is pending; a wrong s excludes R1c.

Item 1 gains O-unify_vac: the vacuum composite metric of eq:g-from-e, at a derived locked vacuum point, agrees with G_ρ(Θ̄), including its time cone.
- **Admissible identification.** Φ's tangent index is identified with the matrix labels, meaning frames in which the eq:Smatrix contraction is η, up to O(3,1).
- **Equivalent content:**
  - Θ̄_{μν}Θ̄^{μν} = 0 with Pf Θ̄ ≠ 0;
  - the locked vacuum's time row is aligned.
- **Both must be derived.** An identification (tangent↔coordinate or internal↔frame), or a choice of vacuum point, made so that O-unify_vac holds does not meet item 1.

**Known obstruction.** No current core equation couples the vacuum point to Θ̄ (the vacuum manifold is Θ̄-degenerate at tree level), so the alignment needs a new core coupling; (Φ) is the candidate.

**Exact core changes:**
- the ass:dictionary matching sentence;
- the ass:aux-metric scaffold sentence;
- ch17 item 1;
- ch03 L362 and appH L10216, rescoped to g^(0) = η in matrix labels;
- eq:VEV and appH L6712: in matrix labels they fail O-unify_vac for every Θ̄. They are restated in adapted labels only after O-unify_vac is derived. This is a passive unimodular change, under which the matrix contraction becomes MηMᵀ.

R1c couples A to D1.

**R2.** Use the δ_IJ contraction in def:matrix-coords-ext and eq:Smatrix, and delete the ch03 L195–196 retention clause. ass:lorentzian is unchanged; the sign content moves to E.

**R0.** Keep the core, and record clause (K) as negated in the stated class. A proceeds by route (b).

R1c and R2 change what item 1 requires, or move content between A, E and D1. That is author-level. The researcher's recommendation, which I consider defensible only conditionally, is R1c with the guard, provided T1(0) returns the correct s. Otherwise R0.

**A-302-2.** Whether to add (Φ) to route (a) in the appH Missing step (L3062–3065). Under R1c, (Φ) also gates the O-unify_vac alignment.

**A-302-3.** Whether to add an A–E dependency note at ch17 L688–691. Recommendation: no text change (N-302-a).

## Corrected snippet
None required for the proposal. The qualifiers from n1–n3 are already in the forwarded A-302-1 text above. They add no physics; each restates something verified here.

Files referenced:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\302-a-route-a-dictionary-scoping\proposal-r3.md
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\302-a-route-a-dictionary-scoping\verify_302_r3.py
- C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk302r3.py (my independent checks P, T7′, R8, I, N1)
