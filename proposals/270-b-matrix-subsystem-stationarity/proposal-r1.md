# Proposal 270-b-matrix-subsystem-stationarity, round 1

## Result

The target was a positive one: replace the geometric-ball entropy functional by a matrix-subsystem functional, and find a first-order variation that cancels the small-ball defect (4π/15) ℓ⁴ c δ𝔖_nn of items 265/266. This package does not reach that target.

**What a matrix-subsystem functional changes at order Λ_UV².** A matrix-algebra regulator does not have to give a constant area coefficient. The G-volume per matrix state, (2π)²ρ (appH L2884), varies about nonconstant backgrounds. The locality paragraph (appH L2875-2879) already records the pointwise form ∫_{∂D} c dA_G. So the first new ingredient that a matrix-subsystem functional brings at order Λ_UV² is a **configuration-dependent area coefficient**. I attacked that ingredient directly and obtained four things.

1. **Lemma W (established, exact).** For geodesic balls of any smooth 3-metric and any smooth weight c:
   ∫_{∂B_ℓ} c dA = 4πℓ²c(p) + ℓ⁴[(2π/3)Δc − (2π/9)cR](p) + O(ℓ⁶).
   At fixed volume, if c is unchanged to second order at p, the first variation is
   −(2π/15)ℓ⁴c(p)δR_Π + (2π/3)ℓ⁴(δΔ)c + O(ℓ⁶).
   This generalises the constant-c formula of items 256/265 to arbitrary weights.
2. **Lemma R (derived within the class: ℓ² selection).** On the admissible directions of item 265, the values δω(p) fill exactly the 5-dimensional tangent space of the level set Pf ω = Pf ω(p). This was checked at 24 backgrounds, with the annihilator of the image equal to ∇Pf to 4e-9. Hence an isotropic coefficient that is a local function of the value of ω passes order ℓ² if and only if it is a function of ρ alone. The matrix-state density (2π)²ρ is the only pointwise regulator variable that survives.
3. **Reduction (established).** For c = c₀e^{F(ln ρ)} and balls/volume taken in any metric e^{2ψ(ln ρ)}G (including G), the fixed-volume ℓ⁴ variation is a nonzero multiple of
   δR_Π − a(δΔ)ln ρ − b δ(G_Π^{ij})V_iV_j.
   Here a and b are constants. So stationarity holds only if δR_Π lies in the span of two first-derivative functionals.
4. **Bounded obstruction (derived within the class, numerical at two-jets).**
   - Setup: exact on-shell rational backgrounds (anisotropic and isotropic, three gradient scales, three seeds: 18 backgrounds), with the full ~102-dimensional admissible direction space at each.
   - Result: the relative distance of δR_Π(p) from that span is 0.244 to 0.708.
   - The dilaton part alone, −2δ[−∇_n∇_n ln ρ + ½□ ln ρ], is not in the span either (0.090 to 0.660).
   - Controls: a synthetic member of the span gives ≤ 8.8e-16; a random functional gives ≥ 0.97; at the constant block everything vanishes (≤ 2.3e-14).
   - **No ρ-dependent coefficient, under any ρ-conformal ball prescription, supplies the compensator.**

**What is new relative to item 266.**
- Item 266's class had a constant coefficient c: constant proper-time limits, the vacuum family, coherent shifts and the tree-density stress.
- This package covers every isotropic, pointwise coefficient built from the background value of ω. That includes:
  - configuration-dependent proper-time limits (review-266-r2 relaxation 4, at the isotropic pointwise level);
  - a regulator set by the matrix-state density;
  - an isotropic Gauss-law edge count (SME R3);
  - the conformal frames e^{2ψ(ρ)}G, for example Steinacker-type effective metrics.
- It also says **why** the class fails: the two functionals contain only δω and ∂δω at p, while δR_Π contains ∂∂δω.

**Where the compensator must sit.** It must carry second-derivative content at the edge, or come from the state. The concrete positive-aimed candidate this identifies is an **edge density that depends on the binormal of ∂D relative to ω**: a Noether-charge (Iyer–Wald-type) density of the action as a functional of the coframe ω, or a Gauss-law string-crossing count that depends on the symplectic flux through the edge plane. Its constraints are derived here (Remaining open step).

Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. Nothing is closed.

## Target and status

- **Problem.** Problem B, appH `sec:status-B` (L2199-2234; live appH sha1 85ed18dc29cb0a38d499d0f9831d4d2f8344acca, re-hashed, 1,524,996 B).
- **Ledger label (L2202-2205, verbatim).** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **ch17 (L124-140).** "CRITICAL PATH; OPEN." Closure requires fixed-volume variations of the tensor (non-conformal) block derived from the microscopic action, a specified map g⁽⁰⁾ ↦ g, and no use of an already-existing metric.
- **ch17 L33-34.** m_T = 0 (thm:mT) is listed as closed only as an argument from named hypotheses. Consistent.
- **Original target (L2225-2234).** Derive δS_D = 0 for the allowed fixed-volume variations from the microscopic dynamics, establish the area contribution and its relation to the emergent metric, and do so without presupposing that metric.
- **Dependencies.**
  - ass:EE (ch06 L71), def:rhoD (ch06 L127-145), def:allowed (ch06 L314).
  - Problem A: the bounded-region subsystem for nonconstant Θ needs the joint calculus (appH L2997-3001), which is author-parked.
  - Problem F: the value of c.
  - Problem E: the Lorentzian sign.
