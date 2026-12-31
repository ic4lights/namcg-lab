VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: first | OPEN: 0/2

# Gatekeeper review — proposal 330-a-d1-induced-density-formula, round 1

**Base:** `2de51a3` (HEAD, branch `local/gpu`). **Reviewer:** independent gatekeeper, read-only.
**Proposal:** `proposals/330-a-d1-induced-density-formula/proposal-r1.md`, 34,837 B,
sha256 `3a2e0764d91c6315ecf836dabd7c8822ee480c043af2aa5eae18ed65f5a46077` — **VERIFIED, exact match**.
**Pack:** `verify_330_r1.py`, 29,768 B, sha256(16) `61a6c928daabf582` — **VERIFIED, exact match**.

---

## Verdict

The central mathematics is correct and I re-derived every load-bearing equation independently; the
package makes no closure claim, changes no label, and keeps spacetime emergent — but two claim-classification
and framing defects must be corrected before acceptance: claim 11 is tagged `established` while depending on
the conditional claim 8, and the "vacuous at first order" consequence is presented on the one branch that
327's own hypothesis (H3) and 328's accepted record do **not** select, with the other branch mislabelled a
"mistake".

---

## Source reading

**Digest + targeted reads.** No full scan performed and none claimed.

- `scratch/digest.md`: `DIGEST CURRENT` (re-run by me, `python scripts/make_digest.py --check`),
  head `2de51a3`, `dirty-chapters: no`, 30 files. appH sha256(16) `360180a3619eddab` — **live-verified**.
  ch17 recorded as `d21372c7cf796f`; live sha256 is `d21372c7cf796f05` (the digest stores 14 hex chars for
  ch17 and 16 for appH; the proposal reproduces the digest strings verbatim, so no discrepancy in substance).
- Compact digest, tree-hash matches, all `chapters/` files marked unchanged. Per protocol this round is
  scan-exempt (see "Scan debt" below).
- Live reads performed in full: appH L11-26, L121-136, L2241-2250, L2281-2295, L2571-2582, L2641-2660,
  L2896-2918, L3557-3702, L3702-3740, L10035-10046; ch17 L681-760; ledger LF L9784, L9946, L10095-10155;
  frontier LF L144-204 (both the current `recommended_dispatch_post337` queue and the superseded
  `recommended_dispatch_post329` block); 328 `review-r3.md` L88-112 and `proposal-r3.md` L336-350,
  L512-548, L680-700; 327 `proposal-r4.md` L525-575 plus claim rows 6/7/17/21;
  `reports/sme-local-gpu-20261229-0149.md`.
- No unreadable files.

### LF-citation convention (applied throughout)

appH is CRLF with **0 bare LF** (re-measured: 1,820,239 B, 10,981 CR, 10,981 CRLF), so LF line = CRLF line =
index in a `b"\n"` split + 1. `reports/ledger.md` carries exactly **4 bare CR bytes** (re-measured, check L1),
so I cited ledger LF lines and never `splitlines()`. All appH and ledger citations below are LF-line
verified against live bytes.

---

## Claim under review

**Problem A** (`ass:dictionary`, the matrix-to-modular map), chain 4, the pathfinder TIER 0 upstream gate.

Quoted verbatim from the problem-ledger appendix, appH L15-17 (live):

> `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.`
> `Completion: PROGRAMME CONDITIONAL.`

*Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.*

**Original target**, ch17 L721-723 (`sec:ch17-done` item 1), live and verbatim:

> "Problem~A: Assumption~\ref{ass:dictionary} is derived, or the chains of the other items are
> re-derived without invoking it. Renaming the same map does not meet this item."

**Edge attacked:** 328 avenue 1, frontier `next_A1_lead` (frontier L179, `rank: 2`), whose `src` quotes
328 `review-r3.md` L100 verbatim — verified identical.

**Proposal's headline:** under reading (S) the induced density of the graph-restricted one-particle space is
the ambient-Lebesgue-induced density, giving (D-1) `= 1 + (eps^2/2)|grad(theta_0 b)_2|^2 + O(eps^3)` with
first-order coefficient exactly 0, versus (D-2) `= 1 + eps*(1/2)*theta_0*F + O(eps^2)`, orbit-invariant and
curvature-determined; the two are the induced densities of the two faces of the recorded flow
`T_eps(y) = y + eps*theta_0*b(y)`. No closure claimed.

---

## Checks performed

### Reproduction pack (run first, per protocol)

| Command | Result |
|---|---|
| `python -I proposals/330-a-d1-induced-density-formula/verify_330_r1.py` | `--- summary: 45 checks, 0 failures ---`, exit **0** |
| `python -I .../verify_330_r1.py --selftest` | all **5** perturbations `[FIRED]`, `0 missed perturbations`, `ALL PERTURBATIONS FIRED`, exit **0** |

