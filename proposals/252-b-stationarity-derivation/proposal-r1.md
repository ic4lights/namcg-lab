# Proposal 252-b-stationarity-derivation, round 1

## Result

This package does not derive delta S_D = 0. It finds and fixes the normalisation of the object that the stationarity criterion of Problem B is stated in. That changes what the criterion says. It also settles the recorded OPEN shape fork and proves the non-scalar-ness premise, under stated conditions.

1. **Normalisation (correction; candidate M3).** In the Gaussian conical-contact class (appH L3087, SD paragraph; re-used at L2254-2270 and L3100), A_n = A_1 + (1/n - n)P acts on the n = 1 fluctuation space for every n.
   - At P = 0 the class therefore gives ln Z_n = ln Z_1. This means Tr rho_D^n = Z_1^{1-n}, S_D = ln Z_1 and dS_D/de = -1/2 Tr(G_1 B).
   - That is not the replica of any state. A cover with no branch coupling is n uncoupled copies, so ln Z_n = n ln Z_1 and S_D = 0.
   - The manuscript's own flat-cone term is normalised this way (the subtraction "Tr e^{-sO}|_n - n Tr e^{-sO}|_1" at appH L2823).
   - With that normalisation (cover operator 1_n (x) (A_1 + eps B) + (1/n - n) P~_n, and P the n -> 1 continuation of the sheet partial trace of P~_n), the response is exactly

         S_D = -Tr(G_1 P),     d_eps S_D = Tr(G_1 B G_1 P).

     This holds for any n-dependence of P~_n away from n = 1.
   - The term -1/2 Tr(G_1 B) = d_eps ln Z_1 is a normalisation artefact. The whole response is the first variation of the tip functional Tr(A^{-1} P).
2. **Corrected all-B criteria (exact).** In the normalised class:
   - the response vanishes for every traceless symmetric B iff P = mu A_1^2 (still N(N+1)/2 - 1 conditions);
   - for every B with Tr(G_1 B) = 0 iff P = mu A_1;
   - for every symmetric B iff P = 0.
3. **Shape fork resolved (exact).**
   - In the normalised class, no nonzero branch-supported P (P = Pi_b P Pi_b, Pi_c != 0) meets any of these criteria, for every invertible A_1.
   - In the class as written, P = 1/2 A_1(1 + lambda A_1) is branch-supported iff Ran(Pi_c) lies in one eigenspace of A_1, with eigenvalue -1/lambda.
   - Neither holds for the Jacobi matrices of the replica built from the matrix algebra (nonzero off-diagonals -lambda_m lambda_{m+l}), nor for any A_1 that couples the tip support to its complement.
   - So the fork recorded OPEN at appH L2266-2270 closes **negatively**. In this class stationarity is never automatic. In the normalised class delta S_D = 0 is the single linear equation Tr(B G_1 P G_1) = 0 on the deformation.
4. **Non-scalar-ness of H_D^(0) (sub-lemma; conditional discharge of the premise at appH L2249-2252).**
   - For a faithful density matrix, d_n^2 ln Tr rho^n |_{n=1} = Var_rho(H). So H is scalar iff ln Tr rho^n is affine in n. On an infinite-dimensional Hilbert space a density matrix is never scalar.
   - A flat-cone term kappa(1/n - n) contributes 2 kappa to both Var and S_D.
   - Hence, in the fixed-state replica class (appH Renyi-trace paragraph, L3152 ff.), a physical scalar sector whose regulated reduced state is a faithful density matrix has Var(H) equal to its positive Lambda^2 entropy at that order. H_D^(0) is then non-scalar. The Bisognano-Wichmann/rotation modular flow recorded there gives the same conclusion independently.

**Classification:** an exact correction plus exact sub-lemmas within a stated class, and one conditional discharge. It is not a derivation of delta S_D = 0. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

**Why this is derivation-first and not just another no-go.** The SME scout's S1 route and avenue (1) of item 247's ranking ("explicit branch-locus P membership test") asked for a definite yes/no in the Gaussian class. The answer is no, and it holds without computing P. More importantly, the correction moves the target. The recorded criterion mixed a spurious bulk term (-1/2 Tr(G_1B)) with the tip term. In the normalised class, stationarity is purely the vanishing of the first variation of the tip ("area-type") functional along the deformation. That is the object a dynamical derivation must deliver, and it is the form in which the Poisson-limit replica already computes S_D (S_D|_{Lambda^2} = N_tot Lambda^2 A_G(Sigma)/(48 pi), appH L3195-3197).

## Target and status

