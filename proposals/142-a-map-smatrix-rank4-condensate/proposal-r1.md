# Proposal 142-a-map-smatrix-rank4-condensate, round 1

## Result

Positive, bounded and derivation-grade for the gating sub-item of the Problem A chart-selection chain. The book's own
matrix action, `eq:Smatrix` with `C_{mu nu lambda}=0`, no matter term and the Lorentzian contraction, has an exact
noncentral Lie-type stationary point whose state-induced bivector is nondegenerate (rank 4) on a four-dimensional
open set Omega. The stationary point uses the algebra `A_{4,12}`, which the manuscript already records at appH L1790
as a solution with the time index on E2 or E3. Concretely:

1. **Realization.** `E0 = zeta.grad + 1`, `E1 = zeta2 d1 - zeta1 d2`, `E2 = i zeta1`, `E3 = i zeta2` on L^2(R^2)
   are anti-Hermitian on the Schwartz space and satisfy the A_{4,12} brackets. With `X_k = i ell E_k` and the time
   index on E2, the equation `[X^nu,[X_mu,X_nu]] = 0` holds exactly, and it still holds after any O(3,1) frame
   rotation. The equation reduces to `sum_k w_k ad_k^2 = (w0 - w1) P23`, so time on E0 or E1 fails. The commutator
   `[X_k,X_l] = i ell c_kl^m X_m` is not scalar.
2. **Cubic term.** Only the eps.u part of C enters, and it destroys this background unless u = 0.
3. **Bivector.** The state-induced bivector of the 108 paragraph is `Theta_kl = ell c_kl^m x_m`, with
   `Pf = ell^2 (x2^2 + x3^2)`. It has rank 4 on Omega and vanishes off Omega. It is Lie-Poisson, hence
   Schouten-closed. Gaussian states reach every point of Omega. The semiclassical regime is r >> ell.
4. **108 mechanism, first nondegenerate instance in this book's action.** At each point the chart 1-jets form one
   Sp(4) torsor of dimension 10. The linear automorphisms are Der(A_{4,12}), dimension 4, all inner.
5. **The chart is supplied by the matrices.** The X_k are exact Weyl quantizations of quadratic symbols of a
   constant-Theta (Heisenberg) pair (zeta,p), for which Moyal and Poisson brackets agree. The map (zeta,p) -> x has
   det J = -ell^4 |zeta|^2. It is a bijection from {zeta != 0} onto Omega with a rational inverse, and it pulls the
   constant bivector back to Theta. The pair (zeta,p) is a function of the X_k on zeta != 0. So the configuration
   lies in the 106 pullback class, and the chart is supplied by the stationary point rather than chosen.
6. **Order-Theta^2 datum on linear test functions.** `x_k * x_l = x_k x_l + (i/2) Theta_kl + S_kl` exactly, with
   `S = ell^2 diag(1/2, -1/2, 0, 0)`. This equals the 106 selected correction on this chart. Two independent
   Gaussian-state operator checks confirm S00 and S11. S is removed by `f -> f - (1/2) S_kl d_k d_l f`, so it is an
   ordering representative, not an invariant (this confirms adversary F6 for this datum).
7. **Fuzzy sphere in the book's action.** With `C_ijk = i kappa eps_ijk`, the matrices `X^i = (kappa g^2/2) J^i`
   and `X^0 = t 1` solve the full `eq:Smatrix` equation at every spin. The cubic term is real for Hermitian
   matrices only when the antisymmetric part of C is imaginary. The bivector has rank 2, so the 108 obstruction
   applies.
8. **Finite dimension.** A finite-dimensional Hermitian realization of A_{4,12} has X2 = X3 = 0, so its bivector
   vanishes. Rank 4 needs infinite dimension, consistent with adversary F4.

None of this derives `ass:dictionary`, the half-sided inclusion, or the Problem A Missing step. The background is
not of the commutative form of `ass:dictionary`, it needs C = 0 and the Lorentzian contraction, the matrix integral
is not shown to select it, the trace and domains are unregulated, and fluctuations are untreated. Problem A stays
OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Target choice

