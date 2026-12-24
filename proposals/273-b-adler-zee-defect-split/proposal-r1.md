# Proposal 273-b-adler-zee-defect-split, round 1

## Result

**Positive, exact (new identities).** For every closed nondegenerate omega (Poisson limit, eta = delta, four matrix coordinates), at every point and **off shell**:

- (I1) `Box_G ln rho - |V|_G^2 - Y = - d_nu J^nu`, where `Y = T_{lmn} T^{mln}`, `V = d ln rho`, and `d_nu J^nu` is the divergence of the tree-level current in the matrix chart.
- (I2) `X = -4 R_G + 6 |V|_G^2 - 10 Box_G ln rho - 2 d_nu J^nu`, where `X = T_{lmn} T^{lmn}`.

Both are **proved** in exact arithmetic over Q(theta1). The method is the item-265 reduction plus polarisation: 80 second-jet directions and 820 first-jet directions and pair sums, all with residual exactly 0. Teeth fire. Where `J = dJ = 0`, (I2) is the relation `X = -4R + 6|V|^2 - 10 Box ln rho`. The paragraph on Moser variables records that relation **numerically only** ("not proved").

**Consequence: the Adler-Zee split of the order-Lambda^2 induced coefficient.** For every closed omega, the induced density `(N_tot/6) rho R[g_rho] + kappa_X rho^2 X` equals, up to a divergence:

`sqrt(G) (c_T R_G + b |V|^2) + 4 kappa_X rho^2 V.J`, with `c_T = N_tot/6 - 4 kappa_X` and `b = 6 kappa_X - N_tot/4`.

So the coefficient of the Einstein term (the "Newton-constant" coefficient) is c_T on every background, not only on the two delta-rho = 0 modes about constant Theta. The c_T of the normalisation paragraph, and the value 1 of rho^2 X on those modes, now **follow analytically** from (I2) and the recorded eigenvalue -1/4.

Write `c_T = c_A + Delta`, with `c_A = N_tot/6 + n_D` the fixed-state replica area coefficient (the term (i), shared with the entropy). Then:

- **Delta = n_D - 4**, collecting the curvature-coupling (ii) and contact (iii) pieces.
- Per sector: scalars 0, ghosts 0, connection -4, Dirac +1.
- In the dilaton presentation above, Delta is entirely the curvature coupling r = -4 of rho^2 X plus the Dirac gluing term. The remainder has no curvature coupling.
- Delta is independent of the gauge parameter alpha (re-derived from (I2) on J = 0 backgrounds).
- The J-type gauge-function terms vanish with their first variations on the item-265 class.

**The defect split (answer to the target question).** On the item-265/266 class:

- The item-266 defect is the (i) term alone: `c = c_A Lambda^2/8pi`, by the locality paragraph.
- It splits exactly as `c_A dA|_V = c_T dA|_V + (c_A - c_T) dA|_V`, where:
  - the first piece is the fixed-volume variation of the Wald functional of the induced density;
  - the second is `-Delta dA|_V`, which is exactly the G_T/G_A gap `(1/G_A - 1/G_T) = (4 - n_D) Lambda^2/2pi`.
- Hence "the defect equals (ii)+(iii)" holds **iff c_T = 0**, that is N_s = 22 - 8 n_D. This includes (N_s, n_D) = (6, 2), where c_A = 2 and Delta = -2.
- Otherwise (ii)+(iii) is the fraction -Delta/c_A of the defect, and c_T dA|_V remains. No constant-coefficient area term (contact or edge) cancels that remainder.

**Identification, not supply.** The compensator demanded by item 266 is two objects:

- (a) an **entropy term of area coefficient Delta**. This is the same missing object as the G_T = G_A normalisation gap. The Gauss-law edge sector supplies -1 of it; n_D - 3 remains, with index weight kappa_X that no recorded edge multiplicity carries.
- (b) for c_T != 0, a **xi-term of the state** with c_T Lambda^2 S/16pi^2 in place of the stress.

Problem B's off-constant-block stationarity defect and the G_T/G_A gap are therefore one missing coefficient at order Lambda^2, plus (for c_T != 0) the Jacobson-type stress term at the induced normalisation. Nothing here supplies either. Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Target and status

- **Problem.** B, entanglement equilibrium / replica Ward identity.
  - appH Ledger label (L2202-2205), verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
  - ch17 L122-123: "*CRITICAL PATH; OPEN.* The fixed-algebra first-law identity is established, but not the required stationarity."
  - The two sources agree; there is no discrepancy.
- **Critical-path set** (re-derived from ch17 and the appH ledger): A, B, C, D1, E, F, G-derived, N. H, I and J are optional.
- **Original target.** appH Missing step (L2225-2234): derive from the microscopic dynamics δS_D = 0 for the allowed fixed-volume variations, and the area term and its relation to the emergent metric, without presupposing the metric. ch17 L125-137 adds: fixed-volume variations of the non-conformal tensor block, from the microscopic action; a specified map g^(0) -> g; no use of an existing metric; no import of Jacobson's hypothesis.
- **Dispatched sub-target.** Scout R1 sub-lemma (reports/sme-scout-20261222-1830.md, R1; frontier edge `B.lead-adler-zee-decomposition-of-item265-defect`, rank 10, untried).
- **Dependencies.**
  - Items 265, 266 and 270 (defect object and class).
  - The G_T/G_A normalisation paragraph (appH L4248-4253) and its successors (gauge parameter L4255; spin term L4273; replica prescriptions L4280).
  - Order-Lambda^2 contacts / Noether (L4380); local frame rotations (L4406); Moser variables (L4417); covariant variables (L4442); matrix gauge realisation (L4461).
  - The locality / Gauss-law edge paragraph (L4698).
  - The Problem-F coefficient set enters only through the recorded induced density (F-coupled; no F output used beyond the recorded formula).
- **Classification of the package.** PROGRAMME-CONDITIONAL: (I1) and (I2) are DERIVED (exact identities); everything built on them is conditional on the recorded density, the replica and the item-265/266 class. Closes nothing.

## Source reading

**Digest + targeted reads. Not a full scan.**

