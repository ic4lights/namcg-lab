# Proposal 256-b-bounded-region-wedge, round 1

## Result

This package relaxes K2 of the item-255 bounded redirect. Bounded regions are taken to be small balls in a
reflection plane, which are the diamonds of `ass:EE` built from G. The package gives a positive, derivation-grade
sub-lemma with dynamical content. It is conditional and closes nothing.

Setting: Poisson limit, first order about the constant block, `G^{-1} = Theta Theta^T`, Euclidean section.

1. **(exact, every varpi) The linearised Ricci tensor of G is fixed by the linearised matrix equation of motion
   and delta-rho.**

       R1_{mu nu} = 1/2 d_mu d_nu tau - 1/2 (wbar_{mu a} d_a J_nu + wbar_{nu a} d_a J_mu),    R1 = Box_Gbar tau,

   - `tau = Thetabar^{ab} F_ab = -2 drho/rhobar`;
   - `J_nu = wbar_{a nu} frakJ1^a`;
   - `frakJ1` is the linearisation of the tree-level equation `frakJ^nu = rho^{-1} d_mu(rho G^{mu nu}) = 0` of
     the Moser paragraph. It is identically the linearised Yang-Mills equation of `eq:Smatrix`.

   On the `delta rho = 0` class, the linearised Einstein tensor of G equals `-sym(wbar grad J)`. So:
   - it vanishes wherever the linearised tree-level equation holds;
   - conversely (Fourier, `wbar` invertible), `R1_{mu nu} = 0` with decay forces `frakJ1 = 0`.
2. **(exact geometry) Fixed-volume area change of a small ball in a slice.** The ball can be the G-geodesic ball
   (relational) or the Gbar-ball fixed in the chart:

       dA(dD)|_V = -(2pi/15) l^4 R_Pi(p) - (pi/105) l^6 Lap R_Pi(p) + O(l^8),

   for both definitions. The linearised Gauss equation gives

       R_Pi = Box tau - th1^2 d2^2 tau - 2 d1 frakJ1^1    (slice x^2 = 0),

   so on `delta rho = 0` the fixed-volume area change is `(4pi/15) l^4 d1 frakJ1^1(p) + O(l^6)`. This is:
   - **zero on the linearised tree-level shell;**
   - **nonzero off it** (exact teeth at five theta pairs, including theta1 = -1).

   Over all reflection hyperplanes through all points, the order-`l^4` vanishing holds **if and only if**
   `R1_{mu nu} = 0`. With decay, that holds if and only if `frakJ1 = 0`.
3. **Entropy reading (premise P_A, not derived).** Premise P_A: the `LUV^2` term of `S_D` for a smooth bounded
   region is the flat-cone coefficient times `A_G(dD)`. This is the bounded-region extension of the DtN area
   formula. Under P_A, the fixed-volume stationarity of the `LUV^2` term of `delta S_D` on small balls, at first
   order on `delta rho = 0`:
   - **follows from** the linearised tree-level matrix equation;
   - and, over all reflection planes, **implies** it.

**Answer to the dispatch question.** Is the boundary term `-(2/theta2) oint_{dD} iota* varpi` forced to vanish by
the dynamics or by the fixed-volume condition? For a closed entangling surface `dD` it is **absent identically**
(Stokes), so neither forces it. The first-order area change of a closed surface is not a flux. Its fixed-volume part
is the curvature term above, and **the dynamics forces it to vanish, not the fixed-volume condition**:
- for geodesic balls, area and volume are separately unchanged on the shell;
- for chart balls, the fixed-volume combination removes only the gauge (boundary-displacement) part.

So K2 was the hypothesis that made the item-255 stationarity kinematic. Relaxing it gives dynamical content.

**Not established:**
- P_A (bounded-region Λ² area law in the Poisson-limit Gaussian theory) and its coefficient (F-gated);
- edge or corner terms of a cut of the matrix algebra;
- the modular Hamiltonian of a ball;
- the one-loop / matter balance;
- logarithmic and finite terms, second order, nonconstant backgrounds and Moyal corrections;
- `ass:EE`.

Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Target and status

- **Problem B: replica Ward identity** (appH L2199-2234, live sha1 880697581c...).
  - Ledger label (L2203-2205): *Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.*
  - Missing step (L2225-2234): derive `delta S_D = 0` for the allowed fixed-volume variations from the microscopic
    dynamics, and the area contribution and its relation to the emergent metric.
- **Chapter 17:**
  - L664-665 (item 5): "derive the fixed-volume tensor-block stationarity from the microscopic action, not only for
    conformal variations".
  - L707-710 (done-criterion): `ass:EE` no longer an assumption; fixed-volume variations include the non-conformal
    tensor block; no `ass:dictionary`.
  - L671-676: a B derivation that invokes `ass:dictionary` is DERIVED only after Problem A.
  - No discrepancy between ch17 and the ledger found.
