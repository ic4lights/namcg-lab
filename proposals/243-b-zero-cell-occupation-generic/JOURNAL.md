# JOURNAL - item 243, rounds 1 and 2

Edge `B.nonblock-h2-zero-cell-occupation-generic` (rank 10, minted post-242).
Researcher, 2026-12-20. Round 1 had no gatekeeper review and is the first round;
round 2 (below) addresses `review-r1.md`: `VERDICT: ACCEPT WITH REQUIRED
REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/3`.
The round-1 record is kept verbatim; nothing above the r2 divider was edited.

## Order of work

1. **Source reading.** Digest pin confirmed (`c8f74207...` / 28,324 B, compact mode);
   `make_digest --check` not relied on (vacuous on this dirty tree). `reports/graph/frontier.yaml`
   re-pinned live: `95b537c0...` / 3,874,733 B, matching the dispatch. Read the target edge
   (L4367-4389), its sibling `B.nonblock-h2-zero-cell-criterion-proof` (L4391-4411, NOT bundled)
   and the consumed `B.nonblock-h2-apex-channel-completion` (L4349-4365). `chapters/appH-...tex`
   re-pinned live: `f0d6b98e...` / 1,379,493 B / 7,045 CRLF, matching the frontier's post-242
   re-pin. Read appH L2199-2504 in full and `ch17-agenda.tex` L645-678 (`76e2d8bf...` / 39,763 B).
   Read review-242-r2 Scope (L55-60), ledger `## 241`/`## 242`, the SME scout, and
   `verify242_r1.py` V7 for the seven-family list.

2. **Theorem A first.** The cheapest structural fact: with `sigma = 0` every `P(0) J_j` is upper
   triangular, so `tr M(0) = T + T^{-1}`. This immediately killed the target's first disjunct's
   mechanism (the trace cannot fall below 2 on that class) and set the direction for everything
   after. `explore243_a.py` (unvectorised, slow, partially superseded) then `explore243_b.py`.

3. **The counterexample.** `explore243_b.py` B2 found that on the uniform `sigma = 0` family the
   smallest positive root is `n`-independent while the cell shrinks like `1/(2n)`: at `n = 2`,
   `tau = e^{0.9}`, `tr M(0) = 36.63 > 2` but `mu_1 = 0.254165 > 0.25`. That is the empirical
   criterion's sufficient direction failing. B4 crashed with an `IndexError` on the NAMCG datum -
   informative, not a bug: the scan finds no positive root because the root is at `mu = 0` exactly.

4. **The NAMCG datum.** `explore243_c.py` C1 confirmed `tr M(0) = 2` and `M(0) = [[1, 2 pi n],[0,1]]`
   at `n = 1, 2`. C2's `C_ray` rows came out truncation-limited (`~ -X/2`); recorded honestly and
   **not** used. Reading appH L2288-2307 and L2330-2372 then settled Theorem D: both recorded
   gluings have `sigma = 0` and `T = 1`, so `tr M(0) = 2` on every recorded datum.

5. **Symbolic verification.** `verify243_r1_symbolic.py`, 24 PASS at the first full run. V4e
   initially failed with the wrong sign and was corrected only after matching the item-242 payload's
   own `cos^2(pi mu) = 4d^2/(4+d^4)`.

6. **Numeric verification.** `verify243_r1.py`, 15 PASS. Two fixes: a `TypeError` from indexing a
   3-D array (added a scalar helper), and a bogus `n=1: eta* = 6.0` threshold from `cos(pi/2) = 0`
   in floating point (patched to state that `n = 1` has no threshold).

7. **Payload, generator, certificate.** `payload_243_r1.tex`, `gen243_r1.py` (28 CTRL-FIRED = 22
   kit + 6 project), `cert243_r1.py` (CERT PASS, 0 overfull, max 0.000pt, 585 pages, 4/4 probes).

8. **Self-caught factual error.** The draft payload claimed the seven checked families contained no
   vanishing-jump member. `verify242_r1.py` L288-294 shows three of the seven have `sigma = 0`.
   Corrected before submission.

