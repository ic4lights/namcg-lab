# Proposal 340-a-second-order-symbol-remainder, round 1

## Result

The `O(eps^2)` symbol remainder `h` of the Darboux-class Presentation-A lift **is
determined by the Darboux data**. It is not a free undetermined remainder: it is the
second-order term of the star-conjugation expansion of `X^mu` in the Weyl calculus of the
selected tuple, and it is given in closed form by the exact Moyal commutators of the
background profile `A` and the dressing function `G`. With

```
X^mu = x^mu + eps theta_0^{mu alpha} A_alpha,   Y = e^{i eps G} x e^{-i eps G},
b = A - partial G,   E = exp_star(i eps G),   sigma^mu = E^{-1} star X^mu star E,
w^mu = (theta_0 partial G)^mu,
```

the symbol of `X^mu` in the Weyl calculus of `Y` is

```
sigma^mu = y^mu + eps (theta_0 b)^mu + eps^2 h^mu + O(eps^3),

h^mu = i theta_0^{mu alpha} [A_alpha, G]_star - (i/2) [w^mu, G]_star
     = (1/2)(w.partial)w^mu - theta_0^{mu alpha}(w.partial)A_alpha + R^mu,

R^mu = i theta_0^{mu alpha} Tail(A_alpha, G) - (i/2) Tail(w^mu, G),
Tail(f,h) = [f,h]_star - i theta_0^{alpha beta}(partial_alpha f)(partial_beta h)
          = sum_{n>=3, n odd} 2 (i/2)^n / n!  T_n(f,h),
```

where `T_n(f,h)` is the `n`-th order Moyal bidifferential. Four consequences, all
verified symbolically (76 checks, `ALL CHECKS PASS`):

1. **The exact second-order slice coefficient.** The slice is the zero set of the dressed
   slice coordinate `sigma^s`, a graph over `Pi = {y^s = 0}` with
   `partial sigma^s / partial y^s = 1 + O(eps)`, and its height is now determined to
   second order by `g = (theta_0 b)^s`:

   ```
   y^s = -eps g|_Pi + eps^2 ( g partial_s g - h^s )|_Pi + O(eps^3).
   ```

   The first term is the corpus first-order height (appH L3568-3571). The second differs
   from the coefficient `g partial_s g|_Pi` obtained from the first-order symbol alone
   (proposal 339) by `-h^s|_Pi`. This **closes the scope limit recorded in 339 Sec. 3**
   ("if the full symbol carries an undetermined `O(eps^2)` remainder `eps^2 h`, the exact
   matrix-model slice has `H_2^full = g partial_2 g|_Pi - h|_Pi`") by determining `h`; the
   form 339 predicted is confirmed, and the correction term is now explicit.

2. **`h` is not zero in general.** Verified counterexamples in both a 2D rank-one and a
   4D rank-two model, including one with `R = 0`, so the non-vanishing is not a
   Moyal-remainder artefact. The hypothesis "the background perturbation is exactly linear
   in `eps`" (gatekeeper avenue 1 after 339) is therefore **false as a general statement**;
   what survives of that avenue is the stronger and exact statement above.

3. **Degree criterion for the Moyal tail.** Every term of order `n` of a Moyal commutator
   pairs the `n`-th derivatives of *both* factors, so `R^mu` vanishes whenever
   `deg A <= 2` or `deg G <= 2`, and can be nonzero only if (`deg A >= 3` and `deg G >= 3`)
   or `deg G >= 4`. The criterion is **necessary, not sufficient**: two profiles satisfy
   it and still give `R = 0` by cancellation (P5 in 2D, S6b in 4D). This is the same
   "odd terms of order at least three / vanishes when `s` is affine" structure the corpus
   records for `N_chi` at appH L2510-2516.

4. **The even-data vanishing is a rank-two phenomenon, not a parity phenomenon.** In the
   2D model, where every nonzero pair of `theta_0^{mu nu}` contains the slice index exactly
   once, data even in `y^s` force `h^s|_Pi = 0` and `partial_s g|_Pi = 0`, hence an
   `O(eps^3)` exact slice (proved and verified for *generic* even data of degree `<= 4`).
   In the 4D model `theta_0^{01} = theta_0^{23} = 1` with slice index `s = 2` the pair
   `(0,1)` contributes no slice derivative, the argument fails, and for data even in `z^2`
   the Poisson part of `[f,h]_star` on `Pi` reduces to
   `2i sum_{alpha<beta, alpha,beta != s} theta_0^{alpha beta}(partial_alpha f)(partial_beta h)|_Pi`,
   which is generically nonzero. Explicit: `G = (z^0)^2 + (z^2)^2`, `A_3 = z^0 z^1`, other
   components of `A` zero, gives `partial_s g|_Pi = 0` and `h^s|_Pi = 2(z^0)^2 != 0` with
   `R = 0`. **This refines the mechanism behind the `eps^3` residual scaling of 325 check
   D1 and of 339**: that scaling is a property of the rank-two model (where 325 D1 was
   actually computed), not of evenness alone, and it does not transfer to a 4D product
   `theta_0` with a slice coordinate in one block.

**Not established, and not claimed.** The cut, the canonical momenta, the state and the
centre are *not* extended beyond first order. Problem A remains OPEN, CRITICAL PATH for the
matrix-derived label, PROGRAMME CONDITIONAL. Missing step (i) and its "nor orders beyond
the first" clause (appH L10137) remain accurate as stated. No status, priority or
completion-classification label is changed. Spacetime and the metric remain emergent.

## Target and status

**Target chosen: gatekeeper avenue (1) after 339** — the `O(eps^2)` symbol remainder `h`,
quoted from `proposals/339-a-second-order-darboux-slice/ledger_record_339.txt` L43-48:
"most promising — the `O(eps^2)` symbol remainder `h`; if the matrix theory determines `h`
(in particular if `h = 0`, i.e. the background perturbation is exactly linear in `eps`),
the derived `H_2` becomes the complete second-order slice of the exact matrix model,
converting a conditional constructed-slice statement into an exact one and relaxing the
'first-order symbol only' hypothesis from within the core."

Chosen because (i) it is the avenue the granting review ranks first; (ii) it is
within-core (no new assumption, no core change); (iii) it is the upstream object for
avenues (2), (3) and (5) of that list, all of which consume the slice height at second
order; and (iv) the frontier carries it as a named edge, not as a speculation.

**Problem and ledger entry.** Problem A (infrared dictionary), `sec:status-A`,
`chapters/appH-microscopic-proofs.tex` L12-24, read live:

> Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
> Completion: PROGRAMME CONDITIONAL. The target is the Problem~A item
> of Section~\ref{sec:ch17-done}: Assumption~\ref{ass:dictionary}
> derived, or the chains of the other critical-path problems re-derived
> without invoking it. Neither is achieved.

**Original target.** The Chapter 17 criterion item (`sec:ch17-done`,
`chapters/ch17-agenda.tex` L711 onward) requires Assumption `ass:dictionary` derived, or
the chains of the other critical-path problems re-derived without invoking it. The
sub-target this package touches is Problem A route (b) sub-problem 1, stated at appH
L3713-3715:

> constructing that algebra on nonconstant backgrounds, with its slice, canonical momenta,
> state and centre

and its "orders beyond the first" clause as recorded at appH L10137:

> the Presentation-A algebra of Definition~\ref{def:rhoD} is constructed on nonconstant
> backgrounds only at first order in the background gradient within the Darboux class, and
> that construction reaches neither the state prepared by the background dynamics, nor
> general non-Darboux backgrounds, nor orders beyond the first, nor the identification
> sub-problem of the missing step

**Frontier edge.** `reports/graph/frontier.yaml` L5211-5239, edge
`A.beyond-first-order-algebra-all-orders`, `state: untried`, `rank_post332: 5`,
`closure_relevance: gate`, `requires_symbols`: "algebra (cut, slice, momenta, state,
centre) beyond first order in eps" and "error control at each order in Theta". The
`post336_note` (L5239) names review-r2 (326) L152 avenue 4, second order in `eps`, as a
LEAD pointing at this edge. The edge's conflation guard is respected: this package treats
**object (a)**, the route-(b) dressed tuple, and does not touch **object (b)**, the
route-(a) Theta error control.

