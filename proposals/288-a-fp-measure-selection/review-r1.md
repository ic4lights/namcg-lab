VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/2

## Verdict
The four sub-results hold, and I re-derived each one. However, the payload calls the (ii) and (iii) identities "exact", and the manuscript itself records that regulated one-loop terms depend on the gauge parameter on shell. So (ii) and (iii) must be marked as statements about formal (unregularised) determinants and traces, and the closing headline must be scoped. That is two major wording revisions plus four minor ones. No new physics is needed.

## Source reading
Full scan (5 passes, manifest 30/30).
- I re-hashed all 30 entries of `scratch/gk288/manifest-sha1.txt` during this pass: 0 mismatches. appH is `8144b31b…` / 1615154 B, and there are 30 `chapters/**/*.tex` files.
- I read the five attestations `scratch/gk288/scan-attestation-{1..5}-of-5.md` in full and carry their findings forward below.
- I re-read directly in this pass:
  - appH L15-20 (Problem A ledger);
  - appH L1323-1336 (S₂, background gauge, ghost);
  - appH L2190-2352 (items 196, 198 and 200, and the anchor);
  - appH L5085-5090 (gauge-parameter paragraph);
  - ch03 L138-160 (eq:Smatrix).
- The working tree is dirty only from accepted, uncommitted integrations (expected). Every file was readable.

## Claim under review
**Claim.**
- (i) M_{Y,X}=h ad_Y ad_X:
  - its antisymmetric part is ad_c with c=h[Y,X−Y];
  - it is symmetric iff Y is S_h-critical;
  - d²S_h/dt²=2Tr(gMg) for every Y, so M is ½ Hess at critical points, and the critical points are the Gribov copies.
- (ii) On shell, Γ_1 is Y/h-independent (FP identity). In class (ii), at first order on the Euclidean section, X is on shell only if F=0.
- (iii) The Nielsen identity holds, Γ_1 is affine in G at O(ε²), and ℓ_A≡0 for h=√ξ w.
- (iv) The ghost factor with its own-spectrum cutoff contains +cΛ²S_h.
- Overall: a bounded no-go. The measure does not select the tuple or the weights.

**Target.** Problem A: derive Assumption~\ref{ass:dictionary}. The sub-step is the selection of the Darboux tuple and its weights.
- appH ledger, verbatim (L16-17): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- ch17:388: "OPEN; CRITICAL PATH for the matrix-derived label."
- Current critical path (ch17 criterion): A, B, C, D1, E, F, G-derived, N. No label change is proposed.

## Checks performed
**(i), by hand and numerically.**
- By hand: (ad_Y ad_X)ᵀ=ad_X ad_Y under the trace pairing, so Tr(vMu)−Tr(uMv)=h Tr(u ad_{[X,Y]} v)=Tr(v[c,u]). The sign agrees with the payload. c=h[Y,X−Y] because h[Y,Y]=0.
- My own script (N=4) at off-default h=η and at a random indefinite h:
  - M−Mᵀ−ad_c error is 3e-15 and 7e-15;
  - finite-difference d²S matches 2Tr(gMg) at generic, non-critical Y: 8.65805 vs 8.65807, and −3.62356 vs −3.62363.
- The Fourier argument that excludes c=λ·1 (ĉ = k·L² function ≠ λδ) is acceptable at the level of rigour used. Domain issues for finite-rank u are formal.
- The covariance S_h[UYU*;X]=S_h[Y;U*XU] gives the Gribov-copy reading. The h-orthogonality of the slice to i[g,Y] checks.

**(ii).**
- Schur complement: with D_W⊕0 on (range T)^⊥⊕range T, the gauge block's complement is G_W*(1−G_R(G_R*G_R)⁻¹G_R*)G_W/ξ, which is 0 when G_R is bijective. So det P=det′D·det(M)²/(ξ^m det T*T), and Γ_1=½ln det′D−½ln det T*T+const(ξ). Confirmed.
- First-order equation of motion: Kq·F̂_{·β}=0 ⇒ Â∥q (qKq>0) ⇒ F=0. Confirmed.
- "Y=X at this order" follows from L2245.

