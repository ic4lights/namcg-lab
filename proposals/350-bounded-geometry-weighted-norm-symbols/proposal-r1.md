# Proposal 350-bounded-geometry-weighted-norm-symbols, round 1

## Result

Dispatched target: avenue 1 of the round-3 granting review of package 349, the
**bounded-geometry / weighted-norm symbol class**, on the head edge
`A.beyond-first-order-algebra-all-orders`. Two results, one positive and one
bounded negative, both stated with their exact hypothesis classes.

**Positive (established, exact, machine-verified).** *Exact hypothesis class:*
the constant-`\theta_0` Darboux class, Euclidean section,
`w=\mathrm{diag}(w_0,\dots,w_3)>0`, `\xi=1`, dressing `a` of total degree at
most two in `y` (so `Da` affine), the exact Moyal truncation at `n_{\max}=2`,
and the **scalar reduction with the label index frozen at 3** -- a restriction
of the label-indexed corpus record at appH L4199-4201, disclosed in §1 and in
group G, and the same restriction packages 348 and 349 used. With the Jacobian
`Da(y)` allowed to depend on `y`:

1. **The recorded multiplier survives as the principal symbol.**
   `\sigma_{P_X}(y,k)=k^{T}M_\epsilon(y)k+\mathrm i\,Q(y,k)` with
   `M_\epsilon(y)=B_\epsilon(y)^{T}wB_\epsilon(y)`,
   `B_\epsilon(y)=(\mathbf 1+\epsilon Da(y))\theta_0`, and `M_1,M_2` the corpus
   forms at appH L4392-4395 evaluated at `Da(y)`. The remainder `Q` has real
   coefficients and degree at most one in `k` and at most one in `y`, hence is
   strictly subprincipal against the degree-two principal part; `Q\equiv 0`
   identically on the affine subclass, which is why the corpus plane-wave
   reduction at appH L4389-4399 is exact only there.
2. **The subprincipal remainder of `P_1` is explicit**, built only from the
   dressing Hessian and the corpus sandwich (group B4, residual exactly 0).
3. **Positivity becomes pointwise, with no smallness of `\epsilon`.** The
   congruence `k^{T}M_\epsilon(y)k=\sum_l w_l[B_\epsilon(y)k]_l^{2}` holds
   identically, and `\det M_\epsilon(y)=\det(\theta_0)^{2}\det(w)
   \det(\mathbf 1+\epsilon Da(y))^{2}` identically, with
   `\det(\theta_0)^{2}\det(w)=3/2>0`. Hence the real part of `\sigma_{P_X}` is
   positive for every `k\ne0` at every `y` **exactly when**
   `\det(\mathbf 1+\epsilon Da(y))\ne0` at every `y`. The corpus determinant
   condition at appH L4415-4422 is a single scalar on a constant `Da`; on the
   wider class it is a family of pointwise conditions, and the strengthening is
   **not inherited**: a witness is given whose determinant vanishes on the
   hyperplane `y_0=1/(4\epsilon)` for every `\epsilon>-1`, so it can fail at
   some `y` and hold at others.
4. **The uniform convergence clause is lost on the wider class.** `Da(y)` affine
   makes `M_1(y)` affine and `M_2(y)` quadratic, both non-constant (exact), and
   the Euler-extracted leading parts are nonzero of degree exactly 1 and 2.
   Hence the corpus spectral data `\pi_i(\nu)=\nu^{T}M_i\nu`,
   `S_i=\max_{|\nu|=1}|\pi_i(\nu)|` of appH L4386 must be rebuilt as
   `\pi_i(y,\nu)`, `S_i(y)`, and they are unbounded in `|y|`. The recorded
   sufficient criterion `\epsilon S_1+\epsilon^2S_2<\lambda_{\min}(K_w)` at
   appH L4428-4436 therefore **cannot hold uniformly on `\mathbb R^4`** for any
   `\epsilon\ne0` once `Da` is non-constant. What survives is its pointwise
   form. The criterion is sufficient and was derived under constant `Da` where
   the plane-wave reduction is exact, so its failure here asserts **no
   divergence of the resolvent**.
5. **What the weighted class does buy is sharp.** `\sigma_{P_1}` has degree two
   in `k`, degree exactly one in `y` and vanishing second `y`-derivatives, so
   `P_1\in\mathrm{sg}^{2,1}` and `P_0^{-1}P_1` maps `H^{s,r}\to H^{s,r-1}` for
   every `s`; `P_2\in\mathrm{sg}^{0,2}` maps `H^{s,r}\to H^{s,r-2}`. The
   perturbation loses exactly one power of weight in every norm of the scale.

**Bounded negative, OUTSIDE the barred class (new scope).** The weighted-norm
reading of avenue 1 does **not** admit the operator-norm Neumann criterion.

*Exact hypothesis class.* Constant-`\theta_0` Darboux class, Euclidean section,
`w=\mathrm{diag}(w_0,\dots,w_3)>0`, `\xi=1`, dressing of degree at most two in
`y`, the scalar reduction with the label index frozen at 3,
`P_X=P_0+\epsilon P_1+\epsilon^2P_2` with `P_0=\sum_l w_l\,\mathrm{ad}^2_{y^l}`
as free part, `D_v\phi\ne0` for the chosen `v`, and a weight `u>0` whose
translation action on the weighted norm is **a scalar independent of the shape**,
`\|u(\cdot+tv)\psi\|=\lambda(t)N(\psi)`. Then
`\|P_1\phi_t\|_u\ge\lambda(t)[tN(D_v\phi)-N(P_1\phi)]` while
`\|P_0\phi_t\|_u=\lambda(t)N(P_0\phi)`, so the ratio grows without bound in `t`
and `P_1` admits no finite relative bound: **the Lemma C obstruction is
weight-invariant under this class**, and the unweighted `L^2` of the barred
class is its trivial member. The zero-mode hypothesis `\hat\phi(0)=0` of the
barred class is **not** consumed: the statement is about the ratio
`\|P_1\phi_t\|_u/\|P_0\phi_t\|_u`, not about `T_1`, so it holds with or
without it. Lemma B of package 349, which does use `\hat\phi(0)=0`, is neither
re-derived nor extended.

*Verified members.* `u=\exp(-\rho\cdot y)` factorizes exactly (shape-ratio
spread `2.22\times10^{-16}`); `u=\langle y\rangle^{-\sigma}` factorizes only
asymptotically (spread `5.06\times10^{-1}` over `t=0..2` falling to
`8.06\times10^{-2}` over `t=4..6`, a decay by 6.3). The proposition is stated
in the asymptotic form for the polynomial case, not as an exact identity.

