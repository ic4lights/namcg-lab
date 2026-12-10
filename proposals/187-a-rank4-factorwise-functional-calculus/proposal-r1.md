# Proposal 187-a-rank4-factorwise-functional-calculus, round 1

## Result

The factorwise joint functional calculus named at appH L1496 is **proven**, not adopted. On the
rank-4 product space \(\mathcal H\otimes\mathfrak K\) the map \(f(X_2,X_3)\mapsto f(X_2,X_3)\otimes1\)
is constructed from the tensor-product structure of the two \(L^2\) factors:

1. **Theorem (factorization of the joint spectral measure).** Both factors are \(L^2\) spaces
   (\(\mathcal H=L^2(\mathbb R^2,\mathrm d^2\zeta)\) by the realization; \(\mathfrak K=L^2(\mathbb C,\mathrm d^2\mathsf q)\),
   appH L1337), so the canonical unitary identifies \(\mathcal H\otimes\mathfrak K\) with
   \(L^2(\mathbb R^2\times\mathbb C,\mathrm d^2\zeta\,\mathrm d^2\mathsf q)\); under it \(X_2\otimes1\) and
   \(X_3\otimes1\) are multiplication by \(-\ell\zeta_1\) and \(-\ell\zeta_2\) (appH L148/L158),
   functions of \(\zeta\) alone. The joint spectral measure of the pair is therefore \(E\otimes1\),
   with \(E\) the joint spectral measure of \(X_2,X_3\) on \(\mathcal H\), and
   \(f(X_2\otimes1,X_3\otimes1)=f(X_2,X_3)\otimes1\) on the maximal domain for every Borel \(f\) on
   \(\mathbb R^2\setminus\{0\}\) (the origin is a single Lebesgue-null point). The entries of
   \(\hat\Theta^{-1}\) are rational in \((x_2,x_3)\), smooth on \(\mathbb R^2\setminus\{0\}\), hence in
   this class.
2. **Corollary 1 (inverse step, appH L1433).** On \(D\otimes\mathfrak K\) (\(D\) the invariant domain
   of appH L1405, dense in the product), the product rule \((A\otimes1)(B\otimes1)=(AB)\otimes1\) on
   product vectors carries the \(H\)-side inverse identity \(\sum_m\hat\Theta^{-1}_{km}\hat\Theta_{ml}=\delta_{kl}\)
   (appH L1399-1403) to the tensor side, and the inverse is unique among multiplication-type
   operators at every \(\zeta\neq0\) because \(\det\hat\Theta=(\operatorname{Pf}\hat\Theta)^2=\ell^8|\zeta|^4\neq0\).
   The inverse step "the inverse of the coefficient matrix of the commutator map is
   \(\hat\Theta^{-1}\otimes1\)" is therefore **derived**, not adopted; the second half of reading (i) of
   the item-183 input list (appH L1449) is complete.
3. **Corollary 2 (transfer identity, appH L1437).** Each factor of \(K_0\) transports
   (\(X_k\mapsto X_k\otimes1\) by the transport relation appH L1346; \([X_l,\cdot\,]\mapsto[X_l\otimes1,\cdot\,]\)
   by bilinearity, appH L1477; \((\hat\Theta^{-1})_{kl}\mapsto(\hat\Theta^{-1})_{kl}\otimes1\) by the theorem),
   and products multiply through the unitary \(\mathcal Y\); hence the transfer identity
   \(K_0[\mathcal Y(H\otimes1)\mathcal Y^*]=\mathcal Y(K_0[H]\otimes1)\mathcal Y^*\) holds as stated for every
   reversal-symmetric order, with no adopted datum.