- **Digest state.** `make_digest.py --check` printed DIGEST CURRENT; the tree is dirty from integrations 266-272 awaiting the author's commit, so the check is vacuous.
- **Live pins re-hashed.** appH `79a3a97e6f377cb7890072627b5efd96d2cb9369` (1,529,941 B; matches the dispatch). bib `f41cd0c0461d0c7574b3d0dd38da216a6cd87629` (44,866 B).
- **Read in full:**
  - MILESTONE.md; scratch/digest.md (header and appH map).
  - appH L2195-2330: Problem B entry, Missing step, criterion, counted family.
  - appH L3481-3767: item 264 cut; items 265, 266, 270.
  - appH L4216-4294: replica cone coefficient; G_T/G_A normalisation, including the item-272 F8 sentence; gauge parameter; spin term; replica prescriptions.
  - appH L4380-4473: order-Lambda^2 contacts/Noether; local frame rotations; Moser variables; covariant variables; matrix gauge realisation.
  - appH L4698-4730: locality on the replica cover and the Gauss-law edge sector; edge integral.
  - ch17 L19-45 and L115-140.
  - ch06: ass:EE (L70-83); eq:first-law and the remainder paragraph; eq:ball-moment (L212-256).
  - Ledger blocks ## 265-## 272.
  - proposals/271-b-covariance-change/review-r1.md.
  - Scout reports/sme-scout-20261222-1830.md: sections 0-2 (R1, R6, R7), the ranking, and sections 4-7.
  - Frontier edge `B.lead-adler-zee-decomposition-of-item265-defect` and the post272 decision.
  - The item-265 scripts used (jet2.py, onshell2.py, prove_identity_field.py) and the 265 JOURNAL.
- **Not read:** ch07 sec:ch7-stress / sec:ch7-area. Not needed: the payload cites neither; the stress normalisation enters only through the appH normalisation paragraph, which was read in full, including F8.
- **Unreadable files:** none.
- `label_index.py ass:EE` was run; the use sites bearing on stationarity (appH Problem B paragraphs) were read.
- Labels used in the payload: `ass:EE` (ch06 L71) and `eq:first-law` (ch06 L221). Both exist, and the kit's label guard checked them.

## Research and reasoning

### 1. What the R1 sub-lemma means in this class

**Adler-Zee formula** (CMT arXiv:1412.6522, intro eq. (3)-(5), verified by reading the PDF text):

`Δ(4G)^{-1} = -[...]∫x²<Θ(0)Θ(x)> + [...]<O>`, with `O = δΘ/δR`.

CMT show that the Rosenhaus-Smolkin area formula (their eq. (4), the first law with the Rindler modular Hamiltonian) equals the first term only (eq. (5)). Contact terms in Euclidean correlators and curvature couplings enter the Newton constant but not the universal area term.

**Solodukhin** (arXiv:1502.03758, verified by reading eqs. (2.7)-(2.9), §3.4, §6 items 1-7 and §8):

- For the Newton constant, `1/4G ∝ Σ (D_s/6 - c(s))`.
- The contact term c(s) is nonzero only for mediators. For s = 1 it is Kabat's 1, gauge independent; for s = 2 it may be gauge dependent.
- Contact terms "do not appear at all in the entanglement entropy".
- §8: S_BH = S_ent if a bare term cancels the contacts. The conical entropy has no density-matrix meaning.

**Translation into the manuscript's heat-kernel bookkeeping:**

- (i) = the flat-cone count = c_A. This is the area coefficient of the fixed-state replica; L4698 shows it is the flat-cone value on nonconstant backgrounds too.
- (i)+(ii)+(iii) = the coefficient of R_G in the induced density = c_T.
- So (ii)+(iii) = Delta = c_T - c_A.

The manuscript already records:

- c_A - c_T = 4 - n_D (L4380);
- the presentation dependence of the Noether part, r in {0, -1, -2, -4} (L4380-4473);
- the Kabat/DW/holonomy contact -1 (L4698).

What it does **not** have:

- (a) an off-shell, all-background statement of c_T as the coefficient of R_G;
- (b) the connection of the item-266 nonconstant-background defect with this split.

This package supplies both.

### 2. The identities (I1), (I2): derivation and proof

**Discovery.** Float jets (probe_float.py, probe_rel.py) on J(p) = dJ(p) = 0 jets show that the six invariants {R, X, Y, |V|², Box ln rho, W2} have rank 3, with basis {R, X, Y}:

- `|V|² = -R - X/4 - (5/2)Y`
- `Box = -R - X/4 - (3/2)Y`
- `W2 = X/8 - Y/4`

Eliminating Y gives the recorded Moser relation `X = -4R + 6|V|² - 10 Box`. An off-shell fit (probe_offshell.py, 40 off-shell jets, regressors divJ, V.J, J.J, T.J) gives `Box - |V|² - Y = -1.000000 divJ`, with the other coefficients at the 1e-9 level and relative residual about 4e-16. That is (I1).

**Logical structure.**

- The Weitzenböck identity of the order-Lambda^2 paragraph is `R = -𝒯 - 2∇V`, with `𝒯 = X/4 + Y/2 - |V|²`.
- Combined with (I1) it gives (I2): `X = -4R - 2Y + 4|V|² - 8 Box = -4R + 6|V|² - 10 Box - 2 divJ`.
- On J = dJ = 0, the trace of the item-265 off-shell identity, `R = -Box + tr𝔗`, is consistent with (I1) and Weitzenböck: `tr𝔗 = -X/4 - (3/2)Y` by index algebra.
- The payload does not rely on this chain. Both (I1) and (I2) are proved directly.

**Proof** (prove_scalar_identities.py, a structural copy of the item-265 method):

1. **Covariance.** Every term is a scalar under constant O(4) acting jointly on chart and matrix index. d_nu J^nu is the divergence of a vector under constant rotations.
2. **Scaling.** Every term is homogeneous of weight -2 under omega -> c·omega. Hence omega(p) can be taken as block(1/theta1, 1).
3. **Derivative count.** Every term carries exactly two derivatives. The residual is therefore L(j2) + Q(j1), with no constant, no j1-linear and no mixed term.
4. **Polarisation.** L = 0 on the 80 cubic-varpi directions. Q = 0 on the 40 quadratic-varpi directions and all 780 pair sums. All in Q(theta1), exact.

Result: 0 nonzero residuals for (I1) and (I2) in each chunk (proof_*_out.txt).

**Teeth.** On a random integer direction (seed 3, j1 and j2 both nonzero), each of the following gives a nonzero residual, while the true weights give 0:

- Y weight -1/2 in (I1);
- 4R -> 3R in (I2);
- (I2) without the 2 divJ term.

**Exact controls** (onshell_controls.py, Fraction arithmetic, generic non-block omega0):

- At 4 exact on-shell jets: J = divJ = 0, the Moser relation is 0, and W2 - (X/8 - Y/4) = 0.
- The recorded second Moser relation `s|dϑ - ϑV|² = -R/2 + |V|² - (3/2)Box` is also exactly 0 at these 4 jets. This is a record only; it is not in the payload and not a proof.
- At 2 exact off-shell jets: I1 = I2 = 0, while the Moser relation without divJ is nonzero (-2605, -72.42).

### 3. The induced density

**Inputs** (quoted from appH):

