# Proposal 243-b-zero-cell-occupation-generic, round 2

Edge `B.nonblock-h2-zero-cell-occupation-generic` (rank 10). Researcher round 2,
2026-12-20, addressing `review-r1.md`
(`VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none |
PROGRESS: first | OPEN: 0/3`).

## Result

The three required corrections **S1, S2, S3** and the Finding 4 wording are
applied to the item-243 payload; the verification pack is extended; the
generator, the out-of-repo compile certificate and every pin are recomputed
live. **No mathematical content changes**: the corrections are pure algebra and
qualification, and every added clause is implied by a result already in the
package (Theorem A, the certified-root definition, the counterexample
paragraph) or by an existing manuscript record (the appH L2423 free-lattice
entry). The certificate passes on the spliced payload: 0 undefined citations,
0 undefined references, 0 multiply-defined labels, 0 Overfull \hbox above 2pt,
6/6 PDF-text probes, 585 pages.

Three things beyond the review's list were found and fixed in this round:

1. **A vacuity in r1's evidence for the `eta = 0` case** (the review did not
   report it). At `eta = 0`, `tr M(mu) - 2 = 2cos(2n pi mu) - 2 = -4 sin^2(n pi mu) <= 0`,
   so every root is a **tangential double root** and a sign-change scan cannot
   see one. Round 1's W4 passed on exactly that blind spot and reported "no
   positive root below `1/n`" as evidence. W4's body has been replaced by a
   lattice-resolving check that verifies the closed analytic form and reads the
   certified set off it (new W8 repeats this over `n = 1..8`). This does not
   change any payload statement; it changes the *evidence* for one of them, and
   it is the reason the S3 qualification is necessary rather than cosmetic.
2. **The right-margin scan was never exercised.** r1's certificate reported
   `Overfull hbox: total 0`, so "0 overfull" was not yet a measurement.
   `cert243_r2.py --ctrl` splices in a 300-character unbreakable inline-math
   run and confirms the scan fires (`total 1, > 2.0pt 1, max 1469.141pt`,
   `CERT FAIL`). The scan is real.
3. **Two of my own verification-script defects** (an exponent typo in V13i/V13j
   and a `mu` symbol-rebinding trap inherited from the r1 script) were found,
   diagnosed and fixed; neither was a payload error. Both are recorded under
   "Dead ends" in `JOURNAL.md`.

**Nothing is closed.** Problem B remains
`Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.`
(appH L2203-2205, verbatim). The package's own closer still states that it
supplies no clause of the stationarity condition and adds no closure to the
missing step of Problem B.

## Finding-by-finding map

| review-r1 finding | severity | r2 action | where |
|---|---|---|---|
| 1. false equations: payload line-11 region and the proposal's own Theorem B bullet/derivation | MAJOR | correction **S1** applied at payload line 11; the proposal's Theorem B derivation re-derived and corrected here in "Research and reasoning" | payload L11; this file, section S1; checks V10a-f, V11a-f, V12a-f, W11a-e |
| 2. false scenario clause at payload line 6 | MAJOR | correction **S2** applied, verbatim from the review's snippet | payload L6; checks V10e-f, W10a-f |
| 3. unqualified biconditional at payload line 22 | MAJOR | correction **S3** applied in both places the review names: **S3a** at line 18 (`eta != 0` qualifier on the certified-root equation) and **S3b** at line 22 (qualifier plus the `eta = 0` exception) | payload L18, L22; checks V13a-j, W8a-c, W9a-c |
| 4. closer wording at payload line 24 | MINOR | **adopted**, with the reason recorded in "Decisions Taken" | payload L24 |
| 5. pack extension: (a) `A+B = D/T`; (b) endpoint at `mu = 1/2`; (c) corrected monotonicity chain; (d) `eta = 0` exception against a root scan; (e) occupancy biconditional against a root scan on an `eta != 0` grid including small `eta` | requested | all five added, each with teeth; plus (f) the `eta = 0` tangency/vacuity check and (g) the overfull-scan control, which the review did not request | V10-V13h2, W4(replaced), W8-W11; `cert243_r2.py --ctrl` |
| 6, 7. record-level for orchestrator/pathfinder | record | **no payload action taken.** `reports/graph/frontier.yaml`, `reports/ledger.md` and `MILESTONE.md` were not touched | - |

The sibling edge `B.nonblock-h2-zero-cell-criterion-proof` is **not** bundled
and was not touched.

## Target and status

**Problem.** Problem B, replica Ward identity (`chapters/appH-microscopic-proofs.tex`
L2199-2205, `\section{Problem B: replica Ward identity}`, label `sec:status-B`).
Ledger label, verbatim at L2203-2205:

> Status: OPEN. Priority: CRITICAL PATH. Completion:
> PROGRAMME CONDITIONAL. The first-law identity is established, but
> the stationarity condition for the tensor block is not derived.

**Frontier edge.** `B.nonblock-h2-zero-cell-occupation-generic`, rank 10. Its
sibling `B.nonblock-h2-zero-cell-criterion-proof` is explicitly not bundled.

**Classification: PROGRAMME-CONDITIONAL, not DERIVED.** This package is a
bounded structural result about the flat-cone scalar monodromy of the per-ray
class. It derives no clause of the fixed-volume tensor-block stationarity
condition, which is Problem B's missing step (`ch17-agenda.tex` L664-665:
"derive the fixed-volume tensor-block stationarity from the microscopic
action, not only for conformal variations").

**Dependencies, re-derived from the current sources.** `ch17-agenda.tex`
L650-676 gives the critical-path order D1, C, F, N, B, G, with A and E not
placed in the sequence because each removes a premise several items use
(`Assumption~\ref{ass:dictionary}`, `Assumption~\ref{ass:lorentzian}`), and
L674-676: "A derivation of B or F that still invokes
`Assumption~\ref{ass:dictionary}` is DERIVED only after Problem A is." So any
B derivation is gated on A (author-parked) unless it avoids that assumption.
This package invokes no such assumption and routes through neither A nor D1;
it is a side result on the per-ray monodromy, and it does not discharge any
gating relation. The apex resolvent identification remains gated on item 237
(unchanged from r1).

**Discrepancies flagged.** None found between the agenda and the problem-ledger
appendix on this target: the ledger entry quoted above and the agenda's item 5
agree that B is open, critical path and that its missing step is the
stationarity condition. The review-r1 verdict line (`OPEN: 0/3`) counts three
unresolved MAJOR findings, all of which this round addresses; it is not a
problem-status count.

## Source reading

**Digest + targeted reads.** Not a full scan; no definition, assumption, scope
statement or status passage is changed by this proposal, so a full scan is not
triggered (CLAUDE.md source-reading protocol 3).

- `scratch/digest.md`: compact, `DIGEST CURRENT` as reported by the dispatch;
  `make_digest --check` is not relied on as evidence of freshness on this
  permanently-dirty tree.
- `CLAUDE.md` and `.claude/agents/researcher.md`: read in full.
- `review-r1.md`: read in full (107 lines), including the three corrected
  snippets at L73-105.
