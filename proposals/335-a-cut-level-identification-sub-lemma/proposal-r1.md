# Proposal 335-a-cut-level-identification-sub-lemma, round 1

**Package:** 335, round 1 (r1). Target: Avenue 1 of the chain-4 head edge
`A.route-b.lifted-versus-prepared-state-identification` — the cut-level
identification sub-lemma, the **`Xi` clause** of the third 327 hypothesis
(shared cut). Base HEAD `cd4bc37`, branch `local/gpu`. No ordinal consumed; no
manuscript edit; no payload; no splice; no compile certificate; no build.

---

## Result

Avenue 1 — establish, as a lemma or a precise obstruction, that the prepared
state in the Darboux class shares the lifted cut dressing — **does not land as a
positive derivation on the current corpus.** The outcome is a **precise
obstruction**, explicitly **not a no-go theorem**.

**Headline (C1).** The `Xi` clause of the shared-cut hypothesis (H3) — that the
prepared state `omega_prep` carries the same cut dressing `Xi` as the lifted
state `omega_lift` — is **not derivable** from the matrix theory and corpus
records at the current HEAD. The blocking component is a **corpus absence**: the
corpus does not construct the prepared state in the Darboux lift class
(`appH` L3602-3604, and the two closers L3627-3628, L3695-3696). A secondary,
genuinely structural component is the **orbit-representative freedom of the cut
dressing** (`appH` L3642-3643). No class bounds the existence of `omega_prep` or
of the shared-cut property, so this is **not** a no-go; the claim is that the
integrated corpus does not supply the `Xi` clause and that its gate is a
supply gap plus one gauge-fixing assumption.

**Positive structural content (C2, C3, C7).** The cut dressing `Xi` is a
property of the **algebra construction**, not of the state's dynamics: the
lifted cut is `1_{sigma^{-1}(R)}(J^Y)`, "the constant-block cut with the region
relabelled by the symbol" (`appH` L3577), and `Xi` is the real antisymmetric
bounded generator of that relabelling flow with `[Xi, 1_R(J)] = T_w`
(`appH` L2902). The cut-change part `[C_0, Xi]` of the state/cut split
(`appH` L2909-2913) depends only on the algebraic data `C_0` and `Xi`, not on
`omega_prep`'s dynamics. Hence **any** state on the lifted cut algebra
automatically carries cut dressing `Xi`, and the `Xi` clause reduces to the
**well-definedness precondition** that `omega_prep` be a state on the lifted cut
algebra — a precondition the corpus does not establish. This reduction is the
derivation-grade data the avenue can supply without the full `omega_prep`.

**Orbit-representative freedom (C4, C5).** The cut depends on the gauge-orbit
representative (`appH` L3642-3643: "the resulting cut depends on the
representative"), so `Xi` is representative-dependent, while the relabelling
Jacobian density `W` is orbit-invariant (`appH` L3653-3655,
`div(theta_0 partial lambda)=0`, verified algebraically in check B2). The two
clauses of (H3) are therefore genuinely different objects, and the `Xi` clause
carries an orbit-representative dependence the density clause does not. Even if
`omega_prep` were constructed, the `Xi` clause would additionally require lifted
and prepared states to use cuts of the **same** orbit representative — a
gauge-fixing assumption the corpus does not supply.

**What is derivable and feeds the missing step (C3).** The cut-change part
`[C_0, Xi]` is computable from the lifted algebra (checks B1, B3, B4). So **if**
the prepared state shares `Xi` (and `C_0`, the (H2) clause), the cut-side factors
cancel in the 327 reduction and the named missing step `dC^prep/deps|_0`
(327 row 17, L385) reduces to the state-change part. The `Xi` clause is the
remaining obstruction to using that cancellation.

**Ceiling (C8).** Even a full derivation here would **not** close Problem A: the
Missing-step passage records that "Neither sub-problem is part of the statement
of Assumption `ass:dictionary`, and the two do not meet the item by themselves"
(`appH` L3719-3721).

**What would remove the obstruction.** (1) A construction of the prepared state
on the lifted cut algebra, or a proof that the background dynamics prepares such
a state — gated on the matrix-to-continuum supply (route (a)), author-held and
not dispatchable within-core; and (2) a resolution of the orbit-representative
issue (a gauge-fixing, or a proof the dynamics picks the same representative as
the lifted state). Neither is dispatchable at the present HEAD.

**One scoped status sentence.** Avenue 1 is discharged as a bounded
corpus-absence-plus-orbit-representative obstruction: the `Xi` clause of the
shared-cut hypothesis remains gated on a construction of the prepared state on
the lifted cut algebra (or a proof the background dynamics prepares such a
state); Problem A remains `OPEN / CRITICAL PATH for the matrix-derived label /
PROGRAMME CONDITIONAL`, and no label, scope or completion claim changes.

---

## Target and status

**Problem.** Problem A (`sec:status-A`), label `ass:dictionary`. Avenue 1 of the
chain-4 head edge `A.route-b.lifted-versus-prepared-state-identification`, the
route-(b) sub-problem.

**Current status (re-read live from the problem-ledger appendix, `appH` L16-17):**
"Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion:
PROGRAMME CONDITIONAL." Corroborated by the 325/326 closers (`appH` L3627-3628,
L3695-3696). Unchanged by this package.