- **Dependencies:**
  - the area coefficient is F-gated (appH L3101-3103, post-255 numbering: "the coefficient of delta A ... depends
    on the open Problem F");
  - the stationarity half is ungated (ledger ## 255 Follow-up leads (1)).
- **Frontier edge:** `B.stationarity-bounded-region-matrix-wedge-corner-term` (rank 10, chain-3 head, untried).
- **Classification of this package:** PROGRAMME-CONDITIONAL sub-lemma (derivation within the class).
- **Critical-path set re-derived from ch17 L707-735 and the ledger:** A, B, C, D1, E, F, G-derived, N. Unchanged.

## Source reading

**Mode:** digest + targeted reads. `make_digest --check` printed DIGEST CURRENT, which is vacuous on this dirty
tree, so the live appH sha1 was hashed directly: `880697581c5247a78c67c0dae838c3fc061cb2df` = PRE.

**Read in full:**
- appH L2196-2704: the B ledger entry, missing step, items 252-255 (counted family, the fixed-volume correction,
  normalisation, tip displacement, the cover w, the finite-twist and flux paragraph);
- appH L3089-3110 (which first law; the Problem-F dependence sentence) and L3186 (`eq:deltaA-G` use, Jacobson
  form);
- appH L3226 (`R_G^(1) = -2 Box delta ln rho`; consistent with `R1 = Box tau` here);
- appH L3354-3360 (Moser variables: the tree-level equation `frakJ`);
- appH L3487-3633 (Rényi trace, nonconstant-Theta modular flow, rotation-covariant `delta rho = 0` directions,
  DtN area formula, the `P_*` paragraphs);
- ch06 L40-120 (`ass:EE`, diamonds, `eq:vol-exp`) and L200-290 (`eq:first-law`, `eq:first-law-zero`,
  `def:allowed`);
- ch07 L160-215 (`eq:deltaA`, `eq:deltaA-G`);
- ch03 L139-170 (`eq:Smatrix`) and L340-360 (`ass:dictionary`);
- ch04 L320-335 (`ass:lorentzian`); ch08 L280-300 (`ass:emergent-op`);
- ch17 L650-712.

**Also read:**
- ledger ## 255 (via the frontier `post255_decision`, which quotes it);
- 255 proposal r1 (the K1-K6 fork) and r2, review-r2 (the Scope section and the open relaxations);
- frontier `recommended_next_target_post255` and the edge record;
- scout `reports/sme-scout-20261221-1544.md` S5.

`label_index.py` was run on `eq:deltaA-G`, `ass:emergent-op` and `ass:lorentzian`. No unreadable files.

## Research and reasoning

### 1. The objects (all at first order about the constant block)

**Background.**
- `Thetabar^{12} = theta1`, `Thetabar^{34} = theta2`, `wbar = Thetabar^{-1}`;
- `Gbar = (Thetabar Thetabar^T)^{-1} = diag(th1^-2, th1^-2, th2^-2, th2^-2)`.

**Deformation.**
- `omega = wbar + eps F` with `F = d varpi`. This is the class `delta omega = d varpi` of the rotation-covariant
  paragraph, without the rotation-invariance restriction.
- It corresponds to matrix deformations `delta X^a = Thetabar^{ab} varpi_b(X)`. Hamiltonian (gauge) directions give
  `F = 0`.

**Contractions.** Repeated indices are contracted with the matrix-model `eta = delta`, which is the coordinate
index (as the Moser paragraph notes). All identities below are identities of components in this chart.

**(I1)**
- `delta G = -(F wbar + wbar F)`;
- `tau := Thetabar^{ab}F_ab = -2 delta rho / rhobar`;
- `delta rho = -(theta1 F12 + theta2 F34)/(theta1 theta2)`, consistent with appH L3552;
- `Gbar`-trace of `delta G` = `4 delta rho / rhobar`, consistent with `sqrt G = rho^2`.

**(I4) Equation of motion.** The Yang-Mills equation `[X_nu,[X^nu,X^mu]] = 0` has Poisson limit
`Theta^{nu c} d_c Theta^{nu mu} = 0`. Its linearisation is `E^mu = Thetabar^{nu c} d_c deltaTheta^{nu mu}`.
- Exact: `E^mu = J_b Thetabar^{b mu}`, with `J_b = Gbar^{cd} d_d F_{bc}`, so `E = 0` iff `J = 0` (the Maxwell
  equation of `F` in `Gbar`).
- `check_frakJ.py` shows that the linearisation of the manuscript's `frakJ^nu = rho^{-1} d_mu(rho G^{mu nu})`
  equals `E^nu` identically, off `delta rho = 0` as well. So the payload is phrased in the manuscript's `frakJ`.

**(I2) Linearised Ricci identity.** Exact for generic `varpi` and symbolic `theta`:

    Ric1 = 1/2 dd tau + 1/2 (K^T wbar - wbar K),   K_ab = d_a J_b.

Derivation. Write `V_b = d^c h_bc`. Then `V_b = -1/2 d_b tau - (wbar J)_b`; this uses the Bianchi identity in the
form `Thetabar^{de} d_d F_be = 1/2 d_b tau`. The trace is `h = -2 tau`, and `Box F = K^T - K` (Bianchi again).
Inserting these into `Ric = 1/2(d_a V_b + d_b V_a - Box h_ab - d_a d_b h)` gives the formula. The index form in the
payload is the same identity (`check_frakJ.py`, with a sign tooth).

**(I3)**
- `R1 = Box tau`. On `tau = 0` the identity `Thetabar^{ab} d_a J_b = -1/2 Box tau` holds automatically, which is the
  Noether identity `d_mu E^mu = 1/2 Box tau`.
- The slice `x^2 = const` gives `R_Pi = Box tau - th1^2 d2^2 tau + 2 th1 d1 J2 = ... - 2 d1 E^1`. This was checked
  directly on the induced 3-metric, and checked against the linearised Gauss equation on all four coordinate
  slices.

Two slips were caught and corrected during the run and are recorded in the JOURNAL: the coefficient of `d2^2 tau`,
and the sign of `E`.

### 2. Geometry of small balls (Part B)

Take a flat 3-metric plus `eps h` and a ball about `p`.
- **Volume and area.**
  - `dV = int_B 1/2 tr h - oint dr`;
  - `dA = oint 1/2 (tr h - h(u,u)) - (2/l) oint dr`;
  - here `dr` is the first-order change of the geodesic distance, `dr = (l/2) int_0^1 h(t l u)(u,u) dt`.
- **The fixed-volume combination** is `dA - (2/l) dV`, so `dr` drops out: chart balls and geodesic balls have the
  same `dA|_V` (B4). This is the first-variation criticality of the round sphere for area at fixed volume.
- **Machine results** (generic symbolic degree-4 `h`):
  - `dA|_V = -(2pi/15) l^4 R(p) - (pi/105) l^6 Lap R(p)`, with no `l^2`, `l^3` or `l^5` terms (B1, B2);
  - geodesic balls alone: `dA = -(2pi/9) l^4 R - (pi/75) l^6 Lap R`, `dV = -(2pi/45) l^5 R - (pi/525) l^7 Lap R`.
    The leading terms reproduce `4pi l^2 (1 - R l^2/18)` and `(4pi/3) l^3 (1 - R l^2/30)`;
  - a pure gauge `h = L_xi delta` gives exactly zero (B5).
- **Comparison.** With `R_Pi = 2 G_00` on a time-symmetric Lorentzian slice, this reproduces the
  `delta A|_V ∝ G_00` structure the manuscript already imports from Jacobson2016 (appH L3186, ch07 `eq:deltaA-G`).
  Here it is derived, not imported. No citation is added.
- **All orders in l (proposal only, not in the payload).** Each coefficient of `dA|_V` is a linear, rotation- and
  linearised-diffeomorphism-invariant function of the jets of `h` at `p`. In 3D, Riemann is determined by Ricci,
  and linear O(3)-scalars built from `nabla^{2k} Ric` reduce to `Lap^k R`, by the linearised contracted Bianchi
  identity. So every coefficient is `kappa_k Lap^k R(p)`. This is checked for k = 0, 1 and argued for general k.
  The payload states only "through order l^6".

### 3. Assembly (Parts E, C, D)

**On `delta rho = 0`.** `dA|_V = (4pi/15) l^4 d1 frakJ1^1(p) + O(l^6)`.
- **E1 (off-shell teeth).** Generic degree-4 `varpi` with `tau == 0` (class dimension 245) was tested at five
  theta pairs `(1,1)`, `(1,2)`, `(2/3,5/2)`, `(3,1/7)`, `(-1,2)` and at two points. The `l^4` coefficient equals
  `-(2pi/15)(2 th1 d1 J2(p))` and is nonzero.
- **E2 (on-shell).** Degree-5 `varpi` with `tau == 0` and `J == 0` (dimension 324) was tested at three theta pairs:
  - `Ric1 == 0`;
  - the linearised Riemann (= Weyl) is nonzero, so the element is genuinely non-conformal and not pure gauge;
  - `dA|_V`, `dA_geo` and `dV_geo` vanish identically in `l`, as exact polynomials, at both points;
  - the chart-ball `dA` alone is nonzero (gauge part; tooth).
- **E3 (tooth for the `delta rho = 0` hypothesis).** `J = 0` with `delta rho != 0` admits `R_Pi != 0`.

**Converse (C1, C2, C3).**
- **Order `l^4` over all planes.** For the plane with unit normal `n`, the `l^4` coefficient is
  `-(2pi/15)(R1 - 2 Ric1(n,n))`. On `tau = 0`, where `R1 = 0`, vanishing for all `n` at `p` is `Ric1(p) = 0`
  (polarisation).
- **Fourier.** `sym(u ⊗ J^(k)) = 0` with `u = wbar k != 0` forces `J^(k) = 0` for `k != 0`. So `J` is a polynomial,
  hence zero if it decays.
- **Every plane is admissible.** Every hyperplane is a reflection plane of the Gaussian operators at the constant
  block. They act as `Box_Gbar` componentwise (appH L3488), so the half-space state exists for every hyperplane.
- **Off `delta rho = 0` (C3, proposal only).** With `G^{-1} = Theta Theta^T` exactly, `Ric1 = 0` with decay forces
  **both** `tau = 0` and `J = 0`. The reason is that `u = wbar k` is `delta`-orthogonal to `k` and independent of
  it, so `k k tau` cannot match `u J + J u`. Under P_A for `delta rho != 0` as well (which also depends on the K6
  prefactor convention, so it is not in the payload), all-plane `LUV^2` stationarity would therefore select the
  `delta rho = 0` class together with the tree-level equation. This is a lead only; see the avenues below.

**Cubic term (D1, D2).**
- `Tr(C[X,X]X)` sees only the totally antisymmetric part of `C`. This was checked numerically, with controls: a
  nonzero trace, and zero for `C` symmetric in its first pair.
- In 4D that part is `eps v`. The constant block makes the YM part vanish identically, while the cubic part is
  `∝ eps_{mn l s} Thetabar^{mn} v^s`, whose determinant is `16 th1^2 th2^2 != 0`.
- So the constant block is a tree-level solution only if `v = 0`, and the tree-level equation about it is the YM
  equation. This covers four coordinate matrices and a constant `C`. Transverse matrices are not treated.

### 4. Region definitions (the "matrix definition" asked for), and S5

**No new core definition is used.**
- **Relational.** The G-geodesic ball in the reflection slice is built from `G = (Theta Theta^T)^{-1}`, which comes
  from the commutators of the coordinate matrices in the Poisson limit. This is exactly the diamond of `ass:EE`
  ("constructed from the emergent metric"), read with `ass:emergent-op`, as the manuscript already does for the
  wedge (L3541).
- **Chart, spectral-projector type.** A ball fixed in the chart is a chart region like the existing wedge (uses
  `ass:dictionary`).
  - A matrix realisation is the spectral projector of
    `Q = th1^-2 (X^1)^2 + th2^-2 ((X^3)^2 + (X^4)^2)` on `[0, l^2)`. At the block background `Q` is a function of
    the commuting `X^1` and `N_34`.
  - In the Poisson limit its symbol is the indicator of a tube over `x^2`. The section of that tube by `Pi` is the
    Gbar-ball. This semiclassical reading is **not shown here** and is not put in the payload. The algebra of that
    projector and its entropy are not computed.
- **Independence of the choice.** Because `dA|_V` is identical for both balls at first order (B4), the result does
  not depend on this definitional fork.

**Edges and corners (S5).**
- A smooth ball boundary has no corner.
- Edge or "duplicated off-diagonal" contributions of a cut of the matrix algebra (Frenkel-Hartnoll,
  Hampapura-Harper-Lawrence, Mazenc-Ranard; scout S5, abstracts only, **not independently verified**) are not
  computed.
- Two bounded remarks (proposal only):
  - an edge density that is local in the induced G-geometry at leading order only renormalises the coefficient
    (F-gated), so it does not change the vanishing;
  - an edge density proportional to the signed symplectic flux `iota* omega` has first variation
    `int_{dD} iota* d varpi = 0` on closed `dD` (Stokes).
- Other edge densities (for example the unsigned flux) are open; see the avenues below.

### 5. Literature

- **No new citation; no BibTeX.**
- **Rivelles**, Phys. Lett. B 558 (2003) 191, arXiv:hep-th/0212262. Abstract verified: after the Seiberg-Witten
  map the gauge field defines a gravitational background.
- **Steinacker**, JHEP 0712:049 (2007), arXiv:0708.2426. Abstract verified: an effective metric determined by a
  dynamical Poisson structure, whose degrees of freedom are those usually read as U(1) gauge fields.
- Neither abstract states the Ricci identity (I2). Whether it appears in the paper bodies is **not independently
  verified**. The identity is derived here and machine-checked.
- **Jacobson2016** (in the bib) is mentioned only for comparison, in this proposal. The geometric coefficients were
  derived by script.

### 6. Comparison with the original target; fork analysis (directives 2026-10-15 / 2026-11-20)

**Original target:** `delta S_D = 0` for the allowed fixed-volume variations, derived from the microscopic
dynamics, including the non-conformal tensor block.

**What this gives.** At order `LUV^2`, under P_A, the fixed-volume stationarity of small balls is equivalent (all
planes, decay) to the linearised tree-level matrix equation on `delta rho = 0`. The class contains non-conformal
directions with nonzero Weyl tensor (E2). This is the correct logical structure: stationarity carries the field
equation.

**What it does not give:**
- P_A;
- the coefficient (F);
- the full `delta S_D` (log/finite terms; the modular expectation of the state);
- the one-loop balance;
- curved backgrounds;
- `ass:EE`;
- a DERIVED label (A gates `ass:dictionary`).

**Hypotheses of the present result:**
- (H1) Poisson limit;
- (H2) first order in eps;
- (H3) constant block background;
- (H4) `G^{-1} = Theta Theta^T` (or a rho-prefactor on `delta rho = 0`);
- (H5) Euclidean section, reflection planes;
- (H6) tree level, Yang-Mills term;
- (H7) P_A at `LUV^2`;
- (H8) pointwise `delta rho = 0` class.

**Ranked open avenues (positive-aimed first):**
1. **Relax H3: curved / nonconstant backgrounds.** Test whether `Ric1[G] = (delta rho terms) - sym(wbar grad J)`
   (or its covariant analogue) holds about tree-level solutions with `d Theta != 0`. This is ungated and directly
   relevant to full GR: the linearised vacuum Einstein equation of the emergent metric from the matrix equation of
   motion about curved backgrounds. It merges with the existing frontier edge
   `B.stationarity-nonconstant-theta-ww-dagger-phi-j`.
2. **Relax H7: derive P_A for bounded regions** in the Poisson-limit Gaussian theory, at least the locality of the
   `LUV^2` term (∝ `A_G(dD)` with a region-independent coefficient). Routes: heat-kernel locality on the replica
   of a smooth curved entangling surface with the fixed proper-time limits; or a matrix cut by the projector of
   `Q` with its edge sector. Ungated for locality; F-gated for the value.
3. **Relax H6: the one-loop balance.** On the one-loop shell `frakJ1` is the one-loop source, so the area term at
   fixed volume is `(4pi/15) l^4 d1(source)`. Compute the first-order modular expectation of the ball state and
   test the Jacobson balance. The structure is ungated; the `G_A` versus `G_T` coefficient match is F-gated (appH
   L3186).
4. **Relax H8: off `delta rho = 0`.** Observation C3: all-plane stationarity would force `tau = 0`, which would
   select the fixed-volume-density class. This needs P_A for `delta rho != 0` and the K6 convention fixed.
5. **Relax H2: second order.** Medium value.
6. *Record only (bottom):* other sectors and presentations (Dirac, `a^1 ± i a^2`). The only plausible outcome is the
   same statement.

**Upstream gating.** The coefficient is F-gated (appH L3101-3103), and the DERIVED label is A-gated (ch17 L671-676).

**What transfers to F:** the identity (I2). The coefficient comparison `G_A` versus `G_T` (L3186) can now use
`delta A|_V = (4pi/15) l^4 d1 frakJ1^1` instead of the imported `eq:deltaA-G` form, at the constant block.

## Claim classification

| # | Claim | Class |
|---|---|---|
| 1 | `delta G = -(F wbar + wbar F)`; `tau = -2 drho/rhobar`; `delta rho` formula | established identity (I1) |
| 2 | linearised `frakJ` = linearised YM equation `E` | established identity (check_frakJ) |
| 3 | `Ric1 = 1/2 dd tau - sym(wbar grad J)`; `R1 = Box tau` | established identity (I2, I3), Poisson limit, first order, constant block |
| 4 | `R_Pi = Box tau - th1^2 d2^2 tau - 2 d1 frakJ1^1`; linearised Gauss on 4 slices | established identity (I3, I4) |
| 5 | `dA|_V = -(2pi/15) l^4 R - (pi/105) l^6 Lap R + O(l^8)`, same for chart and geodesic balls | established (first-order geometry, generic degree-4 jets; B1-B5) |
| 6 | all-order `kappa_k Lap^k R` structure | established by argument, checked k = 0, 1 (proposal only) |
| 7 | on `delta rho = 0`: `dA|_V = (4pi/15) l^4 d1 frakJ1^1 + O(l^6)`; zero on shell, nonzero off | established within the class (E1, E2) |
| 8 | all-plane order-`l^4` vanishing iff `Ric1 = 0` iff (decay) `frakJ1 = 0` | established (C1, C2) within the class |
| 9 | constant block with a constant cubic coupling is a tree solution only if `C_antisym = 0` | established (D1, D2), four coordinate matrices |
| 10 | `int_{dD} iota* delta omega = 0`; (13)-element area change `= th1 th2 delta rho` | established identity (I5) |
| 11 | `delta S_D|_{LUV^2}` at fixed V equals the coefficient times (7) | **conditional** on P_A (input, not derived) |
| 12 | stationarity of the `LUV^2` term on small balls ⟸ / ⟹ (all planes, decay) linearised tree-level equation | **conditional** (P_A, H1-H8) |
| 13 | identification of balls with `ass:EE` diamonds and of G with the emergent metric | conditional on `ass:dictionary`, `ass:emergent-op`, `ass:lorentzian` |
| 14 | C3: all-plane stationarity forces `tau = 0` too | conditional observation (P_A off `delta rho = 0`, K6 exact), proposal only |
| 15 | spectral-projector reading of the chart ball | conjecture/mechanism (semiclassical), proposal only |
| 16 | edge terms, modular Hamiltonian of a ball, one-loop balance, log terms, curved backgrounds, `ass:EE` | unresolved |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex` (pure insertion; nothing replaced).

**Anchor:** insert immediately before the unique line

    \paragraph{The interface-deformed cone operator (model classification; not closure).}

- PRE: L2705, count 1, verified.
- It is directly preceded by the item-255 paragraph (PRE L2603-2703) and its blank line.
- The canonical splice is `post = pre[:i] + payload + pre[i:]`.
- All existing text is kept.

**Labels referenced (all exist, verified by `chapter_labels`):** `ass:EE` (ch06:71), `ass:dictionary` (ch03:346),
`ass:emergent-op` (ch08:288), `ass:lorentzian` (ch04:328), `eq:Smatrix` (ch03:143). No new labels; no `\cite`.

**Paragraphs cited by description (all exist):**
- "the paragraph on Moser variables" (L3354);
- "the paragraph on the R\'enyi trace of the constant-\(\Theta\) state" (L3487);
- "the paragraph on the replica cone coefficient" (L3153);
- "the paragraph on the Dirichlet-to-Neumann data" (L3565);
- "the paragraph on the response with the tip carried by a displacement of the background" (L2448);
- "the preceding paragraph" (item 255, L2603).

```latex
\paragraph{Small balls in a reflection plane: the fixed-volume area change and the linearised tree-level equation (derivation within the class; not closure).}
The preceding paragraph finds the first-order area of the whole plane \(\Sigma\) stationary by conservation of the
symplectic flux, without dynamical content. Keep the Poisson limit and first order in \(\varepsilon\) about the
constant block \(\bar\Theta\), with \(\omega=\bar\omega+\varepsilon F\), \(F=\mathrm d\varpi\) for an arbitrary
one-form \(\varpi\), and \(G^{-1}=\Theta\Theta^{\mathrm T}\), so that \(\delta G=-(F\bar\omega+\bar\omega F)\).
Repeated indices are summed with \(\delta\), as for the matrix index, and
\(\tau=\bar\Theta^{\alpha\beta}F_{\alpha\beta}=-2\delta\rho/\bar\rho\). The linearisation of the tree-level equation
\(\mathfrak J^\nu=\rho^{-1}\partial_\mu(\rho G^{\mu\nu})=0\) of the paragraph on Moser variables is
\(\mathfrak J^\nu_{(1)}=\bar\Theta^{\mu\alpha}\partial_\alpha\delta\Theta^{\mu\nu}\), the linearised equation of the
Yang--Mills term of Equation~\eqref{eq:Smatrix}. With \(J_\nu=\bar\omega_{\alpha\nu}\mathfrak J^\alpha_{(1)}\), the
linearised Ricci tensor of \(G\) is, for every \(\varpi\) (exact),
\[
  R^{(1)}_{\mu\nu}=\tfrac12\,\partial_\mu\partial_\nu\tau
  -\tfrac12\bigl(\bar\omega_{\mu\alpha}\partial_\alpha J_\nu+\bar\omega_{\nu\alpha}\partial_\alpha J_\mu\bigr),
  \qquad R^{(1)}=\Box_{\bar G}\,\tau .
\]
On the directions with \(\delta\rho=0\) the linearised Einstein tensor of \(G\) is therefore the symmetrised
derivative of \(J\), and it vanishes wherever the linearised tree-level equation holds. Conversely, since
\(u_\mu J_\nu+u_\nu J_\mu=0\) with \(u\neq0\) forces \(J=0\) and \(\bar\omega\) is invertible, Fourier transformation
shows that \(R^{(1)}_{\mu\nu}=0\) on \(\mathbb R^4\) with \(\delta\rho=0\) forces \(\mathfrak J_{(1)}=0\) whenever
\(\mathfrak J_{(1)}\) vanishes at infinity. At the constant block the Yang--Mills part of the equation of motion
vanishes identically. Only the totally antisymmetric part \(\epsilon_{\mu\nu\lambda\sigma}v^\sigma\) of a constant
\(C_{\mu\nu\lambda}\) among the four coordinate matrices enters Equation~\eqref{eq:Smatrix}, and the cubic part of
the equation is then proportional to \(\epsilon_{\mu\nu\lambda\sigma}\bar\Theta^{\mu\nu}v^\sigma\), whose matrix in
\((\lambda,\sigma)\) has determinant \(16\theta_1^2\theta_2^2\neq0\). The constant block therefore solves the
tree-level equation only if that part vanishes, and the tree-level equation about it is that of the Yang--Mills term.

\emph{Balls.} Let \(\Pi\) be the plane \(x^2=0\), the slice of the half-space state, with unit normal
\(n=\theta_1\partial_2\) for \(\bar G\), and let \(D\) be a ball of radius \(\ell\) about \(p\in\Pi\): either the
geodesic ball of the metric that \(G\) induces on \(\Pi\), which is defined by the configuration, or a ball of
\(\bar G\) fixed in the chart. For a first-order perturbation of a flat three-metric the change of the area of
\(\partial D\) at fixed volume of \(D\) is
\[
  \delta A_G(\partial D)\big|_V
  =-\frac{2\pi}{15}\,\ell^4R^{(1)}_\Pi(p)-\frac{\pi}{105}\,\ell^6\,\Delta R^{(1)}_\Pi(p)+O(\ell^8),
\]
with \(R_\Pi\) the scalar curvature of the induced metric, for both definitions. The sphere of \(\bar G\) is
critical for the area at fixed volume, so the first-order displacement of \(\partial D\) that separates the two
balls does not contribute (checked for generic perturbations of degree four, and zero for a perturbation generated
by a vector field).
By the linearised Gauss equation \(R^{(1)}_\Pi=R^{(1)}-2R^{(1)}(n,n)\), hence
\[
  R^{(1)}_\Pi=\Box_{\bar G}\tau-\theta_1^2\,\partial_2^2\tau-2\,\partial_1\mathfrak J^1_{(1)},
\]
exact and checked directly on the induced metric. On the directions with \(\delta\rho=0\),
\[
  \delta A_G(\partial D)\big|_V=\frac{4\pi}{15}\,\ell^4\,\partial_1\mathfrak J^1_{(1)}(p)+O(\ell^6),
\]
which vanishes through order \(\ell^6\) wherever \(\mathfrak J_{(1)}=0\) near \(p\), and is not zero for directions
with \(\delta\rho=0\) that violate the linearised equation. Directions with \(\delta\rho=0\),
\(\mathfrak J_{(1)}=0\) and a nonzero linearised Weyl tensor exist. For such \(\varpi\), polynomial of degree five,
at three pairs \((\theta_1,\theta_2)\) and two points, the area and the volume of the geodesic balls and the
fixed-volume combination for both definitions are unchanged at every \(\ell\). For polynomial \(\varpi\) of degree
four with \(\delta\rho=0\) alone, at five pairs including \(\theta_1=-1\), the coefficient of \(\ell^4\) equals the
displayed value and is not zero (exact arithmetic). With \(\delta\rho\neq0\) the terms in \(\tau\) remain, and
directions with \(\mathfrak J_{(1)}=0\) and \(R^{(1)}_\Pi\neq0\) exist.

\emph{All reflection planes.} At the constant block the scalar, connection and ghost operators act as \(\Box\) on
every component, as recorded in the paragraph on the R\'enyi trace of the constant-\(\Theta\) state, so every
hyperplane through \(p\) is a reflection plane of the Gaussian operators. For the hyperplane with unit normal \(n\)
the same expansion holds with \(R^{(1)}_\Pi=R^{(1)}-2R^{(1)}(n,n)\). On \(\delta\rho=0\), where \(R^{(1)}=0\), the
fixed-volume area changes at order \(\ell^4\) of small balls in all hyperplanes through all points therefore vanish
if and only if \(R^{(1)}_{\mu\nu}=0\), that is, for \(\mathfrak J_{(1)}\) vanishing at infinity, if and only if
\(\mathfrak J_{(1)}=0\).

\emph{Entropy.} Take as premise that the \(\LUV^2\) term of \(S_D\) for a smooth bounded region of a reflection plane
is the flat-cone coefficient of the paragraph on the replica cone coefficient times \(A_G(\partial D)\). This is the
extension to bounded regions of the area formula of the paragraph on the Dirichlet-to-Neumann data, and it is not
derived here. Then \(\delta S_D\big|_{\LUV^2}\) at fixed volume of \(D\) is that coefficient times the area change
above. Under this premise, at first order about the constant block and on \(\delta\rho=0\), the fixed-volume
stationarity of the \(\LUV^2\) term on small balls follows from the linearised tree-level equation, and over all
reflection planes and points, for \(\mathfrak J_{(1)}\) vanishing at infinity, it implies that equation.
For geodesic balls the vanishing does not use the fixed-volume
condition, since their area and volume are both unchanged where \(\mathfrak J_{(1)}=0\); for balls fixed in the chart
the fixed-volume combination removes the displacement of \(\partial D\). Unlike the whole plane, a closed surface
carries no flux term: \(\int_{\partial D}\iota^*\delta\omega=0\) identically, so the boundary term of the preceding
paragraph is absent. The area change is not a flux either, since an element of surface spanned by \(\partial_1\) and
\(\partial_3\) has relative first-order area change \(\theta_1\theta_2\,\delta\rho\), which is zero on
\(\delta\rho=0\) whatever \(F_{13}\). Where the tree-level equation carries a source, as for the one-loop equation of
the paragraph on the response with the tip carried by a displacement of the background, the area term at fixed volume
is proportional to the derivative of the source. Stationarity of \(\delta S_D\) then requires a compensating
first-order change of the state, which is not computed here.

These statements are for the Poisson limit, the Euclidean section, first order about the constant block,
\(G^{-1}=\Theta\Theta^{\mathrm T}\) or, on \(\delta\rho=0\), a prefactor depending on \(\rho\), the Yang--Mills term
for the tree-level equation, balls in reflection planes to the orders in \(\ell\) stated, and, for the entropy, the
premise stated. The balls are regions of the chart of the Poisson limit, which uses Assumption~\ref{ass:dictionary};
their identification with the diamonds of Assumption~\ref{ass:EE}, like that of \(G\) with the emergent metric, uses
Assumption~\ref{ass:emergent-op}, and the reading of \(\Pi\) as a time slice uses Assumption~\ref{ass:lorentzian}.
They do not derive the area premise for bounded regions or its coefficient, which depends on Problem~F. They do not
compute edge or corner contributions of a cut of the matrix algebra, the modular Hamiltonian of a ball, the
logarithmic and finite terms, second order, nonconstant backgrounds, Moyal corrections or the one-loop balance, and
they do not derive Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.
```

The block above equals `payload_src_r1.tex` (LF). `payload_r1_crlf.tex` is its CRLF form, generated by the kit.

**Stale passages elsewhere.** None are contradicted.
- The item-255 scope sentence ("They do not treat ... bounded regions ...", L2701) stays true of that paragraph.
- The Rényi paragraph's "do not treat ... wedge subsystems defined by spectral projectors or relational
  constructions" (L3512) also stays true; the new paragraph uses chart and G-defined balls.

No replacement is proposed.

## Verification scripts

All scripts are in `proposals/256-b-bounded-region-wedge/`. Run them from that folder; the generator runs from the
repo root. Each is under the 10-minute cap: A ~1 min, E ~1.6 min, the rest a few seconds.

| Script | Checks | Expected invariant output |
|---|---|---|
| `python -B verify256.py A` | I1-I5 on generic `varpi`, symbolic theta: `delta G`; `tau = -2 drho/rhobar`; the Ricci identity; `R1 = Box tau`; `R_Pi` on the `x2` slice (direct 3D) and Gauss on four slices; `E = J Thetabar`; `R_Pi = ... - 2 d1 E^1`; Noether identity; surface-element tooth | 29 PASS, `ALL REQUESTED PARTS PASS` |
| `python -B verify256.py B` | geodesic and chart balls, generic symbolic degree-4 `h`: `l^4` coefficient `-(2pi/15) R`; `l^6` `kappa6 = -pi/105`; geodesic `-(2pi/9)`, `-(2pi/45)`, `-pi/75`, `-pi/525`; chart = geodesic for `dA|_V`; pure gauge zero; teeth | 14 PASS |
| `python -B verify256.py C` | `u⊗J + J⊗u = 0 ⇒ J = 0`; `det wbar = 1/(th1 th2)^2` | 6 PASS |
| `python -B verify256.py D` | cubic trace depends only on the antisymmetric `C` (with nonzero and symmetric controls); `det = 16 th1^2 th2^2`; `v = 0` | 6 PASS |
| `python -B verify256.py E` | E1 off-shell teeth (5 theta pairs incl. `(-1,2)` × 2 points); E2 on-shell (3 pairs × 2 points; Ric = 0, Weyl ≠ 0, `dA|_V = dA_geo = dV_geo = 0` identically, chart `dA` ≠ 0); E3 `delta rho` tooth | 43 PASS |
| `python -B check_frakJ.py` | linearised `frakJ` = `E` identically; `J_nu = wbar_{a nu} frakJ^a`; index form of `Ric1`; sign tooth | 4 PASS lines |
| `python -B check_C3.py` | proposal-only C3: Fourier `Ric1(k) = 0 ⇒ tau = J = 0`, 6 random `k`; control with `u ∥ k` | `ALL PASS` |
| `python -B check_quoted_256.py` | 23 payload quotes matched to PASS lines; 4 perturbed-quote controls fire; sign and `l^6` consistency | `QUOTE-CHECK PASS (23 quotes, 4 controls)` |
| `python proposals/256-b-bounded-region-wedge/gen_payload_256.py` (repo root) | PRE pin, anchor uniqueness and adjacency, kit guards and all CTRL, backslash survival (4 corruptions), label words, single PROGRAMME, no label/cite, 4 displays, inline split, line length ≤ 120, scope-forbidden (6 controls), required phrases (8, with control), independent POST | see below |
| `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/256-b-bounded-region-wedge/appH-spliced-r1.tex --probe "Small balls in a reflection plane" --probe "fixed-volume area change"` | out-of-repo compile | `CERT PASS` |

**Reproduction pack (pasted kit lines):**

    PRE   sha1 880697581c5247a78c67c0dae838c3fc061cb2df  1432597 B
    anchor unique at PRE L2705; directly preceded by the item-255 paragraph (PRE L2603)
    payload guards: CLEAN
    CTRL-FIRED bom / bare-lf / bare-cr / control-byte / double-blank / trailing-ws / label:no-such-label-kit /
      display-balance / inline-balance / brace-balance / long-inline / non-ascii / start / closer / closer-count /
      closure-claim / process-language / new-label / escape-tail / inline-split / double-backslash-cmd / orphan-name
    CTRL backslash-survival FIRED (\rho -> CR+ho), (\theta -> TAB+heta), (\varpi -> VT+arpi), (\bar -> BS+ar)
    CTRL source-line-length FIRED ...; longest body line = 117
    CTRL required-scope FIRED on altered "it is not derived here"; 8 required phrases present
    POST recomputed independently by slicing: equal; blank-line joins on both sides verified
    INS   sha1 bf5278ba040ee2ab35608992d3af952e0635fce7  8508 B  CRLF=94
    POST  sha1 811d4b362543cdf039229012b8f3eb7f7af63ba7  1441105 B
    anchor PRE line 2705, POST line 2799; payload POST lines 2705-2798
    CERT: pdflatex; bibtex; pdflatex; pdflatex rc=[0,0,0,0]; undefined citations 0, undefined references 0,
          multiply defined 0; Overfull hbox: total 0, > 2.0pt 0, max 0.000pt; 601 pages;
          probe 'Small balls in a reflection plane': 1; git diff --check rc=0 (control FIRED); CERT PASS

**Byte accounting.** POST = PRE + 8,508 B = 1,441,105 B (1,432,597 + 8,508), as a pure insertion.

**File hashes (sha1):**

    831ef2d27da48f819688a8927848aab61e54a7ac  payload_src_r1.tex (LF)
    bf5278ba040ee2ab35608992d3af952e0635fce7  payload_r1_crlf.tex
    811d4b362543cdf039229012b8f3eb7f7af63ba7  appH-spliced-r1.tex
    678432155a4d06e45311c4d407e33253f1dc6b2d  verify256.py
    1a0bfa575e767b268ee100fa0d322fe11a746882  check_frakJ.py
    82417e5129f98b0d7e9cbd319737fca7fd97c4da  check_C3.py
    ab8333ddc80dfc4a7bd9d2811297ed926da3542a  check_quoted_256.py
    8bd99e6fd275192d800ce70c147955e9cdcd2a62  gen_payload_256.py
    a9575508... A / 30d2e5a8... B / 76ad2480... C / 0aac2266... D / ff38ee74... E outputs;
    04e815d9... check_frakJ_output; 59217898... check_C3_output; 40170801... check_quoted_256_output;
    de42052f... gen_output_r1; 2abe7ec8... cert_256_r1_output

**Parameter coverage and teeth.**
- **Theta:** symbolic in Parts A and C; in E, five rational pairs, including the anisotropic `(3,1/7)` and the
  negative `theta1 = -1`; two points, one off the origin.
- **Counterexample teeth:** off-shell nonzero `l^4` (E1); `delta rho != 0` with `J = 0` (E3); wrong coefficient
  `-(4pi/18)` rejected (B1); chart `dA` alone ≠ 0 (B4, E2); `F13` unconstrained while the area element is `∝ delta
  rho` (I5); opposite sign of the J term rejected (check_frakJ); `u ∥ k` control (C3); D controls.
- **Truncation vs limit:** the polynomial classes are exact (no truncation of a limit). The `O(l^8)` remainder is
  asymptotic for smooth `h`. The vanishing "at every `l`" is claimed only for the polynomial on-shell examples,
  where it is exact.

## Decisions Taken

- **D1 (region definition; no structural change).** I used ass:EE's own diamonds, namely G-geodesic balls in the
  reflection slice (relational, from Theta) read with `ass:emergent-op`, and chart balls (chart regions, as for the
  existing wedge).
  - I showed the result is independent of the choice (B4).
  - **No new core definition, assumption or scope statement is introduced, so source-reading 3(c) is not
    triggered.** The M5 pre-approval envelope is not needed.
  - Rejected: (a) defining a new "spectral-projector subsystem" axiom, which is a structural change and is
    unnecessary at first order; (b) the patch `D ⊂ Sigma` of item 255. It is not the boundary of a region, so it is
    not an entanglement region.
- **D2 (which bounded geometry).** I chose balls in a reflection plane, whose entangling surface is closed, instead
  of the patch of Sigma. This matches `ass:EE` (small balls, fixed 3-volume) and is the route that can carry the
  field equation. It favours the full-GR derivation.
- **D3 (dynamics).** I used the tree-level Yang-Mills equation as the matrix dynamics, and showed that a constant
  cubic coupling cannot coexist with the constant block as a tree solution (D2), so this is not a restriction at
  the constant block. The one-loop case is recorded as the open balance; it was not computed.
- **D4 (premise P_A stated, not hidden).** The bounded-region `LUV^2` area law is stated as a premise in the
  payload. It is not derived.
  - Rejected: citing a free-field area-law result. It would import a result for a different object (rule 3 and the
    invalid-inference list).
- **D5 (no new citations).** The Ricci identity is derived and checked, so no literature support is needed. The
  Rivelles and Steinacker abstracts are recorded in the proposal only.
- **D6 (C3 and the all-order `l` argument kept out of the payload).** C3 depends on the K6 prefactor convention and
  on P_A off `delta rho = 0`. The all-order argument is not machine-checked beyond k = 1. Both are kept in the
  proposal as leads. This is the smallest accurate payload.

## Milestone assessment

**Candidate M1 (partial).**
- It derives, not assumes, a sub-lemma of the B missing step: at order `LUV^2`, first order about the constant
  block, on `delta rho = 0` and under the stated premise P_A, fixed-volume stationarity of small-ball entropy is
  equivalent to the linearised tree-level matrix equation.
- It also gives an exact identity: the linearised Einstein tensor of G is the symmetrised derivative of the
  linearised matrix equation of motion on `delta rho = 0`.

**Not a BREAKTHROUGH.**
- `delta S_D = 0` is not derived for the stated scope;
- P_A is an unproved input;
- only the area term is treated;
- the one-loop balance, curved backgrounds and `ass:EE` remain open.

The gatekeeper decides.

## Status-label recommendation

- **Critical path (ch17 L707-735, ledger):** A, B, C, D1, E, F, G-derived, N.
- **Problem B:** remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. **No label change proposed.**

## Author decision needed

None.

## Remaining open step

To close B's original target one would still need:
1. **P_A for bounded regions.** At least the locality of the `LUV^2` term, derived in the matrix or Poisson-limit
   theory, including edge or corner terms of a cut of the matrix algebra.
2. **The full first-order `delta S_D` of a ball:**
   - the modular expectation term (state change);
   - logarithmic and finite terms;
   - the one-loop balance, where the tree equation is sourced.
3. **Extension beyond the constant block:**
   - curved and nonconstant backgrounds (ranked avenue 1);
   - beyond first order;
   - the Lorentzian reading without `ass:lorentzian`.
4. **The coefficient (Problem F), and Problem A** for a DERIVED label.
5. **`ass:EE`** as a lemma for the non-conformal tensor block.

## Special instructions for the gatekeeper

- **Re-derive the central identities.**
  - (I2): `Ric1 = 1/2 dd tau + 1/2 (K^T wbar - wbar K)`. A hand derivation is sketched in section 1.
  - (I3): `R_Pi = Box tau - th1^2 d2^2 tau - 2 d1 frakJ1^1`.
  - The ball coefficients `-2pi/15` and `-pi/105`.
- **Run off-default values.** For example, use `solve_class` with other theta and seeds, or `to_slice_orthonormal`
  at other points.
- **Must not be asserted:**
  - that `delta S_D = 0` (all terms) is derived;
  - that P_A is derived;
  - that the fixed-volume class is selected (C3 is proposal-only and conditional);
  - that the balls are matrix subsystems with a computed algebra or entropy;
  - that Rivelles or Steinacker contain (I2);
  - any label change.
- **Check the scope words.** "Directions with `delta rho = 0`" means the pointwise 4D class of appH L3552, which is
  stronger than fixed 3-volume. The geodesic-ball statements use the induced metric of the slice only, which the
  doubled-data convention of the DtN paragraph leaves unchanged on Pi.
- **Integrator instruction (on ACCEPT).**
  1. Check that the live `chapters/appH-microscopic-proofs.tex` has sha1 `880697581c5247a78c67c0dae838c3fc061cb2df`
     and 1,432,597 B. Note that items 252-255 are uncommitted; if the author has committed them, the bytes are
     unchanged.
  2. Insert the bytes of `proposals/256-b-bounded-region-wedge/payload_r1_crlf.tex` (sha1 `bf5278ba...`, 8,508 B,
     94 CRLF) immediately before the unique line
     `\paragraph{The interface-deformed cone operator (model classification; not closure).}`.
  3. Expect POST sha1 `811d4b362543cdf039229012b8f3eb7f7af63ba7`, 1,441,105 B, byte-equal to
     `appH-spliced-r1.tex`.
  4. Run `python scripts/build_check.py`.
