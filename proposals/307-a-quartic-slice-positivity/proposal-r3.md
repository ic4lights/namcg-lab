# Proposal 307-a-quartic-slice-positivity, round 3 (proposed ordinal 220)

## Response to review r2 (ACCEPT WITH REQUIRED REVISIONS; one major finding)

| Finding | Action in r3 | Where |
|---|---|---|
| 1 (major): the on-slice ratio band is false on its stated class | The review's corrected snippet is applied **verbatim** (`edit_src_r3.py`, edit F1). Tier 3 item 5 is corrected. The review's ten on-slice and five off-slice runs are reproduced with `onslice_r3.py` and added to the table; all agree with the review to the printed digits. The band assertion is widened to `[-0.45, 0)`, and it now requires both endpoints of the snippet to be attained, one run with \|r\| < 10⁻³ and one with \|r\| > 0.3. Controls: the r2 band `[-1e-1,-3e-3]` must be violated in class, and it is (CTRL-FIRED). Forbidden-phrase guard on `-3\times10^{-3}` added to `make_payload_r3.py`, with controls. | payload L34; Tier 3 item 5; Research (2) table; `onslice_r3.py`; `make_payload_r3.py` |
| (new, found in r3) the **off-slice** band `[-0.75, -0.2]` is also false on the stated class | I ran a full sweep of the stated class with `sweep_r3.py`: odd N = 21…41, m ∈ {0.7, 1.0, 1.2, 1.5}, six families, 260 in-class runs. The off-slice ratios range from **−1.394** (N=23, m=0.7, generic far family, 225 products) to **−0.120** (N=33, m=0.7, far ϱ-even). The band was mine, from r1, so the error is mine. A second exact-once edit (F2) changes it to "between about \(-1.4\) and \(-0.1\)". This is the only deviation from the review's snippet, and it touches only the off-slice numbers in that snippet's first clause. | payload L34; `edit_src_r3.py` F2; Decision 10 |

**Reproduction of the review's runs (`onslice_r3.py`, all identical to review-r2 at the printed precision):**

| N | m | family | L | ratio (review) | ratio (r3) | negative |
|---|---|---|---|---|---|---|
| 23 | 1.0 | far-ray | 3 | −0.356 | −0.3561 | 3/9 |
| 25 | 1.0 | far-ray | 3 | −0.198 | −0.1978 | 3/9 |
| 39 | 0.7 | far-ray | 3 | −0.0008 | −0.0008 | 1/9 |
| 31 | 1.0 | far-ray | 3 | −0.096 | −0.0960 | 1/9 |
| 35 | 0.7 | near-ray | 3 | −0.021 | −0.0210 | 1/9 |
| 35 | 1.5 | far-ray | 3 | −0.0060 | −0.0060 | 1/9 |
| 29 | 1.5 | near-ray | 3 | −0.0069 | −0.0069 | 1/9 |
| 33 | 1.2 | near-ray | 3 | −0.014 | −0.0140 | 3/9 |
| 37 | 0.7 | far-ray | 3 | −0.0036 | −0.0036 | 1/9 |
| 41 | 0.7 | far-ray | 3 | −0.0064 | −0.0064 | 1/9 |
| 23 | 1.0 | far-even | 9 | −0.578 | −0.5779 | 34/81 |
| 39 | 0.7 | far-even | 9 | −0.242 | −0.2421 | 36/81 |
| 27 | 1.5 | far-even | 9 | −0.346 | −0.3458 | 36/81 |
| 33 | 0.7 | near-even | 9 | −0.591 | −0.5914 | 34/81 |
| 23 | 1.2 | near (generic) | 15 | −0.456 | −0.4555 | 96/225 |

There are no differences. The review's scratch scripts also listed N=39 m=0.7 near-ray (−0.0301, 1/9) and N=21 m=1.5 far-ray, which has L=2 and is out of class (−0.1628, 1/4). Both reproduce, and both are in `onslice_r3.py`.

**Class sweep (`sweep_r3.py`; odd N 21–41 × 4 masses × 6 families; families with L ≥ 3):**

| family | slice | runs | ratio range | negative fraction |
|---|---|---|---|---|
| near-ray | on | 44 | −0.0335 … −0.00255 | 0.111 … 0.333 |
| far-ray | on | 40 (4 runs at N=21 have L=2, out of class) | −0.3606 … −0.00032 | 0.111 … 0.333 |
| near-even | off | 44 | −0.7600 … −0.4743 | 0.407 … 0.457 |
| far-even | off | 44 | −0.6363 … −0.1197 | 0.420 … 0.500 (exactly 1/2 at N=21, m=1.2 and 1.5, L=6, 18/36) |
| near (generic) | off | 44 | −0.5471 … −0.3214 | 0.396 … 0.462 |
| far (generic) | off | 44 (some L=10) | −1.3936 … −0.2381 | 0.431 … 0.480 |

- **Payload statements that survive:**
  - every in-class form is indefinite;
  - "between one ninth and one half" of the eigenvalues are negative (inclusive; 1/2 is attained);
  - on the slice the magnitude runs from 3.2×10⁻⁴ (below 10⁻³) to 0.36 ("about 0.4");
  - off the slice the ratio lies in [−1.394, −0.120], which "between about −1.4 and −0.1" covers.
- **Even N is outside the class, as the payload states ("odd order \(N\)").** `sweep_r3.py` checks that the lattice Laplacian with the antipodal bonds removed is exactly σ₁-symmetric for N = 21, 23 and 41, with defect 0. For N = 22 and 24 it is not: the removed bond c = N/2−1 ↔ −N/2 is not mapped to itself by c → −c, and the defect is 1.0. My first exploratory sweep also covered even N and gave ratios down to −1.23 and negative fractions up to 2/3 there. Those runs test a Gaussian that is not reflection positive for σ₁, so they are excluded and not used. `onslice_r3.py` prints N=22 as OUT-OF-CLASS with this reason.

## Result

Target: avenue (1) "h2" of item 219, rotation positivity beyond the Gaussian order. Problem A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. Nothing is closed.

**What h2 status this records (finding 5).**
- h2 is decided **negatively** only:
  - on the ϱ-invariant functionals of the closed half-space x¹ ≥ a,
  - at first order in V,
  - in the fuzzy-torus regularisation (numerical for the continuum constant block).
- **h2 proper**, rotation positivity of the time-zero-field (slice) marginal, **remains OPEN**. It is posed as a relative-bound question: a first-order bound −G₁ ≤ C·G₀ on that class, which has no null direction.

**Tier 1: exact derivations (any order, or first order as stated)**

