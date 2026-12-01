# Proposal 148-b-h8-relational-edge-sector, round 1

## Result

Edge `B.nonblock-h8-relational-edge-sector` (SME route B1), with `B.nonblock-h2-nonconstant-bg` settled at order Lambda^2 on the way. The result has three parts.

1. **(H2) at order Lambda^2 is closed by locality (answers adversary B-1).** Take a Laplace-type sector on the n-sheeted cover with every background field pulled back, rho regular, and the connection and endomorphism smooth and bounded. Its relative heat trace is sum_k s^{k-1} times integrals over Sigma of local invariants of dimension 2k. The connection and the endomorphism enter only through invariants of dimension at least 2. So they first enter at k=1, which is the **logarithmic** order, and they enter as a **Sigma-supported** integral, not a bulk one.
   - For constant E the term is -(1/12)(1/n-n) tr E A_G/(4 pi). rho^2 X enters through tr E_v, because tr(B B) = -X.
   - This is exact on the orbifold cones N = 2..7 (`locality_cone_r1.py`, 36 checks PASS):
     - a smooth potential enters at relative order s, with exactly that coefficient;
     - an so(2) doublet in a uniform fibre field enters at relative order s^2;
     - a potential concentrated at the tip shifts the Lambda^2 order (control).
   - Hence, for **every** regular background (constant or not, block or not), the Lambda^2 area coefficient of the fixed-state replica is the flat-cone value. The "nonconstant backgrounds" listed by the 146 paragraph as an ingredient bear on the log and finite orders only. This reconciles the 141 and 146 passages. No integrated sentence is false, so no correction is filed. The new paragraph states the order.
   - (b), as a source of Lambda^2 data, is therefore a widened no-go, so I did not take it as the edge. That is recorded here, not pursued further.
2. **Gauss-law edge sector of the symplectic gauge sector, derived count and conditional value.**
   - At Gaussian order, for every Poisson bivector, the linearised matrix gauge transformation is delta a^mu = {x^mu, lambda} (one function). On A_nu = a^mu omega_{mu nu} it acts as delta A = -d lambda.
   - The Liouville identity d_nu(rho Theta^{mu nu}) = 0 gives an exact Gauss identity. Its boundary term on a slice through Sigma depends on lambda|_Sigma only. So there is **one edge charge density, for every N_s and n_D**: scalars and Dirac fields, with vanishing background, enter the Gauss constraint only at quadratic order.
   - About constant Theta-bar, the Gaussian connection action is **exactly** the Maxwell action of the flat metric G in A, and the cross term is a total derivative (`gauss_edge_r1.py`, exact, both signatures).
   - With x^3, x^4 periodic, this places the constant member inside the Donnelly-Wall class (flat base x torus). Under the **electric centre** and DW's normalisation (equality with the Kabat-type contact of the Hodge operator at the same cutoff), the edge sector contributes **Delta c = -1**.
   - The Gaussian edge integral is proportional to n^{N_Sigma/2}, so it is **analytic** at n=1. A rescaling of its weight shifts S by a multiple of N_Sigma, which is a Lambda^2-order term (`edge_bookkeeping_r1.py`, E1/E2). The normalisation is therefore an input, as is the centre.
   - DW's path-integral derivation smooths the cone of the metric at regular rho. With Theta as the only field, that smoothing is excluded at first order about constant Theta-bar (integrated paragraph on replica prescriptions). So the matrix path integral does not deliver the edge sector by that route.
3. **Consequences (positive data and located gap).**
   - The edge value -1 is the same term as the vector holonomy contact -alpha_v sigma on n<1 and the Kabat value, so they are not added. The edge reading is analytic and gives -1 on both branches. The holonomy reading gives +1 on n>1 (E3).
   - With the edge: c_A = N_tot/6 + n_D - 1, and
     - c_A - c_T = 3 - n_D;
     - c_A - c_T^ext = 1;
     - c_A - c_W(r) = n_D - 1 - kappa_X r.
   - All three hold for every N_s (E4, exact over N_s = 0..12, n_D = 0..4).
   - At n_D = 0 the edge-extended coefficient is c_W(-1), as in the integrated paragraph on the matrix gauge realisation (L574). It is now derived as a multiplicity count, valid for all content and all three comparators.
   - A Gauss-law edge carries a multiplicity, not an index weight, so it supplies no term in kappa_X.
   - The dressed residual is **exactly one content-independent edge unit**: m = 2 would close it for every content (CTRL-E4). The Gauss law of this order cannot supply a second unit.

Nothing here closes Problem B, derives stationarity or ass:EE, derives the electric centre, or removes ass:dictionary. The "-4 kappa_X" is not supplied. This is not a fifth instance of the earlier class. The edge sector is a new hypothesis class (B-5). The output is a positive area coefficient (-1, with derived multiplicity) and a sharpened target (one more content-independent unit for the dressed comparator).

## Target and status

- **Problem B** (appH L223-225, live): "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived." Unchanged.
- **Missing step** (appH L245-254): derive delta S_D = 0 for fixed-volume variations, and establish the area contribution and its relation to the emergent metric without presupposing it.
- **ch17** Problem B (L121-137): "CRITICAL PATH; OPEN". Closure needs fixed-volume tensor-block variations from the microscopic action, a map g^(0) -> g, and no pre-existing metric.
- **Gating** (ch17 L670-673): "A derivation of B or F that still invokes Assumption ass:dictionary is DERIVED only after Problem A is."
- **Dependencies used:**
  - the Poisson-limit chart wedge (ass:dictionary);
  - G as the emergent metric (ass:emergent-op);
  - the fixed-state replica and the comparators c_T, c_T^ext and c_W(r) (appH L484-519, L565-576).