9. **Threshold refinement (`explore243_d.py`).** Added after the first certificate, to convert the
   counterexample from existential to uniform in `n`. Three iterations: (a) the first run printed a
   bogus `n = 1` threshold and a wrong asymptotic coefficient in the header (`pi^3/24` instead of
   `pi^3/48`, read off a numeric column whose normalisation I had mislabelled); (b) the symbolic
   series `arccosh(sec a) = a + a^3/6 + a^5/24 + O(a^6)` replaced the fit; (c) double-precision
   catastrophic cancellation made the convergence test fail spuriously at `n = 1024`, fixed by
   moving the test to 50-digit `mpmath`. Final: 0 FAIL. Payload amended, generator and certificate
   re-run.

10. **Payload clarity pass.** Three edits: the positivity clause moved so it governs both the bound
    and the equality case (and so the sentence continues the comma-terminated display); "does not
    extend beyond that sub-class" corrected to "beyond `n=1`, even within that sub-class", because
    the counterexample lies inside the `sigma = 0` class; the closer extended to list the
    recorded-data result among what is proved. Generator and certificate re-run.

11. **Chebyshev gap closed (`V7`/`V8`/`V9`).** On re-reading my own draft I found that Theorem C's
    trace formula was stated in the payload but verified only through its *consequences* (root scan
    W3a, cell condition W3b). Added exact symbolic checks. The first run failed at every `n`: the
    loop built `A^n` instead of `A^{2n}`, because the monodromy runs over `2n` rays. Fixed, not
    tuned. Final: **41 PASS, 0 FAIL**. The derivation route in the proposal was rewritten from the
    vague "half-circle reduction" to the clean `SL(2)` power identity that V7 actually verifies.

## What changed and why

- `payload_243_r1.tex` was edited four times in-round (refinement, two clarity edits, closer).
  Each edit was followed by a full generator run and a full out-of-repo compile certificate; the
  superseded pins are recorded in the proposal's "Artifact pins" so the audit trail survives.
- `verify243_r1_symbolic.py` was extended (V7/V8/V9) after the certificate was already green,
  because the payload asserts an identity the scripts did not yet check directly. The proposal's
  pins and expected outputs were updated accordingly.
- Two one-shot patch helpers (`_patch_*.py`) were used to make exact-match edits and deleted
  immediately after; the final files are the artifacts.

## Dead ends kept on the record

- `explore243_a.py`: unvectorised, timed out on 800k-point scans, superseded by `explore243_b.py`.
  Its A2 matched the `n = 1` closed form to 8 decimals; the three `nan` rows are exactly `T = 1`.
- `explore243_c.py` C2: `C_ray` rows truncation-limited at `m = 40n`. No claim rests on them.
- The `n = 1` "threshold" `38.025` in the first `explore243_d.py` run: a double-precision artifact
  of `sec(pi/2)`. Documented in D0 rather than removed.

## Labels

No status, priority or completion-classification label was added, removed or changed anywhere.
No manuscript file was touched. `git status --porcelain` shows only
`?? proposals/243-b-zero-cell-occupation-generic/`.

---

# ROUND 2 - 2026-12-20

Review addressed: `review-r1.md`. Three MAJOR findings (two false equations in
the payload's line-11 region and in the proposal's own Theorem B derivation;
one false scenario clause at line 6; one unqualified biconditional at line 22),
one MINOR wording finding at line 24, and two record-level findings (6-7) that
carry no payload action and were not acted on here. The core mathematics
(Theorems A-D) was verified sound and not rejected; this is a confirmation
round, not a re-derivation.

## r2 Order of work

1. **Re-pin before editing.** `chapters/appH-microscopic-proofs.tex` unchanged
   at `f0d6b98e...` / 1,379,493 B / 7,045 CRLF; the anchor paragraph
   `Which first law is established (conditional; not closure).` still unique,
   at byte offset 359972, line 2503, preceded by a blank line.
   `chapters/ch17-agenda.tex` unchanged at `76e2d8bf...` / 39,763 B.
   `git status --porcelain -- chapters/` empty. The Problem B label is still
   `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.`
   (appH L2203-2205, verbatim).

