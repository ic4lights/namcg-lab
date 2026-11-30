# Proposal 146-b-h4-psi-dtn, round 1

## Result

The edge `B.nonblock-h4-psi-dtn` has two answers. They point in opposite directions, and the second is the positive data the B Missing step asked for.

1. **The (h4) obstruction is real at the level of states.** This holds in the 144 class: Gaussian order, first order about a constant block Theta-bar, rotation-invariant varpi, alpha = 1, n_D = 0, Dirichlet data on every component.
   - *Lemma 1 (elementary).* For Gaussian half-space preparations, "Psi_+ = Psi_- up to a transformation of a half-space that fixes the slice pointwise" is the same statement as "the Dirichlet-to-Neumann (DtN) data agree" (Q_+ = Q_-).
   - *Computation.* I computed the first-order DtN data of the two half-spaces exactly, as a Fourier-space local form (`dtn_r1.py`).
   - Scalar sector: Q_+ = Q_- for the 144 metric-P directions. A direction that violates the metric conditions fails (teeth).
   - Connection sector, direction with d varpi linear: Q_+ = Q_- under the componentwise (Schrödinger) identification. The chart-odd coupling is the gauge rotation M = x^2 A_2, which vanishes on the slice, so this is a genuine slice-fixing transformation. With the 144 reflection P (chart and matrix index), Q_+ and Q_- o P differ by a gauge rotation of the data that is nonzero on Sigma.
   - Connection sector, sampled degree-3 metric-only directions (nonconstant area density): both comparisons fail. Both odd parts of the coupling have nonzero first-order curvature. So no local fibre rotation relates the two half-spaces, and by Lemma 1 no slice-fixing transformation does.
   - For these directions the integral over the background is **not** the connection-sector reduced density matrix. The obstruction is not an artefact of the sufficient criterion P.
2. **The first-order area response of the connection sector does not need that equality (Lemma 2).**
   - At first order the Rényi entropies of the true reduced density matrix are evaluated on the fixed-state replica cover of the constant background. That is the P-doubled (more precisely, chart-reflection-doubled) state.
   - On that cover the heat kernel of the connection operator is (scalar kernel) x 1_fibre at every proper time. The fibre-antisymmetric coupling therefore has **zero insertion on every cover**, at every order in the cutoff.
   - The connection sector then responds as four scalar components with the doubled metric perturbation. By the half-turn symmetry only its P-even part enters, and that part equals delta G on Sigma.
   - Hence delta S_D at order Lambda^2 = (1/48 pi) sum_s w_s tr I_s Lambda_s^2 delta A_G(Sigma), for every sector and every rotation-invariant varpi. This includes the 144 directions with delta rho = 0, nonconstant area density and nonzero linearised Weyl tensor, where 144 recorded that its argument gives no connection-sector area response.
   - The same holds for the index-twisted gluing and for the transition matrix.
3. **Consequence for c_A - c_T.**
   - The connection area coefficient on nonconstant directions is its flat-cone value, so c_A - c_T = 4 (n_D = 0) persists beyond constant rescalings.
   - The part of the operator that breaks P is the coupling that carries rho^2 X. It enters **no** first-order Rényi entropy, at any order in Lambda.
   - A state-side contribution to the gap must therefore come from one of: a fibre-rotating gluing (holonomy), edge data of the gauge sector at Sigma, an unperturbed operator whose kernel is not fibre-diagonal (nonconstant backgrounds), or second order. This is a located gap, not a closure.

Nothing here closes Problem B, derives stationarity or ass:EE, or removes ass:dictionary.

## Target and status

