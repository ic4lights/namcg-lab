# Proposal 296-a-hs-proper-time-replica, round 1

Proposed ordinal 210. Problem A, chain 4. This is avenue 1 of `proposals/295-a-pomega-first-order/review-r2.md`, Scope section.

## Result

H_S, the slow-variation input of item (vi) of the 209 paragraph, is treated in B's cover/proper-time replica scheme at the constant block. The setting is the slice tuple (J1,J3,J4) with b_J ≠ 0 and q_1 = 0, so b_2 = 0 and Ṗ_ω acts on the slice.

1. **(i) Exact first-order reduction.** Every off-diagonal real symmetric cut change T, Ṗ_ω included, is the derivative of O_ε 1_R O_εᵀ with O_ε = exp(ε[T, 1_R]). The cut change therefore equals a change of the operator, −∂₂² + O_εᵀ Δ_Π O_ε, at the fixed Jordan cut 1_R(J). That operator acts sheet-wise inside B's cover construction.
2. **(ii) Exact symmetry lemma.** For a half-space, two cover symmetries are combined: the sheet relabelling (purity, R ↔ Π∖R) and the point reflection y ↦ −y. Together they force the straddling response density to be antisymmetric, k_n(τ) = −k_n(1−τ). This holds for every replica index n, every transverse b and every value of |b|Λ, given differentiability.
3. **(iii) Formal value.** The unregularised value is obtained from the Bisognano–Wichmann modular Hamiltonian and the first law: k(τ) = (b·n)²(1−2τ)/(π|b|⁴) in four dimensions and (1−2τ) in two. A symbolic derivation and lattice/hybrid computations confirm both the antisymmetry and the coefficient.
4. **(iv) Consequence for item (vi).** Dimension allows a tangent-half-space kernel of order Λ³ near ∂R.
   - Such a kernel would exceed the area variation by a factor Λℓ.
   - The |b|²-Taylor remainder of item (iv) applied to it would exceed the area variation by Λℓ(|b|Λ)².
   - So **H_S as stated in (vi) is insufficient**: slow variation of a kernel on the scale |b| does not exclude these terms.
   - The lemma removes all of the half-space part paired with the τ-even weight, exactly.
5. **What replaces H_S.** H_S is replaced by an assumption on the response kernel of the **Jordan cut 1_R(J) alone**, which does not involve ω. Its content is local form, bounds, and convergence of the curvature part. Under it:
   - the Λ² term of the first-order cut response is that of 1_{R_ε}(J) at nontangent points, up to a relative error that tends to 0 with |b|Λ;
   - ω enters at relative order |b|Λ·ℓ/ℓ_ω.
6. **The formal regime.** In the formal flat-boundary regime the finite cut response depends on ω through (b·∂)r̂. The ω-independence therefore really rests on the |b|L_UV ≪ 1 regime.

**H_S is not derived.** It is reduced to a sharper, ω-free kernel assumption. The obstruction that would otherwise make the conclusion of (vi) false, a dominant tangent-half-space term, is removed exactly.

## Target and status

- **Problem A** (appH `sec:status-A`, L15–17, verbatim): `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.`
- **Original target** (ch17 `sec:ch17-done`, Problem A item): derive `ass:dictionary`, or re-derive the other critical-path chains without it. The general matrix-to-modular map is a sub-problem of the second route.
- **Chain 4** concerns cuts without a selected tuple, items 207/209. Its edge here is **A.O1-a**: ω-independence of the L_UV² coefficient of the replica entropy at first order. Item 209 (vi) left this conditional on H_S, H_T, differentiability, |b|L_UV ≪ 1 and b_J ≠ 0.
- **Dependencies.**
  - B's Jordan-cut construction and its area term (appH L3474–3576). That area term rests on the local expansion derived through s^{-1/2} at L3578ff and on constant proper-time limits.
  - The values of Λ_UV,s and the coefficient. These depend on Problem F.
  - The identification of regions with diamonds, which uses `ass:emergent-op`.
- **Ch17 criterion for B** (L681): "derive the fixed-volume tensor-block stationarity from the microscopic action". B's area term is what (vi) feeds into.
- **Classification.** PROGRAMME-CONDITIONAL. Nothing is DERIVED for the target.
- **Discrepancies:** none found between the ledger label and ch17.

## Source reading

- **Mode:** digest + targeted reads. `make_digest.py --check` printed DIGEST CURRENT. Per the memory note, this is not proof of freshness on a dirty tree, so I re-pinned appH: sha1 68740cdb…, 1670064 B. This matches the orchestrator's PRE.
- **Read in full:**
  - the 207 paragraph (L2599–2653);
  - the 209 paragraph (L2655–2729);
  - A's ledger label (L13–20);
  - B's "Locality of the L_UV² term" (L3369–3472);
  - "Jordan cut" (L3474–3576), including the slice, A^J_D and the area term;
  - "relative heat trace … closed entangling surface" (L3578–3660);
  - the BW/first-law passage L5280–5300, for convention consistency (½Tr(h dΓ), BW for the half-space);
  - `review-r2.md` of 295 in full;
  - the SME scout `reports/sme-scout-20261227-0915.md` in full;
  - ch17 L676–690 and the `sec:ch17-done` label site.
