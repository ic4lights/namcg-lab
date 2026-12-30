I have completed all verification. Here is my review.

VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: first | OPEN: 0/2

## Verdict

The conditional reduction is sound and I re-derived it independently in my own convention, but the proposal's stated left-hand side `dC^lift/deps|_0 = -Q_0(δD_X)Q_0` is not established as written — it silently holds the gauge term fixed (contradicting both the corpus record at appH L2588-2597 and the pack's own docstring) and leaves the induced-density factor of the lifted restriction unassigned — so two majors must be closed before acceptance.

## Source reading

**Digest + targeted reads. No literal full `chapters/` scan was performed; protocol 3(a) is UNDISCHARGED** (last literal scan ordinal 222; the ledger carries it through ordinal 233). The author-directed substitute was used: targeted full reads of every relied-upon passage plus tree-wide contradiction greps. I state explicitly that I did **not** perform a literal full scan, and I make no full-scan claim.

Digest status: `scratch/digest.md` head `228d735c492e711abe18f56550495ee58976efa3`, tree-hash `af113266f16893e2`, chapters-hash `210ba8b7c73df296`, 30 files, `dirty-chapters: yes` (expected; the author commits `chapters/` personally). I did **not** run `make_digest.py` (it writes) and, per standing memory, `--check` is no evidence of freshness on this tree, so I re-hashed every pin I relied on from live bytes:

