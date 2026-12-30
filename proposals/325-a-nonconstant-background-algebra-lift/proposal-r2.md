# Proposal 325-a-nonconstant-background-algebra-lift, round 2

Addresses `review-r1.md` (VERDICT: ACCEPT WITH REQUIRED REVISIONS |
MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/3). Every
finding F1--F10 is addressed below; the four corrected snippets are
applied **verbatim** to `payload_src_r2.tex` and are re-checked
mechanically by a new generator guard G3 with an injected positive
control. The payload is **not** integrated; no manuscript file, no
`bib/` entry, no status, priority or completion label is touched.

## Round 2 summary — finding by finding

| Finding | Sev. | Payload change | Record change | New check |
|---|---|---|---|---|
| F1 slice-preservation over-assertion | major | snippet 1 verbatim (POST 3573--3579): the `ad_1` facts and the "only `c=0`" characterisation are **removed**; only the single-tuple commutation and fibre statement remains | §1 records the derived commutator `[J'_\mu,\mathrm{ad}^X_1]=-\mathrm i\theta_0^{\alpha\beta}(\partial_\alpha\sigma^1)(\partial_\beta\sigma^\mu)` as the reason, and records that the "only `c=0`" transfer is **not verified**; claim 5 split and re-classified | F1a--F1f (6 checks, 2 controls) |
| F2 centre asserted without the corpus qualification | major | snippet 2 verbatim (POST 3609--3611): intermediate description + "formally modulo the generators that vanish on the boundary"; the fenced object is marked "taken on the noncommuting coordinate matrices without this dressing" | §6 rewritten as a **transport**, claim 10 re-classified | A2 (2 verbatim passage checks on appH L3002--3003) |
| F3 no regularity hypothesis on `b` | major | snippet 3 verbatim, both parts: "the background profile `b` smooth" in the opening sentence, and `\lVert\theta_0 b\rVert_\infty` in (ii) | §3.1 analyses what each statement consumes; the hypothesis choice and its verification are recorded; claim 6 and a new claim 15 | F3a (3 checks, 1 control), F3b (2 checks) |
| F4 `b_2\neq0` gloss narrows the corpus record | minor | snippet 4 verbatim (POST 3614--3618): all three objects named | §7 names the third object (fibres of `J^X_2`, appH L2918) | A2 (appH L2918 verbatim) |
| F5 wrong trace-record pointer | minor | none (the payload cites no line) | §4 pointer corrected to appH L128--132 and ch03 L480--491 | A2 (2 verbatim checks + the negative ch06 check) |
| F6 D2b residual quoted at one resolution | minor | none | restated: the two resolutions agree to 2.2e-7 and each is within 1.1e-6 of the boundary integral; the residual is decomposed | F6 (1 check) |
| F7 transport derivation gives the wrong mechanism | minor | none (the payload carries only the formula, which is correct) | §3.2 re-derives it with the Jacobian cancellation and states the corrected mechanism | F7a (2 checks), F7b (3 checks) |
| F8 staleness list incomplete | minor | none | the list is expanded from two entries to **five** with scope qualifiers; ch06 L162--164 reclassified from "accurate as scoped" to **ambiguous**; a fifth entry (appH L2681) found by the round-2 sweep | A2 (appH L2296, L2681, L4394--4396, ch06 L162--164 verbatim) |
| F9 state/cut split without the differentiability input | minor | "for covariances differentiable in `\epsilon`" added to (iv) | §5 records the corpus inputs appH L2909, L2913 | A2 (2 verbatim checks) |
| F10(i) generator docstring "8-fold" | trivial | none | r2 generator docstring says 9 and asserts `n_stem == 9` (pinned), control still fires | generator output |
| F10(ii) "all 23 passage checks found 1" | trivial | none | restated: 22 report `found 1`, the frontier check reports `found 18` | r2 A2 adds 15 more, all `found 1` |
| F10(iii) "moves the graph by a gradient term" | trivial | "the gauge orbit moves the slice to a graph of the same first-order form" | §2 records appH L2925 and why `(θ_0 dλ)_2` is one directional derivative | D1 gauge-shifted profile (unchanged) |
| F10(iv) requires_symbol (2) over-stated | trivial | none | Target/Dependencies corrected: items 212, 214 and 227 are consumed; 213 and 215 are not addressed | ledger items 212--216 read |

Round-1 artefacts are all kept: `proposal-r1.md`, `review-r1.md`,
`payload_src_r1.tex`, `make_payload_325_r1.py`,
`verify_325_r1.py`, `output_verify_325_r1.txt`,
`output_payload_r1.txt`, `output_cert_r1.txt`, `appH-spliced.tex`.

## Result

**Established, within the stated class.** The four gatekeeper corrected
snippets are applied verbatim; the payload now states, for coordinate
matrices within Hilbert--Schmidt distance of a Darboux tuple with the
positive-definite form `h` and its selection as inputs and the background
profile `b` smooth: (i) the slice as the zero set of `J'_2=σ^2(J^Y)`, a
graph over `Π` of first-order height `−ε(θ_0b)_2`, with the gauge orbit
moving it to a graph of the same first-order form and `F=dA` invariant,
and the cut, slice coordinate and slice tuple as functions of the one
commuting tuple `J^Y` whose spectral projections commute; (ii) the cut
`1_{σ^{-1}(R)}(J^Y)` with its difference from `1_R(J^Y)` supported within
distance `ε‖θ_0b‖_∞` of `∂R` and the boundary transport formula;
(iii) the momenta and the lifted commutators with the explicit tilt and
induced density; (iv) the lifted state with the state/cut split **for
covariances differentiable in `ε`**; (v) the centre of the subalgebra
commuting with the dressed gauge generator, with the corpus's
qualification and the flux identification carried along as **formal**.

**Withdrawn.** The round-1 claim that the constant-block facts
(`J_1,J_3,J_4` commuting with `ad_1`; "only `c=0`") hold automatically in
the dressed calculus is **removed from the payload and recorded as
refuted** at the level of the commutator: `[J'_\mu,\mathrm{ad}^X_1]
= -\mathrm iθ_0^{1\mu}+O(\epsilon)\partial(\theta_0b)`, generically
nonzero at first order (verified, checks F1a--F1f). The "only `c=0`"
half-line characterisation is **not verified** and is not claimed.

**Transported, not derived.** The centre. No computation of the closure
of the range of the dressed derivative and no integration by parts on the
graph with the variable-coefficient operator
`\mathrm iθ_0^{\alpha\beta}\partial_\alpha\sigma^\mu\partial_\beta` is
supplied; the flux identification is formal, as at the constant block.

**Not a closure.** Sub-problem 1 of Problem A remains open in general.
The frontier edge's named symbol (a version of the construction on
nonconstant backgrounds) is **not** met: the construction is class-bounded
(Darboux/Hilbert--Schmidt), first order, Euclidean, and takes the
selection as an input. `Problem~A remains OPEN; its completion remains
PROGRAMME CONDITIONAL.` Spacetime and the metric remain emergent; nothing
in this package makes the metric fundamental.

**Verification.** 86 checks, 0 failures (`output_verify_325_r2.txt`);
payload guards CLEAN with all 22 kit positive controls firing and three
generator guards (G1, G2, G3) each with a control that fires
(`output_payload_r2.txt`); out-of-repo compile certificate **CERT PASS**,
0 Overfull `\hbox` above 2pt (max 0.245pt), 0 undefined
references/citations, probe found once, `git diff --check` clean
(`output_cert_r2.txt`).

## Target and status

**Problem**: Problem A (infrared dictionary), route (b), missing-step
sub-problem 1, recorded at `chapters/appH-microscopic-proofs.tex`
L3566--3569 (verbatim):

> "includes two sub-problems: constructing that algebra on nonconstant
> backgrounds, with its slice, canonical momenta, state and centre; and
> an error-controlled identification of the algebraic inclusion generated
> by \(K_0\) (or of \([\hat X,\Phi]\)) with the modular Hamiltonian
> \(H_D\) of a causal diamond, or with the mutual-information functional
> \(U_{\mathrm{ent}}[I(A:B)]\) ..."

Sub-problem 2 (the identification) was bounded by package 324 (ACCEPTED)
and is not attacked here.

**Ledger status** (`appH` L15--17, verbatim): "Status: OPEN. Priority:
CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME
CONDITIONAL." Unchanged by this round; no label edit is made or proposed.

**Original target** (`chapters/ch17-agenda.tex` L721--723, item 1 of
`sec:ch17-done`, verbatim): "Problem~A: Assumption~\ref{ass:dictionary}
is derived, or the chains of the other items are re-derived without
invoking it. Renaming the same map does not meet this item." The route
(b) clause (ch17 L404--409): "this includes constructing that algebra on
nonconstant backgrounds and identifying its modular Hamiltonian from
matrix data (Section~\ref{sec:status-A}); neither step derives
Assumption~\ref{ass:dictionary}."

**Frontier edge**: `A.route-b.constant-block-restriction-lift`
(`reports/graph/frontier.yaml` L5836--5858; `rank_post332: 2`,
`state: untried`, `closure_relevance: gate`). `requires_symbols`
(verbatim, L5840--5841):