- **Label checks:** `label_index.py` was run for sec:status-B, eq:LUV-def and ass:emergent-op, and their use sites were inspected. `BisognanoWichmann1976` exists in bib/namcg.bib (L267) and is already cited in appH.
- **No full scan.** No definition, assumption, scope or status passage changes, so 3(c) does not apply. No unreadable files.

## Research and reasoning

### Setting

- **Constant block, slice tuple, one real mode.** A_α = a_α cos(q·y), ζ = θ₀a, b = ½θ₀q, q·b = 0.
- **Restriction q₁ = 0.** b₂ = −½θ₁q₁ must vanish, so that Ṗ_ω maps functions at x² = 0 to functions at x² = 0. For b₂ ≠ 0 the slice construction must be redone (avenue 2 of 295); this package does not treat it.
- **Coordinates.** I work in slice coordinates in which G is Euclidean. The affine covariance of item 207 (i) carries ω, R, ζ and b covariantly.
- **Layer parametrisation.** Near a nontangent point z ∈ ∂R, every pair {y, y+b} that straddles ∂R is written {z−τv, z+(1−τ)v}, with v = ±b pointing out of R.
- **Pairing.** Item 209 (iv) gives ⟨φ, Ṗψ⟩ = ∫κ(y)(φ̄(y)ψ(y+b) + φ̄(y+b)ψ(y)) dy. This is T_κ, with (T_wψ)(y) = w(y)ψ(y+b) + w(y−b)ψ(y−b).

### (i) Reduction (exact, first order)

- **The projection family.** Let T be real symmetric with PTP = 0 = (1−P)T(1−P), where P = 1_R. Then Ξ = [T,P] = TP − PT is real antisymmetric. Put P̂_ε = O_ε P O_εᵀ with O_ε = e^{εΞ}. Its derivative is [Ξ,P] = TP − 2PTP + PT = T. P̂_ε is a projection for every ε.
- **Canonical action.** The algebra of the range of P̂_ε is generated by φ(O_ε f) and π(O_ε g) with f, g ∈ range P. The commutator is [φ(Of), π(Og)] = i⟨Of, Og⟩ = i⟨f, g⟩, so it is preserved.
- **Restricted covariances.** The restricted state has covariances ½⟨f, O_εᵀΔ^{∓1/2}O_ε g⟩ = ½⟨f, (O_εᵀΔO_ε)^{∓1/2} g⟩, using orthogonality of O. These are the covariances of the vacuum of −∂₂² + O_εᵀΔ_ΠO_ε on the fixed cut.
- **No implementability needed.** This is a statement about quasi-free states (restricted covariances), so unitary implementability is never required.
- **The cover.** The Euclidean preparation of that vacuum is a half-space integral. The operator acts at fixed x², so on B's cover it acts within each sheet: a horizontal segment at x² ≠ 0 never crosses the gluing locus.
- **Classification:** established (exact, first order). Treating the replica data of P_ω through P̂_ε at first order uses the differentiability input of (vi): both families have derivative T.

### (ii) Symmetry lemma (exact)

Take R = {n·y < 0}.

- **(a) Purity.** The n-sheeted cover glued cyclically across R and the one glued across Π∖R are isometric, by relabelling the sheets on x² < 0 (k → k+1). This holds for every operator acting at fixed x². So S_n(cut R; L) = S_n(cut Π∖R; L) for every n and every proper-time limit.
- **(b) Parity.** Let Π_p be y ↦ −y at fixed x². It is an isometry of the constant block (constant G), and Π_p 1_R Π_p = 1 − 1_R.
- **(c) Conjugation of T_w.** (Π_p T_w Π_p f)(y) = w(−y) f(y−b) + w(−y−b) f(y+b), so Π_p T_w Π_p = T_{w∘ι} with ι(y) = −y−b. The map ι sends the in-point z−τv of a pair to the in-point −z−(1−τ)v of the image pair. That is, (z, τ) ↦ (−z, 1−τ), and the layer measure is preserved.
- **(d) Evenness.** Π_p Ξ_w Π_p = [T_{w∘ι}, 1−P] = −Ξ_{w∘ι}. Hence S_n(P̂^w_ε) = S_n(P̂^{w∘ι}_{−ε}), using (b) and then (a).
- **(e) Antisymmetry.** Assume the first-order change is ∫_{∂R}∫₀¹ w k_n dτ dσ (differentiability). Tangential translations make k_n independent of z. Then (d) gives ∫w k_n = −∫(w∘ι)k_n = −∫w(z,τ) k_n(1−τ), so **k_n(τ) = −k_n(1−τ)**.
- **What the argument uses.**
  - It uses no small parameter.
  - It needs |b·n| > 0 (transverse b), so the pairs are as parametrised.
  - Ghost and connection sectors: the identities hold for each sector's cover determinant, since both symmetries are isometries of the cover data.
