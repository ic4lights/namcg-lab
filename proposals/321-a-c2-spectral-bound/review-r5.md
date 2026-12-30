VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict

The central m-A question resolves in the researcher's favour — I re-derived the direction from first principles and the conservative form is **necessary but not sufficient**, so `review-r4.md` snippet 1 is reversed — and all nine headline counts, all four payload pins and every supersession pin reproduce, but three wording/hypothesis-precision defects in the r5 record itself need one-line corrections before integration.

## Source reading

**Digest + targeted reads with live-byte re-pinning. No full scan performed and no full scan claimed.** Digest status: `make_digest.py --check` is vacuous on this permanently-dirty tree (per the standing memory note), so I re-pinned every load-bearing file from live bytes rather than relying on the digest. Files read in full this round: `proposal-r5.md` (86,371 B, `5a50ba31…`, 1,328 lines), `review-r4.md` (42,588 B, `20690be5…`, 263 lines), `proposal-r4.md` (69,567 B, `36093e86…`), `proposal-r3.md` (57,121 B, `1cbabea8…`), `criterion_check_321r5.py` (229 lines), `pin_check_321r5.py` (244 lines), `out-criterion-r5.txt`, `out-pins-r5.txt`, `MILESTONE.md`, plus the Problem A / D / N ledger entries and all eleven critical-path status rows in `chapters/appH-microscopic-proofs.tex` and `chapters/ch17-agenda.tex`. `chapters/` is clean (0 diff lines); the four `git status` entries are the expected ones. Nothing was unreadable.

**Protocol 3(a) (full scan on every 5th integrated item): UNDISCHARGED. Carried forward as an OPEN AUTHOR QUESTION. Not resolved here** — it is a scan-cadence question the author sets, and no integration occurred this round.

## Claim under review

**The r5 claim (record-only, no payload change).** On the compact-support monotone-step collar family with subclass **(star)** (`S(0)=0`, `S` nondecreasing, `M_1`-Lipschitz on `[0,1]`):

1. The exact collar-end criterion is `(L1) fails ⟺ 1 − S(u*) > M_1/delta_s` with `u* = (y_1 − (floor(y_0)+1))/delta_s ∈ [1 − 1/delta_s, 1)`, left endpoint iff `y_0` is an integer.
2. The conservative form `1 − S(1 − 1/delta_s) > M_1/delta_s` is **necessary but not sufficient** for (L1) failure, and `review-r4.md` snippet 1 stated this backwards.
3. The r4 L286 lower bound `sup|D chi| >= 1 − S(1 − 1/delta_s)` fails at **all** disagreement settings; the correct general statements are `sup|D chi| >= 1 − S(u*)` with `1 − S(u*) <= 1 − S(1 − 1/delta_s)`.
4. The two exact-vs-measured disagreements on the r5 grid are floating-point branch-shift artifacts at equality settings, not criterion failures.

**Original target.** This package is the evidence cell for row 10/11 of its own claim table and for the collar-end first-difference bound (L1) that feeds Problem A's chain.

`Status: OPEN. Priority: CRITICAL PATH.` — Problem A (`ass:dictionary`), as quoted verbatim from the live problem-ledger appendix. Package 321 **closes nothing** in Problem A; rows 18/19/20 of its own table record `C_2` convergence, limit identification and anything about Problem A's target as **unresolved / not claimed**. No status, priority or completion classification is proposed to change.

## Checks performed

**Reproduction pack run first, as required.**

| Check | Result |
|---|---|
| `python scripts/payload_kit.py selftest` | `SELFTEST PASS`, 23 positive controls |
| `python -I criterion_check_321r5.py` | rc=0; output **byte-identical** to `out-criterion-r5.txt` |
| `python -I pin_check_321r5.py` | rc=0; reproduces `out-pins-r5.txt` modulo the single documented 46→47 line — **benign** (`proposal-r5.md` now exists in the folder and is reported as `PIN-NONE`; the 42-pin assertion set is unchanged) |

Both scripts are stdout-only with no writes. Both were run with `-I`. No repo drift before or after (4 `git status` entries, `chapters/` 0 lines, 49 folder files before and after).

**Independent re-derivation (mandatory; the pack accelerates but never replaces this).** I re-derived the component classification and the inequality direction from scratch, in my own scripts outside the repository (`C:\Users\redgi\gk321r5\gk_indep.py`, `gk_h1.py`, `gk_pins.py`, `gk_eq.py`, `gk_eq2.py`, `gk_eq3.py`, `gk_star.py`), with my own collar and chi builder rather than importing the pack's; my builder agreed with the pack's on six cross-check settings.

