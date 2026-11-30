# Proposal 141-b-nonconstant-f-n1, round 1

## Result

Positive, bounded and conditional. In the Poisson-limit block class
Theta^12 = 1/f(x1,x2), Theta^34 = 1/b(x3,x4), at Gaussian order, with the chart wedge and the state prepared by
the half-plane Euclidean integral:

1. **Radial f = F(r^2), any b (exact class statement, conditional on the usual path-integral assumptions).**
   The constant-Theta hypothesis behind the BW step of the 139 paragraph is removed for every smooth positive
   radial profile. The 139 conclusion (Tr rho_D^n = fixed-state replica; the modular flow is geometric) holds
   with neither Poincare invariance (BW) nor conformal invariance (Hislop-Longo). The route is the cut path
   integral in angular quantisation (Kabat-Strassler), which uses only the rotation invariance of the Euclidean
   action. That invariance is proved here for all three bosonic sectors, including the {Theta^12, .} coupling.
   In the Lorentzian section the boost is an exact Killing field of G and preserves rho. The modular Hamiltonian
   is therefore exactly 2*pi times the boost Noether charge, a local functional of F and b. This is not a
   perturbative modular Hamiltonian: it is exact in F.
2. **Area term for the whole class.** A_G(Sigma) = int_Sigma b^2 is independent of f. With one proper-time limit
   per operator, S_D|_{LUV^2} = N_tot LUV^2 A_G(Sigma)/(48 pi) and c_A = N_tot/6 for every F and b. A variation of
   the normal block f leaves the LUV^2 part of S_D unchanged identically. A variation of b changes it by exactly
   the G-area variation.
