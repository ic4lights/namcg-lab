VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/0

## Verdict
The core result holds within its class, and the pack and certificate reproduce exactly. Two wording fixes are required before integration:
- **Relative-bound display.** As argued, the displayed constant is short by a factor of √2 for non-umbilic Σ.
- **"Outlined" wording.** It points to an outline the manuscript does not contain.

## Source reading
Digest + targeted reads; this is not a full scan.
- **Live pins, re-hashed.** appH is `0c4fe5b56f89299d0db2ec70bf1366f1cf1bf086`, 1,558,052 B. bib is `2773ecfe179dcf7de3884ed17a9f6cba53962bec`. Both match.
- **Working tree.** It is dirty only from the accepted integrations 266–276, so I read the working-tree files directly. After all my runs, `chapters/` and `bib/` were unchanged.
- **Read in full:**
  - appH L2198–2240 (sec:status-B ledger label and Missing step);
  - appH L2806–2830 (head of item 257);
  - appH L3015–3075 (item 259: Fermi metric, the scalar C₁ = 0 parity argument, O(|ln s|));
  - appH L3561–3580;
  - appH L3768–4067 (items 273, 274, 275 and the anchor);
  - ch17 L118–142 (Problem B) and L695–745 (completion criterion);
  - MILESTONE.md;
  - proposals/275 review-r1.md;
  - the proposal, both scripts and the generator.
- **3(a):** not owed at ordinal 191.
- **3(c):** does not apply. The payload is one conditional appH paragraph. Its covariant extension is a working construction inside that paragraph, as in item 275. It changes no manuscript definition, assumption, scope or status passage.
- **Unreadable files:** none.

## Claim under review
- **R1.** In Fermi coordinates about a smooth closed Σ = ∂D ⊂ Π, after rotating to the adapted frame and applying the half-density J^{1/2}, the flat Dirac operator is exactly K = K_N + K_Σ + W.
  - W has no ∂_u, its coefficients vanish at u = 0, and it commutes with γ¹γ².
  - It splits into a T-odd part and an even part of order O((u²)²).
- **R2.** Kato–Rellich on ℝ²×Σ plus a gluing lemma give the covariant less-singular extension. It is skew-adjoint, does not depend on the cut-off or on δ, and has unit propagation speed.
- **R3.** T_n = (n²−1)/(6n)·A_G/(4πs) + O(1), with no s^{-1/2} term and no s^{-1} ln s term.
- **R4.** At first order, dT_n/dε has the same form with δA_G. The remainder is O(1) for base-smooth data and O(s^{-1/2}) for Lipschitz data with L = 1 − 2N̂N̂ᵀ.
- **Tier.** R3 and R4 rest on trace-norm estimates (Lemmas L and U) that are only sketched.
- **Original target.** Problem B, Missing step (appH L2225–2234): derive δS_D = 0 from the microscopic dynamics, with the area term and its relation to the emergent metric. This package addresses only a premise of item 273 (L3820–3821). Ledger label, verbatim: `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.` ch17: "CRITICAL PATH; OPEN."
- **Critical-path set.** ch17 lists A, B, C, D1, E, F, G-derived and N, consistent with CLAUDE.md. I found no discrepancy.

## Checks performed
**Re-derived by hand**

*Fermi tube, codimension 2.*
- At the constant block Π is a hyperplane, so e_⊥ is constant.
  - The second fundamental form along e_⊥ vanishes.
  - The normal-bundle connection ⟨∂_aν, e_⊥⟩ = 0, so there is no normal torsion.
  - The ambient Riemann tensor is zero. The only extrinsic datum is 𝔨, and R_Σ = 2 det 𝔨 by Gauss.
- ∂_aF = (1 − u²𝔨)∂_aY, and there are no mixed terms. This agrees with appH L3031.
- The adapted frame is constant along the normal planes, so ω_u = 0 and ω_a does not depend on u.
- The extrinsic part of the spin connection is ½M_{αβ}γ^αγ²γ^β = −½γ² tr M, with M = (1 − u²𝔨)^{-1}𝔨 symmetric.
- The half-density adds −½γ²∂_{u²} ln J = +½γ² tr M, so the two terms cancel. Independently of the sign conventions, skewness forces this: γ²·(real function) is hermitian, and no other γ²-degree term exists. This is the standard hypersurface Dirac decomposition (mean-curvature term = ½∂ ln √g).
- The W formula, the absence of ∂_u, the vanishing at u = 0, the commutation with γ¹γ², the T-parity split and W_even = O(κ²|u|², κ|∇𝔨||u|²) all check.
- fermi_dirac.py covers non-umbilic surfaces of revolution, with β′, β″, β‴ and ρ as free symbols. My argument covers general Σ.
- The suggested torus substitution is a special case of the free-symbol identities, so a separate run adds nothing.

*Relative bound.*
- Pointwise, |γ^αX_α| ≤ √2|X|, and the √2 is attained (X₄ = γ⁴γ³X₃).
- The chain written through ‖∇w‖ therefore gives √2κδ/(1−κδ), not κδ/(1−κδ).
- The sharper constant does hold for umbilic Σ: on the round sphere, W = (f−1)×(tangential part) (F8), which covers the item-273 balls. For general Σ it holds only up to +η, through a symbol/Gårding argument.
- Existence is unaffected, because δ is free (finding 1).

