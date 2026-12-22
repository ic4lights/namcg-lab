# Proposal 260-b-hloc-perturbed-data, round 1

## Result

**Claim (derivation within the class).** Work at first order in ε about the constant block, in the setting of item
259. The data are G = Ḡ + εg, the weight ρ, a traceless fibre connection and an endomorphism E. After item 257's
conjugation, each sector is −∇²_G + E on a fibre glued without rotation, and Σ = ∂D ⊂ Π is a smooth closed surface.
On the n-sheeted cover, the first variation of the relative heat trace is

    dT_n/dε = tr I (1/12)(1/n − n) δA_G(∂D)/(4π s) + C_1' s^{-1/2} + (terms from data of dimension ≥ 2).

Here δA_G = ½∫_{∂D} 𝔥^{ab} g_ab dA is the first-order change of the G-area.

- **The s^{-1} coefficient.**
  - It is the first variation of the flat-cone area term, for every smooth g.
  - The normal components of g drop out exactly. This follows from the cone identity ∫D_μμ d²u = −∂_s ∫R d²u = 0
    (q_n = 0).
  - The weight, E and the connection enter only at order s^0, or not at all.
  - It holds for all three readings of item 257's ρ_D. The doubled metric is continuous at ∂D, so the kinked doubled
    data give the same δA_G.
- **The s^{-1/2} coefficient C_1'.**
  - It vanishes for data smooth across Π: the transition-matrix reading R3 for any smooth data, and R1/R2 for
    P-invariant data.
  - The reason is parity under the rotation by π about ∂D, together with tangential reflection and translation
    invariance of the frozen model with its K-terms.
  - For kinked doubled data it is item 259's functional.
- **Beyond first order.** Take ρ constant, so that √G = ρ² is constant and E = 0. The scalar and ghost operators are
  then the Laplacian of G. For smooth G of any amplitude, the expansion exists (Mazzeo-Vertman, as in item 259), with
  C_0 = (1/12)(1/n − n) A_G/4π, G_0 = 0 and C_1 = 0.

**Consequence.**
- With constant proper-time limits, δS_D|_{Λ_UV²} = δA_G(∂D) Σ w_s tr I_s Λ_s²/48π. This holds for every reading and
  every smooth bounded D.
- At first order about the constant block, item 257's local expansion (H_loc) is therefore derived through s^{-1/2}.
- Item 256's small-ball fixed-volume equivalence at order Λ_UV² (stationarity ⇔ the linearised tree-level equation,
  on δρ = 0) now rests, of item 257's two hypotheses, only on the proper-time limits (H_Λ). It still also rests on the
  identifications ass:dictionary, ass:emergent-op and ass:lorentzian, and the E/F gates remain.

**Tier.** The tier is the same as item 259's.
- The first-variation formula is exact.
- The s^{-1} moments are exact and machine-checked.
- The values of the s^{-1} and s^{-1/2} coefficients come from localisation plus the frozen-model parametrix at zeroth
  and first order, now applied to the densities paired with smooth coefficients.
- No bound is given here on the remainder of that parametrix.
- For the constant-ρ scalar and ghost operators, existence and the O(|ln s|) remainder are imported from MV, at
  statement level.

**Numerical support.** A new 4D check uses the cover of R⁴ branched along a 2-sphere, with nonconstant metric and
weight.
- The leading term carries the perturbed area.
- There is no s^{-1/2} term for smooth data, with or without P-symmetry.
- Kinks in the weight, F or g_νν give the item-259 s^{-1/2} term, with the right sign, linear in the kink strength.
  The weight kink is 9% low at NR32; the F and g_νν kinks are within 7% after extrapolation in the mesh size.
- A kink in g_tt gives none, as predicted.

**Not claimed.** Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. Nothing is closed. No label change.

## Target and status

- **Problem.** Problem B, replica Ward identity (appH `sec:status-B`, L2199). Ledger label, verbatim (L2203-2205):
  "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established,
  but the stationarity condition for the tensor block is not derived."
- **Original target (Missing step, L2225-2234).** Derive δS_D = 0 for the allowed fixed-volume variations from the
  microscopic dynamics. Establish the area contribution and its relation to the emergent metric without presupposing
  that metric or the fluctuation split.
- **Chapter 17.**
  - Critical-path sequence item 5 (ch17 L664-665): "Problem~B: derive the fixed-volume tensor-block stationarity from
    the microscopic action, not only for conformal variations."
  - Completion criterion item 2 (ch17 L707-710): ass:EE is no longer an assumption, the fixed-volume variations
    include the non-conformal tensor block, and ass:dictionary is not invoked.
  - Problem A gates the DERIVED label of any chain that invokes ass:dictionary (ch17 L671-676).
- **Critical-path set, re-derived.** ch17 L650-676 and L695-712, with the ledger labels: A, B, C, D1, E, F,
  G-derived, N. No discrepancy between ch17 and the ledger.
- **Frontier target.** `B.stationarity-hloc-first-order-perturbed-data`, rank 10. It was minted from review-259-r2
  ("The next positive target is H_loc for smooth data perturbed at first order") and ledger ## 259 follow-up leads.
- **Dependencies.**
  - Item 257's H_loc (L2831-2846) and H_Λ (L2875-2899).
  - Item 256's small-ball equivalence (L2774-2781), premised on the Λ_UV² area term.
  - Item 259's constant-block derivation (L3015-3125) and the MV import.
  - The coefficient value is F-gated: L2801 "depends on Problem~F", and L3520-3525 in the current numbering, per the
    frontier src.
  - The diamond reading uses ass:emergent-op and ass:lorentzian (E).