*Direction, from first principles.* `u(y) = (y_1 − y)/delta_s` is decreasing. With `y_0 = floor(y_0) + f`, `f ∈ [0,1)`: `u(floor(y_0)) = 1 + f/delta_s >= 1`, so `chi = 1` at that site, and the next site carries `u* = 1 + (f−1)/delta_s ∈ [1 − 1/delta_s, 1)`. Since `S` is nondecreasing and `u* >= 1 − 1/delta_s`, `S(u*) >= S(1 − 1/delta_s)`, hence **`J := 1 − S(u*) <= Q := 1 − S(1 − 1/delta_s)`**, with equality iff `f = 0` (`S` strictly increasing — I measured `min S' = 0.05 > 0` on the pack step). Exact fires ⟺ `J > bound`; conservative fires ⟺ `Q > bound`. Since `J <= Q`: `J > bound ⟹ Q > bound`, i.e. **(L1) fails ⟹ the conservative form fires ⟹ the conservative form is NECESSARY**. The converse fails (445 measured settings), so **NOT sufficient**.

*Component classification.* plateau 0; tail 0; interior ramp `<= M_1/delta_s` by the mean value theorem; right-end transition `S(u_right) − S(0) <= M_1 u_right <= M_1/delta_s` (uses `S(0)=0`); left-end transition `= 1 − S(u*)` exactly. Every non-left component is `<= bound`, so the "only if" direction of the iff holds. **The iff is valid as an iff on (star).**

**Every headline count reproduced exactly**, with my own H1-filtered scan: 27,439 settings; `J == Q` at 689; `J < Q` at 26,750; both fire 21,446; **exact-only 0**; **conservative-only 445**; neither 5,548; exact-vs-measured disagreements **2**; conservative-vs-measured disagreements **447**. Also reproduced: the unfiltered conservative-only count **469** (24 extra, collars violating strict interiority), the witness `n=38, c=0.66` in full (`y_0=6.46`, `m=4`, `ds=25.08`, `u*=0.978468900`, `J=0.052310277`, `bound=0.055821372`, `Q=0.056172003`, `sup=0.055707270`), both corners (`ds=28.000000000000004`, `y_0=36.0/86.0`, builder `u(y_0)=0.9999999999999999`, `J=Q=0.055147594752186668`, `bound=0.049999999999999989`, `sup=0.049999999999999933`), and the anchor `n=256, c=0.25` (`u*=63/64`, `J=sup=0.051433563`, `|J−sup|=0`).

I independently confirmed the corner mechanism: with `ds` inexact and `y_0` integer, `u(y_0)` evaluates one ulp below 1, so the builder assigns `chi(y_0) ≈ S(1) = 0.95` instead of the idealized `1`, collapsing the left-end jump to `≈ 0.05` and putting the measured `sup` just under `bound`. Row 21's characterization ("floating-point branch-shift artifacts at equality settings, not criterion failures") is **correct**.

**Payload identity and certificate — reasoning stated explicitly.** I recomputed all four pins from live bytes two ways: through the kit's `to_crlf_payload` / `splice_before`, and by direct slicing. All four **MATCH**. `PRE + INS == POST` (1,804,399 + 6,893 = 1,811,292). Anchor unique at byte 469775, preceded by a CRLF blank line. CRLF census 10,795 + 41 = 10,836. Backslash-delta 468 (item-144 escape guard). Because (i) all four pins are byte-identical, (ii) no generator or script byte changed (`make_payload_src_r3.py` unedited at `e2444b00…` / 7,467 B), and (iii) `chapters/` is clean at 0 diff lines, the round-3 out-of-repo compile certificate is a deterministic function of unchanged inputs and **remains valid; re-running `pdflatex` is not required**.

**Supersession.** All 42 pins in `pin_check_321r5.py` `PINS` recomputed: **MATCH**. Every r1–r4 file is byte-identical to its recorded pin, and `proposal-r5.md` carries a supersession table recording **both** hashes for superseded files (verified for `verify_321r2.py` and the rest).

