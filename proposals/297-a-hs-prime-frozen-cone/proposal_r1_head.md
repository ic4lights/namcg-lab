# Proposal 297-a-hs-prime-frozen-cone, round 1

## Result

**First-line claim.** In B's own cover / proper-time scheme at the constant block, for the slice tuple with q1=0, b_J≠0 and away from tangency, the following hold for the response of the replica data of the Jordan cut along T_κ:
- The response depends only on the first-order change of the cut (exact).
- T_κ is the off-diagonal part of a globally defined shift operator Ξ_h = M_h S_b − S_{−b} M_h (exact).
- Ξ_h splits as 2𝒟_{h̄b} + R_b. The flow part 2𝒟_{h̄b} gives exactly the R_ε derivative, so its Λ² term is B's δA_G term (derivation within the class).
- The remainder R_b is computed exactly on the frozen cone at first order in ∇h. It reduces to one 2D function Υ_n(β), the shifted relative heat trace of the cone.

Consequences:
- The conclusion of 210 (iv) holds without H_S′, at first order in ∇h about the frozen cone: the first-order Λ² cut term is that of 1_{R_ε}(J), with ω entering at relative (|b|Λ)²ℓ/ℓ_ω for the entropy and (|b|Λ)^{2/n}ℓ/ℓ_ω for Rényi index n>1.
- H_S′ itself is **not** derived as stated. Its Λ³ bound holds for the τ-odd moment that enters for the entropy and for n=2. It **fails for n=3,4** as |b|Λ→0. The conclusion survives there at the slower rate.
- Frontier edge 3 falls out. For the entropy with a sharp proper-time limit, the τ-odd first moment of the half-space kernel is closed-form:
  - ∫(1−2τ)k dτ = (b_n²/3π|b|⁴)·Φ(|b|²Λ²/4), with Φ(V) = 1−(1+V)e^{−V};
  - it tends to the formal BW value of 210 (iii) as |b|Λ→∞, for every transverse direction of b.
  - This rests on ∂_nΥ_n(β)|_{n=1} = −(1/6)(1+β²/4)e^{−β²/4}. That identity is established by quadrature to 1e-12 at 13 values of β and is **not proved**.

**What is not established.**
- Analytic proof of the n→1 closed form.
- Bounds on the remainder beyond first order in ∇h and about the frozen cone; power counting only.
- Tangency (H_T); b₂≠0; b_J=0; slice, momenta and state.
- The link P̂_ε ↔ P_ω, which stays an input of 210 (i).
- Proper-time weights other than a sharp limit.
- Problem A stays OPEN. No label changes.

## Target and status

- **Problem A** (`sec:status-A`, appH L12-18, live).
  - Ledger: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
  - Original target (ch17 L721-723 and the A ledger label): Assumption `ass:dictionary` derived, or the chains of the other critical-path items re-derived without it.
- **Chain and edge.** Frontier chain 4, edge `A.O1-a.derive-HS-prime-frozen-cone-parametrix` (rank_post210 2).
  - Src: review-296-r2 Open avenue 1 and review-295-r2 Open avenue 1.
  - Gating: ch17 L690-693 says a derivation of B or F that still invokes `ass:dictionary` is DERIVED only after Problem A. This edge consumes B's replica machinery and edits only A's section.
- **Dependencies.**
  - B's frozen-cone / first-order relative heat trace paragraphs (appH L3632-3901), which use Mazzeo–Vertman.
  - Items 209 and 210 (appH L2656-2783).
  - `ass:emergent-op` for any diamond reading.
- **Classification of this package:** PROGRAMME-CONDITIONAL sub-lemma. It replaces the assumption H_S′ of 210 (iv) for that paragraph's conclusion, at first order in ∇h about the frozen cone. Nothing is DERIVED for Problem A.
- **Discrepancies found:** none between ch17 and the ledger for A. One substantive finding about a merged *assumption*: H_S′'s Λ³ bound fails for n≥3 (see the Milestone assessment).

