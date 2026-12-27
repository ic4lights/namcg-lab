VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/1

## Verdict
The mathematics holds, and I checked the one step the researcher was unsure of, the Zariski extension: the two relations it needs hold symbolically at every value of ω. Four wording fixes are still needed before acceptance: one major and three minor. The major one is that the payload presents joint O(4) covariance, the hypothesis that carries the whole result, as a fact.

## Source reading
Digest + targeted reads. `make_digest.py --check` printed DIGEST CURRENT. Live appH is 3aa45e0ba8ae645d9308567a0eee02d87d2afe94 / 1607401, which matches the dispatch. `chapters/` and `bib/` have uncommitted changes, which is expected.

No full scan. This paragraph adds no definition, assumption, scope or status text, and the next 3(a) scan falls at ordinal 202.

Passages read in full:
- appH L2355–2392: the Problem B ledger label and its Missing step.
- appH L3745–3819: the Einstein form, small balls and entropy.
- appH L3820–3875: the defect "as a first-law term" and its three candidates.
- appH L3877–3928: configuration-dependent area coefficients (item 270).
- appH L3930–3967: the Adler–Zee split.
- appH L4857–4925: the item-199 paragraph and the anchor.
- appH L5176: the Moser-variables paragraph.
- ch03 L139–157: eq:Smatrix.
- ch06 L170–260: eq:HD-boost and eq:first-law.
- ch17 L118–136 and L668–686.
- proposals/285-b-neighbouring-vacua/review-r2.md.
- frontier.yaml: the edge `B.kref-boundary-operators-smatrix-fluctuations-tnn-phi2` and the post-285 notes.

No file was unreadable.

## Claim under review
**The claim.**
- In the matrix-chart, scalar and Maxwell–axion presentations of the Yang–Mills fluctuations of eq:Smatrix there are no improvement terms t^{ij}∂∂φ².
- A change of presentation adds nothing to dS_D (item-199 lemma), and the χ-rescaling gives only isotropic t ∝ G.
- Normal-dependent densities ∮Y(u,m,u,m)dA_G are excluded as the missing ℓ⁴ term when Y is pointwise in ω, of curvature type, and jointly O(4)-covariant.
- What survives is c → c + κ(ρ)/3, which is the item-270 class.

**The original target** is the "further first-order contribution" that the defect paragraph needs (L3837–3840), within Problem B's Missing step.

**Problem B, verbatim:** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived." ch17 L121–123 agrees ("CRITICAL PATH; OPEN"). ch17 L683–686 adds that a B derivation which invokes ass:dictionary is DERIVED only after A.

## Checks performed
1. **Reproduction pack, off-default parameters.**
   - `verify_287.py 5 101 r:2:7 r:-1:-3`. Every invariant reproduced on all four backgrounds:
     - stabiliser dim 2; S²(Λ²) invariants 5; Weyl traces 0; rank(W±) = 2;
     - ker dPf = 5, with δG not ∝ G; joint ℓ² system nullity 2, b forced to 0;
     - 38-dimensional space of two-jets; constraint rank 33/35; both relations True;
     - isotropic control 0 (NONZERO without δ𝔍 = 0); δR_Π control 0;
     - general class rank 12, nullity 2, all null vectors trivial; covariant class rank 4/4;
     - tooth NONZERO; Part A residual 0; Ricci-weight tooth −71π/375.
   - `check_direct_287.py 11 3`: 5/5 AGREE, including the non-admissible tooth.
   - `q1_action_287.py`: output byte-identical to the recorded `.out`.
   - `explore_noncov_287.py 11` (record only): rank 21, nullity 126, Weyl rank 10. This reproduces the seed-3 finding at another seed, in floating point.
   - The recorded `verify_287_blocks.out` confirms the aligned block b:1:2 degenerates (general rank 6, covariant rank 2).
2. **Re-derivation 1: no t∂∂φ² terms.**
   - {X^a,X^b} = Θ^{ab} + Θ^{aν}∂_νA^b − Θ^{bν}∂_νA^a + O(A²). The ρ-weighted square is therefore bilinear in ∂A at quadratic order, with coefficients algebraic in Θ. Confirmed.
   - Varying an algebraic background inside a first-derivative bilinear, or forming its canonical tensor, produces no ∂∂(φ²) term.
   - The Moser form carries "a term proportional to 𝔍" (L5176), whose coefficient involves ∂ω. That form is reached from the matrix chart by the substitution A = a·ω, so it is a change of presentation. The matrix-chart statement is the primary one. Confirmed.
   - **Cubic C term.** It is not covered, and that is legitimate: the defect setting is "the Yang–Mills term for the tree-level equation" (L3808). The payload says "the Yang--Mills term" both in its opening sentence and in its scope sentence, so the exclusion is stated, though only implicitly.
