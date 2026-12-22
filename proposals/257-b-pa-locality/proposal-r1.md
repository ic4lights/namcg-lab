# Proposal 257-b-pa-locality, round 1

## Result

**What is established, within a stated class.** Take the Poisson limit, the Euclidean section, the Gaussian order, one loop, the bosonic sectors with n_D = 0 and α = 1. Use the doubled reduced density matrix of the Dirichlet-to-Neumann paragraph (appH L3666-3677), with a smooth bounded region D of the slice Π in place of the wedge.

Under these conditions the LUV² term of the replica entropy is the flat-cone coefficient of the replica-cone paragraph (appH L3254-3284) times A_G(∂D). The coefficient does not depend on position, on the shape of ∂D, on ρ, E or the connections, or on any rotation or reflection symmetry about ∂D. Two hypotheses remain:

- **(H_loc)** The relative heat trace on the integer-n cover has a local asymptotic expansion in powers of s^{1/2} (Solodukhin 2011, eqs. (48)-(49); I read these equations in the body).
- **(H_Λ)** The proper-time limits are constant, or depend on ρ alone (on δρ = 0).

Given H_loc and H_Λ, this derives item 256's premise P_A at order LUV² for the replica entropy of that reduced density matrix. Item 256's equivalence then holds with P_A replaced by H_loc + H_Λ. The equivalence is: fixed-volume stationarity of the LUV² term on small balls in all reflection planes ⇔ the linearised tree-level equation (on δρ = 0, first order about the constant block).

**Ingredients.**

1. **The weight (exact).** Conjugation by e^{σ/2}, with σ = ln(ρ/√G) = −ln ρ, is unitary from L²(ρ d⁴x) to L²(√G d⁴x). It carries O_s to −∇²_G + E.
   - It removes the flat connection ω = ½dσ.
   - Because σ is a pulled-back single-valued function, the conjugation acts on every cover.
   - So the drift (first-order) term, which the SME consult of item 256 flagged as not covered, is exactly gauged away. ρ enters only through the bounded E.
2. **The frozen-tangent-cone lemma.** This is scaling under H_loc. The s⁻¹ coefficient sees only data of dimension 0, namely the continuous value of G on ∂D. Everything else has dimension ≥ 1 and so enters at O(s^{−1/2}) or later: the connections, E, ∇ρ, extrinsic curvature, curvature, asymmetry, and the odd part of the doubled data.
3. **The gauge sector.** Edge centre and contact readings each change only the constant multiplying A_G(∂D). They do not change the form of the term.

**Two new bounded findings.**

- **(i) Proper-time limits.** Ch08 eq. (s-limits) sets s_min = LUV⁻², with LUV taken from eq. (LUV-def), a magnitude of Θ. Suppose the proper-time limit depends on that magnitude at fixed ρ.
  - Then, off the isotropic locus, the LUV² term varies along the constant relative rescaling of the two blocks.
  - On a ball the variation is of order ℓ², compared with the ℓ⁴ of item 256.
  - The constant rescaling solves the linearised tree-level equation and has δA|_V = 0.
  - So stationarity would fail under that convention. A cutoff that depends on ρ alone, such as the G-volume per matrix state (2π)²ρ, does not have this problem on δρ = 0.
- **(ii) Odd doubled data.** Data odd under the reflection kink the doubled background on Π. This leaves an O(s^{1/2}) remainder, i.e. an order-LUV term supported on ∂D. FEM confirms it: about 0.065·√s, linear in the kink strength. The term does not touch the LUV² term and is not computed.

**What remains open.**

- Equality of this replica entropy with the ass:EE entropy (Lorentzian diamonds of the emergent metric, the condensate vacuum).
- A bounded-region subsystem of the matrix algebra (the cut sector; this is frontier edge B.relational-wedge extended to closed surfaces).
- A proof of H_loc.
- The electric centre, the proper-time limits, and the coefficient value (F-gated).
- Moyal corrections at the cutoff.
- The LUV¹ term of odd data, the log and finite terms, Dirac fields, and second order.

Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Target and status

- **Problem B**, appH L2202-2205. Ledger label: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." Re-read live; it matches ch17 L664-665 (dependency order item 5) and L707-710 (completion criterion: ass:EE no longer an assumption, non-conformal tensor block, no ass:dictionary). No discrepancy found.
- **Original target (missing step, appH L2225-2234).** Derive δS_D = 0 for the allowed fixed-volume variations from the microscopic dynamics, and establish the area contribution and its relation to the emergent metric without presupposing it.
- **This package's target.** The frontier key `recommended_next_target_post256`, i.e. `B.stationarity-pa-locality-rho-weighted-cut-edge-sector` (chain 3 head). That is the premise P_A of item 256 (appH L2785-2789 in the live file).
- **Dependencies.**
  - The coefficient value is F-gated (appH L3202-3205: the coefficient of δA is identified with the heat-kernel G_eff only via Chapter 8, and depends on Problem F).
  - The DERIVED label is A-gated (ch17 L671-676).
  - The Lorentzian reading is E-gated (ass:lorentzian).
  - Locality is ungated, per review-256-r2 relaxation 1.
- **Classification of the result.** PROGRAMME-CONDITIONAL sub-lemma. It is not DERIVED.

**Overlap check with older frontier edges (requested).**

