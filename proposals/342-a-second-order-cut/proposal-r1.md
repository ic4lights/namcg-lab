# Proposal 342-a-second-order-cut, round 1

## Result

The second-order boundary transport of the Darboux-class cut form is derived. For the
relabelling map of the constant-block cut, `F_ε = id + εv₁ + ε²v₂` with `v₁ = θ₀b` and
`v₂ = h` the first- and second-order symbols of the 340 remainder, and the relabelled
region `R_ε = F_ε^{-1}(R) = {y : y + εv₁(y) + ε²v₂(y) ∈ R}`, the cut form

```
⟨φ, 1_{R_ε} ψ⟩ = ⟨φ, 1_R ψ⟩ − ε ∫_{∂R} (v₁·n) μ dσ + ε² ∫_{∂R} B₂ dσ + O(ε³),
B₂ = W·n = ½(v₁·n)(v₁·∇μ) + [½((v₁·∇)v₁)·n − (v₂·n) + ½(v₁·n)(div v₁)] μ,
W = ½ v₁(v₁·∇μ) + μ[½(v₁·∇)v₁ − v₂ + ½ v₁ div v₁],   μ = φ̄ψ,
```

is established: the `ε` coefficient is exactly the corpus first-order boundary transport
of item (ii) (`v₁ = θ₀b`), unchanged, and the `ε²` coefficient is new and consumes
`v₂ = h`. The derivation pulls the integral back to `R` by `G_ε = F_ε^{-1} = id + εu₁ + ε²u₂`,
`u₁ = −v₁`, `u₂ = (v₁·∇)v₁ − v₂`; the `ε²` integrand is the divergence `div W`, and the
divergence theorem converts it to the boundary density `B₂ = W·n`. The difference
`1_{R_ε} − 1_R` is supported within `ε‖v₁‖_∞ + ε²‖v₂‖_∞ + O(ε³)` of `∂R`.

This is a **bounded sub-lemma**. It extends the relabelling / boundary-transport content of
the cut form only. It does **not** extend the momenta, the state, the centre or the
Presentation-A algebra of `def:rhoD` beyond first order; it does **not** derive the
`O(ε³)` symbol; it does **not** derive `ass:dictionary`; it does **not** address the
identification sub-problem. Problem A remains OPEN.

## Target and status

- **Problem.** A (infrared dictionary, `sec:status-A`; Assumption `ass:dictionary`).
- **Exact current status (problem-ledger appendix, appH L15-24, read live):** "Status:
  OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME
  CONDITIONAL." Target: "the Problem~A item of Section~\ref{sec:ch17-done}:
  Assumption~\ref{ass:dictionary} derived, or the chains of the other critical-path
  problems re-derived without invoking it. Neither is achieved; the general
  matrix-to-modular map, a sub-problem of the second for the chains that use the algebra
  of Definition~\ref{def:rhoD}, remains unproved."
- **Chapter 17 criterion (ch17-agenda L387-409, read live):** Problem A is OPEN, CRITICAL
  PATH; for the chains using the Presentation-A algebra this includes "constructing that
  algebra on nonconstant backgrounds and identifying its modular Hamiltonian from matrix
  data ...; neither step derives Assumption~\ref{ass:dictionary}."