3. **Re-derivation 2: change of presentation.**
   - ρG∂φ∂φ with φ = ρ^{1/2}χ and √G = ρ² gives √G[G∂χ∂χ + ½G V∂χ² + ¼|V|²χ²]. Confirmed.
   - With V = ¼∂ ln det G, the G-variation of the middle term is −⅛ tr(δG) ∂_μ(√G G^{μν}∂_νχ²). This is t ∝ G, so the boundary density does not depend on the normal. Confirmed.
   - Rescaling by a c-number leaves the local algebra and the state unchanged, so dS_D is unchanged by L4875–4877.
4. **Re-derivation 3: the BW boundary density and the classification.**
   - ∫₀^∞ x∂²f = f(0), and the transverse derivatives integrate to zero. So the boundary density is Y_{0101}φ² = Y(u,m,u,m)φ². Confirmed; the payload says only "proportional to".
   - Torus stabiliser T² acting on Λ₊ ⊕ Λ₋: invariants in S²Λ₊ (2) + S²Λ₋ (2) + Λ₊⊗Λ₋ (1) = 5. Removing Λ⁴ leaves 4: scalar, Ric° ∝ γ°, W₊, W₋. Confirmed.
   - ω₊ ∝ 1/t₁ + 1/t₂ and ω₋ ∝ 1/t₁ − 1/t₂ in a G-orthonormal frame. Both are nonzero exactly when Pf > 0 and |t₁| ≠ |t₂|. Confirmed.
5. **Re-derivation 4: the ℓ² lemma.**
   - Σ_m Y(u,m,u,m) = Ric_Y(u,u), so the ℓ² term is (4π/3)ℓ² Ric_Y(u,u). Confirmed.
   - A positive-definite quadratic form in 4 variables has rank 4. It therefore cannot factor, even over ℂ, so it is irreducible. Confirmed.
   - For a fixed slice the conormal ν is held fixed and u = G⁻¹ν/|ν|. The correct stationarity equation is therefore in Ric♯ and G⁻¹(ν,ν), not in the fixed-v form that the payload writes (finding m2). The same irreducibility argument still forces Ric_Y = κG.
   - The level sets Pf = const > 0 are connected, so dκ ∥ dPf gives κ = κ(ρ).
6. **Re-derivation 5: the genericity step, which the researcher asked me to check.**
   - My script `gk287/ident.py` takes a generic symbolic ω (6 symbols) and a generic closed two-jet (A cubic, 80 coefficients). For every ω, the gauge identity Θ^{νλ}∂_λ∂_μδ(ρG^{μν}) = 0 and the divergence identity ∂∂δ(ρG⁻¹) + (PPᵀ/ρ²)∂∂δPf = 0 hold identically: 0 nonzero coefficients for each.
   - Teeth fire: flipping the sign gives 76 nonzero coefficients, and replacing Θ by G⁻¹ gives 76.
   - The two relations are independent: one has antisymmetric coefficients Θ on the ∂δ(ρ𝔍) rows; the other has the trace plus the δρ rows. So rank C ≤ 33 everywhere.
   - The trivial g-directions along dPf equal Ē^{ij}∂_i∂_jδPf, which vanishes on every admissible jet at every ω. So the restricted rank is at most 12 everywhere.
   - Restricted rank = rank[C;F] − rank C ≥ rank[C;F] − 33. The condition rank[C;F] ≥ 45 says some minor is nonzero; this is Zariski-open, since the entries are rational with denominators powers of Pf and det h. The samples show it is non-empty.
   - Hence the restricted rank is 12 on a dense set, f± = 0 there, and f± = 0 on all of Pf > 0 by continuity.
   - **Gap:** for Pf < 0, ρ = |Pf| turns the entries into different rational functions, so the reflection argument is needed. It needs covariance under det −1 elements, which the payload's "rotations of O(4)" leaves ambiguous (finding m3).
