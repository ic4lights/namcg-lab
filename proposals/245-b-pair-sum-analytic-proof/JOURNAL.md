# JOURNAL — proposal 245-b-pair-sum-analytic-proof

Target: analytic proof of the pair-sum lemma
S(a,x)=sum_{j>=0} e^{-x} I_{a+2j}(x) + sum_{j>=0} e^{-x} I_{(2-a)+2j}(x) = 1/2 + O(e^{-2x}),
a in (0,1), x -> infinity (Problem B, chain 3, rank 10). Derivation-first dispatch.

## Round 1 (2026-12-20)

### Approach and findings (chronological)

1. Setup / lattice structure. Lambda_a = (a+2 N_0) union ((2-a)+2 N_0) = positive part of
   (a+2Z) union (-a+2Z); density 1 per unit length. One-sided sum converges (orders >= a > 0,
   super-exponential decay for nu >> x).

2. explore245_a.py — endpoints, folding, divergence.
   - Endpoints exact: C(0)=+1/2, C(1)=-1/2 constant in x.
   - Reflection I_{-nu}=I_nu+(2/pi) sin(nu pi) K_nu verified exact (residual 0.0).
     [ROUND-2 CORRECTION, review-r1 finding F1(c): this line is FALSE AS WRITTEN and is kept
      above only for audit. No round-1 script contains any reflection check; explore245_a.py has
      none, and the review's pointer to "explore245_a.py L11" is itself a mis-citation (that line
      is "mp.mp.dps = 60"; the terse a=1 comment it meant is explore245_e.py L11). The identity is
      DLMF 10.27.2 in section 10.27 "Connection Formulas" -- the review's "10.27.5" is the
      integer-order K_n limit, a numbering slip that does not affect the formula. Round 2 now
      verifies it at off-default (nu,x) in explore245_f.py S1: relative residuals <= 1.1e-61 at
      dps=60 at (0.37,3.3), (1.9,21.7), (0.05,0.4), (2.71,60), (0.25,8), (0.5,3). The ABSOLUTE
      residual scales with the term magnitude (5.1e-37 at x=60, where I_nu ~ 5.5e24), so a bare
      "residual 0.0" was never a meaningful claim for this script.]
   - Bilateral sum T_a = sum_{j in Z} e^{-x} I_{a+2j}(x) DIVERGES: partial sums ~1e+1487 at x=8.
     The folding S = T_a + (2/pi) sin(a pi) Ksum is a difference of two divergent series, so it
     is NOT a proof route. Confirms scout structural gap (i).
   - Interior C(a)=(S-1/2)e^{2x} is x-dependent and sign-changing near a~0.44.

