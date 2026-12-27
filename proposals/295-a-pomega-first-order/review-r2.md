VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
I'm accepting this round. The proposal takes option (b): it extends (i)–(iv) to the slice tuple (J₁,J₃,J₄) under b_J ≠ 0. I re-derived that extension and it is correct. The new item (v) for b_J = 0 is correct as an exact statement about the first-order operator, and I confirmed it independently with a non-radial ω. S1–S4 are applied in context, and the verify pack is fixed and has teeth. The splice, POST and cert reproduce exactly, and nothing in the payload overclaims.

## Source reading
- **Mode:** digest + targeted reads. `make_digest.py --check` printed DIGEST CURRENT. `chapters/` is clean. The appH file was re-hashed and matches the pin: c851444e9f6998acf16374447aeef9613ace8b32 / 1656708.
- **No full scan.** The payload inserts one conditional paragraph and changes no definition, assumption, scope or status passage, so 3(c) does not apply. The 3(a) cadence scan is due at 212.
- **Read in full:**
  - review-r1 and proposal-r2;
  - `diff_r1_r2.txt`;
  - `verify_295_r2.py`, L320–774: `form`, `T56`, `T6ctrl`, `T8`, `Cut3`, `kappa3`, `fibre3`;
  - the Problem A ledger label (appH L13–20);
  - the Jordan-cut slice passage (appH L3420–3440: slice x² = 0, ad₁ = iθ₁∂₂, `1_D(J_1,J_3,J_4)`);
  - the anchor context at appH L2655.
- **Grepped:** the label sites `sec:status-A` (L13), `sec:status-B` (L2685), `eq:LUV-def` (ch03 L119) and `ass:emergent-op` (ch08 L288).
- **Not re-read:** the passages from r1's source reading. Only (vi)'s wording depends on them, and I checked that wording against r1's verified reading.
- No unreadable files.

## Claim under review
- **The claim.** At the constant block, at first order in ε, for one real Fourier mode with q ≠ 0, for either the four J_μ or B's slice tuple:
  - **b_J ≠ 0.** The derivative exists on almost every line and not in operator norm. The gauge condition is ζ_J ∥ b_J: for four coordinates this is F = 0, and for three it is weaker. In the Poisson expansion, ω enters at relative order |b|².
  - **b_J = 0, new item (v).** κ ≡ 0 on lines. The projection of M_ω + εB has an exact weak first-order formula, it depends on R alone and it comes from a shell.
  - **Replica data.** They are exactly ω-independent at the constant block. At first order there is a conditional statement, for b_J ≠ 0 only.
- **Original target:** Problem A. Route (a) derives `ass:dictionary`; route (b) re-derives the other critical-path chains without it, which includes the nonconstant-background algebra sub-problem.
- **Ledger, verbatim:** `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.`

## Checks performed
**Re-derivations (direct)**

- **F1(b), the operator.**
  - The Jordan map is linear, so J^X_μ = M_{x^μ} + εJ_{(θ₀A)^μ} for μ ∈ 𝒥.
  - Embed k ∈ ℝ^m as k̃ ∈ ℝ⁴ with support on 𝒥. In the Duhamel/plane-wave computation the Moyal shift is ½θ₀q in all four coordinates, so φ is shifted by the full b. The phase in the ω-argument enters through k̃·b = k·b_J, so the averages are over [y_J, y_J ± b_J].
  - D_ω[M_{(θ₀A)_J}] is the multiplication by (θ₀A)_J·∂ω and cancels the −(ζ_J·∂ω) term.
  - I₋(y) = I₊(y−b), because (y−b)_J = y_J − b_J and cos(q·(y−b)) = cos(q·y).
  - Confirmed.
- **Lines.** The diagonal is ω(y_{0J} + jb_J), which tends to 0 if and only if b_J ≠ 0. The lines that meet {ω = ½} form {ω(y_J) = ½} + ℤb, which is null in ℝ⁴ when the level set is null in ℝ^m. Confirmed.
- **Gauge condition ζ_J ∥ b_J.**
  - The ratio is λ, so κ = −(λ/2)s cos(q·y).
  - P_ω uses only the tuple components. At first order these coincide with those of ζ' = λb = θ₀(λq/2), which is pure gauge with F' = 0.
  - With four coordinates, ζ_J = ζ, so the condition is F = 0.
  - With three, take δa ∥ θ₀⁻¹e₂. This leaves ζ_J unchanged. Because b_J ≠ 0, θ₀q is not parallel to e₂, so δa is not parallel to q, and therefore F ≠ 0.
  - So the corrected condition is strictly weaker than F = 0 for the slice tuple. Confirmed.