Both match the orchestrator's recorded run and the captured `output_verify_330_r1.txt` /
`output_selftest_330_r1.txt` (I diffed my live runs against both captured files: **byte-identical**).
No DEAD control. All 19 `P`-block needles, both `L`-block pins and the `P19` absence re-scan reproduce.

The self-test perturbations are **genuine**, not vacuous: ST1 (height-sign flip, residual ratio ~2 vs ~8),
ST2 (spurious first-order density term), ST3 (symmetric `theta_0`), ST4 (dropped `O(eps^2)` height term),
ST5 (no conflation, `W=0`). Each recomputes an independent quantity and fails the original threshold.
**However**, the perturbations do not probe blocks C1-C4 or D5 — see Finding F5.

### Independent re-derivation (my own script, not the researcher's)

I re-derived the chain from the corpus definitions, independently of the proposal's prose:

- **GK-1** `(T_eps(y))_2 - sigma^2(y) = 0` identically, `sigma^mu = y^mu + eps*theta_0*b^mu` (appH L2650). **Confirmed.**
- **GK-2** Series inversion of `eta + eps*z(y_par,eta) = 0` gives `a_1 = -zeta_2|_Pi` and
  `a_2 = +zeta_2|_Pi * d_2 zeta_2|_Pi`, i.e. `eta = -eps*zeta_2 + eps^2*zeta_2*d_2 zeta_2 + O(eps^3)`. **Confirmed** —
  matches appH L3569-3570 at first order and the proposal's derived second-order term.
- **GK-3** `sqrt(1+eps^2*g)` expands to `1 + eps^2*g/2 + O(eps^3)`; `d/deps|_0 = 0`. **First-order
  coefficient exactly 0 confirmed.**
- **GK-4** `det(I + eps*M) = 1 + eps*tr(M) + O(eps^2)`. **Confirmed.**
- **GK-5** `div(theta_0 A) - (1/2)theta_0^{mu nu}F_{mu nu} = 0` for a **general** constant antisymmetric
  `theta_0` (independent symbols `t{i}{j}`, `i<j`), and `div(theta_0 d lambda) = 0`. **Both confirmed.**
- **GK-6** With `b = A - dG` the identity `div(theta_0 b) = (1/2)theta_0 F` still holds exactly. **Confirmed**
  (this is the step that needs both `theta_0` antisymmetric and the Hessian symmetry).
- **GK-7** First-order split of `P^T(C_0+eps*C_1)P`, `P = (1+eps W)(1+eps Xi)`, by central finite difference:
  general `W` gives `C_1 + W^T C_0 + C_0 W + [C_0,Xi]` (residual 2.3e-09); genuinely symmetric `W` gives
  `C_1 + {W,C_0} + [C_0,Xi]` (residual 2.2e-09); `W = 0` gives `C_1 + [C_0,Xi]` (residual 3.5e-10).
  **Confirmed**, and it reproduces 327 rows 7 and 21 independently.
- **GK-8** `sqrt(1+eps*g) = 1 + eps*g/2`, so the density factor `M_e = sqrt(w)` gives `W = g/2`; under the
  (D-2) reading `W = theta_0 F / 4`. **Confirmed.**
- **GK-10** The pack's `C1` value `0.44` reproduced by explicit double loop: `sum(theta_0*F) = 0.88`,
  half = `0.44`; both toy matrices confirmed exactly antisymmetric.
- **GK-11 (my own additional check, informative).** I tested whether the vanishing of (D-1)'s first-order
  coefficient is metric-independent. For a **general** constant ambient metric the first-order coefficient of
  `det` of the induced (pullback) metric does **not** vanish; it vanishes only when the metric has no
  slice-crossing components. **So reading (S) genuinely carries the load** and the proposal's `conditional`
  tag on claims 7-8 is correct, not over-cautious. This strengthens the package rather than weakening it.

### Corpus and citation verification (all against live bytes, LF convention)

Every citation in the proposal was checked. **All of the following verified verbatim:**

- appH L15-17 Problem A ledger label (exact three-field wording).
- appH L3565 `b = A - dG`; L3568-3571 slice as zero set of `J'_2 = sigma^2`, graph over `Pi` of first-order
  height `-eps(theta_0 b)_2`, IFT nondegeneracy `d sigma^2/d y^2 = 1`; L3577-3587 cut and transport;
  **L3586 `R_eps = {y : y + eps theta_0 b(y) in R}`** — the flow the proposal builds on;
  L3589-3591 Weyl isometry `(2pi)^{-2}|Pf theta_0|^{-1}`; **L3593-3597 the (D-1) record** (no formula);
  **L3653-3659 the (D-2) record with `div(theta_0 b) = (1/2)theta_0 F`, `F = dA` at L3657**;
  L3663 "graph restriction"; L3671 "flat density"; L3645-3646 orbit-shift slice height;
  L3659-3661 canonicity through `F`; L3693-3695 first-order-in-gradient scope; L3699-3700 closer.
