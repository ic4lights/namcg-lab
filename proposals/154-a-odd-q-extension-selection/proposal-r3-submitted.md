# Proposal 154-a-odd-q-extension-selection, round 3 - record-only correction of review-r2 finding 1; integrated payload bytes unchanged from round 2

## Result

Round 2 implements the gatekeeper's required revisions to round 1 (review-r1: ACCEPT WITH REQUIRED REVISIONS,
OPEN 1/2). The package's central results stand as reviewed: three structural selection tests on the von Neumann
extension family of the symmetric odd member \(S=G_{n,j,n+1}\) (\(n\ge1\), \(m=2j+1\), deficiency \((\infty,\infty)\))
on the integrated rank-4 background, with (i) the semibounded and \(\tau\)-covariant admissibility classes provably
empty, (ii) the reality-compatible and \(\varphi\)-covariant classes provably nonempty and non-singleton with no
distinguished point, and (iii) bounded non-selection of the extension parameter within the tested classes. Two
statements are corrected exactly as authorized, and nothing else moves:

1. **Corrected two-signedness (finding 1, blocking).** The top symbol
   \(p_S=(-1)^{n+j+1}4^n(u\xi_u+v\xi_v+\sigma)\sigma^m(\xi_u\xi_v)^n\) (order \(L=2n+m+1\), real) takes both signs at
   every point off the single point \(u=v=0\): with \(Q=u+v\) when \(u+v\ne0\) and \(Q=u-v\) otherwise, the momenta
   \((\xi_u,\xi_v)=(1,1)\) or \((1,-1)\), matched to the sign of \(Q\) in \(u\xi_u+v\xi_v\), and
   \(\sigma\in\{2Q,-Q/2\}\) give \(u\xi_u+v\xi_v+\sigma\in\{3Q,Q/2\}\) of one sign while \(\sigma^m\) reverses (\(m\)
   odd). On the line \(u=v=0\) the symbol is a nonzero multiple of \(\sigma^{m+1}(\xi_u\xi_v)^n\), which takes both
   signs when \(n\) is odd and a single sign when \(n\) is even - this single exceptional point is part of the claim.
   r1's mechanism clause (off-line flip \(\sigma\mapsto-\sigma\); on-line flip "because \(n\ge1\)") was false on both
   halves and is replaced in the payload by the gatekeeper's authorized snippet, byte-for-byte. Every open set
   contains points off \(\{(u,v)=(0,0)\}\), so the form conclusion, the no-semibounded-extension theorem and the
   absence of Friedrichs/Krein are unchanged for all \(n\ge1\).
2. **Corrected class record (finding 2, round-3 corrected).** The reality-compatible class is
   \(\mathcal R=\{WU_0: W\ \text{unitary},\ WW̄=\mathrm{id}\}\), the bar the entrywise conjugate in the flip
   basis \((CG)(\sigma)=\overline{G(-\sigma)}\) - equivalently \(C_-U\) is an antilinear involution of \(K_+\)
   (review-r1 finding 2, as re-derived by the gatekeeper in review-r2); the \(\varphi\)-covariant
   class
   \(\Phi\) is the direct integral of arbitrary sheet-local unitaries. Neither class contains the other (a
   sheet-local non-real unitary is \(\varphi\)-covariant but not reality-compatible; a \(\sigma\)-mixing \(W\)
   with \(WW̄=\mathrm{id}\) is reality-compatible but not sheet-local), both strictly contain the phase circle
   \(\{e^{\mathrm i\theta}U_0\}\), their intersection strictly contains it, and each class is non-singleton with no
   distinguished point: non-selection holds on each class's own terms. r1's recorded coincidence
   "the intersection of the two nonempty classes equals the family" was false as class equality and is withdrawn.
3. **Record corrections (findings 3-7).** The two-signedness tier is restated for the corrected witness statement
   (established on the checked \((n,m)\)-families with the single exceptional point noted, never re-inflated to
   "every point"); the blindness paragraph now states that the phase freedom is a defect-data internal freedom and
   not the item-152 \(U_\kappa\) orbit (\([B_E,S]=-2nB^{n+1}D^m(E+\lambda-2n)\ne0\) was verified by the gatekeeper,
   so \(U_\kappa\) does not preserve the extension family; an adjacent direct check \([B,S]\ne0\) is given below);
   the closer-token record is fixed to PRE 3 \(\to\) POST 4; the payload wordings of findings 6 (complementary sets
   in \((s,\sigma)\), half-lines in \(\sigma\) on each \(s\)-sheet) and 7 (MASA-commutant phrasing of the
   \(\tau\)-clause) are applied; the stray `\(Gamma(1)=1\)` backslash is fixed.

Net, bounded within the tested classes: of the four tested structure-induced admissibility classes, two are provably
**empty** (semibounded, \(\tau\)-covariant) and the two **nonempty** ones (\(\mathcal R\), \(\Phi\)) are distinct,
neither contained in the other, both strictly containing the phase circle, neither with a distinguished point.
Within the structures this background provides the extension parameter is **neither eliminated nor selected**: it
survives as a genuine modulus, and every extension carries the same fixed \(\tau\)-symmetry-breaking signature.
Problem A is untouched; no status label moves; nothing is closed.

The payload differs from `insert-r1.tex` by exactly the three gatekeeper-authorized edit spans and nothing else;
this is proved by construction and by injected-mutation tests (`diff_payload_r1_r2.py`, M1/M2/M3 each rejected).

## Target and status

- Edge `A.map.rank4-odd-q-extension-selection` (rank 2, chain-4 dispatch head), named by review-153-r2 Open avenues
  item 1 with the review-152-r1 blind-proof criterion. SME scout 20261201-1836 route 1 is recorded in
  `reports/graph/frontier.yaml` as a co-source; that scout file was not re-read this round (pointer only).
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

digest + targeted reads. This round read in full: `review-r1.md` (sha1 `202798d0fb7ddbc20627102c103eae0be7868508`,
14,235 B - the round-2 input pin; every byte of the corrected payload clause is taken from its "Corrected snippet"
fence and every required action from its Findings), `proposal-r1.md`, `payload_src_r1.tex`, `insert-r1.tex`, the
three r1 check scripts and `make_payload_r1.py`, and `scripts/payload_kit.py` (guard semantics for the new
token-count controls). The live `chapters/appH-microscopic-proofs.tex` was re-hashed before anchoring: sha1
`37d26e1cc9ed9d98843416183675c86d4b362874`, 995,450 B - the tree has not moved since round 1 (digest treated as
weak; anchors re-verified against live bytes: unique two-line anchor at byte 53122, PRE line 361). Unreadable
files: none. No proposal outside 147-154 was reused for claims; no new literature was consulted (see Literature).

## History of the round and per-finding closure

