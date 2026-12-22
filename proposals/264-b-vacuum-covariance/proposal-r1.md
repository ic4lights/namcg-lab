# Proposal 264-b-vacuum-covariance, round 1

## Result

The covariance premise of item 263 is **derived** for the assignment defined by the matrix measure itself, within the
item-263 class (constant block and first order about it, Gaussian order, one loop, bosonic sectors with n_D = 0,
alpha = 1, Euclidean section, slice x^2 = 0, Jordan-cut region D).

1. **The cut of the full measure is the transition-matrix reading.** The Gaussian integral over the whole chart with the
   data c, cut along D (the fields at x^2 = 0 in the range of 1_D(J_1,J_3,J_4) left independent on the two sides of
   Pi), splits at Pi into the half-space integrals because the Gaussian action is local in the chart. Normalised by the
   uncut integral Z[c] = <Psi_+|Psi_->, it is tau_D. It uses the measure, the action at c and D only. It needs no
   pairing and no choice of half-space. A one-half-space doubled reading is the same cut taken at the doubled
   configuration (lattice L6). That configuration differs from c, and building it needs a reflection of the slice, which
   by appH L4632 is not induced by the matrix algebra.
2. **Covariance is derived, not imposed.** R acts on configurations by X^mu -> Lambda^mu_nu X^nu + 2p^1 delta^mu_1,
   with Lambda = diag(-1,-1,1,1) in SO(4).
   - This map has unit Jacobian and preserves the Yang-Mills term at every N.
   - It preserves the cubic term iff C has no components with an odd number of indices in {1,2}. At the block the cubic
     term is absent (appH small-balls paragraph, L2729-2733).
   - It maps the background gauge function and the ghost operator covariantly.
   - Composed with the unitary implementing the Weyl automorphism, it fixes the background and acts orthogonally on the
     fluctuations.

   The change of variables gives the exact kernel relation (all orders in c at Gaussian order)

       tau_{RD}[Rc] = U tau_D[c]^T U^{-1},   Z[Rc] = Z[c].

   The transpose is forced because R exchanges the two sides of the cut. With real Euclidean kernels this is
   Theta_R tau^dagger Theta_R^{-1}, where Theta_R = U composed with complex conjugation is the antilinear map that R
   induces on slice fields and momenta. On density matrices it reduces to conjugation by U.
3. **First-order operator identification (new; item 263 had replica data only).** Write tau_D = rho_m + eps a + O(eps^2).
   - rho_m is the reduced state of the normalised Psi_0 + eps (Psidot_- + Psidot_+)/2.
   - a is anti-Hermitian, with an explicit formula.
   - Tr(a f(rho_0)) is imaginary for every f. For the replica functions it equals item 263's imaginary part, which
     vanishes on the Euclidean section.
   - a itself is nonzero in general.

   Consequences:
   - The Hermitian part of tau_D is, as an operator, the common first-order value of the superposition, the mixture and
     (in the scalar sectors) the c_even state. These three coincide at first order and differ at second order.
   - rho_m is covariant at first order.
   - The first variation delta rho_D = Herm(delta tau_D) is a genuine Hermitian traceless state variation. Every
     first-order replica quantity of tau_D is that of rho_m.
   - So on balls about p, with constant proper-time limits, the measure-defined assignment has no order-Lambda_UV term,
     and its Lambda_UV^2 term is the area term. **No covariance condition is used.**

**What stays an input:**
- That the vacuum of ass:EE is the state prepared by the cut of the full measure (the Euclidean preparation by the whole
  configuration). This input now needs no pairing and no choice of half-space.
- Positivity of tau_D beyond first order. It is Hermitian for pairing-invariant data, and a density matrix there under
  the L4642 OS input. It is not shown positive otherwise.
- The cut itself beyond the Gaussian order. The star product couples x^2 to x^1 through Theta^12, so the action is
  not local across Pi.

Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Target and status

- Problem B (appH `sec:status-B`, L2199). The ledger label at L2203 reads "Status: OPEN. Priority: CRITICAL PATH.
  Completion: PROGRAMME CONDITIONAL." Re-read in the live tree, sha1 f06410d5...
- **Original target** (missing step, L2225-2234): derive delta S_D = 0 for the allowed fixed-volume variations from the
  microscopic dynamics, and establish the area contribution and its relation to the emergent metric.
- **ch17 criterion** (L705-708): ass:EE is no longer an assumption, the variations include the non-conformal tensor
  block, and ass:dictionary is not invoked. Dependency order (ch17 L650-667): D1 -> C -> F -> N -> B -> G, with A and E
  removing premises (ass:dictionary, ass:lorentzian) at any point.