- appH L2650 `sigma = y + eps theta_0(A - dG)`; L2288 Moyal remainder second order in derivatives;
  L2905 symplectic form; L126-133 trace pairing; L2283-2292 dressing.
- appH L3702-3732 Missing step; **L3709-3719 route-(b) sub-problems 1 and 2**; **L3719-3721 standing caveat
  "the two do not meet the item by themselves"**; L10040-10042 Problem A gates `ass:Sent-density`.
- ch17 L720-752: critical-path items **exactly A (L721), B (L724), C (L728), D1 (L732), E (L738), F (L740),
  G-derived (L743), N (L747)** — the proposal's re-derivation is **correct line by line**; L705 H/I/J optional;
  L688-693 B/F DERIVED only after A; L721-723 item 1 quoted exactly.
- ledger LF L10126-10127 "the (D-1)/(D-2) first-order distinction (provenance-conditional on 325) is a LEAD
  for future work, not a result" — **verbatim**; L10145-10147 Problem A unchanged; L10141 "the
  (D-1)/(D-2) contrast is provenance-conditional on 325".
- frontier L179 `next_A1_lead: {rank: 2, ...}` with the 328 review-r3 L100 quote **verbatim**; L184
  `derivation_first_qualification_post328_329slug` containing "328 avenue 1 (the (D-1)/(D-2) formula) -
  queued on the branch the review names first, with the vacuity branch recorded" — **verbatim** (the proposal
  renders the hyphen as an em-dash inside the quote; content identical).
- **Frontier task item (3) resolved:** the apparent L178-vs-L184 discrepancy is not a defect in the proposal.
  `next_A1_lead` is *defined* at **L179** (L178 is `queue_chain_4_problem_A`, which mentions it), and the
  derivation-first qualification is at **L184**. The proposal cites **both correctly** (L179 and L184). The
  mismatch was between the researcher's chat summary and the file, not inside the proposal.
- 328 `review-r3.md` L100 avenue 1 quote **verbatim**; L99-103 four ranked avenues confirmed.
- 327 `proposal-r4.md` **L556-557** "where \\(W\\) is the symmetric induced density of the graph / restriction"
  — **verbatim, wrap confirmed**; row 6 (`P_e = M_e O_e`, `M_e = 1 + eps W`, tagged **model**, "the corpus
  does not write the density factor into the restricted covariance") — **verbatim**; row 17
  (`dC^prep/deps|_0`, **unresolved**, "the named missing step") — **verbatim**; row 21 (N1, general `W`) — present.
- STALLED records: 307 at ledger LF **L9784**, 322 at **L9946** — both confirmed, and these are the only
  STALLED records in the tail.
- `reports/sme-local-gpu-20261229-0149.md` exists (31,576 B); it contains **zero** occurrences of
  "induced density", "D-1", "D-2", "theta_0 F" or "div(", and targets the omega-eps growth chain — the
  proposal's characterization is **accurate**.
- **DRAFT anchor facts (verified although no payload is proposed):** the block spanning appH **L3694-L3702**
  is **432 bytes**, sha256(16) **`3fcf1239a6d3089f`**, **1 occurrence** — all three exactly as recorded.
  The bare `\paragraph{Missing step.}` occurs **9x**, so it is correctly rejected as a standalone anchor.

### Alternative-rejection list (I initially mis-read this; corrected)

My first read of the `next_*` entries hit the **superseded** `recommended_dispatch_post329` block (frontier
L192-203) and suggested mis-mappings. Re-reading the **current** `recommended_dispatch_post337` queue
(L144-160), which `queue_chain_4_problem_A` (L178) declares to be carried unchanged, the proposal is
**accurate on every item**: next_2 "ATTEMPTED TWICE, ordinals 232/233 ... named residuals" (L147); next_3
"attacked by package 327 ... Residuals named by the granting review" (L148); next_4 "Rule 3 closeness - a
restriction of identities already derived" (L149); next_5 "Still NOT unblocked ... the gate is NOT lifted"
(L150); next_6 "carrier of the O(eps^3)+ clause", edge `A.beyond-first-order-algebra-all-orders` (L151);
next_7 "scopes the claim as a bounded sub-lemma" (L152); next_8 "all four post331 demotion reasons standing"
(L153). **No finding.** Recorded here so the orchestrator does not re-raise it.

### Shared tooling

No payload is spliced this round, so `payload_kit.py selftest` / canonical splice / compile certificate and
`build_check.py` do not apply, and the proposal says so explicitly. I confirm nothing under `chapters/` or
`bib/` was touched (`git status --short -- chapters/ bib/ namcg-book7.tex` is empty); the tree is dirty only
in `reports/` and `proposals/`. No citations were added, so `citecheck.py` has no new BibTeX entries to run.

---

## Findings

### F1 — major — Claim 11 is tagged `established` but depends on the conditional claim 8

**Location.** proposal-r1.md L302 (claim table row 11); L37-51 (Result C); L302 dependency string
"**(flow identity + 5 + 8)**".

**Finding.** Row 11 — "The two densities are the induced densities of the two faces of one flow" — is tagged
**established**, and its own stated dependency list includes claim **8**, which row 8 tags
**conditional** (on reading (S)). A claim cannot be `established` if one of its listed dependencies is
conditional. The proposal's own dispatch brief names reading (S) as "the load-bearing conditional".

**Reason.** The *identification* of the two corpus records with the preimage and image faces of one flow does
rest only on the flow identity (GK-1) and on a corpus reading, and is sound. But the *density value* on the
slice face — half of what row 11 asserts — is claim 8, conditional on (S). The DRAFT compounds this: it
states the (S)-conditional formula `w_eps = 1 + (eps^2/2)|grad(theta_0 b)_2|^2 + O(eps^3)` inside a paragraph
whose heading asserts the records "are distinct objects", so a reader of the claim table alone would take the
whole result as established.

**Required action.** Either (i) re-tag row 11 `conditional (on 8; the face identification itself is
established)`, or (ii) split row 11 into 11a "the two records are the preimage and image faces of one flow —
established" and 11b "the (D-1) face density is `1 + (eps^2/2)|...|^2` — conditional on (S)". Option (ii) is
preferred: it records exactly what is proved. The classification tally then becomes 9 established / 5
conditional / 1 input / 2 unresolved.

### F2 — major — the vacuity consequence selects the branch that 327's (H3) and 328's record do not select, and labels the other branch a "mistake"

**Location.** proposal-r1.md L52-60 (Consequence), L266-270 (Part 5 bullets and "Teeth"), L251
("the 327 sub-lemma's `W`, anchored to both records, conflates them").

**Finding.** The proposal's headline consequence is that under (S) `W = 0` and "the symmetry clause about `W`
is **vacuous at first order**". It presents the (D-2) branch only as an error case: "*if (D-1) is mistakenly
taken to be the relabelling Jacobian*, the first-order density factor is `(1/4)theta_0 F != 0`" (L268-270,
verify M4), and states "The corpus does not record which reading the sub-lemma consumes" (L59-60).

