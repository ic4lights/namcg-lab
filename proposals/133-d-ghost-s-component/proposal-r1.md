# Proposal 133-d-ghost-s-component, round 1

## Result

The result is conditional and does not close anything. The target is the frontier edge D.ghost-S-component, the head of chain 7.

**Where the computation lives.** The item-126 class is: finite N, anti-Hermitian S_cd, and the so(3,1) bracket retained in the S-sector. That class admits only S = 0 and D = 0 (appH L1742). There the ghost operator vanishes identically and realises nothing, so inside the class as literally stated the question has a trivial negative answer. I state that class explicitly and do not compute in it. I relax hypothesis H1 of review-126 instead, taking unitary fibres at N = infinity. The realisation is then:
- the D1 first-order equivariant class (appH L1616-1636), realised on the Lorentz frame bundle Z of a supplied background;
- D_a are the horizontal standard fields of the Levi-Civita connection, in the coordinates printed at L1622;
- S_cd act on the label;
- T = F = 0 and t_a = A_a = 0.

The ghost fluctuation is the S-invariant first-order operator Lambda = xi^a D_a + (1/2) lam^{cd} S_cd + phi, with xi a base vector, lam a base two-form and phi a function.

Established in this class, in exact arithmetic on concrete bundles:

1. **The sign s_R is derived.** [D_a, D_b] = (1/2) R_ab^{cd} S_cd with R_ab^{cd} = -R^{cd}_{ab} (eq:riemann). So s_R = -1, which is the L1630 identification sign. The calibrated sign s_R = +1 of item 132 is not realised on the bundle. This settles the child edge D.ghost-derived-sR inside this class.
2. **The background-gauge ghost operator is derived exactly.** Q Lambda = sum_a eta^aa [D_a,[D_a,Lambda]] is the connection Laplacian g^{ab} Nt_a Nt_b, with Nt = Nabla + C on TM + Lambda^2 + R. Its endomorphism is zero. C couples xi and lam through the Riemann tensor. The curvature of Nt takes values in Lambda^2 only, by the first Bianchi identity.
   - The vector block A.D is not Q-invariant: xi has a lam-image wherever Riem != 0. The S-valued component is therefore required, not optional.
   - On the bundle, the first-order torsion terms of item 132's bare reading are absent.
3. **Q is not M.**
   - The vector block of Q is Lap - Ric, so Ric enters with the opposite sign to M.
   - Q is not pointwise conjugate to M plus anything wherever Ric != 0.
   - Heat-kernel comparison:

     | operator | a_0 | a_1 | 180 a_2 on (Riem², Ric², R²) |
     |---|---|---|---|
     | Q | 10 | 5R/3 | (-35, 20, 25) |
     | M | 4 | 5R/3 | (-11, 86, 40) |
     | Lambda² block of Q | 6 | 0 | (66, -6, -15) |

     So a_1 agrees exactly (10/6 = 4/6 + 1), while a_0 and a_2 differ. In particular a_2(Q) - a_2(M) - a_2(Lambda² block) = -(90 Riem² + 60 Ric²)/180, which is non-zero.
4. **The order-zero completion is inert for the ghost determinant.** Take A_a with F != 0. The function component is fed by (xi, lam) but feeds nothing back, so the operator is block-triangular and its determinant is unchanged. Inside this class, this decides child edge D.ghost-order0-completion negatively.
5. **Positive result: in the harmonic plus symmetric-frame gauge the supplied M is the Faddeev-Popov operator.** The matrix gauge transformations D_a -> D_a - [D_a, Lambda] give the frame perturbation h_ac = Nabla_a xi_c + lam_ac. Impose the gauge h_[ac] = 0 and Nabla^a h_(ac) - (1/2) Nabla_c h = 0.
   - The FP operator in (xi, lam) is block lower-triangular, with diagonal blocks (1/2)M and 1_6.
   - Hence det FP = det(M/2) times a constant.
   - In this gauge the S-valued component is exactly the pointwise local-Lorentz ghost.

   So adjoining the S-valued ghost component realises M within the class, with these limits:
   - it does so in this gauge, not in the matrix background gauge;
   - it does so at N = infinity;
   - it does so on a supplied background;
   - it covers the first-order invariant ghost class only.

**Not established.**
- That the matrix integral selects the class.
- That the class reproduces Presentation B. L1636 says it is not shown to, so the supplied ghost of the locked block (L1243-1245) is **not** thereby derived.
- The gauge-fixed fluctuation operator in the harmonic gauge.
- Any statement about non-equivariant, higher-order or bilocal modes.

Problem D stays OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL.

## Target and status

- **Problem D** (appH `\section{Problem D: local Lorentz}`, `\label{sec:status-D}` L766). The ledger label at L769-772 reads verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. Reduced-scope result: D2, imposed local Lorentz symmetry, supports only a scope-limited Presentation-B model; D remains OPEN and the matrix-derived criterion is unmet."
- **Missing step** (L795-806): derive SO(3,1) from the matrix algebra alone, or state D2; derive the diagonal-connection dynamics; derive the locked frame and its non-degeneracy. Specifying the full operator content does not close D.
- **Gating** (re-derived from live text):
  - ch17 order item 1 (L652-655): D1 must "specify the omega, A_mu, B and ghost operators needed by Problem F".
  - Then item 3, Problem F.
  - Then N.
  - The supplied-ghost status is appH L1243-1245: "the diffeomorphism ghost is a supplied input of the infrared sector and not a consequence of eq:Smicro".
