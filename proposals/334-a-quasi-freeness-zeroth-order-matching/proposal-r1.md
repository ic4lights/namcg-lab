# Proposal 334-a-quasi-freeness-zeroth-order-matching, round 1

## Result

Avenue 2 of the chain-4 head edge `A.route-b.lifted-versus-prepared-state-identification` — the
**quasi-freeness + zeroth-order-matching sub-lemma** — **does not land** as a positive derivation on the
current corpus. The outcome is a **precise obstruction**, not a no-go theorem:

- The **shared-zeroth-order hypothesis (H2)** — that the lifted and prepared states share the same
  covariance `C_0` at `epsilon = 0`, i.e. that the lifted `C_0` (the restriction of the matrix-model
  Gaussian kernel `Q_{X,g}` about `X`) is *identified* with the prepared `C_0` (the constant-block vacuum
  covariance) — is **an input (hypothesis), not a derived fact**. The 327 package that set up the reduction
  classifies exactly this identification as `input` in its own claim table (row 14,
  `proposals/327-.../proposal-r4.md` L382): only the constant-block *support* is corpus-anchored
  (`appH` L4487-4489); "the *identification* is part of (H2), not notation." No corpus record derives the
  identification (checks A2-A10; a targeted search for any Gaussian-kernel-to-vacuum identification
  returns zero hits).
- The **quasi-free/differentiable hypothesis (H1)** — that `omega_prep` is quasi-free with
  `epsilon`-differentiable covariances — **requires `omega_prep` to be constructed in the Darboux-lift
  class**, which the corpus explicitly records as *not constructed* (`appH` L3602-3604, L3627, L3695). The
  327 claim table classifies (H1) as `unresolved — the corpus absence; the gating hypothesis` (row 13,
  L381).

Both target hypotheses are therefore gated on the same upstream supply that gates 333's routes (i)-(iv):
the matrix-to-continuum supply (route (a)) / `ass:dictionary`, or a direct construction of `omega_prep`.
The obstruction is a **corpus-absence + gate** result. **No class bounds the existence** of `omega_prep`
or of the identification, so this is **not** a structural no-go.

The algebraic backbone of the 327 reduction — the resolvent law (B1), the state/cut split (B2), and the
shared-cut cancellation (B3) — is re-verified sound (13/13 checks green, 13/13 positive controls fire).
The obstruction is therefore about the **hypotheses**, not the algebra.

Even a full derivation here would **not close Problem A**: the missing-step paragraph records that neither
route-(b) sub-problem "is part of the statement of `ass:dictionary`, and the two do not meet the item by
themselves" (`appH` L3719-3721).

**One scoped status sentence.** Avenue 2 is discharged as a bounded, corpus-absence obstruction: the
quasi-freeness and shared-zeroth-order hypotheses of the 327 reduction remain gated on the upstream
matrix-to-continuum supply; Problem A remains OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL, and no label,
scope or completion claim changes.

## Target and status

- **Problem:** A (the infrared dictionary), label `ass:dictionary`. The chain-4 head edge
  `A.route-b.lifted-versus-prepared-state-identification`, route-(b) sub-problem.
- **Current status (problem-ledger entry, `appH` L12-24, `\section{Problem A: infrared dictionary}`,
  `\label{sec:status-A}`, ledger label at L15-24):** "Status: OPEN. Priority: CRITICAL PATH for the
  matrix-derived label. Completion: PROGRAMME CONDITIONAL." Corroborated by the 325/326 closers
  (`appH` L3633-3634, L3699-3700). Unchanged by this package.
- **Original target of avenue 2** (333 `proposal-r2.md` L314-318, re-read live): "Establish that
  `omega_prep` is quasi-free and differentiable with `C_0(epsilon=0)` equal to the lifted `C_0` (the
  'quasi-free/differentiable' and 'shared zeroth order' hypotheses). This is the upstream gate for the
  whole 327 reduction. *Success:* a quasi-freeness/matching lemma, or obstruction."
- **Provenance of the dispatch:** 333 `review-r2.md` L53 ranks avenue 2 as its rank 1 ("the more upstream
  route-(b)-side target", attacking (H1) which "the corpus itself names as gating" plus zeroth-order
  matching (H2)), and L60 leans avenue 2 "on upstream-gating grounds". The 333 package was ACCEPTed
  (`review-r2.md` L3) with disposition by slug and "next proposal ID 334".
