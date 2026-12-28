# Proposal 307-a-quartic-slice-positivity, round 1 (proposed ordinal 220)

## Result

Target: avenue (1) "h2" of item 219, rotation positivity beyond the Gaussian order. The outcome has three tiers. Problem A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. Nothing is closed.

**Tier 1: exact derivations (any order, or first order as stated)**

1. **Symmetrization lemma (positive, all orders).**
   - Setting:
     - `R` is the inner π-rotation `Ad e^{iπQ_a}`. On symbols it is `x ↦ R̄x`, the π-rotation of the (x¹,x²) plane about the edge.
     - `ϱ` is item 219's partial transpose, `x² ↦ −x²`.
     - `σ₁ := R∘ϱ` acts as `x¹ ↦ 2a − x¹`.
     - All three are commuting, linear, matrix-defined involutions.
   - Statement: for every `R`-invariant measure μ, and all `ϱ`-invariant functionals F, G,
     `∫ conj(F∘R) G dμ = ∫ conj(F∘σ₁) G dμ_s`, where `μ_s = ½(μ + σ₁_*μ)`.
   - Consequence: rotation positivity on ϱ-invariant data of the closed half-space x¹ ≥ a is **equivalent** to ordinary reflection positivity, with the det −1 reflection σ₁, of the σ₁-invariant measure μ_s. That class contains all time-zero (slice) functionals in R_a.
   - So item 219's det +1 obstruction does not reach this class. Its lemma needs test functions odd under ϱ.
   - For the quartic weight, `μ_s ∝ e^{−S₂−V₊} cosh V₋`. Only V₊ enters at first order.
2. **Parity split of the commutator square (exact).**
   - σ₁ maps `⋆_Θ` to the product with θ₁ reversed. So V₊ is the mean of V over the two relative block orientations.
   - The four-leg form of V₋ vanishes when the legs' (x³,x⁴) momenta are parallel.
   - In the (1,2) sector, σ₁ is an anti-automorphism and V is σ₁-invariant.
3. **Two-point function at first order (one-loop tadpole of ‖[u,v]‖², positive at m = 0).**
   - The self-energy is `M = E[ad_v²] = 2c − 2k∗`. Here c is the planar coincident value (local and divergent), and k is the nonplanar kernel
     `k(w) = κ C̃(Θ⁻¹w) = κ'/(|w|² + m²)`.
     This is the momentum-space covariance read in position space: UV/IR duality.
   - The cross-edge part of the induced action is of positive type iff k is reflection positive.
   - **At m = 0**, k ∝ 1/|w|², which is the 4D massless covariance and is reflection positive. The Dyson-resummed first-order two-point function is therefore σ₁-reflection positive, and its rotation form is positive on ϱ-invariant data.
   - **At m > 0**, 1/(r² + m²) is not completely monotone. On OS-null vectors of the Gaussian form (Dirichlet fluctuations), the first-order term takes negative values, so rotation positivity fails at first order on that class.

**Tier 2: exact within each finite regularisation (bounded obstruction)**

4. **The four-leg vertex does not split across the edge.**
   - Model: a fuzzy torus of odd order N in place of (X¹,X²). `R` is the parity conjugation and `ϱ` the transpose; both are exact symmetries of V.
   - The Gaussian is the symbol-lattice Laplacian with one bond line removed, which makes it exactly Markov and σ₁-reflection positive.
   - Test: the first-order Gram on OS-null products `u_D(f) v_D(h)` is **indefinite**. 1/9 to 1/2 of its eigenvalues are negative.
     - This holds for ϱ-invariant families, including sources on the time-zero slice.
     - It holds for every N, mass and family tested.
   - Controls:
     - a site-local vertex gives exactly 0;
     - a positive-type cross vertex gives a PSD form;
     - an antiferro cross vertex gives an NSD form.
   - At the Poisson order the term vanishes. The obstruction comes from the star-product shifts by θ₁ times the x²-momenta, which carry the legs across x¹ = a.
   - With parallel transverse momenta the same 2D form arises with the transverse momentum acting as a mass. So the obstruction persists at bare m = 0.

**Tier 3: numerical as to the continuum constant block**

5. **The negativity persists at fixed θ₁ for N = 21…41.**
   - Ratio λ_min/λ_max: −0.2 to −0.75 off the slice; −10⁻² to −10⁻¹ on the slice.
   - It also persists for masses 0.7 to 1.5 (units θ₁^{-1/2}) and for sources up to 3√θ₁ from the edge.

**Not decided.**

6. **Functionals of the time-zero data in R_a alone** (the strict slice marginal).
   - Here the Gaussian rotation form is positive definite: Laplace injectivity of the K₀ representation, extended to the higher chaoses by tensor powers. So the first-order test has no null direction there.
   - Positivity of the rotation form on this class at fixed coupling is open.

**Exact class of the no-go (items 3 for m > 0, and 4–5):**
- the constant block;
- two scalar fluctuation components, with the quartic term `V = (1/2g²)‖[u,v]‖²`;
- first order in V;
- positivity of the rotation (equivalently, by the lemma, of σ₁ for μ_s) on ϱ-invariant functionals of the closed half-space x¹ ≥ a;
- for the four-leg term: the fuzzy-torus regularisation, exact there, numerical for the continuum.

## Target and status