- `chapters/appH-microscopic-proofs.tex`: re-pinned live
  (`f0d6b98e7e0618f5b42179f0f29d88ea112405c5`, 1,379,493 B, 7,045 CRLF -
  unchanged from r1 and from the review). Targeted reads: L2199-2210 (the
  Problem B ledger label), L2414-2424 (the monodromy record and the free-lattice
  entry that S3 cites), and the anchor region at L2503. The r1 full read of
  L2199-2504 is not repeated.
- `chapters/ch17-agenda.tex`: re-pinned live
  (`76e2d8bfbb938631eae3295fa3caef30097e6e34`, 39,763 B - unchanged); L645-678
  read this round for the critical-path order and the Assumption gating.
- `scripts/payload_kit.py`: L340-424 read (`compile_cert`, the overfull scan at
  L380-382, the probe machinery at L385-397) to confirm what the certificate
  does and does not exercise.
- `proposal-r1.md`: targeted reads at L26-40 and L188-205 (the Theorem B
  bullet and derivation that Finding 1 identifies as false) and at the quoted
  payload block L455-473.
- `JOURNAL.md`, `cert243_r1_output.txt`, `gen243_r1.py`, `cert243_r1.py`: read
  in full.

No file was unreadable. No `chapters/` or `bib/` file was modified;
`git status --porcelain -- chapters/` is empty and the whole tree shows only
`?? proposals/243-b-zero-cell-occupation-generic/`.

## Research and reasoning

The setting is unchanged from r1 and is not re-derived here: the flat cone of
total angle `2 pi n`, the scalar field without matrix fibre, the
Wronskian-conserving jumps `u(chi^+) = tau_j u(chi^-)`,
`u'(chi^+) = tau_j^{-1}(u'(chi^-) + sigma_j u(chi^-))` at the `2n` rays
`chi_j = j pi`, arc transfer `P(mu)` with `ell = pi`, and the monodromy
`M(mu) = P J_{2n-1} cdots P J_0` of the per-ray class. `T = prod_j tau_j`. A
root `mu >= 0` is **certified** when `tr M(mu) = 2`; the zero cell is
`(0, 1/(2n))`.

### S1 - the `n = 1` closed form: the false coefficient and the false endpoint

**What r1 said (payload line 11 and proposal-r1 L193-197).** "whose second
coefficient equals `(tau_0^2+1)(tau_1^2+1)/T`", the trace running "from
`2+(T-1)^2/T` at `mu=0` to `-(tau_0+tau_1)^2/T` at `mu=1/2`", justified by
"the second coefficient equals `(tau_0^2+1)(tau_1^2+1)/T` because
`tau_0/tau_1 + tau_1/tau_0 = (tau_0^2+tau_1^2)/(tau_0 tau_1)` and
`tau_0^2 + tau_1^2 + 2 = (tau_0^2+1)(tau_1^2+1)/(tau_0 tau_1)`".

**What is true.** With `A = T + T^{-1}`, `B = tau_0/tau_1 + tau_1/tau_0` and
`T = tau_0 tau_1`, the display at payload lines 8-10 gives

```
tr M(mu) = A cos^2(pi mu) - B sin^2(pi mu),
D := (tau_0^2+1)(tau_1^2+1) = T^2 + tau_0^2 + tau_1^2 + 1.
```

The second coefficient is `B`, not `D/T`. The correct relation is the **summed**
identity

```
A + B = D/T,        equivalently        B = D/T - A.
```

Derivation, independently re-checked by sympy (V10a, V10b): expand
`D = tau_0^2 tau_1^2 + tau_0^2 + tau_1^2 + 1 = T^2 + tau_0^2 + tau_1^2 + 1`,
so `tau_0^2 + tau_1^2 = D - T^2 - 1` and

```
B = (tau_0^2 + tau_1^2)/T = (D - T^2 - 1)/T = D/T - (T + 1/T) = D/T - A.
```

The r1 derivation line `tau_0^2 + tau_1^2 + 2 = D/(tau_0 tau_1)` is false: at
`(tau_0, tau_1) = (3, 1)` the left side is `12` and the right side is `20/3`,
residual `16/3 = 5.333333` (check V10d). The r1 identification
`B = D/T` is false by exactly `-(T^2+1)/T` (check V10c, teeth).

**The endpoint.** `f(1/2) = -B`, and

```
-B = -(tau_0^2 + tau_1^2)/T = 2 - (tau_0 + tau_1)^2/T,
```

