# Proposal 295-a-pomega-first-order, round 1

Proposed ordinal 209. Problem A, chain 4, edges (1) `A.P-omega-first-order` and (2) `A.O1-a-omega-independence-LUV2-replica-entropy`. These are taken as one package: the edge-(2) statement uses the first-order kernel derived for edge (1).

## Result

First-line claim: **About the constant block, at first order in ε and for one real Fourier component of A, P_ω has a first-order derivative on almost every line y0 + Zb but not in operator norm. In gauge directions (F = 0) the derivative depends on R alone. In curvature directions (F ≠ 0) it depends on ω beyond R. In the weak form on smooth test vectors that dependence enters only at relative order |b|² = |θ0 q|²/4. The leading term is the derivative of the geometric region R pulled back by the symbol of X, so it depends on R alone. At the constant block the replica data of P_ω do not depend on ω, exactly. At first order the L_UV² term depends on R alone only under two stated inputs and only in the regime |b|L_UV << 1.**

Established in detail (exact unless marked otherwise):
1. **Operator at first order (exact).**
   - J^X = M_x + ε J_{θ0A} exactly, so ω(J^X) = M_ω + εB + O(ε²).
   - B φ(y) = c(y)φ(y+b) + c(y−b)φ(y−b), with c = cos(q·y) I_+ and I_−(y) = I_+(y−b).
   - The multiplication term −(ζ·∂ω)φ of the appH plane-wave formula is cancelled exactly by D_ω[M_{θ0A}], so B has no local (multiplication) part.
   - B couples y only to y ± b. It is therefore a direct integral of Jacobi matrices over the lines y0 + Zb.
2. **No gap (exact).** spec M_ω is the closure of ran ω, an interval with ½ in its interior. Under a perturbation of size ε‖B‖, any gap at ½ has width at most 2ε‖B‖ + O(ε²). The gapped case is therefore empty: Kato/Riesz perturbation theory for P_ω does not apply.
3. **Fibre-wise derivative (exact).**
   - On almost every line (all lines avoiding {ω = ½}, if that set is null) the fibre projection is analytic in ε.
   - Its derivative is the Daletskii–Krein divided difference, in closed form κ(y) = −½ s(y) cos(q·y) ⟨ζ·∂ω⟩/⟨b·∂ω⟩, where s = 1_R(y) − 1_R(y+b) and ⟨·⟩ is the average over the segment [y, y+b].
   - Finite-difference check of the exact fibre projections: relative error ≤ 4e-8.
4. **Norm obstruction (exact two-point argument plus finite-matrix computation).**
   - The radius of analyticity → 0 near chords of ∂R parallel to b. Where c ≠ 0 at a chord's ends, the two points of a pair mix at an angle near π/4.
   - So ‖P_ε − P_0‖ does not → 0. The computed fibre supremum is 1.000 at ε = 1e-2, 1e-3, 1e-4 for a disc and an ellipse with ζ ⊥ b.
   - In the gauge direction the same quantity is O(ε): 3.3ε and 1.6ε.
5. **The scout's √ε heuristic is checked and corrected.**
   - √ε (in ‖ΔPφ‖) is the size for a *local* perturbation εM_g: a boundary shell of width O(ε).
   - B has no local part, so √ε does not arise at first order.
   - In the two-level crossing-pair model near a chord, ‖ΔPφ‖² ~ ε² ln(1/ε). The ratio to ε² ln(1/ε) is 0.89 to 0.96 and tends to 1.
6. **Gauge and curvature split (exact).**
   - For ζ = λb (a ∥ q, F = 0): κ = −(λ/2) s cos. This is bounded, depends on R alone, and is exactly the derivative of Ad_{e^{iεG}} 1_R Ad^*, with G = (λ/2) sin(q·y).
   - For F ≠ 0: κ depends on ω beyond R, only through ω on the |b|-neighbourhood of ∂R. If ∂R is flat and ω = h(n·y), κ depends on R alone.
7. **Poisson expansion of the form (expansion-level derivation plus quadrature).**
   - For smooth φ, ψ supported where b·n ≠ 0 on ∂R: ⟨φ, Ṗψ⟩ = −∫_{∂R} cos(q·y)(ζ·n) φ̄ψ dσ + O(|b|²).
   - The leading term is the derivative of 1_{R_ε}, where R_ε = {y : y + εζ cos(q·y) ∈ R}. It depends on R alone.
   - The only ω-dependent term of order |b| is odd across the layer (midpoint symmetry) and cancels.
   - Quadrature: for all three ω, F − F0 ∝ |b|^1.99. Differences for a monotone reparametrisation and for an anisotropic ω ∝ |b|^1.97 to |b|^1.99, with nonzero coefficients.
   - Teeth: a kernel averaged from the endpoint instead of the midpoint gives slope ≈ 1.
8. **Replica data.**
   - At the constant block (exact): P_ω = 1_R(J) for every admissible ω, so the replica data are those of the Jordan cut and do not depend on ω.
   - At first order (conditional): ω enters only through the cut part Ṗ, and in gauge directions not at all. For F ≠ 0, under two inputs, the L_UV² term is that of the Jordan cut 1_{R_ε}(J) at leading order in |b| and does not depend on ω:
     - H_S: the cut response is a pairing of Ṗ with a kernel slowly varying on the scale |b|;
     - H_T: the tangency points do not contribute.

     The inputs need |b|L_UV << 1, which is |q| Θ^{1/2} << 1 for L_UV ~ Θ^{−1/2}.
   - The ω-dependence is a property of the subsystem. It is neither a contact term Q_s R_G nor a change of the shared proper-time limit.

Not established:
- a weak first-order expansion on all of ∂R (tangency points);
- a uniform remainder bound;
- the regime |b|L_UV ≳ 1;
- replica traces of P_ω;
- several Fourier components;
- second order;
- the slice, momenta, state or algebra on nonconstant backgrounds.

Exploratory grid numerics in the resolved regime |b| ≥ a are **not converged** and are kept out of the payload (see Research §6).

## Target and status

