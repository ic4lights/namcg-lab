VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/1

## Verdict
The mathematics holds: I re-derived every central identity and bound and none fails. One payload sentence must be reworded before integration. It says the chart products are "closer" to the chart quantization of the frozen products than to the frozen model, and every operator-level run, the researcher's and mine, contradicts that. Two notation collisions with the neighbouring appH text also need fixing.

## Source reading
- **Mode:** digest + targeted reads. A full scan is not due: the cadence scan falls at ordinal 98, and the payload is a new conditional paragraph that changes no definition, assumption, scope or status passage.
- **Digest:** `make_digest.py --check` printed DIGEST CURRENT, compact, with `dirty-chapters: yes`. The dirty flag comes from the item-170 integration (ordinal 94), which is accepted but not yet committed.
- **PRE pin:** I re-hashed the working-tree `chapters/appH-microscopic-proofs.tex` myself: sha1 `352d3688db65e5bd11e5ba45e2de13c94e607286`, 1,056,058 B. It equals the pin.
- **Read in full:**
  - appH: L1–40 (ledger label), L138–219 (rank-4 paragraphs: background, Weyl pairs, trace/HS identity, local constant-Θ form, per-order vanishing), L636–902 (incompatibility locus, products remainder with the telescoping identity L662–667, frozen model with the defect at L732, coordinate-window values, item-170 paragraph L844–893, Missing step L895–902).
  - ch17 L368–393.
  - `proposals/170-*/review-r3.md`; the proposal, journal, payload source and all output files of item 171.
  - `reports/ledger.md` tail.
- **Notation-collision greps:** I searched the Problem A section for κ, σ, D_1, Γ, `\mathcal D` and γ.
- No file was unreadable.

## Claim under review
- **Target:** Problem A, Missing step (appH L895–902), and ch17's requirement of an "error at each order in Θ" (ch17 L390–392).
- **Ledger, verbatim (appH L16–17):** "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- **ch17, verbatim:** "OPEN; CRITICAL PATH for the matrix-derived label". No discrepancy between the two.
- **Sub-target:** C11, the comparison of chart and frozen products for general symbols. Item 170's review-r3 ranked it first, and the item-170 closer at L893 records it as untreated.
- **Claims:**
  - K1: the exact factorization x = M∘φ.
  - Lemmas (a) and (b): the HS map comparison with constants σκ(σ)^{1/2} and σ(1+σ)κ(σ)^{1/2}.
  - The first power of σ is attained in the map comparison.
  - G1: the operator telescoping bound, its window form σκ^{1/2}L_σ, and the combined bound with K_Nε^N.
  - G2: exact order-0 cancellation, the decomposition into D_n, the closed form and bound for D_1, and the order εσ = ℓ/t.
  - Transport to Weyl pairs.

## Checks performed
**Independent re-derivation (by hand, plus my own scripts in `scratch/gk171/`):**

1. **Complex form of the chart.** ζp̄ = ζ·p + i(ζ₂p₁ − ζ₁p₂), so −ℓζp̄ = x₀ + ix₁. Correct.
2. **Factorization.** w is bilinear in (ζ, p̄), so w_M = −ℓ(ζ_* p̄ + ζ p̄_* − ζ_* p̄_*). Solving w_M(ζ, p′) = w gives p′ − p_* = (ζ̄/ζ̄_*)(p − p_*). Hence x = M∘φ exactly, and z∘M = z.
   - `gk_sym.py` confirms x = M∘φ, x − M = x^{(2)}(v), det Dφ = |ζ|²/|ζ_*|² and det Dx = −ℓ⁴|ζ|².
   - Tooth: the unconjugated factor ζ/ζ_* fails, as it should.
   - Q(x_k) − Q_*(x_k) = X_k − Y_k = N_k (appH L192). Correct.
3. **Lemma (a).**
   - On the slab, a = |ζ−ζ_*|/|ζ_*| ≤ s/r_* = σ, and |λ_τ| ≥ 1 − τa.
   - Cauchy–Schwarz in the dot product and in τ is valid for complex F.
   - The substitution p′ = p_* + λ_τ(p − p_*) gives the factor |λ_τ|⁻⁴.
   - ∫₀¹(1 − τa)⁻⁴ dτ = (3 − 3a + a²)/(3(1 − a)³), which is increasing in a. The HS identity (2π)⁻¹‖·‖_{L²} matches appH L180.
