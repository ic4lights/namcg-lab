# Proposal 349-operator-side-link-state-clause, round 1

Target: the operator-level link that proposal 348 leaves open, on the Problem A
head edge `A.beyond-first-order-algebra-all-orders`, route (b) sub-problem 1,
state clause.

---

## Result

The operator-level link is **derived on the obstruction side** and answered by a
**bounded negative on the convergence side**. Nothing is closed. Four statements
are new and established; one route is ruled out for a named reason.

**Established (four statements, all inside one named class).**

**(S1) The Moyal commutator truncates exactly, and the three operators of the
state paragraph are constant-, affine- and quadratic-coefficient second-order
differential operators.** For a dressing `a` of degree at most two,
`[a^l,phi]_star = i theta_0^{mn}(partial_m a^l)(partial_n phi)` exactly, and
`[y^l,phi]_star = i theta_0^{ln} partial_n phi` exactly **on the whole symbol
algebra**. Hence `ad_{y^l}` is the constant-coefficient first-order operator
`i theta_0^{ln} partial_n`, `P_0 = sum_l w_l ad^2_{y^l}` is a constant-coefficient
second-order operator with symbol `L(k) = k^T K_w k`, and the recorded `P_1` and
`P_2` actions are exactly second-order with coefficients affine in `y`
(`deg q_1 = 1` on 16/16 entries, `deg r_1 = 0`, `s_1 = 0`) and at most quadratic
in `y` (`deg q_2 <= 2`, `deg r_2 <= 1`, `s_2 = 0`). The truncation **fails at
cubic degree**, where the `n=3` Moyal term survives (positive control A-CTRL).

**(S2) The concentration step, derived rather than measured.** With
`phi_t(y) = phi(y - t v)` and
`D_v = sum_bn (partial_v q_bn) partial_b partial_n + sum_b (partial_v r_b)
partial_b`, which has **constant coefficients** because the coefficients of
`P_1` are affine,

```
P_1 phi_t = ( P_1 phi + t D_v phi )_t          (exact, no inequality)
```

and since `phi_t` and `D_v phi_t` have the same `L^2` norm,

```
||P_1 phi_t|| >= t ||D_v phi|| - ||P_1 phi|| ,
```

so `P_1` is unbounded on `L^2` whenever `D_v phi != 0`, at a rate **linear in
`t`**. The `D_v phi` term **must be shifted together with `phi`**: the unshifted
form `P_1 phi_t = t D_v phi + (P_1 phi)_t` is **false** whenever `D_v phi` is
non-constant (control D2b: residual 0 on the degree-<=2 test fields, 0.437 on a
degree-3 test field; control E-CTRL: 1.417e+00 on the grid). This is the step the
integrated paragraph at appH L4469-4473 links to its measured ratio growth with
the word "so", and which the 348 pack records as not proved symbolically
(348 proposal-r2.md L767-778, special instruction 3).

**(S3) The obstruction sits on the composition, and the relative-bound route is
blocked.** `1/L(k)` is `y`-independent, so `P_0^{-1}` is a Fourier multiplier and
commutes with translation; hence `T_1 = P_0^{-1} P_1` obeys
`T_1 phi_t = (T_1 phi + t P_0^{-1} D_v phi)_t` and is **unbounded on
`L^2|_{S_0}`**. Because `P_0` has constant coefficients, `||P_0 phi_t||` is
**frozen** while the numerator grows, so `P_1` admits **no finite relative bound**
`||P_1 phi|| <= a ||P_0 phi|| + b ||phi||` on the Schwartz class, for any `a,b`.
The `P_2` term enters the same family one order higher,
`P_2 phi_t = (P_2 phi + t D_v^{(2)} phi + (t^2/2) Q_vv phi)_t` with `Q_vv` a
nonzero constant-coefficient operator, so `||P_0^{-1}(epsilon P_1 +
epsilon^2 P_2) phi_t||` grows without bound and the operator-norm Neumann
criterion `||epsilon T_1 + epsilon^2 T_2|| < 1` **fails for every `epsilon !=
0`** on any witness with `Q_vv phi != 0`.

**(S4) The affine subclass separates the two conclusions the integrated paragraph
joins with "so".** There `P_1` acts as the degree-two homogeneous multiplier
`k^T M_1 k` and is therefore **unbounded on `L^2`**, while `T_1` is the
**scale-invariant** multiplier `pi_1(k)/L(k)` and is therefore **bounded**, with
the recorded criterion `epsilon S_1 + epsilon^2 S_2 < lambda_min(K_w)` available.
So "`P_1` unbounded on `L^2`" neither follows from nor implies "the operator-norm
Neumann criterion is unavailable", and the ratio growth recorded at appH
L4471-4472 (`16.8` to `65.9` for `n=1..5`, against `2.83` constant for affine
dressing) is a **`y`-dependence diagnostic, not an `L^2`-unboundedness
diagnostic**: the affine control has a constant ratio and an unbounded `P_1`.

**Bounded negative, with its exact hypothesis class.** The relative-boundedness
hypothesis on which analytic perturbation theory about
`P_0 + epsilon P_1 + epsilon^2 P_2` would rest is **unavailable for this
decomposition**. Hypothesis class: constant non-degenerate `theta_0` (Darboux
class), Euclidean section with positive weights `w`, `xi = 1`, the scalar
reduction of the label index, a dressing `a` of degree at most two in `y`, and a
witness field with `D_v phi != 0` (additionally `phi in S_0` for the `T_1`
statement). The class is **tight**: `D_v phi != 0` fails exactly on the affine
subclass, and there (S4) shows the conclusion of (S3) is not claimed. Each
hypothesis is relaxed avenue by avenue in "Remaining open step".

**What remains open.** The resolvent series beyond the affine subclass. (S3)
rules out one route; it establishes no other, supplies no convergence statement,
derives `ass:dictionary` nowhere, and closes nothing. Problem A stays **OPEN,
CRITICAL PATH for the matrix-derived label, completion PROGRAMME CONDITIONAL**.

**Not a re-litigation of a review.** Both conclusions at appH L4472-4473 are
true, and the 348 round-2 gatekeeper judged the compressed inference correct with
no required action and had already scoped the five ratios as "a numerical witness
only" (348 review-r2.md L92). This package does not edit that sentence. It
supplies the missing derivation and records the logical independence of the two
conclusions as new text, insert-only, before the Problem A `Missing step.`
anchor.

---

## Target and status

**Problem.** Problem A (`sec:status-A`), the head edge
`A.beyond-first-order-algebra-all-orders`, route (b) sub-problem 1, state clause:
the resolvent-series convergence of the state kernel `Q_X`, and within the class
the reduced state relevant to `def:rhoD`.

**Exact current status, priority and completion classification, from the current
sources (re-derived this task, not recalled).**

- `chapters/ch17-agenda.tex` L400-409: the derivation of Problem A "must specify
  the Hilbert space, Weyl map, continuum limit, and error at each order in
  `\Theta`", and the item "is also met if the chains of the other
  critical-path problems are re-derived without Assumption `ass:dictionary`";
  constructing the Presentation-A algebra on nonconstant backgrounds and
  identifying its modular Hamiltonian from matrix data are stated to **not**
  derive `ass:dictionary`.
- `chapters/ch17-agenda.tex` L713-718: the label *Completed infrared derivation
  (matrix-derived)* "applies only if all the critical-path problems below are
  DERIVED", and DERIVED means no remaining assumed premise in the claimed chain.
- `chapters/ch17-agenda.tex` L738-739: Problem E (Lorentzian signature) is a
  separate item; not engaged here.
- Problem-ledger appendix (`chapters/appH-microscopic-proofs.tex`, label
  `app:status`, prints last), 348's integrated state-clause paragraph at
  L4366-4491 and its denials and status closer at L4477-4490: the paragraph
  "leaves Problem A OPEN, CRITICAL PATH for the matrix-derived label, and its
  completion PROGRAMME CONDITIONAL".
- `reports/ledger.md` L11279-11309 (the 348 entry and the Counters line at
  L11309): `accepted=15`, ordinal 245 = package 348, **next free ledger ordinal
  246, next proposal ID 349**, appH pre-edit 1,866,556 B / post-348 1,874,194 B
  sha1 `dcab5d35...`, payload at POST lines 4366-4491 with the anchor at
  4492-4493.
- The target obstruction paragraph is appH **L4453-4475**; the load-bearing
  sentence is L4469-4473; the named relaxation is L4473-4475.

**Original target.** Derive `ass:dictionary`: specify the Hilbert space, the Weyl
map, the continuum limit and the error at each order in `Theta`, plus the
Presentation-A carrier of `Phi^I{}_A` (ch17 L400-409), or re-derive the other
critical-path chains without it.

**Dependencies.** Route (b) sub-problem 1 is the construction (slice, canonical
momenta, state, centre); 347 delivered slice, momenta and centre, so the state is
the remaining named ingredient and the object sub-problem 2 consumes (ledger
L11281). `ch17` L688-693, read live this task: "A derivation of B or F that still
invokes Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A is."

**Classification of this package: DERIVED within a named class, PROGRAMME-
CONDITIONAL as a whole.** Rule 3 honoured: no closure by scope, no conditional
result presented as a close, no label touched.

**Discrepancies found and flagged, not silently resolved.**

1. The dispatch quoted `reports/graph/frontier.yaml`'s first line as
   `FRONTIER: gaps 13 | closable 308 | chains 13 | blocked 61`. The file's
   actual first line is a comment: `# Live attack plan (frontier). Replaces the
   retired mission-graph agent's live-map duty.` The quoted header does not occur
   as line 1; the string `FRONTIER:` occurs 36 times inside record values. The
   **size and sha1 match the dispatch exactly** (6,527,177 B,
   `2f5c9b337199cc9a47467f74dc64b127190d2165`, 15,848 LF lines, 0 CR), so this
   is a description drift in the dispatch, not a different file. The live counts
   are recorded at `counts_note_post349` (line 83): `gaps 13 | chains 13 |
   blocked 61 | attack ids 480 | closable 308`.
