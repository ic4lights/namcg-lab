VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict

All five round-1 findings are correctly dispositioned: F1, F2 and F5 are applied word-for-word from the Corrected snippet (verified by normalized character comparison, not by eye), F3 is executed as a genuine dead-code removal with a byte-identical re-run, and F4 is correctly left as a no-action orchestrator note; the single extra location the researcher flagged (the "Special instructions" containment bullet) is a necessary consistency extension that removes a live contradiction rather than an overreach, and I confirm it. No new physics, no new assumptions, no change to any claim, conclusion, theorem, verdict or label; RECORD-ONLY intact. Three residual wording nits remain, all inherited from the round-1 snippet itself and none load-bearing; they are recorded as optional, not required.

## Source reading

**Digest + targeted reads** (no full scan). Compact digest CURRENT at dispatch: `DIGEST CURRENT`, head `2424c83e`, tree-hash `bb00f6f9d7c87c84`, `dirty-chapters: no` — and `git status --porcelain chapters/ bib/` is empty, so the digest is genuinely fresh for the manuscript this session (the usual vacuity caveat does not apply). appH pin re-hashed directly: sha1 `969868f3808857c3351b1ffa0e6d761311bc0b44`, 1,353,883 B, 6778 lines — matches dispatch and proposal. No unreadable files.

Full scan correctly not triggered: no milestone verdict issues; item 231 is RECORD-ONLY (no definition/assumption/scope/status change); it is not an integrated item (so 3(a) does not consume an ordinal); `dirty-chapters: no`.

Read this session (targeted, diff-driven): `proposal-r1.md` and `proposal-r2.md` in full via the unified diff plus direct reads of every changed region (r2 L1-72 header, L96-175 Result items 1-3, L256-307 Sec 5.1 clauses C1-C7 + non-extension list, L325-384 Sec 5.2 Lemma 1 + omega nuance, L376-388 Sec 5.3 Prop 1 statement, L429-475 Sec 5.4 Theorem/proof/definitional boundary, L484-536 Sec 5.5 verdicts, L630-674 Claim-classification tail + Proposed changes, L824-868 Milestone + Status-label, L921-995 Special instructions + process notes); `review-r1.md` in full; `apply_r2_edits.py` in full; `JOURNAL.md` in full; `reports/ledger.md` tail; `MILESTONE.md` triggers and routine list. Manuscript targeted reads: appH L5060-5100 (displayed hypotheses L5066-5069, relaxations L5070-5075, conditional paragraph L5077-5098, curvature claim L5089-5092, missing step L5092-5095, paragraph end L5098); ch03 L107-131 (`Theta^{mu nu}` identity and `rem:ch3-varying-theta` context); grep for `Levi-Civita tensor`, `epsilon^{mu nu rho sigma}`, `theta-type` across all of `chapters/` (zero hits).

## Claim under review

Round 2 is a **wording-only revision** of the round-1 bounded no-go, not a new claim. The underlying package (unchanged this round): Lemma 1 (slot-grammar closure of `C_B`), Prop 1 (conformally scaffold principal symbol), and the Theorem (bounded structural no-go for the `ass:emergent-op` discharge), with per-relaxation verdicts (ii), (iii), (iv) CLOSED as discharge routes and (i) live but gated on Problem A.

**Problem F** (problem-ledger appendix, appH L4555-4559, verbatim): "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. Reduced-scope result: treating `G_eff` as an input leaves F OPEN and does not satisfy the matrix-derived criterion." Chapter 17 completion criterion item 6 (ch17 L723-725): "Problem~F has `A,B,C` and the sign/scheme dependence of `G_eff` computed from the specified operators; `G_eff` is not an input." Named missing step appH L5092-5095. *Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.* Sub-step (a) remains consumed manuscript content, not re-proposed.

## Checks performed

