# Proposal 144-b-nonblock-theta-deltarho0, round 1

## Result

Edge attacked: `B.nonblock-theta-deltarho0`. This is a switch from the planned `B.radial-log-term`; see Target choice.

Setting: the Poisson limit, Gaussian order and n_D = 0. Expand to first order about a constant block Theta-bar (Theta^12 = theta1, Theta^34 = theta2). Write omega = Theta^{-1} = omega-bar + eps d(alpha), with alpha invariant under the rotation of the (x1,x2) plane. The rotation acts on the chart and on the matrix index together. The general such alpha is A(x1dx2 - x2dx1) + C(x1dx1 + x2dx2) + B_beta dx^beta, with coefficients smooth in (r^2, x3, x4).

1. **Class identities (established).**
   - delta rho = 0 holds iff theta1 d(omega)_12 + theta2 d(omega)_34 = 0. These directions keep sqrt G = rho^2 fixed pointwise and give a traceless delta G.
   - The nonconstant delta rho = 0 directions need mixed components. They are therefore non-block, which confirms the review-141 statement.
   - On Sigma the mixed components of G^{-1} vanish, and A_G(Sigma) = int (Theta^34)^{-2} d^2x exactly. The first-order area density change is -2 d(omega)_34|_Sigma / theta2.
2. **Reflection lemma (established at first order for this class).** The half-plane integral is a density matrix only if the Euclidean action is invariant under P: x2 -> -x2, acting on the chart and the index.
   - The scalar operator is P-invariant iff two linear conditions hold (displayed in the payload). Together with delta rho = 0, these conditions admit nonconstant area-density changes, with nonzero linearised Weyl tensor.
   - P-invariance of the connection-operator coupling {Theta^{nu mu}, .} adds two more conditions: d_beta A = 0 and d_s(curl_par B) = 0.
   - With delta rho = 0, all four conditions force d(alpha) to be constant. **So the only fully P-invariant rotation-covariant delta rho = 0 direction is the constant relative rescaling of the two blocks**, which is already in the block class.
3. **Consequences (conditional).**
   - **Scalar sector (positive).** The scalar components have a half-plane density matrix, and so a fixed-state replica via the 141 argument, along nonconstant, fixed-volume-density, non-conformal (Weyl nonzero) directions. Their Lambda^2 entropy N_s Lambda^2 A_G/(48 pi) responds at first order to a nonconstant change of A_G. This is the first derived area response of a state along tensor-type delta rho = 0 variations. It is a sector result, not a model result.
   - **Connection sector (bounded obstruction).** Along the same directions the half-plane integral becomes a transition matrix. This is the sector whose rho^2 X term carries the whole gap c_A - c_T = 4 (n_D = 0). The coincidence of sectors is recorded, not explained.

Nothing is closed. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL, and DERIVED stays gated on A (ch17 L670-676).

## Target choice

The planned edge `B.radial-log-term` cannot give positive derivation-grade data for the B Missing step beyond what appH L370-436 already give:
- **B1.** The radial class has a rotation-invariant Theta, so Sigma is totally geodesic; it has n_D = 0 and regular rho, so there are no deltas. The integrated `sigma_per` formula of appH L388-403 (24 pi sigma_per = a1-bar - (N_tot/30)(R_Sigma - 3W)) therefore applies as stated. The edge reduces to evaluating it on G = F^2 delta_perp + b^2 delta_par. The F-dependence enters only through the local 2-jet F1/F0^3 at Sigma (adversary P4/P5). No new derivation step is involved.
- **B2.** The Lambda^0 order is not the order that carries the area term consumed by the first law (the Lambda^2 term, appH L274-305). The f-variations change rho, so they are not fixed-volume variations.
- **B3/B4.** The coefficient is edge-convention dependent in the connection sector, and the finite part is scheme dependent.

The plausible outcome is a curvature-type coefficient that feeds none of the three ch17 closure requirements (ch17 L133-137). I deprioritise it.