- `B.edge-sector-state` (frontier L4305, rank 31, blocked-by:author-direction). This edge is about a state selecting the edge sector to cover the 3κ_X remainder of c_A − c_T, partly a Problem-D object. That is the coefficient value, not its locality.
  - Overlap: only in that my gauge-sector paragraph shows that every edge or contact reading keeps the A_G(∂D) form.
  - It does not touch the κ_X selection or Problem D. The two are disjoint.
- `B.relational-wedge` (frontier L4156, rank 12, untried). This edge replaces the Weyl-symbol subsystem by a relational or spectral-projector subsystem.
  - This is exactly the "cut sector" part of the present target. It is **not attempted** here.
  - The payload records it as not constructed ("do not construct a bounded-region subsystem of the matrix algebra").
  - The open remainder of P_A for the cut sector is therefore B.relational-wedge, extended from wedges to bounded regions. The two edges should be merged at the next frontier pass.

## Source reading

Digest plus targeted reads. `make_digest.py --check` printed DIGEST CURRENT, but the tree is dirty (`dirty-chapters: yes`). I therefore read the working-tree appH directly and confirmed its sha1 is 9cc220aa4c961c1c066ee8fdd0978850ecbeb43c.

**Read in full:**

- appH L2196-2810: the Problem B entry, the missing step, and items 252-256 including the small-ball paragraph.
- appH L3190-3300: which first law; the replica insertion identity; the replica cone coefficient (with the contact term, the dependence table, and which geometry carries the cone); the normalisation of the tensor kinetic term; the gauge parameter.
- appH L3588-3700: Rényi trace of the constant-Θ state; modular flow of the block class; rotation-covariant directions; Dirichlet-to-Neumann data and the area formula; the P_* pairing.
- appH L3736-3780: LUV² locality on the replica cover; the Gauss-law edge sector; the edge integral; Σ-data.
- appH L6115-6160: Presentation A in the Poisson limit, i.e. the definitions of ρ, K, G, ω, E.
- appH L98-100: trace density.
- ch03 L100-160: eq:NC, eq:LUV-def, eq:Smatrix.
- ch06 L55-100 and L205-245: ass:EE, eq:first-law, eq:first-law-zero.
- ch08 L80-92 (eq:s-limits) and L270-310 (ass:emergent-op).
- ch17 L650-712.
- ledger ## 256 and the blocks referenced from it.
- proposals/256-b-bounded-region-wedge/review-r2.md (open relaxations) and sme-consult-r1.md (Q3).
- reports/sme-scout-20261221-2249.md, in full.
- The frontier entries listed above.

**Use sites.** I listed the use sites of eq:LUV-def with grep: ch03 L844 and L869; ch08 L87; ch09 L157; appH L3563, L5068, L5174, L5183, L6830 and L6859. I read ch08 L87 and appH L3563, which bear on the cutoff. I did not run `label_index.py`, because it writes to `scratch/`, which my role may not use; I used read-only grep instead.

**Not read:** the rest of the chapters. No full scan; none is required, because 3(c) is not triggered.

## Research and reasoning

### 1. Replica for a bounded region (standard, conditional)
The DtN paragraph defines ρ_D as the H_− integral glued to its P-image, or the chart-reflection image, or the transition matrix of Ψ_− and Ψ_+. Tr ρ_D^n is then the integral over the n-sheeted cover of the doubled chart, glued cyclically across the region. That paragraph does this for the wedge.

The construction needs only locality of the quadratic action in the chart. Cut the doubled integral along D, glue the n copies cyclically, and glue identically across Π∖D. It uses no rotation symmetry and no modular flow. The rotation symmetry in appH L3626 was needed only to identify ρ_D ∝ e^{−2πK}, which is not used here.

Classification: standard replica construction, conditional on the Gaussian path-integral assumptions already used in appH.

### 2. Weight (exact)
O_s = −ρ⁻¹∂_μ(ρK^{μν}∂_ν), with K = G⁻¹. Let σ = ln(ρ/√G); then √G = ρ² gives σ = −ln ρ (`verify_identities.py` C2b: det G⁻¹ = Pf⁴).

O_s φ = −∇²_G φ − ⟨dσ, dφ⟩_G = −(∇ + ω)²φ + Eφ, with ω = ½dσ and E = ½∇²σ + ¼|dσ|². This was checked symbolically for a general non-diagonal 2D metric and general ρ (C1a), and for a diagonal 4D metric with arbitrary functions (C1d). Also dω = 0 (C1c), and e^{σ/2} O_s e^{−σ/2} = −∇²_G + E (C1b, C1d). With σ = −ln ρ this is the ω_μ = −½∂ ln ρ and E of appH L6136-6140.

The scout's T1 reading (ω = ½dσ exact, Ω = 0, E from ∇²σ and |∇σ|²) is confirmed with signs.

Multiplication by e^{σ/2} = ρ^{−1/2} is unitary L²(ρ d⁴x) → L²(√G d⁴x). On the cover, σ is the pull-back of a smooth function that is bounded with bounded derivatives near ∂D (ρ regular, Θ nondegenerate). So the multiplication preserves the form domain: Friedrichs maps to Friedrichs, consistent with appH L2879. The heat traces therefore agree for every n.

On the scout's check "ρ = c√G makes the drift vanish": with √G = ρ², that holds iff ρ is constant. On δρ = 0 about constant ρ̄ the drift and E vanish at first order. This is not needed, however, since the drift is gauged away exactly for any regular ρ.

