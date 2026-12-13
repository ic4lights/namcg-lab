# Proposal 206-a-rank4-affinity-cfg-independent, round 2

Revision round. No new mathematics: review-r1 (ACCEPT WITH REQUIRED REVISIONS) findings 1 and 2 are adopted verbatim from the review's corrected snippet, and the optional finding 3 is adopted as two further one-clause wording changes. The four changes are byte replacements in four lines of the r1 payload source (15, 17, 33, 35); every other payload byte is unchanged. The per-finding response table is in Research and reasoning, section R.

## Result

**Achieved: a conditional reduction of a general T to class P, with an exactly identified remainder.** Work on the configuration set of the item-204 paragraph, Y = X + a + c: a_k is finite-rank Hermitian with range in D_0, and c_k is a real scalar. Write U_0 for the gauge group of unitaries V such that V-1 has finite rank and V-1, V^*-1 have ranges in D_0. Let T be a transformation of the configurations with the following properties:

- **(A) affinity.** T(X+f) = X + L f, where f = a + c and L is real-linear on fluctuations and does not depend on the configuration. This contains T(X) = X.
- **(G) gauge covariance with an implementing U.** There is a U, unitary or antiunitary with U D_0 = D_0, such that L(V f V^*) = W L(f) W^* with W = U V U^*, for all V in U_0 and all fluctuations f. This is implied by full covariance, T(VYV^*) = W T(Y) W^*.
- **(S) kinetic action.** ΔS(T(Y)) = ΔS(Y).

Then:

1. **(commutant)** L(a+c)_k = R_k^l U a_l U^* + μ_k^l Tr a_l + M_k^l c_l, where R, μ and M are real constant 4x4 matrices.
2. **(quartic term)** R^T diag(w) R = diag(w). This follows from S_4 alone, through Λ²G = Λ²diag(w) (by coefficient extraction, the Jacobi identity and the Bianchi identity), then G = ±diag(w), and then G = +diag(w) by Sylvester's law of inertia, since w is not of split signature.
3. **(item-204 lemma finishes)** Define T_c(Y)_k = R_k^l U Y_l U^* + C_k, with C_k = X_k - R_k^l U X_l U^*. This is of the conjugation form with constant parameters (class P), it satisfies T_c(X) = X, and it preserves ΔS. By the integrated item-204 lemma, T_c is of the recorded form and lies in the class.
4. **(remainder)** T = T_c + κ, where κ(Y)_k = μ_k^l Tr a_l + (M-R)_k^l c_l is a configuration-dependent multiple of the identity. T is of the recorded form exactly when κ = 0, that is, when L maps finite-rank fluctuations to finite-rank fluctuations and acts on the constant shifts by R.
   - κ is not excluded by any of the three conditions of the open step. For example, Y_0 ↦ Y_0 + Tr a_2 satisfies (A), (G) with U = 1, (S), and the bracket condition.
   - So under (A)+(G) the open step holds exactly modulo configuration-dependent constant shifts that are linear in (Tr a_l, c_l). The bracket condition is not used.

**Elements of the class itself.** Every class element whose U maps D_0 onto itself satisfies (A) and (G), with L = R⊗Ad U (r2, finding 1: the manuscript does not establish U D_0 = D_0 for every pair (R,U); L1847 records it only for R = 1, and for an element with U D_0 ≠ D_0 T is not a map of the configurations, so (A) and (G) are undefined). The listed instances do preserve D_0:
- the flow, with U = h_P^{it}, whose compensating constant shift of X_0 enters only through T(X)=X;
- when all w_k are equal, the E_1 rotations with the label-(2,3) rotation.

Their configuration-dependent versions fail (A); this includes T_s for s≠0 and g≢0. For s≠0 and δ≠0, T'_s is affine only for linear g, g(x)=γx (recall g(0)=0), and then, for γ≠0, its linear part f ↦ f + sγ<u,f_2u>δ fails (G); if sγδ = 0, T'_s is the identity, which satisfies (G) (r2, finding 2). So the hypothesis is not defined to equal the conclusion. It is a statement about the linear part and its intertwining with the gauge group. It does not mention R, the absence of non-conjugation parts, O(w), or the requirement that U X U^* be affine in X.

**Classification:** conditional result (an exact derivation under the input hypotheses (A), (G), (S)). It closes nothing in Problem A. The weakest input is (G)'s *implementing* U, which is recorded as the first open avenue.

## Target and status