**(iii).**
- Nielsen algebra: PT=B+G*M/ξ ⇒ P⁻¹G*/ξ=(T−P⁻¹B)M⁻¹, and dΓ_1=−Tr(P⁻¹BM⁻¹Ġ). Confirmed by hand.
- My own finite-dimensional check, off shell (traceless sectors), Nielsen finite difference vs formula:
  - h=η, ξ=2.7: −14.087871 vs −14.087869;
  - h=diag(1,2,.5,1.5), ξ=0.4: −18.875602 vs −18.875602.
- Also checked numerically:
  - gradient dS=ΣTr(dX Ẽ);
  - Noether Σ_k[X^k,Ẽ_k]=0 (2e-14);
  - D T u=i[Ẽ,u] (3e-14).
- **A11 (g² factor).** S=−(1/4g²)Tr[X^μ,X^ν][X_μ,X_ν] gives ∂S/∂X^k=(1/g²)w_kẼ_k with Ẽ_k=Σ_l w_l[X_l,[X_l,X_k]]. By L1333, appH's 𝖣 satisfies 𝖣T u=i[Ẽ_k,u]. With w=δ (L2303) this equals i g²[E_k,u]. The factor is therefore correct exactly when 𝖣_X is appH's operator 𝖣 (the one inside S₂=(1/2g²)Σw Tr(a𝖣a)), not the full Hessian of S₂, which would have no g². P=𝖣+ξ⁻¹G*G is consistent with this through the L2308 normalisation. Revision R5 makes it explicit.
- **Cyclicity.** I re-derived T1−T2=Tr(L⁻¹ad_{[x^k,E_k]}L⁻¹ad_G); the sign matches the display. Linearised Noether holds because E(x)=0. The O(ε²) counting is valid: no G² term at ε² because B is O(ε).

**(iv).**
- The second-order term's sign makes −ln det M ⊃ +½Tr(…) with a 4sin² kernel, so c>0.
- Tensor: v=θk, z=h^{1/2}v, ∫_{|z|≤Λ}zzᵀ|z|⁻⁴=¼I·2π²Λ²/2=(π²Λ²/4)I. The displayed constant is correct for positive-definite h.

**Reproduction pack.**
- `verify_288.py` re-run: `SUMMARY: 94 PASS, 0 FAIL`. The output is byte-identical to `verify_288.out`.
- `payload_kit.py selftest`: SELFTEST PASS (23 controls fired).
- `make_payload_r1.py` reproduces PRE 8144b31b…/1615154, INS 83edfb90…/8342 (CRLF=69) and POST 703515f9…/1623496, with the anchor at L2345.
- My independent POST: the canonical `pre.replace(anchor, INS+anchor)` gives 703515f9c7bdcea6e006ba754e3f37b144b12adc / 1623496. The anchor count is 1, and my result equals the spliced file. INS = LF→CRLF payload plus one blank CRLF line (bare 8340 B → 8342 B).
- Cert: rc=[0,0,0,0]; undefined 0; multiply defined 0; Overfull 0 (max 0.000pt); 657 pp; probes 1/1; diff-check control FIRED; CERT PASS.

**Other.** There are no citations and no bib changes. `\eqref{eq:Smatrix}` exists at ch03:143. Emergence is untouched: no metric is made fundamental.

## Findings
- **R1 (major; rule-6 tiering; pass 3 F1).**
  - *Location:* payload (ii), (iii), the (iv) last clause, and the tier and summary sentences.
  - *Finding:* the (ii) independence and the (iii) affinity, constancy and "exact trace identity" are labelled exact. They hold only for formal, unregularised determinants and traces: M_{x,x}=√ξL has no bounded inverse, and the traces are not trace class.
  - *Reason:* appH L5085-5090 records that with one proper-time cutoff per operator the \LUV² density depends on α on 𝔍=0 (stationary) backgrounds, since (3+α)/6 ρR has α-independent ghost and scalar sectors. The payload's own (iv) shows the regulated ghost factor carries cΛ²S_h. The proposal's claim table already says "formal".
  - *Required action:* snippets 2, 3, 4, 7, 8, 9 and 11.