- **Classification:** established, exact, given B's cover scheme with constant limits and differentiability along T_w.

### (iii) Formal (unregularised) value

- **Setup.** K_R = π∫_{u<0}|u|(π² + (∇φ)²), from BW for the massless scalar. The first law gives δS = δ⟨K_R⟩. The transformed field is φ(y) + εw(y)φ(y+b), and π transforms likewise.
- **Ingredients:**
  - ⟨π(y)π(y+b)⟩ = ⟨∇φ·∇′φ⟩ = −1/(2π²|b|⁴);
  - ∇_yΓ(y−y′)|_{y−y′=−b} = b/(2π²|b|⁴);
  - the jump of w at u = −b·n carries weight |u| = b·n, and the jump at u = 0 carries weight 0.
- **Sum.** δS/area = ((b·n)²/(π|b|⁴)) ∫₀¹ w(1−2τ) dτ. The 1+1 analogue is ∫w(1−2τ)dτ.
- **Checks.**
  - Symbolic: S2, with a generic cubic weight.
  - Purity cross-check by hand: computing from the complement with |u_out| weights gives the same value.
- **Flat-boundary consequence (formal).**
  - κ = −½ cos(q·z) r, with r(τ) = r̂(z) + (½−τ)(b·∂)r̂ + O(|b|²/ℓ_ω²) and ∫(1−2τ)(½−τ) = 1/6.
  - This gives δS = −(1/12π)∫cos(q·z)(b·n)²(b·∂)r̂/|b|⁴ dσ.
  - The value is finite and ω-dependent unless r̂ is constant along b near ∂R, e.g. ω depending only on the normal coordinate. The area variation of a plane vanishes.
- **Classification:** formal (unregularised; entropies infinite, differences finite). It is not shown to be the |b|Λ → ∞ limit of B's scheme.

### Numerical tier (different regulators sharing purity and reflection; not B's proper-time scheme)

- **Lattice 1+1 harmonic chain** (pure ground state, Dirichlet, A = left half; FD ε = 1e-5).
  - Antisymmetry: k_j + k_{b−1−j} vanishes to 2e-7…9e-7 relative for the entropy and to ~1e-8 for Rényi-2.
  - BW shape (b−2j−1)/b²: within 1.6% (b=4), 0.3% (b=8), 0.9% (b=5), <0.05% (b=9).
  - Linearity holds.
  - A τ-even weight gives 0. The ω-moment (antisymmetric) weight gives ≈ 1/6, as predicted.
- **Teeth.**
  - A thermal state (β = 2, 5) breaks antisymmetry, with relative 1.0.
  - A reflection-breaking linear mass profile breaks it, with relative 1.5e-2 and 1.8e-2.
  - q·b ≠ 0 breaks the cos parity identity.
  - A generic, non-antisymmetric model frozen kernel pairs to a nonzero value.
- **Hybrid 3+1** (lattice normal direction, continuum transverse momentum, Gauss–Legendre radial integral with J₀ for b_∥). The per-area kernel is antisymmetric to ≤1e-6.
  - End-ratio to BW with b normal: 1.120 (b·n=4), 1.075 (5), 1.051 (6), 1.036 (7), monotone toward 1.
  - With b_∥ = b_n: 1.001 at every b_n. This confirms the (b·n)²/|b|⁴ factor.
- **Not computed:** any number in the regime |b|Λ ≪ 1. On a lattice, |b| ≥ a.

### (iv) Consequence for item (vi), and the replacement for H_S

- **Kernel size.** Write k_n = |b·n|K_n. Dimension allows K_n ~ Λ³ for the tangent half-space within Λ⁻¹ of ∂R.
- **What that would cost.**
  - Pairing it with κ ~ |ζ|/|b| over the layer gives ~Λ³|ζ| per area. The area variation is ~Λ²|ζ|/ℓ, so the ratio is Λℓ ≫ 1.
  - The (iv)-type Taylor remainder |b|²∂²K ~ |b|²Λ⁵ gives the ratio Λℓ(|b|Λ)².
  - So (vi)'s argument (H_S plus (iv)) does not by itself control these terms. The flat-plane translation argument kills them only after integrating cos(q·z) over an infinite plane, not locally.
- **What the lemma removes.** By (ii), the τ-even part of the weight meets the half-space kernel with zero result for every |b|Λ. That part carries r̂(z), hence ζ·n.
- **Assumption H_S′** (on 1_R(J) only). On pairs within ≪ ℓ of ∂R, K_n equals:
  - the kernel of the tangent half-space, bounded by CΛ³;
  - plus a part bounded by CΛ²/ℓ, whose pairing with T_κ tends to the derivative along 1_{R_ε}(J) as |b|Λ → 0.
