MATH PASS: PROVISIONAL-VERDICT AWRR | MILESTONE none | FLAGS none | findings 6

# Gatekeeper math + reproduction + cert pass, proposal 298 r1 (proposed ordinal 212)

Scope of this pass: mathematics, reproduction pack, own off-default checks, generator/kit/POST, compile certificate,
tiering/emergence/closer/labels. The mandatory 3(a) full scan (5th item) and the final verdict are separate passes.
This pass did NOT perform a full scan.

## Source reading (this pass)
Digest + targeted reads. `make_digest.py --check`: DIGEST CURRENT (not taken as evidence of freshness; PRE re-hashed).
Read in full: appH L1-24 (A ledger label), L2599-2853 (items 207-211), L2855-2882 (Missing step), L3493-3522 (locality
paragraph, head: reflection-plane reading), L3599-3700 (Jordan cut, slice, ad_1, nonconstant backgrounds), L3702-3803
(relative heat trace at the constant block, kinked doubled data, P-reflection lemma L3795-3798); ch06 L120-190
(sec:ch6-modular, def:rhoD); ch17 L680-729 (gating, sec:ch17-done, A item).
Problem A, verbatim (appH L16-17): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
Completion: PROGRAMME CONDITIONAL." Target (ch17 L721-723): ass:dictionary derived, or the other chains re-derived
without it. Gating (ch17 L691-693) re-derived: A upstream of B/F. No discrepancy among ledger, ch17, ch06.

## Reproduction (all match the pack)
- verify_298.py default: SUMMARY 46 PASS, 0 FAIL; output identical (EOL-normalised) to verify_298.out.
- verify_298.py --offdef: SUMMARY 79 PASS, 0 FAIL; identical to verify_298_offdef.out.
- make_payload_r1.py: output identical to make_payload_r1.out; payload and spliced file SHA-1 unchanged by the re-run.
- payload_kit selftest: SELFTEST PASS (23 positive controls fired).
- Independent POST (own Python, canonical replace(anchor, INS+anchor)):
  PRE 3bc5e5b6051d0c31bf5d5f2076e27388fffc354c / 1690206; full anchor count 1 (short form 9);
  INS ae11df1e80d6fc8870db8b2c20cc7b561069a6f1 / 8530 (49 CRLF, 0 bare LF/CR, ASCII, no BOM, ends CRLF CRLF);
  POST 4ab2b6f8cc14eae04ea96891375a81c06917b63b / 1698736; spliced-r1 file == POST bytewise.
  Anchor directly preceded by the item-211 closer "...and close nothing in Problem~A.\r\n\r\n".
  Markdown latex block == INS (LF-normalised, modulo trailing blank line); 570 backslashes in both (no escape eating).
- Cert re-run (out-of-repo, own scratch dir): rc=[0,0,0,0]; 0 undefined cit/ref, 0 multiply defined; Overfull hbox
  total 0, >2pt 0; 678 pages; probe 1; diff --check rc=0, control FIRED; CERT PASS.
- Labels: sec:status-B (appH:2885), ass:emergent-op (ch08:288) exist; no new labels; no citations.