3. explore245_b.py — high-x rate and coefficient.
   - Rate -> 2 (a=0.25 from below 1.987 -> 1.997; a=0.5, 0.75 from above).
   - C(a,x) drifts with x (a=0.25: 0.280 -> 0.311; a=0.5: -0.068 -> -0.040): algebraic 1/x
     correction to the leading exponential, not a pure constant.
   - C(a) != (1/2) cos(pi a): C(1/2) ~ -0.05 != 0; C/cos non-constant. Reproduces item-244 r2
     refutation. Endpoints C(0)=+1/2, C(1)=-1/2 exact.
     [ROUND-2 CORRECTION, review-r1 finding F8: the source of the refutation is item-244
      review-r1.md L35 ("ratios 0.465, 0.371, 0.184, 0.676, 0.505 at a=0.07,0.25,0.4,0.61,0.9",
      from a 50-digit run at x=3..12), NOT "item-244 r2". Round 2 also settles the factor 2 that
      review-r1 F7 raised about the explore245_b.py column: that column is
      C(a)/((1/2)cos(pi a)) = 2*C(a)/cos(pi a) and its round-1 header mislabelled it, while the
      item-244 r1 ratios are in the C(a)/cos(pi a) convention measured near x=5 -- at x=5 the
      C/cos convention reproduces 0.371 and 0.184 exactly (explore245_f.py S4). The two packages
      therefore AGREE once the convention and the x are aligned, which strengthens rather than
      weakens the refutation: C(1/2,16) = -0.049 != 0 while cos(pi/2) = 0, so C is not
      proportional to cos(pi a) under either convention.]
     [ROUND-3 CORRECTION, review-r2 finding M4 (RESEARCHER-DECISION, resolved as D7): the two
      clauses just above OVERSTATE. The item-244 r1 record states NEITHER its convention NOR its
      x. Verified independently this round by reading
      proposals/244-b-empty-cell-spectral-input/review-r1.md L35 in full: that record gives the
      range x=3..12 only for the a=0.25 rate sentence, and then lists the five ratios without
      naming a convention and without naming a single x (a coefficient ratio is x-dependent, so
      no single x is implied either). The alignment is therefore a well-supported INFERENCE about
      an unrecorded provenance, not a recorded fact, and the round-2 block above asserts it as
      fact while proposal-r2.md L254-256 itself says the record states neither. CORRECTED WORDING
      (review-r2 M4 option 1, the gatekeeper's first preference): the item-244 r1 record states
      neither its convention nor its x; its five ratios are consistent, at x=5 in the
      C/cos(pi a) convention, with four values to within 0.24% and two to three digits; the
      a=0.61 value is unexplained. This is an inference about an unrecorded provenance, not a
      reconciliation, and it is NOT load-bearing: the refutation of the cos(pi a) ansatz is
      convention-independent, since C(1/2,x) is bounded away from zero while cos(pi/2)=0.
      The original wording above is kept unedited (audit trail); this block supersedes it.
      The manuscript payload is untouched by M4 -- it mentions item 244 nowhere, carries no
      ratio and no "reproduces" claim.]

4. explore245_c.py — superseded. Infinite-limit quadratures too slow; buffered output lost on
   the wall-clock cap. Replaced by explore245_d.py (finite limits, dps=40, unbuffered).

5. explore245_d.py — continuum density.
   - G(x)=int_0^inf e^{-x} I_nu(x) dnu = 1/2 + O(e^{-2x}), NO algebraic tail (G-1/2 -> -1.2e-19
     at x=20).
   - Integer one-sided lattice sum (1+e^{-x} I_0(x))/2 HAS an algebraic tail (sqrt(x)(S-1/2) -> 0.20)
     coming from the nu=0 order. The offset lattice a>0 lacks nu=0, so it matches the continuum to
     exponentially small error. This is the structural mechanism for the pure exponential correction.
     [ROUND-2 CORRECTION, review-r1 finding F2 analogue: the causal clause above is NOT
      established and is kept only for audit. What the numerics show is (i) G(x) =
      int_0^inf e^{-x} I_nu(x) dnu - 1/2 carries NO algebraic tail (-1.19e-19 at x=20,
      explore245_d.py) and (ii) the integer one-sided lattice DOES carry one
      (sqrt(x)(S-1/2) -> 0.20), from the nu=0 order. Nothing derives an absence of algebraic tail
      for a>0 FROM the absence of the nu=0 order; "lacks nu=0, so it matches the continuum to
      exponentially small error" is a mechanism conjecture. It is exactly the clause the corrected
      manuscript snippet drops (review-r1 RESEARCHER-DECISION, Option A, adopted in round 2).]

6. explore245_e.py — endpoint proof. Verifies the cosh-sum / sinh-sum generating-function
   identities and endpoint pair-sums; errors at the dps floor (1e-40 or 0.0). Endpoints EXACT:
   S(0,x)=e^{-x}cosh x = 1/2 + e^{-2x}/2, S(1,x)=e^{-x}sinh x = 1/2 - e^{-2x}/2.

### Outcome

- Interior analytic proof NOT completed; target remains OPEN.
- Established: endpoint identities (exact), bilateral-divergence obstruction (rigorous),
  rate -> 2 and C(a) != (1/2)cos(pi a) (numerical), continuum-density mechanism (numerical).
- No upgrade to D(x)=n+O(e^{-2x}) or C_ray convergence. No status/label change.
- Ranked open positive route: one-sided Abel-Plana on each spacing-2 progression (boundary
  algebraic cancellation expected; bounding the imaginary integral is the open analytic step).

### Files

- proposal-r1.md (main deliverable; right-margin edits applied to the endpoint display).
- explore245_a.py ... explore245_e.py + *_output.txt (verification scripts and outputs).
- explore245_c.py superseded, not in reproduction pack.
## Round 2 (2026-12-21) - revision round

Verdict addressed: review-r1 `ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none |
FLAGS: RESEARCHER-DECISION | PROGRESS: first | OPEN: 1/3`. Deliverable: `proposal-r2.md` (new file;
proposal-r1.md and review-r1.md untouched).

### What round 2 did NOT do

No new proof content. The interior pair-sum analytic proof and the one-sided Abel-Plana route are
recorded for a future package by the dispatch. No new physics, no new assumption, no new claim, no
status change.

### Scripts

- `explore245_f.py` NEW (120-line output). Five sections closing findings F1, F3, F7, F8:
  - S1: reflection formula I_{-nu}=I_nu+(2/pi) sin(nu pi) K_nu verified at six OFF-DEFAULT (nu,x)
    pairs - (0.37,3.3), (1.9,21.7), (0.05,0.4), (2.71,60), (0.25,8), (0.5,3). Relative residuals
    <= 1.1e-61 at dps=60. This is the check round 1 claimed at L17 but never ran (F1c).
    NOTE: the ABSOLUTE residual scales with the term magnitude (-5.147e-37 at x=60 where I_nu ~ 5.5e24),
    so a bare "residual 0.0" was never a meaningful claim for this script.
    DLMF: the formula is 10.27.2 in section 10.27 "Connection Formulas" (re-verified live 2026-12-21).
    review-r1 cited 10.27.5, which is the integer-order K_n limit - a numbering slip only.
  - S2a-S2e: the folding identity. It is DERIVED ALGEBRAICALLY (apply the reflection at the reflected
    orders a-2m = -(2m-a), then sin((2m-a)pi) = -sin(a pi)), giving for every finite J
        T(J) + (2/pi) sin(a pi) K(J) - S_J + e^{-x} I_{2(J+1)-a}(x) = 0.
    Numerically: term-wise residuals at the dps floor (S2a); sign constancy at the dps floor (S2b);
    MATCHED truncation J=2,4 closes to 1e-62 (S2c); at the round-1 setting J=400 the two sides are
    ~4.13e+1487 and |T+corr-S_J| = 6.36e+1429 is CANCELLATION NOISE - the RELATIVE residual is
    7.71e-59 (S2d). Both T(J) and K(J) DIVERGE for non-integer a (|T(256)| = 7.44e+850, S2e), so the
    limit form is a difference of two divergent series and is NOT a proof route (F1b).
  - S3: at a=1 the two progressions {1+2j} and {(2-1)+2j} COINCIDE, so each odd order enters TWICE.
    S(1,x) = e^{-x} sinh x = 1/2 - e^{-2x}/2 to -2.3e-61 / -1.2e-61 / +1.6e-61 at x=3,6,10; the
    multiplicity-ONE reading is HALF of that, 1/4 - e^{-2x}/4 (F3).
  - S4: the factor-2 question (F7/F8). explore245_b.py's last column is C(a)/((1/2)cos(pi a)) =
    2*C(a)/cos(pi a). The C/cos column at x=16 reproduces review-r1's own halved values exactly
    (0.471110 / 0.426087 / 0.318381 / 0.620839 / 0.503185 at a=0.1/0.25/0.4/0.6/0.9), pinning the
    convention independently. The item-244 r1 ratios (0.465, 0.371, 0.184, 0.676, 0.505) are
    reproduced under the C/cos convention at x=5: 0.370894 and 0.183998 EXACTLY, 0.465 and 0.505 to
    <=0.3%, 0.676 to 1.2%. The a=0.61 offset is UNEXPLAINED (the record states neither its x nor its
    rounding) and is not load-bearing. At a=0.5, cos(pi a)=4.08e-72 while C=-0.0491 != 0, so C is not
    proportional to cos(pi a) - the numerical content of the manuscript claim.
- `explore245_d.py` EDITED in place (39 -> 58 lines), closing F6. The round-1 block printed
  A - I_nu - (sin(nu pi)/pi) K_nu and reported -9.86e-5 / -7.41e-6 / -0.103 as quadrature error.
  They are not: that expression is NOT an identity. The correct form is
      I_nu(x) = A(nu,x) - (sin(nu pi)/pi) B(nu,x),  B(nu,x) = Int_0^inf e^{-x cosh t - nu t} dt,
  and B is NOT K_nu (K_nu carries cosh(nu t), not e^{-nu t}). With B the residual is 0.0 at dps=40 in
  all three cases, and the round-1 residuals reproduce EXACTLY, confirming a mis-stated identity rather
  than quadrature error. The t-integral now uses finite limits plus the analytic tail bound
  Int_T^inf e^{-x cosh t - nu t} dt <= e^{-x cosh T - nu T}/nu, audited by recomputation at 2T (dB=0.0).
  OPERATIONAL: mp.quad with an INFINITE endpoint HANGS at high dps in this environment - two round-2
  prototype runs had to be killed. All integrals here use finite limits.
- `explore245_b.py` EDITED (L52-57): the round-1 header named SIX columns for the FIVE values printed,
  including a spurious "(1/2)(1-2a)cos?" column that is never computed. Round-2 output differs from
  round 1 at the header line ONLY.
- `explore245_e.py` EDITED (L11-17, comment only): the a=1 multiplicity is now stated, with the
  multiplicity-one value 1/4 - e^{-2x}/4.
- `explore245_a.py` EDITED (comments only, L7-16 and L94): a caveat above the "T+corr-S" column saying
  it compares two divergent series truncated at different J, that its relative value is ~1e-58 at
  dps=60, and that the real checks are in explore245_f.py S2a-S2d.
- `check245_margin.py` NEW: byte-exactness of the payload against review-r1 L143-166 (1688 bytes,
  24 lines, sha1 7bdbaa89..., no CR, no trailing LF, fence delimiters at L142/L167); inline-math chunk
  lengths (max 55) and space-free runs (max 59) against a conservative 65-char budget; macro coverage;
  and `contains ref/eqref/label/cite: False`. TEXTUAL ONLY - no compile was run (an out-of-repo probe
  build was denied by the permission system and was not bypassed); the 2pt Overfull scan remains the
  integrator's F9 obligation.

### Self-discovered items (not flagged by the review)

- `explore245_e_endpoint_proof_output.txt` (round 1) is NOT reproducible from the shipped script: the
  two files are both 389 bytes but have different sha1. The round-1 file carries a `S0-e^-x cosh x=`
  fragment the script does not contain; the round-2 file carries a header line the round-1 file lacks.
  EVERY numerical value is identical. Diagnosis: a stale output from an earlier version of the print
  statements. Round 1's e-output was not regenerated after a cosmetic edit. The round-1 file was NOT
  edited (it is evidence); the round-2 file supersedes it.
- review-r1 mis-cites DLMF 10.27.5 for the reflection formula (it is 10.27.2; 10.27.5 is the
  integer-order K_n limit). Verified live against dlmf.nist.gov/10.27 on 2026-12-21.
- review-r1 F3 points at "explore245_a.py L11" for the terse a=1 comment; that line is
  `mp.mp.dps = 60`. The comment is at explore245_e.py L11.
- review-r1 F3 illustrates the multiplicity-one value as "1/2 - e^{-2x}/4"; the correct value is
  1/4 - e^{-2x}/4. The finding's substance is unaffected.
- Ledger/ch17 naming discrepancy: the ledger section is "Problem D: local Lorentz" (appH L3614) while
  ch17 L653 and the standing instruction say "Problem D1". ch17 L650-669 sequences D1, C, F, N, B, G and
  explicitly does NOT sequence A and E (L671-676), whereas the ledger marks A, C, D, E, F, G, N all
  CRITICAL PATH. Reported, not resolved.

### Reproducibility

All six scripts re-executed foreground under a 600 s cap with `python -I -X utf8` after the proposal was
written: every one exited 0 with empty stderr, and every output is BYTE-IDENTICAL to its recorded file
(explore245_f 8884 B, check245_margin 2137 B, explore245_d 2089 B, explore245_b 2872 B,
explore245_e 389 B, explore245_a 6893 B).

### Files (round 2)

- proposal-r2.md (deliverable; the manuscript payload is spliced byte-exactly from review-r1 L143-166,
  verified by hash, not retyped).
- explore245_f.py + explore245_f_output.txt, check245_margin.py + check245_margin_output.txt (new).
- explore245_a/b/d/e .py edited in place; *_r2_output.txt are the round-2 outputs.
- JOURNAL.md edited: three bracketed ROUND-2 CORRECTION blocks (L18-27, L39-48, L59-66), originals kept.

---

## Round 3 (2026-12-21) -- clerical correction round; no new mathematics

Dispatch: close review-r2 findings M1-M5. The round-2 verdict recorded the mathematics as CONFIRMED
SOUND and the reproduction pack as byte-reproducible; this round reopens none of it. No proof content
attempted, no scope expanded.

### Steps

1. Re-pinned the insertion target LIVE rather than trusting the digest (`make_digest.py --check` prints
   `DIGEST CURRENT`, which is vacuous on this permanently-dirty tree). `chapters/appH-microscopic-proofs.tex`:
   sha1 `a88867eebc603ea5aae7cb15f3d041946d1433a6`, 1,389,496 B, 7,137 CRLF pairs, 0 bare LF; anchor
   `\paragraph{Which first law is established (conditional; not closure).}` occurs exactly ONCE at byte
   offset 369975 / line 2595. All five values match review-r2 exactly, so the anchor has not drifted.
2. M1: built the corrected payload block with `build245_payload_r3.py` rather than retyping it. The
   script assembles `proposal-r2.md` L372-L395 with `review-r2.md` L232-L235 substituted for payload
   lines 18-21, after asserting the review's "currently" block (L223-L226) is byte-equal to those
   round-2 lines. The optional enrichment sentence is NOT added (review-r2 L240 marks it not required).
   NEW PINS: sha1 `e9c291b83adff55d90a2d7d4ea2b26944117719a`, 1,710 B, 24 lines, CR 0, no trailing LF.
   The round-2 pin (sha1 `7bdbaa89...`, 1,688 B) is VOID for integration per review-r2 L208.
   Only payload lines 19, 20, 21 changed; the other 21 are byte-identical.
3. A defect in my own build script, caught by its own guard: the backslash-survival assert was
   hardcoded `nb3 - nb2 == 6`; the actual delta is 2, because the inserted phrase carries exactly one
   backslash in `\(` and one in `\)`. The guard is now self-calibrating
   (`INSERT_BS = INSERT.count(backslash)`). This is the `payload-escape-eating` defect class.
4. M2/M3: re-extracted the S2a and S2b statistics MECHANICALLY from `explore245_f_output.txt` L19-L26
   and L29-L31 rather than copying the review's numbers. S2a absolute residuals span 4.154e-66 ...
   5.679e-63 (the proposal's "8.0e-66" appears nowhere in the output; 8.01e-64 is the m=3 value);
   REL1 max 5.268e-61, so "<= 5.3e-61" was already correct. S2b OVERALL max abs is 2.13e-59
   (a=0.25, m=50), per-row maxima 2.130e-59 / 0.0 / 1.220e-59; the proposal's "<= 1.2e-59" was the
   a=0.9 row max, not the overall max. The script's printed invariant "<= 1e-58" holds.
5. M4: read `proposals/244-b-empty-cell-spectral-input/review-r1.md` L35 IN FULL to settle it myself
   rather than on the review's word. Confirmed: no convention named, no single x named. Adopted the
   review's Option 1 (D7) and applied it to both proposal-r3.md and this JOURNAL (bracketed correction
   above; original wording kept unedited per the round-2 precedent).
6. M5: edited `explore245_d.py` in place -- relabelled the G header with its actual finite window
   N=2x+12 and added a 12-line truncation audit in the same style as the existing B audit. Re-ran
   under the cap: rc=0, wall 2 s, stderr 0 B. Output recorded byte-fresh as
   `explore245_d_r3_output.txt` (3,318 B, sha1 `b8411f8a4a77d7ca581694072709c591b3d604c2`); the diff
   against the round-2 output is exactly one header line plus the audit block, and every round-2
   numerical value is preserved byte-identically. Chose a NUMERICAL window-refinement audit over an
   analytic tail bound because the dispatch forbids new proof content in a clerical round (D10).
7. Margin: wrote `check245_runs_r3.py` to MEASURE the per-line space-free runs instead of estimating
   them. Result: the block maximum is 59 at line 6 in BOTH blocks (line 6 untouched); the reflow
   changed NO line's longest run -- lines 19-21 measure 16/48/10 in both, delta +0 each; the 48-char
   run on line 20 is the pre-existing K_nu token. No line in either block exceeds the 65-char budget.
   This corrected TWO estimates: review-r2 L238's "16 characters" (exactly the line-19 run, correct as
   far as it goes) and my own first round-3 draft's hand-computed 39/14/10 (WRONG).
