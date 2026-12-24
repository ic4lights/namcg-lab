# Proposal 277-b-dirac-curved-boundary, round 1

## Result

The covariant less-singular Dirac extension exists for every smooth closed boundary ∂D ⊂ Π at the constant block, and the item-275 first-order formula carries over to such boundaries. The item-273 balls are a special case.

**(R1) Fermi-tube structure (exact).** In Fermi coordinates about Σ = ∂D ⊂ Π, the flat Dirac operator has a fixed form once three things are done:
- the spinors are rotated to the adapted frame (e_⊥, ν, e_3, e_4), which is constant along the normal planes;
- the half-density J^{1/2} is applied, with J = det(1 − u²𝔨);
- the result is read in the measure d²u dA_𝔥.

The operator is then

  K = K_N + K_Σ + W,  W = γ^α[u²𝔨(1−u²𝔨)^{-1}]_α^β ∇_β − ½ γ^α[(1−u²𝔨)^{-1}]_α^β ∂_β ln J.

Properties:
- The normal block is exactly K_N = γ¹∂_{u¹} + γ²∂_{u²}. The extrinsic part of the spin connection cancels against the half-density, so there is no normal-plane shear. The item-274 C9 mechanism therefore does not arise.
- W is skew-symmetric, has no normal derivative, and its coefficients vanish at u = 0.
- Every coefficient matrix commutes with γ¹γ².
- Under T: u ↦ −u, lifted by γ¹γ², the operator K_N + K_Σ is invariant and the part of W odd in u² is T-odd.

**(R2) Existence of the extension (proved).** Let K_prod = K_N + K_Σ act on ℝ²×Σ with the twist, and take the less-singular extension of K_N on each eigenspace of K_Σ².
- K_prod is skew-adjoint, with ‖K_prod w‖² = ‖K_N w‖² + ‖K_Σ w‖².
- Its domain is local: it is kept by multiplication by base-smooth functions.
- ‖χW w‖ ≤ (κδ/(1−κδ))‖K_prod w‖ + C‖w‖.
- For κδ < ½, Kato–Rellich and a gluing lemma give a skew-adjoint global operator. It does not depend on the cut-off or on δ, and it has unit propagation speed.
- At each y its domain is the less-singular domain of the frozen model at y, which is the item-274/275 covariant edge condition.

**(R3) Constant-block coefficient (derived; trace-norm estimates outlined).**

  T_n(s) := Tr e^{-sO_f}|_n − n Tr e^{-sO_f}|_1 = (n²−1)/(6n) · A_G(∂D)/(4πs) + O(1),

with no s^{-1/2} term and no s^{-1} ln s term.

**(R4) First variation about the constant block (derived; trace-norm estimates outlined).** For first-order frame, weight and connection data, the item-275 straightening U_ε is built in the Fermi tube and cut off there.
- The covariant extension U_ε^{-1}Dom(K) exists at small amplitude.
- For data smooth on the base,

  dT_n/dε = (n²−1)/(6n) · δA_G(∂D)/(4πs) + O(1).

- For the doubled data with L = 1 − 2N̂N̂ᵀ the remainder is O(s^{-1/2}).

**Effect on item 273.** For the item-273 balls, at first order about the constant block, this supplies the n_D > 0 premise of the Adler–Zee paragraph (appH L3820–3821). The extension is constructed and the local expansion (H_loc) is not used.

**What is not established:**
- The trace-norm localisation and the uniform Duhamel-insertion bounds (Lemma U below) are standard arguments from finite propagation speed and local trace ideals. I outline them; I do not write them out in full.
- No numerical evaluation of a curved-Σ Dirac heat trace was done.
- Problem B stays OPEN.

## Target and status

- **Problem.** B. Ledger label (appH L2203–2206, verbatim): "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL."
  - ch17 L123–124: "CRITICAL PATH; OPEN."
  - The ch17 completion criterion (L695–735) lists A, B, C, D1, E, F, G-derived and N as critical path, consistent with CLAUDE.md. I found no discrepancy.
- **Original target (Missing step, appH L2225–2234).** Derive δS_D = 0 from the microscopic dynamics, together with the area contribution and its relation to the emergent metric.
  - This package does not address stationarity.
  - It supplies a premise used by the item-273 chain: the Dirac-sector area coefficient on the item-273 balls at first order about the constant block.
- **Edge.** `B.dirac-ext.constant-block-curved-closed-boundary-tube-straightening` (frontier chain 3, rank 8). Its source is proposals/275-b-dirac-ext-domain-variation/review-r1.md, "Remaining avenues, ranked" item 1.
- **Sub-targets and their sources:**
  - item-273 L3820–3821: "For n_D>0 this also takes the local expansion for bounded regions of the slice, recorded for the bosonic sectors, to hold for the Dirac sectors with the antiperiodic gluing, which is not derived here."
  - item-274 closer L3961–3962: "They do not prove the local expansion or the existence of the extension on a nonconstant background".
  - item-275 closer L4051–4055: "They do not treat a surface ∂D curved at the constant block, such as the boundaries of the balls …".
- **Dependencies.** The setting is the item-257 bounded-region replica (appH L2806–2911) with item-274 Dirac content (L3857–3967). The extension and edge estimate come from item 275 (L3969–4061). The scalar constant-block analogue is items 259–261 (L3015–3283).
  - Upstream gating: ch17 states that B is DERIVED only after A, which does not affect this sub-lemma.
- **Classification.** PROGRAMME-CONDITIONAL. It uses ass:dictionary, ass:emergent-op and ass:lorentzian, as the item-274/275 paragraphs do. Inside that class, R1 and R2 are DERIVED; R3 and R4 are DERIVED with outlined trace-norm estimates.

## Source reading

Digest plus targeted reads; this is not a full scan.
- `make_digest.py --check` printed DIGEST CURRENT. The tree is permanently dirty from the uncommitted integrations 266–276, so I read the working-tree files directly.
- Live PRE re-hashed: appH sha1 0c4fe5b56f89299d0db2ec70bf1366f1cf1bf086, 1,558,052 B.
- Read in full:
  - appH L2195–2240 (sec:status-B ledger label and Missing step);
  - appH L2806–2911 (item 257);
  - appH L3015–3283 (constant block closed Σ, first order, remainder; items 259–261);
  - appH L3768–4067 (item 273 Adler–Zee, item 274 Dirac, item 275, anchor);
  - ch17 L118–140 (Problem B) and L695–735 (completion criterion);
  - ledger blocks ## 273–276;
  - proposals/275 review-r1.md and make_payload_r1.py;
  - frontier.yaml for the edge and its recommendation.
- `label_index.py` was run for ass:dictionary, ass:emergent-op, ass:lorentzian and ass:EE. All are defined (ch03:346, ch08:288, ch04:328, ch06:71) and are already used in the neighbouring item-274/275 closers.
- No 3(a) scan is owed at ordinal 191, and 3(c) does not apply: the payload is one conditional appH paragraph and changes no definition, assumption, scope or status passage.

## Research and reasoning

### 0. Setting

**Coordinates and data.** At the constant block a linear map carries G to δ and Π to a hyperplane. D ⊂ Π is bounded with smooth boundary Σ (one or more closed components). κ := max|principal curvature| and δ_Σ is the reach.

