# Proposal 328-a-induced-density-symmetry-from-corpus, round 1

Round 1. Attacks frontier edge `A.route-b.induced-density-symmetry-from-corpus`
(rank 1, state untried, closure_relevance gate), minted POST-337 from
`review-r4 (327)` L111 ranked avenue 1. Task: **derive from the corpus** that the
induced density on the lifted one-particle space is a symmetric multiplication
operator in the graph basis, or report a precise bounded negative.

**No manuscript edit, no payload, no splice, no generator, no compile certificate,
no build.** No candidate bytes exist, so the right-margin scan and the
Overfull-`\hbox`-above-2pt check are **not applicable**. The disposition
(integrate vs record by slug) is the gatekeeper's; I do not presume it.
**No status, priority or completion label is changed, proposed or requested.**
Spacetime and the metric remain emergent.

---

## Result

**The symmetry clause is NOT derivable from the integrated corpus alone. This is a
precise bounded negative, not a closure and not a no-go over any theory class.**
The corpus records the induced density only as an *attribute* of the lifted
one-particle space and as a CCR-correction factor; it records **no formula** for
the density, **no basis** (the phrase "graph basis" occurs **0** times across
`chapters/*.tex`, and the word "basis" is absent from the entire Darboux-lift
region L3556-3700, though 52 times across `appH`), **no Hilbert inner product** on the lifted one-particle space,
and it does **not** identify the one-particle-space density with the cut-relabeling
Jacobian density (a *different* object, recorded with a formula at `appH`
L3657). The clause therefore does **not** move from posited to derived.

The package is nonetheless **derivation-grade on the localisation**: it derives the
*exact reduction* of the clause to two named missing links, re-derives the corpus's
own divergence identity, establishes the reality chain for the first-order density,
and shows the two density objects the edge conflates are distinct at first order.
The positive content is:

1. **Reduction lemma (multiplication-operator symmetry trichotomy).** The clause
   "the density acts as a symmetric multiplication operator in the graph basis"
   reduces *exactly* to two named links: **(L-1)** the density acts as a
   multiplication operator *in the graph basis*, and **(L-2)** the graph basis is
   *real*. In all three cases (real basis + real multiplier; real basis + complex
   multiplier; complex basis + real multiplier) the symmetry of the multiplication
   operator follows from the **commutativity/reality of pointwise multiplication**,
   *not* from the weighting of the inner product. This **repairs** the posited
   argument "a density weights the one-particle inner product so it acts as a
   symmetric multiplication operator": the weighting is *how* the density enters,
   commutativity/reality is *why* the operator is symmetric. Verified with teeth
   (**D1**–**D5**).
2. **Corpus identity re-derived.** `div(θ₀ b) = ½ θ₀ F`, `F = dA`, follows from the
   corpus's *own* definitions (`b = A − ∂G` at L3565, `F = dA` at L3657, `θ₀`
   constant at L2225), and the orbit invariance `div(θ₀ ∂λ) = 0` follows from the
   antisymmetry of `θ₀` against the Hessian of `λ`. Verified symbolically
   (**B1**–**B4**) and at a concrete 4-dimensional point (**B5**, both sides
   `−0.718124535261`); the `½` factor is shown load-bearing by a symmetric-`θ₀`
   teeth (**B2**).
3. **Reality chain.** `θ₀` real follows from `[Y,Y] = i θ₀·1` with `Y` self-adjoint
   (a commutator of self-adjoint operators is skew-adjoint); `b = A − ∂G` and
   `F = dA` are real under the Euclidean conventions. Hence the first-order
   relabelling-Jacobian density `½ θ₀ F` is **real** — *conditional on the
   Euclidean reality conventions*, which the corpus does not record as a sentence.
   Verified (**C1**–**C3**), with a complex-`θ₀` teeth (**C2**).
