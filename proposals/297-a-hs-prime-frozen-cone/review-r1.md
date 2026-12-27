VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/2

## Verdict
The central mathematics holds and I re-derived it: claims (1) to (4), the entropy closed forms, the H_S′ moment mapping and the Rényi failure of H_S′ for n=3,4. The pack reproduces bit-for-bit, POST and the certificate match, and an independent quadrature confirms the n→1 identity. Two wording problems block a bare ACCEPT. The Rényi ω-rate is stated for all n>1 although it was computed only for n=2,3,4. The entropy rate (|b|Λ)² is not reconciled with item 210's sentence "ω then enters at first order in |b| … and not at the relative order |b|²".

## Source reading
- **Method.** Digest plus targeted reads. This is not a full scan; the 3(a) scan falls at ordinal 212, which is the next item.
- **Digest and PRE.** `make_digest.py --check` prints DIGEST CURRENT, which proves nothing on this dirty tree. I re-hashed PRE: `59c058c9…` / 1679841, which matches the pin.
- **Dirty tree.** The working tree differs only by `chapters/appH` (items 209 and 210, not yet committed) and non-chapter files.
- **Read in full (appH):**
  - Problem A ledger label (L12-18);
  - item 209, the P_ω first-order paragraph (L2656-2729);
  - item 210, the paragraph (L2731-2783);
  - the A Missing step (L2785ff);
  - B's first-order paragraph, its order s⁻¹ part (L3743-3780, including ∫R = m₀/4πs, ∫D_μν = 0 and δA_G);
  - B's remainder paragraph conclusion (L3836-3901).
