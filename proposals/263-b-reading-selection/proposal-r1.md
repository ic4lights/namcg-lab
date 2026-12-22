# Proposal 263-b-reading-selection, round 1

## Result

At first order about the constant block, which is the order of ass:EE, the replica data of the transition-matrix reading of rho_D are derived to be the first-order Renyi and von Neumann data of genuine density matrices. These matrices are covariant under a symmetry of the matrix algebra. Within the stated class, that symmetry selects this value.

1. **Lemma 1 (exact, any n, any cutoff order).** Take Psi_-+ = Psi_0 + eps Psi-dot_-+. Then:
   - d R_n(tau_D) = <Psi_0|A_n|Psi-dot_-> + <Psi-dot_+|A_n|Psi_0>
   - d R_n(rho_-+) = 2 Re <Psi_0|A_n|Psi-dot_-+>

   So the transition matrix carries the mean of the two half-space states plus an explicit imaginary part. On the Euclidean section the action is real, so the imaginary part vanishes.
2. **Genuine states with the same data.** The mean is the first-order data of three genuine density matrices:
   - the superposition of Psi_- and Psi_+ (reduced);
   - the mixture (rho_- + rho_+)/2;
   - in the scalar sectors, the reduced state, prepared by either half-space, of the reflection-even part c_even of the data. Its action is reflection-invariant.

   So the pseudo-entropy issue does not arise at first order.
3. **Selection (derived within the class).** Let R be the rotation by pi of the (x1,x2) plane about a point p of the slice.
   - R is an automorphism of the Weyl algebra and of the constant block. It exchanges H_- and H_+, fixes Pi, and maps Jordan cuts to Jordan cuts.
   - Every R-covariant assignment whose first-order data are a fixed-weight affine combination of the readings has exactly the tau_D data.
   - No covariant assignment has the data of a single-half-space reading (R1/R2). These are exactly the readings that carry the item-259 order-LUV term. So the item-259 M2 obstruction does not apply to any covariant assignment in the class.
4. **Beyond first order (teeth).** tau_D need not be positive. Two Gaussian modes give negative eigenvalues and a complex pseudo-entropy at second order. So second-order positivity arguments transfer only to the covariant genuine states.

**Not established:**
- that the ass:EE vacuum is one of these states;
- covariance itself, which is a stated condition;
- any Lorentzian (past-prepared) reading, which is E-gated;
- fixed-volume tensor-block stationarity.

Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Target and status

**Problem B.** appH L2202-2205: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL."

**Original target.** From the missing step, appH L2225-2234: derive delta S_D = 0 for the allowed fixed-volume variations from the microscopic dynamics, together with the area contribution and its relation to the emergent metric.

**Completion criterion.** ch17 L704-707: B is a lemma only when ass:EE is no longer an assumption, the variations include the non-conformal tensor block, and the derivation does not invoke ass:dictionary.

**Dependencies.**
- ch17 L650-669 gives the dependency order D1 -> C -> F -> N -> B -> G.
- ch17 L671-676: A gates the DERIVED label.

**Frontier edge.** B.stationarity-transition-matrix-reading-selection (rank 10). Sources: review-259-r1 h1, review-259-r2, ledger ## 259-262.

**Classification of this package.** PROGRAMME-CONDITIONAL sub-lemma. It is not DERIVED.

**Discrepancies.** None found between ch17 and the ledger. The current critical-path set is A, B, C, D1, E, F, G-derived and N.

## Source reading

Digest + targeted reads. The digest prints DIGEST CURRENT but the tree is dirty, so the pins were re-hashed: appH a373d096..., bib 4f000883....

Read in full:
- appH L2196-3390: the Problem B entry and items 252-262.
- appH L4224-4245, rotation-covariant directions / reflection of the slice.
- appH L4246-4264, DtN data, P_ast.
- appH L4497-4516, reduced density matrix along directions that break the reflection. This passage already records the mean of the two states on radial block backgrounds via R_pi about Sigma.
- appH L4519-4552: the Dirac + reflection paragraph, and the conjugate-of-the-half-space-state paragraph, including "No reflection of the slice from the matrix algebra" and the OS reconstruction input.
- ch06 L40-175: ass:EE, def:rhoD, sec:ch6-modular.
- ch03 eq:Smatrix.
- ch17 L645-715.
- ledger ## 257-262.
- review-259 r1/r2 (h1).
- scout 20261222-0443 R4.
- frontier entry.

