# Proposal 259-b-hloc-constant-block, round 1

## Result

At the constant block the bosonic Gaussian operators act as the flat Laplacian (Box) on every component. For that
case I derive H_loc through the orders the integrated text uses (s^{-1} and s^{-1/2}). This holds for every smooth
bounded region D of the slice Pi, with Sigma = dD a smooth closed surface that is curved in general. Let T_n(s) be
the relative heat trace of the Friedrichs Laplacian on the n-sheeted cover of R^4 branched along Sigma, minus n
times the base. Then

    T_n(s) = (1/12)(1/n - n) A_G(dD)/(4 pi s) + O(|ln s|),

so there is no s^{-1/2} term and no s^{-1} ln s term. The order-s^0 data are quadratic in the second fundamental
form K. They include the intrinsic curvature of Sigma, and their coefficients are not computed.

The proof has three ingredients.
1. **Imported, and checked to apply to this setting.** Existence and exponents of the expansion come from the
   Mazzeo-Vertman heat-trace theorem for Friedrichs extensions on compact spaces with an incomplete simple edge. It
   is applied to the cover of a flat 4-torus branched along Sigma, which is an asymptotically admissible edge metric.
2. **Derived.** Locality and dilation scaling fix C_0 and give G_0 = 0.
3. **Derived at the level of the first-order parametrix.** C_1 = 0 follows from a parity argument. The terms of the
   Laplacian and of the measure that are linear in K are odd under u -> -u in the normal plane, and that map lifts to
   the rotation by pi of the cone, which is an isometry of the frozen model for every n.

A finite-element computation on the cover of R^3 branched along a circle supports this. The cover is reduced to a
sum over angular modes, and the curvature produces no term at the would-be order, while a kinked weight does.

