# Proposal 327-a-lifted-versus-prepared-state-identification, round 1

## Result

The full identification of the lifted quasi-free state of the package-325
construction with the state prepared by the background dynamics on a
nonconstant background is **not established** in this round: the corpus does
not construct that prepared state on nonconstant backgrounds (a corpus
absence the integrated text itself records), so the two-point function that
would have to be matched is not available anywhere in the repository.

What **is** established is the strongest precise sub-lemma the available
machinery supports, and it is exactly the "precise sub-lemma" branch of the
dispatched success criterion:

> **First-order state-identification reduction (conditional sub-lemma).**
> Let `omega_lift` be the lifted quasi-free state (the restriction of the
> Gaussian kernel about `X` to the lifted algebra) and `omega_prep` the state
> prepared by the background dynamics. Assume (H1) `omega_prep` is quasi-free
> on the lifted cut algebra with covariances `C^prep_epsilon` differentiable
> in `epsilon`; (H2) at `epsilon=0` both states reduce to the same
> constant-block prepared state, of covariance `C_0` (the constant-block
> Gaussian kernel / vacuum); (H3) both carry the same cut dressing, with
> generator `Xi`. Then, by the state/cut split, the first-order change of each
> restricted covariance is `dC/d epsilon|_0 + [C_0, Xi]`. The cut-change
> factors `[C_0, Xi]` are **identical** for the two states, so they cancel and
> the first-order identification `omega_lift = omega_prep` is *equivalent* to
> matching the state-change factors,
> `dC^lift/d epsilon|_0 = dC^prep/d epsilon|_0`.
> The left-hand side is computable and equals `-Q_0 (delta D_X) Q_0`
> (resolvent expansion of the Gaussian kernel), restricted to the lifted
> algebra; the right-hand side is the prepared state's covariance change and
> is the named missing step.

This converts "identify two states" into "compute one covariance change," and
it localises the entire remaining gap to a single object: the prepared state's
first-order covariance response. It does **not** construct that object, does
not identify the two states, and closes nothing in Problem A. The sub-lemma is
conditional on (H1)-(H3), and (H1) in particular is unproved because the
prepared state is not constructed on nonconstant backgrounds.

No manuscript payload is produced in this round (see "Proposed changes").

## Target and status

- **Problem:** Problem A, infrared dictionary (`sec:status-A`; the assumption
  is `ass:dictionary`). Route (b) Missing-step **sub-problem 1, STATE
  clause**: the Missing step at `appH` L3702 requires, for route (b),
  "constructing that algebra on nonconstant backgrounds, with its slice,
  canonical momenta, **state** and centre" (L3711-3714). The 325 payload
  constructed the algebra to first order in the Darboux class but records the
  state identification as not constructed at L3602-3604: "The identification
  of this state with the state prepared by the background dynamics is not
  constructed here."
- **Exact current status / priority / completion** (problem-ledger appendix,
  `appH` L15-24, read live): "Status: OPEN. Priority: CRITICAL PATH for the
  matrix-derived label. Completion: PROGRAMME CONDITIONAL." No label is
  changed by this proposal.
- **Original target** (the Problem A item of `sec:ch17-done`): Assumption
  `ass:dictionary` derived from the matrix model, or the chains of the other
  critical-path problems re-derived without it. The state identification is a
  sub-component of the route-(b) branch, not the whole of Problem A.
- **Dependencies:** the 325 payload (lifted algebra, slice, momenta, Gaussian
  kernel, one-particle graph restriction, `appH` L3557-3635) and the 326
  payload (orbit covariance, canonical density, `appH` L3636-3701). The
  state/cut split identity used here is already integrated at `appH`
  L2909-2914.
