# Proposal 256-b-bounded-region-wedge, round 2

## r1 -> r2 diff summary

| Finding | Severity | r2 action | Deviation from the gatekeeper snippet |
|---|---|---|---|
| F1 | major | The "Balls" sentence is replaced by the F1 snippet ("need not vanish ... near \(p\)"). Result item 2 below is corrected to "nonzero at the sampled off-shell directions" (r1 said "nonzero off it"). | none (verbatim) |
| F2 | minor | The "Entropy" sentence is replaced by the F2 snippet (stated for the wedge and rotation-invariant \(\varpi\); extended to bounded regions and arbitrary \(\varpi\)). | none |
| F3 | minor | The F3 clause is inserted right after "...whenever \(\mathfrak J_{(1)}\) vanishes at infinity.". New BibTeX entry `Rivelles2003` is a separate payload (`bib_payload_r2.bib`), appended at the end of `bib/namcg.bib`. citecheck: **VERIFIED**. | none. Steinacker2010 is not added; H. S. Yang is not cited. |
| F4 | minor | The first ball display now reads "\(\Delta\) the Laplace--Beltrami operator of the flat metric that \(\bar G\) induces on \(\Pi\)" (F4 snippet). | none |
| F5 | minor | The one-loop sentence is replaced by the conditional F5 snippet (\(\mathfrak J_{(1)}=s\); "in a Poisson limit not taken here"; on \(\delta\rho=0\); explicit \(\tfrac{4\pi}{15}\ell^4\partial_1s^1(p)\)). | none |
| F6 | record | no action | - |

**Source-only change.** The splices made four source lines too long. `make_src_r2.py` (function `wrap`) re-wrapped
them at spaces outside inline math; an assertion checks that it changes only spaces into newlines, so the TeX
output is unaffected. Nothing else in the payload changed: `diff payload_src_r1.tex payload_src_r2.tex` shows five
hunks, exactly F1-F5.

**New r2 files** (no r1 file overwritten):
- `make_src_r2.py`, `payload_src_r2.tex`, `gen_payload_256_r2.py`, `payload_r2_crlf.tex`, `appH-spliced-r2.tex`;
- `bib_payload_r2.bib`, `bib-spliced-r2.bib`;
- `gen_output_r2.txt`, `cert_256_r2_output.txt`, `citecheck_r2_output.txt`;
- `check_quoted_256_r2.py`, `check_quoted_256_r2_output.txt`, and `build_proposal_r2.py` (fills the two
  verbatim blocks of this file from the payload files).

**Hashes:**
- appH: PRE `880697581c5247a78c67c0dae838c3fc061cb2df` (1,432,597 B, re-verified live) -> POST
  `9cc220aa4c961c1c066ee8fdd0978850ecbeb43c` (1,441,707 B).
- bib: PRE `998b517f4569af2a6923c067ed5ec48f603ab4f3` (42,597 B, live) -> POST
  `79a2d7dcac7824fde02fadbddb06d0afc9c9e68c` (42,924 B).

## Result

The substance is unchanged from r1. Item 2 is corrected (F1) and an attribution is added (F3). The package closes
nothing.

Setting: Poisson limit, first order about the constant block, `G^{-1} = Theta Theta^T`, Euclidean section.

1. **Exact for every varpi:**

       R1_{mu nu} = 1/2 d_mu d_nu tau - 1/2 (wbar_{mu a} d_a J_nu + wbar_{nu a} d_a J_mu),    R1 = Box_Gbar tau,

   - `tau = Thetabar^{ab} F_ab = -2 drho/rhobar`;
   - `J_nu = wbar_{a nu} frakJ1^a`;
   - `frakJ1` is identically the linearised Yang-Mills equation of `eq:Smatrix`.

   On `delta rho = 0` the linearised Einstein tensor is `-sym(wbar grad J)`. It vanishes where the linearised
   tree-level equation holds. Conversely (Fourier, decay), `R1_{mu nu} = 0` forces `frakJ1 = 0`.

   **Attribution (F3).**
   - The first-order, flat-background statement is in Rivelles (2003), eqs. (19)-(20): the Ricci tensor vanishes on
     the Maxwell shell and the Riemann tensor does not.
   - What the literature search did not find is the form about a finite anisotropic constant block that keeps the
     `tau` term and the off-shell `J` term. The SME reports this as "not found", not as "known to be unpublished".
