# Proposal 308-a-slice-relative-bound, round 1 (proposed ordinal 220)

## Result

**Target.** h2 proper: rotation positivity on the **strict time-zero-field class**, beyond the Gaussian order (Problem A, route (b), sub-problem 2; avenue (1) of item 219). Problem A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. Nothing is closed.

**Headline.** The proposed relative bound −G₁ ≤ C·G₀ is **false** on the strict slice class, for every m ≥ 0. The failure is already at chaos 1 (a single smeared time-zero field), and it is located exactly at the one-particle threshold of the Gaussian Laplace measure. The first-order relative bound is therefore the wrong tool. Deciding h2 at the two-point level needs the resummed spectral criterion, and that criterion decides it in both directions:
- **m > 0** (the auxiliary mass of S₂) with J₁(mτ_q) > 0: rotation positivity of the resummed one-loop two-point function on the time-zero fields **fails**. The nonplanar continuum puts a pole on the physical sheet, off the real axis.
- **m = 0** (the matrix-action case, with no mass term): rotation positivity of the resummed one-loop two-point function on the time-zero fields **holds** for transverse momenta |q|² > x₊, where x₊ is an explicit IR scale that vanishes with the coupling.

### Tier 1: exact (derivations; scripts check the inputs and the signs)

1. **Criterion (Bernstein).**
   - For data f on R_a = {x² = 0, x¹ > a}, the rotation by π acts on Π as x¹ ↦ 2a − x¹.
   - At transverse momentum q = (p₃, p₄), the form on a single field is ∬ f̄_q(s) w_q(s+t) f_q(t). Here w_q(r) is the 2D Fourier transform in (p₁, p₂) of the two-point function at distance r.
   - By Bernstein's theorem on exponentially convex functions, this form is nonnegative for all f_q iff w_q = ∫e^{−λr} dν_q with ν_q ≥ 0 (for continuous w_q bounded at ∞, ν_q lives on [0, ∞)).
   - For the Gaussian, ν_q has density (λ² − ω_q²)^{−1/2} on λ > ω_q and is zero below, with ω_q² = (θ₂²|q|² + μ²)/θ₁². This is item 219's K₀ representation.
   - So the uniform bound −G₁ ≤ C·G₀ at chaos 1 is equivalent to ν₁ + Cν₀ ≥ 0 as measures. Below ω_q this forces ν₁ ≥ 0.
2. **One-loop self-energy (exact algebra).**
   - M = E[ad_v²] has multiplier 2c − 2C_v(Θp), with c = C_v(0).
   - C_v(Θp) is a positive multiple of φ(|p|²), where φ(s) = mK₁(m√s)/√s and |p| is the plain Euclidean length: the metric of S₂ evaluated at Θp gives |p|.
   - **Spectral identity (new, exact):** φ(s) = 1/s − m∫₀^∞ J₁(mτ) dτ/(τ² + s).
   - So the nonplanar factor has a pole at P² = −|q|² and a continuum at P² = −|q|² − τ² with weight −mJ₁(mτ)dτ.
   - When τ_q² := ω_q² − |q|² > 0, the continuum starts **below** the Gaussian threshold ω_q.
3. **First order, m > 0: no relative bound, and the first-order form is not PSD for any coupling.**
   - Below threshold (|q| < λ < ω_q) the first-order Laplace density is a positive multiple of
     (θ₁⁴τ_q⁴)^{−1}(λ² − |q|²)^{−1/2} − ∫₀^T mJ₁(mτ)dτ / (θ₁⁴(τ_q² − τ²)²√(T² − τ²)), with T² = λ² − |q|².
   - The local constant contributes only at λ ≥ ω_q (a double pole at ω_q).
   - As λ → ω_q⁻, the integral diverges like (ω_q − λ)^{−3/2}·(π/2)·mJ₁(mτ_q)/(4θ₁⁴τ_q²√(2τ_q)).
   - Since ν₀ = 0 there: if J₁(mτ_q) > 0, then G₀ + εG₁ is not PSD for **any** ε > 0, whatever the real local constant (Bernstein plus Laplace uniqueness on the open window).
4. **Every m ≥ 0: no uniform C, already from the local constant.**
   - A positive local constant (the planar 2c about the Gaussian with m²) contributes −2c times the form of C_u² = −∂C_u/∂m².
   - The ratio of C_u² to C_u at data a distance d from the edge grows like d. Continuum: rK₁(ωr)/K₀(ωr) ~ r.
   - In the fuzzy-torus lattice this ratio is strictly increasing in d, and its maximum increases with N for the orders computed. So C is not uniform in the distance from the edge, and not uniform in N (IR).
5. **Resummed one loop, m > 0: the slice positivity fails.**
   - D(z) = θ₁²z + θ₂²|q|² + μ² − 2εφ(z + |q|²), with z = P².
   - Continue D from Im z > 0 across the continuum near −ω_q². By Rouché, for fixed q ≠ 0 and small ε it has a zero z* with Im z* = πε m J₁(mτ_q)/(θ₁²τ_q)·(1 + O(ε)).
   - If J₁(mτ_q) > 0, then Im z* > 0. The zero therefore lies on the physical sheet, off the real axis. For the same small ε, D > 0 on P² ≥ 0 and is increasing there.
   - An exponentially convex w_q has a transform ∫dν_q(λ)·2πλ(λ² + z)^{−3/2}, which is analytic off (−∞, 0]. But 1/D has a pole at z*.
   - So the rotation form of the resummed one-loop two-point function is **not** nonnegative on the time-zero fields at these q.
6. **Resummed one loop, m = 0: the slice positivity holds above an IR scale (positive output).**
   - Here φ = 1/s. With x = P² + |q|² and β = (θ₂² − θ₁²)|q|² + μ²:
     1/D = x/(θ₁²(x − x₊)(x − x₋)), with x± = (−β ± √(β² + 8εθ₁²))/(2θ₁²).
   - Both residues are positive.
   - For |q|² > x₊, both poles lie at P² < 0. Then 1/D is a positive sum of K₀ kernels, ν_q ≥ 0, and the rotation form is nonnegative on the time-zero fields at that q.
   - For |q|² < x₊, one pole sits at Euclidean P² > 0. This is the IR instability of the attractive nonplanar term.

