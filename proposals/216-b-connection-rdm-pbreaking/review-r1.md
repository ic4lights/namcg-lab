VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/2

## Verdict
The central result holds and adds real value. Within the recorded fixed-state replica, the first-order identity ℓ_n[doubled] = ℓ_n[c_{++}] + ℓ_n[ε c_{--}] is an exact symmetry consequence, and on rotation-invariant directions it does derive the first item-215 hypothesis in the bosonic sectors. Two wording changes are needed before integration. First, the locality assumption L as written cannot carry a ln s term, which makes the "no logarithmic term" conclusion empty and contradicts "the finite term is not constrained". Second, the headline sentence on rotation-invariant directions leaves out the n_D = 0 / bosonic-part restriction.

## Source reading
- **Mode:** digest plus targeted reads. No full scan was done.
- **Digest:** `scratch/digest.md` was not relied on for freshness, because the tree is dirty.
- **Live appH re-hashed:** 6568bdcf5f51afcecc49497d348196b3a91af7e6, which equals the PRE pin. HEAD is 8a505a4.
- **appH, read in full:**
  - the Problem B ledger label and Missing step (L2199-2235);
  - the content-dependence paragraph with σ_per / σ_cmp / σ_fs and the replica definitions (L2414-2431);
  - the block-class modular flow (L2661-2688);
  - the rotation-covariant directions and P (L2690-2710);
  - DtN and the first-order area response (L2712-2723);
  - the Gauss-law edge sector, including Pairing (L2725-2750);
  - the edge integral (L2752-2759);
  - items 202/207 (L2761-2814), 211 (L2816-2854) and 215 (L2856-2904);
  - the anchor paragraph (L2906-2907);
  - the Presentation A connection sector (L5030-5060).
- **ch17:** L121-137 and L660-676.
- **Reviews and ledger:** review-215-r2 (avenues and hypotheses) and ledger ## 215.
- **3(c):** does not apply. The package is an insert-only conditional paragraph. The locality assumption it states is local to that paragraph and is not a core Assumption environment. It changes no definition, assumption, scope or status passage.
- **Cadence:** ordinal 140 is a multiple of 5. I relied on the orchestrator's cadence count ("not 3(a); next full scan at 143"); the orchestrator should confirm that count.

## Claim under review
1. **Exact first-order identity.** The setting is radial block backgrounds, Poisson limit, Gaussian order, one loop, α = 1 and the bosonic sectors, with ρ_D recorded as the H_- state glued by P (chart and matrix index, fibre identified). Then ℓ_n[doubled] = ℓ_n[c_{++}] + ℓ_n[ε c_{--}] and ℓ_n[c] = ℓ_n[c_{++}], for every n and every cutoff. The background integral is the mean of the H_- and H_+ states.
2. **Rotation-invariant directions.** On c_{--} = 0 directions, including every rotation-invariant direction, the first item-215 hypothesis is derived at every cutoff order. Rotation averaging reaches every (A, Y, Z) value.
3. **General directions.** Under an explicit locality assumption L, an inversion-parity argument shows there is no Λ² term and no log term in the difference.
4. **Dirac sectors** are excluded.

**Target:** Problem B (appH L2202-2205, verbatim): "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived." ch17 L123 reads "CRITICAL PATH; OPEN." The two are consistent. The original target is δS_D = 0 for fixed-volume tensor-block variations from the microscopic action, with a specified map g^(0) → g and no pre-existing metric. This package removes a hypothesis from a conditional sub-lemma (item 215) and does not touch that target.