- **Classification:** PROGRAMME-CONDITIONAL, gated on A.
- **Discrepancies:** none between the ledger and ch17. The B-1 tension (141 vs 146) is resolved by stating the order, as described above.

## Source reading

- **Mode:** digest + targeted reads. `make_digest.py --check` printed DIGEST CURRENT, HEAD b423d32, chapters clean. The appH live hash was re-pinned: sha1 d442e4e2..., 971672 B, matching the orchestrator pin.
- **Read in full, appH `sec:status-B`:**
  - L218-357: ledger, Missing step, first law, replica insertion, cone coefficient, normalisation;
  - L359-398: gauge parameter, fermion content, fermion gluing, spin term, replica prescriptions;
  - L453-519: bundle-curvature entropy, edge/contact at the Weyl coefficient, comparator, both Order-Lambda^2 paragraphs;
  - L521-576: Moser variables, covariant variables, matrix gauge realisation;
  - L612-746: matrix-algebra replica, Dirac on it, 139, 141, 144, 146, Nearest.
- **ch17:** L115-140 and L660-676.
- **Proposals and reports:**
  - `proposals/146-b-h4-psi-dtn/review-r1.md` (H1-H9 and avenues), plus its proposal-r1 fork list;
  - `reports/adversary/adversary-P-20261130-0910.md` (B-1 to B-5) and `adversary-P-20261129-1605.md` (B1-B4);
  - `reports/sme-scout-20261129-2035.md` (route B1) and `reports/sme-local-gpu-20261130-0201.md`.
- **Not read:** Problem A passages and ch03, by instruction (chain 147). I do `\ref` ass:dictionary (ch03:346) but did not read or touch ch03.
- No file was unreadable.

## Target choice

**Chosen: (a) `B.nonblock-h8-relational-edge-sector`.**

- **Why not (b).**
  - The B missing step consumes the Lambda^2 area coefficient. By the locality argument of Result 1 (B-1), a regular nonconstant rotation-invariant background cannot change the Lambda^2 area coefficient of the fixed-state replica at first order, or at any order: connection and endomorphism data enter at the log order.
  - The plausible outcome of (b) at Lambda^2 was therefore "zero", the same no-go in a wider class. At log order it is a scheme-dependent number that is not the Lambda^2 gap (adversary 1605 B1, B4).
  - I settled this early with a script and a dimension argument, and did not run (b) further.
- **Why (a).**
  - At Lambda^2, the only slots on the area side outside the fixed-state flat-cone term are contacts (deltas), holonomy, and edge sectors.
  - (a) is the one class not yet given a derivation-grade treatment in the matrix variables: the integrated L574 states it only conditionally, "if the state carries that edge sector", and at n_D = 0.
  - The plausible outcome is a positive area coefficient with a derived multiplicity, and that is what was obtained.
- **Relational content and its limit.**
  - The edge charge is built from the background matrices only: the Gauss generator {x^mu, .}, the trace density rho, and the frame A = a omega with omega = Theta^{-1}.
  - The region is still the chart wedge (ass:dictionary). A dictionary-free cut is `A.map.rank4-dictionary-free-cut` (chain 147 area) and is not attempted here.

## Research and reasoning

### 1. Locality of the coupling on the cover (B-1)

- **Setting:** 4D Laplace-type operator O = -nabla^2 + E with fibre connection, on C_n x Sigma with all data pulled back from the base. Pulled back means regular at the tip: the holonomy around a shrinking loop on the cover tends to the identity, so there is no holonomy contact.
- **Expansion** (standard; Solodukhin 2011 review, cited in the paragraph on the replica cone coefficient): Tr e^{-sO}|_n - n Tr e^{-sO}|_1 = sum_k s^{k-1} (1/4pi) int_Sigma b_k(n). The b_k are local invariants of dimension 2k, with b_0 = (1/12)(1/n-n) tr I.
- **Dimension counting:** E and Omega have dimension 2, and gauge covariance excludes the bare connection. So connection and endomorphism data first appear in b_1, the s^0 (log) term. They appear as an integral over Sigma, which is delta(Sigma)-supported in the language of B-1, not bulk.
- **Constant-E case** (exact): e^{-sE} factors out, giving -(1/12)(1/n-n) tr E A/(4pi).
- **rho^2 X:** it sits in tr E_v via tr(B_sigma B^sigma) = -X (appH L334). It therefore enters the replica entropy only at log order.
- **Bulk-weighted terms:** the bulk (Green-function-weighted) cross term of L506 arises only for the singular conical connection b = (1-n) J d theta of the family f = |z|^{n-1}. It is not the regular case.
- **About constant Theta-bar:** X = O(epsilon^2), so the first-order log term vanishes too. This is consistent with 146 Lemma 2 ("at any order in the cutoff").
- **Script check:** exact image sums on C/Z_N, N = 2..7 (2D, where order s^0 corresponds to 4D Lambda^2). The checks are L1, L2 and L3 as stated, with CTRL-1 (tip-concentrated potential gives an s^0 contact shift) and CTRL-2 (a single image has an O(sb) term, so L3 is not vacuous; skipped at N = 2, where sin theta_1 = 0).