- **Remainders under H_S′.** The half-space kernel enters only through τ-odd parts:
  - of r: (½−τ)(b·∂)r̂, size |ζ|/ℓ_ω, contributing Λ³|b||ζ|/ℓ_ω per area, i.e. relative |b|Λ·ℓ/ℓ_ω;
  - of the layer parametrisation about the tangent plane (Jacobian and in/out assignment, O(|b|/ℓ)), giving relative |b|Λ.
- **Λ² term.** The curvature part gives the derivative of the 1_{R_ε}(J) area term: −(1/48π)Σ w_s tr I_s Λ_s² ∫cos(q·y)(ζ·n)H dA_G. Here δn = −(ζ·n)cos(q·y) and δA = ∫H δn.
- **Classification:** conditional, PROGRAMME-CONDITIONAL. It rests on H_S′, differentiability, nontangent support (H_T untreated) and B's hypotheses.

### Hypotheses of the obstruction, and the fork

**The bounded obstruction.** H_S as stated is insufficient because of a potential Λ³ half-space kernel. Its hypotheses are:

- a generic kernel without symmetry;
- a smooth kernel at scale |b|;
- a pairing over the straddling layer.

**Relaxations explored:**

1. Symmetry (purity + parity) → **exact cancellation** (done).
2. Unregularised regime → explicit kernel, confirming antisymmetry (done).
3. A different regulator (lattice, hybrid) → same structure (done).

**Ranked open avenues, derivation-first:**

1. **H_S′ for B's scheme at the constant block.** Show that the straddling response kernel near a curved ∂R is the tangent half-space kernel plus a curvature part with the stated bounds and limit. Route: the cover heat-kernel representation δS = ½∫_{Λ⁻²}^∞ ds Tr(δL ∂_n e^{−sΔ_n}|_{n=1}) with δL = [Δ_Π, Ξ], via a frozen-cone parametrix plus the linear-in-K insertion. This is the same machinery as B's C₁ = 0 computation at L3600ff, and it would turn (iv) into a derivation at leading order in |b|Λ. *Positive, derivation-grade.*
2. **The frozen-cone kernel f(τ, |b|Λ) in the proper-time scheme**, using the Sommerfeld/Bessel continuation of the cone heat kernel at n=1. It would fix the τ-odd moments, and so the ℓ/ℓ_ω and Jacobian rates. ∂_n of the cone kernel has (rr′)^{|m|} ln(rr′) terms at the tip, so the rate may carry a log: O(|b|Λ ln(|b|Λ)) is a conjecture. *Positive.*
3. **b₂ ≠ 0, the slice for x²-shifting modes** (avenue 2 of 295). Transfer: (i) holds verbatim on any slice where T acts. (ii) needs a reflection that is a symmetry of the slice data. *Positive.*
4. **H_T at tangency points.** Weights there are unbounded (209 (ii)). Lemma (ii) does not apply, since b·n → 0.
5. **|b|Λ ≳ 1 with proper-time limits:** whether the regulated response tends to the formal value. *Bottom: expected outcome is a statement about the regime the conclusion does not use.*

## Claim classification

