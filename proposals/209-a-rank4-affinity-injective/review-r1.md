VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/0

## Verdict
I accept this provisionally. I re-derived by hand every central step: the σ_I class, the commutant, the S_3/S_2/S_4 chain, the bracket and automorphism step, the domains and irreducibility, the implementer, the exclusion of the witness L_2 and the plane-splitting trace obstruction. All of them hold within the stated hypotheses. The payload claims nothing beyond them. All mechanics reproduce: the generator, the pins, an independent recomputation of POST, and the compile certificate. **This is a provisional verdict on the mathematics and mechanics. The final verdict depends on the separate protocol-3(a) full-scan passes (A: files other than appH; B1/B2: appH) finding no contradiction.**

## Source reading
- **Mode:** digest plus targeted reads. This is not a full scan; the ordinal-133 3(a) scan is being run as separate split passes after this review.
- **Digest:** `make_digest.py --check` printed DIGEST CURRENT. Per the memory note, that is no evidence of freshness on a dirty tree, so I re-hashed the pin live.
- **PRE pin:** appH `5beb9bdcf2bf702770f1c8e5c2b6580f761b236e`, 1,248,591 B. This equals item 208's POST, so `chapters/` is dirty only from item 208.
- **Read in full (working tree):**
  - appH L1-30 (Problem A ledger label);
  - appH L146-176 (rank-4 point; Weyl pairs, including the irreducibility proof, U_{α,n} and spec X_1 = ℓℤ);
  - appH L1323-1340 (S_2 and the Hessian D);
  - appH L1669-1763 (S_3, the family defect, S_4);
  - appH L1788-1995 (items 202-208, the Missing step, the head of Problem B);
  - ch17-agenda L640-690;
  - `proposals/208-a-rank4-affinity-implementability/review-r1.md`;
  - ledger blocks ## 206, ## 207 and ## 208;
  - the whole proposal, the payload and the pack scripts V5 and V4.
- `def:rhoD` is defined at ch06-entanglement-equilibrium.tex L133.
- No file was unreadable.
- **3(c):** not triggered. The change is a pure insert of one conditional paragraph and edits no definition, assumption, scope or status passage.

## Claim under review
**Claim.** Setting: item 206/208 (H = L²(ℝ²), D_0 = C_c^∞(ℝ²∖{0}), U_0, configurations X + a + c, ΔS, affinity (A), w not of split signature, C = 0, no matter). Let σ be a one-to-one homomorphism of the form σ_I(V) = I(V⊗1_m)I* + 1 − II*, where I is a linear isometry H⊗ℂ^m → H with I(D_0⊗ℂ^m) ⊂ D_0. Suppose L is σ-covariant, T preserves ΔS, and the coefficients are factorized (B_kl = R_kl β). Then:
- m = 1, and U = I is unitary with U = λU_{α,n}O and U D_0 = D_0;
- σ = Ad U, so item 206 gives T = T_c + κ;
- in particular, no non-onto σ_I with m = 1 carries such a T, and no factorized map does for I = Z (L_2 is already excluded by S_3);
- the non-factorized m = 6 plane-splitting map preserves S_4 for every w but is excluded by S_2 and S_3.

**Original target.** Avenue 1 of review-208-r1 (one-to-one homomorphisms that are not onto, against S_2/S_3 and irreducibility). It is a sub-lemma under the Problem A Missing step.

**Problem A, verbatim from the ledger (appH L16-17):** "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

**Chapter 17 (L676-681):** A and E are off-sequence and "may be attacked at any point"; "A derivation of B or F that still invokes Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A is." The critical-path set at the matrix-derived scope is A, B, C, D1, E, F, G-derived and N. I found no discrepancy between the agenda and the ledger.

## Checks performed

### Independent re-derivation (by hand; scripts not relied on)