2. **Re-derived every corrected value rather than trusting the review.** The
   dispatch required independent sympy confirmation of S1, so all five corrected
   quantities were re-derived from the monodromy matrix and not copied:
   `A+B=D/T`; `D=(tau_0^2+1)(tau_1^2+1)=T^2+tau_0^2+tau_1^2+1`; the r1 claim
   "second coefficient = D/T" has residual `-(T^2+1)/T`; the r1 derivation line
   `tau_0^2+tau_1^2+2 = D/(tau_0 tau_1)` is false (at `(tau_0,tau_1)=(3,1)`:
   12 against 20/3, residual 5.333333); `f(0)=2+(T-1)^2/T`; and
   `f(1/2)=-(tau_0^2+tau_1^2)/T = 2-(tau_0+tau_1)^2/T`, so the r1 endpoint is
   off by exactly +2 (numeric at `(3,1/2)`: true `-37/6 = -6.166667`, r1
   `-49/6 = -8.166667`). The review's arithmetic was correct in every case;
   nothing was taken on trust, and nothing of the review's had to be corrected.

3. **A second defect the review did not report.** Re-deriving the `eta=0` case
   showed `tr M(mu)-2 = 2cos(2n pi mu)-2 = -4 sin^2(n pi mu) <= 0`, so every
   root at `eta=0` is a TANGENTIAL double root and a sign-change scan cannot
   see one. Round 1's W4 therefore passed vacuously: it found no positive root
   below `1/n` and reported that as evidence, when the scan was structurally
   blind on exactly that set. W4's body was replaced by a lattice-resolving
   check (spacing `1/(1000n)`, which puts every lattice point `k/n` exactly on a
   grid point and the nearest off-lattice point a full spacing away) that
   verifies the closed analytic form on the grid and reads the certified set off
   that form, with a positive control on the distance from every NON-certified
   grid point to the lattice. New W8 repeats this over `n=1..8`; W8c is the
   teeth: the unqualified condition `cosh(0)cos(pi/(2n))<1` is TRUE at `eta=0`,
   so the r1 biconditional would have predicted an occupied cell where the cell
   is empty. The `eta != 0` qualification in S3 is necessary, not cosmetic.

4. **Pack extension.** `frag243_r2_symbolic.py` (V10-V13 plus V13h2, 29 checks)
   and `frag243_r2_numeric.py` (W4 replaced, W8-W11 added, 17 checks) are
   assembled onto the pinned r1 scripts by `build243_r2_verify.py`, which
   asserts every marker occurs exactly once, re-confirms the inherited r1 text
   is present verbatim, and runs five injected controls (all FIRED). Final:
   symbolic **70 PASS / 0 FAIL** (41 inherited + 29 new), numeric
   **32 PASS / 0 FAIL** (15 inherited with W4 replaced + 17 new).

5. **Payload.** `mk243_r2_payload.py` applies five exact-substring replacements
   to `payload_243_r1.tex`, each asserted to occur exactly once in the whole
   source, so the other 19 lines stay byte-identical. Controls: needle
   duplicated (the uniqueness assertion must break), needle corrupted (the
   matcher must miss), and each r1 false string must be absent from the output.
   The first false-text probe `-(\tau_0+\tau_1)^2/T` matched the CORRECTED text
   `2-(\tau_0+\tau_1)^2/T`; replaced by `to \(-(\tau_0+\tau_1)`.

6. **Generator.** `gen243_r2.py` derived from `gen243_r1.py` by patching; the r1
   file is untouched, so its pins stay valid. Adds G3b: nine REQUIRED needles
   (one per corrected clause) and four FORBIDDEN needles (the r1 falsehoods),
   each with an injected control - needle removed for a REQUIRED, needle
   inserted for a FORBIDDEN. **41 CTRL-FIRED** = 22 kit + 6 project + 13 r2.
   G5 recomputed the POST prediction live from the current appH rather than
   carrying r1's.

