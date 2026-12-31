# Proposal 331-a-density-branch-identification, round 2

## Round-2 revision (this round)

Round 1 returned **ACCEPT WITH REQUIRED REVISIONS, OPEN 0/0** (`review-r1.md`, sha256(16)
`213ebb5c0d1ae02d`): two MINOR, record-accuracy, wording-only findings, no blocking or major
findings, no new physics required. Both are applied here. **No numerical or structural claim
changes and no physics changes:** every edited line carries one of the two qualifiers, the claim
table keeps its 13 rows and its class tags, and the verification pack is unchanged and re-run.

| Site | Finding | r1 line | Change |
|---|---|---|---|
| S0 title | - | L1 | "round 1" -> "round 2" |
| S1 Result (D-2) bullet | M1 | L16-17 | `½ theta_0 F` -> `+-½ theta_0 F`; forward/pullback and "sign a convention" carried |
| S2 Result (D-1) bullet | M2 | L14 | "it is orbit-dependent" -> "generally orbit-dependent", a non-invariance statement with the special-shift exception |
| S3 Evidence class | M1 | L42-43 | "(the (D-2) coefficient up to the sign convention)" added |
| S4 Research section 1 orbit sentence | M2 | L113-114 | "so `w` changes" -> non-invariance statement + special-shift exception |
| S5 Research section 1 (D-2) expansion | M1 | L124-125 | forward/pullback parenthetical |
| S6 Research section 2 (D-2) bullet | M1 | L136-137 | the review's corrected snippet |
| S7 Research section 2 separation | M1 | L139-140 | `+-` on both branch factors |
| S8 claim row 2 | M1 | L193 | forward/pullback parenthetical |
| S9 claim row 4 | M1 | L195 | `W = +-¼ theta_0 F`; sign a convention |
| S10 claim row 5 | M2 | L196 | "generally" + special-shift exception; evidence attribution kept |
| S11 verify C5 detail | M1 | L252 | forward value named; pullback sign added |
| S12 gatekeeper re-check line | M1 | L328-329 | `+-`; sign a convention |

S1, S6, S9 and S11 are the four sites the review names for M1; S2, S4 and S10 are the three
it names for M2. S3, S5, S7, S8 and S12 are the same M1 qualifier at the remaining statements
of the (D-2) value, and S10 keeps row 5's evidence attribution (verify C6a, C6b) intact. No
site is left stating the (D-2) value as settled or the (D-1) orbit-dependence as universal. No
value, no classification tag and no dependency changes; the confinement is machine-checked by
`diff_r1_r2_331.py`, which fails if any removed r1 line falls
outside these blocks, and the only other edits are pure insertions (this section, the round-2
reading list, the round-2 verification entries, decisions 5-9, one clause in "Remaining open
step" and the round-2 gatekeeper block).

The qualifiers are carried verbatim from the sources they come from:

- 330 record, `reports/ledger.md` L10257-10258: "(D-2)'s +- (1/2) theta_0 F (sign a convention
  the corpus transport resolves against the forward sign)"; L10282: "the (D-2) sign is a
  convention". 330 `review-r3.md` L94 (F3, re-derived by the reviewer): with
  `R_eps = T_eps^{-1}(R)` the corpus transport realises the **pullback**,
  `det(DT_eps)^{-1} = 1 - eps (1/2) theta_0 F + O(eps^2)`.
- 330 record, `reports/ledger.md` L10270-10272 (N1 corrected form): "(D-1)'s O(eps^2)
  coefficient is GENERALLY orbit-dependent (non-invariance: the generic shift moves it, C3/C6;
  the special shift lambda=y2 leaves it fixed, ST8/C6), not universally moving".

## Result

The branch question — which density object the 327 sub-lemma's density factor `W` is — is
resolved in favour of the **graph-restriction density (D-1)**, on the strength of the corpus's
own structural attachment of its two first-order density records, together with reading (S).

The corpus records two distinct first-order density objects:

- **(D-1) graph-restriction density** `w = sqrt(1 + |grad eta|^2)`, with
  `eta = -eps (theta_0 b)_2` the dressed-slice graph height over `Pi = {y_2 = 0}`. Its
  first-order `eps`-coefficient is exactly `0`; its second-order coefficient is
  `½|grad (theta_0 b)_2|^2`; it is **generally** orbit-dependent — a non-invariance
  statement, not universal movement: a generic shift moves it, while the special shift
  `lambda = y_2` leaves it fixed (330 record N1 corrected form).
