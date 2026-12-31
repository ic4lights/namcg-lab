# apply_r2_corrections.py
# Builds proposal-r2.md from proposal-r1.md by exact, asserted single-occurrence
# replacements, so the round-2 diff is provably limited to the gatekeeper's
# corrections (F1, F2) and the revision note. Every replacement asserts that its
# old text occurs exactly once; a miss aborts before any file is written.
#
# Style note: proposal-r1.md uses U+2014 em-dashes in prose and contains no "--".
# New prose below therefore uses \u2014; literal command flags (`git diff --check`,
# `--probe`) keep their double hyphen.
#
# Run from anywhere:  python -I apply_r2_corrections.py
import io, os

HERE = os.path.dirname(os.path.abspath(__file__))
R1 = os.path.join(HERE, "proposal-r1.md")
R2 = os.path.join(HERE, "proposal-r2.md")

s = io.open(R1, "r", encoding="utf-8", newline="").read()
assert "\r\n" not in s, "proposal-r1.md is not LF"
orig = s
n_applied = 0

def rep(old, new, tag):
    global s, n_applied
    c = s.count(old)
    if c != 1:
        raise SystemExit("ABORT [%s]: old text occurs %d times (must be exactly 1)" % (tag, c))
    s = s.replace(old, new, 1)
    n_applied += 1
    print("applied", tag)

# ---------------------------------------------------------------- title + revision note
rep("# Proposal 338-g-item-i-cut-boundary-gating, round 1\n",
    """# Proposal 338-g-item-i-cut-boundary-gating, round 2

## Revision note (round 2)

Round 2 applies the round-1 gatekeeper review (`review-r1.md`; verdict ACCEPT WITH
REQUIRED REVISIONS, MILESTONE: none, FLAGS: none, PROGRESS: first, OPEN: 0/1). All
four findings are addressed. **The central dispatchability determination is
unchanged**: the integrated 325/326 progress explicitly closes nothing in Problem~A
and does not reach the identification sub-problem, so the algebra supply is still
unsupplied and item (i) is still not dispatchable within-core.

- **F1 (major) \u2014 applied.** The payload's algebra-supply sentence contradicted the
  integrated 325/326 record. It is replaced, verbatim, by the gatekeeper's corrected
  snippet (`review-r1.md`, "Corrected snippet"). The same re-scoping is propagated to
  the proposal's own prose wherever it repeated the superseded characterisation:
  Result item 1, Research and reasoning Step 3, and Remaining open step. No new
  mathematics, assumption or claim is introduced: every clause of the corrected
  sentence restates an integrated record (appH L3560-3562, L3627-3633, L3638-3641,
  L3659-3661, L3711-3714).
- **F2 (minor) \u2014 applied.** Claim classification bullet 3 is split into three bullets
  separating what **is** constructed (the first-order Darboux-class lift of the
  Presentation-A algebra) from what is **not** (orders beyond the first, general
  non-Darboux backgrounds, the state prepared by the background dynamics, the
  identification sub-problem), and records that the ch06 sentence relied on in round 1
  is superseded by that lift.
- **F3 (minor, process) \u2014 applied.** The package now ships the payload source
  (`payload_src_r2.tex`), the generator (`make_payload_338_r2.py`: payload_kit guards
  with all 22 positive controls FIRED, plus an escape-survival check with its own
  positive control), the spliced file (`appH-spliced-r2.tex`) and an out-of-repo
  compile certificate (`out-cert-r2.txt`): **CERT PASS**, rc=[0,0,0,0], 0 undefined
  citations, 0 undefined references, 0 multiply-defined, Overfull hbox total 1 /
  max 0.245pt / none above 2pt, 716 pages, both PDF probes found, `git diff --check`
  clean, trailing-space control FIRED. These are the invariants the gatekeeper
  recorded for the corrected snippet.
- **F4 (minor, stylistic) \u2014 considered, not applied.** See "Decisions Taken".

Round-2 file inventory (all inside this folder; nothing under `chapters/` or `bib/`
was touched): `proposal-r2.md`, `verify_corpus_audit.py` (updated; round-1 bytes
preserved as `verify_corpus_audit_r1.py`, sha1
0312e4d6564ff7fa8764abb7b18bc34f7493c8c0, 5015 B),
`verify_corpus_audit_output_r2.txt`, `payload_src_r2.tex`, `make_payload_338_r2.py`,
`out-generate-r2.txt`, `appH-spliced-r2.tex`, `out-cert-r2.txt`,
`apply_r2_corrections.py`, `diff_r1_r2.txt`. `proposal-r1.md`, `review-r1.md` and
`verify_corpus_audit_output.txt` are unchanged.

""", "title+revision note")