2. `reports/ledger.md` is 11,309 lines, not 11,313; the Counters line the
   dispatch located "near L11313" is at **L11309**. Same drift, same file.
3. appH **L4466-4468 already records** that the composition `P_0^{-1}P_1` has
   the pointwise symbol `sigma_{P_1}/L` because `1/L` is `y`-independent and
   every Moyal correction vanishes. The payload's third statement re-derives and
   uses that step; it is **not** claimed as new.
4. The corpus invokes the Kato-Rellich theorem at appH L6341, L6438 and L6478 for
   a **different operator pair** (a Dirac-type `K_0`/`K_prod` near a submanifold
   `Sigma`, relative bound established by an edge estimate
   `||chi r nabla_u w|| <= C(||K_0 w|| + ||w||)` under `kappa delta < sqrt(2)-1`,
   L6436-6438), and at appH L11098-11109 for a ladder Hamiltonian
   `H_lad(lambda) = H_lad(0) + lambda V + O(lambda^2)` "with `V` relatively
   bounded with relative bound below one". Neither concerns `P_0/P_1/P_2`.
   (S3) therefore contradicts **nothing integrated**; it identifies a hypothesis
   the corpus itself states elsewhere and shows it fails for this pair.
5. `scratch/digest.md` (36,128 B, generated 08:21 today) records
   `dirty-chapters: yes` and `head: 14819d7`, which is **not** the current HEAD
   `6c47888`. Per the standing note at ledger L11309 I did not rely on it: the
   three anchor-critical pins were re-hashed directly.

---

## Source reading

**Digest + targeted reads.** No full scan is claimed; protocol 3(a) is not
triggered by this package (it changes no definition, no assumption, no scope
statement and no status passage; the payload is an additive derivation paragraph
whose closer restates the ledger verbatim).

Digest status: `scratch/digest.md` present, 36,128 B, `dirty-chapters: yes`,
`head: 14819d7` (stale against HEAD `6c47888`). Not relied on. All anchor-critical
material was read from live bytes and every pin re-hashed this task:

| file | bytes | sha1 | line endings |
|---|---|---|---|
| `chapters/appH-microscopic-proofs.tex` | 1,874,194 | `dcab5d3544d8f5c7686ae089a3576b635382bc44` | 11,808 CRLF, no BOM |
| `reports/graph/frontier.yaml` | 6,527,177 | `2f5c9b337199cc9a47467f74dc64b127190d2165` | 15,848 LF, 0 CR |
| `reports/sme-scout-20270101-0924.md` | 67,682 | `2f04e7ef1dc91ce41b98bd9cc87c3a9ab5819779` | 271 LF, 0 CR |
| `chapters/ch17-agenda.tex` | 40,850 | `6da033e1db39ac3b0a5363af4c6d7b52ae972359` | 810 CRLF |

All four match the dispatch pins. Unreadable files: none.