*What it does not cover.* Weights whose translation action does not factorize;
avenue 2 (a change of space, e.g. modulation-space norms); avenue 3 (a different
free part, or no Neumann series); avenue 4 (a weaker topology). None of these is
touched. **No status, priority or completion label changes.** Problem A remains
OPEN, CRITICAL PATH for the matrix-derived label, PROGRAMME CONDITIONAL.

**Adverse scout evidence: it SURVIVES and is not defeated by anything here.**
`reports/sme-scout-20270101-0924.md` L108 records "no verified theorem stating
that 'bounded derivatives plus a weight' is sufficient for a Neumann or parametrix
construction where the operator norm is not", and L162 records that the named
relaxation "is a hypothesis that the literature *does* use (B4) and that NAMCG's
`\sigma_{P_1}` *does* satisfy, but no verified theorem turns it into a convergent
resolvent series". Nothing derived in this package produces a convergent
resolvent series. What survives of the avenue is narrower but real: item 5 above
is derivation-grade data of exactly the kind the scout's own recommended
combination (A1/A2 as an existence-and-Fredholmness statement plus C2 as the
analyticity step, L162) would consume, and item 3 replaces a constant-`Da`
scalar condition with a pointwise one on a strictly wider class at no cost in
`\epsilon`.

## Target and status

- **Problem:** A, the infrared dictionary, `sec:status-A` (defined at
  `chapters/appH-microscopic-proofs.tex:13`).
- **Route:** route (b) sub-problem 1, head edge
  `A.beyond-first-order-algebra-all-orders`.
- **Live status, read from the source, not from a frontier record:**
  `chapters/appH-microscopic-proofs.tex` L16 and the package-349 payload closer
  at L4592-4594 both record **Status: OPEN. Priority: CRITICAL PATH for the
  matrix-derived label. Completion: PROGRAMME CONDITIONAL.** No discrepancy
  between the two.
- **Original target:** derive Assumption~\ref{ass:dictionary} from the matrix
  model specifying the Hilbert space, the Weyl map, the continuum limit and the
  error at each order in `\Theta`; or re-derive the other critical-path chains
  without it.
- **Dependencies:** the state clause beyond the affine subclass; convergence of
  the `\epsilon`-recursion beyond the affine subclass; the Presentation-A algebra
  as an operator algebra; the algebraic inclusion generated by `K_0`; the
  identification sub-problem; the centre beyond first order; the dynamical
  continuum limit; `ass:dictionary` itself.
- **Classification: PROGRAMME-CONDITIONAL.** Nothing here closes any dependency.
- **Critical-path set re-derived from the live sources** (appH L13-24 ledger
  label and the Chapter 17 criterion): A, B, C, D1, E, F, G-derived and N
  required; H, I and J optional within their stated scopes. This matches
  `review-r3.md` L204 and CLAUDE.md hard rule 1.

## Source reading

**Digest + targeted reads.** `scratch/digest.md` was CURRENT and compact (30
lines, head `2910fa5c769392d399e731be1487018fe103e338`, chapters-hash
`b6c518b70917d862`, 30 files, `dirty-chapters: no`), so no dirty-chapters
full-scan trigger applies and no full scan is claimed. Read in full: `CLAUDE.md`;
`proposals/349-operator-side-link-state-clause/review-r3.md` (253 lines);
`MILESTONE.md`. Read in the stated ranges: `chapters/appH-microscopic-proofs.tex`
L4165-4264, L4360-4519, L4518-4657 and L4380-4439 re-read live this round;
`chapters/appH-microscopic-proofs.tex` L4466-4475 and L4586-4600 re-read live
this round; `proposals/348-a-state-clause-resolvent-convergence/review-r2.md`
L55-110; `reports/ledger.md` L11297-11341; `reports/sme-scout-20270101-0924.md`
L80-178. `reports/graph/frontier.yaml` was read by key extraction only
(`bounded_negative_class_post349diff`, `avenue_lists_post349diff`,
`next_candidate_proposal_350_post349diff`); the file is 6.6 MB and was **not**
read whole. No file was unreadable. Label index run for `ass:dictionary`
(defined `chapters/ch03-matrix-action.tex:362`) and `sec:status-A` (defined
`chapters/appH-microscopic-proofs.tex:13`); no duplicate definitions found.

## Research and reasoning

### 0. The barred class, and what is not re-derived here

The barred class is quoted verbatim from `review-r3.md` L183 and reproduced in
`reports/graph/frontier.yaml` key `bounded_negative_class_post349diff`: constant
`\theta_0` Darboux class, Euclidean section, `w>0`, `\xi=1`, dressing of degree
at most two in `y`, the scalar reduction with the label index frozen, symbols
with `\hat\phi(0)=0`, **unweighted** `L^2(\mathbb R^4,dy)`, `P_X=P_0+\epsilon
P_1+\epsilon^2P_2` with `P_0=\sum_l w_l\mathrm{ad}^2_{y^l}`, and `D_v\phi\ne0`.
The no-go at L200 is that within that class the relative-boundedness hypothesis
is unavailable for this decomposition and the operator-norm Neumann criterion
fails for every `\epsilon\ne0` whenever `Q_{vv}\phi\ne0`.

**Not re-derived, and not claimed to be wrong:** the operator-norm Neumann
criterion's unavailability recorded at appH L4472-4473, which the package-348
paragraph states and which the 349 payload qualified at L4565-4567 (the
`Q_{vv}\phi\ne0` qualifier) and separated at L4574-4576. The gatekeeper
adjudicated the older paragraph as standing at `review-r3.md` L223. This
package neither re-derives that availability as new nor disputes it.

What this package changes is the **norm**, which is avenue 1's own axis and
outside the barred class's unweighted-`L^2` hypothesis, and the **dressing
degree hypothesis is kept at two** so that the exact Moyal truncation survives.

### 1. Setup, and the scalar reduction disclosed

`P_X=P_0+\epsilon P_1+\epsilon^2P_2`, `P_0=\sum_l w_l\,\mathrm{ad}^2_{y^l}`,
`w=\mathrm{diag}(1/2,1,3/2,2)`, `\theta_0^{01}=\theta_0^{23}=1`, Moyal truncation
at `n_{\max}=2`. The corpus record is **label-indexed**: the `P_1` `c`-term at
appH L4199-4201 is
`-2\mathrm i\sum_l w_l[(\theta_0^{T}F\theta_0)^{lk},\phi_l]_\star` with the
sandwich carrying the label `k` of the output and the field the label `l`, so the
index does not drop out. Every computation in this pack uses the **scalar
reduction with the label frozen at 3**, one scalar field in both slots. That is a
restriction of the recorded operator, disclosed here and in group G of the
verification pack, and it is the same restriction packages 348 and 349 used. The
positive results 1-5 below are statements about that restriction.

