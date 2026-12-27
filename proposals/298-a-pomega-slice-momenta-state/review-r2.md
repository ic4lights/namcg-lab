VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
The r2 package closes all six r1 findings correctly, and the mathematics, reproduction, splice and certificate all check out. Two small wording defects in the new text should be fixed before integration: σ is used with two meanings inside one paragraph, and x² is called "time" without the "Euclidean" qualifier. Each fix is a verbatim snippet and needs no new mathematics.

## Source reading
Full scan: passes 1-5 attested (scratch/gk298), 27 files carried forward from gk294 at identical hashes.
- appH lines 1-10128 were read in full by passes 1-4. ch17 and ch18 were read in full by pass 5. Every pass re-hashed the manifest, 30/30 OK before and after.
- appH in the live tree is 3bc5e5b6051d0c31bf5d5f2076e27388fffc354c / 1690206, which equals PRE. The tree is dirty only because items 209-211 are integrated but not yet committed, as expected.
- In this pass I re-read the r2 payload source in full (48 lines), appH L2612-2630 (Weyl calculus item (ii)), L2786-2853 (item 211), and L13-18 (the ledger label for Problem A).
- No files were unreadable.

## Claim under review
The claim is about the slice, the canonical momenta and the state on the range of P_ω at first order.
- (i) Exact line identities [J₂, Ṗ_ω] = −b₂Ξ_κ and (d/dε)[J^X₂, P_ω] = Ξ_u. The criterion for commuting with J^X₂ is ζ² = b₂ r_b, with its Poisson form.
- (ii) For b₂ = 0: an exact quasi-free (CCR) construction of α_ε(A^J_R) on Π, its symplectic complement, and an exact split of the first-order change into a state part and a cut part.
- (iii) For b₂ ≠ 0: a support obstruction for differentiable hypersurface slices, and P-inertness of the flow part, conditional on the stated hypotheses.

Original target (ch17, Problem A item of sec:ch17-done): derive ass:dictionary, or re-derive the other chains without it. This payload is a route-(b) sub-step. Problem A, verbatim from the ledger (appH L16-17): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

## Checks performed
**Protocol 5 revision check**
- I ran my own character-level diff of payload_src r1 (96e6e611…/8480) against r2 (04c107a3…/8768).
- The only changes are F1-F5 verbatim and F6. F6 renames v→u and r→r_b at all seven sites listed in diff_r1_r2.txt.
- Nothing else in the payload changed. The markdown latex block equals the r2 source. Backslashes are 588 in both the source and INS, so no escapes were lost.

**Re-verification of each r1 finding**
- F1, now correct. If Ξ acts at fixed x², it commutes with J₂, since J₂ is multiplication by y₂. Ξ_h with q₁ = 0 (so b₂ = 0) is an instance of this.
- F2, now correctly tiered. The replica traces on the displaced edge are "taken to be" the branched cover integrals. Their equality with pulled-back data on the fixed cover is exact.
- F3, correct. With h̄ frozen on Π, the weight is cos(q_J·y_J − q₂b₂/2), which equals cos(q·y) only where the midpoint lies on Π.
- F4, correct. The closing sentence now inherits B's hypotheses for the L_UV² term, matching the 211 closer at L2849.
- F5, correct. The support statement is now about distributions.
- F6, correct. r_b equals ±211's r according to segment orientation, and u no longer collides with 210's v = ±b.

**Pass 2 F8(a)**
- In 211 (iii) (L2803-2812), q₁ = 0 enters only to give b₂ = 0. The argument uses only three things:
  - the Taylor expansion of the shifts, which holds for any b;
  - ∂ω ∥ n on ∂R, so that 2h̄ b·n = cos(q·z)(ζ·n) + O(|b|²), where n has no x² component and therefore b·n = b_J·n;
  - x²-independence of the tangential flow data.
- q·b = 0 holds identically because b = ½Θq and Θ is antisymmetric.
- Applying 211 (iii) to the tangential part 2h̄(b − b₂e₂) is therefore legitimate. The normal part 2h̄b₂∂₂ is handled separately by P-parity: δg₂ⱼ = G₂₂∂ⱼV² is odd under P and div is unchanged.
- At first order the two parts add.

