# Proposal 333-a-prepared-state-first-order-derivative, round 2

Target: the named missing step `dC^prep/deps|_0` — the first-order `epsilon`
derivative of the prepared state's covariance on the lifted algebra — on the
edge `A.route-b.lifted-versus-prepared-state-identification`
(`proposals/327-a-lifted-versus-prepared-state-identification/proposal-r4.md`
row 17, L385: "unresolved — the named missing step; not computed").

## Revision note (round 2)

Gatekeeper review-r1 verdict: ACCEPT WITH REQUIRED REVISIONS (review persisted
at `review-r1.md`). This round applies the required correction and takes both
recommended polishes. No new mathematics; no closure; the bounded-negative
framing (corpus-absence plus gate, not a no-go theorem) is unchanged; Problem A
stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL.

- **F1 (required) — applied verbatim per the gatekeeper's corrected snippet.**
  The third hypothesis of the 327 reduction (Section 1) now spells the accepted
  record: "the same cut dressing with generator `Xi` **and** the same
  relabelling Jacobian density `W`" (327 `proposal-r4.md` row 15, L383), with
  the 331/332 conditionality note on the density clause. Avenue 1 carries the
  appended scope note: the cut-level identification sub-lemma addresses the `Xi`
  clause; the density clause remains conditional on the reading question per
  331/332. Verified live: 327 row 15 and DRAFT L549-553; ledger 331
  (L10295-10347) and 332 (L10348-10414); 332 `review-r1.md` avenue 1 and 331
  `review-r2.md` avenue 1 (the within-core gate on the reading question). The
  word "density" occurred zero times in r1; it now occurs in the corrected
  bullet and the avenue-1 scope note.
- **F2 (recommended) — taken, via `verify_333_r2.py` (new file; the r1 files
  are untouched).** Check A3's detail string corrected to "325 closer" (the A3
  needle is the capital-T 325 closer, appH L3627); a case-correct A10 needle
  pins the 326 closer (lowercase "they", appH L3695, count=1 verified live);
  a sixth positive control covers A10. The claim-table evidence for C2 updated
  from "(A2, A3, 326 closer)" to "(A2, A3, A10)" so the proposal's references
  match the corrected pack. The r1 pack was re-run green (12/0) before the r2
  pack was built; the r1 files are left byte-intact (no pinned file edited in
  place).
- **F3 (recommended) — taken at both composite quotes.** The review cites
  L31-33 (Result item 2); the same composite phrasing also occurs in Section 2
  (L150-153), so both were corrected for coherence: the shared fragment is
  quoted with an unambiguous ellipsis and each closer's own closing wording is
  quoted separately — the 325 closer "and close nothing in Problem A"
  (L3627-3634), the 326 closer "or close anything in Problem A"
  (L3694-3700). Both wordings verified live against current bytes.
- **Re-run (round 2):** `verify_333_r2.py` main 13 checks / 0 failures, exit 0;
  selftest 6 perturbations, 0 dead controls, baseline 0 failures, exit 0.
  Outputs captured under this folder. Pin re-verified from live bytes:
  `appH` sha256(16) `360180a3619eddab`, 1,820,239 B. Digest re-checked:
  `DIGEST CURRENT`.

## Result

**A bounded negative, with a systematic route analysis and a derivation-first
ranked list of open avenues.** The named missing step `dC^prep/deps|_0` is
**not computable from the matrix theory and the corpus records at the pinned
HEAD** (`chapters/appH-microscopic-proofs.tex`, sha256(16) `360180a3619eddab`,
1,820,239 B), within the Darboux-lift class as stated. The precise block is a
**corpus-absence plus gate result, not a no-go theorem**: no class bounds the
existence of such a derivative, and the frontier record
(`reports/graph/frontier.yaml`, edge `A.route-b...`) is honoured — this is *not*
presented as an accepted bounded no-go.

The block, stated exactly:

