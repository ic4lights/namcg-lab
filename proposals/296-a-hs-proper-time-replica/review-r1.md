VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/2

## Verdict
The exact reduction (i) and the antisymmetry lemma (ii) are correct, and I re-derived both. The formal value (iii) checks by hand, is honestly tiered and names its regulators. The Λ³ dimension count (iv) is correctly hedged ("allows"). Two wording gaps must be closed before integration. First, (i) silently fixes how regularised replica data are defined along P̂_ε, and how they are linked to P_ω. Second, (iv) gives ω entering at first order in |b|, while item (vi) of the 209 paragraph gives relative order |b|², and the payload does not reconcile the two.

## Source reading
- **Mode:** digest plus targeted reads; no full scan.
- **Digest:** `make_digest.py --check` printed DIGEST CURRENT. I re-pinned appH myself: 68740cdb593d055063229cec06e52f3684db9b3a, 1670064 B. This matches the PRE.
- **Read in full:**
  - Problem A ledger label (appH L13–20);
  - the 207 paragraph (L2599–2653) and the 209 paragraph (L2655–2729);
  - the Problem A Missing-step anchor (L2731ff);
  - B's "Locality of the L_UV² term" (L3369–3473), which holds the cover definition, the frozen cone and the proper-time limits;
  - "Jordan cut" (L3475–3576), which holds the slice, the P-invariance of the data at the constant block and the pure-vacuum statement;
  - "relative heat trace … closed entangling surface" (L3578–3668);
  - ch17 L676–720 and `sec:ch17-done`.
- **Why no full scan:** 3(a) is due at 212, and the payload is one conditional paragraph that changes no definition, assumption, scope or status passage.
- No unreadable files.

## Claim under review
- **Claims:**
  - (i) Every off-diagonal real symmetric cut change T is the derivative of O_ε1_RO_εᵀ with O_ε = e^{ε[T,1_R]}. The cut change is therefore an operator change −∂₂²+OᵀΔ_ΠO at the fixed Jordan cut. Setting: tuple (J₁,J₃,J₄), q₁=0, b₂=0.
  - (ii) For a half-space, k_n(τ) = −k_n(1−τ) for every n, every transverse b and every |b|Λ.
  - (iii) The formal BW/first-law kernel.
  - (iv) H_S does not by itself exclude a Λ³ half-space kernel. The paragraph adds an assumption H_S′ on the 1_R(J) kernel, under which the Λ² cut term is that of 1_{R_ε}(J).
- **Target:** edge A.O1-a, toward the Problem A item of `sec:ch17-done`.
- **Problem A label (verbatim):** "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." Unchanged.

## Checks performed

**(i), re-derived by hand.**
- Write P = 1_R and T for a real symmetric operator with PTP = 0 = (1−P)T(1−P). Then Ξ = TP−PT is antisymmetric, [Ξ,P] = TP−2PTP+PT = T, and P̂_ε is a projection.
- O is real orthogonal, so OᵀF(Δ)O = F(OᵀΔO). The pulled-back covariances ½⟨f,(OᵀΔO)^{∓1/2}g⟩ and the commutator i⟨f,g⟩ follow.
- This is exact for restricted quasi-free states.
- The cover representation needs locality only in x². The operator −∂₂²+OᵀΔ_ΠO acts within each upper or lower half-copy. The closed form on the glued half-copies is well defined, so the Friedrichs construction goes through.