## Source reading

Digest + targeted reads; this is not a full scan. `make_digest.py --check` printed DIGEST CURRENT, which is vacuous on this dirty tree. PRE was re-hashed first and matches the pin: 59c058c91ba33917e3c1006ea6f0ef8bf90e58a1 / 1679841.

Read in full:
- **Problem A:**
  - appH 209 paragraph (L2656-2729: P_ω at first order, with items (i)-(vi) and the κ definition at L2676);
  - appH 210 paragraph (L2731-2783);
  - the A Missing step (L2785-2795);
  - A ledger label (L12-18).
- **Problem B:**
  - "Locality of the L_UV² term" (L3423-3528);
  - "Jordan cut" (L3529-3631);
  - "relative heat trace at the constant block … kinked doubled data" (L3632-3742), including the C₁=0 lemma and m_p(n);
  - "relative heat trace for data perturbed at first order" (L3743-3835);
  - "remainder of the first-order relative heat trace" (L3836-3901);
  - the shared proper-time limit (L5508) and the contact-term passages (L3466-3475).
- **Other sources:**
  - ch17 L680-730, covering the sequence, the gating sentence and the A/B items of `sec:ch17-done`;
  - `eq:LUV-def` (ch03 L117-125);
  - Scope sections of proposals/295 and 296 review-r2;
  - frontier.yaml edge entry (L1791-1814);
  - reports/sme-scout-20261227-0915.md R1 (L7-13): Casini–Mazzitelli–Testé area-term universality is a lead only and was not used.
- **Labels:** `python scripts/label_index.py sec:status-B ass:emergent-op` lists both definitions and their use sites; both labels are used by the 209/210 paragraphs.

## Research and reasoning

### Setting and conventions
- Constant block, slice Π = {x²=0}, Euclidean coordinates of Π.
- Cover M_n of ℝ⁴ branched along ∂R, glued cyclically across R and identically across Π∖R.
- Relative heat trace T_n(s) per sector; replica data ½∫_{Λ⁻²}^∞ T_n(s) ds/s per sector with a sharp constant limit, as in B (L3470, L5508).
- Entropy S = −∂_n(·)|_{n=1}, using B's continuation (the Carslaw representation, as for m_p(n) at L3707-3712).
- One component throughout (tr𝕀=1, w_s=1); sectors add with w_s tr𝕀_s and their own Λ.
- Δ_Π ≥ 0. S_{±b}φ(y)=φ(y±b), which matches 209 (v).
- Pairs are indexed by their lower point y, {y, y+b}, as in 210's T_w.

### (i) Gauge invariance (exact)
Let Ξ be antisymmetric with [Ξ,1_R]=0, and let U act by e^{εΞ} on every slice x²≠0 of every sheet.
- U is unitary on L²(M_n). Its value at x²=0± is the same block-diagonal O, so it maps the form domain to itself: the gluing φ_k(0+)|_R = φ_{k+1}(0−)|_R and φ_k(0+)|_{R^c} = φ_k(0−)|_{R^c} is preserved.
- U is x²-independent, so ∫|∂₂Uφ|² = ∫|∂₂φ|², while ⟨Uφ, Δ_Π Uφ⟩ = ⟨φ, OᵀΔ_Π Oφ⟩.
- The quadratic forms are therefore unitarily equivalent, and T_n(s) is unchanged for every n and s.
- For general antisymmetric Ξ, write Ξ = Ξ_d + Ξ_off. At first order δL = [Δ_Π, Ξ_d] + [Δ_Π, Ξ_off], and the first term gives zero, so the response depends only on Ξ_off = [[Ξ,1_R],1_R], i.e. on Ṗ = [Ξ,1_R].
- Corollary, recorded in the proposal only: any orthogonal family with first-order generator Ξ_T modulo the commutant gives the same first-order replica data. This includes Kato's adiabatic transport P(ε)=U_ε1_RU_εᵀ with U̇=[Ṗ,P]U when it exists, whose generator at 0 is exactly [T,1_R]. Since P_ω is not norm-differentiable (209 (ii)), the 210 (i) link stays an input.
- Lattice check (n=2): block-diagonal response ≤ 3.6e-13 against an off-diagonal response of order 0.06-0.37 (lattice297.out, D1).

