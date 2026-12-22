VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/1

## Verdict
The mathematics checks out within the stated class. But the payload never says that the G-constant separation δ is a definitional input that takes over the role of the proper-time limits. A reader can therefore take "with no hypothesis on proper-time limits" to mean that H_Λ is removed, when it has been relocated. That needs one added clause. Three small precision fixes are also needed.

## Source reading
- **Coverage:** certified 4-pass scan of fc20cb3a plus a delta attestation (5 hunks read in full). This is not a literal full scan.
- **Base:** HEAD's appH, CRLF-normalised, hashes to fc20cb3a9474460171788328fc63ee75102df0d5 (1,403,744 B), the attested base. I read all four attestations (16, 7, 9 and 13 findings).
- **Delta.** `git diff -U0 -- chapters bib` shows exactly 5 hunks:
  - bib L1416-1453: Rivelles2003, KarczmarekSabellaGarnier2014, MazzeoVertman2012. All three citecheck VERIFIED, and each key is unique.
  - appH L2255-2257: item 252 qualifier.
  - appH L2372-3284: items 252-261, 913 lines.
  - appH L4002: item 252 E2.
  - appH L4218: item 259 assumption re-anchor.
- **Unchanged files:** the other 29 .tex files total 420,040 B, unchanged. Live pins are appH d640b42b… and bib 184f5bf7…. DIGEST CURRENT, tree dirty as expected.
- **Read in full:** every changed or inserted line; appH L2196-2370 (the B entry, missing step and criterion); ch03 eq:LUV-def; ch08 eq:s-limits; ch06 ass:EE (L71-83) and H_area (L155-173); ch17 L645-712 and L121-137; MILESTONE.md; ledger ## 261; the scout report sections 0-1 (R1-R3); verdict lines of reviews 258-r2, 260-r2 and 261-r1, plus the H_Λ consequence and follow-up passages of 261-r1 (L36, L148-158); the proposal; the payload; all scripts' headers and logic.
- **Scan triggers:**
  - 3(a): satisfied by the route above.
  - 3(c): I agree it is not triggered. No definition, assumption, scope or status passage is edited.
  - 3(b): not applicable.

## Claim under review
- **Problem B.** The ledger reads, verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." ch17 L664-665 and L707-710 give the target: tensor-block stationarity from the microscopic action, with ass:EE no longer an assumption and no use of ass:dictionary.
- **Claim:** at the constant block, Gaussian order, one loop, the vacuum MI I_δ of the Jordan-cut algebras of D_∓ at fixed G-separation δ has the following properties:
  - it needs no lower proper-time limit (up to e^{−cδ²Λ²});
  - it equals κA_G(∂D)/δ² with no δ^{-1} term for smooth data;
  - at first order, with constant G-width, δI_δ = κδA_G/δ² + …, at frozen-model tier.
- **Consequence:** the item-256 small-ball equivalence holds for the δ^{-2} coefficient of I_δ with no proper-time hypothesis. The change of functional from S to ½I_δ is explicitly not derived.
- **Side results:** a Paley-Wiener non-commutation lemma, and numerics.

## Checks performed