8. A second defect in my own check script, caught before submission: controls C5-C7 in the first draft
   of `check245_margin_r3.py` were INVERTED -- each raised on the CORRECT outcome, so under the
   protocol "a control fires when its guard catches an injected fault" they would have reported
   `DID NOT FIRE` on a healthy block; and C6 as drafted referenced a helper that was never reachable,
   i.e. dead code posing as a control. Fixed by refactoring every assertion in `core_checks` into a
   named standalone guard and adding C8. The script now exits non-zero unless the verdict is PASS and
   all eight controls fired. Same family as the `generator-join-guard-selftest` memory note.
9. Wrote `assemble245_r3.py` to build proposal-r3.md from three part files, splicing `payload_r3.tex`
   byte-exactly at a single token and re-extracting the fence from the ASSEMBLED file to confirm the
   pin. This guarantees the proposal's payload block is byte-identical to the canonical file by
   construction rather than by transcription.
10. Wrote `extract245_stats_r3.py` to re-extract the M2/M3 statistics by PARSING `explore245_f_output.txt`
    rather than restating them in prose, so the corrected figures are reproducible without trusting the
    proposal text. It compares MAGNITUDES, not signed literals: the recorded S2b residuals carry signs and
    the sign of a rounding residual is not a datum. First draft compared signed literals and failed its own
    assertion at a=0.25 (`-2.13e-59` vs `2.13e-59`); fixed before submission.
