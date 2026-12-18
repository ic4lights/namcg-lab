# Proposal 220-b-pstar-connection-conditions-dtn, round 2

Revision round addressing `review-r1.md` (verdict: ACCEPT WITH REQUIRED REVISIONS | none | none |
PROGRESS: first | OPEN: 0/1). Work date 2026-12-15. Branch `local/gpu` (checked out; no git write
commands run). Researcher agent.

The round-1 payload mathematics was independently re-derived and found SOUND; both plan-hazards are
satisfied and the mechanics reproduce. This round makes **no payload change**: it applies the single
required record correction (Finding 1, verbatim from the review), applies the recommended test-hygiene
fix (Finding 2, with the pinned-file supersession convention), re-verifies every pin, and re-runs the
verification scripts. The deliverable is the corrected record plus `proposal-r2.md`; the payload
(`payload_src_r1.tex`, `appH-spliced-r1.tex`) is byte-identical and ready for integration as-is.

## Result

Two record-level corrections, both directed by `review-r1.md`, are applied and verified; the payload
is unchanged and its pins are re-confirmed.

1. **Finding 1 (MAJOR, required) — applied verbatim.** The false claim that the \(P_\ast\)-coupling
   conditions are "quadratic in the jet variables" is replaced, in both directed locations
   (`proposal-r1.md` §"Remaining open step" and `JOURNAL.md` §"Remaining open step"), by the review's
   corrected snippet **verbatim** (no rewording, no new physics, no new assumptions). The corrected
   obstruction (an established identity, verified by the gatekeeper in review-r1 §8): the \(P_\ast\)-
   system is **linear** in the jet variables, and the obstruction to transferring the recorded
   \(P\)-uniqueness consequence is that the \(P_\ast\)-coupling conditions are **different equations**
   (sign-reversed on mixed components), so the recorded implication chain does not apply — **not**
   nonlinearity. The \(P_\ast\)-uniqueness question remains **unresolved**; the next step is a linear
   jet-space / polynomial-profile analysis, exactly as the snippet states.
2. **Finding 2 (MINOR, recommended) — applied.** The `pstar_dtn.py` E2 claim "\(D_{OS^\ast}\neq0\)" is
   now gated by a `report()` call, so `ALL PASS` strictly asserts it. The original script bytes are
   preserved first (`pstar_dtn_r1-original.py`, pinned-file supersession). The new gate is shown to
   have teeth (it evaluates a computed condition and fires on a false claim; not a vacuous pass).
3. **Observation (no action) — checked, not tightened.** The corrected open-step text and the claim
   table do not read C5 as evidence of teeth on the constant-rescaling direction; left as-is per the
   review's "no action" (reasoning in the findings table).

**No label changes.** Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. The package's
DERIVED status is unchanged: PROGRAMME-CONDITIONAL scoped derivation; it closes nothing.

## Target and status

- **Problem:** B (replica Ward identity / fixed-volume tensor-block stationarity).
- **Current status (problem-ledger appendix, appH L2203-2205):** `Status: OPEN. Priority: CRITICAL
  PATH. Completion: PROGRAMME CONDITIONAL.` Re-verified at the PRE pin (unchanged this round).
- **Original target:** derive from the microscopic dynamics \(\delta S_D=0\) for the allowed
  fixed-volume variations and establish the area contribution and its relation to the emergent metric
  (appH L2225-2234). Untouched by this package.
- **This edge's target:** recompute the connection-sector conditions (appH L2702-2706) and the DtN
  comparison (appH L2715) with \(P_\ast\) in place of \(P\), recorded inputs only; state input (I) as
  a hypothesis; do not re-enter the item-217 class (P) or item-218 Lemma O no-go. Done in r1; r2
  corrects the record's open-step characterization.
- **Dependencies:** item 144 (the \(P\)-conditions), item 146 (the DtN machinery), item 218 (Lemma G /
  the \(P_\ast\) index map and input (I)), item 219 (re-tiering of L2715/L2721). Unchanged.
