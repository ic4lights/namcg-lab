# Proposal 278-b-dirac-lemmas-L-U, round 1

## Result

Lemmas L (localisation) and U (uniform Duhamel insertions) of item 277 are written out below. Item 277's R3 and R4
rest on these trace-norm estimates, which its paragraph records as "only sketched".

- **What the lemmas cover.** They give the estimates for the tube operators K_τ = K_prod + τχW, τ ∈ [0,1], and for the global less-singular extension of item 277.
- **Constants.** Every constant is explicit or given by a closed formula in a few primitive inputs:
  - the speed v = 1/(1−κδ);
  - the Kato–Rellich constant α = √2κδ/(1−κδ);
  - the graph comparison b = (1+C₀)/(1−α);
  - a local Schatten constant m_*;
  - a finite-propagation tail constant C_{j,θ}.
- **Uniformity.** All constants are uniform in τ, in the cut-off, in s ≤ s₀, in the rescaled tube radius δ/√s, and in |a| ≤ ½.

The written-out bounds give R3 and R4 with explicit remainders:
- T_n − (n²−1)/(6n)·A_G/(4πs) = O(κ²A_G) + O(√s), at the first-order level, plus a localisation error O(s⁻¹e^{−δ²/Cs});
- the R4 analogue holds.

There is no s^{-1} ln s term, for three reasons:
1. The relative densities have Gaussian decay away from Σ, so no logarithm of the tube radius arises.
2. No density is integrated pointwise, so the constants stay bounded as |a| → ½.
3. The operative hypothesis holds: the domain condition is exactly scale-invariant at each point of Σ. This is the scout's R4 hazard (Kirsten–Loya–Park), stated as a hypothesis and located where it is used. It is tested by a counter-model: a mixed extension with a length produces s^{-1+|a|} terms.

Two corrections to the brief, both derived:
- **The 1/(1−2|a|) growth is not a feature of Lemma U.**
  - It is the absolute moment of a pointwise density of order r^{-2|a|-1} with an O(1) coefficient.
  - Such a density comes only from a normal derivative that is not of Dirac form. That operator is not K-bounded on the less-singular domain and does not occur in W or V̂.
  - The |u|^k moments (k = 0, 1, 2) of the relative normal density are bounded uniformly as |a| → ½. Their convergence does not need |a| < ½.
- **Where |a| < ½ is actually used.** It is needed only to define the less-singular extension, because the two exponents −|a| and |a|−1 coincide at |a| = ½.

Manuscript change:
- Two in-line replacements in the item-277 paragraph remove "only sketched here" and "sketched, not written out".
- One new compact paragraph records the estimates.
- No label change. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

**Inputs used.** The estimates are derived given four standard inputs, each named in the payload:
- the Araki–Lieb–Thirring inequality;
- operator monotonicity of the inverse;
- the diamagnetic inequality;
- a heat-kernel diagonal bound on Σ/√s that is uniform in s. This is proved here for the sphere (the item-273 balls) and is a standard bounded-geometry input for general Σ.

## Target and status

- **Problem B** (appH `sec:status-B`, L2200 ff.).
  - Ledger label, verbatim: `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.`
  - ch17 (L121–123): "CRITICAL PATH; OPEN."
  - No discrepancy.
- **Original target (Missing step, appH L2225–2234).** Derive δS_D = 0 from the microscopic dynamics for the allowed fixed-volume variations. Establish the area term and its relation to the emergent metric without presupposing it.
- **This package's target.** Frontier chain 3, rank 9: `B.dirac-ext.lemmas-L-and-U-trace-norm-estimates-written-out`. Source: review-277-r2, "Remaining avenues 3".
  - It is a sub-lemma of item 277, which supplies the item-273 n_D > 0 Dirac premise at first order about the constant block (balls).
  - Item 273 is a supply into the Problem-B area-coefficient chain.
- **Classification.** DERIVED within the class, given the named standard inputs. The class is PROGRAMME-CONDITIONAL, as item 277 is (ass:dictionary, ass:emergent-op, ass:lorentzian).
- **Effect.** It does not touch the stationarity step.
- **Critical-path set.** Re-derived from ch17 and CLAUDE.md: A, B, C, D1, E, F, G-derived and N. No discrepancy.
- **Dependencies.**
  - item 277 (R1 Fermi identity; R2 extension, Kato–Rellich, gluing, unit speed);
  - item 275 (edge estimate; frozen densities);
  - item 274 (cone constant a² + 1/6 and the less-singular extension).

## Source reading

Digest + targeted reads. `make_digest.py --check` printed DIGEST CURRENT, which is not evidence of freshness on this dirty tree. I therefore re-hashed the live pins myself:
- appH: sha1 `c2bc9e9f45bbe4480d0aa74c5e59d8960c5b0ca5`, 1,567,674 B, CRLF (9,156 CRLF, 0 bare). This equals the item-277 POST.
- bib: `2773ecfe179dcf7de3884ed17a9f6cba53962bec`.

Read in full:
- appH L2200–2240 (ledger label, Missing step);
- appH L3969–4062 (item 275);
- appH L4063–4168 (item 277, as integrated);
- the anchor at L4169;
- the definition of the less-singular extension and of the cone constant (appH L4669);
- proposals/277: proposal-r1.md §§2–7 (the Lemma L/U sketches), proposal-r2.md, review-r1.md, review-r2.md, and payload_src_r2.tex;
- reports/sme-scout-20261223-0930.md R4 and its literature list.

grep shows that "sketched" occurs only twice in `chapters/`, both in the item-277 paragraph. No other passage records these estimates. The 3(a) literal full scan for ordinal 192 is the gatekeeper's, done separately. 3(c) does not apply: no definition, assumption, scope or status passage changes. Unreadable files: none.

## Research and reasoning

### 0. Setting, units and notation

The setting is that of item 277.
- Σ = ∂D ⊂ Π is smooth and closed, with |𝔨| ≤ κ, and κδ < √2 − 1.
- On ℝ²×Σ, K_prod = K_N + K_Σ with the less-singular extension of K_N on each eigenspace of K_Σ². W is the operator of R1.
- The tube operator is K_τ = K_prod + τχW, with Dom(K_τ) = Dom(K_prod) =: 𝒟 (Kato–Rellich, item 277).
- K^{gl}_a is the global extension, defined through the Fermi map Ψ.
- The twists are a ∈ {a_k} ∪ {0}, with |a_k| ≤ (n−1)/(2n) < ½.
- A := iK is self-adjoint and 1 − K² = 1 + A².

**Rescaling.** Use x̂ = x/√s. Then Tr e^{sK²} = Tr e^{K̂²}, where K̂ is the same construction on Σ' := Σ/√s, with:
- curvature ε = κ√s and |∇𝔨'| = s|∇𝔨|;
- area A_G/s, tube radius δ/√s, and κ'δ' = κδ.

The W coefficients in rescaled units:
- *Tangential part.* [u²𝔨(1−u²𝔨)^{-1}] has norm ≤ ε|û|/(1−κδ). Its part even in u² is (u²)²𝔨²(1−(u²)²𝔨²)^{-1}, of norm ≤ ε²|û|²/(1−κ²δ²).
- *Order zero.* −½γ^α[(1−u²𝔨)^{-1}]∂_α ln J, with ∂ ln J = −tr((1−u²𝔨)^{-1}u²∇𝔨). This is ≤ C s|∇𝔨||û|; its even part is ≤ C ε s|∇𝔨||û|².

All statements below are in rescaled units, with s ≤ s₀ ≤ 1 fixed.

**Cells.**
- A cell Q is a normal disk of radius 1 times a geodesic disk of radius 1 in Σ', in Fermi coordinates of the tube. Away from the tube, cells are unit balls of ℝ⁴.
- Fix a partition φ_Q² with Σφ_Q² = 1 and bounded overlap, and nested cut-offs φ_Q = φ_Q^{(0)} ≺ φ_Q^{(1)} ≺ … ≺ φ_Q^{(4)}. Here ≺ means "= 1 on the support of", each has gradient ≤ L, and each is supported in the radius-(1 + j/2) enlargement.
- d_Q is the distance of Q from Σ'.
- **Counting (bounded geometry).** #{Q : d ≤ d_Q < d+1} ≤ C_cov(1+d)A_G/s for d ≤ diam(Σ)/√s, and ≤ C_cov d³ beyond.

### 1. Primitive constants

**(C1) Propagation speed v = 1/(1−κδ).**
- The principal symbol of K_τ at ξ = (ξ_N, ξ_T) is σ(ξ) = γ·η with η = (ξ_N, (1+τM)ξ_T) and M = u²𝔨(1−u²𝔨)^{-1}.
- For Euclidean Clifford generators, (γ·η)² = −|η|² (skew γ). So ‖σ(ξ)‖ = |η| exactly (constants_cells C1, error 2e-15).
- 1 + τM is a convex combination of 1 and (1−u²𝔨)^{-1}, so ‖1+τM‖ ≤ 1/(1−κδ). This is attained for umbilic 𝔨 at u² = δ, τ = 1 (C1).
- The energy estimate of item 277, with φ of gradient ≤ 1/v in the product metric, gives: supp w ⊂ S ⇒ supp e^{tK}w ⊂ S_{v|t|} for every operator in the class.
- For K^{gl} the speed is 1 in the Euclidean metric. Ψ distorts distances by at most a factor 1/(1−κδ), so v also bounds K^{gl} in Fermi distance.