### Tier 2: exact within the regularisation (fuzzy-torus lattice Gaussian, seam cut, odd N)

7. **Gaussian rotation Gram.**
   - On strict-slice point sources it is positive definite.
   - On closed-half-space data (x¹ ≥ a, all x²) the same predicate **fails**, with at least size − N null eigenvalues (Markov: rank ≤ N). This is the required teeth: the closed half-space is the class where 307's indefiniteness lives.
8. **Mass-shift ratio monotonicity** (item 4 above). Values are printed for the orders computed only, with no envelope:
   - default N = 21, 31, 41: maxima 15.5, 30.5, 48.3;
   - off-default N = 23, 29, 37 at m = 0.7: maxima 28.2, 41.5, 61.4.

### Tier 3: numerical (checks of the exact statements, at the parameters computed)

9. **Asymptotic coefficient of item 3.** The ratio to the predicted coefficient at δ = 10⁻⁴ is 1.0 to the printed digits for 5 parameter sets. The J₁ < 0 teeth give the opposite sign.
10. **Im z* (item 5).** It equals the first-order prediction within the O(ε) correction: ratios 0.93, 0.89, 0.93, 0.99, 0.97 on the five cases computed.
11. **Argument-principle counts (item 5).** One zero in the upper box when J₁ > 0. Zero when J₁ < 0 (teeth) and when m = 0.

**What this does to h2.**
- h2 proper, posed as a first-order relative bound, is answered **negatively, exactly**, for all m ≥ 0.
- Posed correctly (resummed two-point positivity on the time-zero fields), it is:
  - **negative** at m > 0 with J₁(mτ_q) > 0;
  - **positive** at m = 0 for |q|² > x₊;
  - both at one loop (contraction of v), with c a finite local constant.
- Chaos ≥ 2 (the four-leg term on the slice), the time-zero momenta, the cubic bubble and the consistent regulator are not treated.

## Target and status

- **Problem A** (appH L15–24, re-read this task):
  - "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
  - Target: Assumption ass:dictionary derived, or the chains of the other critical-path problems re-derived without it.
  - Ch17 `sec:ch17-done` (Problem A item) matches. No discrepancy found.
- **Sub-target.** Route (b), sub-problem 2 (appH Missing step, L3195ff).
  - This is item 217's reconstruction input (i) beyond the Gaussian order. Item 219 (L3148–3193) made it matrix-derived at the Gaussian order.
  - Specifically avenue (1) of item 219 (ledger 219: "h2, first-order rotation positivity of the slice marginal"), in the strict form that 307 left undecided.
- **Dependencies.**
  - The BW step beyond the Gaussian order needs an interacting state space (item 217).
  - R-b2 as a whole needs nonconstant backgrounds (R-b1).
- **Classification of this package.**
  - DERIVED within the stated class: items 1–6, at one loop, chaos 1, with c a finite local constant.
  - PROGRAMME-CONDITIONAL downstream.
- **Critical-path set** (re-derived from CLAUDE.md, Ch17 and the ledger): A, B, C, D1, E, F, G-derived, N. Unchanged.

## Source reading

- **Mode:** digest plus targeted reads. This is not a full scan.
- **Digest:** `make_digest.py --check` printed DIGEST CURRENT. That is vacuous on the dirty tree, so I re-hashed the pin directly.
- **appH PRE pin:** re-hashed at the start and after the cert: `decfa75a5483b5e92ddf2d13548afbfe735cafbd` / 1746776, equal to the PRE pin.
- **Read in full:**
  - appH L15–24 (Problem A ledger label);
  - appH L3108–3200: item 217 (Jordan-cut modular group) and item 219 (reflection of the Gaussian measure, including its slice-positivity sentence and its GomisMehen sentence), plus the start of the Missing step;
  - ledger entries 219 and 307 (STALLED).
- **307 package:**
  - read in full: notes.md, review-r3.md, proposal-r3.md (Tier 1–3, tadpole and four-leg mechanism);
  - read in part: verify_307.py (`ft_setup`, `build_gauss`, `secE`, `secF`).
- **Labels:** `scripts/label_index.py ass:dictionary` gives the definition at ch03:362. The payload's only `\ref` is `ass:dictionary`.
- No files were unreadable.

## Research and reasoning

### (0) Why the relative-bound framing fails, in one line

ν₀ has a sharp threshold at ω_q: it vanishes below. Any first-order term that moves, splits or adds spectral weight at or below ω_q is not dominated by a multiple of ν₀.
- The elementary instance is a mass shift. Data a distance d from the edge have G₀ ~ e^{−2ωd}, while ∂_{m²}G₀ ~ d·e^{−2ωd}.
- So no C exists even for perturbations whose resummed form is trivially reflection positive.
- The correct test is the resummed spectral (Laplace) measure. Items 5–6 carry it out.

### (1) The slice form and the Bernstein criterion

- Slice data f(x¹, x³, x⁴) on x¹ > a, x² = 0. The two-point function W depends on P² = p₁² + p₂² and on q. Both C̃_u and C_v(Θp) are invariant under rotations of the (p₁, p₂) plane.
- The pairing is ∬ f̄(x) W(σ₁x − y) f(y). Fourier transforming in (x³, x⁴) gives ∫d²q ∬ f̄_q(s) w_q(s+t) f_q(t), since the separation of σ₁x and y along x¹ is s + t, with x² = 0.
- Real test functions f_q(s)cos(q·y)χ(y/L) with L → ∞ isolate one |q| (w depends on |q| only). So positivity for all data at a.e. q is necessary and sufficient.
- **Bernstein** (exponentially convex functions): a continuous w on (0, ∞) with PSD kernel w(s+t) is ∫_ℝ e^{−λr}dν, ν ≥ 0. Boundedness at ∞ restricts ν to [0, ∞).
- Gaussian: the 2D transform of 1/(θ₁²P² + M²) is K₀(Mr/θ₁)/(2πθ₁²) (C2), and K₀(tr) = ∫_t^∞ e^{−λr}(λ² − t²)^{−1/2}dλ (C1).
- A Stieltjes weight dρ(t²) on poles 1/(z + t²) therefore maps to the Laplace density ν(λ) = (1/2π)∫_{t<λ} dρ/√(λ² − t²) (Abel).