### 3. Frozen tangent cone (conditional on H_loc)
Assume H_loc: the relative heat trace Tr e^{−sO}|_n − n Tr e^{−sO}|_1 ~ Σ_{j≥0} s^{−1+j/2} a_j, where a_j is an integral over ∂D of local expressions in the jets of (G, connection, E, embedding) at ∂D. The structural statement in the literature is Solodukhin, Living Rev. Rel. 14 (2011) 8, arXiv:1104.3712, eqs. (48)-(49). I read these in the body via pdftotext of the arXiv PDF. Eq. (48) says that for "any smooth closed co-dimension two surface", "s_{d-2} is proportional to the area of the surface Σ"; all other terms are integrals over Σ of local curvature and extrinsic-curvature quantities, and the integrands are even in the extrinsic curvature.

Under x ↦ λx and s ↦ λ²s, a_j has total dimension j. At j = 0 the only datum is G|_{∂D}; the doubling keeps G continuous across Π. The frozen model at y is the n-cover of (ℝ⁴, G(y)) branched over T_y∂D. The linear map L with LᵀG(y)L = 1 carries it isometrically to C_{2πn} × ℝ², and the area of T_y∂D in G(y) maps to the Euclidean area. Hence a_0 = tr 𝕀 · (1/12)(1/n − n) A_G(∂D)/(4π).

The entropy step uses ln Z_n = ½ Σ w ∫_{s_min} ds/s Tr e^{−sO} and (1 − n∂_n)(1/n − n)|_{n=1} = 2. This gives S|_{LUV²} = A_G Σ w tr 𝕀 Λ²/(48π), the replica-cone paragraph's coefficient (N_tot/48π = c_A/8π with c_A = N_tot/6).

At j = 1 (O(s^{−1/2}), hence an order-LUV term):

- **Smooth data.** The only dimension-one data are the extrinsic-curvature vector K^a (connection terms are gauge-removable at this order or have dimension ≥ 2). No SO(2)-invariant scalar is linear in a normal vector, so a_1 = 0. This is Solodukhin's evenness.
- **Doubled data with an odd part.** These have a kink on Π, and Π's normal is a preferred normal direction, so a_1 ≠ 0 is not excluded. The FEM shows such a term (§6).

**What H_loc is.** It is standard heat-kernel lore for integer covers with smooth data: the surface terms are local. I did not find or verify a theorem covering kinked (Lipschitz) data, or one stated for the ρ-weighted operator. Item 2 reduces the latter to the Laplace-type class. H_loc is therefore stated as a hypothesis in the payload ("Assume that…", "They do not prove the local expansion").

**Hypothesis classes:** integer n with the commutative-cone continuation (the a_0 coefficient is analytic in n); regular ρ (the T2 tooth shows ρ ∝ r^γ breaks it); a closed smooth ∂D (corners would add codim-3 terms at s^{−1/2}).

### 4. Gauge sector
For a bounded D, the Gauss-generator boundary term (appH L3745-3749) sits on ∂D and depends on λ|_{∂D} only, giving one charge density on ∂D.

With the electric centre, the edge unit −1 has an edge operator whose principal symbol is Δ_{G|∂D}. On the compact closed ∂D its heat trace is A_G(∂D)/(4πs) + χ(∂D)/6 + …. The topological term is s⁰ (log order), not LUV².

A contact term Q R_G, continued with its conical delta, gives −(1−n) tr Q A_G/(4πs) (appH L3279), again constant × A_G.

In the fixed-state replica, E is pulled back from the base. No conical delta enters, and Q = 0 in the (G, ρ, ∂Θ) variables, as recorded at L3279.

**Decision on scout T4.** I reject the scout's reading that "even at the constant block ... the cone's own δ-curvature enters through X". In the fixed-state replica the operator on the cover is the pull-back of the base operator. X (or E) is a pulled-back function, not recomputed from the cover metric. The δ-curvature enters only in the "cone carried by Θ" alternative, which appH L3284 already records as not the replica of the same state. Either way the form c·A_G(∂D) is kept; only c moves.

### 5. Proper-time limits (bounded fork, new)
Ch08 eq. (s-limits) (L82-87) sets s_min = LUV⁻² with "LUV the kinematic cutoff (LUV-def)", where LUV ~ Θ^{−1/2} and Θ = sqrt(½Θ_{μν}Θ^{μν}). The appH replica paragraphs take the limits constant (L3255 "for constant Λ_UV,s"). For nonconstant Θ these are different conventions.

If s_min depends on the configuration, H_loc applies pointwise and gives S|_{LUV²} = (1/48π) Σ w tr 𝕀 ∫_{∂D} Λ² dA_G. Its first variation on a ball contains (ℓ²/12) Σ w tr 𝕀 δΛ²(p) + O(ℓ⁴), using 4π/48π = 1/12 and the cancellation of odd moments on the sphere.