- **Dependencies:** avenue 2 is upstream-gated on the same supply as 333's named missing step
  `dC^prep/deps|_0` (327 row 17, `unresolved — the named missing step`). Per the dependency loop recorded
  by 333, the route-(b) chain depends on `omega_prep`, which depends on the matrix-to-continuum supply
  (route (a)), the gating upstream problem.
- **Classification:** this package is **PROGRAMME-CONDITIONAL / diagnostic**. It derives no step and
  closes nothing; it localises the zeroth-order gate.

## Source reading

**Digest + targeted reads.** I did not perform a full scan of every `chapters/**/*.tex` file; this package
changes no definition, assumption, scope statement or status passage, so targeted reads are the appropriate
protocol. Files/ranges read:

- `chapters/appH-microscopic-proofs.tex` (pinned, sha256_16 `360180a3619eddab`, 1,820,239 bytes, 10,981
  CRLF lines, 0 bare LF — re-derived from live bytes by check A1): L10-27 (Problem A ledger label),
  L2575-2596 (Gaussian kernel `Q_{X,g}` and the kernel-change record), L2906-2914 (state/cut split),
  L3092-3101 (`C_0` = constant-block vacuum covariance), L3590-3634 (325 payload ingredient (iv) State and
  closer), L3690-3700 (326 closer), L3700-3735 (missing-step paragraph and route-(a) supply verdicts),
  L4482-4495 (constant-block prepared state = vacuum).
- `proposals/327-a-lifted-versus-prepared-state-identification/proposal-r4.md` L376-391 (claim-table rows
  13, 14, 17).
- `proposals/333-a-prepared-state-first-order-derivative/proposal-r2.md` L175-244, L297-334 (the three
  hypotheses, the corpus audit, the four relaxation routes, the ranked avenues).
- `proposals/333-a-prepared-state-first-order-derivative/review-r2.md` L3, L51-64 (verdict, avenue
  ranking, disposition).
- `reports/graph/frontier.yaml` (edge state; consulted, not edited).

Digest status: the run digest was reported CURRENT at the pinned head in the prior round; per the standing
note that `make_digest --check` is vacuous on this dirty tree, I re-derived the `appH` pin from live bytes
(check A1) rather than relying on the digest. No unreadable files.

## Research and reasoning

### 1. The target and the two hypotheses

The 327 reduction (a conditional sub-lemma) reduces the first-order identification
`omega_lift = omega_prep` to covariance matching `dC^state_lift/deps|_0 = dC^state_prep/deps|_0`,
conditional on three hypotheses (333 `proposal-r2.md` L181-190, spelled in words to avoid the D8 rank-4
label collision):

- **(H1) quasi-free/differentiable:** `omega_prep` is quasi-free and its covariance is differentiable in
  `epsilon` near `epsilon = 0`.
- **(H2) shared zeroth order:** the two states share the same covariance `C_0` at `epsilon = 0`.
- **(H3) shared cut:** the two states carry the same cut dressing with generator `Xi` and the same
  relabelling Jacobian density `W` (not the target of this package; that is avenue 1).

Avenue 2 attacks (H1) and (H2). The left-hand side `dC^state_lift/deps|_0` is computable from the matrix
theory; the right-hand side `dC^state_prep/deps|_0` is the named missing step. But before the reduction
even applies, (H2) must hold (both states share a common `C_0`) and (H1) must hold (`omega_prep` must be
a quasi-free, differentiable object). Avenue 2 is the upstream gate.

### 2. The attempted positive derivation, and where it fails