### 2. The principal-symbol identity (result 1, 2)

For a dressing `a` of degree at most two the star commutator truncates exactly
(`[f,g]_\star` has degree `\deg f+\deg g-1`), so `P_1` and `P_2` are
differential operators of order two and one with polynomial coefficients, and
`\sigma_{P_X}(y,k)` is a polynomial in `(y,k)` of degree at most two in `k`.
Writing `B_\epsilon(y)=(\mathbf 1+\epsilon Da(y))\theta_0` and expanding, the
`k`-quadratic part of `\sigma_{P_X}` collects into
`k^{T}\theta_0^{T}(\mathbf 1+\epsilon Da)^{T}w(\mathbf 1+\epsilon Da)\theta_0 k`
**identically in `y`**, and everything left over is linear in `k`. The residual
is exactly `\mathrm i` times a real-coefficient polynomial: verified by a
structural real/imaginary split (no substitution, no tolerance), on three
quadratic witnesses each containing mixed quadratic, linear and constant parts.
On the affine subclass the residual vanishes identically, which reproduces
appH L4397-4399 exactly (group A, three witnesses, residual 0) and is the
machine check that the machinery is the corpus's.

The explicit remainder of `P_1` (group B4, residual exactly 0) is

`Q_1(y,k)=-\sum_l w_l(\theta_0H^l\theta_0k)_l
+2\sum_l w_l\langle\nabla(\theta_0^{T}F\theta_0)^{l3},\theta_0k\rangle`,

with `H^l=\partial^2a^l/\partial y\,\partial y`. Its `y`-degree is 0 and its
`k`-degree is 1, consistent with `\sigma_{P_1}` having `y`-degree exactly 1.

A control (B-CTRL) records that the class boundary is real: a cubic term puts
the dressing outside degree two and the `n=3` Moyal term survives, so the
truncation every identity above rests on fails there.

### 3. Pointwise positivity (result 3)

`M_\epsilon(y)=B_\epsilon(y)^{T}wB_\epsilon(y)` with `w>0` diagonal gives the
congruence `k^{T}M_\epsilon(y)k=\sum_lw_l[B_\epsilon(y)k]_l^{2}`, verified
identically on six witnesses (group C1). Taking determinants and using
`\det B_\epsilon(y)=\det(\theta_0)\det(\mathbf 1+\epsilon Da(y))` gives
`\det M_\epsilon(y)=\det(\theta_0)^{2}\det(w)\det(\mathbf 1+\epsilon Da(y))^{2}`,
verified with residual exactly 0 and `\det(\theta_0)^{2}\det(w)=3/2>0`. Since
`w` is positive definite, `M_\epsilon(y)>0` exactly when
`B_\epsilon(y)` is invertible, i.e. exactly when
`\det(\mathbf 1+\epsilon Da(y))\ne0`. A numeric control on 300 random `(y,k)`
pairs at `\epsilon=0.3` records 300 positive, 0 non-positive, 0 disagreements
with the determinant test (group C2b).

The hyperplane witness `a^0=-2y_0^{2}`, `a^l=y_l` gives
`B_\epsilon`-congruent ` \mathbf 1+\epsilon Da=\mathrm{diag}(1-4\epsilon y_0,
1+\epsilon,1+\epsilon,1+\epsilon)`, so
`\det(\mathbf 1+\epsilon Da)=(1-4\epsilon y_0)(1+\epsilon)^{3}`, which vanishes
on `y_0=1/(4\epsilon)`. Symbolic factorisation confirms
`-(\epsilon+1)^{3}(4\epsilon y_0-1)`. Control C-CTRL records that on the affine
subclass the same determinant is `y`-independent, so the strengthening from one
scalar to a family of pointwise conditions is not inherited.

### 4. The uniform convergence clause (result 4)

This is the piece with the sharpest consequence for the named missing step. The
corpus criterion at appH L4428-4436 is built from two **scalars** `S_1,S_2`. On
the wider class the same construction needs `M_1(y),M_2(y)`, and:

- `Da(y)` is affine (degree-`\le2` dressing), so `M_1(y)` is affine and
  `M_2(y)` is quadratic in `y` (exact, group I1, measured degrees 1 and 2, both
  non-constant on all three witnesses);
- Euler extraction confirms the leading parts are genuinely there:
  `M_1-L_1` is `y`-independent with `L_1\ne0` of degree exactly 1, and
  `M_2-\tfrac12L_2` has degree at most 1 with `L_2\ne0` of degree exactly 2
  (exact, group I3a);
- numerically, the offset-corrected `S_1(Ru)/R` and `S_2(Ru)/R^2` agree between
  `R=12` and `R=16` to within the 20 per cent band on all three witnesses, and
  both increase strictly (group I3c).

Hence `S_1(y),S_2(y)` are unbounded, and with `\lambda_{\min}(K_w)=0.5`
(measured) the corpus sufficient quantity already exceeds
`\lambda_{\min}(K_w)` at `|y|=2` for `\epsilon=3/10` on two witnesses and at
`|y|=0` on the third (group I4). **The uniform clause is lost.**

Two limits on this statement must be carried with it. First, the criterion is
**sufficient**, not necessary, so its failure is not a divergence statement --
the same discipline appH L4565-4567 already applies to the Neumann criterion.
Second, the criterion was derived under constant `Da` where the plane-wave
reduction is exact; on the wider class the reduction is not exact (result 1's
`Q\ne0`), so the criterion was never directly applicable there. What result 4
says is precisely that **widening the class does not carry the uniform clause
over**, which is the statement a future package needs in order not to repeat the
attempt.

Control I-CTRL: on all three affine witnesses `M_1,M_2` are `y`-independent, so
the corpus scalars stand and the uniform criterion is available for small
`\epsilon`. The corpus record is untouched.

### 5. The Shubin scale (result 5)

`\sigma_{P_1}` has `k`-degree 2, `y`-degree exactly 1, and every second
`y`-derivative identically zero (group D1, re-stating the recorded fact at
appH L4515 and 349 group B1, **not** re-derived as new). Hence `P_1` lies in the
Shubin class `\mathrm{sg}^{2,1}`, and the composition symbol
`\sigma_{P_1}/L` of appH L4466-4468 has numerator `k`-degree `\le2`,
`y`-degree `\le1` over denominator `k`-degree 2, so `T_1=P_0^{-1}P_1\in
\mathrm{sg}^{0,1}` maps `H^{s,r}\to H^{s,r-1}` for every `s`. Likewise
`P_2\in\mathrm{sg}^{0,2}` maps `H^{s,r}\to H^{s,r-2}`. Control D-CTRL: the
`y`-gradient of `\sigma_{P_1}` is nonzero, so the weight loss is exactly one
power and the scale shift is sharp.