**(ii), re-derived by hand.**
- Π_pT_wΠ_p f(y) = w(−y)f(y−b) + w(−y−b)f(y+b), so Π_pT_wΠ_p = T_{w∘ι} with ι(y) = −y−b.
- The image of the pair (z−τv, z+(1−τ)v) has in-point −z−(1−τ)v and the same v, so ι maps (z,τ) to (−z,1−τ). The layer measure |b·n|dσdτ is preserved.
- Π_pΞ_wΠ_p = [T_{w∘ι},1−P] = −Ξ_{w∘ι}, with Ξ still defined relative to R.
- Sheet relabelling: for each lower copy, L_k → L_{k+1} turns the cyclic gluing across R into a cyclic gluing across Π∖R. A k → −k relabelling fixes the orientation. This holds for any operator that is the same on every half-copy.
- The point reflection at fixed x² is an isometry only if G_{2i} = 0. That holds at the constant block, because the coefficient data are P-invariant (L3510–3511). The connection fibre is glued without rotation and the limits are constant, so every sector's proper-time heat trace is invariant.
- Hence ∫wk = −∫w(−z,1−τ)k(τ), so k(τ) = −k(1−τ). This holds within B's cover scheme with constant limits, given differentiability, for every Λ.

**(iii), by hand.**
- 1+1: ⟨ππ⟩ = ⟨∂φ∂′φ⟩ = −1/(2πb²) and ∂_yΓ(−b) = 1/(2πb). The inner-edge jump has weight |u| = b and the bulk term gives −2∫τw. Total ∫w(1−2τ) ✓.
- 3+1: ⟨ππ⟩ = −∇²(1/4π²r²) = −1/(2π²r⁴) and ∇Γ(−b) = b/(2π²|b|⁴). Total (b·n)²/(π|b|⁴)∫w(1−2τ) ✓.
- Moment ∫(1−2τ)(½−τ) = 1/6, which gives −1/(12π) ✓.

**(iv).**
- The sizes check out: Λ³|ζ| vs Λ²|ζ|/ℓ, the Taylor remainder Λ⁵|b|², and |b|Λ³|ζ|/ℓ_ω giving relative |b|Λℓ/ℓ_ω.
- The area-term sign checks: δn = −(ζ·n)cos and δA = ∫H δn, with H = tr K.

**Reproduction pack.**
- `verify_296.py`: ALL CHECKS PASS (40). Output byte-identical to `verify_296.out`.
- `--offdef`: ALL CHECKS PASS (38). Output byte-identical.
- I inspected the script. The S2 jump terms and the sign of Ξ match my derivation. The teeth are real: thermal relative 1.00, mass profile 1.5e-2, q·b≠0.

**My own off-default checks** (`C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk296.py`):
- **Genuine 2+1 lattice with oblique b** = (3,1), (2,3), (4,−2): k(pair) + k(ι pair) = 0 to about 1e-7 relative. The only flagged "rel 2.2" is a pair with k ≈ 1e-9.
- **Random-mass state:** purity alone holds exactly (dS_R = dS_{R^c}), and the reflection tooth fires (2.4e-2).
- **Thermal state:** the purity tooth fires (0.985).
- **1+1 with N=400, b=12:** antisymmetry 5.4e-7, BW deviation 1e-4. A nonuniform τ-even weight gives −1.4e-8 against a scale of 3.1.

**Mechanics.**
- `payload_kit.py selftest`: SELFTEST PASS (23 controls).
- `make_payload_r1.py`: output byte-identical, all CTRL-FIRED.
- Independent POST from PRE with the full anchor (count 1): 0d660cfcd559e9ca4399a235eea2f12829ba5e4a / 1679082. Equals the spliced file. INS 33975a7d…, 9018 B, CRLF-only, ASCII, no BOM, ends in CRLF CRLF.
- Cert re-run: rc=[0,0,0,0], 0 undefined or multiply-defined, Overfull 0 (>2pt: 0), 674 pages, probe 1, diff-check control FIRED, CERT PASS.

**Labels and citations.**
- `sec:status-B`, `eq:LUV-def` and `ass:emergent-op` exist, and the cert shows 0 undefined.
- `BisognanoWichmann1976` is already in bib (L267) and already cited in appH. It is cited only for the standard half-space modular Hamiltonian; no new bib entry.

**Not verified:** whether the true proper-time kernel at |b|Λ≪1 satisfies H_S′. It is an assumption.

## Findings