> "a version of the constant-block slice / momenta / state / centre
> construction on nonconstant backgrounds";
> "the first-order tuple of items 212-215 and 227, which is stated at the
> constant block (appH L2902-2905, L3066-3071, L3089-3122)"

**F10(iv) correction.** Round 1 said this package addresses symbol (2)
"at first order through the dressed-tuple calculus". That over-states it.
Read against the live ledger (`reports/ledger.md`, items 212--216 of the
live series) and the appH line ranges the edge names:

- **consumed**: item 212 (package 298-a, appH L2902--2905: the `b_2=0`
  slice, symplectic form and state — the construction being lifted);
  item 214 (package 300-a, appH L2999--3003: the Gauss-law centre record
  transported by ingredient (v)); item 227 (package 316, appH
  L3089--3122: the covariance identity, re-run here **as a control**,
  check E1c).
- **not addressed**: item 213 (package 299-a, tangency/`H_T`) — the
  tangency resolution and its input are untouched; item 215 (package
  301-a, appH L3066--3071, the third term) — the third term is neither
  used nor extended by this package.

So `requires_symbols` (2) is met **only partially**: the first-order
tuple is lifted for the slice, momenta, state and centre ingredients, not
for the tangency resolution or the third term. Symbol (1) is met only
within the Darboux class at first order, which is not the edge's success
criterion.

**Dependencies** (all corpus-internal, all accepted): item 196 (package
282, Darboux dressing — the tuple `Y`, symbols `σ^\mu`, commuting
`J'_\mu=σ^\mu(J^Y)`, cut `1_{σ^{-1}(R)}(J^Y)`, Moyal-remainder records;
consumed, its cut half not re-attempted); item 212; item 227 (control);
the Weyl functional calculus records (appH L2627--2757), the Gaussian
kernel records (L2575--2626), the Gauss-law/centre records (L2989--3044),
the constant-block Jordan-cut records (L4307--4408).

**Standing caveat** (appH L3574--3576, verbatim): "Neither sub-problem
is part of the statement of Assumption~\ref{ass:dictionary}, and the two
do not meet the item by themselves". Honoured.

**Classification**: PROGRAMME-CONDITIONAL (ledger). This package: a
conditional result (selection and regularity inputs) whose within-class
derivations are established; not a closure.

## Source reading

**Mode**: digest + targeted reads. No full scan is claimed. The digest
(`scratch/digest.md`) was current at dispatch of round 1 (head
228d735c492e711abe18f56550495ee58976efa3, chapters-hash
fb57678ad6bc6383, `dirty-chapters: no`, 30 files). Because
`make_digest.py --check` is not evidence of freshness on this
permanently-dirty tree, **every pin below was recomputed from live bytes
in round 2** by `verify_325_r2.py` Parts A and A2 and is identical to the
round-1 pins and to the review's recomputed table:

| file | sha256 | size |
|---|---|---|
| `chapters/appH-microscopic-proofs.tex` | `21f9e9562a6068368bf5aae228d3f5394356c1634b52a67d861bd0d1a3e70083` | 1811292 |
| `chapters/ch06-entanglement-equilibrium.tex` | `76319b1dae5402cdeb81ddd59b585feaf55b06b740042007044ba18aa6f4d34a` | 26809 |
| `chapters/ch17-agenda.tex` | `d21372c7cf796f05a6e8a86c01789332a26bbff1d603347e4444a07fe31f1ab6` | 40850 |
| `chapters/ch03-matrix-action.tex` | `53b0678322551af31232b8bca5878bb31f2266d7d16920f401b71eb99da254cc` | 38966 |
| `reports/graph/frontier.yaml` | `75d800868f12d012d17d9f1977c97c77876bd6d5d54de284a2caaaf2c201745c` | 5479653 |

The appH sha1 `f4f130e1afbcb35ac0be1d6b03c934ebee9630f4` (the generator's
PRE pin) still holds, so the anchor and the splice are unchanged. No file
was unreadable. `git status --short` shows `chapters/` and `bib/`
**unmodified**; the only tracked modifications are the pre-existing
`reports/ledger.md` and `reports/graph/frontier.yaml` records of the
orchestrator.