**Reason.** Two live sources point the other way, and the proposal does not cite either.

1. 327 `proposal-r4.md` **L551-552**, hypothesis **(H3)**: "carrying the same cut dressing with generator
   `Xi` and **the same relabelling Jacobian density**". The relabelling Jacobian density is the (D-2) object
   (appH L3653-3659). On 327's own hypothesis text the consumed object is (D-2), hence `W != 0` and the
   clause is **not** vacuous.
2. 328 `proposal-r3.md` **L693-699**, the accepted package this one extends: "The sub-lemma's `W` is
   **(D-2)**, the cut-relabeling Jacobian, which *is* non-trivial and *is* recorded (with formula), but which
   the corpus does **not** attach to the one-particle space."

The proposal's conflation finding itself is **correct and well supported** — 327 does use both wordings
((H3) "relabelling Jacobian density" vs the conclusion "symmetric induced density of the graph restriction"),
and that is exactly the defect. But having found the conflation, the proposal then resolves it by choosing
the branch that neither cited source names, while characterising the other branch as a mistake. The statement
"The corpus does not record which reading the sub-lemma consumes" is true of the *manuscript* corpus but
glosses over 327's (H3), which the proposal relies on elsewhere for the model.

**Required action.** Record 327 (H3) L551-552 and 328 proposal-r3 L693-699 beside the consequence; delete
the "mistakenly" framing of the (D-2) branch; and state the consequence as explicitly branch-conditional in
both directions — under (S)/(D-1) the clause is vacuous at first order, under 327's (H3)/(D-2) it is not.
See the `RESEARCHER-DECISION` question below for which branch the ledger record should foreground.

### F3 — required-minor — (D-2)'s sign: the corpus's own transport realises the minus sign

**Location.** proposal-r1.md L37-38 (Result B), L225-228, L234 (contrast table).

**Finding.** Result B is tagged **established** with `(D-2) = 1 + eps*(1/2)*theta_0*F` as the forward
convention, noting the pullback gives `-1/2 theta_0 F`. But the corpus's only recorded first-order transport
for the relabelling carries the minus sign: appH L3582-3586 gives
`d/deps <phi, 1_{R_eps} psi>|_0 = -int_{dR}(theta_0 b . n) phibar psi dsigma` with
`R_eps = {y : y + eps theta_0 b(y) in R} = T_eps^{-1}(R)`. So the density the corpus actually transports is
the pullback `1 - eps*(1/2)theta_0 F`.

**Reason.** The corpus never assigns a sign to "the Jacobian density of the relabelling" (L3653-3659 states
only `div(theta_0 b) = (1/2)theta_0 F`), and 328 `proposal-r3.md` L529-531 already recorded the same
convention pair. Tagging a sign as `established` when the corpus's own transport runs the other way is
imprecise. The structural contrast and the agreement condition `theta_0 F = 0` are sign-independent, so
nothing downstream breaks.