because `(tau_0+tau_1)^2 = tau_0^2 + tau_1^2 + 2T`, so
`2 - (tau_0+tau_1)^2/T = 2 - (tau_0^2+tau_1^2)/T - 2`. The r1 value
`-(tau_0+tau_1)^2/T` is therefore **off by exactly `+2`** (checks V11a-f,
W11b-c; numerically at `(3, 1/2)` the true value is `-37/6 = -6.166667`
against r1's `-49/6 = -8.166667`). The endpoint was also read off the matrix
itself, not only from the closed form (V11e), so the check does not inherit the
closed form's assumptions.

**The monotonicity chain.** `f(mu) = A - (A+B) sin^2(pi mu)`, so
`f'(mu) = -pi (A+B) sin(2 pi mu)`, which is negative on `(0, 1/2)` whenever
`A + B > 0`. And `A + B = D/T > 0` for positive `tau_0, tau_1`, because `D` has
all-positive coefficients `[1,1,1,1]` in `(tau_0^2, tau_1^2)` (checks V12a-c).
Together with `f(0) - 2 = (T-1)^2/T >= 0` (equality iff `T = 1`) and
`f(1/2) - 2 = -(tau_0+tau_1)^2/T < 0`, the value `2` lies strictly between the
endpoints whenever `T != 1`, giving exactly one root in `(0, 1/2)`; at `T = 1`
the unique root in `[0,1/2]` is the endpoint `mu = 0` and the open cell is
empty (V12d-f). Numerically strict decrease on `[0,1/2]` is confirmed on 40
random positive pairs (W11e).

**What survives.** Every statement of Theorem B that r1 made is unchanged: the
closed trace form, exactly one certified root in `[0,1/2]`, membership in the
open cell exactly when `T != 1`, and the closed root formula
`cos(pi mu_1) = (tau_0+tau_1)/sqrt((tau_0^2+1)(tau_1^2+1))`. Only the
*description* of the second coefficient and the *value* at `mu = 1/2` were
wrong. The dilation-member check V4c (`t_0/t_1 + t_1/t_0 = 2(1+d^2)/T` at
`tau = 1 +- d`, `T = 1-d^2`) is independently true and is unaffected.

**Notational collision, recorded.** proposal-r1 L197 uses `B` for the endpoint
value while the payload uses `B` for the `sin^2` coefficient. The r2 text
avoids the collision by writing `2-(tau_0+tau_1)^2/T` explicitly.

### S2 - the scenario clause at the apex

**What r1 said (payload line 6).** "... and the scenario in which the certified
roots carry no channel at the bottom of the spectrum because that trace falls
below `2` is not available to them."

**Why it is false.** The trace `tr M(0) = T + T^{-1}` satisfies
`tr M(0) - 2 = (T-1)^2/T`, which is `>= 0` for every `T > 0` but can be
**negative** for `T < 0`, i.e. for an odd number of negative `tau_j`. On
`n = 1` with `(tau_0, tau_1) = (-1, +1)` and `sigma = 0`: `T = -1`, so
`tr M(0) = -2 < 2`, `mu = 0` is **not** certified, and the bottom channel is
missing on data that lies on the `sigma_j = 0` sub-class (checks W10a, W10b).
There `tr M = -2cos(2 pi mu)`, the certified set is the tangential set
`mu = 1/2 + k`, and the open cell `(0, 1/2)` is empty (W10c, analytic deviation
`8.88e-16`).

**The correction (applied verbatim from the review).** The clause now carries
the positivity hypothesis explicitly and states the positive consequence:

```
... the trace at the apex is the single number T+T^{-1}; when every tau_j is
positive it cannot fall below 2, and the zero channel is certified exactly
when T=1, so the bottom channel can still be missing on this sub-class
whenever T != 1, as the uniform counterexample below instantiates.
```

Every clause is implied by Theorem A plus the certified-root definition
(`tr M(0) = 2 <=> (T-1)^2/T = 0 <=> T = 1`, for any `T != 0`; V10f, W10e over
117 mixed-sign sets, worst `4.263e-14`). The teeth are W10d: on 80 positive-`tau`
sets the worst violation of `tr M(0) >= 2` is `0.000e+00`, so positivity is
exactly the hypothesis needed, and W10f: `mu = 0` is certified on `T = 1` data
and not on a 2% perturbation.

### S3 - the qualified biconditional and the `eta = 0` exception

**What r1 said (payload lines 18 and 22).** "so the certified roots solve
`cosh eta cos(pi mu) = cos(pi k/n)`" and "The zero cell `(0,1/(2n))` is occupied
exactly when `cosh eta cos(pi/(2n)) < 1`", both unqualified.

**Why the qualification is needed.** At `eta = 0` the uniform family has
`tau_j = 1`, `T = 1`, and

```
tr M(mu) - 2 = 2 cos(2 n pi mu) - 2 = -4 sin^2(n pi mu) <= 0,
```

with **double** roots exactly at `mu = k/n`. So the certified set at `eta = 0`
is the free lattice `mu in (1/n) Z` - the appH L2423 record - and the open cell
`(0, 1/(2n))` is **empty**, because `k/n - 1/(2n) = (2k-1)/(2n) > 0` for every
`k >= 1` (V13d, V13e). But the unqualified condition
`cosh(0) cos(pi/(2n)) < 1` is **true** for every `n >= 2` (V13f, W8c: teeth),
so r1's biconditional would predict an occupied cell where the cell is empty.
The `eta != 0` hypothesis is what makes the equivalence true: for `eta != 0`
the roots are simple, `mu_1` is given by `cos(pi mu_1) = 1/cosh eta` (V13a-c:
`sech eta > c <=> cosh eta * c < 1` for `c > 0`, and `arccos` strictly
decreasing), and `mu_1 < 1/(2n) <=> cosh eta cos(pi/(2n)) < 1`.

**The correction (applied, with one strengthening).** Line 18 gains
`so for eta != 0 the certified roots solve ...`. Line 22 becomes

```
For eta != 0 the zero cell (0,1/(2n)) is occupied exactly when
cosh eta cos(pi/(2n)) < 1, while at eta = 0 the certified set is the free
lattice mu in (1/n) Z recorded above and the open cell is empty, as the
recorded datum below instantiates; so for every n >= 2 ...
```

The review's snippet writes "the free lattice recorded above" anaphorically;
r2 states it explicitly as `\(\mu\in\tfrac1n\mathbb{Z}\)`, copying the appH
L2423 record's own notation. Reason: the insertion point is line 2503 and the
record sits at line 2423, so "above" is true, but the explicit form leaves no
undefined referent for a reader who jumps to the new paragraph.
`\mathbb` occurs 505 times in appH, so the macro is in normal use there. The
trailing "so for every `n >= 2`" clause is unchanged and remains true: on
`{|eta| > eta*(n)}` the qualification is automatic since `eta*(n) > 0`.

**Verification against a root scan, not against the condition itself.** W9
scans for the smallest positive root by sign change on a 40-point `eta != 0`
grid that includes `eta = 1e-4`, `1e-3`, `1e-2`, and compares the scanned root
against `cos(pi mu_1) = 1/cosh eta` (worst `3.794e-14`) and the occupancy
biconditional against the scanned position (0 mismatches over `n in {2,3,4,8}`
times the grid). W9c adds a two-sided test at the threshold
`eta*(n) +- 1e-6` for `n = 2,3,4,8`: the biconditional holds strictly below and
above, and at `eta*` the scanned `mu_1` equals `1/(2n)` so the **open** cell is
empty.

**The threshold series, re-checked.** `arccosh(sec a) = a + a^3/6 + a^5/24 +
61 a^7/5040 + O(a^8)` (V13g). With `a = pi m/2`, `m = 1/n`:
`eta*(n) = pi/(2n) + pi^3/(48n^3) + pi^5/(768n^5) + O(n^-7)` (V13h). The
exponent that converts `eta*` into `T*` is `2 n eta* - pi`, and the factor
`2n = 2/m` is essential (V13h2 was added specifically to pin it, after I
dropped it in a first draft of the script):

```
2 n eta*(n) - pi = pi^3 m^2/24 + pi^5 m^4/384 + O(m^6),
T*(n)/e^pi = 1 + pi^3/(24 n^2) + (pi^5/384 + pi^6/1152) m^4 + O(m^6).
```

So the payload's `O(n^-4)` is correct and sharp (V13i, V13j; sympy prints the
`m^4` coefficient as `pi^5(3+pi)/1152`).

### Finding 4 - the closer's scope sentence

**What r1 said (payload line 24).** "These statements are for the flat cone of
angle `2 pi n`, the scalar transmission data with the recorded gluings, and the
monodromy of the per-ray class."

**The defect.** "the scalar transmission data" is broader than the class the
paragraph actually covers: Theorem D places only the **vanishing-jump**
recorded data (`sigma_j = 0`), and the whole paragraph is about the
`sigma = 0` sub-class. As written the sentence invites a reader to take the
statements as covering scalar data with non-vanishing jumps.

**The correction (adopted).** "the scalar **vanishing-jump** transmission data
**together with** the recorded gluings". The review offered this wording; r2
adopts it. Reason recorded under "Decisions Taken".

### Derivation route (unchanged from r1, restated because r2 corrects it)

- **Theorem A.** On `sigma = 0`, `P(0)` is the shear with entries `1, ell, 0, 1`
  and each `J_j = diag(tau_j, tau_j^{-1})`, so `M(0)` is a product of upper
  triangular matrices and is upper triangular with diagonal `(T, T^{-1})`;
  hence `tr M(0) = T + T^{-1}`, independent of `sigma` and of ray order.
- **Theorem B.** Two rays, `M(mu) = P(mu) J_1 P(mu) J_0`; expanding with
  `c = cos(pi mu)`, `s = sin(pi mu)/mu` and `ell = pi` gives the closed form
  above, and `A + B = D/T` plus the endpoint values give both directions of the
  zero-cell criterion on the positive sub-class at `n = 1`.