**Attempt at (H2).** The corpus's own bridge is the constant-block reduction: at `epsilon = 0` the lift
reduces to the constant block and "the state prepared by the half-space is the vacuum of the free fields
of `G` on `Pi`" (`appH` L4487-4489). So the prepared `C_0` at `epsilon = 0` is the constant-block vacuum
covariance, which the corpus *defines* as `C_0` ("Let `C_0` be the covariance of the vacuum of the
constant block", `appH` L3096). The lifted `C_0`, however, is "the restriction of the Gaussian kernel
about `X` to the lifted algebra" (`appH` L3598-3600), where the Gaussian kernel `Q_{X,g}` is "the inverse
of `D_X + g`, the kernel of the Gaussian action about `X`" (`appH` L2577). For (H2) to hold, the
restricted `Q_{X,g}` must be *identified* with the constant-block vacuum covariance `C_0`.

This identification is exactly what fails. The 327 package — the package that set up the reduction —
classifies it as an **input**: row 14 of its claim table (`proposal-r4.md` L382) reads "(H2) shared `C_0`
at `eps = 0`; `C_0` identified with the restriction of `Q_{X,g}` | **input** (hypothesis). Constant-block
*support* corpus-anchored `appH` L4487-4489; the *identification* is part of (H2), not notation." A
targeted search of the whole `appH` file for any statement identifying the Gaussian kernel (or the
restricted/lifted covariance) with the vacuum returns **zero** hits (check A10; and a direct grep for
`Gaussian kernel` / `restricted covariance` / `covariance of the vacuum` returns only L2575, L2913, L3096,
none of which is an identification). The relation between the matrix-model kernel `Q_{X,g}` and the
continuum vacuum covariance is the content of `ass:dictionary` itself, so deriving it here would be
circular with Problem A.

**Attempt at (H1).** (H1) requires `omega_prep` to exist in the Darboux-lift class and to be quasi-free
with differentiable covariances. The corpus records that `omega_prep` is *not constructed*: "The
identification of this state with the state prepared by the background dynamics is not constructed here"
(`appH` L3602-3604), and both payload closers repeat "they do not construct the state prepared by the
background dynamics ... and they do not derive `ass:dictionary`" (`appH` L3627-3634; L3695-3700). The only
prepared-state constructions in the corpus are the constant-block half-space vacuum (`appH` L4487-4489; a
constant background, not the Darboux-lift nonconstant background) and the Poisson-limit replica state
(`appH` L6843, whose chart "uses `ass:dictionary`", L6853). The matter sector that would source a
dynamical preparation is a placeholder (`S_matter` "has never been specified", `appH` L3735). So (H1) is
not derivable from the corpus; 327 row 13 classifies it as `unresolved — the corpus absence; the gating
hypothesis`.

**Conclusion.** Both halves of avenue 2 are gated. The positive derivation does not land. The result is a
precise obstruction: (H2) is an input the corpus does not derive, and (H1) is a corpus absence.

### 3. The algebraic backbone is sound (so the obstruction is about hypotheses, not algebra)

The 327 reduction's algebra is re-derived here (Part B of the verification pack) so the gatekeeper can see
that the obstruction is *not* a claim that the reduction is wrong:

- **B1, resolvent law:** `d/deps (M_0 + eps V)^{-1}|_0 = -Q_0 V Q_0`, verified as the exact statement that
  `(M_0 + eps V)(Q_0 - eps Q_0 V Q_0) - I` is `O(eps^2)` (its `O(eps^0)` and `O(eps^1)` coefficients
  vanish, and its `O(eps^2)` coefficient is `-V Q_0 V Q_0`), on fully generic symbolic matrices.
- **B2, state/cut split:** `d/deps[O^T C O]|_0 = dC/ds|_0 + [C_0, Xi]` for `O = exp(eps Xi)`, `Xi`
  antisymmetric, `C = C_0 + eps dC`, matching `appH` L2909-2913.
- **B3, shared-cut cancellation:** with both states sharing `C_0` and `Xi`, the cut factor `[C_0, Xi]` is
  the same matrix for both and cancels in the difference, reducing the identification to
  `dC^lift = dC^prep`. The `corrupt` variant (a different prepared `C_0`) shows the cancellation genuinely
  requires the shared-`C_0` hypothesis — the teeth that mirror the (H2) gate.

These are the three algebraic facts the 327 reduction and this obstruction rest on; all verify (13/13).
The obstruction is that their *hypotheses* ((H1), (H2)) are not supplied by the corpus.

### 4. Relaxation exploration (no-go-is-a-fork discipline)

The obstruction depends on two hypotheses. For each I name the relaxation that could remove it and record
what it gave:

- **(H2) shared zeroth order.** Relaxations:
  - *R2a — derive the identification from the matrix model* (compute the two-point function at the constant
    block and show it equals the vacuum covariance). This is route (a)'s continuum-limit supply, which
    `appH` L3735 records as "supplied only kinematically" and gated. **Gated; not explored within-core.**
  - *R2b — a within-core construction of both covariances showing they match.* Both the lifted covariance
    (`Q_{X,g}`) and the prepared covariance (vacuum) are related to the continuum only through
    `ass:dictionary`. **Gated; circular with Problem A.**
  - *R2c — find a corpus record making the identification (overturning 327 row 14).* **Explored within the
    package** (check A10 + targeted grep): zero hits. The identification is absent from the integrated
    corpus.
- **(H1) quasi-free/differentiable `omega_prep`.** Relaxations:
  - *R1a — construct `omega_prep` in the Darboux class.* Gated on the matrix-to-continuum supply.
    **Gated.**
  - *R1b — show `omega_prep` quasi-free by a general argument* (e.g. quadratic dynamics). The matter sector
    is a placeholder (`appH` L3735) and `omega_prep` is not constructed, so no such argument is available.
    **Gated.**
  - *R1c — the 333 routes (i)-(iv)* (half-space Green's function, perturbative response, symmetry/Ward,
    etc.), each recorded by 333 as gated. **Gated.**

No relaxation lands within the current corpus. All positive-aimed relaxations are gated on the upstream
route-(a) supply, which is author-held and outside the within-core scope.

### 5. Ranked still-open avenues (derivation-first)

Per the 2026-11-20 directive, avenues whose exploration could yield positive derivation-grade data for a
named missing step come first:

1. **Avenue 1 — cut-level identification sub-lemma** (the `Xi` clause of (H3)). The lifted cut-change
   `[C_0, Xi]` is computable from the lifted algebra, so a cut-matching lemma feeds derivation-grade data
   into the missing step without requiring the full `omega_prep`. Most near-term positive-aimed target.
2. **Route (a) supplies — the matrix-to-continuum derivation** (Hilbert space, Weyl map, continuum limit,
   per-order error, Presentation-A carrier). This is the upstream gate for the whole route-(b) chain and
   for both (H1) and (H2). Author-held; on the record, not dispatchable within-core.
3. **Avenue 3 — dictionary-free response identity.** Positive-aimed, but the corpus records every available
   identity as invoking `ass:dictionary` (`appH` L5093-5095, L6853, L7113), so the precise-obstruction
   fallback is at least as likely.
4. **[On the record, not next] Avenue 4 — universal matter-sector bound.** With `S_matter` a placeholder,
   the only plausible outcome is a bound in a not-yet-named class.

Avenue 2 (this package) is discharged as a gated obstruction and leaves the ranked list above unchanged
except for that discharge.

## Claim classification

| # | Statement | Classification |
|---|-----------|----------------|
| 1 | The 327 reduction's algebraic backbone (resolvent law B1, state/cut split B2, shared-cut cancellation B3) | **Established** (re-derived; 13/13 checks, generic symbolic matrices) |
| 2 | The lifted state `omega_lift` is quasi-free with the restricted covariance | **Established** (corpus record, `appH` L3598-3600) — but about `omega_lift`, not `omega_prep` |
| 3 | `omega_prep` is not constructed in the Darboux-lift class | **Established** as a corpus-absence record (`appH` L3602-3604, L3627, L3695) |
| 4 | (H2) shared zeroth order: the lifted-`C_0` = prepared-`C_0` identification is an input, not derived | **Established** as the 327 package's own classification (row 14); the identification itself is **unresolved** |
| 5 | No corpus record identifies the restricted Gaussian kernel `Q_{X,g}` with the constant-block vacuum covariance `C_0` | **Established** as a corpus-absence claim (check A10 + targeted grep); scoped to the integrated corpus, not a proof that no such record can exist |
| 6 | (H1) quasi-free/differentiable `omega_prep` is not derivable from the corpus | **Unresolved** (the corpus absence; the gating hypothesis, 327 row 13) |
| 7 | Avenue 2 does not land; it is a precise obstruction gated on the upstream supply | **Conditional** (holds given the current corpus; a corpus-absence + gate result) |
| 8 | This is not a no-go theorem; no class bounds the existence of `omega_prep` or the identification | **Established** (scoping statement: the obstruction is corpus-absence, not structural) |
| 9 | Even a full derivation of avenue 2 would not close Problem A | **Established** (ceiling, `appH` L3719-3721) |
| 10 | The ranked still-open avenues (Section 5) | **Conjecture/routing** (the orchestrator's routing judgment; not derived) |

## Proposed changes

**No manuscript change is proposed.** This package is a bounded, diagnostic obstruction that confirms and
localises records already on file (327 claim-table rows 13/14/17; the `appH` missing-step paragraph
L3702-3735 and supply verdicts L3734-3735; the 325/326 closers). It derives no new corpus fact, changes no
definition, assumption, scope or status, and therefore ships no `chapters/` or `bib/` edit. There is no
passage anchor because there is no insertion; no equation is replaced; no stale passage needs a
replacement. Disposition is **by slug**, per the 327-333 precedent (333 `review-r2.md` L64: "the package
ships no manuscript edit, and the 327-332 by-slug precedent fits").

If the orchestrator later judges that the zeroth-order (H2) gate merits a scoped manuscript paragraph next
to the Problem A ledger section, that is a separate editorial decision for a normal proposal round; this
package does not pre-commit it and supplies no LaTeX.

## Verification scripts

- `verify_334_r1.py` (this folder). Deterministic sympy + corpus audit; no RNG; run under `python -I`.
  - **Part A (corpus audit):** A1 re-derives the `appH` pin from live bytes; A2, A4-A9 pin the exact
    records the obstruction consumes (collapsed-whitespace match, expected counts); A10 is a negative
    control asserting no Gaussian-kernel-to-vacuum identification statement occurs.
  - **Part B (algebraic backbone):** B1 resolvent law, B2 state/cut split, B3 shared-cut cancellation
    (with a `corrupt` teeth variant).
  - **Selftest:** injects one error per guarded check and asserts each FIRES.

**Reproduction pack** (re-run commands and expected invariant outputs):

```
cd proposals/334-a-quasi-freeness-zeroth-order-matching
python -I verify_334_r1.py
```

Expected invariant: `--- verify_334_r1: 13 checks, 0 failures ---` and exit code 0. In particular `A1`
must report `bytes=1820239 sha256_16=360180a3619eddab CRLF=10981 bareLF=0`; `A9` must report `count=2`;
`A10` must report `bad=[]`; `B1` must report all three coefficients correct; `B2`/`B3` must report
`residual zero=True` / `holds=True`.

```
python -I verify_334_r1.py --selftest
```

Expected invariant: `--- selftest summary: 13 perturbations, 13 fired; 0 dead ---` followed by
`--- baseline after selftest: 13 checks, 0 failures ---` and exit code 0. Every control line must read
`FIRED`; any `DEAD CONTROL` line is a failure.

Environment: Python 3.11.9, sympy 1.14.0 (re-confirmed at run time). Captured outputs are in
`output_verify_334_r1.txt` and `output_selftest_334_r1.txt` in this folder. Both were run to completion
under a hard timeout; neither hit the timeout.

Note on the `coeff` fix (for the gatekeeper re-deriving): `sympy.Matrix` has no `.coeff`; coefficients must
be extracted **element-wise after expanding each entry** (`sp.simplify(sp.expand(sp.expand(e).coeff(eps,k)))`
via `applyfunc`), and structural comparison to zero needs `simplify` because `M*M.inv()` does not
auto-reduce to `I` for generic symbolic entries. An earlier draft called `.coeff` on the Matrix and
crashed; the current script is the corrected form and is the one captured.

## Decisions Taken

- **Chosen path:** attack avenue 2 as dispatched, attempt the positive derivation first, and on failure
  return a precise obstruction. This favours the infrared derivation by honestly localising the
  zeroth-order gate rather than forcing a lemma. *Rejected alternative:* inserting the matching condition
  as an assumption and "computing" with it (the 333-rejected move), which would overclaim.
- **(H3)/shared-cut is out of scope.** The dispatch scopes avenue 2 to (H1) and (H2); the `Xi`/`W` density
  clause is avenue 1. *Rejected alternative:* bundling avenue 1, which would blur the gate analysis.
- **A10 kept as a negative control with an explicit phrase list, not a full absence proof.** The
  obstruction is scoped to "no identification statement in the integrated corpus", not "no identification
  can exist". *Rejected alternative:* claiming a structural no-go, which the evidence does not support.
- **No manuscript edit; disposition by slug.** The package confirms existing records and derives no new
  corpus fact. *Rejected alternative:* adding a scoped paragraph to `appH`, which would be an editorial
  decision beyond a bounded negative and is left to the orchestrator.
- **Spacetime stays emergent.** Nothing here promotes the metric or spacetime to non-emergent status;
  `omega_prep`, `C_0` and the cut are emergent-background objects.

## Milestone assessment

**Routine; no MILESTONE.md trigger fires.** Assessed against the five triggers as in 333: (1) no step is
derived; (2) this is explicitly **not** a no-go — no class bounds existence; (3) no merged/accepted claim
is shown wrong (the 327 row-14 "input" classification is confirmed, not overturned); (4) no label change;
(5) no structural change. `MILESTONE: none`.

## Status-label recommendation

**None.** The current critical-path set derived from the agenda and the problem-ledger appendix is A, B, C,
D1, E, F, G-derived, N. Problem A remains **OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL** (`appH` L12-24,
and the 325/326 closers L3633-3634, L3699-3700). This bounded negative changes no status, priority or
completion classification. No label edit is made or proposed.

## Author decision needed

**None.** The package involves no core change, no scope change, no label change, and no `ass:dictionary`
amendment. The choice of which ranked avenue to queue next (avenue 1 recommended by both 333 and its review
as the most near-term positive-aimed target; route (a) as the upstream gate) is an orchestrator routing
decision, not an author decision.

## Remaining open step

To close avenue 2's target (a genuine quasi-freeness/matching lemma) one would need **either**:

1. a derivation identifying the restricted lifted covariance `Q_{X,g}|_{lifted}` with the constant-block
   vacuum covariance `C_0` **without** invoking `ass:dictionary` — i.e. overturning 327 row 14's "input"
   classification — which is the matrix-to-continuum supply (route (a)) and is gated; **or**
2. a construction of `omega_prep` in the Darboux-lift class showing it is quasi-free with
   `epsilon`-differentiable covariances sharing `C_0` with the lifted state — which requires the same
   upstream supply or a direct construction, both gated.

Until one of these is supplied, the 327 reduction remains a **conditional** sub-lemma and Problem A remains
open. The narrower named missing step `dC^prep/deps|_0` (327 row 17) is likewise unresolved.

## Special instructions for the gatekeeper

- **Scope limits.** This is a bounded, corpus-absence obstruction, **not** a no-go theorem and **not** a
  closure of anything. Do not read it as bounding the existence of `omega_prep` or of the (H2)
  identification in any class; the only claim is that the *integrated corpus* does not supply them.
- **What must not be asserted:** that Problem A is closed, that any label changes, that the 327 reduction
  is wrong (its algebra re-verifies), or that a structural no-go has been proved.
- **What to re-check:** (i) the `appH` pin (A1) and the needle counts (A2-A9), especially A9 = 2 and
  A10 = empty; (ii) the B1 coefficient extraction (the `coeff`-on-expanded-entry fix noted above) and that
  the `corrupt` controls genuinely flip each algebraic fact; (iii) that 327 row 14 is quoted faithfully
  ("input (hypothesis) ... the *identification* is part of (H2), not notation"); (iv) the ceiling quote at
  `appH` L3719-3721.
- **The one judgement call to scrutinise:** whether 334 is "merely confirming" 327/333 or carries
  independent value. The independent content is (a) the explicit zeroth-order (H2) gate, logically prior
  to the first-derivative matching, and (b) the B3 `corrupt` teeth showing the shared-`C_0` hypothesis is
  load-bearing. If the gatekeeper judges this below the research-value bar, the honest disposition is to
  record it as a routing confirmation rather than a derivation.