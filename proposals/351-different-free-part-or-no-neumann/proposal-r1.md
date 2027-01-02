# Proposal 351-different-free-part-or-no-neumann, round 1

Head dispatch: **A DIFFERENT FREE PART, OR NO NEUMANN SERIES** — avenue 3 of the
349 granting review, promoted to head dispatch by the 350 grantor and confirmed
by the post-350diff frontier ranking. The dispatch was explicit that the idea
was not to be taken on trust: "You are not required to take that idea; you are
required to test it against the sources and report honestly." This package tests
it. It does not take it.

## Result

Six statements, each with its exact hypothesis class. Nothing here changes a
status, priority or completion label, and nothing here derives the original
target of Problem A.

**(R1) ESTABLISHED within the declared class — the single hypothesis Lemma C
actually consumes.** The corpus's own recorded reason for the pointwise symbol
of `P_0^{-1}P_1` uses exactly one hypothesis about the free part: that its
symbol is `y`-independent. For every `y`-independent free part the Moyal
corrections to the composition symbol vanish identically, so the composition
symbol of `F^{-1}V` is the pointwise quotient `sigma_{P_X}/f - 1` with no
remainder, and its `y`-dependent part cannot be removed by any choice of `f`,
because `f` divides and does not multiply `y` out. Lemma C's conclusion
therefore re-derives for **every** `y`-independent free part with **no weight
hypothesis at all**. 350's weight-invariance result is the special case in which
the translation action factorizes. Checks C1, C2, CTRL-C1.

**(R2) ESTABLISHED — the re-graded decomposition family is not blocked at the
level of the asymptotic symbol ratio.** For the family `F_t` with symbol
`k^T M_t(y) k`, `M_t = K_w + eps M_1 + t eps^2 M_2`, the perturbation symbol
`sigma_{P_X} - sigma_{F_t} = (1-t) eps^2 k^T M_2(y) k + iQ` is **exact** for
every `t` with no composition remainder, by linearity of the symbol map. The
pointwise ratio tends to `(1-t)/t` as the Jacobian grows, **independently of
`eps`**, and the asymptotic Neumann condition `|(1-t)/t| < 1` holds exactly for
`t > 1/2`. Checks B1, B2, B3, CTRL-B2.

**(R3) ESTABLISHED — two exact obstructions survive on the first branch.**
(i) On the corpus's own recorded witness,
`det(1 + t eps Da) = (1 - 4 t eps y_0)(1 + t eps)^3` vanishes on the hyperplane
`y_0 = 1/(4 t eps)` for **every** `t != 0`; with `w > 0` diagonal, `M_t`
symmetric and `det M_t = det(theta_0)^2 det(w) det(1 + t eps Da)^2`, `M_t` is
positive semi-definite and singular there, so the principal symbol of `F_t`
**degenerates**. Re-grading relocates the determinant zero and never removes
it. (ii) At the natural endpoint `t = 1` the free part **is** the full principal
symbol `k^T M_eps k` of `P_X`, whose reciprocal is the object the state clause
needs. So the first branch trades the relative-bound obstruction for a
circularity at the endpoint, and for `1/2 < t < 1` it is an improvement in the
asymptotic ratio only. Checks B4, CTRL-D0 for the affine contrast.

**(R4) MEASUREMENT, not a theorem and not a no-go — the asymptotic limit is not
the supremum.** Over the sampled ray the sup of `|rho_t|` strictly exceeds the
asymptotic limit in all 8 sampled `(eps, t)` rows, and at `t = 1`, where the
limit is `0` and the asymptotic condition holds with the largest margin, the sup
is already `1.103` (`eps = 1/4`) and `5.279` (`eps = -3/5`). The asymptotic
Neumann condition therefore does **not** by itself yield a pointwise Neumann
condition, and no Neumann series can be read off the limit alone. Scope: one
ray, one sample point, one witness, one dressing. It is not a no-go for the full
symbol and not a proof that no pointwise bound exists. Check B3b.

**(R5) ESTABLISHED — the surviving branch gives exact, derivation-grade data for
a named missing step.** On the degree-at-most-two class `deg_y sigma_{P_X} <= 2`
**exactly**, so every third `y`-derivative vanishes and the Moyal product
truncates at `n = 2` for any second factor: `Op^w(1/sigma_{P_X})` is an **exact**
left parametrix with an explicit remainder `R` and **no asymptotic error**. `R`
is nonzero on the corpus witness (`|R| = 0.0435968` at the sample point) and
identically zero on the affine control, which is the discriminating contrast.
`R`'s denominator has `y`-degree 10, so `R` is not a polynomial in `y`, some
third `y`-derivative of `R` is nonzero, and the iterated parametrix
`q_0 star sum_n (-R)^n` does **not** truncate at any finite `n`. **The
convergence question is RELOCATED, not removed**: the parametrix route converts
Lemma C's relative-bound hypothesis into an explicit rational remainder whose
Moyal powers do not truncate, and the convergence of `sum_n (-R)^n` is the same
kind of question as the convergence of the `eps`-recursion
`Q_n = -Q_0(P_1 Q_{n-1} + P_2 Q_{n-2})` beyond the affine subclass. Checks D1,
D2, D3, CTRL-D0. **No convergence claim is made in either direction.**

**(R6) ESTABLISHED — the degenerate member of the first branch is circular.**
`F = P_X`, `V = 0` makes the Neumann series equal `P_X^{-1}` exactly, so the
resolvent is an **input** to the construction rather than an output. Under hard
rule 3 that is a supplied input and carries no derivation. "Treat the full
`P_X` as the free part" therefore has no non-circular instance within the
declared class. Check C3.

**(R7) SELF-CAUGHT ERROR, recorded rather than hidden.** The first draft of
group D computed the composition symbol with `moyal`, the `Y`-only Moyal product
inherited from the accepted 350 pack, which differentiates **both** factors in
`y`. That is correct for the `y`-function star-commutators that **build** the
operator and is **not** the composition symbol of two phase-space symbols, where
the right factor must be differentiated in `k`. With the wrong product the
corpus-witness remainder came back **identically zero** — the vacuous answer
"`1/sigma` is an exact inverse". It is not: with the corrected product
`moyal_ps` the remainder is nonzero on the corpus witness and zero only on the
affine control. CTRL-C0 and CTRL-D0 are the controls that exclude a silent
revert. A third defect in the same draft (an assertion that the sup is attained
at the largest sampled `y_0`) was falsified by its own run and replaced by the
measurement R4.