**Reproduction pack / shared tooling (run first).**
- `python -I verify231_r1.py`: exit 0, `ALL CHECKS PASS (47 pass / 0 fail)`, zero FAIL lines, 13/13 controls `FIRED`, A2 = 0 violations, B24 = 24/24. Fresh-run sha1 `b51495a8acb0fe928af17c26c742d4cdf1238cbf` — **byte-identical** to the recorded `verify231_r1_output.txt`. Confirms F3 in full.
- Script hashes: `verify231_r1.py` `f2b3ca0b0e40385b303efea415f1d6ab07d9e640` / 22,983 B; `verify231_r1_prededup.py.bak` `15b6dbbf36cd506a9f62aa7d56807fde4acb7cd7`; `verify231_r1_partial_orig.py.bak` `654c576d...` unchanged. `__pycache__` gone. Supersession-bytes discipline satisfied.
- `python scripts/payload_kit.py selftest` → `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`. Generator, splice, PRE/INS/POST and out-of-repo compile certificate are correctly N/A (no payload). `citecheck` N/A (no bib change, no new citation). `build_check` N/A (no manuscript edit; integrator owns the build). No right-margin question arises: no LaTeX is touched.
- Hashes all match the dispatch: r2 `d6ceb9af...`/62,671 B; r1 `62038c65...`/52,932 B; review-r1 25,290 B.

**Diff containment proven mechanically, not by eye.** I re-executed the researcher's 12 anchor-asserted edits **in memory** against `proposal-r1.md` (no writes; the script's own assert-before-write structure was reproduced read-only). All 12 anchors occur **exactly once** in r1. The simulated result differs from the submitted `proposal-r2.md` in exactly **one** location — the "one wording polish of the revision note" recorded in the JOURNAL round-2 entry, changing `repeated the corrected subset claim` to `repeated the subset claim that review F2 retracts`. That polish is an improvement (the pre-polish wording mis-described the retracted claim) and is disclosed. **No undeclared content change anywhere in the file.** Note for the record: `apply_r2_edits.py` as preserved therefore does not byte-regenerate r2 (it regenerates the pre-polish variant); it is fail-closed (asserts abort before any write), so a re-run is harmless but not idempotent.

**Snippet fidelity (mechanical, normalized character comparison).** I extracted the four blockquote snippet bodies from `review-r1.md` and compared them against r2 after unifying notation markup (unicode greek to LaTeX names, command stripping, delimiter removal):
- F1 (Sec 5.3 Prop 1): identical modulo `\in`/`\delta`/`\mu\nu` vs their unicode forms. Word-for-word.
- F2(a) (Proposed changes rationale): **verbatim present**.
- F2(cont.) (Result item 3): verbatim **plus exactly one documented addition** — the retained pointer `displayed paragraph appH L5077-5098` inside the same parenthesis. Disclosed in Decisions 7(i) and in the round-2 header. The remaining 150 characters match exactly.
- F5 (Lemma 1 clause): **verbatim present**.

So the only substantive addition across all four applications is the retained pointer, and it is disclosed. The record's "word-for-word" claim is accurate.

**Stale-text scan of r2.** `at top derivative order`: 0. `generalises` / `strictly generalises` / `specialisation of` / `clause-by-clause` / `under (C5))`: 0. The two surviving hits are benign: `generalizes the` occurs once, inside the round-2 header's quotation of the *replaced* text (L41); `The containment claim` occurs once, in the same bookkeeping quotation (L48). The live r1 sentence at r1 L54 is gone. `specialisations`/`subset` survive only in the corrected compatibility framing and in the header's description of the fix.

**Verbatim quotations re-checked at exact lines** (appH byte-unchanged, so all round-1 line references still hold): L5066-5069 (the four displayed hypotheses), L5070-5075 (the four named relaxations), L5077 (paragraph head), L5089-5092 (curvature claim), L5092-5095 (missing step), L5098 (`Problems~B, C, D and~F remain open.`). All confirmed verbatim.

