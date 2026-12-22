# Proposal 265-b-nonconstant-theta, round 1

## Result

This package drops the constant-block hypothesis (K4 of item 255, H3 of item 256). In the Poisson limit, on the Euclidean section with eta = delta, it derives four things.

1. **A covariant form of the item-256 Ricci identity (I2). It is exact and holds off shell.** Take any closed nondegenerate omega = Theta^{-1} and any point. Use G = omega^T omega (so G^{-1} = Theta Theta^T), rho = |Pf omega|, the tree current J^nu = rho^{-1} d_mu(rho G^{mu nu}), and the coframe torsion T of the paragraph on the connection-sector term X as a torsion invariant (T^A_{mu nu} = -d_A omega_{mu nu}). Then

       R_{mu nu} = sym[ -nabla_mu nabla_nu ln rho + Tq_{mu nu} + T_{mu nu lambda} J^lambda - omega_{mu alpha} d_alpha( omega_{beta nu} J^beta ) ],
       Tq_{mu nu} = sym[ 1/4 T_{mu ab} T_nu^{ab} - 1/2 T_{ab mu} T^{ab}_nu - 1/2 T_{a mu b} T^b_nu^a - T_mu^{ab} T_{a nu b} ].

   The proof is a deterministic computer-algebra argument. O(4) covariance and scaling reduce omega(p) to block(theta1, 1). The residual has the form L(j2) + Q(j1). It vanishes over the field Q(theta1) on 80 spanning linear directions, on 40 spanning quadratic directions and on all 780 pair sums. Counterexample tests confirm that altered coefficients fail. At first order about the constant block the identity reduces exactly to (I2) (appH L2717-2719).

2. **The tree-level equation in Einstein form.** Where J = 0 on an open set,

       R_{mu nu} - 1/2 G R = S_{mu nu},
       S = -nabla nabla ln rho + 1/2 G Box ln rho + Tq - 1/2 G tr Tq,

   and S is conserved by the contracted Bianchi identity. So in this class the tree-level (Yang-Mills) equation is *derived* to be the Einstein equation of G with a source built from rho and the torsion. On shell, S does not vanish in general.

3. **Small balls about nonconstant backgrounds: the cover-side LUV^2 response on fixed-volume, non-conformal tensor-block variations.** Assume the background solves the tree-level equation near p. Take a hypersurface Pi through p whose background extrinsic curvature vanishes at p, and geodesic balls in Pi.
   - The first-order fixed-volume area change is (4pi/15) l^4 delta[Ein(n,n)](p) + O(l^6).
   - On delta-rho = 0 directions that solve the linearised tree-level equation near p, this equals (4pi/15) l^4 delta[S(n,n)](p).
   - Every term of that change carries a background factor V, nabla V or T. At the constant block it is zero, which recovers item 256.
   - It is **nonzero in general**. This was checked in 54 off-default cases: isotropic and anisotropic, three gradient scales, minimum |delta R_Pi| = 0.148. The 18 constant-block controls are at or below 3.5e-14.
   - Over all such hypersurfaces through all points, the l^4 changes vanish if and only if delta S = 0. The linearised tree-level equation does not imply delta S = 0.

4. **Entropy reading (conditional).** Assume item 257's local expansion holds for this background and the proper-time limits are constant. Then the first-order fixed-volume change of the LUV^2 term on these balls is c_A (4pi/15) l^4 delta[S(n,n)](p).
   - About nonconstant tree-level backgrounds, the LUV^2 term is therefore **not stationary** on the tensor-block directions that solve the linearised equation.
   - The size of this departure from stationarity has the form of a first-order energy density at p, weighted by (4pi/15) l^4. That weight is the integral of (l^2 - r^2)/(2l) over a flat ball.
   - For delta S_D to be stationary, the other terms of delta S_D (the state or bulk part) must supply minus this amount. They are not computed here.

**Net.** The package gives one positive sub-lemma of derivation grade: about every background in the class, the matrix dynamics fix the geometric side of the fixed-volume tensor-block response, as an Einstein equation with a derived torsion source. It also gives a bounded obstruction: away from the constant block, the LUV^2 area term alone is not stationary. Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. Nothing is closed.

## Target and status

- **Problem.** Problem B, appH `sec:status-B`, live L2199-2234, PRE sha1 54c307bed6c549dda45b5718a149a777c1bd5cb4.
- **Ledger label** (L2203-2205): **Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.** The ledger reads: "The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **Original target, the missing step** (L2225-2234). Derive delta S_D = 0 from the microscopic dynamics for the allowed fixed-volume variations. Establish the area contribution and its relation to the emergent metric without presupposing that metric or the Chapter 5 split.
- **Exact criterion** (L2236-2262). delta S_D = 0 is exactly the extra condition delta <H_D^(0)> = 0. Conditional on ass:EE, the allowed class is a codimension-one subspace.
- **Chapter 17.**
  - L663-664: "Problem B: derive the fixed-volume tensor-block stationarity from the microscopic action, not only for conformal variations."
  - L704-707: B is a lemma only when ass:EE is no longer an assumption, the fixed-volume variations include the non-conformal tensor block, and the derivation does not invoke ass:dictionary.
  - L671-676: a derivation that still invokes ass:dictionary is DERIVED only after Problem A is.
  - No discrepancy between appH and ch17 was found.
- **Dependencies.**
  - F: the coefficient c_A and G_eff.
  - A: ass:dictionary, which supplies the chart regions.
  - E: ass:lorentzian.
  - ass:emergent-op.
  - ass:EE.
- **Edge.** `B.stationarity-nonconstant-theta-ww-dagger-phi-j` (frontier `recommended_next_target_post264`, rank 10). It relaxes K4 / H3 and is cover side only.
- **Classification of this package.** PROGRAMME CONDITIONAL sub-lemma plus a bounded obstruction. The identity and the Einstein form are established within the class; the entropy reading is conditional.

## Source reading

Digest plus targeted reads; this was **not** a full scan.