4. **Two-density contrast.** Under the package-325 provenance the one-particle-space
   density **(D-1)** is `1 + O(ε²)` — *trivial at first order* — while the
   cut-relabeling Jacobian density **(D-2)** is `1 ± ε·½ θ₀ F` — *non-trivial at
   first order*. So the symmetry clause about the literal one-particle-space
   density is **vacuous at the sub-lemma's order**, and the sub-lemma's `W` is
   **(D-2)**, which the corpus does **not** attach to the one-particle space.
   Verified (**E1**–**E3**); the (D-1) formula is *provenance-conditional* (325's,
   not the corpus's).

**Exact hypothesis class of the negative.** Derivability from the *recorded corpus
data only*, at HEAD `2de51a3`, within the Darboux-lift class (`appH`
L3557–3634, L3636–3700), at first order in the background gradient, Euclidean
section, smooth `b`, Gaussian order. The negative is about **corpus absence**, not
about the **truth** of the clause, not about **wider records**, and not about other
orders, signatures or classes. It is not an accepted bounded no-go over any theory
class; the frontier edge itself records "It is NOT an accepted bounded no-go, no
class bounds it" (`frontier.yaml` L5991).

---

## Target and status

**Problem:** Problem A, route (b), Missing-step **sub-problem 1**, the *symmetry
clause* of the package-327 conditional sub-lemma — whether the induced density on
the lifted one-particle space is a symmetric multiplication operator in the graph
basis. Frontier edge `A.route-b.induced-density-symmetry-from-corpus`,
`rank_post337: 1`, `state: untried`, `closure_relevance: gate`
(`frontier.yaml` L5978–6000).

**Exact current status, re-read from live bytes this round.** The Problem A ledger
entry (`appH` L15–17) reads verbatim:

```
\paragraph{Ledger label.}
Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
Completion: PROGRAMME CONDITIONAL.
```

The Missing-step paragraph (`appH` L3702) records route (a) / route (b) at
L3703–3711; sub-problem 1 (constructing the Presentation-A algebra on
nonconstant backgrounds, "with its slice, canonical momenta, state and centre")
at L3712–3714. The standing caveat at `appH` L3719–3721 holds and is honoured
verbatim: *"Neither sub-problem is part of the statement of
Assumption~\ref{ass:dictionary}, and the two do not meet the item by
themselves"* — so **even a sub-problem 1 closure would not close Problem A**.
`chapters/appH-microscopic-proofs.tex` still hashes `360180a3619eddab`
(1,820,239 B) and `chapters/ch17-agenda.tex` still hashes `d21372c7cf796f05`
(40,850 B); both re-hashed from live bytes this round (pack checks **A1**,
**A2**). The critical-path set re-derived from `ch17-agenda.tex` L720–752 is
**A, B, C, D1, E, F, G-derived, N**; Problem A is in it, and `ch17` L688–693
places A and E outside the sequence (each removes a premise several items use, so
either may be attacked at any point; a derivation of B or F that still invokes
`ass:dictionary` is DERIVED only after Problem A is).

**Original target:** the derivation of `ass:dictionary` from the matrix model, or
the re-derivation of the other chains without it (`ch17` L721–723). The symmetry
clause is a sub-component of route (b) sub-problem 1, not the target itself.

**Dependencies:** the 325 payload (`appH` L3557–3634, ingredient (iii) *Momenta*);
the 326 payload (`appH` L3636–3700, the orbit-covariance and dressed-centre
paragraph carrying the `div(θ₀ b) = ½ θ₀ F` identity at L3657); the Missing-step
record (`appH` L3702–3732); the package-327 conditional sub-lemma (recorded by
slug, `reports/ledger.md` L9988–10064); the frontier edge above.

**DERIVED or PROGRAMME-CONDITIONAL:** **PROGRAMME-CONDITIONAL.** Nothing here is
DERIVED toward the missing step. The package derives a *reduction* of the clause
and a *bounded negative*; it does not derive the clause, the state identification,
or `ass:dictionary`.

### Discrepancies flagged (not silently adopted)

1. **The frontier edge misattributes the symmetry clause as "(H1)".** The edge's
   `named_as` (`frontier.yaml` L5980) says the symmetry clause "is hypothesis
   (H1) of the 327 conditional sub-lemma, recorded at ledger L10051-10052 as
   unproved and as the corpus absence." But in package 327, **(H1) is
   `ω_prep` quasi-freeness** (`proposal-r4.md` row 13: "(H1) `ω_prep` quasi-free
   with `eps`-differentiable covariances on the lifted cut algebra — **unresolved**
   — the corpus absence; the gating hypothesis"; ledger L10050–10051: "(H1) is
   unproved and is the corpus absence"). The **symmetry clause is a *model*
   component**, not a labeled hypothesis: `proposal-r4.md` row 6 ("The lifted
   restriction map models as `P_e = M_e O_e`, `M_e = 1 + eps W` — **model**
   (modelling choice; the corpus does not write the density factor into the
   restricted covariance)") and the N1 correction (ledger L10025–10031). Deriving
   the symmetry clause would **not** close (H1); (H1) is `ω_prep`
   quasi-freeness, a different corpus absence. This package reports the clause's
   status against the **model** component it actually belongs to.
2. **The dispatch parenthetical is imprecise.** The task brief says the symmetry
   clause is "part of the (H1)–(H3) conditioning." It is part of the sub-lemma's
   *model* conditioning (row 6, N1) but is **not** one of the labeled hypotheses
   (H1)–(H3): (H1) is `ω_prep` quasi-freeness (unresolved), (H2) the shared `C_0`
   identification (input), (H3) the same cut dressing `Ξ` **and** same relabelling
   Jacobian density `W` (input; rows 13–15).
3. **The edge names (D-1) but anchors (D-2).** The edge head and first
   `requires_symbols` bullet name the one-particle-space induced density (D-1,
   `appH` L3594–3597); the second bullet and the 327 sub-lemma's `W` are the
   cut-relabeling Jacobian density (D-2, `appH` L3657–3659). The task brief
   likewise says "the induced density (the object at `appH` L3594-3597 **and**
   L3657-3659)", treating the two as one. They are **distinct at first order**
   (Result item 4). This package treats the clause under **both** readings and
   shows the distinction is load-bearing.
4. **Stale ledger ordinal line.** `reports/ledger.md` L9987 records "next proposal
   ID 327", which package 327 consumed by slug; the frontier bookkeeping records
   "next proposal ID 328" (`frontier.yaml` L142). Noted, not resolved here; the
   ledger is not edited by me.

---

## Source reading

**Digest + targeted reads.** `python scripts/make_digest.py --check` printed
`DIGEST CURRENT` at dispatch (tree-hash `5addd5b94847177f`, dirty-chapters: no,
HEAD `2de51a3`). Per standing memory a digest line is not evidence of freshness on
this permanently-dirty tree, so **every pin below was re-hashed from live bytes**
(pack checks **A1**–**A16**). **No literal full scan is claimed**, so this proposal
does not assert one; protocol 3(c) is **not triggered** — the package ships no
manuscript edit and changes no definition, assumption, scope statement or status
passage. No file was unreadable.

| file | sha256 (16) | bytes | read |
|---|---|---|---|
| `chapters/appH-microscopic-proofs.tex` | `360180a3619eddab` | 1,820,239 | full paragraphs L3556–3745; anchors L2220–2233, L2644–2655, L2895–2920, L3702–3746 |
| `chapters/ch17-agenda.tex` | `d21372c7cf796f05` | 40,850 | L681–760 (Problem A item, A/E placement, critical-path set, "finished" criterion) |
| `reports/ledger.md` | (read for record) | — | 327 record L9988–10064, esp. L10020–10064; L9741/L9744–9757 (closure audit, route-(a) decision) |
| `reports/graph/frontier.yaml` | (read for edge) | — | edge entry L5978–6001 + bookkeeping L19/L142–170 |
| `proposals/327-.../proposal-r4.md` | — | — | read in full |
| `proposals/327-.../review-r4.md` | — | — | read in full (prior round) |

Read at the relied-upon ranges only, as listed. Every number quoted below is
either machine-pinned by a script in this folder (**A1**–**A15**, **B**,**C**,**D**,**E**)
or was pinned by package 327 and re-checked against the live bytes here.

---

## Research and reasoning

### 1. The two density objects, and why the conflation matters

The corpus uses the phrase "induced density" at exactly three lines in the
Darboux-lift region (pack check **A7**: `appH` L3595, L3597, L3664). Two *distinct*
objects sit behind the phrase:

**(D-1) the induced density of the graph-restricted one-particle space.** Recorded
at `appH` L3594–3597, verbatim:

> "the lifted canonical commutators equal the constant-block ones on the
> graph-evaluated data up to that tilt and the induced density, and the one-particle
> space of the lifted algebra is the graph restriction of the constant-block
> one-particle space with the induced density."

and again at L3663–3664 ("the one-particle data of the lifted algebra (graph
restriction with the induced density, the symplectic form transported by the Weyl
isometry)..."). **The corpus records NO formula for (D-1)** — no expression, no
basis, no inner product in which it lives.

**(D-2) the first-order Jacobian density of the cut relabelling.** Recorded at
`appH` L3653–3659, verbatim:

> "the Jacobian density of the relabelling at first order is orbit-invariant,
> \(\operatorname{div}(\theta_0\partial\lambda)=0\) by antisymmetry of
> \(\theta_0\) against the Hessian of \(\lambda\), and canonical:
> \[\operatorname{div}(\theta_0 b)=\tfrac12\,\theta_0 F,\qquad F=dA,\]
> so the first-order Jacobian of the relabelling is determined by the background
> curvature alone."

This object **has** a formula, is non-trivial at first order, is real (Result
item 3), and is orbit-invariant. The cut it comes from is the relabelling
`R_ε = {y : y + ε θ₀ b(y) ∈ R}` at `appH` L3586.

**The sub-lemma's `W` is (D-2).** Package 327's (H3) is "same cut dressing `Ξ`
**and** same relabelling Jacobian density `W`" (`proposal-r4.md` row 15), and its
N1 correction calls `W` "the symmetric induced density of the graph restriction"
while anchoring it at *both* L3596–3597 and L3657–3659 (row 10). So 327 *also*
sits on the (D-1)/(D-2) boundary. The corpus does **not** record that (D-1) and
(D-2) are the same object, nor a formula for (D-1), nor that (D-2) is attached to
the one-particle space. This is the structural reason the clause is not derivable:
the edge's subject (D-1) is unrecorded, and the sub-lemma's `W` (D-2) is recorded
but not as one-particle-space data.

### 2. The corpus divergence identity, re-derived from the corpus's own definitions

**Claim (established; re-derived, not imported).** With `θ₀` constant and
antisymmetric (`appH` L2225: "θ₀ constant and nondegenerate"; the Darboux relation
`[Y^μ,Y^ν] = i θ₀^{μν}` with `Y` self-adjoint forces `θ₀` real and antisymmetric,
Result item 3), `b = A − ∂G` (L3565), `F = dA` (L3657, L2649):

```
  div(θ₀ b)
    = θ₀^{αβ} ∂_α b_β
    = θ₀^{αβ} ∂_α (A_β − ∂_β G)              (b = A − ∂G)
    = θ₀^{αβ} ∂_α A_β − θ₀^{αβ} ∂_α ∂_β G
    = θ₀^{αβ} ∂_α A_β                          (∂_α∂_β G symmetric; θ₀ antisymmetric)
    = θ₀^{αβ} · ½ (∂_α A_β − ∂_β A_α)          (antisymmetrise; θ₀ antisymmetric)
    = ½ θ₀^{αβ} F_{αβ},   F = dA = ∂A − ∂A.    (F_{αβ} = ∂_α A_β − ∂_β A_α)
```

The `½` factor and the vanishing of the `G` term both require `θ₀` antisymmetric;
the pack's teeth **B2** (symmetric `θ₀`) shows the residual is then `y₁ ≠ 0`, so
the antisymmetry is load-bearing. The orbit invariance `div(θ₀ ∂λ) = 0`
(**B3**) is the same antisymmetry against the Hessian of `λ`. The first-order
coefficient of `det(I + ε Dζ)`, `ζ = θ₀ b`, is `div(θ₀ b) = ½ θ₀ F` (**B4**), and
the concrete 4-dimensional point check (**B5**) gives both sides `−0.718124535261`
at `pt = (3/10, −2/10, 5/10, 1/10)` with a rational antisymmetric `θ₀` and smooth
`A, G`. **Sign convention:** the forward map `det(D T_ε)` gives `+½ θ₀ F`; the
pullback density `det(D T_ε)^{-1}` (which 325's F7 uses) gives `−½ θ₀ F`. The
magnitude and the curvature-determination are convention-independent.

This identity is *already in the corpus* (L3657); re-deriving it from the corpus's
own definitions confirms it is internally consistent and pins exactly which
properties (`θ₀` constant + antisymmetric, `b = A − ∂G`, `F = dA`) it rests on. It
is **not** new mathematics and derives no missing step.

### 3. The reality chain for the first-order density

**Claim (conditional; convention-level step flagged).** The first-order density
`½ θ₀ F` of (D-2) is **real**:

- `θ₀` **real**: `[Y^μ, Y^ν] = i θ₀^{μν}` (`appH` L2225) with `Y^μ` self-adjoint.
  A commutator of self-adjoint operators is skew-adjoint (**C1**), so `i θ₀^{μν}·1`
  is skew-adjoint, which forces `θ₀^{μν}` **real** (**C2**; the teeth `θ₀ = 2+3i`
  fires with residual `6.0`).
- `b = A − ∂G` **real** and `F = dA` **real** under the Euclidean conventions:
  `X^μ = x^μ + ε θ₀^{μα} A_α` with `A` square-integrable and `G` self-adjoint
  (`appH` L2649), so `A`, `∂G`, `b`, `F` are real-valued data.
- Hence `½ θ₀ F` is real (**C3**: `½ θ₀ F = 0.91`, imag `0`).

**The convention-level step, flagged not hidden.** The inference "the symbol of a
self-adjoint operator is real" (Weyl calculus, Euclidean section) is *not* a
recorded sentence in the corpus; it is a standard convention-level inference. I
classify it **conditional**, not established-as-recorded. The reality of (D-2)
therefore rests on the Euclidean reality conventions, which the corpus uses but
does not state as a hypothesis. This is one reason the negative is scoped to the
Euclidean section.

### 4. The reduction lemma: the clause reduces exactly to (L-1) + (L-2)

**Claim (established as pure mathematics; application conditional).** Let `ρ` be
the density and `M_ρ` the operator it is supposed to define. The symmetry of
`M_ρ` (transpose symmetry `W = W^T`, which the 327 model needs because it writes
the first-order term as `W^T C_0 + C_0 W`) depends on the basis and the pairing,
according to a trichotomy verified in **D1**–**D5**:

| case | basis | multiplier | pairing | result |
|---|---|---|---|---|
| **D1** | real (orthonormal sine modes) | real `ρ` | bilinear | `W` **real symmetric** |
| **D2** | real | complex `ρ` | bilinear | `W` complex **symmetric** but **not real** |
| **D3** | complex (phase-rotated) | real `ρ` | sesquilinear | `W` **Hermitian** but **NOT transpose-symmetric** |

The mechanism in every case is the **commutativity of pointwise multiplication**
(`ρ u v = u ρ v`), which makes `M_ρ` symmetric in a real basis; reality of `W`
(hence a real covariance factor `C_0 = I + εW`) needs `ρ` real; and in a complex
basis with sesquilinear pairing `M_ρ` is only Hermitian, so the *transpose*
symmetry the 327 model uses **fails** (**D3**: Hermitian residual `6.2e-17`,
transpose-asymmetry `4.900e-01`). **D4** connects to the 327 term: symmetric `W`
gives `W^T C_0 + C_0 W = {W, C_0}` (residual `8.9e-16`), while a
Hermitian-not-symmetric `W` gives a different, non-real expression (residual
`9.800e-01`, imag `7.933e-01`). **D5** isolates the mechanism: `M_ρ` is symmetric
for both the unweighted and the `ρ`-weighted real inner product (residual `0`), so
the weighting is *how* `ρ` enters, **not why** the operator is symmetric.

**Consequence (the reduction).** The clause "the density is a symmetric
multiplication operator in the graph basis" holds **iff**:

- **(L-1)** `ρ` acts as a *multiplication operator* **in the graph basis** — i.e.
  `M_ρ` is diagonal in that basis, hence symmetric; and
- **(L-2)** the graph basis is *real* — so transpose symmetry is the relevant
  symmetry and `W` is real for real `ρ`.

The corpus supplies **neither**:

- **(L-1) is absent.** The corpus's nearest record is the *condensed* CCR sentence
  at L3593–3595 ("the lifted canonical commutators equal the constant-block ones
  on the graph-evaluated data up to that tilt and the induced density"), which is
  a statement about *graph-evaluated data*, **not an operator identity** that the
  density acts as multiplication in a named basis. No such operator identity is
  recorded.
- **(L-2) is absent.** "graph basis" occurs **0** times in `chapters/*.tex`
  (**A6**), and the word "basis" occurs **0** times anywhere in the Darboux-lift
  region L3556-3700, though **52** times across `appH` (eigenbases, function-space
  bases) - the lift construction records no basis under any name (**A16**). The
  corpus CCR data *is* real (`Ξ` real antisymmetric, L2902; `O_ε`
  real orthogonal, L2905), which *supports* a real basis but does **not record**
  one. There is no constructed, named, orthonormal real basis on the lifted
  one-particle space in the corpus.

Because (L-1) and (L-2) are *exactly* what the symmetry clause is supposed to
replace (the clause is the assertion that (L-1)+(L-2) hold), the clause cannot be
derived from the corpus alone: it would require assuming itself. This is the
bounded negative. It is a **corpus-absence** claim, not a theorem that the clause
is false — the clause may well be true; the corpus simply does not record the data
to derive it.

### 5. The two densities differ at first order, so the clause is vacuous on (D-1)

**Claim (provenance-conditional for (D-1); established for (D-2)).** Under the
package-325 provenance (the non-integrated derivation behind the corpus payload),
the one-particle-space density is the graph volume density
`w = sqrt(1 + |∇h|²)`, and for the slice graph of first-order height `−ε(θ₀ b)₂`
this is `w = sqrt(1 + ε² |∇η|²) = 1 + (ε²/2)|∇η|² + O(ε⁴)`, so
`dw/dε|₀ = 0` (**E1**): **(D-1) is trivial at first order**. By contrast the
relabeling Jacobian density has first-order coefficient `½ θ₀ F ≠ 0` (**E2**,
concrete value `91/100`), so **(D-2) is non-trivial at first order** (**E3**,
contrast `0` vs `91/100`).

Two consequences, both scoped:

- The symmetry clause about the *literal* one-particle-space density **(D-1)** is
  **vacuous at the sub-lemma's order**: a density equal to `1 + O(ε²)` contributes
  nothing at first order, so "symmetric at first order" is automatic and carries
  no information. (This is *provenance-conditional*: the formula `w = sqrt(1+|∇h|²)`
  is 325's, **not** the corpus's — the corpus records no formula for (D-1), which
  is precisely the (L-1) absence.)
- The sub-lemma's `W` is **(D-2)**, the cut-relabeling Jacobian, which *is*
  non-trivial and *is* recorded (with formula), but which the corpus does **not**
  attach to the one-particle space. So the clause as literally stated (about the
  one-particle-space density) and the clause the sub-lemma needs (about `W` = (D-2))
  are **different statements**, and the corpus records data for only the second,
  without the basis/multiplication link (L-1) that would make it a
  one-particle-space multiplication operator.

This is why the package treats the clause under **both** readings (Decision D1):
under (D-1) the clause is vacuous-at-order and unrecorded; under (D-2) the density
is recorded but the multiplication/basis link is absent. Neither reading yields a
derivation.

### 6. Comparison with the original target

The original target is the derivation of `ass:dictionary`, or the re-derivation of
the other chains without it. This package derives **neither**. It:

- localises the symmetry clause's gap to two named links (L-1, L-2) that the next
  package can attack;
- re-derives the corpus's divergence identity and reality chain, confirming the
  corpus is internally consistent on the (D-2) density;
- repairs the posited justification (symmetry from commutativity/reality, not from
  weighting);
- exposes the (D-1)/(D-2) conflation as load-bearing.

It is **diagnostic**: derivation-grade data for *where* the missing step sits, not
a derivation *of* the missing step. The named missing step (`dC^prep/dε|₀`, or
equivalently the state identification) is unchanged and remains open.

---

## Claim classification

| # | Statement | Class |
|---|---|---|
| 1 | The corpus records the induced density only as an attribute of the lifted one-particle space (L3594–3597, L3663–3664) and as a CCR-correction factor (L3593–3595), with **no formula** | **established** (corpus fact; **A3**, **A4**, **A7**) |
| 2 | "graph basis" occurs **0** times in `chapters/*.tex`; "basis" occurs **0** times in the Darboux-lift region L3556-3700 (52 across `appH`) | **established** (**A6**, **A16**) |
| 3 | The corpus records no Hilbert inner product on the lifted one-particle space, and does not identify (D-1) with (D-2) | **established** (corpus absence; **A7** + full read of L3556–3700) |
| 4 | `div(θ₀ b) = ½ θ₀ F`, `F = dA`, from `b = A−∂G` (L3565), `F = dA` (L3657), `θ₀` constant (L2225) | **established** (re-derived; **B1**–**B5**; `½` needs `θ₀` antisymmetric, teeth **B2**) |
| 5 | Orbit invariance `div(θ₀ ∂λ) = 0` | **established** (re-derived; **B3**; corpus L3653–3655) |
| 6 | `θ₀` real follows from `[Y,Y] = iθ₀·1`, `Y` self-adjoint | **established** (**C1**–**C2**; teeth **C2**) |
| 7 | `b = A−∂G`, `F = dA` real under Euclidean conventions; hence `½ θ₀ F` real | **conditional** (convention-level; **C3**; the "symbol of self-adjoint is real" step is not a recorded sentence) |
| 8 | Trichotomy: symmetry of `M_ρ` follows from commutativity/reality, not weighting; transpose symmetry needs a real basis; a real covariance factor needs real `ρ` | **established** (pure mathematics; **D1**–**D5**) |
| 9 | (L-1) the density acts as a multiplication operator in the graph basis | **unresolved** (corpus's nearest record is the condensed CCR sentence L3593–3595, not an operator identity) |
| 10 | (L-2) the graph basis is real / recorded | **unresolved** ("graph basis" = 0; corpus CCR data real L2902/L2905 supports but does not record a basis) |
| 11 | Under 325 provenance, (D-1) `= 1 + O(ε²)` is trivial at first order | **input** (325's provenance, not the corpus; **E1**) |
| 12 | (D-2) `= 1 ± ε·½θ₀ F` is non-trivial at first order | **established** (re-derived; **E2**; formula recorded at L3657) |
| 13 | The symmetry clause is **not derivable from the corpus alone** | **established** (the bounded negative; from 1–4, 9–10) |
| 14 | The symmetry clause is derivable from corpus + (L-1) + (L-2) | **conditional** (from 8, 9, 10) |
| 15 | The symmetry clause is a **model** component (327 row 6, N1), **not** (H1) | **established** (327 `proposal-r4.md` rows 6, 13; ledger L10050–10052) |
| 16 | The frontier edge `named_as` misattributes the clause as "(H1)" | **established** (`frontier.yaml` L5980 vs 327 row 13) |
| 17 | Problem A remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL | **established** (`appH` L16–17; no label change) |
| 18 | Even sub-problem 1 closure does not close Problem A | **established** (standing caveat `appH` L3719–3721) |
| 19 | The missing step `dC^prep/dε\|₀` remains uncomputed | **established** (327 row 17; ledger L10048) |

No claim is strengthened beyond its evidence. Rows 9–10 are the **unresolved**
links; rows 1–8, 12–19 are established or explicitly conditional; row 11 is an
input (325's provenance), flagged as such.

---

## Proposed changes

### No manuscript edit. No payload. Disposition is the gatekeeper's.

`chapters/`, `bib/`, `figs/`, `code/`, `agents/`, `.claude/`, build files,
`reports/` and `MILESTONE.md` are **untouched**. No payload source, no generator,
no `payload_kit` splice, no PRE/INS/POST accounting, no out-of-repo compile
certificate, and no build: **no candidate bytes exist**, so the right-margin scan
and the Overfull-`\hbox`-above-2pt check are **not applicable** this round.
`scripts/citecheck.py` is not applicable (no `\cite`, `bib/` unmodified).
`scripts/label_index.py` is not applicable (no label added).

I do **not** presume a disposition. The package delivers a bounded negative plus a
diagnostic localisation; whether that is recorded by slug, or whether any part
(e.g. the trichotomy lemma, or the (D-1)/(D-2) distinction) is worth a future
manuscript passage, is the gatekeeper's call. **No DRAFT LaTeX is shipped**, so
there is no text to anchor, splice or compile. If a later round integrates, the
full out-of-repo compile certificate is a precondition and the integrator must
re-verify any anchor against the **working tree**, not `HEAD`.

**No stale passage elsewhere is identified for replacement.** The package
contradicts no integrated statement: the corpus's `div(θ₀ b) = ½ θ₀ F` (L3657) is
*confirmed*, not corrected; the (H1) misattribution lives in the advisory frontier
edge and in the dispatch, not in manuscript text. **No `PRIOR-CLAIM-ERROR` arises.**

---

## Verification scripts

All under `proposals/328-a-induced-density-symmetry-from-corpus/`. Deterministic,
no RNG, run as `python -I -B` (isolated mode, no bytecode), exit nonzero on any
failure.

### `verify_328_r1.py` — 34 checks, 0 failures; self-test 5 perturbations, 0 dead controls

| Part | Checks | Content |
|---|---|---|
| **A** (16) | A1–A16 | Corpus pins and anchors: file hashes/sizes vs the 327 pins (**A1**, **A2**); the induced-density anchors L3596/L3597 (**A3**, **A4**); the `div` identity L3657 (**A5**); "graph basis" count `== 0` in `chapters/*.tex` (**A6**); "induced density" in L3556–3700 at `[3595, 3597, 3664]` (**A7**); `b = A−∂G` L3565 (**A8**); Darboux-tuple def L2225 (**A9**); tuple-data L2649 (**A10**); standing caveat L3720 (**A11**); Problem A status label line 16 present (**A12**); real CCR data L2902/L2905 (**A13**); frontier edge present + rank 1 + untried (**A14**); ledger 327 heading count `== 1` (**A15**); "basis" = 0 in the Darboux-lift region L3556-3700 vs 52 across `appH` (**A16**) |
| **B** (5) | B1–B5 | The divergence identity: 2D symbolic `div(θ₀ b) − ½ θ₀ F = 0` (**B1**); symmetric-`θ₀` teeth, residual `y₁ ≠ 0` (**B2**); orbit invariance `div(θ₀ ∂λ) = 0` (**B3**); first-order coefficient of `det(I+εDζ)` `= ½ θ₀ F` (**B4**); 4D antisymmetry (**B5a**) and point check both sides `−0.718124535261` (**B5**) |
| **C** (3) | C1–C3 | The reality chain: commutator of self-adjoint is skew-adjoint (**C1**); `i θ₀·1` skew-adjoint `⟺ θ₀` real, teeth `θ₀ = 2+3i` fires at `6.0` (**C2**); `½ θ₀ F = 0.91` real, reality of `b` recorded (**C3**) |
| **D** (6) | D0–D5 | The multiplication-operator symmetry trichotomy: real-basis orthonormality (**D0**); real basis + real `ρ` ⟹ `W` real symmetric (**D1**); real basis + complex `ρ` ⟹ symmetric but not real (imag `1.524e-01`) (**D2**); complex basis + real `ρ` sesquilinear ⟹ Hermitian (resid `6.2e-17`) but not transpose-symmetric (asym `4.900e-01`) (**D3**); connection to `W^T C_0 + C_0 W` (**D4**); symmetry mechanism is commutativity, not weighting (**D5**) |
| **E** (3) | E1–E3 | The two densities: (D-1) `w = sqrt(1+ε²\|∇η\|²)`, `dw/dε\|₀ = 0`, `= 1 + (ε²/2)\|∇η\|² + O(ε⁴)` (provenance-conditional) (**E1**); (D-2) relabelling Jacobian first-order coefficient `= 91/100 = ½ θ₀ F` (**E2**); contrast `0` vs `91/100` (**E3**) |

### `patch_verify_328_r1.py` — one-shot build step, already applied

Applies three **harness** fixes (not mathematics) to `verify_328_r1.py`, each
asserted to occur exactly once before replacing: **A12** (the status-label sentence
is shared by Problems A, E, N at lines 16/8437/10642, so the check asserts
*membership* of line 16, not uniqueness); **A14** (slice the whole frontier edge
entry up to the next `  - id:` so the long `named_as` string does not push
`state: untried` out of a 400-char window); **E2** (use exact rationals `7/10,
13/10` so the first-order coefficient difference is exactly `0`, not a `~1e-16`
float residual). Re-running **aborts by design** (exit 1, "pattern occurs 0 times"),
like 327's `patch_r4_text.py`. The three fixes are harness artifacts; every
mathematical check (B, C, D, E) was already green before the patch.

### `patch_add_a16_328_r1.py` — one-shot build step, already applied

Inserts corpus pin **A16** after A15: the word "basis" is absent from the entire
Darboux-lift region L3556-3700 (0 occurrences) though it occurs **52** times across
`appH` (eigenbases, function-space bases), pinning the (L-2) absence - the lift
construction records no basis under any name. Asserted to occur exactly once before
inserting; re-running aborts by design (exit 1). This raises the check count from 33
to 34; it adds no perturbation (the self-test stays at 5 perturbations, 0 dead).

### Reproduction pack

```
cd C:/Users/redgi/Projects/namcg-lab@gpu
P=proposals/328-a-induced-density-symmetry-from-corpus
python -I -B $P/verify_328_r1.py
python -I -B $P/verify_328_r1.py --selftest
```

Expected invariant outputs (exit code 0 in both cases):

| Command | Expected |
|---|---|
| `verify_328_r1.py` | last line `--- summary: 34 checks, 0 failures ---`; `PASS  A1   \| appH 360180a3619eddab / 1820239 B`; `PASS  A6   \| 'graph basis' occurrences in chapters/*.tex = 0 (expect 0)`; `PASS  A16  \| 'basis' in Darboux-lift region L3556-3700 = 0 (expect 0); in appH overall = 52`; `PASS  B5   \| 4D point check: div(theta_0 b) = -0.718124535261 vs (1/2) theta_0 F = -0.718124535261 (residual 0)`; `PASS  D3   \| complex basis + real rho: W Hermitian (resid 6.2e-17) but NOT symmetric (asym 4.900e-01)`; `PASS  E2   \| relabeling Jacobian: ... = 91/100 = (1/2) theta_0 F = 91/100` |
| `verify_328_r1.py --selftest` | baseline `--- summary: 34 checks, 0 failures ---`; five `FIRED` lines (`S1 B1 factor-1/2 dropped`, `S2 B3 variable theta_0`, `S3 D3 real basis (clause breaks)`, `S4 E2 F=0 (coefficient should vanish)`, `S5 A6 counterfeit presence`); last line `--- selftest summary: 5 perturbations, 0 dead controls ---` |

The five self-test perturbations are the positive controls: each injects a specific
defect (drop the `½`; make `θ₀` variable; break the real-basis clause; set `F = 0`;
plant a counterfeit "graph basis" occurrence) and asserts the named check **fails**.
All five fire; **0 dead controls**.

### File pins for this round

| file | bytes | sha256 (16) | note |
|---|---|---|---|
| `verify_328_r1.py` | 26,021 | `d80a93f075270ab5` | 34 checks; after the three harness fixes + A16 |
| `patch_verify_328_r1.py` | 2,672 | `8a3eb5caab58087d` | one-shot build step, already applied |
| `patch_add_a16_328_r1.py` | 1,868 | `69073ccfd0411f43` | one-shot build step, already applied |
| `patch_proposal_a16_328_r1.py` | 6,425 | `95bc55bf90b7ae54` | one-shot build step for this proposal's A16 propagation, already applied |
| `output_verify_328_r1.txt` | 3,474 | `419128a47d7e33e7` | captured baseline output |
| `output_selftest_328_r1.txt` | 3,720 | `7cd7b243801bb45e` | captured self-test output |

**Tool output is a check, not a proof.** The reasoning for every identity is in
"Research and reasoning" §2–§5; the scripts confirm the algebra on the stated
models and on generic symbolic / concrete-point instances.

---

## Decisions Taken

**D1 — Treat the clause under BOTH density readings (D-1) and (D-2).** The frontier
edge and the dispatch conflate the one-particle-space induced density (D-1,
`appH` L3594–3597) with the cut-relabeling Jacobian density (D-2, `appH`
L3657–3659). Rather than pick one, the package shows they are distinct at first
order (Result item 4) and reports the clause's status under each: under (D-1) the
clause is vacuous-at-order and unrecorded; under (D-2) the density is recorded but
the multiplication/basis link (L-1) is absent. *Rejected:* treating the clause as
being about (D-2) only (would hide that the edge's named subject is (D-1), and
that 327's `W` is (D-2)); treating it as being about (D-1) only (would miss that
the sub-lemma needs (D-2)). *Favours the derivation:* it localises the gap exactly,
so the next package knows which object to supply data for.

**D2 — Report a bounded negative, with the positive localisation, not a derivation
attempt forced.** The corpus genuinely lacks (L-1) and (L-2). Forcing a "derivation"
would require assuming the clause (circular) or importing an unrecorded basis/inner
product (invention). The package instead derives the *exact reduction* of the
clause to (L-1)+(L-2) and the supporting identities, which is derivation-grade data
for *where* the missing step sits. *Rejected:* positing a graph basis and calling
it derived (invention); claiming the clause is false (it is a corpus-absence claim,
not a refutation). Per the 2026-11-20 directive the bounded negative is **not** the
preferred target when a positive-aimed avenue is open; here the dispatch explicitly
authorised the bounded negative ("If the corpus genuinely lacks the data... report a
precise bounded negative"), and the package still ships the positive localisation.

**D3 — Flag the (H1) misattribution; do not adopt it.** The frontier edge calls the
symmetry clause "(H1) of the 327 sub-lemma". Per 327 `proposal-r4.md` rows 6/13 and
ledger L10050–10052, (H1) is `ω_prep` quasi-freeness; the symmetry clause is a
*model* component. The package reports the clause's status against the model
component it belongs to, and flags the misattribution so the gatekeeper/integrator
do not propagate it (deriving the clause would not close (H1)). *Rejected:*
silently adopting the edge's "(H1)" label (would misdirect: it would suggest
deriving the clause closes the `ω_prep` gap, which it does not). This is a
documentation discrepancy in an advisory record, not an author decision.

**D4 — No label change, no author decision requested.** No status, priority or
completion label is touched, proposed or requested. No structural change to the
NAMCG core; no scope change making a critical-path dependency optional. Spacetime
and the metric remain emergent.

**D5 — The (D-1) triviality and the reality of (D-2) are classified with their
conditionality visible, not promoted.** (D-1)'s `1 + O(ε²)` formula is 325's
provenance, **not** the corpus's (row 11: **input**); the reality of (D-2) rests on
the Euclidean reality conventions, which the corpus uses but does not record as a
sentence (row 7: **conditional**). Neither is promoted to "established from the
corpus". *Rejected:* stating (D-1)'s triviality as a corpus fact (it is not);
stating (D-2)'s reality as unconditional (it is convention-level).

---

## Milestone assessment

**None. Routine.** Fresh assessment against the `MILESTONE.md` triggers:

- **Trigger 1** (a remaining step derived) — does **not** fire. The named missing
  step (`dC^prep/dε|₀`, the state identification) is neither constructed nor
  computed. The package derives a *reduction* of the symmetry clause and a
  *bounded negative*; it does not derive the clause or any missing step. The
  divergence identity re-derived in §2 is **already in the corpus** (L3657), so it
  is a consistency confirmation, not a new derivation of a remaining step.
- **Trigger 2** (a new no-go ruling out a class) — does **not** fire. The bounded
  negative is a **corpus-absence** claim scoped to HEAD `2de51a3` and the
  Darboux-lift class; it does **not** rule out a class of theories, backgrounds or
  models, and the frontier edge itself records "It is NOT an accepted bounded
  no-go, no class bounds it" (`frontier.yaml` L5991). It is not a theorem-level
  no-go.
- **Trigger 3** (a merged or accepted claim shown wrong) — does **not** fire. No
  integrated claim is contradicted; the corpus's `div` identity is confirmed. The
  (H1) misattribution is in an **advisory** record (the frontier edge, pathfinder-
  minted) and the dispatch, not in accepted manuscript text. **No
  `PRIOR-CLAIM-ERROR`.**
- **Trigger 4** (status / priority / completion change) — does **not** fire. None
  proposed or made.
- **Trigger 5** (structural change to the NAMCG core; scope change making a
  critical-path dependency optional) — does **not** fire. Spacetime and the metric
  remain emergent; nothing here makes them fundamental, and no dependency is made
  optional.

This is the listed non-milestone class: a bounded negative plus a diagnostic
localisation. The trichotomy lemma (Result item 1) is a genuine derived *sub-result*
(it proves the clause reduces exactly to (L-1)+(L-2) and repairs the posited
argument), but it does not derive the missing step. Per the 2026-10-14 directive
this is **not** a `BREAKTHROUGH`, and none is flagged. The gatekeeper decides.

---

## Status-label recommendation

**None.** The critical-path set re-derived from `ch17-agenda.tex` L720–752 is
**A, B, C, D1, E, F, G-derived, N**, with H, I and J optional within their stated
scopes; the problem-ledger appendix records the same set with the matrix-derived
priority. This package touches no label.

Affected labels, if any were to be considered: **none**. Problem A stays
`Status: OPEN`, `Priority: CRITICAL PATH for the matrix-derived label`,
`Completion: PROGRAMME CONDITIONAL`. Sub-problem 1's symmetry clause and STATE
clause stay open. No label edit is made in any file and none is requested.

The pre-existing `D1`/`G-derived` versus `D`/`G` naming discrepancy between
CLAUDE.md rule 1 / Chapter 17 and the problem-ledger appendix is flagged, not
resolved, and is already author-carried (ledger ordinal 233).

---

## Author decision needed

**None.** No `RESEARCHER-DECISION` or `AUTHOR-DECISION` flag is open. No structural
change to the NAMCG core is proposed. No scope change making a critical-path
dependency optional is proposed.

The (H1) misattribution (Discrepancy 1) and the (D-1)/(D-2) conflation
(Discrepancy 3) are **documentation discrepancies in advisory records** (the
frontier edge, pathfinder-minted; and the dispatch), not manuscript text and not
author decisions. They are flagged in "Target and status" and in "Special
instructions for the gatekeeper" so they are not propagated; resolving them does
not require an author decision. The author-carried open questions at ledger ordinal
233 (protocol 3(a) literal full scan; the chunked-scan-agent mechanism; the
`D1`/`G-derived` naming; the reversed-direction route note; the `ch06` L169 record)
are **unchanged** by this round and are not mine to resolve.

---

## Remaining open step

Exactly one object, unchanged from package 327:

> **Compute `dC^prep/dε|₀`**, or equivalently construct `ω_prep` on the nonconstant
> background within the Darboux-lift class, so that the matching condition
> `-Q_0 (δD_X + δg) Q_0|_{lifted} = dC^state,prep/dε|₀` can be evaluated rather
> than stated.

To close the **symmetry clause** specifically (the object of this edge), one must
supply **one** of:

- **(L-1)** a corpus or derived statement that the induced density acts as a
  *multiplication operator* in the graph basis — an operator identity, not the
  condensed CCR sentence at L3593–3595;
- **(L-2)** a *constructed real graph basis* on the lifted one-particle space, from
  the commuting spectral data (the slice/cut/tuple are functions of the one
  commuting tuple `J^Y`, `appH` L3573–3576), with recorded reality and
  orthonormality;
- a derived **formula for (D-1)** and/or its **identification with (D-2)**, which
  the corpus does not record (Result item 4, §1).

Supporting steps that remain open behind it: **(H1)** `ω_prep` quasi-freeness
(unproved; the corpus absence); the **dimension** of the lifted one-particle space
(327 avenue 2; not derivation-grade); the **shareability** of the density between
the two sides (327 avenue 3; a property of the lifted state, not of matrix algebra);
the **gauge-term identification** at `appH` L2577–2597 (327 avenue 4; an input).

### Ranked avenues (derivation-first, 2026-11-20 directive)

Avenues whose exploration could yield **positive derivation-grade data** for a
named missing step rank first. Avenues whose only plausible outcome is the same
bounded negative in a further named class go on the record at the bottom and are
**not** proposed as the next package while anything positive-aimed is open.

1. **Derive the density factor in the restricted lifted covariance.** This is the
   object 327 row 6 records absent ("the corpus does not write the density factor
   into the restricted covariance") and the object the model `P_e = M_e O_e`
   supplies by hand. A derivation of the factor — and of its symmetry — would
   convert the model component into derived data and is the most
   positive-aimed route. *It is the same target as this edge, attacked from the
   covariance side rather than the operator side.*
2. **Construct the graph basis from the commuting spectral data** (`appH`
   L3573–3576: the cut, slice coordinate and slice tuple are functions of the one
   commuting tuple `J^Y`, whose spectral projections commute), with recorded
   reality and orthonormality. This supplies **(L-2)** directly, and with it the
   transpose symmetry the 327 model needs. Positive-aimed: a construction, not a
   negative.
3. **Derive the formula for (D-1) and/or its relation to (D-2).** The corpus
   records no formula for the one-particle-space density. Deriving it (or proving
   it equals the relabelling Jacobian (D-2), or proving the distinction is
   immaterial at the sub-lemma's order) would resolve the conflation and either
   supply the missing data or show the clause is vacuous-at-order. Positive-aimed.
4. **Record the Darboux-class reality conventions.** Making the Euclidean reality
   conventions (Result item 3, row 7) a recorded corpus fact rather than a
   convention-level inference would promote the reality of (D-2) from conditional
   to established. Lower impact (a documentation step), but positive-aimed and
   cheap.

**On the record, NOT proposed as the next package** (only plausible outcome is the
same bounded negative in a wider class, or invention):

- Extending the bounded negative to wider classes (other orders, signatures,
  non-Darboux backgrounds, general non-quadratic states). The negative is already
  scoped; widening it adds no derivation-grade data for the missing step.
- **Positing** a graph basis (or an inner product, or a density formula) and
  calling the result a derivation. This is invention, not derivation, and would
  violate the "do not posit the symmetry" constraint.

---

## Special instructions for the gatekeeper

**Scope limits — all of these travel with the result.** First order in the
background gradient; Darboux / Hilbert–Schmidt class; `b` smooth; **Euclidean
section**; **Gaussian order**; and derivability from the **recorded corpus data
only** at HEAD `2de51a3`. The result says nothing about the Lorentzian form,
general non-Darboux backgrounds, orders beyond the first, the electric centre or
the gauge-invariant subalgebra, the square-integrable `A` class, or the truth of
the clause outside the corpus.

**What must NOT be asserted.**

- That the symmetry clause is **derived**. It is **not**. The clause does **not**
  move from posited to derived. The bounded negative stands.
- That Problem A, sub-problem 1, or the STATE clause is closed or advanced.
- That the symmetry clause is **"(H1) of the 327 sub-lemma"**. It is **not**;
  (H1) is `ω_prep` quasi-freeness (327 row 13; ledger L10050–10051). The symmetry
  clause is a **model** component (327 row 6, N1). Deriving it would **not** close
  (H1). Do not propagate the frontier edge's misattribution.
- That (D-1)'s triviality (`1 + O(ε²)`) is a **corpus** fact. It is
  **provenance-conditional** (325's formula, not the corpus's; row 11: input).
- That the reality of (D-2) is a **corpus** fact. It is **convention-conditional**
  (Euclidean reality conventions; the "symbol of a self-adjoint is real" step is
  not a recorded sentence; row 7: conditional).
- That the bounded negative **rules out a class** of theories or models. It is a
  corpus-absence claim scoped to HEAD `2de51a3`; it is not a theorem-level no-go
  (`frontier.yaml` L5991 records no accepted bounded no-go).
- That the trichotomy lemma (Result item 1) **derives the missing step**. It
  localises the clause to (L-1)+(L-2); it does not supply either link.
- That `ω_prep` is constructed, or that `ω_lift = ω_prep`. Neither is established.
- That the (D-1)/(D-2) distinction is *resolved*. It is **exposed** as
  load-bearing; the corpus does not identify the two, and this package does not
  prove they are distinct as operators — only that their first-order behaviour
  differs under the 325 provenance.

**What to re-check.**

1. **The trichotomy lemma (D1–D5) independently**, not from the pack: that the
   symmetry of the multiplication operator follows from commutativity/reality of
   pointwise multiplication; that the three cases (real/real, real/complex,
   complex/real) are the relevant ones and are correctly classified; that transpose
   symmetry needs a real basis and a real covariance factor needs real `ρ`; and
   that the posited "weighting ⟹ symmetric" argument is indeed repaired (D5).
2. **The corpus divergence identity (B1–B5)**, that `div(θ₀ b) = ½ θ₀ F` follows
   from the corpus's own definitions (`b = A − ∂G`, `F = dA`, `θ₀` constant +
   antisymmetric), and that the `½` factor and the `G`-cancellation both require
   `θ₀` antisymmetric (teeth B2). Confirm the sign convention (forward `+`,
   pullback `−`) is stated correctly.
3. **The two-density contrast (E1–E3)**, that (D-1) is trivial at first order under
   the 325 provenance while (D-2) is non-trivial, and that this makes the clause
   vacuous-at-order on (D-1). Confirm the provenance-conditionality is visible.
4. **The (H1) misattribution flag**, that the symmetry clause is a model component
   (327 row 6, N1) and not (H1) (`ω_prep` quasi-freeness, 327 row 13; ledger
   L10050–10052). Re-read 327 `proposal-r4.md` rows 6, 13, 15 and ledger
   L10025–10031, L10050–10052.
5. **The reality chain (C1–C3)**, that `θ₀` real follows from the commutator, and
   that the convention-level step ("symbol of a self-adjoint is real") is flagged
   conditional, not asserted as recorded.
6. **The corpus pins (A1–A16)**, especially "graph basis" = 0 occurrences (**A6**)
   and "basis" = 0 in the lift region vs 52 across appH (**A16**), "induced density"
   at `[3595, 3597, 3664]` (**A7**), and the anchors at the
   stated lines. Two probes (A12 status label shared by A/E/N; A14 frontier block
   slice) needed the harness fixes recorded under `patch_verify_328_r1.py`; a raw
   re-run without the patch will read those three as failures (harness artifacts,
   not mathematics).
7. **The self-test is not vacuous.** 5 perturbations, each mutating a key the named
   check reads; all 5 fired, 0 dead controls.

**Tooling.** `payload_kit.py` is **not applied** (no payload, no splice).
`citecheck.py` and `label_index.py` are **not applicable** (no `\cite`, no new
label). No build was run because no candidate bytes exist; if a later round
integrates, the full out-of-repo compile certificate is a precondition against the
325/326 baseline, and the integrator must re-verify any anchor against the
**working tree**, not `HEAD`.

**No label change** is made or requested. Problem A stays `OPEN` /
`CRITICAL PATH for the matrix-derived label` / `PROGRAMME CONDITIONAL`. Spacetime
and the metric remain emergent.