Not a full scan. No definition, assumption, scope statement or status passage is changed, so 3(c) is not triggered (see the gatekeeper notes).

## Research and reasoning

**Already integrated (not re-claimed).**
- At first order the mean of the two doubled states equals the transition-matrix replica: appH L3108-3111 (small balls, constant block) and L4499-4503 (wedge, radial block, via R_pi about Sigma).
- No reflection of the slice is induced by a matrix-algebra symmetry (L4537). The OS selection of P_ast is an input (L4547).

**New.**

(1) **Lemma 1.** In finite dimensions put tau = Tr_B|Psi_-><Psi_+|/<Psi_+|Psi_->. Then:
- d tau = Tr_B(|Psi-dot_-><Psi_0| + |Psi_0><Psi-dot_+|) - (<Psi_0|Psi-dot_-> + <Psi-dot_+|Psi_0>) rho_0
- d rho_-+ = Tr_B(|Psi-dot_-+><Psi_0| + h.c.) - 2 Re<Psi_0|Psi-dot_-+> rho_0
- d ln Tr tau^n = n Tr(rho_0^{n-1} d tau)/Tr rho_0^n, which gives the A_n formula.

Tr d tau = 0, so d S(tau) = -Tr(d tau ln rho_0), which gives A_1 = (-ln rho_0 - S_0) (x) 1. Subtracting the mean leaves i(Im<Psi_0|A|Psi-dot_-> - Im<Psi_0|A|Psi-dot_+>).

- **Reality.** The Euclidean Gaussian action is real, so in the Schroedinger field representation Psi, Psi-dot and the rho_0 kernel are real, and the imaginary part is 0.
- **Superposition.** Its first-order vector is (Psi-dot_- + Psi-dot_+)/2, so its data are the mean.
- **Mixture.** Linear in d rho, so its data are the mean.
- **Scalars.** The pairing acts trivially on the slice fields, so Psi_+[c] = Psi_-[Theta c] and Psi-dot_+[c] = Psi-dot_-[Theta c]. The average is Psi-dot_-[c_even].

Consistency with the literature:
- Mollabashi et al. PRL 126, 081601, body read: eq. (1)-(2) define the transition matrix and pseudo-entropy; eq. (12) is the first-law-like relation; the main text states the quadratic difference can have both signs "even in a two qubit example".
- Lemma 1 adds the imaginary part and the identification with genuine states.

(2) **Selection.** R = diag(-1,-1,1,1), acting on the chart (about p) and on the index.
- It is an automorphism, since M Theta M^T = Theta.
- It preserves G, and the constant-block operators are Box on every component.
- The cubic term vanishes at the constant block (appH L2729-2733).
- The proper-time limits are R-invariant whether they are constant, rho-dependent or Theta-magnitude-dependent.
- R commutes with P = diag(1,-1,1,1), P_ast and the chart reflection, all of which are diagonal.

Hence:
- F_{r,+}[c,D] = F_{r,-}[Rc,RD], by transport of the H_+ doubling to the H_- doubling.
- F_tau is invariant.
- F_{r,-} + F_{r,+} = 2F_tau, by the integrated cover isometry (Lemma 1 in the scalar sector).

For a covariant assignment F = sum w F, Omega := F - F_tau = sum (w_- - w_+)(F_{r,-} - F_tau). Then Omega[Rc,RD] = sum (w_- - w_+)(F_{r,+}[c,D] - F_tau) = -Omega[c,D], while covariance gives Omega[Rc,RD] = Omega[c,D]. Hence Omega = 0.

- Weights continuous at c = 0 enter at first order only through their zeroth-order values. Weights discontinuous at c = 0, such as sign rules, have no linear first variation and are outside ass:EE's first-order statement.
- A single-side reading has Omega = (F_- - F_+)/2. On balls about p this contains the item-259 order-LUV term, which is nonzero (appH L3101-3107). So no covariant assignment has its data.
- With the tau_D data, the order-LUV term on small balls is absent: the data are smooth across Pi (items 259-261, C_1 = 0, O(1) remainder). The LUV^2 term is unchanged (item 260: the same for every reading).

(3) **Fork analysis (directive 2026-10-15).** The selection depends on four hypotheses:

| Hypothesis | Relaxation / status |
| --- | --- |
| (a) covariance of the assignment | Holds for any assignment using no datum beyond configuration and region. Deriving it from the matrix vacuum's uniqueness is open; positive-aimed and ungated. |
| (b) fixed-weight affine class | Any linear first-order assignment built from the readings is in it. Assignments outside the reading family (e.g. MI-regularised, item 262) are not covered. The item-262 1/2 I_delta uses data smooth across Pi, so it has no order-LUV/delta^{-1} odd term either; recorded, not claimed. |
| (c) Euclidean section without normal orientation | A Lorentzian past-prepared state has a time orientation as physical datum. R continues to a time-reversing map that exchanges in- and out-states, so the argument does not apply. E-gated (h3, scout R4 caution). |
| (d) constant block, first order | Off-block R is a symmetry only of R-invariant backgrounds; radial block backgrounds have R_pi about Sigma (L4499), so the argument transfers there for the wedge. Nonconstant/rank-4 backgrounds are A-touching. Second order: tau_D is not positive (teeth), so the genuine covariant states, not tau_D, are the objects to carry to second order. |

Ranked open avenues, derivation-first:
1. Derive covariance (a) from the matrix vacuum: show the state assignment of the condensate is fixed by the measure and the region, for example by uniqueness of the vacuum of the Gaussian fluctuation measure. Positive, ungated.
2. Second order for the covariant genuine states (superposition / c_even state): which one is the ass:EE state at second order. Positive-aimed; needed only for positivity arguments.
3. Transfer of the selection to radial block backgrounds / the wedge (R_pi about Sigma already on page). Positive, short.
4. The Lorentzian past-prepared reading. E-gated (h3).
5. Bottom: the order-LUV term of single-side readings in wider classes. Same no-go, different class; not proposed.

Literature verified: arXiv:2011.09648 abstract and body (eqs. (1), (2), (12), the two-qubit sign sentence). citecheck: VERIFIED. Scout leads 2106.03118, 2209.07308 and 2210.09457 were not used and not independently verified.

## Claim classification

| Claim | Classification |
| --- | --- |
| Lemma 1, finite-dimensional, with imaginary part | Established identity |
| Use of Lemma 1 on regulated replica data | Derived within the class |
| Reality on the Euclidean section | Derived within the class (real Gaussian action) |
| Superposition / mixture carry the mean | Established |
| Scalar-sector identification with the c_even state | Derived within the class |
| Connection-sector positivity of the doubled integrals | Input (L4547, OS reconstruction) |
| R is an automorphism and a symmetry of the constant-block Gaussian operators; transport relations | Derived within the class |
| Selection (Omega = 0) | Conditional on covariance (stated condition) and on the fixed-weight class |
| No covariant assignment has single-side data | Conditional on the same (uses item-259 nonvanishing, PROGRAMME CONDITIONAL) |
| Absence of the order-LUV term for the tau_D data | Derived within the class (items 259-261) |
| Second-order non-positivity of tau_D (two-mode example) | Established (explicit Gaussian integral) |
| Identification of any of these states with the ass:EE vacuum | Unresolved |
| Lorentzian reading | Unresolved (E-gated) |
| Fixed-volume tensor-block stationarity | Unresolved |

## Proposed changes

**appH (the problem-ledger appendix)**: insert one paragraph immediately before the unique anchor line `\paragraph{The interface-deformed cone operator (model classification; not closure).}` (PRE L3386), i.e. directly after the item-262 paragraph. Pure insertion. No existing sentence is replaced. Labels used (verified): eq:Smatrix, ass:EE, ass:emergent-op, ass:lorentzian. No new label.