- **Problem:** B (sec:status-B, appH L2199 ff.). The ledger label, verbatim at appH L2202-2205, reads "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **Original target (appH L2225-2234):** derive from the microscopic dynamics delta S_D = 0 for the allowed fixed-volume variations, and establish the area contribution and its relation to the emergent metric without presupposing it.
- **ch17 L664-665:** "Problem B: derive the fixed-volume tensor-block stationarity from the microscopic action, not only for conformal variations."
- **ch17 L707-710:** "Problem B is a lemma: Assumption ass:EE is no longer an assumption, fixed-volume variations include the non-conformal tensor block, and the derivation does not invoke Assumption ass:dictionary."
- **Dependencies:**
  - ch17 L671-676: a B derivation that invokes ass:dictionary is DERIVED only after Problem A.
  - The area-coefficient identification depends on Problem F (appH L2754-2775).
  - The scaffold-to-emergent map uses ass:emergent-op (appH L2507-2535).
- **Edge:** frontier `B.missing-step-tensor-block-stationarity` (rank 10, attempted-open). The sub-step taken is the upstream one named in ledger ## 251 lead (1) (H_D^(0)), together with the S1 membership test.
- **Discrepancies:** none between ch17 and the ledger. Critical-path set re-derived: A, B, C, D1, E, F, G-derived, N.
- **Classification of this package:** PROGRAMME-CONDITIONAL (exact within class); not DERIVED.

## Source reading

Digest + targeted reads. `make_digest.py --check` printed DIGEST CURRENT and the digest shows dirty-chapters: no. The appH pin was re-hashed live: sha1 fc20cb3a9474460171788328fc63ee75102df0d5 / 1,403,744 B, equal to the item-251 POST.

Read in full:
- appH L2180-2370: the Problem A missing step tail, the B label, the missing step, and the 246/247/251 paragraphs.
- appH L2507-2535 and L2754-2896: which first law, replica insertion identity, replica cone coefficient, normalisation G_T/G_A, gauge parameter, fermionic content, fermion gluing, spin term/smooth cone, replica prescriptions.
- appH L3076-3108: SD insertion and measure Jacobians.
- appH L3110-3230: replica from the algebra, Dirac on it, Renyi trace of constant Theta, modular flow of the block class, rotation-covariant delta rho = 0 directions.
- appH L3535-3539.
- ch06 L60-300: ass:EE, eq:vol-exp, def:rhoD, eq:HD-boost, replica, first law, def:allowed.
- ch17 L640-715.
- ledger ## 246-251, and the frontier edge block and recommended_next_target_post251.
- reports/sme-scout-20261221-1544.md in full. The 1140 scout was taken as cited by the 1544 report and not re-read in full.

`label_index.py` was run for def:rhoD, ass:EE and def:allowed. The use sites bearing on the claim were read. Not a full scan, and no file was unreadable.

## Research and reasoning

### (a) Normalisation of the conical-contact class (exact)

**The class as recorded.** appH L3083-3087 reads: "for the conical-contact family A_n=A_1+(1/n-n)P+eps B of the block quadratic form, with P supported at the branch locus (the same n-dependence as the flat-cone coefficient ...), the identity above gives exactly d_eps S_D = Tr(G_1BG_1P) - 1/2 Tr(G_1B)". appH L3100 reads: "c_n = -1/2 Tr(G_n B) returns the formula".
- Both use one fluctuation space for all n: c_n = -1/2 Tr(G_n B) with B unscaled.
- With W_n = ln Z_n - n ln Z_1 and S_D = (1 - n d_n)W_n|_1 = ln Z_1 - d_n ln Z_n|_1 (appH L2783-2786), at P = 0 we get Z_n = Z_1. So W_n = (1-n) ln Z_1, S_D = ln Z_1 and d_eps S_D = -1/2 Tr(G_1 B).

**Why this is not a replica of Tr rho_D^n.** With no branch coupling the cover is n uncoupled copies of the n = 1 system, so Z_n = Z_1^n and Tr rho_D^n = 1, hence S_D = 0 for every deformation.
- The manuscript's own replica objects use this normalisation:
  - the flat-cone heat trace is "Tr e^{-sO}|_n - n Tr e^{-sO}|_1" (appH L2823);
  - the virial identity uses "the real dimension M_n of the matrix space of the cover" (appH L3096);
  - the insertion is "the total action insertion over the whole n-sheeted cover" (appH L2792).
- T3 confirms this exactly on a quantum Gaussian state. For decoupled oscillators, the exact von Neumann response is dS_D/de = 0 for every symmetric deformation B; the largest numerical value is ~3e-9. The fixed-space class predicts -1/2 Tr(G_1 B), which is nonzero in every trial (|values| 0.14-0.55).

**Normalised response (derivation).** Let the cover operator be K_n(eps) = 1_n (x) A_eps + g(n) P~_n, with A_eps = A_1 + eps B and g(n) = 1/n - n. Then:
- W_n = -1/2 [ln det K_n - n ln det A_eps] = -1/2 ln det(I + g(n) M_n), where M_n = (1_n (x) A_eps^{-1}) P~_n.
- Assume (as the replica insertion identity already does) an analytic continuation in n near 1. Write f(n) = Tr M_n = Tr(A_eps^{-1} Tr_sheets P~_n). Since g(1) = 0 and g'(1) = -2:

      d_n W_n|_1 = -1/2 g'(1) Tr M_1 = Tr(A_eps^{-1} P),   with P := lim_{n->1} Tr_sheets P~_n.

  Only the first-order term survives at n = 1, so the formula is exact in P.