- **R2 (major; overclaim).**
  - *Location:* "The measure of the Gaussian integral selects neither the tuple nor the weights".
  - *Finding:* this is unscoped. The ghost factor does select (circularly), and the negatives hold only within (ii)-(iv).
  - *Required action:* snippet 10 (it also keeps "Gaussian" next to "measure", per pass 3 F2).
- **R3 (minor; pass 1 F2).**
  - *Location:* "\(\sum_kw_k[X_k,E_k]=0\)" against the display "\(\sum_k[x_k,E_k]\)".
  - *Finding:* with E_k=∂S/∂X^k, the identity that follows from unitary invariance is Σ_k[X^k,E_k]=0. The weighted form is right only because w_k²=1. A9 is confirmed: w is the item-200 form (L2303), δ on the Euclidean section. It is not the Section-D momentum scale at L7230.
  - *Required action:* snippets 5, 6 and 7.
- **R4 (minor; pass 1 F1).** (ii) should name L2296's hypothesis, a gauge-invariant quadratic action, which fails for F≠0. *Required action:* snippet 3.
- **R5 (minor; A11).** "\(\mathsf D_X\) the operator of \(S_2\)" is ambiguous about the 1/g² factor, and the g² in B_X is correct only for appH's 𝖣. *Required action:* snippet 1.
- **R6 (minor; A6 and Euclidean scope).** (iv) needs h positive definite (√det h) and a supplied cutoff. *Required action:* snippet 8.
- **Not required:**
  - Pass 3 F5 (M and c overload): M_{Y,X} is always subscripted and c is local.
  - A3 (zero modes): the "with \(M_{Y,X}\) invertible" clause plus T_X injectivity on Hilbert-Schmidt fluctuations covers it in (ii), and the formal qualifier covers (iii).
  - Pass 2 D3 cross-pointer: optional.
- **Other review checks:**
  - Rule 3: the closer "close nothing in Problem~A" is correct, and the heading reads "(not closure)".
  - No process language.
  - Margins are clean.

## Pre-existing, for the author / batched corrections (not blocking for 288)
**Major:**
- **Pass 5 item 10.** ch12:222-224, Theorem~\ref{thm:Leff}: "Λ_eff does not scale as \LUV²" is stated unconditionally. Rem. ch12:250-264 makes it conditional on the dimensional conversion, with G OPEN. Re-anchor the theorem statement to that condition.

**Minor:**
- **Pass 1:**
  - P1: hard-coded "Chapter~8 / Chapter~3" at L2351-2352;
  - P2: L893 drops "for the matrix-derived label";
  - P3 and P4: stale self-closers at L1716 and L1656-1817;
  - P5: Morinelli–Neeb–Ólafsson is uncited at L1792, and `$…$` is used there;
  - P6: index placement h_{μν}ad_μad_ν at L2239 and L2295;
  - P7: Kontsevich (L138) and Steinhaus–Weil (L1726) are uncited.
- **Pass 2:**
  - P1: "Chapter~5" at L2458;
  - P2: B closers that omit PROGRAMME CONDITIONAL (L4657, 4686, 4703, 4715, 4740);
  - P3: no lead-in at L4706;
  - P4: B and X symbols reused (L2449, L4698);
  - D4: ghost-sign convention split (L2985 and L4573 vs L1334);
  - D5: L4602 compresses A's Missing step.
- **Pass 3 F9:**
  - meta or process status wording at L5562, L5493, L6945, L6947, L6955, L6957, L7164 and L7199;
  - "remain open" without PROGRAMME CONDITIONAL at L5044.
- **Pass 4:**
  - B1: G "CLOSED CONDITIONALLY" phrasing at L8603-8619 (a label matter for the author);
  - B2: blank-line spacing at L7491 and L9478;
  - B3: A overloaded at L8320.