# ---------------------------------------------------------------- Result item 1
rep("""1. the Presentation-A algebra, together with its slice, canonical momenta and state,
   is **not constructed** on nonconstant backgrounds; the corpus places this
   construction in Problem A's route-(b) sub-problem 1 and states that constructing it
   is part of Problem A (ch06, `sec:ch6-modular`; appH Missing step);""",
    """1. the Presentation-A algebra **is** constructed on nonconstant backgrounds, but only
   at first order in the background gradient within the Darboux class (the integrated
   325/326 lift, appH L3557-3634, L3636-3700), and that construction reaches neither
   the state prepared by the background dynamics, nor general non-Darboux backgrounds,
   nor orders beyond the first, nor the identification sub-problem of the missing step
   (appH L3627-3633); constructing the algebra in general, with its slice, canonical
   momenta, state and centre, is the first sub-problem of Problem A route (b) and is
   not constructed (appH L3711-3714);""", "Result item 1 (F1)")

# ---------------------------------------------------------------- Source reading
rep("`ass:bdy-EE`), ch06 (`sec:ch6-modular`). No file was unreadable.",
    """`ass:bdy-EE`), ch06 (`sec:ch6-modular`). No file was unreadable.

Round 2 adds, per gatekeeper finding F1: appH L3557-3634 (the integrated 325
constant-block restriction lift in the Darboux class, ingredients (i)-(v) and its
scope sentences), L3636-3700 (the integrated 326 orbit-covariance and dressed-centre
paragraph, including "with no selection input" and "buy canonicity ... and not
constructibility"), L3702-3727 (the Problem A Missing step and its two route-(b)
sub-problems), and ch06 L118-187 re-read to identify the superseded characterisation.
The labels `def:rhoD` (ch06 L176) and `sec:status-A` (appH L13), cited by the
corrected sentence, were verified defined. No file was unreadable.""", "Source reading")

# ---------------------------------------------------------------- Step 3
rep("""**Step 3 \u2014 the algebra supply is missing.** Section `sec:ch6-modular` records that on
nonconstant backgrounds "the slice, the momenta and the state ... and with them the
algebra, are not constructed; constructing them is part of Problem A." What does exist
is, under a selection taken as input, "a selection-based first-order construction of a
commuting dressing of the \\(J_\\mu\\) and of its joint spectral projections, not of the
algebra," for coordinate matrices within Hilbert-Schmidt distance of a Darboux tuple.
The Problem A Missing step places "constructing that algebra on nonconstant backgrounds,
with its slice, canonical momenta, state and centre" in **route (b) sub-problem 1**. So
the object item (i) needs (the algebra, not just the projections) is not built.""",
    """**Step 3 \u2014 the general algebra supply is missing.** The corpus now records two things,
and round 1 of this proposal conflated them (gatekeeper finding F1).

*What **is** constructed.* The integrated 325/326 paragraphs build "the Presentation-A
algebra of Definition~`def:rhoD` ... on nonconstant backgrounds at first order in the
background gradient" for coordinate matrices within Hilbert-Schmidt distance of a
Darboux tuple \u2014 slice, cut, momenta, lifted state and centre (appH L3557-3634) \u2014 and
326 runs the construction "with no selection input" (L3638-3641), the selection inputs
buying "canonicity ... and not constructibility" (L3659-3661). Their own scope
sentences record what is not built: "They do not construct the state prepared by the
background dynamics, the electric centre or a gauge-invariant subalgebra on the
noncommuting background itself, general non-Darboux backgrounds, the Lorentzian form,
orders beyond the first, the \\(\\mathcal R_b\\) cover lift, or the identification
sub-problem of the missing step recorded below, and they do not derive
Assumption~`ass:dictionary`, and close nothing in Problem~A" (L3627-3633), restated at
L3694-3698.

*What is **not** constructed.* The general algebra. The Problem A Missing step places
"constructing that algebra on nonconstant backgrounds, with its slice, canonical
momenta, state and centre" in **route (b) sub-problem 1** (L3711-3714). So the object
item (i) needs \u2014 the algebra beyond the first-order Darboux lift, together with the
identification sub-problem that 325/326 explicitly do not reach \u2014 is not built.

The round-1 wording followed ch06 `sec:ch6-modular` ("the slice, the momenta and the
state ... and with them the algebra, are not constructed", L162-164) and its
"selection-based" qualifier (L167-170). Both predate the 325/326 lift; the 326 review
(M3) flagged the "selection-based" characterisation as weakened and deferred the ch06
edit because it would trigger a protocol 3(c) full scan. That ch06 bookkeeping item is
open and is **not** resolved by this proposal; round 2 therefore rests on the appH
records rather than on ch06.""", "Step 3 (F1)")

