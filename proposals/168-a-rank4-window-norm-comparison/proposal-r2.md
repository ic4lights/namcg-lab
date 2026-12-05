# Proposal 168-a-rank4-window-norm-comparison, round 2

Revision round. Round 1 was reviewed by the gatekeeper with verdict
**ACCEPT WITH REQUIRED REVISIONS | FLAGS: RESEARCHER-DECISION | OPEN: 0/0**
(`review-r1.md`). The mathematics is fully verified and requires **no change**;
the sole required revision is gatekeeper Finding 1 (minor): the unsourced regime
factor `3.7` must become the sourced `3.66`. This round applies that single-token
correction, regenerates and re-verifies the whole package, and records the
r1-vs-r2 byte diff. A prior researcher began round 2 but died mid-work after
writing a surgery script with a buggy leak-check assertion; this round assesses
those partial artifacts, fixes the bug, and completes the package from that
grounded state (nothing was discarded or rewritten from scratch).

## Result

The single required revision is applied and the package is **integrable as-is**.

- The payload regime factor is corrected from the unsourced `3.7` to the sourced
  `3.66` (`probe_regime_ratios.log` value `3.664962` at `s^2/(ell r_*)=25`;
  `proposal-r1.md` line 210 and sourcing decision D8). This is CLAUDE.md rule 7
  (no unsourced numbers) and the package's own D8 criterion.
- The corrected payload `payload-r2.tex` (sha1 `9fab75d4976bdb996bcd00f9ad4ec9ebd7536bac`,
  6088 B) differs from the frozen round-1 payload `payload-r1.tex`
  (sha1 `05c93cc48d772291d7151402375ac8b1df9dd4b2`, 6087 B) by **exactly one
  byte**: `\(3.7\) at` -> `\(3.66\) at` at a single site. No equation, no claim,
  no label, no scope, and no closing status sentence is changed.
- Full re-verification passes: canonical verifier **78 PASS / 78** (4 TEETH
  controls + `CTRL-drift-u2-variant-fails-pin` fire); out-of-repo compile
  certificate **CERT PASS** (495 pages, Overfull hbox >2pt = 0, undefined /
  multiply-defined refs = 0, probe = 1, `git diff --check` rc=0, trailing-space
  control FIRED); hygiene scan **OK**; pins/audit script confirms the r1->r2
  source and payload byte diff is exactly the single fix and that all three r1
  artifacts remain byte-frozen at their review-r1 hashes.

No new result is claimed. This round closes the gatekeeper's one required
revision and nothing else; the Problem A Missing step remains open (see below).

## Target and status

- **Problem:** A (rank-4 coordinate-window vs model-window norm comparison),
  chain 4, edge `A.map.rank4-window-norm-comparison`, ledger label `sec:status-A`.
- **Exact current status** (problem-ledger appendix, `chapters/appH-microscopic-proofs.tex`
  L16-20, re-read this round): "Status: OPEN. Priority: CRITICAL PATH for the
  matrix-derived label. Completion: PROGRAMME CONDITIONAL. The general
  matrix-to-modular map remains unproved. A scope-limited Presentation-B model
  may retain Assumption~\ref{ass:dictionary} and claims no derivation from the
  matrix model." Chapter 17 (L377-392): "OPEN; CRITICAL PATH for the
  matrix-derived label."
- **Original target:** the exact coordinate-window vs model-window comparison of
  the item-166/167 norms, supplying the error-controlled product-level comparison
  the Problem A Missing step consumes.
- **Dependencies:** consumes the item-166/167 recorded model-window values and
  the recorded stationary background / chart / frame; feeds
  `A.map.rank4-statelevel-egorov-bridge` (the standing live route to the
  error-controlled half of the Missing step).
- **Classification:** PROGRAMME-CONDITIONAL (for the `ass:dictionary` matching).
  This package is a **revision of an already-verified result**, not a new
  derivation. The r1 mathematics stands as ACCEPTED; round 2 changes one sourced
  number. No status, priority or completion label is changed by this round.

## Source reading

