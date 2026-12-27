# Proposal 287-b-kref-normal-boundary, round 1

## Result

**First-line claim.** For the Poisson-limit fluctuations of the Yang–Mills term of eq:Smatrix, second-derivative improvement terms t^{ij}∂_i∂_jφ² are **absent** in the matrix-chart, scalar and Maxwell–axion presentations. They arise only by a change of presentation, which adds nothing to dS_D (fixed-algebra lemma of item 199). The canonical G-presentation of the scalar components produces only an isotropic t ∝ G. Every normal-dependent boundary density of improvement form ∮Y(u,m,u,m) dA_G is **excluded as the missing term** when Y is a smooth, jointly-O(4)-covariant function of the value of ω valued in curvature-type tensors: its Ricci-type part fails the order-ℓ² stationarity, and its Weyl-type part breaks the order-ℓ⁴ stationarity of the constant blocks. What survives is c → c + κ(ρ)/3, the item-270 class, which does not supply the term.

The headline is a **bounded obstruction**, with a classification and a sub-lemma (no closure). Positive by-products:

- (i) a derivation that the boundary operators of K_ref relative to the action's own tensors carry no improvement term;
- (ii) a complete classification of the l ≤ 2 pointwise covariant boundary densities: {κ(ρ), γ°-Ricci type, W₊, W₋};
- (iii) the identification of the constant block as the decisive datum. This is new relative to the exploratory item-270 R6, which was "negative in precision, not in coverage" and was not gatekeeper-verified;
- (iv) the measured fact that if joint covariance is dropped, all 10 Weyl components survive the constant-block test (exploratory). The obstruction is therefore exactly as strong as the covariance hypothesis. This locates the open route: covariance-breaking regulator data, gated on Problem A.

## Target and status

- **Problem B** (problem-ledger appendix `sec:status-B`, L2357–2360): Status **OPEN**, Priority **CRITICAL PATH**, Completion **PROGRAMME CONDITIONAL**.
  - Missing step (L2380–2389): derive δS_D = 0 for allowed fixed-volume variations from the microscopic dynamics, together with the area term and its relation to the emergent metric.
  - Ch17: L121ff (Problem B entry) and the order of work, L674–675: "derive the fixed-volume tensor-block stationarity from the microscopic action".
  - L683–686: a B derivation that invokes ass:dictionary is DERIVED only after Problem A.
  - No discrepancy between ch17 and the ledger found.
- **Edge**: `B.kref-boundary-operators-smatrix-fluctuations-tnn-phi2` (frontier chain 3, rank 1). It was named by review-285-r2, Open relaxations 1.
- **Sub-target**: the "further first-order contribution" that the L_UV² defect paragraph (appH L3820ff) says stationarity requires, tested for the class of normal-dependent boundary densities.
- **Dependencies**: Problem F (value of c), Problem A (bounded-region subsystem for nonconstant Θ; DERIVED gate).
- **Classification of this package**: PROGRAMME-CONDITIONAL setting; derivation within the class plus a bounded obstruction.

## Source reading

Digest + targeted reads. `make_digest.py --check` printed DIGEST CURRENT. appH was pinned at 3aa45e0b… / 1,607,401 B, which matches the dispatch.

Read in full:

- appH L3740–3819 (small balls, entropy; the setting of the defect);
- L3820–3880 (defect as a first-law term, three candidates);
- L3881–3928 (configuration-dependent area coefficients, item 270);
- L3930–4010 (Adler–Zee split);
- L4840–4925 (end of the fixed-algebra paragraph and the item-199 paragraph);
- L5134–5280 (order Λ², local frame rotations, Moser variables, including the Maxwell–axion form and the scalar/vector heat-kernel data);
- L8034 (conventions: K = ηΘΘ, G = K⁻¹, ρ = |Pf ω|, G = ρ g_ρ);
- the Problem B ledger label and Missing step L2355–2389;
- ch06 L160–260 (eq:HD-boost, eq:first-law) and L470–490 (prop:ward);
- ch03 L120–165 (eq:Smatrix);
- ch17 L121–135 and L670–686;
- proposals 285 review-r2 (Open relaxations) and proposal 270 r2/r3 (R6 exploratory anisotropic densities, Lemma W_aniso);
- reports/sme-scout-20261226-1600.md B-β;
- frontier.yaml chain 3 entries for this edge and its parent.

No full scan; none is required (no definition, assumption, scope or status passage is changed). The next 3(a) scan is at ordinal 202.

## Research and reasoning

### Q1. Improvement terms of the eq:Smatrix fluctuations