- **Theorem C.** `SL(2)` power identity `tr(A^m) = 2 T_m(tr A / 2)` applied to
  the `2n`-fold product (the monodromy runs over `2n` rays, not `n`), giving
  `tr M(mu) = 2 T_{2n}(cosh eta cos(pi mu))` on uniform vanishing-jump data;
  the certified roots solve `cosh eta cos(pi mu) = cos(pi k/n)`, the smallest
  positive one satisfies `cos(pi mu_1) = 1/cosh eta` independently of `n`, and
  the cell shrinks like `1/(2n)` while `mu_1` does not.
- **Theorem D.** Both recorded gluings have `sigma = 0` and `T = 1` (scalar:
  `tau_j = 1`, appH L2296; connection sector: `(tau, sigma) = (lambda, 0)` with
  `lambda in {-1,+1,+1,+1}` and `2n` even, appH L2349-2355), so on every
  recorded datum `tr M(0) = 2`, `M(0)` is a non-trivial shear, the root at the
  bottom of the spectrum is `mu = 0` with `d = 1`, the open zero cell is empty,
  and the uniform-cone channel that the per-ray obstruction identifies as
  missing is present. This is a **derived placement within the flat-cone scalar
  monodromy model, conditional on the two manuscript records**; it is not a
  derivation of NAMCG data beyond those records.

### What r2 adds beyond the review's findings

- The `eta = 0` tangency analysis (above), which converts a vacuous r1 check
  into a non-vacuous one and is the rigorous content behind S3's exception.
- The overfull-scan positive control, which makes the right-margin claim in the
  certificate a measurement.
- G3b in the generator: nine REQUIRED needles and four FORBIDDEN needles that
  tie the generator to the corrected text, so a future edit cannot silently
  restore an r1 falsehood.

## Claim classification

| claim | class |
|---|---|
| `tr M(0) = T + T^{-1}` on `sigma = 0`, independent of `sigma` and of ray order | established (derived; Theorem A) |
| `tr M(0) - 2 = (T-1)^2/T`; hence `>= 2` for all `tau_j > 0`, `= 2` iff `T = 1`, and `< 2` for some `T < 0` | established (algebraic identity; V10f, W10a, W10d, W10e) |
| the `n = 1` closed form `tr M(mu) = A cos^2 - B sin^2` | established (direct expansion; V1, V4) |
| `A + B = D/T` and `D = T^2 + tau_0^2 + tau_1^2 + 1` | established (V10a, V10b, W11a) |
| `f(1/2) = -(tau_0^2+tau_1^2)/T = 2 - (tau_0+tau_1)^2/T` | established (V11a-c, V11e, W11b) |
| strict decrease of `tr M` on `[0,1/2]` for positive `tau_0, tau_1` | established (V12a-c, W11e) |
| exactly one certified root in `[0,1/2]`; in the open cell exactly when `T != 1` | established at `n = 1` on the positive sub-class (Theorem B; r1 V3, V4) |
| `tr M(mu) = 2 T_{2n}(cosh eta cos(pi mu))` on uniform vanishing-jump data | established (`SL(2)` power identity; r1 V7, corrected for the `2n` ray count) |
| for `eta != 0`: certified roots solve `cosh eta cos(pi mu) = cos(pi k/n)`; `cos(pi mu_1) = 1/cosh eta`; occupancy `<=> cosh eta cos(pi/(2n)) < 1` | established for `eta != 0` (V13a, V9a-c) |
| at `eta = 0` the certified set is exactly the free lattice `(1/n)Z` and the open cell is empty | established (V13d, V13e, W8a, W8b) |
| `eta*(n) = pi/(2n) + pi^3/(48n^3) + pi^5/(768n^5) + O(n^-7)`; `T*(n)/e^pi = 1 + pi^3/(24n^2) + O(n^-4)` | established as asymptotic series (V13g-j) |
| the general zero-cell biconditional is FALSE; the counterexample class is constant-`tau` uniform vanishing-jump data with `cosh eta cos(pi/(2n)) >= 1`, `eta != 0`, `n >= 2` | established (Theorem C, r1 W3b; unchanged in r2) |
| placement of the two recorded gluings: `T = 1`, `tr M(0) = 2`, non-trivial shear, `mu = 0` with `d = 1`, open cell empty, uniform-cone zero channel present | **conditional** on the two manuscript records (appH L2296; L2349-2355), which the review re-read and verified; a derived placement within the flat-cone scalar monodromy model, not a derivation of NAMCG data beyond those records |
| the seven-family agreement is a measurement on a class and not a criterion | established as a statement about the class (r1 V9, W6) |
| Problem B's missing step (fixed-volume tensor-block stationarity) | **unresolved**; untouched by this package |
| finite `C_ray` on generic certified data (avenue (i)) | **unresolved**; unaddressed, and the closer says the heat-trace constant is evaluated on no counterexample data set |
| the apex resolvent identification | **unresolved**; gated on item 237 |

## Proposed changes

One file changes: `chapters/appH-microscopic-proofs.tex`, by a single pure
insertion. No existing sentence, equation or label is removed, replaced or
reworded. No `bib/` entry is added (the package cites no new literature).

### The insertion

**Anchor** (quoted boundary, verified unique by live search this round):

```
\paragraph{Which first law is established (conditional; not closure).}
```

- occurrences in `chapters/appH-microscopic-proofs.tex`: **1**
- byte offset **359972**, line **2503**, preceded by a blank line
  (`pre[i-4:i] == CRLF*2`, asserted by generator guard G5)
- the payload contains the anchor **0** times (asserted by G5 and by
  `cert243_r2.py`)

**Splice:** `post = pre[:i] + pay + pre[i:]`, a pure insertion. Accounting
recomputed live by two independent routes that agree byte for byte: generator
guard G5 (slicing arithmetic) and `cert243_r2.py` (which rebuilds `post` from
the current appH and prints the same hash).

**What is kept.** Everything before and after the insertion point is
byte-identical to the current appH. The payload introduces no new label
(generator `GuardConfig(allow_new_labels=False)`), adds no citation, and its
closer is the single scoped status sentence already present in r1.

### The five corrected lines (canonical payload, 1-based)

Line 6 (S2), 483 B:

```latex
which, when every \(\tau_j\) is positive, is at least \(2\), with equality exactly when \(T=1\). The identity involves no \(\sigma_j\) and no ray ordering, so on this sub-class the trace at the apex is the single number \(T+T^{-1}\); when every \(\tau_j\) is positive it cannot fall below \(2\), and the zero channel is certified exactly when \(T=1\), so the bottom channel can still be missing on this sub-class whenever \(T\neq1\), as the uniform counterexample below instantiates.
```

Line 11 (S1), 440 B:

```latex
whose \(\sin^2(\pi\mu)\) coefficient is negative for positive \(\tau_0,\tau_1\), so the trace decreases strictly on \([0,1/2]\), from \(2+(T-1)^2/T\) at \(\mu=0\) to \(2-(\tau_0+\tau_1)^2/T\) at \(\mu=1/2\); the two coefficients \(T+T^{-1}\) and \(\tau_0/\tau_1+\tau_1/\tau_0\) sum to \((\tau_0^2+1)(\tau_1^2+1)/T\). There is exactly one certified root in \([0,1/2]\); it lies in the open zero cell exactly when \(T\neq1\), and it satisfies
```

Line 18 (S3a), 366 B:

```latex
The criterion does not extend beyond \(n=1\), even within that sub-class. For uniform data \(\tau_j=e^{\eta}\), \(\sigma_j=0\), the trace is \(2T_{2n}(\cosh\eta\,\cos(\pi\mu))\) with \(T_{2n}\) the Chebyshev polynomial of the first kind, so for \(\eta\neq0\) the certified roots solve \(\cosh\eta\,\cos(\pi\mu)=\cos(\pi k/n)\) and the smallest positive one satisfies
```

Line 22 (S3b), 1098 B in full; the quoted fragment is its 477-byte prefix and only
the second sentence changed. The 621-byte remainder (verified: it is exactly the
tail of r1 line 22) is byte-identical to r1, and the line delta is +190 B:

```latex
independently of \(n\), while \(T=e^{2n\eta}\) differs from \(1\) for every \(\eta\neq0\). For \(\eta\neq0\) the zero cell \((0,1/(2n))\) is occupied exactly when \(\cosh\eta\,\cos(\pi/(2n))<1\), while at \(\eta=0\) the certified set is the free lattice \(\mu\in\tfrac1n\mathbb{Z}\) recorded above and the open cell is empty, as the recorded datum below instantiates; so for every \(n\ge2\) an open interval of \(\eta\) has \(\operatorname{tr}M(0)>2\) with the zero cell empty.
```

Line 24 (Finding 4), 561 B:

```latex
These statements are for the flat cone of angle \(2\pi n\), the scalar vanishing-jump transmission data together with the recorded gluings, and the monodromy of the per-ray class. They prove the apex trace identity, the complete \(n=1\) solution, the counterexample interval and the position of the recorded transmission data; they compute no area response, they evaluate the heat-trace constant on no counterexample data set, they supply no clause of the stationarity or of the map, and they add no closure to the missing step of Problem~B, which remains open.
```

The other 19 lines of the payload are byte-identical to `payload_243_r1.tex`
(asserted by `mk243_r2_payload.py`, which applies five exact-substring
replacements each verified to occur exactly once in the whole source, and
asserts the line count is unchanged).

### Right-margin discipline

Every inline math body in the five corrected lines is at most 26 bytes
(`\tau_0/\tau_1+\tau_1/\tau_0`, `(\tau_0^2+1)(\tau_1^2+1)/T`,
`\mu\in\tfrac1n\mathbb{Z}`), against the kit's 90-byte `max_inline` guard, and
the generator's `long-inline` guard passed. The review flagged the `\frac` form
of the summed identity as borderline; r2 uses the slash form, so no display was
needed. The certificate's overfull scan on the real splice reports
`total 0, > 2.0pt 0, max 0.000pt`, and `--ctrl` proves that scan fires
(`max 1469.141pt`).

### Stale passages elsewhere (recorded, not edited)

`proposal-r1.md` is a superseded round document; per the round convention it is
**not** overwritten. The following passages of it are false or unqualified and
are corrected by this file:

- `proposal-r1.md` L193-195: "the second coefficient equals
  `(tau_0^2 + 1)(tau_1^2 + 1)/T` because ... `tau_0^2 + tau_1^2 + 2 =
  (tau_0^2+1)(tau_1^2+1)/(tau_0 tau_1)`". False. Corrected in section S1 above:
  the second coefficient is `B = tau_0/tau_1 + tau_1/tau_0`, and the true
  relation is `A + B = D/T`. The first half of the justification
  (`tau_0/tau_1 + tau_1/tau_0 = (tau_0^2+tau_1^2)/(tau_0 tau_1)`) is true and
  stands.
- `proposal-r1.md` L197: "`B = -(tau_0+tau_1)^2/T` at `mu = 1/2`". Off by
  exactly `+2`; the true endpoint is `-(tau_0^2+tau_1^2)/T =
  2-(tau_0+tau_1)^2/T`. The surrounding claim "`A > 0 > B` for `T != 1`, so it
  decreases strictly and has exactly one root in `[0,1/2]`" survives with the
  corrected endpoint, since the corrected endpoint is also negative.
- `proposal-r1.md` L33: "The cell `(0,1/(2n))` is occupied exactly when
  `cosh eta cos(pi/(2n)) < 1`". Unqualified; needs `eta != 0` (section S3).
- `proposal-r1.md` L455-473: the verbatim r1 payload block. Superseded by
  `payload_243_r2_canonical.tex`.

No manuscript passage outside the insertion point is stale: the r1 payload was
never integrated, so no `chapters/` text carries the false statements.

## Verification scripts and reproduction pack

All scripts live in this folder and are pinned below. Every script in the pack
was re-run this round with its output captured to a `.txt` file beside it, so
no number in this proposal is hand-transcribed.