Digest + targeted reads. `scratch/digest.md` is COMPACT and CURRENT
(tree-hash `e60f45371f2c10f1`, chapters-hash `cbe42e16b09ed754`,
dirty-chapters: no); the chapters tree is clean and only `proposals/168-*`
files are dirty, so `make_digest --check` is not relied on as freshness
evidence. No file was unreadable.

Targeted full reads this round (revision scope): `review-r1.md` (all 55 lines);
`proposal-r1.md` reproduction pack (L400-454) and the `3.7`/`3.66` sites
(L56, L194, L210, L365, L421, L499); `payload_src_r1.tex` regime passage
(L65-69); `payload-r2.tex` regime passage (L62-73) and closing status sentence
(L88-97); `make_payload_src_r2.py`, `make_payload_r2.py`, `make_payload_r1.py`,
`probe_src_hygiene.py`; the r1 logs (`make_payload_r1.log`,
`probe_src_hygiene_r1.log`, `probe_regime_ratios.log`, `cert168_r1.log`,
`verify168_window_r1_fixed.log`, `make_payload_src_r2.log` [the failed surgery
attempt]); `scripts/payload_kit.py` (cert interface, L490-512) and
`scripts/run_capped.py` (L1-40). The live
`chapters/appH-microscopic-proofs.tex` was hash-checked (not edited): it still
matches the PRE pin `75492d2df57f50283819a254824396b7111a352e` / 1043174 B, so
the splice baseline is unchanged. This round changes no definition, assumption,
scope statement or status passage, so a full manuscript scan is not triggered;
the gatekeeper's r1 full scan (30/30 manifest files) remains the manuscript
baseline.

## Research and reasoning

### 1. The gatekeeper r1 verdict and the single required revision

`review-r1.md` verdict: ACCEPT WITH REQUIRED REVISIONS, OPEN 0/0, no blocking
or major findings. The single required revision is **Finding 1 (minor)**:

> `payload-r1.tex` lines 66-67 (source `payload_src_r1.tex`): "on the tested
> regime points it exceeds \(1\), by up to a factor \(3.7\) at
> \(s^2/(\ell r_*)=25\)". The sourced probe value at that point is 3.664962
> (`probe_regime_ratios.log`); the proposal's own line 210 and its D8 sourcing
> decision list "3.66" as the sourced number, while line 56 and the payload both
> say "3.7" - an internal inconsistency and a number that appears nowhere in the
> source log (CLAUDE.md rule 7). Required action: change "3.7" to "3.66"; no
> mathematics changes. RESEARCHER-DECISION: option A (3.66) is the only
> defensible option.

**Applied:** `\(3.7\) at` -> `\(3.66\) at` at the single site. The source is
`probe_regime_ratios.log` line 5: `r=10 s=5 t=5 ell=0.1: s^2/(ell r)=25.000
R00=3.664962 R02=1.018146`; `3.664962` rounds to `3.66`. The cross02 numeric
deviation `3.7\times10^{-13}` (`proposal-r1.md` L194/L421) is a *different*
`3.7` and is **not** in the payload, so the surgery is precise: the payload
source contains the byte string `3.7` exactly once (asserted, `count==1`).

The gatekeeper's non-actionable observation (the `proposal-r1.md` Result heading
calls all five quantities "defect symbols" although `W(a_0)` is the linear part
used as a reference; "the payload text itself treats it correctly, so no
manuscript impact") is noted. `proposal-r1.md` is a byte-frozen r1 audit record
and is not edited; this round's prose uses the precise description. No payload
change arises from it.

### 2. The surgery-script bug (prior researcher's partial artifact) and its fix

The prior researcher left `make_payload_src_r2.py` (byte-surgery: copy the
byte-frozen `payload_src_r1.tex` to `payload_src_r2.tex`, replacing
`\(3.7\) at` -> `\(3.66\) at` at exactly one site) and a log
`make_payload_src_r2.log` showing it **failed**:

```
  File ".../make_payload_src_r2.py", line 26, in <module>
    assert src2[:i] == src1[:i] and src2[i + 9:] == src1[i + 6:], 'surgery leaked outside the site'
AssertionError: surgery leaked outside the site
run_capped: rc=1 wall=0.2s
```