| # | Claim | Class |
|---|---|---|
| C1 | P̂_ε = O_ε1_RO_εᵀ, O_ε = e^{ε[T,1_R]}, is a projection with derivative T; O_ε canonical; restricted covariances = vacuum of −∂₂²+O_εᵀΔ_ΠO_ε on A^J_R | established (exact; first-order identification of P_ω's replica data with P̂_ε's uses the differentiability input) |
| C2 | Sheet relabelling: cover glued across R ≅ across Π∖R for operators acting at fixed x² | established |
| C3 | Π_pT_wΠ_p = T_{w∘ι}, ι: (z,τ) ↦ (−z,1−τ); Ξ ↦ −Ξ_{w∘ι}; S_n even | established (exact) |
| C4 | k_n(τ) = −k_n(1−τ), every n, b transverse, every \|b\|Λ | conditional on differentiability (linear-functional form); otherwise exact |
| C5 | Formal BW kernel (b·n)²(1−2τ)/(π\|b\|⁴) (4d), 1−2τ (2d) | formal (unregularised first law), symbolic check |
| C6 | Formal flat-∂R cut response −(1/12π)∫cos(b·n)²(b·∂)r̂/\|b\|⁴, ω-dependent | formal, to relative O(\|b\|²/ℓ_ω²) |
| C7 | Lattice/hybrid antisymmetry ~1e-6; BW agreement 12%→4% (b·n 4→7), 0.1% with b_∥ = b_n | numerical tier (other regulators) |
| C8 | A Λ³ half-space kernel would exceed the area variation by Λℓ; the Taylor remainder by Λℓ(\|b\|Λ)²; H_S alone does not exclude them | established (dimension/estimate; "allows", not "is") |
| C9 | Under H_S′: Λ² cut term = that of 1_{R_ε}(J), relative error → 0 with \|b\|Λ; ω at relative \|b\|Λ ℓ/ℓ_ω | conditional (PROGRAMME-CONDITIONAL) |
| C10 | H_S′ itself, its bounds, convergence rate | unresolved |
| C11 | Rate O(\|b\|Λ ln \|b\|Λ) | conjecture (not in payload) |
| C12 | H_T, b₂ ≠ 0, b_J = 0, slice/momenta/state at first order, state change at fixed cut | unresolved, untreated |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex` only. Insert one paragraph directly after the item-209 paragraph and immediately before Problem A's Missing step.

- **Anchor** (full, CRLF, occurs exactly once at PRE): `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:` (PRE line 2731). The short form `\paragraph{Missing step.}` occurs 9 times, so the full anchor is required.
- **Preceding text:** the 209 closer `…derive the dictionary assumption, and close nothing in Problem~A.`, asserted by the generator.
- **What is kept:** nothing is replaced, and no existing sentence changes. The 209 paragraph keeps its H_S wording. The new paragraph states what replaces it and does not edit (vi).
- **Splice:** canonical `replace(anchor, payload+anchor, 1)`. The payload ends in CRLF CRLF.

```latex
\paragraph{The response of the replica data of the Jordan cut to the first-order change of \(P_\omega\): the tangent half-space cancels (derivation within the class; not closure).}
Keep the notation of the preceding paragraph with the tuple \((J_1,J_3,J_4)\), \(b_J\neq0\) and \(q_1=0\), so that \(b_2=0\) and \(\dot P_\omega\) acts on functions on the slice \(\Pi\) of the Jordan cut of Section~\ref{sec:status-B}.
Work in coordinates of \(\Pi\) in which \(G\) is Euclidean, which the affine covariance of the Weyl functional calculus allows, hold the state of the constant block fixed, and take the cover integrals of that section with constant proper-time limits \(\Lambda_{\mathrm{UV},s}\), of the order of \(\LUV\) of Equation~\eqref{eq:LUV-def}, and \(\Lambda\) the largest of them.
Where \(b\) is transverse to \(\partial R\), a pair \(\{y,y+b\}\) with exactly one point in \(R\) is \(\{z-\tau v,\,z+(1-\tau)v\}\) with \(z\in\partial R\), \(0<\tau<1\) and \(v=\pm b\) pointing out of \(R\) at \(z\).
For a real weight \(w\) on such pairs let \(T_w\) be the real symmetric operator with \((T_w\psi)(y)=w(y)\psi(y+b)+w(y-b)\psi(y-b)\), so that \(\dot P_\omega=T_\kappa\).

(i) \emph{Reduction to a change of the operator.} For every real symmetric \(T\) with \(1_RT1_R=0=(1-1_R)T(1-1_R)\), such as \(T_w\), the operator \(\Xi=[T,1_R]\) is real and antisymmetric, and \(\hat P_\epsilon=O_\epsilon1_RO_\epsilon^{\mathrm T}\), with \(O_\epsilon=e^{\epsilon\Xi}\), is a projection with derivative \(T\) at \(\epsilon=0\).
Since \(O_\epsilon\) acts in the same way on the test functions of the fields and of the momenta, it preserves their commutators, and the vacuum of the constant block restricted to the fields and momenta at \(x^2=0\) smeared in the range of \(\hat P_\epsilon\) has the covariances of the vacuum of \(-\partial_2^2+O_\epsilon^{\mathrm T}\Delta_\Pi O_\epsilon\) restricted to \(\mathcal A^J_R\), with \(\Delta_\Pi\) the Laplacian of \(\Pi\).
That operator acts at fixed \(x^2\), so within each sheet of the cover, and the change of the cut is a change of the operator at the fixed Jordan cut \(1_R(J)\), inside the cover construction of Section~\ref{sec:status-B}.

(ii) \emph{The half-space.} Let \(R=\{n\cdot y<0\}\).
Relabelling the sheets below \(\Pi\) carries the cover glued cyclically across \(R\) to the cover glued across \(\Pi\setminus R\), for every operator that acts at fixed \(x^2\).
The point reflection \(y\mapsto-y\) of \(\Pi\) at fixed \(x^2\) is an isometry of the constant block that exchanges \(R\) and \(\Pi\setminus R\) and conjugates \(T_w\) into \(T_{w\circ\iota}\), with \(\iota(y)=-y-b\), which maps the pair at \((z,\tau)\) to the pair at \((-z,1-\tau)\).
Hence \(\Xi\) of \(T_w\) goes into minus \(\Xi\) of \(T_{w\circ\iota}\), and the cover integral of every sector, and so every R\'enyi trace, takes the same value on \(\hat P_\epsilon\) for \(w\) as on \(\hat P_{-\epsilon}\) for \(w\circ\iota\).
Suppose that the replica data are differentiable along these families, with first-order change \(\int_{\partial R}\int_0^1w\,k_n\,\mathrm d\tau\,\mathrm d\sigma\); by the translations along \(\partial R\) the density \(k_n\) depends only on \(\tau\), \(b\) and the limits.
Then, exactly,
\[
  k_n(\tau)=-k_n(1-\tau)
\]
for every replica index, every \(b\) transverse to \(\partial R\) and every value of \(\lvert b\rvert\Lambda\): a weight even under \(\tau\mapsto1-\tau\) changes no R\'enyi trace and not the entropy at first order.
Purity and the reflection are both used: for a thermal state of a harmonic chain, or a chain whose mass profile breaks the reflection, the computed density is not antisymmetric.