1. **Matrix chart.** Take X^a = x^a + A^a, with the trace weighted by ρ and η = δ. The quadratic part of ρ η η {X^a,X^b}{X^c,X^d} is

   ρ[(Θ^{aν}∂_νA^b − Θ^{bν}∂_νA^a)² + 2Θ^{ab}Θ^{μν}∂_μA^a∂_νA^b] (η-contracted).

   It is bilinear in ∂A and algebraic in Θ (exact; `q1_action_287.py` checks (1) and (2)). The first derivatives of Θ appear only in the Euler–Lagrange operator: this is the composite connection B = −T of the Moser paragraph. Tooth (3): 24 derivative terms there.
2. **Scalar components.** The density is ρ η{x^a,φ}{x_a,φ} = ρ K^{μν}∂φ∂φ = ρG^{μν}∂φ∂φ (appH L8034 conventions).
3. **Connection sector.** In Moser variables (appH, Moser paragraph) it is ρGGFF + b εFF, with b a function of the value of Θ, up to a term ∝ 𝔍. That term vanishes on the backgrounds of the setting.
4. **Consequence.** In all three presentations the Lagrangian is bilinear in first derivatives of the fluctuation, with coefficients algebraic in the value of ω. So:
   - the G-variation (with ρ held fixed or ρ = (det G)^{1/4}) contains no derivative of δG acting on a fluctuation bilinear;
   - the canonical tensor ∂L/∂(∂A)∂A − δL has no ∂∂(·φ²) term;
   - hence no t^{ij}∂_i∂_jφ², and in the BW form relative to these tensors no boundary density.
5. **Change of presentation.** Write φ = ρ^{1/2}χ. Then

   ρG∂φ∂φ = √G[G∂χ∂χ + ½G^{μν}V_μ∂_νχ² + ¼|V|²χ²].

   With ρ = (det G)^{1/4}, V_μ = ¼∂_μ ln det G, the variation of the middle term gives −⅛ tr(δG) ∂_μ(√G G^{μν}∂_νχ²). This is an improvement with t^{ij} ∝ G^{ij}, i.e. isotropic: it is the item-199 ξ class with an effective ξ, not normal-dependent.
6. **Lemma of the 199 paragraph.** dS_D = ½Tr(h dΓ) for any split h = h₁ + h₂. So a change of presentation that moves a term between the bulk ξ-term and a boundary term adds nothing to dS_D.
7. **Not covered: the Belinfante term of the connection sector.** Its canonical and gauge-invariant tensors differ by a first-derivative term ∂_λ(F^{λμ}A^ν), whose BW boundary piece is the Gauss-law edge term (Kabat contact). This belongs to review-285 relaxation 2 (F-coupled) and is not treated (stated in the scope sentence).

### Q2. Normal-dependent densities as additional terms

**BW boundary density of a general improvement.** Let Y have curvature symmetries. The improvement ∂^α∂^β(Y_{μανβ}φ²) is identically conserved. On the half-space x¹ > 0:

- ∫x¹∂_i∂_j(Y_{0i0j}φ²) = ∮Y_{0101}φ², using ∫₀^∞ x∂²f = f(0); the transverse derivatives drop out;
- so the boundary density is ∝ Y(u,m,u,m)φ²;
- for Y = ξ(GG − GG) it is ξ, the item-199 term (Lorentzian sign: Y_{0101} = −ξ; the relative sign is fixed by the Lorentzian reading, as in the defect paragraph).

At order L_UV², ⟨φ²⟩ is a pointwise function of ω under the local expansion, so the density is ∮Y(ω)(u,m,u,m) dA_G. Y(N,N) for N = u∧m covers all quadratic functions of the unit bivector N: S²(Λ²) = curvature-type tensors ⊕ Λ⁴, and ε(N,N) = 0 for decomposable N.

**Order ℓ² lemma (proof).**

1. The mean over unit m ⊥ u of Y(u,m,u,m) is Ric_Y(u,u)/3.
2. The ℓ² term is therefore (4π/3)ℓ² Ric_Y(u,u)(p), where Ric_Y is the G-contraction of Y.
3. Stationarity for every u and every δω(p) ∈ ker dPf requires the following. By item 270 r3 (exact at constant blocks), the admissible δω(p) fill ker dPf. Then δ(Ric_Y(v,v)/G(v,v)) = 0 for all v gives δRic_Y(v,v)G(v,v) = Ric_Y(v,v)δG(v,v) as quartic polynomials.
4. G(v,v) is positive definite in 4 variables, so it is irreducible. If Ric_Y were not ∝ G, then G | δG, which fails for some δω ∈ ker dPf (exact at all 8 backgrounds, Part C).
5. Hence Ric_Y = κG, and δκ = 0 on ker dPf gives κ = κ(ρ).
6. Joint-system check (Part C): for Y = aI + b γ°⊙G (γ = η, γ° its G-traceless part), the 13-unknown linear system over 8 sample v and the ker-dPf basis has nullity 2 (a, db ∝ dPf), and **b = 0 is forced**.

**Classification (Part B).**