- [d1] Density `(N_tot/6) rho R[g_rho] + kappa_X rho² X`, with N_tot = N_s + 2 - 4n_D and kappa_X = 1 - n_D/2 (L4406, L4698).
- [d2] `rho R[g_rho] = sqrt G (R + 3 Box - 1.5|V|²)` (L4417). Re-derived in az_algebra.py from the 4d conformal rule, with g_rho = e^{2phi} G, phi = -(1/2) ln rho, det g_rho = 1.

**Substitution of (I2)** (az_algebra.py, exact):

`density/sqrt G = c_T R + b|V|² + (N_s/2 + 3n_D - 9) Box + (n_D - 2) divJ`

- The Box term is a divergence.
- `rho² divJ = d(rho² J) - 2 rho² V.J`. Hence the J term is `(4 - 2n_D) rho² V.J = 4 kappa_X rho² V.J`.
- c_T equals the recorded `N_tot/6 - 4 kappa_X` (assert passes).
- **Negative control:** the r = -2 presentation (`X -> -2R + 2|V|²`) gives a coefficient of R different from c_T.

**Consequences on the δρ = 0 modes about constant Theta.**

- On these modes V is O(ε²) or smaller, so |V|² is O(ε⁴) and V.J is O(ε³).
- Divergences integrate to 0.
- sqrt G R_G and rho R[g_rho] differ by a divergence plus |V|², so √G R has the recorded eigenvalue -1/4 (normalisation paragraph: "A term c rho R[g_rho] has eigenvalue -c/4 on these modes").
- Therefore the quadratic form of the density on these modes is c_T times that of √G R. This is the recorded c_T, now derived from the density, and `rho² X -> -4 × (-1/4) = 1`, the recorded Moser-paragraph value.
- **Uniqueness.** Suppose two presentations by R, |V|², divergences and multiples of V.J agree. Evaluating on these modes forces equal R coefficients.

**Gauge and ghost dependence kept:**

- Ghosts (-O_s) and scalars contribute only through rho R[g_rho]. Their Delta is 0.
- **alpha-family** (n_D = 0). The recorded J = 0 connection density is `((3+alpha)/6) rho R[g_rho] + rho² X`. Substituting (I2) gives `c_T(alpha) = (N_s + alpha - 23)/6`. This equals the recorded rational form `(N_s + alpha - 1)/6 - 11/3`: an exact symbolic identity, and it is now a derivation on J = 0 backgrounds. With the recorded `c_A(alpha) = (N_s + alpha + 1)/6`, `Delta(alpha) = -4` for every alpha > 0 on those backgrounds (as recorded there).
- **Gauge-function family** `D.a + c' J.a`. The recorded c'² rho² J.J (about constant Theta) is quadratic in J, so it vanishes with its first variation where J = δJ = 0, the item-265 class. Its recorded effect (a direction-dependent lowering of c_T) is an off-shell effect, present only where J != 0. Whether this gauge function adds other terms about nonconstant backgrounds is **not examined**; the payload says so.

**Analogy with the literature.** In Solodukhin's terms the connection's Delta = -4 is a mediator contact term: gauge-parameter independent, like Kabat's. Here its size is 4 per connection sector, not Kabat's 1.

### 4. Adler-Zee table

From az_algebra_out.txt; fixed-state replica, antiperiodic Dirac gluing, alpha = 1, units in which a scalar component counts 1/6.

| sector | weight | c_A (i) | c_T | Delta = (ii)+(iii) |
|---|---|---|---|---|
| scalar component | 1 | 1/6 | 1/6 | 0 |
| ghost (scalar op) | -2 | -1/3 | -1/3 | 0 |
| connection (4 components) | 1 | 2/3 | -10/3 | -4 |
| Dirac field | (−1 per component) | 1/3 | 4/3 | +1 |
| total | | N_tot/6 + n_D | N_tot/6 - 4 kappa_X | n_D - 4 |

- With the Gauss-law edge sector (electric centre as input, L4698), c_A -> c_A - 1 and Delta -> n_D - 3.
- **Which part is (ii) and which is (iii).** In the (G, ln rho) presentation, Delta = -4 kappa_X (the curvature coupling of rho² X, r = -4) - n_D (the Dirac gluing contact, a cone contact). The remainder b|V|² + 4 kappa_X V.J carries no curvature coupling.
- **Presentation dependence.** In other presentations (the axion gradient W2, (G, rho, b), torsion parts), the split between the Noether charge on Σ and the bulk remainder moves (L4380, L4417, L4442). Note r = -1 versus -4 in the Moser paragraph: (I2) shows r = -4 whenever the kept invariants are {|V|², Box, Y, J}. The value r = -1 arises only when W2 is kept. W2 = X/8 - Y/4 on shell shows W2 itself carries X.
- **The sum Delta is presentation-independent:** it is c_T - c_A.

### 5. The defect split

- **Item 266, verbatim structure.** The first-order fixed-volume change of the Lambda² term is `c dA_G(∂D)|_V`, with `dA|_V = (4π/15) ℓ⁴ δ[S_nn](p) + O(ℓ⁶)` (item 265). Here c is the physical coefficient of A_G.
- **c on nonconstant backgrounds.** L4698: "For every background of this class, constant or not and of block form or not, the Lambda² area coefficient of the fixed-state replica is therefore the flat-cone value." Hence, under the local expansion assumed there, c = c_A Lambda²/8π on the item-265 class.
- **Split.** `c_A dA|_V = c_T dA|_V + (c_A - c_T) dA|_V`. This is an exact rearrangement; its content is the identification of the two pieces:
  - `c_T Lambda²/8π · A_G` is the Wald functional of the induced density. By Wald's formula, -2π ∮ ∂L/∂R_abcd ε ε. The |V|² and V.J terms contain no curvature. Units: 1/G = c Lambda²/2π, so A/4G = c Lambda² A/8π.
  - `(c_A - c_T) = -Delta = 4 - n_D` equals `(1/G_A - 1/G_T)·2π/Lambda²` from the normalisation paragraph (n_D = 0: 2 Lambda_v²/π) and the order-Lambda² paragraph. az_algebra asserts this.
- **No sign ambiguity.** Every term is a multiple of the same functional dA|_V. The Euclidean/Lorentzian sign left open in item 266 and the F8 convention do not enter the split.
- **"Does the defect equal (ii)+(iii)?"** An area-entropy term with coefficient Delta has fixed-volume change Delta·dA|_V. It cancels c_A dA|_V iff c_A + Delta = c_T = 0, that is N_s = 22 - 8n_D.

  | (N_s, n_D) | c_A | c_T | -Delta/c_A |
  |---|---|---|---|
  | (22, 0) | 4 | 0 | 1 |
  | (14, 1) | 3 | 0 | 1 |
  | (6, 2) | 2 | 0 | 1 |
  | (6, 0) | 4/3 | -8/3 | 3 |
  | (0, 0) | 1/3 | -11/3 | 12 |

  For c_T < 0 the contact part overshoots: -Delta/c_A > 1.