**Classification: PROGRAMME-CONDITIONAL.** No premise of the Problem A target is
discharged by this package. The completion classification is unchanged.

**Critical-path set re-derived from the current manuscript** (Chapter 17 L686-760 and the
problem-ledger appendix): A, B, C, D1, E, F, G-derived, N. H, I, J remain optional within
their stated scopes. Discrepancies: none found between the Chapter 17 criterion and the
ledger labels for these eight; the ledger label for A quoted above matches the Chapter 17
item 1 requirement.

## Source reading

**digest + targeted reads.** `scratch/digest.md` reports `head: cd4bc373...`,
`dirty-chapters: yes`, 30 files, `chapters/appH-microscopic-proofs.tex` changed. Per the
standing note that `make_digest --check` is vacuous on a permanently dirty tree, every
anchor below was re-read live against current bytes rather than taken from the digest.

Read live in this package:

- `chapters/appH-microscopic-proofs.tex` L12-24 (Problem A ledger label), L2280-2292
  (dressing and gauge transformations; the `(J-M)` degree bound), L2460-2478 (the tuples,
  the exact identity `[x^mu,G]_star = i(theta_0 partial G)^mu` at L2463, and
  `(J-M)_f` for `f` of degree at most 3 at L2474-2477), L2503-2520 (the Moyal remainder
  paragraph and `N_chi` at L2510-2516), L2640-2671 (the data of a tuple; the first-order
  symbol record at L2650), L2900-2928 (orbit slice graphs, `gamma = -(theta_0 partial
  G)^2` at L2925), L3557-3614 (the constant-block restriction lift, ingredients (i)-(v)),
  L3636-3700 (orbit covariance and the dressed centre, the `O(eps^2)` height at L3644-3648,
  the scoped closer at L3694-3700), L3702-3732 (Problem A Missing step, route (b)
  sub-problem 1 at L3713-3715), L10120-10164 (missing step (i) gated by Problem A).
- `chapters/ch17-agenda.tex` L686-760 (`sec:ch17-done`).
- `reports/graph/frontier.yaml` L5211-5239 (the edge) and L29-60 (the post-334 queue
  records, for the proposal-ID and ordinal state).
- `proposals/339-a-second-order-darboux-slice/proposal-r1.md` and `review-r1.md` (the
  constructed-slice derivation, its Sec. 3 scope limit, and the six ranked avenues),
  `ledger_record_339.txt` (the avenue list and the counter state).
- `proposals/325-a-nonconstant-background-algebra-lift/proposal-r1.md` L210-252 (check
  D1 and its 2D convention `theta_0^{12} = 1`, which is what makes the 4D parity result a
  refinement rather than a contradiction).
- `MILESTONE.md` L6-33, `scripts/payload_kit.py` (guards, splice, cert).

A full scan of every `chapters/**/*.tex` file was **not** performed and is not claimed.
Protocol 3(c) is triggered by a proposal that changes a definition, an assumption, a scope
statement or a status passage; this proposal adds one new paragraph with its own scoped
status sentence and changes no existing definition, assumption, scope statement or status
passage (see "Proposed changes", stale-passage check). The gatekeeper may still require
the scan; if so, the region that must be scanned is the Problem A block L12-3735.

## Research and reasoning

### 1. Conventions, pinned against the corpus

Moyal product with constant `theta_0`:

```
f star g = sum_{n>=0} (i/2)^n / n!  theta_0^{a_1 b_1} ... theta_0^{a_n b_n}
           (partial_{a_1} ... partial_{a_n} f)(partial_{b_1} ... partial_{b_n} g).
```

Write `T_n(f,g)` for the `n`-th order bidifferential. Antisymmetry of `theta_0` gives
`T_n(g,f) = (-1)^n T_n(f,g)`, hence

```
[f,g]_star = 2 sum_{n odd} (i/2)^n / n!  T_n(f,g),
```

whose `n = 1` term is `i theta_0^{alpha beta}(partial_alpha f)(partial_beta g)`.