- **Problem A** (appH L15-24): Status OPEN. Priority CRITICAL PATH for the matrix-derived label. Completion PROGRAMME CONDITIONAL.
- **Original target** (Ch17 `sec:ch17-done`, Problem A item): Assumption ass:dictionary derived, or the chains of the other critical-path problems re-derived without it. The ledger matches this; no discrepancy found.
- **Sub-target.** Route (b), sub-problem 2 (appH Missing step, L3195ff):
  - an error-controlled identification of the K₀-generated inclusion with H_D for the general (non-quadratic) matrix model;
  - item 217's reconstruction input, which item 219 made matrix-derived at the Gaussian order (L3148-3193);
  - item 219's open avenue (1), h2.
- **Dependencies.**
  - The BW step beyond the Gaussian order needs an interacting state space (item 217, L3141).
  - R-b2 as a whole also needs nonconstant backgrounds (R-b1).
- **Package classification.**
  - DERIVED within the class for items 1–3. Item 3 is in the stated tadpole class.
  - Bounded obstruction for item 4: exact in each regularisation, numerical for the constant block.
  - PROGRAMME-CONDITIONAL for everything downstream.
- **Critical-path set** (re-derived from Ch17 and the ledger): A, B, C, D1, E, F, G-derived, N. This matches CLAUDE.md.

## Source reading

Digest + targeted reads. `make_digest --check` printed `DIGEST CURRENT`. The tree is dirty, so that line is not evidence of freshness. I re-hashed appH at start and end: `decfa75a…`/1746776, equal to the PRE pin.

