I have all the verbatim texts I need. My verification is complete: the reproduction pack reproduces (verify 70/0, generator hashes, baseline/post certificates with no overfull box above 2pt, probe), my independent re-derivation passes 24/24 at off-default weights and epsilons, and the only discrepancy is a proposal-side mis-recording of one compile-probe count. Let me compose the review.

VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/0

## Verdict

The package is mathematically sound and honestly scoped: the five positive identities and the bounded negative all reproduce under my own re-run and under my independent re-derivation at the off-default weights and epsilons the proposal itself names as its smallest gap, the anchor and all four kept sentences are unique, the payload adds no Overfull \hbox above 2 pt, and the adverse scout evidence and the scalar-reduction restriction are disclosed rather than buried. The single finding is a minor proposal-side mis-recording of one compile-probe count with no manuscript effect; the payload is ready for the integrator.

## Source reading

**Digest + targeted reads. No full scan performed**, and I verified the non-necessity of one myself rather than accepting the dispatch's assertion.

Digest status: `python scripts/make_digest.py --check` prints `DIGEST CURRENT` (compact, 30 lines, head `2910fa5`, chapters-hash `b6c518b70917d862`, 30 files, `dirty-chapters: no`). `git status --porcelain` shows only `reports/graph/frontier.yaml`, `reports/ledger.md`, `reports/run-20270101-1529.md` modified and `proposals/350-.../` untracked; `chapters/` and `bib/` are committed and clean at HEAD `2910fa5`. I re-hashed `chapters/appH-microscopic-proofs.tex` live: sha1 `09101be1b23e84a354baa252f0316096b93979b5`, 1,880,287 B, 11,912 CRLF — exactly the post-349 pin the pack's group H asserts.

Protocol gates, each checked rather than assumed:
- **3(b) does not fire.** I grant no milestone (reasoning below), so the milestone full-scan obligation is not triggered.
- **3(c) does not fire.** The payload is one additive paragraph spliced before the anchor. It changes no existing definition, assumption, scope statement or status passage: the recorded scope sentences are untouched and remain accurate (quoted in Scope below), and the payload only *supplements* avenue 1's scope by ruling out the factorizing-weight subclass. Adding a new result paragraph is not a change to a recorded scope statement.
- **3(d) does not fire** (`chapters/` clean). I did not read every `chapters` file, so I do not claim a full scan.

Read in full this round: `MILESTONE.md`; `proposals/349-operator-side-link-state-clause/review-r3.md` (253 lines); `proposals/350-.../proposal-r1.md` (790 lines); `payload_src_r1.tex` (99 lines); `verify_350_r1.py` (1014 lines); `gen_350_r1.py`, `cert_350_r1.py`, `probe_350_symbol.py`; the five recorded output logs. Corpus read live: `chapters/appH-microscopic-proofs.tex` L4165-4264, L4360-4519, L4518-4657, plus L4472-4475 and L4591-4594 re-read for verbatim quotation; `chapters/ch17-agenda.tex` L384-428. `reports/sme-scout-20270101-0924.md` L80-169. `reports/graph/frontier.yaml` by key extraction only (the 6.6 MB file was not read whole); `reports/ledger.md` L11297-11341 by extraction. No file was unreadable.

## Claim under review

**Problem A, the infrared dictionary.** *Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.* This is quoted from the live problem-ledger appendix, not a frontier record:

`chapters/appH-microscopic-proofs.tex` L4489-4490 - "state-clause paragraph leaves Problem~A OPEN, CRITICAL PATH for the / matrix-derived label, and its completion PROGRAMME CONDITIONAL."

and the Chapter 17 criterion, `chapters/ch17-agenda.tex` L388 - "\emph{OPEN; CRITICAL PATH for the matrix-derived label.} A". The critical-path set (A, B, C, D1, E, F, G-derived, N required; H, I, J optional) is re-derived from these live sources and is unchanged by this package.

