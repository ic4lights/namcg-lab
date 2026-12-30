# Proposal 325-a-nonconstant-background-algebra-lift, round 1

## Result

Within the Darboux class — coordinate matrices within Hilbert--Schmidt
distance of a Darboux tuple, with the positive-definite form \(h\) and
its selection taken as inputs — the Presentation-A algebra of
Definition~\ref{def:rhoD} is constructed on nonconstant backgrounds at
first order in the background gradient, together with its four recorded
components:

- **Slice**: the zero set of the dressed slice coordinate
  \(J'_2=\sigma^2(J^Y)\), a graph over \(\Pi\) of first-order height
  \(-\epsilon(\theta_0 b)_2\) (implicit function theorem; the
  constant-block "only \(c=0\)" slice-preservation condition becomes
  automatic because cut, slice coordinate and slice tuple are functions
  of the one commuting tuple \(J^Y\)).
- **Cut**: \(1_{\sigma^{-1}(R)}(J^Y)\), the constant-block cut with the
  region relabelled by the symbol; its difference from \(1_R(J^Y)\) is
  supported within distance \(\epsilon\lvert\theta_0 b\rvert\) of
  \(\partial R\) (exact), and the derivative of its form at
  \(\epsilon=0\) is the boundary transport
  \(-\int_{\partial R}(\theta_0 b\cdot n)\,\bar\phi\psi\,d\sigma\).
- **Momenta**: the constant-block momenta pulled back to the graph with
  the explicit first-order tilt of the normal-derivative data; the
  lifted canonical commutators equal the constant-block ones on the
  graph-evaluated data up to that tilt and the induced density, and the
  lifted one-particle symplectic form is unitarily equivalent to the
  constant-block form by density rescaling (exact).
- **State**: the restriction of the Gaussian kernel about \(X\) to the
  lifted algebra (quasi-free, restricted covariance), with the
  constant-block first-order split into state-change-at-fixed-cut and
  cut-change-at-fixed-state. The identification with the state prepared
  by the background dynamics remains open.
- **Centre**: to first order, the normal electric flux through the
  relabelled boundary with the dressed derivative (the linearised gauge
  generator is the constant-block Gauss operator plus a
  background-gradient correction, exactly for symbols of degree at most
  2), carried along as at the constant block.

Structural observation: the \(b_2\neq0\) support obstruction of the mode
paragraph is an artifact of the cross-tuple comparison (cut of \(X\)
versus slice of the constant block). Within the dressed tuple the cut
and the slice are functions of one commuting tuple and commute exactly,
for every background profile; the corpus obstruction record stays valid
for the comparison it governs.

The construction is bounded: Darboux/Hilbert--Schmidt class, first
order in the background gradient, Euclidean section, selection an input.
The general non-Darboux background (including the noncentral rank-4
stationary point), orders beyond the first, the dynamical state
identification, the electric centre and gauge-invariant subalgebra on
the noncommuting background itself (sibling edge), the \(\mathcal
R_b\)/Moyal-remainder cover lift for replica data, and the derivation of
the selection all remain open. Problem A remains OPEN; this package does
not close sub-problem 1 in general. It supplies derivation-grade data
for the frontier edge `A.route-b.constant-block-restriction-lift`
without meeting that edge's success criterion (a version of the
construction on nonconstant backgrounds in general).

## Target and status

**Problem**: Problem A (infrared dictionary), route (b), missing-step
sub-problem 1, recorded at `chapters/appH-microscopic-proofs.tex`
L3566--3569 (verbatim):

> "includes two sub-problems: constructing that algebra on nonconstant
> backgrounds, with its slice, canonical momenta, state and centre; and
> an error-controlled identification of the algebraic inclusion generated
> by \(K_0\) (or of \([\hat X,\Phi]\)) with the modular Hamiltonian
> \(H_D\) of a causal diamond, or with the mutual-information functional
> \(U_{\mathrm{ent}}[I(A:B)]\) ..."

Sub-problem 2 (the identification) was just bounded by package 324
(ACCEPTED) and is not attacked here.

**Ledger status** (`appH` L15--17, verbatim): "Status: OPEN. Priority:
CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME
CONDITIONAL." The ledger target (L17--22): "Assumption~\ref{ass:dictionary}
derived, or the chains of the other critical-path problems re-derived
without invoking it. Neither is achieved; the general matrix-to-modular
map, a sub-problem of the second for the chains that use the algebra of
Definition~\ref{def:rhoD}, remains unproved."

**Original target** (`chapters/ch17-agenda.tex` L721--723, item 1 of
`sec:ch17-done`, verbatim): "Problem~A: Assumption~\ref{ass:dictionary}
is derived, or the chains of the other items are re-derived without
invoking it. Renaming the same map does not meet this item." The route
(b) clause for this sub-problem (ch17 L404--409, verbatim): "For the
chains that use the Presentation-A algebra of
Definition~\ref{def:rhoD}, this includes constructing that algebra on
nonconstant backgrounds and identifying its modular Hamiltonian from
matrix data (Section~\ref{sec:status-A}); neither step derives
Assumption~\ref{ass:dictionary}."

**Frontier edge**: `A.route-b.constant-block-restriction-lift`
(`reports/graph/frontier.yaml`, rank_post332: 2, state: untried,
closure_relevance gate). Requires symbols: (1) a version of the
constant-block slice/momenta/state/centre construction on nonconstant
backgrounds; (2) the first-order tuple of items 212--215 and 227. This
package addresses (1) within the Darboux class and (2) at first order
through the dressed-tuple calculus.

