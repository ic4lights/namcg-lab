# Proposal 321-a-c2-spectral-bound, round 5

Round 5 of package 321. Revision round on `review-r4.md` (verdict: ACCEPT WITH
REQUIRED REVISIONS, MILESTONE none, FLAGS RESEARCHER-DECISION, PROGRESS
improving, OPEN 0/0). This is a **record-only** round: **no payload byte
changes, no script changes, no manuscript changes, no r1-r4 file edited.** The
two required record notes (m-A, m-B), the optional one (m-C) and the trivial
accuracy items are applied below. Every r1, r2, r3 and r4 file is kept
byte-identical: `review-r4.md` pins `proposal-r4.md` at `36093e86...` / 69,567
B and `review-r3.md` pins `proposal-r3.md` at `1cbabea8...` / 57,121 B, so
neither is edited in place; `make_payload_src_r3.py` is pinned at
`e2444b00...` / 7,467 B and its byte identity is load-bearing. This document is
the new full record; the corrected passages are superseded here and nowhere
else. The round-5 dispatch is recorded by the orchestrator at
`reports/ledger.md` L9927-9929 ("## 321-extension", read live this round):
"payload and all pins unchanged and byte-identical; the final entry for this
package will be written at ordinal 231 after integration."

---

## Result

**Round 5 changes the record, not the result.** The mathematical content of the
package is unchanged from round 4 and was verified by the gatekeeper at r3 and
r4. What round 5 establishes and records:

1. **(m-A, required) The narrow-collar (L1)-failure criterion, stated exactly.**
   The criterion r4 stated as an "iff" with `1 - S(1 - 1/delta_s)` is a
   conservative one-sided bound. The exact criterion is

   ```
   (L1) fails  iff  1 - S(u*) > M_1/delta_s,   u* = (y_1 - (floor(y_0)+1))/delta_s
   ```

   with `u* in [1 - 1/delta_s, 1)`, left endpoint attained iff `y_0` is an
   integer. I derived this form on the subclass (S(0)=0, S nondecreasing,
   `M_1`-Lipschitz) that contains every step of the pack, by classifying the
   first differences of the lattice cut (plateau, tail, interior ramp, right-end
   transition, left-end transition) and bounding each (mean value theorem); the
   left-end transition is the only component that can exceed `M_1/delta_s`, and
   its jump is exactly `1 - S(u*)`. Independent cross-check
   (`criterion_check_321r5.py`, `out-criterion-r5.txt`): over **27,439** H1-true
   settings the exact form has **0** disagreements with the measured (L1)
   outcome except two floating-point branch-shift corners, fully analyzed and
   shown to be artifacts of the builder's floating-point evaluation at equality
   settings, not criterion failures; the conservative form fires alone at
   **445** settings and never fails to fire when the exact form fires
   (**0** exact-only fires). Hence the conservative form is **necessary but not
   sufficient** for (L1) failure. This corrects the direction stated in
   `review-r4.md` snippet 1 ("sufficient ... but not necessary"), which is
   reversed relative to the snippet's own quoted inequality, the gatekeeper's
   own 143-case measurement direction, and my measurement; the mathematical
   reasons are in "Research and reasoning" 1 and the correction is flagged for
   the round-5 gatekeeper (R5-D1). The same conservative-form overreach also
   occurs at `proposal-r4.md` L286 (`sup|D chi| >= 1 - S(1 - 1/delta_s)`),
   which the m-A finding did not enumerate and which is false exactly on the
   disagreement set (false at all 447 conservative-vs-measured disagreement
   settings of the H1-true grid; witness `n=38, c=0.66`); the
   correct general statement is `sup|D chi| >= 1 - S(u*)`. Claim rows 10 and 11
   are updated accordingly, row 11 with the gatekeeper's verbatim class.

2. **(m-B, required) The superseded round-3 attribution is now fully
   enumerated.** It occurs at exactly three locations: `proposal-r3.md`
   L331-333 (superseded), D2 at `proposal-r3.md` L643-650 (superseded by the
   r4 rewrite in R4-D1), and the comment block at `make_payload_src_r3.py`
   L31-35 (superseded clause at L33-34). The script is **not** edited; the
   gatekeeper's note wording is applied verbatim in "Research and reasoning" 2
   and in the supersession table below. The generator's output is unaffected
   (`E_MB_NEW` is correct; the gatekeeper re-ran the generator at r4 and
   confirmed the pinned payload reproduces byte-identically).

3. **(m-C, optional; applied) The reproduction-pack "Teeth" description is
   corrected:** the `assert fire` / `assert fire2` controls require **at least
   one** firing setting, not all 12; the denominator "12" and the three
   survivor names are hardcoded strings in `check_321r4_m1.py` L207-209 and
   L259-260; the numerators are printed dynamically. Applied in the restated
   reproduction pack; the r4 sentence is superseded by this restatement, not
   edited.

4. **Byte identity re-verified in full.** `pin_check_321r5.py` asserts all 42
   pins recorded in the r4 supersession tables (plus `review-r4.md`'s pin of
   `proposal-r4.md`) against live bytes: **0 mismatches**; recomputes the
   canonical CRLF `INS` through the kit's own `to_crlf_payload` and the POST
   through `splice_before`: both byte-identical to the certified pins and to
   the bytes on disk; re-establishes the PRE pin and the census deltas. The
   compile certificate does **not** need re-running for the record notes
   (`review-r4.md`: "PRE, ANCHOR, INS and POST are all pinned and
   byte-verified, no script byte changed, `chapters/` is clean, and the
   recorded certificate is complete").

**Honest scope, unchanged from rounds 2, 3 and 4 and restated.** This is a
uniform bound on `C_2` for the compact-support monotone-step family. It is
**not** a proof of convergence of `C_2(n)` to a continuum value, it does
**not** identify the limit, and **nothing here closes Problem A**. The bound is
loose by seven orders of magnitude against the measured values (`C_2/bound`
between `2.864e-09` and `2.112e-08` across the 16 assembled settings), so it
carries no information about the growth *rate*. The m-A correction narrows a
generalised statement about a measurement criterion inside the package's own
counterexample record; it changes no constant, no hypothesis and no scope.

**Payload status for integration.** The payload is byte-identical to the r3
pins and may be integrated unchanged, exactly as the gatekeeper dispositioned:
*revise the record, then integrate*. The record is revised by this document.

---

## Target and status

**Problem A** (`sec:status-A`, `chapters/appH-microscopic-proofs.tex` L12-24,
re-read live this round; the PRE pin is byte-identical to the r4 re-pin, so
every appH line number r4 quotes remains valid):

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

`chapters/ch17-agenda.tex` L388 (re-read live this round):
`\emph{OPEN; CRITICAL PATH for the matrix-derived label.}`

- **Original target:** `ass:dictionary` derived, or the other critical-path
  chains re-derived without invoking it.
- **Dependencies:** the general matrix-to-modular map; for the chains using the
  algebra of `def:rhoD`, that algebra.
- **Classification:** **PROGRAMME-CONDITIONAL**, not DERIVED. Round 5 changes
  no status, priority or completion classification, and proposes none.
- **Package state:** r4 was accepted with required revisions and is *not*
  integrated. `chapters/appH-microscopic-proofs.tex` is at the ledger-230 POST
  (`ca2732c7...`, 1,804,399 B, re-pinned live this round), which contains no
  part of package 321. `reports/ledger.md` L9926 records "Next free ledger
  ordinal 231; next proposal ID 321", consistent.

**Critical-path list re-derived from the current manuscript** (carried from r4,
whose table was read live at that round; PRE bytes unchanged since, so the
section lines remain valid; the status lines were spot-re-read this round at
L16-24 and L10452-10457 and match):

| Problem | section line | status line | status line read |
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

D read verbatim at L7203-7206: `Status: OPEN. Priority: CRITICAL PATH.
Completion: PROGRAMME CONDITIONAL. Reduced-scope result: D2, imposed local
Lorentz symmetry, supports only a scope-limited Presentation-B model; D remains
OPEN and the matrix-derived criterion is unmet.`

**Discrepancy flagged, not resolved silently** (carried from r4). `CLAUDE.md`
rule 1 and Chapter 17 state the required set as "A, B, C, D1, E, F, G-derived
and N", where **D1** (`ch17-agenda.tex` L345, L670, L732) and **G-derived**
(L743) are Chapter 17 sub-items of the ledger's Problems D and G, which the
appendix records as single sections. The ledger appendix carries no separate
D1 / G-derived rows. I report both namings and change nothing.

Package 321 bears on the frontier edge
`A.omega-eps-compact-support-profile-fixed-width`
(`reports/graph/frontier.yaml` L5550-5575, the exact block boundary; the next
edge `- id: A.omega-eps-admissible-regions-reading` starts at L5576:
`rank_post329: 1`, `rank_post330: 2`, `state: untried`, `closure_relevance:
gate`). See "Milestone assessment" for what this package does and does not
supply to it.

---

## Source reading

**Digest + targeted reads. No full scan is claimed.** Protocol-3(a) literal
full scan: **UNDISCHARGED**, carried through ledger ordinal 230
(`reports/ledger.md` L9924, verbatim, raw-LF numbering): "Protocol-3(a) literal
full scan: UNDISCHARGED (last literal scan ordinal 222 / gk310), carried
through ordinal 230; the 320 reviews used digest + targeted reads and stated so
explicitly; the structural-issue author decision (a purpose-built chunked scan
agent or an accepted substitute protocol) remains open." That is an author
question and I do not adjudicate it here.

`python scripts/make_digest.py --check` printed `DIGEST CURRENT` at r4. Per the
standing caveat that carries no freshness evidence on this permanently-dirty
tree, so I re-pinned every load-bearing file from live bytes myself this round
(42 pins plus PRE asserted by `pin_check_321r5.py`, INS and POST recomputed
through the kit; 0 mismatches). `git status --porcelain -- chapters` returns
**0 lines**, re-verified live this round: `chapters/` is clean. The dirty state
is `reports/graph/frontier.yaml`, `reports/ledger.md`, the untracked
`proposals/321-a-c2-spectral-bound/` and the untracked
`reports/sme-scout-20261229-1113.md` -- the same four entries as at r4.

Live pins re-established this round (all by hash; the four payload pins also by
byte-level recomputation):

| file | bytes | sha256 |
|---|---|---|
| `chapters/appH-microscopic-proofs.tex` (PRE) | 1,804,399 | `ca2732c748b4580af5df33ccd8143958d9c2dbd923dd78c1994b98da58f97aa4` (sha1 `7f8eb7e1...`; CRLF 10,795, bare LF 0, bare CR 0, no BOM) |
| `payload_src_r3.tex` (LF source) | 6,850 | `8e71c16d714f19a78a4030f3bbe0fe5a93231eae0cae8eef8baa1bb7093c7c22` (LF 39, 40 content fragments, no trailing LF, ASCII) |
| canonical CRLF `INS`, recomputed from the LF source via the kit's own `to_crlf_payload` | 6,893 | `ca4d0ed55c6d1e0ed6c17869b5eb0c1a9ca1b8deb415edde50c291b9eb602ffd` (sha1 `4282fc05...`; CRLF 41) |
| `appH-spliced-r3.tex` (POST), recomputed via `splice_before` | 1,811,292 | `21f9e9562a6068368bf5aae228d3f5394356c1634b52a67d861bd0d1a3e70083` (sha1 `f4f130e1...`) |
| `proposal-r3.md` | 57,121 | `1cbabea8fb5040df943b121ad570500b0a1a020deb5e041cfaaed72ea61ad58c` |
| `proposal-r4.md` | 69,567 | `36093e8646abd2bb1e367a9f96dcdce1555d25aa930576959ace593ff00a7f81` (the pin recorded in `review-r4.md`) |
| `review-r4.md` | 42,588 | `20690be55d984f1a87a5b996a564fdd2434586c7102fdb07ee1bfd11f4a30431` (first pinned in this document) |

`PRE + INS = POST` exactly (1,804,399 + 6,893 = 1,811,292), asserted by
slicing as well as by `replace`; the spliced file on disk is **byte-identical**
to my recomputed splice; the anchor occurs exactly once, at byte 469775 (line
3167), preceded by a CRLF blank line.

Read **in full** this round: `review-r4.md` (263 lines, all of it);
`proposal-r4.md` (1,113 lines, all of it, re-read for carry-forward);
`reports/ledger.md` L9916-9930 (entry 230 and the 321-extension block);
`chapters/appH-microscopic-proofs.tex` L12-27 and L10452-10457;
`chapters/ch17-agenda.tex` L388; `reports/graph/frontier.yaml` L5550-5576;
`make_payload_src_r3.py` L27-40 (read only, to quote the m-B comment verbatim;
not edited); `scripts/payload_kit.py` (`to_crlf_payload`, `splice_before`, as
used by the pin check). The four payload pins were verified by hash and
byte-level recomputation, not re-read line by line, because their bytes are
pinned and unchanged.

Targeted by grep: the m-A/m-B/m-C findings and the corrected snippets in
`review-r4.md`; the conservative-criterion wording in `proposal-r4.md`
(L286-287, L319-321, L506, L533-534, L662-666, L737, L872-874, L1066-1068);
the criterion wording in `check_321r4_m1.py` (L213-214) and `out-check-r4.txt`
(L112); `321` in `reports/ledger.md`.

`reports/sme-scout-20261229-1113.md` (untracked, 29,709 B, 372 LF, ends with
LF; sha256 prefix `b8204d8653c44efc`) was re-checked for byte facts only. No
cited claim from it is imported here and none was verified; round 5 is a
record-only revision of an assigned package and does not re-choose a target.
**No file was unreadable.**

---

## Research and reasoning

### 1. m-A (required): the exact narrow-collar criterion, its derivation, and the direction of the conservative form

**What r4 said.** `proposal-r4.md` L319-321 states

```
(L1) fails  iff  1 - S(1 - 1/delta_s) > M_1/delta_s,
```

and classifies it (claim row 11) as "established measurement"; the same
conservative form appears in R4-D8 (L872-874) and in the special-instructions
bullet (L1066-1068).

**What the gatekeeper measured.** Over 11,266 H1-true settings (`n = 16...399`,
`c in {0.05,...,0.77}`, the gatekeeper's two non-gluing steps
`A(t) = 0.93(3t^2 - 2t^3)` and `B(t) = 0.70t`), the stated criterion disagrees
with the measured (L1) outcome in **143** cases, "always in the direction
'criterion says fails, (L1) actually holds'" (e.g. `n=16, c=0.05`, `B`:
criterion 0.0781 vs `M_1/ds = 0.0764`, measured holds -- quoted verbatim from
`review-r4.md`; I did not independently reproduce this particular example,
since the gatekeeper's step definitions need not coincide with the pack's, and
my independent scan below uses the pack step). The exact form with
`u* = (y_1 - (floor(y_0)+1))/delta_s` had **0 disagreements in 11,266**. On the
pack's own 12-setting grid both forms agree with the measurement in 12 of 12,
and every number r4 reports is correct. The defect is the generalisation, not
the data.