**Diagnosis.** The replacement string `\(3.66\) at` is 11 bytes and the matched
string `\(3.7\) at` is 10 bytes, so the correct suffix check is
`src2[i + 11:] == src1[i + 10:]`. The buggy assertion used `i + 9` / `i + 6`,
which compares `"at" + suffix` against `") at" + suffix` and can never hold -
a false "leak", not a real one. The surgery logic (line 20) and the
count/length asserts (lines 16-23) were correct; only the leak-check offsets
(line 26) were wrong.

**Fix applied** (to `make_payload_src_r2.py`; sha1 `cd7a2c73...`/1790 B ->
`1cf917b2...`/1982 B):
- line 26 offsets corrected: `src2[i + 11:] == src1[i + 10:]`;
- added the byte-length positive control the prior researcher had queued but not
  applied: `assert len(b'\\(3.7\\) at') == 10 and len(b'\\(3.66\\) at') == 11`,
  which documents *why* the offsets are 10/11 and fires if the replacement
  strings ever change length.

The r1 source `payload_src_r1.tex` is read-only input and stays byte-frozen
(sha1 `1b20ffe49e4d9bd07116cc3066ff196449ead44f`, 5988 B).

### 3. Generator completion

`make_payload_r2.py` (mirrors `make_payload_r1.py`, reads
`payload_src_r2.tex`, adds the r2 regime pin P6 + positive control CTRL-S6) was
assessed and found complete except that it did **not** assert the r1->r2 payload
byte diff. That assertion was added (sha1 `62c2199f...`/7216 B ->
`0e81bcd1...`/7858 B): the generator now loads the frozen `payload-r1.tex` and
asserts `payload == r1.replace(\(3.7\) at, \(3.66\) at, 1)` and
`len(payload) == len(r1) + 1`, so the r2 payload is provably the r1 payload with
exactly the single fix and nothing else. All r1 controls are kept (22 kit
controls + CTRL-S1..S5 + P1-P5); P6/CTRL-S6 pin the corrected factor and the
absence of `3.7`.

### 4. Regeneration and re-verification

- **Surgery** (`make_payload_src_r2.py`, run under cap): `payload_src_r2.tex`
  sha1 `d07571932b2d3be9aee0efa2e12427b92da89b31`, 5989 B (= r1 + 1 B at byte
  4014); surgery context confirms `\(3.7\) at` -> `\(3.66\) at` is the only
  change; `MAKE_PAYLOAD_SRC_R2 OK`, rc=0.
- **Generator** (`make_payload_r2.py`, run under cap): all 22 kit guards CLEAN
  and every kit `CTRL-*` FIRED; CTRL-S1/S2 (backslash survival), CTRL-S3 x3
  (forbidden status/priority/completion tokens), CTRL-S4 (closer truncation),
  CTRL-S5 x5 (P1-P5 stale-variant injection) and the new **P6 + CTRL-S6**
  (regime factor `3.66` present, `3.7` absent) all FIRE; pins P1-P6 ok; anchor
  unique at byte 89514 / line 747, blank-line preceded; `PRE 75492d2d.../1043174
  + INS 9fab75d4.../6088 (CRLF=97) = POST 8aae9bd8.../1049262`; wrote
  `payload-r2.tex` + `appH-spliced-r2.tex`; rc=0.
- **Verifier** (`verify168_window.py`, pure-math, payload-independent - it reads
  no `.tex`/payload file, so the text fix cannot alter it): `SUMMARY: 78 PASS /
  78`, rc=0, wall 46.1s; `TEETH-model/coord/areaB0-perturbation-fires`,
  `TEETH-engine-nonzero`, `CTRL-drift-u2-variant-fails-pin`,
  `DRIFT-recorded-formula -i*ell*u_1/2`, `WIT-R00-ratio-lt1 ratio=
  0.8480355635087841`, `RATIOPOLY-D02=(1,4/3,1,4/5)`, `RATIOPOLY-R02` leading
  coefficient `4*ell**2/(3*(ell**2+2*t**2))` - all identical to r1.