```latex
\paragraph{The transition-matrix reading at first order: genuine states with its replica data, and selection by the rotation that exchanges the half-spaces (derivation within the class; not closure).}
The paragraph on locality of the \(\LUV^2\) term for bounded regions of the slice defines \(\rho_D\) in three
readings, and the paragraph on the relative heat trace at the constant block finds, at first order, an order-\(\LUV\)
term on small balls for the two readings with the doubled data of one half-space that changes sign when \(H_-\) is
replaced by \(H_+\), and none for the mean of the two states or for the transition matrix of \(\Psi_-\) and
\(\Psi_+\); the paragraph on the reduced density matrix along directions that break the reflection of the slice below
records the same mean on radial block backgrounds. Which reading is the entropy of a state is not decided there.
Keep the constant block and first order about it, the Gaussian order, one loop, the bosonic sectors with \(n_D=0\),
\(\alpha=1\), the Euclidean section, the slice \(\Pi=\{x^2=0\}\) and integer \(n\) with the continuation used for the
commutative cone. With \(\Psi_\mp\) the Gaussian integrals over \(H_\mp\), as functionals of the fields on \(\Pi\),
the transition matrix is
\[
  \tau_D=\frac{\operatorname{Tr}_{\bar D}\lvert\Psi_-\rangle\langle\Psi_+\rvert}{\langle\Psi_+|\Psi_-\rangle},
\]
and its replica quantity at \(n=1\) is the pseudo-entropy of~\cite{Mollabashi2021}.

\emph{First order.} Write \(\Psi_\mp=\Psi_0+\varepsilon\dot\Psi_\mp+O(\varepsilon^2)\), with \(\Psi_0\) normalised,
\(\rho_0=\operatorname{Tr}_{\bar D}\lvert\Psi_0\rangle\langle\Psi_0\rvert\) faithful, \(\rho_\mp\) the normalised
reduced states of \(\Psi_\mp\), \(A_n=n\bigl(\rho_0^{\,n-1}/\operatorname{Tr}\rho_0^{\,n}-1\bigr)\otimes\mathbb I\) for
\(n\ge2\) and \(A_1=\bigl(-\ln\rho_0-S(\rho_0)\bigr)\otimes\mathbb I\) for the entropy. Since \(\tau_D\) has unit trace,
\(\partial_\varepsilon S(\tau_D)=-\operatorname{Tr}(\partial_\varepsilon\tau_D\ln\rho_0)\), and at \(\varepsilon=0\)
\[
  \partial_\varepsilon\mathcal R_n(\tau_D)
  =\langle\Psi_0|A_n|\dot\Psi_-\rangle+\langle\dot\Psi_+|A_n|\Psi_0\rangle,\qquad
  \partial_\varepsilon\mathcal R_n(\rho_\mp)=2\operatorname{Re}\langle\Psi_0|A_n|\dot\Psi_\mp\rangle
\]
(exact), with \(\mathcal R_n=\ln\operatorname{Tr}(\cdot)^n\) for \(n\ge2\) and \(\mathcal R_1=S\). The transition
matrix therefore carries the mean of the two states plus
\[
  \mathrm i\,\operatorname{Im}\bigl(\langle\Psi_0|A_n|\dot\Psi_-\rangle-\langle\Psi_0|A_n|\dot\Psi_+\rangle\bigr),
\]
the first-law-like relation of~\cite{Mollabashi2021} with its imaginary part. On the Euclidean section the Gaussian action
is real, so in the field representation \(\Psi_\mp\), \(\dot\Psi_\mp\) and the kernel of \(\rho_0\) are real and that
part vanishes. The mean is also the first-order data of two density matrices: the reduced state of the superposition
\((\Psi_-+\Psi_+)/\lVert\Psi_-+\Psi_+\rVert\) and the mixture \(\tfrac12(\rho_-+\rho_+)\). In the scalar sectors,
where \(P\) and the reflection of the chart act trivially on the fields at \(\Pi\), \(\dot\Psi_+\) for the data \(c\)
is \(\dot\Psi_-\) for the reflected data, so \(\tfrac12(\dot\Psi_-+\dot\Psi_+)\) is \(\dot\Psi_-\) for the part
\(c_{\mathrm{even}}\) of \(c\) even under the reflection: at first order the replica data of \(\tau_D\), at every \(n\)
and every order in the cutoff, are those of the reduced density matrix of the state prepared by either half-space for
\(c_{\mathrm{even}}\), whose action is invariant under the reflection. In the connection sector the equality with the
mean is that of the cover isometry recorded above, and that the doubled integrals are density matrices is the input
of the paragraph on the conjugate of the half-space state below.

\emph{Selection.} For \(p\in\Pi\) let \(R\) be the rotation by \(\pi\) of the \((x^1,x^2)\) plane about the plane
through \(p\) orthogonal to it, acting on the chart and on the matrix index together. It preserves \(\Theta^{12}\),
\(\Theta^{34}\) and the orientation, so, unlike the reflections of the slice excluded in the paragraph on the
conjugate of the half-space state, it is induced by an automorphism of the Weyl algebra, and it is a symmetry of the
Gaussian operators of the Yang--Mills term of Equation~\eqref{eq:Smatrix}, to which the action reduces at the
constant block. It maps \(\Pi\) to itself, exchanges \(H_-\) and \(H_+\), commutes with \(P\), \(P_\ast\) and the
reflection of the chart, and maps \(1_D(J_1,J_3,J_4)\) to \(1_{RD}(J_1,J_3,J_4)\). For a pairing \(r\) among these
three let \(F_{r,\mp}[c,D]\) be the first-order replica data of the reading doubled from \(H_\mp\) with \(r\), and
\(F_\tau[c,D]\) those of \(\tau_D\). Then
\[
  F_{r,+}[c,D]=F_{r,-}[Rc,RD],\qquad F_\tau[Rc,RD]=F_\tau[c,D],\qquad F_{r,-}+F_{r,+}=2F_\tau .
\]
Call an assignment \(c\mapsto\rho_D[c]\) covariant if the state for \((Rc,RD)\) is the image under \(R\) of the state
for \((c,D)\); this holds for every assignment that uses no datum beyond the configuration and the region, in
particular no choice of one half-space. Let a covariant assignment have first-order replica data
\(\sum_r(w_{r,-}F_{r,-}+w_{r,+}F_{r,+})\), with weights that do not depend on \(c\) and sum to \(1\). The difference
\(\Omega=\sum_r(w_{r,-}-w_{r,+})(F_{r,-}-F_\tau)\) from \(F_\tau\) obeys \(\Omega[Rc,RD]=-\Omega[c,D]\), and
covariance gives \(\Omega[Rc,RD]=\Omega[c,D]\), so \(\Omega=0\): the data are those of \(\tau_D\). A reading with the
doubled data of one half-space has \(\Omega=F_{r,-}-F_\tau\), which on a ball about \(p\) contains the order-\(\LUV\)
term recorded above and is not zero along the directions recorded there, so no covariant assignment has its data.
The superposition, the mixture and, in the scalar sectors, the state for \(c_{\mathrm{even}}\) are covariant and have
the data of \(\tau_D\). For these data the first-order variation on small balls has no term of order \(\LUV\), and its
\(\LUV^2\) term is that of the paragraph on locality of the \(\LUV^2\) term.

\emph{Beyond first order.} \(\tau_D\) need not be a positive operator. For two Gaussian modes, one in \(D\) and one
outside, with \(\Psi_+\) obtained from \(\Psi_-\) by reversing the sign of the outer mode, the kernel of \(\tau_D\) is
\(\exp\bigl(-\tfrac12s(x^2+x'^2)-bxx'\bigr)\) with \(b>0\) of second order in the coupling of the two modes, so
\(\tau_D\) has negative eigenvalues and a non-real pseudo-entropy. The difference between the pseudo-entropy and the
mean is of second order and its sign is not fixed in general~\cite{Mollabashi2021}. Arguments that use positivity
beyond first order, such as the nonnegativity of the relative entropy in the paragraph on stationarity of the tensor
block, apply to the covariant density matrices above and not to \(\tau_D\). The first-order identities and the
covariance relations were checked on a two-dimensional Euclidean lattice for a real scalar with data without
reflection symmetry, and the first-order formula, with its imaginary part, on random finite-dimensional states.

These statements are for the constant block and first order about it, the Gaussian order, one loop, the bosonic
sectors with \(n_D=0\), \(\alpha=1\), the Euclidean section, the slice \(x^2=0\) and the three readings; the formula
of the first order is exact for finite-dimensional regularisations and is used for the replica data. Covariance is a
condition on the assignment, not derived from Equation~\eqref{eq:Smatrix}, and the selection is among assignments
whose first-order data are combinations of the readings with fixed weights. It uses that the Euclidean section
carries no orientation of the normal of \(\Pi\); a state prepared by the data of the past of \(\Pi\) in a reading
under Assumption~\ref{ass:lorentzian} is not covered and belongs to Problem~E. The region is a region of the joint
spectrum of the \(J_\mu\), and its identification with a diamond of Assumption~\ref{ass:EE}, like that of \(G\)
with the emergent metric, uses Assumption~\ref{ass:emergent-op}. These statements do not show that the vacuum of
Assumption~\ref{ass:EE} is one of the states above, do not remove the order-\(\LUV\) term from the readings with the
doubled data of one half-space, do not treat second order, Dirac fields, nonconstant backgrounds, Moyal corrections or
the proper-time limits, and do not establish fixed-volume stationarity of the tensor block or derive
Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.

```