- **Edge.** `A.map.rank4-affinity-cfg-independent` (frontier L2207; minted post-129 from review-204-r2 avenue 1 and review-204-r1 finding 3). State: untried. Rank 4.
- **Problem A, appH L15-20 (unchanged).** "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- **Critical-path set.** ch17 lists A, B, C, D1, E, F, G-derived, N. This was re-derived in the item-204 review from ch17 L703-706; I did not re-read ch17 in full in this package (see Source reading).
- **Original target of the step.** This is the item-202 open step at appH L1798-1809: every transformation that preserves the kinetic action, preserves the A_{4,12} brackets up to sign and fixes the background is of the recorded form. Item 204 showed (bounded negative, h1-h4) that the step is false without a hypothesis tying T's values together, and derived the class-P lemma (appH L1867-1876). This package supplies the tying hypothesis and the reduction to class P.
- **Dependencies.**
  - the item-204 lemma (integrated, L1867-1876);
  - the item-203 reading T(X)=X (L1838) and the description of the class as the stabilizer pairs (R,U) (L1836);
  - the class definition with R^T diag(w) R = diag(w) (L1354);
  - S_4 (L1734-1737);
  - D_0 and the configuration set (L1846-1848).
- **Classification of this result.** PROGRAMME-CONDITIONAL, conditional on the input hypotheses (A) and (G). It is not DERIVED for the open step itself.

## Source reading

- **Mode.** Digest + targeted reads. The digest is dirty because accepted integrations are uncommitted, so I read the working-tree files directly. I did not claim a full scan.
- **PRE re-hashed live.** sha1 4d65cdfa1000ea3c888b2863c7e5e9cd53739d12, 1,224,169 B. This matches the dispatch pin.
- **appH read in full.**
  - L144-171: realization, Weyl pairs, irreducibility at L168;
  - L1336-1381: the class at L1354-1361 and the Y-maps at L1374;
  - L1669-1700: S_3;
  - L1731-1756: S_4 and the all-orders lifted family;
  - L1786-1881: items 202, 203 and 204 and the anchor.
- **Other files.**
  - proposals/204: review-r2 (full) and review-r1 findings 1-5 (L95-116);
  - the 204 r2 make, test_pins and cert scripts, used as templates;
  - frontier entries `A.map.rank4-affinity-cfg-independent` and `-reallinear` (L2207-2245) and the post129 decision record (L7);
  - ledger headers ## 202 to ## 205 (located; I relied on the 204 review for their content).
- **Not read this package.** proposals/203 review-r2 avenue 1 and proposals/202 review-r2 L100-112. The frontier quotes them as pointers: "cubic-term invariance then Der = ad / Aut^0 inner". This package does not use the Der = ad route, because the reduction goes through the commutant and S_4, so nothing in it relies on those passages. ch17 was not re-read beyond the item-204 review's quotation.
- **Unreadable files:** none.
- **Label used.** `def:rhoD` only, checked with label_index: defined at ch06 L133, and already used at appH L1253, L1321, L1394 and L1451. There is no `\cite`.

## Research and reasoning

### R. Response to review-r1 (per finding)

| Finding | Severity | Action in r2 | Where | Verification |
|---|---|---|---|---|
| 1. "The elements of the class that fix \(X\) have both properties" asserts U D_0 = D_0 for every (R,U), which the manuscript does not establish (L1847 only for R = 1) | minor, required | Adopted verbatim: "The elements of the class whose \(U\) maps \(\mathcal D_0\) onto itself have both properties, with". The listed instances (flow, E_1 rotations) are kept; both preserve D_0 (review-r1, and §0 below). Proposal Result, C1 and D1 narrowed the same way. | payload line 15 (F1) | V8 finding 1 (snippet byte match); test_pins NEW/OLD probes; make NEG probes; cert probe `onto itself have both properties` = 1, negative `The elements of the class that fix` = 0 |
| 2. T'_s sentence: coefficient is sγ for g(x)=γx, and the claim fails when sγδ = 0 (T'_s is the identity) | minor, required | Adopted verbatim: "For \(s\neq0\) and \(\delta\neq0\) the map \(T'_s\) is affine only for linear \(g\), \(g(x)=\gamma x\), and then for \(\gamma\neq0\) its linear part \(\mathsf f\mapsto\mathsf f+s\gamma\langle u,\mathsf f_2u\rangle\delta\) is not gauge covariant, since ...". Proposal Result and §0 (two bullets) and C2 corrected to the same qualifiers. | payload line 17 (F2) | V6: g=γx gives the affine linear part with coefficient sγ (max err 2.7e-15 over default and off-default runs); nonlinear g not affine (teeth); the trace mismatch n·sγδ_0(<u,Vf_2V*u> − <u,f_2u>) is nonzero and U-independent for sγδ≠0; for γ=0, s=0 or δ=0 the map is the identity and covariant. V8 finding 2; cert negative `and then its linear part` = 0 |
| 3a. "the choices b_2=b_0 and b_2=b_1" conflicts with the independent scalings | note, optional | Adopted: "taking the same operator in labels \(2\) and \(0\), and then in labels \(2\) and \(1\), shows that". Meaning unchanged: the operator is shared, the scalings stay independent, as in the preceding three-label sentence ("the same operator in two of them"). | payload line 35 (F3a) | cert probe `the same operator in labels` = 1; negative `the choices b` = 0; V0 (r1 V2 stu extraction unchanged) |
| 3b. S_4[b] = S_4[a] for antiunitary U uses reality of the traces | note, optional | Adopted as one appended clause: "..., also for antiunitary \(U\), because each trace \(\operatorname{Tr}(\mathsf C_p\mathsf C_q)\) of a product of anti-Hermitian operators is real." Proof: C_p = [b_l, b_m] is anti-Hermitian and of finite rank, so conj Tr(C_pC_q) = Tr((C_pC_q)^*) = Tr(C_qC_p) = Tr(C_pC_q); for antiunitary U, U C U^* is the C of b and Tr(UYU^*) = conj Tr(Y) for trace-class Y. | payload line 33 (F3b) | V7: max Im Tr(C_pC_q) ≤ 1e-9 and S_4 invariant under unitary and antiunitary U for two signatures; teeth: non-Hermitian inputs give complex traces and the antiunitary equality fails |