4. **Lemma (b).**
   - Here b = |ζ−ζ_*|/|ζ| and |μ_τ| = |λ_τ|/|λ|.
   - So b²∫|μ_τ|⁻⁴ = a²(|ζ|/|ζ_*|)²∫|λ_τ|⁻⁴ ≤ σ²(1+σ)²κ(σ). Correct.
   - The reading ∇_p(f∘x) = (∂_p f)∘x, with Q(∂_{p_j}f) = (i/ℓ)[X_{j+1}, Q(f)], matches appH L865.
5. **Fibre-level counterexample search at off-default σ.** `gk_lemma.py`: 12 random anisotropic, oscillating bumps, 12 phases of λ, and σ up to 0.98.
   - Worst ratios: lemma (a) 0.877 and lemma (b) 0.802, both at small σ. At σ ∈ {0.9, 0.95, 0.98}: 0.201 and 0.017.
   - This is tighter than the pack's own 0.376, and the bound never fails.
   - Tooth: dropping κ breaks the bound (ratios 1.017, 2.16 and 5.58 across the three σ groups).
6. **Attainment of the first power.**
   - The difference quotient (Φ∘φ_σ − Φ)/σ converges in L² to V·∇_{u_p}Φ, with V = e^{iϑ_*}ū_ζ u_p.
   - The dilation part Re(e^{iϑ_*}ū_ζ) vanishes only on a line in the u_ζ-plane. Off that line, the orbits of the field escape every compact set, so a compactly supported function constant along them vanishes. Continuity then gives Φ = 0.
   - The argument correctly needs the nonzero dilation part; a pure rotation would not suffice. The claim is correctly restricted to the map comparison, not to G1.
7. **G1.**
   - The operator telescoping is exact. The HS–operator-norm inequalities and ‖W(H)‖_op ≤ ‖H‖_A both hold with item 170's normalization.
   - The A-norm is invariant under affine changes of variable: a Jacobian factor |det L|⁻¹ cancels against the change of variable in the Fourier integral.
   - Window form: R(φ(y) − y_*) = φ_σ(R(y − y_*)), with λ − 1 = σe^{iϑ_*}ū_ζ (checked symbolically).
   - det R = ε², so ‖Q_*(g)‖_HS = ‖Ψ‖/(2πε) and the right side of lemma (a) equals n_Φ/(2πε).
   - L_σ is correct.
   - R = ε^{1/2}S with S symplectic, so the universality in (ε, σ, ϑ_*) is correct.
8. **Combined bound with K_Nε^N.**
   - f′ = f∘M∘x⁻¹ ∈ C_c^∞(Ω), because the slab stays at distance r_* − s > 0 from r = 0.
   - f′∘x = Φ(R(y − y_*)) with |ζ_*| = r_*/ℓ, which is exactly the item-170 window class.
   - B_n(f′, g′)∘x = B⁰_n(F, G) = B*_n(f, g)∘M, so Q(B_n(f′, g′)) = Q_*(B*_n(f, g)). Correct.
9. **G2.**
   - The n = 0 bracket vanishes exactly.
   - The n-th bracket scales as ε^n D_n∘R(· − y_*), because each order pairs one ζ-derivative with one p-derivative.
   - The HS factor (2π)⁻¹ε^{n−1}‖D_n‖ equals ε^n(‖D_n‖/‖Ψ‖)‖Q_*(g)‖_HS. Correct.
   - Item 170's scaling argument for K^σ_N does not use the unit-disk support. That support only places the symbol in C_c^∞(Ω), which the slab guarantees, as the payload states.
10. **Closed form of D_1.**
    - Hand computation: DφJDφᵀ − J = [[0, Λᵀ − I], [−(Λ − I), CΛᵀ − ΛCᵀ]].
    - The (p,p) block vanishes because C = M_c K with K complex conjugation, and both CΛᵀ and ΛCᵀ equal M_{cλ}K.
    - Numerically (`gk_d1.py`, explicit non-polynomial H and K at σ = 0.37, ϑ = −2.3): the closed form matches the defect to 1.6e−15 against |D_1| ≈ 2.1. Tooth: Γᵀ in the second slot gives 1.96.
    - The bound σ/(2(1 − σ)) follows from |Γ| ≤ σ on |u_ζ| ≤ 1 and det Dφ_σ ≥ (1 − σ)².
    - εσ = ℓ/t. Correct.

