# Proposal 142-a-map-smatrix-rank4-condensate, round 2

## Response to review-r1

Verdict r1: ACCEPT WITH REQUIRED REVISIONS. Every finding is addressed below. The only changes are payload wording;
no mathematics changed. The verification script is unchanged (same hash) and its re-run output is byte-identical.

| Finding | Severity | Action |
|---|---|---|
| 1 | major | Payload sentence "supplied by the matrices and not chosen." replaced verbatim by the review snippet: "constructed from the matrices; whether the constant-\(\Theta\) pair in which the \(\hat X_k\) are quadratic Weyl symbols is unique is not shown." Result item 5 and the return summary are edited to match. |
| 2 | minor | "so the background requires \(C_{\mu\nu\lambda}=0\)" now reads "...requires the totally antisymmetric part of \(C_{\mu\nu\lambda}\) to vanish" (review snippet). The opening "Take Equation~\eqref{eq:Smatrix} with \(C_{\mu\nu\lambda}=0\)" is kept: it names the branch taken, which is correct, and the review did not target it. |
| 3 | minor | "which needs \(C=0\) and the Lorentzian contraction" now reads "which needs the totally antisymmetric part of \(C_{\mu\nu\lambda}\) to vanish and, for the Lorentzian contraction of Assumption~\ref{ass:lorentzian}, the time index on \(E_2\) or \(E_3\)" (review snippet). The Euclidean contraction also solves the equation, as script S2c already showed. |
| 4 | minor | First option taken: "each \(\mathrm iE_k\) is essentially self-adjoint there, since it generates a one-parameter unitary group that leaves the Schwartz space invariant". This is the core theorem for strongly continuous unitary groups applied to dilations, rotations and multiplication by e^{-it zeta_j}, as the review stated. The 108 self-adjointness hypothesis is then met outright. |
| 5 | minor | "The cubic term is real for all Hermitian matrices if and only if..." (review snippet). |
| 6 | recommended | Both adopted: ", as on the flux directions in Section~\ref{sec:status-F}" after the fuzzy-sphere sentence, and the role clarifier "(the leaf coordinates there being the one-point coordinates \(x\) here)" after "the inverse of this map". |
| 7 | optional | Adopted (see Decisions Taken). Added sentence: "Its time coordinate does not commute with the spatial coordinates on \(E_0\) and \(E_1\), and for noncommutativity between time and space the Bisognano--Wichmann step is not available by the argument of Section~\ref{sec:status-B}~\cite{GomisMehen2000}." The cited argument is at live appH L615, inside sec:status-B (L156-648). It is referenced, not edited. The fact itself is exact: with time on E2, [E0,E2]=E2 and [E1,E2]=E3, so X_time fails to commute with the spatial X on E0 and E1. `GomisMehen2000` is an existing key; citecheck returns VERIFIED, doi ok, arxiv ok. |
| Citation | - | The "not independently verified" caveat on Chatzistavrakidis2011 is removed. The gatekeeper read the paper body: p.5, eq. (14), gives A_{4,12}, and the appH L1790 map reproduces its brackets. The paper gives no Hermitian representation of A_{4,12} (p.9), so the cite carries only the algebra label, and the L^2(R^2) realization is attributed to no source. |

## Result

Positive, bounded and derivation-grade for the gating sub-item of the Problem A chart-selection chain.

The book's own matrix action, `eq:Smatrix`, has an exact noncentral Lie-type stationary point under these
conditions:

- the totally antisymmetric part of C vanishes, and there is no matter term;
- the contraction is Euclidean, or Lorentzian with the time index on E2 or E3;
- the algebra is A_{4,12}, already recorded at appH L1790.

Its state-induced bivector has rank 4 on the open set Omega.

1. **Realization.** The generators E_k act on L^2(R^2) and are anti-Hermitian on the Schwartz space; each i E_k is
   essentially self-adjoint there. With X_k = i ell E_k, `[X^nu,[X_mu,X_nu]] = 0` holds exactly, and it reduces to
   `(w0 - w1) P23`. The commutator is not scalar.
2. **Cubic term.** Only eps.u enters the cubic term, and it must vanish (u = 0).
3. **Bivector.** `Theta = ell c.x`, with `Pf = ell^2 (x2^2 + x3^2)`. It has rank 4 on Omega and 0 off it, and it is
   Schouten-closed. Gaussian states reach all of Omega.
