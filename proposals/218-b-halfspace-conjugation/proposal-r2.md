# Proposal 218-b-halfspace-conjugation, round 2

## Changes from r1

Review r1 verdict: ACCEPT WITH REQUIRED REVISIONS | M3 | PRIOR-CLAIM-ERROR, OPEN 0/1. This round changes only the
item-218 insert payload (N1-N4) and its regenerated mechanics. No mathematics changed; `sym218.py` was re-run anyway
(`SYM218 PASS 48/48`, sha1 80dbaf5c unchanged). The full word diff is `payload_r1_r2.diff` (3 hunks: payload lines 12, 14, 16).

| Finding | Severity | How addressed | Payload text (r2) |
|---|---|---|---|
| N1 | major | Applied verbatim. (a) Qualifier appended to the "whole content" sentence. (b) Scope sentence inserted directly after "...or Moyal corrections." | (a) "...of the state prepared by \(H_-\) for the whole content, in the sense of the doubled integral with the fields identified across the slice used in the preceding paragraphs." (b) "The factorisation of the connection sector at \(\Sigma\), its edge modes and the measure of the matrix integral are not treated." |
| N2 | minor | Applied at both sites. Both keys exist in `bib/namcg.bib` (L760 `OsterwalderSchrader1973`, L770 `OsterwalderSchrader1975`); the comma-joined form is already used three times in appH. Generator cite guard now requires `{OsterwalderSchrader1973,OsterwalderSchrader1975}` x2, with a CTRL that fires on a one-key cite. | "the reconstruction of~\cite{OsterwalderSchrader1973,OsterwalderSchrader1975}"; "the positivity of~\cite{OsterwalderSchrader1973,OsterwalderSchrader1975}" |
| N3 | minor | Applied verbatim. | "from the Euclidean Gaussian measure of the background with a pairing of the class above" |
| N4 | minor (recommended) | Applied. The clause is attached to the input sentence of the scope paragraph, which is where (I) is scoped; the following sentence states the class of "the statement on the matrix algebra", so the pointer is scoped by the next sentence. | "...or for the Gaussian measure beyond its two-point function, and it is not inherited from a reflection of the matrix integral, by the statement on the matrix algebra." |
| P1 | blocking for the follow-up, not this payload | Not in this round, per the orchestrator. Recorded below as the queued item-219 replace-type correction (3(c) full scan), with the review's corrected wordings quoted. | none |

**No mathematical error found in the review snippets**, so all are used verbatim. Placement choices (the only
non-verbatim decisions): N1(b) sits immediately after "...or Moyal corrections." as instructed; N4 is joined to the
existing input sentence with ", and" (a separate sentence starting "It is not inherited..." would leave "It" without
an antecedent in the new sentence).