No other payload byte changed: r1 and r2 sources have the same 48 lines and differ only in lines 15, 17, 33, 35 (make206_r2 `DIFF` line). Backslashes 434 → 459 (+3, +15, 0, +7), accounted per replacement in V8. INS r1 819dda80… / POST r1 bef10bad… are withdrawn as the review requires.


Round-2 source reading: review-r1 (full), proposal-r1, payload_src_r1.tex, the r1 pack and JOURNAL-r1; appH L1846-1860 re-read for the T'_s definition (g smooth, g(0)=0, δ_2=δ_3=0), which confirms that "linear g" means g(x)=γx. PRE re-hashed live: 4d65cdfa…, 1,224,169 B (unchanged).


### 0. Choice of hypothesis (why these two, and why each simpler candidate fails)
- **Affinity alone (the dispatch's first candidate) does not suffice.**
  - T'_s with g(x)=x, s≠0 and δ≠0 is affine: L(f) = f + s<u,f_2 u>δ, with δ_2=δ_3=0. It fixes X, preserves ΔS and preserves the brackets, but it is not of the recorded form. This is the item-204 argument: T'_1(X+a)-X differs from a finite-rank operator by a nonzero scalar.
  - Every scalar-valued linear functional λ(f) gives such a counterexample, as does every constant matrix acting on the scalar part c.
  - The affine class therefore needs a second condition that ties L to the gauge structure.
- **Affinity plus an orbit or gauge-quotient condition stated only at X.** The scalar sector survives this as well (see 4 below).
- **Affinity plus covariance with an abstract automorphism σ of U_0.** This is natural, but the reduction then needs the implementability of σ, a Wigner/Uhlhorn-type theorem on the incomplete space D_0 or an automorphism theorem for the finite-rank unitary group. I could not derive that within this package, so I took (G) with an implementing U and recorded implementability as avenue 1.
- **Relation of (G) to the configuration-dependent class elements (review-204-r1 F3).**
  - The flow Ad h_P^{iτ} with its compensating X_0 shift is T(Y) = U Y U^* + c(τ) with U = h_P^{iτ} = (2π)^{-2iτ}U_{2τ,0}. This maps D_0 onto D_0, as recorded at L1846 for the U_{α,n}. Its linear part is L = Ad U, which satisfies (G) with that U: L(VfV^*) = UVfV^*U^* = W(UfU^*)W^*. The shift c(τ) is absorbed by T(X)=X.
  - With all w_k equal, the E_1 rotation is L = R_θ ⊗ Ad e^{iθX_1/ℓ}. Rotations of R^2 preserve C_c^∞(R^2\{0}), and R_θ acts on labels and commutes with Ad W, so it satisfies (A) and (G).
  - The configuration-dependent versions (τ(Y), θ(Y)) are not affine. For the item-204 T_s, take a = (0,0,P_u,0). Then T_s(X+ta) - X - tP_u = (e^{isg(t)}-1) P_u X Q + (e^{-isg(t)}-1) Q X P_u, with Q = 1-P_u, and P_u X_2 Q ≠ 0 because X_2 has no eigenvectors. Affinity in t would force e^{isg(t)}-1 to be affine in t and bounded, hence constant, hence 0 = e^{isg(0)}-1. Then sg(t) ∈ 2πZ, and by continuity g ≡ 0.
  - For sδ≠0, T'_s with nonlinear g is not affine. With g(x)=γx and sγδ≠0 it fails (G), because its scalar part sγ<u,(Va_2V^* + c_2)u>δ depends on V, whereas (G) makes the scalar part V-invariant: Ad W fixes scalars. If sγδ = 0 the map is the identity (r2, finding 2).

### 1. Commutant (established, under (A),(G))
- **Setup.** Put \tilde L = U^{-1} L(·) U. By (G), \tilde L(VfV^*) = V \tilde L(f) V^* for all V in U_0. Each component of a fluctuation is uniquely F + λ1, with F finite-rank Hermitian with range in D_0 and λ real. The decomposition is unique because finite rank does not contain 1 in infinite dimensions. Conjugation by V preserves both parts.
- **Rank-one fluctuations.** Fix a unit vector u in D_0 and labels k, l, and let F be the finite-rank part of \tilde L(P_u e_l)_k.
  - For a unit vector v in D_0 ∩ u^⊥, the element V = 1-2P_v of U_0 fixes P_u. Therefore [F, P_v] = 0, so Fv is in Cv.
  - Every vector of the infinite-dimensional subspace E = D_0 ∩ u^⊥ is therefore an eigenvector, so F|_E = d·1. F has finite rank, so d = 0.
  - V = 1 + (e^{iθ}-1)P_u gives Fu = r u, with r real.
  - D_0 = Cu ⊕ E is dense and F is bounded, so F = r P_u.
- **Independence of u.** For a second unit vector u' in D_0, a unitary that rotates span(u,u') and is the identity on the orthogonal complement lies in U_0 and maps u to u'. So r = r_{kl} is independent of u, and so is the scalar part λ_{kl}.
- **Extension by linearity.**
  - A Hermitian a of finite rank with range in D_0 has its eigenvectors for nonzero eigenvalues in range(a) ⊂ D_0, so a = Σ λ_j P_{u_j}.
  - Hence \tilde L(a e_l)_k = r_{kl} a + μ_{kl} Tr(a) 1.
  - For the constant shifts c: \tilde L(c) = V \tilde L(c) V^* for all V, so its finite-rank part commutes with every P_v (v in D_0) and vanishes. Thus \tilde L(c) = Mc.
