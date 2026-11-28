# Proposal 133-d-ghost-s-component, round 2

## Result

Unchanged in mathematics from round 1; this round applies the review-r1 text findings and re-certifies the new bytes. The result is conditional and does not close anything.

On the Lorentz frame bundle of a supplied background (the first-order equivariant class of appH L1616-1636, unitary realisation at N = infinity, Levi-Civita data, S-invariant first-order ghosts Lambda = xi^a D_a + (1/2) lam^{cd} S_cd + phi):

1. s_R = -1 is derived in the class (the L1630 identification sign; the calibrated +1 is not realised).
2. The background-gauge ghost operator Q is exactly the Bochner Laplacian of Nabla + C on vectors + two-forms (+ functions), E = 0, curvature in two-forms only; the bundle counterpart xi^a D_a of item 132's vector block is not invariant, so the S-valued component is required.
3. Q is not the supplied M of sec:status-F: a_1 agrees (5R/3), a_0 (10 vs 4) and a_2 differ (180 a_2: Q (-35,20,25), M (-11,86,40), two-form block (66,-6,-15)).
4. The order-zero completion (A_a, F != 0) leaves the ghost determinant unchanged (block-triangular).
5. In the gauge h_[ac] = 0 plus harmonic gauge, det FP = det(M/2) x const, and the S-valued component is a pointwise local-Lorentz ghost: within the class, M is the Faddeev-Popov operator of the matrix gauge transformations (in that gauge; not in the matrix background gauge).

Not established: class selection by the matrix integral; reproduction of Presentation B (so the supplied ghost of the locked block is not derived); the gauge-fixed fluctuation operator; non-equivariant/higher-order/bilocal modes; discharge of ass:frame-lock, ass:nondeg, ass:local-lorentz.

Problem D stays OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL.

### Round-2 changes (response to review-r1)

| finding | disposition | payload change |
|---|---|---|
| m1 (M undefined; collides with det M(Phi) of the FP-determinants paragraph) | APPLIED | "(iii)~\(\mathcal Q\) is not the ghost operator \(M\) specified in Section~\ref{sec:status-F}." Same pointer as item 132 (appH L1744). `sec:status-F` defined once (appH L2008). The later uses of M in (iii) and (v) now refer to this specified operator; the det M(Phi) of the FP-determinants paragraph is not named M in the new text. |
| m2 (L3242 "not evaluated" vs printed 180 a_2(M)) | APPLIED (optional clause) | after "as pointwise algebraic identities": "; these values are not used in the sector data of Section~\ref{sec:status-F}". This is a true statement about the current F text and adds no physics; the L3242 wording update stays queued for an F package (orchestrator bookkeeping, see below). |
| m3 (coverage sentence over-uniform) | APPLIED | "The following hold exactly and were checked ..." -> "Statements (i) and (ii) hold exactly and were checked in exact arithmetic on \(S^2\times\mathbb R^2\) in both signatures, on the flat-sliced Friedmann background and on Kasner." (iii) keeps "as pointwise algebraic identities"; (iv) is the structural argument; (v) keeps "(checked on the Lorentzian backgrounds above and on Schwarzschild)". |
| m4 (vector block of item 132 is A.D on the base, not xi^a D_a on Z) | APPLIED | "the bundle counterpart \(\xi^a\mathbb D_a\) of the vector block of the preceding paragraph is not an invariant subspace". |
| n1 (sign vs L1624 ghost operator) | APPLIED | after the definition of Q: ", the class ghost operator up to the sign of \(\hat X_a=\mathrm i\mathbb D_a\)," - verbatim the phrasing already used in the finite-N paragraph (appH L1742). |
| n2 (two similar status closers) | no action (gatekeeper: acceptable; each conditional paragraph carries its own scoped closer) | none |
| n3 (stale reproduction status) | APPLIED | proposal text only; see "Reproduction status (r2)". |
| n4 (out-133D-S2.txt ends in pre-fix traceback) | APPLIED as a NEW file `out-133D-S2-r2.txt` (the r1 out-file is kept byte-intact as the audited record) | none (133D is in-folder evidence only) |