### (ii) Shift representation (exact)
- Ξ_h = M_h S_b − S_{−b} M_h is antisymmetric, since (M_hS_b)ᵀ = S_{−b}M_h.
- Its entries off the 1_R blocks sit only on crossing pairs: (y, y+b) ↦ h(y) and (y+b, y) ↦ −h(y).
- So [Ξ_h,1_R] = (1−1_R)Ξ_h1_R − 1_RΞ_h(1−1_R) has the pair entries σ(y)h(y), with σ(y) = 1_R(y+b) − 1_R(y) = ±1. That is T_w with w = σh, or equivalently h = σw.
- 209 (ii) gives κ = −½(1_R(y_J) − 1_R(y_J+b_J))cos(q·y)⟨ζ_J·∂ω⟩/⟨b_J·∂ω⟩ = ½σ cos(q·y)·ratio. Hence h = σκ = ½cos(q·y)⟨ζ_J·∂ω⟩_y/⟨b_J·∂ω⟩_y.
- h is smooth wherever ⟨b_J·∂ω⟩_y ≠ 0, i.e. away from the chords parallel to b, the tangency set of 209 (ii).
- For constant h, Ξ_h = h(S_b − S_{−b}) commutes with Δ_Π. So OᵀΔ_ΠO = Δ_Π and there is no change for any R: a translation Ward identity.
- Check A1 (verify_297): a random non-convex region on a line, random b, w: [Ξ_h,1_R] = T_w to 1e-14. Teeth: the wrong orientation sign fails.

### (iii) Midpoint expansion and the flow (exact algebra plus B's results)
- Expanding the shifts gives Ξ_h = 2𝒟_{h̄b} + R_b, with h̄(y) = h(y−b/2) and 𝒟_V = V·∂ + ½div V.
  - The O(b) and O(b²) terms match exactly.
  - Check A2 uses generic smooth h, ψ with sympy: coefficients of b and b² vanish and the b³ coefficient is nonzero. Teeth: the unshifted h leaves a b² term.
- 𝒟_V is antisymmetric, and e^{ε𝒟_V} is the unitary pull-back of the flow of V with its half-density.
- [𝒟_ξ,1_R] = ξ·∇1_R = −(ξ·n)δ_{∂R} for outward n. With ξ = 2h̄b this is the form −∫2h̄ b_n φ̄ψ dσ.
- h̄(z) uses averages over [z−b/2, z+b/2], centred at z. On ∂R, ∂ω = −|∂ω|n, so the ratio is (ζ·n)/(b·n) + O(|b|²), and cos(q·(z−b/2)) = cos(q·z) because q·b=0.
- Hence 2h̄b_n = cos(q·z)(ζ·n) + O(|b|²). This is exactly the leading term of 209 (iv), the derivative of 1_{R_ε}.
- Cover side:
  - The flow acts slice-wise and is x²-independent. U⁻¹(−∂₂²+Δ_Π)U = |g′|^{1/4}(−∇²_{dx₂²+g′})|g′|^{−1/4} with g′ = φ_*G on Π. This is B's class: a metric plus weight perturbation, x²-independent, so smooth across Π and even P-invariant.
  - By B L3743-3835 together with the remainder paragraph L3836-3901: dT_n/dε = tr𝕀 m₀ δA_G/(4πs) + O(1), with c_{−1/2}=0.
  - The Λ² term along this part is therefore the R_ε one, (1/48π)ΣΛ²δA with δA = −∫cos(ζ·n)H dA. This matches 210 (iv)'s displayed formula, with ω only through O(|b|²) in the displacement and no Λ factor.
  - This is B's derivation within the class, under B's hypotheses.

