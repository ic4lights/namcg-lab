#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
fix_patch_proposal_328_r3.py - one-shot, self-asserting correction pass on the
proposal builder patch_proposal_328_r3.py, applied BEFORE that builder was ever
run.  Recorded here because it changes a build script; pre- and post-fix sha256
are printed and are also recorded in proposal-r3.md.

Four classes of correction, each applied with an exactly-once assertion so a
silent miss is impossible:

1. Dash-normalised boundary matching.  proposal-r2.md mixes ASCII hyphens with
   en/em dashes: ranges occur both as "L10029-10035" and with an en dash, and
   D3/D9 use em dashes.  The builder's boundary assertions compared raw
   substrings, so they would have aborted on typography rather than on drift.
   `build()` now normalises en/em dashes to "-" on BOTH sides before comparing,
   and the two `.replace(...)` hacks on the D3/D9 strings are removed.
2. Four edit ranges the first draft of the builder omitted: the findings heading
   (L108), the whole "## Verification scripts" section (L615-736, the largest
   single change of the round), Decision D6's closing sentence (L796-797) and the
   ranked-avenues lead-in (L922-925).
3. Three wording corrections: re-check item 8 and Decision D10 must name r2's
   re-check item 6 (which becomes item 7 in r3) rather than "item 7 above";
   Decision D15 must also cover the proposal builder itself, which cannot be
   pinned inside the file it generates.
4. The inherited-string disclosure: D7's printed summary still ends with the
   round-2 gloss that F9 retracts.  It is NOT edited - the audit's
   TEXT-subsequence is what makes "r3 is a superset of r2, nothing edited"
   checkable - and the builder's Verification section now says so explicitly.

Run:
    python -I -B fix_patch_proposal_328_r3.py
Re-running aborts: the builder is pinned by hash once fixed, and a second pass
would find none of its exactly-once anchors.
"""

import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(HERE, "patch_proposal_328_r3.py")

PRE_SHA = "64e239ff7940a0c0"
PRE_BYTES = 47743

NEW_EDITS = '''
E_HEADING = (
    "r1-r2-findings-heading", 108, 108,
    "### Findings from review-r1 and where each is addressed",
    "### Findings from review-r1 and where each is addressed",
    "### Findings from review-r1 and review-r2, and where each is addressed",
)

E_D6APP = (
    "decision-D6-append", 796, 797,
    "F4 change (the review recommends teeth, and the discriminating instance is",
    "and exact).",
    """F4 change (the review recommends teeth, and the discriminating instance is
cheap and exact). Round 3 repeats the same choice: `verify_328_r3.py` comes from
an anchored builder, and `audit_superset_328_r3.py` plus
`rebuild_check_328_r3.py` make "r3 is a superset of r2, nothing edited" a
machine-checkable claim rather than an assertion.""",
)

E_AVENUES = (
    "ranked-avenues-lead-in", 922, 925,
    "named missing step rank first. This round adopts",
    "until the object is fixed.",
    """named missing step rank first. Round 2 adopted review-r1's re-ranking, which
places the (D-1)/(D-2) resolution above the covariance-side route; I concur,
because the conflation is the load-bearing defect this package exposed and avenue
2 cannot mean anything until the object is fixed. Review-r2 proposes no
re-ranking - its verdict is `ACCEPT WITH REQUIRED REVISIONS` on three
corrections, none of which adds or removes an avenue - and round 3 adds none:
avenue 1 stays first and avenue 3 stays the construction route. The (D-1)/(D-2)
contrast that the Proposed-changes disposition asks the record to carry is a
**lead** for avenue 1, not a result. The F9 correction (D8) closes no avenue: it
characterizes one operator class inside the reduction lemma and supplies no corpus
data.""",
)

E_VERIFY = (
    "verification-scripts", 615, 736,
    "## Verification scripts",
    "| `output_patch_selftest_328_r2.txt` | 321 | `c2bb7524dc748503` | **r2** captured builder self-test |",
    """## Verification scripts