- **Original target of this edge** (frontier D.ghost-S-component; review-132-r2 avenue 1): whether adjoining the S-valued ghost component turns the bare A.D block into M.
- **Dependencies:**
  - the class relations (L1616-1636);
  - the item-126 finite-N obstruction (L1742);
  - item 132 (L1744-1753);
  - the specified M = Lap + Ric (L3242, sec:status-F) with its R = +2 sphere calibration;
  - the heat-kernel coefficients eq:appA-a0..a2.
- **Classification:** PROGRAMME-CONDITIONAL. Nothing is DERIVED for the programme.
- **Discrepancy check:** none found. The ledger D label, the ch17 order item 1 wording and the frontier pointers agree. The frontier's "ch17 L653-656" is L652-655 in the live file, an off-by-one pointer drift only.

## Source reading

Digest + targeted reads. `make_digest.py --check` printed DIGEST CURRENT, which is weak evidence on this dirty tree. I therefore pinned the live appH sha1 0e873a20772ebb26557995e7197096466e6d1934, which equals item 132's POST.

Read in full:
- appH L765-806 (D ledger and Missing step);
- L1201-1253 (FP determinants paragraph, supplied-ghost status);
- L1616-1636 (first-order equivariant class, class relations, matrix equation, the L1630 identification sign);
- L1638-1703 (flat-point and one-loop paragraphs, including the printed fluctuation operator at L1702);
- L1742 (finite-N obstruction, Clifford and 5x5 models);
- L1744-1753 (item 132);
- L3242 (specified M, E_gh = -Ric, a_1 = 5R/3, weight -2);
- ch02 eq:christoffel / eq:riemann;
- appA eq:appA-a0..a2;
- ch17 L650-660.

Other inputs:
- review-132-r2, read in full, including its Classification of claims and ranked avenues;
- proposal-132 script B, header and structure;
- frontier.yaml, the chain-7 / D.ghost-* / F.gate-ghost records;
- the last ledger block;
- the SME scout 2026-11-27, which has no ghost route; routes 3 and 7 are irrelevant here.

No full scan was performed and none is required: no definition, assumption, scope statement or status passage is changed.

## Research and reasoning

### 0. Hypothesis class, stated explicitly

- **Item-126 class** (frontier `hypothesis_class` of 126; L1742): finite N, *-algebra data with anti-Hermitian S_cd, and the so(3,1) bracket retained in the S-sector. Only the trivial realisation exists there. Q = [X^a,[X_a, .]] = 0, so M (a non-zero differential operator) is not realised. That is a vacuous negative, and it is all this class gives.
- **Relaxation used** (review-126-r2 ranked relaxation (2), "release H1: unitary fibres at N = infinity"): the L1616 class itself on L²(Z), where Z is the Lorentz frame bundle. This is the unitary realisation that L1742 says requires N = infinity.
- **Further hypotheses of every statement below:**
  - (H-a) a supplied geometric background with tetrad e, the Levi-Civita spin connection, T = F = 0 and t_a = A_a = 0. Item (iv) relaxes A_a and F.
  - (H-b) the bosonic eq:Smatrix with C = 0; no fermions.
  - (H-c) S-invariant first-order ghost operators, and in (vi) S-equivariant first-order fluctuations.
  - (H-d) tree-level gauge-fixing structure.
  - (H-e) heat-kernel coefficients as local polynomial invariants contracted with eta. The continuation is not fixed.

### 1. Realisation and the derived sign (claim i)

I take D_a = u_a^b e_b^mu (d_mu - u_f^g w_mu^c_g d/du_f^c) verbatim from L1622, with w the Levi-Civita spin connection w_mu^c_g = e^c_nu (d_mu e_g^nu + Gamma^nu_{mu l} e_g^l). S_cd is the left action on the label index, (G_cd)_a^e = eta_ad delta^e_c - eta_ac delta^e_d. Script 133A checks the following exactly:
- [S_cd, D_a] = eta_ad D_c - eta_ac D_d at all u, on the ambient GL(4) chart.
- [D_a, D_b] is purely vertical, so T = 0.
- Its S-coefficients equal -R^{cd}_{ab} componentwise at the sample point. The ratio set is {-1}, compared against an independent eq:riemann computation of the frame components.

So s_R = -1. This is a property of the realisation, not a convention choice: flipping the sign is rejected (tooth A3). It agrees with the L1630 identification R_ab^{ae} = -Ric_b^e and with the L1742 Clifford model.

### 2. The ghost operator (claim ii)

**Lemma (standard).** For an equivariant function f: Z -> V, B_a f at the frame u equals (Nabla_{e_a} f) in that frame. Applied twice with the outer label held fixed, it gives the covariant Hessian.

Let Lambda = xi^H + lam^V + phi, where xi^H = xi^a D_a is the horizontal lift and lam^V = (1/2) lam^{cd} S_cd is the vertical field of an equivariant two-form. Both are S-invariant (script A1, checked at u = 1 and at a non-trivial Lorentz u).

Using only the two class relations:
- [D_a, xi^H] = (Nabla_a xi)^H + (i_xi R_a)^V
- [D_a, lam^V] = (Nabla_a lam)^V - lam^c_a D_c
- [D_a, phi] = Nabla_a phi

