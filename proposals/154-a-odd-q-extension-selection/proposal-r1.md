# Proposal 154-a-odd-q-extension-selection, round 1

## Result

Three structural selection tests were run on the von Neumann extension family of the symmetric odd member
\(S=G_{n,j,n+1}\) (\(n\ge1\), \(m=2j+1\), deficiency \((\infty,\infty)\)) on the integrated rank-4 background, and all
three were carried to proof with verification teeth:

1. **Semiboundedness (derived exclusion, deliverable shape (ii) and the exclusion half of (i)).** The top-order
   symbol of \(S\) is the exact real expression \(p_S=(-1)^{n+j+1}4^n(u\xi_u+v\xi_v+\sigma)\sigma^m(\xi_u\xi_v)^n\) of
   total order \(L=2n+m+1\), and it takes both signs at every chart point (off \(u=v=0\) by the flip
   \(\sigma\mapsto-\sigma\); on the line by \(\xi_u\mapsto-\xi_u\), using \(n\ge1\)). The oscillatory quadratic-form
   asymptotics then make the form of the core unbounded above and below on every open set
   (\(\delta^{-L}\) growth, verified at \(L=4\)), so **no self-adjoint extension of \(S\) is semibounded, and neither
   the Friedrichs nor the Krein extension exists**; the spectrum of every extension is unbounded in both directions.
   The whole ground-state / positivity selection-mechanism class is therefore provably unavailable on this operator.
2. **Reality (derived proper-but-non-selecting constraint).** Chart conjugation gives an antiunitary
   \(\ker(S^*-\mathrm i)\to\ker(S^*+\mathrm i)\), compatibility is exactly \(UC_-U=C_+\), its solutions contain the
   \(\sigma\)-flip and the whole phase family \(e^{\mathrm i\theta}U_0\) (\(\theta\) real, no parity condition), while a
   generic complex unitary mixing the data fails: reality is proper, never selecting.
3. **Flow covariance (derived symmetry-breaking signature + existence).** \([S,\partial_\tau]=[S,\partial_\varphi]=
   [S^t,\partial_\tau]=0\) exactly; if an extension commuted with the whole \(\tau\)-translation group then its
   parameter would be \(\sigma\)-decomposable, hence zero (complementary fibre supports), impossible for a unitary:
   **no self-adjoint extension realises the \(\tau\)-translation symmetry, and every extension carries the same fixed
   \(\tau\)-breaking signature** (a single translation time admits nonzero intertwiners, so the group hypothesis is
   essential - recorded). \(\varphi\)-covariant extensions do exist (the flip) and form a non-singleton family that
   coincides with the reality-compatible family.

Net, bounded within the tested classes (deliverable shape (iii) as a named-obstruction statement with three derived
lemmas, not a criteria-dont-apply sweep): of the four tested structure-induced admissibility classes, two are
provably **empty** (semibounded, \(\tau\)-covariant) and the two **nonempty** ones (reality-compatible,
\(\varphi\)-covariant) are the same non-singleton coset with no distinguished point. Within the structures this
background provides the extension parameter is **neither eliminated nor selected**: it survives as a genuine
modulus, and the boundary-type parameter space of item 153 acquires structural evidence in a new sense - a fixed
symmetry-breaking signature shared by every extension, which is data about the whole family, not about a point.
Problem A is untouched; no status label moves; nothing is closed.

## Target and status

- Edge `A.map.rank4-odd-q-extension-selection` (rank 2, chain-4 dispatch head), named by review-153-r2 Open avenues
  item 1 (`proposals/153-a-odd-q-deficiency/review-r2.md`, "Open avenues" 1) with the review-152-r1 blind-proof
  criterion (review-152-r1 "Open avenues" 2: any future selection must be blind to post-composition by the internal
  unitary freedom). SME scout 20261201-1836 route 1 is recorded in `reports/graph/frontier.yaml` as a co-source;
  that scout file was not re-read this round (pointer only).
- Question: is any von Neumann extension of \(G_{n,j,n+1}\) selected or excluded by matrix-model structure? An
  exclusion converts the item-153 boundary-type parameter space into structural evidence for Problem A.
- Problem A ledger label, `chapters/appH-microscopic-proofs.tex` L15-17, quoted and untouched:
  "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. / Completion: PROGRAMME CONDITIONAL."
- Dependencies consumed (integrated, not re-derived): the item-153 paragraph (deficiency \((\infty,\infty)\), fibre
  defect solutions, \(\nu\), norm closed form) and the item-152 paragraph (chart, constant measure, \(\kappa\)
  unitaries). Assumption `ass:dictionary` is not assumed, not mentioned, and Problem B is not released.
- Classification of this result: **PROGRAMME CONDITIONAL** operator theory on the integrated rank-4 background and
  density; it derives nothing about the matrix UV completion and changes no scope.
- Critical-path set re-derived this round from `chapters/ch17-agenda.tex` Section `sec:ch17-done` (L696-733):
  A, B, C, D1, E, F, G-derived, N. Discrepancies with the dispatch snapshot: none found.

## Source reading

