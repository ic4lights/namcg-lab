# Proposal 352-composition-convention-clause, round 1

Target: the `PRIOR-CLAIM-ERROR` surfaced as finding M4 of the 351 gatekeeper review — a
composition-convention defect in already-merged text at `chapters/appH-microscopic-proofs.tex`
L4464-4469 and L4641-4645.

Round 1. No prior round exists for this proposal id.

---

## Result

**Established (derived from the matrix-side operator algebra, verified symbolically, 190
independent checks, 0 failures):**

1. **The corpus's stated reason at both sites is not the Kohn-Nirenberg reason and not the
   Weyl reason. It is a third thing: the one-sided rule.** A y-independent *left* factor makes
   the composition pointwise only under a rule that puts every y-derivative on the left factor
   and every k-derivative on the right factor. That rule is not a standard quantization. Under
   the standard (Kohn-Nirenberg) symbol the paragraph itself defines at appH L4465, the
   composition symbol is

   `\sigma_{P_1}/L - \mathrm i\,\nabla_k(1/L)\cdot\nabla_y\sigma_{P_1}`

   which is nonzero. Under the genuine antisymmetrized Weyl/Moyal product it is

   `\sigma^w_{P_1}/L - (\mathrm i/2)\,\nabla_k(1/L)\cdot\nabla_y\sigma^w_{P_1}`

   which is also nonzero. The vanishing claim therefore fails under **both** conventions the
   corpus could be read as using, and holds only under a rule the corpus never names.

2. **This refutes part of the 351 review's M4 finding, in the direction that makes the defect
   worse, not better.** M4 states that appH L4466-4468 gives "the **Weyl**-rule reason" and
   that "Weyl composition equals the pointwise quotient exactly"
   (`proposals/351-different-free-part-or-no-neumann/review-r1.md` L116 - "Both are the **Weyl**-rule reason: in `a⋆b = Σ_n (i/2)^n/n! θ^{αβ}(∂_y^α a)(∂_k^β b)` a y-independent left factor kills every n≥1 term.").
   The formula M4 quotes is itself one-sided — all y-derivatives on `a`, all k-derivatives on
   `b` — not the antisymmetrized Moyal product. Under the antisymmetrized product a
   y-independent left factor kills only the `(∂_y a)(∂_k b)` half of the order-1 term; the
   `-(∂_k a)(∂_y b)` half survives. M4's headline (the reason is not the KN reason) is correct;
   its identification of the reason *as* the Weyl reason, and its claim that the Weyl
   composition is pointwise, are not.

3. **The definition at appH L4464-4465 is CORRECT and is not the outlier.** The conjugation
   formula `\sigma_{P_1}(y,k)=e^{-\mathrm ik\cdot y}P_1e^{\mathrm ik\cdot y}` *is* the standard
   (Kohn-Nirenberg) symbol, verified by applying `e^{-ik·y} P_1 e^{ik·y}` to the constant
   function `1` directly, with no symbol rule assumed and no bridge used. So the defect is in
   the two **reason clauses**, not in the definition. No definition change is needed, and no
   protocol 3(c) definition-change trigger arises from this package.

4. **The unboundedness conclusion survives, exactly as M4 said.** The KN correction is
   homogeneous of k-degree `-1` and of y-degree `0`, so the composition symbol is still an
   unbounded polynomial in `y` at fixed `k\ne0`, still lies in the Shubin class `\mathrm{sg}^{0,1}`,
   and the mapping `H^{s,r} \to H^{s,r-1}` at appH L4560-4561 is unaffected. The separately
   derived concentration step at appH L4619-4639 is untouched.

5. **Nothing else in the manuscript depends on the vanishing claim as a load-bearing step.**
   The word "therefore" at appH L4644 is the only dependency: it makes "P_0^{-1} is a Fourier
   multiplier" look like a consequence of the composition rule. It is true independently,
   because `P_0` has constant coefficients. The proposed correction removes the non-sequitur by
   replacing "therefore" with "because `P_0` has constant coefficients".

6. **The KN-to-Weyl bridge is RESOLVED, not unresolved, and is NOT load-bearing.** The
   second-order coefficient is `c''/4`, decided by an independent 9x9 linear matching solve.
   The correction in this proposal rests only on `P_0^{-1}[y^\beta e^{ik\cdot y}] =
   (-\mathrm i)^{|\beta|}\partial_k^\beta[e^{ik\cdot y}/L]`, verified by applying `P_0` back.
   This supersedes the coordinator's instruction to record the bridge as unresolved with three
   candidate coefficients: one of the three is measured correct and the other two are measured
   wrong, and the resolving command is given in the reproduction pack.

**Proposed:** a minimal two-site correction (shape (b), a restatement entirely in KN terms),
`+458` bytes, zero new Overfull hboxes above 2pt, compile certificate PASS.

---

## Target and status

The defect sits inside the **Problem A** section of the problem-ledger appendix
(`chapters/appH-microscopic-proofs.tex` L4152 - "\paragraph{The state of the Gaussian action about the dressed coordinates: the"),
specifically in two paragraphs:

- the paragraph opened at appH L4366 - "\paragraph{The state clause in the affine dressing subclass: resolvent convergence (derivation within the clas", which contains site 1;
- the paragraph opened at appH L4593 - "\paragraph{The operator-side link: the concentration step derived, and the obstruction relocated.}", which contains site 2.

The Problem A ledger label, read from the current source:

`chapters/appH-microscopic-proofs.tex` L16 - "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label."

`chapters/appH-microscopic-proofs.tex` L17 - "Completion: PROGRAMME CONDITIONAL. The target is the Problem~A item"

The original target of Problem A, from the ledger entry itself:

`chapters/appH-microscopic-proofs.tex` L18 - "of Section~\ref{sec:ch17-done}: Assumption~\ref{ass:dictionary}"
`chapters/appH-microscopic-proofs.tex` L19 - "derived, or the chains of the other critical-path problems re-derived"
`chapters/appH-microscopic-proofs.tex` L20 - "without invoking it. Neither is achieved; the general"

The status clause closing the relevant neighbourhood, which this package does **not** touch:

`chapters/appH-microscopic-proofs.tex` L4252 - "Problem~A OPEN, CRITICAL PATH for the matrix-derived label, and its completion"
`chapters/appH-microscopic-proofs.tex` L4253 - "PROGRAMME CONDITIONAL."

**Derivation classification of this package: PROGRAMME-CONDITIONAL.** Nothing here derives a
missing step of the Problem A target. This is a correction to previously merged text of a
stated reason that is false under every standard quantization the corpus could mean, with the
conclusion preserved. It is a `PRIOR-CLAIM-ERROR` fix, not a derivation.

**Critical-path set re-derived from the current sources.** Chapter 17 requires A, B, C, D1, E,
F, G-derived and N at the full-GR / matrix-derived scope; H, I and J remain optional within
their stated scopes. Problem A is the only one this package touches, and it touches it only to
correct a reason clause. **No discrepancy between Chapter 17 and the problem-ledger appendix
was found on this target.**

**Discrepancy found, and it is internal to appH, not between the two recording sources.** The
corpus names the Weyl calculus for the symbol of `X^\mu` in the same paragraph chain that then
defines `\sigma_{P_1}` by Kohn-Nirenberg conjugation and calls it the "standard symbol":

`chapters/appH-microscopic-proofs.tex` L4164 - "\(\sigma^\mu=y^\mu+\epsilon a^\mu\) in the Weyl calculus of the constant block"
`chapters/appH-microscopic-proofs.tex` L4464 - "quadratic witness its standard symbol"