**Fields and twists.** The Dirac fields are those of item 274 (Yukawa dropped; ρ constant at the constant block, so the ρ^{-1/2} conjugation is trivial). K = γ^a∂_a with γ^a hermitian, K skew, and O_f = −K².
- The antiperiodic n-sheeted cover diagonalises into n copies K_{a_k}, each a flat Dirac operator on ℝ⁴ with the jump e^{2πia_k} across D, i.e. a flat U(1) holonomy around Σ.
- The twists are a_k = k/n, |a_k| < ½ (k ∈ ℤ for n odd, k ∈ ℤ+½ for n even).
- Then T_n(s) = Σ_k Tr(e^{sK_{a_k}²} − e^{sK_0²}).

**Readings.** At the constant block the data are constant, so the doubled reading, the transition-matrix reading and the L_0 reading coincide. The pairing questions of item 274 enter only at first order, in R4.

### 1. Lemma 1 (Fermi tube; exact)

F(y,u) = y + u¹e_⊥ + u²ν(y), with |u| < δ ≤ δ_Σ.

**Metric and frame.**
- ∂_{u¹}F = e_⊥, ∂_{u²}F = ν and ∂_aF = (1 − u²𝔨)∂_aY. The metric is therefore du² + 𝔥(𝓛·,𝓛·) with 𝓛 = 1 − u²𝔨. This is appH L3031 with 𝔨 = 𝔥^{-1}K₂ (K₂ the second fundamental form there).
- The tangent space of the level set at (y,u) is T_yΣ as a subspace of ℝ⁴. The orthonormal frame E = (e_⊥, ν(y), e_3(y), e_4(y)) is therefore constant along each normal plane: its Euclidean components depend on y only.
- Hence the spin connection ω_μ = ¼⟨∂_μE_B, E_C⟩γ^Bγ^C has ω_u = 0, and ω_a is u-independent.

**Dirac operator.** With E_α^a = [(1−u²𝔨)^{-1}]_α^β e_β^a:

  K = γ¹∂_{u¹} + γ²∂_{u²} + γ^α E_α^a(∂_a + ω_a).

- Split ω_a into the intrinsic part (bivector γ³γ⁴) and the extrinsic part (bivectors γ²γ^β).
- The extrinsic part gives ½Σ_{αβ}M_{αβ}γ^αγ²γ^β with M = (1−u²𝔨)^{-1}𝔨 symmetric. This equals ±½γ² tr M.
- Conjugation by J^{1/2}, J = det(1 − u²𝔨), adds −½γ²∂_{u²} ln J = +½γ² tr M from the normal derivative, plus the tangential term −½γ^αE_α^a∂_a ln J.
- Skewness forces the two γ²-terms to cancel, because γ²·(real function) is hermitian. The script confirms the cancellation with the signs fixed by an explicit spin lift (F9).

**Result.** Hence (R1)

  J^{1/2}KJ^{-1/2} = K_N + K_Σ + W,  W = γ^α[(1−u²𝔨)^{-1} − 1]_α^β∇_β − ½γ^α[(1−u²𝔨)^{-1}]_α^β∂_β ln J,

with ∇ the spin connection of (Σ,𝔥) and K_Σ = γ^α∇_α.

**Properties of W.**
- Formal skewness on L²(d²u dA_𝔥) is automatic: the map is unitary and K is formally skew.
- W contains no ∂_u.
- Its coefficients are O(|u|): [(1−u²𝔨)^{-1} − 1] = u²𝔨 + (u²)²𝔨² + …, and ∂_β ln J = −u² tr ∇_β𝔨 + O((u²)²).

**Clifford structure and the symmetry T.** Use γ¹ = σ₁⊗1, γ² = σ₂⊗1 and γ^α = σ₃⊗τ^{α−2}. Then K_Σ = σ₃⊗D_Σ, with D_Σ the Dirac operator of Σ on S_Σ.
- All tangential and order-zero coefficient matrices commute with γ¹γ² = iσ₃⊗1, while γ¹ and γ² anticommute with it.
- With (Tw)(u,y) = γ¹γ²w(−u,y), the operators K_N and K_Σ are T-invariant.
- T(u²)ⁿT^{-1} = (−u²)ⁿ, so W = W_odd + W_even with T W_odd T^{-1} = −W_odd.
- W_even = O((u²)²): its coefficients are κ²|u|² on ∇ and κ|∇𝔨||u|² on the order-zero term.

**Check.** `fermi_dirac.py` verifies all of this in exact rational arithmetic (F0–F9) on surfaces of revolution with an arbitrary profile. β', β'', β''' and ρ are free symbols, so the surface is non-umbilic, and the round sphere is the special case F8. Three teeth fire:
- half-density exponent ¼ breaks skewness;
- dropping the spin connection breaks skewness;
- a non-conformal normal map u² → (1+σ)u² gives C^{u²} = γ²/(1+σ).

### 2. Lemma 2 (product operator)

**Definition.** H = L²(ℝ², ℂ²)_a ⊗ L²(Σ, S_Σ), twisted in ℝ². K_N^{ls} is the skew-adjoint 2D twisted Dirac operator with the less-singular extension: D_min plus the span of χ₀Φ per spinor label, Φ = (0, z̄^{-a}) for a > 0 (P7). D_Σ has discrete spectrum iμ_j with orthonormal eigenspinors φ_j.

Dom(K_prod) = {w = Σ_j w_j⊗φ_j : w_j ∈ Dom(K_N^{ls}), Σ_j(‖K_N w_j‖² + μ_j²‖w_j‖²) < ∞}.

On each sector, K_j = K_N^{ls} + iμ_jσ₃.

**Skew-adjointness and the norm identity.**
- σ₃ preserves Dom(K_N^{ls}): the singular functions are σ₃-eigenvectors and D_min is preserved by constant matrices.
- σ₃ anticommutes with K_N on that domain.
- Therefore Re⟨K_N w, iμσ₃w⟩ = 0 (X := ⟨K_N w, σ₃w⟩ is real because K_N is skew and σ₃ hermitian and anticommuting). This gives ‖K_j w‖² = ‖K_N w‖² + μ_j²‖w‖².
- K_j is skew-adjoint, being a bounded skew perturbation, and the direct sum is skew-adjoint.
- K_prod² = K_N²⊗1 + 1⊗D_Σ², so e^{sK_prod²} = e^{sK_N²}⊗e^{sD_Σ²}.

**Locality.** For φ ∈ C_b^∞(ℝ²×Σ) (smooth on the base, single-valued), φDom ⊂ Dom and K_prod(φw) = φK_prod w + c(dφ)w.
- *Core.* C := C_c^∞((ℝ²∖0)×Σ) + span{χ₀Φ⊗f : f ∈ C^∞(Σ)} is a core. In each j-sector it contains a core of K_N^{ls}, the graph norms are equivalent sector by sector, and finite sums are dense.
- *Smooth coefficient part.* For w = χ₀Φ⊗f, write φw = χ₀Φ⊗(φ(·,0)f) + ψ with ψ := (φ(y,u) − φ(y,0))χ₀Φ f.
  - The first term is in Dom: expand φ(·,0)f in eigenspinors; the coefficients decay rapidly, so the partial sums converge in graph norm.
  - ψ is smooth off u = 0, with |ψ| ≲ r^{1−|a|} and |∇ψ| ≲ r^{-|a|}. It lies in the H¹_A-closure of C_c^∞((ℝ²∖0)×Σ): cutting off at radius ε costs ‖ψ∇η_ε‖ ≲ ε^{1−|a|} → 0, since ‖∇η_ε‖_{L²(ℝ²)} = O(1). That closure is contained in Dom by closedness.
  - The commutator identity holds distributionally off u = 0, with both sides in L².