- **(D-2) relabelling-Jacobian density** `det(DT_eps)`, with the relabelling flow
  `T_eps(y) = y + eps theta_0 b(y)`. Its first-order `eps`-coefficient is
  `+-½ theta_0 F` (`F = dA`) — `+` for the forward map `det(DT_eps)` and `-` for the
  pullback `det(DT_eps)^{-1}` that the corpus cut transport realises; **the sign is a
  convention** (330 record: "(D-2)'s +- ½ theta_0 F, sign a convention"). It is
  orbit-invariant.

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

**Evidence class.** The symbolic identities for both densities and the square-root pairing
convention are **established** (verify_331_r1.py, checks C1-C7, all run; the (D-2) coefficient
up to the sign convention, with the pullback sign chain re-derived in
verify_331_r2_signorbit.py). The branch assignment (D-1) is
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

Read in full in round 2 (the revision round): `review-r1.md`; `proposal-r1.md`;
`verify_331_r1.py` and `output_verify_331_r1.txt`; the 330 ledger record
(`reports/ledger.md` L10246-10294); 330 `review-r3.md` in full; 330 `proposal-r3.md`
L36-105, L392-421, L424-473 and L536-565; and appH L3580-3590, L3594-3599 and L3651-3666
re-read live against the current bytes (1,820,239 B, 10,981 CR, 10,981 CRLF, 0 bare LF).
`python scripts/make_digest.py --check` prints `DIGEST CURRENT` (re-run this round).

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
`G -> G + lambda`, `eta -> eta + eps (theta_0 d lambda)_2`. This is a **non-invariance**
statement, not universal movement (330 record N1): verify C6b establishes that
`(theta_0 d lambda)_2` is not identically `0`, so a generic shift moves the coefficient,
while the special shift `lambda = y_2` leaves it fixed (330 record ST8/C6; the
special-shift direction and a constructive generic shift are re-checked in
verify_331_r2_signorbit.py Q5, Q6).

**(D-2) Relabelling-Jacobian density.** The relabelling flow is `T_eps(y) = y + eps theta_0
b(y)`, with Jacobian density `det(DT_eps)`, `DT_eps = I + eps D(theta_0 b)`. Expanding,

```
det(DT_eps) = 1 + eps div(theta_0 b) + O(eps^2).
```

The identity `div(theta_0 b) = ½ theta_0 F` (`F = dA`) holds exactly (verify C1; corpus appH
L3657), so `det(DT_eps) = 1 + ½ theta_0 F eps + O(eps^2)`. First-order coefficient: `½ theta_0
F` (verify C2) — this is the **forward** map; the corpus cut transport realises the
**pullback** `det(DT_eps)^{-1} = 1 - ½ theta_0 F eps + O(eps^2)`, so the sign of the
(D-2) first-order coefficient is a convention (330 record; verify_331_r2_signorbit.py Q1-Q4).
Orbit-invariance: `div(theta_0 d lambda) = 0` by antisymmetry of `theta_0`
against the Hessian of `lambda` (verify C6a; corpus appH L3653-3655), so the first-order
Jacobian is determined by the background curvature alone (appH L3657-3659).

### 2. The square-root pairing convention

The 327 model writes the lifted restriction map as `P_e = M_e O_e`, with `M_e = 1 + eps W` the
density factor and `O_e = e^{eps Xi}` the cut dressing (327 row 6). The density factor from the
pairing is `M_e = sqrt(density)` (330 proposal-r3 L431). Hence `W = d/deps|_0 M_e`.