7. **Mechanics.**
   - `payload_kit.py selftest`: SELFTEST PASS (23 controls).
   - `make_payload_r1.py`: rc 0, output identical to `make_payload_r1.out`, files byte-identical afterwards.
   - **My own POST.** Anchor found once, at PRE L4925, preceded by `\r\n\r\n`. My CRLF conversion of `payload_src_r1.tex` gives INS 3c927ef91829cf01d2ea56858acf23f650502fc8 / 7309 (75 CRLF, 0 non-ASCII). POST is 330e3dad2e18f70415da1ca757e05de586cb8b5a / 1614710, anchor at POST L5000. There is no paragraph between the item-199 title and the anchor, and no triple CRLF. All of this matches the pack.
   - **Cert** (scratchpad `gk287/cert`): rc [0,0,0,0]; 0 undefined and 0 multiply-defined references; Overfull hbox total 0 (none above 2pt); 655 pages; probes 1/4/1; diff-check control FIRED; CERT PASS.
8. **Labels and citations.** eq:Smatrix (ch03:143) and ass:EE (ch06:71) exist. No new labels or citations, so citecheck is not needed. No process language. There is exactly one closer, the house form (closer consolidation is an author-only deferred item).

## Findings
- **M1 (major; payload, "Order ℓ⁴" block).**
  - Finding: the sentence "Every term built from the Yang--Mills term and η is covariant under the rotations of O(4)…" is followed by "So W = f₊W₊ + f₋W₋".
  - Reason: this reads as though covariance of the density had been derived. Item 284 shows that cut data (h) are not built from the action and η, and the exploratory run shows that without covariance all 10 Weyl components survive. Covariance is hypothesis H3, and it must be stated as one where it is used. The scope sentence alone is not enough.
  - Action: apply snippet A.
- **m1 (minor; "Normal-dependent densities").**
  - Finding: "its part of that order would be ∫Y dA_G with Y a smooth function of the value of ω" presents H1 (pointwise in ω) as a consequence.
  - Action: apply snippet B.
- **m2 (minor; ℓ² sentence).**
  - Finding: the payload writes stationarity of Ric_Y(v,v)/G(v,v) at fixed v. For a fixed slice the conormal is what stays fixed.
  - Reason: the conclusion is unchanged, but the equation as written is not the stationarity condition.
  - Action: apply snippet C. Part C of the script checks the v-form; no new script is required.
- **m3 (minor; genericity sentence).**
  - Finding: "the rank conditions are polynomial" is imprecise (the entries are rational), and "at every value" silently includes Pf < 0, which needs the reflection.
  - Action: apply snippet D. It also needs O(4) to mean all of O(4), which snippet A supplies.
- **Optional, not blocking.**
  - In Q1, "variations with respect to G" is loose for the matrix-chart density, whose coefficients are functions of Θ. "with respect to the background" would be exact.
  - The cubic-term exclusion could be made explicit.

## Scope of what is established
**Established**
- The quadratic Yang–Mills fluctuation density in the matrix chart is first-derivative and algebraic in ω.
- The χ-rescaling gives an isotropic t ∝ G.
- A change of presentation adds nothing to dS_D (item-199 lemma).
- The torus-invariant classification {scalar, γ°-Ricci, W₊, W₋}.
- Lemma W_aniso.
- The two universal constraint relations; I verified these symbolically for generic ω.

**Derived within the class**
- Ric_Y = κ(ρ)G.
- Under joint O(4) covariance, the requirement of constant-block stationarity at every value, and non-adapted normals (required anyway, because the condition is for every n): f± = 0 on Pf > 0 by the Zariski and continuity argument, which is now airtight, and on Pf < 0 by reflection.

**Conditional or by form**
- Reading the improvement boundary terms on G is by the form of the flat half-space. The payload's scope sentence says so correctly.
- That the surviving class does not supply the term rests on the merged item-270 result, which is itself floating-point on tested two-jets.

**Classification:** PROGRAMME-CONDITIONAL bounded obstruction, within exactly the 270 class plus the pointwise, quadratic-in-u∧m, jointly covariant class. Nothing is DERIVED. **Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.** No label change.