**m-B.** Both verbatim notes are applied character-for-character to the M-1 disposition row and the `make_payload_src_r3.py` supersession row. `make_payload_src_r3.py` is unedited; its comment block spans L31–35, the superseded clause spans **L33–34** (grep hit L34), and `E_MB_NEW` correctly states the monotone step with `S(0)=0, S(1)=1, 0<=S<=1`.

**m-C.** Verified at the source: `assert fire` (L203) and `assert fire2` (L258) are truthiness asserts on lists, so they require **at least one** firing setting — the document's description is accurate. The hardcoded `"12"` denominators and survivor names sit at L207–209 and L259–260 with dynamic numerators (`len(ng2)`, `len(fire2)`), as described.

**Rule-7 audit on all new and carried numbers.** New: 27,439 / 445 / 447 / 0 / 2 / 689 / 26,750 / 21,446 / 5,548 / 469 / 24 / 38 / 0.66 / 63-of-64 / 8-of-12 / 9-of-12 / `M_1 = 1.40` — all reproduced by my own runs. Carried: 143, 11,266, 1,029, 5,840, 2.864e-09, 2.112e-08 — all traced to `review-r4.md`. **No invented numbers.** The A/B construction counts were also traced: `review-r4.md` L70 gives `A` firing 13 of 15 and `B` firing 15 of 15, whose complements are the 2-of-15 and 0-of-15 **survivor** counts quoted at `review-r4.md` L186.

**Content, labels, scope.** `Affected labels: none` — confirmed; census deltas 0 against all eleven critical-path rows re-verified against live bytes. Honest scope unchanged: a uniform bound on the compact-support monotone-step family, not a convergence proof, not a limit identification, closing nothing in Problem A. Every r4 finding is dispositioned; no new unaddressed claim. I audited every `necessary` / `sufficient` occurrence in r5: all consistent, with the reversed wording appearing **only** inside quotations of `review-r4.md`. No citation is shipped and no BibTeX entry is new, so `citecheck.py` has nothing to check and the package makes no claim of having checked literature — I concur, and mark **no literature independently verified this round**.

**Not verified:** nothing in this package is unverifiable; the only evidence I could not check is the (nonexistent) literature check, which the package correctly declines to claim.

## Findings

**Minor 1 — subclass (star) as stated omits the range condition the left-jump identity uses.**
Location: `proposal-r5.md` L276–282 (the (star) definition) and L1258–1262 (the scope bullet), against the derivation's step "left-end transition …: jump `= 1 − S(u*)`, exactly".
Finding: the identity "jump `= 1 − S(u*)`" is the *absolute value* of the first difference only when `S(u*) <= 1`. If `S(1) > 1`, the left-end component is `S(u*) − 1` and the criterion inverts. The stated (star) is `{S(0)=0, nondecreasing, M_1-Lipschitz}`, which does not exclude this.
Reason: I tested it. `S(t) = 2t` satisfies all three stated conditions (`S(0)=0`, nondecreasing, 2-Lipschitz) and is therefore in the stated (star), yet the criterion disagrees with the measurement at **4,150 of 4,160** settings. By contrast `S(t)=0.9t` gives 1 disagreement (a known float corner) and the pack step gives 1 (`n=100, c=0.28`, the documented corner) — which isolates the range condition, not monotonicity or `S(0)=0`, as the real hypothesis dependency. The scope bullet at L1258–1262 warns only about the `S(0)=0` dependency, so the omission is consistent across both sites.
Impact: **no shipped claim or number changes.** The package's H2/H3 do state `0 <= S <= 1`, every pack step satisfies it, and the gatekeeper's `A` (0.93, `A(1)=0.93`) and `B` (0.70) also satisfy it, so the "so do the gatekeeper's `A` and `B`" claim at L282 is true.
Required action: state the range condition. Smallest accurate record — add `0 <= S <= 1` to the (star) definition at L276–282 and to the scope bullet at L1258–1262. An equally correct alternative is to restate the left-end component as `|1 − S(u*)|` and record that the criterion as written uses `S(u*) <= 1`. I recommend the first (it records the hypothesis the package already assumes rather than weakening the identity), but the choice of phrasing is the researcher's; either is a wording-only change with no new physics and no new assumption.