So L_{D_a} acts on invariant first-order operators as Nt_a = Nabla_a + C_a, with (C_a xi)^{cd} = xi^b R_ab^{cd}, (C_a lam)^c = -lam^c_a and C_a phi = 0. Hence Q = sum_a eta^aa Nt_a Nt_a = g^{ab} Nt_a Nt_b. Expanding gives the displayed components:
- xi' = Lap xi - Ric xi + 2 div lam, where the order-zero term C_a C^a xi = R_ab^{ae} xi^b = -Ric xi;
- lam' = Lap lam + lam^{ab} R_ab + 2 (Nabla^a xi^b) R_ab + xi^b Nabla^a R_ab;
- phi' = Lap phi.

The endomorphism is E(-Q) = 0.

**Curvature of Nt.** [Nt_a, Nt_b] = L_{[D_a,D_b]} = L_{(1/2) R_ab S}. On invariant V this is -(1/2) V(R_ab^{cd}) S_cd, which lies in Lambda² only. Directly:
- the TM -> TM block is R^c_{eab} + [C_a,C_b] restricted to TM, which is -(R_{ceab} + R_{cabe} + R_{cbea}) = 0 by the first Bianchi identity;
- the Lambda² -> TM block is zero because C_{lam->xi} is built from eta.

Script 133B checks both (B1). Script 133C, by Gilkey extraction straight from the bundle operator, confirms the principal symbol g^{mu nu} 1 and tr E_G = 0. That route does not use the Nt rewriting.

**Consequences.**
- The S-component is forced: Q xi^H has S-output 2 (Nabla xi) R + xi Nabla R, which is non-zero whenever Riem != 0, including on Ricci-flat Kasner (script A, case Kasner[L=0]). So A.D is not invariant.
- The first-order torsion terms of item 132 came from reading D_a = e_a on base functions, with torsion equal to the anholonomy and no fibre. On Z the class torsion is zero and every coefficient enters covariantly. That is an observation about item 132's hypothesis class, not a correction of it: item 132 is accurate for its class.

### 3. Comparison with M (claim iii)

- **Vector block.** It is Lap - Ric, which is minus the Hodge-de Rham Laplacian on 1-forms, against M = Lap + Ric.
- **No pointwise conjugation.** If Q = g (M + X) g^{-1} pointwise, then E transforms by conjugation, so 0 = E_Q forces E_M = -Ric = 0.
- **Heat kernel** (eq:appA-a2, total derivatives dropped). Script 133B uses exact random algebraic curvature tensors, built as sums of Kulkarni-Nomizu products, in both Euclidean and eta signature. The fits are exact (residual 0).
  - Q: E = 0, and tr Omega² is the Lambda² part only. 180 a_2 = (-35, 20, 25).
  - M: E = -Ric. 180 a_2 = (-11, 86, 40).
  - The Lambda² block alone: 180 a_2 = (66, -6, -15).
  - The vector block Lap - Ric gives (-11, 86, -20), which is the familiar Hodge 1-form value; I did not verify it against a published table.
  - The difference a_2(Q) - a_2(M) - a_2(L2) is (-90, -60, 0)/180. In the (E4, Weyl², R²) basis it is (120, -210, -50)/180.
- **Normalisation control (B6, Gauss-Bonnet).** With Delta_0, Delta_1 = H1 and Delta_2 = -Lap + Ric(x)1 + 1(x)Ric + kappa R(.), the identity 2 a_2(D0) - 2 a_2(D1) + a_2(D2) = E4/2 holds for every sample at exactly kappa = -1, the Weitzenboeck value. This calibrates the a_2 machinery (normalisation, sign of Omega², trace on Lambda²) against the Euler density.
- **a_1 equality.** a_1(Q) = tr(R/6 * 1_10) = 10R/6 = 5R/3 = 4R/6 + R = a_1(M). This is an exact equality of the curvature-linear coefficient and nothing more: a_0 is 10 versus 4 and a_2 differs. The ghost contribution -2 a_1 = -10R/3 recorded at L3242 is reproduced by the class ghost Q in background gauge. The count shift is -20, not -8.

### 4. Order-zero completion (claim iv)

Take D_a = B_a - i A_a. For a vector field X and a function f, [D_a, X] = [B_a, X] + i X(A_a), and [D_a, f] = B_a f is a function. In the decomposition (vector part | function part), Q is therefore block-triangular:
- the vector -> vector block is the F = 0 operator;
- the function -> function block is Lap;
- function -> vector is zero.

So det Q is independent of A_a. This is a bounded no-go for review-132 avenue 2 in this class: the order-zero completion cannot move the ghost determinant. The A_a-dependence sits only in the vector -> function entries, which do not enter the determinant.

### 5. Harmonic plus symmetric-frame gauge (claim v), the positive result

The gauge variation of the background is delta D_a = [Lambda, D_a] = -[D_a, Lambda]. Its D-component defines the frame perturbation, with D_a -> D_a - h_a^c D_c. From section 2, h_a^c = Nabla_a xi^c - lam^c_a, so h_ac = Nabla_a xi_c + lam_ac (script 133E, E1). The gauge functions use only background-covariant data that is read off the operators, as background gauge does:
- G1_ac = h_[ac]: 6 algebraic conditions;
- G2_c = Nabla^a h_(ac) - (1/2) Nabla_c h^a_a: 4 harmonic conditions;
- for the U(1) sector, Nabla^a alpha_a, which gives Lap on phi and is triangular as in section 4.