- Hence S_D = W_1 - W_1' = -Tr(A_eps^{-1} P), and d_eps S_D = Tr(G_1 B G_1 P) at fixed P.
- Nothing depends on f'(1) or on the sheet structure away from n = 1. T2 checks this with three different n-dependences h(n) of a non-trivial inter-sheet block. The closed form matches the explicit integer-n determinant on R^{nM} for n = 2, 3, 4, to 1e-9.

**Consequence for the scout's section-0 reading (checked, as asked).**
- (i) "The second term -1/2 Tr(G_1B) is a volume-type term that fixed volume should kill": **not correct as stated.**
  - The term is d_eps ln Z_1. Its heat-kernel expansion contains the a_0 (Lambda^4 volume) term and also the a_1 (Lambda^2 induced curvature) term and beyond, so fixed volume would kill only its a_0 part.
  - More to the point, it is absent from a correctly normalised replica.
- (ii) "The first is a P-weighted, area-type term at the branch locus": **correct.** In the normalised class it is the whole response, and it is the variation of the tip functional.
- (iii) "The ledger shows Y = lambda I coincides with block isotropy (theta_1^2 = theta_2^2)": **not on the record.** The isotropic locus in ledger ## 247 / appH L2314-2369 is where the ordinary-trace and G-trace conditions on the chart family coincide. It has nothing to do with Y. The scout's S4 "link to the ledger" therefore rests on a misreading and is not used here.

### (b) Corrected all-B criteria (exact linear algebra)

The response is the trace pairing <B, G_1 P G_1>, and G_1 P G_1 is symmetric.
- **All traceless symmetric B:** this holds iff G_1 P G_1 is in the orthogonal complement of the traceless sector, i.e. G_1 P G_1 = mu I, i.e. P = mu A_1^2. The map P -> traceless part of G_1 P G_1 has rank N(N+1)/2 - 1 (T4, N = 2, 3, 4, 6, 8), so this is N(N+1)/2 - 1 independent conditions.
- **All B with Tr(G_1 B) = 0:** this holds iff G_1 P G_1 is in span(G_1), i.e. P = mu A_1.
- **All symmetric B:** this holds iff G_1 P G_1 = 0, i.e. P = 0 (the map is injective; T4).
- **Teeth (T4):** mu A_1 fails on the traceless class, and mu A_1^2 fails on the Tr(G_1B) = 0 class.

The package does **not** decide which linear class of B is the fixed-volume class in the fluctuation space. Item 247's lesson is that the trace encoding fixed volume must be derived, not assumed. The payload says so.

### (c) Shape fork (exact)

**Normalised class.** If P = Pi_b P Pi_b with Pi_c != 0, then Pi_c P = 0. Both mu A_1^2 and mu A_1 have Pi_c-rows of full rank rank(Pi_c) for invertible A_1, so mu = 0 and P = 0. No nonzero branch-supported P meets any of the three criteria (T5a: N = 3, 5, 8, 12, all proper supports).

**Class as written (lemma).** Take P_lambda = 1/2 A_1(I + lambda A_1). Then:
- Pi_c P_lambda = 0 iff Pi_c (I + lambda A_1) A_1 = 0 iff Pi_c (I + lambda A_1) = 0 (A_1 invertible).
- For lambda = 0 this would require Pi_c = 0, which is impossible. For lambda != 0 it reads Pi_c A_1 = (-1/lambda) Pi_c, i.e. A_1 Pi_c = kappa Pi_c with kappa = -1/lambda.
- So branch support holds **iff Ran Pi_c lies in one eigenspace of A_1.** Then P_lambda = 1/2 A_1(I - A_1/kappa) vanishes on Ran Pi_c and is nonzero iff A_1 != kappa I.
- T5b verifies the following:
  - Positive control: A_1 = A_bb (+) kappa I_c gives a branch-supported P, and Y = -(1/kappa) I exactly.
  - Teeth: an invariant but non-scalar complement fails, a scalar but coupled complement fails, and generic SPD A_1 fails, with min_lambda residual >= 0.04 relative.
  - The Jacobi chains of the weighted-shift realisation fail for sectors l = 0, 1, 2, chain lengths 10 and 30, and tip supports k = 1, 2, 3 (relative residual about 0.28-0.32). These use lambda_m^2 = 2 theta (m+1), the n = 1 constant-Theta member, appH L3152 ff., with off-diagonal -lambda_m lambda_{m+l} != 0.
  - For a Jacobi matrix, A_cb != 0 for any proper finite tip support, so the eigenspace condition fails analytically and not only numerically.

### (d) Non-scalar-ness of H_D^(0) (exact identity, conditional application)