# ---------------------------------------------------------------- Claim classification
rep("""- The Presentation-A algebra/slice/state are not constructed on nonconstant backgrounds:
  **established** (corpus fact, ch06 L162-164).""",
    """- The Presentation-A algebra **is** constructed on nonconstant backgrounds at first
  order in the background gradient within the Darboux class (slice, cut, momenta,
  lifted state, centre), with no selection input: **established** (corpus fact, appH
  L3557-3562, L3638-3641 \u2014 the integrated 325/326 lift).
- That construction does **not** reach the state prepared by the background dynamics,
  the electric centre or a gauge-invariant subalgebra on the noncommuting background,
  general non-Darboux backgrounds, the Lorentzian form, orders beyond the first, the
  \\(\\mathcal R_b\\) cover lift, or the identification sub-problem of the missing
  step, and it closes nothing in Problem A: **established** (corpus fact, appH
  L3627-3633, restated L3694-3698).
- The ch06 `sec:ch6-modular` sentence "the slice, the momenta and the state ... and
  with them the algebra, are not constructed" (ch06 L162-164), which round 1 cited as
  current support, is **superseded** by that lift, and its "selection-based" qualifier
  (L167-170) was flagged as weakened by the 326 review (M3): **established as a record
  of what ch06 says, NOT established as a current fact about the corpus**. Round 2
  relies on it for nothing; the ch06 edit is an open bookkeeping item outside this
  proposal's scope.""", "Claim classification bullet 3 (F2)")

# ---------------------------------------------------------------- payload sentence (F1)
rep("""Concretely, the Presentation-A algebra is available on Darboux tuples only as a selection-based first-order dressing of the joint spectral projections, not of the algebra, and the slice, the momenta and the state on nonconstant backgrounds, and with them the algebra, are not constructed; constructing them is part of Problem~A (Section~\\ref{sec:ch6-modular}).""",
    """Concretely, the Presentation-A algebra of Definition~\\ref{def:rhoD} is constructed on nonconstant backgrounds only at first order in the background gradient within the Darboux class, and that construction reaches neither the state prepared by the background dynamics, nor general non-Darboux backgrounds, nor orders beyond the first, nor the identification sub-problem of the missing step; constructing the algebra in general, with its slice, canonical momenta, state and centre, is the first sub-problem of Problem~A route~(b) and is not constructed (Sections~\\ref{sec:status-A} and~\\ref{sec:ch6-modular}).""",
    "payload sentence (F1)")

# ---------------------------------------------------------------- Proposed changes prose
rep("""The payload is inserted **before** this anchor (i.e. after the 337 one-loop-EOM
paragraph, which ends "and Problem~G remains open and PROGRAMME CONDITIONAL."). The
payload ends with a CRLF so the splice adds exactly the payload bytes.""",
    """The payload is inserted **before** this anchor (i.e. after the 337 one-loop-EOM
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
and the anchor against the tree at integration time.""", "Proposed changes prose")