1. The right-hand side of the 327 first-order identification is
   `dC^prep/deps|_0`, the first-order change of the **prepared** state's
   covariance. Computing it requires the prepared state `omega_prep` **in the
   Darboux-lift class** (first order in a nonconstant background gradient).
2. The corpus constructs **no** prepared state in that class. The 325 payload
   builds the *lifted* state (a Gaussian restriction) but records that "the
   identification of this state with the state prepared by the background
   dynamics is not constructed here" (L3602-3604), and both the 325 and 326
   payload closers record that they "do not construct the state prepared by the
   background dynamics ... and they do not derive Assumption `ass:dictionary`"
   (L3627-3634; L3694-3700), the 325 closer closing "and close nothing in
   Problem A" and the 326 closer "or close anything in Problem A".
3. The only prepared-state constructions in the corpus are gated: the
   constant-block half-space **vacuum** (L4487-4489, a constant background, not
   the Darboux-lift one) and the **Poisson-limit replica** state
   `Psi_minus(f) ~ exp(-Q_minus(f))` (L6843), which is "first order about a
   constant block" and lives in "the chart of the Poisson limit, which uses
   Assumption `ass:dictionary`" (L6853, L7113).
4. The matter sector that would source a *dynamical* preparation is
   unspecified: `S_matter` is "a symbolic placeholder that has never been
   specified" and the origin half of the Presentation-A carrier "has no candidate
   specified in the integrated corpus" (L3735).

The four relaxation routes for the quasi-freeness/differentiability hypothesis
of the 327 reduction (half-space Green's function; perturbative response;
symmetry/Ward identity; computable sector/truncation) are each gated on one of
these absences, and all four converge on a single upstream gate: the
**matrix-to-continuum supply** (the content of `ass:dictionary`), which is
route (a)'s obstructed target. A dependency loop is therefore exposed: the
missing step needs `omega_prep`; `omega_prep` needs the dictionary/matter supply;
the dictionary derivation (route (a)) is itself obstructed at the carrier.

**No positive derivation of `dC^prep/deps|_0` is available from the current
corpus**, and none is asserted. Problem A is untouched and remains OPEN.

## Target and status

- **Problem:** A (infrared dictionary, `ass:dictionary`), label
  `sec:status-A` (`chapters/appH-microscopic-proofs.tex` L12-24).
- **Exact current status/priority (verbatim, L16-17):** "Status: OPEN.
  Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME
  CONDITIONAL."
- **Original target (L17-22):** "the Problem A item of
  Section~`sec:ch17-done`: Assumption~`ass:dictionary` derived, or the chains of
  the other critical-path problems re-derived without invoking it. Neither is
  achieved; the general matrix-to-modular map, a sub-problem of the second for
  the chains that use the algebra of Definition~`def:rhoD`, remains unproved."
- **The named missing step (this package):** `dC^prep/deps|_0`, recorded
  unresolved at 327 `proposal-r4.md` row 17 (L385). It is the right-hand side of
  the 327 first-order covariance-matching sub-lemma
  `dC^state_lift/deps|_0 = dC^state_prep/deps|_0`.
- **Edge:** `A.route-b.lifted-versus-prepared-state-identification`
  (`reports/graph/frontier.yaml`), rank 1 of the chain-4 queue, head of
  `recommended_dispatch_post330_331_332slug`.
- **Classification:** PROGRAMME-CONDITIONAL (route (b) sub-step). This package
  neither derives the step nor closes Problem A; it records what blocks it and
  ranks the avenues that could unblock it.

## Source reading

**Digest + targeted reads** (not a full scan; no definition, assumption, scope
statement or status passage is changed by this package, so a full scan is not
triggered).

**Round 2 additions** (this revision): `review-r1.md` read in full; the records
the corrections consume re-verified live against current bytes — 327
`proposal-r4.md` row 15 (L383) and the DRAFT snippet (L549-553), ledger records
331 (L10295-10347) and 332 (L10348-10414), 332 `review-r1.md` avenue 1 and 331
`review-r2.md` avenue 1 (the within-core gate on the reading question), and the
two payload closers (L3627-3634, L3694-3700); `scripts/make_digest.py --check`
re-run: `DIGEST CURRENT`; the `appH` pin re-derived from live bytes by the r2
pack (check A1).