**Identity.** Take rho faithful with H = -ln rho. Then d_n ln Tr e^{-nH} = -<H>_n and d_n^2 ln Tr e^{-nH} = <H^2>_n - <H>_n^2. At n = 1 this is Var_rho(H) >= 0, with equality iff H is constant on supp rho = whole space, i.e. H is scalar. Equivalently, H is scalar iff ln Tr rho^n is affine in n (and then it equals (1-n) ln d).
- In infinite dimension, rho = cI is not trace class, so H is never scalar.
- T6 covers random spectra (d = 2, 3, 5, 10), the maximally mixed control (Var = 0, affine), and a single bosonic mode (Var = eps^2 q/(1-q)^2 > 0).
- T8: the Peschel-type modular energies of a coupled chain are finite and give Var > 0.

**Cone term.** W_n = kappa(1/n - n) gives S = W(1) - W'(1) = 2 kappa and Var = W''(1) = 2 kappa (T6, kappa in {0.05, 0.3, 1.7}). The third finite difference is nonzero, so the term is not affine.
- For one scalar component, appH L2823-2830 gives W_n|_{Lambda^2} = (1/n - n) A_G Lambda^2/(96 pi), so kappa = A_G Lambda^2/(96 pi) > 0.
- Conditional on that component's regulated reduced state being a faithful density matrix carrying this term, the Lambda^2 part of Var equals the Lambda^2 part of S, which is positive. So H_s is non-scalar for large Lambda_UV.
- For a product over sectors, H = sum_s H_s (x) 1 is scalar iff every H_s is.
- Independently, appH L3152 ff. records rho_D proportional to exp(-2 pi K) with modular flow the rotation, which is non-trivial on the wedge algebra. If K were scalar the flow would be trivial.
- Ghost-weighted totals (weight -2) and the N_tot = 0 point (N_s = 6, n_D = 2), where the weighted Lambda^2 sum vanishes, are not used. That is why the argument is made per physical sector.

**Consequence.** Within those conditions, the premise "H_D^(0) not a scalar" of the codimension statement (appH L2249-2252, the item-251 refinement) holds. The codimension-one statement is then conditional on ass:EE plus the class premises, not on an extra non-scalar premise. T7 checks consistency: the kernel dimension is N(N+1)/2 - 2 for non-scalar H, and the full sector for scalar H.

### (e) Fork: hypotheses of the negative part ("stationarity is not automatic on any all-B class") and relaxations

The result in (c) depends on the following hypotheses:
- (H1) the Gaussian (quadratic) class;
- (H2) the fixed-geometry replica with P independent of eps;
- (H3) first order in eps;
- (H4) the all-B quantifier, i.e. stationarity demanded on a whole linear class rather than on dynamically selected B;
- (H5) finite N with A_1 invertible;
- (H6) P supported at the branch locus.

Avenues explored in this package:
- **H4 explored.** Dropping it, in the normalised class stationarity is exactly one linear equation, B orthogonal to G_1 P G_1, i.e. delta_B Tr(A^{-1}P) = 0.
  - At order Lambda^2 in the Poisson-limit realisation, the tip functional is proportional to A_G(Sigma) (appH L2823-2832, L3205-3207). So stationarity at that order is delta A_G(Sigma) = 0 along the deformation.
  - On the fixed-volume (delta rho = 0) class this is a genuine constraint, because appH L3226-3227 records fixed-volume directions that change A_G(Sigma) at first order. The first-law structure (eq:first-law-zero) then requires the matter term at the same order. That is the G_T = G_A condition of appH L2850-2856.
  - So the negative result forces the dynamical (on-shell) reading of the allowed class, consistent with ch06's statement that stationarity is equivalent to the field equation.
- **H6 explored.** Even a P not supported at the locus solves the all-B criterion only if it is exactly mu A_1^2 or mu A_1, which is a non-local (non-tip) operator. So H6 is not the binding hypothesis.
- **H5 explored.** Non-invertible A_1 (zero modes) is excluded by the Gaussian class, which needs Z_1 finite. Not a viable relaxation.
- H1, H2 and H3: see the ranking below.

**Ranked open avenues (derivation-first).**
1. **(positive, top)** Derive that the matrix dynamics selects B orthogonal to G_1 P G_1, i.e. that on-shell fixed-volume deformations have delta_B Tr(A^{-1}P) = 0 once the matter response is included.
   - In the Poisson-limit realisation this is the G_A = G_T condition plus m_T = 0 (appH L2850-2856). That condition is an existing open object inside B, with recorded gaps c_A - c_T = 4 - n_D (fixed-state replica, L2864-2868) and (14 - N_s - 4 n_D)/4 (algebra replica).
   - What transfers: the normalised response removes the spurious bulk term, so the comparison is exactly tip functional versus induced quadratic form.
   - Gated on nothing upstream for computing the number. DERIVED status is gated on A (ch17 L671-676), and the G_eff reading on F.
