## Proposed changes

### Change 1 (the ONLY manuscript change) - M1: the divergence sentence carries its hypothesis class

- **File:** `chapters/appH-microscopic-proofs.tex`.
- **Action:** insert the 24-line paragraph below immediately before the anchor, as one block, then one
  blank line, then the anchor. Nothing existing is removed, replaced or rewritten.
- **Anchor**, occurring exactly once, at line **2595**, byte offset **369975** (re-verified live this
  round): `\paragraph{Which first law is established (conditional; not closure).}`
- **PRE pins** (re-verified live this round, identical to `review-r2.md`): sha1
  `a88867eebc603ea5aae7cb15f3d041946d1433a6`, 1,389,496 bytes, 7,137 CRLF pairs, 0 bare LF.
- **Payload pins (ROUND 3 - VOID the round-2 values):** sha1
  **`e9c291b83adff55d90a2d7d4ea2b26944117719a`**, **1,710** bytes, **24** lines, CR count **0**,
  **no trailing LF**, UTF-8 without BOM. Canonical copy: `payload_r3.tex`.
- **What changed versus round 2:** exactly payload lines 19, 20, 21 (the review's 18-21 window), by
  exactly one insertion of `for non-integer \(a\) ` (22 bytes including its separating space) after
  "not available: ", plus the review's reflow. The other 21 lines are byte-identical. Backslashes
  90 -> 92, delta exactly the 2 carried by the insertion.
- **POST pin model.** The stored block carries no terminator, so the integrator must supply the CRLF
  termination explicitly and preserve exactly one blank line between the item-244 payload's last line
  (L2593, through its blank at L2594) and the new `\paragraph`, and exactly one blank line between the
  payload's last line and the anchor. Under that join the arithmetic is: 1,710 payload bytes + 24 CRLF
  (terminating payload lines 1-24) + 2 (the blank line) = **1,760 bytes inserted**, giving
  **POST = 1,391,256 bytes** and **7,137 + 25 = 7,162 CRLF pairs**. Per `review-r2.md` this is a MODEL
  only: recompute POST **independently by slicing the spliced file**, never by adding payload bytes to
  PRE, because the canonical `replace(anchor, payload+anchor)` join consumes the anchor's preceding blank
  line and the arithmetic depends on where the blank-line join is pinned. Verify CRLF increases by exactly
  the number of inserted lines, that the file is still UTF-8 without BOM, and that no line lost its CR.
- **Optional enrichment: NOT added.** `review-r2.md` L240 marks it not required; the minimal insertion is
  the smallest accurate record. `check245_margin_r3.py` asserts its absence and carries a positive control
  proving that assertion has teeth.
- **Margin - MEASURED, not estimated.** Two scripts scan the block against the pack's 65-character
  budget: `check245_margin_r3.py` (inline-math chunk lengths, macro inventory, ref/eqref/label/cite
  absence) and `check245_runs_r3.py` (per-line longest space-free run, round 2 versus round 3).
  Measured results:

  | payload line | round-2 run | round-3 run | text changed? |
  |---|---|---|---|
  | 18 | 21 | 21 | no |
  | 19 | 16 | 16 | **yes** |
  | 20 | 48 | 48 | **yes** |
  | 21 | 10 | 10 | **yes** |
  | 22 | 13 | 13 | no |

  The block maximum space-free run is **59, at line 6, in BOTH blocks** - line 6 is untouched by the
  insertion. **The reflow changed no line's longest space-free run at all**: lines 19-21 measure
  16 / 48 / 10 in the round-2 block and the identical 16 / 48 / 10 in the round-3 block. The
  48-character run on line 20 is the pre-existing unbreakable token
  `\(K_\nu(x)\sim\tfrac12\Gamma(\nu)(x/2)^{-\nu}\),`, present on line 20 of both blocks; the insertion
  did not create it and did not move any text closer to the margin. No line in either block exceeds
  the 65-character budget. The longest inline math chunk is 55 characters, unchanged.

  **Two estimates in the record are corrected by measurement rather than echoed.** `review-r2.md`
  L238 estimated "the new longest space-free run is 16 characters": that figure is exactly the
  line-19 run and is correct as far as it goes, but the block maximum is 59, unchanged. My own
  first round-3 draft hand-computed 39 / 14 / 10 for the changed lines; that was WRONG and is
  replaced above by the measured 16 / 48 / 10. Both corrections are recorded so the gatekeeper is
  not asked to reconcile a discrepancy that does not exist in the payload.

  **F9 - the compile-level 2pt Overfull scan via `python scripts/build_check.py` and
  `python scripts/payload_kit.py cert` on the spliced file - remains the integrator's obligation**
  and was not attempted here (D5). A length scan is not evidence about TeX's actual line-breaking.

The payload block, byte-exact (24 lines, 1,710 bytes, sha1 `e9c291b83adff55d90a2d7d4ea2b26944117719a`,
no CR, no trailing LF):

```latex
@@PAYLOAD_BLOCK@@
```

**This block replaces nothing.** It is a new insertion before an anchor that already exists. The
round-2 block (sha1 `7bdbaa896ed8da2c6e03e6c34233933f7f4c3592`, 1,688 bytes) is VOID for integration per
`review-r2.md` L208 and is superseded by this one.

### Change 2 - M2: the S2a invariant range (proposal record only)

Two statements in `proposal-r2.md` are corrected. Neither is in the manuscript.

- `proposal-r2.md` L164-165 (prose) reads "absolute residuals 8.0e-66 to 5.7e-63, relative residuals
  <= 5.3e-61". **Corrected to:** "absolute residuals 4.2e-66 to 5.7e-63, relative residuals <= 5.3e-61".
- `proposal-r2.md` L479 (invariants table) reads "term-wise reflection residuals 8.0e-66..5.2e-63
  absolute; REL1 <= 5.3e-61". **Corrected to:** "term-wise reflection residuals 4.2e-66..5.7e-63
  absolute; REL1 <= 5.3e-61".

The lower endpoint `8.0e-66` appears nowhere in `explore245_f_output.txt`; `8.01e-64` is the `m=3` value.
The recorded `resid1` values at `m=1..8` are 5.199e-63, 5.679e-63, 8.010e-64, -6.936e-65, -4.154e-66,
4.748e-66, 1.519e-64, 3.039e-63, so the true range is 4.154e-66 ... 5.679e-63. The relative bound was
already correct (recorded max 5.268e-61) and is unchanged. Round-3 invariants table below carries the
corrected row.

### Change 3 - M3: the S2b bound (proposal record only)

`proposal-r2.md` L166-167 reads "at the dps floor (<= 1.2e-59)". **Corrected to:** "overall maximum
absolute value 2.13e-59 (`a=0.25`, `m=50`); per-row maxima 2.130e-59 / 0.0 / 1.220e-59 at
`a=0.25 / 0.5 / 0.9`; the script's printed invariant `<= 1e-58` at dps=60 holds".

`1.2e-59` is the `a=0.9` row maximum, not the overall maximum, and the `a=0.5` row is exactly 0.0. The
`2.13e-59` value at `m=50` is argument-size precision loss in `sin(99.5 pi)`. Stating both the overall
and the per-row maxima removes any figure that reads as the overall bound without being one.

### Change 4 - M4: the item-244 alignment relabelled as an inference (proposal record + JOURNAL only)

- `proposal-r3.md` (this file, carried forward from `proposal-r2.md` L252-256): the sentence "So the two
  packages AGREE once the convention and x are aligned" is replaced by the Option-1 wording quoted in the
  M4 section above.
- `JOURNAL.md` L44-46: corrected in place inside the existing `[ROUND-2 CORRECTION ...]` block, with the
  original wording preserved and a new `[ROUND-3 CORRECTION, review-r2 finding M4 ...]` bracket added, per
  the round-2 precedent of bracketing rather than deleting. The JOURNAL is a living document; the
  proposal files are auditable records and are not edited in place.

**No manuscript text is affected.** The payload contains no mention of item 244, no ratio, and no
"reproduces" claim.

### Change 5 - M5: `explore245_d.py` relabelled and audited (script only)

`explore245_d.py` edited in place: the `G` header now names the finite window `N=2x+12`, and a 12-line
truncation audit is printed after the `G` block. `G(x, extra=...)` accepts an extra window width. Re-run
under the caps; output recorded byte-fresh as `explore245_d_r3_output.txt`. Every round-2 numerical value
is preserved. The round-2 output file is kept as evidence.

### Files NOT changed

`chapters/`, `bib/`, `reports/`, `MILESTONE.md`, `.claude/`, `scripts/`, `build` files: none. No git write
command was run; no branch operation; no build inside the repository. `review-r1.md`, `review-r2.md`,
`proposal-r1.md`, `proposal-r2.md`, `check245_margin.py`, `check245_margin_output.txt`,
`explore245_d_r2_output.txt`, `explore245_f_output.txt` and `_gk245/` are all untouched (the
gatekeeper's re-runs in `_gk245/` are read-only reference).

**`_r3_part1.md`, `_r3_part2.md`, `_r3_part3.md` are KEPT, not deleted.** They are the assembly SOURCE of
`proposal-r3.md`: `assemble245_r3.py` concatenates them and splices `payload_r3.tex` into the single
at-sign-delimited placeholder token the builder looks for (named in `assemble245_r3.py` as `TOKEN`). Deleting them would make the reproduction pack's `assemble245_r3.py` command
un-runnable, and a reproduction-pack step that cannot be re-run is the defect this package has already
been flagged for twice.

**No sha1 pins are recorded for the part files, deliberately.** `_r3_part3.md` contains this very
paragraph, so any pin written into it is stale the moment it is written - the self-referential-pin
defect. The parts' contract is instead enforced structurally: `assemble245_r3.py` prints each part's
byte count on every run (recorded in `assemble245_r3_output.txt`), asserts the placeholder token occurs
EXACTLY ONCE and alone on its line inside a `latex` fence, and then re-extracts the fence from the
ASSEMBLED file and asserts it is byte-identical to `payload_r3.tex` at the round-3 pin. The parts
therefore cannot drift from the deliverable silently, and the only pin that matters - the payload's -
is pinned in Change 1 and verified by two independent scripts. The parts are assembly scaffolding, not
manuscript text, and carry no claim of their own.

## Verification scripts

All scripts are in `proposals/245-b-pair-sum-analytic-proof/`. Every run below was executed with
`python -I -X utf8` under a hard timeout cap, never backgrounded, never uncapped.

| Script | Status this round | What it checks |
|---|---|---|
| `build245_payload_r3.py` | NEW, run, rc=0, stderr 0 B | Assembles the round-3 payload from `proposal-r2.md` L372-395 with `review-r2.md` L232-235 substituted; verifies the round-2 pin, that the review's before-block is byte-equal to the round-2 lines, that the delta is exactly one insertion, that the optional enrichment is ABSENT, that only lines 19-21 changed, and the backslash-survival delta |
| `payload_r3.tex` | NEW output | The canonical round-3 block, 1,710 B, sha1 `e9c291b83adff55d90a2d7d4ea2b26944117719a`, 24 lines, CR 0, no trailing LF |
| `check245_margin_r3.py` | NEW, run | Byte-exactness of the fenced block in `proposal-r3.md` against `payload_r3.tex` and an independent reassembly; margin scan; **eight positive controls** |
| `check245_runs_r3.py` | NEW, run, rc=0, stderr 0 B | Per-line longest space-free run, round-2 block versus round-3 block; the M1 margin claim made measurable |
| `check245_margin.py` | UNCHANGED, re-run | The round-2 margin scan. Still reproduces `check245_margin_output.txt` byte-identically. **Its pins are VOID for integration** (they pin the round-2 block); it is kept as round-2 evidence, not as the round-3 check |
| `explore245_d.py` | EDITED (M5), re-run rc=0, wall 2 s, stderr 0 B | Continuum density, integer-lattice algebraic tail, corrected Neumann representation, and the NEW truncation audit |
| `explore245_d_r3_output.txt` | NEW output, 3,318 B, sha1 `b8411f8a4a77d7ca581694072709c591b3d604c2` | The M5 record; diff vs round 2 is one header line plus the 12-line audit |
| `explore245_f.py` | UNCHANGED, re-run | The S2 reflection / folding / divergence block; source of the M2 and M3 statistics |
| `explore245_a.py`, `explore245_b.py`, `explore245_e.py` | UNCHANGED since round 2, all re-run rc=0, stderr 0 B | Round-1/2 evidence. Each reproduces the file named in invariant 9 EXACTLY. **Two round-1 output files are SUPERSEDED** and are NOT reproduced by the current scripts - see the note below |
| `extract245_stats_r3.py` | NEW, run, rc=0, stderr 0 B | Re-extracts the M2/M3 statistics by PARSING `explore245_f_output.txt`, so the corrected figures are reproducible without trusting prose |
| `assemble245_r3.py` | NEW, run, rc=0, stderr 0 B | Concatenates `_r3_part1/2/3.md`, splices `payload_r3.tex` at the single placeholder token, re-extracts the fence from the assembled file and asserts the pin; asserts the token occurs exactly once and alone on its line |
| `explore245_c.py` | untouched, NOT in the pack | Superseded round-1 script, already recorded as such in `proposal-r2.md`; its recorded output `explore245_c_output.txt` is EMPTY (0 B). Listed here only so that a 0-byte file in the folder is not mistaken for a failed run |

### Reproduction pack

Run from `proposals/245-b-pair-sum-analytic-proof/`. Each command is capped; none is backgrounded.

```
python -I -X utf8 build245_payload_r3.py > build245_payload_r3_output.txt
python -I -X utf8 check245_margin_r3.py > check245_margin_r3_output.txt
python -I -X utf8 check245_runs_r3.py > check245_runs_r3_output.txt
python -I -X utf8 assemble245_r3.py > assemble245_r3_output.txt
python -I -X utf8 check245_margin.py > check245_margin_rerun.txt
python -I -X utf8 explore245_d.py > explore245_d_r3_rerun.txt
python -I -X utf8 explore245_f.py > explore245_f_rerun.txt
python -I -X utf8 extract245_stats_r3.py > extract245_stats_r3_output.txt
python -I -X utf8 explore245_a.py > explore245_a_rerun.txt
python -I -X utf8 explore245_b.py > explore245_b_rerun.txt
python -I -X utf8 explore245_e.py > explore245_e_rerun.txt
```

**Expected invariant outputs** (the gatekeeper should see exactly these):

1. `build245_payload_r3_output.txt` L2: `bytes = 1688   lines = 24   sha1 = 7bdbaa896ed8da2c6e03e6c34233933f7f4c3592`.
2. Same file L15-16: `bytes = 1710   lines = 24   sha1 = e9c291b83adff55d90a2d7d4ea2b26944117719a` and
   `delta vs round 2 = 22 bytes, line count unchanged`.
3. Same file L24: `occurrences of the enrichment fragment: 0` and L25 `ABSENT, as required.`
4. Same file L28: `payload lines that CHANGED: 19, 20, 21`.
5. Same file L32: `backslashes: round-2 90 -> round-3 92  (delta 2, INSERT carries 2)`.
6. `check245_margin_r3_output.txt`: the fence block sha1 equals `e9c291b83adff55d90a2d7d4ea2b26944117719a`
   and equals `payload_r3.tex`; all eight controls `C1`-`C8` FIRE; margin verdict PASS.
6b. `check245_runs_r3_output.txt`: block maximum run 59 in BOTH blocks (line 6); lines whose run
   changed: NONE; lines whose TEXT changed: [19, 20, 21]; changed-line runs 16 / 48 / 10 with delta +0
   on each; no line over budget in either block; rc=0.
6c. `assemble245_r3_output.txt`: `BYTE-IDENTICAL to payload_r3.tex: True`; payload backslashes 92;
7. `check245_margin.py` re-run diff against `check245_margin_output.txt`: EMPTY (byte-identical), with the
   caveat that the pins it reports are VOID.
8. `explore245_d.py` re-run diff against `explore245_d_r3_output.txt`: EMPTY.
9. Re-run diffs against the NAMED recorded file - each EMPTY:

   | script | recorded file it must reproduce | bytes |
   |---|---|---|
   | `explore245_a.py` | `explore245_a_output.txt` AND `explore245_a_r2_output.txt` (these two are byte-identical to each other) | 6,893 |
   | `explore245_b.py` | `explore245_b_r2_output.txt` ONLY | 2,872 |
   | `explore245_e.py` | `explore245_e_r2_output.txt` ONLY | 389 |
   | `explore245_f.py` | `explore245_f_output.txt` | 8,884 |

   **SUPERSEDED round-1 files - a non-empty diff against these is EXPECTED, not a pack failure.**
   `explore245_b_output.txt` (2,883 B) and `explore245_e_endpoint_proof_output.txt` (389 B) are
   round-1 records. Both scripts were edited during round 2 and neither round-1 file is reproduced
   any more. The `b` edit corrected a mislabelled column header (the old line read
   `(1/2)(1-2a)cos?` and `C(a)/cos(pi a)`; the corrected line reads `C(a)/((1/2)cos(pi a))`, and the
   script carries an in-source comment recording that the old label was wrong by a factor 2). The `e`
   edit added a header line `=== endpoint identities (expected error ~1e-40 = dps floor) ===` and
   dropped a redundant duplicate sub-print; the two files are the same length (389 B) with the same
   numeric content, which is exactly why the difference is easy to miss. Both round-1 files are KEPT
   as evidence and are marked superseded here so that a re-runner who diffs against them does not
   mistake the drift for a broken pack. This was found in round 3 by auditing script/output mtimes
   rather than by a check that had been designed to find it.
10. M2 statistics recomputed from `explore245_f_output.txt` L19-L26: min |resid1| = 4.154e-66,
    max |resid1| = 5.679e-63, max |REL1| = 5.268e-61.
11. M3 statistics recomputed from `explore245_f_output.txt` L29-L31: overall max abs = 2.13e-59
    (`a=0.25`, `m=50`), per-row maxima 2.130e-59 / 0.0 / 1.220e-59.
12. M5 audit (L14-L19 of the r3 output): `dG[24]` = 5.094e-15, 2.004e-15, 6.853e-17, 2.414e-19,
    5.322e-22, 9.597e-25 at x = 3, 5, 8, 12, 16, 20; `tail/|G-1/2|` = 2.99e-11 ... 8.04e-6.
13. `extract245_stats_r3_output.txt`: S2a min |resid1| = 4.154e-66, max |resid1| = 5.679e-63,
    max |REL1| = 5.268e-61; S2b row maxima 2.13e-59 / 0.0 / 1.22e-59, OVERALL max 2.13e-59
    at a=0.25, `<= 1e-58` holds; rc=0.
14. The six pack scripts re-run this round, each `python -I -X utf8` under a hard cap,
    foreground, never backgrounded: **all six rc=0, all six stderr 0 B, all six outputs
    BYTE-IDENTICAL to their recorded files** (table below).

    | script | rc | stderr | wall | new B | recorded B | verdict |
    |---|---|---|---|---|---|---|
    | `explore245_e.py` | 0 | 0 B | 0 s | 389 | 389 | byte-identical to `explore245_e_r2_output.txt` |
    | `explore245_b.py` | 0 | 0 B | 1 s | 2,872 | 2,872 | byte-identical to `explore245_b_r2_output.txt` |
    | `check245_margin.py` | 0 | 0 B | 0 s | 2,137 | 2,137 | byte-identical (pins VOID) |
    | `explore245_a.py` | 0 | 0 B | 23 s | 6,893 | 6,893 | byte-identical to both `a` records |
    | `explore245_d.py` | 0 | 0 B | 2 s | 3,318 | 3,318 | byte-identical to `explore245_d_r3_output.txt` |
    | `explore245_f.py` | 0 | 0 B | 3 s | 8,884 | 8,884 | byte-identical to `explore245_f_output.txt` |

    `check245_margin.py` reproduces its round-2 output byte-identically from the UNCHANGED
    script, which is the point: the pack/script link is intact, and only the PINS it reports
    are VOID for integration. `explore245_d.py` reproduces `explore245_d_r3_output.txt`, not
    the round-2 file, because the script was edited for M5; the round-2 file is kept as
    evidence.

15. Live PRE pins re-verified by direct hash this round: `chapters/appH-microscopic-proofs.tex`
    sha1 `a88867eebc603ea5aae7cb15f3d041946d1433a6`, 1,389,496 B, 7,137 CRLF pairs, 0 bare LF;
    anchor occurs exactly once at byte offset 369975 / line 2595. All five values match
    `review-r2.md`, so the anchor has not drifted since the review.

**Control protocol, and a defect found and fixed in this round's own check script.** The first
draft of `check245_margin_r3.py` had controls C5-C7 *inverted*: each raised on the CORRECT
outcome, so under the protocol "a control fires when its guard catches an injected fault" they
would have reported `DID NOT FIRE` on a healthy block - and, worse, C6 as drafted asserted
`sha1(r3) == OLD_SHA1` inside a helper that was never reachable, i.e. it was dead code posing as
a control. Both defects are fixed by refactoring every assertion in `core_checks` into a named
standalone guard (`guard_bytes`, `guard_identical`, `guard_insertion`, `guard_no_enrichment`,
`guard_backslashes`, `guard_pin`, `guard_source_pin`, `guard_margin`) and having each control
feed that guard a specifically faulty input. The controls now also target ONE guard each instead
of tripping an earlier, unrelated assertion first, so a control firing proves the guard it names
has teeth. C8 was added (one line appended, `guard_identical`). The script exits non-zero unless
the margin verdict is PASS and all eight controls fired, so a vacuous guard fails the run rather
than passing silently. This is the same defect family as the `join-guard-selftest` memory note:
an untested guard is not a guard.

**The backslash-survival guard is self-calibrating.** The first draft of `build245_payload_r3.py` asserted
a hardcoded `nb3 - nb2 == 6`; the actual delta is 2, because the inserted phrase carries exactly one `\`
in `\(` and one in `\)`. The guard now counts the insertion's own backslashes
(`INSERT_BS = INSERT.count(b'\\')`) and asserts against that, so it cannot be satisfied by a wrong
constant. This is the defect class the `payload-escape-eating` memory note warns about; the guard now
fires on it rather than passing vacuously.

## Decisions Taken

**D1-D6 are carried forward from `proposal-r2.md` unchanged** (D1: Option A, continuum-density agreement
recorded as numerical agreement only with no causal clause; D2: no divergence hypothesis-class boundary
clause added to the manuscript - **this is now superseded in part by D8's M1 insertion, see below**; D3:
strengthen rather than soften the F8 wording - **partly superseded by D7**; D4:
`explore245_e_endpoint_proof_output.txt` not edited; D5: no compile attempt; D6: payload inserted as-is
from the review with no paraphrase).

**D7 (NEW, resolves the `RESEARCHER-DECISION` flag from `review-r2.md` M4). Adopt the review's Option 1:
record the item-244 alignment as an explicitly labelled inference, non-load-bearing.** Applied to BOTH
this proposal's carried-forward text AND `JOURNAL.md` L44-46, so the JOURNAL stops asserting what the
proposal denies. The wording is the review's own, quoted in the M4 section above. **Reasons:** (a) the
gatekeeper read `proposals/244-b-empty-cell-spectral-input/review-r1.md` L35 in full and found no
convention and no single `x` named; I re-read it this round and confirm that reading - the `x=3..12` range
belongs to the `a=0.25` rate sentence, and a coefficient ratio is `x`-dependent, so no single `x` is
implied either; (b) `proposal-r2.md` L254-256 already said the record states neither its `x` nor its
rounding and that inferring them would invent provenance, so the "AGREE" sentence contradicted the
package's own hedge; (c) Option 1 preserves the genuine corroboration while refusing to manufacture
provenance, which is what CLAUDE rule 7 forbids; (d) it is non-load-bearing either way, because the
refutation of the `(1/2)cos(pi a)` ansatz is convention-independent (`C(1/2,x) != 0` while
`cos(pi/2)=0`) and the manuscript payload mentions item 244 nowhere. **Alternatives rejected:** Option 2
(drop the reconciliation, keep only the convention-independent refutation) - safe but discards a real
corroboration that costs nothing to keep once labelled; Option 3 (keep "AGREE", mark it conjectured) -
reads as settled while the package's own hedge says it is not, and so reproduces the defect.

**D8 (NEW). Supersede D2's "do not add the hypothesis-class clause to the manuscript" for the one-word
qualifier, on `review-r2.md` M1.** D2 was written against `review-r1.md` L169, which held that adding the
full boundary clause "would not be the smallest accurate record". `review-r2.md` M1 finds something
different: not a boundary clause to be added, but a **hypothesis qualifier that the existing sentence
already implies and that the same paragraph's own endpoint results contradict when read unqualified**. The
review verified by scanning all of `chapters/appH-microscopic-proofs.tex` that this is the first and only
manuscript statement of the obstruction, so no surrounding text supplies the qualifier. The smallest
accurate record is therefore the 22-byte insertion, not the round-2 unqualified sentence and not the
optional enrichment sentence. D2's rejection of the *long* boundary clause stands; D2's rejection of any
qualifier does not. **The exact hypothesis class, which must travel with any quotation of the
obstruction:** the signed two-sided (bilateral) order-lattice sum
`sum_{j in Z} e^{-x} I_{a+2j}(x)` diverges for a non-integer shift `a in (0,1)`, because the reflected
orders bring in `K_nu(x) ~ (1/2) Gamma(nu) (x/2)^{-nu}`, which grows with the order at fixed `x`. It does
NOT obstruct (a) the one-sided sum `sum_{j>=0} e^{-x} I_{a+2j}(x)`, whose terms decay super-exponentially
once `2j >> x`; nor (b) integer shifts, where `sin(nu pi) = 0`, the reflection correction vanishes,
`I_{-nu} = I_nu`, and the two-sided sum collapses to the cosh/sinh identities - which is exactly why the
endpoints `a=0,1` are exactly evaluable while the two-sided route is unavailable for interior `a`.

**D9 (NEW). Correct the review's own byte count rather than echo it.** `review-r2.md` L238 calls the
insertion "21-character"; the quoted string including its separating space is 22 bytes and the measured
byte delta is +22. The phrase alone is 21. Recorded here so the integrator's POST arithmetic uses 22 and
1,760 (Change 1), and so the gatekeeper is not asked to reconcile a discrepancy that does not exist in
the payload.

**D9b (NEW). Replace every estimated margin figure with a measured one.** Two figures in the
record are estimates and both are corrected here by measurement (`check245_runs_r3.py`).
(i) `review-r2.md` L238's "16 characters" is exactly the line-19 run and is correct as far as it
goes, but the block maximum is 59 at line 6 and is unchanged. (ii) My own first round-3 draft
hand-computed 39 / 14 / 10 for the three changed lines; the measured values are **16 / 48 / 10**,
each with delta +0 against the round-2 block, because the reflow did not move any token. The
48-character run is the pre-existing `K_\nu` token on line 20 of both blocks. **Alternative
rejected:** carrying the estimates forward and letting the integrator reconcile them - a margin
claim is exactly the kind of figure that must be reproducible, and an estimate presented as a
measurement is the defect the reproduction pack exists to prevent.

**D10 (NEW). Resolve M5 with a numerical window-refinement audit rather than an analytic tail bound.**
The dispatch forbids new proof content in a clerical round. An analytic bound on the `nu > N` tail of `G`
would be one. The numerical audit is the same method the pack already uses for `B` (`dB = B(2T)-B(T)`) and
answers the reviewer's actual concern - that the finite window might be creating the "no algebraic tail"
reading. It does not: the discarded tail is 5-11 orders below the measured `|G-1/2|` at every `x`. The
audit is tier-marked numerical and claims nothing more. **Alternative rejected:** deriving an analytic
tail bound - out of scope for a correction round, and it would introduce new mathematics into a round
whose entire verdict is that the mathematics is sound.

**D11 (NEW). Write a NEW check script rather than re-pointing `check245_margin.py`.** Re-pointing the
round-2 script at the round-3 block would make `check245_margin_output.txt` non-reproducible from the
shipped script - the pack/script mismatch family already flagged twice in this item's history. The old
script and its output stay live as round-2 evidence with their pins declared VOID; the new
`check245_margin_r3.py` carries the round-3 check and eight positive controls.

## Milestone assessment

**Routine. No `MILESTONE.md` trigger applies.** Round 3 introduces no new derivation, closes no critical
step, derives no clause of the Chapter 17 criterion or of the ledger's missing step, rules out no class
the manuscript currently keeps open, and changes no status, priority or completion label. It is a
clerical correction of a bounded conditional record: one 22-byte hypothesis qualifier, four record
corrections, one script relabel. This agrees with `review-r2.md` L214, which found no trigger fires
against the round-2 package either, and with L24-25's classification of the item as a bounded conditional
record with a sharper scope.

## Status-label recommendation

**None.** The critical-path list re-derived from the live sources this round (Chapter 17 and the
problem-ledger appendix) is A, B, C, D(D1), E, F, G, N - all OPEN / CRITICAL PATH / PROGRAMME
CONDITIONAL - with H, I, J OPEN / OPTIONAL. Round 3 affects no label. Problem B stays
**OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL**. The naming drift "Problem D1" (ch17 L653) versus
"Problem D: local Lorentz" (appH L3614, `sec:status-D`) is pre-existing manuscript drift, reported to the
author, not touched.

## Author decision needed

**None.** The `RESEARCHER-DECISION` flag from `review-r2.md` M4 is resolved by D7 in favour of the
NAMCG infrared derivation: the corroboration is kept, correctly labelled, and the convention-independent
refutation - which is what the manuscript actually carries - is untouched.

## Remaining open step

**Unchanged from round 2, and not advanced by this round.** To close the original target - an analytic
proof of the pair-sum lemma `S(a,x)=1/2+O(e^{-2x})` uniformly for `a in (0,1)` as `x -> infinity` - the
following is still required, in increasing order of difficulty:

1. **Analytic control of the interior-`a` coefficient.** The obstruction is now sharp about where the
   difficulty sits: the endpoint lattices are exactly summable, the continuum density is exactly 1/2 at
   leading order, and the interior case differs from both by `O(e^{-2x})` with a coefficient that is
   neither `1/2` nor `cos(pi a)/2` and that drifts with `x`. Deriving that coefficient - or proving no
   closed form exists - is the direct upstream step.
2. **A convergent two-sided representation.** The divergence is entirely attributable to the
   `(2/pi) sin(nu pi) K_nu` term. A summation method or regularisation under which the `K_nu` part cancels
   or is absorbed would open the folding route this package shows is unavailable naively. Scoped: it must
   not smuggle in a non-emergent bilateral lattice.
3. **The `1/x`-type correction to the local rate**, which converges to 2 from above.
4. **Whether the drift is `x`-dependence or lattice-`a` dependence** - lowest priority, it risks
   reframing rather than deriving.

Even with all four, the Problem B missing step additionally requires the entanglement-stationarity
condition `delta S_D=0` for allowed fixed-volume variations, the area contribution and its relation to the
*emergent* metric without presupposing it, and a specified map `g^{(0)} -> g`. None is touched here. Per
ch17 L671-676 any future DERIVED status for B is additionally gated by Problem A.

## Special instructions for the gatekeeper

**Scope of this round.** Round 3 is clerical. The mathematics was confirmed sound in round 2 and this
round reopens none of it. Do not treat the absence of new derivations as a defect.

**What must NOT be asserted.** (i) That Problem B is closed, advanced or partially discharged - it is not;
no clause of the missing step is derived. (ii) That the divergence obstruction rules out a class the
manuscript keeps open - it does not, and the M1 insertion narrows the statement rather than extending it.
(iii) That the item-244 alignment is a recorded fact - it is a labelled inference (D7). (iv) That the M5
audit is a proof - it is numerical. (v) That the margin scan substitutes for the compile-level 2pt Overfull
scan (F9), which is the integrator's.

**What to re-check.** (1) The M1 insertion is byte-exactly the review's corrected snippet: verify
`payload_r3.tex` lines 18-21 against `review-r2.md` L232-235 and the new sha1/bytes/line-count. (2) That
the optional enrichment is absent (control C4 proves the assertion fires). (3) That only payload lines
19-21 changed. (4) That the backslash delta is 2 and self-calibrating, not a hardcoded constant. (5) The
M2 and M3 statistics against `explore245_f_output.txt` L19-26 and L29-31 - I extracted them mechanically
this round, not by copying the review. (6) That the M4 wording is the review's Option 1 and is applied to
both this proposal and `JOURNAL.md`. (7) The eight positive controls `C1`-`C8` in `check245_margin_r3.py` all fire.
(8) That no file outside the proposal folder was changed. (9) **When re-running the pack, diff against
the file invariant 9 NAMES, not against the nearest same-named file.** Two round-1 records
(`explore245_b_output.txt`, `explore245_e_endpoint_proof_output.txt`) are superseded by round-2
script edits and a non-empty diff against them is expected; the `e` pair is the same length (389 B)
with the same numbers, so the drift is easy to miss. I found this in round 3 by auditing script/output
mtimes, not by a check designed to find it, and it is recorded in the verification section rather
than left for a re-runner to rediscover.

**Two corrections to the review itself, flagged rather than silently absorbed** (neither is a payload
defect): the "21-character" label (D9, measured +22 bytes), and the margin estimate of "16 characters"
for the new longest space-free run (16 is exactly the line-19 run and is correct as far as it goes; the
block maximum is 59 at line 6, unchanged, and the changed lines measure 16 / 48 / 10 with delta +0 on
each - see `check245_runs_r3_output.txt`). Both are recorded so the gatekeeper is not asked to reconcile
a discrepancy that does not exist. **One correction to my own first round-3 draft**, same category: it
hand-computed 39 / 14 / 10 for the changed lines, which was wrong; the measured values are 16 / 48 / 10
and the draft is corrected before submission rather than after review.

**Carried discrepancy, not a proposal defect.** "Problem D1" (ch17 L653) versus "Problem D: local Lorentz"
(appH L3614) is pre-existing manuscript naming drift, independently confirmed by `review-r2.md`. Reported
to the author; not touched.