4. **108 nondegenerate case in the book's action.** At each point the chart 1-jets form an Sp(4) torsor of dimension
   10. Der has dimension 4, all inner.
5. **Weyl-symbol chart.** The X_k are exact Weyl quantizations of quadratic symbols of a constant-Theta pair
   (zeta,p). The map has det J = -ell^4 |zeta|^2 and is a bijection onto Omega, and the pair is a function of the
   X_k on zeta != 0. So the configuration lies in the 106 pullback class, with the local diffeomorphism
   *constructed from the matrices*.
   - **Whether the constant-Theta pair in which the X_k are quadratic Weyl symbols is unique is not shown.** For
     example, (zeta, p + grad phi(zeta)) lies in the same operator algebra.
   - This supplies an existence instance. It does not resolve the 107 chart-selection gap.
6. **Order-Theta^2 datum.** On linear test functions `S = ell^2 diag(1/2, -1/2, 0, 0)`. This equals the 106
   correction on this chart. A gauge equivalence removes it, so it is not an invariant.
7. **Fuzzy sphere.** It is stationary with `C_ijk = i kappa eps_ijk` and `alpha = kappa g^2/2`, as on the flux
   directions in sec:status-F. The cubic term is real for all Hermitian X iff C_[mu nu lambda] is imaginary. The
   bivector has rank 2.
8. **Finite dimension.** A finite-dimensional Hermitian realization has a vanishing bivector.
9. **Time-space noncommutativity.** The background is noncommutative between time and space, so the
   Bisognano-Wichmann step is unavailable by the sec:status-B argument [GomisMehen2000]. This matters because the
   Missing step is a modular identification.

None of this derives `ass:dictionary`, the half-sided inclusion or the Missing step. Problem A stays OPEN / CRITICAL
PATH / PROGRAMME CONDITIONAL.

## Target and status

Unchanged from r1.

- **Problem A labels** (appH L16-21): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
  Completion: PROGRAMME CONDITIONAL." ch17 L377-391 agrees.
- **Gating** (ch17 L674-676): "A derivation of B or F that still invokes Assumption~\ref{ass:dictionary} is DERIVED
  only after Problem~A is."
- **Original target:** ch17 L383-391.
- **Missing step:** appH L146-153.
- **Classification:** PROGRAMME-CONDITIONAL.

## Target choice

Unchanged from r1; see the r1 section "Target choice". The target is the frontier's blocked gating item "NAMCG
matrix-model realization of a noncentral condensate class", together with A.map.rank4-4orbit-instance and
A.map.ch03-locked-vacuum-lie-sector. No Problem B passage is edited.

## Source reading

Digest + targeted reads, as in r1. r2 added the following reads:

- review-r1 in full;
- the live appH, re-hashed after item 141 integrated at ordinal 67: sha1 1347f17952b6606d387c38a0a94a903e03775eba,
  939360 B; the Problem A anchor still occurs exactly once;
- appH L615 by grep (sec:status-B, `GomisMehen2000`);
- section boundaries: sec:status-B at L156, sec:status-C at L649, and sec:status-F per label_index.

No full scan is required: no definition, assumption, scope or status passage is changed. The review records the 3(a)
scan for ordinal 68.

## Research and reasoning

The mathematics is unchanged from r1 (see the r1 section "Research and reasoning"), and the gatekeeper re-derived it
in full. r2 adds two justifications:

- **Finding 4.** Each i E_k generates a strongly continuous unitary group on L^2(R^2): the dilation
  `(U_t psi)(zeta) = e^t psi(e^t zeta)`, the rotation, or multiplication by e^{-it zeta_j}. Each group maps the
  Schwartz space into itself, and the Schwartz space is dense. So the Schwartz space is a core, and each i E_k is
  essentially self-adjoint on it (core theorem, Reed-Simon I, Thm VIII.11).
- **Finding 7.** Time-space noncommutativity follows directly from the brackets, as in the table.

## Claim classification

As in r1, with these additions:

- **Established:** membership in the 106 class with a configuration-constructed chart (unchanged from r1).
- **Unresolved (new):** uniqueness of the quadratic-Weyl Heisenberg pair.
- **Established (new):** essential self-adjointness of the i E_k on the Schwartz space, by the standard core theorem.
- **Established (new):** time-space noncommutativity of the background.
- **Conditional (new):** that the Bisognano-Wichmann step is unavailable here. This rests on the cited argument of
  sec:status-B.