**Reproduction pack (re-run):**
- `payload_kit selftest`: PASS (23 controls).
- `factor171.py`: PASS = 28, FAIL = 0, 3 teeth fired; F11a 0.9900, F11b 0.9357.
- `ops171.py` ctrl, scan, AB1, CD2 and BC2: identical to the shipped outputs except wall time. Includes C6 universality 1.38e−10 and C7 exponents 0.990 and 0.993.
- Off-default operator run (`gk_offdefault.py`), two cases:
  - pair DA at σ = 0.7, ε = 0.5, ϑ = −2.5;
  - pair CB at σ = 0.1, ε = 0.35, ϑ = 0.3.
  - Result: 24 PASS, 0 FAIL, 3 teeth fired. Worst ratios were C1 0.28, C3op 0.29 and C5 0.0025. The C5c equality held to 1.5e−2.
- `make171.py`: guards CLEAN, all 27 controls fired.
  - INS `d0e6ff09ea0f8e9e1d09eac9e68fb5ca7e6180c9`, 7,349 B, CRLF = 63.
  - POST `0932b2ae114105fd96c050fb7f6627a89a84ee66`, 1,063,407 B. Both match the pack.
- **My own splice check (`splice171.py`):**
  - The anchor occurs exactly once, at PRE line 895. It is preceded by the item-170 closer and one blank line.
  - `replace(anchor, INS + anchor)` reproduces POST byte for byte; POST − PRE = 7,349 = INS.
  - The payload is ASCII with no BOM, no bare LF or CR, and no control bytes.
  - All 651 backslashes survive, and the command-name list is clean.
  - There is no `\label`, `\ref` or `\cite`. The proposal's LaTeX block equals the payload source.
  - There is no process language, and exactly one status sentence.
- **Certificate (out of repo):**
  - rc = 0 on all passes; 0 undefined citations, references or multiple definitions.
  - Overfull hbox: total 0, none above 2 pt.
  - 499 pages; probes 1/1/1; the diff-check control fired; CERT PASS.
- **Literature:** none cited and no BibTeX change, so `citecheck` does not apply. The SME-scout routes in the proposal are unused and not independently verified.

## Findings
1. **Severity: major.**
   - **Location:** payload line "The chart products are closer to the chart quantization of the frozen products, whose defect … frozen local model." The same claim appears in proposal Result item 4 ("closer than the frozen model").
   - **Finding:** this unqualified comparison is false at every tested parameter point. G1/‖Q_*g‖ ranges from 3.4e−4 to 0.13, while G2/‖Q_*g‖ ranges from 0.065 to 1.35. Examples:
     - CD at σ = 0.05, ε = 0.5: G1 = 3.4e−4 against G2 = 0.175;
     - my CB run at σ = 0.1, ε = 0.35: 1.5e−3 against 0.105;
     - my DA run at σ = 0.7: 0.027 against 1.19.
   - **Reason:** only the σ-dependent part of the G2 bound is smaller (O(εσ) against O(σ)). G2 carries the chart truncation remainder, which dominates unless ε is small. The bounds also give no lower bound on G1.
   - **Required action:** replace the sentence with the neutral wording in the corrected snippet, and drop the comparative in the proposal prose. The following order sentence is accurate as it stands ("up to the truncation term"); "at most of order" is optional.
2. **Severity: minor (required).**
   - **Location:** D_n and "D_1" in the payload.
   - **Finding:** in the item-170 paragraph immediately before, D_k = Θ_{kl}∂_l are fields, and L861 writes D_0, D_1, D_2, D_3 explicitly. The payload's D_1 is a function, and its sentence on lemma (b) cites that paragraph's commutators.
   - **Required action:** rename the defects, for example to `\mathcal D_n`, which has no occurrence in the Problem A section. Regenerate the payload and certificate.
3. **Severity: minor (required).**
   - **Location:** κ(σ).
   - **Finding:** in the same section κ is the recorded ordering parameter (Q^κ at L184–188, L326, L554, "κ selection").
   - **Required action:** rename it, for example to γ_σ or γ(σ). γ is unused in the Problem A section; Γ appears only far away, at L348.