**The "carries over to A" remark (proposal only, not in the payload)** must be tiered as follows. *If* stationarity holds at the constant blocks and the edge density is pointwise and quadratic in the binormal, then a Jordan-cut regulator density either breaks joint covariance or has no dependence on the normal. This is conditional on H1, H2, H5 and H6, and it is not a result about A.

**Open avenues, ranked:**
1. Covariance-breaking regulator or cut data (relaxes H3). This is the only pointwise class that survives the constant block; the survival is exploratory and floating-point, at two seeds. It needs a nonconstant-background span test, and it is A-gated.
2. Covariance-changing state families that preserve the vacuum character. Settle the overlap with the 271 class first.
3. Gauss-law edge and contact terms, including the Belinfante term found in Q1. F-coupled.
4. Non-pointwise UV/IR terms (relaxes H1).
5. Extrinsic-curvature terms of the ABCH type.
6. Harmonics with l ≥ 4 (relaxes H2). Low priority.

## Recommended disposition
Revise in r2: apply snippets A–D verbatim (they are whitespace-insensitive replacements in `payload_src`), then regenerate the payload, POST and cert. No re-derivation is needed. Integrator instructions and ledger wording will follow at ACCEPT.

## Corrected snippet
None of these needs new physics. Snippet A states H3 as a hypothesis, which is an existing hypothesis made explicit.

**A.** Replace
`Every term built from the Yang--Mills term and \(\eta\) is covariant under the rotations of \(\mathrm O(4)\) that act on the chart and the matrix index together.`
with
`Let the density be covariant under the transformations of \(\mathrm O(4)\) that act on the chart and the matrix index together, as every term built from the Yang--Mills term and \(\eta\) alone is.`

**B.** Replace
`Were such a term, with \(\langle\phi^2\rangle\) of order \(\LUV^2\), a contribution in addition to \(c\,A_G(\partial D)\), its part of that order would be \(\int_{\partial D}Y(u,m,u,m)\,\mathrm dA_G\) with \(Y\) a smooth function of the value of \(\omega\) with values in curvature-type tensors.`
with
`Let such a term, with \(\langle\phi^2\rangle\) of order \(\LUV^2\), be a contribution in addition to \(c\,A_G(\partial D)\) whose part of that order is \(\int_{\partial D}Y(u,m,u,m)\,\mathrm dA_G\), with \(Y\) a smooth function of the value of \(\omega\) with values in curvature-type tensors.`

**C.** Replace
`stationarity of \(\mathrm{Ric}_Y(v,v)/G(v,v)\) for every \(v\) gives \(\delta\mathrm{Ric}_Y(v,v)\,G(v,v)=\mathrm{Ric}_Y(v,v)\,\delta G(v,v)\), and since \(G(v,v)\) is an irreducible polynomial in \(v\), \(\mathrm{Ric}_Y=\kappa G\) with \(\kappa\) a function of \(\rho\).`
with
`with \(k\) the conormal of the slice and \(\mathrm{Ric}^\sharp_Y=G^{-1}\mathrm{Ric}_YG^{-1}\), \(\mathrm{Ric}_Y(u,u)=\mathrm{Ric}^\sharp_Y(k,k)/G^{-1}(k,k)\); its stationarity for every \(k\) gives \(\delta\mathrm{Ric}^\sharp_Y(k,k)\,G^{-1}(k,k)=\mathrm{Ric}^\sharp_Y(k,k)\,\delta G^{-1}(k,k)\), and since \(G^{-1}(k,k)\) is an irreducible polynomial in \(k\), \(\mathrm{Ric}_Y=\kappa G\) with \(\kappa\) a function of \(\rho\).`

**D.** Replace
`the rank conditions are polynomial in the value of \(\omega\), so they hold off a proper algebraic subset, and \(f_\pm=0\) at every value by continuity.`
with
`since the entries are rational in the value of \(\omega\) and the rank of a matrix does not drop near a point, the rank \(12\) holds off a proper algebraic subset of the values with \(\operatorname{Pf}\omega>0\), so \(f_\pm=0\) at every such value by continuity, and at the values with \(\operatorname{Pf}\omega<0\) by a reflection, which exchanges \(W_+\) and \(W_-\).`

Files:
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\287-b-kref-normal-boundary\proposal-r1.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\287-b-kref-normal-boundary\payload_src_r1.tex`
- `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk287\ident.py` (universality check)
- `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk287\post.py` (independent POST)
