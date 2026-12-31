# Proposal 340-a-second-order-symbol-remainder, round 2

Gatekeeper verdict on round 1: **ACCEPT WITH REQUIRED REVISIONS**, MILESTONE none, FLAGS
none, PROGRESS first, OPEN 2/6. The derivation was independently re-derived and accepted;
all six findings (B1, B2 blocking; M1 major; M2, M3, M4 minor) are errors in the **payload
text and the documentation**, not in the derivation. Round 2 applies all six and re-verifies.
Nothing in the central result is re-opened and no new mathematics is added beyond what the
corrections require.

## Result

The package still determines the `O(eps^2)` symbol remainder `h` of the Darboux-class
Presentation-A lift. With

```
X^mu = x^mu + eps theta_0^{mu alpha} A_alpha,   E = exp_star(i eps G),
b = A - partial G,   sigma^mu = E^{-1} star X^mu star E,   w^mu = (theta_0 partial G)^mu,

sigma^mu = y^mu + eps (theta_0 b)^mu + eps^2 h^mu + O(eps^3),
h^mu = i theta_0^{mu alpha} [A_alpha, G]_star - (i/2) [w^mu, G]_star
     = (1/2)(w.partial)w^mu - theta_0^{mu alpha}(w.partial)A_alpha + R^mu,
R^mu = i theta_0^{mu alpha} Tail(A_alpha, G) - (i/2) Tail(w^mu, G),
Tail(f,h) = [f,h]_star - i theta_0^{alpha beta}(partial_alpha f)(partial_beta h),
```

all of which are **unchanged from round 1**, the four consequences of round 1 also stand
(the exact second-order slice coefficient `g partial_s g|_Pi - h^s|_Pi`, closing 339's open
term; `h` is not zero in general; the degree criterion for `R^mu`; the rank-two / 4D parity
split). Round 2 corrects four statements inside the inserted paragraph and two statements
in the documentation:

| # | Finding | Where | Correction |
|---|---------|-------|------------|
| B1 | blocking | payload display, 4D Poisson reduction | spurious factor `2` removed, antisymmetrisation restored (S-1) |
| B2 | blocking | payload, degree bound on `h^mu` | bound is `max(deg A + deg G - 2, 2 deg G - 3)` (S-2) |
| M1 | major | payload, parity paragraph conclusion | "the exact slice is `O(eps^3)`" replaced by "the second-order coefficient of the slice vanishes: `y^s = -eps g|_Pi + O(eps^3)`" (S-3) |
| M4 | minor | payload closer | reworded so it is no longer the rendered twin of the closer of the paragraph immediately before the insertion point (S-4) |
| M2 | minor | proposal-r1 Sec. 4 and the `verify` script note | the S6b mechanism is individual vanishing of every `T_3`, not inter-block cancellation |
| M3 | minor | reproduction-pack documentation | the capture command does not append a second `EXIT 0` |

**Corrected statement B1 (established; re-derived and checked).** For data even in the
slice coordinate `z^s`, `partial_s f|_Pi = partial_s h|_Pi = 0`, so every Poisson term
carrying a slice derivative vanishes on `Pi` and

```
i sum_{alpha, beta} theta_0^{alpha beta}(partial_alpha f)(partial_beta h)|_Pi
  = i sum_{alpha, beta != s} theta_0^{alpha beta}(partial_alpha f)(partial_beta h)|_Pi
  = i sum_{alpha < beta, alpha, beta != s} theta_0^{alpha beta}
      [ (partial_alpha f)(partial_beta h) - (partial_beta f)(partial_alpha h) ]|_Pi .
```

The last equality is the antisymmetrisation `theta_0^{beta alpha} = -theta_0^{alpha beta}`
together with `theta_0^{aa} = 0`. For `theta_0^{01} = theta_0^{23} = 1` and `s = 2` the
pairs available among `{0,1,3}` are only `(0,1)` and `(1,0)`, so the expression is
`i[(partial_0 f)(partial_1 h) - (partial_1 f)(partial_0 h)]|_Pi`. The round-1 form
`2i sum_{alpha<beta} theta_0^{alpha beta}(partial_alpha f)(partial_beta h)|_Pi` is wrong on
every test pair: for `f = z_0^2`, `h = z_0 z_1` the true value is `2i z_0^2` and the
round-1 form gives `4i z_0^2`. The trailing claim "which is not zero in general" and the
counterexample `h^s|_Pi = 2(z^0)^2` are unaffected, and check S9b confirms that the
corrected reduction reproduces the Poisson value `-2i(z^0)^2` from which that counterexample
value comes.

**Corrected statement B2 (established; re-derived and checked).** In
`h^mu = i theta_0^{mu alpha}[A_alpha,G]_star - (i/2)[w^mu,G]_star` the two parts have
different degree budgets. Every Moyal term of order `n >= 1` pairs the `n`-th derivatives of
both factors, so

- the `A`-part has degree at most `(deg A - n) + (deg G - n) <= deg A + deg G - 2`;
- the `w`-part, with `deg w <= deg G - 1`, has degree at most
  `(deg G - 1 - n) + (deg G - n) = 2 deg G - 1 - 2n <= 2 deg G - 3`.

Hence `deg h^mu <= max(deg A + deg G - 2, 2 deg G - 3)`. The two branches are equal when
`deg A = deg G - 1` and the `w`-branch strictly dominates when `deg A <= deg G - 2`. Two
refutations of the round-1 bound, both now checks in the pack: profile **P5**
(`deg A = 2`, `deg G = 4`) has `deg h = 5 > 4`, and `A` constant with `G = y_0^3 y_1`
has `deg h = 5 > 2` (explicitly `h^0 = (3/2) y_0^5`, the Poisson term of
`-(i/2)[y_0^3, y_0^3 y_1]_star`). Neither branch of the `max` is redundant: the `w`-branch
is attained by P5 and S10b, the `A`-branch by P1, P3, P6, S6b, S6c, S8 and S8e. The
criterion for the tail is unchanged and remains **necessary, not sufficient**.

**Corrected statement M1 (wording; established).** The parity conditions give
`h^s|_Pi = 0` and `partial_s g|_Pi = 0`, hence `H_2 = g partial_s g|_Pi - h^s|_Pi = 0`.
They do **not** give `y^s = O(eps^3)`: the slice height is
`y^s = -eps g|_Pi + O(eps^3)` and `-eps g|_Pi` is generically nonzero (profile P1 gives
`H_1 = -y_0 != 0`, printed by check S5). The corrected sentence states what is proved.

**Corrected statement M4 (wording).** The round-1 closer was the rendered twin of the
closer at `appH` L3699-3700, so after splicing two consecutive paragraphs ended with the
same status sentence. The round-2 closer is reworded; it is still one scoped status sentence
and still states the current Problem A labels.