Neither of these two lines names a *pseudodifferential composition rule*, so the naming
inconsistency is not itself the defect and is not repaired here. It is recorded because it is
the reason a reader can be led to expect a Weyl composition at L4466. Note that for the
y-linear symbol `y^\mu + \epsilon a^\mu` the Weyl and KN symbols coincide (the bridge
correction carries `\partial_k\partial_y`, which annihilates a symbol linear in `y` with
k-independent coefficients), so the L4164 commitment does not discriminate between the two
conventions and cannot be used to argue that L4465 is a typo.

**Survey implication.** If 352 integrates it takes integration ordinal 248, which is a protocol
3(a) boundary under both the five-item reading in `CLAUDE.md` and the ten-item interval the
pinned debt implies, so the gatekeeper owes the literal full scan either way. **No 3(c)
definition-change trigger is added by this package**, because shape (c) is refuted on evidence
(see below) and the proposal changes no definition, assumption, scope statement or status
passage.

---

## Source reading

**Digest + targeted reads.** Not a full scan; this package changes no definition, assumption,
scope statement or status passage, so protocol 3(c) is not invoked by it.

Digest status: `scripts/make_digest.py --check` was run at dispatch. Per the standing note that
`DIGEST CURRENT` is vacuous on this permanently-dirty tree, the anchors below were re-pinned by
byte hash immediately before splicing (`PRE` sha1 `5e68dd9d80bbf9fbd7120147bc2b0f86c6f0af56`,
`1885536` B), not taken from the digest.

Read in full:

- `proposals/351-different-free-part-or-no-neumann/review-r1.md`, finding M4 (L112-128) and the
  corrected snippet (L229-238).
- `chapters/appH-microscopic-proofs.tex`: L12-25 (Problem A ledger label), L4152-4174,
  L4193-4224, L4248-4253, L4366-4380, L4455-4478, L4477-4500, L4550-4577, L4593-4609,
  L4619-4656, L4697-4731.
- `chapters/ch17-agenda.tex`, the Problem A item and the critical-path criterion.
- `scripts/verify_pairs.py` (full, 323 lines) — read before writing, because its capture is
  greedy to end of line and its zero-parse path reports `NOT CHECKED`, not `CLEAN`.
- `scripts/payload_kit.py` (full) — `GuardConfig`, `check_payload`, `replace_once`,
  `compile_cert`.
- `reports/ledger.md` tail, for the current ordinal series and the 351 M4 routing.

Every manuscript claim this proposal rests on is given below as a paired citation in the form
`path` L<nnn>-<mmm> - "verbatim quote". Incidental cross-references use the bare shorthand
"appH L4466" and carry no quote; they are not load-bearing and `scripts/verify_pairs.py` will
report them as unchecked, which is intended.

Unreadable files: none.

---

## Research and reasoning

### 1. Task 1 — which composition convention does the corpus actually use?

Counted over all 30 `chapters/*.tex` files, `2326226` bytes total
(`survey_352_r1.py`, output `output_survey_352_r1.txt`):

| term | hits | files |
|---|---|---|
| `Kohn` / `kohn` | **0** | - |
| `Nirenberg` / `nirenberg` | **0** | - |
| `Kohn-Nirenberg` | **0** | - |
| `anti-Weyl` | **0** | - |
| `weyl` (lowercase) | **0** | - |
| `standard symbol` | **1** | appH only |
| `Weyl` | 189 | appH 175, ch03 5, ch06 2, ch07 1, ch09 4, ch17 2 |
| `Moyal` / `moyal` | 114 / 7 | appH 110+4, ch03 4+3 |
| `star product` | 7 | appH |
| `Weyl order` / `Weyl-ordered` | 2 / 3 | appH |

**There is no pseudodifferential composition convention stated anywhere in the corpus.** Every
one of the 189 `Weyl` and 121 `Moyal` hits concerns the constant-`\Theta` Moyal realization of
the Weyl algebra — the star product on functions of the spacetime coordinate, with bivector
`\Theta` — which is a *different object* from the composition symbol of a pseudodifferential
operator on `(y,k)`. The single `standard symbol` hit is appH L4464, the site under repair.

The two products the corpus does use are:

(i) the **y-space Moyal star product** with bivector `\theta_0`, used for commutators of
functions of `y`:

`chapters/appH-microscopic-proofs.tex` L4604 - "[a^l,\phi]_\star=\mathrm i\,\theta_0^{mn}(\partial_ma^l)(\partial_n\phi),"
`chapters/appH-microscopic-proofs.tex` L4606 - "[y^l,\phi]_\star=\mathrm i\,\theta_0^{ln}\partial_n\phi ,"

(ii) the **KN conjugation definition** of `\sigma_{P_1}`, at the site under repair:

`chapters/appH-microscopic-proofs.tex` L4465 - "\(\sigma_{P_1}(y,k)=e^{-\mathrm ik\cdot y}P_1e^{\mathrm ik\cdot y}\) is"

Product (i) *is* pointwise for a y-independent left factor, and group H5 verifies it reproduces
the corpus commutator exactly with the corpus sign. But product (i) is a product on functions of
`y` alone, whereas the composition `P_0^{-1}P_1` is a composition of operators, whose symbol
lives on `(y,k)`. **The corpus silently switches between the two at L4466-4468**: it defines
`\sigma_{P_1}` as a pseudodifferential symbol by (ii), then gives a reason that is only valid
for the function product (i). That switch, not a KN-versus-Weyl choice, is the actual defect.

For completeness, the y-space commutator truncation the corpus relies on:

`chapters/appH-microscopic-proofs.tex` L4602 - "First, the Moyal commutator truncates exactly. For \(\deg a\le2\),"

### 2. Task 2 — what the stated reason actually is, and what is true under each convention

**The KN rule, derived from scratch.** For `a(y,D)` with `a` a polynomial in `D` and `k \leftrightarrow
D = -\mathrm i\partial_y`,

`a(y,D)\,[b(y,k)e^{\mathrm ik\cdot y}] = e^{\mathrm ik\cdot y}\,[(a(\cdot+\mathrm ik))(D)\,b(\cdot,k)](y)`

gives the composition symbol

`\sigma^{KN}_{AB}(y,k) = \sum_\alpha \frac{1}{\alpha!}\,(\partial_k^\alpha a)\,(D_y^\alpha b)`

with first-order term `-i(\nabla_k a)\cdot(\nabla_y b)`. This is the series the 351 review
writes at `proposals/351-different-free-part-or-no-neumann/review-r1.md` L118 - "−i Σ_j (∂_{k_j} 1/L)(∂_{y_j} σ_{P_1}) − ½ Σ_{j,l} (∂²_{k_jk_l} 1/L)(∂_{y_jy_l} σ_{P_1}) − …",
and it agrees term by term with my derivation. With `a = 1/L` and `b = \sigma_{P_1}`, and
`\nabla_y^2\sigma_{P_1}=0` (check A6, against appH L4559), the series truncates at first order:

`\sigma_{P_0^{-1}P_1} = \sigma_{P_1}/L - \mathrm i\,\nabla_k(1/L)\cdot\nabla_y\sigma_{P_1}`

verified directly (check C4, `direct - predicted = 0`) with a non-vacuous control C4c.