(iii) \emph{The formal value.} Without proper-time limits, the first law with the modular Hamiltonian of the half-space given by the Bisognano--Wichmann theorem~\cite{BisognanoWichmann1976}, for the massless scalar in four dimensions, gives
\[
  k(\tau)=\frac{(b\cdot n)^2}{\pi\lvert b\rvert^4}\,(1-2\tau),
\]
and \(1-2\tau\) in two dimensions.
The field at \(y\in R\) becomes \(\phi(y)+\epsilon w(y)\phi(y+b)\); the equal-time correlators of \(\pi\) and of \(\nabla\phi\) at separation \(b\) both equal \(-1/(2\pi^2\lvert b\rvert^4)\), and the jump of \(w\) at the inner edge of the layer contributes through \(\langle\nabla\phi(y)\,\phi(y+b)\rangle\).
For harmonic chains, and for a lattice in the normal direction with continuous transverse momenta, which share the purity and the reflection, the computed densities of the entropy and of the second R\'enyi trace are antisymmetric to about \(10^{-6}\) relative, the accuracy of the finite differences, and agree with these values within \(12\) per cent for \(b\) normal at \(b\cdot n=4\) lattice units, \(4\) per cent at \(7\), and \(0.1\) per cent for \(\lvert b\rvert^2=2(b\cdot n)^2\).
For a flat \(\partial R\), where the area does not change at first order, \(\kappa\) gives the finite change
\[
  -\frac1{12\pi}\int_{\partial R}\cos(q\cdot z)\,\frac{(b\cdot n)^2}{\lvert b\rvert^4}\,(b\cdot\partial)\hat r\,\mathrm d\sigma ,\qquad
  \hat r=\frac{\zeta\cdot\partial\omega}{b\cdot\partial\omega},
\]
up to terms of relative order \(\lvert b\rvert^2\) times the second derivatives of \(\hat r\), which depends on \(\omega\) beyond \(R\) unless \(\hat r\) is constant along \(b\) near \(\partial R\), as when \(\omega\) depends there only on the normal coordinate.

(iv) \emph{The cut term of item (vi) of the preceding paragraph.} Since \(q\cdot b=0\), \(\cos(q\cdot y)\) is constant on each segment, and \(\kappa=-\tfrac12\cos(q\cdot z)\,r\), with \(r\) the ratio of the averages of \(\zeta_J\cdot\partial\omega\) and \(v_J\cdot\partial\omega\) on the segment, which is \(\hat r\) at its midpoint up to \(O(\lvert b\rvert^2)\).
Write \(k_n=\lvert b\cdot n\rvert K_n\), with \(K_n\) the kernel of the response on the pair; dimension allows \(K_n\) of the tangent half-space at \(z\) to be of order \(\Lambda^3\) on pairs within \(\Lambda^{-1}\) of \(\partial R\).
Its pairing with \(\kappa\) would then be of order \(\Lambda^3\lvert\zeta\rvert\) per unit area, larger by \(\Lambda\ell\) than the change of the area term, which is of order \(\Lambda^2\lvert\zeta\rvert/\ell\) for a radius of curvature \(\ell\), and the remainder of the Poisson expansion applied to such a kernel would exceed it by \(\Lambda\ell(\lvert b\rvert\Lambda)^2\); a kernel slowly varying on the scale \(\lvert b\rvert\) does not by itself exclude these terms.
By (ii) the even part in \(\tau\) of the weight, which carries \(\hat r(z)\) and the factor \(\zeta\cdot n\), meets the half-space kernel with zero result at every \(\lvert b\rvert\Lambda\).
Assume that on pairs within a distance small compared with \(\ell\) of \(\partial R\) the kernel of \(1_R(J)\) is that of the tangent half-space, bounded by a multiple of \(\Lambda^3\), plus a part bounded by a multiple of \(\Lambda^2/\ell\) whose pairing with \(T_\kappa\) tends to the derivative along \(1_{R_\epsilon}(J)\) as \(\lvert b\rvert\Lambda\to0\), and let \(\ell_\omega\) be the length on which \(\hat r\) varies near \(\partial R\).
The half-space kernel then enters only through the odd parts in \(\tau\) of \(r\) and of the parametrisation of the layer about the tangent plane, at relative orders \(\lvert b\rvert\Lambda\,\ell/\ell_\omega\) and \(\lvert b\rvert\Lambda\).
Away from the points where \(b\) is tangent to \(\partial R\), the first-order change of the \(\Lambda^2\) term with the cut is therefore that of \(1_{R_\epsilon}(J)\),
\[
  -\frac1{48\pi}\sum_sw_s\operatorname{tr}\mathbb I_s\,\Lambda_{\mathrm{UV},s}^2\int_{\partial R}\cos(q\cdot y)\,(\zeta\cdot n)\,H\,\mathrm dA_G ,
\]
with \(H\) the mean curvature of \(\partial R\) for the outward normal, up to a relative error that tends to zero with \(\lvert b\rvert\Lambda\), and \(\omega\) enters it at relative order \(\lvert b\rvert\Lambda\,\ell/\ell_\omega\).
The slow-variation input of item (vi) is thereby replaced by this assumption on the kernel of the Jordan cut alone, which does not involve \(\omega\).

