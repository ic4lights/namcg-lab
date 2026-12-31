# Proposal 332-a-graph-restriction-density-reading, round 1

## Result

The **reading question** (331 review-r2 ranked avenue 1, the upstream gating edge of the
chain-4 queue) is attacked head-on. The result is a **partial derivation of reading (S)
from the matrix theory**, plus two supporting structural results. It is *not* a re-statement
of reading (S) as an input.

**Reading (S), as carried by 330/331, is an input:** "the induced density is the one induced
by the recorded ambient flat label-space measure." 331's branch assignment (the lifted
restriction map's density factor is the graph-restriction density (D-1), `W = 0`, the 327
symmetry clause vacuous at first order) rests on this input plus the corpus's structural
attachment of the two density records. The gap 331 left open is exactly this: reading (S) was
never derived from the matrix theory; it was supplied.

**What is derived here.** The matrix theory itself records the ambient pairing on label space
as the **flat Lebesgue pairing, up to the trace constant**, in three independent places:

1. the exact Weyl pairing `Tr W_Θ(f) W_Θ(g) = (2π)^{-2}|Pf Θ|^{-1} ∫ fg` (appH L130-131),
2. the Weyl identification of `Y` as an isometry up to the constant
   `(2π)^{-2}|Pf θ_0|^{-1}`, "so the constant-block symplectic form transports"
   (appH L3589-3591),
3. the integration by parts of the dressed derivative performed "against the **flat
   density**" (appH L3671).

None of these is an interpretive choice; each is a matrix-theoretic datum (the Weyl pairing is
derived from `[X̂_μ, X̂_ν] = iΘ_{μν}`). Given this fixed ambient pairing, the density induced on
the dressed slice — the graph `Π_ε = {(y', η(y')) : y' ∈ Π}`, `η = -ε(θ_0 b)_2`, over
`Π = {y_2 = 0}` — is, by the standard induced-measure (matrix-determinant-lemma) identity
`det(I + ∇η ∇η^T) = 1 + |∇η|^2` (verify V1), the metric density

```
w = sqrt(1 + |grad eta|^2)      (D-1).
```

The corpus attaches "the induced density" to the **graph restriction / one-particle space**
record (appH L3596-3597, L3664) and the **relabelling-Jacobian** density to the **cut
transport** record (appH L3586, L3653-3658) as two distinct objects (331 claims 7, 8,
re-read live here). Therefore the induced density consumed by the graph-restriction pairing is
the flat-measure-induced metric density (D-1): **reading (S) is the forced reading of the
one-particle-space record once the matrix theory has fixed the ambient pairing.**

**Evidence class.** The ambient-pairing anchors and the structural attachment are
**established** (matrix-theoretic identities and corpus readings). The induced-density formula
is **established** (geometric identity, verify V1). The conclusion "reading (S)" is a
**conditional result**: it rests on the established anchors plus one bounded interpretive step
— reading "with the induced density" (appH L3596-3597) as "with the density induced by the
ambient pairing." That step is now *forced* by the structural attachment (the only other
density in the neighbourhood is attached to the cut transport) and *grounded* by the
matrix-theoretic ambient pairing, but it is not a corpus sentence. Reading (S) is upgraded
from a free input to a matrix-theory-grounded reading with a named, bounded residue.

