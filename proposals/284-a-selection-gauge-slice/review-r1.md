VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/1

## Verdict
The mathematics holds up when I re-derive it: the relabelling criterion (both directions, within the stated symbol class), the first-order condition u·Â = 0 with its "only if h' ∝ h", the witness, the scale invariance and the dressing estimate. Five wording changes are needed before integration, all with no new physics. One is major: the Faddeev-Popov sentence states gauge-weight independence without the hypothesis that makes it true. Four are minor: the sign of the ghost operator, a free index, a missing ε in the witness sentence, and a "for general backgrounds" qualifier.

## Source reading
Digest + targeted reads. No full scan was needed: ordinal 197 was the literal scan, and this package adds one conditional paragraph without changing any definition, assumption, scope statement or status passage. The tree is dirty only from accepted integrations awaiting the author's commit, so I hashed PRE myself from the live file: appH sha1 a0582cdedd39f6b711b0d49c2ca081174da79a78, 1589278 B, which matches the pin.

Passages I read in full:
- appH L12-20 (Problem A ledger label)
- appH L2186-2267 (the Darboux paragraph (i)-(iii), its closer and the Missing-step anchor)
- appH L1318-1336 (S₂, the background gauge term, and the ghost operator Σ_l w_l[X_l,[X_l,·]] at L1334)
- appH L8410-8422
- ch17 L676-690
- `proposals/282-a-nonconstant-jordan-cut/review-r1.md`
- `reports/sme-scout-20261226-1600.md` (A-1 and its constraints)

No file was unreadable.

## Claim under review
**The claim.** At first order, the region algebra of the Darboux-tuple cut depends on the selection weight h up to a positive factor. Specifically:
- the Y-symbol criterion: two cuts are relabelling-equivalent if and only if the symbol is affine symplectic;
- the first-order criterion u·Â = 0, which holds for every A only if h' ∝ h;
- an explicit witness;
- exact independence of the overall scale of h, and agreement of the dressings at leading derivative order;
- the selection is the FP background-gauge slice, but weight-independence does not reach the selection's h.

**Original target.** Problem A, which is to derive Assumption `ass:dictionary`, or re-derive without it (ch17 `sec:ch17-done`). The sub-target is the status of the input h recorded at appH L2262.

**Verbatim ledger label:** "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL. The general matrix-to-modular map remains unproved. A scope-limited Presentation-B model may retain Assumption~\ref{ass:dictionary} and claims no derivation from the matrix model." This matches ch17 L681-686, where A is a premise-removal item. No discrepancy.

## Checks performed

**1. Criterion C2, re-derived independently.**
- In Y's calculus, J^Y is multiplication by y. Its algebra is L^∞(R⁴), which is maximal abelian. Ad_V carries it to the algebra of J^{Y'}, which is therefore also maximal abelian. So the projections of J^{Y'} lie in L^∞ exactly when the two algebras are equal, which happens exactly when J^{Y'} is affiliated to L^∞, i.e. commutes with every M_{E_k}.
- I checked the plane-wave identities E_a⋆g = E_a g(y+θa/2) and g⋆E_a = E_a g(y−θa/2) symbolically myself (sympy, polynomial g, exact). E_{k/2}⋆f⋆E_{k/2} = E_k f follows because k·θk = 0.
- The commutation equation follows. With f → 1 it gives Jensen's equation s(y+v)+s(y−v) = 2s(y), and continuity alone then gives affinity. The centrality step is consistent but redundant. Mθ₀Mᵀ = θ₀ follows from the commutators.
- **"Only if" against general symplectomorphisms.** A non-affine canonical map does **not** preserve the region algebra. Its symbol s is non-affine, so ½(s⋆f+f⋆s) − sf contains the even Moyal terms, starting at −⅛θθ∂∂s∂∂f. That is a differential operator, not a multiplication. I also checked an explicit case: V = e^{iφ(Y⁰)} gives s¹ = y¹ − φ'(y⁰) exactly, and its Jordan operator is the non-local ½[φ'(y⁰+i∂₁/2)+φ'(y⁰−i∂₁/2)] for non-quadratic φ.
- The classical statement (pull-back by a diffeomorphism preserves L^∞) does not carry over to the Moyal model. The criterion is correctly stated at the quantum level.
- I confirmed the Jordan − multiplication formula for quadratic s myself.
- The f → 1 limit relies on the oscillatory extension within the stated class, and the payload states that class.