**The Weyl rule, derived from scratch.** The Weyl symbol of `P = \sum_\alpha c_\alpha(y)D^\alpha`
is obtained by Weyl-ordering, i.e. averaging over the distinct orderings of `y` and `D`
(`wo()` in `verify_352_r1_weyl.py`, checked in H1 against the two exact records
`WO[y_0D_0] = y_0k_0 - \mathrm i/2` and `WO[y_0D_0^2] = y_0k_0^2 - \mathrm i k_0`). The
composition symbol is then the antisymmetrized Moyal product

`a \star b = a\,\exp\!\left[\tfrac{\mathrm i}{2}
(\overleftarrow{\nabla_y}\!\cdot\!\overrightarrow{\nabla_k}
-\overleftarrow{\nabla_k}\!\cdot\!\overrightarrow{\nabla_y})\right] b`

whose order-1 term is `(\mathrm i/2)[(\partial_y a)(\partial_k b) - (\partial_k a)(\partial_y b)]`.
Verified by exact operator algebra on 8 monomial pairs plus the corpus `\sigma_{P_1}` (group H3,
all residuals `0`), with controls showing the n>=2 vanishing is a **disjunction** —
`\nabla_k^2 a = 0` **or** `\nabla_y^2 b = 0` — not `\nabla_y^2 b = 0` alone (H3g, H3h), and that
it fails outright for a y-dependent left factor (H3f).

With `a = 1/L` (y-independent) the first half dies and the second survives:

`\sigma^w_{P_0^{-1}P_1} = \sigma^w_{P_1}/L - (\mathrm i/2)\,\nabla_k(1/L)\cdot\nabla_y\sigma^w_{P_1}`

verified in H4 across 3 weight sets x `\kappa = 0..3` (12 configurations), each with
`deg_y = 0`.

**Measured values on the corpus witness.** At the default `k` (`KS`):

- KN correction: `-360000\,\mathrm i/4532641` (check C8)
- Weyl correction: `-180000\,\mathrm i/4532641` (check H4d)

At the off-default `k` (`KS2`):

- KN correction: `-2400451200\,\mathrm i/1640817049` (check C8)
- Weyl correction: `-1200225600\,\mathrm i/1640817049` (check H4d)

Exactly a factor of 2 in both cases, as the `-\mathrm i` versus `-(\mathrm i/2)` coefficients
require (control H4f). Both are nonzero. **The corpus's stated equality is false under both
conventions.**

**The one-sided rule.** Group D verifies algebraically, with no bridge, that under the rule
"every y-derivative on the left factor, every k-derivative on the right factor" a y-independent
left factor gives exactly the pointwise product (D1). This is the rule the corpus's reason
implicitly assumes, and it is the only one of the three under which the claim is true. It is not
a standard quantization: it is not KN, not Weyl, not anti-KN, and it is not associative in the
way a quantization must be for the symbol calculus to be usable. Control D1e records the
round-1 correction of my own earlier mislabelling: group D's `moyal_ps` was documented in the
first draft of this package as the Weyl composition symbol, which is false, and D1d's original
claim that "the corpus's claimed reason is the WEYL answer" was therefore also false. Both are
fixed in `verify_352_r1.py`; the fix is recorded here rather than hidden.

**Conclusion for task 2.** The corpus is inconsistent at exactly the point M4 identifies, but
the inconsistency is not "KN definition versus Weyl reason". It is "KN definition (L4465)
versus a one-sided reason (L4467-4468, L4642-4644) valid under neither the KN rule the
paragraph defines nor the Weyl calculus the corpus names at L4164". Since no single convention
is fixed by the corpus, **there is no convention clause to write** — a clause would have to
invent one. Shape (a) is therefore unavailable on the evidence, independently of the
unsoundness of the 351 snippet.

### 3. The three shapes, adjudicated on evidence

The coordinator asked for the comparison to be put in the proposal so the gatekeeper can
adjudicate rather than discover it.

**Shape (a) — a convention clause.** Rejected on two grounds.

- *No convention exists to point to.* The survey shows zero hits for Kohn, Nirenberg,
  Kohn-Nirenberg and anti-Weyl across all 30 files, and one hit for "standard symbol". A clause
  naming a convention would be introducing a convention the corpus has never fixed, which is a
  scope change to the paragraph's setup, not a correction of a false reason.
- *The 351 snippet is unsound as literally written*, as the coordinator recorded. It reads

  `proposals/351-different-free-part-or-no-neumann/review-r1.md` L233 - "pointwise symbol \(\sigma_{P_1}/L\) under the Weyl composition rule, where"

  attaching the symbol `\sigma_{P_1}` — which L4465 defines by KN conjugation — to the Weyl
  rule. The Weyl symbol of `P_1` is a different function from the KN symbol of `P_1`; they
  differ by the bridge, and control B2c shows they already differ at first order for a
  y-dependent coefficient (`c(y)\partial_1` has KN symbol `\mathrm i c k_1` but Weyl symbol
  `\mathrm i c k_1 - c'/2`). **This proposal does not propose that snippet.**

**Shape (b) — a restatement entirely in KN terms. CHOSEN.**

The paragraph's own definition at L4465 *is* the KN symbol (group B verifies this by direct
operator application, with no rule assumed). So a restatement in KN terms is internally
consistent with the paragraph, imports nothing new, names no convention the corpus has not
already fixed, and is exactly what checks C1/C4/C6/C7 establish. It is also the smallest change
that makes the stated reason *true*: the corrected text no longer asserts a vanishing, it
states the correction and explains why it does not affect the conclusion.

**Shape (c) — correct the definition at L4464-4465. REFUTED on evidence.**

The coordinator's hypothesis was that the definition is the outlier — that the rest of the
corpus is Weyl and this paragraph alone defines its symbol by KN conjugation. That hypothesis is
testable and it fails:

- Group B1 verifies `e^{-\mathrm ik\cdot y}\partial_1 e^{\mathrm ik\cdot y}\,1 = \mathrm i k_1`
  by direct operator application. Group B2 verifies that conjugation-on-1 of the corpus `P_1`
  equals the KN symbol computed by the polynomial route. Control B2c shows the conjugation
  route is *not* vacuous — it disagrees with the Weyl-ordered answer, so B2 is genuinely
  selecting KN and not measuring anything.
- The definition is therefore correct and standard. It is not an error, and correcting it would
  be introducing an error.
- Correcting it would also break two verified records that are cited downstream: appH L4466's
  "exactly of degree one in `y`" (check A4, `deg_y = 1`) and appH L4558's degree structure
  (check A5, `deg_k = 2`), both of which are confirmed against the definition *as written*.
- It would trigger protocol 3(c), since a definition change is a change to the core.

So the defect is in the two reason clauses and nowhere else, and shape (b) is the right shape.
The gatekeeper can check this in one line: run `verify_352_r1.py` and read group B.

### 4. What survives (task 3)

The conclusion the paragraph is built to support is unaffected:

- `\sigma_{P_1}` has y-degree 1 (A4) and vanishing second y-derivatives (A6), so the KN
  correction has y-degree 0 (C6). The composition symbol therefore still has y-degree 1 (C7),
  and

  `chapters/appH-microscopic-proofs.tex` L4468 - "every Moyal correction vanishes: the symbol is an unbounded polynomial"
  `chapters/appH-microscopic-proofs.tex` L4469 - "in \(y\) at fixed \(k\ne0\)."

  remains true as a statement about the symbol, though its stated *reason* does not.