**Not verified this round:** the round-1 re-derivations of Lemma 1's 13-term core, Check B's tree-level symbol identity, Check C/D/E, and the all-orders induction stress-test — these are unchanged and were fully re-derived in round 1; per the dispatch I did not redo them. Gilkey-type heat-kernel facts remain "not independently verified" (marking confirmed honest).

## Diff review

14 hunks, 196 insertions / 45 deletions. Every hunk accounted for:

| Hunk | Location | Content | Category |
|---|---|---|---|
| 1 | title | round 1 to round 2 + new "Round 2 revisions" section | bookkeeping |
| 2-4 | Result items 2, 3 | F1 statement; F2 "generalizes" to "extends" | F1, F2 |
| 5 | Sec 5.2 Lemma 1 | F5 density clause | F5 |
| 6 | Sec 5.3 Prop 1 | F1 statement | F1 |
| 7 | Proposed changes (a) | F2 compatibility rationale | F2 |
| 8-9 | Verification scripts | F3 hashes and re-run record | bookkeeping |
| 10 | Decisions | items 7, 8, 9 | bookkeeping |
| 11 | Milestone | round-2 NOT-firing update | bookkeeping |
| 12 | Special instructions | containment bullet to compatibility bullet | **F2, flagged extra** |
| 13-14 | gatekeeper bullet, process notes | script hash, round response | bookkeeping |

Confined to the F1/F2/F5 corrections plus the recorded bookkeeping, as claimed. **Unchanged (no hunk):** Sec 5.1 clauses C1-C7 and the non-extension list, the Sec 5.4 Theorem/proof/definitional boundary, all four Sec 5.5 per-relaxation verdicts, Sec 5.6, Claim classification, Target and status, Source reading, Status-label recommendation, Author decision needed, Remaining open step.

**The flagged extra rewrite, scrutinised specifically (r2 L951-961).** The bullet was renamed from "The containment claim" to "The compatibility claim" and rewritten in the corrected framing. I confirm it:
- It is **necessary**, not gratuitous: the bullet repeated the clause-by-clause subset claim that F2 retracts. Leaving it would have kept a false containment assertion live in the same record whose body now withdraws it — an internal contradiction in the document a future reader (integrator, pathfinder, or the author) would consume.
- It is **faithful**: it carries exactly the snippet's content (specialisations of (C3)/(C6)/(C4); the linear composite-metric-fluctuation hypothesis is not a `C_B` clause, presupposing the identification-level composite metric outside the grammar per C7 and verdict (iv); `C_B` plus that identification plus linearity, not a literal subset; the Theorem's curvature statement subsumes appH L5089-5092; the identification assumption-level in both settings, Sec. 5.4).
- It is **honestly flagged** three times (round-2 header bullet (c), Decision 7(ii), and an inline note "rewritten per review-r1 F2; the prior containment/subset wording is withdrawn").
- It adds **no physics and no assumption**, and it is scoped to a re-check instruction for the gatekeeper, not to a claim of result.

This is a correctly-scoped consistency extension. Confirmed and accepted.

## Re-verification of round-1 findings

**F1 (MAJOR) — CLOSED.** The overstated display "principal symbol ... is `sigma_2 = Z g^{(0)mu nu} p_mu p_nu + O(p)` ... at top derivative order" is gone from both named locations (Sec 5.3 statement, r2 L378-389; Result item 2, r2 L107-118) and replaced by the corrected polynomial-form statement, verbatim. The degree-2 display is retained but correctly *scoped* ("for the given second-order kinetic term, the degree-2 part of the symbol is ..."), which is what Check B actually verifies.