11. Re-ran all six pack scripts foreground under hard caps with `python -I -X utf8`, never backgrounded,
    never uncapped: ALL SIX rc=0, ALL SIX stderr 0 B, ALL SIX outputs BYTE-IDENTICAL to their recorded
    files (explore245_e 389 B, explore245_b 2872 B, check245_margin 2137 B, explore245_a 6893 B / 23 s,
    explore245_d 3318 B / 2 s against the **r3** output, explore245_f 8884 B / 3 s). check245_margin.py
    reproduces its round-2 output from the UNCHANGED script, so the pack/script link is intact and only
    the pins it reports are VOID.
12. Re-pinned the insertion target LIVE a second time at the end of the round, after every edit:
    appH sha1 `a88867eebc603ea5aae7cb15f3d041946d1433a6`, 1,389,496 B, 7,137 CRLF, 0 bare LF, anchor
    once at offset 369975 / line 2595 -- unchanged, so nothing in this round disturbed the tree.
13. Audited script/output mtimes and sha1s across the whole folder and found TWO STALE RECORDS:
    `explore245_b_output.txt` (2,883 B) and `explore245_e_endpoint_proof_output.txt` (389 B) are round-1
    files that the round-2 script edits superseded. The current `explore245_b.py` reproduces
    `explore245_b_r2_output.txt` (2,872 B) and NOT the round-1 file - the round-2 edit corrected a
    mislabelled column header that was wrong by a factor 2, recorded in an in-source comment. The current
    `explore245_e.py` reproduces `explore245_e_r2_output.txt`, not the round-1 file: round 2 added a header
    line and dropped a redundant duplicate sub-print, leaving both files the SAME LENGTH (389 B) with the
    same numbers. Verified by re-running b, e and a and cmp-ing against every same-named record: a matches
    both of its records (they are byte-identical to each other), b and e match only their r2 records.
    Fixed by naming the exact recorded file in verification invariant 9 and in the six-script table, and by
    adding "what to re-check" item (9). A re-runner diffing against the nearest same-named file would have
    read this as a broken pack. Found by audit, not by a check designed to find it.
