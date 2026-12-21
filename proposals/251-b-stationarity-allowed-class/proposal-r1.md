# Proposal 251-b-stationarity-allowed-class, round 1

## Target choice and rationale

**Chosen target:** the chain-3 head edge `B.missing-step-tensor-block-stationarity`
(Problem B, replica Ward identity), attacking the NAMED missing step *"derive the
fixed-volume tensor-block stationarity from the microscopic action"* (ch17 L664-665;
B Missing-step paragraph, appH L2225-2234).

Why not the other candidate routes, checked against current sources this session:

- **Ledger ## 250 lead (1)** — evaluate the weighted sector trace `N_0` from the
  D1-specified operators — is the top-ranked avenue in `reports/ledger.md` and the
  frontier `lead_for_researcher`, but it is **confirmed blocked**. `N_0` requires the
  D1-specified operators (`omega, A_mu, B`, ghosts), which are author-parked (chain 7
  of the frontier partition), plus the gauge-fixed `K/A_mu` operators, ghost weights
  and per-sector limits. Item 250 discharged only the continuation clause. A package
  headed "`N_0` is blocked" is a no-data statistic on an upstream-parked object; the
  derivation-first directive (2026-11-20) deprioritizes exactly this.
- **Both queued scan corrections** (`pending_corrections_post249`) are **not
  dispatchable as derivations**: item-1 (product-rule identity, MAJOR) is
  AUTHOR-DECISION ONLY with an unadjudicated source conflict and is explicitly marked
  "must NOT be bundled"; item-2 (forward-reference wording, MINOR) is wording only,
  touches two chains (D = chain 7, F = chain 5), and was never minted as an attack
  edge.
- **Chain 3 (Problem B)** is the only dispatchable positive-aimed chain in the frontier
  partition, and `recommended_next_target_post249` (sha1 `581e8e47...`, kept
  byte-intact by post250) names its head as the single serial dispatch: *"Rule 1 head,
  re-derived live: the edge attacks a NAMED missing step of its target problem
  directly."* Derivation-first and the frontier recommendation converge here.

The upstream gate on Problem B's **DERIVED** classification is Problem A
(`ass:dictionary`), which is author-parked (chain 4). That is a *classification* gate,
not a computation gate: the fixed-algebra stationarity criterion can be refined and
recorded now, and this package stays **PROGRAMME CONDITIONAL**.

## Result

A small, exact sub-lemma on the Problem-B stationarity criterion is established and
recorded in the manuscript:

> For a **non-scalar** modular Hamiltonian `H_D^(0)` (not a multiple of the identity),
> the stationarity allowed class
> `A = { delta rho : delta rho traceless symmetric, Tr(delta rho H_D^(0)) = 0 }`
> is a **codimension-one** subspace of the traceless real-symmetric sector. Since that
> sector has dimension `N(N+1)/2 - 1`, the allowed class has dimension
> `dim A = N(N+1)/2 - 2`. If `H_D^(0)` is scalar the functional vanishes identically
> and `A` is the full sector, dimension `N(N+1)/2 - 1`.

This refines the manuscript's current wording *"the allowed class is then a proper
subspace"* (appH, Problem-B stationarity paragraph, L2249-2252) to an exact
codimension-one statement. **Honest scope:** this is a structural characterization of
the fixed-algebra stationarity criterion. It does **not** derive the missing step
(`delta S_D = 0` from microscopic dynamics), does not discharge `ass:EE`, does not
supply the branch-locus `P` or the matrix-to-chart map, and does not advance the
Problem-B completion criterion (ch17 L707-710). Problem B remains **OPEN** and
**PROGRAMME CONDITIONAL**.

Supporting re-verifications (no new manuscript content; positive controls included):
the Gaussian conical-contact solution set `P = (1/2) A_1 (I + lambda A_1)` for
`Y := 2 G_1 P G_1 - G_1 = lambda I`, and the traceless-sector condition count
`N(N+1)/2 - 1`.