- **Undoing \tilde L.** L = U \tilde L U^{-1} gives formula 1 of the Result.
- **Numerical check.** `verify206_r1.py` V1 computes the finite-dimensional analogue: the commutant of {Ad V} on Herm(n) is span{id, Tr(·)1}, of dimension 2, and the stabilizer of P_u gives {rP_u + d(1-P_u)}. Teeth: diagonal unitaries give dimension 15, 28 or 45; a single diagonal element gives dimension n.

### 2. R in O(w) from S_4 (established)
- **Splitting by order.** By (A) and linearity, ΔS(X+tLf) = ΔS(X+tf) for all t. ΔS is a polynomial in t whose first-order term vanishes at the stationary point, so S_n(Lf) = S_n(f) for n = 2, 3, 4.
- **Reduction to a bivector form.** S_4 = -(1/4g²) Σ_{μν} w_μ w_ν Tr([f_μ,f_ν]^2) (L1735). It depends on commutators only, so the scalar parts drop out. With b = U a U^{-1} (unitary or antiunitary; Tr([A,B]^2) is real, so it is preserved), the identity is
  Σ_{μν} w_μ w_ν Tr([(Rb)_μ,(Rb)_ν]^2) = 2 Σ_{p,q} (Λ²G)_{pq} Tr(C_p C_q),
  with G = R^T η R, η = diag(w), C_{lm} = [b_l,b_m] (l<m), and (Λ²G)_{(lm)(l'm')} = G_{ll'}G_{mm'} - G_{lm'}G_{ml'}. V5 checks this numerically for generic R. So Δ := Λ²G - Λ²η satisfies Σ_{pq} Δ_{pq} Tr(C_pC_q) ≡ 0.
- **Coefficient extraction.**
  - Two labels (b_l = A, b_m = B): Δ_{pp} Tr([A,B]^2) = 0.
  - Three labels (b_l = A, b_m = sB, b_{m'} = tB): the coefficient of st is 2Δ_{(lm)(lm')} Tr([A,B]^2) = 0.
  - Tr([A,B]^2) = -||[A,B]||²_HS < 0 when [A,B] ≠ 0. A,B in a 2-dimensional subspace of D_0 suffice.
  - Four labels (b = (A, sB, tC, uD)): the coefficient of stu is 2[Δ_{01,23}Tr([A,B][C,D]) + Δ_{02,13}Tr([A,C][B,D]) + Δ_{03,12}Tr([A,D][B,C])] = 0.
    - C = A gives Δ_{01,23} = Δ_{03,12}.
    - C = B gives Δ_{01,23} = -Δ_{02,13}.
    - So Δ = x·ε. This is the only linear relation among the 21 trace functionals: by the Jacobi identity, Tr(A([B,[C,D]] - [C,[B,D]] + [D,[B,C]])) = 0. V2 finds rank 20 with null vector equal to the ε pattern (|cos| = 1), and the sign-flipped pattern gives |cos| = 0.333.