- `make_digest.py --check` printed DIGEST CURRENT. On this dirty tree that check proves nothing about freshness, so I re-hashed the pins live: appH 54c307bed6c549dda45b5718a149a777c1bd5cb4 (1,511,349 B) and bib 750790b3ac8285856d8625a875338139dc0f3a64 (44,451 B).
- Read in full:
  - appH L2199-2915: the B entry, the missing step, the exact criterion, and the item 251-258 paragraphs. These include the A(w) identity (L2519-2601), the exact-twist response (L2603-2704), the small balls / (I2) paragraph (L2705-2805) and the locality paragraph (L2806-2911).
  - ledger ## 252-264: claim lines for all; ## 254-256 in full.
  - frontier key `recommended_next_target_post264`.
  - ch17 L650-712.
  - appH L4210-4232: Moser variables (J, rho, vartheta, the numerical scalar identity).
  - appH L7068-7069: torsion definitions.
  - appH L4067-4080 and L4191: Weitzenboeck identities and the coframe.
- `scripts/label_index.py` was run for every label used.
- The latest scout report, `reports/sme-scout-20261222-0443.md`, was grepped for torsion and Steinacker leads only.
- No file was unreadable.

## Research and reasoning

### R0. Route decision: why small balls, on the cover side
The w-cover (ww^dagger = Phi(J)) realises the whole-plane wedge Sigma: the plane r = 0, on which Theta^{34} is constant.

- Item 255 proved that the first-order LUV^2 response there is the symplectic flux. That response is kinematic and belongs to class K1-K6.
- Consider a nonconstant radial background Theta^{12} = 1/F(r^2) with Theta^{34} constant. G^{-1} = Theta Theta^T is block diagonal, so the induced metric on Sigma depends only on Theta^{34}, and A_G(Sigma) does not change.
- So the whole-plane cover carries no new stationarity datum away from the constant block. That is K2; re-running it is excluded.

The non-kinematic content sits on closed entangling surfaces.

- There, item 257's frozen-tangent-cone result already gives the LUV^2 term as the area coefficient times A_G(dD) "for every smooth bounded D and every regular background" (appH L2846), under H_loc and H_Lambda.
- The cover-side response for nonconstant Theta is therefore c_A delta A_G(dD).
- What remained missing was its fixed-volume first variation about a nonconstant background. That needs a covariant version of (I2), which is H3.

See Decisions Taken, D1.

### R1. Conventions, matched to the manuscript
- **Symplectic data.**
  - omega is closed and Theta = omega^{-1}, with Theta^{mu a} omega_{a nu} = delta.
  - G^{mu nu} = Theta^{a mu} Theta^{a nu} and G = omega^T omega. Then delta G = -(F omega + omega F), as in item 256.
  - tau = Theta-bar^{ab} F_{ab} = -2 delta rho / rho-bar.
  - rho = |Pf omega| = 1/|Pf Theta| (L7069).
  - J^nu = rho^{-1} d_mu(rho G^{mu nu}) = Theta^{mu a} d_a Theta^{mu nu} (L4211).
- **Coframe and torsion** (L7069).
  - The coframe is e^A_mu = omega_{mu A}.
  - Its torsion is T^A_{mu nu} = d_mu e^A_nu - d_nu e^A_mu. Because omega is closed, this equals -d_A omega_{mu nu}.
  - T_{lambda mu nu} = omega_{lambda A} T^A_{mu nu}. This equals G_{lambda kappa} Theta^{A kappa} T^A_{mu nu}, since G Theta^T = omega.
- **Convention checks.**
  - The manuscript's numerical scalar identity of the Moser paragraph (L4227) is reproduced at random on-shell jets to 8e-14 (`fit_ricci.py`).
  - The trace vector of T equals V = d ln rho (`fit_ricci2.py`), as L4199 states.

### R2. Finding the identity
1. A least-squares fit of the Ricci tensor at random jets, on a basis of symmetric tensors, gave relative residual 2e-15 with the clean coefficients above. The fits are `fit_ricci2.py` (on shell, 30 jets) and `fit_offshell.py` (off shell, 40 jets). One redundancy among the fitted structures: T_{a mu b} T^a_nu^b equals T_{ab mu} T^{ab}_nu, because T is antisymmetric in its last pair.
2. The identity was then checked in exact rational arithmetic at 10 random off-shell rational jets (`verify_identity_exact.py`). The residual is exactly 0, with Ricci entries as large as 5.7e4.
3. It was then proved, as described in R3.

### R3. Proof by deterministic computer algebra
(i) **O(4) covariance.**
- Every term is a tensor under constant linear chart changes, except where delta is contracted: G^{-1} = Theta delta Theta^T and omega_{mu a} delta^{ab} d_b.
- A constant O(4) rotation acting on the chart and the matrix index together preserves delta, so every term is O(4)-covariant. Orientation enters only through |Pf|.
- Every real antisymmetric invertible omega(p) is O(4)-conjugate to block(-1/theta1, -1/theta2) with theta1, theta2 > 0.

(ii) **Scaling** omega -> c omega.
- Under this map G -> c^2 G, Theta -> Theta/c, rho -> c^2 rho and J -> c^{-2} J. The torsion T^lambda_{mu nu} is unchanged and T_{lambda mu nu} -> c^2 T.
- The Ricci tensor is unchanged, and so is every right-hand-side term:
  - -nabla nabla ln rho is unchanged.
  - Each TT term is unchanged.
  - T_{mu nu lambda} J^lambda picks up c^2 c^{-2} = 1.
  - omega d(omega J) picks up c c c^{-2} = 1.
- So we may set theta2 = 1.

(iii) **Structure of the residual.**
- At p, the Ricci tensor and every right-hand-side term carry exactly two derivatives.
- The residual is therefore Delta = L(j2) + Q(j1), with no constant term and no j1 j2 cross term:
  - j1 = d omega(p), spanned by 40 directions (degree-2 varpi monomials);
  - j2 = dd omega(p), spanned by 80 directions (degree-3 varpi monomials);
  - L is linear and Q is a quadratic form, with coefficients in Q(theta1).

