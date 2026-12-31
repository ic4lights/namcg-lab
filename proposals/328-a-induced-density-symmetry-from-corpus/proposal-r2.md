# Proposal 328-a-induced-density-symmetry-from-corpus, round 2

Round 2, addressing `review-r1.md` (gatekeeper, `ACCEPT WITH REQUIRED
REVISIONS`, sha256 `08829941c88136f1`, 27,668 B). Round 1 is
`proposal-r1.md` (sha256 `999e354d633d5792`, 51,564 B), **preserved
byte-identical**; round 2 adds a new file and edits nothing in round 1.

Round 2 applies findings **F1, F2, F3, F5, F6, F7** (required) and **F4**
(optional, applied). No new physics and no new assumption is introduced by any
correction. The mathematical content of round 1 is unchanged except where a
statement was **narrowed** (F1, F2, F3) or given **teeth** (F4, F5).

**No manuscript edit, no payload, no splice, no generator, no compile
certificate, no build.** No candidate bytes exist, so the right-margin scan and
the Overfull-`\hbox`-above-2pt check are **not applicable**.

**Disposition: (b) confirmed.** The gatekeeper's recommended disposition is
*"Record by slug in `reports/ledger.md`, after the F1/F2 corrections are
applied. No ordinal is consumed; 234 stays free."* The F1 and F2 corrections are
applied below, so I record my confirmation of **(b)**; the decision itself is
the gatekeeper's and I do not presume integration. Ledger L9991 independently
records "Next free ledger ordinal 234; next proposal ID 327", so ordinal 234
being free is a corpus fact, not a request.

**No status, priority or completion label is changed, proposed or requested.**
Spacetime and the metric remain emergent.

---

## Result

**The corpus records no data from which the symmetry clause follows without
additionally supplying (L-1) or (L-2). This is a corpus-absence claim over the
recorded corpus at HEAD `2de51a3`: it is not a proof of non-derivability, not a
refutation, and not a no-go over any theory class.** The corpus records the
induced density only as an *attribute* of the lifted one-particle space and as a
CCR-correction factor; it records **no formula** for the density, **no basis**
(the phrase "graph basis" occurs **0** times across `chapters/*.tex`, and
`basis`, `orthonormal`, `eigenbasis` and `span` are each absent from the entire
Darboux-lift region L3556-3700), **no pairing recorded on the lifted
one-particle space** (the constant-block pairing at `appH` L2905 is recorded on
`Pi`), and it does **not** identify the one-particle-space density with the
cut-relabeling Jacobian density. A strict non-derivability would require a
counter-model, which this package does not construct; the clause may well be
derivable from the corpus plus a construction the corpus does not record.

The clause therefore does **not** move from posited to derived, and the package
does **not** assert that it cannot be derived.

The package is nonetheless **derivation-grade on the localisation**: it derives
a *one-directional* reduction of the clause to two named links (sufficiency
only), re-derives the corpus's own divergence identity, establishes the reality
chain for the first-order density, and shows the two density objects the edge
conflates are distinct at first order. The positive content is:

1. **Reduction lemma (multiplication-operator symmetry trichotomy) —
   SUFFICIENCY ONLY.** If **(L-1)** the density enters as pointwise
   multiplication by `rho`, so that its matrix in the graph basis is
   `W_ij = <e_i, rho e_j>`, and **(L-2)** the graph basis is real — equivalently,
   the transpose formalism `M_e^T C_e M_e` of the 327 model has a real structure,
   so that transpose symmetry rather than Hermitian symmetry is the relevant
   condition — then `W` is real and symmetric, because
   `W_ji = <e_j, rho e_i> = <e_i, rho e_j> = W_ij` by commutativity of pointwise
   multiplication. **The converse is not claimed.** This **repairs** the posited
   argument "a density weights the one-particle inner product so it acts as a
   symmetric multiplication operator": the weighting is *how* the density enters,
   commutativity/reality is *why* the operator is symmetric. Two round-1
   overstatements are corrected here and now carry machine evidence: `W` is
   **not** diagonal in the pack's own basis with a generic multiplier (**D6**),
   so symmetry is not inherited from diagonality; and the failure of transpose
   symmetry in the complex case is caused by the **sesquilinear pairing**, not by
   complexness alone (**D3b**). The weighting claim now has teeth (**D7**, exact
   rationals). Verified with **D0**–**D7** and perturbations **S3**, **S6**, **S7**.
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
   not the corpus's), although the corpus **does** record the slice as a graph of
   first-order height `−ε(θ₀b)₂` at L3569–3570, so the `O(ε)` *height* is a corpus
   fact and only the density *formula* is 325's.

**Exact hypothesis class of the absence claim.** Derivability from the *recorded
corpus data only*, at HEAD `2de51a3`, within the Darboux-lift class (`appH`
L3557–3634, L3636–3700), at first order in the background gradient, Euclidean
section, smooth `b`, Gaussian order. The claim is about **corpus absence**, not
about the **truth** of the clause, not about **wider records**, and not about
other orders, signatures or classes. It is not a theorem of non-derivability and
not an accepted bounded no-go over any theory class; the frontier edge itself
records "It is NOT an accepted bounded no-go, no class bounds it"
(`frontier.yaml` L5991).

### Findings from review-r1 and where each is addressed

| finding | required action | where applied in this round |
|---|---|---|
| **F1** (major) | Restate the headline and claim-table row 13 in absence form; the class stays **established** but attached to the absence statement, not to a non-derivability theorem | Result opening paragraph (gatekeeper snippet, verbatim); "Exact hypothesis class" paragraph; claim-table row 13 (verbatim); §4 closing; "What must NOT be asserted" |
| **F2** (major) | Replace the "iff"/"exactly" with the one-directional statement; delete the "diagonal … hence symmetric" gloss; separate basis-reality from pairing type | Result item 1; §4 "Consequence (the reduction; one direction)" (gatekeeper snippet, verbatim); trichotomy table; new checks **D3b**, **D6**; claim rows 8, 9, 14; perturbations **S6**, **S7** |
| **F3** (minor) | Scope row 3 to "no formula for the induced density and no pairing recorded on the lifted one-particle space (the constant-block pairing at `appH` L2905 is recorded on `Pi`)" | Claim-table row 3 (verbatim); §1 with an r2-added precision note on L3589–3591 / L3663–3665 |
| **F4** (minor, optional) | Add a discriminating instance and a perturbation for D5 | Applied: new check **D7** (exact rationals, T1 / T2 / `M_sigma`) and perturbation **S6**; **D5** is now labelled a consistency check, not teeth; perturbation **S7** for D6 |
| **F5** (minor) | Say "on 52 lines" or give the occurrence count; optionally record the stronger probe | Result and §4 say "52 **lines**"; new checks **A18** (six synonyms, all 0 in L3556-3700) and **A19** (52 lines / 61 substring / 49 word; 0/0/0 in the lift region); claim row 2 |
| **F6** (minor) | Correct four drifted line citations; add the missing pin row | Discrepancy 1 (L10055, L10029–10035), Discrepancy 4 (L9991), rows 15 and 19; pin table now lists `patch_add_pin_328_r1.py` **plus four further drifts I found myself** (see below) |
| **F7** (minor) | Add one sentence at the end of Discrepancy 1 recording that post-N1 the clause is not gating for the sub-lemma's split | Discrepancy 1 closing sentence (gatekeeper snippet, verbatim); new claim row 20 |

**Further drifts I found in round 1 beyond F6's four** (all cosmetic, all
corrected here; none changes a result):