Next candidate, `B.nonblock-theta-deltarho0` (frontier rank 11). It relaxes the block hypothesis of 141 and keeps rotation invariance. It targets exactly the directions (delta rho = 0, nonconstant) on which c_T is defined and on which no derived replica existed (appH 141 scope: "the two modes with delta rho = 0 ... are only constant rescalings, so the comparison of G_T with G_A is not extended"). Its success criterion is positive: a derived area response along tensor directions, which is the "area contribution" named in the B Missing step (appH L199-208). I chose it.

`B.ncone-cellscale-tip` was not chosen. For constant Theta, the 139 paragraph shows that the Weyl map is unitary onto L^2(R^4) and that the fixed-state replica is fixed by BW. The fixed-state heat trace is then the continuum flat-cone trace for every proper time, so a cell-scale tip enters only the 136 or w realisations, which 139 shows are not Tr rho_D^n of this state. This is my reading (conjecture-level), not a computation. The edge's plausible output for Tr rho_D^n is therefore nothing, and I rank it below this one.

Outcome: the edge gave a positive sector result and a bounded obstruction that locates the missing ingredient in the connection sector (see Remaining open step).

## Target and status

- **Problem B (appH sec:status-B, L176-179).** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **ch17 L121-137.** "CRITICAL PATH; OPEN." Closure requires fixed-volume variations of the tensor (non-conformal) block from the microscopic action, a specified map g^(0) -> g, and no use of an already-existing metric.
- **Missing step (appH L199-208).** Derive delta S_D = 0 for fixed-volume variations, and establish the area contribution and its relation to the emergent metric.
- **Dependencies.** The chart wedge uses ass:dictionary, so B is DERIVED only after A (ch17 L673-676). G is identified with the emergent metric via ass:emergent-op.
- **Discrepancies.** None between the ledger and ch17. The frontier rank of `B.nonblock-theta-deltarho0` (11) ties `B.ncone-cellscale-tip` (11). This is not a manuscript discrepancy.
- **Classification:** PROGRAMME-CONDITIONAL.

## Source reading

Digest + targeted reads, not a full scan. `make_digest --check` printed DIGEST CURRENT; that is weak evidence on this dirty tree, so I read the working-tree files directly.

Read in full:
- appH L174-319: the B ledger, the Missing step, the first-law, replica-identity, cone-coefficient, normalisation and gauge paragraphs.
- appH L320-337: fermionic content, fermion gluing, spin/Lichnerowicz.
- appH L370-436: log, contacts, content dependence, bundle entropy, edge, comparator.
- appH L438-470: the Lambda^2 Noether paragraphs.
- appH L608-666: the 139 and 141 paragraphs and the anchor paragraph.
- appH L2825-2860: the plane-wave quadratic form.
- ch03 L425-520: rem:ch3-trace-quadratic.
- ch17 L110-137 and L665-676.
- proposals/141 review-r1 (full) and review-r2 (grep).
- adversary-P-20261129-1605 chain-3 section (B1-B4).
- frontier.yaml, B edges L517-700.

The SME scout report reports/sme-scout-20261128-1946.md was not read (context budget). No lead from it is used.

No unreadable files. The live appH was re-hashed before pinning: 3322fef563f10700472eb1b744383a8a743b02b5, 946040 B. That is unchanged, so chain 143 had not integrated yet.

## Research and reasoning