- **Not read:** the ch17 A item (beyond the proposal's citation of it) and the rest of the B section.
- **Unreadable files:** none.
- **3(c) judgement.** The payload adds one conditional paragraph and edits nothing else. H_S′ is a local "Assume that" inside item 210 (iv), not a numbered assumption, so it is not a 3(c) definition, assumption, scope or status change.

## Claim under review
- **Package claims.** In B's cover / proper-time scheme at the constant block:
  - (i) the first-order response depends only on [Ξ,1_R];
  - (ii) T_κ is the off-diagonal part of Ξ_h = M_hS_b − S_{−b}M_h;
  - (iii) Ξ_h = 2𝒟_{h̄b} + O(|b|³), and the flow part gives B's δA_G term;
  - (iv) at frozen-cone first order in ∇h, the remainder reduces to Υ_n(β).
- **Consequences claimed:**
  - the 210 (iv) conclusion holds without H_S′ at that order;
  - the ω-rates are (|b|Λ)²ℓ/ℓ_ω for the entropy and (|b|Λ)^{2/n}ℓ/ℓ_ω for Rényi;
  - H_S′'s Λ³ bound holds for the entering moment for the entropy and n=2, and fails for n=3,4;
  - the τ-odd moment is (b_n²/3π|b|⁴)Φ(V), resting on a numerical, unproved identity for d_nΥ_n at n=1.
- **Original target.** Problem A: `ass:dictionary` derived, or route (b). Ledger, verbatim: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." This package is a sub-lemma inside route (b), step 1b.

## Checks performed
**(i) Gauge invariance, re-derived.**
- O = e^{εΞ} with [Ξ,1_R]=0 splits as O_R ⊕ O_{R^c}. So (Oφ_k(0+))|_R = O_R(φ_{k+1}(0−)|_R), and the cyclic and identity gluings are both preserved.
- U is independent of x², so the cover forms are unitarily equivalent. The plane reference term is unchanged too.
- First-order linearity, δL = [Δ,Ξ], then kills Ξ_d. I checked [[Ξ,1_R],1_R] = Ξ_off and [Ξ_T,1_R] = T for off-diagonal T, so Ξ_h and 210's Ξ_T = [T_w,1_R] have the same off-diagonal part.
- Lattice D1: block-diagonal response ≤ 3.6e-13 against an off-diagonal response of 0.06-0.37. Verified from lattice297.out.

**(ii) Shift form, re-derived.**
- (M_hS_b)ᵀ = S_{−b}M_h.
- The commutator entries at (y,y+b) and (y+b,y) are both σh, so w = σh.
- κ = ½σ·cos·ratio, hence h = ½cos(q·y)⟨ζ·∂ω⟩/⟨b·∂ω⟩. This matches the payload.
- A constant h gives a translation-invariant Ξ_h, so the response vanishes.

**(iii) Midpoint expansion, re-derived by hand to O(b²).**
- At order b: 2hψ′ + h′ψ. At order b²: −h′ψ′ − ½h″ψ. Both agree with 2𝒟_{h̄b}, h̄ = h − (b/2)h′ + ….
- [2𝒟,1_R] = −∫2h̄b_n φ̄ψ dσ, and 2h̄b_n = cos(q·z)(ζ·n) + O(|b|²) because ∂ω ∥ n on ∂R and q·b = 0. This matches 209 (iv)'s leading term.
- The flow part lies in B's class: an x²-independent metric plus weight change. B gives dT_n/dε = tr𝕀·m₀δA_G/4πs + O(1). I verified this in the B text at L3780-3790 and the remainder paragraph.
- The entropy coefficient: ½·(1/12)·2·Λ²/4π = Λ²/48π, which agrees with 210's displayed formula.

**(iv) Frozen cone, re-derived.**
- For affine h: [Δ,M_h] = −2∂h·∂, so [Δ,Ξ_h] = −2(∂h·∂)(S_b − S_{−b}) and [Δ,2𝒟] = −4(∂h·∂)(b·∂).
- Tr(∂_jS_c e^{−sL}) = ∂_{c_j}[g_∥𝒯_n].
- Normal part: 2s[∂F(b) − ∂F(−b)] = e^{−β∥²/4}Υ′/(π√s).
- Tangential part: −2(b∥·∂h)g_∥Υ(β) minus Resp_X = −2(b∥·∂h)Υ(0)/4πs. This gives the payload's displayed remainder.
- Υ_n″(0) = 0 for every n. I derived it from B's integrated identity ∫D_μν d²u = 0 (L3772): ∫∂₁²k = −∫D_nn plus a total y_n-derivative, which vanishes on each line x² ≠ 0. This is consistent with the flow part for h = y_n, where δA_G = 0 because the linear map fixes ∂R pointwise.

**Entropy closed forms, re-derived by hand.**
- u′ = β³e^{−β²/4}/48.
- With a = |b|²/4b_n², ∫₀^Bβ³e^{−aβ²} = Φ(aB²)/2a², which gives δS_N = −b_n³Φ/(6π|b|⁴).
- δS_T: I recomputed the x = 1/s integral and it matches.
- Small V: Φ = V²/2 − V³/3, giving −(Λ⁴/192π)(b_n³∂_nh − |b∥|²b∥·∂h).
- Φ ≤ min(1, V²/2), since Φ′ = Ve^{−V}.
- BW limit: b_n∫τk_BW = −b_n³/6π|b|⁴, which agrees in sign as well.
- Antisymmetry from 210 (ii) gives ∫(1−2τ)k = (b_n²/3π|b|⁴)Φ ≤ b_n²Λ⁴/96π.

**Rényi mapping, re-derived.**
- ½∫ds/s of the normal remainder = ΔΥ_n(b_nΛ)/(πb_n), so ∫(1−2τ)k_n = −2ΔΥ_n/(πb_n²) ≈ −(2C_n/π)Λ²(b_nΛ)^{2/n}.
- The K_n moment is ~Λ³(b_nΛ)^{2/n−1}, which is unbounded relative to Λ³ for n>2.
- The pointwise bound fails whenever the moment bound fails, because |∫(1−2τ)K| ≤ sup|K|. So the logical direction of "H_S′ fails" is correct.

**ω-rates, re-derived.** ∂_nh ~ |ζ|/(|b|ℓ_ω). This gives relative (|b|Λ)²ℓ/ℓ_ω for the entropy and (|b|Λ)^{2/n}ℓ/ℓ_ω for Rényi, both upper-order estimates.

**Numerical identity, independent check.**
- I did not prove or refute the identity analytically.
- My own code (scratchpad `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk297\gk_check.py`) uses a different formulation: polar grid about the vertex, a 400-node u-integral of sinh²u e^{−z cosh u}/(cosh u + cos ψ), and the factor −1/4π on the upper half-plane.
- Sympy confirms ∂_nB_n|₁ = 2π∂_u[sinh u/(cosh u + cos ψ)] (2e-15).
- The Carslaw formula agrees with the Bessel series at n=1.7 (2e-15).
- u(β) matches the closed form at β = 0.9, 1.37, 3.3, 5.2 to 6e-10, 2e-10, 4e-12 and 3e-14.
- It remains a quadrature identity. The proposal tiers it honestly ("not proved"); the proposal admits the closed form was guessed from the BW requirement and only then confirmed.

**Rényi exponents, off-default runs.** I used `tau` with L=10 and levels=15:
- n=3: local exponents 2.672 and 2.696 (expected 2.667), Υ(0) = m₀ to 2e-8;
- n=2.5 (my value): 2.792 and 2.809 (expected 2.800);
- both coefficients positive.

**Reproduction pack.**
- `verify_297.py` gives 57 PASS and "SUMMARY: 0 FAIL", byte-identical to verify_297.out. The teeth are A1 sign, A2 unshifted h, B1 three alternatives rejected, C5 non-even exponent and D3 sign.
- All script and output SHA-1s match the table.

**Lattice audit.**
- The diff of r0buggy against lattice297.py shows the cut-link hopping was +sign (flat and twisted sectors swapped). The fix uses −sign, so the flat sector gets −1. Two diagnostics were also added: the relative-trace printout, and a window that keeps F = y on crossing pairs.
- The fixed run gives a relative trace of −0.100 to −0.117, extrapolating to −1/8. The audit trail is honest and complete.

**Mechanics.**
- `payload_kit.py selftest`: SELFTEST PASS (23 controls).
- `make_payload_r1.py` output is byte-identical to the recorded .out.
- Independent splice: the anchor occurs exactly once (the short form 9 times). POST = `25fe050ec6766262c0a9c96db92c21f799de4802` / 1689617, equal to the spliced file.
- The payload is CRLF only, with no BOM, all ASCII, ends in CRLF CRLF, and equals the md block.
- The anchor is preceded directly by the 210 closer.
- My own certificate run: rc [0,0,0,0], 0 undefined, **676 pp, Overfull 0 (>2pt: 0)**, probe 1, git diff --check clean, control fired, CERT PASS.

**Citations.** None new.

**Not verified:** an analytic proof of the n→1 identity, and Rényi exponents for n outside {1.5, 2, 2.5, 3, 4}.

## Findings
1. **Major. Location: payload L270, "for the replica index \(n>1\)".**
   - Finding: the exponent 2+2/n, and hence the rate (|b|Λ)^{2/n}, is computed only for n=2,3,4. The general-n form is vertex power counting, which is a conjecture in the proposal's own table (claim 8).
   - Required action: restrict the statement to n=2,3,4 (correction R5).
2. **Major. Location: payload L270, against 210 (iv), whose last sentence reads "ω then enters at first order in |b| … and not at the relative order |b|² found there under slow variation."**
   - Finding: for the entropy, the new paragraph derives relative order (|b|Λ)². A reader now sees two adjacent paragraphs that appear to disagree.
   - On PRIOR-CLAIM-ERROR: 210's sentence is a consequence of an upper-bound assumption, and the new moment satisfies that bound without saturating it. So 210 is not false as a conditional, only not sharp. No PRIOR-CLAIM-ERROR and no M3.
   - On Rényi: 210 makes no Rényi conclusion. "dimension allows K_n … Λ³" asserts nothing for n≥3, and 210 nowhere calls H_S′ plausible or claims it for all n.
   - Required action: add the one reconciling clause in R5.
3. **Minor. Location: payload L239, "since \(\Upsilon_n''(0)=0\) below".**
   - Finding: the passage below supports this only for n=2,3,4 and n→1. The general-n justification is B's ∫D_μν = 0.
   - Required action: R4.
4. **Minor. Location: payload L246.** "∂_nΥ_n|_{n=1}" uses n both for the normal (∂_nh, b_n) and for the replica index. Required action: R1 and R2.
5. **Minor. Location: payload L248.** "for β between 0.05 and 6" reads like the whole interval; the check covered 13 points. Required action: R3.
6. **No finding on the remaining points.** Emergence is unaffected. The header tier "(derivation within the class; not closure)" and the single closer "and close nothing in Problem~A." are correct. Both labels exist, and there is no process language.

## Scope of what is established
- **Exact:**
  - (i), the gauge lemma, at first order and for every n and s;
  - (ii), the shift representation;
  - (iii), the expansion Ξ_h = 2𝒟_{h̄b} + O(|b|³), the identity [2𝒟,1_R] = 1_{R_ε} form + O(|b|²), and the frozen-cone reduction formulas for affine h;
  - Υ_n″(0) = 0 for all n (from B's ∫D_μν = 0).
- **Conditional:**
  - the flow-part Λ² term equals the R_ε term, under B's first-order and remainder hypotheses (Mazzeo–Vertman, B's proper-time limits);
  - the 210 (iv) conclusion without H_S′, at frozen-cone first order in ∇h, with a sharp limit, away from tangency, with b_J≠0, q₁=0 and the 210 (i) P̂_ε ↔ P_ω input.
- **Numerical:**
  - d_nΥ_n|₁ = −(1/6)(1+β²/4)e^{−β²/4}, confirmed by quadrature that I re-checked with independent code; not proved;
  - the Rényi exponents 2+2/n for n=2,3,4 (and 1.5, 2.5).
- **Consequences:**
  - H_S′'s moment bound holds for the entropy and n=2 and fails for n=3,4 as |b|Λ→0;
  - the formal BW first moment is recovered as |b|Λ→∞ for every transverse b, given the identity.
- **Labels:** PROGRAMME-CONDITIONAL sub-lemma. Problem A stays OPEN; no label changes.
- **Open avenues, ranked:**
  1. An analytic proof of the n→1 identity. The proposal's lead is u = −(2π/3)(2+s∂_s)K₁; an alternative is the n-derivative of the cone Laplacian in rescaled angle.
  2. Bounding the remainder beyond first order in ∇h and the frozen cone, uniformly in β ≤ |b|Λ (Mazzeo–Vertman front face).
  3. The tangency set H_T through the shift representation, where h ~ 1/⟨b·∂ω⟩.
  4. The P̂_ε ↔ P_ω link via an orthogonal transport with prescribed off-diagonal generator.
  5. b₂≠0, which is gated on the slice.

## Recommended disposition
Revise and resubmit as r2 with corrections R1 to R5 only. Then regenerate the payload, recompute PRE/INS/POST and rerun the certificate (676 pp and 0 Overfull >2pt expected). No other changes are needed. The next gatekeeper item (212) carries the mandatory 3(a) full scan.

## Corrected snippet
No new physics; the only extra input is B's integrated ∫D_μν = 0, cited in R4.

**R1.** Replace
`At \(z\in\partial R\) write \(b_n=b\cdot n\) and \(b_\parallel=b-b_nn\).`
with
`At \(z\in\partial R\), with \(n\) the outward normal, write \(b_n=b\cdot n\), \(b_\parallel=b-b_nn\) and \(\partial_nh=n\cdot\partial h\); as a subscript of \(C_n\), \(\Upsilon_n\), \(k_n\) and \(K_n\), \(n\) is the replica index.`

**R2.** Replace
`  \partial_n\Upsilon_n(\beta)\big|_{n=1}=-\frac16\Bigl(1+\frac{\beta^2}4\Bigr)e^{-\beta^2/4}`
with
`  \frac{\mathrm d}{\mathrm dn}\Upsilon_n(\beta)\Big|_{n=1}=-\frac16\Bigl(1+\frac{\beta^2}4\Bigr)e^{-\beta^2/4}`

**R3.** Replace
`to within \(10^{-12}\) by quadrature for \(\beta\) between \(0.05\) and \(6\),`
with
`to within \(10^{-12}\) by quadrature at thirteen values of \(\beta\) between \(0.05\) and \(6\),`

**R4.** Replace
`and since \(\Upsilon_n''(0)=0\) below,`
with
`and since \(\Upsilon_n''(0)=0\) by the vanishing of the integrated normal components of \(D\) in the paragraph on the relative heat trace for data perturbed at first order,`

**R5.** Replace
`\((\lvert b\rvert\Lambda)^{2/n}\ell/\ell_\omega\) for the replica index \(n>1\), without the assumption on the kernel made there.`
with
`\((\lvert b\rvert\Lambda)^{2/n}\ell/\ell_\omega\) for the replica indices \(n=2,3,4\) computed above, without the assumption on the kernel made there; for the entropy this is one power of \(\lvert b\rvert\Lambda\) below the order \(\lvert b\rvert\Lambda\,\ell/\ell_\omega\) obtained there under that assumption, since the moment above is smaller than its bound by \(\lvert b\rvert\Lambda\).`

The verdict is not ACCEPT, so there are no integrator instructions yet. Ledger wording for r2, once accepted: "211 (A, chain 4): frozen-cone first-order replacement of H_S′ in 210 (iv); gauge lemma, shift form, flow part = B's δA_G term; entropy ω-rate (|b|Λ)²ℓ/ℓ_ω; H_S′ moment bound fails for n=3,4; n→1 closed form numerical, not proved. PROGRAMME-CONDITIONAL sub-lemma; A OPEN; no label change."

Key files:
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\297-a-hs-prime-frozen-cone\proposal-r1.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\297-a-hs-prime-frozen-cone\payload_src_appH_r1.tex`
- `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex` (L2731-2783, item 210)
- `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk297\gk_check.py`
- `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk297\ren.py`
