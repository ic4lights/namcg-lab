VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

Explicitly: **FLAGS: none** and **MILESTONE: none**. No `LABEL-CHANGE-PROPOSED` (no problem status, priority or completion classification is changed or proposed), no `AUTHOR-DECISION`, no `RESEARCHER-DECISION`, no `BREAKTHROUGH`, no `SME-CONSULT`, no `PRIOR-CLAIM-ERROR`.

---

## Verdict

ACCEPT: the round-2 payload closes all three round-1 majors — the adjoint symbol `V` is now defined in the same display and its divergence vanishes identically (verified for all four `μ` against a *general* antisymmetric `θ_0`, with a firing control), the formerly vacuous control B4b has teeth against three distinct injected errors, and both omitted stale-passage records are present with quotes I confirmed byte-for-byte against the live tree — and I found no new blocking or major defect on independent re-derivation.

## Source reading

**digest + targeted reads. I did NOT perform a literal full scan of `chapters/`.** Per CLAUDE.md rule 4 I therefore state "digest + targeted reads" and make no full-scan claim. Protocol 3(a) is **UNDISCHARGED** for this item: the scan-due ordinal is 233 and the last literal full scan was ordinal 222 (review `gk310`), as recorded in `reports/ledger.md` L9974-9975 and re-pinned by `post335_bookkeeping` in `reports/graph/frontier.yaml`. The chunked-scan-agent option remains an open carried author question, not something I can discharge. I substituted the strongest available evidence: full reads of every passage the payload inserts into, edits, or relies on, plus tree-wide contradiction greps (below). The substitute is not a full scan and I do not represent it as one.

Digest state: `scratch/digest.md` read for navigation; the tree is permanently dirty (`dirty-chapters: yes` is expected under the 2026-10-15 directive), so `make_digest --check` is vacuous as a freshness witness and I re-hashed the pins directly against the live bytes instead (see Checks).

**Read in full this round:**
- `C:\Users\redgi\Projects\namcg-lab@gpu\CLAUDE.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\MILESTONE.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\326-a-darboux-lift-relaxation\proposal-r1.md` (816 lines)
- `…\review-r1.md` (302 lines)
- `…\proposal-r2.md` (1023 lines)
- `…\payload_src_326_r1.tex`, `…\payload_src_326_r2.tex`
- `…\make_payload_326_r2.py` (198 lines)
- `…\scripts\payload_kit.py` (517 lines, `C:\Users\redgi\Projects\namcg-lab@gpu\scripts\payload_kit.py`)
- `…\output_verify_326_r2.txt`, `…\output_payload_r2.txt`, `…\output_cert_r2.txt`, `…\output_cert_r1.txt`, `…\output_payload_r1.txt`

**Read by range (targeted, every passage relied on):**
- `chapters\appH-microscopic-proofs.tex`: L8-25 (Problem A ledger label), L2280-2295 (Jordan difference L2285, `ad^X_μ` L2290), L2300-2339 (L2312-2317 and L2332 cut-dependence records), L2503-2526 (L2516 `i ad_χ` remainder), L2985-3016 (L3001-3003 centre theorem and the flux caveat, L3011, L3014, L3033), L3552-3671 (the whole integrated 325 payload and the Missing-step block), L9952-9969
- `chapters\ch06-entanglement-equilibrium.tex`: L155-182
- `chapters\ch17-agenda.tex`: L700-769
- `reports\ledger.md`: L9922-9976 (live ordinal series tail)
- `reports\graph\frontier.yaml`: `post335_bookkeeping`, `next_1`/`next_2`, `sibling_claims_post335`, `upstream_gating_post335`
- `verify_326_r2.py`: L46-115, L150-310, L664-733, plus the complete r1→r2 diff (which covers every changed line)

**Tree-wide greps run:** `carried along`, `need not be carried`, `selection-based`, `under a selection taken as`, `electric centre`, `centre of the subalgebra`, `any Darboux tuple`, `orbit-invariant`, `div V`, `relabelled` / `relabelling`, and a bare-`V` scan of appH L3540-3640 to confirm the round-1 undefined-symbol defect cannot survive into the integrated text.

