# Proposal 339-a-second-order-darboux-slice, round 1

## Result

For the Darboux-class Presentation-A lift of Problem A route (b), the integrated
construction records the slice (ingredient (i)) only to **first order** in the
background gradient and leaves its `O(eps^2)` coefficient to the implicit-function
remainder (appH L3568-3571, read live this pass). This proposal **derives that
`O(eps^2)` coefficient from the first-order symbol itself**:

> Let `g := (theta_0 b)_2` be the first-order symbol coefficient of the dressed
> slice coordinate `sigma^2 = y^2 + eps*g` (appH L3569, L3571). The zero set of
> `sigma^2`, a graph over `Pi = {y^2 = 0}` by the implicit function theorem, has
> the second-order epsilon-expansion
>
> `y^2 = -eps * g|_Pi + eps^2 * ( g * partial_2 g )|_Pi + O(eps^3).`
>
> Equivalently the second-order height coefficient is `H_2 = g * partial_2 g |_Pi
> = (1/2) partial_2 (g^2)|_Pi`. It vanishes identically for profiles even in `y^2`.

This is a **bounded, positive, derivation-grade datum**: it is the concrete
`O(eps^2)` shape of the constructed slice, extracted from the first-order symbol
by the implicit function theorem, and it is verified three independent ways
(symbolic on three profiles, analytic closed-form on a linear profile with an
exact residual identity to `1.5e-18`, numerical on a general profile with residual
ratios converging to the `eps^3` rate). It **explains** the previously observed
`eps^3` scaling of 325's check D1 (there the test profile `b_1` is even in `y^2`,
so `partial_2 g|_Pi = 0` and `H_2 = 0`).

**What this is NOT.** It is the second-order expansion of the zero set of the
*first-order* symbol, which is what the integrated construction builds. It does
**not** extend the cut, the momenta, the state or the centre beyond first order;
it does **not** determine the `O(eps^2)` remainder of the full symbol (which the
first-order background data does not fix); and it does **not** close Problem A or
the Missing step. Problem A remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Target and status

- **Problem.** Problem A (the infrared dictionary), route (b), sub-problem 1:
  construct the Presentation-A algebra of Definition `def:rhoD` on nonconstant
  backgrounds with its slice, canonical momenta, state and centre.
- **Exact missing step addressed.** The clause "nor orders beyond the first" of
  Missing step (i), appH L10137 (read live): the construction "is constructed on
  nonconstant backgrounds only at first order in the background gradient within
  the Darboux class, and that construction reaches neither the state prepared by
  the background dynamics, nor general non-Darboux backgrounds, **nor orders beyond
  the first**, nor the identification sub-problem." This package moves the *slice*
  ingredient one order beyond first, within the Darboux class.
- **Current status (from the problem-ledger appendix and Chapter 17, re-derived
  this pass).** Problem A: Status **OPEN**, Priority **CRITICAL PATH for the
  matrix-derived label**, Completion **PROGRAMME CONDITIONAL**. Chapter 17 item 1
  (ch17-agenda L721-723): "Problem A: Assumption `ass:dictionary` is derived, or
  the chains of the other items are re-derived without invoking it." **No status,
  priority or completion-classification label is changed or proposed.**
- **Frontier record.** Edge `A.beyond-first-order-algebra-all-orders`
  (frontier.yaml L5211; state **untried**, rank_post332 5). Its post336 note names
  review-r2 (326) L152 avenue 4 (second order in `eps`) as the LEAD pointing at
  this edge's object. **Conflation guard respected:** this edge carries two
  objects — (a) the algebra (cut, slice, momenta, state, centre) beyond first order
  in `eps` (route (b), dressed tuple on a nonconstant background) and (b) the error
  at each order in the growth observable `Theta` (route (a)). This package attacks
  **only object (a), and only its slice ingredient**; it does not touch object (b).
- **Classification of the target.** PROGRAMME-CONDITIONAL (the construction is
  conditional on the Darboux class and the first-order symbol; this refines it
  without removing a premise the target requires).

## Source reading

**digest + targeted reads.** `scratch/digest.md` read; it reports
`appH-microscopic-proofs.tex` CHANGED (11018 lines) and `dirty-chapters: yes`.
Targeted reads performed live this pass:

- `chapters/appH-microscopic-proofs.tex` L3557-3600 (the Darboux-class lift
  paragraph and ingredients (i) Slice, (ii) Cut, (iii) Momenta) and L10137
  (Missing step (i)); L3700-3739 (Missing step + Supply verdicts) from the prior
  pass, re-pinned.
