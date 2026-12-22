VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/0

## Verdict
I verified the central argument independently, including the step that matters most: there are no logs because the relative density vanishes to infinite order at the temporal diagonal. The payload states exactly what is shown, at the same tier as the accepted items 259 and 260. All reproduction, generator, certificate and POST checks match the pack. The four findings are minor, and none needs a payload change.

## Source reading
- **Mode:** digest plus targeted reads. This is not a full scan.
- **Digest:** `make_digest.py --check` printed DIGEST CURRENT; `dirty-chapters: yes` is expected.
- **Live hashes:**
  - appH: sha1 `4da99e2b7bcf311439c8d0853b28e1a3f3f15f12`, 1,478,911 B (= PRE).
  - bib: sha1 `184f5bf78fc2629cce5652ed874ceb6d59ee7423`. This package does not change it.
- **3(c) decision: not triggered.** The package inserts one paragraph. It edits no definition, assumption, scope sentence or status passage.
  - The in-substance interaction is that item 260's headline premise is discharged and items 259/260 move to a stronger tier. That interaction is confined to items 257, 259 and 260 and the L4152 sentence. I read all four directly, and none becomes false or stale (see F-none below).
  - 3(a) does not apply (ordinal 176; the next 3(a) scan is ordinal 177) and 3(b) does not apply (no milestone). So the certified fc20cb3a route was not needed, and I do not claim it.
- **Read in full:**
  - `CLAUDE.md` and `MILESTONE.md`.
  - appH L2196-2240: B ledger label, Missing step, and the opening of the stationarity paragraph.
  - appH L2806-2911: item 257, locality of the Λ² term.
  - appH L3015-3230: items 259 and 260 and the anchor.
  - The L4152 "Order at which the coupling enters" sentence.
  - ch17 L650-712.
  - Ledger ## 260.
  - Proposal 260: review-r1 (F1-F4 and the relaxations) and review-r2.
  - The full proposal-r1, `JOURNAL.md`, and the header and code of `verify_261_parity.py`.
- **Not read:** the full 252-260 delta diff and the fc20cb3a attestations, because no scan was triggered.
- **Unreadable files:** none.

## Claim under review
- **Claim.** At first order about the constant block, for every sector and reading:
  dT_n/dε = tr I · m_0 δA_G(∂D)/(4πs) + c_{−1/2} s^{−1/2} + O(1),
  with:
  - c_{−1/2} = 0 for data smooth across Π;
  - c_{−1/2} = item 259's functional for kinked doubled data;
  - no logarithms.
  With c = 1, the same argument gives the item 259/260 T_n expansions with an O(1) remainder and no s^{−1} ln s term.
- **Consequence.** Item 260's premise ("once the remainder of the parametrix is bounded") is discharged at first order. Item 257's small-ball Λ² stationarity then rests only on H_Λ, under ass:dictionary, ass:emergent-op and ass:lorentzian.
- **Original target, Problem B (verbatim, appH L2202-2205):** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **Critical-path set, re-derived:** ch17 L650-712 gives A, B, C, D1, E, F, G-derived and N. This matches CLAUDE.md, and I found no discrepancy. Only B is affected.

## Checks performed

**Independent re-derivation**

1. **The route.**
   - Item 260's formula is accepted as exact. It is −s∫(tr I((h+wḠ)^{ij}D_ij + w∂_sR) + tr E·R)dV.
   - It pairs ε-independent data coefficients with densities of one fixed operator: the flat constant-block Friedrichs Laplacian on the branched torus.
   - So no ε-uniformity of MV is needed. This is the correct answer to the objection recorded in item 260's D1 and review-r1.
   - The Λ² coefficient of dS/dε needs only dT/dε at ε = 0 for each s. That is exactly what this route supplies.