The total, 6 + 4 + 1 = 11, matches the class gauge count at L1624.

Then:
- G2 = (1/2)(Nabla^a Nabla_a xi_c + Nabla^a Nabla_c xi_a) - (1/2) Nabla_c Nabla.xi = (1/2)(Lap xi_c + Ric_cb xi^b) = (1/2)(M xi)_c. Here lam drops out because the symmetric part of h is lam-free.
- G1 = Nabla_[a xi_c] + lam_ac.

The FP matrix is therefore [[M/2, 0], [Nabla_[., .], 1_6]], and det = det(M/2) * det(1_6). Script 133E checks G2 = (1/2) M xi on the bundle, computing Nabla as D_a acting on equivariant coefficient functions, against an independent base-tensor M. It also checks that G2 is lam-independent (xi = 0 gives G2 = 0) and that the lam-coefficient of G1 is the identity. Backgrounds: S² x R², FLRW, Kasner, Schwarzschild (m = 1, r = 9/2) and the generic frame. The results are listed in the reproduction pack.

**Meaning.** The diffeomorphism-plus-local-Lorentz gauge algebra of the class is realised by unitary matrix conjugations (L1624; HanadaKawaiKimura2006). With the S-valued component adjoined, it has M as its FP operator in this gauge, and the Lorentz ghost is pointwise there. This parallels the Presentation-B statement at L1201-1253, now from the matrix gauge transformations. In matrix background gauge the ghost is Q instead. The two ghosts are not equal as operators, which is expected for different gauge conditions. Gauge independence of physical one-loop results then has to come from the fluctuation sector. That is open avenue 1.

**What this is not.**
- It is not M derived from eq:Smicro, the Presentation-B action with g0 fixed.
- It is not an identification of this class with the locked block.
- It is not a computation of the gauge-fixed fluctuation operator.

### 6. Fluctuation sector, in-folder evidence only (not in the payload)

For equivariant first-order fluctuations A_b = h_b^c D_c + (1/2) w_b^{cd} S_cd + al_b (44 components), the printed operator at L1702 gives M_D A_b = [D^a,[D_a,A_b]] - 2 K_b, with K_b = [[D_a,D_b], A^a]. K is order zero. Its label part is Ric_b^c A_c (x) 1_11, coming from [S_cd, A^a] equal to a label rotation. Its derivative part has zero diagonal.

Script 133D on S² x R² (Lorentzian, R = 2):
- D1: K is algebraic, and a y-dependence control gives the same K.
- D2: tr K = 22 = 11R.
- D4: an undressed-label tooth gives tr K = 0.

Implication: tr E(-M_D) = 2 tr K = 22R, so a_1(fluct) = 44R/6 - 22R = -44R/3, provided [D^a,[D_a,.]] on the labelled family has zero endomorphism (the lemma of section 2 with one extra LC index). D3 tests that claim by Gilkey extraction on the closed al-sector, and it passes: tr E_G = -4 = -2R on S² x R² (`out-133D-S2-d3.txt`). The extension to the (h, w) sector rests on the same lemma and was not extracted separately. The background-gauge one-loop data of the class is then N_0 = 44 - 2·11 = 22 (the "22" of L1660) and A_1 = -44R/3 - 2(5R/3 + R/6) = -55R/3, in background Feynman gauge and with the stated truncation. I keep this out of the manuscript text for this round: it is a different object from the ghost question and is the next package (avenue 1).

### Literature

No new citation. The structure equations of the frame bundle (horizontal standard fields and vertical fundamental fields) are textbook material (Kobayashi-Nomizu vol. I, ch. III). I do not cite them in the payload, and the needed statements are verified by script. Hanada-Kawai-Kimura (bib HanadaKawaiKimura2006) is already cited at L1622-1624 for "local rotations are matrix gauge transformations". I did not re-fetch it, and the payload relies on it only through the live text. The Gilkey extraction formula (Vassilevich2003, already in bib) is used only in the scripts. Not independently verified: the claim that (-11, 86, -20) is the published Hodge 1-form b4. I recall it but did not check a source, and the payload does not state it.

## Claim classification