### (2) Self-energy and spectral identity

- ‖[u,v]‖² = ⟨u, ad_v² u⟩ (HS; ad_v is Hermitian for Hermitian v), with ad_v²u = v⋆v⋆u − 2v⋆u⋆v + u⋆v⋆v.
- **Planar part.** E[v⋆v] = C_v(0) = c.
- **Nonplanar part.** With e^{ik·x}⋆e^{ip·x} = e^{i(k+p)·x}e^{−(i/2)k·Θp}, the term v⋆e_p⋆v gives the phase e^{−ik·Θp}. Hence E[v⋆e_p⋆v] = C_v(Θp)e_p.
- **Evaluating C_v(Θp).** Write C̃_v(k) ∝ 1/(θ₁²(k₁² + k₂²) + θ₂²(k₃² + k₄²) + m²) and substitute k′ = θk. Then C_v(Θp) ∝ C_δ(x̃), with x̃ = (p₂, −p₁, p₄, −p₃), so |x̃| = |p|. The 4D massive covariance gives C_δ ∝ mK₁(m|x̃|)/|x̃|.
- The multiplier 2c − 2C_v(Θp) ≥ 0 because C_v(Θp) ≤ C_v(0). This is 307's tadpole statement, re-derived here and not copied.
- **Spectral identity.**
  - Integrate by parts in K₀(m√s) = ∫₀^∞ τJ₀(mτ)/(τ² + s)dτ and use −2∂_s K₀(m√s) = mK₁(m√s)/√s. This gives φ(s) = 1/s − m∫J₁(mτ)/(τ² + s)dτ.
  - Check A1 reproduces this to 10⁻¹⁵ relative or better at 8 points (s, m), including off-default. Teeth: the flipped sign fails.
  - The discontinuity is Im φ(−τ² + i0) = πmJ₁(mτ)/(2τ) (B1).
- **Classical sanity check:** k is reflection positive for m = 0 (its spectral measure is a single pole) and not for m > 0 (the continuum is signed). This matches 307's tadpole result and the non-complete-monotonicity of 1/(r² + m²).

### (3) First-order density below threshold (item 3)

- W₁ = +2ε·C̃_u²·φ(z + |q|²) (positive constant). Here C̃_u(z) = 1/(θ₁²(z + ω_q²)) is real-analytic for −z < ω_q².
- So for t < ω_q, the discontinuity of W₁ at z = −t² is C̃_u(−t²)² times that of φ. The Abel transform gives the displayed density.
- Partial fractions place the planar term, and the B- and D-terms of C̃_u²/(z + t²), at t = ω_q exactly. Their Laplace data live on [ω_q, ∞). On the open window (|q|, ω_q), the density is exactly the formula.
- **Divergence.** Put δ = τ_q − T. Then ∫ dτ/((τ_q − τ)²√(T − τ)) ≈ δ^{−3/2}∫₀^∞ du/((1 + u)²√u) = (π/2)δ^{−3/2}. Check D1 gives ratio 1.0 at δ = 10⁻⁴ on 5 parameter sets.
- **Sign.** If J₁(mτ_q) > 0, then ν₀ + εν₁ < 0 on (ω_q − η, ω_q) for some η > 0 and every ε. Suppose w₀ + εw₁ were exponentially convex. Then by Laplace uniqueness its measure would equal ν₀ + εν₁ as distributions, and on that open window this is a negative smooth function. Contradiction.
- **Range of the condition.** For θ₁ = θ₂, τ_q = μ/θ₁. With μ = m, the condition is J₁(m²/θ₁) > 0, for example 0 < m²/θ₁ < j₁,₁ ≈ 3.8317. In 307's units (m in θ₁^{−1/2}), its masses 0.7–1.5 give m² ≤ 2.25, all inside this range.

### (4) Resummed (item 5)

- **Zero on the physical sheet.**
  - D_up, the continuation of D from the upper half-plane across the cut near −ω_q², is analytic in a disc, because J₁ is entire.
  - D_up = θ₁²(z + ω_q²) + εE(z) with E bounded. By Rouché it has exactly one zero, z* = −ω_q² − εE(−ω_q²)/θ₁² + O(ε²).
  - Im E(−ω_q²) = −2Im φ(−τ_q² + i0) = −πmJ₁(mτ_q)/τ_q, so Im z* > 0 when J₁ > 0.
  - In the open upper half-plane D_up = D, so z* is a genuine zero of the physical D.
- **Positivity on the real half-line.** φ is decreasing on (0, ∞), so D is increasing on P² ≥ 0, with D(0) = θ₂²|q|² + μ² − 2εφ(|q|²) > 0 for small ε at fixed q ≠ 0. So w_q is bounded and decays.
- **Analyticity argument.** The 2D Fourier transform of e^{−λ|x|} is 2πλ/(λ² + P²)^{3/2}. With ∫dν/λ² = W(0)/(2π) < ∞, the transform of an exponentially convex w_q is analytic in ℂ∖(−∞, 0]. It agrees with 1/D on (0, ∞), hence on the connected domain minus the poles of 1/D. Since 1/D has a pole at z*, we get a contradiction.
- **Numerics (E1/E2).** The argument-principle count is 1 for J₁ > 0 (5 cases including θ₁ ≠ θ₂) and 0 for J₁(5) < 0. Newton roots agree with the predicted Im z* to O(ε).
- **Physical reading (interpretation, not claimed in the payload beyond the last sentence).** The continuum of C_v(Θp) starts at P² = −|q|², because Θ ties p₁, the momentum conjugate to the reflection direction, to x². A pole on the physical sheet off the axis is the Euclidean form of a non-causal, non-unitary propagation. This is consistent with item 219's GomisMehen remark, but it is not identified with it here.