| review-r1 finding | round-2 action | where |
|---|---|---|
| 1 blocking: false two-signedness mechanism clause | payload clause replaced byte-for-byte by the review's authorized snippet (LF source sha1 of snippet `42c3fc6357b2bbc04b8ec66ff3d4e878288fe890`, 635 B; byte-equality proved at LF and CRLF level by `diff_payload_r1_r2.py`); `check_154_E1_symbol_r2.py` witnesses use the corrected \(Q=u+v\)/\(Q=u-v\) construction, sample the on-line point for both \(n\) parities, add the item-117 even-\(n\) counterexample teeth, and reword the r1 "including the line u=v=0" print (finding 4); regeneration with new pins and a fresh compile certificate | payload; Sec.1 S2; Verification |
| 2 major: false class-coincidence row | record replaced by the class descriptions \(\mathcal R=\{WU_0: WW̄=\mathrm{id}\}\cong\) antilinear involutions of \(K_+\) and \(\Phi\) = direct integral of sheet-local unitaries; neither contains the other; both strictly contain the phase circle; non-selection per class (the class form is corrected at round 3 per review-r2 finding 1: entrywise-conjugate bar form, not the withdrawn condition) | Result 2; Sec.2, Sec.3, Sec.4; Claim classification |
| 3 major: body repeats false mechanism, tier unqualified | two-signedness retiered: established off \(u=v=0\) on the checked families; at \(u=v=0\) odd \(n\); FALSE at \(u=v=0\) even \(n\) (stated exception); every passage that said "every point" corrected | Result 1; Sec.1 S2; Claim classification |
| 4 minor: untested on-line branch, misleading print | new r2 script (r1 script retained unmodified as audit trail): on-line odd-\(n\) flip control `B-on-line-odd-n-pair-flips`, even-\(n\) single-sign counterexample control `B-on-line-even-n-single-sign`, reworded prints; `witnesses` returns `None` on-line for even \(n\) | check_154_E1_symbol_r2.py |
| 5 minor: closer-token record miscount | record fixed: PRE 3 (appH L324, L337, L359) \(\to\) POST 4; asserted by `make_payload_r2.py` (aborts otherwise) | Verification; Special instructions |
| 6 minor: "complementary half-lines of \(\sigma\)" | payload now reads "complementary sets of positive measure in \((s,\sigma)\) (half-lines in \(\sigma\) on each \(s\)-sheet)" | payload span 2 |
| 7 minor: \(\tau\)-clause phrasing; blindness paragraph; `\(Gamma(1)=1\)` typo | payload \(\tau\) clause rewritten to the intertwiner/MASA-commutant statement (conclusion unchanged); blindness paragraph states the defect-data nature of the phase freedom and denies the \(U_\kappa\)-orbit reading with the commutator evidence; typo fixed to `\(\Gamma(1)=1\)` | payload span 3; Sec.2; Decisions 6 |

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

*S1 (symbol).* Unchanged from r1: \(S\) is a product of three differential operators in fixed order, so its total
principal symbol is the product of principal symbols: \(\sigma(E+n+1)=\mathrm i(u\xi_u+v\xi_v+\sigma)\),
\(\sigma(B)^n=(-4\xi_u\xi_v)^n\), \(\sigma(D)^m=(\mathrm i\sigma)^m=(-1)^j\mathrm i\,\sigma^m\); product
\((-1)^{n+j+1}4^n(u\xi_u+v\xi_v+\sigma)\sigma^m(\xi_u\xi_v)^n\), total order \(L=1+2n+m\). Exact symbolic extraction
at \((n,m)\in\{(1,1),(1,3),(2,1),(2,3),(3,1)\}\) with rejecting teeth (`A-wrong-power-sigma-detected`,
`A-wrong-E-sign-detected`).

