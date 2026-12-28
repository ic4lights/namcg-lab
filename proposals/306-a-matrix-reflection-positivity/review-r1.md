VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/1

## Verdict
The core result holds. I re-derived the partial transpose ϱ, its symmetry of S₂, the reflection positivity of the whole Gaussian measure for 1_(0,∞)(J₂), the OS output, the half-space lemma and the quartic point-map no-go, and all are correct. One required scope fix remains: two no-go sentences, and the lemma's "isometry of G⁻¹" wording, drop the hypothesis that the map leaves S₂ invariant, and the lemma is proved only under that hypothesis.

## Source reading
- **Mode:** digest + targeted reads. This is not a 5th item. The payload adds one paragraph and changes no definition, assumption, scope passage or status passage, so no 3(c) full scan was needed.
- **PRE re-hash:** appH `29a4deabb3974a59be67bb13c6a679c756ceb59c` / 1737225 B, matching the pin.
- **Read in full:**
  - appH L1–40 (Problem A ledger);
  - L3087–3146 (items 216 and 217, the overall-sign paragraph and the Jordan-cut modular paragraph);
  - L3148–3178 (Missing step);
  - L3895–3945 (Jordan cut and its slice);
  - L6560–6590, Problem B: the P_* orientation and lift paragraphs, and the conjugate of the half-space state. This covers the matrix-algebra det-1 statement at L6576, the P_* gauge selection, the reflected two-point forms, the "Consequence for ρ_D" paragraph and the L6588 scope sentence;
  - L7889–7896 (Section E, regulated Lorentzian integral, Definition (A), the R_u contours, the finite-N limit);
  - ch03 L138–150 (eq:Smatrix);
  - appA L162 (S_E = −iS_L);
  - MILESTONE.md triggers.
- **Agenda check:** Ch17 sec:ch17-done is consistent with the ledger.
- **Tree state:** the working tree is dirty in chapters/appH and chapters/ch03, as expected under the 2026-10-15 directive. I reviewed against the working-tree files. No file was unreadable.

## Claim under review
- **Problem A.** Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL. (Quoted from the appH ledger label.)
- **Target:** route (b), sub-problem 2 (the error-controlled K₀ ↔ H_D identification). Specifically, the reconstruction input (i) of item 217, under relaxation H3 of 304-r2.
- **Claims:**
  1. ϱ = t ⊗ id, with t(A) = K A† K⁻¹, is a matrix-defined linear, HS-isometric involution. It commutes with †, anticommutes with J₂ and ad₁, and commutes with the rest. On symbols it acts as x² → −x².
  2. ϱ is not an algebra (anti-)automorphism, so the L6576 statement does not apply to it.
  3. e^{−S₂} is reflection positive for (ϱ, 1_(0,∞)(J₂)) as a whole measure. OS reconstruction then gives the Fock space, the vacuum and H = dΓ(ω/|θ₁|) from matrix data.
  4. The H3 composite (π-rotation ∘ †) is not reflection positive. Half-space lemma: positivity forces det A = −1. No algebra-induced map qualifies.
  5. Time-zero rotation positivity via the K₀ Laplace representation.
  6. Quartic no-go: ϱ maps ⋆_Θ to ⋆_{PΘP}. Within the point-map class, quartic invariance forces MΘMᵀ = ±Θ, hence det M = 1.
  7. Orientation independence at finite N only.

## Checks performed

### Direct re-derivations (independent)
- **(a) K is unique up to a phase.**
  - For two such maps, U = K′K⁻¹ is unitary, and U X^{1,2} U⁻¹ = X^{1,2}. By irreducibility U is a phase.
  - The phase cancels in t(A), since e^{iα}K A† K⁻¹ e^{−iα} is evaluated through the antilinearity of K⁻¹.
  - Existence: complex conjugation in the q-representation, or in the number basis, where X¹ is real symmetric and X² is imaginary antisymmetric. Both real structures coincide by uniqueness.
  - t is linear and equals the transpose in that basis. ϱ = t ⊗ id is well defined on HS(H₁₂) ⊗ HS(H₃₄) using matrix data only.
- **(b) Commutation pattern.**
  - ϱ L_{a⊗1} = R_{aᵗ⊗1} ϱ, with (X¹)ᵗ = X¹ and (X²)ᵗ = −X². Hence ϱ ad₁ = −ad₁ ϱ, ϱ ad₂ = +ad₂ ϱ, ϱ J₁ = J₁ ϱ and ϱ J₂ = −J₂ ϱ. The 34-factor operators commute with ϱ. Confirmed.
  - Symbol action: transposing the Weyl kernel in q sends f(q,p) to f(q,−p), with no conjugation. Confirmed.