**Re-derivations by hand (a different route from the proposal).**
- **D1 normalisation.** ln Z = ½∫ds/s Tr e^{−sO}, so S_n = (1/(2(1−n)))∫ds/s T_n. With T_n = (1/12)(1/n−n)A/(4πs) and a lower limit Λ^{-2}, S_n = (1+n)AΛ²/(96πn), which gives AΛ²/(48π) at n = 1 (= L2853). The Rényi MI formula follows. Verified.
- **D2 finiteness.** Near ∂D_−, the distance to D̄_+ is at least δ. So the covers of D_− and D_−∪D_+ agree on balls of radius at least δ/2 there, and ρ^{D_+} is exponentially small. Mid-shell points sit at δ/2 from both surfaces. Hence T^comb = O(e^{−cδ²/s}). Any lower limit s_min(x), including a pointwise or Θ-magnitude one, changes I_δ only by ∫_0^{s_min}, which is exponentially small when δΛ ≫ 1. This uses the same finite-propagation tier as L3025. Verified.
- **D3 planar.** The 4D and in-Π G-distances between the parallel 2-planes coincide, because ν is orthogonal to the tangent planes. The heat kernel factorises. Substituting x = s/δ² gives I_n = δ^{-2}(8π(1−n))^{-1}∫x^{-2}(2m_0−F_n(x))dx. The integral converges at both ends: F_n → 2m_0 exponentially as x → 0, and x^{-2} controls large x. The total monodromy of the two-point cover is trivial. Verified.
- **D4 parity.** The rotation (u¹,u²) → −(u¹,u²) about the mid-surface, with k → −k, maps cover(D_−) to cover(D_+) and preserves cover(D_−∪D_+). I traced the gluing orientations myself. For an odd perturbation V, δT^{D_−}[V] = −δT^{D_+}[V], and the combined cover gives 0. The dimension-one terms (tr K∂_{u²}, u²K∂∂, the measure) are odd. Verified at frozen-model tier.
- **D5 generators.** In G-Fermi coordinates, ∂D_± are exactly u² = ±δ/2. The generator list u¹∂_{1,2,a}, u²∂_a, y^b∂_a, u²∂_2 covers all 10 metric components (1+1+2+2+3+1). The first four preserve the covers.
  - For the doubled readings, the odd normal components are removed by the piecewise-linear passage to Gaussian normal coordinates, which fixes Π pointwise.
  - Frozen variation: κ(δA_G/δ² − 2A_Gδ(δ_G)/δ³). Verified.
- **S1c.** Λ_UV ~ Θ^{-1/2} with Θ = (½ΘΘ)^{1/2}. With δ² ∝ Θ, δI/I = −ε(θ₁²−θ₂²)/(θ₁²+θ₂²). Verified, and it agrees with L2886-2890.
- **D6 Paley-Wiener.** If [P_Λ, 1_D] = 0, then P_Λ1_D is a projection onto band-limited functions supported in D̄. These are entire, hence zero. But for f ≥ 0, f ≠ 0, the transform at 0 equals ∫f > 0, so P_Λ f ≠ 0, a contradiction. Valid for 0 < Λ < ∞ and for D with interior in the space on which the multiplier acts.
- **Small balls.** Combining with L2742/L2755 gives (4π/15)ℓ⁴∂_1𝔍¹ on δρ = 0. The δ^{-2} coefficient is well defined (δ → 0 at fixed ℓ), and the δ^{-1} term is absent for smooth data. The transfer is valid at the stated tier.
- **Emergence.** At the constant block, G comes from C^{μν} and D_± are J-spectral sets. Away from the block the payload states that the region uses ass:dictionary. Spacetime stays emergent.

**Reproduction pack, re-run in a scratch copy.**
- All script, output and payload hashes match the pack.
- teeth, mi_radial (8 PASS), planar (3 PASS) and moyal (5 PASS, full run) reproduce byte-identically.
- The generator, run in a scratch mirror, gives identical output: 23 CTRL + 6 BCTRL + 11 XCTRL fired, none DEAD.
- `payload_kit selftest` PASS.
- I recomputed both POSTs independently:
  - INS = CRLF(src) + CRLF. Splicing immediately before the unique anchor gives 8d706ebe1a20207c69aeceaaa9be589a1b1f9280 / 1,493,997 B, with the payload at L3285-3378 and the anchor at L3379.
  - The bib PRE + CRLF + entry gives 4f0008831b07f7c1277f0dd8a5c8a44b17698ada / 44,044 B.
  - No bare LF, BOM or non-ASCII.
- Certificate (my run): rc = [0,0,0,0], 0 undefined/multiply defined, 0 bibtex warnings, Overfull 0, 615 pp, probe 1, diff --check control FIRED, CERT PASS.