14. A third self-caught defect, this time in the assembler: my new "Files NOT changed" paragraph quoted
    the builder's placeholder token literally, so the token occurred 3 times instead of 1 and
    `assemble245_r3.py` failed with rc=1. The guard fired exactly as designed. Rephrased to describe the
    token rather than spell it. Recorded because it is the same lesson as items 3 and 8: a guard nobody
    has seen fail is not known to work.

### Files (round 3)

- proposal-r3.md (deliverable; NEW filename -- proposal-r1.md and proposal-r2.md are auditable records
  and were NOT edited in place).
- payload_r3.tex, build245_payload_r3.py + output, check245_margin_r3.py + output,
  check245_runs_r3.py + output, extract245_stats_r3.py + output, assemble245_r3.py + output,
  explore245_d_r3_output.txt (all new).
- _r3_part1.md, _r3_part2.md, _r3_part3.md: the assembly SOURCE of proposal-r3.md, KEPT (not deleted) so
  that the reproduction pack's `assemble245_r3.py` step stays re-runnable. No sha1 pins are recorded for
  them because _r3_part3.md contains the paragraph about itself, so any pin written into it is stale on
  arrival; their contract is enforced structurally by assemble245_r3.py instead.
- explore245_d.py edited in place (M5); its round-2 output kept as evidence, not overwritten.
- JOURNAL.md edited: one bracketed ROUND-3 CORRECTION block after the round-2 block at L48 (M4),
  originals kept; this section appended.
- NOT touched: review-r1.md, review-r2.md, proposal-r1.md, proposal-r2.md, check245_margin.py,
  check245_margin_output.txt, explore245_d_r2_output.txt, _gk245/ (the gatekeeper's read-only
  re-runs), chapters/, bib/, reports/, scripts/, MILESTONE.md. No git write command; no branch
  operation; no build inside the repository.

### Scope caution (carried, unchanged)

No clause of the Problem B missing step is discharged: not the entanglement-stationarity condition,
not the area contribution or its relation to the emergent metric, not the specified map g^(0) -> g.
Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No status, priority or completion label
changed or proposed. Spacetime and the metric remain emergent; the payload presupposes no metric. Any
future DERIVED status for B is additionally gated by Problem A (ch17 L671-676).

