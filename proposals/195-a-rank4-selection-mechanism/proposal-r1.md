# Proposal 195-a-rank4-selection-mechanism, round 1

## Result

The **interacting-action mechanism is derived**. Expanding the kinetic term of
Equation~\eqref{eq:Smatrix} (\(C_{\mu\nu\lambda}=0\), no matter) about the rank-4
background \(X_k\), the third-order term is
\(S_3=-\tfrac{1}{2g_{\mathrm{YM}}^2}\sum_{\mu\nu}w_\mu w_\nu\operatorname{Tr}(\mathsf k_{\mu\nu}^{(1)}\mathsf k_{\mu\nu}^{(2)})\)
(its second-order part is the recorded \(S_2\); verified against it to \(3\times10^{-13}\)).
On the \((2,3)\) fluctuation sector a family member with kernel multiplier
\(\varphi(\mathsf q)\) acts by \(\varphi\)-multiplication, which commutes with the
multiplication adjoints, so the third-order defect is the exact functional
\[
S_3[\varphi\mathsf a]-S_3[\mathsf a]=-\frac{w_2w_3}{g_{\mathrm{YM}}^2}\operatorname{Tr}\bigl(\varphi\,\mathsf k_{23}^{(1)}\,\Delta\bigr),
\]
with \(\Delta\) the commutator-defect operator built from the cocycle
\(D=\varphi(\mathsf q_1)\varphi(\mathsf q_2)-\varphi(\mathsf q_3)\),
\(\mathsf q_3=\mathsf q_1\mathsf q_2/(1+\mathsf q_1+\mathsf q_2)\) (direct vs derived:
relative difference \(3.25\times10^{-16}\)). Consequences, all verified:

1. **Lifted family preserves the cubic term:** the defect functional vanishes identically
   for the lifted family (defect \(\sim4.5\times10^{-16}\) on the grid), and the flow lies
   in the lifted family. (The package does **not** claim invariance of the full action to
   all orders by conjugation: the flow's conjugation does not fix the background — it
   shifts \(X_0\) by \(2\ell t\), the unresolved rank-5 reading — so
   \(S_{\mathrm{kin}}[\bar X+\mathsf U\mathsf a\mathsf U^*]=S_{\mathrm{kin}}[\bar X+\mathsf a]\)
   does not follow from commutator-dependence alone; that is recorded class data, appH~L1359.)
2. **The recorded example \(\varphi=e^{\mathrm is\operatorname{Im}\mathsf q}\) and the
   bounded-phase \(\varphi=e^{\mathrm is\tanh(\operatorname{Im}\mathsf q)}\) break \(S_3\)**
   for explicit Hermitian Hilbert--Schmidt fluctuations (defects \(-0.23\) to \(-0.44\),
   converging under grid refinement); these family members are therefore not symmetries of
   the kinetic term.
3. **The multiplication one-parameter subgroups all of whose members are lifted are exactly
   those with generator \(\mathsf L=c\ln(|\mathsf q|/|1+\mathsf q|)=-\tfrac c2\mathsf L_{\mathrm P}\)**
   (additive cocycle + the measurable-homomorphism theorem), and
   \(\{c\mathsf L_{\mathrm P}>0\}=\mathfrak K_>\) for \(c>0\).

This supplies the **third mechanism** named at appH~L1615 ("the interacting action"): the
action's cubic term distinguishes the lifted family from the recorded non-lifted example,
so the requirement of a symmetry of the action is no longer discriminated only by the
quadratic data. **The selection principle is thereby given a mechanism beyond the recorded
quadratic data.** What is **not** established: the full derivation of the selection, i.e.
the uniqueness of \(\mathsf j_{\mathrm P}\) among *all* candidate one-particle spaces. The
general breaking statement (every non-lifted family member breaks \(S_3\)) and the
full-family characterization (beyond multiplication subgroups) remain open, so the head
edge is **partially advanced, not consumed**.

## Target and status

- **Problem:** A (matrix-to-modular map). Problem-ledger appendix label
  (appH~L15-20, `sec:status-A`): *Status: OPEN. Priority: CRITICAL PATH for the
  matrix-derived label. Completion: PROGRAMME CONDITIONAL.*