- **ρ alone.** The G-volume per matrix state is √G(2π)²/ρ = (2π)²ρ (trace density (2π)⁻²|Pf Θ|⁻¹, appH L98-100; √G = ρ², C2). A limit that is a function of ρ alone is constant on δρ = 0 at first order.
- **The δ-contracted magnitude** (C3a, C3b). δ(½ΣΘ²) = 2(θ₁³F₁₂ + θ₂³F₃₄)·ε and δPf ∝ θ₁F₁₂ + θ₂F₃₄. On δρ = 0 this gives 2ε θ₁F₁₂(θ₁² − θ₂²) ≠ 0 off the isotropic locus.
- **Along the constant relative rescaling** (C3c-e): δPf = 0, δ(η-magnitude) = 2ε(θ₁² − θ₂²), and δ(G-magnitude) = −2ε(θ₁⁻² − θ₂⁻²).
- **Why this breaks stationarity.** The rescaling has constant δΘ, so 𝔍_(1) = Θ̄∂δΘ = 0. It also has constant δG, so the induced metric on Π stays flat and δA_G(∂D)|_V = 0 (item 256: geodesic balls are unchanged where 𝔍_(1) = 0). So with a limit that depends on the magnitude at fixed ρ, δS|_{LUV²} = (ℓ²/12)(...)·δΛ² ≠ 0 along a solution of the linearised equation. This is a counterexample to item 256's stationarity under that convention.
- **Teeth.** On the isotropic locus the variation vanishes (C3f); off it, it equals 12 at (θ₁, θ₂, F₁₂) = (2, 1, 1) (C3g).

Classification: established identities, together with a conditional consequence (under H_loc). This is a bounded no-go on the cutoff convention. It is relaxed by limits that depend on ρ alone.

### 6. Numerical evidence (2D transverse model; Σ = point)
`fem_cone.py` uses P1 FEM on a polar mesh of the n-cover of the unit disc, with coefficients pulled back to centroid base points, lumped ρ-mass and Dirichlet at R = 1. It computes C(s) = Tr_n − n Tr_1 for the operator −ρ⁻¹∂_i(ρG^{ij}∂_j). In this model ρ and G are independent, which is more general than √G = ρ².

**Results:**

- **V1.** Smooth ρ and G with no symmetry, minus the frozen-at-tip model on the same mesh: 0.00103 → 0.00716 for s = 0.004 → 0.032. The ratio d/s is roughly constant (0.26 → 0.22), so the remainder is O(s) and has no √s part.
- **V2.** Smooth odd data: O(s), tiny.
- **T1 (tooth).** Kink |y|: d/√s ≈ 0.069 → 0.060, so an O(√s) term. Linear in κ: the ratio is 1.97 / 1.95 in `fem_sweep.py`.
- **T2 (tooth).** Singular ρ = r: far from −1/8. `fem_convergence.py` extrapolates it to −0.00786 / −0.00978 at s = 0.008 / 0.032, against the Bessel–Poisson-summation value C_γ(2) = −0.01080. That value is −n Σ_{j≥1}[f̂(nj) − f̂(j)] with f̂(ξ) = −(a/πξ)K₁(2πaξ) and a = γ/2; it reproduces −0.125 as a → 0.
- **Calibration.** The flat and frozen anisotropic absolute values extrapolate (h → 0, linear in h, from NR = 44, 66, 88) to −0.12426 / −0.12488 (F0) and −0.12403 / −0.12498 (F1), against −1/8.
- **Off-default parameters.** n = 3 (V1 − F1 = O(s)); a second asymmetric family; κ = 0.5 and 1.
- **Lattice error.** The lattice error of the absolute value grows with n (n = 3 frozen −0.313 against −0.222). Every claim therefore uses same-mesh differences or extrapolation.

### 7. Consequence for item 256 and for the missing step
Under H_loc and H_Λ, item 256's premise holds for the doubled-replica entropy at order LUV². Within the class, fixed-volume stationarity of the LUV² term on small balls in all reflection planes is then equivalent to the linearised tree-level equation 𝔍_(1) = 0 (given decay), on δρ = 0 at first order about the constant block.

This is a conditional derivation of the area part of the missing step at LUV² order, in the Poisson-limit replica class. It does **not**:

- identify the replica entropy with the ass:EE entropy (Lorentzian diamonds of the emergent metric, the condensate vacuum, the matrix-algebra subsystem);
- derive ass:EE;
- treat the state/one-loop balance, the τ sector (δρ ≠ 0), nonconstant backgrounds, or second order.

### 8. Literature
- **Solodukhin2011** (in bib, key `Solodukhin2011`). I read eqs. (48)-(49), §3.5 (the rotational-symmetry caveat: without it, "extrinsic curvature contributions or even some curvature terms" appear, and these are subleading by (49)) and eqs. (69)-(70) in the body via pdftotext of arXiv:1104.3712. It supports the structural statement used in H_loc. It does not prove H_loc for kinked data or for the ρ-weighted operator.
- **Scout leads not used in the payload.**
  - Vassilevich hep-th/0306138, Fursaev hep-th/9405143 and Nesterov–Solodukhin: not needed, because the conjugation identity is derived directly.
  - Fliss–Frenkel–Hartnoll–Soni 2408.05274 and Karczmarek–Sabella-Garnier 1310.8345: these concern the matrix cut, which is not attempted. Not independently verified by me.
- **New BibTeX entries:** none.

## Claim classification