- The correction is homogeneous of k-degree `-1` (G1, control G2c confirms the test is not
  vacuous since the pointwise product `\sigma_{P_1}/L` is not homogeneous of degree `-1`) and
  bounded in y (G2), so it lies in `\mathrm{sg}^{0,1}` and the Shubin claim stands:

  `chapters/appH-microscopic-proofs.tex` L4558-4561 - "sharp: \(\sigma_{P_1}\) has degree two in \(k\), degree exactly one in \(y\) and vanishing second \(y\)-derivatives, so \(P_1\) lies in the Shubin class \(\mathrm{sg}^{2,1}\) and \(P_0^{-1}P_1\) maps \(H^{s,r}\) to \(H^{s,r-1}\)"

  Note the stated ground for that claim is the *degree structure of `\sigma_{P_1}`*, not the
  vanishing claim, which is why the Shubin claim is independent of the defect.

- The concentration step, which is where the unboundedness is actually *derived* rather than
  measured:

  `chapters/appH-microscopic-proofs.tex` L4639 - "in \(t\). This is the concentration step, derived rather than measured."

  is untouched.

### 5. The bridge: resolved, and not load-bearing

The coordinator asked me to record all three candidate second-order coefficients as unresolved.
I did not do that, because the question turned out to be decidable by computation, and reporting
a decided quantity as unresolved would be the wrong record. The decision:

`verify_352_r1_bridge.py` builds the 9x9 matching matrix over the basis
`\{y_0^i k_0^j : i,j \in \{0,1,2\}\}` against the operator basis
`\{\partial_0^q y_0^p : q,p \in \{0,1,2\}\}`, solves it with `sp.Matrix(M).LUsolve` and reports
`det = I`, so the Weyl symbol is uniquely determined by matching. The matched symbol is
`-k_0^2 y_0^2 - 2\mathrm i k_0 y_0 + 1/2`, and the bridge truncated at order 2 equals it exactly
(B22, `difference = 0`); the order-0 and order-1 truncations do not (controls B20, B21, with
residuals `2\mathrm i k_0 y_0 - 1/2` and `-1/2`). The measured order-2 term is `1/2`, and with
`c = y_0^2` we have `c'' = 2`, so:

- `c''/4 = 1/2` — **correct** (the naive exponential bridge);
- `c''/6 = 1/3` — wrong;
- `-c''/4 = -1/2` — wrong.

Two of the three hand routes I had carried were wrong, and the bridge is now resolved.

**It is not load-bearing for the correction I write.** The KN derivation in group C uses only

`P_0^{-1}[y^\beta e^{\mathrm ik\cdot y}] = (-\mathrm i)^{|\beta|}\,\partial_k^\beta[e^{\mathrm ik\cdot y}/L]`

for `|\beta| \le 2`, verified by applying `P_0` back (check C1, `0 failures`, control C1c
confirms a wrong power of `-i` breaks it). No bridge, no Weyl symbol, no second-order
coefficient enters. And for the two symbols the proposal actually uses, `\nabla_y^2\sigma_{P_1}
= 0` (B6) and `\nabla_y^2\sigma_{T_1} = 0` (B7), so the bridge truncates at first order for them
anyway and the second-order coefficient never enters. Control B8 confirms the truncation premise
is not vacuous — it fails for the y-degree-2 symbol used in the matching.

So, plainly: **the bridge is not load-bearing. It is a separate, now-closed item.** The three
hand routes are recorded above as wrong, with the resolving command in the reproduction pack,
so the gatekeeper can re-decide it rather than take it on trust.

### 6. Task 4 — does anything else depend on the vanishing claim?

Scanned. The claim as stated appears at exactly two places, appH L4468 and L4643-4644:

`chapters/appH-microscopic-proofs.tex` L4643 - "of the composition beyond the pointwise product \(\sigma_{P_1}/L\) carries a"
`chapters/appH-microscopic-proofs.tex` L4644 - "\(y\)-derivative of \(1/L\) and vanishes; \(P_0^{-1}\) is therefore a Fourier"

A corpus-wide search for `correction vanishes`, `and vanishes`, `pointwise product` and
`Fourier multiplier` returned no other candidate in the Problem A chain. The three places that
could have depended on it do not:

1. **The Shubin claim (appH L4558-4561).** Its stated ground is the degree structure of
   `\sigma_{P_1}`, not the vanishing. Group G verifies the correction changes neither the
   k-homogeneity nor the y-boundedness, so the mapping `H^{s,r} \to H^{s,r-1}` is unaffected.
2. **The `T_1` identity chain (appH L4645-4653).** It rests on `P_0^{-1}` being a Fourier
   multiplier, which is true independently because `P_0` has constant coefficients:

   `chapters/appH-microscopic-proofs.tex` L4213 - "so \(P_0\) acts as multiplication by"
   `chapters/appH-microscopic-proofs.tex` L4214 - "\(L(k)=\sum_lp_l^2=k^{T}K_wk\), \(K_w=\theta_0^{T}w\theta_0\), reproducing the"

   and the integrability step likewise:

   `chapters/appH-microscopic-proofs.tex` L4650 - "\(P_1\phi\) and of \(D_v\phi\) both vanish, so \(1/L\) applied to either is"

3. **The unboundedness-on-`L^2` conclusion (appH L4470-4473).** Separately derived by the
   concentration step, and the symbol's y-degree is preserved (C7).

**The one dependency is the word "therefore".** At appH L4644 the Fourier-multiplier conclusion
is presented as a consequence of the composition rule. Once the reason is corrected, that
inference is a non-sequitur even though its conclusion is true. The site-2 correction removes it
by replacing "therefore" with "because `P_0` has constant coefficients". This is the only
downstream consequence of the defect that the correction has to handle, and it is handled.

**This is not a bigger finding than M4.** Nothing load-bearing rests on the vanishing claim.

---

## Claim classification

| # | claim | class |
|---|---|---|
| 1 | `\sigma_{P_1}(y,k)=e^{-ik\cdot y}P_1e^{ik\cdot y}` as defined at appH L4465 is the standard (KN) symbol | **established identity**, verified by direct operator application (B1, B2, control B2c) |
| 2 | The KN composition symbol of `P_0^{-1}P_1` is `\sigma_{P_1}/L - \mathrm i\nabla_k(1/L)\cdot\nabla_y\sigma_{P_1}` | **established identity**, derived from the KN rule and verified directly (C1, C4, control C4c) |
| 3 | The Weyl composition symbol is `\sigma^w_{P_1}/L - (\mathrm i/2)\nabla_k(1/L)\cdot\nabla_y\sigma^w_{P_1}`, not the pointwise product | **established identity**, verified by exact operator algebra on 8 monomial pairs plus the corpus symbol (H3, H4) |
| 4 | The corpus's stated reason is valid only under a one-sided rule that is not a standard quantization | **established**, given 2 and 3 (D1, D1e, H5) |
| 5 | The correction is y-independent, k-homogeneous of degree `-1`, and the composition symbol keeps y-degree 1 | **established identity** (C6, C7, G1, G2) |
| 6 | The unbounded-polynomial conclusion, the Shubin mapping and the concentration step are unaffected | **established**, given 5 and the corpus's own stated ground for the Shubin claim (G2, A4-A6) |
| 7 | `P_0^{-1}` is a Fourier multiplier because `P_0` has constant coefficients | **established**, and already in the corpus at appH L4213-4214 |
| 8 | The KN-to-Weyl bridge second-order coefficient is `c''/4` | **established**, decided by an independent 9x9 matching solve (B1, B22, controls B20, B21, B3-B5) |
| 9 | The corpus states no pseudodifferential composition convention anywhere | **established** as a corpus fact, by exhaustive count over 30 files (survey). This is a corpus-absence claim, not a theorem about pseudodifferential analysis |
| 10 | No other manuscript result depends on the vanishing claim as a load-bearing step | **corpus-absence claim** over the scanned classes, not a proof of absence. The scan covered `correction vanishes`, `and vanishes`, `pointwise product`, `Fourier multiplier` across all 30 files and the full Problem A chain |
| 11 | Shape (c) is refuted | **established**, given 1. Note it is refuted *for this paragraph*: it does not show that no paragraph anywhere should use a Weyl symbol |
| 12 | The corrected text compiles and adds no Overfull hbox above 2pt | **established** by out-of-repo compile certificate, `fail_pt=2.0`, against an unmodified-tree baseline with identical numbers |