# ---------------------------------------------------------------- Verification scripts
rep("""- `verify_corpus_audit.py` (this folder): reproducible corpus-citation audit. Checks
  (i) the two gating statements, (ii) the "not derived" statement, (iii) the "not
  constructed / part of Problem A" statement and the "not of the algebra" / Darboux-tuple
  qualifications, (iv) the `ass:emergent-op` / `ass:lorentzian` dependency statements,
  (v) that `ass:emergent-op` is "assumed and not derived," (vi) that every label cited
  by the payload is defined, and (vii) that the insertion anchor occurs exactly once.
- **Reproduction pack:**
  - Command: `python -I verify_corpus_audit.py` (run from this folder; the script
    resolves the repo root relative to its own path, so it also runs from the repo root).
  - Expected invariant output: `TOTAL CHECKS: 18 | FAILURES: 0` and `AUDIT PASSED`,
    exit code 0. Captured in `verify_corpus_audit_output.txt`.
  - This is a text/label audit, not an algebraic check; there is no sympy identity
    because the proposal is a structural dispatchability determination.""",
    """- `verify_corpus_audit.py` (this folder, round 2): reproducible corpus-citation audit.
  Checks (i) the two gating statements, (ii) the "not derived" statement, (iii) the
  325/326 scope record in both directions \u2014 what the first-order Darboux-class lift
  **does** construct and what its scope sentences say it does **not** (the round-1
  ch06 "not constructed" support check is re-pointed here; the ch06 sentences are kept
  as `record` checks, explicitly not support), (iv) the route-(b) sub-problem 1
  attribution, (v) the `ass:emergent-op` / `ass:lorentzian` dependency statements,
  (vi) that `ass:emergent-op` is "assumed and not derived", (vii) that every label the
  proposal or the payload cites is defined \u2014 now including `def:rhoD` and
  `sec:status-A`, (viii) that the payload's `\\ref` set, **parsed from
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
  times, and "and close nothing in Problem~A", which occurs 47 times \u2014 both upgraded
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
    identity because the proposal is a structural dispatchability determination.""",
    "Verification scripts")

# ---------------------------------------------------------------- Decisions Taken
rep("""- **Manuscript change:** propose one consolidating paragraph. Rejected alternative: no
  manuscript change. The consolidation is consistent with how 336/337 recorded
  structural data and makes the full dependency chain explicit for dispatch planning.""",
    """- **Manuscript change:** propose one consolidating paragraph. Rejected alternative: no
  manuscript change. The consolidation is consistent with how 336/337 recorded
  structural data and makes the full dependency chain explicit for dispatch planning.

### Round-2 decisions

- **F1 re-scoping, propagated to the proposal prose (not only the payload).** The
  gatekeeper's required action named the payload sentence. Round 1 carried the same
  superseded characterisation in Result item 1, Step 3 and Remaining open step; leaving
  those untouched would have made the proposal contradict its own corrected payload.
  All three are re-scoped to the integrated 325/326 record. Rejected alternative:
  correcting only the payload and leaving the prose stale \u2014 rejected because the
  prose would then assert as corpus fact what the payload denies.
- **The ch06 staleness is recorded, not fixed.** ch06 L162-170 is now unqualifiedly
  inaccurate in light of the integrated lift. Editing it would change a
  definition-bearing chapter section and trigger a protocol 3(c) full scan, which is
  outside this proposal's scope and outside the gatekeeper's required action. Round 2
  therefore (a) stops relying on ch06 for the algebra-supply claim, (b) re-points the
  audit's support check at the appH 325/326 scope record, and (c) records the ch06
  sentences as `record`-tier checks with an explicit "NOT relied on" label. The
  bookkeeping item is handed to the author/orchestrator in "Author decision needed".
  Rejected alternative: silently dropping the ch06 citation \u2014 rejected because the
  corrected payload still cites `sec:ch6-modular`, for the `ass:emergent-op` /
  `ass:lorentzian` dependencies, which the round-1 review verified as current.
- **F4 not applied.** The payload's closing sentence is kept as
  "Problem~G remains open and PROGRAMME CONDITIONAL.", identical to the 336 and 337
  closers. Reasons: (i) F4 is explicitly optional and "Not gating"; (ii) keeping the
  payload byte-identical to the corrected snippet the gatekeeper compile-certified
  means the gatekeeper's existing verification transfers without re-deriving a
  sentence nobody wrote, and the certificate shipped in round 2 covers exactly the
  text proposed for integration; (iii) the convention each closer satisfies is "close
  with one scoped status sentence", which all three do \u2014 the redundancy is stylistic,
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
  searched the anchor's inner text instead of the full `\\paragraph{...}` the generator
  splices on. All five are fixed; the fixes are why the check count moved from 18 to
  45. The round-1 script is preserved unmodified as `verify_corpus_audit_r1.py` (sha1
  0312e4d6564ff7fa8764abb7b18bc34f7493c8c0, 5015 B); its captured output was never
  overwritten and remains at its original path `verify_corpus_audit_output.txt`.""",
    "Decisions Taken (round 2)")

