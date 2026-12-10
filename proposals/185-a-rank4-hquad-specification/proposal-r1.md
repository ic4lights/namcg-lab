# Proposal 185-a-rank4-hquad-specification, round 1

Target: frontier edge `A.map.rank4-k0-specify-hquad` (rank 2, Problem A critical-path slot 1) —
specify \(H_{\mathrm{quad}}\), the quadratic fluctuation Hamiltonian whose commutator with \(X_\nu\)
enters the \(K_0\) charge, for the rank-4 \(\mathcal A_{4,12}\) background with noncentral
\(\hat\Theta\), including its function class, and derive what the specification determines for
Problem A's modular map. Dispatch obligations (i)–(iv) from `reports/graph/frontier.yaml`
`post108_decision` (L64): state \(H_{\mathrm{quad}}\) as an object with src to
`eq:Smatrix` (ch03 L143) and the stationary point (appH L146–162); state why it is not \(S_2\)
(excluded at both signs, appH L1445–1446); state the class of \(H_{\mathrm{quad}}\) (a labelled
input at appH L1449); state what a negative looks like and its hypothesis class.

## Result

\(H_{\mathrm{quad}}\) for the rank-4 \(\mathcal A_{4,12}\) background is **specified**: with the
one-particle reading of the trace, \(H_{\mathrm{quad}}=\mathrm d\Gamma_{\mathrm F}(\mathsf h)\)
satisfies the modular comparison identity \(-\mathrm iK_0=\mathrm d\Gamma_{\mathrm F}(k)\) exactly
when its one-particle operator on the image of the \(G_-\) isometry is

\[\mathsf h=2k+c\,\mathbb 1=-\frac{2}{\ell}\bigl(\pm X_0+\gamma_2X_2+\gamma_3X_3\bigr)+c\,\mathbb 1,\qquad c\in\mathbb R,\]

with \(k\) the Euler-orbit modular charge of the target algebra (appH L1310). The factor \(2\) is
forced, not chosen: \(k\) is homogeneous of degree \(1\) for \(\varepsilon\) and the spread formula
(appH L1419) carries the factor \(\tfrac12\). The **function class** of \(H_{\mathrm{quad}}\) is the
affine symbol class \(f=2f_k+g\), \(f_k=-\tfrac1\ell(\pm x_0+\gamma_2x_2+\gamma_3x_3)\), with three
nested descriptions: (a) polynomial subclass, every reversal-symmetric order: \(g=c\); (b) \(\mathcal Q\)
at the Weyl order \(\mathsf o=\tfrac12\): every \(u_{ab}\) of \(g\) homogeneous of degree \(-a-b\)
(= the second characterization at appH L1443); (c) **new unified lemma**, \(\mathcal Q\) at every
reversal-symmetric order \(\mathsf o\): the \(x_0\), \(x_1\) coefficients of \(g\) are homogeneous of
degree \(-1\), the \(x_0^2,x_0x_1,x_1^2\) coefficients of degree \(-2\), and
\(u_{00}=(1-2\mathsf o)\tfrac{\ell^2}{2}(u_{20}-u_{02})+\chi\) with \(\chi\) of degree \(0\); (c)
specializes to (a) and (b). Consequences derived: the canonical member is **order-weight
independent** (the \(S\)-term vanishes identically, so \(-\mathrm iK_0=k\) for every
reversal-symmetric \(\mathsf o\) — the modular comparison does not wait on the order-weight edge);
\(-\mathrm iK_0=\mathrm d\Gamma_{\mathrm F}(k)\) then holds for every reversal-symmetric order,
independently of the unselected field \(\mathsf e_\upsilon\); and \(2\pi(-\mathrm iK_0)=-\ln\Delta_{\mathcal M}\)
for every regular \(\mathcal M\) in the Euler sector, with \(\mathcal M_0\) the upper sign,
\(k=\) Weyl quantization of \(\zeta\cdot p\). The candidate class is disjoint from the excluded one:
\(S_2\) (one-particle operator \(\mathsf L_w\), degree \(2\)) fails at both signs, while admissible
members exist explicitly — so a negative would require the additional hypothesis that \(H_{\mathrm{quad}}\)
**is** the second variation of the matrix action, which is exactly the excluded hypothesis class.
This discharges one of the five labelled inputs at appH L1449 (the class of \(H_{\mathrm{quad}}\)),
conditionally, under the remaining labelled inputs. **Problem A stays OPEN; nothing is closed;
no status, priority or completion label changes.**

## Target and status

- Problem: **A** (the infrared dictionary), `sec:status-A`, appH L13; ledger label appH L16:
  "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label." Completion: PROGRAMME
  CONDITIONAL (ledger entry). Original target (ch17 L377–392): Assumption `ass:dictionary`
  (`eq:dict-again`: \([\hat X_\mu,\Phi]\leftrightarrow i\Theta_{\mu\nu}D^\nu\Phi\) plus
  higher-derivative corrections) is derived, or the other chains are re-derived without it; a
  derivation must specify the Hilbert space, Weyl map, continuum limit and error at each order.
  Gating: ch17 L671–676 — A and E are outside the item sequence and remove premises several items
  use; a derivation of B or F invoking `ass:dictionary` is DERIVED only after A.
- Critical-path set re-derived from the current manuscript this session (ch17 `sec:ch17-done`,
  L696–735): **A, B, C, D1, E, F, G-derived, N** (H, I, J optional, L688). Matches the dispatch
  snapshot; no discrepancy found.