**The conjugation ordering is pinned by the corpus, not chosen.** The corpus records twice
that the symbol of `X` in the Weyl calculus of `e^{i eps G} x e^{-i eps G}` is
`y + eps theta_0 (A - partial G)` (appH L2650) with `b = A - partial G` (appH L3565) and
slice height `-eps (theta_0 b)_2` (appH L3569-3570). The ordering
`sigma = E^{-1} star X star E` with `E = exp_star(i eps G)` reproduces `b = A - partial G`;
the opposite ordering `E star X star E^{-1}` gives `b = A + partial G` and contradicts
appH L3565. Control C3 in the verification script checks this mechanically on a cubic
profile: the opposite ordering's `eps^1` coefficient equals `(theta_0(A + partial G))^s`,
which differs from the corpus `(theta_0(A - partial G))^s`. **Established** (verified).

### 2. The star-conjugation expansion

For `A = i eps G` and `F(t) = e^{-tA} star X star e^{tA}`,

```
F'(t) = -e^{-tA} star [A,X]_star star e^{tA},   F''(t) = e^{-tA} star [A,[A,X]]_star star e^{tA},
```

so `F(1) = X - [A,X]_star + (1/2)[A,[A,X]]_star + O(eps^3)`, i.e.

```
sigma = X - i eps [G,X]_star - (eps^2/2)[G,[G,X]]_star + O(eps^3).          (2.1)
```

**The affine identity.** `[G, y^mu]_star = -i (theta_0 partial G)^mu` exactly, because
`y^mu` is affine so `T_n(y^mu, ·) = 0` for all `n >= 2`. This is appH L2463
(`[x^mu,G]_star = i(theta_0 partial G)^mu`) read with `x -> y` and antisymmetrised;
control C4 verifies it in the code on a degree-3 profile with the full Moyal expansion.
**Established** (corpus identity, re-verified).

### 3. Assembly of `h`

With `X^mu = y^mu + eps (theta_0 A)^mu` and `w^mu = (theta_0 partial G)^mu`,

```
[G, X^mu]_star = -i w^mu + eps [G, (theta_0 A)^mu]_star,
-i eps [G,X^mu]_star     = -eps w^mu - i eps^2 [G, (theta_0 A)^mu]_star,
-(eps^2/2)[G,[G,X]]_star = +(i eps^2/2)[G, w^mu]_star + O(eps^3),
```

where the second line used Step 2 and the third discarded the `O(eps)` part of `[G,X]`
(it enters at `O(eps^3)`). Hence

```
sigma^mu = y^mu + eps [(theta_0 A)^mu - w^mu]
             + eps^2 { -i[G,(theta_0 A)^mu]_star + (i/2)[G,w^mu]_star } + O(eps^3),
```

and since `(theta_0 A)^mu - w^mu = (theta_0 b)^mu` with `b = A - partial G`, and
`-[G,(theta_0 A)^mu]_star = i theta_0^{mu alpha}[A_alpha,G]_star`,
`+(i/2)[G,w^mu]_star = -(i/2)[w^mu,G]_star`:

```
h^mu = i theta_0^{mu alpha}[A_alpha,G]_star - (i/2)[w^mu,G]_star.             (3.1)
```

**Established** (derived; verified on six 2D profiles of degrees 2-5 and three 4D
profiles, including generic symbolic data).

### 4. Classical part and Moyal tail

Expanding each commutator as (Poisson) + (odd tail of order `>= 3`):

```
h_poisson^mu = -theta_0^{mu alpha}theta_0^{cd}(partial_c A_alpha)(partial_d G)
              + (1/2)theta_0^{cd}(partial_c w^mu)(partial_d G)
            = (1/2)(w.partial)w^mu - theta_0^{mu alpha}(w.partial)A_alpha,
```

using `w^c = theta_0^{cd}partial_d G`. The tail is

```
R^mu = i theta_0^{mu alpha} Tail(A_alpha,G) - (i/2) Tail(w^mu,G).             (4.1)
```

**Degree criterion.** `T_n(f,h)` contains `(partial^n f)(partial^n h)`, so it vanishes if
`deg f < n` or `deg h < n`. For the `A`-part, `n >= 3` odd with `n <= deg A` and
`n <= deg G` requires `deg A >= 3` and `deg G >= 3`. For the `w`-part, `deg w <= deg G - 1`
and `n <= deg w` requires `deg G >= 4`. Hence

```
R = 0   if   deg A <= 2   or   deg G <= 2;
R != 0  requires   (deg A >= 3 and deg G >= 3)   or   deg G >= 4.
```

**Established** (proved; verified). The criterion is **necessary, not sufficient**:
profile P5 (`deg G = 4`, `deg A = 2`) and the 4D profile S6b (`deg G = deg A = 3`) both
satisfy it and give `R = 0`. For P5 the cancellation was traced term by term
(`T_3(w^0,G)` has the two nonzero pairings `(a,b) = ((0,0,0),(1,1,1))` and
`((1,1,1),(0,0,0))` contributing `+36 y^1` and `-36 y^1`); for S6b the two `theta_0`
blocks contribute equal and opposite `T_3` terms. These are profile coincidences, not
structural cancellations, which is why the script carries a separate teeth profile (S6c)
with a hand-computable nonzero remainder. The structural identity (4.1) is checked
independently on every profile (S3t), so the split is verified even where `R = 0`.

The parallel with the corpus is exact in form: appH L2516 records that `N_chi` "is the sum
of the odd terms of order at least three of the Moyal expansion of `i ad_chi`, and it
vanishes when `s` is affine". `R^mu` is the odd tail of order `>= 3` of two commutators,
and vanishes when `G` is at most quadratic (so `w` is affine) or `A` is at most quadratic.
Note that this is a *different* object from `(J-M)_f`, which appH L2474 records as the sum
of the **even** terms of order at least two; the two are not conflated here.

### 5. The exact second-order slice

`sigma^s = y^s + eps g + eps^2 h^s` with `g = (theta_0 b)^s`, and
`partial sigma^s/partial y^s = 1 + O(eps)`, so the implicit function theorem applies as at
first order (appH L3568-3571). Writing `y^s = eps H_1 + eps^2 H_2 + O(eps^3)` and expanding
`g(y^s, u) = g|_Pi + (partial_s g)|_Pi (eps H_1) + O(eps^2)`:

```
O(eps):    H_1 + g|_Pi = 0                          =>  H_1 = -g|_Pi,
O(eps^2):  H_2 + (partial_s g)|_Pi H_1 + h^s|_Pi = 0
                                                       =>  H_2 = g partial_s g|_Pi - h^s|_Pi.
```