- `chapters/ch17-agenda.tex` L686-755 (completion criterion, item 1).
- `reports/graph/frontier.yaml` L5211-5260 (`A.beyond-first-order-algebra-all-orders`)
  and L6150-6200 (`A.route-b.induced-density-symmetry-from-corpus`, to avoid
  duplicating the 331/332 induced-density work).
- `proposals/325-a-nonconstant-background-algebra-lift/proposal-r1.md` L215-284
  (the symbol expansion, the slice, check D1).
- `proposals/331-a-density-branch-identification/proposal-r2.md` L50-70 (the
  (D-1) induced-density second-order coefficient, already derived on the adjacent
  density edge — **not** re-derived here).

No unreadable files. The digest is reported current-but-dirty; anchors above were
re-read live rather than trusted from the digest.

## Research and reasoning

### 1. Setup (corpus conventions, pinned)

The integrated construction (appH L3557-3571) takes coordinate matrices within
Hilbert-Schmidt distance of a Darboux tuple `Y`, with symbols `sigma^mu` in `Y`'s
Weyl calculus. To first order in the background gradient (325 proposal-r1 L218-220,
appH record), `sigma^mu = y^mu + eps (theta_0 b)^mu + O(eps^2)` with `b = A -
partial G`. The dressed slice coordinate is `J'_2 = sigma^2(J^Y) = M_{sigma^2}`,
multiplication by the function

```
sigma^2 = y^2 + eps * g,        g := (theta_0 b)_2 .
```

Because `partial sigma^2 / partial y^2 = 1 + O(eps) != 0` at `eps = 0`, the zero
set `Sigma_X = {J'_2 = 0}` is a graph over `Pi = {y^2 = 0}` (appH L3568-3571).

### 2. Derivation (implicit function theorem, second order)

Write the graph as `y^2 = H(y_par; eps)` with `y_par = (y^1, y^3, y^4)` the
coordinates on `Pi`, and expand `H = eps H_1 + eps^2 H_2 + O(eps^3)`. Substituting
into the slice equation `sigma^2 = H + eps g(y_par, H) = 0` and dividing by `eps`:

```
H_1 + eps H_2 + g(y_par, eps H_1 + eps^2 H_2 + ...) = 0 .
```

Taylor-expanding `g` in its second argument about `y^2 = 0`,

```
g(y_par, H) = g|_Pi + H * partial_2 g|_Pi + O(H^2)
            = g|_Pi + eps H_1 * partial_2 g|_Pi + O(eps^2) ,
```

and collecting powers of `eps`:

```
O(eps^0):   H_1 + g|_Pi = 0                =>  H_1 = - g|_Pi          (corpus first order)
O(eps^1):   H_2 + H_1 * partial_2 g|_Pi = 0  =>  H_2 = - H_1 partial_2 g|_Pi
                                            = + g * partial_2 g|_Pi .
```

So the slice is

```
y^2 = -eps * g|_Pi + eps^2 * ( g * partial_2 g )|_Pi + O(eps^3),
```

with `H_2 = g * partial_2 g|_Pi = (1/2) partial_2 (g^2)|_Pi`. The `O(eps^2)`
coefficient is **fully determined by the first-order symbol** `g`: no new input is
required to reach this order for the slice. The derivation uses only the smoothness
of `b` (hence `g`) already assumed by the construction, and the non-vanishing
`partial sigma^2/partial y^2 = 1 + O(eps)` already recorded in the corpus.

### 3. The `O(eps^2)` symbol caveat (scope limit, stated honestly)

The corpus writes `sigma^mu = y^mu + eps (theta_0 b)^mu + O(eps^2)`; the
`O(eps^2)` remainder of the **symbol** is not determined by the first-order
background data. If the full symbol carries a term `eps^2 h(y)`, the zero set of
`y^2 + eps g + eps^2 h` has second-order height

```
H_2^{full} = g * partial_2 g|_Pi - h|_Pi ,
```

so the result above is the contribution of the first-order symbol — the part the
integrated construction actually builds — and the exact matrix-model slice would
differ by `-h|_Pi`. The corpus does not determine `h`. This is a genuine scope
limit and is recorded as such; it does **not** invalidate the derived coefficient,
which is the complete second-order shape *of the constructed slice*.

### 4. Consistency with 325 check D1

325 proposal-r1 L243-247 records that for the test profiles the `eps^2` slice
coefficient **vanishes** and the observed residual scaling is `eps^3` (residual
ratios 7.65/7.91), because the test profile `b_1(y^1,y^2) =
exp(-((y^1-0.3)^2+(y^2)^2)/2)(1+0.3 y^1)` is even in `y^2`. This proposal explains
that observation: for `g` even in `y^2`, `partial_2 g|_Pi = 0`, hence `H_2 = 0` and
the slice is `y^2 = -eps g|_Pi + O(eps^3)`. Control C(iii) of the verification
script reproduces this exactly (an even-in-`y^2` profile gives `H_2 = 0` and a
residual ratio ~8).