Read in full:
- ledger items 215–219, plus the author decisions on 302 and 303;
- proposal 306 r2 and review 306 r2, including "Open avenues";
- appH L3108-3147 (item 217), L3148-3193 (item 219 paragraph, via the 306 payload), L3195-3230 (A's Missing step), L6254-6285 (the Rényi-trace paragraph and its BW / time-space caveat), L15-24 (ledger label), L3084 (transverse-coordinate wording);
- ch03 L130-215 (eq:Smatrix, its weight, def:matrix-coords-ext).

Labels used: `def:matrix-coords-ext` (ch03:189) and `ass:dictionary` (ch03:362), both checked with `scripts/label_index.py`. Proposal 304 r2 and its review were not re-read beyond what review 306 carries. The H3 composite and the rotation-preserves-form condition are taken from the item-217 text at L3140-3141.

## Research and reasoning

### (1) Which positivity statement, and why item 219's lemma does not apply

**BW / angular quantisation.**
- For a wedge, J is CPT times the rotation by π in the transverse plane. In the Euclidean picture, Δ^{1/2} is the rotation by π in the (τ, x¹) plane, and JΔ^{1/2}AΩ = A*Ω.
- Positivity of Δ^{1/2} on wedge vectors is therefore a positivity of the π-rotation form `⟨conj(F∘R) F⟩`. Here F runs over Euclidean functionals that represent wedge vectors: time-zero data, and data symmetric under ψ → −ψ in the angular sector.
- R has det +1. Item 219's lemma does not say R-positivity fails on that class. It says R-positivity fails for **affine S₂-isometries with a half-space positive half and all test functions supported in it**. Its proof writes R = σ₁∘ϱ and uses test functions odd under the stabiliser S = ϱ (D2b in 306).
- The hypothesis that fails here is "all test functions in the half-space". On ϱ-invariant data, S acts trivially, so U_S = 1 on the relevant boundary data, and the lemma's conclusion (U_S ≥ 0 ⇒ S = 1) is vacuous.

**The lemma (Tier 1, item 1).**
- Point maps on symbols: R̄ = σ̄₁ϱ̄. All three are involutions and commute.
- If F∘ϱ = F, then F∘R = F∘σ₁.
- Then `∫ conj(F∘σ₁) G d(σ₁_*μ) = ∫ conj(F) (G∘σ₁) dμ = ∫ conj(F) (G∘R) dμ = ∫ conj(F∘R) G dμ`. The last step uses R-invariance of μ and R² = 1. The pairing with μ itself is equal to the left side, so the same holds for μ_s.
- Script B checks this on a finite toy measure that is R-invariant and not σ₁-invariant: the difference is 1.5e-14. Teeth: the identity fails for non-ϱ-invariant F (difference 5.8).

**The equivalent problem.**
- μ_s is σ₁-invariant. Its Gaussian part is σ₁-reflection positive: conjugate item 219's ϱ statement by the inner rotation by π/2 about the edge.
- So h2 on this class is the **standard OS question** for a symmetric measure. The det +1 issue is gone, and what remains is whether the interaction splits across x¹ = a.
- For V: `μ_s ∝ e^{−S₂}·½(e^{−V} + e^{−σ₁V}) = e^{−S₂−V₊} cosh V₋`.

**What it would feed.**
- If μ_s were σ₁-reflection positive on half-space functionals, OS would give an interacting Hilbert space with time x¹ for μ_s. μ_s agrees with μ on ϱ-invariant data at all orders.
- That would be the interacting analogue of item 219's Fock space and the input item 217's BW step lacks.

### (2) First-order sign tests

**First-order criterion (exact).**
- For σ₁ with a Markov Gaussian, the OS form depends only on the conditional expectation onto the edge hyperplane. The null space is `{F : E₀[F | fields in x¹ ≤ a] = 0}`.
- For fixed F in it, `⟨conj(σ₁F)F⟩_g = g²G₁(F) + O(g⁴)`. So first-order positivity requires G₁ ≥ 0 on the null space.
- This test is sharp and does not depend on how V might be split.

**Two-point function / tadpole (Tier 1, item 3).**
- Contracting v gives u the action term (1/2g²)⟨u, Mu⟩ with M = E[ad_v²] ≥ 0. Here ad_v is HS-Hermitian, and ‖[u,v]‖² = ⟨u, ad_v² u⟩.
- ad_v²u = v²u − 2vuv + uv².
- E[v⋆v] = c·1 (constant by translation invariance), the planar part.
- E[v⋆u⋆v] has Fourier multiplier C(Θp), the position-space covariance at Θp. Its kernel is
  `∫d⁴p/(2π)⁴ e^{ipy} ∫d⁴k/(2π)⁴ C̃(k) e^{ik·Θp} = C̃(Θ⁻¹y)/((2π)⁴|det Θ|)`.
  This is a change of variables. D1 checks it in 2D against a K₀/J₀ quadrature, with relative error 2.6e-10.
- With `C̃(k) ∝ 1/(g^{μν}k_μk_ν + m²)` and `g⁻¹ = diag(θ₁²,θ₁²,θ₂²,θ₂²)`, we get `g^{μν}(Θ⁻¹w)_μ(Θ⁻¹w)_ν = |w|²_δ`. Hence `k(w) = κ'/(|w|²+m²) > 0`.
- The cross-edge action term is a negative multiple of ⟨u_<, k∗u_>⟩. Its weight `e^{+β⟨u_<,k∗u_>⟩}` is of positive type iff `(y,z) ↦ k(σ₁y − z)` is PSD on the half-space.
- **m = 0.** k ∝ 1/|w|², the 4D massless covariance in the δ-metric, which is reflection positive. In the transverse Fourier representation, e^{−|q|s}/|q| is completely monotone in s.
  - The standard criterion then applies: the local parts split, and the same-side nonlocal parts are V₊' + σ₁V₊'. The Gaussian `C⁻¹ + g²M ≥ C⁻¹ > 0` exists.
  - So the resummed first-order two-point function is σ₁-reflection positive.
  - D2 (40 random 4D half-space points, 3 trials) gives min eig / max ≥ 3e-7 > 0.
- **m > 0.** On the x¹ axis the kernel is h(s+t) with `h(r) = 1/(r²+m²)`, which is not completely monotone (its Laplace measure sin(mλ)/m changes sign).
  - D3 gives an mpmath-certified negative quadratic form: q = −0.18 (m = 1) and q = −0.73 (m = 0.5). Teeth: the same nodes at m = 0 give no negative direction.
  - Per transverse mode the kernel is `e^{−κ√(s²+m²)}`, which is log-concave, so its 2×2 Hankel determinant is < 0 (D4). At m = 0 that determinant is exactly 0.
  - On null vectors `n = u(f) − E₀[u(f)|x¹ ≤ a]` with ϱ-even f: `G₁(n) = (2/g²)·⟨G∘σ₁, k∗G⟩` with G = G_D f. G ranges over the smooth functions in x¹ > a, so G₁ takes negative values.
- **Class.** Contraction of v only. The cubic scalar–connection coupling (the bubble) is not treated. The coincident value is treated as a local term. A UV regulator acting on the nonplanar kernel (for example e^{−ε|w|²}) would also spoil complete monotonicity. The constant block is N = ∞, and there the nonplanar part is UV-finite and unregulated.

**Four-leg vertex: the crux (Tier 2 / 3, items 4–5).**
- For products `n = u_D(f) v_D(h)`:
  - the Gaussian form vanishes;
  - the two-point (self-energy) terms vanish, because each multiplies the zero Gaussian cross form of the other factor;
  - so `G₁ = −½·Q(σ₁G_i, G_k; σ₁H_j, H_l)`, where Q = ∂⁴V along the legs (the polarisation of ⟨[u,v],[u,v]⟩, Gaussian integration by parts).
- In the Poisson limit, [·,·] ≈ iθ{·,·} is local. The two pairs (σ₁G, σ₁H) and (G, H) have disjoint supports, and the mixed commutators [σ₁G, H] vanish, so G₁ = 0 at that order.
- Beyond it, the star product shifts a leg along x¹ by θ₁ times the x²-momentum of the other leg (`e^{ik₂x²} ⋆ g(x¹) = e^{ik₂x²} g(x¹ + θk₂/2)`). This carries amplitude across the edge.
- Using the anti-automorphism property in 2D:
  `G₁ = Re[⟨σ₁W, W⟩ + (twisted cross term)]` with W = Σ c[G,H].
  `⟨σ₁W, W⟩ = ‖W_even‖² − ‖W_odd‖²` has no sign. So no positive-type structure is expected.
- **Numerics** (fuzzy torus, exact algebra):
  - Weyl basis `T_k = ω^{−h k₁k₂} U^{k₁} V^{k₂}`, h = (N+1)/2. Real symbols map to Hermitian matrices (A1).
  - The π-rotation is the parity conjugation, which is inner (A2). σ₂ is the transpose (A3). σ₁ = P∘transpose∘P (A4).
  - V is invariant under all three (A5). Teeth: a non-symplectic dilation changes V (A6), while an SL(2,Z) shear preserves it (A7).
  - Gaussian: the nearest-neighbour Laplacian on the N×N symbol lattice (the fuzzy kinetic Σ‖[U,φ]‖² is exactly this in symbol space), with the x¹-seam bonds removed. It is exactly Markov across x¹ = 0. Dirichlet legs come from solving on the + strip, and the null check (E0) is exactly 0.
  - Results (L = 3, 9 or 15 sources, families of 9, 81 or 225 products):

| N | m (θ₁^{-1/2}) | family | λ_min / λ_max | negative |
|---|---|---|---|---|
| 21 | 1.0 | near, ϱ-even | −2.07e-4 / 2.86e-4 | 36/81 |
| 31 | 1.0 | near, ϱ-even | −1.55e-4 / 2.54e-4 | 34/81 |
| 31 | 1.0 | on slice (x²=0) | −3.45e-7 / 2.66e-5 | 3/9 |
| 31 | 1.0 | far (2–3√θ₁), ϱ-even | −2.47e-4 / 1.12e-3 | 37/81 |
| 21 | 1.0 | near, all | −9.82e-5 / 2.08e-4 | 98/225 |
| 25 | 0.7 | near, ϱ-even (offdef) | −3.14e-4 / 4.72e-4 | 37/81 |
| 35 | 1.5 | near, ϱ-even (offdef) | −4.18e-5 / 7.98e-5 | 37/81 |
| 27 | 1.2 | far, on slice (offdef) | −4.39e-6 / 5.30e-5 | 1/9 |
| 41 | 1.0 | near, ϱ-even (offdef) | −8.58e-5 / 1.36e-4 | 37/81 |

  - Controls with the same legs:
    - site-local vertex Σu²v²: exactly 0 (E3);
    - positive-type cross vertex −(ℓ+σ₁ℓ)²: PSD (E4);
    - antiferro +(ℓ+σ₁ℓ)²: NSD (E5).
    These confirm the sign conventions and that the test has teeth both ways.
- **4D transfer (exact reduction).**
  - Take legs ∝ cos(q·x⊥) with all q parallel. The θ₂ phases q∧q' vanish, so the 4D four-leg form is the 2D form at mass² θ₂²q² + m², times a positive transverse overlap. V₋ does not contribute.
  - So the obstruction does not need m > 0.
- **Strict slice class (item 6).**
  - The one-particle rotation form on R_a is `∫ dν(λ) |Lf(λ)|²`, with ν having full support on [M, ∞). The Laplace transform L is injective.
  - The chaos-n forms are its tensor powers, so there is no nonzero null vector (F1: lattice min eig 7e-12 > 0).
  - Each finite family is therefore positive for g small, depending on the family. Uniform positivity at fixed g is open.
  - The OS-null vectors used above involve E₀[·|x¹ ≤ a], that is, edge-hyperplane data off the slice. That is why the failing class is the ϱ-invariant closed half-space and not the slice.

### (3) Exact class and avenue fork (directives 2026-10-15 / 2026-11-20)

The obstruction (items 3 for m > 0, and 4) depends on these hypotheses:
- (a) first order in V, perturbation about the Gaussian;
- (b) the class of ϱ-invariant functionals of the closed half-space, which contains OS-null vectors;
- (c) the pairing: rotation, equivalently σ₁ for μ_s;
- (d) the two-scalar sector, without the connection and its cubic coupling;
- (e) the constant block;
- (f) Euclidean positivity as the route to the state space;
- (g) the fuzzy-torus regularisation, for item 4.

Explored within the package:
- (b) relaxed to the strict slice class: no null direction, so the test is undecided (item 6).
- (d) at the two-point level: positive at m = 0 (item 3).
- (g) via the N-trend: robust (item 5).

Ranked open avenues, derivation-first:
1. **(b)+(f) Slice-only angular quantisation at fixed coupling.**
   - Build the Hilbert space directly from the strict slice class.
   - Test uniform positivity, that is, a first-order relative bound `−G₁ ≤ C·G₀` on slice functionals. Do it in the fuzzy torus first, then by an analytic bound using the K₀ Laplace measure.
   - Success would give a matrix-derived interacting Δ^{1/2} for time-zero vectors, which is exactly item 217's L3141 caveat.
   - The test is well posed: item 6 shows there is no null direction to block it.
2. **(f) Interaction picture on item 219's matrix-derived Fock space (h4).**
   - At m = 0 the tadpole preserves positivity (item 3). Treat the four-leg term as a perturbation of dGamma(omega/|theta_1|) in a Hamiltonian (interaction-picture) scheme with time x^2, which needs no Euclidean splitting across an edge.
   - Caveat: x^2 is the Moyal partner of x^1, which lies in the slice, so this is the space-time noncommutative case; see avenue 3.
3. **(c)/(e) A reflection with a commuting time.**
   - On fields with parallel transverse momenta, θ₂ drops out. A reflection in x³ (whose partner x⁴ lies in the slice) has the same problem.
   - So no inner choice removes the space–time pairing. This is the GomisMehen2000 class already recorded in item 219, and listed only.
4. **(d) Add the cubic scalar–connection bubble to the two-point test.** This decides whether item 3's m = 0 positivity survives the full one-loop self-energy. Positive-aimed, a short computation.
5. **(a) Second order / resummation of the four-leg term.** Ruled out as a fix at first order, because null vectors are exact. Listed only.
6. **(bottom, same no-go class)** Other regularisations of the four-leg test. The Poisson-order vanishing and the shift mechanism are regularisation-independent, so further tests would extend the same negative.

Findings that transfer upstream:
- The lemma is measure-general. It also applies to Problem B's pairing `P_*` (L6584-6586) wherever a measure is invariant under the inner π-rotation, and it reduces rotation positivity of ϱ-even data to σ₁-reflection positivity of the symmetrised measure.
- The tadpole kernel identity `k = κ C̃(Θ⁻¹w)` and its sign apply to any one-loop UV/IR question on the constant block.

**Literature.**
- Grosse–Wulkenhaar arXiv:1306.2816 (abstract verified): OS reflection positivity of the Schwinger two-point function of their solvable NC φ⁴₄ limit is equivalent to a Stieltjes property of the matrix two-point function.
- Grosse–Wulkenhaar arXiv:1406.7755 (abstract verified): Widder criteria exclude reflection positivity outside a phase, and there is evidence, but no proof, inside it.
- Both are consistent in method (Widder / complete monotonicity) with items 3 and 4.
- Neither is cited in the payload. Their models (harmonic-oscillator-modified φ⁴, θ → ∞) differ from eq:Smatrix's commutator square.
- Angular quantisation and the identity Δ^{1/2} = Euclidean π-rotation are used as standard BW content (BisognanoWichmann1976 is already cited in item 217). The payload adds no new citation.

## Claim classification

| # | Claim | Tag |
|---|---|---|
| 1 | Symmetrization lemma (any R-invariant measure, ϱ-invariant F, G) | established (exact) |
| 2 | Rotation positivity on ϱ-invariant data of x¹ ≥ a ⟺ σ₁-RP of μ_s; Gaussian holds | established (exact) |
| 3 | `μ_s ∝ e^{−S₂−V₊} cosh V₋`; V₊ = orientation mean; V₋ four-leg form vanishes for parallel transverse momenta | established (exact) |
| 4 | Tadpole kernel `k = κC̃(Θ⁻¹w) = κ'/(|w|²+m²)` | established (exact; D1) |
| 5 | m = 0: resummed first-order two-point function σ₁-RP | established via the standard criterion (formal in the continuum, as usual); exact on null vectors |
| 6 | m > 0: first-order failure on ϱ-invariant null vectors | established (exact; D3/D4 certificates) |
| 7 | Four-leg term vanishes at Poisson order | established |
| 8 | Four-leg first-order Gram on null products indefinite, fuzzy torus | established within each finite model (exact algebra, numerical eigenvalues far from roundoff) |
| 9 | Same for the continuum constant block | numerical (N-trend) |
| 10 | 4D transfer with parallel transverse momenta | established (exact reduction) + item 8/9 |
| 11 | Strict slice class: Gaussian form PD, no null direction | established (exact) |
| 12 | Positivity on the strict slice class at fixed g; interacting state space; BW beyond Gaussian | unresolved |
| 13 | Cubic bubble contribution | unresolved (not treated) |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`. One new paragraph, inserted immediately before A's `\paragraph{Missing step.}`, directly after item 219's paragraph. No existing text is replaced.

- **Anchor** (full, exactly once in PRE, PRE line 3195): `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:`
- **Splice:** canonical replace(anchor, payload + anchor).
- **Payload:** `payload_appH_r1.crlf.tex`, generated from `payload_src_appH_r1.tex` by `make_payload_r1.py`.

```latex
\paragraph{Rotation positivity of the fluctuation measure beyond the Gaussian order at the constant block (derivation within the class; bounded obstruction; not closure).}
Keep the setting and the notation of the two preceding paragraphs and take two real scalar components \(u\) and \(v\) there, for instance two transverse components of Definition~\ref{def:matrix-coords-ext} vanishing in the background, so that the commutator-squared term adds
\[
V=\frac{1}{2g_{\mathrm{YM}}^2}\bigl\|[u,v]\bigr\|^2
\]
to \(S_2(u)+S_2(v)\) in the Euclidean weight; first order means first order in \(V\).
Write \(R\) for the inner rotation \(\phi\mapsto\mathrm e^{\mathrm i\pi Q_a}\phi\,\mathrm e^{-\mathrm i\pi Q_a}\), which preserves \(V\) exactly and acts on symbols as the rotation by \(\pi\) of the \((x^1,x^2)\) plane about the edge, and \(\sigma_1=R\circ\varrho\), which acts as \(x^1\mapsto2a-x^1\); the maps \(R\), \(\sigma_1\) and \(\varrho\) are commuting linear involutions built from the matrices.
For every measure \(\mu\) on the fluctuations with \(R_\ast\mu=\mu\) and all functionals \(F\) and \(G\) with \(F\circ\varrho=F\) and \(G\circ\varrho=G\),
\[
\int\overline{F\circ R}\,G\,\mathrm d\mu=\int\overline{F\circ\sigma_1}\,G\,\mathrm d\mu_s,
\qquad
\mu_s=\tfrac12\bigl(\mu+(\sigma_1)_\ast\mu\bigr),
\]
since \(F\circ R=F\circ\sigma_1\), \(R\circ\sigma_1=\varrho\) and \(R^2=1\) (exact).
Functionals of the time-zero data are \(\varrho\)-invariant, and so are products of fields smeared with test functions even in \(x^2\).
Positivity of the rotation form on the \(\varrho\)-invariant functionals of the fields in the closed half-space \(x^1\ge a\), among them the functionals of the time-zero data in \(R_a\), is therefore the reflection positivity for \(\sigma_1\) of the \(\sigma_1\)-invariant measure \(\mu_s\) on these functionals.
For the Gaussian measure it holds by the preceding paragraph and the inner rotation by \(\pi/2\), and the obstruction recorded there for the rotation, which uses test functions odd under \(\varrho\), does not reach this class.
For \(\mu\propto\mathrm e^{-S_2-V}\) one has \(\mu_s\propto\mathrm e^{-S_2-V_+}\cosh V_-\), with \(V_\pm\) the parts of \(V\) even and odd under \(\sigma_1\).
Since \(\sigma_1\) carries \(\star_\Theta\) to the product with \(\theta_1\) reversed, \(V_+\) is the mean of \(V\) over the two relative orientations of the blocks, the four-linear form of \(V_-\) vanishes when the momenta of its legs in the \((x^3,x^4)\) plane are parallel, and only \(V_+\) enters at first order.
Integrating out \(v\) at first order adds \(\tfrac{1}{2g_{\mathrm{YM}}^2}\langle u,Mu\rangle\) to the action of \(u\), where \(M=\mathbb E[\mathrm{ad}_v^2]\ge0\); on symbols \(Mu=2c\,u-2k\ast u\), with \(c\) the coincident value of the covariance of \(v\), divergent and local, and
\[
k(w)=\kappa\,\widetilde C(\Theta^{-1}w)=\frac{\kappa'}{\lvert w\rvert^2+m^2},
\qquad\kappa,\kappa'>0,
\]
where \(\widetilde C\) is the covariance of \(v\) in momentum space and \(\lvert w\rvert\) the Euclidean length of the coordinate difference, since the inverse metric \(\operatorname{diag}(\theta_1^2,\theta_1^2,\theta_2^2,\theta_2^2)\) of \(S_2\) evaluated on \(\Theta^{-1}w\) is \(\lvert w\rvert^2\).
The local part does not couple the two sides of \(x^1=a\), and the part of the action that couples them is a negative multiple of \(\langle u_<,k\ast u_>\rangle\), with \(u_>\) and \(u_<\) the restrictions to \(x^1>a\) and \(x^1<a\).
For \(m=0\), \(k\) is a multiple of the covariance \(1/\lvert w\rvert^2\) of the massless field in four dimensions, which is reflection positive for \(\sigma_1\); this coupling is then of positive type, and the Gaussian measure of \(u\) with this action, the two-point function at first order with the self-energy resummed, is reflection positive for \(\sigma_1\) by the standard criterion, so its rotation form is positive on \(\varrho\)-invariant data.
For \(m>0\) the restriction of \(k\) to the \(x^1\) axis, a multiple of \(((s+t)^2+m^2)^{-1}\) for distances \(s,t>0\) from the edge, is not a positive kernel, since \(1/(r^2+m^2)\) is not completely monotone in \(r\).
The null vectors of the Gaussian form include the fields minus their conditional expectations given the fields in \(x^1\le a\), smeared with \(\varrho\)-invariant test functions in \(x^1>a\); on them the first-order term is a positive multiple of \(\langle G\circ\sigma_1,k\ast G\rangle\), with \(G\) the Dirichlet potential of the test function, and it takes negative values, so for \(m>0\) the rotation form fails at first order on this class (exact).
On products of such null vectors for \(u\) and for \(v\) the Gaussian form and the two-point terms vanish, and the first-order term is a negative multiple of the four-linear form of \(V\) on the four legs, two of them reflected by \(\sigma_1\).
It vanishes at the Poisson order, where the commutators of the legs are local.
In the regularisation in which the clock and shift matrices of odd order \(N\) replace the pair \((X^1,X^2)\), so that \(R\) is the conjugation by the parity matrix and \(\varrho\) the transpose, both exact symmetries of \(V\), and the Gaussian part is the nearest-neighbour Laplacian of the symbols on the \(N\times N\) lattice with one line of bonds parallel to the edge removed, which makes it exactly Markov and reflection positive for \(\sigma_1\), this form is indefinite.
On families of \(9\) to \(225\) products built from Dirichlet potentials with sources within \(3\sqrt{\theta_1}\) of the edge, \(\varrho\)-invariant or not and including sources on the time-zero slice, between one ninth and one half of its eigenvalues are negative, for \(N\) from \(21\) to \(41\) at fixed \(\theta_1\) and masses from \(0.7\) to \(1.5\) in units of \(\theta_1^{-1/2}\); the ratio of the least to the largest eigenvalue lies between \(-0.75\) and \(-0.2\) for families off the slice and between \(-10^{-1}\) and \(-10^{-2}\) for families on it.
With the same legs a site-local vertex gives exactly zero, and a vertex whose cross term is of positive type gives a positive form.
When the legs carry parallel momenta in the \((x^3,x^4)\) plane the phases of \(\theta_2\) cancel, \(V_-\) does not enter, and the same form arises with that momentum acting through \(\theta_2\) as a mass, so the obstruction does not need \(m>0\).
So the four-leg term does not split across the edge into a part on each side and a cross term of positive type, because the star product shifts the legs along \(x^1\) by \(\theta_1\) times their momenta along \(x^2\), and in this regularisation the rotation form on the \(\varrho\)-invariant functionals of the closed half-space \(x^1\ge a\), and with it the reflection positivity of \(\mu_s\) for \(\sigma_1\), fails at first order; for the constant block this is a numerical statement.
On functionals of the time-zero data in \(R_a\) alone the Gaussian form is positive definite, since the Laplace transform in the Bessel representation of the preceding paragraph is injective and the forms on the higher chaoses are its tensor powers, so the first-order test has no null direction there, and the positivity of the rotation form on that class at fixed coupling is not decided here.
These statements are for the constant block, two scalar components, the term \(V\) of the commutator-squared term at first order and the Euclidean weight of the preceding paragraph; the two-point statement treats the contraction of \(v\) only, with its coincident value as a local term, and not the cubic coupling to the connection fluctuations; the statement on the four-leg term is exact in each regularisation and numerical as to the constant block.
They do not construct an interacting state space, do not treat nonconstant backgrounds, and leave the equality of the time-zero and wedge algebras an input; beyond the Gaussian order the reconstruction remains an input.
They do not derive Assumption~\ref{ass:dictionary}, and this paragraph does not close Problem~A.
```

**Labels and refs verified** (`scripts/label_index.py`):
- `def:matrix-coords-ext`: ch03:189
- `ass:dictionary`: ch03:362

The payload uses notation that the preceding two paragraphs define: `\varrho`, `Q_a`, `R_a`, `S_2`, the Bessel representation, and the "rotation form". It adds no `\label` and no `\cite`, and there is no bib change.

**Stale passages elsewhere.**
- None are made false.
- Item 219's last-but-four sentence ("beyond the Gaussian order the reconstruction remains an input") stays true and is restated.
- Item 219's open-avenue h2 is answered by this paragraph in its stated class.
- The pending F3 pointer for appH L6588 (ledger 219) is unaffected.

## Verification scripts

Folder: `proposals/307-a-quartic-slice-positivity/`.

| File | sha1 | Content |
|---|---|---|
| `verify_307.py` | `7d335e35973b028806cc864e87299370264955a6` | Sections A–F as in its docstring |
| `make_payload_r1.py` | `3cc890573576bff446845a0d8ca182bcbe0b46b6` | Generator (payload_kit guards and positive controls, escape-survival, own scope guards, ref whitelist, token pins with ±1 controls) |
| `payload_src_appH_r1.tex` | `a5a4b99b…` | Payload source |
| `payload_appH_r1.crlf.tex` | `934d78fe…` | Generated CRLF payload |
| `appH-microscopic-proofs-spliced-r1.tex` | `845ff915…` | Spliced appH |
| `explore_ft.py` | `23f62308…` | Exploratory precursor of section E. Not part of the pack. |

Other files: `make_payload_r1.out`, `cert-r1.log`, `verify_307.out`, `verify_307_offdef.out`, `notes.md` (journal).

**Reproduction pack** (from the repo root; each command takes under 10 s, except cert at about 4 min):

```
python proposals/307-a-quartic-slice-positivity/verify_307.py            # last line: ALL PASS (54/54)
python proposals/307-a-quartic-slice-positivity/verify_307.py --offdef   # last line: ALL PASS (50/50)
python proposals/307-a-quartic-slice-positivity/make_payload_r1.py
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/307-a-quartic-slice-positivity/appH-microscopic-proofs-spliced-r1.tex --probe "Rotation positivity of the fluctuation measure beyond the Gaussian order" --probe "the obstruction does not need"
```

**Expected invariants:**
- A1–A5: ≤ 1e-12. A6: relative change ≈ 1.26e-2. A7: ≈ 1e-15.
- B1: 1.5e-14. B2: about 5.8.
- C1, C2: sympy identities True.
- D1: relative error ≤ 2e-3 (actual 2.6e-10).
- D2: min/max > 0 (3e-7 to 2e-6).
- D3: q < 0 (−0.183 at m = 1, −0.732 at m = 0.5; offdef −0.046 at m = 2, −2.03 at m = 0.3). D3t ≥ −1e-12 relative.
- D4: det < 0 at m > 0, and |det| < 1e-14 at m = 0.
- E0: exactly 0. E1: < 1e-15. E2: values as in the table in Research (2). E3: exactly 0. E4: PSD. E5: NSD.
- F1: min eig > 0 (7.1e-12 at N = 31; 4.4e-12 at N = 25 offdef).

Generator and cert lines (verbatim from `make_payload_r1.out` and `cert-r1.log`; the 45 `CTRL-FIRED` lines are summarised: 24 kit (including its own token-count control), 4 escape-survival, 1 no-label, 2 scope lines (11 required + 7 forbidden controls), and 14 token-pin controls):

```
PRE re-hash: OK (decfa75a5483b5e92ddf2d13548afbfe735cafbd / 1746776)
full anchor occurrences in PRE: 1
anchor is the first paragraph after the item-219 paragraph: OK
payload guards: CLEAN
no citations in payload: OK
escape-survival: CLEAN
guard no-label-wording: CLEAN
guard scope-content: CLEAN (11 required, 7 forbidden)
refs: ['ass:dictionary', 'def:matrix-coords-ext']
no new labels: OK
PRE   sha1 decfa75a5483b5e92ddf2d13548afbfe735cafbd  1746776 B
INS   sha1 934d78fe1c4eebdcd80a1edefaaacf42ee151422  8039 B  CRLF=41
POST  sha1 845ff9158cfaf1c1ceb8eb0128fd81be971143e6  1754815 B
anchor PRE line 3195, POST line 3236
payload POST lines 3195-3235
POST recomputed by slicing: sha1 845ff9158cfaf1c1ceb8eb0128fd81be971143e6  1754815 B  equal=True
token pins accepted: {'\\varrho': 13, '\\sigma_1': 16, '\\theta_1': 7, '\\theta_2': 4, '\\Theta': 3, '\\mathrm': 11, '\\mu_s': 5}
--- cert ---
845ff9158cfaf1c1ceb8eb0128fd81be971143e6 chapters/appH-microscopic-proofs.tex (1754815 B)
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 696 pages, 4842393 bytes
probe 'Rotation positivity of the fluctuation measure beyond the Gaussian order': 1
probe 'the obstruction does not need': 1
throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
control (trailing space injected): git diff --check rc=2 -> FIRED
scratch trees removed: True
CERT PASS
```

## Decisions Taken

1. **The positivity statement is posed on ϱ-invariant functionals of the closed half-space, not only on the slice.**
   - That class is the one Δ^{1/2}-positivity of wedge vectors corresponds to: time-zero data plus angular data symmetric under ψ → −ψ. It is exactly the class on which the lemma converts det +1 into a det −1 OS problem, and it contains OS-null vectors, so the first-order test is sharp.
   - The strict slice class is recorded separately as undecided.
   - Rejected: reporting only the strict slice class. It has no null vectors, so a first-order test there decides nothing, and it would hide the obstruction.
2. **First order means first order in V, with the null-vector criterion.** The two-point statement is stated with the self-energy resummed, the standard 1PI notion. The unresummed truncation C − g²CMC differs at O(g⁴) and can produce truncation artifacts.
3. **Two scalar components (transverse) as the class.** With one scalar alone the commutator square has no self-interaction; the interaction would come only through the connection with its cubic vertex, which needs gauge fixing. This sector is the cleanest carrier of exactly the term item 217 shows invariant, and the transverse components of def:matrix-coords-ext are already used at L3084 with vanishing background.
4. **Fuzzy torus as the regularisation.**
   - It is the only discretisation found in which R (inner), ϱ and σ₁ are exact symmetries of the quartic. The Weyl lattice makes supports exact. With the seam bond removed, the Gaussian is exactly Markov and RP, so the OS null space is exactly computable.
   - Rejected: the truncated Fock basis, where half-space projectors and Gaussian RP are only approximate; and FFT twisted convolution, where kink smoothing leaks support across the edge.
5. **The tadpole kernel is kept unregulated.** At N = ∞ the nonplanar part is UV-finite. Regulators acting on it (e^{−ε|w|²}) would themselves break complete monotonicity; this is noted in the proposal, not in the payload.
6. **No citation added.** The Grosse–Wulkenhaar results are recorded here, abstract-verified, as consistent method. Their models differ, so importing them would add no derivation.

## Milestone assessment

Routine-plus, no trigger claimed.
- The lemma is a genuine, measure-general positive structural result. It removes item 219's det obstruction for the class Δ^{1/2} needs.
- The m = 0 tadpole positivity is a positive first-order statement in a class.
- The four-leg obstruction is bounded: exact in a regularisation, numerical for the constant block.
- No critical-path step is derived, and the interacting state space is not constructed.

## Status-label recommendation

Current critical-path list (Ch17 and the ledger): A, B, C, D1, E, F, G-derived, N. Problem A stays **unchanged**: OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No other labels are affected.

## Author decision needed

None.

## Remaining open step

To remove item 217's L3141 caveat (BW beyond the Gaussian order), one of these is needed:
- **(i)** Uniform positivity of the rotation form on the strict slice class at fixed small coupling: a relative bound for the first-order term, then all orders. This is avenue 1.
- **(ii)** An interacting state space by another route: avenue 2, the interaction picture on item 219's Fock space.

Also needed:
- the cubic bubble in the two-point test (avenue 4);
- the time-zero / wedge equality (still an input);
- nonconstant backgrounds (R-b1);
- R-b2 proper: the identification of Ad(−iK₀) with H_D for the general model.

## Special instructions for the gatekeeper

**Re-derive:**
- (a) the lemma: F∘R = F∘σ₁ for ϱ-invariant F, and the chain through σ₁_*μ;
- (b) `μ_s ∝ e^{−S₂−V₊} cosh V₋`;
- (c) the kernel identity `k = κ C̃(Θ⁻¹w)`, and `g^{μν}(Θ⁻¹w)_μ(Θ⁻¹w)_ν = |w|²`;
- (d) the null-vector criterion: G₀(n) = 0 ⇒ the sign of G₁(n) decides first-order RP;
- (e) the vanishing of the self-energy terms on product null vectors;
- (f) the Poisson-order vanishing of the four-leg term;
- (g) the 4D transfer: parallel transverse momenta cancel the θ₂ phases.

**Do not allow:**
- a claim that the strict slice class fails, or holds, at fixed coupling;
- a claim that the obstruction is proven for the continuum constant block (it is numerical there);
- a claim that the m = 0 two-point positivity covers the cubic bubble;
- any reading that an interacting state space is constructed.

**Off-default checks to run:**
- `--offdef`;
- section E at another odd N, for example 29 or 37, and other masses (`secE(N, m, 'near-even')` from a Python prompt);
- confirm the controls E3–E5 at the same parameters.

**Check:**
- that the payload's numeric ranges match the table: neg fraction 1/9 to 0.46; off-slice ratios −0.22 to −0.72; on-slice −0.013 and −0.083;
- that "the closed half-space" is the right class: the OS-null vectors use edge-hyperplane data at x¹ = a.
