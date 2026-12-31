I have completed all verification. The heavy brute-force determinant task is redundant (my light check establishes the same identity exactly via the matrix-determinant lemma, and the researcher's pack confirms C1/C2 with an actual 4×4 determinant at a fixed θ₀), so I will not wait on it. Here is my full review.

---

VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/0

# Gatekeeper review — proposal 331-a-density-branch-identification, round 1 (item 331)

**Base:** `2de51a3` (HEAD, branch `local/gpu`). **Reviewer:** independent gatekeeper, read-only. No file in the repository was created, modified, staged or committed; my verification scripts were run from a temporary directory outside the repo (`C:/Users/redgi/AppData/Local/Temp/gk331/`).

---

## Verdict

The branch assignment to (D-1), the vacuity conclusion, and every symbolic identity are sound and independently re-derived by me under a *different* θ₀ and profiles; the proposal is honestly scoped (conditional, no closure, no label change), but two statements drop qualifiers that the 330 record it explicitly inherits from carries as standing caveats, so it merits acceptance once those two minor record-accuracy corrections are applied.

---

## Source reading

**Digest + targeted reads.** No full scan performed and none claimed; no protocol-3 trigger fires (see Scan debt).

- `python scripts/make_digest.py --check` prints `DIGEST CURRENT` (re-run by me). `chapters/`, `bib/`, `namcg-book7.tex`, `scripts/` are **clean at `2de51a3`** (`git status --short` empty for those paths). The tree is dirty only in `reports/ledger.md` (+307, the 327/328/329/330 by-slug records) and `reports/graph/frontier.yaml` (pathfinder advisory bookkeeping) — both pre-existing orchestrator bookkeeping, **no 331 content in either diff** (the only `331` hits in the ledger diff are the 330 record's "next proposal ID 331" counter line). **Confinement confirmed:** the 331 package is exactly four files, all under `proposals/331-a-density-branch-identification/`.
- appH encoding re-measured by me: 1,820,239 B, 10,981 CR, 10,981 CRLF, 0 bare LF, 10,982 `b"\n"`-split elements — LF line = CRLF line, matching the 330 review's convention.
- Read IN FULL this round: `proposal-r1.md`; `verify_331_r1.py`; `output_verify_331_r1.txt`; `scratch_derive_331.py`; `330-a-d1-induced-density-formula/review-r3.md`; `330 proposal-r3.md` L420-468; `327 proposal-r4.md` L368-397 (claim table rows 1-24), L460-489, L534-568 (hypothesis block + DRAFT); `328 proposal-r3.md` L685-706; ledger records 327 (L9988-10064), 328 (L10065-10245, incl. the (L-1)/(L-2) lines L10110-10111), 330 (L10246-10294); appH L1-30 (Problem A ledger label), L2895-2915 (covariance identity + F8 caveat), L3555-3704 (Presentation-A Darboux lift + orbit covariance + centre); ch17 L686-755 (criterion + critical-path set); frontier `next_A1_lead` record.
- **No unreadable files.** Every line citation below is LF-verified against live bytes.

---

## Claim under review

**Problem A** (`ass:dictionary`), route-(b) sub-problem 1, the (D-1)/(D-2) density **branch identification** — which density object the 327 sub-lemma's density factor `W` is.

Quoted verbatim from the problem-ledger appendix, appH L16-17 (live):
> `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.`
> `Completion: PROGRAMME CONDITIONAL.`

*Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.*

**Original target**, ch17 L721-723 (`sec:ch17-done` item 1): "Problem~A: Assumption~\ref{ass:dictionary} is derived, or the chains of the other items are re-derived without invoking it." **Not achieved; not claimed.**

**Edge attacked:** frontier `next_A1_lead` (`chain: 4, problem: A, rank: 2`, `edge: "NONE MINTED - named lead, not an edge id"`, src quoting 328 review-r3 L100 avenue 1: "Derive a formula for (D-1) and/or its relation to (D-2) ... resolving it either supplies the missing data or shows the clause is vacuous-at-order"). The proposal addresses the "relation to (D-2) / conflation-resolution / vacuous-at-order" half; it does **not** derive a formula for (D-1) (that is the rank-2 reading question, still open). Verified.

**Proposal headline:** the branch question resolves in favour of the graph-restriction density (D-1), so under the square-root pairing convention `W = d/dε|₀ √w = 0` and the 327 symmetry clause is vacuous at first order; the 327 row-10 conflation is localised; the (D-2) obstruction is the absent basis/multiplication link (N3). Classified **conditional** on reading (S) + the structural attachment. No manuscript change, no payload, no label change.

---

## Checks performed

### 1. Reproduction pack (run first, per protocol)

- Pins recomputed by me, **both exact matches**: `verify_331_r1.py` 6,262 B sha256(16) `5378c3b1ff1969da`; `output_verify_331_r1.txt` 2,158 B sha256(16) `1ae1229d3748778f`. (`scratch_derive_331.py` 3,126 B `7791e7f0793b9f50`; `proposal-r1.md` 19,971 B `b3e9ebada38a1414`.)
- `python -I verify_331_r1.py` (my run, from the proposal folder) → **exit 0**, and my live run is **byte-identical** to `output_verify_331_r1.txt` after EOL normalisation. `TOTAL: 12 checks, 0 mismatches`; `VERDICT: ALL CHECKS MATCH EXPECTED`; positive controls P1-P3 each report `got=False expected=False` (they fire). Environment matches the pack's declared Python 3.11.9 / sympy 1.14.0 (re-checked).
- `python scripts/payload_kit.py selftest` → `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`, exit 0. The proposal's generator and `cert` steps are **not applicable** (no payload, no spliced file). `scripts/label_index.py` exit 0. `scripts/citecheck.py` not applicable (no manuscript/bib change).

### 2. Independent re-derivation (my own scripts, temp dir outside the repo)

I re-derived every central equation with a **general symbolic antisymmetric θ₀** (all six independent entries `a01…a23`, not the pack's fixed (0,1),(2,3) pairing) and different profiles. `gk_light.py`: **17 checks, 0 mismatches, exit 0**:

- **GK1a** `div(θ₀b) − ½θ₀F = 0` exactly for general antisymmetric θ₀, arbitrary `A`, `G` (confirms pack C1 independently of the pack's pairing). **GK1b** gauge invariance `div(θ₀(b−dλ)) = div(θ₀b)`. **GK1c** the identity **fails** for a symmetric θ₀ (antisymmetry load-bearing).
- **GK2a** `d/dε det(I+εM)|₀ = tr M` on a generic symbolic 4×4 `M` (matrix-determinant lemma). **GK2b** `tr(D(θ₀b)) = div(θ₀b) = ½θ₀F`. This establishes the (D-2) first-order coefficient exactly without a brute-force determinant.
- **GK3a-e** (D-1): `ε¹` coefficient of `w²` is 0; `d/dε √(1+sε²)|₀ = 0`, `d²/dε²|₀ = s` ⇒ `ε²` coefficient `s/2`. **Beyond the pack:** GK3d/e confirm the `ε¹`=0 and `ε²`=`s/2` coefficients are **unchanged when the O(ε²) slice-height correction** (330 GK-B's `η = −εζ₂ + ε²ζ₂∂₂ζ₂`) is included — so the proposal's first-/second-order coefficient claims are robust to the higher-order slice geometry, not just to the first-order-height model.
- **GK4a** (D-2) `W = d/dε √(1+½θ₀F ε)|₀ = ¼θ₀F`. **GK4b** the **pullback** convention `√(1−½θ₀F ε)` gives `W = −¼θ₀F` — the source of the 330 record's `±` (see finding M1).
- **GK5a** `div(θ₀dλ) = 0` (D-2 orbit-invariant, general λ). **GK5b** `(θ₀dλ)₁` not identically 0 (D-1 generally orbit-dependent). **GK5c** the **special shift λ = y₁ leaves `(θ₀dλ)₁ = 0`** — confirming the 330 N1 "not universally moving" exception (see finding M2).
- **GK6a** model-level branch separation: `{¼θ₀F·I, C₀} ≠ 0` for a symmetric positive-definite `C₀` (‖·‖ = 45.93). **GK6b** `W = 0` kills the density term. Branches distinguishable.

A redundant heavy check (full symbolic 4×4 `det(I+εD(θ₀b))` under general θ₀) did not complete within the run timeout; it is fully subsumed by GK2a/GK2b (the trace lemma is exact) and by the pack's own C1/C2 (actual 4×4 determinant at a fixed θ₀), so its non-completion leaves no gap.

### 3. Corpus and citation verification (all against live bytes, LF convention)

Every citation in the proposal was checked; **all verified verbatim**:

- appH L16-17 Problem A label (exact three-field wording); L17-24 target. ch17 L721-723 target; L720-752 critical-path set **A, B, C, D1, E, F, G-derived, N**; L705 "Problems~H, I, and J are optional". The proposal's re-derivation of status and critical-path set is **correct line by line**.
- appH L3568-3571 slice as zero set of `J′₂ = σ²`, graph over Π of first-order height `−ε(θ₀b)₂`, IFT `∂σ²/∂y² = 1`; L3586 `R_ε = {y : y + εθ₀b(y) ∈ R}`; **L3596-3597** "the one-particle space of the lifted algebra is the graph restriction of the constant-block one-particle space with the induced density"; **L3653-3658** "the Jacobian density of the relabelling at first order is orbit-invariant, div(θ₀∂λ)=0 …" + display L3657 `div(θ₀b) = ½θ₀F, F = dA` + L3658-3659 "determined by the background curvature alone"; **L3663-3664** "graph restriction with the induced density". The two-records / two-objects structural attachment is **accurate**.
- Π = {x²=0}/{y₂=0} confirmed at appH L3237, L4934, L5426. **No formula for the graph-restriction density exists anywhere in the integrated corpus** (the only `sqrt{1+}` occurrence, L9663, is the unrelated cone-window eigenvalue record) — the (L-1) absence stands, and `w = √(1+|∇η|²)` is 325's formula per 328 `proposal-r3.md` L688, not the corpus's.
- appH L2905-2912 covariance identity (no density term) and L2908 symmetric-map caveat (F8) — read; the proposal correctly treats L2898-2917 as non-load-bearing.
- 330 `proposal-r3.md` L431 "The density factor from the pairing is `M_e = √w`" — the square-root convention, verified. 330 `review-r3.md` L232-243 ranked relaxations (item 1 branch question, "Most promising first step and the cheapest … gates the value of everything below … Carry the N3 caveat with it") — verified.
- 327 `proposal-r4.md`: row 6 (L374, model), **row 10 (L378)** "`W` is one-particle-space data … determined by the background curvature alone … corpus appH L3596–3597, L3657–3659", row 13 (L381, (H1) unresolved/gating), **row 15 (L383, (H3) "same relabelling Jacobian density", marked input)**, row 16 (L384), **row 17 (L385, `dC^prep/dε|₀` unresolved — the named missing step)**, rows 11-12/23 (cancellation rests on `W` shared); (H3) wording L551-553. **The row-10 conflation is real:** L378 joins (D-1)'s attachment predicate ("one-particle-space data", from L3596-3597) with (D-2)'s property ("determined by the background curvature alone", from L3657-3659). Verified.
- 328 `proposal-r3.md` L693-699 / L703 ((D-2) needs the absent basis/multiplication link; "the multiplication/basis link is absent") and ledger L10110-10111 ((L-1) = density-acts-as-multiplication, (L-2) = real graph basis). **The proposal marks this "not independently verified"; I upgraded it — I verified it live.** The N3 caveat is accurately carried.

### 4. Right-margin / build

**Not applicable:** no payload, no `chapters/` edit, no LaTeX. No compile certificate or `build_check` run applies.

---

## Findings

### M1 — minor (record accuracy) — the (D-2) value is stated without the ± sign-convention caveat the 330 record carries.

- **Location.** `proposal-r1.md` Result section (D-2 bullet, L15-17); Research §2 (L135-137, "so `W = ¼ θ₀F` (verify C5)"); claim-table row 4 (L195); verify C5 detail.
- **Finding.** The proposal states the (D-2) first-order coefficient as `+½θ₀F` and `W = +¼θ₀F` flatly. The 330 record it inherits from carries the sign explicitly as a convention: ledger L10257-10258 "(D-2)'s ± (1/2) θ₀F (sign a convention the corpus transport resolves against the forward sign)" and L10282 "the (D-2) sign is a convention"; 330 Part 5 states `W = ±¼θ₀F`. My GK4b confirms the pullback density `det(DT_ε)⁻¹ = 1 − ½θ₀F ε` (the convention the corpus cut transport `R_ε = T_ε⁻¹(R)` uses) gives `W = −¼θ₀F`.
- **Reason.** The proposal's `+¼θ₀F` is correct **for the forward flow `T_ε(y) = y + εθ₀b(y)` as it defines `DT_ε`**, so no statement is false; but dropping the convention makes the (D-2) value look settled when the 330 record — and the corpus transport — leave it a convention. This is an unconditional assertion the inherited record treats as conventional.
- **Impact.** None on the conclusion: the branch assignment is (D-1), where `W = 0` independent of sign, and the (D-2) branch is counterfactual and N3-caveated.
- **Required action.** Carry the ± / "sign a convention" qualifier at each of the four sites (smallest text in the Corrected snippet). No new physics.

### M2 — minor (record accuracy / tier audit) — "(D-1) … orbit-dependent" / "w changes" is stated without the "generally" qualifier and the special-shift exception the 330 N1 corrected form carries.

- **Location.** `proposal-r1.md` Result section (D-1 bullet, L14, "it is orbit-dependent"); Research §1 (L113-114, "so `w` changes (verify C6b)"); claim-table row 5 (L196, "(D-1) orbit-dependent").
- **Finding.** The 330 ledger record (L10270-10272) carries the N1-corrected form: "(D-1)'s O(ε²) coefficient is **GENERALLY** orbit-dependent (non-invariance: the generic shift moves it …; the special shift λ = y₂ leaves it fixed …), **not universally moving**." The 331 proposal's verify C6b only establishes `(θ₀dλ)₂` is **not identically 0** (non-invariance), which does not support a universal "w changes under the orbit shift". My GK5c independently confirms the special shift λ = y₁ leaves `(θ₀dλ)₁ = 0`.
- **Reason.** This is exactly the unconditional-vs-conditional tier the standing tier-audit rule flags: an unqualified "orbit-dependent / changes" where the record treats it as "generally, not universally". It is a mild regression against the 330 form the proposal cites.
- **Impact.** None on the conclusion: the branch distinction (D-2 orbit-invariant vs (D-1) not-orbit-invariant) needs only non-invariance, and the vacuity conclusion does not involve orbit behaviour at all.
- **Required action.** Add "generally" and the special-shift exception at the three sites (smallest text in the Corrected snippet). No new physics.

### Observations (not findings; no action required)

1. **"chain-4 edge."** The frontier records this as `next_A1_lead`, `chain: 4`, `edge: "NONE MINTED - named lead, not an edge id"`. Calling it an "edge" is loose, but it matches prior review practice (330 review-r3 calls `next_A1_lead` "the edge attacked"). The "chain-4" and "upstream of the named missing step" claims are supported (frontier `chain: 4`; 330 review ranks the branch question item 1 upstream of the missing step item 3).
2. **Citation range compression.** The proposal cites "327 proposal-r4.md … L552-553" for the (H3) wording; the clause content is at L551-552 with the `(H3)` label closing at L553. Same one-line compression the 330 review noted as its observation 4. The identification is right.
3. **An unstrengthened support for the assignment (context, not origination).** The (D-1) assignment is *additionally* consistent with the corpus covariance identity appH L2909-2912, which has **no density term**: under (D-1), `W = 0` recovers that identity exactly (327 row 9), whereas (D-2) would add a `{¼θ₀F·I, C₀}` term the corpus does not record (my GK6a). The proposal's structural-attachment argument is sufficient for its conditional claim; I note this only so a future record may cite it. It is not a required addition.
4. The scratch file `scratch_derive_331.py` is a genuine earlier derivation, correctly marked superseded by `verify_331_r1.py` and retained for provenance.

### Hard-rule audit — all clear

- **No closure claim.** The proposal states the named missing step `dC^prep/dε|₀` (327 row 17) is untouched, Problem A remains OPEN, and nothing derives `ass:dictionary`. I re-read appH L16-17 and ch17 L721-723 live: labels exactly as stated. **Problem A is not closed and is not advanced toward a derivation** — this is a conditional interpretation/consistency resolution.
- **No status/priority/completion-label change.** None proposed; `LABEL-CHANGE-PROPOSED` not applicable.
- **Emergence preserved.** The ambient structure used is the recorded flat-measure **input** (reading (S)); no fundamental or non-emergent metric is introduced. Nothing triggers the `REJECT` rule.
- **No invented citations or numbers (rule 7).** Every number traced and reproduced (pins, byte counts, 12/0, 17/0, the `¼θ₀F` / `−¼θ₀F` values, ‖{W,C₀}‖ = 45.93). All cited works are repository-internal records read live; no external citation, so nothing is "not independently verified" except the 328 (L-1) item, which I verified live (upgrading the proposal's own mark).
- **Reading (S) classified as an input, not a derivation** — correct; the conditionality is honoured in claims 9, 10, 11.
- **No definition, assumption, scope statement or status passage altered.** `chapters/` and `bib/` clean at `2de51a3`.
- **Milestone: none.** Triggers assessed independently: 1 does not fire (no missing step derived; `dC^prep/dε|₀` still unresolved, 327 row 17 L385); 2 does not fire (no no-go); 3 does not fire (the row-10 conflation is in a by-slug proposal record, not merged manuscript text, and 330 already recorded the conflation as resolved — so no `PRIOR-CLAIM-ERROR`); 4-5 do not fire. This is a bounded conditional clarification — explicitly "not a breakthrough" under the 2026-10-14 directive. **No `BREAKTHROUGH` flag.**
- **Package coherence.** The bundled claims share one derivation chain (slice/flow duality), one assumption (reading (S)), one set of corpus supports and one verification pack. Coherent; no separation or consolidation needed.
- **Significance.** A consequential, well-supported **consistency resolution**: it settles the branch question that 330 ranked first and left open, localises the 327 row-10 conflation precisely, and carries the N3 caveat. Bounded and conditional, and presented as no more. It is not a derivation of a critical-path step.

---

## Scope of what is established

**DERIVED: nothing.** The package derives no step of the matrix-to-modular map; it is a conditional clarification plus a conflation localisation.

**Established (verified by me by independent re-derivation this round, general θ₀):**
- `div(θ₀b) = ½θ₀F`, `F = dA`, for general constant antisymmetric θ₀ and `b = A − ∂G`; gauge-invariant; fails for symmetric θ₀ (GK1). A re-derivation of the corpus identity appH L3657.
- `d/dε det(I+εM)|₀ = tr M`; the (D-2) first-order coefficient `½θ₀F` (forward) / `−½θ₀F` (pullback) (GK2, GK4b).
- (D-1) `w = √(1+|∇η|²)`: `ε¹` coefficient exactly 0, `ε²` coefficient `½|∇(θ₀b)₂|²`, **robust to the O(ε²) slice-height correction** (GK3).
- Square-root convention: (D-1) → `W = 0`; (D-2) → `W = ±¼θ₀F` (GK4).
- Orbit structure: (D-2) first-order coefficient orbit-invariant (theorem); (D-1) generally orbit-dependent, special shift λ = y₁ fixes it (GK5).
- Branches distinguishable at the model level (GK6).
- The two corpus records attach to two distinct objects (one-particle space / graph restriction vs cut transport / relabelling) — claims 7, 8.
- The 327 row-10 conflation is real (claim 12); the 328 (L-1)/(N3) caveat is accurately carried (verified live).

**Conditional (on reading (S), an input, and the structural attachment):**
- The branch assignment to (D-1) (claim 9); the vacuity of the 327 symmetry clause at first order (claim 10); the (H3)-as-modelling-choice reading (claim 11). All correctly tagged conditional; none overclaimed as established.

**Open / unresolved (unchanged by this package):**
- The named missing step `dC^prep/dε|₀` (327 row 17); (H1) (`ω_prep` quasi-free, gating); the reading question (rank 2 — derive reading (S) or show the clause density-free); (L-1) no corpus formula for (D-1); (L-2) no real graph basis; the (D-2) basis/multiplication link (N3); routes (a) and (b) in full.
- **Problem A remains `Status: OPEN`, `Priority: CRITICAL PATH for the matrix-derived label`, `Completion: PROGRAMME CONDITIONAL`.** Spacetime and the metric remain emergent.

**Avenues that could still favour the infrared / full-GR derivation, ranked** (carried from 330 review-r3; this package consumes rank 1 partially): (1) the branch question — **partially discharged**: the relation-to-(D-2)/conflation half is resolved conditionally (clause vacuous-at-order under (D-1)); the "derive a formula for (D-1)" half is **not** done. (2) the reading question — derive reading (S) from the matrix theory or show the clause is density-free; this is now the cheapest remaining step that would convert an input into data and discharge (L-1). (3) the named missing step `dC^prep/dε|₀`. (4) (L-2) real graph basis. (5) density factor from the covariance side (gated on 1). (6) Darboux-class reality conventions. Items 2-3 are upstream of 4-6.

---

## Recommended disposition

**Revise, then record by slug; do not integrate.**

- Apply the two minor corrections M1 and M2 (carry the 330 record's ± sign-convention caveat and the "generally / not-universally-moving" N1 qualifier). They are wording-only and need no new physics or assumptions.
- **No manuscript payload** is proposed or warranted: the headline is conditional on an interpretive reading that is not a corpus sentence, and it closes no named missing step. The proposal's own default ("No manuscript changes are proposed") is correct.
- The natural disposition is a **by-slug ledger record consuming no ordinal** (as with 327/328/330); the next free ledger ordinal **234 stays free**. The disposition (integrate vs record by slug) is the orchestrator's after this verdict.
- This ACCEPT/WITH-REVISIONS is a review verdict, not merge approval. Only the author merges; nothing here is spliced.

---

## Corrected snippet

No new physics or assumptions are needed. Smallest accurate text for the two findings (quote the existing 330 qualifiers):

**M1 — Result (D-2) bullet, Research §2, claim row 4, verify C5 detail.** Replace the flat `+` value with the conventional form, e.g. at Research §2 (L136-137):

```
Under (D-2): M_e = sqrt(det DT_eps) = sqrt(1 + ½ theta_0 F eps) = 1 + ¼ theta_0 F eps +
O(eps^2), so W = ¼ theta_0 F for the forward flow T_eps(y) = y + eps theta_0 b(y); the
corpus cut transport uses the pullback det(DT_eps)^{-1}, giving W = -¼ theta_0 F. The sign
is a convention (330 record: "(D-2)'s ± ½ theta_0 F, sign a convention"); the (D-2) branch
is otherwise unchanged and remains conditional on N3.
```

(and mirror "±" / "sign a convention" in the Result (D-2) bullet and claim row 4.)

**M2 — Result (D-1) bullet, Research §1 orbit sentence, claim row 5.** Add the N1 qualifier, e.g. at Result (L14) and claim row 5 (L196):

```
it is generally orbit-dependent (not orbit-invariant: the generic shift moves it; the
special shift lambda = y_2 leaves it fixed — 330 record N1 corrected form), and Research
§1 (L114): "under a generic gauge orbit shift G -> G + lambda, w changes; the special shift
lambda = y_2 leaves it fixed (verify C6b: (theta_0 d lambda)_2 is not identically 0)."
```

(Only the qualifiers change; no numerical or structural claim changes.)

---

*Review performed read-only. No file in the repository was created, modified, staged or committed; `chapters/`, `bib/`, `namcg-book7.tex`, `scripts/`, `reports/` and every proposal file are untouched. My verification scripts were run from `C:/Users/redgi/AppData/Local/Temp/gk331/` outside the repository. The only deliverable is this review text.*