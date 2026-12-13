VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/0

## Verdict
The central derivation holds. The commutant step, R in O(w) from S_4, the application of the item-204 lemma and the κ counterexample all re-derive correctly, and the pack reproduces byte for byte. Two supporting sentences in the payload state more than is established, and each needs a one-clause correction before the text can be accepted.

## Source reading
- **Mode:** digest + targeted reads of the working-tree files. The dirty digest comes from accepted but uncommitted integrations.
- **Full scan:** not due under 3(a); the next is at ordinal 133. 3(c) is not triggered: I confirmed from the bytes that the change is insert-only, with no definition, assumption, scope or status edit.
- **Live PRE pin:** sha1 4d65cdfa1000ea3c888b2863c7e5e9cd53739d12, 1,224,169 B. This matches the pin.
- **appH read:** L15-20 (Problem A ledger label), L1350-1362 (class definition, R^T diag(w) R = diag(w), the flow and E_1 classification), L1731-1740 (S_4), L1832-1881 (items 203 and 204 and the anchor), L1880-1914 (Missing step; it has no back-references), and the grep of L144-171 for the realization of E_1 and X_0.
- **ch17 read:** L79-95 and L694-708 (completion criterion; Problem A is item 1).
- **Frontier:** entry `A.map.rank4-affinity-cfg-independent` and the post129 records, by grep only.
- **Unreadable files:** none.

## Claim under review
- **Claim.** Assume (A) affinity with a configuration-independent real-linear L, (G) gauge covariance through an implementing unitary or antiunitary U with U D_0 = D_0, and (S) invariance of the kinetic action. Then:
  - L(a+c)_k = R U a_l U* + μ Tr a_l + M c_l;
  - R^T diag(w) R = diag(w), for w not of split signature;
  - T = T_c + κ, where T_c lies in the class by the item-204 lemma and κ is a configuration-dependent scalar shift. T is of the recorded form exactly when κ = 0, and κ ≠ 0 is realized.
- **Original target.** The item-202 open step: every T that fixes X and preserves the kinetic action and the brackets is of the recorded form.
- **Problem A** (appH L16-20, verbatim): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." No change is proposed.

## Checks performed
**Commutant, re-derived by hand.**
- **Conjugation by L̃.** L̃ = U* L U commutes with Ad V for V in U_0. This holds for antiunitary U as well, since U*U = 1.
- **Decomposition.** Finite-rank part plus scalar is a unique decomposition in infinite dimensions, and Ad V preserves both parts.
- **Eigenvectors on E.** Let F be the finite-rank part of L̃(P_u e_l)_k. F commutes with 1+(e^{iθ}-1)P_v for every v in E = D_0 ∩ u^⊥, so every vector of E is an eigenvector. That forces F|_E = d·1, and d = 0 because F has finite rank and E is infinite-dimensional.
- **Extension to D_0.** Fu = ru with r real. D_0 = Cu ⊕ E (since u is in D_0), D_0 is dense and F is bounded, so F = rP_u.
- **Independence of u.** A plane rotation in U_0 maps u to u', so r and λ do not depend on u.
- **Linear extension.** The spectral decomposition of a has eigenvectors in range(a) ⊂ D_0. Shifts have zero finite-rank part.
- **Transpose-type maps.** The argument uses only real-linearity, so maps such as a ↦ JaJ are correctly excluded from the commutant unless they are absorbed into an antiunitary U. Tr a_l is well defined because a_l has finite rank.
- **Full covariance implies (G).** Set f = 0 to get L(VXV*−X) = WXW*−X, then subtract.