**(C2) Graph comparison b = (1+C₀)/(1−α).**
- Item 277 gives ‖χWw‖ ≤ α‖K_prod w‖ + C₀‖w‖ on 𝒟, with α = √2κδ/(1−κδ) < 1.
- In rescaled units C₀ collects c_Σ' = √s c_Σ and the order-zero bound √s δ|∇𝔨|/(1−κδ), so C₀ ≤ C₀(s₀).
- For w ∈ 𝒟 and τ ∈ [0,1]:
  - ‖(1−K_prod)w‖ ≤ ‖(1−K_τ)w‖ + α‖K_prod w‖ + C₀‖w‖;
  - for skew K, ‖(1−K)w‖² = ‖w‖² + ‖Kw‖², so ‖K_prod w‖ ≤ ‖(1−K_prod)w‖ and ‖w‖ ≤ ‖(1−K_τ)w‖;
  - hence (1−α)‖(1−K_prod)w‖ ≤ (1+C₀)‖(1−K_τ)w‖.
- The forms of 1 − K² are ‖(1−K)w‖² on the form domain 𝒟. So 1 − K_τ² ≥ b^{-2}(1 − K_prod²) as forms with the same form domain.
- Inversion is operator-monotone decreasing on positive invertible operators (standard; the Löwner–Heinz case r = −1). Hence (1−K_τ²)^{-1} ≤ b²(1−K_prod²)^{-1}.
- Checked on 400 random finite-dimensional skew models with no violation (C2). The threshold √2κδ/(1−κδ) = 1 ⇔ κδ = √2 − 1 is exact (sympy).

**(C3) Normal-plane diagonal.** Take a two-component block with twist a, 0 < a < ½ (a < 0 by conjugation, a = 0 free). The upper component has angular momenta ℓ − a and the lower ℓ + 1 − a, ℓ ∈ ℤ. The less-singular extension reverses the one critical Bessel order of the upper component, I_a → I_{−a}. This is the item-274 definition (appH L4669): "componentwise-regular value B₂(|a|) plus |a| from the reversed sign of the one Bessel order".

The squared operator is diagonal, with per-component diagonal heat kernel (4πt)^{-1} e^{-z} Σ_ν I_ν(z), z = r²/2t. Hence

  4πt · tr e^{tK_N²}(u,u) = S(z) + S(z) + E_a(z),

where:
- S(z) = Σ_ℓ e^{-z}I_{|ℓ−a|}(z);
- E_a(z) = e^{-z}(I_{−a} − I_a)(z) = (2/π) sin(πa) e^{-z}K_a(z) ≥ 0.

Two bounds follow:
- **S(z) ≤ 1.** S is the componentwise-regular (Friedrichs) Aharonov–Bohm diagonal. By the diamagnetic inequality, |e^{-tH_A}f| ≤ e^{-tH_0}|f| pointwise, so the diagonal is at most the free value. Checked on a grid of z ∈ [1e-8, 60] and a up to 0.499, with maximum 1.000000000000 (N1). The tooth: S + E_a reaches 15.6 near the axis, so the critical term needs its own bound.
- **z^a E_a(z) ≤ 2^a/Γ(1−a).** z^aK_a(z) is decreasing, with limit Γ(a)2^{a−1}, and e^{-z} ≤ 1. Then (2/π) sin(πa) Γ(a) 2^{a−1} = 2^a/Γ(1−a) by the reflection formula.
  - c_E := max_{[0,½]} 2^a/Γ(1−a) = 1.003957, at a = 0.067 (N2).
  - Tooth: c_E > 1, so "≤ 1" would be false.
  - The exponent a is sharp: z^{a/2}E_a is unbounded (N2-tooth).
- **Conclusion.** tr e^{tK_N²}(u,u) ≤ (4πt)^{-1}(2 + c_E z^{-|a|}), uniformly in |a| ≤ ½.