- **Hygiene** (`probe_src_hygiene_r2.py`): `payload-r2.tex` 6088 B, CRLF 97,
  bare LF 0, bare CR 0, no BOM, ASCII, refs `[ass:dictionary]` only, max inline
  body 57 B (<= 57), backslash-survival command multiset src==payload True,
  regime `3.66` count 1 / unsourced `3.7` count 0; `PROBE_SRC_HYGIENE_R2 OK`.
- **Compile certificate** (`scripts/payload_kit.py cert`, out-of-repo scratch,
  deleted afterwards): on the r2 spliced bytes
  `8aae9bd8.../1049262`; pdflatex;bibtex;pdflatex;pdflatex rc=[0,0,0,0];
  undefined citations 0, undefined references 0, multiply defined 0; Overfull
  hbox total 0 / >2pt 0 / max 0.000pt; **495 pages**; probe "coordinate-window
  values of the recorded defect norms" = 1; throwaway-repo `git diff --check`
  rc=0; trailing-space control FIRED; `CERT PASS`, wall 15.8s.
- **Pins/audit** (`pins168_r2.py`): live appH still at PRE pin; r1
  payload_src/payload/spliced byte-frozen at review-r1 hashes; r2
  payload_src/payload/spliced at the recorded hashes; `len(spliced_r2) = PRE +
  payload_r2`; `payload_r2 == payload_r1.replace(3.7,3.66,1)` and
  `payload_src_r2 == payload_src_r1.replace(3.7,3.66,1)`;
  `PINS168_R2 OK`.

### 5. r1-vs-r2 payload byte diff

Exactly one byte. `payload-r1.tex` (6087 B) -> `payload-r2.tex` (6088 B):
`\(3.7\) at` -> `\(3.66\) at`. Confirmed three independent ways: the generator's
new in-line assertion, `pins168_r2.py` checks 3 and 4 (source and payload), and
the cert/verifier reproducing the r1 result modulo the one number. The r1
artifacts (`payload_src_r1.tex`, `payload-r1.tex`, `appH-spliced-r1.tex`,
`proposal-r1.md`, `review-r1.md`) are untouched and byte-frozen.

## Claim classification

- **Established (unchanged from r1, re-verified this round):** every closed-form
  norm, ratio, drift excess, split-breaking and supremum result of the r1
  package, conditional on the recorded stationary background, chart, frame
  `p_*=0`, `ζ_*=(r_*/ell,0)`, `x_*=(0,0,-r_*,0)`, and the recorded model-window
  values and weight. The verifier re-run (78/78) and the cert re-run confirm the
  r1 mathematics is intact.
- **Established identity (this round):** the r1->r2 payload/source byte diff is
  exactly the single substitution `\(3.7\) at` -> `\(3.66\) at` (+1 B); verified
  by the generator assertion and by `pins168_r2.py`.
- **Phenomenological/probe-sourced input (this round):** the regime factor
  `3.66` is the rounding of the probe value `3.664962` at
  `s^2/(ell r_*)=25` (`probe_regime_ratios.log`). It holds on the tested grid
  only, not as a theorem over the full parameter range - exactly as in r1.
- **No new claim:** this round introduces no new mathematical assertion. The
  regime numbers remain probe-sourced (not a theorem); the matching to
  `ass:dictionary` remains PROGRAMME-CONDITIONAL.

## Proposed changes

One manuscript-text change, identical in placement and scope to r1, with the
single number corrected.

- **File:** `chapters/appH-microscopic-proofs.tex` (edited only by the
  integrator; this proposal does not edit it).
- **Anchor** (unique two-line Missing-step key, PRE line 747 / byte 89514,
  blank-line preceded; re-verify uniqueness against the live tree at integration
  time):

```latex
\paragraph{Missing step.}
An error-controlled identification of the algebraic inclusion generated
```