**Round 1** (carried):

- `scratch/digest.md`: DIGEST CURRENT at head `2de51a3`; `chapters` clean;
  `appH` sha256(16) `360180a3619eddab`; `ch17` `d21372c7cf796f05`. The `appH`
  pin was re-derived from live bytes by the verification pack (check A1) and
  matches.
- Read in full or in targeted ranges: `chapters/appH-microscopic-proofs.tex`
  L10-31 (Problem A ledger label and target); L2575-2619 (gauge term of the
  Gaussian kernel; kernel-change record `delta Q = -Q_x delta P Q_x`, L2593);
  L2880-2929 (slice/momenta/state on the range of `P_omega`; state/cut split);
  L3557-3634 (325 payload, Darboux-class lift; ingredient (iv) State, L3598-3604;
  closer L3627-3634); L3636-3700 (326 payload, orbit covariance; closer
  L3694-3700); L3702-3732 (Missing step paragraph, routes (a)/(b));
  L3734-3735 (route (a) supply verdicts and the bounded obstruction to the
  Presentation-A carrier; `S_matter` placeholder; the rank-4 hypotheses, spelled
  out in words there); L4484-4493 (constant-block half-space vacuum);
  L5089-5098 (Problem B prepared-state identification "is an input");
  L6840-6853 and L7110-7116 (Poisson-limit prepared state and its
  `ass:dictionary` chart clause).
- `chapters/ch17-agenda.tex` L690-769 (completion criterion `sec:ch17-done`;
  critical-path set A, B, C, D1, E, F, G-derived, N; Problem A item 1).
- `reports/ledger.md` (by-slug records for 327-332; LF line numbering).
- `reports/graph/frontier.yaml` (edge record for
  `A.route-b.lifted-versus-prepared-state-identification`; `missing_inputs`;
  `prior_attempts`; `lead_for_researcher` success criterion).
- `proposals/327-.../proposal-r4.md` (row 17; claims 1-24; D8 caveat),
  `proposal-r1.md` (the four relaxation routes for the quasi-freeness
  hypothesis); `proposals/331-.../review-r2.md` and
  `proposals/332-.../review-r1.md` (ranked avenues; 332 review ranks the named
  missing step as the clearest positive-aimed target on the chain-4 queue).
- `reports/sme-scout-20261229-1113.md`: its four routes (C_2 spectral bound;
  four-leg reflected form at g^4; IKKT context; implementability) do not map
  onto this target; noted and moved on, per dispatch.

## Research and reasoning

### 1. Where the missing step sits

The 327 reduction (a conditional sub-lemma) reduces the first-order
identification `omega_lift = omega_prep` to covariance matching,
`dC^state_lift/deps|_0 = dC^state_prep/deps|_0`, conditional on three hypotheses
(spelled out here in words to avoid the label collision noted below):

- **(quasi-free/differentiable)** the prepared state is quasi-free and its
  covariance is differentiable in `epsilon` near `epsilon = 0`;
- **(shared zeroth order)** the two states share the same covariance `C_0` at
  `epsilon = 0`;
- **(shared cut)** the two states carry the same cut dressing with generator
  `Xi` **and** the same relabelling Jacobian density `W` (the accepted 327
  record's third hypothesis; per 331/332 the density clause is a distinct
  object whose sharing is conditional on the reading question (S)/(D-1)
  branch, which is gated within-core, so avenue 1 below addresses the `Xi`
  clause).

The **left-hand side** `dC^state_lift/deps|_0` is computable from the matrix
theory: it is `-Q_0 (delta D_X + delta g) Q_0` restricted to the lifted algebra,
via the kernel-change record `delta Q = -Q_x delta P Q_x` (L2593), the resolvent
law `d/deps (M_0 + eps V)^{-1}|_0 = -Q_0 V Q_0`, and the state/cut split
`d/deps [O^T C O]|_0 = dC/ds|_0 + [C_0, Xi]`. The verification pack re-verifies
these three algebraic facts (checks B1-B3). The **right-hand side**
`dC^state_prep/deps|_0` is the named missing step.