(iv) **Exact evaluation over Q(theta1)** (sympy `QQ.frac_field`).
- L(e_k) = 0 for all 80 k.
- Q(e_i) = 0 for all 40 i.
- Q(e_i + e_j) = 0 for all 780 pairs i < j.
- Hence L = 0, and Q = 0 by polarisation, for every theta1 > 0.

**Counterexample tests.**
- Weight 1/3 instead of 1/4 on T1: the residual is -1/6 at a sample.
- Sign + instead of - on the omega-dJ term: also fails.

**Tier.** Established, as a computer-assisted proof. The remaining trust base is the correctness of the jet code (`jet2.py`, `identity_core.py`). The float least-squares fit and the exact random-jet runs cross-check it, but they use the same jet library. The gatekeeper may want an independent implementation, or an analytic teleparallel derivation.

### R4. The linearisation is (I2)
About constant omega-bar, T and J are of first order. To first order:
- Tq and the T J term drop out.
- -nabla nabla ln rho becomes -d d(delta rho / rho) = 1/2 d d tau.
- -sym omega d(omega J) becomes -1/2(omega-bar_{mu a} d_a J_nu + (mu <-> nu)), with J_nu = omega-bar_{a nu} J^a.

This is exactly appH L2717-2719. The new identity is therefore the all-order covariant version of (I2), which answers review-256-r2 relaxation (2) (H3).

### R5. Einstein form
**Derivation.**
- The trace of the identity is R = -Box ln rho + tr Tq + tr(J-terms), and Ein = Ric - 1/2 G R.
- Where J = 0 on an open set, dJ = 0 there as well, and Ein = S as displayed.
- The contracted Bianchi identity then gives nabla^mu S_{mu nu} = 0.

**Check** (`check_einstein_onshell.py`).
- The relative residual is 4e-11 at 12 on-shell jets.
- Two counterexample tests fail at order 0.1-0.7.
- The minimum over jets of max|Ein| is 10.2, so S is not zero on shell.

**Published analogue.** Steinacker, JHEP 04 (2020) 111, arXiv:2002.02742, Sec. 5.5, eqs. (5.69)-(5.73); I read the body, PDF pp. 25-26.
- Setting: the IKKT frame on a cosmological quantum space-time, with a mass term and hs-valued fields.
- There the vacuum Ricci tensor is written through the torsion and rho, and put in the form G_{mu nu} = 8 pi T_{mu nu} with a torsion energy-momentum tensor.

**Differences.**
- The background class: a covariant quantum space-time there, the four-coordinate Poisson class here.
- The mass term and the hs sector.
- The identity here holds off shell, with explicit J-terms whose linearisation is (I2).

Nothing is imported; the identity is derived independently here.

### R6. Small balls about nonconstant backgrounds
**Fixed-volume area expansion.**
- Gray's expansions for small geodesic balls in a 3-manifold are nonlinear and hold about any background: V = 4/3 pi l^3 (1 - R l^2/30 + ...) and A = 4 pi l^2 (1 - R l^2/18 + ...).
- So about any smooth 3-metric the fixed-volume area is A_0(V) - (2pi/15) l^4 R_Pi(p) + O(l^6).
- Its first variation is -(2pi/15) l^4 delta R_Pi(p) + O(l^6).
- `check_ball_constants.py` recovers this coefficient on the round 3-sphere and rejects -(pi/15).

**Gauss equation.**
- R_Pi = -2 Ein(n,n) + K^2 - K_ij K^ij.
- If K-bar(p) = 0, the extrinsic terms have no first-order part at p.
- Hence delta A|_V = (4pi/15) l^4 delta[Ein(n,n)](p) + O(l^6).

**The source term.**
- The identity holds for every configuration, so delta[Ein(n,n)] = delta[S(n,n)] + delta[Jterms(n,n)].
- The last term vanishes at p when J-bar = dJ-bar = 0 and delta J = d delta J = 0 there:
  - every term of Jterms is linear in J or dJ;
  - the delta-n contribution multiplies background Jterms, which vanish at p.

**On delta rho = 0 near p.**
- delta(nabla nabla ln rho) = -delta Gamma V-bar.
- Every other term of delta S carries V-bar, nabla-bar V-bar or T-bar.
- At the constant block V-bar = T-bar = 0, so delta S = 0 and item 256 is recovered.

**Numerical check** (`variation3.py`).
- Backgrounds: exact rational on-shell two-jets with K(p) = 0 for the slice x^2 = 0.
- Directions: computed in floating point, in the null space of the 35 jet constraints (delta J and d delta J at p; delta rho to second order at p).
- Coverage: seeds 5, 8, 21; anisotropic and isotropic theta; gradient scales s in {1/10, 1/2, 1}; three directions each.
- Result: in all 54 nonconstant cases delta R_Pi(p) = -2 delta Ein(n,n)(p) to relative 1.2e-14, and min |delta R_Pi| = 0.148.
- Controls: all 18 constant-block controls are at or below 3.5e-14. The exact-rational constant-block control `exact_example.py` gives exactly 0.

**All hypersurfaces.** Ein(n,n) for every unit n determines the symmetric tensor Ein. So vanishing on all such hypersurfaces is equivalent to delta S = 0.

**Gradient-expansion reading.**
- On delta rho = 0, every term of delta S has one of two forms:
  - a background first derivative times a perturbation first derivative; or
  - a background second derivative, or a squared background first derivative, times the perturbation value.
- Suppose the background varies on a scale L and the perturbation on a scale lambda. Then delta S is O(1/(L lambda)), against the O(1/lambda^2) terms that the linearised tree-level equation cancels.
- So the first correction to the item-256 equivalence enters at relative order lambda/L, and it is not zero.

### R7. Entropy reading, and what it means for the missing step
Item 257 (frozen tangent cone, every regular background, under H_loc and constant H_Lambda) gives S_D|_{LUV^2} = c_A A_G(dD), with c_A = sum w tr I LUV^2 / (48 pi). Therefore delta S_D|_{LUV^2, V} = c_A (4pi/15) l^4 delta S(n,n)(p) + O(l^6).