*Lemma 2.*
- X = ⟨K_N w, σ₃w⟩ is real, so the norm identity holds.
- Each sector is a bounded skew perturbation, and K_j² = K_N² − μ_j².
- The capacity step is valid: ‖ψ∇η_ε‖ ≲ ε^{1−|a|} → 0.
- Symmetry of χW: integration by parts in y alone is legitimate, since w(·,u) ∈ H¹(Σ) for a.e. u.

*Gluing and propagation.*
- Both skewness directions and the adjoint argument hold: Ψ(χ₁v) ∈ Dom(K_T*), and (1−χ₁)v ∈ H¹_A by Weitzenböck.
- The domain does not depend on χ₁ or δ.
- The energy estimate gives E′ = −⟨w, g′(1 + c(dφ))w⟩ ≤ 0.

*Twist sums and heat traces.*
- Σ_k a_k²·2A/(4πs) = (n²−1)/(6n)·A/(4πs).
- On S², a₁ = −⅓.
- The Duhamel factor is 2s Tr(χW K e^{sK²}).

*s^{-1/2} absence.*
- T (rotation by π of the normal plane, lift γ¹γ²) maps K(𝔨) to K(−𝔨) and keeps the gluing and the extension (P7).
- Every odd-in-𝔨 contribution, including the only dimension-one invariant ∫tr 𝔨, therefore vanishes exactly. This is the Dirac analogue of the item-259 C₁ = 0 argument.
- The O(1) remainder, with no s^{-1} ln s term, rests on the double-insertion bound. That bound is plausible: the coefficients are bounded by κδ, the relative densities decay like a Gaussian, and the |u|² moments converge for |a| < ½. It is not written out, however.

*R4.*
- At u = 0 the principal part of V̂ (c_μ^νγ^μ∂_ν, λK_N, φγ¹γ²K_N) is T-even, so its first-order cross term with W_odd vanishes.
- T-odd parts of V̂ vanish on the product operator.
- The remaining W terms are of dimension 2, hence O(1).
- The cut-off terms of U_ε are supported away from Σ and are exponentially small in the relative trace.

**Scripts re-run** (outputs byte-identical to those shipped)
- fermi_dirac.py: ALL PASS, F0–F9, 3 teeth plus the lift tooth. The only difference is my wrapper's `rc=0` line.
- product_parity.py: identical, ALL PASS.
- Off-default runs, mine:
  - n = 4, 7, 13, 40 at s = 1e-3 and 1e-4 match. At s = 1e-5 the script's `mp.nsum` fails numerically, which is an artefact of the sum, not of the mathematics.
  - Direct summation down to s = 3e-6 gives a remainder of −⅓ − s/30. There is no s^{-1/2} term.
  - P3 tests only the product model, not the curved operator.
- make_payload_r1.py: rc = 0. Its output and all .tex hashes are unchanged.
- `payload_kit.py selftest`: SELFTEST PASS, 23 controls.

**Independent POST** (my own slicing)
- The anchor occurs once, preceded by `CONDITIONAL.\r\n\r\n`.
- INS is `45e4b1b4be31f31aa857b976afe55a9edb02b428`, 9,542 B, with 105 CRLF, 0 bare LF and ASCII only. It equals the LF source in CRLF plus one trailing CRLF.
- POST is `0b817bab2a20e9890cd7a8ee68b052d98a7b6703`, 1,567,594 B, byte-equal to appH-spliced-r1.tex, with the anchor at POST L4168.

**Certificate** (my run): CERT PASS.
- rc = [0,0,0,0]; 0 undefined citations or references; 0 multiply defined; 0 bibtex warnings.
- Overfull hbox: total 0, max 0.000pt; 637 pages.
- git diff --check control: FIRED.

**Literature:** none cited, and no bib change.

## Findings
1. **Severity: minor (required).**
   - *Location:* payload, *The extension*, the display ‖χWw‖ ≤ κδ/(1−κδ)‖K_prod w‖ + C‖w‖ and "For κδ<½".
   - *Finding:* the argument as written ("Lichnerowicz …, so …") proves only √2κδ/(1−κδ), which is less than 1 iff κδ < √2 − 1. The constant κδ/(1−κδ) is exact for umbilic Σ, including the balls, but needs +η in general.
   - *Required action:* use the corrected snippet below, then update F8b and the generator's quote-check backing, and re-certify. No result changes, because δ is free.
2. **Severity: minor (required).**
   - *Location:* payload, *Coefficient of s^{-1}*, "are the standard ones from the local trace ideals of the resolvent and are outlined, not written out, here", and the closer "are outlined, not written out".
   - *Finding:* the manuscript contains no outline beyond that clause. The uniform insertion bounds (Lemma U) for the less-singular extension along the curved family are not off-the-shelf.
   - *Required action:* use the "sketched" wording below. My tier decision: "derivation within the class" with the sketched qualifier in the closer is acceptable, as in the item-274 orbifold precedent. No downgrade is needed.