2. **The scaling lemma, and why there are no logs.**
   - I fetched MV on ar5iv. Def. 3.1 has ff exponents −b−3+ℓ+j and td exponents −m+p+j, all with log power 0. MV state "the absence of logarithmic terms" in the ff expansion right after Prop. 3.4, which is stated for asymptotically admissible g = g₀ + h. The td construction is "uniform in the parameter … even up to the front face".
   - MV's heat-trace log set ℓ + m − b even is exactly where ff exponents t^{(ℓ−b)/2} coincide with td exponents t^{(−m+2j)/2}. For even metrics, the log set is empty when m − b is odd, which is the same coincidence count. So MV's logs come from the extended union of the ff and td index sets in the pushforward.
   - In R = H_n − k_1∘π the td expansions cancel identically. H_n's td coefficients are the local Hadamard ones, all of which vanish beyond the Gaussian on a flat space, and they extend continuously to the corner. k_1 on the flat torus is (4πs)^{−2}(1 + O(s^∞)).
   - The relative td index set is therefore effectively empty, the pushforward index set equals the log-free ff set, and Φ is smooth.
   - This is why the s^{−1} ln s term that MV allows in general (m − b = 2 here) is absent from the relative trace.
   - The edge face c is mapped onto the target, not into its boundary, so it only needs integrability. That holds: R is bounded there, D_ij ~ σ^{2/n−2}, and both are integrable against σdσ.
   - I re-derived the corner bookkeeping: τ = ρ_ff ρ_td, s^{−2} = ρ_ff^{−4}ρ_td^{−4}, and ∂_τ^k f(τσ, 1/σ) = σ^k O(σ^{−∞}).
   - Exponent counts:
     - s∫c^{ij}D_ij = τ^{k−2}Ψ;
     - s∫c∂_sR = τ^{k−2}(½(k−2)Φ + ½τΦ′);
     - the k = −1 δ-weight gives −τ^{−1}Φ_E;
     - smooth E gives O(1).
   - The remainder after s^{−1/2} is therefore O(1).

3. **Uniqueness, Duhamel term, and parity.**
   - A₁ and its Duhamel counterpart both solve (∂_t + N₀)A₁ = −L₁A₀. The difference V solves the homogeneous model equation.
   - The energy argument is valid when read in the operator sense: V(t)f → 0 in L² for test functions f. I checked this on a 1-D model, a(x)∂² with a = 1 + x, where A₁f ≈ X·t·f″ → 0.
   - Read pointwise in the kernel's L² norm it would fail, because ‖A₁(t,·,X̃)‖ does not go to 0 (F3).
   - Uniqueness plus "L₁ odd, A₀ invariant under P" gives A₁∘P = −A₁. D^{(1)}_ij is odd, because rank 2 gives (−1)² = +1. J₁ is odd.
   - Pairing with c(y,0,·) vanishes when it is invariant under χ ↦ χ+π. That covers smooth data and continuous kinked data. This also covers D_{μa}, whose separate treatment in item 260 is no longer needed.

4. **Parity grading (my own sympy check, different method and seed).**
   - Metric: random with linear and quadratic terms, seed 2024, entries /11. Test polynomials of degree up to 5.
   - Result: L_m has parity (−1)^m for m = 0, 1, 2. The opposite-parity test fails, which is the control.
   - This agrees with the homogeneity argument (coefficient degree m with two derivatives, or degree m−1 with one derivative).

5. **The k = −1 kinked weight.** δ(u¹) on the cover is r^{−1}Σ_{2n rays}δ(χ−χ_j). The 2n/(2πn) = 1/π factor reproduces the −m_{−1}κ_σ/(4π²) term of item 259 (L3086-3089).

**Reproduction pack**
- `payload_kit selftest`: SELFTEST PASS (23 controls).
- Generator: rc 0, 23 CTRL-FIRED and 12 XCTRL-FIRED, POST equal by slicing, counts 17/11/11/11 unchanged.
- `verify_261_parity.py`: ALL PASS. P3 at n = 2 gives −0.059862.
- `check_quoted_261.py`: QUOTE-CHECK ALL OK, with CTRL1-3 firing.
- FEM summaries for n = 2, n = 3 and deriv: ALL PASS. These are the researcher's json files re-summarised.

**Off-default FEM** (all within the 10-minute cap, run in a scratch directory outside the repo)

| Run | Result |
|---|---|
| n=3, NR22/NTH28/L26, R=1.5 | Teeth fire (0.55/0.53/1.03/1.41). Remainders pass but show an uptick at s=0.01 (F_one 0.128→0.091). This traces to too few modes at R=1.5: the tail is about 1% of the mode sum at s=0.015. |
| n=2, NR18/NTH24/L48, R=1.5 (enough modes) | Remainders flat (F_one p = −0.08, G_tl +0.002). Teeth fire. Kink coefficients −0.1347 and −0.1350..−0.1358 equal R²·(−0.05986) = −0.13469. |
| `fem_deriv_261 --h 0.05`, smooth and kinkb | rem2 equal to h = 0.1 within 1e−5 (central difference is linear); smooth p = +0.058, kinkb p = −0.489. Teeth fire. |