- **Discrepancies.** None between ch17 and appH. As in reviews 266/267, ch06 eq:ball-moment / δA|_V carries the Lorentzian sign convention (−4π/15 δG_uu), while items 265/266 use the Euclidean +4π/15 δEin_nn. This package uses only intrinsic slice quantities (δR_Π) and inherits the 265/266 convention. No new sign is asserted.
- **Classification of this package.** PROGRAMME-CONDITIONAL. It is a derivation within the class plus a bounded obstruction. It is not DERIVED for Problem B.

## Source reading

**Digest + targeted reads.** `make_digest.py --check` printed DIGEST CURRENT. The tree is dirty from the accepted integrations 266-269. The digest-check is not evidence of freshness on a dirty tree, so I re-hashed appH (85ed18dc…, matching the dispatch pin).

**Read in full:**
- CLAUDE.md and MILESTONE.md.
- appH Problem B: L2199-2372, L2705-3014, L3285-3714. This covers:
  - the entry and the exact criterion;
  - small balls in a reflection plane;
  - locality of the Λ² term;
  - the Jordan cut;
  - the MI of the Jordan cut;
  - the transition-matrix reading (item 263);
  - the full-measure cut (item 264);
  - the nonconstant-background area change (item 265);
  - the Λ² defect as a first-law term (item 266).
- ch17 L19-45 and L110-140.
- ch06 L55-145 (ass:EE, diamonds, vol-exp, def:rhoD), L145-340 (eq:HD-boost, replica, eq:first-law, eq:ball-moment, eq:first-law-zero, def:allowed), and L380-513 (prop:ward, sec:ch6-bridge).
- proposals/266: review-r2.md (Findings, Scope, Open relaxations) and make_payload_r2.py.
- proposals/265: proposal-r2.md head, and the jet machinery jet2.py, onshell2.py, variation.py, variation2.py.
- Ledger blocks ## 263, 264, 265, 266 and 269.
- frontier.yaml: recommended_next_target_post269 (edge B.stationarity-ass-ee-matrix-subsystem-functional-nonconstant-background).
- reports/sme-scout-20261222-0934.md in full.

**Labels used** (checked with `scripts/label_index.py`):
- ass:EE (ch06:71)
- eq:LUV-def (ch03:119), not used in the payload

**Not a full scan.** No definition, assumption, scope or status passage is changed, so 3(c) is not triggered.

## Research and reasoning

### R0. Which functional, and what is new in it

ass:EE (ch06 L71-83) uses S_D of ρ_D on 𝒜_D. In Presentation A, 𝒜_D is generated by spectral projections of the X̂^μ (ch06 L123-126).

The constructed matrix subsystem is the Jordan cut 𝒜^J_D (appH L2912-3013). At the constant block its replica entropy has the Λ² term c·A_G(∂D) (L2952-2958), and its mutual-information regularisation I_δ has the same area structure with no proper-time limits (L3285-3384). For nonconstant Θ the cut needs the joint calculus of the non-commuting J_μ (L2997-3001). That is Problem A, and it is author-parked.

So "the matrix-subsystem functional about a nonconstant background" is not constructed in the manuscript, and I do not construct it here. The derivation-first question I can answer is this: **which first-order terms can a matrix-subsystem functional add to c·A_G that a geometric-ball functional lacks, and can any of them cancel the defect?** Three mechanisms give a matrix subsystem something the doubled-chart replica entropy lacks at order Λ²:

- **(m1) Regulator set by the matrix states.** The G-volume per state is (2π)²ρ (L2884), so the coefficient becomes c(x).
- **(m2) Gauss-law edge count** (Frenkel–Hartnoll; SME R3). Its coefficient depends on the background coupling, again c(x).
- **(m3) Anisotropy of the cut.** The planar blocks QφQ are shifted by ±θ₂|k₄|/2 (L2967-2978), and the matrix-basis cells have G-areas 2π/θ₁ and 2π/θ₂ in the two symplectic planes. This gives a coefficient that depends on the edge orientation.

(m1) and (m2), at the isotropic pointwise level, define the class treated here. (m3) is the top-ranked open avenue.

A first-order **state** term of the matrix subsystem beyond the vacuum family and coherent shifts is the remaining class of item 266. It is not attacked here (avenue 3).

### R1. Lemma W (weighted geodesic balls) — established

In Riemann normal coordinates at p of a smooth 3-metric:
- the geodesic sphere of radius r is |x| = r (Gauss lemma);
- the induced area element is dA = r²(1 − (r²/6)Ric(θ,θ) + O(r³))dΩ, because the tangential trace of R(·,θ,·,θ) is Ric(θ,θ);
- the order-r³ terms are odd.