### (5) m = 0 (item 6)

- D·x = θ₁²x² + βx − 2ε. The discriminant is positive and the product of the roots is −2ε/θ₁² < 0, so x₋ < 0 < x₊.
- Residues: r₊ = x₊/(θ₁²(x₊ − x₋)) > 0 and r₋ = x₋/(θ₁²(x₋ − x₊)) > 0 (E3 reconstructs 1/D to 10⁻¹⁵).
- For x₊ < |q|², 1/D = Σ r±/(P² + (|q|² − x±)), with both |q|² − x± > 0. So w_q = Σ r± K₀(√(|q|² − x±) r)/(2π) and ν_q ≥ 0.
- **Teeth (E4).** For |q|² < x₊ the pole sits at P² > 0 and D(0) < 0.
- **Consistent regulator.** At finite matrix size with a consistent regulator, M = 2(c − C_v(Θp)) ≥ 0 and vanishes at p = 0. Then D ≥ θ₁²P² + θ₂²|q|² + m² on P² ≥ 0, and the IR pole cannot occur. This is not computed here; it is open avenue 1.

### (6) Fork: hypotheses and relaxations (directives 2026-10-15 and 2026-11-20)

**Hypotheses of the negative statements:**
- (a) m > 0 with J₁(mτ_q) > 0;
- (b) one loop, contraction of v only;
- (c) c a finite local constant, C_v unregularised;
- (d) chaos 1;
- (e) the constant block;
- (f) Euclidean rotation positivity as the route.

**Explored in this package:**
- (a) relaxed to m = 0: positive above the IR scale (item 6).
- (a) teeth at J₁ < 0: no physical-sheet pole near threshold, positive divergence below threshold. Positivity there is **not decided**, because the continuum can still be negative inside the window.

**Ranked open avenues (derivation-first):**
1. **m = 0 with a consistent regulator (fuzzy torus).**
   - Compute the exact one-loop multiplier 2(c_N − C_{v,N}(Θp)) in the Weyl basis, which is ≥ 0. Then test the resummed slice two-point positivity at all q, including q → 0, through the spectral (Hankel / Laplace) criterion.
   - Positive-aimed. It is the matrix-derived (massless) case, and it removes the only residual obstruction in item 6.
   - It is also 307's avenue 4, now sharpened: what is needed is that the regulator keeps M ≥ 0, which is automatic at finite N.
2. **m = 0, chaos 2: the four-leg term on the strict slice, resummed.**
   - Use the ladder (Bethe–Salpeter) kernel of V in the two-particle channel, not a first-order relative bound, since item 4 shows first-order bounds fail at thresholds generically.
   - Positive-aimed: the two-particle threshold structure at m = 0 is the analogue of item 6.
3. **Cubic scalar–connection bubble at m = 0.** Does the full gauge-sector one-loop self-energy keep the pure-pole nonplanar structure (no signed continuum below threshold)? Positive-aimed, a short computation.
4. **Time-zero momenta (ϱ-odd data).** These are needed for a full reconstruction of the field algebra. They are not in the class that the symmetrisation lemma of 307 covers. Positive-aimed but harder.
5. **(Bottom; listed only)** m > 0 with J₁(mτ_q) < 0, or other auxiliary masses. The only plausible outcome is the same obstruction in a further class, and the auxiliary mass is not part of the matrix action.

**Findings that transfer upstream:**
- The threshold lesson: first-order relative bounds for reflection or rotation positivity fail whenever ν₀ has a sharp threshold. This applies verbatim to Problem B's pairing `P_*` and to any OS-type perturbative argument in the manuscript.
- The spectral identity of φ, and the sign rule "continuum below threshold with positive J₁ ⇒ physical-sheet pole", apply to every one-loop UV/IR question on the constant block.

### (7) Answer to the dispatch questions

- **Q1.** No.
  - The bound is false on the strict slice class: exactly, at chaos 1, for every m ≥ 0 (item 4).
  - For m > 0 with J₁(mτ_q) > 0, even the first-order form is not PSD for any coupling (item 3).
  - C is not uniform in the distance from the edge or in N. The obstruction is IR, at the one-particle threshold of the Gaussian Laplace measure. For m > 0 it is also UV/IR: the nonplanar continuum starts at |q| < ω_q.
- **Q2.**
  - "RP for g² < 1/C" is not available.
  - What is available exactly is the m = 0 statement: the resummed one-loop two-point function is rotation positive on the time-zero fields for |q|² > x₊. This is a reconstruction of the two-point level only, a generalized free field with two poles per q. It is not an interacting reconstruction.
  - Missing: the momenta, chaos ≥ 2 (the four-leg term), the cubic bubble, a consistent regulator (for q → 0), and positivity of the interacting measure.
  - This does **not** remove item 217's input (i) beyond the Gaussian order in any sense that the reconstruction uses. At m = 0 it shows that the one-loop two-point data on the time-zero fields are compatible with it above the IR scale. At m > 0 it shows they are incompatible.
- **Q3.**
  - Exact: items 1–6.
  - Exact within the regularisation: items 7–8, with values for the orders computed only.
  - Numerical checks: items 9–11.
  - The payload carries no decimal numbers; a guard enforces this.

### Literature