- At a value ω̄ with Pf > 0 and distinct block values, the stabiliser in SO(4) is 2-dimensional (a torus).
- Its invariants in S²(Λ²) are 5-dimensional; the curvature-type invariants are 4-dimensional: {scalar, γ°⊙G, W₊, W₋}.
- W± are the Weyl (G-contraction-free) parts of ω±⊗ω±, with ω± the G-self-dual and anti-self-dual parts. rank(W₊, W₋) = 2, and the traces vanish exactly.
- Under joint O(4) covariance, therefore, the Weyl part is f₊W₊ + f₋W₋.

**Order ℓ⁴ about a constant block (the decisive test).**

- **Lemma W_aniso.** Re-derived independently in Part A: own sphere-moment integrator, own Christoffels. ∮E(m,m)dA = (4π/15)ℓ⁴[∇^i∇^jE_ij − (1/3)R^{ij}E_ij](p) + O(ℓ⁶), with no ℓ² or ℓ³ terms. Residual 0 at 3 seeds; tooth (1/6): −71π/375.
- **Application.** E(v,w) = W(u,v,u,w) is h-traceless at every point, checked exactly at first order. The lemma applies with E in place of T̊.
- **Why the constant block is decisive.** About a constant block, on the admissible directions:
  - δR_Π(p) = 0, so the defect vanishes (checked exactly as a positive control);
  - the κ(ρ)/3 term changes by −(2π/15)ℓ⁴κδR_Π + (2π/3)ℓ⁴(δΔ)κ = 0 (checked as the isotropic positive control, which vanishes);
  - so stationarity requires δ[∇∇E − Ric·E/3](p) = 0.
- **Admissible space.** Two-jets of closed δω = dA (A cubic, 140 parameters), with δPf = 0 to 2nd order and δ𝔍 = 0 to 1st order: 107 parameters, which is 38-dimensional in δω two-jets after removing the 69 pure-gauge directions. The constraint rank is 33 of 35, with two universal relations, both verified at every background:
  - the divergence identity ∂·δ(ρ𝔍) = −(PPᵀ/ρ²)∂∂δρ, with P = ρΘ, derived from closure (∂_μP^{αμ} = 0) at linear order;
  - the gauge (Noether) identity Θ^{νλ}∂_λδ(ρ𝔍^ν) = 0, the Poisson limit of Σ_ν[X_ν, □X^ν] = 0.
- **Result** (`verify_287.py`, 8 backgrounds: random seeds 3, 11, 29, 47 and rotated blocks (1,2), (1,11/10), (1,100); slice normal not adapted):
  - general class (f±, df± ∈ R⁶ free; 14 unknowns): rank 12, nullity 2, both null vectors g± ∥ dPf, so **f₊ = f₋ = 0**;
  - covariant class (f±(ρ,κ): f±, ∂_κf±): rank 4 of 4;
  - control column δR_Π found null (nullity +1);
  - tooth without δ𝔍 = 0: δR_Π ≠ 0, and the isotropic control ≠ 0;
  - aligned block (1,2), whose slice normal lies in an invariant plane of G⁻¹ω̄: rank 6, so the conclusion needs non-adapted normals. These are included in "for every n".
- **Independent check** (`check_direct_287.py`). X[E](p) is evaluated from truncated jets in (ε, y) with full Christoffels and Ricci, with no linearised formula. It agrees exactly with the linearised columns f₊, f₋ and δR_Π on admissible basis vectors, on a random admissible combination, and on a random **non-admissible** two-jet (tooth). Seeds 3 and 47: 8/8 AGREE.
- **From sampled values to all values.** The entries are rational in ω̄. The constraint rank is ≤ 33 everywhere, by the two universal relations, and the 2 trivial g-directions are rows of the constraint system at every ω̄.
  - The rank conditions rank C = 33 and rank[C; F] = 45 are each Zariski-open (lower semicontinuity) and non-empty (the samples).
  - So on a dense open set of values the restricted rank is 12 and f±(ω̄) = 0.
  - f± are continuous, so f± ≡ 0 for Pf > 0. Pf < 0 follows by a joint reflection, which exchanges W₊ and W₋.
  - Gatekeeper: please check this genericity argument (see Special instructions).
- **Conclusion.** Within the class (pointwise in ω, quadratic in N, jointly covariant), the only surviving densities change c → c + κ(ρ)/3. That is the isotropic item-270 class, where no coefficient supplies the term (merged). **Answer to Q2:** the normal-dependent part cannot cancel the defect. If added, it would break stationarity where none was broken, at the constant blocks.

### Fork list (author directive 2026-10-15)

**Hypotheses of the obstruction:**

- (H1) pointwise in the value of ω;
- (H2) quadratic in N = u∧m (improvement form);
- (H3) joint O(4) covariance;
- (H4) the term is additional to cA_G, not a re-booking (otherwise Q1/199: adds nothing);
- (H5) the setting of the defect paragraph: Poisson limit, Euclidean η = δ, YM term, first order, geodesic balls, jet-level admissibility, local expansion;
- (H6) stationarity required at constant blocks (it holds there for the existing terms).