**Original target of Avenue 1** (`proposals/333-a-prepared-state-first-order-derivative/proposal-r2.md`
L305-313, read in full this pass, verbatim): "**Cut-level identification
sub-lemma** (most near-term positive data). Establish — as a lemma or a precise
obstruction — that the prepared state in the Darboux class shares the lifted cut
dressing (the 'shared cut' hypothesis above). The cut-change part `[C_0, Xi]` of
the state/cut split is computable from the lifted algebra, so a cut-matching
lemma feeds derivation-grade data into the missing step without requiring the
full `omega_prep`. *Success:* a cut-matching lemma, or a named obstruction to
it. *(This discharges the `Xi` clause of the shared-cut hypothesis; the density
clause remains conditional on the reading question per 331/332.)*" The frontier
promotion `post334_avenue1_promoted` (`reports/graph/frontier.yaml`) carries the
same text and the 334 gatekeeper's rank-first placement.

**Scope (fixed by the 333 record and both later gatekeeper reviews; NOT relaxed
here).** This avenue addresses the **`Xi` clause** of the third 327 hypothesis
only. The hypothesis as accepted reads "same cut dressing `Xi` **and** same
relabelling Jacobian density `W`" (327 `proposal-r4.md` row 15, L383: "**input**
(hypothesis); corpus support for state-independence at rows 10–11"). The density
`W` clause is conditional on the reading question (S)/(D-1) branch, gated
within-core with undischarge protocol-3(a) scan debt. **A cut-matching lemma on
`Xi` alone would NOT fully discharge (H3); this package makes no claim of
discharging the density clause, and does not.**