| file | sha256 (16) | bytes | digest blob |
|---|---|---|---|
| `chapters/appH-microscopic-proofs.tex` | `360180a3619eddab` | 1,820,239 | `360180a3619e` ✓ |
| `chapters/ch17-agenda.tex` | `d21372c7cf796f05` | 40,850 | `d21372c7cf79` ✓ |
| `proposals/327-.../proposal-r1.md` | `6750e80b96b34c7e` | 23,709 | (matches the dispatch's `6750e80b`) |
| `proposals/327-.../verify_327_r1.py` | `2dcb9748b8f1438c` | 9,909 | — |

`chapters/` shows `M chapters/appH-microscopic-proofs.tex` (the accepted 325/326 integrations awaiting the author's commit); `bib/` is unmodified. No file was unreadable.

Read in full or at the relied-upon ranges: `CLAUDE.md`; `MILESTONE.md` in full; `proposal-r1.md` in full; `verify_327_r1.py` and `output_verify_327_r1.txt` in full; `proposals/325-.../proposal-r2.md` and `review-r2.md` in full; `proposals/326-.../review-r2.md` L140-156; `chapters/appH-microscopic-proofs.tex` L1-40, L2575-2634, L2896-2931, L3090-3125, L3550-3749, L4480-4501, L6700-7127; `chapters/ch17-agenda.tex` L684-773; `reports/graph/frontier.yaml` L5900-5955; `reports/ledger.md` L9946-9988; `scripts/payload_kit.py` (`selftest`, `GuardConfig`, closer token).

**Protocol 3(c).** A conditional sub-lemma paragraph would be **additive** and changes no definition, no existing assumption, no scope statement and no status passage, so 3(c) is **not triggered** — the same reading the 325 and 326 reviews reached for their additive payload paragraphs. It *would* be triggered if an integration also edited a scope statement (e.g. the not-do lists at appH L2296, L2681, L2930, or the Missing-step paragraph itself) or introduced a **labelled** assumption. The DRAFT introduces no `\label` and no `\cite` (verified: counts 0/0/0), so as drafted it stays inside the additive case.

## Claim under review

**Claim (round 1, conditional sub-lemma).** Let `ω_lift` be the lifted quasi-free state (restriction of the Gaussian kernel about `X` to the lifted algebra) and `ω_prep` the state prepared by the background dynamics. Under (H1) `ω_prep` quasi-free on the lifted cut algebra with `ε`-differentiable covariances, (H2) both reduce at `ε=0` to the same constant-block prepared state of covariance `C_0`, (H3) both carry the same cut dressing with generator `Ξ`: the first-order change of each restricted covariance is `dC/deps|_0 + [C_0,Ξ]`; the two `[C_0,Ξ]` factors are the same matrix and cancel; hence first-order identification is equivalent to `dC^lift/deps|_0 = dC^prep/deps|_0`, the left-hand side being `-Q_0(δD_X)Q_0` and the right-hand side the named missing step.

**Original target.** The Problem A item of `sec:ch17-done` (ch17 L721-723, verbatim): *"Problem~A: Assumption~\ref{ass:dictionary} is derived, or the chains of the other items are re-derived without invoking it. Renaming the same map does not meet this item."* Current ledger status quoted verbatim from live bytes (appH L16-17): *"Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."* The package targets route-(b) Missing-step **sub-problem 1, STATE clause** (appH L3713-3714: *"constructing that algebra on nonconstant backgrounds, with its slice, canonical momenta, state and centre"*). `Status: OPEN. Priority: CRITICAL PATH.` The standing caveat (appH L3719-3721, verbatim: *"Neither sub-problem is part of the statement of Assumption~\ref{ass:dictionary}, and the two do not meet the item by themselves"*) is honoured.

**Critical-path set re-derived from the current sources** (ch17 L720-752): A, B, C, D1, E, F, G-derived, N; H, I, J optional within their stated scopes (ch17 L705). No discrepancy with the problem-ledger appendix. No label is touched.

**Insertion anchor.** The proposal names the anchor as *"immediately after the sentence 'The identification of this state with the state prepared by the background dynamics is not constructed here.'"* I verified the sentence exists and is unique: the two-line string `of this state with the state prepared by the background dynamics is not\r\nconstructed here.` occurs **exactly once** in live bytes, at appH L3602-3604. **But the placement is wrong** (Finding F8): appH L3605 begins `(v) \emph{Centre.}`, so inserting there would split the 325 payload's `(i)`–`(v)` enumeration. The unique canonical anchor used by both the 325 and 326 generators — `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:` — occurs **exactly once** (independently confirmed; the one-line stem occurs **9** times, matching check A2), and sits at L3702, immediately after the 326 payload's closer at L3700.

## Checks performed

**Reproduction pack, run first.** `python -I -B proposals/327-a-lifted-versus-prepared-state-identification/verify_327_r1.py`: exit **0**, stdout **byte-identical** to `output_verify_327_r1.txt` (both sha256 `87ce76ba6558a75bcb3e…`, 1,873 B), final line `--- summary: 20 checks, 0 failures ---`. No mismatch, so no blocking finding from the pack.

**Every control has teeth — I injected perturbations rather than trusting the docstring.** I re-executed the pack source with nine single-point perturbations (in memory; no file written). Each intended control fired:

| perturbation injected | result |
|---|---|
| `B → diag(1,3)` (commutes with `A`) | `FAIL B0` fires, `[A,B]=[[0,0],[0,0]]` |
| B2 assertion inverted | `FAIL B2` fires |
| `Ξ → 0` | `FAIL C2` fires, `[C0,Ξ]=[[0,0],[0,0]]` |
| commutator sign flipped in C1's target | `FAIL C1` fires |
| C4b assertion inverted | `FAIL C4b` fires |
| `S` made antisymmetric in D1b | `FAIL D1b` fires, sym Hessian term `= 0` |
| D1 factor `½ → 1` | `FAIL D1` fires |
| E2 shifted by `I` | `FAIL E2` fires |
| E1 evaluated at `ε=1` | `FAIL E1` fires |
| C3 tolerance `1e-6 → 1e-20` | `FAIL C3` fires |
| A3 expected count `1 → 7` | `FAIL A3` fires |

No DEAD control. Baseline re-run: 0 failures.

**Shared tooling.** `python -I -B scripts/payload_kit.py selftest` → `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`, exit 0. **No generator and no spliced file exist this round** (the proposal ships no payload), so there is no `payload_kit.py cert` line to re-run and **no out-of-repo compile certificate to check**; I note that explicitly. `scripts/citecheck.py` is **not applicable**: the DRAFT contains no `\cite`, no BibTeX entry is added or changed, and `bib/` is unmodified. Consequently **no literature was independently verified**, because no literature claim is made. `scripts/build_check.py` was **not** run (exclusive integrator step; no candidate bytes exist).

**Independent re-derivation (my own convention, 3×3, different symbols and matrices from the pack).**

1. **State/cut split with the exact matrix exponential**, `Ξ` real antisymmetric 3×3, generic symmetric `C_0`, `C_p`: `d/dt|_0 [e^{-tΞ}(C_0+tC_p)e^{tΞ}] - (C_p + [C_0,Ξ]) = 0` — **True**. The pack's C1 uses first-order truncations of the exponentials; the product rule makes the two agree, and my exact-exponential run confirms it. `[C_0,Ξ] ≠ 0` — teeth confirmed.
2. **Two-state cancellation**: `(g(C_p) - g(C_p')) - (C_p - C_p') = 0` with `g(C) = C + [C_0,Ξ]` — **True**, with `C_p - C_p' ≠ 0`. This is linear algebra: an identical additive term cancels under subtraction. Valid, and I record plainly that it carries no independent content beyond the hypotheses it presumes (Finding F10).
3. **Resolvent derivative**, 3×3 `A`, `B` with `[A,B] ≠ 0`, different from the pack's 2×2 pair: `d/de(A+eB)^{-1}|_0 + Q_0BQ_0 = 0` — **True**; the second-order residual coefficient equals `-BQ_0BQ_0`, nonzero — the truncation is not exact.
4. **Restriction commutes with the derivative** (linearity): `d/de[P(A+eB)^{-1}P]|_0 = -PQ_0BQ_0P` — **True**.
5. **The gauge-term test — the decisive check behind Finding F1.** With `A`, `B` as in (3) and a generic `δg = G ≠ 0`, `d/de(A+e(B+G))^{-1}|_0 + Q_0BQ_0` is **nonzero**, with every entry of order `10^{-2}`–`10^{-1}` of the kernel scale (e.g. `-62892/2948089 ≈ -2.13e-2`). So omitting `δg` is not a harmless convention: it leaves a genuine first-order error.

**Corpus verification (all read verbatim, not inherited).** appH L2909-2914 (the state/cut split, with `C_0` and `[C_0,Ξ]` exactly as the proposal quotes); L2913 (the two-factor decomposition); L2914 and **L3096** (`C_0` = *"the covariance of the vacuum of the constant block"*); L2577-2578 (**`Q_{X,g}` = the inverse of `D_X + g`, the kernel of the Gaussian action about `X` with a gauge term `g = ξ^{-1}G^*G`, and *"the kernel of the two preceding paragraphs is `Q_{X,g}` with `G = G_X`"***); L2586-2597 (the corpus's own first-order kernel change: `δQ = ε([N_χ,Q_x] - Q_x δg Q_x) = -Q_x δP Q_x` with `δP = ε[N_χ,D_x] - εξ^{-1}[L_s,G_x^*G_x]`); L3557-3634 (the 325 payload, in particular (iii) L3594-3597 the graph restriction with the induced density, (iv) L3598-3604, and the closer L3627-3634); L3636-3700 (the 326 payload, in particular L3653-3658 the relabelling Jacobian density and `div(θ_0b) = ½θ_0F`, and the closer L3693-3700); L3702-3732 (the Missing step and the standing caveat); **L4487-4489** (*"At the constant block … the state prepared by the half-space is the vacuum of the free fields of `G` on `Π`"* — the corpus support for H2's constant-block claim); L3644-3661 and L6700-7127 (the half-space prepared-state records, see F3). `frontier.yaml` L5924-5942 read in full: `rank_post336: 2`, `state: untried`, `closure_relevance: gate`, `minted_post336` from review-r2 (326) L151 avenue 3, and a `lead_for_researcher` whose success criterion is *"a derivation-grade identification or a precise sub-lemma such as first-order covariance matching of the prepared state's two-point function on the lifted algebra"* — the proposal's quote of that criterion is accurate. `reports/ledger.md` L9987 confirms *"Next free ledger ordinal 234; next proposal ID 327."*

**Rule 7 numeric audit.** Every number the proposal quotes was machine-checked against live bytes or a re-run: `20 checks, 0 failures` ✓; appH sha256 prefix `360180a3` ✓; stem count `9` ✓ (my own byte count); `1/20000` and residual `1.3e-8`/`1.27e-08` ✓; sympy `1.14.0` ✓ (live); the B1 residual `[[-eps**2/2,0],[0,-eps**2/2]]` ✓; the C1 derivative entry-for-entry ✓; the E2 value `[[0,-1/2],[-1/2,0]] = -Q_0BQ_0` ✓ (I recomputed it by hand); the `O(ε²)` coefficient `-BQ_0BQ_0` ✓ (and the pack's second-derivative value `[[-1,0],[0,-1]]` is exactly `2×(-1/2)`, consistent); `rank_post336: 2`, `state: untried`, `closure_relevance: gate` ✓; frontier `L5924-5939` ✓ (the edge's fields run to L5942; the cited span covers `id` through `rank_reason`). Every appH line range quoted by the proposal was tested programmatically and matched: L15-24, L2909-2914, L3602-3604, L3694-3696, L3711-3714, L2577-2578, L3096, L4487-4489, L3596-3597, L3657 — all **OK**. **No invented number and no invented citation found.** One trivial bookkeeping note: the proposal's "scan-due ordinal 234" is the researcher's reading; the ledger's own pinning ("carried through ordinal 233", frontier `next_full_scan_ordinals_post331: [232]`) is the authority, and no claim depends on it.

**DRAFT hygiene (mechanical, via the shared kit).** The DRAFT is 1,406 chars / 24 lines, pure ASCII, `\[…\]` balanced 1/1, `\(…\)` balanced 6/6, longest line 77 chars, **no `\label`, no `\cite`, no `\ref`**, and its paragraph title occurs **0** times tree-wide in `chapters/` (no duplicate-insertion risk). Run through `payload_kit.guards` with the Problem-A closer config that the 325 and 326 generators use (`closer_token = b"Problem~A remains OPEN"`), the DRAFT body reports **`['closer', 'closer-count']`** — it would fail the closer guard as written (F7).

## Findings

**F1 — major. Location:** `proposal-r1.md` §"The lifted state-change factor (established)" and the claim-table row *"Lifted state-change factor `-Q_0(δD_X)Q_0` | established"*; the Result box's left-hand-side clause.
**Finding:** The proposal writes `Q_X = (D_X + g)^{-1}` and then differentiates **only** `D_X`, silently holding `g` fixed, and classifies the result "established". Three independent sources contradict that scoping. (i) The corpus Gaussian kernel about `X` **carries** the gauge term: appH L2577-2578 defines `Q_{X,g} = (D_X+g)^{-1}` with `g = ξ^{-1}G^*G` and states that the kernel of the two preceding paragraphs is `Q_{X,g}` with `G = G_X`, so `g` depends on `X` and `δg ≠ 0` under a background change. (ii) The corpus's own first-order kernel-change record, appH L2588-2597, is `δQ = ε([N_χ,Q_x] - Q_x δg Q_x) = -Q_x δP Q_x` with `δP = ε[N_χ,D_x] - εξ^{-1}[L_s,G_x^*G_x]` — a rotation piece **and** a gauge-term piece, neither of which appears in the proposal. (iii) The pack's **own docstring** (`verify_327_r1.py` L16-17) says `d/deps Q_X = -Q0 (dD_X + dg) Q0`, i.e. it states the formula the proposal does not. Checks B0-B2 and E1-E2 verify only the `g`-fixed, no-rotation instance.
**Reason:** I verified the gap numerically rather than by inspection: with `A=[[3,1,0],[1,2,-1],[0,-1,4]]`, `B` the off-diagonal symmetric matrix and a generic `δG = diag(1,2,3)`, `d/de(A+e(B+G))^{-1}|_0 + Q_0BQ_0` is nonzero in every entry (largest `≈ -1383507/2948089 ≈ -0.47`). The bare formula is therefore false whenever `δg ≠ 0`.
**Required action:** Either (a) scope the lifted side explicitly — *"with the gauge term held fixed (`δg = 0`) and no orbit rotation (`N_χ = 0`), which is the instance the Darboux-lift state ingredient uses"* — and mark that as an extra assumption, or (b) state the full first-order change of appH L2588-2597. Option (a) is the smallest correction and needs no new physics. Reconcile the docstring with whichever is chosen, and re-classify the claim-table row from "established" to "established within the stated instance".

**F2 — major. Location:** the same sentence; `verify_327_r1.py` Part D and its docstring; hypothesis (H3).
**Finding:** The lifted covariance is the Gaussian kernel **restricted to the lifted algebra**, and the lifted algebra's one-particle space is *"the graph restriction of the constant-block one-particle space with the induced density"* (appH L3596-3597), whose first-order change is the relabelling Jacobian density `div(θ_0b) = ½θ_0F` (appH L3653-3658) — precisely the identity Part D checks. The proposal never says **which** factor of the split this density term belongs to. If it is state-side, `dC^lift/deps|_0` is incomplete (no density term appears in `-Q_0δD_XQ_0`); if it is cut-side, the cut-change factor is `[C_0,Ξ]` **plus** a density term and hypothesis (H3) ("the same cut dressing, with generator `Ξ`") does not exhaust the cut-side first-order data. Part D is presented in the docstring as one of *"the four algebraic facts the sub-lemma rests on"*, but the derivation uses none of it, so the pack does not resolve the question either way.
**Reason:** The frontier's own `requires_symbols` (2) names the canonical density as a symbol of this edge (`frontier.yaml` L5929), so Part D is not arbitrary — but an unexplained check is not a load-bearing one, and the cancellation that the sub-lemma headlines is exactly the step the density term could disturb.
**Required action:** State which factor carries the induced-density term. If it is cut-side and determined by the relabelling data alone (hence shared by both states and still cancelling), say so and extend (H3) to *"the same cut dressing and the same relabelling Jacobian density"*. If it is state-side, add it to the lifted side. Then either connect Part D to that statement or drop the docstring's claim that the sub-lemma rests on it. I do **not** claim the cancellation fails; on the natural reading the density term is state-independent and shared, but that is precisely what the proposal must establish rather than leave implicit.

**F3 — minor. Location:** §"Result", first paragraph.
**Finding:** *"the corpus does not construct that prepared state on nonconstant backgrounds … so the two-point function that would have to be matched is not available anywhere in the repository"* is broader than the record and broader than what was checked. The recorded absences are appH L3602-3604 and L3694-3696, both **scoped to the Darboux-lift construction**. Separately, the corpus does contain first-order records of a half-space-prepared state on **nonconstant** (radial-block) backgrounds — appH L6800, L6831, L6843-6847 and L7093-7113, the last defining `ρ_D` as the reduced density matrix of *"the state prepared by `H_- = {x^2<0}`"* on `Θ^{12}=1/F(r^2)`, `Θ^{34}=1/b(x^3,x^4)`, with the first-order change `c` of the coefficient fields of the Gaussian action, its insertions `ℓ_n[c]`, and the `P`/`R_π` symmetry identities at L7096-7100 including *"The state prepared by `H_+` has the doubled data with `-ε` in place of `ε`"*. These are replica-data statements in the Poisson limit (which invokes `ass:dictionary`, L7091/L7113), **not** a covariance on a lifted cut algebra, so they do not construct `ω_prep` for this edge — but they are the nearest corpus material to ranked avenues (ii) and (iii).
**Reason:** No literal full scan was performed, so "anywhere in the repository" is not verified tree-wide; and the adjacent records are directly relevant to the next round's routing.
**Required action:** Scope the absence claim to the Darboux-lift setting (as the frontier's `missing_inputs` does), and name appH L7093-7113 / L6843-6847 as leads for avenues (ii)-(iii) with the reason they do not supply `dC^prep/deps|_0`.

**F4 — minor. Location:** §"The reduction (the sub-lemma)", second bullet; the Result box's `(the constant-block Gaussian kernel / vacuum)`.
**Finding:** The proposal writes *"its covariance is the same `C_0 = Q_0`"*, using the slash as if it were a definition. The corpus has **two distinct symbols**: `C_0` is *"the covariance of the vacuum of the constant block"* (appH L3096, L2914), while `Q_{X,g}` is *"the inverse of `D_X+g`, the kernel of the Gaussian action about `X`"* (appH L2577). Their identification is an input, not a notation. The constant-block support claim itself **is** corpus-anchored and I verified it: appH L4487-4489 states that at the constant block *"the state prepared by the half-space is the vacuum of the free fields of `G` on `Π`"*.
**Required action:** State that the identification of the two constant-block objects is part of (H2), not a notational convention. The proposal's own fork analysis already says the equality "should be restated as a hypothesis rather than silently used" — make the Result box and the DRAFT say the same.

**F5 — minor. Location:** §"Special instructions for the gatekeeper", "Scope limits".
**Finding:** The scope list names the Darboux/Hilbert-Schmidt class, first order in the background gradient, `b` smooth, Euclidean section, and excludes the Lorentzian form, non-Darboux backgrounds, higher orders and the electric centre — but omits **Gaussian order**. The lifted state is the kernel of the *Gaussian action* (appH L2577) and the 325 review classified its state ingredient as *"conditional (Gaussian order; `Q_X` is a corpus object at Gaussian order about `X`)"*; quasi-freeness of the prepared state is likewise a Gaussian-order statement.
**Required action:** Add "Gaussian order" to the scope limits so the class limits travel with the result, as the 325/326 reviews require.

**F6 — minor. Location:** DRAFT paragraph; claim table.
**Finding:** Notation. (i) The DRAFT defines the first-order change of the restricted covariance as `dC/deps|_0 + [C_0,Ξ]` and then displays `dC_{lift}/deps|_0 = dC_{prep}/deps|_0` as the "state-change factors"; a reader will take the displayed left-hand side for the derivative of the **full** restricted covariance, which already contains `[C_0,Ξ]`. (ii) `Q_0` and `δ\mathsf D_X` do not match the corpus's `Q_{X,g}` / `Q_x` and `δ\mathsf P` (appH L2593-2595). The proposal does say symbols would be reconciled at integration, so this is a record-precision point.
**Required action:** Disambiguate the displayed derivative (e.g. `dC^{state}/deps|_0`, or "the derivative at the cut held fixed") and reconcile `Q`, `δD` to the corpus spellings before any integration.

**F7 — minor. Location:** DRAFT paragraph, closing sentence.
**Finding:** The DRAFT closes *"…and closes nothing in Problem~A."* CLAUDE.md requires a new conditional paragraph to "close with one scoped status sentence", and the corpus idiom in both neighbouring payloads is *"Problem~A remains OPEN; its completion remains PROGRAMME CONDITIONAL."* (appH L3633-3634, L3699-3700). This is not merely stylistic: I ran the DRAFT body through `payload_kit.guards` with the `closer_token = b"Problem~A remains OPEN"` config used by `make_payload_325_r2.py` and `make_payload_326_r2.py`, and it reports **`['closer', 'closer-count']`** — the DRAFT would fail the shared kit's closer guard as written.
**Required action:** Close with the corpus status sentence. Mechanical; no new physics.

**F8 — minor. Location:** §"Proposed changes", the stated anchor.
**Finding:** As analysed above, the named anchor (immediately after appH L3604) falls **between** ingredient `(iv)` and ingredient `(v)` of the 325 payload (L3598-3604 / L3605-3615), so a splice there would split an accepted payload's enumeration.
**Required action:** Relocate to the unique canonical anchor immediately before `\paragraph{Missing step.}` at appH L3702 (after the 326 payload's closer at L3700), which is where both prior payloads were spliced and which keeps every enumeration intact. The anchor is verified unique (count 1); the one-line stem occurs 9 times, so the two-line form is mandatory.

**F9 — trivial. Location:** DRAFT code block, first line.
**Finding:** `DRAFT - not for integration in round 1; no compile certificate shipped.` sits **inside** the ```latex fence as body text; pasted as-is it would typeset. It is a deliberate marker and the block is explicitly not for integration, so this is bookkeeping only.
**Required action:** Strip it at integration.

**F10 — trivial observation (significance).** The cancellation the sub-lemma headlines is linear algebra: an identical additive term subtracts out. I verified it four ways and it holds, but its content lies entirely in the hypotheses (H1)-(H3) it presumes, not in the algebra. Its real value is diagnostic — it names exactly which three statements must be proved and isolates the gap to one object — which is a legitimate "precise sub-lemma" under the frontier's own success criterion, but it is not a derivation of the missing step and, under the 2026-11-20 derivation-first directive, does not outrank attacking `dC^prep` itself. I record this so the ledger does not weight the package above its content.

**No blocking finding. No `PRIOR-CLAIM-ERROR`:** I checked every integrated statement the package touches (appH L2909-2914, L3096, L3557-3634, L3636-3700, L4487-4489) and none is contradicted; the `δg` defect (F1) lives only in the un-integrated proposal, and the 325 payload's own ingredient (iv) makes no resolvent-formula claim.

## Scope of what is established

**Proved (exact, verified by me independently of the pack).**
- The state/cut split `d/dt|_0[e^{-tΞ}(C_0+tC_p)e^{tΞ}] = C_p + [C_0,Ξ]` for real antisymmetric `Ξ`, confirmed with the exact matrix exponential in a 3×3 convention independent of the pack's 2×2 one, and with `[C_0,Ξ] ≠ 0`.
- The resolvent derivative `d/de(A+eB)^{-1}|_0 = -Q_0BQ_0` for non-commuting `A,B`, with truncation error exactly `-BQ_0BQ_0 ≠ 0`; and that restriction commutes with the derivative.
- That `-Q_0(δD_X)Q_0` is the correct first-order change **only** when `δg = 0` and `N_χ = 0`: I exhibited a nonzero residual of order `10^{-2}`–`10^{-1}` when `δg ≠ 0`.
- Every number and line reference the proposal quotes (rule 7 audit above); the reproduction pack re-runs byte-identically with every control firing under injected perturbation.

**Conditional (holds only under the stated hypotheses).**
- The two-state cancellation and the reduction to `dC^lift = dC^prep` hold under (H1) quasi-freeness with `ε`-differentiable covariances of the prepared state on the lifted cut algebra, (H2) a shared `ε=0` covariance `C_0`, (H3) a shared cut dressing `Ξ`. **(H1) is unproved and is the corpus absence**; (H2) and (H3) are assumptions, with (H2)'s constant-block support corpus-anchored at appH L4487-4489 but its `C_0 = Q_0` identification an input (F4), and (H3) not shown to exhaust the cut-side first-order data on the lifted cut (F2).
- The whole reduction is **first order**, in the Darboux/Hilbert-Schmidt class, `b` smooth, Euclidean, and — a qualifier the proposal omits (F5) — at **Gaussian order**.

**Open / not established.**
- `dC^prep/deps|_0` is **not computed**; the prepared state is **not constructed** on nonconstant backgrounds in the Darboux-lift setting; the full identification `ω_lift = ω_prep` is **not established**; sub-problem 1's STATE clause remains **OPEN**; Problem A is **not** advanced toward deriving `ass:dictionary`. The proposal says all of this explicitly and I found no overclaim of closure anywhere in it — the claim-classification table is accurate, including the row *"The sub-lemma closes sub-problem 1's STATE clause | not claimed (false; it only localises the gap)"*.
- The lifted side is not fully identified as written (F1, F2).

**DERIVED or PROGRAMME-CONDITIONAL:** **PROGRAMME-CONDITIONAL**, a conditional sub-lemma. Nothing here is DERIVED. `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.` No label change is proposed or made, none is warranted, and no author decision is required. Per CLAUDE.md rule 3 a conditional result does not close a problem, and the standing caveat (appH L3719-3721) means that even a sub-problem 1 closure would not meet the Problem A item. **Spacetime and the metric remain emergent**; nothing in the package or the DRAFT makes them fundamental, so no `REJECT` trigger applies.

**No-go content:** none. This is a positive-aimed conditional reduction; it rules out no route.

**Relaxations that could still favour the infrared / full-GR derivation**, ranked as I judge them (a scoping statement, not research origination):
1. **Compute `dC^prep/deps|_0`, or construct `ω_prep`** — the single object the reduction localises the whole gap to, and the upstream gating problem. Most promising. Corpus adjacency the researcher should consume rather than re-derive from nothing: appH L7094/L7098 give the first-order change `c` of the coefficient fields of the Gaussian action and its insertions `ℓ_n[c]` on radial-block backgrounds, and L7096-7100 give `P`/`R_π` symmetry identities for a prepared state on a nonconstant background — replica-data statements in the Poisson limit, not covariances, but the nearest existing material to a perturbative or symmetry-based response.
2. **Establish (H1)** — quasi-freeness with `ε`-differentiable covariances on the lifted cut algebra. Second most promising: it is the hypothesis that carries the corpus absence, and at Gaussian order the half-space Gaussian integral (appH L6800) suggests quasi-freeness is provable rather than assumable.
3. **Complete the lifted side** — upgrade `-Q_0δD_XQ_0` from the `δg=0` instance to the corpus's full first-order kernel change (appH L2588-2597) and assign the induced-density term (F1, F2). Cheapest, and required regardless of what (1)-(2) yield, because the matching condition is meaningless until its left-hand side is the right object.
4. **Establish (H2)** — that the lifted state's `ε=0` covariance and the constant-block prepared state's covariance are the same object (corpus `C_0` at appH L3096/L2914 versus `Q_{X,g}` at L2577). This removes an input from the reduction's base point.
5. **Establish (H3)** — that the cut-side first-order data on the lifted cut is exhausted by `Ξ` together with the relabelling Jacobian density.
6. **Beyond first order** (separate edge `A.beyond-first-order-algebra-all-orders`).

(1) and (2) are the two I judge most promising, because (1) is the object and (2) is the hypothesis gating it; (3) is the one I would insist on first because it is a correctness fix to what is already claimed.

## Recommended disposition

**(b) — record by slug in the ledger; no manuscript edit this round.** Reasons: (i) the headline object `dC^prep` is unconstructed and the left-hand side of the matching condition is not yet correctly stated (F1, F2), so a manuscript paragraph would record a conditional reduction whose two sides are both unsettled; (ii) under the 2026-11-20 derivation-first directive a paragraph whose value is diagnostic adds text to appH without advancing the derivation, and the reduction's real payoff arrives when `dC^prep` is in hand and can be recorded *together with* the object it matches; (iii) there is clean precedent in this very run — packages 323 and 324 are recorded in `reports/ledger.md` as *"ACCEPTED (… no manuscript edit; not integrated)"*, by slug, consuming **no** integration ordinal. Record it as **ordinal-free, by slug `327-a-lifted-versus-prepared-state-identification`**, with the two majors carried as required revisions and the ranked avenues above. **Do not consume ordinal 234** unless an integration actually occurs; 234 stays free for the next integrated item.

If the researcher prefers **(a) integration**, the revision round must deliver all of the following before any `ACCEPT` of text, and I will not accept a payload that skips any:
1. F1 and F2 closed (the lifted side scoped or completed; the density factor assigned; the pack docstring reconciled).
2. F3-F6 wording closed (absence claim scoped; `C_0` vs `Q_{X,g}` disambiguated; Gaussian order added to the scope limits; the displayed derivative disambiguated).
3. The DRAFT relocated to the unique Missing-step anchor at appH L3702 (F8), with the marker line stripped (F9) and the closer changed to `Problem~A remains OPEN; its completion remains PROGRAMME CONDITIONAL.` (F7) so the kit's closer guard passes.
4. A generator with the kit guards and positive controls, a canonical splice with PRE/INS/POST accounting, and the **full out-of-repo compile certificate** (`payload_kit.py cert … --probe …`): CRLF preserved, UTF-8 no BOM, 0 undefined references/citations, **0 Overfull `\hbox` above 2pt** against the recorded baseline (the 325/326 baseline is `total 1, > 2.0pt 0, max 0.245pt`), and `git diff --check` clean. I ran no build this round because no candidate bytes exist; the certificate is the integrator's and the author's precondition.
5. The integrator re-verifies the anchor against the **working tree** at integration time, not `HEAD`.

I recommend the researcher not integrate in the same round as the F1/F2 fixes if the fixes change the mathematics; a clean r2 with corrected text plus certificate is preferable to a patch on the DRAFT.

**Not a milestone, not a label change, not a breakthrough.** Fresh assessment against `MILESTONE.md`: **trigger 1** does not fire — no remaining step is derived; the missing object `dC^prep` is neither constructed nor computed, and the result is explicitly conditional. **Trigger 2** does not fire — no new no-go rules out any class; the corpus-absence statement is an absence, not an obstruction. **Trigger 3** does not fire — no merged or accepted claim is wrong; the `δg` defect is in the un-integrated proposal and I verified no integrated passage is contradicted. **Trigger 4** does not fire — no status, priority or completion-classification change is proposed, and the proposal recommends none. **Trigger 5** does not fire — no structural change to the NAMCG core and no scope change making a critical-path dependency optional; spacetime and the metric remain emergent. Per the 2026-10-14 directive a bounded conditional sub-lemma is **not** a `BREAKTHROUGH`, and I do not flag one. My `ACCEPT WITH REQUIRED REVISIONS` is a review verdict, not merge approval; only the author merges.

## Corrected snippet

No new physics or new assumption is needed for any correction below; the one extra assumption is marked explicitly.

**C1 (F1) — corrected lifted-side clause, for the Result box and the claim table.** Replaces *"The left-hand side is computable and equals `-Q_0 (delta D_X) Q_0`"*:

```
The left-hand side is computable. With the gauge term held fixed
(delta g = 0; an extra assumption, not derived here) and no orbit
rotation, the resolvent expansion of the Gaussian kernel
Q_X = (D_X + g)^{-1} gives dC^lift/deps|_0 = -Q_0 (delta D_X) Q_0,
restricted to the lifted algebra. In general the corpus first-order
kernel change carries, in addition, the gauge-term piece -Q_0 (delta g) Q_0
and the rotation piece (appH L2588-2597), so the formula above is the
delta g = 0 instance and the claim table must record it as such.
```

**C2 (F2) — the sentence that must be added, choosing one of two readings.** I do not choose for the researcher (that is the `RESEARCHER-DECISION`):

```
Reading A (density is cut-side): the induced density of the lifted
one-particle space (appH L3596-3597) has first-order change
div(theta_0 b) = (1/2) theta_0 F (appH L3657), which is determined by
the relabelling data and not by the state; it therefore belongs to the
cut-change factor, is shared by both states, and cancels with [C_0, Xi].
(H3) must then read: the same cut dressing with generator Xi AND the
same relabelling Jacobian density.

Reading B (density is state-side): it belongs to dC^lift/deps|_0, which
is then -Q_0 (delta D_X) Q_0 plus the density term, and the lifted side
must be recomputed before the matching condition can be used.
```

**C3 (F7) — corrected closing sentence of the DRAFT paragraph.** Mechanical; no new physics. Replaces *"…does not identify the two states, and closes nothing in Problem~A."*:

```latex
does not identify the two states, and closes nothing in
Problem~A. Problem~A remains OPEN; its completion remains PROGRAMME
CONDITIONAL.
```

**C4 (F8) — corrected anchor.** Replaces the stated insertion point:

```
File: chapters/appH-microscopic-proofs.tex
Anchor (unique two-line combination; the one-line stem
\paragraph{Missing step.} occurs 9 times, so the two-line form is
mandatory), verified to occur exactly once in live bytes:

\paragraph{Missing step.}
Either route of the Problem~A item of Section~\ref{sec:ch17-done}:

Splice: payload + anchor, immediately AFTER the 326 payload's closer
(appH L3699-3700) and BEFORE the Missing-step paragraph (L3702).
This keeps the 325 payload's (i)-(v) enumeration intact; the anchor
originally proposed (immediately after appH L3604) falls between
ingredient (iv) at L3598-3604 and ingredient (v) at L3605 and would
split it.
```

Relevant absolute paths: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\327-a-lifted-versus-prepared-state-identification\proposal-r1.md`, `...\verify_327_r1.py`, `...\output_verify_327_r1.txt`, `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex`, `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\ch17-agenda.tex`, `C:\Users\redgi\Projects\namcg-lab@gpu\reports\graph\frontier.yaml`, `C:\Users\redgi\Projects\namcg-lab@gpu\reports\ledger.md`.