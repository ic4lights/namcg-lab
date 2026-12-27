# Proposal 298-a-pomega-slice-momenta-state, round 3

Proposed ordinal 212. The gatekeeper review of this item carries the mandatory 3(a) full scan.
Round 2 addresses the gatekeeper math pass `scratch/gk298/review-math-r1.md` (PROVISIONAL-VERDICT AWRR; blocking 0,
major 2, minor 4). No mathematical content changed; the verification scripts and their outputs are unchanged.

## Response to review-r2 (G1, G2)

review-r2 verdict: ACCEPT WITH REQUIRED REVISIONS (findings G1, G2, both minor). Round 3 applies the three "Corrected snippet" replacements of review-r2 verbatim to `payload_src_appH_r2.tex`, each exactly once (asserted in `make_payload_r3.py`). No other payload change was made; the mathematics, the verification scripts and their outputs are unchanged.

| Finding | Snippet | Action |
|---|---|---|
| G2 (tier: x^2 is the Euclidean time of B, L3625) | 1 | `(i) \emph{The time coordinate and the cut.}` -> `(i) \emph{The Euclidean time and the cut.}` |
| G1 (sigma overloaded: symplectic form in (ii) vs graph function in (iii); also B's sigma = ln(rho/sqrt G)) | 2 | `\epsilon\sigma(y_J)` -> `\epsilon\gamma(y_J)` in the transported-slice sentence |
| G1 (same; and "(theta_0 dG)^2" read as a square) | 3 | `with \(\sigma=-(\theta_0\partial G)^2\) on \(\Pi\)` -> `... \(\gamma=...\) on \(\Pi\), the index \(2\) denoting the component along \(x^2\)` |

I agree with both findings. After the edits `\sigma` occurs 3 times in the payload, all for the symplectic form of (ii), and `\gamma` occurs twice, both for the graph function of (iii); `\gamma` was unused in the payload and, per review-r2, in appH L2590-3900. `diff_r2_r3.txt` shows exactly the three replacements (3 changed sentence units, each checked by the generator to equal one snippet substitution). The research-notes line on transported slices below uses gamma accordingly. Scope note P5-3 needs no text action (review-r2). The batched ledger follow-ups 1-10 of review-r2 are pre-existing or cross-reference-only and are not part of this package.

## Response to review-math-r1 (F1-F6) (round 2, kept for audit)

All F1-F5 replacements were applied verbatim (each exactly once, asserted in `make_payload_r2.py`, listed in
`diff_r1_r2.txt`). I found no error in any of them; each is a correct narrowing.

| Finding | Severity | Change | Why it is right |
|---|---|---|---|
| F1 | major | (ii): hypothesis "real, antisymmetric, bounded **and acting at fixed x^2**, with [Xi,1_R(J)] = T_w" | [Xi,1_R(J)] = T_w fixes Xi only up to an Xi' commuting with 1_R(J); such block-diagonal Xi' need not commute with J_2, so "Then Xi commutes with J_2" did not follow. The construction only uses Xi_h with b_2 = 0, which is fibred over x^2 (Research (ii) setup), so the added hypothesis costs nothing and the next sentence now follows. |
| F2 | major | (iii): "are **taken to be** the cover integrals ..., **which** equal those along dR with the data pulled back" | B's path-integral reading (appH L3497-3502) is for regions of the reflection plane Pi. A region on a Euclidean-displaced surface has no reflection-positive state on that surface, so the cover integral is a prescription (as 210 (i) already words it). The second equality (pull-back to the fixed cover) is exact and stays asserted. |
| F3 | minor | (iii): "and V = 2 h-bar b; for q_2 != 0 the weight of this Xi_h equals kappa only on the pairs whose midpoint lies on Pi." | With h-bar frozen on Pi the pair (y, y+b) has weight from h-bar at (y+b/2)_J, carrying cos(q_J.(y+b/2)_J) = cos(q.y + q.b/2 - q_2(y_2+b_2/2)) = cos(q.y - q_2(y_2+b_2/2)) (q.b = 0). This equals cos(q.y) on all pairs iff q_2 = 0, and otherwise only where y_2 + b_2/2 = 0, i.e. midpoint on Pi. So for q_2 != 0 the flow part is that of the slice data, not of P-dot_omega off Pi; the added clause states this. |
| F4 | minor | closer: "... with the change of the L_UV^2 term along the flow taken from Section~\ref{sec:status-B} under its hypotheses, and symbolic checks ..." | The L_UV^2 statement in (iii) rests on 211 (iii), i.e. on B's hypotheses for the area term; the closer now lists that input next to differentiability. Label `sec:status-B` re-verified (appH:2885 PRE); `\ref` count 3 -> 4. |
| F5 | minor | (iii): "maps a **distribution** supported on ... to **distributions** supported on ..." | An L^2 vector has no hyperplane support; the argument and the following sentence are about distributions. |
| F6 (optional) | minor | Taken. Generic weight letter v -> u (Xi_u, u(y)) and r -> r_b (ratio with b_J), in (i) only (6 sub-edits F6a-f). | 210 uses v = +-b and 210 (iv) uses r with v_J (opposite sign on v = -b pairs). r_b names the b_J-ratio explicitly. u occurs nowhere else in the payload; no collision. The title "on the range of P_omega" is kept (no action required; the closer records the cutoff and (ii) defines P-hat_eps). |

Consequences checked:
- The F2 and F3 narrowings move claim 7 from "conditional (differentiability; B's hypotheses)" to "conditional (cover-integral prescription; differentiability; B's hypotheses)" and restrict its weight statement for q_2 != 0 to the slice data (claims table updated: 7, 7a, 7b).
- The math pass's finding that 209 (vi), 210 and 211 need no supplement, and ch06 L162-164 no change, is unaffected (r2 only narrows).
- `verify_298.py` is unchanged and needs no new check: F1 turns the uncovered implication into a hypothesis; F3's restriction is the one-line identity above; F2/F4 are tiering; F5/F6 wording. The generator re-asserts the pins SUMMARY 46 PASS / 79 PASS.

## Result

**Claim (first line).** At first order about the constant block, for the slice tuple (J_1,J_3,J_4) and one mode:
- **b_2 = 0 (q_1 = 0).** The slice, the canonical momenta and the Gaussian state on the range of the first-order cut P-hat_eps = O_eps 1_R O_eps^T are constructed exactly, for a bounded real antisymmetric Xi acting at fixed x^2 (F1), e.g. Xi_h.
  - The slice is Pi, the zero set of J_2.
  - The momenta come from a quasi-free CCR automorphism alpha_eps, induced by the real orthogonal O_eps = e^{eps Xi}.
  - The restricted state is omega_eps∘alpha_eps.
  - The decomposition that item 209 (vi) assumed (state change at fixed cut plus cut change at fixed state) becomes an exact first-order identity of restricted covariances.
- **b_2 ≠ 0.** No slice family Sigma_eps with Sigma_0 = Pi carries the cut, and the fibres of the background's own time Jordan operator J^X_2 do not either. This is an exact obstruction within the stated hypothesis class.
  - The flow part of the cut change is still realized on a transported slice {x^2 = 2 eps h̄ b_2}, with the replica traces on the image of R taken to be the cover integrals branched along the displaced edge (a prescription, F2); these equal the pulled-back data on the fixed cover exactly. For q_2 ≠ 0 the frozen h̄ reproduces kappa only on pairs with midpoint on Pi (F3), so this is the flow of the slice data.
  - The time component of that flow contributes nothing at first order to any relative heat trace, by the P-reflection.
  - So along the flow part the mode acts as its projection b − b_2 e_2 onto Pi. Item 211 (iii) then applies, and the L_UV^2 term is that of 1_{R_eps}(J) under B's hypotheses for the area term (F4).
  - The remainder R_b (order |b|^3) shifts across Pi and has no slice. It stays open.

**Also exact.** The criterion for the cut to commute at first order with the tuple-free time operator:
- d/deps [J^X_2, P_omega] = Xi_u, with u = ½ cos(q·y)(chi(y+b) − chi(y))(zeta^2 − b_2 r_b) (r2 notation, F6).
- In the Poisson expansion this is the vanishing of the first-order commutator [X^2, n_mu X^mu].
- It holds for gauge modes. It fails for b_2 = 0 with zeta^2 ≠ 0.
- Consequence: the slice in the b_2 = 0 construction is the reference-block slice, not a tuple-free one. Its first-order replica data are nonetheless the same for every tuple on the gauge orbit, because transported slices are P-inert.

**What is not claimed.** Nothing is DERIVED and Problem A stays OPEN. Specifically, none of the following is shown:
- the state omega_eps of the first-order Gaussian operator;
- R_b for b_2 ≠ 0;
- the tangency set;
- several modes or orders beyond the first;
- the centre;
- the diamond identification;
- the dictionary.

## Target and status

- **Problem A** (appH `sec:status-A`, L13-24, read live): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- **Original target** (ch17 `sec:ch17-done` L721-723): Assumption `ass:dictionary` is derived, or the chains of the other items are re-derived without invoking it.
- **Missing step** (appH, the Missing-step paragraph at PRE L2855): route (b) includes two sub-problems:
  - constructing the def:rhoD algebra on nonconstant backgrounds, with its slice, canonical momenta, state and centre;
  - the identification with H_D.
- **This package** attacks sub-problem 1 (slice, momenta, state; not the centre) at first order. This is D4 step 2 (ledger ## 207), on frontier edge `A.P-omega-slice-momenta-state-on-range` (state untried, closure_relevance gate). It also bears on `A.O1-a.b2-nonzero` (shared obstruction, frontier L1849).
- **Gating, re-derived.** ch17 L690-693: "A derivation of B or F that still invokes Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A is."
  - A is upstream of B and F.
  - ch06 L162-164: "The slice, the momenta and the state on such backgrounds, and with them the algebra, are not constructed; constructing them is part of Problem~A."
- **Discrepancies.**
  - The ledger, ch17 and ch06 are consistent.
  - Review 295-r2 avenue 2 says that "B shifts x^2 by b_2, which breaks commutation with ad_1". Item (i) shows the shift breaks commutation with **J_2**, which defines the slice. Commutation with the constant-block ad_1 = i theta_1 d_2 is broken by y_2-dependence of the weight (q_2 ≠ 0), not by b_2, because shifts commute with d_2. This is a correction to the review's wording only. It does not affect any manuscript text, since appH has no "ad_1" claim about b_2 (grep L2732, L2783, L2852).
- **Classification:** PROGRAMME-CONDITIONAL sub-lemma. It is not DERIVED.

## Source reading

Digest + targeted reads; `make_digest.py --check` printed DIGEST CURRENT (the memory note says this is not evidence of freshness on a dirty tree). PRE was re-hashed: 3bc5e5b6051d0c31bf5d5f2076e27388fffc354c / 1690206, and the full anchor occurs once.

Read in full:
- appH:
  - A ledger label L13-24;
  - items 207-211, L2599-2854 (Weyl calculus, P_omega at first order, tangent half-space, frozen cone);
  - Missing step L2855-;
  - B's "Locality of the L_UV^2 term for bounded regions of the slice" L3493-3598;
  - "Jordan cut" L3599-3700, with its slice, ad_1, midpoint kernels and nonconstant-backgrounds clause;
  - "Kinked doubled data" L3750-3800, including the P-odd lemma used in (iii).
- ch06 `sec:ch6-modular` L123-170 and `def:rhoD` L174-186.
- ch17 L680-730.
- Reviews 295-r2, 296-r2 and 297-r2, Scope sections.
- frontier.yaml edge entries L1849, L1922-1940.
- `reports/sme-scout-20261227-0915.md` R4: no literature method for a slice/momenta/state on a Weyl-calculus range. It is used as a caution only, and nothing from it is imported.

No unreadable files.

## Research and reasoning

Conventions are those of items 207-211:
- Theta^{12} = theta_1 and Theta^{34} = theta_2;
- X^mu = x^mu + eps zeta^mu cos(q·y), with zeta = theta_0 a and b = ½ theta_0 q, so q·b = 0 and b_2 = −½ theta_1 q_1;
- J^X_mu = M_{y_mu} + eps zeta^mu M_cos ½(S_b + S_{−b}). This is exact, since e^{iqy} ⋆ phi = e^{iqy} phi(y+b);
- P_omega = 1_R(J) + eps T_kappa on lines, with kappa = ½(chi(y+b) − chi(y)) cos r (209 (ii));
- Xi_v := M_v S_b − S_{−b} M_v (211 (ii)). In the r2 payload the generic letter is u (Xi_u) and the b_J-ratio is r_b (F6); the derivation below keeps the r1 letters v, r.

### (i) Time coordinate and cut (exact on lines)

1. **Commutator with J_2.** [M_{y_2}, M_kappa S_b] = −b_2 M_kappa S_b and [M_{y_2}, S_{−b} M_kappa] = b_2 S_{−b} M_kappa. Hence [J_2, T_kappa] = −b_2 Xi_kappa.
2. **First-order part of [J^X_2, P_omega].** It is [M_{y_2}, T_kappa] + zeta^2 [M_cos ½(S_b + S_{−b}), 1_R].
   - Its S_b coefficient is ½ cos(chi(y+b) − chi(y))(zeta^2 − b_2 r(y)) = v(y).
   - Its S_{−b} coefficient is −v(y−b).
   - So it equals Xi_v. Verified as A3, to 1e-13 relative.
3. **Poisson expansion.** r → (zeta·n)/(b·n) on ∂R (209 (iv); A6 checks this exactly for omega = g(n·y)).
   - C^{2nu} = [X^2, X^nu] at first order is eps(i Theta^{2a} d_a(zeta^nu cos) − i Theta^{nu a} d_a(zeta^2 cos)) = −2i eps sin(q·y)(zeta^nu b^2 − zeta^2 b^nu). This is exact, because [x^mu, f] = i Theta^{mu a} d_a f for linear x.
   - Contracting with n gives the stated amplitude b_2(zeta·n) − zeta^2(b·n).
4. **Gauge modes and teeth.** For zeta = lambda b we get r = lambda and zeta^2 = lambda b_2, so v = 0 (A4 gauge, off2). Teeth: A4 is nonzero in each of these cases:
   - zeta_J ∥ b_J non-gauge;
   - b_2 = 0 with zeta^2 ≠ 0;
   - zeta_J = 0 with zeta^2 ≠ 0;
   - large b_2.
5. **Transported time operator.** With Xi' = (zeta^2/2b_2) Xi_cos, we have [Xi', M_{y_2}] = (zeta^2/2)(M_cos S_b + S_{−b} M_cos) = zeta^2 J_cos. So J^X_2 = e^{eps Xi'} J_2 e^{−eps Xi'} + O(eps^2) (A5).
   - A first-order eigen-distribution of J^X_2 is delta(y_2 − t) plus terms on y_2 = t ± b_2 with coefficient ∝ zeta^2/b_2. These are "fuzzy" fibres.

### (ii) b_2 = 0 (exact construction)

The setup is a bounded real antisymmetric Xi acting at fixed x^2 with [Xi, 1_R] = T_w (r2, F1: acting at fixed x^2 is a hypothesis, not a consequence of [Xi, 1_R] = T_w, which fixes Xi only modulo operators commuting with 1_R). Xi_h with b in Pi is fibred, so [Xi, M_{y_2}] = 0 and O_eps acts on each slice.

1. **Momenta.** O real orthogonal implies that O⊕O preserves sigma. The CCR automorphism alpha_eps(phi(f)) = phi(Of), alpha_eps(pi(g)) = pi(Og) exists on the Weyl algebra.
   - Symplectic complement: sigma((Of_1, Og_1), (Of_2, Og_2)) = sigma((f_1,g_1),(f_2,g_2)). So the complement of O(V) is O(V^sigma), and V = L^2(R)⊕L^2(R) has complement L^2(R^c)⊕L^2(R^c).
   - Teeth (B3t, B3t2): O on the fields only, or the symmetric map 1 + eps T, breaks sigma at O(eps).
2. **State.**
   - The fields smeared with O e_i, i in R, have covariance (O^T C O)_RR.
   - Since O^T C O = C + eps[C, Xi] + O(eps^2), the first-order covariance is (C_1 + [C_0, Xi])_RR.
   - The chain rule then gives the exact sum of the state part and the cut part for every functional differentiable at C_0|_R.
   - Lattice checks: B4 (= vacuum of O^T K O on R; this is 210 (i)), B6 (purity) and B7 (dS = dS|state + dS|cut to FD accuracy, with both parts nonzero).
   - An off-default lattice (L16, b = (1,−3), bond perturbation) passes.
3. **Commutation with ad_1.** [Xi_h, d_2] = M_{d_2 h} S_b − S_{−b} M_{d_2 h}, which is 0 iff d_2 h = 0. Only the fibre at x^2 = 0 is used, as in B (the ad_1 commutation in B justifies the cylinder, but the restricted state uses one slice).

### (iii) b_2 ≠ 0

1. **Support obstruction (exact).**
   - **Hypothesis class (H):** Euclidean section; one mode with b_2 ≠ 0 and T_kappa ≠ 0; the slice is a hypersurface family Sigma_eps, differentiable in eps, with Sigma_0 = Pi; the region at first order is obtained by applying the cut to distributions supported on Sigma_eps.
   - T_kappa(f ⊗ delta_{x^2=t}) is supported on x^2 = t ± b_2, and b is eps-independent. The eps→0 limit of the support of the first-order term would have to lie in Pi, so T_kappa δ_Pi = 0, which contradicts T_kappa ≠ 0.
   - The compression E T_kappa E is 0 for every b_2 ≠ 0 (C3), and it equals T_kappa at b_2 = 0 (C3t). The compression is therefore discontinuous in b_2 and unphysical.
   - The fibres of J^X_2 are spread over x^2 ± b_2 by (i).5, so the tuple-free time operator does not evade (H).
2. **Flow part (positive).**
   - Xi_h = 2 D_{h̄b} + R_b is a Taylor identity valid for every b. [Xi_h, 1_R] = T_w holds for the cylinder (C1, with b_2 = 1 and 2).
   - [2 D_{h̄b}, 1_R] is the wall form −∫_{∂R×ℝ} 2h̄ (b·n) phi̅ psi, with n ∈ Pi, so it involves only b·n = b_J·n.
   - Take h̄ on Pi extended x^2-independently, as 210 (i) does with its slice operator. Then V = 2h̄ b_Π + 2h̄ b_2 e_2.
   - The flow pulls back the constant-block data, which is smooth on the base. Z_n on the fixed cover with pulled-back data equals Z_n on the cover branched along the flowed edge (diffeomorphism invariance of the heat trace). The pulled-back data need no lift, which avoids the singular lift of a non-tangent field at the branch locus.
   - (r2, F2) That the replica traces of the vacuum for the image of R *are* these cover integrals is a prescription: B's path-integral reading (L3497-3502) is for regions of Pi, and a Euclidean-displaced surface carries no reflection-positive state. Only the equality of the two cover integrals is exact.
   - (r2, F3) With h̄ frozen on Pi, the pair (y, y+b) carries cos(q.y − q_2(y_2 + b_2/2)), equal to cos(q.y) on all pairs iff q_2 = 0; for q_2 ≠ 0 only on pairs with midpoint on Pi. The flow part is then that of the slice data, not of Ṗ_omega off Pi.
   - The slice is carried to Sigma_eps = {x^2 = 2 eps h̄ b_2}, the transported slice.
   - The part 2h̄ b_2 d_2 is x^2-independent and hence P-odd. Its L_V G is P-odd (D2, symbolic), and B's lemma (L3796-3798: "a part that is odd under P and smooth across Pi, whose first-order contribution vanishes since P lifts to an isometry of the cover at the constant block") gives zero for every T_n(s). Since T_n(s) is linear in the perturbation and P is a cover isometry, δT = −δT.
   - What remains is the flow of 2h̄ b_Π. This is 211 (iii) with b replaced by b_Π. The normal component 2h̄(b·n) = cos(q·z)(zeta·n) + O(|b|^2) is b_2-independent.
   - Area cross-check (D1): a closed surface of Pi displaced along e_2 changes area only at O(eps^2), since Pi is totally geodesic for constant G. The teeth check D1t confirms that V^2 enters at second order.
3. **Slice independence.**
   - Every x^2-independent sigma e_2 is P-odd, so every first-order transported slice {x^2 = eps gamma(y_J)} is inert (r3: gamma, G1).
   - A tuple change e^{iεG} moves the reference time: the symbol of x'^2 is y^2 + eps(theta_0 dG)^2 (from 207 (ii): X has symbol y' + eps theta_0(A − dG) in the new calculus). The new slice is therefore y^2 = −eps(theta_0 dG)^2, a transported slice.