**Corrected statement M2 (documentation; established, now a check).** For the S6b profile
all eight third-order bidifferentials `T_3(A_alpha, G)` (`alpha = 0..3`) and `T_3(w^mu, G)`
(`mu = 0..3`) vanish **individually**: `A_0 = z_0^3` and `A_1 = z_1 z_2^2` are the only
cubic components of `A`, and in each case the forced `theta_0` pairings require third
derivatives of `G` that vanish (`partial_1^3 G = 0` for `A_0`, and
`partial_0 partial_3^2 G = partial_3^2 partial_0 G = 0` for the three nonzero third
derivatives of `A_1`), while `A_2`, `A_3` and all four `w^mu` are at most quadratic. So `R = 0` for S6b is by individual vanishing,
**not** by cancellation between the two `theta_0` blocks. The fact `R = 0` is correct, and
C5 ("necessary, not sufficient") is still established by **P5**, whose cancellation is real:
`T_3(w^0, G)` has exactly two nonzero pairings, and they cancel: `((0,0,0),(1,1,1))`
contributes `theta_0^{01}^3 (partial_0^3 w^0)(partial_1^3 G) = 1 . 6 . 6 y_1 = +36 y_1`
and `((1,1,1),(0,0,0))` contributes `theta_0^{10}^3 (partial_1^3 w^0)(partial_0^3 G) =
(-1) . 6 . 6 y_1 = -36 y_1`, with every mixed pattern vanishing because `w^0 = y_0^3 + y_1^3`
has no mixed third derivative. I re-derived that cancellation by hand this round; the pack
asserts the S6b mechanism through the eight individual vanishing checks S6bt3, and asserts
`R = 0` for P5 through the new check S11, which also records that the degree criterion
allowed `R != 0` there - so the criterion is necessary but not sufficient.

**Corrected statement M3 (documentation).** See the reproduction pack below: the documented
capture command redirects the script's own output and appends nothing, so the capture ends
with the single `EXIT 0` line the script prints. The round-1 captured file carries a second
`EXIT 0` from the capture wrapper used in round 1; that is a capture artifact, as
`review-r1.md` Sec. 3 itself noted.

**Verification.** `verify_340_r2.py` runs 96 symbolic checks, all passing: the 76
round-1 checks are unchanged except for the S6b note (M2), and 20 new checks cover the two
corrected statements and the corrected mechanism - S9h (hypothesis), S9n (negative control
on that hypothesis), S9/S9t on five 4D pairs (corrected reduction, and the round-1 form
refuted on all five), S9b (the counterexample value), S10/S10t/S10b/S10c (the corrected
degree bound on six 2D and five 4D profiles, with both refutations of the round-1 bound),
S11 (P5: the criterion allows `R != 0` and `R = 0`, so it is necessary but not sufficient -
the evidence that replaces S6b after M2), and S6bt3/S6bt3h (the eight individual `T_3`
vanishings, with a nonzero `T_3` as teeth). The
generator reproduces the PRE pin and the anchor and produces new INS/POST hashes; the
out-of-repo compile certificate is **CERT PASS** with 0 Overfull `\hbox` above 2pt, 0
undefined references or citations and 0 multiply-defined labels, at 718 pages.

**Not established, and not claimed** (unchanged from round 1). The cut, the canonical
momenta, the state and the centre are *not* extended beyond first order; this is a statement
about the **symbol** of the dressed coordinate matrices at one order (`eps^2`). Problem A
remains OPEN, CRITICAL PATH for the matrix-derived label, PROGRAMME CONDITIONAL. Missing
step (i) and its "nor orders beyond the first" clause (`appH` L10137) remain accurate as
stated. No status, priority or completion-classification label is changed. Spacetime and the
metric remain emergent.

## Target and status

**Target (unchanged).** Gatekeeper avenue (1) after 339: the `O(eps^2)` symbol remainder
`h`, quoted from `proposals/339-a-second-order-darboux-slice/ledger_record_339.txt`
L43-48. Round 2 does not change the target; it corrects the text in which the round-1 result
is stated.

**Problem and ledger entry.** Problem A (infrared dictionary), `sec:status-A`,
`chapters/appH-microscopic-proofs.tex` L12-24, re-read live this round:

> Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
> Completion: PROGRAMME CONDITIONAL. The target is the Problem~A item
> of Section~\ref{sec:ch17-done}: Assumption~\ref{ass:dictionary}
> derived, or the chains of the other critical-path problems re-derived
> without invoking it.

