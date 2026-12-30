# Proposal 321-a-c2-spectral-bound, round 6

Round 6 of package 321. Revision round on `review-r5.md` (verdict: ACCEPT WITH
REQUIRED REVISIONS, MILESTONE none, FLAGS none, PROGRESS improving, OPEN 0/0).
This is a **record-only** round: **no payload byte changes, no r1-r5 script or
capture byte changes, no manuscript changes, and no r1-r5 file edited.** The
three required corrections (Minor 1, Minor 2, Minor 3) and both optional trivial
items (Trivial (a), Trivial (b)) are applied below, each with the numbers it
ships re-measured by my own run this round. Every r1-r5 file is kept
byte-identical: `review-r5.md` pins `proposal-r5.md` at `5a50ba3193f3302e...` /
86,371 B, so `proposal-r5.md` is **not** edited in place; this document is the
new full record, and the corrected passages are superseded here and nowhere
else. The round-6 dispatch is recorded by the orchestrator at
`reports/ledger.md` L9930-9932 ("## 321-extension-r6", read live this round):
"the three open items are wording-only record corrections with exact replacement
text supplied by the gatekeeper (subclass (star) range condition, the
y_0-integer gloss qualification, A/B survivor-count labelling) plus two optional
trivial items; the correction is specific, needs no new research, no stop
condition holds; round 6 is within the hard cap of 8; package
321-a-c2-spectral-bound; payload and all pins unchanged and byte-identical; the
final entry for this package will be written at ordinal 231 after integration."

---

## Result

**Round 6 changes the record, not the result.** The mathematical content of the
package is unchanged from rounds 3, 4 and 5; the m-A derivation and the
conservative-form direction were verified by the gatekeeper at r5 from first
principles ("I re-derived the direction from first principles and the
conservative form is necessary but not sufficient"). What round 6 establishes
and records:

1. **(Minor 1, required) The subclass (star) now states the range condition
   `0 <= S <= 1`.** The exact collar-end criterion and the left-end identity
   "jump `= 1 - S(u*)`, exactly" use `S(u*) <= 1`; without it the left-end
   component is `|1 - S(u*)|` and the criterion inverts. The gatekeeper tested
   `S(t) = 2t`, which satisfies all three conditions as r5 stated (star) and
   breaks the criterion. I re-ran that test on my own grid this round: over the
   **27,439** H1-true settings of the r5 scan, the out-of-range step `S(t) = 2t`
   (`S(0) = 0`, nondecreasing, `M_1 = 2`-Lipschitz, `S(1) = 2 > 1`) disagrees
   with the measured (L1) outcome at **27,150** settings (**98.9%**), while the
   two in-range controls on the same grid stay at the documented floating-point
   corners (`S(t) = 0.9 t`: **1**; the pack step: **2**). The range condition is
   therefore the real hypothesis dependency, and it is a hypothesis the package
   **already states**: H2 says "a monotone step `S` satisfying `S(0)=0`,
   `S(1)=1` and `0 <= S <= 1`" (`payload_src_r3.tex` line 27;
   `proposal-r3.md` L334). Correction 1 records an existing hypothesis; it adds
   none. Applied at both sites (the (star) definition and the scope bullet) with
   the gatekeeper's wording.

2. **(Minor 2, required) The "exactly the `y_0`-integer settings" gloss is
   qualified, with all three counts verified by my own re-run**
   (`record_check_321r6.py`, `out-record-r6.txt`): on the r5 grid there are
   **704** mathematically integer-`y_0` settings (exact test `n(100-ci) % 200
   == 0`, since `y_0 = n(1-c)/2`), of which **689** give `J == Q` and **15 do
   not** -- at those 15 the float `y_0` lands a few ulps **below** the integer
   (measured gaps `1.776e-15` to `1.421e-14`), so `floor` drops a site, `u*`
   lands within `2.22e-16` of `1` and `J = 1 - S(1) = 0.05` to float precision
   (`0.04999999999999993` and `0.050000000000000044` measured) while `Q` keeps
   the conservative value. `delta_s = cn` is not exactly representable at all 15
   (asserted), so this is the same float evaluation that produces the
   branch-shift corners, rounding the other way. `704 = 689 + 15` is asserted,
   and **no** non-integer-`y_0` setting gives `J == Q`. The 689
   decompose as **683** float-integral plus **6** integer-`y_0` settings whose
   float sits an ulp **above** the integer (`|u* - (1 - 1/delta_s)| =
   1.110e-16` on all six). **None of the 15 is an exact-vs-measured
   disagreement** (asserted per setting), so the "2 corners" count and the 445 /
   447 counts are unaffected. One measured refinement of a supporting remark is
   recorded in "Research and reasoning" 2: the gatekeeper's parenthetical "all
   have `J <= bound`" holds at **1** of the 15 (`n=50, c=0.56`, a
   conservative-only fire); the other **14** have `J > bound` with both criterion
   forms firing and the measurement agreeing. The correction wording the
   gatekeeper requires does not depend on that parenthetical.