1. **Severity: major. Location: payload (i), last sentence.**
   - **Finding:** The identity proved is one of restricted states. B's regularised replica data are proper-time heat traces of an operator on the cover, not functions of the restricted state alone. Taking the regularised data along P̂_ε to be the cover integrals of −∂₂²+OᵀΔO with the same limits is therefore a prescription.
   - The payload also never states the link from P_ω to P̂_ε: equal first-order data because the derivative T is the same. That link is the linear-functional input of 209 (vi). The proposal's C1 admits it; the payload does not.
   - **Required action:** apply Fix A below.

2. **Severity: major. Location: payload (iv), last sentence.**
   - **Finding:** The 209 paragraph says ω enters "only at relative order |b|²" under slow variation. The new paragraph says ω enters at relative order |b|Λ·ℓ/ℓ_ω, which is first order in |b|. Read side by side, the two adjacent paragraphs appear to contradict each other.
   - The difference is real but consistent. H_S′ does not require slow variation and allows an O(Λ³) antisymmetric half-space kernel, which the formal value shows is generic. Slow variation excludes such a kernel.
   - **Required action:** apply Fix B, which says this explicitly.
   - **On M3 / PRIOR-CLAIM-ERROR:** I judge neither applies. Item (vi) is an explicit conditional "at first order in ε and leading order in |b|". In that reading, the dominant Λ³ τ-even term would be a volume-type term in the geometric derivative, which B's derived expansion (no s^{-3/2} term) does not have. The payload shows only that slow variation does not *by itself* control the size ordering at finite |b|Λ. That is an insufficiency of the hypothesis, not a false merged claim. The payload supplements 209 and does not edit it, which is the correct minimal form.

3. **Severity: minor. Location: (iv) display.** "Mean curvature" leaves a factor-2 ambiguity in the −1/(48π) coefficient. Fix C fixes H as the trace of the second fundamental form, which is the convention that makes δA = ∫Hδn true.

4. **Severity: minor. Location: (i).** "Δ_Π the Laplacian" must be the nonnegative one for −∂₂²+OᵀΔ_ΠO to be the Euclidean operator. This is consistent with B's Δ_n at L3584, but should be said (Fix D).

5. **Severity: minor (no payload change). Location: proposal Result §4.** "H_S as stated in (vi) is insufficient" overstates what is shown. Ledger wording should use "does not by itself exclude", as the payload does.

Items checked and found clean:
- The q₁=0 / b₂=0 restriction is stated in the payload's first sentence (b_J≠0 is then automatic; harmless).
- (iii) is tiered as formal, with the harmonic-chain and normal-lattice/transverse-continuum regulators named, and the |b|Λ≫1 gap is stated in the closer.
- H_S′ is introduced with "Assume" and is listed as not derived.
- Emergence: G is the auxiliary Gaussian metric, as in B; no fundamental metric is introduced.
- The scoped closer matches the 207/209 pattern; no status token.
- No process language.

## Scope of what is established

**Proved (exact):**
- (i) as an identity of restricted quasi-free states at the constant block, slice tuple, q₁=0.
- (ii) the antisymmetry k_n(τ) = −k_n(1−τ) for the tangent half-space. This holds in B's cover scheme with constant proper-time limits (the cover-integral prescription of Fix A), for every integer n, every transverse b and every |b|Λ, given differentiability. Both purity and the reflection are necessary; the teeth confirm it.

**Formal:** (iii) the kernel (b·n)²(1−2τ)/(π|b|⁴) and the ω-dependent flat-∂R response. These are unregularised; they are not B's scheme and not in the |b|Λ≪1 regime.

**Conditional (PROGRAMME-CONDITIONAL):** (iv), under:
- H_S′;
- differentiability;
- nontangent support (H_T untreated);
- B's hypotheses;
- `ass:emergent-op` for the diamond reading.

Nothing is DERIVED for A.O1-a. Problem A remains OPEN; no label change.

**Bounded obstruction and its class.** A generic straddling kernel with no symmetry, merely smooth on the scale |b|, can produce Λ³ terms that would dominate the area variation. The lemma removes the τ-even half-space part exactly.