**Parametrisation.**
- A rotation-invariant closed 2-form is d of a rotation-invariant 1-form. Averaging the Poincare homotopy over SO(2) gives this, because the radial homotopy commutes with linear rotations.
- I *assume* coefficients smooth in (r^2, x3, x4). This is the hypothesis class, stated in the payload. Smooth equivariant vector fields in the plane have the form f(r^2)x + g(r^2)Jx; I do not invoke any theorem for this.
- Since omega is closed and nondegenerate, Theta = omega^{-1} is Poisson for every eps.
- Components: d(alpha)_12 = 2 d_s(r^2 A), d(alpha)_34 = curl_par B, and d(alpha)_{i beta} = x^i(2 d_s B_beta - d_beta C) - (Jx)^i d_beta A (V1).
- rho = Pf omega, so delta rho = omega-bar_12 d omega_34 + omega-bar_34 d omega_12 = -(theta1 d omega_12 + theta2 d omega_34)/(theta1 theta2) (V1).
- The traceless property follows from delta ln sqrt G = 2 delta ln rho = 0 (V4).

**Area.**
- A rotation-equivariant vector vanishes on the fixed set, so the mixed components of G^{-1} vanish on Sigma. The rotation-invariant symmetric normal block is proportional to the identity.
- G^{-1} restricted along Sigma is Theta^{mu beta} Theta^{mu beta'} = (Theta^34)^2 delta, because the mixed Theta vanish there.
- Hence A_G(Sigma) = int (Theta^34)^{-2} (V3, exact at finite eps), with first-order density -2 d omega_34 / theta2 (V2, five parameter pairs).

**Reflection.**
- The half-plane integral gives <phi'|rho|phi''> = Tr_out |Psi_-><Psi_+| from the two half-space integrals. It is Tr_out |Psi><Psi| iff the upper-half integral is the reflected conjugate of the lower one. For a real Gaussian action this holds when the operators commute with the reflection P of the chart and the field index.
- In the block class this holds by block separability: each block enters only through its own square. V0 verifies this exactly for 141's class (radial F, any b).
- Composite reflections were explored as a fork. Examples are P composed with x4 -> -x4 (a rotation by pi in the (x2,x4) plane) and P composed with a rotation of (x3,x4). The polynomial runs show that some of these would admit nonconstant directions. However, already for the flat massless covariance, reflection positivity fails for the (x2,x4) rotation by pi: a two-point Gram matrix has a negative eigenvalue (rp_check_r1, eigenvalues -0.125 and 0.375 at x4 = +-1), whereas P passes on 200 random point sets. So only P is admissible among these.
- I treat the P condition as necessary in the sense above. Without it the object is a transition matrix (payload wording).

**Lemma.**
- The P conditions on the first-order G^{ab} are exactly the two displayed linear PDEs (V1: the set of conditions equals these two up to factors). The coupling conditions contain d3 A = d4 A = 0 and d_s(curl B) = 0 (V1).
- With A = A(r^2): delta rho = 0 gives 2 theta1 d_s(r^2 A) = -theta2 curl B. The left side depends on r^2 only; the right side, by d_s curl B = 0, depends on (x3,x4) only. So both are a constant k.
- Then r^2 A = k r^2/(2 theta1) + c, and smoothness at r = 0 forces c = 0, so A is constant.
- The metric conditions with d_beta A = 0 give 2 d_s B_beta = d_beta C, so the mixed components vanish (V1 formula). d(alpha) is therefore constant.
- Conversely, constant d(alpha) satisfies every condition.
- V2 confirms this independently on polynomial profiles of degree 3 and 4 at (theta1, theta2) = (1,3), (1,1), (1,-1), (5/2,1/7), (-2/3,9/4). The last two are off-default, and the self-dual and anti-self-dual-type sign cases are included. Each run has three teeth: metric-only, no-P and no-delta-rho each leave a nonconstant area density.

**Scalar-sector consequence.**
- The 141 argument needs: rotation invariance of the operator and the measure (here the combined rotation; the scalar operator depends only on G and rho, which are invariant); the half-plane state being a density matrix (P); regular rho; and bounded data on the cover.
- Under these, rho_D ∝ e^{-2 pi K} for the scalar components, and the flat-cone term gives N_s Lambda^2 A_G/(48 pi) (appH L262-266 with tr I = N_s and c = 1/6).
- The scalar sector is taken with its own Gaussian state, as in the preceding paragraphs. Phi-a mixing is listed as untreated in appH L311, and I do not treat it.

**Comparison with the original target.**
- The B Missing step needs delta S_D = 0 at fixed volume for the tensor block of the full content.
- The scalar-sector area response is a derived input of the kind that step consumes (an area term along non-conformal, fixed-volume-density directions). It is not stationarity, and it does not cover the connection sector. For scalar content G_T = G_A already (appH L309), so the scalar sector's c_A has no gap to close.
- The obstruction says that the connection sector, which carries the gap, has no density-matrix area response along these directions in this class.

**Literature.** No new citation. Kabat-Strassler, Sewell and Bisognano-Wichmann are used only via the integrated 139/141 paragraphs.

## Claim classification

- **Established identity:** the alpha parametrisation (within the stated smoothness class); the d(omega) components; the delta rho formula; tracelessness; A_G = int (Theta^34)^{-2} on Sigma; the first-order area density formula; the P-condition sets (first order); the lemma (d alpha constant) from them; V0 (block class P-invariant). Exact symbolic computation plus a hand proof.
- **Established (computation, exact on samples):** a nonzero linearised Weyl tensor for a metric-only solution; the degree-3/4 polynomial confirmation at five parameter pairs.
- **Numerical check:** failure of reflection positivity for the rotation by pi in (x2,x4) (flat covariance); P positivity on random sets.
- **Conditional:** the half-plane density-matrix criterion (P invariance) as the condition used; the scalar-sector fixed-state replica and the Lambda^2 area response (Poisson limit, Gaussian order, angular-quantisation argument of 141, chart wedge via ass:dictionary, G identified via ass:emergent-op).
- **Conjecture (proposal only, not in the payload):** that the connection-sector obstruction and the rho^2 X gap share a cause; that B.ncone-cellscale-tip gives nothing for Tr rho_D^n.
- **Unresolved:** connection-sector area response along nonconstant delta rho = 0 directions; stationarity; ass:EE; the map g^(0) -> g; second order; nonconstant backgrounds.

## Proposed changes

**File: chapters/appH-microscopic-proofs.tex, sec:status-B.**
- Insert one new paragraph block (three paragraphs plus a scope paragraph) immediately before the unique line beginning `\paragraph{Nearest published statements and the reduced-action charge mechanism`. The anchor occurs once (asserted by the generator) and is preceded by the blank line after the 141 paragraph's closer "Problem~B remains open and PROGRAMME CONDITIONAL."
- No existing text is replaced. There are no new labels. The only `\ref` is `ass:EE`, which is defined at ch06 L71 (label_index). There are no new citations.
- Source: `payload_src_r1.tex`. Generated CRLF insert: `insert-r1.tex` (sha1 e21756739e4a0160835d65a259f431e2479c6ba6, 5267 B).

```latex
\paragraph{Rotation-covariant directions with \(\delta\rho=0\) about constant \(\bar\Theta\) and the reflection of the slice (conditional; not closure).}
(see proposals/144-b-nonblock-theta-deltarho0/payload_src_r1.tex; reproduced verbatim by insert-r1.tex)
```

The full text is in `payload_src_r1.tex` in this folder; the integrator applies `insert-r1.tex` / `appH-spliced-r1.tex`.

**Stale passages.** There are none that need edits. The 141 sentence "the two modes with delta rho = 0 ... are only constant rescalings, so the comparison of G_T with G_A is not extended" stays true: the new paragraph explains why the extension fails for the connection sector in the rotation-covariant class.

## Verification scripts

All scripts are in `proposals/144-b-nonblock-theta-deltarho0/` and run from the repo root.
- `sym_nonblock_r1.py` (sympy, exact): V0-V5.
  - `python proposals/144-b-nonblock-theta-deltarho0/sym_nonblock_r1.py 3` gives 40 lines PASS, then `ALL PASS` (saved as `sym_nonblock_r1.out`).
  - With argument `4` (degree-4 profiles), the same 40 PASS / `ALL PASS` (`sym_nonblock_r1_deg4.out`, about 15 min).
  - Expected invariants:
    - V1: d(omega)_12 = 2(A + r^2 A_s); delta rho = -(t1 d omega_12 + t2 d omega_34)/(t1 t2).
    - V1: the metric P-conditions are exactly {t1 d3A + t2(2 d_s B4 - d4 C), t1 d4A - t2(2 d_s B3 - d3 C)}.
    - V1: the coupling conditions contain d3A, d4A and d_s curl B.
    - V2: at every (t1,t2), the full condition set gives constant d alpha, and all three teeth fire.
    - V2: area density = -2 d omega_34 / t2.
- `rp_check_r1.py` (numpy). `python proposals/144-b-nonblock-theta-deltarho0/rp_check_r1.py` gives `RESULT PASS`: P min eigenvalue 1.344e-04 > 0; Q eigenvalues [-0.05, 0.45], [-0.125, 0.375], [-0.2, 0.3].
- `make_payload_r1.py`. `python proposals/144-b-nonblock-theta-deltarho0/make_payload_r1.py 3322fef563f10700472eb1b744383a8a743b02b5` produces:
  - `PRE appH sha1=3322fef563f10700472eb1b744383a8a743b02b5 bytes=946040`
  - `payload guards: CLEAN`, then CTRL-FIRED for bom, bare-lf, bare-cr, control-byte, double-blank, trailing-ws, label, display-balance, inline-balance, brace-balance, long-inline, non-ascii, start, closer, closer-count, closure-claim, process-language, cite, new-label, hard-number
  - `INS  sha1=e21756739e4a0160835d65a259f431e2479c6ba6 bytes=5267`
  - `POST appH sha1=99acd95bfdad3c46215d0f556517a85a6bfa6fac bytes=951307 (PRE+INS=951307) anchor PRE L664 -> POST L687`
  - `SLICE-CHECK OK`
- Certificate. `python scripts/payload_kit.py cert <scratch outside repo> chapters/appH-microscopic-proofs.tex=proposals/144-b-nonblock-theta-deltarho0/appH-spliced-r1.tex --probe "Rotation-covariant directions" --probe "constant relative rescaling"` gives:
  - rc = [0,0,0,0]; 0 undefined citations/references, 0 multiply defined
  - Overfull hbox total 0, max 0.000pt
  - both probes 1; diff-check control FIRED; `CERT PASS` (cert_r1.out)

## Decisions Taken

- **Edge switched to B.nonblock-theta-deltarho0** (reasons in Target choice). Rejected: B.radial-log-term (a specialisation of the integrated sigma_per; wrong order) and B.ncone-cellscale-tip (no plausible output for Tr rho_D^n).
- **Reflection criterion.** I use the hyperplane reflection P only; composite reflections are rejected by the reflection-positivity check. Rejected alternative: proceeding without a reflection, which would silently use a transition matrix as a density matrix.
- **First order about constant Theta-bar.** This is the class in which the delta rho = 0 plane-wave modes defining c_T live. Nonconstant backgrounds are queued (avenue 2).
- **Payload placement and wording.** The scalar-sector result is stated for the scalar components only. Ghost-entropy interpretation is not claimed.

## Milestone assessment

Routine. There is a positive conditional sector sub-lemma and a bounded obstruction. No critical-path step is derived.

## Status-label recommendation

- Critical path (ch17 sec:ch17-done and the ledger): A, B, C, D1, E, F, G-derived, N.
- Affected label: B only, unchanged (OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL).
- No label change proposed.

## Author decision needed

None.

## Remaining open step

To close B: derive delta S_D = 0 at fixed volume for the tensor block of the full content (connection sector included), with a specified g^(0) -> g, after A.

**Fork record for the obstruction.** It depends on these hypotheses:
- (h1) first order;
- (h2) constant background Theta-bar;
- (h3) rotation covariance;
- (h4) the hyperplane reflection P on the chart and the index as the density-matrix criterion;
- (h5) the connection field a^mu with its fixed matrix index, with no field redefinition;
- (h6) Poisson limit / Gaussian order;
- (h7) n_D = 0.

Explored here:
- (h4) Composite reflections are not reflection positive (rp_check), so they are closed in that class.
- The metric-only relaxation (scalar sector) is positive: the scalar sector result.

Open avenues, ranked derivation-first:
1. **(h5)** Redefine a^mu by a local rotation S(x) of the matrix index, trivial on the slice, so that S O_v S^{-1} is P-invariant. If it exists, the connection-sector density matrix and area response along nonconstant delta rho = 0 directions follow, which would give direct data for c_A - c_T. This is adjacent to Problem D (local frame rotations, appH L464-470). Its outcome on the gap would then transfer to D.
2. **(h2)** A nonconstant rotation-invariant background (for example the 141 radial block) at first order. The lemma used d Theta-bar = 0 in the coupling, and extra terms could admit solutions.
3. **(h1)** Second order, or exact Pf-preserving profiles.
4. **(h6/h7)** Dirac fields (their coupling is also {Theta, .}-type), and Moyal order.
5. (bottom; same-type outcome expected) The transition-matrix / pseudo-entropy reading of the connection sector, and dropping rotation covariance (loses the geometric modular flow).

**Gating.** B's DERIVED label waits on A. Avenue 1 transfers to D.

## Adversary tests

- **B1, answered (accepted).** I did not run the log edge. Its F-dependence is the F1/F0^3 jet of the integrated sigma_per (Target choice). What this package adds is not an evaluation of an integrated formula: it adds a new class (non-block), its delta rho = 0 directions, and an exact reflection lemma.
- **B2, answered.**
  - (i) Wedge, not diamond. The object is still the chart wedge via ass:dictionary, stated in the payload ("half-plane state and the wedge of the preceding paragraph"). No small-diamond claim is made.
  - (ii) Volume. The variations here are exactly the fixed-volume-density ones (delta sqrt G = 0 pointwise), so the 4-volume of every chart region is fixed. The 3-volume of a slice region is not asserted fixed.
  - (iii) Order. The result is at Lambda^2, the order that carries the area term. Of the three ch17 requirements it feeds the first (non-conformal fixed-volume variations): positively for the scalar sector and as an obstruction for the connection sector. It feeds neither the map g^(0) -> g nor the no-existing-metric requirement beyond the 141 status.
- **B3, answered.** No edge-mode identification is used. The connection sector is the obstructed one, so no edge convention enters a claimed number. The scalar-sector statement involves no gauge field.
- **B4, answered.** Only the Lambda^2 coefficient is used, with one proper-time limit per operator, as in 141. No finite term is used.

## Special instructions for the gatekeeper

- Re-run V1 to check the lemma's four conditions and the hand argument (the r^2 versus (x3,x4) separation, and regularity at r = 0 forcing A constant).
- Check that P-invariance is correctly the density-matrix criterion, and that V0 (block class passes) is consistent with 141's "f even in x^2" for any b.
- Run sym_nonblock_r1.py at degree 2 or 4 and with another (theta1, theta2).
- Must not be asserted:
  - that the gap is explained by the obstruction;
  - that the scalar result gives G_T = G_A for the model;
  - stationarity;
  - any label change.
- The payload says the scalar-sector area response holds "for the scalar components". Check that the sector-wise Gaussian-state premise is acceptable, given that the Phi-a mixing is listed as untreated at appH L311.
- Re-hash appH before ACCEPT (chain 143 may integrate first). If it changes, re-run make_payload_r1.py with the new pin; the anchor is in sec:status-B, disjoint from sec:status-A.