digest + targeted reads. The digest was not relied on for freshness (the working tree is permanently dirty and
`make_digest.py --check` is vacuous on it); the live appH was re-hashed directly before anchoring: sha1
`37d26e1cc9ed9d98843416183675c86d4b362874`, 995,450 B, 4,615 lines - matching the dispatch pin. Read in full: appH
L13-19 (Problem A ledger label), L300-371 (the item-151/152/153 paragraphs, the Missing-step paragraph, and the
start of sec:status-B), the anchor region bytes; `proposals/152-a-exact-closedness/review-r1.md` (blindness
criterion, Open avenues); `proposals/153-a-odd-q-deficiency/review-r2.md` (Open avenues, edge naming); the Chapter
17 criterion passages quoted above; the three earlier verification outputs relied on for pins. Unreadable files:
none. No proposal outside 147-154 was reused for claims.

## Research and reasoning

Setting (integrated, quoted from appH L326-359, not re-derived): \(H=L^2(\Omega,\rho\,\mathrm d^4x)\),
\(\rho=\ell^{-2}r^{-2}\); chart \(u=x_0+x_1\), \(v=x_0-x_1\), \(\tau=\ln r\), \(\varphi\); the measure becomes the
constant \((2\ell^2)^{-1}\mathrm du\,\mathrm dv\,\mathrm d\tau\,\mathrm d\varphi\);
\(S=G_{n,j,n+1}=(\varepsilon+n+1)B^nD^m\) with \(B=4\partial_u\partial_v\), \(D=\partial_\tau\),
\(E=u\partial_u+v\partial_v+\partial_\tau\), \(m=2j+1\); defect data are functions \(G(y,\sigma)\) on the fibres
where \(\nu=\mu/(4^n(-1)^ns^n(-\mathrm i\sigma)^m)\) is positive, fibre weight the source norm closed form, which at
\(\lambda=n+1\) equals \(1/\nu\) (evaluation \((\lambda-1)/n=1\), \(\Gamma(1)=1\); re-verified symbolically for
\(n=1,2,3\)); \(\nu(\mu=\mathrm i)=(-1)^{n+j+1}4^{-n}s^n\sigma^{-m}\) is real and odd in \(\sigma\).

### 1. E1 - top symbol, two-signedness, no semibounded extension

*S1 (symbol).* \(S\) is a product of three differential operators in fixed order, so its total principal symbol is
the product of principal symbols: \(\sigma(E+n+1)=\mathrm i(u\xi_u+v\xi_v+\sigma)\), \(\sigma(B)^n=(-4\xi_u\xi_v)^n\),
\(\sigma(D)^m=(\mathrm i\sigma)^m=\mathrm i^{2j+1}\sigma^m=(-1)^j\mathrm i\,\sigma^m\); the product is
\((\mathrm i)^2(-1)^{n+j}4^n(u\xi_u+v\xi_v+\sigma)\sigma^m(\xi_u\xi_v)^n=(-1)^{n+j+1}4^n(\cdots)\). Total order
\(L=1+2n+m\). This Leibniz bookkeeping is the general proof; it was additionally extracted symbolically without
shortcut (full expansion of \(S(e^{\mathrm it\,\xi\cdot x})e^{-\mathrm it\,\xi\cdot x}\), coefficient of \(t^L\)) at
\((n,m)\in\{(1,1),(1,3),(2,1),(2,3),(3,1)\}\): exact match, real, and two injected wrong claims (extra \(\sigma^2\);
flipped \(E\)-sign) are rejected (controls `A-wrong-power-sigma-detected`, `A-wrong-E-sign-detected`).

*S2 (two signs at every point).* Off \(u=v=0\): put \(Q=u+v\) (or \(Q=\tilde u-\tilde v\) when \(u+v=0\) but
\(u-v\ne0\)); the witnesses \((\xi_u,\xi_v,\sigma)=((1,1),2Q)\) and \(((1,1),-Q/2)\) give
\(u\xi_u+v\xi_v+\sigma\in\{3Q,Q/2\}\), same sign, while \(\sigma^m\) flips (\(m\) odd): opposite signs, both
nonzero. On \(u=v=0\): \(p_S=(-1)^{n+j+1}4^n\sigma^{m+1}(\xi_u\xi_v)^n\); \(m+1\) even so the \(\sigma\) factor is
positive and the flip \(\xi_u\mapsto-\xi_u\) reverses the sign, which needs \(n\ge1\) (the case \(n=0\) has
deficiency \((0,0)\) and is outside the target). Verified opposite-sign and nonzero on 100 point/witness
combinations including the line; teeth: an even-power perturbation \(\sigma^m\to\sigma^{m+1}\) kills the off-line
two-signs mechanism (fires on 15/16 off-line points), and the fixed-\(\sigma\) pair is degenerate on the line exactly
as the case analysis says (so the \(\xi_u\)-flip branch is necessary, not decorative).