3. **Non-radial f at first order (exact reduction lemma).** For f = F + eps*h with F radial and h(x1,x2) even in
   x2, d_eps S_n[h] = d_eps S_n[h_0] for every integer n (and S_D with the manuscript's continuation), where h_0
   is the rotation average of h. A non-radial profile therefore enters the first-order entropy only through its
   radial average, where the modular flow is geometric (item 1). The first-order non-geometric modular-Hamiltonian
   correction never enters. The lattice check converges approximately as a^2 across a parameter sweep, with
   teeth and an exact-symmetry control.

What is **not** established: fixed-volume stationarity; Assumption ass:EE; any LUV^0 or log data; second order in
eps; the two delta rho = 0 tensor modes (inside the block class these are only constant rescalings, so the G_T vs
G_A comparison is not extended); the exact (Moyal) level; Dirac fields; any wedge not defined through the chart.
Problem B stays OPEN and PROGRAMME CONDITIONAL.

## Target and status

- Problem B, `sec:status-B` (appH L155-191, working tree): "Status: OPEN. Priority: CRITICAL PATH. Completion:
  PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor
  block is not derived."
- Missing step (appH L181-190): derive delta S_D = 0 for the allowed fixed-volume variations from the
  microscopic dynamics, establish the area contribution and its relation to the emergent metric without
  presupposing it.
- ch17 dependency order (ch17 L650-668): B is item 5, after D1, C, F and N. **Gating (re-derived, F3/F7):** ch17
  L670-673 reads "A derivation of B or F that still invokes Assumption ass:dictionary is DERIVED only after
  Problem A is." The "What finished would mean" B item requires that ass:EE be no longer an assumption, that
  the fixed-volume variations include the non-conformal tensor block, and that the derivation not invoke
  ass:dictionary. This package works in the Poisson limit of Presentation A, which uses ass:dictionary. Its
  results are therefore PROGRAMME-CONDITIONAL, and their DERIVED classification is gated on Problem A. No
  discrepancy between the ledger and ch17 was found. F7's anchor drift is confirmed: the gating sentence is at
  ch17 L670-673, not L664-665.
- Frontier edge `B.nonconstant-f-n1` (rank 10, untried): relax the constant-Theta hypothesis of the 139 BW step.
- Classification: PROGRAMME-CONDITIONAL (Poisson limit, ass:dictionary, ass:emergent-op for the G-to-emergent
  identification, usual path-integral assumptions).

## Source reading

Digest + targeted reads. The digest is CURRENT, with dirty-chapters: yes; the working-tree files were read
directly, per the dispatch. Read in full: CLAUDE.md; the appH Problem B ledger label, missing step, "Which first
law", the replica insertion identity (L158-237); the replica cone coefficient, normalisation and gauge-parameter
paragraphs (L256-300); the smooth first-order cone (L316); the Schwinger-Dyson paragraph with consequence (ii)
(L514-525); the 136, 137 and 139 paragraphs (L548-615); the nearest-published paragraph (L617); ch17 L650-740;
the ass:dictionary definition (ch03 L344-360) and the ass:emergent-op definition (ch08 L284-300);
review-139-r2 (open avenues); adversary-P-20261129-1258 chain 3 (F1-F7) in full; the frontier entries for the
B edges; and the SME scout 20261128-1946, Problem B sections. In that scout, route L142 is the BW-type step for
matrix integrals and is reported unpublished. No full scan was done; none is required, because no definition,
assumption, scope or status passage is changed. No unreadable files.

## Research and reasoning

### Setting (F2 level and class)

- **Level:** the Poisson limit of Presentation A. The commutators become Poisson brackets of the chart functions
  x^a, as in the L256-300 paragraphs. This is not the exact Weyl level: for non-constant f the commutators are
  not central, and the 139 Weyl intertwining is unavailable (adversary F2, horn 1, accepted).
- **Class:** Theta^12 = 1/f, Theta^34 = 1/b. Script S1 verifies symbolically that a(x) d1^d2 + b(x) d3^d4 is
  Poisson iff a = a(x1,x2) and b = b(x3,x4), and the teeth (a depending on x3) fail Jacobi. This reproduces the
  adversary's P2. The class strictly contains the manuscript's b = 1 block class.
- **Operator (S2):** rho Box = -b d_i(f^{-1} d_i) - f d_beta(b^{-1} d_beta), symmetric on L^2(rho d^4x), with
  rho = fb. The quadratic form is b/f |grad_perp phi|^2 + f/b |grad_par phi|^2 up to a divergence; the opposite
  sign is not a divergence (teeth). The principal symbol is f^{-2}k_perp^2 + b^{-2}k_par^2, so
  G = f^2 delta_perp + b^2 delta_par and sqrt G = rho^2. This is consistent with appH L286 at b = 1
  (G_perp = f^2 delta, rho = f).
- **Area:** Sigma = {x1 = x2 = 0}, with induced G-metric b^2 delta, so A_G(Sigma) = int b^2 is f-independent
  (S4c).

### Lemma 1 (radial profiles: fixed-state replica and geometric modular flow without BW or HL)

- **Rotation invariance.** For f = F(r^2), L_theta = x1 d2 - x2 d1 commutes with Box_f and with the coupling
  {Theta^12, .} (S3, exact). The teeth case f = 1 + x1 does not commute. {Theta^34, .} involves only (x3,x4).
  The connection operator acts on the internal index of a^mu by a constant mixing matrix, and the ghosts carry
  Box. So all three bosonic sectors are invariant under the argument rotation. They are also invariant under
  argument rotation plus index rotation; at integer n the two coincide on vector indices, as in 139.
- **Density matrix.** The state is prepared by the half-plane Euclidean integral, and F is even in x2. The
  matrix element <phi'|rho_D|phi''> is the full-plane Gaussian integral with a cut along {x2 = 0, x1 > 0}
  (Kabat-Strassler, Eq. (1) and the following, read in the PDF). In angular quantisation, with the angle as
  Euclidean time, the integral is <phi'|exp(-2 pi K)|phi''>, where K generates the rotation. That step uses only
  the invariance of the Euclidean action under the rotation. Kabat-Strassler state their hypotheses as locality,
  Poincare invariance in the x-t plane and the vacuum state. The Poincare invariance is used there only for the
  translation-invariant vacuum and the rotation. Here the rotation is an exact symmetry, and the state is by
  definition the one prepared by the half-plane integral, so the replacement is stated explicitly in the payload
  ("in place of the Poincare invariance and the vacuum assumed there").
- **Replica.** It follows that Tr rho_D^n = Z_n/Z_1^n on the n-sheeted cover with F and b pulled back: the
  fixed-state replica, the premise that every c_A statement of the replica-cone paragraph consumes.
- **Lorentzian section (S4).** With x2 = it, r^2 becomes x1^2 - t^2 and
  G = F(x1^2 - t^2)^2 (-dt^2 + dx1^2) + b^2 delta. The boost xi = x1 d_t + t d_1 is Killing for G, and
  L_xi rho = 0, both exact. The teeth case f = 1 + x1 is not Killing. K is the boost Noether charge on the wedge,
  local in F and b. At t = 0, with b = 1 and conjugate momentum pi = F^{-1} phi_t, the scalar sector gives
  K = int_{x1>0} x1 [F pi^2/2 + F^{-1}(d_1 phi)^2/2 + F |grad_par phi|^2/2]. This formula is standard Noether
  bookkeeping and is not printed in the payload.
- **Rigorous analogue.** This is the setting of Sewell 1982 (Killing-horizon KMS from a Euclidean section; record
  and abstract verified). That theorem's axioms are not checked for this operator. The payload says so ("whose
  hypotheses are not verified here").
- **Area coefficient.** F(0) > 0 and F is smooth, so rho = Fb is regular on the cover, and the endomorphisms and
  the coupling are bounded there. The flat-cone s^{-1} term of the replica-cone paragraph (L258-262) applies
  sector by sector, with the G-area of Sigma: S_D|_{LUV^2} = (A_G/48 pi) sum_s w_s tr I_s LUV^2 =
  N_tot LUV^2 A_G/(48 pi). Here N_tot = N_s + 4 - 2 = N_s + 2 at n_D = 0, which gives c_A = N_tot/6, the L262
  table value.

### Lemma 2 (first-order angular reduction)

- **Statement.** Take f = F + eps*h, with F radial and h even in x2. R_alpha (the rotation of the plane) lifts to
  the rotation R~_alpha of the n-sheeted cone, and pi∘R~_alpha = R_alpha∘pi, so pi^*(h∘R_alpha) =
  (pi^*h)∘R~_alpha. The Gaussian measure on the cover with F pulled back, and a rotation-invariant cutoff, is
  R~_alpha-invariant.
- **Proof.** <I_n>_n = <d_eps S_{E,n}>_n is a linear functional L_n of h (including terms in grad h). Therefore
  L_n(h∘R_alpha) = L_n(h) for all alpha. By linearity and continuity, L_n(h) = L_n((1/2pi) int dalpha
  h∘R_alpha) = L_n(h_0). The replica insertion identity (appH L214-237), d_eps ln Z_n = -<I_n>_n, then gives
  d_eps S_n[h] = d_eps S_n[h_0] for every integer n >= 1. The S_D statement assumes the manuscript's
  continuation.
- **Formal cross-check through the first law.** Formally, d_eps S_D = Tr(d_eps rho_D K_0). Here K_0 is
  rotation-invariant, so only the m = 0 component of the induced state change contributes, which agrees with the
  replica route. The replica route is the regulated one; see F4.
- **Lattice check (lattice_angular_r1.py, lattice_d12_r1.py).** Setup:
  - one transverse momentum k (b = 1);
  - action (1/2) sum_links f^{-1}(d phi)^2 + (1/2) sum_sites a^2 f k^2 phi^2 with Dirichlet box L = 10/k;
  - branch point at a link midpoint of the slice row;
  - state Psi = exp(-phi W phi/2) from the lower half-plane, with region A = x1 > 0 on the slice;
  - symplectic eigenvalues give S_1, S_2, S_3, and the derivatives are central finite differences in eps.

  Results:
  - **PC1.** (2W)^{-1} equals (A^{-1})_00 to 6e-16, so the state construction is right.
  - **PC2.** For an m = 1 harmonic (odd under the rotation by pi about the link midpoint, an exact lattice
    symmetry, together with purity), dS is at most 5e-12, against a radial response of about 0.2.
  - **T1.** (bump - ring)/|ring|, comparing an off-centre bump at d = 0.8 with its exact rotation average
    (Bessel I0 ring), goes 9.1e-2, 2.7e-2, 1.28e-2, 7.3e-3 at a k = 0.25, 0.125, 0.083, 0.0625 (n = 1;
    n = 2, 3 are similar, max 8.5e-3).
  - **T2.** m2/|m0| goes 3.8e-2, 1.19e-2, 5.6e-3, 3.2e-3 (max 3.46e-3 at the finest lattice).

  Both scale approximately as a^2: the ratios per refinement step are 3.3, 2.1 and 1.75, against 4, 2.25 and
  1.78 for a^2.
  - **Teeth.** A ring at radius 1.3d differs from the d-ring by 0.81-0.85 relative at every resolution, so the
    comparison is not vacuous. The m = 0 response is nonzero (0.13-0.20).
  - **Sweep (off-default).** The sweep covers k = 0.5 and 2.0; d = 0.4 with w = 0.4; d = 1.2; and a non-constant
    radial background F = 1 + A exp(-r^2/w0^2) with A = 0.5 and A = -0.4. Every case converges with a
    halving ratio of 3.2-3.7. For d = 1.2 the ring response is about 2e-4 and changes sign between n = 1 and
    n = 2, so relative T1 is ill-conditioned there. Normalised by |m0| it goes 1.77e-3, 4.48e-4, 2.0e-4 at
    N = 60, 120, 180 (ratios 3.96 and 2.24, against a^2 values of 4 and 2.25). This is recorded rather than
    hidden.

### What the output adds and how it differs (F1, F5)

See "Adversary tests" below.

### Literature

- **Kabat-Strassler**, PLB 329 (1994) 46, hep-th/9401125: the PDF was read (pp. 1-5). The cut path integral and
  angular quantisation are at p. 3. The stated hypotheses (local theory, Poincare invariance in the x-t plane,
  vacuum) are at p. 4. citecheck: VERIFIED.
- **Sewell**, Ann. Phys. 141 (1982) 201: the INSPIRE record and abstract were read ("rigorous, model-independent
  proof of a generalised Hawking-Unruh effect", KMS for fields restricted to regions bounded by horizons).
  citecheck: VERIFIED. The full text was not read. That its axioms hold for this operator is **not independently
  verified**, and the payload says so.
- **Already in the bib:** BisognanoWichmann1976, HislopLongo1982, Solodukhin2011, CasiniHuerta2009.
- **Not used:** FLPW arXiv:1605.08072 (template for a first-order shape-deformation δK, per the adversary; not
  needed, because δK drops out) and Casini-Galante-Myers 1601.00528 (holographic; not this class).

## Adversary tests

**F1 (order of δK; difference from L292/L525 and the first law).**
- **Order.** The perturbed modular Hamiltonian enters δS_D only at second order. Tr(rho δK) = 0 for normalised
  states, and the payload states it: "Tr(rho_D δ ln rho_D) = 0". The package computes no first-order δK.
- **Output 1: the reference modular Hamiltonian itself, exactly, for every radial F.** It is a geometric boost
  charge, which identifies the replica that the c_A statements consume. The ledger's first-law identity takes
  H_D^(0) as given; it does not say what H_D^(0) is for non-constant Theta.
- **Output 2: a reduction lemma.** For arbitrary f(x1,x2) at first order, δS_D depends only on h_0.
- **Difference from L525 (Schwinger-Dyson (ii)).** That is a finite-N Gaussian conical-contact family with an
  arbitrary contact matrix P and the conclusion "linear condition". Here the n-dependence is not postulated as
  (1/n - n)P: it is derived as the cone of the pulled-back background, and the LUV^2 part of the linear
  functional is computed explicitly. It is zero along f and the G-area variation along b.
- **Second order.** No second-order (relative-entropy) statement is made.

**F2 (level, class, where the wedge algebra is defined).**
- Level: the Poisson limit, not exact Weyl.
- Class: block, f(x1,x2) and b(x3,x4) (S1). The rotation-symmetric case f = F(r^2) is treated exactly; the
  non-symmetric case is treated at first order only, via Lemma 2.
- Wedge algebra: generated by the Poisson-limit fields smeared in the chart half-space x1 > 0 of the slice
  x2 = 0. The state requires f even in x2.
- The adversary's horn-2 remark ("for f = f(r) ... needs no BW or Hislop-Longo") is exactly Lemma 1, here proved
  with the coupling included. For non-symmetric f the adversary's conjecture (no geometric flow) is consistent
  with S4's teeth (no boost Killing field for f = 1 + x1). Lemma 2 shows that this does not matter at first
  order.

**F3 (wedge definition; gating on A).**
- The wedge is the chart wedge, the Poisson-limit counterpart of the 139 Weyl-symbol wedge. The 139 Weyl
  definition is **not** reused at the exact level, because it is unavailable there.
- The package is not a spectral-projector or relational wedge: it does not touch B.relational-wedge or G missing
  step (i), and the payload says so explicitly.
- The chart presupposes the Poisson limit, i.e. ass:dictionary; identifying the chart wedge and G with emergent
  objects uses ass:emergent-op (payload, final paragraph).
- ch17 L670-673 gating: the DERIVED classification of anything here is gated on Problem A. This package does not
  attack A. The derivation-first rule's "attack the upstream gating problem first" was weighed in Decisions
  Taken.

**F4 (does δf vary state, algebra or scaffold?).**
- **Chart reading.** δf and δb change the operator, hence the dynamics and the state, on the fixed CCR algebra of
  half-space Cauchy data on the fixed chart wedge. Theta is scaffold-side data in Presentation A, so δf is also
  a scaffold variation.
- **Emergent reading (via ass:emergent-op).** δf changes G_perp, the normal geometry of Sigma, and δb changes
  G_par, hence A_G(Sigma), which is a variation of the diamond (the "algebra" sense of appH L196-203).
- **The fixed-algebra first law is not used.** The principal symbol changes with f and b, and vacua of operators
  with different principal symbols are not expected to be locally quasi-equivalent. This is classified as
  conjecture/background and not put in the payload. So a finite fixed-algebra δS = δ<K_0> with an f-independent
  regulator is not the tool. The replica with one proper-time limit per operator (the manuscript's prescription,
  L257) is the regulated statement used.
- **Consequence.** The area term appears as a b-variation of A_G, consistent with L196-203 ("variation of the
  algebra"), while δf is a null direction of the LUV^2 term. If a scaffold-coordinate cutoff were used instead,
  the normal-direction proper cutoff would be F(0)a, and δf would enter at LUV^2 through F|_Sigma. That is the
  scaffold-to-emergent map issue of the missing step, and is not in the payload.

**F5 (map onto the L286/L316 families; what is added).**
- **L286 (f = |z|^{n-1}).** That is an n-dependent, singular profile that carries the cone in Theta, with rho
  singular and Q = 1/4 contacts, giving c_A^sm.
- **L316 (smooth first-order cone).** omega = omega-bar + eps dA, with ln rho carrying a flux through Sigma.
- **Here.** F is n-independent, smooth and positive at Sigma; rho is regular; the cone is in the replica.
  Membership: L286's profile is excluded (F(0) > 0 is required), and L316's flux family is excluded (no flux).
- **Additions beyond c_A, c_A^sm and the flux statement:**
  1. the replica identification, which L262 asserts and 139 derived only for constant Theta, now holds for all
     radial F and any b;
  2. the exact geometric modular Hamiltonian for that class;
  3. A_G(Sigma) is f-independent, so the normal block is a null direction of the LUV^2 entropy, and the full
     class area term is N_tot LUV^2 δA_G/(48 pi);
  4. Lemma 2, the first-order reduction of non-radial f.
- c_A = N_tot/6 is not re-derived; it is reused, with its premise now established in a wider class.

**F6 (HL or BW?).**
- Neither. The modular input is the angular-quantisation cut integral (rotation invariance and the half-plane
  state) for radial F and any b, in the Poisson-limit Gaussian state prepared by the Euclidean integral. Sewell's
  theorem is cited as the rigorous analogue, with hypotheses not verified. BW is recovered only as the special
  case F constant.
- Hislop-Longo is not used: the class is not conformal (G = F^2 delta_perp + b^2 delta_par), so the ch17
  "conformal-only leaves B open" bound is not triggered. The varied block (δG ∝ diag(δf, δf, δb, δb)) is
  non-conformal.
- The class's non-constant variations all have δrho ≠ 0, which the payload states.

**F7 (anchor drift).** Confirmed: the gating sentence is at ch17 L670-673. It is recorded in "Target and status";
no manuscript text is affected.

## Claim classification

| Claim | Class |
|---|---|
| Block bivector is Poisson iff f(x1,x2), b(x3,x4) (S1) | established identity |
| rho Box form, G = f^2 δ_perp + b^2 δ_par, sqrt G = rho^2, A_G(Sigma) = int b^2 (S2, S4c) | established identity (Poisson limit) |
| Rotation invariance of the scalar/connection/ghost operators for radial F (S3) | established identity |
| Boost Killing for G, preserves rho, in the Lorentzian section (S4) | established identity |
| rho_D ∝ e^{-2 pi K}, Tr rho_D^n = fixed-state replica for radial F | conditional (usual path-integral assumptions; Poisson limit; ass:dictionary; chart wedge; state prepared by the half-plane integral) |
| Modular flow = boost flow; Sewell setting | conditional; Sewell's hypotheses not independently verified |
| S_D at LUV^2 = N_tot LUV^2 A_G/(48 pi), c_A = N_tot/6, δf-null | conditional (as above, plus the flat-cone term of L258 and one proper-time limit per operator) |
| Lemma 2 (first-order angular reduction) | conditional derivation (replica insertion identity assumptions; rotation-invariant cutoff; continuation in n for S_D) |
| Lattice convergence ~a^2 | numerical check (not proof) |
| Non-quasi-equivalence of vacua with different principal symbols (F4) | conjecture/background; proposal only, not in the payload |
| Scaffold-cutoff alternative brings F(0) into LUV^2 (F4) | conditional heuristic; proposal only |
| Stationarity, ass:EE, G_T = G_A | unresolved (not claimed) |

## Proposed changes

**File `chapters/appH-microscopic-proofs.tex`.** Insert one paragraph (no deletion), immediately before the unique
line that begins

`\paragraph{Nearest published statements and the reduced-action charge mechanism`

(PRE L617, count = 1, preceded by a CRLF blank line; asserted by the kit). This places it directly after the 139
paragraph that ends "...or derive Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL."
Nothing existing is replaced or edited. The payload's full text is `insert-r1.tex` (CRLF; it is identical, up to
EOL, to `payload_src_r1.tex`):

```latex
\paragraph{Modular flow of the block class with nonconstant \(\Theta^{12}\) at \(n=1\) (conditional; not closure).}
[... full text in proposals/141-b-nonconstant-f-n1/insert-r1.tex, sha1 79623fca7c30543b2a1943331f2cfaf2ed41ce0b, 7050 bytes ...]
They do not establish fixed-volume stationarity of the tensor block or derive Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.
```

(The full payload is in `insert-r1.tex`. The gatekeeper should review that file byte-exactly; it is not
duplicated here, to avoid drift between two copies.)

- **Labels referenced (verified by label_index):** ass:dictionary (ch03 L346), ass:emergent-op (ch08 L288),
  ass:EE (ch06 L71). No new labels.
- **Cites:** KabatStrassler1994 and Sewell1982, both new.

**File `bib/namcg.bib`.** Append the two entries of `bib-insert-r1.bib` (KabatStrassler1994, Sewell1982) as
old + CRLF + entry, each guarded. Neither key is present in PRE.

**Stale passages elsewhere.**
- The 139 paragraph's scope sentence "These statements do not treat backgrounds with nonconstant Theta at n=1"
  stays true of that paragraph and is left as is. The new paragraph treats the case under its own scope.
- The frontier note and the review-139 avenue 1 are process records, not manuscript text.

**Note on files in the folder.** `bib-insert-crlf-r1.bib` (sha1 aa03d520..., 655 B) is a stale artifact of a
failed first generator run. It must NOT be used. The deletion attempt was refused by the permission system.

## Verification scripts

All are run from the repo root (`C:\Users\redgi\Projects\namcg-lab@gpu`), Python 3 with sympy/numpy/scipy.

| Script (sha1) | Checks | Expected invariant output |
|---|---|---|
| `python proposals/141-b-nonconstant-f-n1/sym_block_r1.py` (075e1707...) | S1-S4c, with teeth | 14 PASS lines, `ALL SYMBOLIC CHECKS PASS` (saved: `sym_block_r1.out`) |
| `python proposals/141-b-nonconstant-f-n1/lattice_angular_r1.py` (b6ec3ff8...) | PC1, PC2, T1, T2, teeth at N = 40, 80, 120, 160 | `PC1 max\|...\| = ~1e-16`; m1 column at most ~5e-12; T1 at N=160: 7.3e-3 / 8.38e-3 / 8.48e-3 (n=1,2,3); T2 at N=160: 3.23e-3 / 3.44e-3 / 3.46e-3; teeth 0.81-0.85 (saved: `lattice_angular_r1.out`) |
| `python proposals/141-b-nonconstant-f-n1/lattice_angular_r1.py sweep` | six off-default parameter sets, N = 60 vs 120 | every T2 halving ratio in [3.18, 3.57]; T1 ratios in [3.21, 3.66] except d = 1.2 (ill-conditioned ring, see next row) (saved: `lattice_sweep_r1.out`) |
| `python proposals/141-b-nonconstant-f-n1/lattice_d12_r1.py` (89952a1f...) | d = 1.2, normalised by \|m0\| | 1.773e-3, 4.479e-4, 1.996e-4 (n=1) at N = 60, 120, 180 (saved: `lattice_d12_r1.out`) |
| `python proposals/141-b-nonconstant-f-n1/make_payload_r1.py eb0d2f84326dfc5fa09447cdc19d0588d60ee88a d9b11fc122ffc1ff4c702b828e07f9567934f675` (8691d64c...) | PRE pin, kit guards, extra hard-number guard with control, bib guards, splice | see the next block (saved: `make_payload_r1.out`) |

Kit lines (make_payload_r1.out):

```
PRE appH sha1=eb0d2f84326dfc5fa09447cdc19d0588d60ee88a bytes=932248
PRE bib  sha1=d9b11fc122ffc1ff4c702b828e07f9567934f675 bytes=40285
payload guards: CLEAN
CTRL-FIRED x19 (bom, bare-lf, bare-cr, control-byte, double-blank, trailing-ws, label, display-balance,
  inline-balance, brace-balance, long-inline, non-ascii, start, closer, closer-count, closure-claim,
  process-language, cite, new-label) + CTRL-FIRED hard-number (proposal-own guard)
bib guards: CLEAN (x2), BCTRL-FIRED x12
INS  sha1=79623fca7c30543b2a1943331f2cfaf2ed41ce0b bytes=7050
POST appH sha1=f7c0565ac086a368c134d070ef8cef1e2b7e421d bytes=939298 (PRE+INS=939298) anchor line PRE L617 -> POST L646
POST bib  sha1=b46df27cd4d8eaa5da7b9d6d3f5f969746e58571 bytes=40942
SLICE-CHECK OK
```

CERT (cert_r1.out), from `python scripts/payload_kit.py cert <scratch outside repo>
chapters/appH-microscopic-proofs.tex=proposals/141-b-nonconstant-f-n1/appH-spliced-r1.tex
bib/namcg.bib=proposals/141-b-nonconstant-f-n1/namcg-spliced-r1.bib --probe "Modular flow of the block class with
nonconstant" --probe "Killing-horizon theorem"`:

```
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
probe 'Modular flow of the block class with nonconstant': 1 ; probe 'Killing-horizon theorem': 1
control (trailing space injected): git diff --check rc=2 -> FIRED
CERT PASS
```

citecheck: `KabatStrassler1994 VERIFIED doi ok; arxiv ok`; `Sewell1982 VERIFIED doi ok`.

**PRE drift.** The working tree carries the uncommitted 139/140 integrations. If anything lands first, re-pin by
running the generator without arguments and compare INS: INS must stay 79623fca....

## Decisions Taken

1. **Level: the Poisson limit, not exact Weyl.** The exact level has no central commutators, so there is no Weyl
   intertwining, and any wedge there needs a spectral/relational definition, which is avenue B.relational-wedge's
   object. Choosing the Poisson limit gives positive derivation-grade data now, without duplicating avenue 2 or
   G(i). Rejected: an exact-level attempt (it would collide with chain scope F3(b)).
2. **Modular input: angular quantisation plus rotation invariance, not BW or HL.** BW needs Poincaré invariance,
   which the class lacks. HL needs conformal invariance, which the class lacks and which ch17 bounds. The cut
   integral needs only what the class has. Rejected: a perturbative FLPW-type δK. It drops out at first order
   (F1) and would only feed a second-order relative-entropy statement, which is not the missing step.
3. **The radial class exactly, the non-radial class at first order via the reduction lemma.** This converts the
   edge's "perturbative modular Hamiltonian" goal into an exact statement plus a reduction, which is stronger and
   cheaper than computing δK.
4. **Extend the class with b(x3,x4).** It is the area-changing direction. S1 shows it is still Poisson, and
   without it the class contains no δA_G ≠ 0 variation at all.
5. **Gating on A.** The derivation-first rule says to attack an upstream gating problem first. The A edges were
   recorded as blocked or skipped by author direction (frontier notes post-61 to post-66). The dispatched edge
   is B. This package states the gating explicitly and makes no DERIVED claim.
6. **Lattice numerics as a check of Lemma 2, not of Lemma 1.** A lattice check of Lemma 1 would be tautological:
   angular quantisation is an identity of the cut integral.

## Milestone assessment

Routine. This is positive sub-lemma data for the B missing step (the replica identification and the geometric
modular Hamiltonian, extended from constant Theta to the radial block class, plus the first-order reduction).
It is not a critical-path step derived from the matrix theory: it is Poisson-limit, uses ass:dictionary, and
stationarity is not addressed. No milestone trigger.

## Status-label recommendation

Current critical-path set (ch17 "What finished would mean" plus the ledger): A, B, C, D1, E, F, G-derived, N. The
affected label is Problem B (OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL), and it stays **unchanged**. No other
labels are affected.

## Author decision needed

None.

## Remaining open step

To close the original B target one would still need: fixed-volume stationarity δS_D = 0 derived from the
dynamics, for non-conformal tensor-block variations including the δrho = 0 modes; the area term related to the
emergent metric without ass:dictionary or ass:emergent-op; and ass:EE removed.

**Forked avenues, ranked derivation-first:**

1. **Rotation-symmetric non-block Poisson structures with δrho = 0 (positive-aimed).** Lemma 1 needs only
   rotation invariance about Sigma and the half-plane state, not block form. A rotation-invariant Theta class
   that contains the two δrho = 0 tensor modes would carry the geometric modular flow and the fixed-state replica
   onto exactly the modes the G_T vs G_A comparison (L288-293) uses. This is the most direct transfer of this
   package's result to the B gap c_A - c_T.
2. **The LUV^0/log term of S_D in the radial class (positive-aimed).** Using Solodukhin's s^0 surface term on
   the pulled-back cone, with F known explicitly, compute how the normal block f enters δS_D: it enters through
   the jet of F at Sigma. This is the first order at which δf is not null.
3. **Dirac fields in the radial class.** σ3{Theta^12, .} is rotation-invariant. Combine Lemma 1 with the
   antiperiodic-gluing conditions of the fermion paragraph.
4. **Exact-level radial profiles (weighted shift with ad_N covariance).** This needs a spectral or relational
   wedge, so it merges with B.relational-wedge. It is serialised behind that edge.
5. **Bottom of the list (expected same-class content).** Second order in eps for non-radial h, where δK enters
   as a relative-entropy term. A scaffold-coordinate-cutoff variant would only re-express the
   scaffold-to-emergent map issue already recorded at L181-190.

**Upstream transfer.** Lemma 1's mechanism (rotation invariance replacing Poincaré invariance) does not depend on
ass:dictionary, but the chart wedge does. If Problem A supplies a dictionary-free cut, Lemma 1 and Lemma 2
transfer verbatim, provided that cut is rotation-covariant.

## Special instructions for the gatekeeper

- **Overclaiming to block.** The text must not assert stationarity, ass:EE, G_T = G_A, or anything beyond LUV^2.
  The vanishing of the LUV^2 δS_D along f is an identity of the class: f does not move Sigma in G. The payload
  says this explicitly; confirm the sentence survives.
- **Re-check the Kabat-Strassler reading** (pp. 3-4 of hep-th/9401125): their proof's step is the cut integral
  plus angular quantisation; their hypotheses are local, Poincaré in x-t, vacuum. Our replacement is explicit in
  the payload. Decide whether this citation phrasing is acceptable.
- **Re-check Lemma 2 at off-default values.** Run the sweep. Try a bump at another angle (e.g. (d cos 0.3,
  d sin 0.3)): that profile is not even in x2 and must be excluded, because the state then fails to be a density
  matrix. The script's profiles are all even in x2.
- **Verify the factor in S_D|_{LUV^2}.** N_tot LUV^2 A_G/(48 pi) against L262 (S = A_G/(48 pi) sum w tr I LUV^2;
  N_tot = N_s + 2).
- **Lemma 1's sector claim for the connection operator.** S3 checks the coupling {Theta^12, .} on scalar
  functions. The internal-index mixing is a constant matrix, which is argued rather than symbolically checked.
- **The stale `bib-insert-crlf-r1.bib`** must not be integrated. The bib payload is `bib-insert-r1.bib` (via the
  generator), with POST b46df27c....
