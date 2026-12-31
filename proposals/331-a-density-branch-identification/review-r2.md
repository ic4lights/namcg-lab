I have completed all verification. Here is my full review.

---

VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

# Gatekeeper review — proposal 331-a-density-branch-identification, round 2 (revision round)

**Base:** `2de51a3` (HEAD, branch `local/gpu`). **Reviewer:** independent gatekeeper, read-only. No file in the repository was created, modified, staged or committed; my verification scripts were run from a temporary directory outside the repo (`C:/Users/redgi/AppData/Local/Temp/gk331r2/`).

---

## Verdict

Both r1 findings are closed at every site my review named, the five extra sites are correct applications of the same two qualifiers, and my independent opcode audit plus claim-table comparison confirm the r1→r2 diff is qualifier-only: 13 replace opcodes, all inside the declared site ranges, zero removed lines elsewhere, all other edits pure insertions, 13/13 claim rows with an identical class-tag sequence and only rows 2/4/5 touched. **M1 and M2 are CLOSED; the diff is qualifier-only; no numerical, structural, classification or dependency claim changed.**

---

## Source reading

**Digest + targeted reads.** No full scan performed and none claimed; no protocol-3 trigger fires (no manuscript change, no definition/assumption/scope/status passage altered, not a milestone verdict, digest not stale). The orchestrator's carried scan debt (last literal scan ordinal 222) is unchanged by this round and is not mine to discharge.