**Explored in this package:**

- H3 relaxed (exploratory, `explore_noncov_287.py`, float SVD, seed 3). W(ω) = Weyl_G(Z(ω)) with Z an arbitrary smooth curvature-type-valued function (20 + 120 unknowns). Result: numerical rank 21 (SV gap 1.2e-2 → 8e-17), nullity 126. The Weyl parts of Z(ω̄) over the null space have rank **10, i.e. all**. **Without covariance the constant-block test constrains only derivatives**, and covariance-breaking Weyl data survive it. Such data would have to come from a regulator that breaks joint O(4), e.g. the Darboux-tuple data of a Jordan cut (item 284: h is a datum of the cut). Whether they balance the defect about nonconstant backgrounds is not computed.
- H2: the non-quadratic (l ≥ 4) dependence is not explored. Item 270 R6's unscripted argument says l ≥ 3 harmonics do not enter at ℓ⁴. Odd harmonics are excluded for pure global states (S_D = S_{D'} flips N).
- H1: power counting (item 270 h2) makes any derivative-of-ω dependence at order L_UV² non-pointwise or lower order. Relaxation = UV/IR-mixing non-pointwise terms (review-271 (3)).

**Ranked open avenues (derivation-first):**

1. **Covariance-breaking regulator data (relax H3).** Positive-aimed: the only class in which a pointwise normal-dependent density survives the constant block. It needs the nonconstant-background span test of item 270's `crho_aniso.py` machinery with the Darboux/cut data. Gated on A: the data must come from a constructed nonconstant-Θ cut. Transfer to A: a Jordan-cut regulator for nonconstant Θ whose L_UV² edge density is pointwise and quadratic in the edge binormal must break joint O(4) covariance, or have no normal dependence at all.
2. **Change of covariance of the state along vacuum-character-preserving families** (parent edge, post-281). Positive-aimed; settle the 271-class overlap first.
3. **Gauss-law edge/contact terms of the connection and tensor blocks** (285 relaxation 2; includes the Belinfante boundary term found in Q1). F-coupled.
4. **Non-pointwise UV/IR terms** (relax H1/H_loc; review-271 (3); NC-entanglement literature as leads, not verified here).
5. **ABCH extrinsic-curvature terms** (285 relaxation 3). The slice has K(p) = 0 but δK ≠ 0 away from p.
6. (Bottom) Higher harmonics l ≥ 4 in the covariant pointwise class: expected to give the same no-go; not proposed.

### Literature

- No new citation is used. The payload relies on the item-199 paragraph's existing citations (HerzogNishioka2016, AriasBlancoCasiniHuerta2017) only by reference to "the preceding paragraph".
- The SME scout B-β leads (ABCH 1611.08517 local terms, Solodukhin/BCE spin-2 contacts) were read as leads only. The flat-space improvement/BW statement is form-level and is tiered "by the form of the flat half-space" in the payload.
- NC-entanglement leads for avenue 4 are not independently verified and are not cited.

## Claim classification

