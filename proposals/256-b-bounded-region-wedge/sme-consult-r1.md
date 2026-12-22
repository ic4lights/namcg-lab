SME-CONSULT: answered

All three answers below come from the body text. I extracted the PDFs locally with pdftotext, so none rests on an abstract alone. Journal record data comes from the arXiv abstract pages. I did not fetch the journal or Crossref records themselves, so `scripts/citecheck.py` should confirm the BibTeX fields.

## Q1. Ricci-flatness in Steinacker

**Yes, but with a qualification the gatekeeper's F3 needs.** Both texts state linearised Ricci-flatness for on-shell U(1) fluctuations of flat Moyal-Weyl space. The Ricci-flat statement is made for the **unimodular, traceless** part of the fluctuation. That is the part that drops the `delta rho` / `tau` mode.

**Steinacker, JHEP 0712:049 (arXiv:0708.2426v3), Sec. 4**
- Eq. (63) is `G^{ab}` for the effective metric of the U(1) fluctuation.
- Eqs. (65)–(68) set up the first-order expansion `h_ab` about flat `g_ab`. Eq. (68) is `h^ab`, and the paper notes it equals Rivelles' metric "up to a trace contribution which arises here from the density rho (46)".
- **Eq. (69)** is the linearised Ricci tensor of the **full** `G_ab`:
  `R_ab = ∂_c ∂_(b h_a)^c − ½ □h_ab − ½ ∂_a ∂_b h`.
  - It keeps the trace part. Eq. (70) gives `h = 2θ^{af} F_{fa}`.
  - Eq. (71) gives the scalar curvature `R = θ^{af} ∂^c ∂_c F_{a0f}`.
  - So the `½ ∂_a ∂_b h` term is present. This matches the proposal's `Ric1 ⊃ ½ ∂∂ tau`, up to the sign convention for `tau` versus `h`.
- **Eq. (72)** is the linearised Ricci tensor of the unimodular metric `g~_ab = e^{-?} G_ab` defined in (55). I could not recover the exponent from the extracted text.
- **Eq. (73)** is the on-shell result `R_ab[g~] = 0 + O(θ²)`, using the vacuum Maxwell equations `∂^a F_{a0b} = 0 = ∂^c ∂_c F_{a0b}`.
- Steinacker states this is "as pointed out in [31]", i.e. Rivelles. He adds that the Riemann tensor is first order and non-zero.
- So the conformal term is not part of the Ricci-flat claim. In 0708.2426 it is displayed in (69) and then removed by passing to `g~` in (72)–(73).

**Steinacker, CQG 27 (2010) 133001 (`Steinacker2010`, arXiv:1003.4134), Sec. 4.2 "Metric perturbations from U(1) gauge fields"**
- Eq. (125) gives `h_μν`. It carries an explicit trace subtraction, `−½ (…) G_μν`, so it is traceless. The text says "As a check, observe that `h = G^{μν} h_μν = 0`".
- Eq. (127) is the linearised Ricci tensor `R^(1)_μν = (∂_(μ h)…) − ½ □h_μν − ½ ∂_μ ∂_ν h`.
- Eqs. (128)–(132) are the matrix equation of motion `∂_μ(ρ G^μν) = 0` and its harmonic-gauge consequence. The Ricci tensor then reduces to `−½ □h_μν`.
- **Eq. (133)** is `R_μν[η + h] = 0`. It is attributed to Rivelles [14] and to the matrix equation of motion.
- The background is (anti-)selfdual with `G = g`, i.e. isotropic.
- The unimodular and traceless setup there omits the `delta rho` term, so it does not include `Ric1 = ½ ∂∂ tau`.
- The text then says the Riemann tensor is non-trivial, so these are gravitational waves.

**Also relevant: Steinacker, JHEP 0902:044 (arXiv:0812.3761), Sec. 3.1–3.2**
- Eqs. (63)–(68) have the same structure as the review's (127)–(132).
- **Eq. (74)** is `R_μν = 0` for on-shell U(1) fluctuations around flat Moyal-Weyl space, "first observed by Rivelles [5]".
- Eq. (71) there adds the embedding-metric piece, which is second order.

**The most citable source for the exact claim**
- Eq. (69) of 0708.2426 is the only place I found that shows the trace term `½ ∂∂ h` alongside the Ricci-flat result for the unimodular part.
- For the Ricci-flat statement alone, the cleanest single reference in the Steinacker corpus is eq. (133) of `Steinacker2010`.

**What the literature does not state**
- None of these texts states the `Ric1 = ½ ∂∂ tau − sym(wbar ∂ J)` form with the off-shell `J` term.
- None addresses anisotropic `Thetabar`.
- The statement that on the tree-level shell `Ric1 = ½ ∂∂ tau ≠ 0` for the full `G` is implied by (69) of 0708.2426. It is not stated there as such.

## Q2. Is the general identity published, and which single attribution for F3

**Not found.** I searched, and the one hit that touched anisotropy was not relevant. I found nothing that gives the identity for a finite, anisotropic, invertible constant `Thetabar` with off-shell `J`. Absence from my search is not proof of absence, so I mark this "not found" and not "known to be unpublished".