- *Extension.* Closedness extends both statements from the core to all of Dom.

**Edge and tangential estimates.**
- On each sector, ‖χr∇_u w‖ ≤ C(‖K_N w‖ + ‖w‖) (item 275, L3999–4005, re-derived in review-275).
- With ‖K_N w‖ ≤ ‖K_prod w‖ this gives the edge estimate for K_prod.
- Lichnerowicz on Σ: −D_Σ² = ∇*∇ + R_Σ/4, so ‖∇w‖ ≤ ‖D_Σ w‖ + c_Σ‖w‖ with c_Σ² = max(0, −min R_Σ)/4. On S², ∇*∇ = (m² − ½)/ℓ² ≥ 0 (P4).

### 3. Lemma 3 (tube operator; Kato–Rellich)

**Cut-off and bound.** Let χ = χ(|u|) with χ = 1 for |u| ≤ 5δ/6 and χ = 0 for |u| ≥ δ. On the support, sup|(1−u²𝔨)^{-1} − 1| ≤ κδ/(1−κδ) (F8b). Hence

  ‖χW w‖ ≤ (κδ/(1−κδ))‖∇w‖ + C‖w‖ ≤ (κδ/(1−κδ))‖K_prod w‖ + C'‖w‖.

The constant κδ/(1−κδ) is < 1 iff κδ < ½.

**Symmetry of χW on Dom(K_prod).** W is formally skew and has no ∂_u, and χ depends on |u| only, so χW is formally skew. On Dom(K_prod) the integration by parts is in y alone, at a.e. u. This is legitimate because w(·,u) ∈ H¹(Σ) for a.e. u, which follows from Σμ_j²‖w_j‖² < ∞.

**Conclusion.** Kato–Rellich, applied to iK, shows that K_T := K_prod + χW is skew-adjoint on Dom(K_prod) with an equivalent graph norm. K_T is local, since it is a sum of K_prod and a local K_prod-bounded operator.

### 4. Proposition 1 (global extension; proved)

**Definition.** Fix a second cut-off χ₁(|u|) with χ₁ = 1 for |u| ≤ δ/3 and χ₁ = 0 for |u| ≥ 2δ/3. Ψ is the unitary map of Lemma 1. Define

  Dom(K_a^{ls}) := {w ∈ L² : Ψ(χ₁w) ∈ Dom(K_prod), (1−χ₁)w ∈ H¹_A},
  K_a^{ls}w := Ψ^{-1}K_TΨ(χ₁w) + K((1−χ₁)w).

The two pieces agree on overlaps, because K_T = ΨKΨ^{-1} where χ = 1.

**Skew-symmetry.** Write w = w₁ + w₂ with w₁ = χ₁w and w₂ = (1−χ₁)w.
- Take χ' = 1 on supp χ₁, supported in |u| < 5δ/6. Then ⟨Kw₁, v⟩ = ⟨K_TΨw₁, Ψχ'v⟩ = −⟨Ψw₁, K_TΨχ'v⟩ = −⟨w₁, χ'Kv + c(dχ')v⟩ = −⟨w₁, Kv⟩. Here Ψ(χ'v) ∈ Dom(K_T): χ'χ₁v is handled by locality, and χ'(1−χ₁)v is H¹ with compact support off u = 0, hence in H_min.
- Take χ'' = 1 near Σ with support in |u| < δ/4. Then ⟨Kw₂, v⟩ = −⟨w₂, Kv⟩ by H¹ integration by parts against (1−χ'')v ∈ H¹. Interior regularity of K_T off u = 0 is standard (Friedrichs mollifiers).

**Self-adjointness.** Let v ∈ Dom(K_a*).
- For g ∈ Dom(K_T), ⟨Ψ(χ₁v), K_T g⟩ = ⟨v, K_a(Ψ^{-1}χ₁g)⟩ − ⟨v, Ψ^{-1}c(dχ₁)g⟩, which is bounded by C‖g‖. Hence Ψ(χ₁v) ∈ Dom(K_T*) = Dom(K_T).
- K((1−χ₁)v) ∈ L² distributionally, and (1−χ₁)v vanishes near Σ. The Weitzenböck identity for the flat twisted connection (K² = Δ_A) gives (1−χ₁)v ∈ H¹_A, by mollification and a cut-off at infinity.
- So v ∈ Dom(K_a^{ls}), and K_a^{ls} is skew-adjoint.

**Independence of the choices.** K_T has domain Dom(K_prod) for every admissible δ and χ (Lemma 3). The global domain is therefore {w : Ψ(χ₁w) ∈ Dom(K_prod), (1−χ₁)w ∈ H¹}, and this is independent of χ₁ by locality. Smaller δ gives the same set.

**Unit propagation speed (energy estimate).** Let φ be smooth with |dφ| ≤ 1, let g be smooth and non-decreasing with g = 0 on (−∞,0], let w(t) = e^{tK}w₀, and set E(t) = ⟨w, g(φ−t)w⟩. Then

  E' = −⟨w, g'(φ−t)(1 + c(dφ))w⟩ ≤ 0,

since c(dφ) is hermitian with norm ≤ 1. If supp w₀ ⊂ {φ ≤ 0}, then E ≡ 0, so supp w(t) ⊂ {φ ≤ t}. This uses only the locality of the domain and the commutator [K,φ] = c(dφ).

**Covariance.** At each y the singular functions are those of K_N in the orthonormal Fermi normal coordinates. This is the less-singular extension of the frozen model of G(y), which is the definition used in item 274 (L3898–3900) and item 275 (L3995–3997).
- The non-conformal normal maps of C9 do not occur, because the normal block is exactly K_N.
- Rotations of the normal frame and the choice of tangential frame keep the domain (C9's conformal maps).
- Cross-check of the domain choice: a Möbius map carries a round sphere to a plane and is conformal on the normal planes, so by C9 it preserves the less-singular domain. It is not used for the heat trace (see Decisions).

**Relation to the cover.** The direct sum over k of the K_{a_k}^{ls} is unitarily equivalent to the Dirac operator on the n-sheeted cover with the antiperiodic gluing and the less-singular extension. The diagonalisation of the cyclic shift is local and commutes with K and with the domain condition.

### 5. Localisation lemmas (outlined)

**Lemma L (localisation).** Hypotheses:
- K₁ and K₂ are skew-adjoint, local, and have unit speed.
- They coincide on functions supported in U, up to a unitary multiplication G (a gauge phase, or the identity).
- φ and φ' are bounded, with dist(supp φ ∪ supp φ', ∁U) ≥ d.

Then, for f(λ) = λ^j e^{-sλ²} (j ≤ 2) and s ≤ 1,

  ‖φ[f(iK₁) − Gf(iK₂)G^{-1}]φ'‖₁ ≤ C_N s^{-N}e^{-d²/(16s)}.