Not verified: no citation was added, so `scripts/citecheck.py` was not run. No external
literature is relied on for any mathematical claim in this package; the KN and Weyl composition
rules are re-derived here from the operator algebra and verified, not imported.

---

## Proposed changes

Two sites, one file, `chapters/appH-microscopic-proofs.tex`. Total `+458` bytes. No other file
is touched. No label, status, priority, completion classification, scope statement or
definition is changed.

### Site 1 — appH L4466-4469

**Anchor: replaces exactly this text** (quoted byte-exact from the pinned `PRE`, CRLF-joined,
no trailing newline):

```latex
exactly of degree one in \(y\), and the composition \(P_0^{-1}P_1\) has the
pointwise symbol \(\sigma_{P_1}/L\), because \(1/L\) is \(y\)-independent and
every Moyal correction vanishes: the symbol is an unbounded polynomial
in \(y\) at fixed \(k\ne0\).
```

The sentence *before* it is kept verbatim and is the join anchor on the left:

`chapters/appH-microscopic-proofs.tex` L4465 - "\(\sigma_{P_1}(y,k)=e^{-\mathrm ik\cdot y}P_1e^{\mathrm ik\cdot y}\) is"

The sentence *after* it is kept verbatim and is the join anchor on the right:

`chapters/appH-microscopic-proofs.tex` L4469 - "in \(y\) at fixed \(k\ne0\). For a sequence \(\phi_n\) of"

**Replaced by** (`payload_src_r1.tex`, sha1 `b2f308658f5d8348c717418d524be87493520e4d`,
646 B):

```latex
exactly of degree one in \(y\). The symbol of \(P_0^{-1}\) is \(1/L(k)\),
which is \(y\)-independent but \(k\)-dependent, so under the standard rule the
derivatives fall on \(1/L\) and not on \(\sigma_{P_1}\), and the composition
does not have the pointwise symbol. Its standard symbol is
\[
  \sigma_{P_1}/L-\mathrm i\,\nabla_k(1/L)\cdot\nabla_y\sigma_{P_1},
\]
truncating at first order because \(\sigma_{P_1}\) has degree one in \(y\). The
correction is nonzero and \(y\)-independent, so \(1/L\) being \(y\)-independent
does not make the composition pointwise. The symbol is still an unbounded
polynomial in \(y\) at fixed \(k\ne0\).
```

Note the trailing `\(` is dropped: the replacement ends mid-line exactly as the block it
replaces does, so the following ` For a sequence \(\phi_n\) of` joins correctly. The formula is
a display, per the right-margin directive.

**What is kept:** the degree statement, the definition of `\sigma_{P_1}` at L4465, the
unbounded-polynomial conclusion, and everything after it including the measured ratios and the
named relaxation at L4473-4475.

**What is removed:** the asserted pointwise equality and its false reason.

### Site 2 — appH L4642-4645

**Anchor: replaces exactly this text** (byte-exact from `PRE`):

```latex
symbol of \(P_0^{-1}\) is \(1/L(k)\), which is \(y\)-independent, so every term
of the composition beyond the pointwise product \(\sigma_{P_1}/L\) carries a
\(y\)-derivative of \(1/L\) and vanishes; \(P_0^{-1}\) is therefore a Fourier
multiplier and commutes with translation.
```

Join anchor on the left, kept verbatim:

`chapters/appH-microscopic-proofs.tex` L4641 - "Third, the obstruction sits on the composition, not on \(P_1\) alone. The"

Join anchor on the right, kept verbatim:

`chapters/appH-microscopic-proofs.tex` L4645 - "multiplier and commutes with translation. Hence \(T_1=P_0^{-1}P_1\) obeys"

**Replaced by** (`payload_src_r1_site2.tex`, sha1 `cde03f7839350093cb50ec371d64c965003dfbd8`,
347 B):

```latex
symbol of \(P_0^{-1}\) is \(1/L(k)\), which is \(y\)-independent. That does not
make the composition pointwise: under the standard rule the derivatives fall on
\(1/L\) instead, and the correction is nonzero but \(y\)-independent.
\(P_0^{-1}\) is a Fourier multiplier because \(P_0\) has constant coefficients,
and it commutes with translation.
```

**What is kept:** the sentence opening the paragraph, the Fourier-multiplier and
translation-commutation conclusions, and the whole `T_1` chain that follows.

**What is removed:** the false reason, and the word "therefore", which is the non-sequitur
identified in section 6.

### Stale passages elsewhere

**None.** The scan in section 6 found no other passage whose truth depends on the corrected
reason. In particular appH L4468-4469's unbounded-polynomial clause is *rewritten inside site
1's block* (it is part of the replaced text) and reasserted at the end of the payload, so no
stale duplicate is left; and the Shubin claim at L4558-4561 is not stale, because its stated
ground is the degree structure.

### Scope clause

Neither site makes a claim about any other paragraph, chapter or problem. Neither asserts that
the composition is pointwise under any convention; both assert the opposite. Neither touches
Problem A's status, priority or completion classification, which remain as recorded at appH
L16-17 and appH L4252-4253.

---

## Verification scripts

All scripts live in `proposals/352-composition-convention-clause/`. All were run under
`scripts/run_capped.py` with the caps shown; all terminated well inside their caps, and no run
was capped or dropped. No background work is live.

| script | what it checks | result | cap / wall |
|---|---|---|---|
| `build_op.py` | operator algebra: dict `{multi-index: coefficient polynomial}`, Leibniz composition, Weyl ordering, KN symbol. Verified against four corpus records | 4/4 records reproduced | (imported, not run standalone) |
| `survey_352_r1.py` | task 1: exhaustive term count over all 30 `chapters/*.tex`, plus every line naming a symbol or composition convention | Kohn 0, Nirenberg 0, "standard symbol" 1, Weyl 189, Moyal 114+7 | 300 s / 0.2 s |
| `verify_352_r1.py` | groups A-G: builder records, KN identification of L4465, the KN composition symbol, the one-sided rule, off-default coverage (3 weights x `\kappa=0..3`), mutant controls, the Shubin check | **100 checks, 0 failures** | 280 s / 13.3 s |
| `verify_352_r1_weyl.py` | group H: Weyl ordering, the bridge at first order by matching, the antisymmetrized Moyal product against exact operator products, **the Weyl composition symbol is not the pointwise product**, one-sided vs antisymmetrized | **77 checks, 0 failures** | 300 s / 1.8 s |
| `verify_352_r1_bridge.py` | the second-order bridge coefficient, decided by a 9x9 matching solve; and the truncation premise for the two symbols the proposal uses | **13 checks, 0 failures** | 300 s / 0.8 s |
| `gen_352_r1.py` | pins `PRE` by sha1 and length, holds both `OLD` blocks byte-exact, asserts each occurs exactly once, asserts the join text on both sides, runs `payload_kit` guards plus a corpus-vocabulary guard, splices with `replace_once` | **0 failures**, `+458` B | 300 s / 0.3 s |
| `cert_352_r1.py` | out-of-repo compile certificate via `payload_kit.compile_cert`, `fail_pt=2.0` | **CERT PASS** | 300 s / 22.8 s |