| # | Claim | Class |
|---|---|---|
| i | s_R = -1 on the frame-bundle realisation (R_ab^{cd} = -R^{cd}_{ab}) | established derivation within class (H-a); exact checks on 4 frames (S²×R² Lorentzian and Euclidean, FLRW, Kasner); generic frame run pending, not relied on |
| ii | Q = g^{ab} Nt_a Nt_b, E = 0, curvature valued in Lambda²; A.D not invariant; no torsion terms on Z | established derivation within class (H-a..c) |
| iii | Q != M: vector block Lap - Ric; no pointwise conjugacy if Ric != 0; heat-kernel table; a_1 equal, a_0 and a_2 differ; no factorisation through M and L2 | established (pointwise algebraic identities; formal for Lorentzian, H-e) |
| iv | order-zero completion (A_a, F != 0) leaves det Q unchanged | established within class (bounded no-go for review-132 avenue 2) |
| v | in the gauge h_[ac] = 0 and harmonic, det FP = det(M/2) * const; S-ghost pointwise | conditional result: established within class plus the chosen gauge; class not selected, background supplied, N = infinity, Presentation-B bridge absent |
| vi | fluctuation tr K = 11R; a_1(fluct) = -44R/3; N_0 = 22, A_1 = -55R/3 | in-folder: tr K established on one background (S² x R²); D3 confirms the zero-endomorphism lemma on the al-sector; the (h, w) sector extraction is not run; not proposed for the manuscript |
| - | Supplied ghost of the locked block derived | **unresolved** (gated on the class to Presentation-B bridge, L1636; D1) |
| - | SO(3,1), frame, non-degeneracy from matrix dynamics | unresolved (untouched) |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex` only.

- **Placement:** one new paragraph, the last paragraph of sec:status-D, directly after the item-132 paragraph (L1744-1753) and before `\section{Problem E: signature}`.
- **Anchor:** `\section{Problem E: signature}`. It occurs exactly once (count 1, verified by the generator, G1).
- **Splice:** canonical, replace(anchor, payload + anchor). The payload ends CRLF CRLF.
- **What is kept:** all existing text, unchanged. Nothing is replaced. Three accepted substrings are guarded unchanged (G4):
  - the L1630 identification;
  - the Clifford 12 D_b;
  - "decided against within this hypothesis class" (item 132).

**Payload file:** `proposals/133-d-ghost-s-component/payload-133.tex`
- CRLF, 29 lines, 6324 bytes, sha1 0a102925ddb42ade6bafc8e576586a55e1ac6648, no BOM, ends CRLF CRLF.
- Source: `payload-133-src.tex`, normalised to CRLF by the generator.

**Hashes:**
- PRE appH sha1 0e873a20772ebb26557995e7197096466e6d1934 (890522 B).
- Expected POST sha1 9f171930e3ef7a8cdbce335fffd83eb493334bf3 (896846 B, delta = 6324 = payload). The file is `appH-spliced-133.tex`.

**Payload properties:**
- Refs (all verified to exist once): eq:christoffel, eq:riemann, eq:appA-a0, eq:appA-a2, ass:frame-lock, ass:nondeg, ass:local-lorentz.
- No new label.
- One status sentence, matching the D ledger label verbatim: "Problem~D remains OPEN, CRITICAL PATH and PROGRAMME CONDITIONAL."
- "OPEN" occurs once.
- No process language (G2 forbids DERIVED, "closes Problem", researcher, proposal, gatekeeper).

```latex
\paragraph{The \(\mathcal S\)-valued ghost component on the frame bundle: the background-gauge ghost, the derived curvature sign and the harmonic gauge (conditional; not closure).}
At finite \(N\) with anti-Hermitian \(\mathcal S_{cd}\) and the \(\mathcal S\)-sector bracket retained, the class relations admit only \(\mathcal S_{cd}=0\) and \(\mathbb D_a=0\), by the paragraph on finite matrix size above, so there the ghost operator vanishes and realises nothing; the \(\mathcal S\)-valued ghost component is therefore examined in the unitary realisation at \(N=\infty\). Let \(Z\) be the Lorentz frame bundle of a supplied background in the coordinates of the class, with \(\mathbb D_a\) the horizontal standard fields of the Levi-Civita connection and \(\mathcal S_{cd}\) acting on the label, so that \(\mathsf T=\mathsf F=0\) and \(\mathsf t_a=A_a=0\), and take as ghost fluctuation the \(\mathcal S\)-invariant first-order operator
\[
\Lambda=\xi^a\mathbb D_a+\tfrac12\lambda^{cd}\mathcal S_{cd}+\varphi
\]
with a vector field \(\xi\), a two-form \(\lambda\) and a function \(\varphi\) on the base, in frame components; \(\nabla\) is the Levi-Civita derivative of~\eqref{eq:christoffel} and \(R^{cd}{}_{ab}\) are the components of~\eqref{eq:riemann} with the first pair raised. The following hold exactly and were checked in exact arithmetic on \(S^2\times\mathbb R^2\) in both signatures, on the flat-sliced Friedmann background and on Kasner. (i)~\([\mathbb D_a,\mathbb D_b]=\tfrac12\mathsf R_{ab}{}^{cd}\mathcal S_{cd}\) with \(\mathsf R_{ab}{}^{cd}=-R^{cd}{}_{ab}\): the bundle fixes the sign \(s_{\mathsf R}\) of the preceding paragraph to \(-1\), the identification sign recorded with the matrix equation, and the calibrated sign \(+1\) is not realised. (ii)~The background-gauge ghost operator \(\mathcal Q\Lambda=\sum_a\eta^{aa}[\mathbb D_a,[\mathbb D_a,\Lambda]]\) has the components
\[
\begin{aligned}
\xi'^{e}&=\nabla^a\nabla_a\xi^e-\mathrm{Ric}^e{}_b\,\xi^b+2\nabla_a\lambda^{ae},\qquad
\varphi'=\nabla^a\nabla_a\varphi,\\
\lambda'^{cd}&=\nabla^a\nabla_a\lambda^{cd}+\lambda^{ab}\mathsf R_{ab}{}^{cd}
+2\,(\nabla^a\xi^b)\,\mathsf R_{ab}{}^{cd}+\xi^b\,\nabla^a\mathsf R_{ab}{}^{cd},
\end{aligned}
\]
so \(\mathcal Q\) is the connection Laplacian \(g^{ab}\tilde\nabla_a\tilde\nabla_b\) of \(\tilde\nabla=\nabla+C\), with \((C_a\xi)^{cd}=\xi^b\mathsf R_{ab}{}^{cd}\), \((C_a\lambda)^c=-\lambda^c{}_a\) and \(C_a\varphi=0\), and its endomorphism vanishes; by the first Bianchi identity the curvature of \(\tilde\nabla\) takes values in the two-forms only. The vector field \(\xi\) alone therefore has a two-form image wherever the Riemann tensor is non-zero: the vector block of the preceding paragraph is not an invariant subspace, the \(\mathcal S\)-valued component is required for a closed ghost space, and on the bundle the first-order torsion terms of the bare frame derivations do not occur. (iii)~\(\mathcal Q\) is not \(M\). Its vector block \(\nabla^2-\mathrm{Ric}\) carries the opposite endomorphism sign; an operator with vanishing endomorphism is not pointwise conjugate to \(M\) plus an operator on the two-forms where \(\mathrm{Ric}\neq0\); and the coefficients \eqref{eq:appA-a0}--\eqref{eq:appA-a2}, with total derivatives dropped and the contractions taken with \(\eta\), the continuation not being fixed, are
\[
\begin{array}{lccc}
 & a_0 & a_1 & 180\,a_2\ \text{on}\ \bigl(R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma},\,R_{\mu\nu}R^{\mu\nu},\,R^2\bigr)\\[2pt]