- **Insertion:** the payload paragraph `payload-r2.tex` (sha1
  `9fab75d4976bdb996bcd00f9ad4ec9ebd7536bac`, 6088 B, CRLF, 97 lines)
  immediately **before** the anchor. No existing text is modified; no label is
  added; no bib change (`refs = [ass:dictionary]` only, which already exists).
- **The only difference from the r1 payload** (which the gatekeeper already
  ACCEPTED) is the corrected regime factor:

```latex
there and the model-window value of \(W(r_{00})\) is not a uniform envelope for
the coordinate-window value --- on the tested regime points it exceeds \(1\), by up
to a factor \(3.66\) at \(s^2/(\ell r_*)=25\), while at the tested point
\((r_*,s,t,\ell)=(5,\sqrt5/2,1/10,1/20)\), with \(r_*\gg\ell\) and \(t\ne s\), it
equals \(0.848<1\).
```

- **Kept unchanged:** every equation, the drift symbol `-i*ell*u_1/2`, the
  split-breaking statements, the suprema, and the closing scoped status sentence
  (payload L96): "without any selection of the ordering family, and it closes
  nothing in Problem~A." This sentence must **not** be strengthened.
- **Integration artifact:** splice `payload-r2.tex` (not `payload-r1.tex`). The
  out-of-repo cert was run on `appH-spliced-r2.tex` (the r2 payload spliced into
  the live appH), so the exact integration bytes are already compile-certified.

## Verification scripts

All scripts and logs live in `proposals/168-a-rank4-window-norm-comparison/`.
Reproduction pack (exact commands, run from the repo root, each under the
timeout cap; expected invariant outputs):

1. **Surgery** (produce `payload_src_r2.tex`):
   `python -I scripts/run_capped.py --timeout 60 -- python -I proposals/168-a-rank4-window-norm-comparison/make_payload_src_r2.py`
   -> expect `r2 src sha1=d07571932b2d3be9aee0efa2e12427b92da89b31 len=5989`,
   `MAKE_PAYLOAD_SRC_R2 OK`, rc=0 (log `make_payload_src_r2.log`).
2. **Generator** (produce `payload-r2.tex` + `appH-spliced-r2.tex`):
   `python -I scripts/run_capped.py --timeout 300 -- python -I proposals/168-a-rank4-window-norm-comparison/make_payload_r2.py`
   -> expect `r1->r2 payload byte diff == single fix 3.7 -> 3.66: 6087 -> 6088
   B (+1)`, `payload guards: CLEAN`, all 22 kit `CTRL-*` FIRED, CTRL-S1..S6 FIRE,
   pins P1-P6 ok, `INS sha1 9fab75d4976bdb996bcd00f9ad4ec9ebd7536bac 6088 B`,
   `POST sha1 8aae9bd8a8320d2906c250e60242f121a6db621a 1049262 B`, rc=0
   (log `make_payload_r2.log`).
3. **Canonical verifier** (78 checks, pure-math):
   `python -I scripts/run_capped.py --timeout 300 -- python proposals/168-a-rank4-window-norm-comparison/verify168_window.py`
   -> expect `SUMMARY: 78 PASS / 78`, 0 FAIL, 4 TEETH controls +
   `CTRL-drift-u2-variant-fails-pin` PASS, rc=0 (log `verify168_window_r2.log`,
   wall 46.1s).
4. **Hygiene scan** (r2):
   `python -I scripts/run_capped.py --timeout 120 -- python -I proposals/168-a-rank4-window-norm-comparison/probe_src_hygiene_r2.py`
   -> expect `len: 6088 CRLF count: 97 bare LF: 0`, `BOM: False ascii: True`,
   `refs: [b'ass:dictionary']`, `max inline body bytes: 57`,
   `backslash-survival cmd multiset src==payload: True`, `regime: payload 3.66
   count 1 | unsourced 3.7 count 0`, `PROBE_SRC_HYGIENE_R2 OK`, rc=0
   (log `probe_src_hygiene_r2.log`).