2. **Exact geometry.** For chart balls and geodesic balls in the slice,

       dA(dD)|_V = -(2pi/15) l^4 R_Pi(p) - (pi/105) l^6 Lap R_Pi(p) + O(l^8),

   where `Lap = +nabla^2` of the flat metric that Gbar induces on Pi (F4). On the slice `x^2 = 0`,

       R_Pi = Box tau - th1^2 d2^2 tau - 2 d1 frakJ1^1 .

   On `delta rho = 0` this gives `dA|_V = (4pi/15) l^4 d1 frakJ1^1(p) + O(l^6)`, which is:
   - **zero through order `l^6` wherever `frakJ1 = 0` near p;**
   - **nonzero at the sampled off-shell directions** (exact teeth at five theta pairs, including theta1 = -1).

   It is **not** nonzero for every off-shell direction. It vanishes at p whenever `d1 frakJ1^1(p) = 0`, and a
   direction that violates the equation only away from p also gives zero at p. This corrects the r1 wording
   "nonzero off it" (F1).

   The order-`l^4` vanishing is equivalent to `R1_{mu nu} = 0` only over all reflection hyperplanes through all
   points. With decay, that is equivalent to `frakJ1 = 0`.
3. **Entropy reading (premise P_A, not derived).**
   - **P_A:** the `LUV^2` term of `S_D` for a smooth bounded region of a reflection plane is the flat-cone
     coefficient times `A_G(dD)`. The DtN area formula is stated for the wedge and rotation-invariant varpi; P_A
     extends it to bounded regions and arbitrary varpi (F2).
   - **Under P_A**, at first order on `delta rho = 0`, fixed-volume stationarity of the `LUV^2` term on small balls
     follows from the linearised tree-level equation. Over all reflection planes and points (with decay), it
     implies that equation.
   - **Sourced case (F5).** If the linearised equation carries a source `s`, the fixed-volume area term on
     `delta rho = 0` is `(4pi/15) l^4 d1 s^1(p) + O(l^6)`. The one-loop equation would supply such an `s` only in a
     Poisson limit, which the manuscript does not take.

**Not established:**
- P_A and its coefficient (F-gated);
- edge or corner terms of a cut of the matrix algebra;
- the modular Hamiltonian of a ball;
- the one-loop balance;
- log and finite terms, second order, nonconstant backgrounds, Moyal corrections;
- the `tau` sector: on the tree shell `Ric1 = 1/2 dd tau != 0` for the full G;
- `ass:EE`.

Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Target and status

Unchanged from r1. The gatekeeper re-confirmed it in review-r1, "Claim under review".
- **Problem B** (appH L2199-2234).
  - Ledger label (L2203-2205): *Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.*
  - Missing step (L2225-2234): derive `delta S_D = 0` for the allowed fixed-volume variations from the microscopic
    dynamics, and establish the area contribution and its relation to the emergent metric.
- **Chapter 17.** Item 5 (L664-665) and the done-criterion (L707-710) agree with the ledger. L671-676: a B
  derivation that invokes `ass:dictionary` is DERIVED only after Problem A.
- **Dependencies:** the coefficient is F-gated (appH L3100-3103); the stationarity half is ungated.
- **Critical-path set** (ch17 + ledger): A, B, C, D1, E, F, G-derived, N. No discrepancy.
- **Classification of this package:** PROGRAMME-CONDITIONAL sub-lemma.

## Source reading

**Mode:** digest + targeted reads (not a full scan).

**Live files re-hashed:**
- appH: `880697581c5247a78c67c0dae838c3fc061cb2df`, 1,432,597 B. Equals PRE, unchanged since r1.
- `bib/namcg.bib`: `998b517f4569af2a6923c067ed5ec48f603ab4f3`, 42,597 B.

**Bib conventions observed:**
- 1415 lines, all CRLF, ending `}\r\n`;
- entries appended chronologically, not alphabetically; the last entry is `MorinelliNeeb2023Euler`;
- field style `  key     = {...},`, with `archivePrefix = {arXiv}` last.