### (iv) Frozen cone (exact reduction; quadrature)
The frozen model is C_n × ℝ²_∥: the cone in the normal plane (x², y_n), with the cut along the ray {x²=0, y_n<0} = R side.

For affine h, [Δ_Π,h] = −2∂h·∂ gives:
- [Δ_Π,Ξ_h] = −2(∂h·∂)(S_b−S_{−b});
- [Δ_Π,2𝒟_{h̄b}] = −4(∂h·∂)(b·∂).

Using Tr(∂_jS_c e^{−sL_n}) = ∂_{c_j}[g_∥(c_∥)𝒯_n(c_n)], with g_∥ = e^{−|c_∥|²/4s}/(4πs) and 𝒯_n(c) = Υ_n(c/√s), and using that Υ_n is even (reflection plus sheet relabelling as in 210 (ii); checked numerically to 1e-16):
- **Normal gradient.** Resp_A = (∂_nh/π)s^{−1/2}e^{−β_∥²/4}Υ_n′(β). Resp_X = 4b_n g_∥(0)Υ_n″(0)/s = 0, since Υ_n−Υ_n(0) = O(|β|^{2+2/n}) (and O(β⁴) at n→1).
- **Tangential gradient.** Resp_A = −2(b_∥·∂h)g_∥Υ_n(β) and Resp_X = −2(b_∥·∂h)Υ_n(0)/(4πs). The remainder is the displayed second term.
- Check A3 (sympy) covers these, and the lattice check D3 confirms the normal formula, sign included.

Carslaw representation:
- For |ψ|<π, (1/n)Σ_m I_{|m|/n}(z)e^{imψ/n} − e^{z cos ψ} = −(1/4πn)∫e^{−z cosh u}B_n(u,ψ)du, with B_n = f((π−ψ)/n) + f((π+ψ)/n) and f(a) = sin a/(cosh(u/n) − cos a). At ψ=0 this reproduces B's m_p(n) normalisation; check C1 gives Υ_n(0) = m₀(n) to ≤ 2e-8.
- Differentiating at n=1 gives ∂_nB_n|₁ = 2π∂_u[sinh u/(cosh u + cos ψ)]. Integrating by parts:
  - u(β) := ∂_nΥ_n(β)|₁ = −(1/8π)∫d²x z e^{−(r²+r′²)/4} J(z,ψ);
  - J = 2[K₁(z) − cosψ K₀(z) − e^{−z}ψ sinψ − sin²ψ Rr(z,ψ)], using ∫₀^∞du/(cosh u + cos ψ) = ψ/sin ψ.
  - u(0) = −1/6 = ∂_n m₀ analytically (checked).
- Quadrature gives u(β) = −(1/6)(1+β²/4)e^{−β²/4} to ≤ 1e-12 at β ∈ {0.05, 0.3, 0.5, 0.7, 1, 1.5, 2, 2.2, 2.5, 3, 4, 4.5, 6}, plus the reversed shift. An independent central difference of the Bessel series in n at β=1 gives −0.16225025 against −0.16225016 (C3).
- How the closed form was found: it is the unique function for which the Λ→∞ limit of the regularised first moment equals the formal BW value of 210 (iii) for every obliqueness γ = |b_∥|/b_n. Requiring that gives an inverse Laplace transform in γ². The numerics therefore show that the proper-time Λ→∞ limit reproduces the formal first-law first moment in every transverse direction.
- Not proved analytically: the reduction to (r,r′,w) gives elliptic integrals and was not completed.