Since (4pi/15) l^4 = int_ball (l^2 - r^2)/(2l) d^3x (checked in `check_ball_constants.py`), this departure from stationarity has exactly the form of a first-order energy density at p with the ball weight. The area term behaves as it would in an entanglement-equilibrium balance in which S, the source of G derived from the matrix dynamics, plays the part of matter.

**Positive content.**
- At tree level, the matrix dynamics fix the geometric side of the missing step about every background.
- The missing ingredient is now located precisely: a state (bulk) contribution to delta S_D on small balls equal to -c_A (4pi/15) l^4 delta S(n,n)(p).

**Not supplied.**
- S is not identified with the stress tensor of a field theory whose modular Hamiltonian is known.
- The state term is not computed.
- Its coefficient is not matched against c_A; that is F-gated.

No Jacobson equilibrium is assumed. The energy-density form is a statement about the weight, not an input.

### Literature checked
- **Steinacker, arXiv:2002.02742 / JHEP 04 (2020) 111.** Read in the body: title page, abstract, table of contents, and Sec. 5.5 on pp. 25-26 (eqs. 5.58-5.73). `citecheck` on a scratchpad copy of the bib returned VERIFIED (doi ok; arxiv ok).
- **Gray's small-ball expansions.** Not cited in the payload; item 256 already uses the expansion without a citation. The coefficients are machine-checked here.
- **Fredenhagen-Steinacker, arXiv:2101.07297.** Surfaced by the search but not read, and not cited.

## Claim classification

| # | Claim | Tier |
|---|---|---|
| C1 | Off-shell identity Ric = sym[-nabla nabla ln rho + Tq + T J - omega d(omega J)] for every closed nondegenerate omega (Euclidean, eta = delta) | established: computer-assisted proof over Q(theta1) after the O(4) + scaling reduction; also exact at 10 random jets |
| C2 | The linearisation reproduces (I2) | established |
| C3 | On an open set with J = 0: Ein = S and nabla.S = 0; S is nonzero in general | established (from C1 + Bianchi); the nonvanishing is numerical, at sampled on-shell jets |
| C4 | delta A\|_V = (4pi/15) l^4 delta Ein(n,n)(p) + O(l^6) for geodesic balls in hypersurfaces with K-bar(p) = 0 | established (Gray + Gauss) |
| C5 | On delta rho = 0, on the linearised shell, with the background on shell: the bracket is delta S(n,n)(p), each term has a background factor, it is zero at the constant block and nonzero in general, and vanishing on all hypersurfaces is equivalent to delta S = 0 | structure established; nonvanishing numerical (54 cases, float directions, exact backgrounds) |
| C6 | LUV^2 entropy change = c_A (4pi/15) l^4 delta S(n,n)(p); not stationary about nonconstant tree solutions | conditional: item-257 local expansion for nonconstant backgrounds, constant proper-time limits, ass:dictionary, ass:emergent-op, ass:lorentzian (time-slice reading) |
| C7 | Stationarity requires a compensating state term of the ball-weighted energy-density form | conditional on C6; the state term itself is unresolved |
| C8 | The whole-plane w-cover carries no new datum for a nonconstant radial Theta^{12} | established for A_G(Sigma); used only to justify the route, not in the payload |

## Proposed changes

### chapters/appH-microscopic-proofs.tex
**Insertion only.** No existing sentence is replaced or removed.

- **Anchor.** `\paragraph{The interface-deformed cone operator (model classification; not closure).}` occurs exactly once, at PRE line 3561.
- **Placement.** Immediately before the anchor, that is after the blank line that ends the item-264 paragraph and so directly after the item 257-264 run of Problem B paragraphs.
- **Payload file.** `payload_r1_crlf.tex`: sha1 ee503efa6606295e675bd313c415d79859615a13, 8,442 B, 92 CRLF.
- **Source.** `payload_src_r1.tex` (LF), reproduced verbatim below.