**The claim.** Avenue 1 of the 349 granting review — the bounded-geometry / weighted-norm symbol class, head edge `A.beyond-first-order-algebra-all-orders` — is CLOSED for the subclass of *factorizing* weights, outside the barred unweighted-`L^2` class. Concretely: (1) on the whole degree-≤2 dressing class with `Da(y)` y-dependent the corpus multiplier survives as the exact principal symbol `σ_{P_X}=k^T M_ε(y)k + iQ` with `deg_k Q, deg_y Q ≤ 1`; (2) positivity becomes the pointwise condition `det(1+ε Da(y))≠0` at every y with no ε-smallness; (3) the corpus uniform criterion `εS_1+ε^2S_2<λ_min(K_w)` is lost; (4) the bounded-derivative hypothesis buys a sharp Shubin shift `P_0^{-1}P_1: H^{s,r}→H^{s,r-1}`; (5) the Lemma C relative-bound obstruction is weight-invariant for every factorizing weight. Original target: derive `ass:dictionary` from the matrix model, or re-derive the other critical-path chains without it. **Neither is advanced.** This is an important sub-lemma plus a bounded negative, not a derivation of a remaining step.

## Checks performed

**Reproduction pack, re-run end to end by me, every command hard-capped through `scripts/run_capped.py`.** No mismatch against the recorded invariants; nothing split or abandoned; no background work left running (all four background/foreground runs completed and were confirmed, and the compile scratch tree is confirmed absent).

| step | my result | recorded |
|---|---|---|
| `payload_kit.py selftest` equivalent + `verify_350_r1.py` | **70 checks, 0 failures, `VERIFY_350_R1 PASS`, rc=0** (263.9 s) | 70 / 0, PASS |
| `gen_350_r1.py` | PRE `09101be1…` 1880287 B; INS `2870cda4…` 5249 B/101 CRLF; POST `5e68dd9d…` 1885536 B/12013 CRLF; anchor PRE L4477→POST L4578; 22 `CTRL-FIRED`, **0 DEAD**; kept-sentence 4/4; escape survival 31 commands; `GEN_350_R1 OK` | identical |
| `cert_350_r1.py baseline` | Overfull total 1, **>2.0pt 0**, max 0.245pt (the single box `0.24516pt … at line 3205`), 732 pages, `CERT350 BASELINE PASS`, rc=0 | identical |
| `cert_350_r1.py` (post) | replaced 1880287→1885536 B; rc=[0,0,0,0]; 0 undefined citations/references, 0 multiply defined; Overfull total 1, **>2.0pt 0**, max 0.245pt, **list `[]`**; 734 pages; `CERT350 POST PASS`, rc=0 | identical on every line except probe 2 (see MINOR 1) |
| `probe_350_symbol.py` | affine `D has I? False`, `D==0? True`; quadratic `D has I? True`, `deg_y Q=1`, `D==0? False`; rc=0 | identical |

**The overfull-box fix is verified, not accepted.** The baseline and post `>2.0pt` lists are both empty and identical; the one box in each is the baseline's own `0.24516pt` at line 3205, which the post run's `LOG[1875]` locates in pre-existing text, not the payload. The payload's 16.583 pt first-attempt failure is therefore genuinely removed by the four-display + `aligned` split. `build_check.py`'s 2 pt threshold would pass.