Proof outline:
- *Finite propagation.* Write f = f_d + g_d, where f̂_d = f̂·ψ(t/d) has support in |t| < d. Finite propagation and uniqueness of the unitary group give φf_d(iK₁)φ' = φGf_d(iK₂)G^{-1}φ' exactly.
- *Tail.* sup_λ(1+λ²)^N|g_d(λ)| ≤ C_N s^{-N}e^{-d²/(16s)}, from the L¹ norms of ∂_t^{2N}[f̂(1−ψ(t/d))].
- *Local trace class.* φ(1−K)^{-N} is trace class for N ≥ 6:
  - Graph-norm equivalence with K_prod (Lemma 3) together with commutator expansions over nested cut-offs reduces this to φ(1−K_prod)^{-1} ∈ S_6.
  - Next, (φ(1−K_prod)^{-1})(·)* = φ(1+O_prod)^{-1}φ.
  - Araki–Lieb–Thirring gives Tr(φ(1+O)^{-1}φ)³ ≤ Tr(φ³(1+O)^{-3}φ³) = ∫φ⁶ Γ(3)^{-1}∫t²e^{-t}e^{-tO_prod}(x,x) dt dx < ∞.
  - This uses the product diagonal e^{-tO_N}(u,u)·e^{-tO_Σ}(y,y) ≲ t^{-2}(1 + (r²/t)^{-|a|}), which is integrable because |a| < ½.
  - Away from Σ the same holds with H¹_0(B) ↪ L² ∈ S_p, p > 4.