Rényi:
- Υ_n(β)−Υ_n(0) has local exponents (C5) of 2.98/3.00 for n=2, 2.67/2.69 for n=3 and 2.53/2.57 for n=4, approaching 2+2/n = 3, 2.667, 2.5.
- The leading coefficients from a two-term fit β^{2+2/n} + β^{2+4/n} are C₂≈0.0118, C₃≈0.0195 and C₄≈0.0216, all positive.
- Off-default n=1.5 gives 3.29 against 3.33.
- Origin of the exponent: the m=±1 terms (z/2)^{1/n}cos(ψ/n) of the cone kernel are non-analytic at the vertex. Over the region r ≲ β they contribute β²·β^{2/n}.
- No β² term appears, because B's ∫D_μν d²u = 0 (L3768) and boundary terms ∝ r^{2/n} vanish.

Lattice (2D, n=2; flat and antiperiodic sectors, M=36):
- The relative trace extrapolates to −0.12498 against −1/8 (deviation 0.1/√s exactly).
- 4√sΥ₂′ at β = 1, 1.5, 2, extrapolated quadratically in 1/√s from s = 16, 36, 64, gives 0.02750/0.04525/0.05193 against continuum 0.02746/0.04519/0.05187, within 0.15%.
- The s=144 row shows box effects for B=24 and is excluded from the fit; this is recorded.

### Entropy closed forms (sympy, A4)
- **Normal.** δS_N = −(1/(πb_n))∫₀^{b_nΛ}e^{−γ²β²/4}u′(β)dβ·∂_nh = −(b_n³/6π|b|⁴)Φ(|b|²Λ²/4)∂_nh. Its Λ→∞ limit is −b_n³/(6π|b|⁴), which equals ∫wk_BW for w = τb_n.
- **Tangential.** δS_T = (b_∥·∂h/24π)[Λ² − 4(1−e^{−V})/|b|² − 4b_n²Φ(V)/|b|⁴].
- **Small V.** δS_N + δS_T ≈ −(Λ⁴/192π)(b_n³∂_nh − |b_∥|²b_∥·∂h).
- **Mapping to 210's kernel.**
  - For h = normal coordinate, w = σh = τb_n, so ∫wk = b_n∫τk = −(b_n/2)∫(1−2τ)k by 210 (ii). Hence ∫(1−2τ)k = (b_n²/3π|b|⁴)Φ ≤ b_n²Λ⁴/96π.
  - With k = |b_n|K this bounds the K-moment by |b_n|Λ⁴/96π = Λ³·(|b_n|Λ)/96π. The H_S′ bound holds for the entropy.
  - Rényi, b normal: ∫(1−2τ)k_n = −2Δ Υ_n(b_nΛ)/(πb_n²) ≈ −(2C_n/π)Λ²(b_nΛ)^{2/n}. The K_n-moment is then ∼Λ³(b_nΛ)^{2/n−1}, unbounded relative to Λ³ for n>2 as |b|Λ→0.
- **Remark, not in the payload.** At |b|Λ≫1 the tangential remainder carries +(b_∥·∂h)Λ²/24π, which cancels the X-part's tangential Λ² piece. The full Ξ_h response is exponentially small for s ≪ |b|², so in the frozen model the Λ² term at |b|Λ≫1 is not the R_ε one. This is consistent with 209's requirement |b|Λ≪1 and bears on frontier edge 8.

### ω-dependence
- On ∂R, ∂ω ∥ n, so ratio = (ζ·n)/(b·n) there. Tangential derivatives of h near ∂R are therefore R-only up to O(|b|).
- ∂_nh contains ∂_n of the ratio, which is ω-dependent; it vanishes if ω depends only on the signed distance near ∂R. ∂_n cos(q·y) is q-data and not ω-data.
- Leading ω-entry: the normal remainder, relative to the area change Λ²|ζ|/ℓ.
  - Entropy: b_n²Λ²∂_nh/(8hH) ∼ (|b|Λ)²ℓ/ℓ_ω.
  - Rényi: (|b|Λ)^{2/n}ℓ/ℓ_ω.
- The X-part carries ω only at relative |b|²/(ℓℓ_ω), with no Λ.