**Read in full this task:** appH L4176-4253 (the state-of-the-Gaussian-action
paragraph, `P_X`, `c^{lk}`, `P_0/P_1/P_2`, the recursion); appH L4366-4491 (the
whole integrated 348 state-clause paragraph, including the criterion and sharp
root at L4428-4446, the `S_0` hypothesis at L4436-4437, the composition-symbol
note at L4466-4468, the target obstruction at L4453-4475 and the denials and
closer at L4477-4490); appH L2282-2291 (the `ad^X_mu` truncation); appH L6341,
L6436-6438, L6478, L11098-11109 (the corpus's existing Kato uses); ch17
L396-413, L711-718, L736-741; ledger L11279-11309; frontier
`generated`, `counts_note_post349`, `scout_adjudication_post349`,
`scout_missing_step_answer_post349`, `state_clause_bounded_scope_post348`,
`next_candidate_proposal_349_adjudicated_post349`; scout report L11-20, L104,
L157 and the verification-key legend; 348 `proposal-r2.md` L363-364, L739-742,
L753, L767-778; 348 `review-r1.md` L44; 348 `review-r2.md` L85-96, L106, L110;
347 and 348 generator/verifier conventions.

**Numbering discipline carried, as instructed.** 348 `proposal-r2.md` L739-742
cites its ranked relaxations under **review-r1** numbering, and review-r1's item
(2), the weaker summability criterion, is **absent** from review-r2's list. Both
srcs are carried and never conflated: review-r1 L44 (the weaker summability
criterion) and review-r2 L85-96/L106 (the bounded scope and the "integrate
as-is" verdict) are different lists over different rounds.

---

## Research and reasoning

### 0. Setup, all of it recorded in the corpus and not re-derived here

Dressed coordinates `X^mu = x^mu + epsilon theta_0^{mu alpha} A_alpha`,
`a^mu = theta_0^{mu alpha} A_alpha`, `F = dA`, weights `w`, `xi = 1`, Euclidean
section, one-particle space `L^2(R^4, dy)`. Exactly
`P_X = P_0 + epsilon P_1 + epsilon^2 P_2` (appH L4196), with
`P_0 = sum_l w_l ad^2_{y^l}` (L4197), the recorded `P_1` action (L4199) and
`P_2` action (L4204), and the state recursion `Q_n = -Q_0(P_1 Q_{n-1} +
P_2 Q_{n-2})`. The zero-mode hypothesis `S_0` is the corpus's own at L4436-4437:
"Schwartz symbols whose Fourier transform vanishes at the origin". All of this is
**input**, re-verified as recorded strings by check group H (16 exact byte
searches against the live appH bytes, with two perturbation controls proving the
search has teeth).

### 1. (S1) The exact truncation

Raw Moyal product `f star g = sum_n (i/2)^n/n! theta^{a_1 b_1} ... (partial^{a_1}
... f)(partial^{b_1} ... g)`. Swapping the two slots sends term `n` to `(-1)^n`
times term `n`, so in a commutator **even orders cancel and odd ones double**.
For `deg a <= 2`, `partial_m a^l` is linear, so a term with `n >= 3` derivatives
on the `a^l` slot vanishes identically and only `n = 1` survives:

```
[a^l, phi]_star = i theta_0^{mn} (partial_m a^l)(partial_n phi)        (exact)
[y^l, phi]_star = i theta_0^{ln} partial_n phi                         (exact, all phi)
```

Verified against the **raw series to `nmax = 3`** (A1, A2, residual 0), not
against the closed form. The corpus records the same truncation for `ad^X_mu` at
L2282-2291 for `sigma^mu` of degree at most two; A1 extends it to a general
Schwartz `phi` and A2 drops the degree restriction on `phi` entirely.

**Positive control A-CTRL**: for a **cubic** dressing the `nmax = 2` truncation
misses a term on 1/4 of the components. So the class is exactly `deg a <= 2` and
the statement is not a generic Moyal fact.

Consequences, all verified: `ad_{y^l}` is the constant-coefficient first-order
operator `i theta_0^{ln} partial_n` (A2); `P_0` therefore has constant
coefficients `P_0 = -sum_l w_l theta_0^{la} theta_0^{lb} partial_a partial_b`
(E1) and acts on plane waves as `L(k) = k^T K_w k` with `K_w = theta_0^T w
theta_0` (E2, re-derived from the raw Moyal series, residual 0); the extracted
coefficient degrees are `deg q_1 = 1` on 16/16, `deg r_1 = 0`, `s_1 = 0` and
`deg q_2 <= 2`, `deg r_2 <= 1`, `s_2 = 0` (B1, B2). B3/B4 verify the extraction
is **faithful**: the extracted `(q_1, r_1, s_1)` reproduces the raw-Moyal `P_1`
on a degree-3 test field, so B1 is a statement about the recorded operator and
not an artifact of the extraction.

### 2. (S2) Lemma A, the concentration step

Let `P = sum_bn q_bn(y) partial_b partial_n + sum_b r_b(y) partial_b + s(y)` and
`phi_t(y) = phi(y - t v)`. For an **affine** `q_bn` the Taylor remainder
terminates exactly:

```
q_bn(y) = q_bn(y - t v) + t (partial_v q_bn)          (partial_v q_bn CONSTANT)
```

Substituting and factoring the shift out of every term gives

```
P_1 phi_t = ( P_1 phi + t D_v phi )_t ,     D_v = sum_bn (partial_v q_bn)
                                                  partial_b partial_n
                                                  + sum_b (partial_v r_b) partial_b
```

`D_v` is **constant-coefficient** (D1) because `deg q_1 = 1` and `deg r_1 = 0`
(the `r` part of `D_v` vanishes for `P_1` and is retained for `P_2`, where
`deg r_2 = 1`). Verified exactly on four test fields at `v = (1/3, -1/2, 2/5, 1)`,
`t = 3/7` (D2, residual 0) and at a second `(v, t) = ((1,0,0,-1), -5/2)`
including a **negative** `t` (D3, residual 0).

**The shift is load-bearing.** The unshifted form is false whenever `D_v phi` is
non-constant, i.e. for `deg phi >= 3`. Control D2b exhibits exactly this:
residual 0 on the degree-<=2 fields and **0.437** on a degree-3 field. This is
the trap in the naive Gaussian-concentration argument, and it is why the grid
control E-CTRL reports **1.417e+00** for the unshifted form rather than a small
residual. Control D2 (second) shows the converse teeth: adding `y_0^2` to `q_{00}`
puts `P_1` outside the affine-coefficient class and the residual becomes **2/49**.

Because `D_v` has constant coefficients, `||D_v phi_t|| = ||D_v phi||`, and
`||phi_t|| = ||phi||` by translation invariance of Lebesgue measure. The triangle
inequality then gives, with **no inequality beyond that**,

```
||P_1 phi_t|| >= t ||D_v phi|| - ||P_1 phi|| .
```

Control D-CTRL (third): for an **affine** dressing `D_v` is identically zero, so
Lemma A carries no information there and the unboundedness of `P_1` in the affine
subclass must come from elsewhere. Group G supplies it.

### 3. (S3) Lemmas B, C and D

**Lemma B.** `1/L(k)` is `y`-independent (E3: all four `y`-derivatives vanish
identically), so every Moyal or Leibniz correction term of the composition
carries a `y`-derivative of `1/L` and vanishes: the composition symbol is the
pointwise product `sigma_{P_1}/L` in the **standard and the Weyl convention
alike**. Hence `P_0^{-1}` is a Fourier multiplier and commutes with translation.
`T_1 = P_0^{-1} P_1` therefore obeys

```
T_1 phi_t = ( T_1 phi + t P_0^{-1} D_v phi )_t ,
```

so `||T_1 phi_t|| >= t ||P_0^{-1} D_v phi|| - ||T_1 phi||` and, `phi_t` keeping
the same norm, `T_1` is **unbounded on `L^2|_{S_0}`**. Verified on a `24^4` grid
over `[-12,12)` at `t = 1..4` along `v = (1,1,-1,1)`: per-`t` relative residuals
**5.12e-15, 1.19e-13, 2.12e-13, 2.51e-11** (E5).

The residual is a **grid** effect, not an algebra error, and that was diagnosed
rather than assumed. `diag_349_e5.py` evaluates Lemma B by two independent routes
(EXP: expand then evaluate; DIR: compile once and evaluate at shifted arguments,
including the `t D_v phi` term) and reports a WRAP column isolating box
truncation. The two routes agree to **1.944e-12** at every `t`, and the WRAP
column tracks the residual exactly (t=6: residual 7.546e-06, wrap 1.672e-06).
Mechanism: at `t = 6` with `v = (1,1,-1,1)` the shifted Gaussian's centre sits 6
from the box face `y = 12`, where the field is `32 e^{-18} ~ 5e-7`, so the
periodization jumps. `t = 5, 6` are therefore **excluded**, not because the
identity fails but because the box cannot resolve it. The first version of that
diagnostic was **CAPPED at 560 s without terminating** (recorded verbatim in its
docstring: `CAPPED rc=124 wall=560.5s`); the shrunk version runs in **69.3 s**.
Its first shrunk version evaluated the DIR route **incorrectly** (it evaluated
`(P_1 phi)(y - t v)` instead of `(P_1 phi + t D_v phi)(y - t v)`), producing an
O(1) residual and a false "not explained by the evaluation route" verdict; the
corrected version is the one whose output is saved.

**The witness is forced by `S_0`, not chosen for convenience.**
`phi = (|y|^2 - 4) e^{-|y|^2/2}` has

```
phi_hat(k) = -(2 pi)^2 |k|^2 e^{-|k|^2/2}          (E4b, residual 0)
```

derived from `phi_hat = -Delta_k G - 4 G` with `G = (2 pi)^2 e^{-|k|^2/2}` and
the radial 4-D Laplacian `Delta e^{-r^2/2} = (r^2 - 4) e^{-r^2/2}`. It vanishes
to **second order** at `k = 0`, so `phi in S_0` exactly. Control E4-CTRL: the
bare Gaussian **without** the `(|y|^2 - 4)` factor has `phi_hat(0) = (2 pi)^2 != 0`
and is **not** in `S_0`. Control E4c: the grid zero mode of the witness is
4.32e-06 relative to `||phi||` (the trapezoid aliasing tail of the exact
cancellation `int phi = 0`) and `Linv` sets it to zero by construction, so the
zero mode is removed rather than assumed. Control E0 guards the grid machinery
itself (the roll reproduces a shifted resolved Gaussian to 4.67e-16 relative and
commutes with `1/L` to 5.12e-16); without it a flattened-array FFT would pass
every check below vacuously. Measured norms on the grid:
`||phi|| = 7.7279`, `||P_0 phi|| = 45.721`, `||D_v phi|| = 70.907`,
`||P_1 phi|| = 113.71`, `||P_0^{-1} P_1 phi|| = 18.755`.

**Lemma C, the bounded negative.** `P_0` has constant coefficients (E1), so
`P_0 phi_t = (P_0 phi)_t` and `||P_0 phi_t|| = ||P_0 phi||` is **frozen**, while
Lemma A drives the numerator up at a linear rate. Hence for every `a, b >= 0`

```
||P_1 phi_t|| / ( a ||P_0 phi_t|| + b ||phi_t|| )
  = ||P_1 phi_t|| / ( a ||P_0 phi|| + b ||phi|| )  ->  infinity ,
```

and **no finite relative bound** `||P_1 phi|| <= a ||P_0 phi|| + b ||phi||` holds
on the Schwartz class, where every `phi_t` stays. The exact bound
`t ||D_v phi|| - ||P_1 phi||` takes the values **-42.81, 28.10, 99.01, 169.91**
at `t = 1..4`, positive and growing from `t = 2` (E6); the measured ratio
`||P_1 phi_t|| / ||P_0 phi||` grows **2.931, 3.976, 5.276, 6.684**, a factor
2.28 (E6b). Control E-CTRL (third): for the **affine** dressing the same ratio is
`t`-independent to **4.05e-14**, because a constant-coefficient `P_1` commutes
with translations.

**Consequence, stated at its exact strength.** The relative-boundedness
hypothesis on which analytic perturbation theory about
`P_0 + epsilon P_1 + epsilon^2 P_2` would rest is **unavailable for this
decomposition**. This does **not** say the resolvent series diverges, does not
say `Q_X` does not exist, and does not rule out any route that does not need a
relative bound. It removes the cheapest available bridge between "the resolvent
exists for each `epsilon`" and "the `epsilon`-Taylor series converges", and it
does so for a named reason: the `y`-dependence of the coefficients of `P_1`.

**Lemma D.** For `P_2` with `deg q_2 <= 2` the Taylor expansion leaves a
second-order remainder whose coefficient is constant:
`q_bn(y) = q_bn(y-tv) + t partial_v q_bn(y-tv) + (t^2/2) partial_v^2 q_bn`, so

```
P_2 phi_t = ( P_2 phi + t D_v^{(2)} phi + (t^2/2) Q_vv phi )_t ,
Q_vv = sum_bn (partial_v^2 q^{(2)}_bn) partial_b partial_n .
```

F2: exact at `t = 2` on four test fields, residual 0. F1: `Q_vv` has **16/16**
nonzero entries. F5: `Q_vv phi_S != 0` on the recorded witness
(`||Q_vv phi_S|| = 823.1446` against `||phi_S|| = 7.7279`), while `Q_vv`
annihilates every constant field (0.0) - the teeth that show the growth measured
in F4 is the `Q_vv` term and not a grid artifact. F3: the combined
`(epsilon P_1 + epsilon^2 P_2)` identity at `t = 2`, residual 0. Applying
`P_0^{-1}` (translation-equivariant) gives `S = epsilon T_1 + epsilon^2 T_2` with
`||S phi_t|| >= (epsilon^2 t^2/2) ||P_0^{-1} Q_vv phi|| - O(t)`, so `||S|| =
infinity` and the operator-norm Neumann criterion fails **for every `epsilon !=
0`** on any witness with `Q_vv phi != 0`. F4 measures
`||S phi_t|| = 17.172, 43.337, 86.331, 145.902` at `epsilon = 1/3`, `t = 1..4`,
a factor **8.50** - between the linear 4 and the quadratic 16 because the `O(t)`
terms are not yet negligible at `t <= 4`, the range the box forces.

### 4. (S4) The affine separation, and what it corrects

In the affine subclass (`Da` constant) the recorded plane-wave datum
`P_1 e^{ik.y} = 2(theta_0 k)^T w Da theta_0 k e^{ik.y}` (appH L4398-4399, with
`M_1 = theta_0^T(Da^T w + w Da)theta_0` at L4394) is re-derived from the raw
Moyal series in G1 (residual 0). `M_1` has **14/16** nonzero entries (G2), so
`sup_k |k^T M_1 k| = infinity` and `P_1` is **unbounded on `L^2` inside the
affine subclass**, where `sigma_{P_1}` is `y`-**independent** (C4) and the 348 C4
ratio is the constant `2.83`. Meanwhile `T_1 = P_0^{-1}P_1` is the multiplier
`pi_1(k)/L(k)`, verified **scale invariant** (G3, residual 0), hence bounded on
the unit sphere by `S_1 / lambda_min(K_w)` - finite, measured **4.3870** on the
recorded witness (G-CTRL, whose teeth are that the ratio is finite and positive,
so the criterion is a genuine constraint rather than a vacuous one) - and bounded
on `S_0`.

**The correction, stated precisely.** The two conclusions the integrated sentence
joins with "so" are **logically independent**, and the affine subclass of the
very same paragraph is the separating witness:

- the ratio witness **cannot carry** the first conclusion, because the affine
  control has a constant ratio (`2.83`) and an unbounded `P_1`;
- the first conclusion **does not entail** the second, because in the affine
  subclass `P_1` is unbounded while `T_1` is bounded and the operator-norm
  machinery is available.

Both conclusions are nevertheless **true**, and the second is now proved at the
operator level by (S2)-(S3) rather than inferred from a ratio. The 348 round-2
gatekeeper had already scoped the ratios as "a numerical witness only"
(review-r2.md L92) and had already narrowed where the obstruction lives to the
`P_1` cross terms rather than the `c`-term (review-r2.md L94-106; ledger L11303:
"`sigma_{P_1}` stays `y`-dependent with a nonzero gradient in all four directions
even when the sandwich vanishes identically"). This package is consistent with
that review and adds the derivation it did not have.

### 5. Weighing the counter-argument against the scout's rank-1 route

The dispatch required that the counter-argument be carried, not inherited. It is,
and it survives: **Fredholmness is stronger in kind than another sufficient
criterion.** The manuscript records its affine-subclass criterion as sufficient
but **not necessary**, with an explicit witness (`Da = t S_4` at `t = 0.2` and
`t = 0.7`, appH L4441-4446), so an only-sufficient import would not close the
clause on the manuscript's own record. That is a reason not to make the adapted-
metric inversion the package's headline, and it is why this package does not.

It is **not** a reason to think the route worthless, and (S3) does not conflict
with it: Fredholmness of an adapted-metric quantization `a^w` requires no relative
bound with respect to an unweighted `P_0`. What (S3) removes is the route that
would have connected existence to convergence **inside the unweighted
`L^2`/`S_0` setting the state paragraph is stated in**, and it removes it for a
structural reason - the `y`-dependence of the coefficients of `P_1` - which tells
the next package where the missing ingredient sits: a free part whose resolvent
absorbs that `y`-dependence. That is exactly the bounded-geometry relaxation the
corpus names at appH L4473-4475 and leaves open, and exactly what the emergence
constraint forbids choosing by hand.

### 6. Comparison with the original target

The original target is the derivation of `ass:dictionary`. This package delivers
**none** of it: no Hilbert space beyond the recorded `L^2(R^4, dy)`, no Weyl map
beyond the recorded one, no continuum limit, no per-order error in `Theta`, no
Presentation-A carrier. It delivers the operator-level link for **one clause** of
route (b) sub-problem 1, as four established statements plus one bounded negative.

---

## Claim classification

Per CLAUDE.md rule 6. `EST` = established identity or derivation; `CON` =
conditional result; `IN` = phenomenological or corpus input, not derived here;
`CJ` = conjecture or mechanism; `UNR` = unresolved step.

| # | claim | class | src / control |
|---|---|---|---|
| C1 | `P_X = P_0 + epsilon P_1 + epsilon^2 P_2` exactly; the recorded `P_0/P_1/P_2` actions; the recursion; `S_0`; the `L(k)` and `M_1` datums; the criterion and sharp root | **IN** | appH L4196-4206, L4212-4214, L4394, L4398-4399, L4428-4446, L4436-4437; re-verified as recorded strings by check group H (16 byte searches + 2 perturbation controls) |
| C2 | `[a^l,phi]_star = i theta_0^{mn}(partial_m a^l)(partial_n phi)` for `deg a <= 2`, and `[y^l,phi]_star = i theta_0^{ln} partial_n phi` on the whole symbol algebra | **EST** | A1, A2 (raw series to `nmax=3`, residual 0); teeth A-CTRL (cubic dressing: 1/4 of components missed) |
| C3 | `P_0` constant-coefficient with symbol `L(k) = k^T K_w k`; `P_1` exactly second order with affine coefficients; `P_2` exactly second order with at-most-quadratic coefficients | **EST** | E1, E2, B1, B2; faithfulness of the extraction B3, B4 |
| C4 | Lemma A: `P_1 phi_t = (P_1 phi + t D_v phi)_t`, `D_v` constant-coefficient | **EST** | D1, D2, D3 (residual 0, including negative `t`); teeth D2b (unshifted form 0.437 on a degree-3 field), D2-second (2/49 outside the class), D-CTRL-third (`D_v = 0` for affine) |
| C5 | The concentration inequality `||P_1 phi_t|| >= t||D_v phi|| - ||P_1 phi||`; `P_1` unbounded on `L^2` whenever `D_v phi != 0`, linear rate | **EST** | Lemma A plus translation invariance of `||phi_t||` and of `||D_v phi_t||`; measured E6 |
| C6 | The composition symbol is the pointwise product `sigma_{P_1}/L` in both conventions; `P_0^{-1}` commutes with translation | **EST**, and **already recorded** at appH L4466-4468 | E3 (4/4 `y`-derivatives vanish); grid control E0 (5.12e-16). **Not claimed as new.** |
| C7 | Lemma B: `T_1 phi_t = (T_1 phi + t P_0^{-1} D_v phi)_t`; `T_1` unbounded on `L^2|_{S_0}` | **EST** | E5 (per-`t` residuals 5.12e-15 ... 2.51e-11); teeth E-CTRL (unshifted form 1.417e+00) |
| C8 | The witness `( |y|^2 - 4 ) e^{-|y|^2/2}` lies in `S_0` exactly, vanishing to second order at `k=0`; the bare Gaussian does not | **EST** | E4b (residual 0), E4-CTRL (`phi_hat(0) = (2 pi)^2`), E4c (grid zero mode 4.32e-06 removed by construction) |
| C9 | **Lemma C: `P_1` admits no finite relative bound with respect to `P_0`; the relative-boundedness hypothesis for analytic perturbation theory about `P_0 + epsilon P_1 + epsilon^2 P_2` is unavailable for this decomposition** | **EST** within the class of "Remaining open step"; **bounded negative** | E1 + Lemma A + E6; measured E6b (2.931 -> 6.684); teeth E-CTRL-third (affine ratio `t`-independent to 4.05e-14) |
| C10 | Lemma D: `P_2 phi_t` carries a `(t^2/2) Q_vv phi` term; `||P_0^{-1}(epsilon P_1 + epsilon^2 P_2) phi_t||` grows without bound, so the operator-norm Neumann criterion fails for every `epsilon != 0` on any witness with `Q_vv phi != 0` | **EST** | F1, F2, F3 (residual 0), F5 (`Q_vv phi_S != 0`, constants annihilated); NUM F4 (factor 8.50) |
| C11 | The affine subclass separates the two conclusions: `P_1` unbounded while `T_1` is the bounded scale-invariant multiplier `pi_1/L` | **EST** | G1 (residual 0), G2 (14/16), G3 (scale invariance residual 0), G-CTRL (`S_1/lambda_min = 4.3870`), C4, E-CTRL-third |
| C12 | The ratio growth at appH L4471-4472 is a `y`-dependence diagnostic, not an `L^2`-unboundedness diagnostic; the two conclusions joined by "so" at L4472-4473 are logically independent | **EST** (logical), given C5, C9, C11 | C4 + G2 + G3 |
| C13 | The 348 C4 ratios `16.8 -> 65.9` and the affine `2.83` | **IN** (numerical witness only) | appH L4471-4472; 348 review-r2.md L92. **Not re-measured here.** |
| C14 | `theta_0` non-degeneracy in the Darboux class; positivity of the weights on the Euclidean section; `xi = 1`; the scalar reduction of the label index | **IN** | corpus; unchanged by this package |
| C15 | Extending Lemma A/B/D to dressings of degree >= 3 (the rate becomes faster, not slower, because `D_v` then has linear coefficients and `||D_v phi_t||` is no longer translation-invariant) | **CJ / UNR** | not verified; recorded as an open extension, **not** a result |
| C16 | The matrix/label-indexed version of the concentration argument | **UNR** | the scalar reduction is used in the witness computation only; the mechanism is recorded corpus-wide and is label-blind, but the relaxation is **not verified here** |
| C17 | Kato analytic perturbation theory would connect existence to convergence **if** a relative bound held | **IN**, verification key `[CR]` | scout L104, L157; bib key `Kato1966` at `bib/namcg.bib:1076`. **No theorem statement imported.** |
| C18 | The corpus's Kato-Rellich uses (appH L6341, L6438, L6478, L11098-11109) concern a **different** operator pair and are untouched by C9 | **EST** (string-level) | read in full this task; see "Special instructions" |

---

## Proposed changes

**One file, one insert-only block.** `chapters/appH-microscopic-proofs.tex`.
No existing sentence is removed, replaced or reworded. The Problem A label region
(L4477-4490 denials and closer, and the status lines) is byte-identical before
and after.

**Anchor** (occurs exactly once in PRE; verified by search and by the generator's
anchor guard):

```latex
\paragraph{Missing step.}
Either route of the Problem~A item of Section~\ref{sec:ch17-done}:
```

PRE byte offset **594713**, PRE line **4492**, preceded by a CRLF blank line
(`pre[_i-4:_i] == b"\r\n\r\n"` asserted). The two-line form is **necessary**: the
one-line form `\paragraph{Missing step.}` occurs more than once (generator control
`single_line_ambiguous`).

**Placement.** The block is inserted immediately **before** the anchor, i.e. at
the **end** of the Problem A state-clause region, directly after the integrated
348 paragraph's closer at L4490 and its blank line at L4491. It therefore
**follows** the obstruction paragraph at L4453-4475 that it supplies the missing
step for, and **precedes** the `Missing step.` paragraph whose two routes it does
not alter.

**What is kept.** appH L4453-4475 (the obstruction paragraph, including the
sentence at L4469-4473 and the named relaxation at L4473-4475) stays **byte-
identical**. appH L4466-4468 (the composition-symbol note) stays byte-identical.
appH L4477-4490 (the denials and the status closer) stays byte-identical. The
`Missing step.` paragraph and everything after it shift by the payload length and
are otherwise untouched.

**Pins.**

| quantity | value |
|---|---|
| PRE | 1,874,194 B, sha1 `dcab5d3544d8f5c7686ae089a3576b635382bc44`, 11,808 CRLF, no BOM |
| anchor | PRE offset 594713, PRE line 4492, POST line 4581, count 1 |
| payload source | `payload_src_349_r1.tex`, 4,917 B, sha1 `38e9873d3e41c04ebb01e7cdcde1ee0856d00f3f`, LF-only, 88 lines, ASCII, no BOM |
| INS (CRLF payload) | 5,008 B, sha1 `9842a5da12190a3bc6bb9c5bad1508ab5fa445e8`, 89 CRLF |
| POST | `appH-spliced-349-r1.tex`, 1,879,202 B, sha1 `e8f4b9cd317ff5465cfd6e12360a5895a72d8105`, 11,897 CRLF |
| arithmetic | 1,874,194 + 5,008 = 1,879,202, 0 deletions; slice-recomputed POST identical |
| payload at POST lines | 4492-4580 (last content line 4579, blank join 4580) |
| refs used | `\ref{ass:dictionary}` (defined `chapters/ch03-matrix-action.tex:362`), `\ref{def:rhoD}` (defined `chapters/ch06-entanglement-equilibrium.tex:176`), `\ref{sec:ch17-done}` (in the anchor) |
| duplicate labels | none: `scripts/label_index.py` reports exactly **one** `defined:` line for each of `ass:dictionary` and `def:rhoD` |
| new `\cite` | **none**; the generator bans `\cite` (guard `ban:cite`), so no BibTeX entry and no `citecheck.py` run is needed |
| new labels | none |
| right margin | certificate Overfull \hbox total 1, **0 above 2.0 pt**, max **0.245 pt** - the same box numbers as the 347-r4 and 348-r1 baselines, so the text adds no breach |

**The payload, verbatim** (`payload_src_349_r1.tex`, converted to CRLF by
`pk.to_crlf_payload`; the integrator splices the CRLF form):

```latex
\paragraph{The operator-side link: the concentration step derived, and the obstruction relocated.}
This paragraph supplies the operator-level step that the obstruction paragraph
above records through a measured ratio, and relocates the obstruction. The class
is the constant-\(\theta_0\) Darboux class on the Euclidean section with weights
\(w\) and \(\xi=1\), a dressing \(a\) of degree at most two in the chart
coordinate \(y\), the scalar reduction of the label index used above, and
symbols whose Fourier transform vanishes at the origin. Four statements are new.

First, the Moyal commutator truncates exactly. For \(\deg a\le2\),
\[
  [a^l,\phi]_\star=\mathrm i\,\theta_0^{mn}(\partial_ma^l)(\partial_n\phi),
  \qquad
  [y^l,\phi]_\star=\mathrm i\,\theta_0^{ln}\partial_n\phi ,
\]
the second on the whole symbol algebra: the even Moyal orders cancel in a
commutator, the odd ones double, and the \(n\ge3\) terms of a quadratic \(a\)
vanish. The truncation fails at cubic degree, where the \(n=3\) term survives.
Hence \(\mathrm{ad}_{y^l}\) is the constant-coefficient first-order operator
\(\mathrm i\theta_0^{ln}\partial_n\), and \(P_0=\sum_lw_l\,\mathrm{ad}^2_{y^l}\)
is a constant-coefficient second-order differential operator with symbol
\(L(k)=k^{T}K_wk\); \(P_1\) and \(P_2\) are exactly second-order differential
operators whose coefficients are affine in \(y\), and at most quadratic in
\(y\), respectively.

Second, the concentration step. Write \(\phi_t(y)=\phi(y-tv)\), let
\(q_{bn}\), \(r_b\) and \(s\) denote the coefficients of \(P_1\) as a
second-order differential operator, and set
\[
  D_v=\sum_{bn}(\partial_vq_{bn})\,\partial_b\partial_n
      +\sum_b(\partial_vr_b)\,\partial_b ,
\]
a constant-coefficient second-order operator, because the coefficients of
\(P_1\) are affine. Then, exactly, and with no inequality beyond the triangle
inequality,
\[
  P_1\phi_t=\bigl(P_1\phi+t\,D_v\phi\bigr)_t .
\]
The term \(D_v\phi\) must be shifted together with \(\phi\): the unshifted form
\(P_1\phi_t=t\,D_v\phi+(P_1\phi)_t\) is false whenever \(D_v\phi\) is
non-constant. Since \(\|\phi_t\|=\|\phi\|\),
\[
  \|P_1\phi_t\|\ \ge\ t\,\|D_v\phi\|-\|P_1\phi\| ,
\]
so \(P_1\) is unbounded on \(L^2\) whenever \(D_v\phi\ne0\), at a rate linear
in \(t\). This is the concentration step, derived rather than measured.

Third, the obstruction sits on the composition, not on \(P_1\) alone. The
symbol of \(P_0^{-1}\) is \(1/L(k)\), which is \(y\)-independent, so every term
of the composition beyond the pointwise product \(\sigma_{P_1}/L\) carries a
\(y\)-derivative of \(1/L\) and vanishes; \(P_0^{-1}\) is therefore a Fourier
multiplier and commutes with translation. Hence \(T_1=P_0^{-1}P_1\) obeys
\[
  T_1\phi_t=\bigl(T_1\phi+t\,P_0^{-1}D_v\phi\bigr)_t ,
\]
and \(T_1\) is unbounded on the zero-mode subspace. Moreover
\(P_0\phi_t=(P_0\phi)_t\) freezes the denominator, so the ratio of
\(\|P_1\phi_t\|\) to \(\|P_0\phi_t\|\) grows without bound: \(P_1\) admits no
finite relative bound, and the relative-boundedness hypothesis on which
analytic perturbation theory about \(P_0+\epsilon P_1+\epsilon^2P_2\) would
rest is unavailable for this decomposition. The \(P_2\) contribution enters
the same family one order higher,
\[
  P_2\phi_t=\bigl(P_2\phi+t\,D_v^{(2)}\phi+\tfrac{t^{2}}{2}\,Q_{vv}\phi\bigr)_t ,
\]
with \(Q_{vv}\) constant-coefficient; whenever \(Q_{vv}\phi\ne0\) the
operator-norm Neumann criterion fails for every \(\epsilon\ne0\).

Fourth, the affine subclass separates the two conclusions recorded above. There
\(P_1\) acts as the degree-two homogeneous multiplier \(k^{T}M_1k\), hence is
unbounded on \(L^2\), while \(T_1\) is the scale-invariant multiplier
\(\pi_1(k)/L(k)\), hence bounded, and the criterion
\(\epsilon S_1+\epsilon^2S_2<\lambda_{\min}(K_w)\) is available. Unboundedness
of \(P_1\) on \(L^2\) therefore neither follows from nor implies unavailability
of the operator-norm Neumann criterion, and the ratio growth recorded above is
a \(y\)-dependence diagnostic rather than an \(L^2\)-unboundedness diagnostic.

These are statements within the class named above, for dressings of degree at
most two, on the scalar reduction of the label index, and on symbols whose
Fourier transform vanishes at the origin. They do not derive
Assumption~\ref{ass:dictionary}; they do not construct the Presentation-A
algebra or the algebraic inclusion generated by \(K_0\); they do not supply the
reduced state or the modular Hamiltonian of Definition~\ref{def:rhoD}; they do
not address the identification sub-problem; they do not extend the centre
beyond first order; no Lorentzian section is treated. The relative-bound
statement rules out one route to the resolvent series and establishes no
other; the bounded-geometry relaxation named above remains open. This paragraph
leaves Problem~A OPEN, CRITICAL PATH for the matrix-derived label, and its
completion PROGRAMME CONDITIONAL.
```

The fenced block reproduces `payload_src_349_r1.tex` verbatim except for the
terminating newline that a markdown fence requires: the source file ends with
`PROGRAMME CONDITIONAL.` and **no** trailing newline (87 LF, 4,917 B). The
integrator splices the FILE, converted to CRLF by `pk.to_crlf_payload` into the
5,008 B / sha1 `9842a5da...` INS, not this block.

**Stale passages elsewhere.** None. No other file cites the sentence at appH
L4469-4473 in a way this package makes false: `reports/graph/frontier.yaml`
`state_clause_bounded_scope_post348` records the 348 bounded scope and names the
obstruction as "carried by the `P_1` cross terms", which (S4) refines rather
than contradicts; ledger L11301/L11303 record the same narrowing. Both are
planning records with a single writer (the pathfinder / the orchestrator) and are
**not** edited here.

**Optional one-sentence replacement - recorded, NOT proposed for integration.**
The sentence at appH L4469-4473 could be tightened so that the two conclusions
are not joined by a single "so" whose second half the first does not entail.
The minimal replacement would keep the measured ratios as a `y`-dependence
diagnostic and state the unboundedness and the Neumann unavailability as two
separate conclusions, the second carried by the new paragraph. **This is not
proposed.** The 348 round-2 gatekeeper judged that inference correct with no
required action (review-r2.md L106, L110: "Integrate as-is", "No correction is
required"), and the dispatch's hard constraint excludes a package whose only
content is re-arguing or annotating integrated text. Recorded here so the author
and the orchestrator can decide separately; it needs no new derivation, since the
new paragraph already carries both conclusions.

---

## Verification scripts

All under `proposals/349-operator-side-link-state-clause/`. Every script was run
by me under a hard wall-clock cap via `scripts/run_capped.py`; every guard has an
injected positive control that must fire, and a dead control aborts the run.

| file | bytes | sha1 | what it checks |
|---|---|---|---|
| `verify_349_r1.py` | 40,959 | `9a420e5717f60f6b2916763a02a58165000f3423` | 61 checks and controls in 8 groups A-H |
| `verify_349_r1.py.v1.bak` | 39,697 | `98ce4f2b11f9d81435ace99eb45e07fa16765f9e` | the round-1 bytes, preserved before the r1b edit |
| `diag_349_e5.py` | 8,865 | `25689a0ebc871d21b586d17787e3362f55859784` | diagnoses the E5 grid residual as box truncation (EXP vs DIR routes + WRAP column) |
| `payload_src_349_r1.tex` | 4,917 | `38e9873d3e41c04ebb01e7cdcde1ee0856d00f3f` | the payload source (LF-only) |
| `payload_src_349_r1.tex.v1.bak` | 4,911 | `5ca926ae1636e921575e41205e2ba3578e2d1491` | the round-1 payload source, preserved |
| `make_payload_349_r1.py` | 25,736 | `273d6aad7fabe07b716a0800c03e17a4776e752c` | generator: 61 controls, 0 dead; writes the spliced file |
| `make_payload_349_r1.py.v1.bak` | 25,738 | `b7b7b3c1bf18e4c7a9b79ff454ebc182562ede24` | the round-1 generator, preserved |
| `patch_349_r1b.py` | 13,906 | `b2869a498f1e5defac7ee11fc5bbfee16337389a` | the asserted, idempotent, backed-up byte surgery behind the r1b revision |
| `appH-spliced-349-r1.tex` | 1,879,202 | `e8f4b9cd317ff5465cfd6e12360a5895a72d8105` | the certified spliced file (the integration payload) |
| `proposal-r1.md` | -- | -- | this proposal; a file cannot pin its own bytes, so its sha1 and size are reported in the dispatch reply |
| `proto_349.py` | 11,666 | `321b4279c6c43ce67dcc5547637bd535db1bc033` | the standalone prototype that produced the first Moyal/`P_1`/`P_2` numbers |

Saved outputs: `output_verify_349_r1.txt` (round 1, 60 checks, 159.3 s),
`output_verify_349_r1b.txt` (current, 61 checks, 0 failures, 116.5 s),
`output_diag_349_e5.txt` (69.3 s, 0 failures), `output_gen_349_r1b.txt`
(GENERATOR PASS, 61 controls, 0 dead), `output_cert_349_r1.txt` and
`output_cert_349_r1b.txt` (CERT PASS, 32.8 s). Superseded outputs are preserved,
not deleted, on the 348 precedent.

### Reproduction pack

Run from the repository root. Every command is capped; a capped run prints
`CAPPED rc=124` and is a result, not a pending step.

```
# 1. the r1b revision (idempotent; PATCH PASS)
python -I scripts/run_capped.py --timeout 120 -- python -I proposals/349-operator-side-link-state-clause/patch_349_r1b.py
#    expected: "PATCH PASS"; payload source 4917 B sha1 38e9873d...;
#              INS 5008 B sha1 9842a5da...; POST 1879202 B sha1 e8f4b9cd...

# 2. the verification pack (61 checks / controls, 0 failures, ~117 s)
python -I scripts/run_capped.py --timeout 560 -- python -I proposals/349-operator-side-link-state-clause/verify_349_r1.py
#    expected: "RESULT                : ALL CHECKS AND CONTROLS PASS"
#    invariants: A1/A2 residual 0; D2/D3 residual 0; E5 per-t residuals
#      5.12e-15, 1.19e-13, 2.12e-13, 2.51e-11 (tolerance 1e-8);
#      E4b residual 0; E6b ratio 2.931 -> 6.684; F2/F3 residual 0;
#      F5 ||Q_vv phi_S|| = 823.1446, constants annihilated; G1/G3 residual 0;
#      G-CTRL S_1/lambda_min = 4.3870; H0 appH pin dcab5d35... matched
#    teeth that MUST fire: A-CTRL, C-CTRL x2, D-CTRL x3, E-CTRL x2, E4-CTRL, E0

# 3. the grid-residual diagnostic (69.3 s, 0 failures)
python -I scripts/run_capped.py --timeout 200 -- python -I proposals/349-operator-side-link-state-clause/diag_349_e5.py
#    expected: "failures 0"; EXP vs DIR max gap 1.944e-12; t=6 residual
#      7.546e-06 with WRAP 1.672e-06

# 4. the generator (1.0 s; GENERATOR PASS, 61 controls fired, 0 dead)
python -I scripts/run_capped.py --timeout 300 -- python -I proposals/349-operator-side-link-state-clause/make_payload_349_r1.py
#    expected: "GENERATOR PASS"; "wrote ... appH-spliced-349-r1.tex
#      (1879202 B, sha1 e8f4b9cd317ff5465cfd6e12360a5895a72d8105)"

# 5. the out-of-repo compile certificate (32.8 s; CERT PASS)
python -I scripts/run_capped.py --timeout 400 -- python -I scripts/payload_kit.py cert "C:/Users/redgi/AppData/Local/Temp/namcg349certB" chapters/appH-microscopic-proofs.tex=proposals/349-operator-side-link-state-clause/appH-spliced-349-r1.tex --probe "concentration step" --probe "derived rather than measured" --probe "dependence diagnostic" --probe "affine subclass separates" --probe "Neumann criterion fails for every" --probe "PROGRAMME CONDITIONAL"
#    expected: "CERT PASS"; rc=[0,0,0,0]; undefined citations 0, undefined
#      references 0, multiply defined 0; Overfull hbox total 1, >2.0pt 0,
#      max 0.245pt; 732 pages; probes 3/1/1/1/1/123; git diff --check rc=0;
#      trailing-space control FIRED; scratch trees removed: True
```

Kit and tooling lines, pasted from the runs:

```
SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)
payload guards: CLEAN
package guards: 72 (53 req + 19 ban), injected controls fired: 19
kit check_payload: CLEAN
POST arithmetic: 1874194 + 5008 = 1879202  OK; slice-recomputed POST identical
POST pin OK (e8f4b9cd317ff5465cfd6e12360a5895a72d8105, 1879202 B, 11897 CRLF); payload at POST lines 4492-4580, anchor at POST line 4581
CERT PASS
```

### The r1b revision: three defects in my own artifacts, found and fixed

Recorded in full because two of them are the failure classes this repository has
been bitten by before, and because the first version of the fix was itself
vacuous.

1. **The payload dropped a qualifier its own pack carried.** The round-1 payload
   said "with `Q_{vv}` a nonzero constant-coefficient operator, so the
   operator-norm Neumann criterion fails for every `epsilon != 0`". A nonzero
   operator does not entail a nonzero value on the field of the translation
   family. The pack's F3 message already said "whenever `Q_vv phi != 0`"; the
   payload now says the same, and the new check **F5** proves the qualifier
   holds on the recorded witness. No mathematical content changed.
2. **The first insertion of F5 was vacuous.** The argument tuple was passed as a
   third positional argument instead of being applied with `%`, so `ok()`
   received a non-empty tuple as its condition - always truthy - and printed
   PASS with the `%.4f` placeholders unexpanded, the condition never evaluated.
   Caught by reading the saved output, not by the harness. This is the item-117
   failure mode.
3. **The harness accepted a non-bool condition.** `ok()` and `ctrl()` now assert
   `isinstance(cond, (bool, np.bool_))`, so a stray tuple, list or ndarray can
   never pass a check again. All 61 checks and controls were re-run under it.

The revision was applied by `patch_349_r1b.py`: asserted single-occurrence byte
replacements, idempotent, with the round-1 bytes of all three edited files backed
up under `.v1.bak` and their sha1s printed (the item-118 lesson). Two controls in
that script fired during development and are the reason it is shaped as it is:
an anchor-indentation mismatch (0 occurrences instead of 1) and a genuine
no-op pin (`INS_CRLF` unchanged at 89), which the script now reports rather than
failing on.

---

## Decisions Taken

**D1. Attack both halves of the operator-level link in one package.** The
dispatch required the choice to be made from the mathematics, not from any
ranking. Both halves are consequences of **one** derivation family - the
translation-concentration identity and its `P_2` second-order refinement - on
**one** witness, and the convergence half (Lemma C) cannot be stated without
Lemma A and Lemma B, whose proof is the obstruction half's content. Splitting
them would duplicate the Moyal truncation, the witness construction, the `S_0`
verification and the grid machinery in two packages. Rejected alternatives:
obstruction-side only (leaves Lemma C's own prerequisites to be re-derived);
convergence-side only (impossible, by the same dependency). The scout's net
verdict recommends the pairing (existence-and-Fredholmness combined with the
analyticity step), so the pairing is not my invention; only the choice of which
half to attack first was mine, and the mathematics made it non-choice.

**D2. Do not edit the existing sentence at appH L4469-4473.** The 348 round-2
gatekeeper judged the compressed inference correct with no required action
(review-r2.md L106, L110), and the dispatch's hard constraint excludes a package
whose content is re-arguing or annotating integrated text. The payload records
the derived concentration step and the logical independence of the two
conclusions as **new** insert-only text. A one-sentence replacement is recorded
in "Proposed changes" and explicitly **not** proposed. Rejected alternative:
replacing L4472-4473 in the same splice, which would have converted an additive
derivation package into a correction package without a gatekeeper-accepted
correction to justify it.

**D3. Kato is `[CR]` only, and Lemma C is stated as a derived lemma, not an
imported theorem.** The payload names "analytic perturbation theory" with **no**
`\cite` and **no** theorem statement; the obstruction is proved from the
translation identity (E1 + Lemma A + E6) and needs nothing from Kato's chapters.
The generator bans `\cite`, so no BibTeX entry and no `citecheck.py` run is
required. Rejected alternatives: importing the Kato-Rellich theorem as verified
content (forbidden by the dispatch and by the scout's own limit (i)); citing
`Kato1966` as support for Lemma C (the bib record exists at
`bib/namcg.bib:1076` and the corpus uses it elsewhere, but `VERIFIED` would mean
the record exists, not that it supports this claim).

**D4. The witness is `( |y|^2 - 4 ) e^{-|y|^2/2}`, not the bare Gaussian.**
`S_0` requires `phi_hat(0) = 0`; the bare Gaussian has `phi_hat(0) = (2 pi)^2 != 0`
(control E4-CTRL). The chosen witness vanishes to second order at `k = 0`
(E4b, exact, residual 0). Rejected alternative: using the bare Gaussian and
projecting out the zero mode, which would have made the `T_1` statement depend on
a regularization the corpus does not record.

**D5. The grid `t` range is `t <= 4`, not `t <= 6`.** Measured box truncation
(`diag_349_e5.py`), not a failure of the identity: at `t = 6` the residual is
7.546e-06 and is tracked exactly by the WRAP column (1.672e-06). The restriction
is disclosed in the pack's own printed diagnostics. Rejected alternative:
enlarging the box, which costs `NG^4` memory and compile time for no gain in
rigour, since the identity is proved exactly symbolically in D2/D3/F2/F3 and the
grid is a numerical witness only.

**D6. The E5 tolerance is 1e-8 with the per-`t` residuals printed, not 1e-9.**
The measured residual is a grid effect; a 1e-9 threshold would have failed a true
identity (the round-1 value was 7.55e-06 at the then-larger `t` range). The teeth
control E-CTRL reports 1.417e+00 for the wrong form, five orders above the
tolerance, so the check still discriminates. Rejected alternative: keeping 1e-9
and excluding `t = 4`, which would have thrown away the largest residual and
hence the weakest link in the numerical evidence.

**D7. Record the independence finding without editing the integrated text.**
Favours the derivation: the new paragraph carries both conclusions separately and
provably, so a future integrator has the material whether or not the old sentence
is ever touched. Rejected alternative: leaving the independence finding in the
proposal only, which would bury a result the manuscript's own readers meet at
L4472-4473.

**D8. Do not propose 348's ranked avenue 1 (the 20-dimensional constant-sandwich
family) as the next package.** Ledger L11305 ranks it first because on that
family "one of the two recorded obstructions disappears". This package narrows
that promise **conditionally**: the concentration growth of Lemma A is carried by
`partial_v q_1`, and the 348 round-2 gatekeeper recorded (ledger L11303, and
review-r2.md L94-106) that `sigma_{P_1}` stays `y`-dependent with a nonzero
gradient in all four directions **even when the sandwich vanishes identically**.
If that holds on the 20-dimensional family, Lemma C applies to it too and the
family does **not** remove the relative-bound obstruction. **This is not verified
here** - I did not construct a member of that family - and it is recorded as a
cheap check for a later package, with the conditional clearly marked. Rejected
alternative: proposing it now, which would have been a bounded no-go extension
into a further named class, the lowest-value outcome under the 2026-11-20
directive while positive-aimed avenues are open.

**No `RESEARCHER-DECISION` flag was received with this dispatch.** The two
judgement calls above (D1, D8) were resolved in favour of the NAMCG infrared /
full-GR derivation without deferring to the author.

---

## Milestone assessment

**Routine. No trigger fires.** Reasons, each against `MILESTONE.md`'s trigger
classes:

- **No critical-path step derived.** Problem A stays OPEN; the state clause beyond
  the affine subclass is still open; `ass:dictionary` is derived nowhere.
- **No missing link closed without new unsupported inputs.** The concentration
  step is closed, but it closes a gap **inside** an already-integrated bounded
  positive, not a gap on the critical path.
- **No label change, proposed or made.** The payload's closer restates the ledger
  verbatim at the same values.
- **No merged claim shown wrong.** Both conclusions at appH L4472-4473 are true,
  and the 348 gatekeeper judged the inference correct with no required action.
  (S4) shows the two are *logically independent*, which is a refinement of the
  record, not a falsification of it.
- **No core change.** No definition, assumption or scope statement is touched;
  the package is additive.
- **Lemma C does not overturn a milestone.** It rules out a route the manuscript
  does not claim. The only source that ranked that route is the SME scout, which
  itself labelled it `[CR]` with content not verified and recorded that "the
  relative-bound estimate is one NAMCG has not stated, so the derivation is
  INTERNAL to NAMCG" (frontier `scout_missing_step_answer_post349`, limit (ii)).
  A bounded negative against an unverified lead is not a milestone.

If the gatekeeper disagrees and reads (S4) as a `PRIOR-CLAIM-ERROR` against appH
L4472-4473, the concrete mathematical reason it is not: the sentence asserts two
conclusions, both of which survive, and the 348 review had already demoted the
ratios to a witness. The error class would have to be "the word *so* asserts an
implication", which is a wording matter the granting review explicitly declined
to act on.

---

## Status-label recommendation

**None.** Problem A stays **OPEN**, **CRITICAL PATH for the matrix-derived
label**, completion **PROGRAMME CONDITIONAL**. No label, priority or completion
classification is added, removed, changed or implied anywhere in this package;
the payload's closer restates the ledger verbatim at the same values, and the
generator's kit guard `closer` plus three injected mutation controls enforce it.

Critical-path list re-derived from the current sources for this task: `ch17`
L713-718 requires all critical-path problems DERIVED for the
*matrix-derived* label; the ledger Counters line (L11309) and the frontier
`counts_note_post349` agree on the current accepted state (`accepted=15`,
ordinal 245 = package 348, next free ordinal 246, next proposal ID 349). The
frontier carries the head edge `A.beyond-first-order-algebra-all-orders` at rank
1 with state token `attempted-open` (frontier L5392 pre-pass, re-read this task
through `counts_note_post349` and `next_candidate_proposal_349_adjudicated_post349`).
**Affected labels: none.**

---

## Author decision needed

**None.** No label, scope, core-assumption or Chapter 17 change is required or
proposed. The optional one-sentence replacement at appH L4472-4473 is recorded in
"Proposed changes" as **not proposed for integration**; if the author or the
orchestrator later wants it, it needs no new derivation and can go through a
normal round.

---

## Remaining open step

**For the state clause beyond the affine subclass** (the clause this package
attacks): an operator-level parametrix for
`P_0 + epsilon P_1 + epsilon^2 P_2` on `S_0` whose construction does **not**
require a relative bound with respect to `P_0` in the unweighted `L^2` norm.
(S3) shows the unweighted route is closed; the missing ingredient is a free part
whose resolvent absorbs the `y`-dependence of `sigma_{P_1}`.

**For the original target** (`ass:dictionary`): still all of it - the Hilbert
space, the Weyl map, the continuum limit, the error at each order in `Theta`, and
the Presentation-A carrier of `Phi^I{}_A` (ch17 L400-409). Nothing in this
package transfers to any of those five, except the general observation that the
`P_1` cross terms are where the state-clause obstruction lives, which is a
statement about route (b) sub-problem 1 only.

**Ranked open avenues, derivation-first** (author directive 2026-11-20: avenues
whose exploration could yield positive derivation-grade data for a named missing
step first; avenues whose only plausible outcome is the same no-go in a further
named class go at the bottom and are **not** proposed as the next package while
anything positive-aimed is open).

1. **A weighted or symbol-adapted free part** (POSITIVE-AIMED, first). The corpus
   names the relaxation itself at appH L4473-4475: "a bounded-geometry hypothesis,
   symbols with bounded derivatives in weighted norms, recorded here and left
   open". (S3) now sharpens what that costs: translation is **not** an isometry in
   a weighted `L^2(w)` norm, so `||phi_t|| != ||phi||` and the whole
   concentration argument fails - the weighted theory must change the **free
   part**, not just the norm. Under the emergence constraint the weight and the
   metric must be **constructed from the operator's own symbol**, in the pattern
   Chatzakou-Delgado-Ruzhansky arXiv:1811.12566 `[FT]` where the metric is built
   from `p(x) + q(xi)`; a fixed background phase-space metric or frame chosen by
   hand is excluded outright. A positive outcome here is a derivation-grade
   resolvent bound for `P_X` on `S_0` outside the affine subclass, which is
   exactly the named residue.
2. **A Fredholm / parametrix route in the spirit of Pilipovic-Prangoski
   arXiv:1904.11065 `[FT]`** (POSITIVE-AIMED, second). (S3) does **not** block
   this route: per the scout's full-text read, Fredholmness needs only
   `lambda_g -> infinity` and a **genuine** parametrix needs the strong
   uncertainty principle (Remark 4.7), and no relative bound enters. Its
   deliverable on that verified account is "the inverse exists, is a Weyl
   quantization of a symbol in a controlled class, and `a^w` is Fredholm", **not**
   that the `epsilon`-recursion converges - and the Neumann series inside the
   proof of Theorem 3.5 requires the very bound NAMCG lacks. Combined with the
   sharp root criterion `r*` recorded at appH L4437-4440, however, it could yield
   a convergence statement on a named class, which is why it ranks above avenue 3
   and below avenue 1: it changes the topology rather than removing the
   `y`-dependence.
3. **348's ranked avenue 1: the 20-dimensional constant-sandwich family**
   (ledger L11305). **CONDITIONALLY narrowed by this package**, not closed: see
   D8. The cheap check is to construct one member with an identically vanishing
   sandwich and measure the four `y`-gradients of `sigma_{P_1}`; if they are
   nonzero, Lemma C applies and the family does not remove the obstruction.
4. **348's ranked avenue 3: generic `theta_0` with `theta_0^2 != -I`** (ledger
   L11305). Cheap generality check. Lemma A/B/D use only the Moyal calculus,
   which is `theta_0`-generic, and the 348 round-2 gatekeeper recorded that the
   sandwich identity holds for any non-degenerate `theta_0` with
   `A = theta_0^{-1} a`. It does **not** restore a relative bound: the growth
   argument never used `theta_0^2 = -I`.
5. **348's ranked avenue 4: quadratic dressings with linear and constant parts**
   (ledger L11305). Descriptive: the degree descriptors become caps rather than
   exact degrees. Lemma A still applies (it is stated for a general second-order
   operator with polynomial coefficients); the rate changes.

**At the bottom of the record, not proposed as the next package** (expected
output is the same no-go in a further named class):

6. Extending (S3) to dressings of degree >= 3. Claim C15 predicts the rate
   becomes **faster**, not slower, because `D_v` then has linear coefficients and
   `||D_v phi_t||` is no longer translation-invariant; the conclusion would need
   a growth factor, not a new idea. **Unverified.**
7. Extending (S3) to the matrix/label-indexed version. Claim C16. The mechanism
   is recorded corpus-wide and is label-blind, but the relaxation is **not
   verified here**.
8. A weighted-norm relative bound. Translation is not an isometry there, so the
   argument does not transfer in either direction; a no-go would need a different
   mechanism and would say nothing about avenue 1, which changes the free part.

**Hypothesis-by-hypothesis relaxation of (S3), as required by the 2026-11-20
directive.**

| hypothesis of (S3) | why it is needed | relaxation that could remove it | status |
|---|---|---|---|
| constant non-degenerate `theta_0`, Darboux normalisation `theta_0^2 = -I` | the Moyal calculus and the recorded `P_0/P_1/P_2` actions | generic non-degenerate `theta_0` with `A = theta_0^{-1} a` | **transfers**, avenue 4; does **not** restore a relative bound |
| Euclidean section, positive weights `w` | `L(k) > 0` so `P_0^{-1}` exists on `S_0` and `1/L` is bounded on the sphere | a Lorentzian section, or a sign-indefinite `w` | untested; the corpus treats no Lorentzian section, and `lambda_min(K_w) > 0` is used in the affine criterion |
| `xi = 1`, scalar reduction of the label index | the witness computation | run the concentration argument per label component | **unverified**, claim C16; the mechanism is label-blind |
| dressing of degree at most two | makes `deg q_1 = 1`, hence `D_v` constant-coefficient and the rate linear | degree >= 3 | **does not help**: the rate becomes faster (claim C15, unverified) |
| `D_v phi != 0` on the witness | the only genuine non-degeneracy; it drives the growth | a dressing whose `partial_v q_1` annihilates the chosen `phi` | fails exactly on the affine subclass, where (S4) shows `P_1` is unbounded by a **different** mechanism; the class is tight |
| the unweighted `L^2` norm | `||phi_t|| = ||phi||` and `||D_v phi_t|| = ||D_v phi||` | a weighted norm | **removes the argument entirely**, which is why avenue 1 must change the free part |
| the decomposition `P_X = P_0 + epsilon P_1 + epsilon^2 P_2` with `P_0` as the free part | `P_0` is what the relative bound is taken with respect to | a different free part, e.g. a symbol-adapted `P_0 + epsilon P_1` treated as unperturbed | **this is avenue 1**, and it is the only relaxation in the table that could yield a positive result |

---

## Special instructions for the gatekeeper

**Scope limits - what must not be asserted from this package.**

1. The payload makes **no numerical claim**. Every symbol in it (`L(k)`, `M_1`,
   `S_1`, `lambda_min(K_w)`, the criterion) is structural. The numbers `16.8`,
   `65.9` and `2.83` are quoted **from** the corpus at appH L4471-4472, not
   re-measured here (claim C13, input). Do not read any pack number as payload
   content.
2. (S3) is a **bounded negative about one route**. It does not say the resolvent
   series diverges, does not say `Q_X` does not exist, does not say the affine
   subclass criterion fails, and does not touch the bounded-geometry relaxation
   the corpus leaves open. The payload says this explicitly in its denials
   paragraph; check that the denials survive any rewording.
3. (S4) does **not** say the integrated sentence at appH L4469-4473 is false.
   Both conclusions are true. It says the two are logically independent and that
   the ratio witness cannot carry the first.
4. No closure by scope. The state clause beyond the affine subclass is open;
   `ass:dictionary` is derived nowhere; sub-problem 2 is untouched.

**The single most likely place to find a contradiction - and why there is none.**
The corpus invokes the Kato-Rellich theorem at appH L6341, L6438 and L6478 for a
**different operator pair**: a Dirac-type `K_0`/`K_prod` near a submanifold
`Sigma`, whose relative bound is established by an **edge estimate**
`||chi r nabla_u w|| <= C(||K_0 w|| + ||w||)` under the condition
`kappa delta < sqrt(2) - 1` (L6436-6438). And appH L11098-11109 is a paragraph
"Bounded obstruction: analytic source dependence reproduces the exponential-linear
class" about a ladder Hamiltonian
`H_lad(lambda) = H_lad(0) + lambda V + O(lambda^2)` "with `V` relatively bounded
with relative bound below one ... Analytic perturbation theory then gives an
affine gap at first order `\cite{Kato1966}`". Both passages **state the
relative-boundedness hypothesis explicitly** and both establish it by a mechanism
that has nothing to do with translation concentration. (S3) shows the hypothesis
fails for the `P_0/P_1/P_2` pair of the state clause. Please re-check this: it is
where a contradiction would live, and I claim the corpus's own practice supports
rather than refutes the finding.

**What is NOT new.** appH L4466-4468 already records that the composition
`P_0^{-1}P_1` has the pointwise symbol `sigma_{P_1}/L` because `1/L` is
`y`-independent and every Moyal correction vanishes. The payload's third statement
re-derives it (E3) and uses it; it is not claimed as new (claim C6). If the
payload is read as claiming that step, that is a misreading.

**What must be re-derived, not taken on trust.**

- C3's degree statements are about the **recorded** `P_1`/`P_2` actions at appH
  L4199/L4204, verified by a **faithful** extraction (B3/B4: the extracted
  `(q_1, r_1, s_1)` reproduces the raw-Moyal `P_1` on a degree-3 test field).
  Please confirm the recorded action is the one `D_v` refers to.
- The truncation is verified against the **raw series to `nmax = 3`**, not against
  the closed form (A1/A2). A-CTRL shows the class boundary at cubic degree.
- **The shift in Lemma A is load-bearing.** Any re-derivation that writes
  `P_1 phi_t = t D_v phi + (P_1 phi)_t` without shifting the `D_v phi` term is
  wrong for `deg phi >= 3` and will **pass** on quadratic test fields. That is
  the trap, and D2b (0.437) and E-CTRL (1.417e+00) are its controls.
- The witness is in `S_0` **exactly** (E4b, `phi_hat(k) = -(2 pi)^2 |k|^2
  e^{-|k|^2/2}`, residual 0), and the bare Gaussian is **not** (E4-CTRL). The
  grid zero mode is removed by construction, not assumed (E4c, 4.32e-06 relative).
- The E5 residual is **box truncation**, diagnosed by two independent evaluation
  routes agreeing to 1.944e-12 with a WRAP column that tracks it. The first
  version of `diag_349_e5.py` was **CAPPED at 560 s without terminating**
  (`CAPPED rc=124 wall=560.5s`, recorded verbatim in its docstring) and its first
  shrunk version evaluated the DIR route **incorrectly**, giving an O(1) residual
  and a false verdict. The saved output is from the corrected version.
- The r1b revision contains a defect **I** introduced and removed: the first F5
  was vacuous (a truthy tuple as the condition). The harness now asserts a bool
  condition. Please re-run step 2 of the reproduction pack and confirm 61 checks,
  0 failures, and that the F5 line prints **expanded** numbers
  (`||Q_vv phi_S|| = 823.1446`, `||phi_S|| = 7.7279`, constants `0.0`).
- Certificate probes: the kit's PDF flattener deletes a hyphen at a line break,
  so a hyphenated probe can false-negative (142 such sites measured on the 348
  certificate). All six probes used here are space-separated with no hyphen, and
  all six returned >= 1 (3/1/1/1/1/123).

**Emergence.** The payload introduces **no** new object on any background metric,
no frame, no weighted inner product. `D_v`, `Q_vv`, `T_1` and `S` are built from
the operator's **own** coefficients; `P_0^{-1}` is the Fourier multiplier `1/L(k)`
of the recorded `L`. Nothing is chosen by hand. Spacetime and the metric stay
emergent.

**Citations.** The payload contains **no** `\cite` (generator guard `ban:cite`),
so no BibTeX entry is proposed and `scripts/citecheck.py` is not required. The
literature discussed in this proposal is carried with the scout's verification
keys preserved verbatim:

| item | key | how used here |
|---|---|---|
| T. Kato, *Perturbation Theory for Linear Operators*, Springer 1966; corpus bib key `Kato1966` at `bib/namcg.bib:1076` | `[CR]` | record cited only; **no theorem statement imported**; Lemma C is proved internally |
| Pilipovic-Prangoski, arXiv:1904.11065 | `[FT]` | the Fredholm/parametrix route, avenue 2; its Remark 4.7 and Theorem 3.5 limits carried from the scout's full-text read |
| Chatzakou-Delgado-Ruzhansky, arXiv:1811.12566 | `[FT]` | the emergence precedent for avenue 1: the metric built from the operator's own symbol `p(x) + q(xi)` |
| Pilipovic-Prangoski-Vindas, arXiv:1711.05628 | `[FT, partial]` | bounded result: convergent series purchased by Gevrey decay of the **coefficients**; Sections 4 and 5 not read |
| Cappiello-Rodino-Toft, arXiv:1306.6866 | `[FT]` | bounded result: no global calculus for intermediate factorial estimates; sharp inverse-symbol estimates open and difficult |
| Neff-Pompe, arXiv:1303.1387 | `[ABS]` | bounded result: Garding may be violated for formally positive quadratic forms with nonconstant coefficients |
| Ariza, arXiv:2611.37508 | `[ABS]` | carried as a lead only |
| Osnabrugge-Leedumrongwatthanakun-Vellekoop, arXiv:1601.05997 | `[FT]` | bounded result: a convergent Born series by a **freely chosen** frame; transfer to Weyl quantization is by analogy and labelled as such |

**Not imported, per the dispatch, and recorded as abandoned rather than cited**
(repository precedent `proposals/055-anti-wick-slice-nonzero-k/proposal-r1.md`
and `proposals/058-a-map-dictionary-derivation/proposal-r1.md`): the attribution
of Gevrey classes to Beals-Fefferman (the verified Beals-Fefferman output is the
spatially inhomogeneous pseudodifferential operators series I and II, CPAM 27,
1974); "Sato-RSS" (could not be identified); "the torus method" (not a pinned
named technique); and arXiv:1405.4462, whose arXiv comment field reads verbatim
"This paper is incorrect."

**Not independently verified this session:** the CONTENT of every `[CR]` and
`[ABS]` item above, and the author lists and titles of the `[FT]` items (carried
from the scout report, which I read at L11-20, L104, L130, L157 and whose
verification-key legend I reproduced). I verified the **records and the keys**,
not the mathematics behind them.

**Re-check these pins before relying on any line number:** appH
`dcab5d3544d8f5c7686ae089a3576b635382bc44` / 1,874,194 B / 11,808 CRLF;
frontier `2f5c9b337199cc9a47467f74dc64b127190d2165` / 6,527,177 B; scout
`2f04e7ef1dc91ce41b98bd9cc87c3a9ab5819779` / 67,682 B; ch17
`6da033e1db39ac3b0a5363af4c6d7b52ae972359` / 40,850 B. All four matched the
dispatch when re-hashed this task.

---

*End of proposal 349, round 1.*