## Independent re-derivation
Conventions: b = (1/2) Theta q, so b^2 = (1/2)Theta^{21} q_1 = -(1/2) theta_1 q_1; q.b = 0; T_k = M_k S_b + S_{-b} M_k;
Xi_v = M_v S_b - S_{-b} M_v; kappa = (1/2)(chi(y+b)-chi(y)) cos(q.y) r (equal to 209 (ii)'s kappa).

(i) [M_{y2}, M_k S_b] = -b_2 M_k S_b; [M_{y2}, S_{-b} M_k] = +b_2 S_{-b} M_k, so [J_2, T_k] = -b_2 Xi_k. VERIFIED.
J_cos = (1/2)(cos*phi + phi*cos) = M_cos (1/2)(S_b + S_{-b}) from e^{iqy}*phi = e^{iqy}phi(y+b), phi*e^{iqy} = e^{iqy}phi(y-b).
First-order [J^X_2, P]: S_b coefficient -b_2 kappa(y) + zeta^2 (1/2)cos (chi(y+b)-chi(y)) = v(y); S_{-b} coefficient
b_2 kappa(y-b) + zeta^2 (1/2) cos (chi(y-b)-chi(y)) = -v(y-b), using cos(q.(y-b)) = cos(q.y). So = Xi_v. VERIFIED.
Poisson: [x^mu, f] = i Theta^{mu a} d_a f exactly for linear x; [x^2, cos] = -2i b^2 sin, zeta^2 [cos, x^nu] = 2i zeta^2 b^nu sin;
C^{2nu} = -2i eps sin(q.y)(zeta^nu b^2 - zeta^2 b^nu); contracted with n: -2i eps sin (b_2 (zeta.n) - zeta^2 (b.n)). VERIFIED,
and with r = (zeta.n)/(b.n) the vanishing is zeta^2 = b_2 r. Gauge zeta = lambda b: r = lambda, zeta^2 = lambda b_2: holds.
b_2 = 0: forces zeta^2 = 0. VERIFIED.
Xi' = (zeta^2/2b_2) Xi_cos: [Xi_cos, M_{y2}] = b_2 (M_cos S_b + S_{-b} M_cos) = 2 b_2 J_cos, so [Xi', J_2] = zeta^2 J_cos and
e^{eps Xi'} J_2 e^{-eps Xi'} = J^X_2 + O(eps^2). Xi' real antisymmetric. VERIFIED (factor and sign).

(ii) b_2 = 0 (q_1 = 0): Xi_h with b in Pi acts at fixed x^2. O = e^{eps Xi} orthogonal; (O+O) preserves
sigma((f1,g1),(f2,g2)) = <f1,g2> - <g1,f2>. Bogoliubov automorphism alpha_eps; algebra of the range of
O 1_R O^T = alpha_eps(A^J_R); symplectic complement O(L^2(R^c)+L^2(R^c)). Covariances of omega_eps o alpha_eps:
O^T C_eps O (blockwise), derivative C' + [C_0, Xi] (O^T = e^{-eps Xi}). VERIFIED. The state+cut split is then the chain
rule for a functional differentiable at C_0|_R: exact for the two-parameter family (C_eps, O_eps). Symmetric 1+eps T
and fields-only maps break sigma at O(eps): VERIFIED by hand.
ad_1: [M_h S_b, d_2] = -M_{d_2 h} S_b; commutes iff d_2 h = 0. VERIFIED.

(iii) Support: T_k(f (x) delta_{x^2=t}) supported on x^2 = t +- b_2 (b eps-independent). If P_eps maps D'(Sigma_eps)
to D'(Sigma_eps) with Sigma_0 = Pi, the eps-derivative of P_eps u_eps is T u_0 + P_0 u' with u' supported on Pi
(possibly normal derivatives) and P_0 fibred; T u_0 is supported off Pi, so T u_0 = 0 for all u_0 on Pi, contradicting
T_k != 0. Obstruction VERIFIED within (H): Euclidean section, one mode, b_2 != 0, T_k nonzero on Pi-supported
distributions, slice = differentiable hypersurface family with Sigma_0 = Pi, region = image of Sigma_eps-supported
distributions. It is purely kinematic (support); it says nothing about dynamical (time-slice) carriers.
Flow: Xi_h = 2D_{hbar b} + R_b holds for every b; [2 hbar b_2 d_2, 1_R(J)] = 0 for the cylinder, so the form depends on
b.n = b_J.n only. VERIFIED. V^2 = 2 hbar b_2 x^2-independent: L_V G has delta g_{2j} = G_22 d_j V^2, P-odd, smooth across
Pi (D2 sympy confirms, with even/odd controls). P (x^2 -> -x^2) fixes Pi, lifts to the cover (phi -> -phi on the cone),
so a linear first-order response satisfies dT = -dT = 0: B's lemma (L3796-3798) applies as stated. VERIFIED.
Area: no first-order V^2 term (Pi totally geodesic for constant G): VERIFIED (D1, D1t teeth).
Tuple change: symbol of x'^2 = y^2 + eps (theta_0 dG)^2, so slice y^2 = -eps (theta_0 dG)^2. VERIFIED (sign agrees).