- **Classification.**
  - The H_loc first-order sub-lemma is DERIVED within the class, at the same tier as item 259.
  - Everything bearing on B is PROGRAMME CONDITIONAL.
- **Overlap check (required by the frontier caveat).** `B.stationarity-nonconstant-theta-ww-dagger-phi-j` (frontier
  L5011ff) concerns a different object:
  - the zeroth-order nonconstant tree-level background;
  - the covariant Ricci identity about it (H3 of review-256);
  - ww† = Φ(J);
  - the Jordan cut on the rank-4 Weyl pair.

  This package works at first order about the constant block. Its only overlap is the heat-trace-locality layer: the
  constant-ρ scalar/ghost statement at any amplitude of G is the H_loc input that edge would consume for the scalar
  Laplacian on a nonconstant G. That input transfers to the edge. Nothing else does: the Ricci identity, the Jordan cut
  and the connection sector at finite amplitude are untouched. I record this as a partial overlap at the input layer
  only, not merged (see Decisions).

## Source reading

**Mode: digest plus targeted reads. This is not a full scan.**

**Pins.**
- `make_digest.py --check` printed DIGEST CURRENT (the tree is dirty with accepted items 252-259, read from the working
  tree).
- Live appH `dbfa6d127e668d5bc656860e80401b7c79dd1d72` (1,470,640 B) and bib
  `184f5bf78fc2629cce5652ed874ceb6d59ee7423` (43,674 B). Both equal the dispatch pins and the generator's PRE asserts.

**Read in full:**
- appH L2196-2320: the B entry, the missing step and the stationarity criterion.
- appH L2705-3125: items 256, 257, 258 and 259.
- appH L4040-4075: the paragraph "Order Λ²: locality of the coupling on the replica cover", including the re-tiered
  L4059 sentence and the constant-E display.
- appH L4237-4250: the reflection-breaking paragraph with the jump-locality assumption.
- ch17 L650-712.
- Ledger ## 256-259.
- proposals/259: review-r1.md, review-r2.md and proposal-r2.md.
- proposals/257: review-r2.md.
- Frontier entries `recommended_next_target_post259` and the overlap edge.
- MILESTONE.md triggers.

**Label index.** I ran `python scripts/label_index.py` for ass:EE (defined ch06 L71), ass:emergent-op (ch08 L288) and
ass:lorentzian (ch04 L328). The payload uses them exactly as items 256-259 do.

**Literature.** MV arXiv:1103.0448 via ar5iv, read at statement level this round (see Research §6).

**Unreadable files:** none.

**3(c):** not triggered.
- The payload is one added conditional paragraph.
- No definition, assumption, scope or status passage is edited.
- No existing sentence is re-tiered. The L4059 sentence stays true as written: it states the constant-block
  derivation, which still holds.

## Research and reasoning

### 1. What is missing, exactly

Item 257 assumed H_loc:
- an expansion of each sector's relative heat trace in powers of s^{1/2} from s^{-1};
- with coefficients that are local integrals over ∂D.

Item 256's small-ball equivalence varies the Λ_UV² term at first order about the constant block, on δρ = 0. Item 259
derived H_loc only at ε = 0. What item 256 consumes is the first-order change of the s^{-1} coefficient, plus the
absence or value of an s^{-1/2} term at first order. This package supplies exactly that object.

### 2. Exact first-variation formula (established)

**Fixed Hilbert space.** Use item 257's conjugation, which is exact on every cover. Each sector is −∇²_{G,A} + E on
L²(√G dx). Its quadratic form is Q_ε[φ] = ∫√G (G^{ij}⟨∇_iφ,∇_jφ⟩ + ⟨φ,Eφ⟩), with norm N_ε[φ] = ∫√G|φ|².

**Eigenvalue variation.** On a torus base, where everything is trace class, the variation is
δλ_k = δQ[φ_k] − λ_k δN[φ_k]. Summing e^{-sλ_k}δλ_k and using
- Σ e^{-sλ}∂_iφ ∂_jφ = ∂_i∂'_j k,
- Σ λ e^{-sλ}|φ|² = −∂_s k,

gives

    dT_n/dε = −s ∫_{M_n} ( tr I [ (h^{ij} + w Ḡ^{ij}) D_ij + w ∂_s R ] + tr E · R ) dV_Ḡ,

with h^{ij} = δG^{ij} = −g^{ij} and w = δ ln√G = ½ Ḡ^{ij} g_ij.

**Relative quantities.** k_n is the scalar heat kernel of the Laplacian of Ḡ on M_n. R = (k_n − k_1) on the diagonal,
and D_ij = ∂_i∂'_j(k_n − k_1) at coincident points, with k_1 pulled back. The relative form arises because the same
formula holds on the base and is subtracted n times.

**Why the formula holds.**
- For any bounded measurable (in particular Lipschitz) change of the coefficients, the perturbation is form-bounded
  relative to Q_0. The family is therefore holomorphic of type (B), and the trace formula follows.