```latex
\paragraph{The fixed-volume area change about nonconstant backgrounds: the Einstein tensor of \(G\) and the torsion source (derivation within the class; bounded obstruction; not closure).}
The small-ball statements of the paragraphs on small balls in a reflection plane and on locality of the \(\LUV^2\)
term are first order about the constant block. Keep the Poisson limit, the Euclidean section with \(\eta=\delta\), four
matrix coordinates, a closed nondegenerate \(\omega=\Theta^{-1}\), \(G=\omega^{\mathrm T}\omega\), so that
\(G^{-1}=\Theta\Theta^{\mathrm T}\), \(\rho=\lvert\operatorname{Pf}\omega\rvert\), \(V_\mu=\partial_\mu\ln\rho\), the
tree-level current \(\mathfrak J^\nu=\rho^{-1}\partial_\mu(\rho G^{\mu\nu})\) of the paragraph on Moser variables below, and
the coframe \(e^A{}_\mu=\omega_{\mu A}\) with the torsion \(T_{\lambda\mu\nu}\) of the paragraph on the
connection-sector term \(X\) as a torsion invariant in Section~\ref{sec:status-F}, for which \(T^A{}_{\mu\nu}=-\partial_A\omega_{\mu\nu}\) since
\(\omega\) is closed. Indices of \(T\) are raised with \(G\), and the repeated index \(\alpha\) in
\(\omega_{\mu\alpha}\partial_\alpha\) is summed with \(\delta\), as for the matrix index. For every such \(\omega\), at
every point and with no field equation imposed, the Ricci tensor of \(G\) is the symmetric part of
\[
  -\nabla_\mu\nabla_\nu\ln\rho+\mathfrak T_{\mu\nu}+T_{\mu\nu\lambda}\mathfrak J^\lambda
  -\omega_{\mu\alpha}\,\partial_\alpha\bigl(\omega_{\beta\nu}\mathfrak J^\beta\bigr),
\]
where \(\mathfrak T_{\mu\nu}\) is the symmetric part of
\[
  \tfrac14T_{\mu\alpha\beta}T_\nu{}^{\alpha\beta}-\tfrac12T_{\alpha\beta\mu}T^{\alpha\beta}{}_\nu
  -\tfrac12T_{\alpha\mu\beta}T^{\beta}{}_\nu{}^{\alpha}-T_\mu{}^{\alpha\beta}T_{\alpha\nu\beta} .
\]
At a point both sides are affine in the second derivatives of \(\omega\) and quadratic in its first derivatives, with
coefficients rational in the value of \(\omega\). Every term is covariant under a constant rotation of
\(\mathrm O(4)\) that acts on the chart and the matrix index together, and invariant under \(\omega\mapsto c\,\omega\)
for a constant \(c\), so the value of \(\omega\) may be taken in block form with \(\theta_2=1\). In exact arithmetic
over the rational functions of \(\theta_1\) the identity then holds on 80 directions that span the second
derivatives, on 40 directions that span the first derivatives and on the 780 sums of two of them, which proves it
(computer algebra); with \(\tfrac13\) in place of \(\tfrac14\), or with the sign of the last term reversed, it fails.
About the constant block \(T\) and \(\mathfrak J\) are of first order, so \(\mathfrak T\) and the term in
\(T\mathfrak J\) are of second order, \(-\nabla_\mu\nabla_\nu\ln\rho\) becomes
\(\tfrac12\partial_\mu\partial_\nu\tau\), and the identity reduces to the linearised Ricci tensor of the paragraph on
small balls in a reflection plane. For the frame of the IKKT model on a cosmological quantum space-time, an analogous
expression of the Ricci tensor through the torsion on the shell, written as Einstein equations with an
energy-momentum tensor quadratic in the torsion, is Equations~(5.69)--(5.73) of~\cite{Steinacker2020torsion}; the
identity above is for the Poisson limit of the coordinate matrices of Equation~\eqref{eq:Smatrix} and holds off the
shell.

\emph{Einstein form.} Where \(\mathfrak J=0\) on an open set, the identity and its trace give
\[
  R_{\mu\nu}-\tfrac12G_{\mu\nu}R=\mathfrak S_{\mu\nu},\qquad
  \mathfrak S_{\mu\nu}=-\nabla_\mu\nabla_\nu\ln\rho+\tfrac12G_{\mu\nu}\Box_G\ln\rho+\mathfrak T_{\mu\nu}
  -\tfrac12G_{\mu\nu}G^{\alpha\beta}\mathfrak T_{\alpha\beta},
\]
and \(\nabla^\mu\mathfrak S_{\mu\nu}=0\) there by the contracted Bianchi identity. The tree-level equation of the
Yang--Mills term is therefore the Einstein equation of \(G\) with the source \(\mathfrak S\), built from \(\rho\) and
the torsion. It gives Ricci flatness to first order about the constant block on \(\delta\rho=0\), where
\(\mathfrak S\) has no first-order part, and not in general: at random two-jets with
\(\mathfrak J=\partial\mathfrak J=0\) at a point, \(\mathfrak S\) does not vanish there.

\emph{Small balls.} Let \(\bar\omega\) solve the tree-level equation near \(p\), let \(\Pi\) be a hypersurface through
\(p\) whose extrinsic curvature for \(\bar G\) vanishes at \(p\), for example the one swept by the geodesics of
\(\bar G\) tangent to it at \(p\), with unit normal \(n\), and let \(D\subset\Pi\) be a geodesic ball of radius \(\ell\)
about \(p\). The expansions of the volume and the area of small geodesic balls of a three-metric hold about every smooth
background, so at first order the area change at fixed volume is
\(-\tfrac{2\pi}{15}\ell^4\delta R_\Pi(p)+O(\ell^6)\), and by the Gauss equation, whose extrinsic terms are quadratic and
have no first-order part at \(p\),
\[
  \delta A_G(\partial D)\big|_V=\frac{4\pi}{15}\,\ell^4\,
  \delta\bigl[(R_{\mu\nu}-\tfrac12G_{\mu\nu}R)\,n^\mu n^\nu\bigr](p)+O(\ell^6).
\]
On the directions with \(\delta\rho=0\) that solve the linearised tree-level equation near \(p\) the bracket is
\(\delta[\mathfrak S_{\mu\nu}n^\mu n^\nu](p)\). There \(\delta(\nabla_\mu\nabla_\nu\ln\rho)\) is
\(-\delta\Gamma^\lambda_{\mu\nu}V_\lambda\), so every term of the change carries a factor \(V\), \(\nabla V\) or
\(T\) of the background: it vanishes at the constant block, where the statement of the paragraph on small balls in a
reflection plane is recovered, and it does not vanish in general. At exact rational two-jets of \(\bar\omega\) with
\(\mathfrak J=\partial\mathfrak J=0\) at \(p\) and with zero extrinsic curvature of the slice \(x^2=0\) at \(p\), on
first-order directions computed in floating point with \(\delta\rho\) vanishing to second order and \(\delta\mathfrak J\) to first order at
\(p\), the curvature \(\delta R_\Pi(p)\) of the slice equals \(-2\,\delta[\mathfrak S_{\mu\nu}n^\mu n^\nu](p)\) and
is not zero, while it vanishes for the constant block. Over all such hypersurfaces through all points, the
fixed-volume area changes at order \(\ell^4\) therefore vanish on these directions if and only if
\(\delta\mathfrak S=0\), which the linearised tree-level equation does not imply.

\emph{Entropy.} With the local expansion of the paragraph on locality of the \(\LUV^2\) term for this background and
constant proper-time limits, the \(\LUV^2\) term of \(S_D\) is the coefficient of \(A_G(\partial D)\) recorded there
times \(A_G(\partial D)\), and its first-order change at fixed volume on these balls is that coefficient times
\(\tfrac{4\pi}{15}\ell^4\,\delta[\mathfrak S_{\mu\nu}n^\mu n^\nu](p)\). About a nonconstant solution of the tree-level
equation the \(\LUV^2\) term is therefore not stationary on the directions with \(\delta\rho=0\) that solve the
linearised equation. Its change has the form of a first-order energy density at \(p\) weighted by
\(\tfrac{4\pi}{15}\ell^4\), the integral of \((\ell^2-r^2)/(2\ell)\) over a flat ball of radius \(\ell\).
Stationarity of \(\delta S_D\) on these directions requires the other terms of \(\delta S_D\) to supply minus that
change at order \(\ell^4\); no such term is computed here.

These statements are for the Poisson limit, the Euclidean section with \(\eta=\delta\), four matrix coordinates, the
Yang--Mills term for the tree-level equation, backgrounds that solve it near \(p\), first order about them, geodesic
balls in hypersurfaces with vanishing extrinsic curvature at \(p\) to order \(\ell^4\), and, for the entropy, the local
expansion and the proper-time limits stated. The balls are regions of the chart of the Poisson limit, which uses
Assumption~\ref{ass:dictionary}; their identification with the diamonds of Assumption~\ref{ass:EE}, like that of \(G\)
with the emergent metric, uses Assumption~\ref{ass:emergent-op}, and the reading of \(\Pi\) as a time slice uses
Assumption~\ref{ass:lorentzian}. They do not prove the local expansion about nonconstant backgrounds, do not compute a
term of the state, the cover \(w\) for nonconstant \(\Theta\) or a bounded-region subsystem of the matrix algebra for
nonconstant \(\Theta\), and do not treat the Lorentzian signature, the order-\(\LUV\), logarithmic and finite terms or
second order; they do not derive Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.
```