1. **σ_I.**
   - σ_I(V) − 1 = I((V−1)⊗1)I*. It has finite rank, and its range lies in I(D_0⊗ℂ^m) ⊂ D_0; the same holds for V*.
   - The map is a homomorphism and is one-to-one.
   - It is onto exactly when m = 1 and I is unitary with I D_0 = D_0:
     - for m ≥ 2, the defect rank is m·rank(V−1) ≥ 2;
     - for m = 1 with K ≠ 0, R_v is an image only if v ⊥ K, and D_0 ⊄ ran I;
     - for I D_0 ⊊ D_0, the range of R_v − 1 is ℂv ⊄ I D_0.
   - **Compression.** In polar form ψ is ρ ↦ ρ+1, so |det ψ'| = (ρ+1)/ρ. The factor (ρ/(ρ+1))^{1/2} makes I isometric, and supports stay compact in |ζ| > 1.
2. **Commutant.**
   - (Stab(u)⊗1)' = (ℂP_u ⊕ ℂ(1−P_u)) ⊗ M_m. Finite rank removes the (1−P_u) part.
   - Vectors invariant under the stabiliser vanish (the R_v kill v-components for dense v ⊥ u, and phases kill u). So the cross blocks with K vanish and F = I(P_u⊗B)I* + G.
   - Covariance gives B(Vu) = B(u) and G(Vu) = G(u), since σ(V) is 1 on K. This yields the displayed form for traceless a. For m = 1, B is real.
3. **S_3 = −(1/g²)Σ_μ w_μ Tr(X_μ J_μ(a)).**
   - From the manuscript form −(1/2g²)Σww Tr(k⁽¹⁾k⁽²⁾), using Tr([A,B]C) = Tr(A[B,C]), the two halves of k⁽¹⁾ give equal sums after μ↔ν. ✓
   - J(Ra) = R J(a) for R ∈ O(w) (contract Σ_ν w_ν R_νp R_νr = w_p δ_pr). ✓