The `O(eps^0)` and `O(eps^1)` residuals vanish identically (S4 on all nine profiles), and
`H_2 = g partial_s g|_Pi - h^s|_Pi` is verified on all of them. Check S5 makes the
relation to 339 explicit on profile P1: the 339 constructed coefficient is `0`, the exact
coefficient is `y^0`, and the shift `-h^s|_Pi` is `y^0`. **Established** (derived;
verified). Controls C1 and C2 give the checks teeth: flipping the sign of `h^s` leaves an
`O(eps^2)` residual `-4(y^0)^2`, and the first-order-only predictor (339 without `-h^s`)
leaves a residual `-2(y^0)^2` when `h^s|_Pi != 0`.

### 6. The even-data parity statement

**2D (rank-one) theorem.** Let `theta_0^{01} = 1`, slice index `s = 1`, `Pi = {y^1 = 0}`.
If `f` and `h` are both even in `y^1`, then `[f,h]_star|_{y^1=0} = 0`.

*Proof.* The Poisson term is `i(theta^{01}partial_0 f partial_1 h +
theta^{10}partial_1 f partial_0 h) = i(partial_0 f partial_1 h - partial_1 f partial_0 h)`;
for even `f, h` the `y^1`-derivatives are odd and the `y^0`-derivatives even, so each
product is odd in `y^1` and vanishes at `y^1 = 0`. For a Moyal term of order `n`, every
nonzero `theta_0` pair is `(0,1)` or `(1,0)`, so in each of the `n` slots exactly one of
the two factors receives the `y^1` index. If `f` receives `k` of them and `h` receives
`n - k`, the `y^1`-parity of the product is `(-1)^k (-1)^{n-k} = (-1)^n = -1` for `n` odd.
Every surviving term is odd in `y^1`. []

**Application to `h^s`.** In 2D with `s = 1`, `theta^{11} = 0` kills the `A_1` term, so
`h^1 = i theta^{10}[A_0,G]_star - (i/2)[w^1,G]_star` with `w^1 = theta^{10}partial_0 G`.
For `G` and `A_0` even in `y^1`: `w^1 = -partial_0 G` is even, so both commutators have two
even arguments and vanish on `Pi` by the theorem. Also `G_1 = (theta_0 b)^1 = -(A_0 -
partial_0 G)` gives `partial_1 G_1|_Pi = 0`. Hence `H_2 = 0` and the **exact** slice is
`O(eps^3)`. The hypothesis is only evenness of `G` and of the `theta_0`-partner component
`A_0`; `A_1` is unconstrained (check S7d verifies that `h^s` is independent of `A_s` as a
polynomial, with teeth: `h^0` does depend on `A_1`, difference `-6 y^0 (y^1)^2`).

**Verified generically.** Check S7g runs the construction on *generic* even data of total
degree `<= 4` with fifteen independent symbolic coefficients and returns
`h^s|_Pi = 0` and `partial_s G_1|_Pi = 0` identically. Check S7n is the negative control:
an odd partner component (`G = (y^0)^2`, `A_0 = y^1`) gives `h^s|_Pi = -2y^0 != 0`, so the
vanishing is not automatic. **Established** (proved and verified generically).

**4D failure.** With `theta_0^{01} = theta_0^{23} = 1`, slice index `s = 2`, `Pi = {z^2 = 0}`,
a slot pair from the `(0,1)` block contributes no `z^2` derivative to either factor, so the
count `m_f + m_g = n` that forced `(-1)^n` parity in 2D fails. Concretely, for `f, h` even
in `z^2` every Poisson term carrying a `partial_2` derivative vanishes on `Pi` (the
`z^2`-derivative of an even function is odd), and the surviving terms are

```
i theta_0^{alpha beta}(partial_alpha f)(partial_beta h)|_Pi   over  alpha, beta != s
  = 2i sum_{alpha<beta, alpha,beta != s} theta_0^{alpha beta}(partial_alpha f)(partial_beta h)|_Pi.
```

These are even in `z^2` and generally nonzero. Moyal terms of order `n >= 3` can also
survive on `Pi`, but they are not needed for the failure: the verified counterexample has
`R = 0`.

*Counterexample (S8e, minimal).* `G = (z^0)^2 + (z^2)^2`, `A_3 = z^0 z^1`, `A_0 = A_1 =
A_2 = 0`. Then `w^2 = theta_0^{23}partial_3 G = 0` and `h^2 = i[A_3,G]_star`. The Poisson
term of `[z^0 z^1, (z^0)^2+(z^2)^2]_star` is `i theta_0^{10}(partial_1 A_3)(partial_0 G) =
-2i(z^0)^2` (the `theta_0^{01}` term carries `partial_1 G = 0`); the order-2 Moyal term
vanishes because the Hessian of `G` is supported on `(0,0)` and `(2,2)` where
`theta_0 = 0`, and the order `>= 3` terms vanish because `deg A_3 = 2`. So the commutator
is exactly `-2i(z^0)^2` and `h^s|_Pi = 2(z^0)^2 != 0`, while
`G_1 = (theta_0 b)^2 = A_3 - partial_3 G = z^0 z^1` gives `partial_s G_1|_Pi = 0`.
Verified (S8e), and the same value comes out of the non-minimal profile S8 (`h^s|_Pi =
2(z^0)^2`, exact slice coefficient `-2(z^0)^2`, 339 constructed coefficient `0`).

*Genericity (S8d).* With degree `<= 2` even-in-`z^2` symbolic data (eight coefficients for
`G`, eight for `A_3`, all other components zero) every Moyal tail vanishes by the degree
criterion, so `h = h_poisson`, and `h^s|_Pi` is a nonzero 20-term polynomial that matches
the hand formula

```
h^s|_Pi = -theta_0^{01}(partial_0 A_3 partial_1 G - partial_1 A_3 partial_0 G)|_Pi
          + (1/2)theta_0^{01}(partial_0 partial_3 G partial_1 G
                              - partial_1 partial_3 G partial_0 G)|_Pi .
```

**Established** (proved and verified; generic, not just one profile).