- **Dispatch target.** Frontier `next_1` (chain 4, Problem A), the second-order cut,
  re-pinned to proposal ID 342 / ledger ordinal 239 (ledger L11147: "Next free ledger
  ordinal 239; next proposal ID 342"). It is avenue 1 of the 341 granting review, quoted
  at ledger L11143 and frontier `post341_seven_avenues`: "the operator identity derived
  here is the direct input to the boundary-transport formula at appH L3577-3588, which is
  first order and gates missing step (i), which in turn gates Problem G-derived."
- **Gate it serves (appH L10277-10278, read live):** G-derived Missing step (i) asks for a
  derivation of the identification between a Presentation-A boundary cut and `∂M`; the
  Presentation-A algebra "is constructed on nonconstant backgrounds only at first order in
  the background gradient within the Darboux class, and that construction reaches neither
  the state prepared by the background dynamics, nor general non-Darboux backgrounds, nor
  orders beyond the first, nor the identification sub-problem"; the paragraph closes
  "Missing step (i) is gated by Problem~A; the supplies it requires are not available
  within the current core."
- **Classification.** The second-order cut itself is **DERIVED** (a bounded sub-lemma, one
  order of one ingredient). Problem A and Missing step (i) remain **PROGRAMME
  CONDITIONAL / OPEN**. The result is derivation-grade data for the "orders beyond the
  first" clause of route (b) sub-problem 1, restricted to the cut's boundary transport; it
  does not release the G-derived gate.

## Source reading

**digest + targeted reads.** `make_digest.py --check` printed `DIGEST CURRENT`, but on this
permanently-dirty tree that is weak evidence (the frontier post-341 pass recorded
`DIGEST STALE` against a different head and did not rely on it). Every anchor relied on
below was re-hashed and re-read from live bytes, not inherited from the digest.

- `chapters/appH-microscopic-proofs.tex` re-hashed live: sha1
  `acc516e794a51139d61d240848982612eb60e75d`, 1,835,788 B, 11,159 CRLF pairs, 0 bare LF,
  no BOM — byte-identical to the post-341 pin. Passages read in full: L12-24 (Problem A
  ledger label); L2223-2296 (Jordan-cut / Darboux structural identity, `1_{σ^{-1}(R)}(J^Y)`
  at L2289); L2448-2501 (replica-data `(𝓙−ℳ)_f`, closed form exact for deg f ≤ 3);
  L3557-3634 (Darboux-class constant-block restriction lift; **item (ii) Cut, L3577-3588**,
  the first-order boundary transport this proposal extends); L3636-3700 (orbit covariance,
  `div(θ₀b) = ½θ₀F`); L3702-3780 (340 second-order symbol remainder, `σ^μ = y^μ + ε(θ₀b)^μ
  + ε²h^μ`, `h^μ` closed form, slice height); L3782-3841 (341 operator identity);
  L3843-3876 (Problem A Missing step, routes (a)/(b)); L10277-10278 (G-derived Missing
  step (i) gating paragraph).
- `chapters/ch17-agenda.tex` L387-409 (Problem A criterion) and L710-752 (critical-path set
  A, B, C, D1, E, F, G-derived, N; H, I, J optional) — read live.
- `reports/ledger.md` L11127-11147 (341 record: claim, integrated change, ranked open
  avenues, counters, next-free-ordinal) — read in full.
- `reports/graph/frontier.yaml` `generated`, `post341_bookkeeping`,
  `recommended_dispatch_post341` (`next_1`, `gate_2_problem_G_item_i`,
  `post341_seven_avenues`, `next_proposal_id_post341`) — read live.
- `proposals/341-a-second-order-operator-identity/` (proposal, review-r1 avenue 1, generator
  pattern) — read for scope and the anchor/closer convention.
- No file was unreadable. No `chapters/`, `bib/`, `reports/`, `MILESTONE.md` file was
  modified (this is a proposal-only package; the manuscript change is a proposed payload,
  not applied).

## Research and reasoning

### The object

Item (ii) (appH L3577-3588) defines the cut as `1_{σ^{-1}(R)}(J^Y)`, "the constant-block
cut with the region relabelled by the symbol," and gives its first-order form derivative

```
d/dε ⟨φ, 1_{R_ε} ψ⟩|_{ε=0} = −∫_{∂R} (θ₀b·n) φ̄ψ dσ,   R_ε = {y : y + εθ₀b(y) ∈ R}.
```

The 340 paragraph (appH L3702-3780) determines the symbol to second order,
`σ^μ = y^μ + ε(θ₀b)^μ + ε²h^μ + O(ε³)`. Writing `v₁ = θ₀b`, `v₂ = h`, the relabelled region
to second order is `R_ε = σ^{-1}(R) = {y : F_ε(y) ∈ R}` with `F_ε = id + εv₁ + ε²v₂`. The
cut form is `⟨φ,1_{R_ε}ψ⟩ = ∫_{R_ε} μ dy`, `μ = φ̄ψ`.

### Assumptions (explicit)

- **(A1) Flat Weyl spectral measure.** `⟨φ,1_{R_ε}(J^Y)ψ⟩ = ∫_{R_ε} μ dy`. The corpus records that `J^Y_μ` acts as multiplication by the coordinate `y^μ` (appH L2282), so `1_{R_ε}(J^Y)` is multiplication by `1_{R_ε}(y)`; this is the same setting under which item (ii) (appH L3577-3588) derives its first-order transport (the corpus first-order
  formula has no extra density), so it is a **consumed corpus structural record**, not
  re-derived here. Classification: established relative to the corpus record.
- **(A2) Invertibility of `F_ε`.** `G_ε = F_ε^{-1}` exists and the pullback is valid for
  `ε` small and `v₁, v₂` smooth with `I + ε∇v₁ + ε²∇v₂` invertible on the region — the same
  implicit-function regime item (i) uses for the slice. Classification: conditional on the
  regime (ε small, smooth profile); standard.
- **(A3) Region/regularity.** `R` is a region with piecewise-smooth boundary and `μ` is
  smooth enough for the divergence theorem. Classification: input/scoping.

### Derivation

1. **Pullback.** With `x = F_ε(y)`, `y = G_ε(x)`, `∫_{R_ε} μ dy = ∫_R μ(G_ε) det∇G_ε dx`.
   The inverse map expands as `G_ε = id + εu₁ + ε²u₂ + O(ε³)` with `u₁ = −v₁` and
   `u₂ = (v₁·∇)v₁ − v₂` (obtained by solving `F_ε(G_ε(x)) = x` order by order; verified).
2. **Expand the integrand.** `μ(G_ε)det∇G_ε = μ + ε[(∇μ)·u₁ + μ div u₁] + ε² I₂ + O(ε³)`.
   The `ε¹` coefficient is `(∇μ)·(−v₁) + μ div(−v₁) = −div(μv₁)`.
3. **Divergence identity (the new content).** The `ε²` integrand is a divergence,
   `I₂ = div W`, with
   `W = ½v₁(v₁·∇μ) + μ[½(v₁·∇)v₁ − v₂ + ½v₁ div v₁]`.
   This is verified symbolically in 2, 3 and 4 dimensions (Section A of the verify pack),
   using the auxiliary identity `div[(v₁·∇)v₁] = tr((∇v₁)²) + (v₁·∇)(div v₁)` (Section A2).
4. **Divergence theorem.** `∫_R div(μv₁) = ∫_{∂R}(μv₁·n)` and `∫_R div W = ∫_{∂R} W·n`.
5. **Result.** Collecting orders,
   `⟨φ,1_{R_ε}ψ⟩ = ⟨φ,1_Rψ⟩ − ε∫_{∂R}(v₁·n)μ dσ + ε²∫_{∂R} B₂ dσ + O(ε³)` with
   `B₂ = W·n = ½(v₁·n)(v₁·∇μ) + [½((v₁·∇)v₁)·n − (v₂·n) + ½(v₁·n)div v₁]μ`.
6. **Consistency.** The `ε` coefficient `−∫_{∂R}(v₁·n)μ dσ` is item (ii)'s first-order
   transport with `v₁ = θ₀b` (verified non-vacuously: the `ε¹` pullback coefficient equals
   `−div(μv₁)` and is independent of `v₂`, Section B). The `ε²` coefficient is new.
7. **Support layer.** `1_{R_ε} − 1_R` vanishes outside
   `ε‖v₁‖_∞ + ε²‖v₂‖_∞ + O(ε³)` of `∂R` (the displacement bound), verified numerically for
   a concrete flow (Section E), sharpening item (ii)'s `ε‖θ₀b‖_∞`.

### Relation to 340 and 341 (stated precisely, to avoid over- or under-claiming)

The boundary transport consumes the **second-order symbol** `σ` of 340 (`v₁ = θ₀b`,
`v₂ = h`) through the relabelled region `R_ε = σ^{-1}(R)` and the flat Weyl spectral
measure (A1). The computational steps invoke `σ` and the spectral measure; they do **not**
invoke the Moyal-remainder operator `(𝓙−ℳ)_σ` of 341 as an input. The 341 operator identity
`J^X_μ − J'_μ = ε(𝓙−ℳ)_{(θ₀b)^μ} + ε²(𝓙−ℳ)_{h^μ} + O(ε³)` records the **same** second-order
symbol data at the operator level. The 341 gatekeeper named 341 "the direct input" to this
step; the precise relation is that the second-order cut is the **cut-level realization** of
the second-order symbol data that 340 establishes at the symbol level and 341 confirms at
the operator level — the step that "converts a symbol/operator datum into the cut
construction" in the review's words. The payload states this as "the same data the operator
identity of the preceding paragraph records at the operator level," not as a computational
dependency on 341.

### Comparison with the original target

The original target (route (b) sub-problem 1) is to construct the Presentation-A algebra of
`def:rhoD` on nonconstant backgrounds "with its slice, canonical momenta, state and centre."
The second-order cut extends the **cut's boundary transport** to second order — one
ingredient, one order. It does not construct the momenta, state or centre beyond first
order (that is avenue 2 / frontier `next_2`), does not derive `ass:dictionary`, and does
not perform the cut/`∂M` identification. It is a bounded piece of the "orders beyond the
first" clause, not the target.

### Literature

No new citations. The step is corpus-internal (a boundary-transport computation on the
Darboux-class lift). The SME scout reports (`reports/sme-scout-*.md`) were checked and
offer no route to this object; nothing external is imported. Classification of the
derivation: self-contained within the corpus records (item (ii), 340, 341).

## Claim classification

| Claim | Class |
|---|---|
| Second-order boundary-transport expansion; `B₂ = W·n`; `W` formula | **Established derivation** (symbolic div identity 2D/3D/4D + 7 exact disc Taylor-coefficient checks + teeth) |
| Divergence identity `I₂ = div W`; auxiliary `div[(v₁·∇)v₁] = tr((∇v₁)²) + (v₁·∇)(div v₁)` | **Established derivation** |
| `ε¹` coefficient = corpus first-order transport, independent of `v₂` | **Established derivation** (non-vacuous consistency, Section B) |
| Flat Weyl spectral measure (A1) | **Established relative to corpus record** (item (ii) setting; consumed, not re-derived) |
| Invertibility of `F_ε` for ε small / smooth profile (A2) | **Conditional** on the regime (implicit-function, as item (i)) |
| Support-layer bound `ε‖v₁‖_∞ + ε²‖v₂‖_∞ + O(ε³)` | **Established** (general displacement bound; numerically verified on a concrete flow) |
| Consumes `v₂ = h` from 340; same symbol data as 341 at operator level | **Established** scoping statement (340, 341 integrated) |
| Momenta/state/centre/algebra not extended; `O(ε³)` symbol not derived; `ass:dictionary` not derived; identification not addressed | **Established** scoping statement |
| Advances the "orders beyond first" clause for the cut ingredient; does not release the G-derived Missing-step-(i) gate | **Established** scoping statement (consistent with appH L10277-10278) |
| Problem A remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL | **Status statement** (no label change) |

## Proposed changes

**One file, one additive paragraph.** `chapters/appH-microscopic-proofs.tex`.

- **Insertion anchor** (payload is spliced immediately **before** this unique two-line
  anchor; the stem `\paragraph{Missing step.}` alone occurs nine times, so the two-line
  form is the unique key). Verified to occur exactly once, at PRE line 3843, preceded by a
  CRLF blank line:

  ```latex
  \paragraph{Missing step.}
  Either route of the Problem~A item of Section~\ref{sec:ch17-done}:
  ```

- **Placement rationale.** The paragraph consumes the 340 second-order symbol and is the
  cut-level counterpart of 341, so it is placed after the 341 operator-identity paragraph
  (ends L3841) and before the Problem A Missing-step block (L3843). Item (ii) (L3577-3588)
  sits before the insertion point and is unchanged.

- **What is kept.** Everything else is unchanged; the insertion is purely additive
  (`POST = PRE + INS` exactly). The 340 paragraph (L3702-3780), the 341 paragraph
  (L3782-3841), the Missing-step block (L3843-3876) and item (ii) (L3577-3588) are untouched.

- **No stale passages elsewhere.** This is additive. In particular the 340/341 statements
  "the cut, the momenta, the state and the centre are not extended beyond first order **by
  this computation**" (appH L3774-3776, L3835-3837) are scoped to their own computations and
  remain correct; the new paragraph is a distinct boundary-transport computation and is
  self-scoped. No edit to those passages is proposed.

- **Payload** (`payload_src_342_r1.tex`, fenced verbatim; CRLF-normalized by the kit):

```latex
\paragraph{The second-order cut of the Darboux-class lift (derived; bounded).}
Keep the notation of the paragraph on the second-order symbol remainder of the
Darboux-class lift: \(v_1=\theta_0 b\) and \(v_2=h\) are the first- and second-order
symbols, so that \(\sigma^\mu=y^\mu+\epsilon v_1^\mu+\epsilon^2 v_2^\mu+O(\epsilon^3)\),
and the cut of item (ii) of the constant-block restriction lift is
\(1_{\sigma^{-1}(R)}(J^Y)\), the constant-block cut with the region relabelled by the
symbol. The relabelled region to second order is
\(R_\epsilon=\{y:\,y+\epsilon v_1(y)+\epsilon^2 v_2(y)\in R\}\), and its cut form is
\(\langle\phi,1_{R_\epsilon}\psi\rangle=\int_{R_\epsilon}\mu\,dy\) with
\(\mu=\bar\phi\psi\). Pulling back to \(R\) by
\(G_\epsilon=\mathrm{id}+\epsilon u_1+\epsilon^2 u_2+O(\epsilon^3)\), the inverse map
with \(u_1=-v_1\) and \(u_2=(v_1\cdot\nabla)v_1-v_2\), the \(\epsilon\)- and
\(\epsilon^2\)-coefficients of \(\mu(G_\epsilon)\det\nabla G_\epsilon\) are
\(-\operatorname{div}(\mu v_1)\) and \(\operatorname{div}W\) with
\[
  W=\tfrac12 v_1(v_1\cdot\nabla\mu)+\mu\bigl[\tfrac12(v_1\cdot\nabla)v_1-v_2+\tfrac12 v_1\operatorname{div}v_1\bigr].
\]
The divergence theorem then gives the second-order boundary transport of the cut form,
\[
  \bigl\langle\phi,1_{R_\epsilon}\psi\big\rangle
  =\bigl\langle\phi,1_R\psi\big\rangle
   -\epsilon\int_{\partial R}(v_1\cdot n)\,\mu\,d\sigma
   +\epsilon^2\int_{\partial R}B_2\,d\sigma+O(\epsilon^3),
\]
\[
\begin{aligned}
  B_2&=W\cdot n=\tfrac12(v_1\cdot n)(v_1\cdot\nabla\mu)\\
  &\quad+\bigl[\tfrac12((v_1\cdot\nabla)v_1)\cdot n-(v_2\cdot n)
   +\tfrac12(v_1\cdot n)\operatorname{div}v_1\bigr]\mu ,
\end{aligned}
\]
with \(n\) the outward normal. The \(\epsilon\) coefficient is the first-order boundary
transport of item (ii), unchanged; the \(\epsilon^2\) coefficient is new and consumes the
second-order symbol \(v_2=h\), the same data the operator identity of the preceding
paragraph records at the operator level. The difference \(1_{R_\epsilon}-1_R\) is
supported within \(\epsilon\lVert v_1\rVert_\infty+\epsilon^2\lVert v_2\rVert_\infty+O(\epsilon^3)\)
of \(\partial R\). These extend the relabelling and boundary-transport content of the cut
form only: the Presentation-A algebra of Definition~\ref{def:rhoD}, the momenta, the state
and the centre are not extended beyond first order, the order-\(\epsilon^3\) symbol is not
derived, Assumption~\ref{ass:dictionary} is not derived, and the identification
sub-problem is not addressed. This second-order cut determination leaves Problem~A OPEN,
CRITICAL PATH for the matrix-derived label, and its completion PROGRAMME CONDITIONAL.
```

- **Scoped status sentence** (closes the paragraph, once): "This second-order cut
  determination leaves Problem~A OPEN, CRITICAL PATH for the matrix-derived label, and its
  completion PROGRAMME CONDITIONAL."

## Verification scripts

All scripts and saved outputs are in `proposals/342-a-second-order-cut/`.

### `verify_342_r1.py` (sympy) — 31 checks, 0 failures, exit 0

Saved output: `output_verify_342_r1.txt`. Sections:
- **A** symbolic divergence identity `I₂ − div W = 0` in 2D, 3D, 4D (generic `v₁, v₂, μ`),
  plus the auxiliary identity `div[(v₁·∇)v₁] − tr((∇v₁)²) − (v₁·∇)(div v₁) = 0`.
- **B** first-order consistency, **non-vacuous**: builds the full pullback
  `μ(G_ε)det∇G_ε` with `v₂` present through `u₂`, extracts the `ε¹` coefficient and checks
  it equals `−div(μv₁)` and contains no `v₂`; a control checks the `ε²` coefficient *does*
  contain `v₂` (so the independence test fires).
- **C** seven exact independent disc checks (C1-C7): for flows whose relabelled region is a
  shifted/scaled disc, the Taylor coefficients of `∫_{R_ε}μ` computed from **closed-form disc
  moments** (no transport algebra) agree with the boundary formula at `ε¹` and `ε²`. Covers
  constant flow, radial flow, radial+constant-`v₂`, `v₂`-only, and `μ ∈ {1, Y₁, Y₁²}`.
- **D** teeth that fire: dropping advection / divergence / acceleration term, flipping or
  dropping the `v₂` term, and a wrong first-order sign each break a covered exact case
  (D1-D6); D7/D8 sanity confirms the correct values match.
- **E** support-layer bound (numerical, `v₁=(1,0)`, `v₂=(0,1)`, `ε=0.05`): no disagreement
  outside the layer (E1) and disagreement occurs inside it (E2, sharpness).
- **F** coverage manifest (3 dims, 5 flows, 3 test functions, 7 disc cases, 6 teeth).

**Reproduction pack:**
```
python -I proposals/342-a-second-order-cut/verify_342_r1.py
```
Expected final line: `ALL CHECKS PASSED (31)`, exit code `0`. Invariant outputs to check:
Section A residuals `0`; Section B `B1/B2/B2-control` ok; Section C all `c1`/`c2` match the
exact disc moments (e.g. C2 radial `μ=Y₁²`: `c₁ = −πR0⁴`, `c₂ = (5/2)πR0⁴`); Section D
teeth all fire (`!= 0` / `> 0`).

### `make_payload_342_r1.py` (generator) — GENERATE OK

Pins PRE by sha1/length, runs `pk.selftest()`, normalizes the payload to CRLF, checks
backslash-survival, runs `check_payload` (guards + 22 injected positive controls, all
FIRED), splices with `pk.splice_before`, and writes the spliced file.

**Reproduction pack:**
```
python -I proposals/342-a-second-order-cut/make_payload_342_r1.py
```
Expected invariant outputs:
- `SELFTEST PASS (23 positive controls fired; ...)`
- `PRE sha1 acc516e794a51139d61d240848982612eb60e75d  1835788 B  -- pin OK`
- `anchor unique; PRE line 3843; preceded by blank line`
- `INS sha1 abdf69e1aed98c64f8dba75e455bbe2a4036279a  2695 B  CRLF=43`
- `payload guards: CLEAN` and every `CTRL-* FIRED` (22 controls)
- `PRE 1835788 B`, `INS 2695 B`, `POST sha1 e3f7549eb2f5ee9b3bf5e27c771168937a14c566  1838483 B`
  with `POST = PRE + INS` exactly (1835788 + 2695 = 1838483)
- `GENERATE OK`

Spliced file written: `appH-spliced-342-r1.tex` (1,838,483 B).

### Compile certificate — CERT PASS

**Reproduction pack** (scratch dir must be outside the repository):
```
python -I scripts/payload_kit.py cert C:/Users/redgi/AppData/Local/Temp/namcg-cert-342 \
  chapters/appH-microscopic-proofs.tex=proposals/342-a-second-order-cut/appH-spliced-342-r1.tex \
  --probe "boundary transport of the cut form"
```
Saved output: `output_cert_342_r1.txt`. Expected invariant outputs:
- `sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]`
- `undefined citations: 0, undefined references: 0, multiply defined: 0`
- `Overfull hbox: total 1, > 2.0pt 0, max 0.245pt` (the single box is pre-existing and far
  below the 2 pt fail threshold; **no box above 2 pt is added**)
- `probe 'boundary transport of the cut form': 1` (the paragraph renders in the PDF)
- `git diff --check rc=0, 0 lines`; control (trailing space) `rc=2 -> FIRED`
- `CERT PASS`

Right-margin discipline: the certificate confirms no Overfull `\hbox` above 2 pt; the widest
new display (`B₂`) is set as `\[ \begin{aligned} ... \end{aligned} \]` (corpus convention,
15 `aligned` in appH) and the support-layer inline math is 79 bytes (< the 90-byte guard).

## Decisions Taken

1. **Notation `v₁ = θ₀b`, `v₂ = h`.** Introduced as explicit shorthand inside the paragraph
   (defined on first use) to keep the second-order formulas within the margin. *Rejected:*
   writing `θ₀b` and `h` directly throughout — wider, higher Overfull risk, and `((θ₀b·∇)θ₀b)`
   is awkward. The shorthand is local and self-contained.
2. **`B₂` in structured form**, `½(v₁·n)(v₁·∇μ) + [½((v₁·∇)v₁)·n − (v₂·n) + ½(v₁·n)div v₁]μ`,
   matching the verified formula and the teeth (D1-D3 drop advection/divergence/acceleration;
   D4-D5 flip/drop `v₂`). *Rejected:* the algebraically equal compact form
   `½(v₁·n)div(μv₁) + μ[½((v₁·∇)v₁)·n − (v₂·n)]`, which hides the advection/divergence
   structure the verification isolates.
3. **Multi-line display convention.** `B₂` (the widest) uses `\[ \begin{aligned}...\end{aligned} \]`
   (the corpus convention; `align*` is unused in appH). `W` and the main expansion use
   `\[...\]`. *Rejected:* `align*`/`align` with `\notag` (corpus uses `aligned` inside `\[...\]`).
4. **Insertion point.** Before the unique two-line Missing-step anchor (after 341), because
   the paragraph consumes the 340 second-order symbol and is the cut-level counterpart of
   341. *Rejected:* anchoring immediately after item (ii) — item (ii) is mid-paragraph and
   the second-order symbol it would consume (340) is not yet defined there.
5. **No citation.** The step is corpus-internal; the SME scout offers no route. *Rejected:*
   importing an external boundary-transport/reference to the Moyal calculus — none applies to
   this Darboux-class cut object, and inventing/forcing a citation would violate the rules.
6. **Honest relation to 341.** The payload says the cut transport consumes "the same data
   the operator identity ... records at the operator level," not that it uses 341 as a
   computational input. *Rejected:* claiming 341 is a direct input to the computation — the
   derivation uses the 340 symbol and the Weyl spectral measure, not the `(𝓙−ℳ)_σ` operator;
   over-claiming the dependency would be inaccurate.
7. **No closure, no label change.** The paragraph is scoped and closes with the existing
   OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL status. *Rejected:* any stronger status —
   this is a bounded sub-lemma, not a derivation of `ass:dictionary` or the algebra.

## Milestone assessment

**Routine — no MILESTONE.md trigger applies.**

- Trigger 1 (derives an important remaining step for a Chapter 17 problem): the result is a
  **bounded sub-lemma** — the second-order boundary transport of one ingredient (the cut) of
  route (b) sub-problem 1, at one order. It does not derive `ass:dictionary`, does not
  construct the Presentation-A algebra (momenta/state/centre remain first order), and does
  not perform the cut/`∂M` identification. It is genuine derivation-grade progress on a
  named frontier target but falls short of "an important remaining step."
- Trigger 2 (new no-go): N/A — this is a positive derivation.
- Trigger 3 (a merged/accepted claim is wrong): N/A — no existing claim is contradicted; the
  340/341 "not extended ... by this computation" statements are scoped and remain correct.
- Trigger 4 (status/priority/completion change): none proposed.
- Trigger 5 (structural core change / scope change making a dependency optional): none.

The gatekeeper makes the final milestone call.

## Status-label recommendation

**No label change.** Problem A remains `OPEN` / `CRITICAL PATH for the matrix-derived label`
/ `PROGRAMME CONDITIONAL` (appH L15-24); G-derived remains open and PROGRAMME CONDITIONAL
(appH L10275, L10278). The critical-path set from ch17 L710-752 (A, B, C, D1, E, F,
G-derived, N) is unchanged. The second-order cut is a bounded positive on one ingredient of
one order; it does not alter any status, priority or completion classification.

## Author decision needed

**None.** This is a bounded derivation within the NAMCG core; it changes no definition,
assumption, scope statement or status label, makes no critical-path dependency optional, and
keeps spacetime emergent. No structural or author-gated choice arises.

## Remaining open step

To close the original Problem A target (route (b) sub-problem 1), the following remain open
beyond this bounded sub-lemma:

1. **Momenta, state, centre to second order and beyond** (avenue 2 / frontier `next_2`):
   the other half of route (b) sub-problem 1; the algebra cannot be called constructed
   without it.
2. **The `O(ε³)` symbol** (third-order remainder; avenue 6): the expansion here stops at
   `ε²` because the third-order symbol is not derived.
3. **The Presentation-A algebra of `def:rhoD` beyond first order** on nonconstant
   backgrounds, with slice, canonical momenta, state and centre, as an algebra (not only the
   cut form's transport).
4. **The identification sub-problem / route (a):** deriving `ass:dictionary` from the matrix
   model, or the error-controlled identification of the Presentation-A boundary cut with
   `∂M` under which the cut entropy becomes the local density `eq:Sent-exp` — the actual
   Problem A target and the largest remaining step (avenue 7).

The G-derived Missing-step (i) gate (appH L10277-10278) therefore **stands**: "Missing step
(i) is gated by Problem~A; the supplies it requires are not available within the current
core." This result moves the "orders beyond the first" deficit for the cut ingredient only;
the state-prepared-by-dynamics, general-non-Darboux-background and identification deficits
are untouched.

## Special instructions for the gatekeeper

- **Scope limits — what must NOT be asserted.** The paragraph extends only the
  relabelling / boundary-transport content of the cut **form**. Do not read it as extending
  the momenta, state, centre or the Presentation-A algebra beyond first order, as deriving
  the `O(ε³)` symbol, as deriving `ass:dictionary`, as performing the cut/`∂M` identification,
  or as closing anything in Problem A or G-derived Missing step (i). The closer and the
  scope sentence in the payload are the binding statement.
- **Re-derive the central identity.** The load-bearing step is `I₂ = div W` with
  `W = ½v₁(v₁·∇μ) + μ[½(v₁·∇)v₁ − v₂ + ½v₁ div v₁]` and `B₂ = W·n`. Re-derivable by hand or
  from `verify_342_r1.py` Section A (symbolic, 2D/3D/4D). The `ε²` integrand `I₂` comes from
  `μ(G_ε)det∇G_ε` with `u₁ = −v₁`, `u₂ = (v₁·∇)v₁ − v₂`.
- **Check the independent disc cases.** Section C uses closed-form disc moments only (no
  transport algebra); C2 (radial, `μ=Y₁²`) gives `c₁ = −πR0⁴`, `c₂ = (5/2)πR0⁴`; C3
  (radial+`v₂`, `μ=Y₁`) gives `c₂ = −πc₁R0²`, which isolates the `−(v₂·n)` term. Confirm the
  teeth D1-D6 actually fire (a dropped/flipped term must break a covered case).
- **Consistency with item (ii).** The `ε` coefficient must equal the corpus first-order
  transport with `v₁ = θ₀b` (Section B, non-vacuous). Confirm the payload's first-order term
  matches appH L3582-3588 exactly.
- **No contradiction with 340/341.** Verify that the new paragraph does not contradict the
  340/341 statements "the cut ... not extended beyond first order **by this computation**"
  (appH L3774-3776, L3835-3837). Those are scoped to their own computations; the new
  paragraph is a distinct boundary-transport computation and is self-scoped. If you read a
  residual tension, narrow the new paragraph's scope sentence rather than editing 340/341.
- **Byte accounting.** `POST = PRE + INS` exactly (1835788 + 2695 = 1838483); anchor unique
  (two-line form; the stem alone occurs nine times); anchor preceded by a CRLF blank line;
  payload pure CRLF, UTF-8 without BOM, no process language; compile certificate CERT PASS
  with no Overfull `\hbox` above 2 pt.
- **Relation to 341.** Confirm the payload's phrasing ("the same data the operator identity
  ... records at the operator level") is accurate and does not over-claim a computational
  dependency on 341's `(𝓙−ℳ)_σ`.