- Exact target of this package: the named missing **data item** of the modular comparison, appH
  L1314–1317 ("\(H_{\mathrm{quad}}\) is not specified for this background ... A comparison therefore
  needs a quadratic fluctuation Hamiltonian \(H_{\mathrm{quad}}\) about this background, an isometry
  from \(\mathcal H_-\) into the one-particle space of the fluctuations ..., and the one-particle
  operator of \(K_0\) restricted to its image"), plus the "class of \(H_{\mathrm{quad}}\)" input of
  appH L1449. This is frontier edge `A.map.rank4-k0-specify-hquad` (rank 2; the comparison half of
  the edge is `blocked-by` this edge per `frontier.yaml` L544–545).
- Dependencies: item 179 (Euler-element classification and the comparison requirement, integrated,
  appH L1255–1321); item 182 (fluctuation one-particle space and isometries, integrated, appH
  L1323–1394, with unselected inputs \(\mathsf e\), \(\mathsf e_\upsilon\), \(\mathfrak K_>\));
  item 183 (\(K_0\) at the operator bivector, spread formula, transfer, characterization,
  integrated, appH L1396–1451, with five labelled inputs at L1449 and the \(S_2\) exclusion at
  L1445–1446). Normalization: the real charge is \(-\mathrm iK_0\) (item-183 M3 correction,
  integrated at appH L1429 and L28; every \(K_0\) comparison in this proposal is read that way).
- Classification of this package's outcome: **PROGRAMME-CONDITIONAL** input supply — a conditional
  specification of one data item and one labelled input. It is not the Problem A Missing step
  (appH L1453–1460: the error-controlled identification with \(H_D\) or \(U_{\mathrm{ent}}\)),
  which remains open and untouched.

## Source reading

**Digest + targeted reads** (not a full scan). `python scripts/make_digest.py --check` printed
`DIGEST CURRENT`, but per the standing memory note this check is vacuous on the permanently dirty
tree; my anchor-critical freshness evidence is the direct re-hash of the target file, done twice
this session: `chapters/appH-microscopic-proofs.tex` sha1
`38279a92bdf076cc44f5c150f7f734c312cd4bf6`, 1,133,859 B — equal to the item-183 r2 POST pin in
`proposals/183-a-rank4-k0-noncentral-theta/review-r2.md`, i.e. the working tree carries the
uncommitted item-183 r2 integration. No unreadable files.

Read in full this session or immediately pre-compaction (same task):

- appH Problem A ledger entry, all passages relied on: L13–28 (label, \(K_0\) display L26, M3
  normalization L28); L140–169 (rank-4 stationary point, symbols \(x_k\), \(S\), Weyl pairs);
  L1146–1160 (\(\mathcal H_-\), \(\mathcal L\)); L1255–1321 (Euler elements: classification,
  \(\mathcal M_0\), comparison requirement L1307–1312, missing-data paragraph L1314–1317);
  L1323–1394 (item 182: \(S_2\), \(\mathcal Y\), \(\mathfrak h_{\mathrm{fl}}\), isometries L1376–1381);
  L1396–1451 (item 183 payload: \(\hat\Theta^{-1}\), six orders, spread formula L1419,
  \(K_0[\ln h_{\mathrm P}]=\mathrm i\) L1427, transfer L1434–1439, characterization L1442–1447,
  inputs L1449, scope L1450–1451); L1453–1460 (Missing step). Plus greps at L1146–1385 and
  L5477 (no other use sites bearing on these claims).
- `chapters/ch17-agenda.tex`: L370–397 (Problem A statement), L660–681 (gating), L682–739
  (completion criterion, critical-path list, H/I/J optional).
- `chapters/ch03-matrix-action.tex` L135–164 (`eq:Smatrix`, L142–157).
- `chapters/ch06-entanglement-equilibrium.tex` L120–169, L285–314 (`def:rhoD` L133, `def:Uent`
  L293 — labels re-verified with `scripts/label_index.py` this session).
- `MILESTONE.md` (full), `proposals/183-a-rank4-k0-noncentral-theta/review-r2.md` (full,
  pre-compaction; M3 ruling and avenue 2 re-checked this session), `proposal-r2.md` (pre-compaction;
  conventions reused), `reports/graph/frontier.yaml` (edge record L530–710 pre-compaction;
  `post108_decision` L64 and edge notes L544–545, L585, L594 re-grepped this session),
  `reports/ledger.md` item-183 block (pre-compaction), `reports/sme-scout-20261206-2337.md`
  (pre-compaction; leads only, see Research and reasoning), `scratch/digest.md` (pre-compaction).
- `scripts/payload_kit.py` (guards, splice and cert semantics, read in full this session),
  `scripts/label_index.py` runs for `eq:Smatrix`, `eq:appB-BW`, `def:rhoD`, `def:Uent`.

Rule 3(c) note: this package adds a conditional paragraph and corrects one stale sentence; it
changes no definition, no assumption, no ledger label and no scope statement. Whether the P2
sentence (a missing-data statement inside the item-179 paragraph) counts as a "status passage"
under source-reading rule 3(c) is the gatekeeper's call; I claim no full scan.

## Research and reasoning

All objects below are from the integrated text; line references are appH unless stated.

### 0. Objects and the comparison target

- \(X_k=\mathrm i\ell E_k\) on \(L^2(\mathbb R^2)\); Weyl symbols \(x_0=-\ell\zeta\cdot p\),
  \(x_1=\ell(\zeta_1p_2-\zeta_2p_1)\), \(x_2=-\ell\zeta_1\), \(x_3=-\ell\zeta_2\) (L156);
  \(X_k=Q(x_k)\) (L154–157); \([X_k,X_l]=\mathrm i\hat\Theta_{kl}\),
  \(\hat\Theta_{kl}=\ell c_{kl}{}^mX_m\) (L1398).
- Spread formula (L1417–1423): for \(H=Q(f)\), \(f\in\mathcal Q\) (L1416), every reversal-symmetric
  order with weight \(\mathsf o\),
  \(K_0[H]=\tfrac{\mathrm i}{2}Q(\varepsilon f)+(1-2\mathsf o)\tfrac{\mathrm i}{2}Q(S_{kl}\partial_k\partial_lf)\),
  \(S_{kl}\partial_k\partial_lf=\ell^2(u_{20}-u_{02})\); hence at the real-charge normalization,
  \(-\mathrm iK_0[Q(f)]=\tfrac12\varepsilon f+\tfrac{1-2\mathsf o}{2}\ell^2(u_{20}-u_{02})\) as symbols.
- Charge \(k=-\tfrac1\ell(\pm X_0+\gamma_2X_2+\gamma_3X_3)\) on \(\mathcal H_-\) (L1310), symbol
  \(f_k=-\tfrac1\ell(\pm x_0+\gamma_2x_2+\gamma_3x_3)\); \(\mathcal H_-=L^2(\{\zeta_1>0\})\) (L1146).
- Comparison target (L1307–1312): \(2\pi(-\mathrm iK_0)=-\ln\Delta_{\mathcal M}\) for a regular
  von Neumann algebra \(\mathcal M\) with \(\Psi_{\mathrm F}\) cyclic and separating reduces, when
  \(-\mathrm iK_0\) is \(\mathrm d\Gamma_{\mathrm F}\) of an operator in the span of
  \(X_0,X_2,X_3\), to the one-particle identity \(-\mathrm iK_0=\mathrm d\Gamma_{\mathrm F}(k)\).
- Characterization (L1442–1447, item 183): polynomial subclass, every reversal-symmetric order:
  \(-\mathrm iK_0[H]=k\) exactly if \(H=2k+c\,\mathbb 1\); \(\mathcal Q\) at \(\mathsf o=\tfrac12\):
  exactly if every coefficient of \(f+\tfrac2\ell(\pm x_0+\gamma_2x_2+\gamma_3x_3)\) at \(x_0^ax_1^b\)
  is homogeneous of degree \(-a-b\) in \((x_2,x_3)\). And L1447: the identity holds exactly when the
  one-particle operator of \(H_{\mathrm{quad}}\) is twice the charge \(k\), up to a constant, and
  \(K_0\) selects no charge of its own.
- Transfer (L1434–1439): one-particle reading (input): for \(H_{\mathrm{quad}}=\mathrm d\Gamma_{\mathrm F}(\mathsf h)\)
  over \(\mathfrak h_{\mathrm{fl}}\), \(K_0=\mathrm d\Gamma_{\mathrm F}(K_0[\mathsf h])\); and
  \(K_0[\mathcal Y(H\otimes1)\mathcal Y^*]=\mathcal Y(K_0[H]\otimes1)\mathcal Y^*\), so the isometry
  \(\psi\mapsto\mathcal Y(\psi\otimes\mathsf e)\) carries \(K_0[H]\) on \(\mathcal H_-\) to
  \(\mathfrak h_{\mathrm{fl}}\) whenever \(K_0[H]\) leaves \(\mathcal H_-\) invariant.
- Exclusion (L1445–1446): with \(\mathsf L_w=\sum_lw_lX_l^2\), \(w_0=w_1\), \(-\mathrm iK_0[\mathsf L_w]=\mathsf L_w\)
  for every reversal-symmetric order — degree \(2\), outside the span of the \(X_k\) — so
  \(-\mathrm iK_0=\mathrm d\Gamma_{\mathrm F}(k)\) fails for both signs and all \(\gamma_2,\gamma_3\)
  if \(S_2\) is used as \(H_{\mathrm{quad}}\).

### 1. The specification is forced (dispatch obligation 1)

\(\varepsilon f_k=f_k\) (\(f_k\) homogeneous of degree \(1\)). For \(\mathsf h=2k+c\,\mathbb 1\),
symbol \(f=2f_k+c\): \(\varepsilon f=2f_k\); \(u_{20}=u_{02}=0\), so the \(S\)-term vanishes
identically and the spread formula gives \(K_0[\mathsf h]=\mathrm iQ(f_k)=\mathrm i k\) (linearity
of \(Q\), \(Q(x_k)=X_k\)), i.e. \(-\mathrm iK_0[\mathsf h]=k\) **for every reversal-symmetric
\(\mathsf o\)** (script §2: \(\mathsf o\in\{0,\tfrac12,1,\tfrac32\}\) and symbolic \(\mathsf o\)).
The factor \(2\) is forced: it is the unique coefficient with
\(\tfrac12\cdot(\text{coefficient})\cdot\varepsilon f_k=f_k\). Conversely, for polynomial \(f\) of
degree \(\le2\), \(\tfrac12\varepsilon f=f_2+\tfrac12f_1\) and the \(S\)-term is constant (L1442);
degree separation forces \(f_2=0\) (\(\varepsilon\) acts as \(\times2\), injective, on degree-2
homogeneous polynomials), \(f_1=2f_k\) (coefficient comparison), and \(c\) free (\(K_0[c\,\mathbb 1]=0\):
"K_0 selects no charge of its own"). So the characterization at L1443 is reproduced from the spread
formula, with the factor-2 mechanism made explicit (script §3–4). Under the one-particle reading,
this **is** the specification of \(H_{\mathrm{quad}}\): \(\mathsf h=2k+c\,\mathbb 1\) on the image of
the isometry.

Src to the matrix theory (obligation 1): the matrices supply the data through the stationary point
of `eq:Smatrix` (ch03 L142–157; appH L146–162) — the coordinates \(X_k\), hence \(k\), and the
bivector \(\hat\Theta\), hence \(K_0\) — but not the selection within the admissible class, which
the modular comparison target (L1307–1312) fixes. **No circularity**: \(k\) comes from the item-179
Euler classification (L1296–1312), independent of \(K_0\) and \(H_{\mathrm{quad}}\); the
characterization (L1443–1447) is an iff criterion; \(H_{\mathrm{quad}}\) is the forced consequence.
The specification does not validate the target: whether the physically relevant \(\mathcal M\) is
regular with Euler-sector \(y\) is part of the open Missing step.

### 2. Order-weight independence of the canonical member

The \(S\)-term of \(f=2f_k+c\) vanishes identically (\(u_{20}=u_{02}=0\)), so
\(-\mathrm iK_0[\mathsf h]=k\) for every reversal-symmetric \(\mathsf o\) — no order-weight input
is needed for the canonical specification, and the comparison does not wait on frontier edge
`A.map.rank4-k0-order-weight-principle` (rank 3). The printed order alone still fails
(L1444: \(-\mathrm iK_0[2k]=k\mp2\mathrm i\), not reversal-symmetric); the specification lives
inside reversal-symmetric combinations, as does the characterization. (Sign detail of L1444 flagged
for the gatekeeper below; no claim here uses it.)

### 3. Unified all-orders lemma on \(\mathcal Q\) (new; the full function class)

For \(f=2f_k+g\) and any reversal-symmetric order, \(-\mathrm iK_0[Q(f)]=k\) is equivalent to the
symbol equation \(\tfrac12\varepsilon g+\tfrac{1-2\mathsf o}{2}\ell^2(u_{20}^g-u_{02}^g)=0\).
\(\varepsilon\) preserves the \((x_0,x_1)\)-grading and the \(S\)-term has grading \(0\), so the
equation decomposes (smooth coefficients; monomials \(x_0^ax_1^b\) with smooth coefficients are
linearly independent):

- grading \(j=1,2\) (independent of \(\mathsf o\)): \((\mathrm{Euler}_{23}+j)g_j=0\), i.e. the
  \(x_0,x_1\) coefficients of \(g\) are homogeneous of degree \(-1\), and the \(x_0^2,x_0x_1,x_1^2\)
  coefficients of degree \(-2\) in \((x_2,x_3)\);
- grading \(0\): \(\mathrm{Euler}_{23}u_{00}=(2\mathsf o-1)\ell^2(u_{20}-u_{02})\); since
  \(u_{20}-u_{02}\) is degree \(-2\) homogeneous (\(\mathrm{Euler}_{23}\) acts as \(\times(-2)\)),
  the general solution is \(u_{00}=(1-2\mathsf o)\tfrac{\ell^2}{2}(u_{20}-u_{02})+\chi\), \(\chi\)
  homogeneous of degree \(0\), smooth on \(\Omega=\{r^2>0\}\) (script lemma A1; concrete member at
  \(\mathsf o=1\): \(g=(x_0^2-\ell^2/2)/r^2\), verified, lemma A2).

Specializations: \(\mathsf o=\tfrac12\) gives \(\varepsilon g=0\), the second characterization at
L1443; the polynomial subclass (constant coefficients) forces \(g_1=g_2=0\) (a nonzero constant is
not homogeneous of negative degree) and then \(u_{00}=c\), the first characterization. So the lemma
contains both integrated characterizations and quantifies exactly how \(\mathsf o\) enters: only
through the degree-0 shift of \(u_{00}\) relative to \(u_{20}-u_{02}\). Relevance to the rank-3
edge: \(\mathsf o\) is not free for general symbols if the modular identity is required, but
admissibility of the canonical member (\(g=0\)) is \(\mathsf o\)-independent; the **principle**
selecting \(\mathsf o\) remains open.

### 4. Disjointness from \(S_2\); the negative form (obligations 2 and 4)

\(\mathsf L_w\): \(f_w=\sum_lw_lx_l^2\) is degree \(2\), the \(S\)-term is \(\ell^2(w_0-w_1)=0\) at
\(w_0=w_1\), and \(-\mathrm iK_0[f_w]=\tfrac12\varepsilon f_w=f_w=\mathsf L_w\) for every
reversal-symmetric order (script §5). The degree-2 part of \((\mathsf L_w-f_k)\) is \(\mathsf L_w\neq0\)
at both signs, so the criterion fails — the integrated exclusion L1445–1446 is reproduced. The
affine class contains no nonzero \(\mathsf L_w\): in the polynomial case \(g_2=0\) forces
\(w=0\); in the \(\mathcal Q\) case the constant coefficients cannot be homogeneous of degree
\(-1,-2\). The candidate class (degree \(1\) in the \(X_k\), plus constant) is disjoint from the
excluded class (degree \(2\)).

**Negative form (obligation 4).** "No admissible \(H_{\mathrm{quad}}\) exists in the stated class"
is false: admissible members exist explicitly (\(\mathsf h=2k+c\,\mathbb 1\), every reversal-symmetric
order). A negative could hold only if the class were further narrowed by the additional hypothesis
that \(H_{\mathrm{quad}}\) **is** the second variation \(S_2\) of the matrix action (up to factor) —
precisely the excluded hypothesis class of L1445–1446 (both signs, all \(\gamma_2,\gamma_3\), all
reversal-symmetric orders). Fork structure per the author directive: the obstruction at L1445–1446
depends on the hypothesis "\(H_{\mathrm{quad}}=S_2\)"; relaxing that hypothesis — taking
\(H_{\mathrm{quad}}\) to be the operator forced by the modular comparison — yields the explicit
positive specification above. The obstruction is not abandoned but relocated to a hypothesis that
the comparison target does not impose.

### 5. What the specification determines for the modular map

With the one-particle reading input, \(K_0=\mathrm d\Gamma_{\mathrm F}(K_0[\mathsf h])=\mathrm d\Gamma_{\mathrm F}(\mathrm i k)\),
so \(-\mathrm iK_0=\mathrm d\Gamma_{\mathrm F}(k)\) for every reversal-symmetric order.
Independence of the unselected field \(\mathsf e_\upsilon\): the transfer L1437 carries \(K_0\)
through \(\mathcal Y\) acting on the \(\mathcal H\) factor alone; the reality of \(\mathsf e\)
remains the condition carrying \(\mathcal L\) into \(\mathcal L_{\mathrm{fl}}\) (L1379).
Applicability of the transfer: \(k\) leaves \(\mathcal H_-=\{\zeta_1>0\}\) invariant — \(X_2,X_3\)
are multiplications and \(e^{sE_0}\) acts by the dilation \(\zeta\mapsto e^s\zeta\) (L1146; flow
verified, script lemma C) — while \(X_1\) does not (rotation; finite-scan teeth), which is why the
span of \(X_0,X_2,X_3\) is the right span (L1308; L1293 excludes nonzero \(X_1\) components).
Domains: smooth functions of compact support in \(\zeta\neq0\) (L1405, L1448).

Consequence for algebras: for regular \(\mathcal M\) with \(\ln\Delta_{\mathcal M}=2\pi\mathrm i\,
\mathrm d\Gamma_{\mathrm F}(y)\), \(y=\pm E_0+\gamma_2E_2+\gamma_3E_3\) (item-179 classification,
L1304, via Morinelli–Neeb Thm 3.1/3.7 as cited at L1281/L1299), one has \(k=-\mathrm i\,y\) in the
labels \(X_k=\mathrm i\ell E_k\), hence
\(2\pi(-\mathrm iK_0)=\mathrm d\Gamma_{\mathrm F}(2\pi k)=-\ln\Delta_{\mathcal M}\). For
\(\mathcal M_0\) (L1296): upper sign, \(\gamma_2=\gamma_3=0\), \(k=-X_0/\ell\) = Weyl quantization
of \(\zeta\cdot p\) (L1312, L1214); the chain \(2\pi k+2\pi\mathrm iE_0=0\) is verified with a
lower-sign teeth (script lemma B). Residual ambiguity: the constant \(c\) is invisible to \(K_0\);
the sign and \(\gamma_2,\gamma_3\) label the algebra \(\mathcal M\) (data of the comparison target),
not a defect of the specification.

**Not determined / untouched**: the vacuum and the Fock representation; the isometry data
(\(\mathsf e_\upsilon\) field, reality of \(\mathsf e\), \(\mathfrak K_>\)) of item 182; the
remaining four labelled inputs of L1449 (\(\mathsf o\) for non-canonical symbols, the normalization
\(-\mathrm iK_0\) as an M3-approved correction, the one-particle reading, the commutator matrix as
bivector); symbols of higher degree in \((x_0,x_1)\); interactions, regulated trace, error control;
the continuum limit; the identification with \(H_D\) (`def:rhoD`) or \(U_{\mathrm{ent}}\)
(`def:Uent`); `ass:dictionary`; Problem A's Missing step.

### 6. Literature

No new references are introduced; the payload cites no \(\cite\) keys and adds no bib entries.
All cited results are integrated (items 179, 182, 183) or existing labels (`eq:Smatrix` ch03 L143;
`def:rhoD` ch06 L133; `def:Uent` ch06 L293 — verified with `label_index.py`). Bib keys
`MorinelliNeeb2023Euler` and `Chatzistavrakidis2011` re-verified present in `bib/namcg.bib` this
session (record existence only; their support for the claims follows the integrated item-179 usage).

SME scout leads (`reports/sme-scout-20261206-2337.md`), weighed as leads only:

- Route 5 constraint **observed**: the geometric Bisognano–Wichmann theorem for Euler elements
  (Morinelli–Neeb–Ólafsson, arXiv:2603.26390, Thm 3.10) does not apply to \(\mathcal A_{4,12}\)
  (per the scout and the frontier hazard note: \(g_{-1}=\{0\}\), empty cone); no geometric modular
  flow is cited from it anywhere in this package. The modular inputs here are the item-179
  classification, which uses Morinelli–Neeb 2023 Thm 3.1/3.7 as already integrated.
- Route 1 (Steinacker, arXiv:2009.03400, quasi-coherent states): finite-matrix/compact-leaf
  framework; does not carry over to the \(L^2(\mathbb R^2)\) realization of \(\mathcal A_{4,12}\)
  (appH L162: rank 4 needs infinite dimension); not used.
- Kupriyanov–Vitale (arXiv:1502.06544, Lie-type star products; ordering as controlled gauge
  freedom): topically relevant to the order-weight edge (rank 3), **not used** for any claim here;
  **not independently verified** (lead from the scout report, not fetched this session).
- All arXiv IDs above are quoted from repository records (scout report, frontier hazards); none was
  fetched or DOI-verified this session and all are marked **not independently verified**.

## Claim classification

| # | Claim | Class |
|---|-------|-------|
| 1 | \(\varepsilon f_k=f_k\); factor \(2\) forced; degree separation gives \(f=2f_k+c\) (polynomial subclass, every reversal-symmetric order) | **Established** (exact symbolic derivation from the integrated spread formula L1419; reproduces the "only if" of L1443; scripts §1–4) |
| 2 | Canonical member order-weight independent: \(-\mathrm iK_0[\mathsf h]=k\) for every reversal-symmetric \(\mathsf o\), all \(\gamma\), signs, \(c\) | **Established** (script §2, §8, incl. symbolic and off-default \(\mathsf o\)) |
| 3 | Unified all-orders lemma on \(\mathcal Q\) (grading conditions + degree-0 shift), with specializations (a), (b) | **Established** (new derivation; script lemma A1–A3; extends L1443, contradicts nothing in it) |
| 4 | \(K_0[\mathsf h]=\mathrm i k\), \(Q(f_k)=k\), \(Q(x_k)=X_k\) | **Established** (linearity of Weyl quantization; L154–157) |
| 5 | \(\mathsf L_w\)/\(S_2\) disjointness; degree-2 obstruction at both signs; negative requires the hypothesis \(H_{\mathrm{quad}}=S_2\) | **Established** (script §5; L1445–1446 integrated) |
| 6 | \(\mathcal H_-\) invariance of span\(\{X_0,X_2,X_3\}\); failure under \(X_1\); \(k\) preserves \(\mathcal H_-\) | **Established** (L1146, L1257; flow verifications, script lemma C) |
| 7 | M\(_0\) chain \(2\pi(-\mathrm iK_0)=-\ln\Delta_{\mathcal M_0}\), upper sign, \(k=Q(\zeta\cdot p)\) | **Established** at one-particle symbol level, under the labelled inputs (script lemma B; L1296, L1310–1312, L1214) |
| 8 | \(2\pi(-\mathrm iK_0)=-\ln\Delta_{\mathcal M}\) for regular \(\mathcal M\) in the Euler sector | **Conditional** (regularity hypothesis; item-179 classification via Morinelli–Neeb Thm 3.1/3.7 as integrated at L1281/L1299; the one-particle reading and normalization inputs) |
| 9 | Full specification \(H_{\mathrm{quad}}=\mathrm d\Gamma_{\mathrm F}(2k+c\,\mathbb 1)\), function class (a)/(b)/(c) | **Conditional** (one-particle reading input; commutator-matrix-bivector input; normalization \(-\mathrm iK_0\); item-182 isometry data \(\mathsf e,\mathsf e_\upsilon,\mathfrak K_>\) unselected; \(\mathsf o\) only for non-canonical symbols) |
| 10 | \(\mathsf o\) fixed by the degree-0 shift for general symbols; a principle selecting \(\mathsf o\) | **Established** (lemma, as to the shift relation) / **Unresolved** (the principle itself; edge rank 3) |
| 11 | Discharge of the "class of \(H_{\mathrm{quad}}\)" input (L1449), conditional | **Conditional** (one of five inputs; the other four remain inputs) |
| 12 | Vacuum, continuum limit, error control, \(H_D\)/\(U_{\mathrm{ent}}\) identification, `ass:dictionary` | **Unresolved** (untouched) |
| 13 | Scout literature items (Routes 1, 5, Kupriyanov–Vitale) | **Input / not independently verified** (leads only; none used for a claim; Route 5 inapplicable per its own constraint) |

## Proposed changes

Two changes, both in `chapters/appH-microscopic-proofs.tex`, applied **as a unit** (P2's forward
reference requires P1's paragraph title). No other file changes; no bib changes; no label changes;
no \cite additions.

### P1 — new conditional paragraph (payload)

Insertion point: immediately before the `\paragraph{Missing step.}` paragraph, i.e. after the
item-183 scope sentence "...and close nothing in Problem~A." (appH L1451) and its following blank
line (L1452). The payload becomes POST lines 1453–1473; the anchor moves to POST line 1474.

**Anchor (quoted, two-line form — the single-line form `\paragraph{Missing step.}` has 9 hits and
must NOT be used):**

```latex
\paragraph{Missing step.}
An error-controlled identification of the algebraic inclusion generated
```

Verified unique (1 hit at the PRE pin; the kit's `splice_before` re-asserts uniqueness and the
preceding CRLF blank line). **Kept:** the item-183 paragraph including its three scope sentences
(L1448–1451) verbatim; the Missing step paragraph (L1453–1460) verbatim; the ledger label (L16)
verbatim; everything else in the file.

**Payload (fenced `latex` block; the exact bytes are `payload_src_r1.tex`, normalized to CRLF by
the kit; 4,871 B, 21 CRLF):**

```latex
\paragraph{Specification of \(H_{\mathrm{quad}}\) at the rank-\(4\) point.}
Keep the background with its signs \(w_k\), the Weyl map \(Q\), the class \(\mathcal Q\), the ordering datum \(S\), the field \(\varepsilon\), the subspace \(\mathcal H_-\), the charge \(k\), the unitary \(\mathcal Y\), the space \(\mathfrak h_{\mathrm{fl}}\), the vector \(\mathsf e\) and the isometries \(\psi\mapsto\mathcal Y(\psi\otimes\mathsf e_\upsilon)\) of the preceding paragraphs.
The matrices supply the data of the specification through the stationary point of Equation~\eqref{eq:Smatrix}: the coordinates \(X_k\), hence \(k\), and the bivector \(\hat\Theta\), hence \(K_0\); they do not supply the selection within the admissible class, which the modular comparison of the paragraph on Euler elements fixes.
That comparison requires \(2\pi(-\mathrm iK_0)=-\ln\Delta_{\mathcal M}\) for a regular von Neumann algebra \(\mathcal M\) with \(\Psi_{\mathrm F}\) cyclic and separating, and there reduces, when \(-\mathrm iK_0\) is \(\mathrm d\Gamma_{\mathrm F}\) of an operator in the span of \(X_0,X_2,X_3\), to the one-particle identity \(-\mathrm iK_0=\mathrm d\Gamma_{\mathrm F}(k)\).
By the preceding paragraph, with the one-particle reading of the trace, \(H_{\mathrm{quad}}=\mathrm d\Gamma_{\mathrm F}(\mathsf h)\) satisfies this identity exactly when the one-particle operator \(\mathsf h\) on the image of the isometry is
\[
\mathsf h=2k+c\,\mathbb 1=-\frac{2}{\ell}\bigl(\pm X_0+\gamma_2X_2+\gamma_3X_3\bigr)+c\,\mathbb 1,\qquad c\in\mathbb R,
\]
for real \(\gamma_2,\gamma_3\) and either sign; the factor \(2\) is forced rather than chosen, because \(k\) is homogeneous of degree \(1\) for \(\varepsilon\) and the spread formula carries the factor \(\tfrac12\).
At the symbol level this is the affine class \(f=2f_k+g\) with \(f_k=-\tfrac1\ell(\pm x_0+\gamma_2x_2+\gamma_3x_3)\) and \(g=\sum_{a+b\le2}u_{ab}\,x_0^ax_1^b\).
For \(f\) a real polynomial of degree at most \(2\) in the \(x_k\), and for every reversal-symmetric order, the admissible \(g\) is the constant \(c\); for \(K_0^{\mathrm W}\) and \(f\in\mathcal Q\), admissibility is that every \(u_{ab}\) of \(g\) is homogeneous of degree \(-a-b\) in \((x_2,x_3)\); for every reversal-symmetric order and \(f\in\mathcal Q\), admissibility is that the coefficients of \(g\) at \(x_0\) and \(x_1\) are homogeneous of degree \(-1\), those at \(x_0^2\), \(x_0x_1\) and \(x_1^2\) of degree \(-2\), and
\[
u_{00}=(1-2\mathsf o)\,\frac{\ell^2}{2}\,(u_{20}-u_{02})+\chi,
\]
with \(\chi\) homogeneous of degree \(0\); this specializes to the two conditions of the preceding paragraph: the polynomial case at every order, and the case \(\mathsf o=\tfrac12\) on \(\mathcal Q\).
The candidate class is disjoint from the excluded one: up to its factor the second variation of a single Hermitian fluctuation field has one-particle operator \(\mathsf L_w=\sum_lw_lX_l^2\), and \(-\mathrm iK_0[\mathsf L_w]=\mathsf L_w\) for every reversal-symmetric order, a second-order operator outside the affine class, so \(S_2\) is not an admissible \(H_{\mathrm{quad}}\) at either sign, while \(\mathsf h=2k+c\,\mathbb 1\) is admissible for every order; a negative would require the additional hypothesis that \(H_{\mathrm{quad}}\) is the second variation itself.
With this \(H_{\mathrm{quad}}\), the charge is \(-\mathrm iK_0=\mathrm d\Gamma_{\mathrm F}(k)\) for every reversal-symmetric order, independently of the measurable field \(\upsilon\mapsto\mathsf e_\upsilon\), because the transfer above carries \(K_0\) through \(\mathcal Y\) acting on the \(\mathcal H\) factor alone; the reality of \(\mathsf e\) remains the condition carrying \(\mathcal L\) into \(\mathcal L_{\mathrm{fl}}\).
The constant \(c\) is invisible to \(K_0\), and the sign and \(\gamma_2,\gamma_3\) are the labels of the Euler element of \(\mathcal M\) whose modular charge is \(k\), with \(\mathcal M_0\) the upper sign and \(\gamma_2=\gamma_3=0\), for which \(k\) is the Weyl quantization of \(\zeta\cdot p\).
These are exact symbolic computations on the class \(\mathcal Q\) and its polynomial subclass, an application of the Euler-element classification to the comparison requirement, and a conditional specification of the class of \(H_{\mathrm{quad}}\), which the preceding paragraph lists as an input, under the one-particle reading of the trace and the normalization \(-\mathrm iK_0\).
They do not derive the vacuum, select the order weight \(\mathsf o\) for symbols outside the canonical class, treat symbols of higher degree in \((x_0,x_1)\), interactions, a regulated trace or error control, do not identify \(-\mathrm iK_0\) or \(\mathrm d\Gamma_{\mathrm F}(k)\) with \(H_D\) of Definition~\ref{def:rhoD} or with \(U_{\mathrm{ent}}\) of Definition~\ref{def:Uent}, do not derive the dictionary assumption, and close nothing in Problem~A.
```

Scoped status sentence: the final sentence (one per contiguous block, per convention). Labels used:
`eq:Smatrix` (ch03 L143), `def:rhoD` (ch06 L133), `def:Uent` (ch06 L293) — all verified to exist
via `label_index.py`; no new labels; no duplicate labels introduced.

### P2 — one-sentence staleness correction (appH L1315)

The sentence "\(H_{\mathrm{quad}}\) is not specified for this background" becomes stale once P1 is
integrated, and its second clause ("the formula for \(K_0\) is written for constant \(\Theta\)")
was superseded by the item-183 paragraph when that was integrated (the frontier recorded the
supersession at `frontier.yaml` L545 but the sentence was not updated). Minimal replacement,
exactly one sentence:

**Old (188 B; verified 1 hit at the PRE pin):**

```latex
\(H_{\mathrm{quad}}\) is not specified for this background, and the formula for \(K_0\) is written for constant \(\Theta\), whereas here the bivector \(\ell c_{kl}{}^mX_m\) is an operator.
```

**New (345 B):**

```latex
The formula for \(K_0\) at the operator bivector \(\ell c_{kl}{}^mX_m\) is derived in the paragraph on the charge \(K_0\) at the operator bivector of the rank-\(4\) point, and a conditional specification of \(H_{\mathrm{quad}}\) for this background is given in the paragraph on the specification of \(H_{\mathrm{quad}}\) at the rank-\(4\) point.
```

**Kept:** the surrounding sentences verbatim — L1314 ("The comparison itself needs data the
matrices do not yet supply." — still true: the selection within the admissible class and the
remaining data items are not supplied by the matrices), L1316, L1317 (the three-item data list
remains valid: item (a) is now conditionally specified, (b) is item-182's isometry data, (c)
follows from (a)+(b) under the one-particle reading).

### Stale passages elsewhere (kept, with reason)

- appH L1449–1451 (item-183 inputs/scope, "They do not derive \(H_{\mathrm{quad}}\)..."): **kept
  verbatim**. No conflict: the statement is about what the item-183 paragraph itself does; P1
  supplies a conditional specification explicitly labelled as an input discharge.
- appH L1453–1460 (Missing step): **kept verbatim**; the error-controlled identification with
  \(H_D\)/\(U_{\mathrm{ent}}\) remains open, exactly as the paragraph says.
- appH L16 (ledger label) and ch17: **untouched**; no status, priority or completion change.

### Byte accounting (kit-verified)

| quantity | value |
|---|---|
| PRE | sha1 `38279a92bdf076cc44f5c150f7f734c312cd4bf6`, 1,133,859 B |
| P1 payload (INS) | sha1 `9d40bcfb96ef8dd2facb89dbe62d42488393c50a`, 4,871 B, CRLF=21 |
| POST after P1 | sha1 `3adde96cde75639196ed9b6641cbd4128e61b624`, 1,138,730 B |
| P2 | old 188 B -> new 345 B (`replace_once`, uniqueness asserted) |
| POST (final) | sha1 `5c1f681d0644b0f0abace05950d32d7a091786a8`, 1,138,887 B |
| chain | 1,133,859 + 4,871 − 188 + 345 = 1,138,887 (asserted in the generator) |
| anchor line | PRE 1453 -> POST 1474; payload POST lines 1453–1473 |
| encoding | spliced file CRLF throughout (0 bare LF, verified), ASCII-only payload (guard), UTF-8 no BOM |
| right margin | compile certificate: Overfull \hbox total 0, >2pt **0** |

Pin caveat for the integrator: the PRE pin is the **current working tree**, which carries the
uncommitted item-183 r2 integration (the pin equals review-r2's POST pin). If the tree moves before
integration (commit of item 183 alone is byte-neutral; any other integration may not be), re-run
`make185_r1.py` — its PRE pin assertion will fail loudly and the anchors must be re-verified.

## Verification scripts

All under `proposals/185-a-rank4-hquad-specification/` (identical copies of the two sympy scripts
also exist in `scratch/gk185/`; logs are saved beside them). Symbolic output is a check, not a
proof; the reasoning is in "Research and reasoning".

| script | checks | result |
|---|---|---|
| `s185_sym.py` | \(\varepsilon f_k=f_k\); canonical member for \(\mathsf o\in\{0,\tfrac12,1,\tfrac32\}\) and symbolic \(\mathsf o\); degree separation (deg-2 and deg-1 parts, injectivity teeth); coefficient forcing \(f_1=2f_k\) by `Poly.coeff_monomial`; \(\mathsf L_w\) exclusion at both signs incl. off-gauge branch; homogeneity-class identities; \(K_0[\ln h_{\mathrm P}]=\mathrm i\) consistency; off-default numeric scan \(\ell=3/7,\gamma_2=5,\gamma_3=-1/4,\text{sign}=-1,c=2/3,\mathsf o=-1/5,w=(1,1,-\tfrac32,-\tfrac32)\) | `==== 37 PASS, 0 FAIL ====` |
| `s185_lemma.py` | unified all-orders lemma: grading decomposition with abstract smooth coefficients (6 grading identities), grading-0 solution on concrete degree \(-2\) members, teeth (no-shift at \(\mathsf o=1\); wrong homogeneity degrees \(-1\)/\(0\) in gradings 1 and 2); admissibility of \(x_0/r\) at every \(\mathsf o\); specializations (a),(b); M\(_0\) chain + lower-sign teeth; \(\mathcal H_-\) invariance (E\(_0\) flow = dilation, half-space scan) and \(X_1\) rotation teeth | `==== 38 PASS, 0 FAIL ====` |
| `make185_r1.py` | generator: PRE pin, kit guards + 23 positive controls, escape-survival, both splices, byte chain | guards CLEAN, all CTRL FIRED |

### Reproduction pack

Run from the repo root `C:\Users\redgi\Projects\namcg-lab@gpu`:

1. `python -I proposals/185-a-rank4-hquad-specification/s185_sym.py`
   Expected last line: `==== 37 PASS, 0 FAIL ====`
2. `python -I proposals/185-a-rank4-hquad-specification/s185_lemma.py`
   Expected last line: `==== 38 PASS, 0 FAIL ====`
3. `python proposals/185-a-rank4-hquad-specification/make185_r1.py`
   Expected (invariant outputs): `payload guards: CLEAN`; 23 lines `CTRL-<name> FIRED`;
   `escape-survival: identical backslash-command multiset`;
   `PRE   sha1 38279a92bdf076cc44f5c150f7f734c312cd4bf6  1133859 B`;
   `INS   sha1 9d40bcfb96ef8dd2facb89dbe62d42488393c50a  4871 B  CRLF=21`;
   `POST  sha1 5c1f681d0644b0f0abace05950d32d7a091786a8  1138887 B`;
   `byte chain: PRE 1133859 B + payload 4871 B - old 188 B + new 345 B = POST 1138887 B`.
   (Re-running overwrites only files inside the proposal folder.)
4. Compile certificate (scratch dir must be outside the repo, e.g.
   `C:/Users/redgi/AppData/Local/Temp/gk185cert`):
   `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/185-a-rank4-hquad-specification/appH-spliced-r1.tex --probe "forced rather than chosen" --probe "specializes to the two conditions"`
   Expected: `CERT PASS`; sequence rc=[0, 0, 0, 0]; undefined citations 0, undefined references 0,
   multiply defined 0; `Overfull hbox: total 0, > 2.0pt 0`; `Output written: 519 pages`;
   both probes 1; throwaway-repo `git diff --check` rc=0; trailing-space control FIRED; scratch
   trees removed. (Executed this session: `cert-r1.log`.)

Kit lines (verbatim from `generator-r1.log` and `cert-r1.log`, per the shared-tooling convention):

```
payload guards: CLEAN
CTRL-FIRED bom ... CTRL-FIRED orphan-name      (23 controls, all FIRED; full list in generator-r1.log)
escape-survival: identical backslash-command multiset
PRE   sha1 38279a92bdf076cc44f5c150f7f734c312cd4bf6  1133859 B
INS   sha1 9d40bcfb96ef8dd2facb89dbe62d42488393c50a  4871 B  CRLF=21
POST  sha1 5c1f681d0644b0f0abace05950d32d7a091786a8  1138887 B
CERT PASS   (rc=[0,0,0,0]; 0 undefined; 0 multiply defined; Overfull >2pt: 0; probes 1/1;
             git diff --check rc=0; control FIRED; 519 pages)
```

Parameter coverage and counterexample teeth (beyond the defaults): symbolic \(\mathsf o\);
\(\mathsf o=-1/5\); \(\ell=3/7\); \(\gamma_2=5\); \(\gamma_3=-1/4\); both signs; \(c=2/3\);
\(w=(1,1,-3/2,-3/2)\); concrete lemma member \(g=(x_0^2-\ell^2/2)/r^2\) at \(\mathsf o=1\); teeth
— degree-2 symbol \(a_{20}x_0^2+c\) fails; lower-sign M\(_0\) chain fails (\(4\pi X_0/\ell\neq0\));
\(\mathsf L_w\) fails at both signs; wrong homogeneity degrees (0, \(+1\) at grading 1; \(-1\) at
grading 2) fail; missing degree-0 shift fails at \(\mathsf o\neq\tfrac12\); rotation moves the
half-space. Note the recurring trap the scripts caught twice: \((\alpha x_2+\beta x_3)/r\) is degree
0, while \(1/r\) is degree \(-1\) — both appear deliberately (admissibility check + teeth).

## Decisions Taken

1. **Canonical member as the headline** (polynomial subclass, every reversal-symmetric order),
   with the \(\mathcal Q\) class as the general description. Reason: it is the strongest
   unconditional statement (no \(\mathsf o\) input) and directly answers the named missing step.
   Rejected: leading with the full \(\mathcal Q\) class (would make the headline depend on the
   open order-weight question).
2. **Include the unified all-orders lemma in the payload.** Reason: the dispatch requires the
   function class; the lemma is the complete class for every reversal-symmetric order, is verified,
   and quantifies the \(\mathsf o\)-dependence for the rank-3 edge. Rejected: keeping it
   proposal-only (under-records a derivation-grade result the gatekeeper has already seen me
   derive); rejected: a longer payload treating higher-degree symbols (out of scope, avenue 5).
3. **Payload placement before `\paragraph{Missing step.}`.** Reason: standard placement of a
   conditional paragraph next to the relevant ledger section, immediately after the item-183 scope
   sentence whose "They do not derive \(H_{\mathrm{quad}}\)" it answers. Rejected: inserting inside
   the item-183 paragraph (would split it and its status sentence); rejecting placement elsewhere
   in sec:status-A (loses the "preceding paragraph" references the payload uses).
4. **Include the P2 staleness correction in the same package.** Reason: P1 makes "H_quad is not
   specified" false on integration; the K_0-formula clause was already superseded by item 183;
   leaving either would leave a materially stale sentence. Rejected: leaving L1315 untouched;
   rejected: a broader rewrite of L1314–1317 (minimal-change rule; L1314/L1316/L1317 remain true).
5. **No new citations.** Reason: every load-bearing result is integrated or an existing label;
   the scout leads are either inapplicable (Route 5 constraint, Route 1) or not independently
   verified. Rejected: importing the scout's Route 5/1 material as support (Route 5 is inapplicable
   per its own constraint; Route 1 does not carry over to \(L^2(\mathbb R^2)\)).
6. **No "test (d)" name in the manuscript payload.** The name occurs 0 times in appH (frontier-only
   vocabulary, verified by grep); the payload uses descriptive phrasing ("the characterization of
   the preceding paragraph", "the two conditions"). Decision recorded; the frontier may keep its
   label.
7. **Specification scoped to the image of the isometry.** The modular comparison constrains \(\mathsf h\)
   only on the image \(Y(\mathcal H_-\otimes\mathbb C\mathsf e_\upsilon)\); its extension off the
   image is dynamics/vacuum data not fixed here. Rejected: claiming \(\mathsf h\) is fully
   determined (overclaim; the vacuum is not derived).
8. **Discharge recorded as conditional.** The class input (L1449) is "specified conditionally", not
   "removed": the remaining four inputs and the item-182 isometry data stay inputs. Rejected: any
   wording that could be read as closing an input unconditionally.
9. **L1444 sign detail not re-derived.** See gatekeeper instructions; no claim uses it. Rejected:
   expanding scope to audit the six-order computation (belongs to a dedicated check, not this
   package).

## Milestone assessment

**Routine — no MILESTONE.md trigger fires**, in my assessment (the gatekeeper decides):

- Trigger 1 (derives an important remaining step recorded in the problem-ledger appendix): the
  recorded Missing step for Problem A (appH L1453–1460) is the error-controlled identification with
  \(H_D\) or \(U_{\mathrm{ent}}\); it is not derived here. This package derives a
  derivation-grade **specification of a prerequisite data item** (appH L1317 item (a)) and
  conditionally discharges one labelled input (L1449). The frontier `post108_decision` calls
  avenue 2 "the named missing step", but that is a planner pointer, not authority; under the
  ledger's own wording the missing step remains open.
- Trigger 2 (new no-go): none — the \(S_2\) exclusion is integrated; the new content is a positive
  specification plus the negative-form statement (obligation 4), which does not rule out any class
  the manuscript keeps open (it relocates the exclusion to the hypothesis \(H_{\mathrm{quad}}=S_2\)).
- Trigger 3 (wrong merged claim): none. The P2 correction is cross-passage staleness hygiene (a
  sentence true when written, superseded by later integrations the frontier recorded), not a false
  claim. The unverified L1444 sign detail (gatekeeper instructions) is flagged, not claimed as an
  error.
- Triggers 4, 5: none — no label, priority, classification, scope or core change.

## Status-label recommendation

None. Critical-path set re-derived from the current manuscript (ch17 L696–735): A, B, C, D1, E,
F, G-derived, N; H, I, J optional (L688). Problem A remains OPEN / CRITICAL PATH / PROGRAMME
CONDITIONAL — consistent with the payload's scoped status sentence ("close nothing in
Problem~A"). No other problem's entry is touched.

## Author decision needed

None. No label, scope, core-structure or assumption change is proposed. P1 is a conditional
paragraph of the standard type; P2 is a minimal staleness correction within proposal rules. (The
unselected item-182 isometry data and the vacuum remain research steps, not author decisions.)

## Remaining open step

For Problem A's original target (ch17 L377–392): the error-controlled identification of the
algebraic inclusion generated by \(K_0\) (or of \([\hat X,\Phi]\)) with \(H_D\) of a causal
diamond, or with \(U_{\mathrm{ent}}[I(A:B)]\), for the general (non-quadratic) matrix model before
the composite metric is defined (appH L1453–1460) — untouched. After this package, the concrete
remaining steps on the comparison route, in dependency order:

1. Select the isometry data: the measurable field \(\upsilon\mapsto\mathsf e_\upsilon\) of unit
   vectors of \(\mathfrak K_>\), the reality condition on \(\mathsf e\) carrying \(\mathcal L\) into
   \(\mathcal L_{\mathrm{fl}}\), and the choice of \(\mathfrak K_>\) itself (item-182 inputs).
2. Derive the two readings (one-particle reading of the trace; commutator matrix of the derivations
   as the bivector on the fluctuations) from the fluctuation Fock structure — frontier edge
   `A.map.rank4-k0-two-readings-from-fock` (rank 4).
3. The order-weight principle for non-canonical symbols — edge `A.map.rank4-k0-order-weight-principle`
   (rank 3); the canonical member of this package does not need it, and the unified lemma records
   exactly what \(\mathsf o\) does for general symbols.
4. Regulated trace, interactions, symbols of higher degree in \((x_0,x_1)\) — edges rank 5–6
   (downstream; avenue 5 is needed only if the eventual \(H_{\mathrm{quad}}\) is not quadratic —
   the canonical member is, so avenue 5 is not triggered by this package).
5. Vacuum selection and error control; the continuum limit; then the identification with
   \(H_D\)/\(U_{\mathrm{ent}}\) (the Missing step) and `ass:dictionary`.

## Special instructions for the gatekeeper

1. **Re-derive, do not trust**: the factor-2 forcing and the degree separation from the spread
   formula (L1419) — steps 1–2 above; the unified lemma's grading argument (step 3), in particular
   (i) linear independence of \(x_0^ax_1^b\) with smooth coefficients over \(\Omega\) and (ii)
   Euler's theorem on the dilation-invariant cone \(\Omega\) (degree \(-2\) homogeneity of
   \(u_{20}-u_{02}\) is what makes the shift formula work).
2. **Order-independence scope**: my claim is about reversal-symmetric combinations only. The
   printed-order-alone values (L1423, L1444) differ by \(\mp\ell\mathsf c_0\)-type terms; L1444's
   point (printed order alone is not reversal-symmetric) is used as integrated. **Unverified
   detail, flagged**: a quick hand reconstruction of the printed-order value for \(2k\) from
   L1423 suggests \(k\pm2\mathrm i\) where L1444 prints \(k\mp2\mathrm i\); the discrepancy is
   plausibly a sign convention of the \(\hat\Theta^{-1}\) entries (L1403: \(\pm\zeta_1/|\zeta|\),
   \(\pm\zeta_2/|\zeta|\)) that I did not resolve without redoing the six-order computation.
   **No claim of this proposal depends on it.** If you wish to settle it, that is a separate
   check; do not treat this flag as a PRIOR-CLAIM-ERROR finding without the full computation.
3. **P1/P2 are a unit**: P2's forward reference ("the paragraph on the specification of
   \(H_{\mathrm{quad}}\) at the rank-\(4\) point") must match P1's paragraph title exactly;
   verify both anchors after any tree movement (the generator's pin assertion fails loudly).
4. **What must NOT be asserted** (check the payload does not): closure of Problem A; derivation of
   the vacuum; selection of \(\mathsf o\); identification with \(H_D\)/\(U_{\mathrm{ent}}\);
   anything about the continuum limit or `ass:dictionary`; that the matrix dynamics selects a
   particular \(H_{\mathrm{quad}}\) (the payload says the matrices supply data, not the selection);
   any geometric modular flow (Route 5 constraint).
5. **Re-run the scripts off-default**: e.g. the lemma member at \(\mathsf o=1\),
   \(g=(x_0^2-\ell^2/2)/r^2\), and the teeth with wrong homogeneity degrees; the scripts contain
   off-default numeric values (\(\ell=3/7\), \(\gamma_2=5\), \(\gamma_3=-1/4\), \(\mathsf o=-1/5\)).
6. **Certificate**: executed out-of-repo (`C:/Users/redgi/AppData/Local/Temp/gk185cert`, removed
   afterwards); re-run the cert command from the reproduction pack if you want a fresh certificate;
   the spliced file `appH-spliced-r1.tex` is the exact POST bytes (sha1 `5c1f681d...`).
7. **Notation check**: the payload's Keep line writes the isometries as
   \(\psi\mapsto\mathcal Y(\psi\otimes\mathsf e_\upsilon)\) (matching L1439's \(\otimes\) notation
   with L1376's field label; L1376 writes the shorthand \(\psi\,\mathsf e_\upsilon\)). Confirm this
   compression is acceptable or specify a correction.
8. **Scope limit**: this package claims a conditional specification and its consequences for the
   comparison half only. It does not claim, and the payload does not state, that the modular
   identity resolves any identification with \(H_D\) or \(U_{\mathrm{ent}}\), nor that Problem A
   moved status.