### 2. Gauss charge, frame map and multiplicity

- **G1 (Liouville).** For closed omega, d_nu(Pf(omega) Theta^{mu nu}) = 0. Checked exact at 12 rational points for omega = omega-bar + dA with A a random quadratic one-form. Control: a non-closed omega breaks it.
- **G2.** delta a^mu = Theta^{mu nu} d_nu lambda gives delta(omega_{nu mu} a^mu) = d_nu lambda, for generic symbolic Theta. Equivalently, with the manuscript convention A_nu = a^mu omega_{mu nu} (Moser paragraph, L574), delta A = -d lambda.
- **G3.** rho J_mu {x^mu, lambda} = d_nu(rho lambda Theta^{mu nu} J_mu) - lambda d_nu(rho Theta^{mu nu} J_mu), exact. On a slice through Sigma the generator smeared with lambda therefore has a boundary term linear in lambda|_Sigma with no derivatives. One charge density.
- **Multiplicity.** The matrix gauge parameter is one matrix, whose Poisson limit is one function. The transverse scalars and fermions transform as delta phi = {lambda, phi}, which is linear in phi and vanishes on the background phi = 0, Psi = 0. They contribute to the Gauss constraint only at quadratic order. So m = 1 for all (N_s, n_D).
- **G4.** For constant Theta-bar, eta_ac eta_bd f^{ab} f^{cd} = G^{mu alpha} G^{nu beta} F F with a = Theta-bar A. The cross term Theta-bar_ab {a^a, a^b} is a total derivative. Both are exact, for two random Theta-bar in each signature. Control: the identity map A = a fails.
  - This is consistent with the integrated Moser-paragraph statement (L526), there at sampled points and up to the J-term.
  - (Remark, not in the payload: for constant Theta-bar the Heisenberg relation makes [x, .] = i Theta d exact on Weyl symbols, and Tr[a,a] = 0. The Gaussian-order connection sector is therefore exactly Maxwell even before the Poisson limit. I did not script this.)

### 3. The edge value, its inputs, analyticity

- **DW class.** DW 2016 (PRD 94 104053, arXiv:1506.05792; abstract verified) Kaluza-Klein reduce Maxwell on a 2D base times a compact fibre. They show that the contact term is "one negative scalar degree of freedom confined to the entangling surface" and equals the entropy of edge modes. The constant member, with x^3, x^4 periodic, is flat R^2 x T^2 with Maxwell of constant coupling, so it is in the class.
- **DW PRL** (arXiv:1412.1895; I read the full text from the arXiv PDF):
  - Z_edge = det(beta ln(eps^-1)(-nabla_T^2)/(2 pi Area q^2))^{1/2}, i.e. a wrong-sign scalar on Sigma.
  - It is proportional to beta^{1/2} per mode, consistent with my n^{N/2}.
  - The constants are removed "by zeta-function regularization (up to a local anomaly)".
  - Heat-kernel regularisation of det(-nabla^2)^{+1/2} then gives Kabat's term.
  - The authors state that the continuous-distribution entropy "depends on a choice of measure".
- **Value.** -1 in units S = (Lambda^2 A_G/8pi) c is therefore DW's normalisation. In it, the edge equals the Kabat contact of the Hodge operator. Its value in these units is the manuscript's own Kabat value -1 (L382, "takes the vector with its ghosts from 1/3 to -2/3").
- **E1/E2.**
  - A Gaussian edge with the central charge fixed on all sheets and spread over the angle 2 pi n has the weight q.K.q/(2n). That gives Z(n) = det(2 pi n K^-1)^{1/2}, S = ln Z(1) - N/2, and W(n) analytic at n=1.
  - K -> cK shifts S by -(N/2) ln c. With N regulated as A_G Lambda^2/(4pi), that is a Lambda^2 shift, so the Lambda^2 coefficient of the edge needs a normalisation. I take DW's and state it as an input.
  - CTRL-E1: a per-sheet field weight exp(-n q.K.q/2) gives +N/2. The sign is fixed by the central-charge reading, not by convention.
- **Background independence.** The Lambda^2 term of a Laplace-type operator on Sigma is its area. Where the edge kernel has the principal symbol of the Laplacian of G|_Sigma (as on the constant member, where the Sigma-directions of the Gauss generator give (Theta^34)^2 times the Laplacian), the value -1 holds on every regular background. This is conditional on the normalisation being local and background independent.
- **Why the matrix path integral does not deliver the edge here.**
  - DW obtain the edge from the path integral on a smoothed cone of the metric seen by the gauge field.
  - In this class the metric is G[Theta]. A first-order smooth perturbation of constant Theta-bar has total transverse curvature equal to -2 times the flux of grad ln rho (integrated, "Intermediate flux", L395).
  - A cone of G at regular rho therefore cannot be smoothed at first order, so the DW route is unavailable and the electric centre is an input (H8 relaxed by assumption, stated as such).

### 4. Relation to integrated contacts (no double counting)

