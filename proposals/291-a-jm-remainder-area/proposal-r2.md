# Proposal 291-a-jm-remainder-area, round 2 (proposed ordinal 205)

## Result

**First-line claim.** At first order in ε, the term ε dF[(𝒥−𝓜)_s] through which the weights h enter the dressed Darboux-tuple cut neither vanishes nor reduces to a boundary total derivative in general. It is exactly the response of the constant-block Jordan cut to rotating the state by e^{εN_χ}, where N_χ = i ad_χ − 𝓛_s is the odd Moyal remainder (orders ≥ 3) of the gauge generator. Under an edge-locality hypothesis it integrates to zero on flat entangling surfaces. In a computable class it is nonzero on curved surfaces and at corners, including a smooth disc on which the undressed relabelling term vanishes. Per mode it scales approximately as θ²Λ³, against Λ for the relabelling term. So, in the class computed (χ(x²,x³), one bosonic x⁰-mode, grid cutoff), h is not removed from the dressed cut at this order; as a per-mode estimate it is suppressed by a factor of at most order |θ0|/ℓ² when Λ ~ L_UV.

What is established, and at which level:

1. **Exact (plane-wave identities, every Fourier mode).**
   - Define N_χ := i ad_χ − 𝓛_s. With z = q·θ0·k it acts as 2 sin(z/2) − z = −z³/24 + O(z⁵). For real χ it is antihermitian and real, and it vanishes iff s is affine.
   - [N_χ, 𝓜_{x^μ}] = (𝒥−𝓜)_{s^μ} and [N_χ, ad^x_μ] = ad_{s^μ} − ad^{(1)}_{s^μ}.
   - For comparison, [i ad_χ, 𝓜_x] = 𝒥_s and [𝓛_s, 𝓜_x] = 𝓜_s.
2. **First-order reduction.** Its inputs are the same as those of item 203: the kernel taken about X, and F invariant and differentiable.
   - J'_{h'} = e^{−εN_χ} J'_h e^{εN_χ} + O(ε²), hence F(Q_X,J'_{h'}) − F(Q_X,J'_h) = ε d/dt F(e^{tN_χ}Q_x e^{−tN_χ}, J^x)|₀ + O(ε²).
   - The h-dependence of the dressed data is therefore a rotation of the state of the constant-block cut. It replaces the Gaussian operator L by L + ε[N_χ,L], with [N_χ,L] = Σ_l w_l{ad_{s^l} − ad^{(1)}_{s^l}, ad^x_l}. This is the odd Moyal remainder of the gauge transformation of the background, of order at least 4 in derivatives.
   - The undressed cut is the same construction with the whole of i ad_χ (exact), and the relabelling is the same construction with 𝓛_s.
3. **Conditional (flat edges).** Assume the first-order change is an edge-local density, linear in the coefficient tensors (θ0∂)^{⊗(2m+1)}χ of N_χ, and contracted with δ and the normal and tangent projectors only.
   - Then the density is a divergence along a flat ∂D at every power of the cutoff, and integrates to zero.
   - This rests on two facts: odd rank, and θ0^{αβ}∂_α∂_β = 0 together with antisymmetry of θ0 on the normal block.
   - The undressed relabelling term also vanishes on flat ∂D, so flat surfaces do not discriminate between the two cuts.