- **Problem A** (appH `sec:status-A`, heading "Problem A: infrared dictionary"). Status OPEN, priority CRITICAL PATH (for the matrix-derived label), completion PROGRAMME CONDITIONAL, per the ledger paragraph and ledger ## 208 (D6-a reconciliation).
  - Original target (ch17 `sec:ch17-done` A item; appH Missing step at L2655): either route (a), derive Assumption `ass:dictionary`, or route (b), re-derive the other critical-path chains without it.
  - Route (b) includes two sub-problems for the def:rhoD chains: the nonconstant-background algebra (slice, momenta, state, centre), and the matrix-to-modular identification.
- **This package's edges.** These are the D4 step-1 and step-1b items (ledger ## 207 author decision D4; review-293-r2 "Not established": "P_ω at first order", "the ω-dependence of replica data"). They are upstream of the route-(b) nonconstant-algebra sub-problem, the next edge `A.P-omega-slice-momenta-state-on-range`.
- **Dependencies.**
  - The P_ω definition: ch06 `sec:ch6-modular`, live item-207 text.
  - appH "A cut without a selected tuple" (L2599-2653): the D_ω formula and the plane-wave formula.
  - The Jordan cut area term (appH L3399-3445).
  - B's shared proper-time setting (appH L5378).
  - eq:LUV-def (ch03 L119).
- **Classification of the package:** PROGRAMME-CONDITIONAL. Exact and first-order statements within the class, plus a conditional statement for (v). Nothing is DERIVED for a critical-path target.
- **Discrepancies:** none found between the appH ledger, ch17 and ch06 on A's status. One note: the 293 paragraph's class "square-integrable A" does not contain a single Fourier mode. This package states its own class (one real Fourier component, bounded) explicitly and does not alter the preceding paragraph.

## Source reading

Digest + targeted reads. `make_digest.py --check` printed DIGEST CURRENT. This is weak evidence of freshness on the dirty tree, so I re-hashed the appH PRE pin: c851444e9f6998acf16374447aeef9613ace8b32 / 1656708 matched.

Read in full:
- appH L2560-2720: the end of the item-292 paragraph, the P_ω paragraph, A's Missing step, and B's ledger and Missing step;
- appH L2500-2545: the item-289 paragraph, including the Moyal-regularised indicator remark at L2533;
- appH L3399-3470: the Jordan cut and its area term;
- appH L5378-5416: B's replica on the matrix chart, the shared proper-time limit, the contact term and the G_T/G_A normalisation;
- the L5686, L5765 and L5884 scope sentences (the regime L_UV ~ Θ^{−1/2} is untreated);
- ch06 L120-200 (`sec:ch6-modular`, def:rhoD);
- ch03 L116-122 (eq:LUV-def);
- review-293-r2, Scope and Recommended disposition;
- ledger ## 207 and ## 208 (current numbering) and the old ## 207-209 entries;
- frontier.yaml edge records for the two edges and the post-294 bookkeeping;
- reports/sme-scout-20261227-0915.md, routes R1-R5.

I did not read review-294-r2 in full; its scope is used only through ledger ## 208's summary. `label_index.py` was run for eq:LUV-def, sec:status-B and ass:dictionary, and the use sites bearing on the claim (L2542, L3466, L5686) were read. No unreadable files.

Note: the ch17 Problem A passage was not re-read beyond what ledger ## 208 and the appH Missing step record. No status passage is changed.

## Research and reasoning

### 1. The first-order operator (exact)

- The Jordan operator J_g = ½(L_g + R_g) is linear in g, and J_{x^μ} = M_{x^μ}. So J^X = J_{x + εθ0A} = M_x + ε J_{θ0A} exactly, with no O(ε²) term.
- The Weyl calculus derivative at the commuting tuple M_x along V is D_ω[V] (Duhamel). With ∫(1+|k|²)|ω̃| < ∞ and bounded V, the O(ε²) remainder is bounded in norm by ε² ∫|ω̃||k|²‖V‖²/(2π)^m.
- For g = e^{iqy}, the Moyal product gives e^{iqy} ⋆ φ = e^{iqy} φ(y+b) and φ ⋆ e^{iqy} = e^{iqy} φ(y−b), with b = ½θ0q. So J_g φ = ½ e^{iqy}(φ(y+b) + φ(y−b)). This is the plane-wave rule cos(z/2) of appH, since k·b = −½ qθ0k.
- The Duhamel integral then gives D_ω[ζ J_{e^{iqy}}] φ = e^{iqy}(I_+ φ(y+b) + I_− φ(y−b)) (verified by 2D k-quadrature with an exact Gaussian ω̃, |diff| ~ 1e-15, T1).
- appH's formula for D_ω[(J−M)_g] carries the extra −(ζ·∂ω)φ, which is exactly D_ω[M_g]. Hence D_ω[J_g] has no local part. The tooth in T1 fires when that term is kept.
- For the real mode cos(q·y): D_ω[ζ J_{e^{−iqy}}] has I_± exchanged and b → −b. The sum is B = cos(q·y)(I_+ S_b + I_− S_{−b}).
- q·b = ½ qθ0q = 0, so I_−(y) = I_+(y−b) and cos(q(y−b)) = cos(q·y). B is real symmetric (T2a).

### 2. Spectrum and fibres

- ω is continuous, vanishes at infinity (Riemann–Lebesgue) and exceeds ½ on R ≠ ∅. So ran ω is connected and contains values arbitrarily near 0 and above ½.
- The essential range of a continuous function is the closure of its range. So spec M_ω ⊇ [ε0, sup ω] for every ε0 > 0, and ½ is interior.
- For self-adjoint operators, the Hausdorff distance between spec(T) and spec(T + E) is at most ‖E‖. So no gap wider than 2ε‖B‖ + O(ε²) opens. (Answer to Q1: the spectrum at ½ is continuous with no gap. It is absolutely continuous if ½ is a regular value, by the coarea formula. If {ω = ½} has positive measure, ½ is an infinite-multiplicity eigenvalue, which is excluded by the open threshold.)
- **Fibres.** With one real mode, B maps the line y0 + Zb to itself. The fibre operator is the Jacobi matrix diag(ω_j) + ε offdiag(c_j), with ω_j = ω(y0 + jb) → 0 as |j| → ∞. Its spectrum near ½ is discrete, at distance γ(y0) = min_j |ω_j − ½| from ½.
  - If the line avoids {ω = ½}, then γ > 0. For ε‖B‖ < γ, ½ stays outside the spectrum and the Riesz projection is analytic.
  - The first-order term at the diagonal operator is the divided difference f[ω_i, ω_j] B_ij, with f = 1_{(½,∞)}. That is c_j (1_R(y_j) − 1_R(y_{j+1}))/(ω_j − ω_{j+1}).
  - Using ω(y+b) − ω(y) = ∫_0^1 b·∂ω(y+ub) du gives κ.
  - The set of y0 whose line meets {ω = ½} is a countable union of translates of that set, so it is null if that set is null.
  - T3 checks the formula by central finite differences on 111 random fibres (two geometries, two ω kinds). The tooth, a pointwise gradient in place of the segment average, is rejected.

