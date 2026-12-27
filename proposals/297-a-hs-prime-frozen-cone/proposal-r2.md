# Proposal 297-a-hs-prime-frozen-cone, round 2

## Response to review-r1 (ACCEPT WITH REQUIRED REVISIONS)

Corrections R1-R5 of review-r1 are applied **verbatim** to the payload. No physics is added, and no other byte of the payload changes. `diff_r1_r2.txt` lists exactly five changed lines, one per correction. `make_payload_r2.py` derives the r2 source from the r1 source and asserts each old string occurs once and each new string once afterwards. I checked every correction and found no error in any of them.

| Finding | Severity | Correction | How addressed |
|---|---|---|---|
| 1. Rényi rate stated for all n>1 | major | R5 (first clause) | "for the replica index \(n>1\)" becomes "for the replica indices \(n=2,3,4\) computed above". The general-n rate is now a conjecture in the claims table (claims 8b and 11b), in Result, and in the ω-dependence section. A generator guard checks that the old phrase is absent, with a positive control on the r1 source. |
| 2. Entropy rate (\|b\|Λ)² vs 210 (iv)'s \|b\|Λ | major | R5 (second clause) | The reconciling clause is added verbatim. It is checked against the source: 210 (iv) derives \|b\|Λℓ/ℓ_ω from the H_S′ upper bound Λ³ on the K-moment. Here the moment is \|b_n\|Λ⁴/96π = Λ³·(\|b_n\|Λ)/96π, one power of \|b\|Λ below that bound. The two orders therefore differ by exactly one power of \|b\|Λ, and 210 stays a correct, non-sharp conditional (no PRIOR-CLAIM-ERROR). Recorded as claim 13. |
| 3. "Υ_n″(0)=0 below" supported only for n=2,3,4 and n→1 | minor | R4 | The text now cites B's ∫D_μν d²u = 0. I checked that the cited paragraph exists ("The relative heat trace for data perturbed at first order about the constant block", appH L3743) and that its order-s⁻¹ display carries ∫D_μν d²u = 0 with μ,ν normal (L3772-3773). "Integrated normal components of D" therefore matches the source wording "The normal components of g therefore drop out" (L3778). In the research section, Υ_n″(0)=0 is now justified for every n from this identity, as in review-r1 check (iv). |
| 4. n is both the normal and the replica index | minor | R1, R2 | R1 defines n as the outward normal, ∂_nh = n·∂h, and the replica-index reading of the subscript. R2 replaces the partial-derivative notation ∂_n on Υ_n at n=1 with (d/dn)Υ_n\|_{n=1} in the display. The proposal text follows the same change, writing (d/dn)Υ_n throughout. |
| 5. "for β between 0.05 and 6" reads as the whole interval | minor | R3 | "at thirteen values of β" is applied verbatim. **Provenance note:** the r1 saved outputs recorded only 9 of the 13 values: C4 at 0.05, 0.5, 1.5, 2.5, 3 and 6, and B1 at 0.7, 2.2 and 4.5. The other four (0.3, 1, 2, 4) were run during r1 but not saved. I have recomputed them with the same `cone297.u_ent`. `run_u13_297.py` → `run_u13_297.out` reports \|diff\| ≤ 1.7e-17 against the closed form, with threshold teeth. `make_payload_r2.py` now asserts that the 13 distinct PASS values exist across `verify_297.out` and `run_u13_297.out`, with a positive control. This is provenance only, not new physics. |
| 6. No finding on the remaining points | — | — | Unchanged: header tier, closer, labels, emergence. |

PRE was re-hashed first and is unchanged: 59c058c91ba33917e3c1006ea6f0ef8bf90e58a1 / 1679841.
## Result

**First-line claim.** In B's own cover / proper-time scheme at the constant block, for the slice tuple with q1=0, b_J≠0 and away from tangency, the following hold for the response of the replica data of the Jordan cut along T_κ:
- The response depends only on the first-order change of the cut (exact).
- T_κ is the off-diagonal part of a globally defined shift operator Ξ_h = M_h S_b − S_{−b} M_h (exact).
- Ξ_h splits as 2𝒟_{h̄b} + R_b. The flow part 2𝒟_{h̄b} gives exactly the R_ε derivative, so its Λ² term is B's δA_G term (derivation within the class).
- The remainder R_b is computed exactly on the frozen cone at first order in ∇h. It reduces to one 2D function Υ_n(β), the shifted relative heat trace of the cone.