Expanding c(rθ) = c + rθ^i∇_ic + (r²/2)θ^iθ^j∇_i∇_jc + O(r³) and using ∫θ^iθ^j dΩ = (4π/3)δ^{ij} and ∫(odd) = 0:

  ∫_{∂B_r} c dA = 4πr²c + r⁴[(2π/3)Δc − (2π/9)cR] + O(r⁶),  Vol(B_r) = (4π/3)r³ − (2π/45)Rr⁵ + O(r⁷).

**Fixed volume.** Suppose the variation leaves c unchanged to second order at p, so δc(p) = δ(∇c)(p) = 0 and the RNC Hessian is unchanged as a function. Fixing the volume gives δr = r³δR/90. Then

  δF|_V = 8πc r δr + r⁴[(2π/3)(δΔ)c − (2π/9)cδR] = −(2π/15)r⁴cδR + (2π/3)r⁴(δΔ)c + O(r⁶).

For constant c this is the −(2π/15)ℓ⁴δR_Π of appH L2742 and L3618. If δc(p) ≠ 0, a term 4πℓ²δc(p) is added. The volume adjustment enters only at order ℓ⁴.

Verified exactly in `ball_lemma.py`:
- 3 random rational Ricci tensors with random weights;
- a symbolic fixed-volume solve;
- a tooth: the wrong area element 1/3 gives residual −5πr⁴/8.

### R2. Lemma R (order ℓ²) — derived within the class

An isotropic coefficient c = C(ω(x)) gives the term 4πℓ²∂C·δω(p) at order ℓ². Every admissible direction of item 265 (δρ = 0 to second order and δ𝔍 = 0 to first order at p) has ∂Pf·δω(p) = δρ(p) = 0. Conversely, `rank_check.py` shows that the image {δω(p)} is the whole kernel of ∂Pf:
- at 24 backgrounds (3 seeds × aniso/iso × s ∈ {0, 1/10, 1/2, 1}), the image has 5 nonzero singular values and its annihilator is ∇Pf to 1 − |cos| ≤ 4.3e-9;
- at seed 8, s = 1/2 the fifth singular value is 1.2e-11. This is numerical conditioning of the constraint nullspace there (nullity 101 instead of 102); the annihilator still matches ∇Pf.

Hence the ℓ² term vanishes on all admissible directions if and only if ∂C ∥ ∂Pf at ω(p), that is, C is a function of ρ to first order at every point. This is the same selection the manuscript records for proper-time limits about the constant block (L2884-2892), now derived about nonconstant backgrounds. It is a positive constraint on any future Problem-A Jordan cut: an isotropic matrix regulator may depend on the background only through the state density ρ. A regulator depending on θ₁/θ₂ separately (for example the 2D matrix-basis cells) fails already at order ℓ² along the constant relative rescaling. The manuscript records this for the Λ-magnitude limits (L2890-2892).

### R3. Reduction to a span condition — established

Let c = c₀e^{F(ln ρ)}, and let balls and their volume be taken in g̃ = e^{2ψ}G with ψ = Ψ(ln ρ). Then ∫c dA_G = c₀∫w dÃ with w = e^{F−2ψ}. Lemma W in g̃ gives

  δS|_V = c₀[−(2π/15)ℓ⁴w δR̃_Π + (2π/3)ℓ⁴(δΔ̃)w] + O(ℓ⁶).

In 3D, R̃ = e^{−2φ}(R − 4Δφ − 2|dφ|²) (C3, verified in `ball_lemma.py`, with a tooth) and Δ̃w = e^{−2φ}(Δw + ⟨dφ, dw⟩). On admissible directions F, Ψ, w and ln ρ are unchanged to second order at p, so

  δR̃ = e^{−2ψ}[δR_Π − 4Ψ′(δΔ)ln ρ − (4Ψ″ + 2Ψ′²)δ(g^{ij})V_iV_j],  (δΔ̃)w = e^{−2ψ}[W′(δΔ)ln ρ + (W″ + Ψ′W′)δ(g^{ij})V_iV_j],

with W = ln w. Therefore δS|_V = −(2π/15)ℓ⁴c₀w e^{−2ψ}[δR_Π − a(δΔ)ln ρ − b δg^{ij}V_iV_j] + O(ℓ⁶), with constants a and b at p. The prefactor is nonzero whenever c(p) ≠ 0.

So **stationarity at order ℓ⁴ ⇔ δR_Π(p) ∈ span{L₁, L₂}**, where L₁ = (δΔ_Π)ln ρ(p) and L₂ = δ(G_Π^{ij})V_iV_j(p) are linear functionals on the direction space. Here L₁ = −h^{ij}∇_i∇_j ln ρ − (∇_ih^{ij} − ½∇^jh)∂_j ln ρ and L₂ = −h^{ij}V_iV_j with h = δG|_Π, so both contain only δω(p) and ∂δω(p). For any fixed (F, Ψ), a and b are fixed at a given background point. So a common (a, b) must work for all directions at that point, which is a least-squares test.

### R4. The span test — derived within the class (numerical on exact two-jets)

`crho_span.py` reuses item 265's verified jet machinery (byte-identical copies, hashes below):
- exact rational backgrounds ω̄ = w₀ + dϖ̄ with 𝔍 = ∂𝔍 = 0 at p;
- the slice x² = 0 (0-based index 1) totally geodesic at p, enforced by Γ¹_{ij}(0) = 0;
- the full admissible nullspace (35 constraints; nullity 101-102), computed in floating point.