Outputs saved alongside: `output_survey_352_r1.txt`, `output_verify_352_r1.txt`,
`output_verify_352_r1_weyl.txt`, `output_verify_352_r1_bridge.txt`, `output_gen_352_r1.txt`,
`output_cert_352_r1.txt`, `splice_report_r1.txt`, `appH-spliced-r1.tex` (the POST file).

### Reproduction pack

Run from the repository root. Each command is exact; each expected invariant is the value the
saved output carries.

**1. Survey (task 1).**
```
python -I scripts/run_capped.py --timeout 300 -- python -I proposals/352-composition-convention-clause/survey_352_r1.py
```
Expect, in the `term / hits / files` table: `Kohn 0`, `Nirenberg 0`, `Kohn-Nirenberg 0`,
`anti-Weyl 0`, `weyl 0`, `standard symbol 1  appH-microscopic-proofs.tex:1`, `Weyl 189`.
Corpus header line: `CORPUS: 30 chapters/*.tex files, 2326226 bytes total`.
Last line: `survey done.` then `run_capped: rc=0`.

**2. Groups A-G.**
```
python -I scripts/run_capped.py --timeout 280 -- python -I proposals/352-composition-convention-clause/verify_352_r1.py
```
Expect `checks run : 100`, `failures : 0`, `VERDICT : ALL PASS`. Load-bearing invariants:
- `A4 ... | deg_y = 1`, `A5 ... | deg_k = 2`, `A6` PASS (second y-derivatives vanish);
- `B1 ... | got I*k1`, `B2` PASS, `CTRL-OK B2c` (the KN identification is not vacuous);
- `C1 ... | 0 failures`, `CTRL-OK C1c`;
- `C4 ... | direct - predicted = 0`, `CTRL-OK C4c`;
- `C8 ... | value = -360000*I/4532641` at default `k`, and `| value = -2400451200*I/1640817049`
  at the off-default `KS2`;
- `C6 ... | deg_y = 0`, `C7 ... | deg_y = 1`;
- `CTRL-OK D1e` — the round-1 correction that the one-sided rule is NOT the Weyl rule;
- `G1 ... | ratio - 1 = 0`, `CTRL-OK G2c`.

**3. Group H (the Weyl rule).**
```
python -I scripts/run_capped.py --timeout 300 -- python -I proposals/352-composition-convention-clause/verify_352_r1_weyl.py
```
Expect `checks run : 77`, `failures : 0`. Load-bearing invariants:
- `CTRL-OK H1c` and `CTRL-OK H1d` (Weyl ordering not vacuous);
- `CTRL-OK H2b`, `CTRL-OK H2c2`, `CTRL-OK H2e` (first-order bridge by matching, and the
  second order genuinely needed for a y-degree-2 symbol);
- all eight `H3c ... | residual = 0` lines;
- `CTRL-OK H3f`, `CTRL-OK H3g`, `CTRL-OK H3h` (the n>=2 vanishing is a disjunction);
- `CTRL-OK H4a` and the `H4a` difference line (the Weyl composition symbol is NOT pointwise);
- `H4d ... | value = -180000*I/4532641` at default `k`, `| value = -1200225600*I/1640817049`
  at `KS2` — exactly half the KN values from step 2;
- all twelve `H4h ... Weyl composition symbol = the Weyl correction formula` lines
  (3 weights x `\kappa=0..3`);
- `CTRL-OK H5c`, `CTRL-OK H5e`, `CTRL-OK H5f2`.

**4. The bridge.**
```
python -I scripts/run_capped.py --timeout 300 -- python -I proposals/352-composition-convention-clause/verify_352_r1_bridge.py
```
Expect `checks run : 13`, `failures : 0`. Load-bearing invariants:
- `B1 ... | det = I` (the 9x9 matching matrix is invertible, so the solve is unique);
- `matched sigma^w = -k0**2*y0**2 - 2*I*k0*y0 + 1/2`;
- `CTRL-OK B20 ... | difference = 2*I*k0*y0 - 1/2` and `CTRL-OK B21 ... | difference = -1/2`
  (the order-0 and order-1 truncations FAIL);
- `B22 ... | difference = 0` (the order-2 bridge EQUALS the matched symbol);
- `bridge order-2 term = 1/2` against `c''/4 = 1/2, c''/6 = 1/3, -c''/4 = -1/2`;
- `B6`, `B7` PASS (truncation premise holds for both symbols the proposal uses);
- `CTRL-OK B8` (the premise fails for a y-degree-2 symbol, so it is not vacuous).

**5. Splice.**
```
python -I scripts/run_capped.py --timeout 300 -- python -I proposals/352-composition-convention-clause/gen_352_r1.py
```
Expect `FAILURES: 0`, `VERDICT : ALL OK`, and the pin table:
```
PRE   sha1 5e68dd9d80bbf9fbd7120147bc2b0f86c6f0af56  1885536 B
INS1  sha1 b2f308658f5d8348c717418d524be87493520e4d  646 B  (appH L4466-4469)
INS2  sha1 cde03f7839350093cb50ec371d64c965003dfbd8  347 B  (appH L4642-4645)
POST  sha1 ba11696d9bfba6365e59b62d2ab62809db2e2421  1885994 B
delta = +458 B
```
Guarantee: `payload guards: CLEAN` for both sites, 19 `CTRL-FIRED` lines per site, and three
vocabulary controls that must fire (`\sigma`->`\siga`, `\nabla`->`\nabl`, `\cdot`->`\cdo`).
If `PRE` does not match the pinned sha1 the script stops; re-pin only after reading the current
`chapters/appH-microscopic-proofs.tex` at both sites.

**6. Compile certificate.**
```
python -I scripts/run_capped.py --timeout 300 -- python -I proposals/352-composition-convention-clause/cert_352_r1.py
```
Expect `CERT PASS` and, from the log scan:
```
Overfull hbox: total 1, > 2.0pt 0, max 0.245pt
Output written: 734 pages, 5074891 bytes
```
All three PDF probes fire: `does not make the composition pointwise` (2), `is a Fourier
multiplier because` (1), `standard symbol is` (1). `git diff --check rc=0` in a throwaway repo,
with the injected trailing-space control firing at `rc=2`. Scratch trees are created under
`tempfile.mkdtemp(prefix="namcg352cert_")`, outside the repository, and removed by the kit
(`scratch trees removed: True`).

**Baseline comparison for the overfull scan.** The unmodified tree, compiled by the same
machinery, gives the identical numbers: total 1, `> 2.0pt` 0, max `0.245pt`, 734 pages. So the
splice adds **zero** new Overfull hboxes.

**7. Paired-citation check on this proposal itself.**
```
python -I scripts/run_capped.py --timeout 120 -- python -I scripts/verify_pairs.py proposals/352-composition-convention-clause/proposal-r1.md
```
Expect `TOTAL: OK 33`, `RESULT: CLEAN`, and **no** `WARNING: ... did NOT parse` line, so every
citation-shaped fragment in this document carries a paired quote and none was silently skipped.
Saved output: `output_verify_pairs_352_r1.txt`.

This run is not vacuous by construction: `scripts/verify_pairs.py --selftest` carries ten cases,
two of which are regression controls for the 2027-01-01 zero-parse miss (an em-dash separator
must parse; a citation-shaped line with no paired quote must report `did NOT parse` and force
`RESULT: NOT CHECKED` rather than `CLEAN`). Run it once before trusting a CLEAN above:
```
python -I scripts/verify_pairs.py --selftest
```
Expect `SELFTEST: 0 failure(s)`.