No other sentence of the payload changed. Pinned r1 artefacts are untouched: `payload-133.tex` sha1 0a102925ddb42ade6bafc8e576586a55e1ac6648, `appH-spliced-133.tex` sha1 9f171930e3ef7a8cdbce335fffd83eb493334bf3, `gen_payload_133.py` sha1 c643e06f7242064fe7cb209eab0b74ac5d0bcac0, `run_cert_133.py` sha1 043dd2c7908f54edc0332fcc813d8a453d70c0d3, `cert-133.txt` sha1 3d7838c8f1c5ab0e784381d5966e634980a7bdf5 (certifies r1 bytes only).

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

**r2:** digest + targeted reads. Re-read at r2: review-r1.md, out-gk133-math-journal.txt, out-gk133-repro-journal.txt; live appH re-pinned (sha1 0e873a20772ebb26557995e7197096466e6d1934, 890522 B, unchanged since r1); anchor count 1; `\label{sec:status-F}` at L2008 (once); L1742 (n1 phrasing); L3242 (m2) and a search of sec:status-F (L2007-3243) for other uses of the vector-ghost curvature-squared coefficients (none; L3242 is the only mention); D ledger label L769-772 verbatim. No full scan: the payload changes no definition, assumption, scope or status passage. The r1 record follows.

**r1:** Digest + targeted reads. `make_digest.py --check` printed DIGEST CURRENT, which is weak evidence on this dirty tree. I therefore pinned the live appH sha1 0e873a20772ebb26557995e7197096466e6d1934, which equals item 132's POST.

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
- **Anchor:** `\section{Problem E: signature}`; count 1 in the live file (verified independently and by generator G1).
- **Splice:** canonical, `replace(anchor, payload + anchor, 1)`. The payload ends CRLF CRLF; the join before the anchor is `L.\r\n\r\n` (end of the D section, unchanged).
- **What is kept:** all existing text, unchanged. Nothing is replaced. Three accepted substrings are guarded unchanged (G4): the L1630 identification; the Clifford `12\,\mathbb D_b`; "decided against within this hypothesis class" (item 132).

**Payload file (r2, NEW):** `proposals/133-d-ghost-s-component/payload-133-r2.tex`
- sha1 `1794ff56f609ca11de26218f066db9da1e1d75a6`, 6602 bytes, 29 CRLF lines; CRLF-only (bare LF 0, bare CR 0); no BOM; ASCII-only; no tabs; no trailing whitespace; ends CRLF CRLF.
- Source: `payload-133-r2-src.tex` (LF), normalised by `gen_payload_133_r2.py`. The r1 payload `payload-133.tex` (sha1 0a102925ddb42ade6bafc8e576586a55e1ac6648) is kept byte-intact and is superseded.

**Hashes:**
- PRE appH sha1 `0e873a20772ebb26557995e7197096466e6d1934` (890522 B) - re-pinned against the live file at r2 time; unchanged since r1.
- POST sha1 `a665da404d156f078c1f494c7ef5d0edcedce0d1`, sha256 `f782299f6c3347d321f577a1ed0c31fb2c70843950d026801f7d5bd0da5912fa` (897124 B; delta 6602 = payload size). File: `appH-spliced-133-r2.tex` (byte-identical to an independent recomputation of the splice).