**Read for r2**, in addition to the r1 reads, which stand:
- review-r1.md (final), review-r1-provisional.md, and sme-consult-r1.md, in full.
- appH L3565-3576, the DtN paragraph. It treats the wedge, and its scope sentence (L3576) says "rotation-invariant
  \(\varpi\)". This confirms F2.
- appH L2448, the paragraph "The response with the tip carried by a displacement of the background ...". The F5
  snippet refers to this title, which occurs exactly once. The gatekeeper notes (L2515) that this paragraph is at
  finite N and does not take the Poisson limit; F5 now respects that.
- Rivelles hep-th/0212262, PDF body (pdftotext, page 5). It gives eq. (19) for `R_{mu nu}` and eq. (20)
  `R = 1/4 theta Box F`, followed by "the Ricci tensor and the scalar curvature both vanish but not the Riemann
  tensor". This supports the F3 clause as worded.
- `scripts/payload_kit.py`: GuardConfig `cite_keys`, `check_bib_entry`, `append_bib`, and cert with a bib
  replacement.

## Research and reasoning

The derivations of r1, sections 1-6, stand unchanged: the objects and identities I1-I7, the small-ball geometry,
the assembly, the region definitions and the fork analysis. The gatekeeper re-derived them independently by the
Christoffel route, at two off-default theta pairs and seeds. Only the following points are new or corrected in r2.

**F1 (logic of the order-`l^4` statement).** The coefficient `(4pi/15) d1 frakJ1^1(p)` is a *pointwise* quantity.
- (a) If `frakJ1 = 0` on a neighbourhood of p, then `R_Pi` and `Lap R_Pi` vanish at p, so `dA|_V = O(l^8)`. For
  the polynomial on-shell examples (E2) the vanishing holds at all orders.
- (b) If `frakJ1 != 0` near p but `d1 frakJ1^1(p) = 0`, the `l^4` term vanishes at p. A direction that violates the
  equation only outside a neighbourhood of p gives zero at every order at p.

So "nonzero off shell" is false as a universal statement. It is true only at the sampled directions (E1).

The equivalence needs all hyperplanes, to recover `R1(n,n)` for every n and then polarise, and all points. That is
the "All reflection planes" paragraph, which is unchanged.

**F4 (sign convention of the `l^6` term).** `Delta` is the Laplace-Beltrami operator `+nabla^2` (negative
semidefinite) of the flat metric that Gbar induces on Pi. With this sign, the term `-(pi/105) l^6 Delta R_Pi`
matches the direct integral (B2). The gatekeeper confirmed the sign by the conformal check with `phi = c r^2` and
`phi = c r^4`.

**F5 (sourced equation).** The identity `R_Pi = Box tau - th1^2 d2^2 tau - 2 d1 frakJ1^1` holds off shell, for every
varpi (I4). Substituting `frakJ1 = s` on `delta rho = 0` therefore gives `dA|_V = (4pi/15) l^4 d1 s^1(p) + O(l^6)`
directly. The payload marks explicitly that the one-loop equation of the L2448 paragraph would supply such an `s`
only in a Poisson limit not taken in the manuscript; that paragraph is at finite N (L2515).

**F2.** The DtN paragraph (L3565-3576) states its area formula for the wedge and for rotation-invariant varpi. P_A
extends it in two directions, to bounded regions and to arbitrary varpi. The payload now states both.

**F3 (literature).**
- **Rivelles2003.** V. O. Rivelles, "Noncommutative field theories and gravity", Phys. Lett. B 558 (2003) 191-196,
  doi 10.1016/S0370-2693(03)00271-5, arXiv hep-th/0212262.
  - Record: **VERIFIED** by `citecheck.py` (doi ok; arxiv ok).
  - Support for the specific claim: verified from the PDF body, eqs. (19)-(20) and the sentence after them. The
    setting is constant theta, first order, Moyal (flat) background.
  - Why the two results differ: Rivelles' metric differs from `G^{-1} = Theta Theta^T` by a density or trace
    factor. Steinacker 0708.2426 notes this, per the SME. That is why his Ricci tensor vanishes on the shell while
    ours keeps `1/2 dd tau`. The F3 clause states exactly this difference and does not claim novelty in kind.
