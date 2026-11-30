VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: first | OPEN: 0/2

## Verdict
The central first-order result (Lemma 2) is correct, the mechanics pass, and the (h4) obstruction is correct within its class. Two major defects must be fixed before integration. First, the payload defines ρ_D with a pairing that conflicts with integrated text. Second, one conclusion sentence presents a non-exhaustive list of loopholes as exhaustive.

## Source reading
- **Mode:** targeted reads of the live working-tree files. This was not a full scan, and I did not rely on the digest.
- **Digest:** `make_digest.py --check` prints `DIGEST STALE (head changed)`. `git status` shows `chapters/` and `bib/` clean against HEAD 3c326ea. The live appH hash matches the pin (sha1 eeb15cd337824e578acd750dab6067632c6d3883, 957084 B). The staleness is therefore a HEAD change only, with no content change, so 3(d) does not force a scan. The orchestrator should refresh the digest. Ordinal 71/72 is not a 5th item, and no milestone verdict is issued.
- **appH read in full:** L186-335 (the ledger, Missing step, first law, replica insertion, cone coefficient, contact, normalisation, gauge parameter, fermion paragraphs); L426-455; L531-542; L620-699 (139, 141, 144, Nearest).
- **ch17:** L118-137 and L665-676.
- **Proposal 144:** review-r2 Scope/avenues; proposal-r2 (h1)-(h7).
- **Adversary reports:** adversary-P-20261129-1605 B1-B4; adversary-P-20261129-1258 F1-F7.
- No files were unreadable.

## Claim under review
- **(1) DtN obstruction.** Lemma 1: for Gaussian preparations, "Ψ+ = Ψ− up to a slice-fixing transformation" is the same statement as equality of the Dirichlet-to-Neumann data. Exact data show that for sampled degree-3 directions with δρ=0 both comparisons fail (componentwise, and via P). The odd parts of the coupling are curved.
- **(2) Lemma 2.** The first-order Rényi response of the true (doubled) ρ_D is computed on the identity-glued cover of the constant background. There the antisymmetric coupling drops out at every proper time, and only the P-even part of δG enters. This gives δS_D|_Λ² = (1/48π) Σ w_s tr I_s Λ_s² δA_G along the 144 directions, so c_A − c_T = 4 holds on nonconstant directions.
- **(3) Correction.** One clause of the 144 sentence is corrected.
- **Original target:** review-144-r2 avenue 1 (relax (h4)). This feeds the B Missing step ("establish the area contribution…").
- **Problem B ledger, verbatim:** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **ch17:** "CRITICAL PATH; OPEN." Gating: "A derivation of B or F that still invokes Assumption ass:dictionary is DERIVED only after Problem A is."
- No label change is proposed, and none is warranted.

## Checks performed
**Reproduction pack, re-run.**
- `dtn_r1.py`: 57 PASS, ALL PASS. Output is byte-identical to `dtn_r1.out` (modulo EOL).
- `lattice_replica_r1.py`: 108 PASS, ALL PASS. Output is identical to the recorded file.
- `payload_kit.py selftest`: PASS, 19 controls.
- `make_payload_r1.py`:
  - all guards CLEAN; 24 CTRL-FIRED, 0 DEAD;
  - INS c0e3c7f5… / 6934 B;
  - OLD a7fbb908… / 167 B; NEW ad115f5b… / 214 B;
  - POST 3b800da8… / 964065 B; SLICE-CHECK OK.
  - The first `splice_report` block reports post1 against itself, so it is cosmetic. The authoritative block matches.
- Fresh out-of-repo cert: rc=[0,0,0,0]; 0 undefined and 0 multiply defined references; 0 Overfull boxes (max 0.000pt); 471 pp; probes 1/1; diff-check control FIRED; CERT PASS. Identical to `cert_r1.out`.

**Off-default runs.**
- Lattice with seed 9917, L=4,6, m=0.15,2.2, n=2,4, anisotropy 0.6, holonomy angle π. Every L1/L2/L3 equality held, and the half-turn teeth fired.
- The holonomy "teeth" did not fire at angle π. This is correct, not a defect: rotation by π is −1, which is fibre-scalar, so the drop-out must still hold. The teeth fire only for a genuinely fibre-rotating holonomy, as the Lemma states.

