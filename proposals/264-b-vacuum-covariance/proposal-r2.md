# Proposal 264-b-vacuum-covariance, round 2

## Result

Round 2 keeps the round-1 mathematics. The gatekeeper re-derived it independently in review-r1 and accepted it with
required revisions. Round 2 corrects one false statement (F1) and tightens wording (F2-F5). Everything below holds
within the item-263 class: constant block and first order about it, Gaussian order, one loop, bosonic sectors with
n_D = 0, alpha = 1, Euclidean section, slice x^2 = 0, Jordan-cut region D.

1. **The cut of the full measure is the transition-matrix reading.** The Gaussian integral over the whole chart at the
   data c, cut along D and normalised by Z[c] = <Psi_+|Psi_->, equals tau_D. The reason is that the Gaussian action is
   local in the chart. The **kernel and its replica data** use only the measure, the action at c, and D. They need
   neither a pairing nor a choice of half-space. A one-side doubled reading is the cut taken at a different
   configuration, and building that configuration needs a reflection of the slice. By appH L4632 the matrix algebra
   does not induce such a reflection.
2. **Covariance is derived, not imposed.** R acts by X -> Lambda X + 2p^1 e_1, with Lambda = diag(-1,-1,1,1) in SO(4).
   - It has unit Jacobian.
   - It preserves the Yang-Mills term at every N.
   - It preserves the cubic term iff the totally antisymmetric part of C has no components with an odd number of
     indices in {1,2} (F3).
   - It maps the gauge function and the ghost operator covariantly, so the ghost determinants on the chart and on the
     covers are invariant (F5).

   The change of variables gives exactly, at Gaussian order:

       tau_{RD}[Rc] = U tau_D[c]^T U^{-1} = Theta_R tau_D[c]^dagger Theta_R^{-1},   Z[Rc] = Z[c].

   The image under R of a kernel X is Theta_R X^dagger Theta_R^{-1} (F5). The identity Theta_R X^dagger
   Theta_R^{-1} = U X^T U^{-1} holds for every X, because K X^dagger K = X^T in the field basis.
3. **First-order operator identity.** tau_D = rho_m + eps a + O(eps^2) exactly at first order.
   - a is anti-Hermitian.
   - Tr(a f(rho_0)) is imaginary for every f; for the replica functions it equals item 263's imaginary part.
   - a vanishes when Psi_+ = Psi_-. That is the case in the scalar sectors for data invariant under the reflection of
     the chart. **a is not zero for data invariant under a pairing with index action L != 1, such as P_*** (F1).

   The Hermitian part of tau_D equals the reduced superposition, the reduced mixture and, in the scalar sectors, the
   c_even state. All three coincide at first order and in general differ at second order (F4).
4. **Inner product (new in r2, F1).** All adjoints, Hermitian parts and reduced states in the paragraph are taken in the
   L^2 inner product of the field representation at Pi. In the connection sector this is the inner product of the
   chart reflection alone. That reflection does not map gauge-invariant probes to gauge-invariant probes (appH
   L4634-4640).
   - Scalar sectors: tau_D is Hermitian for reflection-invariant data.
   - Data invariant under a pairing that acts on the slice fields by L != 1 (P_* for the connection): tau_D^T =
     L tau_D L^{-1}. So tau_D is Hermitian for the L-twisted form, and it is a density matrix only under the OS input of
     the conjugate-of-half-space-state paragraph.
   - The new two-component lattice check K2 reproduces the gatekeeper's tooth: the cut is non-Hermitian (1.605e+00)
     while the L-twist error is 1.8e-15.
5. **Moyal scope (F2).** The locality used for the cut is that of the local first-order data. With Moyal corrections at
   the Gaussian order, or beyond it, the star product couples x^2 to x^1 through Theta^12. No cut is constructed in
   that case.

**Inputs that remain:**
- The vacuum of ass:EE is the full-measure cut.
- In the connection sector, which inner product the state reading uses.

Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Target and status

The target is unchanged from r1, and I re-read the live tree. appH sha1 f06410d59e7a2ee322bcc07f466f1604a77b7076
(= PRE). Re-hashed in this round.

- **Problem B** (appH `sec:status-B`). Ledger label: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME
  CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not
  derived."