- **Bernstein, Acta Math. 52 (1929) 1–66, DOI 10.1007/BF02592679.** The record was verified by `citecheck.py`. That exponential convexity and its Laplace representation originate there (§15) is attested only by secondary sources found by search: arXiv:1604.07909, 1505.00084 and 1502.04201, abstracts and search snippets. **The section-level support is not independently verified.** The statement used is standard (also in Widder, *The Laplace Transform*, 1941, Ch. VI), which is likewise not independently verified here.
- **GomisMehen2000** is already in the manuscript. It is not cited in the payload.
- Rouché's theorem and Laplace uniqueness are standard.

## Claim classification

| # | Claim | Tag |
|---|---|---|
| 1 | Bernstein criterion for the slice form at fixed q | established (cited theorem; reduction exact) |
| 2 | Multiplier 2c − 2C_v(Θp), C_v(Θp) ∝ φ(\|p\|²); spectral identity of φ | established (exact; A1, B1) |
| 3 | m > 0, J₁(mτ_q) > 0: first-order density → −∞ at ω_q⁻; first-order form not PSD for any ε; no relative bound | established (exact; D1 with teeth D2) |
| 4 | Every m ≥ 0: a positive local constant excludes a uniform C (ratio ~ distance) | established (exact); lattice monotonicity exact in each regularisation (F3/F4) |
| 5 | Resummed, m > 0, J₁ > 0, fixed q ≠ 0, small ε: physical-sheet pole off the axis ⇒ rotation form not nonnegative on time-zero fields | established (exact; E1/E2 numerical confirmation) |
| 6 | Resummed, m = 0: two positive poles; nonnegative for \|q\|² > x₊; IR pole for \|q\|² < x₊ | established (exact; E3/E4) |
| 7 | Lattice: strict-slice Gaussian Gram PD; closed-half-space Gram singular | established within the regularisation (F1/F2) |
| 8 | Behaviour for m > 0, J₁ < 0 | unresolved |
| 9 | Chaos ≥ 2 (four-leg on slice), momenta, cubic bubble, consistent regulator, interacting measure | unresolved |
| 10 | Any interacting reconstruction / BW beyond the Gaussian order | unresolved (remains input) |

## Proposed changes

**File `chapters/appH-microscopic-proofs.tex`.**
- One new paragraph, inserted immediately before A's `\paragraph{Missing step.}`, directly after item 219's paragraph. No existing text is replaced.
- **Anchor** (full, exactly once in PRE, PRE line 3195): `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:`.
- Canonical splice: replace(anchor, payload + anchor). It is preceded by item 219's closing sentence and a blank line; the generator asserts this.
- **Payload:** `payload_appH_r1.crlf.tex`, generated from `payload_src_appH_r1.tex`.
- **307 material.** None of 307's lemma or four-leg content is imported. It is not needed: on Π the rotation acts pointwise as σ₁, so no symmetrisation is required for field data at x² = 0. The tadpole multiplier is re-derived and stated in the payload in its minimal exact form. **Flag for the gatekeeper:** this choice is deliberate. The payload is self-contained relative to items 217 and 219.