**The exact criterion and its derivation (this round).** Setup: collar from
site `y_0` to site `y_1`, `delta_s = y_1 - y_0` in lattice sites (pack:
`delta_s = cn`), `u(y) = (y_1 - y)/delta_s`, and the pack builder's branch
structure (`mc_321r3.py`, `compact_chi_step`): `chi = 1` where `u >= 1`,
`chi = 0` where `u <= 0`, `chi = S(u)` in between. Subclass (star):
`S(0) = 0`, `S` nondecreasing, `M_1`-Lipschitz on `[0,1]` (`C^2` suffices,
`M_1 = sup|S'|`). Every pack step lies in (star): the gluing linear step `S=t`,
the four `C^2` pack steps, and the non-gluing step
`S(t) = 0.9(3t^2 - 2t^3) + 0.05t` (`S(0) = 0`, `M_1 = 1.40`); so do the
gatekeeper's `A` and `B`.

Write `y_0 = floor(y_0) + f` with `f = frac(y_0) in [0,1)`. Then
`u(floor(y_0)) = 1 + f/delta_s >= 1`, so `chi` at that site is exactly 1, and
the next site carries

```
u* = u(floor(y_0)+1) = (y_1 - (floor(y_0)+1))/delta_s = 1 + (f-1)/delta_s
     in [1 - 1/delta_s, 1),        left endpoint iff f = 0 (y_0 integer).
```

Classification of every first difference `D chi` on the lattice, under (star):

- plateau (`u >= 1` at both sites): `D chi = 0`;
- tail (`u <= 0` at both sites): `D chi = 0`;
- interior ramp (both sites with `u` in `(0,1)`):
  `|D chi| = |S(u) - S(u - 1/delta_s)| <= M_1/delta_s` (mean value theorem,
  (star));
- right-end transition (last in-collar site `u_right in (0, 1/delta_s]`, next
  site in the tail): jump `= S(u_right) - 0 = S(u_right) - S(0) <= M_1 u_right
  <= M_1/delta_s` (uses `S(0) = 0`, (star));
- left-end transition (sites `floor(y_0)` and `floor(y_0)+1`): jump `= 1 -
  S(u*)`, exactly.

Every component except the left jump is `<= M_1/delta_s`. Hence on (star):

```
sup|D chi| > M_1/delta_s    iff    1 - S(u*) > M_1/delta_s.
```

(The "if" direction: the left jump itself exceeds the bound. The "only if"
direction: no other component can.) This is the exact criterion the gatekeeper
measured, now derived.

**The conservative relation, and its direction.** `S` nondecreasing and
`u* >= 1 - 1/delta_s` give

```
1 - S(u*)  <=  1 - S(1 - 1/delta_s),     equality iff y_0 is an integer.
```

