# Proposal 263-b-reading-selection, round 2

## Result

Round 2 applies review-r1 findings F1-F4 verbatim; F5 is recorded only. The mathematics of r1 is unchanged except where F1 narrowed it. The established content now reads as follows.

1. **Lemma 1 (exact for finite-dimensional regularisations).** At first order the replica data (any n, and the entropy) of the transition matrix tau_D equal the mean of the two half-space states plus i Im(<Psi_0|A_n|Psi-dot_-> - <Psi_0|A_n|Psi-dot_+>). On the Euclidean section the action is real, so the imaginary part vanishes.
2. **Genuine states.** The mean is the first-order data of three density matrices: the superposition, the mixture, and, in the scalar sectors, the state for the reflection-even data c_even.
3. **Selection (PROGRAMME CONDITIONAL; narrowed per F1).** R, the rotation by pi of the (x1,x2) plane about p in Pi, is a matrix-algebra automorphism and a symmetry of the constant block. Every R-covariant assignment whose first-order data combine the readings with **weights that depend neither on c nor on D** has the tau_D data (Omega = 0). For weights that depend on D, the same conclusion holds only on R-symmetric regions (RD = D), such as balls about p. On non-symmetric D, D-dependent covariant rules with single-side data exist; this is the gatekeeper's counterexample, H_- for D and H_+ for RD.
4. **Exclusion of the single-side data.** On balls about p, with the constant proper-time limits of item 259, the single-side readings carry the item-259 order-LUV term. So no covariant assignment in the class has their data. This holds for both c,D-independent weights and D-dependent weights, because balls satisfy RD = D.
5. **Beyond first order (reworded per F4).** tau_D is **not shown** to be positive. A transition matrix of this kind **need not be** positive: in the two-mode Gaussian toy its kernel exp(-(1/2)q(x^2+x'^2) - b x x') with b>0 has negative eigenvalues. This toy says nothing directly about the field-theory tau_D.

**Not established:**
- covariance itself, which remains a condition;
- that the ass:EE vacuum is one of these states;
- the Lorentzian past-prepared reading (E-gated);
- second order;
- fixed-volume stationarity of the tensor block.

Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Target and status

There is no change from r1.

**Problem B.** appH L2202: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL."

**Missing step** (appH L2225-2234): derive delta S_D = 0 for fixed-volume variations from the microscopic dynamics.

**Completion criterion** (ch17 L704-707):
- ass:EE is no longer an assumption;
- the variations include the non-conformal tensor block;
- the derivation does not use ass:dictionary.

**Dependencies.** The order is D1 -> C -> F -> N -> B -> G, and A gates DERIVED.

**Classification of this package.** PROGRAMME-CONDITIONAL sub-lemma. No discrepancy was found between ch17 and the ledger. The critical-path set is A, B, C, D1, E, F, G-derived and N.

## Source reading

Digest + targeted reads, not a full scan. The pins were re-hashed at r2 and are unchanged:
- appH a373d096cac373a8f8bcaadccb796261187f07da, 1,494,580 B;
- bib 4f0008831b07f7c1277f0dd8a5c8a44b17698ada, 44,044 B.

In addition to the r1 reads (see proposal-r1.md), I read review-r1.md in full. The anchor still occurs once (PRE L3386). Scan trigger 3(c) still does not apply: this is a pure insertion that changes no definition, assumption, scope statement or status passage.

## Research and reasoning

### Response to findings

**F1 (major).** Accepted; the counterexample is correct.

- My r1 argument used w_{r,-+} as constants on the orbit {(c,D), (Rc,RD)}. The covariance step compares Omega at (Rc,RD) with Omega at (c,D) using the *same* weights. If w depends on D and RD != D, the weights at the two points can differ, and Omega[Rc,RD] = -Omega[c,D] fails.
- Example: the rule "H_- for D, H_+ for RD" with RD != D is covariant and has single-side data.
- The argument is valid in either of two cases:
  - (i) the weights are independent of both c and D; or
  - (ii) RD = D, so the orbit is {(c,D), (Rc,D)}. Then D-dependent weights are the same at both points, and c-independence suffices.
- Balls about p satisfy RD = D, because R fixes p and preserves the joint-spectrum distance (it acts as -1 on J_1 - p^1 and J_2 - p^2 and fixes J_3, J_4). So the single-side exclusion, which is stated on balls about p, survives under both clauses.
- Both review snippets are applied verbatim.

**F2 (minor).** Accepted. "Uses no datum beyond the configuration and the region" does not imply covariance; R-invariance of the defining rule does. The reworded clause, "defined by a rule invariant under R, and fails for a fixed choice of one half-space", is applied verbatim. The domain is also corrected to (c,D) -> rho_D[c].

**F3 (minor).** Accepted. The item-259 order-LUV term is computed with constant proper-time limits, and the qualifier is inserted verbatim. The scope sentence's "do not treat ... the proper-time limits" stays as it is and is consistent with the qualifier.

**F4 (minor).** Accepted.
- The two-mode toy shows that a transition matrix *of this kind* need not be positive. It does not show that the field-theory tau_D is non-positive.
- The kernel coefficient is renamed from s to q, to avoid the proper-time s.
- "The kernel of tau_D" becomes "the kernel of the transition matrix".
- The snippet is applied verbatim with a literal `b>0`, which the generator checks.
- The kernel algebra is unchanged: q = a - beta^2/(2d), b = beta^2/(2d) > 0. The gatekeeper re-derived it.

**F5 (record only).**
- Ghost sector: the first-order data equality rests on the cover isometry, not on Lemma 1. The existing payload wording ("In the connection sector the equality with the mean is that of the cover isometry recorded above") stays, and no payload text is changed for it.
- b<0 in the JOURNAL versus b>0 in the payload is a sign convention (+Bxx' versus -bxx'). The two are consistent.

**Teeth for the F1 restriction.** verify_263_lattice.py G4 already shows that a fixed-weight combination is covariant only at w = 1/2. The F1 counterexample, a D-dependent rule on RD != D, was reproduced by the gatekeeper: -0.095643 on both sides against F_tau = -0.097997. That counterexample shows the D-independence hypothesis is load-bearing. I have not added a new numerical script: the r2 change is a hypothesis restriction, not new mathematics, and the r1 verification outputs (ALL PASS) are unchanged.

### Fork analysis (updated from r1)

| Hypothesis | Relaxation / status |
| --- | --- |
| (a) covariance | A condition. It holds for rules invariant under R. Deriving it from the matrix measure is open: positive and ungated. |
| (b) fixed weights independent of c and D | D-dependent weights are covered only on RD = D (balls about p). On non-symmetric D, covariant D-dependent rules with single-side data exist (F1). |
| (c) Euclidean section | The Lorentzian past-prepared reading is E-gated (h3). |
| (d) constant block, first order | Radial block / wedge via R_pi about Sigma (L4499) is short. Beyond first order, tau_D is not shown to be positive, so positivity arguments go through the covariant genuine states. |

### Ranked open avenues

Derivation-first, following the review ranking:
1. Derive covariance or uniqueness of the vacuum assignment from the matrix measure. This is positive and ungated; the Euclidean cut of the full measure already gives the tau_D data.
2. Transfer the selection to radial block backgrounds and the wedge, using R_pi about Sigma. This is short.
3. Find which covariant genuine state is the ass:EE state at second order.
4. Classify covariant c- or D-dependent rules on non-symmetric D. This is low priority, because balls are R-symmetric.
5. The Lorentzian past-prepared reading (E-gated).

Bottom: single-side order-LUV terms in wider classes. This would be the same no-go in another class, and is not proposed.

### Literature

There is no change. Mollabashi2021 is reused unchanged: the bib insert is 7f62faa3..., the body was read in r1 and re-confirmed by the gatekeeper, and citecheck at r2 gives VERIFIED. Scout leads 2106.03118, 2209.07308 and 2210.09457 are not cited and not independently verified.

## r1 -> r2 diff table

| # | r1 text (payload) | r2 text | Finding |
| --- | --- | --- | --- |
| 1 | `Call an assignment \(c\mapsto\rho_D[c]\) covariant ...` | `Call an assignment \((c,D)\mapsto\rho_D[c]\) covariant ...` | F1 (domain), F2 |
| 2 | `this holds for every assignment that uses no datum beyond the configuration and the region, in particular no choice of one half-space.` | `this holds for every assignment defined by a rule invariant under \(R\), and fails for a fixed choice of one half-space.` | F2 |
| 3 | `with weights that do not depend on \(c\) and sum to \(1\).` | `with weights that depend neither on \(c\) nor on \(D\) and sum to \(1\).` | F1 |
| 4 | (none) | `For weights that depend on \(D\) the same argument applies to regions with \(RD=D\), such as balls about \(p\).` (after "the data are those of \(\tau_D\).") | F1 |
| 5 | `which on a ball about \(p\) contains the order-\(\LUV\) term recorded above` | `which on a ball about \(p\), with the constant proper-time limits used there, contains the order-\(\LUV\) term recorded above` | F3 |
| 6 | `\(\tau_D\) need not be a positive operator.` | `\(\tau_D\) is not shown to be a positive operator, and a transition matrix of this kind need not be one.` | F4 |
| 7 | `the kernel of \(\tau_D\) is \(\exp\bigl(-\tfrac12s(x^2+x'^2)-bxx'\bigr)\)` | `the kernel of the transition matrix is \(\exp\bigl(-\tfrac12q(x^2+x'^2)-bxx'\bigr)\)` | F4 (rename s -> q) |
| 8 | `so \(\tau_D\) has negative eigenvalues` | `so it has negative eigenvalues` | F4 |
| 9 | line reflow around rows 1-8 only | reflow | none. No other byte changed: `diff payload_src_r1.tex payload_src_r2.tex` gives hunks at r1 lines 56-59, 61-63 and 68-71 only |
| - | proposal md claim wording | Result items 3 and 4, the claim table and the gatekeeper notes are restricted to c- and D-independent weights, with D-dependent weights only on R-symmetric regions | F1 |
| - | bib insert | unchanged (7f62faa3...); bib POST unchanged (750790b3...) | - |

## Claim classification

| Claim | Classification |
| --- | --- |
| Lemma 1, finite-dimensional, with imaginary part | Established identity |
| Use of Lemma 1 on regulated replica data | Derived within the class |
| Reality on the Euclidean section | Derived within the class |
| Superposition / mixture carry the mean | Established |
| Scalar-sector c_even identification | Derived within the class |
| Connection-sector density-matrix status | Input (L4547, OS reconstruction) |
| Ghost-sector first-order equality | Via the cover isometry, not Lemma 1 (F5) |
| R automorphism and constant-block symmetry; transport relations | Derived within the class |
| Selection Omega = 0 for covariant assignments with weights independent of c and D | Conditional on covariance (stated condition) |
| Selection for D-dependent weights | Conditional, and only on regions with RD = D (balls about p) |
| D-dependent covariant rules with single-side data on RD != D | Established counterexample (gatekeeper, F1). It shows the restriction is necessary |
| No covariant assignment has single-side data on balls about p | Conditional on covariance and on item 259's term with constant proper-time limits (PROGRAMME CONDITIONAL) |
| Absence of the order-LUV term for the tau_D data | Derived within the class (items 259-261) |
| Positivity of the field-theory tau_D beyond first order | Unresolved (not shown) |
| Non-positivity of a two-mode transition matrix of this kind | Established (explicit Gaussian kernel, b > 0) |
| ass:EE vacuum among these states; Lorentzian reading; tensor-block stationarity | Unresolved |

## Proposed changes

**appH (the problem-ledger appendix).** Insert one paragraph immediately before the unique anchor line `\paragraph{The interface-deformed cone operator (model classification; not closure).}` (PRE L3386). This is a pure insertion with no replaced text. The labels used are eq:Smatrix, ass:EE, ass:emergent-op and ass:lorentzian; all were verified and no new label is added.

The block below is `payload_src_r2.tex` (LF). It is generated by `make_src_r2.py` from `payload_src_r1.tex` by applying the four review-r1 snippets, and the generator converts it to CRLF.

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
Call an assignment \((c,D)\mapsto\rho_D[c]\) covariant if the state for \((Rc,RD)\) is the image under \(R\) of the
state for \((c,D)\); this holds for every assignment defined by a rule invariant under \(R\), and fails for a fixed
choice of one half-space. Let a covariant assignment have first-order replica data
\(\sum_r(w_{r,-}F_{r,-}+w_{r,+}F_{r,+})\), with weights that depend neither on \(c\) nor on \(D\) and sum to \(1\).
The difference
\(\Omega=\sum_r(w_{r,-}-w_{r,+})(F_{r,-}-F_\tau)\) from \(F_\tau\) obeys \(\Omega[Rc,RD]=-\Omega[c,D]\), and
covariance gives \(\Omega[Rc,RD]=\Omega[c,D]\), so \(\Omega=0\): the data are those of \(\tau_D\).
For weights that depend on \(D\) the same argument applies to regions with \(RD=D\), such as balls about \(p\).
A reading with the doubled data of one half-space has \(\Omega=F_{r,-}-F_\tau\),
which on a ball about \(p\), with the constant proper-time limits used there, contains the order-\(\LUV\) term recorded above
and is not zero along the directions recorded there, so no covariant assignment has its data.
The superposition, the mixture and, in the scalar sectors, the state for \(c_{\mathrm{even}}\) are covariant and have
the data of \(\tau_D\). For these data the first-order variation on small balls has no term of order \(\LUV\), and its
\(\LUV^2\) term is that of the paragraph on locality of the \(\LUV^2\) term.

\emph{Beyond first order.} \(\tau_D\) is not shown to be a positive operator, and a transition matrix of this kind
need not be one. For two Gaussian modes, one in \(D\) and one outside, with \(\Psi_+\) obtained from \(\Psi_-\) by
reversing the sign of the outer mode, the kernel of the transition matrix is
\(\exp\bigl(-\tfrac12q(x^2+x'^2)-bxx'\bigr)\) with \(b>0\) of second order in the coupling of the two modes, so it
has negative eigenvalues and a non-real pseudo-entropy. The difference between the pseudo-entropy and the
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

`payload_src_r2.tex`: sha1 66094c1d112dc752973b717d93a08880bef9a1fa, 8,779 B (LF). After CRLF conversion it becomes `payload_r2_crlf.tex`: sha1 797b958899caf60f7df3cf4b5e3595a1bbd65807, 8,874 B, 95 CRLF, 0 bare LF, ASCII, no BOM.

**Bibliography (separate payload, unchanged from r1).** Append `bib-insert-r1-crlf.bib` (sha1 7f62faa3e74343ba4a0eeb8daf5fa2362379b856, 405 B) after a CRLF:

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

citecheck on the r2 spliced bib gives `Mollabashi2021  VERIFIED  doi ok; arxiv ok` (`citecheck_263_r2.out`).

**Stale passages elsewhere.** None. appH L3101-3111, L4235, L4497-4503 and L4547 stay true and definitional.

## Verification scripts

r1 artifacts are kept unchanged. New r2 files:

| File | Purpose |
| --- | --- |
| `make_src_r2.py` -> `make_src_r2.out`, `payload_src_r2.tex` | Applies the review snippets. Each old span must occur exactly once. Asserts that 4/4 snippets are present verbatim (whitespace-normalised) and that `b>0` is literal. |
| `gen_payload_263_r2.py` -> `gen_output_r2.txt`, `payload_r2_crlf.tex`, `appH-spliced-r2.tex`, `namcg-spliced-r2.bib` | Pins PRE. Quote-check of every fenced `latex` snippet of review-r1.md against the source (4/4), with a QCTRL positive control. All kit guards with CTRL controls, bib guards with BCTRL controls, and extra guards with XCTRL controls (backslash survival, decimals, forbidden words, env/display balance, doubled backslash, status count, label text, NEED list updated for r2 wording, withdrawn list extended with the r1 wording, the new `ws-withdrawn-r1` control re-injecting `\tfrac12s(`, cite count 3). Independent POST by slicing. |
| `post_check_r2.out` | A separate inline recomputation, not the generator, of INS, appH POST and bib POST against the spliced files. |
| `cert_263_r2_output.txt` | Out-of-repo compile certificate with both spliced files. |
| `citecheck_263_r2.out` | citecheck on the r2 spliced bib. |
| `verify_263_lemma.py`, `verify_263_lattice.py` (+ `.out`) | Unchanged from r1 and still ALL PASS. r2 changes no mathematics that they check. |

### Reproduction pack

Run from the repository root.

```
python proposals/263-b-reading-selection/make_src_r2.py
  -> applied F1+F2 / F1-sentence+F3 / F4; snippets present 4/4;
     payload_src_r2.tex sha1 66094c1d112dc752973b717d93a08880bef9a1fa 8779 B
python proposals/263-b-reading-selection/gen_payload_263_r2.py
  -> quote-check: 4/4 review-r1 latex snippets present; QCTRL-FIRED snippet-missing
     bib guards CLEAN, 6 BCTRL-FIRED; payload guards: CLEAN, 23 CTRL-FIRED (incl. escape-tail, double-backslash-cmd)
     extra guards: CLEAN; 12 XCTRL-FIRED (backslash-survival, ..., ws-withdrawn, ws-withdrawn-r1, cite-count)
     PRE  a373d096cac373a8f8bcaadccb796261187f07da 1494580 B
     INS  797b958899caf60f7df3cf4b5e3595a1bbd65807 8874 B CRLF=95
     POST f06410d59e7a2ee322bcc07f466f1604a77b7076 1503454 B (recomputed by slicing: equal)
     BIB  4f0008831b07f7c1277f0dd8a5c8a44b17698ada 44044 B -> 750790b3ac8285856d8625a875338139dc0f3a64 44451 B
     labels/Status/Priority/Completion 17/11/11/11 unchanged; anchor PRE L3386 -> POST L3481; payload POST L3386-3480
python scripts/citecheck.py proposals/263-b-reading-selection/namcg-spliced-r2.bib Mollabashi2021
  -> Mollabashi2021  VERIFIED  doi ok; arxiv ok
python scripts/payload_kit.py cert <scratch-outside-repo> <appH>=proposals/263-b-reading-selection/appH-spliced-r2.tex <bib>=proposals/263-b-reading-selection/namcg-spliced-r2.bib --probe "The transition-matrix reading at first order"
  -> f06410d5... (1503454 B), 750790b3... (44451 B); rc=[0,0,0,0]; undefined 0; multiply defined 0;
     bibtex warnings 0; Overfull total 0 (>2pt 0, max 0.000pt); 619 pages; probe 1;
     diff --check control FIRED; scratch removed; CERT PASS
python proposals/263-b-reading-selection/verify_263_lemma.py        -> ALL PASS (unchanged from r1)
python proposals/263-b-reading-selection/verify_263_lattice.py      -> ALL PASS (unchanged from r1)
```

In the cert command, `<appH>` and `<bib>` are the repository paths of the appendix and the bibliography, as spelled out in `cert_263_r2_output.txt`.

Independent recomputation (`post_check_r2.out`):

| Object | sha1 | Size | Note |
| --- | --- | --- | --- |
| INS | 797b958899caf60f7df3cf4b5e3595a1bbd65807 | 8874 B | CRLF 95, bare LF 0 |
| appH POST | f06410d59e7a2ee322bcc07f466f1604a77b7076 | 1503454 B | = PRE + INS (1494580 + 8874) |
| bib POST | 750790b3ac8285856d8625a875338139dc0f3a64 | 44451 B | = 44044 + 2 + 405 |

## Decisions Taken

- **F1 restriction.** I adopted the gatekeeper's two-clause form: c- and D-independent weights in general, and D-dependent weights only on RD = D.
  - I rejected restricting the whole selection to R-symmetric regions only. That would drop the valid general clause.
  - I rejected a classification of covariant D-dependent rules. That is open avenue 4, and it has low value for B because the item-259 term is on balls.
- **All snippets verbatim.** None was found wrong.
  - The F3 qualifier makes one source line longer (about 125 characters). This has no typeset effect: the certificate shows 0 Overfull.
  - The scope sentence "combinations of the readings with fixed weights" is kept. It is still true, and the F1 sentence now specifies the class. The review asked that nothing else be changed.
- **No new numerics.** The F1 counterexample is the gatekeeper's, reproduced in review-r1. The r1 G4 teeth remain.

## Milestone assessment

Routine, with no milestone. This matches the review-r1 judgement: M1 no, M2 no, M3 no, no breakthrough.

## Status-label recommendation

None. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. The critical-path set A, B, C, D1, E, F, G-derived and N is unchanged.

## Author decision needed

None.

## Remaining open step

There is no change from r1, plus the F1 avenue. What is still needed:
- derive covariance or uniqueness of the vacuum assignment from the matrix measure;
- identify the ass:EE vacuum with a covariant state;
- the proper-time limits (F/N-gated);
- extend beyond the constant block (A-touching);
- second order;
- the Lorentzian reading (E-gated);
- fixed-volume stationarity of the non-conformal tensor block without ass:dictionary.

Low priority: covariant D-dependent rules on regions with RD != D.

## Special instructions for the gatekeeper

Re-check the following:
- The four snippets are verbatim (generator quote-check against review-r1.md).
- The diff from r1 is confined to the hunks at r1 lines 56-59, 61-63 and 68-71 of the source.
- `b>0` is literal.
- s is renamed to q.
- INS, POST and cert are as listed.

Must not be asserted:
- selection for D-dependent weights on regions with RD != D;
- non-positivity of the field-theory tau_D;
- derivation of covariance;
- any stationarity of the tensor block.

The bib insert and bib POST are byte-identical to r1.