**Read in full this round (targeted, verbatim with line numbers)**: appH
L126--133 (the trace record, F5); L2264--2268 and L2647--2652 (square
integrable `A`, the first-order symbol and the gauge orbit, F3);
L2294--2303 (the Darboux closing not-do list and the corpus smoothness
idiom, F8(b), F3); L2899--2906 (item 212's `b_2=0` record); L2907--2919
(the state/cut split and the `b_2\neq0` obstruction including L2918,
F9, F4); L2923--2927 (the orbit and the slice graph, F10(iii));
L2999--3005 (the Gauss-law centre record, F2); L3060--3073 (the third
term, F10(iv)); L3089--3095 (item 227); L4390--4397 (Problem B,
nonconstant backgrounds, F8(c)); ch03 L478--492 (the Weyl trace formula,
F5); ch06 L160--172 (F8(a)). `reports/graph/frontier.yaml` L5836--5858
(this edge) and the ledger items 212--216 (F10(iv)).
`proposals/325-.../review-r1.md` in full, including the four corrected
snippets.

**Why no full scan**: the mandatory payload adds one conditional
paragraph and changes no definition, assumption, scope statement or
status passage (protocol 3(c) is not triggered). The optional ch06 edit
remains deferred and would trigger 3(c) at integration.

## Research and reasoning

### 1. F1 — what the removed sentence asserted, and what is true instead

At the constant block (appH L4319/L4324, L4333--4344):
`[J_\mu,\mathrm{ad}_\nu]=\mathrm i\Theta^{\mu\nu}`, so `J_1,J_3,J_4`
commute with `\mathrm{ad}_1=\mathrm i\theta_1\partial_2`, and among
`J_1+c\,\mathrm{ad}_1` only `c=0` has half-line spectral projections
mapping fields at `x^2=0` to such fields. Round 1 asserted that these
carry over "automatically" because the cut, the slice coordinate and the
slice tuple are functions of the one commuting tuple `J^Y`. That
inference is invalid: `\mathrm{ad}_1` is a **differential** operator, not
a function of `J^Y`, and the single-tuple argument covers multiplication
operators only.

In `Y`'s chart the dressed Jordan operators act by multiplication,
`J'_\mu f=\sigma^\mu f`, and the dressed gauge generator acts as the
first-order operator (appH L2290, exact for `\deg\sigma\le2`)
`\mathrm{ad}^X_1f=\mathrm i\theta_0^{\alpha\beta}(\partial_\alpha\sigma^1)(\partial_\beta f)`.
Then the two terms carrying `\partial_\beta f` cancel and

```
[J'_\mu, \mathrm{ad}^X_1] f
  = \sigma^\mu\,\mathrm{ad}^X_1 f - \mathrm{ad}^X_1(\sigma^\mu f)
  = -\mathrm i\,\theta_0^{\alpha\beta}(\partial_\alpha\sigma^1)(\partial_\beta\sigma^\mu)\,f .
```

With `\sigma^\mu=y^\mu+\epsilon(\theta_0b)^\mu`,
`\partial_\alpha\sigma^1=\delta^1_\alpha+\epsilon\partial_\alpha(\theta_0b)^1`
and `\partial_\beta\sigma^\mu=\delta^\mu_\beta+\epsilon\partial_\beta(\theta_0b)^\mu`,

```
[J'_\mu, \mathrm{ad}^X_1]
  = -\mathrm i\bigl[\theta_0^{1\mu}
     +\epsilon\bigl(\theta_0^{1\beta}\partial_\beta(\theta_0b)^\mu
     +\theta_0^{\alpha\mu}\partial_\alpha(\theta_0b)^1\bigr)
     +O(\epsilon^2)\bigr].
```

For the block `\theta_0` (`\theta_0^{12}=\theta_1`,
`\theta_0^{34}=\theta_2`) this gives: `\mu=1` vanishes **identically at
every order** by antisymmetry; at `\epsilon=0` the value is
`-\mathrm i\theta_0^{1\mu}=\mathrm i\Theta^{\mu1}`, the constant-block
value; and for `\mu=3,4` the `O(\epsilon)` coefficients are
`-\mathrm i(\theta_1\partial_2(\theta_0b)^3-\theta_2\partial_4(\theta_0b)^1)`
and
`-\mathrm i(\theta_1\partial_2(\theta_0b)^4+\theta_2\partial_3(\theta_0b)^1)`,
generically nonzero. Checks F1a--F1f verify the identity, the
`\epsilon=0` limit, the `\mu=1` vanishing and both `O(\epsilon)`
coefficients symbolically in 4 dimensions, with two controls: a concrete
profile gives `|[J'_3,\mathrm{ad}^X_1]|=1.15\times10^{-2}` and
`|[J'_4,\mathrm{ad}^X_1]|=8.03\times10^{-3}` at `\epsilon=0.01` (so the
removed claim fires), and at the constant block (`c=0`) both `O(\epsilon)`
coefficients are exactly 0 (so the check has teeth in both directions).

**What survives** (snippet 1, now in the payload): the cut, the slice
coordinate and the slice tuple are functions of the one commuting tuple
`J^Y`, their spectral projections commute, and the fibre of the cut over
the slice is well defined. That is an exact statement about multiplication
operators and needs no regularity beyond the symbol being a function.

**What is not claimed.** The "only `c=0`" half-line characterisation is
**not verified** here and is not in the payload. The gatekeeper's reason
for its failure (the slice-normal mode `e^{\mathrm ik_2y^2}` sees
`J'_1+c\,\mathrm{ad}^X_1` as multiplication by
`\sigma^1(y)-ck_2(\theta_0^{12}+\epsilon\theta_0^{\alpha2}\partial_\alpha(\theta_0b)^1)`,
whose half-line spectral sets are not half-lines in `y^2`) is **not
independently verified** by me; it is recorded as the reason the
characterisation was removed, not as a derived result. The commutator
computation above **is** verified and is recorded here as evidence for
the removal, not as a manuscript sentence (the gatekeeper's
instruction). Recording the first-order correction to the constant-block
commutation as its own manuscript statement is ranked avenue (2) below.

### 2. F10(iii) — the orbit and the slice

appH L2925 (verbatim): "A change of the tuple on the orbit, item~(ii) of
the paragraph on the Weyl functional calculus, moves the slice
`x^2=0` of the tuple to such a graph, with `\gamma=-(\theta_0\partial
G)^2` on `\Pi`, the index `2` denoting the component along `x^2`, so the
slices of the tuples of the orbit give the same first-order replica
data." Round 1's "moves the graph by a gradient term" mis-describes the
movement: the graph height `-\epsilon(\theta_0b)_2` changes by the single
component `\epsilon(\theta_0\partial\lambda)_2` of the orbit parameter's
derivative, which is one directional derivative, not a gradient on `Π`.
The payload now carries the corpus statement ("moves the slice to a graph
of the same first-order form") and does **not** import the symbol `γ`;
the corpus's `γ` and the payload's height are two descriptions of the
same first-order graph and reconciling their sign conventions is not
needed for anything claimed here. Check D1 (unchanged) re-runs the graph
computation for a gauge-shifted profile `b=A-\partial G` with the same
`O(\epsilon^2)` residual (ratios 6.67/7.58).

### 3. F3 — the regularity hypothesis: choice and verification

#### 3.1 What each statement consumes

Three separate needs, as the review identifies:

1. **The graph.** `σ^2=y^2+\epsilon(\theta_0b)_2` and
   `\partial\sigma^2/\partial y^2=1+\epsilon\partial_2(\theta_0b)_2`.
   `C^1` gives pointwise differentiability; a **global** graph over `Π`
   needs the uniform nondegeneracy
   `\epsilon\|\partial_2(\theta_0b)_2\|_\infty<1` (or compact support, or
   monotonicity). The `O(\epsilon^2)` remainder needs second derivatives.
2. **The uniform layer.** The pointwise containment
   `d(y)\le\epsilon|\zeta(y)|` on the difference set holds by the triangle
   inequality with **no** sup-norm hypothesis. The *layer*
   `\{d\le\epsilon\|\zeta\|_\infty\}` is uniform and meaningful only if
   `\|\zeta\|_\infty<\infty`, and a bound built from the supremum over a
   **collar** of `∂R` is false.
3. **The transport.** `T_\epsilon(y)=y+\epsilon\zeta(y)` must be a
   diffeomorphism with a Jacobian: `\zeta\in C^1` and `I+\epsilon\nabla\zeta`
   invertible, i.e. again `\epsilon` small relative to `\|\nabla\zeta\|_\infty`.

#### 3.2 The hypothesis choice

The review offered "smooth" (matching checks D1/D2/E2 and proposal §3) or
"`C^1` with `\|\theta_0b\|_\infty<\infty`" as the weakest workable
hypothesis, and left the choice to me. **I choose "smooth"**, applying
corrected snippet 3 verbatim, for three reasons:

- The offered weakest hypothesis is **not** sufficient for statement (1).
  Check F3b exhibits a `C^\infty` profile with finite sup norm for which
  the graph claim fails: `b_1=1200(1+0.3\cos y^1)(\sin 3y^2+0.3)` has
  `\|b_1\|_\infty=2028<\infty`, yet at `\epsilon=0.01` — where
  `\epsilon\|\partial_2b_1\|_\infty=46.8\gg1` — the zero set of
  `σ^2=y^2-\epsilon b_1` has **10** sign changes in `y^2` for each of
  three values of `y^1`, i.e. it is 10-valued over `Π` and is not a graph.
  A correct weakest hypothesis therefore needs a derivative clause as
  well, e.g. "`C^1` with `\|\theta_0b\|_\infty<\infty` and
  `\epsilon\|\partial(\theta_0b)\|_\infty<1`"; adopting it would depart
  from the verbatim snippet and would still not reach the corpus class.
- "Smooth" is the corpus's own idiom for exactly this kind of hypothesis
  (appH L2301--2302: "the symbol `s^\mu` of `Y'^\mu` in the Weyl calculus
  of `Y` is **smooth with polynomially bounded derivatives**"), so the
  payload reads consistently with the surrounding records.
- Every numerical check in the pack (D1, D2a, D2b, E2a, F3a, F6, F7b) uses
  analytic or `C^\infty` profiles, so the hypothesis actually verified
  matches the hypothesis stated.

**Residual wording note (recorded, not changed).** "Smooth" on `R^4` does
not by itself imply `\|\theta_0b\|_\infty<\infty`, which statement (ii)
now uses explicitly; the payload's use of the sup norm presupposes it is
finite (otherwise the statement is vacuous). The corpus idiom at
appH L2301 has the same structure. Flagged for the gatekeeper; no change
made, because snippet 3 must be applied verbatim.

**What is still not reached.** The corpus class for the first-order
symbol is **square-integrable `A`** (appH L2266 "For square-integrable
`A` and `\partial G` its minimiser is unique"; L2649 "with
square-integrable `A` and `F=\mathrm dA`"). Neither "smooth" nor the
`C^1` variant reaches it: an `L^2` profile has no pointwise zero set, so
statements (1) and (2) are unavailable in that class. Widening the class
is the review's ranked relaxation (1) and stays open.

#### 3.3 The sup norm is the right constant (check F3a)

For the spliced profile — unit base `(0.6,-0.8)` plus an inward spike of
height 200 at `(2.2,0)`, i.e. at distance 1.2 from `∂R` of the unit disc —
with `\epsilon=0.01`: the difference set reaches
`d_{\max}=1.2901`. The global bound gives
`\epsilon\|\zeta\|_\infty=1.9940\ge d_{\max}` (holds), while the
collar-restricted bound gives `\epsilon\cdot1.000=0.0100<d_{\max}`
(**control fires**). The pointwise containment also holds
(`\max(d-\epsilon|\zeta|)=-1.26\times10^{-5}`). This is why (ii) now uses
`\lVert\theta_0b\rVert_\infty` rather than the pointwise
`\lvert\theta_0b\rvert`: only the global sup gives a **uniform** layer.

### 3A. F7 — the transport derivation, corrected mechanism

Let `w=\bar\phi\psi` and `\zeta=\theta_0b`. The relabelling is
`R_\epsilon=T_\epsilon^{-1}(R)` with `T_\epsilon(y)=y+\epsilon\zeta(y)`,
so, by the change of variables `u=T_\epsilon(y)` **exactly**,

```
F(\epsilon) = \langle\phi,1_{R_\epsilon}\psi\rangle
            = \int_{R_\epsilon} w(y)\,dy
            = \int_R w(T_\epsilon^{-1}u)\,
              \det(I+\epsilon\nabla\zeta)^{-1}(T_\epsilon^{-1}u)\,du .
```

To first order `T_\epsilon^{-1}u=u-\epsilon\zeta(u)+O(\epsilon^2)` and
`\det(I+\epsilon\nabla\zeta)^{-1}=1-\epsilon\,\nabla\!\cdot\!\zeta+O(\epsilon^2)`,
so the integrand is

```
w(u) - \epsilon\bigl[\zeta\!\cdot\!\nabla w + w\,\nabla\!\cdot\!\zeta\bigr]
     + O(\epsilon^2)
 = w(u) - \epsilon\,\nabla\!\cdot\!(\zeta w) + O(\epsilon^2),
```

the bracket combining by the product rule. Hence
`F(\epsilon)=\int_R w-\epsilon\int_R\nabla\!\cdot\!(\zeta w)+O(\epsilon^2)
=\int_R w-\epsilon\int_{\partial R}(\zeta\cdot n)w\,d\sigma+O(\epsilon^2)`,
and the `O(\epsilon)` coefficient is exactly the boundary integral.

**The correction.** The Jacobian term `\nabla\!\cdot\!\zeta` enters at
`O(\epsilon)` and does **not** vanish for variable `\zeta`; the formula is
exact at `\epsilon=0` **by the Jacobian cancellation**, not because "the
profile variation enters the region only at `O(\epsilon^2)`" (round 1's
sentence, now withdrawn). For a **constant** profile `\nabla\zeta=0` and
the two accounts coincide — which is precisely why the constant-profile
numerics (D2b) could not expose the error.

**Verification.** F7a verifies the identity symbolically for arbitrary
`\zeta` (undefined functions): the difference from the transport-only
term `\nabla\cdot(\zeta w)-\zeta\cdot\nabla w` simplifies to exactly
`-w\,(\partial_1\zeta_1+\partial_2\zeta_2)`, with concrete value 0.3654
at the sample point (control fires). F7b verifies the formula numerically
for the **linear** profile `\zeta=Ay` with `\operatorname{tr}A=0.5\neq0`
— the case the constant-profile check cannot reach — computed on the
fixed region with the exact inverse map `(I+\epsilon A)^{-1}` and the
exact Jacobian `\det(I+\epsilon A)^{-1}`: finite difference
`-0.550570` against the boundary integral `-0.550573` (residual
`3.0\times10^{-6}`); omitting the Jacobian gives `0.387049` (residual
`9.4\times10^{-1}`) and inverting its sign gives `1.324673` (residual
`1.9`) — both controls fire. A grid computation for a spatially varying
`\zeta` (which would need the exact inverse map by iteration) was **not**
run; the variable-`ζ` case rests on the exact symbolic identity F7a, and
the review records that it confirms the variable-profile case by
derivation.

### 4. F5 — the trace record pointer (record only)

Round 1 §4 cited "the constant-block trace record of ch06 L130". ch06
contains no such record (check A2: 0 occurrences of
`\operatorname{Pf}`, 0 of "trace density"). The record is:

- appH L128--132: `\(W_\Theta(f)=\int\frac{d^4k}{(2\pi)^4}\tilde
  f(k)\,e^{\mathrm i k\cdot\hat X}\)` with
  `\([\hat X_\mu,\hat X_\nu]=\mathrm i\Theta_{\mu\nu}\)`;
  `\(\operatorname{Tr}W_\Theta(f)W_\Theta(g)=(2\pi)^{-2}|\operatorname{Pf}\Theta|^{-1}\!\int fg\)`
  "is exact, with the `(2\pi)^{-2}|\operatorname{Pf}\Theta|^{-1}\)` trace
  density of Remark~\ref{rem:ch3-trace-quadratic}";
- ch03 L480--491: for Schwartz symbols the Weyl trace formula and Moyal
  trace identity, and "the constant-`\(\Theta\)` trace density in this
  representation is `(2\pi)^{-2}|\operatorname{Pf}\Theta|^{-1}\)".

The constant `(2\pi)^{-2}|\operatorname{Pf}\theta_0|^{-1}` used in payload
(iii) is corpus-sourced from these two records; rule 7 is satisfied and no
number in the payload is unsourced. **No manuscript change**: the payload
cites no line.

### 5. F9 — the differentiability input on the state split

appH L2909 (verbatim): "For every quasi-free state `\omega_\epsilon` on
`Π` whose covariances `C_\epsilon` are **differentiable in
`\epsilon`**, ..."; L2913: "The first-order change of every functional of
the restricted covariances that is **differentiable at `C_0`** is
therefore exactly the sum of the change of the state with the cut
`1_R(J)` held fixed and the change of the cut with the state held fixed".
Parallel paragraphs record differentiability as an input elsewhere in the
corpus. The payload's (iv) now carries "for covariances differentiable in
`\epsilon`". The refusal to identify the state with the one prepared by
the background dynamics is unchanged and honoured.

### 6. F2 — the centre: transported, with the corpus qualification

The record transported is appH L3001--3003 (verbatim): "For a closed space
`V` of test functions on `Π`, the algebra generated by the fields and
momenta smeared in `V` has a trivial centre, and the subalgebra
commuting with every `G_\epsilon(\lambda)` is generated by the fields
smeared in the orthogonal complement of the range of `D_\epsilon` in `V`
and by all the momenta smeared in `V`. Its centre is generated by the
momenta smeared in the closure of the projection of that range onto `V`.
At the constant block, with `V` the range of `1_R(J)`, the centre is
generated by the `E(1_R\partial\psi)`, which are **formally, modulo the
generators with `\psi` vanishing on `∂R`**, the normal electric flux
through `∂R`: the electric centre named in Section~\ref{sec:status-B}."

Snippet 2 restores the intermediate description and the qualification.
**No new computation is supplied**: no closure of the range of the
*dressed* derivative is computed, and no integration by parts is performed
on the graph with the variable-coefficient operator
`\mathrm i\theta_0^{\alpha\beta}\partial_\alpha\sigma^\mu\partial_\beta`.
Check C4a verifies only the gauge-generator commutator identity, not the
centre. The flux identification is therefore **formal here exactly as it
is formal in the corpus record**, and claim 10 is re-classified
accordingly (Transported, not derived).

**Terminology collision (F2, second part).** appH L3003 names the flux
centre "the electric centre named in
Section~\ref{sec:status-B}", while the payload's next sentence fences "the
electric centre of the connection sector" — a different object, the one
of ch06 L140--143 ("A centre of that algebra, such as the electric centre
of the connection sector, is part of the definition; it is not
constructed there") and of the not-do list at appH L2296, which lives on
the **noncommuting** coordinate matrices. The payload now marks it "taken
on the noncommuting coordinate matrices without this dressing", so the
two sentences no longer read as contradictory. This is a scope
clarification, not a new claim; the fenced object belongs to the sibling
edge `A.nonconstant-background-joint-J-calculus-centre-gauge-invariance`
(attempted-open, serial) and is not constructed here.

### 7. F4 — the `b_2\neq0` gloss names all three objects

The corpus record has two clauses: appH L2916--2917 (`T_\kappa` maps
distributions supported on `x^2=t` to those supported on `x^2=t\pm b_2`,
and hence for no family of hypersurfaces does a cut with first-order
derivative `T_\kappa\neq0` do so) **and** L2918 "By (i) the fibres of
`J^X_2` give no such slice either." Round 1's gloss named only the first
comparison. Snippet 4 names all three objects the dressed construction
replaces: the cut of `X`, the slice of the constant block, and the fibres
of `J^X_2`. The substance — that within the dressed tuple the cut and the
slice are functions of one commuting tuple and commute exactly, for every
background profile — is unchanged and was verified by the review. The
corpus record stays valid for the comparisons it governs; it is not
refuted.

### 8. F6 — the D2b numbers, restated and decomposed

Round 1 quoted only the coarse resolution. Restated as the review
prescribes: **the two resolutions agree to `2.2\times10^{-7}` and each is
within `1.1\times10^{-6}` of the boundary integral** (formula value
`0.284743`; `fd(N=1001)=0.284742`, residual `8.79\times10^{-7}`;
`fd(N=2001)=0.284742`, residual `1.10\times10^{-6}`). Check F6 decomposes
the residual at fixed `N=2001` by refining `h` at `3\times10^{-3}`,
`10^{-3}`, `3\times10^{-4}`: the successive gaps are `1.14\times10^{-6}`
and `1.30\times10^{-7}` (ratio **8.8**, the `O(h^2)` signature for a
tripling of `h`), giving `C=0.143` and a truncation contribution of
`1.4\times10^{-7}` at `h=10^{-3}`; the remaining **quadrature floor is
`9.6\times10^{-7}`**, set by the sharp-disc cell-centre rule. So the
quoted `1.1\times10^{-6}` is dominated by the grid quadrature, not by the
finite difference, and the check's own acceptance threshold
(`r_2<0.02|formula|\approx5.7\times10^{-3}`) is far looser than the
observed residual — recorded, as the review notes.

### 9. F8 — the expanded staleness list

See "Proposed changes → Stale passages elsewhere". **Five** entries,
each with its scope qualifier: the review's three plus the two round-1
entries, of which one is reclassified. The deferral of the optional ch06 edit to the
sibling chain is unchanged and is sound (the review confirms the anchor
uniqueness and that applying it would trigger protocol 3(c)).

### 10. Comparison with the original target (unchanged from round 1)

The original target is the algebra of `def:rhoD` on nonconstant
backgrounds **in general**, with its slice, canonical momenta, state and
centre, and ultimately the derivation of
`Assumption~\ref{ass:dictionary}`. This package constructs those four
ingredients **within the Darboux class at first order in the background
gradient, Euclidean, with the selection an input**. It does not derive
the assumption, does not treat the general noncentral background (appH
L4394--4396 names the further data a constant-`\Theta` canonical pair of
the rank-4 kind, which is not in the corpus), does not reach orders
beyond the first, does not identify the state with the dynamically
prepared one, does not supply the `\mathcal R_b` cover-lift prescription,
and does not construct the Lorentzian form. The round-2 corrections
**narrow** three of the five ingredients (slice-preservation removed,
centre qualified and re-classified as transported, state split made
conditional on differentiability) and **widen the honesty of the
hypothesis** (smooth profile stated explicitly). Nothing in round 2 moves
the package closer to closing the original target; it removes over-claims
so that what remains can be accepted.

## Claim classification

Claims 4, 5, 6, 7, 9, 10 are revised from round 1; 15 and 16 are new.

| # | Claim | Class (round 2) |
|---|-------|-------|
| 1 | Jordan commutator identities `[J_\mu,J_\nu]=\tfrac14\mathrm{ad}_{C^{\mu\nu}}`, `[J_\mu,\mathrm{ad}_\nu]=\tfrac12(L_C+R_C)`, `[\mathrm{ad}_\mu,\mathrm{ad}_\nu]=\mathrm{ad}_C` | established (exact; appH L4316--4321; check B residuals `2.0\times10^{-16}`/`4.4\times10^{-16}`/`8.0\times10^{-16}`, 3 controls fire) |
| 2 | Star-product convention from the Weyl-map phase; parity of the Jordan combination; `(\mathcal J-\mathcal M)_f=-\tfrac18\theta_0\theta_0(\partial\partial f)\partial\partial` for `\deg f\le3`; `[\sigma,f]_\star=\mathrm i\theta_0\partial\sigma\partial f` for `\deg\sigma\le2`; degree bounds load-bearing | established (derived here from the corpus Weyl map; pinned against appH L2290, L2463, L2474--2477; check C) |
| 3 | Darboux dressing data: `Y`, `σ^\mu=y^\mu+\epsilon(\theta_0b)^\mu`, commuting `J'_\mu`, cut `1_{σ^{-1}(R)}(J^Y)`, first-order minimiser | established within class (accepted item 196; consumed, not re-derived) |
| 4 | Slice = graph of first-order height `-\epsilon(\theta_0b)_2` by the implicit function theorem; the gauge orbit moves the slice to a graph of the same first-order form with `F=dA` invariant | established (derived here; check D1, `O(\epsilon^2)` residual ratios 7.65/7.91 and 6.67/7.58, control fires). **Revised**: round 1's "shifts the graph by a gradient term" replaced by the corpus statement (appH L2925); `(θ_0 dλ)_2` is one directional derivative, not a gradient on `Π` |
| 5a | The cut, the slice coordinate and the slice tuple are functions of the one commuting tuple `J^Y`; their spectral projections commute; the fibre of the cut over the slice is well defined | established (exact; multiplication operators in `Y`'s chart; snippet 1) |
| 5b | The constant-block facts that `J_1,J_3,J_4` commute with `ad_1`, and that only `c=0` among `J_1+c\,ad_1` has the half-line mapping property, hold automatically in the dressed calculus | **REFUTED for the commutator half; NOT VERIFIED for the half-line half.** `[J'_\mu,\mathrm{ad}^X_1]=-\mathrm i\theta_0^{1\mu}+O(\epsilon)\partial(\theta_0b)` is generically nonzero at first order (checks F1a--F1f, 2 controls). Removed from the payload |
| 6 | Cut boundary layer: the difference is supported in the uniform layer `\{d\le\epsilon\lVert\theta_0b\rVert_\infty\}` | established (exact triangle inequality; check D2a equality attained; **revised** to the sup norm, with F3a showing a collar-restricted bound is false and F3a's pointwise containment holding separately) |
| 7 | Transport formula for `\frac{\mathrm d}{\mathrm d\epsilon}\langle\phi,1_{R_\epsilon}\psi\rangle|_0=-\int_{\partial R}(\zeta\cdot n)\bar\phi\psi` | established for smooth profiles at `\epsilon=0`, **derived including the Jacobian cancellation** (F7). Round 1's mechanism sentence withdrawn. Now covered numerically for a variable profile with nonzero divergence (F7b, linear `ζ`, residual `3.0\times10^{-6}`, 2 controls) and symbolically for arbitrary `ζ` (F7a); a grid run for spatially varying `ζ` was **not** run |
| 8 | Momentum lift: tilt identity, CCR equal up to tilt and induced density, density-rescaling equivalence exact | established (derived here; checks E2a ratio 4.02, E2c exact diff 0, control E2b fires; E1c item-227 control `1.8\times10^{-14}`) |
| 9 | Lifted state = restriction of the Gaussian kernel `Q_X`; first-order state/cut split | conditional (Gaussian order; `Q_X` is a corpus object at Gaussian order about `X`; the split is derived **conditional on covariances differentiable in `\epsilon`**, appH L2909/L2913 — now stated in the payload; identification with the dynamically prepared state is UNRESOLVED) |
| 10 | Centre of the subalgebra commuting with the dressed gauge generator | **Transported, not derived**: established to first order by transport of the constant-block record (appH L3001--3003); the flux identification is **formal**, as at the constant block; no closure of the dressed range and no integration by parts on the graph is supplied. Electric centre of the connection sector / gauge-invariant subalgebra on the noncommuting background: UNRESOLVED (sibling edge), now explicitly marked as the undressed object |
| 11 | The `b_2\neq0` support obstruction dissolves within the dressed tuple | established (structural; the corpus record at appH L2916--2918 stays valid for its three objects, all now named) |
| 12 | Agreement with `P_\omega` to leading order in derivatives; difference near the boundary layer | corpus record (appH L2680) + derived layer statement |
| 13 | `\mathcal R_b`/Moyal-remainder cover lift for replica data on the dressed cut | unresolved (record appH L2926 stands; not needed for the algebra construction, not supplied) |
| 14 | The package closes nothing in Problem A; sub-problem 1 remains open in general | established (scope) |
| 15 | The regularity hypothesis: the construction as stated needs `b` smooth; `C^1` with `\|\theta_0b\|_\infty<\infty` alone does **not** support the global graph claim | established (obstruction, verified: F3b gives a `C^\infty` bounded profile whose zero set is 10-valued over `Π` at `\epsilon=0.01`; F3a gives the sup-norm necessity with a control). The corpus class square-integrable `A` (appH L2266, L2649) is **not reached** |
| 16 | The dressed commutator `[J'_\mu,\mathrm{ad}^X_1]=-\mathrm i\theta_0^{\alpha\beta}(\partial_\alpha\sigma^1)(\partial_\beta\sigma^\mu)`, its `\epsilon=0` limit and its `O(\epsilon)` coefficients for `\mu=3,4` | established (derived here and verified symbolically in 4 dimensions with 2 controls; **not** in the manuscript — recorded as evidence for the F1 removal) |

## Proposed changes

One insertion; no deletions, no replacements of existing text.

**File**: `chapters/appH-microscopic-proofs.tex` (the only mandatory
edit).

**Anchor** (unique two-line combination; the one-line stem
`\paragraph{Missing step.}` occurs **9** times in live bytes — pinned and
asserted by the r2 generator, F10(i) — the two-line combination exactly
once; positive control: the non-unique stem splice raises):

```
\paragraph{Missing step.}
Either route of the Problem~A item of Section~\ref{sec:ch17-done}:
```

**Insertion**: the corrected payload below, immediately before the anchor
(canonical splice `payload + anchor`; the anchor and the whole Missing
step paragraph are kept verbatim). The payload occupies **POST lines
3557--3635**; the anchor moves from PRE line 3557 to **POST line 3636**.
Source: `payload_src_r2.tex` (round 1's `payload_src_r1.tex` is kept).

```latex
\paragraph{The constant-block restriction lift in the Darboux class.}
For coordinate matrices within Hilbert--Schmidt distance of a Darboux
tuple, with the positive-definite form \(h\) and its selection taken as
inputs and the background profile \(b\) smooth, the Presentation-A
algebra of Definition~\ref{def:rhoD} is constructed on nonconstant
backgrounds at first order in the background gradient. Write
\(J^Y_\mu\) for the commuting Jordan operators of the selected tuple
\(Y\), \(\sigma^\mu\) for the symbols of \(X^\mu\) in its Weyl calculus
and \(b=A-\partial G\) for the first-order profile of the background, so
that \(J'_\mu=\sigma^\mu(J^Y)\) and the difference \(J^X_\mu-J'_\mu\) is
the Moyal remainder of second order in derivatives.
(i) \emph{Slice.} The slice is the zero set of the dressed slice
coordinate \(J'_2=\sigma^2(J^Y)\), a graph over \(\Pi\) of first-order
height \(-\epsilon(\theta_0 b)_2\), well defined by the implicit function
theorem since \(\partial\sigma^2/\partial y^2=1\) at \(\epsilon=0\); the
gauge orbit moves the slice to a graph of the same first-order form, with
\(F=dA\) invariant. Because the cut, the slice coordinate and the slice
tuple are functions of the one commuting tuple \(J^Y\), their spectral
projections commute and the fibre of the cut over the slice is well
defined.
(ii) \emph{Cut.} The cut is \(1_{\sigma^{-1}(R)}(J^Y)\), the
constant-block cut with the region relabelled by the symbol. Its
difference from \(1_R(J^Y)\) is supported within distance
\(\epsilon\lVert\theta_0 b\rVert_\infty\) of \(\partial R\), and the derivative
of its form at \(\epsilon=0\) is the boundary transport
\[
  \frac{\mathrm d}{\mathrm d\epsilon}
  \big\langle\phi,1_{R_\epsilon}\psi\big\rangle\Big|_{\epsilon=0}
  =-\int_{\partial R}(\theta_0 b\cdot n)\,\bar\phi\psi\,d\sigma ,
  \qquad R_\epsilon=\{y:\,y+\epsilon\,\theta_0 b(y)\in R\},
\]
with \(n\) the outward normal.
(iii) \emph{Momenta.} The Weyl identification of \(Y\) is an isometry up
to the constant \((2\pi)^{-2}\lvert\mathrm{Pf}\,\theta_0\rvert^{-1}\),
so the constant-block symplectic form transports. The lifted canonical
momenta are the constant-block momenta pulled back to the graph with the
explicit first-order tilt of the normal-derivative data, the lifted
canonical commutators equal the constant-block ones on the
graph-evaluated data up to that tilt and the induced density, and the
one-particle space of the lifted algebra is the graph restriction of the
constant-block one-particle space with the induced density.
(iv) \emph{State.} The lifted state is the restriction of the Gaussian
kernel about \(X\) to the lifted algebra, quasi-free with the restricted
covariance; its first-order change splits into the change of the state
at fixed cut and the change of the cut at fixed state, as at the constant
block, for covariances differentiable in \(\epsilon\). The identification
of this state with the state prepared by the background dynamics is not
constructed here.
(v) \emph{Centre.} The linearised gauge generator acts as the constant
block Gauss operator plus the background-gradient correction, exactly
for symbols of degree at most \(2\); the centre of the subalgebra
commuting with it is the momenta smeared in the closure of the
projection of the range of the dressed derivative onto the relabelled
cut, which at the constant block is, formally modulo the generators that
vanish on the boundary, the normal electric flux through the relabelled
boundary, and is carried along as at the constant block. The electric
centre of the connection sector, taken on the noncommuting coordinate
matrices without this dressing, and a gauge-invariant subalgebra on the
noncommuting background itself are not constructed here.
The support obstruction for \(b_2\neq0\) recorded in the paragraph on
the slice, the momenta and the state on the range of \(P_\omega\) concerns
the cut of \(X\) and the slice of the constant block and the fibres of
\(J^X_2\): within the dressed tuple the cut and the slice are functions of
one commuting tuple and commute exactly, for every background profile.
The costs are the selection inputs, the Moyal remainder of second order
in derivatives, and the agreement with the Weyl functional calculus only
to leading order in derivatives. The slice graph, the relabelling layer
and its transport, the tilt identity and the lifted commutators are
checked by grid computation, and the Moyal, Jordan and covariance
identities by exact symbolic, finite-matrix and lattice computation.
They do not construct the state prepared by the background dynamics,
the electric centre or a gauge-invariant subalgebra on the noncommuting
background itself, general non-Darboux backgrounds, the Lorentzian
form, orders beyond the first, the \(\mathcal R_b\) cover lift, or the
identification sub-problem of the missing step recorded below, and they
do not derive Assumption~\ref{ass:dictionary}, and close nothing in
Problem~A. Problem~A remains OPEN; its completion remains PROGRAMME
CONDITIONAL.
```

**Snippet compliance.** Corrected snippets 1, 2, 3 (both parts) and 4 of
`review-r1.md` are present **verbatim**, up to line wrapping at the
splice boundaries the review itself specifies (snippets 1 and 2 begin
mid-line in the round-1 POST numbering, so their first words continue the
preceding line). Generator guard **G3** checks all five blocks by
whitespace-normalised containment and has an injected positive control
(`subalgebra` → `sub-algebra` in snippet 2) that must **not** be found;
the control fires.

**Labels used** (all verified present, no new labels, no `\cite`):
`def:rhoD` (ch06 L176), `ass:dictionary` (used throughout appH).

**Splice accounting** (generator output `output_payload_r2.txt`):

| | sha1 | bytes | CRLF |
|---|---|---|---|
| PRE (`chapters/appH-microscopic-proofs.tex`) | `f4f130e1afbcb35ac0be1d6b03c934ebee9630f4` | 1811292 | — |
| INS r1 (superseded) | `968af6d8c7a72f1b55f7a603459150b38418c454` | 4905 | 77 |
| **INS r2** | `29fe0c92c72ae4c016f243f7cf7ac2f0669c8475` | **5097** | **79** |
| POST r1 (superseded) | `592801a1998955f14b94de0fdb73d8af1b870615` | 1816197 | — |
| **POST r2** | `c676abd35f9cfce817b9fcf0df7046170e57ef8e` | **1816389** | — |

`POST = PRE + INS` exactly (1811292 + 5097 = 1816389); the payload grew
by 192 B and 2 lines. PRE is **unchanged** from round 1, so the anchor
and the splice point are unchanged. Kit guards: `payload guards: CLEAN`;
all **22** `CTRL-FIRED`; G2 escape survival `diff: {}` with the CR-eating
control detected; G1 anchor uniqueness with the 9-fold stem control
raising `anchor occurs 9 times`; G3 verbatim snippets with the perturbed
snippet control not found.

**Compile certificate** (`output_cert_r2.txt`, captured):
`sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]`;
`undefined citations: 0, undefined references: 0, multiply defined: 0,
"There were undefined": 0`; `bibtex Warning--: 0`;
`Overfull hbox: total 1, > 2.0pt 0, max 0.245pt` (right-margin
discipline satisfied: no box above the 2pt threshold; the single box is
the pre-existing baseline one, identical to round 1); `Output written:
714 pages, 4953971 bytes`; probe
`constant-block restriction lift in the Darboux class`: **1**;
`git diff --check rc=0, 0 lines` with the trailing-space control
**FIRED**; `scratch trees removed: True`; **CERT PASS**, exit 0. The
certified bytes are the POST above (sha1
`c676abd35f9cfce817b9fcf0df7046170e57ef8e`, 1816389 B).

**Stale passages elsewhere** (recorded; **NOT** edited in this package).
Expanded from two entries to **five** per F8 and the round-2 sweep; every
entry is a scoped record, none is contradicted:

1. `chapters/ch06-entanglement-equilibrium.tex` L165--170: "Section~\ref{sec:status-A}
   records, under a selection taken as an input and for coordinate
   matrices within Hilbert--Schmidt distance of a Darboux tuple ..., a
   different, selection-based first-order construction of a commuting
   dressing of the \(J_\mu\) and of its joint spectral projections, not
   of the algebra." After integration "not of the algebra" is
   **scope-stale for the Darboux class**. Optional secondary edit (one
   replacement; the anchor is unique in live bytes — the appH L9883
   occurrence lacks "spectral", re-verified in round 1): replace
   `of its joint spectral projections, not of the algebra.` with
   `of its joint spectral projections; the algebra generated on the
   relabelled cut at first order is constructed in
   Section~\ref{sec:status-A}.` **DEFERRED to the sibling chain** (see
   the serialization warning).
2. `chapters/ch06-entanglement-equilibrium.tex` L162--164: "The slice,
   the momenta and the state on such backgrounds, and with them the
   algebra, are not constructed; constructing them is part of
   Problem~A." **Reclassified in round 2 from "remains accurate as
   scoped" to AMBIGUOUS.** Scope qualifier: the sentence sits in the
   `P_\omega` paragraph and "such backgrounds" most naturally means the
   general nonconstant backgrounds it treats, but the Darboux class *is*
   a class of nonconstant backgrounds and the new paragraph constructs
   the slice, the momenta and the state there at first order, so a reader
   can read the sentence as including the Darboux class. No edit is
   proposed here: the passage is shared with the sibling edge and any
   edit would be a scope-statement change triggering protocol 3(c).
3. `chapters/appH-microscopic-proofs.tex` L2296, the Darboux paragraph's
   closing not-do list: "They do not derive the selection from the matrix
   theory or its integral, prove existence or uniqueness of a minimiser
   beyond first order, treat the Lorentzian form, coordinate matrices
   outside the class of (ii), **the canonical momenta and the state of
   the Gaussian action about \(X\)**, the replica entropy on such
   backgrounds, the electric centre of the connection sector or a
   gauge-invariant subalgebra, ...". Scope qualifier: the list scopes
   *that paragraph's* derivation (item 196), not later constructions, so
   there is no contradiction; but after integration a reader reconciling
   the two finds the momenta-and-state item ambiguous for the Darboux
   class at first order. Recorded, no edit.
4. `chapters/appH-microscopic-proofs.tex` L4392--4396 (Problem B,
   "Nonconstant backgrounds"): "When \(C^{\mu\nu}\) is not central,
   \([J_\mu,J_\nu]=\tfrac14\mathrm{ad}_{C^{\mu\nu}}\) does not vanish. ...
   The joint calculus, and with it \(\mathcal A^J_D\), then needs further
   data, such as a constant-\(\Theta\) canonical pair of the kind
   classified for the rank-\(4\) stationary point in
   Section~\ref{sec:status-A}, and it is not constructed here; ...".
   Scope qualifier: this is a **Problem B** record about the *general*
   noncentral background, where no commuting tuple is available. The
   Darboux construction supplies such a pair **by input selection** (the
   selected `Y` has `[Y^\mu,Y^\nu]=\mathrm i\theta_0^{\mu\nu}` constant)
   and constructs the algebra at first order within the class, so
   "it is not constructed here" becomes **class-ambiguous**. The gating
   gap for the general case is untouched: no corpus data exists for a
   general constant-`\Theta` canonical pair. Recorded, no edit.

5. `chapters/appH-microscopic-proofs.tex` L2681, the closing scope list of
   the Weyl functional calculus paragraph — the same paragraph as the
   L2680 record the payload's cost sentence cites: "They do not treat the
   projection \(P_\omega\) at first order, decide whether its replica
   data depend on \(\omega\), **construct the slice, the canonical
   momenta, the state or the algebra on nonconstant backgrounds**, treat
   orders beyond the first, the electric centre or a gauge-invariant
   subalgebra, ...". **Found by the round-2 sweep, not named in
   review-r1.** Scope qualifier: the list scopes that paragraph's own
   construction (the Weyl functional calculus cut, singled out among cuts
   without a selected tuple), so there is no contradiction; but the new
   paragraph constructs the slice, the momenta, the state and the algebra
   on nonconstant backgrounds within the Darboux class, so the clause
   becomes **class-ambiguous** in the same way as entries 3 and 4. It is
   the closest of the five to a direct tension, because it names all four
   ingredients. Recorded, no edit (it is a scope statement outside the
   Problem A missing-step paragraph; editing it would trigger protocol
   3(c)).

**Serialization warning** (unchanged): the ch06 passages are shared with
the sibling edge
`A.nonconstant-background-joint-J-calculus-centre-gauge-invariance`
(attempted-open, serial). The optional ch06 edit must be applied only
after the sibling chain is resolved, or with its consent, and the
integrator must re-verify the anchor against the current tree. The
mandatory appH insertion does not overlap the sibling edge's passages (it
is in the Problem A section, immediately before the Missing step
paragraph). Accepting the optional ch06 edit would make the package a
scope-statement change and trigger the gatekeeper full scan (protocol
3(c)) at integration.

## Verification scripts

All under `proposals/325-a-nonconstant-background-algebra-lift/`. Round-1
files are kept unchanged; round-2 files are new.

| file | role |
|---|---|
| `verify_325_r1.py` | round-1 pack, 50 checks, Parts A--E (**kept; re-run unmodified inside r2**) |
| `verify_325_r2.py` | round-2 pack: imports and re-runs Parts A--E from r1, adds Part A2 (16 checks: 15 verbatim passages + 1 negative on ch06) and Part F (F1 commutator, F3 regularity, F6 residual decomposition, F7 transport with the Jacobian) — **86 checks** |
| `output_verify_325_r2.txt` | captured output: `--- summary: 86 checks, 0 failures ---` |
| `payload_src_r2.tex` | corrected payload source (78 source lines; round 1's kept) |
| `make_payload_325_r2.py` | generator: PRE pin, kit guards + 22 controls, G1/G2/**G3** with controls, canonical splice, splice report, writes `appH-spliced-r2.tex` and `output_payload_r2.txt` |
| `output_payload_r2.txt` | captured guard/splice report |
| `appH-spliced-r2.tex` | the POST bytes certified out of repo (round 1's `appH-spliced.tex` kept) |
| `output_cert_r2.txt` | out-of-repo compile certificate: CERT PASS |
| `output_verify_325_r1.txt`, `output_payload_r1.txt`, `output_cert_r1.txt`, `proposal-r1.md`, `review-r1.md`, `payload_src_r1.tex`, `make_payload_325_r1.py` | round-1 artefacts, kept |

**Reproduction pack** (run from the repository root; the scratch directory
must be outside the repository):

```
python -I -B proposals/325-a-nonconstant-background-algebra-lift/verify_325_r2.py
python -I -B proposals/325-a-nonconstant-background-algebra-lift/make_payload_325_r2.py
python scripts/payload_kit.py cert C:/Users/redgi/AppData/Local/Temp/namcg325r2cert chapters/appH-microscopic-proofs.tex=proposals/325-a-nonconstant-background-algebra-lift/appH-spliced-r2.tex --probe "constant-block restriction lift in the Darboux class"
```

Expected invariant outputs:

- `verify_325_r2.py`: exit 0; final line `--- summary: 86 checks, 0
  failures ---`. PIN lines: appH
  `21f9e9562a6068368bf5aae228d3f5394356c1634b52a67d861bd0d1a3e70083`
  size 1811292; ch06 `76319b1dae54...` size 26809; ch17 `d21372c7cf79...`
  size 40850; ch03 `53b067832255...` size 38966; frontier `75d800868f...`
  size 5479653. Part A: 22 passage checks `found 1` and the frontier
  check `found 18` (F10(ii) — round 1's "all 23 report found 1" was
  wrong). Part B residuals `<10^{-15}` with the three controls at
  `3.3\times10^{-1}`, `7.1\times10^{-1}`, `3.2\times10^{-3}`. Part C1--C4a
  simplify to 0; C4b third-order coefficient
  `I*Derivative(f(x, y), x, (y, 2))/4`. D1 ratios 7.65/7.91 and 6.67/7.58,
  control 1.131. D2a `0.050000 <= 0.050000`. D2b formula `0.284743`,
  residuals `8.79e-07` / `1.10e-06`, resolution stability `2.21e-07`.
  E1c `1.82e-14` with controls `5.14e-03` and `6.58e+00`; E2a ratio 4.02;
  E2b `0.086 -> 0.043`; E2c diff `0.00e+00`. Part A2: 15 checks `found 1`
  and the ch06 negative check `Pf count 0`. **F1e** `|[J'_3,ad^X_1]| =
  1.153e-02`, `|[J'_4,ad^X_1]| = 8.032e-03`; **F1f** both `O(\epsilon)`
  coefficients `0`. **F3a** `max dist 1.2901 <= 1.9940` with the collar
  control `1.2901 > 0.0100`; **F3b** sign changes `[10, 10, 10]`,
  `sup|b_1| 2028.0`, `sup|d_2 b_1| 4680.0`. **F6** gaps `1.14e-06 ->
  1.30e-07` (ratio 8.8), quadrature floor `9.57e-07`. **F7a** difference
  `-(Derivative(z1,y1)+Derivative(z2,y2))*w`, concrete value `0.3654`;
  **F7b** formula `-0.550573`, `fd(inv) -0.550570` (res `3.04e-06`),
  controls `0.387049` and `1.324673`.
- `make_payload_325_r2.py`: exit 0; `payload guards: CLEAN`; exactly 22
  `CTRL-FIRED` lines; `G2 ... diff: {}` and `G2/CTRL ... YES`; `G1
  one-line stem occurs 9 times; two-line anchor occurs 1 times` and the
  control raising `anchor occurs 9 times`; all five `G3 ... verbatim in
  payload: YES` and `G3/CTRL perturbed S2 found: NO`; `INS sha1
  29fe0c92c72ae4c016f243f7cf7ac2f0669c8475, 5097 B, CRLF=79`; `POST sha1
  c676abd35f9cfce817b9fcf0df7046170e57ef8e  1816389 B`; `payload POST
  lines 3557-3635`.
- certificate: exit 0; `CERT PASS`; the POST sha1 above with 1816389 B;
  `rc=[0, 0, 0, 0]`; 0 undefined citations/references/multiply defined;
  `Overfull hbox: total 1, > 2.0pt 0, max 0.245pt`; `714 pages`; probe
  count **1**; `git diff --check rc=0` with the trailing-space control
  FIRED; `scratch trees removed: True`.

## Decisions Taken

Round-1 decisions 1--10 stand (target interpretation; within-class scope;
sibling fencing; the state ingredient as the Gaussian-kernel restriction;
payload in appH only; the weighing of package 324's relaxations; the
weighing of the scout routes; the star-product convention; the CCR
statement precision; the transport formula stated exactly at
`\epsilon=0`). Round-2 decisions:

11. **F1: remove, do not replace.** The `ad_1` sentence is removed
    (snippet 1) rather than repaired. Rejected alternatives: (a) keeping
    a weakened version about multiplication operators only — that *is*
    snippet 1, so this is the same choice; (b) adding the derived
    first-order commutator correction to the payload — rejected because
    the gatekeeper records it as evidence for the removal, not a
    manuscript sentence, the construction does not need it, and the
    "only `c=0`" half would remain unverified; it is ranked avenue (2)
    below instead.
12. **F3: hypothesis "smooth", applied verbatim.** Reasons and the
    verification of the weaker alternative's insufficiency are in §3.2.
    Rejected alternative: "`C^1` with `\|\theta_0b\|_\infty<\infty`" —
    refuted as sufficient for the global graph claim by check F3b, and it
    would depart from the verbatim snippet without reaching the corpus
    class. Also rejected: importing the corpus's square-integrable `A`
    class — statements (1) and (2) are unavailable there (no pointwise
    zero set for an `L^2` profile); widening the class is ranked avenue
    (1).
13. **F2: transport, re-classified.** Claim 10 is recorded as "transported,
    not derived" with the flux identification formal, and the fenced
    object is marked as the undressed one. Rejected alternative: supplying
    the closure of the dressed range and an integration by parts on the
    graph — that is new mathematics beyond the review's required action
    and belongs to a follow-up, not to a revision round.
14. **F7: correct the mechanism, keep the formula.** The payload carries
    only the formula (unchanged); the derivation sentence in the record is
    replaced by the Jacobian-cancellation derivation, now verified
    symbolically (F7a) and numerically for a divergent profile (F7b).
    Rejected alternative: dropping the formula from the payload — it is
    correct and is the review's own confirmed statement.
15. **F6: restate and decompose.** Both the prescribed wording and the
    new decomposition (F6) are recorded, so the residual is attributed
    correctly (quadrature floor `9.6\times10^{-7}`, truncation
    `1.4\times10^{-7}`) instead of being quoted at one resolution.
16. **F8: record, do not edit.** All four stale passages are recorded
    with scope qualifiers; ch06 L162--164 is reclassified from "accurate
    as scoped" to ambiguous. The optional ch06 edit stays **deferred** to
    the sibling chain (serialization + protocol 3(c)). Rejected
    alternative: editing appH L2296 or L4394--4396 in the same payload —
    both are scope statements outside the Problem A missing-step
    paragraph and would enlarge the mandatory edit and trigger 3(c).
17. **F10(iv): correct the dependency claim** to "items 212, 214 and 227
    consumed; 213 and 215 not addressed", read against the live ledger
    items 212--216 and the appH line ranges the edge names. This narrows
    the package's claimed coverage of `requires_symbols` (2).
18. **Verification pack grows by import, not duplication.** `r2` imports
    and re-runs `verify_325_r1.py`'s Parts A--E unmodified, so the round-1
    checks are provably still green and cannot drift between rounds.

## Milestone assessment

**No MILESTONE.md trigger fires; classification: routine** — unchanged
from round 1, and the round-2 work reinforces that reading. Trigger 1 was
considered again: two of the three required revisions are wording/scope
corrections and the third (the regularity hypothesis) *adds* a hypothesis;
the package removes an over-claim rather than deriving a new step, and the
derivation remains class-bounded (Darboux/Hilbert--Schmidt, first order,
selection an input). The original target (the algebra on nonconstant
backgrounds in general) is not derived and the edge's success criterion is
not met. Triggers 2--5 do not apply (no new no-go; no merged claim found
wrong; no label change; no core change). The gatekeeper decides.

## Status-label recommendation

**None.** No label change is proposed anywhere, and no label edit is made
in the LaTeX.

Critical-path list re-derived from the current manuscript
(`ch17-agenda.tex` `sec:ch17-done`, L720--752): the completion items are
Problem A (L721--723), Problem B (L724--727), Problem C (L728--731),
Problem D1 (L732--737), Problem E (L738--739), Problem F (L740--742),
Problem G-derived (L743--746), Problem N (L747--751) — the critical-path
set is **A, B, C, D1, E, F, G-derived, N**; Problems H, I, J are optional
within their stated scopes (L705). This matches the current ledger
snapshot and the round-1 derivation. Affected labels: none. Problem A
remains "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived
label. Completion: PROGRAMME CONDITIONAL" (appH L15--17).

## Author decision needed

**None.** The F3 regularity-hypothesis choice was a `RESEARCHER-DECISION`
and is decided here (§3.2, decision 12) in favour of the verbatim
snippet. The optional ch06 edit remains a routine wording/scope record
decision: recorded, not applied, deferred to the sibling chain. Nothing in
this round changes a status, priority, completion label, Chapter 17
scope, the critical-path set or a core assumption.

## Remaining open step

To close sub-problem 1 in general (the original target of this edge), and
the avenues this round leaves open, ranked derivation-first:

1. **Widen the profile class** to the corpus's square-integrable `A`
   (appH L2266, L2649), or re-state the construction so that statements
   (1) and (2) survive an `L^2` profile. This decides whether the present
   result is inside or outside the accepted Darboux class, and it is the
   review's rank-1 relaxation. Success criterion: a slice/cut statement
   whose hypothesis is the corpus class.
2. **Record the first-order correction to the constant-block commutation**
   as its own statement: `[J'_\mu,\mathrm{ad}^X_1]` is derived and
   verified here (claim 16), but the "only `c=0`" half-line
   characterisation is **not verified** and would need the spectral
   analysis of `J'_1+c\,\mathrm{ad}^X_1` on the slice-normal modes. This
   is a small, positive-aimed follow-up that consumes claim 16 directly.
3. **Orders beyond the first** in the background gradient: higher-order
   slice graph (which needs the derivative control identified in §3.1),
   momentum tilt, state split, and the Moyal series beyond the leading
   remainder.
4. **Derivation of the selection** (`h`, `S_h`) from the matrix theory
   (appH L2295), removing the package's main input; and existence /
   uniqueness of the minimiser beyond first order (appH L2296).
5. **General non-Darboux backgrounds** via a constant-`\Theta` canonical
   pair (appH L4394--4396) — the gating gap and the highest-impact
   relaxation, but **no corpus data exists for it**.
6. **Dynamical state identification**: the restricted Gaussian state
   versus the state prepared by the background dynamics (the
   half-space/BW preparation record is constant-block, appH
   L4343--4344). Needed before the algebra can feed the modular/entropy
   chains.
7. **Derivation of the centre** rather than transport of it: the closure
   of the range of the dressed derivative, and an integration by parts on
   the graph with the variable-coefficient operator
   `\mathrm i\theta_0^{\alpha\beta}\partial_\alpha\sigma^\mu\partial_\beta`,
   would upgrade claim 10 from "transported" to "derived".
8. **Cover lift of the `\mathcal R_b`/Moyal remainder** for replica data
   on the dressed cut (appH L2926; not needed for the algebra
   construction, needed for the replica/entropy line).
9. **The items the edge names but this package does not address**: item
   213 (tangency/`H_T`, package 299-a) and item 215 (the third term,
   appH L3066--3071, package 301-a). `requires_symbols` (2) stays
   partially met until these are lifted as well.
10. **Lorentzian form** (gated on Problem E; the selection fails for the
    Lorentzian form — Darboux record).
11. **Sibling edge**: the electric centre of the connection sector and
    the gauge-invariant subalgebra on the noncommuting background
    (attempted-open; serial; never merged with this edge).
12. **Sub-problem 2**: the error-controlled identification with
    `H_D`/`U_{\mathrm{ent}}` (bounded by package 324; unchanged).
13. **Diamond identification** of the cut region (Assumption
    `ass:emergent-op`; untouched).

## Special instructions for the gatekeeper

- **Scope limits.** Nothing here may be read as closing Problem A or
  sub-problem 1. The construction is bounded by: Darboux/Hilbert--Schmidt
  class, first order in the background gradient, Euclidean section, `b`
  smooth, `h` and `S_h` inputs, and the centre **transported** rather
  than derived. The frontier edge's success criterion is not met.
- **What must not be asserted**: (i) sub-problem 1 is solved (it is
  solved only in the Darboux class at first order); (ii) the `b_2\neq0`
  corpus record (appH L2916--2918) is refuted (it stays valid for the
  three comparisons it governs); (iii) the lifted state is the
  dynamically prepared state; (iv) the electric centre or gauge-invariant
  subalgebra on the noncommuting background is constructed; (v) any
  Problem A status/priority/completion change; (vi) that the general
  non-Darboux background is treated; (vii) **new in round 2**: that the
  constant-block `ad_1` facts or the "only `c=0`" characterisation hold
  in the dressed calculus (the commutator half is refuted, the
  half-line half is unverified); (viii) **new in round 2**: that the
  centre is derived (it is transported, and the flux identification is
  formal); (ix) **new in round 2**: that the construction reaches the
  corpus's square-integrable `A` class.
- **Re-check pointers (round 2).**
  - Snippet compliance: the five blocks in `payload_src_r2.tex` against
    `review-r1.md` "## Corrected snippet", including the two mid-line
    splice boundaries (snippets 1 and 2 continue the preceding line).
    Guard G3 checks this mechanically; re-read it independently.
  - The F1 commutator derivation in §1 (the cancellation of the
    `\partial_\beta f` terms; the `O(\epsilon)` coefficients for
    `\mu=3,4`; the identically vanishing `\mu=1` case). Check F1 verifies
    it in 4 dimensions; confirm the index conventions
    (`\theta_0^{12}=\theta_1`, `\theta_0^{34}=\theta_2`) match the corpus
    block at appH L4319/L4324.
  - The F3 hypothesis analysis in §3.1--3.2, in particular the claim that
    `C^1` with finite sup norm is **not** sufficient for the global graph
    (check F3b) and that a collar-restricted sup bound is **false**
    (check F3a). These are the load-bearing reasons for choosing "smooth".
  - The F7 Jacobian derivation in §3A and the claim that the
    constant-profile case cannot expose the error (`\nabla\zeta=0`).
  - The centre transport in §6 against appH L3001--3003 verbatim, and
    the disambiguation of the fenced object against ch06 L140--143 and
    appH L2296.
  - The F10(iv) dependency correction against `reports/ledger.md` items
    212--216 (live series) and the appH line ranges named in
    `frontier.yaml` L5841.
- **Certificate.** The probe string appears in the PDF text only if the
  paragraph types; a probe count of 0 indicates a splice or build failure,
  not a content failure. The Overfull scan must show 0 boxes above 2pt
  (right-margin discipline, directive 2026-11-26); the observed
  `total 1, > 2.0pt 0, max 0.245pt` is the pre-existing baseline box and
  is byte-identical in count to round 1.
- **Pins.** All five file pins were recomputed from live bytes in round 2
  and are unchanged from round 1; the PRE pin `f4f130e1...` still holds,
  so the anchor is live. If the tree has moved since, re-run the
  generator first: it fails closed on a PRE mismatch.
- If the optional ch06 edit is accepted later: it is a scope-statement
  change, so the gatekeeper full scan (protocol 3(c)) applies at
  integration, and it must be applied only after the sibling chain is
  resolved.