**S_4 step.**
- **Bivector identity.** Σ w w Tr([Rb,Rb]^2) = 2Σ(Λ²G)Tr(C_pC_q), so the payload's prefactor −1/(2g²) agrees with L1735. My own numerical check gives relative error ≤ 1e-16 for three signatures.
- **Coefficient extraction.** The two-label and three-label coefficients vanish because Tr([A,B]^2) < 0. In the four-label stu coefficient, C = A gives Δ1 = Δ3 and C = B gives Δ1 = −Δ2, so Δ = xε. The ε combination of traces vanishes identically by the Jacobi identity (checked numerically, residual 6e-14).
- **Bianchi.** The ε pattern has Bianchi sum 3, while Λ²G and Λ²η satisfy the identity, so x = 0.
- **From Λ² to G.** Λ²(η⁻¹G) = 1 means every plane is preserved, so η⁻¹G = ±1.
- **Sign.** G = R^TηR is congruent to η. G = −η is therefore possible only for split (2,2) signature. I confirmed L2(−η) = L2(η), so the Sylvester step is genuinely needed, and the split label swap does give −η. The payload's restriction "the w_k not having two of each sign" is exact and covers every background in the manuscript: (3,1), (1,3) and the Euclidean case.

**Item-204 lemma (L1867).**
- **Hypotheses met.** It needs "R a constant matrix as in the class", which at L1354 means R^T diag(w) R = diag(w). That is derived above, and U and C meet the lemma's remaining conditions.
- **Remainder.** T − T_c = μ Tr a + (M−R)c, checked algebraically.
- **"Exactly when κ = 0".** If T = R'U'·U'* + c' and T fixes X, then taking a = P_u gives R' = R, and the c-action then forces M = R.

**κ example.** Y_0 ↦ Y_0 + Tr a_2:
- it is affine and a bijection;
- (G) holds with U = 1, since Tr(V a_2 V*) = Tr a_2;
- ΔS is preserved;
- the brackets are preserved, since they take values in span(E_2,E_3) (L1860);
- it is not of the recorded form (μ ≠ 0).

**Non-affinity of T_s.** I re-derived T_s(X+ta) − X − tP_u = (z−1)PXQ + (z̄−1)QXP, where z = e^{isg(t)}; the PXP coefficient vanishes. Affinity would force z ≡ 1 and hence g ≡ 0. I checked the formula numerically.

**Pack.**
- **test_pins_r1:** ALL PINS VERIFIED.
- **make206_r1:** PRE/INS/POST pins match. Regenerated appH-spliced-r1.tex has sha1 bef10bad….
- **payload_kit selftest:** SELFTEST PASS (23 controls).
- **verify206_r1:**
  - default run: PASS, 136 lines;
  - my off-default runs `5,9 11,13` and `4,7 5,13`: PASS, 96 lines each, 0 FAIL.
- **cert206_r1:** CERT206-R1 PASS. 543 pages, Overfull total 0 (none above 2pt), undefined/multiply defined 0, closer count 25 in both PDF and source, all negative-probe controls fired. The baseline output records 541 pages.

**Independent splice (scratch/gk206-r1/splice.py).**
- Anchor: the two-line form occurs once, at L1880, preceded by a blank line; the single-line heading occurs 9 times.
- INS: sha1 819dda80e33c2f02c726fd1d002c4825f85bb802, 8,022 B, 49 CRLF, 0 bare LF.
- POST: bef10bad49785b348fa6f4193da05b06b174c7fa, 1,232,191 B, identical to the pack.
- Insert-only: true.
- Escapes: SRC is ASCII with no control characters and 434 backslashes, and INS keeps all 434.

**Labels, citations, page delta.**
- The only reference is `\ref{def:rhoD}`, which exists. There are no new labels, no citations and no unsourced numbers.
- The 541 → 543 page delta is measured by the same out-of-repo pipeline as the baseline, and I reproduced 543. Dense source with four displays plus a page-boundary effect makes +2 plausible. Not a defect.

## Findings
1. **Severity: minor (required).**
   - **Location:** payload sentence "The elements of the class that fix \(X\) have both properties, …".
   - **Finding:** under the L1835 reading every class element fixes X, so the sentence claims that every pair (R,U) has U D_0 = D_0. The manuscript does not establish that. L1847 records only that the elements with R the identity map the configuration set to itself. For an element whose U does not preserve D_0, T is not a transformation of the configurations, so (A) and (G) are not even defined. The flow and the E_1 rotations do preserve D_0 (multiplication by |ζ|^{iα} and rotations of R²), so the listed instances are fine.
   - **Required action:** restrict the sentence to class elements whose U maps D_0 onto itself.