*S2 (two signs; corrected statement, finding 1).* Put \(Q=u+v\) when \(u+v\ne0\), and \(Q=u-v\) otherwise; then
\(Q\ne0\) exactly off the single point \((0,0)\). Take \((\xi_u,\xi_v)=(1,1)\) in the first case and \((1,-1)\) in
the second, so \(u\xi_u+v\xi_v=Q\) in both, and set \(\sigma=2Q\) (witness \(+\)) and \(\sigma=-Q/2\) (witness
\(-\)). Then \(u\xi_u+v\xi_v+\sigma\in\{3Q,Q/2\}\), of the sign of \(Q\) and nonzero, while \(\sigma^m\) takes
opposite signs since \(m\) is odd, and \((\xi_u\xi_v)^n\) is the same nonzero constant for both witnesses: \(p_S\)
takes opposite signs at every point off \((0,0)\), for every \(n\ge1\) and every odd \(m\). On the line
\(u=v=0\): \(p_S=(-1)^{n+j+1}4^n\sigma^{m+1}(\xi_u\xi_v)^n\); \(m+1\) is even so the \(\sigma\) factor is positive
and the sign is that of \((\xi_u\xi_v)^n\), which flips under \(\xi_u\mapsto-\xi_u\) exactly when \(n\) is odd; for
even \(n\) the symbol at this single point has a single sign for all \((\xi,\sigma)\). r1's two mechanism
statements are both false and are withdrawn: the flip \(\sigma\mapsto-\sigma\) leaves
\((u\xi_u+v\xi_v+\sigma)\sigma^m\) of one sign for generic covectors (example: \((u,v)=(1,0)\),
\((\xi_u,\xi_v)=(1,1)\), \(\sigma=\pm1\): same-sign values), and \(\xi_u\mapsto-\xi_u\) multiplies the line value
by \((-1)^n\). Downstream nothing weakens: every open set contains points off \((0,0)\) where the two witnesses
work, and the oscillatory-form argument concentrates on a single such point (script C's bump at \((0.7,0)\)).
Teeth in `check_154_E1_symbol_r2.py` section B: opposite-sign nonzero \(Q\)-witness values at 100 off-line points
covering both parities of \(n\) and \(m\in\{1,3,5\}\); the odd-\(n\) on-line flip (control
`B-on-line-odd-n-pair-flips`); the even-\(n\) on-line counterexample (five sampled momentum/\(\sigma\) tuples,
one sign and nonzero; `witnesses` correctly returns `None`) - the item-117 lesson applied (control
`B-on-line-even-n-single-sign`); an even-power perturbation \(\sigma^m\to\sigma^{m+1}\) kills the off-line
two-signs mechanism (fires on 15/16 points); the fixed-\(\sigma\) pair is degenerate on the line exactly for even
\(n\), as the case analysis says.

*S3 (form asymptotics).* Unchanged from r1 and re-run identically: with the constant chart measure, for
\(u_\delta=\mathrm e^{\mathrm i(\xi_u u+\xi_v v+\sigma\tau)/\delta}\varphi\),
\(\langle u_\delta,Su_\delta\rangle=\delta^{-L}c+\mathrm O(\delta^{1-L})\), \(c=\int\mathrm{Re}\,p_S\,|\varphi|^2
\mathrm d\mu\). Numerically (\(n=m=1\), \(L=4\)): form\(+\) = +4.55e3/+3.46e4/+1.74e5 at
\(\delta=0.25/0.15/0.1\) against predicted leading +4.44e3/+3.43e4/+1.73e5 (ratios 1.0243/1.0088/1.0039) and
form\(-\) negative at all three \(\delta\) (-1.44e2/-1.31e3/-6.97e3), growth exactly \(\delta^{-4}\); sign-flipped
claim rejected; \(\lambda\)-part invisible in the real form (control); symmetry
\(\langle f,Sg\rangle=\langle Sf,g\rangle\) holds at \(\lambda=n+1\) to 1.4e-15 and fails at \(\lambda=3\).

*C1 (no semibounded extension).* Unchanged: a self-adjoint extension bounded below would bound the core form
below, contradicting S2-S3 at any point off \((0,0)\); semibounded realizations require a semibounded operator, so
Friedrichs and Krein are absent for \(S\) and every \(S_U\) has spectrum unbounded both ways. The corrected S2
uses only off-line witnesses, so this line is untouched by finding 1 (the single exceptional point is a single
point and cannot support a lower bound on an open set).

### 2. R1 - reality is a proper constraint that selects nothing

Unchanged computations: chart conjugation \(\mathcal C\) (on data, \(g(\sigma)\mapsto\overline{g(-\sigma)}\)) is
antiunitary between the defect spaces (\(\nu\) odd, \(1/|\nu|\) even; 480-point grids to 1e-12); compatibility for
\(\mathcal D_U=\{g_++Ug_+\}\) reads exactly \(UC_-U=C_+\); the flip \(U_0\) satisfies it, and so does
\(e^{\mathrm i\theta}U_0\) for **every** real \(\theta(y,\sigma)\) (the phase cancels across the flip - the r1
\(\theta\)-parity correction, retained); a generic complex unitary mixing the data fails (relative violation
1.265); the compatible set is proper, contains \(U_0\ne e^{\mathrm i}U_0\ne\mathrm{id}\), and selects no point.

*Class description (finding 2, replacing r1's orbit/coincidence record; characterization corrected at round 3 per
review-r2 finding 1).* Writing \(U=WU_0\) with \(W\) a linear unitary of the \(+\) defect space and \(C\) the chart
conjugation \((CG)(\sigma)=\overline{G(-\sigma)}\), the condition \(UC_-U=C_+\) is equivalent to \(WW̄=\mathrm{id}\),
the bar the entrywise conjugate in the flip basis - equivalently \(C_-U\) is an antilinear involution of \(K_+\).
The reality-compatible class is \(\mathcal R=\{WU_0: W\ \text{unitary},\ WW̄=\mathrm{id}\}\). The phase circle
lies in \(\mathcal R\) for every real \(\theta(y,\sigma)\) (the phase multiplier cancels across the flip - no
parity condition), and the containment is strict: any non-constant phase multiplier \(e^{\mathrm i\theta(y,\sigma)}U_0\) — of either parity, since the phase cancels across the flip — lies in \(\mathcal R\) and is not of the form constant-phase \(\times\,U_0\). This supersedes r1's statement that the admissible set
is the single orbit \(\{e^{\mathrm i\theta}U_0\}\): that orbit is a proper subfamily of \(\mathcal R\).

*Blindness (review-152-r1), stated precisely (finding 7).* The phase family \(\{e^{\mathrm i\theta}U_0\}\) is the
orbit of the **defect-data internal freedom** - post-multiplication of the defect data by \(e^{\mathrm i\theta}\),
a freedom internal to the parametrisation of the defect data - and any criterion blind to that freedom cannot
distinguish points of the orbit. It is **not** the item-152 \(U_\kappa\) internal unitary freedom: the gatekeeper
verified \([B_E,S]=-2nB^{n+1}D^m(E+\lambda-2n)\ne0\) (review-r1 finding 7), so conjugation by \(U_\kappa\) does not
preserve the symmetric operator and \(U_\kappa\) does not act within the extension family; the r1 wording that
could be read as identifying the two freedoms is replaced. An adjacent fact I verified directly for this record:
\([B,S]\ne0\) on test monomials for \((n,m,\lambda)=(1,1,2),(2,1,3),(1,3,2)\) (r1 already recorded
\([B,E]=2B\)), so the \(B\)-flow likewise does not normalize \(S\).

### 3. D3 - flow covariance: one class empty, one nonempty non-singleton

Unchanged computations: \([S,\partial_\tau]=[S,\partial_\varphi]=[S^t,\partial_\tau]=0\) exactly (symbolic, with
detectability teeth); \(\tau\)-translations act on data as \(M_{t_0}:g\mapsto e^{\mathrm i\sigma t_0}g\); an
extension reduces the whole \(\tau\)-group iff \(UM_+(t_0)=M_-(t_0)U\) for all \(t_0\); an intertwiner of the
scalar multiplication algebra, after identifying fibres, lies in the commutant of the MASA of
\(\sigma\)-multiplications and is therefore \(\sigma\)-decomposable, while the supports \(\{\nu_+>0\}\) and
\(\{\nu_- >0\}\) are complementary (multiplicity tables checked: \(\sum_s\min(m_+,m_-)=0\) in every case), so
\(U=0\), impossible: **no self-adjoint extension commutes with the whole \(\tau\)-translation group** and every
extension carries the same fixed \(\tau\)-breaking signature; a single translation time admits nonzero
intertwiners (rank 320 on the test grid; fails at \(t_0'=0.31\)), so the group hypothesis is essential (recorded,
control-backed). The payload clause now states the intertwiner/MASA-commutant form of the decomposability step
(finding 7); the conclusion is unchanged.

*\(\varphi\) class, corrected record (finding 2).* The \(\varphi\)-label is untouched by \(U_0\) (identity on the
\(\varphi\)-Fourier sheets, checked against label operators), so \(\Phi\) - the class of extensions whose
parameter decomposes over the \(\varphi\)-action, i.e. the direct integral of arbitrary sheet-local unitaries
between the sheet-restricted defect data - is nonempty (it contains \(U_0\) and all \(e^{\mathrm i\theta}U_0\) with
\(\varphi\)-local \(\theta\)) and non-singleton. r1's claim that every \(\varphi\)-covariant member is
reality-compatible and that the two classes coincide is **withdrawn**: the two commutation conditions act on
different structures (\(C\) is \(y\)-local and flips \(\sigma\); the \(\varphi\)-action is \(\sigma\)-blind).
Neither class contains the other (finding-2 examples), and the intersection strictly contains the phase circle.
Both \(\mathcal R\) and \(\Phi\) are non-singleton with no distinguished point, so the non-selection conclusion
now reads per class, not per coset.

### 4. Net statement, hypothesis class, and what would still be needed

The four tested classes are structure-induced admissibility conditions of the kind the blindness criterion allows.
Outcome map: semibounded - empty; \(\tau\)-covariant - empty; reality-compatible - proper non-singleton class
\(\mathcal R\); \(\varphi\)-covariant - proper non-singleton class \(\Phi\); \(\mathcal R,\Phi\) neither contains
the other, both strictly contain the phase circle, neither admits a distinguished point. No further selection is
derivable from these structures, and no extension beyond the named empty classes is excluded. The obstruction
depends on exactly these hypotheses: (H1) the operator is a monomial dressing \(G_{n,j,\lambda}\) on this rank-4
background and density, core \(C_c^\infty(\Omega)\) (core changes cannot rescue semiboundedness - a form-level
statement - nor affect the conjugation/commutant arguments); (H2) the admissible mechanisms are the tested
unitary-covariance/positivity class; (H3) no extra sector content is coupled to the boundary data. Relaxations,
ranked derivation-first (unchanged from r1, with the class-correction note): (1) modular/state-compatibility
criteria against the explicit family (edge `A.map.rank4-relax-h3-criteria`; the transfers are the family
\(\{e^{\mathrm i\theta}U_0\}\subset\mathcal R\cap\Phi\), the classes \(\mathcal R,\Phi\) themselves, and the fixed
\(\tau\)-breaking signature); (2) selection inside the full reality class \(\mathcal R\) (review-r1 avenue 2 -
\(\mathcal R\) is far larger than the tested circle and was not exhausted); (3) twisted-flow covariance;
(4) fermion/ghost fibre content changing the defect-support geometry; bottom, record-only: mixed-dressing
no-skew and background-specificity.

### Literature

No literature is imported as a result in either round; the payload is citation-free (its own guard forbids
`\cite`), and no new reference was consulted in round 2 (all r2 changes are corrections inside the package's own
computations and record). Framework facts used as established operator-theory background only: von Neumann's
parametrization of self-adjoint extensions by unitaries between deficiency spaces, the Friedrichs and Krein
extensions of semibounded symmetric operators, and the MASA/bicommutant commutant fact for scalar multiplication
algebras; each is re-derived in the text wherever it carries a target-relevant step. No bibliography entry is
added. The forbidden NEGATIVE SPACE citations were not consulted.

## Claim classification

- top-symbol identity of \(S\): **established** (general Leibniz proof + exact symbolic extraction at 5 \((n,m)\),
  with rejecting teeth)
- two-signedness of \(p_S\): **established** off the single point \(u=v=0\) by the exact \(Q=u+v\)/\(Q=u-v\)
  witness construction (verified at 100 off-line points, both parities of \(n\)); at \(u=v=0\) **established for
  odd \(n\)**; at \(u=v=0\) with even \(n\) the symbol has a **single sign** - stated as the exception of the
  claim, with counterexample teeth (r1's "every point" and its two mechanisms: **withdrawn**, false)
- oscillatory form asymptotics \(\delta^{-L}\!\int\mathrm{Re}\,p_S+\mathrm O(\delta^{1-L})\): **established**
  (constant-coefficient integration by parts) with numerical ratio/growth confirmation at \(\delta\ge0.1\)
- no semibounded extension; Friedrichs/Krein absent; spectra unbounded both ways: **established derivation**
  (uses only off-line witnesses; untouched by the exception point)
- reality compatibility \(UC_-U=C_+\), flip and full phase family compatible, generic mixing incompatible,
  non-singleton: **established** (algebra + 1e-12 numerics with teeth)
- class descriptions \(\mathcal R=\{WU_0: WW̄=\mathrm{id}\}\cong\) antilinear involutions of \(K_+\)
  (equivalently: \(UC_-U=C_+\) iff \(W\) equals its entrywise conjugate in the flip basis, iff \(C_-U\) is an
  antilinear involution of \(K_+\)) and
  \(\Phi\) = direct integral of sheet-local unitaries; neither contains the other; both strictly contain the
  phase circle; intersection strictly contains it: **established** by direct computation of the two commutation
  conditions (the gatekeeper re-derived the equivalence in review-r2 Checks; r1's coincidence row and the r2
  record's conjugation-by-\(C\) variant are **withdrawn** as record errors)
- the three commutators vanish exactly: **established** (symbolic, teeth)
- \(\tau\)-group no-go: **established derivation** conditional on the standard MASA-commutant lemma (stated; the
  r2 payload clause states the intertwiner/commutant step precisely, conclusion unchanged); group-vs-single-time
  **established** by explicit counterexample
- \(\varphi\)-covariant extensions exist and are non-singleton: **established**
- phase freedom is a defect-data internal freedom, not the \(U_\kappa\) orbit: **established** given
  \([B_E,S]=-2nB^{n+1}D^m(E+\lambda-2n)\ne0\) (gatekeeper-verified, review-r1 finding 7; adjacent direct check
  \([B,S]\ne0\) by me)
- net non-selection (per class) and fixed symmetry-breaking signature: **conditional result** - conjunction of
  the above, bounded by (H1)-(H3)
- anything about the matrix UV completion, Problem A progress, \(\kappa\), or a physical consequence of the
  \(\tau\)-breaking: **not claimed** (open)

## Proposed changes

File: `chapters/appH-microscopic-proofs.tex` - one pure insertion (r2 payload), no edits, no deletions; the r1
bytes were never integrated, so this replaces r1's proposal bytes, not manuscript text.

- Anchor (unchanged from r1; re-verified against the live tree this round: unique two-line anchor, `pre.count==1`,
  byte 53122, PRE line 361, preceded by a CRLF blank line): the two lines `\paragraph{Missing step.}` / `An
  error-controlled identification of the algebraic inclusion generated`. The insertion goes immediately before
  the anchor, i.e. directly after the item-153 paragraph on odd powers. The Missing-step paragraph and the
  sec:status-B section stay unchanged below the insertion.
- Kept: everything else, verbatim, including the preceding paragraphs' closers ("...they do not close
  Problem~A.") - the token occurs at appH L324, L337, L359 above the insertion (finding-5 count fix), and the
  splice does not depend on it.
- Diff from r1's proposed bytes: exactly three spans - (1) the two-signedness mechanism clause replaced by the
  review's Corrected snippet (635 B, byte-equal; finding 1), (2) "complementary half-lines of \(\sigma\)" ->
  "complementary sets of positive measure in \((s,\sigma)\) (half-lines in \(\sigma\) on each \(s\)-sheet)"
  (finding 6), (3) the \(\tau\)-clause "would commute with all multiplications ... would decompose over
  \(\sigma\)" -> the intertwiner/MASA-commutant phrasing with the same conclusion (finding 7). Nothing else
  changed (+359/+65/+125 B = +549 B on the LF source; proof in `diff_payload_r1_r2.py` with mutations M1-M3).
- Stale passages elsewhere: unchanged from r1 - a scan of all chapters for
  "Friedrichs|Krein|semibounded|semi-bounded|von Neumann (unitary|criter)" returns only L359 (item 153), the
  Problem B replica-sector lines L776/789/803/818 and L2084 (different operators/objects; no contradiction; L818
  sets the ASCII "Krein" spelling precedent the payload follows). Nothing to replace.
- Payload (inserted bytes; LF shown, spliced CRLF; ASCII; no `\cite`/`\ref`/`\eqref`/`\label`; one display; no
  status/priority/completion words; closer token once in the payload; 5075 B LF source, 5091 B CRLF payload):

```latex
\paragraph{Extension-selection tests on the symmetric odd member.} Keep the same background, the chart \(x\), the set \(\Omega\), the density \(\rho=\ell^{-2}r^{-2}\) and the core \(C_c^\infty(\Omega)\) of the paragraph on odd powers, and write \(S\) for the symmetric odd member \(G_{n,j,n+1}\) with \(n\ge1\) and \(m=2j+1\), of deficiency \((\infty,\infty)\). Its self-adjoint extensions are the von Neumann family \(S_U\), labelled by unitaries \(U\) from \(\ker(S^*-\mathrm i)\) to \(\ker(S^*+\mathrm i)\) carried by the functions \(G(y,\sigma)\) on the fibres where \(\nu=\mu/(4^n(-1)^n s^n(-\mathrm i\sigma)^m)\) is positive; the fibre weight there is the closed form of the displayed fibre norm, which at \(\lambda=n+1\) equals \(1/|\nu|\), and \(\nu\) is real and odd in \(\sigma\), so the two defect spaces are carried by complementary sets of \(\sigma\). Three structural tests act on the parameter \(U\). \emph{Reality.} The chart coefficients of \(S\) are real, so chart conjugation \(C\), which on the data sends \(\sigma\) to \(-\sigma\) and leaves the fibre weight invariant, maps \(\ker(S^*-\mathrm i)\) antiunitarily onto \(\ker(S^*+\mathrm i)\), and \(S_U\) is compatible with \(C\) if and only if \(UC_{-}U=C_{+}\). The \(\sigma\)-flip \((U_0G)(y,\sigma)=G(y,-\sigma)\) satisfies this, and so does \(e^{\mathrm i\theta}U_0\) for every real function \(\theta(y,\sigma)\), while a unitary that mixes the data need not: reality is a proper constraint, but its solutions form a family without a distinguished point, so it selects no extension. \emph{Semiboundedness.} With \(\xi_u,\xi_v,\sigma\) the momenta conjugate to \(u,v,\tau\), the top-order part of \(S\), of total order \(L=2n+m+1\), is
\[
p_S=(-1)^{n+j+1}4^n\,(u\xi_u+v\xi_v+\sigma)\,\sigma^m\,(\xi_u\xi_v)^n ,
\]
which is real, and takes both signs at every point off the single point
\(u=v=0\): with \(Q=u+v\) when \(u+v\ne0\) and \(Q=u-v\) otherwise, the
momenta \((\xi_u,\xi_v)=(1,1)\) or \((1,-1)\), matched to the sign of
\(Q\) in \(u\xi_u+v\xi_v\), and \(\sigma\) set to \(2Q\) or \(-Q/2\) give
\(u\xi_u+v\xi_v+\sigma\in\{3Q,Q/2\}\) of one sign while \(\sigma^m\)
reverses because \(m\) is odd; on the line the symbol is a nonzero
multiple of \(\sigma^{m+1}(\xi_u\xi_v)^n\), which takes both signs when
\(n\) is odd and a single sign when \(n\) is even. Every open set
contains points off that line, so the form conclusion below is
unaltered. Writing \(\mathrm d\mu=\rho\,\mathrm d^4x\), for oscillatory core data \(u_\delta=\mathrm e^{\mathrm i(\xi_u u+\xi_v v+\sigma\tau)/\delta}\varphi\) with \(\varphi\in C_c^\infty(\Omega)\) and any fixed momentum, the quadratic form satisfies \(\langle u_\delta,Su_\delta\rangle=\delta^{-L}c+\mathrm O(\delta^{1-L})\) with \(c=\int p_S|\varphi|^2\,\mathrm d\mu\), and choosing the bump and the witness momentum so that \(c\) is positive or negative shows that the form of the core is unbounded above and below on every open set. Consequently no self-adjoint extension of \(S\) is semibounded, neither the Friedrichs extension nor the Krein extension exists, and the spectrum of every \(S_U\) is unbounded in both directions. \emph{Flow covariance.} The commutators \([S,\partial_\tau]\), \([S,\partial_\varphi]\) and \([S^t,\partial_\tau]\) vanish identically, and \(\tau\)-translations act on the defect data as multiplication by \(e^{\mathrm i\sigma t_0}\). If an extension \(S_U\) commuted with every \(\tau\)-translation, then \(U\) would intertwine the multiplications \(e^{\mathrm it\sigma}\) on the two defect spaces, so after identifying the fibres it would lie in the commutant of the MASA of \(\sigma\)-multiplications and hence decompose over \(\sigma\); since the two defect spaces are carried by complementary sets of positive measure in \((s,\sigma)\) (half-lines in \(\sigma\) on each \(s\)-sheet), every \(\sigma\)-decomposable unitary between them is zero, contradicting unitarity. The \(\tau\)-translation symmetry of \(S\) is therefore realised by no self-adjoint extension, and every extension carries the same fixed \(\tau\)-symmetry-breaking signature; for a single translation time nonzero intertwiners do exist, so it is the group hypothesis that forces the conclusion. The \(\varphi\)-label is untouched by the flip, so \(\varphi\)-covariant extensions do exist and form a non-singleton family. In sum, two of the tested classes of admissible extensions are provably empty, the semibounded and the \(\tau\)-covariant ones, while each of the two nonempty ones, the reality-compatible and the \(\varphi\)-covariant ones, contains no distinguished point: within the structures this background provides, the extension parameter is neither eliminated nor selected, it survives as a genuine modulus, and every extension shares the same fixed symmetry-breaking signature in \(\tau\). These are exact operator identities and exact symbolic checks on this background and this density only; they select no extension as matrix-derived, they leave the extension parameter and the choice of \(\kappa\) open, and they do not close Problem~A.
```

- Verification that the proposal block matches the spliced bytes: the block above is generated programmatically
  from `insert-r2.tex` (EOL-normalized): `payload_src_r2.tex` sha1 (LF) `70d44d20dcef01bc793d561b8bfffe0736243384`,
  `insert-r2.tex` sha1 (CRLF) `897f9345251ce4335d21a71d0df55fa60aed32ab` (5091 B, CRLF=15),
  `appH-spliced-r2.tex` sha1 `e24431f60c4c7d703be16c04d2d94c33fe1b0afa` (1,000,541 B).
- No changes to `bib/`, `chapters/` beyond this splice (which the integrator performs from `appH-spliced-r2.tex`
  or by re-running the generator), no figure/code changes.

## Verification scripts

All in this folder. Every check script carries injected-error positive controls that `raise` if they fail to fire
(no vacuous controls; the r2 round itself caught two dead controls by this discipline - see Decisions 12).

Round-2 artifacts:

- `make_payload_src_r2.py` (sha1 `09eb51e63162f873d4ecb7bf5a9445116d7ce886`): builds `payload_src_r2.tex` from
  `payload_src_r1.tex` (pin `4996fe4b...`) by exactly the three authorized spans, with the finding-1 old/new
  clauses recovered byte-exactly from `review-r1.md` (pins: review sha1 `202798d0...`, old clause 276 B, new
  snippet sha1 `42c3fc6357b2bbc04b8ec66ff3d4e878288fe890`); composition identity and span bookkeeping asserted.
  **ALL PASS, EXIT = 0** (output: "wrote payload_src_r2.tex: 5075 B, sha1 70d44d20...", delta 549 B = f1 +359,
  f6 +65, f7 +125).
- `payload_src_r2.tex` (5075 B, sha1 `70d44d20dcef01bc793d561b8bfffe0736243384`).
- `check_154_E1_symbol_r2.py` (sha1 `481f36adf6e941c0bf6de01c4372cc5c75ded024`) -> `check_154_E1_symbol_r2.out`
  (sha1 `acdf794a56ce47c1f3152a7b3a87d2f633d5272f`): sections A, C, D as r1 (C numerics byte-identical); section B
  corrected: \(Q\)-witnesses on 100 off-line points, odd-\(n\) on-line flip, even-\(n\) counterexample. **FIRED=12,
  ALL PASS, EXIT = 0.** Invariants: five lines "c_L == claim: True   c_L real: True"; "Q-witnesses opposite-sign
  and nonzero on 100 off-line points (incl. the line u+v=0 through Q=u-v); the point (0,0) is checked
  separately"; delta lines +4.5475e+03 (1.0243) / +3.4555e+04 (1.0088) / +1.7409e+05 (1.0039), form- negative at
  all three deltas; symmetry diff 1.44e-15. New controls vs r1: `B-on-line-odd-n-pair-flips`,
  `B-on-line-even-n-single-sign` (r1's `B-on-line-flip-via-xixi` retained; the r1 on-line pair is now correct only
  for odd \(n\), which the function enforces).
- `diff_payload_r1_r2.py` (sha1 `cac2b9734655041cf8a16d809f26308fe3107a2f`) -> `diff_payload_r1_r2.out` (sha1
  `67eaed1b0af8d5d868a6c74aac580fc37cc1999c`): recovers old1/new1 from the review bytes; proves
  SRC-COMPOSITION-OK (src2 = src1 + exactly the three replacements), FINDING-1-BYTEEQUAL-OK (the payload span
  byte-equals the authorized snippet at LF and CRLF level), INSERT-COMPOSITION-OK (insert-r2 = insert-r1 + the
  three CRLF-form replacements); mutations M1 (extra reword outside the spans), M2 (finding-1 swap missing),
  M3 (authorized span byte-tampered) each rejected. **FIRED=3, ALL PASS, EXIT = 0.**
- `make_payload_r2.py` (sha1 `30ae6205e9925ac0f69b25d1163ee36caf59573f`): r2 generator, same structure as r1;
  pins PRE `37d26e1c...`/995,450 B (aborts on drift) and src2 `70d44d20...`; closer-token PRE 3 asserted (aborts
  otherwise), POST 4 asserted; payload_kit `check_payload` guards CLEAN + token-count pins for the new tokens
  (`\ne` 1, `\in` 2, `\{3Q,Q/2\}` 1, `\((s,\sigma)\)` 1, `\(2Q\)` 1) each with injected controls; escape-survival
  real + synthetic control; 4 item-154 extra guards with controls; 8 r2-specific controls (token drops,
  backslash-survival drops for `\sigma^{m+1}` and `\ne`, inline-group drop for `\(2Q\)` via token-count,
  brace-escape loss); span bookkeeping (3 old spans absent, 3 authorized spans present once); POST=PRE+INS by
  slicing; writes `insert-r2.tex` (5091 B) and `appH-spliced-r2.tex` (1,000,541 B). **TOTAL-CTRL-FIRED=36
  (kit 23 + extras 4 + escape-survival 1 + new-token 8), 0 DEAD.**
- One-time byte fixers, retained for audit (each printed its proof line): `fix_ctrl_name_r2.py` (`992e1182...`)
  and `fix_ctrl_name2_r2.py` (`c14b5f12...`) corrected the sheet-token control's guard-name literal (a dead
  control caught by the control discipline); `fix_in_pin_r2.py` (`b175d81e...`) corrected the `\in` token pin
  1->2 (the honest count: the r1 text's own `\varphi\in` usage carries a second `\in`; a pin-mismatch abort
  caught it); `fix_q_ctrl_r2.py` (`d779608f...`) retargeted the q-witness control from `inline-balance` (a
  pairing check, blind to removing both delimiters) to the `token-count` guard on `\(2Q\)`.

Round-1 artifacts, RETAINED UNMODIFIED and re-run this round (outputs reproduce byte-identically except the
appended "EXIT = 0" marker that the saved .out files carry): `check_154_E1_symbol.py` (`461c5f23...`, .out
`9c96b72e...`; retained as the r1 audit artifact - its section-B on-line branch is the finding-1 defect, r2
script supersedes it), `check_154_reality.py` (`8006d03b...`, FIRED=6), `check_154_dilation.py` (`01c756ff...`,
FIRED=6), `payload_src_r1.tex` (`4996fe4b...`, 4526 B), `insert-r1.tex` (`7415cf73c7fb6c0c447b1e78fa9d18786fee4a26`,
4533 B), `appH-spliced-r1.tex` (`a1dbdbbeaf22d6cd10962234ba97703ab399ae19`, 999,983 B), `make_payload_r1.py`
(`96fbfbca...`), `make_proposal_r1.py` (`90d46a00...`), `proposal-r1.md` (`8d2729ff...`), `review-r1.md`
(`202798d0...`).

Reproduction pack (re-run commands and expected invariant outputs):

```
# from proposals/154-a-odd-q-extension-selection/
python -I make_payload_src_r2.py        # ALL PASS; 'wrote payload_src_r2.tex: 5075 B, sha1 70d44d20...'
python -I check_154_E1_symbol_r2.py     # FIRED=12 / ALL PASS / 'EXIT = 0'; invariants above
python -I diff_payload_r1_r2.py         # FIRED=3 / ALL PASS / 'EXIT = 0'; 'FINDING-1-BYTEEQUAL-OK'; M1-M3 rejected
python -I check_154_reality.py          # FIRED=6  / ALL PASS (r1, retained)
python -I check_154_dilation.py         # FIRED=6  / ALL PASS (r1, retained)
# from the repo root
python -I scripts/payload_kit.py selftest    # SELFTEST PASS (23 positive controls fired; ...)
python -I proposals/154-a-odd-q-extension-selection/make_payload_r2.py
python -I scripts/payload_kit.py cert C:/Users/redgi/scratch-154-cert-r2 \
  chapters/appH-microscopic-proofs.tex=proposals/154-a-odd-q-extension-selection/appH-spliced-r2.tex \
  --probe "Extension-selection tests on the symmetric odd member" --probe "unbounded above and below"
```

Generator output (reproduced):

```
PRE pin OK: sha1 37d26e1cc9ed9d98843416183675c86d4b362874, 995450 B
CLOSER-TOKEN PRE count = 3 (finding-5 record input)
ESCAPE-SURVIVAL-OK (backslash-command multiset src == payload)
payload guards: CLEAN        (23 CTRL-FIRED kit controls + 4 extras + escape-survival + 8 r2 new-token controls;
                              TOTAL-CTRL-FIRED=36, 0 DEAD)
SPAN-BOOKKEEPING-OK (3 old spans absent, 3 authorized spans present once)
CLOSER-TOKEN PRE 3 -> POST 4 (finding-5 record verified)
wrote insert-r2.tex (5091 B) and appH-spliced-r2.tex (1000541 B)
PRE   sha1 37d26e1cc9ed9d98843416183675c86d4b362874  995450 B
INS   sha1 897f9345251ce4335d21a71d0df55fa60aed32ab  5091 B  CRLF=15
POST  sha1 e24431f60c4c7d703be16c04d2d94c33fe1b0afa  1000541 B      (1000541 = 995450 + 5091)
anchor PRE line 361, POST line 376;  payload POST lines 361-375
```

Compile certificate (`cert_r2.out`, sha1 `51c18d22984aa9c8042d17098cb8b99719af18ff`; reproduced):

```
e24431f60c4c7d703be16c04d2d94c33fe1b0afa chapters/appH-microscopic-proofs.tex (1000541 B)
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 481 pages, 3504735 bytes        (= live baseline 481; net +0 pages)
probe 'Extension-selection tests on the symmetric odd member': 1
probe 'unbounded above and below': 1
throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
control (trailing space injected): git diff --check rc=2 -> FIRED
CERT PASS
```

Right-margin: the certificate reports **zero** Overfull \hbox (threshold 2pt), so the corrected clause adds no
overfull box despite changing line breaking (the review's requirement at review-r1 L50).

## Decisions Taken

r1 decisions 1-7 stand unchanged (theta-parity correction; intrinsic flow formulation; commutator claim hygiene;
ASCII "Krein"; anchor and run-in shape; the \(\lambda=1/|\nu|\) evaluation - whose stray `\(Gamma(1)=1\)` is now
written `\(\Gamma(1)=1\)` per finding 7; ComplexWarning documentation). Round-2 decisions, all routine (no
status/priority/scope/core change), each taken toward the infrared / full-GR derivation:

8. **Corrected two-signedness tiered exactly as authorized (finding 3):** established on the checked
   \((n,m)\)-families off \(u=v=0\) with the single exceptional point stated; never re-inflated to "every point";
   the exception stated in Result, S2, the claim table and the payload alike.
9. **Class record (finding 2, round-3 corrected)** follows the review's corrected descriptions verbatim in
   substance (\(\mathcal R\) via \(WW̄=\mathrm{id}\), the entrywise conjugate in the flip basis, antilinear
   involutions via \(C_-U\); \(\Phi\) as direct integral of sheet-local unitaries; neither contains the other;
   both strictly contain the phase circle), with the non-containment examples attributed to finding 2 rather than
   re-proved from scratch; every r1 sentence asserting coincidence, shared coset or "same family" was rewritten,
   not merely annotated. The earlier wording of this item attributed to the review a different symbol; review-r2
   finding 1 corrected the attribution - the review says the entrywise-conjugate (bar) form, and the corrected
   characterization is used throughout this round (see the round-3 closure section below).
10. **Blindness paragraph** rewritten to state the defect-data nature of the phase freedom; the review's
    \([B_E,S]\) formula recorded as gatekeeper-verified, and the adjacent \([B,S]\ne0\) check computed directly
    for this record (three \((n,m,\lambda)\) cases) so the finding-7 consequence does not rest on quotation alone.
11. **r2 check script as a new filename** (`check_154_E1_symbol_r2.py`) rather than editing r1's: the r1 file is
    the artifact the r1 review certified; supersession is recorded here and in the script header.
12. **New-token hygiene controls added for every new payload token** (`\ne`, `\in`, `\{3Q,Q/2\}`, `\((s,\sigma)\)`,
    `\(2Q\)`) each with an injected positive control (item-144 lesson). Two dead controls and one wrong pin were
    caught before completion by this discipline: the sheet-token control's guard-name literal (twice) and the
    q-witness control retargeted off `inline-balance` (a delimiter-pairing check, structurally blind to removing
    an inline group's both delimiters) onto the `token-count` guard; the `\in` pin corrected 1->2 by the honest
    count. The r2 generator now runs 36 controls, 0 dead.
13. **Record format:** the two r2 .out files carry the same trailing `EXIT = 0` marker convention as the r1 .out
    files, so re-runs compare byte-identically.

No RESEARCHER-DECISION flags were outstanding for this folder beyond the review findings themselves; none of the
above was deferred to the author.

## Milestone assessment

Routine. No MILESTONE.md trigger applies: Problem A stays OPEN / CRITICAL PATH for the matrix-derived label /
PROGRAMME CONDITIONAL; nothing is closed, no missing step is derived, no milestone-digest change occurs. Round 2
changes no conclusion relative to round 1 - it makes two of round 1's statements correct (one by the authorized
payload replacement) and one record accurate; the gatekeeper already fixed the PROGRESS: first OPEN: 1/2 count in
review-r1.

## Status-label recommendation

Unchanged, none proposed. Derived from `chapters/ch17-agenda.tex` `sec:ch17-done` (L696-733): the critical-path
set is A, B, C, D1, E, F, G-derived, N. Problem A's ledger label (appH L15-17) and Problem B's label are
untouched by this package (the payload contains no status vocabulary; guards prove it). Frontier bookkeeping for
`A.map.rank4-odd-q-extension-selection` (not a manuscript label): outcome split - semibounded class provably
empty (Friedrichs/Krein absent); \(\tau\)-covariant class provably empty (fixed symmetry-breaking signature for
the whole family); reality-compatible class \(\mathcal R\) and \(\varphi\)-covariant class \(\Phi\) both proper,
non-singleton, neither containing the other, both strictly containing the phase circle; no selection within
either class; two-signedness holds off \(u=v=0\) with the even-\(n\) exception at that point; \(\kappa\) open;
Problem A untouched.

## Author decision needed

None. Spacetime remains emergent throughout: every object computed lives on the already-integrated rank-4
background chart as a coordinate representation; no fundamental metric is introduced or presupposed.

## Remaining open step

The original edge question - is a von Neumann extension of \(G_{n,j,n+1}\) selected or excluded by matrix-model
structure - remains open in the full sense beyond the tested classes (H1)-(H3): closing it needs either (a) a
proof of non-selection for all structure-allowed admissibility mechanisms (modular-state criteria - ranked
avenue 1), (b) a matrix-model structure outside those classes that reduces the family to a point, or (c) a UV
completion in which the \((\infty,\infty)\) operator never appears as a boundary interaction. Within the tested
classes the package closes the question with the outcome above. The corrected class record sharpens where the
missing ingredient can sit: selection inside the full reality class \(\mathcal R\) (review-r1 avenue 2) is
untested and \(\mathcal R\) is far larger than the circle that was tested, and the review ranks a matrix-side
measure/inner product on the fibre-data space (avenue 1, the item-153 "additional input") as the most promising
route - the operator-level analysis is blind to it by construction. What transfers unchanged: the explicit family
\(\{e^{\mathrm i\theta}U_0\}\subset\mathcal R\cap\Phi\), the classes \(\mathcal R,\Phi\) and their descriptions,
the support geometry driving the \(\tau\)-group no-go, and the fixed \(\tau\)-symmetry-breaking signature, as
direct inputs to `A.map.rank4-relax-h3-criteria` and to any twisted-flow test. The \(\kappa\) selection and the
Missing step (\(K_0\)/\([\hat X,\Phi]\to H_D\) identification) are untouched; nothing here releases Problem B
from `ass:dictionary`.

## Special instructions for the gatekeeper

Round-2 scope limits: this package selects no extension, excludes no extension beyond the two named empty
classes, does not touch Problem A/B labels or \(\kappa\), asserts no physical consequence of the \(\tau\)-breaking,
and claims nothing beyond review-r1's authorized corrections (no new mathematics was introduced: the only new
computation is the adjacent \([B,S]\ne0\) check recorded in section 2, and the finding-1 payload bytes are the
review's own snippet). Please verify mechanically first: (i) `diff_payload_r1_r2.py` - that the finding-1 payload
span byte-equals the review's Corrected snippet (the script recovers both from `review-r1.md` itself; if you
dispute the fence boundaries, the snippet sha1 `42c3fc6357b2bbc04b8ec66ff3d4e878288fe890` fixes them) and that
the r1->r2 delta is confined to the three spans (M1-M3 must all be rejected); (ii) `make_payload_r2.py` - PRE pin
against the live appH (must match `37d26e1c...`/995,450), TOTAL-CTRL-FIRED=36 with 0 DEAD, closer-token PRE 3 ->
POST 4, POST=PRE+INS byte-identity; (iii) the certificate on `appH-spliced-r2.tex` (`cert_r2.out`: rc=[0,0,0,0],
0 undefined, 0 Overfull >= 2pt, 481 pages, probes 1/1). Re-derive rather than re-run: the corrected S2 witness
mechanism (including that the even-\(n\) exception at \((0,0)\) is genuine and harmless to C1 because every open
set contains off-\((0,0)\) points); the class descriptions \(\mathcal R\) and \(\Phi\) if you dispute them (they
are the review's own finding-2 descriptions, recorded not re-proved beyond the identity-\(W\) example and the
constant-phase subgroup); the blindness sentence against review-152-r1's criterion. Record notes: the closer token
"they do not close Problem~A" occurs at appH L324, L337, L359 above the insertion (three times - r1's "twice/3"
count was wrong, finding 5), four times in POST; expected, not a splice error. r1 files are retained unmodified
(hashes listed in Verification scripts; re-derive from `git`/disk read-only if checking). No citation was
imported; no bib entry is proposed; the forbidden NEGATIVE SPACE list was untouched; do not read
\(\tau\)-breaking as an anomaly claim.

## What is NOT claimed

- No closure or softening of Problem A (label verbatim, untouched); no status/priority/completion change; no scope
  change; nothing "solved" or "complete".
- No extension is selected; no point of the von Neumann family is privileged; the extension parameter and
  \(\kappa\) both remain open inputs.
- Two-signedness at \(u=v=0\) with even \(n\) is **not** claimed (it is false; the single-sign counterexample is
  part of the record); no "every point" formulation anywhere.
- No coincidence of \(\mathcal R\) and \(\Phi\), no equality of their intersection with the phase circle, and no
  containment of either class by the other is claimed (all three are false as equality/containment; the phase
  orbit is not the \(U_\kappa\) orbit either); r1's corresponding statements are withdrawn, not softened.
- The semiboundedness no-go is not a proof of essential self-adjointness (extensions exist, deficiency
  \((\infty,\infty)\)); it excludes only semibounded realizations and the Friedrichs/Krein constructions.
- Both exclusions are bounded to: monomial dressings \(G_{n,j,\lambda}\), this rank-4 background and density
  \(\rho=\ell^{-2}r^{-2}\), core \(C_c^\infty\); they do not transfer to other backgrounds, densities, or
  operator families, and no second background is assumed to exist.
- The \(\tau\)-symmetry-breaking signature is an operator-theoretic fact, not a physical anomaly, trace anomaly
  or selection mechanism; no physical consequence is computed.
- No claim about fermions, ghosts, gauge constraints, state/modular criteria, or the matrix UV completion
  (beyond the named hypotheses H1-H3); nothing here releases Problem B from `ass:dictionary`, and spacetime
  remains emergent (the chart is a coordinate representation of the fixed background, not a fundamental metric).
- No literature result is imported; no bib entry added; the earlier mid-research even-\(\theta\) belief is
  superseded and must not be re-imported.

## Review-r2 finding-1 closure (round 3)

Round 3 is a **record-only** correction of review-r2 finding 1 (Major; the sole outstanding finding; review-r2:
ACCEPT WITH REQUIRED REVISIONS, OPEN 0/1, disposition "revise - single record-only edit (finding 1); then
integrate as-is at ordinal 79 without re-running the certificate"). Payload bytes and all three splice pins are
unchanged; the bytes integrated at ordinal 79 are the round-2 bytes. This file supersedes `proposal-r2.md` for
the record; `proposal-r2.md` is retained unmodified (sha1 `686f4b5213798d6e8fd67e424f45318ef0fd9e1e`).

**The defect (gatekeeper finding 1).** The r2 record asserted, at five locations, that the condition
\(UC_-U=C_+\) is equivalent to the \(CWC\)-conjugated involution condition, with reality characterized by
\(\theta\) even in \(\sigma\). That equivalence is false: every phase multiplier is reality-compatible for
**any** parity, and the asserted condition is strictly stronger than reality.

**The correction (the gatekeeper's required replacement, quoted verbatim from review-r2.md, sha1 pinned).** The
class-description sentence at all five record locations - Result item 2 (old L24-31), the finding-2 closure-table
row (old L86), Sec. 2 "Class description" (old L159-169), the claim-classification bullet (old L249-253; the
review cited the old L249-251, the lines carrying the wrong symbol), and Decisions item 9 (old L434-438; the
review cited old L434-436) - now carries the gatekeeper's replacement:

> the condition \(UC_-U=C_+\) is equivalent to \(WW^{*}{}^{\!\overline{\;\;}}=\mathrm{id}\), i.e. to \(WW̄=\mathrm{id}\) with the bar the entrywise conjugate in the flip basis (equivalently \(C_-U\) is an antilinear involution of \(K_+\)); the reality-compatible class is \(\mathcal R=\{WU_0: W\ \text{unitary},\ WW̄=\mathrm{id}\}\)

[gatekeeper instruction "use the review-r1 spelling WW-macron `=\mathrm{id}` verbatim" - applied: the
`WW^{*}{}^{\!\overline{\;\;}}` intermediate rendering inside the quotation is the review's own artifact and is
NOT re-used in the record body; the five spans use the review-r1 macron spelling.]

and the strictness-witness sentence (old L164-168) is replaced by:

> any non-constant phase multiplier \(e^{\mathrm i\theta(y,\sigma)}U_0\) — of either parity, since the phase cancels across the flip — lies in \(\mathcal R\) and is not of the form constant-phase \(\times\,U_0\)

The misattributed Decisions-9 wording ("follows the review's descriptions verbatim in substance ... via" the
wrong symbol) is corrected at S5: the review says the entrywise-conjugate (bar) form.

**Witness facts (gatekeeper re-derivation, review-r2 finding 1 and Checks mandate 3 - cited, not new original work).** The r2 record had asserted the strictly stronger condition \(WW^{\#}=\mathrm{id}\) with \(W^{\#}:=CWC\) - reality plus commuting with the flip, which is what the earlier even-\(\theta\) belief really was - and the gatekeeper's re-derivation gives the counterexample \(W=M_{e^{\mathrm i\theta}}\) with non-even \(\theta\): defining-condition residual \(0\) to \(10^{-17}\) while \(\|WW^{\#}-\mathrm{id}\|=2.73\ne0\). Under the corrected bar form every phase multiplier (any parity) is reality-compatible, so the even/odd-parity alternative the r2 record had offered is empty. The non-containment examples survive unchanged under the corrected form (review-r2 Checks: \(\Phi\ni\) real sheet-local \(90^\circ\)-rotation with defining residual \(2.0\); \(\mathcal R\ni\) the \(\sigma\)-flip \(W\) with \(WWW̄=\mathrm{id}\), not \(\varphi\)-local; both classes strictly contain the phase circle and the intersection strictly contains it - any non-constant phase multiplier).

**Corrected claim (classification unchanged in kind).** The reality-compatible class is
\(\mathcal R=\{WU_0: W\ \text{unitary},\ WW̄=\mathrm{id}\}\), equivalently \(\{AC_+: A\) an antilinear
involution of \(K_+\}\) (review-r1 finding 2); the defining residual equals \(\|WW̄-\mathrm{id}\|\) on four
random unitaries and vanishes for all tested phase multipliers, constant, odd and even in \(\sigma\) (gatekeeper
re-derivation, review-r2 Checks). The r2 record's conjugation-by-\(C\) variant is **withdrawn** (false as a
characterization), not softened.

**Open avenues (carried forward; the re-ranked list of review-r2 is authoritative and supersedes the r2 body's
section-4 ordering; (2) is enlarged by the corrected characterization).** (1) a matrix-side measure or inner
product supplying a weight on the fibre-data space - the operator-level analysis is blind to it by construction
(item-153's "additional input"); most promising; (2) selection criteria inside the full reality class
\(\{WU_0: WW̄=\mathrm{id}\}\) (regularity of \(W\) in \(\sigma\), \(B\)-flow behaviour, locality), strictly
larger than the tested circle - and larger than the r2 paragraph described - not exhausted; (3) relaxations of
\(\tau\)-covariance (\(\tau^{+}\)-semigroup covariance; explicit \(\tau\)-symmetry breaking by the state) - the
no-go needs the full group; (4) mixed dressings (frontier rank-14 edge), record-only.

**Review-r2 note 2** (codim-2 locus wording): no action (the phrase is byte-locked in the authorized r1 snippet
and the open-set sentence insulates the conclusion).

### Round-3 pins (the script re-verifies each from disk on every run)

- live `chapters/appH-microscopic-proofs.tex`: sha1 `37d26e1cc9ed9d98843416183675c86d4b362874`, 995450 B (PRE pin; tree unmoved; this round moves no manuscript byte)
- `insert-r2.tex`: sha1 `897f9345251ce4335d21a71d0df55fa60aed32ab`, 5091 B (INS; byte-unchanged from round 2)
- `appH-spliced-r2.tex`: sha1 `e24431f60c4c7d703be16c04d2d94c33fe1b0afa`, 1000541 B (POST; POST = PRE[:53122] + INS + PRE[53122:] re-proved from disk)
- `payload_src_r2.tex`: sha1 `70d44d20dcef01bc793d561b8bfffe0736243384`, 5075 B (LF source; byte-unchanged)
- `proposal-r2.md`: sha1 `686f4b5213798d6e8fd67e424f45318ef0fd9e1e`, 50570 B (retained unmodified)
- `review-r2.md`: sha1 `f9dbf03203ab20af50edda1b7bb56c4bac3f8807`, 13490 B (source of the authorized replacement strings, extracted at run time)
- all payload scripts, generators, check scripts and `.out` files of rounds 1-2 are untouched this round; no generator was re-run and no compile certificate was re-run (gatekeeper waiver: "payload bytes and all three pins unchanged by the record fix")

**Spans of the record delta** (`proposal-r2.md` is pure ASCII, so the ranges quoted there are byte ranges; in
`proposal-r3.md` the multi-byte characters (macron U+0304, em dash U+2014) occupy two or three bytes each in UTF-8, so the r3 numbers below are character
offsets, not byte offsets; all ranges half-open; the script recomputes them from the pinned inputs):
- HEADER: proposal-r2.md [0,52) = 52 chars (bytes: file is ASCII) -> proposal-r3.md [0,149) = 149 chars; delta +97
- S1 Result item 2 (old L24-31): proposal-r2.md [1976,3394) = 1418 chars (bytes: file is ASCII) -> proposal-r3.md [2073,2939) = 866 chars; delta -552
- S2 closure-table finding-2 row (old L86): proposal-r2.md [7836,8207) = 371 chars (bytes: file is ASCII) -> proposal-r3.md [7381,7873) = 492 chars; delta +121
- S3 Sec. 2 Class description (old L159-169): proposal-r2.md [15384,17636) = 2252 chars (bytes: file is ASCII) -> proposal-r3.md [15050,16153) = 1103 chars; delta -1149
- S4 claim-classification bullet (old L249-253): proposal-r2.md [23420,24311) = 891 chars (bytes: file is ASCII) -> proposal-r3.md [21937,22594) = 657 chars; delta -234
- S5 Decisions item 9 (old L434-438): proposal-r2.md [41184,42118) = 934 chars (bytes: file is ASCII) -> proposal-r3.md [39467,40335) = 868 chars; delta -66

### Round-3 verification

- `diff_record_r2_r3.py` generates this file byte-deterministically from the pinned `proposal-r2.md` + the strings
  extracted from the pinned `review-r2.md` and checks the delta; re-run `python -I diff_record_r2_r3.py`:
  expected `FIRED = 3 / 3`, `ALL PASS`, `EXIT = 0`. Controls: M1 (extra reword outside the authorized spans),
  M2 (authorized replacement missing), M3 (replacement tampered - the withdrawn condition re-imported as the
  class characterization) each rejected; the clean control passes. Content guards: every
  \(\mathcal R=\{WU_0\) definition carries the macron spelling on its line (G1); the withdrawn condition appears
  nowhere as a characterization and exactly once total, in the single authorized mention of this section (G2);
  the macron spelling is absent from `proposal-r2.md` (G3); the gatekeeper witness sentence appears exactly
  twice (S3 and the quotation above) (G4).

### Round-3 gatekeeper notes (record-only; the round-2 Special-instructions section above stands unchanged)

- Scope: this round changed only the five record spans, the title line and this tail. No payload byte, script,
  pin, anchor, bib entry or label moved; no certificate re-run (waived for this change class). Please verify:
  the `proposal-r2.md` and payload-file hashes, the splice identity, the prefix identity (everything outside the
  declared spans byte-identical), and the G1-G5 guards. The corrected characterization \(UC_-U=C_+\) iff
  \(WWW̄=\mathrm{id}\) is the gatekeeper's own re-derivation quoted at review-r2 Checks mandate 3 and
  review-r1 finding 2 (defining residual equal to \(\|WW̄-\mathrm{id}\|\); zero for every phase multiplier) -
  re-derive independently if you dispute it; this round adds no new mathematics of its own.
- The withdrawn \(CWC\) symbol must NOT propagate to `frontier.yaml` or any other file (gatekeeper instruction,
  review-r2 finding 1). The pathfinder should take the corrected characterization from this closure section.
- Nothing is selected, excluded or closed; Problem A's ledger label stands verbatim; no milestone trigger fires
  (routine); spacetime remains emergent.
