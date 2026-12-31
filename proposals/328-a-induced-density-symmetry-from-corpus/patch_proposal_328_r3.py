#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
patch_proposal_328_r3.py - one-shot builder: proposal-r2.md -> proposal-r3.md.

Round 3 of package 328-a-induced-density-symmetry-from-corpus applies the
gatekeeper's review-r2 findings F8 (ledger citations +4 off the LF convention;
two self-found-drift bullets false against the live bytes), F9 (the section
4(iii) equivalence with the multiplication operators is false for repeated rho)
and F10 (attribution of the quoted phrase "the symmetric induced density of the
graph restriction").

This builder NEVER edits the round-2 file.  It reads proposal-r2.md, replaces
recorded LINE RANGES with round-3 text, and writes a NEW file proposal-r3.md.
Every r2 line outside a replaced range is copied byte-for-byte, which is what
makes "round 3 changes nothing it does not record" a machine-checkable claim
rather than an assertion.

Range surgery, not string surgery, because the corrected passages are long and
reproducing them exactly as search strings would be more error-prone than
recording their line numbers.  Each range carries a boundary assertion: its
first line must START WITH a recorded prefix and its last line must END WITH a
recorded suffix, so any drift in the r2 line numbering aborts the build instead
of silently corrupting the proposal.  Ranges must be disjoint; they are applied
from the bottom up so earlier line numbers stay valid.

Post-build guards (fail-closed): no CR byte; the thirteen required `## ` sections
present exactly once; the round-3 title present and the round-2 title absent;
every restored LF-convention ledger citation present; no stale (+4) ledger number
outside a retraction/artifact paragraph; no placeholder text.

Run:
    python -I -B patch_proposal_328_r3.py              # build
    python -I -B patch_proposal_328_r3.py --selftest   # positive controls

Re-running the build after proposal-r3.md exists aborts by design (exit 1).
"""

import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "proposal-r2.md")
DST = os.path.join(HERE, "proposal-r3.md")


class BuildError(Exception):
    pass


# ----------------------------------------------------------------- ranges ---
# (label, start_line, end_line, first_line_prefix, last_line_suffix, new_text)
# Line numbers are 1-based and inclusive, on proposal-r2.md as shipped
# (sha256-16 d483ba18ce6e781c, 71,014 B, 1,064 lines, no trailing newline).

E_TITLE = (
    "title", 1, 1,
    "# Proposal 328-a-induced-density-symmetry-from-corpus, round 2",
    "round 2",
    "# Proposal 328-a-induced-density-symmetry-from-corpus, round 3",
)

E_PROV = (
    "provenance", 3, 6,
    "Round 2, addressing `review-r1.md`",
    "edits nothing in round 1.",
    """Round 3, addressing `review-r2.md` (gatekeeper, `ACCEPT WITH REQUIRED
REVISIONS`, sha256 `a1c2559d799714703368767e80fe46521fea1b9ef4b6fbc1dbb3a5eaec1615f6`,
31,438 B, 192 lines). Round 2 is `proposal-r2.md` (sha256 `d483ba18ce6e781c`,
71,014 B, 1,064 lines), **preserved byte-identical**; round 3 adds a new file and
edits nothing in round 2.""",
)

E_APPLIES = (
    "findings-applied", 8, 11,
    "Round 2 applies findings",
    "or given **teeth** (F4, F5).",
    """Round 3 applies findings **F8** (required) and **F9** (required) and
**F10** (optional, applied). No new physics and no new assumption is introduced by
any correction. The mathematical content of round 2 is unchanged except the
section 4(iii) equivalence, which is **narrowed** to an exact characterization
(F9, with new machine evidence **D8**), and the `reports/ledger.md` line
citations, which are **restored** to the LF convention (F8).""",
)

E_DISP = (
    "header-disposition", 17, 23,
    "**Disposition: (b) confirmed.**",
    "being free is a corpus fact, not a request.",
    """**Disposition: (b) confirmed.** The gatekeeper's recommended disposition is
*"Record by slug in `reports/ledger.md`, after the F8/F9 corrections are applied
(F10 folded into the same pass). No ordinal is consumed; 234 stays free."* The F8,
F9 and F10 corrections are applied below, so I record my confirmation of **(b)**;
the decision itself is the gatekeeper's, the record is written by the orchestrator
after the round-3 verdict, and I do not presume integration. Ledger **L9987**
independently records "Next free ledger ordinal 234; next proposal ID 327", so
ordinal 234 being free is a corpus fact, not a request.

The record, when written, carries four things and **no result**: (i) the retraction
of review-r1's F6 citation "corrections" as a `splitlines()`/bare-CR artifact,
together with the LF-convention rule; (ii) the F7 narrowing (post-N1 the symmetry
clause is not gating for the sub-lemma's split); (iii) the (D-1)/(D-2)
distinction as a **lead**, not a result; (iv) no status, priority or completion
change.""",
)

E_RESULT_D8 = (
    "result-item1-D8", 72, 73,
    "   complexness alone (**D3b**).",
    "**S3**, **S6**, **S7**.",
    """   complexness alone (**D3b**). The weighting claim now has teeth (**D7**, exact
   rationals), and the exact operator class it isolates is characterized in **D8**
   (F9): every multiplication operator is in that class, and when `rho` has
   repeated values - including D7's own `rho = diag(1,2,1,3,1,2)` - so are
   symmetric blocks on equal-`rho` index sets, so the class is **not** only the
   multiplication operators. Verified with **D0**-**D8** and perturbations
   **S3**, **S6**-**S8**.""",
)

E_F6ROW = (
    "r1-findings-F6-row", 117, 117,
    "| **F6** (minor) |",
    "(see below) |",
    """| **F6** (minor) | Correct four drifted line citations; add the missing pin row | **Half applied; the citation half is withdrawn in round 3 (F8).** The pin row was added correctly (`patch_add_pin_328_r1.py`, `3724222b3fdcabb4` / 1,285 B). The four "corrections" to the ledger citations inherited review-r1's `splitlines()`/+4 artifact and are **withdrawn**: the round-1 citations were correct under the LF convention (L9987; L10050-10051; L10025-10031; L9988-10064; L10048). See "F8" below and the mapping table there. |""",
)

E_DRIFTS = (
    "further-drifts-and-r2-findings", 120, 131,
    "**Further drifts I found in round 1 beyond F6's four**",
    "of the 326 record.",
    """**Further drifts I found in round 1 beyond F6's four.** One of the three is
true and stays; the other two were themselves the `splitlines()` artifact and are
**withdrawn in round 3** (F8), with the gatekeeper's replacement text:

- r1's check-table said "**B** (5)" but Part B emits **six** checks (`B1`-`B4`,
  `B5a`, `B5`); 16 + 6 + 3 + 6 + 3 = 34, matching the pack's own summary. r1's
  table summed to 33 against a reported 34. *(true, numbering-independent, kept)*
- r1 claim row 19 cited "ledger L10048" for the uncomputed missing step;
  that citation is CORRECT under the LF convention (L10047-10048: "Open,
  unchanged: dC^prep/delta eps|_0 is not computed"). Review-r1's F6
  "correction" to L10051-10052 was a splitlines() artifact (the ledger
  carries 4 bare CRs) and is retracted; LF L10051-10052 is the
  (H1)/(H2)/(H3) sentence.
- r1 "Dependencies" cited the 327 record as "ledger L9988-10064"; that
  citation is CORRECT (heading at L9988, last line L10064 under the LF
  convention). Review-r1's F6 "correction" to L9992-10068 was the same
  artifact and is retracted.

### Findings from review-r2 and where each is addressed in round 3

| finding | required action | where applied in this round |
|---|---|---|
| **F8** (minor, required) | Restore the LF-convention ledger citations (ordinal sentence **L9987**; 327 block **L9988-10064**; N1 **L10025-10031**; uncomputed `dC^prep` **L10047-10048**; (H1) sentence **L10051**) in the header, Dependencies, Discrepancies 1 and 4, claim rows 15/19/20 and re-check item 7; replace Further-drifts bullets 2-3; keep bullet 1; add one sentence recording the cause and the rule | Header disposition; Dependencies; Discrepancy 1 (with the quotation left untouched); Discrepancy 4 (gatekeeper snippet, verbatim); claim rows 15/19/20; re-check items 7 and 8; Decision D3; the Further-drifts lead-in and bullets 2-3 (gatekeeper text, verbatim); the LF-rule sentence and the verification block below; and, beyond the review's list, the five further locations tabulated in the mapping table |
| **F9** (minor, required) | Replace the "i.e. (within diagonal multipliers) the multiplication operators themselves" equivalence in section 4(iii) with the exact characterization | Section 4(iii) (gatekeeper snippet, verbatim modulo the `rho` notation, Decision D14); Result item 1; new claim row 21; new pack check **D8** with perturbation **S8**; the must-NOT-assert list; re-check item 2 |
| **F10** (minor, optional) | Cite the phrase "the symmetric induced density of the graph restriction" as `proposal-r4.md` L556, sub-lemma statement as corrected by N1, not as the N1 correction text | Section 1, "The sub-lemma's `W` is (D-2)"; new pack check **A23** |

Review-r2's verdict is `ACCEPT WITH REQUIRED REVISIONS`, `MILESTONE: none`,
`FLAGS: none`, `PROGRESS: improving`, `OPEN 0/3`. Its closure table records F1,
F2, F3, F4, F5 and F7 as **CLOSED** and F6 as **PARTIAL** (pin row correct,
citations wrong). Round 3 completes F6 by withdrawing the wrong half. No blocking
and no major finding; F8 and F9 are required, F10 optional and applied.

### F8 - the LF-convention rule, and the citation restoration verified on live bytes

**The rule, in the sentence this package now records.** `reports/ledger.md`
carries 4 legacy bare CRs; `splitlines()`-style readers report line numbers +4
after line 2522; all ledger citations use the LF convention (`grep -n` / editor
numbering), per 327 `review-r4.md` L26 and `frontier.yaml` L142.

**The cause, measured on the live bytes this round (pack A20 / A21 / A22).** The
ledger is 1,572,736 B (`0150eb97dd0fa35f`) and carries exactly **4** bare CR bytes
at offsets 239278, 487516, 684912 and 732712, with **0** CRLF pairs. All four
precede the byte offset at which LF line 2523 begins, so the LF convention counts
10,064 lines where a universal-newline reader counts 10,068: every line after LF
line 2522 is numbered **+4**. These are the same four offsets, the same two line
counts and the same shift that `review-r2.md` L55 publishes and that package 319's
`review-r1.md` L46 independently records, so **A21** reproduces the gatekeeper's
measurement rather than making a new one, and the ledger has not moved between the
two. The ordinal sentence sits at LF **L9987** and at
universal-newline L9991 - the same +4, measured, not assumed. Both convention
sources are verbatim: 327 `review-r4.md` L26 ("`reports/ledger.md` carries 4 lone
CRs and no CRLF, so Python text mode (universal newlines) reports 9,992 lines
where a byte/LF split reports 9,988. The proposal's citation of the ordinal line
as **ledger L9987** is correct under the LF convention, which is the one that
matters; my first pass appeared to contradict it and was my own artifact."), and
`frontier.yaml` L142 (`post337_bookkeeping`: "Ledger line numbers in this entry
are the LF convention (the file carries 4 lone CRs; review-r4 (327) L26 records
that the LF convention is the one that matters)."). A third, independent
corroboration: the frontier edge's own `named_as` (`frontier.yaml` L5980) cites the
N1 correction at "ledger L10025-10031" and (H1) at "ledger L10051-10052", both
LF-correct. `chapters/appH-microscopic-proofs.tex` and `chapters/ch17-agenda.tex`
are pure CRLF (10,981 and 810 CR bytes, every one inside a CRLF pair), so their
line numbers are unambiguous and no convention question arises for them.

**Every restored citation re-verified against the live bytes** (pack **A20**; each
needle must sit on the cited line):

| LF line | needle that must sit on it | what it is |
|---|---|---|
| L9976 | `## 233 - 326-a-darboux-lift-relaxation` | the 326 record heading |
| L9984 | `Milestone code: none` | the 326 record tail |
| L9987 | `Next free ledger ordinal 234; next proposal ID 327` | the ordinal/counter sentence |
| L9988 | `## 327-a-lifted-versus-prepared-state-identification` | the 327 record heading |
| L10025 | `N1 the symmetry clause` | the N1 correction, first line |
| L10031 | `shared;` | the N1 correction, last line |
| L10043 | `New Part G` | 327's Part G, first line |
| L10047 | `ordinal 234 stays free. Open,` | the uncomputed-`dC^prep` statement, first line |
| L10048 | `dC^prep/delta eps|_0 is not computed` | the uncomputed-`dC^prep` statement, second line |
| L10051 | `(H1) is unproved and is the corpus absence` | the (H1) sentence |
| L10052 | `(H3)'s exhaustiveness` | the (H1)/(H2)/(H3) sentence, second line |
| L10064 | `Milestone: none.` | the 327 record's last line |

No further `## ` heading occurs inside L9989-L10064, so the 327 record runs
**L9988-L10064** with the heading at L9988 (**A20**).

**The complete citation mapping - every affected location, not only the review's
list.** The rule is mechanical: LF = the round-2 number minus 4 on these lines.
The middle column is the `splitlines()` numbering this package inherited from
review-r1; the last column marks whether review-r2's F8 list named the location.
The five rows marked **no** are locations the review did not list (Decision D10).

| location in `proposal-r2.md` | r2 citation (splitlines, +4) | r3 citation (LF) | in review-r2's list? |
|---|---|---|---|
| L21-23 header, disposition | L9991 | **L9987** | yes |
| L117 the r1-findings F6 row | L10055, L10029-10035, L9991 | **withdrawn**; the row now records the retraction | **no** |
| L126-131 Further-drifts bullets 2-3 | L10051-10052, L9992-10068 | **replaced by the gatekeeper's text** (L10047-10048; L9988-10064) | yes |
| L175 Dependencies | L9992-10068 | **L9988-10064** | yes |
| L186 Discrepancy 1, the frontier quote | L10051-10052 | **unchanged** - a verbatim quotation of `frontier.yaml` L5980, which is LF-correct (Decision D11) | listed; no change due |
| L190 Discrepancy 1, the (H1) sentence | L10055 | **L10051** | yes |
| L195 Discrepancy 1, the N1 correction | L10029-10035 | **L10025-10031** | yes |
| L218-221 Discrepancy 4 | L9991 | **L9987** + the LF-rule sentence | yes |
| L240 / L248 Source reading, range read | L9986-10068 | **L9982-10064** | **no** |
| L561 claim row 15 | L10029-10035, L10055 | **L10025-10031, L10051** | yes |
| L565 claim row 19 | L10051-10052 | **L10047-10048** | yes |
| L566 claim row 20 | L10029-10035 | **L10025-10031** | yes |
| L592 Proposed changes, disposition | L9991 | **L9987** | **no** |
| L768-769 Decision D3 | L10029-10035, L10055 | **L10025-10031, L10051** | **no** |
| L1040 re-check item 6 | L10029-10035, L10051-10055 | **L10025-10031, L10047-10051** | **no** |
| L1042-1044 re-check item 7 | L9991, L10029-10035, L10051-10052, L10055, L9992-10068 | **L9987, L10025-10031, L10047-10048, L10051, L9988-10064** | yes |

**Two round-2 bullets were false against the live bytes and are withdrawn as
`splitlines()` artifacts** (the gatekeeper's replacement text is used verbatim
above): (a) "L10048 is a sentence about 327's Part G" - LF L10048 **is** the
cited statement ("unchanged: dC^prep/delta eps|_0 is not computed"); Part G is LF
L10043-L10045. (b) "L9988-9991 is the tail of the 326 record" - LF L9988 **is**
the 327 heading; the 326 record runs L9976-L9987, so its tail is LF L9984-L9987.
The mechanism of (a) is worth stating because it is why the bullet looked true: r2
read the *splitlines* number, and splitlines-L10048 = LF-L10044, which **is** a
Part G sentence - `review-r2.md` L55 records exactly that identity. The bullet
therefore described a real line under one convention while asserting it about a
different line under the other.

**Review-r1's F6 citation "corrections" are retracted** (the gatekeeper retracts
them in review-r2 and this package adopts the retraction): the numbers L9991,
L10055, L10029-10035 and L9992-10068 are the `splitlines()` numbering of LF
L9987, L10051, L10025-10031 and L9988-10064. The round-1 citations were correct.
This corrects the *package's own* record and a review record; it corrects no
integrated claim, so no `PRIOR-CLAIM-ERROR` arises and no milestone trigger fires.

**Machine-checked, not asserted.** Pack **A24** scans `proposal-r3.md` itself:
every restored LF citation must be present, and every stale +4 number may appear
only inside a paragraph that records the retraction or the convention. Its
positive control **S11** feeds it a counterfeit paragraph and fires.""",
)

E_DEPS = (
    "dependencies-citation", 175, 175,
    "slug, `reports/ledger.md`",
    "the frontier edge above.",
    "slug, `reports/ledger.md` **L9988-10064**); the frontier edge above.",
)

E_DISC1 = (
    "discrepancy-1", 184, 203,
    "1. **The frontier edge misattributes",
    "NAMED hypothesis of the conditional sub-lemma\" is wrong on both counts.",
    """1. **The frontier edge misattributes the symmetry clause as "(H1)".** The edge's
   `named_as` (`frontier.yaml` L5980) says the symmetry clause "is hypothesis
   (H1) of the 327 conditional sub-lemma, recorded at ledger L10051-10052 as
   unproved and as the corpus absence." That quotation is verbatim and its ledger
   citation is **LF-correct** - LF L10051-10052 is the (H1)/(H2)/(H3) sentence,
   and the same field cites the N1 correction at "ledger L10025-10031", also
   LF-correct - so round 3 changes nothing inside it (Decision D11). But in
   package 327, **(H1) is `ω_prep` quasi-freeness** (`proposal-r4.md` row 13,
   L381: "(H1) `ω_prep` quasi-free with `eps`-differentiable covariances on the
   lifted cut algebra - **unresolved** - the corpus absence; the gating
   hypothesis"; ledger **L10051**: "(H1) is unproved and is the corpus absence").
   The **symmetry clause is a *model* component**, not a labeled hypothesis:
   `proposal-r4.md` row 6 (L374, "The lifted restriction map models as
   `P_e = M_e O_e`, `M_e = 1 + eps W` - **model** (modelling choice; the corpus
   does not write the density factor into the restricted covariance)") and the N1
   correction (ledger **L10025-10031**). Deriving the symmetry clause would
   **not** close (H1); (H1) is `ω_prep` quasi-freeness, a different corpus
   absence. This package reports the clause's status against the **model**
   component it actually belongs to.
   A second narrowing: post-N1 (327 rows 21-22) the sub-lemma's first-order split
   is stated for **every** `W` as `C_p + [C_0,Xi] + W^T C_0 + C_0 W`, and the
   cancellation rests only on `W` being shared (row 11), so the symmetry clause is
   not gating for that split; the frontier edge's `rank_reason` calling it "a
   NAMED hypothesis of the conditional sub-lemma" is wrong on both counts.""",
)

E_DISC4 = (
    "discrepancy-4", 218, 221,
    "4. **Stale ledger ordinal line.**",
    "the ledger is not edited by me.",
    """4. **Stale ledger ordinal line.** `reports/ledger.md` **L9987** records
   "Next free ledger ordinal 234; next proposal ID 327", which package 327
   consumed by slug; the frontier bookkeeping records "next proposal ID 328"
   (`frontier.yaml` L142). Noted, not resolved here; the ledger is not edited
   by me. All ledger citations in this package use the LF convention
   (`grep -n` / editor numbering): `reports/ledger.md` carries 4 legacy bare
   CRs, so `splitlines()`-style readers report line numbers +4 after line
   2522 (see 327 `review-r4.md` L26 and `frontier.yaml` L142). Review-r1's
   F6 "corrections" to L9991/L10055/L10029-10035 were this artifact and are
   retracted; the round-1 citations (L9987; L10050-10051; L10025-10031;
   L9988-10064; L10048) were correct.""",
)

E_SOURCE = (
    "source-reading", 225, 255,
    "## Source reading",
    "re-checked against the live bytes here.",
    """## Source reading

**Digest + targeted reads.** No literal full scan is claimed and none is
required: this package ships no manuscript edit and changes no definition,
assumption, scope statement or status passage, so protocol 3(c) is not triggered,
and this is not an integration, so 3(a) does not apply. Per standing memory a
digest line is not evidence of freshness on this permanently-dirty tree, so
**every load-bearing pin was re-hashed from live bytes this round** (pack checks
**A1**, **A2**, **A17**, and the new **A20**-**A23**). `chapters/` is clean
(`git status --porcelain chapters/` empty); HEAD `2de51a3`, branch `local/gpu`.
`make_digest.py` was not re-run (read-only). No file was unreadable.

Read in full or at the relied-upon ranges this round: `review-r2.md` (all 192
lines); `proposal-r2.md` (all 1,064 lines); `review-r1.md` (all 216 lines);
`verify_328_r2.py` (all 758 lines); `audit_superset_328_r2.py` and
`rebuild_check_328_r2.py` (all); `reports/ledger.md` **L9950-10064 under the LF
convention** (the 326 record tail, the 327 record in full, N1, Part G, the
(H1)/(H2)/(H3) sentence, the ordinal/counter line) plus a raw-byte inspection that
located the 4 bare CRs; `reports/graph/frontier.yaml` L136-149 (the post337
bookkeeping and the LF-convention rule) and L5974-6001 (the edge block, all
fields printed in full); 327 `proposal-r4.md` L548-566 (the sub-lemma statement
carrying the quoted phrase) and claim-table rows 6, 11, 13, 15, 17, 21, 22; 327
`review-r4.md` L22-31 (the convention note, in full);
`proposals/319-route-a-assumption-dictionary/review-r1.md` L44-50, read for the one
line that records the same four bare-CR offsets independently of this package (that
citation is recorded by hash and size in the table below but is **not**
machine-pinned by a pack check, unlike the ledger, frontier and 327 pins: it
corroborates a measurement **A21** makes independently, so the two do not depend on
each other). The
`chapters/` and 327
claim-table reads are round 2's, re-pinned against the live bytes this round by
**A1**-**A13** and **A23**; round 3 changes no corpus citation of theirs.

| file | sha256 (16) | bytes | read |
|---|---|---|---|
| `chapters/appH-microscopic-proofs.tex` | `360180a3619eddab` | 1,820,239 | anchors re-pinned by **A1**, **A3**-**A13** (pure CRLF: 10,981 CR bytes, every one inside a CRLF pair, so its line numbers are unambiguous) |
| `chapters/ch17-agenda.tex` | `d21372c7cf796f05` | 40,850 | pin **A2**; the L720-752 critical-path set, unchanged from round 2 |
| `reports/ledger.md` | `0150eb97dd0fa35f` | 1,572,736 | **L9950-10064 (LF)**; raw bytes: 4 bare CRs, 0 CRLF pairs, 10,064 LF lines vs 10,068 universal-newline lines |
| `reports/graph/frontier.yaml` | `866e47a5463a6755` | 5,653,945 | L136-149 and L5974-6001, all fields verbatim |
| `proposals/327-.../proposal-r4.md` | `4245206817082310` | 64,992 | L548-566 (the sub-lemma statement) and rows 6, 11, 13, 15, 17, 21, 22 |
| `proposals/327-.../review-r4.md` | `b136d298933afb46` | 22,996 | L22-31, the convention note, in full |
| `proposals/328-.../review-r2.md` | `a1c2559d79971470` | 31,438 | in full; **L55** is the line-numbering investigation F8 rests on |
| `proposals/319-.../review-r1.md` | `4998409c23b36959` | 30,158 | L44-50; **L46** records the same four bare-CR offsets, an independent prior record |
| `proposals/328-.../proposal-r2.md` | `d483ba18ce6e781c` | 71,014 | in full |

Every number quoted below is either machine-pinned by a script in this folder
(**A1**-**A24**, **B**, **C**, **D**, **E**) or was pinned by package 327 and
re-checked against the live bytes here. The four bare-CR offsets and the two line
counts are **measured from the live ledger this round** and pinned by **A21**, and
they agree exactly with what `review-r2.md` L55 already publishes (4 bare CRs at
offsets 239278 / 487516 / 684912 / 732712, all before LF line 2523; 10,068
universal-newline lines against 10,064 LF lines; the +4 shift after line 2522)
and, independently, with package 319's `review-r1.md` L46, which records the same
four offsets. **A21 is therefore a reproduction of the gatekeeper's measurement,
not a new one**, and the ledger has not moved between the two. 327
`review-r4.md` L26 records the line-count symptom at the ledger state it reviewed
(9,992 against 9,988) and `frontier.yaml` L142 records the 4 lone CRs; neither
records the offsets. `chapters/` is clean and HEAD is `2de51a3` on `local/gpu`,
re-checked at the end of this round.""",
)

E_F10 = (
    "section1-F10", 317, 318,
    "and its N1 correction calls `W`",
    "L3657-3659 (row 10). So",
    """and the sub-lemma statement it corrects calls `W` "the symmetric induced density
of the graph restriction" (`proposal-r4.md` L556, the sub-lemma statement as
corrected by N1; the phrase begins on L556 and wraps to L557) while row 10 anchors
it at *both* L3596-3597 and L3657-3659. So""",
)

E_TRICHOTOMY = (
    "section4-trichotomy-D8", 388, 388,
    "basis and the pairing is a trichotomy",
    "verified in **D1**-**D7**:",
    "basis and the pairing is a trichotomy, verified in **D1**-**D8**:",
)

E_F9 = (
    "section4-iii-F9", 432, 439,
    "(verified: `−124 = −124`).",
    "asymmetry vanishes, so the check fails.",
    """(verified: `−124 = −124`). So the two real inner products have **different
symmetry classes** - neither contains the other - and the only operators symmetric
for both are those commuting with `diag(ρ)` (every multiplication operator is in
this class; when the values of `ρ` are distinct these are the only ones, since
`[T,diag(ρ)]_{ij} = T_{ij}(ρ_j − ρ_i)`; with repeated values the class also
contains symmetric blocks on equal-`ρ` index sets - D7's own `ρ` has them).
"M_ρ is symmetric" is therefore a fact about `M_ρ` being a **multiplication**
operator, not a triviality true of every operator, and not a consequence of the
weighting. **Round 2's "i.e. (within diagonal multipliers) the multiplication
operators themselves" was false for repeated `ρ` and is replaced here (F9);**
**D8** verifies the exact characterization, including a counterexample inside
D7's own instance. Perturbation **S6** makes the D7 discrimination falsifiable:
replace `T1` by a diagonal (commuting) operator and the discriminating asymmetry
vanishes, so the check fails; perturbation **S8** makes D8 falsifiable: put the
same kind of block on an **unequal**-`ρ` index set and it no longer commutes.""",
)

E_CLAIMNOTE = (
    "claim-table-note", 542, 543,
    "Rows changed this round are marked **(r2)**.",
    "so the classification is complete and checkable.",
    """Rows changed this round are marked **(r3)**; rows marked **(r2)** were changed in
round 2. Rows 1, 4-7, 12, 16-18 are unchanged since round 1 and are reproduced so
the classification is complete and checkable.""",
)

E_ROW15 = (
    "claim-row-15", 561, 561,
    "| 15 | The symmetry clause is a **model** component",
    "ledger L10029-10035, L10055) |",
    "| 15 **(r3: citation restored)** | The symmetry clause is a **model** component (327 row 6, N1), **not** (H1) | **established** (327 `proposal-r4.md` rows 6, 13; ledger L10025-10031, L10051) |",
)

E_ROW19 = (
    "claim-row-19", 565, 565,
    "| 19 **(r2)** | The missing step",
    "ledger L10051-10052) |",
    "| 19 **(r2; r3: citation restored)** | The missing step `dC^prep/dε\\|₀` remains uncomputed | **established** (327 row 17; ledger L10047-10048) |",
)

E_ROW20 = (
    "claim-row-20-and-21", 566, 566,
    "| 20 **(r2, new)** |",
    "ledger L10029-10035) |",
    """| 20 **(r2, new; r3: citation restored)** | Post-327-N1 the sub-lemma's first-order split is stated for **every** `W` and the headline cancellation rests only on `W` being shared, so the symmetry clause is **not gating** for that split; it is needed only to reduce to the anticommutator form `{W,C_0}` | **established** (327 `proposal-r4.md` rows 11, 21, 22; ledger L10025-10031) |
| 21 **(r3, new)** | For symmetric `T`, being symmetric for both real products means `T diag(ρ) = diag(ρ) T`; every multiplication operator is in that class, and when the values of `ρ` are distinct these are the only ones, since `[T,diag(ρ)]_{ij} = T_{ij}(ρ_j − ρ_i)`; with repeated values the class also contains symmetric blocks on equal-`ρ` index sets - D7's own `ρ` has them | **established** (pure mathematics, one operator class; **D8**, teeth **S8**) |""",
)

E_CLAIMCLOSE = (
    "claim-table-close", 568, 571,
    "No claim is strengthened beyond its evidence.",
    "12, 14-20 are established or explicitly conditional.",
    """No claim is strengthened beyond its evidence. Rows 9-10 are the **unresolved**
links; row 8 is established **in one direction only**; row 13 is an absence claim,
not a theorem; row 11 is an input (325's provenance), flagged as such; row 21 is
pure linear algebra about one operator class and supplies no corpus data; rows
1-7, 12, 14-20 are established or explicitly conditional.""",
)

E_PROPOSDISP = (
    "proposed-changes-disposition", 587, 592,
    "**Disposition (b) confirmed.** Review-r1 recommends",
    "records \"Next free ledger ordinal 234\" independently.",
    """**Disposition (b) confirmed.** Review-r2 recommends recording by slug in
`reports/ledger.md` after the F8/F9 corrections are applied, with F10 folded into
the same pass, no ordinal consumed and ordinal 234 left free. The F8, F9 and F10
corrections are applied in this round, so I confirm that disposition. I do
**not** presume integration: the gatekeeper decides whether and when the record is
written, the orchestrator writes it after the round-3 verdict, and
`reports/ledger.md` is not edited by me. Ledger **L9987** records "Next free
ledger ordinal 234; next proposal ID 327" independently. The record should carry
the retraction of review-r1's F6 citation corrections, the LF-convention rule, the
F7 narrowing, and the (D-1)/(D-2) distinction as a **lead** and not a result.""",
)

E_D3 = (
    "decision-D3", 766, 774,
    "**D3 - Flag the (H1) misattribution; do not adopt it.**",
    "and it changes no status label.",
    """**D3 - Flag the (H1) misattribution; do not adopt it.** (Carried from r1, with
the F7 narrowing added; ledger citations restored to the LF convention in r3.) The
frontier edge calls the symmetry clause "(H1) of the 327 sub-lemma". Per 327
`proposal-r4.md` rows 6/13 and ledger **L10025-10031**, **L10051**, (H1) is
`ω_prep` quasi-freeness; the symmetry clause is a *model* component. Round 2 adds
the second narrowing (F7): post-N1 the clause is **not gating** for the
sub-lemma's first-order split, which is stated for every `W` and whose
cancellation rests only on `W` being shared. *Rejected:* silently adopting the
edge's label. This is documentation bookkeeping in an advisory record, not an
author decision, and it changes no status label.""",
)

E_D9PLUS = (
    "decision-D9-and-new", 816, 819,
    "**D9 - Confirm disposition (b) without presuming integration.**",
    "consume an ordinal, or ship a payload.",
    """**D9 - Confirm disposition (b) without presuming integration.** (r2 decision,
re-confirmed in r3.) The gatekeeper's disposition is conditional on the F8/F9
corrections, which are applied; I record confirmation and stop. I do not write to
`reports/ledger.md`, consume an ordinal, or ship a payload.

**D10 - Apply the LF restoration to EVERY ledger citation, not only to the ones
review-r2 listed, and record the mapping.** (r3 decision, under F8.) The rule is
mechanical - LF = the round-2 universal-newline number minus 4 on these lines -
and review-r2's list names twelve locations; five more carry the same artifact
(the r1-findings F6 row, the Source-reading read range, the Proposed-changes
disposition sentence, Decision D3, and r2's re-check item 6). Fixing only the
listed ones would leave stale citations inside the very record whose defect class
F6/F8 targets. The full mapping is tabulated under "F8". *Rejected:* an
edit-to-the-list (leaves the record wrong); restoring the citations with no
mapping table (the gatekeeper could not check completeness).

**D11 - Leave the one quoted ledger citation inside a quotation unchanged.** (r3
decision, under F8.) Discrepancy 1 quotes the frontier edge's `named_as`, which
cites "ledger L10051-10052"; that quotation is verbatim and LF-correct, so it is
kept and annotated rather than "corrected". *Rejected:* silently altering a
quotation (it would no longer be a quotation, and the frontier's own citation is
right).

**D12 - Back the F9 correction with machine evidence (D8 + S8) rather than
restating the gatekeeper's characterization.** (r3 decision, under F9.) The
corrected sentence is a mathematical claim about an operator class, and the
repository convention is that a central equation carries a reproduction pack. D8
verifies the entrywise identity symbolically for a general `T` and a general
`diag(ρ)`, exhibits the counterexample inside D7's own instance, adds an
off-default repeated-`ρ` control and a distinct-`ρ` control; S8 gives it teeth.
*Rejected:* text only (the claim would then rest on the review's word rather than
on a check the gatekeeper can re-run).

**D13 - Add a citation guard (A24) on `proposal-r3.md`, with a positive control.**
(r3 decision, under F8.) The disposition records this package by slug into
`reports/ledger.md`, so the citations enter a permanent record; A24 makes the
restoration checkable rather than asserted, and S11 proves the guard is not
vacuous. It is a hygiene check on this package's own text - no physics, no new
assumption, and it constrains nothing outside this folder. *Rejected:* no guard (a
later edit could silently re-introduce the artifact).

**D14 - Render the gatekeeper's ASCII snippets in this proposal's notation,
wording verbatim.** (r3 decision.) Review-r2's snippets transliterate `rho` and
`--`; the corrected passages use `ρ` and the proposal's own dash style (the
snippets themselves already contain `M_ρ`). Round-3 text uses an ASCII hyphen for
line ranges and for parenthetical dashes where round-2 text used en/em dashes;
the numbers, the wording and the punctuation structure are kept exactly, and no
round-2 line outside a replaced range is touched, so both dash styles remain in
the file. *Rejected:* importing the ASCII form verbatim (two notations for one
symbol inside one paragraph); re-wording the snippets (they are the smallest
corrections); normalising the dashes of the whole file (that would edit round-2
text this round must not change).

**D15 - No file can pin its own hash; the folder manifest carries those.**
(r3 decision.) Four pin-table rows are therefore marked "see manifest" rather
than carrying a hash: `proposal-r3.md` (self-referential),
`patch_proposal_328_r3.py` (it generates the file that would carry its hash, so
recording the hash inside it would change it), `fix_patch_proposal_328_r3.py`
(the state it left the builder in is recorded by the manifest, not by the
proposal the corrected builder generates), and the r3 output captures (produced
after this proposal is final). All of them, plus every other file in the folder
and a re-hash of the 21 r1/r2 baseline pins, are recorded by
`manifest_328_r3.py` in `output_pins_328_r3.txt`, which is generated last.
*Rejected:* a self-hash row (arithmetically impossible); pinning the builder by
editing it after the build (that would break `rebuild_check_328_r3.py`).""",
)

E_MILESTONE = (
    "milestone", 825, 853,
    "**None. Routine.** Fresh assessment against the `MILESTONE.md` triggers, after",
    "gatekeeper decides.",
    """**None. Routine.** Fresh assessment against the `MILESTONE.md` triggers after the
round-3 corrections, made independently of review-r2's own assessment (which also
returned **none**):

- **Trigger 1** (a remaining step derived) - does **not** fire. Round 3 derives
  nothing: it applies three corrections. The named missing step (`dC^prep/dε|₀`,
  the state identification) is neither constructed nor computed, and the
  divergence identity re-derived in round 2 is already in the corpus (L3657).
- **Trigger 2** (a new no-go ruling out a class) - does **not** fire. The result is
  still the round-2 corpus-absence claim, explicitly *not* a theorem of
  non-derivability, *not* a refutation and *not* a no-go over any theory class
  (`frontier.yaml` L5991: "It is NOT an accepted bounded no-go, no class bounds
  it"), and avenues 1-4 remain live routes.
- **Trigger 3** (a merged or accepted claim shown wrong) - does **not** fire, and
  round 3 makes this firmer: the retraction it records is of **review-r1's F6
  citation corrections**, which live in a review record and in this package's own
  round-2 text, not in any integrated claim. No `PRIOR-CLAIM-ERROR`. The corpus's
  `div` identity is confirmed, not corrected.
- **Trigger 4** (status / priority / completion change) - does **not** fire. None
  proposed or made.
- **Trigger 5** (structural change to the NAMCG core; scope change making a
  critical-path dependency optional) - does **not** fire. Spacetime and the metric
  remain emergent; no dependency is made optional.

Round 3 **narrowed** one round-2 statement (section 4(iii), F9) and **restored** a
set of citations (F8) rather than adding a result; the new check **D8** verifies a
piece of linear algebra the correction asserts, and supplies no corpus data. Per
the 2026-10-14 directive this is **not** a `BREAKTHROUGH`, and none is flagged. The
gatekeeper decides."""
)

E_AUTHOR = (
    "author-decision", 876, 881,
    "**None.** No `RESEARCHER-DECISION` or `AUTHOR-DECISION` flag is open, and none is",
    "critical-path dependency optional is proposed.",
    """**None.** No `RESEARCHER-DECISION` or `AUTHOR-DECISION` flag is open, and none is
created by this round. Review-r2 raised no `RESEARCHER-DECISION` ("F8/F9/F10 are
corrections with uniquely smallest fixes, not direction choices"), so there is
nothing to resolve here; the choices it left open are decided in "Decisions Taken"
D10-D15 in favour of the derivation route. No structural change to the NAMCG core
is proposed; no scope change making a critical-path dependency optional is
proposed.""",
)

E_MUSTNOT = (
    "must-not-assert-additions", 1017, 1017,
    "  behaviour differs under the 325 provenance.",
    "behaviour differs under the 325 provenance.",
    """  behaviour differs under the 325 provenance.
- That the operators symmetric for **both** real products are exactly the
  multiplication operators. They are not, when `ρ` has repeated values: D7's own
  `ρ = diag(1,2,1,3,1,2)` has the equal-`ρ` index set `{0,2,4}`, and a symmetric
  non-diagonal block on it commutes with `diag(ρ)` exactly (**D8**). The
  equivalence holds only for **distinct** `ρ` values. (F9.)
- That the ledger citations in this package use `splitlines()`/universal-newline
  numbering. They use the **LF** convention (`grep -n` / editor numbering); the
  two differ by **+4** after LF line 2522 because `reports/ledger.md` carries
  4 legacy bare CRs (**A20**, **A21**). (F8.)
- That review-r1's F6 citation "corrections" stand. They are **retracted** as the
  same artifact; the round-1 citations were correct. (F8.)
- That the phrase "the symmetric induced density of the graph restriction" is in
  the ledger N1 correction text. It is in package 327's **sub-lemma statement**
  (`proposal-r4.md` L556, wrapping to L557, as corrected by N1); it occurs 0 times
  in 327 `review-r4.md` and 0 times in the N1 text (**A23**). (F10.)
- That round 3 adds a result. It adds **corrections and their machine evidence**;
  the mathematics of rounds 1-2 is unchanged except the section 4(iii)
  equivalence.""",
)

E_RECHECK = (
    "what-to-recheck", 1019, 1054,
    "**What to re-check.**",
    "rebuild from the pinned r1 source.",
    """**What to re-check.**

1. **The one-directional reduction (section 4)** and its three corrections: that
   (i) symmetry comes from commutativity and not from the weighting or from
   diagonality (**D6**, **D7**); that (ii) basis-reality and pairing type are
   distinct hypotheses (**D3b**); and that (iii) **D7** really discriminates -
   check the exact rationals by hand: `T1` symmetric non-diagonal, unweighted
   residual `0`, weighted residual `−124`, equal to `u^T[T1,diag(ρ)]v`;
   `T2 = diag(1/ρ)S` weighted `0`, unweighted `−47/2`; `M_σ` both `0`. Confirm
   that no step asserts the converse.
2. **The F9 correction (section 4(iii), D8).** Re-derive `[T,diag(ρ)]_{ij} =
   T_{ij}(ρ_j − ρ_i)` by hand, then confirm the three D8 facts: the symbolic
   identity for a general `T`; the symmetric non-diagonal block on `{0,2,4}`
   commuting exactly with D7's own `ρ`; and the distinct-`ρ` control. Off-default
   probe: `ρ = diag(2,5,2,1,7,2)` with the block on `{0,2,5}`.
3. **The corrected headline and row 13**, that they state an absence and not a
   non-derivability, and that the class **established** is attached to the absence
   statement.
4. **Row 3 and the section 1 pairing note**, including my r2-added narrowing
   (L3589-3591, L3663-3665).
5. **The corpus divergence identity (B1-B5)** and the sign convention (forward
   `+`, pullback `−`).
6. **The two-density contrast (E1-E3)** and the provenance-conditionality of
   row 11, including the r2 sharpening from `appH` L3569-3570.
7. **The (H1) flag and the F7 narrowing**: re-read 327 `proposal-r4.md` rows 6,
   11, 13, 15, 21, 22 and ledger **L10025-10031** (N1) and **L10047-10051** (LF),
   and confirm that the clause is a model component and not gating for the split.
8. **The F8 restoration.** Re-run **A20**/**A21**/**A22** and check the mapping
   table line by line against the live ledger under the LF convention, including
   the five locations review-r2's list did not name (the r1-findings F6 row, the
   Source-reading range, the Proposed-changes disposition, Decision D3, and r2's
   re-check item 6, which is item 7 above). Confirm that no stale +4 number
   survives outside a retraction paragraph (**A24**, control **S11**), and that
   the two withdrawn bullets are gone.
9. **The corpus pins (A1-A19)**, especially **A18**/**A19** (the synonym probe and
   the three counting methods).
10. **The self-tests are not vacuous.** The pack has 11 perturbations and 0 dead
    controls; the verify builder has 4 positive controls; the proposal builder has
    4; the audit has 7. The r3 verify builder's own post-guard caught one invalid
    guard of mine on the first build attempt (it required the string
    `verify_328_r2.py` to survive in the built file, which the doc-head and Run
    edits legitimately remove); it is replaced and the shipped build is post-fix.
    The proposal builder's first self-test run exposed a second defect of mine:
    its P1 control drifted a source line that lies **outside every edit range**,
    so it proved nothing and reported DEAD. P1 now drifts a genuine range
    boundary in both directions (a first-line prefix and a last-line suffix) and
    requires both to abort; it also raises if either mutation fails to apply, so
    the control cannot become vacuous silently.
11. **The superset claim**, via `audit_superset_328_r3.py` and
    `rebuild_check_328_r3.py`: r3 is a superset of r2 by check name and status,
    all 694 r2 code lines are present in order, and both shipped r3 files are
    byte-identical to in-memory rebuilds from their pinned sources.
12. **The r1/r2 baselines are untouched**: `verify_328_r1.py`
    `d80a93f075270ab5` / 26,021 B, `verify_328_r2.py` `34b4a8889917cc92` /
    36,706 B, and `proposal-r1.md`, `proposal-r2.md`, `review-r1.md`,
    `review-r2.md` plus every r1/r2 output re-hash to their pins; the re-hash is
    recorded in `output_pins_328_r3.txt`.
13. **A quotation-fidelity nit found while re-checking F10; recorded, NOT
    fixed.** Section 1 quotes 327's (H3) as "same cut dressing `\u039e` **and**
    same relabelling Jacobian density `W`" and cites 327 `proposal-r4.md` row 15,
    L383. That line renders the generator in ASCII as `Xi`, not as `\u039e`; they
    are the same generator (appH L2902 writes `\\Xi`, real antisymmetric), but the
    quotation is therefore **not verbatim from the cited line**. The sentence is
    inherited round-2 text (`proposal-r2.md` L315-316, a file with no CR bytes, so
    its numbering is unambiguous) and lies outside every round-3 replaced range -
    the F10 edit replaces r2 L317-318 only - and round 3 makes no correction
    beyond the gatekeeper's F8/F9/F10 list, so I leave it unchanged and record it
    here. At integration the gatekeeper or integrator may prefer `Xi` inside the
    quotation, or the quotation marks dropped; either is a text change, not a
    result change. No pack check depends on it.""",
)

E_HEADING = (
    "r1-r2-findings-heading", 108, 108,
    "### Findings from review-r1 and where each is addressed",
    "### Findings from review-r1 and where each is addressed",
    "### Findings from review-r1 and where each was addressed in round 2",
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

**One defect in my own first run of this audit, recorded.** Its PIN detail string
was malformed - five format specifiers against a four-element tuple - so the first
run raised `TypeError` before any assertion executed. The message now prints the
expected pin and either "pin ok" or the mismatch tuple. Pre-fix
`77fbb17db9f114f6` / 8,557 B; post-fix `1cf4e811beb42a97` / 8,553 B. The defect
was found by running the script rather than by its own self-test, and is recorded
here because the pre-fix state would otherwise be unreproducible.

### `patch_proposal_328_r3.py` - one-shot proposal builder, already applied

Reads `proposal-r2.md`, replaces 31 recorded **line ranges** with round-3 text and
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
each is caught: **4 positive controls, 0 dead**. The first of those four was
itself defective on the first run (it drifted a line outside every range and so
proved nothing); it is replaced and the defect is recorded in re-check item 10.

**Correction history of this builder, recorded in full.** The first draft was
corrected by `fix_patch_proposal_328_r3.py` before that builder was ever run:
dash-normalised boundary matching (r2 mixes ASCII hyphens and en/em dashes), four
edit ranges the first draft omitted, and three wording corrections. Pre-fix
`64e239ff7940a0c0` / 47,743 B. The four ranges that script added were the findings
heading L108, the whole Verification-scripts section L615-736, Decision D6's
closing sentence L796-797 and the ranked-avenues lead-in L922-925. The builder was
then corrected five more times by short in-place edits: (i) replacing the vacuous
P1 control and extending re-check item 10; (ii) correcting the
`audit_superset_328_r3.py` pin row below and recording that audit's first-run
defect; (iii) disambiguating the two findings headings by round; (iv) reflowing
Decision D10 and correcting Decisions D14 and D15; (v) reflowing re-check item 8
and adding a 31st range for the Tooling paragraph (L1056-1060), whose inherited
sentence "no build was run" is misleading once this round ships two builds. Edits
(i)-(v) were applied by one-off commands rather than by saved scripts, so the
**intermediate builder states are not reproducible**; what is reproducible, and
what `rebuild_check_328_r3.py` verifies, is that the **shipped** builder rebuilds
the **shipped** `proposal-r3.md` byte-for-byte. The builder's own size and sha256
are in `output_pins_328_r3.txt`. Two earlier drafts of this paragraph claimed the
builder was corrected once, or three times; both claims were wrong and are
corrected here.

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
| `audit_superset_328_r3.py` | 8,553 | `1cf4e811beb42a97` | **r3** superset audit (post-fix; pre-fix `77fbb17db9f114f6` / 8,557 B) |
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

E_TOOLING = (
    "tooling-paragraph", 1056, 1060,
    "**Tooling.** `payload_kit.py` is **not applied** (no payload, no splice).",
    "integrator must re-verify any anchor against the **working tree**, not `HEAD`.",
    """**Tooling.** `payload_kit.py` is **not applied** (no payload, no splice).
`citecheck.py` and `label_index.py` are **not applicable** (no `\\cite`, no new
label). No **manuscript** build was run because no candidate `.tex` bytes exist;
the only round-3 builds are the two one-shot builders above, and
`rebuild_check_328_r3.py` proves both shipped targets are byte-identical to
in-memory rebuilds from their pinned sources. If a later round integrates, the
full out-of-repo compile certificate is a precondition and the integrator must
re-verify any anchor against the **working tree**, not `HEAD`.""",
)

EDITS = [E_TITLE, E_PROV, E_APPLIES, E_DISP, E_RESULT_D8, E_HEADING, E_F6ROW,
         E_DRIFTS, E_DEPS, E_DISC1, E_DISC4, E_SOURCE, E_F10, E_TRICHOTOMY,
         E_F9, E_CLAIMNOTE, E_ROW15, E_ROW19, E_ROW20, E_CLAIMCLOSE, E_VERIFY,
         E_PROPOSDISP, E_D3, E_D6APP, E_D9PLUS, E_MILESTONE, E_AUTHOR,
         E_AVENUES, E_MUSTNOT, E_RECHECK, E_TOOLING]

SECTIONS = ["## Result", "## Target and status", "## Source reading",
            "## Research and reasoning", "## Claim classification",
            "## Proposed changes", "## Verification scripts",
            "## Decisions Taken", "## Milestone assessment",
            "## Status-label recommendation", "## Author decision needed",
            "## Remaining open step",
            "## Special instructions for the gatekeeper"]

RESTORED_LF_NUMBERS = ["L9976", "L9984", "L9987", "L9988", "L10025", "L10031",
                       "L10043", "L10047", "L10048", "L10051", "L10064"]
STALE_LEDGER_NUMBERS = ["L9986", "L9991", "L9992", "L10029", "L10035",
                        "L10055", "L10068"]
RETRACTION_MARKERS = ["retract", "artifact", "splitlines", "bare CR"]


def citation_problems(text):
    """Same rule the pack's A24 enforces, so the builder cannot ship a broken one."""
    norm = text.replace("\u2013", "-").replace("\u2014", "-").replace("\u2011", "-")
    paras = [p for p in norm.split("\n\n") if p.strip()]
    missing = [n for n in RESTORED_LF_NUMBERS if n not in norm]
    stale = []
    for p in paras:
        low = p.lower()
        for s in STALE_LEDGER_NUMBERS:
            if s in p and not any(m in low for m in RETRACTION_MARKERS):
                stale.append((s, p.strip().splitlines()[0][:90]))
    return missing, stale


def ndash(s):
    """Normalise en/em dashes to ASCII hyphens.  proposal-r2.md mixes the two -
    ranges occur both with an ASCII hyphen and with an en dash, and D3/D9 use em
    dashes - so the boundary assertions must not read typography as drift."""
    return s.replace("\u2013", "-").replace("\u2014", "-")


def build(src, edits=None):
    """Replace the recorded ranges in src; raise BuildError on any drift."""
    edits = EDITS if edits is None else edits
    lines = src.split("\n")
    for label, a, b, fp, lp, _new in edits:
        if not (1 <= a <= b <= len(lines)):
            raise BuildError("range %s (%d-%d) is outside the source (%d lines)"
                             % (label, a, b, len(lines)))
    ordered = sorted(edits, key=lambda e: -e[1])
    for i in range(len(ordered) - 1):
        if ordered[i][1] <= ordered[i + 1][2]:
            raise BuildError("ranges %s and %s overlap" % (ordered[i][0], ordered[i + 1][0]))
    out = list(lines)
    for label, a, b, fp, lp, new in ordered:
        seg = out[a - 1:b]
        if not ndash(seg[0]).startswith(ndash(fp)):
            raise BuildError("range %s: line %d does not start with %r (got %r)"
                             % (label, a, fp, seg[0][:70]))
        if not ndash(seg[-1]).endswith(ndash(lp)):
            raise BuildError("range %s: line %d does not end with %r (got %r)"
                             % (label, b, lp, seg[-1][-70:]))
        out[a - 1:b] = new.split("\n")
    return "\n".join(out)


def post_guards(out):
    """Fail-closed guards on the built proposal.  Returns a list of problems."""
    problems = []
    if "\r" in out:
        problems.append("CR byte present in the built proposal")
    if "# Proposal 328-a-induced-density-symmetry-from-corpus, round 3" not in out:
        problems.append("the round-3 title is missing")
    if "# Proposal 328-a-induced-density-symmetry-from-corpus, round 2" in out:
        problems.append("the round-2 title survived (wrong source or wrong range)")
    for sec in SECTIONS:
        if out.count("\n" + sec + "\n") != 1:
            problems.append("section %r occurs %d times (expect exactly 1)"
                            % (sec, out.count("\n" + sec + "\n")))
    missing, stale = citation_problems(out)
    if missing:
        problems.append("restored LF citations missing: %s" % missing)
    if stale:
        problems.append("stale +4 ledger citations outside a retraction paragraph: %s" % stale)
    for bad in ["TBD", "PLACEHOLDER", "FIXME", "XXX"]:
        if bad in out:
            problems.append("placeholder text %r survived into the proposal" % bad)
    for need in ["**F8**", "**F9**", "**F10**", "**D8**", "**A20**", "**A21**",
                 "**A22**", "**A23**", "**A24**", "D15", "46 checks"]:
        if need not in out:
            problems.append("round-3 marker %r missing" % need)
    return problems


def selftest():
    """Positive controls: each defect must be caught."""
    src = io.open(SRC, "r", encoding="utf-8", newline="").read()
    fired = 0
    total = 0

    def expect(label, condition, why=""):
        nonlocal fired, total
        total += 1
        if condition:
            fired += 1
            print("FIRED  %s %s" % (label, why))
        else:
            print("DEAD   %s (%s)" % (label, why or "detector did not fire"))

    # P1: boundary drift - perturb a line that IS a range boundary, in both
    #     directions (a first-line prefix and a last-line suffix); each must
    #     abort the build.  The first draft of this control drifted a line that
    #     lies OUTSIDE every edit range, so it proved nothing and reported DEAD;
    #     it is replaced here and the defect is recorded in proposal-r3.md.
    a = src.replace("slug, `reports/ledger.md`", "slugXX, `reports/ledger.md`", 1)
    b = src.replace("being free is a corpus fact, not a request.",
                    "being free is a corpus fact, not a request. ", 1)
    hits = 0
    for drifted in (a, b):
        if drifted == src:
            raise SystemExit("P1 control is vacuous: the mutation did not apply")
        try:
            build(drifted)
        except BuildError as exc:
            hits += 1
            print("      P1 drift caught: %s" % str(exc)[:72])
    expect("P1 boundary drift caught (prefix and suffix)", hits == 2,
           "%d of 2 drifts caught" % hits)

    # P2: overlapping ranges must be rejected.
    bad_edits = list(EDITS) + [("overlap-copy", 17, 23,
                                "**Disposition: (b) confirmed.**",
                                "being free is a corpus fact, not a request.",
                                "x")]
    try:
        build(src, bad_edits)
        expect("P2 overlapping ranges caught", False, "builder accepted overlapping ranges")
    except BuildError as exc:
        expect("P2 overlapping ranges caught", "overlap" in str(exc), str(exc)[:80])

    good = build(src)

    # P3: a mangled citation (a restored LF number deleted) must be caught.
    mangled = good.replace("**L9988-10064**", "**L9992-10068**", 1)
    probs = post_guards(mangled)
    expect("P3 mangled citation caught",
           any("stale" in p or "missing" in p for p in probs), str(probs)[:90])

    # P4: a deleted section heading must be caught.
    chopped = good.replace("\n## Milestone assessment\n", "\n## Milestone\n", 1)
    probs4 = post_guards(chopped)
    expect("P4 deleted section heading caught",
           any("Milestone" in p for p in probs4), str(probs4)[:90])

    print("--- proposal builder selftest: %d positive controls, %d dead ---"
          % (total, total - fired))
    return total - fired


def main():
    if "--selftest" in sys.argv:
        sys.exit(1 if selftest() else 0)

    if os.path.exists(DST):
        print("BUILD-FAIL: %s already exists; the builder is one-shot" % os.path.basename(DST))
        return 1
    src = io.open(SRC, "r", encoding="utf-8", newline="").read()
    out = build(src)
    problems = post_guards(out)
    if problems:
        for p in problems:
            print("GUARD-FAIL: %s" % p)
        return 1
    with io.open(DST, "w", encoding="utf-8", newline="") as fh:
        fh.write(out)
    print("BUILD-OK: wrote %s (%d bytes, %d lines; source %d bytes, %d lines)"
          % (os.path.basename(DST), len(out.encode("utf-8")), out.count("\n") + 1,
             len(src.encode("utf-8")), src.count("\n") + 1))
    print("GUARDS : no CR; %d sections once each; round-3 title; citations clean; no placeholders"
          % len(SECTIONS))
    print("SRC    : proposal-r2.md untouched (read-only)")
    return 0


if __name__ == "__main__":
    sys.exit(main())