I have completed all verification. Here is my review.

VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict

Both r1 majors are genuinely closed — I re-derived the resolvent law and the density split independently in my own 3×3 symbolic convention and confirmed them numerically with exact matrix exponentials — but four precision corrections remain (an unstated symmetry hypothesis on `W`, one mis-cited appH line, an overstated Reading-B exclusion clause, and a typo), plus the D8 collision is absent from the supplied ledger record text, so acceptance is withheld pending those record-only edits.

## Source reading

**Digest + targeted reads. Protocol 3(a): no literal full scan was performed by me and I make no full-scan claim.** Last literal scan ordinal 222 / gk310, carried through ordinal 233 (ledger L9986, L9987). I used the author-directed substitute: targeted full reads of every relied-upon passage plus tree-wide contradiction greps and byte-level probes.

Digest status: `scratch/digest.md` head `228d735c492e711abe`, tree-hash `af113266f16893e2`, chapters-hash `210ba8b7c73df296`, 30 files, `dirty-chapters: yes` (expected; the author commits `chapters/` personally). `make_digest.py --check` printed `DIGEST CURRENT`, but per standing memory that is no evidence of freshness on this permanently-dirty tree, so I re-hashed every pin from live bytes:

| file | sha256 (16) | bytes | matches digest / dispatch |
|---|---|---|---|
| `chapters/appH-microscopic-proofs.tex` | `360180a3619eddab` | 1,820,239 | ✓ digest `360180a3619e`; ✓ pack A1 |
| `chapters/ch17-agenda.tex` | `d21372c7cf79` (811 lines) | 40,850 | ✓ digest |
| `proposal-r2.md` | `3c77b022b4319e0f` | 61,111 | ✓ dispatch (LF, no BOM, 0 CR) |
| `review-r1.md` | `6e4f5f130614fda8` | 36,944 | ✓ dispatch |
| `proposal-r1.md` | `6750e80b96b34c7e` | 23,709 | ✓ dispatch |
| `verify_327_r2.py` | `872aa54af35848c3` | 20,335 | ✓ dispatch |
| `verify_327_r1.py` | `2dcb9748b8f1438c` | 9,909 | ✓ kept byte-identical |

No file was unreadable. Read in full: `proposal-r2.md` (1,040 lines), `review-r1.md`, `proposal-r1.md`, `verify_327_r2.py`, `verify_327_r1.py` (Part D and check labels), `MILESTONE.md`. Read at relied-upon ranges: appH L10–24, L2570–2600, L2905–2918, L3090–3100, L3590–3610, L3636–3665, L3690–3760 (including L3735 in full, 6,894 chars), L4484–4492, L6840–6850, L7040–7116; `ch17-agenda.tex` L714–756; `frontier.yaml` L5918–5946; `ledger.md` L9944–9988; `scripts/payload_kit.py` (GuardConfig, PROCESS_WORDS, guards, positive_controls).

**Protocol 3(c): not triggered.** Disposition (b) means no manuscript edit, so no definition, assumption, scope statement or status passage changes. Note that the r2 sub-lemma *does* extend (H3) — an assumption — but only inside the un-integrated proposal record. **Re-assessment had disposition been (a):** still not triggered. The DRAFT is additive, introduces **0** `\label`, **0** `\cite`, **0** `\ref`/`\eqref` (machine-counted), and edits no existing scope statement — the same reading the 325/326 integrations reached. It *would* trigger if a future integration also edited a scope statement (the Missing-step paragraph itself, or a not-do list) or introduced a *labelled* assumption.

## Claim under review

**Claim (round 2, conditional sub-lemma).** Let `ω_lift` be the lifted quasi-free state (restriction of `Q_{X,g} = (D_X+g)^{-1}` about `X` to the lifted algebra) and `ω_prep` the state prepared by the background dynamics, on the same lifted cut algebra. Under (H1) `ω_prep` quasi-free with `ε`-differentiable covariances, (H2) both reduce at `ε=0` to the same constant-block prepared state of covariance `C_0` (the identification of `C_0` with the restriction of `Q_{X,g}` being *part of (H2)*), (H3) both carry the same cut dressing with generator `Ξ` **and the same relabelling Jacobian density** `W`: with the lifted restriction modelled as `P_e = M_e O_e`, `M_e = 1+εW`, `O_e = e^{εΞ}`,

`d/dε|_0 [P_e^T C_e P_e] = dC^state/dε|_0 + [C_0,Ξ] + {W,C_0}`,

the two cut-side terms being functions of `(Ξ,W,C_0)` only, hence shared and cancelling; first-order identification is then equivalent to matching the state-change factors, the left-hand side being `-Q_0(δD_X + δg)Q_0` restricted to the lifted algebra and the right-hand side the named missing step `dC^prep/dε|_0`.