**2. First order.**
- Y_{h'} − Y_h = θ₀(P_K − P_{K'})A.
- (P_K − P_{K'})A = −k(u·Â), with u = Kk/(kKk) − K'k/(k·K'k). This is a gradient (grid curl ≤ 1e-14).
- Changing calculus from x to Y_h moves the O(A) symbols only at O(A²).
- At first order, a relative symbol y + θ∂Λ with ∂Λ ∈ L² is affine iff ∂Λ = 0.
- u ≡ 0 iff every vector is an eigenvector of K⁻¹K', iff K' = cK, iff h' = ch (θ₀ is invertible).

**3. Witness.**
- My sympy computation gives K(δ) = 1, K(diag(2,1,1,1)) = diag(1,2,1,1), u(1,1,0,0) = (1/6, −1/6, 0, 0), and u_0 = k₀k₁²/(|k|²(|k|²+k₁²)), which is nonzero where k₀k₁ ≠ 0. The Gaussian Â₀ vanishes nowhere.
- Off-default run (a), N=20, L=12: relative difference 0.0856, Hessian 0.1218, S_h 57.26 < 57.82, S_{h'} 59.52 < 60.32; ALL PASS.
- Off-default run (b), N=12, L=16, h' = diag(1,3,1,½): relative difference 0.4568, Hessian 0.6757, distinct minimisers. The (2,3)-transverse control correctly FAILS here, because K'|_{(2,3)} is not proportional to 1. The control therefore has teeth, and it is specific to the default h'. That control appears only in the proposal, not in the payload.

**4. h-independence claims.**
- S_{ch} = cS_h and P_{cK} = P_K are exact.
- The dependence only through F was already integrated at L2245.
- Dressing: σ = y + θP_KA + O(A²), so J' − J^X = θ(M_p − Jord p) = +⅛θ^{βγ}θ^{δλ}∂_β∂_δp ∂_γ∂_λ + …, which agrees in sign with L2252. Moving from the Y-calculus to the x-calculus multiplication is O(A²).

**5. FP.**
- Linearising h[Y, X−Y] = 0 gives iK^{βα}∂_β(A_α − ∂_αG) = 0, i.e. Δ_K G = ∂(KA). Also h ad ad = −Δ_K (L2239).
- The ghost operator at L1334 is **+**Σ w ad ad. Δ_K is therefore *minus* the ghost operator, not "the ghost operator −h ad ad" (finding 2).
- The finite-dimensional F check assumes QT = 0, a gauge-invariant quadratic form. The payload sentence does not state that hypothesis (finding 1). L1333 itself records that gauge directions fail to be zero modes away from stationarity.

**Mechanics.**
- `verify_284.py` at defaults: output byte-identical to `verify_284.out` (EOL-normalised); ALL PASS.
- `payload_kit selftest`: SELFTEST PASS, 23 controls.
- `make_payload_r1.py`: all guards CLEAN, all controls FIRED.
- My own splice: INS d24877ae… 4690 B; anchor count 1; preceding bytes `…Problem~A.\r\n\r\n` (blank-line join correct); **POST 0b83fd2c49835eb38854a8ec384fe2c8b9c3de8e / 1593968**, matching the pack.
- Payload: ASCII, no BOM, no lone CR or LF.
- Cert: rc=[0,0,0,0]; 0 undefined, 0 multiply defined; Overfull >2pt 0 (max 0.000pt); 649 pages; probe 1; diff-check control FIRED; CERT PASS.

**Literature.** No citations are added. Banerjee-Yang is correctly not relied on.

## Findings

1. **Major (tier audit). Payload L199, the FP sentence.**
   - *Finding:* It says the weights of a background gauge term in a Gaussian integral about X "leave the expectation values of functions invariant … unchanged" without any hypothesis.
   - *Reason:* This holds only when the quadratic action is invariant under the linearised gauge directions, i.e. when they are zero modes. That is the setting the F check models (QT = 0). The manuscript itself records at L1333 that this fails off stationarity, and X with nonconstant C is not shown to be stationary.
   - *Action:* Add the hypothesis (snippet below).
2. **Minor. Payload L198.**
   - *Finding:* "whose operator is the ghost operator −h ad ad".
   - *Reason:* This conflicts with L1334, where the ghost operator is +Σw[X,[X,·]], and with L2239, where −Δ_K = h ad ad.
   - *Action:* State that Δ_K is minus the ghost operator.
3. **Minor. Payload L182.**
   - *Finding:* "Y_{h'}-Y_h=\theta_0^{\mu\alpha}…" has a free index μ on the right-hand side only.
   - *Action:* Write Y_{h'}^\mu - Y_h^\mu.
4. **Minor. Payload L192.**
   - *Finding:* The witness is stated for A rather than εA with ε small.
   - *Reason:* The preceding sentence only establishes the result for εA with ε small.
   - *Action:* Add the ε.
5. **Minor. Payload L202.**
   - *Finding:* "is a datum of the cut" is unqualified.
   - *Reason:* For backgrounds with u·Â = 0 (for example the (2,3)-transverse one), the cuts coincide at first order.
   - *Action:* Add "for general backgrounds".

The scoped closer is otherwise correct. It says the payload does not fix h, does not decide replica traces or entropies (as required), does not treat the Lorentzian form, higher orders or other symbol classes, and closes nothing in Problem A. There is no process language and no label vocabulary. The repeated "close nothing in Problem~A" on consecutive paragraphs matches house style for distinct results.

## Scope of what is established
- **Exact:**
  - the scale invariance;
  - the relabelling criterion for Darboux-tuple cuts whose relative symbol is smooth with polynomially bounded derivatives. Classical (Poisson) symplectomorphism invariance does not carry over to the region algebras.
- **First-order, Euclidean positive h, HS class:** the cuts of Y_h and Y_{h'} are relabelling-equivalent only if u·Â = 0 a.e., and for all A only if h' ∝ h. The explicit witness confirms this.
- **Leading-derivative agreement:** the dressings agree at leading order in derivatives, while the algebras differ.
- **FP:** the selection is the FP background-gauge slice, and gauge-weight independence (under its standard hypothesis) does not reach the selection's h, because the cut is covariant, not invariant.
- **Classification:** PROGRAMME-CONDITIONAL; Problem A remains OPEN; no label change. This is a bounded negative answer to scout A-1 ("h is gauge for the cut"): h is a datum of the cut at first order. It does not narrow A's target.
- **Open avenues, ranked:**
  1. (H3) A weight-free selection built from the action's own quadratic operator, or a within-core principle that fixes h. This is the only route that turns the input into a derived datum.
  2. (H1) Entropy- or replica-level equivalence for the Gaussian state about X. This is undecided and gated on B's hypotheses.
  3. (H2) Smooth cut functions g(J'), whose h-dependence starts at second derivatives of (P_K−P_{K'})A.
  4. (H6) Lorentzian critical-point selection, gated on E.

  (H4) Higher orders cannot remove the first-order dependence and come lowest.

## Recommended disposition
Revise. Apply the five snippet changes, regenerate the payload, POST and cert in r2, and re-confirm Overfull >2pt = 0. No other change is needed. Once the r2 bytes match these snippets, the eventual ledger wording can be: "198 | 284-a-selection-gauge-slice rK | ACCEPT | appH sec:status-A, new paragraph before Problem A's Missing step: dependence of the Darboux-tuple cut on the selection weights. Exact scale invariance; exact relabelling criterion (affine symplectic relative symbol, stated class); first order: cuts of Y_h, Y_h' relabelling-equivalent only if u.A^=0, for all A only if h' ~ h, explicit witness; dressings agree at leading derivative order; selection = FP background-gauge slice, weight independence does not extend to the selection's h; entropies/replica traces not decided. PROGRAMME-CONDITIONAL; Problem A remains OPEN; no label change."

## Corrected snippet
None of these adds physics or assumptions. Replace these sentences verbatim in `payload_src_r1.tex`:

```latex
To first order \(Y_{h'}^\mu-Y_h^\mu=\theta_0^{\mu\alpha}\bigl((P_K-P_{K'})A\bigr)_\alpha\), where \((P_K-P_{K'})A\) is a square-integrable gradient, so the relative symbol is affine at this order only if \((P_K-P_{K'})A=0\).
```
```latex
is nonzero where \(k_0k_1\neq0\), so \(\epsilon A\) with \(A_\alpha=\delta_{\alpha0}\,e^{-|x|^2/2}\) and \(\epsilon\) small gives cuts that are not related by a relabelling, and the unitaries of the preceding paragraph for \(Y_h\) and \(Y_{h'}\) differ by more than a phase.
```
```latex
At first order the critical condition on \(Y=e^{\mathrm iG}xe^{-\mathrm iG}\) reads \(\Delta_KG=\partial_\alpha(K^{\alpha\beta}A_\beta)\), whose operator \(\Delta_K\) is minus the ghost operator \(h_{\mu\nu}\mathrm{ad}^x_\mu\mathrm{ad}^x_\nu\) with weights \(h\), so the selection is the slice of the orbit cut out by the background gauge condition with these weights.
In a Gaussian integral over the fluctuations about \(X\) whose quadratic action is invariant under the linearised gauge transformations, the weights of a background gauge term leave the expectation values of gauge-invariant functions unchanged, but the cut is a covariant function of \(X\) that depends on \(h\), so this independence does not extend to the weights of the selection.
```
```latex
At first order, and for general backgrounds, the form \(h\), up to a positive factor, is a datum of the cut and of its region algebras, not a choice that leaves them unchanged.
```

Relevant files:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\284-a-selection-gauge-slice\proposal-r1.md
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\284-a-selection-gauge-slice\payload_src_r1.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex (L1334, L2190-2265)
- My checks: C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\mine.py, va.py, vb.py