**My own checks (independent code and off-default parameters).**
- **Proper-radius radial discretisation** (my code, different from the proposal's chart-r chains), anisotropic areal bump at fixed G-width:
  - amp +0.3, w = 40: ratio 1.697 / 1.703 / 1.709 against a predicted A_G ratio of 1.690.
  - amp −0.2, w = 40: ratio 0.638 / 0.637 / 0.635 against 0.640.
  - At w = 16 the deviation grows to 2-4%, falling off with width as dimension-two data should.
- **Odd widths d = 5, 7, 9, new radii:**
  - Symmetric shell: β/(αd) = −0.010, −0.006, −0.001.
  - Shell shifted by +d/2: +0.990, +0.988, +0.988 (predicted +1).
  - αδ_eff² is constant to 1.3% (κ ≈ 0.00516, against the proposal's 0.00514).
- **Proposal's C3 off-default** (Ω_r = 0.80, Ω_t = 1.12, w = 30): ratio 1.967 against a predicted 1.960. Area-only is 1.254 and chart is 1, so the data again select A_G/δ_G².

**Citation.**
- I read CMT 1412.6522 pp. 3-6 myself:
  - eq. (6): S(A,ε) ~ ½I(A_{ε/2}, A^c_{ε/2}), "a particular geometric regularization of entropy";
  - eq. (12): in d = 4, only the 1/ε² term and the m² log(mε) term appear;
  - "only even powers of ε appear";
  - "will not be the same as … heat kernel"; "physical for all powers".
- The payload's attributions are supported.
- citecheck on the spliced copy: VERIFIED. The key is unique and not cited elsewhere.

## Findings

**F1. Major (tier / honesty). Location: payload L43-60 and the closing scope sentences.**
- **Finding.** The constancy of δ in G-units is a definitional input. The payload's own teeth show that a δ tied to eq:LUV-def fails off the isotropic locus, exactly as item 257 found for S. The regulator choice has therefore moved into the definition of I_δ; it has not disappeared. The payload states the choice only as "keep the shell of constant G-width δ" and then says "with no hypothesis on proper-time limits".
- **Reason.** The scout flagged this as the R1 caveat ("That is precisely H_Lambda, now stated geometrically"). Without the clause, the ledger and later readers may record H_Λ as removed for the Problem B chain.
- **Required action.** Add the clause in Corrected snippet (a).

**F2. Minor (precision). Location: payload L12-13.**
- **Finding.** "Each of the three entropies in it obeys the fixed-algebra first law" presupposes that the three reduced states are density matrices. On the continuum algebras, which is the regulator-free setting this paragraph is about, the individual entropies are not finite.
- **Required action:** snippet (b).

**F3. Minor (wording). Location: payload L31-32.**
- **Finding.** The integrand is (4πs)^{-1}(2m_0 − F_n). It is not "the relative trace of the cover of a plane branched at two points".
- **Required action:** snippet (c).

**F4. Minor (precision / overreach). Location: payload L63-66.**
- **Finding.** As written, "the Laplacian of G" with 1_D(J) for D ⊂ Π reads as a 4D statement. In 4D, 1_D(J) = 0 for D ⊂ Π, which commutes trivially. The lemma is true for the slice Laplacian and 1_D(J_1,J_3,J_4) with Λ > 0.
- Also, "depends on the order" is stronger than what non-commutation proves: the compositions are different operators, but unequal entropies are not shown.
- **Required action:** snippet (d).

**F5. Minor, optional (notation).** The symbol κ already appears as κ_D (L2425) and κ_σ (L3072), and as the surface gravity in ch06. δ serves both as the variation symbol and as the separation ("δ(δ_G)/δ³"). Consider writing κ_I.

**F6. Minor, optional.** "An infrared mass μ, as in the upper limit of eq:s-limits": CMT's result is for a mass, and a sharp s_max is not a mass. Suggested wording: "An infrared mass μ, of the order of the scale of the upper limit in …".

**Earlier findings:** none (round 1).

**New findings surfaced by the delta scan:**
- **D-1, minor.** L2373: "of the paragraph on the Schwinger--Dyson insertion" points forward (to the paragraph at L4002) without "below". This is the same class as attestation-1 finding 5.
- **D-2, minor.** Notation crowding of κ (see F5).
- **No PRIOR-CLAIM-ERROR.** As spot re-derivations within the delta I checked: the ball coefficient (√π/16)(κ_σ + 5/12 trk) from L3093 (my sphere average gives 5/3 trk); ℓ²/12 at L2882; m_0(2) = −1/8 at L2865; and (4π/15)ℓ⁴ at L2755. Hunks L4002 and L4218 are consistent with the paragraphs they reference (L2372-2416, L3015-3066). Item 260's "once the remainder … is bounded" (L3203) and item 261's discharge (L3271-3273) are mutually consistent. The new payload makes no delta passage stale: L2994-2995 and L3271-3273 concern S and stay true.

## Scope of what is established
- **Derived within the class:**
  - the replica-MI formula;
  - UV finiteness and independence from any lower proper-time limit (finite-propagation tier);
  - the exact planar law κ/δ_G²;
  - the Paley-Wiener lemma, for the slice Laplacian with 0 < Λ < ∞.
- **Frozen-model tier (no remainder bound uniform as ∂D_± approach):**
  - no δ^{-1} term for smooth data;
  - δI_δ = κδA_G/δ² at constant G-width;
  - the small-ball equivalence for the δ^{-2} coefficient.
- **Conditional (PROGRAMME-CONDITIONAL):**
  - that ½I_δ, or its δ^{-2} coefficient, is the entropy of ass:EE is not derived, and the constancy of δ is an input (F1);
  - κ versus G_eff is F-gated;
  - the region uses ass:dictionary off the block, and the reading also uses ass:emergent-op and ass:lorentzian.
- **Numerics:** consistency checks, not proofs.
- **Status:** Problem B remains OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL. No label change.

**Researcher's structural recommendations.** I confirm that neither is in the payload, and the payload does not presuppose either.
- Recommendation 1 (MI-regularised ass:EE) changes an assumption's form. Under the autonomy directive it is a STRUCTURAL / fundamentality matter, pre-approved if it keeps emergence. It is not an AUTHOR-DECISION.
- R3 (a shared spectral cutoff) is the same kind of matter.
- No flag is needed. Record both as routing leads.

**Open avenues, ranked:**
1. A uniform two-edge ("colliding edges") remainder bound as δ → 0. This would lift D4/D5 to item 261's tier. Ungated.
2. A fundamentality package stating ass:EE in MI-regularised form at constant G-separation (structural; full scan). This is the step that would let this route count for B.
3. The smooth-data dimension-two terms and the ln δ coefficient.
4. The Jordan cut away from the constant block, to remove ass:dictionary from the region. Touches A.
5. Moyal corrections in the window δ ~ Θ^{1/2}.
6. κ versus G_eff through CMT's Adler-Zee link. F-gated.
7. R3, a shared spectral cutoff. It makes H_Λ true by construction, not by derivation, so it ranks lower.

**Bottom of the list:** the kinked-data δ^{-1} term, and mode-cutoff entropies of A^J_D (the D6 class).

## Recommended disposition
Revise (round 2): apply snippets (a)-(d), regenerate, and re-certify. The anchor, bib entry, splice mechanics and certificate are otherwise sound. Do not integrate r1.

## Corrected snippet
No new physics and no extra assumptions are involved.

(a) In the closing scope paragraph, immediately before "These statements do not identify":
```latex
The separation \(\delta\) is held constant in \(G\)-units by definition and is not derived; since a
separation tied to Equation~\eqref{eq:LUV-def} fails off the isotropic locus, in any identification with
the entropy of Assumption~\ref{ass:EE} the choice of \(\delta\) takes the place of the hypothesis on the
proper-time limits.
```

(b) Replace "Each of the three entropies in it obeys the fixed-algebra first law of this section, so" with:
```latex
In a regularisation in which the three reduced states are density matrices, each of the three entropies
obeys the fixed-algebra first law of this section, so
```

(c) Replace "a function of \(s/\delta^2\), the relative trace of the cover of a plane branched at two points," with:
```latex
a function of \(s/\delta^2\) built from the relative traces of the covers of a plane branched at one
point and at two points,
```

(d) Two replacements in the *Mode cutoffs* paragraph:
- Replace "no spectral projection of the Laplacian of \(G\) with a finite cutoff commutes with \(1_D(J)\) for bounded \(D\) with interior points" with:
  ```latex
  no spectral projection with a finite positive cutoff of the Laplacian of the metric that \(G\)
  induces on \(\Pi\), acting on the fields at \(x^2=0\), commutes with \(1_D(J_1,J_3,J_4)\) for bounded
  \(D\subset\Pi\) with interior points
  ```
- Replace "therefore depends on the order in which cutoff and cut are composed" with "therefore requires a choice of the order in which cutoff and cut are composed".

Every changed line must be re-checked for margins in the r2 certificate.

Relevant paths:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\262-b-hlambda-regulator\proposal-r1.md
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\262-b-hlambda-regulator\payload_src_r1.tex
- C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk262\own\gk_radial.py (my independent check)
- C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk262\cert.out (my certificate run)
