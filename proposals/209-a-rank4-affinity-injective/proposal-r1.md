# Proposal 209-a-rank4-affinity-injective, round 1

## Result

This is a positive sub-lemma within a stated hypothesis class. It is PROGRAMME-CONDITIONAL and closes nothing in Problem A.

**The class.** The one-to-one homomorphisms σ_I of U_0 into itself are defined by

  σ_I(V) = I(V⊗1_m)I* + 1 − II*,

where I is a linear isometry of H⊗C^m into H with I(D_0⊗C^m) ⊂ D_0. This class contains:
- the item-208 witness (m = 2, I = Z);
- for m = 1, every compression by an isometry that is not onto. One explicit example is the radial map ρ ↦ ρ+1 onto |ζ| > 1; these σ are one-to-one and not onto.

**The theorem.** Let T be affine, covariant through σ_I, and preserving ΔS. Assume the coefficients of L are factorized: B_kl = R_kl β. This is automatic for m = 1, and it holds for the witness map 2^{-1/4}Z(·⊗1)Z*. Then:
- the terms S_4, S_3 and S_2 of the kinetic action and the irreducibility of the X_k force m = 1 and I = U unitary;
- U D_0 = D_0, and in fact U = λ U_{α,n} O, with O an orthogonal map of the plane;
- σ = Ad U is an automorphism;
- item 206 applies, giving T = T_c + κ with T_c in the class.

So item 208's conclusion extends to every one-to-one σ_I of multiplicity one and to every factorized map for m ≥ 2. Equivalently:
- no non-surjective σ_I with m = 1 carries such a T;
- the witness's factorized covariant maps, L_2 included, are excluded. For L_2, S_3 alone excludes it.

**Beyond factorized maps.** S_4 alone does not force factorization. The "plane-splitting" map (m = 6, B_kl = δ_kl E_k) preserves S_4 exactly for every w. It is nevertheless excluded by S_2 and S_3 through a trace obstruction in the bracket [X_0, X_q] = iℓX_q.

**Not treated:** non-factorized coefficient families for m ≥ 2 other than that example; antilinear I; one-to-one homomorphisms that are not of the form σ_I (for example, det-twisted ones); the scalar sector κ; the affinity hypothesis.

## Target and status

- **Problem A** (appH `\section{Problem A: matrix-to-modular map}`, L12). Ledger label, verbatim (appH L15-L20): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." The labels are unchanged by this package.
- **Chapter 17** (ch17-agenda L650-L681, read this task). The critical-path order is D1, C, F, N, B, G. Problems A and E are off-sequence and "may be attacked at any point". "A derivation of B or F that still invokes Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A is." There is no discrepancy between the agenda and the ledger. The critical-path set at the full-GR / matrix-derived scope is A, B, C, D1, E, F, G-derived and N (CLAUDE.md rule 1), consistent with the agenda.
- **Original target of this item:** avenue 1 of `proposals/208-a-rank4-affinity-implementability/review-r1.md` (Open avenues, ranked). It reads: "Injective endomorphisms that are not onto. Decide whether S₂ and S₃, together with the irreducibility of X_k (appH L1833), exclude multiplicity-type covariance, starting from the witness Z / L₂." It is a sub-lemma under the Problem A Missing step (appH L1987-L1994 at PRE).
- **Dependencies:**
  - item 206 (appH L1880-1928 region; T = T_c + κ under (A), (G), (S));
  - item 207/204 (conjugation-form lemma; the S_3 off-diagonal argument);
  - item 208 (the witness Z, the reflections R_v);
  - the Weyl-pair paragraph (irreducibility, the U_{α,n});
  - the S_2/S_3/S_4 paragraphs (L1323, L1669, L1731).
- **Classification:** DERIVED as a sub-lemma inside its hypothesis class; PROGRAMME-CONDITIONAL for Problem A.

## Source reading