At each of 18 nonconstant backgrounds it evaluates on every nullspace basis vector:
- δR_Π(p);
- −2δEin_nn(p), as a Gauss control: agreement ≤ 1.0e-15 relative;
- L₁ and L₂;
- the dilaton part δ𝔖^ρ_nn with 𝔖^ρ_nn = −∇_n∇_n ln ρ + ½□ ln ρ.

Results (`crho_span_out_{5,8,21}.txt`):

| quantity | range over the 18 nonconstant backgrounds |
|---|---|
| RES_full = dist(δR_Π, span{L₁, L₂}) / ‖δR_Π‖ | 0.2440 – 0.7080 |
| RES_dilaton (−2δ𝔖^ρ_nn) | 0.0901 – 0.6670 |
| RES_torsion (−2δ(𝔖 − 𝔖^ρ)_nn) | 0.2729 – 0.9468 |
| best-fit (a, b) | varies with the background: a ∈ [−4.30, −1.54], b ∈ [−2.04, +1.91] |
| positive control (1.7L₁ − 0.4L₂) | residual ≤ 8.8e-16, coefficients recovered exactly |
| tooth (random functional) | residual ≥ 0.970 |
| constant-block controls (6) | max\|δR_Π\| ≤ 2.3e-14 |

The constraint residual of every direction is ≤ 9.5e-12.

**Reading.** δR_Π(p) is not in the span at any background tested. Even the best (a, b) leaves 24-71 % of the defect. Even the purely dilaton part of the defect is not cancelled.

**Mechanism.** δR_Π contains ∂∂δω(p). The admissible constraints tie some second derivatives to lower jets, but not enough to put δR_Π into a 2-dimensional span of first-derivative functionals.

### R5. Hypothesis list of the obstruction and forks (directive 2026-10-15)

The obstruction depends on these hypotheses. H1-H6 and the two-jet qualifier are item 265's class.
- (h1) Isotropy: c does not depend on the normal of ∂D.
- (h2) Locality and pointwise dependence on the value of ω (no derivatives of ω in c, no ℓ-dependence).
- (h3) Order Λ_UV²: the area term only.
- (h4) Ball prescription in the family e^{2ψ(ρ)}G.
- (h5) The local expansion extended to this background (item 265 C6).
- (h6) The tested two-jets.

Relaxations, explored and open:

- **(h1) Anisotropic edge density — open, positive-aimed, rank 1.** A coefficient c(ω, n) has new admissibility conditions:
  - order ℓ²: the S² average of δc depends on ρ only (Lemma R applied to the angular mean);
  - order ℓ³: c is even in n (odd parts give Λ²ℓ³∂δω, below the defect order);
  - order ℓ⁴: the traceless quadrupole Q₀^{ij} = ∫θ^iθ^j ∂c/∂ω dΩ contributes Q₀^{ij}∂_i∂_jδω(p). This is exactly the **second-derivative content that R4 shows is missing**. The trace part reduces to Δδρ = 0.

  At the constant block, consistency requires this term to vanish on the linearised shell; otherwise stationarity would no longer imply the tree-level equation there. So the requirement is that Q₀∂∂δω plus the first-derivative terms equal −(4π/15)c δ𝔖_nn modulo terms vanishing on the linearised shell.

  The natural candidates are (i) the Iyer–Wald Noether-charge density of the tree-level/induced action as a functional of the coframe ω, and (ii) a Gauss-law string-crossing count proportional to |ι*ω| per unit edge area. Both depend on the binormal of ∂D relative to ω. Not computed here.
- **(h2) Coefficients containing derivatives of ω — closed by power counting (bottom).** A coefficient Λ⁰·(dimension-2 data) gives Λ⁰ℓ² terms, a factor (Λℓ)⁻² below the defect. A dimension-1 datum Λ·v gives Λℓ³∇·δv, a factor (Λℓ)⁻¹ below the defect, and odd. Neither can cancel a Λ²ℓ⁴ term. This is a power-counting remark, not a computation.
- **(h3) Other orders — bottom.** A volume term Λ³∫_D c₃(ρ)dV at fixed volume gives Λ³ℓ⁵(2π/15)(δΔ)c₃-type terms. These dominate the defect and must vanish separately, so they give the same no-go one order up. Not computed; recorded only.
- **(h4) Other prescriptions (mixed metrics for balls and volume) — partially covered.** The reduction holds for every ψ. Mixed prescriptions add the same two structures plus volume-displacement terms of the same first-derivative type, so the same no-go is expected. Not computed.
- **(h5)/(h6)** belong to item 265's open qualifiers. They only firm up the obstruction (bottom).
- **The state route — open, rank 2.** A first-order covariance change (squeezing) of the condensate state beyond the one-loop vacuum family, for example from the cubic/quartic vertices at two loops or from the Gauss-law projection of the matrix state. This is SME R8, with no literature. It is the only route with the ζ-weighted modular form ∫ζδ⟨T⟩ of eq:first-law.
- **H4 (one-loop corrected background equation at order Λ²; SME R5, Steinacker mirage tensor) — rank 3,** F-gated.