**Minor 2 — the "exactly the `y_0`-integer settings" gloss is not a biconditional.**
Location: `proposal-r5.md` L362–363.
Finding: "exact equality `J == Q` at **689** settings — exactly the `y_0`-integer settings". The count 689 is correct and reproduces, but the converse fails.
Reason: the 689 comprise 683 settings where `float(y_0).is_integer()` plus 6 where `y_0` sits one ulp above the integer and `u*` agrees with `1 − 1/delta_s` to within 1e-15. Separately, there are **704** mathematically-integer-`y_0` settings on the scanned grid (`n(100 − ci) % 200 == 0`), of which **15 do not give `J == Q`**: there the float `y_0` lands a few ulps *below* the integer (e.g. `10.999999999999998`), so `floor` drops a site, `u* ≈ 1` and `J = 1 − S(1) = 0.05 ≠ Q`. This is the mirror image of the documented branch-shift corner.
Impact: **no reported number changes.** I checked all 15 individually: none is an exact-vs-measured disagreement (all have `J <= bound`), so the "2 corners" count is unaffected, and the 445 / 447 counts are unaffected (one of the 15, `n=50, c=0.56`, is inside the 445).
Required action: qualify the gloss — e.g. "the `y_0`-integer settings at which the float `y_0` does not fall a few ulps below the integer (15 of the 704 integer-`y_0` settings on the grid do, and none of them is an exact-vs-measured disagreement)". Wording only.

**Minor 3 — the A/B construction counts are stated in a failure-count frame but are survivor counts.**
Location: `proposal-r5.md` L730–731 and L1252–1253.
Finding: both read "it fails at 9 of the 12 settings tested on the pack grid (construction-dependent: 2 of 15 for `A`, 0 of 15 for `B`)". Under the parallel reading the parenthetical asserts that `A` fails at 2 of 15 and `B` at 0 of 15.
Reason: `review-r4.md` L70 records `A` firing at **13 of 15** and `B` at **15 of 15**; 2-of-15 and 0-of-15 are the *survivor* counts, and `review-r4.md` L186 labels them as such ("The survivor count is construction- and grid-dependent — 3 of 12 …, 2 of 15 for my `A`, 0 of 15 for my `B`"). As written, "0 of 15 for `B`" is false in a failure frame, and in a survivor frame it does not support the qualification it is attached to ("(L1) does not fail for every non-gluing step") — `B` fails at *every* setting. Note also that "9 of 12" is the pack step's *fire* count (3 survivors), so the parenthetical mixes both conventions in one frame. This is new in r5: `proposal-r4.md` contains no "of 15" counts at all, and its bullet said only "it fails at 9 of the 12 settings tested". The two other r5 sites (L457–458, L602–603) state them correctly, explicitly labelled as survivor counts.
Required action: label the counts at both sites — either "survives at 2 of 15 for `A`, 0 of 15 for `B`", or use the fire counts "13 of 15 for `A`, 15 of 15 for `B`" with the lead-in rephrased. Wording only; no new physics.

**Trivial (a) — witness `delta_s` rendered at one decimal.**
Location: `proposal-r5.md` L417. The parenthetical gives `delta_s = 25.1` for `n=38, c=0.66`; the exact value is `0.66 × 38 = 25.08`, which is the `%.1f` rendering of the reproduction command's output. The same parenthetical gives `y_0 = 6.46` and `y_1 = 31.54` to two decimals, and `31.54 − 6.46 = 25.08 ≠ 25.1`, so the three values are not mutually consistent. Suggest `25.08`.

**Trivial (b) — claim-classification row 11's class label.**
Location: `proposal-r5.md` L645. Row 11 carries "established measurement", described as "the gatekeeper's verbatim class". Since r5 now *derives* the iff in "Research and reasoning" 1 and the overlapping new row 21 (L655) carries "established derivation and measurement", row 11's class is the weaker of the two for the same statement. Nothing is overstated — the cell text itself says "the form is derived … and cross-checked at 27,439 settings" — so this is a labelling consistency point, not an error. Options: align row 11 to row 21's class, or leave it as the r4 verbatim class and let row 21 carry the derivation. Researcher's choice; no effect on any claim.

**Recorded, not a finding against the researcher — `review-r4.md` snippet 1 is reversed (gatekeeper-side imprecision).**
`review-r4.md` snippet 1 quotes the correct inequality `1 − S(u*) <= 1 − S(1 − 1/delta_s)` and then concludes the conservative form "is sufficient to predict failure but not necessary". That conclusion is the reverse of what the quoted inequality yields, so the snippet is **internally inconsistent**, and it is also refuted by r4's own measurement direction ("always in the direction 'criterion says fails, (L1) actually holds'", 143 cases, 0 in the other direction) — a firing without a failure is by definition not sufficient. The researcher's correction is right and the shipped wording at L315–334 is correct.