### 3. Norm obstruction and the √ε question

- Take a chord of ∂R parallel to b, with ends y*, y* + b. Every disc or ellipse has one near the tangency points when |b| < its width. Assume c(y*) ≠ 0, generic for ζ not parallel to b.
- For y0 near y*, with y0 ∈ R and y0 + b ∉ R: d = ω(y0) − ω(y0+b) → 0 while the coupling εc stays fixed. The 2×2 block has mixing angle ½ arctan(2εc/d) → π/4, and the other points of the line are at distance ≥ γ' > 0 from ½ for small ε.
- So ‖P_ε − P_0‖ restricted to such fibres is ≥ 1/√2 − o(1). These fibres form a set of positive measure (~ε²) for every ε, so the essential supremum does not → 0.
- Computed supremum: 1.000 (T4b). It exceeds 1/√2 because nearby sites also cross ½ (rank change).
- **Gauge direction.** c ∝ d, so the mixing angle stays O(ε). Computed sup/ε = 3.3 and 1.6 (T4c).
- **√ε.** For the local perturbation εM_g, P_ε − P_0 is (±) the indicator of a shell of width εg/|∇ω|, so ‖ΔPφ‖² = ε∫_{∂R}|φ|² g/|∇ω| + o(ε). This is the scout's √ε.
  - B has no local part, so this is not the first-order behaviour.
  - Near a chord, pairs with d > εc contribute (εc/d)², and d = u + v in transverse coordinates. The integral is ∫ ε²/t² · t dt ~ ε² ln(1/ε). Pairs with d < εc have measure O(ε²).
  - T4d evaluates the two-level model exactly in t: the ratio to ε² ln(1/ε) is 0.891, 0.928, 0.946, 0.957 → 1.
  - Classification: model computation. The full-geometry strong-norm scaling is a conjecture, not proved, and is not claimed in the payload beyond "in a two-level model".

### 4. Gauge and curvature directions

- **ζ = λb.** ⟨ζ·∂ω⟩/⟨b·∂ω⟩ = λ exactly, so κ = −(λ/2) s cos(q·y), whatever ω is (T2b, three ω, max diff 5e-15).
  - Check against covariance: i ad_G φ = g0 cos(q·y)(φ(y+b) − φ(y−b)) for G = g0 sin(q·y), by the Moyal rules of §1. So [i ad_G, 1_R] couples y → y+b with g0 cos(q·y)(1_R(y+b) − 1_R(y)) = −g0 s cos.
  - e^{iεG} x e^{−iεG} has symbol x + εθ0∂G (appH (ii)). So a = g0 q, ζ = g0 θ0 q = 2g0 b, λ = 2g0, and the kernels agree.
- **ζ not ∥ b.** The ratio of segment averages involves the transverse gradient, so it depends on ω (T2c fires).
  - Locality: κ(y) ≠ 0 only if the segment [y, y+b] crosses ∂R, so it uses ω only on the |b|-neighbourhood of ∂R.
  - For flat ∂R and ω = h(n·y): ratio = (ζ·n)/(b·n) exactly (T7a, two h). A tangential variation of |∇ω| breaks this (T7b fires).

### 5. Poisson expansion (edge 1 positive output; the input to edge 2)

- Substitute y = z − b/2. Then ⟨f⟩ over the symmetric segment is f(z) + (1/24)(b·∂)² f(z) + …, so the ratio is (ζ·n_ω)/(b·n_ω)(z) + O(|b|²).
- Use coordinates z = p + δ n(p) about ∂R. The pair condition z − b/2 ∈ R, z + b/2 ∉ R gives the layer −(b·n)/2 − κ_c|b_t|²/8 < δ < (b·n)/2 − κ_c|b_t|²/8 (for b·n > 0; mirrored for b·n < 0). Its width is |b·n|, and its centre is shifted by O(|b|²).
- With ζ and b both of order θ, κ ~ |ζ|/|b| = O(1). The integral is O(1) at leading order.
- The order-|b| corrections are all of the form δ × (smooth). They integrate to zero over the symmetric layer. They include δ ∂_n r, where r = (ζ·n_ω)/(b·n_ω) and ∂_n n_ω = (1 − n_ω n_ω^T) ∂ ln|∂ω|; this is the only ω-dependent term at that order.
- The centre shift contributes O(|b|²) relative. So F = F_R + O(|b|²), with F_R = −∫_{∂R} cos(q·y)(ζ·n) φ̄ψ dσ.
- F_R is the derivative of ⟨φ, 1_{R_ε} ψ⟩: R_ε is R pulled back by y ↦ y + εζ cos(q·y), whose boundary moves by −εζ·n cos along the outer normal.
- Interpretation: in the Poisson expansion the first-order P_ω follows the region R in the symbol coordinates of X, which is the commuting-limit expectation.
- The remainder is not bounded uniformly: the expansion needs b·n bounded away from 0 on the supports.
- Numerics (T5/T6), default disc and off-default ellipse with oblique b, oblique ζ (mixed gauge and curvature) and another bump angle:
  - slopes of F − F0 are 1.99 for all three ω;
  - differences between ω kinds have slopes 1.97 to 1.99, with difference/β² converging to nonzero constants (−1.67e-3 and 7.66e-3 for the disc; −4.99e-4 and 6.40e-4 for the ellipse);
  - Teeth: endpoint averaging gives slopes 1.02 and 0.98, showing that the cancellation is the midpoint symmetry, and a factor-2 Poisson limit is rejected.