- The "FAIL" lines in the R = 1.5 kink check are a normalisation artefact (F2), not a mismatch.
- F_u (smooth, odd weight) drifts mildly, p ≈ 0.18. That is far below the s^{−1/2} teeth (≥ 0.53), and analytically c_{−1/2} = 0 for it (odd ∂_r c̃ against the invariant frozen density, with c(0) = 0). I treat it as lattice drift. The numerics are consistency checks only, as the proposal states.

**Splice, certificate and POST**
- Anchor `\paragraph{The interface-deformed cone operator (model classification; not closure).}` occurs once, at a line start with a blank line before it (PRE L3219).
- My own POST, recomputed by slicing: sha1 `d640b42b36822b3ae781e6cddc87a0b2e0d53c1e`, 1,485,028 B. It is byte-equal to `appH-spliced-r1.tex`.
- Payload: sha1 `859416906d85660bf9d4b7bdcd07b41dbdfbd1be`, 6,117 B, 66 CRLF. It has no bare LF or CR, no non-ASCII bytes, no tabs and no trailing whitespace. It equals the CRLF form of `payload_src_r1.tex` plus one blank line. Backslash control words survive (\rho ×2, \sqrt ×9 and so on).
- My certificate: `CERT PASS`, 613 pages, Overfull total 0 (max 0.000pt), probe 1, bibtex warnings 0, git diff --check control FIRED.
- Labels: none new. The refs (ass:dictionary, ass:emergent-op, ass:lorentzian, ass:EE) all exist. The citation `MazzeoVertman2012` is existing and VERIFIED in review 259, so no BibTeX change and no citecheck are needed.

**Literature**
- MV hypotheses, checked against the body:
  - g₀ is rigid and admissible (fibre circle of length 2πn, Riemannian submersion);
  - h = O(r) and smooth in (r, χ, y);
  - the indicial roots are constant;
  - the operator is degree-0 Hodge with the Friedrichs extension;
  - m = 4, b = 2, f = 1.
- What is imported: the polyhomogeneity of H, the log-free integer ff index set, N_ff(H) = the frozen model, and local td coefficients up to ff.
- The convergence of the Neumann series is cited by MV to Melrose [24] and to [6]. I confirmed that citation on ar5iv. It is part of a refereed published theorem (Adv. Math. 231, 2012), and the proposal discloses it accurately. This is acceptable for the tier "conditional on one imported theorem".
- Not independently verified: the Fursaev/Solodukhin consistency remark. It appears only in the proposal, not in the payload.

## Findings
- **F1 (minor). Location:** proposal §"Proposed changes", "The block above is `payload_src_r1.tex` verbatim".
  - *Finding:* the markdown block is a reflow of the source. The two are identical modulo whitespace but differ at line 6.
  - *Reason:* "verbatim" is inaccurate, although the integrated bytes are hash-pinned.
  - *Required action:* none for integration. Future packs should say "identical modulo line breaks".
- **F2 (minor). Location:** `fem_weighted_summary_261.py` L43, L61-62.
  - *Finding:* the kink-coefficient check hard-codes A_G/(4π) = R² = 1. The `--R 1.5` off-default run that the proposal itself recommends therefore reports a false FAIL, although the coefficients agree exactly once multiplied by R².
  - *Required action:* none for this item. Future summary scripts should read `d['R']`.
- **F3 (minor; record). Location:** proposal §4, the uniqueness step.
  - *Finding:* "V(0) = 0 in L²; ∂_t‖V‖² ≤ 0 ⇒ V = 0" is valid only in the operator reading: V(t)f → 0 strongly for test f, with V(t)f in the Friedrichs domain. It is not valid for the kernel's L² norm at a fixed source point, which does not go to 0.
  - The conclusion holds. The payload's wording ("by uniqueness for the self-adjoint Friedrichs extension") is correct.
  - *Required action:* none. Record the operator reading in the ledger.
- **F4 (minor; optional wording). Location:** payload, "the kink of the weight entering \(E\) through the measure of \(\Pi\)".
  - *Finding:* "measure of Π" means the surface δ-measure. It is understandable in context but terse.
  - *Required action:* none required.