Consequences:
- The conclusion of 210 (iv) holds without H_S′, at first order in ∇h about the frozen cone: the first-order Λ² cut term is that of 1_{R_ε}(J), with ω entering at relative (|b|Λ)²ℓ/ℓ_ω for the entropy and (|b|Λ)^{2/n}ℓ/ℓ_ω for the Rényi indices n=2,3,4 computed. For general n>1 the Rényi rate is a conjecture from vertex power counting.
- For the entropy this rate is one power of |b|Λ below the order |b|Λℓ/ℓ_ω that 210 (iv) obtained under H_S′, because the entering moment lies below H_S′'s bound by |b|Λ. 210 (iv) stays correct as a conditional but is not sharp.
- H_S′ itself is **not** derived as stated. Its Λ³ bound holds for the τ-odd moment that enters for the entropy and for n=2. It **fails for n=3,4** as |b|Λ→0. The conclusion survives there at the slower rate.
- Frontier edge 3 falls out. For the entropy with a sharp proper-time limit, the τ-odd first moment of the half-space kernel is closed-form:
  - ∫(1−2τ)k dτ = (b_n²/3π|b|⁴)·Φ(|b|²Λ²/4), with Φ(V) = 1−(1+V)e^{−V};
  - it tends to the formal BW value of 210 (iii) as |b|Λ→∞, for every transverse direction of b.
  - This rests on (d/dn)Υ_n(β)|_{n=1} = −(1/6)(1+β²/4)e^{−β²/4}. That identity is established by quadrature to 1e-12 at 13 values of β and is **not proved**.

**What is not established.**
- Analytic proof of the n→1 closed form.
- The Rényi exponent 2+2/n, and hence the rate (|b|Λ)^{2/n}, for n outside {1.5, 2, 2.5, 3, 4}. The values 1.5 and 2.5 come from the gatekeeper's runs and mine.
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

Digest + targeted reads; this is not a full scan. In r2 I also re-read the B order-s⁻¹ passage (appH L3765-3780) for R4. `make_digest.py --check` printed DIGEST CURRENT, which is vacuous on this dirty tree. PRE was re-hashed first and matches the pin: 59c058c91ba33917e3c1006ea6f0ef8bf90e58a1 / 1679841.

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
- **Normal gradient.** Resp_A = (∂_nh/π)s^{−1/2}e^{−β_∥²/4}Υ_n′(β). Resp_X = 4b_n g_∥(0)Υ_n″(0)/s = 0.
  - Υ_n″(0) = 0 holds for every n by B's ∫D_μν d²u = 0 (appH L3772): ∫∂₁²k = −∫D_nn plus a total y_n-derivative, and the latter vanishes on each line x²≠0.
  - This is consistent with the computed exponents 2+2/n > 2 for n=2,3,4 and with O(β⁴) as n→1.
- **Tangential gradient.** Resp_A = −2(b_∥·∂h)g_∥Υ_n(β) and Resp_X = −2(b_∥·∂h)Υ_n(0)/(4πs). The remainder is the displayed second term.
- Check A3 (sympy) covers these, and the lattice check D3 confirms the normal formula, sign included.

Carslaw representation:
- For |ψ|<π, (1/n)Σ_m I_{|m|/n}(z)e^{imψ/n} − e^{z cos ψ} = −(1/4πn)∫e^{−z cosh u}B_n(u,ψ)du, with B_n = f((π−ψ)/n) + f((π+ψ)/n) and f(a) = sin a/(cosh(u/n) − cos a). At ψ=0 this reproduces B's m_p(n) normalisation; check C1 gives Υ_n(0) = m₀(n) to ≤ 2e-8.
- Differentiating at n=1 gives ∂_nB_n|₁ = 2π∂_u[sinh u/(cosh u + cos ψ)]. Integrating by parts:
  - u(β) := (d/dn)Υ_n(β)|₁ = −(1/8π)∫d²x z e^{−(r²+r′²)/4} J(z,ψ);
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
- No β² term appears, because B's ∫D_μν d²u = 0 (L3772) and boundary terms ∝ r^{2/n} vanish.
- The exponent 2+2/n is computed for n=2,3,4 (and 1.5, 2.5). For general n it is a conjecture from vertex power counting.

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
  - Rényi n=2,3,4 (computed exponents): (|b|Λ)^{2/n}ℓ/ℓ_ω. General n>1: same form conjectured.
- The X-part carries ω only at relative |b|²/(ℓℓ_ω), with no Λ.