The right-hand side is the worst case over the fractional part of `y_0`
(gatekeeper's wording). Consequences, each measured below:

- (L1) fails `=>` exact fires `=>` conservative fires. The conservative form
  is **necessary** for (L1) failure.
- The converse fails: whenever `f > 0` and
  `1 - S(1 - 1/delta_s) > M_1/delta_s >= 1 - S(u*)`, the conservative form
  fires while (L1) holds. The conservative form is **not sufficient**.
- On every such disagreement setting the measured sup is strictly below
  `1 - S(1 - 1/delta_s)`: each first-difference component is at most
  `max(M_1/delta_s, 1 - S(u*))`, and both are strictly below the conservative
  bound there (`M_1/delta_s < 1 - S(1 - 1/delta_s)` by the firing hypothesis;
  `1 - S(u*) < 1 - S(1 - 1/delta_s)` strictly when `f > 0`).

**Direction correction to review-r4 snippet 1 (flagged for re-check).** The
snippet's replacement sentence reads: "the conservative form
`1 - S(1 - 1/delta_s) > M_1/delta_s` is sufficient to predict failure but not
necessary". Both halves are reversed, relative to (a) the snippet's own quoted
inequality `1 - S(u*) <= 1 - S(1 - 1/delta_s)`, which yields exact-fires `=>`
conservative-fires, i.e. the conservative form is *necessary*; (b) the
gatekeeper's own 143-case measurement, "always in the direction 'criterion says
fails, (L1) actually holds'" -- a firing of the conservative form without
failure, i.e. *not sufficient*; and (c) my independent measurement below (0
exact-only fires, 445 conservative-only fires). I therefore apply the
snippet's replacement with the direction corrected to **necessary but not
sufficient**; the rest of the snippet's wording is applied verbatim. This is a
disagreement with a gatekeeper-supplied wording, stated here with the
mathematical reason rather than silently applied (round rules), and it is
item 1 on the re-check list in "Special instructions".

**Independent cross-check (`criterion_check_321r5.py`, `out-criterion-r5.txt`).**
Grid: `n = 16...399`, `c in {0.05, ..., 0.77}`, `delta_s >= 1`, H1 true, the
pack builder and the pack non-gluing step (`M_1 = 1.40`): **27,439 settings**.
Every claim below is asserted per-setting inside the script, and the counts are
printed from loop counters, not hardcoded:

- `u* in [1 - 1/delta_s, 1)` at every setting (1e-12 tolerances for the last
  ulp);
- `1 - S(u*) <= 1 - S(1 - 1/delta_s)` at every setting (the necessity
  direction, pointwise);
- exact equality `J == Q` at **689** settings -- exactly the `y_0`-integer
  settings; independently, **8 of the 12** pack-grid settings have `y_0`
  integer (`c = 0.25`: `y_0 = 24, 48, 96, 192`; `c = 0.50`: `y_0 = 16, 32, 64,
  128`; `c = 0.15`: `y_0 = 27.2, 54.4, 108.8, 217.6` not integer), confirming
  the snippet's claim; `J < Q` at 26,750;
- both criteria fire: 21,446; **exact-only: 0**; **conservative-only: 445**;
  neither: 5,548. Necessity holds pointwise over the grid; sufficiency fails
  445 times;
- exact-form versus measured (`sup|D chi|` vs `M_1/delta_s`): **2
  disagreements**, both floating-point branch-shift corners, analysed next --
  not criterion failures;
- anchor setting `n=256, c=0.25`: `u* = 63/64 = 0.984375`,
  `1 - S(63/64) = 0.051433563` equals the measured sup to `< 1e-12`, bound
  `1.40/64 = 0.021875000` -- reproducing the r4 PC-9c analytic identity
  exactly.

**The two corner settings (measured, analysed, artifacts of the builder's
floating-point evaluation).** `n=100, c=0.28` and `n=200, c=0.14`:
`delta_s = 28.000000000000004` (`cn` not exactly representable), `y_0 = 36.0`
and `86.0` (integer, so `u(y_0) = 1` exactly in real arithmetic). In floating
point the builder evaluates `u(y_0) = 0.9999999999999999 < 1`, so the `u >= 1`
branch misses site `y_0` and the realized stencil shifts one site. The ideal
(real-arithmetic) stencil the criterion describes has left jump
`J = 1 - S(u*) = 0.05514759475218667 > bound = 0.04999999999999999` and both
criterion forms (they coincide, `y_0` integer) predict (L1) fails. The
realized shifted stencil has jump `1 - S(1) = 0.05`, which equals the real
bound `1.40/28 = 0.05` exactly -- (L1) holds with equality in real arithmetic
-- and double rounding puts the measured value a few ulps below the floating
bound: measured `sup = 0.04999999999999993 < bound =
0.04999999999999999`. So the criterion is right about the stencil it
describes; the builder realized a different stencil at an equality setting, and
the measurement is the artifact. The script asserts the corner signature
(`u` at `floor(y_0)` evaluates to `< 1.0` in floating point). The pack's
12-setting grid cannot hit this corner: at `c = 0.15`, `y_0` is never an
integer; at `c in {0.25, 0.50}`, `delta_s = cn` is exactly representable and
`u(y_0) = 1.0` exactly. Both facts are asserted in the script. This is also
why the gatekeeper's exact-form scan (their steps, their grid) reported 0
disagreements while mine reports 2: the corner is step- and grid-dependent, and
both results are consistent.

**The r4 L286 lower bound (researcher-identified extension of m-A, flagged for
re-check).** The same conservative-form overreach also occurs at
`proposal-r4.md` L282-287: "the lattice stencil straddles the drop from the
constant `1` to `S(1 - 1/delta_s)`, so `sup|D chi| >= 1 - S(1 - 1/delta_s)`".
As a general statement this is false: the stencil straddles the drop from 1 to
`S(u*)`, and `1 - S(u*) <= 1 - S(1 - 1/delta_s)`. Measured this round: on the criterion grid's **447** conservative-vs-measured
disagreement settings (the 445 conservative-only fires plus the 2 corners,
all H1 true), the measured sup satisfies `sup <= M_1/delta_s < 1 -
S(1 - 1/delta_s)` at the 445 -- (L1) holds there by measurement, and the
conservative bound exceeds `M_1/delta_s` by its firing hypothesis -- and
`sup = 0.04999999999999993 < bound = 0.04999999999999999 < Q = J =
0.05514759475218667` at the 2 corners; so the r4 lower bound fails at all
447. (Dropping the H1 filter raises the conservative-only count from 445 to
469; the 24 extra settings have collars violating strict interiority, and the
bound fails at those too.) Concrete H1-true witness: `n=38, c=0.66`
(`y_0 = 6.46`, `m = 4`, `delta_s = 25.1`, `u* = 0.978468900`,
`J = 0.052310277 <= bound = 0.055821372 < Q = 0.056172003`, measured
`sup = 0.055707270 < Q`; H1: `m+1 = 5 < 6.46` and `n-m-2 = 32 > y_1 = 31.54`;
recomputation command in the reproduction pack). The gatekeeper's m-A
finding enumerated the "iff" (L319-321) but not this inequality; I record the
correction here with the witness and flag it for re-derivation. The correct
general statements are

```
sup|D chi| >= 1 - S(u*),        1 - S(u*) <= 1 - S(1 - 1/delta_s)
                                (equality iff y_0 is an integer).
```

The substantive claim the r4 passage supports -- that the left-end bound
"vanishes for every `delta_s` **only if `S(1) = 1`**" -- survives the
correction: if `S(1) = 1` then `1 - S(u*) = S(1) - S(u*) <= M_1(1 - u*) <=
M_1/delta_s` (mean value theorem, (star)), so it vanishes at rate `1/delta_s`;
if `S(1) < 1` then `1 - S(u*) >= 1 - S(1) > 0` for every `delta_s` (`u* < 1`,
`S` nondecreasing), so it cannot vanish. The r4 L312-317 descriptive passage
("At a narrow collar the lattice slope of the ramp ... already exceeds the
non-gluing gap ..., so the jump is not the largest first difference and (L1)
survives by accident") quotes only true inequalities at the three surviving
settings and is kept; the exact form makes its mechanism precise (the surviving
settings have `J <= M_1/delta_s`, with the sup attained at an interior ramp
difference).

**Claim rows 10 and 11.** Row 11 takes the gatekeeper's verbatim class,
"established measurement (exact `u*` form; the conservative `1-1/delta_s` form
agrees on the reported grid)", with the claim cell restated in the exact form.
Row 10's evidence cell contains the same conservative lower bound
(`sup|D chi| >= 1 - S(1-1/delta_s)`); it is corrected to the exact-jump form,
same class (established derivation and measurement). Both rows are in
"Claim classification" below.

**Where the conservative wording still survives (recorded, not edited).**
`check_321r4_m1.py` L213-214 emits the text "(L1) fails iff 1 - S(1 -
1/delta_s) > M_1/delta_s," and `out-check-r4.txt` L112 records it. Both files
are pinned (`4ffaeec0...` / 18,967 B; `02036f94...` / 16,996 B) and are **not**
edited; the wording is superseded by this document (R5-D5). The script's
assertion logic does not depend on the wording: the PC-9c fire count (9 of 12,
construction-dependent, and the gatekeeper's own counts 2 of 15 for `A` and 0
of 15 for `B` are consistent with it) is a measured count, not a consequence
of the sentence.

**What m-A does not change.** No constant, hypothesis, scope or payload byte.
The 9-of-12 PC-9c fire count, the three survivors, the `K = 40M_1 + 4M_2`
chain, the conditional bound and the integration target are all unchanged. The
correction narrows a generalisation, exactly as the gatekeeper directed ("no
new physics, no new assumption").

### 2. m-B (required): the superseded attribution, fully enumerated

**The locations.** The false round-3 attribution -- that the boundary terms of
the Abel summation vanish only if the collar glues -- is recorded in the
package at exactly the places the gatekeeper's repository-wide grep and the r4
enumeration jointly identify. The grep for the clause (`review-r4.md` m-B)
returns exactly three hits outside `proposal-r4.md`/`review-r*.md`:
`proposal-r3.md` L332, `make_payload_src_r3.py` L34, and
`check_321r4_m1.py` L11, the last stating the *corrected* version. Together
with the r4 enumeration, the full record is:

1. `proposal-r3.md` L331-333 -- the clause verbatim (grep hit L332);
   superseded by `proposal-r4.md` "Research and reasoning" 1 (the corrected
   H2-clarification passage, quoted in full there);
2. `proposal-r3.md` D2 at L643-650 -- "vanishing Abel boundary terms", the
   same false reason in compressed form; a different wording, so outside the
   grep's clause, but enumerated in r4's supersession record; superseded by
   the rewritten D2 in r4's R4-D1;
3. `make_payload_src_r3.py` L31-35, the comment block above `E_MB_OLD` /
   `E_MB_NEW`; the superseded clause spans L33-34 (grep hit L34):

   ```
   # round-2 chain already used ||h||_inf <= 1 (needs 0<=S<=1), the boundary terms
   # of the Abel summation vanish only if the collar glues (needs S(0)=0, S(1)=1),
   # and TV(chi) <= 1 needs monotonicity.
   ```

   `check_321r4_m1.py` L11-13 states the *corrected* version and needs no
   note. The r4 supersession record enumerated only locations 1 and 2; this
   document closes the gap at location 3.

**The note (gatekeeper snippet 2, applied verbatim).** `proposal-r4.md` is
frozen by its pin in `review-r4.md`, so the note is carried in this document
rather than appended to the r4 rows; this is option (i) of the m-A/m-B
decision under the pinning convention (R5-D2):

- In the M-1 disposition row's "Where" column (`proposal-r4.md` L506), append:

  ```
  ; the same superseded attribution also occurs in a comment at
  `make_payload_src_r3.py` L33-35, recorded here and in the supersession table
  ```

- The `make_payload_src_r3.py` supersession row (`proposal-r4.md` L737, Status
  "byte-identical") takes the Status:

  ```
  byte-identical. Its L33-35 comment carries the superseded round-3 attribution
  ("the boundary terms of the Abel summation vanish only if the collar glues");
  superseded by this document, not edited in place (the same convention as
  `proposal-r3.md`). The generator's output is unaffected.
  ```

  carried verbatim into the round-5 supersession table below, where "this
  document" is `proposal-r5.md`.

**The script is not edited.** `make_payload_src_r3.py` is pinned at
`e2444b00...` / 7,467 B and its byte identity is load-bearing (the generator
rebuilds `payload_src_r3.tex`, whose hash is certified in two places). It is a
Python comment: never rendered, no effect on the generator's output (`E_MB_NEW`
is correct, and the gatekeeper re-ran the generator at r4 to confirm the pinned
payload reproduces byte-identically), and it affects no constant, hypothesis or
scope. Editing it would stale a hash recorded in two places for no mathematical
gain -- the exact reason R4-D6 gives for m-5.

### 3. m-C (optional; applied): the corrected teeth description