**Independent re-derivation.**
- **Lemma 1, both directions.**
  - (⇐) If S₂ = S₁∘T with T linear, invertible and the identity on slice data, then the minimum over fields with data f is unchanged, and the Jacobian is constant.
  - (⇒) If Q₁ = Q₂, split a = u_f + a₀ with a₀ zero on the slice. Then T(u_f^{(2)} + a₀) = u_f^{(1)} + (O₁^D)^{-1/2}(O₂^D)^{1/2}a₀ intertwines the two actions and fixes the slice. T is in general nonlocal.
  - Ray equality with Q(0)=0 gives Q₁ = Q₂.
  - The first-order formula δQ = ∫δL(u_f,u_g) follows from stationarity at fixed data. All of this is correct.
- **D1 prediction.** By hand, Q₀(Mf,g)+Q₀(f,Mg) with M|slice = M₁y_j: the derivative terms on ĝ cancel by antisymmetry of M₁, leaving i(θ₁²/2)M₁∂K/∂k_j. This matches the script's `pred`, so it is a genuine check of the Fourier normal form.
- **Inequality verdicts.** D_OS ≠ 0 and D_plain ≠ 0 need only one exact nonzero witness each, which the run supplies. The local-rotation exclusion is also correct. A first-order fibre rotation shifts the one-form A_a = (c/2)Ḡ_ab N^b by dM. Nonzero linearised curvature therefore excludes it.
- **Lemma 2.**
  - Tr ρ_D^n = Z_n[doubled]/Z₁[doubled]^n holds by the definition of the matrix trace. Integer-n gluing is the identity, and no P-invariance of the original action is needed: the doubled data are reflection-symmetric by construction.
  - At ε=0 the doubled operator is Box⊗1 with identity gluing. So e^{-sO₀,n} = k_s^{(n)}⊗1, and Tr(N^b∂_b e^{-sO}) = ∫tr(N^b)∂_b k_s = 0 for every s.
  - The slice discontinuity of the doubled coupling produces no δ(x²) term, because a^n a^m is symmetric and N is antisymmetric.
  - The joint-P doubling (b = F a∘P on H₊, identity gluing) gives the same zero.
  - This is first order in ε only, at all cutoff orders. The payload claims no more than that.
- **Half-turn step.** R_π commutes with P, δG is R-covariant (144), and sgn(−x²) is R_π-odd, so the odd term integrates to zero on the R_π-invariant cover.
  - On Σ, rotation covariance at the fixed plane forces δG^{12} = 0 and δG^{iβ} = 0. Hence δG_even|_Σ = δG|_Σ in all components, which is slightly stronger than the proposal needs.
  - δG_even is smooth and rotation-covariant, so the flat-cone term applies and the display follows.

**Consistency test I added.** It underlies Finding 1. I used the proposal's own `first_order`, `normal_form`, `diff_forms` and `oddA` on the 141 radial block direction (ϖ with A = r², B = C = 0, so δω₁₂ = 4r²), at (θ₁,θ₂) = (1,3),(1,1) and c = −2, 1:
- D_OS = 0;
- D_plain ≠ 0 (e.g. −32i/25);
- the chart-only odd part is nonzero and curved, while the joint-P odd part is zero.

**Mechanics.**
- The insert equals `payload_src_r1.tex` after LF→CRLF.
- Bytes: ASCII; no control bytes, lone CR or lone LF.
- Backslash survival, checked with my own token census: `\rho` ×6 and `\delta` ×11, all intact. No bare command words; the only "tr" hit is inside `\operatorname{tr}`.
- One closer ("Problem~B remains open and PROGRAMME CONDITIONAL.").
- No process language, new labels or citations. The three `\ref` targets exist (cert: 0 undefined).
- The anchor occurs exactly once, and so does the OLD clause.
- No label or status change.
- Adversary B1-B4 and F1-F7: the proposal's answers are adequate. B3 is handled by excluding edge data explicitly. F1 is consistent: the first-order output is the evaluated δ⟨K₀⟩ of the doubled state, with no δK term.

