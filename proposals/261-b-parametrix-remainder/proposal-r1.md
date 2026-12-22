# Proposal 261-b-parametrix-remainder, round 1

## Result

At first order about the constant block, the remainder of the density parametrix of item 260 is bounded. More
precisely, for every sector (scalar, ghost, connection), every reading (R3 / mean with data smooth across Π, and the
R1/R2 doubled readings with kinked data) and first-order data (metric g, weight, E, traceless connection):

    dT_n/dε (s) = tr I · m_0 · δA_G(∂D)/(4π s) + c_{-1/2} s^{-1/2} + O(1),    s → 0,   m_0 = (1/12)(1/n − n),

with c_{-1/2} = 0 for data smooth across Π and c_{-1/2} = item 259's kink functional for kinked doubled data. The
remainder is O(1), which is stronger than the O(|ln s|) asked for, and there is no s^{-1} ln s or ln s term.

The route needs no ε-uniformity of any heat expansion, which was the obstacle recorded in item 260's D1. It works as
follows.
- Item 260's exact first-variation formula pairs the data with the densities R, ∂_sR and D_ij of one fixed
  operator: the flat constant-block Laplacian on the torus branched along ∂D.
- The heat kernel of that one operator is polyhomogeneous on the edge heat space. This is the Mazzeo–Vertman (MV)
  structure theorem, imported with its hypotheses checked; their construction was read in the body (§3, §4, §5).
- Flatness and local isometry make the relative densities vanish to infinite order at the temporal diagonal.
- Together these give a scaling lemma: every weighted relative trace is s^{(k−2)/2} Φ(√s) with Φ smooth, so its
  expansion is pure Taylor.
- The s^{-1/2} coefficient is fixed by the first two front-face coefficients. The first is the frozen model. The
  second is the first Duhamel term, by uniqueness for the self-adjoint Friedrichs model.
- A point-reflection parity kills the Duhamel pairing for any smooth metric. This holds without normal coordinates on
  ∂D, and the sympy check P1 verifies it for a generic metric.

The same argument with weight c = 1 also re-derives the expansions of items 259 and 260 (constant block; constant-ρ G of
any amplitude with data on the cover smooth across Π). Their values of C_0 and C_1 are now obtained as front-face
coefficients, the remainder is O(1), and G_0 = 0 follows from the absence of logarithms.

**Consequence.** The premise of item 260's headline, "once the remainder of the parametrix is bounded", is discharged
at first order about the constant block. Of item 257's two hypotheses for item 256's Λ_UV² small-ball fixed-volume
stationarity, only the proper-time limits (H_Λ) remain at that order. This remains under ass:dictionary (the chart
region), ass:emergent-op and ass:lorentzian, exactly as in item 260.

**Tier.** The result is derived within the class, conditional on one imported theorem: MV's heat-kernel structure
theorem (Thm 1.2 / Prop. 3.4 of arXiv:1103.0448). Its hypotheses are checked for the constant-block torus, and the
construction was read in the body; only the convergence step of the Neumann series is cited by MV to Melrose. Problem B
stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Target and status

- **Problem B, ledger label verbatim (appH L2202-2205):** "Status: OPEN. Priority: CRITICAL PATH. Completion:
  PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block
  is not derived."
- **Missing step (appH L2225-2234):** derive δS_D = 0 for the allowed fixed-volume variations from the microscopic
  dynamics, and establish the area contribution and its relation to the emergent metric without presupposing it.
- **Ch17 completion item 2 (ch17 L707-710):** B is a lemma. This needs ass:EE to be no longer an assumption,
  fixed-volume variations to include the non-conformal tensor block, and no use of ass:dictionary. The sequence item
  (L664-665) is "derive the fixed-volume tensor-block stationarity from the microscopic action".
- **Critical-path set, re-derived:** ch17 L650-676 and L695-712 together with the ledger labels give A, B, C, D1, E,
  F, G-derived and N, which matches CLAUDE.md. A gates the DERIVED label of any B-chain that uses ass:dictionary
  (L671-676). No discrepancy was found.
- **Edge:** frontier `B.stationarity-hloc-parametrix-remainder-bound` (rank 10). Its sources are review-260-r2
  relaxation 2 and the ledger ## 260 follow-up.
- **Dependencies:** item 260's first-variation formula (accepted as exact); items 259 and 260's frozen moments,
  q_n = 0 and kink functional; MazzeoVertman2012 (already in bib).
- **Classification:** PROGRAMME-CONDITIONAL sub-lemma. It is the analytic input that item 260 named as missing. It does
  not close B.

## Source reading

- **Mode:** digest plus targeted reads. This is not a full scan.
- **Pins:** `make_digest.py --check` printed DIGEST CURRENT (dirty tree). appH has sha1
  4da99e2b7bcf311439c8d0853b28e1a3f3f15f12 (1,478,911 B) and bib has sha1 184f5bf78fc2629cce5652ed874ceb6d59ee7423.
  Both were re-hashed live after all runs and are unchanged.
- **Read in full:**
  - appH L2196-2240: B ledger label, Missing step and the opening of the stationarity paragraph.
  - appH L3015-3230: item 259 (L3015-3125), item 260 (L3126-3218) and the anchor at L3219.
  - The L4152 "Order at which the coupling enters" sentence, via grep context.
  - ch17 L650-712.
  - proposals/260: proposal-r2 §3-§6 and the Decisions, plus review-r1 and review-r2 in full.
- **Read in part:**
  - proposals/259: the fem_circle_259.py header and code, and the moment conventions in verify_259_moments.py.
- **Ledger:** `reports/ledger.md` ## 259 (L9212-9229) and ## 260 (L9230 to EOF) read in full. Nothing there
  contradicts the claims. Ledger ## 259 lists "s^0 coefficients and G_2" as open; this package shows that no
  logarithmic term occurs (G_2 = 0 as well) but computes no s^0 coefficient. It also re-derives, at front-face grade,
  the first-order kink functional on which the ## 259 M2 obstruction rests (same class, unchanged).