**Required action.** State in Result B that the corpus-recorded transport (appH L3582-3586) realises the
pullback sign, so (D-2) is established **up to** a convention the corpus resolves against the forward sign;
carry the `±` into the contrast table's (D-2) first-order-coefficient cell.

### F4 — required-minor — two of the five supports for reading (S) are off-point

**Location.** proposal-r1.md L196-204; DRAFT comment block L336-337.

**Finding.** Reading (S) is supported by appH L2905, L126-133, L3589-3591, **L2243, L2576**, L3671. The last
two concern the positive-definite form `h` on the **matrix index set** (the selection form `S_h`), not the
ambient measure on the label space `R^4` where `y` lives and where the graph and its induced density are
taken. appH L2243 in fact presents `delta_{mu nu}` as one admissible example ("**such as** `delta_{mu nu}` of
the Euclidean section"), not a fixed convention, so "the recorded section convention `h = delta`"
(L65-66, L424-425) overstates it.

**Reason.** The load-bearing supports for a flat label-space measure are appH L126-133 (`Tr W(f)W(g) =
(2pi)^{-2}|Pf Theta|^{-1} int fg`, flat measure on `R^4`) and L3671 ("the flat density"). Citing the index-set
form `h` for a label-space density invites the objection that (S) is less uniquely recorded than claimed.

**Required action.** Re-anchor the ambient-structure claim on L126-133 and L3671 (and L2905 for the
density-free symplectic pairing); drop L2243/L2576 or re-state them as concerns of the selection form only.
Adjust "the recorded section convention `h = delta`" to "`h` is a positive-definite form on the index set,
`delta` being one recorded example (appH L2243)".

### F5 — required-minor — verify-pack blocks C1-C4 and D5 have no teeth

**Location.** `verify_330_r1.py` L385-437 (block C), L303-315 (D5); proposal L387, L240-245.

**Finding.** C1 hardcodes `d1_coeff = 0.0` and tests `abs(d1_coeff) < 1e-15`; C2 hardcodes
`grad_z2_sq_p1 = 0.0, thF_p1 = 1.0, grad_z2_sq_p2 = 4.0, thF_p2 = 0.0`; C3 hardcodes
`thF_before = thF_after = 0.7`, `grad_z2_before = 1.5, grad_z2_after = 0.9`; C4 hardcodes
`thF_flat = d1_flat = d2_flat = 0.0`; D5 hardcodes `graph_first_coeff = 0.0`. Every PASS condition in these
five checks is therefore a tautology on literal constants, and none of the five self-test perturbations
probes them.

**Reason.** Claims 9 and 10 and the agreement condition `theta_0 F = 0` are said to be verified by C1-C4, and
the proposal describes C2 as constructing "two control profiles [that] separate the coefficients"
(L240-241). No profile is constructed: `thF_p1 = 1.0` is an assertion, not a curvature computed from an
`(A, G)`. The mathematics is correct — I re-derived GK-5, GK-6 and GK-10 independently and the separation is
generic — but the pack does not carry it, and the self-test gives false comfort about block C.

**Required action.** Either build the two separating profiles from an actual `A` (with `F = dA`) and `G` —
one with `|grad (theta_0 b)_2| = 0` on `Pi` but `theta_0 F != 0`, one with `theta_0 F = 0` and
`|grad (theta_0 b)_2| != 0` — and add a perturbation that fires on block C, or state in the proposal's
Verification-scripts section that C1-C4 and D5 are expository restatements rather than verifying checks.

### F6 — informational — "10,982 CRLF lines" is off by one

**Location.** proposal-r1.md L111-112.

The live appH holds **10,981** CRLF sequences (1,820,239 B, 10,981 CR, 0 bare LF; `b"\n"`-split yields 10,982
elements, the last empty). The digest reports "10981 lines". The proposal's "10,982 CRLF lines" is the
split-element count. Also, the digest stores 14 hex chars for ch17 (`d21372c7cf796f`) and 16 for appH; the
live ch17 sha256(16) is `d21372c7cf796f05`. No substance affected.

### F7 — informational — part of the claimed "upgrade" over 328 is already in 328's record

**Location.** proposal-r1.md L32-35.

The proposal says Result A "upgrades package 328's row 11 from *provenance-conditional* (325's formula taken
as input) to a conditional derivation from the corpus's own height record". 328 `proposal-r3.md` L690-692
already recorded: "The corpus **does** record the slice as a graph of first-order height `-eps(theta_0 b)_2`
at L3569-3570, so the `O(eps)` height is a corpus fact; only the density formula is 325's. This sharpens row
11 without promoting it." The genuinely new content is the ambient-density reading (S) and the explicit
`sqrt(1+|grad eta|^2)` formula with its `O(eps^2)` coefficient and orbit-dependence. Recommend the ledger
record claim only that increment.