## Checks performed
**Re-derived by hand:**
1. **Background invariance.** Θ̄ itself is not P-invariant (Θ^12 flips sign). ρ, T1 = ρK and T2 = ρΘ^{λσ}∂_λΘ_{μν} are even in the 12-block. The mixed terms Θ^{12}∂_1Θ_{34} and Θ^{34}∂_3Θ_{12} vanish because F = F(r²) and b = b(x³,x⁴) depend on separate variables. Invariance under P, R_π and the (x¹,x²) rotations therefore holds for general F and b. sym216 (B) confirms this with undefined sympy Functions. T2 is confirmed as the coefficient of −2ρ a^μ{Θ_μν, a^ν} at appH L5048-5052.
2. **First-order identity.** For the recorded P pairing, the doubled field is c on H_- and P·c on H_+, so d = c_{+·} + ε c_{-·}. Since ε∘P = ε∘R_π = −ε:
   - ε c_{-+} is P-even and R_π-odd;
   - ε c_{--} is P-even and R_π-even;
   - c_{+-} is R_π-odd.

   P lifts to the cover as φ → −φ and R_π as φ → φ+π. Both preserve the cover with unrotated bosonic gluing, the pulled-back invariant background, uniform E_δ and Ω_δ ∝ 𝒥δ_Σ. Under P both 𝒥 and dx¹∧dx² flip, so Ω_δ is invariant. Linearity gives the identity. The H_+ state has d' = c_{+·} − ε c_{-·}, so ½(d + d') = c_{+·} and the mean identity follows. The derivation is correct.
   - **No smuggled prescription:** the doubled data with P and the fibre identified are exactly what appH L2701 and L2717 record ("the integral over H_- glued to its image under P … with these doubled data on every sheet"). The P-invariance of the zeroth-order background is what lets the insertion be taken about the background cover; lattice control C2 shows the identity fails without it.
3. **Rotation-invariant directions.**
   - A rotation-invariant ϖ gives rotation-invariant (ρ, T1, T2), hence c_{+-} = c_{--} = 0.
   - **Witness:** δρ = −bδω₁₂ − Fδω₃₄ = 0 by construction, and Δ_⊥(½r²∂₃v) = 2∂₃v. Both are re-derived by hand.
   - **Averaging:** pullback by orthogonal maps commutes with d. δρ is linear in δω with invariant coefficients. Rotation about Σ fixes Σ pointwise, so compact support on Σ is kept. δa, Δ_⊥δω₃₄ and d_γ = Σ_i ∂_iδω_{iγ} are rotation-invariant at points of Σ, as item 211 records at L2852.
   - So every (A, Y, Z) value is attained on a c_{--} = 0 direction, and with the second hypothesis the item-215 values follow.
4. **Inversion parity.**
   - I = R_π∘R_π^Σ. ε∘I = −ε, I commutes with P and R_π, and it maps the class to itself with b → b∘(−1). So C_n[I c; I bg] = −C_n[c; bg] exactly.
   - **Jet parity:** a rank-m tensor jet with k derivatives picks up (−1)^{m+k} componentwise. ρ, T1 and G^{-1} have even rank and dimension 0. T2 and the connection have odd rank and dimension 1. E has rank 2 and dimension 2. A derivative adds 1 to each. So m + k ≡ δ (mod 2).
   - The argument works componentwise, so the constant fixed tensors (e₂, the bivector, ε) need not be invariant. Functions of dimension-0 jets are even.
   - Even d is killed. This is valid given L, but L's formula is misstated; see M1.
5. **Dirac sectors.** The paragraph's setting is bosonic, and its last sentence excludes Dirac parts at n_D > 0 and at (6,2). The headline sentence on rotation-invariant directions does not repeat this; see M2.
6. **Hypothesis order.** The item-215 payload (L2857) states first "Along directions that break the reflection … the integral over the background on the cover" and second "recorded density plus terms at least quadratic in the extrinsic curvature". This matches the payload's "first/second of the two hypotheses". Review-215-r2 avenue 5 ("Removing H2 (the cover-background replica integral …)") is mislabelled; its content is H1 and duplicates avenue 2. The error is in review text only, not in the manuscript, so it is not a PRIOR-CLAIM-ERROR.

**Scripts re-run (hashes match the pack):**

| Script | Result |
|---|---|
| `sym216.py` (10-min cap) | `SYM216 PASS 27/27`; B, C1-C3, W and M all pass |
| `lattice216.py`, default seed | `PASS 40/40` |
| `lattice216.py`, my off-default seed 4471 | `PASS 40/40`; L1 \|diff\| ≤ 8.9e-16 |
| `make216_r1.py` | output byte-identical to the pack (after EOL normalisation) |
| `test_pins_r1.py` | `ALL PINS VERIFIED`; closer 13 → 14; controls fire |
| `payload_kit.py selftest` | `SELFTEST PASS (23 positive controls)` |
| `cert216_r1.py` | `CERT216-R1 PASS`: rc [0,0,0,0], 0 undefined citations/references, 0 multiply defined, 0 overfull boxes (> 2pt: 0, max 0.000pt), 567 pp, PDF closer count 14, negative probes 0 |

Lattice L6 is a linearity consequence of the lemma, not a test of the parity selection rule. The manuscript's lattice sentence does not claim it is.

