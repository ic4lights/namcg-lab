# Proposal 322-a-smooth-cut-c2-subpoly-bound, round 3

**Round 3 is a confirmation and wording-correction round.** It applies the seven findings of
`review-r2.md` (verdict
`ACCEPT WITH REQUIRED REVISIONS | MILESTONE none | FLAGS none | PROGRESS flat | OPEN 0/0`,
findings **N1–N6 required, N7 recommended**, all minor and document-only) and re-verifies the
payload and certificate chain. **No new claim, no new physics, no new derivation, no scope
change, no payload change, no label change.** `proposal-r1.md` and `proposal-r2.md` are pinned
control targets and are not edited; this file supersedes `proposal-r2.md` as the proposal
document. Both round-1 findings **F1** (the `E_g` rate) and **F2** (the "loose by seven
orders" attribution) were `CLOSED` at round 2 and are not re-opened.

## Result

Round 1 established a rigorous **sub-polynomial (logarithmic-squared) growth bound** on the
first-order mean number `C_2(n)` for the **tanh smooth boundary cut** at fixed physical
width, uniform in the refinement at each fixed `(c,b)`. With `E_g = g[0]+g[N-1]` the
lattice-end data of `g[y]=(χ[y]-χ[y+m])^2`, `R = E_Dg+‖D²g‖_1` and
`Σ_k = Σ_p S_p/p^k + Σ_q T_q^fold/q^k`, the main theorem is

```
C_2(n)  ≤  (E_g²/2)·Σ_2  +  (R²(n+1)²/8)·Σ_4                                    (star)
```

and, for the tanh class (`R ≤ 16/(cn)`, so `R²(n+1)² ≤ 1024/c²` for `n≥1`),

```
C_2(n)  ≤  (35π²/48)·E_g²·ln²(n+1)  +  O(E_g² ln n)  +  K_0(c),    K_0(c) n-independent.
```

Because `E_g` is bounded uniformly in `n` for fixed `(c,b)`, the only `n`-growing factor is
`ln²(n+1)`, so `C_2(n) = O(ln² n)` under refinement: **sub-polynomial growth**. This is the
second disjunct of the success criterion of the target edge
`A.omega-eps-C2-spectral-bound-or-nonconvergence`.

**None of that changes in round 3.** Round 3 applies the seven findings N1–N7 as eight
passage edits of the proposal document and adds one script that re-measures the three numbers the corrected
snippets quote. The payload is **byte-identical** to the round-1 pin and is integration-ready
exactly as pinned (re-verified this round, §Payload pins). The honest scope statements are
unchanged: this is a **chain sub-lemma** — not a proof of convergence, not an identification
of a limit, not a derivation of `ass:dictionary`, not a closure of Problem A. The
edge-discharge call remains the planner's and the author's.

## Target and status

**Problem.** A (infrared dictionary), problem-ledger appendix `sec:status-A`
(`chapters/appH-microscopic-proofs.tex` L12–24).

**Exact current status (re-read live this round, appH L16–17).** "Status: OPEN. Priority:
CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

**Original target (ch17 L721–723, live).** "Problem~A: Assumption~`ass:dictionary` is derived,
or the chains of the other items are re-derived without invoking it. Renaming the same map does
not meet this item." Gating (ch17 L691–693): "A derivation of B or F that still invokes
Assumption~`ass:dictionary` is DERIVED only after Problem~A is." **This package does not
address that target.** No label is changed.

**Chosen edge (line references re-verified live this round).** `reports/graph/frontier.yaml`
chain-4, edge `A.omega-eps-C2-spectral-bound-or-nonconvergence`: id **L5551**,
`requires_symbols` **L5556–5557** ("a bound on C_2 - an upper or lower bound, a convergence
proof, or a sub-polynomial growth result - under refinement, for the smooth cut, OR a
derivation that none holds"), `closure_relevance: gate` **L5571**, `rank_post331: 1` **L5576**,
`state_post331: "untried (UNCHANGED) - OPEN"` **L5577**. The package supplies the **second
disjunct** for the tanh smooth cut.

**Unchanged from rounds 1 and 2.** The edge, its rank, its `requires_symbols`, the dependencies
consumed (item-228 closed form, item-229 smooth-cut extension, item-231 G-reduction / triangle
bound / reflection identity / weight bounds / `D²(h²)` identity) and the comparison against the
two sibling edges are as stated in `proposal-r1.md` §"Target and status". The two sentences
round 2 changed there (the F1 rate, the F2 attribution) are corrected in `proposal-r2.md`
§R1–§R2, which round 3 does not re-open.

**DERIVED or PROGRAMME-CONDITIONAL.** The result is an established derivation (rigorous
identities and inequalities, machine-verified). Problem A remains **PROGRAMME CONDITIONAL /
OPEN**: `ass:dictionary` is not derived. The payload closes with "PROGRAMME CONDITIONAL" and
states "nothing here closes Problem~A".

**Discrepancies flagged.** None material, unchanged from rounds 1 and 2. The V10 fitted
exponents differ from item-229's recorded values at some `(b, range)`; this is fit-range
sensitivity on a sequence item-229 itself records as non-monotone (appH L3158, live: "the
sequence is not monotone, and its sign moves with the separation rule \(b=m/n\) (\(-0.24\),
\(-0.01\), \(+0.13\) for \(b=0.05,0.1,0.2\))"), and the theorem is exponent-independent.

## Source reading

**digest + targeted reads. No full scan.** Protocol 3(c) remains **not triggered**: round 3
changes no definition, no assumption, no scope statement and no status passage — it changes
seven findings as eight passage edits of a proposal document and re-runs the package's own
verification.

Digest: `python scripts/make_digest.py --check` prints **`DIGEST CURRENT`**; its head is
`228d735` and `dirty-chapters: no`. Its content hashes match the live bytes I re-hashed
(`appH = 21f9e9562a60`, `ch17 = d21372c7cf79`). Because `--check` is weak evidence on a
tree that has moved recently, every anchor-critical item below was read **live from bytes**.
No unreadable files.

Read live this round (the tree is clean at HEAD `228d735` except this package folder's
untracked files, so every anchor-critical item was read from live bytes, not from the digest):

- `chapters/appH-microscopic-proofs.tex` L3204–3210 (the item-231 closer at L3206 and the
  insertion anchor at L3208) — read in full; L3206 (1698 chars) verbatim contains "not a proof
  of convergence", "does not identify the limit", "dichotomy between cut families" and
  "smoothness class of the cut".
- `chapters/appH-microscopic-proofs.tex` L3147–3168 (item-229 smooth profile; the separation
  rule `m=max(1,round(bn))` at L3168; the fitted-exponent record at L3158).
- `reports/graph/frontier.yaml` **L5551–5577** (the target edge: id L5551,
  `requires_symbols` L5556–5557, `closure_relevance: gate` L5571, `rank_post331: 1` L5576,
  `state_post331` L5577), **L5582–5612** (the position-2 compact-support block, its
  `post331_note` at L5611 carrying the "loose by seven orders" wording), **L5752/L5774** (the
  `A.omega-eps-continuum-regulator` lead) and **L44** (the `post331_bookkeeping`).
- `reports/graph/frontier.yaml` searched for "seven orders": the phrase occurs at **L44 and
  L5611 only**, and **nowhere in `chapters/appH-microscopic-proofs.tex`**.
- `reports/graph/frontier.yaml` searched for "transfers to the gating": the phrase occurs at
  **L44, L61, L5579, L5612 and L5774** (quoting review-r4 L201). L5612 is the
  `lead_for_researcher_post331` of the position-2 edge and L5774 that of
  `A.omega-eps-continuum-regulator`; both carry the review-r4 L201 disqualifier.
  (Frontier line references are volatile: the file grew **156,527 B** in commit `228d735`,
  5,258,712 → 5,415,239 B, and at `d7b6931` **neither** this nor the "seven orders" phrase
  occurred at all — both counts re-measured live from `git show d7b6931:reports/graph/frontier.yaml`.)
- `proposals/321-a-c2-spectral-bound/review-r4.md` **L201**: "None of these transfers to the
  gating matrix-to-modular map." (read in context L195–205).
- `chapters/ch17-agenda.tex` L683–762 (the gating sentence at L691–693; H/I/J optional at
  L705; the completion criterion L713–751 with its eight critical-path items A, B, C, D1, E, F,
  G-derived, N at L720–751, and the Problem A item at L721–723) — read live to re-derive the
  critical-path list in §Status-label recommendation.
- Every file in the package folder, including `proposal-r1.md`, `review-r1.md`,
  `proposal-r2.md`, `review-r2.md` and `payload_src_r1.tex` in full.

No manuscript file was read for anything other than verification; none was edited.

## Round-3 corrections

All seven are wording-only. Each corrected text is the gatekeeper's `review-r2.md` "Corrected
snippet" (L113–139), transcribed from the file, with unicode minus signs rendered as ASCII
hyphens (Decisions Taken, item 1). Locations are given as `proposal-r2.md` line numbers.

| finding | required? | location in `proposal-r2.md` | substance |
|---------|-----------|------------------------------|-----------|
| N1 | yes | L286–290 (and the mirrored script comment) | the two sign adjectives were reversed; what crosses zero is the offset against the fixed negative residual |
| N2 | yes | L110–112; secondary L101–102 | the phrase occurs at **five** frontier lines, not three-plus-a-negative; the listed read range omitted the target edge's own fields |
| N3 | yes | L331; parallels L501–504 and Decisions item 3 | **two** claim-table rows differ from round 1 (11 and 13), not one |
| N4 | yes | L681–684; parallel L94–95 | the tree-state bullet was stale: the tree is clean at HEAD `228d735` |
| N5 | yes | L275, L288, L536, L671; script docstring and check labels | the residual is `O(e^{-1/c} + e^{-(1-2b)/c})`, dominated by `e^{-(1-2b)/c}` |
| N6 | yes | L548 (Decisions item 4) | at `b=0` the end data is `O(1/n²)`, not `O(1/n)` |
| N7 | recommended | L501–504 | the supersession is by reference for the derivation record and payload text |

### N1 — the sign attribution in the residual discussion (required)

**Original, `proposal-r2.md` L286–290 (verbatim):**

```
The deviation collapses by more than 100× from `n=2⁸` to `n=2¹⁹` and is `< 10⁻³` at `n=2¹⁹`
in both cases. It is **not monotone** (it changes sign between `n=2¹⁶` and `n=2¹⁹` at
`(0.1,0.05)`), because it is the sum of a positive `O(e^{-1/c})` residual (the
`(1+A)²(1+B)²` denominator) and a negative `O(1/n)` offset from `(N-1)/n = 1-b-1/n` and
`round(bn)`; the two cross. The script asserts collapse, not monotonicity.
```

**Corrected (round 3):**

```
The deviation collapses by more than 100× from `n=2⁸` to `n=2¹⁹` and is `< 10⁻³` at `n=2¹⁹`
in both cases. It is **not monotone** (it changes sign between `n=2¹⁶` and `n=2¹⁹` at
`(0.1,0.05)`): with `dev = ratio - prefactor`, it is the sum of an `n`-independent residual
`pref·(R-1)`, `R = 1/((1+A)²(1+B)²)`, `R-1 ≈ -2(A+B)`, hence **negative** (`-2.70·10⁻⁴` at
`(0.1,0.05)`), and an `n`-dependent lattice offset from `(N-1)/n = 1-b-1/n` and `round(bn)`
that is **positive** at moderate `n` (`+1.11·10⁻¹` at `n=2⁸`, `+3.98·10⁻⁴` at `n=2¹⁶`) and
crosses slightly negative only at `n=2¹⁹` (`-8.10·10⁻⁶`); at `(0.05,0.1)` the offset stays
positive throughout (`+6.63·10⁻¹ … +2.07·10⁻⁴`). What crosses zero is the offset against the
fixed negative residual. The script asserts collapse, not monotonicity.
```

**Every number in that paragraph re-measured this round** by `n_checks_322r3.py`
(EXIT=0, 16 checks, 0 FAIL; capture `output_n_checks_r3.txt`), at the four refinement sizes
`n = 2⁸, 2¹², 2¹⁶, 2¹⁹`, with the offset defined as `dev - pref·(R-1)`:

| `(c,b)` | residual `pref·(R-1)` | offsets at `n = 2⁸, 2¹², 2¹⁶, 2¹⁹` |
|---------|-----------------------|-------------------------------------|
| (0.1, 0.05) | `-2.698·10⁻⁴` | `+1.11·10⁻¹`, `+6.40·10⁻³`, `+3.98·10⁻⁴`, `-8.10·10⁻⁶` |
| (0.05, 0.1) | `-4.417·10⁻⁷` | `+6.63·10⁻¹`, `+3.46·10⁻²`, `+2.14·10⁻³`, `+2.07·10⁻⁴` |

The residual is negative at both pairs and `n`-independent by construction; the offset is
positive at every `n` for `(0.05,0.1)` and positive for `n ≤ 2¹⁶` at `(0.1,0.05)`, turning
marginally negative only at `n=2¹⁹`. `R-1` matches `-2(A+B)` to better than `10⁻³` relative
at both pairs. Under the opposite convention (`pref - ratio`) both signs flip and the
(0.05,0.1) pair has no crossing at all, so the corrected statement is the one that holds for
the convention the reproduction pack quotes.

**One arithmetic note on the review's own finding text (reported, not corrected).** At
`(0.1,0.05)`, `n=2¹²`, `review-r2.md` L69 lists `+6.13·10⁻³` among the offsets; that value is
the **deviation** `dev`, while the corresponding offset is `+6.40·10⁻³` (the residual is
`-2.70·10⁻⁴`). The `review-r2` **snippet** (L115), which is what round 3 writes, quotes only
`+1.11·10⁻¹`, `+3.98·10⁻⁴` and `-8.10·10⁻⁶` — all three of which are true offsets and all
three reproduced exactly — so no correction to the snippet is needed. `n_checks_322r3.py`
reports the `n=2¹²` offset without asserting it against the finding text.

The mirrored comment in the script is corrected in the round-3 copy
(`f1_rate_check_322r3.py`, r2 L226–229 → r3 L228–236); assertions and computations are
unchanged, and the script's assertions concern **collapse**, not monotonicity, so no assertion
is affected by the sign story.

### N2 — the false negative about a frontier line (required)

**Original, `proposal-r2.md` L110–112 (verbatim):**

```
- `reports/graph/frontier.yaml` searched for "transfers to the gating": the phrase occurs
  at L44, L61 and L5579 (quoting review-r4 L201), **not** at L5612 — so §Remaining open
  step cites review-r4 L201 via the frontier, not a frontier line I had not checked.
```

**Corrected (round 3):**

```
- `reports/graph/frontier.yaml` searched for "transfers to the gating": the phrase occurs at
  L44, L61, L5579, L5612 and L5774 (quoting review-r4 L201); L5612 is the
  `lead_for_researcher_post331` of the position-2 edge discussed in `proposal-r2.md` §R2.
  §Remaining open step cites review-r4 L201 via the frontier at L44 and L61. (Frontier line
  references are volatile: the file grew 156,527 B in commit 228d735, and at d7b6931 neither
  this nor the "seven orders" phrase occurred at all.)
```

Re-grepped live before writing (§Source reading): five occurrences at L44, L61, L5579, L5612,
L5774; the negative is deleted; the volatility note is added with both figures re-measured
from `git show d7b6931:reports/graph/frontier.yaml`. The load-bearing citation in
§Remaining open step ("review-r4 L201, quoted verbatim at frontier L44 and L61") was correct
at round 2 and is untouched.

**Secondary item — the listed read range.** `proposal-r2.md` L101–102 lists the frontier range
as "L5596–5620", which is inside the compact-support block (L5582–5612), while the target
edge's own fields quoted at `proposal-r2.md` L64–69 live at **L5551–5577**. Corrected range
(quoted content was accurate; only the listed range was incomplete):

```
- `reports/graph/frontier.yaml` L5551–5577 (the target edge
  `A.omega-eps-C2-spectral-bound-or-nonconvergence`: id L5551, `requires_symbols`
  L5556–5557, `closure_relevance: gate` L5571, `rank_post331: 1` L5576, `state_post331`
  L5577), L5582–5612 (the position-2 compact-support block, its `post331_note` at L5611
  carrying the "loose by seven orders" wording), L5752/L5774 and L44.
```

### N3 — "unchanged except row 13" is not accurate (required)

**Original, `proposal-r2.md` L331 (verbatim):**

```
Unchanged from round 1 except row 13, whose exponent is corrected.
```

**Corrected (round 3):**

```
Unchanged from round 1 except rows 11 and 13: row 13's exponent is corrected, and row 11's
class cell gains the annotation "; re-measured r2 V5" (V5 of the round-2 script does re-measure
`E_g ≤ 2`). The other 15 rows are identical.
```

Verified live by a machine diff of the two claim tables: of the 17 rows, exactly **rows 11 and
13** differ (`proposal-r1.md` L277 vs `proposal-r2.md` L345; `proposal-r1.md` L279 vs
`proposal-r2.md` L347) and **15 of 17 are identical**. Row 11's change is accurate and
harmless, so per the review the smallest fix is the sentence, not the row; the row is kept.

**Parallel statements updated.** The supersession passage (N7 below) and Decisions item 3
(§Decisions Taken) now say the same thing.

### N4 — the stale tree-state bullet (required)

**Original, `proposal-r2.md` L681–684 (verbatim):**

```
- That **no manuscript file** is touched by round 2 (`git status` shows the same three
  modified tracked files as before this round: the accepted ordinal-231 integration in
  `chapters/appH-microscopic-proofs.tex`, plus `reports/graph/frontier.yaml` and
  `reports/ledger.md`, none of them edited here).
```

**Corrected (round 3):**

```
- That **no manuscript file** is touched by round 3. `git status --porcelain` at HEAD
  `228d735` returns only the untracked files of this package folder; the author committed the
  tree externally at 20:09:29, so `chapters/` and `bib/` are clean and PRE is the committed
  `21f9e956…` / 1,811,292 B.
```

Re-checked live this round: `git rev-parse HEAD` = `228d735c492e711abe18f56550495ee58976efa3`
(author commit, 2026-12-29 20:09:29 -0500); `git status --porcelain` returns **only**
untracked files under `proposals/322-a-smooth-cut-c2-subpoly-bound/` (`proposal-r2.md`,
`review-r2.md`, and this round's `f1_rate_check_322r3.py`, `n_checks_322r3.py`,
`output_f1_rate_r3.txt`, `output_n_checks_r3.txt`, `output_math_r3.txt`,
`output_payload_r3.txt`, `proposal-r3.md`); `chapters/` and `bib/` are clean; PRE is
`21f9e956…` / 1,811,292 B. **The substantive claim is true and is kept:** rounds 2 and 3
touch no manuscript file.

**Parallel clause, `proposal-r2.md` L94–95, corrected likewise:**

```
Read live this round (the tree is clean at HEAD `228d735` except this package folder's
untracked files, so every anchor-critical item was read from live bytes, not from the digest):
```

### N5 — the residual order is mislabelled (required)

**Original phrasing** (`proposal-r2.md` L275, L288, L536, L671; script docstring L60 and check
label L204) calls the factor `1/((1+A)²(1+B)²)` an "`O(e^{-1/c})` residual". That is wrong:
`R-1 ≈ -2(A+B)` and `B/A = e^{2b/c} → ∞` as `c→0` at fixed `b>0`, so `|R-1|` is **not**
`O(e^{-1/c})`. Measured split: **26.9% from `A` / 73.1% from `B`** at `(0.1,0.05)` and
**1.8% / 98.2%** at `(0.05,0.1)` (`n_checks_322r3.py`). The dominant piece is `B` — the very
term whose neglect produced the round-1 error.

**Corrected form used at every location:**

```
the `O(e^{-1/c} + e^{-(1-2b)/c})` residual — dominated by `e^{-(1-2b)/c}`, since
`B/A = e^{2b/c} → ∞` as `c→0` at fixed `b>0` (73% of it at `(0.1,0.05)`, 98% at `(0.05,0.1)`)
```

Applied as follows.

- **`proposal-r2.md` L275** → "`O(e^{-1/c} + e^{-(1-2b)/c})` denominator derived in Step 2
  (dominated by `e^{-(1-2b)/c}`)".
- **`proposal-r2.md` L288** → removed by the N1 replacement, whose text no longer contains the
  phrase.
- **`proposal-r2.md` L536 (Decisions item 2)** → "*and* an additional
  `O(e^{-1/c} + e^{-(1-2b)/c})` residual factor `1/((1+A)²(1+B)²)`, dominated by
  `e^{-(1-2b)/c}`, that the review does not state".
- **`proposal-r2.md` L671 (Special instructions)** → rewritten consistently with N1: "the
  `n`-dependent lattice offset crossing zero against the fixed negative residual (N1 above)".
- **Script.** In the round-3 copy `f1_rate_check_322r3.py`: docstring L60 (now
  "`(1+A)^2(1+B)^2 = 1 + O(e^{-1/c} + e^{-(1-2b)/c})`"), check label **L204** (the V2 message)
  **and L208** (the V2b message — a third instance of the same phrase that the review's list
  did not enumerate; N5 says "every occurrence", and leaving it would leave the mislabel
  inside the shipped script), and the mirrored comment (r2 L226–229 → r3 L228–236).
  Script line numbers above are r2 numbers; the r3 copy shifts by one line from the
  docstring onward. Assertions, computations and every numeric value are unchanged.

### N6 — off by one power in the `b=0` remark (required)

**Original, `proposal-r2.md` L548 (verbatim, within Decisions item 4):**

```
   degenerates to `m=1` (adjacent sites) where the end data is `O(1/n)`, not exponentially
```

**Corrected (round 3):**

```
   degenerates to `m=1` (adjacent sites) where `h` is `O(1/n)` and hence the end data
   `E_g = h[0]²+h[N-1]²` is `O(1/n²)` (measured ratios 0.0607 and 0.0620 ≈ 1/16 per 4×
   refinement), not exponentially
```

Re-measured this round at `c=0.1`, `b=0` (the `c` at which the quoted ratios are reproduced;
the snippet does not state `c`, so it is pinned here): `E_g(4096)/E_g(1024) = 0.0607` and
`E_g(16384)/E_g(4096) = 0.0620`, against `1/16 = 0.0625`; the per-4× drops of `E_g` are 16.48
and 16.12, while `h[0]` ratios are 4.029 and 4.007 ≈ 4 (`n_checks_322r3.py`, 4 checks, 0
FAIL). The ratios are `c`-dependent only at the few-percent level (0.0589/0.0616 at `c=0.05`,
0.0618/0.0623 at `c=0.25`, 0.0622/0.0624 at `c=0.5`), so the `O(1/n²)` conclusion is not a
tuning of `c`.

**The essential point is correct and is strengthened, not weakened:** at `b=0` the `n`-dependence
of the end data is **algebraic**, `E_g = O(1/n²)` with `h = O(1/n)`, and the corrected
asymptotic — whose prefactor `2(1-e^{-2b/c})²` vanishes as `b→0⁺` — does not apply there.
Round 2's "off by one power" was the only defect; the scope remark stays out of the shipped
payload, as at round 2.

### N7 — the supersession statement overstates self-containedness (recommended)

**Original, `proposal-r2.md` L501–504 (verbatim):**

```
**Supersession statement.** `proposal-r2.md` supersedes `proposal-r1.md` as the proposal
document for package 322. The supersession is *correction-only*: the theorem, the payload,
the claim classes and every scope statement are carried forward verbatim, and the only
semantic changes are the two sentences of §R1–§R2.
```

**Corrected (round 3, §Supersession pin table):**

```
**Supersession statement.** `proposal-r3.md` supersedes `proposal-r2.md` as the proposal
document for package 322. The supersession is *correction-only*: the theorem, the scope
statements and the claim classes (rows 1–17, except the two noted in N3) are reproduced in
this file, while the §§1–10 derivation record and the full payload text remain in the pinned
`proposal-r1.md` and `payload_src_r1.tex`, and the round-2 §R1–§R2 before/after pairs and the
independent re-derivation of the F1 rate remain in the pinned `proposal-r2.md`; all are
incorporated by reference, not restated. `proposal-r1.md` and `proposal-r2.md` must not be
discarded while these references are live.
```

## Research and reasoning

**No new mathematics in round 3.** The three quantities the corrected snippets quote were
re-measured from the package's own profile definition (`chi_bar` logistic form,
`m = max(1, round(bn))`, `N = n - m`, `E_g = h[0]²+h[N-1]²`) by the new script
`n_checks_322r3.py`, whose definitions are copied from `f1_rate_check_322r2.py`:

- **N1** the decomposition `dev = pref·(R-1) + offset` with `R = 1/((1+A)²(1+B)²)`, at four
  refinement sizes and two `(c,b)` pairs (§N1 table). Symbolic output is a check, not a proof;
  the identity `h[0] = (B-A)/((1+A)(1+B))` itself was established at round 2 by sympy
  (`simplify → 0`) and re-verified by the round-3 script run of `f1_rate_check_322r3.py`.
- **N5** the `A`/`B` split of `|R-1| ≈ 2(A+B)`: 26.9%/73.1% at `(0.1,0.05)`, 1.8%/98.2% at
  `(0.05,0.1)`, with `B/A = e^{2b/c} = 2.72` and `54.6` respectively.
- **N6** the `b=0`, `m=1` end-data scaling (§N6).

**Carried forward, not restated.** The §§1–10 derivation record of `proposal-r1.md` (two-fold
Abel identity, envelope, tanh-class bounds, U-L2, the (star) bound, the corollary with
`K_2 = 35π²/48` and `K_0` n-independent), the round-2 §R1–§R2 before/after pairs and the
independent re-derivation of the F1 rate, and the full payload text (`payload_src_r1.tex`) are
incorporated by reference from the pinned files, per N7.

**Literature checked vs not verified.** No external literature is required or used.
arXiv:2612.27574 remains **not used and not independently verified**, as at rounds 1 and 2. No
citation is added; no `citecheck.py` run applies.

## Claim classification

Unchanged from round 1 except rows 11 and 13: row 13's exponent is corrected, and row 11's
class cell gains the annotation "; re-measured r2 V5" (V5 of the round-2 script does re-measure
`E_g ≤ 2`). The other 15 rows are identical. The table below is identical to the round-2 table.

| # | Claim | Class |
|---|-------|-------|
| 1 | Two-fold Abel identity (boundary + interior split of `ĝ`) | established derivation (V1–V4, machine precision) |
| 2 | Envelope `|G(q)|≤E_g(n+1)/(2q)+R(n+1)²/(4q²)` | established derivation (§2) |
| 3 | `‖Dχ‖_∞≤1/(2cn)`, `‖D²χ‖₁≤2/(cn)`, `‖D²h‖₁≤4/(cn)` | established derivation (§3, V8) |
| 4 | `‖Dh‖₁≤2TV(χ)≤2` | established (item-231 L3197, re-verified V8) |
| 5 | `D²(h²)[y]=Dh[y]²+Dh[y+1]²+2h[y+1]D²h[y]` | established identity (item-231 L3195, re-verified V1–V4) |
| 6 | `‖D²g‖₁≤12/(cn)`, `E_Dg≤4/(cn)`, `R≤16/(cn)` | established derivation (§3, V8) |
| 7 | U-L2: `S_p≤(π²p/4)H_p` (tightens item-231 `πpH_p`) | established derivation (§5, V5–V6) |
| 8 | `T_q≤(2π²/3)q+(8π²/3)q(1+ln(q/2))`, `T_ref≤r⁵θ⁴/32` | established (item-231 L3192, cited; re-verified V7) |
| 9 | Main bound (star): `C_2≤(E_g²/2)Σ_2+(R²(n+1)²/8)Σ_4` | established derivation (§6, V9 all 54 points) |
| 10 | Corollary: `C_2≤(35π²/48)E_g²ln²(n+1)+O(E_g²ln n)+K_0(c)`, `K_2=35π²/48`, `K_0=(128/c²)(ub_p4+ub_q4)` | established derivation (§7, V9) |
| 11 | `E_g` bounded uniformly in `n` for fixed `(c,b)` | established derivation (§4, V8; re-measured r2 V5) |
| 12 | `C_2(n)=O(ln²n)` sub-polynomial at fixed `(c,b)` | **established derivation (main result)** |
| 13 | `E_g ~ e^{-2(1-2b)/c}` exponentially small in `1/c`, `b<1/2` | established derivation (tanh asymptotics); strengthening, not load-bearing |
| 14 | V10 fitted growth exponents | **numerical measurement, conditional** (not proof; fit-range sensitive; §9) |
| 15 | Sharp-region tension (does the dictionary consume smoothed regions?) | unresolved (separate edge `next_3`; appH L3164 conditional) |
| 16 | Convergence of `C_2(n)` + identification of the limit | unresolved (next step feeding `ass:dictionary`) |
| 17 | Derivation of `ass:dictionary` (Problem A target) | unresolved (this package does not address it) |

**Round-3 additions, classified.** The N1/N5/N6 numbers: **numerical measurement** reproducing
values the gatekeeper quoted, used only to confirm the corrected wording; they support no claim
beyond the document. The `c`-dependence check of the `b=0` ratios: **numerical measurement**.
Nothing in round 3 is a conjecture, an input, or a new theorem.

## Proposed changes

### Manuscript: none

**No manuscript file is changed in round 3.** The round-1 payload is unchanged and remains the
only proposed manuscript edit: one purely additive insertion into
`chapters/appH-microscopic-proofs.tex`, spliced **before** the unique anchor

```latex
\paragraph{Overall sign of the tree-level transfer of the quartic term on a constant background (not closure).}
```

at appH PRE line 3208 (byte offset 476668, preceded by `CRLF CRLF`, re-verified live this
round), yielding payload POST lines 3208–3229. The full payload text, the anchor verification,
the byte accounting and the right-margin analysis are exactly as given in `proposal-r1.md`
§"Proposed changes" and `payload_src_r1.tex`, which round 3 does not restate or alter. **The
integrator must re-verify the anchor against the live tree at integration time.**

### Proposal document: eight passage edits for the seven findings (the whole of round 3)

`proposal-r1.md` and `proposal-r2.md` are pinned control targets and are **not** edited, so
each correction is carried in this file as a before/after pair in §Round-3 corrections.

| # | Finding | Anchor (quoted boundary in `proposal-r2.md`) | Change |
|---|---------|----------------------------------------------|--------|
| 1 | N1 | L286–290, from "The deviation collapses" to "not monotonicity." | signs corrected; the crossing is the offset against the fixed negative residual |
| 2 | N2 | L110–112, the "transfers to the gating" bullet | five frontier lines; negative deleted; volatility note added |
| 3 | N2 (secondary) | L101–102, the frontier read-range bullet | range completed to L5551–5577 / L5582–5612 / L5752,L5774 / L44 |
| 4 | N3 | L331, "Unchanged from round 1 except row 13…" | rows 11 and 13; the other 15 identical |
| 5 | N4 | L681–684 and the parallel clause L94–95 | tree clean at HEAD `228d735`; untracked package files only |
| 6 | N5 | L275, L536, L671 (L288 removed by change 1); script (r2 numbering) docstring L60, check labels L204/L208, comment L226–229 | residual order corrected to `O(e^{-1/c} + e^{-(1-2b)/c})`, dominated by `e^{-(1-2b)/c}` |
| 7 | N6 | L548, within Decisions item 4 | end data `O(1/n²)` with `h = O(1/n)`, measured ratios quoted |
| 8 | N7 | L501–504, the supersession statement | derivation record and payload text incorporated by reference |

**What is kept.** Everything else in `proposal-r1.md` and `proposal-r2.md` stands as written
and is superseded only by the existence of this file. No equation of the theorem is edited,
removed or replaced. Neither pinned file is modified.

**Stale passages elsewhere.** None. The corrections do not touch the payload, so no manuscript
passage becomes stale, and the two scope statements that bear on the insertion (appH L3165
item-229 self-description; appH L3206 item-231 self-description) remain accurate, as recorded
in `proposal-r1.md`.

## Verification scripts

All under `proposals/322-a-smooth-cut-c2-subpoly-bound/`. Re-run with `python -I` (isolated
mode; deterministic).

| script | size / sha256 | what it checks | round |
|--------|---------------|----------------|-------|
| `n_checks_322r3.py` | 6843 B / `50f3c06da76956acc830311394ffef9627f08a6cff2430222d7a5f1a87eb7d91` | **new in round 3.** N1 residual/offset decomposition and signs at two `(c,b)` pairs × four `n`; N5 `A`/`B` split of `|R-1|`; N6 `b=0` end-data scaling | r3 |
| `f1_rate_check_322r3.py` | 15111 B / `beee7501ec4bef8e9f1937d00d74471f8d6d35b771d82dcb13650567b53b4f31` | **round-3 copy of the round-2 script** (byte-copy plus four wording sites: docstring L60, check labels L204/L208, comment r2 L226–229 → r3 L228–236). V0/V0b/V1 identities, V2 corrected rate + derived residual, V3 refinement, V4 refutation, V5 `E_g ≤ 2`, V6 payload rate-freeness | r3 |
| `c2_tanh_bound_322.py` | 26378 B / `ac202e6394c488242f41f64a0138fba4df1a77a05be3fae906cff71c99a0d893` | V0 analytic vs numeric eigendecomposition; V1–V4 exact identities; V5–V7 weight bounds; V8 tanh-class derivative + end-data bounds; V9 main theorem at all 54 grid points; V10 growth measurement; V11 counterexample teeth | r1, re-run r3 |
| `make_payload_r1.py` | 8678 B / `369965866c37cfdd07c2ff882cd3507bd83ed1eab73a88d2826eeadc2c9732d3` | payload guards + positive controls + escape-survival + canonical splice + out-of-repo compile certificate | r1, re-run r3 |
| `diag_overfull_322.py` | 3490 B / `816976a549ff97a63d10831aad64372bd6225e4c725684c7c6c22f5fceb0d352` | baseline-vs-spliced Overfull \hbox localization, out-of-repo | r1 (not re-run; the certificate covers the same claim — carried from round 2, Decisions item 5) |

Captures (no r1 or r2 capture is overwritten; every r3 capture is a new file):

| file | sha256 | size | note |
|------|--------|------|------|
| `output_n_checks_r3.txt` | `c68dcb6500a6f84d1c01f0d04fd13ed9e16ace5cc5618f72c8d4b5b3fe4ef52e` | 1871 B | new: 16 checks, 0 FAIL, EXIT=0 |
| `output_f1_rate_r3.txt` | `bc5526866a958d919f535815941ada9eec70728e23363e17f79e1752b091e069` | 5036 B | new: 40 `OK`, 0 `FAIL`, EXIT=0; **differs from `output_f1_rate_r2.txt` in exactly two lines (16 and 17), both N5-relabelled check messages**; all 75 lines otherwise byte-identical, every numeric value unchanged |
| `output_math_r3.txt` | `fee0ce29d3af98b2b84a8114139cace6afe7515e9388ce79083e6d1ece310c6d` | 4694 B | **byte-identical to `output_r1.txt` and `output_math_r2.txt`** — the math script is unchanged and deterministic |
| `output_payload_r3.txt` | `e8a4e94d8d8e5dace9111a01ec020a64e33f15310f3a887ae517c85573f87722` | 3740 B | **byte-identical to `output_payload_r1.txt` and `output_payload_r2.txt`** — the generator re-run reproduces the certificate exactly |

### Reproduction pack

```
# 0. Kit selftest.  EXPECT: "SELFTEST PASS (23 positive controls fired; ...)".
python -I scripts/payload_kit.py selftest
```

```
# 1. Round-3 snippet re-measurement (new).  EXPECT: EXIT=0, 16 "OK" lines, 0 "FAIL",
#    "All N1/N5/N6 snippet numbers reproduced.", "Done (N1, N5, N6).", and output
#    byte-identical to output_n_checks_r3.txt.
python -I proposals/322-a-smooth-cut-c2-subpoly-bound/n_checks_322r3.py
```

Invariant outputs: residual `-2.698e-04` at (0.1,0.05) and `-4.417e-07` at (0.05,0.1), both
**negative**; `R-1` within `1e-3` relative of `-2(A+B)`; B-share `73.1%` and `98.2%`; offsets
`+1.11e-01, +6.40e-03, +3.98e-04, -8.10e-06` and `+6.63e-01 … +2.07e-04`; the (0.1,0.05) offset
positive for `n ≤ 2^16` and negative only at `n=2^19`; `E_g(4n)/E_g(n) = 0.0607, 0.0620` at
`c=0.1, b=0` with `h[0]` ratios `4.029, 4.007`.

```
# 2. Round-3 F1 rate script (copy of the round-2 script).  EXPECT: EXIT=0, "All F1 rate
#    checks passed.", "Done (V0-V6).", 40 "OK", 0 "FAIL".  DIFF against
#    output_f1_rate_r2.txt MUST be exactly two lines (16 and 17), the two N5-relabelled
#    check messages; every numeric line identical.
python -I proposals/322-a-smooth-cut-c2-subpoly-bound/f1_rate_check_322r3.py
```

Invariant outputs (unchanged from round 2): `V0 … [sympy simplify -> 0]` ×3; `V0n … worst rel
8.96e-09`; `V1n … max ABS diff 2.50e-16`; V2 table with `dev/resid` `+2.00e-05, +2.00e-05,
+4.00e-05, +4.00e-05`; V2b `7.4e-04`; V3 `|dev| < 1e-3 at n=2^19` (`2.78e-04` and `2.07e-04`)
and collapse `>100×`; V4 ratios all `< 1e-3` and decreasing; V5b `sup E_g … 2.7311e-02 <= 2`;
V6d `exactly twice`.

```
# 3. Math verification (unchanged round-1 script).  EXPECT: EXIT=0, "All assertions
#    passed.", "Done (V0-V11).", and output byte-identical to output_r1.txt.
python -I proposals/322-a-smooth-cut-c2-subpoly-bound/c2_tanh_bound_322.py
```

Invariant outputs: V9 `OK at all 54 grid points`; `C_2/(star) in [2.803e-04, 7.066e-03]`;
`C_2/explicit in [2.964e-12, 4.896e-08]`; `K2 = 35 pi^2/48 = 7.1966`; V11(a) sharp `R=4.000e+00`
with `(star)` growing `1.1e+04→7.2e+05`; V11(b) compact `E_g=0.000e+00`, `explicit=1.5916e+05`;
V11(c) `C_2^end/(E_g^2 ln^2 n)` in `7.1e-4…3.2e-3`.

```
# 4. Payload generator + out-of-repo compile certificate.  EXPECT: EXIT=0, "CERT PASS",
#    and output byte-identical to output_payload_r1.txt / output_payload_r2.txt.
python -I proposals/322-a-smooth-cut-c2-subpoly-bound/make_payload_r1.py
```

Lines from this round's capture `output_payload_r3.txt` (byte-identical to the r1/r2 captures):

```
PRE   chapters/appH-microscopic-proofs.tex  sha1 f4f130e1afbcb35ac0be1d6b03c934ebee9630f4  1811292 B
anchor unique at byte 476668 (line 3208), preceded by a blank line
SRC   sha1 ce8c0c0f7ac5d820a9544f850ad633c7e5b575f2  3186 B  (LF, ASCII, no BOM)
INS   sha1 fc706a40f83f5bef51eac023916ae78c6314457e  3210 B  CRLF=22
payload guards: CLEAN
escape-survival: identical backslash-command multiset and count (201 backslashes, item-144 guard)
PRE   sha1 f4f130e1afbcb35ac0be1d6b03c934ebee9630f4  1811292 B
INS   sha1 fc706a40f83f5bef51eac023916ae78c6314457e  3210 B  CRLF=22
POST  sha1 57a9dbf0b0adab8b9c025e4fc333a43f4ca2967f  1814502 B
anchor PRE line 3208, POST line 3230
payload POST lines 3208-3229
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 1, > 2.0pt 0, max 0.245pt
Output written: 712 pages, 4953476 bytes
throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
control (trailing space injected): git diff --check rc=2 -> FIRED
scratch trees removed: True
CERT PASS
PAYLOAD sha256 3de49b2de9925e36fe7d849485589865fa1795bb9c732c0f35785f5f8b5f4156
SPLICE  sha256 cec237385f46ac44a11174ac63998359b809878ebb04d7066b739647171f226f
```

Control counts recounted from `output_payload_r3.txt`: **23** kit `CTRL-FIRED`, **22**
`CTRL322-FIRED`, the single `CTRL322-PASS` negative control **did not fire**, **0** `DEAD`.

**Note for the integrator.** `make_payload_r1.py` writes `appH-spliced-r1.tex` into the
proposal folder by design. The round-3 re-run therefore rewrote that file; it was backed up
before the run and verified **byte-identical** afterwards (`cmp` clean, sha256 `cec23738…`,
1,814,502 B). Only its mtime changed. PRE was not touched and `chapters/` is still clean.

**Parameter coverage / teeth (item-117 lesson), unchanged.** The theorem grid is
`n∈{32,64,128,256,512,1024}`, `c∈{0.1,0.25,0.5}`, `b∈{0.05,0.1,0.2}` (54 points), with the
three V11 counterexample teeth. The round-2 rate coverage (four `(c,b)` pairs × four refinement
sizes, the refutation at the same pairs, `E_g ≤ 2` over 12 pairs × 8 sizes, and the symbolic
identity checks) is reproduced unchanged by the round-3 script copy. Round 3 adds coverage in
the *sign* direction that the N1 correction rests on: the residual/offset split is asserted
with its sign at both pairs and all four `n`, and the `b=0` scaling is asserted at three
refinement sizes with the `h`-level comparison.

## Supersession pin table

`proposal-r1.md` and `proposal-r2.md` are pinned control targets and were **not** edited.
Every prior artifact was hashed live at the start and end of round 3. **All sixteen are
unchanged.**

| prior artifact | sha256 | size (B) | status |
|----------------|--------|----------|--------|
| `proposal-r1.md` | `bd9f272f354c8d0779c072bb72802679bd74ce6925732e6068ba19d4cf2c5c6c` | 41537 | UNCHANGED |
| `review-r1.md` | `2d00df313a7356cfcba6d617094f06d97b35efc355df6e6fc295e92ce884132b` | 16803 | UNCHANGED |
| `proposal-r2.md` | `c0edd52f3e6394fcedafccccddce19993988e97e869606d051a61169ca67eae3` | 43708 | UNCHANGED (matches the dispatch pin) |
| `review-r2.md` | `8ef1c30ca6babcf1817b05a73ce8ad4554be5accd3fd6ad827a5170fdae12583` | 32651 | UNCHANGED (matches the dispatch pin) |
| `c2_tanh_bound_322.py` | `ac202e6394c488242f41f64a0138fba4df1a77a05be3fae906cff71c99a0d893` | 26378 | UNCHANGED |
| `make_payload_r1.py` | `369965866c37cfdd07c2ff882cd3507bd83ed1eab73a88d2826eeadc2c9732d3` | 8678 | UNCHANGED |
| `diag_overfull_322.py` | `816976a549ff97a63d10831aad64372bd6225e4c725684c7c6c22f5fceb0d352` | 3490 | UNCHANGED |
| `f1_rate_check_322r2.py` | `e5b8cbebca1299dd00c58d95b682f22db1594bcf3512c201e8894577ba081243` | 14689 | UNCHANGED (matches the dispatch pin; bytes untouched — the round-3 copy is a separate file) |
| `payload_src_r1.tex` | `4e603445a9664c9eb12b33af3f4c08679d129a5db39b2e3a1f6c9b393016e310` | 3186 | UNCHANGED |
| `appH-spliced-r1.tex` | `cec237385f46ac44a11174ac63998359b809878ebb04d7066b739647171f226f` | 1814502 | UNCHANGED (rewritten byte-identically by the generator re-run; `cmp`-clean against the pre-run backup) |
| `output_r1.txt` | `fee0ce29d3af98b2b84a8114139cace6afe7515e9388ce79083e6d1ece310c6d` | 4694 | UNCHANGED |
| `output_payload_r1.txt` | `e8a4e94d8d8e5dace9111a01ec020a64e33f15310f3a887ae517c85573f87722` | 3740 | UNCHANGED |
| `output_diag_overfull.txt` | `23533f3c5e7c28559f363db8626652f14987223d3f03efd1b6f67d27e0904007` | 1204 | UNCHANGED |
| `output_math_r2.txt` | `fee0ce29d3af98b2b84a8114139cace6afe7515e9388ce79083e6d1ece310c6d` | 4694 | UNCHANGED |
| `output_payload_r2.txt` | `e8a4e94d8d8e5dace9111a01ec020a64e33f15310f3a887ae517c85573f87722` | 3740 | UNCHANGED |
| `output_f1_rate_r2.txt` | `aa365e78a4e058df6256c3792493aa842721c41d8fc59dbf7cda97e9d19c4baf` | 4975 | UNCHANGED |

Also verified unchanged outside the package folder: `chapters/appH-microscopic-proofs.tex`
(PRE) `21f9e9562a6068368bf5aae228d3f5394356c1634b52a67d861bd0d1a3e70083` / 1,811,292 B, and
`chapters/`, `bib/` clean at HEAD `228d735`.

New in round 3 (additive only; no r1 or r2 file is overwritten):

| r3 file | sha256 | size (B) |
|---------|--------|----------|
| `f1_rate_check_322r3.py` | `beee7501ec4bef8e9f1937d00d74471f8d6d35b771d82dcb13650567b53b4f31` | 15111 |
| `n_checks_322r3.py` | `50f3c06da76956acc830311394ffef9627f08a6cff2430222d7a5f1a87eb7d91` | 6843 |
| `output_f1_rate_r3.txt` | `bc5526866a958d919f535815941ada9eec70728e23363e17f79e1752b091e069` | 5036 |
| `output_n_checks_r3.txt` | `c68dcb6500a6f84d1c01f0d04fd13ed9e16ace5cc5618f72c8d4b5b3fe4ef52e` | 1871 |
| `output_math_r3.txt` | `fee0ce29d3af98b2b84a8114139cace6afe7515e9388ce79083e6d1ece310c6d` | 4694 |
| `output_payload_r3.txt` | `e8a4e94d8d8e5dace9111a01ec020a64e33f15310f3a887ae517c85573f87722` | 3740 |
| `proposal-r3.md` | (this file; its hash is reported in the round-3 return message, since a file cannot contain its own hash) | — |

**Supersession statement.** `proposal-r3.md` supersedes `proposal-r2.md` as the proposal
document for package 322. The supersession is *correction-only*: the theorem, the scope
statements and the claim classes (rows 1–17, except the two noted in N3) are reproduced in
this file, while the §§1–10 derivation record and the full payload text remain in the pinned
`proposal-r1.md` and `payload_src_r1.tex`, and the round-2 §R1–§R2 before/after pairs and the
independent re-derivation of the F1 rate remain in the pinned `proposal-r2.md`; all are
incorporated by reference, not restated. `proposal-r1.md` and `proposal-r2.md` must not be
discarded while these references are live.

## Payload pins

Re-verified this round by re-running `make_payload_r1.py` (output `output_payload_r3.txt`,
byte-identical to the round-1 and round-2 captures):

| quantity | value | check |
|----------|-------|-------|
| PRE (live `chapters/appH-microscopic-proofs.tex`) | 1,811,292 B, sha256 `21f9e956…`, sha1 `f4f130e1…`, CRLF 10836, bare LF/CR 0, no BOM | matches the r1 pin and the generator's internal pin; re-hashed live |
| anchor | unique (count 1), byte offset 476668, line 3208, preceded by `CRLF CRLF` | generator assert, re-run this round |
| INS (CRLF payload) | **3,210 B**, sha256 `3de49b2de9925e36fe7d849485589865fa1795bb9c732c0f35785f5f8b5f4156`, sha1 `fc706a40…`, CRLF 22 | **byte-identical to the r1 pin** |
| byte accounting | 1,811,292 + 3,210 = **1,814,502** | generator assert `len(post)==len(pre)+len(pay)` |
| POST (spliced) | **1,814,502 B**, sha256 `cec237385f46ac44a11174ac63998359b809878ebb04d7066b739647171f226f`, sha1 `57a9dbf0…` | equal to `appH-spliced-r1.tex`; `cmp`-clean against the pre-run backup |
| certificate | `CERT PASS`, `rc=[0,0,0,0]`, 0 undefined references, 0 undefined citations, 0 multiply-defined, `bibtex Warning--: 0`, Overfull hbox total 1 / **>2.0pt 0** / max 0.245pt, **712 pages**, probes 1/1/3, `git diff --check rc=0` with the control FIRED | matches the r1/r2 certificate line for line |
| guards | `payload guards: CLEAN`; **23** kit `CTRL-FIRED` and **22** `CTRL322-FIRED` positive controls fired; the single `CTRL322-PASS` negative control did **not** fire; **0** `DEAD`; escape-survival **201 backslashes**; kit `selftest` PASS (23 positive controls) | recounted from `output_payload_r3.txt` |

**The payload is byte-identical to the round-1 pin and is integration-ready exactly as
pinned. Round 3 changed no payload byte and none was possible.**

## Decisions Taken

1. **Transcribe the review's snippets with unicode minus signs rendered as ASCII hyphens, and
   keep the document's existing unicode elsewhere.** Reason: round 2, Decisions item 1
   established this convention (544 ASCII hyphens vs 65 U+2212 in `proposal-r1.md`), and the
   r2 document already uses `·`, `²`, `¹⁶`, `⁻`, `…`, `≈`, `→`, `∞`, `×` in prose, so no new
   character class is introduced. Applied: every U+2212 in a corrected snippet became `-`;
   superscripts, `·`, `≈`, `→`, `…` and the em/en dashes are kept as the review writes them;
   quoted **original** r2 text is reproduced verbatim including its own U+2212. Rejected: full
   ASCII transliteration (would fight the existing style and inflate the diff).
2. **The round-3 script copy corrects four wording sites, not three.** The review's N5 lists
   the script docstring L60 and check label L204; the same phrase also occurs in the **V2b**
   check label at L208 (r2 numbering). Reason: N5's instruction is "replace **every** occurrence", and leaving
   one instance would keep a label the review itself calls wrong inside the shipped script.
   Consequence, stated explicitly: the round-3 capture differs from `output_f1_rate_r2.txt` in
   **exactly two lines (16 and 17)** — the V2 and V2b check messages — and in no other line;
   all 40 `OK` verdicts, all table values and all assertions are byte-identical. Rejected:
   leaving L208 stale (an incomplete application of a required finding) or changing the
   assertions (forbidden by the brief).
3. **The round-3 script copy keeps its own r2 filename in the docstring header and the
   run-command line.** Reason: the brief's verification criterion is that only the relabelled
   check line may differ between the r2 and r3 captures; renaming the header would add a third
   differing output line for a purely cosmetic gain. This is a known cosmetic wart, flagged
   here so it is not read as an oversight: the file to run is
   `proposals/322-a-smooth-cut-c2-subpoly-bound/f1_rate_check_322r3.py` (the command is in the
   reproduction pack), and `diff f1_rate_check_322r2.py f1_rate_check_322r3.py` shows exactly
   the four wording hunks. Rejected: renaming (breaks the two-line diff the brief specifies).
4. **Record the one arithmetic slip in the review's own finding text rather than silently
   adopting it.** At `(0.1,0.05)`, `n=2¹²`, `review-r2.md` L69 lists `+6.13·10⁻³` as an offset;
   it is the deviation, and the offset is `+6.40·10⁻³`. Reason: rule 6 — report honestly what
   the measurement gives. The snippet round 3 actually writes quotes only values that are true
   offsets, so the correction is unaffected. Rejected: quoting `+6.13·10⁻³` as an offset
   (false) or omitting the note (hides a discrepancy the gatekeeper may re-measure).
5. **Pin the `c` of the N6 measurement.** The snippet quotes ratios 0.0607 and 0.0620 without
   stating `c`; my re-measurement reproduces them exactly at `c=0.1`, `b=0`, and the `O(1/n²)`
   conclusion holds at every `c` in the package grid (0.0589/0.0616 at `c=0.05`, 0.0618/0.0623
   at `c=0.25`, 0.0622/0.0624 at `c=0.5`). Reason: a number appearing nowhere else must be
   sourced, and the `c` is part of its definition. Rejected: quoting the ratios without a `c`.
6. **Carry forward round 2, Decisions item 5 (do not re-run `diag_overfull_322.py`).** The
   certificate independently establishes `>2.0pt 0` on the same spliced bytes, re-produced
   byte-identically this round; re-running would cost two `pdflatex` passes for no new
   information.
7. **Record the generator's rewrite of `appH-spliced-r1.tex` explicitly** (round 2, Decisions
   item 6): the script writes that file by design, so it was backed up before the run and
   `cmp`-verified after; only its mtime changed.
8. **Incorporate the derivation record and payload text by reference instead of restating
   them** (N7), and say so in the supersession statement, including for `proposal-r2.md`.
   Reason: restating ~600 lines of round-1 derivation is exactly the new-prose drift that
   produced the round-2 findings; the pinned files are hashed and unedited.

## Milestone assessment

**No milestone trigger claimed; routine.** Round 3 is a wording-correction and confirmation
round. Against `MILESTONE.md`: (1) no important remaining step is derived for A, B, C, D1, E,
F, G-derived or N — round 3 derives nothing new about `C_2` at all; (2) no new no-go; (3) no
merged or accepted claim is wrong (the round-1 rate error lived only in `proposal-r1.md`, was
never shipped, and was caught at round 1); (4) no status, priority or completion-classification
change is proposed anywhere; (5) no core-structure or scope change and no critical-path
dependency made optional. Round 1 and round 2 were each `MILESTONE none`; round 3 adds no
result, so the assessment is unchanged. **FLAGS contains neither `BREAKTHROUGH` nor
`LABEL-CHANGE-PROPOSED`**, so no blind second gatekeeper pass is required before integration.

## Status-label recommendation

**None. No manuscript status, priority or completion label is changed or proposed.**

Critical-path list re-derived from ch17 L713–751 and the problem-ledger appendix, live this
round: the label *Completed infrared derivation (matrix-derived)* requires all of **A (L721),
B (L724), C (L728), D1 (L732), E (L738), F (L740), G-derived (L743), N (L747)** DERIVED; H, I,
J are optional within their stated scopes (ch17 L705; CLAUDE.md rule 1). This package touches
no item's label. Problem A remains **OPEN / CRITICAL PATH for the matrix-derived label /
PROGRAMME CONDITIONAL** (appH L16–17, re-read live). Round 3 changes no label and proposes
none.

**For the planner's record only (not a manuscript label, not proposed by me):** the frontier
edge `A.omega-eps-C2-spectral-bound-or-nonconvergence` is `state_post331: untried` (L5577,
live). Round 1 supplied a sub-polynomial growth result satisfying the second `requires_symbols`
disjunct; rounds 2 and 3 change nothing about that. Whether the bound **discharges** the edge
is the planner's and author's call. No frontier edit and no label edit is made by this package.

## Author decision needed

**None.** Round 3 changes no definition, assumption, scope statement, status passage, priority
or completion label; it introduces no core change and makes no critical-path dependency
optional. The only open call — whether the sub-polynomial bound discharges the frontier edge —
is a planner/author planning decision, not a manuscript label/scope/core change.

Two author-gated questions are carried from rounds 1 and 2, **not engaged or resolved by this
package**: (i) the protocol-3(a) literal full scan is UNDISCHARGED and re-pinned to ordinal
232, with the substitute protocol and the chunked-scan-agent-vs-substitute decision open;
(ii) the D1 / G-derived versus D / G naming discrepancy between CLAUDE.md rule 1 / Chapter 17
and the problem-ledger appendix.

## Remaining open step

Unchanged from rounds 1 and 2. This bound is a sub-lemma in the first-order Gaussian chain; it
does **not** close Problem A's original target (`ass:dictionary` derived, or the chains
re-derived without it). What would still be needed:

1. **Convergence + identification of the limit** of `C_2(n)` (the bound gives growth, not a
   limit). This is the continuum question and "the next step that would actually feed
   `ass:dictionary`", recorded as a lead on `A.omega-eps-continuum-regulator`.
2. **Sharp-region admissibility** — whether `ass:dictionary` consumes smoothed regions
   (appH L3164, conditional). Separate edge `A.omega-eps-admissible-regions-reading`
   (`next_3`).
3. **The gating matrix-to-modular map** — the derivation of `ass:dictionary` (route (a)) or
   re-derivation of the chains without it (route (b)). None of the three is addressed by this
   package, and per review-r4 L201 (quoted verbatim at frontier L44, L61, L5579, L5612 and
   L5774) none of the `C_2`-bound avenues "transfers to the gating matrix-to-modular map."

Round 3 adds no new open step and closes none.

## Special instructions for the gatekeeper

**Scope limits — what must NOT be asserted from this package:**

- That `C_2(n)` **converges**, or that a **limit** is identified. The result is an upper bound
  on growth (`O(ln²n)`), explicitly "not a proof of convergence and not an identification of a
  limit."
- That the **edge is discharged/closed/consumed**, or any frontier state change. Discharge is
  the planner's/author's call.
- That **Problem A** is advanced toward DERIVED, or that `ass:dictionary` is derived. The
  payload states "nothing here closes Problem~A"; the bound is a chain sub-lemma.