| # | Claim | Class |
|---|---|---|
| C1 | Quadratic YM fluctuation density in the Poisson limit is bilinear in ∂A with coefficients algebraic in ω; ∂Θ only in the EL operator | established (exact symbolic, `q1_action_287.py`) |
| C2 | Scalar and Maxwell–axion densities likewise, so no t^{ij}∂∂φ² in their G-variations or canonical tensors; no BW boundary term relative to them | established derivation (by inspection, given C1 and the Moser presentation recorded in appH) |
| C3 | The χ = ρ^{-1/2}φ presentation with ρ = (det G)^{1/4} gives only isotropic t ∝ G | established derivation |
| C4 | A change of presentation adds nothing to dS_D | established (item-199 lemma) |
| C5 | BW boundary density of a curvature-symmetric improvement is ∝ Y(u,m,u,m)φ², with ξ as the special case | established for the flat half-space; applied to G **by form** |
| C6 | ℓ² lemma: Ric_Y = κ(ρ)G is forced | established derivation (unique factorisation) + exact check that δG ∦ G on ker dPf at 8 backgrounds |
| C7 | Covariant curvature-type tensors at generic ω: 4-dim; Weyl part spanned by W± | established (exact stabiliser computation at 8 backgrounds; representation-theory argument) |
| C8 | Lemma W_aniso | established (exact sympy, independent re-derivation) |
| C9 | Constant-block ℓ⁴ test forces f± = 0 (general and covariant classes, non-adapted normal) | derived within the class: exact at 7 non-adapted blocks; extension to all values by Zariski-genericity and continuity (argument, gatekeeper to check) |
| C10 | Hence the covariant improvement class reduces to c → c + κ(ρ)/3 and does not supply the defect term | conditional result (setting H1–H6 and item-270 merged result) |
| C11 | Without covariance, all Weyl data survive the constant block | exploratory, numerical (float SVD, one seed): **record only, not in payload** |
| C12 | That the density is "additional" (H4), and its identification with an actual K_ref term about nonconstant backgrounds | unresolved (not computed) |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`.

**Position:** a new paragraph inserted immediately before the unique anchor line `\paragraph{Replica insertion identity (conditional; not closure).}` (PRE line 4925). This is directly after the item-199 paragraph "Boundary terms of the reference modular Hamiltonian and the vacua of neighbouring backgrounds", whose last sentence ends `...derive Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.` and is followed by a blank line.

- Nothing is replaced or deleted.
- The generator asserts that no paragraph lies between the item-199 title and the anchor.
- The paragraph following the splice ("Replica insertion identity") contains no "preceding paragraph" reference (asserted), so no back-reference is broken.
- The payload's own "the preceding paragraph" refers to item 199 as intended.
- It uses "the paragraph on the defect", "the paragraph on configuration-dependent area coefficients" and "the paragraph on Moser variables" by name, not by count.
- Labels used: `eq:Smatrix` (ch03:143) and `ass:EE` (ch06:71), both verified with label_index. No new labels, no citations, no status-label change.

```latex
\paragraph{Normal-dependent boundary densities and the \(\LUV^2\) defect (derivation within the class; bounded obstruction; not closure).}
Keep the setting of the preceding paragraph and of the paragraph on the \(\LUV^2\) defect about nonconstant
backgrounds as a first-law term, with the Yang--Mills term of Equation~\eqref{eq:Smatrix}. With \(X^a=x^a+A^a\) in the
matrix chart and the trace weighted by \(\rho\), the part of
\(\rho\,\eta_{ac}\eta_{bd}\{X^a,X^b\}\{X^c,X^d\}\) quadratic in \(A\) is bilinear in the first derivatives of \(A\),
with coefficients algebraic in the value of \(\omega\) (exact; the first derivatives of \(\Theta\) enter only its
Euler--Lagrange operator). So are the scalar density \(\rho\,G^{\mu\nu}\partial_\mu\phi\,\partial_\nu\phi\) and the
Maxwell--axion form of the connection sector in the paragraph on Moser variables. Their variations with respect to
\(G\) and their canonical tensors therefore contain no term \(t^{ij}\partial_i\partial_j\phi^2\), and relative to them
the Bisognano--Wichmann form of the preceding paragraph has no boundary term of the kind of
\(2\pi\xi\int\phi^2\). Such terms arise from a change of presentation: with \(\chi=\rho^{-1/2}\phi\) and
\(\rho=(\det G)^{1/4}\) the scalar density acquires \(\tfrac12\sqrt G\,G^{\mu\nu}V_\mu\partial_\nu\chi^2\), whose
variation with respect to \(G\) gives \(t^{ij}\) proportional to \(G^{ij}\) and a boundary density that does not
depend on the normal; and by the fixed-algebra identity of the preceding paragraph a change of presentation adds
nothing to \(\mathrm dS_D\).

\emph{Normal-dependent densities.} An improvement \(\partial^\alpha\partial^\beta(Y_{\mu\alpha\nu\beta}\phi^2)\) of
the stress, with \(Y\) a tensor with the symmetries of a curvature tensor, changes the boost integral of the flat
half-space by a boundary term proportional to \(\int Y(u,m,u,m)\,\phi^2\), with \(u\) the normal of the slice and
\(m\) that of the boundary in it; for \(Y_{\mu\alpha\nu\beta}=\xi(G_{\mu\nu}G_{\alpha\beta}-G_{\mu\beta}G_{\alpha\nu})\)
it is the term of the preceding paragraph. Were such a term, with \(\langle\phi^2\rangle\) of order \(\LUV^2\), a
contribution in addition to \(c\,A_G(\partial D)\), its part of that order would be
\(\int_{\partial D}Y(u,m,u,m)\,\mathrm dA_G\) with \(Y\) a smooth function of the value of \(\omega\) with values in
curvature-type tensors. For geodesic balls its term of order \(\ell^2\) is
\(\tfrac{4\pi}3\ell^2\,\mathrm{Ric}_Y(u,u)(p)\), with \(\mathrm{Ric}_Y\) the contraction of \(Y\) with \(G\). On the
directions of the paragraph on the defect the values \(\delta\omega(p)\) fill the tangent space of the level set of
\(\operatorname{Pf}\omega\), which contains values with \(\delta G\) not proportional to \(G\); stationarity of
\(\mathrm{Ric}_Y(v,v)/G(v,v)\) for every \(v\) gives
\(\delta\mathrm{Ric}_Y(v,v)\,G(v,v)=\mathrm{Ric}_Y(v,v)\,\delta G(v,v)\), and since \(G(v,v)\) is an irreducible
polynomial in \(v\), \(\mathrm{Ric}_Y=\kappa G\) with \(\kappa\) a function of \(\rho\). So
\(Y(u,m,u,m)=\kappa(\rho)/3+W(u,m,u,m)\), with \(W\) of zero contraction with \(G\); the first term is a coefficient
of the class of the paragraph on configuration-dependent area coefficients.