### Literature

No new citation is used in the payload. Two SME claims were not verified by me: the Iyer–Wald Noether charge for Lagrangians with tensor-field derivatives contributing at the bifurcation surface, which I cite as standard background for avenue 1, and the Frenkel–Hartnoll construction. Both are **leads, not independently verified here**, and neither enters the payload. The 3D conformal scalar-curvature formula and the geodesic-ball expansions are standard, and are verified symbolically here rather than cited.

### Comparison with the original target

Nothing here derives δS_D = 0. The package removes the isotropic, pointwise, configuration-dependent area coefficient as a source of the compensator, with an exact reduction and a mechanism. It points the remaining positive search at edge densities that depend on the binormal of ∂D relative to ω, or at genuine state terms.

## Claim classification

| # | Claim | Class |
|---|---|---|
| C1 | Lemma W: the weighted ball expansion and the fixed-volume variation | established (exact, verified) |
| C2 | 3D conformal formula R̃ = e^{−2φ}(R − 4Δφ − 2\|dφ\|²) | established (standard, verified) |
| C3 | Admissible δω(p) fill ker ∂Pf (rank 5) | derived within the class (numerical at 24 backgrounds; one conditioning case noted) |
| C4 | Lemma R: an isotropic pointwise coefficient passes order ℓ² iff it is a function of ρ | derived within the class (from C1, C3) |
| C5 | Reduction of ℓ⁴ stationarity to δR_Π ∈ span{L₁, L₂}, for every F and ψ | established (exact algebra, given C1, C2) |
| C6 | δR_Π ∉ span (residual 0.24-0.71); the dilaton part ∉ span | derived within the class (floating-point nullspace on exact two-jets; 18 backgrounds) |
| C7 | Hence no ρ-dependent coefficient with any ρ-conformal ball prescription supplies the item-266 compensator | conditional (item 265 class H1-H8 with the two-jet qualifier; local expansion extended to the background, item 265 C6; isotropy; order Λ²) |
| C8 | That a matrix-subsystem functional's Λ² term has the form ∫c(ρ)dA_G (m1, m2) | conjecture/mechanism (motivation only; not derived; Problem A for nonconstant Θ) |
| C9 | The anisotropic / Noether-charge avenue supplies the second-derivative content | conjecture (open avenue 1) |
| C10 | Power counting for (h2) and (h3) | conditional remark (not in payload) |

## Proposed changes

### `chapters/appH-microscopic-proofs.tex` (only file)

- **Anchor** (verified once, at PRE L3715): `\paragraph{The interface-deformed cone operator (model classification; not closure).}`
- **Operation.** Insert the payload immediately before the anchor, that is after item 266's paragraph, whose last line is `Problem~B remains open and PROGRAMME CONDITIONAL.`, and its blank line: `pre.replace(anchor, payload + anchor, 1)`.
- **Nothing replaced.** All existing text is kept.
- **Labels.** No new label. The only `\ref` is `ass:EE`, which is defined once, at ch06:71. No citation.
- **PRE.** sha1 85ed18dc29cb0a38d499d0f9831d4d2f8344acca, 1,524,996 B.
- **INS.** `payload_r1_crlf.tex`: sha1 d2a985fbab4a1fc89f3cc3f35402529cf12b3887, 4,433 B, 53 CRLF, 0 bare LF, 0 bare CR, ASCII, no BOM.
- **POST.** sha1 8e54463e7ecf2d0028470e71d5d0aee2a44918d1, 1,529,429 B. Recomputed independently by slicing, identical. The payload occupies L3715-3767 and the anchor moves to L3768. The result must equal `appH-spliced-r1.tex`.
- **Stale passages elsewhere.** None.
  - Item 266's paragraph keeps "constant" implicit through "the coefficient of A_G(∂D)". The new paragraph opens by stating that the preceding paragraph takes it constant.
  - The locality paragraph's statement about ρ-dependent limits "at first order about the constant block" stays true.