## Claim under review

**Round-2 claim (package 326, claim 12b + the corrected adjoint passage).** For a Darboux tuple on the gauge orbit of the constant block, with `G` arbitrary rather than the `S_h`-minimiser, the five ingredients of the 325 construction (slice, cut, canonical momenta, state, centre) transport to the nonconstant background with **no selection input**; and specifically, the integration by parts of the dressed derivative `D^G_μ` against the flat density produces at first order the formal adjoint

  `−i θ_0^{αβ} ∂_α σ^μ ∂_β − iε div V`,  `V_β = θ_0^{αβ}θ_0^{μν} ∂_α b_ν`,

whose second term vanishes identically, so the adjoint is `−D^G_μ` at first order and the boundary term is the dressed normal electric flux, holding formally and modulo generators that vanish on the boundary.

**Original target.** Problem~A, route (b) Missing-step sub-problem 1: "constructing that algebra on nonconstant backgrounds, with its slice, canonical momenta, state and centre" (`chapters\appH-microscopic-proofs.tex` L3647-3648). Sub-problem 2 is the matrix-to-modular map.

**Status (verbatim from the problem-ledger appendix, `chapters\appH-microscopic-proofs.tex` L15-24):**

> `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.`
> `Completion: PROGRAMME CONDITIONAL. The target is the Problem~A item`
> `of Section~\ref{sec:ch17-done}: Assumption~\ref{ass:dictionary}`
> `derived, or the chains of the other critical-path problems re-derived`
> `without invoking it. Neither is achieved; the general`
> `matrix-to-modular map, a sub-problem of the second for the chains`
> `that use the algebra of Definition~\ref{def:rhoD}, remains unproved.`

The scope qualifier is part of the label and is not normalised away anywhere in this review: Problem A is **OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL**, and the proposal does not touch it.

**Claim classification.** Established identity (the `div V = 0` vanishing and the resulting adjoint reduction) *within the stated first-order, Hilbert–Schmidt, Darboux class*; the ingredient transport is a **conditional** result whose conditions (smoothness of `b`, bounded-`R` uniformity, first-order truncation, Darboux/HS restriction) are stated but **not themselves derived**. The package's headline — upgrading 325's ingredient-(v) warrant from "Transported, not derived" to derived-within-class — is a *package claim classification*, not a problem status/priority/completion label, and therefore does not trigger `LABEL-CHANGE-PROPOSED`.

## Checks performed

**Reproduction pack re-run in full on the round-2 bytes** (the round-1 certificate is void; every hash below is freshly computed, not inherited):

| Check | Result |
|---|---|
| `verify_326_r2.py` | 65 checks, **0 FAIL**; output byte-identical to `output_verify_326_r2.txt` (sha256 `c104357a…`, 7,368 B) |
| `make_payload_326_r2.py` | CLEAN; **exactly 22 CTRL-FIRED, 0 DEAD**; G1 stem 9 / anchor 1 with the raising control firing; G2 escape-survival YES; G3 and new G4 both with perturbation controls firing |
| PRE pin vs live tree | `c676abd35f9cfce817b9fcf0df7046170e57ef8e`, 1,816,389 B — **matches** the live `chapters\appH-microscopic-proofs.tex` |
| INS | sha1 `85b9bdba…` / sha256 `ec421240…`, 3,850 B, CRLF = 66 |
| POST | sha1 `7ce9687920da8d9e2a940f83c8ab94507ddb4cf1` / sha256 `360180a3…`, 1,820,239 B |
| POST = PRE + INS | **exact** (verified both as a byte slice and through the canonical `replace`) |
| Payload probe in live tree | **0 occurrences** — the r1 defect is not in the manuscript |
| Anchor | PRE line 3636 → POST line 3702; payload occupies POST lines 3636-3701 |
| Fresh out-of-repo compile certificate | **CERT PASS**, byte-identical to `output_cert_r2.txt` (sha256 `f5543dbc…`): `rc=[0,0,0,0]`; undefined citations 0, undefined references 0, multiply defined 0; bibtex warnings 0; **Overfull hbox total 1, >2.0pt 0, max 0.245pt**; 714 pages, 4,958,277 B; probe 1; `git diff --check rc=0`; control FIRED |
| `payload_kit.py selftest` | 23 positive controls, all pass |
| `citecheck.py` | **Not applicable** — the payload contains no `\cite` and `bib/` is unmodified. No citation claim is made or verified. |
| `scripts/build_check.py` | **Not run**, per dispatch (exclusive integrator step; it restores the tracked PDF). The out-of-repo certificate is the equivalent evidence. |