- **The remainder.** Every constant-coefficient area term (Wald charge in any presentation, E_delta / holonomy / Kabat-DW contact, edge) contributes a multiple of dA|_V. When c_T != 0, none cancels c_T dA|_V. This is item 270's isotropic class at constant coefficient, so it is **not** a new no-go; it is stated in the payload only to scope the identification.

### 6. Identification of the compensating object (positive, structural)

Item 266 requires a further first-order contribution of the state cancelling `c_A dA|_V`. Adding and subtracting the Wald functional of the induced density, the requirement is exactly the sum of two objects.

**(a) An entropy term with area coefficient Delta = c_T - c_A** (negative for n_D < 4).

- This is the G_T = G_A gap of the normalisation paragraph, the same missing coefficient. With it, the generalised entropy S_ent + S_(a) equals the Wald functional of the induced density. That is the Solodukhin §8 / Frolov-Fursaev-type structure: S_BH = S_ent - Q.
- **In-core candidates** (appH L4698, L4380):
  - The Gauss-law electric-centre edge supplies -1. It is a multiplicity with no kappa_X weight, and it needs the electric centre and its normalisation as inputs.
  - Holonomy and Kabat are readings of the same -1, not additions.
  - What remains: **n_D - 3** (fixed-state, antiperiodic). At (6, 2) this is -1: exactly one more edge unit.
- The non-singlet U(N) edge sector (scout R6; Fliss-Frenkel 2512.03163, not independently verified) is the only named candidate. To match the kappa_X structure it would need an index-weighted (not multiplicity) contribution; no computation exists.
- For c_T = 0 content (including (6, 2), the IKKT-like reduction of 6 scalars and 2 Dirac), (a) **alone** suffices on the item-265/266 class at order Lambda² ℓ⁴. Stationarity there is then **equivalent** to the existence of an entropy term of coefficient Delta = -c_A, that is -2, or -1 after the Gauss edge. This is the sharpest positive pointer the package produces: at (6, 2) the missing step on this class reduces to a single edge-type entropy unit at order Lambda².

**(b) For c_T != 0, a xi-term of the state with c_T Lambda² S/16π² in place of the stress.**

- Item 266's moment lemma gives `c dA|_V = 2π ∫ ζ δ[(c/2π) S_nn]`, with c = c_T Lambda²/8π, so (c/2π) = c_T Lambda²/16π².
- By item 271's Proposition E, this is the linearised Einstein requirement at the **induced** normalisation G_T.
- The natural in-core carrier is the Iyer-Wald identity of the induced density on solutions of a Lambda²-corrected background equation, with the response T_eta of the density to the matrix contraction as the "matter" stress (covariant-variables paragraph L4442). That is H4 (F-gated); not examined.

**Caveats on scope:**

- Identifying (a) and (b) does not supply them.
- The contact term (iii) is **not** cited as an entropy: Solodukhin §8 says it lacks a density-matrix meaning.
- An entropy carrier of (a) must be a genuine edge sector of the matrix algebra, and none is derived here.

### 7. No-go fork (author directive 2026-10-15/11-20)

The package contains no new headline no-go. The one negative statement is that constant-coefficient area terms do not cancel c_T dA|_V when c_T != 0. It depends on:

- **H-a** item 265/266 class (H1-H8, two-jet qualifier);
- **H-b** local expansion, constant proper-time limits;
- **H-c** fixed-state replica;
- **H-d** constant isotropic area coefficients;
- **H-e** order Lambda².

Relaxations explored or ranked:

1. **Content choice c_T = 0 (relaxes nothing; selects content).** Explored. At (6, 2) the whole defect becomes the AZ contact part, and stationarity needs only an entropy of coefficient -c_A. **Positive pointer.** Rank 1 for follow-up: compute the non-singlet / second-edge-unit entropy at order Lambda² on the (6, 2) content (R6). This needs the Dirac extension of item 257 for the replica side (ledger ## 266 note).
2. **H4: Iyer-Wald of the induced density on a Lambda²-corrected background** (supplies (b)). Not explored; F-gated. Transfer: the dilaton-Einstein form sqrt G (c_T R + b|V|²) from (I2) is the Lagrangian whose Iyer-Wald identity must be run. The J term vanishes with its first variation on J = δJ = 0, but on an H4 background J = O(Lambda²), so 4 kappa_X rho² V.J enters H4 at first order. This is recorded for the H4 package.
3. **Replica selection** (H-c). The smooth replica has c_A^sm = -c_R/2 (L4280). With (I2), `c_A^sm - c_T = (14 - N_s - 4n_D)/4` (recorded), and at (6, 2) c_A^sm = 0 = c_T, so the defect is absent for the smooth replica there. Recorded; the replica the matrix state selects is not derived. Rank 3.
4. **Orientation-dependent or non-pointwise area densities** (H-d). Item 270 relaxation 3 / item 271 relaxation 2-3. Not explored here. Rank 4.
5. **Lorentzian sign** (E-gated). Irrelevant to the split, since the split is a multiple of one functional. Bottom.

### 8. Literature checked

| Source | Identifier | What was read | Supports |
|---|---|---|---|
| Casini-Mazzitelli-Testé, "Area terms in entanglement entropy" | arXiv:1412.6522, PRD 91, 104035, DOI 10.1103/PhysRevD.91.104035 | Abstract and intro (pp. 1-3, eqs. (1)-(5)), downloaded PDF text | RS area = ⟨ΘΘ⟩ term of AZ; AZ second term ⟨δΘ/δR⟩; contact terms affect the Newton constant, not the area term. Already in bib as CasiniMazzitelliTeste2015. |
| Solodukhin, "Newton constant, contact terms and entropy" | arXiv:1502.03758 (v4), PRD 91, 084028 | Abstract, §2 eqs. (2.7)-(2.9), §3.1-3.4, §6 items 1-7, §8 | Contact terms only for mediators; absent from EE; s = 2 contact possibly gauge dependent; §8 bare-G mechanism; conical entropy lacks a density matrix. New bib entry Solodukhin2015contact; citecheck: `Solodukhin2015contact VERIFIED doi ok; arxiv ok`. |
| Rosenhaus-Smolkin | arXiv:1410.6530 (JHEP 02 (2015) 015) | Abstract page only | Existence only. **Not used in the payload**; their formula is used only as quoted by CMT. Content not independently verified beyond the abstract. |

**Not independently verified:**

- Fliss-Frenkel 2512.03163 (R6), Donnelly-Wall edge-mode sign mechanism. The payload uses DW only through the existing L4698 paragraph.
- Kabat's original paper (only Solodukhin's restatement was read).