- **Pass 5:**
  1. ch02:246 vs ch10:154: anti-Hermitian vs Hermitian generators.
  2. ch09:231: "Two" properties, but three are listed.
  3. ch09:195-197: stale pointer to ch17.
  4. ch18:46-47: wording drift for Problem A.
  5. ch17:795-800: hard-coded appendix letters.
  6. appE:239: K_D undefined.
  7. appI:46-48: uncited plain-text references, one of them unidentifiable.
  8. appJ and appK: Λ_UV written instead of \LUV; L_IR undefined outside appH.
  9. ch16:30-32: mis-cited premise ass:dictionary.
- **Ledger file:** the header "## 209" sits before "## 200" (noted by the proposal).

## Scope of what is established
**Established identities (any signature):**
- the symmetry and asymmetry formula for M_{Y,X};
- d²S_h=2Tr(gMg) for every Y;
- FP operator = ½ Hess at critical points;
- critical points = Gribov copies on the h-orthogonal slice;
- the minimiser is the minimal-S_h copy. The prescription itself stays an input.

**Formal (unregularised) results, applied to Hilbert-Schmidt fluctuations:**
- on-shell independence from Y, h and ξ;
- the Nielsen identity;
- Γ_1 is affine in G at O(ε²), Euclidean, C=0, no matter;
- ℓ_A≡0 for h=√ξ w with any f(L).

**Established at first order:** on shell ⟺ F=0 (Euclidean, class (ii)).

**Conditional:** the ghost factor ⊃ +cΛ²S_h. This holds for the own-spectrum supplied cutoff, at leading order in Λ and at second order in f, and it is regulator-dependent.

**Classification.** A PROGRAMME-CONDITIONAL sub-lemma plus a bounded no-go. The no-go class is: formal gauge-invariant data; formal one-loop Γ_1 at O(ε²) on the Euclidean section with C=0 in class (ii); and the ghost factor at leading Λ with the own-spectrum cutoff. **Problem A stays OPEN, CRITICAL PATH for the matrix-derived label, PROGRAMME CONDITIONAL.**

**Open avenues (ranked):**
1. The h-dependence of the replica data of the cut in the Gaussian state about X. This relaxes gauge invariance of the data, and is the decisive test: h-independence would remove h from what the dictionary consumes.
2. Uniformity in θ₀ at |θ₁|≠|θ₂|. This relaxes class (ii) and covariance, and together with 200 (ii) would fix h=δ.
3. Constancy for h∝w at any ξ. This promotes the reflection argument and would give a measure-side characterisation of 200's weight.
4. Regularised Γ_1. This relaxes formality, newly exposed here: a joint regulator for which the Λ² G-dependence of (iv) does not cancel would turn the measure into a selection mechanism. It needs an author-sanctioned regulator, so its value is uncertain.
5. O(ε³) and beyond. Expected to be a no-go because the G² term is odd in A.
6. Lorentzian section. E-gated; lowest.

## Recommended disposition
Revise (r2) with snippets 1-11 verbatim. Then regenerate the payload, recompute POST = PRE + |INS|, re-run the cert with the same probes, and run the kit lines. No re-scan is needed unless appH moves from 8144b31b…. The mathematics is otherwise ready.

## Corrected snippet
These are all replacements inside `payload_src_r1.tex`. Each "Replace" string occurs exactly once (verified). No extra assumptions are introduced; `\LUV` is defined at namcg-book7.tex:55 and `sec:status-B` exists.

1. Replace `with \(\mathsf D_X\) the operator of \(S_2\) about \(X\),`
   with `with \(\mathsf D_X\) the operator \(\mathsf D\) of \(S_2\) about \(X\),`
2. Replace `the finite-dimensional Faddeev--Popov identity gives, for every \(Y\), \(h\) and \(\xi>0\) with \(M_{Y,X}\) invertible,`
   with `the finite-dimensional Faddeev--Popov identity, applied formally to the unregularised determinants, gives, for every \(Y\), \(h\) and \(\xi>0\) with \(M_{Y,X}\) invertible,`