**Labels referenced.** Each was checked with `scripts/label_index.py` and is defined exactly once:

| Label | Defined at |
|---|---|
| `sec:status-F` | appH L6262 |
| `eq:Smatrix` | ch03 L143 |
| `ass:dictionary` | ch03 L346 |
| `ass:EE` | ch06 L71 |
| `ass:emergent-op` | ch08 L288 |
| `ass:lorentzian` | ch04 L328 |

**New labels and citations.** No new labels. One new citation key, `Steinacker2020torsion`.

**Cross-references by paragraph title.**

| Title | Line | Note |
|---|---|---|
| small balls in a reflection plane | L2705 | |
| locality of the \(\LUV^2\) term | L2806 | |
| Moser variables | L4210 | marked "below", because it is a forward reference |
| connection-sector term X as a torsion invariant | L7068 | located through `Section~\ref{sec:status-F}` |

**Stale passages elsewhere: none.**
- The scope sentences of items 255, 256 and 257 (L2694-2704, L2795-2805, L2894-2910) say that nonconstant backgrounds are not treated *by those paragraphs*. That remains true, and they are not edited.
- No existing sentence changes tier.
- No definition, assumption, scope statement or status passage is changed, so the 3(c) full scan is not triggered.

### bib/namcg.bib
Append one entry with the kit's `append_bib`, which adds one blank line before it. The file is `bib_payload_r1_crlf.bib`: sha1 7624cb67612750c009a202488bdcd1dcb3239f39, 413 B.

```bibtex
@article{Steinacker2020torsion,
  author  = {Steinacker, Harold C.},
  title   = {Higher-spin gravity and torsion on quantized space-time in matrix models},
  journal = {Journal of High Energy Physics},
  volume  = {2020},
  number  = {4},
  pages   = {111},
  year    = {2020},
  doi     = {10.1007/JHEP04(2020)111},
  eprint  = {2002.02742},
  archivePrefix = {arXiv},
  primaryClass  = {hep-th}
}
```

`python scripts/citecheck.py <scratchpad copy of the bib with the entry appended> Steinacker2020torsion` returned `Steinacker2020torsion        VERIFIED       doi ok; arxiv ok`. The repository bib was not touched.

## Verification scripts

All scripts are in `proposals/265-b-nonconstant-theta/` and run from that folder unless noted. Each run took under 10 minutes and was run under a Bash timeout.

| Script | What it checks | Expected invariant output |
|---|---|---|
| `jet2.py`, `onshell2.py`, `identity_core.py` | Library: truncated-Taylor jet arithmetic (float / Fraction / sympy field), random on-shell jets (J(0) = dJ(0) = 0), the residual Ric - RHS | library, no output |
| `prove_identity_field.py L`; `Q 0 6`; `Q 6 13`; `Q 13 21`; `Q 21 40`; `teeth` | Proof of C1 over Q(theta1) | `L: 80 ... nonzero residuals: 0`. The four Q chunks cover 225 + 217 + 188 + 190 = 820 evaluations (40 single directions + 780 pair sums), all with `nonzero residuals: 0`. `TEETH T1 weight 1/3: nonzero entries 2 \| omega-dJ weight +1: nonzero entries 2`. Saved in `prove_identity_field_out.txt`. |
| `verify_identity_exact.py 10` | C1 at 10 random rational off-shell jets, in Fractions | `max\|Ric - RHS\| = 0` for seeds 1000-1009 (`verify_identity_exact_out.txt`) |
| `fit_ricci.py` | Convention check against the Moser scalar identity; exploratory near-fit with dilaton and axion terms | `scalar identity rel err max` about 8e-14 |
| `fit_ricci2.py`, `fit_offshell.py` | The fits that found the identity (exploratory) | relres about 5e-15 on shell and 2e-15 off shell; coefficients 0.25, -0.5, -0.5, -1, -1, 1, -1 |
| `check_einstein_onshell.py` | C3 | `min ... max\|Ein\| = 1.017e+01`; `max rel \|Ein - S\| ... 3.89e-11`; TOOTH1 median 1.14e-01; TOOTH2 median 4.91e-01 (`check_einstein_onshell_out.txt`) |
| `check_ball_constants.py` | The constants in C4 and R7 | `equals -(2pi/15) R: True`; `TOOTH -(pi/15) R rejected: True`; `4*pi/15`; `equals 4 pi l^4/15: True` |
| `variation2.py` | First look at C5 (an s-family; option for K(p) = 0) | `variation2_output.txt`: rows with s = 0 are about 1e-14; with K(p) = 0, dRpi equals -2dEin_nn |
| `variation3.py` | Off-default coverage for C5 (seeds 5, 8, 21; anisotropic and isotropic; s in {0, 1/10, 1/2, 1}; 3 directions each) | `SUMMARY nonconstant cases: 54, min\|dRpi\| = 1.484e-01, max Gauss rel = 1.2e-14`; `SUMMARY constant-block controls: 18, max\|dRpi\| = 3.5e-14` |
| `exact_example.py 5 0 1 3` | Exact-rational constant-block control | `dRpi: 0`, `dEin_nn: 0`, `gauss_check: True` (`exact_example_out_5_0_1.txt`) |
| `make_payload_r1.py` (run from the repository root) | Kit guards and positive controls; HTML-entity guard; backslash survival; quote check; splice; bib append | see the reproduction pack (`make_payload_r1_out.txt`) |