`proposal-r4.md` L662-666 says PC-9c and PC-9e "are `assert fire` / `assert
fire2` that FAIL if (L1) or `||Dh||_inf` were to hold for the non-gluing step".
The accurate description, per `review-r4.md` m-C:

- those two asserts require **at least one** firing setting -- they fail only
  if the phenomenon disappears entirely; they do not require all 12;
- the denominator "12" and the three named survivors ("`n=64 c=0.15`, `n=64
  c=0.25`, `n=128 c=0.15`") are hardcoded strings in `check_321r4_m1.py`
  L207-209 and L259-260, not derived from the loop, so a grid change would
  silently stale them;
- the numerators *are* printed dynamically (`len(ng2)`, `len(fire2)`), and the
  gatekeeper verified 9 and 6 independently.

Applied in the restated reproduction pack below; the r4 sentence is superseded
by this restatement, not edited. Neither r5 script hardcodes a survivor count
or name: every count in `out-criterion-r5.txt` is printed from loop counters
and every per-setting invariant is asserted.

### 4. Trivial accuracy items (no action required; recorded with corrected conventions)

Recorded so the author sees them; none affects a claim (the gatekeeper's own
characterisation, `review-r4.md` "Trivial, no action required").

- **Line-count conventions.** `payload_src_r3.tex` has 39 LF and 40 content
  fragments (no trailing LF); the canonical `INS` is 41 CRLF-terminated lines,
  which is the figure r3 used. r4 L188's "all 39 lines" is correct under the LF
  count; r5 states both. Re-measured this round by the pin check.
- **`reports/sme-scout-20261229-1113.md`:** 29,709 B, 372 LF, ends with LF --
  372 complete lines under the LF count. r4 L203's "372 lines" is correct under
  that count. Re-measured this round.
- **Ledger entry-230 block:** raw-LF numbering L9918-9926 (header at L9918,
  "Next free ledger ordinal 231; next proposal ID 321" at L9926); the
  gatekeeper's `sed` numbering is L9920-9926. The file carries **4** legacy
  bare CRs (re-counted this round), so a universal-newline split shifts the
  numbering by ~4; r4 L189's "L9916-9927" is an approximation. The quoted
  *text* is verbatim correct at either numbering (verified: the protocol-3(a)
  sentence quoted in "Source reading" appears verbatim at raw L9924).
- **`frontier.yaml` edge block:** L5550-5575 exact (r4 L151/L966 correct); r4
  L189's "L5550-5581" spills into the next edge, which starts at L5576
  (`- id: A.omega-eps-admissible-regions-reading`). This document cites
  L5550-5575 consistently.

### 5. What round 5 does not change (carried-forward established results)

`Psi_p = 4.250273`, `Psi_q = 50.461741`, `Psi = 54.712015`; `K = 40 M_1 +
4 M_2`; `A = K/(2c)`; the envelope `|G(q)| <= A n/q^2`; the threshold `n >= 3`;
the closed form of `C_2`; the reflection identity; the collar-end decomposition
(L1)-(L5); the dichotomy statement; the closing scope sentences. **The r3 -> r4
payload delta is 0 B; the r4 -> r5 payload delta is 0 B.** No r1-r4 script or
capture is modified; the only new files are `pin_check_321r5.py`,
`out-pins-r5.txt`, `criterion_check_321r5.py` and `out-criterion-r5.txt`.

The established results the gatekeeper verified at r3/r4 carry forward with
their classes unchanged, including the r4 additions: the vanishing of the
lattice-end data and of the Abel boundary terms follows from H1 alone, for any
step (measured at 1,029 + 52 settings, all exactly `0.0`, plus PC-9a at 42
settings including the non-gluing step); **(L1) is sharp on the stated class**
(worst ratio 1.000000, equality on the linear step) and **is what the gluing
conditions buy** (0 violations in 5,840 gluing settings; with `S(1) < 1` the
jump tends to `1 - S(1) > 0` while `M_1/delta_s -> 0`); **both gluing
conditions are load-bearing, one per collar end** (`S(1)=1` serves the left
end; `S(0)=0` serves the right end -- the gatekeeper's `R(t) =
0.2 + 0.8(3t^2 - 2t^3)` test fails (L1) at 15/15 with the argmax at the right
end in every case, 0 at the left; this sharpens the r4 parenthetical at
L290-293, which remains true for the pack's steps, all of which have `S(0)=0`);
`||h||_inf <= 1` uses `0 <= S <= 1` (dropping it: `||chi||_inf = 2.9999`) and
`TV(chi) <= 1` uses monotonicity (dropping it: `TV = 1.9877`); the per-step
`K` values (40.000 / 84.000 / 98.095) and `A = K/(2c)` arithmetic; the survivor
counts are construction- and grid-dependent (3 of 12 for the pack step, 2 of 15
for `A`, 0 of 15 for `B` -- gatekeeper r4). One consequence of the exact
criterion for the right end: for a step *without* `S(0) = 0` (the gatekeeper's
`R(t)`), the right-end jump `S(u_right)` is an additional failure candidate,
and the left-end "iff" as stated applies on the `S(0)=0` subclass (star); the
two-end structure is what the `R(t)` test measures.

---

## Disposition of the round-4 findings

| Finding | Severity | Gatekeeper's required action | Round-5 disposition | Where |
|---|---|---|---|---|
| **m-A** | Minor, record only, RESEARCHER-DECISION | Option (i): replace the "iff" with the exact `u*` form plus one sentence on the conservative bound, and relabel row 11; or option (ii): keep the conservative form and relabel row 11 | **APPLIED, option (i)** -- with the snippet's conservative sentence corrected to "necessary but not sufficient" (reasons and measurement in "Research and reasoning" 1; flagged for re-check); row 11 relabeled with the gatekeeper's verbatim class; row 10's evidence cell corrected (same conservative-form family); the r4 L286 lower bound corrected as a researcher-identified extension, with 447 witnesses (H1-true grid) and a concrete example | "Research and reasoning" 1; R5-D1; `criterion_check_321r5.py`; `out-criterion-r5.txt` |
| **m-B** | Minor, record only, RESEARCHER-DECISION | Option (i) (gatekeeper-recommended): one-line notes on the M-1 disposition row and the `make_payload_src_r3.py` supersession row; or option (ii): leave the enumeration at the two `proposal-r3.md` locations | **APPLIED, option (i)** -- carried in this document because `proposal-r4.md` is frozen by its pin in `review-r4.md`; wording verbatim; `make_payload_src_r3.py` not edited (pinned, byte identity load-bearing) | "Research and reasoning" 2; R5-D2; supersession table |
| **m-C** | Trivial, optional | If the line is touched, say "at least one setting" or derive the counts | **APPLIED** -- corrected description in the restated reproduction pack; the r4 sentence is superseded by the restatement | "Research and reasoning" 3; reproduction pack |
| Trivial items (line counts, ledger numbering, frontier range) | No action required | Recorded so the author sees them | **RECORDED** with corrected conventions and re-measured values | "Research and reasoning" 4 |
| r4 blockers/majors: none. M-1, m-1 closed at r4; all r2/r3 findings closed, none reopened | -- | -- | Round 5 reopens none and changes no payload byte | `review-r4.md` |

**Open at r4: 0/0. Open at r5: 0/0** expected, with one flagged disagreement
(the snippet-1 direction) stated with mathematical reasons rather than applied
silently. No finding is ignored.

---

## Claim classification

Rows 1-20 are r4's table, carried with two corrections (row 10 evidence cell,
row 11 claim and class) and one new row (21). Classes of rows 1-9, 12-20 are
unchanged.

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
| 10 | **`S(0)=0, S(1)=1` are load-bearing for (L1), the collar-end first-difference bound, and through it for `||Dh||_inf <= 2M_1/delta_s` and the `8M_1` term** | **established derivation and measurement (evidence cell corrected this round).** `sup|D chi| >= 1 - S(u*)`, the exact left-end jump, with `1 - S(u*) <= 1 - S(1-1/delta_s)` (equality iff `y_0` integer); fails at 9 of 12 non-gluing settings; exact at `n=256, c=0.25`: `0.051434` vs `0.021875` (PC-9b/9c/9d/9e). Both gluing conditions load-bearing, one per end (gatekeeper r4: `R(t)` fails 15/15, right end) |
| 11 | `(L1)` fails iff `1 - S(u*) > M_1/delta_s`, `u* = (y_1 - (floor(y_0)+1))/delta_s in [1-1/delta_s, 1)` (exact, on subclass (star)); at a narrow collar it can survive for a non-gluing step | established measurement (exact `u*` form; the conservative `1-1/delta_s` form agrees on the reported grid) -- the gatekeeper's verbatim class; the form is derived in "Research and reasoning" 1 and cross-checked at 27,439 settings |
| 12 | `||h||_inf <= 1` needs `0 <= S <= 1`; `TV(chi) <= 1` needs monotonicity | established and measured (PC-9f, 12 settings; `TV(chi) = 1.000000` for both steps) |
| 13 | `C_2(n) <= A^2 Psi` for `n >= 3` on the stated class | **conditional result**: conditional on H1-H3 as stated (compact support, `C^2` monotone step with `S(0)=0, S(1)=1, 0<=S<=1`, strictly interior collar at fixed physical width) |
| 14 | The literal reading of the M-A clause fails | established measurement (PC-8c); the review's exact factor `184.9` is **not** reproduced by my construction and is construction-dependent (gatekeeper r3, m-2) |
| 15 | (L6) `K = 32M_1 + 4M_2` | conjectural refinement of a constant; **recorded, not shipped, not asserted in the payload** |
| 16 | The 400-point table step is `C^2` | **false as stated**; it is `C^2` only up to the table (`m10`), and (L2) is not asserted for it |
| 17 | One integration by parts makes the U-P1 constant infinite on both diagonals | established (about the method's constant, not about `C_2`) |
| 18 | `C_2` converges to a continuum value | **unresolved**; not claimed |
| 19 | The limit is identified | **unresolved**; not claimed |
| 20 | Anything about Problem A's target | **unresolved**; nothing here closes it |
| 21 | **NEW (r5):** the conservative form `1 - S(1-1/delta_s) > M_1/delta_s` is necessary but not sufficient for (L1) failure; on every disagreement setting (`f > 0`, conservative bound above `M_1/delta_s`) every first-difference component of `sup|D chi|` is strictly below `1 - S(1-1/delta_s)`, so the r4 L286 lower bound fails there; the two exact-vs-measured disagreements of the r5 grid are floating-point branch-shift artifacts at equality settings, not criterion failures | **established derivation and measurement** ("Research and reasoning" 1: component classification; 27,439 settings: 0 exact-only, 445 conservative-only, 2 corners analyzed; 447 L286 witnesses (H1-true grid; 469 without the H1 filter) with example `n=38, c=0.66`) |

No citation is shipped in this payload; there are no new BibTeX entries, so
`scripts/citecheck.py` has nothing to check and I make no claim of having
checked any literature record this round. The r3 certificate reported
`undefined citations: 0` and `bibtex Warning--: 0`; round 5 ships no new
payload bytes, so that certificate is unchanged and need not be re-run for the
record corrections.

---

## Proposed changes

**No manuscript change is proposed or made by round 5.** Round 5 is a record
correction to this package's own document. The integration target is exactly
the one round 3 specified, round 4 re-verified and the gatekeeper accepted at
r4 from live bytes, unchanged in every byte:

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

**Payload bytes for integration, re-verified from live sources this round:**

```
PRE  chapters/appH-microscopic-proofs.tex   1,804,399 B  ca2732c7...   (unchanged)
SRC  payload_src_r3.tex     LF     6,850 B  8e71c16d714f19a78a4030f3bbe0fe5a93231eae0cae8eef8baa1bb7093c7c22
INS  canonical CRLF              6,893 B  ca4d0ed55c6d1e0ed6c17869b5eb0c1a9ca1b8deb415edde50c291b9eb602ffd
                                          sha1 4282fc053025101d23db92e15f7aa8102fb353cb   CRLF 41
POST appH-spliced-r3.tex    1,811,292 B  21f9e9562a6068368bf5aae228d3f5394356c1634b52a67d861bd0d1a3e70083
                                          sha1 f4f130e1afbcb35ac0be1d6b03c934ebee9630f4