**Independent POST recomputation** (my own script; backslashes built with bytes([92])):
- PRE 6568bdcf…, 1,309,428 B.
- SRC e76f080b651b06f93272125234941118a1c96fca, 8,216 B, LF-only. It equals the proposal's latex block byte for byte.
- The anchor occurs exactly once, at PRE L2906, preceded by a blank CRLF line.
- PRE[:i] + CRLF(SRC) + CRLF + PRE[i:] gives d05ab87b938e58abaacbeb8cfe7cc33373728344, 1,317,667 B. The insert is 8,239 B with 22 CRLF, including the trailing blank. The variant without the trailing blank gives c292a8b8…, so the pinned POST is the one that keeps the blank line before the anchor.
- 417 backslashes. 0 control bytes. 0 non-ASCII bytes.
- No Status:, Priority:, Completion:, CRITICAL PATH, DERIVED, CLOSED or \label tokens.
- Refs: ass:dictionary, ass:emergent-op and ass:EE, all defined. Closer count goes from 13 to 14.

**Not independently verified:**
- the analytic existence of the expansion assumed in L (it is stated as an assumption);
- the Dirac OS reflection (excluded).

**Citations:** none added.

## Findings
- **M1. Severity: major.**
  - **Location:** payload, "Directions with c_{--} ≠ 0", the sentence "Assume that the expansion of ℓ_n[ε c_{--}] … is a sum of terms s^{(d−2)/2} …".
  - **Finding:** at d = 2 the stated form is s⁰, a constant, and no ln s term can appear. So:
    - "no logarithmic term" holds by fiat, not by the parity count;
    - the parity count would force the s⁰ constant to vanish, which contradicts "the finite term is not constrained";
    - L is stated for unnormalised ℓ_n[ε c_{--}], which has bulk and slice-jump terms that are not Σ-integrals. These cancel only in ℓ_n − nℓ_1, the combination that enters the Rényi and entropy data.
  - **Reason:** the selection rule is correct once L is stated for the normalised combination, with d = 2 giving the ln s coefficient and the finite part outside the expansion.
  - **Required action:** use the corrected snippet below.
- **M2. Severity: major.**
  - **Location:** payload, "Directions with c_{--} = 0", the sentence "Along these directions the first of the two hypotheses … is therefore derived … every value of the first-order logarithmic functionals … is the … response … of ρ_D itself".
  - **Finding:** the item-215 functionals at n_D > 0, including the (6,2) value −4Y/24π, carry Dirac weights. The Dirac exclusion appears only at the end of the next block (c_{--} ≠ 0). As written, the headline can be read as removing H1 at (6,2) along rotation-invariant directions. Nothing establishes that.
  - **Required action:** restrict the sentence to n_D = 0, and to the bosonic part for n_D > 0. Snippet below.
- **m1. Severity: minor.**
  - **Location:** "This extends the reduction of the paragraph on Dirichlet-to-Neumann data, there at order \LUV² about constant \bar\Theta, … and to every order in the cutoff."
  - **Finding:** the DtN paragraph's reduction to the even part is already a symmetry statement about constant Θ̄. L2721 says it "enters no first-order Rényi entropy, at any order in the cutoff". The new contribution is the radial block backgrounds and the full (P, R_π) decomposition.
  - **Required action:** see the snippet.
- **m2. Severity: minor.** "of the same kind as the second hypothesis" overstates the analogy, because L concerns coefficients that jump across the slice through the conical point. Say "analogous to" and name the jump; this is folded into the M1 snippet.
- **m3. Severity: minor.** "the replica partition function of ρ_D itself": the completed replica adds E_δ and Ω_δ and is not literally Tr ρ_D^n. Say "the replicas built on the doubled data of ρ_D"; this is folded into the M2 snippet.
- **m4. Severity: minor; proposal only, no manuscript action.** Lattice L6 is implied by linearity of the lemma and does not test the I-parity selection rule. The pack's description ("the reduced-plane image of I") should not be read as confirming the selection rule.
- **m5. Severity: minor; record keeping.** The review-215-r2 avenue-5 label error is confirmed. Avenues 2 and 5 describe the same hypothesis H1. The ledger ## 216 entry should note this. No manuscript text is affected.

No blocking findings. The anchor, splice, POST, cert, margins, refs and status tokens are all clean.