**Answer to the dispatch's scout question, plainly.** The adverse scout evidence
**bears on this target only obliquely, and it survived.** The frontier records
this from a source rather than from inference:

`reports/graph/frontier.yaml` L44 - "THE SCOUT EVIDENCE BEARS MORE DIRECTLY ON RANK 4 THAN ON RANK 2, because it is about a WEIGHT and not about a decomposition or a topology, which is one more reason the rank-2 item leads."

The scout's bounded-derivative-plus-weight material is about the **norm** axis,
which 350 narrowed; it is not about the free part or the topology. What **does**
bear on this target is a different pair of scout items, and both are hypothesis
boundaries that constrain how R5 may be used:

`reports/sme-scout-20270101-0924.md` L197 - "Pilipović–Prangoski, arXiv:1904.11065 **[FT]**, Remark 4.7: parametrix constructions require the **strong** uncertainty principle; Fredholmness needs only $\lambda_g\to\infty$. This is a genuine hypothesis-class boundary: NAMCG cannot claim a parametrix from ellipticity alone."

`reports/sme-scout-20270101-0924.md` L196 - "the general expansion is asymptotic, with the explicit warning that one cannot expect $c_d(t)=\sum_j h_{d,j}(t)$."

R5 does **not** claim a parametrix from ellipticity alone: the truncation in D1
is a consequence of `deg_y sigma_{P_X} <= 2`, an exact algebraic fact about the
declared class, not of ellipticity, and the remainder is explicit and nonzero
rather than discarded. R5 also does **not** claim the general asymptotic
expansion: the product truncates, so the remainder is exact. Both scout items
are therefore **consistent with** R5 and neither is contradicted by it. **I have
not independently verified either arXiv record**; the `[FT]` marker is the
scout's own and I did not re-fetch it. The scout's emergence check also survived
and is untouched by this package:

`reports/sme-scout-20270101-0924.md` L243 - "**EMERGENCE-RISK: none.**"

Every construction here is internal operator calculus on the symbol of `P_X` in
the declared class. Nothing introduces a fundamental, non-emergent spacetime or
metric.

**What this package does NOT establish.** It does not establish convergence of
any series, invertibility of `P_X` as an operator, the state clause beyond the
affine subclass, the Presentation-A algebra as an operator algebra, the
algebraic inclusion generated by `K_0`, the identification sub-problem, the
centre beyond first order, a dynamical continuum limit, or `ass:dictionary`.
It does not close the composition-symbol gap the 349 review recorded as
"mitigated, not closed"; R1 generalizes the corpus's composition *reason* along
its single hypothesis and consumes none of that gap.

## Target and status

**Problem.** Problem A, the infrared dictionary, ledger section
`sec:status-A`. Route (b) sub-problem 1, on the head edge
`A.beyond-first-order-algebra-all-orders`.

**Exact current status, read live this pass.**

`chapters/appH-microscopic-proofs.tex` L16-17 - "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

`chapters/ch17-agenda.tex` L388 - "\emph{OPEN; CRITICAL PATH for the matrix-derived label.} A"

`chapters/appH-microscopic-proofs.tex` L4575-4576 - "leaves Problem~A OPEN, CRITICAL PATH for the matrix-derived label, and its completion PROGRAMME CONDITIONAL."

The three sources agree. No discrepancy to flag.

**Original target.**

`chapters/appH-microscopic-proofs.tex` L4698 - "Either route of the Problem~A item of Section~\ref{sec:ch17-done}:"

`chapters/appH-microscopic-proofs.tex` L4704-4706 - "(b)~a re-derivation of the chains of the other critical-path problems without Assumption~\ref{ass:dictionary}. For the chains that use the"

`chapters/appH-microscopic-proofs.tex` L4708-4709 - "includes two sub-problems: constructing that algebra on nonconstant backgrounds, with its slice, canonical momenta, state and centre; and"

**Dependencies.** Problem A is the **upstream gating** problem, not a dependent
one.

`chapters/ch17-agenda.tex` L688-690 - "Problems~A and~E are not placed in this sequence. Each removes a premise (Assumption~\ref{ass:dictionary} and Assumption~\ref{ass:lorentzian}) that several items above use, so"

`chapters/ch17-agenda.tex` L691-693 - "A derivation of B or F that still invokes Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A is."

**The refuted clause, stated so that it is not reused.** The 349 and 350 reviews
both carry, of route (a), the words "per the 2026-11-20 derivation-first
directive it outranks further edges on the dependent problem". That clause is
**refuted** and I do not reuse it:

`reports/run-20270101-1529.md` L276-279 - "makes route (a) and route (b) ALTERNATIVES for discharging the same Problem A item, not a dependency chain. ch17 L688-693, appH L11030-11031 and appH L4618-4621 all make Problem A the UPSTREAM gating problem. Route (a) is not downstream of anything."

Route (a) and route (b) are **alternative branches of the same Problem A item**.
There is no "dependent problem" here. And the Supply verdicts record that none
of route (a)'s five supplies is closed:

`chapters/appH-microscopic-proofs.tex` L4730 - "None of these records closes route~(a) or any part of the missing step: the carrier, a dynamical continuum limit and the kinetic-sign datum all remain missing, and Problem~A remains OPEN."

**The dispatch's target, verbatim from the granting reviews.**

`proposals/349-operator-side-link-state-clause/review-r3.md` L210 - "Treating the full `P_X` as free, or using a parametrix instead of a Neumann series, sidesteps the relative-bound hypothesis entirely."

`proposals/350-bounded-geometry-weighted-norm-symbols/review-r1.md` L102 - "Now the most promising *within-core* relaxation, since the norm axis (avenue 1) is narrowed."