Through the same frozen-model calculus I also compute something new: the s^{-1/2} (order-LUV) term for kinked
doubled data. This is the case item 257 left open ("a term in s^{-1/2} ... is not excluded, and it is not computed
here"). The computation is first order about the constant block.
- **Data.** In Gaussian normal coordinates the doubled metric is G + 2|u^1| k, and sigma = ln(rho/sqrt G) has
  kink kappa_sigma.
- **Cone moments.** The relative trace gains (s^{-1/2}/4pi^2) ∫_{dD} ( -m_{-1} kappa_sigma + (2m_1 - m_{-1}) tr k_par
  - 2 m_1 k_nunu ) dA_G. The cone moments m_p(n) are given in closed integral form. At n = 2, m_1 = -1/(6 sqrt pi)
  and m_{-1} = -1/(2 sqrt pi).
- **Entropy.** The order-LUV term is S_D|_LUV = -(1/(256 sqrt pi)) Σ_s w_s tr I_s Lambda_s ∫_{dD} (4 kappa_sigma +
  tr k_par + 3 k_nunu) dA_G.
- **Small balls.** For a ball of radius ℓ this is -(sqrt pi/16) ℓ^2 Λ̃ (kappa_sigma + (5/12) tr k)(p) + O(ℓ^4). That
  is lower order in ℓ than item 256's ℓ^4 area change.
- **On the item-256 directions.** On delta rho = 0 we have kappa_sigma = 0 and tr k = -(first-order mean curvature
  of Pi). That curvature does not vanish identically on the polynomial directions (degree at most 3) with
  delta rho = 0 and J_(1) = 0 (exact arithmetic).

So the fixed-volume small-ball stationarity of the replica entropy of item 257's doubled rho_D fails at order
Λℓ^2 on directions with first-order mean curvature of Pi at the centre, even when the linearised tree-level
equation holds. This is a bounded obstruction with an explicit coefficient, and it comes with a ranked list of
relaxations. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Target and status

- **Problem.** Problem B, replica Ward identity (appH `sec:status-B`, L2199). The ledger label, verbatim: "Status:
  OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the
  stationarity condition for the tensor block is not derived."
- **Original target.** The missing step (appH L2225-2234): "Derive from the microscopic dynamics the
  entanglement-stationarity condition delta S_D = 0 for the allowed fixed-volume variations, and establish the area
  contribution and its relation to the emergent metric without presupposing that metric or the fluctuation split of
  Chapter 5."
- **Chapter 17.**
  - In the critical-path sequence (ch17 L652-667), item 5 reads "Problem B: derive the fixed-volume tensor-block
    stationarity from the microscopic action".
  - In the completion criterion (ch17 L695-712), item 2 reads "Problem B is a lemma: Assumption ass:EE is no longer
    an assumption, fixed-volume variations include the non-conformal tensor block, and the derivation does not invoke
    Assumption ass:dictionary".
  - A derivation of B that still invokes ass:dictionary is DERIVED only after A (ch17 L671-674).
- **Current critical-path set.** Re-derived from ch17 L695ff and the ledger: A, B, C, D1, E, F, G-derived, N. No
  discrepancy between ch17 and the ledger on B.
- **Dependencies of this sub-target.**
  - The frontier target is `B.stationarity-hloc-proof-kinked-doubled-data-sminus-half`. It is relaxation 3 of item
    257, and avenue 3 of review-258-r2.
  - H_loc (item 257, appH L2830-2840) is the local-expansion hypothesis. Item 258 (L2960-2970) inherits it for the
    Jordan cut A^J_D.
  - The coefficient is F-gated (appH L3409-3414).
  - The diamond reading uses ass:emergent-op and ass:lorentzian (E).
  - At the constant block, items 258 and 257 need no ass:dictionary for the region, because the Jordan cut is
    dictionary-free.
- **Classification of this package.** DERIVED within the stated class for the H_loc sub-lemma at the constant block.
  This rests on one imported theorem with verified hypotheses and one parametrix step (see Claim classification).
  Everything bearing on Problem B is PROGRAMME CONDITIONAL.

## Source reading

**Mode: digest plus targeted reads. This is not a full scan.**
- `make_digest.py --check` printed DIGEST CURRENT, with `dirty-chapters: yes`. I re-hashed the pins myself: appH is
  d7bb58c25fa587bd7c9a46f5735d19cff76e58ee (1,460,721 B) and the bib is 512f1c1d1c5cf7470142920e3db3db9e0f2f9619
  (43,314 B). Both match the orchestrator's values.

**Read in full:**
- appH L2196-3030: the B ledger and missing step, items 252-258, and the start of the interface-deformed paragraph.
- appH L3399-3420 (F-gate) and L3463-3480 (replica cone coefficient and contact term).
- appH L3948-3952, the FU-1 sentence and its paragraph start.
- appH L4140-4150, the reflection-breaking paragraph with the locality assumption for jumping coefficients.
- ch17 L650-712.
- Ledger blocks ## 257 and ## 258, and review-258-r2.
- reports/sme-scout-20261221-2249.md: T1, T4, §3-§5 and sources.
- proposals/257-b-pa-locality/fem_cone.py and .out (mesh code reused).

**Greps:**
- "column sum": L2581, L2649. Because of this I cite the frozen value to the replica-cone paragraph instead.
- "Friedrichs extension is forced", "Solodukhin2011" (5 sites) and "Dirichlet-to-Neumann".
- MazzeoVertman, Cheeger, Fursaev and Dowker in the bib. Only FursaevMiele1997 and FrolovFursaev1997 are present.

**Labels used** (all verified by the generator): ass:EE, ass:emergent-op, ass:lorentzian. No new labels.

**Unreadable files:** none.

**Not read:** the full DtN paragraph (L3875ff). I rely only on its name, as items 256-258 do.

## Research and reasoning

### 1. Setting

Take the constant block, the Gaussian order, one loop, the bosonic sectors with n_D = 0, and alpha = 1. Items 256 and
258 record (L2758-2760, L2963) that the scalar, connection and ghost operators act as Box on every component, and
that the doubled data equal the data. A linear map carries G to delta and Pi to a hyperplane.

Let M_n be the n-sheeted cyclic cover of R^4 branched along Sigma = dD, cut along D. Let Delta_n be the Friedrichs
extension; appH L3088 records that the one-loop form forces it. Define

    T_n(s) = ∫_{M_n} [ e^{-s Delta_n}(x,x) - e^{-s Delta_1}(pi x, pi x) ] dx.

By finite propagation speed for the wave equation of the Friedrichs Laplacian, the integrand is exponentially small
in d^2/s at distance d from Sigma. The same estimate shows that replacing R^4 by a large flat torus containing D
changes T_n by O(e^{-c/s}). An equivalent exact rewriting, not used in the payload, is the character decomposition
T_n = Σ_{q=1}^{n-1} [Tr e^{-s Delta^{(q/n)}} - Tr e^{-s Delta}], with Delta^{(a)} the flat-connection Laplacian of
holonomy e^{2 pi i a} around Sigma. Its diamagnetic inequality gives the Gaussian bound directly.

### 2. Literature checked

- **Mazzeo and Vertman, Analytic torsion on manifolds with edges** (Adv. Math. 231 (2012) 1000-1040,
  doi:10.1016/j.aim.2012.05.008, arXiv:1103.0448). I read the arXiv HTML rendering (ar5iv), statement level.
  - *Abstract.* The heat kernel is constructed "for the Friedrichs extension of the Hodge Laplacian in all degrees".
  - *§2.1.* An edge metric is rigid if g|_U = dx^2 + φ*h + x^2 κ. It is admissible if, in addition, φ is a
    Riemannian submersion. It is asymptotically admissible if g = g_0 + h with g_0 admissible and |h|_{g_0} -> 0
    at B.
  - *Prop. 3.4.* The heat-kernel structure holds for "a compact simple edge space with asymptotically admissible
    metric g".
  - *Thm 1.3 / Thm 4.2.* Tr H_k(t) ~ Σ A_ℓ t^{ℓ - m/2} + Σ C_ℓ t^{(ℓ-b)/2} + Σ_{ℓ+m-b even} G_ℓ t^{(ℓ-b)/2} log t.
    The interior coefficients at td are "the standard local geometric quantities". The ff coefficients "involve ...
    local quantities on the edge B ... but also global quantities over F".
  - *Parity and compactness.* Odd dimension enters only the torsion statement (Thm 1.1). The fetch reports that §3
    never invokes the parity of m. That is a reading of the text; I did not verify it line by line.
  - *What is not verified there.* I did not verify any statement in MV that the ff coefficients are polynomial in the
    Taylor coefficients of h. I do not use it. C_1 = 0 is derived from the first-order parametrix term (§3), not
    quoted.
  - *citecheck:* `MazzeoVertman2012 VERIFIED doi ok; arxiv ok`.
- **Fursaev hep-th/9405143 and Solodukhin LRR 14 (2011) §3.5** (per the SME scout, body-read by the SME, not by me).
  The cone heat-kernel results assume an abelian isometry with fixed points, which makes the singular surface totally
  geodesic. A curved dD in a flat slice has K ≠ 0 and no such isometry, so these results **do not apply**. I do not
  cite them for the closed-surface statement.
- **Solodukhin eqs. (48)-(49)** structure the expansion but do not prove it for this setting. This is FU-1 (§7).
- **Fursaev-Patrushev-Solodukhin (squashed cones, arXiv:1306.4000).** They give O(1-n) integrals of curvature
  invariants with extrinsic-curvature terms. I recalled the reference but did not fetch it, so it is not
  independently verified, and it is not used.

### 3. Derivation of the H_loc sub-lemma

**(a) Edge structure.** Place D in a fundamental domain of a flat T^4 and take the n-fold cyclic cover branched
along Sigma. It exists because Sigma bounds D. Near Sigma use Fermi coordinates (y on Sigma; u^1 along the constant
normal e of Pi; u^2 along the normal nu of Sigma in Pi). The flat metric is

    du^2 + ( h - 2 u^2 K + (u^2)^2 K h^{-1} K )_{ab} dy^a dy^b.

- There are no mixed dy du terms. The normal connection is flat and trivial, because e is constant and <∇_a nu, e> = 0.
- The second fundamental form along e vanishes, since Pi is a hyperplane.

On the cover, (u^1, u^2) = x(cos chi, sin chi) with chi in [0, 2 pi n). The comparison metric is g_0 = dx^2 +
x^2 n^2 dchi'^2 + h(y) with chi' in [0, 2 pi). It is rigid, and y is a Riemannian submersion for it, so g_0 is
admissible. The difference |g - g_0|_{g_0} = O(x), so g is asymptotically admissible: a compact simple edge space with
B = Sigma and F = S^1. MV Thm 1.3 applies to the Friedrichs extension in degree 0, with m = 4 and b = 2:

    Tr e^{-s Delta_n} ~ Σ A_ℓ s^{ℓ-2} + Σ C_ℓ s^{(ℓ-2)/2} + Σ_{ℓ even} G_ℓ s^{(ℓ-2)/2} ln s.

Subtracting n times the torus trace:
- the interior coefficients cancel, since A_0 is proportional to the volume (vol M_n = n vol T^4) and A_{ℓ≥1} are
  curvature integrals that vanish on the flat parts;
- the torus-versus-R^4 difference is O(e^{-c/s}).

Hence T_n = C_0 s^{-1} + G_0 s^{-1} ln s + C_1 s^{-1/2} + O(|ln s|).

**(b) C_0 and G_0.** The edge coefficients are integrals over Sigma of data at Sigma (MV §4), and the global fibre
data are the angle 2 pi n.
- *C_0.* At y the only datum of dimension 0 is the metric. The frozen model C_n × R^2 has relative trace
  m_0(n)/(4 pi s) per unit area, with m_0 = (1/12)(1/n - n) (the flat-cone term, appH L3466-3470; recomputed in
  check A). So C_0 = (1/12)(1/n - n) A/(4 pi).
- *G_0.* Under the dilation x -> λx, T(λΣ, λ^2 s) = T(Σ, s). C_0 and G_0, integrals of dimension-0 densities, both
  scale as λ^2, while ln(λ^2 s) = ln s + 2 ln λ. So G_0 · 2 ln λ = 0 and G_0 = 0.

**(c) C_1 = 0.** The data of dimension 1 at y are K and nothing else: the intrinsic curvature and ∇K have dimension
2. C_1 is the part of the expansion linear in K, which is the first-order term of the parametrix about the frozen
model. In Fermi coordinates:
- the Laplacian is Delta_model - (tr K) ∂_{u^2} + 2 u^2 K^{ab} ∂_a ∂_b + (terms of dimension ≥ 2);
- the measure is sqrt(h) (1 - u^2 tr K + ...).

These first-order terms are odd under u -> -u. That map is the rotation by pi in the normal plane, which lifts to
chi -> chi + pi on the cone of angle 2 pi n. It is an isometry of the model for every n and commutes with
e^{-s Delta_model}. The first-order Duhamel term -s Tr_rel(V e^{-s Delta_model}), with the measure factor included,
is therefore minus itself, so it vanishes and C_1 = 0.

The same argument does not kill a kink: |u^1| is even under u -> -u. That is why kinked data do produce s^{-1/2}
terms (§5). Classification: this step is a derivation at the level of the first-order parametrix (Duhamel) term. The
uniform remainder estimate of the parametrix is supplied by MV's theorem only through the existence of the
expansion. I state this in the payload: "C_1 = 0 uses the first-order term of the parametrix about the frozen
model".

**(d) Order s^0.** The dimension-2 data are K⊗K and ∇K. ∇K gives no scalar linear in it that is invariant under
the normal rotation. The intrinsic curvature is (tr K)^2 - tr K^2 by Gauss in a flat ambient. So C_2 is the integral
of b_1(n)(tr K)^2 + b_2(n) tr K^2. A possible G_2 ln s term is not excluded by MV. Under the same locality it would be
removed by dilation, since ∫ of a dimension-2 density is scale invariant. I claim only O(|ln s|) and do not compute
b_1 or b_2.

### 4. Numerical check on a curved branch locus (`fem_circle_259.py`)

The test case is R^3 = (t, Pi = R^2), branched along a circle of radius R_c = 1 in Pi. Rotation invariance reduces
the cover to modes m of L_m = -rho^{-1} ∇(rho ∇) + m^2/rho^2 on L^2(rho drho dt). Each mode is a 2D weighted cone
with branch point (0, R_c). The 3D statement predicts T = c(n) 2 pi R_c / sqrt(4 pi s) + 0 · s^0 + O(s^{1/2}). The
curvature 1/R_c appears as the drift ∂ ln rho, which is odd.

The reference REF = Σ_m e^{-s m^2} C_flat(s) is computed on the same mesh. D = (T - REF)/(REF sqrt s).

- **Circle, NR=32, n=2.** D/sqrt s = -0.033 … -0.0315 is constant over s = 0.01 … 0.04, so the deviation is of
  relative order s and there is no s^0 term.
- **Circle, NR=44.** D/sqrt s ≈ -0.031, stable.
- **TOOTH.** The weight rho(1 + 0.3|t|) is kinked across the plane of the circle. It gives D -> -0.2 … -0.206
  (NR=32) and -0.2045 … -0.2077 (NR=44), against the analytic kink prediction -0.2155 (§5). It converges with
  refinement.
- **n=3:** [see addendum at the end of this file].

### 5. Kinked doubled data: the order-LUV term (new)

**Cone moments (`verify_259_moments.py`).** Applying the integral representation of I_ν to the Bessel series of the
cone kernel gives the Sommerfeld form

    K_n - K_0 = -(1/(4 pi^2 n s)) ∫_0^∞ e^{-z(1+cosh t)} h_n(t, psi) dt,   z = r r'/2s,
    h_n = ½ [sin((pi+psi)/n)/(cosh(t/n) - cos((pi+psi)/n)) + (psi -> -psi)].

Its moments are

    m_p(n) = -(Γ(1+p/2)/4pi) ∫_0^∞ sin(pi/n) cosh^{-2-p}(t/2) / (cosh(t/n) - cos(pi/n)) dt.

| Check | What it verifies | Result |
|---|---|---|
| A | m_0 = (1/12)(1/n - n) for n in {0.6, …, 7}, including non-integer | 1e-16 |
| B | Sommerfeld diagonal against the Bessel series | 2e-16 |
| C | at n = 2, m_1 = -1/(6 sqrt pi) and m_{-1} = -1/(2 sqrt pi) | exact to rounding |
| D1 | off-diagonal gradient tensor T_rr, T_chichi against the Bessel series | 3e-9 |
| E | ∂_n m_p(1) = -(Γ(1+p/2)/4) ∫ cosh^{-4-p}: -1/6, -3 pi^{3/2}/128, -pi^{3/2}/16 | as stated |

**First-order functional.** Write L = -a^{-1} ∂_i (A^{ij} ∂_j), with kinks a = 1 + alpha|y| and A = I + |y|B. The
4D frozen model is the cone times R^2. Then

    δT · 4 pi s^{1/2} = (m_1/pi)(alpha - tr B_t) - ((m_{-1} - m_1)/(2pi))(B_yy + B_ww) - (q/(3pi))(B_yy - B_ww)

per unit area, with q = ∫ r (T_rr - T_chichi) dA.

- **Diffeomorphism identity (D3).** x -> x + ε y|y|/2 ŷ is a C^1 diffeomorphism fixing Pi and dD, so it leaves
  the spectrum unchanged. It generates alpha = 1, B_yy = -1, B_ww = 1 and tr B_t = 2, so the functional must vanish.
  That forces q = (3/2) m_1, and the independent tensor computation confirms this to 3e-8 for every n tested. This
  is a strong internal check (CTRL-Q: q = m_1 is rejected).
- **Geometric form (F2).** Gaussian normal coordinates for the doubled metric give g_ij = G_ij + 2|u^1| k_ij, rho =
  rho_0(1 + kappa_rho |u^1|) and kappa_sigma = kappa_rho - tr k:

      δT = (s^{-1/2}/4pi^2) ∫ [ -m_{-1} kappa_sigma + (2m_1 - m_{-1}) tr k_par - 2 m_1 k_nunu ] dA_G.

  Here k = -K_Pi, the extrinsic curvature of Pi in H_- with the normal pointing into H_+.
- **Sectors.** The connection sector has the same principal part and weight. Its first-order fibre connection is
  traceless (tr B_σ = 0, L3477), and tr E_v = 4 E_s + tr(B B), whose second term is second order about the constant
  block. So every component carries the same term, and the ghost carries it with weight -2.
- **Entropy (F3).** With ln Z = ½ Σ w ∫_{Λ^{-2}} ds/s Tr and S = (1 - n ∂_n)(…)|_{n=1}, an s^{-1/2} term C(n) gives
  C(n) Λ in ln Z and S = -C'(1) Λ:

      S_D|_LUV = -(1/(256 sqrt pi)) Σ_s w_s tr I_s Λ_s ∫ (4 kappa_sigma + tr k_par + 3 k_nunu) dA_G.

- **Normalisation (F5).** The same calculus gives the LUV^2 coefficient 1/(48 pi), matching L3466-3470.
- **Small ball (F4, quote check).** Using ∫_{S^2} k_nunu = (4 pi ℓ^2/3) tr k and ∫ tr k_par = (8 pi ℓ^2/3) tr k:

      -(sqrt pi/16) ℓ^2 Λ̃ (kappa_sigma + (5/12) tr k)(p) + O(ℓ^4).

**FEM confirmation (`fem_kink_259.py`, n = 2, NR=44).** The first-order coefficient of k s^{1/2}, extracted by
antisymmetrising in ±k relative to the flat operator on the same mesh:

| Case | FEM, s = 0.004 … 0.032 | Prediction |
|---|---|---|
| ISO | 0.0713 → 0.0644 | 0.0599 |
| WGT | 0.0276 → 0.0301 | 0.0299 |
| BYY | 0.0505 → 0.0471 | 0.0449 |
| DIF (isospectral) | ≈ 0 (|·| ≤ 0.002) | 0 |
| SMO (smooth odd) | 0 | 0 |

The ISO case reproduces item 257's T1 numbers (0.069 → 0.060). Refinement to NR=56 is in the addendum.

**Item-256 directions (`verify_259_slice.py`, exact sympy).**
- det G^{-1} = Pf(Θ)^4, so sqrt G = rho^2 and sigma = -ln rho. On delta rho = 0 this gives kappa_sigma = 0.
- On polynomial varpi of degree ≤ 3 with tau = 0 and J_(1) = 0 (136 coefficients, 35 equations, solution space of
  dimension 103), the first-order mean curvature dK of x^2 = 0 does not vanish identically on Pi. One example takes
  the value -9/2 at a slice point.
- On the P-invariant directions (P^*F = -F, because P maps ω̄ to -ω̄) dK vanishes on Pi. The script's own count for
  this subspace is 35.

So on J_(1) = 0 directions with delta rho = 0 the small-ball order-LUV term is +(5 sqrt pi/192) ℓ^2 Λ̃ H_Pi^{(1)}(p),
which is not zero in general.

### 6. Consequences

1. **Item 258 / item 257.** At the constant block, H_loc (the local-expansion hypothesis of the L2806 paragraph) is
   derived through s^{-1/2} for every smooth bounded D. Of item 258's hypotheses for the LUV^2 term of the replica
   entropy of A^J_D, only H_Λ (the proper-time limits) remains. This is a positive, derivation-grade discharge of
   one named hypothesis.
2. **Order LUV.** The order-LUV term is computed, so it is no longer only "allowed and not computed" (L2843-2847 and
   L4142ff). It is nonzero for reflection-odd data, odd under H_- <-> H_+, and supported on dD.

### 7. FU-1 re-tier (existing claim)

The appH L3948 sentence "The relative heat trace is then a sum of terms s^{k-1} times integrals over Sigma of local
invariants of dimension 2k [Solodukhin2011]" states as a cited fact what Solodukhin only structures, and for
non-symmetric backgrounds it is unproved. I re-tier it to an explicit assumption, identify it with the item-257
local expansion, and point to the constant-block derivation. **This edits the tier of an existing claim.**

A related sentence at L3466 is not edited: "For a Laplace-type sector whose connection and endomorphism stay bounded
on the cover, the leading surface term of the heat trace is the flat-cone term [Solodukhin2011] … + O(s^0)". For the
straight wedge Sigma at the constant block it is exact. Off the constant block it has the same tier issue. I flag it
as FU-3 so the payload stays minimal.

### 8. Fork analysis for the order-LUV obstruction

Hypotheses the obstruction depends on:
- (h1) ρ_D is built from the state prepared by H_- with the mirror (doubled) gluing across the chart slice x^2 = 0;
- (h2) first order about the constant block;
- (h3) the Euclidean section;
- (h4) the bosonic sectors only;
- (h5) constant proper-time limits;
- (h6) the slice is the reflection plane x^2 = 0 of the chart.

Relaxations, ranked derivation-first:

1. **Slice choice (h6), positive-aimed.** Choose the preparing slice through p with vanishing first-order mean
   curvature (a first-order maximal slice). A chart deformation x^2 -> x^2 - f changes H_Pi^{(1)} by Δ_Pi f, so it
   can be cancelled at p. At the constant block the curved slice and the ball are joint-spectral regions of the
   commuting J_μ, so they stay dictionary-free. With this choice the order-LUV term on small balls vanishes at p,
   and item 256's LUV^2 equivalence is untouched. To derive: the reduced state on the curved-slice Jordan region,
   and that its LUV^2 term is still the flat-cone area. Both follow from §3 with Pi replaced by a curved slice,
   whose doubled data then have k = -K_slice. Open: whether the matrix dynamics selects the maximal slice. This is
   the analogue of Jacobson's moment of time symmetry.
2. **Mean over the two states (h1), positive-aimed.** The term is odd under H_- <-> H_+, so it is absent from the
   mean over the two states. This mean is the first-order replica data of the integral over the background (L4142ff).
   To derive: that the entropy of ass:EE is the background-integral replica, or that the mean state is the one the
   matrix vacuum selects.
3. **Lorentzian reading (h3), E-gated.** The reflection-odd Euclidean data continue to imaginary Lorentzian extrinsic
   curvature, so a term linear in them has no real Lorentzian counterpart. This needs ass:lorentzian (Problem E).
   The finding that transfers to E is the explicit coefficient (4 kappa_sigma + tr k_par + 3 k_nunu)/(256 sqrt pi).
4. **Second order (h2) and Dirac fields (h4).** Clifford-odd ranks break the parity count (L4157), and the kink
   functional of the Dirac operator is not computed. This changes coefficients, not the structure. Low.
5. **Proper-time limits depending on rho (h5).** On delta rho = 0 these give no change at first order. Same no-go,
   bottom.

## Claim classification

| # | Claim | Class |
|---|---|---|
| 1 | Character decomposition and Gaussian localisation of T_n; torus versus R^4 differ by O(e^{-c/s}) | established (standard; not in payload beyond "finite propagation speed") |
| 2 | The branched flat torus is a compact simple edge space with an asymptotically admissible metric (Fermi form, no mixed terms, g - g_0 = O(x)) | established (derivation here) |
| 3 | Existence and exponents of the heat-trace expansion | input: Mazzeo-Vertman Thm 1.3/4.2, statement-level verified on arXiv; hypotheses matched here |
| 4 | C_0 = (1/12)(1/n - n) A/4pi, G_0 = 0 | derived (locality from MV §4 plus dilation scaling) |
| 5 | C_1 = 0 (no s^{-1/2} for smooth closed dD at the constant block) | derived at the first-order parametrix level (parity); uniform remainder from MV existence only. Numerically supported (3D circle) |
| 6 | Order-s^0 data quadratic in K; b_1, b_2 | structure: conditional on the same locality; coefficients unresolved |
| 7 | Cone moments m_p(n), closed forms at n = 2, ∂_n m_p(1) | established (exact integrals; numerically checked) |
| 8 | First-order kink functional (alpha, B), q = 3m_1/2 | derived (first-order Duhamel on the exact cone; diffeomorphism identity; FEM) |
| 9 | S_D, order LUV, and the small-ball formula | conditional: constant proper-time limits, commutative-cone continuation, replica entropy of the doubled rho_D |
| 10 | kappa_sigma = 0 and dK ≠ 0 on delta rho = 0, J = 0 (degree ≤ 3); dK = 0 on P-invariant data | established (exact sympy) |
| 11 | The fixed-volume small-ball stationarity of this replica entropy fails at order Λℓ^2 where H_Pi^{(1)}(p) ≠ 0 | conditional (on 9); bounded obstruction, class (h1)-(h6) |
| 12 | The order-LUV term is absent from the mean over H_± | established (oddness) |
| 13 | Any bearing on ass:EE, the emergent-metric reading, or the coefficient value | unresolved (E- and F-gated; not claimed) |

## Proposed changes

### E1: `chapters/appH-microscopic-proofs.tex`, new paragraph (insert)

- **Anchor.** Insert immediately before the unique line
  `\paragraph{The interface-deformed cone operator (model classification; not closure).}` (PRE L3015). That puts it
  directly after the item-258 paragraph, "A bounded-region subsystem built from the coordinate matrices: the Jordan
  cut", at PRE L2912. Nothing is replaced, and existing text is kept verbatim.
- **Payload.** `payload_src_r1.tex` (LF source, sha1 b0962944…), converted to CRLF as `payload_r1_crlf.tex`
  (sha1 463422b99b952ced206c69dd82f472d8ddfd9219, 8,913 B, 104 CRLF).

```latex
\paragraph{The relative heat trace at the constant block for a closed entangling surface, and the order-\(\LUV\) term of kinked doubled data (derivation within the class; not closure).}
The paragraph on locality of the \(\LUV^2\) term for bounded regions of the slice assumes a local expansion of the
relative heat trace on the cover branched along \(\partial D\), and the preceding paragraph uses it at the constant
block. There the scalar, connection and ghost operators act as \(\Box\) on every component of a fibre glued without
rotation, and a linear map carries \(G\) to the Euclidean metric and \(\Pi\) to a hyperplane. Let \(M_n\) be the
\(n\)-sheeted cover of \(\mathbb R^4\) branched along the smooth closed surface \(\Sigma=\partial D\subset\Pi\),
\(\Delta_n\) the Friedrichs extension of the Laplacian on \(M_n\), \(\pi\) the projection, and
\[
  T_n(s)=\int_{M_n}\bigl(e^{-s\Delta_n}(x,x)-e^{-s\Delta_1}(\pi x,\pi x)\bigr)\,\mathrm dx ,
\]
whose integrand is exponentially small in \(d^2/s\) at distance \(d\) from \(\Sigma\), by finite propagation speed.

\emph{Expansion.} Place \(D\) in a flat four-torus and branch the torus along \(\Sigma\). With \(y\) on \(\Sigma\) and
coordinates \(u\) of its normal plane, \(u^1\) along the normal of \(\Pi\) and \(u^2\) along the normal \(\nu\) of
\(\Sigma\) in \(\Pi\), the flat metric is
\[
  \mathrm du^2+\bigl(\mathfrak h-2u^2K+(u^2)^2K\mathfrak h^{-1}K\bigr)_{ab}\,\mathrm dy^a\mathrm dy^b ,
\]
with \(\mathfrak h\) the induced metric and \(K\) the second fundamental form of \(\Sigma\) in \(\Pi\); the normal of
\(\Pi\) is parallel, so there are no mixed terms. On the cover \(u\) ranges over the cone of angle \(2\pi n\), so the
branched torus is a compact space with the simple edge \(\Sigma\), fibre a circle, and a metric that differs from the
product edge metric by a term of order \(\lvert u\rvert\), an asymptotically admissible edge metric
in the sense of~\cite{MazzeoVertman2012}. Their heat-trace theorem for the Friedrichs extension gives an expansion in
powers \(s^{\ell-2}\) and \(s^{(\ell-2)/2}\), with terms \(s^{(\ell-2)/2}\ln s\) for even \(\ell\). The interior terms
cancel in \(T_n\), since the cover is flat with \(n\) times the volume, and the torus changes \(T_n\) by an
exponentially small amount. Hence
\[
  T_n(s)=C_0\,s^{-1}+G_0\,s^{-1}\ln s+C_1\,s^{-1/2}+O(\lvert\ln s\rvert).
\]

\emph{Coefficients.} A dilation by \(\lambda\) carries the cover of \(\Sigma\) to that of \(\lambda\Sigma\) and \(s\) to
\(\lambda^2s\). The only datum of dimension zero at \(y\in\Sigma\) is the metric, and the frozen model there is the cone
of angle \(2\pi n\) times the tangent plane, whose relative trace per unit area is
\(\tfrac1{12}(\tfrac1n-n)/(4\pi s)\), the flat-cone term of the paragraph on the replica cone
coefficient. Hence \(C_0=\tfrac1{12}(\tfrac1n-n)A_G(\Sigma)/4\pi\), and \(G_0=0\), since \(C_0\) and \(G_0\), integrals of data
of dimension zero, both scale as the area, while \(\ln s\) shifts by \(2\ln\lambda\). The only datum of dimension one is \(K\), and \(C_1\) is the term
linear in \(K\), the first-order term of the parametrix about the frozen model. In the coordinates above the Laplacian
is that of the frozen model plus \(-\operatorname{tr}K\,\partial_{u^2}\) and \(2u^2K^{ab}\partial_a\partial_b\), and the
measure carries the factor \(1-u^2\operatorname{tr}K\), up to data of dimension at least two. All of these are odd
under \(u\mapsto-u\), which lifts to the rotation by \(\pi\) of the cone, an isometry of the frozen model for every
\(n\), so their first-order contribution vanishes and \(C_1=0\):
\[
  T_n(s)=\frac1{12}\Bigl(\frac1n-n\Bigr)\frac{A_G(\partial D)}{4\pi s}+O(\lvert\ln s\rvert).
\]
The data of order \(s^0\) are quadratic in \(K\), the intrinsic curvature \((\operatorname{tr}K)^2-\operatorname{tr}K^2\)
of \(\Sigma\) among them, and their coefficients are not computed here. On the cover of \(\mathbb R^3\) branched along
a circle, reduced by its rotation symmetry to modes in a plane through the axis, a finite-element evaluation gives a
relative trace whose deviation from the value for a straight line with the same mode sum is of relative order \(s\),
with no term of order \(s^0\) from the curvature. At the constant block the local expansion assumed in the paragraph
on locality of the \(\LUV^2\) term for bounded regions of the slice is therefore derived through the order
\(s^{-1/2}\) for every smooth bounded \(D\), and of the hypotheses under which the preceding paragraph gives the
\(\LUV^2\) term of the replica entropy of \(\mathcal A^J_D\), only the proper-time limits remain.

\emph{Kinked doubled data.} At first order about the constant block the doubled data need not be smooth across
\(\Pi\). Write the doubled metric in coordinates normal to \(\Pi\) as \(G_{ij}+2\lvert u^1\rvert k_{ij}\) up to
terms of order \((u^1)^2\), with \(i,j\) along \(\Pi\), so that \(k\) is minus the extrinsic curvature of \(\Pi\) in
\(H_-\) for the normal pointing into \(H_+\), and let \(\kappa_\sigma\) be the coefficient of \(\lvert u^1\rvert\) in
\(\sigma=\ln(\rho/\sqrt G)\). Both vanish when the coefficient data are invariant under \(P\). The first-order change
of the relative trace is computed on the cone of angle \(2\pi n\), whose relative heat kernel has the diagonal moments
\[
  m_p(n)=-\frac{\Gamma(1+p/2)}{4\pi}\int_0^\infty
  \frac{\sin(\pi/n)\,\cosh^{-2-p}(t/2)}{\cosh(t/n)-\cos(\pi/n)}\,\mathrm dt ,
\]
with \(m_0=\tfrac1{12}(\tfrac1n-n)\), and \(m_1=-1/(6\sqrt\pi)\), \(m_{-1}=-1/(2\sqrt\pi)\) at \(n=2\). Its term in
\(s^{-1/2}\) is
\[
  \frac{s^{-1/2}}{4\pi^2}\int_{\partial D}\bigl(-m_{-1}\kappa_\sigma+(2m_1-m_{-1})\operatorname{tr}k_\parallel
  -2m_1k_{\nu\nu}\bigr)\,\mathrm dA_G ,
\]
with \(k_\parallel\) the restriction of \(k\) to the tangent planes of \(\partial D\) and \(k_{\nu\nu}=k(\nu,\nu)\). The
scalar and ghost operators have this form, and the connection operator has the same principal part, a traceless
first-order fibre connection and \(\operatorname{tr}E_v=4E_s\) at first order, so each component carries the same
term. A finite-element evaluation on the cover of a disc at \(n=2\) agrees with these coefficients within the
lattice error. With constant proper-time limits and the continuation used for the commutative cone, for which
\(\partial_nm_p(1)=-\tfrac14\Gamma(1+p/2)\int_0^\infty\cosh^{-4-p}t\,\mathrm dt\),
\[
  S_D\big|_{\LUV}=-\frac1{256\sqrt\pi}\sum_sw_s\operatorname{tr}\mathbb I_s\,\Lambda_{\mathrm{UV},s}
  \int_{\partial D}\bigl(4\kappa_\sigma+\operatorname{tr}k_\parallel+3k_{\nu\nu}\bigr)\,\mathrm dA_G .
\]
For a ball of radius \(\ell\) about \(p\in\Pi\) this is
\[
  -\frac{\sqrt\pi}{16}\,\ell^2\sum_sw_s\operatorname{tr}\mathbb I_s\,\Lambda_{\mathrm{UV},s}
  \Bigl(\kappa_\sigma+\frac5{12}\operatorname{tr}k\Bigr)(p)+O(\ell^4),
\]
of lower order in \(\ell\) than the area change of the paragraph on small balls. Since \(\sqrt G=\rho^2\),
\(\sigma=-\ln\rho\) and \(\kappa_\sigma=0\) on the directions with \(\delta\rho=0\), where \(\operatorname{tr}k\) is
minus the first-order mean curvature of \(\Pi\). On the polynomial directions of degree at most three with
\(\delta\rho=0\) and \(\mathfrak J_{(1)}=0\) that mean curvature does not vanish identically on \(\Pi\), and it vanishes
when the coefficient data are invariant under \(P\) (exact arithmetic). Along such directions the order-\(\LUV\) term of
the replica entropy of small balls is therefore stationary at fixed volume only where the first-order mean curvature of
\(\Pi\) vanishes; the linearised tree-level equation does not imply it. The term changes sign when \(H_-\) is replaced
by \(H_+\), so it is absent from the mean over the two states.

These statements are for the constant block, the Gaussian order, one loop, the bosonic sectors with \(n_D=0\),
\(\alpha=1\), smooth closed \(\partial D\), integer \(n\) with the continuation used for the commutative cone, and, for
the kinked data, first order about the constant block. The existence of the expansion is taken
from~\cite{MazzeoVertman2012}, and \(C_1=0\) uses the first-order term of the parametrix about the frozen model. They
do not compute the coefficients of order \(s^0\), the order-\(\LUV\) term beyond first order, Dirac fields, nonconstant
backgrounds or Moyal corrections, and they do not derive the proper-time limits or the value of the coefficient, which
depends on Problem~F. The region is a region of the joint spectrum of the \(J_\mu\) of the preceding paragraph; its
identification with a diamond of Assumption~\ref{ass:EE} uses Assumption~\ref{ass:emergent-op}, and the reading of
\(\Pi\) as a time slice uses Assumption~\ref{ass:lorentzian}. They do not identify this replica entropy with the
entropy of Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.
```

(The file is the authoritative byte source. Its full text is the paragraph titled "The relative heat trace at the
constant block for a closed entangling surface, and the order-\(\LUV\) term of kinked doubled data (derivation within
the class; not closure)". It closes with the single status sentence "Problem~B remains open and PROGRAMME
CONDITIONAL.")

### E2: `chapters/appH-microscopic-proofs.tex`, FU-1 re-tier (replace one sentence, PRE L3948)

Old (exactly once):
```latex
The relative heat trace is then a sum of terms \(s^{k-1}\) times integrals over \(\Sigma\) of local invariants of dimension \(2k\)~\cite{Solodukhin2011}.
```
New:
```latex
Assume that the relative heat trace is then a sum of terms \(s^{k-1}\) times integrals over \(\Sigma\) of local invariants of dimension \(2k\), the structure recorded in~\cite{Solodukhin2011} for smooth data; this is the local expansion assumed in the paragraph on locality of the \(\LUV^2\) term for bounded regions of the slice, derived at the constant block through the order \(s^{-1/2}\) in the paragraph on the relative heat trace at the constant block.
```
The rest of that paragraph is kept. The sentences that follow ("The connection and the endomorphism enter only
through invariants of dimension at least two …") now read as consequences of the stated assumption.

### E3: `bib/namcg.bib`, append (integrator)

New key MazzeoVertman2012. Insert file `bib-insert-r1-crlf.bib` (sha1 bc3e87c4ab468701cd6821d657f971ea6a94ae87, 358 B).
```bibtex
@article{MazzeoVertman2012,
  author  = {Mazzeo, Rafe and Vertman, Boris},
  title   = {Analytic Torsion on Manifolds with Edges},
  journal = {Advances in Mathematics},
  volume  = {231},
  number  = {2},
  pages   = {1000--1040},
  year    = {2012},
  doi     = {10.1016/j.aim.2012.05.008},
  eprint  = {1103.0448},
  archivePrefix = {arXiv}
}
```

### Stale passages elsewhere (not edited)

- **L2843-2847 (item 257).** "a term in s^{-1/2} … is then not excluded, and it is not computed here". It remains
  true for that paragraph's general class. The new paragraph computes the term at first order about the constant
  block. No edit is needed, because that paragraph is scoped.
- **L4142ff.** "Terms of odd dimension, among them one of order LUV, are allowed by this argument and not computed".
  Same as above; no edit.
- **L3466 (FU-3, flagged).** See §7.

## Verification scripts

All scripts are in `proposals/259-b-hloc-constant-block/`. Run each from that folder, except the generator and the
certificate, which run from the repository root.

| Script | Checks | Expected invariant output |
|---|---|---|
| `python verify_259_moments.py` (about 1 min; `--nlist` for other n) | A-F as in §5, CTRL-Q and CTRL-A | `ALL PASS`; A ≤ 1e-15; D3 `max |q - (3/2) m_1|` ≈ 3e-08; E closed forms; F1 `0`; F3 `-3*k_ww/(256*sqrt(pi)) - kappa_sigma/(64*sqrt(pi)) - trk_t/(256*sqrt(pi))`; F4 `-sqrt(pi)*ell**2*kappa_sigma/16 - 5*sqrt(pi)*ell**2*trk/192` |
| `python verify_259_slice.py [--deg 3 --th1 1 --th2 2]` | exact sympy | `det G^{-1} - Pf(Theta)^4 = 0`; `solution space dim 103`; `identically zero ...: False`; `example: dK at a slice point = -9/2`; control `dK on slice = 0`; `ALL PASS` |
| `python fem_kink_259.py` (NR44, about 3 min) | ISO / WGT / BYY / DIF / SMO | as in the table in §5; `ALL PASS` |
| `python fem_kink_259.py --nr 56 --nth 64 --cases ISO,BYY,DIF` | refinement | addendum |
| `python fem_circle_259.py` (about 1 min); `--nr 44 --nth 48` (about 4 min); `--n 3 --M 30` | curved locus and TOOTH | circle `D/sqrt(s)` ≈ -0.03 constant; TOOTH approaching -0.2155; `ALL PASS` |
| `python check_quoted_259.py` | every payload closed form recomputed independently of sympy; quoted FEM and sympy tokens found in the .out files; CTRL1 (5/11), CTRL2 (1/(5 sqrt pi)), CTRL3 (absent token) | all FIRED; `QUOTE-CHECK ALL OK` |
| `python proposals/259-b-hloc-constant-block/gen_payload_259.py` (repo root) | E1/E2 payload construction | see below |
| `python scripts/payload_kit.py cert <scratch> chapters/appH-microscopic-proofs.tex=proposals/259-b-hloc-constant-block/appH-spliced-r1.tex bib/namcg.bib=proposals/259-b-hloc-constant-block/namcg-spliced-r1.bib` | compile certificate | see below |
| `python scripts/citecheck.py proposals/259-b-hloc-constant-block/namcg-spliced-r1.bib MazzeoVertman2012` | bib record | `MazzeoVertman2012 VERIFIED doi ok; arxiv ok` |

**Generator output:**
- PRE appH `d7bb58c25fa587bd7c9a46f5735d19cff76e58ee 1460721 B`; PRE bib `512f1c1d…  43314 B`.
- Anchor unique at PRE L3015, preceded by the item-258 paragraph (PRE L2912); FU-1 sentence unique at PRE L3948.
- Guards CLEAN; 55 FIRED, 0 DEAD (6 BCTRL + 23 kit E1 + 20 kit E2 + 6 XCTRL, including XCTRL backslash-survival).
- `POST recomputed independently by slicing: equal`; labels / Status / Priority / Completion counts 17 / 11 / 11 /
  11, unchanged.
- The kit's splice_report prints "PRE 5178a6c8…" as its own PRE line. That value is the intermediate tree after E2,
  not the live PRE.
- INS `463422b99b952ced206c69dd82f472d8ddfd9219 8913 B CRLF=104`; payload at POST L3015-3118; anchor at POST L3119.
- FU-1: OLD 153 B -> NEW 458 B (+305 B), at POST L4052.
- APPH POST `5f6114942f0a2980b90575669127f07d7dccbd79 1469939 B`
  (= 1,460,721 + 8,913 - 153 + 458).
- BIB INS `bc3e87c4… 358 B`; BIB POST `184f5bf78fc2629cce5652ed874ceb6d59ee7423 43674 B`
  (= 43,314 + 2 + 358).

**Certificate:** `rc=[0,0,0,0]`; 0 undefined citations, 0 undefined references, 0 multiply defined; bibtex
Warning 0; `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`; 609 pages; diff-check control FIRED; scratch trees
removed; `CERT PASS`.

**Parameter coverage and teeth:**
- Moments are checked over n in {0.6, …, 7}, including non-integer values, with the n = 2 sign-flip control
  excluded as vacuous.
- The kink functional is tested on 3 independent data directions plus the isospectral diffeomorphism (teeth: it must
  give 0, and q = m_1 would not).
- The circle is tested at 2 meshes and n = 2, 3, with a kinked-weight TOOTH that must and does produce the s^0 term
  with the predicted coefficient.
- The slice check runs at (θ1, θ2) = (1, 2) by default; `--th1 3 --th2 1/2` is an off-default run for the gatekeeper.

## Decisions Taken

- **D1: the route to H_loc.** I import existence from Mazzeo-Vertman, which has verified hypotheses for a compact
  edge space, and derive the coefficients myself. I rejected two alternatives. Citing Fursaev or Solodukhin §3.5
  fails because their hypotheses need a rotational isometry and so do not hold for curved dD. A full self-contained
  parametrix proof is beyond one package. Why this favours the derivation: it discharges a named hypothesis with the
  smallest imported input.
- **D2: compute the s^{-1/2} kink term rather than only bounding it.** The positive output is an explicit coefficient
  that a later stationarity derivation consumes. I report the resulting small-ball obstruction honestly, with its
  hypothesis class and a ranked fork list.
- **D3: re-tier FU-1 inside this package.** It shares the derivation. I left L3466 (FU-3) unedited to keep the change
  minimal.
- **D4: cite the frozen value to the replica-cone paragraph.** I use that paragraph rather than the "column sum"
  wording, which in the manuscript belongs to other paragraphs.
- **D5: no Lorentzian claims in the payload.** Avenue 3 of the fork list is E-gated.

## Milestone assessment

Routine. This is a sub-lemma, H_loc at the constant block, that removes one inherited hypothesis from items 257 and
258, plus a computed coefficient. It is not M1: H_Λ, the identification with ass:EE and the E/F gates remain. It is
not a BREAKTHROUGH candidate. Suggested code: none (routine).

## Status-label recommendation

The current critical-path set, from ch17 and the ledger, is A, B, C, D1, E, F, G-derived, N. Affected label:
Problem B, which stays **OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL**. No change is recommended.

## Author decision needed

None.

## Remaining open step

- **For H_loc.**
  - The s^0 coefficients b_1(n) and b_2(n), and absence of G_2. These feed the logarithmic term.
  - Nonconstant backgrounds. MV covers Hodge Laplacians of the metric. The weighted operator plus endomorphism and
    connection needs a Laplace-type edge heat-trace theorem, or a direct parametrix.
  - A uniform remainder bound for the first-order parametrix step.
- **For Problem B at this route.**
  - H_Λ (proper-time limits from the matrix algebra, F/N-gated).
  - The slice-selection step (fork 1) or the state-selection step (fork 2) for the order-LUV term.
  - Identification of the replica entropy with ass:EE (E-gated).
  - Nonconstant Θ for the Jordan cut (A-touching).
  - Then the fixed-volume tensor-block stationarity itself.

## Special instructions for the gatekeeper

- **3(c).** E2 changes the tier of an existing claim: the L3948 sentence goes from a cited fact to an explicit
  assumption with a pointer. It is not a definition, assumption label, scope or status passage, but you decide
  whether 3(c) applies. E1 is a new conditional paragraph.
- **Do not let the text assert:**
  - that H_loc is proved off the constant block;
  - that C_1 = 0 follows from MV alone, since it uses the first-order parametrix term;
  - that the s^0 coefficients are known;
  - anything about ass:EE, the Lorentzian reading or G_eff.
- **Re-derive:**
  - (i) the Fermi form, with no mixed terms because the normal of Pi is parallel;
  - (ii) g - g_0 = O(x) against MV's "asymptotically admissible";
  - (iii) the parity of the first-order terms under u -> -u, including the measure factor;
  - (iv) G_0 = 0 by dilation;
  - (v) the diffeomorphism identity q = 3m_1/2 (F1 in the moments script);
  - (vi) k = -K_Pi and the ball averages;
  - (vii) S = -C'(1)Λ.
- **Off-default runs.**
  - `verify_259_slice.py --th1 3 --th2 1/2`
  - `verify_259_moments.py --nlist 0.55,1.1,9`
  - `fem_circle_259.py --rc 1.3`
- **MV reading.** It is statement-level from the ar5iv rendering. Please spot-check Prop. 3.4 and Thm 1.3/4.2 and the
  §4 sentence on local versus global coefficients.

## Addendum (outputs of the background runs)

- `fem_circle_259.py --n 3 --M 30` (fem_circle_259_n3.out): circle D/sqrt s = [-0.031, -0.0293, -0.0288, -0.0284,
  -0.0283]; TOOTH D = [-0.2006 ... -0.2071] vs prediction -0.2199; ALL PASS.
- `fem_circle_259.py --nr 44 --nth 48` (fem_circle_259_nr44.out): circle D/sqrt s = -0.0314 ... -0.0311; TOOTH
  -0.2045 ... -0.2077 (moving toward -0.2155 from NR=32's -0.200 ... -0.206); ALL PASS.
- `fem_kink_259.py --nr 56 --nth 64 --cases ISO,BYY,DIF` (fem_kink_259_nr56.out): ISO [0.0691 0.0666 0.0648 0.0635],
  BYY [0.0494 0.0482 0.0473 0.0467], DIF |.| <= 0.001; ALL PASS.
- `python richardson_259.py` (richardson_259.out): error linear in h = 1/NR; linear extrapolation from NR=44/56
  gives ISO 0.0604 ... 0.0602 (prediction 0.0599) and BYY 0.0453 ... 0.0451 (prediction 0.0449), max relative
  deviation 0.008 at s >= 0.008; control (h^2 extrapolation) farther from the prediction: FIRED.