**F2 (MAJOR) — CLOSED.** The false subset argument is gone (all three locations). Replaced by the compatibility-by-definitional-boundary statement, verbatim, with the compatibility conclusion preserved. I re-checked the mapping against the manuscript and the clause list rather than accepting it: appH L5066-5069 states four hypotheses (flat scaffold; regulator and gauge fixing preserving scaffold rotations; vacuum and background invariant under them; composite-metric fluctuation a fixed linear function of the components of `Phi`). Against Sec 5.1: (C3) allows "flat OR curved" scaffold, so flat is a specialisation; (C6) requires gauge fixing/ghosts "from grammar objects only", so rotation-preserving fixing is a specialisation; (C4) allows "arbitrary vacua (rotation-invariant or not)", so a rotation-invariant vacuum is a specialisation; and (C7) reads "No term of `S`, of the gauge fixing, of the ghosts, or of any redefinition contains `Theta`, a coframe `e`, a composite metric `g`, a tangent-frame slot `eta_AB`, or a varied scaffold" — since C7 *excludes* the composite metric `g`, a hypothesis *about* a composite-metric fluctuation cannot be a `C_B` clause. The corrected rationale is therefore right for the right reason, and the conclusion (no contradiction; appH L5089-5092 subsumed by the Theorem, both about generated operators) follows from the unchanged Sec 5.4 proof.

**F3 (MINOR) — CLOSED.** Re-run green and byte-identical (above). The de-duplication removed only dead code: the diff of `verify231_r1_prededup.py.bak` against the current script shows exactly one added 6-line round-2 header comment and one deleted 77-line block, the verbatim duplicate Check A definition (the two blocks were identical, so removing the first and keeping the second is behaviour-preserving; the byte-identical output is the proof). Trivial record imprecision, immaterial: the proposal names "prior-version lines 212-287" as the duplicate removed, whereas the physically deleted range is the first occurrence (lines 134-210). Same block, same effect.