The block above is `payload_src_r1.tex` (LF; sha1 93305db62dc750e870ef8ab0d1e7512d3d7fbae0). The generator converts it to CRLF as `payload_r1_crlf.tex` (sha1 35b4ba38d8f8f8b0ace76888180dcb670c274c05, 8,640 B, 91 CRLF).

**Bibliography (separate payload).** `bib-insert-r1-crlf.bib` (sha1 7f62faa3e74343ba4a0eeb8daf5fa2362379b856) is appended after a CRLF:

```bibtex
@article{Mollabashi2021,
  author  = {Mollabashi, Ali and Shiba, Noburo and Takayanagi, Tadashi and Tamaoka, Kotaro and Wei, Zixia},
  title   = {Pseudo Entropy in Free Quantum Field Theories},
  journal = {Physical Review Letters},
  volume  = {126},
  pages   = {081601},
  year    = {2021},
  doi     = {10.1103/PhysRevLett.126.081601},
  eprint  = {2011.09648},
  archivePrefix = {arXiv}
}
```

citecheck was run on a copy of the bib: `Mollabashi2021  VERIFIED  doi ok; arxiv ok` (`citecheck_263.out`). The work's body was read; it supports eqs. (1)-(2) (definition), eq. (12) (the first-law-like relation) and the main-text statement that the quadratic difference can have either sign "even in a two qubit example".