7. **Certificate.** `cert243_r2.py` re-splices into the CURRENT appH outside the
   repository. PROBES were replaced with six strings drawn from the corrected
   text, deliberately avoiding hyphenated words: LaTeX breaks at an explicit
   hyphen and the kit's flattener deletes hyphen-at-line-break, so a probe
   containing one can fail spuriously. **CERT PASS**, POST `364b0faf...` /
   1,384,625 B / 7,070 CRLF, 0 undefined citations, 0 undefined references,
   0 multiply-defined, 0 Overfull above 2pt, 6/6 probes, 585 pages. The
   generator's G5 POST prediction and the certificate's independently sliced
   POST agree byte for byte.

8. **The overfull scan made real.** Round 1's certificate reported
   `Overfull hbox: total 0`, so the right-margin scan had never actually been
   exercised by a build. Added `--ctrl`: a 300-character unbreakable
   inline-math run spliced in ahead of the payload. Result
   `total 1, > 2.0pt 1, max 1469.141pt`, `CERT FAIL`, i.e.
   **CTRL-overfull-scan: FIRED**. The scan is real, and the zero in the real run
   is a measurement rather than a dead detector.

9. **One-word deviation from the review, then reverted.** The first S2 text read
   "this cannot fall below 2" where the review's snippet reads "it cannot fall
   below 2". Reverted to the review's wording byte for byte so the gatekeeper
   diffs a clean application; the payload, generator, both certificates and
   every affected pin were re-run afterwards.

## r2 What changed and why

- Five payload lines corrected: L6 (S2), L11 (S1 plus the summed identity),
  L18 (S3a), L22 (S3b), L24 (Finding 4 wording). No new physics and no new
  assumption: every added clause is implied by Theorem A, the certified-root
  definition `tr M(0)=2`, the counterexample paragraph, or the appH L2423
  free-lattice record.
- The S1 summed identity is kept inline in slash form, `\(T+T^{-1}\)` and
  `\(\tau_0/\tau_1+\tau_1/\tau_0\)` (9 and 26 bytes against the kit's 90-byte
  inline guard), rather than in the `\frac` form the review itself flagged as
  borderline. The certificate confirms 0 Overfull above 2pt, so no display is
  needed and none was added.
- S3b states the free lattice explicitly as `\(\mu\in\tfrac1n\mathbb{Z}\)`,
  copying the appH L2423 record's own notation, instead of the review's
  anaphoric "the free lattice recorded above". Reason: the insertion point is
  line 2503 and the record sits at line 2423, so "above" is true but the
  explicit form leaves no undefined referent for a reader who jumps straight to
  the new paragraph. `\mathbb` occurs 505 times in appH, so the macro is
  already in normal use there.
- The r1 verify scripts were NOT edited in place. `build243_r2_verify.py`
  re-assembles supersets, so the r1 pins `64aecb80...` (symbolic) and
  `ddd74574...` (numeric) remain valid and the inherited portion is checkable
  byte for byte.
- `gen243_r1.py` and `cert243_r1.py` are untouched; the r2 versions are derived
  by patching and live in separate files, so the superseded-pin audit trail
  survives without copying bytes.
- Every script in the pack was re-run with its output captured to a file in this
  folder, so no pin in `proposal-r2.md` is hand-transcribed.

## r2 Dead ends kept on the record

- **Local-minimum tangency detector** (local minima of `|tr M - 2|` plus
  ternary refinement): abandoned. It returned one interior candidate for `n=4`
  where two were expected, and found only one of the four lattice roots for
  `n=1` on `[0,1.25]`. Superseded by verifying the closed analytic form on a
  lattice-resolving grid and reading the certified set off that form, which is
  rigorous where the detector was only heuristic.
- **The `mu` rebinding trap.** `verify243_r1_symbolic.py` defines
  `mu = sp.Symbol('mu', positive=True)` at L56 and rebinds
  `mu = sp.Symbol('mu', real=True)` at L179, so `f.subs(mu, ...)` silently did
  nothing: V11a/V11d/V11e FAILED and V11f crashed with
  `TypeError: Cannot convert expression to float`. Fixed by resolving the symbol
  from `f.free_symbols`. A second miss of the same kind: the patch pattern
  `f.subs(mu,` does not match `fT1.subs(mu,`, so V12f kept the wrong symbol
  until an explicit `cos^2 -> 1 - sin^2` rewrite was added.