2. **(positive)** Relax H2: let the tip data depend on the background (P = P[A_1]), i.e. Lewkowycz-Maldacena-type regularised-cone backreaction, so that delta S_D gains -Tr(G_1 delta P). This is the only route by which a dynamical identity can cancel the tip variation. appH L2882-2896 records that, with Theta the only field, no first-order regularised cone with the far field of the n = 1 solution exists. So this route needs the second field or the n_D/edge sector named there.
3. **(positive)** Relax H1: a non-Gaussian replica, where the Schwinger-Dyson contact terms at the tip (appH L3083-3087) could supply delta P. This needs the locality and large-N factorisation the SD paragraph says are missing.
4. **(constraint)** Decide which linear class in fluctuation space is the fixed-volume class (the matrix-space analogue of item 247's G-trace). Needed to quote any all-class statement correctly. It has no positive yield on its own.
5. **(bottom, no-go-type, not proposed next)** Extend the negative result of (c) to second order in eps or to non-invertible A_1. The only plausible outcome is the same no-go in a further class.

## Claim classification

| # | Claim | Class |
|---|---|---|
| C1 | The fixed-space class gives ln Z_n = ln Z_1, S_D = ln Z_1 and d_eps S_D = -1/2 Tr(G_1B) at P = 0, contradicting Tr rho_D^n = 1 for an unbranched cover. | established (exact; T1, T3) |
| C2 | With the n-copy normalisation, S_D = -Tr(G_1P) and d_eps S_D = Tr(G_1BG_1P), independent of the n-dependence of P~_n away from n = 1. | established within the replica continuation assumptions of appH L2776-2795 (T2) |
| C3 | Normalised all-B criteria: P = mu A_1^2 (traceless), mu A_1 (Tr(G_1B) = 0), 0 (all); N(N+1)/2 - 1 conditions. | established (T4) |
| C4 | No nonzero branch-supported P meets C3; in the class as written a branch-supported member exists iff Ran Pi_c lies in one eigenspace of A_1. Negative for the Jacobi chains. | established (T5) |
| C5 | Var_rho(H) = d_n^2 ln Tr rho^n at n = 1; scalar iff affine; never scalar in infinite dimension; the cone term gives Var = S. | established (T6, T8) |
| C6 | Non-scalar-ness of H_D^(0) in the fixed-state replica class. | conditional (faithful regulated density matrix carrying the cone term; product over sectors; or the BW/rotation flow of appH L3152 ff., which uses ass:dictionary and ass:lorentzian) |
| C7 | In the normalised class delta S_D = 0 is the single equation Tr(B G_1PG_1) = 0; at Lambda^2 order this is delta A_G(Sigma) = 0 along B. | established for the first half; the second half conditional on the appH L2823 heat-kernel identification |
| C8 | Which fluctuation-space class is fixed volume. | unresolved (not claimed) |
| C9 | delta S_D = 0 from the matrix dynamics. | unresolved (not claimed) |
| C10 | Scout section-0 items (i) and (iii) are misreadings; item (ii) is correct. | established by reading the record |

## Proposed changes

**File:** chapters/appH-microscopic-proofs.tex.

**Operation:** pure insertion (canonical `payload_kit.splice_before`). Nothing is deleted or replaced.

**Anchor:** the single line, unique in PRE and preceded by a CRLF blank line, at PRE L2370:

    \paragraph{The interface-deformed cone operator (model classification; not closure).}

The payload sits after the item-247 paragraph ("The fixed-volume condition on the counted tensor-block family"), which closes at L2368 with "Problem~B remains open and PROGRAMME CONDITIONAL.". This keeps the 246/247/251 stationarity cluster contiguous. All existing text is kept, including the recorded criterion/family/hyperplane. The new paragraph attributes those to "the class as written" rather than rewriting them; see the stale-passage list below.

Labels referenced: `ass:EE` (defined once, ch06 L71; verified with label_index.py and the kit's label guard). No new \label, no \cite, no bib change. The payload is ASCII, with no hard-coded numbers except the N(N+1)/2-1 count already in appH L2262.

```latex
\paragraph{Normalisation of the conical-contact class, the branch-supported tip operator and the non-scalar modular Hamiltonian (correction and sub-lemma; not closure).}
In the Gaussian conical-contact class of the paragraph on the Schwinger--Dyson insertion the
operator \(A_n=A_1+(\tfrac1n-n)P\) acts on the fluctuation space of \(n=1\) for every \(n\). At
\(P=0\) the class therefore gives \(\ln Z_n=\ln Z_1\), hence \(\operatorname{Tr}\rho_D^n=Z_1^{1-n}\),
\(S_D=\ln Z_1\) and \(\partial_\varepsilon S_D=-\tfrac12\operatorname{Tr}(G_1B)\), whereas a cover
without branch coupling consists of \(n\) uncoupled copies, with \(\ln Z_n=n\ln Z_1\) and \(S_D=0\)
for every deformation; the flat-cone term of the paragraph on the replica cone coefficient is
normalised in this way, relative to \(n\) times the heat trace at \(n=1\). With this
normalisation the operator of the cover is
\[
  \mathbb I_n\otimes(A_1+\varepsilon B)+\Bigl(\frac1n-n\Bigr)\tilde P_n ,
\]
with \(B\) on every sheet and \(\tilde P_n\) the contact operator. Let \(P\) be the continuation to
\(n=1\) of the partial trace of \(\tilde P_n\) over the sheets. Since \(\tfrac1n-n\) vanishes at
\(n=1\),
\[
  S_D=-\operatorname{Tr}(G_1P),\qquad
  \partial_\varepsilon S_D=\operatorname{Tr}(G_1BG_1P),
\]
exactly, whatever the dependence of \(\tilde P_n\) on \(n\) away from \(n=1\). The term
\(-\tfrac12\operatorname{Tr}(G_1B)=\partial_\varepsilon\ln Z_1\) of the class as written is
cancelled by the normalisation, and the whole response is the first variation of the tip
functional \(\operatorname{Tr}(A^{-1}P)\) at fixed \(P\). The hyperplane
\(2\operatorname{Tr}(G_1BG_1P)=\operatorname{Tr}(G_1B)\) of that paragraph, and the criterion
\(Y=\lambda\,\mathbb I\) and the family \(P=\tfrac12A_1(\mathbb I+\lambda A_1)\) recorded
above, are statements about the class as written. In the normalised class the response vanishes for every traceless symmetric
\(B\) if and only if \(P=\mu A_1^2\) for a scalar \(\mu\), again \(N(N+1)/2-1\) conditions; for
every symmetric \(B\) with \(\operatorname{Tr}(G_1B)=0\) if and only if \(P=\mu A_1\); and for
every symmetric \(B\) if and only if \(P=0\). Since \(A_1\) is invertible, no nonzero \(P\)
supported at the branch locus, \(P=\Pi_bP\Pi_b\) with \(\Pi_b\) the orthogonal projection onto
the modes at the locus and \(\Pi_c=\mathbb I-\Pi_b\neq0\), meets any of these conditions.

For the class as written, \(P=\tfrac12A_1(\mathbb I+\lambda A_1)\) satisfies \(\Pi_cP=0\) if and
only if \(\Pi_c(\mathbb I+\lambda A_1)=0\), that is, if and only if the range of \(\Pi_c\) lies in
one eigenspace of \(A_1\), with eigenvalue \(-1/\lambda\). For the Jacobi matrices of the
paragraph on the replica built from the matrix algebra, whose off-diagonal entries
\(-\lambda_m\lambda_{m+\ell}\) are nonzero, every proper support at the tip is coupled to its
complement. In the normalised reading for every \(A_1\), and in the reading as written whenever
\(A_1\) couples the support at the tip to its complement, as for these Jacobi matrices, the shape
fork recorded above is therefore resolved negatively: stationarity then holds on none of these
deformation classes, and \(\delta S_D=0\) is, in the normalised class, the single linear condition \(\operatorname{Tr}(B\,G_1PG_1)=0\) on the
deformation.

For a faithful density matrix with \(H_D=-\ln\rho_D\),
\[
  \partial_n^2\ln\operatorname{Tr}\rho_D^n\big|_{n=1}
  =\langle H_D^2\rangle-\langle H_D\rangle^2 ,
\]
so \(H_D^{(0)}\) is a multiple of the identity if and only if
\(\ln\operatorname{Tr}(\rho_D^{(0)})^n\) is affine in \(n\); on an infinite-dimensional Hilbert
space a density matrix is never a multiple of the identity. A term \(\kappa_D(\tfrac1n-n)\) in
\(\ln\operatorname{Tr}\rho_D^n\) contributes \(2\kappa_D\) to the variance and \(2\kappa_D\) to
\(S_D\). Hence, if the reduced state of one scalar component in the class of the paragraph on
the R\'enyi trace of the constant-\(\Theta\) state is a faithful density matrix whose
\(\ln\operatorname{Tr}\rho_D^n\) carries the flat-cone term at order \(\LUV^2\), the \(\LUV^2\)
term of the variance of its modular Hamiltonian equals the positive \(\LUV^2\) term of its
entropy, so for large \(\LUV\) that modular Hamiltonian is not a multiple of the identity, and
neither is \(H_D^{(0)}\) of a state that is a product over sectors containing that
component; the same follows from the modular flow being the rotation, which is not trivial on the
wedge algebra. Under these conditions the premise on non-scalar-ness in the codimension statement
above holds, conditional on Assumption~\ref{ass:EE} as stated there.

These statements are for finite \(N\), the Gaussian conical-contact class with \(P\) independent
of \(\varepsilon\), first order in \(\varepsilon\), the flat matrix measure and the
fixed-geometry replica, and, for the variance, faithful density matrices and the replicas
stated. They do not compute \(P\), do not identify which linear class of deformations of the
fluctuation space is the fixed-volume class, do not derive the condition
\(\operatorname{Tr}(B\,G_1PG_1)=0\) from the matrix dynamics, do not treat ghost-weighted sums
as entropies, and do not derive Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME
CONDITIONAL.
```

The authoritative bytes are `payload_src_r1.tex` (LF, sha1 b7c386aeb26c179b519084e716df676e81bdc9c6), converted by the kit to CRLF `payload_r1_crlf.tex`. The fenced block above is a copy; use the file.

**Stale passages elsewhere.** Recorded, not edited, per the smallest-text rule. Gatekeeper: see Special instructions.
- appH L3087: "which is nonzero for a generic block deformation B and vanishes only on the codimension-one hyperplane 2Tr(G_1BG_1P)=Tr(G_1B). In this class delta S_D=0 is a linear condition on the deformation, a linearised block equation together with a contact term at the tip".
  - The hyperplane is the class-as-written hyperplane. In the normalised class it is Tr(G_1BG_1P) = 0, and the "linearised block equation" part is the cancelled normalisation term.
  - The new paragraph attributes the hyperplane to "the class as written".
  - Optional in-place qualifier (if the gatekeeper prefers it, a replace_once of "vanishes only on the codimension-one hyperplane" with "vanishes, in the class as written, only on the codimension-one hyperplane"). I do not include it by default.
- appH L2254-2270 (item 246): the criterion Y and the family are exact for the class as written. The new paragraph records that.
- appH L3100: "c_n = -1/2 Tr(G_n B) returns the formula of that paragraph". This is correct for the class as written, and no change is needed.

## Verification scripts

All are in `proposals/252-b-stationarity-derivation/`. Run from the repository root.

| file | sha1 | what it checks |
|---|---|---|
| verify252.py | 1ac2450dd15b9c00fddaa5256aa30a60f0463b96 | T1-T8 (202 checks, 45 controls) |
| verify252_output.txt | 9f7973613a2833e7572c891e7cbf39b1607debc8 | the output of the run (deterministic, seed 252) |
| gen_payload_252.py | 09abb1a2a7f4db7632106e78ae920d0993ecb3d1 | PRE pin, kit guards and controls, survival and attribution guards, splice |
| payload_src_r1.tex | b7c386aeb26c179b519084e716df676e81bdc9c6 | the payload source (LF) |
| payload_r1_crlf.tex | f6383f678c7eaa2692e27ca652bd8475c6417bef | the payload as inserted (CRLF, 5,330 B, 71 CRLF) |
| appH-spliced.tex | 0391f63d259e2de800bea24c8eac30fcee4c1f3c | POST (1,409,074 B) |
| gen_output.txt, cert_252_output.txt | | the generator and certificate logs |

**Reproduction pack**

```
python proposals/252-b-stationarity-derivation/verify252.py
  -> last line: "checks 202, controls 45, failures 0"; exit 0; stdout sha1 9f7973613a2833e7572c891e7cbf39b1607debc8
python proposals/252-b-stationarity-derivation/gen_payload_252.py
  -> "PRE   sha1 fc20cb3a9474460171788328fc63ee75102df0d5  1403744 B"
     "payload guards: CLEAN" + 22 kit CTRL-FIRED lines (bom ... orphan-name)
     "CTRL backslash-survival FIRED", "CTRL attribution guard FIRED"
     "ANCHOR unique at PRE line 2370"
     "INS   sha1 f6383f678c7eaa2692e27ca652bd8475c6417bef  5330 B  71 CRLF"
     "POST  sha1 0391f63d259e2de800bea24c8eac30fcee4c1f3c  1409074 B  (= PRE + INS: True)"
     "POST payload lines 2370-2440, anchor moves to 2441"
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/252-b-stationarity-derivation/appH-spliced.tex --probe "Normalisation of the conical-contact class" --probe "tip functional"
  -> rc=[0,0,0,0]; undefined 0/0; multiply defined 0; Overfull hbox total 0, >2.0pt 0, max 0.000pt;
     593 pages; probes 1/1; throwaway git diff --check rc=0; trailing-space control FIRED; CERT PASS
```

**Key invariants for mechanical re-check**
- T1: the fixed-space finite difference equals Tr(GBGP) - 1/2 Tr(GB) (N = 2, 3, 5, 8).
- T2: the closed-form W_n equals the explicit integer cover (n = 2, 3, 4; three h(n)), and the response Tr(G_1BG_1P_a) is identical for all h(n). The fixed-space formula disagrees with it (control).
- T3: decoupled vacuum, |dS_D/de| < 1e-6, while -1/2 Tr(GB) is nonzero.
- T4: rank N(N+1)/2 - 1.
- T5: Jacobi residuals 0.28-0.32 > 0.
- T6: cone S = Var = 2 kappa.
- T7: kernel N(N+1)/2 - 2.

Parameter coverage and teeth:
- N in {2, ..., 12}; all proper supports k for N = 3, 5, 8, 12; three sheet n-dependences; integer n = 2, 3, 4 and non-integer n = 1.5.
- Positive controls: the decoupled-scalar complement A_bb (+) kappa I_c (the lemma's "if" direction), and the maximally mixed rho (the "scalar" direction).
- Counterexamples that must fail: invariant non-scalar complement; scalar coupled complement; mu A_1 on traceless B; mu A_1^2 on the Tr(G_1B) = 0 class; coupled vacuum (dS != 0); scalar H (full kernel).

Tool output is a check. The proofs are in sections (a)-(d).

## Decisions Taken

- **D1 (target choice within the edge).** The dispatch offered the stationarity derivation itself or its upstream H_D^(0) sub-step.
  - I took (i) S1's membership test, (ii) S3's non-scalar-ness and (iii) the normalisation they both depend on.
  - Reason: S1 and S3 are the scout's top-ranked, high-feasibility routes. Each yields a definite derivation-grade output, and the normalisation error would have corrupted any further work on the criterion.
  - Rejected: a direct dynamical derivation of Tr(B G_1PG_1) = 0. It is avenue 1 of the ranking, needs the G_A = G_T computation, and cannot honestly be finished in one package. Also rejected: S2/S4 (mechanism templates only; S4 also rests on the scout's misreading (iii)).
- **D2 (how to record the correction).** I add one attributing paragraph rather than rewriting L3087/L2254-2270. Reason: the smallest text, keeping the recorded statements, which are exact for the class as written. An optional qualifier for L3087 is offered to the gatekeeper.
- **D3 (scope of non-scalar-ness).** The argument is made per physical sector, conditional on a faithful regulated density matrix. This avoids ghost-weighted totals and the N_tot = 0 case, where the weighted Lambda^2 term vanishes. The BW/rotation route is mentioned only as the recorded flow of appH L3152 ff., with its premises inherited.
- **D4 (fixed-volume class in fluctuation space).** Left explicitly undetermined. All three natural classes give the same negative result for branch-supported P, so the conclusion does not depend on the choice.

## Milestone assessment

**Candidate M3 (trigger 3: an already-merged claim is wrong or materially misleading).** The merged conical-contact class assigns a nonzero entropy response to an unbranched cover. This contradicts the normalisation the manuscript uses for every other replica object (flat-cone subtraction, M_n, total insertion). Its recorded hyperplane, the all-B criterion Y = lambda I and the family P = 1/2 A_1(1 + lambda A_1) are artefacts of that normalisation when read as statements about Tr rho_D^n.
- The statements are exact for the class as defined. Whether this counts as M3 or as a scope clarification is the gatekeeper's call.
- No breakthrough is claimed. No critical-path step is derived.

## Status-label recommendation

Critical-path list re-derived from ch17 L691-710 and the ledger: A, B, C, D1, E, F, G-derived, N. No label change is recommended. Problem B remains Status OPEN, Priority CRITICAL PATH, Completion PROGRAMME CONDITIONAL. The payload's closer is the only status sentence, and it is scoped.

## Author decision needed

None.

## Remaining open step

delta S_D = 0 has still to be derived from the matrix dynamics on the fixed-volume tensor-block class. After this package that means:
1. Show that on-shell fixed-volume deformations satisfy Tr(B G_1 P G_1) = 0 in the normalised class. Equivalently, show that the first variation of the tip functional is cancelled by the dynamics, either through the matter (finite) part of the same functional or through a background-dependent P (avenue 2). In the Poisson-limit realisation this is G_A = G_T with m_T = 0 (appH L2850-2856).
2. Identify the fixed-volume class in fluctuation space.
3. Compute P, or at least its sheet partial trace, for the matrix state.
4. Supply the g^(0) -> g map beyond the conformal sector (item 249 H6), and discharge ass:emergent-op (Problem F). DERIVED status also needs Problem A.

## Special instructions for the gatekeeper

1. **Re-derive (a)** independently. With K_n = 1_n (x) A + g(n) P~_n, check that d_n[ln det K_n - n ln det A] at n = 1 equals g'(1) Tr(A^{-1} Tr_sheets P~_1). Then confirm the P = 0 limit (W_n = 0) against appH L2823's "- n Tr e^{-sO}|_1".
   - Decide whether the class as written is a mis-normalisation (M3) or a defined model whose scope needs the attribution sentence. Either way, the attribution sentence must stay.
2. Do not let the text assert that delta S_D = 0 is derived, that P is computed, or that any fluctuation-space class is the fixed-volume class.
3. The Jacobi-chain statement uses the n = 1 constant-Theta realisation (lambda_m^2 = 2 theta (m+1)) only as an instance of an A_1 that couples tip to complement. It is not a claim that A_1 of the conical-contact class is that chain.
4. Non-scalar-ness is conditional (faithful regulated density matrix; product over sectors; or the BW/rotation flow with the premises of appH L3152 ff., which use ass:dictionary and ass:lorentzian). Check that the payload does not read it as unconditional.
5. Off-default suggestions:
   - Re-run T2 with your own sheet structure (e.g. a circulant P~_n with analytic eigenvalues).
   - Re-run T5 with a non-coordinate Pi_b (a random orthogonal projection). The lemma is stated for orthogonal projections.
   - Check the scout misreading (iii) against ledger ## 247.
6. The optional L3087 qualifier is not in the payload. If you require it, it is a one-phrase replace_once at a unique anchor ("vanishes only on the codimension-one hyperplane", which occurs once; verify).