(d) For q_2 = 0, q_1 != 0: b_2 != 0 and kappa is y_2-independent, so T_k commutes with d_2 (shifts commute with d_2)
but [J_2, T_k] = -b_2 Xi_k != 0. The 295-r2 wording ("breaks commutation with ad_1") is imprecise; the proposal's
correction is RIGHT. It concerns a review's wording only; no merged text depends on it (not PRIOR-CLAIM-ERROR).

Own off-default checks (scratchpad own_check.py, independent implementation, full FD of the commutator, not the
decomposition): non-elliptic omega with curved level set, oblique b_J = (0.41,-0.17), b_2 = -0.9: rel.err 9.6e-14
(|pred| 5.8e-2); gauge lambda = -0.8: |pred| 2.8e-11 (abs err ~1e-14); b_2 = 0, zeta^2 != 0: 4.4e-14 (|pred| 0.23);
zeta^2 = 0, b_2 = 0.5: 1.3e-13 (|pred| 0.25). Claim (d) on a 2D periodic (s,t) lattice with b = (2,3):
|[T_k, ad_1]| = 0 for q_2 = 0 and 3.45 for q_2 != 0; [J_2,T_k] + b_2 Xi_k = 3e-15 on non-wrapping pairs vs |[J_2,T_k]| = 24.5.
Teeth in the pack: A4 (4 nonzero cases), B3t/B3t2, B7t, C3t, D1t, D2 controls all fire. Coverage gap: no check exercises
the J_2-commutation hypothesis of (ii) for a general Xi (see F1); the P-inertness is symbolic parity of the data plus B's
lemma, not a computed heat-trace response (acceptable; tiered as conditional).

## Status of 209 (vi), 210, 211
The split is exact for the restricted covariances of the family omega_eps o alpha_eps on the range of
P-hat_eps = O_eps 1_R O_eps^T (derivative T_w, bounded w), not for P_omega itself; differentiability of the entropy /
replica data remains an input, and omega_eps is not constructed. 209 (vi)'s input therefore keeps its status; its text
("At first order the slice, the momenta and the state are not constructed here; if ... differentiable") stays accurate,
as do the 210/211 "do not treat ... the slice, the momenta or the state at first order" clauses (they describe those
paragraphs). No supplement to 209-211 is required. ch06 L162-164 stays true (state not constructed; first-order class
only). No ch06 change needed.

## Findings
F1. Severity: major (false implication in manuscript text; trivial fix). Location: payload (ii), first two sentences.
Finding: "let Xi be real, antisymmetric and bounded with [Xi,1_R(J)]=T_w ... Then Xi commutes with J_2" does not follow:
any Xi' with [Xi',1_R]=0 can be added, and such diagonal blocks need not act at fixed x^2. True for Xi_h with b_2 = 0
and for [T_w,1_R(J)], which is what the construction uses. Required action:
Replace:
  Take \(q_1=0\), and let \(\Xi\) be real, antisymmetric and bounded with \([\Xi,1_R(J)]=T_w\)
with:
  Take \(q_1=0\), and let \(\Xi\) be real, antisymmetric, bounded and acting at fixed \(x^2\), with \([\Xi,1_R(J)]=T_w\)

F2. Severity: major (tiering). Location: payload (iii), sentence "To first order the flow of V carries ...".
Finding: "the replica traces of the vacuum of the constant block for the image of R are the cover integrals branched
along the displaced edge" is asserted. B's path-integral reading (L3497-3502) is for a region of the reflection plane Pi;
for a region on a Euclidean-displaced surface there is no reflection-positive state on that surface, so this is a
prescription (as 210 (i) itself says "are taken to be"). The second equality (pulled-back data on the fixed cover) is
exact. Required action:
Replace:
  the replica traces of the vacuum of the constant block for the image of \(R\) are the cover integrals branched along the displaced edge, equal to those along \(\partial R\) with the data pulled back by the flow.
with:
  the replica traces of the vacuum of the constant block for the image of \(R\) are taken to be the cover integrals branched along the displaced edge, which equal those along \(\partial R\) with the data pulled back by the flow.

