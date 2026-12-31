# Proposal 338-g-item-i-cut-boundary-gating, round 3

## Revision note (round 3)

This is `proposal-r3.md`, the round-3 revision of `proposal-r2.md` (31,106 B,
sha256_16 `869eefc3088f76b8`), in response to `review-r2.md` (20,003 B, sha256_16 `c7d5c919439a28f5`),
verdict `ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none |
PROGRESS: improving | OPEN: 0/0`. The one required finding, **F1-r2 (minor,
documentation-only)**, is applied exactly as the review's "Corrected snippet" gives
it. **No new mathematics, no new assumption, no new claim, and no status, priority
or completion-classification change** enters; spacetime and the metric remain
emergent; no structural change is proposed.

**F1-r2 applied -- two edits, both documentation-only, both within the finding's
"Required action".** (1) The stale-passage claim in "Proposed changes"
(`proposal-r2.md` L268-269, "Stale passages elsewhere: none.") is replaced, verbatim,
by the gatekeeper's corrected snippet. It names the second deferred stale record --
`chapters/appH-microscopic-proofs.tex` L10021-10028, inside this same Problem~G
section, ~108 lines above the anchor -- alongside
`chapters/ch06-entanglement-equilibrium.tex` L162-170, states that both were flagged
by the 326 review (M3), and records that both were left unedited because an edit to
either triggers a protocol 3(c) full scan. (2) The author/orchestrator bookkeeping
handoff -- the "Open bookkeeping item" bullet in "Special instructions for the
gatekeeper" -- is extended to name both deferred stale records, per the finding's
third clause ("add it to the author bookkeeping handoff"); it previously named only
ch06. Every fact in both edits is quoted or verified by the review; neither edit adds
a claim.

**F2-r2 (non-gating, observational) -- no change made.** The review notes that the
Status-label recommendation normalises Problem A's priority and that the ledger's
verbatim qualifier is "CRITICAL PATH for the matrix-derived label" (appH L16-17); its
Required action is "None required. Noted for accuracy." No label is changed or
recommended, so there is no manuscript effect; the verbatim qualifier is recorded
here for the gatekeeper.