\emph{Order \(\ell^4\) about a constant block.} With \(E(v,w)=W(u,v,u,w)\), traceless on the slice, geodesic balls of a
smooth three-metric give
\[
  \int_{\partial D}E(m,m)\,\mathrm dA=\frac{4\pi}{15}\,\ell^4\Bigl[\nabla^i\nabla^jE_{ij}-\frac13R^{ij}E_{ij}\Bigr](p)
  +O(\ell^6),
\]
with no terms of order \(\ell^2\) or \(\ell^3\) (exact in Riemann normal coordinates). Every term built from the
Yang--Mills term and \(\eta\) is covariant under the rotations of \(\mathrm O(4)\) that act on the chart and the matrix
index together. At a value of \(\omega\) with \(\operatorname{Pf}\omega>0\) and distinct block values, the
curvature-type tensors invariant under its stabiliser form a four-dimensional space, and those of zero contraction are
spanned by the parts \(W_\pm\) of zero contraction of \(\omega_\pm\otimes\omega_\pm\), with \(\omega_\pm\) the parts of
\(\omega\) self-dual and anti-self-dual for \(G\) (exact at the blocks below). So \(W=f_+W_++f_-W_-\) with \(f_\pm\)
smooth functions of the value of \(\omega\). About a constant block the defect and the change of the term
\(\kappa(\rho)/3\) vanish at order \(\ell^4\) on the directions of the paragraph on the defect, so stationarity there
requires the first-order change of the bracket to vanish at \(p\). Take a slice whose normal lies in no plane
invariant under \(G^{-1}\omega\). In exact arithmetic at seven constant blocks (four random values and three rotated
block forms with block ratios \(2\), \(\tfrac{11}{10}\) and \(100\)), on the 38-dimensional space of two-jets at \(p\)
of closed \(\delta\omega\) with \(\delta\rho\) vanishing to second order and \(\delta\mathfrak J\) to first order, this
condition, with \(f_\pm\) and their first derivatives as unknowns, has rank \(12\) of \(14\), and its null space consists
of the derivatives along \(\mathrm d\operatorname{Pf}\), which these two-jets do not see; so \(f_+=f_-=0\) there. On
the same two-jets \(\delta R_\Pi(p)\) and the change of the term \(\kappa(\rho)/3\) vanish, and without
\(\delta\mathfrak J=0\) they do not; for a normal in an invariant plane the rank is \(6\). The constraints have rank
\(33\) of \(35\) at every block tested, with two relations that hold at every value of \(\omega\), the divergence of
\(\delta(\rho\mathfrak J)\) fixed by the second derivatives of \(\delta\rho\) and the gauge identity
\(\Theta^{\nu\lambda}\partial_\lambda\delta(\rho\mathfrak J^\nu)=0\); the
rank conditions are polynomial in the value of \(\omega\), so they hold off a proper algebraic subset, and \(f_\pm=0\)
at every value by continuity. A density of this form with a nonzero part \(W\) would therefore break at order
\(\ell^4\) the stationarity of the constant blocks, and the only densities of the class compatible with it change
\(c\) to \(c+\kappa(\rho)/3\), the class of the paragraph on configuration-dependent area coefficients, in which no
coefficient supplies the required term.