F3. Severity: minor (scope). Location: payload (iii), "Take \bar h on \Pi, extended independently of x^2 ...".
Finding: with h-bar frozen on Pi, h(y) = h-bar((y+b/2)_J) carries cos(q_J.y_J - q_2 b_2/2), which equals cos(q.y) only when
q_2 (y_2 + b_2/2) = 0. So for q_2 != 0 the weight of this Xi_h equals kappa only on pairs whose midpoint lies on Pi;
for q_2 = 0 it reproduces T_kappa on the whole cylinder. The flow part is then that of the slice data, not of
dot P_omega off Pi. Required action:
Replace:
  and \(V=2\bar hb\).
with:
  and \(V=2\bar hb\); for \(q_2\neq0\) the weight of this \(\Xi_h\) equals \(\kappa\) only on the pairs whose midpoint lies on \(\Pi\).

F4. Severity: minor (tiering of closer). Location: payload closing summary, first sentence.
Finding: the L_UV^2 statement of (iii) rests on 211 (iii), i.e. on B's hypotheses for the area term; the closer lists
only "differentiability of the replica data". Required action:
Replace:
  along the flow part, exact symmetry statements under the differentiability of the replica data, with symbolic checks of the area and of the parity under \(P\).
with:
  along the flow part, exact symmetry statements under the differentiability of the replica data, with the change of the \(\LUV^2\) term along the flow taken from Section~\ref{sec:status-B} under its hypotheses, and symbolic checks of the area and of the parity under \(P\).

F5. Severity: minor (wording). Location: payload (iii), first sentence.
Finding: an L^2 vector is not supported on a hyperplane; the argument (and the next sentence) is about distributions.
Replace:
  \(T_\kappa\) maps a vector supported on the hyperplane \(x^2=t\) to vectors supported on \(x^2=t\pm b_2\)
with:
  \(T_\kappa\) maps a distribution supported on the hyperplane \(x^2=t\) to distributions supported on \(x^2=t\pm b_2\)

F6. Severity: minor (notation; optional). Location: payload opening and (i).
Finding: "Keep the notation of the three preceding paragraphs" then redefines v (210 uses v = +-b) and r (210 (iv) uses r as
the ratio with v_J, which has the opposite sign on pairs with v = -b). The local definitions are explicit, so not
wrong; consider a different letter for the weight function (e.g. \(u\)) or add "(here)" after the definitions.
The title "on the range of P_omega" is also slightly broad: the construction is on the range of P-hat_eps, whose
derivative is T_w with w cut off near tangency; the closer records the cutoff, so no action is required.

Claim (d) (correction of review 295-r2 wording): verified correct; no finding.
Emergence: no fundamental metric; G is the constant-block effective metric, the slice is a Jordan-operator zero set.
ass:dictionary not used; ass:emergent-op only in the closer's not-shown list. Process language: none found.
Closer: one scoped sentence ending "close nothing in Problem~A."; consistent with 207-211 house style. No status tokens.

## Scope of what is established (provisional)
Exact: (i) identities on lines, criterion zeta^2 = b_2 r and its Poisson form, J^X_2 conjugation formula; (ii) slice /
CCR automorphism / range algebra / complement / restricted covariance and the exact state+cut chain rule for the
P-hat_eps family (bounded Xi, b_2 = 0); (iii) support obstruction in class (H).
Conditional: flow-part P-inertness (differentiability of replica data; cover-integral prescription per F2); L_UV^2 term
along the flow (B's hypotheses via 211 (iii)); slice independence among transported slices/tuples.
Open: omega_eps; R_b for b_2 != 0; tangency; several modes/orders; centre; diamonds; dictionary. Problem A stays OPEN,
PROGRAMME CONDITIONAL; no label change. Not a breakthrough; milestone none.
Relaxations of (H) (ranked): (1) a cover-lift prescription for R_b reducing to 210/211 at b_2 = 0 (frozen-cone transfer);
(2) the first-order Gaussian state omega_eps (DN/half-space readings) feeding the now-isolated state term;
(3) Lorentzian time-slice carrier with |b_2| thickening (gated on E); (4) centre/Gauss-law covariance of alpha_eps;
(5) wider Euclidean slice classes (no-go extension, bottom).

## Provisional disposition
ACCEPT WITH REQUIRED REVISIONS: apply F1 and F2 (and F3-F5) verbatim; regenerate payload, re-run POST and cert.
Count: blocking 0, major 2, minor 4. PROGRESS first. OPEN 0/2.