This is the honest positive content of the bounded-derivative hypothesis: it is
**satisfied** by `\sigma_{P_1}` on the whole degree-`\le2` class, and it buys a
sharp scale shift. It does not buy a convergent series.

### 6. The weighted-norm bounded negative

Lemma A of package 349 gives the translation identity
`P_1\phi_t=(P_1\phi+tD_v\phi)_t` **exactly**, with no inequality beyond the
triangle inequality, and Lemma C shows `P_1` admits no finite relative bound on
unweighted `L^2` whenever `D_v\phi\ne0`. Lemma C consumes the `L^2` inner
product only through the norms. Suppose a weight `u>0` makes translation act by
a shape-independent scalar, `\|u(\cdot+tv)\psi\|=\lambda(t)N(\psi)`. Then for
the Lemma C concentration sequence `\phi_t=\phi(\cdot+tv)`,

`\|P_1\phi_t\|_u=\|u(\cdot+tv)(P_1\phi+tD_v\phi)\|
 \ge\lambda(t)\bigl[tN(D_v\phi)-N(P_1\phi)\bigr]`,

while `P_0` is constant-coefficient so `P_0\phi_t=(P_0\phi)_t` and
`\|P_0\phi_t\|_u=\lambda(t)N(P_0\phi)`. The common factor `\lambda(t)` cancels
in the ratio, which therefore grows without bound in `t` at the same rate as in
the unweighted case. **The obstruction is a property of the decomposition and
the concentration sequence, not of the norm**, and no factorizing weight removes
it.

The hypothesis has two verified members and one disclosed limitation. Exponential
weights `u=\exp(-\rho\cdot y)` satisfy `u(y+tv)=u(y)u(tv)` exactly, so
factorization is an identity (measured spread `2.22\times10^{-16}` on two
Schwartz shapes over `t=0..6`). Polynomial weights `u=\langle y\rangle^{-\sigma}`
do **not** factorize exactly: the shape ratio has spread `5.06\times10^{-1}` over
`t=0..2` and `8.06\times10^{-2}` over `t=4..6`, decaying by 6.3, so the
hypothesis holds only asymptotically, for `t` large enough that the support of
`\chi` lies inside `\{|z|\le|tv|/2\}`. The proposition is stated in that
asymptotic form and the payload says so.

The numerical witness (group E) measures
`\|P_1\phi_t\|_u/\|P_0\phi_t\|_u` on a `33^4` grid over `[-12,12]^4` for five
weights and `t=0,\dots,6`. All five increase strictly: `u\equiv1` from 5.172 to
6.674 (+29.0 per cent), `\langle y\rangle^{-1}` +39.9 per cent,
`\langle y\rangle^{-2}` +56.8 per cent, `\exp(-0.3y_0)` +29.2 per cent,
`\exp(-0.3|y|)` +37.9 per cent. The growth is **linear in `t`**, as Lemma C's
bound predicts, not the factorial or exponential growth a divergence statement
would need, and over seven sampled `t` it is modest by construction; the
thresholds in the pack are set to what the witness actually supports. Controls:
on the same grid, same norm and same operators the affine subclass dressing makes
the ratio drift by `1.67\times10^{-6}` relative, so the growth is caused by the
non-affine coefficients and not by the weight or the grid; the quadratic
witness's relative growth is `1.7\times10^{5}` times that drift.

### 7. Comparison with the original target

The original target is a derivation of `ass:dictionary` from the matrix model, or
a re-derivation of the other critical-path chains without it. Neither is advanced
to completion. What is advanced is one named missing step -- **convergence of the
`\epsilon`-recursion beyond the affine subclass** -- by three derivation-grade
facts that the next package can consume or avoid: the principal symbol and its
pointwise positivity criterion on the wider class at no cost in `\epsilon`; the
loss of the uniform convergence clause and the reason for it; and the
weight-invariance of the relative-bound obstruction, which closes avenue 1 for
factorizing weights and redirects the remaining effort to avenues 2, 3 and 4.

### 8. Literature checked vs not verified

Checked against the scout report only, and **not independently re-verified
against the primary sources in this round**: Fulsche--van Luijk arXiv:2304.07153
(scout item B4, essential self-adjointness only); Cappiello--Rodino--Toft
(scout item B1, open-problem statement); the Shubin/sg-calculus scale
`H^{s,r}` and `\mathrm{sg}^{m,\mu}` (standard, used here only to state result 5,
which is proved by direct degree counting in the pack and does not depend on
citing a theorem). No new BibTeX entry is proposed, so `scripts/citecheck.py`
was not run. **Every literature claim above is marked "not independently
verified" except the NAMCG-internal ones, which are derived here.**

## Claim classification

| # | Claim | Class |
|---|-------|-------|
| 1 | Principal-symbol identity `\sigma_{P_X}=k^{T}M_\epsilon(y)k+\mathrm iQ`, `\deg_kQ\le1`, `\deg_yQ\le1`, `Q\equiv0` on the affine subclass | **Established** (exact symbolic, 3 witnesses; scalar reduction disclosed) |
| 2 | Explicit `Q_1` from the dressing Hessian and the corpus sandwich | **Established** (residual exactly 0) |
| 3 | Congruence and `\det M_\epsilon(y)=\det(\theta_0)^2\det(w)\det(\mathbf 1+\epsilon Da(y))^2`; positivity iff pointwise non-vanishing | **Established** (identities, residual exactly 0; numeric control 300/300) |
| 4 | Hyperplane witness: the pointwise condition can fail at some `y` and hold at others | **Established** (exact factorization) |
| 5 | `M_1` affine, `M_2` quadratic, leading parts nonzero; `S_i(y)` unbounded | **Established** (exact degree + Euler extraction; numeric homogeneity) |
| 6 | The corpus uniform criterion cannot hold uniformly on `\mathbb R^4` for `\epsilon\ne0` on the wider class | **Conditional** -- conditional on the criterion being read as a uniform statement, and on `Da` non-constant. It is a statement about sufficiency, not a divergence claim |
| 7 | `P_1\in\mathrm{sg}^{2,1}`, `T_1:H^{s,r}\to H^{s,r-1}`, `P_2\in\mathrm{sg}^{0,2}` | **Established** by direct degree counting; the *naming* of the scale is conventional |
| 8 | Weight-invariance of the Lemma C obstruction for factorizing weights | **Established as a proposition** under the stated hypothesis; the exponential member is numerically exact, the polynomial member asymptotic |
| 9 | The bounded-geometry hypothesis is satisfied by `\sigma_{P_1}` | **Established** for `\sigma_{P_1}` in the Shubin scale; **not** a claim about every symbol the hypothesis might range over |
| 10 | "No convergent resolvent series is produced" | **Established as an absence** -- nothing in this package derives one; the scout's negative literature finding survives |
| 11 | The corpus records at appH L4389-4440 restricted to the affine subclass | **Established** (read live); the scalar reduction restriction is **disclosed**, not derived |
| 12 | Fulsche--van Luijk / sg-calculus literature characterisations | **Not independently verified** this round |