`reports/ledger.md` L11377 - "(2) a different free part or no Neumann series, 349 avenue 3, now the most promising within-core relaxation since the norm axis is narrowed"

**How this package stays outside the three barred classes.**

Barred (i), the 349 bounded-negative class. Its scope is the **decomposition**:

`proposals/349-operator-side-link-state-clause/review-r3.md` L200 - "Within the class above, the analytic-perturbation relative-boundedness hypothesis is unavailable **for this decomposition**, and the operator-norm Neumann criterion fails for every `ε≠0` whenever `Q_vvφ ≠ 0`."

The hypothesis class it covers is exactly the class declared at L183 of the same
review, whose free part is fixed there as `P_0 = Σ_l w_l ad²_{y^l}`. This
package does **not** re-attempt a relative bound inside that class. R1 generalizes
*which hypothesis the argument uses*; R2-R4 change the **free part**; R5 replaces
the **Neumann series**. None of the three re-derives the barred conclusion.

Barred (ii), the weighted-norm route inside the FACTORIZING-WEIGHT subclass,
which 350 closed. Not attempted: no weight is changed here, and R1's statement
is weight-free by construction.

Barred (iii), the 350 grantor's own item 6, marked LEAST PROMISING:

`proposals/350-bounded-geometry-weighted-norm-symbols/review-r1.md` L106 - "least promising as a next package while anything positive-aimed is open; the proposal itself ranks it at the bottom of its list, and its only plausible outcome is the same no-go in a further named class."

Not attempted. R5 is positive-aimed: it produces derivation-grade data (exact
truncation, explicit nonzero remainder, non-truncation of the iteration) that
the missing step "convergence of the `eps`-recursion beyond the affine subclass"
consumes.

The frontier records that this axis is outside the no-go:

`reports/graph/frontier.yaml` L28 - "THE DECOMPOSITION AND THE TOPOLOGY ARE NOT TOUCHED BY THIS NO-GO AT ALL, since the no-go is about the norm and not about the free part or the topology, which is 350 grantor items 2 and 5."

**Classification of this package.** PROGRAMME-CONDITIONAL, as the recorded
completion classification of Problem A. It is a bounded test of one named
relaxation plus one positive-aimed relocation. It is **not** a derivation of the
target and closes nothing (hard rule 3).

## Source reading

**Digest + targeted reads.** Not a full scan. This package changes no
definition, no assumption, no scope statement and no status passage, so protocol
3(c) is not triggered; no manuscript text is edited, so protocol 3(d) is not
triggered.

Read **in full**: `CLAUDE.md`; `scripts/verify_pairs.py`;
`proposals/350-bounded-geometry-weighted-norm-symbols/review-r1.md`;
`reports/run-20270101-1529.md` (Corrections section).

Read in **targeted ranges**: `chapters/appH-microscopic-proofs.tex` L11-18,
L4194-4207, L4404-4411, L4460-4494, L4516-4531, L4560-4579, L4694-4733;
`chapters/ch17-agenda.tex` L386-393, L686-695;
`proposals/349-operator-side-link-state-clause/review-r3.md` L180-189, L198-215;
`reports/sme-scout-20270101-0924.md` L194-199, L243;
`reports/graph/frontier.yaml` (two keys extracted by substring, the file being
6.7 MB); `reports/ledger.md` L11373, L11377.

**Byte and line counts, measured this pass, with the file form stated.** All
counts are on the bytes as they exist on disk; `chapters/` files are **CRLF**.

| file | bytes | sha1 (12) | CRLF | bare LF | BOM |
|---|---|---|---|---|---|
| `chapters/appH-microscopic-proofs.tex` | 1885536 | `5e68dd9d80bb` | 12013 | 0 | no |
| `chapters/ch17-agenda.tex` | 40850 | `6da033e1db39` | 810 | 0 | no |
| `scripts/verify_pairs.py` | 11873 | `eba6dd272beb` | 0 | 275 | no |
| `proposals/349-.../review-r3.md` | 48994 | `95ee329331f0` | 0 | 252 | no |
| `proposals/350-.../review-r1.md` | 24008 | `7852f473b285` | 0 | 122 | no |
| `reports/sme-scout-20270101-0924.md` | 67682 | `2f04e7ef1dc9` | 0 | 271 | no |
| `reports/run-20270101-1529.md` | 14498 | `0419caa37321` | 0 | 294 | no |
| `reports/graph/frontier.yaml` | 6762887 | `7951a6921482` | 0 | 15979 | no |
| `reports/ledger.md` | 1829515 | `8209954e4ddf` | 0 | 11377 | no |

`chapters/appH-microscopic-proofs.tex` matches the pin the dispatch carried
(1885536 B, sha1 `5e68dd9d...`, 12013 CRLF, 0 bare LF, no BOM), so the line
numbers cited above are the live ones. No file was unreadable. The digest was
not relied on for any anchor: every citation in this document was read from the
file itself this pass.

## Research and reasoning

### Conventions

Identical to the class 348/349/350 declared and to the one the accepted 350
payload records:

`chapters/appH-microscopic-proofs.tex` L4480-4483 - "Widen the dressing to every \(a\) of degree at most two in \(y\), so that \(Da(y)\) depends on \(y\), and keep the constant-\(\theta_0\) Darboux class, the Euclidean section, \(w>0\), \(\xi=1\) and the scalar reduction."

`chapters/appH-microscopic-proofs.tex` L4196-4197 - "\(P_X=P_0+\epsilon P_1+\epsilon^2P_2\), with \(P_0=\sum_lw_l\,\mathrm{ad}^2_{y^l}\) and"

`chapters/appH-microscopic-proofs.tex` L4486 - "\sigma_{P_X}(y,k)=k^{T}M_\epsilon(y)\,k+\mathrm i\,Q(y,k),"

The **scalar reduction with the label index frozen** is a hypothesis of this
pack, exactly as in 348/349/350. It appears in no integrated text and is not
claimed as a corpus fact.