**A note on how this proposal's citations were built.** The first draft carried seven citation
defects, all caught by this checker and all fixed: three off-by-one line numbers on the Problem A
original target (appH L17-20, not L16-19), a transposed comma and backslash-paren in the appH
L4602 quote, a U+2212 minus sign written as ASCII `-` in the quote of the 351 review's KN series
(`norm()` folds en and em dashes but not U+2212), a four-line Shubin claim cited to a single line,
and the concentration step cited at its POST line number L4646 instead of its PRE line number
L4639. All manuscript line numbers in this document are **PRE** line numbers, i.e. they refer to
the pinned file sha1 `5e68dd9d80bbf9fbd7120147bc2b0f86c6f0af56`; after integration the second
site's neighbours shift by +7 and +1.

**`scripts/build_check.py` was NOT run.** It executes `git restore -- namcg-book7.pdf`, which is
a forbidden git write command under the standing constraints. `payload_kit.compile_cert`
performs the same three-pass pdflatex build, the same log scan for undefined and multiply
defined references and for Overfull hboxes at `fail_pt=2.0`, the same `git diff --check`, in an
out-of-repo copy plus a throwaway repository, so it substitutes for `build_check` without
touching the tracked PDF. The integrator should still run `build_check.py` on integration,
since it owns the tracked PDF.

### Two documented bug fixes in `build_op.py`

The coordinator asked that these stay documented, since a vacuous-answer bug is exactly what the
controls exist for.

1. **Multi-index convention.** `build_op` indexes a multi-index by position `j`, where `alpha[j]`
   is the power of `\partial_{y_j}`. So `\partial_0` is `(1,0,0,0)` and `\partial_0^2` is
   `(2,0,0,0)`, not `(0,1,0,0)`. The first draft of group H used `(0,1,0,0)` for `\partial_0`
   and produced a silently wrong operator; control H1d caught it as `CTRL-DEAD` rather than
   passing, which is the behaviour the control was written for.
2. **Empty-factor guard in the Weyl-ordering map.** `wo([])` raised
   `IndexError: tuple index out of range` on the constant monomial. The guard
   `if not factors: return ONE()` was first inserted *after* the permutation loop, where it
   could never fire. Moved to the top of the function.

A third fix, in `verify_352_r1.py` rather than `build_op.py`, is recorded in section 2: group D's
`moyal_ps` was mislabelled as the Weyl composition symbol and D1d asserted the corpus's reason
was the Weyl answer. Both false. Group D is relabelled "THE ONE-SIDED RULE (ALGEBRAIC, NO BRIDGE)
-- NOT THE WEYL RULE", the docstrings are rewritten, D1d is restated, and control D1e is added.

---

## Decisions Taken

**D1. Shape (b), a restatement in KN terms, over shape (a), a convention clause.** Reason: the
survey shows the corpus fixes no pseudodifferential composition convention anywhere, so a clause
would introduce one rather than record one; and the paragraph's own definition at L4465 is the
KN symbol, so a KN restatement is internally consistent and imports nothing. Rejected
alternative: shape (a). Also rejected: the 351 M4 snippet, which the coordinator has recorded as
unsound and which attaches the KN symbol to the Weyl rule.

**D2. Shape (c), correcting the definition, is refuted rather than merely rejected on
brevity.** Reason: group B verifies by direct operator application that the conjugation formula
at L4465 *is* the standard symbol, correctly defined; and correcting it would break two verified
degree records cited downstream (A4, A5) and trigger protocol 3(c). Rejected alternative: treat
L4465 as the outlier and rewrite it in Weyl terms. That would replace a correct definition with
an incorrect one and would change the paragraph's setup rather than its false reason.

**D3. The bridge is reported as RESOLVED, not unresolved.** This overrides the coordinator's
instruction to record three candidate coefficients as unresolved, and the override is recorded
here rather than made silently. Reason: the question is decidable by computation, the
computation was run, it returns `det = I` and an exact match at order 2, and two of the three
candidates are measured wrong. Reporting a decided quantity as unresolved would corrupt the
record in the other direction. The three routes and the resolving command are all in the
reproduction pack so the gatekeeper can re-decide. The instruction's *precondition* is honoured:
the bridge was checked first, found not load-bearing, and therefore not a blocker.

**D4. The Weyl finding is reported in the proposal but NOT written into the manuscript.**
Reason: the payload must be the smallest text that makes the stated reason true. Adding a Weyl
clause would require defining `\sigma^w`, which the paragraph never introduces, and would
expand the payload from a correction into a conventions paragraph. The finding is on the record
here and in `verify_352_r1_weyl.py`, and an optional one-clause extension is offered to the
gatekeeper below. If the gatekeeper or the author wants the Weyl clause in the text, that is a
scope decision, not a wording one, and it should come back as a round 2.

**D5. The word "therefore" at L4644 is removed, not merely orphaned.** Reason: leaving it would
leave a non-sequitur in the merged text — a true conclusion presented as following from a
corrected-away premise. Replacing it with "because `P_0` has constant coefficients" states the
actual ground, which the corpus already supplies at L4213-4214. This is the one place where the
correction changes more than the reason clause, and it is justified by section 6.

**D6. No new label, no new `\ref`, no new citation, no `bib/` change.** Reason: the correction
introduces no new object requiring a label and relies on no external source. `\nabla_k` has zero
prior hits in `chapters/`, so it is new notation; the corpus-vocabulary guard checks `\command`
tokens against the corpus and passes, and `\nabla` itself has 102 hits with `\nabla_y` used at
appH L3971 and `\nabla H_1\cdot\nabla H_2` at L4105, so the subscripted form is consistent with
existing usage. Recorded here rather than left implicit, since it is the only genuinely new
symbol the payload introduces.

**D7. `build_check.py` is not run by this package.** Reason: it runs `git restore`, a forbidden
git write. The out-of-repo `compile_cert` performs the equivalent log scan at `fail_pt=2.0`
against a baseline. Recorded so the gatekeeper does not read the absence as an omission.

---

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger fires.

- No critical-path step is derived. This package corrects a stated reason in merged text; the
  conclusion it supports was already recorded and is preserved.
- No missing link is closed. Problem A's missing step is route (a) or route (b) as recorded at
  appH L4697-4704, and neither is advanced.
- No label change is warranted or proposed.
- The package does not change a definition, an assumption, a scope statement or a status
  passage, so it is not `STRUCTURAL`.

The nearest thing to a milestone-adjacent fact is that a merged reason clause is false under
every standard quantization, which is a `PRIOR-CLAIM-ERROR` correction of the kind the
gatekeeper's own M4 routing anticipated. That is maintenance on the record, not progress on a
target, and it is reported as such.

---

## Status-label recommendation

**None. No label is changed, and no label change is warranted.**

Critical-path list re-derived from the current sources: Chapter 17 at the full-GR /
matrix-derived scope requires **A, B, C, D1, E, F, G-derived and N**; **H, I and J** remain
optional within their stated scopes. Problem A remains **OPEN**, **CRITICAL PATH for the
matrix-derived label**, completion **PROGRAMME CONDITIONAL**, exactly as recorded at appH L16-17
and reaffirmed at appH L4252-4253. Chapter 17 and the problem-ledger appendix agree on this
target; no discrepancy to flag.