**Stale passages elsewhere.** None. The integrated text at appH L3108-3111 and L4499-4503 (mean = transition-matrix replica at first order) stays correct and is cited. No existing sentence changes tier.

## Verification scripts

| Script | Output file(s) | What it checks |
| --- | --- | --- |
| `verify_263_lemma.py` | `.out` | Lemma 1 for n = 2, 3, 4 and the entropy, with real and complex data; superposition and mixture; teeth: complex data give Im != 0, and the second-order difference is O(e^2) and nonzero |
| `verify_263_lattice.py` | `.out`, `_offdefault.out` | 2D Euclidean lattice, real scalar, link and mass data with no reflection symmetry. G0: mu-root Renyi formula against the block-circulant determinant. G1: tau = mean = c_even state (S and n = 2, 3, 4). G2: single-side odd part nonzero. G3: R covariance at finite e (exact). G4: a fixed-weight combination is covariant iff w = 1/2. G5: second order. G6: two-mode negative eigenvalue (teeth) |
| `gen_payload_263.py` | `gen_output_r1.txt` | Kit guards with every positive control; extra guards with XCTRL controls (backslash survival, zero decimals, cite count 3, status count, required and withdrawn wordings); paragraph-title and anchor checks; independent POST |
| `payload_kit.py cert` | `cert_263_r1_output.txt` | Out-of-repo compile certificate |

### Reproduction pack

Run from the repository root.

```
python proposals/263-b-reading-selection/verify_263_lemma.py
  -> 7 PASS, "ALL PASS"; real case |tau-mean| ~2e-10, |Im| 0; complex case |Im| ~3.0 (teeth);
     second-order ratios ~3.96, 3.93 (e^2 scaling)
python proposals/263-b-reading-selection/verify_263_lattice.py
  -> G0 rel err ~1e-15; G1 dS(tau) = mean = dS[c_even] = -0.19583382 (max err ~6e-11);
     G2 dS_- - dS_+ = +0.070967; G3 errs <= 1e-15; G4 covariant only at w = 0.50;
     G5 ratios ~4.02, 4.04; G6 B = -0.068056, mu = -0.027642, S complex; ALL PASS
python proposals/263-b-reading-selection/verify_263_lattice.py --L 9 --T 4 --m2 0.05 --seed 7
  -> ALL PASS (dS_- - dS_+ = +0.117321)
python proposals/263-b-reading-selection/gen_payload_263.py
  -> payload guards: CLEAN; every CTRL-/BCTRL-/XCTRL- line FIRED;
     PRE  a373d096cac373a8f8bcaadccb796261187f07da 1494580 B
     INS  35b4ba38d8f8f8b0ace76888180dcb670c274c05 8640 B CRLF=91
     POST c556e8a00f5d6b31ba9961e6757fbb54a3878a35 1503220 B (recomputed by slicing: equal)
     BIB  4f0008831b07f7c1277f0dd8a5c8a44b17698ada 44044 B -> 750790b3ac8285856d8625a875338139dc0f3a64 44451 B
     labels/Status/Priority/Completion 17/11/11/11 unchanged; anchor PRE L3386 -> POST L3477
python scripts/payload_kit.py cert <scratch-outside-repo> <appH>=proposals/263-b-reading-selection/appH-spliced-r1.tex <bib>=proposals/263-b-reading-selection/namcg-spliced-r1.bib --probe "The transition-matrix reading at first order"
  -> rc=[0,0,0,0]; undefined 0; multiply defined 0; bibtex warnings 0;
     Overfull total 0 (>2pt 0); 619 pages; probe 1; diff --check control FIRED; CERT PASS
```