## Proposed changes

**File: `chapters/appH-microscopic-proofs.tex`, sec:status-A.**

- **Placement.** Insert one new paragraph immediately before `\paragraph{Missing step.}`, which puts it directly
  after the paragraph "Scalarity dichotomy and noncentral condensate selection of the leaf bivector."
- **Anchor** (unique in the live file, count 1, preceded by CRLF CRLF):
  `\paragraph{Missing step.}<CRLF>An error-controlled identification of the algebraic inclusion generated`.
- **What is kept.** Nothing is replaced or removed.
- **Exact bytes.** `payload-r2.tex` (CRLF, ASCII, 6653 B, 18 CRLF), from `payload_src_r2.tex`. With CR stripped,
  the payload equals the source.

```latex
\paragraph{A noncentral rank-\(4\) stationary point of the matrix action.} Take Equation~\eqref{eq:Smatrix} with \(C_{\mu\nu\lambda}=0\) and no matter term, and let \(E_0,\dots,E_3\) satisfy \([E_0,E_2]=E_2\), \([E_0,E_3]=E_3\), \([E_1,E_2]=E_3\), \([E_1,E_3]=-E_2\), all other brackets zero: this is the algebra \(\mathcal A_{4,12}\) of~\cite{Chatzistavrakidis2011}, which Section~\ref{sec:status-D} records as a solution of the matrix equation with the time index on \(E_2\) or \(E_3\). On \(L^2(\mathbb R^2)\), with coordinates \(\zeta\) and \(p=-\mathrm i\nabla\), it is realized by
\[
E_0=\zeta\cdot\nabla+1,\qquad E_1=\zeta_2\partial_1-\zeta_1\partial_2,\qquad E_2=\mathrm i\zeta_1,\qquad E_3=\mathrm i\zeta_2 ,
\]
which are anti-Hermitian on the Schwartz space; each \(\mathrm iE_k\) is essentially self-adjoint there, since it generates a one-parameter unitary group that leaves the Schwartz space invariant. Put \(X_k=\mathrm i\ell E_k\) with \(\ell>0\), and let the matrix coordinates be the \(X_k\) with the time index on \(E_2\), or their images under a constant \(\mathrm O(3,1)\) rotation of the matrix index. Then \([\hat X^\nu,[\hat X_\mu,\hat X_\nu]]=0\) holds exactly on the Schwartz space, because in the labels \(k\) the equation reduces to \(\sum_kw_k\,\mathrm{ad}_k^2=(w_0-w_1)P_{23}\), with \(w_k\) the sign of the contraction on \(E_k\) and \(P_{23}\) the projection onto the span of \(E_2,E_3\). The commutator \([X_k,X_l]=\mathrm i\ell\,c_{kl}{}^mX_m\) is not scalar, so this is a noncentral Lie-type stationary point of the matrix model of this book; Definition~\ref{def:matrix-coords} allows \(\Theta^{\mu\nu}\) to be an operator. Only the totally antisymmetric part \(\epsilon_{\mu\nu\lambda\rho}u^\rho\) of \(C_{\mu\nu\lambda}\) enters the cubic term, and on this background its contribution to the equation vanishes only at \(u=0\), so the background requires the totally antisymmetric part of \(C_{\mu\nu\lambda}\) to vanish. In the labels \(k\), the state-induced bivector of the preceding paragraph is \(\Theta_{kl}=\ell\,c_{kl}{}^mx_m\), with \(x_m=\omega(X_m)\). It depends only on \(x_2,x_3\), and \(\operatorname{Pf}\Theta=\ell^2(x_2^2+x_3^2)\). Hence it has rank \(4\) on the open set \(\Omega\) where \(r^2=x_2^2+x_3^2>0\) and vanishes on its complement, a plane spanned by spatial directions. It is the Lie--Poisson bivector of the algebra, so it is Schouten-closed. Gaussian states \(\psi(\zeta)\propto e^{-|\zeta-a|^2/(2s^2)+\mathrm ik\cdot\zeta}\) have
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
The configuration therefore lies in the pullback class of the paragraph on matrix-side selection. There the local diffeomorphism is the inverse of this map (the leaf coordinates there being the one-point coordinates \(x\) here), constructed from the matrices; whether the constant-\(\Theta\) pair in which the \(\hat X_k\) are quadratic Weyl symbols is unique is not shown. On linear test functions the product terminates, \(x_k\star x_l=x_kx_l+\tfrac{\mathrm i}{2}\Theta_{kl}+S_{kl}\), with \(S=\ell^2\operatorname{diag}(\tfrac12,-\tfrac12,0,0)\). This \(S\) is the selected correction of that paragraph evaluated on this chart. It is symmetric and constant, and the equivalence \(f\mapsto f-\tfrac12S_{kl}\partial_k\partial_lf\) removes it. It is therefore a representative fixed by the Weyl ordering of the pair, not an invariant. With the cubic term, the fuzzy sphere of the preceding paragraph is also a stationary point. The cubic term is real for all Hermitian matrices if and only if the totally antisymmetric part of \(C_{\mu\nu\lambda}\) is imaginary. For \(C_{ijk}=\mathrm i\kappa\,\epsilon_{ijk}\) on the spatial indices, the matrices \(\hat X^i=\tfrac12\kappa g_{\mathrm{YM}}^2\hat J^i\) and \(\hat X^0=t\,\mathbb 1\) solve the equation of Equation~\eqref{eq:Smatrix} at every spin \(j\), as on the flux directions in Section~\ref{sec:status-F}. Their bivector has rank \(2\), so the rank obstruction of the preceding paragraph applies. A finite-dimensional Hermitian realization of \(\mathcal A_{4,12}\) has \(X_2=X_3=0\): with \(E_0\) anti-Hermitian, \([E_0,E_2]=E_2\) forces \(E_2=0\). Its bivector therefore vanishes, so rank \(4\) needs an infinite-dimensional Hilbert space, as for the constant-\(\Theta\) class. These are exact operator identities on the Schwartz space and exact symbolic and finite-matrix computations. They do not regulate the trace of the action or treat domains beyond the Schwartz space. They do not show that the matrix integral selects this background, which needs the totally antisymmetric part of \(C_{\mu\nu\lambda}\) to vanish and, for the Lorentzian contraction of Assumption~\ref{ass:lorentzian}, the time index on \(E_2\) or \(E_3\). The background is not of the commutative form of Assumption~\ref{ass:dictionary}, and fluctuations about it are not treated. Its time coordinate does not commute with the spatial coordinates on \(E_0\) and \(E_1\), and for noncommutativity between time and space the Bisognano--Wichmann step is not available by the argument of Section~\ref{sec:status-B}~\cite{GomisMehen2000}. Its bivector is not identified with an emergent metric or a modular flow, and the order-\(\Theta^2\) datum is not an invariant. This paragraph therefore does not derive the dictionary assumption and does not close Problem~A.
```