**Margin baseline.** Diffing `output_cert_r1.txt` against `output_cert_r2.txt` shows the *only* differences are the spliced-file hash/size (1,819,768 → 1,820,239 B) and the PDF size (4,958,131 → 4,958,277 B). The Overfull statistics are identical (total 1, >2pt 0, max 0.245pt), and the single pre-existing box sits at line 3205, far above the payload's insertion at POST L3636-3701. The right-margin discipline of the 2026-11-26 directive is satisfied: the payload adds no box above the threshold.

**Independent re-derivation (mandatory; the pack accelerates but never replaces this).** I re-derived the central object from scratch in `scratch\gk326r2\` (git-ignored, re-runnable):

1. `∂_α σ^μ = δ_α^μ + ε θ_0^{μν} ∂_α b_ν`, hence the coefficient of `∂_β` in `−i θ_0^{αβ} ∂_α σ^μ ∂_β` is `iθ_0^{μβ} + iε V^{(μ)}_β` with `V^{(μ)}_β = θ_0^{αβ}θ_0^{μν}∂_α b_ν` — **exactly the payload's `V`**. The symbol is no longer dangling; it is the dressed derivative's own ε-order coefficient.
2. `div V^{(μ)} = θ_0^{μν}θ_0^{αβ}∂_α∂_β b_ν = 0` because an antisymmetric tensor contracted with a symmetric Hessian vanishes. Verified **for all four μ with a general, non-block-diagonal antisymmetric `θ_0`** (my checks 1a/A3/B3), not only the corpus's `th1=θ_0^{12}`, `th2=θ_0^{34}` block form. The payload's `∂_α∂_β` versus my `∂_β∂_α` ordering is immaterial by Hessian symmetry.
3. Flat-density adjoint `= −D^G_μ − iε div V^{(μ)}` (A1/A2), reducing to `−D^G_μ` (A4), with generic-`V` teeth (A5/A6) so the reduction is not an artifact of a special `V`. The pack's D2 weighted convention is reproduced independently (B1/B2).
4. Injection teeth on my own adjoint script: wrong contraction, first-derivative-only formula, missing `d_b f`, and symmetrised Hessian each behave as they should (the last is correctly a no-op).
5. I reproduced the 325 centre/commutant projection content independently at a *different* size (H=5, dim V=3, rank D=2): centre `= P_V(range D)` exactly, principal angles 1, dim centre = rank D, commutant fields `= V ∩ W^⊥` to 2.22e-16.

**Round-1 finding re-verification.**

- **M1 (payload adjoint: undefined symbol `V`; the `-iε div V` term vanishes identically) — RESOLVED.** `V_\beta=\theta_0^{\alpha\beta}\theta_0^{\mu\nu}\partial_\alpha b_\nu` now appears in the *same display* as the adjoint (payload L38-41), and the vanishing is displayed with its reason (L43-49: "by the antisymmetry of `\theta_0` against the Hessian of `b`"). In-pack: B2b returns `['0','0','0','0']` for all four μ; the new control **B2c** proves B2b is not vacuous by contracting a generic matrix (`th1*Mg01 - th1*Mg10 + th2*Mg23 - th2*Mg32 ≠ 0`) and firing. The G3/S2 boundary caveat "formally and modulo the generators that vanish on the boundary" is verbatim in the payload, and its perturbation control fires. The closer is byte-identical to r1 and to the 325 closer.
- **M2 (control B4b vacuous) — RESOLVED.** B4b was rebuilt in place (verify L259-299) and now has teeth. I re-ran the three injections myself: wrong contraction → FAIL (formula 0, `agree False`); first-derivative-only formula → FAIL (`I*eps*th1*th2*y4*D(f,y1) + I*eps*th2**2*y2*D(f,y3)`, `agree False`); missing `d_b f` → FAIL (scalar `I*eps*th1*th2`, `agree False`); symmetrised Hessian → PASS, correctly, as a no-op. The `ok_nz = claimed2 != 0` guard makes vacuity impossible. B4b's reported value `I*eps*th1*th2*Derivative(f(y1,y2,y3,y4), y1)` matches my hand computation (`μ=2` ⇒ `T[2,c]` nonzero only at `c=3`; `d_a d_3(y_2 y_4)` nonzero only at `a=1`; `−iε T[1,0]T[2,3] d_0 f = iε th1 th2 d_0 f`). The count move 59→65 is honest: I diffed the two captures and account for every line (+2 Part A pins, +B2b/B2c, B4b replaced in place, D1a relabelled, +D1g/D1h).
- **M3 (stale-passages note omitted ch06 L165-170 and appH L9959-9962) — RESOLVED.** Both records are now present with verbatim quotes that I confirmed against the live bytes, together with the truth statements, the qualification senses, and the cut-dependence records at appH L2312-2317 and L2332 (all four verbatim-confirmed). ch06 L169 ("selection-based") is flagged for the author and the sibling chain, and **no ch06 edit is made** — `git status` shows only `chapters/appH-microscopic-proofs.tex` modified, and the ch06/ch17 sha256 are unchanged. Both records are pinned in verify Part A (found 1 each).

**The three flagged deviations from my round-1 Corrected snippet — all judged legitimate.**

1. *Display wrap.* Legitimate and necessary. I simulated the kit's `inline-split` guard on my own snippet: its lines 11-12 are unbalanced (`\(` without `\)`), so the guard would fire. I also measured the one-line body at **96 bytes**, above `max_inline = 90`. (The proposal says 95 — a trivial miscount; the conclusion is unchanged.)
2. *"`relabelled`" restored.* Legitimate and correct. The r1 *certified* payload line 32 reads exactly `onto the relabelled cut. The integration by parts of the dressed`, and the corpus reads "onto the relabelled" at **appH L3609** with "cut," at L3610. The "relabelling" in my round-1 snippet was **my own transcription drift**, not a researcher error. (The proposal's citation "L3610-3611" is off by one line — trivial.)
3. *Display punctuation.* Legitimate; the sentence reads correctly and the meaning is unchanged.

**Compatibility with the integrated 325 payload (appH L3557-3635).** Still compatible. The payload's "need not be carried along" is *modal*, not a negation; appH L3612 remains a true record of 325's warrant; appH L3011 is a different statement. Claim 11 keeps "the formula is not new, the warrant is" visible, honouring the frontier's requirement that the TRANSPORTED classification stay visible. **No 325 correction or supersession is needed.** The only action is the m5 ledger record at integration.

**Standing-constraint audit.** No status, priority or completion label is changed or proposed anywhere. The payload contains no `Status: OPEN`, no `CRITICAL PATH`, no `DERIVED`; its single occurrence of "closure" is the *mathematical* closure of the projection of the range, matching appH L3002 and L3608, and the kit's `CLOSURE_CLAIM` guard is CLEAN with its control fired. Sub-problem 1 stays open. Problem A is not claimed closed. There is no fundamental-spacetime or non-emergent-metric language; spacetime and the metric remain emergent. Claim classifications are stated as conditional where they are conditional.

**Rule 7 (no invented citations or numbers).** No invented number or citation. Three trivial record imprecisions only, all in proposal prose and none affecting the payload, the manuscript or any claim: (i) "95-byte body" — actual 96; (ii) "appH L3610-3611" for "onto the relabelled cut" — actual L3609-3610; (iii) "the payload's two new displays" — r1 had 2 displays and r2 has 3, so the r1→r2 change adds *one*. The margin conclusion is verified directly by the certificate and does not depend on the count.

**Milestone assessment (fresh, not inherited from the researcher).** No trigger in `MILESTONE.md` fires: (1) no critical-path step is derived — the transport is within an existing class and Problem A's target is untouched; (2) no new no-go; (3) no merged or accepted claim is wrong — the M1 defect lived only in the *un-integrated* r1 proposal (probe count 0 in the live tree), so `PRIOR-CLAIM-ERROR` does not apply; (4) no label change is proposed — the ingredient-(v) warrant upgrade is a package claim classification, not a problem status/priority/completion label; (5) no structural/core change. Under the 2026-10-14 directive a bounded positive derivation inside an existing class is **not** a BREAKTHROUGH, and none is flagged.

**Protocol 3(c) re-assessment: NOT triggered.** I concur with round 1 and with the researcher. The payload is one *additive* paragraph plus a correction *within* a paragraph that is not yet integrated. It changes no existing definition, assumption, scope statement or status passage: appH L3558-3560, L3612 and L3621-3623 all remain true after the splice, and the closer restates Problem A's status verbatim unchanged. The new m4 qualifier ("well defined at every orbit point of the regime; the resulting cut depends on the representative") is *new* scope text consistent with appH L2312-2317 and L2332, not an amendment to an existing scope statement. Note that the ledger (L9974) records that the *optional* ch06 edit **would** trigger 3(c); none is made here, so 3(c) does not fire.

## Findings

**Blocking: none.** **Major: none.** All three round-1 majors (M1, M2, M3) are closed by verified corrections, not by argument.

**Minor / trivial observations (none gates integration; none requires a payload or script change):**

- **m1 — resolved.** D1a is relabelled and D1g/D1h are added. I independently reproduced the projection case at a different size (H=5, dim V=3, rank D=2): centre `= P_V(range D)` exactly, principal angles 1, dim centre = rank D, commutant fields `= V ∩ W^⊥ = V ∩ (range D)^⊥` to 2.22e-16. One trivial note: D1h's momentum-pairing control evaluates to 1.00e+00 `= ||Kb[:,0]||²`, i.e. normalization-fixed rather than independent — but its *content* (a K-direction momentum is not central while a W-direction momentum is) I confirmed separately, so the control is valid.
- **m2 — resolved.** The appH L2285 Jordan formula and the appH L2516 quote are both verified; the payload qualifier "The Moyal remainder of the dressed commutator is dropped at" is present at L55. One nuance worth recording: appH L2516's `N_χ = i ad_χ − L_s` concerns `χ = G_h − G_{h'}`, so "consistent with" is exact while "a re-derivation of" is slightly strong. This is the wording *I* recommended in round 1, and the payload's actual text uses the accurate form, so no action.
- **m3 — resolved.** Payload L2-3: `\(b=A-\partial G\) and the Darboux data, with no selection input:`. I checked this against the later sentence "The selection inputs therefore buy canonicity … and not constructibility" and found no tension: the construction does not *consume* a selection; *adding* one selects a canonical representative. This matches round-1's accepted framing.
- **m4 — resolved.** Payload L6-8: "The construction is then well defined at every orbit point of the regime; the resulting cut depends on the representative." (Verified by direct read; my earlier phrase-test returned False only because my search string guessed the wrong line break.)
- **m5 — OPEN, correctly so.** This is an orchestrator/integrator ledger action, not a proposal defect: `reports/ledger.md` does not yet record the ingredient-(v) warrant upgrade, and it should not, because 326 is not integrated. Carried forward to the Recommended disposition.
- **m6 — trivial.** The closers are now ~66 lines apart; no action.
- **m7 — carried, non-gating.** The bounded-`R` uniformity behind the induced-density bound (appH L3014) is not restated in the payload. This is now explicitly acknowledged in the proposal's claim 10 and in Remaining-open-step item 3, so it is a recorded open input rather than a hidden one.

**No new finding of any severity was identified.** In particular I looked for and did not find: a hidden dependence on the block-diagonal `θ_0` form; a circularity between the adjoint reduction and the centre theorem; an unstated smoothness or decay assumption behind the integration by parts; a sign or factor error in `V`; a stale statement the insertion would create; a duplicate label; process language; or a repeated closing status line.

## Scope of what is established

**Proved (established identity, within stated hypotheses).**
- `V^{(μ)}_β = θ_0^{αβ}θ_0^{μν}∂_α b_ν` is the ε-order coefficient of the dressed derivative, and `div V^{(μ)} = 0` **identically**, for all four `μ`, for any antisymmetric `θ_0` (not only the corpus block form), for any smooth `b`. Hence the flat-density formal adjoint of the dressed derivative reduces to `−D^G_μ` at first order, and the boundary term is the dressed normal electric flux.
- The five-ingredient transport (slice, cut, momenta, state, centre) holds on the gauge orbit of the constant block with `G` arbitrary, **with no selection input**; the selection buys canonicity, not constructibility.
- The centre/commutant linear algebra: centre `= V ∩ K^⊥ = W = P_V(range D)`, commutant fields `= V ∩ W^⊥`.

**Conditional (conditions stated, not derived).**
- The whole transport is **first order in ε**, within the **Hilbert–Schmidt neighbourhood**, within the **Darboux class**, and assumes **smoothness of `b`** and the **bounded-`R` uniformity** behind the induced-density bound (appH L3014). The Moyal remainder of the dressed commutator is dropped. None of these conditions is itself derived.
- The adjoint identification holds **formally and modulo generators that vanishing on the boundary** — the payload says this verbatim, and it must stay attached to the claim.

**Open.**
- Route-(b) **sub-problem 1** remains open as a completion of Problem A: the transport is *derived within a class*, which is a genuine strengthening of 325's "Transported, not derived" warrant for ingredient (v), but it does not construct the algebra for the general nonconstant background that sub-problem 1 asks for.
- **Sub-problem 2**, the general matrix-to-modular map, remains unproved and gates the chains that use `def:rhoD`.
- Problem A: `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.` Unchanged by this package.

**Classification: DERIVED-within-class, PROGRAMME-CONDITIONAL overall. Problem A still OPEN.** The class limits travel with the result and must be carried into any future integration text.

**Ranked open avenues that could still favour the infrared / full-GR derivation.** (This package is a bounded positive result rather than a no-go, but the directive asks for the ranking regardless; the top two entries are the frontier's own `next_1` residuals, which I confirm are correctly scoped.)

1. **Remove the selection input from the *warrant*, not just from the construction** — most promising. The construction already needs no selection; what remains "transported" is the *choice* of representative. A canonicity argument that the orbit-invariant content is selection-independent would convert the remaining warrant gap into a derived statement.
2. **Upgrade the centre** from the projected/transported form to one derived from the matrix model's own closure structure — second most promising, and the direct route to sub-problem 1's "centre" clause.
3. **State identification** for the emergent metric on the nonconstant background: without it the transported algebra is not yet the infrared dictionary, so this gates the *label*, not just the sub-problem.
4. **Second order in ε** — the current reduction is first order and the Moyal remainder is dropped; extending it would remove one of the four class limits and is the natural next strengthening once (1)-(2) land.
5. **Widen the `A` class** beyond the square-integrable/Darboux restriction — would remove the narrowest hypothesis, but is the least likely to pay off before (1)-(3).
6. **Sub-problem 2 (matrix-to-modular map)** — highest value but currently gated; attacking it before (1)-(3) would spend effort on a dependent target. Per the 2026-11-20 derivation-first directive, the upstream gating problem should be attacked first.

Within the package's own hypotheses, the weakest points a within-core route could relax are, in order: the **first-order truncation** (4), the **bounded-`R` uniformity** behind the induced-density bound (m7), the **smoothness of `b`**, and the **Darboux/HS restriction** (5). I name these as observations on the submitted claim's hypothesis structure; I do not originate research on closing them.

## Recommended disposition

**Integrate as-is.** The payload is verified on the current bytes, the certificate is fresh and passing, the margin baseline is unchanged, and the text is the smallest accurate record of the result. No corrected snippet is needed.

Steps for the orchestrator and integrator (none of which is a merge — only the author merges):

1. **Re-verify the anchor against the current working tree** before splicing. The PRE pin `c676abd3…`/1,816,389 B matches today, but another chain may have moved appH L3636; the integrator owns this re-check.
2. **Run `scripts/build_check.py`** as the exclusive integrator step (I did not run it). Expected: the same single Overfull box at 0.245pt, no breach above 2pt.
3. **Record m5 in `reports/ledger.md`** at integration: the ingredient-(v) warrant upgrade from "Transported, not derived" to derived-within-class, with the class limits travelling, and with the explicit note that this is a *claim classification* and **not** a status/priority/completion label change. Keep the frontier's requirement that the TRANSPORTED classification stay visible for 325 satisfied.
4. **Carry the protocol-3(a) UNDISCHARGED status** forward: scan-due ordinal 233, last literal scan ordinal 222 (`gk310`). This review is *not* a full scan and must not be logged as one.
5. **No ch06 edit.** The ch06 L169 "selection-based" record is flagged for the author and the sibling chain only; editing it would trigger protocol 3(c) (ledger L9974) and is outside this package's scope.
6. **Do not** change any status, priority or completion label, and do not treat sub-problem 1 or Problem A as advanced to a new classification.

## Corrected snippet

**None required.** The round-2 payload text is accepted verbatim; I am not proposing any change to it, to the generator, or to the verify suite. The three trivial record imprecisions listed under Rule 7 above are in the proposal's own prose (the byte count, one line-number citation, and the display count), do not appear in the payload or the manuscript, and do not alter any claim — I record them for accuracy and explicitly do **not** gate integration on fixing them.

No extra assumption is introduced by anything in this review.

---

**Relevant absolute paths.**

- Proposal under review: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\326-a-darboux-lift-relaxation\proposal-r2.md`
- Payload source: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\326-a-darboux-lift-relaxation\payload_src_326_r2.tex`
- Generator: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\326-a-darboux-lift-relaxation\make_payload_326_r2.py`
- Verify suite and capture: `…\verify_326_r2.py`, `…\output_verify_326_r2.txt`, `…\output_payload_r2.txt`
- Compile certificate: `…\output_cert_r2.txt` (r1 baseline for comparison: `…\output_cert_r1.txt`)
- Spliced file: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\326-a-darboux-lift-relaxation\appH-spliced-r2.tex`
- Prior round: `…\proposal-r1.md`, `…\review-r1.md`
- Manuscript anchors: `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex` (L15-24 status; L3557-3635 integrated 325 payload; L3647-3648 Missing step), `…\chapters\ch06-entanglement-equilibrium.tex` (L165-170), `…\chapters\ch17-agenda.tex` (L700-769)
- Records: `C:\Users\redgi\Projects\namcg-lab@gpu\reports\ledger.md` (L9970-9975), `C:\Users\redgi\Projects\namcg-lab@gpu\reports\graph\frontier.yaml`
- My independent checks (git-ignored, re-runnable): `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk326r2\gk_r2_independent.py`, `…\gk_r2_adj.py`, `…\inj\{v_wrongcontract,v_firstderiv,v_nodf,v_symhess}.py`, `…\cert_rerun.txt`, `…\verify_rerun.txt`

My `ACCEPT` is a review verdict, not merge approval. Only the author merges.