- **Problem B.** Live ledger, appH L188-191: **OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL**, unchanged.
- **Missing step** (L211-220): derive delta S_D = 0 for fixed-volume variations, and establish the area contribution and its relation to the emergent metric without presupposing it.
- **ch17 gating** (L670-676, re-read): "A derivation of B or F that still invokes Assumption ass:dictionary is DERIVED only after Problem A is." This package uses the chart wedge of the Poisson limit (ass:dictionary) and G (ass:emergent-op). It is therefore PROGRAMME-CONDITIONAL and gated on A.
- **Original target of the edge.** review-144-r2 avenue 1, verbatim: "Relax (h4): test whether Psi_+ = Psi_- for the connection sector up to a transformation that fixes the slice pointwise, or compare the Dirichlet-to-Neumann data of the two half-spaces."
- **Classification:** PROGRAMME-CONDITIONAL. Discrepancies: none between the ledger and ch17.
- **Pin note.** The orchestrator's "eeb15cd3… / 957084 B" is the sha1 (sha256 8f1a5c40…). I re-hashed the live file before pinning, and it is unchanged.

## Source reading

- **Mode:** digest + targeted reads. DIGEST CURRENT, which is weak evidence on this dirty tree, so every anchor was re-grepped from live bytes. This is not a full scan.
- **appH read in full:** sec:status-B L186-697. That covers the ledger, the Missing step, the replica-insertion, cone-coefficient, contact, normalisation, gauge-parameter, fermion, edge/contact, order-Lambda^2, Moser, covariant, matrix-gauge, Schwinger-Dyson, measure, matrix-algebra-replica, Dirac, 139, 141 and 144 paragraphs.
- **ch17** L670-676.
- **Proposals:** proposals/144 review-r2 Scope/avenues and proposal-r2 hypotheses (h1)-(h7); sym_nonblock_r2.py conventions.
- **Reports:** sme-scout-20261129-2035 route B1; adversary-P-20261129-1605 B1-B4; adversary-P-20261129-1258 F1-F7; frontier.yaml edge entry.
- No unreadable files.

## Target choice

I kept the primary edge and did not switch. The early DtN result is negative: the obstruction is real. Under the fork rule I then asked which hypothesis the area response actually needs, and found it does not need (h4) at all at first order. That turns the package positive. `B.ncone-cellscale-tip` and `B.relational-wedge` stay queued. The second addresses ass:dictionary, which this package explicitly does not.

## Research and reasoning

### Setting and conventions

- **Background.** Theta-bar^12 = theta1, Theta-bar^34 = theta2, and omega = omega-bar + eps d varpi with the 144 rotation-invariant varpi.
- **Densities.** These are the 144 operators (rho-bar factored out, since delta rho = 0):
  - scalar: L_s = 1/2 G^{ab} d phi d phi;
  - connection: L_v = 1/2 G^{ab} da^m da^m + (c/2) a^n N^b_{nm} d_b a^m, with N^b_{nm} = Theta^{ab} d_a Theta^{nm}.
- **Coupling normalisation c.** Expanding -1/4 Tr[X,X]^2 in the Feynman gauge gives c = -2 in this convention. Every zero/nonzero statement is linear in c, and c = -2 and c = 1 are both run.

### Lemma 1: slice-fixing equivalence is DtN equality (established)

- Psi_H(f) = ∫_{a|=f} e^{-S_H} ∝ e^{-Q_H(f)}.
- A linear change of variables T on H with (Ta)|slice = a|slice has constant Jacobian and preserves the data. Hence Q_H[S∘T] = Q_H[S].
- Conversely, if Q_+ = Q_-, write a = u_f + a_0 with a_0|slice = 0. A map T_0 intertwining the two (positive) Dirichlet operators on a_0 exists, though it need not be local.
- So the review's two formulations coincide.
- **First-order formula.** delta Q_H(f,g) = ∫_H deltaL(u_f,u_g). The proof is stationarity at fixed data: the term proportional to the variation of the solution vanishes because that variation is zero on the slice.

### DtN computation (exact)