**F4 (MINOR, external) — CORRECTLY NO-ACTION.** `git status --porcelain reports/` shows only ` M reports/ledger.md` (the orchestrator's own ledger). `reports/sme-scout-20261215-1733.md` is untouched. Decision 9 records this accurately. Not a defect of this package, and the scout-report A/B conflation stays open for the orchestrator.

**F5 (MINOR) — CLOSED in substance**, with one optional wording nit (below).

## Changed-claim re-derivation

I re-derived the three changed statements independently rather than checking them against the researcher's characterisation.

**F1, the corrected Prop 1 statement.** Three components:
1. *"every world-tensor structure in the symbol ... is a product of `g^{(0)}` (and `delta`)"* — this is Lemma 1's closure statement restated at the level of the symbol, and it is the load-bearing part. It follows from the slot argument: `Phi^I_A` is a world scalar (eq:D-both acts as `d_mu Phi^I_A - i(A_mu)^I_J Phi^J_A + omega_mu^B_A Phi^I_B`, no world index on `Phi`), so all world indices in any generated term are contracted pairwise through `g^{(0)}`/`delta`, and no coframe exists in the class (C7). Correct.
2. *"for the given second-order kinetic term, the degree-2 part of the symbol is `Z(x) g^{(0)mu nu} p_mu p_nu + O(p)`"* — my round-1 hand derivation gives `Q(p) = g(p,p) Tr(eta^dag eta) + i p_mu g^{mu nu} Tr[eta^dag (B_nu - B_nu^dag) eta] + g^{mu nu} Tr[eta^dag B_mu^dag B_nu eta]`, every term degree 2 in `p`, top-degree part `g(p,p) Tr(eta^dag eta)` independent of connections/profile/gauge. This matches Check B (`deg2 == g0(p,p) Tr(eta^dag eta)` exactly, `Q == T+L+C`, 24 configurations) and Check B17-B23's connection-invariance sub-check. Correct, and now correctly scoped to the given second-order kinetic term.
3. *"operators generated at higher loop order contribute higher-degree parts of the same polynomial form"* — correct as written. It is an existence statement (a `k`-derivative operator contributes a degree-`k` part), not an exclusivity claim; it does not deny that a dimension-6 operator such as `R^{mu nu}(D_mu Phi)^dag(D_nu Phi)` contributes a degree-2 part with a curvature-tensor coefficient. The removal of "at top derivative order" is exactly the fix F1 required.

*Residual nit (N1, see Findings):* the connective "equivalently, the symbol is a polynomial in `g^{(0)mu nu} p_mu p_nu` with coefficients built from scaffold curvature **invariants**" is a shorthand, not a literal equivalence. At degree above 2 the coefficients can be scaffold *curvature tensors* contracted with `p` (e.g. `R^{mu nu} p_mu p_nu`), which are grammar-clean but not polynomials in `g^{(0)mu nu} p_mu p_nu` with scalar-invariant coefficients. The accurate general inventory is already in the same record at Lemma 1(i) ("world tensors built from `g^{(0)}`, `g^{(0)-1}`, `delta` and their covariant derivatives (hence `R[g^{(0)}]`, `Riemann[g^{(0)}]` and contractions)"), so the record is internally coherent and the no-go is unaffected. This wording is verbatim from the round-1 Corrected snippet, i.e. it originates with the gatekeeper, not the researcher.

**F2, the containment rationale.** Re-derived above and correct. I also verified the negative: the Theorem's proof (unchanged, r2 L441-453) derives its curvature statement from Prop 1 + Lemma 1 and quotes appH L5089-5092 as "now a class property by Prop 1 + Lemma 1 at arbitrary scaffold curvature and arbitrary background" — so subsuming the displayed claim requires nothing from the retracted subset argument. The compatibility conclusion stands on the definitional boundary alone, which is what the corrected text now says. *Residual nit (N3):* the cross-reference "(Sec. 5.4 definitional boundary)" for "the identification is assumption-level in both settings" points at a paragraph about conformal resemblance and numerical non-resemblance; the assumption-level status of the identification is stated in Sec 5.2 (r2 L370-372: "The identification of internal with tangent bases that `eq:vev-is-frame` presupposes is an assumption-level input, not a grammar object"). Also inherited from the round-1 snippet.

**F5, the density clause.** Substantively correct: `sqrt(-g^{(0)})` and the Levi-Civita density are built from `g^{(0)}` alone, hence grammar-clean, and carry no tangent index, hence no tie — the no-go is unaffected and the inventory is now complete. Two precision points, both from the snippet (N2): (i) the example "theta-type terms" is confusable with this manuscript's `Theta^{mu nu}` (ch03 L107-131: `[X^mu, X^nu] = i Theta^{mu nu}`, an antisymmetric tensor with dimensions of length squared supplying a UV cutoff — the Presentation-A object that C7 explicitly *excludes*); read that way the clause would appear to contradict C7, though the intended sense is plainly a topological/Euler-type density term; (ii) pairing a separate `sqrt(-g^{(0)})` factor with the upper-index `epsilon^{mu nu rho sigma}` is loose, since the canonical Levi-Civita *tensor* is the lower-index `epsilon_{mu nu rho sigma} = sqrt(-g) [...]`. I confirmed by grep that neither "Levi-Civita tensor", nor `epsilon^{mu nu rho sigma}`, nor "theta-type" appears anywhere in `chapters/`, so this introduces no manuscript inconsistency.

## Findings

**N1 (MINOR; Sec 5.3 Prop 1 statement and Result item 2, the "equivalently" clause).** Finding: the clause "equivalently, the symbol is a polynomial in `g^{(0)mu nu} p_mu p_nu` with coefficients built from scaffold curvature invariants and grammar scalars" overstates the equivalence and is not literally correct above degree 2. Reason: curvature-tensor coefficients contracted with `p` (e.g. from `R^{mu nu}(D_mu Phi)^dag(D_nu Phi)`) are grammar-clean and occur at higher loop order, but are not polynomials in `g^{(0)mu nu} p_mu p_nu` with scalar-invariant coefficients; the two statements are related by implication, not equivalence. The no-go, the Theorem and all four verdicts are unaffected, because they rest on Lemma 1's index-closure statement and on the degree-2 part, both of which are correct and machine-checked. Originates in the round-1 Corrected snippet, not in the researcher's work. *Required action:* none for this round. Optional one-clause clarifier at the next pass over the folder (see Corrected snippet).

**N2 (MINOR; Sec 5.2 Lemma 1, F5 clause).** Finding: the example "e.g. theta-type terms" is confusable with the manuscript's `Theta^{mu nu}`, which C7 excludes, and the `sqrt(-g^{(0)})` times upper-index `epsilon^{mu nu rho sigma}` pairing is notationally loose. Reason: the intended object (a topological/Euler-type density) is correct and grammar-clean, but the manuscript's own vocabulary reserves "Theta" for the Presentation-A cutoff object, so the example invites a misreading that would contradict C7. No effect on any claim. Originates in the round-1 Corrected snippet. *Required action:* none for this round. Optional: substitute a non-colliding example.

**N3 (MINOR; Proposed changes rationale and the compatibility bullet, cross-reference).** Finding: "(Sec. 5.4 definitional boundary)" is cited for "the identification is assumption-level in both settings", but Sec 5.4's definitional-boundary paragraph is about conformal resemblance and non-resemblance, not about the assumption-level status of the identification. Reason: that status is established in Sec 5.2 (omega-nuance paragraph) and by the C7 exclusion. Immaterial to the conclusion. Originates in the round-1 Corrected snippet. *Required action:* none for this round. Optional: re-point to Sec 5.2.

**N4 (MINOR, bookkeeping; `apply_r2_edits.py` and the Verification-scripts bullet).** Finding: the preserved surgery script does not byte-regenerate `proposal-r2.md` (it reproduces the pre-polish variant of the header bullet), and the Verification-scripts bullet names "prior-version lines 212-287" as the removed duplicate while the physically deleted range is the first occurrence (134-210). Reason: the JOURNAL discloses the polish, and the two Check A blocks were verbatim identical, so neither point affects any claim or the output. The script is fail-closed (every assert precedes any write), so a re-run is safe. *Required action:* none. Recorded so that a future re-run is not mistaken for a reproduction of the submitted file.

**No blocking, no major findings. No earlier finding reopened.** No PRIOR-CLAIM-ERROR: every consumed manuscript result re-checked this session is consistent with the pinned files. No closure by scope: F explicitly left OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL; no label change proposed; the covariant-completion STRUCTURAL option remains deferred to the author, explicitly not proposed, and keeps spacetime emergent.

**Milestone (gatekeeper's independent call).** Trigger 2 **does not fire**, and round 2 could not have changed that: it introduces no new result, only wording corrections to an existing bounded synthesis. My round-1 grounds are unchanged — (1) the no-go's conclusion coincides with the manuscript's own displayed observation ("These structures need an ingredient that ties derivative indices to tangent indices", appH L5084-5085) and its discharge clause (L5092-5095), so the new content is a class-precise formalisation plus routing verdicts, not a new obstruction of program-killing force; (2) `C_B` excludes the discharge target object by construction (C7), so the genuinely new step is the stability of that exclusion under quantisation, which is structural rather than deep; (3) RECORD-ONLY — appH L5070-5075 is unchanged and nothing author-level moves; (4) the load-bearing all-orders step is machine-checked at tree level only. F1's correction disposes of the display half of ground (4), but the revisit condition I set was a conjunction ("if the closure verdicts were later integrated into the manuscript, or the induction hardened into a full theorem with F1 corrected"), and neither half now holds: the verdicts are not integrated, and the induction is still a slot argument. MILESTONE.md's routine list expressly covers "restatements with sharper scope". One clarity point for the researcher, no action required: the round-2 Milestone note's phrase "with the F1 display corrected" could be misread as satisfying the revisit condition on its own; the same paragraph states "No milestone is claimed for this round", so the record is unambiguous as written. No milestone verdict, therefore no full scan mandatory.

## Scope of what is established

**Proved within `C_B` (unchanged from round 1; established derivations given C1-C7).**
- Lemma 1 (slot-grammar closure): established; tree-level 13-term core machine-audited with 4 non-vacuous controls; induction sound given C6-C7; inventory now complete with the density constructions (F5).
- Prop 1, tree level: established and machine-verified exactly (24 configurations; degree-2 part `g(p,p) Tr(eta^dag eta)`, connection-independent). All orders: slot induction, honestly flagged as the weak point; the statement is now correctly scoped to polynomial form at any derivative order rather than a degree-2 display.
- Theorem (bounded structural no-go): established given Lemma 1 + Prop 1, the Sec 5.4 definitional boundary, and the item-230 consumption. Verdicts (ii), (iii), (iv) CLOSED **as discharge routes only**, bounded by `C_B` exactly as stated; (i) live but gated on Problem A.
- Route (i) gating: established manuscript policy (ch17 L674-676) applied to the displayed operator side (appH L5120-5178) and the undelivered identification (L5152-5155).
- The containment claim is **withdrawn**; what replaces it is established: the displayed hypotheses specialise (C3)/(C6)/(C4), the fourth is not a `C_B` clause (C7), and the compatibility conclusion holds by the definitional boundary plus subsumption.

**Conditional / consumed, not re-derived:** displayed one-loop divergent structure (appH L4965-4982); item-230 FP/measure/ghost result; Gilkey-type heat-kernel facts ("not independently verified"); `thm:Geff` specified-sector-data context; sub-step (a)'s coefficient dichotomy.

**Open (nothing closed by this package):** Problem F sub-step (b) — discharging `ass:emergent-op` — remains OPEN with its named missing step intact. F: OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL (appH L4555-4559 verbatim). No DERIVED claim is made. The scout-report A/B conflation (F4) remains open at the orchestrator level.

**Relaxations that could still favour the infrared / full-GR derivation, ranked (2026-10-15 directive; unchanged from round 1, re-confirmed against the current text):**
1. **Route (i) — Problem A coframe identification** (appH L5152-5155). Most promising: the operator-construction half is already displayed (Poisson-limit scalar sector of the form eq:O-eta on `G`; `sqrt|G|(1/6 R_G - E) = (1/6) rho R[g_rho]` pointwise; connection sector `(2/6) rho R[g_rho] + rho^2 X`; frame map rank six with no pure-gauge perturbation in its tangent space). Success would discharge `ass:emergent-op` for route-(i) operators. Gated: dictionary-invoking derivations are DERIVED only after A (ch17 L674-676). Scout Task 4 records no reaching route (pointer only).
2. **Avenue 2 — D1 locked frame as another derived ingredient** (appH L5094-5095 branch). Second: ch17 item 1 places D1 first; item 4 requires the locked frame "derived, not assumed" (discharging `ass:frame-lock`, `ass:nondeg`); `ass:frame-lock` itself performs the identification, so dictionary-independence of a D1 derivation is a real OPEN ROUTING QUESTION, correctly left unverified.
3. **Within-class extensions (bottom; same no-go expected):** grammar-preserving higher-derivative completions; other `Tr`-polynomial potentials; extra matrix fields with grammar-clean couplings. Note N1: a higher-derivative completion is exactly the case the corrected F1 wording now covers explicitly.
4. **Covariant-completion STRUCTURAL option** (appH L3788-3792; author-only, not proposed): would add world-covariant tie slots, invalidating Lemma 1/Prop 1 as stated for the enlarged class; any exploration must keep spacetime emergent. Correctly deferred.
5. **Beyond the non-extension list:** Presentation A actions, tie-containing actions, varied scaffolds (violating `ass:aux-metric`), non-perturbative/measure/lattice effects, and the unspecified D1 operator sectors (`omega`, `A_mu`; ch10 L68-69, appH L4591-4593) are outside the claim; a derivation exploiting any of them is not blocked by this no-go.

**Hypotheses a within-core route could relax, named without originating research:** (C7) is the single clause that makes the no-go bite — it excludes `Theta`, the coframe `e`, the composite metric `g`, the tangent-frame slot `eta_AB` and a varied scaffold. A derivation that supplies the tie from matrix/condensate data (route (i) or avenue 2) relaxes C7 *by deriving* the missing object rather than by assuming it, which is the only route this class leaves open. (C3)'s "the scaffold is never varied" and (C6)'s exclusion of measure anomalies are the next-most load-bearing; both are already listed as outside the claim.

## Recommended disposition

**Accept as-is and record (RECORD-ONLY disposition confirmed — do not integrate; no payload).**
1. `proposal-r2.md` supersedes `proposal-r1.md` for this item. No further revision round is required: F1/F2/F5 are applied correctly, F3 is closed, F4 is correctly out of scope.
2. Findings N1-N4 are recorded as **optional** clarifiers for the next pass over the proposal folder, if and when the folder is touched again. They originate in the round-1 Corrected snippet, not in the researcher's work, and none affects a claim, verdict or conclusion. Do not spend a round on them.
3. Routing actions as the proposal states them: attach the record to frontier edge `F.discharge-emergent-op-substep-b`; mark sub-step (b) "analysed: bounded no-go + routing; F remains OPEN"; queue avenue 1 (Problem A identification) and the avenue-2 verification (read the Problem D1 ledger entry and the `ass:frame-lock` body, then decide dictionary-independence) as the next positive-aimed packages.
4. Orchestrator carry-over: F4 (the Problems-A/B conflation in `reports/sme-scout-20261215-1733.md` L88) remains open and should be corrected at that report's next touch. Not this item's defect.
5. No status/priority/completion label changes; none proposed. The fallback insertion point after appH L5098 is correctly not proposed; if ever used it would need its own payload, anchors, kit guards and out-of-repo compile certificate.

## Corrected snippet

No new physics; no new assumptions. All four items are **optional** clarifiers (N1-N3 wording, N4 record accuracy); none is required for acceptance.

**N1 (optional) — Sec 5.3 Prop 1 statement and Result item 2.** Replace the connective and coefficient phrase

> equivalently, the symbol is a polynomial in \(g^{(0)\mu\nu}p_\mu p_\nu\) with coefficients built from scaffold curvature invariants and grammar scalars

with

> equivalently, the symbol is a polynomial in \(p\) whose coefficients are world scalars built from \(g^{(0)}\), \(\delta\) and scaffold curvature data (invariants and curvature tensors contracted with \(p\) and with each other); the metric-built part is a polynomial in \(g^{(0)\mu\nu}p_\mu p_\nu\) with grammar-scalar coefficients

This adds no assumption: it states Lemma 1(i)'s inventory at the level of the symbol, which the record already asserts.

**N2 (optional) — Sec 5.2 Lemma 1.** Replace "e.g. theta-type terms" with "e.g. topological/Euler-type density terms (not the Presentation-A object \(\Theta^{\mu\nu}\), which (C7) excludes)", to remove the collision with the manuscript's `Theta` vocabulary.

**N3 (optional) — Proposed changes rationale and the compatibility bullet.** Replace "(Sec. 5.4 definitional boundary)" with "(Sec. 5.2, the \(\omega\)-nuance paragraph; excluded from \(\mathcal C_B\) by (C7); Sec. 5.4 for the non-resemblance boundary)".

**N4 (optional) — Verification scripts bullet.** Note that `apply_r2_edits.py` reproduces `proposal-r2.md` up to the disclosed header polish, and that the removed duplicate is the first of two verbatim-identical Check A blocks.

Relevant files: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\231-f-emergent-op-discharge\proposal-r2.md`, `...\proposal-r1.md`, `...\review-r1.md`, `...\verify231_r1.py`, `...\verify231_r1_output.txt`, `...\verify231_r1_prededup.py.bak`, `...\verify231_r1_partial_orig.py.bak`, `...\apply_r2_edits.py`, `...\JOURNAL.md`; `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex`, `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\ch03-matrix-action.tex`, `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\ch17-agenda.tex`, `C:\Users\redgi\Projects\namcg-lab@gpu\reports\ledger.md`, `C:\Users\redgi\Projects\namcg-lab@gpu\MILESTONE.md`.