- **Classification:** PROGRAMME-CONDITIONAL scoped derivation (unchanged). Not closure.

## Source reading

**digest + targeted reads** (unchanged from r1; this round adds no new manuscript claim). Digest
status: the working tree is permanently dirty, so `make_digest --check` is not treated as evidence of
freshness; the PRE pin was re-verified by hash instead. For round 2 the files read in full or in the
targeted ranges bearing on the edits: `review-r1.md` (in full, including the "Corrected snippet" at
L105-111), `proposal-r1.md` §"Remaining open step" (L351-363) and the claim-classification table,
`JOURNAL.md` §"Remaining open step" (L76-82) and the pins/scripts tables, `pstar_dtn.py` (in full;
the E2 block L207-217 is the edit site), `test_pins_r1.py` (in full), and the r1 output files
`pstar_dtn_output.txt`, `pstar_conditions_output.txt`. No file was unreadable. No full scan claimed
(this round changes no definition, assumption, scope statement or status passage; the item is
scan-exempt per review-r1 Conventions).

## Research and reasoning

### Finding 1 — the corrected obstruction (established identity)

The round-1 record asserted the obstruction to the \(P_\ast\)-uniqueness step was that the
\(P_\ast\)-coupling conditions are quadratic in the jet variables (since \(N\) is quadratic in
\(\partial\varpi\)), so the linear null-space analysis does not apply. This is false. The gatekeeper
verified (review-r1 §8, re-derivation item 8): \(N=\bar\Theta\,\partial\,\delta\Theta\) with
\(\delta\Theta=-\bar\Theta\,\mathrm d\varpi\,\bar\Theta\) is **linear** in the second jets of
\(\varpi\); the coupling-residual maps are linear in the profile functions (additivity and
homogeneity, both pairings, checked on random polynomial profiles); \(\delta\rho=0\) and the two
metric PDEs are linear; the C4 generating functions are all linear in the jets. Hence the entire
\(P_\ast\)-system (δρ=0 + two metric PDEs + \(P_\ast\)-coupling conditions) is a **linear** system,
and a jet-space / polynomial-profile null-space analysis applies to it directly. The recorded
\(P\)-uniqueness consequence does not transfer **not** because of nonlinearity but because the
\(P_\ast\)-coupling conditions are different equations (sign-reversed on mixed components), so the
recorded implication chain (\(\partial_\beta A=0,\ \partial_S\delta\omega_{34}=0\) + δρ=0 +
regularity ⟹ dϖ constant) does not apply. The corrected snippet (review-r1 L109) states exactly
this; it introduces no new physics or assumptions. Classification of the corrected obstruction:
**established identity/derivation** (the linearity is verified; the "different equations" diagnosis
is the gatekeeper's, re-derived here as consistent with the C4 structural factor
\(P_nP_m-L_{*\,n}L_{*\,m}=0\) on blocks, \(\pm2\) on mixed).

### Finding 2 — the E2 gate (test hygiene)

