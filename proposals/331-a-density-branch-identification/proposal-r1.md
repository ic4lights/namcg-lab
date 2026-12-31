# Proposal 331-a-density-branch-identification, round 1

## Result

The branch question — which density object the 327 sub-lemma's density factor `W` is — is
resolved in favour of the **graph-restriction density (D-1)**, on the strength of the corpus's
own structural attachment of its two first-order density records, together with reading (S).

The corpus records two distinct first-order density objects:

- **(D-1) graph-restriction density** `w = sqrt(1 + |grad eta|^2)`, with
  `eta = -eps (theta_0 b)_2` the dressed-slice graph height over `Pi = {y_2 = 0}`. Its
  first-order `eps`-coefficient is exactly `0`; its second-order coefficient is
  `½|grad (theta_0 b)_2|^2`; it is orbit-dependent.
- **(D-2) relabelling-Jacobian density** `det(DT_eps)`, with the relabelling flow
  `T_eps(y) = y + eps theta_0 b(y)`. Its first-order `eps`-coefficient is `½ theta_0 F`
  (`F = dA`); it is orbit-invariant.

The corpus attaches **(D-1)** to the one-particle-space record (appH L3596-3597: "the
one-particle space of the lifted algebra is the graph restriction of the constant-block
one-particle space with the induced density"; repeated in the centre hypotheses, appH
L3663-3664) and **(D-2)** to the orbit-covariance / cut-transport record (appH L3653-3658:
"the Jacobian density of the relabelling at first order is orbit-invariant ...
`div(theta_0 b) = ½ theta_0 F`"; cut transport appH L3586: `R_eps = {y : y + eps theta_0 b(y)
in R}`). These are two records attached to two different objects.

The 327 sub-lemma's `W` is the density factor `M_e` of the lifted restriction map, under the
square-root pairing convention `M_e = sqrt(density)` (330 proposal-r3 L431). The lifted
restriction map is the graph restriction, so its density factor is the graph-restriction
density (D-1), and `W = d/deps|_0 sqrt(w) = 0`. The 327 sub-lemma's symmetry clause about
`W` is therefore **vacuous at first order**.

The 327 row-10 conflation — "`W` is one-particle-space data of the lifted algebra, determined
by the background curvature alone," citing appH L3596-3597 **and** L3657-3659 as joint support
(327 proposal-r4 L378) — mixes (D-1)'s attachment ("one-particle-space data", "graph
restriction") with (D-2)'s property ("determined by the background curvature alone",
orbit-invariance). The 327 (H3) identification of `W` with the relabelling-Jacobian density is
a modelling choice (327 row 15, marked **input**), not derived from the corpus; the (D-2)
branch it would activate additionally requires the basis/multiplication link the corpus does
not supply (328's "(L-1)", carried as caveat N3).

**Evidence class.** The symbolic identities for both densities and the square-root convention
are **established** (verify_331_r1.py, checks C1-C7, all run). The branch assignment (D-1) is
a **conditional result**, resting on the corpus's structural attachment of the two density
records and on reading (S). The named missing step `dC^prep/deps|_0` (327 row 17) is untouched.

## Target and status

Problem A (`ass:dictionary`), the matrix-to-modular infrared dictionary. Current status from
the problem-ledger appendix (appH L15-24): **Status OPEN; Priority CRITICAL PATH for the
matrix-derived label; Completion PROGRAMME CONDITIONAL.** Original target: Assumption
`ass:dictionary` derived, or the chains of the other critical-path problems re-derived without
invoking it. Neither is achieved.

The branch question is a chain-4 edge upstream of the named missing step `dC^prep/deps|_0`
(327 row 17), which is itself upstream of the Problem A target. The 330 review ranked it the
most promising and cheapest first step (330 review-r3 L232-243: "Most promising first step and
the cheapest ... gates the value of everything below ... Carry the N3 caveat with it").

**Classification: PROGRAMME-CONDITIONAL.** The branch assignment derives no new critical-path
step and closes no named missing step. It is a clarification of the 327 sub-lemma's
interpretation: it removes a conflation, assigns the density factor to (D-1) (making the
symmetry clause vacuous at first order), and localises the (D-2) branch's obstruction (N3).

**Dependencies.** The branch assignment feeds the 327 sub-lemma's first-order identification
(327 rows 15-16), which is conditional on (H1)-(H3). (H1) (`omega_prep` quasi-free with
`eps`-differentiable covariances) remains unresolved and gating (327 row 13).

## Source reading

**digest + targeted reads.** The digest was CURRENT at task start. Read in full:

- appH L3560-3629 (Presentation-A construction on nonconstant backgrounds: slice, cut,
  momenta, state, centre).
- appH L3636-3695 (orbit covariance and the dressed centre in the Darboux class).
- appH L15-24 (Problem A ledger label).
- 330 proposal-r3.md L424-468 (Part 5, branch-conditional consequence; the `M_e = sqrt(w)`
  convention at L431).
- 330 review-r3.md L225-243 (VERDICT ACCEPT, by-slug disposition; ranked relaxations).
- 327 proposal-r4.md L378-384, L466-469, L552-553 (claim-table rows 10, 15, 16; (H3) wording).

The constant-block covariance identity at appH L2898-2917 was read in a prior session and is
relied on only for the F8 caveat (the (D-2) branch's tension with sigma-preservation); it is
not load-bearing for the branch assignment. No full scan of every `chapters/` file was
performed; the branch question is localised to the Presentation-A / orbit-covariance passages
and the 327/330 proposals.

## Research and reasoning

### 1. The two density objects

The dressed slice is the zero set of `J'_2 = sigma^2(J^Y)`, a graph over `Pi = {y_2 = 0}` of
first-order height `eta = -eps (theta_0 b)_2` (appH L3568-3571), where `b = A - dG` is the
first-order background profile and `theta_0` is the constant Darboux bivector.