**Original target.** The Problem A item of `sec:ch17-done` (ch17 L721–723, verbatim): *"Problem~A: Assumption~\ref{ass:dictionary} is derived, or the chains of the other items are re-derived without invoking it. Renaming the same map does not meet this item."* Status quoted verbatim from live bytes (appH L16–17): *"Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label."* / L17 *"Completion: PROGRAMME CONDITIONAL."* **`Status: OPEN. Priority: CRITICAL PATH.`** The package targets route-(b) Missing-step **sub-problem 1, STATE clause** (appH L3713–3714: *"constructing that algebra on nonconstant backgrounds, with its slice, canonical momenta, state and centre"*). The standing caveat (appH L3719–3721, verbatim: *"Neither sub-problem is part of the statement of Assumption~\ref{ass:dictionary}, and the two do not meet the item by themselves"*) is honoured and no closure is claimed.

**Critical-path set re-derived from the current sources** (ch17 L720–752, read verbatim): **A, B, C, D1, E, F, G-derived, N** — exactly the eight items the proposal names; H, I, J optional within their stated scopes. The `D1`/`G-derived` versus `D`/`G` naming discrepancy is confirmed pre-existing and author-carried (ledger L9986, ordinal 233), correctly flagged and not restated. **No label is touched**; all three "label change" occurrences in the proposal are negative statements.

**Insertion anchor (record only).** The DRAFT's anchor *would* be the unique two-line paragraph beginning "Missing step." I independently byte-counted: the one-line stem `\paragraph{Missing step.}` occurs **9** times; the two-line form with `Either route of the Problem~A item of Section~\ref{sec:ch17-done}:` occurs **exactly once**, at byte offset 547,993 = **line 3702**, immediately after the 326 payload's closer at L3699–3700. ✓ F8's relocation is correct.

## Checks performed

**Reproduction pack, run first.** `python -I -B proposals/327-.../verify_327_r2.py`: exit **0**, stdout **byte-identical** to `output_verify_327_r2.txt` (both sha256 `1d50e47bac14cf52`, 1,745 B), final line `--- summary: 35 checks, 0 failures ---`. `--selftest`: exit **0**, byte-identical to `output_selftest_327_r2.txt` (`fbbaf443592c15f1`, 904 B), 11 `FIRED` lines, `baseline re-run: 35 checks, 0 failures`. Every expected invariant string in the proposal's table matched the live run exactly (A1, B1, B2, D1, D4, D6, D7 lines). **No mismatch, so no blocking finding from the pack.**

**Shared tooling.** `python -I -B scripts/payload_kit.py selftest` → `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`, exit 0. **No generator, no splice, no `cert` line and no out-of-repo compile certificate exist this round**, and I confirm that is consistent with what `proposal-r2.md` actually contains: it ships no payload source, no PRE/INS/POST accounting, and states at "Proposed changes" that no candidate bytes exist. Consequently the Overfull-`\hbox`-above-2pt scan and `build_check.py` are **not applicable** and I ran neither. `citecheck.py` **not applicable** (0 `\cite` in the DRAFT, `bib/` unmodified, no BibTeX entry added or changed) — so **no literature was independently verified, because no literature claim is made**. `label_index.py` not applicable (0 new labels).

**Guard run, reproduced independently.** I extracted both DRAFT fences, converted to CRLF bytes in memory, and ran `payload_kit.guards` with `closer_token = b"Problem~A remains OPEN"` and `K.chapter_labels()`:

| block | guards | closer-token count | process words | non-ASCII |
|---|---|---|---|---|
| r2 DRAFT (1,986 B) | `[]` **CLEAN** | **1** | none | **0** |
| r1 DRAFT (1,430 B) | `['start','closer-count','process-language']` | 0 | `['round']` | 0 |

Exactly as reported. The r1 `start` failure is the marker line inside the fence (`cfg.start = b'\paragraph{'`); the r1 `process-language` failure is caused by the word **"round"** in `DRAFT - not for integration in round 1`, confirmed against `PROCESS_WORDS` (which includes `round`) — so stripping the marker is sufficient, as the researcher asked me to confirm. I also ran `K.positive_controls` on both: **21 injected controls, 0 dead** (every mutation is flagged by `guards`), so the guard result is not vacuous. DRAFT hygiene: 1,952 chars / 34 lines, pure ASCII, `\[ \]` balanced 1/1, `\( \)` balanced 9/9, no line over 79 chars, longest inline-math body 43 bytes (limit 90).

**Independent re-derivation (my own convention: 3×3, different matrices, my own symbols).**