- **My own exponent typo in V13i/V13j.** I wrote
  `exp(2*acosh(sec(pi*m/2)) - pi)`, dropping the `2n = 2/m` factor. The printed
  series `e^{-pi}(1 + pi m + pi^2 m^2/2 + 5 pi^3 m^3/24 + ...)` confirmed the
  diagnosis exactly, the `m^3` coefficient being `pi^3/24 + pi^3/6 = 5 pi^3/24`.
  **The payload was not wrong**; the script was. Fixed, and V13h2 added to pin
  the exponent `2 n eta*(n) - pi = pi^3 m^2/24 + pi^5 m^4/384` so the factor
  cannot be dropped again.
- **Grid resolution in W4/W8.** With a fixed spacing, some lattice points fell
  between grid points (`n=3`: 1 of 3 found; `n=6`: 1 of 3). Fixed with spacing
  `1/(1000n)`.
- **Scan window in W9.** `hi = 1/(2n) + 0.05` ends below the first root once
  eta is large (`mu_1 -> 1/2`), which produced 15 spurious "NO ROOT" rows read
  as failures of the biconditional. Fixed with `hi = 0.55` unconditionally;
  W9a/W9b then report worst 3.794e-14 over 40 scans and 0 mismatches.
- **The first uniqueness control was dead by construction**: appending `b'x'` to
  a needle leaves the needle's occurrence count at 1, so the control could never
  fire. Replaced by needle-duplicated and needle-corrupted controls, both FIRED.
- **Spurious naive-scan noise.** W4's informational `scan_roots` returned one
  root at `mu=0.75` for `n=4`, from floating-point noise flipping the sign of a
  tangential double root. The naive count is now printed, not asserted; the
  rigorous statement is the analytic identity `tr M - 2 <= 0` with equality
  exactly on the lattice. This strengthens the vacuity record rather than
  weakening it.

## r2 Labels

No status, priority or completion-classification label was added, removed or
changed anywhere. Problem B remains `Status: OPEN. Priority: CRITICAL PATH.
Completion: PROGRAMME CONDITIONAL.` (appH L2203-2205, verbatim). The sibling
edge `B.nonblock-h2-zero-cell-criterion-proof` was not bundled. No manuscript
file was touched: `git status --porcelain` shows only
`?? proposals/243-b-zero-cell-occupation-generic/`.

## Orchestrator disposition (2026-12-20)

Round-2 verdict ACCEPT (review-r2.md, extracted verbatim from the gatekeeper
transcript, 28,728 B): "VERDICT: ACCEPT | MILESTONE: none | FLAGS: none |
PROGRESS: improving | OPEN: 0/0". Step-(e) sanity check: zero \label/\ref/\cite/
status strings in the payload; the lone "solved" occurrence is the scoped n=1
sub-class statement; the closer states the package adds no closure to the missing
step of Problem B, which remains open. INTEGRATED at global ordinal 158
(integrator, alone): pure insertion post = pre[:i] + payload + pre[:i] at appH
L2503-2527, anchor displaced L2503 -> L2528; PRE f0d6b98e7e0618f5b42179f0f29d88ea112405c5/
1,379,493 B/7,045 CRLF -> POST 364b0faf9b23d14f388f11ed2260f54c6f015d30/1,384,625 B/
7,070 CRLF, exact match to the prediction; build_check PASS 585 pages, 0 overfull
(max 0.00pt), 0 undefined refs/cites, git diff --check clean; backup at
scratch/integrator-backup/243-b-zero-cell-occupation-generic/. Left UNCOMMITTED for
the author. Ledger block ## 243 appended (reports/ledger.md L8253+, ASCII, LF).
Counters: accepted 15 -> 16 (ordinals 143-158), stall 0. The 3(a) full scan due at
ordinal 158 was discharged by the r2 gatekeeper via certified coverage (no
literal-scan claim). Pathfinder post-integration diff-update dispatched: edge
consumed, 242 avenue (2) bounded dead in its stated general form, avenue (1)
re-scoped, Finding 7 stale "~1/sqrt(mu)" caveat propagation.