1. **Symmetrization lemma (positive, all orders).**
   - Setting:
     - `R` is the inner π-rotation `Ad e^{iπQ_a}`. On symbols it is `x ↦ R̄x`, the π-rotation of the (x¹,x²) plane about the edge.
     - `ϱ` is item 219's partial transpose, `x² ↦ −x²`.
     - `σ₁ := R∘ϱ` acts as `x¹ ↦ 2a − x¹`.
     - All three are commuting, linear, matrix-defined involutions.
   - Statement: for every `R`-invariant measure μ, and all `ϱ`-invariant functionals F, G,
     `∫ conj(F∘R) G dμ = ∫ conj(F∘σ₁) G dμ_s`, where `μ_s = ½(μ + σ₁_*μ)`.
   - Consequence: rotation positivity on ϱ-invariant data of the closed half-space x¹ ≥ a is **equivalent** to ordinary reflection positivity, with the det −1 reflection σ₁, of the σ₁-invariant measure μ_s.
   - That class contains all functionals of the time-zero **fields** in R_a. It does not contain functionals of the time-zero **momenta**, which are ϱ-odd (finding 4).
   - So item 219's det +1 obstruction does not reach this class. Its lemma needs test functions odd under ϱ.
   - For the quartic weight, `μ_s ∝ e^{−S₂−V₊} cosh V₋`. Only V₊ enters at first order.
2. **Parity split of the commutator square (exact).**
   - σ₁ maps `⋆_Θ` to the product with θ₁ reversed. So V₊ is the mean of V over the two relative block orientations.
   - The four-leg form of V₋ vanishes when the legs' (x³,x⁴) momenta are parallel.
   - In the (1,2) sector, σ₁ is an anti-automorphism and V is σ₁-invariant.
3. **Two-point function at first order (one-loop tadpole of ‖[u,v]‖²).**
   - The self-energy is `M = E[ad_v²] = 2c − 2k∗`. Here c is the planar coincident value (local and divergent), and k is the nonplanar kernel
     `k(w) = κ C̃(Θ⁻¹w) = κ'/(|w|² + m²)`.
     This is the momentum-space covariance read in position space: UV/IR duality.
   - The cross-edge part of the induced action is of positive type iff k is reflection positive.
   - **At m = 0 (exact, first order on null vectors).** k ∝ 1/|w|², the 4D massless covariance, which is reflection positive. So the first-order term is ≥ 0 on the OS-null vectors.
   - **At m = 0 (formal, resummed; finding 1).**
     - The Dyson-resummed first-order two-point function is σ₁-reflection positive by the standard criterion **only formally**.
     - The Fourier multiplier of M, `2c − 2C(Θp)`, is unbounded below as p → 0 (UV/IR mixing). It is nonnegative only for c = C(0) = ∞.
     - With finite renormalised c, the resummed Gaussian does not exist.
     - A regularisation of c that keeps k reflection positive is not given.
   - **At m > 0 (exact).** 1/(r² + m²) is not completely monotone. On OS-null vectors of the Gaussian form (Dirichlet fluctuations), the first-order term takes negative values, so rotation positivity fails at first order on that class.

**Tier 2: exact within each finite regularisation (bounded obstruction)**

4. **The four-leg vertex does not split across the edge.**
   - Model: a fuzzy torus of odd order N in place of (X¹,X²). `R` is the parity conjugation and `ϱ` the transpose; both are exact symmetries of V.
   - The Gaussian is the symbol-lattice Laplacian with the x¹-bonds across the antipodal seam (the line opposite to the edge) removed. This makes it exactly Markov and σ₁-reflection positive.
   - Test: the first-order Gram on OS-null products `u_D(f) v_D(h)` is **indefinite**. 1/9 to 1/2 of its eigenvalues are negative.
     - This holds for ϱ-invariant families, including sources on the time-zero slice.
     - It holds for every N, mass and family tested.
   - Controls:
     - a site-local vertex gives exactly 0;
     - a positive-type cross vertex gives a PSD form;
     - an antiferro cross vertex gives an NSD form.
   - At the Poisson order the term vanishes. The obstruction comes from the star-product shifts by θ₁ times the x²-momenta, which carry the legs across x¹ = a.
   - With parallel transverse momenta the same 2D form arises with the transverse momentum acting as a mass. So the obstruction persists at bare m = 0. The gatekeeper also confirmed it directly at m = 0 in 2D (N=31: ratio −0.54).

**Tier 3: numerical as to the continuum constant block**

5. **The negativity persists at fixed θ₁ for every odd N = 21…41 and every mass 0.7…1.5 (θ₁^{-1/2}) in the swept class, and further at N = 51 for the near-ray family.** (r3: corrected after review-r2 finding 1 and the r3 class sweep.)
   - Ratio λ_min/λ_max on the stated class (families of 9 to 225 products, sources up to 3√θ₁ from the edge; 260 runs of `sweep_r3.py`):
     - off the slice: from −0.12 to −1.39. The least eigenvalue can exceed the largest in magnitude.
     - on the slice: negative, with magnitude varying irregularly with N, mass and source lattice positions, from 3.2×10⁻⁴ to 0.36. There is no tight band. The r2 band [−10⁻¹, −3×10⁻³] was false. The review's runs (−0.356, −0.198, −0.0008) and the sweep refute it.
   - Negative fraction: 1/9 to 1/2, inclusive.
   - The near-ray ratio does not decay with N: −0.0032, −0.0048, −0.013, −0.028, −0.034 for N = 21, 25, 31, 41, 51 at m = 1.

**Not decided (h2 proper).**

6. **Functionals of the time-zero fields in R_a alone** (the strict slice marginal).
   - Here the Gaussian rotation form is positive definite: Laplace injectivity of the K₀ representation, extended to the higher chaoses by tensor powers. So the first-order test has no null direction there.
   - Positivity of the rotation form on this class at fixed coupling is open. It is a relative-bound question.

**Exact class of the no-go (items 3 for m > 0, and 4–5):**
- the constant block;
- two scalar fluctuation components, with the quartic term `V = (1/2g²)‖[u,v]‖²`;
- first order in V;
- positivity of the rotation (equivalently, by the lemma, of σ₁ for μ_s) on ϱ-invariant functionals of the closed half-space x¹ ≥ a;
- for the four-leg term: the fuzzy-torus regularisation, exact there, numerical for the continuum.

## Target and status

- **Problem A** (appH L15-24): Status OPEN. Priority CRITICAL PATH for the matrix-derived label. Completion PROGRAMME CONDITIONAL. Re-read for r2 and r3: appH PRE re-hashed `decfa75a…`/1746776, unchanged since r1.
- **Original target** (Ch17 `sec:ch17-done`, Problem A item): Assumption ass:dictionary derived, or the chains of the other critical-path problems re-derived without it. The ledger matches this; no discrepancy found.
- **Sub-target.** Route (b), sub-problem 2 (appH Missing step, L3195ff):
  - an error-controlled identification of the K₀-generated inclusion with H_D for the general (non-quadratic) matrix model;
  - item 217's reconstruction input, which item 219 made matrix-derived at the Gaussian order (L3148-3193);
  - item 219's open avenue (1), h2.