- **Original target:** derive delta S_D = 0 for the allowed fixed-volume variations, including the non-conformal tensor
  block, from the microscopic dynamics. By the ch17 criterion, ass:EE must no longer be an assumption, and
  ass:dictionary must not be invoked.
- **Critical-path set** (ch17 L700ff and the ledger): A, B, C, D1, E, F, G-derived, N. No discrepancy with CLAUDE.md.
- **Sub-target:** `B.stationarity-covariance-uniqueness-of-vacuum-assignment`. The package discharges item 263's
  covariance condition for the measure-defined assignment.
- **Classification:** PROGRAMME CONDITIONAL. Not closure.

## Source reading

Digest plus targeted reads; this is not a full scan. In this round I re-read:
- review-r1.md in full;
- proposal-r1.md, the r1 generator and the r1 outputs;
- appH L3386-3480 (item 263; checked its use of "the reflection" for c_even, L3421-3425);
- appH L4626-4646 (the conjugate-of-half-space-state paragraph: the pairing class a(x) -> L(x) a(xbar), P with
  L = diag(1,-1,1,1), P_* with L = diag(-1,1,1,1), the chart reflection with L = 1, the gauge-selection statement
  L = c Theta Pbar Theta^{-1}, and the OS input).

**Label check.** That paragraph carries no `\label` (grep of appH L4580-4660 shows only `sec:status-C` at L4649), so the
payload refers to it in words, as r1 did. The generator asserts that its title occurs once and lies below the anchor.
Labels used: `eq:Smatrix`, `ass:EE`, `ass:emergent-op`; all resolve (generator plus certificate: 0 undefined
references).

No file was unreadable.

## Research and reasoning

Sections 1-3 of r1 (the cut, covariance, the first-order identity) are unchanged and are not repeated here. The
gatekeeper re-derived them in review-r1. The r2 changes follow.

### F1: the inner product, and pairings with index action L != 1

**The cut.** The cut identifies the fields on Pi \ D identically on the two sides.

**What a pairing gives.** Let the data c be invariant under a pairing p that acts on the chart by x -> xbar =
(x^1,-x^2,x^3,x^4) and on the fields by a(x) -> L a(xbar). Then the change of variables a -> L a o p maps the H_+
integral onto the H_- integral, which gives

    Psi_+[c](phi) = Psi_-[c](L phi),   phi a field on Pi.

**Consequence for the kernel.** Write the kernel as tau(x,x') = exp(-xAx/2 - x'Cx'/2 + xBx'), with x the H_- (ket) slice
value and x' the H_+ (bra) value. Then:
- tau^T has (A,B,C) -> (C, B^T, A);
- (L tau L^{-1})(x,x') = tau(Lx, Lx') has (A,B,C) -> (LAL, LBL, LCL).

Psi_+ = Psi_- o L gives C = LAL and B^T = LBL, that is, tau^T = L tau L^{-1}. For real kernels tau^T = tau^dagger
(L^2 adjoint), so L tau is L^2-Hermitian. Equivalently, tau is self-adjoint for the form (u,v)_L = <u, L v>:

    (u, tau v)_L = <u, L tau v> = <L tau u, v> = <tau u, L v> = (tau u, v)_L.

**The form is indefinite on L^2.** L is a unitary involution with both eigenvalues. Positivity of the state reading
therefore cannot come from L^2. It comes only from the Osterwalder-Schrader input of the conjugate-of-half-space-state
paragraph, which asserts a positive reconstruction with the pairing. The review's snippet says "Hermitian for the inner
product twisted by L" and then "a density matrix under the input of that paragraph". I apply it verbatim. It is
correct provided "inner product twisted by L" is read as this form, whose positivity is the input. Special
instruction 3 asks the gatekeeper to confirm that this reading is acceptable.

**Why r1's sentence is false.** For L = 1 (the chart reflection alone, which is the scalar case of item 263) Psi_+ =
Psi_-, so d = 0, a = 0 and tau is Hermitian. For L != 1, generically Psi_-[c] o L != Psi_-[c], so d != 0 and a != 0.
r1's "a vanishes for data invariant under the pairing" and "tau_D is Hermitian when the data are invariant under the
pairing" are therefore false for P and P_* in the connection sector. r1's lattice L3 was scalar-only and so did not
test that case.