- **The r1 sentence is gone.** "If ζ is not parallel to b, so that F≠0, κ depends on ω" is absent from the payload (grep). The diff replaces it with "depends in general on ω beyond R".
- **(iv) for the tuple.** In ℝ⁴, R is the cylinder {y_J ∈ R}, and its normal has no x² component. So b·n = b_J·n and ζ·n = ζ_J·n. The layer width is |b_J·n|. Confirmed. The supports-away-from-tangency hypothesis is retained.
- **(v), b_J = 0.**
  - q·b = 0 gives q₂ = 0, so cos(q·y) depends on y_J alone.
  - I₊ = ½g(y_J) with g = ζ_J·∂ω, and c(y−b) = c(y). Hence Bφ = g·½cos(q·y)(φ(y+b) + φ(y−b)) = M_g J_{cos(q·y)} φ.
  - S_{±b} commutes with every function of y_J, so M_ω, M_{g cos} and C = ½(S_b + S_{−b}) commute pairwise.
  - Fourier transform in y₂ turns C into cos(Pβ). Then P_ε = 1{ω + εg cos(q·y)cos(Pβ) > ½}, exactly for the first-order operator.
  - Coarea at a regular value gives ∫_{ω=½} h/|∂ω| φ̂̄ψ̂. With n = −∂ω/|∂ω| outward, g/|∂ω| = −ζ_J·n.
  - Plancherel turns cos(Pβ) back into ½(ψ(y+b) + ψ(y−b)). This gives the payload formula, sign included.
  - Cψ = ψ + O(β²), so the formula agrees with the (iv) leading term up to O(|b|²).
  - The norm limit ‖(P_ε − P₀)φ‖²/ε = ∫|h|/|∂ω||φ̂|² over ∂R is nonzero in general.
  - On each line the diagonal and coupling are constant, so the projection is locally constant in ε and κ = 0.
  - The shell has spatial width O(ε) even where ∂ω vanishes on ∂R, because the coefficient of B is ζ_J·∂ω.
  - Confirmed.
- **(vi) scoping.**
  - The first-order hypothesis sentence is restricted to "For b_J≠0 and ζ_J not parallel to b_J".
  - The closer lists "the entropy … for b_J=0" as not computed.
  - S2 makes the decomposition sentence conditional.
  - Confirmed.

**Scripts**

- **Hashes.** All ten pack hashes match: verify_295_r2.py 2c392b9b…, .out 75499601…, make_payload_r2.py 844a7717…, payload CRLF 824aff11…, spliced 68740cdb…, diff 47456ce4…, cert-r2.log 3ed819f2…. The r1 files are unchanged.
- **`verify_295_r2.py` at defaults.** rc 0, the output is byte-identical to `verify_295_r2.out`, and the last line is ALL CHECKS PASS (63). This run includes the GK1 and GK3 sets.
  - **GK1:** 238 lines meet R, 162 miss it, 0 dropped. F − F₀ slopes 1.99 ×3. T5a/T5b slopes 1.97 and 1.97, with coefficients −2.50e-3 and 1.16e-2. These are my r1 numbers.
  - **GK3:** 346/54 lines, 0 dropped. Slopes 1.98 ×3, 1.97 and 2.00. Tooth 0.95.
- **`form()` (F5).**
  - The roots are the exact quadratic line–ellipse roots.
  - Both layers have the correct intervals: s = +1 on (max(t_in, t_out−β), t_out), s = −1 on (t_in−β, min(t_in, t_out−β)). Both are exact for convex R.
  - The node-wise sign check backs the dropped-line count.
  - T6ctrl fires on a corrupted root. It exercises the guard condition on its own, not by injection into `form()`, which is adequate.
- **Teeth.** Each T8 tooth tests a falsifiable alternative:
  - T8a: shift-by-b_J, 3.7e-3 and 5.5e-3 of |rhs|, against a quadrature error below 1e-16;
  - T8b: a genuine finite-difference vs κ_J comparison;
  - T8c: the r1 criterion is refuted, and the ζ_J ∦ b_J case is ω-dependent, 1.4e-2;
  - T8d: an independent finite-ε Newton boundary solve against the coarea formula, with error ratio 2.00, and the factor-C tooth 1.1e-2 against 5e-5.

  Two T8d checks are weak: "κ = 0 misses" only tests ex ≠ 0, and the O(|b|²) slope check is analytic. Neither is load-bearing.