### F8 — informational — the (D-2) branch's "hence symmetric" sits against appH L2908

**Location.** proposal-r1.md L266-267.

The proposal says the (D-2) reading gives `W = (1/4)theta_0 F`, "a multiplication operator (hence
symmetric)". appH L2908 records that "a symmetric map such as `1 + eps T_w` **changes `sigma` at first
order**", and the corpus covariance identity L2909-2912 (`dC_eps/deps|_0 + [C_0,Xi]`, no density term) is
derived from the `sigma`-preserving **orthogonal** `O_eps`. The (D-2) branch with a nonzero symmetric
multiplication `W` is therefore in tension with the corpus's `sigma`-preservation. The proposal already
labels the whole consequence conditional on 327's *model* (correctly, and verified against 327 row 6), so
this is a completeness gap rather than an error; one clause noting L2908 would close it.

### F9 — informational — DRAFT wording and right-margin caution (forward-looking only)

The DRAFT is clean of process language (no "as proposed", no "the researcher"), uses only
`\ref{ass:dictionary}` (defined and used throughout the corpus), and closes with the required scoped status
sentence. Two cautions for any future integration round: (i) "it derives
Assumption~\ref{ass:dictionary} not at all" is ungrammatical — should read "it does not derive
Assumption~\ref{ass:dictionary} at all"; (ii) the inline formula
`w_eps=1+\tfrac{\epsilon^2}{2}|\nabla(\theta_0 b)_2|^2+O(\epsilon^3)` is long for inline math and should be
checked against the 2pt Overfull \hbox threshold under author directive 2026-11-26 at integration time. No
build is required this round because nothing is spliced.

### Hard-rule audit — all clear

- **No closure claim.** L62-66 and L277-284 state it explicitly and repeatedly; the DRAFT closes with
  "Problem~A remains OPEN; its completion remains PROGRAMME CONDITIONAL."
- **No status/priority/completion-label change.** Verified: the proposal reproduces appH L15-17 verbatim and
  proposes none (L438-446). No `LABEL-CHANGE-PROPOSED`.
- **Emergence preserved.** The Euclidean structure used is a recorded section convention taken as input, not
  derived geometry (L64-66, L424-425); no fundamental metric or non-emergent spacetime is introduced. Nothing
  here would trigger the `REJECT` rule.
- **No invented numbers.** Every numeric value in the proposal was traced: 432 B / `3fcf1239a6d3089f` / 1
  occurrence / 9x paragraph (all re-measured); 1,820,239 B / 10,981 CR / 0 bare LF (re-measured); ratios
  [7.85, 7.92, 7.96], rel err 2.53e-06, [2.0, 2.0, 2.0], 1.2200, [3.99, 4.0, 4.0], 0.440000, 0.1750, 4.2197
  (all reproduced from my live pack run, and 0.44 and 1.22 re-derived by hand); 45/0 and 5/5 (re-run).
- **Scoped status sentence present** in the DRAFT.
- **Reading (S) classified as `input`, not a derivation** (row 6) — correct, and the load-bearing
  conditionality is honoured in rows 7, 8, 12, 13. The only classification leak is F1.
- **No definition, assumption, scope statement or status passage is altered.** Confirmed against the live
  tree: `chapters/` and `bib/` are clean at `2de51a3`.