- **Gating re-derived from live text.** ch17 L668-673 (`sec:ch17-order`) says Problems A and E remove premises
  (`ass:dictionary`, `ass:lorentzian`) used by the ordered items, and that "A derivation of B or F that still
  invokes Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A is". Completion item 1 (ch17 L704) requires
  `ass:dictionary` to be derived. So A is upstream of B and F (derivation-first directive, CLAUDE.md 2026-11-20).
  Problem B is excluded (chain 141).
- **Edge.** In the live appH Problem A section, the three chart-selection paragraphs set up the question:
  - L140 (106): the selection needs "semiclassical-chart (embedding) data beyond the 1-jet" and does "not select
    the semiclassical chart from the matrix-model dynamics";
  - L142 (107): within the constant-Theta class nothing supplies the chart; "chart-resolving data must come from
    outside the class, namely from noncentral commutator (condensate) backgrounds";
  - L144 (108): gives the noncentral mechanism, but its instances "do not exhibit a noncentral condensate of the
    matrix model of this book", and the fuzzy sphere is rank 2.

  The open gate is therefore the frontier blocked item "NAMCG matrix-model realization of a noncentral condensate
  class", together with `A.map.rank4-4orbit-instance` and `A.map.ch03-locked-vacuum-lie-sector`. This package
  attacks the gate directly through the stationary points of `eq:Smatrix`, and its success criterion was positive:
  a noncentral rank-4 instance in the book's own action.
- **Not repeated.** `A.map.chart-condensate-select` is bounded (107). `A.map.theta2-pullback-select` is skipped
  pending an input class. This package supplies such a class: the 142 stationary point is at once a 106
  pullback-class member and a 108 noncentral member, which resolves adversary F5's collision for this instance. I
  did not compute a Theta^2 selection beyond the linear-test-function datum, which is gauge, as F6 warned.
- **Scout.** reports/sme-scout-20261128-1946.md carries no Problem A route. The 2026-11-27 scout's route 1 (Liao
  2609.40183, a solvable sector carries time) is consistent: A_{4,12} is solvable and its time index must be on a
  translation generator. I use it only as a pointer and claim nothing from it.

## Target and status

- **Problem A.** appH L16-21 verbatim: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
  Completion: PROGRAMME CONDITIONAL." ch17 L377-391 agrees: "OPEN; CRITICAL PATH for the matrix-derived label".
  - Original target (ch17 L383-391): derive `eq:dict-again`, specifying the Hilbert space, Weyl map, continuum limit
    and the error at each order in Theta.
  - Missing step (appH L146-153): an error-controlled identification with H_D or U_ent for the general matrix model.
  - Discrepancy, wording only: review-108-r3 quotes "PROGRAMME-CONDITIONAL" with a hyphen, while the live text has
    no hyphen. No label issue.