- **Bianchi.** For symmetric G, K_{abcd} = G_ac G_bd - G_ad G_bc satisfies K_{abcd} + K_{acdb} + K_{adbc} = 0. Δ is a difference of two such tensors, so it satisfies the identity too, while ε gives 3. Therefore x = 0 (V2).
- **From Λ² to G.** Λ²G = Λ²η means Λ²(η^{-1}G) = 1, i.e. Mv∧Mw = v∧w with M = η^{-1}G. So M preserves every 2-plane, Mv is in span(v,w) ∩ span(v,w') = Rv, and M = λ1 with λ² = 1. V3 solves the polynomial system with sympy for three signatures: exactly G = ±η. Teeth: Λ²G = 4Λ²η gives ±2η.
- **Sign.** G = -η would mean that η and -η have the same inertia. With the time index on E_2 or E_3 the inertia is (3,1) against (1,3); in the Euclidean case it is (4,0) against (0,4). So G = η. Teeth (V4): a split (2,2) signature does admit R^T η R = -η through a label swap, so the step genuinely uses the fact that w is not split.

### 3. Finishing by the item-204 lemma (established, using the integrated lemma)
- **Applicability.** T_c(Y)_k = R_k^l U Y_l U^* + C_k, with C_k = X_k - R_k^l U X_l U^* an operator on D_0 (U D_0 = D_0 and X_l D_0 ⊂ D_0), meets every hypothesis of the lemma at L1867:
  - R is constant and R^T η R = η (by 2);
  - U is unitary or antiunitary with U D_0 = D_0;
  - C is independent of Y.
- **T_c fixes X and preserves ΔS.** T_c(X) = X. Also T(Y) - T_c(Y) = κ(Y) is scalar, so ΔS(T_c(Y)) = ΔS(T(Y)) = ΔS(Y).
- **Conclusion.** The lemma gives D_k scalar, C constant, the recorded form, and class membership (L1875).
- **Alternative route (proposal text only, not in the payload).** Full covariance T(VYV^*) = W T(Y) W^* also gives L(VXV^*-X) = WXW^*-X. Then Z_k := R_k^l U X_l U^* - X_k commutes with every W in U_0, so Z_k is scalar on D_0, and class membership follows without S_3. S_4 is still needed for R in O(w). I keep the weaker (G) and let the item-204 lemma finish, as the dispatch asked.

### 4. The remainder κ (established)
- **Form.** κ(Y)_k = μ_k^l Tr a_l + (M-R)_k^l c_l.
- **The example satisfies all hypotheses and conditions.** Take μ_0^2 = 1, with all other entries of μ and of M-R zero, and R = 1, U = 1:
  - (A) holds;
  - (G) holds, because Tr(V a_2 V^*) = Tr a_2 for finite-rank a_2;
  - ΔS is preserved, because commutators are unchanged;
  - the brackets are preserved, because the image of a solution differs from it only by a scalar in label 0 and the brackets take values in span(E_2,E_3) (L1860).
- **It is not of the recorded form.** It is not, by the item-204 scalar-versus-finite-rank argument (L1864).
- **The trace step.** Tr(VX_2V^*-X_2) = 0 for V in U_0 is not needed for the example, which acts on the finite-rank part a, but it is what makes Tr a_l gauge-invariant along orbits. With F = V-1: Tr(FX_2) + Tr(FX_2F^*) + Tr(X_2F^*); unitarity gives F^*F = -F-F^*; and Tr(FX_2) = Tr(X_2F) by symmetry of X_2 on D_0. So the sum is 0.
- **The bracket condition, unused.** It constrains κ only at bracket solutions, i.e. only κ_2, κ_3 on solutions with nonzero trace or c_2, c_3 data. Whether such solutions exist in the configuration set is not determined here.

### 5. Literature
None is cited. The commutant computation and the Λ² (Kulkarni-Nomizu) / Bianchi argument are elementary and are derived in full above. Preserver-theory results (commutativity preservers, Uhlhorn's theorem) are not used, not cited and not independently verified. SME scout 20261212-1803 L29 records that no published classification of IKKT-type quartic symmetry groups exists, which is consistent with this package deriving its own restricted classification.

### 6. Comparison with the original target
The item-202 open step concerns arbitrary T. This package proves it for affine, gauge-covariant T with an implementing U, modulo the scalar remainder κ. It does not prove it for:
- non-affine T;
- T covariant through a non-implemented automorphism;
- affine T that are not gauge-covariant, such as the Y(1⊗V)Y^* maps.

Fullness (item 202), the selection of j_P, H_D and ass:dictionary are untouched.

## Claim classification
| # | Claim | Class |
|---|---|---|
| C1 | Class elements whose U maps D_0 onto itself (among them the flow with shift and the E_1 rotations with label rotation) satisfy (A) and (G) with L = R⊗Ad U | established |
| C2 | T_s (s≠0, g≢0) is not affine; for s≠0, δ≠0, T'_s is affine only for g(x)=γx, and for γ≠0 its linear part f ↦ f + sγ<u,f_2u>δ fails (G) | established |
| C3 | Under (A),(G): L(a+c)_k = R_k^l U a_l U^* + μ_k^l Tr a_l + M_k^l c_l (commutant of gauge conjugations) | established (conditional on inputs (A),(G)) |
| C4 | S_4 invariance under b ↦ Rb forces Λ²(R^TηR) = Λ²η; with Bianchi and Sylvester, R^TηR = η for w not split | established |
| C5 | T_c is in class P; by the item-204 lemma it is of the recorded form and in the class | established (uses integrated lemma) |
| C6 | T = T_c + κ, κ scalar, linear in (Tr a_l, c_l); recorded form iff κ = 0 | established (conditional on (A),(G),(S)) |
| C7 | κ ≠ 0 (Y_0 ↦ Y_0 + Tr a_2) satisfies (A), (G), (S) and the bracket condition | established |
| C8 | (A),(G) are input hypotheses, not derived from the matrix integral; (G) presupposes an implementing U | input |
| C9 | Abstract covariance (any automorphism σ of U_0) implies (G) | unresolved (avenue 1) |
| C10 | Open step for non-affine or non-covariant T; fullness; j_P; H_D; ass:dictionary | unresolved |

## Proposed changes
**File:** `chapters/appH-microscopic-proofs.tex`.
- **Change.** Insert only, immediately before the unique two-line anchor at PRE L1880-1881:
  ```
  \paragraph{Missing step.}
  An error-controlled identification of the algebraic inclusion generated
  ```
  The single-line heading occurs 9 times. The two-line form occurs once.
- **Position.** The block goes after the item-204 paragraph. That paragraph ends (L1878) "...identify the generator of the flow with \(H_D\) of Definition~\ref{def:rhoD}, derive the dictionary assumption, and close nothing in Problem~A.", and its blank line is kept.
- **What stays.** All existing text is kept. Nothing is replaced, and no `ass:*`, scope or status passage is touched, so 3(c) is not triggered.
- **Payload.** `payload_src_r2.tex`: LF, ASCII, 48 lines, 8,243 B (byte surgery of `payload_src_r1.tex`, lines 15, 17, 33, 35 changed; see section R). It is spliced as a CRLF block of 8,293 B (49 CRLF).
  - Heading: `\paragraph{Affine gauge-covariant transformations of the rank-\(4\) point and the conjugation form.}`
  - Closer: "... derive the dictionary assumption, and close nothing in Problem~A."
  - The full text is in the file. It is not duplicated here, to keep a single source of bytes.
- **References.** The only reference is `\ref{def:rhoD}`, which exists. There are no new labels and no citations.
- **Stale passages elsewhere:** none. The item-204 sentence "They do not prove the open step modulo configuration-dependent conjugations and shifts, treat other configuration-dependent transformations ..." stays accurate. The new paragraph treats a hypothesis class and does not prove the step modulo those maps in general, so no forward qualifier is needed.

## Verification scripts
All scripts are in `proposals/206-a-rank4-affinity-cfg-independent/`. Run each with `python -B <script>` from that folder. They are capped at 300 s, and the certificate at 600 s.

| Script (sha1) | Checks | Expected invariant output |
|---|---|---|
| `verify206_r2.py` (70f7ec7b) | V0 re-runs `verify206_r1.py` (78492d5b, unchanged: V1-V5) with the same arguments; V6 T'_s affinity / coefficient sγ / U-independent covariance failure / degenerate cases; V7 reality of Tr(C_pC_q) and antiunitary S_4 invariance with teeth; V8 snippet byte match and backslash accounting | `VERIFY206-R2 PASS`, `SUMMARY: 0 failures`, 78 PASS lines (`verify206_r2-output.txt`) |
| `verify206_r2.py 5,9 11,13` (off-default n and seeds, the gatekeeper's r1 values) | same, V0 with `5,9 11,13` | `VERIFY206-R2 PASS`, 54 PASS lines, 0 FAIL (`verify206_r2-offdefault-output.txt`) |
| `make206_r2.py` (c2f8e527) | kit selftest; r2 byte surgery of the pinned r1 source (4 exactly-once replacements, NEG probes for the 3 withdrawn r1 wordings with controls on the r1 source and by injection into INS); PRE pin, anchor uniqueness, 23 content pins, escape survival, overclaim/status/label guards with controls, splice, insert-only | `SELFTEST PASS (23 ...)`, `SURGERY F1/F2/F3a/F3b exactly-once`, `DIFF changed source lines: [15, 17, 33, 35]`, `NEG ...`, `payload guards: CLEAN`, all `CTRL-FIRED`, PRE/INS/POST lines below |
| `test_pins_r2.py` (0e2c5c5e) | PRE/SRC/SRC1/POST/INS pins, CRLF-only INS, insert-only, closer 24→25, position after the item-204 paragraph, 5 new-clause probes and 3 withdrawn-wording probes with controls | `ALL PINS VERIFIED` |
| `baseline206_r1.py` (a6b3ed0e, unchanged; PRE unchanged) | out-of-repo compile of PRE | `541 pages`, `Overfull hbox: total 0, > 2.0pt 0`, closer probe 24 |
| `cert206_r2.py` (05670a4b) | out-of-repo compile of POST r2, 14 positive probes, 7 negative probes (4 overclaim + 3 withdrawn r1 wordings) each with a control, git diff --check with control | `543 pages`, `> 2.0pt 0, max 0.000pt`, 14 probes = 1, closer 25 (PDF and source), `CERT206-R2 PASS`. Page-pin control: the verdict requires the pinned string in the `Output written` line, so `python -B cert206_r2.py "542 pages"` fails by construction (not re-run in r2; observed in the r1 first run). |

Splice lines from the kit:
```
PRE   sha1 4d65cdfa1000ea3c888b2863c7e5e9cd53739d12  1224169 B
INS   sha1 51b44e007b1089e7db046520452f72cc7389c286  8293 B  CRLF=49
POST  sha1 4ece007146c23cf94897b305ad01dff865b43d6b  1232462 B
anchor PRE line 1880, POST line 1929; payload POST lines 1880-1928
SRC   sha1 aaf164c044dfe0b7f61ce538eb9fb1253b45965c  8243 B (LF, 48 lines); r1 SRC 99b021e1... 7972 B kept unedited
kit payload guards: CLEAN; kit positive controls: all fired (23)
CERT: rc=[0,0,0,0]; undefined 0; multiply defined 0; Overfull total 0, >2pt 0, max 0.000pt; 543 pages (baseline 541; r1 543); closer 25 (PDF and source); CERT206-R2 PASS
```

**What is not mechanically checked.** The infinite-dimensional commutant argument and the T_s non-affinity argument are proofs by hand (Research §0 and §1). V1 is only their finite-dimensional analogue. In infinite dimensions the Tr(·)1 map lands in the scalar part, which is exactly the source of μ.

## Decisions Taken
- **D1. Hypothesis: (A) plus (G) with an implementing U, rather than affinity alone or affinity plus an orbit condition.**
  - Affinity alone is refuted by the affine T'_s with linear g, and by every scalar-valued linear functional; an orbit condition does not remove the scalar sector either.
  - (G) is the standard requirement that a symmetry of a gauge theory intertwine the gauge action. It is satisfied by every class element whose U maps D_0 onto itself, including the flow with its shift and the E_1 rotations.
  - Rejected: abstract σ-covariance. Its reduction needs an automorphism or Uhlhorn-type theorem on D_0 that I could not derive in-package, so it is recorded as avenue 1.
- **D2. Keep the weaker fluctuation-level (G), not full covariance, and finish with the item-204 lemma.** This gives a stronger theorem and uses the integrated lemma as the dispatch intends. The full-covariance shortcut is recorded in the proposal only.
- **D3. Record the scalar remainder κ, not a quotient.**
  - I did not restrict the configuration set to X + finite rank, and I did not pass to the quotient by translations, because either would change a definition used by the item-204 paragraph (its configuration set).
  - Stating "recorded form iff κ = 0", with an explicit κ≠0 example, is the smallest accurate record. It also matches the item-204 sentence "the open step can hold at most modulo these".
  - The quotient or restriction belongs to the gauge-slice-quotient edge (avenue 3 of review-204-r2).
- **D4. Do not use the Der = ad route.** S_4 gives R in O(w) directly. The L1356 classification of R inside the class follows afterwards from class membership.
- **D5. The real-linear preserver edge (`-reallinear`) is not needed and not touched.** (G) reduces L to R⊗Ad U through a commutant computation, with no preserver theorem.
- **D6. Page pin 543.** This is the measured value, with the PRE baseline measured at 541 by `baseline206_r1.py`. The dispatch's "baseline 541" refers to PRE.

- **D7 (r2). Findings 1 and 2 adopted verbatim from the review's corrected snippet.** I checked both against the source: L1850 fixes g smooth with g(0)=0, so "linear g" is exactly g(x)=γx and the linear part is f ↦ f + sγ<u,f_2u>δ; for sγδ = 0 the map is the identity (V6). L1847 records D_0-invariance only for R = 1, so restricting the class sentence to elements whose U maps D_0 onto itself is the accurate statement; the theorem's hypothesis (G) already requires U D_0 = D_0, so nothing downstream changes. No concrete error found in either snippet; no alternative wording considered necessary.
- **D8 (r2). Optional finding 3 adopted, both parts, as one-clause changes.** (a) "taking the same operator in labels 2 and 0, and then in labels 2 and 1" replaces "the choices b_2=b_0 and b_2=b_1", matching the three-label sentence and the independent scalings. (b) The reality of Tr(C_pC_q) is stated where S_4[b] = S_4[a] is asserted, because the antiunitary case of (G) relies on it and the gatekeeper would otherwise have to supply it. Rejected: leaving 3b implicit (cheaper, but the antiunitary branch is part of the stated hypothesis, so its one-line justification belongs in the text); a separate sentence (longer than the appended clause). Both changes are wording only: V0 re-runs the unchanged r1 mathematics checks, V7 checks the reality claim with teeth.
- **D9 (r2). Page pin kept at the measured 543.** The r2 insert is 271 B longer than r1 but compiles to the same 543 pages (baseline PRE 541, unchanged), with 0 Overfull boxes.

## Milestone assessment
Routine, with a substantive conditional sub-lemma. Under the stated input hypotheses this is a derived reduction of a general T to class P, which the pathfinder pre-registration names as the success condition for chain 4 continuing. It is not a breakthrough, for three reasons:
- the inputs (A) and (G) are not derived from the matrix theory;
- an explicit remainder κ remains;
- the item-202 open step, fullness and every Problem A missing step stay open.

## Status-label recommendation
The critical-path set is A, B, C, D1, E, F, G-derived and N, per ch17 as quoted in review-204-r2. The affected label is Problem A, which stays unchanged: OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL. No label change is proposed.

## Author decision needed
None.

## Remaining open step
To close the item-202 open step, all of the following are still needed:
1. Derive (G) from abstract gauge covariance: show that every automorphism σ of U_0 that some L intertwines is Ad U, with U unitary or antiunitary and U D_0 = D_0. Alternatively, derive (A)+(G) from a weaker principle, such as T descending to the gauge quotient.
2. Remove or justify κ. Two routes are open: the quotient of the configuration space by the translations, which are symmetries of the action and lie in the class, or a normalizability requirement that L preserve finite-rank fluctuations.
3. Treat non-affine T, which item 204 shows are unconstrained without some tying hypothesis.
4. Then fullness (item 202), the selection of j_P, the identification with H_D and ass:dictionary, which is the Problem A missing step at L1880.

**Ranked open avenues (derivation-first).**
1. **Implementability of σ.**
   - Route: show that σ maps the involutions 1-2P_u to involutions of rank one, and that orthogonality is preserved (commuting reflections). Then apply a Wigner/Uhlhorn argument on D_0, with the linearity of L used to transport transition data.
   - Payoff: a positive output that removes the implementing-U input from (G).
   - This transfers to the stabilizer edge, which is parked; see frontier post129.
2. **Scalar sector, via the gauge-slice-quotient edge.**
   - The quotient by the translations (c_k), together with a trace-free normalization of the finite-rank part.
   - With D3, this turns "modulo κ" into exact class membership.
3. **Weaker tying hypotheses: affinity derived from S_3/S_4-compatibility plus smoothness.**
   - For example, T a C^1 diffeomorphism that commutes with the scalings X + f ↦ X + tf. This is plausibly only a reformulation of (A).
4. **Real-linear maps without (G)** (the `-reallinear` edge, including Y(1⊗V)Y^*).
   - This is the commutator-norm preserver problem, which is not needed for the reduction here.
5. **Non-affine T without a tying hypothesis.**
   - Its only plausible outcome is the item-204 no-go again. It is listed at the bottom and should not be proposed next.

## Special instructions for the gatekeeper
- **Do not let the payload be read as proving the open step.** It proves a reduction under (A) and (G) and exhibits the remainder κ. Check that no sentence says the step holds without "modulo" / "exactly when κ = 0".
- **Check that the hypothesis is not the conclusion.**
  - (G) fixes U but not R.
  - It does not exclude μ, M or non-conjugation parts a priori; the commutant computation derives their form.
  - It does not require U X U^* to be affine in X. That comes from the item-204 lemma via S_3.
- **Re-derive the following.**
  - The commutant (rank-one stabilizer argument, density of D_0 = Cu ⊕ (D_0 ∩ u^⊥), transitivity).
  - The stu-coefficient extraction and its signs (Δ_{01,23} = Δ_{03,12} = -Δ_{02,13}), the Bianchi step and the plane-preservation step.
  - The inertia step. Run V4's teeth: a split signature fails.
- **Confirm that T_c satisfies the item-204 lemma's hypotheses as stated at L1867:** "R a constant matrix as in the class".
- **Off-default runs.** `python -B verify206_r2.py 5,9 11,13` (runs verify206_r1 with the same arguments as V0), or other n ≥ 3 and other seeds.
- **Round-2 diff scope.** Confirm that the r1→r2 payload diff is exactly the four replacements of section R (make206_r2 prints `DIFF changed source lines: [15, 17, 33, 35]`; V8 matches findings 1 and 2 against the review snippet byte for byte).
- **Pages.** 541 → 543 (+2) for a 49-line insert. The +2 is measured, not assumed.
- **Scope flag.** This is not STRUCTURAL and does not trigger 3(c): the change is insert-only, with no definition, assumption, scope or status edit.