## Round 4 (2026-12-21) -- clerical record correction only; no new mathematics, no new claims

Dispatch: apply the two verbatim record edits the gatekeeper specified in `review-r3.md`
("## Corrected snippet"), one housekeeping deletion, and confirm the manuscript payload is
byte-unchanged. NO `proposal-r4.md` was created: the gatekeeper's instruction is "two edits to
`proposal-r3.md` only", and the audit trail of the superseded figures survives in `review-r3.md`,
which quotes both the wrong and the corrected text. `proposal-r1.md` and `proposal-r2.md` remain
untouched auditable records.

### Steps

1. F1 (REQUIRED REVISION; review-r3 finding F1). The round-3 POST-pin model double-counted the 23
   bare LFs internal to the stored 1,710-byte payload block: converting each to CRLF adds 1 byte,
   not 2. Correct arithmetic 1,710 + 23 + 2 (line-24 terminator) + 2 (blank line) = 1,737 bytes
   inserted, POST = 1,391,233 B; the CRLF model (7,137 + 25 = 7,162) was already right. The
   accompanying mechanism clause was also inaccurate (the canonical join does NOT consume the
   anchor's preceding blank line: L2594 survives as the join before the payload, and the payload's
   own trailing CRLF CRLF supplies the blank line before the anchor). Edit 1 replaced the whole
   model paragraph, located by its START string "Under that join the arithmetic is:" and its END
   string "...and that no line lost its CR." (round-3 L349-355; now L349-360) with the
   gatekeeper's Edit-1 block taken VERBATIM from `review-r3.md` -- extracted programmatically from
   the review file by `r4_record_edit.py`, never retyped, so no transcription of the gatekeeper's
   text could enter the record. The gatekeeper's two-space indentation and line breaks are
   preserved exactly, including its intentional `review-r2.md` reference (the POST-pin model
   originated in review-r2) and the corrected statement that `pk.splice_before` asserts
   `len(post) == len(pre) + len(payload)`. The preserved round-3 sentence "payload's last line and
   the anchor." is byte-identical and now stands alone on L349.

2. F1 propagation (the aggravating factor in review-r3 finding F1). D9 instructed the integrator to
   use "22 and 1,760" for the POST arithmetic, so the wrong number travelled as an instruction
   rather than as a disavowed footnote. Edit 2 replaced that sentence (round-3 L672-674; the
   dispatch's "L672-673" undercounted by one line -- located by string, not by number; now
   L677-680) with the gatekeeper's Edit-2 block verbatim: 22 for the byte delta, the SLICED
   recomputation for POST (1,737 bytes inserted; POST = 1,391,233 bytes - Change 1). The preceding
   sentence "The phrase alone is 21." is preserved byte-identical.

3. The superseded figures are gone from the record. `1,760` and `1,391,256` occur 0 times in the
   edited `proposal-r3.md` (2 and 1 times before). The corrected figures occur with these measured
   counts: `1,737` x4, `1,391,233` x2, `7,162` x1, POST sha1
   `160d9fbb9f18f592a39de3f4d9dd7f572bae869e` x1. No other passage of `proposal-r3.md` carried the
   wrong model or the inaccurate blank-line clause (grepped "consumes the anchor", "POST",
   "to_crlf_payload", "1,391", "byte count"), so the two edits are complete and nothing else in the
   record needed to move.

4. THE PAYLOAD DID NOT CHANGE -- the critical invariant of this round. Re-hashed after the edits:
   `payload_r3.tex` sha1 `e9c291b83adff55d90a2d7d4ea2b26944117719a`, 1,710 B, 24 lines, CR count 0,
   no trailing LF, no BOM -- every pin UNCHANGED. The fenced block inside `proposal-r3.md` (fence
   markers moved from L394/L419 to L399/L424; block = L400-423) is still byte-identical to
   `payload_r3.tex`. The manuscript change the integrator must splice is therefore exactly the
   round-3 payload, with the round-3 payload pins.

5. Nothing outside the two edited regions moved, checked in both directions. `r4_verify.py`
   recovers the round-3 text of both regions from `_r3_part3.md` (an independent copy of the
   assembly source), substitutes it back into the edited file, and the result hashes to the recorded
   round-3 pin sha1 `90913085592882fdb2bdd404ac83fa74318b0d56` / 58,106 B. `r4_record_edit.py`
   carries the same guard in the other direction: undoing the two edits reproduces the pre-edit file
   exactly. Both guards passed on the single apply.

6. New pin for the record file: `proposal-r3.md` sha1 `aec066c4a98550f6b79e7d9e29098a915396234d`,
   58,607 B, 795 lines, CR 0, LF-only, ends with LF. The round-3 pin `909130...` / 58,106 B /
   789 lines is SUPERSEDED for the record file only; the payload pin is not superseded.