## Claim classification

| # | Claim | Class |
|---|---|---|
| C1 | (I1) off shell, every closed omega | **established** (exact polarisation proof over Q(theta1); teeth) |
| C2 | (I2) off shell | **established** (same) |
| C3 | (I2) at J = dJ = 0 reproduces the Moser relation recorded numerically | established (exact on 4 rational jets; follows from C2) |
| C4 | Induced density = sqrt G (c_T R + b\|V\|²) + 4 kappa_X rho² V.J + divergence | **conditional** on the recorded density [d1] (Poisson-limit operators, one loop, Lambda² term, one proper-time limit); the algebra itself is established |
| C5 | c_T and rho²X -> 1 on δρ = 0 modes follow analytically; uniqueness in the stated presentation class | conditional (on C4 and the recorded eigenvalue -1/4) |
| C6 | c_T(alpha) = recorded form on J = 0 backgrounds; Delta(alpha) = -4 | conditional (on the recorded alpha-density on J = 0 and c_A(alpha), which uses a domain choice) |
| C7 | J-type gauge-function term and 4 kappa_X rho² V.J drop at first order on the item-265 class | established as algebra; the gauge-function term is conditional on its recorded form about constant Theta (the nonconstant case is not examined) |
| C8 | AZ table: Delta = n_D - 4, per sector | conditional (c_A of the fixed-state replica: replica choice is an input) |
| C9 | (ii) vs (iii) split depends on the presentation; the sum is invariant | established as bookkeeping (cites L4380, L4417) |
| C10 | Defect coefficient c = c_A Lambda²/8π on nonconstant backgrounds | conditional (L4698 local-expansion assumption; item 265/266 class) |
| C11 | Defect split; "(ii)+(iii) = -defect iff c_T = 0"; the fraction -Delta/c_A | conditional (C8, C10); the algebra is exact |
| C12 | Compensator = (a) entropy with coefficient Delta (= the G_T/G_A gap) + (b) a xi-term at c_T | **conjecture/mechanism-level identification** (a structural rewriting of the requirement; supplies nothing) |
| C13 | (6, 2): stationarity on the class ⇔ an entropy term of coefficient -c_A | conditional (C11 at c_T = 0); the existence of such a term is **unresolved** |
| C14 | The Iyer-Wald / T_eta route supplies (b) on H4 backgrounds | **unresolved** (not examined; F-gated) |
| C15 | The second Moser relation is exact at 4 sampled jets | record only (not in the payload; not a proof) |

## Proposed changes

### chapters/appH-microscopic-proofs.tex (pure insertion)

- **Anchor.** `\paragraph{The interface-deformed cone operator (model classification; not closure).}`
  - Occurs exactly once (generator assert). PRE line 3768. Preceded by a CRLF blank line (kit assert).
  - It immediately follows the item-270 paragraph "Configuration-dependent area coefficients and the \LUV^2 defect ...", which ends "Problem~B remains open and PROGRAMME CONDITIONAL."
- **Insertion.** The block below goes immediately before the anchor, as its own paragraph followed by one blank line.
- **Nothing is replaced. All existing text is kept.**
- **Hashes.**
  - PRE `79a3a97e6f377cb7890072627b5efd96d2cb9369` / 1,529,941 B.
  - INS `466c5a0aab53dafcd95f9ecd99dfb1834c5c2850` / 7,559 B / 85 CRLF.
  - POST `869364dc63ad3c3c179b732a433ab1508bb6cc6d` / 1,537,500 B, recomputed by slicing.
  - Payload POST lines 3768-3852; anchor moves to L3853.