**Supporting result 1 (σ-consistency, supports (D-1) over (D-2)).** The corpus records that a
real orthogonal map preserves the symplectic form `σ((f_1,g_1),(f_2,g_2)) = ⟨f_1,g_2⟩ -
⟨g_1,f_2⟩` (appH L2905) and that "a symmetric map such as `1+εT_w` changes σ at first order"
(appH L2908). Verify V4 re-derives both symbolically: a symmetric multiplication map
`S = 1 + εW`, `W ≠ 0`, changes σ at first order by `2(⟨f_1, W g_2⟩ - ⟨g_1, W f_2⟩) ≠ 0`,
while the identity and orthogonal maps preserve σ. The (D-1) density factor is the identity at
first order (`W = 0`, verify V5a), consistent with σ-transport (appH L3591); the (D-2) density
factor is a symmetric multiplication map with `W = ±¼θ_0F ≠ 0`, which changes σ at first order.
This is 330's F8 branch caveat, now given a symbolic verification and framed as a
matrix-theoretic consistency constraint. It is a **tension, not a ruling-out**: the corpus
allows the induced density to contribute to the lifted CCR (appH L3593-3595), and the tension
lives with 327's *model*, not with the corpus.

**Supporting result 2 (density-free core).** Within 327's model, the headline cancellation
rests only on `W` being *shared*, not on its value (327 rows 11-12, 23), and the general
first-order density term `W^T C_0 + C_0 W` is symmetric for *every* `W` once `C_0` is
symmetric (327 row 8 / G3, row 21). Hence the cancellation and the general-form symmetry are
**density-branch-independent**; the branch assignment affects only the *value* of `W` and the
vacuity of the anticommutator clause, not the structure of the sub-lemma's conclusion. This is
a partial realisation of the task's option (b): the part of the 327 clause that the cancellation
carries is density-free. The full symmetry clause (`W = W^T`, the anticommutator form) still
requires 328's (L-1)/(L-2) and is *not* discharged here.

**Not achieved, and not claimed.** No derivation of `ass:dictionary`; the named missing step
`dC^prep/dε|_0` (327 row 17) is untouched; (L-1) is only *partially* addressed — the formula
for (D-1) is now derived (ambient pairing + geometry) rather than merely absent, but the corpus
still does not write it, so the derivation supplies it rather than recording it; (L-2) and the
(D-2) basis/multiplication link (N3) remain open.

## Target and status

Problem A (`ass:dictionary`), the matrix-to-modular infrared dictionary, route-(b)
sub-problem 1, the induced-density / branch-identification line — specifically the **reading
question**, the upstream gating edge. Current status from the problem-ledger appendix
(appH L16-17, live): **Status OPEN; Priority CRITICAL PATH for the matrix-derived label;
Completion PROGRAMME CONDITIONAL.** Original target (ch17 L721-723, `sec:ch17-done` item 1):
"Problem A: Assumption `ass:dictionary` is derived, or the chains of the other items are
re-derived without invoking it." Neither is achieved; neither is claimed.

The reading question is a chain-4 edge upstream of the named missing step `dC^prep/dε|_0`
(327 row 17), which is itself upstream of the Problem A target. 331 review-r2 ranks it first:
"Now the most promising: 331 discharged only the relation-to-(D-2)/conflation half of the
branch question, and the whole (D-1) assignment rests on reading (S) as an input. Discharging
(S) converts an input into data *and* discharges (L-1); under the derivation-first dispatch
priority it outranks everything else on the chain-4 queue."

**Verification of the chosen edge (step (a) discipline).** Checked against (i) the ch17
completion criterion (L720-752: critical-path set A, B, C, D1, E, F, G-derived, N; H/I/J
optional at L705), (ii) the problem-ledger appendix Missing-step paragraph (appH L3702-3732:
routes (a) and (b); route (b) sub-problem 1 is the Presentation-A construction on
nonconstant backgrounds), and (iii) the frontier `next_A1_lead` (L179). The frontier lead is
**stale** — it predates the 330 and 331 resolutions and still frames the target as "derive a
formula for (D-1) and/or its relation to (D-2)" (328 avenue 1). Per the task directive and the
331 review-r2 update, the problem-ledger appendix and the 331 ranked avenues are preferred
where they conflict with the frontier; the reading question is the live rank-1 target. No
chain-4 edge recorded as REJECTED or stalled was repeated. **No different edge was judged more
promising:** the reading question is the upstream gate, and the derivation-first dispatch
priority places it above the other chain-4 edges. Proposal ID 332 and slug retained.