- **Current critical-path set**, re-derived from ch17 L700ff and the appH ledger lines: A, B, C, D1, E, F, G-derived
  and N. This is consistent with CLAUDE.md, and I found no discrepancy.
- **Sub-target** (frontier `recommended_next_target_post263`, rank 10; review-263-r2 open relaxation 1):
  `B.stationarity-covariance-uniqueness-of-vacuum-assignment`.
- **Classification of this package:** PROGRAMME CONDITIONAL. It is a derivation within the class, and it discharges
  item 263's covariance condition for the measure-defined assignment. It does not close the problem.

## Source reading

Digest plus targeted reads; this is not a full scan. `make_digest.py --check` printed DIGEST CURRENT. The tree is dirty,
because items 252-263 are accepted and uncommitted, so I read the working tree.

Read in full:
- appH L2196-2255 (ledger and missing step, start of the stationarity paragraph);
- L2806-3125 (locality of the Lambda_UV^2 term, Jordan cut, item 259);
- L3386-3483 (item 263 and the anchor);
- L4263-4289 (Renyi trace of the constant-Theta state);
- L4592-4646 (reflection-breaking directions, the R_pi identity, Dirac/P_*, the conjugate of the half-space state and
  the OS input);
- L2720-2740 (the cubic term at the constant block);
- ch03 L140-160 (eq:Smatrix);
- ch06 L55-83 (ass:EE);
- ch17 L650-712;
- reports/ledger.md ## 259-263;
- proposals/263 review-r1.md (relevant parts) and review-r2.md in full;
- proposals/263 verify_263_lattice.py, which I read so that its checks are not duplicated.

Not read in full: the rest of Problem B (items 252-258 and 260-262 bodies beyond their titles and the ledger summaries)
and the radial-block paragraphs L4290-4591. I rely on them only through titles and the ledger. The payload refers to
the paragraphs on small balls, on locality of the Lambda_UV^2 term, on the Jordan cut and on the conjugate of the
half-space state, all of which I read. `label_index.py` was run for eq:Smatrix and ass:EE. No file was unreadable.

## Research and reasoning

### 1. The cut of the full measure (exact at Gaussian order)

Take the Gaussian integral over the fluctuations of the whole chart at data c. Replace the fields at x^2 = 0 in the
range of 1_D(J) by two independent copies, the limits from H_- and from H_+, and identify them on Pi \ D. The action
is local in the chart (appH L2812-2813). So the integrand factorises into exp(-S_-) on H_- and exp(-S_+) on H_+,
coupled only through the boundary values on Pi. The cut kernel is

    K_D[c](phi'', phi') = int dchi Psi_-[c](phi'' u chi) Psi_+[c](phi' u chi)

and K_D / Z[c] = tau_D with Z = <Psi_+|Psi_->. The slice links and slice mass on the lattice are split half to each
side, and the split is symmetric. Lattice L1 checks this against an independent construction of the whole lattice
with the D sites doubled: max err 2.2e-16.

The one-side doubled reading is the cut at the configuration c_dbl, which equals c on H_- and the P-image of c|H_- on
H_+ (lattice L6). This uses the reflection P (or P_*) of the slice. By appH L4632, no affine linear or antilinear
automorphism or anti-automorphism of the 4D Weyl algebra reflects the slice, because det M = 1. So the doubled
readings are not cuts of the measure at the configuration they describe.

### 2. Covariance under R (derived)

**R on configurations.** R acts by X^mu -> Lambda X + b with Lambda = diag(-1,-1,1,1) and b = 2p^1 e_1, where
p = (p^1, 0, p^3, p^4) lies in Pi.
- Lambda is in SO(4) (verify_264_matrix M1).
- The Yang-Mills term is a delta-contraction of commutators. The commutators do not see b (b multiplies 1), and Lambda
  is orthogonal, so the term is invariant for every configuration at every N (M2).