```latex
\paragraph{The \(\LUV^2\) defect about nonconstant backgrounds and the Adler--Zee split of the induced coefficient (derivation within the class; identification; not closure).}
Keep the setting, the balls and the directions of the preceding three paragraphs, the fixed-state replica with the
antiperiodic Dirac gluing, \(N_{\mathrm{tot}}=N_s+2-4n_D\), \(\kappa_X=1-\tfrac12n_D\), and write
\(X=T_{\lambda\mu\nu}T^{\lambda\mu\nu}\), \(Y=T_{\lambda\mu\nu}T^{\mu\lambda\nu}\) and \(V_\mu=\partial_\mu\ln\rho\). For
every closed nondegenerate \(\omega\), at every point and with no field equation imposed,
\[
  \Box_G\ln\rho-\lvert V\rvert_G^2-Y=-\partial_\nu\mathfrak J^\nu,\qquad
  X=-4R_G+6\lvert V\rvert_G^2-10\,\Box_G\ln\rho-2\,\partial_\nu\mathfrak J^\nu,
\]
with \(\partial_\nu\mathfrak J^\nu\) the divergence in the matrix chart. Both were proved in exact arithmetic over the
rational functions of \(\theta_1\) by the reduction and polarisation used for the identity of the paragraph on the
fixed-volume area change about nonconstant backgrounds (80 second-jet directions, 820 first-jet directions and pair
sums); they fail with \(4R_G\) replaced by \(3R_G\), without the term in \(\mathfrak J\), or with the weight of \(Y\)
halved. Where \(\mathfrak J=\partial\mathfrak J=0\) the second is the relation between \(X\), \(R_G\),
\(\lvert V\rvert_G^2\) and \(\Box_G\ln\rho\) recorded numerically in the paragraph on Moser variables below.

\emph{The induced density.} With \(\rho R[g_\rho]=\sqrt G\,(R_G+3\Box_G\ln\rho-\tfrac32\lvert V\rvert_G^2)\) and
\(\rho^2\partial_\nu\mathfrak J^\nu\) equal to \(\partial_\nu(\rho^2\mathfrak J^\nu)-2\rho^2V_\nu\mathfrak J^\nu\), the
\(\LUV^2\) density \(\tfrac{N_{\mathrm{tot}}}6\rho R[g_\rho]+\kappa_X\rho^2X\) of the paragraph on the order
\(\Lambda^2\) below equals, for every closed \(\omega\) and up to a divergence,
\[
  \sqrt G\,\bigl(c_T\,R_G+b\,\lvert V\rvert_G^2\bigr)+4\kappa_X\,\rho^2V_\nu\mathfrak J^\nu,\qquad
  c_T=\frac{N_{\mathrm{tot}}}6-4\kappa_X,\qquad b=6\kappa_X-\frac{N_{\mathrm{tot}}}4 .
\]
On the two modes with \(\delta\rho=0\) about constant \(\bar\Theta\), \(\lvert V\rvert_G^2\) and \(V_\nu\mathfrak J^\nu\)
are of third order or higher, divergences do not contribute, and \(\sqrt G\,R_G\) has the eigenvalue \(-\tfrac14\)
recorded for \(\rho R[g_\rho]\). The coefficient \(c_T\) of the normalisation paragraph below, and the value \(1\) of
\(\rho^2X\) on those modes recorded in the paragraph on Moser variables, therefore follow from the identity, and no
other coefficient of \(R_G\) is compatible with a presentation by \(R_G\), \(\lvert V\rvert_G^2\), divergences and
multiples of \(V_\nu\mathfrak J^\nu\). For \(n_D=0\), with the connection density
\(\tfrac{3+\alpha}6\rho R[g_\rho]+\rho^2X\) of the paragraph on the gauge parameter on backgrounds with
\(\mathfrak J=0\), the coefficient of \(R_G\) is the value \(c_T(\alpha)\) recorded there, and
\(c_T(\alpha)-c_A(\alpha)=-4\) as recorded there. The term in \(V_\nu\mathfrak J^\nu\) vanishes together with its
first variation on the backgrounds and directions of the preceding paragraphs, where
\(\mathfrak J=\delta\mathfrak J=0\); so does the term \(c'^2\rho^2\mathfrak J_\nu\mathfrak J_\nu\) that a gauge
function \(D_\mu a^\mu+c'\mathfrak J_\mu a^\mu\) adds about constant \(\bar\Theta\), where it lowers \(c_T\).
Whether such a gauge function adds other terms about nonconstant backgrounds is not examined.

\emph{Adler--Zee split.} Write \(c_T=c_A+\Delta\) with \(c_A=N_{\mathrm{tot}}/6+n_D\), the area coefficient of the
fixed-state replica. Then \(\Delta=n_D-4\): \(0\) for each scalar component and for the ghosts, \(-4\) for the
connection sector and \(+1\) for each Dirac field. In the form of the Adler--Zee formula for the induced Newton
constant~\cite{CasiniMazzitelliTeste2015}, \(c_A\) is the term shared with the area coefficient, and \(\Delta\)
collects the curvature-coupling and contact terms; for gauge fields the published contact term is absent from the
entanglement entropy~\cite{Solodukhin2015contact}. In the presentation above, \(\Delta\) is the coupling
\(-4\kappa_X\) of \(\rho^2X\) to \(R_G\) together with the Dirac gluing term, and the remainder has no curvature
coupling. Other presentations move parts of \(\Delta\) between the charge on \(\Sigma\) and the remainder, as
recorded in the paragraphs on the order \(\Lambda^2\) and on Moser variables. The sum \(\Delta\) is fixed by \(c_A\)
and \(c_T\).

\emph{The defect.} By the paragraph on locality of the coupling on the replica cover below, under the local
expansion assumed there, the coefficient \(c\) of the preceding paragraphs is \(c_A\LUV^2/8\pi\) on the nonconstant
backgrounds of this class as well, so the defect is the shared term alone. With
\[
  \delta A_G(\partial D)\big|_V=\tfrac{4\pi}{15}\,\ell^4\,\delta\bigl[\mathfrak S_{\mu\nu}n^\mu n^\nu\bigr](p)+O(\ell^6)
\]
and the common factor \(\LUV^2/8\pi\),
\[
  c_A\,\delta A_G(\partial D)\big|_V=c_T\,\delta A_G(\partial D)\big|_V+(c_A-c_T)\,\delta A_G(\partial D)\big|_V .
\]
The first term is the fixed-volume first variation of the Wald functional \((c_T\LUV^2/8\pi)A_G\) of the induced
density, whose terms in \(\lvert V\rvert_G^2\) and \(V_\nu\mathfrak J^\nu\) contain no curvature. The second is
\(-\Delta\) times the area change, and \(-\Delta=4-n_D\) is the gap \(1/G_A-1/G_T\) of the normalisation paragraph
and of the paragraph on the order \(\Lambda^2\), in units of \(\LUV^2/2\pi\). Every area term with a constant
coefficient contributes a multiple of the same change. An entropy term with coefficient \(\Delta\) therefore cancels the defect if and only if \(c_T=0\), that is
\(N_s=22-8n_D\), as at \((N_s,n_D)=(6,2)\), where \(c_A=2\) and \(\Delta=-2\). For other content with
\(c_A\neq0\) it cancels the fraction \(-\Delta/c_A\) and leaves \(c_T\,\delta A_G(\partial D)|_V\), which no term
of this kind cancels.

\emph{Identification.} The further contribution of the state required by the paragraph on the defect as a first-law
term therefore splits into an entropy term of area coefficient \(\Delta\), the gap of the normalisation paragraph,
and, for \(c_T\neq0\), a term of the form of the \(\xi\)-term of Equation~\eqref{eq:first-law} with
\(c_T\LUV^2\mathfrak S/16\pi^2\) in the place of the stress. The Gauss-law edge sector of the paragraph on locality
of the coupling supplies \(-1\) of \(\Delta\), with the electric centre and its normalisation as inputs, and carries
no weight \(\kappa_X\). No term of the matrix algebra with the remaining coefficient \(n_D-3\), and none of the second
form, is derived here, and identifying the two terms does not supply them. Whether the Iyer--Wald identity of the
paragraph on covariant variables supplies the second term on solutions of an order-\(\LUV^2\) background equation is
not examined.

These statements are for the hypotheses of the preceding three paragraphs, the Poisson-limit operators, one loop,
the \(\LUV^2\) term with one proper-time limit, the fixed-state replica and, outside the stated \(\alpha\) family,
\(\alpha=1\). The two identities hold for every closed \(\omega\). They do not treat Moyal corrections, the
logarithmic and finite terms, the Lorentzian sign, presentations using the gradient of \(\vartheta\) beyond what
is recorded, or the replica selected by the matrix state, and they do not derive Assumption~\ref{ass:EE} or a
value of \(G_{\mathrm{eff}}\). Problem~B remains open and PROGRAMME CONDITIONAL.
```

**The authoritative bytes are `payload_src_r1.tex`** (sha1 `e2f2acca08af01be7c61f508494ae8375f542d93`, 7,473 B, LF). The CRLF payload is `payload_r1_crlf.tex` (sha1 466c5a0a…, 7,559 B). The block above is a copy of that source. If any whitespace differs, the file governs; the generator splices from the file.

### bib/namcg.bib (append one entry)

- Appended after the final `}\r\n`, with one CRLF separator (`pk.append_bib`).
- BIB PRE `f41cd0c0461d0c7574b3d0dd38da216a6cd87629` / 44,866 B.
- INS sha1 `1719093c21aab81f96f7f5134b1c267a08cb94ed` / 327 B.
- BIB POST `2773ecfe179dcf7de3884ed17a9f6cba53962bec` / 45,195 B.