**(D-1) Graph-restriction density.** Restricting to the graph
`Pi_eps = {(y', eta(y')) : y' in Pi}`, the density induced on the graph by the ambient flat
measure is the metric density

```
w = sqrt(1 + |grad eta|^2).
```

Since `eta` is exactly linear in `eps`, `|grad eta|^2 = eps^2 |grad (theta_0 b)_2|^2` is even
in `eps`, so `w = sqrt(1 + eps^2 |grad (theta_0 b)_2|^2)` is even in `eps` and every odd-order
coefficient vanishes:

```
w = 1 + ½ |grad (theta_0 b)_2|^2 eps^2 + O(eps^4).
```

First-order coefficient of `w`: exactly `0` (verify C3, C4a). Second-order coefficient:
`½|grad (theta_0 b)_2|^2` (verify C4b). Orbit-dependence: under the gauge orbit shift
`G -> G + lambda`, `eta -> eta + eps (theta_0 d lambda)_2`, so `w` changes (verify C6b).

**(D-2) Relabelling-Jacobian density.** The relabelling flow is `T_eps(y) = y + eps theta_0
b(y)`, with Jacobian density `det(DT_eps)`, `DT_eps = I + eps D(theta_0 b)`. Expanding,

```
det(DT_eps) = 1 + eps div(theta_0 b) + O(eps^2).
```

The identity `div(theta_0 b) = ½ theta_0 F` (`F = dA`) holds exactly (verify C1; corpus appH
L3657), so `det(DT_eps) = 1 + ½ theta_0 F eps + O(eps^2)`. First-order coefficient: `½ theta_0
F` (verify C2). Orbit-invariance: `div(theta_0 d lambda) = 0` by antisymmetry of `theta_0`
against the Hessian of `lambda` (verify C6a; corpus appH L3653-3655), so the first-order
Jacobian is determined by the background curvature alone (appH L3657-3659).

### 2. The square-root pairing convention

The 327 model writes the lifted restriction map as `P_e = M_e O_e`, with `M_e = 1 + eps W` the
density factor and `O_e = e^{eps Xi}` the cut dressing (327 row 6). The density factor from the
pairing is `M_e = sqrt(density)` (330 proposal-r3 L431). Hence `W = d/deps|_0 M_e`.