## Target and status

- **Problem:** B (replica Ward identity), `sec:status-B`, appH L2199 onward.
- **Current status (appH L2202-2205, read live):** *Status: OPEN. Priority: CRITICAL
  PATH. Completion: PROGRAMME CONDITIONAL.* Ledger label unchanged by this package.
- **Original target (appH L2225-2234):** derive from microscopic dynamics the
  entanglement-stationarity condition `delta S_D = 0` for the allowed fixed-volume
  variations, and establish the area contribution and its relation to the *emergent*
  metric without presupposing that metric or the Chapter-5 fluctuation split.
- **Completion criterion (ch17 L707-710):** `ass:EE` no longer an assumption,
  fixed-volume variations include the non-conformal tensor block, and the derivation
  does not invoke `ass:dictionary`. This package advances none of these three clauses.
- **Dependencies recorded in the source:** `ass:EE` (not derived); `ass:dictionary` /
  Problem A gates the DERIVED label (author-parked); the explicit branch-locus `P` is
  not given (shape fork, appH L2268-2272, L2355-2361); no map between the matrix
  operators `A_n, B, P, G_n` and the four-dimensional chart deformation is recorded
  (appH L2362-2365).
- **Classification of this package:** PROGRAMME CONDITIONAL. No status/priority/
  completion label is changed.

## Source reading

**Digest + targeted reads** (no full scan). Read live this session:

- `chapters/appH-microscopic-proofs.tex` L2199-2383 (Problem-B section `sec:status-B`
  in full: ledger label, first law, Missing step, stationarity criterion, P-family,
  counted deformation space, bounded no-go, fixed-volume correction, interface-deformed
  cone).
- `chapters/ch17-agenda.tex` L648-687 (critical-path order D1 -> C -> F -> N -> B -> G,
  A and E unplaced, `ass:dictionary` gate) and L695-734 (completion criterion,
  Problem-B item at L707-710).
- `reports/graph/frontier.yaml` (sha1 `581e8e47adc5f73ad8d2a8917260a87e39ac0fde`,
  4,125,434 B — matches the task pin): chain partition, `pending_corrections_post249`,
  `recommended_next_target_post249`.
- `reports/ledger.md` block `## 250` follow-up leads; `reports/sme-scout-20261221-1140.md`
  routes R1-R7 (R1 = Ward-flow stationarity for B, the breakthrough route; not attempted
  here because it is a full derivation, not a round-1 sub-lemma).

PRE pin re-verified live before splicing: `chapters/appH-microscopic-proofs.tex`
sha1 `ed05c448cbe81952e2105e6a27f358747f6a4420`, 1,403,707 B, 7,357 CRLF — matches the
task pin.

## Research and reasoning

**Derivation of the allowed-class dimension.**

1. First law (established, appH L2210-2219): for a path of normalized states on the
   fixed diamond algebra, `delta S_D = Tr(delta rho H_D^(0))`, with `H_D^(0)` held at
   the reference state. Hence `delta S_D = 0` is exactly `Tr(delta rho H_D^(0)) = 0`.
2. The relevant variations are traceless symmetric `delta rho` (`Tr delta rho = 0`).
   Write `H_D^(0) = h_0 I + H_tr` with `H_tr = H_D^(0) - (Tr H_D^(0)/N) I` the
   traceless part. Then on traceless `delta rho`,
   `Tr(delta rho H_D^(0)) = Tr(delta rho H_tr)`, because `Tr(delta rho I) = 0`.
3. The traceless real-symmetric sector has dimension `N(N+1)/2 - 1` (symmetric `N x N`
   matrices, `N(N+1)/2`, minus the one trace condition).
4. The map `delta rho |-> Tr(delta rho H_tr)` is a linear functional on that sector.
   The trace pairing is non-degenerate on symmetric matrices, so the functional is
   identically zero **iff** `H_tr = 0`, i.e. iff `H_D^(0)` is scalar.