```bibtex
@article{Solodukhin2015contact,
  author  = {Solodukhin, Sergey N.},
  title   = {Newton constant, contact terms and entropy},
  journal = {Physical Review D},
  volume  = {91},
  pages   = {084028},
  year    = {2015},
  doi     = {10.1103/PhysRevD.91.084028},
  eprint  = {1502.03758},
  archivePrefix = {arXiv}
}
```

`python scripts/citecheck.py proposals/273-b-adler-zee-defect-split/bib_payload_r1.bib` -> `Solodukhin2015contact        VERIFIED       doi ok; arxiv ok`

The cited content is §2 eq. (2.7)-(2.9) and §8, read from the arXiv v4 text. VERIFIED means only that the record exists and matches.

### Stale passages elsewhere

- **The Moser paragraph (appH L4417ff)** says the relation `X = -4R + 6|V|² - 10 Box` holds "on those jets" and calls it "numerical, not proved".
  - The new paragraph states, earlier in the file, that this relation is the J = dJ = 0 case of a proved identity. No edit to the Moser paragraph is proposed: its statement stays true as a record of what was checked there, and the new paragraph refers to it.
  - Optional later tidy, for the integrator/author: "(numerical, not proved)" could gain "; it is the case \(\mathfrak J=\partial\mathfrak J=0\) of an identity proved in the paragraph on the \(\LUV^2\) defect and the Adler--Zee split". **Not proposed here** (minimal change).
- **The order-Lambda² paragraph (L4380)** states "The Noether coefficient is not obstructed but undetermined: the density fixes no value of r". This remains true: in presentations with S², q² or W2 the value moves. The new paragraph's uniqueness statement is restricted to presentations by R_G, |V|², divergences and multiples of V.J. **No conflict; no edit.**

### Right-margin certificate

Out-of-repo, appH + bib spliced. Output from `cert_r1_out.txt` (final run on the payload above):

- `sequence: pdflatex; bibtex; pdflatex; pdflatex rc=[0, 0, 0, 0]`
- `undefined citations: 0, undefined references: 0, multiply defined: 0`
- `bibtex Warning--: 0`
- `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`
- Probes:
  - `'Adler'` 3
  - `'induced Newton'` 1
  - `'Solodukhin'` 2
  - `'Gauss-law edge sector of the paragraph on locality'` 1
- `git diff --check rc=0`; trailing-space control FIRED
- `CERT PASS`

## Verification scripts

Folder: `proposals/273-b-adler-zee-defect-split/`.

**Byte-identical copies from proposal 265** (sha1 equal to the originals in 265-b-nonconstant-theta and 270-b-matrix-subsystem-stationarity):

- `jet2.py` `6ff9fa88c2b12c4ee152916b70ef96c00dc27196`
- `onshell2.py` `61e1654f98e99ac4ecc034776681332858ba26c1`
- `identity_core.py` `678b50b00e56bb1fd825354765e7ef5b698c90b5` (copied for reference; not imported by any 273 script)

**Scripts of this proposal:**

| file | sha1 | checks |
|---|---|---|
| `scalars.py` | `85c57f60…` | invariant library at x = 0: R, X, Y, \|V\|², Box ln rho, W2, J |
| `prove_scalar_identities.py` | `c60a70ab…` | exact polarisation proof of (I1), (I2) over Q(theta1); teeth |
| `onshell_controls.py` | `25dd86f3…` | exact Fraction controls on and off shell, generic omega0 |
| `az_algebra.py` | `037c9dd6…` | sympy bookkeeping: [d2] conformal rule, density reduction, c_T, b, J term, AZ table, alpha family, content lines, gap, negative control |
| `make_payload_r1.py` | `7e9961ff…` | kit guards, own guards, quote-check, splice, bib |
| `probe_float.py`, `probe_rel.py`, `probe_offshell.py` | | exploratory float discovery (rank 3 on shell; the off-shell divJ fit). Not evidence; superseded by the proof |

### Reproduction pack

The interpreter is `python` (3.x with sympy and numpy). Cap each command at 10 min (each run is ≤ 2 min). Run all commands from the repo root unless a different working directory is stated.

1. **Proof chunks.** From the proposal folder, so that the jet2/onshell2 imports resolve:
   ```
   cd proposals/273-b-adler-zee-defect-split
   python -B prove_scalar_identities.py L
   python -B prove_scalar_identities.py Q 0 6
   python -B prove_scalar_identities.py Q 6 13
   python -B prove_scalar_identities.py Q 13 21
   python -B prove_scalar_identities.py Q 21 40
   python -B prove_scalar_identities.py teeth
   ```
   Expected:
   - `L: 80 linear directions; nonzero (I1) 0, nonzero (I2) 0`
   - Q chunks `225`, `217`, `188`, `190` polarization directions (sum 820), each `nonzero (I1) 0, nonzero (I2) 0`
   - Teeth: `TEETH (I1) Y weight -1/2 residual nonzero: True | (I2) 4R->3R nonzero: True | (I2) without 2 dJ nonzero: True | controls (true weights) zero: True`
2. `python -B onshell_controls.py` (proposal folder). Expected:
   - four `ONSHELL` lines with `J=True divJ=0 Moser=0 W2-(X/8-Y/4)=0 W2-(-R/2+V2-3/2box)=0`;
   - two `OFFSHELL` lines with `I1=0 I2=0 Moser-without-dJ nonzero=True`.
3. `python -B az_algebra.py` (proposal folder). Expected invariants:
   - `coefficient of R_G : N_s/6 + 4*n_D/3 - 11/3 == c_T ...: True`
   - `b = -N_s/4 - 2*n_D + 11/2 ... True`
   - the J term `4 - 2*n_D`
   - `Delta = n_D - 4`
   - `Delta_edge = n_D - 3`
   - `c_T(alpha) ... equal: True`
   - `Delta(alpha) ... = -4`
   - `N_s = 22 - 8*n_D`
   - the (6,2) row `2  0  -2  1`
   - `1/G_A - 1/G_T = Lambda**2*(4 - n_D)/(2*pi)`
   - `CONTROL r=-2 ... != c_T: True`
   - `ALL ASSERTIONS PASSED`
4. `python -B proposals/273-b-adler-zee-defect-split/make_payload_r1.py` (repo root). Expected:
   - `payload guards: CLEAN`
   - 34 `CTRL-FIRED` lines, including `html-entity (own guard)`, `backslash-survival`, `backslash-survival (\rho -> CR)` and the two quote-check controls
   - `bib guards: CLEAN` with 6 `BCTRL-FIRED`
   - `quote-check: 10 quotes present and backed`
   - `PRE 79a3a97e… 1529941`
   - `INS 466c5a0a… 7559 B CRLF=85`
   - `POST 869364dc… 1537500`
   - `BIB POST 2773ecfe… 45195`