- **Labels verified:** `eq:Smatrix`, `sec:status-D`, `def:matrix-coords`, `ass:lorentzian` and `ass:dictionary`;
  new in r2, `sec:status-F` (label_index) and `sec:status-B` (appH:156). The kit's label guard checks against all
  chapter labels.
- **Cites:** `Chatzistavrakidis2011` and `GomisMehen2000`, both existing keys and both VERIFIED.
- **No new label and no bib change.** No stale passages elsewhere.

## Verification scripts

Folder: `proposals/142-a-map-smatrix-rank4-condensate/`. The r1 files are kept unchanged.

| File | sha256-16 | Notes |
|---|---|---|
| `s142_rank4_condensate.py` | `908cb88b51e2b673` | unchanged from r1 |
| `s142_rank4_condensate_r2.out` | `172834c3c7c682bb` | re-run output, byte-identical to r1: 55/55, exit 0 |
| `mk_payload_142_r2.py` | `db8a0266f276cb59` | PRE re-pinned to 1347f179 |
| `mk_payload_142_r2.out` | `bd200514cbe1c00f` | generator output |
| `payload-r2.tex` | `309f7017d936e724` | generator output |
| `appH-spliced-r2.tex` | `828fe083a8ae5855` | generator output |
| `cert_142_r2.out` | `2b9b198f016f4859` | compile certificate against the 1347f179 splice |

**Reproduction pack (from the repo root).**

```
python proposals/142-a-map-smatrix-rank4-condensate/s142_rank4_condensate.py
  expect: "SUMMARY 55/55 passed (checks + fired controls)", exit 0 (key values as in r1)
python proposals/142-a-map-smatrix-rank4-condensate/mk_payload_142_r2.py
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/142-a-map-smatrix-rank4-condensate/appH-spliced-r2.tex --probe "A noncentral rank-4 stationary point of the matrix action" --probe "is unique is not shown"
```