All under `proposals/328-a-induced-density-symmetry-from-corpus/`. Deterministic,
no RNG, run as `python -I -B` (isolated mode, no bytecode), exit nonzero on any
failure. Round 3 **adds files and edits none**: `proposal-r1.md`, `review-r1.md`,
`proposal-r2.md`, `review-r2.md`, `verify_328_r1.py`, `verify_328_r2.py`,
`patch_verify_328_r1.py`, `patch_add_a16_328_r1.py`,
`patch_proposal_a16_328_r1.py`, `patch_add_pin_328_r1.py`,
`audit_superset_328_r2.py`, `rebuild_check_328_r2.py` and every r1/r2 captured
output are byte-identical to their pins; the re-hash is a recorded measurement in
`output_pins_328_r3.txt` (21 baseline pins, reported `PIN-OK` or `PIN-FAIL`), not
an assertion.

### `verify_328_r3.py` - 46 checks, 0 failures; self-test 11 perturbations, 0 dead controls

A strict superset of the round-2 pack (40 checks): `A1`-`A19` and parts **B**,
**C**, **D0**-**D7**, **E** are copied byte-for-byte, and six checks are added.

| Part | Checks | Content |
|---|---|---|
| **A** (24) | A1-A24 | Corpus pins and anchors (**A1**-**A19**, unchanged) plus five round-3 checks. **A20** every restored LF-convention ledger citation sits on its cited line (12 needles, L9976-L10064) and no further `## ` heading occurs inside L9989-L10064, so the 327 record runs L9988-L10064 with the heading at L9988. **A21** the bare-CR artifact is real and located: exactly 4 CR bytes at offsets 239278 / 487516 / 684912 / 732712, 0 CRLF pairs, 10,068 universal-newline lines = 10,064 LF lines + 4, every CR before the byte offset at which LF line 2523 starts, and the ordinal sentence itself sits at LF L9987 where a universal-newline reader says L9991. **A22** the rule is recorded in the two sources that record it: 327 `review-r4.md` L26 and `frontier.yaml` L142 (`post337_bookkeeping`), the latter citing L9987. **A23** the F10 attribution: the phrase begins at 327 `proposal-r4.md` L556 and wraps to L557, and "symmetric induced density" occurs 0 times in 327 `review-r4.md` and 0 times in the ledger N1 text L10025-L10031. **A24** citation hygiene of `proposal-r3.md` itself: every restored LF citation present, and no stale +4 number outside a retraction/artifact paragraph |
| **B** (6) | B1-B5 | The divergence identity - unchanged from r1 |
| **C** (3) | C1-C3 | The reality chain - unchanged from r1 |
| **D** (10) | D0-D8 | The trichotomy and its r2 teeth (**D0**-**D7**, unchanged) plus **D8**, the F9 characterization: the entrywise identity `[T,diag(rho)]_ij = T_ij(rho_j - rho_i)` verified symbolically for a general symmetric `T` and a general `diag(rho)`; a symmetric **non-diagonal** block on D7's own equal-`rho` index set `{0,2,4}` commuting exactly (unweighted residual 0, weighted residual 0) and therefore symmetric for both products while **not** a multiplication operator; the off-default repeated-`rho` control `diag(2,5,2,1,7,2)` with the block on `{0,2,5}` (weighted residual 0); and the distinct-`rho` control `diag(1,2,3,4,5,6)`, where an off-diagonal symmetric candidate has commutator entry `7/3 = T_01(rho_1 - rho_0)` while a multiplication operator commutes |
| **E** (3) | E1-E3 | The two densities - unchanged from r1 |

Part A carries 24 checks (19 inherited + 5 new) and Part D carries 10 (9
inherited + 1 new), with B, C and E unchanged at 6, 3 and 3: 24 + 6 + 3 + 10 + 3
= 46. Perturbations are `S1`-`S11`; `S8`-`S11` are new and give **D8**, **A20**,
**A21** and **A24** teeth respectively.

