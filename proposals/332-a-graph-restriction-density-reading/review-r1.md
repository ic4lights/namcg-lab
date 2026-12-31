All verification complete. Composing the full review.

---

VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/0

# Gatekeeper review — proposal 332-a-graph-restriction-density-reading, round 1

**Base:** `2de51a3` (HEAD, branch `local/gpu`). **Reviewer:** independent gatekeeper, read-only. No file in the repository was created, modified, staged or committed; my verification script was run from a temporary directory outside the repo (`C:/Users/redgi/AppData/Local/Temp/gk332r1/`).

---

## Verdict

The reproduction pack re-runs green and byte-identical, all cited corpus anchors verify live against current bytes, and my independent re-derivation (different settings: general θ₀ with all six independent entries, general symmetric W rather than diagonal, n=5 rank-1 update, 4×4 symbolic symmetric C₀) confirms every mathematical claim. The headline is a genuine **partial** derivation of reading (S) — the ambient-pairing half is now grounded in exact matrix-theoretic identities rather than supplied as an input — with the interpretive residue accurately named and the conclusion honestly tagged conditional. No blocking, major or minor finding requires revision.

---

## Source reading

**Digest + targeted reads.** `python scripts/make_digest.py --check` → `DIGEST CURRENT` (re-run by me); digest compact, `dirty-chapters: no`, tree-hash matching HEAD. `chapters/`, `bib/`, `namcg-book7.tex`, `scripts/` clean at `2de51a3` (`git status --porcelain` empty for those paths; the only modified tracked files are the pre-existing orchestrator bookkeeping `reports/ledger.md` and `reports/graph/frontier.yaml`). **Confinement confirmed:** the 332 package is exactly three files under `proposals/332-a-graph-restriction-density-reading/`. No protocol-3 trigger fires (no manuscript change, no definition/assumption/scope/status passage altered, not a milestone verdict, digest not stale), so **no full scan performed or claimed**; appH encoding re-measured by me: 1,820,239 B, matching the proposal's figure.

Read IN FULL: `proposal-r1.md` (30,682 B, `bcdeac76b39c5167` — pin confirmed); `verify_332_r1.py` (10,237 B, `4b3a2662d483f590`); `output_verify_332_r1.txt` (3,085 B, `f1c966009d6fd239`) — all three pins exact. 331 ledger record (`reports/ledger.md` L10295-10347), 330 ledger record (L10246-10294), 327 ledger record (L9988-10064), 328 ledger record (L10065 ff., incl. the (L-1)/(L-2) absence claim at L10110-10111); 331 `proposal-r2.md` and `review-r2.md` in full; 330 `proposal-r3.md` Part 5 (L418-470, the `M_e=sqrt(w)` convention at L431 verified exact, F8 at L448) and `review-r3.md` L210-267 (ranked relaxations); 327 `proposal-r4.md` L355-484 (claim rows 1-24); ch17 L695-760; frontier `next_A1_lead` (L178-179); `reports/sme-scout-20261229-1113.md` (exists; its four routes concern Problem B growth / four-point positivity / IKKT selection — none maps onto this target, as the proposal states). Targeted live reads of every cited appH range (below). Labels verified: `ass:dictionary` (ch03 L362), `def:rhoD` (ch06 L176), `app:status`, `sec:ch17-done` (ch17 L711). No duplicate labels (none added). **No unreadable files.**

---

## Claim under review

**Problem A** (`ass:dictionary`), route-(b) sub-problem 1, the induced-density / branch-identification line — the **reading question** (331 review-r2 ranked avenue 1). Quoted verbatim from the problem-ledger appendix, appH L16-17 (live):

> `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.`
> `Completion: PROGRAMME CONDITIONAL.`

*Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.*

**Original target**, ch17 L721-723 (`sec:ch17-done` item 1): "Problem A: Assumption `ass:dictionary` is derived, or the chains of the other items are re-derived without invoking it." Neither achieved; neither claimed. Critical-path set re-read at ch17 L720-752 (items at L721, L724, L728, L732, L738, L740, L743, L747: A, B, C, D1, E, F, G-derived, N); L705 "Problems H, I, and J are optional within their stated scopes." The proposal's restatements are correct line by line.