**Payload, certificate and audit are unchanged and not re-run.** The LaTeX block
proposed for integration is byte-identical to `payload_src_r2.tex`; the splice hashes,
the out-of-repo compile certificate (`out-cert-r2.txt`) and the 45-check corpus audit
(`verify_corpus_audit.py`) are untouched. Per the finding ("Proposal document only: no
payload change, so the shipped certificate, splice hashes and 45-check audit remain
valid and need no re-run"), they are not re-run. Everything outside the two
documentation edits above and this note is byte-identical to `proposal-r2.md`; the
title line is advanced to round 3 and the round-2 revision note below is kept
unchanged as history.


## Revision note (round 2)

Round 2 applies the round-1 gatekeeper review (`review-r1.md`; verdict ACCEPT WITH
REQUIRED REVISIONS, MILESTONE: none, FLAGS: none, PROGRESS: first, OPEN: 0/1). All
four findings are addressed. **The central dispatchability determination is
unchanged**: the integrated 325/326 progress explicitly closes nothing in Problem~A
and does not reach the identification sub-problem, so the algebra supply is still
unsupplied and item (i) is still not dispatchable within-core.

- **F1 (major) — applied.** The payload's algebra-supply sentence contradicted the
  integrated 325/326 record. It is replaced, verbatim, by the gatekeeper's corrected
  snippet (`review-r1.md`, "Corrected snippet"). The same re-scoping is propagated to
  the proposal's own prose wherever it repeated the superseded characterisation:
  Result item 1, Research and reasoning Step 3, and Remaining open step. No new
  mathematics, assumption or claim is introduced: every clause of the corrected
  sentence restates an integrated record (appH L3560-3562, L3627-3633, L3638-3641,
  L3659-3661, L3711-3714).
- **F2 (minor) — applied.** Claim classification bullet 3 is split into three bullets
  separating what **is** constructed (the first-order Darboux-class lift of the
  Presentation-A algebra) from what is **not** (orders beyond the first, general
  non-Darboux backgrounds, the state prepared by the background dynamics, the
  identification sub-problem), and records that the ch06 sentence relied on in round 1
  is superseded by that lift.
- **F3 (minor, process) — applied.** The package now ships the payload source
  (`payload_src_r2.tex`), the generator (`make_payload_338_r2.py`: payload_kit guards
  with all 22 positive controls FIRED, plus an escape-survival check with its own
  positive control), the spliced file (`appH-spliced-r2.tex`) and an out-of-repo
  compile certificate (`out-cert-r2.txt`): **CERT PASS**, rc=[0,0,0,0], 0 undefined
  citations, 0 undefined references, 0 multiply-defined, Overfull hbox total 1 /
  max 0.245pt / none above 2pt, 716 pages, both PDF probes found, `git diff --check`
  clean, trailing-space control FIRED. These are the invariants the gatekeeper
  recorded for the corrected snippet.
- **F4 (minor, stylistic) — considered, not applied.** See "Decisions Taken".

Round-2 file inventory (all inside this folder; nothing under `chapters/` or `bib/`
was touched): `proposal-r2.md`, `verify_corpus_audit.py` (updated; round-1 bytes
preserved as `verify_corpus_audit_r1.py`, sha1
0312e4d6564ff7fa8764abb7b18bc34f7493c8c0, 5015 B),
`verify_corpus_audit_output_r2.txt`, `payload_src_r2.tex`, `make_payload_338_r2.py`,
`out-generate-r2.txt`, `appH-spliced-r2.tex`, `out-cert-r2.txt`,
`apply_r2_corrections.py`, `diff_r1_r2.txt`. `proposal-r1.md`, `review-r1.md` and
`verify_corpus_audit_output.txt` are unchanged.


## Result

Avenue (1) of the post-337 ranked list — G-derived Missing-step item (i), the
derivation of the Presentation-A boundary-cut / \(\partial M\) identification — is
**not dispatchable within the current core**. The integrated corpus already records
that this identification is "not derived" and that the matrix-derived G route
"depends on Problem A"; this proposal consolidates the full dependency structure and
confirms the gating with a reproducible corpus audit. Three supplies are unsupplied,
and each is an open or non-core object:

1. the Presentation-A algebra **is** constructed on nonconstant backgrounds, but only
   at first order in the background gradient within the Darboux class (the integrated
   325/326 lift, appH L3557-3634, L3636-3700), and that construction reaches neither
   the state prepared by the background dynamics, nor general non-Darboux backgrounds,
   nor orders beyond the first, nor the identification sub-problem of the missing step
   (appH L3627-3633); constructing the algebra in general, with its slice, canonical
   momenta, state and centre, is the first sub-problem of Problem A route (b) and is
   not constructed (appH L3711-3714);
2. identifying the cut regions with the maximal slice of the diamond \(D\) uses
   Assumption `ass:emergent-op`, which the appendix records as **assumed and not
   derived**;
3. reading that slice as a time slice uses Assumption `ass:lorentzian`.

Item (i) is the upstream gate for missing steps (iii) and (iv) and for the
matrix-derived G route, so this conclusion blocks the whole G chain; avenues (2)-(4)
are downstream of (1) or outside the corpus. **Answer to the dispatched question:**
avenue (1) is not dispatchable within-core; it is gated by Problem A, whose route-(a)
supplies are author-held and whose relevant route-(b) construction (sub-problem 1) is
the same algebra supply. **No status, priority or completion label is changed.**
Problem G remains OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL.

## Target and status

- **Problem:** G-derived (HBEV boundary entropy), `sec:status-G`, Missing-step item (i).
- **Current ledger status (unchanged):** Status: OPEN. Priority: CRITICAL PATH.
  Completion: PROGRAMME CONDITIONAL.
- **Original target:** "a derivation, not a retained dictionary, of the identification
  between a Presentation-A boundary cut and \(\partial M\) under which the cut entropy
  becomes the local density \eqref{eq:Sent-exp}" (appH, Problem G Missing step).
- **Why it matters:** it is the upstream gate for missing steps (iii) and (iv) and for
  the matrix-derived completion criterion of Problem G; the 336/337 bounded negatives
  on item (iii) are gated upstream by it.
- **Dependencies:** Problem A (`sec:status-A`), Assumption `ass:emergent-op`,
  Assumption `ass:lorentzian`.
- **Classification:** PROGRAMME-CONDITIONAL; the target is **not** DERIVED and this
  proposal does not derive it.

## Source reading

digest + targeted reads. The digest reported `appH-microscopic-proofs.tex` CHANGED and
`dirty-chapters: yes`, so I did not rely on the digest for anchor-critical text and
re-verified every anchor and label directly in the tree. Read in full or in the relevant
range: appH Problem G ledger section (L9984-10145, including the bounded obstruction,
the Missing step, the 336 tube-geometry and 337 one-loop-EOM insertions, and the
relative-entropy and edge-entropy paragraphs); appH Problem A Missing step and route-(a)
supply verdicts (L3700-3749); ch06 `sec:ch6-modular` cut construction (L118-180); ch12
HBEV boundary structure (`ass:Sent-density`, `eq:Sent-exp`, `eq:BY`, `ass:bdy-EE`,
`thm:Leff`); ch03 matrix action (`eq:Smatrix`, L135-190); label definitions in ch04
(`ass:lorentzian`), ch08 (`ass:emergent-op`), ch12 (`eq:Sent-exp`, `ass:Sent-density`,
`ass:bdy-EE`), ch06 (`sec:ch6-modular`). No file was unreadable.

Round 2 adds, per gatekeeper finding F1: appH L3557-3634 (the integrated 325
constant-block restriction lift in the Darboux class, ingredients (i)-(v) and its
scope sentences), L3636-3700 (the integrated 326 orbit-covariance and dressed-centre
paragraph, including "with no selection input" and "buy canonicity ... and not
constructibility"), L3702-3727 (the Problem A Missing step and its two route-(b)
sub-problems), and ch06 L118-187 re-read to identify the superseded characterisation.
The labels `def:rhoD` (ch06 L176) and `sec:status-A` (appH L13), cited by the
corrected sentence, were verified defined. No file was unreadable.

## Research and reasoning

The question dispatched is whether avenue (1) is dispatchable within-core or requires
the author-held route (a). The analysis is a dependency trace, not a new computation;
every step is a corpus fact verified by `verify_corpus_audit.py`.

**Step 1 — what item (i) is.** The Problem G Missing step item (i) is: a derivation,
not a retained dictionary, of the identification between a Presentation-A boundary cut
and \(\partial M\) under which the cut entropy becomes the local density `eq:Sent-exp`.
The cut entropy \(\operatorname{Tr}\rho_D^n\) is, in the current record, "a functional
of the quadratic kernel of the action and of the cut projector," and "reducing it to the
local form `eq:Sent-exp` requires a dictionary-type identification of the cut with
\(\partial M\), which is not derived."

**Step 2 — the identification is gated by Problem A.** The same record states that any
use of `eq:Sent-exp` in `eq:Leff` that goes through Presentation B "inherits Assumption
`ass:dictionary` and cannot discharge the matrix-derived completion criterion while that
assumption is retained," and that "the matrix-derived route through Assumption
`ass:Sent-density` therefore depends on Problem A." The 337 insertion records item (i)
as "gated by Problem A." So the gating is already in the integrated text; this
proposal's contribution is to make the *full* dependency structure explicit and to audit
it.

**Step 3 — the general algebra supply is missing.** The corpus now records two things,
and round 1 of this proposal conflated them (gatekeeper finding F1).

*What **is** constructed.* The integrated 325/326 paragraphs build "the Presentation-A
algebra of Definition~`def:rhoD` ... on nonconstant backgrounds at first order in the
background gradient" for coordinate matrices within Hilbert-Schmidt distance of a
Darboux tuple — slice, cut, momenta, lifted state and centre (appH L3557-3634) — and
326 runs the construction "with no selection input" (L3638-3641), the selection inputs
buying "canonicity ... and not constructibility" (L3659-3661). Their own scope
sentences record what is not built: "They do not construct the state prepared by the
background dynamics, the electric centre or a gauge-invariant subalgebra on the
noncommuting background itself, general non-Darboux backgrounds, the Lorentzian form,
orders beyond the first, the \(\mathcal R_b\) cover lift, or the identification
sub-problem of the missing step recorded below, and they do not derive
Assumption~`ass:dictionary`, and close nothing in Problem~A" (L3627-3633), restated at
L3694-3698.

*What is **not** constructed.* The general algebra. The Problem A Missing step places
"constructing that algebra on nonconstant backgrounds, with its slice, canonical
momenta, state and centre" in **route (b) sub-problem 1** (L3711-3714). So the object
item (i) needs — the algebra beyond the first-order Darboux lift, together with the
identification sub-problem that 325/326 explicitly do not reach — is not built.

The round-1 wording followed ch06 `sec:ch6-modular` ("the slice, the momenta and the
state ... and with them the algebra, are not constructed", L162-164) and its
"selection-based" qualifier (L167-170). Both predate the 325/326 lift; the 326 review
(M3) flagged the "selection-based" characterisation as weakened and deferred the ch06
edit because it would trigger a protocol 3(c) full scan. That ch06 bookkeeping item is
open and is **not** resolved by this proposal; round 2 therefore rests on the appH
records rather than on ch06.

**Step 4 — the identification inputs are open assumptions.** The same section records
that "identifying these regions with the maximal slice of \(D\) uses Assumption
`ass:emergent-op`, and reading the slice as a time slice uses Assumption
`ass:lorentzian`." The appendix records `ass:emergent-op` as "assumed and not derived,"
with its discharge part of an open problem. So the cut-to-geometry identification rests
on assumptions that the matrix-derived criterion has not discharged.

**Step 5 — conclusion.** Item (i) requires (a) constructing the Presentation-A algebra
on the background — Problem A route-(b) sub-problem 1, stated to be part of Problem A
and not constructed — (b) discharging `ass:emergent-op` for the cut-region-to-maximal-
slice identification, and (c) discharging `ass:lorentzian` for the time-slice reading.
None is available within-core: (a) is part of Problem A, which is not dispatchable
within-core (its route-(a) supplies are author-held); (b) and (c) are open assumptions.
Hence item (i) is not dispatchable within-core; it is gated by Problem A. Avenues
(2)-(4) inherit this: (2) is downstream of (1), (3) is gated by (1)-(2), and (4) is
outside the corpus.

**Comparison with the original target.** The original target (derive the identification)
is not met. This proposal does not derive it; it establishes precisely why it is not
dispatchable and what would be required.

## Claim classification

- Item (i) is gated by Problem A: **established** (corpus facts, appH L10125,
  L10040-41).
- The cut / \(\partial M\) identification is not derived: **established** (corpus fact,
  appH L10035-36).
- The Presentation-A algebra **is** constructed on nonconstant backgrounds at first
  order in the background gradient within the Darboux class (slice, cut, momenta,
  lifted state, centre), with no selection input: **established** (corpus fact, appH
  L3557-3562, L3638-3641 — the integrated 325/326 lift).
- That construction does **not** reach the state prepared by the background dynamics,
  the electric centre or a gauge-invariant subalgebra on the noncommuting background,
  general non-Darboux backgrounds, the Lorentzian form, orders beyond the first, the
  \(\mathcal R_b\) cover lift, or the identification sub-problem of the missing
  step, and it closes nothing in Problem A: **established** (corpus fact, appH
  L3627-3633, restated L3694-3698).
- The ch06 `sec:ch6-modular` sentence "the slice, the momenta and the state ... and
  with them the algebra, are not constructed" (ch06 L162-164), which round 1 cited as
  current support, is **superseded** by that lift, and its "selection-based" qualifier
  (L167-170) was flagged as weakened by the 326 review (M3): **established as a record
  of what ch06 says, NOT established as a current fact about the corpus**. Round 2
  relies on it for nothing; the ch06 edit is an open bookkeeping item outside this
  proposal's scope.
- The algebra construction is Problem A route-(b) sub-problem 1: **established** (corpus
  fact, appH L3711-3714).
- The cut-region identification uses `ass:emergent-op`; the time-slice reading uses
  `ass:lorentzian`: **established** (corpus fact, ch06 L170-173).
- `ass:emergent-op` is assumed and not derived: **established** (corpus fact, appH
  L5988).
- "Item (i) is not dispatchable within-core": **conditional** on the corpus records
  above being current and on Problem A remaining non-core; it is a dispatch
  determination, not a theorem.
- Avenues (2)-(4) are blocked: **conditional** (they are downstream of or outside (1)).

## Proposed changes

One conditional paragraph, inserted in `chapters/appH-microscopic-proofs.tex`
immediately before the existing paragraph whose opening is (unique anchor, verified to
occur exactly once):

```latex
\paragraph{Relative entropy of a cut state against a Gaussian reference (verified building block; input tier).}
```

The payload is inserted **before** this anchor (i.e. after the 337 one-loop-EOM
paragraph, which ends "and Problem~G remains open and PROGRAMME CONDITIONAL."). The
payload ends with a CRLF so the splice adds exactly the payload bytes.

The payload above is byte-identical to `payload_src_r2.tex` in this folder, which is
the source `make_payload_338_r2.py` feeds to `scripts/payload_kit.py`; the equality is
checked mechanically by `verify_corpus_audit.py`. The kit reports
`payload guards: CLEAN` with all 22 positive controls FIRED, an escape-survival check
with no source-to-payload difference and its own positive control FIRED, and the
canonical splice

```
PRE   sha1 bec0a084a92cd1b5a61dc4af9dfb07407267faf8  1825906 B
INS   sha1 d3d886c38386192b0a765d304daecc9fb51451d4  1568 B  CRLF=3
POST  sha1 359c2219411f38a47a99b99af3e929c70187b301  1827474 B
anchor PRE line 10136, POST line 10139
```

The spliced file is `appH-spliced-r2.tex`; its out-of-repo compile certificate is
`out-cert-r2.txt` (finding F3). The PRE pin is the current working-tree file, which
carries the uncommitted 336/337 integrations; the integrator must re-verify the pin
and the anchor against the tree at integration time.

```latex
\paragraph{Missing step (i) is gated by Problem~A: the dependency structure of the cut / \(\partial M\) identification (structural data; bounded determination).}
Missing step~(i) asks for a derivation, not a retained dictionary, of the identification between a Presentation-A boundary cut and \(\partial M\) under which the cut entropy becomes the local density \eqref{eq:Sent-exp}. This identification is not derived in the integrated corpus and depends on Problem~A. Concretely, the Presentation-A algebra of Definition~\ref{def:rhoD} is constructed on nonconstant backgrounds only at first order in the background gradient within the Darboux class, and that construction reaches neither the state prepared by the background dynamics, nor general non-Darboux backgrounds, nor orders beyond the first, nor the identification sub-problem of the missing step; constructing the algebra in general, with its slice, canonical momenta, state and centre, is the first sub-problem of Problem~A route~(b) and is not constructed (Sections~\ref{sec:status-A} and~\ref{sec:ch6-modular}). The associated cut-region identification uses Assumption~\ref{ass:emergent-op}, which is recorded as assumed and not derived, and reading the cut slice as a time slice uses Assumption~\ref{ass:lorentzian}. The reduction of the cut entropy to \eqref{eq:Sent-exp} is therefore a dictionary-type identification that is not derived. Missing step~(i) is gated by Problem~A; the supplies it requires are not available within the current core. Problem~G remains open and PROGRAMME CONDITIONAL.
```

What is kept: the anchor paragraph and everything after it are unchanged. No existing
equation is removed or replaced. The paragraph closes with the scoped status sentence
and changes no label.

Stale passages elsewhere: none in the immediate neighbourhood of the anchor (the 337
insertion at appH L10108-10134 already records "gated by Problem~A"; this paragraph
consolidates that dependency chain and does not contradict it). Two deferred stale
records remain, both flagged by the 326 review (M3) and both left unedited because an
edit to either triggers a protocol 3(c) full scan: `chapters/ch06-entanglement-equilibrium.tex`
L162-170, and `chapters/appH-microscopic-proofs.tex` L10021-10028 -- the latter inside
this same Problem~G section, ~108 lines above the anchor, and carrying the same
superseded characterisation ("on nonconstant backgrounds it is not constructed"; "a
first-order construction ... not of the algebra") that the 325/326 lift supersedes.
Neither is touched by this package; both are recorded for the author.

Right-margin discipline: the payload contains no inline formula that cannot fit a line
(the longest math atoms are `\(\partial M\)` and `\eqref{eq:Sent-exp}`); the integrator
should still run the build scan before merging.

## Verification scripts

- `verify_corpus_audit.py` (this folder, round 2): reproducible corpus-citation audit.
  Checks (i) the two gating statements, (ii) the "not derived" statement, (iii) the
  325/326 scope record in both directions — what the first-order Darboux-class lift
  **does** construct and what its scope sentences say it does **not** (the round-1
  ch06 "not constructed" support check is re-pointed here; the ch06 sentences are kept
  as `record` checks, explicitly not support), (iv) the route-(b) sub-problem 1
  attribution, (v) the `ass:emergent-op` / `ass:lorentzian` dependency statements,
  (vi) that `ass:emergent-op` is "assumed and not derived", (vii) that every label the
  proposal or the payload cites is defined — now including `def:rhoD` and
  `sec:status-A`, (viii) that the payload's `\ref` set, **parsed from
  `payload_src_r2.tex` rather than hard-coded**, equals the expected six labels,
  (ix) the F1 guard: the payload carries the corrected sentence and contains none of
  the superseded round-1 wording, (x) that the insertion anchor occurs exactly once,
  (xi) that the payload's `latex` block in `proposal-r2.md` is byte-identical to
  `payload_src_r2.tex` (so the document and the certified bytes cannot drift), and
  (xii) that `appH-spliced-r2.tex` round-trips to the current PRE bytes
  (`POST == PRE[:j] + payload + PRE[j:]`, recovery of PRE, and exact byte accounting).
- **Self-test (no check may be vacuously true).** Every needle check is re-run against
  a source with **all** occurrences decoy-mutated and must report MISS; every *support*
  needle must occur exactly once in its source, so each check pins the intended passage
  rather than any of several (round 1 cited "which is not derived", which occurs 5
  times, and "and close nothing in Problem~A", which occurs 47 times — both upgraded
  to unique strings in round 2); the F1 guard is re-run on two corrupted payloads and
  must fire; the splice equality and the round-trip recovery are re-run on one-byte
  corruptions and must break.
- **Reproduction pack:**
  - Command: `python -I verify_corpus_audit.py` (run from this folder; the script
    resolves the repo root relative to its own path, so it also runs from the repo root).
  - Expected invariant output: `TOTAL CHECKS: 45 | FAILURES: 0` and `AUDIT PASSED`,
    exit code 0. Captured in `verify_corpus_audit_output_r2.txt`.
  - Payload and splice, independently of the audit:
    `python -I proposals/338-g-item-i-cut-boundary-gating/make_payload_338_r2.py` from
    the repo root must print `payload guards: CLEAN`, 22 `CTRL-* FIRED` lines,
    `CTRL-escape-survival FIRED`, `INS ... 1568 B CRLF=3`, `POST ... 1827474 B` and
    `GENERATE OK`.
  - Compile certificate:
    `python -I scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/338-g-item-i-cut-boundary-gating/appH-spliced-r2.tex --probe "the identification sub-problem of the missing step" --probe "Missing step (i) is gated by Problem A"`
    must print `CERT PASS` with rc=[0,0,0,0], 0 undefined citations/references,
    0 multiply-defined, `Overfull hbox: total 1, > 2.0pt 0, max 0.245pt`, 716 pages,
    both probes found, `git diff --check rc=0`, trailing-space control FIRED.
    Captured in `out-cert-r2.txt`. The scratch directory is outside the repository and
    is removed by the kit.
  - This is a text/label/splice audit, not an algebraic check; there is no sympy
    identity because the proposal is a structural dispatchability determination.

## Decisions Taken

- **Target chosen:** avenue (1) / item (i), because the orchestrator explicitly asked
  whether it is dispatchable within-core, and it is the upstream gate for (iii), (iv)
  and the matrix-derived G route. Rejected alternative: redirecting to a different
  critical-path problem (C, D1, E) without first resolving the dispatched question;
  those are deeper and the dispatched question is a prerequisite for any G-chain work.
- **Route attribution:** recorded as gated by Problem A with the algebra supply located
  in Problem A route-(b) sub-problem 1 (per appH L3711-3714), rather than attributing
  item (i) to route (a) outright. Rejected alternative: calling item (i) "route (a)"
  without qualification, which the corpus does not support (item (i) is stated in
  route-(b) "without Assumption ass:dictionary" terms).
- **Framing:** recorded as a bounded dispatchability determination plus a consolidating
  conditional paragraph, rather than as a derivation, because the identification is not
  derivable within-core. This follows the "a no-go is a fork, not a stop" directive:
  the proposal lists the hypotheses the obstruction depends on and the relaxation each
  points to (the Problem A algebra supply; discharge of `ass:emergent-op` and
  `ass:lorentzian`).
- **Manuscript change:** propose one consolidating paragraph. Rejected alternative: no
  manuscript change. The consolidation is consistent with how 336/337 recorded
  structural data and makes the full dependency chain explicit for dispatch planning.

### Round-2 decisions

- **F1 re-scoping, propagated to the proposal prose (not only the payload).** The
  gatekeeper's required action named the payload sentence. Round 1 carried the same
  superseded characterisation in Result item 1, Step 3 and Remaining open step; leaving
  those untouched would have made the proposal contradict its own corrected payload.
  All three are re-scoped to the integrated 325/326 record. Rejected alternative:
  correcting only the payload and leaving the prose stale — rejected because the
  prose would then assert as corpus fact what the payload denies.
- **The ch06 staleness is recorded, not fixed.** ch06 L162-170 is now unqualifiedly
  inaccurate in light of the integrated lift. Editing it would change a
  definition-bearing chapter section and trigger a protocol 3(c) full scan, which is
  outside this proposal's scope and outside the gatekeeper's required action. Round 2
  therefore (a) stops relying on ch06 for the algebra-supply claim, (b) re-points the
  audit's support check at the appH 325/326 scope record, and (c) records the ch06
  sentences as `record`-tier checks with an explicit "NOT relied on" label. The
  bookkeeping item is handed to the author/orchestrator in "Author decision needed".
  Rejected alternative: silently dropping the ch06 citation — rejected because the
  corrected payload still cites `sec:ch6-modular`, for the `ass:emergent-op` /
  `ass:lorentzian` dependencies, which the round-1 review verified as current.
- **F4 not applied.** The payload's closing sentence is kept as
  "Problem~G remains open and PROGRAMME CONDITIONAL.", identical to the 336 and 337
  closers. Reasons: (i) F4 is explicitly optional and "Not gating"; (ii) keeping the
  payload byte-identical to the corrected snippet the gatekeeper compile-certified
  means the gatekeeper's existing verification transfers without re-deriving a
  sentence nobody wrote, and the certificate shipped in round 2 covers exactly the
  text proposed for integration; (iii) the convention each closer satisfies is "close
  with one scoped status sentence", which all three do — the redundancy is stylistic,
  not a defect. Rejected alternative: varying the closer to lead with the
  missing-step-(i) status. That is a one-sentence edit the integrator can make at
  integration time if the author prefers; it changes no claim, so it is not worth
  breaking byte-identity with the certified text for.
- **Audit needles upgraded to unique strings.** Round 1's audit pinned "which is not
  derived" (5 occurrences in appH) and "and close nothing in Problem~A" (47
  occurrences). Both would still pass if the intended passage were deleted. Round 2
  replaces them with unique substrings of the intended passages and adds a check that
  every *support* needle occurs exactly once. This was found by the round-2
  self-test, not by inspection.
- **The round-1 audit script found five real bugs in itself before passing.** The first
  round-2 run reported 5 failures: a payload-label-set equality that included a label
  the payload does not cite (`sec:status-G`, cited by the proposal text but not by the
  inserted paragraph); a CRLF normaliser off by one blank line (1566 B against the
  kit's 1568 B); two needles whose falsification test removed only the first of several
  occurrences; and a splice round-trip that sliced PRE at the anchor's POST offset and
  searched the anchor's inner text instead of the full `\paragraph{...}` the generator
  splices on. All five are fixed; the fixes are why the check count moved from 18 to
  45. The round-1 script is preserved unmodified as `verify_corpus_audit_r1.py` (sha1
  0312e4d6564ff7fa8764abb7b18bc34f7493c8c0, 5015 B); its captured output was never
  overwritten and remains at its original path `verify_corpus_audit_output.txt`.

## Milestone assessment

Routine. No MILESTONE.md trigger fires: no critical-path problem is closed, no missing
link is closed without new inputs, and no core assumption is changed.

## Status-label recommendation

None. Problem G stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL; Problem A stays OPEN
/ CRITICAL PATH / PROGRAMME CONDITIONAL. No label edit is made or recommended.

## Author decision needed

None for label, scope or core. No status, priority or completion label is changed; no
core assumption is altered; spacetime remains emergent. The routing consequence — that
the next G-chain step is gated behind Problem A — is recorded in "Remaining open step"
for the orchestrator's dispatch decision.

## Remaining open step

To close the original target of item (i) one would still need, within-core or by author
action: a construction of the Presentation-A algebra (slice, momenta, state, centre) on
the relevant nonconstant background **beyond the first-order Darboux-class lift** — in
particular with the state prepared by the background dynamics and with the
identification sub-problem that 325/326 explicitly do not reach (Problem A route-(b)
sub-problem 1); a discharge of
`ass:emergent-op` for the cut-region-to-maximal-slice identification; a discharge of
`ass:lorentzian` for the time-slice reading; and a derived (not retained) dictionary
identification of the cut with \(\partial M\) under which the cut entropy reduces to
`eq:Sent-exp`. Until then item (i), and hence the matrix-derived G route, remain open.
The upstream gating problem is Problem A; findings that transfer there are the three
unsupplied dependencies listed in the Result section.

## Special instructions for the gatekeeper

- The proposal is a **dispatchability determination**, not a derivation. Do not read it
  as closing item (i) or any part of Problem G or Problem A.
- The central checkable content is the dependency trace in "Research and reasoning"
  Steps 1-5 and the corpus audit. Re-run `verify_corpus_audit.py`; every cited passage
  must occur and the anchor must be unique.
- The proposed paragraph must not be asserted to derive the identification; it records
  that the identification is gated and not derived.
- Scope limit: the conclusion "not dispatchable within-core" is conditional on Problem A
  remaining non-core and on the cited corpus records being current. If the Problem A
  algebra supply (route-(b) sub-problem 1) or `ass:emergent-op` / `ass:lorentzian` is
  advanced, the conclusion must be revisited.
- What must NOT be asserted: that Problem A is closed, that `ass:emergent-op` or
  `ass:lorentzian` is discharged, or that the G chain is closed.
- **Round-2 specific.** The payload is byte-identical to `payload_src_r2.tex` and to
  the text you certified; `verify_corpus_audit.py` now checks that mechanically, so
  re-run it rather than diffing by eye. The payload's closing status sentence is
  unchanged from round 1 (finding F4 deliberately not applied — see "Decisions
  Taken"); if you prefer the varied closer it is a one-sentence edit that changes no
  claim, but the shipped certificate covers the text as it stands.
- **Open bookkeeping item, not a finding against this proposal.** Two deferred stale
  records remain, both flagged by the 326 review (M3): ch06 L162-170, now
  unqualifiedly inaccurate in light of the integrated 325/326 lift (your F1 note), and
  appH L10021-10028 -- inside this same Problem~G section, ~108 lines above the
  anchor, with the same superseded characterisation. This proposal edits neither and
  does not claim to; the audit records the ch06 strings as `record`-tier, explicitly
  not support. Scheduling that edit is an author/orchestrator decision because an edit
  to either triggers a protocol 3(c) full scan.
- Please re-check the three prose re-scopings (Result item 1, Step 3, Remaining open
  step) against your corrected snippet: they were not in your required-action list, and
  I propagated F1 to them so the proposal does not contradict its own payload. They
  add no claim; every clause restates appH L3557-3634, L3627-3633, L3638-3641,
  L3659-3661 or L3711-3714.