```latex
\paragraph{Rotation positivity of the one-loop two-point function on the time-zero fields at the constant block (derivation within the class; bounded obstruction; not closure).}
Keep the setting of the two preceding paragraphs and take two real scalar components \(u\) and \(v\) there, both with the weight \(\mathrm e^{-S_2}\) of the preceding paragraph and the same \(m\), and the commutator-squared term
\[
V=\frac{1}{2g_{\mathrm{YM}}^2}\bigl\|[u,v]\bigr\|^2 .
\]
For functionals of the time-zero fields of \(u\) in \(R_a\) the rotation by \(\pi\) about the edge acts as \(x^1\mapsto2a-x^1\) on \(\Pi\), and its form on the fields smeared with a test function \(f\) on \(R_a\) is fixed by the two-point function of \(u\).
Integrating out \(v\) at first order in \(V\) adds \(\tfrac{1}{2g_{\mathrm{YM}}^2}\langle u,Mu\rangle\) to the action of \(u\), with \(M=\mathbb E[\mathrm{ad}_v^2]\ge0\) and \(\mathrm{ad}_v^2u=v\star v\star u-2\,v\star u\star v+u\star v\star v\).
For a plane wave \(e_p\) one has \(\mathbb E[v\star v]=c\) and \(\mathbb E[v\star e_p\star v]=C_v(\Theta p)\,e_p\), where \(C_v\) is the covariance of \(v\) in position space and \(c=C_v(0)\) its coincident value, so the multiplier of \(M\) is \(2c-2C_v(\Theta p)\).
Evaluated at \(\Theta p\), the metric of \(S_2\) gives the Euclidean length \(\lvert p\rvert\), so \(C_v(\Theta p)\) is a positive multiple of
\[
\varphi\bigl(\lvert p\rvert^2\bigr),
\qquad
\varphi(s)=\frac{m\,K_1(m\sqrt s)}{\sqrt s}=\frac1s-m\int_0^\infty\frac{J_1(m\tau)}{\tau^2+s}\,\mathrm d\tau ,
\]
with \(K_1\) and \(J_1\) the Bessel functions of order one; the integral representation is exact.
With \(c\) taken as a finite local constant and absorbed with \(m^2\) into a constant \(\mu^2\ge0\), the two-point function of \(u\) with this self-energy resummed is a positive multiple of \(1/D\), where for momenta \(p=(p_1,p_2,q)\), \(q=(p_3,p_4)\), \(P^2=p_1^2+p_2^2\) and a constant \(\epsilon>0\) proportional to \(g_{\mathrm{YM}}^2\),
\[
D=\theta_1^2P^2+\theta_2^2\lvert q\rvert^2+\mu^2-2\epsilon\,\varphi\bigl(P^2+\lvert q\rvert^2\bigr).
\]
At fixed \(q\) the form on data \(f\) on \(R_a\) is \(\iint\overline{f_q(s)}\,w_q(s+t)\,f_q(t)\,\mathrm ds\,\mathrm dt\), with \(s\) and \(t\) the distances to the edge and \(w_q(r)\) the two-dimensional Fourier transform in \((p_1,p_2)\) of the two-point function at distance \(r\).
By Bernstein's theorem on exponentially convex functions~\cite{Bernstein1929}, a continuous \(w_q\) bounded at infinity makes this form nonnegative for every \(f_q\) exactly when \(w_q(r)=\int\mathrm e^{-\lambda r}\,\mathrm d\nu_q(\lambda)\) with a positive measure \(\nu_q\) on \([0,\infty)\); for the Gaussian measure \(\nu_q\) has the density \((\lambda^2-\omega_q^2)^{-1/2}\) on \(\lambda>\omega_q\) and vanishes below \(\omega_q\), where \(\omega_q^2=(\theta_2^2\lvert q\rvert^2+\mu^2)/\theta_1^2\), as in the Bessel representation of the preceding paragraph with \(\mu\) in place of \(m\).
The factor \(\varphi\) has a pole at \(P^2=-\lvert q\rvert^2\) and a continuum at \(P^2=-\lvert q\rvert^2-\tau^2\) of weight \(-mJ_1(m\tau)\,\mathrm d\tau\).
Write \(\tau_q^2=\omega_q^2-\lvert q\rvert^2\), which equals \(\mu^2/\theta_1^2\) for \(\theta_1=\theta_2\); for \(m>0\) and \(\tau_q>0\), which holds for \(\mu>0\) and small \(\lvert q\rvert\), the continuum begins below the threshold \(\omega_q\).
At first order in \(\epsilon\), about the Gaussian weight with \(\mu^2\) in place of \(m^2\), the density of \(\nu_q\) at \(\lvert q\rvert<\lambda<\omega_q\), where the Gaussian part vanishes, is a positive multiple of
\[
\frac{1}{\theta_1^4\tau_q^4\sqrt{\lambda^2-\lvert q\rvert^2}}
-\int_0^{T}\frac{m\,J_1(m\tau)\,\mathrm d\tau}{\theta_1^4(\tau_q^2-\tau^2)^2\sqrt{T^2-\tau^2}},
\qquad T^2=\lambda^2-\lvert q\rvert^2,
\]
and as \(\lambda\) tends to \(\omega_q\) the integral grows like \((\omega_q-\lambda)^{-3/2}\) times a positive multiple of \(J_1(m\tau_q)\), while a real local constant contributes only at \(\lambda\ge\omega_q\).
So if \(J_1(m\tau_q)>0\), as for \(0<m\tau_q<j_{1,1}\) with \(j_{1,1}\) the first positive zero of \(J_1\), then for every \(\epsilon>0\) the form at first order is negative on some data at this \(q\), whatever the real local constant, and no bound of the first-order term below by a multiple of the Gaussian form holds on the time-zero fields (exact).
For every \(m\ge0\) a positive local constant alone, such as \(2c\) about the Gaussian weight with \(m^2\), already excludes a uniform bound of this kind: its first-order term is a negative multiple of the form of \(C_u^2=-\partial C_u/\partial m^2\), with \(C_u\) the covariance of \(u\), whose ratio to the Gaussian form grows without bound with the distance of the data from the edge, and in the regularisation by the clock and shift matrices of odd order \(N\), with the Gaussian part the nearest-neighbour Laplacian of the symbols with the bonds across the line opposite to the edge removed, this ratio increases with the distance and its largest value increases with \(N\) for the orders computed.
For the resummed two-point function, if \(J_1(m\tau_q)>0\) then for fixed \(q\neq0\) and small \(\epsilon\) the function \(D\) of \(z=P^2\), continued from \(\operatorname{Im}z>0\) across the continuum near \(-\omega_q^2\), has a zero \(z_\ast\) with
\[
\operatorname{Im}z_\ast=\frac{\pi\epsilon\,m\,J_1(m\tau_q)}{\theta_1^2\,\tau_q}\bigl(1+O(\epsilon)\bigr)>0,
\]
by Rouch\'e's theorem, so \(z_\ast\) lies off the real axis on the sheet of \(D\) itself; for such \(\epsilon\) also \(D\) is positive and increasing on \(P^2\ge0\), and \(w_q\) is bounded.
A function \(w_q\) of the form above with a positive \(\nu_q\) has a transform \(\int\mathrm d\nu_q(\lambda)\,2\pi\lambda(\lambda^2+z)^{-3/2}\) that is analytic off \((-\infty,0]\), whereas \(1/D\) has a pole at \(z_\ast\); hence for these \(q\) the rotation form of the resummed one-loop two-point function is not nonnegative on the time-zero fields (exact).
For \(m=0\), the case without the mass term of \(S_2\), which the quadratic part of \(S_{\mathrm E}\) does not contain, \(\varphi(s)=1/s\), the continuum is absent, and with \(x=P^2+\lvert q\rvert^2\) and \(\beta=(\theta_2^2-\theta_1^2)\lvert q\rvert^2+\mu^2\),
\[
\frac1D=\frac{x}{\theta_1^2(x-x_+)(x-x_-)},
\qquad
x_\pm=\frac{-\beta\pm\sqrt{\beta^2+8\epsilon\theta_1^2}}{2\theta_1^2},
\]
a sum of two simple poles in \(P^2\) with positive residues; for \(\lvert q\rvert^2>x_+\) both lie at \(P^2<0\), so \(\nu_q\) is positive and the rotation form of the resummed one-loop two-point function is nonnegative on the time-zero fields at this \(q\) (exact), while for \(\lvert q\rvert^2<x_+\) one pole lies at \(P^2>0\).
For \(m>0\) both statements come from the continuum of the nonplanar part \(C_v(\Theta p)\), which depends through \(\Theta\) on the momentum \(p_1\) conjugate to the distance from the edge.
These statements are for the constant block, two scalar components, the contraction of \(v\) at one loop with its coincident value as a finite local constant, and the two-point function; the cubic coupling to the connection fluctuations, the four-leg term of \(V\) on the time-zero fields, the time-zero momenta and the higher chaoses are not treated, and a consistent regularisation of \(c\) and \(C_v\) is not given.
They do not construct an interacting state space, and for \(m=0\) the positivity of the two-point function does not give the positivity of the interacting measure; beyond the Gaussian order the reconstruction remains an input.
They do not derive Assumption~\ref{ass:dictionary}, and this paragraph does not close Problem~A.
```