**Dependencies** (all corpus-internal, all accepted):
- Item 196 (package 282, ACCEPTED): Darboux-tuple dressing — the tuple
  \(Y\), symbols \(\sigma^\mu\), commuting \(J'_\mu=\sigma^\mu(J^Y)\),
  cut \(1_{\sigma^{-1}(R)}(J^Y)\), gauge-action identity, Moyal-remainder
  records. This package consumes its first-order data and does not
  re-attempt its cut half.
- Item 212 (package 298): the \(b_2=0\) exact construction at the
  constant block (slice \(\Pi\), momenta, symplectic form, state
  covariances) — the construction being lifted.
- Item 227 (package 316): the covariance identity
  \(O_\epsilon^{\mathrm T}C_0O_\epsilon=\mathrm{diag}(M_\epsilon^{-1/2},
  M_\epsilon^{1/2})\), \(M_\epsilon=O_\epsilon^{\mathrm T}\Delta_\Pi
  O_\epsilon\) — re-run here as a control (Part E1).
- The Weyl functional calculus records (appH L2627--2757), the Gaussian
  kernel records (L2575--2626), the Gauss-law/centre records
  (L2989--3044), the constant-block Jordan-cut records (L4307--4408).

**Standing caveat** (appH L3574--3576, verbatim): "Neither sub-problem
is part of the statement of Assumption~\ref{ass:dictionary}, and the two
do not meet the item by themselves". This package is consistent with
that caveat: it constructs one sub-problem in one class at first order,
derives no assumption, and closes nothing in Problem A.

**Classification**: PROGRAMME-CONDITIONAL (ledger). This package: a
conditional result (selection input) whose within-class derivations are
established; not a closure.

## Source reading

**Mode**: digest + targeted reads. No full scan is claimed. The digest
(`scratch/digest.md`) was current at dispatch (head
228d735c492e711abe18f56550495ee58976efa3, chapters-hash
fb57678ad6bc6383, dirty-chapters: no, 30 files, appH 10836 lines).
Because DIGEST CURRENT is not evidence of freshness on a dirty tree,
every pin below was recomputed from live bytes by `verify_325_r1.py`
Part A and matches the digest prefixes: appH
sha256=21f9e9562a6068368bf5aae228d3f5394356c1634b52a67d861bd0d1a3e70083
(1811292 B; sha1 f4f130e1afbcb35ac0be1d6b03c934ebee9630f4), ch06
76319b1dae5402cdeb81ddd59b585feaf55b06b740042007044ba18aa6f4d34a
(26809 B), ch17 d21372c7cf796f05a6e8a86c01789332a26bbff1d603347e4444a07fe31f1ab6
(40850 B). No file was unreadable.

**Read in full (relevant part)**: the Problem A entry of appH
(L12--3591: ledger label L12--24; Darboux paragraph L2223--2296; replica
data of Darboux-tuple cuts L2448--2509; Gaussian kernel gauge term
L2575--2626; Weyl functional calculus L2627--2681; \(P_\omega\) at first
order L2683--2757; slice/momenta/state paragraph L2880--2930; Gauss-law
paragraph L2989--3044; third-term/edge-sector paragraph L3046--3087;
item 227 paragraph L3089--3122; closed-form \(C_2\) paragraph
L3124--3139; Missing step L3557--3587; supply verdicts L3589--3590);
the constant-block Jordan-cut paragraph of the Problem B section
(L4307--4408). ch06 L120--279 (Presentation-A algebra paragraph
L125--173; `def:rhoD` L175--190). ch17 L382--429 (Problem A criterion)
and L660--759 (order of work, gating, `sec:ch17-done` items).
`reports/graph/frontier.yaml` edge blocks for this edge, the sibling
edge, `A.P-omega-slice-momenta-state-on-range` and
`A.dictionary-free-region-diamond-identification`. `reports/ledger.md`
items 216--231 and packages 322/323/324. `reports/sme-scout-20261229-1113.md`.
`proposals/324-a-matrix-to-modular-map/review-r1.md`,
`proposals/282-a-nonconstant-jordan-cut/review-r1.md` (scope list),
`proposals/298-a-pomega-slice-momenta-state/proposal-r1.md` (scope),
`MILESTONE.md`.

**Why no full scan**: the mandatory payload adds one conditional
paragraph and changes no definition, assumption, scope statement or
status passage (protocol item 3(c) is not triggered). The optional
secondary ch06 edit recorded under "Proposed changes" would be a
scope-statement change and is flagged there as triggering the gatekeeper
full scan at integration.

## Research and reasoning

### 0. Conventions

The star product is fixed by the Weyl map of the corpus: \(W(f)=\int
\widetilde f(k)\,e^{\mathrm ik\cdot\hat X}\) with
\([\hat X^\mu,\hat X^\nu]=\mathrm i\Theta^{\mu\nu}\) and
\(W(f)W(g)=W(f\star g)\). On the Darboux tuple the commutator is
central, so Baker--Campbell--Hausdorff is exact on the exponential
factors: \(e^{\mathrm ik\cdot\hat X}e^{\mathrm il\cdot\hat X}=
e^{-\frac{\mathrm i}{2}k\Theta l}\,e^{\mathrm i(k+l)\cdot\hat X}\),
whence in position space

\[
  f\star g=\sum_{n\ge0}\frac{1}{n!}\Bigl(\frac{\mathrm i}{2}\Bigr)^n
  \Theta^{a_1b_1}\cdots\Theta^{a_nb_n}\,
  (\partial_{a_1}\cdots\partial_{a_n}f)(\partial_{b_1}\cdots\partial_{b_n}g).
\]

This convention is not imported from the literature; it is pinned by
consistency with the corpus's own recorded identities, all of which Part
C verifies symbolically in 2D (\(\Theta^{xy}=\theta\)):
\([\sigma,f]_\star=\mathrm i\theta^{ab}\partial_a\sigma\,\partial_bf\)
exactly for \(\deg\sigma\le2\) (appH L2290); the Jordan-combination
parity (odd Moyal orders of
\(\tfrac12(f\star\phi+\phi\star f)-f\phi\) vanish);
\((\mathcal J-\mathcal M)_f=-\tfrac18\theta_0^{\alpha\beta}\theta_0^{\gamma\delta}
(\partial_\alpha\partial_\gamma f)\partial_\beta\partial_\delta\) exactly
for \(\deg f\le3\) (appH L2474--2477); and
\([x^\mu,G]_\star=\mathrm i(\theta_0\partial G)^\mu\) (appH L2463). The
degree bounds are load-bearing: for \(\deg\sigma=3\) the third-order
term of \([\sigma,f]_\star\) is nonzero (control C4b, output
\(\mathrm i f_{xyy}\theta^3/4\) for \(\sigma=x^2y\)).

### 1. Class and inputs

The Darboux class of item 196(ii) (accepted): coordinate matrices
\(X^\mu=\) Darboux tuple within Hilbert--Schmidt distance; \(Y\) the
selected Darboux tuple (\([Y^\mu,Y^\nu]=\mathrm i\theta_0^{\mu\nu}\)
constant nondegenerate, irreducible regular Weyl representation); the
selection \(S_h[Y]=h_{\mu\nu}\mathrm{Tr}((Y-X)(Y-X))\) with \(h\)
positive definite is an INPUT (appH L2295). First order in the
background parameter \(\epsilon\): \(Y_h=e^{\mathrm i\epsilon
G_h}xe^{-\mathrm i\epsilon G_h}\), \(\Delta_KG_h=\partial_\alpha(K^{\alpha\beta}A_\beta)\),
and the symbols of \(X^\mu\) in the Weyl calculus of \(Y\) are
\(\sigma^\mu=y^\mu+\epsilon(\theta_0b)^\mu+O(\epsilon^2)\) with
\(b=A-\partial G_h\) (appH L2650 record), \(F=dA\). The dressed Jordan
operators \(J'_\mu=\sigma^\mu(J^Y)\) commute exactly (functions of the
commuting tuple \(J^Y\), multiplication operators in \(Y\)'s chart), and
\(J^X_\mu-J'_\mu=(\mathcal J-\mathcal M)_{\sigma^\mu}\) is the Moyal
remainder: exactly \(-\tfrac18\theta_0\theta_0(\partial\partial\sigma^\mu)
\partial\partial\) for degree \(\le3\), the first term of its Moyal
series in general — second order in derivatives (appH L2284--2288,
L2474--2477).

### 2. Ingredient 1 — the slice

The slice coordinate of the dressed tuple is \(J'_2=\sigma^2(J^Y)=
M_{\sigma^2}\) (multiplication by \(\sigma^2\)). With
\(\sigma^2=y^2+\epsilon(\theta_0b)_2\) and
\(\partial\sigma^2/\partial y^2=1+O(\epsilon)\neq0\), the implicit
function theorem gives the zero set \(\Sigma_X=\{J'_2=0\}\) as a graph
over \(\Pi=\{y^2=0\}\):

\[
  y^2=-\epsilon(\theta_0b)_2\big|_\Pi+O(\epsilon^2).
\]

In the 2D model with \(\theta_0^{12}=1\), \((\theta_0b)_2=-b_1\), so the
graph is \(y^2=\epsilon b_1(y^1,0)+O(\epsilon^2)\) (check D1: residual
ratios 7.65/7.91 for \(\epsilon=0.2/0.1/0.05\), i.e. at least \(O(\epsilon^2)\);
for the profiles used the \(\epsilon^2\) coefficient vanishes at
\(y^2=0\) and the observed scaling is \(\epsilon^3\); the wrong
prediction \(2\epsilon b_1\) does not converge at that rate — control).
The gauge orbit shifts \(b\mapsto b-\partial(G'-G)\), moving the graph by
a gradient term at the same order with \(F=dA\) invariant (appH L2925
records \(\gamma=-(\theta_0\partial G)^2\) for the orbit slices). Check
D1 reruns the graph computation for a gauge-shifted profile
\(b=A-\partial G\) with the same \(O(\epsilon^2)\) residual.

**Slice preservation is automatic.** At the constant block the slice
facts are: \(\mathrm{ad}_1=\mathrm i\theta_1\partial_2\) generates the
translations of \(x^2=0\); \(J_1,J_3,J_4\) commute with it; and among
\(J_1+c\,\mathrm{ad}_1\) only \(c=0\) has half-line spectral projections
mapping fields at \(x^2=0\) to such fields (appH L4333--4344). In the
dressed calculus the cut \(1_{\sigma^{-1}(R)}(J^Y)\), the slice
coordinate \(\sigma^2(J^Y)\) and the slice tuple
\((\sigma^1,\sigma^3,\sigma^4)(J^Y)\) are all functions of the one
commuting tuple \(J^Y\) — multiplication operators in \(Y\)'s chart —
so they preserve each other's spectral and fibre structure
automatically, and the fibre of the cut over the slice is the restriction
of one multiplication operator to the graph. The lifted algebra is
generated by fields and momenta on \(\Sigma_X\) smeared in the range of
the dressed cut, exactly mirroring the constant-block definition
("fields and momenta at \(x^2=0\) in the range of
\(1_D(J_1,J_3,J_4)\)", appH L4340--4341) with the graph in place of
\(\Pi\) and the relabelled cut in place of \(1_D\).

### 3. Ingredient 2 — the cut and its relabelling

The dressed cut is \(1_{\sigma^{-1}(R)}(J^Y)\) (item 196(iii), accepted:
the joint projections of the commuting dressed tuple). The relabelled
region is \(R_\epsilon=\{y:\,y+\epsilon\,\theta_0b(y)\in R\}\).

**Boundary layer (exact).** If \(d(y)=\mathrm{dist}(y,\partial R)\) then
\(|y+\epsilon\zeta(y)|\) and \(|y|\) are on the same side of \(\partial R\)
whenever \(d(y)>\epsilon\lVert\zeta\rVert_\infty\) (triangle inequality),
so the indicator difference is supported in the layer
\(\{d\le\epsilon\lVert\zeta\rVert\}\), \(\zeta=\theta_0b\). Check D2a:
the measured maximal layer distance equals \(\epsilon\lvert\zeta\rvert\)
exactly (0.050000 for \(\epsilon=0.05\), \(\lvert\zeta\rvert=1\)), and
scales linearly at \(\epsilon/2\).

**Transport formula.** For smooth \(\phi,\psi\) and smooth profiles,

\[
  \frac{\mathrm d}{\mathrm d\epsilon}
  \bigl\langle\phi,1_{R_\epsilon}\psi\bigr\rangle\Big|_{\epsilon=0}
  =-\int_{\partial R}(\zeta\cdot n)\,\bar\phi\psi\,d\sigma,
  \qquad \zeta=\theta_0b,
\]

with \(n\) the outward normal. Derivation: pointwise,
\(\frac{\mathrm d}{\mathrm d\epsilon}1_R(y+\epsilon\zeta(y))=
\nabla1_R(y+\epsilon\zeta(y))\cdot\zeta(y)=
-\delta_{\partial R}(y+\epsilon\zeta(y))\,(\zeta(y)\cdot
n(y+\epsilon\zeta(y)))\); at \(\epsilon=0\) the shell evaluates the
integrands on \(\partial R\), giving the boundary integral exactly (the
profile variation \(\partial\zeta\) enters the region only at \(O(\epsilon^2)\),
hence the second derivative). This is the general-profile counterpart of
the corpus's mode-specific leading boundary term (appH L2730--2732,
\(R_\epsilon=\{y:\,y+\epsilon\zeta\cos(q\cdot y)\in R\}\)). Check D2b
verifies the formula numerically for a constant profile using the
fixed-domain form \(F(\epsilon)=\int_R w(u-\epsilon\zeta)\,du\) (the same
substitution the corpus pullback uses), which removes the
moving-indicator jump noise: the finite differences agree with the
periodic-trapezoid boundary integral to \(8.8\times10^{-7}\) against a
formula value \(0.284743\), at two resolutions. The variable-profile
case is the same first-order boundary displacement (derivation above);
the numerics cover the constant case.

**Relation to \(P_\omega\).** The dressed cut agrees with the Weyl
functional calculus projection only to leading order in derivatives
(appH L2680 record), the difference being supported near the boundary
layer — consistent with the layer statement above.

### 4. Ingredient 3 — the canonical momenta

The Weyl identification of \(Y\) is an isometry up to the constant
\((2\pi)^{-2}\lvert\mathrm{Pf}\,\theta_0\rvert^{-1}\) (the
constant-block trace record of ch06 L130 with \(\theta_0\) in place of
\(\Theta\)), so the constant-block symplectic form
\(\sigma((f_1,g_1),(f_2,g_2))=\langle f_1,g_2\rangle-\langle
g_1,f_2\rangle\) (appH L2905) transports. The lifted data are the
graph restrictions: fields evaluated on \(\Sigma_X\); momenta the
constant-block momenta pulled back to the graph. For the graph height
\(h=\epsilon\eta(y^1)\) and bulk extensions \(u,v\),

\[
  \langle u,v\rangle_\Sigma
  =\langle u,v\rangle_\Pi
  +\epsilon\int\eta\,\partial_2(uv)\big|_\Pi\,dy^1+O(\epsilon^2),
\]

the \(O(\epsilon)\) term being the explicit tilt of the
normal-derivative data (check E2a: residual ratios 4.02 for
\(\epsilon=0.2/0.1/0.05\), i.e. \(O(\epsilon^2)\) residual; control:
omitting the induced density scales as \(\epsilon^1\), 0.086 vs 0.043).
The lifted symplectic form \(\omega_\Sigma\) carries the induced density
\(w=\sqrt{1+|\nabla h|^2}=1+O(\epsilon^2)\) and is exactly
unitarily equivalent to the constant-block form by the density
rescaling \((u,p)\mapsto(\sqrt w\,u,\sqrt w\,p)\) (check E2c: identity
to machine precision) — so the lifted CCR algebra is the constant-block
CCR algebra transported by graph restriction plus density rescaling,
with the structure constants equal up to the explicit tilt and density
terms. The one-particle space of the lifted algebra is the graph
restriction of the constant-block one-particle space with the induced
density. The item-227 covariance identity
\(O^{\mathrm T}C_0O=\mathrm{diag}(M^{-1/2},M^{1/2})\),
\(M=O^{\mathrm T}\Delta O\), for orthogonal \(O=e^{\epsilon\Xi}\) is
re-run as a control (check E1c: relative residual \(1.8\times10^{-14}\);
controls: non-orthogonal \(O\) fires at \(5.1\times10^{-3}\), wrong
block \(\mathrm{diag}(M^{-1},M)\) fires at \(6.6\)).

**Scope of "momenta"**: these are the kinematic (CCR) momenta of the
Presentation-A construction — the corpus's test-function/symplectic-form
language. The tilt term involves the \(y^2\)-extension data of the test
functions, equivalently the normal-derivative data of the bulk fields at
\(\Pi\); it is not absorbable by a redefinition intrinsic to the slice
data alone, and the proposal does not claim such absorbability. The
dynamical momenta of the interacting theory are the Gaussian-kernel data
of ingredient 4.

### 5. Ingredient 4 — the state

The lifted state is the restriction to the lifted algebra of the
Gaussian kernel about \(X\), \(Q_X\) (corpus object at Gaussian order:
the kernel of the Gaussian action about \(X\), with the gauge term
\(Q_{X,g}=(D_X+g)^{-1}\), \(\mathrm{Ad}_U\)-covariant, appH
L2575--2626). A restriction of a quasi-free state is quasi-free with the
restricted covariance, so the lifted state is well defined: covariance =
\(Q_X\) restricted to the slice data in the range of the dressed cut. At
first order \(Q_X=Q_x+\epsilon\,\delta Q_X\), and the change of the
restricted covariance splits exactly as at the constant block (appH
L2909--2913): the state change at fixed cut (restriction of
\(\delta Q_X\)) plus the cut change at fixed state (the relabelling
\(R\mapsto R_\epsilon\), whose derivative is the transport formula of
ingredient 2, verified in D2b).

**Not claimed**: the identification of this restricted Gaussian state
with the state prepared by the background dynamics. The half-space
preparation record ("the state prepared by the half-space is the vacuum
of the free fields of \(G\) on \(\Pi\)", appH L4343--4344) is a
constant-block record; the corresponding background statement is not in
the corpus and is left open. The state \(\omega_\epsilon\) of the mode
machinery (item 227 denials, appH L2930) is a different object and is
not constructed (the `omega_eps` cluster).

### 6. Ingredient 5 — the centre

The linearised gauge generator \(\delta a^\mu=\mathrm i[X^\mu,\lambda]\)
acts in the dressed calculus as
\(\mathrm{ad}^X_\mu\hat\lambda=\sigma^\mu\star\hat\lambda-\hat\lambda\star\sigma^\mu
=\mathrm i\theta_0^{\alpha\beta}\partial_\alpha\sigma^\mu\,\partial_\beta
\hat\lambda\) exactly for symbols of degree at most 2 (appH L2290
record; verified C4a with the degree-3 control C4b). To first order in
\(\epsilon\): the constant-block Gauss operator
\(\mathrm i\theta_0^{\mu\beta}\partial_\beta\) plus the background
correction \(\mathrm i\epsilon\theta_0^{\alpha\beta}\partial_\alpha
(\theta_0b)^\mu\partial_\beta\), plus the Moyal remainder of degree
\(\ge3\). The Gauss-law centre construction (appH L2995--3011) then
transports: the generator \(G_\epsilon(\lambda)=E(D_\epsilon\lambda)\)
with the dressed derivative; the invariant subalgebra and its centre
(momenta smeared in the closure of the projection of the range of the
derivative) become, at the relabelled cut, the normal electric flux
through \(\partial R_\epsilon\) with the dressed derivative — carried
along, not fixed, exactly as the constant-block record states ("It moves
each element \(E(1_R\partial\psi)\) of the centre to
\(E(O_\epsilon1_R\partial\psi)\): the centre is carried along, not
fixed", appH L3011).

**Fenced (sibling edge)**: the electric centre of the connection sector
and a gauge-invariant subalgebra on the noncommuting background itself
(the sibling edge `A.nonconstant-background-joint-J-calculus-centre-gauge-invariance`,
attempted-open; review-282-r1 avenue 2) are NOT constructed here. The
lift gives the centre only through the commuting dressed calculus, where
the constant-block centre argument transports with the relabelled
boundary. The item-196 cut half is not re-attempted.

### 7. Structural observation — the \(b_2\neq0\) obstruction dissolves

The mode paragraph records: \(T_\kappa\) maps distributions supported on
\(x^2=t\) to distributions supported on \(x^2=t\pm b_2\); hence for no
family of hypersurfaces does a cut with first-order derivative
\(T_\kappa\neq0\) map the supported distributions to such distributions
at first order (appH L2916--2917), and "the fibres of \(J^X_2\) give no
such slice either" (L2918). That obstruction is a cross-tuple statement:
the cut \(P_\omega\) is built from the background tuple \(X\), the slice
from the constant-block \(J_2\). Within the dressed tuple the cut
\(1_{\sigma^{-1}(R)}(J^Y)\) and the slice coordinate \(\sigma^2(J^Y)\)
are functions of the same commuting tuple: they commute exactly, for
every background profile \(b\) — there is no \(b_2=0\) condition, no
support-shift operator, and no hypersurface-family search. The corpus
record stays valid for the comparison it governs (\(P_\omega\) versus
the constant-block slice); the algebra construction simply does not make
that comparison.

**Costs** (stated in the payload): (i) the selection inputs \(h\),
\(S_h\) (not derived from the matrix theory, appH L2295--2296); (ii) the
Moyal remainder \(J^X_\mu-J'_\mu\), second order in derivatives (the
recorded exact degree-\(\le3\) form and the leading-term statement in
general); (iii) agreement with \(P_\omega\) only to leading order in
derivatives (appH L2680), the difference supported near the boundary
layer; (iv) the \(\mathcal R_b\) cover-lift prescription (appH L2926:
"it is not a flow, it has no transported slice, and its lift to the
cover needs a prescription that is not given here") is NOT supplied by
this lift: the algebra construction does not use the flow operator
\(\Xi_h\) and does not need the prescription, but any replica-data
statement on the dressed cut still faces the recorded cover-lift gap.

### 8. Comparison with the original target

Sub-problem 1 asks for the algebra "on nonconstant backgrounds, with its
slice, canonical momenta, state and centre". This package delivers, in
the Darboux class at first order: slice (derived), canonical momenta
(kinematic CCR lift with explicit tilt; dynamical momenta = Gaussian
kernel restriction), state (restriction of the Gaussian kernel; dynamical
identification open), centre (first-order dressed flux through the
relabelling boundary; electric centre/gauge invariance on the
noncommuting background fenced to the sibling edge). It does not deliver
the general non-Darboux background (the corpus records that the joint
calculus there "needs further data, such as a constant-\(\Theta\)
canonical pair of the kind classified for the rank-\(4\) stationary
point", appH L4394--4396, which is not in the corpus), the Lorentzian
form (the selection fails there; Darboux record), higher orders, or the
identification of sub-problem 2. The standing caveat applies verbatim.

### 9. Weighing package 324's five ranked relaxations

1. **Sub-problem 1 (this package)** — chosen. Package 324 review-r1:
   "Upstream of both branches for the general target: without it there
   is no inclusion to identify. Heaviest construction, but the true
   gating step under the derivation-first directive." This package
   supplies the algebra a relaxed identification would consume; it does
   not relax sub-problem 2's inner-flow obstruction, whose hypothesis
   class is unchanged.
2. **Relaxing item 217's named hypotheses** — sub-problem 2 territory;
   not attacked (dispatch guard).
3. **H5 non-inner generators** — STRUCTURAL, author-gated (fundamentality
   agent); untouched.
4. **U_ent-branch-specific inputs** — the lift supplies the region
   algebra on which a bipartite structure could be built; noted, not
   overclaimed.
5. **Discharging ass:emergent-op or a dictionary-free route** — untouched
   by the lift (the cut region is a region of the joint spectrum of
   \(J^Y\); its identification with a diamond is explicitly not claimed).

### 10. Weighing the SME scout routes

`reports/sme-scout-20261229-1113.md`: no route directly serves this
edge. R1 (\(C_2\) spectral bound) serves the downstream
`omega_eps`/growth cluster; R2 (four-leg reflected form at \(g^4\))
serves different route-(b) edges; R3 (IKKT context) is author-held
context; R4 (implementability lineage) is a conditional sharpening
needing author sign-off. None changes the plan for this edge. The scout
leads were treated as triage only; no literature result was imported
(no new citations are needed: the construction is corpus-internal, and
the one convention derivation — the star product from the Weyl-map phase
— is pinned against the corpus's own recorded identities, not against
the literature).

## Claim classification

| # | Claim | Class |
|---|-------|-------|
| 1 | Jordan commutator identities \([J_\mu,J_\nu]=\tfrac14\mathrm{ad}_{C^{\mu\nu}}\), \([J_\mu,\mathrm{ad}_\nu]=\tfrac12(L_C+R_C)\), \([\mathrm{ad}_\mu,\mathrm{ad}_\nu]=\mathrm{ad}_C\) | established (exact; appH L4316--4321; check B, residuals \(\sim10^{-16}\), 3 controls fire) |
| 2 | Star-product convention from the Weyl-map phase; parity of the Jordan combination; \((\mathcal J-\mathcal M)_f=-\tfrac18\theta_0\theta_0(\partial\partial f)\partial\partial\) for \(\deg f\le3\); \([\sigma,f]_\star=\mathrm i\theta_0\partial\sigma\partial f\) for \(\deg\sigma\le2\); degree bounds load-bearing | established (derived here from the corpus Weyl map; consistent with appH L2290, L2463, L2474--2477; check C) |
| 3 | Darboux dressing data: \(Y\), \(\sigma^\mu=y^\mu+\epsilon(\theta_0b)^\mu\), commuting \(J'_\mu\), cut \(1_{\sigma^{-1}(R)}(J^Y)\), first-order minimiser | established within class (accepted item 196; consumed, not re-derived) |
| 4 | Slice = graph of first-order height \(-\epsilon(\theta_0b)_2\); implicit function theorem; gauge orbit shifts the graph by a gradient term, \(F\) invariant | established (derived here; check D1, \(O(\epsilon^2)\) residual, control fires) |
| 5 | Slice-preservation and "only \(c=0\)" conditions automatic in the dressed calculus (single commuting tuple) | established (derived; single-tuple functional calculus) |
| 6 | Cut boundary layer supported in \(\{d\le\epsilon\lVert\theta_0b\rVert\}\) | established (exact triangle inequality; check D2a, equality attained) |
| 7 | Transport formula for \(\frac{\mathrm d}{\mathrm d\epsilon}\langle\phi,1_{R_\epsilon}\psi\rangle|_0\) | established for smooth profiles at \(\epsilon=0\) (shell derivation; numerics verify the constant-profile case to \(8.8\times10^{-7}\), check D2b; variable-profile case is the same first-order boundary displacement — derivation, not separately run numerically) |
| 8 | Momentum lift: tilt identity \(\langle u,v\rangle_\Sigma=\langle u,v\rangle_\Pi+\epsilon\int\eta\,\partial_2(uv)+O(\epsilon^2)\); CCR equal up to tilt and induced density; density-rescaling equivalence exact | established (derived here; checks E2a ratio 4.02, E2c exact, control E2b fires; E1c item-227 control \(1.8\times10^{-14}\)) |
| 9 | Lifted state = restriction of the Gaussian kernel \(Q_X\); first-order state/cut split | conditional (Gaussian order; \(Q_X\) is a corpus object at Gaussian order about \(X\); the split is derived; identification with the dynamically prepared state is UNRESOLVED) |
| 10 | Centre = normal electric flux through the relabelled boundary with the dressed derivative, first order | established to first order (derived; degree-\(\le2\) exactness check C4a); electric centre / gauge-invariant subalgebra on the noncommuting background: UNRESOLVED (sibling edge) |
| 11 | \(b_2\neq0\) support obstruction dissolves within the dressed tuple (cross-tuple artifact); corpus record stays valid for its comparison | established (structural; appH L2916--2917 not contradicted) |
| 12 | Agreement with \(P_\omega\) to leading order in derivatives; difference near the boundary layer | corpus record (appH L2680) + derived layer statement |
| 13 | \(\mathcal R_b\)/Moyal-remainder cover lift for replica data on the dressed cut | unresolved (record appH L2926 stands; not needed for the algebra construction, not supplied) |
| 14 | The package closes nothing in Problem A; sub-problem 1 remains open in general | established (scope) |

## Proposed changes

One insertion; no deletions, no replacements of existing text.

**File**: `chapters/appH-microscopic-proofs.tex` (the only mandatory
edit).

**Anchor** (unique two-line combination; the one-line stem
`\paragraph{Missing step.}` occurs 9 times in live bytes, the two-line
combination exactly once — verified by the generator, with a positive
control showing the non-unique stem splice raises):

```
\paragraph{Missing step.}
Either route of the Problem~A item of Section~\ref{sec:ch17-done}:
```

**Insertion**: the payload below, immediately before the anchor
(canonical splice `payload + anchor`; the anchor and the whole Missing
step paragraph are kept verbatim). The payload occupies POST lines
3557--3633; the anchor moves from PRE line 3557 to POST line 3634.

```latex
\paragraph{The constant-block restriction lift in the Darboux class.}
For coordinate matrices within Hilbert--Schmidt distance of a Darboux
tuple, with the positive-definite form \(h\) and its selection taken as
inputs, the Presentation-A algebra of Definition~\ref{def:rhoD} is
constructed on nonconstant backgrounds at first order in the background
gradient. Write \(J^Y_\mu\) for the commuting Jordan operators of the
selected tuple \(Y\), \(\sigma^\mu\) for the symbols of \(X^\mu\) in its
Weyl calculus and \(b=A-\partial G\) for the first-order profile of the
background, so that \(J'_\mu=\sigma^\mu(J^Y)\) and the difference
\(J^X_\mu-J'_\mu\) is the Moyal remainder of second order in
derivatives.
(i) \emph{Slice.} The slice is the zero set of the dressed slice
coordinate \(J'_2=\sigma^2(J^Y)\), a graph over \(\Pi\) of first-order
height \(-\epsilon(\theta_0 b)_2\), well defined by the implicit function
theorem since \(\partial\sigma^2/\partial y^2=1\) at \(\epsilon=0\); the
gauge orbit moves the graph by a gradient term at the same order, with
\(F=dA\) invariant. Because the cut, the slice coordinate and the slice
tuple are functions of the one commuting tuple \(J^Y\), the
constant-block facts that \(J_1\), \(J_3\), \(J_4\) commute with
\(\mathrm{ad}_1\) and that only \(c=0\) among \(J_1+c\,\mathrm{ad}_1\)
has half-line spectral projections mapping fields at \(x^2=0\) to such
fields hold automatically, and the fibre of the cut over the slice is
well defined.
(ii) \emph{Cut.} The cut is \(1_{\sigma^{-1}(R)}(J^Y)\), the
constant-block cut with the region relabelled by the symbol. Its
difference from \(1_R(J^Y)\) is supported within distance
\(\epsilon\lvert\theta_0 b\rvert\) of \(\partial R\), and the derivative
of its form at \(\epsilon=0\) is the boundary transport
\[
  \frac{\mathrm d}{\mathrm d\epsilon}
  \big\langle\phi,1_{R_\epsilon}\psi\big\rangle\Big|_{\epsilon=0}
  =-\int_{\partial R}(\theta_0 b\cdot n)\,\bar\phi\psi\,d\sigma ,
  \qquad R_\epsilon=\{y:\,y+\epsilon\,\theta_0 b(y)\in R\},
\]
with \(n\) the outward normal.
(iii) \emph{Momenta.} The Weyl identification of \(Y\) is an isometry up
to the constant \((2\pi)^{-2}\lvert\mathrm{Pf}\,\theta_0\rvert^{-1}\),
so the constant-block symplectic form transports. The lifted canonical
momenta are the constant-block momenta pulled back to the graph with the
explicit first-order tilt of the normal-derivative data, the lifted
canonical commutators equal the constant-block ones on the
graph-evaluated data up to that tilt and the induced density, and the
one-particle space of the lifted algebra is the graph restriction of the
constant-block one-particle space with the induced density.
(iv) \emph{State.} The lifted state is the restriction of the Gaussian
kernel about \(X\) to the lifted algebra, quasi-free with the restricted
covariance; its first-order change splits into the change of the state
at fixed cut and the change of the cut at fixed state, as at the constant
block. The identification of this state with the state prepared by the
background dynamics is not constructed here.
(v) \emph{Centre.} The linearised gauge generator acts as the constant
block Gauss operator plus the background-gradient correction, exactly
for symbols of degree at most \(2\); the centre is the normal electric
flux through the relabelled boundary with the dressed derivative, and
is carried along as at the constant block. The electric centre of the
connection sector and a gauge-invariant subalgebra on the noncommuting
background itself are not constructed here.
The support obstruction for \(b_2\neq0\) recorded in the paragraph on
the slice, the momenta and the state on the range of \(P_\omega\) is an
artifact of comparing the cut of \(X\) with the slice of the constant
block: within the dressed tuple the cut and the slice are functions of
one commuting tuple and commute exactly, for every background profile.
The costs are the selection inputs, the Moyal remainder of second order
in derivatives, and the agreement with the Weyl functional calculus only
to leading order in derivatives. The slice graph, the relabelling layer
and its transport, the tilt identity and the lifted commutators are
checked by grid computation, and the Moyal, Jordan and covariance
identities by exact symbolic, finite-matrix and lattice computation.
They do not construct the state prepared by the background dynamics,
the electric centre or a gauge-invariant subalgebra on the noncommuting
background itself, general non-Darboux backgrounds, the Lorentzian
form, orders beyond the first, the \(\mathcal R_b\) cover lift, or the
identification sub-problem of the missing step recorded below, and they
do not derive Assumption~\ref{ass:dictionary}, and close nothing in
Problem~A. Problem~A remains OPEN; its completion remains PROGRAMME
CONDITIONAL.
```

**Labels used** (all verified present): `def:rhoD` (ch06 L176),
`ass:dictionary` (used throughout appH). No new labels. No `\cite`.

**Splice accounting** (generator output `output_payload_r1.txt`):
PRE sha1 f4f130e1afbcb35ac0be1d6b03c934ebee9630f4, 1811292 B;
INS sha1 968af6d8c7a72f1b55f7a603459150b38418c454, 4905 B, CRLF=77;
POST sha1 592801a1998955f14b94de0fdb73d8af1b870615, 1816197 B =
PRE + INS exactly. Kit guards: CLEAN; all 22 positive controls FIRED;
generator guards G1 (anchor uniqueness; control: the 9-fold stem splice
raises) and G2 (escape survival; control: CR-eating corruption
detected) fired.

**Compile certificate**: see `output_cert_r1.txt` (out-of-repo
pdflatex; Overfull \hbox > 2pt scan; probe). Result recorded under
"Verification scripts".

**Stale passages elsewhere** (recorded; NOT edited in this package):

- `chapters/ch06-entanglement-equilibrium.tex` L165--170: "Section~\ref{sec:status-A}
  records, under a selection taken as an input and for coordinate
  matrices within Hilbert--Schmidt distance of a Darboux tuple ..., a
  different, selection-based first-order construction of a commuting
  dressing of the \(J_\mu\) and of its joint spectral projections, not
  of the algebra." After integration, "not of the algebra" is
  scope-stale for the Darboux class. Optional secondary edit (one
  replacement, anchor unique in live bytes — the appH L9883 occurrence
  lacks "spectral"): replace
  `of its joint spectral projections, not of the algebra.` with
  `of its joint spectral projections; the algebra generated on the
  relabelled cut at first order is constructed in
  Section~\ref{sec:status-A}.`
- `chapters/ch06-entanglement-equilibrium.tex` L162--164: "The slice,
  the momenta and the state on such backgrounds, and with them the
  algebra, are not constructed; constructing them is part of
  Problem~A." — remains accurate as scoped ("such backgrounds" = the
  general nonconstant backgrounds of the \(P_\omega\) paragraph); no
  edit proposed.

**Serialization warning**: the ch06 passage is shared with the sibling
edge `A.nonconstant-background-joint-J-calculus-centre-gauge-invariance`
(attempted-open, serial). The optional ch06 edit must be applied only
after the sibling chain is resolved, or with the sibling chain's
consent, and the integrator must re-verify the anchor against the
current tree. The mandatory appH insertion does not overlap the sibling
edge's passages (it is in the Problem A section, before the Missing step
paragraph). Accepting the optional ch06 edit would make the package a
scope-statement change and trigger the gatekeeper full scan (protocol
3(c)) at integration.

## Verification scripts

All under `proposals/325-a-nonconstant-background-algebra-lift/`:

- `verify_325_r1.py` — 50 checks in Parts A--E (passages/pins;
  finite-matrix Jordan identities; symbolic Moyal identities; first-order
  geometry grids; item-227 control + graph-lift transport), every
  numeric check with a positive control that must fire.
- `output_verify_325_r1.txt` — captured output (50 checks, 0 failures).
- `make_payload_325_r1.py`, `payload_src_r1.tex`, `output_payload_r1.txt`,
  `appH-spliced.tex` — generator, payload source, guard/splice report,
  spliced file for the certificate.
- `output_cert_r1.txt` — out-of-repo compile certificate.

**Reproduction pack** (run from the repository root):

```
python -I -B proposals/325-a-nonconstant-background-algebra-lift/verify_325_r1.py
python -I -B proposals/325-a-nonconstant-background-algebra-lift/make_payload_325_r1.py
python scripts/payload_kit.py cert C:/Users/redgi/AppData/Local/Temp/namcg325cert chapters/appH-microscopic-proofs.tex=proposals/325-a-nonconstant-background-algebra-lift/appH-spliced.tex --probe "constant-block restriction lift in the Darboux class"
```

Expected invariant outputs:

- `verify_325_r1.py`: exit 0; final line `--- summary: 50 checks, 0
  failures ---`; PIN lines sha256 appH
  `21f9e9562a6068368bf5aae228d3f5394356c1634b52a67d861bd0d1a3e70083`
  size 1811292, ch06 `76319b1dae54...` size 26809, ch17
  `d21372c7cf79...` size 40850; all 23 passage checks `found 1` (frontier
  `found 18`); Part B residuals < 1e-11 (observed ~2e-16..8e-16) and the
  three controls firing at 3.3e-1, 7.1e-1, 3.2e-3; Part C1--C4a simplify
  to 0, C4b third-order coefficient `I*Derivative(f(x, y), x, (y, 2))/4`
  (nonzero); D1 residual ratios > 3 (observed 7.65/7.91, 6.67/7.58) and
  control 1.131; D2a max dist 0.050000 = eps|zeta|; D2b residual
  8.8e-7 against formula 0.284743; E1c relative residual 1.8e-14 with
  controls firing; E2a ratio 4.02; E2b 0.086 -> 0.043; E2c diff 0.
- `make_payload_325_r1.py`: exit 0; `payload guards: CLEAN`; all
  `CTRL-* FIRED` (22); `G2 ... diff: {}` and `G2/CTRL ... YES`; `G1 ...
  two-line anchor occurs 1 times` and the control splice raising
  `anchor occurs 9 times`; `POST sha1
  592801a1998955f14b94de0fdb73d8af1b870615  1816197 B`.
- certificate: exit 0; `CERT PASS`; `Overfull hbox: total 1, > 2.0pt 0,
  max 0.245pt`; probe count 1; `git diff --check rc=0` with the
  trailing-space control FIRED; `scratch trees removed: True`.

**Certificate result** (`output_cert_r1.txt`, captured):
`sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]`;
`undefined citations: 0, undefined references: 0, multiply defined: 0`;
`Overfull hbox: total 1, > 2.0pt 0, max 0.245pt` (right-margin
discipline satisfied: no box above the 2pt threshold); `Output written:
714 pages`; probe `constant-block restriction lift in the Darboux
class`: 1 (the paragraph types); `git diff --check rc=0` with the
trailing-space control FIRED; `scratch trees removed: True`; `CERT
PASS`, exit 0. The spliced file certified is the POST bytes above
(sha1 592801a1998955f14b94de0fdb73d8af1b870615, 1816197 B).

## Decisions Taken

1. **Target interpretation.** This edge = lifting the constant-block
   slice/momenta/state/centre construction to nonconstant backgrounds
   through the accepted Darboux dressing. Distinct from package 298/item
   212 (constant block + one Fourier mode, \(b_2=0\)) and from the
   sibling edge (joint \(J\)-calculus, electric centre, gauge invariance
   on the noncommuting \(J_\mu\) themselves). The item-196 cut half was
   not re-attempted (dispatch conflation guard).
2. **Within-class scope.** Darboux/Hilbert--Schmidt class, first order in
   the background gradient, Euclidean section. Rejected alternative:
   attacking the general noncentral background directly — the corpus
   records that its joint calculus "needs further data" (appH
   L4394--4396) and no such data exists in the corpus; the Darboux class
   is the only nonconstant class with accepted structure, and a bounded
   positive construction there is derivation-first against a general
   negative attack with no inputs.
3. **Sibling fencing.** The electric centre and gauge-invariant
   subalgebra on the noncommuting background are recorded as fenced to
   the sibling edge, in the payload and here. Rejected alternative:
   constructing them through the dressed calculus as well — it would
   collide with the serial sibling chain.
4. **State ingredient as the Gaussian-kernel restriction**, with the
   dynamical identification left open. Rejected alternative: claiming
   the Bisognano--Wichmann-prepared state — the preparation record is a
   constant-block record (appH L4343--4344); claiming it for the lifted
   slice would be an unsupported import.
5. **Payload in appH only.** The ch06 staleness is recorded with an
   exact optional replacement but not applied in this package, because
   the ch06 passage is shared with the sibling edge (serialization) and
   because applying it would turn the package into a scope-statement
   change requiring the full-scan protocol at integration. Rejected
   alternative: bundling the ch06 edit into the mandatory payload.
6. **Weighing of package 324's five relaxations**: recorded under
   "Research and reasoning" 9. This package is relaxation (1), the
   upstream gate; relaxations (2)--(5) are untouched or supplied-as-input
   only.
7. **Weighing of the scout routes**: none serves this edge directly
   (section 10); no plan change.
8. **Convention.** The star product is derived from the corpus Weyl-map
   phase \(e^{-\frac{\mathrm i}{2}k\Theta l}\) (BCH-exact on the
   Darboux tuple) and pinned against the corpus's own recorded
   identities, not imported from the literature. The load-bearing sign
   \(c_2=-\tfrac18\) in \(f\star g=fg+\tfrac{\mathrm i}{2}\theta\partial f
   \partial g-\tfrac18\theta\theta(\partial\partial f)(\partial\partial
   g)+\cdots\) is exactly what makes \((\mathcal J-\mathcal
   M)_f=-\tfrac18\theta_0\theta_0(\partial\partial f)\partial\partial\)
   (appH L2476) come out with the corpus sign; check C2b/C3 confirm.
9. **CCR statement precision.** "Equal up to the explicit tilt and the
   induced density" rather than naive equality: the tilt term involves
   the bulk-extension normal-derivative data and is not absorbable by an
   intrinsic slice redefinition; claiming absorbability would
   overclaim. Check E2a/E2c verify the stated form.
10. **Transport formula stated exactly at \(\epsilon=0\)** for smooth
    profiles (shell derivation, section 3); the numerics verify the
    constant-profile case (D2b). The earlier draft's "leading order"
    qualifier was moved to the \(P_\omega\)-agreement cost sentence
    where it belongs (appH L2680 record).

## Milestone assessment

**No MILESTONE.md trigger fires; classification: routine.** Trigger 1
("derives an important remaining step for a Chapter-17-criterion
problem") was considered: the package derives the Darboux-class
instance of Problem A sub-problem 1, an important remaining step. But
the derivation is class-bounded (Darboux/Hilbert--Schmidt, first order,
selection an input), the original target (the algebra on nonconstant
backgrounds in general) is not derived, and the frontier edge's success
criterion (a version of the construction on nonconstant backgrounds) is
not met — the package supplies derivation-grade data for the named
missing step, not satisfaction of it. Triggers 2--5 do not apply (no new
no-go; no merged claim found wrong; no status/priority/completion change
proposed; no core change). Precedent framing (item 228): "supplies
derivation-grade data for the named missing step, NOT satisfaction of
the edge success criterion." The gatekeeper decides.

## Status-label recommendation

None; no label change is proposed anywhere.

Critical-path list re-derived from the current manuscript
(`ch17-agenda.tex` `sec:ch17-done`, L720--752): the completion items
are Problem A (L721--723), Problem B (L724--727), Problem C (L728--731),
Problem D1 (L732--737), Problem E (L738--739), Problem F (L740--742),
Problem G-derived (L743--746), Problem N (L747--751) — the critical-path
set is **A, B, C, D1, E, F, G-derived, N**; Problems H, I, J are
optional within their stated scopes (L705). This matches the current
ledger snapshot. Affected labels: none. Problem A remains "Status:
OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion:
PROGRAMME CONDITIONAL" (appH L15--17). No label edit is made in the
LaTeX.

## Author decision needed

None. (The optional ch06 edit under "Proposed changes" is a routine
wording/scope-record decision: it is recorded, not applied, and its
application is left to the integrator with the serialization note. It
changes no status, priority, completion label, Chapter 17 scope,
critical-path set or core assumption.)

## Remaining open step

To close sub-problem 1 in general (the original target of this edge):

1. **General non-Darboux backgrounds**: a constant-\(\Theta\) canonical
   pair of the kind classified for the rank-4 stationary point (appH
   L4394--4396 names this as the further data the joint calculus needs);
   no such data is in the corpus. This is the gating gap.
2. **Orders beyond the first** in the background gradient: higher-order
   slice graph, momentum tilt and state split; the Moyal series beyond
   the leading remainder.
3. **Dynamical state identification**: the restricted Gaussian state
   versus the state prepared by the background dynamics (the
   half-space/BW preparation record is constant-block).
4. **Cover lift of the \(\mathcal R_b\)/Moyal remainder** for replica
   data on the dressed cut (appH L2926 record; not needed for the
   algebra construction, needed for the replica/entropy line).
5. **Derivation of the selection** (\(h\), \(S_h\)) from the matrix
   theory (currently an input, appH L2295) and existence/uniqueness of
   the minimiser beyond first order (L2296).
6. **Lorentzian form** (gated on Problem E; the selection fails for the
   Lorentzian form — Darboux record).
7. **Sibling edge**: the electric centre of the connection sector and
   the gauge-invariant subalgebra on the noncommuting background
   (attempted-open; serial; never merged with this edge).
8. **Sub-problem 2**: the error-controlled identification with
   \(H_D\)/\(U_{\mathrm{ent}}\) (bounded by package 324; this package
   supplies the algebra an identification consumes — "without it there
   is no inclusion to identify" — but 324's inner-flow obstruction is
   unchanged).
9. **Diamond identification** of the cut region (Assumption
   `ass:emergent-op`; untouched).

## Special instructions for the gatekeeper

- **Conflation guard honoured.** The item-196 cut half was not
  re-attempted. The sibling edge's named avenues (gauge-invariant
  subalgebra, electric centre on the noncommuting background) are
  explicitly fenced in the payload and in this proposal. The two edges
  share passages and are serial; this package's mandatory edit does not
  overlap them, and the optional ch06 edit carries a serialization
  warning.
- **Standing caveat.** appH L3574--3576: neither sub-problem is part of
  the statement of `ass:dictionary`, and the two do not meet the Problem
  A item by themselves. The payload's closing sentences record this; no
  text here may be read as closing Problem A or sub-problem 1.
- **What must not be asserted**: (i) sub-problem 1 is solved (it is
  solved only in the Darboux class at first order); (ii) the \(b_2\neq0`
  corpus record (appH L2916--2917) is refuted (it stays valid for the
  cross-tuple comparison the lift does not make); (iii) the lifted state
  is the dynamically prepared state; (iv) the electric centre or
  gauge-invariant subalgebra on the noncommuting background is
  constructed; (v) any Problem A status/priority/completion change;
  (vi) that the general non-Darboux background is treated.
- **Re-check pointers**: the star-product convention derivation
  (section 0; the load-bearing sign \(c_2=-\tfrac18\) against appH
  L2476); the transport-formula exactness at \(\epsilon=0\) for variable
  profiles (shell computation; numerics cover constant profiles only);
  the tilt identity E2a (\(O(\epsilon^2)\) residual claim, observed
  ratio 4.02); the "slice preservation automatic" argument (single
  commuting tuple, multiplication operators); the fencing statements.
- **Certificate**: the probe string appears in the PDF text only if the
  paragraph types; a probe count of 0 indicates a splice or build
  failure, not a content failure. The Overfull scan must show 0 boxes
  above 2pt (right-margin discipline, directive 2026-11-26).
- If the optional ch06 edit is accepted: it is a scope-statement change,
  so the gatekeeper full scan (source-reading protocol 3(c)) applies at
  integration, and the edit must be applied only after the sibling chain
  is resolved.