```

`INS` was recomputed by me from the LF source through the kit's own
`to_crlf_payload`, and `POST` recomputed by me through the kit's `splice_before`
(and by slicing); both match the pins and `PRE + INS = POST` exactly
(1,804,399 + 6,893 = 1,811,292; CRLF 10,795 + 41 = 10,836). The spliced file
on disk is byte-identical to the recomputed splice. The passage-by-passage
account of which sentences are kept and which are replaced is in
`proposal-r3.md` "Proposed changes" items 1-10 and is **unchanged**, because no
payload byte changes.

**Passages of `proposal-r4.md` superseded by this document** (markdown record
only; no manuscript text; r4 itself is not edited):

1. the displayed criterion at r4 L319-321 (the conservative "iff") -- replaced
   by the exact `u*` form ("Research and reasoning" 1);
2. the displayed lower bound at r4 L286 (`sup|D chi| >= 1 - S(1 - 1/delta_s)`)
   and the "straddles the drop from the constant `1` to `S(1 - 1/delta_s)`"
   description at L282-283 -- replaced by the exact stencil description and
   `sup|D chi| >= 1 - S(u*)` with the conservative upper bound (same section,
   extension paragraph);
3. claim row 11 -- relabeled with the gatekeeper's verbatim class, claim cell
   restated in the exact form;
4. claim row 10's evidence cell -- the conservative lower bound replaced by the
   exact-jump form (same class);
5. the R4-D8 sentence "the criterion `1 - S(1-1/delta_s) > M_1/delta_s`" (r4
   L872-874) -- the criterion is the exact `u*` form; R4-D8's disposition
   (record the exception rather than overstate) is unchanged and now rests on
   the exact form;
6. the special-instructions bullet "the criterion is `1 -
   S(1-1/delta_s) > M_1/delta_s`" (r4 L1066-1068) -- the exact form; the
   qualification "(L1) does not fail for every non-gluing step" is unchanged
   (9 of 12 on the pack grid; construction-dependent: 2 of 15 for `A`, 0 of 15
   for `B`, gatekeeper r4);
7. the M-1 disposition row (r4 L506) -- carries the m-B appended clause
   ("Research and reasoning" 2);
8. the `make_payload_src_r3.py` supersession row (r4 L737, Status
   "byte-identical") -- takes the gatekeeper's verbatim Status text (below);
9. the reproduction-pack teeth sentence (r4 L662-666) -- replaced by the
   corrected description ("Research and reasoning" 3);
10. the conservative-criterion wording emitted by `check_321r4_m1.py` L213-214
    and recorded in `out-check-r4.txt` L112 -- superseded by this document's
    record; both files pinned and not edited (R5-D5).

Everything else in `proposal-r4.md` stands, including the corrected
H2-clarification passage, the rewritten D2, the M-1 and m-1 corrections, all
established results, the ranked avenues and the integration target.

**Right-margin discipline.** Not engaged this round: no new manuscript text is
proposed, and the r3 certificate scan reported `Overfull hbox: total 1, > 2.0pt
0, max 0.245pt` for the whole book with this payload spliced. No inline formula
in the payload exceeds 90 bytes (kit guard `long-inline`, `max_inline=90`,
CLEAN; longest inline body 66 bytes, measured by the gatekeeper at r3).

---

## Verification scripts

All under `proposals/321-a-c2-spectral-bound/`. Run from the repository root.
Every script inserts its own directory into `sys.path`, so `-I` is safe; both
were also run with plain `-B` and produce byte-identical output (verified by
comparing pipe hashes against the captures).

**New this round (two scripts; no existing script is modified):**

| Script | What it checks | Output |
|---|---|---|
| `pin_check_321r5.py` | Byte identity of the whole record: asserts all 42 pins recorded in the r4 supersession tables (plus `proposal-r4.md`'s pin from `review-r4.md`) against live bytes; recomputes the canonical CRLF `INS` via the kit's `to_crlf_payload` and the POST via `splice_before`; re-establishes the PRE pin (size, sha256, CRLF/LF/CR counts, no BOM), anchor uniqueness at byte 469775 (line 3167) preceded by a CRLF blank line, `PRE + INS = POST`, payload-once-in-POST placement (lines 3167-3207, anchor at line 3208), payload-level guards (`PROGRAMME CONDITIONAL` 1, no `\label`, no `\cite`), and the PRE/POST census (Status 11/11, Priority 11/11, Completion 11/11, CRITICAL PATH 12/12, delta 0; `PROGRAMME CONDITIONAL` 102 -> 103, delta +1) | `out-pins-r5.txt` |
| `criterion_check_321r5.py` | The m-A cross-check: (1) `y_0` integrality on the pack grid (8 of 12 integer; the branch-shift corner cannot occur there); (2) the direction scan, `n=16...399`, `c in {0.05,...,0.77}`, `delta_s >= 1`, H1 true, per-setting asserts `u* in [1-1/delta_s, 1)` and `1-S(u*) <= 1-S(1-1/delta_s)`, with counts printed from loop counters; (3) the corner analysis (asserts the floating-point branch signature `u(floor(y_0)) < 1.0` at the two disagreement settings); (4) the anchor setting `n=256, c=0.25` identity `1 - S(63/64) = measured sup` to `< 1e-12` | `out-criterion-r5.txt` |

### Reproduction pack (round 5)

Exact re-run commands and the invariant output each must produce.

```
cd <repo root>

python -I proposals/321-a-c2-spectral-bound/pin_check_321r5.py
#   rc = 0.  Invariants, in order:
#   (1) "=> 46 files listed: 42 pins asserted, all MATCH; 4 reported without
#       prior pins." and the final "ALL PIN CHECKS PASS". The four PIN-NONE
#       files are criterion_check_321r5.py, out-criterion-r5.txt,
#       pin_check_321r5.py and review-r4.md. (The capture was made before this
#       document existed; a re-run now lists 47 files, proposal-r5.md appearing
#       as PIN-NONE with the hash recorded below. The 42-pin assertion and all
#       other invariants are unchanged.)
#   (2) PRE 1,804,399 B ca2732c7...; anchor occurs exactly once, at byte 469775
#       (line 3167), preceded by a CRLF blank line; SRC 6,850 B 8e71c16d...
#       (LF 39, 40 content fragments, no trailing LF, ASCII); INS 6,893 B
#       ca4d0ed5... (sha1 4282fc05..., CRLF 41) recomputed through the kit;
#       POST 1,811,292 B 21f9e956... (sha1 f4f130e1...) recomputed and
#       byte-identical to appH-spliced-r3.tex on disk; PRE + INS = POST; CRLF
#       10,795 + 41 = 10,836; payload occurs once in POST at lines 3167-3207,
#       anchor at line 3208 (byte 476668).
#   (3) census: Status: 11/11, Priority: 11/11, Completion: 11/11, CRITICAL
#       PATH 12/12 (delta 0); PROGRAMME CONDITIONAL 102 -> 103 (delta +1, the
#       payload closer); payload-level: PROGRAMME CONDITIONAL 1, \label 0,
#       \cite 0.
#   Final lines: "ALL PIN CHECKS PASS  (46 folder files listed: 42 pins
#   asserted + PRE; 0 mismatches; INS and POST recomputed through the kit and
#   byte-identical to the certified pins and to the bytes on disk; certificate
#   inputs pinned, so no re-certification is needed for the round-5 record
#   notes)".

python -I proposals/321-a-c2-spectral-bound/criterion_check_321r5.py
#   rc = 0.  Invariants, in order:
#   (1) pack-grid integrality: 8 of 12 settings have integer y_0; the
#       branch-shift corner (delta_s not representable AND y_0 integer) cannot
#       occur on the pack grid (asserted).
#   (2) 27,439 H1-true settings scanned: u* in [1-1/delta_s, 1) at every
#       setting (1e-12); 1-S(u*) <= 1-S(1-1/delta_s) at every setting; J == Q
#       at 689, J < Q at 26,750; both fire 21,446; exact-only 0;
#       conservative-only 445; neither 5,548; conservative-vs-measured
#       disagreements 447 (the 445 plus the 2 corners).
#   (3) the two exact-vs-measured disagreements are the branch-shift corners
#       n=100 c=0.28 and n=200 c=0.14 (delta_s = 28.000000000000004, y_0
#       integer, builder u(y_0) = 0.9999999999999999 < 1, J = 0.05514759475218667
#       > bound = 0.04999999999999999, measured sup = 0.04999999999999993):
#       the corner signature is asserted.
#   (4) anchor setting n=256 c=0.25: u* = 0.984375 (= 63/64), 1-S(u*) =
#       0.051433563 = measured sup (|J - sup| < 1e-12), bound 0.021875000.
#   Final line: "ALL CRITERION CROSS-CHECKS COMPLETE".
#
#   Teeth: pin_check asserts hard pins -- any byte change to any of the 42
#   pinned files, any PRE/INS/POST drift, any census-label drift fails the
#   script. criterion_check asserts per-setting invariants that fail on the
#   first violation (u* outside [1-1/delta_s, 1); J > Q; the corner signature
#   absent; the anchor identity off by >= 1e-12), and its counts are printed
#   from loop counters, never hardcoded (the m-C lesson). Neither script
#   hardcodes a survivor count or name.

# Witness recomputation for the L286 example quoted in "Research and
# reasoning" 1 (run from the repo root):
python -B -c "import sys,math,numpy as np; sys.path.insert(0,'proposals/321-a-c2-spectral-bound'); from mc_321r3 import _collar, compact_chi_step, m_of; n,c=38,0.66; y0,y1,ds=_collar(n,c); m=m_of(n,0.1); us=(y1-(math.floor(y0)+1))/ds; S=lambda t: 0.9*t*t*(3-2*t)+0.05*t; J=1-S(us); Q=1-S(1-1/ds); b=1.4/ds; chi,_,_,_=compact_chi_step(n,c,S); sup=float(np.abs(np.diff(chi)).max()); print('n=%d c=%.2f y0=%.2f m=%d ds=%.1f u*=%.9f J=%.9f Q=%.9f bound=%.9f sup=%.9f  sup<Q:%s  J<=bound<Q:%s  H1:%s' % (n,c,y0,m,ds,us,J,Q,b,sup, sup<Q, J<=b<Q, m+1<y0 and n-m-2>y1))"
#   expect: n=38 c=0.66 y0=6.46 m=4 ds=25.1 u*=0.978468900 J=0.052310277
#           Q=0.056172003 bound=0.055821372 sup=0.055707270  sup<Q:True
#           J<=bound<Q:True  H1:True