Round 1 emitted the E2 claim "\(D_{OS^\ast}\neq0\)" via `print` but did not gate it with `report()`,
so `ALL PASS` did not strictly assert it (the value was nonetheless verified by re-run and by the
gatekeeper's structural cross-check \(D_{OS^\ast}-D_{OS}=(P_mP_n-L_{*\,m}L_{*\,n})F_m\)). Round 2
inserts, as new line 210 of `pstar_dtn.py`, immediately after the existing E2 control report:

```python
            report('E2 %s: D_OS* != 0 (P_*) for c=-2,1' % tag, not ops_zero)
```

`ops_zero` is the computed "all \(D_{OS^\ast}\) differences vanish" flag for the direction, so the
gate asserts the headline claim. Original bytes preserved first (see Verification scripts). The gate
is demonstrated non-vacuous: across the recorded families the condition `not ops_zero` takes **both**
truth values (False on the constant-rescaling direction where \(D_{OS^\ast}=0\), so the gate would
fire there; True on the simplest direction where \(D_{OS^\ast}\neq0\), so it passes), and the real
`report()` prints `FAIL` and flips the pass/fail accumulator on a deliberately false condition.

### Observation — C5 teeth on the constant direction (no action)

For the constant relative rescaling, \(\delta\Theta\) is constant, hence \(N\equiv0\), so its
satisfaction of the coupling conditions is automatic for **any** \(L\); the discriminating content of
C5 for that direction is \(\delta\rho=0\) + the metric system. The review records this so the next
package does not read C5 as evidence that the \(P_\ast\)-system has teeth on the constant direction,
and explicitly states "the proposal does not overclaim this" (no action). I checked the two places a
misreading could enter: (i) the corrected "Remaining open step" text — it does not mention C5 or
teeth, it only states the open step (compute the linear solution space); (ii) the claim-classification
table row "Constant relative rescaling satisfies \(\delta\rho=0\) and the \(P\)- and \(P_\ast\)-
systems | established (C5 teeth)" — the claim itself (satisfaction) is established, and the tag
"(C5 teeth)" labels the direction-satisfies-systems check, not discriminating power on the constant
direction. Neither could be read as the review's cautionary misreading, so per the dispatch
("otherwise leave it") and the review's "no action", **no tightening was made.**

### What did NOT change

The payload (`payload_src_r1.tex`, sha1 `615c2532…`, 2256 B), the spliced POST
(`appH-spliced-r1.tex`, sha1 `3f7c099f…`, 1,337,535 B), the generator (`splice220_r1.py`) and the
compile certificate (`cert220_r1-output.txt`) are untouched. No manuscript-affecting byte changed, so
the out-of-repo compile certificate was **not** re-run (per the hard constraint). `pstar_conditions.py`
is unchanged (re-run only to confirm ALL PASS). No claim, label, scope or status statement changed.

## Claim classification

| Statement | Class |
|---|---|
| The \(P_\ast\)-system is linear in the jet variables; the obstruction to transferring the recorded \(P\)-uniqueness consequence is that the \(P_\ast\)-coupling conditions are different equations (sign-reversed on mixed), not nonlinearity | established (gatekeeper re-derivation review-r1 §8; restated verbatim in the corrected snippet) |
| Whether the \(P_\ast\)-system forces dϖ constant (\(P_\ast\)-uniqueness) | **unresolved** (remaining open step; next step = linear jet-space / polynomial-profile analysis) |
| All round-1 payload results (invariance law, C1-C5, E0-E2) | unchanged from r1; established derivations / sampled exact values as classified in proposal-r1.md |
| Input (I) (\(P_\ast\) selects the conjugate / \(\rho_D\) is the RDM) | input (I), hypothesis (item 218); not used to derive |
| Fixed-volume stationarity \(\delta S_D=0\); area term; ass:EE | unresolved (Problem B target; untouched) |

No new claim is introduced by this round; the only new content is the corrected obstruction sentence,
which restates verified linearity.

## Findings addressed (r1 -> r2)

| Finding | Severity | Action | Where |
|---|---|---|---|
| 1 — false "quadratic in the jet variables" obstruction claim | MAJOR, required | **Applied verbatim** (review snippet, no rewording) | `proposal-r1.md` §"Remaining open step"; `JOURNAL.md` §"Remaining open step" |
| 2 — E2 claim "\(D_{OS^\ast}\neq0\)" not gated by `report()` | MINOR, recommended | **Applied** (gate added; original bytes preserved; teeth demonstrated) | `pstar_dtn.py` new line 210; `pstar_dtn_r1-original.py` |
| Observation — C5 teeth on the constant direction | no action | Checked, **not tightened** (record does not misread; review says no action) | verified in `proposal-r1.md` open step + claim table |

### Finding 1 edit table (OLD vs NEW, for auditability; the review snippet is the audit reference)

**Location 1: `proposal-r1.md` §"Remaining open step".** The two sentences beginning "the obstruction
to closing this …" are replaced. The preceding clause's ";" became "." because the snippet opens a new
sentence (mechanical punctuation join only; no rewording).

- **OLD (removed):**
  > the obstruction to closing this is that the \(P_\ast\)-coupling conditions are quadratic in the jet
  > variables (the coupling \(N\) is quadratic in \(\partial\varpi\)), so the linear null-space analysis
  > used for the \(P\)-system does not apply directly. A jet-space (or polynomial-profile with degree
  > control) analysis of the \(P_\ast\)-system is the next step.
- **NEW (inserted, verbatim from review-r1 L109):**
  > The P_*-system is linear in the jet variables, like the P-system: \(N=\bar\Theta\,\partial\,\delta\Theta\) with \(\delta\Theta=-\bar\Theta\,\mathrm d\varpi\,\bar\Theta\) is linear in the second jets of \(\varpi\), and the coupling residuals, the two metric PDEs and \(\delta\rho=0\) are all linear differential conditions on \(A,C,B_3,B_4\). The obstruction to transferring the recorded \(P\)-uniqueness consequence is therefore not nonlinearity but that the \(P_*\)-coupling conditions are different equations (sign-reversed on mixed components), so the recorded implication chain does not apply; the solution space of the linear \(P_*\)-system must be computed. A jet-space (or polynomial-profile with degree control) linear analysis of the \(P_*\)-system is the next step.
- **Kept:** the surrounding sentences ("To advance toward … is a solution." before; "This is gated on
  nothing upstream; it is a direct continuation of this edge." after). File sha1
  `3dbfb3c89a644a71f4451166eb6ecfd95a5495f5` -> `77520fdc93426abde53462b9affcc11dec76f815`.

**Location 2: `JOURNAL.md` §"Remaining open step".** The "Obstruction: … is the next step." sentence is
replaced by the same verbatim snippet.

- **OLD (removed):**
  > Obstruction: the `P_*`-coupling conditions are quadratic in the jet variables, so the linear null-space analysis
  > used for the `P`-system does not apply directly; a jet-space or degree-controlled polynomial-profile
  > analysis is the next step.
- **NEW (inserted, verbatim, identical to Location 1 NEW above).**
- **Kept:** "Determine the full solution space … appH L2706)." before; "Not gated on anything
  upstream." after. File sha1 after the Finding-1 edit `2207989fd897cd8c627ae4d43687ecddbd89d5f6`
  (from `c9cbbacd248cd0f3aa1262de65edc3edb5d932f3`); after appending the Round-2 state block
  `ef319b6da473ab51ee56aafd5874f74a199660e9`.

**Verbatimness guarantee.** The snippet was extracted programmatically from `review-r1.md` L109
(stripping the "> " blockquote marker) into `finding1_snippet_verbatim.txt` (sha1
`e0543fb28708ff885888e578408799a3c24fcefa`, 775 B, 3 sentences) and inserted from that file; it was
not retyped. The inserted text in both locations is byte-equal to `finding1_snippet_verbatim.txt`.

### Finding 2 edit table

- **Preserved original (pinned-file supersession):** `pstar_dtn_r1-original.py`, sha1
  `21590f2cc78456372c92777c0185a8ebce8cf971`, 10509 B (byte-identical copy of the pre-edit
  `pstar_dtn.py`, `cmp` verified).
- **Edited:** `pstar_dtn.py`, sha1 `f515f909e460b5d3199df8ab5dbf6c72619eace9`, 10586 B (delta +77).
  Single insertion at line 210:
  `            report('E2 %s: D_OS* != 0 (P_*) for c=-2,1' % tag, not ops_zero)`.
- **No other line changed.** The existing `print` of the \(D_{OS^\ast}\) zero-ness and the sample-value
  prints are kept (the gate is additive, per the review's "add a `report(...)` gate").

## Proposed changes

**None to the manuscript.** This round changes only the proposal record and one verification script:

| File | Operation |
|---|---|
| `proposal-r1.md` | in-place record edit (Finding 1, review-directed): §"Remaining open step" two sentences -> verbatim snippet |
| `JOURNAL.md` | in-place record edit (Finding 1, review-directed): §"Remaining open step" sentence -> verbatim snippet; plus an appended "Round 2" state block |
| `pstar_dtn.py` | one-line insertion (Finding 2): E2 `report()` gate |
| `pstar_dtn_r1-original.py` | new: byte-preserved round-1 script |
| `e2_gate_teeth_check.py` + output | new: Finding-2 negative control |
| `finding1_snippet_verbatim.txt` | new: the verbatim snippet artifact (audit) |
| `pstar_dtn_output_r2.txt`, `pstar_conditions_output_r2.txt`, `test_pins_r1-output-r2.txt` | new: round-2 re-run outputs (round-1 outputs not overwritten) |

No `chapters/`, `bib/`, `reports/`, `figs/`, `code/`, `agents/`, `.claude/`, build file or
`MILESTONE.md` file was touched. The payload insertion text and the spliced POST are unchanged.

## Verification scripts

All under `proposals/220-b-pstar-connection-conditions-dtn/`. Run from the repo root. Sympy, exact
arithmetic.

| Script | Checks | Round-2 output file |
|---|---|---|
| `pstar_dtn.py` (edited, +E2 gate) | E0-E2; now gates \(D_{OS^\ast}\neq0\) | `pstar_dtn_output_r2.txt` |
| `pstar_conditions.py` (unchanged) | C0-C5 | `pstar_conditions_output_r2.txt` |
| `test_pins_r1.py` | PRE/POST pins, byte accounting, anchor/payload counts, CRLF, status count | `test_pins_r1-output-r2.txt` |
| `e2_gate_teeth_check.py` (new) | Finding-2 negative control: gate present once, computed condition takes both truth values, real `report()` fires on false | `e2_gate_teeth_check-output.txt` |

**Reproduction pack (round 2).**

```
# 1. pins must be unchanged (expected sha1 + byte counts):
sha1sum chapters/appH-microscopic-proofs.tex
#   c3c1be54ee170af1ac6170a4666a02143a440f48  chapters/appH-microscopic-proofs.tex   (1335270 B)
sha1sum proposals/220-b-pstar-connection-conditions-dtn/appH-spliced-r1.tex
#   3f7c099ffbae130675450651a73239d2b54e95ff  .../appH-spliced-r1.tex               (1337535 B)

# 2. preserved original + edited script hashes (Finding 2):
sha1sum proposals/220-b-pstar-connection-conditions-dtn/pstar_dtn_r1-original.py
#   21590f2cc78456372c92777c0185a8ebce8cf971  (10509 B)
sha1sum proposals/220-b-pstar-connection-conditions-dtn/pstar_dtn.py
#   f515f909e460b5d3199df8ab5dbf6c72619eace9  (10586 B)

# 3. DtN re-run (expected: final line "ALL PASS"; TWO new gate lines, one per theta):
python proposals/220-b-pstar-connection-conditions-dtn/pstar_dtn.py
#   invariant outputs:
#     PASS E2 (t1,t2)=(1,3) simplest metric-only: D_OS* != 0 (P_*) for c=-2,1
#     PASS E2 (t1,t2)=(1,1) simplest metric-only: D_OS* != 0 (P_*) for c=-2,1
#     summary (1,3,'constant rescaling (full P)') (True, True, True)
#     summary (1,3,'simplest metric-only')        (False, False, True)
#     summary (1,1,'constant rescaling (full P)') (True, True, True)
#     summary (1,1,'simplest metric-only')        (False, False, True)
#     final line: ALL PASS
#   (every other line byte-matches the round-1 run, pstar_dtn_output.txt)

# 4. conditions re-run (expected: final line "ALL PASS"):
python proposals/220-b-pstar-connection-conditions-dtn/pstar_conditions.py

# 5. pin test (expected: "PINS220 PASS"):
python proposals/220-b-pstar-connection-conditions-dtn/test_pins_r1.py

# 6. Finding-2 teeth negative control (expected: final line "TEETH-OK"):
python proposals/220-b-pstar-connection-conditions-dtn/e2_gate_teeth_check.py
#   invariant outputs:
#     T0 PASS: E2 gate line present exactly once in pstar_dtn.py
#     T2 PASS: gate condition is computed (not constant); False on constant-rescaling direction
#              (D_OS*=0 -> would fire), True on simplest direction (D_OS*!=0 -> passes)
#     T3 PASS: real report() prints FAIL and flips the accumulator on a false condition
#     final line: TEETH-OK

# 7. verbatim-snippet artifact (expected sha1):
sha1sum proposals/220-b-pstar-connection-conditions-dtn/finding1_snippet_verbatim.txt
#   e0543fb28708ff885888e578408799a3c24fcefa  (775 B)
```

The compile certificate (`cert220_r1.py`) was **not** re-run: no manuscript-affecting byte changed, so
`cert220_r1-output.txt` (CERT220 PASS, covering the spliced tex) remains valid. The `__pycache__/`
directory in the proposal folder is a transient Python import artifact from the teeth check and carries
no manuscript or record content.

## Decisions Taken

1. **Finding 1 applied verbatim, in place, in both directed files** (the review explicitly directs the
   in-place record edit in `proposal-r1.md` and `JOURNAL.md`). Rejected alternatives: (a) recording the
   correction only in `proposal-r2.md` and leaving r1/JOURNAL stale — rejected because the review says
   the frontier loop plans the next package from the open-step text, which would then stay false;
   (b) rewording the snippet — rejected because the dispatch and review require verbatim application
   (no new physics/assumptions). The only non-verbatim element is the mechanical ";"->"." join before
   the snippet in `proposal-r1.md` (the snippet opens a new sentence); this is punctuation, not
   rewording, and is recorded in the edit table.
2. **Finding 2 applied** (recommended, not required). The gate is additive (a `report()` call added;
   the existing informative `print` kept), matching the review's suggested action. Original bytes
   preserved first per the pinned-file supersession convention (both hashes recorded in `JOURNAL.md`
   and here). Teeth demonstrated by a runnable negative control rather than asserted. Rejected:
   leaving the gap (the dispatch recommends fixing it, and `ALL PASS` should strictly cover the
   headline claim); rewriting the E2 block beyond the single gate line (minimal-change discipline).
3. **Observation: no tightening.** The record does not misread C5 as teeth on the constant direction
   (checked both candidate sites); the review takes "no action". Rejected: editing the claim-table tag
   "(C5 teeth)" — that would exceed the review's direction and the dispatch's conditional, and the tag
   does not assert discriminating power on the constant direction.
4. **Compile certificate not re-run.** No manuscript-affecting byte changed (PRE/POST/payload all
   pin-identical), so re-running the out-of-repo compile would add no information; the hard constraint
   directs not to. Rejected: re-running it anyway (waste; and the certificate covers the spliced tex,
   which is unchanged).
5. **Round-2 outputs written to new files** (`*_r2.txt`), never overwriting the round-1 outputs, so the
   r1 record stays auditable.

## Milestone assessment

**Routine.** No MILESTONE.md trigger fires. This round makes no derivation-progress claim: it corrects
a false record sentence and tightens a test gate. Problem B remains OPEN / CRITICAL PATH / PROGRAMME
CONDITIONAL; the \(P_\ast\)-uniqueness step remains unresolved.

## Status-label recommendation

Current critical-path list re-derived from ch17-agenda L650-689 and the problem-ledger appendix:
A, B, C, D1, E, F, G-derived, N. **Affected labels: none.** Problem B stays
OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label edit is made or recommended.

## Author decision needed

**None.** The round stays within the recorded core; no structural change, no scope change, no label
change. Input (I) remains a stated hypothesis, not asserted.

## Remaining open step (as corrected; this is the text now in the record)

To advance toward the recorded \(P\)-uniqueness consequence (appH L2706) for \(P_\ast\): determine
the **full solution space of the \(P_\ast\)-system** (\(\delta\rho=0\) + the two metric PDEs + the
\(P_\ast\)-coupling conditions) and decide whether it forces \(\mathrm d\varpi\) constant, i.e.
whether the constant relative rescaling is the unique first-order direction with \(\delta\rho=0\) for
which the scalar, connection and ghost operators are all \(P_\ast\)-invariant. The recompute supplies
the \(P_\ast\)-coupling generating functions (C4) and confirms the constant rescaling is a solution.
The P_*-system is linear in the jet variables, like the P-system: \(N=\bar\Theta\,\partial\,\delta\Theta\) with \(\delta\Theta=-\bar\Theta\,\mathrm d\varpi\,\bar\Theta\) is linear in the second jets of \(\varpi\), and the coupling residuals, the two metric PDEs and \(\delta\rho=0\) are all linear differential conditions on \(A,C,B_3,B_4\). The obstruction to transferring the recorded \(P\)-uniqueness consequence is therefore not nonlinearity but that the \(P_*\)-coupling conditions are different equations (sign-reversed on mixed components), so the recorded implication chain does not apply; the solution space of the linear \(P_*\)-system must be computed. A jet-space (or polynomial-profile with degree control) linear analysis of the \(P_*\)-system is the next step. This is gated on nothing upstream; it is
a direct continuation of this edge.

(The three sentences beginning "The P_*-system is linear …" are the review's corrected snippet, applied
verbatim; the \(P_\ast\)-uniqueness question is classified **unresolved**, and the next step is a
**linear** analysis, per the snippet.)

## Special instructions for the gatekeeper (for r2 re-verification)

- **What changed and what must not be asserted.** Only the record and one test gate changed. Do not
  expect any payload/manuscript change; `payload_src_r1.tex`, `appH-spliced-r1.tex`,
  `splice220_r1.py`, `cert220_r1-output.txt` are byte-identical to r1. The package still asserts
  nothing about \(P_\ast\)-uniqueness (unresolved), input (I) (hypothesis), closure of Problem B, any
  label change, or the emergent metric / area term / ass:EE.
- **Re-verify Finding 1 (the required revision).** Confirm the corrected open-step text in
  `proposal-r1.md` §"Remaining open step" and `JOURNAL.md` §"Remaining open step" is byte-equal to the
  review's snippet (`review-r1.md` L109; artifact `finding1_snippet_verbatim.txt`, sha1
  `e0543fb2…`), that the false "quadratic" claim is gone from both files (grep `quadratic in the jet`
  returns nothing in either), and that the corrected text classifies the \(P_\ast\)-uniqueness question
  as **unresolved** with a **linear** next step (no new physics/assumptions). Re-derive the linearity
  if you wish (review-r1 §8 already did; it is the gatekeeper's own re-derivation).
- **Re-verify Finding 2 (the recommended fix).** Confirm `pstar_dtn_r1-original.py` is byte-identical
  to the round-1 `pstar_dtn.py` (sha1 `21590f2c…`) and that the only change in `pstar_dtn.py` is the
  single gate line (sha1 `f515f909…`, delta +77 B). Re-run `pstar_dtn.py` (ALL PASS with the two E2
  \(D_{OS^\ast}\neq0\) gate lines) and `e2_gate_teeth_check.py` (TEETH-OK); check the teeth control is
  non-vacuous (the gate condition takes both truth values across the recorded families, and the real
  `report()` fires on a false condition).
- **Re-verify pins.** PRE `c3c1be54…` (1,335,270 B); POST `3f7c099f…` (1,337,535 B); `test_pins_r1.py`
  -> PINS220 PASS. The PRE pin is the post-item-219 file; if it has moved, the tree was integrated
  again and the splice must be re-pinned/re-anchored before integration (integration guidance:
  review-r1).
- **Scope limit on the Observation.** No tightening was made to the C5-teeth wording; this is
  deliberate (review: "no action"; the record does not misread). If you judge a tightening warranted,
  it would be a new finding, not a failure to apply the review.
- **Do not re-run the compile certificate** unless a manuscript-affecting byte changed (it did not).