- **Labels:** `label_index.py` was run on ass:dictionary, ass:emergent-op, ass:lorentzian and ass:EE. All four are
  defined (ch03 L346, ch08 L288, ch04 L328 and ch06 L71). They are used here exactly as in item 260's scope sentence.
- **Literature:** Mazzeo–Vertman, arXiv:1103.0448, read on ar5iv in three windows, covering characters 0 to about
  155,000. The read covers §2.1 definitions, §2.5 Friedrichs, §3 (heat space, Def. 3.1, Props 3.2-3.4, the ff and td
  constructions, uniformity in ξ̃), §4 (eq. 4.1, Prop. 4.1) and §5 (the variation and the weighted trace
  Tr(α e^{-tΔ}), eqs. 5.4-5.6). The final roughly 23k characters (later §5 and the references) were not read.
- **Unreadable files:** none.

## Research and reasoning

### 0. What item 260 left open, and why the ε-route is avoided

Item 260 proves an exact first-variation formula for every sector:

    dT_n/dε = −s ∫_{M_n} ( tr I ((h^{ij} + w Ḡ^{ij}) D_ij + w ∂_s R) + tr E · R ) dV_Ḡ

Here R = k_n − k_1 on the diagonal and D_ij = ∂_i∂'_j(k_n − k_1) at coincidence, for the constant-block Laplacian.
Item 260 evaluates the s^{-1} and s^{-1/2} coefficients by pairing the data with the frozen densities and their
first-order Duhamel correction. It gives no bound on what is left.

Differentiating MV's expansion of T_n(ε) in ε would need the remainder to be uniform in ε. MV do not state this, and
in their §5 they differentiate in μ without justification (body read). I therefore do not use the ε-route.

The densities R and D_ij belong to **one fixed operator**, Δ_n: the Friedrichs Laplacian of the flat metric on the
torus branched along Σ = ∂D. So only the small-s structure of this single heat kernel, paired with coefficient
functions, is needed.

### 1. Imported theorem (MV), hypotheses checked

**Setting.** M is the flat four-torus branched n-fold along the smooth closed surface Σ ⊂ Π (item 259). In Fermi
coordinates (y, u), with r = |u| and χ ∈ [0, 2πn) the cone angle, the metric is

    dr² + r² dχ² + (𝔥 − 2u²K + (u²)² K𝔥^{-1}K) dy dy

with u² = r · (a trigonometric function of χ).
- g_0 = dr² + r²dχ² + 𝔥(y) is rigid and admissible: the fibre is a circle of fixed length 2πn, κ has no horizontal
  part, and the submersion onto (Σ, 𝔥) is Riemannian.
- h = g − g_0 is smooth in (r, χ, y) and O(r), so the metric is asymptotically admissible (MV §2.1).
- The indicial roots are constant: the fibre spectrum is (k/n)², independent of y.
- The operator is the Hodge Laplacian in degree 0, with the Friedrichs extension (MV §2.5).
- m = 4, b = 2, f = 1.

These are the hypotheses that items 259 and 260 checked at statement level. I re-checked them against §2.1 and §2.5 of
the body.

**MV Thm 1.2 / Prop. 3.4 (body).** The heat kernel H lies in Ψ^{2,0,ℰ}_{e-h}.
- Index sets (Def. 3.1): {(−b−3+ℓ+j, 0)} at ff with ℓ = 2, which is ρ_ff^{−b−1+j} with **no logarithms**;
  {(−m+p+j, 0)} at td; ∅ at tf; and E_lf = E_rf = {(ν+½+ℓ, p)} at the side faces.
- The heat space is parabolic. The ff projective coordinates (eq. 3.1) are ρ = √t, ξ = x/√t, ξ̃ = x̃/√t and
  w = (y−ỹ)/√t.
- The leading ff term is N_ff(H) = H^{C(F)} · H^{R^b}: the Friedrichs heat kernel of the cone times the Euclidean one.
  That is item 259's frozen model.
- Higher ff terms are obtained by solving model equations with inhomogeneity.
- At td, H_0 = (4π)^{−m/2} T^{−m} e^{−|Ξ|²}, and the higher terms solve transport equations whose sources depend only
  on earlier terms and the local Taylor data. MV state that this construction "is uniform in the parameter ξ̃,
  even up to the front face".

**Body-verification level.** I read the statements, the definitions and the construction steps. The convergence of the
Neumann series P^(3) is cited by MV to Melrose and others, and I did not verify it independently. MV also contains a
typo-level inconsistency in the stated leading ff exponent: Def. 3.1 has −b−3+ℓ, §3.2 has −b−1 and §3.3 has
ρ_ff^{−b−3}. This is harmless here, because only integrality and the absence of logs at ff are used, never the
absolute exponent. The leading power is fixed independently by the frozen model: R ~ s^{−2} in four dimensions. MV §5
computes Tr(α e^{−tΔ}) for a smooth endomorphism weight α by the same pushforward (eqs. 5.4-5.6), which is the
function-weighted case of Lemma A below.

### 2. Lemma A: structure of the relative densities on the lifted diagonal (derived from §1)

**(a) Temporal diagonal.** Away from Σ the cover is locally isometric to the base, and both are flat.
- The td expansion of H_n at an interior point is the local Hadamard series: H_0 Gaussian, transport terms from the
  local metric. That is the expansion of k_1∘(π×π) near the diagonal.
- On the diagonal, k_1(πx, πx) = (4πs)^{−2}(1 + O(s^∞)) uniformly (torus images).
- Hence R = H_n|_{D_h} − k_1∘π has an identically zero td expansion. Being polyhomogeneous on D_h, it vanishes to
  infinite order at td, jointly up to the corner td ∩ ff.
- The same holds for ∂_i∂'_j of both kernels near the diagonal, because derivatives act on the local expansions.