- **Milestone: none.** Triggers 1-5 of `MILESTONE.md` assessed independently — 1 does not fire (no missing
  step derived; `dC^prep/deps|_0`, 327 row 17, is untouched), 2 does not fire (no no-go over any class),
  3 does not fire (I found no accepted claim to be wrong; F2 is a defect in *this* proposal's characterisation
  of 328, not in 328's record), 4 does not fire, 5 does not fire. This is a conditional clarification and a
  bounded conflation resolution — explicitly "not a breakthrough" under the 2026-10-14 directive.

---

## Scope of what is established

**DERIVED: nothing.** This package derives no step of the matrix-to-modular map.

**Established (verified by me, independent re-derivation):**

- The flow identity `(T_eps(y))_2 = sigma^2(y)` and hence
  `T_eps^{-1}(Pi) = {sigma^2 = 0}` = the dressed slice (GK-1).
- The slice height `eta = -eps*zeta_2|_Pi + eps^2*zeta_2*d_2 zeta_2|_Pi + O(eps^3)`, first order a corpus
  fact (appH L3569-3570), second order derived (GK-2).
- `div(theta_0 b) = (1/2)theta_0 F`, `F = dA`, for general constant antisymmetric `theta_0` and
  `b = A - dG`; and `div(theta_0 d lambda) = 0` (GK-5, GK-6). This is a re-derivation of a corpus identity
  (appH L3657), not new mathematics — as the proposal states.
- `det(I + eps*M) = 1 + eps*tr(M) + O(eps^2)`, hence the (D-2) first-order coefficient up to the sign
  convention of F3 (GK-4).
- `det(I + grad eta grad eta^T) = 1 + |grad eta|^2` (n = 3) and the surface-measure identity (D1, D2).
- The 327-model first-order split for general, symmetric and zero `W` (GK-7), reproducing 327 rows 7 and 21.
- The (D-1)/(D-2) records are two distinct corpus statements (appH L3593-3597 vs L3653-3659), and 327's
  sub-lemma uses both wordings — the conflation is real (327 L551-552 vs L556-557).
- (L-1) stands: the corpus records **no** formula for (D-1). My own re-scan of appH L3557-3700 finds no
  density formula token; `P19` reproduces.

**Conditional (on reading (S), an input — not a corpus sentence):**

- `(D-1) = sqrt(1 + |grad eta|^2)` and `= 1 + (eps^2/2)|grad(theta_0 b)_2|^2|_Pi + O(eps^3)`, first-order
  coefficient exactly 0 (GK-3). My GK-11 confirms this vanishing is **not** metric-independent, so (S) is
  genuinely load-bearing and the `conditional` tags on rows 7-8 are correct and not over-cautious.
- (D-1)'s `O(eps^2)` coefficient is orbit-dependent; (D-2)'s first-order coefficient is orbit-invariant.
- The 327 consequence, **in both directions** (see F2): vacuous at first order under (S)/(D-1);
  `W = (1/4)theta_0 F != 0` under 327's (H3)/(D-2).

**Open / unresolved (unchanged by this package):**

- (L-1) no unconditional (D-1) formula; (L-2) no real graph basis; `dC^prep/deps|_0` (327 row 17), the named
  missing step; routes (a) and (b) in full.
- **Problem A remains `Status: OPEN`, `Priority: CRITICAL PATH for the matrix-derived label`,
  `Completion: PROGRAMME CONDITIONAL`.** Spacetime and the metric remain emergent.

### Relaxations that could still favour the infrared / full-GR derivation, ranked

(These are the relaxations the sources already name; I rank them, I do not originate them.)

1. **The branch question (F2).** Determine from 327's (H1)-(H3) and 328's record which density object the
   sub-lemma's `W` actually is. *Most promising first step* and the cheapest: it is a documentation/consistency
   resolution that decides whether the symmetry clause is vacuous or not, and it gates the value of everything
   below. Without it the vacuity result cannot be recorded.
2. **The reading question (proposal item 1).** Replace reading (S) with a derivation from the matrix theory of
   which ambient density the graph-restriction pairing consumes, or show the clause is density-free. This is
   the direct route from `conditional` to `derived` for rows 7-8 and would discharge (L-1). Under the
   derivation-first directive this outranks everything except item 1, because it converts an input into data.
3. **The named missing step `dC^prep/deps|_0` (proposal item 4; 327 row 17).** The proposal itself observes
   that "the non-trivial first-order structure sits in the state-side change". This is the actual missing step
   of route-(b) sub-problem 2 and is where derivation-grade data would land.
4. **(L-2) a real graph basis / weaker real structure** (328 review-r3 avenue 3). Supplies (L-2) directly;
   328 ranks it positive-aimed and load-bearing given the F7 narrowing.
5. **The density factor from the covariance side** (328 review-r3 avenue 2), correctly gated on item 1 above
   as its own review records.
6. **Record the Darboux-class reality conventions** (328 review-r3 avenue 4) — documentation step, lowest
   impact, cheapest.

Items 1-2 are upstream of 3-6 on the proposal's own dependency account and on appH L10040-10042 (Problem A
gates `ass:Sent-density`, hence G-derived). Per the derivation-first dispatch priority, an attack on item 1
or 2 outranks further sharpening of the statistic in items 4-6.

---

## Recommended disposition

**Revise, then accept; do not integrate this round.**

The proposal's own default — **no manuscript payload** — is correct and I endorse it. The headline result is
conditional on an interpretive reading that is not a corpus sentence, and the route-(b)/Missing-step
neighbourhood (appH L3557-3732) is scope-sensitive. Apply F1-F5 (F1 and F2 are required; F3-F5 required),
then the package can be recorded. On recording: consistent with 327/328/329, a **by-slug ledger record
consuming no ordinal** is the natural disposition, which keeps the protocol-3(a) full-scan debt at its
pinned ordinal 234.

The optional DRAFT should **not** be integrated on the strength of this review: it embeds the (S)-conditional
formula under a heading that asserts distinctness as fact (F1), and it does not carry the branch caveat
(F2). If a payload is ever pursued it must be re-drafted after F1/F2 are applied.

---

## Corrected snippet

No new physics or assumptions are needed for F1, F3, F4 or F5. F2 requires recording two source positions,
which is documentation rather than new mathematics; the wording below adds no assumption beyond those already
in the proposal and 327.

**F1 — claim table row 11, split (replace the single row):**