3. Replace `For \(F\neq0\) the Gaussian integral about \(X\) is therefore taken off shell, and the identity does not apply to it.`
   with `For \(F\neq0\) the Gaussian integral about \(X\) is therefore taken off shell: its quadratic action is not invariant under the linearised gauge transformations, as the independence of the weights of a background gauge term in the paragraph on the dependence of the cut on the weights assumes, and the identity does not apply to it.`
   `With one proper-time cut-off per operator the terms of order \(\LUV^2\) depend on the gauge parameter even on stationary backgrounds, as in the paragraph on the gauge parameter in the comparison of \(G_T\) with \(G_A\) in Section~\ref{sec:status-B}, so the independence holds for the formal determinants only.`
   (two lines, i.e. two sentences on separate source lines)
4. Replace `the derivative of the gauge function, the finite-dimensional identity`
   with `the derivative of the gauge function, the finite-dimensional identity, applied formally,`
5. Replace `\mathrm{ad}_{[G,x_k]}` with `\mathrm{ad}_{[G,x^k]}`
6. Replace `\mathrm{ad}_{\sum_k[x_k,E_k]}` with `\mathrm{ad}_{\sum_k[x^k,E_k]}`
7. Replace `because the \(\mathrm{ad}_k\) commute with each other and with \(L\) and \(\sum_kw_k[X_k,E_k]=0\) holds identically; the same holds with \(L^{-1}\) replaced by any function of \(L\), so for this gauge \(\Gamma_1\) is constant on the orbit at order \(\epsilon^2\).`
   with `by cyclicity of the formal trace, because the \(\mathrm{ad}_k\) commute with each other and with \(L\) and, by unitary invariance of the action, \(\sum_k[X^k,E_k]=0\) holds identically, so that \(\sum_k[x^k,E_k]=0\) at first order; the same holds with \(L^{-1}\) replaced by any function of \(L\), so for this gauge the formal \(\Gamma_1\) is constant on the orbit at order \(\epsilon^2\).`
8. Replace `With the cutoff \(k_\alpha K^{\alpha\beta}k_\beta\le\Lambda^2\) on the spectrum of \(M_{x,x}=-\Delta_K\),`
   with `On the Euclidean section, with the supplied cutoff \(k_\alpha K^{\alpha\beta}k_\beta\le\Lambda^2\) on the spectrum of \(M_{x,x}=-\Delta_K\),`
9. Replace `in \(\Gamma_1\) the gauge-field factor cancels the dependence on \(G\) at order \(\epsilon^2\) by (iii).`
   with `in the formal \(\Gamma_1\) the gauge-field factor cancels the dependence on \(G\) at order \(\epsilon^2\) by (iii), and whether a joint regularisation of the two factors keeps this cancellation is not examined.`
10. Replace `The measure of the Gaussian integral selects neither the tuple nor the weights:`
    with `Within these statements the measure of the Gaussian integral supplies no selection of the tuple or of the weights beyond the gauge function put into it:`
    and replace `gauge-invariant data do not depend on \(Y\) or \(h\), the one-loop effective action is affine`
    with `formal gauge-invariant data do not depend on \(Y\) or \(h\), the formal one-loop effective action is affine`
11. Replace `an exact finite-dimensional identity with a statement to second order in \(\epsilon\) and an exact trace identity in (iii)`
    with `an exact finite-dimensional identity applied formally, with a statement to second order in \(\epsilon\) and a trace identity for formal traces in (iii)`
    and replace `They do not treat the Lorentzian section beyond the indefiniteness in (i),`
    with `They do not treat the Lorentzian section beyond the indefiniteness in (i), regularised determinants in (ii) and (iii),`

**Ledger wording for use once r2 is accepted:**

"202 - A.fp-measure-selection: FP operator of the h-background gauge symmetric iff S_h-critical, = ½ Hess there (Gribov copies); formal on-shell Y/h-independence; first-order on-shell iff F=0 (Euclidean); formal Nielsen identity, Γ_1 affine in G at O(ε²), constant for h=√ξ w; ghost factor ⊃ +cΛ²S_h (own-spectrum cutoff, circular). Bounded no-go: Gaussian measure supplies no tuple/weight selection in these classes. A unchanged: OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL."

Files:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\288-a-fp-measure-selection\proposal-r1.md
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\288-a-fp-measure-selection\payload_src_r1.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex (L1323-1336, L2190-2352, L5085-5090)
- My checks: C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk288v\chk.py and C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk288v\chk3.py