5. `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/273-b-adler-zee-defect-split/appH-spliced-r1.tex bib/namcg.bib=proposals/273-b-adler-zee-defect-split/namcg-spliced-r1.bib --probe "Adler" --probe "induced Newton"` -> `CERT PASS`, 0 undefined, 0 Overfull > 2pt.

**Off-default parameters already exercised:**

- generic non-block omega0 at exact rational seeds 1, 2, 3, 7 (on shell) and 11, 12 (off shell);
- symbolic theta1 (full parameter range) in the proof;
- N_s, n_D, alpha symbolic in az_algebra.

**Suggested gatekeeper off-defaults:**

- `onshell(seed, exact=True, s2=Fraction(1,3))` with other seeds;
- the teeth with another RNG seed, by editing `random.Random(3)` in a scratch copy.

## Decisions Taken

- **Route** (researcher, routine). Take the R1 sub-lemma in its heat-kernel translation: (i) = flat-cone replica count, (ii)+(iii) = c_T - c_A. A literal flat-space <ΘΘ>/contact-term computation was rejected: the emergent G is not an independent metric, so the stress correlators of AZ are not defined without choosing a presentation. That is exactly the r-ambiguity the manuscript records; the coefficient-level split is presentation-independent where it matters (Delta).
- **Prove the Moser relation off shell rather than cite it** (researcher). Reason: it upgrades a numerical record to an exact off-shell identity, which makes c_T a property of the density on every background rather than of two modes. That is the strongest positive, derivation-grade output available on this edge.
- **Do not put the Iyer-Wald / T_eta route in the payload** beyond a "not examined" sentence. Reason: it is H4 (F-gated), and asserting it would overclaim.
- **Do not edit the Moser paragraph** (minimal-change rule). It is cross-referenced from the new paragraph; an optional tidy is recorded above.
- **New citation Solodukhin2015contact.** Verified record and content. CMT was already in the bib. Rosenhaus-Smolkin is not cited, since it was read at abstract level only.
- **No RESEARCHER-DECISION findings pending** (round 1).

## Milestone assessment

**Routine** (no trigger fires, in my assessment):

- **M1:** no critical-path step is derived. The identities are exact, but they derive neither stationarity nor ass:EE.
- **M2:** no new no-go. The one negative statement (constant area terms do not cancel c_T dA|_V) is inside item 270's accepted isotropic class.
- **M3:** no merged claim is found wrong. The Moser paragraph's "numerical, not proved" stays accurate.
- **M4, M5:** none.

**Candidate significance for the gatekeeper to weigh** (not claimed as a milestone):

- The exact identity makes the G_T coefficient an all-background property of the induced density.
- It shows that, on the item-265/266 class, the Problem-B defect and the G_T/G_A gap are one missing coefficient. At (6, 2) the defect reduces to a single edge-entropy unit at order Lambda².

## Status-label recommendation

Critical-path set from ch17 and the appH ledger: A, B, C, D1, E, F, G-derived, N. Affected label: Problem B only. **Recommendation: unchanged** (OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL). No label change is proposed, and no Status/Priority/Completion line appears in the payload.

## Author decision needed

None. The route does not restate ass:EE or any core definition (not STRUCTURAL). The payload is a pure appH insertion plus one bib entry.

## Remaining open step

To close the original target (Problem B Missing step, L2225-2234):

1. **The entropy term (a)** of area coefficient Delta = c_T - c_A from the matrix algebra: n_D - 3 after the Gauss edge, -1 at (6, 2).
   - Candidate: the non-singlet / second-edge-unit sector of the Jordan cut at order Lambda².
   - Needs a matrix-algebra edge computation (R6 lead), and the Dirac extension of item 257 for (6, 2).
2. **For c_T != 0, the xi-term (b)** with c_T Lambda² S/16π² as stress.
   - Candidate: the Iyer-Wald identity of the dilaton-Einstein density sqrt G (c_T R + b|V|²) + 4 kappa_X rho² V.J on solutions of the order-Lambda² background equation (H4).
   - F-gated: needs the relative weight of tree and induced terms. Note that 4 kappa_X rho² V.J contributes there because J = O(Lambda²) on H4 backgrounds.
3. **The rest of the target, unchanged:**
   - Lorentzian section (E);
   - Moyal corrections;
   - the replica selected by the matrix state;
   - the identification of G with the emergent metric (ass:emergent-op);
   - the bounded-region subsystem for nonconstant Theta (A);
   - fixed-volume stationarity of the non-conformal tensor block from the microscopic action;
   - a specified map g^(0) -> g.

**Routed items (for the frontier):**

- (R-a) `B.adler-zee-(6,2)-single-edge-unit-entropy` (positive-aimed; rank first).
- (R-b) `B.H4-iyer-wald-of-dilaton-einstein-induced-density` (F-gated; the (I2) form transfers).
- (R-c) An optional Moser-paragraph tidy, cross-reference only.
- (R-d) Record only: the second Moser relation (W2) is exact at 4 sampled jets. Its off-shell form (with J terms) is not found: the linear fit on {divJ, V.J, J.J, T.J} fails.

## Special instructions for the gatekeeper

- **Ordinal 187.** A literal full scan is owed (3(a)). This package itself changes no definition, assumption or status passage, so 3(c) does not apply.
- **Re-derive (I1)/(I2) independently.** Suggested: your own jet implementation, or the probe of an off-shell Fraction jet at a non-block omega0. Check the reduction premises:
  - joint O(4) scalar-ness of d_nu J^nu;
  - weight -2 homogeneity;
  - the absence of mixed or j1-linear terms.
- **Do not let the payload be read as:**
  - deriving stationarity, ass:EE, G_T = G_A or a value of G_eff;
  - asserting that a contact term is an entropy;
  - asserting that the Gauss-law edge or any edge sector supplies Delta;
  - claiming the Iyer-Wald route works.
- **Check the units chain:**
  - S = (Lambda² A/8π) c;
  - 1/G = c Lambda²/2π;
  - item 266's c is the physical coefficient, here = c_A Lambda²/8π;
  - the stress in place = c/2π = c_T Lambda²/16π².
- **Check the uniqueness sentence's restriction:** "R_G, |V|², divergences and multiples of V.J" excludes W2, S² and q². It must not be read as overturning L4380's "the density fixes no value of r".
- **Check the alpha sentence.** It relies on the recorded J = 0 connection density and the recorded c_A(alpha), the latter with its domain choice. The payload says "as recorded there".
- **Check the gauge-function sentence.** It is scoped to the term recorded about constant Theta; the nonconstant case is "not examined".