```latex
\paragraph{Configuration-dependent area coefficients and the \(\LUV^2\) defect (derivation within the class; bounded obstruction; not closure).}
The preceding paragraph takes the coefficient \(c\) of \(A_G(\partial D)\) constant. A subsystem regulated by the
matrix algebra need not give a constant coefficient: the \(G\)-volume per matrix state, \((2\pi)^2\rho\), varies
about nonconstant backgrounds, and the paragraph on locality of the \(\LUV^2\) term records the form
\(\int_{\partial D}c\,\mathrm dA_G\) for proper-time limits that enter pointwise. Keep the setting, the balls and the
directions of the preceding two paragraphs, and let \(c\) be a smooth function of the value of \(\omega\) that does
not depend on the normal of \(\partial D\). For geodesic balls of a smooth three-metric and every smooth \(c\),
\[
  \int_{\partial D}c\,\mathrm dA=4\pi\ell^2c(p)
  +\ell^4\Bigl(\frac{2\pi}{3}\,\Delta c-\frac{2\pi}{9}\,c\,R\Bigr)(p)+O(\ell^6)
\]
(Riemann normal coordinates), so that at fixed volume, along a direction for which \(c\) is unchanged to second order
at \(p\),
\[
  \delta\int_{\partial D}c\,\mathrm dA_G\Big|_V
  =-\frac{2\pi}{15}\,\ell^4c(p)\,\delta R_\Pi(p)+\frac{2\pi}{3}\,\ell^4\,(\delta\Delta)c\,(p)+O(\ell^6),
\]
with \(\delta\Delta\) the first-order change of the Laplace--Beltrami operator of the metric induced on \(\Pi\).
If \(c\) changes at \(p\), the term \(4\pi\ell^2\delta c(p)\), of lower order in \(\ell\), is added.

\emph{Order \(\ell^2\).} On the directions of the preceding paragraph the values \(\delta\omega(p)\) fill the
five-dimensional tangent space at \(\omega(p)\) of the level set of \(\operatorname{Pf}\omega\) (checked at the
backgrounds below). The term of order \(\ell^2\) therefore vanishes on all these directions if and only if the
differential of \(c\) at \(\omega(p)\) is proportional to that of \(\rho\). Among coefficients that depend on the
value of \(\omega\) alone, only functions of \(\rho\) pass, as for the proper-time limits of the paragraph on
locality of the \(\LUV^2\) term.

\emph{Order \(\ell^4\).} Let \(c=c_0e^{F(\ln\rho)}\) with \(c_0\neq0\), and let the balls and their volume be taken
in a metric \(e^{2\psi(\ln\rho)}G\), which includes \(G\). With \(V=\mathrm d\ln\rho\), the formulas above and the
scalar curvature \(e^{-2\varphi}(R-4\Delta\varphi-2\lvert\mathrm d\varphi\rvert^2)\) of the three-metric
\(e^{2\varphi}h\) show that the fixed-volume first variation is a nonzero multiple of
\[
  \delta R_\Pi(p)-a\,(\delta\Delta)\ln\rho\,(p)-b\,\delta\bigl(G_\Pi^{ij}\bigr)V_iV_j(p)+O(\ell^2),
\]
with constants \(a\) and \(b\) fixed by the first two derivatives of \(F\) and \(\psi\) at \(\ln\rho(p)\).
Stationarity therefore requires \(\delta R_\Pi(p)\), as a linear function of the direction, to lie in the span of
the other two. At exact rational two-jets of \(\bar\omega\) with \(\mathfrak J=\partial\mathfrak J=0\) at \(p\) and the
slice \(x^2=0\) totally geodesic at \(p\), anisotropic and isotropic, at three gradient scales, on the whole space of
about one hundred directions computed in floating point, the relative distance of \(\delta R_\Pi(p)\) from that span
lies between \(0.24\) and \(0.71\), and the part of \(\delta R_\Pi(p)\) carried by \(\rho\) alone, \(-2\) times the
first-order change of \(-\nabla_n\nabla_n\ln\rho+\tfrac12\Box_G\ln\rho\), is not in the span either. At the
constant block both functionals vanish together with \(\delta R_\Pi(p)\). Hence no coefficient that is a function of
\(\rho\), with balls of any metric \(e^{2\psi(\ln\rho)}G\), supplies the term required by the preceding paragraph.
The two functionals contain the direction and its first derivatives at \(p\) only, whereas \(\delta R_\Pi(p)\) also
contains its second derivatives.

These statements are for the setting of the preceding two paragraphs, coefficients that are local functions of the
value of \(\omega\), the prescriptions stated and the two-jets tested. A coefficient that depends on the normal of
\(\partial D\), a Noether-charge density of the action at \(\partial D\), a change of the covariance of the state and
terms of other orders in \(\LUV\) are not covered. They do not compute a coefficient from the matrix algebra, do not
construct a bounded-region subsystem for nonconstant \(\Theta\), and do not derive Assumption~\ref{ass:EE}.
Problem~B remains open and PROGRAMME CONDITIONAL.
```

**Right margin.** The out-of-repo certificate reports 0 Overfull boxes (max 0.000 pt).

## Verification scripts

All scripts are in `proposals/270-b-matrix-subsystem-stationarity/`. Run each from that folder with `python <script>`, except `make_payload_r1.py`, which runs from the repository root. Each run takes ≤ 10 min.

**Script and output hashes (sha1):**

| file | sha1 |
|---|---|
| jet2.py | 6ff9fa88c2b12c4ee152916b70ef96c00dc27196 (= 265 copy) |
| onshell2.py | 61e1654f98e99ac4ecc034776681332858ba26c1 (= 265 copy) |
| variation.py | ac083ccf8da47e4780dee543d9fdf5398eadae70 (= 265 copy) |
| variation2.py | b8cdd64451862d15e85ee3680af491f7b6eb8797 (= 265 copy) |
| ball_lemma.py | d1f92eed1a0c5d219913b36db1da294146175e58 |
| crho_span.py | 5fab1a321390d9a3080e0fb27870bd1f10367968 |
| rank_check.py | bc84360b929122ad462455b9b1fe83f8796fa52f |
| make_payload_r1.py | 88766e941a2058ddc97a703c1eaf4d892223f11b |
| ball_lemma_out.txt | 53c2a3c11ff91db955c7de4eb8366de38b8ad429 |
| crho_span_out_5.txt | a70e595ddf1b1476604f826796c2232fa5546881 |
| crho_span_out_8.txt | 383e4909bdb86ced15aaefc98d9b8d6ab675846d |
| crho_span_out_21.txt | aef3d994a0dcc4f81c060e414ba0b95a6850527a |
| rank_check_out.txt | 8d32c49ed58cf53079d14c894377425e0477af97 |
| make_payload_r1_out.txt | 6bd388fe1875cb92f84a321b93259d0ecb18c8b6 |
| cert_r1_out.txt | 15c0ccbeff8f397a7032f0c036d3baee61d1aa97 |