Kit lines:

```
payload guards: CLEAN
CTRL-FIRED x19 (bom, bare-lf, bare-cr, control-byte, double-blank, trailing-ws, label, display-balance, inline-balance, brace-balance, long-inline, non-ascii, start, closer, closer-count, closure-claim, process-language, cite, new-label)
CTRL-status-surface FIRED
PRE   sha1 1347f17952b6606d387c38a0a94a903e03775eba  939360 B
INS   sha1 5a26e4d1ad87768f1f8b3ec1a1ee8ffb3102cb6e  6653 B  CRLF=18
POST  sha1 cbd806b610e8ed4b585cbdb577982c6ba1c8670c  946013 B
anchor PRE line 146, POST line 164 ; payload POST lines 146-163
join OK: predecessor = Scalarity dichotomy paragraph; successor = Missing step
```

Certificate lines:

```
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
probe 'A noncentral rank-4 stationary point of the matrix action': 1
probe 'is unique is not shown': 1
git diff --check rc=0 ; control FIRED
CERT PASS
```

- **PRE pin.** The PRE pin is the live appH after item 141 (ordinal 67). I re-hashed it after the certificate:
  unchanged.
- **Byte accounting.** POST = PRE + INS = 939360 + 6653 = 946013 B.
- **Superseded runs.** An earlier r2 generator run and certificate against the old PRE eb0d2f84 were superseded by
  the re-pin. Both output files were regenerated against 1347f179, so only the re-pinned results are recorded here.

## Decisions Taken

- **Finding 4.** I stated essential self-adjointness rather than writing "formally". The result is a standard
  theorem, and stating it makes the 108 hypothesis hold outright.
- **Finding 7.** I included the time-space clause.
  - Why: the Missing step is a modular identification. This background cannot use the Bisognano-Wichmann route on
    which the free/Poisson lemma relies, and avenue 1 below must face that.
  - Rejected alternative: omitting the clause. Leaving out a known obstruction would make the instance look closer
    to the Missing step than it is.
- **Finding 1.** I used the review wording verbatim. Pair uniqueness becomes ranked avenue 2.
- **Finding 2.** I kept the opening "with \(C_{\mu\nu\lambda}=0\)", because it names the branch taken and is correct.
- All r1 decisions stand.

## Milestone assessment

Routine-plus, as in r1, and narrowed by finding 1. The package gives an existence instance of a chart constructed
from the configuration. It does not resolve chart selection, and it is not a breakthrough.

## Status-label recommendation

The critical path is A, B, C, D1, E, F, G-derived and N (ch17 L697-715). Problem A is unchanged at OPEN / CRITICAL
PATH / PROGRAMME CONDITIONAL. No change is proposed.

## Author decision needed

None.

## Remaining open step

The appH Missing step remains. Avenues for this chain, ranked derivation-first as in the review:

1. **Fluctuation operator about the A_{4,12} background.** Test whether [X_k,Phi] reproduces i Theta D Phi with a
   derived connection for r >> ell. This must face the time-space noncommutativity recorded above.
2. **Uniqueness of the quadratic-Weyl Heisenberg pair,** up to affine symplectic maps. This decides whether the chart
   is selected.
3. **Gauge-invariant Theta^2 / Theta^3 data** beyond linear tests on this chart.
4. **Selection:** a regulated trace, the Hessian sign, and comparison with commuting and Moyal saddles.
5. **C != 0 rank-4 Lie-type solutions** in other algebras.

## Special instructions for the gatekeeper

- Diff `payload_src_r2.tex` against `payload_src_r1.tex`. Only the review-driven sentence changes should appear:
  F1, F2, F3, F4, F5, F6 (two insertions) and F7.
- Re-hash the live appH against 1347f179... / 939360 B. The anchor lies in sec:status-A; the integrator must
  re-anchor if appH moves again.
- Must not be asserted:
  - chart selection or chart uniqueness;
  - derivation of the dictionary or of the Missing step;
  - selection of this background by the matrix integral;
  - S as an invariant;
  - novelty of the A_{4,12} solution itself.
- No Problem B passage is edited; sec:status-B is only referenced via \ref.