**Pass 2 F8(b), sign of the graph function**
- With [x^μ, G] = iθ^{μα}∂_αG, the conjugated coordinate is e^{iεG}xe^{−iεG} = x + iε[G, x] = x + εθ₀∂G.
- So its old-calculus symbol is y + εθ₀∂G. This agrees with L2622, since X then has the new symbol y′ + εθ₀(A − ∂G).
- The new slice x′² = 0 is therefore y² = −ε(θ₀∂G)², so σ = −(θ₀∂G)². The sign is verified.
- The conclusion holds for every graph function, so it does not depend on this sign.

**Generator, kit and splice**
- `make_payload_r2.py` was re-run with rc 0. Its output, EOL-normalised, is identical to make_payload_r2.out, and all controls fired.
- `payload_kit selftest`: SELFTEST PASS (23 positive controls).
- Independent splice, with the full anchor at count 1:
  - PRE: 3bc5e5b6051d0c31bf5d5f2076e27388fffc354c / 1690206.
  - INS: b8a094acb8592b08022b8946412c747276a83d4e / 8818. It has 49 CRLF, no bare LF or CR, is ASCII, has no BOM, and ends CRLF CRLF.
  - POST: adf257f5dc69c9f31a2ed87486ab51e5bb4ec073 / 1699024. The spliced-r2 file equals POST byte for byte.
  - The anchor is preceded by the 211 closer "…close nothing in Problem~A.\r\n\r\n".

**Certificate** (out-of-repo, in my scratchpad)
- Run sequence rc = [0,0,0,0].
- 0 undefined citations or references, 0 multiply defined.
- Overfull \hbox: 0 in total, 0 above 2pt.
- 678 pages. Each of the two probes matched once.
- `diff --check` rc 0, with the control fired. CERT PASS.

**Labels and citations**: sec:status-B and ass:emergent-op exist. The payload adds no new labels and no citations.

## Findings
**G1.** Severity: minor (notation, required before integration).
- Location: payload (ii), the symplectic form σ, and payload (iii), the graph function σ(y_J).
- Finding: r2's F6 renamed only v and r. σ still carries two meanings in the same paragraph. In item (iii), whose argument is the P-parity of the pulled-back cover data, it also meets B's cover datum σ = ln(ρ/√G) (L3505, L3759). In addition, "(θ₀∂G)²" can be read as a square rather than a component. This is pass 1 F3 / pass 2 F4.
- Reason: both meanings are new to this payload. The fix is mechanical.
- Required action: apply snippets 2 and 3 below. \gamma is unused in the payload and in appH L2590-3900.

**G2.** Severity: minor (tier, required before integration).
- Location: payload (i), heading "The time coordinate and the cut."
- Finding: B takes x² as the *Euclidean* time (L3625), and every B reading of Π as a time slice rests on ass:lorentzian. The bare word "time" drifts from that. This is pass 2 F5.
- Required action: apply snippet 1 below.

**Scope, pass 5 P5-3.** The payload's L_UV² statement in (iii) inherits B's open hypotheses. The closer records this through F4, and the scope section below states it. No text action is needed.

All other scan findings are pre-existing or cross-reference-only. They are listed below as batched follow-ups and are not blocking.

## Scope of what is established
**Exact**
- (i): the line identities, the criterion ζ² = b₂r_b with its Poisson form, and the conjugation formula for J^X₂.
- (ii): for b₂ = 0 (one Fourier mode, first order), the slice Π, the CCR automorphism α_ε, the algebra α_ε(A^J_R) for the auxiliary projection P̂_ε, whose derivative is T_w with w cut off near tangency, its symplectic complement, the restricted covariances, and the exact split into state and cut changes for functionals differentiable at C₀.
- (iii): a kinematic support obstruction in the class (H). The class is: Euclidean section, one mode, b₂ ≠ 0, T_κ ≠ 0, a hypersurface family differentiable in ε with Σ₀ = Π, and regions defined as images of distributions supported on the slice.

**Conditional**
- P-inertness of the flow part requires differentiable replica data and the cover-integral prescription.
- The L_UV² change along the flow holds under B's hypotheses, inherited through 211 (iii). This route-(b) step therefore inherits B's open hypotheses.
- Slice independence across the tuples of the orbit holds at the constant-block state.