**What this does and does not say about 325 D1.** 325 check D1 was computed in the 2D model
with `theta_0^{12} = 1` (325 proposal-r1 L242-247), so the observed `eps^3` residual
scaling and the `7.65/7.91` ratios are untouched by the 4D result. What changes is the
*explanation*: the vanishing of the second-order coefficient for even profiles is a
property of the rank-two `theta_0` structure (every nonzero pair contains the slice index),
not of evenness alone, and the exact matrix-model slice at second order needs the extra
condition `h^s|_Pi = 0`, which 4D product `theta_0` does not supply. Since the corpus
records no evenness claim of this kind (a live grep for parity/even statements in the
Problem A block found none bearing on the slice height), **no integrated corpus claim is
corrected**; this is a scope refinement of the mechanism, recorded as such.

### 7. Orbit covariance

Under `G -> G + lambda` with `A` fixed, `b -> b - partial lambda` (appH L3644-3645) and the
slice height moves by `+eps(theta_0 partial lambda)_2 + O(eps^2)` (appH L3645-3646). Check
G1 reproduces the first-order shift exactly on profile P2 with
`lambda = y^0 + y^0(y^1)^2`: the corpus value `(theta_0 partial lambda)_s|_Pi = -1` and
the computed shift `-1`, with the control `dlam_pi != 0` so the check has teeth. Check G2
verifies that the derived second-order identity `H_2 = g partial_s g|_Pi - h^s|_Pi` holds
for the shifted data (all three IFT residuals vanish), i.e. the formula is form-invariant
under the orbit shift. The numerical second-order height shift printed for this `lambda` is
`0`; that is a property of the chosen profile and shift, **not** a claim that the
second-order orbit shift vanishes. The corpus records only `O(eps^2)` there, and the
derived `h` determines it; no corpus sentence is contradicted.

### 8. Comparison with the original target

The original target is the construction of the Presentation-A algebra on nonconstant
backgrounds beyond first order, with slice, canonical momenta, state and centre, as a step
toward deriving `ass:dictionary` or re-deriving the other critical chains without it. This
package moves the **slice ingredient** from "first-order symbol only" to "exact at second
order in the symbol", and determines the symbol coefficient the corpus records as a
remainder at two places (appH L3564-3567 and the `O(eps^2)` of appH L3645-3646). It does
not construct the cut, the momenta, the state or the centre beyond first order, does not
address the Theta error control (object (b)), and does not touch the cut/`partial M`
identification of missing step (i). The target remains open.

## Claim classification

