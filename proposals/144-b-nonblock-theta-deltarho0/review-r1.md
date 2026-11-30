VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 1/1

## Verdict
The class identities, the reflection conditions and the lemma that d alpha must be constant all check out, both by my own derivation and by re-running the scripts at other parameter values. Two things must change before integration: the payload has a corrupted formula (`\delta\rho` renders as "δho"), and it overstates what the failure of the reflection P shows. P-invariance is a sufficient condition for a density matrix, not a necessary one, and the connection-sector conclusion has to be restated in those terms.

## Source reading
Digest + targeted reads. `make_digest --check` printed DIGEST CURRENT; that is weak evidence on this dirty tree, so I read the working-tree files directly. I re-hashed the live appH: `3322fef563f10700472eb1b744383a8a743b02b5`, 946040 B. That matches PRE, so chain 143 has not integrated yet.

Read in full:
- appH L174-323: the B ledger, the Missing step, the first-law, replica, cone, normalisation, gauge and fermionic paragraphs.
- appH L600-688: the end of the replica paragraphs, the 139 paragraph, the 141 paragraph, the anchor paragraph, and the spliced region L662-688.
- ch17 L118-138 (Problem B) and L666-678 (gating).
- The adversary report `reports/adversary/adversary-P-20261129-1605.md`, chain 3 (B1-B3 read, B4 from the proposal's quotation).
- frontier.yaml, edges `B.radial-log-term` and `B.nonblock-theta-deltarho0`.
- The SME scout, grepped only.

No definition, assumption, scope or status passage changes, and ordinal 69/70 is not a 5th item, so no full scan is required and none is claimed. No files were unreadable.

## Claim under review
In the Poisson limit, at Gaussian order with n_D = 0, take first order about a constant block Theta-bar with omega = omega-bar + eps d alpha and alpha invariant under the (x1,x2) rotation. The claims are:
- (1) The nonconstant delta rho = 0 directions are non-block and give a traceless delta G, and A_G(Sigma) = ∫(Theta^34)^-2 exactly, with first-order density change -2 delta omega_34/theta_2.
- (2) P-invariance of the scalar operator is equivalent to two linear PDEs. These admit nonconstant area changes with nonzero Weyl tensor. Adding P-invariance of the connection coupling forces d alpha to be constant.
- (3) Conditionally, the scalar sector has entropy N_s Lambda^2 A_G/48pi, which responds to nonconstant area changes.
- (4) The connection sector is obstructed. The coincidence with the sector that carries c_A - c_T = 4 is recorded and not explained.

Original target is Problem B. Ledger, verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived." ch17: "CRITICAL PATH; OPEN." The current critical path is A, B, C, D1, E, F, G-derived and N. B is DERIVED only after A (ch17 L673-676), because the chart wedge uses ass:dictionary.

## Checks performed

**Hand re-derivations (direct verification)**
- delta Pf omega = omega-bar_12 delta omega_34 + omega-bar_34 delta omega_12 = -(theta1 delta omega_12 + theta2 delta omega_34)/(theta1 theta2). Since det(Theta^T Theta) = Pf^-4, sqrt G = rho^2, so delta rho = 0 forces delta G to be traceless.
- In the block class, closedness makes delta omega_12 depend on (x1,x2) only and delta omega_34 on (x3,x4) only. delta rho = 0 then forces both to be constant, so the non-block claim holds even without rotation invariance.
- On Sigma, a rotation-fixed vector Theta^{.beta}(0) must vanish. So G^-1 is block diagonal there with parallel block (Theta^34)^2 I.
- delta Theta^34 = theta2^2 delta omega_34, which gives the density change -2 delta omega_34/theta2.
- Metric conditions. With Theta-bar_{12-block} = theta1 J2 and Jx = -J2 x, I get delta G^-1_mixed ∝ x[theta1 J2^T u - theta2 v]^T + (J2 x)[theta1 J2^T v + theta2 u]^T, where u_beta = 2 d_s B_beta - d_beta C and v_beta = d_beta A. Since J2 P2 = -P2 J2, P-invariance is equivalent to theta1 J2^T v + theta2 u = 0. That is exactly the two displayed PDEs, signs included. The diagonal blocks are scalar times identity, so they are automatically invariant.
- Coupling conditions. Theta-bar^{ac} d_a Theta1^{nu mu}:
  - For c in {3,4} and nu mu = 12, the component is even, but P needs it odd. So d_beta d_s(sA) = 0, and regularity gives d_beta A = 0.
  - For c in {1,2} and nu mu = 34, the term ∝ (J2^T x)_c d_s curl B has the wrong parity, so d_s curl B = 0.
  - The r^2 versus (x3,x4) separation and the regularity step at r = 0 are correct, and the converse holds. The lemma is verified.

**Scripts**
- `sym_nonblock_r1.py 3` reproduced the recorded output byte for byte (ALL PASS, about 28 s).
- My scratch copy with (theta1, theta2) = (3,-7/5), (-1,-2), (7,1/2), (1,3) gave ALL PASS at degree 3. At degree 2, all V2 checks pass but V4 (nonzero Weyl) FAILS. The Weyl claim therefore needs degree ≥ 3, which the payload states.
- V4 at (5/2,1/7), degree 3: PASS. Note that the shipped V4 runs at (1,3) only.
- My own `gk_check.py` (scratch) found:
  - V0 holds for a general non-radial even f, and fails for a non-even control.
  - A non-polynomial profile that satisfies the metric PDEs gives zero metric difference.
  - The sign-flipped control is nonzero, so the check has teeth.
  - The connection coupling fails for that profile, as the lemma predicts.
- `rp_check_r1.py` reproduced. I confirmed by hand that, at x4 = ±1, M = [[1/8,1/4],[1/4,1/8]], with eigenvalues 0.375 and -0.125.

**Mechanics**
- `payload_kit selftest`: PASS.
- Generator re-run: PRE, INS `e21756739e4a…`/5267 B and POST `99acd95bfdad…`/951307 B all match. SLICE-CHECK OK, and the anchor occurs exactly once.
- The cert reproduced: rc = [0,0,0,0], 0 undefined, 0 Overfull, both of the pack's probes = 1. My run printed CERT FAIL only because of an extra probe I added (`\delta`, which cannot match PDF text). The pack's own probes pass.
- ass:EE is defined once, in ch06. There is no process language, no new label and no new citation.

**Adversary answers**
- B1-B4 are answered adequately.
- The switch away from `B.radial-log-term` is justified. The adversary's B1/B2 show that its output would be the F1/F0^3 jet of the already integrated sigma_per, at the wrong order, for a variation that does not hold the volume fixed.
- Not having read the SME scout does not change the verdict. Its relevant line (L142, "rotation covariance plus reflection positivity … would make the wedge modular flow a rotation") is the premise used here.

## Findings

**1. Blocking: corrupted formula in the payload.**
- Location: `payload_src_r1.tex` L19-20; also in `insert-r1.tex` and the spliced appH at L682-683.
- Finding: the bytes are `\(\delta` CRLF `ho=0\)`. The backslash-r was eaten into a line break, so the text renders "δho = 0" instead of δρ = 0.
- Reason: the manuscript formula is wrong. None of the guards or probes catch it, because the result is valid TeX.
- Required action: restore `\(\delta\rho=0\)` on one line and regenerate insert, splice and cert. A tooling note for the orchestrator, not a defect of this proposal: a "line starting with a broken command tail" guard would have fired here.

**2. Major: the payload treats P-invariance as necessary.**
- Location: payload ¶2, first sentence ("otherwise it is the transition matrix"); ¶3, the connection-sector sentence ("make the half-plane integral a transition matrix, so … not obtained from a density matrix"); proposal Result 2 ("only if").
- Finding: P-invariance is sufficient, not necessary. The state of the 141 paragraph is Psi_-, the state prepared by the half-space x2 < 0, and its reduced density matrix always exists: it is the integral over the lower half-space glued to its P-image. The half-plane integral equals that density matrix when Psi_+ = Psi_-. P-invariance guarantees this, and so would weaker conditions, such as invariance up to a transformation of the upper half-space that fixes the slice pointwise, which are not examined.
- Reason: what the lemma actually rules out is this. The density matrix of the state is given by a rotation-invariant integral on this chart if and only if the coefficients are P-invariant. That follows because a rotation-invariant doubled background agrees with the rotation-invariant original on the lower half, so it must equal the original. So the obstruction concerns the geometric modular flow and the fixed-state replica derivation of the 141 argument, not whether a density matrix exists. As written, the text claims more than is shown.
- Reframed this way, the scalar result gets stronger. At Gaussian order, with Phi-a mixing excluded as at L311, the true reduced state factorises, and its scalar factor is the rotation-invariant integral.
- Required action: use the replacement sentences in the Corrected snippet below. In the hypothesis list (h4) and the proposal text, call P "the sufficient criterion used".

**3. Minor: notation clash.**
- Location: payload ¶1.
- Finding: `\alpha=1` (the gauge parameter) and the 1-form `\alpha` appear in the same paragraph. The symbols A and C are also close to A_G, c_A and the A = 1/(12pi) of L286.
- Required action: rename the 1-form to a symbol not used in sec:status-B (for example `\lambda`), or write "the gauge parameter 1" explicitly.

**4. Minor: evidence parenthetical claims more than the scripts ran.**
- Location: payload ¶2 parenthetical ("degrees three and four, five pairs").
- Finding: the shipped script checks the Weyl tensor only at (1,3). I added (5/2,1/7). At degree 2 the check fails.
- Required action: tie the "five pairs" to the area-density statement, and give the Weyl evidence separately, for example "nonzero linearised Weyl tensor at two pairs, degree three".

**5. Minor: scalar-sector directions not qualified.**
- Location: payload ¶3, first sentence.
- Finding: "applies to nonconstant directions with δρ=0" reads as all such directions.
- Required action: insert "that satisfy the two conditions above".

**6. Minor: composite-reflection check covers the wrong alternatives.**
- Location: proposal (h4) and rp_check.
- Finding: Q (rotation by pi in (x2,x4)) moves the slice, so its failure of reflection positivity is expected and says nothing about the relevant relaxation, which is transformations fixing the slice pointwise (Finding 2). This is not a payload defect, because the payload does not claim it.
- Required action: record this in the fork list.

## Scope of what is established
- **Established identities.** The parametrisation (within the stated smoothness class), the delta omega components, delta rho, tracelessness, the non-block necessity, A_G = ∫(Theta^34)^-2 on Sigma, the first-order area density, the two metric P-conditions, the two coupling conditions, and the lemma that, about constant Theta-bar at first order, full P-invariance plus delta rho = 0 leaves only the constant relative block rescaling.
- **Exact computations.** Metric-only solutions exist with nonconstant area density and nonzero linearised Weyl tensor (degree ≥ 3).
- **Conditional (PROGRAMME-CONDITIONAL).** The scalar-sector fixed-state replica and the response N_s Lambda^2 delta A_G/48pi along non-conformal, fixed-volume-density directions. The conditions are:
  - the Poisson limit and Gaussian order;
  - the 141 angular-quantisation argument;
  - sector-wise factorisation, with Phi-a mixing excluded;
  - ass:dictionary for the wedge and ass:emergent-op for G.

  For scalar content G_T = G_A already holds, so this contributes nothing to the gap.
- **Bounded obstruction (after the Finding 2 correction).** The 141 argument does not give the connection sector's modular flow along these directions, within the class: (h1) first order, (h2) constant Theta-bar, (h3) rotation covariance, (h4) P as the criterion used, (h5) the fixed matrix index, (h6) Poisson/Gaussian order, (h7) n_D = 0. The coincidence with the rho^2 X sector that carries c_A - c_T = 4 is a record, not an explanation.
- **Not established.** Stationarity, ass:EE, G_T = G_A for the model, the map g^(0) -> g, and anything after A. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change.
- **Open avenues, ranked by what I judge most promising.**
  1. Relax (h4): equality Psi_+ = Psi_- for the connection sector up to a transformation of the upper half-space that fixes the slice pointwise, or equivalently compare the Dirichlet-to-Neumann data of the two half-spaces. This is the direct test of whether the obstruction is real or only a weakness of the criterion.
  2. Relax (h5): the researcher's local index rotation S(x), adjacent to Problem D.
  3. Relax (h2): a nonconstant rotation-invariant background.
  4. Relax (h1): second order, or exact Pf-preserving profiles.
  5. Dirac fields and Moyal order.
  6. Last, the P-doubled density matrix of the connection sector, read directly through its non-geometric modular flow.

## Recommended disposition
Revise. Fix Finding 1 (blocking) and Finding 2 (major), apply Findings 3-5, regenerate the insert, splice and cert, and re-pin PRE if chain 143 lands first. Once those changes are made, the result is a sound, modest bounded package and can be integrated.

## Corrected snippet
No new physics or assumptions; this uses only the lemma plus the standard gluing for the state Psi_-.
- In ¶3 replace `\(\delta`⏎`ho=0\)` with `\(\delta\rho=0\)`.
- Replace the first sentence of ¶2 with:
```latex
\emph{Reflection of the slice.} The reduced density matrix of the state prepared by the half-space \(x^2<0\) is the Gaussian integral over that half-space glued to its image under the reflection \(P\colon x^2\mapsto-x^2\) of the chart and the matrix index. When the Euclidean action is invariant under \(P\) this is the half-plane integral on the background itself; otherwise the half-plane integral is the transition matrix between the states prepared on the two half-spaces, and invariance up to transformations of a half-space that fix the slice pointwise is not examined.
```
- Replace the connection-sector sentence of ¶3 with:
```latex
For the connection sector the same directions break the invariance under \(P\), so its reduced density matrix is the integral over the background doubled by \(P\), which is invariant under the rotation only if the action is invariant under \(P\); in this class the argument of the preceding paragraph therefore does not give its modular flow or its area response along nonconstant directions with \(\delta\rho=0\).
```
- In ¶3's first sentence, after "nonconstant directions with \(\delta\rho=0\)", insert "that satisfy the two conditions above".

Relevant files:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\144-b-nonblock-theta-deltarho0\payload_src_r1.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\144-b-nonblock-theta-deltarho0\insert-r1.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\144-b-nonblock-theta-deltarho0\sym_nonblock_r1.py
- C:\Users\redgi\AppData\Local\Temp\claude\e183f96696156b12\85305feb-23dc-4881-b6d7-983e17b6e62d\scratchpad\gk_check.py
- C:\Users\redgi\AppData\Local\Temp\claude\e183f96696156b12\85305feb-23dc-4881-b6d7-983e17b6e62d\scratchpad\sym_off.py