**Independent re-derivation (my own script, `scratch/gk350/gk_indep_350.py`, 24 checks, 0 failures, rc=0).** This is the off-default parameter coverage the dispatch demands and the proposal's own Special instruction 5 flags as its smallest gap. I did **not** run only the defaults:
- Two off-default weights, neither the pack's `(1/2,1,3/2,2)`: `w=(1,2,3,4)` (det θ₀²·det w = 24) and `w=(5/3,2,11/4,2/3)` (= 55/9). On a *general* quadratic dressing I re-derived, at both weights and with ε left symbolic: the determinant identity C2 (residual exactly 0), the congruence C1, the principal-symbol split B1 (real part of the residual vanishes identically) with `deg_k Q = deg_y Q = 1` and `Q≠0`, the degrees I1 (`deg_y M_1=1, deg_y M_2=2`), the Euler leading-part extraction I3a (`deg L_1=1, deg L_2=2`, `M_1−L_1` y-independent), and the hyperplane witness C3.
- Four off-default ε (−0.7, 0.25, 1.3, −2.5) at both weights: the numeric determinant identity `det M_ε = det(θ₀)²det(w)det(1+ε Da)²` to 1e-8 relative (e.g. LHS=RHS=257443 at ε=−2.5).

This closes the named gap: the identities are ε-symbolic and w-symbolic, so results 1-3 hold for every ε and every positive diagonal w as algebraic identities, and result 3 does **not** need narrowing. I re-derived the determinant identity independently by hand as `det(B_ε^T w B_ε)=det(B_ε)²det(w)=det(θ₀)²det(w)det(1+ε Da)²` with `B_ε=(1+ε Da)θ₀`, which is weight- and ε-independent by construction and agrees with the machine result.

**Anchor and kept sentences, checked live.** `grep -c` gives the anchor `These are statements within the affine dressing subclass of the` exactly once (L4477), and each of the four kept sentences (`the bounded-geometry relaxation named above remains open`, `bounded-geometry hypothesis`, `recorded here and left open`, `operator-norm Neumann criterion is unavailable`) exactly once. The generator independently asserts the same and that the anchor is preceded by a CRLF blank line.

**Payload hygiene, measured on the bytes.** `payload_src_r1.tex`: 5245 B, 99 CRLF, 0 bare LF, no BOM, max source line 79 B, 31 distinct backslash commands, sha1 `d35fe7750c9698779a8785290490205bc86fa6ed` — all matching the proposal. 0 `\label`/`\ref`/`\eqref`/`\cite`; 0 process-language matches; the paragraph head and the closer each occur once. The spliced `appH-spliced-r1.tex` re-hashes to `5e68dd9d80bbf9fbd7120147bc2b0f86c6f0af56`, 1885536 B, 12013 CRLF, and `1880287+5249=1885536`, `11912+101=12013` close.