**Open**
- The state ω_ε, R_b for b₂ ≠ 0, the tangency points, several modes and higher orders, the centre and gauge-invariant subalgebra, diamonds without ass:emergent-op, and the dictionary.

Problem A remains OPEN, CRITICAL PATH for the matrix-derived label, PROGRAMME CONDITIONAL. No label change is proposed, this is not a breakthrough, and no milestone is triggered. Emergence is intact: the slice is the zero set of a Jordan operator, and G is the effective metric of the constant block.

Relaxations of (H), ranked by promise:
1. A cover-lift prescription for R_b that reduces to 210/211 at b₂ = 0 (the frozen-cone transfer).
2. Constructing the first-order Gaussian state ω_ε to feed the now-isolated state term.
3. A Lorentzian time-slice carrier with |b₂| thickening (gated on E).
4. Centre and Gauss-law covariance of α_ε.
5. Wider classes of Euclidean slices (lowest priority).

## Recommended disposition
Revise (r3) by applying the three snippets below exactly once each, regenerating INS and POST, and re-running the certificate. Integration can then follow without further mathematical review. An r3 check only needs to confirm a diff limited to these replacements, the new hashes, and CERT PASS with 0 Overfull above 2pt.

**Batched follow-ups for the ledger** (none blocking; appH line numbers are PRE, and lines after 2855 shift by +49 after the splice):
1. Optional cross-references to the new paragraph, for the case "first order, b₂ = 0", from paragraphs that remain literally true but would benefit from one:
   - appH L2268, L2473, L2653, L2729, L2783, L2852, L3900-3901, L4346-4347, L4456-4457;
   - G L9168-9175;
   - ch06 L162-164.
   (Pass 1 F1, pass 2 F1/F2, pass 3 F3, pass 4 F3, P5-2.)
2. In 211, V = |b|²Λ²/4 (L2833) sits next to the flow field V = 2h̄b. Rename the former. (Pass 2 F6.)
3. Pre-existing notation overloads, optional disambiguation only (pass 1 F2, pass 2 F7, pass 3 F5, pass 4 F4):
   - Π as projection or momentum (L2552, L9258ff, L9320);
   - κ (L166, L192, L1311, L1925, F section);
   - ε;
   - P (tip operator, reflection, pairings, holonomy at L7555).
4. The per-ray paragraph at L5146-5189 has no closing status sentence. (Pass 2 F9, pre-existing.)
5. Missing blank line before \paragraph at L8021-8022 and L10010-10011. (Pass 4 F5, cosmetic.)
6. ch17 L691-693: "is DERIVED only after Problem A is" should read "…only once Assumption~\ref{ass:dictionary} is itself derived (route (a) of Problem~A)". This is gating and status-passage wording, so it needs author review. (P5-1.)
7. Hard-coded chapter numbers in ch17 (L10, L17, L206, L241-242, L246, L335, L543, L661, L774) and ch18 L10. (P5-4.)
8. ch18 L45-46 states the C item more narrowly than the ch17 target. (P5-5.)
9. Already queued, not recounted here: ch17 L127-128 and L392 (item 208), gk293 P5-9, gk294 F1.
10. No action needed: P1 F4 (L1511-1517 is correctly scoped). Claim (d) corrected the wording of review 295-r2 only; it touches no manuscript text and is not a PRIOR-CLAIM-ERROR.

## Corrected snippet
No extra assumptions are needed. Each snippet applies exactly once to payload_src_appH_r2.tex.

1. Replace:
`(i) \emph{The time coordinate and the cut.}`
with:
`(i) \emph{The Euclidean time and the cut.}`

2. Replace:
`The same holds for every transported slice \(\{x^2=\epsilon\sigma(y_J)\}\)`
with:
`The same holds for every transported slice \(\{x^2=\epsilon\gamma(y_J)\}\)`

3. Replace:
`with \(\sigma=-(\theta_0\partial G)^2\) on \(\Pi\)`
with:
`with \(\gamma=-(\theta_0\partial G)^2\) on \(\Pi\), the index \(2\) denoting the component along \(x^2\)`

Relevant files:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\298-a-pomega-slice-momenta-state\payload_src_appH_r2.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\298-a-pomega-slice-momenta-state\diff_r1_r2.txt
- C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk298\review-math-r1.md
- C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk298\scan-attestation-1-of-5.md through scan-attestation-5-of-5.md