- Under (D-1): `M_e = sqrt(w) = 1 + O(eps^2)`, so `W = 0`.
- Under (D-2): `M_e = sqrt(det DT_eps) = sqrt(1 + ½ theta_0 F eps) = 1 + ¼ theta_0 F eps +
  O(eps^2)`, so `W = ¼ theta_0 F` (verify C5).

The two branches carry different first-order cut-side factors (`0` vs `¼ theta_0 F` after the
square root; `0` vs `½ theta_0 F` before it), so they are distinguishable (verify C7). This is
the branch distinction recorded by 330 — a branch distinction, not a mistake on either side.

### 3. The branch assignment

The lifted restriction map is the **graph restriction**: the corpus states the one-particle
space of the lifted algebra is "the graph restriction of the constant-block one-particle space
with the induced density" (appH L3596-3597), and repeats this in the centre hypotheses
("graph restriction with the induced density", appH L3663-3664). The "induced density" here is
the density induced on the graph `Pi_eps`, i.e. **(D-1)**.

The relabelling-Jacobian density **(D-2)** is recorded separately and attached to a different
object: the **cut transport**. The cut is `R_eps = {y : y + eps theta_0 b(y) in R}` (appH
L3586), and the orbit-covariance paragraph records "the Jacobian density of the relabelling at
first order is orbit-invariant ... `div(theta_0 b) = ½ theta_0 F`" (appH L3653-3658). In the
327 model this relabelling content is carried by the cut dressing `O_e = e^{eps Xi}`, not by
the density factor `M_e`.

Therefore the lifted restriction map's density factor is the graph-restriction density (D-1),
and `W = d/deps|_0 sqrt(w) = 0`. The 327 sub-lemma's symmetry clause about `W` is vacuous at
first order.

The 327 row-10 statement (327 proposal-r4 L378) — "`W` is one-particle-space data of the
lifted algebra, determined by the background curvature alone," citing appH L3596-3597 and
L3657-3659 — conflates the two records: "one-particle-space data" and "graph restriction"
belong to (D-1)'s record (L3596-3597), while "determined by the background curvature alone"
and orbit-invariance belong to (D-2)'s record (L3657-3659). The 327 (H3) identification of `W`
with the relabelling-Jacobian density (327 row 15, marked **input**) is a modelling choice; the
(D-2) branch it would activate additionally requires the basis/multiplication link the corpus
does not supply (328's "(L-1)", N3).

### 4. Scope of the branch assignment

The assignment is **conditional on reading (S)**: the induced density on the graph is the
ambient flat-Lebesgue-induced density, i.e. the metric density `w`. The corpus gives no formula
for (D-1) (this package's (L-1) absence, distinct from 328's (L-1)); the assignment rests on
the structural attachment of the two records and the natural reading of "induced density."

The branch assignment **does not affect the headline cancellation** in the 327 sub-lemma: the
first-order matching condition `dC^state/deps|_0 = dC^prep/deps|_0` rests only on `W` being
shared between the two sides (327 rows 11-12, 23), and the cut-side density terms cancel
because `W` is shared. The branch question determines whether the symmetry clause about `W` is
vacuous (the interpretation and value of the sub-lemma), not whether the cancellation holds.

The branch assignment **does not touch** the state-side missing step (327 row 17:
`dC^prep/deps|_0` unresolved), the tilt of the momenta (which the 327 model does not separate),
or the (L-2) absence (real graph basis).

## Claim classification

| # | Claim | Class |
|---|-------|-------|
| 1 | (D-1) `w` has first-order `eps`-coefficient exactly 0; second-order `½\|grad (theta_0 b)_2\|^2` | **Established** (symbolic identity; verify C3, C4a, C4b) |
| 2 | (D-2) `det(DT_eps)` has first-order `eps`-coefficient `½ theta_0 F` | **Established** (verify C1, C2) |
| 3 | `div(theta_0 b) = ½ theta_0 F` exactly (`F = dA`) | **Established** (verify C1; corpus appH L3657) |
| 4 | Square-root convention: (D-1) gives `W = 0`; (D-2) gives `W = ¼ theta_0 F` | **Established** (verify C5; 330 proposal-r3 L431) |
| 5 | (D-2) orbit-invariant; (D-1) orbit-dependent | **Established** (verify C6a, C6b; corpus appH L3653-3655) |
| 6 | The two branches carry different first-order factors, hence are distinguishable | **Established** (verify C7) |
| 7 | The corpus attaches the induced density to the graph restriction (one-particle space) | **Established** (corpus reading; appH L3596-3597, L3663-3664) |
| 8 | The corpus attaches the relabelling-Jacobian density to the cut transport | **Established** (corpus reading; appH L3586, L3653-3658) |
| 9 | The lifted restriction map's density factor is the graph-restriction density (D-1) | **Conditional** (structural argument from 7, 8 + reading (S)) |
| 10 | The 327 sub-lemma's symmetry clause about `W` is vacuous at first order | **Conditional** (follows from 9; within 327's model) |
| 11 | The 327 (H3) identification of `W` with the relabelling-Jacobian density is a modelling choice | **Conditional** (interpretation of 327 row 15) |
| 12 | The 327 row 10 conflates the (D-1) and (D-2) records | **Established** (corpus reading; 327 row 10 cites both records) |
| 13 | The named missing step `dC^prep/deps\|_0` is unresolved | **Unresolved** (327 row 17; untouched by this package) |