**Which inner product.** In the connection sector the L^2 inner product of the Schroedinger representation of a^mu on
Pi is the one in which the chart reflection (L = 1) is the conjugation. By the gauge-selection statement of the
conjugate-of-half-space-state paragraph, L = 1 is not of the form c Theta Pbar Theta^{-1} on the radial block class.
That class contains the constant block, with Theta(xbar) = Theta. So the chart reflection does not map gauge
transformations to gauge transformations, and hence does not map gauge-invariant probes to gauge-invariant probes.
The payload states this explicitly.

**Scope of "needs no pairing".** This remains true of the kernel and its replica data, which use traces only. The
**state** reading of Herm(tau_D) does use a conjugation, namely the L^2 inner product. In the last scope paragraph I
changed "an input, now without a pairing or a choice of half-space" to "an input; its kernel and replica data need no
pairing or choice of half-space". This is my own consequent edit, so that the scope matches F1.

**Check (verify_264_connection.py, new).** Setup: a two-component Gaussian field with random SPD 2x2 link and site
matrices (generic component coupling) and Dirichlet boundaries.
- K0: the full cut with D doubled, built independently, equals the glued half-spaces (max err 1.8e-15).
- K1: Lam = 1 data, i.e. the chart reflection alone with the components coupled: tau Hermitian (herm err 1.8e-15).
- K2: Lam = L = diag(1,-1) data: tau not Hermitian, but tau^T = L tau L^{-1} (non-Hermiticity 1.605e+00; L-twist err
  1.8e-15). This is the gatekeeper's F1 tooth, reproduced.
- K3 (teeth): generic data are neither Hermitian nor L-twisted (non-Hermiticity 3.156e+00; L-twist 3.406e+00).
- K4: first order about a background invariant under both pairings. The anti-Hermitian part vanishes for Lam = 1 and
  not for Lam = L (|a| Lam=1 1.1e-11; |a| Lam=L 7.037e-01). This is the direct counterexample to r1's sentence.
- K5: two-component R covariance with Lambda on the index, Lam_R = diag(-1,1). Result: tau_{RD}[Rc] = U tau^T U^{-1}
  and Z[Rc] = Z[c], while the no-transpose form fails (kernel err 8.9e-16, logdet err 8.5e-14; no-transpose
  1.606e-01). This extends r1's scalar L2 to a component-coupled field with index action.

Off-default runs, all ALL PASS:
- (7,3, seed 5, D 1,2,4);
- (5,2, seed 77, D 1). Here |D| = 1 is still non-vacuous, since B is 2x2: non-Hermiticity 1.093e+00; L-twist err
  3.5e-18;
- (8,5, seed 2024, D 0,3,4,7), the RD = D case.

### F2: Moyal corrections already at the Gaussian order

I accept this. At first order about the block, the Gaussian operator contains star commutators with the first-order
data. The cut uses the local (Poisson-limit) operators of items 259/260, so the obstruction starts with the Moyal
corrections at the Gaussian order. I used the review's sentence verbatim. The "do not treat ... Moyal corrections"
clause later in the scope paragraph is consistent with it and is kept.

### F3: totally antisymmetric part of C

The cubic term is Tr(C_{mu nu la} X^mu [X^nu, X^la]) up to normalisation. By the cyclicity of the trace, only the
totally antisymmetric part of C enters (L2729). So "iff the components of C with odd count vanish" fails in the "only
if" direction for components outside that part. Both sentences are corrected. verify_264_matrix M5 already tests
totally antisymmetric C (eps.v), so its tooth is unaffected.

### F4: "in general"

I accept this. lemma F3 shows a generic nonzero second-order difference, not a universal one. For example, if
Psidot_- = Psidot_+ and the second-order terms agree, the superposition and the mixture coincide to that order.

### F5: ghost determinants; image of a kernel

Both are applied.
- **Ghosts.** The ghosts enter the replica data through the determinant of their invariant operator on the chart and
  on the n-sheeted covers, not through a Grassmann kernel transpose. The wording now says so.
- **Image of a kernel.** The clause "the image under R of a kernel X being Theta_R X^dagger Theta_R^{-1}" ties
  "therefore covariant" to item 263's state-level definition. I checked that it is correct for complex kernels too:
  Theta_R = U K gives Theta_R X^dagger Theta_R^{-1} = U (K X^dagger K) U^{-1} = U X^T U^{-1}. On Hermitian X it reduces
  to Theta_R X Theta_R^{-1}, which is item 263's usage on density matrices.