## Scope of what is established
**Established (DERIVED within the stated class):**
- invariance of the background coefficient fields under P, R_π and rotations, for general F and b;
- the exact first-order identity and the mean-of-two-states identity, for every n and every cutoff order, in the bosonic sectors of the recorded doubled-data replica with the P pairing (fibre identified);
- the first item-215 hypothesis, derived at first order and at every cutoff order (log and finite terms included) on c_{--} = 0 directions. These include all rotation-invariant directions and P-breaking ones on nonconstant b; the witness is verified;
- every item-215 value of (A, Y, Z) is attained on such directions.

**Conditional:**
- the absence of Λ² and log differences along general directions, which needs L once corrected per M1;
- the item-215 log functionals as responses of ρ_D, which still need the second hypothesis, Assumption dictionary and Assumption emergent-op.

**Open:**
- odd-d terms (order Λ_UV) and the finite part along (−,−) directions;
- Dirac sectors, including the n_D > 0 parts and (6,2);
- second order in t; non-radial backgrounds; the chart-only pairing; edge modes; Moyal corrections; the measure; the modular flow of ρ_D;
- stationarity and Assumption EE.

The package is PROGRAMME-CONDITIONAL. Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change.

## Open avenues (ranked)
1. **Dirac sectors at (6,2).** Establish OS-reflection invariance of the antiperiodic and periodic Dirac replicas under the recorded gluings, then redo the I-count with the Clifford grading (even versus odd rank). Success would remove H1 from the fixed-state value −4Y/24π. This is gated on the fermion-gluing record, not on A.
2. **Prove L** for ℓ_n − nℓ_1 with coefficients that jump across the slice: a polyhomogeneous small-τ expansion on the blow-up of Σ. This would make the area- and log-order statement unconditional for all bosonic directions.
3. **The odd-order (Λ_UV) Σ-datum** of ρ_D along (−,−) directions. It is a computable datum of the true state.
4. **Backgrounds invariant only under P and R_π.** The lemma needs no more than this, so the class is wider than "radial".
5. **Second order in t**, using the pairwise parity decomposition.
6. **Chart-only pairing.** Likely a further bounded no-go.

## Recommended disposition
Revise. Apply M1, M2 and m1 (the snippets below; m2 and m3 are folded in), regenerate SRC, INS and POST, re-run make, test_pins and cert, and resubmit as r2. Integration stays insert-only before the same unique anchor, with the closer going 13 → 14.

The current r1 pins are verified but superseded by the required edits:
- PRE: 6568bdcf5f51afcecc49497d348196b3a91af7e6, 1,309,428 B.
- SRC: e76f080b…, 8,216 B.
- INS: 750863e1…, 8,239 B, 22 CRLF.
- POST: d05ab87b…, 1,317,667 B.

No milestone, no BREAKTHROUGH, no label change.

## Corrected snippet
None of these replacements needs new physics or a new assumption. M1 restates the existing assumption L in a consistent form.

**M1.** Replace "Assume that the expansion of … the second hypothesis of the preceding paragraph." with:
```latex
Assume that the part of \(\ell_n[\epsilon\,c_{--}]-n\,\ell_1[\epsilon\,c_{--}]\) that does not stay bounded as the proper-time limit \(s\to0\) is a sum of terms \(s^{(d-2)/2}\) for \(d<2\) and a term in \(\ln s\) for \(d=2\), each times an integral over \(\Sigma\) of monomials of total dimension \(d\) in the jets at \(\Sigma\) of \(c\) and of the background, a derivative and a connection counting one and an endomorphism two; this is a locality assumption analogous to the second hypothesis of the preceding paragraph, here for coefficients that jump across the slice.
```

**M2 and m3.** Replace "Along these directions the first … along a rotation-invariant direction." with:
```latex
Along these directions the first of the two hypotheses of the preceding paragraph is therefore derived for the bosonic sectors, at every order in the cutoff, and with the second, which is unchanged, every value of the first-order logarithmic functionals of the preceding paragraph at \(n_D=0\), and of their bosonic part for \(n_D>0\), is the first-order logarithmic response along a rotation-invariant direction of the replicas built on the doubled data of \(\rho_D\).
```

**m1.** Replace "This extends the reduction … to every order in the cutoff." with:
```latex
This extends the reduction of the paragraph on Dirichlet-to-Neumann data from the constant block \(\bar\Theta\) to radial block backgrounds.
```

END OF REVIEW 216-r1