## Findings
1. **Severity: major. Location:** payload, "First-order area response", first sentence ("Let ρ_D be … glued to its image under the reflection of the chart, the components a^μ identified across the slice"); proposal "Which criterion defines rho_D. The plain one".
   - **Finding:** the payload defines ρ_D with the componentwise (chart-only) reflection. Integrated text uses P of the chart and the matrix index:
     - 144 L687: "glued to its image under the reflection P … of the chart and the matrix index";
     - 141 L656-658: f even in x² "so that the reduced state … is a density matrix", and ρ_D ∝ e^{−2πK} for the connection sector.
   - **Reason:** under the componentwise pairing, the 141 radial block class itself has D_plain ≠ 0, while D_OS = 0 (my check above, with the proposal's own machinery). Adopting the payload's definition would therefore make the integrated 141 connection-sector statement false. That would be a prior-claim error the proposal neither notices nor records.
   - Under the joint-P reflection, which a matrix index that continues to the Lorentzian time component under ass:lorentzian calls for, 141 and 144 stay consistent. The indefiniteness on F-odd states is then the usual Feynman-gauge indefiniteness, not a reason to discard the pairing.
   - Lemma 2's result is the same for both pairings, so nothing essential depends on the choice.
   - **Required action (RESEARCHER-DECISION).** Options:
     - **(a), recommended:** define ρ_D with the P of the preceding paragraph, and report the componentwise reflection as the alternative with the same first-order result.
     - **(c):** state the result for both reflections without designating either as "the" density matrix.
     - **(b):** keep the componentwise pairing as defining. Then a separate correction of 141 must be filed, which would be a PRIOR-CLAIM-ERROR (M3). This is not recommended.
   - Also drop the proposal-level assertion that the 144 phrase "doubled by P" "describes the twisted pairing" for a^μ.
2. **Severity: major. Location:** payload, "A contribution to c_A−c_T from the state therefore requires one of the ingredients excluded here: [four items]."
   - **Finding:** this is overclaimed as an exhaustive list. The excluded set in the payload's own scope sentence is larger: Moyal corrections, the measure of the matrix integral and Dirac fields (whose antiperiodic gluing already shifts the gap to 4−n_D). Also, for α≠1 the kernel of O_κ is not fibre-diagonal even on constant Θ̄.
   - **Required action:** make the list non-exhaustive (snippet below).
3. **Severity: minor. Location:** "for every rotation-invariant ϖ and every sector".
   - **Finding:** the operators, scripts and setting are for δρ=0 (ρ̄ factored out). The δρ≠0 extension (fibre-scalar ∂lnρ connection and endomorphism) is plausible but was not checked.
   - **Required action:** write "for every rotation-invariant ϖ with δρ=0 and every sector".
4. **Severity: minor. Location:** lattice parenthetical "the factor four".
   - **Finding:** the lattice has a two-component fibre, so it confirms connection = 2 × scalar.
   - **Required action:** say "the factor given by the dimension of the fibre".
5. **Severity: minor. Location:** "A linear change of the fields of a half-space that is the identity on the slice leaves Q unchanged".
   - **Required action:** write "An invertible linear change of the fields of a half-space that is the identity on the slice leaves Q unchanged when the action is composed with it".
6. **Severity: minor (judgement). Location:** Change 2, the 144 clause.
   - **Finding:** the 144 premise in the 141 nonradial step ("so that the reduced state … is a density matrix") does fail for the connection sector on these directions. On a literal reading the clause "the argument … does not give … its area response" is therefore defensible. It is, however, more pessimistic than warranted: the first-order area response needs only the ε=0 cover. I judge this a scope correction, not a false implication of a merged result, so I raise no PRIOR-CLAIM-ERROR and no M3. No integrated positive result, number or status depended on the clause.
   - **Required action:** none beyond the proposed replacement. It is accurate and minimal, and remains consistent with option (a) of Finding 1.

## Scope of what is established
- **Established (exact):**
  - Lemma 1;
  - the first-order DtN formula;
  - D0, D1 and D5;
  - for the sampled degree-3 δρ=0 directions with nonconstant area density, Ψ+ ≠ Ψ− under both reflections, with no local fibre rotation relating them;
  - the dϖ-linear direction is slice-gauge under the componentwise reflection and not under P;
  - the fibre-trace drop-out of the antisymmetric coupling on any identity-glued (or fibre-scalar-holonomy) cover at ε=0, at every proper time;
  - the half-turn reduction to δG_even, and δG_even|_Σ = δG|_Σ.
- **Conditional (PROGRAMME-CONDITIONAL):** the Λ² formula and c_A = N_tot/6 on nonconstant δρ=0 directions, hence c_A − c_T = 4 there. Conditions:
  - Poisson limit, Gaussian order, first order about constant Θ̄;
  - α=1, n_D=0;
  - Dirichlet data with no edge sector;
  - flat-cone term with continuation in n;
  - ass:dictionary for the chart wedge and ass:emergent-op for G.
- **DERIVED:** gated on Problem A (ch17).
- **Bounded no-go:** for this class and the first-order Λ² area term, the state does not supply −4κ_X.
- **Not established:** stationarity, ass:EE, G_T = G_A, the map g^(0)→g, the modular flow of ρ_D, and second order.
- **Problem B status:** stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.
- **Open avenues after the no-go, ranked:**
  1. Relax (H2): a nonconstant rotation-invariant background, e.g. the 141 radial F. There the ε=0 connection kernel is not fibre-diagonal, so the coupling can enter at first order. This is positive-aimed and concrete, and lattice L1 teeth show it is nonzero in principle.
  2. Relax (H8): the edge sector of the symplectic gauge sector defined relationally at Σ. This must respect adversary B3 and import no abelian Donnelly-Wall value.
  3. Relax (H1): second order, where δK and the DtN difference first enter. Compare with c_T, which is itself a second-order form.
  4. Relax (H7): Dirac fields with spin gluing. This is a fibre-rotating gluing.
  5. Relax (H9): α≠1. The kernel is not fibre-diagonal even on constant Θ̄, but the gap is α-independent in the tested range (L330), so this is low priority.
  6. Moyal order.
- Per the derivation-first rule and ch17 gating, Problem A remains the upstream gate for DERIVED.

## Recommended disposition
Revise. Apply Findings 1-5 (Finding 1 by option (a) or (c)), regenerate INS/POST, and re-run the cert. Re-pin on the live appH if chain 145 lands first. Then return the package for a short r2 check.

## Corrected snippet
These edits need no new physics or assumptions. Option (a) for Finding 1:

```latex
\emph{First-order area response.} Let \(\rho_D\) be the reduced density matrix of the state prepared by \(H_-\), with the reflection \(P\) of the preceding paragraph: the integral over \(H_-\) glued to its image under \(P\). Then \(\operatorname{Tr}\rho_D^n\) is ...
```

Further replacements:
- Replace "The same holds for the gluing twisted by the reflection of the matrix index, which is diagonal in the fibre, and for" with "The same holds for the reflection of the chart alone, with the components \(a^\mu\) identified across the slice, and for".
- Finding 2: replace the sentence with: "A contribution to \(c_A-c_T\) from the state therefore requires an ingredient outside this class, for instance a gluing that rotates the fibre, edge data of the gauge sector at \(\Sigma\), an unperturbed operator whose heat kernel is not diagonal in the fibre (nonconstant backgrounds, or \(\alpha\neq1\)), second order in \(\varepsilon\), Moyal corrections or the measure of the matrix integral."
- Finding 3: "for every rotation-invariant \(\varpi\) with \(\delta\rho=0\) and every sector".
- Finding 4: "the factor given by the dimension of the fibre".
- Finding 5: "An invertible linear change of the fields of a half-space that is the identity on the slice leaves \(Q\) unchanged when the action is composed with it".

Relevant files:
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\146-b-h4-psi-dtn\payload_src_r1.tex`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\146-b-h4-psi-dtn\dtn_r1.py`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\146-b-h4-psi-dtn\make_payload_r1.py`
- `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex` (L656-658, L687, L694)