- The Jacobian on the real coordinates of the four Hermitian matrices is |det(Lambda x 1)| = 1 (M3).
- The cubic term picks up the image of C under Lambda (the b-term is the trace of a commutator, which vanishes on
  trace-class products). It is therefore invariant iff C_{mu nu la} = (-1)^{#\{1,2\}} C_{mu nu la}, that is, iff the
  components with an odd count vanish. For the eps.v part this means v^1 = v^2 = 0 (M5). For generic C the term
  changes: generic 1.863e+01, so the teeth bite.
- At the constant block the eps.v part vanishes, because the block solves the tree-level equation only then (appH
  L2729-2733). The action at the block and at first order about it is therefore the Yang-Mills term, and the condition
  holds.

**The background.** Lambda X-bar + b is X-bar transformed by the Weyl automorphism x^1 -> 2p^1 - x^1, x^2 -> -x^2.
This preserves [x^1, x^2] = i theta_1 and is implemented by a unitary V, the parity about (p^1, 0) in the (1,2)
Heisenberg pair, by Stone-von Neumann. The composite X -> V^dagger(Lambda X + b)V therefore fixes X-bar and acts on
the fluctuations by a -> V^dagger Lambda a V. That map is orthogonal for the Hilbert-Schmidt form (M3 checks Ad V at
finite N), and in the Weyl picture it is the chart rotation R together with Lambda on the index (item 263).

**Gauge fixing and ghosts.** The background gauge function G = sum_mu [X-bar_mu, a^mu] and the ghost operator
c -> sum [X-bar,[X-bar,c]] are invariant under (X-bar, a) -> (Lambda X-bar + b, Lambda a) (M4). The alpha = 1 Gaussian
operators are therefore mapped to those of the transported data Rc, and the ghost determinants are invariant.

**The cut.** R maps Pi to Pi and 1_D(J_1,J_3,J_4) to 1_{RD}, as in item 263, and it exchanges H_- and H_+. The change
of variables phi -> phi o R in K_{RD}[Rc] gives

    K_{RD}[Rc](phi'', phi') = int Psi_-[Rc](phi'' u chi) Psi_+[Rc](phi' u chi)
                            = int Psi_+[c](U^{-1}phi'' u U^{-1}chi) Psi_-[c](U^{-1}phi' u U^{-1}chi)
                            = K_D[c](U^{-1}phi', U^{-1}phi''),

using Psi_mp[Rc](phi) = Psi_pm[c](U^{-1}phi), which follows from the invariance of the action and the measure. This
is tau_{RD}[Rc] = U tau_D[c]^T U^{-1}, and Z[Rc] = Z[c] by the same change of variables. On the lattice, both hold to
the last bit (L2: kernel err 2.2e-16, logdet err 0.0e+00).

**Teeth.**
- (a) A fixed mass field that is not transported by R breaks the relation (err 1.784e-01). This is the lattice analogue
  of a cubic coupling with odd components.
- (b) The unitary form without the transpose, U tau U^{-1}, fails for generic data (err 1.002e-02). It is vacuous for
  |D| = 1 (`N/A  L2t TEETH (b) |D| = 1`).
- (c) The doubled reading of H_- is not covariant (err 7.138e-01), as in item 263.

**Antiunitary form.** Real kernels give tau^T = tau^dagger. Let Theta_R = U K, with K the complex conjugation in the
field basis. Then U T^T U^{-1} = Theta_R T^dagger Theta_R^{-1} (lemma F5). Theta_R maps phi -> phi o R and
pi -> -pi o R, the antilinear form that a Euclidean rotation through the time direction takes on the slice. On a
density matrix, Theta_R rho Theta_R^{-1} has kernel conj rho(U^{-1}., U^{-1}.), which is conjugation by U for real
kernels. Replica data: Tr(Theta T^dagger Theta^{-1})^n = Tr T^n, consistent with item 263's F_tau[Rc,RD] = F_tau[c,D].

### 3. First-order operator identity (exact, finite-dimensional, then used for the replica data as in item 263)

Write Psi_mp = Psi_0 + eps Psidot_mp + O(eps^2), with Psidot_m = (Psidot_- + Psidot_+)/2 and
d = Psidot_- - Psidot_+. Expanding tau = Tr_Dbar|Psi_-><Psi_+| / <Psi_+|Psi_->:

    tau_1 = Tr(|Psidot_-><0| + |0><Psidot_+|) - (<0|Psidot_-> + <Psidot_+|0>) rho_0
          = [Tr(|Psidot_m><0| + |0><Psidot_m|) - 2 Re<0|Psidot_m> rho_0]
            + [1/2 Tr(|d><0| - |0><d|) - i Im<0|d> rho_0].

The first bracket is the first-order change of the reduced state of the normalised Psi_0 + eps Psidot_m, that is
rho_m. The second bracket is a, which is anti-Hermitian. For Hermitian f(rho_0), Tr(a f) is imaginary, and

    Tr(a f) = i [Im<0|f (x) 1|d> - Im<0|d> Tr(f rho_0)].

For f = n rho_0^{n-1}/Tr rho_0^n (with Tr(f rho_0) = n) this is i Im<0|A_n|d>. For f = -ln rho_0 it is
i Im<0|A_1|d>. Both are item 263's imaginary part. Checks:
- F1: Herm(tau) - rho_m = O(eps^2), ratio 3.990 on halving.
- F2: the a-formula holds; for real data a is nonzero but max|Tr a f| 2.8e-17; for complex data Tr(a f) is nonzero.
- F4: dS(tau) = dS(rho_m) for real data; for complex data the difference is imaginary (Im dS(tau) -0.112109).

**Superposition, mixture and c_even.**
- The reduced superposition is the state of (Psi_- + Psi_+)/2 = Psi_0 + eps Psidot_m + O(eps^2).
- The first-order change of the mixture is linear in Psidot, so it is that of Psidot_m.
- In the scalar sectors Psidot_m = Psidot_-[c_even] (item 263).

All three therefore equal rho_m to first order as operators. They differ at second order: F3 includes generic
second-order terms in Psi_mp, and the differences scale as eps^2 and are nonzero (sup-mix at e=2e-3: 1.11e-05).

On the lattice (L4), the swap-even part of the first-order kernel exponent of tau is the Hermitian part. It equals the
first-order exponent of the reduced state of Q_m = (Q_- + Q_+)/2 and that of the c_even state (max err 1.1e-11). The
swap-odd (anti-Hermitian) part is nonzero, but it leaves d ln Tr tau^n unchanged (L5: odd part 9.071e-01; max err
4.4e-11; d ln Tr tau^n = -0.053973842, with swap-even exponent only = -0.053973842).

**Covariance of rho_m.** The map X -> Theta_R X^dagger Theta_R^{-1} is antilinear, and it commutes with
X -> (X + X^dagger)/2. Herm(tau_{RD}[Rc]) is therefore Theta_R Herm(tau_D[c]) Theta_R^{-1} at first order. So rho_m is
covariant in the density-matrix sense.

**Consequence.** The state variation that the measure assigns at first order, delta rho_D = Herm(delta tau_D), is
Hermitian and traceless. It is tangent to a curve of genuine states (rho_m(eps), or the reduced superposition), and it
carries all first-order replica data of tau_D. The order-Lambda_UV term of item 259 is absent from tau_D's data
(appH L3107-3111, with constant proper-time limits), and the Lambda_UV^2 term is the area term (L2894-2899). The
first-order statements of ass:EE type therefore hold for the measure-defined assignment without item 263's covariance
condition.

### 4. What is not derived, with exact hypothesis classes (the no-go fork)

The positive result leaves three bounded gaps.

**G1. Identification of the vacuum of ass:EE with the full-measure cut.** This is the Euclidean (Hartle-Hawking-type)
preparation by the whole configuration. It is a definitional input. The hypotheses it rests on, and the relaxation for
each:
- (i) Euclidean section. The relaxation is a Lorentzian in-vacuum prepared by the past, which is E-gated (item 263).
- (ii) Data c depending on the Euclidean time x^2. For pairing-invariant data tau_D is Hermitian (lattice L3) and is a
  density matrix under the L4642 input.
- (iii) A slice reconstruction via the Schroedinger representation.

**G2. Positivity beyond first order.** tau_D is not positive in general; item 263's two-mode example shows this. This
matters only for second-order (relative-entropy) arguments. ass:EE itself is a first-order statement (ch06 L76-82,
"to first order in variations").

**G3. The cut beyond the Gaussian order.** Theta^12 couples the Euclidean time to x^1, so the star product is
nonlocal across Pi, and appH L4289 records the related no-S-matrix issue. This class is the Moyal-corrected Gaussian
order and beyond.

**Ranked open avenues** (derivation-first):
1. **Second-order identification for the ass:EE relative-entropy step.** Find which of the superposition, the mixture
   or the c_even state the measure selects at second order, or show that the second-order Herm(tau) is positive on
   small balls to the order needed. A positive outcome would supply the density matrix that L2236-2252's
   relative-entropy criterion consumes. It is ungated.
2. **Transfer to radial block backgrounds and the wedge via R_pi about Sigma** (L4595; item 263 relaxation 2). The
   covariance derivation above uses only the invariance of the measure, the action and the gauge fixing, and these hold
   there (L4595 records the invariance of the coefficient fields under R_pi). It is short and ungated.
3. **A cut of the matrix integral beyond the Gaussian order** using the Jordan cut with Moyal corrections. The time
   direction is in the NC plane, so a transfer operator would have to be built from ad_1. It touches Problem A, since it
   would remove ass:dictionary from the region.
4. **Lorentzian in-vacuum preparation.** This is E-gated, and what transfers is this package's covariance with Theta_R
   antilinear (the CRT form).
5. (bottom) Classifying covariant D-dependent rules on regions with RD != D (item 263 relaxation 4). The only plausible
   outcome is a further class of the same selection statement, so it is not proposed next.

### 5. Literature

No new citation. The statements used are standard Gaussian-integral manipulations and are derived here. The relation
to Bisognano-Wichmann/CRT (rotation by pi through the time direction implemented antiunitarily) is mentioned in this
proposal only as orientation. It is **not** used or cited in the payload, and I did not independently verify it against
a source in this round.

## Claim classification

| Claim | Tier |
|---|---|
| The cut of the full Gaussian measure normalised by Z equals tau_D (locality across Pi) | derived within the class (Gaussian order) |
| A one-side doubled reading = the cut at the doubled configuration, which needs a slice reflection | derived (lattice L6 + appH L4632) |
| R (Lambda in SO(4) + translation) has unit Jacobian, preserves the YM term at every N, and preserves the cubic term iff C has no odd-{1,2} components | established identity |
| Background-gauge function and ghost operator covariant under R | established identity |
| tau_{RD}[Rc] = U tau_D[c]^T U^{-1}, Z[Rc] = Z[c] | derived within the class (exact at Gaussian order, every c with the integrals defined) |
| Antiunitary form Theta_R tau^dagger Theta_R^{-1}; on density matrices = conjugation by U for real kernels | established identity |
| tau = rho_m + eps a + O(eps^2), a anti-Hermitian, Tr(a f) imaginary = item 263's Im part | established identity (finite-dim, exact first order) |
| Superposition = mixture = c_even state = Herm(tau) at first order as operators; differ at second order | established (finite-dim) + derived within the class (c_even, scalar sectors) |
| No order-Lambda_UV term, area Lambda_UV^2 term for the measure-defined assignment on balls about p | conditional on items 259-260 premises (constant proper-time limits, local expansion tier) |
| Vacuum of ass:EE = state prepared by the full-measure cut | input (not derived) |
| tau_D positive beyond first order | unresolved (not shown; false in general for transition matrices) |
| Cut of the matrix integral beyond Gaussian order | unresolved (not constructed) |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`, Problem B. This is one inserted paragraph. Nothing is replaced, and
no existing sentence is edited.

- **Anchor:** the single line `\paragraph{The interface-deformed cone operator (model classification; not closure).}`.
  It occurs exactly once, at PRE L3481. The paragraph is inserted immediately before it, that is, directly after the
  item-263 paragraph (PRE L3386-3480), and so after the blank line that ends item 263.
- **Kept:** all existing text.
- **Labels referenced, all of which exist:** `eq:Smatrix` (ch03:143), `ass:EE` (ch06:71) and `ass:emergent-op`.
- **Other content:** no `\cite`, no `\label`, no Status/Priority/Completion text. The closing status sentence appears
  exactly once.
- **Paragraphs referred to by description**, with the generator asserting that each title is present once on the
  stated side:
  - above: "the preceding paragraph" (item 263), small balls (L2705), locality of the Lambda_UV^2 term (L2806), Jordan
    cut (L2912);
  - below: the conjugate of the half-space state (L4629).

```latex
\paragraph{The cut of the full Gaussian measure: covariance under the rotation that exchanges the half-spaces, and its first-order state (derivation within the class; not closure).}
The preceding paragraph takes covariance under \(R\) as a condition on the assignment. Keep its setting. The Gaussian
integral over the whole chart with the first-order data \(c\), cut along \(D\), that is with the fields at \(x^2=0\) in
the range of \(1_D(J_1,J_3,J_4)\) taken independently on the two sides of \(\Pi\) and identified elsewhere, defines a
kernel on the fields of \(D\). Since the Gaussian action is local in the chart, the integral splits at \(\Pi\) into the
integrals over \(H_-\) and \(H_+\), and the kernel normalised by the uncut integral is \(\tau_D\). The cut uses the
measure, the action at \(c\) and \(D\), and no pairing and no choice of a half-space. A reading with the doubled data
of one half-space is the same cut taken at another configuration, the data of that half-space and their image on the
other, which is \(c\) only for data invariant under the pairing; it uses a reflection of the slice, which by the
paragraph on the conjugate of the half-space state below is not induced by the matrix algebra.

\emph{Covariance.} On configurations, \(R\) acts by \(X^\mu\mapsto\Lambda^\mu{}_\nu X^\nu+2p^1\delta^\mu_1\), with
\(\Lambda=\operatorname{diag}(-1,-1,1,1)\in SO(4)\). This map has unit Jacobian, preserves the Yang--Mills term of
Equation~\eqref{eq:Smatrix} for every configuration, and preserves the cubic term if and only if the components of
\(C_{\mu\nu\lambda}\) with an odd number of indices in \(\{1,2\}\) vanish; at the constant block that term is absent,
by the paragraph on small balls in a reflection plane. It maps the background gauge function
\(\sum_\mu[\bar X_\mu,a^\mu]\) and the ghost operator covariantly. Composed with the unitary that implements the Weyl
automorphism \(R\), it fixes the background and acts on the fluctuations orthogonally. Let \(U\) be the induced map
\(\phi\mapsto\phi\circ R\) on the fields at \(\Pi\), with \(\Lambda\) on the index. Since \(R\) exchanges the two
sides of the cut, the change of variables gives
\[
  \tau_{RD}[Rc]=U\,\tau_D[c]^{\mathrm T}\,U^{-1},\qquad Z[Rc]=Z[c],
\]
for every \(c\) for which the integrals are defined, with the ghost factors invariant. The kernels are real on the
Euclidean section, so \(\tau^{\mathrm T}=\tau^\dagger\), and the relation reads
\(\tau_{RD}[Rc]=\Theta_R\,\tau_D[c]^\dagger\,\Theta_R^{-1}\). Here \(\Theta_R\) is \(U\) composed with the complex
conjugation of the field representation, the antilinear map that \(R\) induces on the fields and momenta at \(\Pi\),
the momenta changing sign. On density matrices it acts as \(\rho\mapsto\Theta_R\rho\,\Theta_R^{-1}\), which for the
real kernels of the Euclidean section is conjugation by \(U\). The assignment \((c,D)\mapsto\tau_D[c]\) is therefore
covariant, and its replica data obey \(F_\tau[Rc,RD]=F_\tau[c,D]\). A datum of the action not transported by \(R\),
such as components of \(C_{\mu\nu\lambda}\) with an odd number of indices in \(\{1,2\}\), would break this.

\emph{First-order state.} With \(\dot\Psi_{\mathrm m}=\tfrac12(\dot\Psi_-+\dot\Psi_+)\) and
\(\dot\Psi_{\mathrm d}=\dot\Psi_--\dot\Psi_+\), let \(\rho_{\mathrm m}\) be the reduced state of the normalised
\(\Psi_0+\varepsilon\dot\Psi_{\mathrm m}\). Then
\[
  \tau_D=\rho_{\mathrm m}+\varepsilon\,a+O(\varepsilon^2),\qquad
  a=\tfrac12\operatorname{Tr}_{\bar D}\bigl(\lvert\dot\Psi_{\mathrm d}\rangle\langle\Psi_0\rvert
  -\lvert\Psi_0\rangle\langle\dot\Psi_{\mathrm d}\rvert\bigr)
  -\mathrm i\operatorname{Im}\langle\Psi_0|\dot\Psi_{\mathrm d}\rangle\,\rho_0
\]
(exact). Here \(a\) is anti-Hermitian, and \(\operatorname{Tr}(a\,f(\rho_0))\) is imaginary for every function \(f\);
for the functions of \(\rho_0\) that give the replica data it is the imaginary part of the first-order formula of the
preceding paragraph, which vanishes on the Euclidean section, while \(a\) vanishes for data invariant under the pairing and is
not zero in general. At first order the Hermitian part of \(\tau_D\) is therefore, as an operator and not only through
its replica data, the reduced state of the superposition, that of the mixture and, in the scalar sectors, the state
for \(c_{\mathrm{even}}\). These three coincide at first order and differ at second order. Since the Hermitian part
commutes with \(X\mapsto\Theta_RX^\dagger\Theta_R^{-1}\), \(\rho_{\mathrm m}\) is covariant at first order. The first
variation of the state assigned by the cut, \(\delta\rho_D=\tfrac12(\delta\tau_D+\delta\tau_D^\dagger)\), is thus a
Hermitian traceless variation of a genuine state, covariant under \(R\), and every first-order replica quantity of
\(\tau_D\) is that of \(\rho_{\mathrm m}\). On balls about \(p\), with the constant proper-time limits used above, it
has no term of order \(\LUV\), and its \(\LUV^2\) term is that of the paragraph on locality of the \(\LUV^2\) term. These statements need no covariance condition. On a two-dimensional Euclidean lattice for a real
scalar with data without symmetry, the cut equals the glued half-space integrals, the displayed relation holds exactly
and fails when a mass field not transported by \(R\) is added, and the first-order exponent of the Hermitian part is
that of the mean preparation and of the reflection-even data. The operator identity was checked on random finite-dimensional states, and the action of \(R\) on random
Hermitian matrices.

These statements are for the constant block and first order about it, the Gaussian order, one loop, the bosonic
sectors with \(n_D=0\), \(\alpha=1\), the Euclidean section and the slice \(x^2=0\). The invariance of the measure
and of the Yang--Mills term holds for the matrix integral at every \(N\), but the cut uses the slice of the Jordan cut
and the locality of the Gaussian action across \(\Pi\). Beyond the Gaussian order the star product couples \(x^2\)
to \(x^1\) through \(\Theta^{12}\), and a cut of the full matrix integral is not constructed. \(\tau_D\) is Hermitian
when the data are invariant under the pairing, and it is then a density matrix under the input of the paragraph on
the conjugate of the half-space state; otherwise it is not shown to be positive beyond first order. That the vacuum
of Assumption~\ref{ass:EE} is the state prepared by the cut of the full measure is an input, now without a pairing or
a choice of half-space. The region is a region of the joint spectrum of the \(J_\mu\), and its identification with a
diamond of Assumption~\ref{ass:EE} uses Assumption~\ref{ass:emergent-op}. These statements do not treat second
order, Dirac fields, nonconstant backgrounds, Moyal corrections or the proper-time limits, and they do not establish
fixed-volume stationarity of the tensor block or derive Assumption~\ref{ass:EE}. Problem~B remains open and
PROGRAMME CONDITIONAL.
```

The latex block above is byte-identical to `payload_src_r1.tex` except for the final blank line (the payload ends with a blank line so that the anchor keeps its preceding blank line).

**Stale passages elsewhere.** I found none that become false.
- Item 263's sentence "Covariance is a condition on the assignment, not derived from Equation~\eqref{eq:Smatrix}"
  (L3469-3470) stays true. It is about item 263's selection, and the new paragraph derives covariance for one specific
  assignment, the measure cut, under its own scoped premises.
- The sentence "These statements do not show that the vacuum of Assumption~\ref{ass:EE} is one of the states above"
  (L3475-3476) also stays true. The new paragraph keeps that identification as an input.

I propose no edit to either sentence.

**3(c) assessment.** Not triggered. The change is a pure insertion. No definition, assumption, scope statement or
status passage is changed, and no existing sentence changes tier. ass:EE is untouched; the payload states that the
vacuum identification is an input.

## Verification scripts

All are in `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\264-b-vacuum-covariance\` and are run from the repository
root. Each run is capped at 5 minutes.

| Script | Checks | Output |
|---|---|---|
| `verify_264_lattice.py` | L0-L6: full cut = glued halves; kernel covariance with transpose; Z invariance; teeth (a) external field, (b) no-transpose form, (c) doubled reading; P-even -> symmetric kernel; first-order Herm part = mean / c_even state; anti-Hermitian part invisible in Renyi; doubled reading = cut at doubled configuration | `verify_264_lattice.out` (10 PASS), `verify_264_lattice_offdefault.out` (3 runs ALL PASS) |
| `verify_264_lemma.py` | F1-F5: Herm(tau) - rho_m = O(eps^2); a-formula and Tr(a f); superposition/mixture/rho_m differ at O(eps^2); dS(tau) = dS(rho_m) (real), imaginary difference (complex); antiunitary identity | `verify_264_lemma.out` (9 PASS), `verify_264_lemma_offdefault.out` (2 runs ALL PASS) |
| `verify_264_matrix.py` | M1-M5: Lambda in SO(4), preserves Theta, slice reflection Pbar not +-Theta; YM invariance at N = 5, 6; Jacobians; gauge function/ghost covariance; cubic-term condition with teeth | `verify_264_matrix.out` (5 PASS) |
| `gen_payload_264.py` | PRE pin, anchor, titles on the stated sides, labels, all outputs PASS, quote-check (14 strings, plus a control), kit guards (23 CTRL fired), extra guards incl. backslash survival and HTML entity (13 XCTRL fired), independent POST by slicing, label/status counts | `gen_output_r1.txt` |

**Reproduction pack** (expected invariant outputs):

```
python proposals/264-b-vacuum-covariance/verify_264_lattice.py
  -> PASS L1 ... (max err 2.2e-16); PASS L2 ... (kernel err 2.2e-16, logdet err 0.0e+00)
  -> TEETH (a) err 1.784e-01, (b) err 1.002e-02, (c) err 7.138e-01;  L4 (max err 1.1e-11); L5 (odd part 9.071e-01; max err 4.4e-11); ALL PASS
python proposals/264-b-vacuum-covariance/verify_264_lattice.py --L 8 --T 4 --m2 1.0 --seed 7 --D 0,2,5    -> ALL PASS
python proposals/264-b-vacuum-covariance/verify_264_lattice.py --L 6 --T 6 --m2 0.05 --seed 11 --D 2      -> ALL PASS (teeth (b) N/A)
python proposals/264-b-vacuum-covariance/verify_264_lattice.py --L 9 --T 3 --m2 2.5 --seed 99 --D 3,4,5   -> ALL PASS (RD = D case)
python proposals/264-b-vacuum-covariance/verify_264_lemma.py [--dD 2 --dB 5 --seed 5 | --dD 4 --dB 3 --seed 77]  -> ALL PASS
python proposals/264-b-vacuum-covariance/verify_264_matrix.py [--seed 9]   -> ALL PASS (generic 1.863e+01 at default seed)
python proposals/264-b-vacuum-covariance/gen_payload_264.py
  -> PRE f06410d59e7a2ee322bcc07f466f1604a77b7076 1503454 B
  -> INS 0bb4d0895a7b5150131c2604b9d605d65ed75e1a 6985 B, 71 CRLF
  -> POST 7fee2c3697e45f1ca3053d69d24835d366089aba 1510439 B; anchor PRE L3481 -> POST L3552; payload POST L3481-3551
  -> labels / Status / Priority / Completion 17 / 11 / 11 / 11 (unchanged)
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/264-b-vacuum-covariance/appH-spliced-r1.tex --probe "The cut of the full Gaussian measure"
  -> rc=[0, 0, 0, 0]; undefined 0; multiply defined 0; Overfull total 0 (>2pt 0, max 0.000pt); 621 pages; probe 1; diff-check control FIRED; CERT PASS
```

**Counterexample teeth summary:**
- the non-transported external field (L2t a);
- the transpose-free covariance form (L2t b);
- the doubled reading (L2t c);
- a generic cubic C (M5);
- the second-order differences of the three states (F3);
- the complex-data imaginary part (F2/F4 complex).

## Decisions Taken

- **Route.** I take the cut of the full measure as the measure-defined assignment, rather than trying to prove the
  uniqueness of a covariant state among all rules. Uniqueness needs a definition of the admissible class of rules,
  which would be an extra input, while the cut is fixed by the measure alone. This favours the derivation: it replaces
  a condition (covariance) by a derived property of a specific, matrix-defined object.
- **The image under R.** I implement it antiunitarily (Theta_R), with the transpose in the kernel relation. A unitary
  form fails on the lattice (teeth b), and the antiunitary form is forced by the exchange of the half-spaces. For density
  matrices it reduces to item 263's usage, so no existing text changes.
- **The cubic term.** I state its invariance condition explicitly rather than assuming C = 0. At the block the term is
  absent by an already integrated result, so the condition costs nothing in the class.
- **Ordering of the open avenues.** Second-order identification is ranked first because it feeds the relative-entropy
  criterion. The RD != D classification is ranked last (no-go extension).
- **Citations.** I add none, to keep the payload verifiable without new literature.

## Milestone assessment

Routine. My suggested code is none, with a possible M-minor note for the gatekeeper's judgement.
- Not M1: stationarity is not derived, and ass:EE stays an assumption.
- Not M2: this is a positive result, not a closure of a route.
- Not M3: no integrated sentence becomes false.

The package discharges item 263's covariance condition for the measure-defined assignment and upgrades the
first-order identification to operator level. It is a sub-lemma, not a critical-path step. It is not a breakthrough
candidate.

## Status-label recommendation

Current critical-path list (ch17 L700ff, appH ledger): A, B, C, D1, E, F, G-derived and N. The affected label is
Problem B only, and it is unchanged: OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change is proposed.

## Author decision needed

None.

## Remaining open step

Closing Problem B still requires:
- (a) the identification of the vacuum of ass:EE with the full-measure cut, which is now the single input in place of a
  covariance condition, a pairing and a half-space choice;
- (b) positivity, or a second-order identification, for second-order arguments;
- (c) a cut beyond the Gaussian order, with Moyal corrections;
- (d) the proper-time limits from the matrix algebra (items 257/262), and the coefficient value (Problem F);
- (e) nonconstant backgrounds and the Jordan cut away from the block, which touches Problem A and ass:dictionary;
- (f) Dirac fields and the second order;
- (g) fixed-volume stationarity of the tensor block itself, as a derivation of ass:EE from eq:Smatrix.

## Special instructions for the gatekeeper

**Re-derive:**
- the kernel relation tau_{RD}[Rc] = U tau^T U^{-1}. In particular, check the transpose (the exchange of the sides of
  the cut) and that the unitary form fails (teeth b);
- the first-order decomposition tau_1 = rho_m' + a, with a anti-Hermitian, and Tr(a f) = item 263's imaginary part;
- the cubic-term condition (M5) against appH L2729-2733.

**Must not be asserted:**
- that covariance or the identification is derived for the vacuum of ass:EE (it is derived for the measure cut, and the
  identification is an input);
- that tau_D is a density matrix in general;
- that a cut of the full (non-Gaussian) matrix integral exists;
- any stationarity or ass:EE derivation.

**Also check:**
- The assumed Weyl-automorphism unitary V (parity about (p^1, 0) in the (1,2) Heisenberg pair) is standard
  Stone-von Neumann; confirm that it suffices.
- The ghost sector is handled through the invariance of its operator, not through a Grassmann kernel transpose. Confirm
  that the scope sentence "with the ghost factors invariant" is adequate.
- The off-default runs, including the RD = D case (`--L 9 --D 3,4,5`).
