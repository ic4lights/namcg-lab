I have everything I need. The generator re-run reproduces the recorded splice report exactly (PRE `359c2219…` 1,827,474 B; INS `0e50a0a5…` 4,390 B; POST `c99becce…` 1,831,864 B; anchor PRE line 3702), all kit + X1–X6 guards fire, and the S6b mechanism is now settled: every `T_3` term vanishes individually (no inter-block cancellation). Writing the review.

VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 2/6

# Gatekeeper review — proposal 340, round 1
**"The second-order symbol remainder of the Darboux-class lift"**

- Proposal: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\340-a-second-order-symbol-remainder\proposal-r1.md`
- Payload (text proposed for integration): `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\340-a-second-order-symbol-remainder\payload_src_340_r1.tex`
- Reviewer: independent gatekeeper (read-only; no write tools used; no research originated)
- Date: 2026-12-31

---

## 1. Verdict

**ACCEPT WITH REQUIRED REVISIONS.**

The core result is sound and independently re-derived: the explicit second-order symbol remainder `h^μ` of the Darboux-class lift, its classical/tail split, the degree criterion for the tail `R^μ`, the second-order slice/orbit-covariance coefficient `g ∂_s g − h^s`, the 2D rank-two parity vanishing, and the 4D failure of that parity argument. The reproduction pack re-runs clean (76 checks, exit 0), the generator re-runs deterministically (all kit + X1–X6 guards fire; splice report reproduced byte-for-byte), and a fresh out-of-repo compile certificate passes (0 Overfull \hbox > 2 pt). The package correctly determines the `O(ε^2)` remainder that proposal 339 left open and that the manuscript records at `appH` L3646.

But the **payload contains two false equations and one false-if-read-literally statement** that must be fixed before it enters the manuscript:

- **B1 (blocking).** The 4D Poisson-reduction display (payload L55–59) is wrong: it carries a spurious factor `2` and omits the antisymmetrisation.
- **B2 (blocking).** The degree bound "`h^μ` has degree at most `deg A + deg G − 2`" (payload L67–68) is false: it misses the `w`-part contribution `2 deg G − 3`.
- **M1 (major).** "the exact slice is `O(ε^3)`" (payload L52–53) is false as written: the slice height is `−ε g|_Π + O(ε^3)`, and the first-order term is generically nonzero.

None of these touch the central derivation; each is a local, no-new-physics correction (exact snippets in §6). **Disposition: revise — apply B1, B2, M1 (and the minor M4 reword) — then integrate as ordinal 237.** Because the payload bytes change, the integrator must re-run `make_payload_340_r1.py` (PRE pin and anchor are unaffected; INS/POST hashes change) and re-run the compile certificate before merging.

**Findings: 6 total — 2 blocking (B1, B2), 1 major (M1), 3 minor (M2, M3, M4).** OPEN counted as blocking/total = **2/6**.

**MILESTONE: none.** This is a bounded refinement — one ingredient (the dressed-coordinate symbol) at one order (ε^2) of a sub-problem the corpus itself says "do[es] not meet the item by themselves" (`appH` L3719–3721). It determines the symbol remainder the first-order paragraph left as an `O(ε^2)` remainder, but it does **not** extend the cut, momenta, state or centre beyond first order, does not construct the Presentation-A algebra of Definition~`def:rhoD` beyond first order, and closes nothing in Problem A (the payload's own closer states all of this). This matches the 339 precedent (ACCEPTED by-slug, MILESTONE none). Trigger 1 ("derives an important remaining step for a Chapter 17 problem") is **not** met: the step is real but is a sub-datum of route-(b) sub-problem 1, not a step that changes any problem's status or completes a critical-path target.

**FLAGS: none.** No status/priority/completion label is changed (the payload restates the current Problem A status verbatim, matching `appH` L16–17). No previously accepted/merged claim is shown wrong — the two formula errors are in the *new* 340 payload, and 339's `H_2 = g ∂_2 g|_Π` is correct and is *extended*, not contradicted (so no `PRIOR-CLAIM-ERROR`). The insertion-vs-by-slug choice is the gatekeeper's per the proposal's Decision 3, so no `AUTHOR-DECISION`. Not a breakthrough. No literature/field question I cannot settle, so no `SME-CONSULT`.

---

## 2. Claim under review

**Target.** The manuscript records, at `appH` L3557–3700, the first-order Darboux-class lift: the Presentation-A algebra of Definition~`def:rhoD` is constructed on nonconstant backgrounds **at first order** in the background gradient, with slice height `−ε(θ_0 b)_2` (L3568–3571) and orbit-covariance height `−ε(θ_0 b)_2 + ε(θ_0 ∂λ)_2 + O(ε^2)` (L3644–3646). The `O(ε^2)` symbol remainder is left **undetermined** there, and proposal 339 (ACCEPTED by-slug, not integrated) derived the first-order-symbol slice coefficient `g ∂_2 g|_Π` but explicitly left the remainder `h` open: "if the full symbol carries an undetermined `O(ε^2)` remainder `ε^2·h`, the exact matrix-model slice has `H_2^full = g ∂_2 g|_Π − h|_Π`."

**Proposal 340's claim (gatekeeper avenue (1) after 339).** Determine that remainder. Concretely, with `X^μ = x^μ + ε θ_0^{μα}A_α`, `E = exp_⋆(iεG)`, `σ^μ = E^{-1} ⋆ X^μ ⋆ E`:

1. `σ^μ = y^μ + ε(θ_0 b)^μ + ε^2 h^μ + O(ε^3)` with `b = A − ∂G`, reproducing the first-order profile and determining its remainder.
2. `h^μ = i θ_0^{μα}[A_α,G]_⋆ − (i/2)[w^μ,G]_⋆`, `w^μ = (θ_0 ∂G)^μ`.
3. Split `h^μ = ½(w·∂)w^μ − θ_0^{μα}(w·∂)A_α + R^μ`, with `R^μ` the Moyal tail.
4. Degree criterion: `R^μ = 0` if `deg A ≤ 2` or `deg G ≤ 2`; `R^μ ≠ 0` requires (`deg A ≥ 3` and `deg G ≥ 3`) or `deg G ≥ 4` — **necessary, not sufficient**.
5. The exact slice height to second order is `y^s = −ε g|_Π + ε^2(g ∂_s g − h^s)|_Π + O(ε^3)`, `g = (θ_0 b)^s`; the second term differs from 339's `g ∂_s g|_Π` by `−h^s|_Π`, so the orbit-covariance `O(ε^2)` remainder is determined.
6. 2D rank-two parity: when every nonzero `θ_0^{μν}` pair contains the slice index exactly once and data are even in `y^s`, then `h^s|_Π = 0` and `∂_s g|_Π = 0` (second-order slice coefficient vanishes).
7. 4D failure: with `θ_0^{01}=θ_0^{23}=1`, `s=2`, the parity argument fails; counterexample `G=(z^0)^2+(z^2)^2`, `A_3=z^0z^1` gives `∂_s g|_Π=0`, `h^s|_Π=2(z^0)^2 ≠ 0`, `R=0` (classical, not Moyal).

**Original target status.** `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.` (Problem A, `appH` L16–17, quoted verbatim.) This proposal does not change that, and does not claim to.

---

## 3. Checks performed

**Reproduction pack (run first, as required).**
- `verify_340_r1.py` re-run from the proposal folder: **76 checks, all PASS, exit 0**; output byte-identical to the captured `output_verify_340_r1.txt` except the captured file's extra trailing `EXIT 0` (a capture artifact, not a content difference).
- `make_payload_340_r1.py` re-run: every kit guard and every extra guard X1–X6 **FIRED** against its injected control (anchor ambiguity, escape survival, h-formula pin, slice pin, counterexample pin `2(z^0)^2`, status closer), and the splice report reproduced **exactly**: `PRE sha1 359c2219… 1827474 B; INS sha1 0e50a0a5… 4390 B CRLF=75; POST sha1 c99becce… 1831864 B; anchor PRE line 3702, POST line 3777`.
- `payload_kit.py selftest`: 23 controls pass.
- Compile certificate re-run: **CERT PASS**, 0 undefined refs/citations, 0 multiply-defined, Overfull total 1 / **>2.0 pt: 0** / max 0.245 pt, `git diff --check` rc 0, positive control FIRED. Output byte-identical to `output_cert_340_r1.txt`.
- No DEAD control, no CERT FAIL, no hash mismatch.

**Independent re-derivation (mandatory; the pack accelerates, never replaces).** I re-derived the central objects by a **different computational route** — the star-conjugation expansion (solving the conjugation ODE order by order) rather than the script's brute-force Moyal series — and cross-checked by hand:
- First-order record and the `h^μ` formula: confirmed on profiles P1, P4, P5, P6.
- 2D parity vanishing (`h^s|_Π = 0`, `∂_sG|_Π = 0`): confirmed generically for even data to **degree ≤ 6** (beyond the proposal's ≤ 4).
- 4D counterexample: by hand, `h^2 = i[A_3,G]_⋆ = i(−2i(z^0)^2) = 2(z^0)^2`, `w^2 = θ_0^{23}∂_3G = 0`, `∂_2 g = ∂_2(z^0z^1) = 0`, `R=0` (deg A = 2). Confirmed.
- Degree-bound counterexamples: P5 gives `deg h = 5 > deg A + deg G − 2 = 4`; `A` const, `G = y_0^3 y_1` gives `deg h = 5 > 2`. Confirmed (these establish B2).
- 4D reduction formula: tested on four pairs (`f=z_0^2,h=z_0z_1`; `f=z_0,h=z_1`; etc.) — the payload's `2i Σ_{α<β}` form is **wrong on all four**; the corrected `i Σ_{α,β≠s}` form matches on all four. Confirmed (establishes B1).
- Orbit covariance: first-order shift `−1` matches the corpus `−1`; second-order shift is profile-dependent (`0` for P2+λ as the script reports, `½` for P1+λ in my independent run) — this **supports** the proposal's honesty note that the second-order shift does not vanish in general.
- S5 (339 link), S6c (`R=[3/2,0,0,0]`, `h^0=−9z_0^2z_1^2+3/2`), S7n, S7d, S8c, S8e, C1, C2, G1, and the P5 `±36y^1` cancellation: all reproduced.
- **S6b mechanism (new this round):** I computed every `T_3` argument for the S6b profile. **All eight `T_3(A_α,G)` and `T_3(w^μ,G)` vanish individually**, so `R=0`. There is **no** "equal and opposite `T_3` term" cancellation between the two `θ_0` blocks (see M2).

**Source reading.** Digest + targeted reads (this is round 1 of a non-structural proposal; no definition/assumption/scope/status change, so a full scan is not triggered). I read in full: the Problem A ledger block and the Darboux-lift / orbit-covariance / Missing-step passages of `appH-microscopic-proofs.tex` (L3557–3724, L16–17, L2463, L2510–2516, L2650, L10136–10137); `ch17-agenda.tex` L710–762 (`sec:ch17-done`, critical-path set {A,B,C,D1,E,F,G-derived,N}, D2/G-model scope limits); the proposal in full; the payload in full; `verify_340_r1.py`, `make_payload_340_r1.py`, and the three output captures; 339's `proposal-r1.md`/`review-r1.md`/`ledger_record_339.txt`; `reports/ledger.md` tail; `reports/graph/frontier.yaml` L5211–5239; `MILESTONE.md`; `scripts/payload_kit.py`. Labels `def:rhoD` and `ass:dictionary` each resolve to exactly one definition across `chapters/`. No unreadable files.

**Citations / numbers.** The payload defines no new label and cites no new BibTeX entry, so `citecheck.py` is not invoked (nothing new or changed to check). The only numeric value in the payload, `h^s|_Π = 2(z^0)^2`, is derived (S6c/counterexample) and independently reproduced — no unsourced number (rule 7). The corpus line references (L2463 affine identity, L2510–2516 `N_χ`, L2650 first-order symbol, L3565 `b=A−∂G`, L3646 orbit height) were each read live and match the payload's usage.

---

## 4. Special-instruction items (all six addressed)

1. **Conjugation ordering `σ = E^{-1} ⋆ X ⋆ E`.** The payload (L5–6) uses `σ^μ = E^{-1} ⋆ X^μ ⋆ E` with `E = exp_⋆(iεG)`. This matches the corpus convention at `appH` L2650 (first-order symbol record `y + ε θ_0(A−∂G)`) and L3565 (`b = A − ∂G`). **Consistent.** (The opposite ordering `E ⋆ X ⋆ E^{-1}` would flip the sign of the first-order term and contradict L2650; the payload does not do this.)

2. **Star-conjugation expansion / discarding the `O(ε)` part of `[G,X]` in the `(ε^2/2)` term.** Verified via the independent expansion route: at order `ε^2` the relevant nested commutator is `[G,[G,X]]_⋆`, and the `O(ε)` part of `[G,X]` (since `X` itself carries `ε`) contributes only at `O(ε^3)`. Discarding it at `(ε^2/2)` is correct; the reproduced `h^μ` formula confirms the truncation is consistent to the stated order.

3. **2D parity slot-counting and its 4D failure mode.** The 2D argument is correct: with `θ^{01}=1`, `s=1`, every nonzero pair contains the slice index once; for `f,h` even in `y^s` each odd Moyal term of order `n` has `y^s`-parity `(-1)^k(-1)^{n-k}=(-1)^n=−1`, and the Poisson term is odd too, so it vanishes on `Π`. I confirmed the vanishing generically to degree ≤ 6. The 4D failure is also correct: `θ^{01}=θ^{23}=1`, `s=2`, the `(0,1)` block contributes no slice derivative, so the slot-counting breaks; the counterexample `h^s|_Π = 2(z^0)^2 ≠ 0` with `R=0` is real and classical (deg A = 2 kills the tail). **Both correct.**

4. **Hand values S5, S6c, S7n, S7d, S8c, S8e, C1, C2, G1.** All reproduced by the pack re-run and by my independent route (values listed in §3). **All confirmed.**

5. **Splice.** PRE pin `359c2219…`, 1,827,474 B — verified live against `chapters/appH-microscopic-proofs.tex`. Anchor `\paragraph{Missing step.}` occurs **exactly once** (stem `\paragraph{Missing` occurs 9 times, so the full-anchor uniqueness guard is the operative one and it passes). `POST = PRE + INS`: 1,827,474 + 4,390 = 1,831,864 B ✓. INS `0e50a0a5…`, POST `c99becce…` reproduced by the generator re-run. Anchor preceded by a CRLF blank line (kit guard `pre[i-4:i]==b'\r\n\r\n'`). Certificate: **0 Overfull \hbox > 2 pt**. **All confirmed.**

6. **Non-duplication vs 339 and 331/332.** 339 derived `H_2 = g ∂_2 g|_Π` from the first-order symbol and left `h` open; 340 determines `h` and hence the full second-order coefficient `g ∂_s g|_Π − h^s|_Π`. 340 **completes** 339's open term; it does not repeat it. 331/332 are induced-density results at a different order. The proposal states this (L835–837) and I confirmed it against 339's `ledger_record_339.txt`. **Non-duplication confirmed.**

---

## 5. Findings

### B1 — blocking — false 4D Poisson-reduction equation
**Location.** `payload_src_340_r1.tex` L55–59 (and proposal §6, which states the correct first line then the wrong equality).
**Finding.** The payload asserts that for data even in `z^2` the Poisson part of `[f,h]_⋆` on `Π` reduces to
`2i Σ_{α<β, α,β≠s} θ_0^{αβ} (∂_α f)(∂_β h)|_Π`.
**Reason.** This is false. The Poisson part is `i Σ_{α,β} θ_0^{αβ}(∂_α f)(∂_β h)`; restricting to `α,β ≠ s` and using evenness (`∂_s f|_Π = ∂_s h|_Π = 0`) gives
`i Σ_{α,β≠s} θ_0^{αβ}(∂_α f)(∂_β h)|_Π`,
which for `θ_0^{01}=θ_0^{23}=1`, `s=2` equals `i[(∂_0 f)(∂_1 h) − (∂_1 f)(∂_0 h)]|_Π`. The payload's form has a spurious factor `2` and drops the `−(∂_1 f)(∂_0 h)` term. Test `f=z_0^2, h=z_0z_1`: true value `2iz_0^2`, payload value `4iz_0^2`. The trailing claim "which is not zero in general" remains true, and the counterexample at L60–63 is unaffected.
**Required action.** Replace the display with the corrected form (snippet S-1). No new physics.

### B2 — blocking — false degree bound on `h^μ`
**Location.** `payload_src_340_r1.tex` L67–68 (and proposal C11 / Remaining-open-step 1).
**Finding.** The payload states "`h^μ` has degree at most `deg A + deg G − 2`."
**Reason.** False in general. The `A`-part `i θ_0^{μα}[A_α,G]_⋆` has degree ≤ `deg A + deg G − 2`, but the `w`-part `−(i/2)[w^μ,G]_⋆` with `w^μ = (θ_0 ∂G)^μ` (degree `deg G − 1`) has Poisson degree `(deg G − 2) + (deg G − 1) = 2 deg G − 3`. The correct bound is `max(deg A + deg G − 2, 2 deg G − 3)`. Counterexamples: P5 (`deg A=2, deg G=4`: `deg h = 5 > 4`); `A` const, `G=y_0^3y_1` (`deg h = 5 > 2`). This weakens the scope-limit sentence that invokes "(J−M)_f exact for a symbol of degree at most 3," though the conclusion (nothing extended beyond first order) is unaffected.
**Required action.** Replace the bound with the `max(…)` form (snippet S-2). No new physics.

### M1 — major — "the exact slice is `O(ε^3)`" is false as written
**Location.** `payload_src_340_r1.tex` L52–53.
**Finding.** The parity paragraph concludes "so `h^s|_Π=0` and `∂_s g|_Π=0` and the exact slice is `O(ε^3)`."
**Reason.** Read literally this says the slice height is `O(ε^3)`, but the height is `y^s = −ε g|_Π + O(ε^3)` (the display at L40–41), and `−ε g|_Π` is generically nonzero (e.g. P1 gives `H_1 = −y_0 ≠ 0`). What the parity conditions actually give is that the **second-order coefficient** `g ∂_s g − h^s` vanishes, so the slice agrees with the first-order height to `O(ε^3)`. The correct formula is already displayed two lines above, so this is a wording fix, not a new result.
**Required action.** Reword to "the second-order coefficient of the slice vanishes" (snippet S-3). No new physics.

### M2 — minor — S6b mechanism explanation is inaccurate (proposal + script only; not in the payload)
**Location.** `proposal-r1.md` L289–290 and `verify_340_r1.py` L417–419.
**Finding.** Both state that for S6b "the two `θ_0` blocks contribute equal and opposite `T_3` terms."
**Reason.** I computed every `T_3` for the S6b profile: **all eight vanish individually** (the only cubic arguments `A_0=z_0^3`, `A_1=z_1z_2^2` have `T_3(·,G)=0` because the forced `θ_0` pairings hit vanishing third derivatives of `G`, e.g. `d_{033}G=0`; all `w^μ` are quadratic). So `R=0` here is by individual vanishing, **not** by inter-block cancellation. The fact `R=0` is correct, and C5 "necessary, not sufficient" is still established by P5 (whose cancellation is real and was verified term-by-term, `±36y^1`). The payload does not contain this claim, so the integrated text is unaffected.
**Required action.** Correct the mechanism sentence in the proposal markdown and the script note (or delete the mechanism claim). Does not block integration.

### M3 — minor — reproduction-pack documentation inaccuracy
**Location.** `proposal-r1.md` reproduction-pack section.
**Finding.** The doc says the capture command appends a second `EXIT 0` line; the documented command does not (the captured `output_verify_340_r1.txt` carries one extra `EXIT 0` from the capture wrapper).
**Reason.** Cosmetic; the captured output and the re-run agree on all 76 checks.
**Required action.** Fix the doc sentence. Does not block integration.

### M4 — minor — repeated closing status line on consecutive paragraphs
**Location.** `payload_src_340_r1.tex` L73–74 vs `appH` L3699–3700.
**Finding.** The payload's closer "Problem~A remains OPEN; its completion remains PROGRAMME CONDITIONAL." is verbatim identical to the closer of the paragraph immediately preceding the insertion point (`appH` L3699–3700). After splicing, two consecutive paragraphs end with the same status sentence.
**Reason.** The manuscript convention is one scoped status sentence per new paragraph and to avoid repeated closing status lines on consecutive paragraphs. The repetition is harmless (both are correctly scoped to Problem A) but redundant.
**Required action.** Reword the payload closer slightly (snippet S-4) while keeping a scoped status sentence. Does not block integration on its own, but should be applied with the other revisions.

---

## 6. Corrected snippets (no new physics, no extra assumptions)

**S-1 (fixes B1).** Replace payload L56–59
```latex
  2\mathrm i\sum_{\alpha<\beta,\ \alpha,\beta\neq s}\theta_0^{\alpha\beta}
  (\partial_\alpha f)(\partial_\beta h)\big|_\Pi ,
```
with
```latex
  \mathrm i\sum_{\alpha,\beta\neq s}\theta_0^{\alpha\beta}
  (\partial_\alpha f)(\partial_\beta h)\big|_\Pi
  =\mathrm i\sum_{\alpha<\beta,\ \alpha,\beta\neq s}\theta_0^{\alpha\beta}
  \bigl[(\partial_\alpha f)(\partial_\beta h)-(\partial_\beta f)(\partial_\alpha h)\bigr]\Big|_\Pi ,
```
(The single/double-sum equality is the antisymmetrisation; for `θ_0^{01}=θ_0^{23}=1`, `s=2` the right side is `i[(∂_0f)(∂_1h)−(∂_1f)(∂_0h)]|_Π`. The double-sum form is also the one consistent with the `Tail` definition at payload L20–21.)

**S-2 (fixes B2).** Replace payload L68
```latex
most \(3\), and \(h^\mu\) has degree at most \(\deg A+\deg G-2\); the cut, the
```
with
```latex
most \(3\), and \(h^\mu\) has degree at most
\(\max(\deg A+\deg G-2,\ 2\deg G-3)\); the cut, the
```

**S-3 (fixes M1).** Replace payload L52–53
```latex
is odd as well, so \(h^s|_\Pi=0\) and \(\partial_sg|_\Pi=0\) and the exact slice is
\(O(\epsilon^3)\).
```
with
```latex
is odd as well, so \(h^s|_\Pi=0\) and \(\partial_sg|_\Pi=0\), and the second-order
coefficient of the slice vanishes: \(y^s=-\epsilon\,g|_\Pi+O(\epsilon^3)\).
```

**S-4 (fixes M4).** Replace payload L73–74
```latex
Problem~A remains OPEN; its completion remains
PROGRAMME CONDITIONAL.
```
with (any non-verbatim scoped status sentence; this is one option)
```latex
This determination leaves Problem~A OPEN and its completion
PROGRAMME CONDITIONAL.
```

**After applying S-1…S-4:** re-run `make_payload_340_r1.py` (the PRE pin `359c2219…`, the anchor, and the X3/X4/X5 pins on the `h` formula, the slice coefficient and the counterexample value `2(z^0)^2` are untouched by these corrections, so the guards should still pass; INS/POST hashes will change), then re-run the compile certificate and confirm 0 Overfull \hbox > 2 pt before merge.

---

## 7. Scope of what is established

- **DERIVED and verified (this package):** the second-order symbol remainder `h^μ = iθ_0^{μα}[A_α,G]_⋆ − (i/2)[w^μ,G]_⋆`; its classical/tail split; the degree criterion for `R^μ` (necessary, not sufficient — P5 cancellation and S6b individual vanishing both verified); the second-order slice/orbit-covariance coefficient `g∂_s g|_Π − h^s|_Π` (closing 339's scope limit); the 2D rank-two parity vanishing (to degree ≤ 6 independently); the 4D failure of that parity with an explicit classical counterexample. These are **established identities/derivations** within the stated Darboux-class, first-order-in-`∂G`-symbol regime.
- **CONDITIONAL / bounded:** everything is a statement about the **symbol** of the dressed coordinate matrices at **one order** (`ε^2`) of **one ingredient** (the slice/orbit height). The cut, momenta, state, centre, the Presentation-A algebra beyond first order, and Assumption~`ass:dictionary` are **not** extended (the payload says so explicitly and correctly).
- **OPEN / not closed:** Problem A. `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.` (verbatim, `appH` L16–17). The package closes nothing here and changes no label. Route-(b) sub-problem 1 and the orbit-covariance edge remain open; per `appH` L3719–3721 they "do not meet the item by themselves."
- **Avenues that could still favour the infrared / full-GR derivation (ranked, for the loop to follow — not originated here):** (1) extend the symbol determination to `O(ε^3)` and to the momenta/state ingredients (the natural next order on this edge, `A.beyond-first-order-algebra-all-orders`, currently `state: untried`); (2) carry the second-order coefficient into the orbit-covariance/centre chain rather than the slice alone; (3) the induced-density/order-beyond-first-order link (331/332 territory) at matched order. These are scoped observations only; I originate no research.

---

## 8. Recommended disposition

**Revise, then integrate as ordinal 237.** The core derivation is sound and the package makes a genuine, well-scoped contribution: it determines the `O(ε^2)` symbol remainder the manuscript currently records as undetermined at `appH` L3646, so integrating (after the three corrections) prevents the corpus from carrying a stale "undetermined" record. The corrections S-1…S-4 are local and need no new physics. **Fallback:** if the researcher prefers the 339 pattern, a by-slug ACCEPTED record is acceptable and nothing in the derivation is affected — but insertion is preferred because the determined coefficient belongs next to the first-order paragraph that leaves the remainder open. The integrator owns the edit, re-runs the generator and certificate after the corrections, and the author merges.

**Milestone: none** (bounded sub-datum, one ingredient at one order; consistent with the 339 precedent; does not change any problem's status or complete a critical-path target).

---

## 9. Compliance confirmations

- **Read-only:** no files modified, created, staged or committed by me; all scripts run were verification re-runs inside the proposal folder or read-only inspection.
- **No research originated:** re-derivation was strictly to verify submitted claims; the ranked avenues in §7 are scope observations, not new derivations.
- **No label change:** no status, priority or completion classification is altered; the payload restates the current Problem A status verbatim.
- **No `PRIOR-CLAIM-ERROR`:** 339's accepted result is correct and is extended, not contradicted; the two formula errors are in the new 340 payload.
- **Spacetime remains emergent:** nothing in the package makes the metric or spacetime fundamental.
- **Rule 6 (claim classification):** §7 classifies each result as derived / conditional / open. **Rule 7 (no unsourced numbers):** the only payload number `2(z^0)^2` is derived and reproduced. **Citations:** no new/changed BibTeX, so `citecheck.py` not invoked; corpus line references read live.

*This `ACCEPT` is a review verdict, not merge approval. Only the author merges.*