4. **S_2 for a single label.** From D, the middle term in label j gives −w_j[X_j,[X_j,α]], and the last term vanishes. Then Tr(α[X,[X,α]]) = ‖[X,α]‖². This holds about any background. ✓
5. **Lemma.** For A = P_u − P_{v'} and C = |u⟩⟨v| + h.c., [A,C] = |u⟩⟨v| − |v⟩⟨u| and [A,[A,C]] = C. The s-coefficient is −w_jw_k Tr(Y_kC) (J_j is O(s²); the other J_μ vanish). The off-diagonal and diagonal steps then follow. ✓
6. **S_4 normalisation.**
   - Subtracting Tr(a_l)P_v keeps every commutator, also after R.
   - S_4[La] = τS_4[Ra], since products of I(·⊗β)I* multiply in β.
   - τ ≠ 0, and the Λ²/Bianchi argument of item 206 applies to τ^{1/4}R. ✓
7. **S_3 relation.** J(La) = I(J(Ra)⊗β³)I* gives Σ b_i³ X^{(i)} = RX + y. ✓
8. **S_2 chain.**
   - The block decomposition of [X,Φ] is P-block + leak + (−leak)* + 0, and ‖AI*‖_HS = ‖A‖_HS.
   - The diagonal-block bound holds.
   - Cauchy–Schwarz with Σb⁴ = 1 holds.
   - Equality in the triangle and CS inequalities forces y_i = b_i[(RX)_μ,α].
   - **Off-diagonal case analysis.** I re-derived it: with Kα = rαK for all traceless α, applying both sides to u gives Ku ∈ span(u,v) for every v. So Ku = λu and λ(1−r) = 0.
   - **Choice of j.** Stationarity forces w_0 = w_1, and non-split w then puts any minority sign at 2 or 3. So a j with all other w equal exists. The second-label step for μ = j holds because the differences depend only on (μ, α).
9. **Brackets and automorphism.**
   - The intertwining passes products on D_0⊗ℂ^{m'}. The cross terms vanish because [β', c_μ] = 0.
   - Independence of 1 and the X_n gives b_i²A = b_iB with A ≠ 0, so all visible b_i are equal and R' = bR is a homomorphism (and invertible).
   - ad(φE_0)|_d = 1 forces φE_0 = E_0 + δ_0; the eigenvalues ±i force φE_1 = ±E_1 + δ_1.
   - Orthonormality of the rows (valid because R ∈ O(w) ⇒ R w R^T = w) gives δ_0 = δ_1 = 0 and b² = 1. Then m'b⁴ = 1 gives m' = 1, and [c_k,c_l] = 0 gives c_2 = c_3 = 0.
10. **Domains and irreducibility.**
    - The invariant-core argument (dilations and rotations leave D_0 invariant) and (f ± i)^{±1}D_0 = D_0 for real linear f give essential self-adjointness on D_0.
    - The intertwining passes to closures (because U D_0 ⊂ D_0), then to resolvents and unitary groups. So P = UU* commutes with all four groups, and P = 1 by the Weyl-pair irreducibility (L168).
    - Since I_1 is onto, no further isometric component exists, so m = 1 and K = 0.
11. **Implementer.**
    - The spectrum ℓℤ of X_1 gives c_1 ∈ ℓℤ.
    - U_{α,n} supplies the shifts, as recorded at L166.
    - O implements M on (X_2, X_3), commutes with dilations, and acts on X_1 by det O. M commuting with J (respectively anticommuting) means a rotation (respectively a reflection), so det O = ε. ✓
    - (U_{α,n}O)*U is a constant, so U D_0 = D_0 and σ = Ad U.
12. **Witness.** Z_i^*X_2Z_i = 0, because multiplication by cos θ or sin θ flips the parity of the angular mode. So S_3 alone forces X_2 to be scalar, which is false. ✓
13. **Plane-splitting.**
    - E_kE_l = e_kl, so S_4 is preserved for every w.
    - J_μ(La) = Σ_ν w_ν I_{μν}[…]I_{μν}^*.
    - The S_3 step and the S_2 chain hold, with equality for the summed equal-w labels.
    - From [X_0,X_q] = iℓX_q, e_{j0}e_{jq} = 0 and the independence of X_0, X_q and 1, one gets [C_0,e_{jq}] = iℓe_{jq}, with traces 0 ≠ iℓ. Both 0 and q differ from j. ✓

### My own scripts
`scratch/gk209/gkcheck.py` contains numerical and symbolic checks, independent of the pack:
- **S_3 and S_2:** the manuscript's k⁽¹⁾k⁽²⁾ form of S_3 equals −ΣwTr(XJ), and the general D-form of S_2 equals the single-label formula, for 4 signatures including split. These are random finite matrices: a check, not a proof.
- **Lemma:** [A,[A,C]] = C for both choices of C.
- **HS decomposition:** verified for a non-onto isometry (m = 2, three-dimensional complement).
- **Aut(𝒜_{4,12}) ∩ b·O(w):**
  - Lorentzian (structured sympy solve): real solutions only with δ = 0, b = ±1 and M ∈ {±1} (ε = 1) or {±diag(1,−1)} (ε = −1). The other solutions are complex and are discarded.
  - Euclidean: generic `solve` returns [] (the same failure the JOURNAL records). Substituting the rotation and reflection families shows zero bracket violations and δ_0 forced to 0.

### Reproduction pack (re-run)
- **Script hashes:** match the pinned prefixes (verify e2759dae, make 3b788267, pins fc5532fe, cert bcf81326, baseline beeb4594, SRC f4fb617d).
- **`verify209_r1.py`:** 200 PASS / 0 FAIL at the default and at `5 3 7`, `7 3 5`, `9 2 1234` and `3 5 42` (the last three are my off-default runs).
- **V5b fix:** the code is now `blk = M[i::m, k::m]`, which is the correct inner-index extraction for kron(α, β) and was verified by reading the code. The fix is pack-side only; SRC is unchanged.
- **Kit selftest:** `payload_kit.py selftest` gives SELFTEST PASS (23 positive controls).
- **Generator:** `make209_r1.py` exits with rc 0, and its output is byte-identical to the recorded one after EOL normalisation. All CTRL lines fired.
- **Pins:** `test_pins_r1.py` reports ALL PINS VERIFIED, including the closer count 26 → 27 and its control.
- **Certificate:** `cert209_r1.py` reports CERT209-R1 PASS:
  - 551 pages;
  - Overfull hbox total 0 (none above 2pt, max 0.000pt);
  - 0 undefined and 0 multiply defined;
  - bibtex warnings 0;
  - git diff --check rc 0, with its control FIRED;
  - 11 probes equal to 1, PDF closer count 27, and 6 negative probes at 0, each with a fired control;
  - scratch removed.
- **Baseline:** PRE gives 547 pp, as already certified for these same bytes as item 208's POST.
- The working tree was unchanged afterwards.

### Independent splice (`scratch/gk209/splice.py`)
- **SRC:** 12,500 B; LF only (0 CR), ASCII, no BOM, no control bytes, 62 lines.
- **INS:** `561549ff4b9c10319bfc20a3412b8faca48b241d`, 12,564 B, 63 CRLF, no bare LF, ending in a blank CRLF.
- **Anchor:** the two-line anchor is unique; the bare heading occurs 9 times. The preceding bytes are the item-208 closer followed by CRLF CRLF.
- **POST:** `eefe0b303ac09e34461a56d5809c018222341362`, 1,261,155 B (PRE + INS). It is byte-identical to `appH-spliced-r1.tex`. The closer count goes from 26 to 27.

### Hygiene
- **Status tokens:** "Status:", CRITICAL PATH, PROGRAMME CONDITIONAL, DERIVED, OPEN, `\label` and `\cite` all occur 0 times.
- **Process language:** none.
- **Overclaim probe:** "every one-to-one homomorphism" occurs 0 times.
- **Backslash survival:** `\alpha` 18, `\beta` 12, `\rangle`/`\langle` 4/4, `\rVert`/`\lVert` 10/10, `\mathcal` 101, `\otimes` 21, with 0 bare command names and no `\\`+letter.
- **Delimiters:** `\(`/`\)` 257/257, `\[`/`\]` 7/7, braces 111/111.
- **References:** the only one is `\ref{def:rhoD}`, which exists.

### Literature
None is cited or relied on, and no BibTeX changed, so citecheck does not apply. The SME leads mentioned in the proposal are not independently verified and are not used.

## Findings
1. **Minor (exposition). Location:** payload, the implementer sentence ("O the orthogonal map of the plane realising R′ on X_2, X_3").
   - **Finding:** the fact that this O also gives ±X_1 with the correct sign (det O = ε) is left implicit.
   - **Reason:** it follows from the preceding classification (M commutes with J exactly for rotations and anticommutes exactly for reflections). It is a recoverable one-line step, not a gap.
   - **Required action:** none.
2. **Note (no action). Location:** appH L1985, in item 208's closer: "…including the example above, for which the terms S_2 and S_3 are not examined…".
   - **Finding:** this remains literally true of item 208, and the new paragraph immediately after it supersedes it in scope.
   - **Reason:** this follows the review-208 finding-3 precedent; leaving it unedited is the smallest accurate record.
   - **Required action:** none. The integrator's ledger entry for 209 should state the 209 scope, so that the 208 records ("S_2, S_3 not examined") read as history.
3. **Note (pack, not payload). Location:** proposal §Off-default record.
   - **Finding:** the bug in the V5b block extraction was real and is now correctly fixed. V5 tests pack inequalities only, and SRC is unaffected.
   - **Required action:** none.

## Scope of what is established
**Proved (exact, within the class):**
- σ_I is a one-to-one homomorphism into U_0, onto exactly when m = 1 and I is unitary with I D_0 = D_0;
- the σ_I-covariant L has the commutant form;
- the S_3 identity in current form, the single-label S_2 formula, O(w)-covariance of J, and the traceless S_3 lemma;
- for factorized coefficients: m = 1, U = λU_{α,n}O unitary with U D_0 = D_0, σ = Ad U, and through item 206, T = T_c + κ;
- L_2 is excluded by S_3 alone;
- the plane-splitting map preserves S_4 for every w and is excluded by S_2 + S_3.

**Conditional on:**
- (A) affinity;
- covariance through σ_I with linear I, and factorized coefficients for m ≥ 2;
- w not of split signature, C = 0, no matter term;
- configurations that are finite rank plus a scalar, with range in D_0.

**Classification.** DERIVED as a sub-lemma; PROGRAMME-CONDITIONAL for Problem A. Problem A stays **Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.** No label changes. It is not a breakthrough, because it removes part of the bijectivity input within a stated class and does not touch the Missing step (identification with H_D). No MILESTONE.md trigger applies.

**Still open:**
- non-factorized coefficients for m ≥ 2, beyond the one example;
- one-to-one homomorphisms not of σ_I form (for example, determinant-twisted ones);
- antilinear I;
- κ and (A);
- fullness, j_P, H_D, Assumption~\ref{ass:dictionary} and the Missing step.

## Open avenues (ranked, most promising first)
1. **Affinity (A) from scaling or smoothness.** This is now the hypothesis with the most leverage left in the 202-209 chain: every result in it depends on (A), while the multiplicity remainder has been narrowed.
2. **The scalar sector κ.** It is the only remainder between the hypotheses and the recorded form. Routes are finite-rank preservation or a translation quotient.
3. **Non-factorized B_kl for m ≥ 2.** Generalise the trace-of-bracket obstruction, using S_3 partial-trace relations, then S_2 positivity on inputs with a single output label, then the traces of [X_0, X_q].
4. **One-to-one homomorphisms of U_0 not of σ_I form** (determinant-twisted ones, conjugate-linear blocks). This is group-theoretic and literature-dependent; SME verification of the Dye/Kallman-type leads is needed first.
5. **Antilinear I.** The anti-automorphism branch, with φE_0 = −E_0 and complex conjugation in the implementer. Cheap, and expected to be positive.
6. **Bottom:** non-affine T without a tying hypothesis. It is expected to reproduce the item-204 no-go.

**Routing note.** The whole symmetry-class sub-chain stays upstream of, but disjoint from, the Problem A Missing step. The pathfinder should weigh avenues 1-2 against a direct attack on the Missing step or a chain switch, rather than pursuing further multiplicity refinements.

## Recommended disposition
Integrate as-is at ordinal 133, **conditional on the 3(a) full-scan passes (A, B1, B2) reporting no contradiction.** Insert before the unique two-line Missing-step anchor (PRE L1987). The accepted bytes are:
- PRE `5beb9bdcf2bf702770f1c8e5c2b6580f761b236e` (1,248,591 B);
- SRC `f4fb617dc5e65b449b030a3f30023ff9e5bf3a9f` (12,500 B);
- INS `561549ff4b9c10319bfc20a3412b8faca48b241d` (12,564 B, 63 CRLF, trailing blank CRLF);
- POST `eefe0b303ac09e34461a56d5809c018222341362` (1,261,155 B).

The integrator should re-hash PRE before splicing and run `build_check` (expected 551 pp, 0 overfull above 2pt, 0 undefined).

## Corrected snippet
None needed.

Journal and check files are in `C:/Users/redgi/Projects/namcg-lab@gpu/scratch/gk209/`:
- `journal.txt`
- `gkcheck.py`
- `splice.py`
- `make.out`
- `cert.out`

END OF REVIEW 209-r1 MAIN