**File `bib/namcg.bib`** (for the integrator; appended at the end with a CRLF separator, as in `namcg-spliced-r1.bib`):

```bibtex
@article{Bernstein1929,
  author  = {Bernstein, Serge},
  title   = {Sur les fonctions absolument monotones},
  journal = {Acta Mathematica},
  volume  = {52},
  pages   = {1--66},
  year    = {1929},
  doi     = {10.1007/BF02592679}
}
```

`python scripts/citecheck.py proposals/308-a-slice-relative-bound/bernstein.bib Bernstein1929` → `Bernstein1929                VERIFIED       doi ok`. This means only that the record exists and matches. The support for the specific theorem is as stated under Literature.

**Labels and refs.**
- `\ref{ass:dictionary}`: ch03:362 (label_index).
- No `\label` is added.
- New `\cite{Bernstein1929}` (new bib entry).

**Stale passages elsewhere.**
- None are made false.
- Item 219's slice sentence ("On data at x²=0 supported in R_a the form of the rotation is positive ...") concerns the Gaussian order and stays true.
- Item 219's "beyond the Gaussian order the reconstruction remains an input" is restated.
- Ledger 219's open avenue (1) "h2, first-order rotation positivity of the slice marginal" is answered: negatively as a first-order bound; at the resummed two-point level, negatively for m > 0 (J₁ > 0) and positively for m = 0 above the IR scale. The ledger text is for the orchestrator.

**Proposed ledger wording:** "220 (308): strict time-zero-field class, chaos 1, one loop (v contraction), c a finite local constant. First-order relative bound −G₁ ≤ CG₀ false for every m ≥ 0 (threshold; exact). m>0, J₁(mτ_q)>0: first-order form not PSD for any coupling; resummed two-point rotation form fails (physical-sheet pole; exact). m=0: resummed two-point rotation positive for |q|²>x₊ (exact). New bib Bernstein1929. A OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL, unchanged."

## Verification scripts

Folder `proposals/308-a-slice-relative-bound/`:

| File | sha1 | Content |
|---|---|---|
| `verify_308.py` | `77af9787620334fed34f1aac2bb84c94a9318751` | Sections A–F (described in the docstring); `--offdef` switches parameters; a section letter runs only that section |
| `verify_308.out` | `3f3bab9d70def00929a32f2ff19cf1ee667c199a` | default: ALL PASS (29/29), CTRL fired 11/11, about 21 s |
| `verify_308_offdef.out` | `0912548271e276db4ef27de3f414e0fa3153d871` | off-default: ALL PASS (27/27), CTRL fired 11/11 |
| `make_payload_r1.py` | `7123bd3d77e70d352ab18fcb638d67f564849c6c` | kit guards, escape survival, own guards, bib guards, splice, pins |
| `make_payload_r1.out` | `0b6b89e87d40b3b25fe1b78cffa41c4c5d42bc2b` | rc 0; 54 CTRL-FIRED lines, 0 DEAD |
| `payload_src_appH_r1.tex` | `830f9bcd2131d532575c5be9e52763c0fc2cb112` | LF source |
| `payload_appH_r1.crlf.tex` | `0443bed06d7d370a2f1689f2ba5e283386d405e6` | INS |
| `appH-microscopic-proofs-spliced-r1.tex` | `20b162e9c57c760ba15da18c042d6320f3aa7e2d` | POST |
| `bernstein.bib` / `namcg-spliced-r1.bib` | `75d4708b…` / `3bff0b6c2f1781c441b60eb817b1fb9231648f87` | bib entry / bib POST |
| `cert-r1.log` | `30a8f9be7ffcf1c4434088282777bad26fb5199d` | CERT PASS |
| `notes.md` | n/a | progress journal |

**Teeth summary (verify_308).**
- A1: the flipped continuum sign fails.
- D2: J₁ < 0 flips the divergence sign.
- D3: at m = 0 the window density is positive.
- E2: J₁ < 0 gives no physical-sheet zero.
- E4: m = 0 below the IR scale gives a Euclidean pole.
- **F2: the positive-definiteness predicate that passes on the strict slice FAILS on closed-half-space data, which is where 307's indefiniteness lives, with ≥ size − N null eigenvalues.**

All of these are CTRL-FIRED in both the default and the off-default runs. Off-default covers θ₁ ≠ θ₂ (0.5/0.8, 1.3/0.7), other masses and q, and N = 23/29/37 at m = 0.7.

### Reproduction pack

Run from the repository root:

```
python -u proposals/308-a-slice-relative-bound/verify_308.py            # expect: CTRL fired 11/11 / ALL PASS (29/29)
python -u proposals/308-a-slice-relative-bound/verify_308.py --offdef   # expect: CTRL fired 11/11 / ALL PASS (27/27)
python proposals/308-a-slice-relative-bound/make_payload_r1.py          # expect rc 0, lines below
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/308-a-slice-relative-bound/appH-microscopic-proofs-spliced-r1.tex bib/namcg.bib=proposals/308-a-slice-relative-bound/namcg-spliced-r1.bib --probe "Rotation positivity of the one-loop two-point function"
```

- Use `python -u` and do not pipe through `tail`. Output is block-buffered, and a killed run loses it.
- **Expected invariants (verify).**
  - A1 relative error ≤ 1.3e-15 at all 8 points.
  - B1 is equal to 12 digits.
  - D1 "asym ratio 1.0" with ν₁ < 0; D2 positive.
  - E1 count = 1.0 with Im z* > 0. Default z* values: −1.31871 + 0.03844457i, −1.0692251 + 0.03598329i, −0.69347041 + 0.0069265348i.
  - E3: r± > 0 and x₊ < q².
  - F1 min eig > 1e-13·max. F2 null count equals size − N (63/93/123).
  - F4 maxima 15.523, 30.454, 48.302.