- The gatekeeper's independent quadratic-form method in review-259-r1 uses the same formula:
  δT = −s∫[(−h + wδ)∂∂'K + w∂_sK].

**Connection.** The constant-block operator is □ ⊗ 1, so the first-order connection term contributes
tr(A_i)(∂_i k − ∂'_i k)|_diag. This is zero twice over: tr A = 0, and k is symmetric. The connection therefore drops
out at first order, exactly.

**Weight.** By item 257's conjugation the weight enters only through E = ½∇²σ + ¼|dσ|². At first order
E = ½∇²δσ.

### 3. Order s^{-1}: frozen moments (established, machine-checked)

**Frozen model.** At y ∈ ∂D the frozen model is cone_n × T_yΣ. Its relative kernel is
k = r_c(s;u,u′)(4πs)^{-1}e^{-|y−y′|²/4s}, where r_c is the relative kernel of the 2D cone. Per unit tangential area:
- ∫R d²u = m_0/(4πs), with m_0 = (1/12)(1/n − n);
- ∫D_ab d²u = 𝔥_ab m_0/(8πs²), since ∂_a∂'_b of the tangential Gaussian at coincidence is 𝔥_ab/(2s);
- D_μa = 0, because the product structure gives a factor ∂'_a of the tangential Gaussian at coincidence;
- ∫D_μν d²u = ½δ_μν ∫D_λλ d²u, by rotation invariance of the cone.

**The cone identity.** ∫D_λλ d²u = Σ e^{-sλ}∫|∇φ|² (relative) = Σ λ e^{-sλ} (relative) = −∂_s ∫ r_c d²u = −∂_s m_0 = 0.

**Numerical check (`verify_260_moments.py`).** Bessel mode sums over the cone of angle 2πn, at n = 2, 3, 1.5, 0.55, 5
and s = 1, 0.37:
- ∫r_c = m_0 to 6e-14;
- s∫D_μμ = 0 to 2e-13 (largest |value| 1.95e-13);
- the polar pieces are separately nonzero: s∫D_rr = m_0/2 = −s∫D_χχ (for example −0.062500 / +0.062500 at n = 2).
  So the zero is a cancellation, and CTRL-M fires.

**Contraction.** With h^{ab}𝔥_ab = −tr_∥g and Ḡ^{ab}𝔥_ab = 2:

    −s [ (−tr_∥g + 2w) m_0/(8πs²) − w m_0/(4πs²) + (normal block)·0 ] = m_0 tr_∥g/(8πs) = m_0 δA_G/(4πs) per area.

The sympy bookkeeping in the same script confirms three things:
- the normal and mixed blocks of g have zero coefficient;
- the E term is −m_0 tr E/(4π) at s^0. This is the constant-E display at L4059ff, with the same sign;
- CTRL-Q fires: injecting q ≠ 0 spoils the area coefficient (residual −tr_∥g/(56πs) at q = 1/7).

**Consistency.** A constant g is a linear change of coordinates. The frozen answer is exact there, m_0 A_{Ḡ+εg}/(4πs),
and its ε-derivative is the same number.

**Kinked doubled data.** In coordinates normal to Π the doubled metric is continuous: it is the double of each half, as
in item 257's remark L2840-2842. Its value at ∂D is G restricted to Σ. So the s^{-1} coefficient is δA_G for R1/R2 as
well.

### 4. Order s^{-1/2}: parity (derived at the first-order parametrix level)

**Coefficient functions.** Write the coefficient functions h, w in Fermi coordinates (y, u) of item 259 at ∂D and
Taylor-expand in u only; the y-integral is exact. Up to dimension one there are two pairings.

- **(a) Taylor-linear term against the frozen densities.** This is u^λ ∂_λ c(y) paired with the frozen densities. The
  rotation by π about ∂D (u → −u) is an isometry of cone_n × plane for every n. It leaves R, D_ab and D_μν invariant,
  since D_μν carries two normal indices. Odd first moments therefore vanish.
- **(b) Values at u = 0 against the K-linear part.** This is c(y) paired with the K-linear part of the densities.
  - *Odd part.* The K-terms of the operator, −tr K ∂_{u²} and 2u²K^{ab}∂_a∂_b, and the measure factor 1 − u² tr K
    (item 259) are odd under u → −u. The first-order Duhamel correction of the densities is therefore odd: for R, D_ab
    and D_μν its normal integral vanishes.
  - *Mixed components.* D_μa^{(K)} is even under u → −u. But the K-model has coefficients depending on u only, and it
    is invariant under y → −y. Translation invariance along T_yΣ then forces D_μa^{(K)}(u) = −D_μa^{(K)}(u) = 0.
- **(c) Kinks.** For R1/R2 doubled data with a P-odd part, the coefficient carries |u¹|k. That is even, so (a) fails.
  The term is item 259's s^{-1/2} functional (L3082ff), already integrated. Item 259's (a′) records that R3 and the mean
  carry none at first order.

Data smooth across Π therefore have C_1' = 0. There is no s^{-1}ln s term at first order either: the frozen pairings
give pure powers.

**Gauge-type caveat.** In the chart, doubled data with g_{1a}|_Π ≠ 0 have chart components that jump, because those
components flip sign (item 257's remark). In Gaussian normal coordinates of Π for each side, the doubled metric is
continuous. This coordinate change is bi-Lipschitz, fixes Π pointwise and preserves the cover structure, so the trace
is unchanged. That is why the payload states the setting "in coordinates normal to Π". Independently, the frozen
D_μa = 0 and D_μa^{(K)} = 0, so the g_{1a} jump would not contribute through s^{-1/2} in any case.

**What is not proved.** This is a uniform remainder bound for the second-order parametrix applied to the densities:
∫|D − D_frozen − D^{(K)}| d²u ≲ s^{-2}·s|ln s|. It is the same analytic input as item 259's "uniform remainder", which
there came from MV existence for the trace.

### 5. Beyond first order: constant ρ, scalar and ghost (imported existence, same tier as item 259)

**Setting.** √G = ρ² (item 257, L2818). So ρ constant implies σ = −ln ρ constant and E = 0. The scalar operator O_s is
then unitarily the Laplacian of G, and the ghost is −O_s. The first-order δρ = 0 directions of item 256 are tangent to
this class.

**MV hypotheses for a smooth G.** Branch the torus along ∂D, with a smooth metric equal to G near D̄.
- Fermi coordinates of G at Σ give g = dr² + r²dχ² + h_Σ(y) + (terms of g₀-norm O(r)): the two extrinsic curvatures
  r·K dy dy, and the normal-connection cross term r²A_a dχ dy^a, whose g₀-norm is O(r).
- The normal bundle of Σ = ∂D ⊂ Π is trivial, framed by the G-normal of Σ in Π and the G-normal of Π. The fibre is a
  circle of fixed length 2πn, so the indicial roots are constant.
- This is an asymptotically admissible edge metric: g = g₀ + h with g₀ admissible (rigid product edge form) and
  |h|_{g₀} → 0 at the edge. That is MV's definition, read this round at statement level on ar5iv.
- MV Thm 1.3 (stated as Thm 4.2 in the body) then gives Tr ∼ Σ A_ℓ t^{ℓ−2} + Σ C_ℓ t^{(ℓ−2)/2} + Σ_{ℓ even} G_ℓ
  t^{(ℓ−2)/2} log t, for the Friedrichs extension in degree 0 with m = 4, b = 2.
- The interior terms cancel in T_n. The cover is locally isometric to the base, and interior coefficients are local.

**Values.**
- *C_0.* By localisation and the frozen model: C_0 = m_0 A_G/4π.
- *G_0 = 0.* G_0 is ∫_Σ of a dimension-zero local datum. That datum is a universal constant, the same at every y up to a
  linear map, and it equals its constant-block value, 0 (item 259).
- *C_1 = 0.* In Fermi coordinates the first-order data are the two extrinsic curvatures, odd under u → −u, and the
  normal connection A_a, odd under y → −y; ∂h(y) is removed by normal coordinates on Σ. Each is linear, and the
  zeroth-order model is symmetric under both maps.

**Remainder.** With existence imported, the remainder is O(|ln s|), as in item 259.

### 6. Literature checked

**Mazzeo and Vertman**, "Analytic Torsion on Manifolds with Edges", Adv. Math. 231 (2012) 1000-1040,
arXiv:1103.0448. The key is already in bib (item 259), and the gatekeeper verified it at statement level in
review-259-r1.
- *Read this round (ar5iv, first 100,000 characters).*
  - The definitions of rigid, admissible and asymptotically admissible ("g = g₀ + h, … |h|_{g₀} → 0 at B").
  - Thm 1.3: the heat trace expansion for the Friedrichs extension of the Hodge Laplacian on a compact simple edge space,
    with log index set {ℓ : ℓ + m − b even}.
  - The constancy-of-indicial-roots standing assumption.
  - The odd-dimension requirement belongs to the torsion statements, not to the heat expansion.
- *Not independently verified:* the body proof of Thm 4.2 and §3. I use only existence, exponents and remainder,
  not locality of the coefficients (review-259-r1 F5).

**No new citation.**

### 7. Numerical support (`fem_sphere_260.py`, `fem_summary_260.py`)

**Setup.**
- *Geometry.* Base R⁴ with Π = {t = 0}, D the ball ρ < R = 1 of Π, and Σ = S²(1).
- *SO(3)-symmetric data on the (u, t) half-plane.* The metric is B dρ² + 2C dρdt + A dt² + Fρ²dΩ², with weight w.
- *Reduction.* Spherical-harmonic modes l ≤ 44 with multiplicity 2l + 1, solved by P1 FEM on the n = 2 cover of a disc
  of radius 0.8 about the branch point.
- *Observable.* D(s) = (T − REF)/(REF√s), where REF uses the same-mesh flat cone and the perturbed F(Σ). I use
  ΔD = D_case − D_base on the same mesh. A term in s^{-1/2} makes ΔD tend to a constant; otherwise ΔD ∝ √s.
- *Prediction for kinks.* Item 259's functional gives ΔD → X/(π m_0), with
  X = −m_{-1}κ_σ + (2m_1 − m_{-1}) tr k_∥ − 2m_1 k_νν.

**Results.**

| Case | Data | Result | Verdict |
|---|---|---|---|
| smooth | A, B, C, F, w all nonconstant in (u, t), no symmetry; F(Σ) = 1.2 (area +20%) | ΔD/√s = [0.1629 0.1638 0.1642 0.164 0.1632] (constant: no s^{-1/2}) | PASS |
| smooth NR44 | same data, NR = 44, NTH = 56 | ΔD/√s = [0.1648 0.1655 0.1656 0.1651 0.1641] (constant, mesh-stable) | PASS |
| smooth: area | T_smooth/(F_Σ T_base) | [1.0011 1.0017 1.0023 1.0033 1.0044] (leading coefficient carries the perturbed area) | PASS |
| smooth: wrong-area tooth | REF with F = 1 | D = [1.974 1.599 1.374 1.105 0.941] | FIRES |
| smoothodd | F = w = 1 + 0.3t (P-odd, smooth; the R3 class) | ΔD/√s = [−0.0158 −0.016 −0.0161 −0.0161 −0.016] | PASS |
| kinka | A = 1 + 0.5\|t\| (normal-normal kink; predicted 0) | ΔD = [0.0013 0.0007 0.0004 0.0002 0.0001] | PASS (non-trivial zero) |
| kinkw | w = 1 + 0.3\|t\|, prediction −0.2155 | NR32 ΔD = [−0.1962 −0.1979 −0.1984 −0.1981 −0.1972]; amplitude 0.4 ratio 0.406-0.412 | tooth, PASS |
| kinkf | F = 1 + 0.5\|t\|, prediction −0.1197 | NR32 [−0.0833 −0.0902 −0.0938 −0.0976 −0.0995]; NR44 [−0.0944 −0.0985 −0.1006 −0.1027 −0.1037]; h-extrapolation at s = 0.02: −0.1187 | tooth, PASS |
| kinkb | g_ρρ = 1 + 0.5\|t\|, prediction −0.1197 | NR32 [−0.0964 −0.0983 −0.0989 −0.0988 −0.0979]; NR44 [−0.1014 −0.1023 −0.1024 −0.1015 −0.1002]; extrapolation −0.1115 | tooth, PASS |

The base case (curved, unperturbed) has D/√s = [−0.3253 −0.3371 −0.3434 −0.3501 −0.3536]. This is the 4D analogue of
item 259's circle: relative O(s), with no s^{-1/2}.

**Notes on the runs.**
- The smooth case is at finite amplitude. It supports the constant-ρ statement of §5 and, beyond it, nonconstant
  weight.
- The kink teeth also confirm, for the first time on a curved Σ in 4D, the item-259 coefficients, within the FEM
  lattice error. That error is about h/√s, as seen in C_flat/c(n) = 1.154 at s = 0.01. It is reduced by refinement.

### 8. Fork analysis (directive 2026-10-15 / 2026-11-20)

This is a positive result, so no no-go is reported. **What it leaves open, ranked derivation-first:**
1. **H_Λ, the proper-time limits from the matrix algebra.** This is now the only in-class hypothesis left under the
   Λ_UV² small-ball statement. It is F/N-gated for the value, but the existing edges
   `B.relational-wedge-jordan-cut-matrix-basis-regulator` (rank 10) and
   `B.stationarity-proper-time-limits-from-matrix-cell-count` carry it. Transferable finding: the Λ_UV² coefficient is
   exactly δA_G, with no weight or E dependence, so any ρ-only regulator leaves the small-ball equivalence intact at
   first order (cf. item 257's bounded no-go for Θ-magnitude limits).
2. **h1, state selection: R3 or the mean versus R1/R2.** Now sharpened. At Λ_UV² all three readings agree at first order
   (this package). The readings differ only at order Λ_UV, through item 259's kink term. Positive-aimed:
   `B.stationarity-transition-matrix-reading-selection`.
3. **The remainder bound for the density parametrix.** An analytic upgrade of the tier, not a new direction. It could
   be imported if a paper treats ∫f·(heat-kernel density) on edge spaces with smooth f (MV's polyhomogeneity of the
   heat kernel would suffice). Not verified here.
4. **The connection sector beyond first order, and nonconstant ρ beyond first order.** A Feynman-Kac bound handles
   bounded E (sketch only, not in payload).
5. **Second order, Dirac fields, Moyal corrections.** These change coefficients only. They are recorded, not proposed.

## Claim classification

| # | Claim | Class |
|---|---|---|
| 1 | First-variation formula dT/dε = −s∫(tr I[(h+wḠ)D + w∂_sR] + trE R); the connection drops at first order | established (exact; type-(B) holomorphic family; gatekeeper's 259 method) |
| 2 | Frozen moments ∫R, ∫D_ab, D_μa = 0; q_n = 0 (∫D_μμ = −∂_s∫R = 0) | established (identity; Bessel numerics to 2e-13 at five n, two s) |
| 3 | The s^{-1} coefficient of the first variation is m_0 tr I δA_G/4π; normal components of g, the weight and E do not enter it; same for all readings | derived (frozen model, exact contraction), given localisation as in item 259 |
| 4 | No s^{-1/2} at first order for data smooth across Π; the kink term for doubled R1/R2 data | derived at the first-order parametrix level (parity), same tier as item 259's C_1 = 0; remainder bound not proved |
| 5 | Constant ρ, smooth G of any amplitude: the expansion exists with O(\|ln s\|) remainder (scalar, ghost) | input: MV Thm 1.3/4.2, hypotheses checked at statement level |
| 6 | Same setting: C_0 = m_0 A_G/4π, G_0 = 0, C_1 = 0 | derived (frozen model, universality, parity), as item 259 |
| 7 | δS_D\|_{Λ²} = δA_G Σ w tr I Λ²/48π for every reading, first order | conditional (constant proper-time limits; replica continuation) |
| 8 | Item 257's H_loc holds at first order through s^{-1/2}; of item 256's small-ball equivalence hypotheses only H_Λ remains | conditional (as 7; plus ass:dictionary, ass:emergent-op, ass:lorentzian for the reading) |
| 9 | 4D FEM results | numerical support, not proof |
| 10 | Identification with the ass:EE entropy; tensor-block stationarity; coefficient value | unresolved (E/F-gated; not claimed) |

## Proposed changes

### E1: `chapters/appH-microscopic-proofs.tex`, new paragraph (insert; nothing replaced)

- **Anchor.** Insert immediately before the unique line
  `\paragraph{The interface-deformed cone operator (model classification; not closure).}` (PRE L3126, count 1). It then
  sits directly after item 259's paragraph (PRE L3015, "The relative heat trace at the constant block for a closed
  entangling surface…").
- **Byte source.** `payload_src_r1.tex` (LF) converted to CRLF as `payload_r1_crlf.tex`: sha1
  698686f821c9ecfabb920515227150a5e7c31581, 7,902 B, 90 CRLF, 0 bare LF, ASCII. The file is authoritative; the block
  below is its content.
- **Other files.** No other passage is edited, and there is no bib change. The only citation is the existing
  `MazzeoVertman2012`.

```latex
\paragraph{The relative heat trace for data perturbed at first order about the constant block (derivation within the class; not closure).}
The paragraph on small balls in a reflection plane varies the \(\LUV^2\) term at first order about the constant block,
and the paragraph on locality of the \(\LUV^2\) term for bounded regions of the slice supplies that term from a local
expansion which the preceding paragraph derives at the constant block only. Keep the setting of the preceding
paragraph and perturb the data at first order in \(\varepsilon\): \(G=\bar G+\varepsilon g\), the weight \(\rho\), the
fibre connection and the endomorphism, smooth near \(\bar D\). After the conjugation of the paragraph on locality of
the \(\LUV^2\) term each sector acts as \(-\nabla_G^2+E\) with a traceless fibre connection on an internal fibre glued
without rotation, and \(E\) and the connection are of first order. The cover \(M_n\) carries the data of the reading
of \(\rho_D\) in that paragraph: for the transition matrix of \(\Psi_-\) and \(\Psi_+\) the data themselves, smooth
across \(\Pi\); for the readings with the doubled data of one half-space the doubled data, which in coordinates normal
to \(\Pi\) are continuous, smooth across \(\Pi\) when the data are invariant under \(P\) at first order, and otherwise
kinked as in the preceding paragraph.

\emph{First-order trace.} Let \(k_n\) be the heat kernel of the Laplacian of \(\bar G\) on \(M_n\), \(R=k_n-k_1\) on
the diagonal and \(D_{ij}=\partial_i\partial'_j(k_n-k_1)\) at coincident points, with \(k_1\) pulled back. With
\(h^{ij}=-\bar G^{ik}\bar G^{jl}g_{kl}\) the change of \(G^{ij}\) and \(w=\tfrac12\bar G^{ij}g_{ij}\) that of
\(\ln\sqrt G\), the first variation of the quadratic form and of the norm gives, for each sector,
\[
  \frac{\mathrm dT_n}{\mathrm d\varepsilon}
  =-s\int_{M_n}\Bigl(\operatorname{tr}\mathbb I\,\bigl((h^{ij}+w\bar G^{ij})D_{ij}+w\,\partial_sR\bigr)
  +\operatorname{tr}E\,R\Bigr)\,\mathrm dV_{\bar G}
\]
(exact, for Lipschitz coefficients as well). The connection does not enter, since the operator at the constant block
is a multiple of the identity on the fibre and the connection is traceless.

\emph{Order \(s^{-1}\).} In the coordinates \((y,u)\) of the preceding paragraph, with \(a,b\) along \(\partial D\)
and \(\mu,\nu\) normal to it, the frozen model at \(y\) gives, per unit area,
\[
  \int R\,\mathrm d^2u=\frac{m_0}{4\pi s},\qquad
  \int D_{ab}\,\mathrm d^2u=\frac{m_0\,\mathfrak h_{ab}}{8\pi s^2},\qquad
  \int D_{\mu\nu}\,\mathrm d^2u=0,\qquad D_{\mu a}=0,
\]
with \(m_0=\tfrac1{12}(\tfrac1n-n)\). The third holds because the cone is invariant under rotations and
\(\int D_{\mu\mu}\,\mathrm d^2u=-\partial_s\int R\,\mathrm d^2u=0\), the sum of
\(e^{-s\lambda}\lvert\nabla\phi\rvert^2\) over the eigenfunctions of the cone being that of
\(\lambda e^{-s\lambda}\lvert\phi\rvert^2\). The normal components of \(g\) therefore drop out, and the coefficient of
\(s^{-1}\) is \(\operatorname{tr}\mathbb I\,m_0\,\delta A_G(\partial D)/4\pi\), with
\(\delta A_G(\partial D)=\tfrac12\int_{\partial D}\mathfrak h^{ab}g_{ab}\,\mathrm dA\) the first-order change of the
area. The weight and \(E\) enter at order \(s^0\), \(E\) through the term recorded for a constant endomorphism in the
paragraph on locality of the coupling on the replica cover. Since the doubled metric is continuous at \(\partial D\),
this holds for every reading.

\emph{Order \(s^{-1/2}\).} Its coefficient pairs the terms linear in \(u\) of the coefficients with the frozen
densities, and the values of the coefficients at \(u=0\) with the part of the densities linear in \(K\). The rotation
by \(\pi\) about \(\partial D\), an isometry of the frozen model for every \(n\), maps \(u\) to \(-u\); the frozen
densities are invariant under it and the terms in \(K\) of the operator are odd, so both pairings vanish, except for
\(D_{\mu a}\), whose part linear in \(K\) is zero since the frozen model with the terms in \(K\) is invariant under
the translations along \(\partial D\) and under \(y\mapsto-y\). For data smooth across \(\Pi\) there is therefore no
term in \(s^{-1/2}\),
\[
  \frac{\mathrm dT_n}{\mathrm d\varepsilon}
  =\operatorname{tr}\mathbb I\,\frac1{12}\Bigl(\frac1n-n\Bigr)\frac{\delta A_G(\partial D)}{4\pi s}+\dotsb ,
\]
the remaining terms coming from data of dimension at least two. For kinked doubled data the term in
\(\lvert u^1\rvert\) does not vanish, and the term in \(s^{-1/2}\) is that of the preceding paragraph. Where \(\rho\)
is constant, so that \(\sqrt G=\rho^2\) is constant as well, \(E=0\) and the scalar and ghost operators are the
Laplacian of \(G\). For such smooth \(G\), of any amplitude, the torus branched along \(\partial D\) with a smooth
metric equal to \(G\) near \(\bar D\) is again a compact space with a simple edge and an asymptotically admissible
edge metric, so the expansion of the preceding paragraph exists by~\cite{MazzeoVertman2012}, and the frozen model and
the rotation by \(\pi\), the terms of dimension one in coordinates adapted to \(\partial D\) being odd under
\(u\mapsto-u\) or under \(y\mapsto-y\), give \(C_0=\tfrac1{12}(\tfrac1n-n)A_G(\partial D)/4\pi\), \(G_0=0\) and
\(C_1=0\).

A finite-element evaluation on the cover of \(\mathbb R^4\) branched along a sphere in \(\Pi\), reduced by its
rotation symmetry, with a metric and a weight that vary in both normal directions without any symmetry and change its
area, gives a leading term with the changed area and a deviation from it of relative order \(s\), with no term in
\(s^{-1/2}\), also for data odd under \(P\). A kink in the weight, in the metric of the sphere or in the metric along
\(\nu\) gives a term in \(s^{-1/2}\) with the sign and, within the lattice error, the size of the preceding paragraph,
and a kink in the metric along the normal of \(\Pi\) gives none. With constant proper-time limits the first-order
change of the \(\LUV^2\) term of the replica entropy is therefore, for every reading and every smooth bounded \(D\),
\[
  \delta S_D\big|_{\LUV^2}=\frac{\delta A_G(\partial D)}{48\pi}\sum_sw_s\operatorname{tr}\mathbb I_s\,\Lambda_{\mathrm{UV},s}^2 .
\]
At first order about the constant block the local expansion assumed in the paragraph on locality of the \(\LUV^2\)
term is derived through the order \(s^{-1/2}\), and of the two hypotheses under which that paragraph gives the
fixed-volume stationarity of the \(\LUV^2\) term on small balls, only the proper-time limits remain.

These statements are for the setting of the preceding paragraph at first order about the constant block and, for the
scalar and ghost operators, for smooth \(G\) with constant \(\rho\), with the values of the coefficients obtained, as
there, from the localisation of the trace at \(\partial D\) and the parametrix about the frozen model at zeroth and
first order, here applied to the densities paired with the coefficients; a bound on the remainder of that parametrix
is not given here, and the existence of the expansion beyond first order is taken from~\cite{MazzeoVertman2012} for
those operators only. They do not compute the terms of order \(s^0\), the connection sector beyond first order, Dirac
fields or Moyal corrections, and they do not derive the proper-time limits or the value of the coefficient, which
depends on Problem~F. The region is a region of the joint spectrum of the \(J_\mu\) of the paragraph on the Jordan
cut; its identification with a diamond of Assumption~\ref{ass:EE} uses Assumption~\ref{ass:emergent-op}, and the
reading of \(\Pi\) as a time slice uses Assumption~\ref{ass:lorentzian}. They do not identify this replica entropy
with the entropy of Assumption~\ref{ass:EE} and do not establish fixed-volume stationarity of the tensor block.
Problem~B remains open and PROGRAMME CONDITIONAL.
```

**Stale passages elsewhere.** None is false. Each of the following is scoped to its own class and stays true:
- L2905 "They do not prove the local expansion" (item 257);
- L3122-3123 "nonconstant backgrounds … not computed" (item 259);
- L4059 "derived at the constant block through the order s^{-1/2}".

Optionally, a later bookkeeping edit could add "and at first order about it" to L4059. I do not propose it: doing so
would re-tier an existing sentence and trigger 3(c), for little gain.

## Verification scripts

All are in `proposals/260-b-hloc-perturbed-data/`.

| Command | Checks | Expected invariant output |
|---|---|---|
| `python verify_260_moments.py` (folder) | ∫r_c = m_0; q_n = s∫D_μμ = 0; polar pieces ±m_0/2; sympy s^{-1} bookkeeping; E term; CTRL-M, CTRL-Q | `ALL PASS`; \|q\| ≤ 2e-13; `CTRL-Q FIRED`; 10× `CTRL-M FIRED` |
| `python verify_260_moments.py --nlist 7,1.2 --slist 2.5` | off-default n, s (saved as `verify_260_moments_offdefault.out`) | `ALL PASS`; \|q\| ≤ 4.05e-13 |
| `python fem_sphere_260.py --case {base,smooth,smoothodd,kinka,kinkw,kinkf,kinkb}` (+ `--amp 0.4`, + `--nr 44 --nth 56` for base, kinkf, kinkb, smooth) | 4D cover heat traces, about 37 s per case at NR32 and about 230 s at NR44 | lines as in the `fem_sphere_260_*.out` files |
| `python fem_summary_260.py` | verdict criteria of §7 | `ALL PASS` |
| `python check_quoted_260.py` | 32 quoted tokens found verbatim in the saved outputs; 4 kink predictions from closed forms; CTRL1-3 | `QUOTE-CHECK ALL OK` (36 OK, CTRL1/2 FIRED, CTRL3 no payload decimals) |
| `python proposals/260-b-hloc-perturbed-data/gen_payload_260.py` (repo root) | PRE pins; anchor unique; kit guards; extra guards with 9 injected positive controls (backslash survival, decimals, NEED, FORBID, env, display balance, doubled backslash, status count, label text); POST by slicing | `payload guards: CLEAN`; every kit `CTRL-FIRED`; 9 `XCTRL-FIRED`; `POST recomputed independently by slicing: equal`; counts 17/11/11/11 |
| `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/260-b-hloc-perturbed-data/appH-spliced-r1.tex` | compile certificate | `CERT PASS` |

**Generator output (`gen_output_r1.txt`):**
- `PRE sha1 dbfa6d127e668d5bc656860e80401b7c79dd1d72 1470640 B`;
- the anchor is unique at PRE L3126, preceded by the item-259 paragraph at PRE L3015;
- `INS sha1 698686f821c9ecfabb920515227150a5e7c31581 7902 B CRLF=90`;
- `POST sha1 39470856f5f03f48e7b662c14c43e3024a45956b 1478542 B`, which is 1,470,640 + 7,902;
- the payload sits at POST L3126-3215, and the anchor at POST L3216.

**Certificate (`cert_260_r1_output.txt`):**
- input `39470856… (1478542 B)`;
- rc = [0, 0, 0, 0];
- 0 undefined citations or references, 0 multiply defined, bibtex 0 warnings;
- `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`;
- 611 pages;
- the diff-check control FIRED;
- `CERT PASS`.

**Counterexample teeth.**
- CTRL-Q: q ≠ 0 spoils the area coefficient.
- CTRL-M: D_rr alone is nonzero.
- The wrong-area REF fires.
- Kinked data give nonzero ΔD of the predicted sign, linear in amplitude.
- The g_tt kink gives a nontrivial zero.

**Parameter coverage.**
- n ∈ {0.55, 1.5, 2, 3, 5} and two values of s for the moments.
- FEM at n = 2; n = 3 is available via `--n 3`, at about 2.2× cost.
- Two meshes.
- Two amplitudes.

## Decisions Taken

- **D1. Main route: the first-order Duhamel / quadratic-form formula plus frozen moments, with MV only for the
  constant-ρ scalar sector.**
  - *Reasons.* It covers the weight, E, the connection and kinked data, which MV does not cover. It makes the s^{-1}
    coefficient explicit (q_n = 0) rather than inferred. It keeps the tier identical to item 259's.
  - *Rejected.*
    - Differentiating MV expansions in ε: that needs uniformity in ε, which MV does not state.
    - A full weighted edge calculus: too large for this package, and not needed for first order.
- **D2. Include the constant-ρ any-amplitude sentence.**
  - *Reason.* It is the H_loc input that a nonconstant-G analysis consumes (the full-GR direction), and it costs one
    sentence at item 259's tier.
  - *Scope.* It is limited to the scalar and ghost operators with E = 0. The connection sector beyond first order is
    excluded explicitly.
- **D3. Do not re-tier L4059 and do not edit items 257 or 259.** Their sentences are true as scoped. Avoiding 3(c)
  keeps the package small.
- **D4. Overlap with `B.stationarity-nonconstant-theta-ww-dagger-phi-j`: record as partial (input layer), do not
  merge.** The objects differ. Only claims 5 and 6 transfer, as the scalar H_loc input on nonconstant G. The planner
  may annotate that edge's `available_from` with this paragraph once it is integrated.
- **D5. No numbers in the payload.** FEM numbers stay in the proposal and are quote-checked. The payload states only
  the qualitative outcomes.

## Milestone assessment

**Routine (suggested).**
- *What it is.* A derivation-grade input: H_loc at first order, which item 256/257's Λ_UV² small-ball statement
  consumes.
- *Not M1.* B's missing step, fixed-volume tensor-block stationarity derived from the microscopic dynamics with
  ass:EE removed, still needs H_Λ, the identification with ass:EE (E-gated) and the coefficient value (F-gated).
- *Not M2.* There is no new no-go.
- *Not M3.* No integrated sentence is contradicted. Item 259's kink functional is confirmed on a curved Σ in 4D.
- *Not a breakthrough candidate.*

## Status-label recommendation

The critical-path set from Chapter 17 and the ledger is A, B, C, D1, E, F, G-derived, N. Only B is affected, and it
stays **OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL**. No change is recommended.

## Author decision needed

None.

## Remaining open step

- **For H_loc.**
  - A uniform remainder bound for the density parametrix: an analytic upgrade, not a new direction.
  - The s^0 coefficients.
  - The connection sector and nonconstant ρ beyond first order.
  - Nonconstant-Θ backgrounds as such (overlap edge).
- **For Problem B on this route.**
  - H_Λ: proper-time limits supplied by the matrix algebra, with the value F/N-gated.
  - State selection: R3 or the mean versus R1/R2 (h1). It now matters only at order Λ_UV.
  - The identification of the replica entropy with ass:EE (E-gated).
  - Nonconstant Θ for the Jordan cut.
  - Then fixed-volume tensor-block stationarity itself, without ass:dictionary (A).

## Special instructions for the gatekeeper

- **Re-derive:**
  - the first-variation formula, including signs (h^{ij} = −g^{ij}, w = ½ tr g, the w∂_sR term);
  - q_n = 0, both from the eigen-sum identity and from consistency with the exact constant-g answer;
  - the contraction giving m_0 tr_∥g/(8πs);
  - the parity argument, including the D_μa^{(K)} = 0 step.
- **Run off-default values:**
  - `verify_260_moments.py --nlist 7,1.2 --slist 2.5`;
  - one FEM case at `--n 3` or `--R 1.5`.
- **Must not be asserted:**
  - that H_loc is proved beyond first order outside the constant-ρ scalar and ghost class;
  - that the remainder of the density parametrix is bounded;
  - that the replica entropy is the ass:EE entropy;
  - that any reading is selected;
  - that tensor-block stationarity is derived.
- **Check MV.** Confirm the asymptotically-admissible verification for a smooth, nonconstant G: the normal-connection
  cross term has g₀-norm O(r), and the normal bundle is trivial for Σ = ∂D ⊂ Π.
- **Integrator instructions.**
  - Verify PRE appH `dbfa6d127e668d5bc656860e80401b7c79dd1d72` (1,470,640 B).
  - Insert the bytes of `payload_r1_crlf.tex` (sha1 698686f8…, 7,902 B) immediately before the unique anchor line.
  - Verify POST `39470856f5f03f48e7b662c14c43e3024a45956b` (1,478,542 B).
  - Equivalently, copy `appH-spliced-r1.tex` after confirming the PRE.
  - Make no bib change. Run `build_check.py`.