- **My off-default runs** (scratch: `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk295r2\offdef.py`, `tang.py`, `tang2.py`).
  - **m = 3, b_J ≠ 0.** θ₁ = 1.9, θ₂ = 0.4, ellipsoid (2.2, 3.1, 1.6), kap 0.3, q = (−0.4, 0.15, 0.3, −0.5), b₂ = 0.38. Fibre finite difference vs κ_J: 5.7e-8, 7.3e-8 and 7.6e-8 over 45–48 fibres for the aniso, quartic and gauss profiles. Gauge case ζ_J = −0.7·b_J with ζ₂ shifted by 1.4, |F| = 0.63: κ is ω-independent to 3.2e-10.
  - **m = 3, b_J = 0, non-radial ω.** Ellipsoid R, θ₁ = 1.5, q₁ = −0.9, β = 0.675, ζ = (−0.3, 1.1, 0.8, −0.45), aniso kap 0.8. Exact value 0.412068. Finite-ε values (gauss / quartic / aniso) at ε = 4e-4, 2e-4, 1e-4 have errors 1.0e-4 → 5.1e-5 → 2.5e-5, linear in ε, the same for all three ω. Dropping C gives 0.4618, which is 12% off. This independently confirms (v), including R-alone for an ω that T8d does not cover.
  - **m = 2, GK4.** Ellipse 2.8×1.7, b̂ angle −0.7, kap 0.3, bump at 0.4, w 0.3. It FAILS: the slope is 0.42.
    - Diagnosis: the bump overlaps a tangency point at about 2 effective widths, so this geometry is outside the claim class.
    - Bumps at −0.472, −0.2 and 0.1, with b·n = 1.00, 0.93 and 0.65, give slopes 1.99, 1.99 and 2.00. At 0.4 with w = 0.15 the slope is 1.91.
    - The residual offset at 0.4/0.3 halves when the number of lines goes from 400 to 2000 (−2.77e-3 → −1.41e-3), so it is mainly a failure to resolve the tangency region.
    - This tells us nothing about H_T either way. It does not contradict the payload.
- **Mechanics.**
  - `payload_kit.py selftest`: SELFTEST PASS, 23 controls.
  - `make_payload_r2.py`: rc 0, output identical to `.out`, and the regenerated files have the same hashes.
  - **Independent POST:** the full anchor `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:` occurs once (the short form 9 times), at PRE line 2655. A canonical `replace(anchor, payload+anchor, 1)` gives **68740cdb593d055063229cec06e52f3684db9b3a / 1670064**, which matches.
  - **Payload:** 76 CRLF, no lone LF, no BOM, ASCII, ends `A.\r\n\r\n`.
  - **Cert re-run:** rc [0,0,0,0]; undefined 0; multiply defined 0; bibtex warnings 0; Overfull 0 (> 2pt: 0, max 0.000pt); **672 pages**; probe "Modes with" 1; control FIRED; CERT PASS.
- **Diff.**
  - `diff_r1_r2.txt` shows exactly the listed changes: the opening with S1 merged and q ≠ 0; (i) on the tuple; (ii) with b_J; (iii) with the corrected gauge condition; (iv) in the ℝ⁴ setting; the "m=2" qualifiers; the new (v); (vi) with S2 and S3; the closer with S4 and the added "do not show" item.
  - Nothing else changed.

**Other checks**

- No new labels, no `\cite`, and every `\ref` resolves.
- No process language. No status tokens.
- The longest inline math is 78 bytes.
- No consecutive status closers. The closer "close nothing in Problem~A" is scoped.
- Emergence is preserved: R, ω and the cut are built from the J_μ, and no metric is introduced.

## Findings
- **Earlier findings, all resolved:**
  - **F1 (major): resolved.** Option (b) is implemented and verified, with b_J = 0 handled by (v).
  - **F2 (major): resolved.** S2 is applied verbatim. Its continuation, "through the first-order change of P_ω", is correct because Ṗ_ω is not defined for b_J = 0.
  - **F3, F4, F6: resolved.** S3 and S4 are applied verbatim. S1 is merged with the widened tuple; "q≠0" is verbatim and d^mk is kept for m ∈ {3,4}.
  - **F5: resolved.** Exact roots, both layers, and the dropped-line assertion with its control.
- **New findings:** none blocking or major.
- **Informational, no action required:**
  - The 400-line harness cannot resolve neighbourhoods of tangency points (GK4 above). The pack therefore carries no evidence on H_T. This matches the payload, which excludes tangency in (iv) and keeps it as an input of (vi).

## Scope of what is established
All for one real mode with q ≠ 0 at the constant block, and for the four J_μ or the slice tuple (J₁,J₃,J₄).