Two Moyal products are in play and the distinction is load-bearing, so it is
stated once here. For `y`-functions `f(y)`, `g(y)` the star-commutator that
**builds** the operator differentiates both factors in `y`. For two
**phase-space symbols** `f(y,k)`, `g(y,k)` the composition symbol is
`sum_n (i/2)^n/n! theta^{a_1 b_1}...theta^{a_n b_n} (d_y^{a_1}...d_y^{a_n} f)(d_k^{b_1}...d_k^{b_n} g)`,
with `k`-derivatives on the **right** factor. Group D uses the second; groups A
and the operator construction use the first. Conflating them was the R7 error.

### R1: the single hypothesis Lemma C consumes

`chapters/appH-microscopic-proofs.tex` L4466-4468 - "exactly of degree one in \(y\), and the composition \(P_0^{-1}P_1\) has the pointwise symbol \(\sigma_{P_1}/L\), because \(1/L\) is \(y\)-independent and every Moyal correction vanishes: the symbol is an unbounded polynomial"

The recorded reason has exactly one hypothesis about the free part: `1/L` is
`y`-independent. In the Moyal product above, every term with `n >= 1` carries at
least one `y`-derivative of the left factor, so if `d_y f = 0` the whole series
collapses to the pointwise product `fg`. That is an identity, not an estimate,
and it holds for **every** `y`-independent `f`, not only for `f = L`.

C1 verifies it exactly at off-default weights on the generic mixed dressing, and
verifies the **reversed** order (y-dependent factor on the left) does **not**
vanish — 452 nonzero operations versus 0 — so the vanishing is caused by
`y`-independence and not by an insensitive test.

C2 then reads off the consequence. For a `y`-independent free part with symbol
`f`, the `y`-dependent part of `sigma_{P_X}/f - 1` is
`(k^T(eps M_1 + eps^2 M_2)k + iQ)/f`, a polynomial of degree 2 in `y` that grows
by more than `10^5` from `y_0 = 0` to `y_0 = 1000` at fixed `k != 0`, measured
at **two** off-default weight sets (`5/3, 2, 11/4, 2/3` and `1, 2, 3, 4`) and
**three** `y`-independent free symbols (`L(k) = k^T K_w k`, `k^T diag(w) k`,
`k^T (diag(w) + 1) k`). No `y`-independent `f` removes it: `f` divides the
numerator and does not multiply `y` out.

**Why this matters and what it does not.** It shows 350's weight-invariance
statement is a special case of a strictly more general fact, so the obstruction
is not an artifact of factorizing weights — it is an artifact of the
**decomposition's** `y`-independent free part. It does **not** touch the
non-`y`-independent branch, which is where R2-R5 live, and it does **not** close
the composition-symbol gap.

### R2-R4: the re-graded family

Set `M_t = K_w + eps M_1 + t eps^2 M_2` with `t` a real parameter, `t = 0` the
corpus decomposition and `t = 1` the full principal symbol. Because the symbol
map is linear, `sigma_{P_X} - sigma_{F_t} = (1-t) eps^2 k^T M_2(y) k + iQ`
**exactly**, with no composition remainder — B1 verifies the residual is
identically zero at off-default weights, generic dressing, symbolic `eps` and
symbolic `t`.

For the asymptotics, along the sampled ray `k^T M_2 k` is quadratic in `y_0`,
`k^T M_1 k` is affine and `k^T K_w k` is constant, so the quadratic part
dominates numerator and denominator and **both** the `eps^2` and one power of
`t` cancel:

```
rho_t(y,k) = |(1-t) eps^2 k^T M_2 k + iQ| / |k^T M_t k|  ->  |(1-t)/t|
```

B2 measures this at `y_0 = 1000` for four off-default `t` and two off-default
`eps`. The measured values match the limit:

| `t` | measured `abs(rho)` at `y_0=1000` | `(1-t)/t` |
|---|---|---|
| 1 | 0.005896 | 0 |
| 1/2 | 0.9933 | 1 |
| -2/3 | 2.513 | -2.5 |
| 7/5 | 0.2851 | -0.2857 |

**Two wrong limits were caught by measurement, and this is the part a future
round must not re-derive by hand alone.** An earlier draft carried
`(1-t)/(t^2 eps^2)`; a hand check caught that the `eps^2` cancels. A second
draft then carried `(1-t)/t^2`, which gives the inverse-golden-ratio threshold
`(-1+sqrt 5)/2 = 0.6180339887498949`. The run **refuted it at all four
sampled `t`** — 0.9933 against a predicted 2, 2.513 against 3.75 — because the
denominator `M_t` is linear in `t`, not quadratic. The correct threshold is
`t > 1/2`. CTRL-B2 now excludes both wrong limits by name, so a redraft carrying
either one fails the pack rather than reporting a wrong threshold.

The asymptotic Neumann condition `|(1-t)/t| < 1` holds exactly for `t > 1/2` and
for no `t <= 1/2`, verified at eight sample values including `t = -2, -1/2, 1/4,
1/2` (all false) and `t = 3/4, 1, 2, 7/5` (all true). It is `eps`-independent.

R3(i), B4, generalizes the corpus record from `t = 1` to every `t`:

`chapters/appH-microscopic-proofs.tex` L4523 - "fail at some \(y\) and hold at others. For \(a^0=-2y_0^{2}\) and \(a^l=y_l\),"

`chapters/appH-microscopic-proofs.tex` L4528-4529 - "which vanishes on the hyperplane \(y_0=1/(4\epsilon)\) for every \(\epsilon>-1\)."

The corpus records the `t = 1` case. B4 verifies `det(1 + t eps Da) =
(1 - 4 t eps y_0)(1 + t eps)^3` for **symbolic** `t`, together with `M_t`
symmetric (elementwise, since a Matrix is never `== 0` — a defect the run caught)
and `det M_t = det(theta_0)^2 det(w) det(1 + t eps Da)^2`, the `t`-generalization
of the accepted 350 result 3. With `w > 0` diagonal, `M_t = B_t^T w B_t` is
positive semi-definite, so a vanishing determinant makes `M_t` singular and the
principal symbol of `F_t` degenerates on `y_0 = 1/(4 t eps)` for every `t != 0`.

R3(ii) is the circularity: `t > 1/2` is the admissible range and `t = 1` is its
endpoint, where the free part is `k^T M_eps k` itself.