- **Holonomy contact** (L487): the vector doublet with twist a = alpha_v|1-n| shifts c by -alpha_v sigma: -1 on n<1 and +1 on n>1. E3 reproduces this from C(n,a) = B_2(a)/(2n) - n/12, with the one-sided derivatives differing by alpha (non-analytic). Control: at alpha = 0 they agree.
- **Same term.** For a Maxwell field, the rotated-index (Hodge) gluing on n<1 gives -2/3 for the vector with ghosts (L369, Solodukhin D_1(4)), which is the Kabat value. DW identify the Hodge-minus-Cartesian difference with the edge sector. So the holonomy contact (n<1), the Kabat contact and the edge are readings of one term.
- **Classification:** conditional identification, by equal values and DW's theorem for Maxwell at constant Theta-bar. Adding two of them double counts.
- **What the edge reading adds:** analyticity. On n>1 it gives -1 where the holonomy reading gives +1. L517's "1 on n<1 and 3 on n>1" for the dressed residue becomes 1 on both branches.
- **Compensating rotation:** its generator epsilon vanishes on Sigma (L565, iota_xi omega = d epsilon with epsilon = 0 on Sigma). Its Gauss charge integral over Sigma of epsilon q is therefore 0, and the edge sector does not carry it.

### 5. Comparator table (B-2)

- **Fixed-state values.** The fixed-state replica with antiperiodic Dirac gluing has c_A = (N_s+2)/6 + n_D/3 = N_tot/6 + n_D (L367, alpha = 1). The comparators are c_T = N_tot/6 - 4 kappa_X, c_T^ext = N_tot/6 - 2 kappa_X and c_W(r) = N_tot/6 + kappa_X r.

| comparator | modulus required before edge | with edge (m=1) | zero at |
|---|---|---|---|
| c_T (on-class, = c_W(-4)) | 4 - n_D | 3 - n_D | n_D = 3 only (content choice) |
| c_T^ext (dressed, = c_W(-2)) | 2 | 1 | never; m = 2 would close it for all content |
| c_W(r) (Noether, presentation r) | n_D - kappa_X r | n_D - 1 - kappa_X r | r = (n_D - 1)/kappa_X; r = -1 at n_D = 0 |

- **Presentation constant r.** It enters only through the comparator c_W(r) and through the identification c_T = c_W(-4), c_T^ext = c_W(-2). The edge result itself does not depend on r. The "-4 kappa_X" in B-2 refers to the on-class comparator.

### 6. Fork list (bounded part: "a Gauss-law edge supplies no kappa_X term at Lambda^2")

| Hyp. | Content | Relaxation |
|---|---|---|
| E-h1 | Gaussian order | cubic order: nonabelian Poisson structure {a, lambda} in the Gauss law |
| E-h2 | Poisson limit | Moyal order (for constant Theta-bar, none at Gaussian order; see Remark in 2) |
| E-h3 | electric centre | magnetic, trivial or dyonic centre (axion coupling b epsilon F F, L526) |
| E-h4 | DW normalisation | matrix-supplied measure (NC torus count on Sigma), i.e. the measure of the matrix integral |
| E-h5 | Lambda^2, one proper time per operator | log order (scheme issues, 1605 B4) |
| E-h6 | fixed-state replica | twisted / matrix-algebra replicas (139 paragraph) |
| E-h7 | regular pulled-back backgrounds | singular families (already integrated) |
| E-h8 | alpha = 1 | gap alpha-independent in the tested range (L361) |
| E-h9 | one loop | - |

Explored here: E-h7 (locality), E-h4 (measure dependence shown, E2), and E-h6 for the holonomy reading (analyticity).

**Ranked open avenues (derivation-first):**

1. **Dyonic/axion centre of the Maxwell-axion connection sector (E-h3).**
   - On the stationary set the connection sector is Maxwell-axion with b epsilon F F (L526). The residual 3 kappa_X at n_D = 0 sits in the gradient of theta (L574).
   - Positive-aimed test: determine the centre of the gauge-invariant wedge algebra in the presence of the theta-coupling, and its multiplicity. If a second central density (magnetic, via the Witten-effect mixing) is selected, the dressed comparator closes for every content (CTRL-E4: m = 2).
   - Expected output: a multiplicity (an integer) plus its normalisation.
2. **Edge of the compensating rotation and second-order Gauss charge (E-h1).**
   - At cubic order the Gauss generator contains {a, lambda}, and boundary terms with derivatives of lambda can appear.
   - Test whether a charge sensitive to d lambda|_Sigma (normal rotations) survives. That would be a second, index-type edge unit.
3. **Matrix-supplied edge measure (E-h4).**
   - The NC torus Sigma (34 block) supplies a finite count N_Sigma = Area/(2 pi theta_2), i.e. DW's lattice measure.
   - This would fix the normalisation without DW's zeta prescription. It requires the regime L_UV ~ Theta^{-1/2} and the measure of the matrix integral. Gated on the measure item.
4. **Second order in epsilon (146 H1).**
5. **Bottom (expected same class, counts only):**
   - other single centres;
   - (H2) at log order (scheme-dependent, not the Lambda^2 gap);
   - alpha != 1.

**Gated findings.** The comparator side (which presentation r the matrix stress takes at Sigma) belongs to Problem D: local frame rotations (L508, L517). What transfers to D:
- at Lambda^2 the area side is a count, c_W(-1) at n_D = 0 with the edge;
- so G_A = G_T at Lambda^2 is equivalent to the stress presentation r = -1 at n_D = 0, or, for the dressed form, to one further content-independent unit.

DERIVED status for any B result remains gated on Problem A (ass:dictionary).

## Adversary tests

### Chain-3 report 20261130-0910