- **(c) S₂∘ϱ = S₂.**
  - S₂ is a sum over μ of ‖ad_μ φ‖² plus m²‖φ‖². ϱ sends each ad_μ to ±ad_μ without mixing indices and is HS-isometric. There are no cross terms, and Hermiticity is preserved.
  - T_s preserves S₂, because Ad_U shifts X^μ by constants.
- **(d) Reflection positivity of the whole measure.**
  - The 1D kernel ∫dp/(2π) e^{ips}/(θ₁²p² + ω²) = e^{−ω|s|/|θ₁|}/(2|θ₁|ω) gives the factorized form in the payload. I confirmed the stated exponent, c > 0 and ω.
  - Glimm–Jaffe criterion: for a ϑ-invariant Gaussian measure, reflection positivity of the covariance is equivalent to reflection positivity of the measure (a Schur-product argument on exponentials). Here ϱ-invariance holds by (c). The claim is valid for the whole Gaussian measure.
  - J₂ acts on symbols as multiplication by x² exactly (Jordan-cut paragraph). So 1_(0,∞)(J₂) is matrix data, and its range is the set of symbols supported in x² > 0.
- **(e) OS output.**
  - The one-particle space is L²(d³k/ω), the transfer matrix is e^{−sω/|θ₁|}, and H = dΓ(ω/|θ₁|).
  - Direction check: J₂T_s = T_s(J₂ − s) on fluctuations. The induced pull-back on observables, Tr(f·T_sφ) = Tr((T_{−s}f)·φ), raises J₂. So "e^{−sH} induced by T_s for s ≥ 0" is correct when read as the action on fluctuations.
- **(f) Half-space lemma.**
  - Write A = R_H S, where S = R_H A preserves H. S then preserves ∂H and its inward normal, so it commutes with R_H.
  - The A-form becomes B(f, f∘S⁻¹) = ⟨f̂, U_S f̂⟩. Boundary transforms are dense, so positivity forces U_S ≥ 0. A positive unitary is 1, so S = id and det A = −1.
  - **The argument uses that A preserves the covariance** (finding F1). The Pfaffian step from L6576 then gives det = 1 for every algebra-induced affine map.
- **(g) Quartic no-go.**
  - Star covariance (f∘A) ⋆_Θ (g∘A) = (f ⋆_{MΘMᵀ} g)∘A: I verified it symbolically myself, exactly to order 6, with a random integer M, an affine shift and cubic polynomials.
  - Plane-wave mean density: sin²(½kΘl). Then sin²x − sin²y = sin(x+y) sin(x−y), which gives sin(θ₁κ²) sin(θ₂λ²). The "positive multiple" is in fact exactly 1 times the normalisation.
  - Leading order under rescaling: (kΘ′l)² = (kΘl)² as polynomials. Since the polynomial ring is an integral domain, Θ′ = ±Θ, hence det M = 1 by the Pfaffian.
  - Orthogonal index maps reduce the two-component quartic to 2‖[u′,v′]‖².
- **(h) Orientation.**
  - On R₁, iS_b = −S_E. I re-derived the phases: ph₀²ph_s² = −i and ph_s⁴ = i.
  - Definition (A) at L7890 states the complex-conjugate relation for real O.
  - The payload states that the N → ∞ constant-block passage is not made, and that the item-216 sign is not fixed. Correct.
- **Honesty of "matrix-derived".**
  - No use of ass:dictionary. The factorization H₁₂ ⊗ H₃₄, K, J₂ and T_s are all built from the coordinate matrices.
  - The Weyl map at the constant block is the unitary HS → L² isomorphism of the Rényi paragraph, not the dictionary.
  - The emergent reading of x² is correctly routed through ass:emergent-op and ass:lorentzian.
- **P_* consistency with Problem B.**
  - Lϱ with L = diag(−1,1,1,1) sends [X^μ,λ] to [X^μ,ϱλ], matching L6584 (c = 1).
  - Positivity is left to B's recorded level: field strengths are positive semidefinite, and the components at α = 1 are indefinite. The payload's "is not treated here" is consistent with B.

### Scripts
- **verify_306.py (defaults):** ALL PASS, rc 0. The output matches the shipped `verify_306.out` (the asym column differs only at rounding).
- **verify_306.py (--offdef):** ALL PASS, rc 0.
- **Discrepancies with the pack (F2):**
  - PASS-line counts are 83 and 75, not the stated 80 and 72.
  - The D1 range is 1.67e-5 to 2.54e-3, not the stated 3e-5 to 8e-4.