2. **Severity: minor (required).**
   - **Location:** payload sentence "The map \(T'_s\) is affine only for linear \(g\), and then its linear part \(\mathsf f\mapsto\mathsf f+s\langle u,\mathsf f_2u\rangle\delta\) is not gauge covariant…".
   - **Finding:** the formula is correct only for g(x) = x; for g(x) = γx the coefficient is sγ. The claim is also false as literally stated when sγδ = 0, because T'_s is then the identity, which is gauge covariant. The proposal's §0 has the same imprecision.
   - **Required action:** add the qualifiers given in the corrected snippet.
3. **Severity: note (optional).** "the choices \(\mathsf b_2=\mathsf b_0\) and \(\mathsf b_2=\mathsf b_1\)" conflicts slightly with the scalings; "the same operator in labels 2 and 0" would be more precise. Also, S_4[b] = S_4[a] for antiunitary U relies on Tr([A,B]^2) being real, which the payload leaves implicit. No action required.

## Scope of what is established
- **Proved (conditional on the input hypotheses (A) and (G), plus (S)):**
  - the commutant form of L;
  - R in O(w) for non-split w;
  - T = T_c + κ, with T_c in the class;
  - recorded form exactly when κ = 0;
  - κ ≠ 0 is consistent with all three conditions of the open step.
- **Classification:** a conditional result (rule 6), PROGRAMME-CONDITIONAL and not DERIVED for the open step.
  - (A) and (G) are supplied and not derived from the matrix integral.
  - The weakest input is the existence of an implementing U.
  - The payload's closer states both the implementing-U restriction and the κ remainder honestly, and it does not claim the open step.
- **Hypothesis versus conclusion:** the hypothesis is not the conclusion. (G) fixes U but leaves R, μ and M free; O(w) comes from S_4, and the affine relation of U X U* comes from S_3 through the item-204 lemma.
- **Routing note** (for the pre-registered switch, not a label): this is a derived reduction to class P only up to κ and only under (A)+(G). It is not an unconditional reduction of a general T.
- **Still OPEN:** the item-202 open step, fullness, the selection of j_P, H_D, ass:dictionary, and Problem A.
- **Open avenues, ranked:**
  1. Implementability: show that an abstract automorphism σ of U_0 intertwined by L is Ad U. This removes the implementing-U input.
  2. The scalar sector κ, via a translation quotient or a requirement that L preserve finite rank (the gauge-slice-quotient edge).
  3. Deriving affinity from scaling compatibility. This is likely a reformulation of (A).
  4. Real-linear maps that are not gauge covariant (the `-reallinear` edge).
  5. Non-affine T. This is expected to reproduce the item-204 no-go and should not be proposed next.

## Recommended disposition
Revise: apply the two one-clause corrections, regenerate INS and POST, and re-run test_pins, make and cert. The mathematics needs no re-review beyond confirming that these two sentences are the only changes. I am not accepting the current INS 819dda80… or POST bef10bad….

## Corrected snippet
These are wording corrections only; no new physics or assumptions are introduced.

Replace
`The elements of the class that fix \(X\) have both properties, with`
with
`The elements of the class whose \(U\) maps \(\mathcal D_0\) onto itself have both properties, with`

Replace
`The map \(T'_s\) is affine only for linear \(g\), and then its linear part \(\mathsf f\mapsto\mathsf f+s\langle u,\mathsf f_2u\rangle\delta\) is not gauge covariant, since \(\langle u,V\mathsf a_2V^*u\rangle\) depends on \(V\).`
with
`For \(s\neq0\) and \(\delta\neq0\) the map \(T'_s\) is affine only for linear \(g\), \(g(x)=\gamma x\), and then for \(\gamma\neq0\) its linear part \(\mathsf f\mapsto\mathsf f+s\gamma\langle u,\mathsf f_2u\rangle\delta\) is not gauge covariant, since \(\langle u,V\mathsf a_2V^*u\rangle\) depends on \(V\).`

My scratch files are `C:/Users/redgi/Projects/namcg-lab@gpu/scratch/gk206-r1/splice.py`, `C:/Users/redgi/Projects/namcg-lab@gpu/scratch/gk206-r1/own.py` and `C:/Users/redgi/Projects/namcg-lab@gpu/scratch/gk206-r1/journal.md`.

END OF REVIEW 206-r1