4. **Remainder.** R_b = O(|b|^3) shifts by b across Pi. The straight-segment lift is orthogonal on the cover, so conjugation by it alone changes no spectrum. That is not the 210 prescription, which conjugates only the slice operator. No prescription is given here.

### Fork record: hypotheses of the b_2 ≠ 0 obstruction, and what each relaxation gave

| Hypothesis | Relaxation | Explored here | Outcome |
|---|---|---|---|
| Sharp slice hypersurface | Replica-data presentation (flow + remainder) | yes | Flow part constructed on a transported slice and P-inert; remainder open |
| Slice from the reference tuple | Tuple-free time operator J^X_2 | yes | Commutes iff zeta^2 = b_2 r; its fibres are spread over ±b_2, so it gives no slice |
| Euclidean section | Lorentzian section (ass:lorentzian, Problem E): real-time shift by b_2 is unitary and causal, and the time-slice property puts phi(t=b_2) in the algebra of the |b_2|-thickened region | no (needs E) | open; positive-aimed |
| Sigma_0 = Pi | Mode-adapted tilted zeroth-order slice containing b | analysed | Changes the zeroth-order subsystem (edge lifted by O(1)); not taken |
| Single mode | Several modes | no | open, bottom |

Ranked open avenues (derivation-first):
1. **R_b for b_2 ≠ 0 on the frozen cone.** The cone C_n is invariant under rotations of the normal plane (n, e_2). With a lift that reduces to 211 (i) at b_2 = 0, the 211 (iv) evaluation should transfer with b_n → |b_⊥|.
   - Positive-aimed: it would complete A.O1-a.b2-nonzero.
   - The lift prescription must be fixed first. The naive straight-segment conjugation is trivial (see (iii).4).