**Reproduction pack.** Commands and expected invariant output:

1. `python ball_lemma.py 1 2 7`
   - `W1 area residual = 0` and `W1 volume residual = 0` for each seed
   - `W2 fixed-volume residual = 0`
   - `C3 conformal residual ... = 0`, with TOOTH nonzero (131/42 and −7169/1680)
   - `TOOTH W1 residual with wrong area element = -5*pi*r**4/8`
   - Off-default: any integer seeds.
2. `python rank_check.py 5 8 21`
   - `SUMMARY max 1-|cos| = 4.3e-09`
   - every row has 5 singular values O(10⁻¹)–1 and a sixth ≤ 1e-11 (seed 8, s = 0.50: fifth 1.19e-11, a conditioning note).
3. `python crho_span.py 5`, `python crho_span.py 8`, `python crho_span.py 21` (about 3 min each, run in parallel). SUMMARY lines:
   - seed 5: min RES_full = 0.4948, min RES_dilaton = 0.2893
   - seed 8: 0.2775 and 0.2346
   - seed 21: 0.2440 and 0.0901
   - all seeds: max PC ≤ 8.8e-16, min TOOTH ≥ 0.970, max gauss ≤ 1.0e-15, constant-block max|dR_Pi| ≤ 2.3e-14
   - Off-default: any other seeds, for example `python crho_span.py 3 13`. The expected invariant is RES_full ≫ PC at every nonconstant background.
4. `python proposals/270-b-matrix-subsystem-stationarity/make_payload_r1.py` (from the repository root):
   - `payload guards: CLEAN`
   - 23 kit `CTRL-FIRED` lines, plus own: html-entity, backslash-survival, backslash-survival (\rho -> CR), quote-check (0.42 injected)
   - `quote-check: CLEAN 7 quotes; RES_full range 0.244 0.708 ; RES_dilaton min 0.0901 ; PC max 8.8e-16`
   - `PRE 85ed18dc29cb0a38d499d0f9831d4d2f8344acca 1524996 anchor line 3715`
   - `INS d2a985fbab4a1fc89f3cc3f35402529cf12b3887 4433 B CRLF 53 bare LF 0 bare CR 0 ASCII True BOM False`
   - `POST 8e54463e7ecf2d0028470e71d5d0aee2a44918d1 1529429 B; anchor now line 3768 ; payload lines 3715 - 3767`
   - `POST independent sha1 8e54463e7ecf2d0028470e71d5d0aee2a44918d1 len 1529429`
5. Certificate: `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/270-b-matrix-subsystem-stationarity/appH-spliced-r1.tex --probe "Configuration-dependent area coefficients" --probe "PROGRAMME CONDITIONAL"`
   - `rc=[0, 0, 0, 0]`
   - 0 undefined citations or references, 0 multiply defined, 0 bibtex warnings
   - `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`
   - 627 pages
   - probe 1: 1; probe 2: 100
   - diff-check control FIRED
   - `CERT PASS`
   - The scratch trees were removed. The appH sha1 re-hashed afterwards was 85ed18dc… (working tree untouched).

**Parameter coverage.**
- θ₁ ≠ θ₂ and θ₁ = θ₂.
- s ∈ {0, 1/10, 1/2, 1}.
- 3 seeds, which also fix 3 w₀ blocks.
- Full direction space, not random samples.
- Lemma W at 3 random curvature tensors with random weights.

The obstruction claim is existential (the span condition fails at some backgrounds), so wider coverage cannot weaken it. A gatekeeper rerun at other seeds can only add cases.

## Decisions Taken

- **D1. The route was chosen derivation-first.** The full matrix-subsystem functional for nonconstant Θ is Problem-A-gated (appH L2997-3001, author-parked). So I attacked the first Λ²-order ingredient that such a functional adds to the geometric-ball one: the configuration-dependent coefficient, mechanisms m1 and m2.
  - Rejected: (a) constructing the Jordan cut for nonconstant Θ, because it needs the joint calculus (Problem A) and would be a scope/definition change; (b) restating ass:EE in MI or matrix form, which is STRUCTURAL and not needed for this computation.
- **D2. The test is posed as a span condition over the full admissible space, not on sample directions.** This makes the negative result independent of sampling. The positive control proves the test can say "yes".
- **D3. A payload is included.** It records an exact, reusable lemma (W), a positive selection (R) that constrains any future Problem-A regulator, and a bounded obstruction in a class the manuscript leaves open: ρ-dependent limits are recorded only about the constant block (L2884-2885). It is placed next to the 265/266 paragraphs.
  - Rejected: no payload, since the selection and the ball lemma are consumable by later packages; a longer payload including the anisotropic analysis, which is not computed.