## Proposed changes

**No manuscript changes are proposed.** The branch question concerns the 327 sub-lemma's
density factor `W`, a proposal-level object not integrated into the manuscript. The result is
recorded in this proposal.

**Stale passage (outside the manuscript).** 327 proposal-r4.md row 10 (L378) states "`W` is
one-particle-space data of the lifted algebra, determined by the background curvature alone,"
citing appH L3596-3597 and L3657-3659 as joint support. This conflates the (D-1)
one-particle-space record with the (D-2) curvature record. The correction, if the gatekeeper
accepts, is a clarification in the 327 record that row 10's two clauses belong to two distinct
density objects, and that the lifted restriction map's density factor is (D-1) (`W = 0`), with
the (D-2) identification a modelling choice conditional on N3. I do not edit the 327 proposal
(it is outside my assigned folder); the correction is recorded here for the integrator.

**No LaTeX payload is proposed**, because no manuscript passage changes. If the author later
wishes to record the branch assignment in the Problem A ledger, it would go through a normal
proposal round with a gatekeeper ACCEPT; no such text is proposed here, because the result is
conditional on reading (S) and closes no named missing step.

## Verification scripts

- `proposals/331-a-density-branch-identification/verify_331_r1.py` — 12 checks (C1-C7
  mathematical content; P1-P3 injected-error positive controls). Every check was run; output
  captured.
- `proposals/331-a-density-branch-identification/output_verify_331_r1.txt` — captured output
  (2158 bytes).
- `proposals/331-a-density-branch-identification/scratch_derive_331.py` — scratch derivation
  (superseded by verify_331_r1.py; retained for provenance).

**Reproduction pack.**

- Re-run command: `python verify_331_r1.py` (from the proposal folder; Python 3.11.9, sympy
  1.14.0).
- Expected invariant output: `TOTAL: 12 checks, 0 mismatches vs expected` and `VERDICT: ALL
  CHECKS MATCH EXPECTED`, exit code 0. The positive controls P1-P3 must each report
  `got=False expected=False` (they fire).
- Pins (sha256, first 16 hex chars): `verify_331_r1.py` = `5378c3b1ff1969da`;
  `output_verify_331_r1.txt` = `1ae1229d3748778f`.

**Key invariant outputs.**

- C1: `div(theta_0 b) - ½ theta_0 F = 0` (exact).
- C2: first-order coeff of `det(DT_eps)` = `½ theta_0 F` = `-d_2 A_0 + d_1 A_1 - d_4 A_2 + d_3
  A_3` (0-indexed `A_i`, coordinates `y_1..y_4`).
- C3: coefficient of `eps^1` in `w^2` = `0`.
- C5: `W` under (D-2) = `¼ theta_0 F`.
- C6a: `div(theta_0 d lambda) = 0`.

## Decisions Taken