\mathcal Q\ \text{on vectors and two-forms} & 10 & \tfrac53R & (-35,\,20,\,25)\\
M\ \text{on vectors} & 4 & \tfrac53R & (-11,\,86,\,40)\\
\text{two-form block of}\ \mathcal Q & 6 & 0 & (66,\,-6,\,-15)
\end{array}
\]
as pointwise algebraic identities. The curvature-linear coefficients agree, \(\tfrac{10}{6}=\tfrac46+1\), while \(a_0\) and \(a_2\) differ, and \(a_2\) of \(\mathcal Q\) differs from the sum for \(M\) and the two-form block by \(-\tfrac1{180}\bigl(90\,R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}+60\,R_{\mu\nu}R^{\mu\nu}\bigr)\), so the heat kernel of \(\mathcal Q\) does not factorise through \(M\) and that block. (iv)~With \(\mathbb D_a-\mathrm iA_a\) and \(\mathsf F\neq0\), the commutator of a first-order operator with a function is a function, so the function component of the ghost is fed by \(\xi\) and \(\lambda\) and feeds nothing back: in this class the order-zero completion leaves the determinant of the ghost operator unchanged. (v)~The same gauge transformations, \(\mathbb D_a\to\mathbb D_a-[\mathbb D_a,\Lambda]\), give the frame perturbation \(h_{ac}=\nabla_a\xi_c+\lambda_{ac}\) as the \(\mathbb D\)-component, lowered with \(\eta\). In the gauge
\[
h_{[ac]}=0,\qquad \nabla^ah_{(ac)}-\tfrac12\nabla_c h^a{}_a=0,
\]
the Faddeev--Popov operator in \((\xi,\lambda)\) is block lower-triangular: the harmonic row is \(\tfrac12\bigl(\nabla^a\nabla_a\xi_c+\mathrm{Ric}_{cb}\,\xi^b\bigr)=\tfrac12(M\xi)_c\), independent of \(\lambda\), and the symmetric-frame row is \(\nabla_{[a}\xi_{c]}+\lambda_{ac}\), so the determinant is \(\det(M/2)\) times a field-independent constant (checked on the Lorentzian backgrounds above and on Schwarzschild). In this gauge the \(\mathcal S\)-valued component is a pointwise local Lorentz ghost, as for the locked block in the paragraph on Faddeev--Popov determinants above, and within the class the supplied operator \(M\) is the Faddeev--Popov operator of the matrix gauge transformations; in the matrix background gauge it is not. Scope: the first-order equivariant class at \(N=\infty\) on a supplied background with Levi-Civita data; \(\mathcal S\)-invariant first-order ghosts only, the non-equivariant, higher-order and bilocal modes of End of the Hilbert space not being treated; the gauge-fixing structure at tree level, with no gauge-fixed fluctuation operator computed in the harmonic gauge. The class is not selected by the matrix integral and is not shown to reproduce Presentation~B, so the supplied ghost of the locked block is not thereby derived, and Assumptions~\ref{ass:frame-lock}, \ref{ass:nondeg} and~\ref{ass:local-lorentz} are not discharged. These statements do not establish the matrix-derived realisation of the ghost operator that Problem~D requires: Problem~D remains OPEN, CRITICAL PATH and PROGRAMME CONDITIONAL.
```

This block is the LF rendering of the payload. The integrator must use the CRLF bytes of payload-133.tex (sha1 above), not this block. The key displays are:
- the definition of Lambda;
- the components of Q (an aligned display);
- the a_0/a_1/a_2 array;
- the gauge h_[ac] = 0, Nabla^a h_(ac) - (1/2) Nabla_c h^a_a = 0.

Every long formula is in a display (right-margin discipline). The cert results are below.

**Stale passages elsewhere:**
- The item-132 paragraph (L1744-1753) is not stale. It is accurate for its bare-derivation class, and the new paragraph refers to it as "the preceding paragraph".
- L3242 (F, Alternate-scope) says "the curvature-squared coefficients of the vector ghost ... are not evaluated". The new paragraph evaluates a_2 of M as a pointwise identity. L3242's sentence stays true as a statement about that paragraph's own truncation record. I do not edit F text, because it is a parallel-chain passage (disjoint-work rule). I flag it for a later F package (frontier F.ghost-a2-curvature), which may cite the D-section value.

## Verification scripts

All scripts are in `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\133-d-ghost-s-component\`, run with Python 3.11.9 and sympy.

| script | checks | run | expected invariant |
|---|---|---|---|
| verify_133A_bundle_ghost.py | A0 relations, T = 0, s_R = -1; A1 S-invariance; A2 exact Q formula (D and S components); A3 teeth (s_R = +1 rejected; M-reading rejected) | `python verify_133A_bundle_ghost.py S2` / `FLRW` / `Kasner` / `generic` / `euclid` | `SUMMARY 133A: 16/16 PASS` (S2, Kasner: two cases each), `8/8` (FLRW, euclid, generic); ratio set `{-1}` |
| verify_133B_heat_kernel.py | B1 Bianchi (curvature into Lambda²), B2 E(-Q) = 0, B3 a_1 table, B4 a_2 fits, B5 teeth, B6 Gauss-Bonnet calibration | `python verify_133B_heat_kernel.py` | `SUMMARY 133B: 24/24 PASS`; `180*a2` Q `[-35, 20, 25]`, M `[-11, 86, 40]`, L2 `[66, -6, -15]`; diff `[-90, -60, 0]`; `kappa={-1}` |
| verify_133C_gilkey_extract.py | Gilkey extraction from the bundle operator: symbol g^{mu nu} 1, tr E_G = 0, a_1(Q) + a_1(phi) = 11R/6 | `python verify_133C_gilkey_extract.py ghost` | S2xR2: `trE=0 R=2` PASS (others in out-133C-ghost.txt) |
| verify_133D_fluct_trace.py | K order zero; tr K = 11R; tooth; al-sector Gilkey | `python verify_133D_fluct_trace.py S2` | `trK=22 R=2` PASS; D4 `trK=0` |
| verify_133E_harmonic_gauge.py | E1 h_ac = Nabla_a xi_c + lam_ac; E2 G2 = M xi/2, lam-independent, G1 identity block; E3 teeth | `python verify_133E_harmonic_gauge.py S2` / `FLRW` / `Kasner` / `Schw` / `generic` | `SUMMARY 133E[S2]: 11/11 PASS` (others in out-133E-*.txt) |
| gen_payload_133.py | PRE pin, ledger-label presence, CRLF/BOM, one status sentence, anchor uniqueness, refs, kept substrings, size; 7 injected controls (all GUARD-FIRED) | `python gen_payload_133.py` | POST sha1 `9f171930e3ef7a8cdbce335fffd83eb493334bf3`, delta 6324 |
| run_cert_133.py | out-of-repo pdflatex x2 on ctrl and splice trees in %TEMP%\build133; Overfull > 2pt, undefined and multiply-defined refs, pages, pdftotext probe | `python run_cert_133.py` | see cert-133.txt |

**Off-default and positive controls:**
- Euclidean signature (euclid case);
- a non-trivial Lorentz u for the invariance check;
- Ricci-flat Kasner, where the M-rejection must come from the S-output;
- the generic unipotent frame with no symmetry;
- Schwarzschild in E;
- sign flips as teeth in A and B.

The reproduction results that were still pending when this section was written are recorded in the "Reproduction status" section at the end.

## Decisions Taken

- **Class choice (routine, within core).** The item-126 class is trivial for this question, so I took review-126-r2 relaxation (2), unitary fibres at N = infinity. That is the class at L1616 as printed. I rejected:
  - relaxation (1), non-anti-Hermitian S at finite N (5x5, Clifford): there is no base manifold, so M is undefined, and the expected outcome is the same no-go;
  - relaxation (3), the coefficient algebra: it is not needed.
- **Gauge (routine).** I report both the matrix background gauge, which gives Q, and the harmonic plus symmetric-frame gauge, which gives M ⊕ pointwise. A gauge choice is a choice of method, not a core change. The positive realisation is stated only for the named gauge.
- **Payload scope.** The fluctuation-sector a_1 (section 6) is excluded from the payload. It is a separate object, it carries one pending sub-check (D3), and it is the next package.
- **F-section text untouched.** This follows the disjoint-chain rule; flagged above.

## Milestone assessment

None. The positive result (v) is that M is the FP operator of the class's matrix gauge transformations in a named gauge. It is a sub-lemma for the D1 ghost specification (ch17 order item 1), but it keeps three unestablished premises: the class is not selected, the background is supplied, and there is no bridge to Presentation B. By the stated bar it is not a critical-path step derived from the matrix theory. The gatekeeper decides.

## Status-label recommendation

The current critical-path set per ch17 and the ledger is A, B, C, D1, E, F, G-derived, N. Affected labels: none. D stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Author decision needed

None.

## Remaining open step

Ranked derivation-first:

1. **Gauge-fixed fluctuation operator of the class in the harmonic plus symmetric-frame gauge**, then the one-loop sector sum of the class with the now class-derived ghost M (+ pointwise Lorentz). This is positive-aimed. It supplies class-level F inputs (N_0, A_{1,R}, a_2) and transfers to F's Alternate-scope data at L3242, which consumes M with weight -2.
2. **Background-gauge one-loop sector sum of the class** (section 6: complete D3; then a_2 of the fluctuation operator), plus an on-shell (Ricci-flat) gauge-independence test against avenue 1. Positive-aimed consistency datum.
3. **Bridge from the class to Presentation B** (L1636 "not shown to reproduce Presentation B"). This would carry (v) to the supplied ghost of the locked block (L1243-1245). It is gated on D1, which is the most upstream step. The transferable finding is the gauge-algebra realisation and the identity-block Lorentz ghost.
4. **Non-equivariant, higher-order and bilocal ghost modes of End(H)**, with a regulated trace.
5. **Background torsion T != 0** (the torsion modes at L1632).
6. **Bottom (expected to give the same no-go):** finite-N non-unitary S. Not proposed next.

Frontier bookkeeping for the orchestrator:
- D.ghost-derived-sR: decided in this class (s_R = -1).
- D.ghost-order0-completion: decided negative in this class (inert).

## Special instructions for the gatekeeper

- Do not let the text or the review assert any of the following:
  - that the supplied ghost of the locked block is derived;
  - that D1 or D advances in status;
  - that the class is selected;
  - that a_1 equality implies det Q = det M.
- Re-check the sign in (i) independently. The S² frame bundle SO(3) is a quick hand check: with B_1 = L_1, B_2 = L_2 and S_12 = -L_3, R_12^{12} = -1 against eq:riemann +1.
- Re-check the triangularity in (v), and that lam drops out of h_(ac).
- Re-check the Gauss-Bonnet calibration B6 before trusting the a_2 table.
- Run at least one off-default case: euclid, generic or Schw.
- **Optional NIT (not fixed, to avoid a recert):** the payload uses M without restating its definition. The adjacent item-132 paragraph points to its specification in sec:status-F.
- **Scope of "checked on ... backgrounds":** the sentence that opens (i)-(v) covers the exact bundle checks. The a_2 table in (iii) is a pointwise algebraic identity (script B, random curvature tensors) and the payload says so ("as pointwise algebraic identities"). a_1(Q) was also re-derived by Gilkey extraction on S² x R² and FLRW.
- The (iii) wording "not pointwise conjugate ... where Ric != 0" relies on E transforming by conjugation; on Ricci-flat backgrounds only the a_2 statement applies.

## Reproduction status (recorded at submission)

Every output file is in this folder.

**A (bundle ghost):**
- `out-133A-S2.txt`: 16/16 (S² x R² Lorentzian, with lam and with lam = 0, random Lorentz u).
- `out-133A-FLRW.txt`: 8/8.
- `out-133A-Kasner.txt`: 16/16 (Ricci-flat; M-rejection via the S-output).
- `out-133A-euclid.txt`: 8/8.
- `out-133A-generic.txt`: still running at submission. The payload does not rely on it: its wording was narrowed to "S² x R² in both signatures, flat Friedmann, Kasner".

**B (heat kernel):** `out-133B.txt`: 24/24, including the B6 Gauss-Bonnet calibration (kappa = -1).

**C (Gilkey extraction, ghost):** `out-133C-ghost.txt`:
- S² x R²: trE = 0, R = 2;
- FLRW: trE = 0, R = 336/25;
- the Euclidean case was still running at submission.

**D (fluctuation trace):**
- `out-133D-S2.txt`: D1, D2 (trK = 22 = 11R), D4 tooth and D1-control PASS. The trailing traceback is a pre-fix Gilkey helper bug in the D3 stage of that run (`sum` start value), which was fixed in 133C.
- `out-133D-S2-d3.txt`: D3 re-run with the fixed helper, 2/2 (trE = -4 = -2R).

**E (harmonic gauge):** S2, FLRW, Kasner and Schw each 11/11. The generic case was still running at submission and is not relied on.

**Generator:** `out-gen-133.txt`:
- PRE 0e873a20... pinned;
- payload 6324 B, sha1 0a102925ddb42ade6bafc8e576586a55e1ac6648;
- POST sha1 9f171930e3ef7a8cdbce335fffd83eb493334bf3 (896846 B);
- all 7 controls GUARD-FIRED;
- JOIN `L.



` before the anchor.

**Cert:** `cert-133.txt` (current payload):
- ctrl and splice: pass1 and pass2 rc = 0;
- overfull > 2pt = 0 in both (max 1.22pt, the pre-existing box);
- undef = 0, mult = 0;
- pages 450 -> 452;
- probe hits 0 -> 1.

`cert-133.superseded-v1.txt` is the cert of the earlier 6323-byte payload. That payload was superseded only by narrowing two scope phrases about which backgrounds were checked. The cert result was identical.

**Exact re-run commands** (from the folder):

```
python verify_133B_heat_kernel.py
python verify_133A_bundle_ghost.py Kasner
python verify_133E_harmonic_gauge.py FLRW
python verify_133D_fluct_trace.py S2 d3only
python gen_payload_133.py
python run_cert_133.py
```

Run times:
- B: about 2 s;
- A, E and C per case: 2-15 min;
- the generic frames: much longer;
- cert: about 25 min.