2. **The first-order Gaussian state omega_eps.** This is the DN/half-space readings of B for the first-order operator of the matrix action, and differentiability of C_eps. It is the "state change at fixed cut" term, which (ii) now isolates exactly.
3. **Lorentzian time-slice route for b_2 ≠ 0.** It is gated on Problem E (ass:lorentzian). Findings that transfer to it: the support statement and the causal-thickening scale |b_2|.
4. **Centre / gauge-invariant subalgebra on alpha_eps(A^J_R).** alpha_eps maps the Gauss constraint data covariantly only if Xi commutes with the constraint. This is untouched.
5. *(Bottom; no-go-extension only)* A wider slice class for b_2 ≠ 0 in the Euclidean section.

### Literature

No external result is imported. The CCR/quasi-free automorphism facts are standard (orthogonal maps acting identically on fields and momenta preserve sigma), and verification is self-contained. SME scout R4 was checked: arXiv:1512.06484 is a fuzzy-sphere replica computation. It does not construct a slice or momenta, and it is used as a caution only (not independently re-fetched in this run).

## Claim classification

| # | Claim | Class |
|---|---|---|
| 1 | [J_2, Ṗ_omega] = −b_2 Xi_kappa and d/deps[J^X_2, P_omega] = Xi_u, on lines | established (exact identity; finite-matrix check) |
| 2 | Compatibility iff zeta^2 = b_2 r_b; Poisson form = vanishing amplitude of [X^2, n_mu X^mu] | established (exact) / expansion-level for the Poisson form (r = (zeta·n)/(b·n) at ∂R from 209 (iv)) |
| 3 | J^X_2 = e^{eps Xi'} J_2 e^{−eps Xi'} + O(eps^2) for b_2 ≠ 0 | established |
| 4 | b_2 = 0: slice = zero set of J_2, alpha_eps CCR automorphism, range algebra alpha_eps(A^J_R), symplectic complement, restricted covariance O^T C O | established (exact, for bounded Xi acting at fixed x^2 - a hypothesis per F1, satisfied by Xi_h with b_2 = 0) |
| 5 | Exact first-order decomposition state + cut for functionals differentiable at C_0 | established (chain rule); differentiability of the entropy in the continuum is an input |
| 6 | b_2 ≠ 0 support obstruction in class (H), stated for distributions (F5) | established (bounded no-go, class (H); kinematic only, silent on Lorentzian time-slice carriers) |
| 7a | Cover integral branched along the displaced edge = cover integral along ∂R with pulled-back data | established (diffeomorphism invariance of the heat trace) |
| 7 | Replica traces on the image of R are the cover integrals of 7a; flow part on the transported slice; time component P-inert for every T_n(s); L_UV^2 term = that of 1_{R_eps}(J) | conditional (cover-integral prescription, F2; differentiability of replica data; B's hypotheses for the area term, F4; 211 (iii) for b_Π) |
| 7b | For q_2 ≠ 0 the frozen-h̄ Xi_h reproduces kappa only on pairs with midpoint on Pi | established (one-line identity, F3); limits claim 7 to the slice data for q_2 ≠ 0 |
| 8 | Slice independence among first-order transported slices and tuples of the orbit (cut part, constant-block state) | conditional (as 7) |
| 9 | R_b for b_2 ≠ 0; omega_eps of the first-order operator; tangency; centre | unresolved |
| 10 | Diamond reading | uses ass:emergent-op; Pi as time slice uses ass:lorentzian (as in B) |

ass:dictionary is not used anywhere. Only the exact Moyal chart of the constant block (Weyl map at constant Theta) is used, as in 207-211. No fundamental metric is introduced: G is the constant-block effective metric of B, and the slice comes from the Jordan operator of a coordinate matrix.

## Proposed changes

### File `chapters/appH-microscopic-proofs.tex` (only change)

- **Anchor.** Insert immediately before the full anchor `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:`. It occurs exactly once (PRE L2855, the short form 9 times) and is directly preceded by the item-211 closer "…derive the proper-time limits or the dictionary assumption, and close nothing in Problem~A."
- **Kept text.** Nothing is replaced or removed.
- **Payload.** `payload_appH_r3.crlf.tex` (source `payload_src_appH_r3.tex`, LF; built from the r2 source by the three review-r2 snippets in `make_payload_r3.py`, diff in `diff_r2_r3.txt`; the r2 build is from r1 by `make_payload_r2.py`, diff `diff_r1_r2.txt`).
  - Labels used: `sec:status-B` (def appH:2885; now referenced twice, F4) and `ass:emergent-op` (def ch08:288), both verified with label_index. There are no new labels.
  - It closes with one scoped sentence ending "close nothing in Problem~A."

```latex
\paragraph{The slice, the momenta and the state on the range of \(P_\omega\) at first order (derivation within the class; not closure).}
Keep the notation of the three preceding paragraphs with the tuple \((J_1,J_3,J_4)\) and \(b_J\neq0\).
Write \(J_2\) for the Jordan operator of \(x^2\), the multiplication by \(y_2\), and \(J^X_2\) for that of \(X^2\); put \(\chi(y)=1_R(y_J)\), \(\Xi_u=\mathcal M_uS_b-S_{-b}\mathcal M_u\) for a function \(u\), and \(r_b(y)=\langle\zeta_J\cdot\partial\omega\rangle_y/\langle b_J\cdot\partial\omega\rangle_y\).
In the slice construction of Section~\ref{sec:status-B} the region is the fibre at \(x^2=0\) of a cut that commutes with \(J_2\).

(i) \emph{The Euclidean time and the cut.} On each line of item~(ii) of the third preceding paragraph, exactly,
\[
  [J_2,\dot P_\omega]=-b_2\,\Xi_\kappa ,\qquad
  \frac{\mathrm d}{\mathrm d\epsilon}[J^X_2,P_\omega]\Big|_{\epsilon=0}=\Xi_u,
\]
with
\[
  u(y)=\tfrac12\cos(q\cdot y)\bigl(\chi(y+b)-\chi(y)\bigr)\bigl(\zeta^2-b_2\,r_b(y)\bigr).
\]
Where \(\kappa\neq0\), \(P_\omega\) therefore commutes with \(J_2\) to first order only if \(b_2=0\), and with \(J^X_2\) only if \(\zeta^2=b_2r_b\) on the crossing pairs.
In the Poisson expansion of item~(iv) of the third preceding paragraph \(r_b=(\zeta\cdot n)/(b\cdot n)\) on \(\partial R\), and the condition is \(\zeta^2\,(b\cdot n)=b_2\,(\zeta\cdot n)\): the first-order commutator of \(X^2\) with \(n_\mu X^\mu\) is \(-2\mathrm i\epsilon\sin(q\cdot y)\bigl(b_2\,(\zeta\cdot n)-\zeta^2\,(b\cdot n)\bigr)\), and the condition is that it vanishes.
It holds for the gauge modes \(\zeta=\lambda b\), and fails for \(b_2=0\) unless \(\zeta^2=0\), and for \(\zeta_J=\lambda b_J\) with \(\zeta^2\neq\lambda b_2\).
For \(b_2\neq0\), \(J^X_2=e^{\epsilon\Xi'}J_2e^{-\epsilon\Xi'}+O(\epsilon^2)\) with \(\Xi'=(\zeta^2/2b_2)\,\Xi_{\cos(q\cdot y)}\), so at first order the fibres of \(J^X_2\) are spread over \(x^2\) and \(x^2\pm b_2\).

(ii) \emph{Modes with \(b_2=0\).} Take \(q_1=0\), and let \(\Xi\) be real, antisymmetric, bounded and acting at fixed \(x^2\), with \([\Xi,1_R(J)]=T_w\) for a bounded weight \(w\) on the crossing pairs, such as \(\Xi_h\) of item~(ii) of the preceding paragraph with \(h\) bounded, which gives \(w=\kappa\) cut off near the points where \(b\) is tangent to \(\partial R\).
Then \(\Xi\) commutes with \(J_2\), and so do \(O_\epsilon=e^{\epsilon\Xi}\) and \(\hat P_\epsilon=O_\epsilon1_R(J)O_\epsilon^{\mathrm T}\): the slice is \(\Pi\), the zero set of \(J_2\) as at the constant block, and the region is the fibre of \(\hat P_\epsilon\) at \(x^2=0\).
\(\hat P_\epsilon\) commutes with \(\mathrm{ad}_1=\mathrm i\theta_1\partial_2\) if \(h\) does not depend on \(y_2\), as when \(q_2=0\); only the fibre at \(x^2=0\) enters.
For test functions \(f\) of the fields and \(g\) of the momenta on \(\Pi\), with the symplectic form \(\sigma\bigl((f_1,g_1),(f_2,g_2)\bigr)=\langle f_1,g_2\rangle-\langle g_1,f_2\rangle\), the map \((f,g)\mapsto(O_\epsilon f,O_\epsilon g)\) preserves \(\sigma\), since \(O_\epsilon\) is real orthogonal.
It defines a quasi-free automorphism \(\alpha_\epsilon\) of the canonical commutation relations on \(\Pi\), and the algebra generated by the fields and momenta smeared in the range of \(\hat P_\epsilon\) is \(\alpha_\epsilon(\mathcal A^J_R)\).
The symplectic complement of its test functions is the image under \(O_\epsilon\) of that of \(\mathcal A^J_R\), the test functions in the range of \(1-\hat P_\epsilon\).
A map that acts on the fields alone, or a symmetric map such as \(1+\epsilon T_w\), changes \(\sigma\) at first order.
For every quasi-free state \(\omega_\epsilon\) on \(\Pi\) whose covariances \(C_\epsilon\) are differentiable in \(\epsilon\), the state \(\omega_\epsilon\circ\alpha_\epsilon\) on \(\mathcal A^J_R\) has the covariances \(O_\epsilon^{\mathrm T}C_\epsilon O_\epsilon\) restricted to \(R\), whose first-order change is the restriction of
\[
  \frac{\mathrm dC_\epsilon}{\mathrm d\epsilon}\Big|_{\epsilon=0}+[C_0,\Xi].
\]
The first-order change of every functional of the restricted covariances that is differentiable at \(C_0\) is therefore exactly the sum of the change of the state with the cut \(1_R(J)\) held fixed and the change of the cut with the state held fixed, the decomposition taken in item~(vi) of the third preceding paragraph.
For \(C_\epsilon=C_0\), the vacuum of the constant block, this is the identity of restricted states of item~(i) of the second preceding paragraph.

(iii) \emph{Modes with \(b_2\neq0\).} \(T_\kappa\) maps a distribution supported on the hyperplane \(x^2=t\) to distributions supported on \(x^2=t\pm b_2\), and \(b\) does not depend on \(\epsilon\).
Hence for no family of hypersurfaces \(\Sigma_\epsilon\) differentiable in \(\epsilon\) with \(\Sigma_0=\Pi\) does a cut with first-order derivative \(T_\kappa\neq0\) map the distributions supported on \(\Sigma_\epsilon\) to such distributions at first order; the compression of \(T_\kappa\) to \(\Pi\) vanishes for every \(b_2\neq0\) and is \(T_\kappa\) for \(b_2=0\).
By (i) the fibres of \(J^X_2\) give no such slice either.
The expansion \(\Xi_h=2\mathcal D_{\bar hb}+\mathcal R_b\) of item~(iii) of the preceding paragraph holds for every \(b\), \([\Xi_h,1_R(J)]=T_w\) holds for the cylinder over \(\partial R\), and the form \([2\mathcal D_{\bar hb},1_R(J)]\) involves \(b\) only through \(b\cdot n=b_J\cdot n\).
Take \(\bar h\) on \(\Pi\), extended independently of \(x^2\) as the operator at \(x^2=0\) is in item~(i) of the second preceding paragraph, and \(V=2\bar hb\); for \(q_2\neq0\) the weight of this \(\Xi_h\) equals \(\kappa\) only on the pairs whose midpoint lies on \(\Pi\).
To first order the flow of \(V\) carries \(\Pi\) to the transported slice \(\Sigma_\epsilon=\{x^2=2\epsilon\bar h\,b_2\}\) and \(\partial R\) to \(\partial R\) displaced by \(\epsilon V\); the replica traces of the vacuum of the constant block for the image of \(R\) are taken to be the cover integrals branched along the displaced edge, which equal those along \(\partial R\) with the data pulled back by the flow.
The part \(2\bar hb_2\,\partial_2\) of \(V\) does not depend on \(x^2\) and is odd under \(P\), so the data it pulls back are odd under \(P\) and smooth across \(\Pi\), and their first-order contribution to every relative heat trace vanishes, since \(P\) lifts to an isometry of the cover at the constant block, as in the paragraph on the relative heat trace at the constant block in Section~\ref{sec:status-B}.
Along the flow part, every \(T_n(s)\) therefore changes at first order as for the projection \(b-b_2e_2\) of \(b\) on \(\Pi\), for which item~(iii) of the preceding paragraph applies, and the \(\LUV^2\) term changes as that of \(1_{R_\epsilon}(J)\), since \(2\bar h\,(b\cdot n)=\cos(q\cdot z)\,(\zeta\cdot n)+O(\lvert b\rvert^2)\) does not involve \(b_2\).
The same holds for every transported slice \(\{x^2=\epsilon\gamma(y_J)\}\): at the constant-block state its first-order contribution vanishes.
A change of the tuple on the orbit, item~(ii) of the paragraph on the Weyl functional calculus, moves the slice \(x^2=0\) of the tuple to such a graph, with \(\gamma=-(\theta_0\partial G)^2\) on \(\Pi\), the index \(2\) denoting the component along \(x^2\), so the slices of the tuples of the orbit give the same first-order replica data.
The remainder \(\mathcal R_b\), of order \(\lvert b\rvert^3\), shifts across \(\Pi\); it is not a flow, it has no transported slice, and its lift to the cover needs a prescription that is not given here.

These are exact identities on lines in (i), with finite-matrix computations, an exact construction in (ii), with lattice computations of the symplectic form, the restricted vacuum, the complement and the first-order decomposition of the entropy, and in (iii) an exact support statement and, along the flow part, exact symmetry statements under the differentiability of the replica data, with the change of the \(\LUV^2\) term along the flow taken from Section~\ref{sec:status-B} under its hypotheses, and symbolic checks of the area and of the parity under \(P\).
The slice of (ii) is the zero set of the Jordan operator of the coordinate \(x^2\) of the constant block, not of \(J^X_2\), with which \(P_\omega\) commutes at first order only under the condition of (i).
They do not construct the state \(\omega_\epsilon\) of the first-order Gaussian operator, treat \(\mathcal R_b\) for \(b_2\neq0\), the points where \(b\) is tangent to \(\partial R\), the weight \(\kappa\) without a cutoff there, several Fourier components or orders beyond the first, the electric centre or a gauge-invariant subalgebra, identify the regions with diamonds without Assumption~\ref{ass:emergent-op}, derive the dictionary assumption, and close nothing in Problem~A.
```

### ch06: no change (decision D2 below)

The ch06 sentence at L162-164 ("The slice, the momenta and the state on such backgrounds, and with them the algebra, are not constructed; constructing them is part of Problem~A.") remains true as stated for nonconstant backgrounds. This package covers a first-order, single-mode, b_2 = 0 class for the cut part, plus the flow part for b_2 ≠ 0. No scope-statement change is proposed.

### Stale passages elsewhere

None. The "not treat ... modes with b_2≠0 ... the slice, the momenta or the state at first order" clauses of items 210 and 211 stay correct, because they describe those paragraphs. Items 209 (vi) and 210 (i) are referenced, not altered.

## Verification scripts

All files are in `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\298-a-pomega-slice-momenta-state\`.

- **`verify_298.py`.** Sections A (line model, criterion, teeth), B (b_2 = 0 lattice construction), C (b_2 ≠ 0 support and compression) and D (sympy area and P-parity).
  - Outputs: `verify_298.out` (default) and `verify_298_offdef.out` (`--offdef`).
  - The off-default set adds: an anisotropic non-radial omega; large b_2 = 1.4; zeta_J = 0 with zeta^2 ≠ 0; a second gauge mode with negative lambda; an L16 lattice with b = (1,−3), a different h and a bond-type state perturbation; and a lattice with b_2 = 2.
- **`make_payload_r2.py`.** r2 generator: applies the F1-F6 edit list to the r1 source (each exactly once, with an edit-uniqueness control), writes `payload_src_appH_r2.tex` and `diff_r1_r2.txt`, then pins PRE, anchor and context, runs the kit guards and the package guards with their positive controls (incl. backslash survival and a backslash-count balance r1 + edits = payload), and splices. Output in `make_payload_r2.out`.
- **`cert-r2.log`.** Out-of-repo compile certificate of the r2 spliced file.
- **`make_payload_r3.py`.** r3 generator: re-hashes PRE first, applies review-r2 snippets 1-3 to the hash-pinned r2 source (each exactly once, edit-uniqueness control), asserts the diff is exactly these 3 replacements, writes `payload_src_appH_r3.tex` and `diff_r2_r3.txt`, then checks the full anchor (count 1) and its context, runs the kit guards and package guards with positive controls (incl. backslash survival, backslash balance r2 + edits = payload), and splices. Output in `make_payload_r3.out`.
- **`cert-r3.log`.** Out-of-repo compile certificate of the r3 spliced file.
- **`build_proposal_r3.py`.** Builds this file from proposal-r2.md.
- **`build_proposal_r2.py`.** Builds this file from proposal-r1.md (exactly-once edits; latex block = r2 source; generator/cert output pasted verbatim).
- r1 artefacts (`make_payload_r1.py/.out`, `payload_*_r1*`, spliced-r1, `cert-r1.log`) are kept unchanged for audit.

### Reproduction pack

Run from the repository root:
```
python proposals/298-a-pomega-slice-momenta-state/verify_298.py           -> SUMMARY: 46 PASS, 0 FAIL
python proposals/298-a-pomega-slice-momenta-state/verify_298.py --offdef  -> SUMMARY: 79 PASS, 0 FAIL (off-default included)
python proposals/298-a-pomega-slice-momenta-state/make_payload_r3.py
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/298-a-pomega-slice-momenta-state/appH-microscopic-proofs-spliced-r3.tex --probe "The slice, the momenta and the state on the range" --probe "The Euclidean time and the cut" --probe "denoting the component along"
```

Expected invariants:
- **A1:** P_omega derivative = T_kappa, rel. err ≤ 3e-12.
- **A2:** [J_2, T_kappa] + b_2 Xi_kappa = 0, ≤ 3e-16.
- **A3:** [J^X_2, P]' = Xi_v (payload: Xi_u), ≤ 8e-14.
- **A4:** gauge |crit| ≤ 3e-11. Teeth are 0.11-0.50.
- **A5:** ≤ 1.5e-14.
- **A6:** r = zeta_n/b_n, i.e. 0.933333 and 8.400000.
- **B4:** O^T K O identity exact to 1e-8.
- **B6:** S = 1.76825252 (L14) and 2.56043947 (L16).
- **B7:** tot = −1.844720e-01 = state −2.570699e-01 + cut 7.259798e-02 (L14).
- **C2:** supports t in {b_2, −b_2 mod L}.
- **C3:** compression 0.0 for b_2 ≠ 0, and 0.975 for b_2 = 0.
- **D1:** d(det g)/deps|_0 = 4 Vn/a, with no V2 term.
- **D2:** parity odd, odd, even.

Expected r3 invariants: PRE 3bc5e5b6051d0c31bf5d5f2076e27388fffc354c / 1690206 B; r3 source a4ea85f0c17d0a5d14dc8116b970f79bd9331395 / 8821 B; INS 17e85c7215dcde06cd35acd2b29c80aefe747e91 / 8871 B (CRLF=49); POST 29d16eeef5a06d545306fbe46fc1fc2608a08d5a / 1699077 B; backslashes 588 + 4 = 592; anchor PRE L2855, payload POST L2855-2903; diff_r2_r3.txt 26 lines, 3 replacements; CERT PASS with 0 Overfull >2pt.

Superseded r2 invariants: INS b8a094acb8592b08022b8946412c747276a83d4e / 8818 B (CRLF=49); POST adf257f5dc69c9f31a2ed87486ab51e5bb4ec073 / 1699024 B; r2 source 04c107a353bc627f49f271ba6ff95bd95913f94c / 8768 B; backslashes 570 + 18 = 588; CERT PASS with 0 Overfull >2pt.

Generator output (verbatim, `make_payload_r3.out`):
```
PRE 3bc5e5b6051d0c31bf5d5f2076e27388fffc354c 1690206 B (re-hashed first, matches pin)
r2 source 04c107a353bc627f49f271ba6ff95bd95913f94c 8768 B (pinned)
EDIT S1-G2 applied exactly once (-1 B)
EDIT S2-G1 applied exactly once (+0 B)
EDIT S3-G1 applied exactly once (+54 B)
CTRL-FIRED edit-uniqueness
sigma: 3 sites left (symplectic form only); gamma: 2 sites (graph function)
r3 source a4ea85f0c17d0a5d14dc8116b970f79bd9331395 8821 B
diff r2->r3: exactly 3 changed sentence units, each = one snippet replacement
diff_r2_r3.txt written
anchor: full Missing-step anchor occurs exactly once (short form occurs 9 times)
CTRL-FIRED anchor-uniqueness
anchor context: preceded directly by the item-211 paragraph closer
CTRL-FIRED anchor-context
payload guards: CLEAN
CTRL-FIRED bom
CTRL-FIRED bare-lf
CTRL-FIRED bare-cr
CTRL-FIRED control-byte
CTRL-FIRED double-blank
CTRL-FIRED trailing-ws
CTRL-FIRED label:no-such-label-kit
CTRL-FIRED display-balance
CTRL-FIRED inline-balance
CTRL-FIRED brace-balance
CTRL-FIRED long-inline
CTRL-FIRED non-ascii
CTRL-FIRED start
CTRL-FIRED closer
CTRL-FIRED closer-count
CTRL-FIRED closure-claim
CTRL-FIRED process-language
CTRL-FIRED cite:NoSuchKeyKit1999
CTRL-FIRED new-label
CTRL-FIRED escape-tail
CTRL-FIRED inline-split
CTRL-FIRED double-backslash-cmd
CTRL-FIRED orphan-name
CTRL-FIRED token-count:\ref
backslash-survival: CLEAN
CTRL-FIRED backslash-survival
backslash count: r2 588 + edits 4 = 592 ; payload 592
status/hard-number tokens: CLEAN
CTRL-FIRED status-tokens
numbers in payload: [b'0', b'1', b'12', b'2'] ; unlisted: []
CTRL-FIRED number-provenance
verify_298.out: SUMMARY: 46 PASS, 0 FAIL
verify_298_offdef.out: SUMMARY: 79 PASS, 0 FAIL (off-default included)
CTRL-FIRED verify-summary-pin (default pin must not match the off-default file)
PRE   sha1 3bc5e5b6051d0c31bf5d5f2076e27388fffc354c  1690206 B
INS   sha1 17e85c7215dcde06cd35acd2b29c80aefe747e91  8871 B  CRLF=49
POST  sha1 29d16eeef5a06d545306fbe46fc1fc2608a08d5a  1699077 B
anchor PRE line 2855, POST line 2904
payload POST lines 2855-2903
['PRE   sha1 3bc5e5b6051d0c31bf5d5f2076e27388fffc354c  1690206 B', 'INS   sha1 17e85c7215dcde06cd35acd2b29c80aefe747e91  8871 B  CRLF=49', 'POST  sha1 29d16eeef5a06d545306fbe46fc1fc2608a08d5a  1699077 B', 'anchor PRE line 2855, POST line 2904', 'payload POST lines 2855-2903']
INS 17e85c7215dcde06cd35acd2b29c80aefe747e91 8871 B
POST 29d16eeef5a06d545306fbe46fc1fc2608a08d5a 1699077 B (= PRE + INS, recomputed by slicing and by canonical replace)
splice at PRE byte 425971, line 2855
```

Certificate (verbatim, `cert-r3.log`):
```
compile certificate (cert): out-of-repo copy of namcg-book7.tex, chapters/, bib/, figs/, frontmatter/, graphics
29d16eeef5a06d545306fbe46fc1fc2608a08d5a chapters/appH-microscopic-proofs.tex (1699077 B)
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 678 pages, 4744098 bytes
probe 'The slice, the momenta and the state on the range': 1
probe 'The Euclidean time and the cut': 1
probe 'denoting the component along': 1
throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
control (trailing space injected): git diff --check rc=2 -> FIRED
scratch trees removed: True
CERT PASS
```

r2 outputs (superseded, kept for audit):

Generator output (verbatim, `make_payload_r2.out`):
```
r1 source 96e6e611fe65557e0006828cfc97eadf13830f80 8480 B
EDIT F1   applied exactly once (+26 B)
EDIT F2   applied exactly once (+15 B)
EDIT F3   applied exactly once (+114 B)
EDIT F4   applied exactly once (+113 B)
EDIT F5   applied exactly once (+12 B)
EDIT F6a  applied exactly once (+2 B)
EDIT F6b  applied exactly once (+0 B)
EDIT F6c  applied exactly once (+0 B)
EDIT F6d  applied exactly once (+2 B)
EDIT F6e  applied exactly once (+2 B)
EDIT F6f  applied exactly once (+2 B)
CTRL-FIRED edit-uniqueness
r2 source 04c107a353bc627f49f271ba6ff95bd95913f94c 8768 B
diff_r1_r2.txt written
PRE 3bc5e5b6051d0c31bf5d5f2076e27388fffc354c 1690206 B
anchor: full Missing-step anchor occurs exactly once (short form occurs 9 times)
CTRL-FIRED anchor-uniqueness
anchor context: preceded directly by the item-211 paragraph closer
CTRL-FIRED anchor-context
payload guards: CLEAN
CTRL-FIRED bom
CTRL-FIRED bare-lf
CTRL-FIRED bare-cr
CTRL-FIRED control-byte
CTRL-FIRED double-blank
CTRL-FIRED trailing-ws
CTRL-FIRED label:no-such-label-kit
CTRL-FIRED display-balance
CTRL-FIRED inline-balance
CTRL-FIRED brace-balance
CTRL-FIRED long-inline
CTRL-FIRED non-ascii
CTRL-FIRED start
CTRL-FIRED closer
CTRL-FIRED closer-count
CTRL-FIRED closure-claim
CTRL-FIRED process-language
CTRL-FIRED cite:NoSuchKeyKit1999
CTRL-FIRED new-label
CTRL-FIRED escape-tail
CTRL-FIRED inline-split
CTRL-FIRED double-backslash-cmd
CTRL-FIRED orphan-name
CTRL-FIRED token-count:\ref
backslash-survival: CLEAN
CTRL-FIRED backslash-survival
backslash count: r1 570 + edits 18 = 588 ; payload 588
status/hard-number tokens: CLEAN
CTRL-FIRED status-tokens
numbers in payload: [b'0', b'1', b'12', b'2'] ; unlisted: []
CTRL-FIRED number-provenance
verify_298.out: SUMMARY: 46 PASS, 0 FAIL
verify_298_offdef.out: SUMMARY: 79 PASS, 0 FAIL (off-default included)
CTRL-FIRED verify-summary-pin (default pin must not match the off-default file)
PRE   sha1 3bc5e5b6051d0c31bf5d5f2076e27388fffc354c  1690206 B
INS   sha1 b8a094acb8592b08022b8946412c747276a83d4e  8818 B  CRLF=49
POST  sha1 adf257f5dc69c9f31a2ed87486ab51e5bb4ec073  1699024 B
anchor PRE line 2855, POST line 2904
payload POST lines 2855-2903
['PRE   sha1 3bc5e5b6051d0c31bf5d5f2076e27388fffc354c  1690206 B', 'INS   sha1 b8a094acb8592b08022b8946412c747276a83d4e  8818 B  CRLF=49', 'POST  sha1 adf257f5dc69c9f31a2ed87486ab51e5bb4ec073  1699024 B', 'anchor PRE line 2855, POST line 2904', 'payload POST lines 2855-2903']
INS b8a094acb8592b08022b8946412c747276a83d4e 8818 B
POST adf257f5dc69c9f31a2ed87486ab51e5bb4ec073 1699024 B (= PRE + INS, recomputed by slicing and by canonical replace)
splice at PRE byte 425971, line 2855
```

Certificate (verbatim, `cert-r2.log`):
```
compile certificate (cert): out-of-repo copy of namcg-book7.tex, chapters/, bib/, figs/, frontmatter/, graphics
adf257f5dc69c9f31a2ed87486ab51e5bb4ec073 chapters/appH-microscopic-proofs.tex (1699024 B)
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 678 pages, 4744021 bytes
probe 'The slice, the momenta and the state on the range': 1
probe 'acting at fixed': 1
throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
control (trailing space injected): git diff --check rc=2 -> FIRED
scratch trees removed: True
CERT PASS
```

## Decisions Taken

- **D1. Slice for b_2 = 0: the zero set of the reference J_2, not the tuple-free J^X_2.**
  - Reason: by (i) the cut commutes with J^X_2 only if zeta^2 = 0, and by (iii) transported slices are P-inert at first order. So the reference slice costs nothing for the first-order replica data, and the choice is recorded explicitly in the closer.
  - Rejected: (a) demanding a tuple-free slice, which would obstruct all zeta^2 ≠ 0 modes for no change in the first-order data; (b) the compression/pinching prescription, which is discontinuous in b_2.
- **D2. No ch06 payload.** The ch06 statement concerns nonconstant backgrounds and stays true. A first-order single-mode class does not warrant a scope-statement edit, and editing it would risk reading as partial closure.
- **D3. b_2 ≠ 0 decomposition.**
  - Chosen: record the bounded support obstruction together with the positive flow-part construction (transported slice + P-inertness), rather than an obstruction alone. This follows the fork directive and favours the derivation.
  - The flow uses the x^2-independent extension of h̄, consistent with 210 (i).
  - Rejected: (a) the mode-adapted tilted zeroth-order slice, because it changes the zeroth-order subsystem; (b) the Lorentzian route, because it is gated on E.
- **D5 (r2). F1-F5 applied verbatim; F6 taken.** No error found in any replacement (reasons in the response table). F6: renaming to u, r_b removes the clash with 210's v = ±b and 210 (iv)'s r at no risk (local symbols only, no label). Title kept: it names the object (range of the first-order cut) and the body defines P-hat_eps precisely. Rejected: a new numerical check for F1/F3, since F1 is now a hypothesis and F3 is a one-line identity recorded above, so a script would test nothing new.
- **D6 (r3). Snippets 1-3 of review-r2 applied verbatim, nothing else.** gamma is the least loaded free letter (unused in the payload and appH L2590-3900); "Euclidean time" matches B's L3625 tier. Rejected: renaming the symplectic form instead, which would touch three sites rather than two and depart from the reviewed snippet.
- **D4. Not constructing omega_eps here.** The first-order Gaussian operator's half-space states belong to B's readings. Item (ii) isolates their contribution exactly, which marks the next calculation precisely without expanding this package past its evidence boundary.

## Milestone assessment

Routine. This is a PROGRAMME-CONDITIONAL sub-lemma inside a first-order single-mode class. No critical-path step is derived.

## Status-label recommendation

- The current critical-path list (ch17 `sec:ch17-done` and the appH ledger labels) is A, B, C, D1, E, F, G-derived and N.
- Affected label: Problem A only, and it is unchanged: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- No label change is proposed.

## Author decision needed

None.

## Remaining open step

To close sub-problem 1 of route (b), slice, momenta, state and centre are needed on nonconstant backgrounds. This package leaves the following steps:
1. R_b for b_2 ≠ 0. A cover lift prescription that reduces to 210/211 at b_2 = 0 is needed, then the frozen-cone evaluation (rotation of the normal plane).
2. The first-order state omega_eps of the matrix Gaussian operator, with differentiable covariances.
3. The tangency set, with kappa unbounded there.
4. Several modes and second order, and then the nonperturbative background.
5. The centre and gauge invariance of alpha_eps(A^J_R).
6. Sub-problem 2 (the H_D identification without ass:emergent-op) and the full route (b) chains.

## Special instructions for the gatekeeper

- **Re-derive these items:**
  - (i) the Xi_v coefficient, including signs. In particular, the S_{−b} coefficient −v(y−b) uses kappa(y−b) at the lower point of the pair (y−b, y).
  - the C^{2nu} amplitude.
  - Xi' and the factor zeta^2/2b_2.
- **Check the P-inertness argument in (iii)** against B's L3796-3798 lemma. That lemma is stated for "data ... odd under P and smooth across Pi". The x^2-independent extension of h̄ is what makes 2h̄ b_2 d_2 P-odd; a y_2-dependent extension would not be.
- **Do not assert any of the following:**
  - that P_omega itself (as a 4D projection) has a slice for b_2 ≠ 0;
  - that R_b is controlled;
  - that omega_eps is constructed;
  - that the reference slice is tuple-free.
- **Off-default:** run `--offdef`, and if possible your own lattice with b not along a lattice axis and a q_2 ≠ 0 weight.
- **Note:** the review-295-r2 "breaks commutation with ad_1" wording is corrected in the Target section only. No manuscript text depends on it.
- **3(a) full scan:** the payload adds no labels, no citations and no status tokens, and it touches only the appH insertion point.
- **r2:** the changes are exactly the 11 exactly-once edits listed in `diff_r1_r2.txt` (F1-F5 verbatim, F6a-f notation). Please check that the F6 rename u/r_b is complete (no residual v/r in (i)) and that the F3 clause is consistent with the q_2 = 0 statement on ad_1 in (ii).
- **r3:** the only payload changes are review-r2 snippets 1-3, each exactly once (`diff_r2_r3.txt`). Per review-r2, an r3 check needs only the diff, the new hashes and CERT PASS (0 Overfull >2pt).