- **D4. The anisotropic / Noether-charge edge density is ranked first among the forks.** It is the only route whose success would supply exactly the missing second-derivative content at Λ²ℓ⁴ while staying within the core. The state (squeezing) route is ranked second (no literature, two-loop). H4 is third (F-gated).

## Milestone assessment

- **Not M1.** No step of Problem B is derived.
- **Candidate M2 (bounded no-go in a new class).** The manuscript keeps configuration-dependent coefficients open: L2875-2885 records their form and the ρ-only stationarity only about the constant block, and review-266-r2 lists configuration-dependent limits as relaxation 4. This package rules them out as the compensator in the isotropic pointwise class, about nonconstant backgrounds, with an exact reduction and a mechanism. The gatekeeper decides whether this rises to M2 or is routine narrowing.
- **Not M3.** No merged claim is found wrong; the 265/266 text stays true.
- **Not M4 or M5.**
- **No BREAKTHROUGH.**

## Status-label recommendation

**Current critical-path set**, re-derived from ch17 L110-140 and its Section ch17-done reference, together with the appH ledger: A, B, C, D1, E, F, G-derived, N. **Problem B**: OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. **No label change is proposed.**

## Author decision needed

None. The package does not restate ass:EE or any core definition, does not make spacetime non-emergent, and touches no scope or status passage.

## Remaining open step

**To close Problem B's original target** one still needs a first-order term of δS_D, derived from the matrix dynamics, that cancels c(4π/15)ℓ⁴δ𝔖_nn(p) for every p and n about nonconstant backgrounds. Together with the area term, it must leave a stationarity condition equivalent to the linearised tree-level (or corrected) equation. One also needs the area-term derivation for the emergent metric with a specified map g⁽⁰⁾ ↦ g, and the identification of the functional with ass:EE's S_D (Problem A for nonconstant Θ).

**Ranked open avenues, derivation-first:**

1. **Binormal-dependent edge density (positive-aimed; next package).** Compute the Iyer–Wald Noether-charge density at ∂D of the tree-level Yang–Mills action ∫ρ G^{μν}η_{μν} (and of the item-257 one-loop density) as a functional of the coframe ω. Check conditions (i)-(iii) of R5(h1). Then test whether −2δ𝔖_nn(p) lies in the span of its ℓ⁴ structures plus L₁ and L₂, modulo the linearised shell, using `crho_span.py` with added columns.
   - Consumes: Lemma W generalised to n-dependent weights (needs ∫θ^iθ^jθ^kθ^l moments; straightforward); Lemma R applied to the angular mean.
   - Gate: none for the computation. Identifying it with the matrix cut is Problem A.
2. **Covariance change of the condensate state (SME R8; original).** Look for a first-order squeezing of the fluctuation state beyond the one-loop vacuum family: two-loop cubic/quartic vertices, or the Gauss-law projection of the matrix state. This is the only route with the modular ζ-weight of eq:first-law. Its feasibility is unknown.
3. **H4, the background equation at order Λ² (F-gated;** SME R5).
4. **Replica selection at (6,2)** (F-coupled).
5. **Lorentzian sign** (E-gated).

Bottom, same no-go expected:
- 6. Mixed ball/volume prescriptions.
- 7. Volume-law terms Λ³∫c₃(ρ).
- 8. Two-jet extension (item 265 qualifier).

**What transfers to Problem A (upstream gate).** By Lemma R, any isotropic regulator of a future nonconstant-Θ Jordan cut must depend on the background only through ρ (the state density), or Problem B fails already at order ℓ². The matrix-basis cell regulator (2D cell areas 2π/θ₁ and 2π/θ₂) violates this off the isotropic locus.

## Special instructions for the gatekeeper

- **Do not let the text assert:**
  - that the matrix-subsystem functional has been constructed or computed about nonconstant Θ;
  - that its Λ² term is ∫c(ρ)dA_G (that is motivation, C8);
  - any statement about anisotropic coefficients, Noether-charge densities or state terms beyond "not covered".
- **Re-check:**
  - **Lemma W's coefficients 2π/3 and −2π/9, and the fixed-volume combination −2π/15.** Note that the RNC Hessian of c equals the covariant Hessian at p.
  - **The reduction in R3.** The prefactor c₀w e^{−2ψ} is nonzero. The (δΔ̃)w formula uses the 3D identity Δ̃w = e^{−2φ}(Δw + ⟨dφ, dw⟩).
  - **That L₁ and L₂ contain no second derivatives of δω.**
  - **The quote-check binding of 0.24/0.71** to the saved outputs.
  - **Conditioning at seed 8, s = 1/2** (rank_check fifth singular value 1.2e-11; nullity 101). It does not affect the span test, which is an existence-of-failure statement.
- **Suggested off-default runs.** `crho_span.py 3 13` (expect RES_full ≫ PC), and `ball_lemma.py` with new seeds.
- **Scan.** "Digest + targeted reads". No literal full scan is claimed. 3(c) is not triggered (pure insertion). If the gatekeeper grants M2, 3(b) applies.