### Comparison with the original target and with 210 (iv)
- 210 (iv) claimed, under H_S′, the R_ε Λ² term with ω at relative |b|Λℓ/ℓ_ω.
- Derived here, at first order in ∇h about the frozen cone and without H_S′:
  - entropy: the same conclusion with rate (|b|Λ)²ℓ/ℓ_ω, sharper than 210's |b|Λ;
  - Rényi n=2: rate |b|Λ, matching;
  - Rényi n≥3: rate (|b|Λ)^{2/n}, slower than |b|Λ, and H_S′ fails there.
- This moves the 209 (vi)/210 (iv) chain from "conditional on H_S′" to "derived within the class at frozen-cone first order". The P̂_ε ↔ P_ω input and the tangency input remain.
- Problem A's actual target, `ass:dictionary` or route (b), is untouched in substance. This is a sub-lemma of route (b)'s ω-independence step (D4 step 1b).

### Literature
- No new citations.
- Mazzeo–Vertman (already cited in B) is used only through B's integrated paragraphs.
- BW (already cited in 210) is used only through 210 (iii)'s formal value.
- Scout R1 (Casini–Mazzitelli–Testé, arXiv:1412.6522) was not used. It is a possible template for scheme statements; not independently verified here.

## Claim classification

| # | Claim | Class |
|---|---|---|
| 1 | Block-diagonal Ξ leaves T_n(s) unchanged; the response depends only on [Ξ,1_R] | established (exact; lattice 1e-13) |
| 2 | [Ξ_h,1_R] = T_w iff w = σh on lower points; h for T_κ explicit; constant h gives zero for every R | established (exact algebra) |
| 3 | Ξ_h = 2𝒟_{h̄b} + O(|b|³); [2𝒟_{h̄b},1_R] = R_ε derivative + O(|b|²) | established (exact expansion) |
| 4 | Along 2𝒟_{h̄b} the Λ² term is that of 1_{R_ε}(J) | conditional (B's first-order and remainder paragraphs, Mazzeo–Vertman existence, B's proper-time limits) |
| 5 | Frozen-model remainder formula for affine h in terms of Υ_n | established (exact reduction; sympy; lattice confirms to 0.15%) |
| 6 | ∂_nΥ_n|₁ = −(1/6)(1+β²/4)e^{−β²/4} | numerical identity (quadrature ≤1e-12 at 13 β; FD 1e-7); not proved |
| 7 | Entropy remainder closed forms and the odd moment (b_n²/3π|b|⁴)Φ; formal BW limit for every direction | established given 6 (sympy) |
| 8 | Υ_n−Υ_n(0) ∼ C_n|β|^{2+2/n}, C_n>0 for n=2,3,4 | numerical; general-n exponent is conjecture (vertex power counting) |
| 9 | H_S′'s Λ³ bound holds for the entering moment for the entropy and n=2, and fails for n=3,4 as |b|Λ→0 | numerical (from 8) plus exact mapping |
| 10 | Remainder beyond first order in ∇h and the frozen cone is subleading | unresolved (power counting only; not bounded) |
| 11 | The 210 (iv) conclusion without H_S′, with the stated ω-rates | conditional (on 4, 6/8, 10 as first-order truncation, H_T, the 210 (i) input, |b|Λ≪1) |
| 12 | Problem A | unresolved; OPEN |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`.

**Placement:** insert one paragraph immediately after the item-210 paragraph, whose last sentence ends "…derive the dictionary assumption, and close nothing in Problem~A.", and before the Missing step of Problem A.

**Anchor:** the full string `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:`. It occurs exactly once in PRE, at L2785; the short form occurs 9 times. Splice is canonical `replace(anchor, payload+anchor, 1)`. Nothing is removed or replaced, and all existing text is kept.

**Labels referenced:** `sec:status-B` and `ass:emergent-op` (both exist). No new labels and no citations.

**Stale passages elsewhere:** none edited. The 210 (iv) text remains correct as a conditional statement. The new paragraph records that its assumption's bound fails for n≥3 and that its conclusion holds without it at frozen-cone first order.

```latex