1. **Chose the branch question** (330 review rank 1) over the reading question (rank 2) and the
   missing step (rank 3), per the derivation-first directive and the review's ranking. Reason:
   the branch question gates the interpretation of the 327 sub-lemma and is the cheapest first
   step; the reading question and missing step remain open and are recorded as such.
2. **Resolved the branch assignment in favour of (D-1)** by the corpus's structural attachment
   of the two density records, rather than declaring the question open. Reason: the corpus
   attaches the induced density to the graph restriction (L3596-3597) and the
   relabelling-Jacobian to the cut transport (L3586, L3653-3658); these are different objects,
   and the lifted restriction map is the graph restriction. Rejected alternative: declaring the
   branch question genuinely open because the corpus gives no formula for (D-1). The structural
   attachment is strong enough to assign the branch, with the residual ambiguity (reading (S))
   recorded as a condition.
3. **Carried the N3 caveat explicitly**: the (D-2) branch requires the absent
   basis/multiplication link. Rejected alternative: presenting the (D-2) branch as a live
   alternative without the N3 caveat.
4. **Kept the headline cancellation separate from the branch question**: the cancellation rests
   only on `W` being shared, not on `W`'s value. Reason: overclaiming the branch assignment as
   affecting the cancellation would be an invalid inference.

## Milestone assessment

**Routine.** No MILESTONE.md trigger applies. The branch assignment is a clarification of the
327 sub-lemma's interpretation; it derives no new critical-path step and closes no named
missing step. Problem A remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Status-label recommendation

**No label changes.** Problem A remains Status OPEN, Priority CRITICAL PATH for the
matrix-derived label, Completion PROGRAMME CONDITIONAL (appH L15-24). The critical-path set at
the full-GR / matrix-derived scope remains A, B, C, D1, E, F, G-derived, N (ch17); H, I, J
optional. The branch assignment does not alter any of these.

## Author decision needed

**None.** The branch assignment is resolved by the corpus's structural attachment and recorded
as a conditional result. The (D-2) branch's N3 caveat and the reading question are research
decisions for future packages, not author decisions.

## Remaining open step

The named missing step `dC^prep/deps|_0` (327 row 17) remains unresolved and is the upstream
gate for the 327 sub-lemma's first-order identification. The branch assignment does not close
it.

The reading question (330 review rank 2) is partially advanced: the branch assignment
identifies the induced density as the graph-restriction density under reading (S), but reading
(S) itself (that the induced density is the ambient flat-Lebesgue-induced density) is not
derived from the matrix theory. Deriving reading (S), or showing the clause is density-free,
remains open.

The (D-2) branch, if ever activated, requires the basis/multiplication link the corpus does not
supply (328's "(L-1)", N3). This remains open.

## Special instructions for the gatekeeper

**Scope limits.**

- The branch assignment (D-1) is a **conditional result** resting on the corpus's structural
  attachment of the two density records and on reading (S). It is NOT a derivation of the
  Problem A target and closes no named missing step.
- Do **not** assert that the (D-2) branch is ruled out. The (D-2) branch requires the absent
  basis/multiplication link (N3); it is not derived here.
- Do **not** assert that the headline cancellation (327 rows 11-12, 23) is affected by the
  branch assignment. The cancellation rests only on `W` being shared.
- Do **not** assert a status-label change for Problem A.

**What to re-check.**

- The structural argument: the corpus attaches the induced density to the graph restriction
  (appH L3596-3597, L3663-3664) and the relabelling-Jacobian density to the cut transport
  (appH L3586, L3653-3658). Confirm these are distinct records attached to distinct objects.
- The square-root convention `M_e = sqrt(density)` (330 proposal-r3 L431) and the resulting
  `W = ¼ theta_0 F` under (D-2) (verify C5).
- The symbolic identities C1-C7 and the positive controls P1-P3 (re-run verify_331_r1.py).
- The 327 row-10 conflation (327 proposal-r4 L378 cites both appH L3596-3597 and L3657-3659).

**Not independently verified.** The 328 "(L-1)" basis/multiplication-link absence is cited from
the 328/330 records and not re-derived here.