### Updated no-go fork (r1 section 4, corrected per F1)

- **G1(ii)** is corrected to: "for data invariant under the chart reflection, in the scalar sectors, tau_D is Hermitian;
  for data invariant under a pairing with L != 1, tau_D^T = L tau_D L^{-1}".
- **G2:** positivity beyond first order is unchanged.
- **G3** now starts at the Moyal-corrected Gaussian order (F2).

**Ranked open avenues** (derivation-first; the review's ranking is adopted):
1. **Second-order identification or positivity of Herm(tau_D) on small balls.** This feeds the relative-entropy
   criterion (appH L2236ff). It is ungated.
2. **The connection-sector conjugation (from F1).** Test whether the measure cut, written in the one-form variables
   A_nu = a^mu omega_{mu nu}, identifies the fields across Pi compatibly with P_*. The hypothesis to relax is the
   identity identification of a^mu across Pi. If it holds, the state reading of the cut and the L4642 selection would
   coincide, and the residual inner-product input of point 4 would be removed. This is the positive-aimed follow-up
   created by F1.
3. **Transfer to radial block backgrounds and the wedge via R_pi about Sigma** (L4595).
4. **A cut with Moyal corrections at the Gaussian order, then beyond.** This touches Problem A.
5. **Lorentzian in-vacuum preparation.** This is gated on Problem E.
6. (bottom) Classifying D-dependent rules with RD != D. The only plausible outcome is the same selection statement in
   another class.

### Literature

None added. The CRT / Bisognano-Wichmann orientation is not used in the payload and is not independently verified.

## Claim classification

| Claim | Tier |
|---|---|
| The cut of the full Gaussian measure normalised by Z equals tau_D | derived within the class (Gaussian order, local first-order data) |
| The kernel and replica data of the cut need no pairing or half-space choice | derived within the class |
| A one-side doubled reading is the cut at the doubled configuration, which needs a slice reflection | derived (lattice L6, appH L4632) |
| R has unit Jacobian, preserves YM at every N, and preserves the cubic term iff the totally antisymmetric part of C has no odd-{1,2} components | established identity |
| Gauge function and ghost operator are covariant; ghost determinants on the chart and covers are invariant | established identity |
| tau_{RD}[Rc] = U tau_D[c]^T U^{-1} = Theta_R tau^dagger Theta_R^{-1}, Z[Rc] = Z[c] | derived within the class (exact at Gaussian order) |
| Theta_R X^dagger Theta_R^{-1} = U X^T U^{-1} for every kernel X | established identity |
| tau = rho_m + eps a + O(eps^2), a anti-Hermitian, Tr(a f) = item 263's imaginary part | established identity (finite-dim, exact first order) |
| a = 0 iff d = 0 (in particular when Psi_+ = Psi_-, e.g. scalar sectors with reflection-invariant data); a != 0 for L != 1 pairing-invariant data | established (formula) + lattice K4 |
| Superposition = mixture = c_even state = Herm(tau) at first order; in general they differ at second order | established (finite-dim) + derived within the class (c_even, scalar sectors) |
| For pairing data with index action L: tau_D^T = L tau_D L^{-1} | derived within the class (change of variables) + lattice K2 |
| Adjoints and reduced states are those of the L^2 inner product; in the connection sector it is that of the chart reflection, which does not map gauge-invariant probes to gauge-invariant probes | established (definition) + conditional on the gauge-selection statement of appH L4634-4640 (radial block class, Poisson limit) |
| tau_D is a density matrix for P_*-invariant data | conditional on the OS input (appH L4642) |
| No order-Lambda_UV term and area Lambda_UV^2 term for the measure-defined assignment on balls about p | conditional on the premises of items 259-260 |
| Vacuum of ass:EE = the full-measure cut | input |
| Choice of inner product for the state reading in the connection sector | input (F1) |
| Positivity of tau_D beyond first order | unresolved |
| Cut with Moyal corrections at Gaussian order or beyond | unresolved |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`, Problem B. This is one inserted paragraph; nothing is replaced and no
existing sentence is edited.
- **Anchor:** the single line `\paragraph{The interface-deformed cone operator (model classification; not closure).}`.
  It occurs once, at PRE L3481, and the paragraph is inserted immediately before it, using the canonical prepend. The
  bytes before the anchor are `L.\r\n\r\n` (the end of item 263 and a blank line). The payload ends with a blank line,
  so the join keeps one blank line on each side.
- **Kept:** all existing text.
- **Labels:** `eq:Smatrix` (ch03), `ass:EE` (ch06), `ass:emergent-op` (ch08), all verified. No `\label`, no `\cite`, no
  Status/Priority/Completion text. The status sentence appears exactly once, at the close.
- **Paragraphs referred to by description:**
  - above: "the preceding paragraph" (item 263), small balls, locality of the Lambda_UV^2 term, Jordan cut;
  - below: the conjugate of the half-space state.

  The generator asserts that each title is present once and lies on the stated side.
- **Verbatim F1 snippets.** The generator extracts both `latex` blocks from review-r1.md and asserts that each occurs
  exactly once in the payload after whitespace normalisation (guard `snippet-verbatim`, with a positive control).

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
Equation~\eqref{eq:Smatrix} for every configuration, and preserves the cubic term if and only if the components of the totally
antisymmetric part of \(C_{\mu\nu\lambda}\) with an odd number of indices in \(\{1,2\}\) vanish; at the constant block that term is absent,
by the paragraph on small balls in a reflection plane. It maps the background gauge function
\(\sum_\mu[\bar X_\mu,a^\mu]\) and the ghost operator covariantly. Composed with the unitary that implements the Weyl
automorphism \(R\), it fixes the background and acts on the fluctuations orthogonally. Let \(U\) be the induced map
\(\phi\mapsto\phi\circ R\) on the fields at \(\Pi\), with \(\Lambda\) on the index. Since \(R\) exchanges the two
sides of the cut, the change of variables gives
\[
  \tau_{RD}[Rc]=U\,\tau_D[c]^{\mathrm T}\,U^{-1},\qquad Z[Rc]=Z[c],
\]
for every \(c\) for which the integrals are defined, with the ghost determinants on the chart and on the covers
invariant. The kernels are real on the
Euclidean section, so \(\tau^{\mathrm T}=\tau^\dagger\), and the relation reads
\(\tau_{RD}[Rc]=\Theta_R\,\tau_D[c]^\dagger\,\Theta_R^{-1}\), the image under \(R\) of a kernel \(X\) being
\(\Theta_RX^\dagger\Theta_R^{-1}\). Here \(\Theta_R\) is \(U\) composed with the complex
conjugation of the field representation, the antilinear map that \(R\) induces on the fields and momenta at \(\Pi\),
the momenta changing sign. On density matrices it acts as \(\rho\mapsto\Theta_R\rho\,\Theta_R^{-1}\), which for the
real kernels of the Euclidean section is conjugation by \(U\). The assignment \((c,D)\mapsto\tau_D[c]\) is therefore
covariant, and its replica data obey \(F_\tau[Rc,RD]=F_\tau[c,D]\). A datum of the action not transported by \(R\),
such as components of the totally antisymmetric part of \(C_{\mu\nu\lambda}\) with an odd number of indices in
\(\{1,2\}\), would break this.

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
preceding paragraph, which vanishes on the Euclidean section, while \(a\) vanishes when \(\Psi_+=\Psi_-\), as in the scalar sectors
for data invariant under the reflection, and is not zero in general. At first order the Hermitian part of \(\tau_D\) is therefore, as an operator and not only through
its replica data, the reduced state of the superposition, that of the mixture and, in the scalar sectors, the state
for \(c_{\mathrm{even}}\). These three coincide at first order and in general differ at second order. Since the Hermitian part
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
and the locality of the Gaussian action across \(\Pi\). Beyond the local form of the first-order data, that is
with Moyal corrections at the Gaussian order or beyond it, the star product couples \(x^2\) to \(x^1\) through
\(\Theta^{12}\), and a cut of the full matrix integral is not constructed. Adjoints and reduced states here are those of the fields at \(\Pi\) with the \(L^2\) inner product of the field
representation; in the connection sector this is the inner product of the reflection of the chart alone, which by
the paragraph on the conjugate of the half-space state does not map gauge-invariant probes to gauge-invariant
probes. In the scalar sectors \(\tau_D\) is Hermitian for data invariant under the reflection. For data invariant
under a pairing that acts on the fields at \(\Pi\) by \(L\neq1\), such as \(P_\ast\), it obeys
\(\tau_D^{\mathrm T}=L\,\tau_D\,L^{-1}\), so it is Hermitian for the inner product twisted by \(L\), and it is
then a density matrix under the input of that paragraph. Otherwise \(\tau_D\) is not shown to be positive beyond
first order. That the vacuum
of Assumption~\ref{ass:EE} is the state prepared by the cut of the full measure is an input; its kernel and replica data
need no pairing or choice of half-space. The region is a region of the joint spectrum of the \(J_\mu\), and its identification with a
diamond of Assumption~\ref{ass:EE} uses Assumption~\ref{ass:emergent-op}. These statements do not treat second
order, Dirac fields, nonconstant backgrounds, Moyal corrections or the proper-time limits, and they do not establish
fixed-volume stationarity of the tensor block or derive Assumption~\ref{ass:EE}. Problem~B remains open and
PROGRAMME CONDITIONAL.

```

The block above is byte-identical to `payload_src_r2.tex` (LF; the generator converts it to CRLF). It ends with a blank
line, so the anchor keeps its preceding blank line.

**r1 -> r2 diff table**

| # | r1 text | r2 text | Finding |
|---|---|---|---|
| 1 | "preserves the cubic term if and only if the components of \(C_{\mu\nu\lambda}\) with an odd number..." | "...the components of the totally antisymmetric part of \(C_{\mu\nu\lambda}\) with an odd number..." | F3 |
| 2 | "with the ghost factors invariant." | "with the ghost determinants on the chart and on the covers invariant." | F5 |
| 3 | "...\(\Theta_R^{-1}\). Here \(\Theta_R\) is..." | "...\(\Theta_R^{-1}\), the image under \(R\) of a kernel \(X\) being \(\Theta_RX^\dagger\Theta_R^{-1}\). Here..." | F5 |
| 4 | "such as components of \(C_{\mu\nu\lambda}\) with an odd number of indices..." | "such as components of the totally antisymmetric part of \(C_{\mu\nu\lambda}\) with an odd number of indices..." | F3 |
| 5 | "while \(a\) vanishes for data invariant under the pairing and is not zero in general." | review snippet 1 verbatim: "while \(a\) vanishes when \(\Psi_+=\Psi_-\), as in the scalar sectors for data invariant under the reflection, and is not zero in general." | F1 |
| 6 | "These three coincide at first order and differ at second order." | "These three coincide at first order and in general differ at second order." | F4 |
| 7 | "Beyond the Gaussian order the star product couples \(x^2\) to \(x^1\) through \(\Theta^{12}\)," | "Beyond the local form of the first-order data, that is with Moyal corrections at the Gaussian order or beyond it, the star product couples \(x^2\) to \(x^1\) through \(\Theta^{12}\)," | F2 |
| 8 | "\(\tau_D\) is Hermitian when the data are invariant under the pairing, ... otherwise it is not shown to be positive beyond first order." | review snippet 2 verbatim ("Adjoints and reduced states here are those of ... Otherwise \(\tau_D\) is not shown to be positive beyond first order.") | F1 |
| 9 | "is an input, now without a pairing or a choice of half-space." | "is an input; its kernel and replica data need no pairing or choice of half-space." | F1 (own consequent scope fix) |

No other byte changes (`diff payload_src_r1.tex payload_src_r2.tex` shows exactly these hunks).

**Stale passages elsewhere:** none, as r1 and confirmed by review-r1. No edit to item 263.

**3(c):** not triggered. This is a pure insertion with no change to a definition, assumption, scope or status passage.

## Verification scripts

All scripts are in `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\264-b-vacuum-covariance\` and are run from the
repository root, with each run capped at 5 minutes. r1 artifacts are kept unchanged. That includes `gen_payload_264.py`
(sha1 61ca009dea1b79791ff6f14f94e3da96d05d8a4f, the r1 generator, not edited), `payload_src_r1.tex`,
`payload_r1_crlf.tex`, `appH-spliced-r1.tex` and `cert_264_r1_output.txt`.

| Script | Checks | Output |
|---|---|---|
| `verify_264_lattice.py` (r1, unchanged) | L0-L6, scalar | `verify_264_lattice.out`, `verify_264_lattice_offdefault.out` |
| `verify_264_lemma.py` (r1, unchanged) | F1-F5, finite-dim | `verify_264_lemma.out`, `verify_264_lemma_offdefault.out` |
| `verify_264_matrix.py` (r1, unchanged) | M1-M5 | `verify_264_matrix.out` |
| `verify_264_connection.py` (**new**, F1) | K0-K5: two-component cut = glued halves; Lam=1 Hermitian; Lam=L non-Hermitian with tau^T = L tau L^{-1}; generic teeth; first-order a = 0 vs != 0; two-component R covariance with index action | `verify_264_connection.out` (6 PASS), `verify_264_connection_offdefault.out` (3 runs ALL PASS) |
| `gen_payload_264_r2.py` (**new**) | PRE pin; anchor; titles; labels; all outputs PASS; quote-check (20 strings vs output files plus a control; the 6 r2-new connection strings also verbatim in proposal-r2.md plus a control); kit guards (23 CTRL); extra guards (15 XCTRL, incl. backslash-survival, html-entity, snippet-verbatim, r1-withdrawn wording); independent POST | `gen_output_r2.txt` (generator sha1 ebb1994395957c5096620ac42c8bfc44ac139108) |

**Reproduction pack**

```
python proposals/264-b-vacuum-covariance/verify_264_connection.py
  -> PASS K0 (max err 1.8e-15); PASS K1 (herm err 1.8e-15)
  -> PASS K2 (non-Hermiticity 1.605e+00; L-twist err 1.8e-15)          [gatekeeper F1 tooth: tau non-Hermitian, tau^T = L tau L^{-1}]
  -> PASS K3 (non-Hermiticity 3.156e+00; L-twist 3.406e+00)            [teeth]
  -> PASS K4 (|a| Lam=1 1.1e-11; |a| Lam=L 7.037e-01)                   [r1 sentence counterexample]
  -> PASS K5 (kernel err 8.9e-16, logdet err 8.5e-14; no-transpose 1.606e-01); ALL PASS
python proposals/264-b-vacuum-covariance/verify_264_connection.py --L 7 --T 3 --seed 5 --D 1,2,4        -> ALL PASS
python proposals/264-b-vacuum-covariance/verify_264_connection.py --L 5 --T 2 --seed 77 --D 1           -> ALL PASS (non-Hermiticity 1.093e+00; L-twist err 3.5e-18)
python proposals/264-b-vacuum-covariance/verify_264_connection.py --L 8 --T 5 --seed 2024 --D 0,3,4,7  -> ALL PASS (RD = D)
python proposals/264-b-vacuum-covariance/verify_264_lattice.py | verify_264_lemma.py | verify_264_matrix.py  -> as r1 (unchanged; ALL PASS)
python proposals/264-b-vacuum-covariance/gen_payload_264_r2.py
  -> PRE   sha1 f06410d59e7a2ee322bcc07f466f1604a77b7076  1503454 B
  -> review-r1 corrected snippets extracted: 2; extra guards: CLEAN; 23 CTRL-FIRED; 15 XCTRL-FIRED
  -> INS   sha1 a174e40d0b6c2e704d92684e22290dbd62496545  7895 B  CRLF=80 (no lone CR/LF, ASCII, no BOM)
  -> POST  sha1 54c307bed6c549dda45b5718a149a777c1bd5cb4  1511349 B; anchor PRE L3481 -> POST L3561; payload POST L3481-3560
  -> labels / Status / Priority / Completion 17 / 11 / 11 / 11 (unchanged)
independent POST (python slicing pre[:i]+INS+pre[i:], separate from the generator):
  -> POST 54c307bed6c549dda45b5718a149a777c1bd5cb4 1511349 == spliced file: True; bytes before anchor b'L.\r\n\r\n'
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/264-b-vacuum-covariance/appH-spliced-r2.tex --probe "The cut of the full Gaussian measure"
  -> rc=[0, 0, 0, 0]; undefined citations 0, undefined references 0, multiply defined 0
  -> Overfull hbox: total 0, > 2.0pt 0, max 0.000pt; 621 pages; probe 1; diff-check control FIRED; CERT PASS
```

Key `payload guards` / `CTRL` / `XCTRL` lines (full log in `gen_output_r2.txt`):
- `payload guards: CLEAN`;
- `CTRL-FIRED` for bom, bare-lf, bare-cr, control-byte, double-blank, trailing-ws, label, display-balance,
  inline-balance, brace-balance, long-inline, non-ascii, start, closer, closer-count, closure-claim, process-language,
  cite, new-label, escape-tail, inline-split, double-backslash-cmd and orphan-name (23);
- `XCTRL-FIRED` for backslash-survival, quoted-decimals, html-entity, forbidden, env-balance, display-balance,
  doubled-backslash, status-count, label-text, ws-missing, ws-withdrawn, cite-count, closer, snippet-verbatim and
  ws-withdrawn#r1 (15).

The live appH is unchanged after the certificate (sha1 f06410d5...). No bib change.

## Decisions Taken

- **The F1 snippets are applied verbatim.** I checked both against the appH source (L4629-4642: pairing class, P_*
  index action, gauge selection excluding L = 1, OS input) and against the new lattice check K2/K4. Both are correct.
  "Inner product twisted by L" names an indefinite form whose positivity is exactly the OS input that the same sentence
  invokes. I keep the review's wording rather than writing "form", to stay verbatim, and flag the reading to the
  gatekeeper.
- **Own consequent scope fix (diff row 9).** "Now without a pairing or a choice of half-space" would overstate the
  result after F1, because the state reading uses a conjugation. I narrowed it to the kernel and replica data. Rejected
  alternative: deleting the clause. That would lose the genuine r1 gain, which is that the replica data, and hence the
  entropy functional at first order, are pairing-free.
- **Numbers in F1 scope.** The new connection check is used only in the proposal, not in the payload. The payload's
  lattice sentence still describes the r1 scalar lattice only. Rejected alternative: adding a sentence on the
  two-component check to the payload. The statement there is derived by a change of variables and does not need a
  numerical citation.
- **Follow-up ranking.** I adopted the review's ranking, with avenue 2 (connection-sector conjugation) as the
  positive-aimed follow-up that F1 creates.

## Milestone assessment

Routine: a bounded sub-lemma. It is not M1-M5 and not a breakthrough candidate. I agree with review-r1.

## Status-label recommendation

Critical-path set: A, B, C, D1, E, F, G-derived, N. The only affected label is Problem B, which stays unchanged: OPEN /
CRITICAL PATH / PROGRAMME CONDITIONAL. No label change is proposed.

## Author decision needed

None.

## Remaining open step

As r1, with F1's addition:
- (a) the identification of the ass:EE vacuum with the full-measure cut;
- (a') in the connection sector, the inner product of the state reading. Either derive that the cut identifies the
  slice fields compatibly with P_* (avenue 2), or keep it as the OS input;
- (b) positivity or a second-order identification;
- (c) a cut with Moyal corrections, at the Gaussian order and beyond;
- (d) the proper-time limits and the coefficient (items 257/262, Problem F);
- (e) nonconstant backgrounds and the Jordan cut away from the block (Problem A, ass:dictionary);
- (f) Dirac fields and the second order;
- (g) fixed-volume stationarity of the tensor block, as a derivation of ass:EE from eq:Smatrix.

## Special instructions for the gatekeeper

1. **Snippets.** Check that both review-r1 snippets appear verbatim (the `snippet-verbatim` guard extracts them from
   review-r1.md) and that `diff payload_src_r1.tex payload_src_r2.tex` shows only the nine rows of the diff table.
2. **New check.** Re-run `verify_264_connection.py`, with at least one off-default run of your own. K2 should reproduce
   your F1 tooth and K4 the first-order counterexample.
3. **"Inner product twisted by L".** Confirm the reading: an indefinite form on L^2, with positivity supplied only by
   the OS input.
4. **Diff row 9.** Confirm my own consequent narrowing.
5. **Must not be asserted:**
   - that the vacuum identification or the connection-sector inner product is derived;
   - that tau_D is a density matrix in general or for P_*-invariant data without the OS input;
   - any cut with Moyal corrections;
   - any stationarity or ass:EE derivation.
6. **Integrator.** Canonical prepend of `payload_r2_crlf.tex` before the single anchor. Expected POST sha1
   54c307bed6c549dda45b5718a149a777c1bd5cb4 (1511349 B) from PRE f06410d5....