These statements are for the Poisson limit, the Euclidean section with \(\eta=\delta\), four matrix coordinates, the
Yang--Mills term, first order about the backgrounds stated, the balls, directions and two-jets of the paragraph on the
defect, and densities that are pointwise in the value of \(\omega\), quadratic in \(u\wedge m\) and covariant under the
joint rotations, with the order counting of the preceding paragraph; the reading of the improvement terms is by the
form of the flat half-space. Densities with other dependence on the normal or on derivatives of \(\omega\), regulator
data that break the joint covariance, the Gauss-law edge terms and the contact terms of the connection and tensor
blocks, extrinsic-curvature terms, non-pointwise terms and a change of the covariance of the state are not covered.
They do not compute the boundary terms of the modular Hamiltonian about nonconstant backgrounds, do not supply a
further first-order contribution that cancels the defect, and do not derive Assumption~\ref{ass:EE}.
Problem~B remains open and PROGRAMME CONDITIONAL.
```

(The fenced block equals `payload_src_r1.tex`; the generator converts it to CRLF.)

**Stale passages elsewhere:** none edited.

- The item-199 paragraph's "Boundary terms whose coefficients depend on the normal ... are not covered" remains true of that paragraph. The new paragraph covers part of it.
- The item-270 paragraph's "A coefficient that depends on the normal of ∂D ... not covered" likewise stays accurate for its own scope.
- No replacement is proposed. Possible later tidy: a pointer from the 270 paragraph. Not needed.

## Verification scripts

All are in `proposals/287-b-kref-normal-boundary/`. Run from that folder unless stated. All runs finish in under 1 minute, except the cert at about 5 minutes.

| Script (sha1) | Checks |
|---|---|
| `verify_287.py` (9c8bdc0e…) | Parts A (lemma W_aniso, tooth), B (stabiliser classification), C (ℓ² lemma), D (constant-block test, controls, teeth, universal relations) |
| `check_direct_287.py` (d309e3d5…) | Independent direct jet evaluation of X[E](p) vs the linearised columns, including a non-admissible tooth |
| `q1_action_287.py` (46a1b1fb…) | Q1 action structure, with EL tooth |
| `explore_noncov_287.py` (82a93a3b…) | Exploratory H3 relaxation (record only) |
| `make_payload_r1.py` (1bc6707f…) | Payload generator |

**Reproduction pack:**

1. **Random backgrounds.** `python verify_287.py 3 11 29 47 > verify_287_random.out` (sha1 e58098fb…). Expected invariants:
   - Part A: `l^2 coeff = 0, l^3 coeff = 0, l^4 residual = 0` at seeds 3, 11, 29; `TOOTH ... = -71*pi/375`.
   - Per background:
     - `slice normal adapted ...: False`;
     - `stabiliser dim = 2; invariant S^2(Lambda^2) dim = 5`;
     - `Weyl traces = 0, 0; rank(W+, W-) = 2`;
     - `dim ker dPf = 5; delta G not prop. ... [True]*5; joint l^2 system nullity = 2 ..., b forced 0: True`;
     - `E± h-traceless at p: 0, 0; first-order trace ... '0'×6 / '0'×6`;
     - `107 potential parameters ... two-jets of delta omega: 38 (float rank 38)`;
     - `divergence identity ...: True`;
     - `constraint rank = 33 of 35 rows; gauge identity ...: True`;
     - `POSITIVE CONTROL isotropic ... on admissible 0 ... without delta J = 0 NONZERO`;
     - `control: delta R_Pi(p) on admissible = 0; tr(delta Ric) - delta R = 0`;
     - `general unknowns=14 rank=12 nullity=2; every null vector has f±=0 ...: True; all null vectors trivial ...: True`;
     - `general +ctrl ... rank=12 nullity=3`;
     - `covariant unknowns= 4 rank= 4 nullity=0`;
     - `covariant +ctrl ... nullity=1`;
     - `TOOTH without delta J = 0: dim = 125, delta R_Pi(p) NONZERO`.
2. **Block backgrounds.** `python verify_287.py r:1:2 r:1:11/10 r:1:100 b:1:2 > verify_287_blocks.out` (sha1 fa972c0f…).
   - The three rotated blocks show the same invariants as item 1.
   - The aligned block b:1:2 shows `adapted ...: True`, `general ... rank= 6 nullity=8`, `covariant ... rank= 2` (the documented adapted-normal degeneracy).
   - Off-default values welcome: any seed, or `r:t1:t2` with t1·t2 > 0.
3. **Independent direct check.** `python check_direct_287.py 3 2` and `python check_direct_287.py 47 2` (combined output `check_direct_287.out`, sha1 52014e0e…). Expected: every line `AGREE=True` (8 lines); `dR=0` on admissible lines; f± nonzero on the random admissible combination; all three nonzero on the non-admissible tooth.
4. **Q1.** `python q1_action_287.py`. Expected: `(1) ... 0`, `(2) ... False`, `(3) TOOTH ... 24`.
5. **Exploratory.** `python explore_noncov_287.py 3`. Expected: `numerical rank = 21 ... nullity = 126` (147 columns, with one redundant basis element), `rank of the Weyl parts ... = 10`.
6. **Payload.** From the repo root, `python proposals/287-b-kref-normal-boundary/make_payload_r1.py`. Output (`make_payload_r1.out`):
   ```
   anchor follows the item-199 paragraph directly: OK
   payload guards: CLEAN
   CTRL-FIRED bom / bare-lf / bare-cr / control-byte / double-blank / trailing-ws / label:no-such-label-kit /
     display-balance / inline-balance / brace-balance / long-inline / non-ascii / start / closer / closer-count /
     closure-claim / process-language / new-label / escape-tail / inline-split / double-backslash-cmd / orphan-name
   backslash-survival: CLEAN ; CTRL-FIRED backslash-survival
   status-vocabulary: [b'PROGRAMME CONDITIONAL'] ; CTRL-FIRED status-vocabulary
   preceding-count guard: CLEAN ; CTRL-FIRED preceding-count
   next paragraph refers to "preceding paragraph": False
   PRE   sha1 3aa45e0ba8ae645d9308567a0eee02d87d2afe94  1607401 B
   INS   sha1 3c927ef91829cf01d2ea56858acf23f650502fc8  7309 B  CRLF=75
   POST  sha1 330e3dad2e18f70415da1ca757e05de586cb8b5a  1614710 B
   anchor PRE line 4925, POST line 5000 ; payload POST lines 4925-4999 ; POST slice check: OK
   ```
7. **Cert.** `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/287-b-kref-normal-boundary/appH-microscopic-proofs-spliced-r1.tex --probe "Normal-dependent boundary densities" --probe "about a constant block" --probe "Replica insertion identity"`. Result in `cert-r1.log` (see the CERT line appended below).

CERT (`cert-r1.log`): POST 330e3dad2e18f70415da1ca757e05de586cb8b5a (1,614,710 B); pdflatex; bibtex; pdflatex; pdflatex rc=[0, 0, 0, 0]; undefined citations 0, undefined references 0, multiply defined 0; bibtex warnings 0; Overfull hbox total 0, > 2.0pt 0; 655 pages; probes 1 / 4 / 1; throwaway git diff --check rc=0 (control FIRED); scratch trees removed; **CERT PASS**. An earlier attempt failed only because one probe was a TeX-source string, which cannot match PDF text; the payload was the same.

## Decisions Taken

- **D1. Q1 answer route.** I decided to answer Q1 by the structure of the action (derivative order of coefficients) rather than by computing K_ref about nonconstant backgrounds, which is not constructible without Problem A. This is the decisive structural fact, and it explains why the 199 paragraph's "no independent ξ" generalises to "no improvement at all".
- **D2. Class for Q2.** I chose Y(u,m,u,m), curvature-type Y as a function of the value of ω. This is the exact form an improvement-term boundary density takes, and it is the full l ≤ 2 content (S²(Λ²) decomposition). Rejected: the larger R6 class of item 270, which also depends on (ω, u) invariants. Its constant-block content was not isolated there, and its coverage claim was weaker.
- **D3. Decisive datum.** I used the constant block rather than nonconstant two-jets. It gives an exact, coverage-complete test (in the covariant class) without floating-point span residuals. Nonconstant tests are deferred to avenue 1, where they are needed.
- **D4. Covariance.** I stated joint O(4) covariance as a hypothesis and measured its relaxation (exploratory) rather than claiming it is forced. Regulator data of a Problem-A cut may break it (item 284).
- **D5. Payload size.** A single paragraph of 7.3 KB. Trimming the Q1 part would lose the derivation that answers the dispatch question 1, so it was kept.

## Milestone assessment

Routine. A bounded obstruction with a classification sub-lemma. No critical-path step is derived.

## Status-label recommendation

- Current critical-path list (ch17 L656–686 and the ledger): A, B, C, D1, E, F, G-derived, N.
- Affected label: Problem B only, unchanged (OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL). No change recommended.

## Author decision needed

None.

## Remaining open step

- To close the defect sub-target, a first-order contribution to δS_D cancelling c·(4π/15)ℓ⁴δ[𝔖_nn](p) must still be derived. The candidates are now confined to:
  - (1) covariance-breaking edge data of a nonconstant-Θ subsystem (Problem A gate), tested about nonconstant backgrounds;
  - (2) covariance-changing vacuum-character-preserving state families;
  - (3) edge/contact terms of the connection and tensor blocks (F-coupled);
  - (4) non-pointwise terms;
  - (5) extrinsic-curvature terms.
- Beyond that, Problem B's Missing step (δS_D = 0 from the microscopic dynamics, and the area-term map to the emergent metric) is untouched.

## Special instructions for the gatekeeper

- **Must not be asserted:**
  - that boundary terms of K_ref about nonconstant backgrounds were computed;
  - anything about covariance-breaking densities beyond "not covered" (C11 is exploratory, record only);
  - that the flat-half-space improvement/BW statement is a statement about G (it is by form).
- **Re-check C9's genericity step.** The claims are that rank C ≤ 33 universally (two relations: the divergence identity derived from ∂_μ(ρΘ^{μν}) = 0, and the gauge Noether identity), that the trivial g-directions are rows of C at every ω̄, and that lower semicontinuity of rank then gives a Zariski-open dense set where f± = 0. If you find the argument insufficient, the payload sentence "the rank conditions are polynomial ... at every value by continuity" can be narrowed to the sampled blocks without affecting the rest.
- **Re-check the ℓ² lemma's use of "every v"**: the defect paragraph requires cancellation "for every p and n", and the slice normal u is the "n" there.
- **Re-check the BW boundary formula for Y**, the sign relative to Lorentzian Y_{0101}, and that the payload only says "proportional to".
- **Off-default runs suggested:** `verify_287.py 5 101 r:2:7`; `check_direct_287.py 11 3`; `explore_noncov_287.py 11`.
- **Overlap with the 270/271 classes:** the isotropic part is deferred to 270 (not re-attempted); no 271 class is used.