- That the bound is **tight**. (star) is loose by ≈140–3600×, the explicit form by
  ≈10⁷–10¹¹×; it "settles the growth class, not the rate".
- That the result is **uniform in `c`**: `K_0(c)=128/c²·Σ_4` blows up as `c→0`; the
  sub-polynomial conclusion is at each **fixed** `(c,b)`.
- That it applies to the **sharp** cut, to `b₂≠0`, or beyond first order.
- That the corrected rate `E_g ~ e^{-2(1-2b)/c}` is *load-bearing*. It is not (V5): the
  theorem uses the measured `E_g`.
- That the asymptotic holds at `b=0`: the prefactor `2(1-e^{-2b/c})²` vanishes there, the
  separation degenerates to `m=1`, and the end data is algebraic, `O(1/n²)` (N6).
- **New in round 3:** that anything in round 3 is a new result. Round 3 changes wording and
  re-measures three quoted numbers; it adds no theorem, no claim class and no scope statement.

**What to re-check:**

- **N1.** Re-measure the split `dev = pref·(R-1) + offset` at `(0.1,0.05)` and `(0.05,0.1)`,
  `n = 2⁸, 2¹², 2¹⁶, 2¹⁹`, and confirm the residual is negative at both and that only the
  `(0.1,0.05)` offset crosses zero, at `n=2¹⁹`. Note the `n=2¹²` discrepancy recorded in
  §N1 (the review's finding text quotes a deviation there, not an offset).
- **N2.** Re-grep `reports/graph/frontier.yaml` live: "transfers to the gating" at L44, L61,
  L5579, L5612, L5774; "seven orders" at L44 and L5611 only; and the volatility figures
  (5,415,239 B now vs 5,258,712 B at `d7b6931`, delta 156,527 B; zero occurrences of either
  phrase at `d7b6931`).
- **N3.** Diff the two claim tables: exactly rows 11 and 13 differ, 15 of 17 identical.
- **N5.** That the residual order is `O(e^{-1/c} + e^{-(1-2b)/c})` and that the `B` share is
  73% / 98%; and that the round-3 script copy corrects the phrase at **three** script sites
  (docstring, V2 label, V2b label) plus the mirrored comment.
- **The two-line output diff.** `diff output_f1_rate_r2.txt output_f1_rate_r3.txt` must return
  exactly lines 16 and 17, both N5-relabelled check messages, with every numeric line
  identical.
- **The pins.** That all sixteen prior artifacts are unchanged (§Supersession pin table), that
  INS is `3de49b2d…` / 3,210 B and POST `cec23738…` / 1,814,502 B, that the generator re-run
  reproduces both byte-identically with `CERT PASS`, and that `appH-spliced-r1.tex` is
  byte-identical despite the generator rewriting it.
- **The math script.** `output_math_r3.txt` is byte-identical to `output_r1.txt` and
  `output_math_r2.txt`, so the round-1 V0–V11 verification is reproduced exactly by the
  unchanged script.
- That **no manuscript file** is touched by round 3 (§N4, re-checked live).

**Not claimed:** any status/priority/completion change; any definition/assumption/scope change
(protocol 3(c) not triggered); any convergence, limit, discharge, or Problem-A closure; any new
theorem. Spacetime remains emergent throughout (lattice matrix-model statement only).