4. **Numerical, canonical class.** The class is θ0^{01} = θ0^{23} = θ, w = δ, χ = χ(x²,x³) and Euclidean time x¹. In this class N_χ is an orthogonal map of the slice phase space, and each x⁰-mode is a 2+1 free field of mass M. One such mode was computed on a grid with a spectral cutoff π/a.
   - **Flat band (θ = 1):** |δS_N|, |δS_s| < 1e-8, which is the noise floor. The non-Hamiltonian control is 4.5e-6 to 2e-4 at θ = 1 (the gatekeeper's θ = 1/4 runs confirm the noise-floor zeros there too, with controls of 2.9e-6 to 1.1e-3).
   - **Square [8,16]² (corners):** a³δS_N/θ² ∈ [4.4, 5.5]·10⁻⁵ for θ ∈ {1/16, 1/4}, θ ≤ a and a ∈ [1/4, 1].
     - Over the same range a·δS_s ∈ [−6.0, −8.7]·10⁻⁴.
     - The −z³/24 term alone reproduces δS_N to within 3% for θ ≤ a/2.
   - **Smooth disc (symbol cut):** δS_s is ≤ 4% of the ellipse value (s is divergence-free and the circle has constant curvature, so the first variation of its length along s vanishes; divergence-freeness alone does not suffice, since the ellipse's δS_s is nonzero), yet a³δS_N/θ² = −2.8·10⁻⁵ and −2.5·10⁻⁵.
   - **Moyal-regularised cut (Jordan operator of the indicator):** for one ellipse (semi-axes 6 and 7/2, θ = 1/16, a = 1/2, default centre) it changes δS_N by a factor 0.85 and leaves it nonzero. Across the configurations checked (the gatekeeper's runs: a (5,4) ellipse, the disc, another centre) the ratio J_f/M_f ranges from 0.85 to 1.05, and δS_N stays nonzero in every scheme, so the coefficient is cut-scheme dependent.
   - **Coverage (ℓ, M, centre, rectangle):** δS_N/δS_s = κθ²/(aℓ)² with κ of either sign and |κ| < 1.
   - **Sharp regime (θπ/a > ℓ, θ = 1):** δS_N/δS_s goes from −0.07 to −0.70, while the undressed change stays in [−1.0, −1.2]·10⁻³.

What is **not** established:
- the coefficient of the L_UV² term with B's proper-time limits;
- the sum over x⁰-modes;
- χ depending on x⁰ or x¹;
- the kernel about Y_h;
- Lorentzian data and O(ε²);
- the electric centre or a gauge-invariant subalgebra;
- `ass:emergent-op` and the dictionary.

Problem A remains OPEN.

## Target and status

- **Problem A (appH `sec:status-A`).** The Ledger label reads verbatim: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- **Chapter 17 (ch17 L387-L404).** The entry reads "OPEN; CRITICAL PATH for the matrix-derived label". The criterion at L714 is that Assumption `ass:dictionary` is derived, or that the other chains are re-derived without it. **No discrepancy** between the ledger and ch17.
- **Original target.** An error-controlled identification of the inclusion generated by K₀ (or [X̂,Φ]) with H_D or U_ent[I], for the general matrix model and before the metric is defined. This is the Missing step at appH L2471.
- **Sub-target of this package.** Open avenue 1 of review 289-r2: "Decide whether dF[(𝒥−𝓜)_s] vanishes or is a boundary term".
- **Dependencies.**
  - The Darboux-tuple chain (items 196/198/200/202/203).
  - B's area-term hypotheses (Jordan cut paragraph, `sec:status-B`).
  - `ass:emergent-op` for any diamond reading.
  - The dictionary assumption, which is not touched.
- **Classification of this package:** PROGRAMME-CONDITIONAL. Items 1-2 are exact or first-order derivations with inputs. Item 3 is conditional. Item 4 is numerical within a model class.

## Source reading

Digest + targeted reads. `make_digest.py --check` printed DIGEST CURRENT. I re-hashed appH directly: PRE is `087d64171191576c2d64d48c9d5598f74f38a753` at 1632156 B, matching the dispatch pin. I read the following in full:

- appH:
  - the Problem A ledger label (L13-L20);
  - the Darboux paragraph and the paragraphs of items 198, 200, 202 and 203 (L2191-L2479);
  - the Missing step (L2471-L2478);
  - the Jordan-cut paragraph of `sec:status-B` (L3195-L3290), including the area term and its hypotheses, and the R1-relevant fuzzy-sphere and extensive-entropy remark.
- ch03:
  - `eq:LUV-def` (L105-L125);
  - `rem:ch3-moyal-check`, as quoted in review 289-r2, which records the remark's content (L370-405). It is not used in the payload.
- ch17:
  - L76-L95, L385-L410 and L707-L720.
- Reports and proposals:
  - `reports/sme-scout-20261226-2215.md`, route R1 and the verified records;
  - `proposals/289-a-replica-h-dependence/review-r2.md` in full.

No full scan, because the payload changes no definition, assumption, scope or status passage. No unreadable files.

Labels used in the payload were each checked to be defined exactly once, by the generator and by a grep:
- `sec:status-B` (appH L2481);
- `eq:LUV-def` (ch03 L119);
- `ass:emergent-op` (ch08 L288).

## Research and reasoning

### Response to review-r1 (round 2)

`review-r1.md` (sha1 f3c646d80c40af1427613c016a4bd3470416cb7f, pinned by the generator) gave ACCEPT WITH REQUIRED REVISIONS with one major and four minor findings. All are addressed. The payload changes are exactly the four corrected snippets of the review, applied verbatim; `make_payload_r2.py` reads them out of the pinned review, finds each original exactly once (whitespace-insensitive) in `payload_src_r1.tex`, replaces it, and proves that nothing else changed (reversing the four replacements recovers r1 byte-for-byte; every differing byte region lies inside one snippet original; a stray-edit control fires).

| Finding | Severity | Action |
|---|---|---|
| M1 | major | Closer rewritten with the review's snippet: the per-mode growth and the |θ0|/ℓ² bound now sit under "There" (the computations of (iii)) and "as an estimate"; "not a boundary term" and "does not remove the weights" now sit under "In these computations". Agreed: they rest on one bosonic mode with a grid cutoff, one class, not B's proper-time regulator, and an empirical |κ| < 1 from 8 configurations. The probe "at this order the dressed cut does not remove the weights" still matches (cert probe = 1). |
| m1 | minor | Added the sentence "The kernel with the background gauge term about X and the differentiability of F are inputs, as in the preceding paragraph." after the tiering sentence. |
| m2 | minor | Disc reason completed: divergence-free s **and** constant curvature of the circle, so that the first variation of its length along s vanishes. Agreed: the ellipse's s is also divergence-free yet its δS_s is nonzero. |
| m3 | minor | Band sentence now states θ = 1. The quoted control values 4.5e-6 to 2e-4 are θ = 1 values (verify_291_num.out N2). |
| m4 | minor (prose/ledger) | Fixed in the Result, the R1 test, the fork table and the claim table: J_f/M_f = 0.85 holds for one ellipse (6, 7/2) at θ = 1/16, a = 1/2, default centre; across configurations the ratio ranges from 0.85 to 1.05. The payload sentence was already scoped to one ellipse at one parameter point and is unchanged. The ledger wording below is the review's, which says "for one ellipse". |

No calculation changed: the four edits are wording/scoping only, and every number in the r2 payload is the r1 number, already checked against `verify_291_num.out` and `scan_291.out` by the gatekeeper. The scripts `lattice_core.py`, `verify_291_sym.py`, `verify_291_num.py`, `scan_291.py` are unchanged (hashes as in the table below).

**Ranked relaxations recorded (from review-r1, adopted as the fork ranking of this package).** The bounded negative is: "the fixed dressing σ(J^{Y_h}), with the kernel about X at first order, does not remove h in the class χ(x²,x³), one x⁰ mode, grid cutoff". It does not exclude, ranked by promise for the infrared / full-GR derivation:
1. **A1. Kernel with the gauge term about Y_h, weights h** (the Faddeev-Popov gauge of the selection). The state then rotates with h as well and could cancel e^{εN_χ} exactly. Plane-wave computation of the same type as (i); the most direct route to an h-free first-order cut.
2. **A2. Exact-Moyal (Weyl-symmetric) dressing.** At first order the e^{−εN}-conjugated tuples are h-independent as operators. Open: are they commuting slice tuples, and how do they relate to the Darboux paragraph (iii)?
3. **R2. Centre-resolved or gauge-invariant region algebra.** May isolate h as a centre-label weight rather than remove it.
4. **A4. Proper-time L_UV² coefficient with the mode sum**, under B's hypotheses. Coefficient-grade data; tests whether the per-mode θ²Λ³ survives B's regulator.
5. **A3. O(ε²).**
6. **General χ, time-dependent N.** Expected same class of outcome; lowest priority (bottom of the record, not proposed as a next package while A1/A2/R2/A4 are open).

### (i) Exact generator and the reduction

- **Plane waves.** In the Weyl calculus of the constant block (θ0 constant), e^{ip·y} ⋆ e^{ik·y} = e^{−(i/2)p·θ0·k} e^{i(p+k)·y}.
  - For χ = e^{iq·y}: i ad_χ e^{iky} = i(e^{−iz/2} − e^{iz/2}) e^{i(q+k)y} = 2 sin(z/2) e^{i(q+k)y}, with z = q_αθ0^{αβ}k_β.
  - With s^a = θ0^{ab}∂_bχ: 𝓛_s e^{iky} = s·(ik) e^{iky} = z e^{i(q+k)y}.
  - So N_χ acts by n(q,k) = 2 sin(z/2) − z. These are the odd Moyal orders ≥ 3, with leading term −z³/24.
  - For χ of degree ≤ 2 the Bopp-shift form χ(y−u) − χ(y+u) + 2u·∇χ vanishes identically; for cubic χ it does not (S1).
- **Antihermiticity.** n(−q, k+q) = −n(q,k), because (−q)·θ0·(k+q) = −z, using q·θ0·q = 0. With the reality of χ, N_χ is antihermitian and maps real symbols to real symbols (S2).
- **Commutator with 𝓜_x.** In Fourier, 𝓜_{x^μ} = i∂/∂k_μ. Hence [G, 𝓜_{x^μ}] e^{iky} = −i(∂_{k_μ} g) e^{i(q+k)y}.
  - For g = 2 sin(z/2) − z this is i(θ0q)^μ (cos(z/2) − 1).
  - (𝒥−𝓜)_{s^μ} acts on e^{iky} by s-coefficient × (cos(z/2) − 1), and the s-coefficient is i(θ0q)^μ.
  - So [N_χ, 𝓜_x] = (𝒥−𝓜)_s (S3), and likewise [i ad_χ, 𝓜_x] = 𝒥_s and [𝓛_s, 𝓜_x] = 𝓜_s (S4).
- **Commutator with ad_l.** ad^x_l acts by −(θ0k)^l, so [G, ad_l] has kernel (θ0q)^l g(q,k). For g = n this equals ad_{s^l} − ad^{(1)}_{s^l}: (θ0q)^l(2 sin(z/2) − z) (S5).
- **Reduction.** Item 203 (ii) gives J'_h − J'_{h'} = ε(𝒥−𝓜)_s = ε[N_χ, 𝓜_x], and J'_h = 𝓜_x + O(ε). Hence J'_{h'} = e^{−εN}J'_h e^{εN} + O(ε²).
  - With U = e^{εN} (unitary, commuting with †), F(Q, U*TU) = F(UQU*, T).
  - First-order differentiability (an item-203 input) then gives the displayed formula. The O(ε) coefficient is evaluated at (Q_x, J^x).
  - Q_x is the Feynman-gauge kernel at x, whose operator is L⊗1, as in the Faddeev-Popov paragraph (iii) with h = w and ξ = 1. Hence [N, L⊗1] = [N,L]⊗1.
- **Interpretation.** At the Poisson level the gauge transformation of the background and the classical flow 𝓛_s coincide, because gauge transformations are symplectomorphisms at that order. The dressed cut sees only their difference, which is the odd Moyal remainder of e^{iε ad_χ}.

### (ii) Flat edges: conditional symmetry argument

**Hypothesis (H-loc).** This is B's local-expansion hypothesis extended to L + ε[N,L]. It says that the first-order change is ∫_{∂D} of a local density, linear in the coefficient tensors of N_χ and their derivatives. The density is contracted with δ and the normal and tangent projectors only (no orientation forms, by the reflections of the cover). It also needs K_w ∝ 1, an isotropic flat kernel.

**Argument.**
- The coefficient tensors are c_{(2m+1)} = (θ0∂)^{⊗(2m+1)}χ, of odd rank. In the exact Moyal form [χ,φ]⋆ = 2iχ sin(½ ←∂θ0→∂)φ, no other tensors appear.
- A complete contraction must pair at least one index α of a factor θ0^{αβ}∂_β with a derivative.
  - Through δ this gives θ0^{αβ}∂_α∂_β = 0.
  - Through the normal projector P_N it gives Σ_{a∈N} θ0^{aβ}∂_a∂_β. The NN block vanishes by antisymmetry, leaving Σ θ0^{ai}∂_a∂_i with i tangential, which is a tangential derivative (S6, random θ0 and random normal planes).
  - Through P_T = δ − P_N it gives minus the normal case.
- On a flat ∂D, each density is therefore ∂_i(·) and integrates to zero for decaying χ.
- **Teeth.**
  - A gradient-type tensor (∂^{⊗3}χ) has a nonzero NN block (S6). Numerically, it gives a nonzero flat-band change (N2).
  - Configurations odd under a reflection of the region give zero (N3), and the asymmetric ones do not.

**Scope.** This is not a theorem about the proper-time area term: it is conditional on (H-loc). The lattice band (N2) confirms it in the canonical class with a grid regulator. That regulator has the reflections but not the rotations, so it is a separate check, not a proof.

### (iii) Computation: canonical class

- **Why the class is canonical.** With θ0^{01} = θ0^{23} = θ, w = δ (so K_w = θ²·1) and χ(x²,x³), the operator N_χ involves only θ^{23} and ∂_2, ∂_3, with x⁰,x¹-independent coefficients. It therefore commutes with the time translation (x¹) and with ∂_0.
  - e^{εN} is a real orthogonal map applied identically to φ and π, which makes it symplectic.
  - The rotated state is the vacuum of H' = ½π² + ½φ e^{εN}(−θ²Δ) e^{−εN}φ.
  - For D = ℝ × D₂ the x⁰-Fourier modes decouple, each a 2+1 field of mass M = |k₀|. The overall θ² of K_w drops out of the entropy.
- **Is this class reached by the weights?** By item 203 (ii) the identities hold for any pair of first-order tuples on the orbit. For the weights themselves, u(k) ≠ 0 on the (k₂,k₃) plane for, e.g., h' = diag(1,1,2,1), which gives K'^{33} = 2. A χ(x²,x³) thus arises from an x⁰,x¹-independent A. That A is a limit outside the Hilbert-Schmidt class of the Darboux paragraph (ii); this is stated as a scope limit.
- **Implementation (`lattice_core.py`).**
  - A periodic grid with cell centres.
  - Spectral dispersion with a sharp cutoff |k_i| < π/a.
  - Generators built in Fourier space as ⟨k+q|G|k⟩ = χ̂_q g(q,k), keeping only pairs inside the open Brillouin zone. This makes them exactly antihermitian: N1 gives an asymmetry of 1e-16, and [N,X]_DD matches the dense commutator to 1e-17.
  - δX_D = [N,X]_DD, δP_D = [N,P]_DD, and δS by central difference (ε = 1e-4). The noise floor is about 1e-9.
- **Round-1 internal corrections** (recorded for transparency; not manuscript issues):
  - An earlier real-space row construction was not antisymmetric at Nyquist, because wrapped momentum pairs broke the pairing. It was replaced by the exact Fourier construction.
  - A centre drift of the lattice region with a broke a reflection symmetry. It was fixed with cell-centred sites, and N3 now tests that symmetry.
  - Two thresholds of the first `verify_291_num.py` run sat below the measured noise floor: the linearity tolerance and the band-control cut at n = 36 (4.5e-6). They were reset to the noise floor and to "≥ 100× the Hamiltonian values". The failing run is kept as `verify_291_num_run1_thresholds.out`, and the reason is stated in comments in the script.
- **Numbers used in the payload.** Each can be traced to `verify_291_num.out` or `scan_291.out`.
  - Square a·δS_s: −6.03e-4 (a=1) … −8.64e-4 (a=1/4).
  - a³δS_N/θ², θ = 1/16: 4.43, 5.08, 4.99, 4.87 (·10⁻⁵).
  - a³δS_N/θ², θ = 1/4: 4.44, 5.16, 5.27, 5.43 (·10⁻⁵).
  - rem3/rem ∈ [0.982, 1.0005] for θ ≤ a/2.
  - κ = (δS_N/δS_s)·(aℓ)²/θ² takes the values −0.26 (base), +0.33 (ℓ=3/2), −0.78 (ℓ=3), −0.25/−0.35/−0.40 (M = 0.1/2/5), −0.35 (other centre) and +0.60 (rectangle).
  - Disc (symbol cut, M_f): δS_s 2.09e-4 vs ellipse −5.14e-3 (4.1%), and 1.43e-4 vs −7.05e-3 (2.0%) at a = 2/5.
  - Disc a³δS_N/θ²: −2.81e-5 (a=1/2), −2.50e-5 (a=2/5). The θ = 1/4 value at a = 1/2 is −2.65e-5 (5.7%).
  - J_f/M_f for the ellipse: 0.849.
  - θ = 1: δS_N/δS_s = −0.074, −0.280, −0.539, −0.698. The undressed change for a ≤ 1/2 is −1.135e-3, −1.163e-3, −1.044e-3, while δS_s goes from −1.58e-3 to −3.46e-3 (factor 2.19).
- **Scaling to 4D (estimate, stated as such in the payload).**
  - Per mode, δS_N ∝ θ²Λ³ and δS_s ∝ Λ.
  - The ratio κθ²/(aℓ)², with a = π/Λ and Λ² ~ 1/θ (eq:LUV-def), is ≲ θ/(π²ℓ²).
  - The mode sum and B's proper-time regulator are not done. The payload says so.

### R1 discriminating test (scout lead)

R1 warned that in Moyal and fuzzy-sphere work a "vanishes" outcome would be new work, because the area coefficient depends on the cut. The tests were built so that they could have produced a false "vanishes":
- flat edges, where everything vanishes, including the undressed term, so the test does not discriminate;
- a smooth disc, where the relabelling term vanishes but the remainder does not;
- a sharp site cut against the band-limited symbol cut M_f and the Moyal-regularised Jordan cut J_f. The coefficient moves (J_f/M_f = 0.85 for one ellipse; 0.85 to 1.05 across the configurations checked), but δS_N stays nonzero in every scheme.

So the outcome is "does not vanish; coefficient cut-dependent". That agrees with R1's caveat; it does not conflict with it. No literature result is imported, and I cite none: the four scout records are not needed for the payload.

### Comparison with the original target

The package removes one candidate route to an h-free first-order cut: the hope that the dressing alone deletes the weights from the area-term data. It quantifies the residue, a relative factor of at most order |θ0|/ℓ² at Λ ~ L_UV, and locates it: the odd Moyal remainder of the gauge transformation of the state, at curved edges and corners. The Missing step of Problem A (identification with H_D) is untouched.

## Fork record (author directive 2026-10-15 / 2026-11-20)

The obstruction "the dressed cut keeps h at the area-term order" depends on the following hypotheses. For each, the relaxation and what was explored:

| # | Hypothesis | Relaxation | Explored here? | Outcome |
|---|---|---|---|---|
| H1 | Kernel about X with gauge weights w (item-203 input) | Kernel with gauge term about Y_h, weights h (FP paragraph) | no | open: the state then also rotates with h, and its rotation may cancel the N_χ rotation (see A1) |
| H2 | First order in ε | O(ε²) | no | open |
| H3 | Fixed selection of the dressing (σ(J^Y)) | Choose the dressing as e^{−εN}-corrected, i.e. the full-Moyal (Weyl-ordered) inverse | partially: (i) shows J'_{h'} = e^{−εN}J'_h e^{εN}, so a dressing built with the exact Moyal inverse of the gauge transformation is h-independent at this order **as an operator**. Its spectral projections are then not functions of J^{Y_h} | open (A2) |
| H4 | Sharp vs regularised cut | Symbol cuts M_f, J_f | yes | nonzero in every scheme; coefficient moves (J_f/M_f = 0.85 for one ellipse, 0.85 to 1.05 across configurations) |
| H5 | Edge geometry | Flat edges | yes (conditional + numeric) | zero on flat edges, for both cuts |
| H6 | Regime θΛ vs ℓ | θΛ ≫ ℓ | yes (θ = 1) | dressed → −relabelling; the undressed change stays bounded (h leaves the cutoff-growing part of the undressed cut) |
| H7 | Canonical class χ(x²,x³) | General χ, time-dependent N | no | open |
| H8 | Gauge-invariant region algebra / electric centre (scout R2) | Centre-resolved entropy | no | open |

**Ranked open avenues (derivation-first; the review-r1 ranking, adopted):** A1 (kernel about Y_h, weights h; may cancel e^{εN_χ} exactly; transfers the exact N_χ identities and the canonical-class code) > A2 (exact-Moyal / Weyl-symmetric dressing: commuting slice tuples? relation to the Darboux paragraph (iii)) > R2 (centre-resolved or gauge-invariant region algebra, fork H8) > A4 (proper-time L_UV² coefficient with mode sum under B's hypotheses) > A3 (O(ε²)) > general χ / time-dependent N (bottom; expected same-class outcome). Details in "Response to review-r1" above.

## Claim classification

| Claim | Class |
|---|---|
| Plane-wave kernels of i ad_χ, 𝓛_s, N_χ; −z³/24; vanishing iff s affine | established (exact identity) |
| N_χ antihermitian, real | established |
| [N_χ,𝓜_x] = (𝒥−𝓜)_s, [N_χ, ad_l] = ad_s − ad^{(1)}_s, [N_χ,L] formula | established (exact) |
| J'_{h'} = e^{−εN}J'_h e^{εN} + O(ε²), and the F-reduction | conditional (first order; kernel about X and differentiable F are inputs, as in item 203) |
| Flat-edge vanishing at every cutoff power | conditional on (H-loc) and K_w ∝ 1 |
| Canonical-class reduction (orthogonal slice map, decoupled x⁰-modes) | established within the class; the reach of the weights into the class uses an A outside the Hilbert-Schmidt class (scope limit) |
| Lattice values (band, square, disc, ellipse, J_f, coverage, θ = 1) | numerical, within the model (one mode, grid cutoff, spectral dispersion) |
| δS_N ∝ θ²Λ³ per mode | numerical (square: 4.4-5.5e-5 over a ∈ [1/4,1]; disc: 2.8 → 2.5e-5) |
| "relative factor at most of order θ/ℓ² at Λ ~ L_UV" | estimate (per mode, not mode-summed, not proper-time) |
| Undressed change bounded for θΛ ≫ ℓ | numerical observation (three grid values) |
| h removed from the dressed cut at first order | **refuted in the class computed** (χ(x²,x³), one bosonic mode, grid cutoff; curved and cornered edges); not a statement about B's proper-time regulator or the mode sum |
| J_f/M_f = 0.85 | numerical, one ellipse at one parameter point; 0.85 to 1.05 across configurations |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`, `sec:status-A`.

**Placement.** One new paragraph, inserted immediately after the item-203 paragraph ("Dependence of the replica data of the Darboux-tuple cut on the weights") and immediately before `\paragraph{Missing step.}`. No existing text is changed or removed.

**Anchor.** The anchor is the following, which occurs exactly once (asserted by the generator):

```
\paragraph{Missing step.}\r\nAn error-controlled identification of the algebraic inclusion generated
```

It is directly preceded by the item-203 closer, also asserted:

```
...identify the dressed regions with diamonds without Assumption~\ref{ass:emergent-op}, derive the dictionary assumption, and close nothing in Problem~A.\r\n\r\n
```

**Splice.** Canonical `replace(anchor, INS + anchor, 1)`.

```latex
\paragraph{The Moyal remainder in the replica data of the dressed Darboux-tuple cut (derivation within the class; not closure).}
Keep the notation of the preceding paragraph on the Euclidean section, with \(\chi=G_h-G_{h'}\) and \(s=\theta_0\partial\chi\).
In the Weyl calculus of \(x\) write \(\mathcal L_s\phi=s^\mu\partial_\mu\phi\), and let \(\mathrm{ad}^{(1)}_f\) be the first term of the Moyal expansion of \(\mathrm{ad}_f\),
\[
  \mathrm{ad}^{(1)}_f\phi=\mathrm i\theta_0^{\alpha\beta}\partial_\alpha f\,\partial_\beta\phi .
\]

(i) \emph{The generator.} Put \(N_\chi=\mathrm i\,\mathrm{ad}_\chi-\mathcal L_s\).
For \(\chi=e^{\mathrm iq\cdot y}\) and \(z=q_\alpha\theta_0^{\alpha\beta}k_\beta\),
\[
  \mathrm i\,\mathrm{ad}_\chi\,e^{\mathrm ik\cdot y}=2\sin\tfrac z2\;e^{\mathrm i(q+k)\cdot y},\qquad
  \mathcal L_s\,e^{\mathrm ik\cdot y}=z\,e^{\mathrm i(q+k)\cdot y},
\]
so \(N_\chi\) acts by the factor \(2\sin\frac z2-z=-\frac{z^3}{24}+O(z^5)\): it is the sum of the odd terms of order at least three of the Moyal expansion of \(\mathrm i\,\mathrm{ad}_\chi\), and it vanishes when \(s\) is affine.
This factor changes sign under \((q,k)\mapsto(-q,k+q)\), so for real \(\chi\) the operator \(N_\chi\) is antihermitian on the fluctuations, and it commutes with \(\phi\mapsto\phi^\dagger\).
Exactly,
\[
  [N_\chi,\mathcal M_{x^\mu}]=(\mathcal J-\mathcal M)_{s^\mu},\qquad
  [N_\chi,\mathrm{ad}^x_\mu]=\mathrm{ad}_{s^\mu}-\mathrm{ad}^{(1)}_{s^\mu},
\]
while \([\mathrm i\,\mathrm{ad}_\chi,\mathcal M_{x^\mu}]=\mathcal J_{s^\mu}\) and \([\mathcal L_s,\mathcal M_{x^\mu}]=\mathcal M_{s^\mu}\).
By (ii) of the preceding paragraph, to first order \(J'_{h'}=e^{-\epsilon N_\chi}J'_he^{\epsilon N_\chi}\), and the invariance of \(F\) gives
\[
  F\bigl(Q_X,J'_{h'}\bigr)-F\bigl(Q_X,J'_h\bigr)
  =\epsilon\,\frac{\mathrm d}{\mathrm dt}\Big|_{t=0}F\bigl(e^{tN_\chi}Q_xe^{-tN_\chi},J^x\bigr)+O(\epsilon^2),
\]
with \(Q_x\) the kernel at the constant block.
The weights therefore enter the data of the dressed cut only through a rotation of the state of the constant-block cut by \(e^{\epsilon N_\chi}\).
It replaces the Gaussian operator \(L\otimes1\), \(L=\sum_lw_l(\mathrm{ad}^x_l)^2\), by \((L+\epsilon[N_\chi,L])\otimes1\), with
\[
  [N_\chi,L]=\sum_lw_l\bigl\{\mathrm{ad}_{s^l}-\mathrm{ad}^{(1)}_{s^l},\,\mathrm{ad}^x_l\bigr\}
\]
of order at least four in derivatives.
The same argument with \(\mathrm i\,\mathrm{ad}_\chi\) in place of \(N_\chi\) gives the cut of \(Y_h\), and with \(\mathcal L_s\) the relabelling of (iii) of the preceding paragraph.

(ii) \emph{Flat entangling surfaces.} Let \(K_w\) be a multiple of the identity, as for \(w=\delta\) and \(\theta_0^{01}=\theta_0^{23}\).
Assume, extending the hypotheses of the area term of the Jordan cut in Section~\ref{sec:status-B} to \(L+\epsilon[N_\chi,L]\), that the first-order change of the replica data of a region \(D\) of the slice is the integral over \(\partial D\) of a density that is local and linear in the coefficient tensors of \(N_\chi\) and their derivatives.
Assume also that the density is contracted with \(\delta\) and the normal and tangent projectors of \(\partial D\) only, as the reflections of the branched cover allow.
These tensors are \((\theta_0\partial)^{\otimes(2m+1)}\chi\), of odd rank, so in every contraction an index of a factor \(\theta_0^{\alpha\beta}\partial_\beta\) meets a derivative.
Through \(\delta\) this gives \(\theta_0^{\alpha\beta}\partial_\alpha\partial_\beta=0\); through a projector of a flat \(\partial D\) it gives a derivative along \(\partial D\), since \(\theta_0\) is antisymmetric on the normal block.
On a flat \(\partial D\) every such density is therefore a divergence along \(\partial D\) and integrates to zero for decaying \(\chi\), at every power of the cutoff.
The relabelling term of (iii) of the preceding paragraph vanishes there as well, with the first variation of the area of a plane, so flat surfaces do not separate the two cuts.

(iii) \emph{Curved surfaces in a computable class.} Take \(\theta_0^{01}=\theta_0^{23}=\theta\), \(w=\delta\), the Euclidean time \(x^1\) and \(\chi\) depending on \(x^2,x^3\) only.
Then \(N_\chi\) commutes with \(\partial_0\) and \(\partial_1\) and acts on the fields and momenta of the slice by one orthogonal map, so the rotated state is the vacuum of the rotated slice Hamiltonian.
For \(D=\mathbb R\times D_2\) each Fourier mode in \(x^0\) is then a free field of some mass \(M\) on the \((x^2,x^3)\)-plane, the factor of \(K_w\) dropping out.
Put one such mode, with \(M=\frac12\) unless stated, on a periodic grid of side \(24\) and spacing \(a\), with momentum cutoff \(\pi/a\).
Take \(\chi=\theta^{-1}e^{-\lvert y-c\rvert^2/(2\ell^2)}\) with \(\ell=2\) and \(c=(13,10.7)\) unless stated, so that \(s\) does not depend on \(\theta\).
Write \(\delta S_N\) and \(\delta S_s\) for the first-order changes of the entropy of the cut under \(N_\chi\) and under \(\mathcal L_s\).
For a band with two flat edges, cut by grid points, and \(\theta=1\), \(\lvert\delta S_N\rvert\) and \(\lvert\delta S_s\rvert\) are below \(10^{-8}\), at the accuracy of the computation.
The same third-order kernel with \(\theta_0\) removed from its coefficient tensor gives \(4.5\times10^{-6}\) to \(2\times10^{-4}\) there.
For the square \([8,16]^2\), cut by grid points, \(a\,\delta S_s\) stays between \(-6.0\times10^{-4}\) and \(-8.7\times10^{-4}\) for \(a\) from \(1\) to \(\frac14\).
There \(\delta S_N\neq0\), and \(a^3\delta S_N/\theta^2\) stays between \(4.4\times10^{-5}\) and \(5.5\times10^{-5}\) for \(\theta\in\{\frac1{16},\frac14\}\) and \(\theta\le a\).
In the same range the term \(-z^3/24\) alone reproduces \(\delta S_N\) to within \(3\%\) for \(\theta\le a/2\).
For \(\ell=\frac32,3\), \(M=\frac1{10},2,5\), another centre and a rectangle, \(\delta S_N/\delta S_s=\kappa\,\theta^2/(a\ell)^2\) with \(\kappa\) of either sign and \(\lvert\kappa\rvert<1\).
Take the disc of radius \(\frac92\) about \((12,12)\), cut by the spectral projection at \(\frac12\) of the band-limited multiplication by its indicator.
There \(\lvert\delta S_s\rvert\) is below \(5\%\) of its value for an ellipse with semi-axes \(6\) and \(\frac72\), since \(s\) is divergence free in the plane and the circle has constant curvature, so that the first variation of its length along \(s\) vanishes.
Yet \(a^3\delta S_N/\theta^2\) is \(-2.8\times10^{-5}\) and \(-2.5\times10^{-5}\) for \(a=\frac12,\frac25\), and it changes by \(6\%\) when \(\theta\) goes from \(\frac1{16}\) to \(\frac14\).
Cutting the ellipse instead by the spectral projection of the Jordan operator of the indicator, a cut regularised at the Moyal scale, multiplies \(\delta S_N\) by \(0.85\) at \(\theta=\frac1{16}\) and \(a=\frac12\).
For \(\theta=1\), where \(\theta\pi/a\) exceeds \(\ell\), \(\delta S_N/\delta S_s\) falls from \(-0.07\) at \(a=1\) to \(-0.70\) at \(a=\frac14\).
For \(a\le\frac12\) the change of the cut of \(Y_h\) stays between \(-1.0\times10^{-3}\) and \(-1.2\times10^{-3}\), while \(\delta S_s\) grows by a factor \(2.2\).

These are exact identities on plane waves of the Weyl calculus with a first-order reduction in (i), a statement under the stated locality hypothesis in (ii), and computations for one bosonic mode with a grid cutoff in (iii), with exact symbolic and finite-matrix computations.
The kernel with the background gauge term about \(X\) and the differentiability of \(F\) are inputs, as in the preceding paragraph.
At first order in \(\epsilon\), the weights of the selection enter the replica data of the dressed cut through the rotation of the state by \(e^{\epsilon N_\chi}\).
Under the hypothesis of (ii) this contribution vanishes on flat entangling surfaces.
In the computations of (iii) it does not vanish on curved ones or at corners, including a smooth disc for which the relabelling term vanishes, and it depends on how the cut is regularised.
There, per mode, it grows approximately as \(\theta^2\) times the cube of the cutoff, against its first power for the relabelling term, so that, as an estimate, for a cutoff of the order of \(\LUV\) of Equation~\eqref{eq:LUV-def} it is smaller than that term by a factor of at most order \(\lvert\theta_0\rvert/\ell^2\).
In these computations it is not a boundary term on the entangling surface, and at this order the dressed cut does not remove the weights from its replica data.
The values in (iii) are for a grid cutoff, not for the proper-time limits of the area term, and they are not summed over the modes in \(x^0\).
They do not compute the coefficient of the \(\LUV^2\) term, treat \(\chi\) depending on \(x^0\) or \(x^1\), a kernel with the gauge term about \(Y_h\), the Lorentzian data, orders beyond the first, the electric centre or a gauge-invariant subalgebra, identify the regions with diamonds without Assumption~\ref{ass:emergent-op}, derive the dictionary assumption, and close nothing in Problem~A.
```

(The block above is `payload_src_r2.tex`, LF, generated from `payload_src_r1.tex` by the four review snippets. The integrated bytes are `payload_r2.crlf.tex`.)

**Stale passages elsewhere.** The item-203 closer says "They do not decide whether (𝒥−𝓜)_s changes the data". This remains true of that paragraph as a scope statement, and the new paragraph answers the question, so no edit is proposed. No other passage claims that h drops from the dressed cut.

**Ledger guidance for the integrator** (the review-r1 wording, with the r2 POST filled in):

"205 | 291-a-jm-remainder-area | appH sec:status-A, new paragraph after item 203, before Problem A's Missing step: N_chi = i ad_chi - L_s (odd Moyal orders >= 3, kernel 2 sin(z/2) - z); exact [N,M_x] = (J-M)_s, [N,ad_l] = ad_s - ad^(1)_s; first-order reduction of the dressed-cut h-dependence to a rotation of the constant-block state by e^{eps N} (kernel about X and differentiable F as inputs); flat edges: zero under an edge-locality hypothesis (conditional); canonical class chi(x^2,x^3), one x^0 mode, grid cutoff (numerical): nonzero at corners and on a smooth disc where the relabelling term vanishes, ~theta^2 Lambda^3 per mode vs Lambda, cut-scheme dependent (J_f/M_f = 0.85 for one ellipse); relative factor at most ~|theta0|/l^2 at Lambda ~ L_UV (per-mode estimate); in this class the dressed cut does not remove h at first order. PROGRAMME-CONDITIONAL; Problem A remains OPEN; no label change. appH POST 2c3008d8cf21ceca0baf18270c51a83dc8ae6e14."

## Verification scripts

All scripts are in `proposals/291-a-jm-remainder-area/`. Run them from the repository root.

| Script | sha1 | Checks |
|---|---|---|
| `lattice_core.py` | 83b6aec1131bd36afc8c4e4a83e0811d219d0ab7 | grid, exact antihermitian Fourier generators, δX/δP, entropy, symbol cuts |
| `verify_291_sym.py` | b7568623ad8adf889a33a32cba756987dfba3514 | S1-S6, with teeth |
| `verify_291_num.py` | 143f20964166cdb3cc01d4f09ea90297dfebb2cd | N1-N7, with teeth |
| `scan_291.py` | 65e78386f7e17879a12ffbf76a2bd0681449f15c | large-grid square record (n up to 96) |
| `make_payload_r1.py` | 387e77f049378223b6b66dcdac9da977ba3ca73a | r1 payload generator (kept, unchanged) |
| `make_payload_r2.py` | cafa4449c4a9a9270e97c917c1370636a2f6fb7b | r2 generator: pins PRE, `payload_src_r1.tex` (eaa6e2af6f3e0e26f908c03c899afc221b63b2db) and `review-r1.md` (f3c646d80c40af1427613c016a4bd3470416cb7f); applies the four snippets; nothing-else-changed proof with control; all r1 guards, controls and backslash survival |

**Reproduction pack:**

```
python proposals/291-a-jm-remainder-area/verify_291_sym.py
  -> 40 lines "OK", last line "ALL SYMBOLIC CHECKS: PASS"
     key: "S3 [N_chi, M_x^2] = (J-M)_{s^2} OK", "S5 [N_chi, ad_2] = ad_{s} - ad^(1)_{s} OK",
          "S1 N_chi = 0 for chi of degree <= 2 (s affine) OK", "S1 N_chi != 0 for chi of degree 3 (teeth) OK",
          "S6 trial k: normal-normal block of Pn.theta is zero OK" (k=0..3) with "teeth: Pn.delta has NN block OK"
python proposals/291-a-jm-remainder-area/verify_291_num.py     (~2 min)
  -> "ALL NUMERICAL CHECKS: PASS"; invariants:
     N1 asym <= 6e-16, [N,X]_DD vs dense <= 7e-17
     N2 band: full/flow/rem |dS| <= 2.0e-9 ; control grad = -1.976e-04 (n=24), -4.537e-06 (n=36)
     N3 symmetric chi: |dS| <= 1.0e-9 ; asymmetric: flow -1.095e-03, rem +1.061e-05
     N4 rem*a^3/theta^2 = 4.43e-05 5.00e-05 5.08e-05 4.44e-05 5.03e-05 5.16e-05
     N5 theta=1 rem/flow = -0.074 -0.161 -0.280
     N7 disc rem*a^3/th^2 = -2.809e-05 (n=48), -2.499e-05 (n=60); theta 1/4: -2.649e-05; Jf/Mf = 0.849
python proposals/291-a-jm-remainder-area/scan_291.py           (~4 min)
  -> θ=1/16 n=96: flow*a=-8.6429e-04 rem*a^3/th^2=+4.8744e-05 rem3/rem=0.9904
     θ=1/4  n=96: rem*a^3/th^2=+5.4315e-05 ; θ=1 n=96: rem/flow=-0.69793 full=-1.0443e-03
python proposals/291-a-jm-remainder-area/make_payload_r2.py
  -> "snippet m3/m2/m1/M1: original found exactly once (whitespace-insensitive), replaced verbatim"
     "nothing else changed: reverse(r2) == r1; 12 byte-diff regions, all inside the 4 snippet originals"
     "CTRL-FIRED nothing-else-changed (stray edit injected)"
     payload_src_r2.tex sha1 53d26d03cfa174f64a93246befa331c8b18157f5  8924 B
python scripts/payload_kit.py selftest   -> SELFTEST PASS (23 positive controls fired; ...)
```

**Generator output** (`make_payload_r2.out`, sha1 01440ae65d103d70ddf4e440edab81d4bff029af):

```
payload guards: CLEAN   (23 CTRL-FIRED lines: bom ... orphan-name)
backslash-survival: CLEAN ; CTRL-FIRED backslash-survival
token counts src == payload > 0 for 32 escape-prone tokens ; CTRL-FIRED token-count
label-vocabulary: CLEAN ; CTRL-FIRED label-vocabulary
ref resolution: CLEAN (sec:status-B, eq:LUV-def, ass:emergent-op each defined once) ; CTRL-FIRED ref resolution
PRE   sha1 087d64171191576c2d64d48c9d5598f74f38a753  1632156 B
INS   sha1 3a8debc2a465b217ff7899c52a8b6b17d46ce7c6  8997 B  CRLF=72
POST  sha1 2c3008d8cf21ceca0baf18270c51a83dc8ae6e14  1641153 B
anchor PRE line 2471, POST line 2543 ; payload POST lines 2471-2542
POST slice check: OK; independent replace(anchor, INS+anchor) == POST
```

INS = r1 INS + 342 B (8655 -> 8997; one added line, CRLF 71 -> 72). Spliced copy: `appH-microscopic-proofs-spliced-r2.tex` (= POST).

**Certificate** (`cert-r2.log`, sha1 e4397cab975f2e92bb2483efc0a707d16f1c94c7). Command: `python scripts/payload_kit.py cert <scratchpad>/cert291r2 chapters/appH-microscopic-proofs.tex=proposals/291-a-jm-remainder-area/appH-microscopic-proofs-spliced-r2.tex --probe "The Moyal remainder in the replica data of the dressed" --probe "at this order the dressed cut does not remove the weights"`

```
2c3008d8cf21ceca0baf18270c51a83dc8ae6e14 chapters/appH-microscopic-proofs.tex (1641153 B)
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 662 pages, 4642429 bytes
probe 'The Moyal remainder in the replica data of the dressed': 1
probe 'at this order the dressed cut does not remove the weights': 1
git diff --check rc=0 ; control FIRED ; scratch trees removed: True ; CERT PASS
```

Right-margin re-check for the longer M1 sentence: 0 Overfull boxes (max 0.000pt) in the full 662-page build; the new sentences carry only short inline math (longest inline: `\(\lvert\theta_0\rvert/\ell^2\)`), and the kit's long-inline guard is CLEAN with its control firing. `payload_kit.py selftest`: SELFTEST PASS (23 positive controls fired). The r1 artefacts (`payload_src_r1.tex`, `payload_r1.crlf.tex`, spliced-r1, `cert-r1.log`) are kept unchanged for audit.

## Decisions Taken

1. **Generator choice.** I chose to express the dressed h-dependence through the unitary N_χ rather than computing dF[(𝒥−𝓜)_s] directly.
   - Reason: it is exact at first order, it turns an operator perturbation of the cut into a state rotation with a fixed cut, and it makes the comparison with the undressed cut (i ad_χ) and the relabelling (𝓛_s) linear.
   - Rejected alternative: perturbing the spectral projections of a non-commuting perturbation directly. That approach is ill-defined for sharp cuts.
2. **Model class.** The canonical class χ(x²,x³) with one x⁰-mode on a grid.
   - Reason: it is the only class in which the rotated Euclidean state has a slice Hamiltonian without constructing a slice on nonconstant backgrounds. That construction is an open item of item 203.
   - Rejected alternatives: a 4D proper-time computation (not feasible within the evidence boundary); general χ with time-dependent N (no slice structure).
3. **Discriminating test (R1).** Three cut schemes were used: sites, M_f and J_f. The disc was chosen as the decisive smooth region because the relabelling term vanishes there.
4. **Thresholds of N1/N2 reset after run 1.** The reset gates sit at the measured noise floor. The failing run is kept, and the reason is recorded in the script. This should be re-checked by the gatekeeper.
5. **Headline.** The headline reports the negative ("does not remove h") together with the positive quantification (flat edges zero, suppression of at most order θ/ℓ²) and the forks A1/A2. No status change.
6. **Round 2: snippets applied verbatim, derived mechanically from the pinned review.** Reason: the review fixed the exact text; deriving it from the pinned file removes transcription drift. Rejected: hand-editing the source (no proof that nothing else changed).
7. **Round 2: fork ranking.** Adopted the review's ranking A1 > A2 > R2 > A4 > A3 > general χ. It differs from r1 only by inserting R2 (centre-resolved region algebra) above A4; I agree, since R2 is positive-aimed (it may isolate h as a centre label, which is derivation-grade for the replica data), while A4 yields a coefficient that, if nonzero, re-confirms the same bounded outcome.

## Milestone assessment

Routine. The package derives no critical-path step. It is a bounded result for one candidate route: whether h drops from the dressed cut at first order. That result redirects follow-up work to A1 and A2, both aimed at a positive outcome.

## Status-label recommendation

At the full-GR / matrix-derived scope, the critical-path set from ch17 and the ledger is A, B, C, D1, E, F, G-derived, N. Problem A remains OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL. No label change.

## Author decision needed

None.

## Remaining open step

- **For this sub-target.**
  - A1: the kernel with the gauge term about Y_h, weights h. Does its h-rotation cancel e^{εN_χ}?
  - A2: a Weyl-ordered (exact-Moyal) dressing with h-independent projections, and its slice structure.
  - A3: O(ε²).
  - R2: a centre-resolved or gauge-invariant region algebra, isolating h as a centre-label weight.
  - A4: the proper-time L_UV² coefficient of δS_N with the mode sum.
  - A3 is listed after A4 in the adopted ranking; general χ / time-dependent N is at the bottom.
- **For Problem A.** The Missing step (error-controlled identification with H_D or U_ent[I] for the general matrix model) is untouched.

## Special instructions for the gatekeeper

- **Must not be asserted:**
  - that the L_UV² coefficient with proper-time limits is computed;
  - that the 4D mode sum is done;
  - that results hold for χ depending on x⁰ or x¹;
  - that flat-edge vanishing is unconditional (it is under (H-loc));
  - that the |θ0|/ℓ² suppression is more than an estimate;
  - that "does not remove the weights" holds outside the class computed (r2 closer scopes it to "these computations");
  - that J_f/M_f = 0.85 is a general factor (one ellipse; 0.85 to 1.05 across configurations).
- **Round 2:** re-run `make_payload_r2.py` and confirm INS 3a8debc2a465b217ff7899c52a8b6b17d46ce7c6 / 8997 B and POST 2c3008d8cf21ceca0baf18270c51a83dc8ae6e14 / 1641153 B; `diff payload_src_r1.tex payload_src_r2.tex` shows exactly the four snippets.
- **Please re-check:**
  - **Sign and factor conventions** of z = q_αθ0^{αβ}k_β against the item-203 definitions, (θ0∂f)^μ = θ0^{μα}∂_αf in particular (S1, S4).
  - **The reduction step.** F(Q, U*TU) = F(UQU*, T) with U = e^{εN} requires N to commute with †. N is real (S2 plus a real χ).
  - **N3's zero** is by a reflection under which N is odd. Off-default: move c to (13, 12.3) and confirm it becomes nonzero.
  - **The N1/N2 threshold reset** (Decision 4) against `verify_291_num_run1_thresholds.out`.
  - **Off-default runs** suggested:
    - `scan_291.py` with c = (10.2, 14.1);
    - N7 with an ellipse of other axes;
    - M near the cutoff (M = 5 is already at about 0.8·π/a for n = 48).
  - **Scope limit:** reaching χ(x²,x³) from the weights uses an x⁰,x¹-independent A, outside the Hilbert-Schmidt class of the Darboux paragraph (ii). The payload does not claim this reach, and states the class directly.
- **Housekeeping.** A `__pycache__/` directory was created in the proposal folder by Python imports; removing it was not permitted in this session. The superseded row-construction core was moved to the session scratchpad, outside the repository.