Two superseded prototypes, `jetlib.py` and `onshell_jets.py` (slow sympy versions), are not used. They remain in the folder only because the guard blocked deleting them. Two exact-rational nonvanishing runs of `exact_example.py` timed out because the rationals grew too large; their empty outputs were removed.

### Reproduction pack

```
cd proposals/265-b-nonconstant-theta
python prove_identity_field.py L        -> L: 80 linear directions checked, nonzero residuals: 0
python prove_identity_field.py Q 0 6    -> Q (i in [0,6)): 225 quadratic polarization directions checked, nonzero residuals: 0
python prove_identity_field.py Q 6 13   -> 217 ..., 0      Q 13 21 -> 188 ..., 0      Q 21 40 -> 190 ..., 0
python prove_identity_field.py teeth    -> TEETH T1 weight 1/3: nonzero entries 2 | omega-dJ weight +1: nonzero entries 2 ; sample residual (T1 1/3): -1/6
python verify_identity_exact.py 10      -> max|Ric - RHS| = 0   (10 seeds)
python check_einstein_onshell.py        -> max rel |Ein - S| over 12 on-shell jets: 3.89e-11 ; TOOTH1/TOOTH2 medians 1.14e-01 / 4.91e-01
python check_ball_constants.py          -> True ; True ; 4*pi/15 ; True
python variation3.py                    -> SUMMARY nonconstant cases: 54, min|dRpi| = 1.484e-01, max Gauss rel = 1.2e-14
                                           SUMMARY constant-block controls: 18, max|dRpi| = 3.5e-14
python exact_example.py 5 0 1 3         -> dRpi: 0 ; dEin_nn: 0 ; gauss_check: True
cd ../.. && python proposals/265-b-nonconstant-theta/make_payload_r1.py
  payload guards: CLEAN ; CTRL-FIRED (all kit controls: bom ... orphan-name) ; CTRL-FIRED html-entity
  backslash survival: CLEAN; CTRL-FIRED backslash-survival
  quoted numbers: ['0','1','15','2','4','40','5','6','69','73','780','80'] all sourced; CTRL-FIRED unsourced-number
  PRE   sha1 54c307bed6c549dda45b5718a149a777c1bd5cb4  1511349 B
  INS   sha1 ee503efa6606295e675bd313c415d79859615a13  8442 B  CRLF=92
  POST  sha1 e76438b84d650b9806678cb03739fe6baff5fd30  1519791 B
  anchor PRE line 3561, POST line 3653 ; payload POST lines 3561-3652
  bib guards: CLEAN ; BCTRL-FIRED x6
  BIB PRE  750790b3ac8285856d8625a875338139dc0f3a64 44451 B
  BIB INS  7624cb67612750c009a202488bdcd1dcb3239f39   413 B
  BIB POST f41cd0c0461d0c7574b3d0dd38da216a6cd87629 44866 B
independent POST recompute pre[:i]+payload+pre[i:] -> e76438b84d650b9806678cb03739fe6baff5fd30 1519791, byte-equal to appH-spliced-r1.tex
python scripts/payload_kit.py cert <scratch outside repo> \
   chapters/appH-microscopic-proofs.tex=proposals/265-b-nonconstant-theta/appH-spliced-r1.tex \
   bib/namcg.bib=proposals/265-b-nonconstant-theta/namcg-spliced-r1.bib \
   --probe "the torsion source" --probe "computed in floating point"
  CERT: sequence pdflatex; bibtex; pdflatex; pdflatex rc=[0, 0, 0, 0]
  CERT: undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
  CERT: bibtex Warning--: 0 ; Overfull hbox: total 0, > 2.0pt 0, max 0.000pt ; 623 pages
  CERT: probes 1 / 1 ; git diff --check rc=0 (control FIRED) ; CERT PASS   (cert_r1_out.txt)
```

**Quote provenance.**

| Quoted number | Source |
|---|---|
| 80, 40, 780 (820 = 40 + 780 evaluations) | `prove_identity_field.py` |
| 15 | `check_ball_constants.py` |
| (5.69)-(5.73) | body of arXiv:2002.02742, p. 26, read as page images |
| small integers 0, 1, 2, 4, 5, 6 | indices and exponents |

## Decisions Taken

- **D1: route.** I computed the cover-side response on closed entangling surfaces (small balls), not on the whole-plane w-cover with a nonconstant Phi.
  - Why: the whole-plane response is item 255's flux (class K2, excluded from re-running), and A_G(Sigma) does not depend on the radial Theta^{12} profile, so no stationarity datum is lost. The bounded-region response is the one that carries the non-conformal tensor-block content (ch17 L704-707).
  - Rejected: numerical twisted-chain heat traces for a nonlinear Phi_0. They belong to the heat-trace-constant class and would only reproduce the tip-local constant.