Digest plus targeted reads. This is not a full scan.
- `python scripts/make_digest.py --check` printed DIGEST CURRENT. The digest has `dirty-chapters: yes` (item 208 is integrated but uncommitted). Per memory note, DIGEST CURRENT is no evidence of freshness, so every passage relied on was read live.
- PRE pin re-hashed live: `5beb9bdcf2bf702770f1c8e5c2b6580f761b236e`, 1,248,591 B.
- **Read in full:**
  - appH L1-30;
  - L146-L176 (rank-4 point, Weyl pairs incl. the irreducibility proof and U_{α,n}, matrix trace);
  - L1323-L1340 (S_2, Hessian);
  - L1669-L1760 (S_3, family defect, S_4);
  - L1788-L1995 (items 202-208, the Missing step, the head of Problem B);
  - ch17-agenda L640-L690;
  - review-208-r1 (full);
  - review-206-r2 L60-L110;
  - ledger `## 208` (blocks ## 204-## 207 located at L5698/L5750/L5791/L5830; ## 208 read in full);
  - frontier `post131_decision` and edge `A.map.rank4-affinity-implementability` (pointers only);
  - SME scout `reports/sme-scout-20261213-0239.md` §2(a) (leads only, none used).
- `python scripts/label_index.py def:rhoD`: the label is defined and used at appH L1878/L1927/L1985 and ch06. It is the only `\ref` in the payload.
- No files were unreadable.
- The 3(c) full scan is not triggered: this is a pure insertion of one conditional paragraph, with no definition, assumption, scope statement or status passage edited. The next 3(a) full scan for the gatekeeper is at ordinal 133, so the package is self-contained, and every line reference below is to the PRE file.

## Research and reasoning

### Notation and the hypothesis

- The setting is item 206/208: H = L²(R²), D_0 = C_c^∞(R²∖{0}), U_0, configurations Y = X + a + c, ΔS, and the affinity property T(X + f) = X + L f.
- The hypothesis (G_σ, inj): σ : U_0 → U_0 is a one-to-one group homomorphism with L(V f V*) = σ(V) L(f) σ(V)*.
- The non-split signature is w_0 = w_1, with at most one w of the minority sign.

### Step 0: the class σ_I

**σ_I is a homomorphism into U_0.** σ_I(V) − 1 = I((V−1)⊗1)I*. This has finite rank, with range in I(D_0⊗C^m) ⊂ D_0, and the same holds for V*.

**σ_I is one-to-one.** σ_I(V) = 1 forces V⊗1 = 1.

**σ_I is onto exactly when m = 1 and I is unitary with I D_0 = D_0:**
- If m ≥ 2, every image σ(V) ≠ 1 has defect of rank m·rank(V−1) ≥ 2, so R_v is not an image.
- If m = 1 and ran I ≠ H, pick v ∈ D_0 ∖ ran I (D_0 is dense). Then R_v moves the K-component of v, while every image is 1 on K.
- If m = 1 and I is unitary with I D_0 ⊊ D_0, then for v ∈ D_0 ∖ I D_0 the range of R_v − 1, which is Cv, is not inside I D_0.

**Witness.** σ_Z is the item-208 homomorphism.

**Compression.** ψ(ζ) = (|ζ|+1)ζ/|ζ| has |det ψ'| = (ρ+1)/ρ. Hence (I f)(ψ(ζ)) = (ρ/(ρ+1))^{1/2} f(ζ) is an isometry onto L²(|ζ|>1), and it maps D_0 into D_0 (V13).

### Step 1: the covariant L for σ_I (commutant)

Let F be the finite-rank part of L(P_u in label l)_k.

**F commutes with the image of the stabiliser.** F commutes with σ(V) for every V in the stabiliser of the line of u, by covariance and V P_u V* = P_u.

**The stabiliser image on ran I.** On ran I these are I(V⊗1)I*. Their commutant there is (C P_u ⊕ C(1−P_u)) ⊗ M_m:
- the stabiliser acts by e^{iθ} on u;
- it contains R_v for v dense in u^⊥;
- it has no invariant vectors.

**On K.** On K these are 1, and intertwiners between the two pieces vanish because there are no invariant vectors.

**Form of F.** F has finite rank, so F = I(P_u⊗B)I* + G with G on K. Transitivity of U_0 on unit vectors and the covariance F(Vu) = σ(V)F(u)σ(V)* make B and G constant.

**Linear extension.** The real-linear extension is Θ_kl(a) = I(a⊗B_kl)I* + Tr(a) G_kl. Adding the scalar part s_kl Tr(a_l) gives, for traceless a and c = 0,

  L(a)_k = Σ_l I(a_l ⊗ B_kl) I*.

For m = 1, B_kl ∈ R.

### Step 2: structural identities (verified numerically)

**(V1a) The current form of S_3.** With J_μ(a) = Σ_ν w_ν[a_ν,[a_μ,a_ν]],

  S_3 = −(1/g²) Σ_μ w_μ Tr(X_μ J_μ(a)).

Derivation: with K(Y) = −(1/4g²)Σ ww Tr([Y_μ,Y_ν]²), the term of K(X + a) linear in X is DK(a)[X]. DK(a)[b] = −(1/g²)Σ_{μν}w_μw_ν Tr([a_μ,a_ν][b_μ,a_ν]) = −(1/g²)Σ_μ w_μ Tr(b_μ J_μ(a)) by cyclicity. (V1c checks this as a derivative.)

**(V2b, V2c) O(w)-covariance.**
- J(Ra) = R J(a) for R^T w R = w.
- Σ w Tr(Y J(Ra)) = Σ w Tr((R^{-1}Y) J(a)).

**(V1d) Single-label S_2.** For a = α e_j, the only nonzero commutator is k1, and

  S_2 = (w_j/2g²) Σ_{μ≠j} w_μ ‖[X_μ, α]‖²_HS.

**S_3 lemma (traceless form).** Take orthonormal u, v, v' in D_0, A = P_u − P_{v'} and C = N_{uv} (or iN'_{uv}). Then:
- [A,[A,C]] = C (V3b);
- for a_j = A, a_k = sC, only J_k contributes at order s, with −s w_j [A,[A,C]] = −s w_j C;
- so the s-coefficient of Σ w Tr(Y J(a)) is −w_jw_k Tr(Y_k C) = −2w_jw_k Re⟨v, Y_k u⟩ (resp. Im) (V3c, V3d).

Vanishing for all u, v gives ⟨v, Y_k u⟩ = 0. Taking (u±v)/√2 gives equal diagonal entries, so Y_k u = y_k u. A and C are traceless, so only traceless fluctuations are needed. This matters because G and the scalar parts enter only through traces.

### Step 3: the theorem for factorized coefficients

Factorized means B_kl = R_kl β with β = diag(b_1, …, b_m) in a suitable basis.

**(S_4) Normalisation.**
- Subtracting Tr(a_l)P_v (v orthogonal to all ranges) leaves every commutator unchanged, also after applying R (V12a, V12b). So the traceless restriction loses nothing for S_4.
- Since I is an isometry, S_4[L a] = τ S_4[R a] with τ = Σ b_i⁴ (V4c).
- So τ S_4[R a] = S_4[a] for all a. τ ≠ 0, since otherwise S_4 ≡ 0, which it is not.
- Item 206's Λ²-and-Bianchi argument, applied to τ^{1/4}R, gives τ^{1/4}R ∈ O(w) (non-split w).
- Rescale R → τ^{1/4}R and β → τ^{-1/4}β. Then R ∈ O(w) and τ = 1.

**(S_3) Compression relation.**
- J(La) = I(J(Ra)⊗β³)I* (V4b).
- So S_3[La] = −(1/g²)Σ_μ w_μ Σ_i b_i³ Tr(X^{(i)}_μ J_μ(Ra)), with X^{(i)}_μ = I_i^* X_μ I_i.
- Also S_3[a] = −(1/g²)Σ w Tr((RX)_μ J_μ(Ra)) by V2c.
- The lemma, with Ra ranging over all traceless fluctuations, gives Σ_i b_i³ X^{(i)}_μ = (RX)_μ + y_μ.

**(S_2) Positivity.**
- Choose j such that all w_μ with μ ≠ j are equal (V11a). Such a j exists exactly because w is non-split; for split w it fails (V11b, teeth).
- Take a = R^{-1}(α e_j) with α traceless. Then La = Φ e_j with Φ = I(α⊗β)I*. S_2 of a about X equals S_2 of α e_j about RX (V2d, O(w)-invariance; all components of a are multiples of α, so the K̄k2 term vanishes).
- **HS decomposition (V5a).** With P = II*, H = ran I ⊕ K, the blocks of [X,Φ] are: P[X,Φ]P = I[X̂, α⊗β]I*; (1−P)[X,Φ]P = (1−P)X I(α⊗β)I*; its negative adjoint; and a zero (1−P)(1−P) block. This gives ‖[X,Φ]‖² = ‖[X̂, α⊗β]‖² + 2‖(1−P)X I(α⊗β)‖².
- **Diagonal blocks (V5b).** The blocks of [X̂, α⊗β] are X̂_{ii'}αb_{i'} − b_iαX̂_{ii'}. Keeping only the diagonal ones gives ≥ Σ_i b_i²‖[X^{(i)}, α]‖².
- **Cauchy–Schwarz (V5c).** ‖Σ b_i³ y_i‖ ≤ Σ |b_i|³‖y_i‖ ≤ (Σ b⁴)^{1/2}(Σ b_i²‖y_i‖²)^{1/2}, with y_i = [X^{(i)}_μ, α] and Σ b_i³ y_i = [(RX)_μ, α].
- So the right side of the chain is the single-label S_2 integrand of α about RX.
- Agreement of S_2 means Σ_{μ≠j} w_μ(LHS_μ − RHS_μ) = 0. Each bracket is ≥ 0 and the w_μ are equal, so each vanishes.
- For μ = j, use the same comparison in any other label j'. The differences LHS_μ − RHS_μ depend only on (μ, α), so the terms with μ ≠ j are already 0, leaving w_j(LHS_j − RHS_j) = 0.

**Equality conditions.**
- **No leak:** (1−P)X_μ I_i = 0 for b_i ≠ 0.
- **Off-diagonal blocks:** if exactly one of b_i, b_{i'} vanishes, then X̂_{ii'}α = 0 or αX̂_{ii'} = 0 for all traceless α, so the block is 0. If both are nonzero, the block commutes with α up to the ratio b_{i'}/b_i, so it is a scalar c with c(b_{i'} − b_i) = 0.
- **Diagonal blocks:** Cauchy–Schwarz/triangle equality gives y_i = b_i[(RX)_μ, α] (V6a; generic y_i give strict inequality, V6b). So X^{(i)}_μ − b_i(RX)_μ commutes with every traceless α and is a scalar c_{μ,i}.
- Hence, for the visible isometry I' (the blocks with b_i ≠ 0): X_μ I' = I'((RX)_μ ⊗ β' + 1⊗c_μ) on D_0⊗C^{m'}, with c_μ Hermitian and commuting with β'.

**V5e (why brackets are needed).** The S_2/S_3 chain alone admits X = Z(Y⊗b + 1⊗c)Z* with m b⁴ = 1 and m > 1 as an exact equality case. So the bracket step is essential.

**Brackets.**
- The relation intertwines products on D_0⊗C^{m'}, so the brackets [X̂'_k, X̂'_l] = iℓ c_kl^n X̂'_n hold there.
- The cross terms vanish because [β', c] = 0.
- Linear independence of 1, X_0, …, X_3 on D_0 (V8d: they are local differential operators with independent coefficient functions) gives, entrywise, b_i² A = b_i B with A_kl^n = R_k^pR_l^q c_pq^n ≠ 0 and B_kl^n = c_kl^p R_p^n.
- So every visible b_i equals the common value b = B/A, and R' = bR is an automorphism of A_{4,12}.

**Automorphism classification (V7a-V7c).**
- An automorphism φ preserves the derived ideal d = span(E_2, E_3).
- ad(φE_0)|_d = φ ad(E_0)|_d φ^{-1} = 1, and ad(aE_0 + bE_1 + δ)|_d = aI + bJ, so a = 1 and b = 0.
- ad(φE_1)|_d is similar to J, with eigenvalues ±i, so φE_1 = εE_1 + δ_1, ε = ±1.
- The remaining equations give δ_1 = ±Jδ_0, and M = φ|_d commuting with J (ε = 1) or anticommuting with it (ε = −1).

**O(w) (V7d).** The rows of φ/b must be diag(w)-orthonormal. Orthogonality of row 0 to rows 2 and 3 gives δ_0 = 0 (M is invertible), similarly δ_1 = 0. The norm of row 0 gives b² = 1. On d:
- for the Lorentzian signature (w_2 ≠ w_3), M ∈ {±1, ±diag(1,−1)};
- for Euclidean signature on d, M ∈ O(2) (rotations if ε = 1, reflections if ε = −1).

The overall sign of w is immaterial (V7e). sympy's generic `solve` on the unstructured 16-unknown system dropped the identity branch (recorded in the JOURNAL), so the check uses the structured ad-eigenvalue reduction instead.

**Multiplicity one.**
- τ = m' b⁴ = 1, so m' = 1.
- [c_k, c_l] = 0 gives c_kl^p c_p = 0, so c_2 = c_3 = 0.
- U := I' satisfies X_μ U = U X''_μ on D_0, with X''_0 = X_0 + c_0, X''_1 = εX_1 + c_1, and X''_2, X''_3 = M(X_2, X_3).

**Essential self-adjointness and irreducibility.**
- X_0 and X_1 generate the dilation and rotation groups, which leave D_0 invariant. So D_0 is a core, by the argument the manuscript uses for the Schwartz space (L146).
- Multiplication by a real linear f satisfies (f ± i)D_0 = D_0, so it is essentially self-adjoint on D_0.
- The intertwining passes to closures (by closedness), then to resolvents (X̄'' − z is onto), then to the unitary groups.
- So ran U is invariant under all four unitary groups, and P = UU* commutes with them.
- By the Weyl-pair paragraph (L164: an operator commuting with X_2, X_3 is a multiplication; one commuting with dilations and rotations is constant), P = 1.
- So U is unitary, m = 1 and K = 0.

**Implementer.**
- spec(X_1) = ℓZ (Weyl-pair paragraph) and U unitary give spec(εX_1 + c_1) = ℓZ, so c_1 ∈ ℓZ.
- U' = U_{α,n}O, with ℓα = −c_0, ℓn = c_1 and O = M as an orthogonal map of the plane (det O = ε), satisfies U'^* X_k U' = X''_k (V8e-V8g).
- So U'^*U commutes with all four unitary groups and is a unimodular constant, which gives U D_0 = D_0.

**Conclusion.** σ = Ad U is an automorphism (m = 1, K = 0). L has item 206's gauge-covariance property with this U, so item 206 gives T = T_c + κ.

### Step 4: the witness

**Parity (V9a).** Z sends mode n in block 1 to the angular mode 2n, and in block 2 to 2n+1. Multiplication by cos θ or sin θ shifts the mode by ±1 (exact identity), which flips parity. So Z*X_2Z and Z*X_3Z are block off-diagonal, and Z*(−i∂_θ)Z = diag(2L, 2L+1).

**Exclusion of L_2.** For L_2 (factorized with R ∝ 1 and β = 2^{-1/4}·1), the S_3 step gives 0 = Σ b³ X^{(i)}_2 = (RX)_2 + y. This is impossible, because R has a nonzero row 2 and X_0, …, X_3, 1 are independent.

### Step 5: the plane-splitting example (S_4 alone does not force factorization)

**The map.** Take m = 6, with blocks indexed by pairs p<q, and L(a)_k = I(a_k ⊗ E_k)I*, where E_k is the projection onto the pairs containing k.

**S_4 is preserved.** [La_k, La_l] = I([a_k,a_l]⊗e_kl)I*, so S_4 is preserved exactly for every w (V10a), and the coefficients are not factorized (V10b).

**S_3 step.** J_μ(La) = Σ_{ν≠μ} w_ν I_{μν}[a_ν,[a_μ,a_ν]]I_{μν}^* (V10c). The s-coefficient for a_j = A, a_μ = sC gives I_{jμ}^* X_μ I_{jμ} = X_μ + y_μ.

**S_2 step.** Take j ∈ {2,3} such that the remaining w are equal. For α e_j:

  ‖[X_μ, I(α⊗E_j)I*]‖² ≥ Σ_{p≠j} ‖[I_{jp}^* X_μ I_{jp}, α]‖² ≥ ‖[X_μ, α]‖².

Equality then gives no leak, scalar off-diagonal blocks, and I_{jp}^*X_μI_{jp} scalar for p ∉ {j, μ}. So X_μ (μ ≠ j) acts on the three j-pairs as X_μ⊗e_{jμ} + 1⊗C_μ.

**Trace obstruction.**
- With q the other element of {2,3}, [X_0, X_q] = iℓX_q on that space becomes X_0⊗[e_{j0}, C_q] + X_q⊗[C_0, e_{jq}] + [C_0, C_q] = iℓ(X_q⊗e_{jq} + C_q).
- The cross product of X_0⊗e_{j0} and X_q⊗e_{jq} vanishes because e_{j0}e_{jq} = 0 (V10e).
- Linear independence gives [C_0, e_{jq}] = iℓ e_{jq}, which is impossible: the traces are 0 and iℓ (V10d).

### Avenues of the obstruction fork (author directive 2026-10-15/11-20)

This package is positive, with a bounded remainder. The hypotheses used and their relaxations:

1. **Spatial form σ = σ_I.** Relaxation: the classification of one-to-one homomorphisms of U_0. Not explored here: it is group-theoretic and possibly literature-dependent (SME leads Dye / Kallman / Hahn–O'Meara, not verified). The det-twisted homomorphisms show that the spatial form is not automatic.
2. **Factorized coefficients for m ≥ 2.** Explored as far as the plane-splitting example (excluded). General B_kl is open. The S_3 s-coefficient gives partial-trace relations Σ_μ w_μ tr(M_μ^{(jk)} ⟨v|X̂_μ|u⟩), and the trace-of-bracket mechanism of Step 5 is the natural generalisation.
3. **Linear I.** The antilinear case should be analogous: R' becomes an anti-automorphism, φE_0 = −E_0, and complex conjugation is in the implementer. Not written.
4. **Affinity, κ.** Unchanged (review-208 avenues 2-3).

Ranked list of open avenues (derivation-first) is given under "Remaining open step".

### Literature

None was cited or relied on. Every step is an elementary operator or trace identity, a finite Lie-algebra computation, or a standard essential-self-adjointness fact (core theorem, as already used in the manuscript at L146). The SME scout leads for §2(a) were read as pointers only and are not independently verified here.

## Claim classification

| # | Claim | Class |
|---|---|---|
| 1 | σ_I is a one-to-one homomorphism into U_0, onto exactly when m = 1 and I is unitary with I D_0 = D_0; witness and compression examples | established |
| 2 | σ_I-covariant L: finite-rank part I(a⊗B_kl)I* + Tr(a)G_kl | established (commutant) |
| 3 | S_3 = −(1/g²)Σ w Tr(X J(a)); single-label S_2 formula; J O(w)-covariant | established identities |
| 4 | S_3 lemma with traceless tests | established |
| 5 | Factorized class: (A) + σ_I-covariance + ΔS-invariance ⇒ m = 1, U unitary, U = λU_{α,n}O, U D_0 = D_0, σ = Ad U, T = T_c + κ | conditional result (DERIVED sub-lemma within (A), factorized σ_I, non-split w, C = 0, no matter); PROGRAMME-CONDITIONAL for Problem A |
| 6 | Aut(A_{4,12}) ∩ (b·O(w)) ⇒ b² = 1, δ = 0 | established (finite computation) |
| 7 | Witness L_2 excluded by S_3 | established |
| 8 | Plane-splitting preserves S_4 for every w; excluded by S_2 + S_3 | established |
| 9 | Non-factorized m ≥ 2 (general), antilinear I, non-spatial σ, κ, (A) | unresolved |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`. This is an insert-only paragraph immediately before the two-line anchor

```
\paragraph{Missing step.}
An error-controlled identification of the algebraic inclusion generated
```

- The anchor is unique at PRE L1987-L1988. The bare heading `\paragraph{Missing step.}` occurs 9 times and is never used as the anchor.
- The preceding bytes are the item-208 closer "...derive the dictionary assumption, and close nothing in Problem~A." followed by CRLF CRLF. The generator asserts this and asserts that the item-208 sentence "that is one-to-one but not onto is not covered" lies within the preceding 4000 B.
- Nothing is replaced, and every existing sentence stays. The item-208 sentence "A homomorphism ... that is one-to-one but not onto is not covered." remains literally true of item 208; the new paragraph supersedes it in scope (compare review-208 finding 3 for item 206).
- No status line or status token is in the payload. The closer has the items 202-208 form "...and close nothing in Problem~A." (count 26 → 27).
- Labels: only `\ref{def:rhoD}` (verified; defined in ch06). There are no new labels, no `\cite`, and no numbers that are not derived in the text.
- **Stale passages elsewhere:** none. The ledger and frontier records of item 208 that say "S_2, S_3 not examined" are history records and need no edit; the integrator's ledger entry for 209 should state the scope below.

The LaTeX block below is byte-identical to `payload_src_r1.tex` (LF; the integrator splices the CRLF form INS):

```latex
\paragraph{One-to-one endomorphisms of the gauge group of the rank-\(4\) point and the terms \(S_2\) and \(S_3\).}
Keep the background with its signs \(w_k\), not of split signature, the domain \(\mathcal D_0\), the group \(\mathcal U_0\), the configurations \(Y=X+\mathsf a+c\), the difference \(\Delta S\), the affinity property, the terms \(S_2\), \(S_3\) and \(S_4\) of the paragraphs on quadratic fluctuations, on the third-order term and on the fourth-order term, the class, the reflections \(R_v\) and the unitary \(\mathcal Z\) of the preceding paragraph.
Replace its automorphism by a homomorphism \(\sigma\) of \(\mathcal U_0\) into itself that is one-to-one, with \(L(V\mathsf fV^*)=\sigma(V)\,L(\mathsf f)\,\sigma(V)^*\) for every \(V\in\mathcal U_0\) and every fluctuation \(\mathsf f\).
For a linear isometry \(\mathcal I\) of \(\mathcal H\otimes\mathbb C^m\) into \(\mathcal H\) with \(\mathcal I(\mathcal D_0\otimes\mathbb C^m)\subset\mathcal D_0\), the map
\[
\sigma_{\mathcal I}(V)=\mathcal I(V\otimes1)\mathcal I^*+1-\mathcal I\mathcal I^*
\]
is such a homomorphism, onto exactly when \(m=1\) and \(\mathcal I\) is a unitary with \(\mathcal I\mathcal D_0=\mathcal D_0\), since otherwise some \(R_v\) is not an image.
It is the homomorphism of the preceding paragraph for \(m=2\) and \(\mathcal I=\mathcal Z\); for \(m=1\) it contains the compression with \((\mathcal If)(\psi(\zeta))=(\lvert\zeta\rvert/(\lvert\zeta\rvert+1))^{1/2}f(\zeta)\), where \(\psi(\zeta)=(\lvert\zeta\rvert+1)\,\zeta/\lvert\zeta\rvert\), and \(\mathcal If=0\) on \(\lvert\zeta\rvert\le1\).
Let \(\sigma=\sigma_{\mathcal I}\) and \(\mathcal K=(1-\mathcal I\mathcal I^*)\mathcal H\).
The finite-rank part \(F\) of the \(k\)-th component of \(L\) applied to the fluctuation with \(P_u\) in the label \(l\) and zero elsewhere commutes with every \(\sigma(V)\) for which \(V\) maps the line of \(u\) to itself; these act on the range of \(\mathcal I\) as \(\mathcal I(V\otimes1)\mathcal I^*\), without nonzero invariant vectors, and as \(1\) on \(\mathcal K\), so \(F=\mathcal I(P_u\otimes B)\mathcal I^*+G\) with a Hermitian \(m\times m\) matrix \(B\) and \(G\) of finite rank on \(\mathcal K\), and covariance makes \(B=B_{kl}\) and \(G=G_{kl}\) independent of \(u\).
Since \(G_{kl}\) and the scalar part enter through \(\operatorname{Tr}\mathsf a_l\), for fluctuations \(\mathsf a\) whose components have trace zero
\[
L(\mathsf a)_k=\sum_l\mathcal I\bigl(\mathsf a_l\otimes B_{kl}\bigr)\mathcal I^* ,
\]
and for \(m=1\) each \(B_{kl}\) is a real number.
Call the coefficients factorized when \(B_{kl}=R_k{}^l\beta\) with a real matrix \(R\) and a Hermitian \(\beta\), which in a suitable basis of \(\mathbb C^m\) is \(\operatorname{diag}(b_1,\dots,b_m)\); for \(m=1\) they always are, and the map \(\mathsf a\mapsto2^{-1/4}\mathcal Z(\mathsf a\otimes1)\mathcal Z^*\) of the preceding paragraph is of this kind.
The third-order term is the derivative of the fourth-order term in the direction of the background,
\[
S_3=-\frac{1}{g_{\mathrm{YM}}^2}\sum_\mu w_\mu\operatorname{Tr}\bigl(X_\mu\mathsf J_\mu(\mathsf a)\bigr),\qquad
\mathsf J_\mu(\mathsf a)=\sum_\nu w_\nu\bigl[\mathsf a_\nu,[\mathsf a_\mu,\mathsf a_\nu]\bigr],
\]
with \(\mathsf J\) of finite rank, built from the fluctuation alone, and \(\mathsf J(R\mathsf a)=R\,\mathsf J(\mathsf a)\) when \(R^{\mathsf T}\operatorname{diag}(w)R=\operatorname{diag}(w)\); for a fluctuation \(\alpha\) in the single label \(j\),
\[
S_2=\frac{w_j}{2g_{\mathrm{YM}}^2}\sum_{\mu\neq j}w_\mu\,\lVert[X_\mu,\alpha]\rVert_{\mathrm{HS}}^2 .
\]
If symmetric operators \(Y_k\) on \(\mathcal D_0\) give \(\sum_kw_k\operatorname{Tr}(Y_k\mathsf J_k(\mathsf a))=0\) for every fluctuation with components of trace zero, each \(Y_k\) is a real multiple of the identity on \(\mathcal D_0\): for orthonormal \(u,v,v'\in\mathcal D_0\), \(A=P_u-P_{v'}\) and \(C\) equal to \(|u\rangle\langle v|+|v\rangle\langle u|\) or to \(\mathrm i(|u\rangle\langle v|-|v\rangle\langle u|)\), one has \([A,[A,C]]=C\), the coefficient of \(s\) for \(\mathsf a_j=A\), \(\mathsf a_k=sC\) is \(-w_jw_k\operatorname{Tr}(Y_kC)\), and the argument of the paragraph on configuration-dependent symmetries applies.
Now let \(T\) be affine with this covariance property, preserve \(\Delta S\), and have factorized coefficients.
Each fluctuation has one with components of trace zero and the same commutators, also after applying \(R\), obtained by subtracting \(\operatorname{Tr}(\mathsf a_l)P_{v}\) with \(v\) orthogonal to all ranges; as \(\mathcal I\) is an isometry, the fourth-order terms give \(\tau S_4[R\mathsf a]=S_4[\mathsf a]\) with \(\tau=\sum_ib_i^4\), not zero since \(S_4\) is not, so the argument of the paragraph on affine gauge-covariant transformations makes \(\tau^{1/4}R\) preserve \(\operatorname{diag}(w)\); rescaling, \(R^{\mathsf T}\operatorname{diag}(w)R=\operatorname{diag}(w)\) and \(\tau=1\).
With \(\mathcal I_i=\mathcal I(\,\cdot\otimes e_i)\) and \(X^{(i)}_\mu=\mathcal I_i^*X_\mu\mathcal I_i\), one has \(\mathsf J(L\mathsf a)=\mathcal I(\mathsf J(R\mathsf a)\otimes\beta^3)\mathcal I^*\), so the third-order terms and the statement above give real \(y_\mu\) with
\[
\sum_ib_i^3X^{(i)}_\mu=(RX)_\mu+y_\mu\quad\text{on }\mathcal D_0 .
\]
Choose \(j\) with the \(w_\mu\), \(\mu\neq j\), all equal, which the signature allows, and take \(\mathsf a\) with \(R\mathsf a=\alpha\) in the label \(j\) alone, \(\alpha\) of trace zero.
Then \(L(\mathsf a)\) is \(\Phi=\mathcal I(\alpha\otimes\beta)\mathcal I^*\) in the label \(j\), \(S_2\) of \(\mathsf a\) about \(X\) equals \(S_2\) of \(\alpha\) about \(RX\), and with \(P=\mathcal I\mathcal I^*\), \(\hat X_\mu=\mathcal I^*X_\mu\mathcal I\),
\[
\begin{aligned}
\lVert[X_\mu,\Phi]\rVert_{\mathrm{HS}}^2&=\lVert[\hat X_\mu,\alpha\otimes\beta]\rVert_{\mathrm{HS}}^2+2\,\lVert(1-P)X_\mu\mathcal I(\alpha\otimes\beta)\rVert_{\mathrm{HS}}^2\\
&\ge\sum_ib_i^2\,\lVert[X^{(i)}_\mu,\alpha]\rVert_{\mathrm{HS}}^2
\ge\Bigl\lVert\sum_ib_i^3[X^{(i)}_\mu,\alpha]\Bigr\rVert_{\mathrm{HS}}^2=\lVert[(RX)_\mu,\alpha]\rVert_{\mathrm{HS}}^2 ,
\end{aligned}
\]
the last step by the Cauchy--Schwarz inequality and \(\tau=1\).
The second-order terms therefore force equality throughout for \(\mu\neq j\), and the same comparison in another label, whose other terms are then equalities, gives it for \(\mu=j\).
Equality gives \((1-P)X_\mu\mathcal I_i=0\) when \(b_i\neq0\); \(\mathcal I_i^*X_\mu\mathcal I_{i'}=0\) for \(i\neq i'\) when exactly one of \(b_i,b_{i'}\) vanishes, and a multiple of the identity, zero unless \(b_i=b_{i'}\), when neither does; and \(X^{(i)}_\mu=b_i(RX)_\mu+\mathsf c_{\mu,i}\) with real \(\mathsf c_{\mu,i}\).
So for the isometry \(\mathcal I'\) carried by the \(m'\) indices with \(b_i\neq0\), with \(\beta'\) the corresponding part of \(\beta\),
\[
X_\mu\mathcal I'=\mathcal I'\bigl((RX)_\mu\otimes\beta'+1\otimes\mathsf c_\mu\bigr)\quad\text{on }\mathcal D_0\otimes\mathbb C^{m'},
\]
with Hermitian matrices \(\mathsf c_\mu\) commuting with \(\beta'\).
The brackets of \(\mathcal A_{4,12}\) pass through this relation, and since \(1\) and the \(X_n\) are linearly independent on \(\mathcal D_0\), \(R_k{}^pR_l{}^qc_{pq}{}^n\beta'^2=c_{kl}{}^pR_p{}^n\beta'\) and \(c_{kl}{}^p\mathsf c_p=[\mathsf c_k,\mathsf c_l]/(\mathrm i\ell)\).
Hence all \(b_i\) with \(b_i\neq0\) equal one \(b\), and \(R'=bR\) is an automorphism of \(\mathcal A_{4,12}\); the image of \(E_0\) acts as the identity on \(\operatorname{span}(E_2,E_3)\) and that of \(E_1\) with eigenvalues \(\pm\mathrm i\), so \(R'E_0=E_0+\delta_0\) and \(R'E_1=\pm E_1+\delta_1\) with \(\delta_0,\delta_1\in\operatorname{span}(E_2,E_3)\), and orthonormality of the rows of \(R=R'/b\) for \(\operatorname{diag}(w)\) gives \(\delta_0=\delta_1=0\) and \(b^2=1\).
Then \(m'b^4=\tau=1\) gives \(m'=1\), the \(\mathsf c_\mu\) are numbers with \(\mathsf c_2=\mathsf c_3=0\), and \(U=\mathcal I'\) satisfies \(X_\mu U=U X''_\mu\) on \(\mathcal D_0\) with \(X''=R'X+\mathsf c\), where \(X''_0=X_0+\mathsf c_0\), \(X''_1=\pm X_1+\mathsf c_1\) and \(X''_2,X''_3\) are real combinations of \(X_2,X_3\).
Each \(X''_\mu\) and each \(X_\mu\) is essentially self-adjoint on \(\mathcal D_0\), which is invariant under the dilations and rotations and under multiplication by \(f\pm\mathrm i\) and its inverse for real linear \(f\), so the relation passes to the closures, their resolvents and their unitary groups.
The range of \(U\) is then invariant under the unitary groups of all \(X_\mu\), so by the irreducibility of the paragraph on Weyl pairs \(U\) is a unitary, \(m=1\) and \(\mathcal K=0\).
The spectrum \(\ell\mathbb Z\) of \(X_1\) gives \(\mathsf c_1\in\ell\mathbb Z\), and \(U_{\alpha,n}O\), with \(\ell\alpha=-\mathsf c_0\), \(\ell n=\mathsf c_1\) and \(O\) the orthogonal map of the plane realising \(R'\) on \(X_2,X_3\), satisfies the same relation, so \((U_{\alpha,n}O)^*U\) commutes with the unitary groups of all \(X_\mu\) and is a unimodular constant.
Hence \(U\mathcal D_0=\mathcal D_0\), \(\sigma(V)=UVU^*\) is an automorphism, \(L\) has the gauge-covariance property of the paragraph on affine gauge-covariant transformations with this \(U\), and \(T=T_{\mathrm c}+\kappa\) with \(T_{\mathrm c}\) in the class.
In particular no homomorphism \(\sigma_{\mathcal I}\) that is not onto carries such a \(T\) for \(m=1\), and for \(\mathcal I=\mathcal Z\) no factorized covariant map does; for \(2^{-1/4}\mathcal Z(\,\cdot\otimes1)\mathcal Z^*\) already the third-order term excludes it, as multiplication by \(\zeta_1\) or \(\zeta_2\) changes the parity of the angular mode, so that the diagonal blocks of \(\mathcal Z^*X_2\mathcal Z\) vanish and \((RX)_2\) would be a multiple of the identity.
The fourth-order term alone does not force factorized coefficients: for \(m=6\), with the indices labelled by the pairs \(p<q\) of labels, \(\mathcal I_{pq}\) the corresponding parts of \(\mathcal I\), \(e_{pq}\) the projection onto the pair and \(E_k\) the projection onto the three pairs containing \(k\), the covariant map with \(B_{kl}=\delta_{kl}E_k\) has \([L(\mathsf a)_k,L(\mathsf a)_l]\) equal to \(\mathcal I([\mathsf a_k,\mathsf a_l]\otimes e_{kl})\mathcal I^*\) and preserves \(S_4\) for every \(w\).
The second- and third-order terms exclude it: for \(j\in\{2,3\}\) with the \(w_\mu\), \(\mu\neq j\), equal and \(q\) the other element of \(\{2,3\}\), the third-order term gives \(\mathcal I_{j\mu}^*X_\mu\mathcal I_{j\mu}=X_\mu+y_\mu\), for \(\alpha\) of trace zero in the label \(j\), \(\lVert[X_\mu,\mathcal I(\alpha\otimes E_j)\mathcal I^*]\rVert_{\mathrm{HS}}^2\) is at least the sum over the three pairs \(jp\) of \(\lVert[\mathcal I_{jp}^*X_\mu\mathcal I_{jp},\alpha]\rVert_{\mathrm{HS}}^2\), hence at least \(\lVert[X_\mu,\alpha]\rVert_{\mathrm{HS}}^2\), so the second-order term forces equality and, as above, each \(X_\mu\), \(\mu\neq j\), acts on the three pairs containing \(j\) as \(X_\mu\otimes e_{j\mu}+1\otimes C_\mu\) with a Hermitian \(C_\mu\), and \([X_0,X_q]=\mathrm i\ell X_q\) then requires \([C_0,e_{jq}]=\mathrm i\ell e_{jq}\), whose two sides have traces \(0\) and \(\mathrm i\ell\).
These are an exact derivation, for the homomorphisms \(\sigma_{\mathcal I}\) with factorized coefficients and from the affinity property, the second-, third- and fourth-order terms of the kinetic action and the irreducibility of the \(X_k\), that \(\sigma_{\mathcal I}\) is onto and implemented by a unitary \(U\) with \(U\mathcal D_0=\mathcal D_0\), so that the paragraph on affine gauge-covariant transformations applies, an exact exclusion of the recorded non-factorized example, and exact symbolic and finite-matrix computations.
They do not treat coefficients for \(m\ge2\) that are neither factorized nor of that example, isometries \(\mathcal I\) that are antilinear, one-to-one homomorphisms that are not of the form \(\sigma_{\mathcal I}\), for instance those acting on a line of \(\mathcal K\) by a power of the determinant, or gauge covariance through unitaries outside \(\mathcal U_0\), remove the affinity property or the constant shift \(\kappa\), treat the maps \(\mathcal Y(1\otimes\mathsf V)\mathcal Y^*\) beyond the statements above or an interacting action, prove that the stated symmetry class is the full symmetry group of the action, derive the selection of \(\mathsf j_{\mathrm P}\), identify the generator of the flow with \(H_D\) of Definition~\ref{def:rhoD}, derive the dictionary assumption, and close nothing in Problem~A.
```

## Verification scripts

All scripts are in `proposals/209-a-rank4-affinity-injective/`. Run them from the repository root or from the folder, with `python -B`.

| Script (sha1) | Checks |
|---|---|
| `verify209_r1.py` (e2759dae…) | 200 checks: V1 (S_3/S_4/S_2 identities, 7 w patterns), V2 (O(w) covariance + teeth), V3 (S_3 lemma + teeth), V4 (factorized J/K + non-factorized teeth), V5 (HS decomposition, chain, strictness teeth, equality case), V6 (CS equality + teeth), V7 (Aut ∩ O(w)), V8 (operator brackets, independence, U_{α,n}, O(2) implementers), V9 (witness parity, Z isometry), V10 (plane splitting), V11 (choice of j + split-w teeth), V12 (traceless representatives), V13 (compression isometry) |
| `make209_r1.py` (3b788267…) | kit selftest; PRE pin; anchor uniqueness and position after item 208; LF→CRLF payload with independent re-derivation; escape survival with control; explicit backslash counts (alpha, beta, rangle, rVert, aligned); delimiter balance; 21 content pins; overclaim tokens with control; status-token and label guards with controls; kit guards and positive controls; anchor-uniqueness, wrong-anchor, blank-line-join and idempotence controls; insert-only by slicing; writes `appH-spliced-r1.tex` and `splice-r1.txt` |
| `test_pins_r1.py` (fc5532fe…) | PRE/SRC/INS/POST pins, CRLF-only INS, insert-only, closer 26 → 27, position after item 208, controls |
| `baseline209_r1.py` (beeb4594…) | out-of-repo compile of PRE: 547 pp, 0 overfull, closer 26 |
| `cert209_r1.py` (bcf81326…) | out-of-repo compile of POST: pages, overfull > 2pt = 0, undefined = 0, 11 unique probes = 1, closer 27, 6 negative probes = 0 with controls, git diff --check with control, scratch removed |

### Reproduction pack (exact commands and expected invariant output)

```
python -B proposals/209-a-rank4-affinity-injective/verify209_r1.py              -> VERIFY209-R1 PASS, 200 PASS, 0 FAIL   (n=6 m=2 seed=209)
python -B proposals/209-a-rank4-affinity-injective/verify209_r1.py 5 3 7        -> VERIFY209-R1 PASS, 200 PASS, 0 FAIL
python -B proposals/209-a-rank4-affinity-injective/verify209_r1.py 8 2 31       -> VERIFY209-R1 PASS, 200 PASS, 0 FAIL
python -B proposals/209-a-rank4-affinity-injective/verify209_r1.py 4 4 99       -> VERIFY209-R1 PASS, 200 PASS, 0 FAIL
python -B proposals/209-a-rank4-affinity-injective/make209_r1.py                -> exit 0; SELFTEST PASS (23 positive controls fired ...)
python -B proposals/209-a-rank4-affinity-injective/test_pins_r1.py              -> ALL PINS VERIFIED
python -B proposals/209-a-rank4-affinity-injective/baseline209_r1.py            -> Output written: 547 pages; Overfull hbox: total 0, > 2.0pt 0
python -B proposals/209-a-rank4-affinity-injective/cert209_r1.py                -> CERT209-R1 PASS (551 pages, Overfull total 0, max 0.000pt, 0 undefined, closer 27)
```

Key invariants:
- **V1a:** the t³ coefficient of K(X+ta) equals −Σ w Tr(X J(a)) to 1e-8 relative, for all 7 w patterns, split included.
- **V3c:** the s-coefficient equals −w_jw_k Tr(Y_kC).
- **V5a:** ‖[X,Φ]‖² = ‖[X̂, α⊗β]‖² + 2‖leak‖².
- **V5e:** the equality case with m > 1 exists, so the bracket step is necessary.
- **V7d:** b² = 1 and δ = 0 in every branch; Lorentzian M ∈ {±1, ±diag(1,−1)}.
- **V10a:** S_4 is preserved by plane splitting for every w.
- **V10d:** tr[C, e] = 0 ≠ iℓ.

**Mechanics:**
- `payload guards: CLEAN`; CTRL-FIRED: closure-claim, process-language, new-label, escape-tail, inline-split, double-backslash-cmd, orphan-name (plus the kit's other controls in `make209_r1-output.txt`).
- PRE `5beb9bdcf2bf702770f1c8e5c2b6580f761b236e`, 1,248,591 B.
- SRC `f4fb617dc5e65b449b030a3f30023ff9e5bf3a9f`, 12,500 B (LF, ASCII, 62 lines).
- INS `561549ff4b9c10319bfc20a3412b8faca48b241d`, 12,564 B, 63 CRLF, trailing blank CRLF.
- POST `eefe0b303ac09e34461a56d5809c018222341362`, 1,261,155 B (= PRE + INS); anchor PRE L1987 → POST L2050; payload at POST L1987-L2049.
- CERT: 551 pages (PRE 547); Overfull hbox total 0, > 2.0pt 0, max 0.000pt; undefined 0; multiply defined 0; git diff --check rc 0, control FIRED; scratch removed.

**Off-default record.** The off-default run (5,3,7) caught a real bug in check V5b: the block extraction ignored the inner Kronecker index. It was fixed, and all four parameter sets now pass. sympy's unstructured automorphism `solve` was replaced (JOURNAL). The math is unaffected: V5b is an inequality check of the pack, not of the payload.

## Decisions Taken

1. **Scope class σ_I (spatial one-to-one homomorphisms).** Chosen over a full classification of one-to-one homomorphisms of U_0. σ_I contains the review's witness and every multiplicity-one compression, it gives an explicit commutant, and it keeps the package verifiable. The alternative (group-theoretic classification, possibly literature-dependent) is recorded as avenue 2 and is not needed for the witness question the review asked.
2. **Factorized coefficients as the multiplicity hypothesis.** For m = 1 it is automatic, so it costs nothing on the multiplicity-one side. For m ≥ 2 it includes the witness map. The plane-splitting example was added to show that (a) S_4 alone does not force factorization and (b) S_2 and S_3 still exclude a non-factorized example. This favours the derivation: the open remainder is narrowed to general non-factorized B.
3. **Kept to linear I.** Antilinear is analogous but adds an anti-automorphism branch; it is deferred as a cheap follow-up (avenue 3) rather than added unverified.
4. **The scalar sector κ was not bundled.** It shares no derivation with the multiplicity question.
5. **Notation.** `\mathcal I` (unused elsewhere in Problem A) for the isometry, avoiding `\mathcal W` (coordinate windows) and `\mathcal U` (item-208 Peirce map). `\mathsf J` for the current. `\mathsf c_\mu` for the matrices, avoiding the structure constants c_{kl}^m and the shifts c.

## Milestone assessment

Routine. This is a derived sub-lemma that removes part of a supplied input (bijectivity of σ) within a stated class. It does not derive a critical-path step and does not close a missing link without new inputs. No MILESTONE.md trigger applies.

## Status-label recommendation

The critical-path set re-derived from ch17 L650-L681 and the ledger is A, B, C, D1, E, F, G-derived, N. Affected labels: none. Problem A stays "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

## Author decision needed

None.

## Remaining open step

To close the original Problem A target, the Missing step (appH L1987) is still needed: an error-controlled identification of the algebraic inclusion generated by K_0 with H_D, for the general matrix model. This package addresses only the symmetry-class sub-chain (items 202-209).

Within that chain, ranked derivation-first:
1. **Non-factorized coefficient families for σ_I with m ≥ 2.** Generalise the Step-5 trace-of-bracket obstruction. Use the S_3 s-coefficient partial-trace relations, then S_2 positivity on inputs with a single output label where available, then [X_0, X_q] traces. Positive-aimed; it completes the multiplicity question for spatial σ.
2. **Classification of one-to-one homomorphisms U_0 → U_0:** spatial σ_I up to characters of det on the complement, and possibly conjugate-linear blocks. Then the twisted cases against S_2/S_3. Group-theoretic; SME leads (Dye, Kallman, Hahn–O'Meara) need verification first.
3. **Antilinear I** (anti-automorphism branch, complex-conjugation implementer). Cheap; expected positive.
4. **Scalar sector κ** (review-208 avenue 2).
5. **Affinity (A)** from scaling or smoothness (review-208 avenue 3).
6. **Bottom:** non-affine T without a tying hypothesis (expected to reproduce the item-204 no-go).

## Special instructions for the gatekeeper

- **Ordinal.** This would be integration ordinal 133, the protocol-3(a) full-scan ordinal. The package is self-contained; all line numbers are PRE lines.
- **Do not assert** that every one-to-one homomorphism of U_0 is onto, or that multiplicity-type covariance is excluded in general. The result is for σ_I with factorized coefficients, plus the one recorded non-factorized example. The payload's overclaim guard forbids "every one-to-one homomorphism".
- **Re-derive:**
  - (i) V1a: S_3 as DK(a)[X];
  - (ii) the S_2 chain and its equality conditions, especially the off-diagonal case analysis and that the j-choice needs non-split w;
  - (iii) the bracket coefficient comparison b_i²A = b_iB;
  - (iv) that δ_0 = δ_1 = 0 and b² = 1 follow from O(w) for both signature types;
  - (v) the implementer's det O = ε matching;
  - (vi) the plane-splitting trace obstruction, and that both 0 and q differ from j.
- **Check the domain claims:**
  - essential self-adjointness of X_0 + c and of ±X_1 + c on D_0 (invariant-core argument), and of real linear multiplications;
  - that the intertwining passes to unitary groups.
- **Off-default.** Run off-default values of `verify209_r1.py` beyond the four recorded, for example `7 3 5`.
- **κ and (A)** remain supplied or open; the payload says so.