- **F-none, cross-file consistency:**
  - Item 259's "existence … taken from MV; values … use … the parametrix" stays true.
  - Item 260's "a bound on the remainder of that parametrix is not given here" stays true as scoped ("here").
  - Item 260's headline conditional is discharged by the new closing sentence, with no contradiction.
  - Item 257's local-expansion hypothesis is supplied at first order, for the Λ² term, in exactly the form needed.
  - L4152's "derived at the constant block through the order s^{−1/2}" stays true.
  - No edit to integrated text is required.
  - The payload has one status sentence, no label change, no closure claim and no process language.

## Scope of what is established
- **Imported:** MV Thm 1.2 / Prop. 3.4, with the ff log-freeness asserted by MV and the Neumann-series convergence cited by them.
- **Derived within the class, conditional on the import:**
  - Lemma A: relative densities that are smooth in √s, Schwartz in σ, and integrable at the edge.
  - Lemma B: weighted traces of the form τ^{k−2}Φ(τ) with Φ in C^∞, so there are no logs at any order.
  - Lemma C: the s^{−1} coefficient is the frozen one; a₁ is the first Duhamel term and is odd under the point reflection.
  - The theorem for every sector and reading at first order. It upgrades item 260's coefficients from parametrix tier to front-face-coefficient tier with an O(1) remainder.
  - With c = 1, the item 259/260 expansions with O(1) remainder, G₀ = C₁ = 0, and no logs.
- **PROGRAMME CONDITIONAL:**
  - Item 256's small-ball Λ² fixed-volume stationarity at first order on δρ = 0 now rests only on H_Λ, plus ass:dictionary, ass:emergent-op and ass:lorentzian.
  - It is not identified with the entropy of ass:EE. The coefficient value is gated on F, and the DERIVED label is gated on A.
- **Not covered:** the s⁰ coefficients and their locality; second order; finite-amplitude weight, E and connection; Dirac fields; Moyal corrections; tensor-block stationarity itself.
- **Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.** No label change.
- **Milestone: none.**
  - Not M1: this is an analytic sub-premise of a conditional sub-lemma, and H_Λ, ass:EE and the A/E/F gates remain.
  - Not M2: there is no no-go.
  - Not M3: nothing integrated is falsified; items 259 and 260 are confirmed.
  - Not a breakthrough.
- **Open relaxations, ranked:**
  1. H_Λ from the matrix algebra. Any ρ-only regulator keeps the equivalence, because the Λ² coefficient is exactly δA_G with an O(1) remainder. This is now the only first-order hypothesis left.
  2. A Jordan cut away from the constant block, which would remove ass:dictionary from the region (touches Problem A).
  3. An MV-type structure theorem for −∇² + E with a fibre connection: the finite-amplitude weight, E and connection sectors, and nonconstant ρ. With that theorem, Lemmas A-C transfer verbatim.
  4. Reading selection, R3 or the mean versus R1/R2. The readings differ only at order Λ_UV.
  5. Second-order pairings, and the s⁰ coefficients with their locality.

## Recommended disposition
Integrate as-is. Integrator instructions (the integrator runs alone):
1. Verify PRE: `chapters/appH-microscopic-proofs.tex` has sha1 `4da99e2b7bcf311439c8d0853b28e1a3f3f15f12`, 1,478,911 B. If it differs, stop and re-anchor.
2. Verify that the anchor line `\paragraph{The interface-deformed cone operator (model classification; not closure).}` occurs exactly once (PRE L3219), at a line start, preceded by a blank line.
3. Insert the bytes of `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\261-b-parametrix-remainder\payload_r1_crlf.tex` immediately before the anchor line. That file has sha1 `859416906d85660bf9d4b7bdcd07b41dbdfbd1be`, 6,117 B, 66 CRLF.
   - Equivalently, after confirming PRE, copy `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\261-b-parametrix-remainder\appH-spliced-r1.tex` over the file.
4. Verify POST: sha1 `d640b42b36822b3ae781e6cddc87a0b2e0d53c1e`, 1,485,028 B. The payload sits at POST L3219-3284 and the anchor at L3285.
5. Make no bib change and no other edit. Run `python scripts/build_check.py`, then refresh the digest.
6. Ledger: record F3 (uniqueness in the operator reading) and F2 (the R-normalisation in the summary script). Record "3(c) not triggered (gatekeeper)" and accepted 33 → 34 at ordinal 176.

## Corrected snippet
None required.