**The claim:** reading (S) — that the graph-restriction pairing consumes the flat-label-space-induced metric density (D-1), `w = sqrt(1+|grad eta|^2)` — is a *partial derivation* from the matrix theory: the ambient pairing is fixed by three corpus records (the exact Weyl pairing appH L130-131; the Weyl isometry L3589-3591; the flat-density integration by parts L3671), the induced density on the dressed-slice graph follows by the matrix-determinant lemma, and the structural attachment (331 claims 7-8, re-read live) localises "the induced density" to the one-particle-space record. One named interpretive residue remains; the conclusion is tagged **conditional**. Two supporting results: the σ-consistency tension (V4) and the density-free core of the 327 cancellation.

---

## Checks performed

### 1. Pins and reproduction pack (run first, per protocol)

All pins recomputed, every one an exact match (table above). `python -I verify_332_r1.py` from the proposal folder → **exit 0**, `TOTAL: 18 checks, 0 mismatches`, `VERDICT: ALL CHECKS MATCH EXPECTED`, PC1-PC4 each `got=False expected=False` (they fire). **My run is byte-identical to the pinned capture** (3,085 B both, `cmp` clean). Environment matches the pack's declaration: Python 3.11.9, sympy 1.14.0 (re-checked). Shared tooling: `python scripts/payload_kit.py selftest` → `SELFTEST PASS (23 positive controls fired)`, exit 0. `payload_kit cert`, `build_check`, right-margin scan, `citecheck`, `label_index`: **not applicable** — no payload, no spliced file, no manuscript or `bib/` change, no label added, no LaTeX.

### 2. Independent re-derivation (my script, temp dir outside the repo)

`gk332_math.py` — **23 checks, 0 mismatches**, 5 positive controls fire, settings deliberately different from the researcher's pack:

- **K1** `det(I_n + v v^T) = 1 + |v|^2` for general symbolic v, **n=5** (the pack checks only n=3). The V1 identity is dimension-general, as the claim requires.
- **K2** `div(θ₀b) − ½θ₀F = 0` for **general θ₀ (all six independent entries as distinct symbols)** and generic A, G — re-derives corpus appH L3657 beyond the pack's specific (1,2),(3,4) pairing.
- **K3a-d** (D-1): ε¹ coefficient of `w²` exactly 0; ε² coefficient `= |grad(θ₀b)₂|²` (as a function of y, not a placeholder symbol); `d/dε w|₀ = 0`; `d²/dε² w|₀ = S` ⇒ second-order coefficient `S/2`. Matches claims rows 3-4.
- **K4a-c** (D-2): forward `W = +¼θ₀F`, pullback `W = −¼θ₀F`, forward ≠ pullback — the branch separation is sign-independent. Matches row 5 and the 331 M1 qualifier.
- **K5a-f** σ-consistency with a **general symmetric W (full 4×4 symmetric symbolic matrix, not diagonal)**: the first-order change is exactly `2(⟨f₁,Wg₂⟩ − ⟨g₁,Wf₂⟩)`; it is not identically zero in the test functions; **K5d negative control: the formula fails for a non-symmetric W**, so the symmetry hypothesis is load-bearing (the pack's V4a tests only diagonal W and carries no such control — my check adds teeth); a real orthogonal map preserves σ exactly (general n=4); the identity preserves σ. Matches row 6 and corpus appH L2905, L2908.
- **K6** `(W^T C₀ + C₀W)` is symmetric for **every** W once C₀ is symmetric — verified on a 4×4 symbolic symmetric C₀ and generic W (327 row 8 / G3; claim row 10).
- **K7a-b** re-derivation of 327 row 21 / G1 from the model: with `P_e = (1+εW)(1+εΞ)`, `d/dε|₀[P_e^T C_e P_e] = C_p + [C₀,Ξ] + W^T C₀ + C₀W` for general W and antisymmetric Ξ, and `Ξ^T C₀ + C₀Ξ = [C₀,Ξ]`. This confirms the density term depends only on (W, C₀), hence is shared-⇒-cancelling independent of its value — the density-free core (claim row 10).
- **PC1-PC5** injected-error controls all fire (perturbed rank-1 update, wrong div coefficient, wrong square-root factor ½ vs ¼, vacuous σ-change claim, symmetry claim with non-symmetric C₀).

### 3. Citation audit (all verified live against current bytes)

Every appH line the proposal cites exists and carries the quoted content: L16-17 (Problem A label); L129-131 (the pairing sentence `Tr W_Θ(f)W_Θ(g) = (2π)^{-2}|Pf Θ|^{-1} ∫ fg` with `[X̂_μ,X̂_ν]=iΘ_{μν}` at L129-130 — the cited range L130-131 covers it exactly); L134-138 (t Hooft pair — corpus text exists; the proposal marks it not independently verified and not load-bearing, correctly); L2905 (σ preserved by real orthogonal `O_ε`, exact quote); L2908 ("A map that acts on the fields alone, or a symmetric map such as `1+εT_w`, changes σ at first order" — exact); L2909-2913 (covariance identity `dC_ε/dε|₀ + [C₀,Ξ]`, no density term); L3568-3571 (graph over Π of height `−ε(θ₀b)₂`); L3586 (`R_ε = {y : y + εθ₀b(y) ∈ R}`, exact); L3589-3591 (Weyl identification isometry up to `(2π)^{-2}|Pf θ₀|^{-1}`, "so the constant-block symplectic form transports" — exact); L3593-3595 ("the lifted canonical commutators equal the constant-block ones ... up to that tilt and the induced density" — exact, and the basis for "not a ruling-out"); L3596-3597 ("the one-particle space of the lifted algebra is the graph restriction of the constant-block one-particle space with the induced density" — exact); L3653-3658 (Jacobian density of the relabelling orbit-invariant, `div(θ₀b) = ½θ₀F`, `F=dA` — exact); L3663-3664 (centre hypotheses, "graph restriction with the induced density, the symplectic form transported by the Weyl isometry" — exact); L3670-3672 ("The integration by parts of the dressed derivative against the flat density ..." — exact); L3702-3732 (Missing step; route (b) sub-problem 1 is the Presentation-A construction on nonconstant backgrounds — exact). The boundary-entropy/torsion "induced density" at L5329 and L6612 ff. is indeed a different object in Problems B/G and its exclusion is correct. 327 `proposal-r4.md` rows 6, 8, 10, 11, 12, 13, 15, 16, 17, 21, 23 all verified at the cited locations; the 330 `proposal-r3.md` L431 (`M_e=sqrt(w)`) and F8 (L448) citations exact; the 331 review-r2 avenue-1 quote is verbatim; the 331 claims 7-8 re-read live; the frontier `next_A1_lead` is stale exactly as the proposal states ("derive a formula for (D-1) and/or its relation to (D-2)", 328 avenue 1, edge NONE MINTED).

### 4. No-closure, no-label and emergence audit — all clear

- **No closure.** Nothing derives `ass:dictionary`; the named missing step `dC^prep/dε|₀` (327 row 17, "unresolved — the named missing step; not computed") is untouched; (L-1) is honestly described as *partially* addressed (the formula is derived, the corpus still does not record it); (L-2) and N3 remain open; the 328 (L-1)/(L-2) absence claim is carried accurately (I verified the ledger text at L10110-10111, upgrading the proposal's "not independently verified" mark at record level).
- **No status/priority/completion change**; `LABEL-CHANGE-PROPOSED` not applicable. Problem A's labels are restated correctly and unchanged.
- **Emergence preserved:** the ambient structure used is the recorded flat label-space measure; the metric remains emergent; no fundamental non-emergent structure introduced; no `REJECT` trigger.
- **Rule 7:** every number traced (pins, byte counts, 18/0, 1,820,239 B, `¼θ₀F`, `½θ₀F`, `½|grad(θ₀b)₂|²`, line numbers). The one item the proposal marks not independently verified (finite-N t Hooft identity, appH L134-138) I confirmed exists as corpus text and is not load-bearing. No external citations in the package.
- **Milestone: none.** Triggers assessed independently against MILESTONE.md: 1 does not fire (no important remaining *step* derived — the package grounds an interpretive input partially and closes no named missing step; "routine items that are NOT milestones: consistency checks, ... restatements with sharper scope" covers a bounded grounding with a named residue); 2 does not fire (the σ-point explicitly disfavours but does not rule out (D-2)); 3 does not fire (no previously accepted claim found wrong; the 327 row-10 conflation was already localised by the accepted 331 record); 4-5 do not fire. **No `BREAKTHROUGH`** — consistent with the 2026-10-14 directive (a partial, conditional grounding of an input is not a derived critical-path step).
- **Package coherence.** One derivation chain (ambient pairing → induced density → structural attachment), one named residue, one supporting tension, one supporting density-free fact, one pack. Coherent; no separation or consolidation needed. Significance: a consequential foundational grounding of the rank-1 gated edge, correctly bounded as PROGRAMME-CONDITIONAL.

### 5. Crux assessments (as dispatched)

**(a) Genuine derivation, not a re-statement.** 330/331 carried reading (S) as an *input* ("the induced density is the one induced by the recorded ambient flat label-space measure", citing appH L126-133, L3671). The new content here is the characterisation of those anchors as *matrix-theoretic identities that fix* the ambient pairing — the Weyl pairing `Tr W(f)W(g) = (2π)^{-2}|PfΘ|^{-1}∫fg` is an exact equation derived from `[X̂,X̂]=iΘ`, and reading it as "the ambient pairing on label space is the flat Lebesgue pairing up to the constant" is direct, not interpretive; the isometry (L3589-3591) bridges the constant-Θ class to the Darboux label space; the flat-density IBP (L3671) corroborates. The constant is common to both branches and inert for the branch question (correct). The induced-density geometry then follows (V1/K1). So the ambient-measure half of (S) is upgraded from input to datum — a real derivation step, not relabelling. The linking half (reading "with the induced density" as "with the density induced by the ambient pairing") remains interpretive, exactly as the proposal states.

**(b) Residue accurately named; CONDITIONAL honest.** The named residue is the one bounded interpretive step, and the "forced" argument (structural attachment excludes the only other density in the neighbourhood — the relabelling Jacobian is attached to the cut transport; the matrix theory has fixed the ambient measure, so "induced" has a determinate referent) is sound given the accepted 331 localisation. Rows 7-9 are correctly tagged Conditional; rows 1-6, 10 Established (10 within 327's model); row 11 Unresolved; the tally 6+1+3+1 = 11 is arithmetically correct. No step is overclaimed as established.

**(c) σ-consistency correctly used.** V4 is a faithful finite-dimensional model of appH L2908 (S acting on both fields and momenta; for symmetric W the first-order change is `2(⟨f₁,Wg₂⟩−⟨g₁,Wf₂⟩)` — my K5b confirms for general symmetric W, K5d shows the formula fails without symmetry). The (D-2) factor changes σ at first order, the (D-1) factor is the identity at first order (`M_e = sqrt(w) = 1+O(ε²)`), consistent with σ-transport (L3591). Framed as a **tension, not a ruling-out**: the corpus permits the induced density to contribute to the lifted CCR (L3593-3595, verified), and the tension lives with 327's model of the density factor as a standalone symmetric multiplication map (the corpus covariance identity L2909-2912 carries no density term — 330's F8). The special instruction "do not assert (D-2) is ruled out" is honoured.

**(d) Density-free core correctly established.** The cancellation rests only on W being *shared* (327 rows 11-12, 23 — verified: row 11 "unaffected by the symmetry of W"; row 12 "a density that differs ... breaks the cancellation"; row 23 the group-law arithmetic), and `W^T C₀ + C₀W` is symmetric for every W once C₀ is symmetric (row 8/G3; my K6). Both facts are density-branch-independent; the branch assignment affects only the value of W and the vacuity of the anticommutator clause. This is a correctly scoped **partial** realisation of option (b): the full symmetry clause (`W = W^T` as an operator statement, i.e. the density acting as a symmetric multiplication operator) still requires 328's (L-1)/(L-2) and is not discharged — the proposal says so explicitly.

---

## Findings

### Blocking: none. Major: none. Minor: none requiring revision.

### Observations (not findings; no action required)

1. **"Nonzero for W ≠ 0" precision.** The Result section writes the first-order σ-change as `2(⟨f₁,Wg₂⟩−⟨g₁,Wf₂⟩) ≠ 0`. The verified content (V4b; my K5c) is that the change is *not identically zero as a functional of the test functions*; it vanishes on particular pairs (e.g. `f₁=f₂`, `g₁=g₂` with symmetric W). The corpus's own phrasing (appH L2908, "changes σ at first order") is at the same level, and the claim-table row 6 carries no `≠ 0`, so the prose is not more than the record supports; an optional tightening to "generically nonzero" would be marginally more precise. I do not require it.
2. **Citation range compression.** "Π = {y₂ = 0}" is attributed to appH L3568-3571; those lines give the graph over Π and the height `−ε(θ₀b)₂`, while the identification Π = {y₂=0} follows from `J₂` = multiplication by `y₂` (appH L2885) and "the slice is Π, the zero set of J₂" (L2903). Content correct; range a few lines short. Same class as the (H3) compression noted in 331 review-r2 observation 6.
3. **σ-tension framing compression.** "The tension is with 327's model ..., not with the corpus" is a fair shorthand for 330's F8 ("in tension with the corpus's σ-preservation; ... a completeness gap on a consequence already conditional on 327's model"). The substance — tension, disfavours (D-2), does not rule it out — is identical and correctly carried.
4. **"Forced" is the strongest word in the package.** "Reading (S) is the forced reading of the one-particle-space record" is defensible because the exclusions are named and the conclusion is tagged conditional one paragraph later; it is not logical force but force-given-the-established-anchors. The conditional tag on row 8 keeps the record honest; no change required.
5. **My own check-design artifacts, recorded for honesty:** two bugs in my first script (`Matrix == 0` is a structural comparison in sympy and must be `is_zero_matrix`; the colon symbol syntax `sp.symbols('f11:5')` returns an empty tuple) caused two self-inflicted MISMATCH runs before the clean 23/0. Both were my errors, not proposal defects; the conclusions are unchanged.
6. **Carried forward, still true:** the 327 row-10 conflation stays a record-level clarification (no 327 file edited — correct, it is outside the assigned folder); the frontier `next_A1_lead` remains stale relative to the 331/332 resolutions, and the proposal's override to the 331 ranked avenues is documented and correct.

---

## Scope of what is established

**DERIVED: nothing at the level of the matrix-to-modular map.** The package derives no step of `ass:dictionary` and closes no named missing step. It is a partial derivation of an interpretive input's ambient-measure half, plus two supporting structural facts.

**Established (verified by me this round, independently of the pack):**
- The ambient pairing on label space is the flat Lebesgue pairing up to the trace constant — the Weyl pairing (appH L130-131) and Weyl isometry (L3589-3591) are exact/corpus records, corroborated by the flat-density IBP (L3671); the constant is branch-inert.
- The structural attachment: "the induced density" → graph restriction / one-particle space (L3596-3597, L3664); relabelling-Jacobian density → cut transport (L3586, L3653-3658); the boundary-entropy "induced density" (L5329, L6612 ff.) is a different object, correctly excluded.
- `det(I_n + vv^T) = 1+|v|²` (general n); (D-1) `w`: ε¹ coefficient exactly 0, ε² coefficient `½|grad(θ₀b)₂|²`, `W = 0` under the square-root pairing; (D-2): `div(θ₀b) = ½θ₀F` (general θ₀), forward `W = +¼θ₀F`, pullback `W = −¼θ₀F`, separation sign-independent.
- σ-consistency: symmetric multiplication `1+εW` changes σ at first order by `2(⟨f₁,Wg₂⟩−⟨g₁,Wf₂⟩)` (general symmetric W; fails without symmetry); identity and orthogonal maps preserve σ.
- Within 327's model: the cancellation rests only on W shared; `W^T C₀ + C₀W` symmetric for every W once C₀ symmetric; the 327 row-21/G1 first-order split re-derived with general W.

**Conditional (correctly tagged):** reading (S) as the forced reading of the one-particle-space record (row 8) — rests on the established anchors plus the one named interpretive residue (reading "with the induced density" as "with the density induced by the ambient pairing"; not a corpus sentence); the (D-2) σ-tension as a disfavouring, non-ruling-out constraint (row 7); the partial (L-1) address — the formula for (D-1) is derived but not recorded in the corpus (row 9).

**Open / unresolved (unchanged):** the named missing step `dC^prep/dε|₀` (327 row 17); (H1) (`ω_prep` quasi-free, gating); the full discharge of the reading question; (L-1) as a corpus record; (L-2) (real graph basis); N3 (the (D-2) basis/multiplication link); routes (a) and (b) in full.
- **Problem A remains `Status: OPEN`, `Priority: CRITICAL PATH for the matrix-derived label`, `Completion: PROGRAMME CONDITIONAL`.** Spacetime and the metric remain emergent.

**Avenues that could still favour the infrared / full-GR derivation, ranked** (I rank; I do not originate):
1. **Full discharge of the reading question** — the residual interpretive linking. 332 grounded the ambient-pairing half; what remains is a derivation that the graph-restriction pairing *is* the ambient-restriction pairing without interpretation, or a corpus record of the one-particle-space pairing. This is the upstream gate; a within-core route (the fundamentality agent's scope/redaction work, or a future manuscript record through the normal pipeline) is the only mechanism I can see that relaxes it — I note this without originating it.
2. **The named missing step `dC^prep/dε|₀`** (327 row 17) — where derivation-grade data would land; untouched by 332 and now the clearest positive-aimed target on the chain-4 queue.
3. **(L-2) a real graph basis / weaker real structure** (328 avenue 3).
4. **The density factor from the covariance side** (328 avenue 2), correctly gated on item 1.
5. **Record the Darboux-class reality conventions** (328 avenue 4) — documentation, lowest impact, cheapest.

(331's former rank 2, "a formula for (D-1) itself", is now partially addressed by 332 and merges into the residual of item 1.)

---

## Recommended disposition

**Accept the package as recorded; do not integrate. Disposition: by-slug ledger record consuming no ordinal** — the same disposition as 327/328/330/331; the disposition (integrate vs record by slug) is the orchestrator's after this verdict. **The next free ledger ordinal 234 stays free.**

- **No manuscript payload is proposed or warranted**, and none should be created: the headline is conditional on one named interpretive residue that is not a corpus sentence, and the route-(b)/Missing-step neighbourhood (appH L3557-3732) is scope-sensitive. The proposal's own default is correct.
- A by-slug record should carry verbatim: the conditional tag on reading (S) with the named residue; the σ-tension as disfavouring but not ruling out (D-2), with the L3593-3595 permission; the (D-2) sign as a convention (forward `+`, pullback `−`); the density-free core scoped to the cancellation and general-form symmetry with the full symmetry clause still requiring (L-1)/(L-2); and "Problem A remains Status: OPEN / Priority: CRITICAL PATH for the matrix-derived label / Completion: PROGRAMME CONDITIONAL".
- This ACCEPT is a review verdict, not merge approval. Only the author merges; nothing here is spliced.

---

## Corrected snippet

**None required.** No blocking, major or minor finding; the smallest accurate record is already in place. The observations above are precision notes I explicitly do not require (adding "generically" to the σ-change prose would be a further edit beyond what any finding asks for, mirroring the corpus's own phrasing).

---

*Review performed read-only. No file in the repository was created, modified, staged or committed; `chapters/`, `bib/`, `namcg-book7.tex`, `scripts/`, `reports/` and every proposal file are untouched. My verification script (`gk332_math.py`) was run from `C:/Users/redgi/AppData/Local/Temp/gk332r1/` outside the repository. The only deliverable is this review text.*