## Proposed changes

One insertion, one file, no deletions, no status text touched.

**File:** `chapters/appH-microscopic-proofs.tex`

**Anchor** (occurs exactly once, verified by search): the opening of the
paragraph at L4477,

> `These are statements within the affine dressing subclass of the`

**Boundary.** The payload is spliced **before** that anchor, i.e. immediately
after the blank line at L4476, which follows the sentence

> `norms, recorded here and left open.` (L4475, end of the obstruction paragraph)

**Kept unchanged.** Every sentence of the obstruction paragraph at
L4460-4475, including the named relaxation at L4473-4475 and the clause
`the operator-norm Neumann criterion is unavailable` at L4472-4473. Every
sentence of the 349 payload at L4492-4594, including the closer at L4592-4594
`the bounded-geometry relaxation named above remains open`. Every equation and
clause at L4380-4440. Nothing is replaced; nothing is removed.

**Payload source:** `proposals/350-bounded-geometry-weighted-norm-symbols/payload_src_r1.tex`
(99 lines, 5,245 bytes, sha1 `d35fe7750c969877...`, CRLF, no BOM, max source line
79 characters). `payload_kit.to_crlf_payload` normalizes it to a 101-line,
5,249-byte CRLF payload, sha1 `2870cda4dc220565201c7300d5fd6680f39369f0`. It opens
with `\paragraph{The degree-two dressing class: principal symbol, pointwise
positivity, and the uniform convergence clause.}` and closes with

```latex
This paragraph establishes the principal-symbol identity on the degree-two
class, its explicit subprincipal remainder, the pointwise determinant
criterion, the loss of the uniform convergence clause, the weight-invariance of
the relative-bound obstruction and the Shubin scale shift. It does not supply a
convergent resolvent series, does not establish the state clause beyond the
affine subclass, does not construct the Presentation-A algebra or the algebraic
inclusion generated by \(K_0\), does not address the identification
sub-problem, does not extend the centre beyond first order and derives no
Lorentzian section. The bounded-geometry hypothesis named above is verified for
\(\sigma_{P_1}\) in the Shubin scale and remains open as a route to the
operator-norm Neumann criterion, which the weight-invariance statement above
rules out for every weight whose translation action factorizes. This paragraph
leaves Problem~A OPEN, CRITICAL PATH for the matrix-derived label, and its
completion PROGRAMME CONDITIONAL.
```

**Stale passages elsewhere: none.** The sentence `the bounded-geometry
relaxation named above remains open` at L4592 stays accurate, because this
package resolves the weighted-norm reading only for **factorizing** weights and
leaves the general bounded-geometry hypothesis open. No sentence anywhere in
`chapters/` becomes false as a result of this insertion. This was checked by
reading L4460-4475, L4492-4594 and L4586-4600 live.

**Labels and refs.** The payload introduces **no** `\label` and contains **no**
`\ref` or `\eqref`, so no new label is created and no reference can dangle.
`allow_new_labels=False` is satisfiable.

**Right margin, measured.** No source line exceeds 79 characters, matching the
corpus wrap, and no inline math body exceeds 62 bytes, inside the kit's
`max_inline=90`. Every multi-part formula is a display, and the two that carry
more than one relation use `aligned`, as appH itself does at L800, L1018, L2056
and L3545.

The out-of-repo compile certificate was run in **baseline/post pairs**, because a
box count alone does not say whose box it is:

| run | Overfull hbox total | > 2.0 pt | max | pages |
|-----|--------------------|----------|-----|-------|
| baseline (PRE bytes, no replacement) | 1 | **0** | 0.245 pt | 732 |
| first spliced attempt | 2 | **1 (16.583 pt)** | 16.583 pt | 734 |
| final spliced payload | 1 | **0** | 0.245 pt | 734 |

The first attempt **failed** this rule and the failure is recorded rather than
hidden: the log located it as `Overfull \hbox (16.58263pt too wide) detected at
line 4489`, whose context is `\sigma_{P_X}(y,k)=k^{T}M_\epsilon(y)k+\mathrm i...`,
i.e. the first display, which joined three relations with `\qquad` and `\quad`
in a single `\[\;\]`. A `\qquad` is horizontal space, not a break point, so
the display was one unbreakable hbox. The fix splits it into four displays and
converts the two multi-relation displays to `aligned`. The final payload's
> 2.0 pt list is **empty and identical to the baseline's**; the single
pre-existing 0.245 pt box at line 3205 is not this payload's.

`pdflatex; bibtex; pdflatex; pdflatex` all returned rc 0; undefined citations 0,
undefined references 0, multiply-defined 0; 734 pages. Four PDF text probes each
found exactly once: the paragraph head, the status-line tail, the
weight-invariance sentence and the anchor sentence that follows the insertion.

## Verification scripts

All inside `proposals/350-bounded-geometry-weighted-norm-symbols/`. Every run
used the repository cap wrapper `scripts/run_capped.py`. No repository file
outside this folder was written; the compile certificate builds in a scratch tree
under `%TEMP%` and removes it.

| File | What it does |
|------|--------------|
| `probe_350_symbol.py` | The prototype that confirmed the central hypothesis: on an affine dressing the residual `\sigma_{P_X}-k^{T}M_\epsilon k` carries no `\mathrm i` and vanishes; on a quadratic dressing it carries `\mathrm i`, has `y`-degree 1 and is nonzero. Kept as the record of how the hypothesis was found; it duplicates a little of group B and is **not** part of the pack |
| `verify_350_r1.py` | The pack. 8 groups, 70 checks: **A** machinery validation against the corpus on 3 affine witnesses; **B** the principal-symbol identity on 3 quadratic witnesses plus the explicit `Q_1` and a cubic-boundary control; **C** the congruence, the determinant identity, a numeric positivity/determinant equivalence and the vanishing-determinant witness; **D** the Shubin scale; **E** the weighted-norm witness and the factorization hypothesis; **G** the scalar-reduction disclosure; **H** the corpus pin; **I** the spectral data, the Euler leading-part extraction and the uniform convergence clause |
| `gen_350_r1.py` | `payload_kit` hygiene and canonical splice: pins PRE under the ledger's post-349 sha1 and length, normalizes the payload to CRLF, runs `check_payload` with 22 positive controls, asserts the anchor is unique and preceded by a CRLF blank line, asserts four kept sentences stay unique, splices, checks escape survival, writes `appH-spliced-r1.tex` and prints the PRE/INS/POST report |
| `cert_350_r1.py` | Out-of-repo compile certificate, the pdflatex half of `payload_kit.compile_cert`. `baseline` mode compiles the unmodified PRE tree; the default compiles the spliced tree. The kit's throwaway-repository `git diff --check` step is **deliberately omitted**: this dispatch forbids every git write command and `git init` plus `git commit` in a scratch tree is a write. Its whitespace consequence is covered by the generator's byte-level checks instead |
| `payload_src_r1.tex` | The payload source, 99 lines, CRLF, no BOM, max line 79 |
| `appH-spliced-r1.tex` | The spliced PRE, for the gatekeeper's own compile. 1,885,536 B, 12,013 CRLF, sha1 `5e68dd9d80bbf9fb...` |
| `output_verify_350_r1.txt`, `output_gen_350_r1.txt`, `output_cert_350_r1.txt`, `output_cert350_baseline.txt`, `output_probe_350.txt` | The recorded runs |