- **Head edge:** `A.map.rank4-stabilizer-symmetry-derivation` (chain-4 HEAD, rank 3,
  state `attempted-open`; frontier.yaml L1940-1973). Prior attempts on this edge: item 193
  (lifting theorem, bounded sub-lemma) and item 194 (candidate-set characterization,
  bounded non-derivability), both `PARTIAL ADVANCE - NOT CONSUMED`.
- **Original target (verbatim, `closable_now_post118`):** "derive the selection principle
  (input (a), appH~L1374) from the matrix integral via a mechanism the matrix integral
  supplies BEYOND the recorded quadratic data - a regulated trace outside the trace class,
  state/defect data, or the interacting action, reduced to NAMCG's objects."
- **Input (a) (appH~L1374):** "so \(\mathsf j_{\mathrm P}\) is selected only by requiring a
  symmetry of the action that fixes the background."
- **Mechanisms sentence (appH~L1615):** a selection "would require a regulated trace
  outside the trace class, state or defect data that this background does not carry, or
  the interacting action, none of which is recorded here." Mechanism 1 (regulated trace)
  was adjudicated closed by item 192; mechanism 2 (state/defect data) is not carried by
  this background; **mechanism 3 (interacting action) is the one this package supplies.**
- **Classification:** PROGRAMME-CONDITIONAL (Problem A's completion is conditional on the
  general matrix-to-modular map, appH~L17-20). This package is a derivation-grade
  **partial advance** on the head edge; it does not close the edge and changes no label.

## Source reading