4. **Honesty tooth (the item-186 bounded negative stands).** The calculus does **not** follow from the
   transport as a homomorphism: for \(g(\zeta)=\zeta_1^2\), the transported commutator of \(M_g\) has
   kernel multiplier \(g((1+\mathsf q)u)-g(\mathsf q u)=u_1^2(1+2\mathsf q_1)\neq g(u)=u_1^2\), so
   \(\mathcal Y^{-1}\mathrm{ad}_{M_g}\mathcal Y\neq M_g\otimes1\). The map agrees with the transport
   relation on the span of \(X_2,X_3\) and is a construction on \(\mathcal H\otimes\mathfrak K\)
   independent of the transport. The item-186 negative ("the inverse step is not derivable from the
   transport", within its stated class) remains true; this package derives the step by a route that
   bypasses the transport.

No claim closes Problem A: the Missing step (appH L1523-1530), the one-particle trace reading, the
order weight \(\mathsf o\), the normalization, the class of \(H_{\mathrm{quad}}\), the vacuum and the
dictionary assumption are untouched.

## Target and status

- **Problem**: A (general matrix-to-modular map), problem-ledger appendix, \(\S\)status-A
  (`sec:status-A`).
- **Current status, re-read live this session** (appH L15-20): Status: OPEN. Priority: CRITICAL PATH
  for the matrix-derived label. Completion: PROGRAMME CONDITIONAL. No label touched.
- **Chapter 17 criterion** (ch17-agenda.tex L696-706, re-read live): Problem A is DERIVED when
  Assumption~\ref{ass:dictionary} is derived or the other chains are re-derived without it. This package
  does not discharge that criterion; it supplies a derivation-grade object on the critical path.
- **Target edge**: `A.map.rank4-k0-factorwise-calculus` (chain-4 head, rank 2, state `untried`),
  frontier.yaml L775-793, re-read live. Obligations from the edge: state the factorwise joint functional
  calculus with src (the \(H\)-side use at appH L1399-1403; the factorwise step named at appH L1496);
  state whether the package ADOPTS it (ruled inside Decisions-Taken authority by review-186-r1 L50) or
  PROVES it; a negative is reported honestly with its hypothesis class. This package **PROVES** it, and
  reports the standing bounded negative with its class.
- **Dependencies**: the rank-4 \(A_{4,12}\) realization (appH L146-160), the unitary \(\mathcal Y\) and
  \(\mathfrak K\) (appH L1337-1346), \(\hat\Theta\) and its inverse (appH L1398-1406), the invariant
  domain (appH L1405), the transport relation (appH L1346, L1476-1477), and the item-186 uniqueness of
  the commutator-matrix coefficient matrix (appH L1483-1487). The item-186 bounded negative and its
  hypothesis class (review-186-r2 L86; frontier class field) are re-derived and respected, not extended.
- **PROGRAMME-CONDITIONAL**: all results below are derivations within the manuscript's stated rank-4
  construction; they add no premise and discharge no Chapter 17 criterion.

## Source reading

Digest + targeted reads. Read in full this session: `chapters/appH-microscopic-proofs.tex` L13-24
(Problem A ledger), L1323-1394 (item-182 paragraph: \(\mathcal Y\), \(\mathfrak K\), transport
relation), L1396-1451 (item-183 paragraph: \(\hat\Theta\), inverse, invariant domain, input list,
transfer identity), L1453-1522 (item-185/186 paragraphs), L1523-1534 (Missing step); the anchor region
re-verified byte-exactly (two-line anchor occurs once, preceded by a blank line);
`chapters/ch17-agenda.tex` L693-735 (completion criterion); `reports/graph/frontier.yaml` edge block
L775-793, `post110_decision` (L73) and the class field (L4631); `scripts/payload_kit.py` in full;
`proposals/186-a-rank4-two-readings-from-fock/make186_r2.py` and `payload_src_r2.tex` in full;
`MILESTONE.md` in full. No file was unreadable. The digest was used for navigation only.

## Research and reasoning

**Setup.** The realization gives \(X_2=-\ell\zeta_1\), \(X_3=-\ell\zeta_2\) as multiplication operators
on \(\mathcal H=L^2(\mathbb R^2,\mathrm d^2\zeta)\) (appH L148/L158; the joint spectral measure of
\(X_2,X_3\) is \(|\psi|^2\,\mathrm d^2\zeta\), appH L1404). \(\mathfrak K=L^2(\mathbb C,\mathrm d^2\mathsf q)\)
(appH L1337). Both are \(L^2\) spaces of \(\sigma\)-finite measures, so the algebraic tensor product of
the dense simple-function subspaces maps isometrically onto the simple functions of the product
(\(\|\psi\otimes\varphi\|^2=\|\psi\|^2\|\varphi\|^2=\int\!\!\int|\psi(\zeta)|^2|\varphi(\mathsf q)|^2\,
\mathrm d^2\zeta\,\mathrm d^2\mathsf q\)) and extends to the canonical unitary
\(U:\mathcal H\otimes\mathfrak K\to L^2(\mathbb R^2\times\mathbb C,\mathrm d^2\zeta\,\mathrm d^2\mathsf q)\).

**Step 1 (the pair becomes multiplication by \(\zeta\)-only symbols).** Under \(U\),
\(X_2\otimes1=U(X_2\otimes1)U^*=M_{-\ell\zeta_1}\) and \(X_3\otimes1=M_{-\ell\zeta_2}\): multiplication
by functions of \(\zeta\) alone; the \(\mathsf q\) factor drops out of every joint spectral construction.
This is a construction on \(\mathcal H\otimes\mathfrak K\); it does not invoke \(\mathcal Y\) or the
transport relation.

**Step 2 (factorization of the joint spectral measure).** For a Borel set \(\Sigma\subset\mathbb R^2\),
the projection onto the joint spectral subspace \(\{(-\ell\zeta_1,-\ell\zeta_2)\in\Sigma\}\) is
multiplication by the indicator \(1_\Sigma(-\ell\zeta_1,-\ell\zeta_2)\), a function of \(\zeta\) alone;
on \(\mathcal H\) the same indicator is \(E(\Sigma)\), the joint spectral measure of \(X_2,X_3\). Hence
\(U(E(\Sigma)\otimes1)U^*\) is exactly the product-space projection. The family \(\Sigma\mapsto E(\Sigma)\otimes1\)
is a projection-valued measure (each term is a projection; countable additivity is inherited from \(E\)
through the isometry \(U\)) and integrates the coordinate functions to the pair
(\(\int x_2\,\mathrm d(E\otimes1)=X_2\otimes1\), likewise \(x_3\)). A joint spectral measure of a
commuting pair is unique: two joint PVMs integrate every polynomial to the pair, polynomials are dense
in \(C_b\) of the joint spectrum by Stone-Weierstrass, and the induced measures are regular, so they
coincide. Therefore the joint spectral measure of \((X_2\otimes1,X_3\otimes1)\) is \(E\otimes1\), and
\[
f(X_2\otimes1,X_3\otimes1)=\int f\,\mathrm d(E\otimes1)=\Bigl(\int f\,\mathrm dE\Bigr)\otimes1=f(X_2,X_3)\otimes1
\]
on the maximal domain \(\{\psi:\int|f|^2\,\mathrm d\langle E\otimes1\,\psi,\psi\rangle<\infty\}\). The
origin is a single point of \(\mathbb R^2\), Lebesgue-null, hence null in the joint measure
(appH L1404 records the same for the Pfaffian zero set), so \(f\) may be redefined there freely and the
maximal class is every Borel function on \(\mathbb R^2\setminus\{0\}\).

**Step 3 (the entries are in the class).** The nonzero entries of \(\hat\Theta^{-1}\) are
\(\hat\Theta^{-1}_{02}=\zeta_1/(\ell^2|\zeta|^2)\), \(\hat\Theta^{-1}_{13}=-\zeta_1/(\ell^2|\zeta|^2)\),
\(\hat\Theta^{-1}_{03}=\zeta_2/(\ell^2|\zeta|^2)\), \(\hat\Theta^{-1}_{12}=\zeta_2/(\ell^2|\zeta|^2)\)
(appH L1491-1494; re-derived symbolically, checks B4-B6). As functions of \((x_2,x_3)\) they are
\(g_{02}=-x_2/(\ell(x_2^2+x_3^2))\) and analogues (checks B7-B9), rational with denominator vanishing
only at the origin (check B10: denominator \(=\ell^2|\zeta|^2\), a positive multiple for \(\ell>0\),
nonzero at four sample points of the annulus), hence smooth on \(\mathbb R^2\setminus\{0\}\).

**Step 4 (Corollary 1, the inverse step).** \(D=C_c^\infty(\zeta\neq0)\) is dense in \(\mathcal H\) and
left invariant by every \(X_k\) and every entry of \(\hat\Theta^{-1}\) (appH L1405; re-checked, D1/D3).
\(D\otimes\mathfrak K\) is dense in \(\mathcal H\otimes\mathfrak K\) (algebraic tensor of dense
subspaces). On product vectors \((A\otimes1)(B\otimes1)=(AB)\otimes1\), so the \(H\)-side identity
\(\sum_m\hat\Theta^{-1}_{km}\hat\Theta_{ml}=\delta_{kl}\,\mathbb 1\) (from \(\hat\Theta^2=-\operatorname{Pf}\hat\Theta\,\mathbb 1\)
and \(\hat\Theta^{-1}=-\hat\Theta(\operatorname{Pf}\hat\Theta)^{-1}\), appH L1398-1403; all 16 entries
verified both sides, checks B11-B12) transfers to
\(\sum_m(\hat\Theta^{-1}_{km}\otimes1)(\hat\Theta_{ml}\otimes1)=\delta_{kl}\,\mathbb 1\) on \(D\otimes\mathfrak K\).
Uniqueness among multiplication-type operators: at each \(\zeta\neq0\) the pointwise system
\(\sum_m h_{km}(\zeta)\hat\Theta_{ml}(\zeta)=\delta_{kl}\) has the unique solution \(h=\hat\Theta(\zeta)^{-1}\),
because \(\det\hat\Theta(\zeta)=(\operatorname{Pf}\hat\Theta(\zeta))^2=\ell^8|\zeta|^4\neq0\)
(\(\operatorname{Pf}\hat\Theta=\ell^2(X_2^2+X_3^2)=\ell^4|\zeta|^2\), appH L150; checks B1-B3, and the
\(4\times4\) pointwise inverse verified numerically, N3). A vector with \(\psi(0)\neq0\) is outside the
domain of \(\hat\Theta^{-1}\) (log divergence, appH L1404; tooth D4/N6), so the invariant domain is the
correct working domain. The inverse step of appH L1433 is thus derived on \(D\otimes\mathfrak K\).

**Step 5 (Corollary 2, the transfer identity).** With the inverse step derived, every factor of
\(K_0[H]=\sum_{k,l}(\hat\Theta^{-1})_{kl}X_k[X_l,H]\) (any reversal-symmetric order) transports through
\(\mathcal Y\): \(X_k\mapsto X_k\otimes1\) (transport relation, appH L1346/L1476); \([X_l,\cdot\,]\mapsto
[X_l\otimes1,\cdot\,]\) (bilinear extension, appH L1477); \((\hat\Theta^{-1})_{kl}\mapsto(\hat\Theta^{-1})_{kl}\otimes1\)
(the theorem, on the invariant domain). Products multiply through the unitary:
\(\mathcal Y(A\otimes1)\mathcal Y^*\,\mathcal Y(B\otimes1)\mathcal Y^*=\mathcal Y(AB\otimes1)\mathcal Y^*\)
since \(\mathcal Y^*\mathcal Y=\mathbb 1\). Summing over \(k,l\) with the order weights gives
\(K_0[\mathcal Y(H\otimes1)\mathcal Y^*]=\mathcal Y(K_0[H]\otimes1)\mathcal Y^*\) as stated at appH
L1435-1439, for every reversal-symmetric order, with no adopted datum. The one-particle reading of the
trace (appH L1434) remains an input: the transfer identity is an operator identity on the fluctuations,
not an identification of the charge with \(\mathrm d\Gamma_{\mathrm F}(k)\).

**Step 6 (honesty tooth; the bounded negative stands).** The transport is a Lie-algebra homomorphism on
the real span \(L\). For the multiplication operator \(M_g\) on \(\mathcal H\) with \(g\) nonlinear,
\(\mathcal Y^{-1}\mathrm{ad}_{M_g}\mathcal Y\neq M_g\otimes1\): in the kernel coordinates
\((u,\mathsf q)\) (with \(\zeta=(1+\mathsf q)u\), \(\zeta'=\mathsf q u\), appH L1337-1340), the
commutator kernel multiplier is \(g(\zeta)-g(\zeta')=g((1+\mathsf q)u)-g(\mathsf q u)\), which equals
\(g(u)\) for all \(u,\mathsf q\) only for linear \(g\) (Cauchy additivity). For \(g(\zeta)=\zeta_1^2\):
\(u_1^2(1+2\mathsf q_1)\neq u_1^2\) (symbolic check E2; numerical N5a, max error 2). The map of the
theorem agrees with the transport relation on the span of \(X_2,X_3\) (both give \(X_k\otimes1\)) and
supplies the inverse step, but it is not a consequence of the transport; the item-186 negative ("not
derivable from the transport", class: transport for generators + faithfulness on \(C_c^\infty(\zeta\neq0)\)
+ \(\hat\Theta\) as at appH L1398 + \(L\) the real constant-coefficient span) is respected: this
derivation is independent of the transport and does not re-attempt the negative in class.

**Comparison with the original target.** The original target (edge) asked to state the calculus with
src and to state adopt-vs-prove. This package proves it (derivation-grade), making reading (i) of the
item-183 input list fully derived (first half item 186, inverse step this package) and turning appH
L1433/L1437 unconditional within the rank-4 construction. It does not close the edge's "closable as the
K_0 / H_D identification" clause: the Missing step (appH L1523-1530) also needs the error-controlled
identification with \(H_D\) or \(U_{\mathrm{ent}}\), which no source names.

## Claim classification

- **Established (this package, derived):** the factorization theorem (Steps 1-2); the entry rationality
  and smoothness (Step 3, checks B4-B10); Corollary 1 with its uniqueness scope (Step 4, checks B11-B12,
  N3-N4); Corollary 2 (Step 5); the non-transportability tooth (Step 6, checks E2/E3, N5a).
- **Established in the manuscript, re-used:** the realization \(X_2=-\ell\zeta_1\), \(X_3=-\ell\zeta_2\)
  (appH L148/L158); \(\hat\Theta\) entries and \(\hat\Theta^2=-\operatorname{Pf}\hat\Theta\,\mathbb 1\)
  (appH L1398); the \(H\)-side inverse (appH L1399-1403); the invariant domain (appH L1405); the
  transport relation (appH L1346, L1476-1477); the commutator-matrix uniqueness (appH L1483-1487,
  item 186).
- **Conditional:** none new. The corollaries are derivations conditional on the manuscript's existing
  integrated rank-4 data, which are established within the rank-4 construction, not premises of Problem
  A's unresolved target.
- **Input (unchanged):** the one-particle trace reading, the order weight \(\mathsf o\), the
  normalization \(-\mathrm iK_0\), the class of \(H_{\mathrm{quad}}\), the vacuum, the dictionary
  assumption.
- **Unresolved:** the Problem A Missing step (error-controlled identification with \(H_D\) or
  \(U_{\mathrm{ent}}\)); the content of the one-particle operator; the selection of \(\mathsf o\) and
  the vacuum.
- **Literature:** none cited. The joint spectral measure factorization, the uniqueness of the joint PVM
  and the canonical \(L^2\otimes L^2\) identification are standard spectral theory; the payload is
  self-contained (no \(\bib\) entry exists for the needed functional-analysis texts; the item-186
  payload was citation-free). Nothing in the payload depends on an unverified external claim.

## Proposed changes

**File**: `chapters/appH-microscopic-proofs.tex` (insert-only; one new paragraph; no sentence replaced).

**Anchor** (unique, verified twice this session: the two-line anchor occurs once; the single-line
heading `\paragraph{Missing step.}` occurs 9 times, so the two-line form is the anchor):

```latex
\paragraph{Missing step.}
An error-controlled identification of the algebraic inclusion generated
```

**Preceding context (kept unchanged)**: the item-186 paragraph ends with its closer
(appH L1521): "They do not derive the content of the one-particle operator, ... and close nothing in
Problem~A." then a blank line (L1522). The payload is inserted between the blank line and the anchor,
preserving the blank-line join.

**Following context (kept unchanged)**: the whole Missing-step paragraph (appH L1523-1530) and
`\section{Problem B: replica Ward identity}` (L1532) stay as written.

**Payload** (inserted before the anchor; occupies POST lines 1523-1547; the anchor moves L1523 -> L1548;
every passage at or above the insertion point shifts +25; passages before are unchanged):

```latex
\paragraph{The factorwise joint functional calculus on the product space.}
Keep the background with its signs \(w_k\), the realization of the rank-\(4\) algebra on \(\mathcal H=L^2(\mathbb R^2,\mathrm d^2\zeta)\), the unitary \(\mathcal Y\), the multiplicity space \(\mathfrak K=L^2(\mathbb C,\mathrm d^2\mathsf q)\), the coordinates \(X_2=-\ell\zeta_1\) and \(X_3=-\ell\zeta_2\), the bivector \(\hat\Theta\) with the entries \(\hat\Theta^{-1}_{kl}\) of the paragraph on the charge \(K_0\), and the domain \(D\) of smooth functions of compact support in \(\zeta\neq0\).
The datum that the preceding paragraph names is not an adoption.
Both factors are \(L^2\) spaces, so the canonical unitary identifies \(\mathcal H\otimes\mathfrak K\) with \(L^2(\mathbb R^2\times\mathbb C,\mathrm d^2\zeta\,\mathrm d^2\mathsf q)\), and under it \(X_2\otimes1\) and \(X_3\otimes1\) are multiplication by \(-\ell\zeta_1\) and \(-\ell\zeta_2\), functions of \(\zeta\) alone.
For a Borel set \(\Sigma\subset\mathbb R^2\), the projection onto the joint spectral subspace \(\{(-\ell\zeta_1,-\ell\zeta_2)\in\Sigma\}\) is multiplication by the indicator function, a function of \(\zeta\) alone; these projections form a projection-valued measure and integrate \(X_2\otimes1\) and \(X_3\otimes1\), and a joint spectral measure of a commuting pair is unique, so the joint spectral measure of the pair is \(E\otimes1\), with \(E\) the joint spectral measure of \(X_2\) and \(X_3\) on \(\mathcal H\).
Hence, on the maximal domain,
\[
f(X_2\otimes1,X_3\otimes1)=f(X_2,X_3)\otimes1
\]
for every Borel \(f\) on \(\mathbb R^2\setminus\{0\}\), the origin being a single Lebesgue-null point of the joint measure; the entries of \(\hat\Theta^{-1}\) are rational in \((x_2,x_3)\) and smooth on \(\mathbb R^2\setminus\{0\}\), hence in this class.
On \(D\otimes\mathfrak K\), dense in \(\mathcal H\otimes\mathfrak K\), the product rule \((A\otimes1)(B\otimes1)=(AB)\otimes1\) on product vectors carries the inverse identity of the paragraph on the charge \(K_0\) to the tensor side,
\[
\sum_m(\hat\Theta^{-1}_{km}\otimes1)(\hat\Theta_{ml}\otimes1)=\delta_{kl}\,\mathbb 1,
\]
and among multiplication-type operators the inverse is unique at every \(\zeta\neq0\), because \(\det\hat\Theta=(\operatorname{Pf}\hat\Theta)^2=\ell^8|\zeta|^4\neq0\) there; the inverse step of the charge paragraph, that the inverse of the coefficient matrix of the commutator map is \(\hat\Theta^{-1}\otimes1\), is therefore derived on \(D\otimes\mathfrak K\), not adopted.
The transfer identity of the charge paragraph then holds as stated for every reversal-symmetric order: each factor transports, \(X_k\) to \(X_k\otimes1\) by the transport relation, \([X_l,\cdot\,]\) to \([X_l\otimes1,\cdot\,]\) by bilinearity, and \((\hat\Theta^{-1})_{kl}\) to \((\hat\Theta^{-1})_{kl}\otimes1\) by the calculus above, and products multiply through \(\mathcal Y\),
\[
\mathcal Y(A\otimes1)\mathcal Y^*\,\mathcal Y(B\otimes1)\mathcal Y^*=\mathcal Y(AB\otimes1)\mathcal Y^*,
\]
since \(\mathcal Y\) is unitary.
The second reading of the input list, the one-particle reading of the trace, remains an input, as do the order weight, the normalization, the class of \(H_{\mathrm{quad}}\) and the vacuum.
The calculus does not follow from the transport as a homomorphism, and the bounded negative of the preceding paragraph stands within its class: for the multiplication operator \(M_g\) with \(g(\zeta)=\zeta_1^2\), the transported commutator of \(M_g\) has kernel multiplier \(g((1+\mathsf q)u)-g(\mathsf q u)=u_1^2(1+2\mathsf q_1)\), not \(g(u)=u_1^2\), so \(\mathcal Y^{-1}\mathrm{ad}_{M_g}\mathcal Y\neq M_g\otimes1\); the map agrees with the transport relation on the span of \(X_2\) and \(X_3\) and is a construction on \(\mathcal H\otimes\mathfrak K\) independent of the transport.
These are a construction of the factorwise joint functional calculus from the tensor-product structure of the two \(L^2\) factors, the transfer of the inverse identity by the product rule, and exact symbolic and numerical checks.
They do not derive the content of the one-particle operator, select \(\mathsf o\) or the vacuum, treat a regulated trace, interactions or symbols of higher degree, identify \(-\mathrm iK_0\) or \(\mathrm d\Gamma_{\mathrm F}(k)\) with \(H_D\) of Definition~\ref{def:rhoD} or with \(U_{\mathrm{ent}}\) of Definition~\ref{def:Uent}, derive the dictionary assumption, and close nothing in Problem~A.
```

**Byte accounting** (from the generator run, `splice-r1.txt`):
PRE sha1 `115134448629be2e85bfa6c69df589a1913951b2`, 1,145,877 B; payload sha1
`790ac97b15d3ee618dd97df865bdc75359aa8d66`, 4,467 B (25 CRLF); POST sha1
`e2997accf1c81574725164dd6f560b23aa16e1f7`, 1,150,344 B = PRE + 4,467 B. The anchor is unique before
and after; the written spliced file matches the computed POST.

**Labels used**: `\ref{def:rhoD}`, `\ref{def:Uent}` (both exist; verified by the kit's label guard
against all chapter labels; the same two refs are used at appH L1451 and L1521). No new label is added.

**Stale passages elsewhere**: none edited. Two integrated sentences record the inverse step /
commutator-matrix reading as an input (appH L1434 "is an input"; appH L1449 input list). The new
paragraph records the derivation explicitly ("is therefore derived ... not adopted"), continuing the
precedent set by item 186, whose paragraph (appH L1487) likewise records the first half of the same
reading as derived while appH L1434/L1449 stay as written. The item-186 closer (appH L1521) "do not
adopt the factorwise functional calculus as a theorem" remains true of that paragraph; this package
proves the datum rather than adopting it. The item-186 sentence appH L1497 ("Adopting it ... extends the
transport rather than following from it") is not falsified: the map agrees with the transport on the
span of \(X_2,X_3\), extends its reach to the inverse, and does not follow from it (tooth).

## Verification scripts

All scripts are under the proposal folder (byte-identical copies also in `scratch/gk187/`; hashes
recorded below). Symbolic output is a check, not a proof.

- `s187_core.py` (sha1 `d2a19fbc92e78159f65b05d931cc63e303a585dd`) — symbolic suite, 32 PASS / 0 FAIL /
  5 teeth. A1-A8: realization and \(\hat\Theta\) entries. B1-B14: Pfaffian \(=\ell^2(X_2^2+X_3^2)=\ell^4|\zeta|^2\);
  \(\hat\Theta^2=-\operatorname{Pf}\hat\Theta\,\mathbb 1\); inverse entries; both 16-entry matrix-inverse
  identities; teeth: sign-flipped inverse fails, no linear replacement of \(\zeta_1/|\zeta|^2\) exists.
  C1-C3: factorization (zeta-only, no \(\mathsf q\)-dependence, pointwise reduction). D1-D4: domain,
  invariance, null set; tooth: log divergence of the inverse-domain integral. E1-E3: transport teeth
  (linear agrees; \(g=\zeta_1^2\) gives \(u_1^2(1+2\mathsf q_1)\neq u_1^2\); additivity fails).
  Output: `s187_core-out.txt` (32 PASS, 0 FAIL, 5 teeth fired).
- `s187_tensor.py` (sha1 `741b719a522c686af1b4166202622fa62dca2989`) — numerical suite, 7 PASS /
  0 FAIL / 2 teeth. N1: joint PVM factorization \(E\otimes1\) on 20 random rectangles (max err 0).
  N2: calculus factorization on random Borel \(f\) (max err 0). N3: pointwise \(4\times4\) inverse
  matches the rational formulas (50 random \(\zeta\neq0\), max err 4.4e-16). N4: tensor inverse identity
  on \(|\zeta|\ge1/2\) (max err 2.2e-16). N5a/N5b: transport teeth (nonlinear fails, max err 2; linear
  exact). N6: log-divergence tooth. Output: `s187_tensor-out.txt` (7 PASS, 0 FAIL, 2 teeth fired).

**Reproduction pack** (run from the repo root):

```
python proposals/187-a-rank4-factorwise-functional-calculus/s187_core.py
python proposals/187-a-rank4-factorwise-functional-calculus/s187_tensor.py
python proposals/187-a-rank4-factorwise-functional-calculus/make187_r1.py
python scripts/payload_kit.py cert C:/Users/redgi/AppData/Local/Temp/gk187-cert chapters/appH-microscopic-proofs.tex=proposals/187-a-rank4-factorwise-functional-calculus/appH-spliced-r1.tex --probe "factorwise joint functional calculus on the product space"
```

Expected invariant outputs:
- `s187_core.py`: last line `s187_core: 32 PASS, 0 FAIL, 5 teeth fired`; exit code 0.
- `s187_tensor.py`: last line `s187_tensor: 7 PASS, 0 FAIL, 2 teeth fired`; exit code 0.
- `make187_r1.py`: `payload guards: CLEAN`; all 21 kit `CTRL-* FIRED`; the escape-survival,
  anchor-uniqueness and blank-line-join controls fire; `POST sha1 e2997acc... 1150344 B (PRE + 4467 B)`.
- `cert`: `CERT PASS`; `Overfull hbox: total 0, > 2.0pt 0`; `undefined citations: 0, undefined
  references: 0, multiply defined: 0`; probe count 1; `git diff --check rc=0`; control `FIRED`;
  `Output written: 521 pages`. The cert scratch directory is outside the repository and was removed
  after the run.

Right-margin discipline: the certificate reports 0 Overfull \hbox above 2pt (0 total), so the payload
adds no breach.

## Decisions Taken

1. **PROVE, not adopt** (the fallback recorded in the edge is not needed). The proof route is available
   and stronger: the factorization theorem constructs the map, so no adoption datum is introduced and
   no Decisions-Taken scope clarification is needed. Rejected alternative: adoption under
   review-186-r1 L50 authority — kept only as the labelled fallback, unused.
2. **Anchor and insertion point**: insert before the unique two-line Missing-step anchor (after the
   item-186 paragraph), insert-only, no sentence replaced. Rejected: editing the item-186 paragraph or
   the appH L1434/L1449 input sentences — minimal-change discipline; the new paragraph records the
   derivation explicitly, following the item-186 precedent for the first half of the same reading.
3. **No citations**: the proof is self-contained standard spectral theory; the bib carries no
   functional-analysis reference and the item-186 payload was citation-free. Rejected: importing
   Reed-Simon/Kadison-Ringrose — would require new bib entries and is not needed for a self-contained
   argument.
4. **Scope boundaries respected**: the von Neumann extension (edge `A.map.rank4-k0-transport-vn-extension`,
   rank 3), the trace-lifting question (rank 4), the order-weight principle (rank 5) and the unrouted
   ordering-datum lead (appH L1519) are NOT bundled; the payload makes no claim about them.
5. **Uniqueness scope**: the inverse-uniqueness claim is restricted to multiplication-type operators on
   \(D\otimes\mathfrak K\) (the pointwise-system argument); no claim of uniqueness among all operators.
6. **The payload does not claim** that the matrix dynamics or the Fock structure selects \(H_{\mathrm{quad}}\)
   within the class; the selection remains carried by the item-185/186 conditional specification.
7. **No label change proposed** (see Status-label recommendation).

## Milestone assessment

Candidate **trigger 1** of MILESTONE.md: the package derives (does not assume) an important remaining
step recorded in the problem-ledger appendix — the factorwise joint functional calculus is the gap
recorded at post110_note (b) ("the factorwise joint functional calculus / the second half of reading
(i)"), and its derivation completes reading (i) of the item-183 input list, one hop from the Missing
step. It does **not** close Problem A (the Missing step, error-controlled identification with \(H_D\) or
\(U_{\mathrm{ent}}\), remains), does not change any label (triggers 3-5 do not apply; no merged claim
found wrong; the item-186 bounded negative stands, not extended), and introduces no structural change.
The gatekeeper decides whether the candidate trigger applies.

## Status-label recommendation

None. Problem A stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL
(appH L15-20, re-read live). The new paragraph records evidence for the second half of reading (i);
this is ledger evidence, not a status, priority or completion-classification change. The Chapter 17
critical-path set (A, B, C, D1, E, F, G-derived, N) is unchanged.

## Author decision needed

None.

## Remaining open step

The Problem A Missing step (appH L1523-1530): an error-controlled identification of the algebraic
inclusion generated by \(K_0\) (or of \([\hat X,\Phi]\)) with the modular Hamiltonian \(H_D\) of a
causal diamond, or with the mutual-information functional \(U_{\mathrm{ent}}[I(A:B)]\), for the general
(non-quadratic) matrix model before the composite metric is defined. This package supplies the
factorwise-calculus datum that reading (i) consumes; it does not touch the identification, the
one-particle content, \(\mathsf o\), the vacuum, or the dictionary assumption.

## Special instructions for the gatekeeper

- **Scope limits that must not be asserted**: the theorem is a construction on \(\mathcal H\otimes\mathfrak K\),
  not a transport extension (tooth E2/E3/N5a); the inverse-uniqueness claim is only among
  multiplication-type operators on \(D\otimes\mathfrak K\); the transfer-identity corollary is an operator
  identity on the fluctuations and does not identify the charge with \(\mathrm d\Gamma_{\mathrm F}(k)\);
  the one-particle trace reading, \(\mathsf o\), the normalization, the class of \(H_{\mathrm{quad}}\),
  the vacuum and the dictionary assumption remain inputs; nothing closes Problem A.
- **Re-check these derivations**: Step 2 (factorization of the joint PVM; uniqueness argument via
  polynomial density + regularity); Step 4 (transfer of the inverse identity by the product rule and
  the pointwise-system uniqueness); Step 5 (each-factor-transport chain for the transfer identity);
  Step 6 (the kernel-multiplier computation \(g((1+\mathsf q)u)-g(\mathsf q u)\) and its equality with
  \(g(u)\) only for linear \(g\)).
- **Consistency with the integrated text**: confirm the new paragraph does not contradict appH L1434,
  L1449, L1496-1497 or L1521 (the input-status sentences stay as written; the new paragraph records the
  derivation, following the item-186 precedent).
- **Re-run**: the four reproduction-pack commands above; expect the invariant outputs listed. The
  generator writes only inside the proposal folder; the cert scratch is outside the repository and was
  removed. No files outside the assigned folder were changed.