R4 is the measurement that keeps R2 honest. The asymptotic limit is **not** the
sup over the sampled ray; at `t = 1` the sup exceeds 1 while the limit is 0. So
"the ratio is bounded at infinity" does not license a Neumann series.

### R5: the parametrix branch, and why it relocates rather than removes

`chapters/appH-microscopic-proofs.tex` L4407-4409 - "reproduces the exact Taylor coefficients of \(1/\Pi_X(k)\) in \(\epsilon\) at every order -- extraction is exact, not asymptotic, because \(P_X\) is a polynomial of degree two in \(\epsilon\)."

The corpus records exactness for the affine subclass. D1 establishes the
structural reason on the **wider** class: `deg_y sigma_{P_X} <= 2` exactly on
all three dressings (generic mixed, corpus witness, affine control), so every
third `y`-derivative vanishes and the Moyal product truncates at `n = 2` for any
second factor. The truncation is therefore **exact**, not asymptotic, and the
remainder `R = sigma_{P_X} star (1/sigma_{P_X}) - 1` is an exact remainder.

D2 computes `R` with the corrected product. On the corpus witness `R_1 != 0`,
`R != 0`, `|R| = 0.0435968` and `|R_1| = 0.0388601` at the sample point
(`y = k = 1/3` or `1/2` in all four slots, `eps = 1/4`). On the affine control
`R` is **identically zero**, because there `sigma` is `y`-independent and the
inversion is exact — CTRL-D0 records that the two cases are genuinely different
rather than a property of the machinery.

D3 then shows the iteration does not truncate: `R`'s denominator has `y`-degree
10 and `k`-degree 10 against a numerator of `y`-degree 9, so `R` is not a
polynomial in `y` and some third `y`-derivative of `R` is nonzero. The iterated
parametrix `q_0 star sum_n (-R)^n` therefore involves Moyal products of `R`
whose third-order terms do not vanish, at every order.

**This is the honest positive-aimed content of the package.** It names the
missing step it advances — convergence of the `eps`-recursion beyond the affine
subclass — and it supplies a concrete object for it: an explicit rational
remainder `R`, computed, with a measured size and a measured bidegree, whose
non-truncation is the same obstruction as the `eps`-recursion's. It does **not**
show that `sum_n (-R)^n` converges or diverges. Claiming either would be exactly
the overclaim the dispatch warned against.

### R6: the circular member

C3 records the trivial but load-bearing fact that `F = P_X`, `V = 0` makes the
Neumann series equal `P_X^{-1}`. This is why "treat the full `P_X` as the free
part" cannot be taken as a relaxation: at that member the resolvent is an input.

### Comparison with the original target

The target is a re-derivation of the other critical-path chains without
`ass:dictionary`, and route (b) sub-problem 1 requires the Presentation-A algebra
on nonconstant backgrounds with its slice, canonical momenta, state and centre,
plus an error-controlled identification of the algebraic inclusion generated by
`K_0`. **This package touches neither.** What it does is bound one hypothesis on
the head edge and produce an explicit object for a named missing step. The
integrated text's own list of what the operator-side paragraph does not supply is
the right yardstick, and this package adds nothing to it:

`chapters/appH-microscopic-proofs.tex` L4566-4571 - "It does not supply a convergent resolvent series, does not establish the state clause beyond the affine subclass, does not construct the Presentation-A algebra or the algebraic inclusion generated by \(K_0\), does not address the identification sub-problem, does not extend the centre beyond first order and derives no Lorentzian section."

## Claim classification

| # | claim | class |
|---|---|---|
| R1 | Moyal corrections to `f star g` vanish identically for `y`-independent `f`; the `y`-dependent part of `sigma_{P_X}/f - 1` is a nonconstant polynomial that grows | **established identity/derivation**, within the declared class, scalar reduction frozen |
| R1b | Lemma C's conclusion re-derives for every `y`-independent free part with no weight hypothesis | **conditional** on R1 plus the corpus's own composition reason; it is a generalization of a recorded argument, not a new theorem about operators |
| R2 | `sigma_{P_X} - sigma_{F_t}` is exactly `(1-t) eps^2 k^T M_2 k + iQ`; the ratio tends to `(1-t)/t`, `eps`-independently; the asymptotic Neumann condition holds exactly for `t > 1/2` | **established identity/derivation** for the exact symbol and the threshold; the limit is **verified numerically** at four `t` and two `eps`, not proven as a limit theorem |
| R3(i) | `det(1 + t eps Da) = (1-4t eps y_0)(1+t eps)^3` vanishes for every `t != 0`; `M_t` symmetric; `det M_t = det(theta_0)^2 det(w) det(1+t eps Da)^2`; the principal symbol of `F_t` degenerates on `y_0 = 1/(4 t eps)` | **established identity/derivation**, exact and symbolic; the degeneracy conclusion is on the **corpus witness only** |
| R3(ii) | at `t = 1` the free part is the full principal symbol, so inverting it is circular | **established**, by inspection of the definition of `F_t` |
| R4 | the sup over the sampled ray exceeds the limit and exceeds 1 at `t = 1` | **measurement** on one ray, one sample point, one witness, one dressing. Not a theorem, not a no-go |
| R5a | `deg_y sigma_{P_X} <= 2` exactly and the Moyal product truncates at `n = 2`, so `Op^w(1/sigma)` is an exact left parametrix | **established identity/derivation**, within the declared class |
| R5b | `R` is nonzero on the corpus witness and identically zero on the affine control | **established** for those two dressings; the generic mixed dressing was **not** computed (dropped run, disclosed) |
| R5c | `R` has a `y`-dependent denominator, so the iterated parametrix does not truncate | **established** algebraically for the corpus witness |
| R5d | the convergence question is relocated, not removed | **conjecture/mechanism**, as a reading of R5c; no convergence claim in either direction |
| R6 | `F = P_X, V = 0` makes the Neumann series equal `P_X^{-1}` | **established**, trivially; the rule-3 verdict is a process classification, not mathematics |
| R7 | the `Y`-only product is not the composition symbol of two phase-space symbols | **established**; the vacuous `R = 0` it produced is recorded |
| — | scout items at L196, L197 | **not independently verified** by me; `[FT]` is the scout's marker and I did not re-fetch the arXiv records |
| — | scalar reduction with the label index frozen | **input**, a hypothesis of this pack, in no integrated text |