### Comparison with the original target and with 210 (iv)
- 210 (iv) claimed, under H_S′, the R_ε Λ² term with ω at relative |b|Λℓ/ℓ_ω.
- Derived here, at first order in ∇h about the frozen cone and without H_S′:
  - entropy: the same conclusion with rate (|b|Λ)²ℓ/ℓ_ω, one power of |b|Λ below 210's |b|Λ. 210's order follows from the H_S′ upper bound, and the moment derived here, |b_n|Λ⁴/96π = Λ³(|b_n|Λ)/96π, lies below that bound by |b|Λ. 210 is not false, only not sharp; the payload says so (R5);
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
| 5 | Frozen-model remainder formula for affine h in terms of Υ_n; Υ_n″(0)=0 for every n (B's ∫D_μν d²u = 0) | established (exact reduction; sympy; lattice confirms to 0.15%) |
| 6 | (d/dn)Υ_n|₁ = −(1/6)(1+β²/4)e^{−β²/4} | numerical identity (quadrature ≤1e-12 at 13 β, all recorded in verify_297.out + run_u13_297.out; FD 1e-7); not proved |
| 7 | Entropy remainder closed forms and the odd moment (b_n²/3π|b|⁴)Φ; formal BW limit for every direction | established given 6 (sympy) |
| 8 | Υ_n−Υ_n(0) ∼ C_n|β|^{2+2/n}, C_n>0 for n=2,3,4 | numerical (n=2,3,4; also 1.5, 2.5 off-default) |
| 8b | The exponent 2+2/n for general n>1 | conjecture (vertex power counting) |
| 9 | H_S′'s Λ³ bound holds for the entering moment for the entropy and n=2, and fails for n=3,4 as |b|Λ→0 | numerical (from 8) plus exact mapping |
| 10 | Remainder beyond first order in ∇h and the frozen cone is subleading | unresolved (power counting only; not bounded) |
| 11 | The 210 (iv) conclusion without H_S′; ω-rate (|b|Λ)²ℓ/ℓ_ω for the entropy and (|b|Λ)^{2/n}ℓ/ℓ_ω for n=2,3,4 | conditional (on 4, 6/8, 10 as first-order truncation, H_T, the 210 (i) input, |b|Λ≪1) |
| 11b | The Rényi ω-rate (|b|Λ)^{2/n}ℓ/ℓ_ω for general n>1 | conjecture (rests on 8b); not asserted in the payload |
| 13 | Entropy rate is one power of |b|Λ below 210 (iv)'s |b|Λ, because the moment is below H_S′'s Λ³ bound by |b|Λ; 210 (iv) is a correct, non-sharp conditional | established (exact comparison of the moment with the assumed bound) |
| 12 | Problem A | unresolved; OPEN |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`.

**Placement:** insert one paragraph immediately after the item-210 paragraph, whose last sentence ends "…derive the dictionary assumption, and close nothing in Problem~A.", and before the Missing step of Problem A.

**Anchor:** the full string `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:`. It occurs exactly once in PRE, at L2785; the short form occurs 9 times. Splice is canonical `replace(anchor, payload+anchor, 1)`. Nothing is removed or replaced, and all existing text is kept.

**Labels referenced:** `sec:status-B` and `ass:emergent-op` (both exist). No new labels and no citations. R4 names the B paragraph by its title, not by `\ref`; that paragraph has no label, and the `\ref` count stays at 3.

**Stale passages elsewhere:** none edited. The 210 (iv) text remains correct as a conditional statement. The new paragraph records three things: its assumption's bound fails for n=3,4; its conclusion holds without it at frozen-cone first order; and (R5) the entropy order is one power of |b|Λ below 210's order because the moment is below the bound. The changes from r1 are exactly R1-R5 (`diff_r1_r2.txt`).

```latex
\paragraph{The response of the replica data of the Jordan cut to a weight on crossing pairs: the frozen cone in place of the kernel assumption (derivation within the class; not closure).}
Keep the setting and notation of the preceding paragraph, with \(b_J\neq0\) and \(q_1=0\), and for each sector the relative heat trace \(T_n(s)\) on the cover branched along \(\partial R\) of the paragraph on the relative heat trace at the constant block in Section~\ref{sec:status-B}, so that the replica data of the sector are \(\tfrac12\int T_n(s)\,\mathrm ds/s\) over proper times above \(\Lambda^{-2}\), with \(\Lambda=\Lambda_{\mathrm{UV},s}\) the limit of the sector.
At \(z\in\partial R\), with \(n\) the outward normal, write \(b_n=b\cdot n\), \(b_\parallel=b-b_nn\) and \(\partial_nh=n\cdot\partial h\); as a subscript of \(C_n\), \(\Upsilon_n\), \(k_n\) and \(K_n\), \(n\) is the replica index.

(i) \emph{Only the change of the cut enters.} Let \(\Xi\) be real and antisymmetric with \([\Xi,1_R]=0\).
The operator that acts by \(e^{\epsilon\Xi}\) on each slice \(x^2\neq0\) of each sheet preserves the gluing of the cover, cyclic across \(R\) and identical across \(\Pi\setminus R\), and it conjugates the cover operator of \(-\partial_2^2+e^{-\epsilon\Xi}\Delta_\Pi e^{\epsilon\Xi}\) into that of \(-\partial_2^2+\Delta_\Pi\), so \(T_n(s)\) does not change, for every \(n\) and \(s\).
Hence the first-order change of \(T_n(s)\) along \(e^{\epsilon\Xi}1_Re^{-\epsilon\Xi}\) depends on an antisymmetric \(\Xi\) only through its blocks off the diagonal of \(1_R\), that is, through the first-order change \([\Xi,1_R]\) of the cut.
On a lattice cover with \(n=2\), a random antisymmetric \(\Xi\) that commutes with \(1_R\) changes \(T_2(s)\) by at most \(10^{-12}\).

(ii) \emph{Shifts.} For a real function \(h\) on \(\Pi\) put \(\Xi_h=\mathcal M_hS_b-S_{-b}\mathcal M_h\), with \(S_{\pm b}\phi(y)=\phi(y\pm b)\).
It is antisymmetric, and \([\Xi_h,1_R]=T_w\) exactly when \(w(y)=(1_R(y+b)-1_R(y))\,h(y)\) at the lower points \(y\) of the crossing pairs, whatever \(h\) is elsewhere.
For \(\dot P_\omega=T_\kappa\), with \(\kappa\) of item~(ii) of the second preceding paragraph, this holds with
\[
  h(y)=\frac{\cos(q\cdot y)}2\,\frac{\langle\zeta_J\cdot\partial\omega\rangle_y}{\langle b_J\cdot\partial\omega\rangle_y},
\]
which is smooth on the pairs away from the points where \(b\) is tangent to \(\partial R\).
For constant \(h\) the operator \(\Xi_h\) commutes with \(\Delta_\Pi\), so the response vanishes for every \(R\).

(iii) \emph{The flow.} With \(\bar h(y)=h(y-\tfrac b2)\), and \(\mathcal D_V=V\cdot\partial+\tfrac12\operatorname{div}V\) for a vector field \(V\) of \(\Pi\), the expansion of the shifts gives
\[
  \Xi_h=2\mathcal D_{\bar hb}+\mathcal R_b ,
\]
with \(\mathcal R_b\) of order \(\lvert b\rvert^3\) on smooth functions and translation invariant for constant \(h\).
The unitary \(e^{2\epsilon\mathcal D_{\bar hb}}\) is the flow of the vector field \(2\bar hb\) with its density factor, and \([2\mathcal D_{\bar hb},1_R]\) is the form \(-\int_{\partial R}2\bar h\,b_n\,\bar\phi\psi\,\mathrm d\sigma\).
The averages in \(\bar h(z)\) are over the segment centred at \(z\), and \(\partial\omega\) is normal to \(\partial R\), so \(2\bar h\,b_n=\cos(q\cdot z)\,(\zeta\cdot n)\) up to \(O(\lvert b\rvert^2)\); to that order the form is the derivative of \(1_{R_\epsilon}\) of item~(iv) of the second preceding paragraph.
On the cover the flow changes the metric and the weight by data that do not depend on \(x^2\), and so are smooth across \(\Pi\).
By the paragraphs on the relative heat trace for data perturbed at first order and on its remainder, it changes \(T_n(s)\) by \(\operatorname{tr}\mathbb I\,\tfrac1{12}(\tfrac1n-n)\,\delta A_G/4\pi s+O(1)\), with \(\delta A_G\) the first-order change of the area of \(\partial R\) along the flow.
Along this part the \(\LUV^2\) term therefore changes as that of \(1_{R_\epsilon}(J)\) in item~(iv) of the preceding paragraph, and \(\omega\) enters it only at relative order \(\lvert b\rvert^2\), without a power of \(\Lambda\).

(iv) \emph{The frozen cone.} The remainder is evaluated at first order in the gradient of \(h\) on the frozen model of the paragraph on the relative heat trace at the constant block, the cone \(C_n\) of angle \(2\pi n\) in the plane normal to \(\partial R\) times the tangent plane.
Let \(\Upsilon_n(\beta)\) be the integral over \(C_n\) of the heat kernel at proper time \(1\) between a point and its shift by \(\beta\) along \(n\) within the sheet, minus \(n\) times the value for the plane; it is even, and \(\Upsilon_n(0)=\tfrac1{12}(\tfrac1n-n)\).
For affine \(h\), \([\Delta_\Pi,\Xi_h]=-2(\partial h\cdot\partial)(S_b-S_{-b})\) and \([\Delta_\Pi,2\mathcal D_{\bar hb}]=-4(\partial h\cdot\partial)(b\cdot\partial)\).
With \(\beta=b_n/\sqrt s\) and \(\beta_\parallel=\lvert b_\parallel\rvert/\sqrt s\), and since \(\Upsilon_n''(0)=0\) by the vanishing of the integrated normal components of \(D\) in the paragraph on the relative heat trace for data perturbed at first order, the remainder adds to the first-order change of \(T_n(s)\) of one component, per unit area,
\[
  \frac{\partial_nh}{\pi\sqrt s}\,e^{-\beta_\parallel^2/4}\,\Upsilon_n'(\beta)
  -\frac{b_\parallel\cdot\partial h}{2\pi s}\Bigl(e^{-\beta_\parallel^2/4}\,\Upsilon_n(\beta)-\Upsilon_n(0)\Bigr).
\]
With the representation of the cone heat kernel used there for \(m_p(n)\), and the continuation used for the commutative cone,
\[
  \frac{\mathrm d}{\mathrm dn}\Upsilon_n(\beta)\Big|_{n=1}=-\frac16\Bigl(1+\frac{\beta^2}4\Bigr)e^{-\beta^2/4}
\]
to within \(10^{-12}\) by quadrature at thirteen values of \(\beta\) between \(0.05\) and \(6\), and to within \(10^{-6}\) against a difference quotient in \(n\) of the Bessel series of the cone heat kernel; this closed form is not proved here.
For \(n=2,3,4\) the computed \(\Upsilon_n(\beta)-\Upsilon_n(0)\) grows as \(\lvert\beta\rvert^{2+2/n}\) with a positive coefficient, the order of the terms in \(r^{1/n}\) of the cone heat kernel at its vertex, and a lattice cover with \(n=2\) reproduces \(\Upsilon_2'\) at \(\beta=1,1.5,2\) within \(0.2\) per cent after extrapolation in the lattice spacing.
For the entropy of one component with a sharp limit \(\Lambda\), the remainder is, per unit area,
\[
  -\frac{b_n^3}{6\pi\lvert b\rvert^4}\,\Phi(V)\,\partial_nh
  +\frac{b_\parallel\cdot\partial h}{24\pi}\Bigl(\Lambda^2-\frac{4(1-e^{-V})}{\lvert b\rvert^2}-\frac{4b_n^2}{\lvert b\rvert^4}\,\Phi(V)\Bigr),
\]
with \(V=\lvert b\rvert^2\Lambda^2/4\) and \(\Phi(V)=1-(1+V)e^{-V}\le\min(1,V^2/2)\), so that for \(\lvert b\rvert\Lambda\ll1\) it is
\[
  -\frac{\Lambda^4}{192\pi}\Bigl(b_n^3\,\partial_nh-\lvert b_\parallel\rvert^2\,b_\parallel\cdot\partial h\Bigr)
\]
up to terms of order \(\lvert b\rvert^5\Lambda^6\lvert\partial h\rvert\).
For the tangent half-space and \(h\) equal to the normal coordinate the weight is \(\tau b_n\), and with item~(ii) of the preceding paragraph
\[
  \int_0^1(1-2\tau)\,k(\tau)\,\mathrm d\tau=\frac{b_n^2}{3\pi\lvert b\rvert^4}\,\Phi\Bigl(\frac{\lvert b\rvert^2\Lambda^2}4\Bigr),
\]
which tends to the formal value of item~(iii) there as \(\lvert b\rvert\Lambda\to\infty\), for every direction of \(b\) transverse to \(\partial R\), and is at most \(b_n^2\Lambda^4/96\pi\).
For the replica index \(n\) and \(b\) normal to \(\partial R\) the same moment of \(k_n\) is of order \(\Lambda^2(\lvert b\rvert\Lambda)^{2/n}\) for \(\lvert b\rvert\Lambda\ll1\), and that of \(K_n\) of order \(\Lambda^3(\lvert b\rvert\Lambda)^{2/n-1}\).
The bound by a multiple of \(\Lambda^3\) assumed in item~(iv) of the preceding paragraph therefore holds for this moment for the entropy and for \(n=2\), and fails for \(n=3,4\) as \(\lvert b\rvert\Lambda\to0\), as the order of the vertex terms suggests for every \(n>2\).

Near \(\partial R\) the tangential derivative of \(h\) is fixed by \(R\) up to \(O(\lvert b\rvert)\), since \(\partial\omega\) is normal to \(\partial R\), while \(\partial_nh\) depends on \(\omega\) beyond \(R\) unless \(\omega\) depends there only on the normal coordinate.
Hence, away from the points where \(b\) is tangent to \(\partial R\), with the remainder taken at first order in the gradient of \(h\) about the frozen cone, the first-order change of the \(\LUV^2\) term with the cut is that of \(1_{R_\epsilon}(J)\), given for the entropy in item~(iv) of the preceding paragraph, up to a relative error that tends to zero with \(\lvert b\rvert\Lambda\).
Relative to the change \(\Lambda^2\lvert\zeta\rvert/\ell\) of the area term, \(\omega\) enters the replica data at order \((\lvert b\rvert\Lambda)^2\ell/\ell_\omega\) for the entropy and \((\lvert b\rvert\Lambda)^{2/n}\ell/\ell_\omega\) for the replica indices \(n=2,3,4\) computed above, without the assumption on the kernel made there; for the entropy this is one power of \(\lvert b\rvert\Lambda\) below the order \(\lvert b\rvert\Lambda\,\ell/\ell_\omega\) obtained there under that assumption, since the moment above is smaller than its bound by \(\lvert b\rvert\Lambda\).

These are exact statements in (i) and (ii), an exact expansion in (iii) with the change of the \(\LUV^2\) term along the flow taken from Section~\ref{sec:status-B} under its hypotheses, and in (iv) an exact reduction to the cone, with a closed form at \(n\to1\) established by quadrature, computed exponents for \(n=2,3,4\) and a lattice check.
They do not prove the closed form or bound the terms of the remainder beyond first order in the gradient of \(h\) and about the frozen cone, which carry further powers of \(\sqrt s/\ell\) or of \(\lvert b\rvert\) times second derivatives of \(h\).
They do not treat proper-time weights other than a sharp limit, the points where \(b\) is tangent to \(\partial R\), modes with \(b_2\neq0\) or \(b_J=0\), the slice, the momenta or the state at first order, or the link to the replica data of \(P_\omega\) taken as an input in item~(i) of the preceding paragraph.
They do not treat several Fourier components or orders beyond the first, the electric centre or a gauge-invariant subalgebra, identify the regions with diamonds without Assumption~\ref{ass:emergent-op}, derive the proper-time limits or the dictionary assumption, and close nothing in Problem~A.
```

## Verification scripts

All scripts are in `proposals/297-a-hs-prime-frozen-cone/`; run them from that folder unless noted. Each run finishes in under 10 minutes.

| File | sha1 | Purpose |
|---|---|---|
| `cone297.py` | 24366b8a… | Υ_n by Bessel series; u(β) by the closed Carslaw-derivative integrand; graded Gauss–Legendre panels |
| `run_cone297.py` → `run_cone297.out` (d99e5b96…) | 0b355d1b… | Υ_n for n=2,3,4,1.5; evenness; FD in n; u at 7 β |
| `run_tau2deriv297.py` → `run_tau2deriv297.out` (317a2a8d…) | 7480ebbf… | Continuum Υ₂′ at β=1,1.5,2; small-β points at levels 14 |
| `lattice297.py` → `lattice297.out` (2b2fcf7c…) | 3c4cf833… | `python lattice297.py 36 16,36,64,144`: gauge invariance, shift representation, lattice Υ₂′ |
| `lattice297_r0buggy.py.txt` | 8e40488f… | Pre-fix copy, kept for audit: flat and twisted sector signs were swapped. Fixed before any reported number. |
| `verify_297.py` → `verify_297.out` (586e374f…) | c91dff0e… | 57 checks, listed below |
| `make_payload_r1.py` → `make_payload_r1.out` (d45446d7…) | 7d99f1b8… | r1, kept unchanged |
| `cert-r1.log` | 7e81adee… | r1 certificate, kept |
| `run_u13_297.py` → `run_u13_297.out` (a2bcdc4f…) | 32acd6a3… | r2: u(β) at the 4 values of R3's thirteen not recorded in r1 (0.3, 1, 2, 4); lists all 13 |
| `make_payload_r2.py` → `make_payload_r2.out` (9bb9cc7c…) | 58d7e1a6… | r2: applies R1-R5 verbatim, writes `payload_src_appH_r2.tex` and `diff_r1_r2.txt`, runs guards, splices. Run from the repo root |
| `diff_r1_r2.txt` | f26a994b… | Exactly 5 changed lines, one per correction |
| `cert-r2.log` | b8e25ab5… | r2 out-of-repo compile certificate |

What `verify_297.py` checks:
- **A1** shift algebra, with sign teeth.
- **A2** midpoint expansion, with unshifted-h teeth.
- **A3** frozen trace formulas.
- **A4** entropy closed forms and limits, and Φ bounds.
- **B1** live quadrature at off-default β 0.7, 2.2, 4.5, plus 3 rejected alternative closed forms.
- **C** run-file checks: m₀, evenness, FD in n, u values, Rényi exponents with non-analytic teeth, n=1.5.
- **D** lattice: gauge invariance, relative trace → −1/8, extrapolated Υ₂′ against continuum, plus sign teeth.

### Reproduction pack

```
cd proposals/297-a-hs-prime-frozen-cone
python verify_297.py            # unchanged from r1: 57 PASS lines; "SUMMARY: 0 FAIL"
python run_u13_297.py           # about 30 s; expect 4 PASS, "CTRL-FIRED threshold-teeth",
                                #   "all beta values (13): 0.05, 0.3, 0.5, 0.7, 1, 1.5, 2, 2.2, 2.5, 3, 4, 4.5, 6"
                                #   "SUMMARY: 0 FAIL"
cd ../..
python proposals/297-a-hs-prime-frozen-cone/make_payload_r2.py
```

Expected output of `make_payload_r2.py`, key lines from `make_payload_r2.out`:

```
r1 source f9147a439f64a1ea796fbb12ba2131f3dd9ce40b 9705 B reproduces r1 INS 467deec299c7de34a6a545e8bf093ba7212bf65d
R1..R5 applied verbatim (old 1 -> 0, new 0 -> 1)
CTRL-FIRED correction-anchor
r2 source c6fc0004e9933a88ff05102ce086e30c62ae6162 10294 B
hunk order (by line): R1 R4 R2 R3 R5
diff_r1_r2.txt: 5 hunks, 5 lines removed, 5 added; each pair = exactly one correction
PRE 59c058c91ba33917e3c1006ea6f0ef8bf90e58a1 1679841 B
anchor: full Missing-step anchor occurs exactly once (short form occurs 9 times)
CTRL-FIRED anchor-uniqueness
anchor context: preceded directly by the item-210 paragraph closer
CTRL-FIRED anchor-context
payload guards: CLEAN
CTRL-FIRED (all 24 kit controls: bom ... token-count:\ref)
backslash-survival: CLEAN / CTRL-FIRED backslash-survival
R1-R5 strings present byte-exact in CRLF payload; CTRL-FIRED r-string-survival
status/hard-number tokens: CLEAN / CTRL-FIRED status-tokens
renyi-scope: no "replica index n>1" claim; CTRL-FIRED renyi-scope (present in r1)
numbers in payload: [...] ; unlisted: [] / CTRL-FIRED number-provenance
R3 "thirteen values of beta between 0.05 and 6": 13 distinct PASS values ... / CTRL-FIRED thirteen-count
INS 4739879ffe1ed1c2d7363041ce7f9ee9731b5308 10365 B 70 CRLF
POST 3bc5e5b6051d0c31bf5d5f2076e27388fffc354c 1690206 B (= PRE + INS: True)
insert at PRE line 2785 (before the Missing step of Problem A)
```

The `\Upsilon` token count rises from 10 to 11, because R1 adds `\(\Upsilon_n\)`. The number set is unchanged; "2,3,4" adds no new number.

Compile certificate (scratch outside the repository; removed afterwards):

```
python scripts/payload_kit.py cert <scratch> chapters/appH-microscopic-proofs.tex=proposals/297-a-hs-prime-frozen-cone/appH-microscopic-proofs-spliced-r2.tex --probe "the frozen cone in place of the kernel assumption" --probe "computed above, without the assumption"
  -> 3bc5e5b6051d0c31bf5d5f2076e27388fffc354c chapters/appH-microscopic-proofs.tex (1690206 B)
     sequence rc=[0,0,0,0]; undefined citations 0, undefined references 0, multiply defined 0
     Overfull hbox: total 0, > 2.0pt 0, max 0.000pt ; 676 pages ; probes 1, 1
     git diff --check rc=0 ; control FIRED ; scratch trees removed: True
     CERT PASS
```

Payload sha1s (r2):
- Source (LF): `payload_src_appH_r2.tex` c6fc0004… (10294 B).
- CRLF payload (INS): `payload_appH_r2.crlf.tex` 4739879ffe1ed1c2d7363041ce7f9ee9731b5308 (10365 B, 70 CRLF).
- Spliced copy (POST): `appH-microscopic-proofs-spliced-r2.tex` 3bc5e5b6051d0c31bf5d5f2076e27388fffc354c (1690206 B) = PRE + INS.

The r1 files (`payload_*_r1*`, `appH-microscopic-proofs-spliced-r1.tex`, `make_payload_r1.*`, `cert-r1.log`) are kept unchanged for audit.
## Decisions Taken

1. **Gauge choice for the response.** I represent T_κ through the globally defined Ξ_h, licensed by lemma (i), rather than the pair-local Ξ_T = [T,1_R]. Ξ_T's Taylor expansion fails at the edge, while Ξ_h has smooth coefficients and makes the R_ε part exact.
   - Rejected: direct parametrix of the pair kernel K_n(τ). It is non-smooth at the cone vertex at scale |b|, which is exactly the obstruction 210 recorded.
2. **Target the entering moment, not the pointwise H_S′.** The 210 (iv) conclusion consumes only the pairing of the τ-odd part of the weight, which is linear in τ at leading order. Deriving that pairing turns the chain into a derivation. A pointwise kernel bound would be stronger than needed, and it is false for n≥3.
3. **Record the n≥3 failure of H_S′ as a bounded statement inside the new paragraph, without editing 210.** 210 (iv) is a correct conditional, and its consequence survives at a different rate. An erratum to 210 would be disproportionate. This is the smallest accurate text.
4. **Sharp proper-time limit.** It is B's stated scheme (one constant limit per sector). Φ is specific to it; the small-|b|Λ powers are not. This is stated in the scope.
6. **(r2) Corrections applied verbatim.** R1-R5 were checked and found correct, and are applied without alteration. R4 depends on a paragraph title, which I verified at appH L3743. R5's comparison is |b_n|Λ⁴/96π against Λ³·|b_n|, a factor |b_n|Λ/96π, which is one power of |b|Λ.
7. **(r2) Provenance for "thirteen".** I recomputed the four r1 β values that were not recorded, instead of weakening R3's count. The alternative, changing "thirteen" to "nine", would have altered the gatekeeper's verbatim text with no mathematical reason, since the values were computable within the budget.
5. **Numerical identity status.** The n→1 closed form is presented as established by quadrature and explicitly "not proved". Upgrading it needs an analytic proof, left as an open item.

## Milestone assessment

Routine: a sub-lemma. No milestone is claimed. This was considered against two triggers:
- **Trigger 1.** It is not a critical-path step for Problem A. `ass:dictionary` and route (b) remain. It replaces an assumption inside a conditional sub-chain of route (b) step 1b, at frozen-cone first order.
- **Trigger 3.** It finds that the *assumption* H_S′ of the merged item 210 (iv) has a bound that fails for Rényi n≥3 as |b|Λ→0. This is not an error in a merged claim:
  - 210 states H_S′ as an assumption and draws conditional consequences;
  - those consequences remain true where H_S′ holds (entropy, n=2);
  - for n≥3 the conclusion still holds, at a slower rate.

  The gatekeeper may judge otherwise. If so, the n≥3 sentence is the place to look, and its evidence is the C5 exponent fits.

## Status-label recommendation

Current critical-path list, re-derived from ch17 L719-730 and the ledger: A, B, C, D1, E, F, G-derived, N. Affected labels: none. Problem A stays "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

## Author decision needed

None.

## Remaining open step

Ranked derivation-first:
1. **Analytic proof of (d/dn)Υ_n|₁ = −(1/6)(1+β²/4)e^{−β²/4}.** Positive-aimed and transfers directly. Leads:
   - the elliptic reduction in (σ = r+r′, δ = r−r′, w);
   - the observation u = −(2π/3)(2+s∂_s)K₁(b).
2. **Bound the remainder beyond first order in ∇h and the frozen cone.**
   - Needs the Mazzeo–Vertman front-face expansion applied to finite-shift pairings, uniformly in β ≤ |b|Λ.
   - This turns claim 11 from frozen-cone first order into a full statement at |b|Λ≪1.
3. **H_T (tangency points)** (frontier edge 5). Ξ_h is singular where ⟨b·∂ω⟩→0. The shift representation may help: h blows up like 1/⟨b·∂ω⟩ on a set of measure ∼|b|, and the response is linear in h.
4. **b₂≠0** (edge 4). The shift S_b then moves x², so lemma (i)'s slice-wise U no longer acts within slices. Gated on the slice construction (edge 6). Transferable: (i) and (ii) are algebraic.
5. **Link P̂_ε ↔ P_ω** (210 (i) input). Lemma (i) reduces it to the existence of an orthogonal transport whose generator has off-diagonal part [Ṗ_ω,1_R]. Kato's construction gives one when Ṗ is bounded, which fails here (209 (ii)).
5b. **The Rényi exponent 2+2/n for general n** (claim 8b). An analytic vertex expansion of the cone kernel's m=±1 terms would turn the n=2,3,4 rate into an all-n statement. This is positive-aimed but secondary for the entropy chain.
6. **|b|Λ≳1 and the O1-b map** (edge 8). The frozen-model formulas above are valid at all |b|Λ. At |b|Λ≫1 the Λ² term is not R_ε's; recorded in the proposal only.
7. Bottom (negative-aimed): extending the n≥3 failure of the pointwise H_S′ to higher odd moments. It would only sharpen a bounded statement, and it is not proposed as the next package.

The original target of Problem A (the dictionary, or route (b) in full) is untouched.

## Special instructions for the gatekeeper

- **Re-derive (i).** Check that slice-wise block-diagonal U preserves the cover form domain, including at x²=0±, and the quadratic form.
- **Re-check the sign chain** h = σw, σ = 1_R(y+b)−1_R(y), κ = ½σcos·ratio, and h for T_κ. The lattice D3 sign and verify A1 test it.
- **Re-derive [Δ_Π,Ξ_h] and the frozen trace formula.** Confirm especially Resp_X(h=y_n)=0. This needs Υ_n″(0)=0, which now rests for every n on B's ∫D_μν d²u = 0 (R4).
- **Off-default runs.** Run `u_ent(β)` at a β of your choice against the closed form (about 5 s each), and `tau(n, β)` for a non-integer n.
- **r2 scope.** The only payload changes are R1-R5; check `diff_r1_r2.txt`, which has 5 hunks. The Rényi rate is asserted for n=2,3,4 only.
- **Must not be asserted:**
  - that H_S′ is derived;
  - that the n→1 closed form is proved;
  - that the remainder beyond first order is bounded;
  - anything about tangency, b₂≠0, b_J=0, or the slice/momenta/state;
  - any closure of Problem A or label change.
- **The payload's ω-rates** hold relative to the area change Λ²|ζ|/ℓ, for |b|Λ≪1, at first order in ∇h about the frozen cone. Check that the payload says so.
- The `__pycache__` in the folder is a Python artefact. Ignore it.