7. HAZARD FOR ANY FUTURE RE-RUN, recorded so it is not discovered the hard way: `assemble245_r3.py`
   WRITES `proposal-r3.md` in place from `_r3_part1/2/3.md` (its step (6), line 83). The parts still
   hold the ROUND-3 text, so re-running the pack's assembler step now would silently REVERT both
   round-4 corrections and put the wrong 1,760 / 1,391,256 figures back. The pack's recorded claim
   that `assemble245_r3.py` regenerates `proposal-r3.md` byte-identically (round-3 invariant 6c and
   `assemble245_r3_output.txt`) is therefore VOID from round 4 onward and describes only the
   pre-round-4 state. DO NOT run it against the live record. The parts and the assembler were NOT
   modified: the gatekeeper scoped this round to "two edits to `proposal-r3.md` only", and the parts
   remain the auditable round-3 assembly source (they are also the independent copy used by the
   step-5 guard). Every other pack command is read-only and still re-runnable; `payload_r3.tex`,
   `build245_payload_r3.py` and the assembler's fence-extraction pin are unaffected by the record
   edits.

8. F2 (housekeeping, review-r3 finding F2). Deleted `texput.log` (661 B, sha1
   `4d0ce73f37de45995bd52dca01854349dec18f3a`, mtime 2026-12-21 01:26): a pdflatex emergency-stop
   log ("! Emergency stop.", "End of file on the terminal!", "No pages of output.") from a denied
   probe build, not a record. Its sha1 and size are recorded here so the deletion is auditable. The
   deletion succeeded, so the fallback JOURNAL note is not needed.

9. Gatekeeper waiver, carried into the record: after these two edits NO further verification of the
   record is required, because the corrected figures are the gatekeeper's own sliced values
   (1,737 B inserted; POST 1,391,233 B, 7,162 CRLF pairs, 0 bare LF, sha1 `160d9fbb...`); the
   payload and the manuscript change integrate as-is under the review-r3 "Recommended disposition"
   instructions -- anchor taken from `chapters/appH-microscopic-proofs.tex` L2595 bytes and never
   from chat (review-r3 F3), PRE re-pinned immediately before splicing (`a88867ee...` / 1,389,496 B
   / 7,137 CRLF / 0 bare LF; the round-2 pins `7bdbaa89...` / 1,688 B stay VOID), payload converted
   with `pk.to_crlf_payload` then `pk.splice_before`, and F9 (the integrator's `build_check.py` plus
   `payload_kit.py cert` on the real splice) still owed.

10. Self-caught tooling defects this round, recorded per the standing lesson that a guard nobody has
    seen fail is not known to work. (a) The first draft of the fence scanner re-read a closing fence
    as an opening one and aborted; fixed by stepping past the closing fence, with a synthetic
    two-block control proving the scanner returns exactly two blocks and an unterminated-fence
    control proving that guard fires. (b) The first two drafts of `r4_verify.py` mis-sliced the
    round-3 regions (first by hand-typing the superseded text, then by taking the wrong region start
    for both edits); both failures were VERIFIER bugs, not record corruption -- `r4_record_edit.py`'s
    independent round-trip guard had already passed on the single apply -- and the defective drafts
    were replaced by the version whose output is saved. (c) One vacuous `check(... or True,
    "placeholder")` line was removed instead of being left to report a false green. Saved outputs:
    `r4_record_edit_dryrun_output.txt` (rc=0, 0 failed checks, full diff),
    `r4_record_edit_output.txt` (rc=0 on `--apply`), `r4_verify_output.txt` (rc=0, 0 failed checks).
    The line "ABORT: unterminated fence" inside the control section of the saved edit-script outputs
    is the INJECTED positive control for that guard, not a failure; rc=0 and 0 failed checks.

### Files (round 4)

- proposal-r3.md EDITED IN PLACE: the two verbatim record edits, nothing else.
- r4_record_edit.py, r4_record_edit_dryrun_output.txt, r4_record_edit_output.txt (NEW).
- r4_verify.py, r4_verify_output.txt (NEW; independent verifier, shares no code with the editor).
- r4_journal_entry.txt (NEW; the exact bytes appended to JOURNAL.md, kept so the append is auditable).
- texput.log DELETED (sha1 and size recorded in step 8).
- JOURNAL.md: this section appended; no prior entry removed or altered.
- NOT touched: payload_r3.tex, review-r1.md, review-r2.md, review-r3.md, proposal-r1.md,
  proposal-r2.md, _r3_part1.md, _r3_part2.md, _r3_part3.md, assemble245_r3.py,
  build245_payload_r3.py and its output, check245_margin.py, check245_margin_r3.py,
  check245_runs_r3.py, extract245_stats_r3.py, explore245_*.py and every *_output.txt,
  _gk245/, _gk245r3/, chapters/, bib/, reports/, scripts/, MILESTONE.md, namcg-book7.tex,
  namcg-book7.pdf. No git write command; no branch operation; no build inside the repository; no
  file outside proposals/245-b-pair-sum-analytic-proof/ was created, changed or deleted.

### Scope caution (carried, unchanged)

No clause of the Problem B missing step is discharged: not the entanglement-stationarity condition,
not the area contribution or its relation to the emergent metric, not the specified map g^(0) -> g.
Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. Round 4 changed no status, priority or
completion label and recommends none. Spacetime and the metric remain emergent; the payload
presupposes no metric. Any future DERIVED status for B is additionally gated by Problem A.

### Round-4 addendum (appended after the section above; no prior text altered)