These are an exact first-order reduction in (i), exact symmetry statements in (ii), a formal value from the first law with lattice and mixed lattice computations in (iii), and a conditional statement in (iv).
They do not derive the local form of the kernel assumed in (iv), its bounds or the rate of convergence, compute the kernel with the proper-time limits, or show that the regularised response approaches the formal value for \(\lvert b\rvert\Lambda\gg1\).
They do not treat the points where \(b\) is tangent to \(\partial R\), modes with \(b_2\neq0\) or \(b_J=0\), the slice, the momenta or the state at first order, the change of the state with the cut held fixed, several Fourier components or orders beyond the first, the electric centre or a gauge-invariant subalgebra, identify the regions with diamonds without Assumption~\ref{ass:emergent-op}, derive the dictionary assumption, and close nothing in Problem~A.
```

The authoritative bytes are `payload_appH_r1.crlf.tex` (sha1 33975a7d…, 9018 B). The LF source is `payload_src_appH_r1.tex`.

- **Stale passages elsewhere:** none are made false.
  - The 209 (vi) sentence that "suppose[s] … a kernel that varies slowly on the scale |b|" stays correct as a hypothesis. The new paragraph records that this hypothesis is insufficient on its own and states what replaces it.
  - I recommend no edit to (vi). It is integrated text, and the new paragraph supersedes its input explicitly by reference ("item (vi) of the preceding paragraph").
- **References** (all verified to exist, unique): `sec:status-B` ×2, `eq:LUV-def`, `ass:emergent-op`, `\cite{BisognanoWichmann1976}`. No new labels and no bib change.

## Verification scripts

- **`verify_296.py`** (sha1 972964c9…)
  - S1/S2: symbolic correlators and the BW first-law kernel in 4d and 2d, plus the 1/6 moment.
  - S3: the parity involution, with a q·b ≠ 0 tooth.
  - L1/L2: the 1+1 lattice checks (antisymmetry of entropy and Rényi-2, BW shape, linearity, even/odd weights), with the thermal and reflection-breaking teeth.
  - H1: the hybrid 3+1 per-area kernel vs BW, including b_∥.
  - M1: the frozen-kernel mechanism tooth.
- **Outputs:** `verify_296.out` (defaults, sha1 bbf553b7…) and `verify_296_offdef.out` (off-default: other N, mass, b, β, profile and quadrature; sha1 38887f71…).
- **`make_payload_r1.py`** (sha1 81a48181…) and its output `make_payload_r1.out` (785571198…). It runs:
  - the PRE pin and anchor uniqueness and context;
  - the kit guards with all CTRL-FIRED controls;
  - backslash survival plus its control;
  - the status-token guard plus its control;
  - the number-provenance guard plus its control, which also asserts that the 12%/4%/0.1%/1e-6 sources are present in the outputs;
  - the splice and POST.
- **Cert log:** `cert-r1.log` (sha1 fd940617…).

**Reproduction pack** (run from the repo root, ≤10 min each):

```
python proposals/296-a-hs-proper-time-replica/verify_296.py            -> last line: ALL CHECKS PASS (40)
python proposals/296-a-hs-proper-time-replica/verify_296.py --offdef   -> last line: ALL CHECKS PASS (38)
python proposals/296-a-hs-proper-time-replica/make_payload_r1.py
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/296-a-hs-proper-time-replica/appH-microscopic-proofs-spliced-r1.tex --probe "the tangent half-space cancels"
```

**Expected invariants:**

- **S2:** δS/area − (b·n)²/(π|b|⁴)∫w(1−2τ)dτ ≡ 0 for a generic cubic w. In 1+1, δS − ∫w(1−2τ)dτ ≡ 0. The moment is exactly 1/6.
- **L1:**
  - b=4: k = [0.19044, 0.06348, −0.06348, −0.19044] vs BW [0.1875, 0.0625, …].
  - b=8: max rel dev 0.003.
  - Antisymmetry rel ≤ 9e-7.
  - Thermal tooth rel 1.00; reflection tooth rel 1.5e-2.
- **H1 end-ratios:** 1.120 (b_n=4), 1.051 (6); offdef 1.075 (5), 1.036 (7). With b_∥ = b_n: 1.001.
- **Kit:** `payload guards: CLEAN`, every `CTRL-FIRED`, `backslash-survival: CLEAN`, `CTRL-FIRED number-provenance`.
  - `PRE 68740cdb593d055063229cec06e52f3684db9b3a 1670064 B`
  - `INS 33975a7d1f2b03aae69a8af4810e1f9ce926cc9f 9018 B 53 CRLF`
  - `POST 0d660cfcd559e9ca4399a235eea2f12829ba5e4a 1679082 B (= PRE + INS: True)`
  - `insert at PRE line 2731`
- **CERT:**
  - `rc=[0, 0, 0, 0]`, `undefined citations: 0, undefined references: 0, multiply defined: 0`;
  - `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`, 674 pages;
  - `probe 'the tangent half-space cancels': 1`;
  - `git diff --check rc=0`, with its control FIRED;
  - `CERT PASS`.

## Decisions Taken

- **Restricted to q₁ = 0 (b₂ = 0)** rather than attempting the x²-shifting modes. Those need the slice construction, which the orchestrator excluded (avenue 2 of 295). Choosing this keeps Ṗ_ω acting within B's slice algebra, so the result lives in B's own construction.
- **Cut change → operator change (i)** rather than defining an ad hoc extension of B's scheme to non-geometric projections. The canonical map keeps everything inside B's cover construction with no new data. Rejected: a Gaussian symplectic-spectrum entropy functional, which would be a different regulator than B's.
- **H_S treated as a bound plus a replacement, not a claimed derivation.** The curvature-order kernel in the proper-time scheme needs a cone parametrix with a linear-in-K insertion. That is a full package (avenue 1), and asserting it here would be overclaiming.
- **Kept the formal-regime ω-dependent formula in the payload.** It is concrete evidence that the |b|L_UV ≪ 1 condition of (vi) is substantive. The conjectured log rate went to the proposal only.
- **No edit of the integrated (vi) wording.** The minimal-change rule applies; the new paragraph references and supersedes its input.

## Milestone assessment

Routine. There is an exact lemma and a sharpened conditional, but no critical-path step is derived. H_S′ remains an assumption.

## Status-label recommendation

- **Current critical-path set** (ch17 L711ff + ledger): A, B, C, D1, E, F, G-derived, N.
- **Affected label:** Problem A, `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.` Unchanged.
- No label change is recommended.

## Author decision needed

None.

## Remaining open step

To turn item (vi)'s first-order ω-independence of the L_UV² coefficient into a derivation at leading order in |b|L_UV:

1. **Derive H_S′ in B's proper-time scheme.** On a cover branched along a curved ∂R, the straddling response kernel must equal the tangent-half-space kernel plus a curvature part. The curvature part needs a bound CΛ²/ℓ and a pairing limit equal to the 1_{R_ε} derivative. A bound CΛ³ is also needed on the half-space kernel within Λ⁻¹ of ∂R.
2. **H_T:** the tangency points.
3. **Differentiability** of the replica data along T_w families.

Beyond (vi), Problem A additionally needs:

- b₂ ≠ 0 (slice construction);
- b_J = 0;
- the state change at fixed cut;
- several modes and second order;
- nonconstant backgrounds;
- the electric centre;
- route (a)/(b) of the Problem A item itself.

## Special instructions for the gatekeeper

- **Do not let the text be read as deriving H_S or closing (vi).** (iv) is conditional on an assumption stated in the paragraph. The exact content is (i), (ii) and the formal (iii).
- **Re-derive (ii)(c)–(d):**
  - Π_pT_wΠ_p = T_{w∘ι};
  - s(−y−b) = s(y) for a half-space through the origin;
  - Π_pΞ_wΠ_p = −Ξ_{w∘ι}.

  Then check the step S_n(P̂^w_ε) = S_n(P̂^{w∘ι}_{−ε}): parity first, then sheet relabelling. An earlier draft had the sign of Π_pṪΠ_p wrong; the correct statement is Π_pT_κΠ_p = +T_κ for κ∘ι = κ, and the minus sign lives in Ξ.
- **Check that the sheet relabelling is valid for operators acting at fixed x²,** including at x² → 0±. The pairs at x² = 0 are a null set in the cover integral.
- **Re-derive the BW kernel by hand.** The jump term at u = −b·n carries weight |u| = b·n. Check the sign of ∇Γ at y−y′ = −b.
- **Off-default suggestion:** run L1 with N=400, b=12, and a nonuniform test weight. Run H1 with b_∥ ≠ b_n, which requires editing the tuple.
- **Not in the payload, deliberately:** the conjectured O(|b|Λ ln|b|Λ) rate, and the claim that the regulated response for |b|Λ ≫ 1 has no Λ² term. Neither is supported.
- **Scope guard:** the cancellation is for the τ-even part against the *tangent half-space* kernel only. It says nothing about the curvature part, which carries the area variation.