## Proposed changes

**No manuscript payload is proposed, and no file outside this proposal folder is
touched.** This is a deliberate decision, recorded in Decisions Taken, and it is
not a claim that the result is unworthy of the record.

Reasons. (i) **There is no anchor.** The integrated text names one open
relaxation on this edge and it is the norm axis:

`chapters/appH-microscopic-proofs.tex` L4473-4475 - "The named relaxation is a bounded-geometry hypothesis, symbols with bounded derivatives in weighted norms, recorded here and left open."

A search of `chapters/appH-microscopic-proofs.tex` for `free part`,
`parametrix` and `Neumann series` finds the decomposition axis named **nowhere**
in the Problem A ledger section; `parametrix` occurs only in the heat-kernel and
cone sections. Inserting a paragraph here would therefore **introduce a new
named open route** into the manuscript, which is a scope statement, not a minimal
record, and scope statements are the fundamentality agent's territory. (ii) **The
result is four statements with three scope caveats**, and R2's threshold was
wrong twice before measurement caught it. Compressing that into one insertion at
this round is exactly the compression the size discipline forbids. (iii) The
natural home for a ranked avenue list and its disposition is `proposals/` and the
frontier, where it already is.

**The anchor a future round would use**, if the author wants the decomposition
axis on the record: the passage boundary is the end of the accepted 350 payload
closer.

`chapters/appH-microscopic-proofs.tex` L4571-4574 - "Lorentzian section. The bounded-geometry hypothesis named above is verified for \(\sigma_{P_1}\) in the Shubin scale and remains open as a route to the operator-norm Neumann criterion, which the weight-invariance statement above rules out for every weight whose translation action factorizes."

What such an insertion would have to carry to be accurate: R1 (weight-free
generalization), R2 with the `t > 1/2` threshold, R3(i) witness-scoped
degeneracy, R4 explicitly labelled a measurement, R5 with **no** convergence
claim, and the scalar-reduction caveat. That is not one sentence. It is recorded
here as the remaining work rather than compressed into a payload.

The smallest single sentence that **would** be accurate and additive, offered
only so the gatekeeper can see the option was considered and **not proposed for
integration**:

```latex
% DRAFT - NOT PROPOSED FOR INTEGRATION. Anchored after appH L4574.
% Would need the scalar-reduction caveat and the R4 measurement label to be
% accurate, which is why it is not proposed as a payload this round.
The relative-bound obstruction above is a property of the
\(y\)-independent free part of the decomposition rather than of any weight, and
replacing the Neumann series by the Weyl parametrix of
\(\sigma_{P_X}\) is exact but leaves an explicit non-truncating remainder.
```

Stale passages elsewhere: **none identified.** No integrated sentence is made
false by anything in this package. R1 strengthens a recorded statement's scope
without contradicting it; R3(i) generalizes appH L4528-4529 from `t = 1` to every
`t != 0` on the same witness; R5 is consistent with appH L4407-4409 and explains
its mechanism on the wider class.

## Verification scripts

All under `proposals/351-different-free-part-or-no-neumann/`. Nothing is written
anywhere else.

| file | bytes | sha1 | what it is |
|---|---|---|---|
| `verify_351_r1.py` | 38655 | `cbefa2ed9a58` | the pack: 37 checks, 9 injected positive controls |
| `output_verify_351_r1.txt` | 14477 | `af0c614a34` | the recorded output of the passing run |

### Reproduction pack

**Command 1 — the pack itself.** Run from the repository root.

```
python -I scripts/run_capped.py --timeout 280 -- python -I -u proposals/351-different-free-part-or-no-neumann/verify_351_r1.py
```

Expected: `run_capped: rc=0`, exit 0, and the final two lines

```
checks: 37   failures: 0
VERIFY_351_R1 PASS
```

Measured wall clock on the passing run: **54.4 s** (cap 280 s, so the run is not
near the cap). Observed counts in the recorded output: **28 `PASS`, 9 `CTRL-OK`,
0 `FAIL`, 0 `CTRL-DEAD`**. A control that does not fire is recorded as a
failure, so `CTRL-*` lines are load-bearing, not decoration.

**Command 2 — the citation checker on this proposal.**

```
python -I scripts/verify_pairs.py proposals/351-different-free-part-or-no-neumann/proposal-r1.md
```

Expected: `RESULT: CLEAN`, i.e. zero `NOTFOUND`, zero `NOFILE`, zero `RANGE`.
`PARTIAL` is acceptable only where a cited source line contains an embedded
double quote, which the checker documents as a capture limit rather than an
error; none of the citations above is expected to need that.

**Invariant outputs the gatekeeper should see, and what each excludes.**

| check | invariant | excludes |
|---|---|---|
| A1, A2 | residual `M_eps - (K_w + eps M_1 + eps^2 M_2)` and `det M_eps - det(theta_0)^2 det(w) det(1+eps Da)^2` **exactly zero** at off-default weights | a mis-read of the accepted 350 results |
| A3 | `deg_k Q = 1`, `deg_y Q = 1`, real part of the residual identically zero | the accepted 350 result 1 |
| A4 | `Q` identically zero on the affine control | a vacuous `0 = 0` |
| A5 | `Q(W1) identically zero`; `Q(WD)` nonzero of bidegree `(1,1)` | the assumption that the recorded witness exercises the `iQ` term |
| B1 | residual identically zero at symbolic `eps` **and** symbolic `t` | a composition remainder that should not exist by linearity |
| B2 | `abs(rho)` at `y_0=1000` within 5% of `abs((1-t)/t)` at four off-default `t` | the two wrong limits `(1-t)/(t^2 eps^2)` and `(1-t)/t^2` |
| CTRL-B2 | the limit is `(1-t)/t` and is provably **not** either wrong form | a redraft reverting to a wrong threshold |
| B3 | threshold exactly `1/2`; the sign test true at 8 sample `t` | the golden-ratio threshold `0.618...` |
| B4 | `det = (eps*t + 1)**3*(-4*eps*t*y0 + 1)`; `M_t` symmetric; determinant identity zero | a `t = 1`-only degeneracy claim |
| C1 | forward correction `0` operations, reversed `452` | an insensitive test that would pass for any product |
| CTRL-C0 | the `Y`-only and phase-space products **differ** on a mixed pair | a silent revert to the R7 bug |
| D1 | `deg_y sigma <= 2` and every third `y`-derivative zero, on **three** dressings | the truncation claim on one lucky dressing |
| D2 | `|R| = 0.0435968` on the corpus witness, `R` identically zero on the affine control | the vacuous `R = 0` that R7 produced |
| D3 | denominator `y`-degree 10, `k`-degree 10; numerator `y`-degree 9 | a remainder that is secretly a polynomial |