- **D2: what is held fixed.** Pi is defined by the background, with K-bar(p) = 0 (a geodesic hypersurface). The balls are geodesic balls of the varied induced metric, so they are configuration-defined, as in item 256's first option. Chart balls are not treated away from the constant block, since in a curved background they are not critical at fixed volume; the scope sentence says so.
- **D3: tier of C1.** I present C1 as proved by exact computer algebra, with the reduction argument, rather than as "numerical". The check is deterministic over Q(theta1) on spanning sets. The trust base, the jet code, is disclosed for the gatekeeper.
- **D4: exact example.** The exact-rational nonvanishing example timed out twice because the rationals grew too large. The payload therefore says the directions were computed in floating point. The exact constant-block control is kept.
- **D5: attribution.** Steinacker 2020 is cited as the nearest published analogue, in a different background class, and not as the source of the identity.
- **D6: no Jacobson input.** The energy-density form is stated only as a property of the weight (4pi/15) l^4. No equilibrium hypothesis is used.

## Milestone assessment

**Suggested code: M2.** The gatekeeper decides.

**The obstruction.** Items 256-261 established at the constant block the route "LUV^2 area term alone + tree-level equation => fixed-volume small-ball stationarity". That route fails about every nonconstant tree-level background in the stated class, and the failure is identified exactly as delta of a derived Einstein source S.

**Positive component, not claimed as M1.**
- The covariant Ricci identity and the Einstein form are derived from the matrix dynamics, at tree level in the Poisson limit.
- So about every background, the microscopic action fixes the geometric side of the fixed-volume tensor-block response.
- The missing step itself, delta S_D = 0, is not derived. Its area part is now shown to need a compensating state term.

This is not a BREAKTHROUGH candidate.

**Exact hypothesis class of the no-go.**

| Hypothesis | Content |
|---|---|
| H1 | Poisson limit |
| H2 | Euclidean section, eta = delta |
| H3 | Yang-Mills term only; cubic term absent |
| H4 | the background solves the tree-level equation near p, with no source |
| H5 | first order |
| H6 | geodesic balls in hypersurfaces with K-bar(p) = 0, to order l^4 |
| H7 | the entropy is the LUV^2 area term only (item-257 local expansion, constant proper-time limits) |
| H8 | delta rho = 0, plus the linearised tree-level equation |

**Relaxations explored in this package.**
- The off-shell case behind H4 and H8 is covered by C1, where the J-terms are explicit.
- The constant block is recovered as a control.

**Open avenues, ranked derivation-first.**
1. **State term on small balls about nonconstant backgrounds** (relaxes H7). Compute the first-order change of the non-area part of S_D on geodesic balls about a slowly varying tree solution: the remaining replica terms, or delta <H_D^(0)>. Test whether it equals -c_A (4pi/15) l^4 delta S(n,n)(p).
   - Positive-aimed; F-gated only for the coefficient match.
   - This is exactly the missing ingredient located here, and the result carries over to the state side of the ass:EE identification.
2. **S as a stress tensor of the fluctuation sector** (relaxes H7 and H4). Test whether S is the Hilbert or Noether stress of the Maxwell-axion fluctuation sector of the Moser paragraph, evaluated on the background, or of the tree action density. The axion vartheta is proportional to the Yang-Mills Lagrangian density.
   - A positive answer would turn C3 into "the Einstein equation with the matrix-model stress" and would fix the form of the state term needed in avenue 1.
3. **One-loop source** (relaxes H4). Add the one-loop term, in item 253's form, to the equation. C1 then gives Ein = S + (one-loop J-terms). Test whether the induced Einstein-Hilbert term (Problem F) can cancel delta S at order LUV^2. This ties to Problem F.
4. **Lorentzian section** (relaxes H2). E-gated for the reading but not for the algebra: repeat C1 with eta = diag(-1,1,1,1).
5. **Cubic term** (relaxes H3). The antisymmetric cubic part adds a source to J. C1 is unchanged; C3 gains a v-term.
6. **Record only:** further classes that would only show the same obstruction again. These are second order, chart balls, and the order-LUV kink term about nonconstant backgrounds.

## Status-label recommendation

The current critical-path set (ch17 L704-722 and the appH ledger) is A, B, C, D1, E, F, G-derived and N. Only Problem B is affected, and its labels stay **unchanged**: OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change is proposed.

## Author decision needed

None.

## Remaining open step

Closing B's original target still needs:

1. The state (bulk) term of delta S_D on small balls about nonconstant backgrounds, shown to equal -c_A (4pi/15) l^4 delta S(n,n)(p) (avenue 1), or some other mechanism that makes delta S_D = 0 on the fixed-volume tensor-block class.
2. The local expansion (H_loc) about nonconstant backgrounds, and the proper-time limits, from the matrix theory.
3. The coefficient c_A against G_eff (Problem F).
4. A bounded-region subsystem of the matrix algebra away from the constant block. This touches Problem A, which is author-parked.
5. The Lorentzian reading (Problem E) and the removal of ass:dictionary (Problem A).
6. ass:EE itself.

## Special instructions for the gatekeeper

- **Re-derive C1 independently if you can.** Options are an independent jet / Ricci implementation, or an analytic teleparallel derivation: Ric = -nabla K + K K, with the divergence of the contortion reduced through the closedness of omega. The deterministic Q(theta1) check relies on `jet2.py` and `identity_core.py`. The chunk bounds can be changed; the counterexample tests must fail.
- **Check the reduction argument** in R3 (i)-(ii). In particular, check that omega_{mu alpha} d_alpha with the delta contraction is O(4)-covariant, and that every right-hand-side term is invariant under omega -> c omega.
- **Check that the payload does not assert any of the following:**
  - stationarity of delta S_D;
  - an identification of S with a physical stress tensor;
  - a value of c_A;
  - the local expansion about nonconstant backgrounds;
  - any bounded-region construction in the matrix algebra for nonconstant Theta;
  - Lorentzian statements.
- **Numerical versus derived.** The nonvanishing of delta S(n,n) is numerical: float directions about exact backgrounds. The equality delta R_Pi = -2 delta S(n,n) at K(p) = 0 follows from C1 and the Gauss equation.
- **Forward references.** "below" and `Section~\ref{sec:status-F}` were added on purpose; this is the review-262 D-1 class.
- **No label change.** 3(c) is not triggered: the change is an insertion only, and no definition, assumption, scope statement or status passage is edited.