- **Frontier:** edge `A.route-b.lifted-versus-prepared-state-identification`
  (`reports/graph/frontier.yaml` L5924-5939), `rank_post336: 2`,
  `state: untried`, `closure_relevance: gate`, minted POST-336 from review-r2
  (326) avenue 3. Its `missing_inputs` record: "NO SOURCE IN THE CORPUS
  CONSTRUCTS THE STATE PREPARED BY THE BACKGROUND DYNAMICS... It is NOT an
  accepted bounded no-go and no class bounds it." Success criterion: "a
  derivation-grade identification or a precise sub-lemma."
- **Classification of this round's output:** PROGRAMME-CONDITIONAL (a
  conditional sub-lemma), **not** DERIVED. Sub-problem 1's STATE clause
  remains OPEN.

## Source reading

**digest + targeted reads.** The tree reports `dirty-chapters: yes` (expected,
accepted integrations awaiting the author's commit); this is not itself a scan
trigger. The protocol-3(a) literal full scan is **UNDISCHARGED** (scan-due
ordinal 234; last literal scan ordinal 222), and **no literal full scan was
performed** for this proposal. The author-directed substitute was used:
targeted full reads of every relied-upon passage plus tree-wide
contradiction greps.

Files read in full or at the relied-upon ranges:

- `chapters/appH-microscopic-proofs.tex` (pin sha256 `360180a3619eddab...`,
  CRLF, post-326): Problem A ledger label L12-24; state/cut split identity
  L2909-2914; 325 payload state clause L3598-3604 and scope closer
  L3627-3634; 326 payload opener L3636-3639; Missing step L3702-3732.
- `reports/graph/frontier.yaml` L5923-5939 (the edge, its `requires_symbols`,
  `missing_inputs`, `rank_reason`, `conflates_with`).
- `reports/ledger.md` blocks for packages 325 and 326 (both integrated with
  ACCEPT), read earlier in the chain.
- `proposals/325-a-nonconstant-background-algebra-lift/proposal-r2.md` and
  `proposals/326-a-darboux-lift-relaxation/proposal-r2.md` + reviews, read in
  full for the construction machinery and the ranked open avenues (326
  review-r2 avenue 3 is the source of this edge).
- `scratch/digest.md` for navigation.

No file outside the proposal folder was read for modification; no manuscript
file was edited.

## Research and reasoning

### The state/cut split (established, integrated)

`appH` L2909-2914 records: for every quasi-free state `omega_epsilon` on the
slice `Pi` whose covariances `C_epsilon` are differentiable in `epsilon`, the
composed state `omega_epsilon o alpha_epsilon` on the cut algebra has
covariances `O_epsilon^T C_epsilon O_epsilon` restricted to `R`, whose
first-order change is the restriction of

```
  dC_epsilon/d epsilon |_{epsilon=0}  +  [C_0, Xi].        (appH L2911)
```

This is the sum of "the change of the state with the cut held fixed" and "the
change of the cut with the state held fixed" (L2913). The 325 payload already
invokes this split for the lifted state (L3600-3602).

### The reduction (the sub-lemma)

Both candidate states are quasi-free on the **same** lifted cut algebra and
reduce at `epsilon=0` to the same constant-block prepared state:

- `omega_lift` at `epsilon=0` is the constant-block Gaussian kernel `Q_0`
  (the 325 construction reduces to the constant block, where the Gaussian
  kernel is the free-field vacuum covariance).
- `omega_prep` at the constant block is the half-space-prepared state, which
  at the constant block is the vacuum of the free fields on `Pi`; its
  covariance is the same `C_0 = Q_0`.

Under (H1)-(H3), the first-order change of each restricted covariance is
`dC/d epsilon|_0 + [C_0, Xi]`. Because both states share `C_0` and `Xi`, the
cut-change terms `[C_0, Xi]` are the **same matrix** for both and cancel in
the difference. Hence

```
  omega_lift = omega_prep  at first order
  <=>  dC^lift/d epsilon|_0  =  dC^prep/d epsilon|_0.
```

This is the two-state reduction verified as checks C4/C4b: the cut factor is
identical, so the difference of the two first-order covariances is exactly the
difference of the two state-change factors.

### The lifted state-change factor (established)

The lifted state is the restriction of the Gaussian kernel `Q_X =
(D_X + g)^{-1}` about `X`. A first-order change of the background changes
`D_X` by `delta D_X`, and the resolvent (Neumann) expansion for
non-commuting operators gives

```
  dQ_X/d epsilon|_0  =  -Q_0 (delta D_X) Q_0,
```

so `dC^lift/d epsilon|_0 = -Q_0 (delta D_X) Q_0` restricted to the lifted
algebra. This is checks B0-B2 and E1-E2 (non-commuting `A, B`; the
first-order residual vanishes and the `O(epsilon^2)` residual is nonzero;
`epsilon=0` consistency; the derivative equals `-Q_0 B Q_0`).

### The prepared state-change factor (unresolved; the named missing step)

`dC^prep/d epsilon|_0` is the prepared state's first-order covariance response
on the nonconstant background. No source in the corpus constructs
`omega_prep` there (`appH` L3602-3604 and L3694-3696; frontier `missing_inputs`),
so this object is unavailable. This is the **entire** remaining content of the
first-order identification after the reduction.

### Comparison with the original target

The original target (Problem A) is the derivation of `ass:dictionary` or the
re-derivation of the other chains without it. The state identification is a
sub-component of route-(b) sub-problem 1. This round does not advance the
derivation of `ass:dictionary`; it precisely localises the STATE clause of
sub-problem 1. It is a positive-aimed attack on a named sub-component (the
frontier's own `rank_reason` RULE 1 classifies it as such), but the result is
a conditional reduction, not a construction.

### Fork analysis (bounded result: hypotheses and open avenues)

Per the author directive (2026-11-20), the bounded result is recorded with the
hypotheses it depends on and the relaxations that could remove each:

- **Hypothesis (H1): `omega_prep` quasi-free with `epsilon`-differentiable
  covariances.** Unproved; it is the corpus absence. Relaxations: (i)
  construct `omega_prep` via the half-space Green's function on the
  nonconstant background (the direct, upstream-gating route); (ii) compute
  `dC^prep/d epsilon|_0` perturbatively, without the full `omega_prep`;
  (iii) obtain `dC^prep/d epsilon|_0` from a symmetry or Ward identity;
  (iv) work in a sector or truncation where `omega_prep` is computable.
- **Hypothesis (H2): both states reduce to the same `C_0` at `epsilon=0`.**
  Supported at the constant block (the 325 lift reduces to the constant block;
  the constant-block prepared state is the vacuum), but the equality of the
  two constant-block covariances is an assumption of the reduction and should
  be restated as a hypothesis rather than silently used.
- **Hypothesis (H3): the same cut dressing `Xi` for both states.** Natural if
  both are states on the same lifted cut algebra; unproved as a theorem.
- **First-order truncation.** The reduction is first order; the Moyal remainder
  and higher orders are dropped (the 326 package's own scope clause). Extending
  beyond first order is a separate edge (`A.beyond-first-order-algebra-all-orders`).

None of these relaxations was pursued to a derivation in this round; they are
the upstream-gating problem and are ranked in "Remaining open step."

## Claim classification

| Claim | Classification |
|---|---|
| State/cut split identity `dC/d epsilon|_0 + [C_0, Xi]` (`appH` L2911) | established (integrated) |
| Cut-change factor `[C_0, Xi]` identical for both states, hence cancels | established **conditional on (H2),(H3)** |
| First-order identification equivalent to `dC^lift = dC^prep` | established **conditional on (H1)-(H3)** |
| Lifted state-change factor `-Q_0 (delta D_X) Q_0` | established (resolvent expansion; verified B0-B2, E1-E2) |
| `omega_prep` quasi-free on the lifted cut algebra with differentiable covariances | **unresolved** (hypothesis (H1); corpus absence) |
| `dC^prep/d epsilon|_0` (prepared state's covariance change) | **unresolved** (the named missing step) |
| The full identification `omega_lift = omega_prep` | **not established** (out of reach this round) |
| The sub-lemma closes sub-problem 1's STATE clause | **not claimed** (false; it only localises the gap) |

## Proposed changes

**No manuscript payload is produced in this round.** This is explicitly a pure
sub-lemma / bounded-result proposal. Reasons: (i) the sub-lemma is conditional
on the unproved hypothesis (H1) and its headline is a localisation of the
missing step rather than a construction of the prepared state; (ii) under the
2026-11-20 derivation-first directive the upstream-gating problem (constructing
`omega_prep`) outranks further edges on this dependent object, so the payload
text should be settled after the gatekeeper confirms the reduction is worth
integrating; (iii) a payload, if produced, must ship the full out-of-repo
compile certificate, which is deferred to the revision round. The task permits
"a pure proposal, sub-lemma, or bounded-negative result" with the no-payload
choice stated explicitly; that is what is done here.

For the gatekeeper's reference only, the paragraph that **would** be proposed
in a later round is drafted below. It is DRAFT, not anchored for integration,
not spliced, and carries no compile certificate. Its natural anchor would be
the 325 payload state clause (`appH` L3598-3604), immediately after the
sentence "The identification of this state with the state prepared by the
background dynamics is not constructed here." Symbols would be reconciled to
the manuscript's (`C_0`, `Xi`, the Gaussian kernel) at integration time.

```latex
DRAFT - not for integration in round 1; no compile certificate shipped.
\paragraph{State identification: a first-order reduction to covariance
matching (conditional; not closure).}
Within the Darboux class, the first-order identification of the lifted
quasi-free state with the state prepared by the background dynamics reduces
to a single covariance-matching condition. Both states are assumed quasi-free
on the lifted cut algebra with covariances differentiable in
\(\epsilon\), reducing at \(\epsilon=0\) to the constant-block prepared state
of covariance \(C_0\), and carrying the same cut dressing with generator
\(\Xi\); their first-order changes then share the cut-change factor
\([C_0,\Xi]\), which cancels, so the identification at first order is
equivalent to matching the state-change factors,
\[
  \frac{\mathrm dC_{\mathrm{lift}}}{\mathrm d\epsilon}\bigg|_{\epsilon=0}
  \;=\;
  \frac{\mathrm dC_{\mathrm{prep}}}{\mathrm d\epsilon}\bigg|_{\epsilon=0}.
\]
The left-hand side is the resolvent change of the Gaussian kernel,
\(-Q_0\,(\delta\mathsf D_X)\,Q_0\) restricted to the lifted algebra; the
right-hand side is the prepared state's covariance change, which is not
constructed on nonconstant backgrounds. The reduction is conditional on the
quasi-free differentiability of the prepared state, does not construct that
state, does not identify the two states, and closes nothing in
Problem~A.
```

No other file is touched. No stale passage elsewhere is identified for
replacement: the reduction does not contradict any integrated statement; it
refines the scope clause at `appH` L3600-3604 and L3627-3634 without altering
them.

## Verification scripts

- `proposals/327-a-lifted-versus-prepared-state-identification/verify_327_r1.py`
  — 20 checks, deterministic, no RNG, exits nonzero on any failure. It checks
  the four algebraic facts the sub-lemma rests on:
  - **Part A (6):** pin/anchor hygiene — appH sha256 begins `360180a3`
    (post-326 pin); the `\paragraph{Missing step.}` stem occurs 9 times; the
    two-line Missing-step anchor occurs exactly once (read with `newline=""`
    so the CRLF anchor is preserved); the 325/326 payload probes and the
    "identification not constructed" record each occur once.
  - **Part B (3):** resolvent/Neumann expansion for **non-commuting** `A, B`
    — `B0` teeth `[A,B] != 0`; `B1` the `O(1)` and `O(eps)` residual of
    `(A+eps B)(Q_0 - eps Q_0 B Q_0) - I` vanish; `B2` the `O(eps^2)` residual
    is nonzero (truncation not exact).
  - **Part C (5):** state/cut split — `C1` symbolic `d/dt|_0 = C_p + [C_0,Xi]`
    (entry-wise matrix derivative); `C2` teeth `[C_0,Xi] != 0`; `C3`
    finite-difference against the true matrix exponential (central difference,
    step `1/20000`, residual `1.3e-8`); `C4`/`C4b` the two-state reduction
    (cut factor cancels; the two state-change factors differ).
  - **Part D (4):** canonical density `div(theta_0 b) = (1/2) theta_0 F` for
    `b = A - dG` — `D1` the identity; `D1a` the Hessian cancellation
    `theta_0^{mu nu} d_mu d_nu G = 0`; `D1b` teeth (a symmetric contraction
    does **not** vanish, so `D1` is not vacuous); `D2` orbit-invariance
    `div(theta_0 dlambda) = 0`.
  - **Part E (2):** `epsilon=0` consistency `Q_X|_0 = Q_0` (`E1`); the lifted
    state-change factor `dQ_X/d epsilon|_0 = -Q_0 B Q_0` (`E2`).
- `proposals/327-a-lifted-versus-prepared-state-identification/output_verify_327_r1.txt`
  — the captured run: `--- summary: 20 checks, 0 failures ---`.

**Reproduction pack.** From the repository root:

```
python -I -B proposals/327-a-lifted-versus-prepared-state-identification/verify_327_r1.py
```

Expected invariant output: 20 `PASS` lines and the final line
`--- summary: 20 checks, 0 failures ---`; exit code 0. Key invariants the
gatekeeper can re-check by hand: `B1` residual `[[-eps**2/2, 0], [0, -eps**2/2]]`
(so the `O(1)` and `O(eps)` coefficients vanish and the `O(eps^2)` coefficient
is `-B Q_0 B Q_0`); `C1` derivative `[[-2 c12 x + p11, c11 x - c22 x + p12],
[c11 x - c22 x + p12, 2 c12 x + p22]]` equal to `C_p + [C_0, Xi]`; `C3`
residual `1.27e-08`; `E2` `dQ = [[0,-1/2],[-1/2,0]] = -Q_0 B Q_0`.

Two implementation notes for the gatekeeper (not mathematical changes): the
file read in Part A uses `newline=""` so the CRLF two-line anchor matches
(universal-newline translation would otherwise report count 0); and the matrix
series calls were replaced by entry-wise derivatives / residual checks because
this sympy build (1.14.0) does not implement `_eval_nseries` for immutable
matrices. Each teeth control was verified to fire (a wrong formula yields an
`O(1)` residual, not the small value reported).

## Decisions Taken

1. **No certified manuscript payload in round 1.** Chosen path: deliver the
   conditional sub-lemma, the verification pack and a precise localisation of
   the missing step, with a DRAFT paragraph for reference only. Rejected
   alternative: splicing a payload now with the full out-of-repo compile
   certificate. Reason: the sub-lemma is conditional on the unproved
   hypothesis (H1) and is a localisation rather than a construction; under the
   2026-11-20 derivation-first directive the upstream-gating problem (constructing
   `omega_prep`) outranks further edges on this dependent object, so the payload
   text should be settled after the gatekeeper confirms the reduction is worth
   integrating, and the certificate produced then. This is a "how to record"
   choice within my remit; it changes no label, scope or core assumption.
2. **Verification-script implementation fixes** (recorded for auditability):
   Part A reads appH with `newline=""` to preserve the CRLF anchor; Parts B/C
   avoid `sp.series` on immutable matrices in favour of residual/entry-wise
   derivative checks; Part C3 uses step `1/20000` so the central-difference
   truncation (`O(hs^2)`) sits ~100x below the `1e-6` tolerance. None of these
   alters a mathematical claim.

## Milestone assessment

**Routine.** No MILESTONE.md trigger fires. The sub-problem 1 STATE clause
remains OPEN; the sub-lemma is a conditional localisation, not a derivation of
a critical-path step, and does not trigger a milestone or a milestone digest.
Problem A remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Status-label recommendation

**None.** Derived from the current agenda and ledger: Problem A is OPEN,
CRITICAL PATH for the matrix-derived label, PROGRAMME CONDITIONAL (`appH`
L15-24). This round changes no status, priority or completion classification.
No label edit is made or recommended.

## Author decision needed

**None.** The payload/no-payload choice and the verification-script fixes are
routine "how to record" decisions made in "Decisions Taken." No label, scope,
core-assumption or emergence-preserving change is at stake. (Spacetime and the
metric remain emergent throughout; no route proposes a fundamental
non-emergent spacetime.)

## Remaining open step

To close sub-problem 1's STATE clause (and hence advance the original target)
the following is still required, in the ranked order suggested by the
derivation-first directive (positive-aimed, upstream-gating first):

1. **Construct the prepared state `omega_prep` on the nonconstant background,
   or compute its first-order covariance change `dC^prep/d epsilon|_0`** — the
   upstream-gating missing step. This is the single object the reduction
   localises the whole gap to. Positive-aimed routes: the half-space Green's
   function on the nonconstant background; a perturbative computation of
   `dC^prep/d epsilon|_0` without the full state; a symmetry/Ward identity for
   the response. **This finding transfers here:** the reduction shows that
   once `dC^prep/d epsilon|_0` is in hand, the first-order identification is
   the single matching condition `dC^lift = dC^prep` with `dC^lift =
   -Q_0 (delta D_X) Q_0` already derived.
2. **Establish hypothesis (H1)** (and restate (H2),(H3) as explicit
   hypotheses): that `omega_prep` is quasi-free on the lifted cut algebra with
   `epsilon`-differentiable covariances, reducing to the same `C_0` and
   carrying the same dressing `Xi`.
3. **Beyond first order** (separate edge
   `A.beyond-first-order-algebra-all-orders`): extend the reduction past the
   first-order truncation and the dropped Moyal remainder.

Per the derivation-first directive, avenue 1 is the upstream-gating problem and
outranks avenues 2-3; further edges on this dependent object should not be run
before it. The reduction is recorded so that any future construction of
`omega_prep` can be checked against the single matching condition above.

## Special instructions for the gatekeeper

- **Do not assert the identification.** The result is a conditional
  reduction; `omega_lift = omega_prep` is NOT established. The sub-lemma must
  not be presented as closing sub-problem 1 or Problem A.
- **Re-check the cut-change cancellation.** It relies on both states sharing
  `C_0` and `Xi` (hypotheses (H2),(H3)). Verify that the 325 lifted state and
  the (unconstructed) prepared state are indeed being compared on the same
  lifted cut algebra with the same dressing; if the prepared state could live
  on a different cut, the cancellation fails and the reduction must be narrowed.
- **Re-check the teeth controls.** `B0`, `B2`, `C2`, `C4b`, `D1b` are the
  non-vacuity controls; confirm each fires (a wrong formula gives an `O(1)`
  residual). `D1b` in particular shows a symmetric contraction does not
  vanish, so the canonical-density identity `D1` is not vacuous.
- **No payload is shipped.** The DRAFT paragraph is for review only; it is
  not anchored, spliced, or certified. If the gatekeeper wants it integrated,
  the revision round must produce the full out-of-repo compile certificate
  (CRLF, no Overfull hbox above 2pt) before any ACCEPT.
- **Scope limits.** The reduction is first order in the Darboux /
  Hilbert-Schmidt class with `b` smooth and a Euclidean section; it says
  nothing about the Lorentzian form, general non-Darboux backgrounds, orders
  beyond the first, or the electric centre / gauge-invariant subalgebra.
- **No label change** is made or requested; Problem A stays OPEN / CRITICAL
  PATH / PROGRAMME CONDITIONAL.