**digest + targeted reads.** The PRE pin of `chapters/appH-microscopic-proofs.tex` was
re-verified before splicing: sha1 `6690092183a92c72912270d6294d78f529c66cae`, 1,179,036 B
(= item-194's POST), anchor unique at line 1669. Targeted reads (in full): appH~L13-24
(Problem A ledger label), L1354-1377 (symmetry class, flow uniqueness, complex-structure
mechanism, \(\mathfrak h_{\mathrm{fl}}\), input (a) at L1374), L1613-1622 (mechanisms
sentence L1615, item-192 paragraph opening), L1655-1672 (item-193 closer, item-194
paragraph, Missing-step anchor). No full scan: the package is insert-only and changes no
definition, assumption, scope statement or status passage, so source-reading protocol
3(c) does not fire. No unreadable files.

## Research and reasoning

**Expansion convention (verified, Part A).** With \(K_{\mu\nu}=\bar K_{\mu\nu}+\mathsf
k^{(1)}_{\mu\nu}+\mathsf k^{(2)}_{\mu\nu}\), \(\mathsf k^{(1)}=[X_\mu,\mathsf a_\nu]+
[\mathsf a_\mu,X_\nu]\), \(\mathsf k^{(2)}=[\mathsf a_\mu,\mathsf a_\nu]\), expanding
\(-\tfrac1{4g^2}\sum w_\mu w_\nu\operatorname{Tr}(K_{\mu\nu}K_{\mu\nu})\) order by order
gives the recorded \(S_2\) (order 2), \(S_3=-\tfrac1{2g^2}\sum w w\operatorname{Tr}
(\mathsf k^{(1)}\mathsf k^{(2)})\) (order 3) and \(S_4=-\tfrac1{4g^2}\sum w w
\operatorname{Tr}(\mathsf k^{(2)}\mathsf k^{(2)})\) (order 4). A finite-dimensional
5-point Vandermonde fit reproduces all three coefficients (A1-A3, diff \(\le5\times10^{-12}\));
two wrong-formula controls fire (A4a, A4b). The order-3 term of \(K^2\) is
\(\mathsf k^{(1)}\mathsf k^{(2)}+\mathsf k^{(2)}\mathsf k^{(1)}\), which is the source of
the factor \(\tfrac12\).

**(2,3)-sector reduction.** For \(\mathsf a_0=\mathsf a_1=0\), \(\mathsf k^{(2)}_{\mu\nu}=0\)
for every pair involving index 0 or 1, so only the \((2,3)\) pair contributes and
\(S_3=-\tfrac{w_2w_3}{g^2}\operatorname{Tr}(\mathsf k^{(1)}_{23}[\mathsf a_2,\mathsf a_3])\)
with \(\mathsf k^{(1)}_{23}(\zeta,\eta)=\ell[(\zeta_2-\eta_2)\mathsf a_2(\zeta,\eta)-
(\zeta_1-\eta_1)\mathsf a_3(\zeta,\eta)]\).

**Family action and defect.** A family member acts on kernels by \(\varphi(\mathsf q)\)-
multiplication. Since \(\mathsf q\) is jointly degree-0 homogeneous and rotation-invariant,
\(\varphi\)-multiplication commutes with the adjoint actions \(\operatorname{ad}_{\bar X_\mu}\)
and with the multiplication adjoints \([X_2,\cdot\,],[X_3,\cdot\,]\), so
\(\mathsf k^{(1)}_{23}(\varphi\mathsf a)=\varphi\,\mathsf k^{(1)}_{23}(\mathsf a)\)
pointwise (B5a, deviation 0). The family condition \(\varphi(\mathsf q)=\overline{\varphi(-1-\mathsf q)}\)
gives the trace cancellation \(\operatorname{Tr}((\varphi\mathsf k)(\varphi\mathsf c))=
\operatorname{Tr}(\mathsf k\mathsf c)\) (B4a, \(1.63\times10^{-16}\); a non-family tooth
fires, B4b). The commutator defect \([\varphi\mathsf a_2,\varphi\mathsf a_3]-\varphi[\mathsf a_2,\mathsf a_3]\)
has kernel \(\int[\varphi(\mathsf q_1)\varphi(\mathsf q_2)-\varphi(\mathsf q_3)][\ldots]\,d^2\eta\);
the composition law \(\mathsf q_3=\mathsf q_1\mathsf q_2/(1+\mathsf q_1+\mathsf q_2)\) is
verified numerically (\(3.8\times10^{-14}\)) and symbolically (sympy `simplify -> 0`), and
with \(u=\mathsf q/(1+\mathsf q)\), \(u_3=u_1u_2\) (sympy difference 0). Substituting gives
the defect functional above; direct evaluation matches the formula to \(3.25\times10^{-16}\)
(B5b).

**Lifted family and witnesses.** If \(\varphi\) satisfies the cocycle
\(\varphi(\mathsf q_1)\varphi(\mathsf q_2)=\varphi(\mathsf q_3)\) (the lifted family,
item 193), the defect vanishes identically, so the lifted family preserves the cubic term;
the flow is the \(\alpha=2t,\ n=0\) member of this family (appH~L1363). For the two
non-lifted witnesses the defect is nonzero and converges under refinement (B6, B6d). The
package deliberately does **not** extend this to "symmetries of the full action to all
orders" via conjugation invariance: the flow's conjugation moves the background
(\(X_0\mapsto X_0+2\ell t\)), the mixed background-fluctuation terms in \(S_3\) require
the conjugating unitary to commute with \(\bar X_\mu\), and the "fixes the background"
reading is the unresolved rank-5 edge; the flow's symmetry status is recorded class data
(appH~L1359), not re-derived here.

**Classification.** For a subgroup with multiplier \(e^{\mathrm is\mathsf L}\), every member
is lifted iff \(\mathsf L\) satisfies the additive cocycle
\(\mathsf L(\mathsf q_1)+\mathsf L(\mathsf q_2)=\mathsf L(\mathsf q_3)\); via \(u_3=u_1u_2\)
this is a measurable homomorphism of the multiplicative structure, whose solutions are
\(\mathsf L=c\ln(|\mathsf q|/|1+\mathsf q|)=-\tfrac c2\mathsf L_{\mathrm P}\). The finite-grid
check (B7) confirms the cocycle for \(c\in\{-2.0,-0.5,1.0,3.7\}\) (\(|\Lambda|\sim10^{-13}\))
and that three teeth (\(\mathsf L_{\mathrm P}+\operatorname{Re}\mathsf q\), \(+|\mathsf q|\),
\(+\operatorname{Im}\mathsf q\)) fail (\(|\Lambda|\sim67\text{–}102\)). The positive-set
identity \(\{c\mathsf L_{\mathrm P}>0\}=\mathfrak K_>\) for \(c>0\) is exact (B8).

**Comparison with the original target.** The target asks for a mechanism beyond the
recorded quadratic data. The recorded functionals are blind to the family (tensor-factor
separation, item 191) and \(S_2\) is family-invariant; the cubic term is the first recorded
datum that is *not* family-invariant, and it breaks exactly the recorded non-lifted example.
This is a positive, derivation-grade supply of the named mechanism. It is **not** a
derivation of the selection's uniqueness: that needs the general breaking statement and the
full-family characterization (separate edges), so the edge is not consumed.

**Literature.** The measurable-homomorphism theorem (measurable homomorphisms of the
multiplicative group into \((\mathbb R,+)\) are \(c\ln|\cdot|\)) is a standard established
result, already invoked by the item-193 lifting theorem; it is not re-derived here and no
external citation is added. No other literature is used; nothing is marked "not
independently verified".

## Claim classification

- **Established (exact derivation, verified):** the cubic term \(S_3\) and the order 2/3/4
  expansion convention (A1-A3); the \((2,3)\)-sector reduction; the pointwise commutation
  (B5a); the trace cancellation (B4a); the composition law \(\mathsf q_3=\mathsf q_1\mathsf q_2/(1+\mathsf q_1+\mathsf q_2)\)
  and \(u_3=u_1u_2\) (B1, symbolic); the defect functional and its direct-vs-derived match
  (B5b); the vanishing of the defect for the lifted family; the positive-set identity (B8).
- **Established (finite-grid witness with convergence; the defect formula is exact):** the
  two non-lifted members \(e^{\mathrm is\operatorname{Im}\mathsf q}\), \(e^{\mathrm is\tanh(\operatorname{Im}\mathsf q)}\)
  are not symmetries of the kinetic action (B6, B6d). A numerical witness exhibits a
  counterexample fluctuation; convergence under refinement excludes a grid artifact.
- **Established (via the measurable-homomorphism theorem, as in the item-193 lifting
  theorem; finite-grid check B7 confirms instances and teeth):** the additive-cocycle
  classification, the multiplication subgroups all of whose members are lifted are exactly
  those with generator \(\mathsf L\propto\mathsf L_{\mathrm P}\).
- **Input / recorded (not re-derived):** the symmetry-class classification and the flow's
  uniqueness in the class (appH~L1359); the flow's status as a symmetry of the action
  (appH~L1359); the tensor-factor blindness of the recorded functionals (item 191); the
  lifting theorem (item 193); the candidate-set characterization (item 194).
- **Unresolved (open):** the general breaking statement (every non-lifted family member
  breaks \(S_3\)); the full-family characterization beyond multiplication subgroups (rank-6
  edge); the symmetry-class fullness (rank-4 edge); the "fixes the background" reading
  (rank-5 edge); the Missing step (algebraic-inclusion/modular-Hamiltonian identification).
- **Conjecture / mechanism (not claimed here):** that the cubic term alone selects
  \(\mathsf j_{\mathrm P}\) uniquely among all candidates, or that the lifted family is the
  full symmetry group of the action to all orders.

## Proposed changes

One file, one insert-only paragraph.

- **File:** `chapters/appH-microscopic-proofs.tex`.
- **Anchor (quoted, occurs once):** the two-line form
  `\paragraph{Missing step.}` + the line beginning
  `An error-controlled identification of the algebraic inclusion generated`
  (PRE lines 1669-1670; the single-line heading occurs 9 times and is never the anchor).
  The new paragraph is inserted immediately before this anchor, i.e. directly below the
  item-194 paragraph (PRE L1658-1667).
- **What is kept:** everything. The splice is insert-only; `POST minus payload == PRE`
  byte-exact (verified by slicing). No existing sentence is edited or removed.
- **Stale passages elsewhere:** none edited. appH~L1615 ("...or the interacting action,
  none of which is recorded here") and appH~L1663 ("...remains the stated symmetry input")
  remain accurate: the interacting-action mechanism was not among the *recorded* data and
  is now *derived* in the new paragraph below them; the selection's uniqueness is still not
  derived, so neither passage is falsified. No replacement is proposed (insert-only).
- **Payload (LF source `payload_src_r1.tex`, spliced as CRLF `INS`):**

```latex
\paragraph{The third-order term of the kinetic action, the family defect, and the invariant subgroups.}
Keep the background with its signs \(w_k\), the realization on \(\mathcal H=L^2(\mathbb R^2,\mathrm d^2\zeta)\), the unitary \(\mathcal Y\), the multiplicity space \(\mathfrak K=L^2(\mathbb C,\mathrm d^2\mathsf q)\) with \(\mathsf q=\zeta'/(\zeta-\zeta')\), the subspace \(\mathfrak K_>\) and the one-particle space \(\mathfrak h_{\mathrm{fl}}=\mathcal Y(\mathcal H\otimes\mathfrak K_>)\), the Hessian \(\mathsf D\) and the quadratic form \(S_2\) of the paragraph on quadratic fluctuations of the rank-\(4\) point, the family \(\mathcal Y(1\otimes\mathsf V)\mathcal Y^*\) and the candidate one-particle spaces \(\mathfrak h_{\mathsf L}\) of the preceding paragraph, and the kinetic term of Equation~\eqref{eq:Smatrix} with \(C_{\mu\nu\lambda}=0\) and no matter term.
Expanding the kinetic term about the background \(X_k\mapsto X_k+\mathsf a_k\), its third-order term is
\[
S_3=-\frac{1}{2g_{\mathrm{YM}}^2}\sum_{\mu\nu}w_\mu w_\nu\operatorname{Tr}\bigl(\mathsf k_{\mu\nu}^{(1)}\mathsf k_{\mu\nu}^{(2)}\bigr),\qquad \mathsf k_{\mu\nu}^{(1)}=[X_\mu,\mathsf a_\nu]+[\mathsf a_\mu,X_\nu],\quad \mathsf k_{\mu\nu}^{(2)}=[\mathsf a_\mu,\mathsf a_\nu],
\]
whose second-order part is the recorded \(S_2\); for fluctuations with \(\mathsf a_0=\mathsf a_1=0\) only the \((2,3)\) pair survives, with
\[
\mathsf k_{23}^{(1)}(\zeta,\eta)=\ell\bigl[(\zeta_2-\eta_2)\mathsf a_2(\zeta,\eta)-(\zeta_1-\eta_1)\mathsf a_3(\zeta,\eta)\bigr].
\]
A family member with multiplier \(\varphi(\mathsf q)\) acts on the kernels by \(\varphi(\mathsf q)\)-multiplication, which commutes with the multiplication adjoints \([X_2,\cdot\,]\) and \([X_3,\cdot\,]\); write \(\varphi\mathsf a\) for its action on the fluctuation.
The family condition \(\varphi(\mathsf q)=\overline{\varphi(-1-\mathsf q)}\) gives the trace cancellation
\[
\operatorname{Tr}\bigl((\varphi\mathsf k)(\varphi\mathsf c)\bigr)=\operatorname{Tr}(\mathsf k\mathsf c),
\]
and the commutator defect \([\varphi\mathsf a_2,\varphi\mathsf a_3]-\varphi[\mathsf a_2,\mathsf a_3]\) has kernel
\[
\int\bigl[\varphi(\mathsf q_1)\varphi(\mathsf q_2)-\varphi(\mathsf q_3)\bigr]\bigl[\mathsf a_2(\zeta,\eta)\mathsf a_3(\eta,\zeta')-\mathsf a_3(\zeta,\eta)\mathsf a_2(\eta,\zeta')\bigr]\,\mathrm d^2\eta,
\]
with \(\mathsf q_1=\eta/(\zeta-\eta)\), \(\mathsf q_2=\zeta'/(\eta-\zeta')\), \(\mathsf q_3=\zeta'/(\zeta-\zeta')=\mathsf q_1\mathsf q_2/(1+\mathsf q_1+\mathsf q_2)\); the third-order defect of the member is therefore
\[
S_3[\varphi\mathsf a]-S_3[\mathsf a]=-\frac{w_2w_3}{g_{\mathrm{YM}}^2}\operatorname{Tr}\bigl(\varphi\,\mathsf k_{23}^{(1)}\,\Delta\bigr),
\]
with \(\Delta\) the defect operator above.
The defect vanishes identically when \(\varphi\) satisfies the cocycle equation \(\varphi(\mathsf q_1)\varphi(\mathsf q_2)=\varphi(\mathsf q_3)\), which characterizes the lifted family; the flow lies in this lifted family.
For the recorded example \(\varphi=e^{\mathrm is\operatorname{Im}\mathsf q}\) and for \(\varphi=e^{\mathrm is\tanh(\operatorname{Im}\mathsf q)}\), with \(s\neq0\), a finite-grid computation of the defect functional gives a nonzero value for explicit Hermitian Hilbert--Schmidt fluctuations in the \((2,3)\) sector, so these members are not symmetries of the kinetic term.
For a one-parameter subgroup with multiplier \(e^{\mathrm is\mathsf L}\), every member is lifted exactly when \(\mathsf L\) satisfies the additive cocycle \(\mathsf L(\mathsf q_1)+\mathsf L(\mathsf q_2)=\mathsf L(\mathsf q_3)\); its measurable solutions are \(\mathsf L=c\ln(|\mathsf q|/|1+\mathsf q|)=-\tfrac c2\mathsf L_{\mathrm P}\) with \(c\in\mathbb R\), so the subgroups all of whose members are lifted are exactly those with generator proportional to \(\mathsf L_{\mathrm P}=2\ln(|1+\mathsf q|/|\mathsf q|)\), and \(\{c\mathsf L_{\mathrm P}>0\}=\mathfrak K_>\) for \(c>0\).
The recorded quadratic data are invariant under the whole family and the symmetry-class conjugations distinguish no candidate, while the third-order term of the kinetic action is not: it varies by the defect functional above, which vanishes for the lifted family and is nonzero for the recorded example.
The interacting action therefore supplies a mechanism beyond the recorded quadratic data, and the requirement of a symmetry of the action that fixes the background is enforced by the cubic term for the lifted family and broken for the recorded non-lifted example.
These are an exact third-order term of the kinetic action, an exact defect formula for the family action on it, an exact identification of the one-parameter subgroups all of whose members are lifted as those with generator proportional to \(\mathsf L_{\mathrm P}\), and exact symbolic and finite-grid computations with witnesses.
They do not derive the selection of \(\mathsf j_{\mathrm P}\) among all candidate one-particle spaces, prove that every non-lifted family member breaks the cubic term, prove that the stated symmetry class is the full symmetry group of the action, resolve the reading of a background fixed when the flow shifts \(X_0\) by \(2\ell t\), treat a regulated trace, the full family beyond multiplication subgroups, symbols of higher degree, identify \(-\mathrm iK_0\) or \(\mathrm d\Gamma_{\mathrm F}(k)\) with \(H_D\) of Definition~\ref{def:rhoD} or with \(U_{\mathrm{ent}}\) of Definition~\ref{def:Uent}, derive the dictionary assumption, and close nothing in Problem~A.
```

- **Pins:** PRE sha1 `6690092183a92c72912270d6294d78f529c66cae` / 1,179,036 B;
  INS (CRLF) sha1 `743975b6b062321ae69c4c32735d7047c4b06312` / 5,516 B / CRLF 32;
  POST sha1 `c16a4b42486453721c78f4398a99502c62a501ea` / 1,184,552 B. Byte delta
  POST−PRE = 5,516 = len(INS). Labels referenced (all verified to exist): `eq:Smatrix`,
  `def:rhoD`, `def:Uent`. No new `\label`, no `\cite`.

## Verification scripts

All under `proposals/195-a-rank4-selection-mechanism/`. Re-run commands and expected
invariants:

1. **`verify195_r1.py`** — `python -X utf8 proposals/195-a-rank4-selection-mechanism/verify195_r1.py`
   → final line `ALL CHECKS PASS` (37 checks). Key invariants: A1 recorded \(S_2\) =
   187.3431959078 (diff 3.00e-13); A2 \(S_3\) (diff 3.20e-12); A3 \(S_4\) (diff 4.77e-12);
   B1 composition \(3.8\times10^{-14}\) + sympy 0; B4a trace cancellation 1.63e-16;
   B5a pointwise commutation 0; B5b direct = formula = −4.427120e-01 (rel diff 3.25e-16);
   witness defects s=0.3/0.7/1.3 = −2.306e-01/−4.427e-01/−4.292e-01, tanh(0.9) = −4.118e-01,
   \(\varphi=1\): 0, lifted: −4.44e-16; B6d convergence (last-two rel change \(\le2\times10^{-2}\));
   B7a additive cocycle \(|\Lambda|\sim10^{-13}\) for four \(c\), teeth \(|\Lambda|\sim67\text{–}102\);
   B8 positive-set identity exact. Teeth/injected positive controls: A4a/A4b (wrong formulas),
   B2c (non-family \(\varphi\)), B3b/B3b2 (nonzero \(D\)), B4b (broken cancellation),
   B6b/B6c (zero-defect controls), B7b/B7c (cocycle teeth). Output: `verify195_r1_output.txt`.
2. **`make195_r1.py`** — `python -X utf8 proposals/195-a-rank4-selection-mechanism/make195_r1.py`
   → `SELFTEST PASS (23 positive controls...)`, all guards clean (including `long-inline`),
   `POST sha1 c16a4b42486453721c78f4398a99502c62a501ea 1184552 B`, `POST minus payload == PRE`.
   Generator CTRLs: escape-survival, closer-presence, status-token, label,
   anchor-uniqueness, wrong-anchor, blank-line-join, idempotence — all fire.
3. **`cert195_r1.py`** — `python -X utf8 proposals/195-a-rank4-selection-mechanism/cert195_r1.py`
   → `CERT PASS`. Out-of-repo `pdflatex; bibtex; pdflatex; pdflatex` rc=[0,0,0,0];
   undefined citations 0, undefined references 0, multiply defined 0; **Overfull hbox
   total 0, >2.0pt 0** (right-margin discipline satisfied); 531 pages; probes found
   (4 payload-unique count 1, shared closer count \(\ge2\)); `git diff --check` rc=0.
   Output: `cert195_r1_output.txt`.
4. **`splice-r1.txt`** — the pin record (PRE/INS/POST sha1 + lengths, anchor line,
   insert-only proof, kit selftest line).

Independent off-default re-derivation path (required for a positive derivation): Part A
checks the expansion convention against the recorded \(S_2\) by an independent
finite-dimensional Vandermonde fit (not the kernel grid), and Part B evaluates the defect
functional by direct kernel multiplication independently of the derived formula (B5b), with
grid-refinement convergence scans (B6d) on off-default \(s\) and two distinct witness
phases.

## Decisions Taken

- **Disjunct taken: the interacting action (mechanism 3 of appH~L1615).** Rejected
  alternatives: (i) the regulated trace — adjudicated closed by item 192 (re-attempting it
  is excluded by `closable_now_post118`); (ii) state/defect data — appH~L1615 records that
  this background does not carry it, so no derivation is available from it; (iii) avenue
  (2), the full-family characterization — ranks below a positive derivation under the
  derivation-first directive and is a separate edge (rank 6). The interacting action is the
  only named mechanism that is both available from the matrix integral (the cubic term is
  part of \eqref{eq:Smatrix}) and the top open avenue (review-194 avenue (1)).
- **Selection attributed to full-action symmetry, not family membership.** The flow is a
  lifted family member, but the selecting datum is the *action's* cubic-term invariance,
  which distinguishes lifted from non-lifted; this respects the review-192 constraint (ii)
  that a selecting symmetry must not be selected *by being a family member* (all family
  members leave \(S_2\) invariant and are blind to the quadratic data).
- **Lifted-invariance claim narrowed to the cubic term.** An earlier draft asserted the
  lifted members are symmetries of the full kinetic action "to all orders" by conjugation
  invariance. This was withdrawn: the flow's conjugation does not fix the background
  (\(X_0\mapsto X_0+2\ell t\)), the mixed terms in \(S_3\) require the conjugating unitary
  to commute with \(\bar X_\mu\), and the "fixes the background" reading is the unresolved
  rank-5 edge. The payload now claims only the verified fact (the defect vanishes for the
  lifted family) and records the flow's symmetry status as class data (appH~L1359).
- **Scope kept to multiplication subgroups.** The defect computation is for kernel
  \(\varphi\)-multiplication; the full family (self-adjoint \(G\) anti-commuting with the
  complex structure) is the rank-6 edge and is not treated. This keeps the package verifiable
  and avoids overlapping the rank-6 edge.
- **Honest non-closure.** The package does not claim the selection is derived; it claims the
  mechanism is derived and the invariant subgroups classified. The payload's closer states
  this explicitly.

## Milestone assessment

**Candidate for MILESTONE trigger 1, but not a closure — gatekeeper decides.** The package
derives (not assumes) the interacting-action selection mechanism for Problem A from the
matrix integral (the cubic term of \eqref{eq:Smatrix}), which is an important remaining
step for a Chapter-17 critical-path problem. However, it does **not** derive the selection's
uniqueness (the general breaking statement and the full-family characterization remain
open), so the head edge is partially advanced, not consumed — the same status pattern as
items 193/194 (`MILESTONE: none`). Unlike 193/194 this is a *positive* derivation of a
named mechanism rather than a bounded sub-lemma or non-derivability theorem, which is the
stronger kind of advance; whether that weighs as a trigger-1 milestone is for the gatekeeper.
No status, priority or completion-classification change is proposed (trigger 4 not fired).
No structural core change (trigger 5 not fired). No merged claim found wrong (trigger 3 not
fired).

## Status-label recommendation

None. The critical-path set is re-derived from the current sources: Chapter 17 requires
A, B, C, D1, E, F, G-derived and N at the full-GR / matrix-derived scope; the problem-ledger
appendix records Problem A as OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL (appH~L15-20).
This package changes no label. The head edge `A.map.rank4-stabilizer-symmetry-derivation`
stays `attempted-open` (a planner state call, not a manuscript label); the package is a
partial advance consistent with that state.

## Author decision needed

None. No route taken requires an author decision; the package stays within the NAMCG core
and keeps spacetime emergent (no fundamental metric or non-emergent spacetime is introduced
anywhere in the derivation).

## Remaining open step

To close the original target (derive the selection principle, i.e. the uniqueness of
\(\mathsf j_{\mathrm P}\), from a mechanism beyond the quadratic data) the following are
still needed, in order of directness:

1. **The general breaking statement:** prove that every non-lifted family member breaks the
   cubic term (the defect functional is not identically zero), equivalently that the defect
   vanishes identically iff the cocycle equation holds. This is the immediate missing step
   on the multiplication-subgroup candidate set; the two witnesses here are special cases.
2. **The full-family characterization** (edge `A.map.rank4-candidate-family-full-characterization`,
   rank 6): extend the candidate-set characterization beyond multiplication subgroups to
   \(\{\mathcal Y(\mathcal H\otimes\{G>0\}):G\text{ self-adjoint},GJ=-JG\}\).
3. **The symmetry-class fullness** (edge `A.map.rank4-symmetry-class-fullness`, rank 4), so
   the uniqueness conclusion is not class-relative.
4. **The "fixes the background" reading** (edge `A.map.rank4-fixes-background-reading`,
   rank 5), resolving the flow's shift of \(X_0\) by \(2\ell t\).

The Missing step (algebraic-inclusion/modular-Hamiltonian identification) is untouched and
gates nothing here.

## Special instructions for the gatekeeper

- **Scope limits that must not be overstated:** the package derives the *mechanism* and the
  *invariant-subgroup classification*; it does **not** derive the selection's uniqueness and
  does **not** claim full-action invariance of the lifted family to all orders. Do not
  accept any wording that reads as "the selection of \(\mathsf j_{\mathrm P}\) is derived"
  or "the lifted family are symmetries of the action to all orders". The payload's closer
  already disclaims the first; the second is disclaimed in the Research section.
- **What must be re-checked:** (i) the order-3 coefficient \(\tfrac12\) in \(S_3\) (the
  \(\mathsf k^{(1)}\mathsf k^{(2)}+\mathsf k^{(2)}\mathsf k^{(1)}\) pairing); (ii) the
  composition law \(\mathsf q_3=\mathsf q_1\mathsf q_2/(1+\mathsf q_1+\mathsf q_2)\) and the
  \(u_3=u_1u_2\) substitution; (iii) the trace cancellation and its use in the defect
  functional; (iv) the vanishing of the defect for the lifted family (algebraic: \(D=0\)
  gives \(\Delta=0\)); (v) the measurable-homomorphism step in the classification (the
  domain/measurability details follow item 193).
- **Witness status:** the two breaking witnesses are finite-grid computations. Verify the
  convergence scans (B6d) exclude a grid artifact and that the defect formula (exact) is what
  is being evaluated, not a separate approximation.
- **Constraint (ii) compliance:** confirm the selection is attributed to action symmetry, not
  family membership, so the review-192 can-consume list is respected.
- **Insert-only:** confirm `POST minus payload == PRE` (the generator slices this) and that
  no existing passage is edited.
- **Right margin:** the compile certificate reports 0 Overfull \hbox; re-run `cert195_r1.py`
  to confirm after any text change.