5. If `H_D^(0)` is **non-scalar** (`H_tr != 0`), the functional is a nonzero linear
   functional, so its kernel has codimension exactly 1:
   `dim A = (N(N+1)/2 - 1) - 1 = N(N+1)/2 - 2`.
6. If `H_D^(0)` is **scalar** (`H_tr = 0`), the functional vanishes identically and
   `A` is the whole sector, `dim A = N(N+1)/2 - 1`.

This is the content of `verify_251.py` Part 2, checked for `N = 2, 3, 4, 5, 7`
(kernel dimensions 1, 4, 8, 13, 26) with an explicit null-space kernel basis and a
scalar-Hamiltonian positive control.

**P-family re-verification (supporting).** Pairing the Gaussian conical-contact
response `partial_eps S_D = Tr(G_1 B G_1 P) - (1/2) Tr(G_1 B)` with a traceless
symmetric `B` gives `(1/2) Tr(B Y)` with `Y := 2 G_1 P G_1 - G_1`; the response
vanishes for every such `B` iff `Y = lambda I`. Solving `Y = mu I` for `P` with
`G_1 = A_1^{-1}` gives `P = (1/2) A_1 (mu I + G_1) A_1 = (1/2) A_1 (I + mu A_1)`, the
one-parameter family of appH L2265-2267, with the family parameter equal to the scalar
`Y` eigenvalue. `verify_251.py` Part 1 checks forward, converse, the condition count
`N(N+1)/2 - 1`, and a perturbed-`P` positive control (non-scalar `Y`).

**Comparison with the original target.** The original target is a dynamical derivation
of `delta S_D = 0`. The sub-lemma above is kinematic: it characterizes *where* the
stationarity functional vanishes for a given `H_D^(0)`, independent of any dynamics.
It is the kind of structural fact a future dynamical package (scout route R1) consumes
when it identifies the actual `H_D^(0)` of the locked vacuum, but it does not itself
close the target.

## Claim classification

| Claim | Tag |
|---|---|
| Allowed-class dimension `N(N+1)/2 - 2` for non-scalar `H_D^(0)`; full sector for scalar | **established** (linear-algebra derivation + numeric check) |
| `delta S_D = 0 <=> Tr(delta rho H_D^(0)) = 0` on the fixed algebra | **established** (first law, already in appH) |
| P-family `P = (1/2) A_1(I + lambda A_1)` solves `Y = lambda I`; converse holds | **established** (already in appH; re-verified) |
| Traceless-sector condition count `N(N+1)/2 - 1` | **established** (already in appH; re-verified) |
| `delta S_D = 0` derived from microscopic dynamics (Missing step) | **unresolved** |
| `ass:EE` | **input** (not derived here) |
| Non-scalar-ness of `H_D^(0)` on the locked vacuum | **unresolved** (explicitly not claimed) |

## Proposed changes

One minimal inline refinement, via `payload_kit.replace_once`.

- **File:** `chapters/appH-microscopic-proofs.tex`.
- **Anchor (quoted, occurs once — verified):** the sentence beginning
  *"Conditional on Assumption~\ref{ass:EE} and on..."* and ending *"...is not derived
  here."* (appH L2249-2252). The replaced sub-phrase is
  *"the allowed class is then a proper subspace on which the linear functional"*
  (unique; 74 bytes).
- **What is kept:** every other word of the sentence and of the surrounding paragraph.
  No equation is removed or replaced; no other sentence is touched.

Replace (74 B):
```latex
the allowed class is then a proper subspace on which the linear functional
```
with (111 B):
```latex
the allowed class is then a codimension-one subspace of dimension \(N(N+1)/2-2\) on which the linear functional
```