- **Steinacker2010, 0708.2426, 0812.3761: not cited.** Rivelles suffices. Citing Steinacker2010 would need
  identifiers added to its entry and a citecheck run.
- **H. S. Yang, hep-th/0611174: not cited.** Its body has not been read.

## Claim classification

As in r1 (claims 1-16), with these changes:

| # | Claim | Class |
|---|---|---|
| 7 (corrected) | On `delta rho = 0`: `dA|_V = (4pi/15) l^4 d1 frakJ1^1(p) + O(l^6)`. It vanishes through `l^6` where `frakJ1 = 0` near p. It is **nonzero at the sampled off-shell directions only**; off shell it need not vanish. | established within the class (E1, E2) |
| 17 (new) | First-order flat-background version of (I2): the Ricci tensor vanishes on the Maxwell shell, the Riemann tensor does not. | literature (Rivelles 2003, eqs. (19)-(20), body read); record VERIFIED |
| 18 (new) | (I2) about an anisotropic constant block, keeping the `tau` term and the off-shell `J` term. | established identity here; "not found" in the literature (not "known unpublished") |
| 19 (new) | Sourced case: `frakJ1 = s` gives `(4pi/15) l^4 d1 s^1(p)` on `delta rho = 0`. | established identity (substitution in I4). That one-loop supplies `s` in a Poisson limit is **unresolved** (not taken). |
| 5 (clarified) | `Delta = +nabla^2` of the Gbar-induced flat metric on Pi, in the `l^6` term. | established (B2; gatekeeper conformal check) |

## Proposed changes

### File 1: `chapters/appH-microscopic-proofs.tex` (pure insertion; nothing replaced)

**Anchor.** Insert immediately before the unique line below. It occurs once in PRE, at PRE L2705, directly after
the item-255 paragraph at PRE L2603.

    \paragraph{The interface-deformed cone operator (model classification; not closure).}

**Labels and citations:**
- Labels verified (`label_index.py` / kit `chapter_labels`): `ass:EE`, `ass:dictionary`, `ass:emergent-op`,
  `ass:lorentzian`, `eq:Smatrix`.
- No `\label` added.
- One `\cite{Rivelles2003}`; the key is added by File 2.
- One status sentence, at the end of the block.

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
\(\mathfrak J_{(1)}\) vanishes at infinity. To first order about flat space the corresponding statement, a linearised
Ricci tensor that vanishes on the Maxwell shell while the Riemann tensor does not, is in~\cite{Rivelles2003}; the
identity above holds about an anisotropic constant block and keeps the term in \(\tau\) and the term in \(J\) off the
shell. At the constant block the Yang--Mills part of the equation of motion vanishes identically. Only the totally
antisymmetric part \(\epsilon_{\mu\nu\lambda\sigma}v^\sigma\) of a constant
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
with \(R_\Pi\) the scalar curvature of the induced metric and \(\Delta\) the Laplace--Beltrami operator of the flat
metric that \(\bar G\) induces on \(\Pi\), for both definitions. The sphere of \(\bar G\) is critical for the area at
fixed volume, so the first-order displacement of \(\partial D\) that separates the two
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
which vanishes through order \(\ell^6\) wherever \(\mathfrak J_{(1)}=0\) near \(p\), and need not vanish for
directions with \(\delta\rho=0\) that violate the linearised equation near \(p\). Directions with \(\delta\rho=0\),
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
is the flat-cone coefficient of the paragraph on the replica cone coefficient times \(A_G(\partial D)\). This
extends the area formula of the paragraph on the Dirichlet-to-Neumann data, stated there for the wedge and
rotation-invariant \(\varpi\), to bounded regions and arbitrary \(\varpi\), and it is not derived here. Then
\(\delta S_D\big|_{\LUV^2}\) at fixed volume of \(D\) is that coefficient times the area change
above. Under this premise, at first order about the constant block and on \(\delta\rho=0\), the fixed-volume
stationarity of the \(\LUV^2\) term on small balls follows from the linearised tree-level equation, and over all
reflection planes and points, for \(\mathfrak J_{(1)}\) vanishing at infinity, it implies that equation.
For geodesic balls the vanishing does not use the fixed-volume
condition, since their area and volume are both unchanged where \(\mathfrak J_{(1)}=0\); for balls fixed in the chart
the fixed-volume combination removes the displacement of \(\partial D\). Unlike the whole plane, a closed surface
carries no flux term: \(\int_{\partial D}\iota^*\delta\omega=0\) identically, so the boundary term of the preceding
paragraph is absent. The area change is not a flux either, since an element of surface spanned by \(\partial_1\) and
\(\partial_3\) has relative first-order area change \(\theta_1\theta_2\,\delta\rho\), which is zero on
\(\delta\rho=0\) whatever \(F_{13}\). If the linearised equation carries a source,
\(\mathfrak J_{(1)}=s\), as the one-loop equation of the paragraph on the response with the tip carried by a
displacement of the background would in a Poisson limit not taken here, then on \(\delta\rho=0\) the area term at
fixed volume is \(\tfrac{4\pi}{15}\ell^4\partial_1s^1(p)+O(\ell^6)\). Stationarity of \(\delta S_D\) then requires a
compensating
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