### 5. Non-duplication with 331/332

331 derived the second-order coefficient of the **(D-1) graph-restriction density**
`w = sqrt(1+|grad eta|^2)` on the *adjacent* density edge
(`A.route-b.induced-density-symmetry-from-corpus`). That coefficient uses only the
**first-order** slice height `eta = -eps g`; the second-order slice height `H_2`
derived here enters `w` only at `O(eps^3)` (through `grad H_1 . grad H_2`). The
present object — the second-order **slice height** itself — is not recorded anywhere
in the corpus and is not re-derived from 331/332.

### 6. Literature

No external literature is used. The result is an internal application of the implicit
function theorem to the corpus's own symbol; no citation is required or added, and no
`bib/` entry is proposed.

## Claim classification

| # | Claim | Class |
|---|-------|-------|
| 1 | `H_1 = -g|_Pi` (first-order slice height) | **Established** (corpus, appH L3569) |
| 2 | `H_2 = g * partial_2 g|_Pi` for the zero set of the first-order symbol `sigma^2 = y^2 + eps g` | **Established** (IFT derivation, Sec. 2; verified symbolically/analytically/numerically) |
| 3 | `H_2 = 0` for profiles even in `y^2`, explaining the 325 D1 `eps^3` scaling | **Established** (Sec. 4; control C(iii)) |
| 4 | The exact matrix-model second-order slice differs from (2) by `-h|_Pi` if the full symbol carries an `O(eps^2)` term `eps^2 h` | **Conditional / scope limit** (the corpus does not determine `h`; Sec. 3) |
| 5 | Extension of the cut, momenta, state, centre beyond first order | **Unresolved** (not attempted here) |
| 6 | Second-order gauge covariance of the slice form | **Unresolved** (first-order gauge covariance, appH L3571-3572, is not claimed to extend without further work) |
| 7 | The `O(eps^2)` symbol remainder `h` | **Unresolved** (upstream; not determined by first-order data) |

## Proposed changes

**Primary output: by-slug record. No manuscript edit is proposed in round 1.**

Rationale. The result is a bounded refinement of one ingredient (the slice) of a
construction that is itself conditional and first-order in the symbol. The Missing
step's statement (appH L10137) — that the construction "reaches neither ... orders
beyond the first" — remains **accurate** after this result, because the full algebra
beyond first order (all five ingredients, the `Theta` error control, and the
`O(eps^2)` symbol remainder) is still not reached. Adding a manuscript sentence
now would risk reading as closure-by-scope. The derivation is therefore recorded as
a by-slug ledger entry (the pattern accepted for packages 328/330/331/332), so that
later packages extending the cut/momenta/state/centre, or determining `h`, can build
on it.