**(b) Front face.** Cartesian derivatives near ff are ∂_r = ρ^{−1}∂_ξ, r^{−1}∂_χ = ρ^{−1}ξ^{−1}∂_χ and ∂_y = ρ^{−1}∂_w
(+ smooth), together with the same for the primed variables. So D_ij lifts with its ff exponent shifted by −2 (still
integer, no logs), its td exponent shifted by −2, and factors ξ^{−1}, ξ̃^{−1} at the side faces.

**(c) Face c.** This is the diagonal at x → 0 with t fixed, the corner of lf and rf.
- R is bounded there: the Friedrichs condition selects r^0 and not log r for the k = 0 mode.
- D_ij grows at most like σ^{2/n−2}: modes r^{|k|/n} e^{ikχ/n} give |∇|² ~ r^{2/n−2} for k = ±1, and possible logs at
  lf do not affect integrability. Both are integrable against σ dσ for n > 0.

**Conclusion.** Writing σ = r/√s,

    R = s^{−2} R̂(√s, σ, y, χ),     D_ij = s^{−3} D̂_ij(√s, σ, y, χ),

where R̂ and D̂ are C^∞ in √s ∈ [0, s_0^{1/2}), all their √s-derivatives are O(σ^{−∞}) as σ → ∞ uniformly (by (a)),
and they are integrable at σ = 0 (by (c)). The region r ≥ r_0 contributes O(s^∞).

**Why √s-smoothness is uniform near the corners.**
- At ff ∩ td, ρ_ff = r = τσ and ρ_td = 1/σ with τ = √s. A polyhomogeneous function that is smooth in ρ_ff and
  O(ρ_td^∞) has the form f(τσ, 1/σ). Then ∂_τ^k f = σ^k (∂_1^k f)(τσ, 1/σ) = O(σ^{−∞}).
- At ff ∩ c, ρ_ff = τ and ρ_c = σ. The expansion in σ has coefficients smooth in τ.

### 3. Lemma B: weighted relative traces are s^{(k−2)/2} Φ(√s) with Φ smooth (derived)

**Weight class.** c = r^k c̃(y, r, χ) with k ≥ −1, where c̃ and its r-derivatives are bounded uniformly in χ. For
k = −1 the χ-dependence may instead be a finite sum of point masses.

**Computation.** Write dV = J(r, χ, y) r dr dχ dA_y with J smooth and J = 1 − u² tr K + …. Then

    ∫ c R dV = ∫ (τσ)^k c̃(y, τσ, χ) τ^{−4} R̂(τ, σ, y, χ) J τ² σ dσ dχ dA = τ^{k−2} Φ(τ),
    Φ(τ) = ∫ σ^{k+1} c̃(y, τσ, χ) J(τσ, χ, y) R̂(τ, σ, y, χ) dσ dχ dA.

Every τ-derivative of the integrand is a finite sum of terms of the form σ^j (∂_r^j c̃J) · ∂_τ^i R̂. These are dominated
uniformly by σ^{k+1+j} O(σ^{−∞}) at infinity and are integrable at 0. Dominated convergence then gives Φ ∈ C^∞[0, τ_0).