- `python scripts/make_digest.py --check` → `DIGEST CURRENT` (re-run by me). `chapters/`, `bib/`, `namcg-book7.tex`, `scripts/` **clean at `2de51a3`** (`git status --porcelain` empty for those paths). The only modified tracked files are `reports/ledger.md` and `reports/graph/frontier.yaml` (pre-existing orchestrator bookkeeping); the sole `331` hit in the ledger diff is the 330 record's "next proposal ID 331" counter line. **Confinement confirmed:** the 331 package is exactly ten files, all under `proposals/331-a-density-branch-identification/`, untracked as a folder.
- Read IN FULL this round: `review-r1.md` (213ebb5c0d1ae02d, matches the hash in my task); `proposal-r1.md` (b3e9ebada38a1414 — **unchanged** since r1, so the researcher did not edit the reviewed file); `proposal-r2.md` (31,635 B, 4f32ce3e42a5bbf6 — matches the hash in my task); `verify_331_r1.py`; `verify_331_r2_signorbit.py`; `diff_r1_r2_331.py`; both captured outputs; the 330 ledger record (`reports/ledger.md` L10241-10295, including the three qualifier sources L10257-10258, L10270-10272, L10282); 330 `review-r3.md` L79-118 and L222-250 (plus the F3 label at L157 and the verdict line at L5).
- Targeted live reads: appH L14-25 (Problem A ledger label), L3580-3592 (boundary transport, minus sign, `R_ε = {y : y + εθ₀b(y) ∈ R}`), L3594-3600 (one-particle space / graph restriction "with the induced density"), L3650-3668 (orbit-invariance, `div(θ₀b) = ½θ₀F`, "determined by the background curvature alone", centre hypotheses); ch17 L701-756 (H/I/J optional; the eight critical-path items; the Problem A target); 327 `proposal-r4.md` L374-390 (rows 6, 10, 13, 15, 16, 17) and L544-558 ((H3) wording); 330 `proposal-r3.md` L428-434 (`M_e = sqrt(w)`); ledger L10106-10113 (328's (L-1)/(L-2)); frontier `next_A1_lead`.
- appH encoding re-measured by me: **1,820,239 B, 10,981 CR, 10,981 CRLF, 0 bare LF, 10,982 lines** — exactly the figures `proposal-r2.md` L138 claims.
- **No unreadable files.** Every line citation below is LF-verified against live bytes.

---

## Claim under review

**Problem A** (`ass:dictionary`), route-(b) sub-problem 1, the (D-1)/(D-2) density **branch identification**. Quoted verbatim from the problem-ledger appendix, appH L16-17 (live):

> `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.`
> `Completion: PROGRAMME CONDITIONAL.`

*Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.*

**Original target**, ch17 L721-723 (`sec:ch17-done` item 1): "Problem~A: Assumption~\ref{ass:dictionary} is derived, or the chains of the other items are re-derived without invoking it." **Not achieved; not claimed.** Critical-path set re-read at ch17 L720-752: A, B, C, D1, E, F, G-derived, N; L705 "Problems~H, I, and J are optional within their stated scopes." The proposal's restatement is correct line by line.

**Round-2 claim under review:** that r1's two MINOR record-accuracy findings are now carried, and that nothing else changed. This is a wording-only revision; the mathematics is the r1 mathematics, which I re-derived independently in r1 and re-derived again below.

---

## Checks performed

### 1. Pins and reproduction pack (run first, per protocol)

All pins recomputed by me, **every one an exact match**:

| file | bytes | sha256(16) |
|---|---|---|
| `proposal-r2.md` | 31,635 | `4f32ce3e42a5bbf6` |
| `review-r1.md` | 9,823… (see below) | `213ebb5c0d1ae02d` |
| `proposal-r1.md` (unchanged) | 19,971 | `b3e9ebada38a1414` |
| `verify_331_r1.py` (unchanged) | 6,262 | `5378c3b1ff1969da` |
| `output_verify_331_r1.txt` | 2,158 | `1ae1229d3748778f` |
| `verify_331_r2_signorbit.py` | 8,204 | `361f51687be3d4aa` |
| `output_verify_331_r2_signorbit.txt` | 1,699 | `a6607abe8d29a8cf` |
| `diff_r1_r2_331.py` | 9,280 | `a10eb1e75e900607` |
| `scratch_derive_331.py` (unchanged) | 3,126 | `7791e7f0793b9f50` |

- `python -I verify_331_r1.py` → **exit 0**, `TOTAL: 12 checks, 0 mismatches`, `VERDICT: ALL CHECKS MATCH EXPECTED`, P1-P3 each `got=False expected=False` (they fire). **My run is byte-identical to the pinned capture** (2,158 B both). The pack is genuinely unchanged (hash matches the r1 pin), so the r1 capture is also the r2 capture, as the proposal states.
- `python -I verify_331_r2_signorbit.py` → **exit 0**, `TOTAL: 11 checks, 0 mismatches`, PC1-PC4 all fire; my run **byte-identical** to `output_verify_331_r2_signorbit.txt` (1,699 B).
- `python -I diff_r1_r2_331.py` → **exit 0**, `TOTAL: 6 guards, 0 violations; 5 controls, 0 missed`, `VERDICT: GUARD PASS`, every CTRL-* `FIRED`; my run is **byte-identical** to `output_diff_r1_r2_331.txt` (19,030 B). The proposal's reason for not pinning that capture (it quotes the r2 hash, so pinning would be circular) is correct — I verified the capture does contain the r2 hash line.
- Shared tooling: `python scripts/payload_kit.py selftest` → `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`, exit 0. `label_index.py` / `citecheck.py` / splice / compile certificate / `build_check` / right-margin scan: **not applicable** — no payload, no spliced file, no manuscript or `bib/` change, no LaTeX.
- Environment matches the pack's declaration: Python 3.11.9, sympy 1.14.0 (re-checked).

### 2. Independent diff audit (my own script, not the researcher's guard)

`gk_indep_diff.py` recomputes the opcodes myself rather than trusting G-B:

- **13 `replace` opcodes, all confined to the declared site ranges; 0 removed/replaced r1 lines outside them.** Removed r1 lines are exactly L1, L14, L16-17, L42-43, L114, L125, L137, L139-140, L193, L195-196, L252, L329. The blank r1 L138 is an `equal` opcode (the unified-diff display merely merges it).
- All 10 `insert` opcodes are pure insertions; the inserted blocks are exactly the ones the proposal lists: the Round-2 revision section, the round-2 reading list, the round-2 verification entries, decisions 5-9, one clause in "Remaining open step", and the round-2 gatekeeper block.
- **Site-table accuracy:** each of the 13 anchors occurs **exactly once** in r1 and sits inside its declared r1 range (S0 L1; S1 L17∈(16,17); S2 L14; S3 L42; S4 L113∈(113,114); S5 L125∈(124,125); S6 L136∈(136,137); S7 L140∈(139,140); S8 L193; S9 L195; S10 L196; S11 L252; S12 L328∈(328,329)). The revision table's "r1 line" column is therefore accurate for all 13 sites.
- EOL/BOM: both files pure LF (0 CRLF), no BOM — no EOL drift introduced (r1 was already LF; the CRLF rule governs `.tex`).
- Site-to-finding mapping is accurate: S1/S6/S9/S11 are exactly the four sites my r1 M1 named; S2/S4/S10 exactly the three my r1 M2 named.

### 3. Claim table and classification (my own comparison)

13 rows in each file; **class-tag sequences identical** (`Established`×8, `Conditional`×3, `Established`, `Unresolved`). Only rows **2, 4, 5** changed, and only in claim text plus evidence cell — **no tag re-assigned** (Decision 8 honoured). Row 9 (branch assignment) stays **Conditional** on "structural argument from 7, 8 + reading (S)": **reading (S) is still an input, not a derivation.** Row 13 (named missing step `dC^prep/deps|_0`) stays **Unresolved**. Rows 1, 3, 6, 7, 8, 10, 11, 12 byte-identical.

### 4. Independent re-derivation (my scripts, temp dir outside the repo)

`gk331r2_math.py` — **general symbolic θ₀ (all six independent entries `a01…a23`), generic `A`, `G`, `λ`, `h`**, different from both packs' settings. 29 substantive checks pass, 4 controls fire:

- **A1** `div(θ₀b) − ½θ₀F = 0` exactly (general θ₀, arbitrary `A`,`G`) — re-derives corpus appH L3657. **A2/A2b** `div(θ₀dλ) = 0` and `div(θ₀(b−dλ)) = div(θ₀b)`: (D-2) orbit-invariance is a theorem. **A3 negative control:** the identity **fails** for a symmetric θ₀ (antisymmetry load-bearing).
- **A4a/b** `d/dε det(I+εM)|₀ = tr M` and pullback `= −tr M` on a generic symbolic 4×4 `M` — the forward/pullback sign pair, independent of any profile.
- **A5a/b/c** `W = +¼θ₀F` (forward) and `W = −¼θ₀F` (pullback), both nonzero and distinct ⇒ **the branch separation is sign-independent** (this is the claim r2 adds at S7; it holds).
- **A6/A6b** the special shifts **λ = y₂, y₂³, 5y₂** all leave `(θ₀dλ)₂ = 0` **and** leave the (D-1) `O(ε²)` coefficient `½|∇(θ₀b)₂|²` fixed, for general θ₀ and generic `A`,`G`. **A7/A7b** the generic shift λ = y₁y₃ gives `(θ₀dλ)₂ = −a01·y₃ + a12·y₁ ≠ 0` and moves the `O(ε²)` coefficient. **This is the precise content of the 330 N1 "generally / not universally moving" form that M2 requires, and it holds.**
- **A8a-d** (D-1) coefficients with an **arbitrary** `O(ε²)` slice-height correction `η = −ε(θ₀b)₂ + ε²h`: `ε¹` coefficient of `w²` is 0, `ε²` coefficient is `|∇(θ₀b)₂|²` **independent of `h`** (`h` first enters at `ε³`, which A8c confirms is nonzero, so A8b is not vacuous). The proposal's first-/second-order coefficient claims are robust to the higher-order slice geometry.
- **B2a-d** concrete rational 4×4 profile (`A = (y₂y₃, y₁, y₁²+y₄, y₃y₄)`, θ₀ pairing (3/2, 7/10)): actual `det(I+εD(ζ))` first-order coefficient `= −3y₃/2 + 7y₄/10 + 4/5 = ½θ₀F = div ζ`; pullback `= −½θ₀F`; forward `W = ¼θ₀F`.

`gk331r2_transport2.py` — **8 checks, 0 mismatches**: an exact 2D geometry check of the M1 qualifier's load-bearing claim that *the corpus cut transport realises the pullback*. With `R` the unit disk, `ζ = (αx₁, 0)`, `R_ε = {y : y + εζ(y) ∈ R}` is exactly the ellipse with semi-axis `1/(1+εα)`, so `∫_{R_ε} 1 = π/(1+εα)` and `∫_{R_ε} x₁² = (π/4)(1+εα)^{-3}`. Their `ε`-derivatives at 0 are `−πα = −∫_R div ζ` and `−3πα/4 = −∫_R div(uζ)` — the **minus** sign of appH L3585 — and the forward-sign alternatives (`+`) are excluded by a wide margin; the truncation residual is exactly `O(ε²)` with finite nonzero limit `3π/2` (at α=1), and numerical central differences converge to the pullback value at ε = 10⁻², 10⁻³, 10⁻⁴. This confirms the sign chain independently of sympy, of the 4×4 determinant route and of the 330 record.

### 5. Qualifier coverage audit (missed / over-applied sites)

I scanned every r2 line mentioning the (D-2) value or (D-1) orbit behaviour (case-insensitive, tokens `theta_0 F`, `orbit*`, `changes`, `moves`, `fixed`):

- **M1 closed at all four named sites** (S1 Result bullet L64-67; S6 Research §2 L203-208; S9 row 4 L267; S11 C5 detail L348-350) **and at all five extra sites** (S3 evidence class L93-95; S5 Research §1 L188-191; S7 separation L210-212; S8 row 2 L265; S12 gatekeeper re-check L468). Each extra site is a genuine additional statement of the (D-2) value and each receives an accurate qualifier — Decision 7 is justified, not decorative.
- **M2 closed at all three named sites** (S2 L59-61; S4 L172-178; S10 row 5 L268) and consistently at the invariant-output line L354-356 (correctly scoped "on the exhibited profile"), decisions 6 (L388-393) and the gatekeeper scope limit (L460).
- **No site missed.** The only unqualified `½θ₀F` statements left are (i) the identity `div(θ₀b) = ½θ₀F` (rows 3, C1, L187, L226, L266, L344), which is sign-convention-free, and (ii) L345, which names its object `det(DT_eps)` — the forward Jacobian, whose coefficient is exactly `+½θ₀F`. Both are correct as they stand.
- **No over-application.** Corpus quotations (L73-74, L226) are left unqualified, correctly — a quotation is not the proposal's own assertion. The forward value is retained wherever the object is the forward Jacobian as defined (Decision 5), so no identity is weakened; S6 reproduces my r1 corrected snippet essentially verbatim.
- The quoted 330 sources are **verbatim accurate**: ledger L10257-10258 ("(D-2)'s +- (1/2) theta_0 F (sign a convention the corpus transport resolves against the forward sign)"), L10282 ("the (D-2) sign is a convention"), L10270-10272 (N1 corrected form, including "the special shift lambda=y2 leaves it fixed, ST8/C6"), and 330 `review-r3.md` L94 (the F3 pullback chain; F3 is confirmed as that item's label at L157). S3's phrasing "up to the sign convention" mirrors 330 review-r3 L215 and the ledger's own evidence class "(D-2) established up to sign convention" (L10284).

### 6. No-closure, no-label and emergence audit — all clear

- **No closure.** 327 row 17 (L385) is still "`dC^prep/delta eps|_0` | **unresolved** — the named missing step; not computed"; r2 L97 and L429-431 say it is untouched. 327 row 10 (L378) still carries the conflation r2 localises; row 15 (L383) still marks (H3) an **input**; the (H3) wording at L551-553 vs L556 ("the symmetric induced density of the graph restriction") still shows the two wittings. Nothing derives `ass:dictionary`; appH L16-17 unchanged.
- **New honesty improvement (insertion, not a change of claim):** r2 L442-445 states the branch question is only **partially** discharged — the relation-to-(D-2)/conflation half resolved conditionally, the "derive a formula for (D-1)" half not done. This matches the frontier `next_A1_lead` src, which quotes 328 review-r3 avenue 1 as having two branches ("Derive a formula for (D-1) **and/or** its relation to (D-2)"). Correct and worth keeping.
- **No status/priority/completion change**; `LABEL-CHANGE-PROPOSED` not applicable. **Emergence preserved:** the ambient structure used is the recorded flat-measure **input** (reading (S)); nothing fundamental or non-emergent is introduced; no `REJECT` trigger.
- **Rule 7:** every number traced — pins, byte counts, 12/0, 11/0, 6 guards/5 controls, `¼θ₀F`/`−¼θ₀F`, `1/2 -> 0`, `div zeta = 1 - y_3` (I recomputed it by hand on the pack's profile: `1 − y₃` ✓). No external citation appears in the package, so nothing external is "not independently verified"; the one item the proposal marks so (328's (L-1)) **I verified live again** at ledger L10110-10111, upgrading it as in r1.
- **Milestone: none.** Triggers assessed independently: 1 does not fire (no missing step derived); 2 does not fire (no no-go); 3 does not fire (the row-10 conflation lives in a by-slug proposal record, not merged text, and 330 already recorded it resolved — no `PRIOR-CLAIM-ERROR`); 4-5 do not fire. This is a bounded conditional clarification plus a wording revision — explicitly "not a breakthrough" under the 2026-10-14 directive. **No `BREAKTHROUGH`.**
- **Package coherence.** One derivation chain, one assumption (reading (S)), one corpus-support set, one pack plus a supplementary pack that supports only the two qualifiers. Coherent; no separation or consolidation needed. The supplementary pack adds no new physics claim, exactly as labelled.
- **Significance.** Unchanged from r1 and correctly bounded: a consequential consistency resolution (it settles the branch question 330 ranked first and left open, localises the 327 row-10 conflation, carries the N3 caveat), conditional on an input, closing no named missing step. Round 2 adds record accuracy, not significance.

---

## Findings

### M1 (r1) — **CLOSED.** Verified at all four named sites (S1, S6, S9, S11) and at the five extra sites (S3, S5, S7, S8, S12). The ± / "sign a convention" qualifier now accompanies every statement of the (D-2) value; the forward value is retained where the object is `det(DT_eps)` as defined, so no identity is weakened; the pullback value `−¼θ₀F` is verified (pack Q4b; my A5b) and the transport chain that makes the pullback the corpus convention is verified by me exactly (B1a-f).

### M2 (r1) — **CLOSED.** Verified at all three named sites (S2, S4, S10). The 330 N1 corrected form ("**generally** orbit-dependent … not universally moving … the special shift λ = y₂ leaves it fixed") is carried verbatim at each, and I re-derived it independently for general θ₀ and generic `A`,`G` (A6, A6b: λ = y₂, y₂³, 5y₂ all fix it; A7, A7b: a generic shift moves it). The evidence attribution (verify C6a, C6b) is kept, as Decision 7 states.

### No new blocking, major or minor findings.

### Observations (not findings; no action required)

1. **Guard tightness.** Four declared site ranges (S4, S5, S6, S12) are one line wider than the lines actually changed. My opcode audit shows those extra lines are untouched, so G-B's confinement is not weakened in fact — only the guard would not have caught a change there. Worth knowing if the guard is reused; no edit needed.
2. **Row 4's evidence cell** cites `verify C5` (the forward value) and the 330 record for the convention, but not `Q4b` (the pullback value the row now states). The value is verified (Q4b; my A5b) and the C5 detail line at r2 L349 does cite Q4b, so the record is complete in substance. Adding "Q4b" would be a further edit beyond what M1 required; I do **not** require it.
3. **r2 L345** states "C2: first-order coeff of `det(DT_eps)` = `½ theta_0 F`" without the word "forward". The object is named, so the statement is exact; it is not an unqualified statement of "the (D-2) value". No action.
4. **One unlisted wording change inside S3:** "square-root convention" → "square-root pairing convention" (aligning with the §2 heading). Inside the declared range, wording-only; the site table does not mention it. Noted for transparency.
5. **My own check-design artifact, recorded for honesty:** my first transport script asserted a fixed 1e-3 tolerance at ε = 0.1 and reported two mismatches; the deviation (4.0e-3) is the genuine `O(ε²)` truncation of the exact ellipse formula, and the corrected ε-scaled run gives 8/8. This was my error, not a proposal defect; the conclusion (pullback sign, forward excluded) is established twice — exact series and numerics.
6. **Carried forward from r1, still true:** calling `next_A1_lead` an "edge" is loose (frontier records `edge: "NONE MINTED - named lead, not an edge id"`), and the 327 (H3) citation range is compressed by one line. Neither affects any claim.

---

## Scope of what is established

**DERIVED: nothing.** The package derives no step of the matrix-to-modular map. It is a conditional clarification plus a conflation localisation, and round 2 is a wording-only revision of it.

**Established (re-derived by me this round, general θ₀, generic `A`,`G`,`λ`,`h`):**
- `div(θ₀b) = ½θ₀F`, `F = dA`; gauge-invariant; fails for symmetric θ₀ (A1-A3) — a re-derivation of corpus appH L3657.
- `d/dε det(I+εM)|₀ = tr M`; (D-2) first-order coefficient `+½θ₀F` forward / `−½θ₀F` pullback (A4, B2).
- Square-root pairing: (D-1) → `W = 0`; (D-2) → `W = ±¼θ₀F`, **sign a convention**; the separation is sign-independent (A5).
- The corpus cut transport `R_ε = T_ε^{-1}(R)` realises the **pullback** density and the minus sign of appH L3585 (B1, exact 2D geometry + numerics; corroborated by 330 review-r3 L94/F3, which I read).
- (D-1) `w`: `ε¹` coefficient exactly 0, `ε²` coefficient `½|∇(θ₀b)₂|²`, **robust to an arbitrary `O(ε²)` slice-height correction** (A8).
- Orbit structure: (D-2) first-order coefficient orbit-invariant (theorem, A2); (D-1)'s `O(ε²)` coefficient **generally** orbit-dependent — special shifts λ = y₂, y₂³, 5y₂ fix it, a generic shift moves it (A6, A6b, A7, A7b). This is the N1 corrected form, now verified for general θ₀ rather than carried as a record.
- The two corpus records attach to two distinct objects (one-particle space / graph restriction vs cut transport / relabelling) — claims 7, 8, re-read live.
- The 327 row-10 conflation is real (claim 12); the 328 (L-1)/(N3) caveat is accurately carried (verified live at ledger L10110-10111 — upgrading the proposal's own "not independently verified" mark).

**Conditional (on reading (S), an input, and the structural attachment):** the branch assignment to (D-1) (claim 9); the vacuity of the 327 symmetry clause at first order (claim 10); the (H3)-as-modelling-choice reading (claim 11). All correctly tagged; none overclaimed as established.

**Open / unresolved (unchanged by this package):** the named missing step `dC^prep/dε|₀` (327 row 17); (H1) (`ω_prep` quasi-free, gating); the reading question (derive reading (S) or show the clause density-free); (L-1) no corpus formula for (D-1) — including the "derive a formula for (D-1)" half of 330 review rank 1, which r2 now states explicitly is not done; (L-2) no real graph basis; the (D-2) basis/multiplication link (N3); routes (a) and (b) in full.
- **Problem A remains `Status: OPEN`, `Priority: CRITICAL PATH for the matrix-derived label`, `Completion: PROGRAMME CONDITIONAL`.** Spacetime and the metric remain emergent.

**Avenues that could still favour the infrared / full-GR derivation, ranked** (carried from 330 review-r3 L236-243 and updated by what 331 discharged; I rank them, I do not originate them):
1. **The reading question** — derive from the matrix theory which ambient density the graph-restriction pairing consumes, or show the 327 clause is density-free. **Now the most promising:** 331 discharged only the relation-to-(D-2)/conflation half of the branch question, and the whole (D-1) assignment rests on reading (S) as an input. Discharging (S) converts an input into data *and* discharges (L-1); under the derivation-first dispatch priority it outranks everything else on the chain-4 queue.
2. **A formula for (D-1) itself** — the other half of 330 review rank 1, explicitly left open by r2 L442-445. Gated on, and largely co-extensive with, item 1.
3. **The named missing step `dC^prep/dε|₀`** (327 row 17) — where derivation-grade data would land.
4. **(L-2) a real graph basis / weaker real structure** (328 avenue 3).
5. **The density factor from the covariance side** (328 avenue 2), correctly gated on item 1.
6. **Record the Darboux-class reality conventions** (328 avenue 4) — documentation, lowest impact, cheapest.

Items 1-2 are upstream of 3-6 on the proposal's own dependency account and on the frontier's gating records. A *resolution* of the (D-2) sign (as opposed to carrying it as a convention) is not an avenue I would rank: it would require new interpretive input, and the N3 basis/multiplication link is the gate for activating that branch at all.

---

## Recommended disposition

**Accept the package as recorded; do not integrate. Disposition: by-slug ledger record consuming no ordinal** — the same disposition as r1 and as 327/328/330. **The next free ledger ordinal 234 stays free.** The disposition (integrate vs record by slug) is the orchestrator's after this verdict.

- No manuscript payload is proposed or warranted, and none should be created: the headline is conditional on an interpretive reading that is not a corpus sentence, and it closes no named missing step. The proposal's own default ("No manuscript changes are proposed") is correct.
- The by-slug record should carry, verbatim, the two standing caveats the package now states: the (D-2) sign is a convention (forward `+`, pullback `−`, the corpus transport realising the pullback), and (D-1)'s orbit-dependence is the N1 "generally / not universally moving" form. It should also carry the r2 L442-445 partial-discharge statement, so the record does not over-state what the branch question resolution achieves.
- The 327 row-10 clarification that r2 records "for the integrator" stays a *record-level* clarification; no 327 file is edited here and none should be without its own round.
- This ACCEPT is a review verdict, not merge approval. Only the author merges; nothing here is spliced.

---

## Corrected snippet

**None required.** M1 and M2 are closed as submitted; the smallest accurate text is already in place. The only optional, non-required polish I observed is appending `Q4b` to claim row 4's evidence cell (Observation 2); I do not require it, and adding it would be a further edit beyond what my r1 findings asked for.

---

*Review performed read-only. No file in the repository was created, modified, staged or committed; `chapters/`, `bib/`, `namcg-book7.tex`, `scripts/`, `reports/` and every proposal file are untouched. My verification scripts (`gk_indep_diff.py`, `gk331r2_math.py`, `gk331r2_transport2.py`) were run from `C:/Users/redgi/AppData/Local/Temp/gk331r2/` outside the repository. The only deliverable is this review text.*