### 2. What the corpus constructs, and what it does not

A corpus audit (checks A2-A10) establishes:

- The 325 payload **does** construct the lifted state: "The lifted state is the
  restriction of the Gaussian kernel about X to the lifted algebra, quasi-free
  with the restricted covariance" (L3598-3600). But it records that "the
  identification of this state with the state prepared by the background
  dynamics is **not constructed here**" (L3602-3604).
- Both payload closers record the same absence: they "do not construct the state
  prepared by the background dynamics ... and they do not derive
  Assumption~`ass:dictionary`" (L3627-3634; L3694-3700), the 325 closer
  continuing ", and close nothing in Problem A" and the 326 closer
  "or close anything in Problem A".
- The **only** prepared-state constructions in the corpus are:
  - the **constant-block** half-space vacuum, "the state prepared by the
    half-space is the vacuum of the free fields of G on Pi" (L4487-4489) — a
    constant background, not the Darboux-lift (nonconstant, first-order in
    gradient) background of the target;
  - the **Poisson-limit replica** state, "the state prepared by the Gaussian
    integral over H_minus is Psi_minus(f) ~ exp(-Q_minus(f))" (L6843) — but this
    is "first order about a constant block" and the wedge "is a region of the
    chart of the Poisson limit, **which uses Assumption `ass:dictionary`**"
    (L6853, L7113).
- The matter sector that would source a dynamical preparation is unspecified:
  `S_matter` is "a symbolic placeholder that has never been specified," and the
  origin half of the Presentation-A carrier "has no candidate specified in the
  integrated corpus" (L3735).

### 3. The four relaxation routes, each gated

327 `proposal-r1.md` named four routes to supply the
quasi-free/differentiable hypothesis. Each is gated:

- **Route (i), half-space Green's function.** The half-space prepared state is
  the constant-block vacuum (L4487-4489) or the Poisson-limit replica (L6843).
  Both are constant-block; the Poisson chart uses `ass:dictionary` (L6853). The
  Darboux-lift prepared state is not a half-space vacuum of this type. **Gated on
  `ass:dictionary` / wrong background.**
- **Route (ii), perturbative response.** A linear-response computation of
  `dC^prep/deps|_0` needs `omega_prep` to respond; `omega_prep` is not
  constructed (L3602-3604) and the matter sector sourcing the response is a
  placeholder (L3735). **Gated.**
- **Route (iii), symmetry/Ward identity.** A dictionary-free Ward identity could
  in principle fix `dC^prep/deps|_0`. The first-law identity is established
  (Problem B), but its prepared-state identification "is an input" (L5093-5095);
  the replica Ward identity's prepared-state chart uses `ass:dictionary`
  (L6853, L7113). **Gated.**
- **Route (iv), computable sector/truncation.** The corpus records no truncation
  for the Darboux-class prepared state, and the matter sector is a placeholder
  (L3735). **Gated.**

### 4. The single upstream gate, and the dependency loop

All four routes converge on one gate: `omega_prep` is a **dynamical** object
(prepared by the background dynamics), and its continuum covariance is gated on
the **matrix-to-continuum map** — the content of `ass:dictionary` — which is
route (a)'s obstructed target. The route (a) supply verdicts (L3734-3735) record
that the carrier, a dynamical continuum limit, and the kinetic-sign datum all
remain missing. This exposes a dependency loop:

```
dC^prep/deps|_0  ->  omega_prep  ->  matrix-to-continuum supply (ass:dictionary)
                                              |
                          route (a) derivation of the supply  ->  OBSTRUCTED at the carrier (L3735)
```