**(C4) Tangential diagonal.**
- By Lichnerowicz, −D² = ∇*∇ + R/4, and Kato's inequality gives |e^{tD²}w| ≤ e^{tρ₋}e^{tΔ}|w| with ρ₋ = max(0, −min R_{Σ'})/4 = s·max(0, −min R_Σ)/4.
- **(H_geo)** sup_y k_t^{Σ'}(y,y) ≤ (4πt)^{-1}(1 + C_geo t) for all t > 0, uniformly in s ≤ s₀.
  - *Sphere of radius ρ, proved with constant 3.* With x = t/ρ², 4πt·k_t = x Σ_l (2l+1)e^{-l(l+1)x}.
    - Use l(l+1) ≥ l² and 2l+1 ≤ 3l for l ≥ 1.
    - The function l ↦ l e^{-l²x} is unimodal with maximum (2ex)^{-1/2}, so Σ_{l≥1} l e^{-l²x} ≤ ∫₀^∞ l e^{-l²x}dl + (2ex)^{-1/2} = 1/(2x) + (2ex)^{-1/2}.
    - Hence 4πt k_t ≤ x + 3/2 + 3(x/2e)^{1/2} ≤ 3(1+x) (C3b). That is H_geo with C_geo = 1 and constant factor 3.
    - The sharper 1 + x holds numerically on a dense grid (C3). The tooth: 1 + x/3 fails.
    - The C4 example uses the sharper form; the proved form multiplies I1 by at most 3.
  - *General Σ.* This is the standard bounded-geometry heat-kernel upper bound (curvature ≤ ε² ≤ κ²s₀ and injectivity radius ≥ 1 in rescaled units). Not re-derived; recorded as an input.

**(C5) Local Schatten constant m_*.** Let φ be supported in an enlarged cell, with 0 ≤ φ ≤ 1. Set R := (1−K)^{-1}, so RR* = (1−K²)^{-1}.
1. ‖φR‖₆⁶ = Tr((φ(1−K²)^{-1}φ)³).
2. By (C2), 0 ≤ φ(1−K_τ²)^{-1}φ ≤ b²φ(1−K_prod²)^{-1}φ. By min–max the eigenvalues are dominated, so Tr((·)³) ≤ b⁶ Tr((φ(1−K_prod²)^{-1}φ)³).
3. Araki–Lieb–Thirring: Tr((B^{1/2}XB^{1/2})^r) ≤ Tr(B^{r/2}X^rB^{r/2}) for X, B ≥ 0 and r ≥ 1. With B = φ², r = 3: ≤ Tr(φ³(1−K_prod²)^{-3}φ³) = ∫φ⁶(x) tr G(x,x) dx, where G = (1−K²)^{-3} = ½∫₀^∞ t²e^{-t}e^{tK²}dt.
4. The product structure gives tr e^{tK_prod²}(x,x) = tr_N e^{tK_N²}(u,u) · tr_Σ e^{tD²}(y,y). By (C3) and (C4) this is ≤ (4πt)^{-2}(2 + c_E(2t/r²)^{|a|})·2(1 + C_geo t)e^{tρ₋}.
5. Integrate over a cell of normal radius ρ_N and tangential area |D_T|, using ∫_{|u|<ρ_N} r^{-2|a|} d²u ≤ 2πρ_N^{2−2|a|}/(2−2|a|) ≤ 2πρ_N^{2−2|a|}. This gives

   m_*⁶ := b⁶ · ½∫₀^∞ t²e^{-(1−ρ₋)t}(4πt)^{-2}·2(1+C_geo t)·[2πρ_N²|D_T| + c_E(2t)^{|a|}·2πρ_N^{2−2|a|}|D_T|] dt.

   - This is finite for ρ₋ < 1 and uniform in |a| ≤ ½, τ and s ≤ s₀.
   - Numerical example (κδ = 0.2, C₀ = 0.1, cell radius 2, ρ₋ ≤ ½, C_geo = 1): the t-integral is 26.24 (C4).
   - The tooth: for ρ₋ ≥ 1 the integral diverges. Bounded rescaled curvature is used.
6. **Global operator.** Take a quadratic partition ζ₁² + ζ₂² = 1:
   - ζ₁ = 1 for |u| ≤ 2δ/3, supported in |u| < 5δ/6, where χ = 1 and K^{gl} = Ψ^{-1}K_{τ=1}Ψ;
   - ζ₂ supported in |u| > 2δ/3.

   The IMS identity for first-order operators is Σ_i‖K(ζ_iw)‖² = ‖Kw‖² + Σ_i‖c(dζ_i)w‖². The cross terms sum to 2Re⟨Kw, c(d Σ ζ_i²/2)w⟩ = 0. It gives

   ‖w‖² + ‖Kw‖² ≥ θ(‖w‖² + Σ_i‖Kζ_iw‖²), with θ = (1 + v²L_ζ²)^{-1}.

   Take φ supported where ζ_1 = 1. Min–max for λ_j(φ(1+O)^{-1}φ) = max_V min_{w∈V} ‖φw‖²/q(w) then gives λ_j(φ(1−K^{gl,2})^{-1}φ) ≤ θ^{-1}λ_j(φ(1−K_{τ=1}²)^{-1}φ).
   - If ζ₁ is not injective on V, the minimum is 0.
   - ζ₁w ∈ 𝒟 for w ∈ Dom(K^{gl}), by the definition of the global domain and locality.
7. **Cells with |u| ≥ δ/3.** Use the partition with band [δ/6, δ/3]. On functions supported off Σ:
   - ‖Kw‖ = ‖∇_Aw‖ (flat Weitzenböck);
   - the model is the Friedrichs Laplacian −Δ_{A,F} on ℝ⁴ \ Σ, whose heat kernel is dominated by the free one (diamagnetic);
   - its diagonal is ≤ 4(4πt)^{-2} over 4 spinor components, which gives the flat integral (2.0 in the C4 example).
8. **Conclusion.** m_* bounds ‖φR‖₆ for every operator in the class, with the extra factor θ^{-1/2} = (1+v²L_ζ²)^{1/2} for K^{gl}. In rescaled units L_ζ ≲ 12√s/δ.

**(C6) Nested commutators: N₃(φ) := ‖φ R³‖₂ ≤ (1+vL)² m_*³.**
- R is the resolvent of a local K with [K, φ] = c(dφ) and ‖c(dφ)‖ ≤ v|dφ|_∞. Then [R, φ] = R c(dφ) R.
- If φ_j ≺ φ_{j+1}, then φ_j R(1−φ_{j+1}) = −φ_j[R, φ_{j+1}] = −(φ_jR) c(dφ_{j+1})(φ_{j+2}R), using c(dφ_{j+1}) = c(dφ_{j+1})φ_{j+2}.
- Expanding φ₀R³ gives four terms:
  - (φ₀R)(φ₁R)(φ₂R);
  - −(φ₀R)(φ₁R)c(dφ₂)(φ₃R)R;
  - −(φ₀R)c(dφ₁)(φ₂R)(φ₃R);
  - +(φ₀R)c(dφ₁)(φ₂R)c(dφ₃)(φ₄R)R.
- Each term contains at least three factors in S₆, and ‖R‖ ≤ 1. By Hölder, ‖·‖₂ ≤ m_*³(1 + 2vL + v²L²) = (1+vL)²m_*³.
- Since (1+A²)^{-3} = R³R*³ and ‖R*‖ ≤ 1, it follows that ‖φ(1+A²)^{-3}‖₂ ≤ N₃(φ) and ‖(1+A²)^{-3}φ‖₂ ≤ N₃(φ) (adjoint).

**(C7) Finite-propagation tail C_{j,θ}.**
- **Splitting.** Take f(λ) = λ^j e^{-θλ²}, j ≤ 2, θ ∈ [1/8, 1], with f(A) = (2π)^{-1}∫f̂(t)e^{itA}dt. Use the cut-off ψ = 1 on |t| ≤ ½ and 0 on |t| ≥ 1, built from the C¹³ smoothstep. Define f_R via f̂ψ(·/R) and g_R := f − f_R.
- **Bound.** Integration by parts gives sup_λ|λ^{k}g_R(λ)| ≤ (2π)^{-1}‖∂_t^{k}[f̂(1−ψ(·/R))]‖_{L¹}. With (1+λ²)^M ≤ 2^{M−1}(1+λ^{2M}),

  sup_λ(1+λ²)^M|g_R(λ)| ≤ B_{M,j,θ}(R) := 2^{M−1}(‖h‖₁ + ‖h^{(2M)}‖₁)/(2π), with h = f̂(1−ψ(·/R)).
- **Evaluation.** Leibniz with Hermite derivatives of the Gaussian gives B_{M,j,θ}(R) ≤ C_{M,j,θ}(1+R)^{2M+j}θ^{-(2M+j)/2}e^{-R²/(16θ)} for R ≥ 1. The constants are tabulated in fps_tail_out.txt; for M = 6, j = 0, θ = 1 the value is 2.0e15.
- **Checks.**
  - T1: B dominates the directly computed sup at three parameter points.
  - T2-tooth: the faster rate e^{-R²/8θ} gives an unbounded ratio.
- **Notation.** C_{j,θ} below denotes C_{6,j,θ}θ^{-6-j/2}.

### 2. Lemma L (localisation), written out

**Statement.**
- K₁, K₂ are in the class above: tube operators K_{τ,a} for any τ, a, or the global K^{gl}_a.
- Φ is a local unitary: multiplication by a smooth phase, or the Fermi map Ψ. It satisfies Φ(𝒟₂|_U) = 𝒟₁|_U and K₁Φw = ΦK₂w for w ∈ 𝒟₂ supported in an open set U, and it maps supports to supports isometrically up to the factor in (C1).
- φ, φ' are cut-offs of cells, with dist(supp φ ∪ supp φ', ∁U) ≥ vR and R ≥ 1.

Then, for f(λ) = λ^j e^{-θλ²} (j ≤ 2, θ ∈ [1/8, 1]):

  ‖φ[f(A₁)Φ − Φf(A₂)]φ'‖₁ ≤ 2(1+vL)⁴m_*⁶ C_{j,θ}(1+R)^{12+j}e^{-R²/(16θ)},   (L1)
  ‖φ[f(A₁)Φ − Φf(A₂)]φ'‖₂ ≤ 2(1+vL)²m_*³ C_{3,j,θ}θ^{-3-j/2}(1+R)^{6+j}e^{-R²/(16θ)}.   (L2)