Resulting sentence (for the record; only the italicised span differs):
*"Conditional on Assumption~\ref{ass:EE} and on \(H_D^{(0)}\) not being a scalar, the
allowed class is then a **codimension-one subspace of dimension \(N(N+1)/2-2\)** on
which the linear functional \(\delta\rho\mapsto\operatorname{Tr}(\delta\rho\,H_D^{(0)})\)
vanishes; the non-scalar-ness of \(H_D^{(0)}\) is not derived here."*

Byte accounting (from the generator): PRE `ed05c448...` / 1,403,707 B; INS old 74 B ->
new 111 B (delta +37 B); POST `fc20cb3a9474460171788328fc63ee75102df0d5` / 1,403,744 B,
7,357 CRLF (line count unchanged), 0 bare-LF. POST recomputed independently by slicing:
MATCH. The spliced file is `proposals/251-b-stationarity-allowed-class/appH-spliced.tex`.

No new `\label`, no new `\ref`, no `\cite`, no bibliography change. The added inline
math `\(N(N+1)/2-2\)` is 13 bytes, well under the 90-byte right-margin guard, and
matches the existing inline style `\(N(N+1)/2-1\)` already at appH L2262.

## Verification scripts

All under `proposals/251-b-stationarity-allowed-class/`.

- **`verify_251.py`** — two independent parts, positive controls, off-default coverage
  (`N = 2, 3, 4, 5, 7`), deterministic seeds, internal 280 s cap. Part 1: P-family
  forward/converse/condition-count plus a perturbed-`P` control. Part 2: allowed-class
  dimension via functional rank and via an explicit null-space kernel basis, plus a
  scalar-`H` control (full sector).
  - Re-run: `python proposals/251-b-stationarity-allowed-class/verify_251.py`
  - Expected invariant output: `TOTAL: 60 checks, 0 failures` and `ALL CHECKS PASS`;
    kernel dimensions for `N = 2,3,4,5,7` are `1, 4, 8, 13, 26`; scalar controls give
    the full sector `N(N+1)/2 - 1`; the perturbed-`P` control yields a non-scalar `Y`.
  - Captured output: `verify_251_output.txt`.
- **`gen_payload_251.py`** — the payload generator (PRE pin re-verified live, anchor
  uniqueness, backslash-survival with a fired positive control, `replace_once`, byte
  accounting, slice recompute, hygiene). Re-run:
  `python proposals/251-b-stationarity-allowed-class/gen_payload_251.py`. Expected:
  `PRE sha1 ed05c448...`, `CTRL backslash-survival FIRED`, `POST recomputed by
  slicing: MATCH`, `GEN OK`.
- **Compile certificate** — `python scripts/payload_kit.py cert
  "C:/Users/redgi/namcg-cert-251"
  chapters/appH-microscopic-proofs.tex=proposals/251-b-stationarity-allowed-class/appH-spliced.tex
  --probe "codimension-one"` (scratch dir outside the repo, deleted afterwards).
  Expected invariants (captured in `cert_251_output.txt`): `CERT PASS`;
  `rc=[0,0,0,0]`; 0 undefined citations/references; 0 multiply-defined; **0 Overfull
  \hbox above 2 pt** (max 0.000 pt); probe `codimension-one` found once; throwaway
  `git diff --check rc=0` with the injected-trailing-space control FIRED.

Reproduction pack summary: run `verify_251.py` (expect 60/0), then `gen_payload_251.py`
(expect GEN OK with the PRE/POST pins above), then the `cert` command (expect CERT PASS,
0 Overfull > 2 pt). All three are deterministic and touch no repository file except
writing `appH-spliced.tex` inside this proposal folder.

## Decisions Taken

- **Target = chain-3 B head.** Rejected: ledger lead (1) `N_0` (upstream D1-parked,
  no-data); both scan corrections (not derivations / AUTHOR-DECISION ONLY). Favouring
  the NAMCG infrared derivation, this is the only dispatchable positive-aimed chain and
  a direct attack on a named missing step.