- An earlier run with q not orthogonal to b gave slope 1.29. That configuration is inconsistent with b = ½θ0q; the script now asserts q·b = 0, and this is recorded as a pitfall.

### 6. Edge 2: ω-independence of the L_UV² coefficient

- **Order ε⁰ (exact).** P_ω = 1_R(J) when the J commute (appH (i)). For the slice tuple this is the Jordan cut 𝒜^J_D. Its L_UV² term (appH L3441-3443), under that paragraph's hypotheses, depends on R alone.
- **Order ε¹.**
  - Split: δ(replica data) = δ_state (cut fixed at 1_R(J)) + δ_cut (Ṗ_ω). δ_state never sees ω.
  - Gauge directions: Ṗ depends on R alone.
  - F ≠ 0: Ṗ_ω depends on ω pointwise at relative O(|b|) and in the weak form at O(|b|²).
  - Under H_S (the regularised first-order cut response is Tr(Ṗ Σ) with Σ slowly varying on the scale |b|) and H_T (the tangency neighbourhoods do not contribute at this order), §5 gives δ_cut = δ_cut[1_{R_ε}] + O(|b|²).
  - The L_UV² term is then that of the Jordan cut of R_ε, which depends on R alone. Σ varies on the scale L_UV^{-1}, so H_S needs |b|L_UV << 1. With |θ0| ~ Θ and L_UV ~ Θ^{−1/2}, this is |q|Θ^{1/2} << 1: background modes longer than the Moyal length, the infrared regime of the programme.
- **Regulator or contact term (asked explicitly).**
  - In B's scheme (L5378-5398), a contact term arises from an endomorphism E = E_0 + Q R_G continued onto the cone. A scheme choice is the proper-time limit per operator, shared by the effective action and the replica.
  - The ω-dependence here is in neither. The operators, and hence the effective action and the shared limit, do not know ω; only the subsystem does. So it cannot be absorbed by a contact term or a re-choice of the limit.
  - It is excluded from the L_UV² term only by the smallness of |b|L_UV. For B's S = A/4G identification, this means compatibility at first order and leading order in |q|/L_UV, under H_S and H_T. In the opposite regime compatibility is not established.
- **The scout's R3 caution, checked.**
  - The role reversal is real: a sharp threshold on a smooth symbol, not a smooth symbol on a sharp region.
  - Our result agrees with R3's guess only in the sub-cutoff regime, and the mechanism is different. It is not a Szegő-type theorem. It is midpoint symmetry of the Duhamel segment averages plus a symmetric crossing layer.
  - No literature result is imported.
- **Exploratory grid numerics** (`lattice_entropy_295.py`, numerical tier, not in the payload). Setup: one free scalar, M = ½, periodic grid of side 16, disc of radius 4.5, |b| = 1 ≥ a (resolved regime |b|Λ ≥ π), the state held fixed, and dS_cut from the exact first-order rotation e^{εK} P_0 e^{−εK}.
  - Result: dS_cut ∈ {−0.25, +0.29, −0.02} for gauss at a = 1, ½, ⅓. The anisotropic ω differs at O(1).
  - There is no convergence in a and no growth ∝ 1/a.
  - Controls pass: gauge direction identical across ω (4.7e-10); reflection-symmetric phase gives 0 (2e-9).
  - Reading: in the resolved regime the first-order cut does not behave like a displaced entangling surface at the cutoff scale, and ω matters at O(1). This is outside H_S and is recorded as evidence about where the open case sits, not as a result.

### 7. Hypotheses of the O1-a statement and their relaxations (fork list)

The edge-2 statement depends on these hypotheses:
- (h1) first order in ε;
- (h2) one real Fourier mode;
- (h3) the constant-block background;
- (h4) the Euclidean section;
- (h5) H_S, so |b|L_UV << 1;
- (h6) H_T, the tangency points inert;
- (h7) B's hypotheses for the Jordan-cut area term;
- (h8) the weak (smooth test vector) topology.

Explored here:
- (h8): the norm topology gives no derivative, which is exact.
- (h2) partially: the formulas are linear in A, so several modes superpose at the level of κ; the fibre analyticity does not.
- (h5): the lattice exploration in the opposite regime, which did not converge.

Ranked, derivation-first:
1. **Tangency-point analysis (H_T).** Near points where b is tangent to ∂R, κ ~ 1/(u+v) on a set of measure ~|b|². Derive whether the weak form there contributes O(|b|²) or O(|b| ln|b|) to ⟨φ, Ṗψ⟩ for smooth φ, ψ. If it is O(|b|²), the payload's (iv) holds on all of ∂R and H_T is derived. Positive derivation-grade, small and local.
2. **Derive H_S in B's own scheme.** The Gaussian replica of a non-geometric cut at first order is Tr(Ṗ Σ_n) with Σ_n from the n-sheeted state. Compute Σ_n's cross block near ∂R in the proper-time scheme on the constant block, where its kernel is explicit. This would turn (v) into a derived statement at leading order in |b|L_UV. This is the step that consumes this package's output for the L_UV² coefficient. Positive.
3. **Next D4 edge, `A.P-omega-slice-momenta-state-on-range`.** It can now use the explicit first-order Ṗ (gauge part = Ad_U-covariant; curvature part = geometric displacement + O(|b|²)). Positive and upstream of H_D.
4. **Resolved regime |b|L_UV ≳ 1 with a converged regulator** (fractional band-limited shifts so that |b|/a can be < 1, or the proper-time kernel). Here ω may enter the L_UV² coefficient at O(1) (lattice hint). A derived map ω ↦ regulator data (O1-b, edge rank 9) is the only within-core way to make that compatible with B. Mixed: likely to show ω-dependence, a bounded negative unless O1-b supplies a map.
5. *(Bottom: same negative in a further class)* Second order in ε, or several non-collinear modes in norm topology. These only re-confirm the non-gapped norm discontinuity.