**The other pairings.** The same computation gives:
- s ∫ c^{ij} D_ij dV = s · τ^{k−4} Ψ(τ) = τ^{k−2} Ψ(τ) for k ≥ 0 (integrability against σ^{k+1} σ^{2/n−2});
- s ∫ c ∂_s R dV = s ∂_s(τ^{k−2} Φ) = τ^{k−2} (½(k−2) Φ + ½ τ Φ').

So **every term of dT_n/dε has the form τ^{k−2} × (C^∞ function of τ)**. Consequently, after the s^{−1} and s^{−1/2}
terms the remainder is O(1), and no logarithm can occur.

**The first-order data fall in this class.**
- **Smooth data** (R3 reading, the mean, or P-invariant data) are smooth functions of (y, u), so k = 0 and c̃ is smooth.
- **Kinked doubled data** (R1/R2) are smooth functions of (|u¹|, u², y) in Gaussian normal coordinates of Π (item 260's
  gauge caveat). Since |u¹| = r × (a bounded function of χ), this is k = 0 with c̃ bounded in χ. The value at r = 0
  does not depend on χ, because the data are continuous.
- **The kinked weight.** E = ½∇²δσ contains ½ · 2κ_σ δ(u¹). On the cover δ(u¹) = r^{−1} Σ_{rays} δ(χ − χ_j), with
  2n rays at spacing π. This is the case k = −1 with point masses.
  - *Check.* ∫ δ(u¹) r_c d²u = (2n/2πn) ∫ r^{−1} r_c d²u = m_{−1} s^{−1/2}/π. So −s ∫ tr E R gives
    −κ_σ m_{−1} s^{−1/2}/(4π²), which is exactly item 259's κ_σ term (appH L3086-3089).
- **The connection** drops out exactly (item 260).
- **Smooth E** enters with the prefactor s, so only at s^0.

### 4. Lemma C: the first two front-face coefficients (derived)

**Coefficients.** For k = 0:
- Φ(0) = ∫ σ c̃(y, 0, χ) R̂(0, σ, y, χ) dσ dχ dA. Since R̂(0) is the frozen density (N_ff(H)), this is the item 259/260
  frozen pairing. With item 260's moments (q_n = 0, ∫D_ab = m_0 𝔥_ab/(8πs²), and so on) it gives the s^{−1}
  coefficient tr I m_0 δA_G/(4π).
- Φ'(0) = ∫ σ² (∂_r(c̃J))(y, 0, χ) R̂(0) + ∫ σ c̃(y, 0, χ) ∂_τ R̂(0).

**First term of Φ'(0).** This pairs the Taylor-linear part of the coefficient (and of the measure) with the frozen
density.

**Second term of Φ'(0).** This needs a_1 := ∂_τ R̂(0), the first subleading ff coefficient. In ff coordinates at y_0
(scaling x − x_0 → λX with x_0 = (0, y_0)), write the operator as λ²Δ = N_0 + λ L_1 + O(λ²) and the kernel as
H = ρ^{−4}(A_0 + ρ A_1 + O(ρ²)). The heat equation, order by order in ρ, then gives
(∂_t + N_0) A_1 = −L_1 A_0, as an identity for the homogeneous extensions A_j(t, ·) = t^{(j−4)/2} a_j(·/√t). Two facts
fix A_1:
- the initial delta function sits entirely in A_0, since MV's leading term is the model kernel; so A_1(t) → 0 as
  t → 0, in L² against test functions;
- A_1(t) lies in the domain of the Friedrichs model with Gaussian decay.

The difference V = A_1 − Duhamel, where Duhamel = −∫_0^t e^{−(t−t')N_0} L_1 A_0(t') dt', solves the homogeneous model
equation with V(0) = 0 in L². Since N_0 is self-adjoint and nonnegative, ∂_t‖V‖² = −2⟨V, N_0 V⟩ ≤ 0, so V = 0. Hence
A_1 is the first-order Duhamel term, which is exactly item 260's "parametrix at first order". This is now a derived
identification, not an ansatz.

**Parity, general form.** Taylor-expand Δ = a^{ij}(x)∂_i∂_j + b^i(x)∂_i about x_0 in the coordinates (u, y − y_0). The
λ^1 part L_1 consists of the monomials X^k(∂_k a^{ij})(x_0) ∂_i∂_j and b^i(x_0) ∂_i. Each has one more derivative than
coordinate factors, so L_1 is odd under X ↦ −X. The map (u, y − y_0) ↦ −(u, y − y_0) lifts to an isometry of the
frozen model cone_n × T_{y_0}Σ for every n (rotation by π of the cone times reflection of the tangent plane), and it
preserves the Friedrichs domain. Therefore A_1 is odd under this map. On the diagonal at y_0 the map sends
(σ, χ) ↦ (σ, χ + π), so a_1(σ, χ + π) = −a_1(σ, χ). Every component of D^{(1)}_ij is odd as well, because a rank-2
tensor picks up (−1)² = +1. The first-order part of J is also odd.
- `verify_261_parity.py` P1 checks this for a **generic** smooth metric with arbitrary linear terms: 44 monomials.
- Controls: N_0 + L_1 is not odd, and an injected degree-0 term breaks oddness.
- This replaces item 260's argument through normal coordinates on Σ and y-translation invariance, and also covers the
  normal-connection and Christoffel terms that appear for a general G.

**Consequence.**
- If c̃(y, 0, ·) is invariant under χ ↦ χ + π (true for smooth data and for kinked data, whose value at r = 0 is
  constant in χ), the a_1-pairing vanishes after the χ-integral. The rotation by π is a bijection of the circle of
  length 2πn for every n.
- For **smooth data** the Taylor-linear part ∂_r c̃(y, 0, χ) = u^μ ∂_μ c / r is also odd, and the frozen density is
  invariant, so Φ'(0) = 0 and c_{−1/2} = 0.
- For **kinked data** ∂_r c̃ contains |cos|-type even terms, so Φ'(0) is the frozen first-moment pairing. That is item
  259's computation (the cone moments m_1, m_{−1} and q = (3/2) m_1), so c_{−1/2} is item 259's functional.
- The k = −1 weight term reaches s^{−1/2} only through Φ_E(0), the frozen moment m_{−1}.

### 5. Theorem (assembled)

Combining Lemmas A-C with the exact first-variation formula gives

    dT_n/dε = tr I · m_0 δA_G(∂D)/(4πs) + c_{−1/2} s^{−1/2} + O(1),

with c_{−1/2} = 0 for data smooth across Π and item 259's functional for kinked doubled data. This holds for every
sector and every reading at first order about the constant block.

**c = 1, constant-ρ G of any amplitude, data on the cover smooth across Π (items 259 and 260).**
- MV applies to the Laplacian of G, which is a smooth asymptotically admissible metric (item 260's check).
- The td cancellation holds because the cover is locally isometric to the base.
- ff has integer exponents and no logs.
- Parity holds for the generic metric.

So T_n = C_0/s + 0 · s^{−1/2} + O(1), with C_0 = m_0 A_G/(4π) from the frozen model at each y, no s^{−1} ln s and no
ln s.

**Literature consistency (not independently verified).** The absence of logarithms in the heat trace on a cover branched
along a curved surface agrees with the conical-singularity heat-trace literature (Fursaev; Solodukhin's review, eq. 70
form). That form is already used at L4152.

### 6. Numerics (counterexample teeth)

All runs use the cover of R^4 branched along the unit sphere in Π. As in item 260, they use the SO(3) mode reduction,
P1 FEM on the cover of a disc of radius 0.8 about the branch point, and the same-mesh flat-cone reference REF_X. The
continuum expansion of REF_X is c_{−1}/s + c_{−1/2}/√s + O(1) with exactly the frozen coefficients, so the lemma
predicts r_X = TOT_X − REF_X = O(1), with an extra factor s for D-weights. The growth exponent p is the slope of
log|r| against −log s over s ∈ [0.01, 0.04]:
- p < 0.3 means O(1) (or a log);
- p ≈ 0.5 means an s^{−1/2} term;
- p ≈ 1 means an s^{−1} term.

**Weighted traces of the fixed operator (`fem_weighted_261.py`).** n = 2 at NR24/NTH32/L32 and n = 3 at NR20/NTH24/L24.
Weights: W ∈ {1, u, |t|, u²} and a ∈ {δ_normal, traceless, off-diagonal, |t|δ_normal}.

At n = 2, every remainder is O(1):

| Remainder | p |
|---|---|
| F_one | −0.035 |
| F_u | +0.137 |
| F_abst | −0.524 |
| s·G_delta | +0.013 |
| s·G_kdelta | −0.174 |

- The F_one remainder at s = 0.01 is 0.046, against a leading term of size |m_0|/s = 12.5.
- The lattice factor of the leading term is 1.21 at s = 0.01, and the reference cancels it.

The teeth must, and do, fail the bound:

| Tooth | p at n = 2 | p at n = 3 |
|---|---|---|
| T1: F_abst without its frozen kink term | 0.558 | 0.577 |
| T2: s·G_kdelta without its frozen kink term | 0.543 | 0.557 |
| T3: F_one with a 10% wrong area | 0.989 | 1.018 |
| T4: raw s·G_delta without the q_n = 0 reference | 1.402 | 1.388 |

Kink coefficients on the **curved** edge, after the lattice factor (mean over s):

| Coefficient | Measured | Frozen prediction |
|---|---|---|
| F_abst √s, n = 2 | −0.0599 | (2/π) m_1 = −0.05986 |
| s·G_kdelta √s, n = 2 | −0.0605 | (1/π)(m_{−1} − m_1) = −0.05986 |
| F_abst √s, n = 3 | −0.1055 | −0.10556 |
| s·G_kdelta √s, n = 3 | −0.1112 | −0.11009 |

This confirms that the curvature-correction (a_1) pairing adds nothing at s^{−1/2}: Lemma C's parity, at a non-trivial
y-dependence.

**First-order derivative of the trace itself (`fem_deriv_261.py`).** This uses central differences h = 0.1 in the
amplitude of item 260's families `smooth` (generic metric and weight, area-changing) and `kinkb` (metric kink along
ν), at NR32/NTH40/L30. The reference REFd is the same-mesh 2D cone carrying the case's normal-plane data times the mode
sum.
- `smooth`: rem2 = dT/dε − dREFd/dε is O(1) with p = +0.058. The tooth that omits the area term gives p = 1.051.
- `kinkb`: rem2 is O(1) with p = −0.489. The tooth that omits the kink term gives p = 0.509.
- Using the continuum kink coefficient in place of the same-mesh one leaves a residual of the size of the known NR32
  lattice deficit of the kink coefficient (item 260: about 18%). This is why REFd is used, and the difference is
  reported in `fem_deriv_261_kinkb.out`.

**Limits of the numerics.** The s-range is a factor 4, and the lattice is P1. The numerics cannot separate O(1) from
O(ln s) by themselves. That distinction rests on Lemma B, which is analytic. What the numerics show sharply is the
absence of s^{−1/2} and s^{−1} residuals.

### 7. Forked avenues (directive 2026-10-15 / 2026-11-20), ranked derivation-first

1. **H_Λ (the proper-time limits) from the matrix algebra.** This is now the only hypothesis left at first order. It
   is the existing edge `B.relational-wedge-jordan-cut-matrix-basis-regulator`. It is positive-aimed and gated on
   nothing analytic. Transfer: any ρ-only regulator keeps the first-order equivalence, because the Λ² coefficient is
   exactly δA_G with an O(1) remainder.
2. **Beyond first order, nonconstant weight / E / connection (finite amplitude).** The same argument goes through
   verbatim for any Laplace-type operator whose heat kernel has MV's structure on the cover. What is missing is MV's
   theorem for −∇² + E with a fibre connection: MV prove it for Hodge Laplacians only. The indicial roots stay constant
   (E is lower order; the gluing is without rotation, so the holonomy around the small fibre circle tends to 1). This
   is a literature or extension task, positive-aimed.
3. **Second-order variation (the s^{−1} coefficient at second order).** Lemma B applies to second-order pairings with
   two Duhamel factors. This is positive-aimed, but its relevance for stationarity is only at second order.
4. **Reading selection (R3 / mean versus R1/R2).** This is unchanged by this package. It is already an edge.
5. **Record-only:** no new no-go arises.

## Claim classification

| # | Claim | Class |
|---|---|---|
| 1 | MV structure theorem for the constant-block torus (hypotheses checked; construction read in body; Neumann convergence cited by MV) | input (imported theorem) |
| 2 | Lemma A: relative R, D_ij = s^{−2}R̂, s^{−3}D̂ with R̂, D̂ smooth in √s, Schwartz in σ, integrable at σ = 0 | derived from 1 (td locality + flatness/local isometry; edge vector-field lift) |
| 3 | Lemma B: weighted traces τ^{k−2}Φ(τ), Φ ∈ C^∞; first-order data in the class (incl. kinks, kinked weight as k = −1) | derived from 2 |
| 4 | Lemma C: Φ(0) frozen; a_1 = first Duhamel term (uniqueness, self-adjoint Friedrichs model); L_1 odd under point reflection (generic metric) | derived from 1-2 (P1 sympy check) |
| 5 | dT_n/dε = tr I m_0 δA_G/(4πs) + c_{−1/2}/√s + O(1), c_{−1/2} = 0 smooth / item 259 functional kinked; every sector and reading, first order | derived within the class, conditional on 1 |
| 6 | c = 1: items 259/260 expansions with O(1) remainder, C_1 = 0, no s^{−1}ln s (constant block; constant-ρ G with data on the cover smooth across Π) | derived within the class, conditional on 1 |
| 7 | Item 260's premise "once the remainder of the parametrix is bounded" discharged at first order; of item 257's two hypotheses only H_Λ remains at that order | conditional (as 5; plus ass:dictionary, ass:emergent-op, ass:lorentzian as in item 260) |
| 8 | FEM: remainders O(1) on the curved edge; curved-edge kink coefficients = frozen within 2%; teeth fire | numerical consistency check (not proof) |
| 9 | Absence of logs consistent with the conical heat-trace literature | conjecture-level consistency, not independently verified |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`. **Single insertion** of one new paragraph immediately before the
unique anchor line (PRE L3219):

    \paragraph{The interface-deformed cone operator (model classification; not closure).}

That is, directly after the item-260 paragraph, which ends "…do not establish fixed-volume stationarity of the tensor
block. Problem~B remains open and PROGRAMME CONDITIONAL." Nothing is replaced, and every existing byte is kept. The
anchor occurs exactly once (generator assert) at a line start, preceded by a blank line.

```latex
\paragraph{The remainder of the first-order relative heat trace (derivation within the class; not closure).}
The preceding paragraph obtains the coefficients of \(s^{-1}\) and \(s^{-1/2}\) in
\(\mathrm dT_n/\mathrm d\varepsilon\) from the parametrix about the frozen model and leaves its remainder unbounded.
Its first-variation formula pairs the first-order data, cut off away from \(\bar D\) at a cost of order
\(s^\infty\), with \(R\), \(\partial_sR\) and \(D_{ij}\), which belong to the constant block alone, on the branched
torus of the paragraph on the relative heat trace at the constant block. By the structure theorem for the heat kernel
of the Friedrichs extension in~\cite{MazzeoVertman2012}, that heat kernel lifts to the parabolic heat space as a
polyhomogeneous function whose expansion at the front face proceeds in integer powers of \(\sqrt s\), without
logarithms, and begins with the heat kernel of the frozen model, and whose expansion at the temporal diagonal is the
local one. The cover and the base are flat, so these local expansions coincide, and \(R\) and \(D_{ij}\), whose
derivatives act near the front face as \(s^{-1/2}\) times derivatives in the scaled variables, vanish to infinite
order at the temporal diagonal. With \(r=\lvert u\rvert\), \(\chi\) the angle of the cone and
\(\varsigma=r/\sqrt s\),
\[
  R=s^{-2}\hat R\bigl(\sqrt s,\varsigma,y,\chi\bigr),\qquad
  D_{ij}=s^{-3}\hat D_{ij}\bigl(\sqrt s,\varsigma,y,\chi\bigr),
\]
where \(\hat R\) and \(\hat D_{ij}\) are smooth in \(\sqrt s\) up to \(0\), decrease with their derivatives in
\(\sqrt s\) faster than any power of \(\varsigma\), and are integrable against \(\varsigma\,\mathrm d\varsigma\) at
\(\varsigma=0\). Let \(c\) be \(r^k\), \(k\ge-1\), times a function smooth in \((y,r)\) up to \(r=0\) with bounds
uniform in \(\chi\), and bounded in \(\chi\) or, for \(k=-1\), a finite sum of point masses in \(\chi\). Then, with
\(\Phi\) smooth on \([0,s_0^{1/2})\),
\[
  \int_{M_n}c\,R\,\mathrm dV=s^{(k-2)/2}\,\Phi\bigl(\sqrt s\bigr),
\]
and \(s\int c^{ij}D_{ij}\,\mathrm dV\) and \(s\int c\,\partial_sR\,\mathrm dV\) have the same form for \(k\ge0\).
The coefficients of the first-order data are of this form: smooth for data smooth across \(\Pi\); for kinked doubled
data smooth functions of \(\lvert u^1\rvert\), which is \(r\) times a bounded function of \(\chi\), and of the other
coordinates, the kink of the weight entering \(E\) through the measure of \(\Pi\), with \(k=-1\) and point masses on
its rays. In the case \(k=0\), \(\Phi(0)\) pairs the value of \(c\) at \(r=0\) with the frozen model and gives the
coefficient of \(s^{-1}\) of the preceding paragraph; \(\Phi'(0)\) pairs the term of \(c\) linear in \(r\) with the
frozen model and the value of \(c\) at \(r=0\) with the coefficient of order \(\sqrt s\) at the front face. At
\(y_0\in\partial D\) that coefficient solves the heat equation of the frozen model with zero initial data and with
source the terms of the operator of dimension one applied to the frozen heat kernel, so by uniqueness for the
self-adjoint Friedrichs extension of the frozen model it is the first-order Duhamel term of the parametrix. In the
coordinates \((u,y-y_0)\) each term of dimension one carries one derivative more than coordinate factors, so it is
odd under \((u,y-y_0)\mapsto-(u,y-y_0)\), which lifts to an isometry of the frozen model for every \(n\), the
rotation by \(\pi\) of the cone times the reflection of the tangent plane. The Duhamel term is therefore odd, and its
pairing with a value at \(r=0\) invariant under \(\chi\mapsto\chi+\pi\) vanishes; the first-order part of the measure
is odd as well. Hence, for every sector and every reading at first order about the constant block,
\[
  \frac{\mathrm dT_n}{\mathrm d\varepsilon}
  =\operatorname{tr}\mathbb I\,\frac1{12}\Bigl(\frac1n-n\Bigr)\frac{\delta A_G(\partial D)}{4\pi s}
  +\frac{c_{-1/2}}{\sqrt s}+O(1),
\]
with \(c_{-1/2}=0\) for data smooth across \(\Pi\) and, for kinked doubled data, \(c_{-1/2}\) the coefficient of the
term in \(s^{-1/2}\) of the paragraph on the relative heat trace at the constant block. With \(c=1\) the same argument
applies to the Laplacian of \(G\) with constant \(\rho\) and data on the cover smooth across \(\Pi\), the cover being
locally isometric to the base, and gives the expansions of \(T_n\) of the two preceding paragraphs with remainder
\(O(1)\) and no term in \(s^{-1}\ln s\). A finite-element evaluation of the weighted traces on the cover of
\(\mathbb R^4\) branched along a sphere in \(\Pi\) gives remainders that stay bounded as \(s\) decreases, for smooth
and for kinked coefficients, and kink coefficients equal to those of the frozen model within the lattice error. At
first order about the constant block the remainder of the parametrix of the preceding paragraph is thus bounded, and
of the two hypotheses under which the paragraph on locality of the \(\LUV^2\) term gives the fixed-volume
stationarity of the \(\LUV^2\) term on small balls, only the proper-time limits remain at that order.

These statements use the structure theorem of~\cite{MazzeoVertman2012} for the Laplacian, which the operators at the
constant block are on each component of the fibre, and they are for the setting and readings of the preceding
paragraph at first order about the constant block and, with \(c=1\), for its class of \(G\) with constant \(\rho\).
They do not compute the terms of order \(s^0\), do not treat second order, the weight, \(E\) or the connection
sector beyond first order, Dirac fields or Moyal corrections, and do not derive the proper-time limits or the value
of the coefficient, which depends on Problem~F. The region, the identification of \(G\) with the emergent metric and
the reading of \(\Pi\) as a time slice use Assumptions~\ref{ass:dictionary}, \ref{ass:emergent-op}
and~\ref{ass:lorentzian} as in the preceding paragraph, and these statements do not identify this replica entropy
with the entropy of Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.
```

The block above is `payload_src_r1.tex` verbatim. The integrated bytes are `payload_r1_crlf.tex`.

**Labels and citations.**
- The labels used are ass:dictionary, ass:emergent-op, ass:lorentzian and ass:EE. All exist (generator plus
  label_index), and no new label is created.
- The only citation is MazzeoVertman2012, which already exists in the live bib. No BibTeX change, so citecheck is not
  needed.

**Stale passages elsewhere: none require editing.**
- Item 260's scope sentence "a bound on the remainder of that parametrix is not given here" stays true as scoped
  ("here").
- Item 260's headline "…only the proper-time limits remain once the remainder of the parametrix is bounded" is
  discharged at first order by the new paragraph's closing sentence.
- Item 259's sentence "The existence of the expansion is taken from MV; the values … use … the parametrix" stays true.
  The new paragraph adds the front-face identification and the O(1) remainder.
- L4152 ("derived at the constant block through the order s^{−1/2}") stays true. One could optionally add "and at
  first order about it", but I do not propose this, to keep the change minimal.

## Verification scripts

All scripts are in `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\261-b-parametrix-remainder\`.

| Script | Checks | Command (cwd) | Expected invariant output |
|---|---|---|---|
| `verify_261_parity.py` | P1: dimension-one part of a generic-metric Laplacian is odd under x → −x (44 monomials), first-order volume factor odd; CTRL-P1a/b fire. P2: exponent bookkeeping, no log; CTRL-P2 fires. P3: kink coefficients | `python verify_261_parity.py` (proposal folder) | `ALL PASS`; `P3 n=2: F_\|t\| coefficient (2/pi) m_1 = -0.059862` |
| `fem_weighted_261.py` | weighted relative traces F_W, G_a on the sphere cover (writes json) | `python fem_weighted_261.py --nr 24 --nth 32 --L 32 --out fem_weighted_261_n2_nr24.json` (about 350 s); `--nr 20 --nth 24 --L 24 --n 3 --out fem_weighted_261_n3_nr20.json` (about 150 s) | `EXIT 0` |
| `fem_weighted_summary_261.py` | remainder growth exponents, 4 teeth, curved-edge kink coefficients | `python fem_weighted_summary_261.py fem_weighted_261_n2_nr24.json` (and the n3 json) | `ALL PASS`; teeth p ≥ 0.54 |
| `fem_deriv_261.py` | central-difference dT/dε for `smooth` and `kinkb`, same-mesh data reference | `python fem_deriv_261.py --case smooth` / `--case kinkb` (about 85 s each) | `EXIT 0`; writes `fem_deriv_261_<case>_nr32.json` |
| `fem_deriv_summary_261.py` | rem2 O(1), teeth fire | `python fem_deriv_summary_261.py fem_deriv_261_smooth_nr32.json fem_deriv_261_kinkb_nr32.json` | `ALL PASS` |
| `check_quoted_261.py` | every number quoted in this proposal is recomputed from the json; CTRL1 (perturbed quote), CTRL2 (no payload decimals), CTRL3 (payload integers ⊂ derived set; injected foreign integer detected) | `python check_quoted_261.py` | `QUOTE-CHECK ALL OK` |
| `gen_payload_261.py` | PRE pin, anchor, cite/labels, kit guards (23 CTRL-FIRED), 12 package guards each with an injected control (XCTRL-FIRED incl. backslash-survival and control-word-at-eol), independent POST by slicing, counts unchanged | `python proposals/261-b-parametrix-remainder/gen_payload_261.py` (repo root) | see below |

**Generator lines** (`gen_output_r1.txt`):

    payload guards: CLEAN ; 23 x CTRL-FIRED ; extra guards: CLEAN ; 12 x XCTRL-FIRED (0 DEAD)
    POST recomputed independently by slicing: equal
    labels / Status / Priority / Completion counts unchanged: 17 / 11 / 11 / 11
    PRE   sha1 4da99e2b7bcf311439c8d0853b28e1a3f3f15f12  1478911 B
    INS   sha1 859416906d85660bf9d4b7bdcd07b41dbdfbd1be  6117 B  CRLF=66
    POST  sha1 d640b42b36822b3ae781e6cddc87a0b2e0d53c1e  1485028 B
    anchor PRE line 3219, POST line 3285 ; payload POST lines 3219-3284

**Certificate.** Command:
`python scripts/payload_kit.py cert <scratch outside repo> chapters/appH-microscopic-proofs.tex=proposals/261-b-parametrix-remainder/appH-spliced-r1.tex --probe "The remainder of the first-order relative heat trace"`.
Output (`cert_261_r1_output.txt`):

    rc=[0, 0, 0, 0] ; undefined citations 0, undefined references 0, multiply defined 0 ; bibtex Warning 0
    Overfull hbox: total 0, > 2.0pt 0, max 0.000pt ; 613 pages ; probe 1
    control (trailing space injected): git diff --check rc=2 -> FIRED ; CERT PASS

**Kit self-test:** `python scripts/payload_kit.py selftest` gives `SELFTEST PASS (23 positive controls fired …)`.

**Pinned hashes:**

| File | sha1 |
|---|---|
| payload_src_r1.tex | e7c36031f9071f2be7dac4120e3c512ac4d092c1 |
| payload_r1_crlf.tex | 859416906d85660bf9d4b7bdcd07b41dbdfbd1be |
| appH-spliced-r1.tex | d640b42b36822b3ae781e6cddc87a0b2e0d53c1e |
| gen_payload_261.py | 73a592a3feeb9277c2a214fecfab8528b363746c |
| verify_261_parity.py | 8e7687a190d33dabd8dfcfb10dfe38c76bc8665c |
| fem_weighted_261.py | adf380728552bf512efe246f6dd04cde87cc1906 |
| fem_deriv_261.py | 72e9d0ef78dfa98521338697b9429dc9e17b7713 |
| check_quoted_261.py | d237e7db51791b4728fac01fcdf375973bfaa9ca |

**Off-default runs recommended to the gatekeeper:**
- `fem_weighted_261.py --n 3` at another mesh, or `--R 1.5`;
- `fem_deriv_261.py --h 0.05` (linearity of the central difference);
- `verify_261_parity.py` after changing `random.seed` (generic metric).

## Decisions Taken

- **D1. Route: fixed-operator weighted traces rather than ε-differentiation of MV.**
  - *Reasons.* It needs no uniformity in ε, and MV's own §5 does not justify its μ-differentiation. It uses only one
    operator, whose MV hypotheses were already checked by items 259 and 260. It covers kinks and the kinked weight,
    which no smooth-family argument covers.
  - *Rejected:* ε-route with Cauchy estimates (needs holomorphic families of complex metrics, outside MV);
    Brüning–Seeley / Lesch resolvent calculus (heavier, and no parameter statement either); a self-contained
    Duhamel/Gaussian-bound proof (paper-length; the near-edge gradient bounds for D_ij are the hard part).
- **D2. Coefficient identification through the front-face coefficient a_1, with uniqueness for the self-adjoint
  model, rather than re-using item 260's parametrix wording.** This upgrades the tier of item 260's coefficients from
  "parametrix" to "front-face coefficient". The parity argument is stated in point-reflection form, which holds for any
  smooth metric and is machine-checked.
- **D3. Include the c = 1 consequence (items 259/260 with O(1) remainder, no logs).** It costs one sentence and is the
  input that the nonconstant-G (full-GR) direction consumes.
- **D4. No edit to items 259 or 260 or to L4152.** Their sentences remain true as scoped, and the new paragraph records
  the discharge. This is the smallest text.
- **D5. Numerics stay qualitative in the payload.** All quoted numbers are in the proposal and are quote-checked.

## Milestone assessment

Routine, and not a breakthrough. It discharges an explicitly stated analytic premise (item 260's parametrix remainder)
at first order, which strengthens a conditional sub-lemma of B. It is not M1: B's missing step still needs H_Λ, the
ass:EE identification, the F-gated coefficient, the A-gated DERIVED label and tensor-block stationarity itself. It is
not M2, since there is no no-go, and not M3, since nothing integrated is falsified; items 259 and 260 are confirmed and
sharpened. Suggested code: none.

## Status-label recommendation

The critical-path set from ch17 and the ledger is A, B, C, D1, E, F, G-derived and N. Only B is affected. Its labels
stay OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL, and **no label change** is proposed.

**3(c):** no definition, assumption, scope or status sentence is edited, and the package is a single added paragraph.
However, in substance the package changes the effective tier of integrated sentences:
- item 260's headline conditional ("once the remainder of the parametrix is bounded") is discharged at first order;
- items 259 and 260's coefficient values move from parametrix tier to front-face-coefficient tier with an O(1)
  remainder.

As the dispatch asks, I flag this explicitly as 3(c)-relevant and leave the gatekeeper to decide whether the full-scan
obligation attaches.

## Author decision needed

None.

## Remaining open step

To close B's missing step, beyond this package:
1. **H_Λ**, the proper-time limits, derived from the matrix algebra. This is now the only hypothesis left for item 256's
   Λ_UV² small-ball statement at first order.
2. **The identification with the entropy of ass:EE** (E-gated).
3. **The value of the coefficient** (F-gated, appH ~L3613-3618).
4. **Removal of ass:dictionary**: a Jordan cut away from the constant block (A-gated).
5. **Tensor-block stationarity itself**, beyond the small-ball Λ_UV² term.

Analytic extensions of this lemma, which are not needed at first order:
- MV's structure theorem for −∇² + E with a fibre connection (finite-amplitude weight, E and connection sectors);
- second-order pairings;
- Dirac fields and Moyal corrections.

## Special instructions for the gatekeeper

- **Must not be asserted:** closure of B; that the Λ² small-ball stationarity is derived (H_Λ remains); any statement
  beyond first order except the c = 1 class of items 259/260; that MV prove anything about the weighted traces (Lemmas
  A-C are derived here *from* MV's kernel theorem); a fully verified MV proof (the Neumann-series convergence is cited
  by MV).
- **Please re-derive:**
  - (i) the td cancellation, the relative density vanishing to infinite order *jointly* at ff ∩ td;
  - (ii) the τ-smoothness of Φ near the corners;
  - (iii) the uniqueness step for a_1. This needs A_1(t) → 0 and A_1 ∈ L² ∩ (Friedrichs domain); check both against
    MV's statement that the delta sits in N_ff(H);
  - (iv) the point-reflection parity, which P1 checks for a generic metric;
  - (v) the k = −1 kinked-weight consistency with item 259's κ_σ term, which carries the 1/π factor from the 2n rays.
- **Cross-check against MV.** The ff index of Def. 3.1 is integer with log power 0. Prop. 3.4 places H in
  Ψ^{2,0,ℰ}_{e-h}. If you find that the ff expansion of MV admits logs for asymptotically admissible non-even metrics,
  the remainder statement weakens to O(|ln s|), which is still the requested bound, and the "no term in s^{−1} ln s"
  clause would need G_0 = 0 from item 259 instead.
- **Ledger ## 259 M2.** The kinked-data s^{-1/2} functional behind the ## 259 M2 obstruction (R1/R2 one-half-space
  readings) is re-derived here at front-face grade. The M2 class is unchanged and is not extended.