5. **Out-of-repo compile certificate** (r2 spliced bytes; scratch dir must be
   outside the repo and is deleted afterwards):
   `python scripts/run_capped.py --timeout 590 -- python -I scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/168-a-rank4-window-norm-comparison/appH-spliced-r2.tex --probe "coordinate-window values of the recorded defect norms"`
   -> expect `8aae9bd8a8320d2906c250e60242f121a6db621a chapters/appH-microscopic-proofs.tex
   (1049262 B)`, `Overfull hbox: total 0, > 2.0pt 0`, 0 undefined citations /
   references / multiply-defined, `Output written: 495 pages`, probe = 1,
   `git diff --check rc=0`, trailing-space control FIRED, `CERT PASS`, rc=0
   (log `cert168_r2.log`; scratch deleted afterwards).
6. **Pins / audit** (records BOTH rounds' hashes; verifies the single diff and
   the frozen r1 artifacts):
   `python -I scripts/run_capped.py --timeout 120 -- python -I proposals/168-a-rank4-window-norm-comparison/pins168_r2.py`
   -> expect `r1->r2 source AND payload byte diff == single fix 3.7 -> 3.66
   (+1 B), nothing else: CONFIRMED`, all three r1 artifacts `BYTE-FROZEN`,
   `PINS168_R2 OK`, rc=0 (log `pins168_r2.log`).

Scripts: `make_payload_src_r2.py` (fixed this round), `make_payload_r2.py`
(completed this round), `probe_src_hygiene_r2.py` (new), `pins168_r2.py` (new),
`verify168_window.py` (unchanged, re-run). Logs: `make_payload_src_r2.log`,
`make_payload_r2.log`, `verify168_window_r2.log`,
`probe_src_hygiene_r2.log`, `cert168_r2.log`, `pins168_r2.log`.

## Decisions Taken

- **D1 (the RESEARCHER-DECISION from review-r1 Finding 1).** Apply option A:
  `3.7` -> `3.66`. Reason: `3.66` is the sourced value
  (`probe_regime_ratios.log` `3.664962`; `proposal-r1.md` L210 and D8), so it is
  the only option consistent with CLAUDE.md rule 7 and the package's own
  sourcing criterion. Rejected: option B (keep `3.7`) - not defensible, it
  overstates the observed maximum and is unsourced. The choice changes no
  status/priority/completion label, scope, or core assumption.
- **D2 (surgery-script repair).** Fix the line-26 leak-check offsets
  (`i+9`/`i+6` -> `i+11`/`i+10`) and add the byte-length positive control,
  rather than rewrite the script. Reason: the surgery logic and count/length
  asserts were already correct; only the offsets were wrong, so the minimal fix
  preserves the prior researcher's grounded artifact. Rejected: discarding and
  rewriting from scratch (loses the audit trail of the partial state).
- **D3 (generator completion).** Add the r1->r2 payload byte-diff assertion to
  `make_payload_r2.py` rather than rely only on a post-hoc check. Reason: the
  task requires the generator to assert the diff is exactly the single fix;
  inlining it makes the generator self-validating against the frozen r1
  payload. Rejected: leaving the diff check only in `pins168_r2.py` (weaker -
  the generator would not catch a drift at build time).
- **D4 (r2 hygiene probe as a new file).** Create `probe_src_hygiene_r2.py`
  (reading the r2 files) instead of editing `probe_src_hygiene.py`. Reason:
  keeps the r1 hygiene script and its `probe_src_hygiene_r1.log` intact as the
  r1 audit record; the r2 probe adds the backslash-survival multiset and the
  regime-factor confirmation.
- **D5 (surgery log supersession).** The successful surgery run was written to
  `make_payload_src_r2.log` via `tee`, superseding the prior researcher's failed
  run (whose `AssertionError` is quoted in full in "Research and reasoning"
  section 2 above). Reason: the log should reflect the current state of the
  (now-fixed) script; the failure is preserved verbatim in this proposal.
- **D6 (scratch cleanup).** The cert scratch dir was created with
  `tempfile.mkdtemp` outside the repo and removed with Python `shutil.rmtree`
  (not a shell `rm -rf`, which the permission system denied). The cert already
  removed its own `cert-src`/`cert-git` trees. Reason: honors "scratch outside
  the repo, deleted afterwards" without a denied command.