*S3 (form asymptotics).* With the constant chart measure, for
\(u_\delta=\mathrm e^{\mathrm i(\xi_u u+\xi_v v+\sigma\tau)/\delta}\varphi\), \(\varphi\in C_c^\infty(\Omega)\),
integration by parts has constant coefficients and
\(\langle u_\delta,Su_\delta\rangle=\delta^{-L}\bigl(\int\mathrm{Re}\,p_S\,|\varphi|^2\mathrm d\mu\bigr)+
\mathrm O(\delta^{1-L})\): every non-principal pairing loses a power of \(\delta\), and the formally antisymmetric
part (including the whole \(\lambda\)-part of \(E+\lambda\)) contributes only to the imaginary part of the pairing.
Numerically (\(n=m=1\), \(L=4\), smooth compactly-supported bump, spectral derivatives, \(\ell=1\) measure factor):
form\(+\) = +4.55e3/+3.46e4/+1.74e5 at \(\delta=0.25/0.15/0.1\) against predicted leading
+4.44e3/+3.43e4/+1.73e5 (ratios 1.024/1.009/1.004) and form\(-\) negative at all three \(\delta\)
(-1.44e2/-1.31e3/-6.97e3), growth exactly \(\delta^{-4}\); a sign-flipped claim is rejected by the ratio test, and
the \(\lambda\)-part is verified invisible in the real form (control), while the symmetry
\(\langle f,Sg\rangle=\langle Sf,g\rangle\) holds at \(\lambda=n+1\) to 1.4e-15 and fails at \(\lambda=3\),
confirming the operator and the measured form are the intended ones. (The ComplexWarning lines in the .out are the
roundoff-level discarded imaginary parts of these real pairings; the diff is the checked quantity.)

*C1 (no semibounded extension).* If some self-adjoint extension \(A=S_U\) had spectrum bounded below by \(c\), then
\(\langle f,Sf\rangle=\langle f,Af\rangle\ge c\|f\|^2\) on the core, and bounded above would follow for \(-A\); but
by S2-S3, for any open set and any bump supported in it one of the two witness momenta makes the leading integral
positive (the other negative), so the core form exceeds every bound in both directions along the sequence
\(\delta\to0\). Contradiction. Friedrichs and Krein extensions exist (as semibounded realizations) only for
semibounded symmetric operators, so neither exists for \(S\), and every \(S_U\) has spectrum unbounded above and
below. This is the derived exclusion of the whole positivity/ground-state selection class on this operator: no
canonical "energetically preferred" extension can exist, so any selection would have to come from covariance or
state structure, and those are tested next.

### 2. R1 - reality is a proper constraint that selects nothing

The chart coefficients of \(S\) are real, so plain complex conjugation \(\mathcal C\) maps
\(\ker(S^*-\mathrm i)\to\ker(S^*+\mathrm i)\); on data \((G(y,\sigma))\) it acts as \(g\mapsto\overline{g(-\sigma)}\)
(the conjugate Fourier mode carries label \((-\xi,-\eta,-\sigma)\); \(y\) is invariant; the flip lands in the
complementary support because \(\nu\) is odd, and the weight \(1/|\nu|\) is even, so \(\mathcal C\) is antiunitary -
both checked on 480-point \(\sigma\)-grids to 1e-12). For the domain
\(\mathcal D_U=\{g_++Ug_+\}\), \(\mathcal C\mathcal D_U\subseteq\mathcal D_U\) reads componentwise as
\(\mathcal C_+g_+=U\mathcal C_-Ug_+\), i.e. \(UC_-U=C_+\). For \(U_0g=\overline{\text{(no conjugate)}}=g(-\sigma)\)
(this is unitary since weight and support match) and any real \(\theta(y,\sigma)\),
\(U=e^{\mathrm i\theta}U_0\) satisfies the condition because \(\mathcal C_-\) conjugates the phase across the flip:
\(UC_-Ug=e^{\mathrm i\theta}U_0\,\overline{e^{\mathrm i\theta}}\,U_0\mathcal C_-U_0g=\mathcal C_+g\) - **any** real
\(\theta\) works (this corrects the initial belief, held mid-research, that only even \(\theta\) were compatible;
recomputing the condition gives the cancellation above, and the script runs the whole family). A generic complex
unitary mixing the data fails (measured relative violation 1.265), so the compatible set is a proper subset, and it
contains distinct elements \(U_0\ne e^{\mathrm i}U_0\ne\mathrm{id}\), so it is non-singleton and reality selects no
point. Blindness (review-152-r1): the admissible set is a single orbit of the internal multiplicative unitary freedom
(phases commuting with all fibre structure), so any criterion blind to that freedom - which selection must be -
cannot distinguish points of this orbit; reality cannot select, it can only restrict to a coset.

### 3. D3 - flow covariance: one class empty, one nonempty non-singleton

*Commutators.* \([S,\partial_\tau]=0\) and \([S,\partial_\varphi]=0\) (coefficients \(\tau,\varphi\)-independent)
and \([S^t,\partial_\tau]=0\) with \(S^t=(-1)^mD^mB^n(n-1-E)\), verified symbolically on 6 monomials (including
\(\varphi\)-dependent and passive-\(\varphi\) test functions) \(\times4\) \((n,m)\) pairs; an injected
\(+\sin(\tau)S\)-perturbation makes the \(\tau\)-defect detectable (control), so the check has teeth.
\([S^t,\partial_\varphi]\) is likewise expected to vanish but was not checked and is not claimed.