- **Margins.** The pack's D1 test is a positive-weight sum of rank-one terms, so it is positive semidefinite by construction and only re-checks the factorization. Its small positive ratios are therefore not fragile, but the test is not independent.
- **My independent check** (`C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk\gk306.py`, `gk306b.py`):
  - Covariance in position space (anisotropic 4D Green's function, massless 1/r² and massive K₁), with no mixed representation.
  - 40 random parameter sets: θ signs ±, |θ| from 0.2 to 3, m from 0 to 2, a in [−2, 2].
  - ϱ Gram matrices were positive semidefinite in every case (worst min/max eigenvalue ratio +6.4e-9).
  - The lemma's explicit odd pair was negative for the rotation in 40/40 cases.
  - Random 12-point sets missed the negativity in 3 of 120 rotation or transpose cases. This is a sampling effect, not a counterexample; the pack's fixed-seed teeth all fire.

### Kit and certificate
- `payload_kit selftest`: SELFTEST PASS (23 controls).
- Generator re-run: output byte-identical to `make_payload_r1.out`.
- Independent splice with the full anchor (occurs once):
  - INS `0818ae1c4505829ae690d340328bb3e681ec4b04` / 9360 B; 47 CRLF, no bare LF, no non-ASCII; ends with `A.\r\n\r\n`.
  - POST `b378add30f040072ff17208c062dfcdabf7b201f` / 1746585 B. Equal to the shipped spliced file.
  - Placement: after item 217's closer and the blank line.
- Cert re-run (out of repo): CERT PASS. rc [0,0,0,0]; 0 undefined; 0 multiply defined; 0 Overfull hbox; 694 pages; probe 1; the diff-check control fired.

### Citations
- **GomisMehen2000:** citecheck VERIFIED (DOI and arXiv). I fetched the arXiv abstract: it studies NC scalar field theories, and "field theories with space-time noncommutativity do not have a unitary S-matrix". This supports the payload sentence, which is scoped "not decided here".
- **OsterwalderSchrader1973/1975:** already in the bib and already used at L6584 for the same purpose. The exact reconstruction theorem was not independently re-read; it is standard.
- **Bahns and Grosse–Wulkenhaar** (proposal text only, not in the payload): not independently verified.

## Findings

**F1. Severity: major.**
- **Location:** payload. The lemma sentence "More generally, let \(A\) be an affine isometry of \(G^{-1}\)…", the det-1 sentence "so none of them, …", and the quartic conclusion "So in this class no map is both…".
- **Finding:**
  - The lemma's proof needs A to preserve the covariance, i.e. S₂. But "G⁻¹" is defined in item 217 only as the 3D metric on Π, while A acts on ℝ⁴.
  - The two following no-go sentences quantify over all automorphism-induced maps, and over the whole point-map class, without that hypothesis. A det-1 affine map that is not an isometry is not covered by the lemma.
- **Reason:** a no-go must be stated within its exact hypotheses. The proposal's own Result item 2 lists "affine G⁻¹-isometries".
- **Required action** (no new physics):
  - Replace `More generally, let \(A\) be an affine isometry of \(G^{-1}\) mapping an open half-space \(\mathsf H\) onto the interior of its complement.`
    with `More generally, let \(A\) be an affine map of \(\mathbb R^4\) with \(S_2(f\circ A)=S_2(f)\) for all \(f\), hence an isometry of the metric of \(S_2\), which restricts to \(G^{-1}\) on \(\Pi\), mapping an open half-space \(\mathsf H\) onto the interior of its complement.`
  - Replace `so none of them, the inner rotation composed with conjugation and the transpose in the number bases of both pairs among them, makes`
    with `so none of them that leaves \(S_2\) invariant, the inner rotation composed with conjugation and the transpose in the number bases of both pairs among them, makes`
  - Replace `So in this class no map is both a reflection positive pairing`
    with `So in this class no map that leaves \(S_2\) invariant is both a reflection positive pairing`
  - Update the generator's token pins if they change; the \theta and \Theta counts are unchanged. Re-run the guards, the splice and the cert, and re-pin INS and POST.

**F2. Severity: minor.**
- **Location:** proposal, Reproduction pack, "Expected invariants".
- **Finding:** the stated PASS counts (80/72) and the D1 range (3e-5 to 8e-4) do not match the actual output (83/75 PASS lines; D1 from 1.67e-5 to 2.54e-3).
- **Required action:** correct these in r2. Also state that D1 is positive semidefinite by construction of the discretized factorization; the independent content lies in the teeth and in the analytic factorization.

**F3. Severity: minor (stale-text record, batchable).**
- **Location:** appH L6588, the Problem B scope sentence ("…or for the Gaussian measure beyond its two-point function, and it is not inherited from a reflection of the matrix integral, by the statement on the matrix algebra").
- **Finding:** the sentence stays literally true for B's object, which is the whole content with pairings of B's class: the Dirac and connection sectors are not covered by 306, and ϱ is not a symmetry of the matrix integral. But it becomes incomplete in two places:
  - for a scalar at the constant block, whole-measure positivity is now established;
  - the reason "by the statement on the matrix algebra" no longer covers non-algebra reflections. For those, the quartic point-map no-go is the relevant statement.
- **Decision: batch.** It need not be in this payload. The new paragraph itself cross-references the L6576 statement and says it "does not apply to it", so there is no contradiction. Editing B's scope passage would also trigger a 3(c) full scan, which belongs with the corrections bundle.
- **Required action:** the ledger entry must record the pending pointer at L6588, using the proposal's suggested wording plus "; for maps that are not algebra maps, the paragraph on a reflection of the Gaussian fluctuation measure in Section~\ref{sec:status-A} records that, in the point-map class, none is also a symmetry of the quartic term".

**Other checks with no finding:**
- **Tiering:** "(derivation within the class; not closure)", conditional orientation, conjecture-level Gomis–Mehen, and the time-zero Δ^{1/2} reading are all correctly scoped. The Δ^{1/2} reading uses the trivial inclusion of time-zero fields in R_a into the wedge algebra, together with BW, not the time-zero/wedge equality.
- **Closer:** identical to item 217's. This is the house style for consecutive A paragraphs; acceptable.
- **Process language:** none.
- **Labels:** all verified.

## Scope of what is established

**DERIVED within the class (exact):**
- ϱ and its identities.
- ϱ is outside the L6576 class.
- Reflection positivity of the whole Gaussian measure for (ϱ, 1_(0,∞)(J₂)).
- OS reconstruction of the free field of G⁻¹ with time x², from matrix data, without ass:dictionary, for one scalar component at the constant block and Gaussian order.
- Item 217's input (i) is thereby matrix-derived in that class.
- Time-zero rotation positivity in R_a.

**Bounded no-go (exact), stated for maps that leave S₂ invariant:**
- No algebra-(anti)automorphism-induced affine map makes the Gaussian measure reflection positive with a half-space positive half.
- No affine point map, composed with an orthogonal index map and conjugation, is both such a pairing and a quartic symmetry.

**Conditional:** orientation independence at finite N (N ≥ 3 conditional). The N → ∞ passage is not made.

**OPEN:** time-zero/wedge equality; reflection positivity of the interacting measure; nonconstant backgrounds; the connection and Dirac sectors beyond B's two-point level; R-b2 proper. Problem A remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL; no label change. Not a breakthrough and no milestone: this is a consequential sub-lemma that removes one item-217 input at Gaussian order, plus a redirecting no-go. M2 does not fire, because the manuscript does not keep the point-map reflection route open (L6588 already records that the reconstruction is not inherited from a reflection of the matrix integral).

**Open avenues after the no-go, ranked:**
1. Relax h2: rotation positivity of the slice-marginal at first order in 1/g². The H3 composite with the index rotation is an all-orders quartic symmetry (item 217). The missing data are the momenta, which are x²-odd.
2. Relax h4: an interaction picture on the now matrix-derived Fock space, without Euclidean reflection positivity. The literature is unverified.
3. Relax h1: twisted or braided pairings that intertwine ⋆_Θ with ⋆_{PΘP}. Speculative.
4. Relax h5: transport ϱ by Ad_U to Darboux-tuple backgrounds. Gated on R-b1(iv).
5. Commuting time direction: a degenerate block, i.e. a relaxation of ass:nondeg. This would need an AUTHOR-DECISION, so it is listed only.
6. Other point maps: excluded by the lemma within its class.

## Recommended disposition
Revise (r2):
- apply the three F1 replacements verbatim;
- correct the pack invariants (F2);
- regenerate the payload and re-certify;
- record the F3 pointer in the ledger for the next corrections bundle.

The r2 gatekeeper re-checks only the changed sentences, the new hashes and the cert. Integrator instructions and ledger wording will be issued with the ACCEPT.

## Corrected snippet
The three F1 replacements above. They add no new physics; the only hypothesis they add is the one the lemma's proof already uses, that A leaves S₂ invariant. The journal is at `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\306-a-matrix-reflection-positivity\review-journal-r1.md`.