**Original target.** The Chapter 17 criterion item (`sec:ch17-done`,
`chapters/ch17-agenda.tex` L711-752, re-read live this round) requires Assumption
`ass:dictionary` derived, or the chains of the other critical-path problems re-derived
without invoking it. The sub-target this package touches is Problem A route (b)
sub-problem 1 (`appH` L3713-3715, "constructing that algebra on nonconstant backgrounds,
with its slice, canonical momenta, state and centre") and its "orders beyond the first"
clause at `appH` L10137.

**Critical-path set re-derived from the current manuscript** (Chapter 17 L711-752 and the
problem-ledger appendix): **A, B, C, D1, E, F, G-derived, N**. Problems H, I and J remain
optional within their stated scopes (`ch17-agenda.tex` L705, L764-765). Discrepancies:
none found between the Chapter 17 criterion and the ledger labels for these eight.

**Classification: PROGRAMME-CONDITIONAL.** No premise of the Problem A target is discharged
by this package, in round 1 or round 2. The completion classification is unchanged.

## Source reading

**digest + targeted reads.** `python scripts/make_digest.py --check` printed
`DIGEST CURRENT` at the start of this round; the digest header reports `head: cd4bc373...`,
`chapters-hash: b38d3abb1ad05933`, `files: 30`, `dirty-chapters: yes`. Per the standing note
that the check is vacuous on a permanently dirty tree, every anchor and every corpus line
relied on below was re-read live against current bytes rather than taken from the digest.
`git status` shows `chapters/appH-microscopic-proofs.tex` and `chapters/ch12-hbev.tex`
modified; the PRE pin of this package matches the live `appH` bytes.

Read live in this round:

- `chapters/appH-microscopic-proofs.tex` L12-24 (Problem A ledger label), L2278-2295
  (dressing and gauge transformations; the degree-2 operator identity at L2283-2287),
  L2455-2482 (the tuples, the exact identity `[x^mu,G]_star = i(theta_0 partial G)^mu` at
  L2463, and `(J-M)_f` exact for `f` of degree at most 3 at L2474-2477), L3688-3712 (the
  orbit-covariance closer at L3699-3700 and the `Missing step.` anchor at L3702), and the
  live anchor counts (two-line anchor count 1; one-line stem count 9).
- `chapters/ch17-agenda.tex` L705-766 (`sec:ch17-done`: the eight-item criterion and the
  D2 / optional-scope statements).
- `proposals/340-a-second-order-symbol-remainder/review-r1.md` in full, and
  `proposal-r1.md` in full.
- `proposals/339-a-second-order-darboux-slice/ledger_record_339.txt` L38-52 (the avenue
  list this package answers and the scope statement 339 leaves).
- `scripts/payload_kit.py` in full (guards, positive controls, splice, certificate).
- Label resolution: `\label{ass:dictionary}` occurs once (`chapters/ch03-matrix-action.tex`
  L362) and `\label{def:rhoD}` once (`chapters/ch06-entanglement-equilibrium.tex` L176);
  no duplicate definitions, and both are referenced from `appH` (70 and 38 sites
  respectively), so the two `\ref`s in the payload resolve. `scripts/label_index.py` was
  **not** run because it writes `scratch/label-index.md`, which is outside this proposal
  folder; the equivalent facts were established by the read-only search above and by the
  kit's label guard, which resolves every `\ref` against the live chapter labels.

A full scan of every `chapters/**/*.tex` file was **not** performed and is not claimed.
Protocol 3(c) is not triggered: round 2 changes no definition, no assumption, no scope
statement and no status passage; it changes four sentences inside one new paragraph that is
itself not yet integrated.

## Research and reasoning

### 1. The corrections, with before and after

**B1 (blocking). Payload display, 4D Poisson reduction.**

Before (`payload_src_340_r1.tex` L56-59):

```latex
\[
  2\mathrm i\sum_{\alpha<\beta,\ \alpha,\beta\neq s}\theta_0^{\alpha\beta}
  (\partial_\alpha f)(\partial_\beta h)\big|_\Pi ,
\]
```

After (`payload_src_340_r2.tex`, snippet S-1):

```latex
\[
  \mathrm i\sum_{\alpha,\beta\neq s}\theta_0^{\alpha\beta}
  (\partial_\alpha f)(\partial_\beta h)\big|_\Pi
  =\mathrm i\sum_{\alpha<\beta,\ \alpha,\beta\neq s}\theta_0^{\alpha\beta}
  \bigl[(\partial_\alpha f)(\partial_\beta h)-(\partial_\beta f)(\partial_\alpha h)\bigr]
  \Big|_\Pi ,
\]
```

Why the correction is right: the Poisson part of `[f,h]_star` is
`i sum_{alpha,beta} theta_0^{alpha beta}(partial_alpha f)(partial_beta h)` over **all**
index pairs; evenness in `z^s` kills the pairs with `alpha = s` or `beta = s` on `Pi`,
leaving the double sum over `alpha, beta != s`, and antisymmetrising that double sum gives
the bracketed form. The double-sum form is also the one consistent with the `Tail`
definition two displays earlier in the same paragraph, which subtracts exactly
`i theta_0^{alpha beta}(partial_alpha f)(partial_beta h)`. Deviation from the gatekeeper's
S-1 snippet: the closing `\bigl[... \bigr]\Big|_\Pi ,` is split over two source lines for
the manuscript's line-width style. No math byte is changed by that split.

Checks: S9 (five pairs, `full == restricted == antisymmetrised` on `Pi`), S9t (the round-1
form differs on all five), S9h (hypothesis: the test data are even in `z^2`), S9n
(negative control: with data odd in `z^2` the Poisson part on `Pi` is `i z_0 != 0` while
the restricted sum is `0`, so the hypothesis is needed), S9b (the counterexample value).

**B2 (blocking). Payload, degree bound on `h^mu`.**

Before (`payload_src_340_r1.tex` L68):

```latex
most \(3\), and \(h^\mu\) has degree at most \(\deg A+\deg G-2\); the cut, the
```

After (snippet S-2):

```latex
most \(3\), and \(h^\mu\) has degree at most
\(\max(\deg A+\deg G-2,\ 2\deg G-3)\); the cut, the
```

Why the correction is right: the derivation above (two degree budgets, one per part). The
round-1 bound silently assumed the `w`-part obeys the same budget as the `A`-part, which
fails because `w` has degree `deg G - 1` while being commuted with `G` of degree `deg G`.
Scope consequence, stated plainly: the round-1 sentence in "Remaining open step" that used
the bound to name a regime (`deg A + deg G <= 5`) is **withdrawn** in this round; the
corrected bound is what the operator-level step must be recomputed from. The conclusion of
the paragraph (nothing is extended beyond first order) is unaffected.

Checks: S10 (six 2D profiles), S10c (five 4D profiles), S10t and S10b (the two refutations
of the round-1 bound, with the printed degrees), and S11 (P5: the criterion allows `R != 0`
and `R = 0`, which is what keeps C5 true after the S6b mechanism is corrected).

**M1 (major). Payload, parity paragraph.**

Before (`payload_src_340_r1.tex` L52-53):

```latex
is odd as well, so \(h^s|_\Pi=0\) and \(\partial_sg|_\Pi=0\) and the exact slice is
\(O(\epsilon^3)\).
```

After (snippet S-3):

```latex
is odd as well, so \(h^s|_\Pi=0\) and \(\partial_sg|_\Pi=0\), and the second-order
coefficient of the slice vanishes: \(y^s=-\epsilon\,g|_\Pi+O(\epsilon^3)\).
```

Why: the displayed slice height two paragraphs earlier is
`y^s = -epsilon g|_Pi + epsilon^2 (g partial_s g - h^s)|_Pi + O(eps^3)`; the parity
conditions zero the second coefficient only. The corrected sentence restates the displayed
formula in the case at hand and asserts nothing new.

**M4 (minor). Payload closer.**

Before (`payload_src_340_r1.tex` L73-74), rendered identically to `appH` L3699-3700:

```latex
Problem~A remains OPEN; its completion remains
PROGRAMME CONDITIONAL.
```

After (snippet S-4, the gatekeeper's suggested wording, used verbatim):

```latex
This determination leaves Problem~A OPEN and its completion
PROGRAMME CONDITIONAL.
```

Why: manuscript convention is one scoped status sentence per new paragraph and no repeated
closing status line on consecutive paragraphs. The corrected sentence keeps one scoped
status sentence and restates the same two labels.

**M2 (minor). Proposal-r1 Sec. 4 and the script note.**

Before (`proposal-r1.md` L289-290): "... for S6b the two `theta_0` blocks contribute equal
and opposite `T_3` terms." Before (`verify_340_r1.py` L417-419): "... (both theta blocks
contribute equal and opposite T_3 terms) ...".

After (`verify_340_r2.py`, the note printed after the S6b profile):

```
S6b note: R = 0 here although the degree criterion allows R != 0.  Check S6bt3 below shows
that every T_3 argument of this profile vanishes individually, so R = 0 is by individual
vanishing and NOT by cancellation between the two theta_0 blocks (review-r1 finding M2).
The genuine cancellation case is P5 in 2D; the nonzero-remainder case is S6c.
```

and the mechanism sentence in this proposal (Result, "Corrected statement M2"). The payload
never contained the claim, so no integrated text is affected.

**M3 (minor). Reproduction-pack documentation.**

Before (`proposal-r1.md` L618-619): "Expected invariant tail (the script prints its own
`EXIT 0` summary line; the capture command above appends a second one, so the file ends with
two identical `EXIT 0` lines)". After: the corrected statement is in the reproduction pack
below; the documented command appends nothing.

### 2. What is unchanged, and why it was not re-derived

The round-1 derivation (the conjugation ordering pinned by `appH` L2650 and L3565, the
star-conjugation expansion to `O(eps^2)`, the assembly of `h`, the classical/tail split, the
IFT slice identity, the 2D parity theorem and its 4D failure) was independently re-derived
by the gatekeeper and accepted; `review-r1.md` Sec. 1 and Sec. 3 record it. Round 2 therefore
re-runs the round-1 checks unchanged (76 of them, diff-verified: `verify_340_r2.py` differs
from `verify_340_r1.py` at exactly four sites - the header line, the Run line plus a
round-2 note, the S6b note, and the appended round-2 section (188 lines); every other line
is byte-identical, and the check count goes 76 -> 96) and adds only the checks that cover the corrected statements.

Two hand re-derivations were done this round because a correction depends on them:

- **B1 on the counterexample.** `f = A_3 = z_0 z_1`, `h = G = z_0^2 + z_2^2`, `s = 2`,
  `Pi = {z_2 = 0}`. `partial_0 f = z_1`, `partial_1 f = z_0`, `partial_0 G = 2 z_0`,
  `partial_1 G = 0`. The corrected reduction gives
  `i[theta_0^{01}(z_1)(0) + theta_0^{10}(z_0)(2 z_0)] = -2i z_0^2` on `Pi`, and
  `h^s = i[A_3,G]_star` so its Poisson part is `i(-2i z_0^2) = 2 z_0^2`, which is the
  counterexample value already in the payload. Check S9b asserts exactly this.
- **B2 on P5.** `w^0 = y_0^3 + y_1^3`, so `T_3(w^0, G)` has exactly two nonzero pairings,
  `((0,0,0),(1,1,1))` with weight `+1` giving `6 . 6 y_1 = +36 y_1` and `((1,1,1),(0,0,0))`
  with weight `-1` giving `-36 y_1`; they cancel, so `R = 0` for P5 by cancellation, while
  `deg h^0 = 5` comes from the Poisson term of `[w^0, G]_star`. This is the profile that
  keeps C5 ("necessary, not sufficient") true after the S6b mechanism is corrected.

### 3. Comparison with the original target

Unchanged from round 1: the package moves the **slice ingredient** from "first-order symbol
only" to "exact at second order in the symbol" and determines the symbol coefficient the
corpus records as a remainder at two places (`appH` L3564-3567 and the `O(eps^2)` of
`appH` L3645-3646). It does not construct the cut, the momenta, the state or the centre
beyond first order, does not address the Theta error control (object (b)), and does not touch
the cut / `partial M` identification of missing step (i). The target remains open.

## Claim classification

| # | Claim | Class |
|---|-------|-------|
| C1 | The conjugation ordering `sigma = E^{-1} star X star E` is the one the corpus records (`appH` L2650, L3565); the opposite ordering contradicts `appH` L3565 | established (derived + control C3) |
| C2 | `[G,y^mu]_star = -i(theta_0 partial G)^mu` exactly | established (corpus identity `appH` L2463, re-verified by control C4) |
| C3 | `sigma^mu = y^mu + eps(theta_0 b)^mu + eps^2 h^mu + O(eps^3)` with `h` given by (3.1) | established (derived; verified on 9 profiles incl. generic 2D data) - unchanged in round 2 |
| C4 | The classical/tail split with `R` given by (4.1) | established (derived; structural check S3t on every profile) - unchanged |
| C5 | Degree criterion: `R = 0` if `deg A <= 2` or `deg G <= 2`; `R != 0` requires (`deg A >= 3` and `deg G >= 3`) or `deg G >= 4` | established (proved); the criterion is necessary, not sufficient. **Round 2:** the surviving-evidence profile is P5 (real cancellation, `T_3(w^0,G) = +36y_1 - 36y_1`, re-derived by hand this round and now asserted by check S11); S6b is removed from this evidence because its `R = 0` is individual vanishing (S6bt3), not cancellation |
| C6 | Exact slice height `y^s = -eps g|_Pi + eps^2(g partial_s g - h^s)|_Pi + O(eps^3)` | established (derived via IFT; residuals verified) - unchanged |
| C7 | 2D rank-one parity theorem: even `G` and `A_0` imply `h^s|_Pi = 0`, `partial_s g|_Pi = 0`, hence the second-order slice coefficient vanishes and `y^s = -eps g|_Pi + O(eps^3)` | established (proved; verified on 3 profiles and on generic degree-`<=4` symbolic data). **Round 2:** the conclusion is stated as the vanishing of the second-order coefficient, not as "the exact slice is `O(eps^3)`" (M1) |
| C8 | 4D product `theta_0`: even data do **not** force `h^s|_Pi = 0`; the mechanism is the cross-block Poisson term, given by the corrected reduction of B1; a counterexample with `R = 0` exists | established (proved; verified explicitly and generically at degree `<= 2`). **Round 2:** the reduction formula is the corrected one (S-1); checks S9, S9t, S9n, S9b |
| C9 | The `eps^3` residual scaling of 325 D1 is a rank-two-model property, not a parity property | conditional (the 4D failure is proved; the transfer claim about 325 D1's *numerics* is not re-derived here, only bounded by C7/C8) - unchanged |
| C10 | Orbit covariance: first-order shift reproduced; the second-order identity is form-invariant under `G -> G + lambda` | established (verified, G1/G2) - unchanged |
| C11 | The operator statement `J'_mu = sigma^mu(J^Y)` at second order, with the corpus Moyal remainder `(J-M)_{sigma^mu}` exact for symbols of degree at most 3 and `deg h^mu <= max(deg A + deg G - 2, 2 deg G - 3)` | conditional (the degree bound is arithmetic on C3, corrected in round 2; the operator-level identity is the corpus record at `appH` L2283-2287 and L2474-2477, not re-derived here) |
| C12 | `h = 0` in general ("the perturbation is exactly linear in `eps`") | **false** (counterexamples; this is the answer to the gatekeeper's avenue-1 question) - unchanged |
| C13 | The algebra beyond first order (cut, momenta, state, centre); missing step (i); derivation of `ass:dictionary` | unresolved (not addressed) |
| C14 | **Round 2:** the four corrected payload statements B1, B2, M1, M4 are each true as written and each is checked or is a wording restatement of an already-checked display | established (B1, B2 by derivation and by checks S9/S9t/S9n/S9b/S10/S10t/S10b/S10c; M1, M4 by inspection of the displayed slice formula and of `appH` L3699-3700) |
| C15 | **Round 2:** for the S6b profile every `T_3(A_alpha,G)` and `T_3(w^mu,G)` vanishes individually | established (hand-derived above; checked by S6bt3 with the teeth control S6bt3h) |

Inputs retained, not derived: the Darboux class and Hilbert--Schmidt proximity to the
selected tuple; constant nondegenerate `theta_0`; smoothness of the background profile; the
implicit-function nondegeneracy `1 + O(eps) != 0` for `eps` small (the corpus invokes the
same input at `appH` L3570-3571 and L3647-3649).

## Proposed changes

**One insertion. No existing sentence is removed, replaced or reworded.** The framing is
unchanged from round 1 and matches the gatekeeper disposition: insert into
`chapters/appH-microscopic-proofs.tex`, not a by-slug record, because the determined
coefficient belongs next to the first-order paragraph that leaves the remainder open.

File: `chapters/appH-microscopic-proofs.tex`.

Anchor (unique; verified live this round: count 1 in the 1,827,474-byte PRE, at line 3702,
preceded by a CRLF blank line; the one-line stem `\paragraph{Missing step.}` occurs 9 times,
so the two-line anchor is the operative uniqueness guard):

```
\paragraph{Missing step.}
Either route of the Problem~A item of Section~\ref{sec:ch17-done}:
```

The payload is spliced **before** this anchor, i.e. after the closer of the
orbit-covariance paragraph (`appH` L3699-3700) and before the Missing-step paragraph. This
keeps the insertion inside the Problem A block and immediately after the first-order
construction it extends.

What is kept: every existing sentence in the Darboux-class lift paragraph, the
orbit-covariance paragraph including its `O(eps^2)` at L3645-3646 and its scoped closer at
L3694-3700, and the whole Missing-step paragraph. The Missing-step sentence at `appH`
L10137 ("nor orders beyond the first") is **left intact and remains accurate**, because the
algebra as a whole is still not constructed beyond first order.

Payload source: `proposals/340-a-second-order-symbol-remainder/payload_src_340_r2.tex`
(4,561 B, LF). Splice report (`output_payload_340_r2.txt`):

```
PRE   chapters/appH-microscopic-proofs.tex  sha1 359c2219411f38a47a99b99af3e929c70187b301  1827474 B
SRC   r1 sha1 deebb2a079c75a025c73f22a45d17cee970433d0  4314 B (untouched);  r2 sha1 1ff7d5acd594bdfd1c4cbdc64935b87533aea49f  4561 B
DELTA r1 -> r2: S-1  4313 -> 4474 B  (+161); S-2  4474 -> 4492 B  (+18); S-3  4492 -> 4548 B  (+56); S-4  4548 -> 4561 B  (+13)
ANCHOR  PRE line 3702  count 1  (one-line stem count 9)
INS   payload sha1 d22d1a1bf3b80db0ec99f7a4ba0c97eab34ec951  4643 B  CRLF=80
POST  sha1 cc74e9944073b8fec6b2aa48bd0888b09c5d2a3d  1832117 B  (POST line of anchor 3782)
```

`len(POST) = len(PRE) + len(INS)` exactly (1,827,474 + 4,643 = 1,832,117); POST recomputed
independently by slicing and in agreement. Round-1 hashes for comparison: INS
`0e50a0a5a0f0c4c7e5fefe73bbd632be01cd5c8c` (4,390 B), POST
`c99beccebc5b925051cea2790fd425743ecd4672` (1,831,864 B); the PRE pin, the anchor and its
line are unchanged, as expected. The `DELTA` line is produced by guard X0, which proves that
`payload_src_340_r2.tex` is exactly `payload_src_340_r1.tex` plus the four corrections and
nothing else; the byte counts are on the EOL-normalised r1 source (4,313 B), which carries
one embedded CRLF at its two-line closer that `to_crlf_payload` removes.

The inserted LaTeX (verbatim from `payload_src_340_r2.tex`; the four corrected passages are
the parity paragraph, the Poisson-reduction display, the degree-bound sentence and the
closer):

```latex
\paragraph{The second-order symbol remainder of the Darboux-class lift (derived; bounded).}
Keep the notation of the paragraph on the constant-block restriction lift in the Darboux
class: \(X^\mu=x^\mu+\epsilon\theta_0^{\mu\alpha}A_\alpha\), the selected tuple
\(Y=e^{\mathrm i\epsilon G}xe^{-\mathrm i\epsilon G}\), \(b=A-\partial G\), and
\(E=\exp_\star(\mathrm i\epsilon G)\), so that the symbol of \(X^\mu\) in the Weyl
calculus of \(Y\) is \(\sigma^\mu=E^{-1}\star X^\mu\star E\). Expanding the star
conjugation to second order,
\[
  \sigma^\mu=y^\mu+\epsilon(\theta_0b)^\mu+\epsilon^2h^\mu+O(\epsilon^3)
\]
reproduces the first-order profile of that paragraph, by the exact identity
\([x^\mu,G]_\star=\mathrm i(\theta_0\partial G)^\mu\), and determines the remainder it
leaves. With \(w^\mu=(\theta_0\partial G)^\mu\),
\[
  h^\mu=\mathrm i\,\theta_0^{\mu\alpha}[A_\alpha,G]_\star-\frac{\mathrm i}{2}[w^\mu,G]_\star .
\]
Let \(\mathrm{Tail}(f,h)\) be the sum of the odd terms of order at least three of the
Moyal expansion of \([f,h]_\star\), that is
\[
  \mathrm{Tail}(f,h)=[f,h]_\star-\mathrm i\,\theta_0^{\alpha\beta}
  (\partial_\alpha f)(\partial_\beta h) .
\]
The remainder then splits into a classical part and the Moyal tail,
\[
  h^\mu=\tfrac12(w\cdot\partial)w^\mu-\theta_0^{\mu\alpha}(w\cdot\partial)A_\alpha+R^\mu ,
\]
\[
  R^\mu=\mathrm i\,\theta_0^{\mu\alpha}\,\mathrm{Tail}(A_\alpha,G)
        -\frac{\mathrm i}{2}\,\mathrm{Tail}(w^\mu,G) .
\]
\(R^\mu\) is of the same kind as the \(N_\chi\) of the paragraph on the Moyal remainder
in the replica data. Every term of order \(n\) pairs the \(n\)-th derivatives of both
factors, so \(R^\mu\) vanishes when \(\deg A\le2\) or \(\deg G\le2\), and can be nonzero
only if \(\deg A\ge3\) and \(\deg G\ge3\), or \(\deg G\ge4\); the criterion is necessary
and not sufficient, since a profile can cancel the surviving terms.

The slice is the zero set of the dressed slice coordinate \(\sigma^s\), with
\(\partial\sigma^s/\partial y^s=1+O(\epsilon)\), hence a graph over
\(\Pi=\{y^s=0\}\) whose height is determined to second order by \(g=(\theta_0b)^s\):
\[
  y^s=-\epsilon\,g|_\Pi+\epsilon^2\bigl(g\,\partial_sg-h^s\bigr)\big|_\Pi+O(\epsilon^3).
\]
The first term is the first-order height of that paragraph. The second differs from the
coefficient \(g\,\partial_sg|_\Pi\) obtained from the first-order symbol alone by
\(-h^s|_\Pi\), so the orbit-covariance height recorded there with an \(O(\epsilon^2)\)
remainder is determined at that order.

The vanishing of the second-order coefficient for profiles even in the slice coordinate
is a property of the rank-two model, not of evenness alone. When every nonzero pair of
\(\theta_0^{\mu\nu}\) contains the slice index exactly once, every odd term of order at
least three of \([f,h]_\star\) is odd in \(y^s\) for \(f,h\) even, and the Poisson term
is odd as well, so \(h^s|_\Pi=0\) and \(\partial_sg|_\Pi=0\), and the second-order
coefficient of the slice vanishes: \(y^s=-\epsilon\,g|_\Pi+O(\epsilon^3)\). In
dimension four with \(\theta_0^{01}=\theta_0^{23}=1\) and slice
index \(s=2\) the pair \((0,1)\) contributes no slice derivative, the argument fails, and
for data even in \(z^2\) the Poisson part of \([f,h]_\star\) on \(\Pi\) reduces to
\[
  \mathrm i\sum_{\alpha,\beta\neq s}\theta_0^{\alpha\beta}
  (\partial_\alpha f)(\partial_\beta h)\big|_\Pi
  =\mathrm i\sum_{\alpha<\beta,\ \alpha,\beta\neq s}\theta_0^{\alpha\beta}
  \bigl[(\partial_\alpha f)(\partial_\beta h)-(\partial_\beta f)(\partial_\alpha h)\bigr]
  \Big|_\Pi ,
\]
which is not zero in general. For \(G=(z^0)^2+(z^2)^2\) and \(A_3=z^0z^1\), with the
remaining components of \(A\) zero, one has \(\partial_sg|_\Pi=0\) while
\(h^s|_\Pi=2(z^0)^2\neq0\) and \(R=0\), so the failure is classical rather than a
Moyal-remainder effect.

These are statements about the symbol of the dressed coordinate matrices. The operator
identity \(J'_\mu=\sigma^\mu(J^Y)\) carries the Moyal remainder \((\mathcal J-\mathcal M)_f\)
recorded in the paragraph on the replica data, which is exact for a symbol of degree at
most \(3\), and \(h^\mu\) has degree at most
\(\max(\deg A+\deg G-2,\ 2\deg G-3)\); the cut, the
momenta, the state and the centre are not extended beyond first order by this
computation. It does not construct the Presentation-A algebra of
Definition~\ref{def:rhoD} beyond first order in the background gradient, does not derive
Assumption~\ref{ass:dictionary}, and closes nothing in Problem~A.
This determination leaves Problem~A OPEN and its completion
PROGRAMME CONDITIONAL.
```

Labels referenced: `def:rhoD` and `ass:dictionary`. Both were confirmed to have exactly one
definition in the current manuscript (see "Source reading") and the kit's label guard, which
resolves every `\ref` against the live chapter labels, reported CLEAN; no new label is
defined, so no duplicate-label risk is introduced.

**Stale-passage check** (carried over from round 1, re-confirmed). A live scan of
`chapters/appH-microscopic-proofs.tex` for `h^\mu`, `E^{-1}`, `\exp_\star`, `Tail(`,
`\sigma^\mu=y^\mu`, `O(\epsilon^2)` and `O(\epsilon^3)` found **no** existing passage that
states a second-order symbol remainder, that claims `h = 0`, or that claims evenness in the
slice coordinate forces the second-order slice coefficient to vanish. The nearest passages
are `appH` L2650 and L3564-3567 (first-order symbol record, unchanged and reproduced by the
new paragraph), L3645-3646 (orbit height with an `O(eps^2)` remainder, unchanged and now
determined), and L2666 (`omega(J^X) - omega(J'_G) = ... + O(eps^2)`, a different object,
untouched). No replacement is proposed for any of them.

## Verification scripts

All under `proposals/340-a-second-order-symbol-remainder/`.

### File inventory and hashes

Round-1 files are **preserved byte-for-byte and were not edited**; the round-2 work is in
new files. `git`-level proof: the round-1 hashes recorded at the start of this round are
identical to the hashes measured after all round-2 work.

| File | Bytes | sha1 | Role |
|------|-------|------|------|
| `payload_src_340_r1.tex` | 4,314 | `deebb2a079c75a025c73f22a45d17cee970433d0` | round-1 payload source (preserved) |
| `make_payload_340_r1.py` | 6,790 | `964eab605e6200cf3ab18d9ce70554d463943565` | round-1 generator (preserved) |
| `verify_340_r1.py` | 27,824 | `759eecc3e37c8e855300ce4efbbae625ae9e98f8` | round-1 verification, 76 checks (preserved) |
| `diag_340_r1.py` | 2,203 | `1e91b6c2b225f2c51df0953d334167382193cd53` | round-1 diagnostic (preserved; still loads `verify_340_r1.py`) |
| `appH-spliced-340-r1.tex` | 1,831,864 | `c99beccebc5b925051cea2790fd425743ecd4672` | round-1 POST (preserved) |
| `output_payload_340_r1.txt` | 517 | `d3b552ea2773f0181f942fcb3e479b7594843a75` | round-1 splice report |
| `output_verify_340_r1.txt` | 9,952 | `2ee202ba69349d6e85615478451cdc32baf52eee` | round-1 verification capture (two `EXIT 0`, see M3) |
| `output_cert_340_r1.txt` | 733 | `eac976805720d362e86b8866515731aa26b500cd` | round-1 compile certificate |
| `payload_src_340_r2.tex` | 4,561 | `1ff7d5acd594bdfd1c4cbdc64935b87533aea49f` | **new** round-2 payload source |
| `make_payload_340_r2.py` | 13,441 | `3a12df8ee08321ce93487a9cbf505827e012d6f1` | **new** round-2 generator |
| `verify_340_r2.py` | 37,075 | `2753828b4abd9048e3d350bd3c1f192a7cc86e38` | **new** round-2 verification, 96 checks |
| `appH-spliced-340-r2.tex` | 1,832,117 | `cc74e9944073b8fec6b2aa48bd0888b09c5d2a3d` | **new** round-2 POST |
| `output_payload_340_r2.txt` | 783 | `199abfced4237b266e97ab98ba5ffb1bc6d4b009` | **new** round-2 splice report |
| `output_verify_340_r2.txt` | 14,425 | `a496dd47084468ca72edc1d645eb27f992a3467d` | **new** round-2 verification capture |
| `output_cert_340_r2.txt` | 818 | `b525a5425f125660c154fd94f28697966584c812` | **new** round-2 compile certificate |

### Reproduction pack

Run from the repository root, `C:/Users/redgi/Projects/namcg-lab@gpu`.

**(a) Payload guards, the r1-to-r2 delta proof, and the splice** (fast).

```
python -I -B proposals/340-a-second-order-symbol-remainder/make_payload_340_r2.py
```

Expected, in order:

```
== X0: the round-2 source is exactly round-1 + S-1..S-4 ==
   S-1 applied: S-1  4313 -> 4474 B  (+161)
   S-2 applied: S-2  4474 -> 4492 B  (+18)
   S-3 applied: S-3  4492 -> 4548 B  (+56)
   S-4 applied: S-4  4548 -> 4561 B  (+13)
CTRL-X0 FIRED  an undocumented r2 edit (-6 B) is rejected by the delta check
payload guards: CLEAN
CTRL-FIRED ... (22 kit controls) ...
CTRL-X1 FIRED  anchor occurs 9 times (must be exactly once)
CTRL-X2 FIRED  retyped \epsilon -> \varepsilon detected: {...}
CTRL-X3 FIRED / CTRL-X4 FIRED / CTRL-X5 FIRED
CTRL-X7 FIRED / CTRL-X8 FIRED / CTRL-X9 FIRED
CTRL-X6 FIRED  closer token occurs exactly once, ends the payload, and a reworded mutant loses both
CTRL-X10 FIRED re-injecting B1-factor-2 is detected (clean payload: none of 4 present)
PRE   sha1 359c2219411f38a47a99b99af3e929c70187b301  1827474 B
INS   sha1 d22d1a1bf3b80db0ec99f7a4ba0c97eab34ec951  4643 B  CRLF=80
POST  sha1 cc74e9944073b8fec6b2aa48bd0888b09c5d2a3d  1832117 B
anchor PRE line 3702, POST line 3782
```

Guards added in round 2 and why: **X0** proves the r2 source differs from r1 by exactly the
four corrections (with an injected undocumented-edit mutant that must be rejected), so a
correction cannot be smuggled in beside them; **X7, X8, X9** pin the three corrected
statements (the Poisson-reduction display, the `max(...)` degree bound, the reworded parity
conclusion) so a revert to the round-1 text loses the pin; **X10** asserts that none of the
four round-1 error strings occurs in the payload, with a re-injection control. **X6** gained
the mutant it lacked in round 1. X3, X4 and X5 are the round-1 pins on the `h` formula, the
slice coefficient and the counterexample value `2(z^0)^2`; all three are untouched by the
corrections and all three still fire. The script asserts the PRE pin, so a changed
`chapters/appH-microscopic-proofs.tex` stops it with `PRE pin mismatch` rather than
silently splicing.

**(b) Symbolic verification** (the 4D section dominates; allow 15 minutes).

```
cd proposals/340-a-second-order-symbol-remainder
python -I -u verify_340_r2.py > output_verify_340_r2.txt 2>&1
```

The command redirects the script's output and appends nothing, so the capture ends with the
single `EXIT 0` line that the script itself prints. (This is the M3 correction: the
round-1 documentation claimed the command appends a second `EXIT 0`; it does not, and the
round-1 captured file carries its second `EXIT 0` from the capture wrapper used in round 1.)

Expected invariant tail:

```
ALL CHECKS PASS  (96 checks)
EXIT 0
```

Expected invariant values, each a hand-computable number that a sign or factor error would
change:

- **Round-1 values, unchanged.** S5 (P1): 339 constructed coefficient `g d_s g|_Pi = 0`;
  exact coefficient `y0`; shift `-h^s|_Pi = y0`. S6c (4D teeth): `R^0 = 3/2`,
  `h^0 = 3/2 - 9 z0^2 z1^2`, `R^1 = R^2 = R^3 = 0`. S7n: `h^s|_Pi = -2 y0`. S7d: `h^1`
  difference `0`, `h^0` difference `-6 y0 y1^2`. S8e / S8c: `G1 = z0 z1`, `h^s|_Pi = 2 z0^2`,
  `R = 0`. S8d: `h^s|_Pi` has 20 terms and equals the hand formula. C1: residual `-4 y0^2`.
  C2: residual `-2 y0^2`. G1: first-order height shift `-1`.
- **New in round 2.** S9: on `Pi`, `2i z0^2` for `(z0^2, z0 z1)`, `i` for `(z0, z1)`,
  `2i z0^2` for `(z0^2+z2^2, z0 z1+z3^2)`, `2i z1 z3` for `(z0 z3, z1^2+z2^4)`, and
  `-2i z0^2 + 2i z1^2` for `(z0 z1, z0^2+z1^2+z2^2)`. S9t: the round-1 form gives exactly
  twice each of these on the first four pairs and `4i z1^2` on the last (where the dropped
  term is nonzero), so it is refuted on all five. S9n: `i z0` versus `0`. S9b: `-2i z0^2`,
  and `i x` that `= 2 z0^2`. S10: `deg h = 2, 3, 4, 7, 5, 4` for P1-P6 against corrected
  bounds `2, 3, 4, 7, 5, 4`; the round-1 bound is violated only by P5 (`5 > 4`). S10b:
  `deg h = 5`, `h^0 = 3 y0^5 / 2`. S10c: `deg h = 2, 4, 4, 2, 2` for S6, S6b, S6c, S8, S8e
  against corrected bounds `3, 4, 4, 2, 2`. S6bt3: all eight `T_3` are `0`. S6bt3h:
  `T_3(z0^3, z1^3) = 36`. S11: for P5 the degree criterion allows `R != 0` while the
  explicit computation gives `R = ['0', '0']`, so P5 is the individual-vanishing evidence
  for the corrected S6b mechanism (M2), not a cancellation case.
- Exit status `0`; any `FAIL` line or a non-zero exit means the capture is not the one above.

**(c) Out-of-repo compile certificate** (scratch directory outside the repository; the kit
removes both scratch trees afterwards).

```
python -I scripts/payload_kit.py cert <scratch-outside-repo> \
  chapters/appH-microscopic-proofs.tex=proposals/340-a-second-order-symbol-remainder/appH-spliced-340-r2.tex \
  --probe "The second-order symbol remainder of the Darboux-class lift" \
  --probe "coefficient of the slice vanishes" \
  --probe "This determination leaves Problem"
```

Captured result (`output_cert_340_r2.txt`), reproduced with
`> output_cert_340_r2.txt 2>&1` and no appended line:

```
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 1, > 2.0pt 0, max 0.245pt
Output written: 718 pages, 4983099 bytes
probe 'The second-order symbol remainder of the Darboux-class lift': 1
probe 'coefficient of the slice vanishes': 1
probe 'This determination leaves Problem': 1
throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
control (trailing space injected): git diff --check rc=2 -> FIRED
scratch trees removed: True
CERT PASS
```

The two extra probes are the round-2 corrections: they confirm that the reworded parity
sentence and the reworded closer reach the PDF, so a certificate that merely re-finds the
paragraph title cannot pass on a stale splice.

**Right-margin discipline.** The certificate reports zero Overfull `\hbox` above the 2pt
threshold (one box at 0.245pt, pre-existing elsewhere in the book), so the round-2 payload
adds no right-margin breach; the page count is unchanged at 718. The payload also passes the
kit's `max_inline = 90` inline-math guard and the `inline-split` guard, and every long
expression is a display.

**(d) Diagnostic.** `python -I diag_340_r1.py` from the proposal folder. Expected:
`cand1 ... R = ['0','0','0','0']` and `cand2 (teeth) ... R = ['3/2','0','0','0']`. This
script belongs to the preserved round-1 pair and loads lines 1-203 of `verify_340_r1.py`,
which is untouched; no round-2 diagnostic is needed because the new checks are
self-contained in `verify_340_r2.py`.

Symbolic output is a check, not a proof. The proofs are the derivations in "Research and
reasoning" and, for the round-1 objects, in `proposal-r1.md` Steps 2-6.

## Decisions Taken

All decisions below favour the NAMCG infrared derivation / the full-GR (matrix-derived)
derivation and change no label, no scope statement and no core definition.

1. **Apply all six findings, using the gatekeeper's snippets verbatim where they are given.**
   S-1, S-2, S-3 are used as written; the only deviation is a line break inside the S-1
   display for the manuscript's line-width style (no math byte changed). Rejected:
   re-deriving an alternative correction, which would put the payload text outside the
   gatekeeper's reviewed snippets and force another review cycle for no mathematical gain.
2. **S-4 wording: use the gatekeeper's suggested sentence verbatim** ("This determination
   leaves Problem~A OPEN and its completion PROGRAMME CONDITIONAL."). Rejected: composing an
   alternative scoped closer, which would need its own review and could reintroduce a
   repeated status line.
3. **Preserve the round-1 files byte-for-byte and put round 2 in new files** rather than
   editing in place. Reason: the round-1 hashes are the auditable record of what the
   gatekeeper reviewed and accepted-with-revisions; an in-place edit would destroy it. The
   cost is one extra generator and one extra verification script, and the round-1 pair
   (`verify_340_r1.py` + `diag_340_r1.py`) stays internally consistent. Rejected: renaming
   or overwriting the r1 files.
4. **Prove the r1-to-r2 delta mechanically (guard X0) instead of asserting it.** The
   generator applies S-1..S-4 to the r1 bytes and compares to the r2 source, and carries an
   injected undocumented-edit mutant. Rejected: hand-writing the r2 source with no delta
   proof, which is exactly the failure mode that produced B1 and B2.
5. **Pin the corrected statements (X7, X8, X9) and forbid the round-1 error strings (X10).**
   Reason: the corrections are the payload; without pins a future regeneration could revert
   them silently. Rejected: relying on the round-1 pins alone, none of which covers a
   corrected passage.
6. **Add checks for B1 and B2 rather than only correcting the text.** The orchestrator
   required the pack to cover the corrected statements. S9/S9t/S9n/S9b and
   S10/S10t/S10b/S10c do so, each with teeth (the round-1 form is refuted on every test
   pair; both refutations of the round-1 degree bound are asserted). Rejected: text-only
   corrections, which would leave the corrected statements unverified.
7. **Fix the test data of the new parity-reduction checks when the hypothesis control
   fired.** The first round-2 run reported `FAIL S9h` because two of my five test pairs
   (`z0 z1 + z2 z3` and `z1^2 + z2^3`) are not even in the slice coordinate; the identity
   checks happened to pass on them because the surviving `partial_s` factors vanished at
   `Pi` anyway. Replaced by `z0 z1 + z3^2` and `z1^2 + z2^4`, and added S9n as a negative
   control so the hypothesis is now load-bearing rather than decorative. Rejected: keeping
   the pairs and weakening S9h, which would have recorded a false hypothesis.
8. **Withdraw the round-1 regime number `deg A + deg G <= 5`** in "Remaining open step"
   instead of recomputing a replacement. Reason: it was derived from the false bound, and a
   replacement regime would be a new claim about an operator-level step this package does
   not perform. Rejected: carrying the number forward, and inventing a new one (rule 7).
9. **Keep the insertion framing** (gatekeeper disposition: integrate as ordinal 237 into
   `chapters/appH-microscopic-proofs.tex`), not the 339 by-slug pattern. Rejected: the
   by-slug record, which would leave the determined `O(eps^2)` coefficient unrecorded while
   the corpus continues to say `O(eps^2)`.
10. **Do not re-derive the accepted round-1 result.** The gatekeeper re-derived it
    independently and the findings were textual. Re-deriving it would consume the review
    budget without changing any claim. What was re-derived by hand is only what the
    corrections rest on (B1 on the counterexample, B2 on P5 and on the constant-`A`
    profile).

## Milestone assessment

**Routine.** The gatekeeper assessed round 1 as MILESTONE none - a bounded refinement, one
ingredient (the dressed-coordinate symbol) at one order (`eps^2`) of a sub-problem the corpus
itself says "do[es] not meet the item by themselves" (`appH` L3719-3721). Round 2 changes no
result: it corrects four sentences in the payload and two in the documentation. Trigger 1 is
not met and no other trigger applies; nothing in round 2 extends the cut, momenta, state or
centre beyond first order, constructs the Presentation-A algebra beyond first order, changes
any problem's status, or falsifies an accepted claim. No milestone is asserted.

## Status-label recommendation

**None.** No status, priority or completion-classification label is added, removed or
changed, in this package or in the proposed manuscript text.

Critical-path set re-derived from the current manuscript (Chapter 17 `sec:ch17-done` L711-752
and the problem-ledger appendix): **A, B, C, D1, E, F, G-derived, N**; H, I, J optional
within their stated scopes. **Problem A remains OPEN / CRITICAL PATH for the matrix-derived
label / PROGRAMME CONDITIONAL** (`appH` L16-17, quoted verbatim above). **Missing step (i)
remains OPEN** and gated by Problem A, and its "nor orders beyond the first" clause at
`appH` L10137 remains accurate. The proposed paragraph's closer restates those two labels
and closes nothing.

## Author decision needed

**None.** No decision in this round changes a label, a scope statement, a core definition or
an assumption. Round 1's Decision 3 (insertion rather than a by-slug record) is now settled
by the gatekeeper disposition in favour of the insertion, so the discretionary choice noted
there is resolved.

## Remaining open step

To close the original target - Problem A route (b) sub-problem 1, "constructing that algebra
on nonconstant backgrounds, with its slice, canonical momenta, state and centre" beyond
first order - the following remain, in the order the dependency chain runs. Items 2-6 are
unchanged from round 1.

1. **Operator-level second order** (amended in round 2). Replace the symbol statement by the
   operator statement `J'_mu = sigma^mu(J^Y)` together with the corpus Moyal remainder
   `(J-M)_{sigma^mu}`, which is exact for a symbol of degree at most 3 (`appH` L2474-2477),
   and the operator difference `J^X_mu - J'_mu`, which is exact for a symbol of degree at
   most 2 (`appH` L2283-2287). The degree of `sigma^mu` at order `eps^2` is controlled by
   `deg h^mu <= max(deg A + deg G - 2, 2 deg G - 3)` (corrected in round 2, finding B2).
   **The round-1 regime number `deg A + deg G <= 5` is withdrawn**: it was computed from the
   false bound and must be recomputed from the corrected bound when this step is attempted.
   This is the step that would turn the derived symbol into a derived operator identity.
2. **Second-order cut** (avenue 2): the boundary-transport formula at `appH` L3577-3588 is
   first order, and the missing-step (i) cut / `partial M` identification consumes the cut.
3. **Second-order canonical momenta and induced density** (avenue 3): `H_2` enters the
   induced density at `O(eps^3)` through `grad H_1 . grad H_2`; the adjacent 331/332 density
   line is a different order and is not repeated here.
4. **Second-order state and centre** (avenue 4): needed before the prepared-state
   identification can be revisited; the 327/333/334/335 line is currently bounded negatives
   and should not be re-attacked without new structure.
5. **Second-order gauge covariance of the cut and centre forms** (avenue 5). This package
   covers the slice height only (G1/G2).
6. **The Theta error control** (avenue 6, object (b) of the frontier edge, route (a)): a
   distinct object, not to be merged with this line.

None of these is addressed here. Missing step (i) and the derivation of
Assumption~\ref{ass:dictionary} remain open, and Problem A remains PROGRAMME CONDITIONAL.

## Special instructions for the gatekeeper

**Scope limits that must not be exceeded in review or in any integrated text.** These are
the round-1 limits, restated, plus the round-2 additions.

- The result is about the **symbol** of the dressed coordinate matrices to `O(eps^2)`. It is
  **not** a second-order construction of the algebra: the cut, the momenta, the state and
  the centre are first order only. Do not read the inserted paragraph as extending them.
- Do not assert `h = 0`, nor that the background perturbation is exactly linear in `eps`.
  Counterexamples are verified (C12), including one with `R = 0`.
- Do not assert that the 325 D1 numerical result is affected. D1 was computed in the 2D
  model (`theta_0^{12} = 1`) and is untouched; the 4D result bounds the *explanation* of its
  `eps^3` scaling, not its numerics.
- Do not merge object (a) (route-(b) dressed tuple, this package) with object (b) (the
  route-(a) Theta error control) under the frontier edge's conflation guard.
- The degree criterion is necessary, not sufficient. Do not state it as an equivalence.
- The 2D parity theorem's hypothesis is evenness of `G` **and of the `theta_0`-partner
  component `A_{s-bar}`** in the slice coordinate; `A_s` is irrelevant to `h^s` (S7d). Do
  not state the hypothesis as "all components even".
- The vanishing of the second-order slice coefficient for even data holds in the rank-two
  model. In 4D it fails. Do not generalise it.
- **Round 2 additions.** The degree bound on `h^mu` is `max(deg A + deg G - 2, 2 deg G - 3)`;
  do not reinstate `deg A + deg G - 2` alone, and do not reinstate the withdrawn regime
  number `deg A + deg G <= 5`. The 4D Poisson reduction is the double sum over
  `alpha, beta != s` (equivalently its antisymmetrised form), not `2i sum_{alpha<beta}`.
  The parity conclusion is the vanishing of the **second-order coefficient**, not
  "the exact slice is `O(eps^3)`". The S6b profile's `R = 0` is individual vanishing of
  every `T_3`, not inter-block cancellation; the cancellation evidence for C5 is P5.

**What to re-check.**

1. That the four corrections are exactly S-1..S-4 and nothing else: guard X0 proves this
   mechanically (r2 source == r1 source + S-1..S-4, with an undocumented-edit mutant), and
   the `DELTA` line in `output_payload_340_r2.txt` gives the byte accounting.
2. The corrected B1 identity, by hand or by S9/S9t/S9n/S9b. The load-bearing step is the
   antisymmetrisation of the double sum over `alpha, beta != s`; check it on
   `(z0 z1, z0^2+z1^2+z2^2)`, where the dropped term is nonzero.
3. The corrected B2 bound, by the two degree budgets, and the two refutations (P5 and the
   constant-`A` profile). Check that both branches of the `max` are attained.
4. The M1 rewording against the displayed slice formula two paragraphs earlier, and the M4
   rewording against `appH` L3699-3700.
5. The splice: PRE pin `359c2219...` / 1,827,474 B, anchor uniqueness (count 1 at line
   3702), `POST = PRE + INS` exactly (1,827,474 + 4,643 = 1,832,117), and the certificate's
   zero Overfull `\hbox` above 2pt with all three probes found (two of them new in
   round 2).
6. That no round-1 file was modified: the eight preserved hashes in the inventory table.

**Known limitations of the verification** (unchanged from round 1). The 4D generic check S8d
is restricted to degree `<= 2` data, where every Moyal tail vanishes by the degree criterion;
the degree-`>= 3` 4D regime is covered only by fixed profiles. The 2D generic check S7g is
restricted to degree `<= 4`. The new B1 checks are polynomial identities on five fixed pairs
plus one negative control; they are not a generic statement. The new B2 checks cover the
eleven profiles in the script, not all profiles. None of this affects the corrected
statements, which are proved rather than checked, but a stronger generic statement is not
established here.