**N1 consistency sweep of the other payload sentences.** "whole content" now occurs exactly once, and only with the
qualifier (guarded). The two other occurrences of "reduced density matrix" are "that reduced density matrix" (the
P-doubled integral "is that reduced density matrix in the scalar and ghost sectors and on the background of the bosonic
sectors"), which refers back to the qualified object and so inherits the doubled-integral sense. That matters for the
ghosts, which are not in the OS space (review N1): the statement about them is a statement about the doubled integral,
not about an OS vector. No other sentence asserts a tensor factorisation, an edge-mode treatment or a property of the
matrix measure. The r1 "Result" claim "reduced density matrix of the H_- state for the whole content" is restated below
with the qualifier.

**Pins.** PRE unchanged (re-hashed): 30fc1acf7da877a93f1a4fdc0c39f9015a86a272, 1,325,185 B. Same two-line anchor at PRE
L2943. New SRC/INS/POST below. Closer 15 -> 16. No status tokens.

## Result

Unchanged in substance from r1; restated with the N1 qualifier.

- **Lemma O (exact, bounded).** No linear or antilinear automorphism or anti-automorphism of a nondegenerate 4d Weyl
  algebra acting affinely on the generators (nor an (anti)Poisson diffeomorphism in the Poisson limit), composed with
  an O(D) index map and fixing the background, induces a reflection of the slice: Pf(-Theta) = Pf Theta in 4d forces
  det M = 1. The 2d control shows the obstruction is dimension-specific.
- **Lemma G (exact).** A pairing a(x) -> L(x) a(xbar) maps every recorded matrix gauge transformation to a gauge
  transformation iff L = c Theta(x) Pbar Theta(xbar)^{-1}, c a nonzero constant. On the radial block class this is
  P_* (c = 1), the pullback of one-forms in A = a omega (the emergent cotangent-frame reflection). P and the chart-alone
  reflection fail. The Maxwell (gauge-invariant) part is P_*-invariant only; the alpha = 1 operator is invariant under
  all three.
- **Reflected two-point forms at constant Theta-bar (exact for Dirac; numerical plus one exact rational point for field
  strengths).** PSD for P_* with the lift Gamma_n; wrong lifts and P-lifts fail.
- **Conditional (on input (I): OS reconstruction from the Euclidean Gaussian measure of the background; plus
  ass:dictionary, ass:emergent-op).** The conjugation is P_*, up to c and the lift, and rho_D defined with P_* is the
  reduced density matrix of the H_- state for the whole content **in the sense of the doubled integral with the fields
  identified across the slice** (the extended-space object). The factorisation of the connection sector at Sigma, its
  edge modes and the matrix-integral measure are not treated. This fixes the choice left open by the item-217 M1
  condition.

Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Target and status

Unchanged from r1 (re-checked against the review's verbatim quote).
- Problem B, appH L2202-2205: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The
  first-law identity is established, but the stationarity condition for the tensor block is not derived." ch17: "CRITICAL
  PATH; OPEN." No discrepancy.
- Critical-path set (ch17 criterion plus ledger): A, B, C, D1, E, F, G-derived, N. Unchanged.
- Sub-target: the conjugation of the half-space state (item-217 M1). Classification: PROGRAMME-CONDITIONAL.

## Source reading

Digest + targeted reads (not a full scan). For this round: review-r1 in full; proposal-r1 in full; payload_src_r1.tex;
make218_r1.py, test_pins_r1.py, cert218_r1.py; `bib/namcg.bib` L760 and L770 (both OS keys present); grep of
`chapters/*.tex` for the comma-joined OS cite (3 occurrences, all appH). PRE re-hashed: matches. No chapter passage
outside the r1 reading is relied on. The round-1 reading list stands (proposal-r1 "Source reading").

## Research and reasoning

Unchanged from r1 (sections 0-6 of proposal-r1); the gatekeeper re-derived Lemma O, Lemma G, the Dirac positivity and
the pullback reading exactly. The round-2 edits are scope/attribution edits:

- **N1.** Input (I) with gauge-invariant probes gives no tensor factorisation across Sigma; the doubled integral with
  all a^mu identified across the slice is the extended-space object, consistent with the recorded electric-centre input
  (appH L2738). The qualifier says exactly that the identification is of the doubled integral used in the preceding
  paragraphs (items 215-217). The scope sentence adds the two exclusions items 216/217 already list.
- **N3.** Off the background the measure is generically not P_*-invariant, so (I) is meaningful for the background
  measure, with perturbed H_- states as vectors in its reconstruction. The scope phrase "its positivity is not
  established ... at first order in t" now reads as a statement about that vector-level extension, as intended.
- **N4.** Lemma O shows the slice reflection is not induced by a matrix-algebra symmetry (within its class), so the
  positivity in (I) cannot be inherited from a reflection of the matrix integral; the clause removes the apparent tension
  with the recorded finite-N RP failure for index reflections (appH L4293-4303).
- **Literature.** OS 1973 (CMP 31, 83) and OS 1975 (CMP 42, 281) are both in bib; OS 1975 completes the reconstruction
  proof. Whether OS 1973 itself covers spinor fields was not independently verified (as in r1); the Dirac positivity is
  computed in sym218, not imported. No bib change, so citecheck is not required.

## Claim classification

As r1, with C1 restated:

| # | Claim | Class |
|---|---|---|
| O1-O3 | Lemma O and 2d control | established (exact, bounded: class stated) |
| G1-G6 | Lemma G, radial block, images, pullback, Maxwell vs alpha = 1, Dirac same condition | established (exact) |
| R1 | Dirac reflected forms | established (exact, constant Theta-bar, two-point) |
| R2 | Field-strength reflected form PSD under P_* | established numerically; exact at one rational point |
| R3 | Component forms at alpha = 1 | established (constant Theta-bar) |
| I | State space of the slice = OS reconstruction from the Euclidean Gaussian measure of the background with a pairing of the class | **input** |
| C1 | Under I: conjugation is P_* (up to c and lift); rho_D with P_* is the reduced density matrix for the whole content in the sense of the doubled integral with fields identified across the slice | conditional (I, ass:dictionary, ass:emergent-op) |
| C2 | The P-doubled integral equals that object in the scalar and ghost sectors and on the bosonic background; same first-order replica data along rotation-invariant directions; differs elsewhere in the connection sector | conditional (I) |
| U | Positivity off constant Theta-bar / at first order in t / beyond two points; factorisation of the connection sector, edge modes, matrix measure; replica selection; stationarity; EE | unresolved |

## Proposed changes

### File: chapters/appH-microscopic-proofs.tex. Insert only.

**Anchor** (unchanged; unique; PRE L2943), directly after the item-217 paragraph whose last line ends "...or derive
Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL." plus a blank line:

    \paragraph{Nearest published statements and the reduced-action charge mechanism (conditional; not closure).}
    The nearest published analogues compute entanglement

**Insertion.** The block below plus a trailing CRLF blank line, immediately before the anchor. No existing text changed.
B closer count 15 -> 16.

**Payload** (LF source `payload_src_r2.tex`, 9,311 B; inserted as CRLF, 9,329 B, 17 CRLF). This block is
byte-identical to `payload_src_r2.tex` (spliced in by script):

```latex
\paragraph{The conjugate of the half-space state and the matrix gauge transformations (conditional; not closure).}
Keep the setting of the two preceding paragraphs: the Poisson limit, the Gaussian order, the radial block background, the slice \(x^2=0\) and the half-spaces \(H_\mp\). Consider pairings that act on the chart by \(x\mapsto\bar x=(x^1,-x^2,x^3,x^4)\) and on the fluctuations pointwise linearly, \(a(x)\mapsto L(x)\,a(\bar x)\), with a spinor lift for the Dirac fields. Among them are \(P\) (\(L=\bar P=\operatorname{diag}(1,-1,1,1)\)), \(P_\ast\) (\(L=\operatorname{diag}(-1,1,1,1)\)) and the reflection of the chart alone (\(L=1\)).

\emph{No reflection of the slice from the matrix algebra.} Let a linear or antilinear automorphism or anti-automorphism of the Weyl algebra \([x^\mu,x^\nu]=\mathrm i\bar\Theta^{\mu\nu}\), with \(\bar\Theta\) nondegenerate, act on the generators by an affine map with linear part \(M\). Then \(M\bar\Theta M^{\mathrm T}=\pm\bar\Theta\). Since \(\operatorname{Pf}(M\bar\Theta M^{\mathrm T})=\det M\,\operatorname{Pf}\bar\Theta\) and \(\operatorname{Pf}(-\bar\Theta)=\operatorname{Pf}\bar\Theta\) in four dimensions, \(\det M=1\). In the Poisson limit a diffeomorphism with \(\phi^\ast\omega=\pm\omega\) likewise preserves \(\omega\wedge\omega\), hence the orientation. If such a map, composed with an orthogonal map of the matrix index, fixes the background, it acts on the chart with determinant \(1\). So neither \(P\) nor \(P_\ast\), nor any pairing that reflects the slice, is induced by a symmetry of the matrix algebra of this kind. In two dimensions, where \(\operatorname{Pf}(-\bar\Theta)=-\operatorname{Pf}\bar\Theta\), a single reflection is anti-symplectic, so this obstruction is four-dimensional.

\emph{The gauge transformations select the pairing.} The pairing maps every matrix gauge transformation \(\delta a^\mu=\{x^\mu,\lambda\}=\Theta^{\mu\nu}\partial_\nu\lambda\) of the paragraph on the Gauss-law edge sector to a gauge transformation if and only if
\[
  L(x)=c\,\Theta(x)\,\bar P\,\Theta(\bar x)^{-1},
\]
with \(c\) a nonzero constant. The image of \(\Theta\partial\lambda\) is \(\Theta N\partial(\lambda\circ\bar P)\) with \(N(x)=\Theta(x)^{-1}L(x)\Theta(\bar x)\bar P\). Evaluating the curl of \(N\partial\mu\) at a point where \(\partial\mu=0\) and the Hessian is arbitrary gives \(N=c(x)\mathbb 1\), and then \(\mathrm dc=0\). Equivalently, the pairing maps the derivations \(\{x^\mu,\cdot\,\}\) to \(c\) times themselves. On the radial block class \(\Theta(\bar x)=\Theta(x)\) and \(L=c\operatorname{diag}(-1,1,1,1)\) for every \(F\) and \(b\). For \(c=1\) this is \(P_\ast\); \(c=-1\) composes it with \(a\mapsto-a\), which changes no coefficient field. The pairing \(P\) maps these transformations to those of the background rotated by \(\pi\) in the \((1,2)\) plane of the matrix index, whose \(\Theta^{12}\) is reversed. The reflection of the chart alone maps them to transformations generated by \(\Theta\bar P\), which is not antisymmetric. In the variable \(A_\nu=a^\mu\omega_{\mu\nu}\), \(P_\ast\) is the pullback of one-forms by the reflection, that is the reflection of the emergent cotangent frame, and it maps \(F=\mathrm dA\) to its pullback. \(P\) is that pullback composed with \((A_1,A_2)\mapsto-(A_1,A_2)\). Neither \(P\) nor the reflection of the chart alone maps the pure gauge \(A=-\mathrm d\lambda\) to a pure gauge, so neither maps the field strength to a function of the field strength. About constant \(\bar\Theta\) the gauge-invariant part of the connection action, the Maxwell action of \(G\), is invariant under \(P_\ast\) and not under \(P\) or the chart alone. The operator at \(\alpha=1\), with symbol \(\tfrac12|p|_G^2\) times the identity of the index, is invariant under all three, so the recorded invariance of the connection operator under \(P\) does not extend to its gauge-invariant part. The Dirac kernel \(\rho\,\gamma_\mu\{x^\mu,\cdot\,\}\) is built from the same derivations, and the uniqueness of \(X_1\mapsto-X_1\) in the paragraph on Dirac fields is the spinor form of the same condition. The structures linear in \(\Theta\) select \(P_\ast\); the coefficient fields quadratic in \(\Theta\) do not distinguish it from \(P\).

\emph{Reflected two-point forms about constant \(\bar\Theta\).} For the Dirac fields take the spinor map \(\Gamma_n=\gamma_\mu\Theta^{\mu2}/|\mathrm dx^2|_G\), the Clifford image of the unit normal of the slice through the frame. It equals \(\operatorname{sgn}(\theta_1)\gamma^1\) and is a lift of the matrix part of \(P_\ast\). The reflected two-point form \(\iint f(x)^\dagger\,\Gamma_nS(\bar x-y)\,f(y)\), with \(S\) the propagator and \(f\) supported in \(H_-\), is fixed at each tangential momentum by the coefficient of the decaying exponential of \(\Gamma_nS\) in the mixed representation. That coefficient is Hermitian with the eigenvalue \(0\) twice and one positive eigenvalue twice, so the form is positive semidefinite for all nonzero \(\theta_1,\theta_2\) and tangential momenta (exact). With the other lift \(\gamma_5\Gamma_n\) the coefficient is Hermitian and traceless, hence indefinite. With the lifts \(\gamma^2\) and \(\gamma_5\gamma^2\) of the matrix part of \(P\) it is not Hermitian. In the connection sector the reflected form of the field strengths under \(P_\ast\) is positive semidefinite (numerical at random parameters and momenta, exact at one rational point). It is negative semidefinite for \(c=-1\) and not positive without the signs of the pullback. On the components \(a^\mu\) at \(\alpha=1\) it is indefinite under \(P_\ast\), with \(a^1\) negative, and positive under the reflection of the chart alone. The scalar and ghost fields carry no index of the block, and the three pairings agree on them; the reflected form of a transverse scalar is positive. So at constant \(\bar\Theta\) the scalar, Dirac and connection sectors satisfy with \(P_\ast\) the positivity of~\cite{OsterwalderSchrader1973,OsterwalderSchrader1975} at the level of their two-point functions, on the gauge-invariant probes in the connection sector. \(P\) is not a reflection of this kind: it is not a symmetry of the Dirac kernel, and in the connection sector it does not map gauge-invariant probes to gauge-invariant probes.

\emph{Consequence for \(\rho_D\).} Suppose that the state space of the slice is the reconstruction of~\cite{OsterwalderSchrader1973,OsterwalderSchrader1975} from the Euclidean Gaussian measure of the background with a pairing of the class above. That pairing then leaves the measure invariant, maps gauge-invariant probes to gauge-invariant probes and has a positive reflected form, and the conjugate of the state prepared by \(H_-\) is its image under the pairing. On the radial block class the first two conditions select \(P_\ast\), up to \(c\) and the lift, and the doubled data depend on neither. Under this condition, which contains the one stated in the paragraph on Dirac fields and fixes the choice left open there, \(\rho_D\) defined with \(P_\ast\) is the reduced density matrix of the state prepared by \(H_-\) for the whole content, in the sense of the doubled integral with the fields identified across the slice used in the preceding paragraphs. The integral doubled with \(P\) in the paragraph on rotation-covariant directions is that reduced density matrix in the scalar and ghost sectors and on the background of the bosonic sectors, and it has the same first-order replica data along directions invariant under the rotations about \(\Sigma\). Along the other directions of the connection sector, statements made with \(P\) concern a different object; the first-order identity and the inversion count hold for \(\rho_D\) with \(P_\ast\) in place of \(P\), as stated in the paragraph on Dirac fields.

These statements are for the Poisson limit, the Gaussian order and pairings that act on the chart by \(x\mapsto\bar x\) and pointwise linearly on the fields. The selection holds on the radial block class. The reflected forms are computed about constant \(\bar\Theta\) at the level of two-point functions. The reconstruction is an input here: its positivity is not established on nonconstant backgrounds, at first order in \(t\) or for the Gaussian measure beyond its two-point function, and it is not inherited from a reflection of the matrix integral, by the statement on the matrix algebra. The statement on the matrix algebra is for maps acting affinely on the generators of a nondegenerate four-dimensional Weyl algebra and, in the Poisson limit, for diffeomorphisms; it does not treat finite matrices, degenerate or commuting backgrounds, or Moyal corrections. The factorisation of the connection sector at \(\Sigma\), its edge modes and the measure of the matrix integral are not treated. No signature is derived, and Assumption~\ref{ass:lorentzian} is not discharged. The wedge is a region of the chart of the Poisson limit, which uses Assumption~\ref{ass:dictionary}, and its identification with a region of the emergent spacetime uses Assumption~\ref{ass:emergent-op}. These statements do not decide which replica is \(\operatorname{Tr}\rho_D^n\), do not establish fixed-volume stationarity of the tensor block and do not derive Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.
```

**References.** `\ref`: ass:lorentzian, ass:dictionary, ass:emergent-op, ass:EE (each once, each defined once; kit check
against 598 labels). `\cite{OsterwalderSchrader1973,OsterwalderSchrader1975}` x2; both keys in bib (L760, L770). No new
labels, no bib changes.

**Stale passages elsewhere: queued follow-up P1 (item 219, not this round).** Review-r1 P1 (PRIOR-CLAIM-ERROR, tier,
M3) is routed to a separate replace-type correction package with its own pins and a 3(c) full scan, because it
changes definitional passages. The affected integrated sentences (review's line numbers, PRE tree):
- L2701: "The reduced density matrix of the state prepared by the half-space \(x^2<0\) is the Gaussian integral over that half-space glued to its image under the reflection \(P\colon x^2\mapsto-x^2\) of the chart and the matrix index."
- L2708: "so its reduced density matrix is the integral over the background doubled by \(P\)".
- L2907: "\(\rho_D\) is the reduced density matrix on the wedge ... with the reflection \(P\) of the chart and the matrix index".
- L2748: "On the radial block class with the reflection \(P\) the reduced density matrix is the integral over the background and the statements above apply".

The review's corrected wording for the first sentence of L2701 (quoted verbatim, for item 219):

```latex
The reduced density matrix of the state prepared by the half-space \(x^2<0\) is taken here to be the Gaussian integral over that half-space glued to its image under the reflection \(P\colon x^2\mapsto-x^2\) of the chart and the matrix index; which pairing gives the conjugate of that state is treated in the paragraph on the conjugate of the half-space state.
```

and, verbatim: "L2708 and L2907 need the analogous \"taken here to be\" wording. L2748 needs \"with the reflection
\(P_\ast\)\" or \"of the bosonic sectors\"." Item 219 must also handle the DtN sentence at L2715 ("...the integral over
the background is therefore not the reduced density matrix of the connection sector"), which was computed for P and for
the chart alone, not for P_*: either re-scope it there (e.g. to the P-doubled and chart-doubled objects) or leave its
P_* version to avenue 1 (recomputing L2704-2706 and L2715-2717 with P_*) with an explicit scope note. Pending item 219,
the inserted paragraph already states, under (I), how the P-built objects relate to rho_D, so the integrated text is not
left with an unflagged contradiction once 218 lands. The forward reference "the paragraph on the conjugate of the
half-space state" in the corrected L2701 wording resolves to the heading of this payload, so item 219 should be
integrated after item 218.

## Verification scripts

All in `proposals/218-b-halfspace-conjugation/`. r1 files untouched.

| Script | sha1 | What it checks |
|---|---|---|
| `sym218.py` (unchanged) | 80dbaf5c | Sections A-G, 48 checks (r1). Re-run: `SYM218 PASS 48/48`. |
| `edit218_r2.py` | 5835a756 | payload_src_r1 -> payload_src_r2: 5 edits (N1a, N1b, N2 x2, N3, N4), each asserted exactly-once (N2 exactly-twice) before and after; TeX bytes via bytes([92]) placeholders; backslashes 409 -> 412, command delta exactly {Sigma: +1}; no control or non-ASCII bytes; writes payload_r1_r2.diff. One-shot is safe (reads r1, writes r2). |
| `derive_make218_r2.py` | eb8e52b7 | Derives make218_r2.py from make218_r1.py by 18 exactly-once byte replacements (CRLF kept); asserts only the two replaced-wording CTRL lines reference r1. |
| `make218_r2.py` | 52be86a7 | As r1, plus: Sigma count 2, total 412 backslashes; 28 content pins (adds N1-qualifier, N1-scope, N2-positivity-cite, N3-background-measure, N4-clause); two-key cite guard + CTRL (one-key cite fires); replaced-wording guard (5 r1 wordings absent) + CTRL (they are present in the r1 payload); "whole content" exactly once; both bib keys present; kit guards + all 23 kit CTRLs; splice; POST by slicing; anchor/blank-line/idempotence CTRLs. |
| `derive_checks218_r2.py` | 9aca37a7 | Derives test_pins_r2.py (4 replacements) and cert218_r2.py (9 replacements, 4 new probes); backslash counts unchanged; no stale r1 tokens. |
| `test_pins_r2.py` | c6380568 | PRE/SRC/INS/POST pins, insert-only, adjacency, mutation CTRLs, closer 15 -> 16. |
| `cert218_r2.py` | 8548e859 | Out-of-repo compile; 18 new probes absent from the whole live book source and present once in the PDF; NEG probes; overfull > 2pt; closer 16; scratch removed. |

### Reproduction pack (repo root)

```
python proposals/218-b-halfspace-conjugation/sym218.py            -> SYM218 PASS 48/48
python proposals/218-b-halfspace-conjugation/make218_r2.py        -> see below
python proposals/218-b-halfspace-conjugation/test_pins_r2.py      -> ALL PINS VERIFIED
python proposals/218-b-halfspace-conjugation/cert218_r2.py        -> CERT218-R2 PASS (<= 10 min)
```

`make218_r2.py` expected lines (from `make218_r2-output.txt`):
- `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`
- `PRE    sha1 30fc1acf7da877a93f1a4fdc0c39f9015a86a272  1325185 B`
- `PAYLOAD source 9311 B (sha1 07124c93c583a8b30d8a1840e99f63839bce9cf3) -> CRLF INS 9329 B (sha1 22d438df9de1dcc710ce96a66146269a38d6652c), CRLF=17`
- `GUARD  backslash counts preserved for 20 commands (total 412); no control bytes`
- `GUARD  content pins present exactly once (28): ...`
- `GUARD  ... cites = {OsterwalderSchrader1973,OsterwalderSchrader1975} x2; CTRL fires on a one-key cite`
- `GUARD  replaced r1 wordings absent (5); CTRL fires on the r1 payload; whole content only with the N1 qualifier`
- `payload guards: CLEAN`, 23 `CTRL-FIRED` lines, no `CTRL-DEAD`
- `POST   sha1 6d3f5fcc7065e53bec982651106bb991ba56c1a0  1334514 B  (PRE + 9329 B); insert-only by slicing; B closer 15 -> 16`
- payload at POST L2943-2959; anchor at PRE L2943 / POST L2960

`cert218_r2.py` expected (from `cert218_r2-output.txt`): `rc=[0, 0, 0, 0]`; `undefined citations: 0, undefined
references: 0, multiply defined: 0`; `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`; `571 pages`; every new probe 1
(18, including the four r2 probes "in the sense of the doubled integral with the fields identified across the slice",
"its edge modes and the measure of the matrix integral are not treated", "it is not inherited from a reflection of the
matrix integral", "Euclidean Gaussian measure of the background"); closer 16; diff-check control FIRED; `CERT218-R2 PASS`.

### Pins

| Pin | Value |
|---|---|
| PRE | 30fc1acf7da877a93f1a4fdc0c39f9015a86a272 (1,325,185 B), unchanged |
| SRC | 07124c93c583a8b30d8a1840e99f63839bce9cf3 (9,311 B, LF, ASCII, 412 backslashes) |
| INS | 22d438df9de1dcc710ce96a66146269a38d6652c (9,329 B, 17 CRLF) |
| POST | 6d3f5fcc7065e53bec982651106bb991ba56c1a0 (1,334,514 B) |
| Anchor | PRE L2943; payload at POST L2943-2959 |
| B closer | 15 -> 16 |
| Right margin | 0 overfull boxes in the whole book (> 2pt: 0) |

## Decisions Taken

1. **Snippets verbatim (N1-N4).** No mathematical error found; minimal placement only (see Changes from r1).
2. **N4 applied** (recommended, optional): it removes an apparent tension with the recorded finite-N RP failure at no
   cost in claims, and it points the reader to Lemma O as the reason, which favours the emergent-frame route.
3. **P1 deferred to item 219** per orchestrator scope; the r2 payload is self-consistent without it and is the
   forward-reference target of the review's corrected L2701 wording, so 218 should land first.
4. r1 Decisions 1-6 stand.

## Milestone assessment

Routine for this payload (no MILESTONE trigger from the insert). The review's M3 flag concerns P1 (prior-claim tier
error in integrated text), which is handled by the queued item-219 correction package.

## Status-label recommendation

Critical-path list (ch17 criterion plus ledger): A, B, C, D1, E, F, G-derived, N. Problem B stays OPEN / CRITICAL PATH /
PROGRAMME CONDITIONAL. No label change; no status tokens in the payload.

## Author decision needed

None.

## Remaining open step

- **Problem B:** fixed-volume stationarity of the tensor block from the microscopic dynamics, with the specified map
  to the emergent metric and without ass:dictionary (gated on A).
- **The conjugation:** derive input (I) (positivity with P_* on radial block backgrounds, at first order in t, beyond
  two-point functions), and treat the factorisation of the connection sector at Sigma, its edge modes and the
  matrix-integral measure.

**Ranked open avenues (derivation-first; review-r1 order adopted):**
1. Recompute the connection-sector conditions (L2704-2706) and the DtN comparisons (L2715-2717) with P_*; positive-aimed,
   recorded inputs only, and needed to re-scope L2715 in item 219.
2. Item 219: P1 replace-type correction of L2701/L2708/L2907/L2748 (and L2715 re-scope or deferral to avenue 1), 3(c)
   full scan.
3. Relax (I) toward the gauge-fixed Krein/majorant reading (selects the chart-alone pairing, treated at L2721): decide
   between the OS and BRST-majorant readings of the half-space state.
4. Replica selection at (6,2), gated on A.
5. P_* positivity on radial backgrounds at first order in t.
6. Locality assumption L.
7. (Bottom) Lemma O at finite N: expected outcome is the same no-go in a further class.

## Special instructions for the gatekeeper

- Re-check only the round-2 diff (`payload_r1_r2.diff`, 3 hunks) against the corrected snippets, the N1 consistency
  sweep, and the regenerated mechanics (pins, two-key cite guard and its CTRL, replaced-wording guard and its CTRL, cert).
- Must not be asserted: a tensor factorisation of the connection sector, an edge-mode treatment, or any property of the
  matrix measure; (I) as derived; any status change.
- The N4 clause's "by the statement on the matrix algebra" carries the class of Lemma O, stated in the next sentence.
- P1 is out of scope here and is queued as item 219 (must integrate after 218).