The block above equals `payload_src_r2.tex` (LF). `payload_r2_crlf.tex` is its CRLF form (kit `to_crlf_payload`).

**Stale passages elsewhere.** None, as in r1. The gatekeeper confirmed that L2691-2692 and L2701 stay true.

### File 2: `bib/namcg.bib` (append one entry; nothing replaced)

**Anchor: the end of the file.** PRE ends with the last entry, followed by CRLF and end of file:

    @misc{MorinelliNeeb2023Euler,
    ...
      archivePrefix = {arXiv}
    }

**Insertion.** Append one blank line (CRLF), then the entry below, with CRLF line endings and ending `}\r\n`. This
is `payload_kit.append_bib`: POST = PRE + `\r\n` + entry.
- This follows the file's conventions: chronological append, blank-line separation, aligned `key     = {...}`
  fields, and `archivePrefix = {arXiv}` last.
- The key `Rivelles2003` does not occur in PRE; the string "Rivelles" occurs 0 times.

```bibtex
@article{Rivelles2003,
  author  = {Rivelles, Victor O.},
  title   = {Noncommutative field theories and gravity},
  journal = {Physics Letters B},
  volume  = {558},
  pages   = {191--196},
  year    = {2003},
  doi     = {10.1016/S0370-2693(03)00271-5},
  eprint  = {hep-th/0212262},
  archivePrefix = {arXiv}
}
```

The block above equals `bib_payload_r2.bib` with CRLF (325 B, 11 CRLF, sha1
`dec755b26ebed004196d22130f75776744345dca`).

The `citecheck` line, run on the spliced copy `bib-spliced-r2.bib` in the proposal folder (not on `bib/`):

    Rivelles2003                 VERIFIED       doi ok; arxiv ok

## Verification scripts

The r1 mathematics scripts are unchanged, and their outputs stand. The gatekeeper re-ran them:
- `verify256.py`: A 29, B 14, C 6, D 6, E 43 PASS;
- `check_frakJ`: PASS;
- `check_C3`: PASS.

New r2 scripts and outputs:

| Command (repo root unless stated) | Checks | Expected invariant output |
|---|---|---|
| `python make_src_r2.py` (proposal folder) | Applies F1-F5 to `payload_src_r1.tex`, each old passage exactly once. Re-wraps over-long source lines (space-to-newline only, asserted). | `F1..F5 applied`; `longest body line 117 B`; `r2 src sha1 8f4807f832987ca12dded3a50ac7ec67fc8778f3 9009 B` |
| `python proposals/256-b-bounded-region-wedge/gen_payload_256_r2.py` | See the guard list below the table. | see pack |
| `python check_quoted_256_r2.py` (proposal folder) | 25 payload quotes matched to saved PASS lines; adds the F5 coefficient and the F4 `l^6` operator. 6 perturbed controls; adds `\tfrac{2\pi}{15}...s^1` and the old F1 phrase. | `QUOTE-CHECK PASS (25 quotes, 6 controls)` |
| `python scripts/citecheck.py proposals/256-b-bounded-region-wedge/bib-spliced-r2.bib Rivelles2003` | record vs Crossref/arXiv | `Rivelles2003 VERIFIED doi ok; arxiv ok` (exit 0) |
| `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/256-b-bounded-region-wedge/appH-spliced-r2.tex bib/namcg.bib=proposals/256-b-bounded-region-wedge/bib-spliced-r2.bib --probe "Small balls in a reflection plane" --probe "Laplace" --probe "Rivelles" --probe "Noncommutative field theories and gravity"` | out-of-repo compile with **both** spliced files | `CERT PASS` |
| `python scripts/payload_kit.py selftest` | kit | `SELFTEST PASS (23 positive controls fired; ...)` |