### Reproduction pack

Re-run in this order, from the repository root. Every command is capped.

```
cd C:/Users/redgi/Projects/namcg-lab@gpu
python scripts/run_capped.py --timeout 570 -- python -I proposals/350-bounded-geometry-weighted-norm-symbols/verify_350_r1.py
python scripts/run_capped.py --timeout 280 -- python -I proposals/350-bounded-geometry-weighted-norm-symbols/gen_350_r1.py
python scripts/run_capped.py --timeout 280 -- python -I proposals/350-bounded-geometry-weighted-norm-symbols/cert_350_r1.py baseline
python scripts/run_capped.py --timeout 280 -- python -I proposals/350-bounded-geometry-weighted-norm-symbols/cert_350_r1.py
python scripts/run_capped.py --timeout 280 -- python -I proposals/350-bounded-geometry-weighted-norm-symbols/probe_350_symbol.py
```

Expected invariant outputs. The gatekeeper should check these **before**
re-deriving anything.

**verify_350_r1.py** -- `checks: 70   failures: 0`, final line
`VERIFY_350_R1 PASS`, `run_capped: rc=0`.

- **H1 corpus pin** (the pack refuses to run against a moved tree):
  `sha1 09101be1b23e84a3, 1880287 B, 11912 CRLF`, expected
  `09101be1b23e84a354baa252f0316096b93979b5`, the post-349 pin recorded at
  `reports/ledger.md` L11322.
- **H2**: the bytes still carry `bounded-geometry hypothesis` and
  `recorded here and left open`.
- **A4.0-A4.2**: affine symbol residual identically zero against
  `k^{T}M_\epsilon k` with constant `Da`, reproducing appH L4397-4399.
- **A-CTRL**: adding `y_0^2` to a component makes that residual nonzero, so A4
  is not a tautology.
- **B1.\***: `residual carries I: True` and the real part vanishes identically;
  **B2.\***: `deg_k Q = 1, deg_y Q = 1`; **B2b.\***: `Q` nonzero; **B-CTRL**:
  the cubic boundary is real.
- **B4**: `deg_k Q_1 = 1, deg_y Q_1 = 0`, residual exactly 0.
- **C2**: `det M_eps - det(theta_0)^2 det(w) det(1+eps Da)^2 = 0`, and
  `det(theta_0)^2 det(w) = 3/2`. **C2b**: `300 positive, 0 non-positive,
  0 disagreements`. **C3**: `factored = -(eps + 1)**3*(4*eps*y0 - 1)`.
  **C-CTRL**: on the affine subclass the determinant is `y`-independent.
- **D1**: `y`-degree of `\sigma_{P_1}` is exactly 1 with vanishing second
  `y`-derivatives.
- **E1**: all five weights strictly increasing over `t=0..6`, growth 29.0,
  39.9, 56.8, 29.2 and 37.9 per cent for `u=1`, `\langle y\rangle^{-1}`,
  `\langle y\rangle^{-2}`, `\exp(-0.3y_0)`, `\exp(-0.3|y|)`.
- **E2a**: shape-ratio spread `2.22e-16`. **E2b**: spread `5.063e-01` over
  `t=0..2` falling to `8.055e-02` over `t=4..6`, a decay by 6.3.
- **E-CTRL**: affine drift `1.67e-06` relative. **E-CTRL2**: the quadratic
  witness's relative growth is `173958` times that drift.
- **I**: `lambda_min(K_w) = 0.500000`. **I1.\***: `deg_y M_1 = 1, deg_y M_2 = 2`
  with both non-`y`-independent. **I3a.\***: `deg_y L_1 = 1, deg_y L_2 = 2` with
  `M_1-L_1` `y`-independent. **I3c.\***: the offset-corrected `S_1(Ru)/R`
  relative difference between `R=12` and `R=16` is `0.00e+00` on witnesses 0 and
  1 and `8.85e-02` on witness 2; the `S_2(Ru)/R^2` difference is `0.00e+00`,
  `0.00e+00` and `8.28e-04`. All six are inside the 20 per cent band. **I4.\***: the corpus quantity exceeds `lambda_min(K_w)` at `|y|=2`,
  `|y|=2` and `|y|=0`. **I-CTRL.\***: `deg_y M_1 = 0, deg_y M_2 = 0`.

**gen_350_r1.py** -- `payload guards: CLEAN`; all 22 `CTRL-*` lines read
`FIRED` (a `DEAD` control aborts the run); `kept-sentence uniqueness: 4/4
exactly once in PRE`; `escape survival: identical backslash-command multiset
(31 distinct commands)`; and

```
PRE   sha1 09101be1b23e84a354baa252f0316096b93979b5  1880287 B
INS   sha1 2870cda4dc220565201c7300d5fd6680f39369f0  5249 B  CRLF=101
POST  sha1 5e68dd9d80bbf9fbd7120147bc2b0f86c6f0af56  1885536 B
anchor PRE line 4477, POST line 4578
payload POST lines 4477-4577
```

`splice_before` independently asserts `len(POST) == len(PRE) + len(payload)` and
recomputes POST by slicing, so the `+5,249 B` and `+101 CRLF` are checked, not
assumed.

**cert_350_r1.py baseline** -- `Overfull hbox: total 1, > 2.0pt 0, max 0.245pt`,
`732 pages`, `CERT350 BASELINE PASS`, rc 0.