**Classification: PROGRAMME-CONDITIONAL.** The package derives no new critical-path step and
closes no named missing step. It grounds an interpretive input in the matrix theory.

**Dependencies.** The reading question feeds the 327 sub-lemma's first-order identification
(327 rows 15-16), conditional on (H1)-(H3). (H1) (`ω_prep` quasi-free with ε-differentiable
covariances) remains unresolved and gating (327 row 13).

## Source reading

**digest + targeted reads.** `python scripts/make_digest.py --check` prints `DIGEST CURRENT`;
`dirty-chapters: no`; chapters clean at HEAD `2de51a3` (re-confirmed: `git status --porcelain`
empty for `chapters/`, `bib/`, `namcg-book7.tex`). No full scan of `chapters/` performed or
claimed (no definition/assumption/scope/status change, not a milestone verdict, digest not
stale). Read in full:

- appH L1-140 (Problem A ledger label; free/Poisson sector; the flat Abelian Weyl-pairing
  paragraph, L122-140).
- appH L2880-2954 (the slice/momenta/state first-order class: σ-preservation L2905, symmetric
  map changes σ L2908, covariance identity L2909-2913).
- appH L3555-3700 (Presentation-A construction on nonconstant backgrounds; orbit covariance
  and the dressed centre; the flat-density integration by parts L3670-3672).
- appH L3702-3735 (Missing step; supply verdicts for route (a)).
- ch17 L695-764 (`sec:ch17-done`; the eight critical-path items; Problem A target).
- 331 `proposal-r2.md` and `review-r2.md` in full; 331 ledger record (`reports/ledger.md`
  L10295-10347); 330 ledger record (L10246-10294); 328 ledger record (L10065-10153);
  327 ledger record (L9988-10064).
- 327 `proposal-r4.md` L360-479 (claim rows 1-24; rows 10, 13, 15, 16, 17, 21, 23).
- 330 `proposal-r3.md` L418-477 (Part 5, the `M_e = sqrt(w)` convention at L431; F8 branch
  caveat L448-454); 330 `review-r3.md` L210-267 (ranked relaxations L232-243).
- frontier `reports/graph/frontier.yaml` L178-179 (`next_A1_lead`, stale).
- most recent SME scout `reports/sme-scout-20261229-1113.md` (triage only; its ranked routes
  concern Problem B growth / four-point positivity / IKKT background selection, not the
  chain-4 reading question — no route maps onto this target, so it is recorded and set aside).

Every appH line number above was re-verified live against current bytes (1,820,239 B region;
`grep -n` confirmations for L130-131, L2905, L2908, L3589-3591, L3595-3597, L3664, L3671).
Labels verified to exist: `ass:dictionary` (ch03-matrix-action.tex L362), `def:rhoD`
(ch06-entanglement-equilibrium.tex L176), `app:status`, `sec:ch17-done`. No duplicate labels
introduced (no label added).

## Research and reasoning

### 1. What a derivation of the ambient-density choice requires

The graph-restriction pairing is the inner product on the one-particle space of the lifted
algebra, which the corpus calls "the graph restriction of the constant-block one-particle space
with the induced density" (appH L3596-3597). To say *which* ambient density this pairing
consumes is to say *from which ambient measure on label space* the graph density is induced.
A derivation must therefore (i) identify the ambient measure from matrix-theoretic data, and
(ii) show the induced density follows. Reading (S) supplies (i) as an input; this package
derives it.

### 2. The matrix theory fixes the ambient pairing (established)

Two matrix-theoretic identities and one construction record fix the ambient pairing on label space:

- **Weyl pairing (appH L130-131).** `Tr W_Θ(f) W_Θ(g) = (2π)^{-2}|Pf Θ|^{-1} ∫ fg` is exact.
  The matrix trace of a product of Weyl operators equals the **flat Lebesgue pairing** `∫ fg`
  of the symbols, up to the constant `(2π)^{-2}|Pf Θ|^{-1}`. This is derived from the matrix
  commutator `[X̂_μ, X̂_ν] = iΘ_{μν}`, not assumed.
- **Weyl isometry (appH L3589-3591).** "The Weyl identification of `Y` is an isometry up to
  the constant `(2π)^{-2}|Pf θ_0|^{-1}`, so the constant-block symplectic form transports."
  The isometry is the matrix-theoretic statement that the trace pairing corresponds to the
  label-space `L^2` pairing, up to the constant.
- **Flat-density integration by parts (appH L3671).** The dressed derivative is integrated by
  parts "against the **flat density**." This is a record within the lifted construction: the
  ambient density the construction integrates against is the flat density. It corroborates the two
  identities above rather than being an independent matrix identity.

The constant `(2π)^{-2}|Pf θ_0|^{-1}` is a positive constant factor; it rescales the ambient
measure but does not change its functional form, and it is common to both density branches, so
it is inert for the branch question. The ambient measure is therefore the **flat label-space
Lebesgue measure**, up to a constant.

### 3. The structural attachment (established corpus reading)

The corpus records two distinct first-order density objects attached to two distinct records:

- **Induced density → graph restriction / one-particle space** (appH L3596-3597: "the
  one-particle space of the lifted algebra is the graph restriction of the constant-block
  one-particle space with the induced density"; repeated in the centre hypotheses, appH
  L3663-3664: "the one-particle data of the lifted algebra (graph restriction with the induced
  density, ...)").