- **Sub-result = allowed-class codimension.** Chosen because the full Missing-step
  derivation (scout R1) is a breakthrough not crackable in round 1, while the
  codimension-one fact is a genuine, exactly-checkable sub-lemma of the stationarity
  criterion. Rejected alternatives: re-stating the already-established P-family as the
  headline (no new content); attempting the Ward-flow derivation (out of scope for one
  round and would risk overclaiming).
- **Manuscript change = minimal inline refinement, not a new paragraph.** The
  refinement is the smallest text that accurately records the result; it keeps every
  surrounding word. Rejected: adding a separate paragraph (less integrated, and the
  kit's `splice_before` would place it after the paragraph's blank line).
- **Phrasing keeps both "codimension-one" and the explicit dimension**, matching the
  manuscript's existing inline style `\(N(N+1)/2-1\)`; the compile certificate confirms
  no Overfull \hbox is introduced.
- **No label change.** Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Milestone assessment

**Routine.** No milestone trigger fires. The package establishes a bounded
structural sub-lemma; it does not derive a critical-path missing step, does not close
or narrow a problem, and does not change any status label. It is honest supporting
progress on Problem B, not a breakthrough.

## Status-label recommendation

None. Re-derived critical-path list from the current sources (ch17 L652-669 order
D1 -> C -> F -> N -> B -> G, with A and E unplaced; problem-ledger appendix statuses):
A, B, C, D1, E, F, G-derived, N remain the critical-path set. Problem B's labels are
unchanged by this package (OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL). No label edit
is made or recommended.

## Author decision needed

None. (The two queued scan corrections noted in the target rationale are author-routed
elsewhere and are not part of this package.)

## Remaining open step

To close the original Problem-B target, the following remain open (none addressed here):

1. Derive `delta S_D = 0` from microscopic dynamics for the allowed fixed-volume
   variations — the Ward-flow / Schwinger-Dyson derivation (scout route R1), which
   requires the microscopic action and replica insertion without a background metric.
2. Discharge `ass:EE` (it is an assumption in the current criterion).
3. Supply the explicit branch-locus `P` and decide the shape fork (appH L2268-2272,
   L2355-2361).
4. Record the map between the matrix operators `A_n, B, P, G_n` and the chart
   deformation, and evaluate the stationarity response for a nontrivial deformation
   (appH L2362-2365).
5. Establish the area contribution and its relation to the emergent metric.

The sub-lemma in this package is a structural input to step 1 (it fixes the dimension
of the stationarity kernel once `H_D^(0)` is known), but steps 1-5 are untouched.

## Special instructions for the gatekeeper

- **Scope limit:** this package claims only the codimension-one structure of the
  Problem-B stationarity kernel. Do **not** read it as deriving `delta S_D = 0`, as
  discharging `ass:EE`, or as advancing the Problem-B completion criterion. Problem B
  stays OPEN / PROGRAMME CONDITIONAL.
- **Re-check the algebra:** the key identity is `Tr(delta rho H_D^(0)) = Tr(delta rho
  H_tr)` on traceless `delta rho`, and the codimension-1 kernel of a nonzero linear
  functional. Verify the sector dimension `N(N+1)/2 - 1` and hence `N(N+1)/2 - 2`.
- **Re-run the pack:** `verify_251.py` (60/0), `gen_payload_251.py` (PRE `ed05c448...`,
  POST `fc20cb3a...`), and the `cert` command (CERT PASS, 0 Overfull > 2 pt). The
  generator's backslash-survival control and the certificate's trailing-space control
  must both FIRE.
- **Anchor:** the replaced phrase occurs exactly once; confirm `pre.count(old) == 1`
  and that no other sentence changes.
- **Must not be asserted:** that `H_D^(0)` is non-scalar on the locked vacuum (the
  refinement is conditional on non-scalar-ness, which is not derived), or that the
  allowed-class result implies fixed-volume tensor-block stationarity.