| script | what it checks | result |
|---|---|---|
| `mk243_r2_payload.py` | builds `payload_243_r2.tex` from the pinned r1 authored payload by five exact-substring replacements; asserts each needle occurs exactly once, the line count is unchanged, the output is LF-only and pure ASCII, and every r1 false string is absent | 5 replacements applied; 8 controls FIRED; wrote 5,105 B |
| `gen243_r2.py` | canonicalises the payload and runs G1 byte invariants, G2 kit guards, G3 six inherited project guards, **G3b nine REQUIRED + four FORBIDDEN r2 guards**, G4 backslash-escape survival, G5 splice accounting against the live appH | `payload guards: CLEAN`; **41 CTRL-FIRED** (22 kit + 6 project + 13 r2); G4 154 command tokens over 33 distinct, deltas `{}`; G5 POST recomputed |
| `cert243_r2.py` | out-of-repo compile certificate: pdflatex, bibtex, pdflatex, pdflatex on the spliced appH; undefined/multiply-defined scans; Overfull > 2pt scan; six PDF-text probes; throwaway-repo `git diff --check` with a trailing-space control | **CERT PASS**, 0/0/0 refs, 0 overfull, 6/6 probes, 585 pages |
| `cert243_r2.py --ctrl` | positive control for the overfull scan: a 300-character unbreakable inline-math run spliced ahead of the payload | `total 1, > 2.0pt 1, max 1469.141pt`, `CERT FAIL`, **CTRL-overfull-scan: FIRED** |
| `build243_r2_verify.py` | assembles `verify243_r2_symbolic.py` and `verify243_r2.py` from the pinned r1 scripts plus the two r2 fragments; asserts every marker occurs exactly once and that the inherited r1 text survives verbatim | **BUILD PASS**, 5/5 controls FIRED |
| `verify243_r2_symbolic.py` | 41 inherited r1 checks (V1-V9) + 29 new (V10-V13, V13h2) | **70 PASS, 0 FAIL** |
| `verify243_r2.py` | 15 inherited r1 checks (W1-W7, with W4's body replaced) + 17 new (W8-W11) | **32 PASS, 0 FAIL** |

### Reproduction pack

Exact re-run commands (interpreter `-I`, run from this folder; every one is
wall-clock capped, per the 2026-12-04 directive):

```
python -I mk243_r2_payload.py            # expect: 5 "OK" lines, 8 controls FIRED,
                                         #   WROTE payload_243_r2.tex 5105 B
python -I gen243_r2.py                   # expect: payload guards: CLEAN; 41 CTRL-FIRED;
                                         #   G3b 9 REQUIRED + 4 FORBIDDEN;
                                         #   POST sha1 364b0faf9b23d14f388f11ed2260f54c6f015d30
                                         #   1384625 B CRLF=7070 (anchor -> line 2528)
python -I build243_r2_verify.py          # expect: BUILD PASS, 5 controls FIRED,
                                         #   verify243_r2_symbolic.py 18626 B sha1 1e8f8cda...
                                         #   verify243_r2.py 22859 B sha1 ed40a9d8...
python -I verify243_r2_symbolic.py       # expect: SUMMARY: 70 PASS, 0 FAIL
python -I verify243_r2.py                # expect: SUMMARY: 32 PASS, 0 FAIL
python -I cert243_r2.py                  # expect: CERT PASS, 6/6 probes, 0 overfull,
                                         #   585 pages, POST 364b0faf... 1384625 B
python -I cert243_r2.py --ctrl           # expect: CTRL-overfull-scan: FIRED, CERT FAIL
```

Invariant outputs the gatekeeper can check mechanically before re-deriving:

- `A + B - D/T` simplifies to `0` (V10a); `D - (T^2 + tau_0^2 + tau_1^2 + 1)`
  simplifies to `0` (V10b).
- The r1 falsehoods have **non-zero** residuals: `B - D/T = -tau_0 tau_1 -
  1/(tau_0 tau_1)`, `=-2.166667` at `(3, 1/2)` (V10c); the r1 derivation line
  has residual `5.333333` at `(3,1)` (V10d). A pack in which these come out
  zero is broken, not green.
- `tr M(1/2) - [-(tau_0+tau_1)^2/T] = 2` identically (V11d), and numerically
  `-6.166667` against r1's `-8.166667` at `(3, 1/2)` (V11f).
- `arccos(sech 0) = 0`, not a positive root (V13c) - the teeth for the
  `eta != 0` qualification.
- `cosh(0) cos(pi/(2n)) < 1` **holds** for `n >= 2` (V13f, W8c) - the teeth
  showing the unqualified biconditional would mispredict.
- At `eta = 0` the certified count on a lattice-resolving grid equals the
  lattice count for `n = 1..8`, and the open cell is empty (W8a, W8b).
- On a 40-point `eta != 0` grid the scanned smallest root matches
  `cos(pi mu_1) = 1/cosh eta` to worst `3.794e-14`, with 0 occupancy
  mismatches (W9a, W9b), and the two-sided threshold test at
  `eta*(n) +- 1e-6` passes for `n = 2,3,4,8` (W9c).
- `tr M(0) = -2` for `(tau_0, tau_1) = (-1, +1)`, `sigma = 0` (W10a), with
  `mu = 0` not certified (W10b) - the teeth for S2.
- The generator's G5 POST prediction and the certificate's independently
  rebuilt POST agree: both `364b0faf9b23d14f388f11ed2260f54c6f015d30`,
  1,384,625 B, 7,070 CRLF.
- The kit's own `selftest` is not re-run here; `cert243_r2.py` exercises the
  kit's trailing-space control live (`rc=2 -> FIRED`).

## Integration plan

For the integrator only; nothing here is executed by the researcher.

1. Confirm `chapters/appH-microscopic-proofs.tex` still hashes to
   `f0d6b98e7e0618f5b42179f0f29d88ea112405c5` / 1,379,493 B / 7,045 CRLF. If
   it has moved, **do not splice**: re-run `gen243_r2.py`, which recomputes the
   anchor offset, line and POST prediction from the live file, and re-run
   `cert243_r2.py`.
2. Splice `payload_243_r2_canonical.tex` (5,132 B, sha1
   `f07959ceb918280d0ec37389f88b50d1595a790a`) immediately **before** the
   unique anchor `\paragraph{Which first law is established (conditional; not
   closure).}` at line 2503 / byte offset 359972, preserving CRLF and the
   preceding blank line. Pure insertion; expected POST sha1
   `364b0faf9b23d14f388f11ed2260f54c6f015d30`, 1,384,625 B, 7,070 CRLF, anchor
   moved to line 2528.
3. No label is added, no citation is added, no status/priority/completion
   label is touched. The payload's closer is the single scoped status sentence.
4. Run `python scripts/build_check.py` and confirm no Overfull \hbox above 2pt
   and no undefined or multiply-defined reference.
5. The standing full scan due at this integration (global integration ordinal
   158 per the dispatch) is a gatekeeper/integrator obligation and is not
   forced or rolled back by anything in this package.

## Artifact pins

### Live pins (r2, recomputed this round)

| artifact | bytes | sha1 | EOL |
|---|---|---|---|
| `chapters/appH-microscopic-proofs.tex` (PRE, unchanged) | 1,379,493 | `f0d6b98e7e0618f5b42179f0f29d88ea112405c5` | 7,045 CRLF |
| `chapters/ch17-agenda.tex` (unchanged) | 39,763 | `76e2d8bfbb938631eae3295fa3caef30097e6e34` | - |
| `payload_243_r2.tex` (authored) | 5,105 | `69aa9276bd4759dbb2723808ca900cfe617af829` | LF only (23 LF), no trailing newline |
| `payload_243_r2_canonical.tex` | 5,132 | `f07959ceb918280d0ec37389f88b50d1595a790a` | 25 CRLF |
| **POST prediction** | **1,384,625** | **`364b0faf9b23d14f388f11ed2260f54c6f015d30`** | **7,070 CRLF** |
| anchor | offset 359972, line 2503 -> 2528 | unique, preceded by a blank line | - |
| `mk243_r2_payload.py` | 6,452 | `10a01d1e6aef21a1d1a02dc5391760f5bcdeec73` | LF |
| `gen243_r2.py` | 10,897 | `e1cd95f1417bc329a3a385a467e9a55b512448e1` | LF |
| `cert243_r2.py` | 4,777 | `dc26d84399ee6c2750e0469c818c8554500989db` | LF |
| `build243_r2_verify.py` | 8,372 | `34f82d2ddc1fc8d3128965ba35a50439dd972e7e` | LF |
| `frag243_r2_symbolic.py` | 8,648 | `f538899491fd152ce7fc25fa34d91525b9532efb` | LF |
| `frag243_r2_numeric.py` | 14,123 | `eae0d7d1a3b723e8c68f26b73eec010614e162e9` | LF |
| `verify243_r2_symbolic.py` | 18,626 | `1e8f8cdaa6edbf595fbbaeb8fbe60d8bd1d2db91` | LF |
| `verify243_r2.py` | 22,859 | `ed40a9d888a13b34ec901e1830c94817c6a9685b` | LF |
| `mk243_r2_payload_output.txt` | 818 | `f89b8e41414ff65105cd6f297d153a1929e5aa3c` | - |
| `gen243_r2_output.txt` | 2,635 | `2773541d3e29a938538cba7a6612dc3ff6959f4a` | - |
| `build243_r2_verify_output.txt` | 1,319 | `e3f8bb93a5aab28c45ee995302b6b414a7f753bf` | - |
| `verify243_r2_symbolic_output.txt` | 9,261 | `eb6c114f3bfe39efee3b564b03b8c391f2e712e0` | - |
| `verify243_r2_output.txt` | 11,663 | `08036456cae26f353b976d3caa36cf79bab549c4` | - |
| `cert243_r2_output.txt` | 1,314 | `974282f74a5a2d8e1b2c36ebd54c8910b02f5203` | - |
| `cert243_r2_ctrl_output.txt` | 1,169 | `f3e4c1ceb5c203d583b0c70f92f4e9b0887531d8` | - |
| `JOURNAL.md` | 17,377 | `01e92caf7f87ad885d5851bbc588538d8dad3877` | LF |

### Superseded pins (audit trail, both hashes kept)

| artifact | round | bytes | sha1 | status |
|---|---|---|---|---|
| `payload_243_r1.tex` | r1 | 4,652 | `bc4fad8e91af744373a20413b6c5c244bb1e12ed` | superseded by `payload_243_r2.tex` |
| `payload_243_r1_canonical.tex` | r1 | 4,679 | `4722aaf70fefdab8fa213cf14bb4f9a97e550144` | superseded by `payload_243_r2_canonical.tex` |
| POST (r1 splice) | r1 | 1,384,172 | `1255742bbe74b80060ca8d8cc39ca50d09973d47` | superseded by `364b0faf...` |
| `gen243_r1.py` | r1 | 8,116 | `c0f0f65760163983d2c58d1d04d63d8866e71912` | **still on disk, untouched**; r1 pins remain valid |
| `cert243_r1.py` | r1 | 2,873 | `ca6b2372ede188ec771443a46f58f407302aac96` | **still on disk, untouched**; r1 pins remain valid |
| `verify243_r1_symbolic.py` | r1 | 10,042 | `64aecb80891f811e6dabc405f085fe9098700e1a` | **still valid**: build input, inherited verbatim |
| `verify243_r1.py` | r1 | 10,244 | `ddd74574f255d14e9c81a7bf9fb292c87b5bcb7b` | **still valid**: build input, inherited verbatim except W4's body |
| `payload_243_r2.tex` (intermediate) | r2, pre-revert | 5,107 | `1eb5ea31eddd97f91122c165a5bbae2ccccfe7e8` | superseded within r2 by the one-word S2 revert ("this" -> "it") |
| `payload_243_r2_canonical.tex` (intermediate) | r2, pre-revert | 5,134 | `6a7d3f644ef788aae071d16b5d3020b9a54df74c` | superseded within r2 |
| POST (intermediate) | r2, pre-revert | 1,384,627 | `4c40f719d82b61acc0362b32db7076b8d27470ff` | superseded within r2 |

The r1 certificate reported `Overfull hbox: total 0` with no control, so the
r1 "0 overfull" line is retained above only as a historical record; r2's is a
measurement because `--ctrl` exists.

## Decisions Taken

All decisions below favour the NAMCG infrared / full-GR derivation route: they
keep the proved class honest, keep the counterexample visible, and avoid
anything that could be read as closure. No `RESEARCHER-DECISION` flag was left
open in `review-r1.md` (`FLAGS: none`), so these are routine choices recorded
for the gatekeeper rather than deferred questions.

- **D1 - the S1 summed identity is kept inline in slash form.** The review
  offered the identity as optional and flagged its `\frac` form as borderline
  against the 90-byte inline guard. r2 writes
  `\(T+T^{-1}\)` and `\(\tau_0/\tau_1+\tau_1/\tau_0\)` (9 and 26 bytes) and
  `\((\tau_0^2+1)(\tau_1^2+1)/T\)` (26 bytes). *Rejected:* a display equation
  (the identity is a side remark, not a load-bearing result, and a display adds
  a line to a minimal insertion); *rejected:* dropping the identity (it is the
  true content the false r1 line was reaching for, and keeping it blocks a
  future reader from re-introducing `B = D/T`). The certificate's overfull scan
  confirms no display was needed.
- **D2 - S2 applied verbatim from the review's snippet**, including the
  repetition of the positivity qualifier in a line that already carries it.
  *Rejected:* de-duplicating, because the gatekeeper should diff a clean
  application of the reviewed text in a confirmation round, and because the two
  instances do different work: the first bounds the displayed trace, the second
  attaches the hypothesis to the channel-certification consequence that carries
  the correction. A one-word deviation ("this" instead of the review's "it") was
  made in the first r2 draft and reverted; the payload, generator, both
  certificates and all affected pins were re-run afterwards.
- **D3 - S3b states the free lattice explicitly** as
  `\(\mu\in\tfrac1n\mathbb{Z}\)`, copying the appH L2423 record's notation,
  instead of the review's anaphoric "the free lattice recorded above".
  *Rejected:* the anaphoric form - true, but the insertion point is line 2503
  and the record is at line 2423, so a reader who jumps to the new paragraph has
  an undefined referent. Cost: +47 bytes on line 22. `\mathbb` occurs 505 times
  in appH, so no new macro dependency is introduced.
- **D4 - the Finding 4 wording is adopted** ("the scalar vanishing-jump
  transmission data together with the recorded gluings"). *Rejected:* declining,
  because the r1 wording is genuinely broader than the proved class (Theorem D
  places only `sigma_j = 0` data) and would invite over-reading; *rejected:* a
  longer rewrite, under the minimal-insertion rule.
- **D5 - the r1 verify scripts are not edited in place.** `build243_r2_verify.py`
  assembles supersets from the pinned r1 scripts plus two fragments, asserting
  every marker is unique and that the inherited text survives verbatim.
  *Rejected:* in-place edits, which would invalidate the two r1 pins and destroy
  the audit trail; *rejected:* separate standalone r2 scripts, which would
  duplicate 20 KB of inherited checks and let the two copies drift.
- **D6 - W4's body is replaced, not deleted and not left alone.** The r1
  evidence was vacuous (a sign-change scan cannot see a tangential double root),
  but the recorded datum and its conclusion are correct. *Rejected:* deleting
  the check (loses the record); *rejected:* a local-minimum tangency detector
  (abandoned after it returned one interior candidate for `n=4` where two were
  expected and one of four lattice roots for `n=1`; heuristic where the
  replacement is rigorous).
- **D7 - the naive sign-change count in W4 is informational, not asserted.**
  Floating-point noise flips the sign of a tangential double root and produced
  one spurious root at `mu = 0.75` for `n = 4`. *Rejected:* tightening
  tolerances, which does not cure a structural blindness. The rigorous statement
  is the analytic identity `tr M - 2 <= 0` with equality exactly on the lattice,
  which is what W4 and W8 now assert. This strengthens the vacuity record.
- **D8 - no new payload claim beyond the corrections.** In particular r2 does
  not add "`T + T^{-1} >= 2` exactly when `T > 0`" as a stated theorem, even
  though W10d/W10e verify it numerically. *Rejected:* adding it, because it is
  outside the reviewed scope and no finding requires it; the positivity
  qualifier already in S2 carries the needed content.
- **D9 - W9's scan window is fixed at `hi = 0.55` unconditionally.** *Rejected:*
  an eta-dependent window `1/(2n) + 0.05`, which ends below the first root once
  eta is large (`mu_1 -> 1/2`) and produced 15 spurious "NO ROOT" rows.
- **D10 - constraints honoured.** No new physics, no new assumption; no
  status/priority/completion label touched; no manuscript file edited by the
  researcher; the sibling edge
  `B.nonblock-h2-zero-cell-criterion-proof` not bundled; `frontier.yaml`,
  `reports/ledger.md` and `MILESTONE.md` not touched (review findings 6-7 are
  record-level and carry no payload action); every computation run under a hard
  wall-clock cap.

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger applies. No critical-path step is derived
from the matrix theory: Problem B's missing step (fixed-volume tensor-block
stationarity) is untouched, and the package's own closer states that it supplies
no clause of the stationarity condition and adds no closure to that missing
step. `review-r1.md` assessed `MILESTONE: none`, and r2 changes no mathematical
content - it corrects two false statements, qualifies two unqualified ones,
widens the wording of a scope sentence, and strengthens the evidence for one
existing claim. Nothing here is a candidate breakthrough.

## Status-label recommendation

**No label change is proposed, and none is warranted.**

Re-derived from the current sources: `ch17-agenda.tex` L650-669 gives the
critical-path dependency order D1, C, F, N, B, G; L671-676 states that A and E
are not placed in that sequence because each removes a premise
(`Assumption~\ref{ass:dictionary}`, `Assumption~\ref{ass:lorentzian}`) that
several items use, and that a derivation of B or F still invoking
`Assumption~\ref{ass:dictionary}` is DERIVED only after Problem A is. CLAUDE.md
hard rule 1 states the current full-GR / matrix-derived scope requires A, B, C,
D1, E, F, G-derived and N, with H, I and J optional within their stated scopes.
The problem-ledger appendix entry for Problem B (appH L2203-2205) agrees:
`Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.`

Affected labels: **none**. Problem B is unaffected by this package, which derives
no clause of its missing step. The `OPEN: 0/3` in the r1 verdict line counts
three unresolved MAJOR *findings*, all addressed in r2; it is not a
problem-status count and must not be read as one.

## Author decision needed

**None.** No structural change to the NAMCG core is proposed; no definition,
assumption or scope statement is altered; no critical-path dependency is made
optional. There is no `STRUCTURAL - author only` item in this package.

## Remaining open step

To close Problem B's **original** target - derive the fixed-volume
tensor-block stationarity from the microscopic action, not only for conformal
variations (`ch17-agenda.tex` L664-665) - one still needs, in order:

1. the stationarity condition itself for the tensor block at fixed volume, from
   the microscopic action. **Unresolved and untouched by this package.**
2. for any B derivation that invokes `Assumption~\ref{ass:dictionary}`, Problem
   A first (`ch17-agenda.tex` L674-676); A is author-parked.
3. the apex resolvent identification, gated on item 237.

Within this package's own bounded scope, the open avenues the r1 review ranked
are unchanged, and r2 transfers to them as follows:

- **Avenue (1) branch 2** (what spectral input replaces the missing channel on
  per-ray data where the cell is empty): Theorem D's placement is unchanged, and
  r2's `eta = 0` tangency analysis adds one fact to it - on the recorded datum
  the certified set is exactly the free lattice and every root there is
  tangential, so any scan-based argument about that datum must be analytic, not
  numerical. This is a method constraint on branch 2, not progress on it.
- **Avenue (2)** (one-direction criteria on wider classes; converting the
  seven-family measurement into a sub-lemma): r2 does not advance it. The
  general biconditional remains FALSE, and r2 sharpens *why* the `eta = 0`
  boundary fails, which is the place a surviving class hypothesis would have to
  exclude or handle.
- **Avenue (i)** (finite `C_ray` on generic certified data): unaddressed. The
  `eta > eta*(n)` counterexample family is an untested data set for it, but
  measuring `C_ray` there is a statistic extension and is lower priority under
  the derivation-first directive. r2's threshold expansion (V13g-j) supplies the
  exact `eta*(n)` and `T*(n)` values such a measurement would need, which is the
  only transferable output here.

No no-go in this package extends beyond its stated hypotheses: the false
general criterion is confined to the constant-`tau` uniform vanishing-jump class
with `cosh eta cos(pi/(2n)) >= 1`, `eta != 0`, `n >= 2`, and r2 adds no claim
outside that class.

## Special instructions for the gatekeeper

- **This is a confirmation round.** The core mathematics (Theorems A-D) was
  verified sound in r1 and is not re-opened. Re-derive the five corrected lines
  and the new checks; spot-check that the other 19 payload lines are
  byte-identical to `payload_243_r1.tex` (`mk243_r2_payload.py` asserts this and
  asserts the line count is unchanged).
- **Re-derive S1 independently.** The corrected values are `A + B = D/T`,
  `D = T^2 + tau_0^2 + tau_1^2 + 1`, `f(0) = 2 + (T-1)^2/T` and
  `f(1/2) = -(tau_0^2+tau_1^2)/T = 2 - (tau_0+tau_1)^2/T`. The dispatch
  required the researcher not to trust the review's arithmetic; the review's was
  correct in every case, but that was established by re-derivation, not by
  citation.
- **Check the teeth, not only the greens.** V10c, V10d, V11d, V11f, V13c, V13f,
  W8c, W10a-c and W11c-d are negative controls: they must report **non-zero**
  residuals for the r1 falsehoods. A pack in which any of them comes out zero
  is broken, not green.
- **The `eta = 0` tangency argument is new in r2** and was not in the review.
  Check it: `tr M(mu) - 2 = -4 sin^2(n pi mu)` on the uniform family at
  `eta = 0`, hence double roots exactly at `mu = k/n`, hence a sign-change scan
  is blind there. This is the one place where r2 changes the *evidence* for an
  existing payload claim.
- **The overfull control is new.** r1's "0 overfull" was unexercised. Run
  `python -I cert243_r2.py --ctrl` and confirm `CTRL-overfull-scan: FIRED` with
  `CERT FAIL`; a PASS there would mean the right-margin scan is dead.
- **POST agreement.** Generator guard G5 and `cert243_r2.py` compute the POST
  hash by different routes (slicing arithmetic vs an independent rebuild from
  the live appH). Both must give
  `364b0faf9b23d14f388f11ed2260f54c6f015d30` / 1,384,625 B / 7,070 CRLF. If
  they disagree, the splice plan is wrong.
- **What must not be asserted** anywhere in the integrated text: that the
  zero-cell criterion holds in general (it is FALSE, with the counterexample
  class stated in the payload); that Theorem D derives NAMCG data beyond the two
  manuscript records at appH L2296 and L2349-2355; that anything about Problem
  B's stationarity condition is proved; that the package closes, narrows or
  re-prioritises any critical-path step; that the seven-family agreement is a
  criterion (the payload says it is a measurement on a class).
- **Scope of the full scan.** This proposal changes no definition, assumption,
  scope statement or status passage, so it does not itself trigger the
  mandatory full scan under source-reading protocol 3. The standing full scan
  due at global integration ordinal 158 is a separate gatekeeper/integrator
  obligation and is not rolled back, forced or pre-empted by anything here.
- **Re-pin before splicing.** If appH has moved from
  `f0d6b98e7e0618f5b42179f0f29d88ea112405c5`, re-run `gen243_r2.py` (it
  recomputes the anchor offset, line and POST prediction live) and
  `cert243_r2.py` before integration.