*\(\tau\)-group no-go.* \(\tau\)-translations are unitary (constant measure) and commute with \(S\), so they
preserve the defect spaces and act on data as \(M_{t_0}: g\mapsto e^{\mathrm i\sigma t_0}g\). An extension reduces
the whole unitary group iff each \(M_{t_0}\) leaves \(\mathcal D_U\) invariant, i.e.
\(UM_+(t_0)=M_-(t_0)U\) for all \(t_0\). Since \(M\) is a scalar multiplication algebra, an operator intertwining it
between the two defect spaces is \(\sigma\)-decomposable (extend \(U\) by zero off \(\{\nu_+>0\}\); it then commutes
with the maximal abelian multiplication algebra, hence is decomposable - standard von Neumann bicommutant/MASA
fact, and the same \(\sigma\) labels both spaces). But the supports \(\{\nu_+>0\}\) and \(\{\nu_-
>0\}=\{\nu_+<0\}\) are complementary, so every fibre block of a decomposable intertwiner is zero: \(U=0\), impossible
for a unitary. Multiplicity bookkeeping was checked on grids: \(n\) even puts both \(s=\pm1\) sheets on each
half-line (two copies), \(n\) odd splits them complementary across \(s\); in every case
\(\sum_s\min(m_+(\sigma),m_-(\sigma))=0\). Hence **no self-adjoint extension commutes with the whole
\(\tau\)-translation group** and every extension carries the same fixed breaking of that exact operator symmetry -
this is the structural evidence the edge asked exclusion to provide: the parameter space is nonempty precisely
because every point breaks the same symmetry, and the breaking cannot be traded away by any boundary condition.
*Honesty (recorded, control-backed):* at a single translation time (e.g. \(t_0=2\pi/10\)) the discrete
\(\sigma\)-shift intertwiner is nonzero (rank 320 on the test grid; it fails at \(t_0'=0.31\)); the group, not a
point, is what forces \(U=0\). Replacing \(\nu\) by the even function \(|\nu|\) restores a positive decomposable
intertwiner rank (7680 vs 0), confirming the obstruction lives in the complementary-support geometry.

*\(\varphi\) existence.* The \(\varphi\)-label is untouched by \(U_0\) (it acts as the identity on the
\(\varphi\)-Fourier sheets, checked against label operators), so the flip gives a \(\varphi\)-covariant self-adjoint
extension; the phase family (verified isometric and distinct) keeps the class non-singleton, and every member is
simultaneously reality-compatible (Section 2): the intersection of the two nonempty admissibility classes equals the
whole family - the two tests are independent and neither trims it.

### 4. Net statement, hypothesis class, and what would still be needed

The four tested classes are structure-induced admissibility conditions of the kind the blindness criterion allows
(conjugation-covariance, spectral positivity, two flow covariances). Outcome map: semibounded - empty; \(\tau\)
-covariant - empty; reality-compatible - non-singleton coset; \(\varphi\)-covariant - same coset. No further
selection is derivable from these structures, and no extension beyond the named empty classes is excluded. The
obstruction ("no structure-induced criterion can single out a point") depends on exactly these hypotheses:
(H1) the operator is a monomial dressing \(G_{n,j,\lambda}\) on this rank-4 background and density, core
\(C_c^\infty(\Omega)\) (core changes cannot rescue semiboundedness - it is a form-level statement - nor affect the
conjugation/commutant arguments); (H2) the admissible mechanisms are the tested unitary-covariance/positivity class;
(H3) no extra sector content (fermions, ghosts, gauge constraints) is coupled to the boundary data. Relaxations and
their current status, ranked derivation-first (author directive 2026-11-20): (1) **modular/state-compatibility
criteria against the explicit family** - the edge `A.map.rank4-relax-h3-criteria` (rank 5) now has concrete data to
consume: the family \(\{e^{\mathrm i\theta}U_0\}\) and the fixed \(\tau\)-breaking signature (positive-aimed;
transfers directly from this package); (2) **twisted-flow covariance**: ask for derivations \(X\) such that
\(\partial_\tau+X\)'s flow is realized by some extension - a new computable test inside H2 that could return a
positive selection or a wider empty class; (3) **fermion/ghost fibre content** changing the defect-support geometry
that drives the \(\tau\)-group no-go; (4) bottom, record-only while (1)-(3) stand: mixed-dressing no-skew
(rank 14, hardening the existing negative, not dispatchable) and background-specificity (note-only, precedent
review-153-r2 avenue 3: no second explicit background exists).

### Literature

No literature is imported as a result; the payload is citation-free (its own guard forbids `\cite`). Framework facts
used as established operator-theory background only: von Neumann extension parametrization by unitaries between
deficiency spaces, deficiency-index computation, the Friedrichs and Krein extensions of semibounded symmetric
operators, and the MASA/bicommutant commutant fact for scalar multiplication algebras. These are standard textbook
operator theory, used as stated above and re-derived in the text wherever they carry a target-relevant step (the
compatibility condition and the decomposability step are derived here, not cited). No bibliography entry is added.
The forbidden NEGATIVE SPACE citations (Malkin-Mukhanov; guessed Longo-Witten 1999; Ciolan-Conti;
Becher-Parnettini; Panebianco 2025) were not consulted. Nothing else external was verified or not verified this
round.

## Claim classification

- top-symbol identity of \(S\): **established** (general Leibniz proof + exact symbolic extraction at 5 \((n,m)\),
  with rejecting teeth)
- two-signedness of \(p_S\) at every point: **established** (witness formulas; on-line branch uses \(n\ge1\));
  numerical verification 100 points
- oscillatory form asymptotics \(\delta^{-L}\!\int\mathrm{Re}\,p_S+\mathrm O(\delta^{1-L})\): **established**
  (constant-coefficient integration by parts) with numerical ratio/growth confirmation at \(\delta\ge0.1\)
- no semibounded extension; Friedrichs/Krein absent; spectra unbounded both ways: **established derivation** from
  the three lines above (standard semibounded-extension theory as background)
- reality compatibility \(UC_-U=C_+\), flip and full phase family compatible, generic mixing incompatible,
  non-singleton: **established** (algebra + 1e-12 numerics with teeth)
- the three commutators vanish exactly: **established** (symbolic, teeth)
- \(\tau\)-group no-go: **established derivation** conditional on the standard MASA-commutant lemma (stated, with
  the zero-extension step argued); group-vs-single-time boundedness **established** by explicit counterexample
- \(\varphi\)-covariant extensions exist and are non-singleton: **established**
- intersection of the two nonempty classes equals the family: **established**
- net non-selection and fixed symmetry-breaking signature: **conditional result** - the conjunction of the above,
  bounded by (H1)-(H3) (named above)
- anything about the matrix UV completion, Problem A progress, \(\kappa\), or a physical consequence of the
  \(\tau\)-breaking: **not claimed** (open)

## Proposed changes

File: `chapters/appH-microscopic-proofs.tex` - one pure insertion, no edits, no deletions.

- Anchor (unique, `pre.count(anchor)==1`, verified at byte 53122; preceded by a CRLF blank line): the two lines
  `\paragraph{Missing step.}` / `An error-controlled identification of the algebraic inclusion generated` (the
  boundary `\end{}` analogue is the `\paragraph{Missing step.}` header itself; the Missing-step paragraph and the
  sec:status-B section stay unchanged below the insertion). The insertion goes immediately before the anchor, i.e.
  directly after the item-153 paragraph on odd powers, per the CLAUDE.md convention that new conditional paragraphs
  sit next to the relevant ledger section.
- Kept: everything else, verbatim, including the preceding paragraph's closer
  ("...they decide no gauge as matrix-derived, they leave the choice of \(\kappa\) open, and they do not close
  Problem~A.") - note this closer sentence occurs twice already (L337, L359); the splice does not depend on it.
- Stale passages elsewhere: none. A scan of all chapters for "Friedrichs|Krein|semibounded|semi-bounded|von Neumann
  (unitary|criter)" returns only: L359 (item 153, complement of this package), the Problem B replica-sector lines
  L776/789/803/818 (different operators, cone sectors - no intersection, no contradiction; the ASCII spelling
  "Krein" at L818 sets the precedent the payload follows), and L2084 (Problem D Krein spaces). Nothing to replace.
- Payload (inserted bytes; LF shown, spliced CRLF; ASCII; no `\cite`/`\ref`/`\eqref`/`\label`; one display; no
  status/priority/completion words; closer token once in the payload; 4533 B CRLF payload):

```latex
\paragraph{Extension-selection tests on the symmetric odd member.} Keep the same background, the chart \(x\), the set \(\Omega\), the density \(\rho=\ell^{-2}r^{-2}\) and the core \(C_c^\infty(\Omega)\) of the paragraph on odd powers, and write \(S\) for the symmetric odd member \(G_{n,j,n+1}\) with \(n\ge1\) and \(m=2j+1\), of deficiency \((\infty,\infty)\). Its self-adjoint extensions are the von Neumann family \(S_U\), labelled by unitaries \(U\) from \(\ker(S^*-\mathrm i)\) to \(\ker(S^*+\mathrm i)\) carried by the functions \(G(y,\sigma)\) on the fibres where \(\nu=\mu/(4^n(-1)^n s^n(-\mathrm i\sigma)^m)\) is positive; the fibre weight there is the closed form of the displayed fibre norm, which at \(\lambda=n+1\) equals \(1/|\nu|\), and \(\nu\) is real and odd in \(\sigma\), so the two defect spaces are carried by complementary sets of \(\sigma\). Three structural tests act on the parameter \(U\). \emph{Reality.} The chart coefficients of \(S\) are real, so chart conjugation \(C\), which on the data sends \(\sigma\) to \(-\sigma\) and leaves the fibre weight invariant, maps \(\ker(S^*-\mathrm i)\) antiunitarily onto \(\ker(S^*+\mathrm i)\), and \(S_U\) is compatible with \(C\) if and only if \(UC_{-}U=C_{+}\). The \(\sigma\)-flip \((U_0G)(y,\sigma)=G(y,-\sigma)\) satisfies this, and so does \(e^{\mathrm i\theta}U_0\) for every real function \(\theta(y,\sigma)\), while a unitary that mixes the data need not: reality is a proper constraint, but its solutions form a family without a distinguished point, so it selects no extension. \emph{Semiboundedness.} With \(\xi_u,\xi_v,\sigma\) the momenta conjugate to \(u,v,\tau\), the top-order part of \(S\), of total order \(L=2n+m+1\), is
\[
p_S=(-1)^{n+j+1}4^n\,(u\xi_u+v\xi_v+\sigma)\,\sigma^m\,(\xi_u\xi_v)^n ,
\]
which is real and at every point of the chart takes both signs: off the line \(u=v=0\) the flip \(\sigma\mapsto-\sigma\) reverses it, and on that line it is a nonzero multiple of \(\sigma^{m+1}(\xi_u\xi_v)^n\), which the flip \(\xi_u\mapsto-\xi_u\) reverses because \(n\ge1\). Writing \(\mathrm d\mu=\rho\,\mathrm d^4x\), for oscillatory core data \(u_\delta=\mathrm e^{\mathrm i(\xi_u u+\xi_v v+\sigma\tau)/\delta}\varphi\) with \(\varphi\in C_c^\infty(\Omega)\) and any fixed momentum, the quadratic form satisfies \(\langle u_\delta,Su_\delta\rangle=\delta^{-L}c+\mathrm O(\delta^{1-L})\) with \(c=\int p_S|\varphi|^2\,\mathrm d\mu\), and choosing the bump and the witness momentum so that \(c\) is positive or negative shows that the form of the core is unbounded above and below on every open set. Consequently no self-adjoint extension of \(S\) is semibounded, neither the Friedrichs extension nor the Krein extension exists, and the spectrum of every \(S_U\) is unbounded in both directions. \emph{Flow covariance.} The commutators \([S,\partial_\tau]\), \([S,\partial_\varphi]\) and \([S^t,\partial_\tau]\) vanish identically, and \(\tau\)-translations act on the defect data as multiplication by \(e^{\mathrm i\sigma t_0}\). If an extension \(S_U\) commuted with every \(\tau\)-translation, then \(U\) would commute with all multiplications \(e^{\mathrm it\sigma}\) and so would decompose over \(\sigma\); since the two defect spaces are carried by complementary half-lines of \(\sigma\), every \(\sigma\)-decomposable unitary between them is zero, contradicting unitarity. The \(\tau\)-translation symmetry of \(S\) is therefore realised by no self-adjoint extension, and every extension carries the same fixed \(\tau\)-symmetry-breaking signature; for a single translation time nonzero intertwiners do exist, so it is the group hypothesis that forces the conclusion. The \(\varphi\)-label is untouched by the flip, so \(\varphi\)-covariant extensions do exist and form a non-singleton family. In sum, two of the tested classes of admissible extensions are provably empty, the semibounded and the \(\tau\)-covariant ones, while each of the two nonempty ones, the reality-compatible and the \(\varphi\)-covariant ones, contains no distinguished point: within the structures this background provides, the extension parameter is neither eliminated nor selected, it survives as a genuine modulus, and every extension shares the same fixed symmetry-breaking signature in \(\tau\). These are exact operator identities and exact symbolic checks on this background and this density only; they select no extension as matrix-derived, they leave the extension parameter and the choice of \(\kappa\) open, and they do not close Problem~A.
```

- Verification that the proposal block matches the spliced bytes: the block above is generated programmatically from
  `insert-r1.tex` (EOL-normalized), sha1 (CRLF form) `7415cf73c7fb6c0c447b1e78fa9d18786fee4a26`; `appH-spliced-r1.tex` sha1 `a1dbdbbeaf22d6cd10962234ba97703ab399ae19`.
- No changes to `bib/`, `chapters/` beyond this splice (which the integrator performs from `appH-spliced-r1.tex` or
  by re-running the generator), no figure/code changes.

## Verification scripts

All in this folder. Every check script carries injected-error positive controls that `raise` if they fail to fire
(no vacuous "or True" controls).

- `check_154_E1_symbol.py` (sha1 `461c5f2380bfe9188bd46fad7f2e1390acf00e68`) -> `check_154_E1_symbol.out` (sha1 `9c96b72e1df3dc61a245546c6e530bb57c1a26fc`): symbol extraction and
  teeth, witnesses + branch-degeneracy controls, oscillatory form at 3 deltas with ratio/growth tests and two-sided
  growth, exact symmetry with \(\lambda=3\) tooth. **FIRED=10, ALL PASS, EXIT=0.** Invariants: five lines
  "c_L == claim: True   c_L real: True"; "witnesses opposite-sign and nonzero on 100 points including the line
  u=v=0"; delta lines +4.5475e+03 (1.0243) / +3.4555e+04 (1.0088) / +1.7409e+05 (1.0039) with form- negative and
  ratio -> 1; symmetry diff 1.44e-15.
- `check_154_reality.py` (sha1 `8006d03b73da43d8bee0c58182b4c9340e946cb9`) -> `check_154_reality.out` (sha1 `d14de2e1f278a23fe7f9105da443ea65c8447415`): \(\nu\)-formula on 128
  points, oddness, norm \(=1/\nu\) at \(\lambda=n+1\) (n=1,2,3) with wrong-value teeth; grid weights, flip and
  conjugation isometry, \(UC_-U=C_+\) violations, full phase family, generic-complex-unitary failure (norm 1.265),
  wrong-convention and non-singleton teeth. **FIRED=6, ALL PASS, EXIT=0.**
- `check_154_dilation.py` (sha1 `01c756ff7c6dad36d2a3697fdee6792bf8423c12`) -> `check_154_dilation.out` (sha1 `f0c81f973881dfa8020db1c2cd8ee78bbe133742`): exact commutators with
  detectability control; complementary-support multiplicity tables (even/odd \(n\)); decomposable-rank bound
  0 vs dim 1920 with \(|\nu|\)-control 7680; \(\sigma\)-mixing failure; single-\(t_0\) honesty (rank 320, fails at
  0.31); flip isometry/\(\varphi\)-covariance/non-singleton. **FIRED=6, ALL PASS, EXIT=0.**
- `payload_src_r1.tex` (LF source, sha1 `4996fe4b96a2dab9be8fe902846c0403475b679a`); `make_payload_r1.py` (sha1 `96fbfbca04f2c3876268a29492cf796425820662`): PRE pin assert
  (aborts on drift), `to_crlf_payload`, payload_kit guards with all 22 injected controls, 4 item-154 extra guards
  (no-cite / no-ref-or-label / no-status-label / no-at-sign) each with an injected control, escape-survival
  (backslash-command multiset equality) plus its synthetic control, canonical `splice_before`, POST=PRE+INS by
  slicing; writes `insert-r1.tex` (4533 B, CRLF=6) and `appH-spliced-r1.tex` (999983 B); both sha1s are
  pinned in the Proposed changes section. `make_proposal_r1.py` (sha1 `90d46a00e8fa8fbe693c82c37ac18f7a1d5209ac`) regenerates this file with the payload
  embedded byte-exactly.

Reproduction pack (re-run commands and expected invariant outputs):

```
# from proposals/154-a-odd-q-extension-selection/
python -I check_154_E1_symbol.py    # tail: FIRED=10 / ALL PASS ; lines above; EXIT=0 in the .out
python -I check_154_reality.py      # tail: FIRED=6  / ALL PASS ; 'generic complex unitary fails (norm 1.265)'
python -I check_154_dilation.py     # tail: FIRED=6  / ALL PASS ; 'total decomposable rank bound = 0'
# from the repo root
python -I scripts/payload_kit.py selftest        # SELFTEST PASS (23 positive controls fired; ...)
python -I proposals/154-a-odd-q-extension-selection/make_payload_r1.py
python -I scripts/payload_kit.py cert C:/Users/redgi/scratch-154-cert \
  chapters/appH-microscopic-proofs.tex=proposals/154-a-odd-q-extension-selection/appH-spliced-r1.tex \
  --probe "Extension-selection tests on the symmetric odd member" --probe "unbounded above and below"
```

Generator output (reproduced):

```
PRE pin OK: sha1 37d26e1cc9ed9d98843416183675c86d4b362874, 995450 B
ESCAPE-SURVIVAL-OK (backslash-command multiset src == payload)
payload guards: CLEAN            (22 CTRL-FIRED kit controls + 4 CTRL-FIRED extras + escape-survival control;
                                  TOTAL-CTRL-FIRED=27, 0 DEAD)
wrote insert-r1.tex (4533 B) and appH-spliced-r1.tex (999983 B)
PRE   sha1 37d26e1cc9ed9d98843416183675c86d4b362874  995450 B
INS   sha1 7415cf73c7fb6c0c447b1e78fa9d18786fee4a26  4533 B  CRLF=6
POST  sha1 a1dbdbbeaf22d6cd10962234ba97703ab399ae19  999983 B      (999983 = 995450 + 4533)
anchor PRE line 361, POST line 367;  payload POST lines 361-366
```

Compile certificate (out of repo; reproduced):

```
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 481 pages, 3503553 bytes        (= live baseline 481; net +0)
probe 'Extension-selection tests on the symmetric odd member': 1
probe 'unbounded above and below': 1
throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
control (trailing space injected): git diff --check rc=2 -> FIRED
CERT PASS
```

Right-margin: the certificate reports **zero** Overfull \hbox (threshold 2pt), so the payload adds no overfull box.

## Decisions Taken

Routine choices (mine, per the directive), all decided toward the infrared/full-GR derivation:

1. **\(\theta\)-parity correction.** Mid-research belief was that only even \(\theta\) give
   reality-compatible \(e^{\mathrm i\theta}U_0\); recomputing \(UC_-U=C_+\) shows the conjugation across the flip
   cancels any real \(\theta\) (cancellation in Section 2 above), and the script runs the whole family. The payload
   states the corrected fact; the old belief is recorded here so it is never re-imported.
2. **Formulation of the covariance test.** An earlier formulation used a \(\Theta_0\)-generator (\(X_0\)-type)
   statement that could not be re-verified this session; it was dropped in favour of the intrinsic
   \(\partial_\tau/\partial_\varphi\) flow statements, which carry the same no-go and have executable teeth.
3. **Claim hygiene on commutators.** The payload asserts only the three commutators actually checked
   (\([S,\partial_\tau],[S,\partial_\varphi],[S^t,\partial_\tau]\)); \([S^t,\partial_\varphi]\) is expected but not
   claimed.
4. **Spelling.** "Krein" in ASCII, matching the live manuscript usage at appH L818; no \u\i control sequence.
5. **Anchor and shape.** Single run-in paragraph before the unique Missing-step header (the item-152/153 idiom);
   one display for the symbol; the oscillatory asymptotics kept inline with short bodies (max inline 65 B < 90 B
   guard).
6. **The \(\lambda=1/\vert\nu\vert\) evaluation** of the source norm closed form was re-derived (\(Gamma(1)=1\)) rather than
   copied, and verified for n=1,2,3.
7. **ComplexWarning lines** in the E1 .out were left in place (honest artifact; the imaginary parts are roundoff,
   the symmetry diff is the checked quantity) and documented above.

No RESEARCHER-DECISION flags from a prior round existed for this folder (round 1). Nothing was deferred to the
author.

## Milestone assessment

Routine. No MILESTONE.md trigger applies: Problem A stays OPEN / CRITICAL PATH for the matrix-derived label /
PROGRAMME CONDITIONAL; nothing is closed, no missing step is derived, no milestone-digest change occurs. The result
is a bounded structural statement (two derived exclusions + one derived existence/non-selection theorem) that
converts part of the item-153 parameter space into family-level structural evidence and supplies concrete data to
the next chain-4/relax-h3 edges.

## Status-label recommendation

Unchanged, none proposed. Derived from `chapters/ch17-agenda.tex` `sec:ch17-done` (L696-733): the critical-path set
is A, B, C, D1, E, F, G-derived, N. Problem A's ledger label (appH L15-17) and Problem B's label are untouched by
this package (the payload contains no status vocabulary; guards prove it). The frontier-edge record for
`A.map.rank4-odd-q-extension-selection` should be attempted -> attempted-integrated with the outcome split:
semibounded class provably empty (Friedrichs/Krein absent); \(\tau\)-covariant class provably empty (fixed
symmetry-breaking signature for the whole family); reality and \(\varphi\)-covariance non-singleton and
coinciding; no selection within the tested classes; \(\kappa\) open; Problem A untouched. That record is frontier
bookkeeping, not a manuscript label.

## Author decision needed

None. Spacetime remains emergent throughout: every object computed lives on the already-integrated rank-4
background chart as a coordinate representation; no fundamental metric is introduced or presupposed.

## Remaining open step

The original edge question - is a von Neumann extension of \(G_{n,j,n+1}\) selected or excluded by matrix-model
structure - remains open in the full sense beyond the tested classes (H1)-(H3): closing it needs either (a) a proof
of non-selection for all structure-allowed admissibility mechanisms (extending beyond conjugation/positivity/flow,
e.g. modular-state criteria - ranked avenue 1 above), or (b) a matrix-model structure outside those classes that
reduces the family to a point, or (c) a UV completion in which the \((\infty,\infty)\) operator never appears as a
boundary interaction. Within the tested classes the package closes the question with the outcome above, and records
the fixed \(\tau\)-symmetry-breaking signature as positive family-level data. The \(\kappa\) selection and the
Missing step (K\(_0\)/\([\hat X,\Phi]\to H_D\) identification) are untouched; nothing here releases Problem B from
`ass:dictionary`. What transfers: the explicit non-singleton family \(\{e^{\mathrm i\theta}U_0\}\) and the support
geometry driving the no-go are direct inputs to `A.map.rank4-relax-h3-criteria` and to any twisted-flow test.

## Special instructions for the gatekeeper

Scope limits and what must not be asserted: this package selects no extension, excludes no extension beyond the two
named classes, does not touch Problem A/B labels or \(\kappa\), does not assert any physical consequence of the
\(\tau\)-breaking, and must not be read as ESA (E1 proves the opposite refinement: semibounded refinements are
impossible). Please re-derive, not just re-run: (i) the symbol identity via Leibniz bookkeeping (Section 1 S1) and
the on-line two-sign branch (needs \(n\ge1\)); (ii) the iff \(UC_-U=C_+\) with the
\(\mathcal D_U=\{g_++Ug_+\}\) component bookkeeping, and the phase cancellation showing no parity condition on
\(\theta\); (iii) the reduction-to-decomposability step (extend \(U\) by zero off \(\{\nu_+>0\}\); MASA commutant)
and that the complementary supports force \(U=0\) per fibre; (iv) that the semibounded-extension implication uses
only form restriction to the core. Mechanically: re-run the three checks (expect FIRED=10/6/6, ALL PASS), the
generator (PRE 37d26e1c.../995450 must match live appH, TOTAL-CTRL-FIRED=27, POST=PRE+INS, anchor PRE line 361 ->
POST line 367), `payload_kit selftest` (23), and the certificate on `appH-spliced-r1.tex` (expect rc=[0,0,0,0], 0
undefined, 0 overfull, 481 pages, probes 1/1, CERT PASS). Anchor uniqueness was verified against the live bytes
(count 1 at byte 53122); note the appH closer idiom "they do not close Problem~A" already occurs twice above the
insertion (L337, L359) so in POST the token occurs 3 times - expected, not a splice error. No citation was imported;
no bib entry is proposed; the forbidden NEGATIVE SPACE list was untouched. Do not read \(\tau\)-breaking as an
anomaly claim; no anomaly computation is made or implied.

## What is NOT claimed

- No closure or softening of Problem A (label verbatim, untouched); no status/priority/completion change; no scope
  change; nothing "solved" or "complete".
- No extension is selected; no point of the von Neumann family is privileged; the extension parameter and
  \(\kappa\) both remain open inputs.
- The semiboundedness no-go is not a proof of essential self-adjointness (the opposite direction holds: extensions
  exist, deficiency \((\infty,\infty)\)); it excludes only semibounded realizations and the Friedrichs/Krein
  constructions.
- Both exclusions are bounded to: monomial dressings \(G_{n,j,\lambda}\), this rank-4 background and density
  \(\rho=\ell^{-2}r^{-2}\), core \(C_c^\infty\); they do not transfer to other backgrounds, densities, or operator
  families, and no second background is assumed to exist.
- The \(\tau\)-symmetry-breaking signature is an operator-theoretic fact, not a physical anomaly, trace anomaly or
  selection mechanism; no physical consequence is computed.
- No claim about fermions, ghosts, gauge constraints, state/modular criteria, or the matrix UV completion (beyond
  the named hypotheses H1-H3); nothing here releases Problem B from `ass:dictionary`, and spacetime remains
  emergent (the chart is a coordinate representation of the fixed background, not a fundamental metric).
- No literature result is imported; no bib entry added; the earlier mid-research even-\(\theta\) belief is
  superseded and must not be re-imported.