**cert_350_r1.py** (post) -- `replaced chapters\appH-microscopic-proofs.tex:
1880287 B -> 1885536 B`; `rc=[0, 0, 0, 0]`; `undefined citations 0, undefined
references 0, multiply defined 0`; **`Overfull hbox: total 1, > 2.0pt 0,
max 0.245pt`** with the single box `Overfull \hbox (0.24516pt too wide)
detected at line 3205`, which is the baseline's; `734 pages`; all four probes
`1`; `scratch removed: True`; `CERT350 POST PASS`, rc 0. **The payload's verdict
is the equality of the two > 2.0 pt lists, both empty.**

**probe_350_symbol.py** -- `== affine (control)` gives `D has I? False` and
`D == 0 ? True`; `== quadratic` gives `D has I? True`, `deg_y Q = 1`,
`D == 0 ? False`.

**No computation was dropped and none was capped non-terminating.** Measured
wall clocks on this machine: verify 215 s under a 570 s cap, gen 0.3 s, each cert
run 20 s, probe 13 s. No background work is left running; the scratch tree is
removed by the certificate script itself and was confirmed absent
(`scratch removed: True`).

**Machine-load caveat.** Group E's grid is `33^4=1,185,921` points. Earlier runs
of the same script with a `29^4` grid took 145 s. Wall clock is not an invariant;
the check counts, the exact residuals and the sha1 pins are.

**Off-default parameter coverage.** The identity claims in groups A-D are
`\epsilon`-symbolic and hold for every `\epsilon`, but they are proved at the
single weight `w=(1/2,1,3/2,2)` and the scalar reduction. The numeric claims sit
at `\epsilon=0.3` (C2b) and `\epsilon=3/10` (I4). **A second weight and a
second `\epsilon` were not run.** That gap is named in Special instructions for
the gatekeeper rather than papered over.

## Decisions Taken

1. **Keep the dressing degree at two rather than widening it.** The exact Moyal
   truncation is what makes every identity in groups A-C exact, and control
   B-CTRL shows it fails at cubic degree. Widening the degree would trade exact
   identities for asymptotic ones and would not answer avenue 1's question. The
   wider-degree case is recorded as an open relaxation, not attempted.
   *Rejected alternative:* degree-3 dressings with the `n=3` Moyal term retained.
2. **State the weighted-norm result as a proposition about factorizing weights,
   with the polynomial case asymptotic.** The exact factorization holds for
   `u=\exp(-\rho\cdot y)` and only asymptotically for `\langle y\rangle^{-\sigma}`.
   Claiming exactness for the polynomial case would have been false; claiming
   only the exponential case would have under-covered the manuscript's own
   "weighted norms". *Rejected alternatives:* (a) assert exactness for all
   polynomial weights (false, measured spread 0.51 at small `t`); (b) drop the
   polynomial case (would leave the standard pseudodifferential weight unused).
3. **Carry group E's numerical witness with thresholds set to the measured
   growth, and disclose that the growth is linear and modest.** An earlier
   version of the pack asserted a factor-2 growth over `t=0..3` and failed.
   Rather than widen the thresholds to fit, the grid was enlarged to `33^4` over
   `[-12,12]^4` and `t` extended to 6, the thresholds were set to strict
   monotonicity plus a 5 per cent increase, and the message states plainly that
   the growth is linear in `t` and modest over the sampled range. The analytic
   proposition, not the witness, is the load-bearing result.
   *Rejected alternative:* keep the factor-2 threshold and enlarge the grid
   further, which would have cost a run and still been grid-dependent.
4. **Replace the original I3 ratio test with an exact Euler extraction plus an
   offset-corrected homogeneity check.** The first version compared
   `S_j(16)/S_j(8)` against the predictions 2 and 4 but indexed `S_j(6)` by
   mistake, and in any case the spectral radius of an affine matrix function is
   not exactly linear. The exact part (I3a) verifies that the leading homogeneous
   parts are genuinely there; the numeric part (I3c) verifies the offset-corrected
   homogeneity within a 20 per cent band and strict monotonicity.
5. **Report the loss of the uniform convergence clause as conditional, not
   established.** The criterion is sufficient and was derived under constant
   `Da`; its failure on the wider class is a statement about what widens and
   what does not, not a divergence theorem.
6. **Propose no BibTeX entry and run no `citecheck.py`.** Result 5 is proved by
   direct degree counting and does not rest on any cited theorem. The scout's
   literature findings are reported as the scout's, marked not independently
   verified.
7. **Do not touch L4592.** `the bounded-geometry relaxation named above remains
   open` stays accurate because the weighted-norm resolution covers only
   factorizing weights. Editing it would have been a scope change without
   warrant.
8. **Split the overfull display rather than loosen the threshold.** The first
   spliced payload added a 16.583 pt Overfull \hbox where the baseline has none.
   The log located it at POST line 4489, the first display, which joined three
   relations with `\qquad` and `\quad` inside one `\[\;\]`; a `\qquad` is
   horizontal space, not a break point, so the display was a single unbreakable
   hbox. The fix splits it into four displays and converts the two
   multi-relation displays to `aligned`, which appH already uses at L800, L1018,
   L2056 and L3545. The `max_inline` and wrap settings were **not** touched, and
   no formula was shortened or weakened to make the box fit. *Rejected
   alternative:* raise `fail_pt`, which CLAUDE.md forbids without author
   approval and which would have hidden a real defect.
9. **Run the compile certificate as a baseline/post pair.** A post-only box count
   cannot say whose box it is: the first post run reported 1 box over 2 pt and
   only the baseline run (0 boxes over 2 pt, max 0.245 pt) shows the payload
   caused it. Both runs are recorded, and the payload's verdict is stated as the
   equality of the two lists.
10. **Omit the kit's throwaway-repository `git diff --check` step.** This
    dispatch forbids every git write command and `compile_cert` runs `git init`
    and `git commit` in a scratch tree. The pdflatex half was run in full and
    the whitespace consequence is covered by the generator's byte-level checks
    (CRLF-only, no BOM, no trailing whitespace, escape survival) and by the
    22 kit guards. This is a disclosed deviation from the shared-tooling
    preference, made to honour the dispatch constraint.
11. **Freeze the scalar reduction at label 3 and disclose it.** This is the
   restriction packages 348 and 349 used and the corpus record is label-indexed
   (appH L4199-4201). Group G records the disclosure. Widening to the full
   label-indexed operator is recorded as open work, not attempted here.

## Milestone assessment

**Candidate trigger 2**, and the gatekeeper decides.

MILESTONE.md trigger 2 is "establishes a new no-go result that rules out a class
of routes the manuscript currently keeps open". The weight-invariance proposition
is a no-go outside the barred class: it rules out the weighted-norm route to the
operator-norm Neumann criterion for every weight whose translation action
factorizes, which includes exactly the two weight families the manuscript's own
named relaxation at appH L4473-4475 would use, and it closes avenue 1, which
`review-r3.md` L208 ranks "Most promising".