**Dependencies.** Avenue 1 is upstream-gated on the same supply as 333's named
missing step `dC^prep/deps|_0` (327 row 17, L385: "**unresolved** — the named
missing step; not computed") and 334's (H1)/(H2). Per the dependency loop
recorded by 333 and re-corroborated by 334, the route-(b) chain depends on
`omega_prep`, which depends on the matrix-to-continuum supply (route (a)), the
gating upstream problem, author-held and not dispatchable within-core. The four
(H1) relaxation routes (327 `proposal-r1.md` L191-197) all converge on that
supply; this package does not re-run them.

**Classification.** This package is **PROGRAMME-CONDITIONAL / diagnostic**. It
derives no step and closes nothing; it localises the `Xi`-clause gate and supplies
the structural analysis that distinguishes it from a bare corpus-absence
restatement.

---

## Source reading

**Digest + targeted reads.** No full scan of every `chapters/**/*.tex` file was
performed; this package changes no definition, assumption, scope statement or
status passage and ships no manuscript edit, so targeted reads are the
appropriate protocol. Read this pass:

- `chapters/appH-microscopic-proofs.tex` (pinned, sha256_16 `360180a3619eddab`,
  1,820,239 bytes, 10,981 CRLF lines, 0 bare LF — re-derived from live bytes by
  check A1 and re-confirmed this pass): L10-31 (Problem A ledger labels, L16-17),
  L2540-2609 (computable-class rotated state; Gaussian kernel `Q_{X,g}`;
  kernel-change record `delta Q = -Q_x delta P Q_x` at L2593), L2895-2934 (the
  `Xi` real/antisymmetric/bounded record at L2902; the state/cut split at
  L2909-2913), L3080-3114 (`C_0` = constant-block vacuum covariance at L3096),
  L3557-3735 (the 325 payload; the cut `1_{sigma^{-1}(R)}(J^Y)` at L3577; the
  lifted state quasi-free at L3598-3600; the identification-not-constructed
  record at L3602-3604; the two closers at L3627-3628 and L3695-3696; the
  orbit-covariance paragraph and the cut-depends-on-representative record at
  L3642-3643; the Jacobian-density orbit-invariance at L3653-3655; the ceiling at
  L3719-3721; the supply verdicts at L3734-3735), L4482-4495 (constant-block
  prepared state = vacuum, L4487-4489), L4960-4967, L6840-6855, L7108-7117 (the
  prepared-state mentions used for the absence audit).
- `chapters/ch17-agenda.tex` L680-759 (critical-path set; A/E placement; the
  "finished" criterion).
- `reports/ledger.md` L10415-10591 (the 333 and 334 by-slug records).
- `proposals/327-a-lifted-versus-prepared-state-identification/proposal-r1.md`
  L180-209 (fork analysis; (H1) routes (i)-(iv) at L191-197) and
  `proposal-r4.md` L370-399 (claim-table rows 13-17, 20), L400-600 (DRAFT
  conditional sub-lemma), L466-467, L551-564, L897, L933.
- `proposals/333-a-prepared-state-first-order-derivative/proposal-r2.md`
  L180-197 (the three hypotheses; the left-hand-side computability), L300-321
  (ranked avenues; avenue 1 at L305-313) and `review-r2.md` in full.
- `proposals/334-a-quasi-freeness-zeroth-order-matching/proposal-r1.md` and
  `review-r1.md` in full (the avenue-2 discharge, the pack-hygiene facts, the
  avenue-1 promotion, the "NOT a no-go" quote).
- `reports/graph/frontier.yaml` (the chain-4 head edge; `post334_avenue1_promoted`,
  `post334_avenue2_discharged`, `recommended_dispatch_post334`, `next_1`,
  `not_dispatchable_post334`; consulted, not edited).
- `reports/sme-scout-20261229-1113.md` (headers skimmed; its four routes — C_2
  spectral bound, four-leg reflected form at g^4, IKKT context, implementability
  — do not map onto this target, consistent with 333's note; triage only, never a
  derivation).

Digest status: `python scripts/make_digest.py --check` prints `DIGEST CURRENT`
at HEAD `cd4bc37`; `chapters/` is clean (`dirty-chapters: no`), so protocol 3(c)/3(d)
is not triggered. Per the standing note that `--check` is vacuous on this dirty
tree, every anchor and pin above was re-derived from live bytes (check A1 and the
grep pass this pass) rather than taken from the digest. No file was unreadable.

---

## Research and reasoning

### 1. The target and the gate structure

The 327 reduction (a conditional sub-lemma) reduces the first-order identification
`omega_lift = omega_prep` to covariance matching,
`dC^state_lift/deps|_0 = dC^state_prep/deps|_0`, conditional on three hypotheses
(named in words here to avoid the D8 rank-4 label collision):

- **(H1) quasi-free/differentiable:** `omega_prep` is quasi-free and its
  covariance is differentiable in `epsilon` near 0. Bounded as a corpus absence
  by 333 (the gating hypothesis; 327 row 13).
- **(H2) shared zeroth order:** the two states share the same covariance `C_0` at
  `epsilon = 0`. Bounded as an input the corpus never derives by 334 (327 row 14).
- **(H3) shared cut:** the two states carry the same cut dressing `Xi` **and**
  the same relabelling Jacobian density `W` (327 row 15). **This package attacks
  the `Xi` clause of (H3); the `W` clause stays conditional on the reading
  question per 331/332.**

The gate structure of the 327 reduction is now fully mapped per the accepted
packages: (H1) by 333, (H2) by 334, (H3) by avenue 1 (this package) and the
reading question. This package is the `Xi`-clause half of the (H3) gate.

### 2. The state/cut split and the cut-change part

The corpus record (`appH` L2909-2913): for every quasi-free state `omega_eps` on
`Pi` whose covariances `C_eps` are differentiable in `eps`, the state
`omega_eps o alpha_eps` on `A^J_R` has covariances `O_eps^T C_eps O_eps`
restricted to `R`, whose first-order change is the restriction of

```
dC_eps/deps|_{eps=0} + [C_0, Xi].
```

The two terms are:

- `dC_eps/deps|_0`: the **state-change** term — the covariance changes as the
  state changes — with the cut `1_R(J)` held fixed.
- `[C_0, Xi]`: the **cut-change** term — the cut is relabelled by the flow
  generated by `Xi` — with the state held fixed (`appH` L2913: "the sum of the
  change of the state with the cut held fixed and the change of the cut with the
  state held fixed").

The cut-change part `[C_0, Xi]` depends on the algebraic data `C_0` (the
zeroth-order covariance, `appH` L3096: "Let `C_0` be the covariance of the vacuum
of the constant block") and `Xi` (the cut-relabelling generator, `appH` L2902),
**not** on the state's dynamics. This is exactly the derivation-grade data the
avenue can supply without the full `omega_prep`: the cut-change part is
computable from the lifted algebra (checks B1, B3, B4). The left-hand side
`dC^state_lift/deps|_0` is likewise computable from the matrix theory via the
kernel-change record `delta Q = -Q_x delta P Q_x` (`appH` L2593), the resolvent
law and the state/cut split (333 `proposal-r2.md` L192-197).

### 3. The attempted positive derivation, and where it fails

**Attempt.** The corpus's own bridge is the constant-block reduction: at
`epsilon = 0` the lift reduces to the constant block and "the state prepared by
the half-space is the vacuum of the free fields of `G` on `Pi`"
(`appH` L4487-4489). The natural positive argument: the prepared state is
prepared by the background dynamics on the lifted algebra; the lifted cut is
`1_{sigma^{-1}(R)}(J^Y)` (`appH` L3577), the constant-block cut relabelled by
the symbol of the Darboux tuple; `Xi` generates that relabelling; therefore any
state on the lifted cut algebra — including the prepared state — has cut dressing
`Xi`, and the prepared cut-change `[C_0, Xi]` equals the lifted cut-change.

**Where it fails.** The argument requires the prepared state to *be* a state on
the lifted cut algebra. The corpus does not construct the prepared state: "The
identification of this state with the state prepared by the background dynamics
is not constructed here" (`appH` L3602-3604), and both closers record the same
absence (L3627-3628: "They do not construct the state prepared by the background
dynamics"; L3695-3696: "they do not construct the state prepared by the
background dynamics"). The only prepared-state constructions in the corpus are
the constant-block half-space vacuum (L4488, and the region at L4960-4967) and
the `ass:dictionary` Poisson-chart states (L6843, L6853, L7113) — none of which
is the Darboux-lift prepared state. The well-definedness precondition therefore
cannot be verified from the corpus. This is a **corpus absence**, not a
structural no-go.

**The constant-block bridge does not close it.** The constant-block reduction
shows that at `epsilon = 0` the prepared state (the vacuum) is a state on the
constant-block algebra, with trivial cut dressing. But for `epsilon != 0` the
prepared state is prepared by the background dynamics and the corpus does not
construct it; the constant-block reduction gives no information about the cut
dressing `Xi` on the non-constant background. By continuity one might *expect*
the prepared state to remain a state on the lifted algebra, but that expectation
is not a derivation, and the orbit-representative freedom below shows the lift is
not canonical.

### 4. The orbit-representative freedom (structural complication)

The orbit-covariance paragraph (`appH` L3636-3661) records that the construction
is well defined at every orbit point of the gauge orbit of the constant block,
but "the resulting cut depends on the representative" (L3642-3643). Under the
orbit shift `G -> G + lambda` the profile moves `b -> b - partial lambda`
(L3644-3645). Two consequences:

1. **The cut dressing `Xi` is orbit-representative-dependent.** Different
   representatives give different cuts (related by the orbit-shift transport),
   hence different `Xi`. The `Xi` clause requires the lifted state and the
   prepared state to use the **same** representative's cut — a gauge-fixing
   assumption the corpus does not supply.
2. **The relabelling Jacobian density `W` is orbit-invariant.**
   `div(theta_0 partial lambda) = 0` by antisymmetry of `theta_0` against the
   Hessian of `lambda` (`appH` L3653-3655), verified algebraically in check B2.
   So the density `W` clause of (H3) is orbit-independent, while the `Xi` clause
   is not. This is the precise sense in which the two clauses of (H3) are
   different objects (331/332), and why avenue 1 can be scoped to the `Xi` clause
   without touching the density clause.

The orbit-representative freedom is a genuine structural feature of the
construction, independent of the corpus absence; it would remain even if
`omega_prep` were constructed. But it is not a no-go: it is a complication
requiring a gauge-fixing assumption.

### 5. The precise obstruction

The `Xi` clause of (H3) is obstructed by two components:

1. **Corpus absence (primary).** The prepared state in the Darboux class is not
   constructed (`appH` L3602-3604, L3627-3628, L3695-3696). Without a
   construction its cut dressing cannot be computed or verified, and the
   well-definedness precondition (that the prepared state is a state on the
   lifted cut algebra) cannot be checked.
2. **Orbit-representative freedom (structural, secondary).** Even if the
   prepared state were constructed, the cut dressing `Xi` depends on the gauge
   orbit representative (`appH` L3642-3643), so the `Xi` clause requires lifted
   and prepared states to share a representative.

The primary obstruction is a **supply gap** (corpus absence), not a structural
no-go. No class bounds the existence of `omega_prep` or of the shared-cut
property. The secondary obstruction (orbit-representative freedom) is structural
but is a complication requiring a gauge-fixing assumption, not a proof of
impossibility.

### 6. What would remove the obstruction

1. **A construction of the prepared state on the lifted cut algebra** — this
   would resolve the corpus absence and allow the cut dressing to be computed.
   This is gated on the matrix-to-continuum supply (route (a)), the upstream gate
   for the whole route-(b) chain (the dependency loop recorded by 333 and
   re-corroborated by 334), author-held and not dispatchable within-core
   (`appH` L3734-3735; frontier `not_dispatchable_post334`).
2. **A resolution of the orbit-representative freedom** — a proof that the
   background dynamics prepares states on the lifted algebra with a canonical
   representative, or a gauge-fixing that picks the same representative as the
   lifted state.

Neither is dispatchable within-core at the present HEAD.

---

## Claim classification

| # | Claim | Class |
|---|-------|-------|
| C1 | The `Xi` clause of (H3) is not derivable as a positive lemma from the current corpus within the Darboux-lift class. | **Obstruction** (corpus-absence + orbit-representative freedom; explicitly NOT a no-go; no class bounds existence) |
| C2 | The cut dressing `Xi` is a property of the algebra's construction (the relabelling by the symbol), not of the state's dynamics; any state on the lifted cut algebra has cut dressing `Xi`. | **Established** (structural, from `appH` L2902, L3577) |
| C3 | The cut-change part `[C_0, Xi]` is computable from the lifted algebra (depends on `C_0` and `Xi`, not on the state's dynamics). | **Established** (algebraic; verified B1, B3, B4) |
| C4 | The relabelling Jacobian density `W` is orbit-invariant: `div(theta_0 partial lambda) = 0`. | **Established** (algebraic identity; verified B2; corpus record `appH` L3653-3655) |
| C5 | The cut dressing `Xi` depends on the gauge orbit representative. | **Established** (corpus record `appH` L3642-3643) |
| C6 | The prepared state in the Darboux class is not constructed in the corpus. | **Established** corpus-absence (`appH` L3602-3604, L3627-3628, L3695-3696; carries over 333's corpus-absence finding) |
| C7 | The `Xi` clause reduces to the well-definedness precondition (the prepared state is a state on the lifted cut algebra) plus the orbit-representative issue. | **Conditional** (analysis of the corpus structure, not a corpus sentence) |
| C8 | Even a full derivation of the `Xi` clause would not close Problem A. | **Established** (ceiling `appH` L3719-3721) |

---

## Proposed changes

**No manuscript edit.** Disposition by slug, consistent with 327-334 (each was
accepted by slug with no manuscript edit). `chapters/`, `bib/`, `figs/`, `code/`,
`agents/`, `.claude/`, build files, `reports/` and `MILESTONE.md` are untouched.
No payload, no splice, no compile certificate, no build: no candidate bytes
exist, so the right-margin scan and the Overfull-`\hbox`-above-2pt check are not
applicable.

The package ships no LaTeX, no bib entry, no generator. The 327 DRAFT
conditional sub-lemma (`proposal-r4.md` L541-577) remains the record's statement
of the reduction; this package localises the `Xi`-clause gate within it and
changes no text.

---

## Verification scripts

All under `proposals/335-a-cut-level-identification-sub-lemma/`. Deterministic,
no RNG, run as `python -I`, exit nonzero on any failure.

### `verify_335_r1.py` — 14 checks, 0 failures

Part A (corpus audit, 10 checks). Pins and exact records the analysis consumes,
read from the live bytes of the pinned HEAD; collapsed-whitespace search so
line-wrapped needles are found.

- A1: appH pin re-derived from live bytes (`bytes=1820239 sha256_16=360180a3619eddab CRLF=10981 bareLF=0`).
- A2: the lifted/prepared identification is not constructed (`appH` L3602-3604).
- A3: both closers record the prepared state is not constructed (`appH` L3627-3628, L3695-3696), count=2.
- A4: the constant-block prepared state is the vacuum (`appH` L4487-4489).
- A5: `C_0` is the constant-block vacuum covariance (`appH` L3096).
- A6: the state/cut split (`appH` L2909-2913).
- A7: the lifted state is quasi-free with the restricted covariance (`appH` L3598-3600).
- A8: the cut depends on the representative (`appH` L3642-3643).
- A9: the Jacobian density is orbit-invariant (`appH` L3653-3655).
- A10: the ceiling (`appH` L3719-3721).

Part B (algebraic content of the `Xi` clause, 4 checks).

- B1: the state/cut split `d/deps[O^T C O]|_0 = dC + [C_0, Xi]` (n=3 generic
  symbolic; corrupt control: wrong transpose gives the anticommutator).
- B2: the orbit invariance of the Jacobian density, `div(theta_0 partial lambda)=0`
  (n=4 generic antisymmetric `theta_0`, generic smooth lambda; corrupt control: a
  symmetric tensor gives a generically nonzero contraction, the tooth being the
  non-vanishing polynomial `6*S00*x0 + 4*S01*x1 + 2*S11*x0 + 2*S12 + 2*S22*x3 + 4*S23*x2`).
- B3: the cut-change part `[C_0, Xi]` is symmetric (n=3; corrupt control: a
  symmetric Xi makes it antisymmetric).
- B4: the shared-Xi cancellation (n=2; corrupt control: a different Xi on the
  prepared side leaves a nonzero residual).

Coefficient extraction is element-wise after expand (`_coeff`), avoiding the
`ImmutableDenseMatrix.coeff` silent-zero trap (334 gatekeeper F3). The
first-order truncation `O = I + eps Xi` is harmless for the first-order statement
(334 F4). Every guarded check carries an injected positive control that fires.

### Reproduction pack

```
cd proposals/335-a-cut-level-identification-sub-lemma
python -I verify_335_r1.py             # main; exit 0 iff all green
python -I verify_335_r1.py --selftest  # inject one error per guarded check
```

Expected invariant outputs (Python 3.11.9 / sympy 1.14.0):

- Main: `--- verify_335_r1: 14 checks, 0 failures ---`, exit 0. Key invariants:
  A1 `bytes=1820239 sha256_16=360180a3619eddab CRLF=10981 bareLF=0`; A3 `count=2`;
  B2 `contraction=0`; B3 `[C_0,Xi] symmetric=True`; B4 `holds=True`.
- Selftest: `--- selftest summary: 14 perturbations, 14 fired; 0 dead ---`, then
  `--- baseline after selftest: 14 checks, 0 failures ---`, exit 0.

Both outputs are byte-identical on re-run (deterministic). Captured at
`output_verify_335_r1.txt` (1,320 B, sha256_16 `3b5dbd58dcaefc62`) and
`output_selftest_335_r1.txt` (2,010 B, sha256_16 `90515c5eb1b540c9`). The pack is
`verify_335_r1.py` (16,959 B, sha256_16 `e59bd3673d1aec5e`). Symbolic output is a
check, not a proof.

---

## Decisions Taken

- **D1 (attempt the positive derivation before reporting the obstruction).** Per
  the author directive (2026-11-20, derivation-first) and the dispatch, the
  positive derivation (Section 3) was attempted before returning the obstruction.
  The attempt fails at the well-definedness precondition (the prepared state is
  not constructed), so the headline is the obstruction, with the structural
  analysis (C2, C7) as the positive content distinguishing it from a bare
  corpus-absence restatement. Rejected alternative: reporting a bare
  corpus-absence (a third of the same kind as 333/334), which would carry less
  information.
- **D2 (scope to the `Xi` clause only).** Fixed by the 333 record and both
  gatekeeper reviews; not relaxed here. The density `W` clause stays conditional
  on the reading question (S)/(D-1) branch. Rejected alternative: attempting the
  density clause, which is gated within-core with scan debt.
- **D3 (do not re-run the (H1) relaxation routes).** The four routes
  (327 `proposal-r1.md` L191-197) all converge on the matrix-to-continuum supply
  (route (a)), author-held and obstructed; the dependency loop is on record
  (333). This package attacks the `Xi` clause, which is dispatchable because its
  lifted-side data `[C_0, Xi]` is computable without the full `omega_prep`.
- **D4 (treat the orbit-representative freedom as a structural complication, not
  a no-go).** It is a genuine feature of the construction (`appH` L3642-3643) but
  requires only a gauge-fixing assumption, not a proof of impossibility.
  Recording it as a no-go would overclaim.
- **D5 (no label, scope or completion change).** Problem A stays
  `OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL`; no status sentence in this
  package asserts closure or discharge beyond the scoped statement above.

---

## Milestone assessment

**None (routine).** No MILESTONE.md trigger fires: (1) no step is derived;
(2) the result is explicitly not a no-go — no class bounds the existence of
`omega_prep` or of the shared-cut property; (3) no merged/accepted claim is shown
wrong (the 327 row-15 classification and the 333/334 records are confirmed, not
overturned); (4) no label change; (5) no structural or scope change.

---

## Status-label recommendation

The current critical-path set re-derived from `ch17-agenda.tex` L688-693 and
L720-752 is **A, B, C, D1, E, F, G-derived, N**; H, I, J are optional within
their stated scopes. This matches the problem-ledger appendix. Problem A remains
`Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion:
PROGRAMME CONDITIONAL.` **No status, priority or completion label is changed,
proposed or requested.**

---

## Author decision needed

**None.** The package derives no step, changes no label, and makes no structural
change. The obstruction is localised and the residual avenues are on the record.

---

## Remaining open step

To close the original target (a cut-matching lemma on the `Xi` clause), one would
need:

1. **A construction of the prepared state `omega_prep` on the lifted cut
   algebra** (resolving the corpus absence), or a proof that the background
   dynamics prepares such a state. This is gated on the matrix-to-continuum
   supply (route (a)), the upstream gate for the whole route-(b) chain.
2. **A resolution of the orbit-representative freedom**: a canonical
   representative for the lifted and prepared states, or a gauge-fixing that
   aligns them.

Until then, the `Xi` clause of (H3) stays an input hypothesis, the named missing
step `dC^prep/deps|_0` (327 row 17) stays named-missing, and sub-problem 1's
STATE clause stays OPEN.

---

## Special instructions for the gatekeeper

- **Scope limits.** This package addresses the `Xi` clause of (H3) only. It makes
  no claim about the density `W` clause (conditional on the reading question) and
  does not discharge (H3). Do not read the obstruction as discharging the full
  shared-cut hypothesis.
- **What must not be asserted.** (i) That the `Xi` clause is false — it is not
  derivable, not refuted. (ii) That this is a no-go — no class bounds existence.
  (iii) That Problem A is advanced or closed — the ceiling at `appH` L3719-3721
  holds. (iv) That the constant-block bridge closes the `Xi` clause — it does not
  (Section 3). (v) That the orbit-representative freedom is a no-go — it is a
  gauge-fixing complication.
- **What to re-check.** The corpus-absence anchors (A2, A3, A8, A9, A10) against
  live bytes; the orbit-representative record (`appH` L3642-3643) and the
  orbit-invariance record (`appH` L3653-3655); the algebraic checks B1-B4 and
  their corrupt controls (the B2 corrupt tooth is a generic non-vanishing
  polynomial, verified); the ceiling quote (`appH` L3719-3721); the 327 row-15
  spelling of (H3) and row-17 missing step, and the 333/334 records.
- **Distinctness from 333/334.** 333 bounded the computability of the
  first-order missing step `dC^prep/deps|_0` (row 17); 334 bounded the
  zeroth-order hypothesis (row 14) and discharged avenue 2. This package bounds
  the `Xi` clause of the shared-cut hypothesis (row 15), a distinct discharge,
  and supplies the structural analysis (C2, C7) and the
  orbit-representative/orbit-invariance distinction (C4, C5) that 333/334 did
  not. The gate structure of the 327 reduction is now fully mapped: (H1) by 333,
  (H2) by 334, (H3) `Xi` clause by this package, (H3) density clause by the
  reading question.