4. **Severity: minor (optional).**
   - **Location:** the closer.
   - **Finding:** two consecutive paragraphs would end with the identical "Problem A remains OPEN, CRITICAL PATH and PROGRAMME CONDITIONAL."
   - **Suggestion:** the section's other form, "and it closes nothing in Problem A" (L712, L745, L842), avoids the repetition. Not required.
5. **Severity: minor (optional).**
   - **Location:** the item-170 closer at L893, "whose comparison with the chart products for general symbols is not treated".
   - **Finding:** it stays literally true as a statement about that paragraph (D4 of the proposal is acceptable). Appending "there" would remove any reading of staleness. Not required.

The loose window constants are not overclaimed. C3 and C5 hold with large margin (0.012 and 0.003), and the text claims explicit constants, not sharp ones. It claims sharpness only for the map comparison.

## Scope of what is established
**Proved (exact, within the matrix-derived chain, no new inputs beyond the recorded background, Weyl pair and item 170):**
- x = M∘φ, and Q(x_k) − Q_*(x_k) = N_k.
- Lemmas (a) and (b) with explicit constants, for C¹ symbols compactly supported in the slab, at every ℓ.
- First-order attainment in σ of the map comparison, for every nonzero window profile.
- The G1 operator bound and its window form σγ_σ^{1/2}L_σ; the combined bound against the frozen Moyal series with error σγ^{1/2}L_σ + K_Nε^N.
- The G2 decomposition with exact order-0 cancellation, the closed form of D_1 and its bound, and the σ-dependent part of the G2 bound being of order εσ = ℓ/t.
- Weyl-pair transport by conjugation.

**Not established:**
- the coordinate symbols and their recorded window norms;
- closed forms of D_n for n ≥ 2, which are only defined quantities that vanish at σ = 0;
- uniformity as s → r_*;
- C9;
- the continuum limit;
- selection of (α, n), the ordering datum or κ;
- fluctuations;
- identification with H_D or U_ent.

**Classification:** a DERIVED sub-lemma within a problem that remains PROGRAMME CONDITIONAL. Problem A is still "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." There is no label change and no milestone trigger. This is not a breakthrough: it closes the C11 sub-edge on window symbols, not a critical-path step. Spacetime stays emergent.

**Ranked next avenues:**
1. Localized coordinate symbols χx_k, recovering the recorded window norms (L747–842) with explicit cutoff errors.
2. A closed all-order D_n, giving an exact per-order G2 identity.
3. A matrix-only form of lemma (b), via [X_{2,3}, Q(f)] and the matrix functional p − p_*.
4. Then C9 and the higher-order D-transcription constants.
5. The continuum limit and selection, which this package leaves untouched.

## Recommended disposition
Revise. Apply findings 1–3, regenerate the payload, splice and certificate, and resubmit as round 2. Findings 4 and 5 are optional. The mathematics needs no further change. The reports-side C11 record can be updated after integration, along the lines the proposal suggests.

## Corrected snippet
These are wording changes only; they add no physics or assumptions.

Replace:
```latex
The chart products are closer to the chart quantization of the frozen products, whose defect for the coordinate symbols is the one recorded in the paragraph on the frozen local model.
```
with:
```latex
The chart products can also be compared with the chart quantization of the frozen products, whose defect for the coordinate symbols is the one recorded in the paragraph on the frozen local model.
```
Optionally, in the order sentence, write "is thus at most of order \(\varepsilon\sigma=\ell/t\) up to the truncation term, while the gap to the frozen model itself is at most of order \(\sigma\)."

Rename throughout the payload `D_n`/`D_1` to `\mathcal D_n`/`\mathcal D_1`, and `\kappa(\sigma)` to a symbol unused in the Problem A section, for example `\gamma(\sigma)`.

Files:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\171-a-rank4-chart-frozen-general-symbols\proposal-r1.md
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\171-a-rank4-chart-frozen-general-symbols\payload-r1.bin
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\171-a-rank4-chart-frozen-general-symbols\appH-spliced-r1.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk171\ (gk_sym.py, gk_d1.py, gk_lemma.py, gk_offdefault.py, splice171.py, the `ops-*.out` re-runs, offdefault.out, cert.out)

I wrote nothing beyond the scratch files in that folder, the generator re-run (which rewrote byte-identical artifacts) and the out-of-repo certificate tree, which the kit removed. The review fit in one context, so no journal split was needed.