*F1 — the resolvent law.* With `M = A+G`, `Q = M^{-1}`, generic non-commuting `A, Bd, G` and antisymmetric `N`:
- `d/de(A+G+ε(Bd+G))^{-1}|_0 + Q(Bd+G)Q = 0` — **TRUE**. The law holds with no commuting hypothesis.
- The r1 bare form `-Q·Bd·Q` leaves residual exactly `-Q·G·Q ≠ 0` — **TRUE** (teeth confirmed; this is the F1 defect, quantitatively real).
- `O(ε²)` coefficient `= -V Q_0 V Q_0 ≠ 0` — **TRUE** (truncation not exact).
- `-Q[N,M]Q = [N,Q]` for `Q = M^{-1}`, with `[N,M] ≠ 0` — **TRUE**.
- **The corpus correspondence.** With the corpus's `δQ/ε = [N,Q] - QδgQ` and `V = [N,M] + δg`: `δQ/ε = -Q V Q` — **TRUE**; and the resolvent derivative of `(M+εV)^{-1}` reproduces the corpus `δQ/ε` entry-for-entry — **TRUE**. So claim (a) ("the corpus record and the resolvent law agree in form") is **verified**, not inherited.
- The load-bearing argument for `V = δD_X + δg` on *this* edge is independent of the corpus instance and is sound: appH L2577 defines `g = ξ^{-1}G^*G` with `G` a gauge function of the fluctuations, and L2578 states the kernel is `Q_{X,g}` with `G = G_X`, so a change of `X` moves both summands. ✓
- The honesty caveats are accurate: I confirm the researcher did **not** re-derive the corpus's `δP` combination, and did **not** claim the orbit-rotation `V` equals this edge's `V`. I checked the two corpus expressions for `δP` (L2595 displayed versus L2597 "in place of") and they are **not** reconcilable from the material available without the definitions of `N_χ`, `L_s` and `i ad_χ`; the proposal correctly claims only the two facts it lists and disclaims the rest.

*F2 — the density split.* Symbolically, 3×3, fully generic symmetric `C_0`, symmetric `C_p`, antisymmetric `Ξ`, **symmetric** symbolic `W`, first-order truncation of both factors:
- split `= C_p + [C_0,Ξ] + {W,C_0}` — **TRUE**.
- `W = 0` recovers the corpus split at appH L2911 **exactly** — **TRUE**.
- two-state cancellation with the density present — **TRUE**.
- state-dependent density leaves residual exactly `-{δW,C_0}`, and it is **nonzero** — **TRUE** (explicit entries `[-c13·dw, -c12·dw]`, …). The Reading-B teeth are real.
- `[C_0,Ξ]` and `{W,C_0}` both symmetric — **TRUE** *for symmetric `W`*.

*Numerically* (scipy `expm`, exact exponentials, `h=1e-6`, my matrices): `|fd − target| = 2.07e-09` for `M_e = e^{εW}` and `1.74e-09` for `M_e = I + εW` — the first-order split is **insensitive to the exponential-versus-linear choice**, which strengthens the model. Density-omitted residual `7.07e+01`, ratio `3.4e10`. So the pack's `r0 > 100r` threshold with `r=1.36e-08`, `r0=1.80` is a **loose floor, not a tuned margin** — I answer the researcher's question 2: fair.

*Controls have teeth — I injected my own perturbations rather than trusting the docstring.* The pack's self-test covers 11 perturbations but directly fires only 5 of the 10 teeth controls the proposal names (`B2, C2, D3, D6, E1b`). I perturbed the other five myself, in memory:

| injected perturbation | control | result |
|---|---|---|
| `V := 5·I` (commutes with `M`) | B0 | **FIRES** |
| `δD := 0, δg := 0` (`V=0`, `c₂` vanishes) | B3 | **FIRES** |
| `N := I` (`[N,M]=0`) | B4 | **FIRES** |
| `W := 0` (density-omitted residual → 0) | D7 | **FIRES** |
| tolerance `1e-6 → 1e-30` | D7 | **FIRES** |
| `θ` made symmetric | E2 | **FIRES**; restored baseline passes |

**0 dead controls.** `C4b` is a hardcoded distinct-matrix check (`diag(1/4,1/2)` versus `[[0,1/8],[1/8,1/3]]`) — structurally non-vacuous. `D1, D2, D4, D5` are hardcoded identities I re-derived independently above.

**Rule 7 audit — every number and line reference.** Machine-checked against live bytes or a re-run: `35 checks / 0 failures` ✓; `11 perturbations / 0 dead` ✓; `23` kit controls ✓; appH sha256 prefix `360180a3` and 1,820,239 B ✓; stem `9` ✓; anchor `1` ✓ at L3702 ✓; **30** `.tex` files under `chapters/` ✓; `(ST1)(ST2)(ST3)` **0** tree-wide ✓; `(S1)`/`(S2)` **13/9** in appH ✓; **11** occurrences of `(H<n>)` in appH ✓ (all at L3735, all plain parenthesised text, not math); `3735 − 3702 = 33` ✓; `1.36e-08`, `1.80`, `1.27e-08` ✓; r1 pack `20 checks` ✓ (re-run); all six quoted sha256/byte pairs ✓; sympy `1.14.0` ✓ (live); `rank_post336: 2`, `state: untried`, `closure_relevance: gate` at frontier L5925/5936/5938 ✓; ch17 L720–752 eight-item set ✓; `Next free ledger ordinal 234; next proposal ID 327` ✓ (ledger L9987); 323/324 slug precedents at ledger L9952/L9958 ✓; `review-r1.md` L159 ("I ran no build this round because no candidate bytes exist") ✓ and L162 ("I recommend the researcher not integrate in the same round as the F1/F2 fixes if the fixes change the mathematics") ✓; 325/326 baseline `total 1, > 2.0pt 0, max 0.245pt` ✓ (ledger L9969, L9980). **All 48 `appH` line references, 4 `ch17`, 2 `frontier` and 2 `ledger` references are in range**; I printed the first line of each of the 24 distinct appH ranges and checked content. Two content mismatches found — **N2** and **N7** below. **No invented number and no invented citation.**