**Off-default parameter coverage.** Weights `5/3, 2, 11/4, 2/3` and `1, 2, 3, 4`
(in addition to the 350 pack's `1/2, 1, 3/2, 2`); `eps = 1/4` and `eps = -3/5`;
`t = 0, 1, 1/2, -2/3, 7/5` in the ratio tables and `t = -2, -1/2, 1/4, 1/2, 3/4,
1, 2, 7/5` in the B3 sign test; three dressings (generic mixed, corpus witness,
affine control); sample point `k = (1/2, -1/3, 1, 1/5)` for the ratio tables and
`y = k = 1/3` or `1/2` for the parametrix.

**Dropped run, disclosed with its exact command and cap.**

```
python -I scripts/run_capped.py --timeout 280 -- python -I -u <probe computing sp.cancel(R) on the generic mixed dressing WD>
```

Result: `run_capped: CAPPED rc=124 wall=280.2s (timeout=280.0s, tree killed)`.
Non-terminating. The generic mixed dressing's symbolic remainder was therefore
**not** computed; `sp.cancel(R)` on it does not finish inside 280 s. The
corpus witness was substituted for D2/D3, whose `together` + `fraction` route
takes 0.33 s, and `WD` is retained for the exact degree statement D1 and for
groups A-C. This is recorded in the pack as scope statement S5. A second capped
probe (`moyal_ps(...,2)` on `WD` followed by `cancel`) was likewise killed at
280 s and is the same disclosure.

**No background computation is left running.** `python -I
scripts/kill_orphaned_runs.py` reports `RESULT: clean` (0 eligible orphans, 0
ambiguous, 0 stale shells) after the final run.

## Decisions Taken

1. **No manuscript payload.** Reasons (i)-(iii) under Proposed changes.
   Rejected alternative: ship a one-paragraph payload with a generator,
   `payload_kit` guards and an out-of-repo `pdflatex` certificate. Rejected
   because the result is four statements with three scope caveats and there is no
   anchor naming the decomposition axis; a payload would have forced either a
   scope statement or a compression that risks the R2-threshold error recurring
   in prose. The smallest accurate sentence is recorded above as DRAFT,
   not-for-integration.
2. **Corpus witness `W1` for the symbolic parametrix remainder, generic mixed
   `WD` for everything exact and cheap.** Forced by the capped `cancel` run,
   disclosed above. Rejected alternative: restrict to a 2-dimensional block to
   keep `WD`. Rejected because a block restriction changes the bivector
   contraction and would weaken R5's statement about the declared class.
3. **`(1-t)/t` adopted over `(1-t)/t^2` and `(1-t)/(t^2 eps^2)`.** The run
   refuted both; CTRL-B2 now excludes both by name. Rejected alternative: report
   the hand-derived limit and let the measurement stand as a check. Rejected
   because a wrong threshold in prose is worse than a slow pack.
4. **B3b weakened from an assertion to a measurement.** The draft asserted the
   sup is attained at the largest sampled `y_0`; the run falsified it (for `t = 1`
   the max sits at `y_0 = 0` or `y_0 = 1`). Replaced by what was measured, with
   the falsification recorded in R7. Rejected alternative: drop B3b. Rejected
   because the measurement is the reason R2 must not be read as a Neumann bound.
5. **The corrected phase-space product `moyal_ps` added beside `moyal`, with
   CTRL-C0 and CTRL-D0 guarding it.** Rejected alternative: patch `moyal` itself.
   Rejected because `moyal` is correct for the `y`-function star-commutators that
   build the operator and groups A and B depend on it; changing it would have
   invalidated the re-derivation of the accepted 350 results.
6. **The scout citations are reported but not independently verified.** I did not
   fetch arXiv:1904.11065 or arXiv:1306.6866. Rejected alternative: fetch them.
   Rejected on size discipline — R5 does not depend on either; the scout items
   only bound how R5 may be used, and R5 is worded so that it does not need them.
7. **No status, priority or completion label is proposed or changed anywhere.**

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger applies.

Reason. A milestone would require a critical-path problem's original target to be
derived, or a missing link closed without new unsupported inputs. Here the
original target of Problem A — a re-derivation of the other critical-path chains
without `ass:dictionary`, with the Presentation-A algebra on nonconstant
backgrounds and an error-controlled identification — is untouched. What is
produced is (a) a weight-free generalization of a recorded composition argument,
(b) an exact obstruction to one branch of a named relaxation that is
witness-scoped and endpoint-circular, (c) a measurement that blocks reading a
Neumann series off an asymptotic bound, and (d) an explicit non-truncating
remainder for a named missing step. (d) is the only candidate for
derivation-grade data, and it is data the missing step **consumes**, not the
missing step itself: no convergence is established in either direction. The
gatekeeper decides; I do not inflate this to the milestone bar.

## Status-label recommendation

**None. No label, priority or completion classification is changed or proposed.**

Re-derived from the live sources rather than recalled: `chapters/ch17-agenda.tex`
L388 records Problem A as `OPEN; CRITICAL PATH for the matrix-derived label`, and
`chapters/appH-microscopic-proofs.tex` L16-17 and L4575-4576 record the same
triple. This package leaves all three exactly as they are, and its result is
consistent with them: nothing here supplies a convergent resolvent series, the
state clause beyond the affine subclass, the Presentation-A algebra, the
algebraic inclusion, the identification, the centre beyond first order, a
Lorentzian section, or `ass:dictionary`.

The critical-path set at the current full-GR / matrix-derived scope is A, B, C,
D1, E, F, G-derived and N required, with H, I, J optional within their stated
scopes; this is the set `CLAUDE.md` rule 1 and the 349 review both record, and
nothing in this package moves an edge in or out of it.

## Author decision needed

**None.**

One item is flagged for the author's information rather than as a decision this
package needs: if the author wants the decomposition/free-part axis named as an
open route in the manuscript itself, that is a scope statement about which
relaxations the text records as open, it is not a researcher payload, and it is
not proposed here. The anchor and the required content are recorded under
Proposed changes so that a future round can pick it up.

## Remaining open step

To close the original target of Problem A, route (b), the following are still
needed and none is advanced by this package:

1. **Convergence of the `eps`-recursion beyond the affine subclass.** This
   package supplies one concrete object for it — the explicit rational remainder
   `R` on the corpus witness, with `|R| = 0.0435968` at the sample point and a
   `y`-degree-10 denominator whose non-truncation is established — but proves
   nothing about `sum_n (-R)^n`, and computed `R` only on the corpus witness and
   the affine control. The generic mixed dressing's `R` is an open computation
   (capped at 280 s, disclosed).
2. **The state clause beyond the affine subclass**, and the reduced state and
   modular Hamiltonian of `def:rhoD`.
3. **The Presentation-A algebra as an operator algebra** on nonconstant
   backgrounds, with its slice, canonical momenta, state and centre.
4. **The error-controlled identification** of the algebraic inclusion generated
   by `K_0` with `H_D` of a causal diamond or with `U_ent[I(A:B)]`, valid for the
   general non-quadratic matrix model before the composite metric is defined.
5. **The centre beyond first order**, the identification sub-problem, and
   `ass:dictionary` itself, derived nowhere.
6. **A pointwise (not merely asymptotic) symbol bound** for the re-graded family.
   R4 measures the sup on one ray and finds it exceeding 1 at `t = 1`; whether a
   `t` and a weight exist for which a genuine pointwise bound holds, and whether
   such a bound would give an operator-norm criterion rather than a symbol one,
   is open and is not addressed here.

For route (a), the other branch: the carrier, a dynamical continuum limit and the
kinetic-sign datum all remain missing, per appH L4730 as quoted above.

## Special instructions for the gatekeeper

**Scope limits that must not be exceeded in any integrated or quoted form.**

- R1 is a generalization of the corpus's own recorded composition **reason**
  along its single hypothesis. It is **not** a new theorem about operators, and
  it does **not** close the composition-symbol gap the 349 review recorded as
  "mitigated, not closed". Do not let R1 be quoted as closing anything.
- R2's limit `(1-t)/t` and the threshold `t > 1/2` are **exact algebra** for the
  leading asymptotics, but the convergence of `rho_t` to the limit is
  **numerically verified at four `t` and two `eps` on one ray, not proven**. If
  R2 is ever integrated, the limit must be stated as a measured asymptotics or
  accompanied by a proof.
- R2 and R3 are about the **pointwise symbol ratio**, not an operator norm. No
  operator-norm claim is made in either direction. Do not upgrade "the ratio is
  bounded at infinity" to "the resolvent is bounded".
- R3(i)'s degeneracy is on the **corpus witness** `a^0 = -2y_0^2`, `a^l = y_l`.
  It is not a statement about arbitrary dressings. Do not generalize it.
- R4 is a **measurement on one ray, one sample point, one witness, one dressing**.
  It is not a no-go and must not be presented as one. In particular it does not
  show that no pointwise Neumann bound exists for any `t`.
- R5 must not be quoted as establishing convergence or divergence of
  `sum_n (-R)^n`, nor as a parametrix obtained from ellipticity (the truncation
  comes from `deg_y sigma <= 2`). "Relocated, not removed" is the claim;
  "resolved" is not.
- R5b covers the corpus witness and the affine control **only**. The generic
  mixed dressing was not computed.
- The scalar reduction with the label index frozen is a **pack hypothesis** in
  the style of 348/349/350 and appears in no integrated text. It must travel
  with any statement drawn from this pack.

**What to re-check.**

1. The R2 threshold. It was wrong **twice** (`(1-t)/(t^2 eps^2)`, then
   `(1-t)/t^2` giving `0.618...`). Re-derive `M_t = K_w + eps M_1 + t eps^2 M_2`
   and confirm the denominator is linear in `t`, which is the step that fixes
   `t > 1/2`. CTRL-B2 is the control; run it.
2. The R7 bug. Confirm `moyal_ps` differentiates the **right** factor in `k` and
   that CTRL-C0 fires. A pack that reports `R = 0` on the corpus witness has
   reverted to the `Y`-only product.
3. B4's symmetry test. It is elementwise, because a sympy Matrix is never `== 0`;
   an earlier draft wrote `sym_t == 0` and the run reported `M_t symmetric:
   False` on a matrix that is in fact symmetric. If you see that FAIL, it is the
   comparison, not the mathematics.
4. The A5 observation. It says the corpus's recorded quadratic witness has
   `Q identically zero`, so that witness does **not** exercise the `iQ` term of
   the accepted 350 principal-symbol identity. That is a **scope fact about the
   witness**, not a claim that 350 is wrong: 350's statement is an existence and
   degree claim, and A3 confirms it on a dressing where `Q` is genuinely nonzero.
   Please check that no sentence in this package reads as a correction to 350.
   It is not one.
5. The citation at `reports/graph/frontier.yaml` L28 and L44. Those are long
   single lines in a 6.7 MB file; I extracted them by substring rather than by
   reading the file. Confirm the line numbers against the live file.
6. That no citation in this document uses the refuted "outranks further edges on
   the dependent problem" clause as authority. It is quoted once, in Target and
   status, explicitly marked refuted, with the correcting source at
   `reports/run-20270101-1529.md` L276-279.