**What `gen_payload_256_r2.py` checks:**
- PRE pins for appH and bib.
- Bib: kit guards plus 6 BCTRL controls; bib POST recomputed independently.
- appH kit guards and all CTRL controls, including `cite:NoSuchKeyKit1999`, with `cite_keys` = the bib POST keys.
- Backslash survival (4 corruptions); label words; single PROGRAMME.
- **Single-cite:** exactly `[Rivelles2003]`. Both controls fire: an injected second `\cite{Steinacker2010}`, and
  the cite removed.
- **No-Yang / no-Steinacker:** Yang--Mills is exempt; the controls fire.
- 4 displays; inline split; line length.
- Scope-forbidden phrases (6 controls); required scope phrases (8, with control).
- **Review-wording guard:** the 5 F-phrases are present and the 5 replaced r1 phrases are absent; each control fires.
- appH POST recomputed independently.

**Reproduction pack** (pasted lines from `gen_output_r2.txt` and `cert_256_r2_output.txt`):

    PRE   sha1 880697581c5247a78c67c0dae838c3fc061cb2df  1432597 B
    anchor unique at PRE L2705; directly preceded by the item-255 paragraph (PRE L2603)
    BIB PRE sha1 998b517f4569af2a6923c067ed5ec48f603ab4f3  42597 B
    bib guards: CLEAN
    BCTRL-FIRED bib-non-ascii / bib-bare-lf / bib-trailing-ws / bib-end / bib-key / bib-brace
    BIB POST recomputed independently by concatenation: equal; keys = PRE + {Rivelles2003}; CRLF clean
    BIB INS sha1 dec755b26ebed004196d22130f75776744345dca  325 B  11 CRLF
    BIB POST sha1 79a2d7dcac7824fde02fadbddb06d0afc9c9e68c  42924 B
    payload guards: CLEAN
    CTRL-FIRED bom / bare-lf / bare-cr / control-byte / double-blank / trailing-ws / label:no-such-label-kit /
      display-balance / inline-balance / brace-balance / long-inline / non-ascii / start / closer / closer-count /
      closure-claim / process-language / cite:NoSuchKeyKit1999 / new-label / escape-tail / inline-split /
      double-backslash-cmd / orphan-name
    CTRL backslash-survival FIRED (\rho -> CR+ho), (\theta -> TAB+heta), (\varpi -> VT+arpi), (\bar -> BS+ar)
    CTRL label-words FIRED on injected "Status: OPEN"
    CTRL single-PROGRAMME FIRED on injected duplicate
    CTRL single-cite FIRED on injected second \cite{Steinacker2010} and on removed \cite{Rivelles2003}
    CTRL no-Yang/no-Steinacker FIRED on injected "H.~S.~Yang" and "Steinacker" (Yang--Mills exempt)
    CTRL display-balance FIRED on injected unclosed \[ (4 displays)
    CTRL inline-split FIRED on injected line break inside \(...\)
    CTRL source-line-length FIRED on injected 130-byte line; longest body line = 117
    CTRL scope-forbidden FIRED (6 injections)
    CTRL required-scope FIRED on altered "it is not derived here"; 8 required phrases present
    CTRL review-wording FIRED on each altered F-phrase (5) and each re-injected replaced phrase (5)
    POST recomputed independently by slicing: equal; blank-line joins on both sides verified
    INS   sha1 84ed845dd5a2cbe615b9640f237eddc69e9bc080  9110 B  CRLF=101
    POST  sha1 9cc220aa4c961c1c066ee8fdd0978850ecbeb43c  1441707 B
    anchor PRE line 2705, POST line 2806; payload POST lines 2705-2805
    CERT: 9cc220aa... chapters/appH-microscopic-proofs.tex (1441707 B); 79a2d7dc... bib/namcg.bib (42924 B)
          pdflatex; bibtex; pdflatex; pdflatex rc=[0, 0, 0, 0]
          undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
          bibtex Warning--: 0
          Overfull hbox: total 0, > 2.0pt 0, max 0.000pt; 601 pages
          probe 'Small balls in a reflection plane': 1; 'Laplace': 44; 'Rivelles': 1;
          'Noncommutative field theories and gravity': 1
          git diff --check rc=0, 0 lines; control (trailing space) FIRED; scratch trees removed; CERT PASS

**Independent POST recomputation** (outside the generator, by hand slicing):
- appH: `pre[:i]+payload+pre[i:]` at the anchor gives `9cc220aa4c961c1c066ee8fdd0978850ecbeb43c`, 1,441,707 B,
  byte-equal to `appH-spliced-r2.tex`.
- bib: `pre + b"\r\n" + entry` gives `79a2d7dcac7824fde02fadbddb06d0afc9c9e68c`, 42,924 B, byte-equal to
  `bib-spliced-r2.bib`.

**Byte accounting:**
- appH: 1,432,597 + 9,110 = 1,441,707.
- bib: 42,597 + 2 + 325 = 42,924.

**File hashes (sha1), r2:**

    8f4807f832987ca12dded3a50ac7ec67fc8778f3  payload_src_r2.tex (LF)
    84ed845dd5a2cbe615b9640f237eddc69e9bc080  payload_r2_crlf.tex
    9cc220aa4c961c1c066ee8fdd0978850ecbeb43c  appH-spliced-r2.tex
    dec755b26ebed004196d22130f75776744345dca  bib_payload_r2.bib
    79a2d7dcac7824fde02fadbddb06d0afc9c9e68c  bib-spliced-r2.bib
    c16f6ef4464e6e532a988f037d91f5a270ec4187  gen_payload_256_r2.py
    b805c2a4853f1ebde6064340a397a7a5c40537c7  make_src_r2.py
    219203036e4a5106ae0591132c1fb9f328bf29c5  check_quoted_256_r2.py
    aa670a637d7134addfc4d2ba6979f77fbddf1ce5  gen_output_r2.txt
    40e52725bd8f4bf04fbb6e3ef3e86d98b011f341  cert_256_r2_output.txt
    33bf64ac71e00d76fb90a1065e92731447698539  citecheck_r2_output.txt
    91abc9ac8ad88493c387a1918a42a344b5564822  check_quoted_256_r2_output.txt

The r1 files are untouched: `payload_r1_crlf.tex` `bf5278ba...`, `appH-spliced-r1.tex` `811d4b36...`,
`gen_payload_256.py` `8bd99e6f...`.

## Decisions Taken

- **D1-D4 and D6 of r1 stand:**
  - region definition without a new core object;
  - balls in a reflection plane;
  - tree-level Yang-Mills dynamics;
  - P_A stated as a premise;
  - C3 and the all-order argument kept out of the payload.
- **D5 revised (citation).** r1 had no citation. Following F3, `Rivelles2003` is cited for the flat-background,
  first-order statement only. The payload states what is additional: the anisotropic constant block, the `tau`
  term and the off-shell `J` term. Alternatives rejected:
  - (a) also adding Steinacker2010 eq. (133). It is optional, and would need an existing bib entry edited (to add
    identifiers) plus a second citecheck, for no gain in accuracy;
  - (b) Steinacker 0708.2426 eq. (69), which would need a further new entry;
  - (c) H. S. Yang, whose body has not been read.
- **D7 (bib placement).** The entry is appended at the end of `bib/namcg.bib` with the kit's `append_bib`. This
  matches the file's chronological-append convention: the most recent entries were all appended at the end.
  Rejected: inserting next to `Steinacker2010`, which would break the append convention and need a mid-file anchor.
- **D8 (source re-wrapping).** The snippets were applied verbatim. The four over-long *source* lines this produced
  were re-wrapped at spaces outside inline math, so the r1 source-line guard (<= 120 B) still holds. An assertion
  checks that the TeX is identical apart from line breaks.

## Milestone assessment

**Routine.** In r1 I proposed a partial M1 candidate; I accept the gatekeeper's reasoning against it:
- the area contribution that the missing step asks for is exactly the assumed premise P_A;
- only the `LUV^2` part of `delta S_D` is treated;
- the unconditional content is a generalisation of a published linearised identity (Rivelles) plus the standard
  small-ball expansion.

No M1-M5 trigger applies, and there is no BREAKTHROUGH.

## Status-label recommendation

Critical path (ch17 + ledger): A, B, C, D1, E, F, G-derived, N. Problem B remains OPEN / CRITICAL PATH / PROGRAMME
CONDITIONAL. **No label change.**

## Author decision needed

None.

## Remaining open step

As in r1, re-ranked per review-r1 (derivation-first):
1. **Relax H7: derive the locality of P_A.** Show that the `LUV^2` term of a smooth closed surface is a fixed
   coefficient times `A_G(dD)` for the `rho`-weighted operators, including the edge or cut sector. The
   `-(nabla^2 + X)` locality result does not cover this (SME Q3). Locality is ungated; the value is F-gated.
2. **Relax H3: nonconstant backgrounds.** Find a covariant version of (I2) about tree-level solutions. This is the
   direct full-GR route and merges with `B.stationarity-nonconstant-theta-ww-dagger-phi-j`.
3. **Relax H6: the state term and the one-loop balance** against `(4pi/15) l^4 d1 s^1(p)`. This requires a
   Poisson-limit version of the one-loop equation of the L2448 paragraph, which is at finite N.
4. **Relax H8: the `tau` sector (C3).** This needs P_A off `delta rho = 0` and the K6 convention, and it touches
   Problem C.
5. **Further steps:** second order, and the Lorentzian reading without `ass:lorentzian` (E-gated). Upstream,
   Problem F gates the coefficient and Problem A the DERIVED label; `ass:EE` remains to be derived as a lemma.

## Special instructions for the gatekeeper

- **Re-verify F1-F5 against the payload.** Run `gen_payload_256_r2.py` (the review-wording guard) and
  `diff payload_src_r1.tex payload_src_r2.tex`. Expect five hunks, F1-F5 only; the other changes are line wraps.
- **Check the bib payload** against the conventions of `bib/namcg.bib`, and re-run `citecheck` on
  `bib-spliced-r2.bib`.
- **Confirm the cert used both spliced files**: two hash lines at the top of `cert_256_r2_output.txt`.
- **Must not be asserted:**
  - that `delta S_D = 0` is derived;
  - that P_A is derived;
  - that the fixed-volume class is selected;
  - that the balls are matrix subsystems with a computed algebra;
  - that the general anisotropic, off-shell identity is unpublished (only "not found");
  - that the one-loop equation supplies a source in the Poisson limit;
  - any label change.
- **Integrator instruction (on ACCEPT):**
  1. Check the live files:
     - `chapters/appH-microscopic-proofs.tex`: sha1 `880697581c5247a78c67c0dae838c3fc061cb2df`, 1,432,597 B;
     - `bib/namcg.bib`: sha1 `998b517f4569af2a6923c067ed5ec48f603ab4f3`, 42,597 B.
  2. **appH.** Insert the bytes of `payload_r2_crlf.tex` (sha1 `84ed845d...`, 9,110 B, 101 CRLF) immediately before
     the unique line `\paragraph{The interface-deformed cone operator (model classification; not closure).}`.
     Expect POST `9cc220aa4c961c1c066ee8fdd0978850ecbeb43c`, 1,441,707 B, equal to `appH-spliced-r2.tex`.
  3. **bib.** Append `\r\n` and then the bytes of `bib_payload_r2.bib` (sha1 `dec755b2...`, 325 B) at the end of
     the file. Expect POST `79a2d7dcac7824fde02fadbddb06d0afc9c9e68c`, 42,924 B, equal to `bib-spliced-r2.bib`.
  4. Run `python scripts/build_check.py`.