- **Data and solutions.** Take data e^{ik.y} with y = (x1,x3,x4). The solutions are u = e^{ik.y + tau K x2}, where K^2 = k1^2 + (theta2/theta1)^2 (k3^2+k4^2), tau = +1 on H- and -1 on H+.
- **Integration.** Polynomial coefficients y^alpha s^m integrate to (i d_{k'})^alpha delta(k+k') times m!/lambda^{m+1}, with the sign (-1)^m on H-, and lambda = K(k) + K(k').
- **Normal form.** All k'-derivatives are moved onto g-hat, giving the coefficients C_beta^{mn}(k). Two forms agree for all data iff all C_beta agree. They are compared exactly at k with rational K.
- **Criteria.**
  - OS: Q_+(f,g) = Q_-(Pf,Pg). This is the bra built with the 144 reflection P.
  - plain: Q_+ = Q_-, the Schrödinger pairing with a^mu identified componentwise.
- **Machinery teeth (D1).** For a pure gauge a -> e^{eps M} a, the prediction is Q_eps(f) = Q_0(e^{eps M} f):
  - zero if M|slice = 0;
  - i (theta1^2/2) M1 dK/dk_j if M|slice = M1 y_j.
  Both are reproduced exactly on both halves.
- **Reflection identity (D5).** Q_+[dO](f,g) = Q_-[P dO P](Pf,Pg) holds, so D_OS = 2 delta Q_+[dO_odd].
- **Results.** These are the D2-D4 entries of the reproduction pack.
- **Which criterion defines rho_D.** The plain one. The slice Hilbert space of the four real fields a^mu (Euclidean, eta = delta) carries the Schrödinger pairing, so the bra of Psi_- is conj Psi_- = Psi_-. The P-twisted pairing ∫Psi_-(Pf)Psi_-(f) is indefinite on F-odd states, where F = diag(1,-1,1,1). The 144 sentence "its reduced density matrix is the integral over the background doubled by P" is therefore exact for the scalar sector. For a^mu it describes the twisted pairing. The payload states which doubling it uses and that both give the same first-order result. I do not edit that sentence; see Special instructions.

### Lemma 2: first-order Rényi response (conditional on the class)

- **Replica on the doubled data.** Let rho_D be the H- integral glued to its chart reflection. Then Tr rho_D^n = Z_n[doubled data]/Z_1^n, and d_eps ln Z_n = -<I_n>_n is evaluated on the n-cover of the constant background.
- **The fixed-state replica.** By 139, at integer n the vector index is glued unrotated.
- **Coupling drop-out.** O_0 = Box x 1_4 and the gluing is the identity, so the regulated kernel is e^{-s O_{0,n}} = k_s^{(n)} x 1_4. The coupling insertion is Tr(N^b d_b e^{-sO}) = ∫ tr_fibre(N^b) d_b k_s = 0, because N is antisymmetric.
  - This holds at every proper time, hence at every order in Lambda.
  - With F-twisted gluing the kernel is diagonal in the F eigenbasis, and the result is again zero.
- **Scalar part, doubled.** The doubled scalar data are delta G_even + sgn(-x2) delta G_odd. The rotation by pi maps H- to H+, leaves the cover, the measure and delta G invariant (rotation covariance, 144 V5), and flips sgn. The second term therefore has zero insertion.
  - For the 144 metric-P directions delta G_odd = 0 already.
  - On Sigma, P acts trivially, so delta G_even = delta G there.
- **Lambda^2 term.** The flat-cone term (appH L289-298) applies to the rotation-invariant, bounded-coefficient perturbation delta G_even. Its first-order variation is (1/12)(1/n - n) tr I delta A_G/(4 pi s). This gives the displayed formula.
- **Lattice check** (`lattice_replica_r1.py`): a 2D cover with a two-component fibre, n = 2, 3, three masses, L = 3, 4, 5.
  - The antisymmetric coupling insertion is exactly 0 (identity and F gluing).
  - Teeth: a holonomy gluing and a zeroth-order fibre connection both give nonzero.
  - connection = 2 x scalar.
  - doubled = P-even part. The half-turn alone suffices: anisotropic hopping keeps the equality, while a half-turn-breaking potential and a non-R-invariant dX break it.

### Comparison with the original target and with integrated text

- The edge's literal question is answered by item 1.
- The B Missing step needs the area contribution. Item 2 supplies the connection-sector area response along the 144 directions, which the edge named as the aim.
- It is consistent with integrated statements:
  - rho^2 X is bounded on the cover and contributes no entropy (L321);
  - the fixed-state replica has alpha_v = 0 (L446).
- It is new in two respects: it holds on P-breaking nonconstant directions, and it holds at all orders in the cutoff for the first-order response.
- It **corrects** the clause "or its area response" in the 144 sentence (L694). That clause is too strong, because the first-order version of the 141 argument applies to the doubled state, now made explicit. This is a minor PRIOR-CLAIM-ERROR candidate; the replacement is below.
- It does not give stationarity. It matches F1: the first-order delta K does not enter.

### Literature

- No new citation. SME route B1 (Donnelly-Freidel 1601.04744; Faulkner et al. 1605.08072) was used as a lead only. Its expected form ("Psi_+, Psi_- differ by an edge-sector unitary") is **not** what I find. The difference is a whole-slice gauge rotation (degree-1 direction, OS criterion) or nonlocal (degree 3). I import nothing from those papers.
- Calderón-gauge results for connections are known in the literature, but I did not verify them and do not use them. The local-rotation exclusion here rests only on the explicit curvature check together with Lemma 1 and the DtN numbers.

## Fork list (no-go part, item 1)

The obstruction depends on these hypotheses:

| Hyp. | Content |
|---|---|
| H1 | first order |
| H2 | constant Theta-bar |
| H3 | rotation covariance |
| H4' | the pairing (plain or P-twisted) |
| H5 | fixed index |
| H6 | Gaussian / Poisson limit |
| H7 | n_D = 0 |
| H8 | Dirichlet data on all a^mu and ghosts |
| H9 | alpha = 1 |

Explored in this package:

- **H4'.** Both pairings fail for degree 3.
- **Local fibre rotation (H5 boundary).** Excluded by the nonzero odd curvature.
- **Bypass.** Lemma 2 makes the obstruction irrelevant to the first-order area term.

Ranked open avenues, derivation-first:

1. **Edge data of the gauge sector at Sigma (H8).** Define the edge sector relationally, from the Gauss constraint {x^a, a^a} of the matrix action restricted to Sigma, and compute its first-order area term. This is the only first-order, Lambda^2 slot left for the -4 kappa_X of the matrix-gauge paragraph (L538). It is positive-aimed. Adversary B3 governs it: no abelian identification may be imported.
2. **Second order (H1).** delta K and the DtN difference first enter here. Compare against c_T, which is itself a second-order quadratic form.
3. **Nonconstant background (H2), e.g. the 141 radial F.** The zeroth-order kernel is not fibre-diagonal there, so the coupling can enter at first order. This is positive-aimed; lattice L1 teeth show it is nonzero in principle.
4. **Dirac (H7).** With antiperiodic spin gluing the fibre is not identity-glued.
5. **Bottom, same no-go expected.** Other reflections or pairings, and alpha != 1 (the integrated gap is alpha-independent, L330).

## Adversary tests

- **B1 (specialisation).** Not a specialisation of the periodic log formula. The DtN data are new objects, and Lemma 2 is a structural drop-out statement valid at all cutoff orders. Its f-dependence is the full area functional delta A_G(Sigma), not a 2-jet.
- **B2 (hypothesis mismatches).**
  - The object is still the chart half-space wedge, not a small diamond. This is stated, and it is ass:dictionary-gated.
  - The variations are the 144 delta rho = 0 directions, which are fixed-volume-density (sqrt G = rho^2).
  - The order used is Lambda^2, the one the first law consumes.
  - The output feeds the area-term requirement only. It does not feed stationarity or the g^(0) -> g map.
- **B3 (edge-mode ambiguity).** No edge identification of any type is used or asserted. The result is for Dirichlet data without edge sector, and edge data are listed as excluded and as avenue 1. Donnelly-Wall therefore does not bind. The matrix operator is not Hodge, and the argument never uses Hodge structure, only fibre-diagonality of O_0.
- **B4.** Only the Lambda^2 coefficient is used, with one proper-time limit per operator. No finite term is claimed. The drop-out holds at every proper time, so it is scheme-independent.
- **F1 (order of delta K).** delta K enters delta S_D only at second order; I use exactly that. The output differs from the L551-555 linear functional and from the first-law identity: it is the evaluated Lambda^2 area coefficient of the true (doubled) state along P-breaking directions.
- **F2 (level).** Poisson limit, rotation-invariant varpi, wedge in the chart. The Weyl level is not used.
- **F3 (wedge definition).** It is the 141/144 chart wedge, not the 139 Weyl-symbol one and not a relational one. It does not duplicate `B.relational-wedge` or G(i).
- **F4 (algebra vs state).** delta varpi varies the background operators, hence the algebra-side data, and it is a scaffold (Theta) variation. I use the replica identity for the perturbed state, not the fixed-algebra first law, so the result is a response of the replica entropy and not of <H^(0)>.
- **F5.** The directions are 144's delta rho = 0 nonradial ones, not the smooth replica f = |z|^eps. There is no flux of grad ln rho through Sigma, so c_A^sm does not arise.
- **F6.** No Hislop-Longo and no BW beyond 139's constant-Theta-bar input.
- **F7.** The gating was re-read at ch17 L670-676.

## Claim classification

| Claim | Class |
|---|---|
| Lemma 1 (slice-fixing equivalence = DtN equality; first-order formula) | established |
| DtN results D0-D5 | established at the sampled (theta1, theta2), k points and directions (exact arithmetic); "for sampled directions of degree three" |
| No local fibre rotation for degree 3 | established (curvature) for the samples |
| No slice-fixing transformation for degree 3 | established given Lemma 1 and the D3 numbers |
| Coupling drop-out on the fixed-state cover | established, given the fixed-state replica (139 input) and alpha = 1 |
| Half-turn reduction of the doubled data | established |
| Lambda^2 area formula | conditional (flat-cone term, Poisson limit, Gaussian, ass:dictionary chart wedge, ass:emergent-op for G) |
| c_A - c_T = 4 on nonconstant directions | conditional, the same class |
| "the gap needs one of the four excluded ingredients" | conditional (a bound within the class, not a mechanism) |
| Plain pairing as the density-matrix pairing | input/decision (stated) |
| c = -2 | derivation sketch; results independent of c |
| Stationarity, ass:EE, G_T = G_A, the g^(0) -> g map | unresolved |

## Proposed changes

File `chapters/appH-microscopic-proofs.tex` (PRE sha1 eeb15cd337824e578acd750dab6067632c6d3883, 957084 B, re-hashed live).

**Change 1: insertion.** This goes immediately before the unique line beginning `\paragraph{Nearest published statements and the reduced-action charge mechanism` (count 1; it is preceded by the 144 closer and a blank line). The payload is `insert-r1.tex`, sha1 c0e3c7f576df3ce6aa240f1b3c1c64e500b6b4ac, 6934 B, CRLF, ASCII, one closer. Source:

```latex
\paragraph{Dirichlet-to-Neumann data of the two half-spaces and the first-order area response of the connection sector (conditional; not closure).}
... (full text: proposals/146-b-h4-psi-dtn/payload_src_r1.tex; the integrated bytes are insert-r1.tex)
... Problem~B remains open and PROGRAMME CONDITIONAL.
```

(The gatekeeper should read `payload_src_r1.tex` in full; it is the exact text.)

- Labels used, verified to exist: ass:dictionary, ass:emergent-op, ass:EE.
- No new labels, no citations, no `\ref` to new targets.

**Change 2: in-line correction of the 144 paragraph (L694),** exactly once.
- Old (167 B): `in this class the argument of the preceding paragraph therefore does not give its modular flow or its area response along nonconstant directions with \(\delta\rho=0\).`
- New (214 B): `in this class the argument of the preceding paragraph therefore does not give its modular flow along nonconstant directions with \(\delta\rho=0\), and its first-order area response is treated in the next paragraph.`
- The rest of the 144 paragraph is kept, including "its reduced density matrix is the integral over the background doubled by P". The new paragraph states the pairing explicitly.

**Expected POST:** `appH-spliced-r1.tex`, sha1 3b800da89cec2dd9cd1228f8918daa51071ca4f6, 964065 B = PRE + 6934 - 167 + 214.

## Verification scripts

| Script | Output | Checks |
|---|---|---|
| `dtn_r1.py` (sympy, ~2 min) | `dtn_r1.out` | D0-D5 (57 PASS, ALL PASS) |
| `lattice_replica_r1.py` (numpy, ~25 s) | `lattice_replica_r1.out` | L1-L3 (108 PASS, ALL PASS) |
| `make_payload_r1.py` | `make_payload_r1.out` | PRE pin, payload_kit guards, the ESC and TAIL guards with controls, the splices |
| `patch_gen_r1.py` | none | a helper that set the token minima in `make_payload_r1.py` (written to avoid a heredoc; it is idempotent) |
| `cert_r1.out` | | kit compile certificate |

**Reproduction pack** (repo root):

```
python proposals/146-b-h4-psi-dtn/dtn_r1.py
  expect: D0 x6 PASS (Q_+=Q_-oP, diag K t1^2/2); D1 x3 PASS (gauge prediction both halves);
          D3 constant rescaling: D=0; simplest: D_OS!=0, D_plain=0; deg-3 seed1 at (1,3),(1,1),(5/2,1/7): D_OS!=0, D_plain!=0,
          area density nonconstant; D2 teeth: scalar D!=0; D4 simplest: M|Sigma=[(0,1,-2*x4/3)] at (1,3);
          chart-only odd part = x2 A_2 pure gauge; deg-3 curvature nonzero (both odd parts); D5 PASS; "ALL PASS" (57 PASS)
python proposals/146-b-h4-psi-dtn/lattice_replica_r1.py
  expect: 108 PASS, "ALL PASS"; e.g. "L1 L=5 m=0.3 n=3 coupling dS_n = 0 ... (-0.0e+00)", teeth 4.49e-02 / 3.86e-01;
          "L2 ... (-0.241832 vs -0.241832)"; "L3 ... (-0.30523343 vs -0.30523343)"; half-turn teeth 1.89e-03
python proposals/146-b-h4-psi-dtn/make_payload_r1.py      [optional: NEWPRE_SHA1 NEWPRE_BYTES]
  payload guards: CLEAN ; ESC guard: CLEAN ; TAIL guard: CLEAN ; 24 CTRL-FIRED lines (19 kit + 5 proposal) ; 0 DEAD
  PRE   sha1 eeb15cd337824e578acd750dab6067632c6d3883  957084 B
  INS   sha1 c0e3c7f576df3ce6aa240f1b3c1c64e500b6b4ac  6934 B
  OLD   sha1 a7fbb908e9a9af9a1a06d41b2453a54fa309e851  167 B ; NEW sha1 ad115f5b068ffc16dca68d01fe86f9ae52bbd925  214 B
  POST  sha1 3b800da89cec2dd9cd1228f8918daa51071ca4f6  964065 B (= PRE + INS - OLD + NEW)
  SLICE-CHECK OK
  (the first PRE/INS/POST block printed by pk.splice_report is the intermediate post-insertion file reported
   against itself; the second block is authoritative)
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/146-b-h4-psi-dtn/appH-spliced-r1.tex --probe "first-order area response of the connection sector" --probe "is treated in the next paragraph"
  CERT: rc=[0,0,0,0]; undefined 0; multiply defined 0; Overfull hbox total 0 (max 0.000pt); 471 pages;
        probes 1/1; diff --check rc=0, control FIRED; CERT PASS
```

**Guard controls fired** (proposal-specific, each verified):
- `ESC count (\rho -> ho)`
- `ESC bare (\varpi -> varpi)`
- `ESC cr (\r byte)`
- `TAIL line start (artial)`
- `TAIL fragment (ef{)`

**Off-default parameters covered:**
- (theta1, theta2) = (1,3), (1,1), (5/2,1/7);
- c = -2, 1;
- two k points per pair;
- two random degree-3 seeds;
- lattice L = 3, 4, 5, mass 0.3/0.8/1.5, n = 2, 3.

## Decisions Taken

- **Kept the primary edge (no switch).** The negative half is turned into a bypass. Alternatives rejected: `B.ncone-cellscale-tip`, which does not touch the connection sector, and `B.relational-wedge`, which is ass:dictionary work queued separately.
- **Density-matrix pairing = Schrödinger (componentwise), with the P-twisted pairing also reported.** Reason: positivity. Both give the same first-order entropies, so no label or scope rests on the choice.
- **Coupling normalisation kept as a parameter (c = -2, 1).** The conclusions are linear in c.
- **Included a one-clause correction of the 144 sentence** rather than leaving contradictory text. It is the minimal edit; the alternative, a "superseded" note inside the new paragraph, was rejected as process-like.
- **No new citation.** Route B1 papers were leads only.

## Milestone assessment

Routine. This is a conditional sub-lemma (the area term of the connection sector on P-breaking directions) together with a located gap. It is not a critical-path derivation.

## Status-label recommendation

Critical path re-derived from ch17 L670-676 and the ledger: A, B, C, D1, E, F, G-derived, N. Affected labels: none. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Author decision needed

None.

## Remaining open step

To close B one still needs:
- fixed-volume stationarity from the microscopic dynamics;
- the area term with its coefficient matching c_T (the gap c_A - c_T = 4 at n_D = 0 remains);
- the map to the emergent metric without ass:dictionary or ass:emergent-op (gated on A).

The next package on this line is avenue 1: the relational edge sector of the symplectic gauge sector at Sigma, at first order and order Lambda^2.

## Special instructions for the gatekeeper

1. **Must not be asserted:**
   - that Psi_+ = Psi_- for the connection sector in general;
   - that the gap is resolved;
   - that the modular flow of rho_D is known;
   - any edge-mode value;
   - closure of anything.
2. **Re-check Lemma 2's fibre-diagonality claim.** It needs alpha = 1 (O_kappa is not fibre-diagonal) and identity or F gluing. The lattice teeth show it fails with a holonomy or a zeroth-order fibre connection.
3. **Re-check the half-turn step.** Rotation covariance of delta G is 144 V5, and the step needs only the half-turn.
4. **Check the D1 prediction independently.** It validates the Fourier normal-form machinery that all DtN zero/nonzero verdicts rest on.
5. **Judge the 144 correction (Change 2).** It is an edit to integrated text. Also decide whether the 144 wording "doubled by P" should be qualified for a^mu (P-twisted pairing). I did not edit it, to keep the change minimal, and the new paragraph makes the pairing explicit.
6. **Re-hash appH before integration** in case chain 145 lands first. Re-run `make_payload_r1.py NEWPRE NEWBYTES`. INS must stay c0e3c7f5… / 6934 B, and the OLD clause must still occur exactly once.