Gating: the L_UV² identification in (v) is gated on B's hypotheses (h7) and on A's slice construction (edge 3). The kernel κ, the gauge/curvature split and the Poisson expansion transfer unchanged to edge 3 and to `A.nonconstant-background-joint-J-calculus-centre-gauge-invariance`.

### Literature

- Daletskii–Krein / double operator integrals: used only as the finite-dimensional divided-difference formula for an isolated spectral part on each fibre. That is standard first-order perturbation theory, re-derived here and checked by finite differences, so no external theorem is imported.
- The scout's records (Peller arXiv:1509.02803, 1601.00490; Casini–Mazzitelli–Testé 1412.6522; Charles–Estienne 1803.03149) were not fetched by me and are **not independently verified**. No citation is added to the manuscript.

## Claim classification

| # | Claim | Class |
|---|---|---|
| C1 | J^X = M_x + εJ_{θ0A} exactly; ω(J^X) = M_ω + εB + O(ε²) in norm under ∫(1+\|k\|²)\|ω̃\| < ∞ | established identity |
| C2 | B = cos(q·y)(I_+S_b + I_−S_{−b}), no multiplication part, I_−(y) = I_+(y−b) | established derivation (+ quadrature T1, T2a) |
| C3 | spec M_ω has ½ in its interior; no gap wider than 2ε‖B‖ + O(ε²) | established |
| C4 | fibre analyticity a.e. and fibre derivative = κ closed form | established derivation (+ finite-difference T3) |
| C5 | ‖P_ε − P_0‖ ↛ 0 near chords where c ≠ 0 | established two-point argument (generic hypotheses stated) + computation (T4b) |
| C6 | gauge κ = −(λ/2) s cos = derivative of Ad_U 1_R Ad_U^* | established |
| C7 | F ≠ 0: κ depends on ω only near ∂R; flat + h(n·y) gives R only | established |
| C8 | weak form = −∫cos(ζ·n)φ̄ψ + O(\|b\|²); ω only at O(\|b\|²) | expansion-level derivation (remainder not uniform; supports away from tangency) + quadrature (T5, T6) |
| C9 | two-level model ε² ln(1/ε) | model computation |
| C10 | constant block: replica data ω-independent | established |
| C11 | first order: L_UV² term = that of 1_{R_ε}(J), ω-independent at leading order in \|b\| | conditional (H_S, H_T, B's area-term hypotheses) |
| C12 | ω-dependence is not a contact term or a proper-time-limit change | established structural observation |
| C13 | grid numerics in the resolved regime | numerical, not converged; not in the payload |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex` (only file).

**Anchor.** Insert the paragraph immediately before the full unique anchor
`\paragraph{Missing step.}` CRLF `Either route of the Problem~A item of Section~\ref{sec:ch17-done}:`. Facts about the anchor:
- The full anchor occurs exactly once.
- The short form `\paragraph{Missing step.}` occurs 9 times and is not used alone.
- The anchor is directly after the closer "… derive the dictionary assumption, and close nothing in Problem~A." of the paragraph "A cut without a selected tuple", followed by a blank line.
- PRE line 2655.

The insertion is insert-only. No existing sentence is removed or replaced.

**Labels used:**
- `sec:status-B` (appH L2685);
- `eq:LUV-def` (ch03 L119);
- `ass:emergent-op` (ch08 L288).

All verified to exist. No new labels, no citations.

**Stale passages.** The preceding paragraph's closer "They do not treat the projection P_ω at first order, decide whether its replica data depend on ω, …" stays correct for that paragraph's content. The new paragraph treats these items within the stated class and scope. I propose **no edit** to it, because it scopes that paragraph's own statements.

Optional for the integrator, at the gatekeeper's discretion; not in the payload. The frontier/ledger should record that "P_ω at first order" is now treated in the stated class.

```latex
\paragraph{The projection \(P_\omega\) at first order about the constant block (derivation within the class; not closure).}
Keep the notation and the first-order class of the preceding paragraph, with \(\omega\) and \(R\) regarded as a function and a set on \(\mathbb R^4\) through the coordinates of the tuple \(J\), with \(\int(1+\lvert k\rvert^2)\lvert\widetilde\omega(k)\rvert\,\mathrm d^mk<\infty\), and with one real Fourier component \(A_\alpha=a_\alpha\cos(q\cdot y)\), \(a\) constant.
Put \(\zeta=\theta_0a\) and \(b=\tfrac12\theta_0q\), so that \(q\cdot b=0\).

(i) \emph{The operator at first order.} The Jordan operator is linear in the matrix and \(\mathcal J_{x^\mu}=\mathcal M_{x^\mu}\), so \(J^X=\mathcal M_x+\epsilon\,\mathcal J_{\theta_0A}\) exactly, and
\[
  \omega(J^X)=\mathcal M_\omega+\epsilon B+O(\epsilon^2),\qquad
  B\phi(y)=c(y)\,\phi(y+b)+c(y-b)\,\phi(y-b),
\]
with \(c(y)=\cos(q\cdot y)\,I_+(y)\), \(I_\pm\) as in the preceding paragraph, and \(I_-(y)=I_+(y-b)\).
The term \(-(\zeta\cdot\partial\omega)\phi\) of the plane-wave formula there is cancelled by \(D_\omega[\mathcal M_{\theta_0A}]\), the multiplication by \(\theta_0A\cdot\partial\omega\), so \(B\) has no multiplication part.
It couples \(y\) only to \(y\pm b\): to first order \(\omega(J^X)\) acts on each line \(y_0+\mathbb Zb\) as a Jacobi matrix with diagonal \(\omega(y_0+jb)\).

(ii) \emph{No gap; the derivative on each line.} The spectrum of \(\mathcal M_\omega\) is the closure of the range of \(\omega\), an interval with \(\tfrac12\) in its interior, since \(\omega\) is continuous, exceeds \(\tfrac12\) on \(R\) and tends to \(0\) at infinity.
A perturbation of norm \(\epsilon\lVert B\rVert\) moves the spectrum by at most that amount, so no gap at \(\tfrac12\) wider than \(2\epsilon\lVert B\rVert+O(\epsilon^2)\) opens, and the perturbation theory of isolated spectral parts does not apply to \(P_\omega\).
On a line that does not meet \(\{\omega=\tfrac12\}\), which is almost every line when that set has measure zero, \(\tfrac12\) is at a positive distance from the spectrum of the Jacobi matrix, whose diagonal tends to \(0\).
There the projection onto its spectrum above \(\tfrac12\) is analytic in \(\epsilon\) near \(0\), and its derivative at \(0\) couples \(y\) and \(y+b\) with the divided difference of the indicator times \(c(y)\); since \(\omega(y+b)-\omega(y)=\langle b\cdot\partial\omega\rangle_y\), this is
\[
  \kappa(y)=-\tfrac12\bigl(1_R(y)-1_R(y+b)\bigr)\cos(q\cdot y)\,
  \frac{\langle\zeta\cdot\partial\omega\rangle_y}{\langle b\cdot\partial\omega\rangle_y},\qquad
  \langle f\rangle_y=\int_0^1f(y+ub)\,\mathrm du .
\]
The radius of analyticity is not uniform: \(\langle b\cdot\partial\omega\rangle_y\to0\) for pairs \(y\in R\), \(y+b\notin R\) that approach a chord of \(\partial R\) parallel to \(b\).
Where \(c\) does not vanish at the ends of such a chord, \(\epsilon c\) mixes the two points of a pair at an angle close to \(\pi/4\) on lines on which \(\omega(y)-\omega(y+b)\) is small compared with \(\epsilon\lvert c(y)\rvert\) and the other points stay away from \(\tfrac12\), so \(\lVert P_\epsilon-P_0\rVert\) does not tend to \(0\).
For a disc and an ellipse with \(\zeta\perp b\) the computed supremum over lines of \(\lVert P_\epsilon-P_0\rVert\) is \(1\) at \(\epsilon=10^{-2},10^{-3},10^{-4}\).
Thus \(P_\omega\) has no first-order expansion in operator norm, and \(\kappa\) defines an unbounded operator \(\dot P_\omega\).
A multiplication perturbation \(\epsilon\mathcal M_g\) would move \(\partial R\) by a layer of width of order \(\epsilon\) and give \(\lVert(P_\epsilon-P_0)\phi\rVert\) of order \(\epsilon^{1/2}\) for \(\phi\) continuous and nonzero on \(\partial R\); \(B\) has no such part, and in a two-level model of the pairs near a chord their contribution to \(\lVert(P_\epsilon-P_0)\phi\rVert^2\) is of order \(\epsilon^2\ln(1/\epsilon)\).

(iii) \emph{Gauge and curvature directions.} If \(\zeta=\lambda b\), that is \(a\parallel q\) and \(F=0\), then \(\kappa=-\tfrac\lambda2\bigl(1_R(y)-1_R(y+b)\bigr)\cos(q\cdot y)\).
This is bounded, depends on \(R\) alone, and is the derivative of the conjugation of \(1_R(J)\) by the unitaries \(e^{\mathrm i\epsilon G}\), \(G=\tfrac\lambda2\sin(q\cdot y)\), as the covariance in (i) of the preceding paragraph requires.
If \(\zeta\) is not parallel to \(b\), so that \(F\neq0\), \(\kappa\) depends on \(\omega\) beyond \(R\), through the ratio of the averages of \(\zeta\cdot\partial\omega\) and \(b\cdot\partial\omega\) on the segments of length \(\lvert b\rvert\) that cross \(\partial R\), hence only through \(\omega\) near \(\partial R\).
Where \(\partial R\) is flat and \(\omega\) depends there only on the normal coordinate, the ratio is \((\zeta\cdot n)/(b\cdot n)\), with \(n\) the normal, and \(\kappa\) depends on \(R\) alone.

(iv) \emph{The Poisson expansion.} Let \(\phi\), \(\psi\) be smooth with compact supports on which \(b\cdot n\) does not vanish on \(\partial R\).
In
\[
  \langle\phi,\dot P_\omega\psi\rangle=\int\kappa(y)\bigl(\bar\phi(y)\psi(y+b)+\bar\phi(y+b)\psi(y)\bigr)\,\mathrm d^4y
\]
write \(y=z-\tfrac b2\).
Each average is over a segment symmetric about \(z\), so it is the value at \(z\) up to \(O(\lvert b\rvert^2)\), and the ratio is \((\zeta\cdot n_\omega)/(b\cdot n_\omega)\) at \(z\), with \(n_\omega=\partial\omega/\lvert\partial\omega\rvert\).
The points \(z\) lie in a layer about \(\partial R\) of width \(\lvert b\cdot n\rvert\), symmetric up to \(O(\lvert b\rvert^2)\), so the terms odd in the distance from \(\partial R\) cancel.
Among them is the only term of order \(\lvert b\rvert\) that depends on \(\omega\), through the derivative of \(n_\omega\) along itself, \((1-n_\omega n_\omega^{\mathrm T})\,\partial\ln\lvert\partial\omega\rvert\). Hence
\[
  \langle\phi,\dot P_\omega\psi\rangle=-\int_{\partial R}\cos(q\cdot y)\,(\zeta\cdot n)\,\bar\phi\,\psi\,\mathrm d\sigma+O(\lvert b\rvert^2).
\]
The leading term depends on \(R\) alone: it is the derivative at \(\epsilon=0\) of the form of \(1_{R_\epsilon}\), with \(R_\epsilon=\{y:y+\epsilon\zeta\cos(q\cdot y)\in R\}\) the region \(R\) pulled back by the symbol \(y+\epsilon\theta_0A\) of \(X\).
So \(\omega\) enters only at relative order \(\lvert b\rvert^2=\tfrac14\lvert\theta_0q\rvert^2\), with two more powers of \(\theta_0q\) than the leading term.
In quadrature computations for a disc and an ellipse with oblique \(b\), the correction and the difference between two \(\omega\) with the same \(R\), a monotone reparametrisation and an anisotropic profile, scale as \(\lvert b\rvert^{1.97}\) to \(\lvert b\rvert^{1.99}\) with nonzero coefficients; averages taken from the end of the segment instead give order \(\lvert b\rvert\).

(v) \emph{Replica data.} At the constant block \(P_\omega=1_R(J)\) for every \(\omega\) with \(\{\omega>\tfrac12\}=R\), so the replica data of the Gaussian state restricted by \(P_\omega\) do not depend on \(\omega\): for the tuple of the slice coordinates they are those of the Jordan cut of Section~\ref{sec:status-B}, with its \(\LUV^2\) term under the hypotheses stated there.
At first order their change is the sum of the change of the state with the cut \(1_R(J)\) held fixed, which does not involve \(\omega\), and the change of the cut, which involves \(\omega\) only through \(\dot P_\omega\) and, in gauge directions, depends on \(R\) alone.
For \(F\neq0\), suppose that the first-order change of the regularised entropy with the cut is the pairing of \(\dot P_\omega\) with a kernel that varies slowly on the scale \(\lvert b\rvert\) away from the points where \(b\) is tangent to \(\partial R\), and that those points do not contribute at this order.
This needs \(\lvert b\rvert\LUV\ll1\), which for \(\LUV\) of Equation~\eqref{eq:LUV-def} and \(\lvert\theta_0\rvert\) of order \(\Theta\) means \(\lvert q\rvert\,\Theta^{1/2}\ll1\), background modes longer than the Moyal length.
Then by (iv) the cut enters as the Jordan cut \(1_{R_\epsilon}(J)\), and \(\omega\) only at relative order \(\lvert b\rvert^2\), so that the \(\LUV^2\) term is that of \(1_{R_\epsilon}(J)\) at first order in \(\epsilon\) and leading order in \(\lvert b\rvert\), and does not depend on \(\omega\).
The dependence on \(\omega\) is one of the subsystem, not of an operator: it is neither a contact term \(Q_sR_G\) of an endomorphism nor a change of the proper-time limit shared by the effective action and the replica entropy, and it is kept out of the \(\LUV^2\) term only by the smallness of \(\lvert b\rvert\LUV\).

These are an exact first-order operator identity in (i), exact statements on each line with finite-matrix computations in (ii), exact statements in (iii), an expansion in \(\lvert b\rvert\) with quadrature computations in (iv), and an exact statement at the constant block and a conditional one in (v).
The regularity of the replica data in the cut and the inertness of the tangency points are inputs of (v), and the area term of \(1_{R_\epsilon}(J)\) is that of Section~\ref{sec:status-B} under its hypotheses.
At first order in \(\epsilon\) the derivative of \(P_\omega\) exists on almost every line, with the form of (iv), and not in operator norm, and it depends on \(\omega\) beyond \(R\) only in directions with \(F\neq0\) and, in the Poisson expansion, only at relative order \(\lvert b\rvert^2\).
They do not bound the remainder in (iv) uniformly or near the tangency points, compute replica traces of \(P_\omega\) or the entropy for \(\lvert b\rvert\LUV\gtrsim1\), treat several Fourier components, orders beyond the first, the slice, the momenta, the state or the algebra on nonconstant backgrounds, the electric centre or a gauge-invariant subalgebra, identify the regions with diamonds without Assumption~\ref{ass:emergent-op}, derive the dictionary assumption, and close nothing in Problem~A.
```

The block above is the LF view of `payload_src_appH_r1.tex` (sha1 182e1ee0…). The integrated bytes are `payload_appH_r1.crlf.tex`.

## Verification scripts

All scripts are in `proposals/295-a-pomega-first-order/` and are run from the repo root. Each run is capped at 10 minutes; each takes under about 3 minutes.

| File | sha1 | Checks |
|---|---|---|
| `verify_295.py` | 9bebe8b8… | 31 checks, of which 13 are teeth (TEETH-FIRED) |
| `verify_295.out` | dd61de43… | expected output |
| `lattice_entropy_295.py` | e0ee20e9… | exploratory grid entropy (numerical tier) with gauge and reflection controls |
| `lattice_entropy_295.out` | a66369e2… | expected output |
| `make_payload_r1.py` | 62703891… | pins the PRE, runs the kit guards, splices |
| `make_payload_r1.out` | 0498c0a8… | generator output |
| `payload_src_appH_r1.tex` | 182e1ee0… | LF payload source |
| `payload_appH_r1.crlf.tex` | 8ebfe36e… | CRLF payload |
| `appH-microscopic-proofs-spliced-r1.tex` | a67ef382… | spliced copy |
| `cert-r1.log` | 6ff0b2c9… | compile certificate |

What `verify_295.py` checks:
- **T1:** a Duhamel quadrature with exact Gaussian FT equals the shift formula with no multiplication term, for θ = 0.7 and 1.3 with independent q, ζ, p, y. The tooth (a leftover −ζ·∂ω term) fires.
- **T2:** the hermiticity relation I_−(y) = I_+(y−b), and the gauge κ for three ω with the same R. The tooth (transverse direction) fires.
- **T3:** the fibre finite-difference derivative equals κ on two geometries (disc/aniso with b ⊥; ellipse/quartic with oblique b and oblique ζ). The tooth (pointwise gradient) fires.
- **T4:** no gap, the norm obstruction (transverse) against O(ε) (gauge) near a chord for the disc and the off-default ellipse, the two-level ε² ln model, and the local-shell √ε.
- **T5/T6:** the Poisson limit and the |b|² slopes, default disc plus an off-default ellipse (A = 4, B = 2.5, b̂ at angle 0.5, ζ = (0.3, 0.8) mixed gauge and curvature, a different bump angle and width). Teeth: endpoint averaging gives slope ~1; a factor-2 limit is rejected.
- **T7:** flat boundary R alone; the tooth (tangential variation) fires.

Reproduction pack (expected invariant outputs):

```
python proposals/295-a-pomega-first-order/verify_295.py
  -> T1 |diff| ~1e-15 (two parameter sets); T2b max ~5e-15; T3 max rel err <= 4e-8;
     T4b fibre sup 1.000 1.000 1.000 (both geometries); T4c 3.31e-02 3.31e-03 3.31e-04 / 1.62e-02 ...;
     T4d 0.891 0.928 0.946 0.957; T6 slopes 1.99; T5a/T5b slopes 1.99/1.98 (disc), 1.97/1.97 (ellipse);
     diff/beta^2 -> -1.67e-03, 7.66e-03 (disc), -4.99e-04, 6.40e-04 (ellipse); T5c slopes 1.02, 0.98;
     last line "ALL CHECKS PASS (31)"
python proposals/295-a-pomega-first-order/lattice_entropy_295.py
  -> a=1: gauss -0.251141 quartic -0.250873 aniso -0.236874; a=0.5: 0.293626 0.284756 0.703566;
     a=1/3: -0.018047 -0.025982 0.382420; gauge control diff 4.7e-10; reflection control <2e-9;
     "LATTICE RUN COMPLETE"   (numerical tier, non-converged; not in payload)
python proposals/295-a-pomega-first-order/make_payload_r1.py
  -> PRE c851444e9f6998acf16374447aeef9613ace8b32 1656708 B
     anchor: full Missing-step anchor occurs exactly once (short form occurs 9 times)
     payload guards: CLEAN ; 23 kit CTRL-FIRED lines (bom ... orphan-name, token-count:\LUV)
     backslash-survival: CLEAN ; CTRL-FIRED backslash-survival
     status/hard-number tokens: CLEAN ; CTRL-FIRED status-tokens
     INS 8ebfe36e4383b06e690f55940fee29e0dae5871b 9915 B 61 CRLF
     POST a67ef382da8d6440f3d92368a8c02efd58122e3f 1666623 B (= PRE + INS: True)
     insert at PRE line 2655
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/295-a-pomega-first-order/appH-microscopic-proofs-spliced-r1.tex --probe "two more powers of"
  -> rc=[0,0,0,0]; undefined 0; multiply defined 0; Overfull hbox total 0, >2.0pt 0;
     670 pages; probe 2; git diff --check rc=0, control FIRED; CERT PASS
```

The token pins are \LUV 7, \ref 3, \eqref 1, \kappa 6 and \dot 5. They guard against escape-eating; the \LUV pin carries a positive control. There are no `\cite`s and no new labels.

Right-margin scan: the cert gives 0 Overfull hboxes (> 2pt: 0, max 0.000pt) for the spliced build. The longest inline math is under the kit's 90-byte cap.

## Decisions Taken

- **D-a (route).** I take the fibre decomposition with a single real Fourier mode as the first-order class instead of square-integrable A.
  - Reason: it gives exact statements (analyticity per line, closed-form κ), and the obstruction and the positive Poisson statement are both sharp there.
  - Rejected: an abstract DOI/Birman–Solomyak route. It would only re-state that the indicator is not operator-Lipschitz, which is less informative than the explicit κ.
- **D-b (topology).** I record "P_ω at first order" as fibre-wise plus a weak form, and state that the norm derivative does not exist.
  - Rejected: smoothing the indicator to a surrogate g. That changes the declared cut (ch06), so it is not a routine choice. A smoothed P is not a projection either.
- **D-c (edge 2 framing).** I give the O1-a answer as an exact statement at order ε⁰ and a conditional statement at order ε¹ with explicit inputs H_S and H_T.
  - Rejected: claiming O1-a outright, which would be overclaiming, or recording a no-go on the lattice hint, which is not converged and outside H_S.
- **D-d.** I keep the lattice exploration out of the manuscript (numerical tier, non-converged) and in the fork list as avenue 4.
- **D-e.** I make no edit to the preceding paragraph's closer. Its "do not treat P_ω at first order" scopes that paragraph's own statements and remains true of them.

## Milestone assessment

Routine.
- Edge 1 (P_ω at first order) is answered precisely in a stated class, and edge 2 gets an exact zeroth-order answer and a conditional first-order answer.
- No critical-path step is derived from the matrix theory, and no missing link is closed without inputs: H_S and H_T are new inputs of (v).
- Not a breakthrough.

## Status-label recommendation

Current critical-path list (ch17 criterion / appH ledger): A, B, C, D1, E, F, G-derived, N. Problem A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change is recommended. The payload contains no status tokens (guarded).

## Author decision needed

None.

## Remaining open step

For edge 2, the O1-a statement still needs four things to hold beyond the stated conditions:
1. a derivation of H_T: the tangency-point contribution to the weak form, fork avenue 1;
2. a derivation of H_S in B's replica and proper-time scheme for a non-geometric first-order cut, fork avenue 2;
3. the regime |b|L_UV ≳ 1 (avenue 4);
4. several modes and second order.

For Problem A itself, the Missing step is unchanged: route (a) or route (b), with the route-(b) nonconstant-algebra sub-problem next (`A.P-omega-slice-momenta-state-on-range`), which can consume κ and the Poisson expansion.

## Special instructions for the gatekeeper

- Re-derive the cancellation in (i). D_ω[M_g] = M_{g·∂ω}, and appH's plane-wave formula for (J−M)_g has −(ζ·∂ω)φ. Check that the real-mode combination gives cos(q·y)(I_+S_b + I_−S_{−b}) with I_−(y) = I_+(y−b), using q·b = 0.
- Re-derive κ from the divided difference: the sign uses ω(y) − ω(y+b) = −⟨b·∂ω⟩. Check the gauge identification λ = 2g0 against appH (ii)'s symbol convention for e^{iεG}xe^{−iεG}.
- The Poisson expansion (iv) is expansion-level. Its remainder is not uniform, and the supports must avoid tangency of b to ∂R. Please check that the payload says this ("compact supports on which b·n does not vanish", and the closer "do not bound the remainder in (iv) uniformly or near the tangency points").
- (v) is conditional. It must not be read as establishing O1-a; the two inputs are named in the closer. It must not be cited as compatibility with B's S = A/4G identification beyond |b|L_UV << 1.
- Off-default runs: T56 'off-default ellipse' and T3 'quartic, ellipse, oblique b'. Suggested extra runs: change r0, θ, or the aniso κ parameter (`Cut(..., kap=)`). Each slope should stay near 2, and the endpoint-average tooth should stay near 1.
- The scout's √ε heuristic is corrected, not adopted. √ε applies to a local perturbation; the first-order B has none.
- The lattice numbers are not in the payload and must not be imported.