The off-diagonal version, with one operator, Φ = 0 and dist(supp φ, supp φ') ≥ vR, holds with the factor 2 replaced by 1.

**Proof.**
1. **Exact part.** For |t| < R and w ∈ 𝒟₂ supported in (supp φ')_{v·0}, set y(t) := Φe^{-tK₂}w.
   - By (C1), supp e^{-tK₂}w ⊂ (supp φ')_{v|t|} ⊂ U. So y(t) ∈ 𝒟₁ and y'(t) = −ΦK₂e^{-tK₂}w = −K₁y(t).
   - A strongly differentiable solution of y' = −K₁y with y(0) = Φw is unique (the generator of a C₀ unitary group), so y(t) = e^{-tK₁}Φw.
   - By density, e^{itA₁}Φφ' = Φe^{itA₂}φ' for |t| < R. Integrating against f̂ψ(·/R) gives f_R(A₁)Φφ' = Φf_R(A₂)φ'.
2. **Tail.** The difference equals φ[g_R(A₁)Φ − Φg_R(A₂)]φ'. Φ commutes with the cut-offs, or carries them to cut-offs, and Tr is Ψ-invariant. For each operator:

   ‖φg_R(A)φ'‖₁ ≤ ‖φ(1+A²)^{-3}‖₂ · ‖(1+A²)⁶g_R(A)‖ · ‖(1+A²)^{-3}φ'‖₂ ≤ N₃(φ)N₃(φ')B_{6,j,θ}(R).

   With (C6) and (C7) this gives (L1). (L2) follows in the same way with one HS factor and M = 3. ∎

**Consequences used.**
- **(L-a) Tube localisation.** T_n(s) = Σ_k Tr_rel^{tube}(e^{K_{1,a_k}²}) + E_loc, with |E_loc| ≤ C(A_G/s)e^{-δ²(1−κδ)²/(2304 s)}·poly(δ/√s).
  - Cells Q with |u| ≤ δ/3, with Φ = Ψ, U = {|u| < 5δ/6}: the margin is ≥ δ/2 − O(√s), so R = δ(1−κδ)/(2√s).
  - Cells with |u| ≥ δ/3: in both the global and the tube relative traces, use the gauge Φ = G_Q on the ball of radius d_Q/2 ≥ δ/6 (next item).
  - Cells outside the tube image: only the global relative trace occurs, again with the gauge.
  - The constant 2304 = 16·12² is the cruder of the two radii.
  - The cell count is C(A_G/s)(1+d), plus ≤ Cd³ beyond diam(Σ)/√s; the polynomial factors are absorbed.
  - This is the e^{-δ²/Cs} of the item-277 text, with explicit C.
- **(L-b) Gauge identification.** Let Q be at distance d_Q ≥ 4 from Σ'. On the ball B_Q of radius d_Q/2 about Q, which does not meet the codimension-2 set Σ', the flat bundle with holonomy e^{2πia} is trivialised by G_Q = e^{iaθ(u)}, with θ the normal angle. Then K_a = G_QK_0G_Q^{-1} on B_Q, and Tr(φ_Q²G_QXG_Q^{-1}) = Tr(φ_Q²X). So

  |Tr(φ_Q²f(A_a)) − Tr(φ_Q²f(A_0))| ≤ 2(1+vL)⁴m_*⁶C_{j,θ}(1+R_Q)^{12+j}e^{-R_Q²/16θ}, with R_Q = d_Q/(4v).

  - G_Q depends only on u, so it commutes with tangential operators, with cut-offs and with multiplications.
  - Covariant insertions (the same expression with the connection) are intertwined by G_Q.

### 3. Lemma U (uniform insertions), written out

**Insertion class ℬ.** B is a first-order local operator, defined covariantly, with B* in the same class. On each cell it obeys

  ‖φ_Q B w‖ ≤ w_B(Q)(‖K φ̃_Q w‖ + ‖φ̃_Q w‖), with φ̃_Q ≻ φ_Q,   (B1)

uniformly over the operators of the class. By (B1) and [K, φ̃] = c(dφ̃): ‖φ_QBw‖ ≤ w_B(Q)(‖φ̃_QKw‖ + (1+vL)‖φ̃'_Qw‖) with φ̃' ≻ φ̃. So ‖φ_QB(1+|A|)^{-1}‖ ≤ (2+vL)w_B(Q).

Members (weights in rescaled units):
- **(i) Tangential operators** β^α∇_α + β⁰. By Lichnerowicz on Σ', ‖∇_Tw‖ ≤ ‖K_Σw‖ + c_{Σ'}‖w‖ ≤ ‖K_prod w‖ + c‖w‖, and then (C2) applies. Weight w_B(Q) ≤ √2 sup_{Q⁺}|β^α|·b + sup|β⁰|.
  - For χW: w ≤ Cε(1+d_Q).
  - For W_even: w ≤ C(ε²(1+d_Q)² + εs|∇𝔨|(1+d_Q)²).
- **(ii) Normal derivatives with coefficients c(u) = O(|u|),** in V̂. The edge estimate of item 275 (L3999–4005) gives ‖χr∇_uw‖ ≤ C(‖K_Nw‖ + ‖w‖), and K_N is bounded by K_prod. Weight sup_{Q⁺}|c|/|u|.
  - The edge constant is uniform in |a| ≤ ½. In the critical channel, f = r^{-a}h gives r∂_rf = r^{-a}(rh' − ah) and (∂_r + a/r)f = r^{-a}h'. So ‖χr∂_rf‖ ≤ ρ‖(∂_r + a/r)f‖ + a‖f‖. The regular lower component is handled likewise.
- **(iii) λK_N and φγ¹γ²K_N,** with weight sup|λ|, sup|φ|, since ‖K_Nw‖ ≤ ‖K_prod w‖.
- **(iv) Order-zero terms,** with weight the sup of the coefficient.
- **Excluded.** A normal derivative c∂_u with c(0) ≠ 0 that is not of Dirac form. ∂_u r^{-|a|} ∉ L²_loc for |a| > 0, so it fails (B1).

**Statement (U).** There are C, c > 0 depending only on κδ, C₀, m_*, L, v and the C_{j,θ}, and not on a, τ, s ≤ s₀ or δ/√s. For B, B' ∈ ℬ, with F(λ) = −iλe^{-λ²} (so F(A) = Ke^{K²}):

  (U1) |Tr_rel(B K_τ e^{K_τ²})| ≤ C Σ_Q w_B(Q)e^{-c d_Q²};
  (U2) |Tr_rel(B[F(A_τ) − F(A_0)])| ≤ Cτ Σ_{Q,Q'} w_B(Q)w_W(Q')e^{-c(d_Q² + d(Q,Q')²)};
  (U3) |Tr_rel(B[F(A_τ) − F(A_0) − τ ∂_τF(A_τ)|₀])| ≤ Cτ² Σ_{Q,Q',Q''} w_B(Q)w_W(Q')w_W(Q'')e^{-c(d_Q² + d(Q,Q')² + d(Q,Q'')²)}.

Here Tr_rel(X) := Tr X_a − Tr X_0, and A_τ − A_0 = iτχW.

**Proof.**

*Step 1 (single insertion, one cell).*
- Locality gives φ_Q²B = φ_Q B φ̃_Q·φ_Q + [φ_Q, B]-terms, where [φ_Q, B] = −β(dφ_Q) is of order zero, supported in Q⁺ and of weight ≤ Lw_B(Q).
- Write Ke^{K²} = (Ke^{K²/2})(e^{K²/2}), and use HS columns with Minkowski: ‖YX‖₂ ≤ w(‖φ̃KX‖₂ + ‖φ̃X‖₂) for Y satisfying (B1). Then

  |Tr(φ_Q²BKe^{K²})| ≤ ‖φ_QBφ̃_QKe^{K²/2}‖₂ ‖e^{K²/2}φ_Q‖₂ + (order-zero term) ≤ w_B(Q)[‖φ̃K²e^{K²/2}‖₂ + ‖φ̃Ke^{K²/2}‖₂ + L‖φ̃Ke^{K²/2}‖₂]·‖φ_Qe^{K²/2}‖₂.

- Each factor is ≤ N₃·sup_λ(1+λ²)³λ^ke^{-λ²/2} ≤ N₃·C. Commuting K past φ̃ costs c(dφ̃), of norm ≤ vL.
- Hence |Tr(φ_Q²BKe^{K²})| ≤ C₁ w_B(Q) for every Q and either twist.

*Step 2 (relative decay).*
- For d_Q ≥ 8 the gauge G_Q intertwines B, the cut-offs and the operators on B_Q.
- Insert φ̃_Q-type cut-offs around each factor. The off-diagonal version of (L2) bounds the cut-away pieces by C e^{-c d_Q²}. On the kept pieces, (L2) with R = d_Q/(4v) bounds the difference between the a-copy and the gauge-conjugated 0-copy.
- B's weight enters only through w_B(Q) (B1), in the same factorisation as Step 1.
- So |Tr(φ_Q²B F(A_a)) − Tr(φ_Q²B F(A_0))| ≤ C w_B(Q)e^{-c d_Q²} for d_Q ≥ 8, and ≤ 2C₁w_B(Q) ≤ C w_B(Q)e^{-c d_Q²} for d_Q < 8 after enlarging C.
- Summing over Q gives (U1).
- No cut-off near u = 0 and no pointwise density is used. The constants are those of (C1)–(C7), uniform in |a| ≤ ½.

*Step 3 (differences: weak unitary Duhamel).*
- For w, y ∈ 𝒟 (common domain, (C2)), σ ↦ ⟨y, e^{i(t−σ)A_τ}e^{iσA_0}w⟩ is C¹ with derivative ⟨y, e^{i(t−σ)A_τ}(−i)(A_τ−A_0)e^{iσA_0}w⟩. Hence

  ⟨y, (e^{itA_τ} − e^{itA_0})w⟩ = i∫₀^t ⟨(A_τ−A_0)^*e^{-i(t−σ)A_τ}y, e^{iσA_0}w⟩dσ.   (D1)

- Both sides are continuous in w ∈ L² when y ∈ 𝒟, so (D1) holds for w ∈ L² as a sesquilinear identity. This is all that is used: it is never applied to (A_τ−A_0)w ∉ 𝒟.
- For Schwartz g with ∫(1+|t|)²|ĝ| < ∞, it follows that g(A_τ) − g(A_0) = (i/2π)∫ĝ(t)∫₀^t e^{i(t−σ)A_τ}(A_τ−A_0)e^{iσA_0}dσdt, weakly. Iterating once more gives the second-order remainder with two factors (A_τ−A_0) and ∫|t|²|ĝ|.

*Step 4 (factorisation without domain regularity and without singular time integrals).*
- Write F = P·F₂·P, with P(λ) = e^{-λ²/4} and F₂(λ) = −iλe^{-λ²/2}. Then

  F(A_τ) − F(A_0) = (P_τ−P_0)F_{2,τ}P_τ + P_0(F_{2,τ}−F_{2,0})P_τ + P_0F_{2,0}(P_τ−P_0).
- Insert Step 3 into each difference. Every term of Tr(φ_Q²B[…]) is a cyclic product of the following factors:
  - two Hilbert–Schmidt factors e^{-A²/8}, localised by cells;
  - unitary groups e^{iσA} (norm 1);
  - the insertion χW from A_τ − A_0 = iτχW, and B;
  - smoothing functions of A.
- **Adjacency.** Each insertion is adjacent, after moving functions of A_τ through their own group factor e^{i(t−σ)A_τ} (they commute), to a smoothing factor of time ≥ 1/8, on its left or right. On the right, use ‖X(1+|A_τ|)^{-1}‖ for X ∈ ℬ, by (B1). On the left, use ‖(1+|A|)^{-1}X‖ = ‖X^*(1+|A|)^{-1}‖, with X^* ∈ ℬ.
- **Domain bridging.** The mismatch between functions of A_τ and of A_0 is bridged by ‖(1+|A_0|)(1+|A_τ|)^{-1}‖ ≤ b (C2).
- **No singular time integral.** Heat times are fixed (1/8, 1/4, 1/2), and the Duhamel variables σ, t enter only through unitary factors and the weight |ĝ(t)|. So no time integral is singular. This replaces the item-277 sketch's t^{-1/2}(1/2−t)^{-1/2} pairing, which a direct check shows fails at second order: K e^{tK²} K has norm ~t^{-1}.
- **Localisation of the unitary factors.** The factors e^{iσA} spread supports by v|σ| ≤ v|t|. The Gaussian weight ĝ(t) turns this into the off-diagonal factor e^{-c d(Q,Q')²} between the cell Q of the trace and the cell Q' where the W-insertion sits (partition of unity inserted next to χW). The weight there is w_W(Q').
- **Relative decay.** As in Step 2, the a-copy and the 0-copy are compared factor by factor after the gauge, giving e^{-c d_Q²}. Here min(e^{-cd_Q²}, e^{-c d(Q,Q')²}) ≤ e^{-c(d_Q² + d(Q,Q')²)/2}, which gives (U2).
- (U3) is the same argument with the second-order remainder of Step 3. ∎

### 4. Assembly: R3 and R4 with explicit remainders (Theorem A′)

**Theorem A′.** Let T_k(τ) := Tr_rel e^{K_{τ,a_k}²}. Then

  T_n(s) = Σ_k T_k(1) + E_loc = Σ_k T_k(0) + Σ_k T_k'(0) + Σ_k∫₀¹(T_k'(τ) − T_k'(0))dτ + E_loc.

- **Duhamel step.** T_k'(τ) = 2Tr_rel(χW K_τ e^{K_τ²}). Write e^{-A²} = h(A)², with h = e^{-λ²/2}. Then d/dτ Tr h_τ² = 2Tr(h_τ ∂_τh_τ), by cyclicity: ∂_τh_τ is bounded, and h_τ is HS after the cell partition and relative decay of Steps 1–2. By (D1),

  Tr(h ∂_τh) = (i/2π)∫ĥ(t)∫₀^t Tr(h e^{i(t−σ)A}(iχW)e^{iσA})dσdt = (i/2π)∫ĥ(t)·t·Tr(iχW h e^{itA})dt = Tr(iχW h h'(A)),

  using cyclicity of the HS pair (h, e^{iσA}iχW…) and h'(λ) = (2π)^{-1}∫itĥ(t)e^{itλ}dt. Hence d/dτ Tr e^{-A_τ²} = Tr(iχW·(e^{-λ²})'(A_τ)) = Tr(iχW·(−2A_τ)e^{-A_τ²}) = 2Tr(χWK_τe^{K_τ²}), relative throughout.
- **Product term.** Σ_k T_k(0) = T_n^prod = (n²−1)/(6n)·A_G/(4πs) + O(1). This is item 277: exact normal factor a_k², and the tangential heat expansion on closed Σ in integer powers of s.
- **First order, T_k'(0).** At τ = 0, W_odd contributes exactly 0 (T-parity, item 277). W_even has weight C(ε² + εs|∇𝔨|)(1+d_Q)², so by (U1) with the counting of §0,

  |T_k'(0)| ≤ C(ε² + εs|∇𝔨|)(A_G/s)Σ_{d≥0}(1+d)³e^{-cd²} = C'(κ²A_G + κ|∇𝔨|A_G√s).
- **Second order.** By (U2) with B = χW and w_W ≤ Cε(1+d) + Cs|∇𝔨|(1+d):

  |T_k'(τ) − T_k'(0)| ≤ Cτ(ε + s|∇𝔨|)²(A_G/s)Σ_{d,ℓ}(1+d)(1+d+ℓ)(1+ℓ)³e^{-c(d²+ℓ²)} = O(κ²A_G) + O(√s).
- **Total.** Summing over the n twists (constants uniform in a):

  **T_n = (n²−1)/(6n)·A_G/(4πs) + O(nκ²A_G) + O(n√s) + O(1)_{tangential} + E_loc.**

  - This is R3 of item 277, with the remainder explicit.
  - The scaling bookkeeping of the five weight classes is in C6. The tooth: the first-order W_odd term would be κA_G s^{-1/2}. It is removed by T-parity.

**R4.** Here dT_n/dε = 2Tr_rel(V̂ K_1 e^{K_1²}) (Duhamel in ε on the fixed form domain, item 277). Expand in τ:
- **(a) Product pairings.** Item 277 and item 275. The Taylor remainders of the coefficients in u are insertions with weight √s(1+d) (Lipschitz) or s(1+d)² (smooth), and (U1) gives O(s^{-1/2}) or O(1).
- **(b) First order in W.** The (V̂_principal(0), W_odd) cross term vanishes by T. The remaining first-order terms have weight ε²(1+d)², or √s·ε(1+d)² for the dimension-one data, so (U2) gives O(1).
- **(c) Second order.** The remainder has weight w_V̂·ε²(1+d)², and (U3) gives O(1).
- **Result.** dT_n/dε = (n²−1)/(6n)·δA_G/(4πs) + O(1) for base-smooth data, and O(s^{-1/2}) for L = 1 − 2N̂N̂ᵀ. This is R4 with the estimates written out.

### 5. Why no s^{-1} ln s

T_n − (n²−1)/(6n)A_G/(4πs) = O(1) uniformly excludes every term of order s^{-1}ln s, and also s^{-1/2}. The proof shows where a logarithm could have entered and why it does not.
- **(a) Large normal distance.**
  - The relative cell contributions decay like e^{-cd²} (L-b, U), so Σ_{d ≤ δ/√s}(1+d)^p e^{-cd²} converges independently of the cut-off δ/√s (C5: D = 10² and 10⁴ agree to 1e-9).
  - A relative density decaying like |û|^{-2}, i.e. a weight (1+d)^{-1} per ring, would give ln(δ/√s) = ½ln(1/s) + const (C5-tooth).
- **(b) Small normal distance.**
  - No density is integrated pointwise. The HS/Schatten bounds use only the diagonal (C3) with its integrable r^{-2|a|}.
  - The constants are uniform as |a| → ½, so no near-axis cut-off and no log arise.
- **(c) Scale.** See §6.
- **(d) Product term.** T_n^prod is exact in its normal factor and has the integer-power tangential expansion.

### 6. Scale invariance of the extension: operative hypothesis (scout R4)

**Hypothesis (SI).** At each point of Σ the domain condition of the normal model is invariant under the dilations u ↦ λu of the normal plane.

**Why it holds.**
- In the critical channel the less-singular extension keeps exactly the solution (r^{-|a|}, r^{1−|a|}) and drops (r^{|a|}, r^{|a|−1}).
- The dilation U_λw(x) = λ²w(λx) on ℝ⁴ (normal part: λ·(·)(λu)) maps r^{-|a|} to λ^{1−|a|}r^{-|a|}, which is in the same span.
- 𝒟 is the product of these sector domains, so U_λ𝒟 = 𝒟.
- This holds along the whole curved family, because the domain of K_τ is 𝒟 for all τ (Kato–Rellich).

**Where it is used.**
- **(i) Product term.** The normal relative trace is exactly a_k², independent of s (N3, K2: a² to 1e-10).
- **(ii) Uniformity.** The rescaled operators at scale s are the same construction on Σ/√s with the same domain, so the constants of §§1–3 depend on s only through ε, s|∇𝔨| and Σ/√s, all of which improve as s → 0. Without (SI) the rescaled domain would carry L/√s.

**Counter-model (teeth, klp_teeth.py).**
- Take the mixed condition c_-/c_+ = θL^{2a} in the upper critical component. It carries a length L.
- The Birman–Krein phase-shift formula gives a relative trace Tr(t) going from a (t → 0) to 0 (t → ∞):
  - t = 1e-6, 1e-4, 1e-2, 1, 1e2 give 0.329, 0.316, 0.265, 0.147, 0.046 for a = ⅓;
  - the small-t fit is a − Tr ∝ t^{0.312}, against a = 0.333.
- Inserted in T_n^prod this produces terms s^{-1+|a_k|}. Coincidences of such exponents with integer ones are where logarithms arise.
- The K1 check ties the normalisation: the t → 0 limit equals the homogeneous less-singular value a.
- **Literature.** The mechanism matches the abstracts of Kirsten–Loya–Park (arXiv:math/0511185) and Falomir–Muschietti–Pisani–Seeley (arXiv:math-ph/0303030): exotic powers and logs for non-standard extensions. I read only the abstract records via the scout report; I did not read the papers. I do not cite them in the payload. The payload's statement rests on the phase-shift computation and is marked "checked from the phase shift of the critical channel".

### 7. The 1/(1−2|a|) question (brief and review-277 wording)

- **Brief.** It asked for "the |u|² moment convergence for |a| < ½ and its 1/(1−2|a|) growth". What holds is the following (normal_model N4):
  - The relative normal density is nonnegative: ∫|ρ| = ∫ρ = a².
  - ρ ~ r^{-2|a|} at r → 0 and decays like a Gaussian.
  - Its absolute moments ∫|u|^k|ρ|d²u (k = 0, 1, 2) are bounded uniformly as |a| → ½: 0.249, 0.066, 0.031 at a = 0.499, with ratio ≤ 1.04 between a = 0.49 and 0.499.
  - They converge for all |a| < 1.
- **Where 1/(1−2|a|) actually appears.** It is the absolute moment ∫ r^{-2|a|-1}e^{-r²} r dr = Γ(½−|a|)/2 ≈ 1/(1−2|a|) (499.7 at a = 0.499). That is the density of an O(1)-coefficient non-Dirac normal derivative. Such operators are outside ℬ: they fail (B1). In this setting they arise only from the item-275 shear [Z, K₀], which the straightening removes.
- **Densities that do occur.** The densities of Ke^{K²} itself are at worst r^{-2|a|}: K annihilates the leading singular term.
- **Review-277 wording.** "the |u|² moments converge for |a| < ½" is true but not sharp. The constraint |a| < ½ is the definitional one. With 1 − 2|a_k| ≥ 1/n, a pointwise route would carry constants up to n. The trace-norm route carries none.

### 8. Literature

No source is cited in the payload, and no bib change is made. Standard results used, by name:
- Araki–Lieb–Thirring;
- Löwner operator monotonicity of t ↦ −t^{-1};
- the diamagnetic (Kato) inequality;
- the IMS localisation identity;
- uniqueness for C₀-group Cauchy problems;
- Birman–Krein (teeth only);
- the bounded-geometry heat-kernel upper bound (input H_geo for non-spherical Σ).

These are textbook results. I did not fetch records for them this round. The KLP and FMPS arXiv records are taken from the scout report (abstract level) and are not independently verified by me.

## Claim classification

| # | Claim | Class |
|---|---|---|
| L0 | (C1) speed v = 1/(1−κδ), with exact Clifford norm, attained | established (exact; C1) |
| L1 | (C2) b = (1+C₀)/(1−α) and the form/inverse comparison | established (given Löwner monotonicity, standard) |
| L2 | (C3) diagonal bound (4πt)^{-1}(2 + c_E z^{-\|a\|}), c_E = 1.003957, uniform in \|a\| ≤ ½ | established (diamagnetic inequality, standard; monotonicity of z^aK_a; numerics N1, N2 as checks) |
| L3 | (C4) sphere tangential bound 4πt k ≤ 3(1 + t/ρ²) | established (elementary proof, C3b); the sharper 1 + t/ρ² is numerical only (C3); general Σ: **input H_geo** (standard bounded geometry, not re-derived) |
| L4 | (C5) local Schatten m_* for tube and global operators | conditional on ALT (standard) and H_geo |
| L5 | (C6) N₃ ≤ (1+vL)²m_*³ | established (algebra + Hölder) |
| L6 | (C7) FPS tail B_{M,j,θ}, constants tabulated | established (integration by parts; numeric constants, T1/T2) |
| L7 | Lemma L (L1), (L2), (L-a), (L-b) | derived, given L1–L6 |
| L8 | Insertion class ℬ: membership of W, V̂ pieces; exclusion of non-Dirac O(1) ∂_u | derived (Lichnerowicz; item-275 edge estimate, whose constant is uniform in \|a\| ≤ ½ as shown) |
| L9 | Lemma U (U1)–(U3), constants uniform in a, τ, s, δ/√s | derived, given L1–L8; weak Duhamel (D1) established |
| L10 | Theorem A′: R3 with remainder O(nκ²A_G) + O(n√s) + O(1) + E_loc | derived within the class (PROGRAMME-CONDITIONAL setting of item 277) |
| L11 | R4 remainders O(1) / O(s^{-1/2}) | derived within the class |
| L12 | No s^{-1} ln s; mechanism (Gaussian relative decay; no pointwise densities; SI) | derived (consequence of L10); C5 teeth |
| L13 | (SI) holds for the less-singular extension along the curved family | established (exact dilation covariance of the domain) |
| L14 | Mixed extension gives s-dependence with power t^{\|a\|} | numerical illustration (klp_teeth); literature mechanism not independently verified |
| L15 | 1/(1−2\|a\|) is the absolute moment of a non-Dirac O(1) normal-derivative density, outside ℬ; moments k = 0, 1, 2 of ρ_rel uniformly bounded; ρ_rel ≥ 0 | established (exact Γ formula; numerics N4) |
| U1 | Nonconstant backgrounds at finite amplitude; second order in the variation; s⁰; matrix-state selection; ass:EE | unresolved (not claimed) |

## Proposed changes

**File:** the appH chapter file only. PRE sha1 `c2bc9e9f45bbe4480d0aa74c5e59d8960c5b0ca5`, 1,567,674 B. Three edits are applied in this order by make_payload_r1.py. bib is untouched (`2773ecfe179dcf7de3884ed17a9f6cba53962bec`).

**Edit 1 (in-line, item-277 paragraph, PRE L4116–4117; occurs exactly once).**
- Replace the bytes
  `phase; the trace-norm estimates, from finite propagation speed and the local trace ideals of the resolvent, are only\r\nsketched here.`
- with
  `phase; the trace-norm estimates, from finite propagation speed and the local trace ideals of the resolvent, are\r\nwritten out in the next paragraph.`
- The rest of the sentence and paragraph is kept.

**Edit 2 (in-line, item-277 closer, PRE L4160–4161; occurs exactly once).**
- Replace
  `constant proper-time limits; the\r\ntrace-norm estimates of the localisation and of the remainders of the Duhamel expansion are sketched, not written out.`
- with
  `constant proper-time limits; the\r\ntrace-norm estimates of the localisation and of the remainders of the Duhamel expansion are those of the next\r\nparagraph, with the inputs stated there.`
- The closer otherwise stays, including its single status line.

**Edit 3 (insertion).**
- *Anchor.* Pure insertion immediately before `\paragraph{The interface-deformed cone operator (model classification; not closure).}`. It occurs once, at PRE L4169, preceded by `CONDITIONAL.\r\n\r\n`, by canonical splice. Nothing is replaced.
- *Bytes.* INS = payload_r1_crlf.tex, sha1 `4460d59241abcd402a6fe26891de4d693f0bf16c`, 8,501 B, with 103 CRLF and ASCII only.
- *Labels.* No `\ref`, `\label` or `\cite`.
- *Closer.* One status line.

```latex
\paragraph{The trace-norm estimates for the curved closed boundary (derivation within the class; not closure).}
The estimates used in the preceding paragraph are the following. In units with \(s=1\) the surface is
\(\Sigma/\sqrt s\), with curvature \(\varepsilon=\kappa\sqrt s\), area \(A_G/s\) and tube radius \(\delta/\sqrt s\); the
coefficients of \(W\) are at most \(\varepsilon\lvert u\rvert/(1-\kappa\delta)\) on the tangential derivatives and of order
\(s\lvert\nabla\mathfrak k\rvert\lvert u\rvert\) in order zero. Let \(K\) be \(K_{\mathrm{prod}}+\tau\chi W\),
\(0\le\tau\le1\), for a twist \(a\), \(\lvert a\rvert<\tfrac12\), or the extension of the preceding paragraph, and
\(A=\mathrm iK\).

\emph{Constants.} The principal symbol of \(K\) is \(\gamma\cdot(\xi_N,(1+\tau M)\xi_T)\), with
\(M=u^2\mathfrak k(1-u^2\mathfrak k)^{-1}\), and \(\lvert\gamma\cdot\eta\rvert=\lvert\eta\rvert\), so \(K\) propagates with
speed at most \(v=1/(1-\kappa\delta)\) in the product metric. With \(\alpha=\sqrt2\,\kappa\delta/(1-\kappa\delta)<1\) and
\(C_0\) the constant of the relative bound, \(\lVert(1-K_{\mathrm{prod}})w\rVert\le b\lVert(1-K)w\rVert\) with
\(b=(1+C_0)/(1-\alpha)\). Hence \(1-K^2\ge b^{-2}(1-K_{\mathrm{prod}}^2)\) as forms on the common domain, and
\((1-K^2)^{-1}\le b^2(1-K_{\mathrm{prod}}^2)^{-1}\).

\emph{Local trace ideals.} On a two-component block of the normal plane, with \(z=\lvert u\rvert^2/2t\), the diagonal of
\(e^{tK_N^2}\) is at most \((4\pi t)^{-1}(2+c_Ez^{-\lvert a\rvert})\). The regular Bessel orders give at most the free
value, by the diamagnetic inequality, and the reversed order adds
\(\tfrac2\pi\sin(\pi\lvert a\rvert)\,e^{-z}K_{\lvert a\rvert}(z)\le c_Ez^{-\lvert a\rvert}\), with
\(c_E=\max_{0\le x\le1/2}2^x/\Gamma(1-x)<1.005\). For \(\varphi\) supported in a cell of unit size, the inequality above,
the Araki--Lieb--Thirring inequality and the product heat kernel give
\[
  \lVert\varphi(1-K)^{-1}\rVert_6^6\le b^6\int\varphi^6(x)\,\frac12\int_0^\infty t^2e^{-t}
  \operatorname{tr}e^{tK_{\mathrm{prod}}^2}(x,x)\,\mathrm dt\,\mathrm dx=:m_*^6 .
\]
This is finite and uniform in \(\lvert a\rvert\le\tfrac12\), in \(\tau\) and in \(s\le s_0\), given a bound on the heat
kernel of \(\Sigma/\sqrt s\) that is uniform in \(s\); on a sphere of radius \(\rho\), \(4\pi t\,k_t\le3(1+t/\rho^2)\).
For the operator of the preceding paragraph the same holds with a factor from a quadratic partition of unity
\(\sum_i\zeta_i^2=1\), since \(\sum_i\lVert K\zeta_iw\rVert^2=\lVert Kw\rVert^2+\sum_i\lVert c(\mathrm d\zeta_i)w\rVert^2\),
and with the flat bound away from \(\Sigma\). Commuting cut-offs through the resolvent,
\([(1-K)^{-1},\varphi]=(1-K)^{-1}c(\mathrm d\varphi)(1-K)^{-1}\), gives
\(\lVert\varphi(1-K)^{-3}\rVert_2\le(1+vL)^2m_*^3\) for nested cut-offs with gradients at most \(L\).

\emph{Localisation.} Write \(f(A)=(2\pi)^{-1}\int\hat f(t)e^{\mathrm itA}\,\mathrm dt\) for
\(f(\lambda)=\lambda^je^{-\theta\lambda^2}\), \(j\le2\), \(\theta\le1\), and let \(f_R\) have \(\hat f\) cut off smoothly
at \(\lvert t\rvert=R\ge1\). Suppose \(K_1\) and \(K_2\) agree up to a local unitary \(\Phi\), a gauge phase or the map
of the Fermi tube, on the \(vR\)-neighbourhood of the supports of \(\varphi\) and \(\varphi'\). By finite propagation
speed the parts \(f_R\) then agree, and
\[
  \lVert\varphi[f(A_1)\Phi-\Phi f(A_2)]\varphi'\rVert_1
  \le2(1+vL)^4m_*^6\,C_{j,\theta}(1+R)^{12+j}e^{-R^2/16\theta},
\]
where \(\sup_\lambda(1+\lambda^2)^6\lvert f-f_R\rvert\le C_{j,\theta}(1+R)^{12+j}e^{-R^2/16\theta}\) follows from the
\(L^1\) norms of the derivatives of the cut transform up to order \(12\), and \(m_*\) is the larger of the two
constants. Summed over cells, this replaces the
operator of the preceding paragraph by the tube operator up to \(O(s^{-1}e^{-\delta^2/Cs})\). On a cell at distance
\(d\) from \(\Sigma\) it identifies the copy with holonomy with the copy without, through the gauge phase, up to
\(O(e^{-cd^2})\).

\emph{Insertions.} Let \(B\) be bounded relative to \(K\) on each cell \(Q\), with weight \(w_B(Q)\):
\[
  \lVert\varphi_QBw\rVert\le w_B(Q)\bigl(\lVert K\tilde\varphi_Qw\rVert+\lVert\tilde\varphi_Qw\rVert\bigr),
\]
where \(\tilde\varphi_Q=1\) near the support of \(\varphi_Q\). This covers the tangential terms of \(W\) and \(\hat V\), by the
Lichnerowicz bound; the normal terms whose coefficients vanish at \(u=0\), by the edge estimate; \(\lambda K_N\) and
\(\varphi\gamma^1\gamma^2K_N\); and the terms of order zero. Each trace is split over cells and factorised into two
Hilbert--Schmidt factors \(\varphi_Qe^{\theta K^2}\) and bounded factors. Each insertion is taken together with an
adjacent heat factor, on the left or, through its adjoint, on the right. A difference \(g(A_\tau)-g(A_0)\) is written as
\[
  \frac{\mathrm i}{2\pi}\int\hat g(t)\int_0^te^{\mathrm i(t-\sigma)A_\tau}(A_\tau-A_0)
  e^{\mathrm i\sigma A_0}\,\mathrm d\sigma\,\mathrm dt ,
\]
which holds weakly on the common domain, and this is iterated at second order. No insertion then acts on the range of
another, and no time integral is singular. With the gauge phases, and with \(F(\lambda)=-\mathrm i\lambda e^{-\lambda^2}\),
\[
  \lvert\operatorname{Tr}_{\mathrm{rel}}(BKe^{K^2})\rvert\le C\sum_Qw_B(Q)e^{-cd_Q^2},
\]
\[
  \lvert\operatorname{Tr}_{\mathrm{rel}}(B[F(A_\tau)-F(A_0)])\rvert
  \le C\tau\sum_{Q,Q'}w_B(Q)w_W(Q')e^{-c(d_Q^2+d(Q,Q')^2)},
\]
with the analogue for two factors \(w_W\). Here \(C\) and \(c\) depend only on \(\kappa\delta\), \(C_0\), \(m_*\) and
the cut-offs, and not on \(a\), \(\tau\), \(s\le s_0\) or \(\delta/\sqrt s\).

\emph{Remainders.} The weights grow at most polynomially in \(d_Q\), and at most \(C(1+d)A_G/s\) cells lie at distance
between \(d\) and \(d+1\) from \(\Sigma\). The sums are therefore at most \(CA_G/s\) times
\(\sum_d(1+d)^pe^{-cd^2}\), which does not depend on \(\delta/\sqrt s\). For \(W\) the weights are of order
\(\varepsilon^2(1+d_Q)^2\) for the even part and \(\varepsilon(1+d_Q)\) for the odd part, whose first order vanishes by
the reflection \(u\mapsto-u\). The first variation at \(\tau=0\) and the remainder of second order are therefore
\(O(\kappa^2A_G)+O(\sqrt s)\), the \(O(1)\) of the preceding paragraph. The same
holds for \(\hat V\), where the dimension-one data and the Taylor remainders of the coefficients carry a factor
\(\sqrt s\) or \(s\). A term in \(s^{-1}\ln s\) would need a relative density decaying like the inverse square of the
distance from \(\Sigma\), cut off at the tube radius, or a density that is not integrable at \(\Sigma\). The first is
excluded by the Gaussian factor. The second does not arise, since no density is integrated pointwise and the bounds are
uniform as \(\lvert a\rvert\to\tfrac12\). A density of order \(r^{-2\lvert a\rvert-1}\) with a coefficient that does not
vanish at \(\Sigma\), whose absolute integral grows like \(1/(1-2\lvert a\rvert)\), comes only from a normal derivative
not of Dirac form. Such a term is not bounded relative to \(K\) on the less singular domain and does not occur here.

\emph{Scale invariance.} The bounds use that the domain condition at each point of \(\Sigma\) is invariant under the
dilations of the normal plane. The less singular extension keeps the singular function \(r^{-\lvert a\rvert}\) and no
other, so the rescaled operators carry no length besides \(\varepsilon\) and \(\Sigma/\sqrt s\), and the relative trace
of the normal plane is exactly \(a^2\) for every \(s\). An extension that fixes a ratio of the coefficients of the two
singular solutions carries a length \(L\). Its relative trace of the normal plane is then a nonconstant function of
\(s/L^2\), with a term of order \((s/L^2)^{\lvert a\rvert}\), and the expansion above would contain powers
\(s^{-1+\lvert a_k\rvert}\) (checked from the phase shift of the critical channel).

These estimates are for the setting of the preceding paragraph. They take as inputs the Araki--Lieb--Thirring
inequality, the operator monotonicity of the inverse, the diamagnetic inequality and a heat-kernel bound on
\(\Sigma/\sqrt s\) uniform in \(s\), proved above for the sphere. They do not treat nonconstant backgrounds at
finite amplitude, second order in the variation or the terms of order \(s^0\), and do not show that the matrix state
selects this replica, this pairing or this extension.
Problem~B remains open and PROGRAMME CONDITIONAL.
```

**POST.**
- sha1 `b205f734c5a4603f3259b54cd26bc0c78122e87b`, 1,576,223 B.
- Byte arithmetic: Δ = +15 (Edit 1) + 33 (Edit 2) + 8,501 (Edit 3).
- The anchor moves to POST L4273.

**Stale passages elsewhere.**
- grep finds "sketched" only in the two replaced spans. After the edit it occurs nowhere in appH, which the generator checks.
- Items 259, 273, 274 and 275 remain true of their own paragraphs.
- Outside the chapter files, for the integrator, not edited by me:
  - The ledger/frontier wording "trace-norm estimates sketched" for item 277 becomes stale.
  - Suggested wording: "trace-norm estimates written out (item 278; inputs ALT, Löwner, diamagnetic, H_geo)".
  - The qualifier "at first order about the constant block" must be kept.

## Verification scripts

All are in `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\278-b-dirac-lemmas-L-U\`. Run from the repo root, each capped at 10 min. The saved outputs are `*_out.txt`.

| Script | Checks | Expected invariant output |
|---|---|---|
| `python proposals/278-b-dirac-lemmas-L-U/normal_model.py` (~2 min) | N1 diamagnetic S ≤ 1 (+tooth); N2 z^aE_a ≤ 2^a/Γ(1−a), c_E = 1.003957 (+teeth: c_E > 1; exponent sharp); N3 relative trace a² (4 twists, 1e-10); N4 moments bounded, ρ_rel ≥ 0, 1/(1−2a) tooth | `ALL PASS`; `c_E ... = 1.003957 (at a=0.0670)`; `a=0.499: 499.7` |
| `python proposals/278-b-dirac-lemmas-L-U/fps_tail.py` (~4 min) | exact C¹³ smoothstep; T1 B ≥ direct sup (3 points); T2 C_{M,j,θ} table M = 3, 6; tooth e^{-R²/8θ} unbounded | `ALL PASS`; `M=6 j=0 : 1.406e+10 8.138e+11 4.204e+13 2.038e+15` |
| `python proposals/278-b-dirac-lemmas-L-U/klp_teeth.py` (<1 min) | K1 t → 0 limit = a; K2 homogeneous = a exactly; teeth: mixed varies, exponent ≈ a | `ALL PASS`; `Tr = 0.32947 0.31603 0.26472 0.14663 0.04551` |
| `python proposals/278-b-dirac-lemmas-L-U/constants_cells.py` (<1 min) | C1 Clifford norm and speed attained; C2 threshold √2−1, b inequality (400 models); C3 sphere bound (+tooth); C4 m_* finite (+tooth ρ₋ ≥ 1); C5 cell sums converge (+ln tooth); C6 scaling (+s^{-1/2} tooth) | `ALL PASS`; `I1=26.2363 I2=2.0000 ... b=1.7016` |
| `python proposals/278-b-dirac-lemmas-L-U/make_payload_r1.py` | PRE pin; OLD spans once; kit guards + 23 CTRL; own guards (html-entity, backslash survival \rVert/\frac/\Gamma/\rho-synthetic, "sketched" removed) with controls; quote-check of 12 statements against the outputs; independent POST | lines `payload guards: CLEAN`, 23 `CTRL-FIRED`, `quote-check: 12 quotes present and backed`, `POST recomputed by slicing: OK b205f734c5a4603f3259b54cd26bc0c78122e87b 1576223` |
| `python scripts/payload_kit.py cert <scratch-outside-repo> <appH>=proposals/278-b-dirac-lemmas-L-U/appH-spliced-r1.tex --probe "are written out in the next paragraph" --probe "with the inputs stated there" --probe "The trace-norm estimates for the curved closed boundary" --probe "whose absolute integral grows like"` | out-of-repo compile | `rc=[0, 0, 0, 0]`, 0 undefined / 0 multiply defined / 0 bibtex warnings, `Overfull hbox: total 0, > 2.0pt 0`, 641 pages, 4 probes hit 1, diff --check control FIRED, `CERT PASS` |

**Kit lines** (from make_payload_r1_out.txt):
- `payload guards: CLEAN`; CTRL-FIRED for bom / bare-lf / bare-cr / control-byte / double-blank / trailing-ws / label / display-balance / inline-balance / brace-balance / long-inline / non-ascii / start / closer / closer-count / closure-claim / process-language / cite / new-label / escape-tail / inline-split / double-backslash-cmd / orphan-name (23).
- The splice_report line labelled `PRE` is the intermediate after Edits 1–2: `895e5011348bca1a78d1e329bf277efe093d7898`, 1,567,722 B.
- The true PRE is pinned on the first output line.

**Hashes.** normal_model.py `9b452c9b…`, fps_tail.py `d1b07b45…`, klp_teeth.py `05a9d68e…`, constants_cells.py `eebec29e…`, make_payload_r1.py `e38537fc…`, payload_src_r1.tex `c1b7b623…`, payload_r1_crlf.tex `4460d592…`, appH-spliced-r1.tex `b205f734…`.

**Earlier versions.** Earlier failed runs during development (guard trips on "round", one long inline, one 108 pt overfull display) were fixed in the source before the recorded outputs. No pinned file was edited after its hash was recorded.

## Decisions Taken

1. **Factorisation route.** I replaced the item-277 sketch's time-singular pairing with a weak unitary Duhamel identity (D1) plus fixed-time heat splitting (F = P·F₂·P).
   - *Reason.* The sketch's pairing (K e^{tK²})(W e^{(1/2−t)K²}) fails at second order: two first-order factors meet across e^{tK²}, giving t^{-1}. It would also need χW to map Dom(K²) into Dom(K), which is not established.
   - *Rejected.* Proving that domain-regularity lemma, which is longer and needs core arguments at u = 0.
2. **Local trace ideal through form comparison and ALT.** This uses an operator inequality with the product operator, rather than a parametrix for the perturbed resolvent. It is exact and short. For the global operator I used the IMS identity and min–max. *Rejected:* a resolvent parametrix, which has non-trace-class infinite sums.
3. **Uniformity in |a|.** I report that the constants are uniform in |a| ≤ ½ and that 1/(1−2|a|) belongs to an excluded insertion. The brief and review-277 expected an |a| → ½ growth in the moments; the computation shows otherwise, so I record the correction rather than adopt the premise.
4. **No KLP citation in the payload.** I have only an abstract-level record of the paper, so the payload's scale-invariance statement rests on the phase-shift check. If wanted, a citation can be added later after a full-text check.
5. **Manuscript size.** Two in-line replacements and one compact paragraph (8.5 kB) record the lemmas. The full proofs stay in the proposal, following the item-274/275/277 precedent of recording key estimates and inputs in the ledger.
6. **Inputs named, not hidden.** ALT, Löwner, diamagnetic and H_geo are named in the closer, and the sphere case of H_geo is proved (constant 3). This favours a usable sub-lemma for the item-273 supply, which is the infrared area-coefficient chain.

## Milestone assessment

Routine (proposed milestone code: **none**). This writes out the trace-norm sub-lemmas of an accepted sub-premise (item 277 → item-273 n_D > 0 Dirac premise, at first order about the constant block). It removes a "sketched" qualifier. It derives no critical-path step and changes no label.

## Status-label recommendation

Current critical-path set, from ch17 and the ledger: A, B, C, D1, E, F, G-derived and N.
- **Affected:** B only, and unchanged: `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.`
- **Recommendation:** no label change.

## Author decision needed

None.

## Remaining open step

For the item-277 chain, ranked derivation-first:
1. Finite-amplitude nonconstant backgrounds for the item-273 class. This is what item 273 ultimately uses. Lemmas L/U transfer verbatim to any K-bounded perturbation with polynomially weighted coefficients and the same domain, combined with the item-275 straightening.
2. The Dirac c_{-1/2} for L = 1 − 2N̂N̂ᵀ, via the product reduction. (U1) with Lipschitz weights already gives the O(s^{-1/2}) bound; the coefficient is not computed.
3. H_geo for general non-spherical Σ, which is a standard input and low value.
4. Second order and s⁰.
5. Matrix-state selection of replica, pairing and extension, gated by A.

For the original target, the Problem-B stationarity step δS_D = 0 from the microscopic dynamics is untouched.

## Special instructions for the gatekeeper

**What to re-derive.** At minimum:
- (C3) the bound E_a ≤ c_E z^{-|a|}: the reflection-formula step and monotonicity of z^aK_a;
- (C2) the derivation of b;
- the Lemma L proof (uniqueness step and HS sandwich);
- Step 4 of Lemma U (adjacency: every insertion has an adjacent smoothing factor, or reaches one through its adjoint);
- the Duhamel trace identity in §4.

**Off-default checks.**
- Run normal_model.py at a < 0.05 and at a = 0.4999.
- Run constants_cells.py C4 with κδ → √2 − 1 (b blows up like 1/(1−α); this is expected and is the Kato–Rellich threshold, not an |a| effect).

**Must not be asserted.**
- That Problem B or the item-273 premise is closed beyond "at first order about the constant block".
- That H_geo is proved for general Σ.
- That the KLP papers were read in full.
- That the 1/(1−2|a|) growth occurs in Lemma U.

**Ledger/frontier wording.** Keep the item-277 qualifier. Replace "trace-norm estimates sketched" with "trace-norm estimates written out (item 278), inputs ALT, Löwner, diamagnetic, H_geo (sphere proved)".