**Payload properties:**
- Refs (each verified defined once): eq:christoffel, eq:riemann, eq:appA-a0, eq:appA-a2, ass:frame-lock, ass:nondeg, ass:local-lorentz, sec:status-F (appH L2008; new in r2, used twice).
- No new label.
- One status sentence, matching the D ledger label (appH L769-772: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. ..."): "Problem~D remains OPEN, CRITICAL PATH and PROGRAMME CONDITIONAL." "OPEN" occurs once.
- No process language (G2 forbids DERIVED, "closes Problem", researcher, proposal, gatekeeper).

```latex
\paragraph{The \(\mathcal S\)-valued ghost component on the frame bundle: the background-gauge ghost, the derived curvature sign and the harmonic gauge (conditional; not closure).}
At finite \(N\) with anti-Hermitian \(\mathcal S_{cd}\) and the \(\mathcal S\)-sector bracket retained, the class relations admit only \(\mathcal S_{cd}=0\) and \(\mathbb D_a=0\), by the paragraph on finite matrix size above, so there the ghost operator vanishes and realises nothing; the \(\mathcal S\)-valued ghost component is therefore examined in the unitary realisation at \(N=\infty\). Let \(Z\) be the Lorentz frame bundle of a supplied background in the coordinates of the class, with \(\mathbb D_a\) the horizontal standard fields of the Levi-Civita connection and \(\mathcal S_{cd}\) acting on the label, so that \(\mathsf T=\mathsf F=0\) and \(\mathsf t_a=A_a=0\), and take as ghost fluctuation the \(\mathcal S\)-invariant first-order operator
\[
\Lambda=\xi^a\mathbb D_a+\tfrac12\lambda^{cd}\mathcal S_{cd}+\varphi
\]
with a vector field \(\xi\), a two-form \(\lambda\) and a function \(\varphi\) on the base, in frame components; \(\nabla\) is the Levi-Civita derivative of~\eqref{eq:christoffel} and \(R^{cd}{}_{ab}\) are the components of~\eqref{eq:riemann} with the first pair raised. Statements (i) and (ii) hold exactly and were checked in exact arithmetic on \(S^2\times\mathbb R^2\) in both signatures, on the flat-sliced Friedmann background and on Kasner. (i)~\([\mathbb D_a,\mathbb D_b]=\tfrac12\mathsf R_{ab}{}^{cd}\mathcal S_{cd}\) with \(\mathsf R_{ab}{}^{cd}=-R^{cd}{}_{ab}\): the bundle fixes the sign \(s_{\mathsf R}\) of the preceding paragraph to \(-1\), the identification sign recorded with the matrix equation, and the calibrated sign \(+1\) is not realised. (ii)~The background-gauge ghost operator \(\mathcal Q\Lambda=\sum_a\eta^{aa}[\mathbb D_a,[\mathbb D_a,\Lambda]]\), the class ghost operator up to the sign of \(\hat X_a=\mathrm i\mathbb D_a\), has the components
\[
\begin{aligned}
\xi'^{e}&=\nabla^a\nabla_a\xi^e-\mathrm{Ric}^e{}_b\,\xi^b+2\nabla_a\lambda^{ae},\qquad
\varphi'=\nabla^a\nabla_a\varphi,\\
\lambda'^{cd}&=\nabla^a\nabla_a\lambda^{cd}+\lambda^{ab}\mathsf R_{ab}{}^{cd}
+2\,(\nabla^a\xi^b)\,\mathsf R_{ab}{}^{cd}+\xi^b\,\nabla^a\mathsf R_{ab}{}^{cd},
\end{aligned}
\]
so \(\mathcal Q\) is the connection Laplacian \(g^{ab}\tilde\nabla_a\tilde\nabla_b\) of \(\tilde\nabla=\nabla+C\), with \((C_a\xi)^{cd}=\xi^b\mathsf R_{ab}{}^{cd}\), \((C_a\lambda)^c=-\lambda^c{}_a\) and \(C_a\varphi=0\), and its endomorphism vanishes; by the first Bianchi identity the curvature of \(\tilde\nabla\) takes values in the two-forms only. The vector field \(\xi\) alone therefore has a two-form image wherever the Riemann tensor is non-zero: the bundle counterpart \(\xi^a\mathbb D_a\) of the vector block of the preceding paragraph is not an invariant subspace, the \(\mathcal S\)-valued component is required for a closed ghost space, and on the bundle the first-order torsion terms of the bare frame derivations do not occur. (iii)~\(\mathcal Q\) is not the ghost operator \(M\) specified in Section~\ref{sec:status-F}. Its vector block \(\nabla^2-\mathrm{Ric}\) carries the opposite endomorphism sign; an operator with vanishing endomorphism is not pointwise conjugate to \(M\) plus an operator on the two-forms where \(\mathrm{Ric}\neq0\); and the coefficients \eqref{eq:appA-a0}--\eqref{eq:appA-a2}, with total derivatives dropped and the contractions taken with \(\eta\), the continuation not being fixed, are
\[
\begin{array}{lccc}
 & a_0 & a_1 & 180\,a_2\ \text{on}\ \bigl(R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma},\,R_{\mu\nu}R^{\mu\nu},\,R^2\bigr)\\[2pt]
\mathcal Q\ \text{on vectors and two-forms} & 10 & \tfrac53R & (-35,\,20,\,25)\\
M\ \text{on vectors} & 4 & \tfrac53R & (-11,\,86,\,40)\\
\text{two-form block of}\ \mathcal Q & 6 & 0 & (66,\,-6,\,-15)
\end{array}
\]
as pointwise algebraic identities; the \(a_2\) entries are not used in the sector data of Section~\ref{sec:status-F}. The curvature-linear coefficients agree, \(\tfrac{10}{6}=\tfrac46+1\), while \(a_0\) and \(a_2\) differ, and \(a_2\) of \(\mathcal Q\) differs from the sum for \(M\) and the two-form block by \(-\tfrac1{180}\bigl(90\,R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}+60\,R_{\mu\nu}R^{\mu\nu}\bigr)\), so the heat kernel of \(\mathcal Q\) does not factorise through \(M\) and that block. (iv)~With \(\mathbb D_a-\mathrm iA_a\) and \(\mathsf F\neq0\), the commutator of a first-order operator with a function is a function, so the function component of the ghost is fed by \(\xi\) and \(\lambda\) and feeds nothing back: in this class the order-zero completion leaves the determinant of the ghost operator unchanged. (v)~The same gauge transformations, \(\mathbb D_a\to\mathbb D_a-[\mathbb D_a,\Lambda]\), give the frame perturbation \(h_{ac}=\nabla_a\xi_c+\lambda_{ac}\) as the \(\mathbb D\)-component, lowered with \(\eta\). In the gauge
\[
h_{[ac]}=0,\qquad \nabla^ah_{(ac)}-\tfrac12\nabla_c h^a{}_a=0,
\]
the Faddeev--Popov operator in \((\xi,\lambda)\) is block lower-triangular: the harmonic row is \(\tfrac12\bigl(\nabla^a\nabla_a\xi_c+\mathrm{Ric}_{cb}\,\xi^b\bigr)=\tfrac12(M\xi)_c\), independent of \(\lambda\), and the symmetric-frame row is \(\nabla_{[a}\xi_{c]}+\lambda_{ac}\), so the determinant is \(\det(M/2)\) times a field-independent constant (checked on the Lorentzian backgrounds above and on Schwarzschild). In this gauge the \(\mathcal S\)-valued component is a pointwise local Lorentz ghost, as for the locked block in the paragraph on Faddeev--Popov determinants above, and within the class the supplied operator \(M\) is the Faddeev--Popov operator of the matrix gauge transformations; in the matrix background gauge it is not. Scope: the first-order equivariant class at \(N=\infty\) on a supplied background with Levi-Civita data; \(\mathcal S\)-invariant first-order ghosts only, the non-equivariant, higher-order and bilocal modes of End of the Hilbert space not being treated; the gauge-fixing structure at tree level, with no gauge-fixed fluctuation operator computed in the harmonic gauge. The class is not selected by the matrix integral and is not shown to reproduce Presentation~B, so the supplied ghost of the locked block is not thereby derived, and Assumptions~\ref{ass:frame-lock}, \ref{ass:nondeg} and~\ref{ass:local-lorentz} are not discharged. These statements do not establish the matrix-derived realisation of the ghost operator that Problem~D requires: Problem~D remains OPEN, CRITICAL PATH and PROGRAMME CONDITIONAL.

```

This block is the LF rendering of the payload. The integrator must splice the CRLF bytes of `payload-133-r2.tex` (sha1 above), not this block.

**Diff against r1 (the only changed sentences):**
1. m3: "The following hold exactly and were checked in exact arithmetic on" -> "Statements (i) and (ii) hold exactly and were checked in exact arithmetic on".
2. n1: "\(\mathcal Q\Lambda=\sum_a\eta^{aa}[\mathbb D_a,[\mathbb D_a,\Lambda]]\) has the components" -> "... \(\mathcal Q\Lambda=\sum_a\eta^{aa}[\mathbb D_a,[\mathbb D_a,\Lambda]]\), the class ghost operator up to the sign of \(\hat X_a=\mathrm i\mathbb D_a\), has the components".
3. m4: "the vector block of the preceding paragraph is not an invariant subspace" -> "the bundle counterpart \(\xi^a\mathbb D_a\) of the vector block of the preceding paragraph is not an invariant subspace".
4. m1: "(iii)~\(\mathcal Q\) is not \(M\)." -> "(iii)~\(\mathcal Q\) is not the ghost operator \(M\) specified in Section~\ref{sec:status-F}."
5. m2 (optional clause): "as pointwise algebraic identities. The curvature-linear" -> "as pointwise algebraic identities; the \(a_2\) entries are not used in the sector data of Section~\ref{sec:status-F}. The curvature-linear". The clause is restricted to the a_2 entries on purpose: the F Alternate-scope paragraph (appH L3242) does use the ghost's a_1 = 5R/3, which agrees with the table, so "these values are not used" would have been false.

Right-margin: every long formula is in a display; the new inline pieces (`\hat X_a=\mathrm i\mathbb D_a`, `\xi^a\mathbb D_a`, `a_2`) are short. Cert: no Overfull \hbox above 2pt (below).

**Stale passages elsewhere:**
- The item-132 paragraph (L1744-1753) is not stale; the new paragraph now calls its object "the bundle counterpart ... of the vector block of the preceding paragraph", which matches item 132's base-module reading A.D.
- L3242 (F, Alternate-scope): "the curvature-squared coefficients of the vector ghost ... are not evaluated, so W_C and delta_W are not fixed". After the splice this remains true of F's own truncation, and the new clause states explicitly that the D-section a_2 entries are not used there. Suggested later F-package wording (DRAFT, not part of this payload, F is a disjoint chain): "the curvature-squared coefficients of the vector ghost are recorded as pointwise identities in Section~\ref{sec:status-D} but are not used here, the continuation not being fixed, so \(W_C\) and \(\delta_W\) are not fixed". Orchestrator bookkeeping: F.ghost-a2-curvature partly supplied by the D-section value; L3242 clause queued as a pending F wording update.

## Verification scripts

All scripts are in `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\133-d-ghost-s-component\`, run with Python 3.11.9 and sympy.

| script | checks | run | expected invariant |
|---|---|---|---|
| verify_133A_bundle_ghost.py | A0 relations, T = 0, s_R = -1; A1 S-invariance; A2 exact Q formula (D and S components); A3 teeth (s_R = +1 rejected; M-reading rejected) | `python verify_133A_bundle_ghost.py S2` / `FLRW` / `Kasner` / `generic` / `euclid` | `SUMMARY 133A: 16/16 PASS` (S2, Kasner: two cases each), `8/8` (FLRW, euclid, generic); ratio set `{-1}` |
| verify_133B_heat_kernel.py | B1 Bianchi (curvature into Lambda²), B2 E(-Q) = 0, B3 a_1 table, B4 a_2 fits, B5 teeth, B6 Gauss-Bonnet calibration | `python verify_133B_heat_kernel.py` | `SUMMARY 133B: 24/24 PASS`; `180*a2` Q `[-35, 20, 25]`, M `[-11, 86, 40]`, L2 `[66, -6, -15]`; diff `[-90, -60, 0]`; `kappa={-1}` |
| verify_133C_gilkey_extract.py | Gilkey extraction from the bundle operator: symbol g^{mu nu} 1, tr E_G = 0, a_1(Q) + a_1(phi) = 11R/6 | `python verify_133C_gilkey_extract.py ghost` | S2xR2: `trE=0 R=2` PASS (others in out-133C-ghost.txt) |
| verify_133D_fluct_trace.py | K order zero; tr K = 11R; tooth; al-sector Gilkey | `python verify_133D_fluct_trace.py S2` | `trK=22 R=2` PASS; D4 `trK=0` |
| verify_133E_harmonic_gauge.py | E1 h_ac = Nabla_a xi_c + lam_ac; E2 G2 = M xi/2, lam-independent, G1 identity block; E3 teeth | `python verify_133E_harmonic_gauge.py S2` / `FLRW` / `Kasner` / `Schw` / `generic` | `SUMMARY 133E[S2]: 11/11 PASS` (others in out-133E-*.txt) |
| gen_payload_133.py (r1, superseded; untouched) | PRE pin, ledger-label presence, CRLF/BOM, one status sentence, anchor uniqueness, refs, kept substrings, size; 7 injected controls (all GUARD-FIRED) | `python gen_payload_133.py` | POST sha1 `9f171930e3ef7a8cdbce335fffd83eb493334bf3`, delta 6324 |
| gen_payload_133_r2.py (r2; copy of gen_payload_133.py with only the three file paths changed: src `payload-133-r2-src.tex`, out `payload-133-r2.tex`, splice `appH-spliced-133-r2.tex`) | PRE pin, D ledger label present verbatim, CRLF/BOM/ends CRLF CRLF, one status sentence + forbidden tokens + "OPEN" once, anchor uniqueness, refs resolve, no new label, kept substrings, size; 7 injected controls | `PYTHONDONTWRITEBYTECODE=1 python proposals/133-d-ghost-s-component/gen_payload_133_r2.py` | all 7 lines `GUARD-FIRED` (C2-C8), no `CONTROL-DEAD`; payload `bytes=6602 lines=29 sha1=1794ff56f609ca11de26218f066db9da1e1d75a6`; `POST sha1=a665da404d156f078c1f494c7ef5d0edcedce0d1 ... bytes=897124 delta=6602 payload=6602`; G5 live appH untouched. Output: `out-gen-133-r2.txt` |
| run_cert_133_r2.py (r2; copy of run_cert_133.py with only splice input `appH-spliced-133-r2.tex`, cert `cert-133-r2.txt`, build dir `%TEMP%\build133r2` changed) | out-of-repo pdflatex x2 on ctrl and splice trees; Overfull >2pt, undefined/multiply-defined refs, pages, pdftotext probe; deletes the trees | `PYTHONDONTWRITEBYTECODE=1 python proposals/133-d-ghost-s-component/run_cert_133_r2.py` | `cert-133-r2.txt` (sha1 33fafc08c5e7415e26e1c379d652a7ffcb0cdf76): see below |

Hashes of the r2 copies and the intact r1 originals: gen_payload_133_r2.py `5522f586d16768dcb84c7e64b35deef7034de969`; run_cert_133_r2.py `4c177d35de8587e7dc4ab967d7a8175c2fbdaad6`; gen_payload_133.py `c643e06f7242064fe7cb209eab0b74ac5d0bcac0` (r1, untouched); run_cert_133.py `043dd2c7908f54edc0332fcc813d8a453d70c0d3` (r1, untouched). `diff gen_payload_133.py gen_payload_133_r2.py` shows only the header comment and the three path strings; `diff run_cert_133.py run_cert_133_r2.py` only the header comment and the three path strings.

**Compile certificate on r2 bytes (`cert-133-r2.txt`):**
- trees under `%TEMP%\build133r2` (outside the repo; deleted after the run, confirmed absent); appH bytes ctrl 890522, splice 897124, delta 6602;
- ctrl pass1 rc 0, pass2 rc 0; splice pass1 rc 0, pass2 rc 0;
- ctrl pass2.log: 1 Overfull box, 0 above 2pt, max 1.22pt (the known baseline box), 0 undefined, 0 multiply-defined, 450 pages;
- splice pass2.log: 1 Overfull box, 0 above 2pt, max 1.22pt (same baseline box; the payload adds none), 0 undefined, 0 multiply-defined, 452 pages (delta +2);
- probe "connection laplacian": ctrl 0 hits, splice 1 hit.
- An intermediate r2 cert on a 6595-byte draft (before the m2 clause was narrowed to a_2) is kept as `cert-133-r2.superseded-v1.txt` / `out-cert-run-133-r2.superseded-v1.txt`; it certifies no submitted bytes.

**Reproduction pack (expected invariants, unchanged from r1 for the mathematics):**
- `python verify_133A_bundle_ghost.py S2` -> `SUMMARY 133A: 16/16 PASS`, ratio set `{-1}` (s_R = -1).
- `python verify_133B_heat_kernel.py` -> `24/24 PASS`; `180*a2` Q `[-35, 20, 25]`, M `[-11, 86, 40]`, L2 `[66, -6, -15]`; diff `[-90, -60, 0]`; `kappa={-1}`.
- `python verify_133E_harmonic_gauge.py FLRW` -> `11/11 PASS` (G2 = M xi/2, lam-independent).
- `python verify_133C_gilkey_extract.py ghost` -> `12/12 PASS` (trE = 0 on all three backgrounds).
- `python verify_133D_fluct_trace.py S2` -> `SUMMARY 133D[S2]: 6/6 PASS` (`trK=22 R=2`; D4 `trK=0`; D3 `trE=-4`).
- `python gen_payload_133_r2.py` -> hashes above, 7x `GUARD-FIRED`.

## Decisions Taken

Round-1 decisions stand (class: review-126 relaxation (2), unitary fibres at N = infinity, rejecting finite-N non-unitary S and the coefficient-algebra relaxation; both gauges reported, the positive realisation stated only in the named gauge; Section 6 fluctuation data kept out of the payload; F text untouched under the disjoint-chain rule). Round-2 decisions:

- **m4 adopted.** The gatekeeper's reading is correct: item 132's vector block is the base module A.D with bare frame derivations, and the object shown non-invariant here is the horizontal field xi^a D_a on Z. Naming it "the bundle counterpart" is more accurate at no cost; declining was rejected.
- **m2 clause adopted, narrowed to a_2.** Including it removes the reader-facing tension with L3242 within this paragraph without touching F's text. The gatekeeper's suggested wording ("these values") was narrowed to "the a_2 entries", because L3242 does use the ghost a_1 = 5R/3; the broader wording would have been false. Rejected: leaving it to the F package alone (keeps a reader inconsistency in the printed text until then).
- **n1 adopted** with the verbatim phrase already printed at appH L1742 ("the class ghost operator up to the sign of \(\hat X_a=\mathrm i\mathbb D_a\)"), so the section uses one formulation.
- **n4 handled by a new file** (`out-133D-S2-r2.txt`, 6/6 PASS in one run) rather than overwriting `out-133D-S2.txt`, following the pinned-file supersession practice; the r1 file remains as the audited record of the pre-fix run.
- **New r2 files rather than in-place edits** for the generator and cert runner (`gen_payload_133_r2.py`, `run_cert_133_r2.py`, path changes only), so the r1 artefacts and their hashes stay auditable. The instruction "via run_cert_133.py" is met by an identical-logic copy; running the r1 script itself would have overwritten `cert-133.txt` (the r1 certificate).
- **n2: no action**, as the gatekeeper ruled acceptable.

## Milestone assessment

Routine. None fires. The r2 changes are wording and bookkeeping only. The underlying result is a bounded sub-lemma for the D1 ghost specification resting on three underived premises: the class is not selected, the background is supplied, and there is no bridge to Presentation B. The gatekeeper concurred in r1 (MILESTONE: none).

## Status-label recommendation

Current critical-path set (ch17 completion criterion and the problem-ledger appendix, re-read at r2): A, B, C, D1, E, F, G-derived, N. Affected labels: none. D stays "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." (appH L769-772, verbatim present, generator G0b).

## Author decision needed

None.

## Remaining open step

Ranked derivation-first:

1. **Gauge-fixed fluctuation operator of the class in the harmonic plus symmetric-frame gauge**, then the one-loop sector sum of the class with the now class-derived ghost M (+ pointwise Lorentz). This is positive-aimed. It supplies class-level F inputs (N_0, A_{1,R}, a_2) and transfers to F's Alternate-scope data at L3242, which consumes M with weight -2.
2. **Background-gauge one-loop sector sum of the class** (section 6: D3 now passes on S2xR2 in one run, `out-133D-S2-r2.txt`; the (h, w)-sector extraction and a_2 of the fluctuation operator remain), plus an on-shell (Ricci-flat) gauge-independence test against avenue 1. Positive-aimed consistency datum.
3. **Bridge from the class to Presentation B** (L1636 "not shown to reproduce Presentation B"). This would carry (v) to the supplied ghost of the locked block (L1243-1245). It is gated on D1, which is the most upstream step. The transferable finding is the gauge-algebra realisation and the identity-block Lorentz ghost.
4. **Non-equivariant, higher-order and bilocal ghost modes of End(H)**, with a regulated trace.
5. **Background torsion T != 0** (the torsion modes at L1632).
6. **Bottom (expected to give the same no-go):** finite-N non-unitary S. Not proposed next.


Frontier bookkeeping for the orchestrator (from review-r1, unchanged):
- D.ghost-derived-sR: decided in this class (s_R = -1).
- D.ghost-order0-completion: decided negative in this class (inert).
- m2: F.ghost-a2-curvature partly supplied by the D-section value; L3242 clause queued as a pending F wording update (DRAFT wording in "Proposed changes").

## Special instructions for the gatekeeper

- Mathematics unchanged from r1; re-verify only the five changed sentences (diff list in "Proposed changes") and that each is true:
  - m1 pointer: `sec:status-F` (appH L2008) contains the specification M xi = g^{ab} Nabla_a Nabla_b xi + Ric xi (L3242 item (i)).
  - m2 clause: L3242 uses the ghost a_1 but records the curvature-squared coefficients as not evaluated, so "the a_2 entries are not used in the sector data of Section F" is accurate; check that no other passage of sec:status-F uses a_2 of the vector ghost.
  - m3: (i) and (ii) are exactly the statements covered by the 133A runs on S2xR2 (both signatures), FLRW and Kasner.
  - m4 and n1: wording only.
- Do not let the text or the review assert: that the supplied ghost of the locked block is derived; that D1 or D advances in status; that the class is selected; that a_1 equality implies det Q = det M.
- Byte checks: payload sha1 1794ff56f609ca11de26218f066db9da1e1d75a6 (6602 B); PRE 0e873a20772ebb26557995e7197096466e6d1934; POST a665da404d156f078c1f494c7ef5d0edcedce0d1 (897124 B); cert-133-r2.txt. If another integration has moved the live appH, PRE/POST must be re-pinned before integration.
- The r1 files (`payload-133.tex`, `appH-spliced-133.tex`, `cert-133.txt`) are superseded and must not be integrated.

## Reproduction status (r2)

All output files are in this folder. Changes since r1 submission:

- **133C ghost (Euclidean case):** complete; `out-133C-ghost.txt` 12/12 PASS (S2xR2 trE = 0, R = 2; FLRW trE = 0, R = 336/25; S2xR2-euclid trE = 0, R = 2). Reproduced identically by the gatekeeper in r1.
- **133D S2 (n4):** `out-133D-S2-r2.txt`, one clean run of the current script: `SUMMARY 133D[S2]: 6/6 PASS` (D1; D2 trK = 22 = 11R; D4 tooth trK = 0; D1 control; D3 symbol g^{mu nu} 1; D3 trE = -4 = -2R). `out-133D-S2.txt` (pre-fix traceback) and `out-133D-S2-d3.txt` are kept as the r1 record.
- **133A generic frame:** NOT complete. `out-133A-generic.txt` is still 0 bytes (last modified 12:21); at r2 time no process writing it is alive (the only live python process, pid 42158, started 12:37:57, is the 133E generic run). Not relied on by the payload.
- **133E generic frame:** NOT complete; still running (pid 42158). At r2 time `out-133E-generic.txt` holds 7 PASS lines and 0 FAIL: generic E1; E2 G2 = M xi/2 with non-trivial rationals (e.g. first component -25302737413/98761420800 on both sides); E3 tooth; [xi = 0] E1, E2, lam-independence, identity block; the [lam = 0] case had started. Not relied on by the payload (the payload names S2xR2, FLRW, Kasner and Schwarzschild only).
- All other runs as recorded in r1 and reproduced byte-identically by the gatekeeper (review-r1, pass 2).