Per the derivation-first dispatch priority, where a missing step is gated on an
upstream problem, the upstream gating problem should be attacked first. Here the
upstream problem is route (a)'s supply. **The finding that transfers there:** the
corpus-absence record (`omega_prep` not constructed) and the gate analysis (every
prepared-state construction invokes `ass:dictionary`) show that route (a)'s
supply gates not only the Presentation-A carrier but the prepared state itself;
this strengthens the case that route (a) is the upstream gate for the whole
route-(b) chain that uses `def:rhoD`.

### 5. The bounded negative, and its exact scope

The headline is therefore a **bounded negative**: within the stated Darboux-lift
class and the current corpus, `dC^prep/deps|_0` is not computable because its
input (`omega_prep`) is not constructed and every available construction is
gated on `ass:dictionary` or the unspecified matter sector.

What this does **not** claim:

- It does **not** claim no such derivative exists. No class bounds it; the
  frontier record is explicit that this "is NOT an accepted bounded no-go and no
  class bounds it." This is a corpus-absence plus gate result.
- It does **not** close Problem A, which remains OPEN, CRITICAL PATH, PROGRAMME
  CONDITIONAL.
- It respects the ceiling at L3719-3721: even a full derivation of
  `dC^prep/deps|_0` would not close Problem A, because the two sub-problems of
  route (b) "do not meet the item by themselves."
- It carries the **D8 caveat**: the three hypotheses of the 327 reduction are
  spelled out in words above, never by the bare labels "(H1)-(H3)", which collide
  with the corpus rank-4 hypotheses "(H1)-(H4)" at L3735.

### 6. Ranked open avenues (derivation-first)

Ranked so that avenues whose exploration could yield **positive
derivation-grade data** for a named missing step come first. Avenues whose only
plausible outcome is the same no-go in a further named class are on the record at
the bottom and are not proposed as the next package while anything positive-aimed
is open.

1. **Cut-level identification sub-lemma** (most near-term positive data).
   Establish — as a lemma or a precise obstruction — that the prepared state in
   the Darboux class shares the lifted cut dressing (the "shared cut" hypothesis
   above). The cut-change part `[C_0, Xi]` of the state/cut split is computable
   from the lifted algebra, so a cut-matching lemma feeds derivation-grade data
   into the missing step without requiring the full `omega_prep`. *Success:* a
   cut-matching lemma, or a named obstruction to it. *(This discharges the `Xi`
   clause of the shared-cut hypothesis; the density clause remains conditional
   on the reading question per 331/332.)*
2. **Quasi-freeness + zeroth-order-matching sub-lemma.** Establish that
   `omega_prep` is quasi-free and differentiable with `C_0(epsilon=0)` equal to
   the lifted `C_0` (the "quasi-free/differentiable" and "shared zeroth order"
   hypotheses). This is the upstream gate for the whole 327 reduction. *Success:*
   a quasi-freeness/matching lemma, or obstruction.
3. **Dictionary-free response identity.** A reflection/gauge Ward identity
   constraining `dC^prep/deps|_0` that does not invoke `ass:dictionary`. *Success:*
   a dictionary-free identity, or a proof that every available identity invokes
   the dictionary (which would convert avenue 3 into a precise obstruction).
4. **[On the record, not next] Universal matter-sector bound.** A bound on the
   matter contribution to `dC^prep/deps|_0` over a named class of matter sectors.
   Since `S_matter` is a placeholder (L3735), the only plausible outcome is a
   bound in a not-yet-named class; recorded at the bottom per the derivation-first
   directive.

Avenues 1-3 all require some knowledge of `omega_prep` and are therefore gated on
the same upstream supply; this is stated honestly rather than hidden. Avenue 1 is
the recommended next package because it is the narrowest positive-aimed target
and is the frontier's own success criterion ("a derivation-grade identification
or a precise sub-lemma").

## Claim classification