- r1's check-table said "**B** (5)" but Part B emits **six** checks (`B1`–`B4`,
  `B5a`, `B5`); 16 + 6 + 3 + 6 + 3 = 34, matching the pack's own summary. r1's
  table summed to 33 against a reported 34.
- r1 claim row 19 cited "ledger L10048" for the uncomputed missing step; the
  statement is at **L10051–10052** ("Open, unchanged: `dC^prep/delta eps|_0` is
  not computed"). L10048 is a sentence about 327's Part G.
- r1 "Dependencies" cited the 327 record as "ledger L9988–10064"; the block runs
  **L9992–10068** (heading at L9992, last line L10068). L9988–9991 is the tail
  of the 326 record.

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
places A and E outside the sequence.

**Original target:** the derivation of `ass:dictionary` from the matrix model, or
the re-derivation of the other chains without it (`ch17` L721–723). The symmetry
clause is a sub-component of route (b) sub-problem 1, not the target itself.

**Dependencies:** the 325 payload (`appH` L3557–3634, ingredient (iii) *Momenta*);
the 326 payload (`appH` L3636–3700, the orbit-covariance and dressed-centre
paragraph carrying the `div(θ₀ b) = ½ θ₀ F` identity at L3657); the Missing-step
record (`appH` L3702–3732); the package-327 conditional sub-lemma (recorded by
slug, `reports/ledger.md` **L9992–10068**); the frontier edge above.

**DERIVED or PROGRAMME-CONDITIONAL:** **PROGRAMME-CONDITIONAL.** Nothing here is
DERIVED toward the missing step. The package derives a *one-directional reduction*
of the clause and a *corpus-absence* claim; it does not derive the clause, the
state identification, or `ass:dictionary`.

### Discrepancies flagged (not silently adopted)

1. **The frontier edge misattributes the symmetry clause as "(H1)".** The edge's
   `named_as` (`frontier.yaml` L5980) says the symmetry clause "is hypothesis
   (H1) of the 327 conditional sub-lemma, recorded at ledger L10051-10052 as
   unproved and as the corpus absence." But in package 327, **(H1) is
   `ω_prep` quasi-freeness** (`proposal-r4.md` row 13, L381: "(H1) `ω_prep`
   quasi-free with `eps`-differentiable covariances on the lifted cut algebra —
   **unresolved** — the corpus absence; the gating hypothesis"; ledger **L10055**:
   "(H1) is unproved and is the corpus absence"). The **symmetry clause is a
   *model* component**, not a labeled hypothesis: `proposal-r4.md` row 6 (L374,
   "The lifted restriction map models as `P_e = M_e O_e`, `M_e = 1 + eps W` —
   **model** (modelling choice; the corpus does not write the density factor into
   the restricted covariance)") and the N1 correction (ledger **L10029–10035**).
   Deriving the symmetry clause would **not** close (H1); (H1) is `ω_prep`
   quasi-freeness, a different corpus absence. This package reports the clause's
   status against the **model** component it actually belongs to.
   A second narrowing: post-N1 (327 rows 21-22) the sub-lemma's first-order split
   is stated for **every** `W` as `C_p + [C_0,Xi] + W^T C_0 + C_0 W`, and the
   cancellation rests only on `W` being shared (row 11), so the symmetry clause is
   not gating for that split; the frontier edge's `rank_reason` calling it "a
   NAMED hypothesis of the conditional sub-lemma" is wrong on both counts.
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
4. **Stale ledger ordinal line.** `reports/ledger.md` **L9991** records "Next free
   ledger ordinal 234; next proposal ID 327", which package 327 consumed by slug;
   the frontier bookkeeping records "next proposal ID 328" (`frontier.yaml`
   L142). Noted, not resolved here; the ledger is not edited by me.

---

## Source reading

**Digest + targeted reads.** No literal full scan is claimed and none is
required: this package ships no manuscript edit and changes no definition,
assumption, scope statement or status passage, so protocol 3(c) is not triggered,
and this is not an integration, so 3(a) does not apply. Per standing memory a
digest line is not evidence of freshness on this permanently-dirty tree, so
**every load-bearing pin was re-hashed from live bytes this round** (pack checks
**A1**, **A2**, **A17**). `chapters/` is clean; HEAD `2de51a3`. No file was
unreadable.

Read in full or at the relied-upon ranges this round: `review-r1.md` (all 216
lines); `proposal-r1.md` (all 809 lines); `verify_328_r1.py` (all 573 lines);
`patch_add_pin_328_r1.py` (all 29 lines); `chapters/appH-microscopic-proofs.tex`
L2898–2925, L3556–3600, L3650–3670 (plus the anchors pinned by the pack);
`reports/ledger.md` L9986–10068; `reports/graph/frontier.yaml` L5969–6012
(edge block, fields printed in full); `proposals/327-.../proposal-r4.md`
claim-table rows 1–24 (L367–392).

| file | sha256 (16) | bytes | read |
|---|---|---|---|
| `chapters/appH-microscopic-proofs.tex` | `360180a3619eddab` | 1,820,239 | L2898–2925, L3556–3600, L3650–3670; anchors A3–A13 |
| `chapters/ch17-agenda.tex` | `d21372c7cf796f05` | 40,850 | L681–760 (pack pin A2) |
| `reports/ledger.md` | (read for record) | — | L9986–10068 (327 record, N1, (H1), ordinals) |
| `reports/graph/frontier.yaml` | (read for edge) | — | edge block L5978–6000, all fields verbatim |
| `proposals/327-.../proposal-r4.md` | — | — | rows 1–24, L367–392 |
| `proposals/328-.../review-r1.md` | `08829941c88136f1` | 27,668 | in full |

Every number quoted below is either machine-pinned by a script in this folder
(**A1**–**A19**, **B**, **C**, **D**, **E**) or was pinned by package 327 and
re-checked against the live bytes here.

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

**Pairings the corpus does and does not record (r2 precision note, added under
F3).** The corpus records a pairing at the constant block: `appH` L2905, "For test
functions \(f\) of the fields and \(g\) of the momenta on \(\Pi\), with the
symplectic form \(\sigma((f_1,g_1),(f_2,g_2))=\langle f_1,g_2\rangle-\langle
g_1,f_2\rangle\), the map \((f,g)\mapsto(O_\epsilon f,O_\epsilon g)\) preserves
\(\sigma\), since \(O_\epsilon\) is real orthogonal." It also records that this
form transports: L3589–3591, "The Weyl identification of \(Y\) is an isometry up
to the constant \((2\pi)^{-2}\lvert\mathrm{Pf}\,\theta_0\rvert^{-1}\), so the
constant-block symplectic form transports", and L3663–3665 lists "the symplectic
form transported by the Weyl isometry" among the lifted one-particle data. So the
absence claim must be read precisely: what is absent is **a formula for the
induced density**, **a Hilbert inner product**, and **a basis** on the lifted
one-particle space. What is present is a *symplectic* (antisymmetric, bilinear)
form on test functions at the constant block, recorded as transporting under an
isometry, with no density attached and no basis named. A symplectic form is not a
Hilbert inner product and carries no density, so neither L2905 nor L3589–3591
supplies (L-1) or (L-2). This is a **narrowing I add in r2** beyond review-r1's
row-3 wording, which parenthetically scopes only to L2905; it is offered so the
row cannot be read as "no pairing anywhere", and it weakens no absence that the
argument uses.

**The sub-lemma's `W` is (D-2).** Package 327's (H3) is "same cut dressing `Ξ`
**and** same relabelling Jacobian density `W`" (`proposal-r4.md` row 15, L383),
and its N1 correction calls `W` "the symmetric induced density of the graph
restriction" while anchoring it at *both* L3596–3597 and L3657–3659 (row 10). So
327 *also* sits on the (D-1)/(D-2) boundary. The corpus does **not** record that
(D-1) and (D-2) are the same object, nor a formula for (D-1), nor that (D-2) is
attached to the one-particle space. This is the structural reason the clause does
**not follow** from the recorded corpus: the edge's subject (D-1) is unrecorded,
and the sub-lemma's `W` (D-2) is recorded but not as one-particle-space data.
(Round 1 said "the structural reason the clause is not derivable"; round 2 states
the same fact in absence form per F1.)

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
does not state as a hypothesis. This is one reason the absence claim is scoped to
the Euclidean section.

### 4. The reduction lemma: one direction, and what it does and does not say

**Claim (established as pure mathematics, ONE DIRECTION; application conditional).**
Let `ρ` be the density and `M_ρ` the operator it is supposed to define. In the
327 model the relevant symmetry is **transpose** symmetry `W = W^T`, because the
model writes the first-order term as `W^T C_0 + C_0 W`. Its dependence on the
basis and the pairing is a trichotomy, verified in **D1**–**D7**:

| case | basis | multiplier | pairing | result | check |
|---|---|---|---|---|---|
| real, real `ρ` | real orthonormal sine modes | real | bilinear | `W` **real symmetric** | **D1** |
| real, complex `ρ` | real | complex | bilinear | `W` complex **symmetric**, **not real** | **D2** |
| complex, real `ρ` | phase-rotated | real | **sesquilinear** | `W` **Hermitian**, **NOT transpose-symmetric** | **D3** |
| complex, real `ρ` | phase-rotated | real | **bilinear** | `W` **symmetric**, not Hermitian, not real | **D3b** (r2) |

Three facts follow, and each one corrects or sharpens a round-1 statement.

**(i) The mechanism is commutativity, not the weighting, and not diagonality.**
`W_{ij} = Σ_p ρ_p e_{pi} e_{pj} = (E^T diag(ρ) E)_{ij}`, so
`W_{ji} = Σ_p ρ_p e_{pj} e_{pi} = W_{ij}` by commutativity of pointwise
multiplication. **Round 1's gloss "`M_ρ` is diagonal in that basis, hence
symmetric" was false and is deleted (F2).** `W` is symmetric but **not diagonal**
for the pack's own sine basis (`n = 6`, `k = 3`) with a generic multiplier: the
maximum off-diagonal entry is `2.829e-01` while the symmetry residual is
`5.6e-17` (**D6**). With a *constant* multiplier the Gram matrix is `ρ E^T E = ρI`,
which **is** diagonal (off-diagonal `4.5e-16`), so the non-diagonality is a
property of a non-constant multiplier, not of the basis. Perturbation **S7** makes
this falsifiable: with constant `ρ` the "not diagonal" clause fails.

**(ii) Basis-reality and pairing type are different hypotheses (F2).** Round 1
wrote "(L-2) the graph basis is real — so transpose symmetry is the relevant
symmetry", conflating the two. **D3b** separates them: a **complex** basis with a
**bilinear** pairing still gives a symmetric `W` (residual `6.2e-17`), though not
Hermitian (`2.084e+00`) and not real (imag `1.042e+00`). So D3's failure of
transpose symmetry is a consequence of the **sesquilinear** pairing bundled with
the complex basis, not of complexness alone.

**(iii) The weighting claim now has teeth (F4).** Round 1's **D5** is a
*consistency* check: both of its residuals vanish identically by commutativity, so
it cannot distinguish "the weighting matters" from "the weighting does not
matter". It is retained as a consistency check and **D7** supplies the
discriminating instance, in **exact rational arithmetic** (no float threshold):

| operator | symmetric for the **unweighted** real product | symmetric for the **`ρ`-weighted** product |
|---|---|---|
| `T1`, symmetric non-diagonal (discrete Laplacian) | **yes**, residual exactly `0` | **no**, residual exactly `−124` |
| `T2 = diag(1/ρ) S`, `S` symmetric non-diagonal | **no**, residual exactly `−47/2` | **yes**, residual exactly `0` (since `diag(ρ) T2 = S`) |
| `M_σ = diag(σ)`, a multiplication operator | **yes**, `0` | **yes**, `0`, and `[M_σ, diag(ρ)] = 0` |

and for symmetric `T` the weighted residual equals exactly `u^T [T, diag(ρ)] v`
(verified: `−124 = −124`). So the two real inner products have **different
symmetry classes** — neither contains the other — and the only operators symmetric
for both are those commuting with `diag(ρ)`, i.e. (within diagonal multipliers)
the multiplication operators themselves. "M_ρ is symmetric" is therefore a fact
about `M_ρ` being a **multiplication** operator, not a triviality true of every
operator, and not a consequence of the weighting. Perturbation **S6** makes this
falsifiable: replace `T1` by a diagonal (commuting) operator and the discriminating
asymmetry vanishes, so the check fails.

**Consequence (the reduction; one direction).** If **(L-1)** the density enters
as pointwise multiplication by `rho`, so that its matrix in the graph basis is
`W_ij = <e_i, rho e_j>`, and **(L-2)** the graph basis is real -- equivalently,
the transpose formalism `M_e^T C_e M_e` of the 327 model has a real structure,
so that transpose symmetry rather than Hermitian symmetry is the relevant
condition -- then `W` is real and symmetric, because
`W_ji = <e_j, rho e_i> = <e_i, rho e_j> = W_ij` by commutativity of pointwise
multiplication. Reality of the covariance factor needs `rho` real; transpose
symmetry does not (D2). The converse is **not** claimed: the clause could hold
under weaker hypotheses, for instance a real structure rather than a globally
real basis. In a complex basis with **sesquilinear** pairing and real `rho`,
`W` is Hermitian and transpose symmetry fails (D3); the failure there is a
consequence of the pairing, not of complexness alone, since a complex basis
with a bilinear pairing still gives a symmetric `W`.

The corpus supplies neither (L-1) nor (L-2), so the clause does not follow from
the recorded corpus without adding one of them.

- **(L-1) is absent.** The corpus's nearest record is the *condensed* CCR sentence
  at L3593–3595 ("the lifted canonical commutators equal the constant-block ones
  on the graph-evaluated data up to that tilt and the induced density"), which is
  a statement about *graph-evaluated data*, **not an operator identity** that the
  density acts as multiplication in a named basis. No such operator identity is
  recorded.
- **(L-2) is absent.** "graph basis" occurs **0** times in `chapters/*.tex`
  (**A6**), and the word "basis" occurs on **0 lines**, as a **substring 0** times
  and as a **word 0** times anywhere in the Darboux-lift region L3556-3700,
  although across `appH` it occurs on **52 lines** (substring 61, word 49)
  (**A16**, **A19**). The stronger probe recorded in review-r1 is now machine-
  checked: `orthonormal`, `eigenbasis`, `span`, `frame`, `complete set` and
  `resolution of the identity` are **each** absent from L3556-3700 as well
  (**A18**; across `appH` they occur 32, 12, 112, 425, 0 and 0 times). The lift
  construction records no basis under any name. The corpus CCR data *is* real
  (`Ξ` real antisymmetric, L2902; `O_ε` real orthogonal, L2905), which *supports*
  a real basis but does **not record** one.

Round 1 closed this section with "the clause cannot be derived from the corpus
alone: it would require assuming itself", which assumes the very decomposition it
was proving. Round 2 does not make that inference. What is proved is the absence:
the corpus records no formula for (D-1), no basis, no pairing on the lifted
one-particle space, and no identification of (D-1) with (D-2), so the clause does
not follow from the recorded corpus without (L-1) or (L-2). A strict
non-derivability would need a counter-model, which this package does not construct.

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
  no information. (This is *provenance-conditional*: the formula
  `w = sqrt(1+|∇h|²)` is 325's, **not** the corpus's — the corpus records no
  formula for (D-1), which is precisely the (L-1) absence. The corpus **does**
  record the slice as a graph of first-order height `−ε(θ₀b)₂` at L3569–3570, so
  the `O(ε)` height is a corpus fact; only the density formula is 325's. This
  sharpens row 11 without promoting it.)
- The sub-lemma's `W` is **(D-2)**, the cut-relabeling Jacobian, which *is*
  non-trivial and *is* recorded (with formula), but which the corpus does **not**
  attach to the one-particle space. So the clause as literally stated (about the
  one-particle-space density) and the clause the sub-lemma needs (about
  `W` = (D-2)) are **different statements**, and the corpus records data for only
  the second, without the basis/multiplication link (L-1) that would make it a
  one-particle-space multiplication operator.

This is why the package treats the clause under **both** readings (Decision D1):
under (D-1) the clause is vacuous-at-order and unrecorded; under (D-2) the density
is recorded but the multiplication/basis link is absent. Neither reading yields a
derivation.

### 6. Comparison with the original target

The original target is the derivation of `ass:dictionary`, or the re-derivation of
the other chains without it. This package derives **neither**. It:

- localises the symmetry clause's gap to two named links (L-1, L-2) that the next
  package can attack, in one direction only;
- re-derives the corpus's divergence identity and reality chain, confirming the
  corpus is internally consistent on the (D-2) density;
- repairs the posited justification (symmetry from commutativity/reality, not from
  weighting), now with a discriminating instance;
- exposes the (D-1)/(D-2) conflation as load-bearing.

It is **diagnostic**: derivation-grade data for *where* the missing step sits, not
a derivation *of* the missing step. The named missing step (`dC^prep/dε|₀`, or
equivalently the state identification) is unchanged and remains open.

---

## Claim classification

Rows changed this round are marked **(r2)**. Rows 1, 4–7, 12, 16–18 are unchanged
from r1 and are reproduced so the classification is complete and checkable.

| # | Statement | Class |
|---|---|---|
| 1 | The corpus records the induced density only as an attribute of the lifted one-particle space (L3594–3597, L3663–3664) and as a CCR-correction factor (L3593–3595), with **no formula** | **established** (corpus fact; **A3**, **A4**, **A7**) |
| 2 **(r2)** | "graph basis" occurs **0** times in `chapters/*.tex`; "basis" occurs on **0 lines / 0 substring / 0 word** in the Darboux-lift region L3556-3700 (52 lines / 61 substring / 49 word across `appH`); `orthonormal`, `eigenbasis`, `span`, `frame`, "complete set", "resolution of the identity" are each absent from L3556-3700 | **established** (**A6**, **A16**, **A18**, **A19**) |
| 3 **(r2)** | The corpus records no formula for the induced density and no pairing recorded on the lifted one-particle space (the constant-block pairing at `appH` L2905 is recorded on `Pi`), and does not identify (D-1) with (D-2) | **established** (corpus absence; **A7** + full read of L3556-3700) |
| 4 | `div(θ₀ b) = ½ θ₀ F`, `F = dA`, from `b = A−∂G` (L3565), `F = dA` (L3657), `θ₀` constant (L2225) | **established** (re-derived; **B1**–**B5**; `½` needs `θ₀` antisymmetric, teeth **B2**) |
| 5 | Orbit invariance `div(θ₀ ∂λ) = 0` | **established** (re-derived; **B3**; corpus L3653–3655) |
| 6 | `θ₀` real follows from `[Y,Y] = iθ₀·1`, `Y` self-adjoint | **established** (**C1**–**C2**; teeth **C2**) |
| 7 | `b = A−∂G`, `F = dA` real under Euclidean conventions; hence `½ θ₀ F` real | **conditional** (convention-level; **C3**; the "symbol of self-adjoint is real" step is not a recorded sentence) |
| 8 **(r2)** | **Sufficiency:** if the density enters as pointwise multiplication and the basis (or formalism) is real, then `W` is real symmetric; symmetry follows from commutativity, **not** from the weighting (**D5**, **D7**) and **not** from diagonality (**D6**); with a sesquilinear pairing and real `ρ`, `W` is Hermitian and transpose symmetry fails, and that failure is caused by the pairing, not by complexness alone (**D3**, **D3b**). **The converse is not claimed** | **established** (pure mathematics, one direction; **D0**–**D7**) |
| 9 **(r2)** | (L-1) the density enters as pointwise multiplication by `ρ` in the graph basis | **unresolved** (corpus's nearest record is the condensed CCR sentence L3593–3595, not an operator identity) |
| 10 | (L-2) the graph basis is real / recorded | **unresolved** ("graph basis" = 0 and six synonyms absent, **A6**/**A18**; corpus CCR data real L2902/L2905 supports but does not record a basis) |
| 11 **(r2)** | Under 325 provenance, (D-1) `= 1 + O(ε²)` is trivial at first order | **input** (325's provenance, not the corpus; **E1**). The corpus *does* record the slice as a graph of first-order height `−ε(θ₀b)₂` (L3569–3570), so the `O(ε)` height is a corpus fact; only the density formula is 325's |
| 12 | (D-2) `= 1 ± ε·½θ₀ F` is non-trivial at first order | **established** (re-derived; **E2**; formula recorded at L3657) |
| 13 **(r2)** | The corpus records no formula for (D-1), no basis, no pairing on the lifted one-particle space, and no identification of (D-1) with (D-2); hence the clause does not follow from the recorded corpus without (L-1) or (L-2) | **established** as a corpus-absence claim; NOT a theorem of non-derivability, NOT a refutation |
| 14 **(r2)** | The clause **follows from** corpus + (L-1) + (L-2) (sufficiency; the converse is not claimed and could fail) | **conditional** (from 8, 9, 10) |
| 15 | The symmetry clause is a **model** component (327 row 6, N1), **not** (H1) | **established** (327 `proposal-r4.md` rows 6, 13; ledger L10029–10035, L10055) |
| 16 | The frontier edge `named_as` misattributes the clause as "(H1)" | **established** (`frontier.yaml` L5980 vs 327 row 13) |
| 17 | Problem A remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL | **established** (`appH` L16–17; no label change) |
| 18 | Even sub-problem 1 closure does not close Problem A | **established** (standing caveat `appH` L3719–3721) |
| 19 **(r2)** | The missing step `dC^prep/dε\|₀` remains uncomputed | **established** (327 row 17; ledger L10051–10052) |
| 20 **(r2, new)** | Post-327-N1 the sub-lemma's first-order split is stated for **every** `W` and the headline cancellation rests only on `W` being shared, so the symmetry clause is **not gating** for that split; it is needed only to reduce to the anticommutator form `{W,C_0}` | **established** (327 `proposal-r4.md` rows 11, 21, 22; ledger L10029–10035) |

No claim is strengthened beyond its evidence. Rows 9–10 are the **unresolved**
links; row 8 is established **in one direction only**; row 13 is an absence claim,
not a theorem; row 11 is an input (325's provenance), flagged as such; rows 1–7,
12, 14–20 are established or explicitly conditional.

---

## Proposed changes

### No manuscript edit. No payload. Disposition (b), confirmed.

`chapters/`, `bib/`, `figs/`, `code/`, `agents/`, `.claude/`, build files,
`reports/` and `MILESTONE.md` are **untouched**. No payload source, no generator,
no `payload_kit` splice, no PRE/INS/POST accounting, no out-of-repo compile
certificate, and no build: **no candidate bytes exist**, so the right-margin scan
and the Overfull-`\hbox`-above-2pt check are **not applicable** this round.
`scripts/citecheck.py` is not applicable (no `\cite`, `bib/` unmodified).
`scripts/label_index.py` is not applicable (no label added).

**Disposition (b) confirmed.** Review-r1 recommends recording by slug in
`reports/ledger.md` after the F1/F2 corrections, with no ordinal consumed and
ordinal 234 left free. The F1 and F2 corrections are applied in this round, so I
confirm that disposition. I do **not** presume integration: the gatekeeper decides
whether and when the record is written, and `reports/ledger.md` is not edited by
me. Ledger L9991 records "Next free ledger ordinal 234" independently.

**No DRAFT LaTeX is shipped**, so there is no text to anchor, splice or compile.
If a later round integrates, the full out-of-repo compile certificate is a
precondition and the integrator must re-verify any anchor against the **working
tree**, not `HEAD`.

**No stale passage elsewhere is identified for replacement.** The package
contradicts no integrated statement: the corpus's `div(θ₀ b) = ½ θ₀ F` (L3657) is
*confirmed*, not corrected; the (H1) misattribution and the `rank_reason`
overstatement live in the advisory frontier edge and in the dispatch, not in
manuscript text. **No `PRIOR-CLAIM-ERROR` arises.**

**One advisory-record correction is proposed (F7), not a manuscript change.** The
frontier edge `A.route-b.induced-density-symmetry-from-corpus` carries two
documented defects in its own fields: the `(H1)` misattribution (`named_as`,
L5980) and a `rank_reason` (L5997) calling the clause "a NAMED hypothesis of the
conditional sub-lemma" when it is a model component and, post-N1, not gating.
Correcting the edge is advisory bookkeeping for the planner; it needs no author
decision, changes no status label, and is **not** made by me.

---

## Verification scripts

All under `proposals/328-a-induced-density-symmetry-from-corpus/`. Deterministic,
no RNG, run as `python -I -B` (isolated mode, no bytecode), exit nonzero on any
failure. Round 2 **adds files and edits none**: `verify_328_r1.py`,
`proposal-r1.md` and the r1 outputs are byte-identical to their r1 pins.

### `verify_328_r2.py` — 40 checks, 0 failures; self-test 7 perturbations, 0 dead controls

A strict superset of the round-1 pack (34 checks): `A1`–`A16` and parts **B**,
**C**, **D0**–**D5**, **E** are copied byte-for-byte, and six checks are added.

| Part | Checks | Content |
|---|---|---|
| **A** (19) | A1–A19 | Corpus pins and anchors (**A1**–**A16**, unchanged) plus **A17** the round-1 pack is byte-identical (`d80a93f075270ab5` / 26,021 B); **A18** the six basis synonyms are each absent from L3556-3700 (appH counts 32/12/112/425/0/0); **A19** the three counting methods for "basis" (52 lines / 61 substring / 49 word across `appH`; 0/0/0 in the lift region) |
| **B** (6) | B1–B5 | The divergence identity: 2D symbolic (**B1**); symmetric-`θ₀` teeth (**B2**); orbit invariance (**B3**); first-order coefficient of `det(I+εDζ)` (**B4**); 4D antisymmetry (**B5a**) and point check both sides `−0.718124535261` (**B5**) — unchanged from r1 |
| **C** (3) | C1–C3 | The reality chain — unchanged from r1 |
| **D** (9) | D0–D7 | The trichotomy (**D0**–**D5**, unchanged) plus **D3b** complex basis + **bilinear** pairing gives a symmetric but non-Hermitian `W` (F2); **D6** `W` symmetric but **not diagonal** (off-diagonal `2.829e-01`), diagonal for constant `ρ` (F2); **D7** exact-rational discriminating instance (**F4**) |
| **E** (3) | E1–E3 | The two densities — unchanged from r1 |

Part A carries 19 checks (16 inherited + 3 new) and Part D carries 9 (6 inherited
+ 3 new), with B, C and E unchanged at 6, 3 and 3: 19 + 6 + 3 + 9 + 3 = 40.
Round-1's Part B emits **six** checks (`B1`–`B4`, `B5a`, `B5`), not five, so
r1's table summed to 33 against its own reported 34; corrected here.

### `patch_verify_328_r2.py` — one-shot builder, already applied

Reads `verify_328_r1.py`, applies seven anchored insertions (each asserted to
occur **exactly once**), writes `verify_328_r2.py`, and never touches the source.
Post-build guards are fail-closed: no CR byte, the inserted regex literal survives
byte-for-byte (backslash-survival guard), the result compiles, and each new check
name appears exactly once. Its own `--selftest` injects four defects and asserts
each is caught: **4 positive controls, 0 dead**. Re-running the build aborts by
design (exit 1, "already exists; the builder is one-shot").

### `audit_superset_328_r2.py` — 6 assertions, 0 failures; self-test 5 controls, 0 dead

Proves round 2 added checks and deleted or edited nothing:

1. **RUN** — both packs executed as subprocesses; every r1 check appears in r2
   with the same status; the added set is exactly `[A17, A18, A19, D3b, D6, D7]`;
   counts 34 and 40.
2. **TEXT** — all 535 r1 code lines (everything after the module docstring) occur
   in r2's 694 code lines in order: insertions only.
3. **PIN** — `verify_328_r1.py` still hashes `d80a93f075270ab5` / 26,021 B.

Its self-test proves the detectors are not vacuous: a dropped check, a status
flip, a wrong extra set, a non-subsequence, and (positively) that the subsequence
detector accepts a true subsequence. **5 controls, 0 dead.** Two real defects in
this audit script were caught by its own controls on the first run (a wrong
docstring-boundary extraction and a mis-specified status-flip control) and were
fixed before the outputs below were captured.

### `rebuild_check_328_r2.py` — reproducibility of the one-shot build

The builder refuses to re-run once the target exists, so this script imports the
builder as a module, re-runs `build()` and `post_guards()` **in memory** on the
round-1 source, and compares the result byte-for-byte with the shipped
`verify_328_r2.py`: both `34b4a8889917cc92` / 36,706 B. **IDENTICAL, 0
failures.** It also detects any hand edit made after the build.

### Reproduction pack

```
cd C:/Users/redgi/Projects/namcg-lab@gpu
P=proposals/328-a-induced-density-symmetry-from-corpus

python -I -B $P/verify_328_r2.py                     # 40 checks, 0 failures
python -I -B $P/verify_328_r2.py --selftest          # 7 perturbations, 0 dead
python -I -B $P/audit_superset_328_r2.py             # 6 assertions, 0 failures
python -I -B $P/audit_superset_328_r2.py --selftest  # 5 controls, 0 dead
python -I -B $P/rebuild_check_328_r2.py              # IDENTICAL, 0 failures
python -I -B $P/patch_verify_328_r2.py --selftest    # 4 positive controls, 0 dead
python -I -B $P/patch_verify_328_r2.py               # ABORTS by design, exit 1
python -I -B $P/verify_328_r1.py                     # r1 baseline still green
```

Expected invariant outputs (exit code 0 for the first six, exit 1 for the
seventh):

| Command | Expected |
|---|---|
| `verify_328_r2.py` | last line `--- summary: 40 checks, 0 failures ---`; `PASS  A17  \| verify_328_r1.py d80a93f075270ab5 / 26021 B`; `PASS  A18  \| basis synonyms ... {'orthonormal': 0, 'eigenbasis': 0, 'span': 0, 'frame': 0, 'complete set': 0, 'resolution of the identity': 0}`; `PASS  A19  \| 'basis' across appH: lines=52 substring=61 word=49; in L3556-3700: lines=0 substring=0 word=0`; `PASS  D3b  \| ... W symmetric (resid 6.2e-17) but NOT Hermitian (resid 2.084e+00) and NOT real (imag 1.042e+00)`; `PASS  D6   \| ... symmetric (resid 5.6e-17) but NOT diagonal (max off-diagonal 2.829e-01); with constant rho ... IS diagonal (off-diagonal 4.5e-16)`; `PASS  D7   \| exact rationals: T1 ... unweighted 0 / weighted -124 ... T2 ... unweighted -47/2 / weighted 0 ... M_sigma unweighted 0 / weighted 0` |
| `verify_328_r2.py --selftest` | baseline `--- summary: 40 checks, 0 failures ---`; seven `FIRED` lines (`S1 B1 factor-1/2 dropped`, `S2 B3 variable theta_0`, `S3 D3 real basis (clause breaks)`, `S4 E2 F=0 (coefficient should vanish)`, `S5 A6 counterfeit presence`, `S6 D7 operator made diagonal (commutes with diag(rho))`, `S7 D6 constant rho (Gram becomes diagonal)`); last line `--- selftest summary: 7 perturbations, 0 dead controls ---` |
| `audit_superset_328_r2.py` | `PASS PIN-r1`, `PASS RUN-exit`, `PASS RUN-superset`, `PASS RUN-extra`, `PASS RUN-count`, `PASS TEXT-subsequence`; last line `--- audit summary: 6 assertions, 0 failures ---` |
| `audit_superset_328_r2.py --selftest` | five `FIRED` lines (T1–T5); `--- audit selftest: 5 controls, 0 dead ---` |
| `rebuild_check_328_r2.py` | `PASS GUARDS`, `PASS REBUILD`, `PASS ONDISK`, both `34b4a8889917cc92 / 36706 B`; `--- rebuild check: IDENTICAL, 0 failures ---` |
| `patch_verify_328_r2.py --selftest` | four `FIRED` lines (C1–C4); `--- builder selftest: 4 positive controls, 0 dead ---` |
| `patch_verify_328_r2.py` | `BUILD-FAIL: verify_328_r2.py already exists; the builder is one-shot`, exit 1 |
| `verify_328_r1.py` | last line `--- summary: 34 checks, 0 failures ---` (the round-1 baseline, unchanged) |

Captured outputs are in `output_verify_328_r2.txt`, `output_selftest_328_r2.txt`,
`output_audit_superset_328_r2.txt`, `output_audit_selftest_328_r2.txt`,
`output_rebuild_check_328_r2.txt`, `output_patch_selftest_328_r2.txt`.

**Tool output is a check, not a proof.** The reasoning for every identity is in
"Research and reasoning" §2–§5; the scripts confirm the algebra on the stated
models and on generic symbolic / concrete-point / exact-rational instances.

### File pins for this round

| file | bytes | sha256 (16) | note |
|---|---|---|---|
| `proposal-r1.md` | 51,564 | `999e354d633d5792` | round 1, preserved byte-identical |
| `review-r1.md` | 27,668 | `08829941c88136f1` | gatekeeper review addressed by this round |
| `verify_328_r1.py` | 26,021 | `d80a93f075270ab5` | round-1 pack, untouched (pinned by **A17**) |
| `patch_verify_328_r1.py` | 2,672 | `8a3eb5caab58087d` | r1 one-shot build step, already applied |
| `patch_add_a16_328_r1.py` | 1,868 | `69073ccfd0411f43` | r1 one-shot build step, already applied |
| `patch_proposal_a16_328_r1.py` | 6,425 | `95bc55bf90b7ae54` | r1 one-shot build step, already applied |
| `patch_add_pin_328_r1.py` | 1,285 | `3724222b3fdcabb4` | **added in r2 (F6):** r1 one-shot that added the `patch_proposal_a16` pin row to `proposal-r1.md`; already applied; re-running exits 1 |
| `output_verify_328_r1.txt` | 3,474 | `419128a47d7e33e7` | r1 captured baseline |
| `output_selftest_328_r1.txt` | 3,720 | `7cd7b243801bb45e` | r1 captured self-test |
| `patch_verify_328_r2.py` | 19,027 | `a308796ce82b8b21` | **r2** one-shot builder, already applied |
| `verify_328_r2.py` | 36,706 | `34b4a8889917cc92` | **r2** pack: 40 checks, 0 failures |
| `audit_superset_328_r2.py` | 7,010 | `d55476094efb2822` | **r2** superset audit |
| `rebuild_check_328_r2.py` | 2,235 | `be0c5fd45d87fa5d` | **r2** in-memory rebuild reproducibility |
| `output_verify_328_r2.txt` | 5,004 | `d08bf1f3036372f5` | **r2** captured pack output |
| `output_selftest_328_r2.txt` | 5,364 | `4fc42f39f5154c27` | **r2** captured self-test output |
| `output_audit_superset_328_r2.txt` | 801 | `9f541c1a8ea8d42e` | **r2** captured audit output |
| `output_audit_selftest_328_r2.txt` | 236 | `fa4f2e3e4f0f34e1` | **r2** captured audit self-test |
| `output_rebuild_check_328_r2.txt` | 332 | `b5e2be5fe44620cf` | **r2** captured rebuild output |
| `output_patch_selftest_328_r2.txt` | 321 | `c2bb7524dc748503` | **r2** captured builder self-test |

---

## Decisions Taken

**D1 — Treat the clause under BOTH density readings (D-1) and (D-2).** (Carried
from r1 unchanged.) The frontier edge and the dispatch conflate the
one-particle-space induced density (D-1, `appH` L3594–3597) with the
cut-relabeling Jacobian density (D-2, `appH` L3657–3659). The package reports the
clause's status under each. *Rejected:* picking one reading (would hide that the
edge's named subject is (D-1) while 327's `W` is (D-2)). *Favours the
derivation:* it localises the gap exactly, so the next package knows which object
to supply data for.

**D2 — Report a CORPUS-ABSENCE claim, not a non-derivability theorem, with the
positive localisation.** (r1 decision D2, **amended in r2 under F1**.) Round 1
called the result "a precise bounded negative" and said the clause "cannot be
derived from the corpus alone: it would require assuming itself". That inference
assumes the decomposition it was proving. Round 2 states only what is proved: the
corpus records no formula for (D-1), no basis, no pairing on the lifted
one-particle space, and no identification of (D-1) with (D-2), so the clause does
not follow from the recorded corpus without (L-1) or (L-2). A strict
non-derivability would need a counter-model or a metatheorem; neither is
constructed, and avenue 2 below is a live route that could supply (L-2) from
corpus data plus standard spectral theory. *Rejected:* (i) the round-1
non-derivability phrasing (overstated, F1); (ii) positing a graph basis and
calling it derived (invention); (iii) claiming the clause is false (it is not a
refutation).

**D3 — Flag the (H1) misattribution; do not adopt it.** (Carried from r1, with
the F7 narrowing added.) The frontier edge calls the symmetry clause "(H1) of the
327 sub-lemma". Per 327 `proposal-r4.md` rows 6/13 and ledger L10029–10035,
L10055, (H1) is `ω_prep` quasi-freeness; the symmetry clause is a *model*
component. Round 2 adds the second narrowing (F7): post-N1 the clause is **not
gating** for the sub-lemma's first-order split, which is stated for every `W` and
whose cancellation rests only on `W` being shared. *Rejected:* silently adopting
the edge's label. This is documentation bookkeeping in an advisory record, not an
author decision, and it changes no status label.

**D4 — No label change, no author decision requested.** (Carried from r1.) No
status, priority or completion label is touched, proposed or requested. No
structural change to the NAMCG core; no scope change making a critical-path
dependency optional. Spacetime and the metric remain emergent.

**D5 — The (D-1) triviality and the reality of (D-2) keep their conditionality
visible.** (Carried from r1.) (D-1)'s `1 + O(ε²)` formula is 325's provenance
(row 11: **input**); the reality of (D-2) rests on Euclidean reality conventions
(row 7: **conditional**). Round 2 sharpens row 11 with a corpus fact the review
pointed out — the corpus records the slice as a graph of first-order height
`−ε(θ₀b)₂` at L3569–3570 — without promoting the row.

**D6 — Apply F4 with a NEW pack, keeping round 1 byte-identical.** (r2 decision.)
The instruction offered either a new file or an in-place update with re-pinning.
I chose a new file `verify_328_r2.py` produced by an anchored builder, because
(a) the gatekeeper re-ran and pinned the r1 pack, so an in-place edit would
invalidate a hash it has already recorded, and (b) the builder plus
`audit_superset_328_r2.py` and `rebuild_check_328_r2.py` make "r2 ⊃ r1, nothing
edited" a machine-checkable claim rather than an assertion. *Rejected:* editing
`verify_328_r1.py` in place (breaks the r1 pin the review records); shipping no
F4 change (the review recommends teeth, and the discriminating instance is cheap
and exact).

**D7 — D5 is retained but relabelled a consistency check, not teeth.** (r2
decision, under F4.) D5's two residuals vanish identically by commutativity, so
it cannot discriminate. Rather than delete it (which would break the r1 ⊂ r2
superset) I keep it and add **D7**, the exact-rational discriminating instance,
plus perturbation **S6**. The proposal now says explicitly which check carries
the teeth.

**D8 — Add the pairing precision note under F3 rather than leaving row 3 at the
review's wording.** (r2 decision.) Row 3 uses the gatekeeper's snippet verbatim.
In the body I add the fuller corpus picture — the symplectic form on `Π` (L2905),
its transport under the Weyl isometry (L3589–3591), and its listing among the
lifted one-particle data (L3663–3665) — because a bare "no pairing on the lifted
one-particle space" is readable as "no pairing anywhere", which L3663–3665
complicates. The note is flagged as an r2 narrowing and explains why it supplies
neither (L-1) nor (L-2). *Rejected:* silently omitting L3663–3665 (a reader
finding it later would read the absence claim as over-stated).

**D9 — Confirm disposition (b) without presuming integration.** (r2 decision.)
The gatekeeper's disposition is conditional on the F1/F2 corrections, which are
applied; I record confirmation and stop. I do not write to `reports/ledger.md`,
consume an ordinal, or ship a payload.

---

## Milestone assessment

**None. Routine.** Fresh assessment against the `MILESTONE.md` triggers, after
the corrections:

- **Trigger 1** (a remaining step derived) — does **not** fire. The named missing
  step (`dC^prep/dε|₀`, the state identification) is neither constructed nor
  computed. The package derives a *one-directional reduction* of the symmetry
  clause and a *corpus-absence* claim. The divergence identity re-derived in §2 is
  already in the corpus (L3657), so it is a consistency confirmation.
- **Trigger 2** (a new no-go ruling out a class) — does **not** fire, and F1
  makes this firmer than in r1: the result is now stated as a corpus-absence
  claim that is explicitly *not* a theorem of non-derivability, *not* a refutation
  and *not* a no-go over any theory class. The frontier itself records "It is NOT
  an accepted bounded no-go, no class bounds it" (`frontier.yaml` L5991), and
  avenues 1–4 below are live routes.
- **Trigger 3** (a merged or accepted claim shown wrong) — does **not** fire. No
  integrated claim is contradicted; the corpus's `div` identity is confirmed. The
  (H1) misattribution and the `rank_reason` overstatement are in an **advisory**
  planning record and in the dispatch, not in accepted manuscript text; 327's row
  10 already carried the qualifier "conditional on the corpus-induced-density
  reading". **No `PRIOR-CLAIM-ERROR`.**
- **Trigger 4** (status / priority / completion change) — does **not** fire. None
  proposed or made.
- **Trigger 5** (structural change to the NAMCG core; scope change making a
  critical-path dependency optional) — does **not** fire. Spacetime and the metric
  remain emergent; no dependency is made optional.

Round 2 **narrowed** two round-1 statements rather than adding a result. Per the
2026-10-14 directive this is **not** a `BREAKTHROUGH`, and none is flagged. The
gatekeeper decides.

---

## Status-label recommendation

**None.** The critical-path set re-derived from `ch17-agenda.tex` L720–752 is
**A, B, C, D1, E, F, G-derived, N**, with H, I and J optional within their stated
scopes. This package touches no label.

Affected labels, if any were to be considered: **none**. Problem A stays
`Status: OPEN`, `Priority: CRITICAL PATH for the matrix-derived label`,
`Completion: PROGRAMME CONDITIONAL`. Sub-problem 1's symmetry clause and STATE
clause stay open. No label edit is made in any file and none is requested.

The pre-existing `D1`/`G-derived` versus `D`/`G` naming discrepancy between
CLAUDE.md rule 1 / Chapter 17 and the problem-ledger appendix is flagged, not
resolved, and is already author-carried.

---

## Author decision needed

**None.** No `RESEARCHER-DECISION` or `AUTHOR-DECISION` flag is open, and none is
created by this round. Review-r1 raised no `RESEARCHER-DECISION`, so there is
nothing to resolve here; the choices it left open (which pack file to extend, and
whether to apply F4) are routine and are decided in "Decisions Taken" D6–D9 in
favour of the derivation route. No structural change to the NAMCG core is
proposed; no scope change making a critical-path dependency optional is proposed.

The (H1) misattribution and the `rank_reason` overstatement (Discrepancy 1) and
the (D-1)/(D-2) conflation (Discrepancy 3) are **documentation discrepancies in
advisory records**, not manuscript text and not author decisions.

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
- **(L-2)** a *constructed real graph basis* on the lifted one-particle space, or
  more weakly a **real structure** (antiunitary conjugation) on it, since
  transpose symmetry is a statement about a real formulation rather than about a
  basis per se — from the commuting spectral data (`appH` L3573–3576: the cut,
  slice coordinate and slice tuple are functions of the one commuting tuple
  `J^Y`, whose spectral projections commute), with recorded reality and
  orthonormality;
- a derived **formula for (D-1)** and/or its **identification with (D-2)**, which
  the corpus does not record.

Supporting steps that remain open behind it: **(H1)** `ω_prep` quasi-freeness
(unproved; the corpus absence); the **dimension** of the lifted one-particle
space; the **shareability** of the density between the two sides; the **gauge-term
identification** at `appH` L2577–2597.

### Ranked avenues (derivation-first, 2026-11-20 directive)

Avenues whose exploration could yield **positive derivation-grade data** for a
named missing step rank first. This round adopts review-r1's re-ranking, which
places the (D-1)/(D-2) resolution above the covariance-side route; I concur,
because the conflation is the load-bearing defect this package exposed and avenue
2 cannot mean anything until the object is fixed.

1. **Derive the formula for (D-1) and/or its relation to (D-2).** The corpus
   records no formula for the one-particle-space density. Deriving it — or proving
   it equals the relabelling Jacobian (D-2), or proving the distinction is
   immaterial at the sub-lemma's order — would resolve the conflation and either
   supply the missing data or show the clause is vacuous-at-order.
   Positive-aimed. **Ranked first by review-r1; adopted.**
2. **Derive the density factor in the restricted lifted covariance.** The object
   327 row 6 records absent and the object the model `P_e = M_e O_e` supplies by
   hand. A derivation of the factor — and of its symmetry — would convert the
   model component into derived data. *It must resolve avenue 1 as a
   precondition*, since it is the same object attacked from the covariance side.
3. **Construct a real graph basis from the commuting spectral data** (`appH`
   L3573–3576), with recorded reality and orthonormality, or — the relaxation
   review-r1 names — a **real structure** on the lifted one-particle space. This
   supplies **(L-2)** directly. Corpus support the round-1 ordering under-weighted
   and now recorded: `appH` L2902 (`Ξ` real antisymmetric), L2905 (`O_ε` real
   orthogonal, preserves `σ`), L3573–3576 (commuting spectral projections),
   L3589–3591 (Weyl isometry transports the constant-block symplectic form),
   L2921–2922 (`P` lifts to an isometry of the cover). Positive-aimed: a
   construction, not a negative. **This is the avenue that a strict
   non-derivability reading would have excluded, and it is why F1's correction
   matters for the route choice, not only for the wording.**
4. **Record the Darboux-class reality conventions.** Promotes row 7 from
   conditional to established. Documentation step, lowest impact, cheap.

**On the record, NOT proposed as the next package** (only plausible outcome is
the same absence claim in a wider class, or invention):

- Extending the absence claim to wider classes (other orders, signatures,
  non-Darboux backgrounds, general non-quadratic states), and in particular
  attempting to upgrade it to a non-derivability theorem without a counter-model.
  The claim is already scoped; widening it adds no derivation-grade data.
- **Positing** a graph basis (or an inner product, or a density formula) and
  calling the result a derivation. This is invention, not derivation.
- Re-minting or re-ranking the frontier edge on the strength of the symmetry
  clause being "a NAMED hypothesis" or "gating": per Discrepancy 1 / F7 it is
  neither, post-N1.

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

- That the symmetry clause is **derived**. It is **not**.
- That the symmetry clause is **not derivable** from the corpus, that it
  **requires** (L-1)+(L-2), or that deriving it "would require assuming itself".
  What is proved is an **absence**: the corpus records no formula for (D-1), no
  basis, no pairing on the lifted one-particle space, and no identification of
  (D-1) with (D-2). A strict non-derivability would need a counter-model, which
  does not exist here. (F1.)
- That the reduction is an **iff**. Only **sufficiency** is proved; the converse
  is explicitly not claimed and could fail (e.g. a real structure rather than a
  globally real basis, or Hermitian rather than transpose symmetry). (F2.)
- That `M_ρ` is **diagonal** in the graph basis, or that its symmetry follows
  from diagonality. `W` is symmetric and **not** diagonal for the pack's own basis
  with a generic multiplier (**D6**). (F2.)
- That transpose symmetry fails in a complex basis **because the basis is
  complex**. It fails because of the **sesquilinear pairing**; a complex basis
  with a bilinear pairing gives a symmetric `W` (**D3b**). (F2.)
- That the corpus records **no pairing anywhere**. It records the symplectic form
  on `Π` (L2905) and its transport (L3589–3591, L3663–3665); what it records
  nowhere is a Hilbert inner product, a density formula or a basis on the lifted
  one-particle space. (F3.)
- That "52" is an occurrence count. It is a **line** count; the substring occurs
  61 times and the word 49 times, and the lift region is 0 under all three
  methods (**A19**). (F5.)
- That Problem A, sub-problem 1, or the STATE clause is closed or advanced.
- That the symmetry clause is **"(H1) of the 327 sub-lemma"**, or that it is
  **gating** for the sub-lemma's first-order split. It is a model component
  (327 row 6) and, post-N1, the split is stated for every `W` and the
  cancellation rests only on `W` being shared (327 rows 11, 21, 22). (F7.)
- That (D-1)'s triviality (`1 + O(ε²)`) is a **corpus** fact (row 11: input, 325's
  formula), or that the reality of (D-2) is a **corpus** fact (row 7:
  convention-conditional).
- That the result **rules out a class** of theories or models, or is a theorem-
  level no-go.
- That the trichotomy lemma **derives the missing step**. It localises the clause
  to (L-1)+(L-2) in one direction; it supplies neither link.
- That `ω_prep` is constructed, or that `ω_lift = ω_prep`. Neither is established.
- That the (D-1)/(D-2) distinction is *resolved*. It is **exposed**; this package
  does not prove they are distinct as operators, only that their first-order
  behaviour differs under the 325 provenance.

**What to re-check.**

1. **The one-directional reduction (§4)** and its three corrections: that (i)
   symmetry comes from commutativity and not from the weighting or from
   diagonality (**D6**, **D7**); that (ii) basis-reality and pairing type are
   distinct hypotheses (**D3b**); and that (iii) **D7** really discriminates —
   check the exact rationals by hand: `T1` symmetric non-diagonal, unweighted
   residual `0`, weighted residual `−124`, equal to `u^T[T1,diag(ρ)]v`;
   `T2 = diag(1/ρ)S` weighted `0`, unweighted `−47/2`; `M_σ` both `0`. Confirm
   that no step asserts the converse.
2. **The corrected headline and row 13**, that they state an absence and not a
   non-derivability, and that the class **established** is attached to the absence
   statement.
3. **Row 3 and the §1 pairing note**, including my r2-added narrowing (L3589–
   3591, L3663–3665). If you prefer row 3 to carry that detail verbatim, it is a
   one-line change and I will make it next round.
4. **The corpus divergence identity (B1–B5)** and the sign convention (forward
   `+`, pullback `−`).
5. **The two-density contrast (E1–E3)** and the provenance-conditionality of
   row 11, including the r2 sharpening from `appH` L3569–3570.
6. **The (H1) flag and the F7 narrowing**: re-read 327 `proposal-r4.md` rows 6,
   11, 13, 15, 21, 22 and ledger L10029–10035, L10051–10055, and confirm that
   the clause is a model component and not gating for the split.
7. **The corpus pins (A1–A19)**, especially **A18**/**A19** (the synonym probe and
   the three counting methods) and the corrected ledger citations L9991,
   L10029–10035, L10051–10052, L10055, L9992–10068.
8. **The self-tests are not vacuous.** The pack has 7 perturbations and 0 dead
   controls; the builder has 4 positive controls; the audit has 5. The audit's own
   controls caught two real defects in the audit script on the first run (a wrong
   docstring-boundary extraction that made `TEXT-subsequence` fail spuriously, and
   a mis-specified status-flip control); both are fixed, and the captured outputs
   are post-fix.
9. **The superset claim**, via `audit_superset_328_r2.py` and
   `rebuild_check_328_r2.py`: r2 ⊃ r1 by check name and status, all 535 r1 code
   lines present in order, and the shipped r2 file byte-identical to an in-memory
   rebuild from the pinned r1 source.

**Tooling.** `payload_kit.py` is **not applied** (no payload, no splice).
`citecheck.py` and `label_index.py` are **not applicable** (no `\cite`, no new
label). No build was run because no candidate bytes exist; if a later round
integrates, the full out-of-repo compile certificate is a precondition and the
integrator must re-verify any anchor against the **working tree**, not `HEAD`.

**No label change** is made or requested. Problem A stays `OPEN` /
`CRITICAL PATH for the matrix-derived label` / `PROGRAMME CONDITIONAL`. Spacetime
and the metric remain emergent.