- **Dependencies.**
  - The BW step beyond the Gaussian order needs an interacting state space (item 217, L3141).
  - R-b2 as a whole also needs nonconstant backgrounds (R-b1).
- **Package classification.**
  - DERIVED within the class for items 1–2, and for item 3 at first order on null vectors. The resummed m = 0 statement is formal.
  - Bounded obstruction for item 4: exact in each regularisation, numerical for the constant block.
  - PROGRAMME-CONDITIONAL for everything downstream.
- **Critical-path set** (re-derived from Ch17 and the ledger): A, B, C, D1, E, F, G-derived, N. This matches CLAUDE.md.

## Source reading

Digest + targeted reads, as in r1 and r2. For r3 I re-read in full: review-r2.md, the review's scratch scripts (os2.py, os3.py), `verify_307.secE`/`build_gauss`/`neg`, and payload line 33-34 ("odd order \(N\)", the class sentence). appH was re-hashed at r3 start and after the cert: unchanged (`decfa75a…`/1746776). For r2 I re-read in full:
- review-r1.md and review-journal-r1.md;
- the r1 payload source and generator;
- verify_307.py section E (the `build_gauss` seam and the `ray` families).

appH was re-hashed before generation: `decfa75a5483b5e92ddf2d13548afbfe735cafbd` / 1746776, equal to the PRE pin. The manuscript passages read in r1 (appH L3108-3230, L6254ff, L15-24; ch03 L130-215) are unchanged under that pin. Labels `def:matrix-coords-ext` (ch03:189) and `ass:dictionary` (ch03:362) are unchanged; the payload adds no new `\ref`.

## Research and reasoning

### (1) Which positivity statement, and why item 219's lemma does not apply

**BW / angular quantisation.**
- For a wedge, J is CPT times the rotation by π in the transverse plane. In the Euclidean picture, Δ^{1/2} is the rotation by π in the (τ, x¹) plane, and JΔ^{1/2}AΩ = A*Ω.
- Positivity of Δ^{1/2} on wedge vectors is therefore a positivity of the π-rotation form `⟨conj(F∘R) F⟩`, with F running over Euclidean functionals that represent wedge vectors.
- **Correction (finding 4).** The ϱ-invariant part of that class consists of:
  - the vectors generated by the time-zero **fields**;
  - angular data symmetric under ψ → −ψ.
  The vectors generated by the time-zero **momenta** are ϱ-odd. On them the rotation form is minus the σ₁ form, so they are **not** in the class the lemma covers. The Δ^{1/2} correspondence used here covers the field vectors, not the momentum vectors.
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
- That would be the interacting analogue of item 219's Fock space, restricted to the field vectors, and the input item 217's BW step lacks.

### (2) First-order sign tests

**First-order criterion (exact).**
- For σ₁ with a Markov Gaussian, the OS form depends only on the conditional expectation onto the edge hyperplane. The null space is `{F : E₀[F | fields in x¹ ≤ a] = 0}`.
- For fixed F in it, `⟨conj(σ₁F)F⟩_g = g²G₁(F) + O(g⁴)`. So first-order positivity requires G₁ ≥ 0 on the null space.
- In the finite model V ≥ 0 is polynomial, so λ ↦ ⟨θF,F⟩_λ is C^∞ on [0,∞). G₁(F) < 0 at a null F therefore means RP fails for all small λ at that F. The gatekeeper confirmed this point.

**Two-point function / tadpole (Tier 1, item 3).**
- Contracting v gives u the action term (1/2g²)⟨u, Mu⟩ with M = E[ad_v²] ≥ 0. Here ad_v is HS-Hermitian, and ‖[u,v]‖² = ⟨u, ad_v² u⟩.
- ad_v²u = v²u − 2vuv + uv².
- E[v⋆v] = c·1 (constant by translation invariance), the planar part.
- E[v⋆u⋆v] has Fourier multiplier C(Θp), the position-space covariance at Θp. Its kernel is
  `∫d⁴p/(2π)⁴ e^{ipy} ∫d⁴k/(2π)⁴ C̃(k) e^{ik·Θp} = C̃(Θ⁻¹y)/((2π)⁴|det Θ|)`.
  This is a change of variables. D1 checks it in 2D against a K₀/J₀ quadrature, with relative error 2.6e-10.
- With `C̃(k) ∝ 1/(g^{μν}k_μk_ν + m²)` and `g⁻¹ = diag(θ₁²,θ₁²,θ₂²,θ₂²)`, we get `g^{μν}(Θ⁻¹w)_μ(Θ⁻¹w)_ν = |w|²_δ`. Hence `k(w) = κ'/(|w|²+m²) > 0`.
- The cross-edge action term is a negative multiple of ⟨u_<, k∗u_>⟩. Its weight `e^{+β⟨u_<,k∗u_>⟩}` is of positive type iff `(y,z) ↦ k(σ₁y − z)` is PSD on the half-space.
- **m = 0, first order on null vectors (exact).**
  - k ∝ 1/|w|², the 4D massless covariance in the δ-metric, which is reflection positive. In the transverse Fourier representation, e^{−|q|s}/|q| is completely monotone in s.
  - On null vectors `n = u(f) − E₀[u(f)|x¹ ≤ a]`, `G₁(n) = (2/g²)⟨G∘σ₁, k∗G⟩ ≥ 0`.
  - D2 (40 random 4D half-space points, 3 trials) gives min eig / max ≥ 3e-7 > 0.