python -I scripts/payload_kit.py selftest
#   expect: SELFTEST PASS (23 positive controls fired)
```

**Carried from round 4, re-verified by the gatekeeper at r4 and not modified
this round:** `check_321r4_m1.py` (invariants unchanged except that its emitted
criterion wording at L213-214 is superseded by this document's record, R5-D5);
`make_payload_src_r3.py` (builds `payload_src_r3.tex` from `payload_src_r2.tex`
by six asserted exactly-once replacements; **must be run from a copy outside
the repository if re-run at all**, since it writes `payload_src_r3.tex` into
its own directory and that file is pinned -- the r4 pack's warning stands);
`mc_321r3.py`, `ma_321r3.py`, `bound_321r3.py`, `verify_321r3.py` (all rc 0,
captures byte-identical); `explore_321r2.py`, `investigate_321r2.py`.

**`make_payload_r3.py` is NOT re-run and the certificate does NOT need re-running
for the round-5 record notes.** Reason (the gatekeeper's, `review-r4.md`:
"PRE, ANCHOR, INS and POST are all pinned and byte-verified, no script byte
changed, `chapters/` is clean, and the recorded certificate is complete"):
`CERT PASS`, 0 undefined references, 0 undefined citations, 0 multiply defined,
`bibtex Warning--: 0`, `Overfull hbox: total 1, > 2.0pt 0, max 0.245pt`, 712
pages, `git diff --check` rc=0 with the trailing-space control FIRED. The
payload bytes are identical to the certified ones (re-verified this round by
`pin_check_321r5.py`), so the certificate carries over byte-for-byte. If the
gatekeeper wants a re-run anyway, `make_payload_r3.py` reproduces it (building
in a throwaway directory outside the repository and removing it).

**POST accounting, recomputed independently this round by slicing and by
`splice_before`:** `1,804,399 + 6,893 = 1,811,292` = `len(post)` exactly; the
spliced file on disk is byte-identical to the recomputed splice; CRLF
`10,795 + 41 = 10,836`; backslash-count delta POST - PRE = `98,638 - 98,170 =
468` (the payload's LaTeX backslashes, asserted in the pin check).

---

## Supersession record

**Convention.** Every r1, r2, r3 and r4 file is kept byte-identical; they are
pinned records and control targets. `proposal-r4.md` is **not** edited in
place: `review-r4.md` pins it at `36093e86...` / 69,567 B. `proposal-r3.md` is
not edited in place either: `review-r3.md` pins it at `1cbabea8...` / 57,121
B. Round 5 is a new full document; the corrected passages are superseded by
this file and nowhere else. Any new script exists as a new `_r5`-tagged file.

All hashes below are sha256 of the live bytes, asserted against the recorded
pins by `pin_check_321r5.py` this round after every r5 write except this
document (42 pins, 0 mismatches), and recomputed for the four r5 files.

### Round-5 files (new)

| File | Bytes | sha256 |
|---|---|---|
| `pin_check_321r5.py` | 14,818 | `0fb44717bd466ae7b8dd113d9c438882ff2f7c966ac64229775e64e93f45f58d` |
| `out-pins-r5.txt` | 8,651 | `a4610e69031d1ddcf5b176d3dba621574b7a0158ae514fc4452b6034af9a2828` (CRLF 83, bare LF 0) |
| `criterion_check_321r5.py` | 10,108 | `8acf1a81cba5c0502ee9df700cb821136b272e293f295c27c790ce3aa02370e1` |
| `out-criterion-r5.txt` | 4,439 | `2fb0d4726cca37de9bf2b62bb59e5a2ea154f1889596e0260341cc1ac0ff0b3b` (CRLF 63, bare LF 0) |
| `proposal-r5.md` | (this file; hashed after write) | (recorded by the orchestrator) |

### Round-4 files: pinned, byte-identical, superseded only by this document

| File | Bytes | sha256 | Status |
|---|---|---|---|
| `proposal-r4.md` | 69,567 | `36093e8646abd2bb1e367a9f96dcdce1555d25aa930576959ace593ff00a7f81` | **byte-identical, never overwritten** (the pin recorded in `review-r4.md`). The ten passages listed in "Proposed changes" are **superseded by this document**; the rest stands |
| `review-r4.md` | 42,588 | `20690be55d984f1a87a5b996a564fdd2434586c7102fdb07ee1bfd11f4a30431` | gatekeeper record, untouched; first pinned here |
| `check_321r4_m1.py` | 18,967 | `4ffaeec0f296a52b74b823dd08e4d3cbd44e0325258abd5415a1b0bad18c8993` | byte-identical. Its L213-214 emitted criterion wording (conservative "iff") is superseded by this document's record; the assertion logic is unaffected (R5-D5) |
| `out-check-r4.txt` | 16,996 | `02036f946389b089cdd3b2374f9bdd8903ae7f4be9a73a7cbcc4122d37e524c1` | byte-identical (CRLF 246). Its L112 records the superseded wording; not edited |

### Round-3 files: pinned, byte-identical, superseded only by this document

| File | Bytes | sha256 | Status |
|---|---|---|---|
| `proposal-r3.md` | 57,121 | `1cbabea8fb5040df943b121ad570500b0a1a020deb5e041cfaaed72ea61ad58c` | **byte-identical, never overwritten.** L56 (`2.6e-09`) and L331-333 / L643-650 (the Abel attribution) are superseded by `proposal-r4.md`, whose corrections this document carries; the rest stands |
| `payload_src_r3.tex` | 6,850 | `8e71c16d714f19a78a4030f3bbe0fe5a93231eae0cae8eef8baa1bb7093c7c22` | **byte-identical. The integration payload. Not superseded.** |
| `appH-spliced-r3.tex` | 1,811,292 | `21f9e9562a6068368bf5aae228d3f5394356c1634b52a67d861bd0d1a3e70083` | **byte-identical. The POST the integrator splices. Not superseded.** |
| `review-r3.md` | 38,959 | `983f42b12dc14fa6761d0a1a50083ab86b861ff22f32c49a9128fcc884269ab6` | gatekeeper record, untouched |
| `make_payload_src_r3.py` | 7,467 | `e2444b00199b8a53b547af18e877cc6e334860178a8cf2da16652d2c7f36efa7` | byte-identical. Its L33-35 comment carries the superseded round-3 attribution ("the boundary terms of the Abel summation vanish only if the collar glues"); superseded by this document, not edited in place (the same convention as `proposal-r3.md`). The generator's output is unaffected. |
| `make_payload_r3.py` | 10,303 | `323483c1c827f2048e7a1ddb8c3a621649be126cb5cd8b354aaaccebe2ca1020` | byte-identical |
| `mc_321r3.py` | 20,333 | `37c37728aa6488e7f662d28fde034a0ca27a49df3ef9d4200c3223b9f270c667` | byte-identical |
| `ma_321r3.py` | 5,312 | `c60ece140144ae002311d48a29af8969f8544f6d8167ffa64af9fb2a78d3a1b2` | byte-identical |
| `bound_321r3.py` | 33,084 | `4da2addd283097fee12137dea04689adc3304f3f8d495ed256f8d413acce95a8` | byte-identical (m-5 recorded, not edited) |
| `verify_321r3.py` | 28,186 | `22d42ce8f3efebbb7812abb6cf2ff26e59d74144c59fc85f8ad03d0fddcd2f7f` | byte-identical |
| `out-mc-r3.txt` | 8,787 | `78a772c34a2f5aec47cfa488d4a8f4692877e102ab03ae1fb98ed8c99f46fecd` | byte-identical |
| `out-ma-r3.txt` | 2,707 | `e955ce01827707e21f329ebb99bd90669b23cc90ad2d2c9f2e01d540cf5ca372` | byte-identical |
| `out-bound-r3.txt` | 26,057 | `7d9a35face3aff002e901bb8b5af2471e7e7d61c61f64841dd9873fd578d1e6d` | byte-identical |
| `out-verify-r3.txt` | 11,039 | `d32bdf7ece73c503a3b54414cdd52cbaf53a728cbd34bfa448a6471aa43f1276` | byte-identical |
| `out-verify-r3-offdefault.txt` | 10,933 | `0dff399e8d3bbdf09c53e1eea7f6df304cf20921d9d3e66bdda8cf67459ace17` | byte-identical |
| `out-explore-r3.txt` | 9,116 | `3922298fdc5b92ec4dd473d3819d1d152157438ae1dd1f05c3e50792c2c9842b` | byte-identical |
| `out-investigate-r3.txt` | 3,896 | `726e4a4bf615588528d8b2b1fdb3c8566f05e626897dc1d34c8bd64cea3433bc` | byte-identical |
| `out-payload-r3.txt` | 3,841 | `3d21aea6bc033d18e9d711e0ef162d949d5c09c21969b1f8eff76a68394812c6` | byte-identical |

### Round-2 files: both hashes (superseded -> live), byte-identical

Carried from `proposal-r4.md`'s table, re-asserted by the pin check this round
(0 mismatches):

| File | r2 recorded | live | Bytes | Status |
|---|---|---|---|---|
| `verify_321r2.py` | `a735f6ad...` / 21,950 | `ff7e968f217352687182abb8d6121271e11e4f862f1beaa93cbf8c4aa562556e` | 22,027 | M-D closed at r3; the r2 row was stale, the live value re-pinned there and re-confirmed here and at r5 |
| `bound_321r2.py` | `ede6bf3c...` / 29,826 | `ede6bf3c73d4fd41709afe13cffe95752d72fdd75bbbacb697a3a15eca9d1672` | 29,826 | byte-identical; superseded by `bound_321r3.py` |
| `payload_src_r2.tex` | `50604627...` / 6,076 | `50604627cd72211abb0a11a0322c061f4f4b6a5e562b75870c32f4d2927c26a5` | 6,076 | byte-identical; superseded by `payload_src_r3.tex` |
| `make_payload_r2.py` | `73cc7f33...` / 3,041 | `73cc7f33d09940802cc06afefe35fa3e42af80ef4695e49bc25909338ab1b0b4` | 3,041 | byte-identical; superseded by `make_payload_r3.py` |
| `explore_321r2.py` | `3106efc3...` / 14,976 | `3106efc316a20e1d2c10f1c6243bb9f35463d47510c331b5c14f0deaf1e4044c` | 14,976 | byte-identical, **unchanged** (still imported by `check_321r4_m1.py` and `criterion_check_321r5.py` through `mc_321r3`) |
| `investigate_321r2.py` | `ff636171...` / 8,940 | `ff636171c9f5a343301d34bbfc5da2d52996996910eef534c5bd418dc6c6bd33` | 8,940 | byte-identical, **unchanged** |
| `appH-spliced-r2.tex` | `c7ccd143...` | `c7ccd143142fb61518a92744aeb4463e247f6a9e0e4fbac182a43673289d3367` | 1,810,518 | byte-identical; superseded by `appH-spliced-r3.tex` |
| `proposal-r2.md` | `091de3e9...` | `091de3e9535128a7db28c2a6eb045cd81cfb55dcdbe137f2bd28d90d3ba3b24a` | 59,293 | byte-identical, never overwritten |
| `review-r2.md` | -- | `944821cd3e6aebdc2fd24926965525095cbe4544a75056628acd61c6f2941f8b` | 39,152 | gatekeeper record, untouched |
| `out-bound-r2.txt` | -- | `822d3f66bbd6586e2cca9a0845bc91e9455c3b649c7277dd4e25ea9e838d3cec` | 23,380 | byte-identical |
| `out-verify-r2.txt` | -- | `4f526274e224af7695ca95a5dcec581e2a936387f3ac7d9fe20bc8e1d7856c27` | 9,225 | byte-identical |
| `out-verify-r2-offdefault.txt` | -- | `2e20df1d442ab4c1935a47116156e879e8436081d5174ed777d1dcc9a5e2379b` | 9,117 | byte-identical |
| `out-explore-r2.txt` | -- | `3922298fdc5b92ec4dd473d3819d1d152157438ae1dd1f05c3e50792c2c9842b` | 9,116 | byte-identical to `out-explore-r3.txt` (determinism) |
| `out-investigate-r2.txt` | -- | `726e4a4bf615588528d8b2b1fdb3c8566f05e626897dc1d34c8bd64cea3433bc` | 3,896 | byte-identical to `out-investigate-r3.txt` (determinism) |

### Round-1 files: byte-identical, untouched

`proposal-r1.md` `e2efcd533fbc87a3d01c8de55b65d9b412e54ac6e3bb25eb493cc96f2e26392b` /
31,061; `review-r1.md` `94f3de3b5236d5be4606725454c09b5a2433acb1ba81bb4fbc4e67ad1f9c4b76` /
36,100; `review-r1-provisional.md` `a734b20662bc930529efc21f5b20002e7b64827a01b657ed0442524f43b1a1de` /
30,464; `sme-consult-r1.md` `ccdc19bf6bb2115714abd53ca9f150554dccbe84bb74228330adbdc91e275e58` /
26,728; `explore_321.py` `cca2f1c072a0fc2c28abbc7f652778e7b00fd2473ca0f356ae58abb07228b264` /
7,190; `investigate_321.py` `592f4acdb40003050cc649cb0c8e3d99ea1c664d6b3f45062938b0e5f5bbd6bb` /
5,617; `verify_321.py` `52dc0d98d1e24f97cea290fcc61f69e60b0edcd810db8bcbb1e49e19b6a6e89b` /
12,050.

### Manuscript and report files (read-only this round)

`chapters/appH-microscopic-proofs.tex` (PRE) `ca2732c7...` / 1,804,399 B,
re-asserted; `chapters/ch17-agenda.tex` 40,850 B
`d21372c7cf796f05a6e8a86c01789332a26bbff1d603347e4444a07fe31f1ab6`;
`reports/ledger.md` and `reports/graph/frontier.yaml` are modified in the
working tree by the orchestrator's records (not by me; I made no write outside
this proposal folder); `reports/sme-scout-20261229-1113.md` 29,709 B,
`b8204d8653c44efc207604460f0ef91f5ade9ad892bc4388e900d1b3b27fc743`.

---

## Decisions Taken

All of the following are `RESEARCHER-DECISION` items routed by review-r4's
FLAGS, resolved here in favour of the NAMCG infrared derivation and the
full-GR (matrix-derived) derivation. None changes a status, priority or
completion label, Chapter 17 scope, the critical-path set or a core assumption.

**R5-D1 (m-A, required): option (i) -- replace the "iff" with the exact `u*`
form, add the conservative-bound sentence, relabel row 11 -- with the snippet's
conservative sentence corrected to "necessary but not sufficient".** Reasons:
the gatekeeper states option (i) is the smaller accurate record and matches
R4-D8's own stated preference to narrow rather than overstate; review-r4 m-A
says the round exists precisely to correct an over-generalised statement about
a hypothesis, and option (ii) would leave the over-generalised "iff" standing
in the record document. Both options favour the infrared derivation equally
(gatekeeper: "since no constant, hypothesis or scope changes"), so the decision
follows accuracy. Rejected alternatives:
- *Option (ii)* (keep the conservative form, relabel row 11) -- rejected for
  the reason above; it preserves r4's bytes at the cost of preserving the
  defect.
- *Applying snippet 1's sentence verbatim* -- rejected. Its direction
  ("sufficient to predict failure but not necessary") is reversed relative to
  (a) the snippet's own inequality `1 - S(u*) <= 1 - S(1 - 1/delta_s)`, which
  gives exact-fires `=>` conservative-fires (the conservative form is
  necessary), (b) the gatekeeper's own 143-case measurement, "always in the
  direction 'criterion says fails, (L1) actually holds'" (a firing without
  failure: not sufficient), and (c) my independent 27,439-setting scan (0
  exact-only fires, 445 conservative-only fires). The corrected wording is
  applied, the disagreement is stated with these reasons in "Research and
  reasoning" 1, and it is item 2 on the re-check list.
- *Extending the correction beyond m-A silently* -- rejected. The r4 L286
  lower-bound inequality and claim row 10's evidence cell are corrected as
  researcher-identified extensions of the same defect family, each flagged for
  re-derivation rather than folded in unnoticed.

**R5-D2 (m-B, required): option (i) -- the gatekeeper's recommendation --
carried in this document.** The note wording is the gatekeeper's, verbatim;
`proposal-r4.md` is frozen by its pin in `review-r4.md`, so the M-1-row
appendix and the supersession-row Status live in this document's supersession
table and "Research and reasoning" 2 instead of as edits to r4. Rejected
alternatives:
- *Option (ii)* (leave the enumeration at the two `proposal-r3.md` locations)
  -- rejected; the gatekeeper's own reason: it "leaves that path open" for a
  future agent to re-encounter the false reason in the pinned script.
- *Editing `make_payload_src_r3.py`* -- rejected; it is pinned
  (`e2444b00...` / 7,467 B), its byte identity is load-bearing (the generator
  rebuilds the certified payload source), the comment affects no output, and
  editing it would stale a hash recorded in two places for no mathematical
  gain -- the R4-D6 convention.

**R5-D3 (m-C, optional): applied.** The corrected teeth description is strictly
more accurate than the r4 sentence, costs nothing (no payload or script byte),
and this document restates the reproduction pack anyway, so carrying the r4
overstatement forward would be a defect I introduce rather than preserve.
Rejected alternative: leaving the r4 sentence untouched -- rejected for the
same reason.

**R5-D4 (trivial items): recorded with corrected conventions, not silently
corrected.** The line-count, ledger-numbering and frontier-range discrepancies
arise from three different counting conventions (LF count, content-fragment
count, `sed` universal-newline numbering); this document states each value
with its convention and re-measured every one this round. No new claim and no
new number is introduced.

**R5-D5 (the conservative wording in `check_321r4_m1.py` L213-214 and
`out-check-r4.txt` L112): recorded, not edited.** Both files are pinned; the
wording is emitted text whose assertion logic does not depend on it (the PC-9c
fire count is a measured count); editing either would stale hashes recorded in
the r4 tables and the review for no mathematical gain. The wording is
superseded by this document's record. Rejected alternative: editing the script
-- rejected per the R4-D6 convention.

**Carried forward unchanged** (all re-verified by the gatekeeper at r3/r4, none
reopened): R4-D1 ... R4-D8; r3's D1 (M-C repair option (a), carry the collar-end
boundary term), D3 (extend snippet 8 with the `p`-diagonal clause), D4 (ship
snippet 7 verbatim), D5 (narrow the kit's `process-language` word list), D6
(output-file naming), D7 ((L6) recorded, not shipped).

---

## Milestone assessment

**MILESTONE: none. Routine record-only revision round.** No `MILESTONE.md`
trigger fires: no status, priority or completion classification changes; no
definition, assumption or scope statement in the manuscript changes; nothing is
derived toward `ass:dictionary`; the package remains a conditional bound on one
constructed family. Round 5 adds no new mathematics toward the mission: the
m-A correction refines a measurement criterion internal to the package's own
counterexample record. The gatekeeper assessed MILESTONE none at r2, r3 and
r4, and round 5 adds nothing above that.

**Recorded observation for the orchestrator and pathfinder -- no action taken
by me, carried forward from round 4 with the gatekeeper's added condition.**
The frontier edge `A.omega-eps-compact-support-profile-fixed-width`
(`reports/graph/frontier.yaml` L5550-5575, exact block boundary, re-read this
round) lists two `requires_symbols` clauses: (1) a compactly supported profile
at fixed physical width with `Xi = [T, chi]` real antisymmetric, and (2) "a
bound, or a sub-polynomial growth, of the corresponding `C_2` under refinement
-- the undischarged second clause of the parent edge, and its stated success
criterion". Its `post330_note` records `state: untried` and rank 1 -> 2 behind
`A.omega-eps-C2-spectral-bound-or-nonconvergence`.

If this package is integrated, the payload supplies a **conditional,
hypothesis-bounded candidate discharge of both clauses for the stated
subfamily**: the profile is constructed (clause 1) and `C_2(n) <= A^2 Psi`
uniformly in `n` for `n >= 3` (clause 2). I make **no** state change, propose
**no** label change, and attach the four scope conditions that any such update
must carry (r4's list, unchanged): the bound is conditional on H1-H3 as stated
and is not a bound for an arbitrary compactly supported profile; it is loose by
seven orders of magnitude (`C_2/bound` between `2.864e-09` and `2.112e-08`),
so it settles boundedness and says nothing about the growth rate, and the
measured compact-support exponents (C8: `alpha(16..1024)` = `+0.108`, `+0.056`,
`+0.036` at `b = 0.05, 0.10, 0.20`) are consistent with it but are not derived
from it; it does not touch Problem A's target, and the edge's
`closure_relevance: gate` is about the parent edge's growth clause, not about
`ass:dictionary`; and the discharge is for the **repaired** constant
`K = 40 M_1 + 4 M_2`, so any frontier note quoting an `A` must use the r3
value, not the r2 one. Whether that discharges the edge is the planner's and
the author's call, not mine.

**Avenues that could still favour the infrared / full-GR derivation, ranked.**
Carried from round 4, whose ranking the gatekeeper confirmed at r4 (review-r4:
"I confirm the researcher's r4 ranking ... and change no rank") and which round
5 does not change: round 5 produced no new positive derivation data for any
avenue -- the exact-criterion derivation is internal to the package's record.
Per the 2026-11-20 directive the ranking stays derivation-first:

1. **A cancellation route for the `tanh` family.** Most promising and
   positive-aimed: the obstruction is precisely identified (non-vanishing end
   data of size independent of `n`, giving a surviving `O(n/q)` first Abel
   term), and r4 sharpens what a cancellation argument must beat -- the Abel
   boundary terms already vanish for the compact family (H1 alone), so any
   gain must come from the interior of the collar, not from the ends.
2. **The continuum question for the compact family.** Boundedness is
   established and the chain is class-complete; convergence plus
   identification of the limit is the next step that would actually feed
   `ass:dictionary`. Currently fit-grade only.
3. **Relaxing H1 (strictly interior collar).** The `8 M_1` term is entirely a
   collar-end effect bought by gluing through (L1); the gatekeeper's `R(t)`
   test shows a collar reaching the end would break both ends' gluing
   arguments at once, so a variant absorbing it must handle the left-end jump
   `1 - S(u*)` and the right-end jump `S(u_right)` separately -- now with the
   exact forms. Within-core; I do not originate it.
4. **Relaxing the `C^2` clause.** A `C^{1,1}` or bounded-variation-on-the-collar
   hypothesis would admit the 400-point table step; (L1), (L3) and (L4) need
   only `C^2` in the bulk, so the narrowing is local to (L2).
5. **Tightening the bound.** Real but lowest value per unit effort: the slack
   is in U-L3 (loose 40-140x) and in the un-optimized `K`. Does not change the
   claim's scope.
6. **Avenue 1 itself**, the rank-1 relaxation
   (`A.omega-eps-compact-support-profile-fixed-width`, `frontier.yaml`
   L5550-5575, `state: untried`, `closure_relevance: gate`, `rank_post330: 2`).
   OPEN; R-1 is exactly the input it needs, and option (a) removes the extra
   hypothesis a later profile would otherwise have to re-check.

**None of these transfers to the gating matrix-to-modular map.** Stated plainly
for the orchestrator: this package is not progress on A's gating step, and
round 5 does not change that.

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
  exactly once (kit guard `closer-count`, positive control fired). Round 5
  changes no payload byte, and the census was re-verified this round by
  `pin_check_321r5.py`: `Status:` 11/11, `Priority:` 11/11, `Completion:` 11/11,
  `CRITICAL PATH` 12/12 (delta 0 for all four); `PROGRAMME CONDITIONAL` 102 ->
  103 (delta +1, the payload closer).

---

## Author decision needed

**None from this round.** The two routed `RESEARCHER-DECISION` items (m-A,
m-B) are resolved in "Decisions Taken" R5-D1 and R5-D2 in favour of the
infrared derivation; m-C and the trivial items are routine record choices. One
disagreement with a gatekeeper-supplied wording (the snippet-1 direction) is
stated with mathematical reasons in R5-D1 and routed to the round-5 gatekeeper
for re-check, not to the author. Nothing in this package touches the NAMCG
core, and spacetime and the metric remain emergent.

Two items are **carried, not raised**:

1. The protocol-3(a) literal full scan is **UNDISCHARGED** (last literal scan
   ordinal 222 / gk310, carried through ordinal 230), and `reports/ledger.md`
   L9924 records the structural-issue author decision -- a purpose-built
   chunked scan agent or an accepted substitute protocol -- as **open**. That
   is an author question about review capacity, not about this package's
   mathematics, and I do not adjudicate it.
2. The D1 / G-derived vs D / G naming discrepancy between `CLAUDE.md` rule 1 /
   Chapter 17 and the ledger appendix ("Target and status"). Author question;
   flagged at r3 and r4, still open, not mine to resolve.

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
   the ledger records it as unproved. No finding of round 5 transfers to it.
2. **For the frontier edge** `A.omega-eps-compact-support-profile-fixed-width`:
   nothing further is needed *from this package* if the observation above is
   accepted; what remains is (i) the growth *rate*, which the bound does not
   give, and (ii) the sharp-region admissibility question (`appH` L3164: the
   tension is conditional on the dictionary consuming only sharp regions,
   which is not established).
3. **Within this package, if it is to be integrated:** nothing further from
   me. The gatekeeper's disposition at r4 is *revise the record, then
   integrate*; the record is revised by this document; the payload is
   byte-identical to the pins the gatekeeper named. The remaining steps are
   the round-5 gatekeeper check (scope: the two record notes plus byte
   identity; the certificate does not need re-running) and the integrator's
   splice, both of which must re-verify the anchor against the tree at
   integration time.
4. **Not open, but recorded so it is not lost:** the (L6) refinement
   `K = 32M_1 + 4M_2` (recorded, not shipped); the m-3 gloss gap (recorded,
   not shipped); the m-4 repetition (accepted as shipped); the m-5 header lag
   (recorded); the 400-point table step is `C^2` only up to the table (`m10`)
   and (L2) is not asserted for it; the mechanism behind the measured
   compact-support exponents remains unresolved (r1 finding M2, recomputed at
   r2); the conservative-criterion wording emitted by `check_321r4_m1.py`
   L213-214 and recorded in `out-check-r4.txt` L112 (superseded by this
   document's record; pinned, not edited); the two floating-point branch-shift
   corners `n=100, c=0.28` and `n=200, c=0.14` (artifacts of the builder's
   floating-point evaluation at equality settings; the criterion is unaffected;
   a robust-evaluation builder would be a new script and a new package); and
   the direction correction to review-r4 snippet 1 (pending the round-5
   gatekeeper's re-check).

---

## Special instructions for the gatekeeper

**Round-5 verification scope.** Per the dispatch: the two record notes (m-A,
m-B) plus byte identity are the verification scope. **The certificate does not
need re-running**: PRE, ANCHOR, INS and POST are all pinned and byte-verified
(`pin_check_321r5.py` re-asserts every pin from live bytes in one command --
that is the byte-identity half), no script byte changed, `chapters/` is clean,
and the recorded certificate is complete (`CERT PASS`, 0 undefined refs /
citations, 0 Overfull above 2pt, max 0.245pt, 712 pages, `git diff --check`
clean with control fired; `review-r4.md`). The mathematics half is the m-A
derivation and cross-check in "Research and reasoning" 1, which I ask you to
re-derive; everything else in this document is carry-forward of material you
verified at r3/r4.

**Scope limits -- what must not be asserted.**

- The payload establishes a **uniform bound** on `C_2` for the compact-support
  monotone-step family. It is **not** a convergence proof, does **not**
  identify the limit, and **closes nothing in Problem A**. The payload says so
  itself in its closing sentences; do not let an integration drop them.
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
  (construction-dependent: 2 of 15 for `A`, 0 of 15 for `B`), and the exact
  criterion is `1 - S(u*) > M_1/delta_s` with
  `u* = (y_1 - (floor(y_0)+1))/delta_s`; the conservative `1-1/delta_s` form
  is necessary but not sufficient. Do not state "the bound fails without
  gluing" without that qualification.
- **The exact-criterion derivation is on the subclass (star)** (`S(0)=0`,
  nondecreasing, `M_1`-Lipschitz). For a step without `S(0)=0` (the
  gatekeeper's `R(t)`), the right-end jump `S(u_right)` is an additional
  failure candidate (`R(t)` fails 15/15, all at the right end); do not state
  the left-end "iff" for arbitrary non-gluing steps outside (star).
- The m-c sentence is a statement that the *constant produced by the
  one-difference envelope method* is infinite. It is **not** a statement that
  `C_2` is unbounded, and the `tanh` `C_2` is empirically bounded.
- The `184.9` factor is **construction-dependent** and should not be quoted as
  *the* literal-reading factor; the reproducible values are `108.5` (`n=64,
  c=0.25`, linear) and `8103.8` (`n=256, c=0.25`, linear).
- No status, priority, completion classification or frontier state is changed.

**What to re-check.**

1. **The exact-criterion derivation** ("Research and reasoning" 1): the
   first-difference classification (plateau, tail, interior ramp, right-end
   transition, left-end transition) and the mean-value-theorem bounds, in
   particular the "only if" direction (no component except the left jump can
   exceed `M_1/delta_s`) and the right-end bound `S(u_right) <= M_1/delta_s`,
   which uses `S(0)=0`.
2. **The direction correction** -- my disagreement with `review-r4.md` snippet
   1's sentence "sufficient to predict failure but not necessary". The three
   points to address if you keep the original wording: (a) the snippet's own
   inequality `1 - S(u*) <= 1 - S(1 - 1/delta_s)` gives exact-fires `=>`
   conservative-fires, i.e. necessity; (b) your own 143-case measurement is
   "always in the direction 'criterion says fails, (L1) actually holds'",
   i.e. failure of sufficiency; (c) my 27,439-setting scan gives 0 exact-only
   fires and 445 conservative-only fires.
3. **The r4 L286 extension and its witness** (`n=38, c=0.66`, H1 true:
   `J = 0.052310277 <= bound = 0.055821372 < Q = 0.056172003`, measured
   `sup = 0.055707270 < Q`): that the r4 lower bound `sup|D chi| >= 1 -
   S(1-1/delta_s)` fails at all 447 conservative-vs-measured disagreement
   settings of the H1-true grid (469 without the H1 filter), and that the
   corrected statements preserve the substantive "vanishes for every
   `delta_s` only if `S(1) = 1`" claim.
4. **The two corner settings** (`n=100, c=0.28`; `n=200, c=0.14`): whether the
   artifact account is right -- `delta_s = 28.000000000000004` not exactly
   representable, `y_0` integer, builder `u(y_0) = 0.9999999999999999 < 1`,
   ideal stencil predicts failure (`J = 0.05514759475218667 > bound =
   0.04999999999999999`), realized shifted stencil has real jump
   `1 - S(1) = 0.05` equal to the real bound, double rounding measures
   `0.04999999999999993` a few ulps below.
5. **The m-B note** (verbatim application; `make_payload_src_r3.py` not
   edited; generator output unaffected) and the **m-C teeth description**
   ("at least one setting"; hardcoded denominator and survivor names; dynamic
   numerators).
6. **Claim row 10's correction** -- a researcher-identified extension of m-A
   that the r4 finding did not enumerate; re-derive it or reject it.
7. **The supersession discipline.** No r1-r4 file changed: `pin_check_321r5.py`
   re-asserts all 42 pins plus PRE from live bytes (0 mismatches);
   `proposal-r4.md` is still `36093e86...` / 69,567 B; `proposal-r3.md` is
   still `1cbabea8...` / 57,121 B; `review-r4.md` is first-pinned here at
   `20690be5...` / 42,588 B.
8. **That the payload really is unchanged.** `payload_src_r3.tex`
   `8e71c16d...` / 6,850 B; canonical CRLF `INS` `ca4d0ed5...` / 6,893 B,
   recomputed from the LF source through the kit's own `to_crlf_payload`; POST
   `21f9e956...` / 1,811,292 B, recomputed through `splice_before` and by
   slicing `PRE` `ca2732c7...` / 1,804,399 B. `PRE + INS = POST` exactly.

**Reproduction.** Everything in "Reproduction pack (round 5)" above is
re-runnable from a clean checkout of the proposal folder.
`pin_check_321r5.py` and `criterion_check_321r5.py` write nothing themselves
(stdout only; the captures `out-pins-r5.txt` and `out-criterion-r5.txt` are
made by shell redirection, the package convention) and no script in this
package writes outside `proposals/321-a-c2-spectral-bound/`; the r3
certificate, if re-run, builds in a throwaway directory outside the repository
and removes it. Note that `out-pins-r5.txt` was captured before this document
existed: a re-run lists 47 files (`proposal-r5.md` appearing as PIN-NONE with
the hash recorded by the orchestrator); the 42-pin assertion and every other
invariant are unchanged.