The correction makes the record *more* accurate, not further along: it removes a false reason
from a paragraph whose conclusion stands. If anything it slightly strengthens the case that the
Problem A chain needs care, since a merged reason clause was wrong for at least one integration
cycle without being caught. That is an observation about process, not a label.

---

## Author decision needed

**One, and it is optional.**

Whether the manuscript should carry an explicit statement of the pseudodifferential composition
convention at this point in the corpus. The survey shows the corpus has never fixed one: zero
hits for Kohn, Nirenberg, Kohn-Nirenberg and anti-Weyl across 30 files, one hit for "standard
symbol", and 189 `Weyl` / 121 `Moyal` hits that all concern the constant-`\Theta` star product
on functions of the spacetime coordinate rather than the composition symbol of an operator on
`(y,k)`.

- **Option 1 (this proposal): no clause.** Correct the two reason clauses in KN terms, which is
  what the paragraph's own definition already fixes. Smallest change, imports no new convention.
  Cost: a future reader meeting a pseudodifferential composition elsewhere in the book still has
  no stated convention to consult.
- **Option 2: add a one-clause convention statement** at appH L4466 declaring that
  `\sigma` denotes the standard (Kohn-Nirenberg) symbol and that composition symbols follow the
  corresponding rule. Cost: introduces a convention the corpus has not fixed, which is a scope
  statement about notation and therefore belongs to the fundamentality agent's domain, and would
  make the package `STRUCTURAL` with a mandatory 3(c) full scan.

**Recommendation: Option 1**, which is what this proposal implements. It is the option that
corrects the false claim without expanding scope, and Option 2's cost (a `STRUCTURAL` package,
a notation-scope decision, a full scan) is not justified by a defect that Option 1 fully
repairs. This does not change any status, priority, completion label, Chapter 17 scope or core
assumption, and it preserves emergence: nothing here makes spacetime or the metric fundamental.
The author decides; the integrator should not act on Option 2 without a round 2.

---

## Remaining open step

**For this package: none.** The correction is complete, compiles, and adds no overfull boxes.
Integration is a mechanical splice of the two blocks above.

**For the target the defect was found in:** the correction does not advance Problem A. Its
missing step is unchanged and is recorded at appH L4697-4704:

`chapters/appH-microscopic-proofs.tex` L4698 - "Either route of the Problem~A item of Section~\ref{sec:ch17-done}:"
`chapters/appH-microscopic-proofs.tex` L4699 - "(a)~a derivation of Assumption~\ref{ass:dictionary} from the matrix"

Both routes remain open, and the five named supplies of route (a) remain blocked on the carrier,
a dynamical continuum limit and the kinetic-sign datum, as recorded at appH L4730:

`chapters/appH-microscopic-proofs.tex` L4730 - "None of these records closes route~(a) or any part of the missing step: the carrier, a dynamical continuum limit and the kinetic-sign datum all remain missing, and Problem~A remains OPEN."

**Two open items this package creates or closes, stated precisely:**

1. *Closed:* the second-order bridge coefficient, at `c''/4`, with the resolving command in the
   reproduction pack.
2. *Open, and deliberately not pursued:* whether any *other* paragraph in the corpus composes
   pseudodifferential symbols and relies on a convention. The survey establishes that no
   convention is *stated* anywhere; it does not establish that no composition is *performed*
   elsewhere. The scan I ran covered the four phrase classes named in section 6 and the full
   Problem A chain; a complete scan of all 44 `composition` hits for implicit composition
   conventions was not performed, because the survey shows none of them is in a
   pseudodifferential-symbol context. If the gatekeeper wants that closed, it is a bounded
   read-only pass, not a derivation.

---

## Special instructions for the gatekeeper

**Scope limits.** This package corrects a stated reason in two clauses. It does not derive a
missing step, does not change a definition, does not change a scope statement, and does not
touch a status, priority or completion label. Do not read it as progress on Problem A.

**What must NOT be asserted.**

- That the composition `P_0^{-1}P_1` is pointwise under any convention. Both corrected sites
  assert the opposite.
- That the corpus's original reason was "the Weyl reason". It is not. It is the one-sided
  reason, valid under neither KN nor Weyl. If you see that phrasing carried over from the 351
  review's M4 finding, it is wrong and should be corrected in the record.
- That the unboundedness conclusion is *derived* by this package. It is *preserved*; the
  derivation is the concentration step at appH L4619-4639, which is already merged.
- That shape (c) is wrong in general. It is refuted *for this paragraph*, on the evidence of
  group B. It says nothing about whether some other paragraph should use a Weyl symbol.
- That the corpus-absence claims (survey result 9, dependency scan 10) are theorems. They are
  corpus facts over the searched classes.

**What to re-check, in priority order.**

1. **Group H is the load-bearing new mathematics and it contradicts a merged gatekeeper
   finding.** Re-derive the antisymmetrized Moyal product independently. The claim to attack is:
   a y-independent *left* factor does NOT make the Weyl composition symbol pointwise, because the
   order-1 term has a second half `-(\partial_k a)(\partial_y b)`. Check H3's eight exact operator
   products first — if `moyal_anti` reproduces the exact operator product on all eight with
   residual 0, the rule is right and the conclusion follows.
2. **Control D1e and the group-D relabelling.** I mislabelled group D's rule as Weyl in an
   earlier draft of this package and corrected it. Verify the correction is real and not a
   relabelling that hides the same error: D1's one-sided rule and H3's antisymmetrized rule must
   give *different* answers for `a = 1/L`, `b = \sigma_{P_1}`, and H5c/H5e must show where they
   agree (a constant left factor).
3. **Group B refutes shape (c).** One line: does `e^{-ik\cdot y}Pe^{ik\cdot y}1` really equal the
   KN symbol computed polynomially, and is control B2c genuinely non-vacuous? If B2c is dead,
   group B proves nothing and shape (c) is not refuted.
4. **The bridge solve.** `det = I` on a 9x9 matrix is a strong claim. Check that the operator
   basis `OPB` and the symbol basis `SYM` span the same space, i.e. that `B1b` (the matched
   symbol reproduces the operator under `weyl_op`) is not being read off the same object that was
   solved for.
5. **The two payload blocks against the current tree.** `gen_352_r1.py` pins `PRE` by sha1
   `5e68dd9d80bbf9fbd7120147bc2b0f86c6f0af56`. If another chain has integrated since, the pin
   will fail and the anchors must be re-read, not re-pinned blindly.
6. **The right-margin scan.** `cert_352_r1.py` reports `> 2.0pt 0` against a baseline with
   identical numbers. The display formula at site 1 is
   `\sigma_{P_1}/L-\mathrm i\,\nabla_k(1/L)\cdot\nabla_y\sigma_{P_1}` on one line; confirm it
   fits and that no inline formula in either payload exceeds the line.

**Two things I could not do, disclosed.**

- `scripts/build_check.py` was not run (it executes `git restore -- namcg-book7.pdf`). The
  out-of-repo certificate substitutes; the integrator should run `build_check.py` on integration.
- The corpus-absence claim in section 6 is a scan over four phrase classes and the Problem A
  chain, not an exhaustive proof. Stated as such in the claim table (row 10).

**Ordinal and scan.** If 352 integrates it takes ordinal 248, a protocol 3(a) boundary, so the
literal full scan is owed regardless of this package's content. No 3(c) trigger is added.

**Bibliography.** No entry added, so `scripts/citecheck.py` was not run and `bib/namcg.bib` is
untouched.

---

*No files outside `proposals/352-composition-convention-clause/` were created, modified, staged
or committed. No git write command was run. No background work is live.*