Two limits should be weighed against that reading, and I state them rather than
arguing around them. First, the no-go is scoped to **factorizing** weights and to
the **Neumann-criterion** route; the general bounded-geometry hypothesis is left
open, so the manuscript does not keep *this* route open in full. Second, the
positive results do not derive an important remaining step, so **trigger 1 is
not met**: the state clause, the resolvent convergence beyond the affine
subclass, `ass:dictionary` and every other dependency remain open. Triggers 3, 4
and 5 are not met: no merged claim is found wrong, no label is proposed, and no
core or scope change is proposed.

If the gatekeeper reads the no-go as too narrow for trigger 2, the fallback
reading is a routine item whose value is the redirection: it tells the next
package which of avenues 1-4 are still live and supplies three consumable facts
about the wider class.

## Status-label recommendation

**None.** No status, priority or completion classification is proposed or
changed, in any file. The critical-path set was re-derived from the live sources
(appH L13-24 and the Chapter 17 criterion) and is A, B, C, D1, E, F, G-derived,
N required; H, I, J optional within their stated scopes. It is unchanged by this
package. Problem A remains **Status: OPEN. Priority: CRITICAL PATH for the
matrix-derived label. Completion: PROGRAMME CONDITIONAL.**

## Author decision needed

**None.** Every choice above was routine and is recorded in Decisions Taken. No
core change, no scope change, no label change.

## Remaining open step

To close the original target, one of the following is still required; none is
supplied here.

1. **A derivation of `ass:dictionary` from the matrix model** specifying the
   Hilbert space, the Weyl map, the continuum limit and the error at each order
   in `\Theta` (route (a), the highest-value target and the one the 2026-11-20
   derivation-first directive puts ahead of further edges on the dependent
   problem).
2. **Convergence of the `\epsilon`-recursion beyond the affine subclass.** This
   package narrows what such a derivation must supply: it cannot be the corpus
   uniform criterion (result 4), and it cannot be the operator-norm Neumann
   criterion in any factorizing weighted norm (result 8). It must therefore be
   one of avenue 2 (a change of space, e.g. a modulation-space or FBI-type norm
   whose translation action does not factorize), avenue 3 (a different free part,
   or a parametrix in place of a Neumann series), avenue 4 (a weaker topology,
   sector-wise or strong-operator convergence), or the Kato analyticity route the
   scout identifies at L157 as "the only verified route that would connect
   existence to convergence of the `\epsilon`-recursion".
3. **The state clause beyond the affine subclass**, which result 4 shows cannot
   inherit the corpus criterion verbatim.
4. **The label-indexed version of results 1-5.** Everything here is proved under
   the scalar reduction with the label frozen at 3; the corpus record at
   appH L4199-4201 is label-indexed and the index does not drop out. Whether the
   principal-symbol identity and the pointwise determinant criterion survive the
   full label structure is **unresolved** and is the smallest well-defined
   extension of this package.
5. **Degree above two.** Results 1-5 rest on the exact Moyal truncation at
   `n_{\max}=2`, which control B-CTRL shows fails at cubic degree.

**Ranked, derivation-first.** Item 4 (the label-indexed extension) is the
smallest positive-aimed step that could yield derivation-grade data for item 2's
upstream requirement, because it removes the one restriction this package had to
impose; item 2 via avenue 3 or the Kato route is the next; item 1 is the
highest-value target overall but is a different programme branch. Extending the
no-go to non-factorizing weights is recorded at the bottom of this list and is
**not** proposed as the next package while anything positive-aimed is open: its
only plausible outcome is the same no-go in a further named class.

## Special instructions for the gatekeeper

1. **Scope limits that must not be exceeded.** Do not read result 6 as a
   divergence theorem: the criterion is sufficient and was derived under
   constant `Da`. Do not read result 8 as closing the bounded-geometry
   hypothesis: it covers factorizing weights only, and the payload says so.
   Do not read result 9 as showing the hypothesis is sufficient for anything.
2. **The barred class was not re-attempted.** Please check that no claim in the
   payload or in groups A-I restates the relative-boundedness or
   operator-norm-Neumann unavailability *inside* the declared class as though
   new. Group E's `u\equiv1` row reproduces the barred class's behaviour and is
   labelled "the barred class" for exactly that reason; it is a control on the
   weighted rows, not a re-derivation.
3. **The scalar reduction is a restriction.** Every exact identity in groups A-I
   is proved for the scalar reduction with the label frozen at 3. Please check
   that the payload does not claim the full label-indexed operator. Group G
   records the disclosure and quotes appH L4199-4201.
4. **Re-derive, do not re-run, the three load-bearing identities.** The
   principal-symbol split (result 1), the determinant identity (result 3) and
   the Euler leading-part extraction (result 5) are exact rational computations
   and are the ones worth re-deriving by hand. The numeric groups (C2b, E, I3c)
   are controls.
5. **The parameter coverage has a named gap; please close it or narrow the
   claim.** The pack uses one weight `w=(1/2,1,3/2,2)`, one `\epsilon=3/10` in
   group I and `\epsilon=0.3` in C2b, and the scalar reduction. The identity
   claims in groups A-D are `\epsilon`-symbolic and `w`-symbolic, so results 1-3
   hold for every `\epsilon` and every positive diagonal `w` **as algebraic
   identities**, and the gatekeeper can verify that by re-derivation rather than
   by computation. But no second weight and no second `\epsilon` was run
   numerically. Please either test one off-default weight and one off-default
   `\epsilon` on the determinant identity C2 and the congruence C1, or narrow
   result 3 in the payload to the recorded values. The proposal does not claim
   more than the algebra gives.
6. **The probe script is a prototype, not part of the pack.** It predates
   `verify_350_r1.py` and duplicates a little of group B. It is kept because it
   is the record of how the hypothesis was found.
7. **Nothing outside the proposal folder was written.** No file in `chapters/`,
   `bib/`, `reports/`, `scripts/`, `figs/` or the ledger was created, modified,
   staged or committed. No git write command of any kind was run; the certificate
   script omits the kit's throwaway-repository git step for that reason
   (Decisions Taken item 10). The compile scratch tree is under `%TEMP%`, outside
   the repository, and `cert_350_r1.py` asserts it does not start with the
   repository path before creating it.
8. **The overfull-box failure is on the record.** The first spliced payload
   added a 16.583 pt box over the 2 pt threshold. Please re-run the baseline and
   post certificates and confirm the two > 2.0 pt lists are both empty; do not
   accept the payload on the strength of `CERT350 POST PASS` alone, because that
   line only checks the build and the probes, and the box verdict is the
   **comparison** printed after it.