- **Exact:**
  - The first-order operator: shifts by the full b, ω-arguments projected to the tuple, no multiplication part.
  - No gap at ½.
  - For b_J ≠ 0:
    - analyticity on almost every line, with derivative κ_J;
    - no operator-norm derivative near chords parallel to b_J;
    - for ζ_J ∥ b_J, κ is the Ad_U derivative and depends on R alone. For the slice tuple this includes modes with F ≠ 0.
  - For b_J = 0:
    - κ ≡ 0;
    - an exact weak first-order formula for the projection of M_ω + εB, which depends on R alone and comes from a shell (ε^{1/2} in norm).
  - Replica data at the constant block do not depend on ω.
- **Expansion level, not uniform** (supports away from tangency): the (iv) pairing equals the R_ε derivative + O(|b|²).
- **Conditional, PROGRAMME-CONDITIONAL** (needs existence and differentiability of first-order replica data, H_S, H_T, B's hypotheses, and |b|L_UV ≪ 1; for b_J ≠ 0 only): the first-order L_UV² term is ω-independent at leading order in |b|.
- **Not established:**
  - that the (iv) pairing is d/dε⟨φ,P_εψ⟩;
  - the tangency points and uniform remainders;
  - the entropy for b_J = 0 or for |b|L_UV ≳ 1;
  - several modes and second order;
  - the slice, momenta, state and algebra on nonconstant backgrounds.
- **Status:** Problem A stays `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.` Nothing is DERIVED, no label changes, and this is not a breakthrough.
- **Open avenues, ranked:**
  1. **H_S in B's proper-time replica for the slice tuple at the constant block.** This turns (vi) into a derivation at leading order in |b|L_UV.
  2. **`A.P-omega-slice-momenta-state-on-range`.** For b_J ≠ 0, B shifts x² by b₂, which breaks commutation with ad₁, so the slice construction at L3426–3434 must be redone.
  3. **H_T at the tangency points.** The size of their contribution is open; the GK4 probe is not resolved enough to bound it. A dedicated, resolution-controlled computation is needed.
  4. **Possible extension of (v).** For b_J = 0 every J^X_μ on the tuple has the form M_{f(y_J)} + εζ_μ M_{cos(q·y)}C, and these appear to commute pairwise. If so, (v) might extend from M_ω + εB to the exact ω(J^X). This is flagged for the researcher to check; I have not verified it as a claim.
  5. **Entropy response along a shell-type cut change (b_J = 0).**
  6. **|b|L_UV ≳ 1 with a converged regulator, and the O1-b map.**
  7. *Bottom priority:* several modes, second order.

## Recommended disposition
Integrate as-is.

**Integrator instructions**
- **File:** `chapters/appH-microscopic-proofs.tex` only.
- **Before the splice:**
  - Re-hash; PRE must be c851444e9f6998acf16374447aeef9613ace8b32 / 1656708.
  - Assert that the full anchor `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:` occurs exactly once.
- **Splice:** insert the bytes of `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\295-a-pomega-first-order\payload_appH_r2.crlf.tex` (sha1 824aff11a3c471291d1b96b78538e5277029f3f5, 13356 B) immediately before the anchor, using canonical `replace(anchor, payload+anchor, 1)`.
- **After the splice:**
  - POST must be 68740cdb593d055063229cec06e52f3684db9b3a / 1670064.
  - Run `python scripts/build_check.py`: no undefined or multiply-defined references, and 0 Overfull > 2pt.
  - Refresh the digest.
- **If another integration has moved PRE:** stop and return for a re-anchor. Do not splice by hand.

**Ledger wording (ordinal 209)**
`209 | 295-a-pomega-first-order r2 | Problem A, chain 4, edges A.P-omega-first-order and A.O1-a-omega-independence-LUV2-replica-entropy | appH: one conditional paragraph inserted before A's Missing step | P_omega at first order about the constant block, one mode q!=0, four J_mu or slice tuple (J_1,J_3,J_4): exact first-order operator (shifts by b, omega-arguments on the tuple); no gap; for b_J!=0 line-wise derivative kappa_J, none in operator norm, R-only iff zeta_J||b_J (weaker than F=0 for the slice tuple), omega at relative O(|b|^2) in the Poisson expansion; for b_J=0 kappa=0 and an exact R-only weak formula for the projection of M_omega+eps B from an O(eps) shell; replica data omega-independent at the constant block, first-order L_UV^2 omega-independence conditional (H_S, H_T, differentiability, |b|L_UV<<1, b_J!=0) | gatekeeper ACCEPT r2 | Problem A OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL; no label change`

## Corrected snippet
None required.

Key paths:
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\295-a-pomega-first-order\proposal-r2.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\295-a-pomega-first-order\payload_appH_r2.crlf.tex`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\295-a-pomega-first-order\verify_295_r2.py`
- `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk295r2\offdef.py`
- `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk295r2\tang2.py`