- **Generator lines:**
  - `PRE re-hash: OK (decfa75a5483b5e92ddf2d13548afbfe735cafbd / 1746776)`
  - `bib guards: CLEAN` + 6 `BCTRL-FIRED`; `BIB PRE sha1 44e884dbf55a1a2322a301abf0f654522bcb2c05 46313 B; ENTRY 245 B; BIB POST sha1 3bff0b6c2f1781c441b60eb817b1fb9231648f87 46560 B`
  - `payload guards: CLEAN` + 24 kit `CTRL-FIRED`
  - escape survival CLEAN + 4 CTRL-FIRED; no-label-wording + CTRL; scope-content 11 required / 9 forbidden + CTRL; no-decimal-numbers + CTRL
  - `PRE   sha1 decfa75a5483b5e92ddf2d13548afbfe735cafbd  1746776 B`
  - `INS   sha1 0443bed06d7d370a2f1689f2ba5e283386d405e6  7690 B  CRLF=50`
  - `POST  sha1 20b162e9c57c760ba15da18c042d6320f3aa7e2d  1754466 B` (POST − PRE = 7690 = |INS|)
  - `anchor PRE line 3195, POST line 3245`; payload POST lines 3195–3244
  - `POST recomputed by slicing: ... equal=True`
  - token pins {θ₁ 11, θ₂ 4, Θ 6, ε 9, φ 5, τ_q 10, ω_q 11, J_1 9}, each ±1 rejected (16 CTRL-FIRED)
- **CERT:**
  - `sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]`
  - `undefined citations: 0, undefined references: 0, multiply defined: 0`
  - `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`
  - `Output written: 696 pages`
  - `probe ...: 1`
  - `control (trailing space injected): ... FIRED`
  - `scratch trees removed: True`
  - `CERT PASS`

## Decisions Taken

1. **h2 proper reformulated** from "first-order relative bound" to "resummed spectral criterion".
   - Reason: item 4 proves that no first-order relative bound can hold on a class whose Gaussian Laplace measure has a sharp threshold, even for perturbations that are trivially RP when resummed.
   - Keeping the relative bound as the target would steer avenues toward a provably empty goal.
   - Rejected: pursuing a Sobolev / Fock-norm relative bound (dispatch suggestion). The threshold obstruction is norm-independent, since it is a statement about measures versus distributions at λ = ω_q.
2. **Chaos 1 first.** The obstruction and the positive m = 0 result are already decided at the two-point level, exactly. The four-leg term on the slice (chaos 2) is ranked avenue 2, to be done resummed.
3. **c is treated as a finite local constant**, as in 307's class. The consistent regulator is avenue 1.
4. **No 307 import.** On Π the rotation is σ₁ pointwise, so the lemma is unnecessary for field data at x² = 0. The four-leg closed-half-space result is not needed for this package's claims. This avoids importing unintegrated numerical content.
5. **m = 0 is reported as the derivation-relevant case.** The matrix action has no mass term; the mass term of S₂ is a parameter. The m > 0 obstruction is real but sits in the auxiliary-mass class, and is ranked at the bottom for follow-up.
6. **New citation (Bernstein1929)** rather than an uncited theorem name. The record is verified; section-level support is not independently verified.
7. **No decimal numbers in the payload** (lesson from 307). The lattice statement is monotonicity "for the orders computed", and values stay in the proposal.

## Milestone assessment

Routine. This is not a critical-path step derived from the matrix theory. The m = 0 positive result is a two-point, one-loop statement with an IR condition and an unregularised local constant.

## Status-label recommendation

Critical-path list (Ch17 / ledger, re-derived): A, B, C, D1, E, F, G-derived, N. No label change. Problem A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Author decision needed

None.

## Remaining open step

To close item 217's input (i) beyond the Gaussian order on the field vectors, the following are needed:
- (i) avenue 1: m = 0 with the consistent finite-N regulator, giving positivity at all q including q → 0;
- (ii) chaos ≥ 2 at m = 0, resummed, which needs the four-leg kernel on the strict slice;
- (iii) the cubic connection bubble;
- (iv) positivity of the interacting measure, not only of its two-point function;
- (v) the time-zero momenta.

The full Problem A target additionally needs everything listed in the Missing step: the time-zero/wedge equality, the BW step beyond the Gaussian order, nonconstant backgrounds (R-b1), and the dictionary assumption itself.

## Special instructions for the gatekeeper

- **Re-derive:**
  - the spectral identity of φ and its discontinuity;
  - the Abel step (pole → Laplace density);
  - the partial-fraction claim that the planar and double-pole terms sit at λ ≥ ω_q only;
  - the Rouché sign (Im z* > 0 ⟺ J₁(mτ_q) > 0);
  - the m = 0 residues.
- **Check the Bernstein usage.** It is used only as "PSD ⇒ Laplace representation with ν ≥ 0". In the resummed argument, the analyticity of the transform also needs ∫dν/λ² < ∞; this follows from W(0) < ∞ at q ≠ 0.
- **Must not be asserted:**
  - interacting RP;
  - any statement for chaos ≥ 2, the momenta or the cubic bubble;
  - the reconstruction beyond the Gaussian order;
  - uniformity in N;
  - any numerical band.
- **Scope of the m = 0 statement.** It is conditional on |q|² > x₊ and on c being a finite local constant. It does not cover q → 0.
- **307 dependence.** 307 is not integrated, and the payload does not rely on it (Decision 4). The tadpole multiplier is re-stated with its derivation.
- **Ledger note.** The ledger entry text above refers to "first-order" and "resummed" statements separately. Keep them separate in any edit.