- **m = 0, resummed (formal; finding 1).**
  - r1 claimed `C⁻¹ + g²M ≥ C⁻¹ > 0`. This uses the multiplier `2(C(0) − C(Θp)) ≥ 0`, which needs c = C(0) = ∞.
  - The multiplier of k∗ is C(Θp) ~ 1/|Θp|², unbounded as p → 0 for every m (the UV/IR-mixing pole).
  - With finite renormalised c, `Q(p) + m² + 2g²c − 2g²C(Θp)` is negative at small p, so the resummed measure does not exist.
  - A regulator applied consistently to c also acts on k and can destroy its complete monotonicity (the r1 caveat).
  - So the resummed statement holds only formally. The payload now says exactly this (the review's snippet).
- **m > 0 (exact).** On the x¹ axis the kernel is h(s+t) with `h(r) = 1/(r²+m²)`, which is not completely monotone (its Laplace measure sin(mλ)/m changes sign).
  - D3 gives an mpmath-certified negative quadratic form: q = −0.18 (m = 1) and q = −0.73 (m = 0.5). Teeth: the same nodes at m = 0 give no negative direction.
  - Per transverse mode the kernel is `e^{−κ√(s²+m²)}`, which is log-concave, so its 2×2 Hankel determinant is < 0 (D4). At m = 0 that determinant is exactly 0.
  - On null vectors with ϱ-even f: `G₁(n) = (2/g²)·⟨G∘σ₁, k∗G⟩` with G = G_D f. G ranges over the smooth functions in x¹ > a, so G₁ takes negative values. The local term ⟨σ₁G, cG⟩ vanishes for every regulator, because the supports are disjoint. So this holds as the regulator-removal limit.
- **Class.** Contraction of v only. The cubic scalar–connection coupling (the bubble) is not treated. The coincident value is treated as a local term.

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
  - Gaussian: the nearest-neighbour Laplacian on the N×N symbol lattice (the fuzzy kinetic Σ‖[U,φ]‖² is exactly this in symbol space). The x¹-bonds across the antipodal seam c = ±(N−1)/2 (the line opposite to the edge) are removed. The result is a σ₁-symmetric nearest-neighbour Gaussian on a cylinder segment, exactly Markov across x¹ = 0. Dirichlet legs come from solving on the + strip, and the null check (E0) is exactly 0.
  - Results (L = 2, 3, 6, 9, 10 or 15 sources; families of 4 to 225 products). Rows marked "r2" are the gatekeeper's r1 on-slice runs, reproduced by `onslice_r2.py` at m = 1.0. Rows marked "gk-r2" are the gatekeeper's review-r2 runs, and rows marked "r3" are the class-sweep extremes; both are reproduced by `onslice_r3.py`. The full class sweep is in `sweep_r3.out`:

| N | m (θ₁^{-1/2}) | family | λ_min / λ_max | ratio | negative |
|---|---|---|---|---|---|
| 21 | 1.0 | near, ϱ-even | −2.07e-4 / 2.86e-4 | −0.72 | 36/81 |
| 31 | 1.0 | near, ϱ-even | −1.55e-4 / 2.54e-4 | −0.61 | 34/81 |
| 31 | 1.0 | on slice (x²=0), near-ray | −3.45e-7 / 2.66e-5 | −0.013 | 3/9 |
| 31 | 1.0 | far (2–3√θ₁), ϱ-even | −2.47e-4 / 1.12e-3 | −0.22 | 37/81 |
| 21 | 1.0 | near, all | −9.82e-5 / 2.08e-4 | −0.47 | 98/225 |
| 25 | 0.7 | near, ϱ-even (offdef) | −3.14e-4 / 4.72e-4 | −0.67 | 37/81 |
| 35 | 1.5 | near, ϱ-even (offdef) | −4.18e-5 / 7.98e-5 | −0.52 | 37/81 |
| 27 | 1.2 | far, on slice (offdef) | −4.39e-6 / 5.30e-5 | −0.083 | 1/9 |
| 41 | 1.0 | near, ϱ-even (offdef) | −8.58e-5 / 1.36e-4 | −0.63 | 37/81 |
| 21 | 1.0 | near-ray (r2) | −1.090e-7 / 3.406e-5 | −0.0032 | 1/9 |
| 25 | 1.0 | near-ray (r2) | −1.383e-7 / 2.873e-5 | −0.0048 | 1/9 |
| 41 | 1.0 | near-ray (r2) | −4.781e-7 / 1.699e-5 | −0.028 | 1/9 |
| 51 | 1.0 | near-ray (r2; outside the payload's N range) | −6.078e-7 / 1.790e-5 | −0.034 | 2/9 |
| 41 | 1.0 | far-ray (r2) | −8.442e-8 / 2.545e-5 | −0.0033 | 1/9 |
| 21 | 1.0 | far-ray, L = 2 (r2; 4 products, outside the payload's family class) | −6.994e-6 / 4.184e-5 | −0.17 | 1/4 |
| 23 | 1.0 | far-ray (gk-r2) | −2.791e-5 / 7.836e-5 | −0.356 | 3/9 |
| 25 | 1.0 | far-ray (gk-r2) | −1.744e-5 / 8.815e-5 | −0.198 | 3/9 |
| 31 | 1.0 | far-ray (gk-r2) | −6.639e-6 / 6.919e-5 | −0.096 | 1/9 |
| 35 | 0.7 | near-ray (gk-r2) | −6.978e-7 / 3.328e-5 | −0.021 | 1/9 |
| 35 | 1.5 | far-ray (gk-r2) | −9.551e-8 / 1.604e-5 | −0.0060 | 1/9 |
| 29 | 1.5 | near-ray (gk-r2) | −7.617e-8 / 1.097e-5 | −0.0069 | 1/9 |
| 39 | 0.7 | far-ray (gk-r2) | −5.286e-8 / 6.224e-5 | −0.0008 | 1/9 |
| 33 | 1.2 | near-ray (gk-r2) | −2.589e-7 / 1.846e-5 | −0.014 | 3/9 |
| 37 | 0.7 | far-ray (gk-r2) | −3.173e-7 / 8.704e-5 | −0.0036 | 1/9 |
| 41 | 0.7 | far-ray (gk-r2) | −3.768e-7 / 5.889e-5 | −0.0064 | 1/9 |
| 39 | 0.7 | near-ray (gk-r2) | −9.767e-7 / 3.240e-5 | −0.030 | 1/9 |
| 23 | 1.0 | far, ϱ-even (gk-r2) | −7.004e-4 / 1.212e-3 | −0.578 | 34/81 |
| 39 | 0.7 | far, ϱ-even (gk-r2) | −2.229e-4 / 9.208e-4 | −0.242 | 36/81 |
| 27 | 1.5 | far, ϱ-even (gk-r2) | −1.011e-4 / 2.923e-4 | −0.346 | 36/81 |
| 33 | 0.7 | near, ϱ-even (gk-r2) | −2.697e-4 / 4.560e-4 | −0.591 | 34/81 |
| 23 | 1.2 | near, all (gk-r2) | −6.788e-5 / 1.490e-4 | −0.456 | 96/225 |
| 39 | 1.5 | far-ray (r3; smallest on-slice magnitude) | −2.719e-9 / 8.532e-6 | −0.0003 | 1/9 |
| 21 | 1.5 | near, ϱ-even (r3) | −7.453e-5 / 9.806e-5 | −0.760 | 36/81 |
| 33 | 0.7 | far, ϱ-even (r3; least off-slice magnitude) | −3.202e-4 / 2.675e-3 | −0.120 | 36/81 |
| 23 | 0.7 | far, all (r3; largest off-slice magnitude) | see `onslice_r3.out` | −1.394 | 100/225 |

  - The gatekeeper's independent script (own Weyl map, conditional-covariance legs, ±1 polarisation) gives ratios −0.63 (N=29, m=0.9), −0.53 (N=37, m=1.0) and −0.54 (N=31, m=0), each with 34 or 35 of 81 negative. These are recorded here and not in the payload; the m = 0 row is a direct 2D confirmation that the obstruction does not need m > 0.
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
- (b) relaxed to the strict time-zero-field class: no null direction, so the test is undecided (item 6).
- (d) at the two-point level: ≥ 0 at m = 0 at first order on null vectors (item 3); the resummed statement is formal.
- (g) via the N-trend: robust; the on-slice near-ray ratio does not decay up to N = 51 (item 5).

**Ranked open relaxations (as ranked by review r1; derivation-first).**
1. **Relax (b): restrict to time-zero fields only.**
   - Prove a relative bound −G₁ ≤ C·G₀ on the slice class, which has no null direction. Do it in the fuzzy torus first, then by an analytic bound using the K₀ Laplace measure.
   - Success would give a matrix-derived interacting Δ^{1/2} on the time-zero field vectors, which addresses item 217's L3141 caveat on that class.
   - This is h2 proper and the most promising avenue.
2. **Relax (f) (Euclidean splitting): interaction picture on item 219's Fock space.**
   - Treat the four-leg term as a perturbation of dΓ(ω/|θ₁|) in a Hamiltonian scheme with time x², which needs no Euclidean splitting across an edge.
   - Caveat: x² is the Moyal partner of x¹, which lies in the slice. This is the space-time noncommutative case.
3. **Relax (d): add the cubic scalar–connection bubble to the two-point test.** This decides whether item 3's first-order m = 0 positivity on null vectors survives the full one-loop self-energy. Positive-aimed, a short computation.
4. **Relax the regularisation of c.**
   - Find whether some regularisation of the coincident value keeps k reflection positive at m = 0.
   - This is needed to make the resummed statement of item 3 non-formal.
5. **(Listed only) A second-order or resummed treatment of the four-leg term.** First-order null vectors are exact, so this cannot remove the first-order failure. Item 219 already records that the c/e pairing class (GomisMehen2000) is not removed by any inner choice.

**Dropped:** my r1 avenue 6 (other regularisations of the four-leg test). Its only plausible outcome is the same no-go in a further class. Per review r1 and the 2026-11-20 directive, further no-go variants of this class are not to be dispatched. My r1 avenue 3 (a reflection with a commuting time) is subsumed in item 5 above: the GomisMehen class, listed only.

Findings that transfer upstream:
- The lemma is measure-general. It also applies to Problem B's pairing `P_*` (L6584-6586) wherever a measure is invariant under the inner π-rotation. It reduces rotation positivity of ϱ-even data to σ₁-reflection positivity of the symmetrised measure.
- The tadpole kernel identity `k = κ C̃(Θ⁻¹w)` and its sign apply to any one-loop UV/IR question on the constant block. The UV/IR formality of the resummed m = 0 statement (finding 1) applies equally there.

**Literature.** Unchanged from r1:
- Grosse–Wulkenhaar arXiv:1306.2816 and arXiv:1406.7755 (abstracts verified by me in r1; not independently checked by the gatekeeper) are consistent in method (Widder / complete monotonicity).
- Neither is cited in the payload. No citation is added.

## Claim classification

| # | Claim | Tag |
|---|---|---|
| 1 | Symmetrization lemma (any R-invariant measure, ϱ-invariant F, G) | established (exact) |
| 2 | Rotation positivity on ϱ-invariant data of x¹ ≥ a ⟺ σ₁-RP of μ_s; Gaussian holds; covers time-zero fields, not time-zero momenta | established (exact) |
| 3 | `μ_s ∝ e^{−S₂−V₊} cosh V₋`; V₊ = orientation mean; V₋ four-leg form vanishes for parallel transverse momenta | established (exact) |
| 4 | Tadpole kernel `k = κC̃(Θ⁻¹w) = κ'/(|w|²+m²)` | established (exact; D1) |
| 5 | m = 0 tadpole | first order on null vectors: exact; resummed: formal (existence not shown, UV/IR) |
| 6 | m > 0: first-order failure on ϱ-invariant null vectors | established (exact; D3/D4 certificates) |
| 7 | Four-leg term vanishes at Poisson order | established |
| 8 | Four-leg first-order Gram on null products indefinite, fuzzy torus | established within each finite model (exact algebra, numerical eigenvalues far from roundoff) |
| 9 | Same for the continuum constant block | numerical (odd N = 21–41, 260-run class sweep; near-ray to N = 51). On-slice magnitude irregular, 3×10⁻⁴ to 0.36; off-slice ratio −0.12 to −1.39 |
| 10 | 4D transfer with parallel transverse momenta | established (exact reduction) + item 8/9 |
| 11 | Strict time-zero-field class: Gaussian form PD, no null direction | established (exact) |
| 12 | h2 proper: positivity on the time-zero-field class at fixed g; interacting state space; BW beyond Gaussian | unresolved |
| 13 | Cubic bubble contribution | unresolved (not treated) |
| 14 | A regularisation of c keeping k reflection positive | unresolved (not treated) |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`. One new paragraph, inserted immediately before A's `\paragraph{Missing step.}`, directly after item 219's paragraph. No existing text is replaced.

- **Anchor** (full, exactly once in PRE, PRE line 3195): `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:`
- **Splice:** canonical replace(anchor, payload + anchor).
- **Payload:** `payload_appH_r3.crlf.tex`, generated from `payload_src_appH_r3.tex` by `make_payload_r3.py`. `payload_src_appH_r3.tex` is `payload_src_appH_r2.tex` with two edits applied exactly once by `edit_src_r3.py`: F1, the review-r2 snippet verbatim, and F2, the off-slice numbers −0.75/−0.2 changed to about −1.4/−0.1 (Decision 10). The diffs are in `diff_r2_r3.txt`. Only payload line 34 changes.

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
Functionals of the time-zero fields are \(\varrho\)-invariant, unlike those of the time-zero momenta, and so are products of fields smeared with test functions even in \(x^2\).
Positivity of the rotation form on the \(\varrho\)-invariant functionals of the fields in the closed half-space \(x^1\ge a\), among them the functionals of the time-zero fields in \(R_a\), is therefore the reflection positivity for \(\sigma_1\) of the \(\sigma_1\)-invariant measure \(\mu_s\) on these functionals.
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
For \(m=0\), \(k\) is a multiple of the covariance \(1/\lvert w\rvert^2\) of the massless field in four dimensions, which is reflection positive for \(\sigma_1\), so this coupling is of positive type and the first-order term is nonnegative on the null vectors described next.
The Gaussian measure of \(u\) with this action, the two-point function at first order with the self-energy resummed, is then reflection positive for \(\sigma_1\) by the standard criterion only formally: the Fourier multiplier of \(M\) is \(2c\) minus twice that of \(k\ast\), which grows without bound at small momenta, so it is nonnegative only for the infinite coincident value, and a regularisation of \(c\) that keeps \(k\) reflection positive is not given here.
For \(m>0\) the restriction of \(k\) to the \(x^1\) axis, a multiple of \(((s+t)^2+m^2)^{-1}\) for distances \(s,t>0\) from the edge, is not a positive kernel, since \(1/(r^2+m^2)\) is not completely monotone in \(r\).
The null vectors of the Gaussian form include the fields minus their conditional expectations given the fields in \(x^1\le a\), smeared with \(\varrho\)-invariant test functions in \(x^1>a\); on them the first-order term is a positive multiple of \(\langle G\circ\sigma_1,k\ast G\rangle\), with \(G\) the Dirichlet potential of the test function, and it takes negative values, so for \(m>0\) the rotation form fails at first order on this class (exact).
On products of such null vectors for \(u\) and for \(v\) the Gaussian form and the two-point terms vanish, and the first-order term is a negative multiple of the four-linear form of \(V\) on the four legs, two of them reflected by \(\sigma_1\).
It vanishes at the Poisson order, where the commutators of the legs are local.
In the regularisation in which the clock and shift matrices of odd order \(N\) replace the pair \((X^1,X^2)\), so that \(R\) is the conjugation by the parity matrix and \(\varrho\) the transpose, both exact symmetries of \(V\), and the Gaussian part is the nearest-neighbour Laplacian of the symbols on the \(N\times N\) lattice with the bonds that cross the line opposite to the edge removed, which makes it exactly Markov and reflection positive for \(\sigma_1\), this form is indefinite.
On families of \(9\) to \(225\) products built from Dirichlet potentials with sources within \(3\sqrt{\theta_1}\) of the edge, \(\varrho\)-invariant or not and including sources on the time-zero slice, between one ninth and one half of its eigenvalues are negative, for \(N\) from \(21\) to \(41\) at fixed \(\theta_1\) and masses from \(0.7\) to \(1.5\) in units of \(\theta_1^{-1/2}\); the ratio of the least to the largest eigenvalue lies between about \(-1.4\) and \(-0.1\) for families off the slice, and for families on it it is negative with a magnitude that varies irregularly with \(N\), the mass and the lattice positions of the sources, from below \(10^{-3}\) to about \(0.4\).
With the same legs a site-local vertex gives exactly zero, and a vertex whose cross term is of positive type gives a positive form.
When the legs carry parallel momenta in the \((x^3,x^4)\) plane the phases of \(\theta_2\) cancel, \(V_-\) does not enter, and the same form arises with that momentum acting through \(\theta_2\) as a mass, so the obstruction does not need \(m>0\).
So the four-leg term does not split across the edge into a part on each side and a cross term of positive type, because the star product shifts the legs along \(x^1\) by \(\theta_1\) times their momenta along \(x^2\), and in this regularisation the rotation form on the \(\varrho\)-invariant functionals of the closed half-space \(x^1\ge a\), and with it the reflection positivity of \(\mu_s\) for \(\sigma_1\), fails at first order; for the constant block this is a numerical statement.
On functionals of the time-zero fields in \(R_a\) alone the Gaussian form is positive definite, since the Laplace transform in the Bessel representation of the preceding paragraph is injective and the forms on the higher chaoses are its tensor powers, so the first-order test has no null direction there, and the positivity of the rotation form on that class at fixed coupling is not decided here.
These statements are for the constant block, two scalar components, the term \(V\) of the commutator-squared term at first order and the Euclidean weight of the preceding paragraph; the two-point statement treats the contraction of \(v\) only, with its coincident value as a local term, and not the cubic coupling to the connection fluctuations; the statement on the four-leg term is exact in each regularisation and numerical as to the constant block.
They do not construct an interacting state space, do not treat nonconstant backgrounds, and leave the equality of the time-zero and wedge algebras an input; beyond the Gaussian order the reconstruction remains an input.
They do not derive Assumption~\ref{ass:dictionary}, and this paragraph does not close Problem~A.
```

**Labels and refs verified** (`scripts/label_index.py`, unchanged from r1):
- `def:matrix-coords-ext`: ch03:189
- `ass:dictionary`: ch03:362

No `\label` and no `\cite` are added, and there is no bib change.

**Stale passages elsewhere.**
- None are made false.
- Item 219's sentence "beyond the Gaussian order the reconstruction remains an input" stays true and is restated.
- **Item 219's open avenue h2 (finding 5).** This paragraph decides h2 negatively only on the ϱ-invariant closed-half-space class, at first order, in the regularisation. h2 proper (the time-zero-field marginal) is not answered and remains open as a relative-bound question.
- The pending F3 pointer for appH L6588 (ledger 219) is unaffected.

**Proposed ledger wording (the review's provisional text):** "220 (307): ϱ-even rotation positivity reduced to σ₁-RP of μ_s, exact. Tadpole first order on null vectors: ≥ 0 at m=0, negative at m>0, exact; resummed m=0 statement formal. Four-leg first-order indefiniteness on the closed half-space x¹ ≥ a: exact in the fuzzy torus, numerical for the continuum. h2 proper (time-zero-field marginal) undecided. A OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL, unchanged."

## Verification scripts

Folder: `proposals/307-a-quartic-slice-positivity/`. The r1 and r2 files are kept unchanged.

| File | sha1 | Content |
|---|---|---|
| `verify_307.py` | `7d335e35973b028806cc864e87299370264955a6` | Sections A–F, unchanged from r1 |
| `onslice_r2.py` | `075f29f3a0ee5e266cf674e864acd7fae430d154` | r2 script, kept unchanged. Its band assertion is **superseded** by `onslice_r3.py`. It still prints PASS, because its seven runs happen to lie in the false band. |
| `onslice_r3.py` | `79dd291d30aa7642fa7022a4cef5d16b7a35abb4` | r3: 28 named runs, made up of the r2 pack, every review-r2 run and the r3 extremes; 26 in class. Asserts on the class: all indefinite; negative fraction in [1/9, 1/2]; on-slice ratio in [−0.45, 0) with some \|r\| < 10⁻³ and some \|r\| > 0.3; off-slice ratio in [−1.45, −0.1] with some r < −1.3 and some r > −0.13. Controls: the r2 on-slice and off-slice bands must each be violated in class. Out-of-class runs (N=51; L=2; even N) are printed with their reason. |
| `sweep_r3.py` | `382b4e5b41faad5b484ad98d6a7966b759e985a3` | r3: full class sweep (odd N 21–41 × m ∈ {0.7, 1.0, 1.2, 1.5} × 6 families) plus the check that σ₁ is a symmetry exactly for odd N; about 4 min |
| `edit_src_r3.py` | `51ba3bec0ba1960461ee8375786287f1dff2dd66` | r3: F1 (review-r2 snippet, verbatim) and F2 (off-slice numbers), each asserted to occur exactly once |
| `make_payload_r3.py` | `6ab84c109e6577d00b7e62a354e69f2d41d55306` | r3 generator: every r2 guard and control unchanged, PRE re-hash first, and a new r3 band guard: 3 required, each once (the review snippet clause, the new off-slice clause, "odd order \(N\)"); 4 forbidden (`-3\times10^{-3}`, `3\times10^{-3}`, `\(-0.75\)`, `between \(-10^{-1}\)`). Each has a control, plus an in-place reinsertion control of the r2 band. |
| `payload_src_appH_r3.tex` | `f43f94d344bbb97b6f69375280fea8c159bd246f` | Payload source (LF), 8469 B |
| `payload_appH_r3.crlf.tex` | `1388b23d2452f097d4ae50a40e8c62c7faf2df3b` | Generated CRLF payload, 8512 B |
| `appH-microscopic-proofs-spliced-r3.tex` | `3881fe214dc6d391a3c0da571b9017d0d3bd5993` | Spliced appH, 1755288 B |
| `diff_r2_r3.txt` | `04fa6e4829d7a0bfbde724611733bf58251313c0` | Unified diffs r2 → r3 of the payload source, the generator and the on-slice script |

Outputs: `onslice_r3.out`, `sweep_r3.out`, `make_payload_r3.out`, `cert-r3.log`.

**Reproduction pack** (from the repo root):

```
python proposals/307-a-quartic-slice-positivity/verify_307.py            # last line: ALL PASS (54/54)   (unchanged)
python proposals/307-a-quartic-slice-positivity/onslice_r3.py            # last line: ON/OFF-SLICE BANDS r3 PASS; 2 CTRL-FIRED; in-class runs: 26 (on-slice 17, off-slice 9)
python proposals/307-a-quartic-slice-positivity/sweep_r3.py              # ~4 min; last line: CLASS SWEEP r3 PASS
python proposals/307-a-quartic-slice-positivity/edit_src_r3.py           # 2 x "edit applied exactly once"; 8469 B
python proposals/307-a-quartic-slice-positivity/make_payload_r3.py       # rc 0, 57 CTRL-FIRED, 0 CTRL-DEAD
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/307-a-quartic-slice-positivity/appH-microscopic-proofs-spliced-r3.tex --probe "Rotation positivity of the fluctuation measure beyond the Gaussian order" --probe "from below"
```

**Expected invariants:**
- `onslice_r3.py` ratios equal the review-r2 table: −0.3561, −0.1978, −0.0008, −0.0960, −0.0210, −0.0060, −0.0069, −0.0140, −0.0036, −0.0064 on the slice; −0.5779, −0.2421, −0.3458, −0.5914, −0.4555 off it.
- r3 extremes: −0.0003 (N=39, m=1.5, far-ray); −1.3936 (N=23, m=0.7, far); −0.1197 (N=33, m=0.7, far-even); −0.7600 (N=21, m=1.5, near-even).
- `sweep_r3.py` SUMMARY lines as in the class-sweep table above. σ₁ defect is 0.0 for N = 21, 23 and 41, and 1.0 for N = 22 and 24.
- Token pins unchanged from r2: `\varrho` 12, `\sigma_1` 16, `\theta_1` 7, `\theta_2` 4, `\Theta` 3, `\mathrm` 11, `\mu_s` 5. The edits touch no pinned token.
- The 57 CTRL-FIRED lines are the 49 from r2 (24 kit; 4 escape-survival; 1 no-label; 2 scope; 4 r2-phrase; 14 token-pin) plus 8 new r3 lines (3 required-removed; 4 forbidden-injected, among them `-3\times10^{-3}`; 1 in-place r2-band reinsertion).

Generator and cert lines (verbatim from `make_payload_r3.out` and `cert-r3.log`; the CTRL lines of r2 are summarised above):

```
PRE re-hash: OK (decfa75a5483b5e92ddf2d13548afbfe735cafbd / 1746776)
full anchor occurrences in PRE: 1
anchor is the first paragraph after the item-219 paragraph: OK
payload guards: CLEAN
no citations in payload: OK
escape-survival: CLEAN
guard no-label-wording: CLEAN
guard scope-content: CLEAN (11 required, 7 forbidden)
guard r2-required-phrases: CLEAN (only formally x1, time-zero fields x3; forbidden 2)
refs: ['ass:dictionary', 'def:matrix-coords-ext']
no new labels: OK
guard r3-bands: CLEAN (required 3, forbidden 4)
CTRL-FIRED r3 required removed: 'and for families on it it is negative wi'
CTRL-FIRED r3 required removed: 'lies between about \\(-1.4\\) and \\(-0.1\\)'
CTRL-FIRED r3 required removed: 'clock and shift matrices of odd order \\('
CTRL-FIRED r3 forbidden-phrase '-3\\times10^{-3}' injected
CTRL-FIRED r3 forbidden-phrase '3\\times10^{-3}' injected
CTRL-FIRED r3 forbidden-phrase '\\(-0.75\\)' injected
CTRL-FIRED r3 forbidden-phrase 'between \\(-10^{-1}\\)' injected
CTRL-FIRED r3 r2-band reinserted in place
PRE   sha1 decfa75a5483b5e92ddf2d13548afbfe735cafbd  1746776 B
INS   sha1 1388b23d2452f097d4ae50a40e8c62c7faf2df3b  8512 B  CRLF=42
POST  sha1 3881fe214dc6d391a3c0da571b9017d0d3bd5993  1755288 B
anchor PRE line 3195, POST line 3237
payload POST lines 3195-3236
POST recomputed by slicing: sha1 3881fe214dc6d391a3c0da571b9017d0d3bd5993  1755288 B  equal=True
--- cert ---
3881fe214dc6d391a3c0da571b9017d0d3bd5993 chapters/appH-microscopic-proofs.tex (1755288 B)
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 696 pages, 4844070 bytes
probe 'Rotation positivity of the fluctuation measure beyond the Gaussian order': 1
probe 'from below': 4
throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
control (trailing space injected): git diff --check rc=2 -> FIRED
scratch trees removed: True
CERT PASS
```

- **Byte accounting:** POST − PRE = 1755288 − 1746776 = 8512 = |INS|. The payload ends in the blank-line join (CRLF CRLF), as in r1 and r2. The anchor is the full two-line anchor `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:`. It occurs once in PRE, and PRE was re-hashed at the start of the generator and again after the cert, both times `decfa75a…`/1746776.
- **Probe:** `from below` occurs 4 times in the PDF text. The phrase is not unique to this paragraph. The first probe, the paragraph title, is unique (1).

## Decisions Taken

1. **The positivity statement is posed on ϱ-invariant functionals of the closed half-space, not only on the slice (r2: field vectors, finding 4).**
   - That class is the part of Δ^{1/2}-positivity of wedge vectors that the lemma covers. It contains the vectors of the time-zero **fields** and angular data symmetric under ψ → −ψ.
   - It does not contain the time-zero **momentum** vectors, which are ϱ-odd and on which the rotation form is minus the σ₁ form. So the Δ^{1/2} correspondence used here covers the field vectors, not the momentum vectors.
   - It is exactly the class on which the lemma converts det +1 into a det −1 OS problem. It contains OS-null vectors, so the first-order test is sharp.
   - The strict time-zero-field class is recorded separately as undecided (h2 proper).
   - Rejected: reporting only the strict slice class. It has no null vectors, so a first-order test there decides nothing, and it would hide the obstruction.
2. **First order means first order in V, with the null-vector criterion.** The resummed two-point statement is now stated as formal (finding 1). The exact m = 0 statement is the first-order one on null vectors.
3. **Two scalar components (transverse) as the class.** Unchanged from r1.
4. **Fuzzy torus as the regularisation.** Unchanged from r1. The seam is the antipodal line, and the payload now says so (finding 2).
5. **The tadpole kernel is kept unregulated, and the resummed statement is marked formal.** A regularisation of c that keeps k reflection positive is recorded as open relaxation 4, not attempted here.
6. **No citation added.** Unchanged from r1.
7. **The review's snippet and Replace/with edits are applied verbatim.** I found no mathematical error in them. The phrase "described next" is kept (see the response table above).
8. **On-slice range and the L=2 run (r3: superseded in part).** In r2 I argued that the band [−10⁻¹, −3×10⁻³] held on the stated class once the L=2 run was excluded. That argument was correct about the L=2 run, which remains out of class, but the band was false, as review-r2 finding 1 shows. My r2 check had covered only seven runs at m = 1. The band is replaced by the review's snippet (Decision 10). The stated N range (odd, 21–41) is kept.
9. **Avenue 6 dropped; the review's ranked relaxations adopted (unchanged from r2).** This follows the derivation-first rule: avenue 1 (h2 proper, a relative bound on the time-zero-field class) is the next positive-aimed package.

10. **r3: the off-slice band is corrected in the same sentence instead of being kept verbatim.** The review-r2 snippet keeps "between \(-0.75\) and \(-0.2\) for families off the slice". The reviewer's five off-slice runs lie inside that band, but my full class sweep found in-class runs at −1.394, −0.760 and −0.120, so the band is false on its stated class. Keeping it would re-ship the defect that finding 1 removes for the on-slice band.
    - **Chosen:** apply the snippet verbatim (F1), then one exact-once edit (F2) changing only the two off-slice numbers to "about \(-1.4\)" and "\(-0.1\)". The new numbers cover the swept range [−1.394, −0.120]. "About" marks −1.4 as a rounded figure for the observed maximum magnitude. The assertion bound is −1.45.
    - **Rejected:**
      - Keeping −0.75/−0.2: false.
      - Restricting the stated class to the families that fit: this would be curve-fitting the class to the band.
      - Dropping the off-slice magnitude entirely: the magnitude is the evidence that off-slice families are robustly indefinite, at O(1) and not at roundoff, which matters for ranking relaxation 1.
11. **r3: no tight band is asserted anywhere.** For both families the checks are envelope checks: the stated interval holds on all in-class runs and its endpoints are attained. They are not fits. The data show no N-trend either way, so no claim about the N → ∞ magnitude is made. The continuum statement stays "numerical as to the constant block", as already worded in the payload.

## Milestone assessment

Routine. No trigger is claimed.
- The lemma is a measure-general structural result. It removes item 219's det obstruction for the field-vector part of the class Δ^{1/2} needs.
- The m = 0 tadpole positivity is exact only at first order on null vectors. The resummed statement is formal.
- The four-leg obstruction is bounded: exact in a regularisation, numerical for the constant block.
- No critical-path step is derived, and the interacting state space is not constructed.

## Status-label recommendation

Current critical-path list (Ch17 and the ledger): A, B, C, D1, E, F, G-derived, N. Problem A stays **unchanged**: OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No other labels are affected.

## Author decision needed

None.

## Remaining open step

To remove item 217's L3141 caveat (BW beyond the Gaussian order), one of these is needed:
- **(i) h2 proper.** Uniform positivity of the rotation form on the strict time-zero-field class at fixed small coupling: a first-order relative bound −G₁ ≤ C·G₀, then all orders. This is relaxation 1, the recommended next package.
- **(ii)** An interacting state space by another route: relaxation 2, the interaction picture on item 219's Fock space.

Also needed:
- the cubic bubble in the two-point test (relaxation 3);
- a regularisation of c that keeps k reflection positive, to make the resummed m = 0 statement non-formal (relaxation 4);
- the time-zero / wedge equality (still an input), and the treatment of the momentum vectors, which this class does not cover;
- nonconstant backgrounds (R-b1);
- R-b2 proper: the identification of Ad(−iK₀) with H_D for the general model.

## Special instructions for the gatekeeper

**Re-check against review r2 (r3 items):**
- Finding 1: payload line 34 contains the review's corrected clause byte for byte (`diff_r2_r3.txt`, `make_payload_r3.py` REQ3[0] exactly once). `3\times10^{-3}` is absent (guarded).
- **New deviation to adjudicate (Decision 10):** the off-slice numbers in the same sentence change from −0.75/−0.2 to about −1.4/−0.1. Please re-run off-default off-slice families, for example far (generic) at N = 23 (−1.394) and N = 21 (L = 10, about −0.9), and far-even at N = 29–33, m = 0.7 (−0.12 to −0.18), to confirm that the old band is false and the new one covers them.
- Even N is out of class: the payload says "odd order \(N\)", and `sweep_r3.py` shows the σ₁ defect for even N. Even-N runs must not be used as counterexamples to the payload's numbers, or as support for them.
- "Between one ninth and one half" is attained with equality at 18/36 (far-even, N = 21, L = 6). The statement reads as inclusive.

**Re-check against review r1 (closed in r2; unchanged):**
- Finding 1: the payload sentences at L27–28 equal the review's snippet byte for byte (`diff_r1_r2.txt`). Claim row 5 carries the review's tier.
- Findings 2–4: the six Replace/with edits, and that `time-zero data` no longer occurs in the payload.
- Finding 3: superseded by review-r2 finding 1; run `onslice_r3.py` instead of `onslice_r2.py`.
- Finding 5: no text in the proposal or the proposed ledger line says h2 proper is answered.

**Do not allow:**
- a claim that the strict time-zero-field class fails, or holds, at fixed coupling;
- a claim that the obstruction is proven for the continuum constant block (it is numerical there);
- any tight on-slice or off-slice ratio band, or any N-trend of the magnitude;
- a claim that the resummed m = 0 two-point function exists or is reflection positive non-formally;
- a claim that the m = 0 two-point positivity covers the cubic bubble;
- a claim that the class covers the time-zero momentum vectors;
- any reading that an interacting state space is constructed.