| # | Claim | Class |
|---|-------|-------|
| C1 | The 327 left-hand side `dC^lift/deps|_0` is computable (resolvent + state/cut split + kernel-change). | **Established** (verified B1-B3; corpus A9) |
| C2 | The corpus constructs no prepared state in the Darboux-lift class. | **Established** corpus-absence (A2, A3, A10) |
| C3 | The only corpus prepared-state constructions are constant-block and/or gated on `ass:dictionary`. | **Established** corpus-absence (A4, A6, A7) |
| C4 | The matter sector sourcing a dynamical preparation is unspecified. | **Established** corpus-absence (A8) |
| C5 | The four relaxation routes are each gated on `ass:dictionary` / matter specification. | **Conditional** (derived from C2-C4 + route definitions) |
| C6 | All four routes converge on the matrix-to-continuum supply, route (a)'s obstructed target. | **Conditional** (the gate conclusion) |
| C7 | `dC^prep/deps|_0` is not computable from the current corpus within the Darboux-lift class. | **Bounded negative** (corpus-absence + gate; NOT a no-go theorem; no class bounds existence) |

## Proposed changes

**No manuscript edit. Disposition by slug**, consistent with 327-332 (each was
ACCEPTED and recorded by slug with no `chapters/` edit and no ledger ordinal
consumed; the next free ledger ordinal remains 234 and the next proposal ID 334).
This package changes no definition, assumption, scope statement or status
passage, so no full scan is triggered and no LaTeX payload is shipped. The result
is recorded here for the gatekeeper and orchestrator; if a later integration
wishes to place a scoped paragraph in `chapters/appH-microscopic-proofs.tex`
next to the Problem A ledger section, that is a separate integration decision and
would require its own anchor-verified payload and compile certificate.

Stale passages: none. No existing equation or claim is contradicted; the
frontier's "NOT an accepted bounded no-go" record is preserved verbatim in scope.

## Verification scripts

- **Script (round 2, current):** `proposals/333-a-prepared-state-first-order-derivative/verify_333_r2.py`
- **Captured output (main):** `proposals/333-a-prepared-state-first-order-derivative/output_verify_333_r2.txt`
- **Captured output (selftest):** `proposals/333-a-prepared-state-first-order-derivative/output_selftest_333_r2.txt`
- **Round 1 pack (intact; re-run green 12/0 before the r2 pack was built, then
  superseded as the current pack):** `verify_333_r1.py`,
  `output_verify_333_r1.txt`, `output_selftest_333_r1.txt`

What it checks:

- **Part A (A1-A10), corpus pins and records.** A1 re-derives the `appH` pin
  (sha256(16) `360180a3619eddab`, 1,820,239 B) from live bytes. A2-A10 assert
  the presence of the exact corpus records the bounded negative consumes (the
  "not constructed" clauses, the 325 closer (A3, capital-T needle) and the 326
  closer (A10, case-correct lowercase needle), the constant-block vacuum, the
  Problem B input clause, the Poisson-limit prepared state, the
  `ass:dictionary` chart clause, the `S_matter` placeholder, and the
  kernel-change shape), using collapsed-whitespace search so line-wrapped
  needles are found.
- **Part B (B1-B3), the lifted-state (left-hand-side) algebra.** B1 the resolvent
  law `(M_0+eps V)(Q_0 - eps Q_0 V Q_0) - I = -eps^2 V Q_0 V Q_0` (O(eps)
  residual vanishes, O(eps^2) equals `-V Q_0 V Q_0`); B2 the state/cut split
  `d/deps[O^T C O]|_0 = dC/ds|_0 + [C_0, Xi]` for antisymmetric `Xi`; B3 the
  cut-factor cancellation in the matching difference.

**Reproduction pack** (run from the repository root):

```
python -I proposals/333-a-prepared-state-first-order-derivative/verify_333_r2.py
python -I proposals/333-a-prepared-state-first-order-derivative/verify_333_r2.py --selftest
```

Expected invariant outputs:

- Main: `--- summary: 13 checks, 0 failures ---`, exit code 0.
- Selftest: six controls, each `FIRED ... FAIL as expected; others green`
  (`hash`->A1, `A2`->A2, `A7`->A7, `signB1`->B1, `symB2`->B2, `A10`->A10), then
  `--- selftest summary: 6 perturbations, 0 dead controls; baseline 0 failures ---`,
  exit code 0.