| Claim | Class |
|---|---|
| Tr ρ_D^n = cover of doubled chart branched on ∂D (no rotation symmetry) | standard construction; conditional on the Gaussian path-integral assumptions |
| e^{σ/2}O_s e^{−σ/2} = −∇²_G + E, ω = ½dσ flat, σ = −ln ρ | established identity (C1, C2) |
| Heat traces of O_s and −∇² + E agree on every cover (regular ρ) | established (unitary equivalence, form-domain preservation) |
| s⁻¹ coefficient = tr 𝕀 (1/12)(1/n − n) A_G(∂D)/(4π), for any smooth bounded D and regular background | conditional on H_loc (derivation by scaling + frozen model) |
| No s^{−1/2} term for smooth data | conditional on H_loc (no dimension-one scalar) |
| Odd data: s^{−1/2} term not excluded | conjecture-level observation, numerically supported in the 2D model; not computed |
| Edge and contact readings keep the A_G(∂D) form | conditional (electric centre and edge-operator symbol are inputs, as at L3749) |
| G-volume per state = (2π)²ρ | established identity |
| Eq.(LUV-def) magnitude varies on δρ = 0 off isotropy; rescaling counterexample | established identities; consequence conditional on H_loc |
| Item-256 equivalence without P_A | conditional on H_loc and H_Λ, plus ass:dictionary, ass:emergent-op, ass:lorentzian |
| Equality with the ass:EE entropy; matrix cut; coefficient value | unresolved |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex` only. This is one insertion; no existing text is replaced or removed.

**Anchor.** Insert immediately before the unique line `\paragraph{The interface-deformed cone operator (model classification; not closure).}` (PRE L2806, count 1). That places it directly after the item-256 paragraph "Small balls in a reflection plane: …" (PRE L2705), and the generator asserts exactly one `\paragraph{` between the two. The canonical splice keeps the blank-line join.

**References used.**

- Labels, all verified to exist: `ass:dictionary`, `ass:EE`, `ass:emergent-op`, `ass:lorentzian` and `eq:LUV-def` (ch03 L119).
- Citation: `Solodukhin2011` (in bib).
- The payload adds no new labels.

**Stale passages elsewhere:** none. The ch08 eq. (s-limits) / eq. (LUV-def) convention is not edited. The payload records its consequence inside the Problem B ledger only. If the author wants ch08 to state constancy of s_min, that is a separate scope edit, flagged below.

```latex
\paragraph{Locality of the \(\LUV^2\) term for bounded regions of the slice and the area premise for small balls (derivation within the class; not closure).}
The preceding paragraph takes as premise that the \(\LUV^2\) term of \(S_D\) for a smooth bounded region of a
reflection plane is the flat-cone coefficient times \(A_G(\partial D)\). Keep the Poisson limit, the Euclidean section,
the Gaussian order, one loop, the bosonic sectors with \(n_D=0\), \(\alpha=1\), and the reduced density matrix of the
paragraph on the Dirichlet-to-Neumann data, with a bounded region \(D\) of the slice \(\Pi\) with smooth boundary in
place of the wedge: the integral over the half-space \(x^2<0\) glued to its image under \(P\), or under the reflection
of the chart alone, or the transition matrix of \(\Psi_-\) and \(\Psi_+\). Since the Gaussian action is local in the
chart, \(\operatorname{Tr}\rho_D^n\) is the integral over the \(n\)-sheeted cover of the doubled chart, glued
cyclically across \(D\) and identically across the rest of \(\Pi\), branched along \(\partial D\), with every background
field pulled back. No rotation about \(\partial D\) and no modular flow is used.

\emph{Weight.} For the scalar operator \(\mathcal O_s=-\rho^{-1}\partial_\mu(\rho K^{\mu\nu}\partial_\nu\,\cdot\,)\) put
\(\sigma=\ln(\rho/\sqrt G)\), which is \(-\ln\rho\) since \(\sqrt G=\rho^2\). Multiplication by \(e^{\sigma/2}\) is
unitary from \(L^2(\rho\,\mathrm d^4x)\) to \(L^2(\sqrt G\,\mathrm d^4x)\), and
\[
  e^{\sigma/2}\,\mathcal O_s\,e^{-\sigma/2}=-\nabla_G^2+E,\qquad
  E=\tfrac12\nabla_G^2\sigma+\tfrac14\lvert\mathrm d\sigma\rvert_G^2
\]
(exact): the conjugation removes the connection \(\omega=\tfrac12\mathrm d\sigma\) of the paragraph on Presentation~A
in the Poisson limit, whose curvature vanishes, and \(E\) is the endomorphism recorded there. On the cover \(\sigma\) is
a pulled-back function, single-valued and smooth where \(\rho\) is regular, so the conjugation acts on every cover, and
\(\mathcal O_s\) and \(-\nabla_G^2+E\) have the same heat trace for every \(n\): the weight enters only through \(E\).
The ghost operator is \(-\mathcal O_s\), and the connection operator has the same principal part, with its fibre
connection and endomorphism, on an internal fibre glued without rotation.

\emph{Frozen tangent cone.} Assume that the relative heat trace
\(\operatorname{Tr}e^{-s\mathcal O}|_n-n\operatorname{Tr}e^{-s\mathcal O}|_1\) of each sector on this cover has an
asymptotic expansion in powers of \(s^{1/2}\) from \(s^{-1}\), with coefficients that are integrals over
\(\partial D\) of local expressions in the jets of the data at \(\partial D\), the structure of the expansion of the
entropy for a smooth closed entangling surface in Equations~(48)--(49) of~\cite{Solodukhin2011}. Under
\(x\mapsto\lambda x\), \(s\mapsto\lambda^2s\) the coefficient of \(s^{-1+j/2}\) is built from data of total dimension
\(j\). At \(j=0\) the only datum is the value of \(G\) on \(\partial D\), which the doubling leaves continuous. At
\(y\in\partial D\) the frozen model is the \(n\)-sheeted cover of \(\mathbb R^4\) with the constant metric \(G(y)\),
branched over the tangent plane of \(\partial D\), and a linear map carries it to the flat cone of angle \(2\pi n\)
times a plane, with area element \(\mathrm dA_G(y)\). Hence, for every smooth bounded \(D\) and every regular background,
\[
  \operatorname{Tr}e^{-s\mathcal O}\big|_n-n\operatorname{Tr}e^{-s\mathcal O}\big|_1
  =\operatorname{tr}\mathbb I\;\frac1{12}\Bigl(\frac1n-n\Bigr)\frac{A_G(\partial D)}{4\pi s}+O(s^{-1/2}),
\]
and with one constant proper-time limit per sector
\[
  S_D\big|_{\LUV^2}=\frac{A_G(\partial D)}{48\pi}\sum_sw_s\operatorname{tr}\mathbb I_s\,\Lambda_{\mathrm{UV},s}^2 ,
\]
the coefficient of the paragraph on the replica cone coefficient. The connections, \(E\), the gradients of \(\rho\), the
extrinsic curvature of \(\partial D\), the curvature of \(G\) and any lack of symmetry of the background about
\(\partial D\) are data of dimension at least one and do not enter this term. For data smooth across \(\Pi\) there is no
scalar of dimension one, the extrinsic curvature entering only through even powers, so the term in \(s^{-1/2}\) is
absent. A part of the data odd under the reflection gives the doubled data a kink on \(\Pi\), whose normal is a
preferred direction; a term in \(s^{-1/2}\), of order \(\LUV\) in \(S_D\) and supported on \(\partial D\), is then
not excluded, and it is not computed here. A finite-element evaluation on the cover of a disc, for \(n=2,3\) and for
\(\rho\) and \(G\) without any symmetry about the branch point, gives a relative trace that tends to its frozen value
with a remainder of order \(s\); a kink \(\lvert x^2\rvert\) in the data leaves a remainder of order \(s^{1/2}\),
linear in its strength; and the weight \(\rho=r\), singular at the branch point, gives the value \(-0.0108\) at
\(n=2\) in place of \(-\tfrac18\), so the regularity of \(\rho\) at \(\partial D\) is used.

\emph{Gauge sector.} For the region \(D\) the Gauss generator of the paragraph on locality of the coupling on the
replica cover has a boundary term on \(\partial D\) that depends on \(\lambda|_{\partial D}\) only. If the algebra is
taken with the electric centre, the edge sector of that paragraph contributes its unit \(-1\) through an edge operator
with the principal symbol of the Laplacian of \(G\) restricted to \(\partial D\), whose heat trace on the closed
surface \(\partial D\) begins with \(A_G(\partial D)/(4\pi s)\); a contact term \(Q_sR_G\) continued with its conical
delta adds \(-(1-n)\operatorname{tr}Q_s\,A_G(\partial D)/(4\pi s)\). Each reading changes the constant that multiplies
\(A_G(\partial D)\), not the form of the term.

\emph{Proper-time limits.} If the limits depend on the configuration, the frozen model at \(y\) carries their values at
\(y\), and the \(\LUV^2\) term is
\[
  \frac1{48\pi}\sum_sw_s\operatorname{tr}\mathbb I_s\int_{\partial D}\Lambda_{\mathrm{UV},s}^2\,\mathrm dA_G .
\]
On a ball of radius \(\ell\) about \(p\) its first variation contains
\[
  \tfrac{\ell^2}{12}\sum_sw_s\operatorname{tr}\mathbb I_s\,\delta\Lambda_{\mathrm{UV},s}^2(p)+O(\ell^4),
\]
of lower order in \(\ell\) than the area change of the preceding paragraph. The \(G\)-volume per matrix state, \((2\pi)^2\rho\), depends
on \(\rho\) alone, and a limit that depends on \(\rho\) alone does not vary on \(\delta\rho=0\). The magnitude of
Equation~\eqref{eq:LUV-def} depends on \(\Theta\) otherwise: with indices contracted by \(\delta\), its square changes
at first order on \(\delta\rho=0\) about the constant block by \(2\varepsilon\,\theta_1F_{12}(\theta_1^2-\theta_2^2)\),
and along the constant relative rescaling \(\theta_1\mapsto\theta_1(1+\varepsilon)\),
\(\theta_2\mapsto\theta_2(1-\varepsilon)\), which keeps \(\rho\) at first order, by
\(2\varepsilon(\theta_1^2-\theta_2^2)\). Off the isotropic locus, a limit that depends on that magnitude at fixed \(\rho\) therefore makes the
\(\LUV^2\) term vary along a direction that solves the linearised tree-level equation and leaves the area at fixed
volume unchanged.

Under these hypotheses, with constant proper-time limits or limits that depend on \(\rho\) alone, the premise of the
preceding paragraph holds for the replica entropy of this reduced density matrix at order \(\LUV^2\), with the local
expansion assumed above in its place. On \(\delta\rho=0\) at first order about the constant block, the fixed-volume
stationarity of that term on small balls of reflection planes then follows from the linearised tree-level equation and,
over all reflection planes and points and for \(\mathfrak J_{(1)}\) vanishing at infinity, implies it. These statements
are for the Poisson limit, the Euclidean section, the Gaussian order, one loop, the bosonic sectors with \(n_D=0\),
\(\alpha=1\), regular backgrounds, the doubled reduced density matrix, integer \(n\) with the continuation used for the
commutative cone, and the \(\LUV^2\) term. The region is a region of the chart of the Poisson limit, which uses
Assumption~\ref{ass:dictionary}; its identification with a diamond of Assumption~\ref{ass:EE}, like that of \(G\) with
the emergent metric, uses Assumption~\ref{ass:emergent-op}, and the reading of \(\Pi\) as a time slice uses
Assumption~\ref{ass:lorentzian}. They do not prove the local expansion, do not identify this replica entropy with the
entropy of Assumption~\ref{ass:EE}, do not construct a bounded-region subsystem of the matrix algebra, and do not
derive the electric centre, the proper-time limits or the value of the coefficient, which depends on Problem~F. They do
not treat Moyal corrections at the cutoff, the order-\(\LUV\) term of the odd part, the logarithmic and finite terms,
Dirac fields or second order, and they do not derive Assumption~\ref{ass:EE}.
Problem~B remains open and PROGRAMME CONDITIONAL.
```

The authoritative bytes are `payload_r1_crlf.tex` (the LF source `payload_src_r1.tex` normalised to CRLF by the kit). The block above is that source, verbatim.

## Verification scripts

All scripts are in `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\257-b-pa-locality\`. The `.out` files are saved outputs.

| Script | Checks | Re-run | Expected invariant |
|---|---|---|---|
| `verify_identities.py` | C1a-d (weight → Laplace type, ω = ½dσ flat, conjugation; 2D general metric, 4D diagonal); C2 (det Θ = Pf², det G⁻¹ = Pf⁴, G-volume per state (2π)²ρ); C3a-g (cutoff magnitudes on δρ = 0, rescaling; teeth: isotropic → 0, off-isotropic = 12) | `cd proposals/257-b-pa-locality && python verify_identities.py` | `ALL PASS`; `C3b on delta rho = 0: delta(eta-magnitude) = 2*F12*theta1*(theta1 - theta2)*(theta1 + theta2)`; `C3g ... = 12` |
| `fem_cone.py` | n = 2 FEM: V1 − F1 O(s); V2 O(s); tooth T1 kink O(√s); tooth T2 singular ρ; F1 ≈ F0 same mesh | `python fem_cone.py` (~20 s) | `V1 - F1 ... /s: [0.259 0.242 0.231 0.224]`; `T1 - F0 ... /sqrt(s): [0.069 0.066 0.063 0.06 ]`; `Bessel prediction C_gamma(2) = -0.01080`; `ALL PASS` |
| `fem_convergence.py` | h → 0 extrapolation of absolute values from NR = 44, 66, 88 | `python fem_convergence.py` (~2 min) | F0 → −0.12426 / −0.12488; F1 → −0.12403 / −0.12498; T2 → −0.00786 / −0.00978 (target −0.01080); `ALL PASS` |
| `fem_sweep.py` | off-default parameters: n = 3, kink κ = 0.5 / 1 linearity, second asymmetric family | `python fem_sweep.py` (~1 min) | `n=3 V1-F1 /s: [0.511 0.448]`; `ratio: [1.974 1.949]`; `ALL PASS` |
| `check_quoted_257.py` | every number and closed form quoted in the payload is found in a saved output; control with a perturbed quote | `python check_quoted_257.py` | 11 OK, `CTRL-FIRED`, `ALL PASS` |
| `gen_payload_257.py` | PRE pin, anchor uniqueness and adjacency to item 256, kit guards with all positive controls, extra guards (backslash survival, quoted decimals = {−0.0108}, 13 required tokens, forbidden words) each with a positive control, POST by slicing, label / Status counts | from repo root: `python proposals/257-b-pa-locality/gen_payload_257.py` | lines below |

**Generator output** (`gen_output_r1.txt`): `payload guards: CLEAN`; `CTRL-FIRED` for all 23 kit controls (bom, bare-lf, bare-cr, control-byte, double-blank, trailing-ws, label, display-balance, inline-balance, brace-balance, long-inline, non-ascii, start, closer, closer-count, closure-claim, process-language, cite, new-label, escape-tail, inline-split, double-backslash-cmd, orphan-name); `extra guards: CLEAN`; `XCTRL-FIRED` backslash-survival, quoted-decimals, missing:…, forbidden:P_A. The splice lines are:

```
PRE   sha1 9cc220aa4c961c1c066ee8fdd0978850ecbeb43c  1441707 B
INS   sha1 6d8bc053a4b6d96048d65077f5453efbd948e0ac  9007 B  CRLF=99
POST  sha1 94a5260cd306c006fb66c98dc545cea67a3f4239  1450714 B
anchor PRE line 2806, POST line 2905
payload POST lines 2806-2904
labels / Status / Priority / Completion counts unchanged: 17 / 11 / 11 / 11
```

**Compile certificate** (`cert_257_r1_output.txt`), run as `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/257-b-pa-locality/appH-spliced-r1.tex --probe "Locality of the"`:

```
94a5260cd306c006fb66c98dc545cea67a3f4239 chapters/appH-microscopic-proofs.tex (1450714 B)
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 603 pages
CERT PASS
```

**Citecheck:** no new BibTeX entry, so not applicable. `Solodukhin2011` is already in `bib/namcg.bib`.

**Script hashes** (sha1):

- verify_identities.py 0f7c89ad…
- fem_cone.py cf6a1a89…
- fem_convergence.py e2481835…
- fem_sweep.py 1466d4b9…
- check_quoted_257.py 8f10bd5b…
- gen_payload_257.py 49aa7129…
- payload_src_r1.tex 96addaae…

## Decisions Taken

1. **Headline: the locality lemma, not the cut sector.** The locality lemma (positive and derivation-grade under H_loc) leads; the relational/rank-M cut (scout T2) is not attempted. Reason: T2 has a real no-go risk (KSG), requires a new subsystem definition, and is the existing edge B.relational-wedge. Locality is the ungated piece that turns item 256 into a derivation within the class.
2. **H_loc stated as a hypothesis, not proved or imported as a theorem.** Solodukhin (48)-(49) is cited only for the structure. Alternative rejected: claiming a theorem for kinked data, which I could not verify.
3. **No reliance on the scout's "ρ = c√G on δρ = 0" route.** The exact conjugation removes the drift for every regular ρ, which is stronger, and ρ = c√G holds only for constant ρ.
4. **Scout T4 reading rejected** for the fixed-state replica (see Research §4). The pulled-back operator carries no conical delta. Contact and edge readings change only the constant.
5. **Cutoff fork recorded in the B ledger, not in ch08.** Editing ch08 eq. (s-limits) would be a scope edit of the heat-kernel chapter, and is flagged for the author below. The B paragraph records the consequence and the relaxation (limits depending on ρ alone).
6. **No new citation.** FFHS and KSG would bear only on the cut sector, which is not attempted.

## Milestone assessment

Routine conditional sub-lemma. The gatekeeper may weigh M1 (partial): the area premise P_A of item 256 is now derived at order LUV² for the doubled-replica entropy, under the standard local heat-kernel expansion H_loc and the cutoff condition H_Λ. However, the missing step still requires identifying that replica entropy with the ass:EE entropy and a matrix-algebra subsystem, and ass:EE itself is not derived. I do not claim BREAKTHROUGH.

## Status-label recommendation

The current critical-path list, re-derived from ch17 L700-712 and the appH ledger labels, is A, B, C, D1, E, F, G-derived and N. Affected labels: none. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Author decision needed

None is required for this payload. One optional scope question is flagged for later; it changes no label. Ch08 eq. (s-limits) ties s_min to the Θ-magnitude of eq. (LUV-def), while the appH replica paragraphs use constant limits. The finding above shows that, for the small-ball stationarity route, the limit must be constant or a function of ρ alone on δρ = 0. Whether ch08 should state that convention is a scope edit of Chapter 8, which I have not made.

## Remaining open step

Ranked derivation-first:

1. **The cut sector.** Construct a bounded-region subsystem of the matrix algebra (relational / spectral projector; this is B.relational-wedge extended to closed ∂D). Show that its entropy at order LUV² equals the replica entropy here, within the window LUV⁻¹ ≪ ℓ ≪ curvature length. KSG-type extensivity below the nonlocality scale is the known constraint. This would close the "equality with the matrix entropy" half.
2. **The state term / one-loop balance** (H6 of review-256-r2). The sourced form (4π/15)ℓ⁴∂₁s¹ needs a compensating first-order state change.
3. **A proof of H_loc** for the doubled (kinked) data, plus the coefficient of the s^{−1/2} term for odd data. FEM indicates about 0.065√s per unit kink in the 2D model; this term is nonzero.
4. **Fixing the proper-time limits from the matrix theory.** This is F/N-gated: a cell-count cutoff that depends only on ρ is the candidate that keeps P_A.
5. **Equality with the ass:EE entropy** in the Lorentzian section. This is E-gated and is ass:EE itself.
6. Covariant extension about nonconstant backgrounds (H3), and second order.

## Special instructions for the gatekeeper

- **Re-derive** C1, by hand or by re-running: the sign of E and the conjugation direction. Also re-derive the entropy normalisation (1 − n∂_n)(1/n − n) = 2, which gives 1/(48π).
- **Do not let the payload be read as proving H_loc.** It says "Assume that…" and "They do not prove the local expansion".
- **Check the rescaling counterexample's two facts:** 𝔍_(1) = 0 (constant δΘ) and δA_G(∂D)|_V = 0 (constant δG on Π).
- **Check that "limit that depends on that magnitude at fixed ρ" is not overstated.** The magnitude's exact functional role in s_min (eq. LUV-def is a "∼" statement) is not fixed by the manuscript. The claim is conditional on s_min depending on it at fixed ρ.
- **FEM:** absolute values carry O(h) tip lattice error that grows with n. Only same-mesh differences and h-extrapolations are claimed. Run `fem_sweep.py` for off-default n and κ.
- **What must not be asserted:** that P_A or ass:EE is derived for the matrix theory, that the coefficient value is fixed, or any label change.
- **3(c) is not triggered.** No definition, assumption, scope statement or status passage is changed; this is one new conditional paragraph in the B ledger.