- Under (D-1): `M_e = sqrt(w) = 1 + O(eps^2)`, so `W = 0`.
- Under (D-2): `M_e = sqrt(det DT_eps) = sqrt(1 + ½ theta_0 F eps) = 1 + ¼ theta_0 F eps +
  O(eps^2)`, so `W = ¼ theta_0 F` (verify C5) for the **forward** flow `T_eps(y) = y + eps theta_0
  b(y)`; the corpus cut transport uses the **pullback** `det(DT_eps)^{-1}`, giving
  `W = -¼ theta_0 F`. **The sign is a convention** (330 record: "(D-2)'s +- ½ theta_0 F,
  sign a convention"); the (D-2) branch is otherwise unchanged and remains conditional on
  N3.

The two branches carry different first-order cut-side factors (`0` vs `+-¼ theta_0 F` after
the square root; `0` vs `+-½ theta_0 F` before it), so they are distinguishable (verify C7;
the separation is sign-independent). This is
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
| 2 | (D-2) forward `det(DT_eps)` has first-order `eps`-coefficient `½ theta_0 F`; the pullback `det(DT_eps)^{-1}` gives `-½ theta_0 F` (sign a convention) | **Established** (verify C1, C2; pullback Q1, Q2) |
| 3 | `div(theta_0 b) = ½ theta_0 F` exactly (`F = dA`) | **Established** (verify C1; corpus appH L3657) |
| 4 | Square-root convention: (D-1) gives `W = 0`; (D-2) gives `W = +-¼ theta_0 F` (`+` forward, `-` pullback; sign a convention) | **Established** (verify C5; 330 proposal-r3 L431; sign convention per the 330 record) |
| 5 | (D-2) first-order coefficient orbit-invariant; (D-1)'s `O(eps^2)` coefficient **generally** orbit-dependent (non-invariance, not universal movement: a generic shift moves it; the special shift `lambda = y_2` leaves it fixed) | **Established** (verify C6a, C6b; special shift per 330 N1, re-checked Q5/Q6; appH L3653-3655) |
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
- `proposals/331-a-density-branch-identification/verify_331_r2_signorbit.py` — **new this
  round**, 11 checks (Q1-Q6 supporting the two round-2 qualifiers; PC1-PC4 injected-error
  positive controls). No new physics: it verifies the sign-convention chain behind M1 and the
  "generally orbit-dependent" form behind M2.
- `proposals/331-a-density-branch-identification/output_verify_331_r2_signorbit.txt` —
  captured output (1699 bytes).
- `proposals/331-a-density-branch-identification/diff_r1_r2_331.py` — **new this round**:
  prints the r1 -> r2 line diff and machine-checks that every removed r1 line lies inside one
  of the round-2 site blocks, that the load-bearing invariants survive, that the claim table
  keeps its 13 rows and class tags, and that no status string changed. Five positive
  controls.

**Reproduction pack.**

- Re-run command: `python verify_331_r1.py` (from the proposal folder; Python 3.11.9, sympy
  1.14.0).
- Expected invariant output: `TOTAL: 12 checks, 0 mismatches vs expected` and `VERDICT: ALL
  CHECKS MATCH EXPECTED`, exit code 0. The positive controls P1-P3 must each report
  `got=False expected=False` (they fire).
- Round-2 re-run of the unchanged pack: `python -I verify_331_r1.py` -> exit 0, output
  byte-identical to the pinned r1 capture (2,158 B, sha256(16) `1ae1229d3748778f`), so the r1
  capture is also the r2 capture; `TOTAL: 12 checks, 0 mismatches`, P1-P3 all fire.
- Supplementary round-2 pack: `python -I verify_331_r2_signorbit.py` -> `TOTAL: 11 checks, 0
  mismatches vs expected`, `VERDICT: ALL CHECKS MATCH EXPECTED`, exit 0; PC1-PC4 each report
  `got=False expected=False`.
- Diff guard: `python -I diff_r1_r2_331.py` -> `VERDICT: GUARD PASS`, every CTRL-* line
  `FIRED`, exit 0.
- Pins (sha256, first 16 hex chars): `verify_331_r1.py` = `5378c3b1ff1969da`;
  `output_verify_331_r1.txt` = `1ae1229d3748778f`.
- Round-2 pins (sha256, first 16 hex chars): `verify_331_r2_signorbit.py` =
  `361f51687be3d4aa`; `output_verify_331_r2_signorbit.txt` = `a6607abe8d29a8cf`;
  `diff_r1_r2_331.py` = `a10eb1e75e900607`. The diff-guard capture
  `output_diff_r1_r2_331.txt` is deliberately not pinned: its content quotes the r2 hash, so
  pinning it would be circular; re-run the command to regenerate it.

**Key invariant outputs.**

- C1: `div(theta_0 b) - ½ theta_0 F = 0` (exact).
- C2: first-order coeff of `det(DT_eps)` = `½ theta_0 F` = `-d_2 A_0 + d_1 A_1 - d_4 A_2 + d_3
  A_3` (0-indexed `A_i`, coordinates `y_1..y_4`).
- C3: coefficient of `eps^1` in `w^2` = `0`.
- C5: `W` under (D-2) = `¼ theta_0 F` **for the forward flow**; the pack computes the
  forward value (verify C5). The pullback `det(DT_eps)^{-1}` gives `-¼ theta_0 F` (Q4b);
  the sign is a convention.
- C6a: `div(theta_0 d lambda) = 0`.
- Q3: the transport chain `d/deps|_0 [(u o T_eps^{-1}) det(DT_eps)^{-1}] = -div(u zeta)` with
  `div zeta = 1 - y_3` on the checked profile — the corpus minus sign at appH L3585.
- Q5/Q6: the special shift `lambda = y_2` leaves `(theta_0 (b - d lambda))_2` fixed (generic
  `A`, `G`); the generic shift `lambda = y_1 y_3` moves the `O(eps^2)` coefficient
  (`1/2 -> 0`) on the exhibited profile.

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

Round 2 (the two required revisions):

5. **M1: carried the sign as a convention, not resolved it.** Rejected alternative: keeping
   the flat `+` value and adding only a footnote. Reason: the 330 record the package inherits
   from states the (D-2) coefficient as `+- (1/2) theta_0 F` with "sign a convention", and the
   corpus cut transport realises the pullback (minus) sign (330 review-r3 L94); stating `+`
   flatly would make an inherited conventional value look settled. The forward value is kept
   wherever the object is the forward Jacobian `det(DT_eps)` as defined, so no identity is
   weakened.
6. **M2: stated (D-1)'s orbit-dependence as non-invariance, with the special-shift
   exception.** Rejected alternative: keeping "orbit-dependent" and citing only verify C6b.
   Reason: C6b establishes that `(theta_0 d lambda)_2` is not identically `0`, which supports
   non-invariance but not universal movement; the 330 N1 corrected form is the accurate
   statement, and the special-shift exception is carried from that record and re-checked
   (Q5, Q6).
7. **Applied both qualifiers at the remaining occurrences of the same assertion (S3, S5, S7,
   S8, S12) as well as at the sites the review names.** Rejected alternative: editing only
   the seven named sites. Reason: that would leave the (D-2) value stated as settled two lines
   below the corrected bullet and in claim row 2 directly above the corrected row 4 — the
   same record-accuracy defect M1 names, in the same section. No value, classification or
   dependency changes; the confinement is machine-checked by `diff_r1_r2_331.py`.
8. **Changed no classification tag.** The convention and the non-invariance qualifier are
   carried inside the claim text, not by re-tagging rows 2, 4 or 5. Reason: the review states
   that only the qualifiers change; re-tagging would be a structural change to the claim table
   that no finding requires.
9. **Kept every r1 passage outside the thirteen site blocks S0-S12 byte-identical**, and made
   all other round-2 material pure insertions. Reason: the round is wording-only, so the diff must show
   no rewritten section; `diff_r1_r2_331.py` enforces this and reports the insertions.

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

The branch question is only **partially** discharged: the relation-to-(D-2) / conflation half
is resolved conditionally (the clause is vacuous at first order under (D-1)), while the
"derive a formula for (D-1)" half — 330 review rank 1's other half — is not done and
remains open.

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
- Do **not** read the round-2 qualifiers as new physics, or as a resolution of the (D-2) sign:
  the sign stays a convention, and (D-1)'s orbit-dependence stays a non-invariance statement.

**What to re-check.**

- The structural argument: the corpus attaches the induced density to the graph restriction
  (appH L3596-3597, L3663-3664) and the relabelling-Jacobian density to the cut transport
  (appH L3586, L3653-3658). Confirm these are distinct records attached to distinct objects.
- The square-root convention `M_e = sqrt(density)` (330 proposal-r3 L431) and the resulting
  `W = +-¼ theta_0 F` under (D-2) (verify C5; sign a convention: forward `+`, pullback
  `-`).
- The symbolic identities C1-C7 and the positive controls P1-P3 (re-run verify_331_r1.py).
- The 327 row-10 conflation (327 proposal-r4 L378 cites both appH L3596-3597 and L3657-3659).

**What to re-check (round 2).**

- That the r1 -> r2 diff changes only the thirteen site blocks S0-S12 and adds pure insertions
  (the round-2 revision section, the round-2 reading list, the round-2 verification entries,
  decisions 5-9, one clause in "Remaining open step" and the round-2 gatekeeper block).
  `python -I diff_r1_r2_331.py` prints the diff and enforces the confinement.
- The M1 qualifier against the 330 record: `reports/ledger.md` L10257-10258 and L10282, and
  330 `review-r3.md` L94 (the F3 pullback sign chain).
- The M2 qualifier against the 330 record: `reports/ledger.md` L10270-10272 (N1 corrected
  form).
- The supplementary pack `verify_331_r2_signorbit.py` (Q1-Q6, PC1-PC4) and the unchanged
  round-1 pack re-run.

**Not independently verified.** The 328 "(L-1)" basis/multiplication-link absence is cited from
the 328/330 records and not re-derived here.

The 330 record's constructive exhibits (C3/C6, ST8/C6) are carried as records, not
re-derived; Q5/Q6 re-check only the special-shift direction and one generic shift.