In the cert command, `<appH>` and `<bib>` stand for the repository paths of the appendix and the bibliography. They are spelled out in `cert_263_r1_output.txt`.

**Counterexample teeth.**
- With complex preparing data, the transition matrix leaves the mean at first order. This shows the reality step is load-bearing.
- With w != 1/2, the assignment is not covariant.
- With the two-mode kernel (b > 0 in the "-b x x'" convention), tau_D has negative eigenvalues.
- At second order the difference is nonzero.
- Gatekeeper off-default suggestion: vary `--L`, `--T`, `--m2`, `--seed`, and change the region D inside the script.

## Decisions Taken

- **Route.** A positive selection by a symmetry of the matrix algebra, plus an identification with genuine states. I rejected two alternatives:
  - an OS reflection-positivity route for the perturbed measure, because appH L4537 already excludes a reflection of the slice induced by the matrix algebra and positivity is an input at L4547;
  - a second-order pseudo-entropy sign route, which rests only on a published conjecture and is not needed for the first-order ass:EE.
- **Notation.** I used `R` locally (a rotation about a point of the slice), not R_pi, to avoid a clash with R_pi about Sigma at L4499. I used Psi-dot for the first-order vectors, not eta, which the text uses for a metric at L2499.
- **Citation.** I cite Mollabashi2021 only; its body was verified. I did not cite Nakata et al. (arXiv:2005.13801), which exists but is unnecessary.
- **Numerics.** The payload quotes no numbers; the lattice and finite-dimensional checks are stated qualitatively.

## Milestone assessment

Routine (none), in my view. This is a derived selection sub-lemma under a stated covariance condition; it closes no missing step.

The gatekeeper may consider whether "no R-covariant assignment has single-half-space data" is an M2 no-go. In my view it is not: it narrows the existing item-259 M2 class rather than ruling out a route the manuscript keeps open.

## Status-label recommendation

None. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. The critical-path set A, B, C, D1, E, F, G-derived and N is unchanged.

## Author decision needed

None. Optional, for the fundamentality agent only, not proposed as text: ass:EE could name the covariance of the state assignment explicitly. That would be STRUCTURAL and would change ass:EE, so it is not done here.

## Remaining open step

What is still needed to close the original target:
- derive covariance (or uniqueness) of the vacuum assignment from the matrix measure;
- identify the ass:EE vacuum with a covariant state (the E-gated Lorentzian reading);
- the proper-time limits (H_Lambda), F/N-gated;
- extend beyond the constant block, which needs the Jordan cut off the block and is A-touching;
- the s^0 terms and second order;
- fixed-volume stationarity of the non-conformal tensor block itself without ass:dictionary.

## Special instructions for the gatekeeper

Scope limits:
- Covariance is a condition, not derived.
- The selection is only among fixed-weight combinations of the readings.
- The Euclidean section is assumed; the Lorentzian past-prepared reading is not covered.
- Connection-sector positivity is the L4547 input.

Must not be asserted:
- that the matrix theory derives the ass:EE state;
- that pseudo-entropy equals the vN entropy beyond first order;
- any stationarity of the tensor block.

Re-check:
- Lemma 1, including the imaginary part and its vanishing for real data.
- R is an automorphism (M Theta M^T = Theta), commutes with P / P_ast / the chart reflection, and is a symmetry of the constant-block operators (cubic term zero at the block, appH L2729-2733).
- The transport F_{r,+}[c,D] = F_{r,-}[Rc,RD].
- The two-mode kernel sign: b = beta^2/(2d) > 0, s = a - beta^2/(2d).
- The paragraphs referred to as "below" (L4497, L4534) and "above" (L2236, L2806, L3015).
- 3(c): the paragraph cites ass:EE and ass:lorentzian but changes no definition, assumption, scope statement or status passage, so I believe 3(c) is not triggered.