**Corpus verification (read verbatim, not inherited).** L16–17 status ✓; L2577–2578 `Q_{X,g}` definition and `G=G_X, ξ=1` ✓; L2586–2597 the corpus first-order kernel change, including L2597 verbatim *"in place of \(\epsilon\,[N_\chi,\mathsf D_x+\xi^{-1}\mathsf G_x^*\mathsf G_x]\) for the gauge term about \(X\)"* ✓; L2909–2914 the state/cut split with L2911 exactly `dC_ε/dε|_0 + [C_0,Ξ]` ✓; L3096 `C_0` = *"the covariance of the vacuum of the constant block"* ✓; L3596–3597 induced density as one-particle-space data ✓; L3602–3604 and L3694–3696 the scoped absences ✓; L3657–3659 `div(θ_0b)=½θ_0F`, `F=dA`, *"determined by the background curvature alone"* ✓; L3702–3732 Missing step ✓; **L3735 read in full (6,894 chars)** ✓; L4487–4489 constant-block support ✓; L6843–6847 Dirichlet-to-Neumann and `Ψ_∓ ∝ e^{-Q_∓}` ✓; L7093–7113 the `ρ_D` record, and **L7113 verbatim**: *"The wedge is a region of the chart of the Poisson limit, which uses Assumption~\ref{ass:dictionary}, and its identification with a region of the emergent spacetime uses Assumption~\ref{ass:emergent-op}."* ✓ — the researcher's new reason (iii) is real and is the decisive one.

**The two whitespace-collapsed probes.** Confirmed as the researcher warned: *"determined by the background curvature alone"* and the one-particle-space phrase both return **raw count 0, collapsed count 1**, because appH wraps them across CRLF lines. A hand re-run against raw bytes reads 0; that is not a missing record. ✓

## Findings