# ---------------------------------------------------------------- Remaining open step
rep("""To close the original target of item (i) one would still need, within-core or by author
action: a construction of the Presentation-A algebra (slice, momenta, state, centre) on
the relevant nonconstant background (Problem A route-(b) sub-problem 1); a discharge of""",
    """To close the original target of item (i) one would still need, within-core or by author
action: a construction of the Presentation-A algebra (slice, momenta, state, centre) on
the relevant nonconstant background **beyond the first-order Darboux-class lift** \u2014 in
particular with the state prepared by the background dynamics and with the
identification sub-problem that 325/326 explicitly do not reach (Problem A route-(b)
sub-problem 1); a discharge of""", "Remaining open step (F1)")

# ---------------------------------------------------------------- Special instructions
rep("""- What must NOT be asserted: that Problem A is closed, that `ass:emergent-op` or
  `ass:lorentzian` is discharged, or that the G chain is closed.""",
    """- What must NOT be asserted: that Problem A is closed, that `ass:emergent-op` or
  `ass:lorentzian` is discharged, or that the G chain is closed.
- **Round-2 specific.** The payload is byte-identical to `payload_src_r2.tex` and to
  the text you certified; `verify_corpus_audit.py` now checks that mechanically, so
  re-run it rather than diffing by eye. The payload's closing status sentence is
  unchanged from round 1 (finding F4 deliberately not applied \u2014 see "Decisions
  Taken"); if you prefer the varied closer it is a one-sentence edit that changes no
  claim, but the shipped certificate covers the text as it stands.
- **Open bookkeeping item, not a finding against this proposal.** ch06 L162-170 is now
  unqualifiedly inaccurate in light of the integrated 325/326 lift (your F1 note). This
  proposal does not edit ch06 and does not claim to; the audit records the ch06 strings
  as `record`-tier, explicitly not support. Scheduling that edit is an
  author/orchestrator decision because it would trigger a protocol 3(c) full scan.
- Please re-check the three prose re-scopings (Result item 1, Step 3, Remaining open
  step) against your corrected snippet: they were not in your required-action list, and
  I propagated F1 to them so the proposal does not contradict its own payload. They
  add no claim; every clause restates appH L3557-3634, L3627-3633, L3638-3641,
  L3659-3661 or L3711-3714.""", "Special instructions")

# ---------------------------------------------------------------- write
assert s != orig
assert s.count("# Proposal 338-g-item-i-cut-boundary-gating, round 2") == 1
assert s.split("\n")[0] == "# Proposal 338-g-item-i-cut-boundary-gating, round 2"
out = s.replace("\r\n", "\n")
assert "\r" not in out, "CRLF crept in"
assert not out.startswith("\ufeff"), "BOM"
with io.open(R2, "w", encoding="utf-8", newline="") as f:
    f.write(out)
print()
print("replacements applied:", n_applied)
print("wrote", R2, len(out.encode("utf-8")), "B")