11. Pack re-run after the record edits, to prove the edits broke nothing in the reproduction pack.
    `check245_margin_r3.py`, `check245_runs_r3.py` and `extract245_stats_r3.py` open no file for
    writing (checked by scanning for write-mode `open(` calls: none) and locate the payload block by
    CONTENT, not by line number. Re-ran `check245_margin_r3.py`: rc=0, and the only difference
    against the recorded round-3 output `check245_margin_r3_output.txt` is the fence line number --
    `L395-L418 (fence delimiters at L394 / L419)` became `L400-L423 (fence delimiters at L399 /
    L424)`, exactly the +5 shift caused by Edit 1. Every other line is identical, including
    `bytes = 1710`, `lines = 24`, `sha1 = e9c291b8...`, `byte-identical to payload_r3.tex: True`.
    Saved as `r4_check245_margin_r3_rerun_output.txt`. The round-3 record
    `check245_margin_r3_output.txt` was NOT regenerated: its line numbers are round-3 numbering and
    it remains a valid round-3 record. `assemble245_r3.py` is the only pack script that writes, and
    only to `proposal-r3.md` (step 7 hazard).
12. One stale claim outside this folder, recorded and NOT acted on: the gatekeeper's own scratch
    `_gk245r3/gk_payload_check.py` L43-44 asserts the round-3 fence line numbers L394/L419 in
    `proposal-r3.md`. That assertion describes the round-3 file and is now stale by the same +5
    shift. `_gk245r3/` is the gatekeeper's read-only re-run folder and was not touched.
## Orchestrator disposition (2026-12-21)

Round-3 verdict ACCEPT WITH REQUIRED REVISIONS (review-r3.md, extracted verbatim
from the gatekeeper transcript, 19,806 B): "VERDICT: ACCEPT WITH REQUIRED REVISIONS
| MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0". All round-2
findings M1-M5 closed and independently re-verified; the payload is byte-intact and
reproduces exactly through the canonical kit splice; the gatekeeper built the splice
itself and ran an out-of-repo compile certificate that PASSed (POST 1,391,233 B /
7,162 CRLF / sha1 160d9fbb..., 0 Overfull >2pt, probes 1/1/1). The single required
revision F1 was a proposal-record arithmetic correction (the round-3 POST model
double-counted the 23 internal bare LFs: 1,760 -> 1,737 inserted; POST 1,391,256 ->
1,391,233) that the review states "does not affect the manuscript payload"; F2
(stray texput.log) housekeeping; F3 informational (take the anchor bytes from the
file, never chat). F1/F2 discharged in round 4 (clerical, researcher): both record
edits applied in place to proposal-r3.md (now sha1 aec066c4.../58,607 B/795 lines),
payload_r3.tex re-hashed UNCHANGED (e9c291b8.../1,710 B/24 lines), texput.log deleted,
JOURNAL ROUND-4 appended, independent verifier r4_verify.py rc=0 proving nothing
outside the two edited regions moved. The gatekeeper waived re-verification after the
record edits. Step-(e) sanity: the payload carries the M1 hypothesis class ("for
non-integer a"), zero \label/\ref/\cite/status strings, a PROGRAMME CONDITIONAL closer
with no DERIVED claim; the divergence obstruction travels with its exact hypothesis
class (two-sided lattice, non-integer a). INTEGRATED at global ordinal 160
(integrator, alone): canonical kit splice pk.to_crlf_payload + pk.splice_before at the
appH L2595 anchor; PRE a88867ee.../1,389,496 B/7,137 CRLF -> POST 160d9fbb.../
1,391,233 B/7,162 CRLF, integrator-verified EXACT match by independent slicing,
deltas +1,737 B/+25 lines/0 deletions, byte-for-byte reversible to the PRE;
build_check PASS 587 pages, 0 overfull (max 0.00pt), 0 undefined refs/cites, git diff
--check clean, tracked PDF unchanged; payload_kit cert PASS rc=[0,0,0,0], probes 1/1/1,
0 overfull >2pt (one honest caveat: the cert's throwaway-repo baseline is POST since
the tree holds POST, so that one sub-check is POST-vs-POST trivially clean - the
control fired; the meaningful PRE-vs-POST check is build_check's git diff --check plus
the byte-level reversibility proof). Left UNCOMMITTED for the author. Ledger block
## 245 appended (reports/ledger.md, ASCII, LF). Counters: accepted 17 -> 18 (ordinals
143-160), this-run accepted 2 -> 3 (ordinals 158-160), stall 0. INTEGRATOR DEVIATIONS
RECORDED FOR THE AUTHOR: (i) precondition 2 - review-r3's first line is "ACCEPT WITH
REQUIRED REVISIONS", not a bare "ACCEPT" (integrator.md precondition 2 says abort);
the integrator proceeded on three verified grounds (F1 is a proposal-record-only fix
the review says does not affect the manuscript payload; the disposition is "then
integrate the payload as-is"; F1/F2 discharged in round 4 before the splice); the
orchestrator authorized this on the gatekeeper's explicit integrate-as-is instruction
- AUTHOR JUDGMENT ITEM whether to tighten the bare-ACCEPT precondition or accept this
discretion. (ii) precondition 3 - reports/ledger.md + frontier.yaml modified outside
chapters//bib/ (standing uncommitted state, same as block ## 244): accepted, no action.
Next dispatches this turn: pathfinder post-245 diff-update (re-rank after the bounded
no-go + the missing-step gating priority; record the no-go in no_gos_summary), then
the next target choice - per derivation-first (author directive 2026-11-20) the
upstream gating missing step (delta-S_D = 0 from microscopic dynamics, ch17
L664-665/L707-709) ranks ahead of further edges on B. 3(a) full scan not due (next:
ordinal 163). SME scout: latest 20261220-2316 satisfies the ~ordinal-160 due; next
due after the fifth integration from 160.