```
| 11a | The two records are the induced densities of the preimage and image faces of one flow `T_eps` | **established** (flow identity S1; corpus readings L3593-3597, L3653-3659) |
| 11b | The slice-face density is `1 + (eps^2/2)|grad(theta_0 b)_2|^2 + O(eps^3)` | **conditional** (claim 8; on reading (S)) |
```

**F3 — Result B, first sentence (replace):**

```
- **Result B (established up to the sign convention the corpus records).**
  `det(DT_eps) = 1 + eps*(1/2)*theta_0*F + O(eps^2)` for the forward map; the pullback
  `det(DT_eps)^{-1}`, which is the convention the corpus's own transport realises
  (appH L3582-3586, `R_eps = T_eps^{-1}(R)`), gives `-eps*(1/2)*theta_0*F`. The
  magnitude and the curvature-determination are convention-independent.
```

**F4 — reading (S) support list (replace the sentence beginning "No curved or weighted ambient density is recorded"):**

```
The flat label-space measure is what the corpus records: the trace pairing integrates
against `int fg` on `R^4` (appH L126-133) and the integration by parts is against "the
flat density" (appH L3671). The positive-definite form `h` of appH L2243 and the
`w = delta` of appH L2576 are the selection form on the matrix index set, not the
label-space density, and `delta_{mu nu}` there is one recorded example rather than a
fixed convention. No curved or weighted ambient density is recorded.
```

**F2 — Consequence, closing clause (add before "Scope limit"):**

```
**Branch caveat.** 327's hypothesis (H3) (`proposal-r4.md` L551-552) names "the same
relabelling Jacobian density", i.e. the (D-2) object, while 328's accepted record
(`proposal-r3.md` L693-699) concludes that the sub-lemma's `W` *is* (D-2). On that
branch `W = (1/4)*theta_0*F != 0` and the symmetry clause is **not** vacuous. The
manuscript corpus does not record which object the sub-lemma consumes; 327's own
text uses both wordings, which is the conflation resolved above. The vacuity statement
is therefore branch-conditional in both directions and is recorded as such.
```

**F5 — Verification-scripts section (add):**

```
Blocks C1-C4 and D5 restate the contrast as fixed numeric constants and are **expository,
not verifying**; none of the five self-test perturbations probes them. Claims 9 and 10
rest instead on the independent re-derivations J1/J3/J5 and on the hand computation
`sum(theta_0 F) = 0.88`, half `0.44`.
```

---

## Researcher decision (RESEARCHER-DECISION)

**Question.** Which branch should the ledger record for this package foreground: the (S)/(D-1) branch, under
which the 327 symmetry clause is vacuous at first order, or 327's own (H3)/(D-2) branch, under which it is
not?

**Options.**

- **(a) Foreground the (S)/(D-1) branch** (the proposal's current framing), with the (D-2) branch recorded
  beside it as the one 327's (H3) and 328's record name. Favours the infrared derivation by recording a
  conditional vacuity result and a concrete conditional formula for (D-1); risks the ledger implying the
  vacuity question is settled when the cited sources point the other way.
- **(b) Foreground the branch question itself** (F2 item 1 in the ranked relaxations): record the package as
  having localised the conflation and identified *which* object the sub-lemma consumes as the next
  derivation-grade target, with both branches and their consequences recorded symmetrically. This is the more
  honest record and it mints the cheapest next target, but it claims less.
- **(c) Record both symmetrically with no foregrounding.** Least risky, weakest signal to the planner.

I favour **(b)**: it is what the evidence supports, and it converts this package's main output into a named,
dispatchable next step rather than a conditional result on the branch the sources disfavor. This does not
change any status, priority or completion label, and it is a wording/scope-of-record choice, so it returns to
the researcher rather than the author.

---

## Scan debt

**Deferred this round; the debt stands.** Protocol 3 requires a literal full scan of every current
`chapters/**/*.tex` file when (a) every 5th integrated item, (b) a milestone verdict, (c) the proposal changes
a definition, assumption, scope statement or status passage, or (d) the digest is stale or `dirty-chapters: yes`.

None fires here: the digest is `DIGEST CURRENT` with `dirty-chapters: no` and a matching tree-hash; I claim no
milestone; the proposal alters no definition, assumption, scope statement or status passage (verified against
a clean `chapters/` and `bib/` at `2de51a3`); and **no payload is integrated this round**, so no integrated
item is added. The carried debt is pinned at ordinal **234** (frontier L170 and L190; ledger L10152-10153
"Next free ledger ordinal 234").

**Condition on deferral:** if this package is instead integrated and consumes ordinal 234, the literal full
scan becomes due at that integration and must be discharged before or at it. A by-slug record consuming no
ordinal — the disposition I recommend — leaves the debt exactly where it is, at 234, to be discharged at the
next ordinal-consuming integration. The chunked-scan-agent question remains an open author decision and is
not resolved by this review.

---

*Review performed read-only. No file outside this review was created, modified, staged or committed.*