**Barred-class comparison (the dispatch's first attack).** The bounded negative is genuinely **outside** the 349 barred class, not a re-attempt inside it. The barred class is unweighted `L²`: `proposals/349-operator-side-link-state-clause/review-r3.md` L183 - "**DERIVED within the declared class** (constant-θ₀ Darboux class, Euclidean section, weights `w>0`, ξ=1, dressing of degree at most two in y, the scalar reduction with the label index frozen at a fixed value, symbols with φ̂(0)=0, unweighted `L²(ℝ⁴,dy)`, `P_X = P_0 + εP_1 + ε²P_2` with `P_0 = Σ_l w_l ad²_{y^l}` as free part, and `D_vφ ≠ 0` for the chosen `v` where that statement is used):" and its no-go at L200 - "**Bounded negative, unchanged in scope.** Within the class above, the analytic-perturbation relative-boundedness hypothesis is unavailable **for this decomposition**, and the operator-norm Neumann criterion fails for every `ε≠0` whenever `Q_vvφ ≠ 0`. **This closes nothing** (hard rule 3). …". The frontier key `bounded_negative_class_post349diff` names avenue 1 (bounded-geometry / weighted-norm, "which changes the weight side and therefore the norm") as one of the four routes **outside** the barred class. 350 changes the norm to a weighted one, so it is a new scope, and group E's `u≡1` row is labelled as a control on the weighted rows, not a re-derivation. I confirm no claim restates the barred negative inside its class as though new.

**Weight-invariance: exact vs asymptotic (the dispatch's second attack).** The distinction is real and honestly carried. The exponential member factorizes exactly (shape-ratio spread 2.22e-16); the polynomial member only asymptotically (spread 5.06e-1 over t=0..2 falling to 8.06e-2 over t=4..6). The proposal states the proposition "in the asymptotic form for the polynomial case, not as an exact identity" (Decisions Taken 2), and the payload line 72-73 says the factorization "holds exactly for `u=exp(-ρ·y)` and asymptotically for `u=⟨y⟩^{-σ}`." The distinction does **not** undermine the closure claim: the no-go is "no finite relative bound", which needs the ratio unbounded as t→∞, and the asymptotic growth supplies that. An asymptotic witness is not used to claim an exact identity, so the dispatch's caution is respected.

**Scalar-reduction scope (the dispatch's third attack).** Acceptable, not a silent narrowing. The corpus record is label-indexed — `chapters/appH-microscopic-proofs.tex` L4201 - "-2\mathrm i\sum_lw_l\,[(\theta_0^{T}F\theta_0)^{lk},\phi_l]_\star," — and the pack freezes the label at 3. This is disclosed in §1, in group G, and in the proposal's remaining-open-step item 4 ("Whether the principal-symbol identity and the pointwise determinant criterion survive the full label structure is **unresolved**"). The payload claims nothing about the full label-indexed operator.

**Adverse scout evidence (the dispatch's last attack).** Honestly reported, not buried. The proposal's "Adverse scout evidence: it SURVIVES" block quotes `reports/sme-scout-20270101-0924.md` L108 - "**Direct answer to the dispatch's question in (c):** I found **no** verified theorem stating that "bounded derivatives plus a weight" is sufficient for a Neumann or parametrix construction where the operator norm is not." — and L162 - "…but no verified theorem turns it into a convergent resolvent series." I read both lines live and confirm the proposal's characterizations match. Nothing in the package produces a convergent resolvent series, and the payload closer says so.

**Citations.** No new or changed BibTeX entry is proposed and `bib/` is untouched (`git status` clean), so `citecheck.py` had no entry to run and I ran none. The proposal marks every literature claim (Fulsche–van Luijk, Cappiello–Rodino–Toft, the sg-calculus scale) "not independently verified"; I confirm the scout lines it leans on exist and say what the proposal says, but I do **not** independently verify the primary sources, and I mark them not independently verified here too. Result 5's Shubin-scale membership is proved by direct degree counting in the pack and does not rest on a cited theorem.

## Findings

### MINOR 1 — proposal-side mis-recording of one compile-probe count (no manuscript effect)

**Location:** `proposals/350-bounded-geometry-weighted-norm-symbols/proposal-r1.md` L464-466 - "Four PDF text probes each found exactly once: the paragraph head, the status-line tail, the weight-invariance sentence and the anchor sentence that follows the insertion." — and L563-564 - "`734 pages`; all four probes / `1`;".

**Finding:** the status-line-tail probe is not found once. The pack's own recorded log and my re-run both report `proposals/350-bounded-geometry-weighted-norm-symbols/output_cert_350_r1.txt` L36 - "probe 'completion PROGRAMME CONDITIONAL.': 11". That phrase is a standard paragraph closer, not payload-specific: `grep -c "completion PROGRAMME CONDITIONAL" chapters/appH-microscopic-proofs.tex` gives 7 source occurrences (11 in the rendered PDF after line/page reflow). The three payload-specific probes (paragraph head, weight-invariance sentence, anchor sentence) each found exactly once, which is what actually verifies the splice; only the fourth is common.

**Reason:** it is a description of a verification run, not a mathematical claim, and it does not touch the payload, the overfull-box verdict (which is the box comparison, not the probes) or any integrated text. The `cert_350_r1.py` probe logic tests `n > 0`, not `n == 1`, so the PASS is correct; only the proposal's prose is inaccurate.

**Required action: none for integration.** Smallest correction, for the record: "the paragraph head, the weight-invariance sentence and the anchor sentence each found exactly once; the status-line-tail probe `completion PROGRAMME CONDITIONAL.` is a common closer (7 source occurrences in appH, 11 rendered) and is not payload-specific, so the probe is a presence check, not a uniqueness check." No new physics, no new assumption.

### No blocking or major findings

Every load-bearing identity, the anchor, the kept sentences, the splice arithmetic, the compile margin, the off-default parameter coverage and the claim classifications were checked and hold. I re-derived the three load-bearing identities (principal-symbol split, determinant identity, Euler leading-part extraction) both by machine at off-default parameters and by hand; none is false, circular or unsupported.

## Scope of what is established

**DERIVED within the declared class** (constant-θ₀ Darboux class, Euclidean section, `w>0` diagonal, ξ=1, dressing of degree at most two in y, the scalar reduction with the label frozen at 3 — a disclosed restriction of the label-indexed corpus record — and, for the bounded negative, `D_vφ≠0` and a weight whose translation action factorizes):

- the exact principal-symbol identity `σ_{P_X}=k^T M_ε(y)k+iQ` with `deg_k Q, deg_y Q ≤ 1` and `Q≡0` on the affine subclass (results 1-2); established, exact symbolic, verified at off-default weights and ε;
- the congruence and `det M_ε(y)=det(θ₀)²det(w)det(1+ε Da(y))²`, positivity iff pointwise non-vanishing (result 3); established, verified at off-default weights and ε;
- the hyperplane witness showing the pointwise condition can fail at some y and hold at others (result 4); established;
- `M_1` affine, `M_2` quadratic with nonzero leading parts, `S_i(y)` unbounded (result 5); established for the checked family by exact degree + Euler extraction;
- `P_1∈sg^{2,1}`, `T_1:H^{s,r}→H^{s,r-1}`, `P_2∈sg^{0,2}` (the Shubin shift); established by direct degree counting, the *naming* conventional;
- the weight-invariance of the Lemma C obstruction for factorizing weights (the bounded negative); established as a proposition under the factorization hypothesis, exact for `exp(-ρ·y)`, asymptotic for `⟨y⟩^{-σ}`.

**CONDITIONAL / not derived:** the loss of the corpus uniform criterion (result 6) is correctly classified **Conditional** — the criterion is sufficient and was derived under constant `Da` where the plane-wave reduction is exact, so its failure on the wider class is a statement about what does not widen over, **not a divergence theorem**; the proposal's Special instruction 1 binds me to read it that way and I do. Everything beyond the affine subclass (the state clause, resolvent convergence, the identification sub-problem, the Presentation-A algebra, the centre beyond first order, any Lorentzian section) and **`ass:dictionary`, derived nowhere**, remain open. The label-indexed extension of results 1-5 is unresolved (remaining-open-step item 4).

**The bounded negative closes nothing beyond its class** (hard rule 3). It rules out the weighted-norm route to the operator-norm Neumann criterion **for factorizing weights only**. It does not close Problem A, does not close avenue 1 in full, and does not touch the general bounded-geometry hypothesis.

**Status.** Problem A remains **Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.** No label, priority or completion classification is proposed or changed.

**Open avenues after this no-go, ranked** (I name the hypothesis each relaxes without developing any as research; this follows the 349 grantor's list at `review-r3.md` L206-213, narrowed by 350):

1. **Route (a), deriving `ass:dictionary` from the matrix model** — the other branch of the Problem A item and the highest-value target overall; per the 2026-11-20 derivation-first directive it outranks further edges on the dependent problem. Not a relaxation but the independent branch.
2. **A different free part, or no Neumann series** (349 avenue 3) — Lemma C is scoped "for this decomposition"; treating the full `P_X` as free, or a parametrix in place of a Neumann series, sidesteps the relative-bound hypothesis that 350 shows is weight-invariant. Now the most promising *within-core* relaxation, since the norm axis (avenue 1) is narrowed.
3. **The Kato analyticity route** — the scout's L157/L162 "only verified route that would connect existence to convergence of the ε-recursion"; it needs a relative-bound estimate NAMCG has not stated, which 350 shows no factorizing weight supplies.
4. **A change of space to a NON-factorizing norm** (349 avenue 2) — modulation-space / FBI-type norms whose translation action does not factorize; 350 closes exactly the factorizing case, so this avenue survives only for non-factorizing weights.
5. **A weaker topology** (349 avenue 4) — sector-wise or strong-operator convergence is not killed by an infinite operator norm.
6. **Extending the no-go to non-factorizing weights** — least promising as a next package while anything positive-aimed is open; the proposal itself ranks it at the bottom of its list, and its only plausible outcome is the same no-go in a further named class.

Within-core routes could relax, without my originating them: the decomposition/free part (2), the topology (5), or the coefficient class. The norm axis (1 of the 349 list) is now narrowed to non-factorizing weights.

## Recommended disposition

**ACCEPT. Integrate as-is.** The text is ready for the integrator. Splice `proposals/350-bounded-geometry-weighted-norm-symbols/payload_src_r1.tex` (normalized to the 5249 B / 101-CRLF payload, sha1 `2870cda4…`) before the anchor at `chapters/appH-microscopic-proofs.tex` L4477; expected POST `5e68dd9d…`, 1,885,536 B, 12,013 CRLF, payload at lines 4477-4577, anchor at 4578. Do **not** splice any earlier round. The integrator must re-verify the anchor against the live tree at integration time, since another chain may have moved it.

The package is coherent and appropriately sized: one declared class, one anchor, one additive paragraph, five positively-scoped results plus one bounded negative that share the same dressing class and the same Lemma C mechanism. No separation or consolidation is requested. The researcher's own disclosures — the scalar-reduction restriction, the asymptotic polynomial member, the modest linear growth of the group-E witness, the named parameter-coverage gap, the overfull-box first-attempt failure, and the adverse scout evidence — are all carried honestly rather than papered over, and the one gap they named (off-default coverage) is closed by my independent re-derivation rather than by narrowing the claim.

**Milestone question, decided.** I grant **no milestone**. Trigger 2 asks for a new no-go that "rules out a class of routes the manuscript currently keeps open"; this package rules out a *subclass* of avenue 1 (factorizing weighted norms, Neumann-criterion route only) while avenue 1 stays open for non-factorizing weights and the general bounded-geometry hypothesis is left explicitly open, and the positive results supply derivation-grade data without deriving a remaining step, so trigger 1 is not met either. MILESTONE.md lists "restatements with sharper scope" and bounded no-go results among the non-milestones, the researcher's own framing offers the fallback "routine item whose value is the redirection", and CLAUDE.md's derivation-first directive deprioritizes a headline that extends a bounded no-go to a new class. Because no milestone is granted, protocol 3(b) does not fire and I owe no full scan; I performed digest + targeted reads and say so.

**No `LABEL-CHANGE-PROPOSED`** (the closer restates the ledger verbatim). **No `AUTHOR-DECISION`** (no status/priority/completion change). **No `PRIOR-CLAIM-ERROR`** (no merged or accepted claim is wrong; the 349 payload and the corpus records are intact). **No `SME-CONSULT`** (the verdict turns on NAMCG-internal derivations I verified here, not on a literature question; the literature claims are auxiliary and marked not independently verified). **No `RESEARCHER-DECISION`** (the one open choice, the parameter-coverage gap, is resolved by my off-default re-run, so no narrowing is required; MINOR 1 is a factual mis-recording, not a direction/method/notation choice). **No `BREAKTHROUGH`** (a bounded no-go plus positive data is not a critical-path derivation, a label change, or a decisive resolution).

## Corrected snippet

No LaTeX correction is needed; the payload introduces no false statement and needs no new physics or assumption. The only correction is proposal-side and is recorded in MINOR 1 above (the probe-count sentence at `proposal-r1.md` L464-466 and L563-564); it has no manuscript effect and does not require another round.