3. **(Minor 3, required) The A/B construction counts are stated in one frame at
   both sites.** As r5 wrote them, "2 of 15 for `A`, 0 of 15 for `B`" read as
   failure counts, and "0 of 15 for `B`" is false in that frame (`B` fails at
   every setting). Traced to source this round: `review-r4.md` L70 records the
   **fire** counts ("`A` fires at **13 of 15** ... `B` at **15 of 15**") and
   `review-r4.md` L186 records the **survivor** counts ("3 of 12 for the
   researcher's step, 2 of 15 for my `A`, 0 of 15 for my `B`"); both fragments
   are asserted verbatim by `record_check_321r6.py`, and `15 - 13 = 2`,
   `15 - 15 = 0`, `12 - 9 = 3` are asserted. r6 states them as fire counts with
   the survivor complements labelled at both required sites, and re-states the
   two carried sites with the same explicit labelling, so all four sites read
   consistently.

4. **(Trivial (a), suggested; applied) The witness `delta_s` is `25.08`, not
   `25.1`.** Exact rational arithmetic: `0.66 x 38 = 627/25 = 25.08`, and the
   same parenthetical's `y_0 = 6.46`, `y_1 = 31.54` satisfy `31.54 - 6.46 =
   25.08`; the r5 value was the `%.1f` rendering of the same number. All six
   printed witness values re-confirmed against the floats this round.

5. **(Trivial (b), researcher choice; decided) Claim row 11 is aligned to row
   21's class, "established derivation and measurement".** The iff is derived
   in "Research and reasoning" 1 (five-component first-difference classification
   plus the mean value theorem), the gatekeeper independently re-derived it from
   first principles at r5, and row 21 -- the same statement family -- already
   carries that class. Reasoning and rejected alternative in "Decisions Taken"
   R6-D5. No claim changes; this is a label inside this package's own evidence
   table.

6. **Byte identity re-verified in full.** `pin_check_321r5.py` re-run this
   round: **52 folder files listed, 42 pins asserted, all MATCH, 0 mismatches**;
   `PRE + INS = POST` recomputed through the kit; `PRE` re-pinned at
   `ca2732c7...` / 1,804,399 B; `payload_src_r3.tex` `8e71c16d...` / 6,850 B;
   canonical CRLF `INS` `ca4d0ed5...` / 6,893 B; POST `21f9e956...` /
   1,811,292 B. `record_check_321r6.py` additionally asserts the four r5
   artifacts and `proposal-r5.md` against the pins recorded in `proposal-r5.md`
   and `review-r5.md` (an earlier, independently written record), so the round-6
   checks are not self-referential. The compile certificate does **not** need
   re-running for these corrections.

**Honest scope, unchanged from rounds 2, 3, 4 and 5 and restated.** This is a
uniform bound on `C_2` for the compact-support monotone-step family. It is
**not** a proof of convergence of `C_2(n)` to a continuum value, it does
**not** identify the limit, and **nothing here closes Problem A**. The bound is
loose by seven orders of magnitude against the measured values (`C_2/bound`
between `2.864e-09` and `2.112e-08` across the 16 assembled settings), so it
carries no information about the growth *rate*. Round 6 changes no constant, no
hypothesis, no scope and no claim class except the row-11 label alignment above,
which records evidence the package already has.

**Payload status for integration.** The payload is byte-identical to the r3 pins
and may be integrated unchanged, exactly as the gatekeeper dispositioned at r4
and re-confirmed at r5: *revise the record, then integrate*. The record is
revised by this document.

---

## Target and status

**Problem A** (`sec:status-A`, `chapters/appH-microscopic-proofs.tex` L12-24,
re-read live this round; the PRE pin is byte-identical to the r4 and r5 re-pins,
so every appH line number r4 and r5 quote remains valid):

> Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
> Completion: PROGRAMME CONDITIONAL. The target is the Problem~A item
> of Section~\ref{sec:ch17-done}: Assumption~\ref{ass:dictionary}
> derived, or the chains of the other critical-path problems re-derived
> without invoking it. Neither is achieved; the general
> matrix-to-modular map, a sub-problem of the second for the chains
> that use the algebra of Definition~\ref{def:rhoD}, remains unproved. A
> scope-limited Presentation-B model may retain
> Assumption~\ref{ass:dictionary} and claims no derivation from the
> matrix model.

`chapters/ch17-agenda.tex` L388 (re-read live this round; file hash
`d21372c7...` / 40,850 B, unchanged since r5):
`\emph{OPEN; CRITICAL PATH for the matrix-derived label.}`

- **Original target:** `ass:dictionary` derived, or the other critical-path
  chains re-derived without invoking it.
- **Dependencies:** the general matrix-to-modular map; for the chains using the
  algebra of `def:rhoD`, that algebra.
- **Classification:** **PROGRAMME-CONDITIONAL**, not DERIVED. Round 6 changes
  no status, priority or completion classification, and proposes none.
- **Package state:** r5 was accepted with required revisions and is *not*
  integrated. `chapters/appH-microscopic-proofs.tex` is at the ledger-230 POST
  (`ca2732c7...`, 1,804,399 B, re-pinned live this round), which contains no
  part of package 321. `reports/ledger.md` L9926 records "Next free ledger
  ordinal 231; next proposal ID 321", consistent; the round-6 dispatch record is
  at L9930-9932.

**Critical-path list re-derived from the current manuscript this round.** All
eleven status lines were re-read from live bytes and sit at exactly the lines
r4 and r5 recorded (PRE bytes unchanged, asserted by `pin_check_321r5.py`):

| Problem | section line | status line | status line read live at r6 |
|---|---|---|---|
| A | 12 | 16 | OPEN, CRITICAL PATH for the matrix-derived label |
| B | 3551 | 3555 | OPEN, CRITICAL PATH |
| C | 6963 | 6967 | OPEN, CRITICAL PATH |
| D | 7199 | 7203 | OPEN, CRITICAL PATH (D2 is the reduced-scope result; D remains OPEN) |
| E | 8247 | 8251 | OPEN, CRITICAL PATH for the matrix-derived label |
| F | 8500 | 8504 | OPEN, CRITICAL PATH |
| G | 9798 | 9802 | OPEN, CRITICAL PATH |
| H | 10017 | 10021 | OPEN, OPTIONAL within the phenomenological scope |
| I | 10143 | 10147 | OPEN, OPTIONAL falsifiable phenomenological |
| J | 10288 | 10292 | OPEN, OPTIONAL within the stated ECG model |
| N | 10452 | 10456 | OPEN, CRITICAL PATH for the matrix-derived label |

D read verbatim at L7203-7206 (unchanged from r4/r5): `Status: OPEN. Priority:
CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. Reduced-scope result: D2,
imposed local Lorentz symmetry, supports only a scope-limited Presentation-B
model; D remains OPEN and the matrix-derived criterion is unmet.`

**Discrepancy flagged, not resolved silently** (carried from r3, r4, r5).
`CLAUDE.md` rule 1 and Chapter 17 state the required set as "A, B, C, D1, E, F,
G-derived and N", where **D1** (`ch17-agenda.tex` L345, L670, L732) and
**G-derived** (L743) are Chapter 17 sub-items of the ledger's Problems D and G,
which the appendix records as single sections. The ledger appendix carries no
separate D1 / G-derived rows. I report both namings and change nothing.

Package 321 bears on the frontier edge
`A.omega-eps-compact-support-profile-fixed-width`
(`reports/graph/frontier.yaml`: the block boundary re-checked live this round --
L5550 opens the edge `- id: A.omega-eps-compact-support-profile-fixed-width`
and L5576 opens the next edge `- id: A.omega-eps-admissible-regions-reading`, so
the block is L5550-5575 as r4 and r5 recorded; the `requires_symbols` and
`post330_note` content is carried from r4/r5 and was not re-read in full). See
"Milestone assessment" for what this package does and does not supply to it.

---

## Source reading

**Digest + targeted reads with live-byte re-pinning. No full scan performed and
no full scan claimed.** Protocol-3(a) literal full scan: **UNDISCHARGED**
(carried from r5: last literal scan ordinal 222 / gk310; `reports/ledger.md`
L9924 records the structural-issue author decision -- a purpose-built chunked
scan agent or an accepted substitute protocol -- as open). That is an author
question about review capacity and I do not adjudicate it here.

`python scripts/make_digest.py --check` is vacuous on this permanently-dirty
tree (standing caveat), so I re-pinned every load-bearing file from live bytes
this round rather than relying on the digest: `pin_check_321r5.py` (re-run, 42
pins, 0 mismatches) and `record_check_321r6.py` section (0) (8 asserted pins
plus `proposal-r5.md` and `review-r5.md`). `git status --porcelain -- chapters`
returns **0 lines**, re-verified live this round: `chapters/` is clean. The
dirty state is `reports/graph/frontier.yaml`, `reports/ledger.md`, the untracked
`proposals/321-a-c2-spectral-bound/` and the untracked
`reports/sme-scout-20261229-1113.md` -- the same four entries as at r4 and r5.

Live pins re-established this round (all by hash; the four payload pins also by
byte-level recomputation through the kit):

| file | bytes | sha256 |
|---|---|---|
| `chapters/appH-microscopic-proofs.tex` (PRE) | 1,804,399 | `ca2732c748b4580af5df33ccd8143958d9c2dbd923dd78c1994b98da58f97aa4` (CRLF 10,795, bare LF 0, bare CR 0, no BOM) |
| `payload_src_r3.tex` (LF source) | 6,850 | `8e71c16d714f19a78a4030f3bbe0fe5a93231eae0cae8eef8baa1bb7093c7c22` (LF 39, 40 content fragments, no trailing LF, ASCII) |
| canonical CRLF `INS`, recomputed via the kit's `to_crlf_payload` | 6,893 | `ca4d0ed55c6d1e0ed6c17869b5eb0c1a9ca1b8deb415edde50c291b9eb602ffd` (sha1 `4282fc05...`; CRLF 41) |
| `appH-spliced-r3.tex` (POST), recomputed via `splice_before` | 1,811,292 | `21f9e9562a6068368bf5aae228d3f5394356c1634b52a67d861bd0d1a3e70083` (sha1 `f4f130e1...`) |
| `proposal-r5.md` | 86,371 | `5a50ba3193f3302e367546f5494fe4314e033d759e3ab8ebb29eb364eef98e34` (the pin recorded in `review-r5.md`) |
| `review-r5.md` | 25,602 | `9dc451451b376f3000983e1ce75364a524cc37ed0bf667d803f53ba5c577d913` (first pinned in this document) |
| `review-r4.md` | 42,588 | `20690be55d984f1a87a5b996a564fdd2434586c7102fdb07ee1bfd11f4a30431` |

Read **in full** this round: `review-r5.md` (201 lines, all of it);
`proposal-r5.md` (1,328 lines, all of it, re-read for carry-forward);
`criterion_check_321r5.py` (229 lines); `pin_check_321r5.py` (244 lines);
`out-criterion-r5.txt` (63 lines); `out-pins-r5.txt` (83 lines);
`reports/ledger.md` L9918-9932 (entry 230, the 321-extension and
321-extension-r6 blocks); `chapters/appH-microscopic-proofs.tex` L10-27;
`chapters/ch17-agenda.tex` L386-390; the `review-r4.md` passages at L60-75 and
L178-196 (the A/B fire and survivor counts and their context);
`proposal-r3.md` L328-340 (the H2 clarification, to confirm `0 <= S <= 1` is an
existing hypothesis); `proposal-r4.md` L366-382 (the corrected H2-clarification
passage); `explore_321r2.py` L101-133 (`_collar`, `m_of`, the definitions my
script calls); `mc_321r3.py` L146-152 (`compact_chi_step`).

Targeted by grep: `13 of 15`, `15 of 15`, `2 of 15`, `0 of 15` in
`review-r4.md`; the H2 range condition in `payload_src_r3.tex` and
`proposal-r3.md` / `proposal-r4.md`; `321` in `reports/ledger.md`.

`reports/sme-scout-20261229-1113.md` was not read this round: no cited claim
from it is imported here, round 6 is a record-only revision of an assigned
package and does not re-choose a target, and nothing in the three corrections
bears on it. **No file was unreadable.** No citation is shipped and no BibTeX
entry is new, so `scripts/citecheck.py` has nothing to check and this package
makes no claim of having verified any literature record; **no literature was
independently verified this round.** No label is added or changed, so
`scripts/label_index.py` has nothing new to index.

---

## Research and reasoning

### 1. Minor 1 (required): the range condition `0 <= S <= 1` in subclass (star)

**What r5 said.** `proposal-r5.md` L276-282 defined

```
Subclass (star):
`S(0) = 0`, `S` nondecreasing, `M_1`-Lipschitz on `[0,1]` (`C^2` suffices,
`M_1 = sup|S'|`).
```

and L1258-1262 repeated the three conditions in the scope bullet.

**Why the condition is needed (the gatekeeper's derivation, which I confirm).**
The derivation's left-end step reads "left-end transition (sites `floor(y_0)`
and `floor(y_0)+1`): jump `= 1 - S(u*)`, exactly". That is the *absolute value*
of the first difference only when `S(u*) <= 1`: the plateau to the left carries
`chi = 1`, and the ramp site carries `S(u*)`, so the component is `|1 - S(u*)|`.
If `S(1) > 1` the component is `S(u*) - 1`, which is positive and can exceed the
bound while `1 - S(u*)` is negative, so the criterion as written inverts.

**My independent re-run this round** (`record_check_321r6.py` section (2), on
the same grid, builder and scan as the r5 cross-check):

| step | in (star) as r5 stated it | range `0 <= S <= 1` | exact-form disagreements of 27,439 |
|---|---|---|---|
| `S(t) = 2t` (`M_1 = 2`) | yes (`S(0)=0`, nondecreasing, 2-Lipschitz) | **no** (`S(1) = 2`) | **27,150 (98.9%)** |
| `S(t) = 0.9 t` (`M_1 = 0.9`) | yes | yes (`S(1) = 0.9`) | 1 (`n=25, c=0.28`, a float corner of the same family) |
| pack step `0.9(3t^2-2t^3) + 0.05t` (`M_1 = 1.40`) | yes | yes (`S(1) = 0.95`) | 2 (the two documented corners) |

The out-of-range step breaks the criterion at essentially every setting while
both in-range controls stay at the floating-point corners: the range condition,
not monotonicity and not `S(0) = 0`, is the hypothesis the left-end identity
depends on. (The gatekeeper's own test reported 4,150 of 4,160 on their grid;
mine is 27,150 of 27,439 on the r5 grid. The two are different grids and the
agreement is in kind, not in count; I ship only my own number.)

**The condition is already an assumption of the package.** H2 states "a monotone
step `S` satisfying `S(0)=0`, `S(1)=1` and `0 <= S <= 1`" -- verbatim in the
payload at `payload_src_r3.tex` line 27, and in the H2-clarification record at
`proposal-r3.md` L334, carried into the corrected passage at `proposal-r4.md`
L370-376. Every pack step, the gatekeeper's `A` (0.93, `A(1) = 0.93`) and `B`
(0.70) satisfy it, so the r5 sentence "so do the gatekeeper's `A` and `B`"
remains true. Correction 1 therefore records an existing hypothesis rather than
adding one, which is why it changes no claim, no constant and no scope.

**The correction applied (gatekeeper snippet 1, verbatim), at both sites.**
Site A, the (star) definition (r5 L276-278), replaced by:

```
Subclass (star):
`S(0) = 0`, `S` nondecreasing, `0 <= S <= 1` on `[0,1]` (the range condition
H2 already assumes; the left-end identity below is `|1 - S(u*)|` without it),
`M_1`-Lipschitz (`C^2` suffices, `M_1 = sup|S'|`).
```

Site B, the scope bullet (r5 L1258-1259), replaced by:

```
- **The exact-criterion derivation is on the subclass (star)** (`S(0)=0`,
  nondecreasing, `0 <= S <= 1`, `M_1`-Lipschitz); the range condition is what
  makes the left-end jump `1 - S(u*)` rather than `|1 - S(u*)|`.
```

The remainder of both r5 passages is kept unchanged. The phrasing choice
(the gatekeeper recommends recording the hypothesis over restating the identity
as `|1 - S(u*)|`) is mine to make; see R6-D1.

**What Minor 1 does not change.** No measured number, no hypothesis of the
package, no scope. The r5 sentence at L282 ("Every pack step lies in (star) ...
so do the gatekeeper's `A` and `B`") is true before and after.

### 2. Minor 2 (required): the `y_0`-integer gloss is not a biconditional

**What r5 said.** `proposal-r5.md` L362-363: "exact equality `J == Q` at
**689** settings -- exactly the `y_0`-integer settings".

**What I measured this round** (`record_check_321r6.py` section (1); the `y_0`
integrality test is exact rational arithmetic, `y_0 = n(1-c)/2 = n(100-ci)/200`,
integer iff `n(100-ci) % 200 == 0`, so it does not depend on float behaviour):

| quantity | count |
|---|---|
| settings scanned (H1 true, `delta_s >= 1`) | 27,439 |
| `J == Q` | 689 |
| `J < Q` | 26,750 |
| mathematically integer `y_0` | **704** |
| integer `y_0` and `J == Q` | 689 |
| integer `y_0` and `J != Q` | **15** |
| non-integer `y_0` and `J == Q` | 0 |
| float-integral `y_0` and `J == Q` | 683 |
| integer `y_0`, not float-integral, and `J == Q` | 6 |

Asserted: `704 = 689 + 15`; `689 = 683 + 6`; no non-integer-`y_0` setting gives
`J == Q`. The 15 are listed individually in the capture; in every one the float
`y_0` sits **below** the integer (15 of 15; gaps `1.776e-15` to `1.421e-14`,
e.g. `n=50, c=0.56`: `y_0 = 10.999999999999998`), `floor` drops a site, `u*`
lands within `2.22e-16` of `1` (measured maximum over the 15), and
`J = 1 - S(1) = 0.05` to float precision (measured `0.04999999999999993` and
`0.050000000000000044`) while `Q` keeps the conservative value. `delta_s = cn`
is not exactly representable at all 15 (asserted against the exact rational
`cn`), so this is the same float evaluation of `y_0 = n/2 - (cn)/2` that
produces the branch-shift corners -- which need `y_0` integral *and*
`delta_s` inexact -- with the rounding reversed: there the float lands an ulp
above the integer and `floor` is right, here it lands below and `floor` drops a
site.

Per-setting assertions on the 15: **none is an exact-vs-measured disagreement**
(`ef == mf` at all 15). Breakdown: **1** has `J <= bound` (`n=50, c=0.56`, a
conservative-only fire -- inside the 445, as `review-r5.md` records) and **14**
have `J > bound`, where both criterion forms fire and the shifted stencil's
measured sup also exceeds the bound, so criterion and measurement agree. The
gatekeeper's supporting parenthetical "all have `J <= bound`" therefore holds at
1 of the 15; the correction wording does not use it and the "2 corners" count is
unaffected either way. Recorded as a measured refinement of a supporting
remark, not as a finding against the researcher (same standing as the
`review-r4.md` snippet-1 ruling below).

**The correction applied (gatekeeper snippet 2, verbatim).** r5 L362-364
replaced by:

```
- exact equality `J == Q` at **689** settings -- the `y_0`-integer settings at
  which the float `y_0` does not fall a few ulps below the integer (of the 704
  integer-`y_0` settings on the grid, 15 do, and none of the 15 is an
  exact-vs-measured disagreement);
```

The following r5 sentence is kept unchanged: "independently, **8 of the 12**
pack-grid settings have `y_0` integer ... confirming the snippet's claim;
`J < Q` at 26,750".

### 3. Minor 3 (required): the A/B construction counts are survivor counts

**What r5 said.** Two sites read "it fails at 9 of the 12 settings tested on the
pack grid (construction-dependent: 2 of 15 for `A`, 0 of 15 for `B`)":
`proposal-r5.md` L730-731 (supersession list item 6) and L1252-1253 (the
special-instructions scope bullet). Under the parallel reading the parenthetical
asserts that `A` fails at 2 of 15 and `B` at 0 of 15, and "0 of 15 for `B`" is
false in a failure frame.

**The trace, asserted verbatim this round.** `review-r4.md` L70:
"`A` fires at **13 of 15** (worst ratio 25.70), `B` at **15 of 15** (worst ratio
**220.43**), the researcher's step at **9 of 12** (worst 2.3512 at
`n=256,c=0.25`)." -- fire counts. `review-r4.md` L186: "The survivor count is
construction- and grid-dependent -- 3 of 12 for the researcher's step, 2 of 15
for my `A`, 0 of 15 for my `B`" -- survivor counts. `record_check_321r6.py`
section (4) asserts both fragments by substring and asserts `15 - 13 = 2`,
`15 - 15 = 0`, `12 - 9 = 3`. `proposal-r4.md` contains no "of 15" counts at
all, so the mixing is new in r5, as the gatekeeper records.

**The correction applied (gatekeeper snippet 3).** Site A, r5 L1252-1253:

```
  non-gluing step: it fails at 9 of the 12 settings tested on the pack grid
  (construction-dependent fire counts: 13 of 15 for `A`, 15 of 15 for `B`,
  i.e. 3, 2 and 0 survivors), and the exact
```

Site B, r5 L730-731, the gatekeeper's replacement
`construction-dependent fire counts: 13 of 15 for \`A\`, 15 of 15 for \`B\`,
gatekeeper r4`, plus the same survivor complement so both sites carry one frame
and the same three complements (the dispatch asks for the survivor counts to be
labelled at both sites; the gatekeeper's site-A text already carries them):

```
   qualification "(L1) does not fail for every non-gluing step" is unchanged
   (9 of 12 on the pack grid; construction-dependent fire counts: 13 of 15 for
   `A`, 15 of 15 for `B`, i.e. 3, 2 and 0 survivors, gatekeeper r4);
```

**The two carried sites, re-stated with the same explicit labelling** so that
all four sites in the record read consistently (r5's L456-458 and L601-603):

- r5 L456-458 (the `check_321r4_m1.py` wording note) reads "the PC-9c fire
  count (9 of 12, construction-dependent, and the gatekeeper's own counts 2 of
  15 for `A` and 0 of 15 for `B` are consistent with it)". r6 states it as:
  "the PC-9c fire count (9 of 12; the gatekeeper's constructions fire at 13 of
  15 for `A` and 15 of 15 for `B`, i.e. 3, 2 and 0 survivors -- the same
  construction- and grid-dependence) is a measured count, not a consequence of
  the sentence."
- r5 L601-603 already states them correctly ("the survivor counts are
  construction- and grid-dependent (3 of 12 for the pack step, 2 of 15 for `A`,
  0 of 15 for `B` -- gatekeeper r4)"); r6 keeps that sentence unchanged.

### 4. Trivial (a) (suggested; applied): the witness `delta_s`

`proposal-r5.md` L417 gives `delta_s = 25.1` for the witness `n=38, c=0.66`
alongside `y_0 = 6.46` and `y_1 = 31.54`, which are mutually inconsistent
(`31.54 - 6.46 = 25.08`). Exact rational arithmetic this round:
`0.66 x 38 = 627/25 = 25.08`, `y_0 = 6.46`, `y_1 = 31.54`, `y_1 - y_0 = 25.08`,
all asserted in `record_check_321r6.py` section (3). The float builder gives
`y_0 = 6.459999999999999`, `y_1 = 31.54`, `delta_s = 25.080000000000002`, and
the six printed values are re-confirmed to `5e-10`:
`u* = 0.978468900`, `J = 0.052310277`, `bound = 0.055821372`,
`Q = 0.056172003`, `sup = 0.055707270`, `m = 4`, with H1 (`m+1 = 5 < 6.46`,
`n-m-2 = 32 > 31.54`) and the inequalities `J <= bound < Q`, `sup < Q`.
Correction: `delta_s = 25.08` at that site; the rest of the parenthetical is
unchanged.

### 5. Trivial (b) (researcher choice; decided): claim row 11's class

`proposal-r5.md` L645 carries row 11 as "established measurement", the
gatekeeper's r4 verbatim class, while overlapping row 21 (L655) carries
"established derivation and measurement" for the same statement family. r5
*derives* the iff in "Research and reasoning" 1 and the gatekeeper re-derived it
from first principles at r5 ("I re-derived the direction from first principles
and the conservative form is necessary but not sufficient"; and the component
classification: "I independently confirmed ... the 'only if' direction").

**Decision: align row 11 to row 21's class, "established derivation and
measurement".** Justification: the class labels are this package's own evidence
taxonomy, the derivation exists and is in the record, the gatekeeper has
independently confirmed it, and two rows describing overlapping statements
should not carry different classes for the same evidence. The alignment records
evidence the package already has; it asserts nothing new. This is **not** a
manuscript status, priority or completion-classification change: it is a cell in
this package's claim table, and no CLAUDE.md rule 2 item is touched. See R6-D5
for the rejected alternative.

### 6. The `review-r4.md` snippet-1 reversal (resolved at r5; no action)

`review-r5.md` records that its own `review-r4.md` snippet 1 was internally
inconsistent -- it quoted the correct inequality `1 - S(u*) <= 1 -
S(1 - 1/delta_s)` and then concluded the conservative form "is sufficient to
predict failure but not necessary", the reverse of what the quoted inequality
yields -- and rules that this is **gatekeeper-side imprecision, NOT
`PRIOR-CLAIM-ERROR`**, for three independent reasons (`chapters/` clean and
package 321 never integrated; the wording never reached the payload; r4's
verdict was ACCEPT WITH REQUIRED REVISIONS and the reversed sentence was a
*proposed* markdown record note). The researcher's correction stands and the
shipped wording at r5 L315-334 ("necessary but not sufficient") is confirmed
correct at r5 by first-principles re-derivation and by my 27,439-setting scan
(0 exact-only fires, 445 conservative-only fires -- all four fire-class counts
21,446 / 0 / 445 / 5,548 and both disagreement counts 2 and 447 reproduced and
asserted again this round inside `record_check_321r6.py` section (1)). **Nothing further is required; r6 carries the corrected direction
unchanged.**

### 7. What round 6 does not change (carried-forward established results)

`Psi_p = 4.250273`, `Psi_q = 50.461741`, `Psi = 54.712015`; `K = 40 M_1 +
4 M_2`; `A = K/(2c)`; the envelope `|G(q)| <= A n/q^2`; the threshold `n >= 3`;
the closed form of `C_2`; the reflection identity; the collar-end decomposition
(L1)-(L5); the dichotomy statement; the closing scope sentences. **The r3 -> r4
payload delta is 0 B, the r4 -> r5 delta is 0 B, and the r5 -> r6 delta is 0
B.** No r1-r5 script or capture is modified; the only new files are
`record_check_321r6.py`, `out-record-r6.txt`, `out-pins-r6.txt` and this
document.

The established results the gatekeeper verified at r3/r4/r5 carry forward with
their classes unchanged, including: the vanishing of the lattice-end data and of
the Abel boundary terms follows from H1 alone, for any step (measured at
1,029 + 52 settings, all exactly `0.0`, plus PC-9a at 42 settings including the
non-gluing step); **(L1) is sharp on the stated class** (worst ratio 1.000000,
equality on the linear step) and **is what the gluing conditions buy** (0
violations in 5,840 gluing settings; with `S(1) < 1` the jump tends to
`1 - S(1) > 0` while `M_1/delta_s -> 0`); **both gluing conditions are
load-bearing, one per collar end** (`S(1)=1` serves the left end; `S(0)=0`
serves the right end -- the gatekeeper's `R(t) = 0.2 + 0.8(3t^2 - 2t^3)` test
fails (L1) at 15/15 with the argmax at the right end in every case, 0 at the
left); `||h||_inf <= 1` uses `0 <= S <= 1` (dropping it: `||chi||_inf =
2.9999`) and `TV(chi) <= 1` uses monotonicity (dropping it: `TV = 1.9877`); the
per-step `K` values (40.000 / 84.000 / 98.095) and the `A = K/(2c)` arithmetic;
the survivor counts are construction- and grid-dependent (3 of 12 for the pack
step, 2 of 15 for `A`, 0 of 15 for `B` -- gatekeeper r4, fire counts 9 of 12,
13 of 15 and 15 of 15); the exact collar-end criterion and the conservative
form's necessity without sufficiency; the two floating-point branch-shift
corners as artifacts. Round 6 changes none of these and adds no new mathematics.

---

## Disposition of the round-5 findings

| Finding | Severity | Gatekeeper's required action | Round-6 disposition | Where |
|---|---|---|---|---|
| **Minor 1** | Minor, wording only | State the range condition: add `0 <= S <= 1` to the (star) definition and to the scope bullet; the gatekeeper recommends that phrasing over restating the identity as `|1 - S(u*)|` | **APPLIED, gatekeeper wording, both sites verbatim**; the condition is H2's existing assumption (`payload_src_r3.tex` L27; `proposal-r3.md` L334), so no new hypothesis; independently re-tested (`S(t)=2t`: 27,150 of 27,439 disagreements; in-range controls 1 and 2) | "Research and reasoning" 1; R6-D1 |
| **Minor 2** | Minor, wording only | Qualify the "exactly the `y_0`-integer settings" gloss with the 15 / 704 / 689 breakdown | **APPLIED, gatekeeper wording verbatim**; all three counts re-measured by my own exact-arithmetic scan, plus the 683 + 6 decomposition and the per-setting assertion that none of the 15 is an exact-vs-measured disagreement | "Research and reasoning" 2; R6-D2 |
| **Minor 3** | Minor, wording only | Label the A/B counts at both sites, as fire counts (13 of 15, 15 of 15) with the survivors labelled, or as survivor counts with the frame explicit | **APPLIED in the fire-count frame at both required sites, with the survivor complements 3, 2 and 0 labelled at both**; the two carried sites re-stated with the same explicit labelling; both `review-r4.md` source fragments asserted verbatim | "Research and reasoning" 3; R6-D3 |
| **Trivial (a)** | Trivial, suggested | `delta_s = 25.08` instead of `25.1` | **APPLIED**; exact rational arithmetic `0.66 x 38 = 627/25 = 25.08` and `31.54 - 6.46 = 25.08` asserted; all six witness values re-confirmed | "Research and reasoning" 4; R6-D4 |
| **Trivial (b)** | Trivial, researcher choice | Align row 11 to row 21's class, or leave the r4 verbatim class | **DECIDED: aligned** to "established derivation and measurement"; the iff is derived in the record and independently confirmed by the gatekeeper at r5; no claim changes; not a manuscript label | Claim classification row 11; "Research and reasoning" 5; R6-D5 |
| `review-r4.md` snippet 1 reversed | Recorded, NOT a finding against the researcher; NOT `PRIOR-CLAIM-ERROR` | None (gatekeeper-side imprecision) | **NO ACTION**; the corrected direction ("necessary but not sufficient") is carried unchanged and was re-confirmed inside this round's scan | "Research and reasoning" 6 |
| r5 blockers/majors: none. M-1, m-1, m-A, m-B, m-C closed at r4/r5; all earlier findings closed, none reopened | -- | -- | Round 6 reopens none and changes no payload byte | `review-r5.md` |

**Open at r5: 0/0. Open at r6: 0/0.** Every r5 finding is dispositioned above;
no finding is ignored and none is deferred.

---

## Claim classification

Rows 1-20 are the r5 table, carried with one label alignment (row 11, Trivial
(b)); row 21 is unchanged from r5. Classes of rows 1-10, 12-20 are unchanged.
No claim, constant, hypothesis or scope changes this round.

| # | Claim | Class |
|---|---|---|
| 1 | Closed form `C_2 = (1/2)Tr(Xi^2) - (1/2)Tr(D^{1/2} Xi D^{-1/2} Xi)`; hypotheses real antisymmetry of `Xi` and positive definiteness of `D` | established identity (re-derived and confirmed by the gatekeeper at r2 and r3) |
| 2 | Reflection identity `G(2(n+1)-q) = (-1)^{m+1} G(q)` | established identity; measured to `6.79e-13` at every `q` of 16 settings (PC-8a) |
| 3 | Exact discrete identity `D^2(h^2) = (Dh)^2 + (Dh[y+1])^2 + 2 h[y+1] D^2 h` | established identity |
| 4 | Weight estimates U-L2, U-L3, reflected `T_{2(n+1)-r} <= r^5 theta^4/32` | established; re-measured at `/32` with ~10x margin |
| 5 | Convergence of `Psi_p`, `Psi_q` | established |
| 6 | (L1)-(L5) collar-end decomposition, `||D^2 chi||_1 <= (M_2+8M_1)/delta_s`, `K = 40M_1+4M_2` | **established derivation** (r3), independently re-derived by the gatekeeper at r3 and re-asserted at 40 settings (PC-9g) |
| 7 | `|E| <= 4` is tight (`max |E| = 4` attained) | established, measured by the gatekeeper at 690 settings |
| 8 | The round-2 inequality `||D^2h||_1 <= 2M_2/delta_s` is false on `S(t)=t` | established counterexample; measured `4/delta_s` against a bound of `0` |
| 9 | **The vanishing of the Abel boundary terms follows from H1 alone, for any step** | **established derivation and measurement.** Inequality chain `m <= y0`, `m+1 <= y0`, `n-m-2 >= y1`, `n-m-1 >= y1` implied by H1; measured exactly `0.0` at 42 settings including a non-gluing step (PC-9a); gatekeeper r3/r4: 1,029 + 52 settings, all exactly `0.0` |
| 10 | **`S(0)=0, S(1)=1` are load-bearing for (L1), the collar-end first-difference bound, and through it for `||Dh||_inf <= 2M_1/delta_s` and the `8M_1` term** | **established derivation and measurement (evidence cell corrected at r5, carried).** `sup|D chi| >= 1 - S(u*)`, the exact left-end jump, with `1 - S(u*) <= 1 - S(1-1/delta_s)` (equality iff `y_0` integer); fails at 9 of 12 non-gluing settings; exact at `n=256, c=0.25`: `0.051434` vs `0.021875` (PC-9b/9c/9d/9e). Both gluing conditions load-bearing, one per end (gatekeeper r4: `R(t)` fails 15/15, right end) |
| 11 | `(L1)` fails iff `1 - S(u*) > M_1/delta_s`, `u* = (y_1 - (floor(y_0)+1))/delta_s in [1-1/delta_s, 1)` (exact, on subclass (star) **with the range condition `0 <= S <= 1`**); at a narrow collar it can survive for a non-gluing step | **established derivation and measurement** (r6: aligned from the r4 verbatim class "established measurement"; the form is derived in "Research and reasoning" 1 by first-difference classification plus the mean value theorem, independently re-derived by the gatekeeper at r5, and cross-checked at 27,439 settings; the conservative `1-1/delta_s` form agrees on the reported grid) |
| 12 | `||h||_inf <= 1` needs `0 <= S <= 1`; `TV(chi) <= 1` needs monotonicity | established and measured (PC-9f, 12 settings; `TV(chi) = 1.000000` for both steps) |
| 13 | `C_2(n) <= A^2 Psi` for `n >= 3` on the stated class | **conditional result**: conditional on H1-H3 as stated (compact support, `C^2` monotone step with `S(0)=0, S(1)=1, 0<=S<=1`, strictly interior collar at fixed physical width) |
| 14 | The literal reading of the M-A clause fails | established measurement (PC-8c); the review's exact factor `184.9` is **not** reproduced by my construction and is construction-dependent (gatekeeper r3, m-2) |
| 15 | (L6) `K = 32M_1 + 4M_2` | conjectural refinement of a constant; **recorded, not shipped, not asserted in the payload** |
| 16 | The 400-point table step is `C^2` | **false as stated**; it is `C^2` only up to the table (`m10`), and (L2) is not asserted for it |
| 17 | One integration by parts makes the U-P1 constant infinite on both diagonals | established (about the method's constant, not about `C_2`) |
| 18 | `C_2` converges to a continuum value | **unresolved**; not claimed |
| 19 | The limit is identified | **unresolved**; not claimed |
| 20 | Anything about Problem A's target | **unresolved**; nothing here closes it |
| 21 | The conservative form `1 - S(1-1/delta_s) > M_1/delta_s` is necessary but not sufficient for (L1) failure; on every disagreement setting (`f > 0`, conservative bound above `M_1/delta_s`) every first-difference component of `sup|D chi|` is strictly below `1 - S(1-1/delta_s)`, so the r4 L286 lower bound fails there; the two exact-vs-measured disagreements of the r5 grid are floating-point branch-shift artifacts at equality settings, not criterion failures | **established derivation and measurement** ("Research and reasoning" 1 at r5: component classification; 27,439 settings: 0 exact-only, 445 conservative-only, 2 corners analyzed; 447 L286 witnesses (H1-true grid; 469 without the H1 filter) with example `n=38, c=0.66`) |

No citation is shipped in this payload; there are no new BibTeX entries, so
`scripts/citecheck.py` has nothing to check and I make no claim of having
checked any literature record this round. The r3 certificate reported
`undefined citations: 0` and `bibtex Warning--: 0`; round 6 ships no new payload
bytes, so that certificate is unchanged and need not be re-run for these record
corrections.

---

## Proposed changes

**No manuscript change is proposed or made by round 6.** Round 6 is a record
correction to this package's own document. The integration target is exactly the
one round 3 specified, round 4 re-verified, the gatekeeper accepted at r4 and
re-confirmed at r5, unchanged in every byte:

**One file, one contiguous block.** `chapters/appH-microscopic-proofs.tex`,
inserted immediately before the unique anchor

```
\paragraph{Overall sign of the tree-level transfer of the quartic term on a constant background (not closure).}
```

which occurs exactly once (byte 469775, line 3167) and is preceded by a CRLF
blank line. After the splice the anchor moves to line 3208 and the payload
occupies POST lines 3167-3207.

**This is a replacement of the round-2 payload block, not an addition.**
Package 321 was never integrated, so no r2 text exists in the manuscript. The
integrator splices `payload_src_r3.tex` (canonical CRLF, 6,893 B) in place of
the r2 block; the r2 block must not also be spliced.

**Payload identity, confirmed this round -- the payload is unchanged and
byte-identical to the certified pins:**

```
PRE  chapters/appH-microscopic-proofs.tex   1,804,399 B  ca2732c748b4580af5df33ccd8143958d9c2dbd923dd78c1994b98da58f97aa4
SRC  payload_src_r3.tex     LF     6,850 B  8e71c16d714f19a78a4030f3bbe0fe5a93231eae0cae8eef8baa1bb7093c7c22
INS  canonical CRLF              6,893 B  ca4d0ed55c6d1e0ed6c17869b5eb0c1a9ca1b8deb415edde50c291b9eb602ffd
                                          sha1 4282fc053025101d23db92e15f7aa8102fb353cb   CRLF 41
POST appH-spliced-r3.tex    1,811,292 B  21f9e9562a6068368bf5aae228d3f5394356c1634b52a67d861bd0d1a3e70083
                                          sha1 f4f130e1afbcb35ac0be1d6b03c934ebee9630f4
```

`INS` was recomputed by me from the LF source through the kit's own
`to_crlf_payload`, and `POST` recomputed through the kit's `splice_before` (and
by slicing); both match the pins and `PRE + INS = POST` exactly
(1,804,399 + 6,893 = 1,811,292; CRLF 10,795 + 41 = 10,836; backslash delta 468).
The spliced file on disk is byte-identical to the recomputed splice. The
passage-by-passage account of which sentences are kept and which are replaced is
in `proposal-r3.md` "Proposed changes" items 1-10 and is **unchanged**, because
no payload byte changes.

**Passages of `proposal-r5.md` superseded by this document** (markdown record
only; no manuscript text; r5 itself is not edited):

1. the (star) definition at r5 L276-278 -- takes the range condition
   ("Research and reasoning" 1, site A);
2. the `J == Q` gloss at r5 L362-364 -- qualified with the 704 / 15 / 689
   breakdown (same section 2);
3. the A/B counts at r5 L730-731 and L1252-1253 -- restated in the fire-count
   frame with the survivor complements labelled (same section 3);
4. the witness `delta_s` at r5 L417 -- `25.08` instead of `25.1` (same section
   4);
5. claim row 11 at r5 L645 -- class aligned to "established derivation and
   measurement", claim cell extended with the range condition (Claim
   classification row 11; R6-D5);
6. the `check_321r4_m1.py` wording note at r5 L456-458 -- re-stated with the
   fire and survivor counts explicitly labelled (same section 3);
7. the r5 reproduction-pack witness one-liner and its expected output --
   superseded by the r6 one-liner, which prints `ds=25.08` and the exact
   rational value (Verification scripts).

Everything else in `proposal-r5.md` stands, including the m-A derivation and
its direction correction, the m-B enumeration and verbatim notes, the m-C teeth
description, the exact-criterion derivation and the two-corner analysis, the
claim rows 1-10 and 12-21, the ranked avenues, the integration target and the
scope limits.

**Right-margin discipline.** Not engaged this round: no new manuscript text is
proposed, and the r3 certificate scan reported `Overfull hbox: total 1, > 2.0pt
0, max 0.245pt` for the whole book with this payload spliced. No inline formula
in the payload exceeds 90 bytes (kit guard `long-inline`, `max_inline=90`,
CLEAN; longest inline body 66 bytes, measured by the gatekeeper at r3).

---

## Verification scripts

All under `proposals/321-a-c2-spectral-bound/`. Run from the repository root.
Every script inserts its own directory into `sys.path`, so `-I` is safe.

**New this round (one script; no existing script is modified):**

| Script | What it checks | Output |
|---|---|---|
| `record_check_321r6.py` | The three record corrections, every number from my own run. (0) asserts the eight pins recorded in `proposal-r5.md` / `review-r4.md` plus `proposal-r5.md` (size 86,371 and hash prefix `5a50ba3193f3302e`, as pinned by `review-r5.md`) and records `review-r5.md` (25,602 B) -- so the round-6 checks are not self-referential; (1) Minor 2: the 27,439-setting scan with exact-arithmetic `y_0` integrality, asserting 689 / 26,750 / 704 / 689+15=704 / 0 non-integer-`y_0` equalities / 683+6=689, listing the 15 individually and asserting per setting that none is an exact-vs-measured disagreement; (2) Minor 1: `S(t)=2t` on the same grid (asserting > 50% disagreement) against the two in-range controls (asserting <= 2 and == 2); (3) Trivial (a): exact rational `0.66 x 38 = 627/25 = 25.08`, `31.54 - 6.46 = 25.08`, and the six witness floats to `5e-10`; (4) Minor 3: the `review-r4.md` L70 and L186 fragments asserted by substring and `15-13=2`, `15-15=0`, `12-9=3` | `out-record-r6.txt` |

Re-used unchanged this round: `pin_check_321r5.py` (re-run; 42 pins, 0
mismatches; PRE/INS/POST recomputed through the kit) -> `out-pins-r6.txt`;
`criterion_check_321r5.py` (not re-run: its output is pinned and its content is
carried; every count it prints is reproduced inside `record_check_321r6.py`).

### Reproduction pack (round 6)

Exact re-run commands and the invariant output each must produce.

```
cd <repo root>

python -I -B proposals/321-a-c2-spectral-bound/record_check_321r6.py
#   rc = 0; output byte-identical to out-record-r6.txt.  Invariants, in order:
#   (0) eight "MATCH" lines against the pins recorded in proposal-r5.md and
#       review-r4.md (criterion_check_321r5.py 10,108 B; explore_321r2.py
#       14,976 B; mc_321r3.py 20,333 B; out-criterion-r5.txt 4,439 B;
#       out-pins-r5.txt 8,651 B; payload_src_r3.tex 6,850 B;
#       pin_check_321r5.py 14,818 B; review-r4.md 42,588 B), then
#       proposal-r5.md 86,371 B 5a50ba3193f3302e... (size + prefix as pinned by
#       review-r5.md) and review-r5.md 25,602 B 9dc45145... recorded.
#   (1) 27,439 settings; J == Q at 689; J < Q at 26,750; fire classes both
#       21,446 / exact-only 0 / conservative-only 445 / neither 5,548 and
#       disagreements 2 and 447 (all asserted: the r5 headline counts
#       reproduce); integer-y_0 704;
#       integer-y_0 with J == Q 689; integer-y_0 with J != Q 15;
#       non-integer-y_0 with J == Q 0; float-integral with J == Q 683;
#       integer-but-not-float-integral with J == Q 6.  The 15 listed
#       individually, all with the float y_0 below the integer, each with
#       J <= bound OR (J > bound with both forms firing and the measurement
#       agreeing) -- asserted per setting as ef == mf.  Measured split:
#       1 with J <= bound, 14 with J > bound, 1 conservative-only.  Gap range
#       1.776e-15 .. 1.421e-14, max (1 - u*) = 2.22e-16, and delta_s = c*n not
#       exactly representable at 15 of the 15 (asserted against the exact
#       rational c*n).
#   (2) S(t) = 2t: 27,150 of 27,439 exact-form disagreements (asserted > 50%);
#       controls S(t) = 0.9t: 1 (asserted <= 2), identified as n=25, c=0.28
#       (y_0 = 9.0, delta_s = 7.000000000000001, J = 0.22857142857142865 >
#       bound = 0.12857142857142856 = the measured sup; y_0 integral and
#       delta_s inexact, both asserted); pack step: 2 (asserted == 2).
#   (3) exact: delta_s = 627/25 = 25.08; y_0 = 6.46; y_1 = 31.54;
#       y_1 - y_0 = 25.08; the r5 "25.1" is the %.1f rendering.  Float builder:
#       u* = 0.978468900, J = 0.052310277, bound = 0.055821372,
#       Q = 0.056172003, sup = 0.055707270, m = 4, H1 true, J <= bound < Q,
#       sup < Q (all asserted).
#   (4) review-r4.md L70 contains "A` fires at **13 of 15**" and "B` at
#       **15 of 15**"; L186 contains "3 of 12 for the researcher", "2 of 15 for
#       my `A`" and "0 of 15 for my `B`" (all asserted); 15-13 = 2, 15-15 = 0,
#       12-9 = 3 (asserted).
#   Final line: "ALL ROUND-6 RECORD CHECKS COMPLETE".
#
#   Teeth: every count is printed from loop counters or computed from exact
#   rationals, never hardcoded (the m-C lesson); the pin assertions fail on any
#   byte drift; the per-setting ef == mf assertion fails on the first
#   exact-vs-measured disagreement among the 15; the delta_s-inexactness
#   assertion fails if any of the 15 has an exactly representable collar width;
#   the S(t)=2t control fails if the range condition turns out NOT to be
#   load-bearing, and the S(t)=0.9t control fails if its single disagreement is
#   not the identified float corner.

python -I -B proposals/321-a-c2-spectral-bound/pin_check_321r5.py
#   rc = 0.  Invariants: "=> 52 files listed: 42 pins asserted, all MATCH;
#   10 reported without prior pins." and the final "ALL PIN CHECKS PASS"
#   (0 mismatches).  The 10 PIN-NONE files are criterion_check_321r5.py,
#   out-criterion-r5.txt, out-pins-r6.txt, out-record-r6.txt,
#   pin_check_321r5.py, proposal-r5.md, proposal-r6.md, record_check_321r6.py,
#   review-r4.md and review-r5.md -- all round-5/6 artifacts and review records
#   that predate the r4 pin table.  (An earlier run before this document
#   existed listed 51 files and 9 PIN-NONE; the assertion set of 42 pins and
#   every other invariant are the same.)
#   Why 52 and not the folder's 53 regular files: pin_check_321r5.py line 129
#   excludes its own output name (OUT = out-pins-r5.txt) from the listing, so
#   the round-5 capture is the one folder file never listed.  Its pin is
#   asserted instead by record_check_321r6.py section (0) -- 8,651 B
#   a4610e69..., byte-identical to the value proposal-r5.md recorded.  The
#   folder also holds a __pycache__ directory (7 regenerable .pyc files left by
#   earlier runs of the package scripts without -B); the pin script lists only
#   regular files directly in the folder, so those sit outside both the record
#   and the listing.  They are bytecode caches, not record artifacts, and are
#   left in place.
#   (2) PRE 1,804,399 B ca2732c7...; anchor once at byte 469775 (line 3167),
#       preceded by a CRLF blank line; SRC 6,850 B 8e71c16d...; INS 6,893 B
#       ca4d0ed5...; POST 1,811,292 B 21f9e956..., byte-identical to
#       appH-spliced-r3.tex on disk; PRE + INS = POST; CRLF 10,795 + 41 =
#       10,836; payload once in POST at lines 3167-3207, anchor at line 3208.
#   (3) census: Status 11/11, Priority 11/11, Completion 11/11, CRITICAL PATH
#       12/12 (delta 0); PROGRAMME CONDITIONAL 102 -> 103 (delta +1);
#       payload-level: PROGRAMME CONDITIONAL 1, \label 0, \cite 0.
#
#   Capture artifact to expect, documented not hidden: out-pins-r6.txt appears
#   in its own listing at 0 B with the empty-file hash e3b0c442..., because the
#   shell redirection creates the file before the script reads the directory.
#   Reproduction of the check that this is the ONLY effect:
#     mkdir -p /tmp/p321r6 && python -I -B proposals/321-a-c2-spectral-bound/pin_check_321r5.py > /tmp/p321r6/pins-outside.txt 2>&1
#     diff proposals/321-a-c2-spectral-bound/out-pins-r6.txt /tmp/p321r6/pins-outside.txt
#   Expect exactly one differing line, the out-pins-r6.txt row: at 0 B / e3b0c442...
#   in the in-folder capture, at the file's then-current size and hash in the
#   outside-folder run.  All 42 MATCH lines, the PRE/INS/POST block and the final
#   ALL PIN CHECKS PASS block are identical.  Verified this round at both the
#   51-file stage and, after the last edit to this document and the final pin
#   re-run, at the shipped 52-file stage.  No hash of out-pins-r6.txt is quoted
#   here because quoting it would change this file, which the capture records.

python -I scripts/payload_kit.py selftest
#   expect: SELFTEST PASS (23 positive controls fired; splice/replace/bib
#   invariants hold)

# Witness recomputation for the corrected L417 parenthetical (run from the repo
# root).  This is the r5 one-liner with ds rendered %.2f and the exact rational
# value printed:
python -B -c "import sys,math,numpy as np; sys.path.insert(0,'proposals/321-a-c2-spectral-bound'); from mc_321r3 import _collar, compact_chi_step, m_of; from fractions import Fraction; n,c=38,0.66; y0,y1,ds=_collar(n,c); m=m_of(n,0.1); us=(y1-(math.floor(y0)+1))/ds; S=lambda t: 0.9*t*t*(3-2*t)+0.05*t; J=1-S(us); Q=1-S(1-1/ds); b=1.4/ds; chi,_,_,_=compact_chi_step(n,c,S); sup=float(np.abs(np.diff(chi)).max()); print('n=%d c=%.2f y0=%.2f y1=%.2f m=%d ds=%.2f exact=%s u*=%.9f J=%.9f Q=%.9f bound=%.9f sup=%.9f  sup<Q:%s  J<=bound<Q:%s  H1:%s' % (n,c,y0,y1,m,ds,Fraction('0.66')*n,us,J,Q,b,sup, sup<Q, J<=b<Q, m+1<y0 and n-m-2>y1))"
#   expect (verbatim, captured this round):
#   n=38 c=0.66 y0=6.46 y1=31.54 m=4 ds=25.08 exact=627/25 u*=0.978468900
#   J=0.052310277 Q=0.056172003 bound=0.055821372 sup=0.055707270
#   sup<Q:True  J<=bound<Q:True  H1:True
```

**Carried from earlier rounds, unmodified and not re-run this round:**
`check_321r4_m1.py`; `make_payload_src_r3.py` and `make_payload_r3.py` (the
latter **must** be run from a copy outside the repository if re-run at all,
since it writes `payload_src_r3.tex` into its own directory and that file is
pinned); `mc_321r3.py`, `ma_321r3.py`, `bound_321r3.py`, `verify_321r3.py`,
`explore_321r2.py`, `investigate_321r2.py`, `criterion_check_321r5.py`.

**The compile certificate does NOT need re-running for the round-6
corrections.** Reason (the gatekeeper's, at r4 and re-confirmed at r5): "PRE,
ANCHOR, INS and POST are all pinned and byte-verified, no script byte changed,
`chapters/` is clean, and the recorded certificate is complete". The recorded
certificate is `CERT PASS`, 0 undefined references, 0 undefined citations, 0
multiply defined, `bibtex Warning--: 0`, `Overfull hbox: total 1, > 2.0pt 0, max
0.245pt`, 712 pages, `git diff --check` rc=0 with the trailing-space control
FIRED. The payload bytes are identical to the certified ones (re-verified this
round), and round 6 changes no payload byte, no script byte and no manuscript
byte, so the certificate carries over byte-for-byte.

---

## Supersession record

**Convention.** Every r1-r5 file is kept byte-identical; they are pinned records
and control targets. `proposal-r5.md` is **not** edited in place: `review-r5.md`
pins it at `5a50ba3193f3302e...` / 86,371 B (re-verified live this round: size
and hash prefix match). `proposal-r4.md` is not edited in place either
(`review-r4.md` pins it at `36093e86...` / 69,567 B), and `proposal-r3.md` is
not edited either (`review-r3.md` pins it at `1cbabea8...` / 57,121 B). Round 6
is a new full document; the corrected passages are superseded by this file and
nowhere else. Every new script exists as a new `_r6`-tagged file.

Every table below records **both** hashes for every superseded file: the hash as
recorded in the earlier document that pinned it, and the live sha256 recomputed
this round. For every file the two are equal, which is the byte-identity claim.
The 42 r1-r4 pins are asserted by `pin_check_321r5.py` (re-run, 0 mismatches);
the r5 artifacts and `proposal-r5.md` are asserted by
`record_check_321r6.py` section (0) against the pins recorded in `proposal-r5.md`
and `review-r5.md`.

### Round-6 files (new)

| File | Bytes | sha256 |
|---|---|---|
| `record_check_321r6.py` | 20,059 | `9924fca4cdeb172cd3f9c6a567065d6f1bd355fde02dc261863ee5934a3c1f2d` |
| `out-record-r6.txt` | 11,109 | `4e3ea10fbd7040dfb97a75a34a732af76dfc0723931aa2c1aa1611cec820dc0b` (CRLF 138, bare LF 0, ASCII) |
| `out-pins-r6.txt` | (this round's re-run capture of `pin_check_321r5.py`, run last, after every other edit here) | (hash reported in the round-6 return message; it cannot be quoted in this file, because quoting it would change this file, whose final size and hash the capture itself records. The run lists itself at 0 B -- the documented artifact in the reproduction pack below) |
| `proposal-r6.md` | (this file) | (size and sha256 reported in the round-6 return message; the final capture records this file's bytes and hash as of the last pin run) |

### Round-5 files: pinned, byte-identical, superseded only by this document

| File | recorded (where) | live sha256 / bytes | Status |
|---|---|---|---|
| `proposal-r5.md` | `review-r5.md`: `5a50ba31...` / 86,371 | `5a50ba3193f3302e367546f5494fe4314e033d759e3ab8ebb29eb364eef98e34` / 86,371 | **byte-identical, never overwritten.** The seven passages listed in "Proposed changes" are **superseded by this document**; the rest stands |
| `review-r5.md` | -- (first pinned here) | `9dc451451b376f3000983e1ce75364a524cc37ed0bf667d803f53ba5c577d913` / 25,602 | gatekeeper record, untouched |
| `pin_check_321r5.py` | `proposal-r5.md` table: `0fb44717...` / 14,818 | `0fb44717bd466ae7b8dd113d9c438882ff2f7c966ac64229775e64e93f45f58d` / 14,818 | byte-identical; re-run this round, 42 pins 0 mismatches |
| `out-pins-r5.txt` | `proposal-r5.md` table: `a4610e69...` / 8,651 | `a4610e69031d1ddcf5b176d3dba621574b7a0158ae514fc4452b6034af9a2828` / 8,651 | byte-identical (CRLF 83) |
| `criterion_check_321r5.py` | `proposal-r5.md` table: `8acf1a81...` / 10,108 | `8acf1a81cba5c0502ee9df700cb821136b272e293f295c27c790ce3aa02370e1` / 10,108 | byte-identical |
| `out-criterion-r5.txt` | `proposal-r5.md` table: `2fb0d472...` / 4,439 | `2fb0d4726cca37de9bf2b62bb59e5a2ea154f1889596e0260341cc1ac0ff0b3b` / 4,439 | byte-identical (CRLF 63) |

### Round-4 files: pinned, byte-identical, superseded only by this document

| File | recorded (where) | live sha256 / bytes | Status |
|---|---|---|---|
| `proposal-r4.md` | `review-r4.md`: `36093e86...` / 69,567 | `36093e8646abd2bb1e367a9f96dcdce1555d25aa930576959ace593ff00a7f81` / 69,567 | **byte-identical, never overwritten**; superseded in the ten passages `proposal-r5.md` records, whose corrections round 6 carries |
| `review-r4.md` | `proposal-r5.md` table: `20690be5...` / 42,588 | `20690be55d984f1a87a5b996a564fdd2434586c7102fdb07ee1bfd11f4a30431` / 42,588 | gatekeeper record, untouched; L70 and L186 are the source of the Minor-3 counts |
| `check_321r4_m1.py` | r4/r5 tables: `4ffaeec0...` / 18,967 | `4ffaeec0f296a52b74b823dd08e4d3cbd44e0325258abd5415a1b0bad18c8993` / 18,967 | byte-identical; its L213-214 emitted criterion wording is superseded by the r5 record (R5-D5), carried by r6 |
| `out-check-r4.txt` | r4/r5 tables: `02036f94...` / 16,996 | `02036f946389b089cdd3b2374f9bdd8903ae7f4be9a73a7cbcc4122d37e524c1` / 16,996 | byte-identical (CRLF 246); its L112 records the superseded wording; not edited |

### Round-3 files: pinned, byte-identical, superseded only by this document

| File | recorded (where) | live sha256 / bytes | Status |
|---|---|---|---|
| `proposal-r3.md` | `review-r3.md`: `1cbabea8...` / 57,121 | `1cbabea8fb5040df943b121ad570500b0a1a020deb5e041cfaaed72ea61ad58c` / 57,121 | **byte-identical, never overwritten**; L56 and L331-333 / L643-650 superseded by `proposal-r4.md`; L334 is the H2 range-condition source cited in "Research and reasoning" 1 |
| `payload_src_r3.tex` | r3/r4/r5 tables: `8e71c16d...` / 6,850 | `8e71c16d714f19a78a4030f3bbe0fe5a93231eae0cae8eef8baa1bb7093c7c22` / 6,850 | **byte-identical. The integration payload. NOT superseded.** |
| `appH-spliced-r3.tex` | r3/r4/r5 tables: `21f9e956...` / 1,811,292 | `21f9e9562a6068368bf5aae228d3f5394356c1634b52a67d861bd0d1a3e70083` / 1,811,292 | **byte-identical. The POST the integrator splices. NOT superseded.** |
| `review-r3.md` | r4/r5 tables: `983f42b1...` / 38,959 | `983f42b12dc14fa6761d0a1a50083ab86b861ff22f32c49a9128fcc884269ab6` / 38,959 | gatekeeper record, untouched |
| `make_payload_src_r3.py` | r4/r5 tables: `e2444b00...` / 7,467 | `e2444b00199b8a53b547af18e877cc6e334860178a8cf2da16652d2c7f36efa7` / 7,467 | byte-identical. Its L33-35 comment carries the superseded round-3 attribution ("the boundary terms of the Abel summation vanish only if the collar glues"); superseded by the r5 record (R5-D2), not edited in place. The generator's output is unaffected. |
| `make_payload_r3.py` | r4/r5 tables: `323483c1...` / 10,303 | `323483c1c827f2048e7a1ddb8c3a621649be126cb5cd8b354aaaccebe2ca1020` / 10,303 | byte-identical |
| `mc_321r3.py` | r4/r5 tables: `37c37728...` / 20,333 | `37c37728aa6488e7f662d28fde034a0ca27a49df3ef9d4200c3223b9f270c667` / 20,333 | byte-identical |
| `ma_321r3.py` | r4/r5 tables: `c60ece14...` / 5,312 | `c60ece140144ae002311d48a29af8969f8544f6d8167ffa64af9fb2a78d3a1b2` / 5,312 | byte-identical |
| `bound_321r3.py` | r4/r5 tables: `4da2addd...` / 33,084 | `4da2addd283097fee12137dea04689adc3304f3f8d495ed256f8d413acce95a8` / 33,084 | byte-identical (m-5 recorded, not edited) |
| `verify_321r3.py` | r4/r5 tables: `22d42ce8...` / 28,186 | `22d42ce8f3efebbb7812abb6cf2ff26e59d74144c59fc85f8ad03d0fddcd2f7f` / 28,186 | byte-identical |
| `out-mc-r3.txt` | r4/r5 tables: `78a772c3...` / 8,787 | `78a772c34a2f5aec47cfa488d4a8f4692877e102ab03ae1fb98ed8c99f46fecd` / 8,787 | byte-identical |
| `out-ma-r3.txt` | r4/r5 tables: `e955ce01...` / 2,707 | `e955ce01827707e21f329ebb99bd90669b23cc90ad2d2c9f2e01d540cf5ca372` / 2,707 | byte-identical |
| `out-bound-r3.txt` | r4/r5 tables: `7d9a35fa...` / 26,057 | `7d9a35face3aff002e901bb8b5af2471e7e7d61c61f64841dd9873fd578d1e6d` / 26,057 | byte-identical |
| `out-verify-r3.txt` | r4/r5 tables: `d32bdf7e...` / 11,039 | `d32bdf7ece73c503a3b54414cdd52cbaf53a728cbd34bfa448a6471aa43f1276` / 11,039 | byte-identical |
| `out-verify-r3-offdefault.txt` | r4/r5 tables: `0dff399e...` / 10,933 | `0dff399e8d3bbdf09c53e1eea7f6df304cf20921d9d3e66bdda8cf67459ace17` / 10,933 | byte-identical |
| `out-explore-r3.txt` | r4/r5 tables: `3922298f...` / 9,116 | `3922298fdc5b92ec4dd473d3819d1d152157438ae1dd1f05c3e50792c2c9842b` / 9,116 | byte-identical |
| `out-investigate-r3.txt` | r4/r5 tables: `726e4a4b...` / 3,896 | `726e4a4bf615588528d8b2b1fdb3c8566f05e626897dc1d34c8bd64cea3433bc` / 3,896 | byte-identical |
| `out-payload-r3.txt` | r4/r5 tables: `3d21aea6...` / 3,841 | `3d21aea6bc033d18e9d711e0ef162d949d5c09c21969b1f8eff76a68394812c6` / 3,841 | byte-identical |

### Round-2 files: both hashes (recorded -> live), byte-identical

| File | recorded (r2 table, carried by r4/r5) | live sha256 / bytes | Status |
|---|---|---|---|
| `verify_321r2.py` | `a735f6ad...` / 21,950 (stale; superseded at r3) | `ff7e968f217352687182abb8d6121271e11e4f862f1beaa93cbf8c4aa562556e` / 22,027 | M-D closed at r3; the r2 row was stale, the live value re-pinned there and re-confirmed at r5 and r6 |
| `bound_321r2.py` | `ede6bf3c...` / 29,826 | `ede6bf3c73d4fd41709afe13cffe95752d72fdd75bbbacb697a3a15eca9d1672` / 29,826 | byte-identical; superseded by `bound_321r3.py` |
| `payload_src_r2.tex` | `50604627...` / 6,076 | `50604627cd72211abb0a11a0322c061f4f4b6a5e562b75870c32f4d2927c26a5` / 6,076 | byte-identical; superseded by `payload_src_r3.tex` |
| `make_payload_r2.py` | `73cc7f33...` / 3,041 | `73cc7f33d09940802cc06afefe35fa3e42af80ef4695e49bc25909338ab1b0b4` / 3,041 | byte-identical; superseded by `make_payload_r3.py` |
| `explore_321r2.py` | `3106efc3...` / 14,976 | `3106efc316a20e1d2c10f1c6243bb9f35463d47510c331b5c14f0deaf1e4044c` / 14,976 | byte-identical, **unchanged** (still imported through `mc_321r3` by `check_321r4_m1.py`, `criterion_check_321r5.py` and `record_check_321r6.py`) |
| `investigate_321r2.py` | `ff636171...` / 8,940 | `ff636171c9f5a343301d34bbfc5da2d52996996910eef534c5bd418dc6c6bd33` / 8,940 | byte-identical, **unchanged** |
| `appH-spliced-r2.tex` | `c7ccd143...` | `c7ccd143142fb61518a92744aeb4463e247f6a9e0e4fbac182a43673289d3367` / 1,810,518 | byte-identical; superseded by `appH-spliced-r3.tex` |
| `proposal-r2.md` | `091de3e9...` | `091de3e9535128a7db28c2a6eb045cd81cfb55dcdbe137f2bd28d90d3ba3b24a` / 59,293 | byte-identical, never overwritten |
| `review-r2.md` | -- | `944821cd3e6aebdc2fd24926965525095cbe4544a75056628acd61c6f2941f8b` / 39,152 | gatekeeper record, untouched |
| `out-bound-r2.txt` | -- | `822d3f66bbd6586e2cca9a0845bc91e9455c3b649c7277dd4e25ea9e838d3cec` / 23,380 | byte-identical |
| `out-verify-r2.txt` | -- | `4f526274e224af7695ca95a5dcec581e2a936387f3ac7d9fe20bc8e1d7856c27` / 9,225 | byte-identical |
| `out-verify-r2-offdefault.txt` | -- | `2e20df1d442ab4c1935a47116156e879e8436081d5174ed777d1dcc9a5e2379b` / 9,117 | byte-identical |
| `out-explore-r2.txt` | -- | `3922298fdc5b92ec4dd473d3819d1d152157438ae1dd1f05c3e50792c2c9842b` / 9,116 | byte-identical to `out-explore-r3.txt` (determinism) |
| `out-investigate-r2.txt` | -- | `726e4a4bf615588528d8b2b1fdb3c8566f05e626897dc1d34c8bd64cea3433bc` / 3,896 | byte-identical to `out-investigate-r3.txt` (determinism) |

### Round-1 files: byte-identical, untouched

`proposal-r1.md` `e2efcd533fbc87a3d01c8de55b65d9b412e54ac6e3bb25eb493cc96f2e26392b` /
31,061; `review-r1.md` `94f3de3b5236d5be4606725454c09b5a2433acb1ba81bb4fbc4e67ad1f9c4b76` /
36,100; `review-r1-provisional.md` `a734b20662bc930529efc21f5b20002e7b64827a01b657ed0442524f43b1a1de` /
30,464; `sme-consult-r1.md` `ccdc19bf6bb2115714abd53ca9f150554dccbe84bb74228330adbdc91e275e58` /
26,728; `explore_321.py` `cca2f1c072a0fc2c28abbc7f652778e7b00fd2473ca0f356ae58abb07228b264` /
7,190; `investigate_321.py` `592f4acdb40003050cc649cb0c8e3d99ea1c664d6b3f45062938b0e5f5bbd6bb` /
5,617; `verify_321.py` `52dc0d98d1e24f97cea290fcc61f69e60b0edcd810db8bcbb1e49e19b6a6e89b` /
12,050. All seven re-asserted by `pin_check_321r5.py` this round.

### Manuscript and report files (read-only this round)

`chapters/appH-microscopic-proofs.tex` (PRE) `ca2732c7...` / 1,804,399 B,
re-asserted; `chapters/ch17-agenda.tex` 40,850 B
`d21372c7cf796f05a6e8a86c01789332a26bbff1d603347e4444a07fe31f1ab6`, re-hashed
this round; `reports/ledger.md` (1,526,802 B, 9,932 LF) and
`reports/graph/frontier.yaml` are modified in the working tree by the
orchestrator's records (not by me; I made no write outside this proposal
folder); `reports/sme-scout-20261229-1113.md` 29,709 B
`b8204d8653c44efc207604460f0ef91f5ade9ad892bc4388e900d1b3b27fc743`, not re-read
this round (no claim depends on it).

---

## Decisions Taken

All of the following are choices the round-5 review routed to the researcher
(Minor 1 phrasing, Trivial (b), and the labelling frame of Minor 3), resolved
here in favour of the NAMCG infrared derivation and the full-GR (matrix-derived)
derivation. None changes a status, priority or completion label, Chapter 17
scope, the critical-path set or a core assumption.

**R6-D1 (Minor 1): apply the gatekeeper's snippet phrasing -- record the range
condition in (star) -- at both sites, rather than restating the left-end
identity as `|1 - S(u*)|`.** Reasons: (a) the gatekeeper recommends it and the
choice is explicitly mine; (b) `0 <= S <= 1` is a hypothesis the package already
states (H2, `payload_src_r3.tex` line 27; `proposal-r3.md` L334), so recording
it adds no assumption and weakens no derived statement; (c) restating the
identity as `|1 - S(u*)|` would keep the criterion apparently valid outside the
range where my re-run shows it fails at 98.9% of settings, which is the
over-generalisation this round exists to remove. Rejected alternatives:
- *Restate as `|1 - S(u*)|`* -- rejected for reason (c); it would also require
  re-deriving the right-end component and the `8M_1` term out of range, which
  is a new package, not a record correction.
- *Add the condition only to the scope bullet* -- rejected; the omission was
  consistent across both sites (the gatekeeper's Minor 1), so fixing one leaves
  the record internally inconsistent.

**R6-D2 (Minor 2): apply the gatekeeper's wording verbatim, and ship only the
counts I re-measured myself.** Reasons: the required wording names 704, 15 and
689, none of which appears in `out-criterion-r5.txt`, so the numbers had to be
produced by a run before shipping (rule 5/7); I produced them with an exact
rational integrality test rather than a float test, so the 704 does not depend
on the same float behaviour that causes the 15. Rejected alternative:
- *Quote the gatekeeper's counts without re-running* -- rejected; it would ship
  numbers whose only source is a review paragraph.

**R6-D3 (Minor 3): the fire-count frame at both required sites, with the
survivor complements labelled at both.** Reasons: the lead-in at both sites is
"it fails at 9 of the 12 settings", which is a fire count, so the fire frame
keeps each sentence internally consistent; and the dispatch asks for the
survivor counts to be labelled, which the gatekeeper's site-A replacement does
("i.e. 3, 2 and 0 survivors") but its site-B replacement does not. I applied the
gatekeeper's site-B phrasing plus the same complement, so both sites carry one
frame and the same three complements. Rejected alternatives:
- *Survivor-count frame at both sites* -- rejected; it would require rewording
  the lead-in at both sites, a larger edit for the same result.
- *Fire counts without the complements at site B* -- rejected; it would leave
  the two corrected sites inconsistent with each other and with the dispatch.

**R6-D4 (Trivial (a)): applied, `delta_s = 25.08`.** The exact rational value
is `627/25`; the r5 value was a rendering artifact. No alternative worth
recording beyond leaving it (rejected: the three values in one parenthetical
would remain mutually inconsistent).

**R6-D5 (Trivial (b)): align claim row 11 to row 21's class, "established
derivation and measurement".** Reasons: the iff is derived in the record
(five-component first-difference classification plus the mean value theorem),
the gatekeeper independently re-derived it from first principles at r5, and row
21 -- the same statement family -- already carries that class, so two rows for
overlapping statements should not carry different classes for the same
evidence. The alignment records evidence the package already has and asserts
nothing new. It is a cell in this package's own claim table, **not** a
manuscript status, priority or completion classification; no CLAUDE.md rule 2
item is touched. Rejected alternative:
- *Leave row 11 as the r4 verbatim class and let row 21 carry the derivation*
  -- rejected; it preserves a known labelling inconsistency for no gain, and
  the r4 verbatim class predates the derivation the record now contains.

**R6-D6 (supersession and pinning): no r1-r5 file edited; every superseded file
carries both hashes.** `proposal-r5.md` is frozen by `review-r5.md`'s pin, so
the corrections live in this document and nowhere else. Every new file carries
an `_r6` tag. Rejected alternative: editing `proposal-r5.md` in place --
rejected; it would stale the pin the gatekeeper just recorded and destroy the
auditable r5 record.

**Carried forward unchanged** (all re-verified by the gatekeeper at r3/r4/r5,
none reopened): R5-D1 ... R5-D5; R4-D1 ... R4-D8; r3's D1, D3, D4, D5, D6, D7.

---

## Milestone assessment

**MILESTONE: none. Routine record-only revision round.** No `MILESTONE.md`
trigger fires, assessed freshly against `MILESTONE.md`:

1. No important remaining step is derived. Round 6 derives nothing toward
   `ass:dictionary`; it records three wording corrections and re-measures the
   counts they quote. The gatekeeper assessed MILESTONE none at r2, r3, r4 and
   r5, and round 6 adds nothing above that.
2. No new no-go. (Minor 1's `S(t) = 2t` test is a hypothesis-isolation check
   inside this package's own criterion record, not a no-go on a target; and it
   strengthens the record by identifying which hypothesis the criterion needs.)
3. No merged or accepted claim is wrong. `chapters/` is clean at 0 diff lines
   and package 321 has never been integrated; none of the three defects reached
   the payload (`payload_src_r3.tex` contains 0 occurrences of `1 - 1/delta_s`,
   `u^*` or `floor` -- re-counted by me this round: 0, 0 and 0, in both spacings
   of the fraction; the gatekeeper verified the same at r5).
4. No status, priority or completion-classification change; census deltas 0
   (re-verified this round: Status 11/11, Priority 11/11, Completion 11/11,
   CRITICAL PATH 12/12).
5. No structural core change; spacetime and the metric remain emergent
   throughout.

**Recorded observation for the orchestrator and pathfinder -- no action taken
by me, carried forward from rounds 4 and 5 unchanged.** The frontier edge
`A.omega-eps-compact-support-profile-fixed-width` (`reports/graph/frontier.yaml`
L5550-5575) lists two `requires_symbols` clauses: (1) a compactly supported
profile at fixed physical width with `Xi = [T, chi]` real antisymmetric, and
(2) "a bound, or a sub-polynomial growth, of the corresponding `C_2` under
refinement". If this package is integrated, the payload supplies a **conditional,
hypothesis-bounded candidate discharge of both clauses for the stated
subfamily**, with the four scope conditions r4 recorded and r5 carried (the
bound is conditional on H1-H3 and is not a bound for an arbitrary compactly
supported profile; it is loose by seven orders of magnitude, `C_2/bound` between
`2.864e-09` and `2.112e-08`, so it settles boundedness and says nothing about
the growth rate; it does not touch Problem A's target and the edge's
`closure_relevance: gate` is about the parent edge's growth clause, not about
`ass:dictionary`; and the discharge is for the **repaired** constant
`K = 40 M_1 + 4 M_2`). Whether that discharges the edge is the planner's and
the author's call, not mine.

**Avenues that could still favour the infrared / full-GR derivation, ranked.**
Carried from rounds 4 and 5; round 6 produced no new positive derivation data
for any avenue (it is a record round), so the ranking is unchanged. Per the
2026-11-20 directive the ranking stays derivation-first:

1. **A cancellation route for the `tanh` family.** Most promising and
   positive-aimed: the obstruction is precisely identified (non-vanishing end
   data of size independent of `n`, giving a surviving `O(n/q)` first Abel
   term), and r4 sharpened what a cancellation argument must beat -- the Abel
   boundary terms already vanish for the compact family (H1 alone), so any gain
   must come from the interior of the collar, not from the ends.
2. **The continuum question for the compact family.** Boundedness is
   established and the chain is class-complete; convergence plus identification
   of the limit is the next step that would actually feed `ass:dictionary`.
   Currently fit-grade only.
3. **Relaxing H1 (strictly interior collar).** The `8 M_1` term is entirely a
   collar-end effect bought by gluing through (L1); a variant absorbing it must
   handle the left-end jump `1 - S(u*)` and the right-end jump `S(u_right)`
   separately, with the exact forms. Within-core; I do not originate it.
4. **Relaxing the `C^2` clause.** A `C^{1,1}` or bounded-variation-on-the-collar
   hypothesis would admit the 400-point table step; (L1), (L3) and (L4) need
   only `C^2` in the bulk, so the narrowing is local to (L2).
5. **Tightening the bound.** Real but lowest value per unit effort: the slack
   is in U-L3 (loose 40-140x) and in the un-optimized `K`.
6. **Avenue 1 itself**, the rank-1 relaxation
   (`A.omega-eps-compact-support-profile-fixed-width`, `state: untried`,
   `closure_relevance: gate`). OPEN; R-1 is exactly the input it needs.

**None of these transfers to the gating matrix-to-modular map.** Stated plainly
for the orchestrator: this package is not progress on A's gating step, and
round 6 does not change that.

---

## Status-label recommendation

**Affected labels: none.** No status, priority or completion classification is
proposed or changed anywhere, in the manuscript or in the frontier record.

- Problem A: `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived
  label. Completion: PROGRAMME CONDITIONAL.` -- unchanged, and unchanged by
  this package. Re-read live this round at
  `chapters/appH-microscopic-proofs.tex` L16-24.
- The critical-path list re-derived from the current manuscript is in "Target
  and status": A, B, C, D, E, F, G, N are OPEN/CRITICAL PATH; H, I, J are
  OPEN/OPTIONAL within their stated scopes. The naming discrepancy between the
  ledger appendix (single D and G sections) and `CLAUDE.md` rule 1 / Chapter 17
  (D1, G-derived) is flagged there and left for the author.
- The payload's own closing status line is `PROGRAMME CONDITIONAL.`, occurring
  exactly once (kit guard `closer-count`, positive control fired; `SELFTEST
  PASS`, 23 controls, re-run this round). Round 6 changes no payload byte, and
  the census was re-verified this round by `pin_check_321r5.py`.
- The claim-classification row-11 alignment (Trivial (b)) is a cell of this
  package's own evidence table and is **not** a status, priority or completion
  label; it changes no manuscript text.

---

## Author decision needed

**None from this round.** All five routed items (Minor 1 phrasing, Minor 2,
Minor 3 frame, Trivial (a), Trivial (b)) are resolved in "Decisions Taken"
R6-D1 ... R6-D5. Nothing in this package touches the NAMCG core, and spacetime
and the metric remain emergent.

Two items are **carried, not raised**:

1. The protocol-3(a) literal full scan is **UNDISCHARGED** (last literal scan
   ordinal 222 / gk310), and `reports/ledger.md` L9924 records the
   structural-issue author decision -- a purpose-built chunked scan agent or an
   accepted substitute protocol -- as **open**. That is an author question about
   review capacity, not about this package's mathematics, and I do not
   adjudicate it. `review-r5.md` carries it forward as an OPEN AUTHOR QUESTION;
   round 6 changes nothing about it.
2. The D1 / G-derived vs D / G naming discrepancy between `CLAUDE.md` rule 1 /
   Chapter 17 and the ledger appendix ("Target and status"). Author question;
   flagged at r3, r4 and r5, still open, not mine to resolve.

---

## Remaining open step

The original target of Problem A is: **`ass:dictionary` derived, or the chains
of the other critical-path problems re-derived without invoking it.** Neither
is advanced by this package, and nothing here closes it.

What would still be needed:

1. **For the target itself:** a derivation of the general matrix-to-modular
   map -- the `[\hat X_\mu, \Phi]` correspondence of `ass:dictionary` from the
   matrix algebra and condensate -- or a re-derivation of the dependent
   critical-path chains (B, C, D1, E, F, G-derived, N) that invokes neither
   `ass:dictionary` nor the unproved map. This is the gating upstream problem;
   the ledger records it as unproved. No finding of round 6 transfers to it.
2. **For the frontier edge** `A.omega-eps-compact-support-profile-fixed-width`:
   nothing further is needed *from this package* if the observation above is
   accepted; what remains is (i) the growth *rate*, which the bound does not
   give, and (ii) the sharp-region admissibility question (`appH` L3164: the
   tension is conditional on the dictionary consuming only sharp regions, which
   is not established).
3. **Within this package, if it is to be integrated:** nothing further from
   me. The gatekeeper's disposition at r5 is *integrate after the three minor
   wording corrections*; those corrections are applied by this document; the
   payload is byte-identical to the pins the gatekeeper named. The remaining
   steps are the round-6 gatekeeper check (scope: the three record corrections
   plus byte identity; the certificate does not need re-running) and the
   integrator's splice, both of which must re-verify the anchor against the
   tree at integration time.
4. **Not open, but recorded so it is not lost:** the (L6) refinement
   `K = 32M_1 + 4M_2` (recorded, not shipped); the m-3 gloss gap (recorded, not
   shipped); the m-4 repetition (accepted as shipped); the m-5 header lag
   (recorded); the 400-point table step is `C^2` only up to the table (`m10`)
   and (L2) is not asserted for it; the mechanism behind the measured
   compact-support exponents remains unresolved (r1 finding M2, recomputed at
   r2); the conservative-criterion wording emitted by `check_321r4_m1.py`
   L213-214 and recorded in `out-check-r4.txt` L112 (superseded by the r5
   record; pinned, not edited); the two floating-point branch-shift corners
   `n=100, c=0.28` and `n=200, c=0.14` (artifacts of the builder's
   floating-point evaluation at equality settings; the criterion is unaffected;
   a robust-evaluation builder would be a new script and a new package); the
   **fifteen** integer-`y_0` settings whose float lands a few ulps below the
   integer (a distinct float artifact family, listed in `out-record-r6.txt`;
   none is an exact-vs-measured disagreement, so no count changes, and a
   robust-evaluation builder would settle both families at once); and the
   `review-r4.md` snippet-1 reversal (resolved at r5 as gatekeeper-side
   imprecision, not `PRIOR-CLAIM-ERROR`; no action outstanding).

---

## Special instructions for the gatekeeper

**Round-6 verification scope.** Per the dispatch: **the three record
corrections plus byte identity are the verification scope, and the certificate
does not need re-running.** PRE, ANCHOR, INS and POST are all pinned and
byte-verified -- `pin_check_321r5.py` re-asserts every pin from live bytes in
one command (re-run this round: 52 files, 42 pins, 0 mismatches), no script
byte changed, `chapters/` is clean at 0 diff lines, and the recorded certificate
is complete (`CERT PASS`, 0 undefined refs / citations, 0 Overfull above 2pt,
max 0.245pt, 712 pages, `git diff --check` clean with control fired;
`review-r4.md`, re-confirmed at r5). The three corrections are wording-only:
no constant, no hypothesis of the package, no derived statement and no payload
byte changes.

**What to re-check.**

1. **Correction 1 (Minor 1), both sites.** That the (star) definition and the
   scope bullet now state `0 <= S <= 1`; that the condition is indeed H2's
   existing assumption (`payload_src_r3.tex` line 27; `proposal-r3.md` L334);
   and my independent isolation test (`record_check_321r6.py` section (2)):
   `S(t) = 2t` satisfies the three conditions as r5 stated (star), violates the
   range condition, and disagrees with the measurement at 27,150 of 27,439
   settings while the in-range controls give 1 and 2. If you prefer your own
   grid, the count will differ; the kind should not.
2. **Correction 2 (Minor 2).** The counts 704 / 15 / 689 and the decomposition
   689 = 683 + 6, and in particular the per-setting assertion that none of the
   15 is an exact-vs-measured disagreement. Also check my recorded refinement of
   your supporting parenthetical: "all have `J <= bound`" holds at **1** of the
   15 (`n=50, c=0.56`), not at 15; the other 14 have `J > bound` with both
   forms firing and the measurement agreeing. I do not ask you to change the
   review; the correction wording does not use that parenthetical, and the
   "2 corners" count is unaffected.
3. **Correction 3 (Minor 3).** That the fire counts 13 of 15 (`A`) and 15 of 15
   (`B`) and the survivor complements 3, 2 and 0 are now stated in one frame at
   both required sites, and that the two carried sites read consistently. The
   source trace is `review-r4.md` L70 (fire counts) and L186 (survivor counts),
   both asserted verbatim by the script.
4. **Trivial (a) and (b).** `delta_s = 25.08` in exact arithmetic
   (`627/25`), consistent with `31.54 - 6.46`; and the row-11 class alignment,
   which you may reject if you judge the r4 verbatim class the better record
   (it changes no claim either way).
5. **Byte identity and supersession.** No r1-r5 file changed: 42 pins asserted
   by `pin_check_321r5.py` (0 mismatches) plus the eight r5/r4-recorded pins and
   `proposal-r5.md` asserted by `record_check_321r6.py` section (0);
   `proposal-r5.md` is still `5a50ba3193f3302e...` / 86,371 B; `review-r5.md`
   is first-pinned here at `9dc45145...` / 25,602 B.
6. **That the payload really is unchanged.** `payload_src_r3.tex`
   `8e71c16d...` / 6,850 B; canonical CRLF `INS` `ca4d0ed5...` / 6,893 B,
   recomputed from the LF source through the kit's own `to_crlf_payload`; POST
   `21f9e956...` / 1,811,292 B, recomputed through `splice_before` and by
   slicing; `PRE` `ca2732c7...` / 1,804,399 B. `PRE + INS = POST` exactly.

**Scope limits -- what must not be asserted.**

- The payload establishes a **uniform bound** on `C_2` for the compact-support
  monotone-step family. It is **not** a convergence proof, does **not** identify
  the limit, and **closes nothing in Problem A**. The payload says so itself in
  its closing sentences; do not let an integration drop them.
- The bound is conditional on H1-H3. Do not state it for arbitrary compactly
  supported profiles, and do not state it for the `tanh` profile of `appH`
  L3147-3165 -- the m-e clause exists precisely to keep those apart.
- `K = 40M_1 + 4M_2` is the shipped constant. `K = 32M_1 + 4M_2` (L6) is
  recorded and **not** asserted anywhere in the payload.
- **The corrected attribution must not be over-read in either direction.** The
  gluing conditions `S(0)=0, S(1)=1` are load-bearing for (L1) and the `8M_1`
  term; they are **not** needed for the vanishing of the Abel boundary terms,
  which follows from H1 alone. Equally, (L1) does **not** fail for every
  non-gluing step: it fails at 9 of the 12 settings tested on the pack grid
  (construction-dependent fire counts: 13 of 15 for `A`, 15 of 15 for `B`, i.e.
  3, 2 and 0 survivors), and the exact criterion is `1 - S(u*) > M_1/delta_s`
  with `u* = (y_1 - (floor(y_0)+1))/delta_s`; the conservative `1-1/delta_s`
  form is necessary but not sufficient. Do not state "the bound fails without
  gluing" without that qualification.
- **The exact-criterion derivation is on the subclass (star)** (`S(0)=0`,
  nondecreasing, `0 <= S <= 1`, `M_1`-Lipschitz); the range condition is what
  makes the left-end jump `1 - S(u*)` rather than `|1 - S(u*)|`. For a step
  without `S(0)=0` (the gatekeeper's `R(t)`), the right-end jump `S(u_right)`
  is an additional failure candidate (`R(t)` fails 15/15, all at the right end);
  do not state the left-end "iff" for arbitrary non-gluing steps outside
  (star), and do not state it outside the range condition.
- The m-c sentence is a statement that the *constant produced by the
  one-difference envelope method* is infinite. It is **not** a statement that
  `C_2` is unbounded, and the `tanh` `C_2` is empirically bounded.
- The `184.9` factor is **construction-dependent** and should not be quoted as
  *the* literal-reading factor; the reproducible values are `108.5` (`n=64,
  c=0.25`, linear) and `8103.8` (`n=256, c=0.25`, linear).
- No status, priority, completion classification or frontier state is changed.

**Reproduction.** Everything in "Reproduction pack (round 6)" above is
re-runnable from a clean checkout of the proposal folder. `record_check_321r6.py`
and `pin_check_321r5.py` write nothing themselves (stdout only; the captures
`out-record-r6.txt` and `out-pins-r6.txt` are made by shell redirection, the
package convention) and no script in this package writes outside
`proposals/321-a-c2-spectral-bound/`; the r3 certificate, if re-run, builds in a
throwaway directory outside the repository and removes it. Note the documented
capture artifact: `out-pins-r6.txt` lists itself at 0 B in its own run because
the shell creates the redirection target first; the diff against a run with the
target elsewhere is that one line and nothing else.