- **Dependencies.** `eq:Smatrix` (ch03 L143), `def:matrix-coords` (ch03 L100: "In the fully dynamical theory it may
  itself be an operator"), `ass:lorentzian` (ch04 L322) for the eta contraction, the 058/106/107/108 paragraphs
  (appH L90-144), and appH L1776/L1790 (sec:status-D: the reduction to `eta^{ac} ad_a ad_c = 0` and the A_{4,12}
  record).
- **Classification.** PROGRAMME-CONDITIONAL. The result is DERIVED within its stated class (exact identities); it
  derives no critical-path premise.

## Source reading

Digest + targeted reads. `make_digest.py --check` printed DIGEST CURRENT, with dirty-chapters: yes from the 139/140
integrations, so I read the working-tree files directly.

- Read in full:
  - appH L1-155 (the whole Problem A section);
  - ch17 L377-399, L647-680 and L695-715;
  - ch03 L96-372 (Presentations A and B, `ass:dictionary`);
  - ch04 L318-332;
  - appH L1776-1792 (the D-section commutant-label, reflected-form and "Bearing on" paragraphs).
- Read in part: frontier.yaml chain-4 A edges (L42-200); proposals/108 review-r3 (scope) and the s4 v3 script
  automorphism check; reports/adversary/adversary-P-20261128-1705.md F4-F6 headers and verdict, and -20261129-1258
  (G/B, not chosen); ledger L412-414 (the A_{4,12} attribution history); the latest scout (grep).
- label_index was run for eq:Smatrix, def:matrix-coords, ass:lorentzian, ass:dictionary and sec:status-D.
- No full scan, and none is required: no definition, assumption, scope or status passage is changed.

## Research and reasoning

**EOM.** Vary `S = -(1/4g^2) Tr F^{mu nu}F_{mu nu} + (1/6) Tr C_{mu nu lambda}[X^mu,X^nu]X^lambda`. The variation is
`delta S = Tr delta X^lambda ( -(1/g^2)[X^nu,[X_lambda,X_nu]] + (1/2) C_{mu nu lambda}[X^mu,X^nu] )`. Two facts are
used:

- `Tr([A,B]C)` is totally antisymmetric by cyclicity, so only `C_[mu nu lambda] = eps_{mu nu lambda rho} u^rho`
  enters.
- I checked the variation numerically against random Hermitian N=3 data with complex u (S3a, plus a flipped-sign
  control).

For a Lie-type ansatz `X = i ell E`, the quartic part is `-i ell^3 sum_k w_k [E_k,[E_k,E_m]]`. For A_{4,12}:

- `ad_0^2 = P23` and `ad_1^2 = -P23` (ad_1 is a rotation on span(E2,E3));
- `ad_2^2 = ad_3^2 = 0`.

So the quartic part is `(w0 - w1) P23`. It vanishes iff E0 and E1 carry the same sign, which means the time index is
on E2 or E3, or the contraction is Euclidean. This matches appH L1790 independently. The equation is
eta-covariant, so frame rotations preserve solutions; S2f checks this with a product of two exact rational boosts
and one rotation.

**Cubic term on the background.** `(i ell^2/2) C_{mu nu lambda} c^{mu nu sigma} X_sigma` must vanish separately,
because the quartic part is identically 0. Solving gives u = 0 only (S4).

**Representation.** The Mackey-type irrep of the complex affine group on L^2(C*) = L^2(R^2) a.e. is written
explicitly. The Schwartz space is invariant, and each generator is formally anti-Hermitian there:
`(zeta.grad)^dag = -zeta.grad - 2`, so `zeta.grad + 1` is anti-Hermitian (S1c, with a control that drops the +1).
Essential self-adjointness is not claimed.

**Bivector.** `Theta_kl = -i omega([X_k,X_l]) = ell c_kl^m x_m`. Its nonzero entries are `Theta_02 = x2`,
`Theta_03 = x3`, `Theta_12 = x3` and `Theta_13 = -x2` (times ell), so `Pf = x2^2 + x3^2` (times ell^2).

**One-point map.** For a Gaussian packet with real envelope, centre a and momentum k:

- `<i(zeta.grad + 1)> = -k.a`: the envelope part gives `i(-1) + i = 0`;
- `<i(zeta2 d1 - zeta1 d2)> = a1 k2 - a2 k1`;
- `<-zeta> = -a`.

These were computed exactly by sympy Gaussian integrals (S7b). For any target in Omega, k is solved from a linear
system with determinant `-(a1^2 + a2^2) != 0` (S7c, and S7d at four off-default targets).

**Chart.** The symbols are `x0 = -zeta.p` (the Weyl symbol of `-(zeta.p + p.zeta)/2 = i(zeta.grad + 1)`),
`x1 = zeta1 p2 - zeta2 p1`, `x2 = -zeta1` and `x3 = -zeta2`. Their Poisson brackets reproduce c (S6b), and
degree-2 Weyl symbols have exact `[W f, W g] = i W{f,g}` (the 058 paragraph statement). S6d checks
`J theta0 J^T = Theta(x(y))` exactly. With `Pf(theta0) = -1`, the Pfaffian identity reads
`Pf Theta = det J * Pf theta0 = |zeta|^2` (S6e).

The inverse map is `zeta = -(x2,x3)` and `p = ((x0 x2 + x1 x3), (x0 x3 - x1 x2)) / (x2^2 + x3^2)` (S6g). As
operators, with `A = i - X0 = zeta.p` (left-ordered) and `L = -X1`, the identities `|zeta|^2 p1 = zeta1 A + zeta2 L`
and `|zeta|^2 p2 = zeta2 A - zeta1 L` hold exactly on Schwartz functions (S6f, with a sign control). This places
the configuration in 106's pullback class with roles relabelled:

| 106 object | here |
|---|---|
| constant bivector | theta0 on (zeta,p) |
| leaf coordinates y | the one-point coordinates x |
| local diffeomorphism | (zeta,p)(x) |
| "inverse map", whose 2-jet N enters B2 | x(zeta,p) |

For linear F and G the 106 formula reduces to `-(1/8) theta0 theta0 N N F G`. This is S, computed in S12a as the
order-2 Moyal term of two quadratic symbols, where the series terminates. S12c/S12d check it independently: for
Gaussian packets with symbolic centre and momentum, `<X_k^2> - integral(x_k^2 * Wigner) = S_kk`. A control shows
that the Gutt-type value S = 0 is detected.

**Gauge.** Let `T = id - (1/2) S_kl d_k d_l`. Then T is the identity on linear functions and constants, and
`T(x_k x_l) = x_k x_l - S_kl`. So `T(T^-1 x_k * T^-1 x_l) = x_k x_l + (i/2) Theta_kl` (S12e). S is the difference
between Weyl ordering in (zeta,p) and symmetrization in the X_k, which is the 107 ordering gauge.

**Fuzzy sphere.** With `[J_i,J_j] = i eps_ijk J_k`:

- `[X^j,[X_i,X_j]] = -2 alpha^2 X_i`;
- the cubic piece is `(1/2) i kappa eps_jki [X^j,X^k] = -kappa alpha X_i`;
- the equation `(2 alpha^2 / g^2) X_i - kappa alpha X_i = 0` gives `alpha = kappa g^2/2`;
- `C_{ij0} = 0` makes the X^0 equation trivial.

This holds for every spin by the algebra alone. S11 verifies it numerically for j = 1/2, ..., 3 at two parameter
sets, with a control at alpha off by 10%.

**Finite dimension.** If E0 is anti-Hermitian and `[E0,E2] = E2`, then E2 maps the i lambda eigenspace of E0 to
i lambda + 1, which is not an eigenvalue. Hence E2 = 0, and likewise E3 = 0. S10 confirms `sigma_min(ad_A - 1) >= 1`
for random anti-Hermitian A with n = 2..8, and a control with real-spectrum A admits B != 0.

**Bearing on adversary chain-4 findings.**

- F4 (finite-dimensional Hermitian Lie-type condensates in D=4 have rank <= 2) is consistent with this result and
  is sharpened here: for A_{4,12} the rank is 0. The F4 report itself states that infinite-dimensional
  representations are untouched, and that is where this instance lives.
- F5 (the central-Theta and state-induced classes are different) is resolved for this instance: one configuration
  belongs to both classes.
- F6 (the Theta^2 target may be gauge) is confirmed for the linear-test-function datum.

**Literature.** I checked the Chatzistavrakidis 2011 abstract (arXiv:1108.1107): it is a systematic search for
Lie-algebra solutions of the IIB model using the classification up to dimension 5, and it covers Hermitian
representations and star products. citecheck returned `Chatzistavrakidis2011 VERIFIED doi ok; arxiv ok`. I did not
independently verify that the label A_{4,12} for this algebra appears in the paper body; I rely on the existing
manuscript attribution, which was gatekeeper-checked at item 051 (ledger L412). No novelty is claimed for the
stationary point itself. Its use for the Problem A chart chain is what is new here. No new bib entries.

**Comparison with the original target.** The package supplies a Hilbert space and a Weyl map, with exact order
counting on linear data, for one noncentral background of the book's action. It does not supply the continuum limit
about the commutative condensate of `ass:dictionary`, the covariant-derivative identification, or any modular
statement.

## Claim classification

| Claim | Class |
|---|---|
| A_{4,12} brackets realized by the explicit anti-Hermitian operators on Schwartz space | established |
| C=0 EOM reduces to `(w0 - w1) P23`; holds with time on E2/E3, fails on E0/E1; O(3,1) covariant | established |
| Variation formula of `eq:Smatrix`; only eps.u enters; eps.u destroys the background unless u = 0 | established |
| Cubic term real for Hermitian X iff the antisymmetric part of C is imaginary | established |
| `Theta = ell c.x`, `Pf = ell^2 (x2^2 + x3^2)`, rank 4 on Omega and 0 off it, Schouten-closed | established |
| Gaussian one-point map covers Omega | established |
| Sp(4) torsor of dimension 10; Der dimension 4, all inner | established (linear algebra) |
| Weyl-symbol chart, det J, bijection onto Omega, pair reconstructed from X; member of the 106 class | established |
| `S = ell^2 diag(1/2, -1/2, 0, 0)`, equal to the 106 correction on this chart and gauge-removable | established |
| Fuzzy sphere stationary point with `C_ijk = i kappa eps_ijk`, `alpha = kappa g^2/2` | established |
| Finite-dimensional Hermitian realization forces X2 = X3 = 0 | established |
| Lorentzian contraction | input (`ass:lorentzian`) |
| C = 0 branch | choice within `eq:Smatrix` |
| Selection of this background by the matrix integral | unresolved |
| Regulated trace and action value; domains beyond Schwartz space | unresolved |
| Fluctuation spectrum about the background | unresolved |
| Relation to the commutative condensate of `ass:dictionary`; emergent-metric or modular identification of Theta | unresolved |
| An invariant order-Theta^2 selection | unresolved (the computed datum is gauge) |
| "Solvable sector carries time" (Liao) | pointer only, not used |

## Proposed changes

**File: `chapters/appH-microscopic-proofs.tex`, Problem A section.**

- Insert one new paragraph immediately before `\paragraph{Missing step.}` of sec:status-A, which puts it directly
  after the paragraph "Scalarity dichotomy and noncentral condensate selection of the leaf bivector."
- Anchor (unique, count 1, preceded by CRLF CRLF):
  `\paragraph{Missing step.}<CRLF>An error-controlled identification of the algebraic inclusion generated`.
- Nothing is replaced or removed. The 108 paragraph and the Missing step are kept verbatim.
- Exact bytes: `payload-r1.tex` (CRLF, ASCII, 5883 B, 18 CRLF). Source: `payload_src_r1.tex`.

```latex
\paragraph{A noncentral rank-\(4\) stationary point of the matrix action.} Take Equation~\eqref{eq:Smatrix} with \(C_{\mu\nu\lambda}=0\) and no matter term, and let \(E_0,\dots,E_3\) satisfy \([E_0,E_2]=E_2\), \([E_0,E_3]=E_3\), \([E_1,E_2]=E_3\), \([E_1,E_3]=-E_2\), all other brackets zero: this is the algebra \(\mathcal A_{4,12}\) of~\cite{Chatzistavrakidis2011}, which Section~\ref{sec:status-D} records as a solution of the matrix equation with the time index on \(E_2\) or \(E_3\). On \(L^2(\mathbb R^2)\), with coordinates \(\zeta\) and \(p=-\mathrm i\nabla\), it is realized by
\[
E_0=\zeta\cdot\nabla+1,\qquad E_1=\zeta_2\partial_1-\zeta_1\partial_2,\qquad E_2=\mathrm i\zeta_1,\qquad E_3=\mathrm i\zeta_2 ,
\]
which are anti-Hermitian on the Schwartz space. Put \(X_k=\mathrm i\ell E_k\) with \(\ell>0\), and let the matrix coordinates be the \(X_k\) with the time index on \(E_2\), or their images under a constant \(\mathrm O(3,1)\) rotation of the matrix index. Then \([\hat X^\nu,[\hat X_\mu,\hat X_\nu]]=0\) holds exactly on the Schwartz space, because in the labels \(k\) the equation reduces to \(\sum_kw_k\,\mathrm{ad}_k^2=(w_0-w_1)P_{23}\), with \(w_k\) the sign of the contraction on \(E_k\) and \(P_{23}\) the projection onto the span of \(E_2,E_3\). The commutator \([X_k,X_l]=\mathrm i\ell\,c_{kl}{}^mX_m\) is not scalar, so this is a noncentral Lie-type stationary point of the matrix model of this book; Definition~\ref{def:matrix-coords} allows \(\Theta^{\mu\nu}\) to be an operator. Only the totally antisymmetric part \(\epsilon_{\mu\nu\lambda\rho}u^\rho\) of \(C_{\mu\nu\lambda}\) enters the cubic term, and on this background its contribution to the equation vanishes only at \(u=0\), so the background requires \(C_{\mu\nu\lambda}=0\). In the labels \(k\), the state-induced bivector of the preceding paragraph is \(\Theta_{kl}=\ell\,c_{kl}{}^mx_m\), with \(x_m=\omega(X_m)\). It depends only on \(x_2,x_3\), and \(\operatorname{Pf}\Theta=\ell^2(x_2^2+x_3^2)\). Hence it has rank \(4\) on the open set \(\Omega\) where \(r^2=x_2^2+x_3^2>0\) and vanishes on its complement, a plane spanned by spatial directions. It is the Lie--Poisson bivector of the algebra, so it is Schouten-closed. Gaussian states \(\psi(\zeta)\propto e^{-|\zeta-a|^2/(2s^2)+\mathrm ik\cdot\zeta}\) have
\[
(x_0,x_1,x_2,x_3)=\ell\,\bigl(-k\cdot a,\;a_1k_2-a_2k_1,\;-a_1,\;-a_2\bigr),
\]
so the one-point values of states reach every point of \(\Omega\). The bivector has size \(\ell r\) and varies on the scale \(r\), so the semiclassical regime is \(r\gg\ell\). This is the nondegenerate case of the preceding paragraph on a four-dimensional leaf. At each point of \(\Omega\) the chart 1-jets carrying \(\Theta\) to a constant bivector form one orbit of the symplectic group, of dimension \(10\), and the linear automorphisms of the bivector field are the derivations of \(\mathcal A_{4,12}\), all inner, of dimension \(4\). The same operators are the Weyl quantizations of quadratic symbols of the constant-\(\Theta\) pair \((\zeta,p)\) of the paragraph on explicit Weyl data:
\[
x_0=-\ell\,\zeta\cdot p,\qquad x_1=\ell\,(\zeta_1p_2-\zeta_2p_1),\qquad x_2=-\ell\zeta_1,\qquad x_3=-\ell\zeta_2 .
\]
For these symbols the Moyal and Poisson brackets agree. The map \((\zeta,p)\mapsto x\) has Jacobian determinant \(-\ell^4|\zeta|^2\), is a bijection from \(\zeta\neq0\) onto \(\Omega\), and carries the constant bivector to \(\Theta\). On \(\zeta\neq0\) the pair is a function of the operators: \(\zeta=-(X_2,X_3)/\ell\), and with \(A=\mathrm i-X_0/\ell\) and \(L=-X_1/\ell\),
\[
|\zeta|^2p_1=\zeta_1A+\zeta_2L,\qquad |\zeta|^2p_2=\zeta_2A-\zeta_1L .
\]
The configuration therefore lies in the pullback class of the paragraph on matrix-side selection. There the local diffeomorphism is the inverse of this map, supplied by the matrices and not chosen. On linear test functions the product terminates, \(x_k\star x_l=x_kx_l+\tfrac{\mathrm i}{2}\Theta_{kl}+S_{kl}\), with \(S=\ell^2\operatorname{diag}(\tfrac12,-\tfrac12,0,0)\). This \(S\) is the selected correction of that paragraph evaluated on this chart. It is symmetric and constant, and the equivalence \(f\mapsto f-\tfrac12S_{kl}\partial_k\partial_lf\) removes it. It is therefore a representative fixed by the Weyl ordering of the pair, not an invariant. With the cubic term, the fuzzy sphere of the preceding paragraph is also a stationary point. For Hermitian matrices the cubic term is real only when the totally antisymmetric part of \(C_{\mu\nu\lambda}\) is imaginary. For \(C_{ijk}=\mathrm i\kappa\,\epsilon_{ijk}\) on the spatial indices, the matrices \(\hat X^i=\tfrac12\kappa g_{\mathrm{YM}}^2\hat J^i\) and \(\hat X^0=t\,\mathbb 1\) solve the equation of Equation~\eqref{eq:Smatrix} at every spin \(j\). Their bivector has rank \(2\), so the rank obstruction of the preceding paragraph applies. A finite-dimensional Hermitian realization of \(\mathcal A_{4,12}\) has \(X_2=X_3=0\): with \(E_0\) anti-Hermitian, \([E_0,E_2]=E_2\) forces \(E_2=0\). Its bivector therefore vanishes, so rank \(4\) needs an infinite-dimensional Hilbert space, as for the constant-\(\Theta\) class. These are exact operator identities on the Schwartz space and exact symbolic and finite-matrix computations. They do not regulate the trace of the action or treat domains beyond the Schwartz space. They do not show that the matrix integral selects this background, which needs \(C_{\mu\nu\lambda}=0\) and the Lorentzian contraction of Assumption~\ref{ass:lorentzian}. The background is not of the commutative form of Assumption~\ref{ass:dictionary}, and fluctuations about it are not treated. Its bivector is not identified with an emergent metric or a modular flow, and the order-\(\Theta^2\) datum is not an invariant. This paragraph therefore does not derive the dictionary assumption and does not close Problem~A.
```

- Verified labels: `eq:Smatrix` (ch03:143), `sec:status-D` (appH:856), `def:matrix-coords` (ch03:100),
  `ass:lorentzian` (ch04:322) and `ass:dictionary` (ch03:346).
- Cite: `Chatzistavrakidis2011`, existing key, VERIFIED.
- No new label. No duplicate labels.
- Stale passages elsewhere: none need editing. The 108 paragraph's "they do not exhibit a noncentral condensate of
  the matrix model of this book" stays true of its own instances, and the new paragraph follows it directly. Both
  the frontier blocked_gaps entry and `A.map.rank4-4orbit-instance` should be updated by the pathfinder after
  integration (not a manuscript edit).
- **bib:** no change.

## Verification scripts

Folder: `proposals/142-a-map-smatrix-rank4-condensate/`.

- `s142_rank4_condensate.py` (sha256-16 `908cb88b51e2b673`) -> `s142_rank4_condensate.out` (`172834c3c7c682bb`).
  - 55/55: checks S1-S13 plus fired controls. Exit 0 iff all pass and every control fires.
  - Coverage:
    - weights symbolic (S2a), all four time assignments plus Euclidean (S2b/c), an O(3,1) product frame (S2f);
    - ell symbolic (S13/S13b);
    - five spins at two (kappa, g, t) sets (S11);
    - n = 2..8 (S10);
    - four off-default Omega targets plus symbolic centre and momentum (S7, S12c/d);
    - degenerate-point control (S9).
- `mk_payload_142_r1.py` -> `mk_payload_142_r1.out`, `payload-r1.tex`, `appH-spliced-r1.tex`.
- `cert_142_r1.out`: payload_kit compile certificate.

**Reproduction pack (from the repo root).**

```
python proposals/142-a-map-smatrix-rank4-condensate/s142_rank4_condensate.py
  expect: last line "SUMMARY 55/55 passed (checks + fired controls)", exit 0; key lines:
  S2a residual [0, 0, I*z1*(w0 - w1)*psi, I*z2*(w0 - w1)*psi]; S4 [{u0:0,u1:0,u2:0,u3:0}];
  S5a x2**2 + x3**2; S6c -q1**2 - q2**2; S6g p1=(x0*x2+x1*x3)/(x2**2+x3**2); S8 dim=4;
  S12a [[1/2,0,0,0],[0,-1/2,0,0],0,0]; S12c diff=1/2; S12d diff=-1/2; S11 max residual ~1e-16
python proposals/142-a-map-smatrix-rank4-condensate/mk_payload_142_r1.py
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/142-a-map-smatrix-rank4-condensate/appH-spliced-r1.tex --probe "A noncentral rank-4 stationary point of the matrix action"
```

Kit lines (from `mk_payload_142_r1.out`):

```
payload guards: CLEAN
CTRL-FIRED bom / bare-lf / bare-cr / control-byte / double-blank / trailing-ws / label:no-such-label-kit / display-balance / inline-balance / brace-balance / long-inline / non-ascii / start / closer / closer-count / closure-claim / process-language / cite:NoSuchKeyKit1999 / new-label
CTRL-status-surface FIRED   (own extra guard: no Status:/Priority:/Completion:/CRITICAL PATH/PROGRAMME CONDITIONAL in payload)
PRE   sha1 eb0d2f84326dfc5fa09447cdc19d0588d60ee88a  932248 B
INS   sha1 bf0282f8453b1606675931b82aaf601c37ab955b  5883 B  CRLF=18
POST  sha1 98b7c40ebbc152fba49e97ac53e41e1f4baeeb3f  938131 B
anchor PRE line 146, POST line 164 ; payload POST lines 146-163
join OK: predecessor = Scalarity dichotomy paragraph; successor = Missing step
```

Certificate lines (from `cert_142_r1.out`):

```
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
probe 'A noncentral rank-4 stationary point of the matrix action': 1
git diff --check rc=0 ; control (trailing space injected) FIRED
CERT PASS
```

The PRE pin is the live appH of 2026-11-29, which includes the uncommitted 139/140 integrations. If chain 141
integrates first, the integrator re-anchors: the anchor lies in sec:status-A, disjoint from sec:status-B.

## Decisions Taken

- **Edge.** I attacked the gating item through `eq:Smatrix` stationary points, not by computing a Theta^2 selection
  on the fuzzy sphere. That rejected route was flagged non-positive by adversary F4-F6 and is author-skipped.
  `A.map.ker-invisible-inputs` and `A.map.fiber-complement-probe` were rejected because they are statistics of
  chart-blind objects.
- **The C = 0 branch with the time index on E2** was chosen because that is the branch where the rank-4 solution
  exists (S2, S4), and it is already recorded in sec:status-D. The C != 0 fuzzy-sphere instance is included because
  it costs two sentences and converts the 108 abstract instance into the book's action.
- **The S datum is included but labelled gauge.** Omitting it would hide the F6 confirmation, and presenting it as a
  selection would overclaim.
- **The cubic-term reality observation** is recorded as a fact in the paragraph, not as a correction to ch03. ch03
  states no reality condition on C, so nothing there is false.
- **Placement** is directly after the 108 paragraph, so that "the preceding paragraph" refers unambiguously to it.

## Milestone assessment

Routine-plus. The package supplies a missing input in the Problem A chain: a noncentral, rank-4, chart-supplying
stationary point of the book's own matrix action. That removes the "not the matrix model of this book" caveat of
the 108 mechanism for one instance. It is not a breakthrough by the MILESTONE bar: no critical-path step is derived,
the dictionary and the Missing step are untouched, selection by the integral is unshown, and C = 0 and eta are
required. The gatekeeper decides.

## Status-label recommendation

- The current critical path at the full-GR / matrix-derived scope (ch17 L697-715, appH ledger) is A, B, C, D1, E, F,
  G-derived and N.
- Affected label: Problem A only, which stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No change is proposed.

## Author decision needed

None.

## Remaining open step

For Problem A itself, the Missing step of appH L146-153 remains, with every premise required to derive it. For this
chain the next items are, ranked derivation-first:

1. **Fluctuation analysis about the A_{4,12} background** in the `eq:Smatrix` quadratic operator. Does
   `[X_k,Phi]` on this background reproduce `i Theta D Phi` with a derived connection, in the semiclassical regime
   r >> ell? This is the direct test of `eq:dictionary` on a noncentral background. It would feed the original
   target, and it reuses the `(M A)_b` operator of appH L1763.
2. **Theta^2 invariants beyond linear test functions on this chart.** These would show whether the stationary-point
   chart fixes any gauge-invariant order-Theta^2 or order-Theta^3 datum (edge `A.map.theta3-chart-invariants`), as
   opposed to the gauge S.
3. **Selection of this background.** This needs a regulated trace, a stability/Hessian sign, and comparison with
   commuting and Moyal saddles. The appH L1790(iv) remark "no selection by classical solutions" bounds the
   contraction question only.
4. **C != 0 rank-4 Lie-type solutions:** none with eps.u preserving A_{4,12} (S4). Other algebras are untested.
5. **Bottom: Lorentzian-signature reading.** Problem E is not touched here, since the time assignment uses
   `ass:lorentzian`. Only the same bounded class is expected.

## Special instructions for the gatekeeper

- Re-run the script and confirm 55/55 and the key values. The roles in the 106 correspondence are swapped: the
  constant side is (zeta,p), not x. Check that the 106 B2 formula on linear F, G equals S with N the Hessian of
  x(zeta,p).
- Check the sign and index placement of `[X^nu,[X_mu,X_nu]]` against the variation (S3a).
- Check that "time on E2" matches L1790 ("with the time index on E2 or E3"). Note that L1790's frame uses
  left-invariant fields on the group, while here an irrep is used. The equation is algebraic, so both satisfy it.
- Must not be asserted:
  - that the dictionary, the Weyl map of `ass:dictionary` or the Missing step is derived;
  - that the integral selects this background;
  - that S is a matrix-selected invariant;
  - that Lorentzian signature is derived;
  - novelty of the A_{4,12} solution itself.
- Not independently verified by me: the label A_{4,12} inside the body of arXiv:1108.1107; I rely on the existing
  manuscript attribution.
- No Problem B passage is touched (chain 141).