**Open avenues, ranked:**
1. **Derive H_S′ in B's proper-time scheme.** Use a frozen-cone parametrix with an insertion linear in K and in δL = [Δ_Π,Ξ], the same machinery as C₁ = 0 at L3608–3618. This is derivation-grade and most promising.
2. **The frozen-cone kernel f(τ,|b|Λ) at n→1.** Its odd moment fixes the |b|Λℓ/ℓ_ω rate. The log-rate conjecture stays out of the text.
3. **b₂≠0.** (i) transfers verbatim; (ii) needs a reflection that is a symmetry of the slice data.
4. **H_T at tangency points**, where the lemma does not apply.
5. **The |b|Λ≳1 regime**, lowest priority: it is a regime the conclusion does not use.

## Recommended disposition
Revise. Apply Fixes A–D (wording only), regenerate the payload, re-run the kit guards and cert, and return for an r2 check of the new hashes.

## Corrected snippet
No new physics is needed. Fix A records an existing prescription and the existing input of 209 (vi); no new assumption is added.

**Fix A.** Replace:
```
That operator acts at fixed \(x^2\), so within each sheet of the cover, and the change of the cut is a change of the operator at the fixed Jordan cut \(1_R(J)\), inside the cover construction of Section~\ref{sec:status-B}.
```
with:
```
That operator acts at fixed \(x^2\), so within each sheet of the cover, and the change of the cut is a change of the operator at the fixed Jordan cut \(1_R(J)\), inside the cover construction of Section~\ref{sec:status-B}.
This is an identity of restricted states; the regularised replica data along \(\hat P_\epsilon\) are taken to be the cover integrals of this operator with the same proper-time limits, and under the input of item~(vi) of the preceding paragraph, that the first-order change with the cut is the pairing of its derivative with a kernel, they change at first order as those of \(P_\omega\) when \(T=\dot P_\omega\).
```

**Fix B.** Replace:
```
The slow-variation input of item (vi) is thereby replaced by this assumption on the kernel of the Jordan cut alone, which does not involve \(\omega\).
```
with:
```
This assumption on the kernel of the Jordan cut alone, which does not involve \(\omega\), takes the place of the slow-variation input of item~(vi) of the preceding paragraph; it does not require the half-space kernel to vary slowly on the scale \(\lvert b\rvert\), and \(\omega\) then enters at first order in \(\lvert b\rvert\), through the odd part of that kernel, and not at the relative order \(\lvert b\rvert^2\) found there under slow variation.
```

**Fix C.** Replace `with \(H\) the mean curvature of \(\partial R\) for the outward normal,` with:
```
with \(H\) the trace of the second fundamental form of \(\partial R\) in \(\Pi\) for the outward normal,
```

**Fix D.** Replace `with \(\Delta_\Pi\) the Laplacian of \(\Pi\).` with:
```
with \(\Delta_\Pi\) the nonnegative Laplacian of \(\Pi\).
```

**After r2 acceptance (for the integrator).**
- Splice at the same full anchor (`\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:`, PRE L2731) with canonical `replace(anchor, payload+anchor, 1)`.
- Verify the r2 PRE/INS/POST hashes, then run `scripts/build_check.py`.

**Ledger wording (proposed):**
> 210 (296): Problem A, chain 4, edge A.O1-a. Exact first-order reduction of a cut change to an operator change at the fixed Jordan cut (q1=0). Exact tangent-half-space antisymmetry lemma k_n(tau)=-k_n(1-tau), from purity and the point reflection, in B's cover scheme. Formal BW kernel, tiered formal. The slow-variation input of 209 (vi) does not by itself exclude Lambda^3 half-space terms; it is replaced by the assumption H_S' on the 1_R(J) kernel. Under H_S' the Lambda^2 cut term is that of 1_{R_eps}(J), and omega enters at relative order |b|Lambda*ell/ell_omega. PROGRAMME-CONDITIONAL; H_S' not derived; A OPEN, no label change.