3. **Severity: note.**
   - *Location:* proposal pack.
   - *Finding:* the pack quotes "257 commands", but the generator prints 259. This affects the proposal prose only.
4. **Severity: note.**
   - *Location:* the item-273 supply.
   - *Finding:* item 273 uses the coefficient "on the nonconstant backgrounds of this class". The payload correctly limits the supply to "at first order about the constant block".
   - *Required action:* the ledger and frontier must keep that qualifier and must not record "item-273 premise supplied" without it.
5. **Severity: note.**
   - *Location:* stale text.
   - *Finding:* the item-275 closer ("not established here"), item 273 L3821 and item 274 L3961–3962 each remain true of their own paragraphs, as in the precedent of review 275. The scalar item 259's O(|ln s|) does not conflict with the Dirac O(1) claim, which rests on the sketched bounds.

## Scope of what is established
- **Exact:**
  - the Fermi-tube identity R1 for every smooth closed Σ in a hyperplane at the constant block, including the extrinsic/half-density cancellation;
  - the T-parity selection rule.
- **Proved, given standard functional analysis:**
  - the product operator;
  - Kato–Rellich for small κδ, with the corrected constant;
  - the gluing lemma, giving existence, independence of the choices and unit speed;
  - the domain equals the frozen less-singular domain at each y.

  So the C9 obstruction does not arise for curved closed ∂D at the constant block.
- **Derived within the class, with sketched trace-norm estimates:**
  - R3, with no s^{-1/2} term (the parity part is exact) and an O(1) remainder;
  - R4 for the transition matrix and L = 1 − 2N̂N̂ᵀ, with constant proper-time limits.
- **Classification and status.** PROGRAMME-CONDITIONAL (ass:dictionary, ass:emergent-op, ass:lorentzian). Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change, and no milestone: this is a sub-premise, not the stationarity step.
- **Not established:**
  - nonconstant backgrounds at finite amplitude (what item 273 ultimately uses);
  - second order and the s⁰ terms;
  - the Dirac s^{-1/2} kink coefficient;
  - P, or L₀ with a jump;
  - edge modes and Moyal corrections;
  - matrix-state selection;
  - deriving ass:EE.
- **Remaining avenues, ranked:**
  1. Finite-amplitude nonconstant backgrounds for the item-273 class. The R1/R2 machinery with the item-275 straightening is the natural route.
  2. The Dirac kink coefficient c_{-1/2} for L = 1 − 2N̂N̂ᵀ, using the product reduction.
  3. Writing out Lemma U in full, which would remove "sketched".
  4. Matrix-state selection, gated by A.
  5. Second order and s⁰.
  6. P, or L₀ with a jump.

## Recommended disposition
Revise, with the two minor wording changes only. Then re-run make_payload, the quote-check (with the new κδ backing) and the certificate, and resubmit with new INS and POST hashes. After a clean r2 check, integrate as ordinal 191: a pure insertion before `\paragraph{The interface-deformed cone operator (model classification; not closure).}`, with PRE `0c4fe5b56f89299d0db2ec70bf1366f1cf1bf086`, bib untouched, and `build_check.py` afterwards. Hashes: C:\Users\redgi\Projects\namcg-lab@gpu\proposals\277-b-dirac-curved-boundary\payload_r1_crlf.tex is superseded by the r2 payload.

## Corrected snippet
No extra assumptions.

Replace
```latex
\(\lVert\nabla w\rVert\le\lVert K_\Sigma w\rVert+c_\Sigma\lVert w\rVert\), so for a cut-off \(\chi(\lvert u\rvert)\)
supported in the tube
\[
  \lVert\chi Ww\rVert\le\frac{\kappa\delta}{1-\kappa\delta}\,\lVert K_{\mathrm{prod}}w\rVert+C\lVert w\rVert .
\]
For \(\kappa\delta<\tfrac12\) the relative bound is less than one, and by the Kato--Rellich theorem
```
with
```latex
\(\lVert\nabla w\rVert\le\lVert K_\Sigma w\rVert+c_\Sigma\lVert w\rVert\), and
\(\lvert\gamma^\alpha X_\alpha\rvert\le\sqrt2\,\lvert X\rvert\) pointwise, so for a cut-off \(\chi(\lvert u\rvert)\)
supported in the tube
\[
  \lVert\chi Ww\rVert\le\frac{\sqrt2\,\kappa\delta}{1-\kappa\delta}\,\lVert K_{\mathrm{prod}}w\rVert+C\lVert w\rVert .
\]
For \(\kappa\delta<\sqrt2-1\) the relative bound is less than one, and by the Kato--Rellich theorem
```

Replace `phase; the trace-norm estimates are the standard ones from the local trace ideals of the resolvent and are outlined, not written out, here.` with
```latex
phase; the trace-norm estimates, from finite propagation speed and the local trace ideals of the resolvent, are only
sketched here.
```

In the closer, replace `of the remainders of the Duhamel expansion are outlined, not written out.` with `of the remainders of the Duhamel expansion are sketched, not written out.`

Reflow the lines as needed and re-check the margin with the certificate.