The two algebraic teeth are injected errors that must fire: `signB1` flips the
sign of the resolvent correction, leaving an O(eps) residual `2 V Q_0 != 0` so
B1 fails; `symB2` uses the wrong transpose (`O^T = I + eps Xi`, as if `Xi` were
symmetric), producing the anticommutator `{C_0, Xi}` instead of the commutator so
B2 fails. Environment: Python 3.11.9, sympy 1.14.0, `-I` isolated mode, no RNG.

## Decisions Taken

- **D1. Deliverable is the bounded negative, not a derivation.** After
  independently working all four relaxation routes for the
  quasi-free/differentiable hypothesis, each is gated on `ass:dictionary` or the
  unspecified matter sector (Section 3). No positive derivation of
  `dC^prep/deps|_0` is available from the corpus, so the honest deliverable is the
  bounded negative with a derivation-first ranked avenue list. *Rejected
  alternative:* inserting the matching condition as an assumption and "computing"
  the right-hand side from the left-hand side — that re-states the missing step as
  an input, which dispatch constraint (1) forbids.
- **D2. Frame as corpus-absence + gate, not a no-go.** The frontier record states
  this edge "is NOT an accepted bounded no-go and no class bounds it." The result
  is therefore scoped as a corpus-absence plus gate result bounded by the stated
  Darboux-lift class, never as a theorem that no such derivative exists. This
  honours constraint (2) (do not repeat a rejected route) and the author directive
  that a no-go is a fork, not a stop.
- **D3. Disposition by slug, no manuscript edit.** Consistent with 327-332 and
  with the fact that no status/label/scope changes here. Avoids consuming a ledger
  ordinal and avoids an anchor-verified payload that carries no manuscript change.
- **D4. Spell hypotheses in words (D8 caveat).** The three 327-reduction
  hypotheses are written out in words, never as bare "(H1)-(H3)", to avoid
  collision with the corpus rank-4 hypotheses "(H1)-(H4)" at L3735.
- **D5. Do not chase the gated items.** The reading question (S) and the
  (L-1)/(L-2)/N3 items are gated elsewhere (STRUCTURAL, within-core route) and are
  not pursued, per dispatch constraint (3).
- **D6. One derivation chain.** The package keeps to a single chain (the
  missing-step block and its gate); the four ranked avenues are recorded for the
  orchestrator but only avenue 1 is recommended as the next package, to stay
  within the context/evidence boundary.