| # | Claim | Class |
|---|-------|-------|
| C1 | The conjugation ordering `sigma = E^{-1} star X star E` is the one the corpus records (appH L2650, L3565); the opposite ordering contradicts appH L3565 | established (derived + control C3) |
| C2 | `[G,y^mu]_star = -i(theta_0 partial G)^mu` exactly | established (corpus identity appH L2463, re-verified by control C4) |
| C3 | `sigma^mu = y^mu + eps(theta_0 b)^mu + eps^2 h^mu + O(eps^3)` with `h` given by (3.1) | established (derived; verified on 9 profiles incl. generic 2D data) |
| C4 | The classical/tail split with `R` given by (4.1) | established (derived; structural check S3t on every profile) |
| C5 | Degree criterion: `R = 0` if `deg A <= 2` or `deg G <= 2`; `R != 0` requires (`deg A >= 3` and `deg G >= 3`) or `deg G >= 4` | established (proved); the criterion is necessary, not sufficient (verified: P5, S6b) |
| C6 | Exact slice height `y^s = -eps g|_Pi + eps^2(g partial_s g - h^s)|_Pi + O(eps^3)` | established (derived via IFT; residuals verified) |
| C7 | 2D rank-one parity theorem: even `G` and `A_0` => `h^s|_Pi = 0`, `partial_s g|_Pi = 0`, exact slice `O(eps^3)` | established (proved; verified on 3 profiles and on generic degree-`<=4` symbolic data) |
| C8 | 4D product `theta_0`: even data do **not** force `h^s|_Pi = 0`; mechanism is the cross-block Poisson term; a counterexample with `R = 0` exists | established (proved; verified explicitly and generically at degree `<= 2`) |
| C9 | The `eps^3` residual scaling of 325 D1 is a rank-two-model property, not a parity property | conditional (the 4D failure is proved; the transfer claim about 325 D1's *numerics* is not re-derived here, only bounded by C7/C8) |
| C10 | Orbit covariance: first-order shift reproduced; the second-order identity is form-invariant under `G -> G + lambda` | established (verified, G1/G2) |
| C11 | The operator statement `J'_mu = sigma^mu(J^Y)` at second order, with the corpus Moyal remainder `(J-M)_{sigma^mu}` exact for symbols of degree `<= 3` and `deg h <= deg A + deg G - 2` | conditional (the degree bound is arithmetic on C3; the operator-level identity is the corpus record at appH L2283-2287 and L2474-2477, not re-derived here) |
| C12 | `h = 0` in general ("the perturbation is exactly linear in `eps`") | **false** (counterexamples C3 above; this is the answer to the gatekeeper's avenue-1 question) |
| C13 | The algebra beyond first order (cut, momenta, state, centre); missing step (i); derivation of `ass:dictionary` | unresolved (not addressed) |

Inputs retained, not derived: the Darboux class and Hilbert--Schmidt proximity to the
selected tuple; constant nondegenerate `theta_0`; smoothness of the background profile;
the implicit-function nondegeneracy `1 + O(eps) != 0` for `eps` small (the corpus invokes
the same input at appH L3570-3571 and L3647-3649).

## Proposed changes

**One insertion. No existing sentence is removed, replaced or reworded.**

File: `chapters/appH-microscopic-proofs.tex`.

Anchor (unique, verified live: count 1 in the 1,827,474-byte PRE, at line 3702, preceded by
a CRLF blank line):

```
\paragraph{Missing step.}
Either route of the Problem~A item of Section~\ref{sec:ch17-done}:
```

The payload is spliced **before** this anchor, i.e. after the closer of the orbit-covariance
paragraph (appH L3699-3700, `Problem~A remains OPEN;` / `its completion remains PROGRAMME
CONDITIONAL.`) and before the Missing-step paragraph. This keeps the insertion inside the
Problem A block (the chain-4 disjoint passage L12-3735) and immediately after the
first-order construction it extends.

What is kept: every existing sentence in the Darboux-class lift paragraph (L3557-3600), the
orbit-covariance paragraph (L3636-3700) including its `O(eps^2)` at L3645-3646 and its
scoped closer at L3694-3700, and the whole Missing-step paragraph (L3702-3732). The Missing
step sentence at appH L10137 ("nor orders beyond the first") is **left intact and remains
accurate**, because the algebra as a whole (cut, momenta, state, centre) is still not
constructed beyond first order.

Payload source: `proposals/340-a-second-order-symbol-remainder/payload_src_340_r1.tex`
(4,314 B). Splice report (`output_payload_340_r1.txt`):

```
PRE   chapters/appH-microscopic-proofs.tex  sha1 359c2219411f38a47a99b99af3e929c70187b301  1827474 B
ANCHOR  PRE line 3702  count 1  (one-line stem count 9)
INS   payload sha1 0e50a0a5a0f0c4c7e5fefe73bbd632be01cd5c8c  4390 B  CRLF=75
POST  sha1 c99beccebc5b925051cea2790fd425743ecd4672  1831864 B  (POST line of anchor 3777)
```

`len(POST) = len(PRE) + len(INS)` exactly (1827474 + 4390 = 1831864); POST recomputed
independently by slicing and in agreement. Byte accounting: `payload_src_340_r1.tex` is the
LF source at 4314 B, carrying one embedded CRLF at the two-line closer; the generator
normalizes every line ending to CRLF and the kit appends the separating blank line, giving
INS = 4390 B with 75 CRLFs and no bare LF. The LaTeX block below is that source with LF
line endings, so it differs from the file only in line endings and in the trailing newline
inside the fence. The inserted payload is pure ASCII; the three non-ASCII bytes in
`appH-spliced-340-r1.tex` are pre-existing in PRE at byte 1715100 (an em-dash in an
unrelated passage) and are not introduced by this package.

The inserted LaTeX (verbatim from the payload source):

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
is odd as well, so \(h^s|_\Pi=0\) and \(\partial_sg|_\Pi=0\) and the exact slice is
\(O(\epsilon^3)\). In dimension four with \(\theta_0^{01}=\theta_0^{23}=1\) and slice
index \(s=2\) the pair \((0,1)\) contributes no slice derivative, the argument fails, and
for data even in \(z^2\) the Poisson part of \([f,h]_\star\) on \(\Pi\) reduces to
\[
  2\mathrm i\sum_{\alpha<\beta,\ \alpha,\beta\neq s}\theta_0^{\alpha\beta}
  (\partial_\alpha f)(\partial_\beta h)\big|_\Pi ,
\]
which is not zero in general. For \(G=(z^0)^2+(z^2)^2\) and \(A_3=z^0z^1\), with the
remaining components of \(A\) zero, one has \(\partial_sg|_\Pi=0\) while
\(h^s|_\Pi=2(z^0)^2\neq0\) and \(R=0\), so the failure is classical rather than a
Moyal-remainder effect.

These are statements about the symbol of the dressed coordinate matrices. The operator
identity \(J'_\mu=\sigma^\mu(J^Y)\) carries the Moyal remainder \((\mathcal J-\mathcal M)_f\)
recorded in the paragraph on the replica data, which is exact for a symbol of degree at
most \(3\), and \(h^\mu\) has degree at most \(\deg A+\deg G-2\); the cut, the
momenta, the state and the centre are not extended beyond first order by this
computation. It does not construct the Presentation-A algebra of
Definition~\ref{def:rhoD} beyond first order in the background gradient, does not derive
Assumption~\ref{ass:dictionary}, and closes nothing in Problem~A.
Problem~A remains OPEN; its completion remains
PROGRAMME CONDITIONAL.
```

Labels referenced: `def:rhoD` and `ass:dictionary`. Both were confirmed to exist in the
current manuscript by the kit's label guard (which resolves every `\ref` against the live
chapter labels and reported CLEAN); no new label is defined, so no duplicate-label risk is
introduced.

**Stale-passage check.** A live scan of `chapters/appH-microscopic-proofs.tex` for
`h^\mu`, `E^{-1}`, `\exp_\star`, `Tail(`, `\sigma^\mu=y^\mu`, `O(\epsilon^2)` (29 hits) and
`O(\epsilon^3)` (2 hits) found **no** existing passage that states a second-order symbol
remainder, that claims `h = 0`, or that claims evenness in the slice coordinate forces the
second-order slice coefficient to vanish. The nearest passages are appH L2650 and
L3564-3567 (first-order symbol record, unchanged and reproduced by the new paragraph),
L3645-3646 (orbit height with an `O(eps^2)` remainder, unchanged and now determined), and
L2666 (`omega(J^X) - omega(J'_G) = ... + O(eps^2)`, a different object, untouched). No
replacement is proposed for any of them.

## Verification scripts

All under `proposals/340-a-second-order-symbol-remainder/`.

| File | Bytes | What it checks |
|------|-------|----------------|
| `verify_340_r1.py` | 27,824 | 76 symbolic checks: the first-order record, the `h` formula, the tail split, the degree criterion, the IFT slice identity, the 2D/4D parity statements, the controls, orbit covariance |
| `diag_340_r1.py` | 2,203 | diagnostic that located a 4D profile with a genuinely nonzero `R` (used to replace a coincidental teeth profile); not a check of any claim |
| `make_payload_340_r1.py` | 6,790 | payload generator: PRE pin, kit guards + 22 injected positive controls, six extra guards X1-X6 each with a mutant, canonical splice, POST recomputation |
| `payload_src_340_r1.tex` | 4,314 | the inserted LaTeX, LF source |
| `appH-spliced-340-r1.tex` | 1,831,864 | POST, for the out-of-repo compile certificate |
| `output_verify_340_r1.txt` | 9,952 | captured verification run |
| `output_payload_340_r1.txt` | 517 | splice report |
| `output_cert_340_r1.txt` | 733 | captured compile certificate |

### Reproduction pack

Run from the repository root, `C:/Users/redgi/Projects/namcg-lab@gpu`.

**(a) Symbolic verification (about 7 minutes; 4D section dominates).**

```
cd proposals/340-a-second-order-symbol-remainder
python -I -u verify_340_r1.py > output_verify_340_r1.txt 2>&1
```

Expected invariant tail (the script prints its own `EXIT 0` summary line; the capture
command above appends a second one, so the file ends with two identical `EXIT 0` lines):

```
ALL CHECKS PASS  (76 checks)
EXIT 0
```

Expected invariant values, each a hand-computable number that a sign or factor error would
change:

- S5 (profile P1): 339 constructed coefficient `g d_s g|_Pi = 0`; exact coefficient `y0`;
  shift `-h^s|_Pi = y0`.
- S6c (4D teeth): `R^0 = 3/2`, `h^0 = 3/2 - 9 z0^2 z1^2`, `R^1 = R^2 = R^3 = 0`.
- S7n (negative control): `h^s|_Pi = -2 y0`.
- S7d (teeth): `h^1` difference `= 0`, `h^0` difference `= -6 y0 y1^2`.
- S8e / S8c (4D counterexample): `G1 = z0 z1`, `h^s|_Pi = 2 z0^2`, `R = 0`.
- S8d (generic 4D): `h^s|_Pi` has 20 terms and equals the hand formula.
- C1 (sign-flipped `h`): residual `-4 y0^2`. C2 (first-order-only predictor): residual
  `-2 y0^2`. G1: first-order height shift `-1`, equal to `+(theta_0 dlambda)_s|_Pi`.
- Exit status `0`; any `FAIL` line or a non-zero exit means the capture is not the one above.

**(b) Payload guards and splice.**

```
python -I -B proposals/340-a-second-order-symbol-remainder/make_payload_340_r1.py
```

Expected: `payload guards: CLEAN`, then 22 `CTRL-... FIRED` lines from the kit, then
`CTRL-X1 FIRED ... anchor occurs 9 times`, `CTRL-X2 FIRED`, `CTRL-X3/X4/X5 FIRED`,
`CTRL-X6 FIRED`, and the splice report with the PRE/INS/POST hashes above. The script
asserts the PRE pin, so a changed `chapters/appH-microscopic-proofs.tex` stops it with
`PRE pin mismatch` rather than silently splicing.

**(c) Out-of-repo compile certificate** (scratch directory outside the repository; the kit
removes both scratch trees afterwards).

```
python -I scripts/payload_kit.py cert <scratch-outside-repo> \
  chapters/appH-microscopic-proofs.tex=proposals/340-a-second-order-symbol-remainder/appH-spliced-340-r1.tex \
  --probe "The second-order symbol remainder of the Darboux-class lift"
```

Captured result (`output_cert_340_r1.txt`):

```
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0
Overfull hbox: total 1, > 2.0pt 0, max 0.245pt
Output written: 718 pages
probe '...': 1
throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
control (trailing space injected): git diff --check rc=2 -> FIRED
CERT PASS
```

**Right-margin discipline.** The certificate reports zero Overfull `\hbox` above the 2pt
threshold (one box at 0.245pt, pre-existing elsewhere in the book), so the insertion adds
no right-margin breach. The payload also passes the kit's `max_inline = 90` inline-math
guard and the `inline-split` guard, and every long expression is a display.

**(d) Diagnostic.** `python -I diag_340_r1.py` from the proposal folder. Expected:
`cand1 ... R = ['0','0','0','0']` and `cand2 (teeth) ... R = ['3/2','0','0','0']`. This
script exists to document how the coincidental 4D teeth profile was found and replaced; it
loads the helper block of `verify_340_r1.py` (lines 1-203) and checks nothing by itself.

Symbolic output is a check, not a proof. The proofs are Steps 2-6 above.

## Decisions Taken

1. **Target: gatekeeper avenue (1) after 339**, the `O(eps^2)` symbol remainder. Rejected:
   avenue (2) (second-order cut) and avenue (3) (second-order momenta/density), both of
   which consume the slice height at second order and would inherit an undetermined
   correction; avenue (6) (the Theta error control), which is object (b) of the frontier
   edge and must not be merged with this line under its conflation guard.
2. **Conjugation ordering `sigma = E^{-1} star X star E`.** Rejected: `E star X star
   E^{-1}`, which yields `b = A + partial G` and contradicts appH L3565 (control C3).
3. **Propose a manuscript insertion, unlike 339 which proposed a by-slug record only.**
   Reason: 339 refined one ingredient of a construction that remained first-order in the
   symbol, so a sentence could have read as closure-by-scope. This package determines a
   coefficient the corpus explicitly records as a remainder at two places (appH
   L3564-3567, L3645-3646) and adds a dimension statement that bounds the scope of a
   mechanism used to explain a recorded numerical residual. The inserted paragraph carries
   its own scoped closer and states in words what is not extended. Rejected alternative:
   by-slug record only, on the ground that it would leave the determined `O(eps^2)`
   coefficient unrecorded in the manuscript while the corpus continues to say `O(eps^2)`.
   The gatekeeper may downgrade this to a by-slug record; the payload is then simply not
   integrated and nothing in the derivation is affected.
4. **Anchor: before the unique two-line `\paragraph{Missing step.}` stem**, not after the
   orbit-covariance closer. Rejected: anchoring on the one-line stem `\paragraph{Missing
   step.}`, which occurs 9 times (guard X1 fires on it); anchoring inside the
   Darboux-class lift paragraph, which would split an enumerated ingredient list.
5. **Frame the 4D parity result as a scope refinement, not as a correction of an integrated
   claim.** Reason: a live scan found no corpus sentence claiming that evenness in the
   slice coordinate forces the second-order slice coefficient to vanish, and 325 D1 was
   computed in the 2D model. Rejected: filing it under milestone trigger 3 (an accepted
   claim is wrong), which would be inaccurate.
6. **Keep the degree criterion as a necessary condition only.** Rejected: stating it as an
   "if and only if", which the profiles P5 and S6b refute.
7. **Generic symbolic checks over fixed profiles.** S7g and S8d use independent symbolic
   coefficients so the parity statements are not properties of hand-picked profiles.
   Rejected: relying on the fixed profiles alone, after three hypothesis controls
   (`S7h`) initially fired on profiles that were not in fact even in the slice coordinate,
   showing that a fixed-profile check can pass while its hypothesis is false.
8. **Add an explicit non-empty-coefficient guard (S7g0, S8dh0).** Reason: `sp.symbols`
   range parsing silently returned the empty tuple for one coefficient name, which made
   `sum(())` the integer `0` and would have faked a "generic" check. The guard fired first
   as a crash and is now an explicit check.

## Milestone assessment

**Candidate under MILESTONE.md trigger 1, bounded; the gatekeeper decides.** Trigger 1
covers an item that "derives (not assumes) an important remaining step for a problem
required by the current Chapter 17 completion criterion". This package derives, from the
matrix star-conjugation alone and with no new assumption, the `O(eps^2)` symbol coefficient
that the corpus records as a remainder, and with it the exact second-order slice height of
the Darboux-class lift; that is a named remaining step of Problem A route (b) sub-problem 1
("nor orders beyond the first", appH L10137) and of the frontier edge
`A.beyond-first-order-algebra-all-orders`.

The bound, stated plainly: it is **one ingredient (the slice) at one order (two)**, and the
algebra as a whole is still first order. Problem A's target is untouched, missing step (i)
is untouched, and no assumption is discharged. Triggers 2-5 do not apply: the 4D parity
result narrows the scope of a mechanism rather than ruling out a class of routes the
manuscript keeps open (no integrated claim is falsified); no status, priority or completion
label is proposed; no structural change to the NAMCG core and no scope change making a
critical-path dependency optional is proposed. If the gatekeeper judges the derivation of a
previously undetermined corpus remainder plus the rank-two/rank-four parity refinement to
be significant progress rather than a sharpening, trigger 1 applies; if it judges the item
a bounded refinement of a first-order construction, it is routine. I do not assert the
milestone.

## Status-label recommendation

**None.** No status, priority or completion-classification label is added, removed or
changed, in this package or in the proposed manuscript text. The proposed paragraph ends
with the corpus's existing Problem A closer, `Problem~A remains OPEN; its completion
remains PROGRAMME CONDITIONAL.`, which restates appH L16-17 verbatim in substance.

Critical-path set re-derived from the current manuscript (Chapter 17 `sec:ch17-done` and
the problem-ledger appendix): **A, B, C, D1, E, F, G-derived, N**; H, I, J optional within
their stated scopes. Problem A remains OPEN / CRITICAL PATH for the matrix-derived label /
PROGRAMME CONDITIONAL. Missing step (i) remains OPEN and gated by Problem A.

## Author decision needed

**None.** No decision changes a label, a scope statement, a core definition or an
assumption. The only discretionary choice this package makes that the orchestrator might
want to revisit is Decision 3 (propose an insertion rather than a by-slug record); if the
orchestrator or gatekeeper prefers the 339 pattern, the payload is simply not integrated
and the derivation stands as a by-slug record.

## Remaining open step

To close the original target — Problem A route (b) sub-problem 1, "constructing that algebra
on nonconstant backgrounds, with its slice, canonical momenta, state and centre" beyond
first order — the following remain, in the order the dependency chain runs:

1. **Operator-level second order.** Replace the symbol statement by the operator statement
   `J'_mu = sigma^mu(J^Y)` together with the corpus Moyal remainder `(J-M)_{sigma^mu}`
   (appH L2283-2287 exact for degree `<= 2`, L2474-2477 exact for degree `<= 3`). Since
   `deg h <= deg A + deg G - 2`, this is exact in the regime `deg A + deg G <= 5`; beyond
   it the remainder is only its first term. This is the step that would turn the derived
   symbol into a derived operator identity.
2. **Second-order cut** (avenue 2): the boundary-transport formula at appH L3577-3588 is
   first order, and the missing-step (i) cut/`partial M` identification consumes the cut.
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

**Scope limits that must not be exceeded in review or in any integrated text.**

- The result is about the **symbol** of the dressed coordinate matrices to `O(eps^2)`. It is
  **not** a second-order construction of the algebra: the cut, the momenta, the state and
  the centre are first order only. Do not read the inserted paragraph as extending them.
- Do not assert `h = 0`, nor that the background perturbation is exactly linear in `eps`.
  Counterexamples are verified (C12), including one with `R = 0`.
- Do not assert that the 325 D1 numerical result is affected. D1 was computed in the 2D
  model (`theta_0^{12} = 1`, 325 proposal-r1 L242-247) and is untouched; the 4D result
  bounds the *explanation* of its `eps^3` scaling, not its numerics.
- Do not merge object (a) (route-(b) dressed tuple, this package) with object (b) (the
  route-(a) Theta error control) under the frontier edge's conflation guard.
- The degree criterion is necessary, not sufficient. Do not state it as an equivalence.
- The 2D parity theorem's hypothesis is evenness of `G` **and of the `theta_0`-partner
  component `A_{s-bar}`** in the slice coordinate; `A_s` is irrelevant to `h^s` (S7d). Do
  not state the hypothesis as "all components even" — that stronger form is not needed and
  was not what the checks established.
- The claim "the exact slice is `O(eps^3)` for even data" holds in the rank-two model. In
  4D it fails. Do not generalise it.

**What to re-check.**

1. Step 1 (conventions) and control C3: the conjugation ordering is the load-bearing
   convention choice. If the gatekeeper reads appH L2650 and L3565 as supporting the
   opposite ordering, formula (3.1) changes sign in its first term and the whole package
   must be re-derived.
2. Step 2 (the star-conjugation expansion) and the discarding of the `O(eps)` part of
   `[G,X]` in the `(eps^2/2)` term — that is where a factor could be lost.
3. Step 6 (the 2D parity proof), in particular the slot-counting parity argument and its
   4D failure mode; and the generic checks S7g / S8d, whose coefficient sets are built from
   even monomials only.
4. The hand values quoted in the reproduction pack (S5, S6c, S7n, S7d, S8c, S8e, C1, C2,
   G1). Each is independently computable from the formulas in Steps 3-6.
5. The splice: PRE pin `359c2219...` / 1,827,474 B, anchor uniqueness (count 1 at line
   3702), POST = PRE + INS exactly, and the certificate's zero Overfull `\hbox` above 2pt.
6. Non-duplication against 339 (which proposed no manuscript edit and is not integrated)
   and against 331/332 (induced density, a different order). This package does not repeat
   the 339 derivation; it determines the term 339 left open.

**Known limitations of the verification.** The 4D generic check S8d is restricted to
degree `<= 2` data, where every Moyal tail vanishes by the degree criterion; the
degree-`>= 3` 4D regime is covered only by three fixed profiles. The 2D generic check S7g
is restricted to degree `<= 4`. Neither restriction affects the statements proved in Steps
6, but a stronger generic statement at higher degree is not established here. The
`diag_340_r1.py` script loads lines 1-203 of `verify_340_r1.py` by `exec`; if the helper
block is reorganised, the diagnostic breaks (it checks no claim and can be dropped).