**Lemma U (uniform insertions).** Work in units with s = 1, so that Σ' = Σ/√s has curvature ε = κ√s and area A/s. Let Q, Q' be unit cells of ℝ²×Σ', and let A_i be localised insertions that are first-order, K-bounded operators (W, V̂ and their pieces, with coefficient bounds c_i). Then, uniformly in τ ∈ [0,1] and ε ≤ ε₀:
- single insertions: |Tr_rel(φ_Q² A₁ K_τ e^{K_τ²})| ≤ C c₁ e^{-c d_Q²};
- double insertions (one Duhamel time integral) obey the same bound with c₁c₂e^{-c(d_Q² + dist(Q,Q')²)};
- triple insertions likewise.

Here d_Q is the normal distance of Q from Σ'. Proof outline:
- *Off-diagonal decay* comes from Lemma L.
- *Relative decay* comes from Lemma L with G the local gauge on balls that avoid u = 0, since twisted and untwisted operators are gauge-equivalent there.
- *Local trace norms* come from Lemma L's Schatten bounds, which are uniform by bounded geometry.
- *Time integrals.* Each insertion is paired with its adjacent heat factor, e.g. e^{tK²}KW e^{(1/2−t)K²} = (Ke^{tK²})(We^{(1/2−t)K²}). The norms are ≤ C t^{-1/2}(1/2−t)^{-1/2}, which is integrable. This keeps every Duhamel time integral finite without asking W to preserve Dom(K²).
- *Edge.* The edge estimate gives ‖χr∇_u e^{tK²}‖ ≤ C(1 + t^{-1/2}) for the O(|u|)∂_u terms of V̂.

**Status of these lemmas.** Lemma L and Lemma U are the only places where I outline rather than write out the argument.

### 6. Theorem A (R3)

**Step 1: localisation.** By Lemma L, T_n(s) equals the relative trace of the tube operators Σ_k Tr(e^{sK_{T,a_k}²} − e^{sK_{T,0}²}) up to an error of order e^{-δ²/(Cs)}.
- In the cells away from Σ the twisted and untwisted operators are gauge-equivalent.
- Within |u| < δ/2 the global operator coincides with Ψ^{-1}K_TΨ.

**Step 2: product operator.** T_n^prod = Σ_k [relative normal trace of copy a_k] × Tr_{S_Σ} e^{sD_Σ²}.
- The relative normal trace is a_k² per two-component block and is s-independent by dilations. Analytically, the componentwise-regular value is a² − |a| and the critical-mode increment is |a| (P5; item 275 N1).
- On a closed surface, Tr_{S_Σ} e^{sD_Σ²} = 2A/(4πs) + O(1).
- Hence T_n^prod = Σ2a_k² A/(4πs) + O(1) = (n²−1)/(6n) A/(4πs) + O(1) (P1, P2, P3).
- The S² sweep confirms that the remainder is −(Σa_k²)/3 + O(s), with no s^{-1/2} term. A planted s^{-1/2} term is detected.

**Step 3: Duhamel in τ.** Consider K_τ = K_prod + τχW on the fixed form domain, where the Duhamel formula applies as in item 275. Then

  d/dτ Tr_rel e^{sK_τ²} = 2s Tr_rel(χW K_τ e^{sK_τ²}).

- At τ = 0, T is a symmetry of K_prod, of χ, of the gluing and of the extension: the singular functions are rotation eigenvectors (P7). So the W_odd contribution vanishes.
- W_even has coefficients κ²|u|² on ∇ and κ|∇𝔨||u|² on the order-zero part. Scaled, these are ε²|û|² and s·κ|∇𝔨||û|², so Lemma U (single insertion) gives O(κ²A) + O(s^{1/2}).
- The remainder ∫(1−τ)d²/dτ² is bounded by Cε²A' = Cκ²A (Lemma U, double insertion).

**Step 4: conclusion.** T_n − T_n^prod = O(1). This gives R3.

**Weaker form.** With single insertions only, |d/dτ| ≤ CεA' for every τ, so T_n = (n²−1)/(6n) A/(4πs) + O(κA s^{-1/2}). This already fixes the s^{-1} coefficient.

### 7. Theorem B (R4)

**Straightening.** Build the item-275 straightening U_ε in the Fermi tube:
- (y,u) ↦ (y, (1 + εχ₃(|u|)𝔰(y))u);
- the spinor rotation exp(εχ₃X(y));
- the √Jacobian.

The cut-off χ₃ produces only O(ε) smooth first-order terms supported in δ/2 < |u| < δ. Then U_εK_εU_ε^{-1} = K + εV̂ + O(ε²), where:
- the normal-derivative coefficients of V̂ vanish at u = 0, except in λK_N and φγ¹γ²K_N;
- the O(|u|)∂_u terms are bounded by the edge estimate, which transfers from Lemma 2 by graph-norm equivalence;
- the tangential terms are bounded by ‖∇w‖ ≤ C(‖Kw‖ + ‖w‖).

So V̂ is K-bounded, Kato–Rellich gives existence at small ε, and Duhamel on the fixed form domain gives dT_n/dε = 2s Tr_rel(V̂ K e^{-sO}).

**Pairings on the product operator.** For coefficients c(y) times product operators, each pairing factorises exactly into:
- a normal factor, which is the frozen-model normal density (s-scaled, exact);
- a diagonal value on Σ of e^{sD_Σ²}, ∇e^{sD_Σ²}, ∇∇e^{sD_Σ²} or D_Σ e^{sD_Σ²}.

On a smooth closed Σ the off-diagonal heat expansion (4πs)^{-1}e^{-d²/4s}Σs^jΦ_j shows that these diagonal values have expansions in integer powers of s. They start from the flat-plane values, so the corrections are of relative order s.

The product pairings therefore equal the item-275 frozen pairings with the coefficients frozen at y, up to O(1) in dT/dε. In particular:
- *Tangential block.* The coefficient of s^{-1} is −c_μ^μ C_N/(4πs). From the product: 2s·Σ_k(−2a_k²c_μ^μ/(8πs²)) = −C_N c_μ^μ/(4πs).
- *λK_N and φγ¹γ²K_N.* The normal relative traces are s-independent, and tr_Σ of the diagonal of D_Σ e^{sD_Σ²} vanishes by Σ-chirality.
- *s^{-1/2} terms of V̂.* The u-linear coefficients and the order-zero terms at u = 0 cancel as in item 275, by point reflection of the frozen model, up to relative O(s).
- *Cross-check.* `product_parity.py` P6 gives the same cancellation for order-zero terms directly on the product operator, by T and Σ-chirality:
  - T-odd monomials are killed;
  - T-even monomials pair only through tr(τ^α D_Σ e^{sD_Σ²})(y,y), which is 0 on the plane and O(1) on curved Σ, contributing O(s).

**W-insertions.** The first-order cross term (V̂₀, W_odd) vanishes by T: V̂₀ consists of the two-derivative principal terms, which are T-even, and W_odd is T-odd. The remaining terms carry ε², s|∇𝔨|, or a dimension-one datum of V̂ times ε, and are O(1) by Lemma U (double and triple insertions). So

  dT_n/dε = (n²−1)/(6n) δA_G/(4πs) + O(1).

**Lipschitz doubled data.** For the doubled data with L = 1 − 2N̂N̂ᵀ (Lipschitz across Π = {u¹ = 0}), the s^{-1} term uses only the values at u = 0. The Lipschitz remainder |c(y,u) − c(y,0)| ≤ C|u| gives O(s^{-1/2}) through the |u|-moment of the relative densities (Lemma U).

### 8. Comparison with the original target

**Supplied.** The item-273 premise for n_D > 0 is that the Dirac sectors give the area coefficient on the balls at first order about the constant block. This is now derived with the extension constructed and without H_loc, for:
- the transition matrix and the frame-normal pairing L = 1 − 2N̂N̂ᵀ;
- constant proper-time limits.

It is not derived for P or for L_0 with a jump.

**Not touched.** The Missing step of Problem B (stationarity, matrix derivation, emergent-metric relation) is not touched.

### Literature

None cited. Kato–Rellich, Duhamel, Lichnerowicz, Araki–Lieb–Thirring and finite propagation speed are textbook results; I invoke them without a citation and give no bibliography entry.

I considered the incomplete-edge Dirac heat-kernel literature (Albin–Gell-Redman) and did not use it. I did not read those papers, and their applicability to the non-Witt less-singular case is not independently verified.

## Claim classification

| # | Claim | Class |
|---|---|---|
| C1 | Fermi-tube identity: normal block exactly K_N; W formula; W skew, no ∂_u, vanishing at u = 0; all coefficient matrices commute with γ¹γ² | established (exact; symbolic on surfaces of revolution with arbitrary profile, general proof §1) |
| C2 | Product operator skew-adjoint, norm identity, product heat operator, locality | established (proof §2) |
| C3 | Relative bound κδ/(1−κδ); Kato–Rellich for K_T | established |
| C4 | Global covariant less-singular extension: skew-adjoint, independent of χ and δ, unit speed, equal at each y to the frozen less-singular domain | established (proof §4) |
| C5 | Lemma L / Lemma U trace-norm and insertion bounds | established in outline (standard; not written out) |
| C6 | T_n = (n²−1)/(6n)·A_G/(4πs) + O(1) at the constant block, every smooth closed ∂D ⊂ Π | conditional on C5 (O(s^{-1/2}) needs only the single-insertion part) |
| C7 | Existence of U_ε^{-1}Dom(K) at small amplitude; dT_n/dε = (n²−1)/(6n)·δA_G/(4πs) + O(1) (smooth on the base), O(s^{-1/2}) (Lipschitz doubled data) | conditional on C5 |
| C8 | Supplies the item-273 n_D > 0 premise on the balls at first order about the constant block (transition matrix / L = 1 − 2N̂N̂ᵀ), without H_loc | conditional (C6, C7; PROGRAMME-CONDITIONAL on ass:dictionary, ass:emergent-op, ass:lorentzian) |
| C9 | Matrix-state selection of replica, pairing and extension; P / L_0 jump; s⁰; second order; edge modes; Moyal; ass:EE | unresolved |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex` only. Pure insertion.

**Anchor.** Insert immediately before the line `\paragraph{The interface-deformed cone operator (model classification; not closure).}`.
- It occurs exactly once (PRE L4063).
- It is preceded by the item-275 paragraph, which ends "…Problem~B remains open and PROGRAMME CONDITIONAL." followed by a blank line.

Nothing is replaced and no existing sentence changes.

**Stale-text check.**
- The item-275 closer (L4051–4055) says "They do not treat a surface ∂D curved at the constant block … for which the extension and the structure of the heat kernel at the constant block are not established here". It remains literally true of that paragraph's own statements, and the new paragraph follows it directly.
- The item-273 "which is not derived here" (L3821) and the item-274 "do not prove the local expansion or the existence of the extension on a nonconstant background" (L3961–3962) likewise remain true of their own paragraphs.
- The new paragraph's last sentence records the supply at first order about the constant block.
- No edit elsewhere.

**Labels and citations.**
- Labels referenced: ass:dictionary, ass:emergent-op, ass:lorentzian, ass:EE. All exist (label_index).
- No new label, no `\cite`, no bib change.

```latex
\paragraph{The Dirac relative heat trace for a curved closed boundary at the constant block, and its first variation (derivation within the class; not closure).}
The preceding paragraph does not treat a surface \(\partial D\) curved at the constant block, such as the boundaries of
the balls of the paragraph on the Adler--Zee split. At the constant block a linear map carries \(G\) to the Euclidean
metric and \(\Pi\) to a hyperplane, and the Dirac fields of the paragraph on the local expansion with the Dirac sectors
act as \(K=\gamma^a\partial_a\) on the copies with holonomy \(e^{2\pi\mathrm ia_k}\) about \(\Sigma=\partial D\), a
smooth closed surface in \(\Pi\). Let \(e_\perp\) be the unit normal of \(\Pi\), \(\nu\) that of \(\Sigma\) in \(\Pi\),
\(\mathfrak h\) the induced metric and \(\mathfrak k\) the shape operator of \(\Sigma\), with
\(\lvert\mathfrak k\rvert\le\kappa\), and let \(\delta\) be less than the normal injectivity radius of \(\Sigma\).

\emph{Fermi tube.} The map \((y,u)\mapsto y+u^1e_\perp+u^2\nu(y)\) is a chart of the tube \(\lvert u\rvert<\delta\), with
the metric \(\mathrm du^2+\mathfrak h(\mathcal L\,\cdot\,,\mathcal L\,\cdot\,)\), \(\mathcal L=1-u^2\mathfrak k\), the form of the
paragraph on the relative heat trace at the constant block, and the frame \((e_\perp,\nu,e_3,e_4)\), with \(e_3,e_4\)
orthonormal along \(\Sigma\), is constant along each normal plane. Rotating the spinors to this frame and including the
square root of \(J=\det(1-u^2\mathfrak k)\) is a unitary map onto spinors on \(\{\lvert u\rvert<\delta\}\times\Sigma\) with
the measure \(\mathrm d^2u\,\mathrm dA_{\mathfrak h}\), under which
\[
  K=K_N+K_\Sigma+W,\qquad
  W=\gamma^\alpha\bigl[u^2\mathfrak k(1-u^2\mathfrak k)^{-1}\bigr]_\alpha{}^\beta\nabla_\beta
  -\tfrac12\gamma^\alpha\bigl[(1-u^2\mathfrak k)^{-1}\bigr]_\alpha{}^\beta\partial_\beta\ln J ,
\]
with \(K_N=\gamma^1\partial_{u^1}+\gamma^2\partial_{u^2}\), \(\alpha,\beta\in\{3,4\}\), \(\nabla\) the spin connection of
\((\Sigma,\mathfrak h)\) and \(K_\Sigma=\gamma^\alpha\nabla_\alpha\). The coefficients of the normal derivatives are
exactly \(\gamma^1\) and \(\gamma^2\): the term of the spin connection in the mean curvature cancels against the
half-density, so there is no shear of the normal plane to straighten. \(W\) is skew-symmetric, has no normal
derivative, and its coefficients vanish at \(u=0\). Every coefficient matrix of \(K_\Sigma\) and \(W\) commutes with
\(\gamma^1\gamma^2\), which anticommutes with \(\gamma^1\) and \(\gamma^2\), so under \(u\mapsto-u\), lifted by
\(\gamma^1\gamma^2\), \(K_N+K_\Sigma\) is invariant and the part of \(W\) odd in \(u^2\) is odd. These statements were
checked in exact arithmetic on surfaces of revolution with an arbitrary profile.

\emph{The extension.} On \(\mathbb R^2\times\Sigma\), with the holonomy about \(u=0\), \(K_N\) anticommutes with
\(K_\Sigma\), and \(K_{\mathrm{prod}}=K_N+K_\Sigma\), with the less singular extension of \(K_N\) on each eigenspace of
\(K_\Sigma^2\), is skew-adjoint, with \(\lVert K_{\mathrm{prod}}w\rVert^2=\lVert K_Nw\rVert^2+\lVert K_\Sigma w\rVert^2\);
its heat operator is the product of those of the normal plane and of \(\Sigma\), and its domain is kept by
multiplication by functions smooth on \(\mathbb R^2\times\Sigma\). By the Lichnerowicz formula on \(\Sigma\),
\(\lVert\nabla w\rVert\le\lVert K_\Sigma w\rVert+c_\Sigma\lVert w\rVert\), so for a cut-off \(\chi(\lvert u\rvert)\)
supported in the tube
\[
  \lVert\chi Ww\rVert\le\frac{\kappa\delta}{1-\kappa\delta}\,\lVert K_{\mathrm{prod}}w\rVert+C\lVert w\rVert .
\]
For \(\kappa\delta<\tfrac12\) the relative bound is less than one, and by the Kato--Rellich theorem
\(K_{\mathrm{prod}}+\chi W\) is skew-adjoint on the domain of \(K_{\mathrm{prod}}\), with an equivalent graph norm.
Define the extension of \(K\) by this domain near \(\Sigma\), through the unitary map, and by \(H^1\) away from
\(\Sigma\). Since both local domains are kept by multiplication by smooth functions, with the Clifford multiplication
by the gradient as commutator, the operator so defined is skew-adjoint, does not depend on the cut-off or on
\(\delta\), and propagates with unit speed by the energy estimate. At each point of \(\Sigma\) its domain is the less
singular extension of the frozen model there: the normal coordinates are orthonormal for \(G\), so the maps of the
normal plane that are not conformal, which move that domain, do not occur. The covariant less singular extension
therefore exists at the constant block for every smooth closed \(\partial D\), without the straightening of the
preceding paragraph.

\emph{Coefficient of \(s^{-1}\).} Finite propagation speed localises \(e^{-s\mathcal O_f}\) on the tube, up to terms of
order \(e^{-\delta^2/Cs}\) in trace norm, and identifies the copies with and without holonomy away from \(\Sigma\) up to a
phase; the trace-norm estimates are the standard ones from the local trace ideals of the resolvent and are outlined,
not written out, here. On the product operator the relative trace of the normal plane is \(a_k^2\) per two-component
block, as in the preceding paragraph, and on the tangential spinors
\(\operatorname{Tr}e^{sK_\Sigma^2}=2A_G(\partial D)/(4\pi s)+O(1)\), so
\[
  T_n^{\mathrm{prod}}=\sum_ka_k^2\operatorname{Tr}e^{sK_\Sigma^2}=\frac{n^2-1}{6n}\,\frac{A_G(\partial D)}{4\pi s}+O(1).
\]
Along \(K_{\mathrm{prod}}+\tau\chi W\) the Duhamel formula gives the derivative
\(2s\operatorname{Tr}_{\mathrm{rel}}(\chi WK_\tau e^{sK_\tau^2})\). At \(\tau=0\) the odd part of \(W\) does not contribute, since \(u\mapsto-u\) keeps the gluing
and the extension, the singular functions being eigenvectors of the rotations of the normal plane; the even part
has coefficients of order \(\kappa^2\lvert u\rvert^2\) on the tangential derivatives and of order
\(\kappa\lvert\nabla\mathfrak k\rvert\lvert u\rvert^2\) on the terms of order zero, and the remainder is of second order in
\(W\). In units with \(s=1\) the curvature is \(\kappa\sqrt s\) and the area is \(A_G/s\), and these terms are of order
\(\kappa^2A_G\) or smaller, so
\[
  \operatorname{Tr}e^{-s\mathcal O_f}\big|_n-n\operatorname{Tr}e^{-s\mathcal O_f}\big|_1
  =\frac{n^2-1}{6n}\,\frac{A_G(\partial D)}{4\pi s}+O(1),
\]
the value that the paragraph on the local expansion with the Dirac sectors obtains under that expansion, here at the
constant block for every smooth closed \(\partial D\), with the extension constructed, without a term in \(s^{-1/2}\) or
in \(s^{-1}\ln s\).

\emph{First variation.} Perturb the frame, the weight and the connection at first order as in the preceding paragraph,
with data smooth near \(\bar D\), build its straightening \(U_\varepsilon\) in the coordinates above, cut off on the
tube, and take the covariant extension as \(U_\varepsilon^{-1}\) applied to the domain above. The edge
estimate of the preceding paragraph holds for \(K_{\mathrm{prod}}\) on each eigenspace of \(K_\Sigma^2\), hence for the
extension above by the equivalence of graph norms, so the perturbation is bounded relative to the operator above, the
Kato--Rellich theorem gives the extension at small amplitude, and the Duhamel formula gives
\(\mathrm dT_n/\mathrm d\varepsilon\) as \(2s\operatorname{Tr}_{\mathrm{rel}}(\hat VKe^{-s\mathcal O_f})\). On the product
operator each pairing is the product of a normal factor, that of the frozen model, and of a value on the diagonal of
\(e^{sK_\Sigma^2}\), of \(K_\Sigma e^{sK_\Sigma^2}\) or of their derivatives, whose expansions in integer powers of \(s\)
begin with the values for the plane; the pairings are therefore those of the preceding paragraph, with the data at
the point of \(\Sigma\), up to a relative order \(s\). The odd part of \(W\) does not pair with the terms of \(\hat V\)
with two derivatives, which are even, and the other terms with \(W\) carry \(\kappa^2\), \(\lvert\nabla\mathfrak k\rvert\)
or a datum of dimension one of \(\hat V\). Hence, for data smooth on the base,
\[
  \frac{\mathrm dT_n}{\mathrm d\varepsilon}=\frac{n^2-1}{6n}\,\frac{\delta A_G(\partial D)}{4\pi s}+O(1),
\]
and, for the doubled data with \(L=1-2\hat N\hat N^{\mathrm T}\), the same with remainder \(O(s^{-1/2})\). For the balls
of the paragraph on the Adler--Zee split, at first order about the constant block, this is the value that paragraph
takes for \(n_D>0\), here with the extension constructed and without the local expansion.

These statements are for the constant block and first order about it, a smooth closed \(\partial D\subset\Pi\), the
Dirac fields without Yukawa couplings, the antiperiodic gluing at integer \(n\) with its twists, the less singular
extension, the pairing \(L=1-2\hat N\hat N^{\mathrm T}\) or the transition matrix, and constant proper-time limits; the
trace-norm estimates of the localisation and of the remainders of the Duhamel expansion are outlined, not written out.
They do not treat second order, the terms of order \(s^0\), the term in \(s^{-1/2}\) of the doubled data, the reflection
\(P\) or \(L_0\) with a jump, fermion edge modes or Moyal corrections, and do not show that the matrix state selects
this replica, this pairing or this extension. They use Assumptions~\ref{ass:dictionary}, \ref{ass:emergent-op}
and~\ref{ass:lorentzian} as the preceding paragraph does, give no value or sign of \(G_{\mathrm{eff}}\), and do not
derive Assumption~\ref{ass:EE}.
Problem~B remains open and PROGRAMME CONDITIONAL.
```

The block above is the LF source `payload_src_r1.tex` (sha1 347b4a30e622b544de9290d54b0517a4ee46b017, 9,436 B). The integrator uses the CRLF payload `payload_r1_crlf.tex`.

## Verification scripts

Every artefact is in `proposals/277-b-dirac-curved-boundary/`. Run all commands from the repository root.

**`fermi_dirac.py` → `fermi_dirac_out.txt`** (sympy, exact rational arithmetic; about 2 min). It treats surfaces of revolution with an arbitrary profile; β', β'', β''' and ρ are free symbols, and β and p enter through tan(β/4) and tan(p/4).
- F0: Clifford relations.
- F1: frame and spin lift. Exactly one of the four generator-sign choices works, which acts as a built-in tooth.
- F2: normal block exactly γ¹∂₁ + γ²∂₂.
- F3: C^t = γ³/(1−u²k_t), C^p = γ⁴/(ρ(1−u²k_p)), J = (1−u²k_t)(1−u²k_p).
- F4: exact skewness identity.
- F5: no γ² term, and odd Clifford degree only.
- F6: u¹-independence; W has no ∂_u and vanishes at u = 0.
- F7: T-commutation of all coefficient matrices.
- F8: round sphere, W = (f−1)·tangential part, plus the relative-bound function.
- F9: the displayed formula for W, including the cancellation of the extrinsic spin connection.
- Teeth: CTRL-FIRED for half-density exponent ¼ (not skew), for no spin connection (not skew), and for the sheared normal coordinate (C^{u²} = γ²/(1+σ)).

**`product_parity.py` → `product_parity_out.txt`** (about 10 s).
- P1: Σ2a_k² = (n²−1)/(6n) for n ≤ 60, exact. Tooth: the componentwise-regular sum differs for every n = 2..60.
- P2: S² heat trace remainder → −1/3 + O(s) over s/ℓ² = 0.3…0.001.
- P3: T_prod over n ∈ {2,3,5,8} and s/ℓ² ∈ {1e-2, 1e-3, 1e-4}; no s^{-1/2} term. Tooth: a planted 0.05 s^{-1/2} term is detected.
- P4: Lichnerowicz on S².
- P5: critical-mode increment ½∫e^{-z}(I_{-ν}−I_ν)dz = ν for ν = 0.05…0.45, to 1e-12.
- P6: T / chirality table for all eight odd-Clifford order-zero monomials. Tooth: with the trivial lift, K_N is odd.
- P7: singular function K_NΦ = 0, σ₃-eigen, and T maps Φ to −e^{iπa}Φ.

**`make_payload_r1.py` → `make_payload_r1_out.txt`.**
- Pins PRE and the anchor context (the preceding paragraph is item 275 with its curved-boundary exclusion; the three referenced paragraphs occur once each).
- Runs the kit guards, with 23 CTRL-FIRED lines.
- Own guards: html-entity (CTRL-FIRED); backslash survival with three controls (`\rVert`→CR, `\frac`→form feed, synthetic `\rho`→CR); quote-check of 8 payload claims against the saved outputs (CTRL-FIRED on an altered relative bound).
- Splice, with POST recomputed by slicing.

**`cert_r1_out.txt`.** Out-of-repo compile certificate.

### Reproduction pack

```
python proposals/277-b-dirac-curved-boundary/fermi_dirac.py      # expect: PASS F0..F9 (F1a,F1b), 3x CTRL-FIRED + lift-sign tooth, "ALL PASS"
   invariants: "C^t = gamma^3/(1 - u2 k_t), C^p = gamma^4/(rho(1 - u2 k_p)), J = (1 - u2 k_t)(1 - u2 k_p)"
               "f = 1/(1 - u2/ell)"; "kappa delta < 1/2: [1/(2*kappa)]"; "C^{u2} = 1/(sigma + 1) x gamma^2"
python proposals/277-b-dirac-curved-boundary/product_parity.py   # expect: PASS P1..P7, 3x CTRL-FIRED, "ALL PASS"
   invariants: P2 deviations s=0.001: -3.33e-5; P6 table rows (2,) and (3,) T-even with X_N='s3', X_Sigma odd
python proposals/277-b-dirac-curved-boundary/make_payload_r1.py  # expect the lines below
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/277-b-dirac-curved-boundary/appH-spliced-r1.tex
```

Kit lines, verbatim from `make_payload_r1_out.txt` and `cert_r1_out.txt`:

```
payload guards: CLEAN
CTRL-FIRED bom / bare-lf / bare-cr / control-byte / double-blank / trailing-ws / label:no-such-label-kit / display-balance /
  inline-balance / brace-balance / long-inline / non-ascii / start / closer / closer-count / closure-claim / process-language /
  cite:NoSuchKeyKit1999 / new-label / escape-tail / inline-split / double-backslash-cmd / orphan-name   (23 controls)
own guard html-entity: CLEAN; CTRL-FIRED html-entity
backslash survival: OK 257 commands; CTRL-FIRED backslash-survival (\rVert -> CR); CTRL-FIRED (\frac -> form feed); CTRL-FIRED (\rho -> CR, synthetic)
quote-check: 8 quotes present and backed; CTRL-FIRED quote-check (altered relative bound has no backing)
PRE   sha1 0c4fe5b56f89299d0db2ec70bf1366f1cf1bf086  1558052 B
INS   sha1 45e4b1b4be31f31aa857b976afe55a9edb02b428  9542 B  CRLF=105
POST  sha1 0b817bab2a20e9890cd7a8ee68b052d98a7b6703  1567594 B
anchor PRE line 4063, POST line 4168
payload POST lines 4063-4167
POST recomputed by slicing: OK 0b817bab2a20e9890cd7a8ee68b052d98a7b6703 1567594
CERT: rc=[0, 0, 0, 0]; undefined citations 0, undefined references 0, multiply defined 0; bibtex Warning 0;
      Overfull hbox: total 0, > 2.0pt 0, max 0.000pt; 637 pages; git diff --check rc=0, control FIRED; CERT PASS
```

### Artefact hashes (sha1)

| Artefact | sha1 |
|---|---|
| fermi_dirac.py | e63d0f582e8f116e47382977588824c9aba2bbbb |
| fermi_dirac_out.txt | 08727f7797e2d1afb4470d7167c0cc8b27e9aafb |
| product_parity.py | 4d22bf77f30fab5108b760a6ce579a057115a362 |
| product_parity_out.txt | f2ca50f427484dc33b2b3b2c108921c1905fde62 |
| make_payload_r1.py | 1a17b7bcd5ff9bcb050ddab067a3999ecbfd2e14 |
| payload_src_r1.tex | 347b4a30e622b544de9290d54b0517a4ee46b017 |
| payload_r1_crlf.tex | 45e4b1b4be31f31aa857b976afe55a9edb02b428 |
| appH-spliced-r1.tex | 0b817bab2a20e9890cd7a8ee68b052d98a7b6703 |

## Decisions Taken

1. **Route: Fermi tube with a product comparison operator, instead of a localised straightening.**
   - *Reason.* In Fermi coordinates the normal block is already exactly K_N (F2), so the review-275 "localised straightening with relative bound ≲ κδ" reduces to a Kato–Rellich perturbation W with no normal derivatives. The relative bound is κδ/(1−κδ), exactly the requested ≲ κδ.
   - *Rejected: Möbius transplant of the planar extension onto round spheres.* It works for spheres only. The conformal covariance of the Dirac operator gives Ω^{-1/2}DΩ^{-1/2}, not D, so heat traces are not transported. I keep it only as a consistency remark on the domain choice.
   - *Rejected: Albin–Gell-Redman incomplete-edge theory.* It is not read and not verified for the non-Witt less-singular case.
2. **Symmetry used.** I use T (rotation by π of the normal planes, lift γ¹γ²), which is exact on the product operator, rather than the item-275 point reflection, which fails for curved Σ. The y-dependence is handled by the integer-power expansion of the Σ heat kernel, which reduces the product pairings to the frozen ones up to relative O(s).
3. **Remainder claimed as O(1), not only O(s^{-1/2}).** This favours the item-273 chain, which needs no s^{-1/2} term. The O(1) bound needs the double and triple insertion parts of Lemma U. Both are flagged as outlined in the paragraph closer ("the trace-norm estimates of the localisation and of the remainders of the Duhamel expansion are outlined, not written out"). The s^{-1} coefficient itself needs only the single and double insertion parts.
4. **No numerical heat-trace test of the curved Dirac problem.** A lattice discretisation of the less-singular extension is unreliable (fermion doubling, extension selection) and does not fit within the 10-minute run cap. The scripts instead verify every exact algebraic input, the product-operator asymptotics with an s^{-1/2} detector, and the selection rules, each with teeth.
5. **Placement and wording.** The paragraph goes immediately after item 275, as directed. It names the item-273 premise once, scoped "at first order about the constant block". No sentence of items 273–275 is edited, because each remains true of its own statements.

## Milestone assessment

Routine; proposed milestone code: none.
- This discharges a premise inside a PROGRAMME-CONDITIONAL chain (the Dirac-sector area coefficient on the item-273 balls) and constructs the extension.
- It does not derive the important remaining step of B (stationarity), and it is not a no-go.
- It changes no label.

## Status-label recommendation

None. The current critical-path list (ch17 L702–735) is A, B, C, D1, E, F, G-derived and N. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL, and no other label is affected.

## Author decision needed

None.

## Remaining open step

**Toward the item-273 chain and Problem B (ranked, derivation-first):**
1. Write out Lemma L/U in full, which would remove the "outlined" qualifier. This is a mechanical functional-analytic write-up with no new mathematics expected.
2. The Dirac kink coefficient c_{-1/2} for L = 1 − 2N̂N̂ᵀ (review-275 avenue 2). It is now computable on curved ∂D, because the product operator reduces the pairings to the frozen ones.
3. The (6,2) entropy-term coefficient −1 after the Gauss edge (frontier rank 12). Its Dirac premise is now supplied at first order about the constant block for the transition-matrix and L = 1 − 2N̂N̂ᵀ readings.
4. Matrix-state selection of replica, pairing and extension. This is gated by Problem A (ch17: B is DERIVED only after A). The extension constructed here is the object that selection would have to pick.
5. Second order and the s⁰ terms.
6. P or L_0 with a jump (bottom).

**Problem B itself.** The Missing step (appH L2225–2234) is untouched: δS_D = 0 from the microscopic dynamics, ass:EE, and the emergent-metric map.

## Special instructions for the gatekeeper

**Re-derive by hand:**
- The extrinsic spin-connection / half-density cancellation for a general Σ ⊂ Π (§1). The script covers surfaces of revolution; the general argument is unitarity plus skewness.
- The relative bound κδ/(1−κδ), and that W has no ∂_u (Fermi frame constant along normal planes).
- The gluing lemma (§4): both skewness directions and the χ- and δ-independence.
- Whether "the domain is kept by multiplication by base-smooth functions" holds for K_prod (§2: the core and the H¹_A-capacity step).

**Assess the outlined Lemma L/U.** The paragraph says they are outlined. Do not let the text imply a fully written proof.

**Check the T-symmetry claims:**
- T keeps the twisted gluing and the less-singular domain (P7).
- W_odd is T-odd, while V̂'s two-derivative principal terms are T-even (item 275: c_μ^νγ^μ∂_ν, λK_N, φγ¹γ²K_N, all commuting with γ¹γ²).

**Must not be asserted:**
- closure of B, or any status change;
- that the item-273 defect is cancelled (the premise is supplied, not the entropy term);
- anything for P or L_0 with a jump;
- matrix-state selection;
- second order;
- the s⁰ term.

**Scope of the item-273 supply.** It holds at first order about the constant block for the balls (and every smooth closed ∂D ⊂ Π), for the transition matrix and L = 1 − 2N̂N̂ᵀ, with constant proper-time limits.

**Re-run all three scripts and the cert. Off-default values to try:**
- in `product_parity.py`, other n, and s/ℓ² down to 1e-5;
- in `fermi_dirac.py`, substitute a torus profile (b1 = 1/a, r = R + a·sin(b0)) into C and B and re-check F4/F9.