**What the Steinacker texts do establish**
- **Background.** It is flat Moyal-Weyl, and `G = g` is isotropic in the review's (A)SD case.
- **Order.** The expansion is first order in `F`. The coefficient `θ` enters multiplicatively and exactly through `h_ab`. The 0708 text says "to leading order in θ" in places. The first-order-in-`F` reading is the safer one, and it matches the repository's own `delta G`.
- **Rivelles-type structure.** Ricci equals a θ-contraction of `∂` of the Maxwell equation, plus a trace term, with Riemann non-zero. This appears in (69)–(73) of 0708.2426 and in Rivelles.

**Recommended single attribution for F3: Rivelles**
- The trace-bearing Ricci result with Maxwell-shell vanishing is first in Rivelles. Steinacker (0708.2426, between (68) and (69), and again at (73)) attributes it to Rivelles. The gatekeeper has read Rivelles eqs. (19)–(20).
- If the author wants the matrix-model version, add `Steinacker2010` eq. (133) as a second key. It is already in the bib.

**Rivelles BibTeX data (verified from the arXiv abstract page)**
- Author: V. O. Rivelles.
- Title: "Noncommutative Field Theories and Gravity".
- Journal: Phys. Lett. B 558 (2003) 191–196.
- arXiv: hep-th/0212262 (v3).
- DOI: 10.1016/S0370-2693(03)00271-5.
- Not verified: the DOI against the Crossref record. `citecheck.py` does that.

**Other keys, if wanted (from arXiv abstract pages)**
- Steinacker, "Emergent Gravity from Noncommutative Gauge Theory", JHEP 0712:049 (2007), arXiv:0708.2426, DOI 10.1088/1126-6708/2007/12/049.
- Steinacker, "Covariant Field Equations, Gauge Fields and Conservation Laws from Yang-Mills Matrix Models", JHEP 0902:044 (2009), arXiv:0812.3761, DOI 10.1088/1126-6708/2009/02/044.
- Steinacker, "Emergent Geometry and Gravity from Matrix Models: an Introduction", Class. Quantum Grav. 27 (2010) 133001, arXiv:1003.4134, DOI 10.1088/0264-9381/27/13/133001.
- H. S. Yang, hep-th/0611174, is "Emergent Gravity from Noncommutative Spacetime", Int. J. Mod. Phys. A 24 (2009) 4473, DOI 10.1142/S0217751X0904587X. I did not read its body or check its Ricci claims. Do not use it for F3 without reading it.

**Suggested clause wording, for the researcher to judge.** I would not describe the payload identity as new in kind. It generalises the first-order, flat-background statement to a constant anisotropic block and tracks the off-shell `J` term.

## Q3. Leading `LUV^2` coefficient (context only)

**Yes.** This is verified from the body of Solodukhin, "Entanglement entropy of black holes", Living Rev. Relativity 14 (2011) 8, arXiv:1104.3712.

- **Expansion (eq. 48).** For a smooth closed codimension-2 entangling surface in curved spacetime:
  `S = s_{d−2}/ε^{d−2} + s_{d−4}/ε^{d−4} + … + s_0 ln ε + s(g)`.
- **Leading term.** The text says "`s_{d−2}` is proportional to the area of the surface Σ".
- **Subleading terms.** "All other terms in the expansion (48) can be presented as integrals over Σ of local quantities constructed in terms of the Riemann curvature of the spacetime and the extrinsic curvature of the surface Σ".
- **Eq. (49).** The general form of the `s_{d−2−2n}` term is a sum over `Rl k^{2p}` with `l + p = n`. So curvature and shape enter first at `n = 1`, which is `ε^{−(d−4)}`. For d = 4 that is the `ε^0` / log order. The area term itself has no shape dependence.
- **Operator generality, Sec. 3.7.2.** The operator is `D = −(∇² + X)` with `X` a scalar function. The singular-surface heat-kernel coefficient `a_1^Σ` (eq. 70) is proportional to the area, with a factor depending only on the cone angle.
  - Curvature and `X` appear first in `a_2^Σ`.
  - Bulk coefficients are the same as for a smooth space.
- **Hypotheses to respect.**
  - The coefficient is regulator-dependent, so "the flat-cone value" must mean the flat-cone value for the same regulator and operator.
  - A first-order term in the operator, as with the matrix-model density weight `ρ`, is not covered by `D = −(∇² + X)`. The Weyl-rescaled `g~` form of 0708.2426 (55)–(57) is Laplace-type with a dilaton coupling. I have not checked that the leading coefficient is unaffected there. It should be, by the standard heat-kernel structure, but I did not verify it.

## Not verified
- The Rivelles body. The gatekeeper read it, and I did not re-read it.
- The exponent in the 0708.2426 definition of `g~` (55)/(72). The text extraction garbled it.
- The `R = θ^{af} ∂^c ∂_c F_{a0f}` normalisation in (71).
- The Yang paper body.
- Crossref/DOI records for all the keys above.

**Sources**
- https://arxiv.org/abs/0708.2426
- https://arxiv.org/abs/1003.4134
- https://arxiv.org/abs/0812.3761
- https://arxiv.org/abs/hep-th/0212262
- https://arxiv.org/abs/hep-th/0611174
- https://arxiv.org/abs/1104.3712