**One inherited string is superseded and is deliberately NOT edited.** `D7`'s
printed summary still ends with the round-2 gloss "only a multiplication operator
is symmetric for both", which is the false part of F9. `D7`'s *residuals* - the
part the check actually verifies - are correct and unchanged; only that trailing
gloss is wrong, and `D8` states the correction explicitly in its own output ("the
round-2 'i.e. ... the multiplication operators themselves' equivalence is false
for repeated rho"). The r2 code is preserved byte-for-byte by design, because the
audit's TEXT-subsequence assertion is what makes "r3 is a superset of r2, nothing
edited" machine-checkable; editing one inherited line would require declaring an
exception and would weaken that assertion. The gloss is therefore recorded here as
superseded rather than silently rewritten, and re-check item 10 below asks the
gatekeeper to read the two outputs together.

### `patch_verify_328_r3.py` - one-shot builder, already applied

Reads `verify_328_r2.py`, applies nine anchored insertions, writes
`verify_328_r3.py`, and never touches the source. Post-build guards are
fail-closed: no CR byte; the inserted regex literal and the LF needles survive
byte-for-byte (backslash- and escape-survival guards); the result compiles; each
new check name appears exactly once; each new helper is used at least twice; and
five inherited markers (`check("A19"`, `check("D7"`, `expect_fire("S7 `, the
`verify_328_r1.py` pin, `verify_328_r3.py`) survive. Its `--selftest` injects four
defects and asserts each is caught: **4 positive controls, 0 dead**. Re-running
the build aborts by design (exit 1).

**One defect in my own first build attempt, recorded.** The first version of that
guard required the literal string `verify_328_r2.py` to survive in the built file.
It did not, and the guard fired: all three occurrences of that string in the r2
source sit in the module docstring and the Run block, which the r3 edits
legitimately replace. The guard was wrong, not the build. It was replaced by the
five-marker loop above. Pre-fix `patch_verify_328_r3.py` was `005c22f1c15872e1` /
31,650 B; post-fix it is `a950e08a4ca0783b` / 31,757 B. The shipped
`verify_328_r3.py` is post-fix, and `rebuild_check_328_r3.py` reproduces it from
the post-fix builder.

### `audit_superset_328_r3.py` - 7 assertions, 0 failures; self-test 7 controls, 0 dead

Proves round 3 added checks and deleted or edited nothing:

1. **PIN** (x2) - `verify_328_r1.py` still hashes `d80a93f075270ab5` / 26,021 B
   and `verify_328_r2.py` still hashes `34b4a8889917cc92` / 36,706 B.
2. **RUN** - both packs executed as subprocesses; every r2 check appears in r3
   with the same status; the added set is exactly `[A20, A21, A22, A23, A24, D8]`;
   counts 40 and 46.
3. **TEXT** - all 694 r2 code lines (everything after the module docstring) occur
   in r3's 1,039 code lines in order: insertions only.

Its self-test proves the detectors are not vacuous: a dropped check, a status
flip, a wrong extra set, a non-subsequence, and (positively) that the subsequence
detector accepts a true subsequence, that the pin detector fires on a wrong hash
and on a wrong size, and that it accepts the true r2 pin. **7 controls, 0 dead.**

### `patch_proposal_328_r3.py` - one-shot proposal builder, already applied

Reads `proposal-r2.md`, replaces 30 recorded **line ranges** with round-3 text and
writes `proposal-r3.md`; every r2 line outside a replaced range is copied
byte-for-byte. Each range carries a boundary assertion - its first line must start
with a recorded prefix and its last line must end with a recorded suffix, matched
after normalising en/em dashes to ASCII hyphens so that typography cannot
masquerade as drift - the ranges must be disjoint, and they are applied bottom-up
so earlier line numbers stay valid. Any drift in the r2 numbering therefore
aborts the build instead of silently corrupting the proposal. Post-build guards:
no CR byte; the thirteen `## ` sections present exactly once; the round-3 title
present and the round-2 title absent; every restored LF citation present and no
stale +4 number outside a retraction/artifact paragraph; no placeholder text; and
the round-3 markers (`F8`, `F9`, `F10`, `D8`, `A20`-`A24`, `D15`, `46 checks`)
present. `--selftest` injects four defects - a drifted source line, an
overlapping range, a mangled citation and a deleted section heading - and asserts
each is caught: **4 positive controls, 0 dead**.

The builder itself was corrected once before it was ever run, by
`fix_patch_proposal_328_r3.py`: dash-normalised boundary matching (r2 mixes ASCII
hyphens and en/em dashes), four edit ranges the first draft omitted (the findings
heading L108, the whole Verification-scripts section L615-736, Decision D6's
closing sentence L796-797 and the ranked-avenues lead-in L922-925), and three
wording corrections. Pre-fix `64e239ff7940a0c0` / 47,743 B; the post-fix hash is
recorded in `output_pins_328_r3.txt`.

### `rebuild_check_328_r3.py` - reproducibility of BOTH one-shot builds

Imports both builders as modules, re-runs `build()` and `post_guards()` **in
memory** on the pinned sources, and compares byte-for-byte with the shipped
`verify_328_r3.py` (rebuilt from `verify_328_r2.py`) and `proposal-r3.md`
(rebuilt from `proposal-r2.md`). It also detects any hand edit made to either
target after its build.

### `manifest_328_r3.py` - folder manifest

Writes `output_pins_328_r3.txt`: the size and sha256 (16) of every file in this
folder, with the 21 r1/r2 baseline pins re-checked and reported. Run last, after
every other script has been captured.

### Reproduction pack

```
cd C:/Users/redgi/Projects/namcg-lab@gpu
P=proposals/328-a-induced-density-symmetry-from-corpus

python -I -B $P/verify_328_r3.py                     # 46 checks, 0 failures
python -I -B $P/verify_328_r3.py --selftest          # 11 perturbations, 0 dead
python -I -B $P/audit_superset_328_r3.py             # 7 assertions, 0 failures
python -I -B $P/audit_superset_328_r3.py --selftest  # 7 controls, 0 dead
python -I -B $P/rebuild_check_328_r3.py              # IDENTICAL, 0 failures
python -I -B $P/patch_verify_328_r3.py --selftest    # 4 positive controls, 0 dead
python -I -B $P/patch_verify_328_r3.py               # ABORTS by design, exit 1
python -I -B $P/patch_proposal_328_r3.py --selftest  # 4 positive controls, 0 dead
python -I -B $P/patch_proposal_328_r3.py             # ABORTS by design, exit 1
python -I -B $P/verify_328_r2.py                     # r2 baseline still green
python -I -B $P/verify_328_r1.py                     # r1 baseline still green
python -I -B $P/manifest_328_r3.py                   # LAST; writes the pin manifest
```

Expected invariant outputs. Exit 0 for every command except the two builder
re-runs, which exit 1 by design. The exact captured lines are in the output files
named at the end of this section; the invariants below are what must hold.

| Command | Expected invariant |
|---|---|
| `verify_328_r3.py` | last line `--- summary: 46 checks, 0 failures ---`. The six new checks pass under the names `A20`, `A21`, `A22`, `A23`, `A24`, `D8`, with: A20 - 12 cited lines, mismatches none, block tail ok = True; A21 - 4 bare CRs at [239278, 487516, 684912, 732712], 0 CRLF pairs, 10068 = 10064 + 4, shift 4; A22 - both L26 and L142 carry the rule and L142 cites L9987; A23 - the phrase begins at L556, wraps = True, 0 occurrences in 327 `review-r4.md` and 0 in the N1 text; A24 - restored LF citations present = 11/11, stale outside a retraction paragraph = 0; D8 - the identity holds symbolically = True and the equal-`rho` block has both residuals 0. The inherited `A17`, `A19` and `D7` lines are unchanged from their r2 text |
| `verify_328_r3.py --selftest` | baseline `--- summary: 46 checks, 0 failures ---`; eleven `FIRED` lines named `S1` through `S11` (`S8` block on an unequal-`rho` index set, `S9` citations under `splitlines()` numbering, `S10` bare-CR artifact removed, `S11` stale +4 citation outside a retraction paragraph); last line `--- selftest summary: 11 perturbations, 0 dead controls ---` |
| `audit_superset_328_r3.py` | `PASS PIN-r1`, `PASS PIN-r2`, `PASS RUN-exit`, `PASS RUN-superset`, `PASS RUN-extra`, `PASS RUN-count`, `PASS TEXT-subsequence`; last line `--- audit summary: 7 assertions, 0 failures ---` |
| `audit_superset_328_r3.py --selftest` | seven `FIRED` lines named `T1` through `T7`; `--- audit selftest: 7 controls, 0 dead ---` |
| `rebuild_check_328_r3.py` | `PASS GUARDS-verify`, `PASS REBUILD-verify`, `PASS ONDISK-verify`, both `223a15d08ce392d5 / 56103 B`; `PASS GUARDS-proposal`, `PASS REBUILD-proposal`, `PASS ONDISK-proposal`, both with the `proposal-r3.md` hash; `--- rebuild check: IDENTICAL, 0 failures ---` |
| `patch_verify_328_r3.py --selftest` | four `FIRED` lines named `C1` through `C4`; `--- builder selftest: 4 positive controls, 0 dead ---` |
| `patch_verify_328_r3.py` | `BUILD-FAIL: verify_328_r3.py already exists; the builder is one-shot`, exit 1 |
| `patch_proposal_328_r3.py --selftest` | four `FIRED` lines named `P1` through `P4`; `--- proposal builder selftest: 4 positive controls, 0 dead ---` |
| `patch_proposal_328_r3.py` | `BUILD-FAIL: proposal-r3.md already exists; the builder is one-shot`, exit 1 |
| `verify_328_r2.py` | last line `--- summary: 40 checks, 0 failures ---` (the round-2 baseline, unchanged) |
| `verify_328_r1.py` | last line `--- summary: 34 checks, 0 failures ---` (the round-1 baseline, unchanged) |
| `manifest_328_r3.py` | `r1/r2 baseline pins checked: 21, failures: 0`; every r1/r2 file listed `PIN-OK` |

Captured outputs are in `output_verify_328_r3.txt`,
`output_selftest_328_r3.txt`, `output_audit_superset_328_r3.txt`,
`output_audit_selftest_328_r3.txt`, `output_rebuild_check_328_r3.txt`,
`output_patch_selftest_328_r3.txt` and
`output_patch_proposal_selftest_328_r3.txt`; the folder manifest carrying every
file's size and sha256, including this proposal's own, is
`output_pins_328_r3.txt`.

**Tool output is a check, not a proof.** The reasoning for every identity is in
"Research and reasoning" sections 2-5; the scripts confirm the algebra on the
stated models and on generic symbolic / concrete-point / exact-rational
instances.

### File pins for this round

| file | bytes | sha256 (16) | note |
|---|---|---|---|
| `proposal-r1.md` | 51,564 | `999e354d633d5792` | round 1, preserved byte-identical |
| `review-r1.md` | 27,668 | `08829941c88136f1` | round-1 review; its F6 citation corrections are retracted here |
| `proposal-r2.md` | 71,014 | `d483ba18ce6e781c` | round 2, preserved byte-identical |
| `review-r2.md` | 31,438 | `a1c2559d79971470` | gatekeeper review addressed by this round |
| `verify_328_r1.py` | 26,021 | `d80a93f075270ab5` | round-1 pack, untouched (pinned by **A17**) |
| `patch_verify_328_r1.py` | 2,672 | `8a3eb5caab58087d` | r1 one-shot build step, already applied |
| `patch_add_a16_328_r1.py` | 1,868 | `69073ccfd0411f43` | r1 one-shot build step, already applied |
| `patch_proposal_a16_328_r1.py` | 6,425 | `95bc55bf90b7ae54` | r1 one-shot build step, already applied |
| `patch_add_pin_328_r1.py` | 1,285 | `3724222b3fdcabb4` | r1 one-shot build step, already applied |
| `output_verify_328_r1.txt` | 3,474 | `419128a47d7e33e7` | r1 captured baseline |
| `output_selftest_328_r1.txt` | 3,720 | `7cd7b243801bb45e` | r1 captured self-test |
| `verify_328_r2.py` | 36,706 | `34b4a8889917cc92` | round-2 pack, untouched (pinned by the r3 audit) |
| `patch_verify_328_r2.py` | 19,027 | `a308796ce82b8b21` | r2 one-shot builder, already applied |
| `audit_superset_328_r2.py` | 7,010 | `d55476094efb2822` | r2 superset audit |
| `rebuild_check_328_r2.py` | 2,235 | `be0c5fd45d87fa5d` | r2 in-memory rebuild reproducibility |
| `output_verify_328_r2.txt` | 5,004 | `d08bf1f3036372f5` | r2 captured pack output |
| `output_selftest_328_r2.txt` | 5,364 | `4fc42f39f5154c27` | r2 captured self-test output |
| `output_audit_superset_328_r2.txt` | 801 | `9f541c1a8ea8d42e` | r2 captured audit output |
| `output_audit_selftest_328_r2.txt` | 236 | `fa4f2e3e4f0f34e1` | r2 captured audit self-test |
| `output_rebuild_check_328_r2.txt` | 332 | `b5e2be5fe44620cf` | r2 captured rebuild output |
| `output_patch_selftest_328_r2.txt` | 321 | `c2bb7524dc748503` | r2 captured builder self-test |
| `patch_verify_328_r3.py` | 31,757 | `a950e08a4ca0783b` | **r3** one-shot builder, already applied (post-fix; pre-fix `005c22f1c15872e1` / 31,650 B) |
| `verify_328_r3.py` | 56,103 | `223a15d08ce392d5` | **r3** pack: 46 checks, 0 failures |
| `audit_superset_328_r3.py` | 8,557 | `77fbb17db9f114f6` | **r3** superset audit |
| `rebuild_check_328_r3.py` | 3,154 | `8b9d6a7ab818c6ab` | **r3** in-memory rebuild reproducibility, both builds |
| `manifest_328_r3.py` | 4,074 | `7bfec3127fa83cc0` | **r3** folder manifest |
| `fix_patch_proposal_328_r3.py` | see manifest | see manifest | **r3** pre-run correction pass on the proposal builder, already applied |
| `patch_proposal_328_r3.py` | see manifest | see manifest | **r3** one-shot proposal builder; it cannot be pinned inside the file it generates |
| `proposal-r3.md` | see manifest | see manifest | **this file**; its size and sha256 are in `output_pins_328_r3.txt` |
| `output_*_328_r3.txt` | see manifest | see manifest | **r3** captured outputs, all hashed in the manifest |

Every "see manifest" row is a file whose hash cannot be recorded inside this
proposal without ceasing to be the file it claims to be (Decision D15).
`output_pins_328_r3.txt` is generated last, and `rebuild_check_328_r3.py`
re-checks only the two build targets, so if this proposal is edited after the
manifest is written the manifest must be regenerated and `verify_328_r3.py`
re-run to prove **A24** still passes on the edited text."""
)
'''

REPLACEMENTS = [
    # 1. dash-normalised boundary matching inside build()
    ('''def build(src, edits=None):
    """Replace the recorded ranges in src; raise BuildError on any drift."""''',
     '''def ndash(s):
    """Normalise en/em dashes to ASCII hyphens.  proposal-r2.md mixes the two -
    ranges occur both with an ASCII hyphen and with an en dash, and D3/D9 use em
    dashes - so the boundary assertions must not read typography as drift."""
    return s.replace("\\u2013", "-").replace("\\u2014", "-")


def build(src, edits=None):
    """Replace the recorded ranges in src; raise BuildError on any drift."""'''),

    ('''        if not seg[0].startswith(fp):''',
     '''        if not ndash(seg[0]).startswith(ndash(fp)):'''),
    ('''        if not seg[-1].endswith(lp):''',
     '''        if not ndash(seg[-1]).endswith(ndash(lp)):'''),

    # remove the dash-replacement hacks on the D3 / D9 strings
    ('''    "**D3 - Flag the (H1) misattribution; do not adopt it.**".replace("-", "\\u2014"),''',
     '''    "**D3 - Flag the (H1) misattribution; do not adopt it.**",'''),
    ('''author decision, and it changes no status label.""".replace(" - Flag", " - Flag"),''',
     '''author decision, and it changes no status label.""",'''),
    ('''    "**D9 - Confirm disposition (b) without presuming integration.**".replace("-", "\\u2014"),''',
     '''    "**D9 - Confirm disposition (b) without presuming integration.**",'''),
    ('''proposal is final. *Rejected:* a self-hash row (arithmetically impossible).""".replace(" - ", " - "),''',
     '''proposal is final. *Rejected:* a self-hash row (arithmetically impossible).""",'''),

    # 3a. re-check item 8: name r2's item 6, not "item 7 above"
    ('''   the five locations review-r2's list did not name (the r1-findings F6 row, the
   Source-reading range, the Proposed-changes disposition, Decision D3, and
   re-check item 7 above). Confirm that no stale +4 number survives outside a''',
     '''   the five locations review-r2's list did not name (the r1-findings F6 row, the
   Source-reading range, the Proposed-changes disposition, Decision D3, and r2's
   re-check item 6, which is item 7 above). Confirm that no stale +4 number
   survives outside a'''),

    # 3b. Decision D10: same clarification
    ('''and review-r2's list names twelve locations; five more carry the same artifact
(the r1-findings F6 row, the Source-reading read range, the Proposed-changes
disposition sentence, Decision D3, and re-check item 6). Fixing only the listed''',
     '''and review-r2's list names twelve locations; five more carry the same artifact
(the r1-findings F6 row, the Source-reading read range, the Proposed-changes
disposition sentence, Decision D3, and r2's re-check item 6). Fixing only the
listed'''),

    # 3c. Decision D15: cover the proposal builder and the outputs too
    ('''**D15 - `proposal-r3.md` cannot pin its own hash; the folder manifest carries it.**
(r3 decision.) The pin table lists every file with its size and sha256 except
`proposal-r3.md` (self-referential) and the r3 output captures, whose hashes are
recorded in `output_pins_328_r3.txt`, generated after the runs and after this
proposal is final. *Rejected:* a self-hash row (arithmetically impossible)."""''',
     '''**D15 - No file can pin its own hash; the folder manifest carries those.**
(r3 decision.) Three files are therefore listed in the pin table as "see
manifest" rather than with a hash: `proposal-r3.md` (self-referential),
`patch_proposal_328_r3.py` (it generates the file that would carry its hash, so
recording the hash inside it would change it), and the r3 output captures
(produced after this proposal is final). All three, plus every other file in the
folder and a re-hash of the 21 r1/r2 baseline pins, are recorded by
`manifest_328_r3.py` in `output_pins_328_r3.txt`, which is generated last.
*Rejected:* a self-hash row (arithmetically impossible); pinning the builder by
editing it after the build (that would break `rebuild_check_328_r3.py`)."""'''),

    # 4. register the four omitted ranges
    ('''EDITS = [E_TITLE, E_PROV, E_APPLIES, E_DISP, E_RESULT_D8, E_F6ROW, E_DRIFTS,
         E_DEPS, E_DISC1, E_DISC4, E_SOURCE, E_F10, E_TRICHOTOMY, E_F9,
         E_CLAIMNOTE, E_ROW15, E_ROW19, E_ROW20, E_CLAIMCLOSE, E_PROPOSDISP,
         E_D3, E_D9PLUS, E_MILESTONE, E_AUTHOR, E_MUSTNOT, E_RECHECK]''',
     '''EDITS = [E_TITLE, E_PROV, E_APPLIES, E_DISP, E_RESULT_D8, E_HEADING, E_F6ROW,
         E_DRIFTS, E_DEPS, E_DISC1, E_DISC4, E_SOURCE, E_F10, E_TRICHOTOMY,
         E_F9, E_CLAIMNOTE, E_ROW15, E_ROW19, E_ROW20, E_CLAIMCLOSE, E_VERIFY,
         E_PROPOSDISP, E_D3, E_D6APP, E_D9PLUS, E_MILESTONE, E_AUTHOR,
         E_AVENUES, E_MUSTNOT, E_RECHECK]'''),
]

ANCHOR = "EDITS = ["


def main():
    raw = io.open(TARGET, "rb").read()
    got = hashlib.sha256(raw).hexdigest()[:16]
    if got != PRE_SHA or len(raw) != PRE_BYTES:
        print("FIX-FAIL: the builder is not at its expected pre-fix state "
              "(%s / %d B); refusing to apply a second pass" % (got, len(raw)))
        return 1
    text = raw.decode("utf-8")

    for old, new in REPLACEMENTS:
        n = text.count(old)
        if n != 1:
            print("FIX-FAIL: anchor occurs %d times (expect 1): %r" % (n, old[:70]))
            return 1
        text = text.replace(old, new, 1)

    n = text.count(ANCHOR)
    if n != 1:
        print("FIX-FAIL: the EDITS anchor occurs %d times (expect 1)" % n)
        return 1
    text = text.replace(ANCHOR, NEW_EDITS.strip("\n") + "\n\n" + ANCHOR, 1)

    try:
        compile(text, TARGET, "exec")
    except SyntaxError as exc:
        print("FIX-FAIL: the corrected builder does not compile: %s" % exc)
        return 1

    blob = text.encode("utf-8")
    with io.open(TARGET, "wb") as fh:
        fh.write(blob)
    print("FIX-OK: %s" % os.path.basename(TARGET))
    print("      pre-fix  %s / %d B" % (PRE_SHA, PRE_BYTES))
    print("      post-fix %s / %d B" % (hashlib.sha256(blob).hexdigest()[:16], len(blob)))
    print("      replacements applied: %d; new edit constants: 4; edit ranges now: 30"
          % len(REPLACEMENTS))
    return 0


if __name__ == "__main__":
    sys.exit(main())