- **R2-1. F1 applied verbatim (the gatekeeper's corrected snippet).** The third
  hypothesis now spells both clauses of the accepted 327 record (`Xi` and the
  relabelling Jacobian density `W`), with the 331/332 conditionality note, and
  avenue 1 is scoped to the `Xi` clause. *Alternative rejected:* correcting only
  the bullet without the avenue-1 scope note — the review requires both, since
  the incomplete spelling propagated into avenue 1's stated scope.
- **R2-2. F2 taken via a new pack, by both routes.** `verify_333_r2.py` corrects
  A3's detail string to "325 closer" AND adds a case-correct A10 needle pinning
  the 326 closer, with a sixth positive control; the r1 pack is left byte-intact
  (no pinned file edited in place). *Alternative rejected:* the
  detail-string-only fix — the bounded negative consumes both closers (C2 cites
  L3627-3634 and L3694-3700), so the 326 closer should be pinned, not merely
  relabelled.
- **R2-3. F3 taken at both composite quotes.** The review cites L31-33; the same
  composite phrasing also occurs in Section 2 (L150-153), so both were corrected
  for coherence: the shared fragment is quoted with an unambiguous ellipsis and
  each closer's own closing wording is quoted separately. *Alternative rejected:*
  fixing only the cited location and leaving the parallel passage carrying the
  325 phrasing under a both-closers label.

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger applies. This package records a bounded
negative and a route analysis on a critical-path sub-step; it derives no central
step, closes no missing link, and changes no status. It is not a candidate
breakthrough. It does, however, expose a dependency loop (missing step ->
`omega_prep` -> matrix-to-continuum supply -> obstructed route (a)) that the
orchestrator should weigh when ordering the chain-4 queue: the upstream gating
problem is route (a)'s supply, and the corpus-absence finding transfers there.

## Status-label recommendation

The current critical-path list, re-derived from `ch17-agenda.tex`
(`sec:ch17-done`) and the problem-ledger appendix, is A, B, C, D1, E, F,
G-derived, N. **No affected labels; no change recommended.** Problem A remains
OPEN, CRITICAL PATH for the matrix-derived label, PROGRAMME CONDITIONAL, exactly
as recorded at L16-17. This package makes no label edit.

## Author decision needed

**None.** The bounded negative and the ranked avenues involve no core change, no
scope change and no label change. The choice of which ranked avenue to dispatch
next (avenue 1 recommended) is an orchestrator routing decision, not an author
decision.

## Remaining open step

To close the **original target** (Problem A: derive `ass:dictionary`, or
re-derive the critical-path chains without it), the following would still be
needed; none is achieved here:

1. A construction (or a precise obstruction) of the prepared state `omega_prep`
   in the Darboux-lift class **without** invoking `ass:dictionary` — i.e. avenue
   1 or 2 above — which would supply `dC^prep/deps|_0` or bound it.
2. Independently, the route (a) supplies (Hilbert space, Weyl map, continuum
   limit, order-by-order error, Presentation-A carrier) that the supply verdicts
   (L3734-3735) record as missing or obstructed.
3. Even with 1 and 2, the ceiling at L3719-3721 holds: the two sub-problems of
   route (b) "do not meet the item by themselves," so closing `dC^prep/deps|_0`
   alone does **not** close Problem A.

For **this package's sub-target** (the named missing step), the remaining open
step is exactly avenue 1: a cut-level identification lemma (or a named
obstruction), which is the narrowest positive-aimed target and the frontier's own
success criterion.

## Special instructions for the gatekeeper

- **Scope limit.** This is a bounded negative, not a derivation. Do not read it as
  a proof that `dC^prep/deps|_0` does not exist; no class bounds it. The claim is
  corpus-absence plus gate, bounded by the stated Darboux-lift class.
- **Do not assert closure.** Problem A remains OPEN / CRITICAL PATH / PROGRAMME
  CONDITIONAL. Nothing here closes it, and the ceiling at L3719-3721 is preserved.
- **Round-2 changes to re-check.** (i) F1 — the shared-cut bullet now matches
  the accepted 327 record (row 15: `Xi` **and** the relabelling Jacobian density
  `W`) and avenue 1 carries the scope note; confirm no other passage still
  spells the third hypothesis as `Xi` alone. (ii) F2 — re-run
  `verify_333_r2.py` (main 13/0; selftest 6/6 controls fire, baseline 0
  failures); confirm A3's label now says "325 closer" and A10 pins the 326
  closer (lowercase needle, count=1); confirm the r1 files are byte-intact.
  (iii) F3 — confirm both composite quotes now carry each closer's own closing
  wording and that no third composite quote remains.
- **Re-derive the three algebraic facts** B1-B3 independently of the script
  (resolvent law, state/cut split, cut cancellation); the script is a check, not a
  proof.
- **Check the D8 caveat.** Confirm the three 327-reduction hypotheses are spelled
  out in words everywhere and never collide with the corpus rank-4 "(H1)-(H4)" at
  L3735.
- **Check the frontier-consistency clause.** Confirm the package does not upgrade
  the edge to an "accepted bounded no-go"; the frontier record
  ("NOT an accepted bounded no-go and no class bounds it") is preserved.
- **Line citations** in this proposal were re-derived from live bytes at the
  pinned HEAD (A2 L3602-3604; A3 L3627-3634 and A10, the 326 closer, L3694-3700;
  A4 L4487-4489; A5 L5093-5095; A6 L6843; A7 L6853/L7113; A8 L3735; A9 L2593). If
  the tree has moved, re-anchor before any integration.