**Optional DRAFT (not for integration until it goes through a normal proposal round
and a gatekeeper `ACCEPT`).** If the gatekeeper and author judge a manuscript record
warranted, the minimal insertion would be one sentence appended to the slice
ingredient (i) of the Darboux-class paragraph (anchor: the sentence ending
"...their spectral projections commute and the fibre of the cut over the slice is
well defined.", appH L3573-3576, quoted boundary):

```latex
The implicit function theorem fixes the next coefficient of this graph from the
first-order symbol itself: the zero set of \(\sigma^2=y^2+\epsilon(\theta_0b)_2\)
is a graph over \(\Pi\) with
\[
  y^2=-\epsilon(\theta_0b)_2\big|_\Pi
  +\epsilon^2\big[(\theta_0b)_2\,\partial_2(\theta_0b)_2\big]\big|_\Pi
  +O(\epsilon^3),
\]
so the \(O(\epsilon^2)\) slice coefficient vanishes for profiles even in \(y^2\);
this is the second-order shape of the constructed slice within the first-order
symbol, and an \(O(\epsilon^2)\) remainder of the full symbol, not determined by
the first-order background data, would shift it. Nothing here extends the cut,
the momenta, the state or the centre beyond first order, and nothing here closes
Problem~A.
```

No `\label` is added (the paragraph carries none), no `\ref` is added, and no
status/priority/completion label is touched. If integrated, this insertion would
require the usual `payload_kit` splice and an out-of-repo compile certificate; it is
**not** prepared in round 1.

## Verification scripts

- `verify_339_r1.py` (this folder). Checks, each with a positive control that must
  fire:
  - **S** (symbolic, sympy): for three profiles (one even in `y^2` with `H_2 == 0`,
    two with `H_2 != 0`), the series `y^2 = eps H_1 + eps^2 H_2` substituted into
    `sigma^2 = 0` yields `H_1 = -g|_0` and `H_2 = g g_{y2}|_0`; for the two with
    `H_2 != 0` the sign-flipped `H_2` is shown to violate the `O(eps^2)` coefficient
    equation (control has teeth).
  - **A** (analytic): linear profile `g = a + b y^2` solved in closed form;
    first-order residual ratio ~4 (`O(eps^2)`), second-order residual ratio ~8
    (`O(eps^3)`), and the **exact** identity `exact - pred_2 = -eps^3 a b^2/(1+eps b)`
    (residual to closed form `1.5e-18`); sign-flipped `H_2` control leaves an
    `O(eps^2)` residual (ratio ~4).
  - **N** (numerical): general odd-in-`y^2` profile `g = exp(-((y^1-0.3)^2+
    (y^2-0.2)^2)/2)`, exact root by Newton; first-order residual ratio ~4,
    second-order residual ratio ~8 as `eps` is halved.
  - **C** (controls): (i) first-order-only predictor fires (nonzero `O(eps^2)`
    residual); (ii) sign-flipped `H_2` fails; (iii) even-in-`y^2` profile gives
    `H_2 = 0` and residual ratio ~8 (reproduces 325 D1).

### Reproduction pack

- **Re-run command** (from this folder): `python -I verify_339_r1.py`
  (interpreter Python 3.11.9, sympy 1.14.0, numpy 2.4.6; `-I` isolates from the
  repo cwd).
- **Expected invariant tail:** the final two lines must be exactly
  `ALL CHECKS PASS` and `EXIT 0`, and the process exit code must be `0`.
- **Key invariant outputs** (all observed in `output_verify_339_r1.txt`):
  - `S/*: H2 = g*g_y2|_Pi` PASS for all three profiles; `g_gauss` and `g_shift`
    give `H_2 != 0` with the sign-flip control firing; `g_poly` gives
    `H_2 = 3*y1/10`.
  - `A: 2nd-order residual = -eps^3 a b^2/(1+eps b) EXACTLY` with
    `max|resid-closedform| = 1.50e-18`.
  - `N: 2nd-order residual ratios ~8` = `[7.33, 7.69, 7.86, 7.93]`;
    `N: 1st-order residual ratios ~4` = `[4.46, 4.28, 4.16, 4.08]`.
  - `C(iii-b): even-profile residual ratio ~8` = `[7.94, 7.98]`.
- **Captured run:** `output_verify_339_r1.txt` (this folder) is the verbatim stdout
  of the run above; 25/25 checks PASS, `EXIT 0`.
- No manuscript payload is shipped in round 1 (no splice, no compile certificate).

## Decisions Taken

1. **Target = second-order slice height (edge `A.beyond-first-order-algebra-all-orders`,
   object (a), slice ingredient).** Chosen because it is the most direct concrete,
   untried, positive-aimed, within-core content of the gatekeeper's ranked avenue (1)
   ("advance route-(b) sub-problem 1 beyond the first-order Darboux class"), and it is
   a named clause ("orders beyond the first", appH L10137). Rejected alternatives:
   (i) the prepared-state identification edge — attacked four times (327/333/334/335)
   with bounded negatives, so re-attacking risks repeating a recorded negative;
   (ii) general non-Darboux backgrounds — review-r2 (326) avenue 5, "least likely to
   pay off"; (iii) the (D-1)/(D-2) induced-density line — already occupied by
   331/332.
2. **Scope to the slice only, not all five ingredients.** The full
   "algebra beyond first order" (cut, slice, momenta, state, centre) plus the `Theta`
   error control is too large for one coherent package; the slice is the most basic
   and tractable ingredient and its second-order shape is fully determined by the
   first-order symbol. The remaining ingredients are recorded as open steps.
3. **Respect the conflation guard.** This package attacks only the route-(b)
   dressed-tuple object (a), not the route-(a) "error at each order in `Theta`"
   object (b), which the frontier records as a distinct edge that must not be merged.
4. **By-slug record, no manuscript edit in round 1.** The result is a bounded
   refinement; the Missing step's statement remains accurate; adding text now risks
   closure-by-scope. A DRAFT insertion is provided for the gatekeeper/author.
5. **No status/priority/completion label change**, and no label edit in any LaTeX.

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger fires. The result is a bounded
derivation-grade sub-datum for one ingredient of a conditional construction; it does
not derive a critical-path step from the matrix theory, close a missing link without
new inputs, or change any completion classification. It is progress on the named
"orders beyond the first" clause but not a milestone.

## Status-label recommendation

None. The critical-path list re-derived from Chapter 17 (ch17-agenda L721-723) and
the problem-ledger appendix remains A, B, C, D1, E, F, G-derived, N. Problem A stays
OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL. No label
is affected by this package.

## Author decision needed

None. No label, scope or core-structure change is proposed or required: the
derivation is a bounded refinement of one ingredient of a conditional construction
and leaves every status, priority and completion classification intact, and it
introduces no fundamental spacetime. The one genuinely open item — whether the
`O(eps^2)` symbol remainder `h` of `sigma^mu = y^mu + eps(theta_0 b)^mu + O(eps^2)`
is determined by the matrix theory — is a **mathematical fact to be established, not
an author scope/label choice**, so it is recorded as a research step below rather
than here. (If `h = 0`, the background perturbation being exactly linear in `eps`,
the derived `H_2 = g partial_2 g|_Pi` is the complete second-order slice of the exact
matrix model; if `h != 0`, the exact slice differs by `-h|_Pi`. The present result is
correct either way as the second-order shape *of the constructed slice*.)

## Remaining open step

To extend the slice result to the full "orders beyond the first" clause of Missing
step (i), and ultimately toward Problem A:

1. **Second-order cut.** The relabelled region `R_eps = {y : y + eps theta_0 b(y)
   in R}` and the cut `1_{sigma^{-1}(R)}(J^Y)` at `O(eps^2)`; the boundary-transport
   formula (appH L3577-3586) is first order, and its second-order term is not recorded.
2. **Second-order momenta and induced density.** The lifted canonical commutators and
   the graph-restriction density at `O(eps^2)`; the `H_2` derived here enters the
   induced density at `O(eps^3)` (through `grad H_1 . grad H_2`).
3. **Second-order state and centre.** The restriction of the Gaussian kernel and the
   dressed Gauss law at `O(eps^2)`.
4. **The `O(eps^2)` symbol remainder `h`** (Sec. 3 above). If the matrix
   theory determines `h`, the exact second-order slice is `H_2 = g partial_2 g|_Pi
   - h|_Pi`; if the background perturbation is exactly linear in `eps` then `h = 0`
   and the derived coefficient is complete. This is the upstream gating question for
   turning the constructed-slice result into an exact-matrix-model statement.
5. **Second-order gauge covariance** of the slice/cut form (first-order gauge
   covariance, appH L3571-3572, is recorded but not claimed to extend).
6. **The `Theta` error control** (object (b) of the frontier edge), which is a
   distinct route-(a) object and is **not** touched here.

None of these is attempted in round 1. The slice second-order shape (Sec. 2) is the
concrete datum this package supplies; the rest is recorded for later packages.

## Special instructions for the gatekeeper

- **Scope limits that must not be overstated.** The result is the second-order
  expansion of the zero set of the **first-order** symbol `sigma^2 = y^2 + eps g`.
  It is **not** a claim about the exact matrix-model slice unless `h = 0` (undecided),
  and it does **not** extend the cut/momenta/state/centre beyond first order. Do not
  read it as closing, or as moving, the Missing step or Problem A.
- **Re-derive the IFT expansion (Sec. 2).** The central equations are
  `H_1 = -g|_Pi` and `H_2 = g partial_2 g|_Pi`. Check the sign of `H_2` (positive)
  and the evaluation point (both `g` and `partial_2 g` on `Pi = {y^2=0}`). The
  2D-model cross-check is `g = -b_1` (theta_0^{12}=1), so `H_2 = b_1 partial_2 b_1|_Pi`
  and the slice is `y^2 = eps b_1 + eps^2 b_1 partial_2 b_1 + O(eps^3)`.
- **Re-run the reproduction pack** (`python -I verify_339_r1.py`); confirm the tail
  `ALL CHECKS PASS` / `EXIT 0` and the invariant numbers listed above. The controls
  (sign-flipped `H_2`, first-order-only predictor, even-profile `H_2 = 0`) must fire;
  a control that silently passes on a wrong prediction is a failure.
- **Non-duplication.** Confirm this does not re-derive the 331/332 (D-1)
  induced-density second-order coefficient (which uses only the first-order slice
  height). The present object is the second-order slice height itself.
- **Conflation guard.** Confirm the package does not assert anything about the
  route-(a) "error at each order in `Theta`" object (frontier edge object (b)).
- **No labels, no closure.** Confirm no status/priority/completion label is changed
  and that the Missing step statement (appH L10137) is left intact.