**Both r1 majors are CLOSED.** F1: the resolvent law is correct, the corpus correspondence is verified by me rather than asserted, the re-classification of `-Q_0(δD_X)Q_0` as the `δg=0, N_χ=0` instance is right, and the r1 pack docstring (L16–17, which I read) does already state `d/deps Q_X = -Q0 (dD_X + dg) Q0`, so the reconciliation is accurate. F2: Reading A is corpus-forced by L3596–3597 and L3657–3659 (both verified verbatim), the split, the `W=0` recovery and the state-dependence teeth all re-derive independently, and the model-conditional boundary is stated strongly enough. **All of F3–F10 are closed**: F3 scoped with L7093–7113 / L6843–6847 named as leads and three reasons given (I verified reason (iii) at L7113); F4 `C_0` vs `Q_{X,g}` recorded as part of (H2); F5 Gaussian order added (r1's scope list at L419–422 did omit it — confirmed); F6 displayed derivative disambiguated to `dC^{state}` and corpus spellings used; F7 closer is the corpus idiom with token count 1; F8 anchor relocated to the unique L3702 anchor; F9 marker stripped and outside the fence; F10 recorded honestly as diagnostic, with the derivation-first subordination stated.

**N1 — minor (required). Location:** proposal §2 "The model" block and the round-2 sub-lemma; claim-table rows 7, 8; the DRAFT clause *"where \(W\) is the induced density of the graph restriction"*.
**Finding:** The formula `{W, C_0}` requires `W` **symmetric**, and nowhere is that stated. `Ξ` is specified "real antisymmetric, as at appH L2909–2914", but `M_e = 1 + εW` carries no property.
**Reason:** I derived and verified the gap two ways. Symbolically, for non-symmetric `W` the anticommutator form **fails** while `W^T C_0 + C_0 W` **holds**. Numerically with exact exponentials: `|fd − (C_p+[C_0,Ξ]+{W,C_0})| = 6.87e+01` versus `|fd − (C_p+[C_0,Ξ]+W^T C_0 + C_0 W)| = 2.77e-09`. The general first-order term of `M_e^T C_e M_e` is `W^T C_0 + C_0 W`; the two coincide only when `W = W^T`. Claim row 8 ("both cut-side terms are symmetric — established within the model (D2)") is true only because the pack chooses `W = diag(w1,w2)`, and D2 never exercises a non-symmetric weight. A covariance change must be symmetric, and `W^T C_0 + C_0 W` is; `{W,C_0}` is not, for general `W`.
**Required action:** Add the clause, or generalise the term. No new physics (snippet below). The headline cancellation is **unaffected** — it rests only on `W` being shared, which is corpus-anchored — so this is minor; but the DRAFT ships `{W,C_0}` and would propagate the gap into any future integration.

**N2 — minor (required). Location:** proposal §1 "Why `delta g != 0` here", line ~197.
**Finding:** *"`appH` L2582–2583 states that the kernel of the two preceding paragraphs is `Q_{X,g}` with `mathsf G = mathsf G_X` and `xi = 1`"* — wrong line.
**Reason:** I grepped appH for "two preceding paragraphs": the sentence is at **L2578**, verbatim *"The kernel of the two preceding paragraphs is \(Q_{X,g}\) with \(\mathsf G=\mathsf G_X\) and \(\xi=1\)."* L2582–2583 is the unrelated display `\mathsf D_x=L\,\Pi,\ \mathsf G_x^*\mathsf G_x=L(1-\Pi)`. The substance is correct and is cited correctly as L2577–2578 two sentences earlier, so this is a navigation error, not a mathematical one — but Rule 7 covers line references and an integrator sent to L2582 would not find it.
**Required action:** Change to **L2578** (or L2577–2578).

**N3 — minor (required). Location:** Result box item (2), lines ~58–60; §2 "Teeth, and the Reading-B counterexample"; Decisions Taken D3.
**Finding:** *"a state-dependent density leaves residual `-{δW,C_0} != 0` (D6), **i.e. Reading B would break the cancellation**"* overstates what D6 shows.
**Reason:** D6 excludes a density that **differs between the two states**. It does not exclude *booking* the density on the state side. I checked the bookkeeping invariance: if `W` is shared, then under state-side booking the lifted side is `-Q_0(δD_X+δg)Q_0 + {W,C_0}` and the prepared side is `dC^prep + {W,C_0}`, so the matching condition reduces to the **same** `-Q_0(δD_X+δg)Q_0 = dC^prep`. Reading A and state-side booking give the same condition. What Reading A actually buys is that the *stated lifted side* is complete, and that follows from `W` being one-particle-space data of the lifted algebra (L3596–3597) determined by the background curvature alone (L3657–3659) — a corpus argument I verified, not from D6. Note claim row 12 is already correctly worded ("Reading B (**state-dependent density**)"), and the supplied ledger record text does not repeat the overstatement; only the prose does.
**Required action:** Replace the "i.e." clause with the accurate statement (snippet below). The *decision* (Reading A) stands and is sound.

**N4 — trivial (required). Location:** proposal §1 "What is *not* claimed", line 227.
**Finding:** Typo: *"`eps[N_chi, mathsf D_x] - exi^{-1}[mathcal L_s, ...]`"* — `exi` should be `xi`.
**Required action:** One-character fix. (I scanned for other `exi` occurrences; all others are substrings of "existing"/"exit"/"exactly".)

**N5 — minor (required). Location:** the supplied ledger record text.
**Finding:** The **D8 label collision is not carried in the record text.** The record runs from "## 327-…- ACCEPTED" through "Milestone: none." and never mentions `(H1)`–`(H3)` colliding with the corpus's `(H1)`–`(H4)`.
**Reason:** The collision is real — I read appH L3735 in full and it verbatim contains *"The scope of the rank-\(4\) derivation is four hypotheses: (H1) a unital symbol map … (H2) product-level consumption of the dictionary … (H3) the commutator identity exact on the class … (H4) \(\Theta\) nondegenerate on the class"*, with all 11 `(H<n>)` occurrences in appH on that single line, 33 lines after the anchor. Under disposition (b) the package is recorded **by slug only**, so the ledger record *is* the durable artifact; a future integrator reading the ledger rather than the proposal folder would miss the flag. The researcher's own justification ("recorded where a future integrator will see it") does not hold for a by-slug record.
**Assessment requested by the dispatch:** the collision does **not** affect the conditional sub-lemma's validity — it is a notation overlap in a future insertion, not a mathematical conflict, and the two hypothesis sets are about different objects (rank-4 symbol-map derivation versus state identification). It **must** be recorded as a caveat in the ledger. I agree with D8's recommendation to spell the hypotheses out in words rather than renumber: `(ST1)–(ST3)` are verified free (0 occurrences across all 30 `.tex` files), while `(S1)`/`(S2)` are not (13/9 in appH), and bare labels in this neighbourhood are demonstrably ambiguous.
**Required action:** Append one clause to the record text (snippet below).

**N6 — trivial. Location:** proposal "Special instructions", item 4, lines ~1012–1013.
**Finding:** *"r1's control list named `D1b`, which does not exist in the r2 pack — the r2 equivalents are `D3` and `D6`"* mis-maps. I read `verify_327_r1.py` Part D: r1's `D1`/`D1a`/`D1b` are the canonical-density and Hessian-cancellation checks with the symmetric-contraction teeth, and their r2 equivalents are **`E1`/`E1a`/`E1b`** (all present, `E1b` already in the teeth list). `D3`/`D6` are *new* teeth for the F2 density model, not equivalents of `D1b`.
**Required action:** Correct the mapping to `E1b` (or delete the sentence). Bookkeeping only.

**N7 — trivial (optional). Location:** Decisions Taken D5.
**Finding:** D5 records that the general law needs `δg` to exist and be `ε`-differentiable "as part of (H1)'s differentiability clause". But (H1) is the *prepared state's* hypothesis (`ω_prep` quasi-free with `C^prep_e` differentiable); differentiability of `δD_X, δg` is a *lifted-side* requirement. The placement is imprecise. The substance is fine — in the Darboux-lift setting the construction is first order in the background gradient, so this is standing setting rather than a new hypothesis — and the researcher explicitly invites me to overrule.
**Required action:** None required; optionally re-word to "a standing requirement of the lifted side, already implied by the first-order Darboux setting".

**No blocking finding. No `PRIOR-CLAIM-ERROR`:** the `δg` defect lived only in the un-integrated r1 proposal; I re-checked every integrated passage the package touches (appH L2588–2597 used not contradicted; L2911's split recovered exactly at `W=0`; L3096; L3557–3634; L3636–3700; L4487–4489) and none is contradicted.

**D8 assessment (requested).** Real, verified verbatim, notation overlap only, does not affect sub-lemma validity, and must be recorded in the ledger (N5). It does not block anything this round.

## Scope of what is established

**Proved (exact; re-derived by me independently of the pack, in my own 3×3 convention and cross-checked numerically with exact matrix exponentials).**
- The resolvent law `d/dε(M_0+εV)^{-1}|_0 = -Q_0VQ_0`, exact, no commuting hypothesis, with `O(ε²)` coefficient `-VQ_0VQ_0 ≠ 0`.
- The conjugation identity `-Q[N,M]Q = [N,Q]` for `Q=M^{-1}`, with `[N,M] ≠ 0`.
- That the corpus record `δQ = -Q_x δP Q_x` has the resolvent shape with `V = [N_χ,M] + δg`, entrywise — i.e. claim (a) is **established**, and the corpus never differentiates `D_x` alone in the instance it records (L2597 verbatim).
- That `-Q_0(δD_X)Q_0` is correct **only** in the `δg = 0, N_χ = 0` instance, with residual exactly `-Q_0(δg)Q_0 ≠ 0` otherwise.
- The density split `C_p + [C_0,Ξ] + {W,C_0}` **for symmetric `W`**; the exact `W=0` recovery of appH L2911; the two-state cancellation; and that a state-*dependent* `W` leaves residual `-{δW,C_0} ≠ 0`.
- Every number and (with two exceptions, N2/N6) every line reference the proposal quotes.
- The DRAFT passes the shared kit's guards CLEAN with 21 live positive controls and 0 dead; the r1 block fails `start`, `closer-count`, `process-language`.

**Conditional (holds only under the stated hypotheses).**
- The reduction holds under (H1) quasi-freeness with `ε`-differentiable covariances of `ω_prep` on the lifted cut algebra, (H2) a shared `ε=0` covariance `C_0` **together with the identification of `C_0` with the restriction of `Q_{X,g}`**, (H3) a shared cut dressing `Ξ` **and a shared relabelling Jacobian density `W`**, and the well-definedness precondition that both states live on the same lifted cut algebra. **(H1) is unproved and is the corpus absence**; (H2) and (H3) are inputs; (H3)'s *exhaustiveness* (that no third cut-side first-order datum exists) is not shown.
- The explicit form `{W,C_0}` is **model-conditional**: the model `P_e = M_e O_e` is a modelling choice the corpus does not write, and it additionally needs the symmetry clause of N1. What is corpus-anchored is *state-independence of `W`*, hence the cancellation. The proposal keeps these apart correctly, and I confirm the honesty limit in §2 is stated strongly enough (answer to the researcher's question 3: rows 6–9 and 11 are at the right strength).
- First order, Darboux / Hilbert–Schmidt class, `b` smooth, Euclidean section, **Gaussian order**.

**Open / not established.** `dC^prep/dε|_0` is **not computed**; `ω_prep` is **not constructed** on nonconstant backgrounds in the Darboux-lift setting; `ω_lift = ω_prep` is **not established**; sub-problem 1's STATE clause remains **OPEN**; Problem A is **not** advanced toward deriving `ass:dictionary`. The proposal states all of this explicitly; I found no overclaim of closure anywhere in it (machine-scanned: every "closes" occurrence is negative, row 19 reads "not claimed (false)").

**DERIVED or PROGRAMME-CONDITIONAL: PROGRAMME-CONDITIONAL.** Nothing here is DERIVED. `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.` Per CLAUDE.md rule 3 a conditional result closes no problem, and the standing caveat (appH L3719–3721) means even a sub-problem 1 closure would not meet the Problem A item. No label change is proposed or made. **Spacetime and the metric remain emergent**; nothing in the package or the DRAFT makes them fundamental, so no `REJECT` trigger applies.

**No-go content: none.** This is a positive-aimed conditional reduction. Reading A's exclusion of a state-*dependent* density is the resolution of an internal ambiguity in one hypothesis, **not** a no-go ruling out a class of routes the manuscript keeps open; the proposal says so and I agree.

**Relaxations that could still favour the infrared / full-GR derivation**, ranked as I judge them (a scoping statement, not research origination):
1. **Compute `dC^prep/dε|_0`, or construct `ω_prep`** — the single object and the upstream gating problem. Most promising. The researcher's new scoping is correct and I verified it: the nearest corpus material (appH L7093–7113, L6843–6847) is **not** route-(b)-consumable, because L7113 states the wedge chart *"uses Assumption~\ref{ass:dictionary}"*. Avenue 1 therefore needs a construction that does not consume the assumption.
2. **Establish (H1)** — quasi-freeness with `ε`-differentiable covariances on the lifted cut algebra. Second most promising; it gates avenue 1 and carries the corpus absence. At Gaussian order the half-space record (appH L6843–6845: *"Two Gaussian half-space integrals prepare the same state if and only if \(Q_+=Q_-\)"*) suggests quasi-freeness may be provable rather than assumable.
3. **Replace the model `P_e = M_e O_e` with a derived restricted covariance**, i.e. a corpus or derived statement of the lifted restriction **with** the density factor — and close N1's symmetry clause. This is now the cheapest remaining correctness item and would upgrade claim rows 6–9 from *model* to *established*, but it removes an input from a conditional reduction rather than deriving the missing step, so under the 2026-11-20 directive it ranks below 1 and 2. It is a sub-task of avenue 5, not an avenue of its own — I agree with the researcher's placement.
4. **Establish (H2)** — that the lifted `ε=0` covariance and the constant-block prepared state's covariance are the same object (`C_0` at appH L3096/L2914 versus `Q_{X,g}` at L2577). Discharges a hypothesis rather than a notational cleanup (F4).
5. **Establish (H3) exhaustiveness** — that the cut-side first-order data is exhausted by `Ξ` together with `W`. Narrowed this round: the density half is corpus-anchored as state-independent, so only exhaustiveness remains.
6. **Beyond first order** (separate edge `A.beyond-first-order-algebra-all-orders`).

Within-core routes could relax **(H2)** (the `C_0`/`Q_{X,g}` identification is the most likely to be dischargeable from the 325 construction's constant-block reduction, appH L4487–4489) and the **model-conditional element of (H3)** (a derived graph-restriction covariance). I do not originate that research. The researcher's derivation-first ranking (avenues 1 then 2, with 3–5 below them and no avenue whose only plausible outcome is a further bounded no-go) is correct and I endorse it.

## Recommended disposition

**(b) — record by slug, no manuscript edit. This is the right call, and I require it rather than merely permitting it.** Reasons, in order of weight: (i) r2's F2 resolution introduces a **model-conditional** element (claim row 6) whose explicit form additionally needs the symmetry clause N1, so integrating a paragraph whose cut-side term rests on a model the corpus does not write would be a larger commitment than the result supports; (ii) the headline object `dC^prep` is unconstructed, so the paragraph's right-hand side is absent; (iii) under the 2026-11-20 derivation-first directive a diagnostic paragraph adds text to appH without advancing the derivation, and the reduction's payoff arrives when `dC^prep` is in hand and can be recorded *together with* the object it matches; (iv) clean precedent — 323 and 324 are recorded at ledger L9952 and L9958 as *"ACCEPTED (… no manuscript edit; not integrated)"*, by slug, consuming no ordinal. **Ordinal 234 stays free**, consistent with ledger L9987 (*"Next free ledger ordinal 234"*), and the supplied record text follows the 323/324 heading format (slug, no ordinal), is pure ASCII (3,378 B, 0 non-ASCII bytes) and CR-free.

I note for the record that the frontier's own success criterion (L5942) does name *"a precise sub-lemma such as first-order covariance matching of the prepared state's two-point function on the lifted algebra"*, so this package is not off-mission; it is simply not yet worth a manuscript paragraph while its cut-side term is a model and its right-hand side is absent. **Do not consume ordinal 234** unless an integration occurs. If a later round integrates, the full out-of-repo compile certificate is a precondition against the 325/326 baseline `total 1, > 2.0pt 0, max 0.245pt`, and the integrator must re-verify the anchor against the **working tree**, not `HEAD`.

## Milestone assessment

**None. Routine.** Fresh assessment against `MILESTONE.md` triggers 1–5 (not inherited from r1):
- **Trigger 1** — does not fire. No remaining step is derived; `dC^prep` is neither constructed nor computed and the result is explicitly conditional.
- **Trigger 2** — does not fire. No new no-go rules out a class of routes the manuscript keeps open; the Reading-A resolution is an internal ambiguity fix (see N3).
- **Trigger 3** — does not fire. No merged or accepted claim is wrong; the `δg` defect lived only in the un-integrated r1 proposal and I verified no integrated passage is contradicted.
- **Trigger 4** — does not fire. No status, priority or completion-classification change is proposed or made, and none is warranted.
- **Trigger 5** — does not fire. No structural change to the NAMCG core; no scope change making a critical-path dependency optional; spacetime and the metric remain emergent.

Per the 2026-10-14 directive a bounded conditional sub-lemma is **not** a `BREAKTHROUGH`, and I flag none: this is a correctness fix plus a hypothesis completion, the lowest-weight outcome class under the derivation-first directive. My `ACCEPT WITH REQUIRED REVISIONS` is a review verdict, not merge approval; only the author merges.

## Corrected snippet

No new physics and no new assumption is needed for N1–N4 or N6; the one clause added in N1 makes an implicit property of a density weight explicit.

**S1 (N1) — the symmetry clause.** In §2 "The model", replace *"`O_e` the cut dressing (`Xi` real antisymmetric, as at `appH` L2909–2914) and `M_e` the induced-density weight."* with:

```
`O_e` the cut dressing (`Xi` real antisymmetric, as at `appH` L2909-2914) and
`M_e` the induced-density weight, `W` symmetric: a density weights the
one-particle inner product, so it acts as a symmetric multiplication
operator in the graph basis. The cut-side term is then `{W, C_0}`; for a
weight not assumed symmetric the correct first-order term of
`M_e^T C_e M_e` is `W^T C_0 + C_0 W`, which is symmetric and reduces to
`{W, C_0}` when `W = W^T`.
```

And in the DRAFT, change *"where \(W\) is the induced density of the graph restriction"* to *"where \(W\) is the symmetric induced density of the graph restriction"*; and in claim row 8 append *"(for symmetric \(W\); D2 uses the pack's diagonal \(W\))"*.

**S2 (N3) — the Reading-B clause.** In the Result box, replace *"a *state-dependent* density leaves residual `-{δW, C_0} != 0` (**D6**), i.e. Reading B would break the cancellation"* with:

```
a *state-dependent* density leaves residual `-{delta W, C_0} != 0`
(**D6**), so the cancellation is not robust to a density that differs
between the two states. Reading A is what the corpus forces: `W` is
one-particle-space data of the lifted algebra and is determined by the
background curvature alone, so no state can change it; booking it on the
state side instead would leave the stated lifted side
`-Q_0(delta D_X + delta g)Q_0` incomplete, since the matching condition
itself is unchanged when `W` is shared.
```

**S3 (N2) — the line reference.** Replace *"`appH` L2582–2583 states that the kernel of the two preceding paragraphs is `Q_{X,g}` with `mathsf G = mathsf G_X` and `xi = 1`"* with *"`appH` L2578 states that the kernel of the two preceding paragraphs is `Q_{X,g}` with `mathsf G = mathsf G_X` and `xi = 1`"* (the sentence is at L2578; L2582–2583 is the `\mathsf D_x = L\Pi` display).

**S4 (N4) — the typo.** `exi^{-1}` → `xi^{-1}` (proposal line 227).

**S5 (N6) — the ledger caveat.** Append to the supplied record text, before the final `Status:` sentence:

```
Forward-looking caveat recorded (D8): this package's hypothesis labels
(H1)-(H3) collide with the corpus rank-4 hypotheses (H1)-(H4) at appH
L3735, 33 lines after the proposed anchor at L3702; all 11 occurrences
of the form (H<n>) in appH are on that line, (ST1)-(ST3) occur 0 times
across the 30 .tex files under chapters/, while (S1)/(S2) are not free
(13/9 occurrences in appH). Any future integration must spell the
hypotheses out in words or rename them. Not a defect this round: no
manuscript text is proposed.
```

**S6 (N6, second part) — the control-mapping note.** Replace *"r1's control list named `D1b`, which does not exist in the r2 pack — the r2 equivalents are `D3` and `D6`"* with *"r1's `D1`/`D1a`/`D1b` (canonical density and Hessian-cancellation teeth) are the r2 pack's `E1`/`E1a`/`E1b`; `D3` and `D6` are new teeth for the round-2 density model."*

Relevant absolute paths: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\327-a-lifted-versus-prepared-state-identification\proposal-r2.md`, `...\proposal-r1.md`, `...\review-r1.md`, `...\verify_327_r2.py`, `...\verify_327_r1.py`, `...\output_verify_327_r2.txt`, `...\output_selftest_327_r2.txt`; `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex`; `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\ch17-agenda.tex`; `C:\Users\redgi\Projects\namcg-lab@gpu\reports\graph\frontier.yaml`; `C:\Users\redgi\Projects\namcg-lab@gpu\reports\ledger.md`; `C:\Users\redgi\Projects\namcg-lab@gpu\scripts\payload_kit.py`; `C:\Users\redgi\Projects\namcg-lab@gpu\MILESTONE.md`.