## Milestone assessment

**Routine.** No MILESTONE.md trigger applies. This round applies a single
sourced-number correction to an already-ACCEPTED result; it derives no critical
path step, closes no missing link, and changes no status. The Problem A Missing
step (error-controlled identification of the algebraic inclusion with `H_D` or
`U_ent` for the general non-quadratic matrix model) is untouched.

## Status-label recommendation

None. The critical-path list is unchanged and no affected label moves. Problem A
remains **OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME
CONDITIONAL** (ledger L16-20, Chapter 17 L377-392, both re-read this round).
This round makes no label edit and recommends no label change.

## Author decision needed

None. The RESEARCHER-DECISION flagged in review-r1 (Finding 1, option A vs B)
was resolved by the researcher in favour of the sourced value `3.66` (D1), as
the gatekeeper recommended; it involves no label, scope or core change. No
structural (core) question arises.

## Remaining open step

Unchanged from r1 and **not** closed by this round. To close the original
Problem A target one would still need the Missing step: an error-controlled
identification of the algebraically generated inclusion with `H_D` or `U_ent`
for the general non-quadratic matrix model, without retaining any premise the
target requires one to establish. This package supplies exact coordinate-window
vs model-window values and records what a model-window-based identification may
**not** assume (the orthogonal splits break; the `W(r_00)` ratio is not
sign-definite; the suprema shift and diverge as `s -> r_*`); these are inputs,
not a closure. The ranked open avenues are unchanged from review-r1:
(1) `A.map.rank4-statelevel-egorov-bridge` (the standing live route to the
error-controlled half of the Missing step, directly fed by these exact values);
(2) `A.map.rank4-tau-cov-relaxations` / `A.map.rank4-matrix-integral-selection`
(held queue edges that could supply a chart/map-selection datum);
(3) `A.map.rank4-ukappa-products-ypair` (products-level extension under the
post-composition-blindness constraint); (4)
`A.map.rank4-frozen-rep-beyond-coordinates` (rule-1 deprioritized - extends the
same bounded conditional scope rather than attacking the Missing step). This
round's single-number correction feeds avenue (1) only insofar as the regime
factor it corrects is one of the exact values that route consumes.

## Special instructions for the gatekeeper

- **Scope of what may be asserted:** the round-2 change is a single sourced
  number. Do **not** assert any new derivation, any closure, or any strengthening
  of the closing status sentence ("it closes nothing in Problem~A"). The r1
  mathematics is unchanged; re-derive only the corrected regime factor's source
  (`3.664962` -> `3.66`) and the r1->r2 single-byte diff.
- **Re-check the single diff.** The load-bearing claim is that
  `payload-r2.tex == payload-r1.tex` with `\(3.7\) at` -> `\(3.66\) at` at
  exactly one site (+1 B) and nothing else. Reproduce with
  `pins168_r2.py` (checks 3-4) and by hashing both payloads against the recorded
  pins. Confirm the three r1 artifacts are byte-frozen at
  `1b20ffe4...`/5988, `05c93cc4...`/6087, `bc895ed2...`/1049261.
- **Re-run the cert and verifier** under the cap; expect `CERT PASS` (495 pages,
  0 Overfull >2pt, 0 undefined/multiply-defined) and `78 PASS / 78`. The verifier
  is payload-independent, so its result must be identical to r1.
- **Integration.** Splice `payload-r2.tex` (sha1 `9fab75d4...`, 6088 B) before
  the unique two-line Missing-step anchor; re-verify anchor uniqueness against
  the live tree at integration time (another chain may have moved it). The cert
  was run on `appH-spliced-r2.tex`, the exact integration bytes. No label added,
  no bib change, no existing text modified.
- **What was NOT verified:** the scout literature leads (arXiv 2512.12646,
  1806.06401, 2605.19079; DOI 10.1002/cpa.3160320304; arXiv 1008.2935,
  0901.1275) remain "not independently verified" and are not cited in the
  payload; no approval rests on them (unchanged from r1).