- **B-1 (order of the coupling).** The coupling, as a connection and through its square in the endomorphism, enters the relative heat trace on the n-cover at order s^0. That is relative order s with respect to the Lambda^2 area term, i.e. the **logarithmic** order. Its leading entry is a **Sigma-supported** (delta(Sigma)) integral of a dimension-two invariant (tr E, which contains X), not a bulk term. The only bulk-weighted entry in the integrated text (L506) needs the singular conical connection of the f = |z|^{n-1} family, which is outside the regular class. Hence:
  - 141's "for every F and b, c_A = N_tot/6" is correct at Lambda^2;
  - 146's "nonconstant backgrounds" can contribute only at log and finite orders;
  - at first order about constant Theta-bar, not even there (X = O(eps^2)).

  The payload says this explicitly, so the two texts no longer read as conflicting. Script: `locality_cone_r1.py`.
- **B-2 (comparator and modulus).** See the table in section 5. Outputs are stated for all three comparators. The modulus is 4 - n_D (on-class), 2 (dressed) and n_D - kappa_X r (Noether) before the edge, and 3 - n_D, 1 and n_D - 1 - kappa_X r with it. The edge result itself is r-independent.
- **B-3 (pairing).** About constant Theta-bar both pairings give the same first-order result (146), and the number of edge charges is pairing-independent. On the 141 radial class, joint-P makes the doubled state the background (integrated L721: P-invariance "holds for f even in x^2 and every b"), so the statements apply. Under the chart-only reflection the doubled coefficients of the connection operator jump across the slice (review-146-r1 check: "the chart-only odd part is nonzero and curved"; I did not re-run it). The flat-cone statement is **not established** for that case, and the payload says so. Neither pairing is designated as "the" density matrix beyond what 141 and 144 already use.
- **B-4 (P-conditions about F(r^2)).** Not triggered: this package does not use the 144 directions or any first-order direction about F(r^2). The adversary's carry-over conjecture remains untested. It must be re-derived by whichever package uses the 144 class about nonconstant F, probably the (H2) log-order one. Side remark, not scripted: with omega-bar_12 = F(r^2), delta rho = 0 alone gives b * 2 d_s(r^2 A) = -F(r^2) delta omega_34. If the connection P-condition d_beta A = 0 carries over, this forces delta omega_34 constant, so the relative rescaling persists. That is consistent with the adversary's reading, but unverified.
- **B-5 (edge sector is a new class).** Agreed and stated. The hypotheses are:
  - the electric centre of the gauge-invariant chart-wedge algebra (input);
  - DW's normalisation (input);
  - one Gauss generator at Gaussian order in the Poisson limit (derived);
  - the constant member placed in DW's class (derived via G4 and the torus).

  None of the cited works treats a matrix-valued fibre with a non-Hodge operator. That is why the value is transferred only at the constant member, where the operator is shown to be flat Maxwell, and extended elsewhere only by principal-symbol locality, stated as conditional.

### Report 20261129-1605

- **B1 (specialisation / 2-jet).** No log-order quantity is computed. The Lambda^2 statements are not specialisations of the periodic log formula.
- **B2 (mismatches).**
  - The object is the chart half-space wedge (ass:dictionary), not a small diamond.
  - The edge count holds on every regular background, including fixed-volume (delta rho = 0) directions.
  - The order is Lambda^2, which the first law consumes.
  - The output feeds the area-term requirement only.
- **B3 (edge ambiguity).** This package is the edge class. No abelian value is imported where its hypotheses are unchecked: the abelian (U(1) Maxwell) structure is derived at the constant member (G2, G4), and DW is applied only there. The ambiguity (centre, measure) is stated as an input in the payload.
- **B4 (scheme).** Only the Lambda^2 coefficient is used, with one proper time per operator. The edge's own Lambda^2 value is shown to be normalisation-dependent (E2) and is stated so.

## Claim classification