- **Relabelling-Jacobian density → cut transport** (appH L3586: `R_ε = {y : y + εθ_0 b(y) ∈
  R}`; appH L3653-3658: "the Jacobian density of the relabelling at first order is
  orbit-invariant, `div(θ_0 ∂λ) = 0` ... `div(θ_0 b) = ½θ_0 F`").

These are 331's claims 7 and 8, re-read live. A third use of the phrase "induced density"
occurs in the corpus for the **boundary-entropy / torsion density** (appH L5329, L6612 ff.,
the Problem G `Λ_UV^2` density). That is a different object in a different problem and is not
the route-(b) density; it is noted only to exclude it from the attachment.

### 4. The induced density (established geometry)

The dressed slice is the graph `Π_ε = {(y', η(y')) : y' ∈ Π}` of height
`η = -ε(θ_0 b)_2` over `Π = {y_2 = 0}` (appH L3568-3571). The density induced on a graph from
the flat ambient Lebesgue measure is the metric density. For the 3-dimensional slice, the
induced metric is `g_{ij} = δ_{ij} + ∂_i η ∂_j η`, and the matrix-determinant lemma gives
`det(I_3 + ∇η ∇η^T) = 1 + |∇η|^2` (verify V1), so the induced density is

```
w = sqrt(det g) = sqrt(1 + |grad eta|^2).                    (D-1)
```

Since `η` is exactly linear in `ε`, `w^2 = 1 + ε^2 |grad (θ_0 b)_2|^2` is even in `ε`; every
odd-order coefficient vanishes, the first-order coefficient is exactly `0`, and the
second-order coefficient is `½|grad (θ_0 b)_2|^2` (verify V2). Under the square-root pairing
`M_e = sqrt(density)` (330 proposal-r3 L431), the (D-1) density factor gives `W = 0`
(verify V5a).

### 5. Reading (S) is the forced reading (conditional)

Combining §2 (ambient pairing is flat Lebesgue, up to constant), §3 (the induced density is
attached to the graph restriction, the relabelling Jacobian to the cut transport) and §4 (the
flat-measure-induced density on the graph is `w`): the induced density consumed by the
graph-restriction pairing is `w = sqrt(1 + |grad eta|^2)`, i.e. reading (S).

The residual interpretive step is the reading of "with the induced density" (appH L3596-3597)
as "with the density induced by the ambient pairing of §2." This step is **forced**, not free:
(i) the structural attachment excludes the only other density in the neighbourhood (the
relabelling Jacobian is attached to the cut transport, §3); (ii) the matrix theory has already
fixed the ambient measure (§2), so "induced" has a determinate referent. But it is not a
corpus sentence, so the conclusion is tagged **conditional**, not established. This is the
honest boundary of the derivation: reading (S) is upgraded from a free input to a
matrix-theory-grounded reading with one named interpretive residue.

### 6. σ-consistency supports (D-1) (conditional tension)

The corpus records that the constant-block symplectic form transports (appH L3591), that a
real orthogonal map preserves σ (appH L2905), and that "a symmetric map such as `1+εT_w`
changes σ at first order" (appH L2908). Verify V4 re-derives these symbolically in a
finite-dimensional model: a symmetric multiplication map `S = 1 + εW` changes σ at first order
by `2(⟨f_1, W g_2⟩ - ⟨g_1, W f_2⟩)`, nonzero for `W ≠ 0` (V4a, V4b); the identity (`W = 0`)
and orthogonal maps preserve σ (V4c, V4d).

The (D-1) density factor is `M_e = sqrt(w) = 1 + O(ε^2)`, the identity at first order, hence
σ-preserving at first order. The (D-2) density factor is `M_e = 1 + ε(±¼θ_0F)`, a symmetric
multiplication map with `W ≠ 0`, hence changes σ at first order. This is the tension 330
recorded as F8, now symbolically verified. It **disfavours** the (D-2) branch but does not
rule it out: the corpus states the lifted CCR equals the constant-block ones "up to that tilt
and the induced density" (appH L3593-3595), so the induced density is permitted to contribute,
and the tension is with 327's *model* of the density factor as a standalone symmetric
multiplication map, not with the corpus.

### 7. The density-free core (established within 327's model)

The 327 sub-lemma's headline cancellation `dC^state/dε|_0 = dC^prep/dε|_0` rests only on `W`
being **shared** between the two states (327 rows 11-12, 23), not on `W`'s value or symmetry.
And the general first-order density term `W^T C_0 + C_0 W` (327 row 21) is symmetric for every
`W` once `C_0` is symmetric (327 row 8 / G3). Hence both the cancellation and the general-form
symmetry are **density-branch-independent**. The branch assignment (D-1) vs (D-2) changes only
the value of `W` (`0` vs `±¼θ_0F`) and whether the anticommutator clause `{W, C_0}` is vacuous.
This is a partial realisation of option (b): the density-carrying part of the clause that the
cancellation uses is density-free. The full symmetry clause (`W = W^T`) still needs 328's
(L-1)/(L-2) and is not discharged.

### 8. Comparison with the original target

The original Problem A target is `ass:dictionary` derived, or the other chains re-derived
without it. This package does neither. It grounds one interpretive input (reading (S)) of the
route-(b) sub-problem 1 density line in the matrix theory. It is a clarification of the
derivation chain's foundations, not a step toward `ass:dictionary`.

## Claim classification

| # | Claim | Class |
|---|-------|-------|
| 1 | The matrix theory records the ambient pairing on label space as the flat Lebesgue pairing up to the constant `(2π)^{-2}\|Pf θ_0\|^{-1}` (Weyl pairing appH L130-131; Weyl isometry L3589-3591; flat-density IBP L3671) | **Established** (matrix-theoretic identities, corpus-anchored) |
| 2 | The corpus attaches "the induced density" to the graph restriction / one-particle space (L3596-3597, L3664) and the relabelling-Jacobian density to the cut transport (L3586, L3653-3658) as distinct records | **Established** (corpus reading; 331 claims 7, 8 re-read live) |
| 3 | The density induced on the graph from the flat ambient measure is `w = sqrt(1+\|grad eta\|^2)` (`det(I+∇η∇η^T)=1+\|∇η\|^2`) | **Established** (geometric identity; verify V1) |
| 4 | (D-1) first-order `ε`-coefficient is exactly `0`; second-order `½\|grad (θ_0 b)_2\|^2`; square-root pairing gives `W = 0` | **Established** (verify V2, V5a; re-derivation of 331) |
| 5 | (D-2) `det(DT_ε)` first-order coefficient `½θ_0F = div(θ_0 b)`; square-root pairing gives `W = ±¼θ_0F` (sign a convention) | **Established** (verify V3, V5b/c; re-derivation of 330/331) |
| 6 | A symmetric multiplication map `1+εW`, `W≠0`, changes σ at first order by `2(⟨f_1,Wg_2⟩-⟨g_1,Wf_2⟩)`; identity and orthogonal maps preserve σ | **Established** (verify V4; re-derivation of appH L2905, L2908) |
| 7 | The (D-2) density factor changes σ at first order, in tension with σ-transport; the (D-1) factor does not | **Conditional** (verify V4 + corpus L3591, L3593-3595; a tension with 327's model, not a corpus ruling-out) |
| 8 | Reading (S): the induced density consumed by the graph-restriction pairing is the flat-measure-induced metric density (D-1) | **Conditional** (from 1+2+3 plus the bounded interpretive step of §5) |
| 9 | The formula for (D-1) is derived (ambient pairing + geometry), partially addressing (L-1); the corpus still does not write it | **Conditional** (from 3+8; derivation-grade data, not a corpus record) |
| 10 | The cancellation and the general-form symmetry `W^T C_0 + C_0 W` are density-branch-independent | **Established within 327's model** (327 rows 8, 11-12, 21, 23) |
| 11 | The named missing step `dC^prep/dε\|_0` is unresolved | **Unresolved** (327 row 17; untouched) |

Tally: 11 rows = 6 established (rows 1-6) + 1 established-within-327's-model (row 10) +
3 conditional (rows 7-9) + 1 unresolved (row 11). No claim is a phenomenological input or a
conjecture.

## Proposed changes

**No manuscript changes are proposed.** The reading question concerns the interpretation of the
route-(b) sub-problem 1 density line and the 327 sub-lemma's density factor, objects that live
in proposal records, not in integrated manuscript text. The result is recorded in this proposal.

**No LaTeX payload is proposed**, because the headline is conditional (one bounded interpretive
residue) and closes no named missing step. If the author later wishes to record the grounding
of reading (S) in the Problem A ledger, it would go through a normal proposal round with a
gatekeeper ACCEPT; no such text is proposed here.

**Stale passage (outside the manuscript, record-level).** 327 `proposal-r4.md` row 10 (L378)
states "`W` is one-particle-space data of the lifted algebra, determined by the background
curvature alone," citing appH L3596-3597 **and** L3657-3659 as joint support. 331 localised
this as a conflation of the (D-1) one-particle-space record with the (D-2) curvature record.
This package does not re-open that localisation; it records only that the grounding of
reading (S) in §5 above reinforces 331's (D-1) assignment. No 327 file is edited (outside the
assigned folder); the clarification stays record-level.

**Reading (S) status.** The 330/331 records carry reading (S) as "an input and not a corpus
sentence." This package supplies a partial derivation of it. The correction, if the gatekeeper
accepts, is a record-level note that reading (S) is now matrix-theory-grounded (ambient
pairing fixed by the Weyl isometry) with one named interpretive residue — not a change to any
manuscript or to the 330/331 records' mathematical content.

## Verification scripts

- `proposals/332-a-graph-restriction-density-reading/verify_332_r1.py` — 18 checks (V1-V5d
  mathematical content, 14 checks; PC1-PC4 injected-error positive controls, 4 checks). Every
  check was run; output captured.
- `proposals/332-a-graph-restriction-density-reading/output_verify_332_r1.txt` — captured
  output (3,085 B).

**Reproduction pack.**

- Re-run command: `python -I verify_332_r1.py` (from the proposal folder; Python 3.11.9,
  sympy 1.14.0).
- Expected invariant output: `TOTAL: 18 checks, 0 mismatches vs expected` and `VERDICT: ALL
  CHECKS MATCH EXPECTED`, exit code 0. The positive controls PC1-PC4 must each report
  `got=False expected=False` (they fire).
- Determinism: re-running produces a byte-identical capture (verified: `cmp` of the re-run
  against the pinned capture reports identical).
- Pins (sha256, first 16 hex chars): `verify_332_r1.py` = `4b3a2662d483f590` (10,237 B);
  `output_verify_332_r1.txt` = `f1c966009d6fd239` (3,085 B).

**Key invariant outputs.**

- V1: `det(I_3 + grad eta grad eta^T) - (1 + |grad eta|^2) = 0` (exact, general symbolic
  gradient) — the induced metric density.
- V2a: coefficient of `ε^1` in `w^2 = 1 + |grad eta|^2` is `0`.
- V3a: `div(θ_0 b) - ½θ_0 F = 0` (exact; corpus appH L3657).
- V4a: first-order σ-change under `1+εW` is `2(f_11 g_21 w_1 + f_12 g_22 w_2 + f_13 g_23
  w_3 - f_21 g_11 w_1 - f_22 g_12 w_2 - f_23 g_13 w_3)` = `2(⟨f_1,Wg_2⟩-⟨g_1,Wf_2⟩)`.
- V5a: (D-1) `W = 0`; V5b/c: (D-2) `W = ±¼θ_0F`.

**Not independently verified.** The finite-N t Hooft-pair trace identity (appH L134-138) is
cited as corpus record and not re-derived here; it is not load-bearing (the continuum Weyl
pairing at L130-131 carries the ambient-pairing argument). The 328 (L-1)/(L-2) absences are
cited from the 328/330/331 records and not re-derived.

## Decisions Taken

1. **Chose the reading question** (331 review-r2 rank 1) over the other chain-4 edges, per the
   derivation-first directive and the review's ranking. Verified against the ch17 criterion,
   the problem-ledger Missing-step paragraph, and the frontier; the frontier `next_A1_lead` is
   stale and was overridden by the 331 ranked avenues per the task directive. No edge recorded
   as REJECTED or stalled was repeated. Rejected alternative: redirecting to a different
   chain-4 edge — none was judged more promising, since the reading question is the upstream
   gate.
2. **Aimed at a derivation of reading (S) (option (a)), not a re-statement.** Reason: a supplied
   input does not close a problem. The derivation grounds the ambient pairing in the Weyl
   isometry / trace pairing / flat-density IBP, which are matrix-theoretic data not previously
   connected to reading (S). Rejected alternative: declaring the reading question open because
   the corpus gives no explicit one-particle-space inner product — the grounding is strong
   enough to upgrade reading (S) to a derived reading with a named residue.
3. **Kept the interpretive residue explicit and tagged the conclusion conditional.** Reason:
   the final linking of "induced density" to "ambient-restriction density" is an interpretation,
   not a corpus sentence; tagging it established would overclaim. Rejected alternative:
   presenting the derivation as fully established.
4. **Included the σ-consistency constraint as a supporting tension, not a ruling-out.** Reason:
   the corpus permits the induced density to contribute to the lifted CCR (appH L3593-3595), so
   the (D-2) tension lives with 327's model, not the corpus. Rejected alternative: presenting
   the σ-constraint as excluding the (D-2) branch.
5. **Recorded the density-free core as a partial realisation of option (b), scoped to the
   cancellation and general-form symmetry.** Reason: the full symmetry clause (`W = W^T`) still
   needs 328's (L-1)/(L-2). Rejected alternative: claiming option (b) is fully discharged.
6. **Proposed no manuscript change and no DRAFT snippet.** Reason: the result is conditional and
   closes no named missing step; the route-(b)/Missing-step neighbourhood (appH L3557-3732) is
   scope-sensitive. Rejected alternative: proposing an integrable payload.

## Milestone assessment

**Routine.** No MILESTONE.md trigger applies. The package grounds an interpretive input in the
matrix theory; it derives no new critical-path step and closes no named missing step. It is a
clarification of the derivation chain's foundations, explicitly not a breakthrough under the
2026-10-14 directive. Problem A remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Status-label recommendation

**No label changes.** Problem A remains Status OPEN, Priority CRITICAL PATH for the
matrix-derived label, Completion PROGRAMME CONDITIONAL (appH L16-17). The critical-path set at
the full-GR / matrix-derived scope remains A, B, C, D1, E, F, G-derived, N (ch17 L720-752);
H, I, J optional (L705). The grounding of reading (S) does not alter any of these.

## Author decision needed

**None.** The reading question is a research decision resolved here by grounding reading (S)
in the matrix theory and recording the residual interpretive step. The (D-2) branch's N3 caveat
and the full discharge of (L-1)/(L-2) are research decisions for future packages, not author
decisions.

## Remaining open step

The named missing step `dC^prep/dε|_0` (327 row 17) remains unresolved and is the upstream gate
for the 327 sub-lemma's first-order identification. This package does not close it.

Reading (S) is **partially** discharged: the ambient pairing is now derived from the matrix
theory, but the final interpretive linking (reading "induced density" as "ambient-restriction
density") is a bounded residue, not a corpus sentence. A full discharge would require the corpus
to write the one-particle-space pairing explicitly, or a derivation that the graph-restriction
pairing is the ambient-restriction pairing without interpretation.

(L-1) (no corpus formula for (D-1)) is only partially addressed: the formula `w =
sqrt(1+|grad eta|^2)` is now derived from the ambient pairing plus geometry, but the corpus
still does not record it. (L-2) (real graph basis) and the (D-2) basis/multiplication link (N3)
remain open.

## Special instructions for the gatekeeper

**Scope limits.**

- The grounding of reading (S) is a **conditional result** with one named interpretive residue.
  It is NOT a derivation of `ass:dictionary` and closes no named missing step.
- Do **not** assert that the (D-2) branch is ruled out. The σ-consistency constraint is a
  tension with 327's model, not a corpus ruling-out (appH L3593-3595 permits the induced
  density to contribute).
- Do **not** assert that (L-1) is fully discharged. The formula for (D-1) is derived here but
  is not a corpus record.
- Do **not** assert that the headline cancellation (327 rows 11-12, 23) is affected by the
  branch assignment or by this package. The cancellation rests only on `W` being shared.
- Do **not** assert a status-label change for Problem A.
- Do **not** read the σ-consistency constraint or the density-free core as new physics; they are
  re-derivations of corpus facts (appH L2905, L2908) and of 327's existing rows.

**What to re-check.**

- The ambient-pairing anchors (appH L130-131, L3589-3591 as matrix-theoretic identities; L3671 as a
  construction record) and that none is an interpretive choice.
- The structural attachment (appH L3596-3597, L3664 vs L3586, L3653-3658) and that the
  boundary-entropy "induced density" (L5329, L6612 ff.) is correctly excluded as a different
  object.
- The induced-density identity (verify V1) and the square-root pairing values (V5).
- The σ-change computation (verify V4) against appH L2905, L2908.
- The bounded interpretive residue of §5 and that the conditional tag is honest.

**Not independently verified.** The finite-N t Hooft-pair trace identity (appH L134-138); the
328 (L-1)/(L-2) absences (cited from records); the 330/331 records' mathematical content
(re-derived here only where this package relies on it).