**This is NOT `PRIOR-CLAIM-ERROR`.** Three independent reasons: (i) `chapters/` is clean at 0 diff lines and package 321 has never been integrated; (ii) the wording never reached the payload — `payload_src_r3.tex` contains 0 occurrences of `1 − 1/delta_s`, `u^*` or `floor`; (iii) r4's verdict was ACCEPT WITH REQUIRED REVISIONS, not a bare ACCEPT, and the reversed sentence was a *proposed* markdown record note. r4's m-A *finding body* is also correct (it identifies the conservative form as using the worst-case jump over the fractional part of `y_0`); the error is confined to the one summary sentence in the corrected snippet. Same standing as the r3 184.9 ruling.

## Scope of what is established

**Proved / established derivation (within this package's hypotheses).**
- The exact collar-end criterion `(L1) fails ⟺ 1 − S(u*) > M_1/delta_s` on subclass (star) **as extended by the range condition `S <= 1`** (Minor 1). I re-derived the five-component classification independently and confirmed the "only if" direction.
- `J = 1 − S(u*) <= Q = 1 − S(1 − 1/delta_s)`, equality iff `y_0` integer.
- The conservative form is **necessary but not sufficient** for (L1) failure. Necessary: `J <= Q` and exact-fires ⟹ conservative-fires. Not sufficient: 445 measured settings.
- The r4 L286 lower bound `sup|D chi| >= 1 − S(1 − 1/delta_s)` fails at all 447 disagreement settings; the correct general statements are `sup|D chi| >= 1 − S(u*)` and `1 − S(u*) <= Q`. **DERIVED**, and correctly flagged in the proposal as a researcher-identified extension rather than gatekeeper-supplied (L419–422).
- The two exact-vs-measured disagreements are floating-point branch-shift artifacts; mechanism confirmed by me at the bit level.

**Established measurement (not derivation).** All nine headline counts, the witness, both corners, the anchor identity, the 8-of-12 and 9-of-12 pack-grid counts. These are grid measurements over `n = 16…399`, `c ∈ {0.05,…,0.77}`, `delta_s >= 1`, H1 true; they support but do not prove the general statements.

**Conditional.** Row 13's `C_2(n) <= A^2 Psi` for `n >= 3` remains conditional on H1–H3 as stated. Row 10's load-bearing status of the gluing conditions is a derived-and-measured statement about the collar bound, scoped to (star) plus `S(0)=0` per end.

**Open, unchanged.** Rows 18 (`C_2` converges to a continuum value), 19 (the limit is identified), 20 (anything about Problem A's target) — all **unresolved, not claimed**. Problem A `Status: OPEN. Priority: CRITICAL PATH.` This package closes nothing in it.

**PROGRAMME-CONDITIONAL.** The (L1) collar-end first-difference bound is an input to Problem A's chain, not a step of it. Correcting its evidence cell narrows a generalisation the record had overstated; it does not derive, weaken or remove any link in the matrix-derived chain.

**Relaxations that could still favour the derivation, ranked** (scope statements only; I am not originating research). This round is not a no-go on a target, so the ranking is about which hypothesis in the (L1) input is most worth relaxing for Problem A:
1. **H1, strict interiority of the collar at fixed physical width.** The 24 extra conservative-only settings appear the moment H1 is dropped, and the branch-shift corners live exactly at H1's boundary (`y_0` integer). H1 is the hypothesis the measured evidence is most sensitive to, and it is the one whose physical justification (fixed width as `n → ∞`) is stated rather than derived.
2. **The `M_1`-Lipschitz normalization itself.** The exact criterion shows the firing is governed by the left-end jump `1 − S(u*)` against `M_1/delta_s`; for steps whose `S` rises steeply just below 1, the ratio `S'(1−)/M_1` is what decides. A route that controls this ratio rather than assuming a global Lipschitz constant would relax both H2 and H3 at once.
3. **The gluing conditions `S(0)=0, S(1)=1`.** The package now measures precisely which end each serves (`R(t)` fails 15/15, all at the right end), so a step satisfying only one is a well-characterized intermediate. This is the best-understood relaxation and the least likely to help, since the record already shows both are load-bearing.
4. **The range condition `0 <= S <= 1`** (Minor 1). Already assumed by H2; relaxing it would require re-stating the left-end component as `|1 − S(u*)|` and re-running the collar bound. Lowest value for Problem A.

## Recommended disposition

**Integrate after the three minor wording corrections.** Nothing here blocks integration and nothing requires re-running the compile certificate or re-pinning. The round does what a record-only round should: it corrects a reversed direction in its own review record, verifies the correction from first principles and across 27,439 settings, extends a lower bound honestly with a witness, and applies both required verbatim notes without touching a payload byte.

Concretely, before integration:
1. Add `0 <= S <= 1` to subclass (star) at L276–282 and to the scope bullet at L1258–1262 (Minor 1).
2. Qualify the "exactly the `y_0`-integer settings" gloss at L362–363 (Minor 2).
3. Label the A/B counts as survivor counts, or replace them with the fire counts 13 of 15 and 15 of 15, at L730–731 and L1252–1253 (Minor 3).
4. Optional: `delta_s = 25.08` at L417 (Trivial a); row-11 class alignment at L645 (Trivial b).

Do **not** apply `PRIOR-CLAIM-ERROR` for the `review-r4.md` snippet reversal — the reasons are given under Findings. Do not treat the (star) range-condition gap as affecting any measured number; it does not.

**No label change is proposed and none should be made.** Milestone triggers 1–5 assessed freshly against `MILESTONE.md`: none fires. (1) No important remaining step is derived — this refines a measurement criterion internal to the package's own counterexample record and advances nothing toward `ass:dictionary`. (2) No new no-go. (3) No merged or accepted claim is wrong — `chapters/` clean, package 321 never integrated, wording absent from the payload. (4) No status, priority or completion-classification change; census deltas 0. (5) No structural core change; spacetime remains emergent throughout.

`PROGRESS: improving` — r4 stood at 0 blocking / 0 major with three minors (m-A, m-B, m-C); all three are closed and verified applied, the core derivation is now correct and independently confirmed, and no new blocking or major error arose. The three new minors are wording- and hypothesis-precision defects of the same order as the ones closed, not regressions in the derivation.

## Corrected snippet

No new physics and no new assumption is needed for any of the three corrections; the range condition in correction 1 is the condition the package's H2 already states.

Correction 1, `proposal-r5.md` L276–278 — current:

```
Subclass (star):
`S(0) = 0`, `S` nondecreasing, `M_1`-Lipschitz on `[0,1]` (`C^2` suffices,
`M_1 = sup|S'|`).
```

replace with:

```
Subclass (star):
`S(0) = 0`, `S` nondecreasing, `0 <= S <= 1` on `[0,1]` (the range condition
H2 already assumes; the left-end identity below is `|1 - S(u*)|` without it),
`M_1`-Lipschitz (`C^2` suffices, `M_1 = sup|S'|`).
```

and the scope bullet at L1258–1262 — current:

```
- **The exact-criterion derivation is on the subclass (star)** (`S(0)=0`,
  nondecreasing, `M_1`-Lipschitz).
```

replace with:

```
- **The exact-criterion derivation is on the subclass (star)** (`S(0)=0`,
  nondecreasing, `0 <= S <= 1`, `M_1`-Lipschitz); the range condition is what
  makes the left-end jump `1 - S(u*)` rather than `|1 - S(u*)|`.
```

Correction 2, L362–363 — current:

```
- exact equality `J == Q` at **689** settings -- exactly the `y_0`-integer
  settings;
```

replace with:

```
- exact equality `J == Q` at **689** settings -- the `y_0`-integer settings at
  which the float `y_0` does not fall a few ulps below the integer (of the 704
  integer-`y_0` settings on the grid, 15 do, and none of the 15 is an
  exact-vs-measured disagreement);
```

Correction 3, L1252–1253 — current:

```
  non-gluing step: it fails at 9 of the 12 settings tested on the pack grid
  (construction-dependent: 2 of 15 for `A`, 0 of 15 for `B`), and the exact
```

replace with:

```
  non-gluing step: it fails at 9 of the 12 settings tested on the pack grid
  (construction-dependent fire counts: 13 of 15 for `A`, 15 of 15 for `B`,
  i.e. 3, 2 and 0 survivors), and the exact
```

and identically at L730–731, replacing `construction-dependent: 2 of 15 for \`A\`, 0 of 15 for \`B\`, gatekeeper r4` with `construction-dependent fire counts: 13 of 15 for \`A\`, 15 of 15 for \`B\`, gatekeeper r4`.