| Claim | Class |
|---|---|
| Connection/endomorphism data enter the relative heat trace on a regular cover first at log order, Sigma-supported; constant-E coefficient | established (standard expansion + dimension count; exact orbifold checks) |
| Lambda^2 area coefficient of fixed-state replica = flat-cone value for every regular background | established within the class (consequence of above; already integrated for the cases treated) |
| d(rho Theta)=0; delta A = -d lambda; Gauss identity; one charge density | established (exact) |
| m = 1 for all N_s, n_D at Gaussian order | established (linearisation about vanishing matter background) |
| constant Theta-bar connection sector = Maxwell of flat G | established (exact, both signatures) |
| constant member in DW class; edge = one negative scalar on Sigma | conditional (electric centre input; DW theorem, abstract-verified + PRL text read) |
| Delta c = -1 | conditional (DW normalisation input; E2 shows dependence) |
| -1 on every regular background | conditional (principal-symbol locality + background-independent normalisation) |
| Z_edge ~ n^{N/2}, analytic; S = lnZ(1) - N/2 | established (Gaussian identity) given the central-charge reading |
| edge = holonomy contact (n<1) = Kabat value, not added | conditional identification |
| DW smoothing route unavailable at first order about constant Theta-bar | established (consequence of integrated L394 identity) |
| comparator table | established arithmetic given the inputs |
| m = 2 would close dressed comparator for all content | established arithmetic; existence of second unit: unresolved |
| chart-only pairing on radial class: coefficients jump | conditional (review-146 check, not re-run) |
| stationarity, ass:EE, G_T = G_A, electric centre from matrix state | unresolved |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`, section `sec:status-B`.

- **Anchor:** insert the new paragraph immediately **before** the line `\paragraph{Nearest published statements and the reduced-action charge mechanism (conditional; not closure).}`.
  - The anchor prefix `\paragraph{Nearest published statements and the reduced-action charge mechanism` occurs exactly once (PRE line 745).
  - It is preceded by a CRLF blank line, i.e. after the 146 paragraph's closer "Problem~B remains open and PROGRAMME CONDITIONAL.".
- **Kept:** all existing text, with no replacement or deletion.
- **Labels referenced:** all verified with `scripts/label_index.py`:
  - ass:dictionary (ch03:346);
  - ass:emergent-op (ch08:288);
  - ass:EE (ch06:71).
- **Citations:** DonnellyWall2016 and Solodukhin2011, both already in `bib/namcg.bib`. No new BibTeX.
- **Stale passages:** none. The 146 sentence listing "nonconstant backgrounds" is kept, since it is a non-exhaustive list of ingredients and is not false. The new paragraph states the order at which that ingredient acts.

```latex
\paragraph{Order \(\LUV^2\): locality of the coupling on the replica cover and the Gauss-law edge sector of the connection sector (conditional; not closure).}
Keep the Poisson limit, the Gaussian order, \(\alpha=1\), one loop, the \(\LUV^2\) term with one proper-time limit per operator, the fixed-state replica with the antiperiodic Dirac gluing, \(\kappa_X=1-n_D/2\), \(N_{\mathrm{tot}}=N_s+2-4n_D\), and the comparators of the paragraphs on the order \(\Lambda^2\) and on local frame rotations: \(c_T=N_{\mathrm{tot}}/6-4\kappa_X\), \(c_T^{\mathrm{ext}}=N_{\mathrm{tot}}/6-2\kappa_X\) and \(c_W(r)=N_{\mathrm{tot}}/6+\kappa_Xr\).

\emph{Order at which the coupling enters.} On the \(n\)-sheeted cover with the background pulled back, let \(\rho\) be regular and let the connection and the endomorphism of a Laplace-type sector be smooth and bounded. The relative heat trace is then a sum of terms \(s^{k-1}\) times integrals over \(\Sigma\) of local invariants of dimension \(2k\)~\cite{Solodukhin2011}. The connection and the endomorphism enter only through invariants of dimension at least two, so they enter first at \(k=1\), the logarithmic order, and through an integral over \(\Sigma\); for a constant endomorphism \(E\) of \(-\nabla^2+E\) that term is
\[
  -\frac1{12}\Bigl(\frac1n-n\Bigr)\operatorname{tr}E\;\frac{A_G(\Sigma)}{4\pi}.
\]
This was checked in exact arithmetic on the cones of angle \(2\pi/N\), \(N=2,\dots,7\): a smooth potential enters at relative order \(s\) with this coefficient, a doublet in a uniform field of the fibre at relative order \(s^2\), and a potential concentrated at the tip shifts the order \(\LUV^2\). The term \(\rho^2X\) enters \(\operatorname{tr}E_v\) through \(\operatorname{tr}(B_\sigma B^\sigma)=-X\), hence the replica entropy at the logarithmic order only. For every background of this class, constant or not and of block form or not, the \(\LUV^2\) area coefficient of the fixed-state replica is therefore the flat-cone value, as in the paragraph on the modular flow of the block class, and the nonconstant backgrounds among the ingredients named at the end of the preceding paragraph bear on the logarithmic and finite orders only. About constant \(\bar\Theta\), \(X\) is of second order in \(\varepsilon\), so the first-order logarithmic term vanishes there as well.

\emph{Gauss charge at \(\Sigma\).} At the Gaussian order the matrix gauge transformation acts on the fluctuations as \(\delta a^\mu=\{x^\mu,\lambda\}=\Theta^{\mu\nu}\partial_\nu\lambda\), with one function \(\lambda\), and on \(A_\nu=a^\mu\omega_{\mu\nu}\) as \(\delta A=-\mathrm d\lambda\), for every Poisson bivector. Since \(\partial_\nu(\rho\,\Theta^{\mu\nu})=0\) for closed \(\omega\),
\[
  \rho\,J_\mu\{x^\mu,\lambda\}=\partial_\nu\bigl(\rho\,\lambda\,\Theta^{\mu\nu}J_\mu\bigr)-\lambda\,\partial_\nu\bigl(\rho\,\Theta^{\mu\nu}J_\mu\bigr)
\]
for every \(J\) (exact). Applied to the canonical momentum of \(a^\mu\) on a slice through \(\Sigma\), the generator smeared with \(\lambda\) has a boundary term at \(\Sigma\) that depends on \(\lambda|_\Sigma\) only: one charge density on \(\Sigma\). The transverse scalars and the Dirac fields, whose background values vanish, enter the Gauss constraint only at quadratic order, so there is one edge charge for every \(N_s\) and \(n_D\). About constant \(\bar\Theta\) the quadratic connection action is exactly the Maxwell action of the flat metric \(G\) in the variable \(A\), the cross term \(\bar\Theta_{ab}\{a^a,a^b\}\) being a total derivative (exact, both signatures). With \(x^3,x^4\) periodic this is a flat base times a torus, a case of the class of~\cite{DonnellyWall2016}. If the wedge algebra is taken with the electric centre, generated by that charge, the edge sector is one negative scalar on \(\Sigma\)~\cite{DonnellyWall2016}, and in the normalisation in which it equals the Kabat-type contact of the Hodge operator at the same cutoff its \(\LUV^2\) coefficient is \(\Delta c=-1\). The construction of~\cite{DonnellyWall2016} that produces this sector from the path integral smooths the cone of the metric at regular \(\rho\); with \(\Theta\) the only field this is excluded at first order about constant \(\bar\Theta\) (paragraph on replica prescriptions), so here the electric centre and the normalisation are inputs. With the charge fixed on all sheets and spread over the angle \(2\pi n\), the Gaussian edge integral is proportional to \(n^{N_\Sigma/2}\), \(N_\Sigma\) the number of edge modes; it is analytic at \(n=1\) and gives the entropy \(\ln Z_{\mathrm{edge}}(1)-N_\Sigma/2\), and a rescaling of its weight shifts this by a multiple of \(N_\Sigma\), a term of the same order \(\LUV^2\). The leading term of a Laplace-type operator on \(\Sigma\) is its area, so where the edge operator has the principal symbol of the Laplacian of \(G\) restricted to \(\Sigma\), the value \(-1\) holds on every regular background.

\emph{Relation to the contacts above.} On the branch \(n<1\) the value \(-1\) is the vector holonomy contact \(-\alpha_v\sigma\), \(\alpha_v=1\), of the paragraph on the order \(\Lambda^2\), and the Kabat value of the paragraph on the spin term. For a Maxwell field both are the difference between the Hodge gluing of the one-form and the unrotated gluing, which~\cite{DonnellyWall2016} identify with the edge sector, so the three are readings of one term and are not added. The holonomy reading changes sign at \(n=1\) (\(+1\) on \(n>1\)); the edge reading is analytic and gives \(-1\) on both branches. The generator \(\varepsilon\) of the compensating rotation of the paragraph on the matrix gauge realisation vanishes on \(\Sigma\), so its Gauss charge vanishes, and the edge sector does not carry that rotation.

\emph{Comparators.} With this edge sector the fixed-state area coefficient is \(c_A=N_{\mathrm{tot}}/6+n_D-1\) for every \(N_s\), and
\[
  c_A-c_T=3-n_D,\qquad c_A-c_T^{\mathrm{ext}}=1,\qquad c_A-c_W(r)=n_D-1-\kappa_Xr .
\]
At \(n_D=0\) this is the value \(c_W(-1)\) of the paragraph on the matrix gauge realisation. The first difference vanishes only at \(n_D=3\), a choice of content. The second vanishes for no content; a second edge unit independent of the content would close it, and the Gauss law of this order does not supply one, since its boundary term depends on \(\lambda|_\Sigma\) only. An edge sector of this type carries a multiplicity and not an index weight, so it supplies no term in \(\kappa_X\): the required \(-4\kappa_X\) against \(c_T\), or \(-2\kappa_X\) against \(c_T^{\mathrm{ext}}\), is not of its form.

\emph{Pairing.} About constant \(\bar\Theta\) the reflection \(P\) and the reflection of the chart alone give the same first-order result, by the preceding paragraph, and the number of edge charges does not depend on the pairing. On the radial block class with the reflection \(P\) the reduced density matrix is the integral over the background and the statements above apply; with the reflection of the chart alone the doubled coefficients of the connection operator on that class jump across the slice, and the flat-cone statement is not established for them here.

These statements are for the Poisson limit, the Gaussian order, \(\alpha=1\), one loop, the \(\LUV^2\) term with one proper-time limit per operator, regular pulled-back backgrounds, the fixed-state replica and the electric centre. They do not derive the electric centre, the normalisation of the edge integral or the measure of the matrix integral, and do not treat Moyal corrections, the regime \(\LUV\sim\Theta^{-1/2}\), second order in \(\varepsilon\), or the logarithmic and finite terms. The wedge is a region of the chart of the Poisson limit, which uses Assumption~\ref{ass:dictionary}, and its identification with a region of the emergent spacetime uses Assumption~\ref{ass:emergent-op}. These statements do not establish fixed-volume stationarity of the tensor block or derive Assumption~\ref{ass:EE}, and give no value or sign of \(G_{\mathrm{eff}}\). Problem~B remains open and PROGRAMME CONDITIONAL.
```

(The authoritative bytes are `insert-r1.tex`, CRLF, 8074 B. The block above is `payload_src_r1.tex`, which is the same text with LF endings.)

## Verification scripts

All are in `proposals/148-b-h8-relational-edge-sector/` and run from the repository root. Each output file is saved next to its script.

| Script | Checks | Expected invariant output |
|---|---|---|
| `python proposals/148-b-h8-relational-edge-sector/locality_cone_r1.py` (~30 s) | L1-L3 on C/Z_N, N=2..7; CTRL-1, CTRL-2 | 36 check lines PASS (37 incl. ALL PASS), CTRL-FIRED 1 (x6), CTRL-FIRED 2 (x5), CTRL-SKIP 2 at N=2, `ALL PASS` |
| `python proposals/148-b-h8-relational-edge-sector/gauss_edge_r1.py` (~15 s) | G1 Liouville, G2 delta A, G3 Gauss identity, G4 Maxwell form (2 Eucl, 2 Lor) | 11 check lines PASS (12 incl. ALL PASS), 3 CTRL-FIRED, `ALL PASS` |
| `python proposals/148-b-h8-relational-edge-sector/edge_bookkeeping_r1.py` (~3 s) | E1/E2 (N=1..6), E3 (alpha=1,1/2,3/2), E4 table | 25 check lines PASS (26 incl. the ALL PASS line), 9 CTRL-FIRED, `ALL PASS`; E3 alpha=1 prints c = -1/3 (n<1), 2/3 (n>1) per component |
| `python proposals/148-b-h8-relational-edge-sector/make_payload_r1.py` | kit guards + controls, escape_survival + control, MACRO guard + control, splice | `payload guards: CLEAN`, 25 CTRL-FIRED, 0 DEAD; PRE d442e4e23f46f55d5ce8159de52dca8545a2fe61 / 971672 B; INS 88cc903cc0252455cca1e7b2fe89066391287aee / 8074 B (CRLF=27); POST cecdbbad28a6e0322e3ced3d11fca1031bb77f9d / 979746 B; anchor PRE line 745; SLICE-CHECK OK |
| `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/148-b-h8-relational-edge-sector/appH-spliced-r1.tex --probe "Gauss-law edge sector"` | out-of-repo compile | rc=[0,0,0,0]; 0 undefined/multiply defined; Overfull >2pt: 0 (max 0.000pt); 475 pp; probe 1; diff-check control FIRED; `CERT PASS` (`cert_r1.out`) |

**Off-default and parameter coverage.**
- L-checks run over six cone orders. G4 runs over random Theta-bar in both signatures.
- E1 covers N = 1..6. E3 covers three holonomy strengths plus alpha = 0. E4 covers N_s 0..12, n_D 0..4, and r in {0, -1, -2, -4, 1/3}.
- Controls:
  - CTRL-1 fires for every N;
  - CTRL-2 fires for N >= 3, and is not applicable at N = 2 (sin theta_1 = 0, reported SKIP);
  - CTRL-E1 shows the sign depends on the central-charge reading;
  - CTRL-E4 shows that no n_D-independent multiplicity closes the on-class gap, while m = 2 closes the dressed one.

## Decisions Taken

- **Target (a) over (b).** (b) cannot give Lambda^2 data, by locality. Taking (a) favours the derivation route because the edge class is the only open Lambda^2 slot on the area side. Rejected: running (b) at log order, which yields scheme-dependent data and not the gap.
- **Electric centre as the stated input.** Of the centre choices it is the only one with a charge derived from the matrix Gauss law here, and the only one covered by DW's theorem. Magnetic and dyonic centres are ranked as avenue 1, not assumed.
- **Normalisation.** I take DW's (edge = Kabat contact of the Hodge operator at the same cutoff), because it is the one tied to the manuscript's own heat-kernel convention. E2 records the dependence.
- **Pairing.** Joint-P is the pairing under which the integrated 141/144 statements hold, and the payload states the result for it. For the chart-only pairing it states that the flat-cone step is not established (B-3, review-146 option (c) spirit).
- **No edit of the 146 sentence.** The 146 sentence is non-exhaustive and not false. Under the minimal-change rule the new paragraph states the order instead.
- **Convention.** I use A_nu = a^mu omega_{mu nu} (the Moser and matrix-gauge paragraphs), so delta A = -d lambda.

## Milestone assessment

Routine. No critical-path step is derived from the matrix theory without new inputs: the electric centre and the normalisation are inputs. The derived parts (the edge multiplicity, the locality order, and exact Maxwell at constant Theta-bar) are sub-lemmas, not a closed missing link.

## Status-label recommendation

The current critical-path list (ch17 L119-137 and the appH ledger lines) is A, B, C, D1, E, F, G-derived and N. Affected label: Problem B, which should stay unchanged (OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL). No change is recommended.

## Author decision needed

None.

## Remaining open step

To close the B missing step, three things are still needed:
- derive delta S_D = 0 for fixed-volume tensor-block variations from the matrix action, with the area term related to the emergent metric without ass:dictionary or ass:emergent-op;
- the map g^(0) -> g;
- at Lambda^2, derive G_A = G_T.

For the last of these, the remaining items within this line are:
1. derive from the matrix state which centre (if any) the wedge algebra carries, and with which normalisation (the measure of the matrix integral);
2. for the dressed comparator, one further content-independent unit, e.g. a second central density (avenue 1) or a second-order Gauss charge (avenue 2);
3. for the on-class comparator, an index-weighted term, which on the area side is not of edge or count form. This points to the stress/presentation side, gated on Problem D.

DERIVED status needs Problem A in addition.

## Special instructions for the gatekeeper

- **Do not assert** that the matrix state carries the edge sector, that -1 is derived from the matrix integral, or that any comparator gap is closed. The electric centre and the normalisation are inputs.
- **Re-check the B-1 locality claim.** The orbifold scripts are 2D. The 4D statement is the product with Sigma plus the standard local expansion. Check that "regular pulled-back" excludes the singular family of L506.
- **Check the identification** "edge = holonomy contact (n<1) = Kabat". It is classified as conditional. Verify that the payload does not use it to add terms.
- **Re-run E4 off-default,** e.g. other r values or n_D > 4, and the CTRL-E4 claims.
- **Pairing sentence.** The chart-only "jump" rests on review-146-r1's own check. If you judge that it needs a script, the sentence can be narrowed to "is not examined here" without loss.
- **Concurrency.** Chain 147 (Problem A) may change the wedge/ass:dictionary scope sentence (adversary A-6). Re-check the scope sentence of this payload against the 147 outcome before integration. Re-pin PRE if another integration lands first. The anchor is the unique "Nearest published statements" paragraph line.
