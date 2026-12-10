# Proposal 185-a-rank4-hquad-specification, round 2

Revision round on review-r1.md (verdict: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none |
FLAGS: none | PROGRESS: first | OPEN: 0/1). Round 1 established the mathematics in full
(factor-2 forcing, unified all-orders lemma, \(S_2\) disjointness, M\(_0\) chain, \(\mathcal H_-\)
invariance, L1444 sign detail resolved in favour of the printed text); round 2 applies the
single required wording change (M1), the optional m1 wording (applied, since the payload is
touched anyway), the m2 script extension, and the proposal-internal Observation fix.
**No mathematics changed anywhere in this round.** All r1 artifacts are byte-untouched; every
r2 artifact has a new filename.

## Result

\(H_{\mathrm{quad}}\) for the rank-4 \(\mathcal A_{4,12}\) background is **specified**, in the
canonical-member-plus-class form required by review-r1 finding M1:

**Canonical member (scoped headline).** Within the polynomial subclass of symbols, under the
one-particle reading of the trace, \(H_{\mathrm{quad}}=\mathrm d\Gamma_{\mathrm F}(\mathsf h)\)
satisfies the modular comparison identity \(-\mathrm iK_0=\mathrm d\Gamma_{\mathrm F}(k)\) at
every reversal-symmetric order exactly when the one-particle operator on the image of the
\(G_-\) isometry is the canonical member

\[\mathsf h=2k+c\,\mathbb 1=-\frac{2}{\ell}\bigl(\pm X_0+\gamma_2X_2+\gamma_3X_3\bigr)+c\,\mathbb 1,\qquad c\in\mathbb R,\]

that is, exactly twice the charge \(k\) (Euler-orbit modular charge, appH L1310) up to the
constant \(c\) invisible to \(K_0\). Modulo \(c\), this is the unique polynomial admissible
operator at every reversal-symmetric order (the "only if" is the degree separation of r1 §1:
\(f_2=0\), \(f_1=2f_k\), \(c\) free; the factor 2 is forced because \(k\) is homogeneous of
degree 1 for \(\varepsilon\) and the spread formula carries \(\tfrac12\)). The r1 headline was
unscoped and therefore false over the full admissible class (counterexamples \(g=x_0/r\),
\(g=(x_0^2+x_1^2)/r^2\), admissible at every reversal-symmetric order — review-r1 finding M1,
check 9); the scoping "within the polynomial subclass of symbols, at every reversal-symmetric
order" records exactly what the payload's own first admissibility clause and the integrated
characterization at appH L1442–1443 already state.

**General description (the function class).** The full class is the affine symbol class
\(f=2f_k+g\), \(f_k=-\tfrac1\ell(\pm x_0+\gamma_2x_2+\gamma_3x_3)\), with three nested
descriptions: (a) polynomial subclass, every reversal-symmetric order: \(g=c\) (the canonical
member above); (b) \(\mathcal Q\) at the Weyl order \(\mathsf o=\tfrac12\): every \(u_{ab}\) of
\(g\) homogeneous of degree \(-a-b\) (= the second characterization at appH L1443); (c) unified
all-orders lemma (r1, DERIVED), \(\mathcal Q\) at every reversal-symmetric order \(\mathsf o\):
the \(x_0\), \(x_1\) coefficients of \(g\) homogeneous of degree \(-1\), the \(x_0^2,x_0x_1,x_1^2\)
coefficients of degree \(-2\), and \(u_{00}=(1-2\mathsf o)\tfrac{\ell^2}{2}(u_{20}-u_{02})+\chi\)
with \(\chi\) of degree \(0\); (c) specializes to (a) and (b). Descriptions (b) and (c) are the
ones the discharge claim rests on, and they are correctly scoped; the M1 fix does not weaken
the discharge.

Consequences, unchanged from r1: the canonical member is order-weight independent
(\(-\mathrm iK_0=k\) for every reversal-symmetric \(\mathsf o\), all \(\gamma\), signs, \(c\));
\(-\mathrm iK_0=\mathrm d\Gamma_{\mathrm F}(k)\) then holds for every reversal-symmetric order,
independently of the unselected field \(\mathsf e_\upsilon\); \(2\pi(-\mathrm iK_0)=-\ln\Delta_{\mathcal M}\)
for every regular \(\mathcal M\) in the Euler sector, with \(\mathcal M_0\) the upper sign,
\(k=\) Weyl quantization of \(\zeta\cdot p\). The candidate class is disjoint from the excluded
\(S_2\) (\(\mathsf L_w\), degree 2) at both signs; a negative would require the additional
hypothesis that \(H_{\mathrm{quad}}\) is the second variation itself. One of the five labelled
inputs at appH L1449 (the class of \(H_{\mathrm{quad}}\)) is conditionally discharged; the
other four remain inputs. **Problem A stays OPEN; nothing is closed; no status, priority or
completion label changes; the payload does not claim the matrix dynamics selects \(H_{\mathrm{quad}}\);
spacetime remains emergent.**

## What changed from round 1 (per review-r1.md findings)

| item | finding | r2 action | location |
|---|---|---|---|
| 1 | M1 (MAJOR): unscoped headline biconditional | payload line 5 replaced by the gatekeeper's corrected snippet **verbatim** (polynomial scoping + "at every reversal-symmetric order"); remainder of the sentence, the display, and line 11's three descriptions unchanged | payload_src_r2.tex line 5 = POST L1457 |
| 2 | M1 second part: proposal Result carries the same unscoped phrasing | Result section restructured as canonical-member-plus-class with explicit scoping (above); the discharge claim explicitly not weakened | this file |
| 3 | m1 (MINOR, applied): conditional clause names two of four remaining inputs | payload line 19 clause now "under the two readings of the preceding paragraph and the normalization \(-\mathrm iK_0\)" — the gatekeeper's complete wording verbatim; names the commutator-matrix reading (L1449 input list verified: five inputs, the two readings are the third and fourth); \(\mathsf o\) omitted, defensible since the canonical member needs no \(\mathsf o\) | payload_src_r2.tex line 19 = POST L1471 |
| 4 | Observation: proposal §2 misquotes L1444 as "not reversal-symmetric" | fixed in the re-rendered passage below: appH L1444 says "not symmetric" (about the operator; \(\mp2\mathrm i\) is an imaginary constant, cf. L1409). Proposal text only; the payload never contained this sentence | this file, §0 note |
| 5 | m2 (MINOR): s185_lemma.py L95–97 tests only \(o=1/2,1\) for "every \(o\)" | **applied**: new file `s185_lemma_r2.py` extends coverage to symbolic \(o\) plus six concrete values (\(3,-\tfrac27,\tfrac12,0,\tfrac32,\tfrac{17}{3}\)), exactly 0 — matching the gatekeeper's independent check — and additionally records the M1-basis member \(g=(x_0^2+x_1^2)/r^2\) (admissible at every order) plus the sharpness tooth (minus-sign variant admissible only at \(o=\tfrac12\)). r1 script untouched. New totals: `s185_sym.py` 37 PASS, `s185_lemma.py` 38 PASS (unchanged), `s185_lemma_r2.py` **48 PASS, 0 FAIL** | verification scripts |

Byte-level payload diff (verified by line-by-line comparison of the two CRLF payloads): exactly
two lines differ — line 5 (+102 B: "for \(f\) a real polynomial of degree at most \(2\) in the
\(x_k\), " = 68 B, "at every reversal-symmetric order " = 34 B) and line 19 (+6 B). All other
18 payload lines are byte-identical to r1. P2's bytes are unchanged from r1 (the review says
nothing against it). The r1 CRLF payload re-derived from `payload_src_r1.tex` has sha1
`9d40bcfb96ef8dd2facb89dbe62d42488393c50a` — the exact r1 INS pin — confirming the r1 source
was not touched and the transformation is exact.

## Target and status

Unchanged from r1. Problem **A** (the infrared dictionary), `sec:status-A`, appH L13; ledger
label appH L16: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label."
Completion: PROGRAMME CONDITIONAL. Original target (ch17 L377–392): `ass:dictionary` derived
or the other chains re-derived without it. Exact target of this package: the named missing data
item of the modular comparison (appH L1314–1317) plus the "class of \(H_{\mathrm{quad}}\)" input
(appH L1449) — frontier edge `A.map.rank4-k0-specify-hquad` (rank 2, chain-4 head), dispatch
obligations (i)–(iv) at `post108_decision` L64, all addressed in r1 and unchanged here.
Classification: **PROGRAMME-CONDITIONAL** input supply; the Problem A Missing step
(appH L1453–1460, now POST L1474–1481) is untouched. Critical-path set re-derived live this
session from ch17 L696–735: **A, B, C, D1, E, F, G-derived, N**; H, I, J optional (L688) —
matches the r1 snapshot; no discrepancy. PRE pin re-verified before splicing (see pin table):
the tree is the uncommitted item-183 r2 working tree, exactly as review-r1 recorded.

## Source reading

**Digest + targeted reads — no full scan** (r2 changes no definition, assumption, scope
statement or status passage; the 3(c) line was not crossed in r1 — the gatekeeper's r1 ruling
stands — and r2 touches none of those text classes; cadence 3(a) not due). `make_digest.py
--check` printed `DIGEST CURRENT` (vacuous on the dirty tree per the standing memory note);
anchor-critical freshness evidence is the direct re-hash: `chapters/appH-microscopic-proofs.tex`
sha1 `38279a92bdf076cc44f5c150f7f734c312cd4bf6`, 1,133,859 B, 5,792 lines, 0 bare LF — exact
match to the r1 PRE pin and to review-r1's record. No unreadable files; no full scan claimed.

Read in full this session: `review-r1.md` (the whole file, including the corrected snippet),
`proposal-r1.md`, `make185_r1.py`, `payload_src_r1.tex`, `s185_sym.py`, `s185_lemma.py`,
`generator-r1.log`, `cert-r1.log`, `report-r1.txt`, `MILESTONE.md`, `scripts/payload_kit.py`.
Targeted reads: appH L1305–1322 (Euler-elements comparison target, missing-data paragraph,
P2 anchor context) and L1440–1464 (item-183 characterization L1442–1443, printed-order value
L1444, exclusion L1445–1446, input list L1449, scope L1450–1451, Missing step L1453–1460);
ch17 L686–740 (critical-path set, H/I/J optional); direct byte checks on the PRE file
(line/CRLF counts) and on both payload sources.

## Research and reasoning

The r1 derivations stand unchanged and are not re-derived here (review-r1 verified them all
independently, checks 1–9). What round 2 adds:

### 0. The corrected headline is the integrated characterization, scoped

The corrected line 5 states, in one sentence, exactly what appH L1442–1443 states across two
sentences: for \(H=Q(f)\) with \(f\) a real polynomial of degree at most 2 in the \(x_k\), the
identity \(-\mathrm iK_0[H]=k\) at every reversal-symmetric order holds exactly if
\(H=2k+c\,\mathbb 1\). The r1 defect was that the payload dropped the polynomial scoping that
the integrated text carries and that the payload's own line 11 (first admissibility clause)
restates. The fix records existing content; it adds no assumption and removes no claim. The
counterexamples that falsified the unscoped version (\(g=x_0/r\); \(g=(x_0^2+x_1^2)/r^2\), both
admissible at every reversal-symmetric order — now covered in `s185_lemma_r2.py`, symbolic and
six values) are outside the polynomial subclass, so they do not touch the scoped statement.

**L1444 note (Observation fix + r1 flag resolution).** The printed-order-alone value is
appH L1444: \(-\mathrm iK_0[2k]=k\mp2\mathrm i\), "which is not symmetric" — the \(\mp2\mathrm i\)
is an imaginary constant, so the printed-order operator is not formally symmetric (cf. L1409).
Round 1 §2 misquoted this as "not reversal-symmetric"; corrected here. The r1 hand-reconstruction
flag (\(k\pm2\mathrm i\) vs \(k\mp2\mathrm i\)) is resolved by review-r1 check 8 **in favour of
the printed text**: from L1423's \(K_0=\tfrac{\mathrm i}{2}H-\ell\mathsf c_0\) with
\(H=2k\), \(\mathsf c_0=\mp2/\ell\), one gets \(-\mathrm iK_0=\tfrac12H+\mathrm i\ell\mathsf c_0
=k\mp2\mathrm i\); the r1 reconstruction dropped the sign of the \(-\ell\mathsf c_0\) term when
passing to \(-\mathrm iK_0\). No PRIOR-CLAIM-ERROR; no claim of this package uses L1444.

### 1. The m1 clause matches the input list it points to

appH L1449 lists five inputs verbatim: "The order weight \(\mathsf o\), the normalization
\(-\mathrm iK_0\), the one-particle reading of the trace, the commutator matrix of the
derivations as the bivector on the fluctuations, and the class of \(H_{\mathrm{quad}}\) are
inputs." The corrected line 19 names, of the four remaining inputs, the two readings (third
and fourth items) and the normalization (second); \(\mathsf o\) (first item) is not needed for
the canonical member (order-weight independence, r1 §2) and remains an input for non-canonical
symbols — the payload's scope sentence (line 20, unchanged) says so. The phrase "the preceding
paragraph" occurs twice in the corrected sentence; this is the gatekeeper's exact wording from
review-r1 m1 and is kept verbatim rather than paraphrased.

### 2. m2: script coverage extended to the verified truth

`s185_lemma_r2.py` (new file; `s185_lemma.py` untouched) replaces the r1 two-value check
("admissible: symeq(x0/r, o) == 0 for every o", tested at \(o=\tfrac12,1\)) with: symbolic
\(o\) (exactly 0); six concrete values \(o\in\{3,-\tfrac27,\tfrac12,0,\tfrac32,\tfrac{17}{3}\}\)
(each exactly 0) — the gatekeeper's independent check mirrored inside the package; plus the
M1-basis member \(g=(x_0^2+x_1^2)/r^2\) at symbolic and concrete values (exactly 0 — the
\(S\)-term vanishes because \(u_{20}=u_{02}=1/r^2\), and \((2+\mathrm{Euler}_{23})(1/r^2)=0\));
plus sharpness teeth: the minus-sign variant \((x_0^2-x_1^2)/r^2\) is admissible at \(o=\tfrac12\)
and fails at \(o=1\) with value \(-\ell^2/r^2\) (the \(S\)-term bookkeeping is sharp, per
review-r1 check 9). Everything else in the script is byte-identical in logic to r1. Totals:
37 (sym), 38 (lemma r1, re-run), **48** (lemma r2).

### 3. Generator hardening (r2)

`make185_r2.py` keeps every r1 guard (PRE pin via `pk.read`; kit `check_payload` with 23
positive controls; `splice_before`/`replace_once` with their internal uniqueness and byte-chain
asserts; escape-survival) and adds: PRE line-count/CRLF pins; r2 content pins (corrected
sentences present exactly once, r1 phrasings absent) with positive controls that fire on the r1
payload and on a reintroduced mutation; escape-survival control (fires on a corrupted payload);
anchor- and P2-uniqueness positive controls (doubled-needle); a byte-chain mutation control;
hard INS/POST1/POST pin assertions (computed once by an in-memory dry run that wrote no files,
then pinned in the shipped generator); and unit-splice consistency pins (P1 paragraph title and
P2 forward reference each occur exactly once in POST). Process note: an escape bug in the
generator's own ANCHOR constant (literal `\\r\\n` instead of CRLF) was caught by the generator's
own uniqueness assertion before any file was written and fixed via `fix_anchor_r2.py` (kept for
the record); the fixed generator is the artifact whose log is saved.

## Claim classification

Unchanged from round 1 (the mathematics did not change; the payload's scoped headline now
matches claim 1's scoping, and claim 9's input list is now named verbatim in the payload via m1).

| # | Claim | Class |
|---|-------|-------|
| 1 | \(\varepsilon f_k=f_k\); factor \(2\) forced; degree separation gives \(f=2f_k+c\) (polynomial subclass, every reversal-symmetric order) | **Established** (r1 §1, scripts §1–4; reproduces the "only if" of L1443 with mechanism explicit) |
| 2 | Canonical member order-weight independent: \(-\mathrm iK_0[\mathsf h]=k\) for every reversal-symmetric \(\mathsf o\), all \(\gamma\), signs, \(c\) | **Established** (r1 §2; scripts §2, §8) |
| 3 | Unified all-orders lemma on \(\mathcal Q\) (grading conditions + degree-0 shift), with specializations (a), (b) | **Established** (r1 §3; scripts lemma A1–A3, extended coverage in `s185_lemma_r2.py`) |
| 4 | \(K_0[\mathsf h]=\mathrm i k\), \(Q(f_k)=k\), \(Q(x_k)=X_k\) | **Established** (linearity of Weyl quantization; L154–157) |
| 5 | \(\mathsf L_w\)/\(S_2\) disjointness; degree-2 obstruction at both signs; negative requires the hypothesis \(H_{\mathrm{quad}}=S_2\) | **Established** (r1 §4; scripts §5; L1445–1446 integrated) |
| 6 | \(\mathcal H_-\) invariance of span\(\{X_0,X_2,X_3\}\); failure under \(X_1\); \(k\) preserves \(\mathcal H_-\) | **Established** (L1146, L1257; scripts lemma C) |
| 7 | M\(_0\) chain \(2\pi(-\mathrm iK_0)=-\ln\Delta_{\mathcal M_0}\), upper sign, \(k=Q(\zeta\cdot p)\) | **Established** at one-particle symbol level, under the labelled inputs (scripts lemma B) |
| 8 | \(2\pi(-\mathrm iK_0)=-\ln\Delta_{\mathcal M}\) for regular \(\mathcal M\) in the Euler sector | **Conditional** (regularity; item-179 classification via Morinelli–Neeb Thm 3.1/3.7 as integrated at L1281/L1299; the readings and normalization inputs) |
| 9 | Full specification \(H_{\mathrm{quad}}=\mathrm d\Gamma_{\mathrm F}(2k+c\,\mathbb 1)\) within the polynomial subclass; function class (a)/(b)/(c) as the general description | **Conditional** (one-particle reading; commutator-matrix-bivector; normalization \(-\mathrm iK_0\); item-182 isometry data unselected; \(\mathsf o\) only for non-canonical symbols) |
| 10 | \(\mathsf o\) fixed by the degree-0 shift for general symbols; a principle selecting \(\mathsf o\) | **Established** (as to the shift relation) / **Unresolved** (the principle; edge rank 3) |
| 11 | Discharge of the "class of \(H_{\mathrm{quad}}\)" input (L1449), conditional, resting on descriptions (a)/(b)/(c) | **Conditional** (one of five inputs; the other four remain inputs) |
| 12 | Vacuum, continuum limit, error control, \(H_D\)/\(U_{\mathrm{ent}}\) identification, `ass:dictionary` | **Unresolved** (untouched) |
| 13 | Scout literature items (Routes 1, 5, Kupriyanov–Vitale) | **Input / not independently verified** (leads only; none used for a claim; Route 5 inapplicable per its own constraint) |

## Proposed changes

Two changes in `chapters/appH-microscopic-proofs.tex`, applied **as a unit** (P2's forward
reference requires P1's paragraph title; the generator now pins this consistency). No other file
changes; no bib changes; no label changes; no \cite additions. P2's bytes are unchanged from
r1; P1's payload changes only at lines 5 and 19.

### P1 — new conditional paragraph (payload, r2)

Insertion point and anchor: unchanged from r1 — immediately before the `\paragraph{Missing step.}`
paragraph, after the item-183 scope sentence "...and close nothing in Problem~A." (PRE L1451).
Two-line anchor (single-line form has 9 hits, must NOT be used):

```latex
\paragraph{Missing step.}
An error-controlled identification of the algebraic inclusion generated
```

Verified unique at the PRE pin (generator asserts; kit re-asserts; preceding CRLF blank line).
**Kept:** the item-183 paragraph including its three scope sentences (L1448–1451) verbatim; the
Missing step paragraph verbatim; the ledger label (L16) verbatim; everything else in the file
(generator-verified: POST minus (payload, P2) is byte-identical to PRE).

**Payload (fenced `latex` block; exact bytes are `payload_src_r2.tex`, normalized to CRLF by the
kit; 4,979 B, 21 CRLF; differs from the r1 payload only at lines 5 and 19):**

```latex
\paragraph{Specification of \(H_{\mathrm{quad}}\) at the rank-\(4\) point.}
Keep the background with its signs \(w_k\), the Weyl map \(Q\), the class \(\mathcal Q\), the ordering datum \(S\), the field \(\varepsilon\), the subspace \(\mathcal H_-\), the charge \(k\), the unitary \(\mathcal Y\), the space \(\mathfrak h_{\mathrm{fl}}\), the vector \(\mathsf e\) and the isometries \(\psi\mapsto\mathcal Y(\psi\otimes\mathsf e_\upsilon)\) of the preceding paragraphs.
The matrices supply the data of the specification through the stationary point of Equation~\eqref{eq:Smatrix}: the coordinates \(X_k\), hence \(k\), and the bivector \(\hat\Theta\), hence \(K_0\); they do not supply the selection within the admissible class, which the modular comparison of the paragraph on Euler elements fixes.
That comparison requires \(2\pi(-\mathrm iK_0)=-\ln\Delta_{\mathcal M}\) for a regular von Neumann algebra \(\mathcal M\) with \(\Psi_{\mathrm F}\) cyclic and separating, and there reduces, when \(-\mathrm iK_0\) is \(\mathrm d\Gamma_{\mathrm F}\) of an operator in the span of \(X_0,X_2,X_3\), to the one-particle identity \(-\mathrm iK_0=\mathrm d\Gamma_{\mathrm F}(k)\).
By the preceding paragraph, with the one-particle reading of the trace, for \(f\) a real polynomial of degree at most \(2\) in the \(x_k\), \(H_{\mathrm{quad}}=\mathrm d\Gamma_{\mathrm F}(\mathsf h)\) satisfies this identity at every reversal-symmetric order exactly when the one-particle operator \(\mathsf h\) on the image of the isometry is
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
These are exact symbolic computations on the class \(\mathcal Q\) and its polynomial subclass, an application of the Euler-element classification to the comparison requirement, and a conditional specification of the class of \(H_{\mathrm{quad}}\), which the preceding paragraph lists as an input, under the two readings of the preceding paragraph and the normalization \(-\mathrm iK_0\).
They do not derive the vacuum, select the order weight \(\mathsf o\) for symbols outside the canonical class, treat symbols of higher degree in \((x_0,x_1)\), interactions, a regulated trace or error control, do not identify \(-\mathrm iK_0\) or \(\mathrm d\Gamma_{\mathrm F}(k)\) with \(H_D\) of Definition~\ref{def:rhoD} or with \(U_{\mathrm{ent}}\) of Definition~\ref{def:Uent}, do not derive the dictionary assumption, and close nothing in Problem~A.
```

Scoped status sentence: the final sentence (unchanged from r1, one per contiguous block). Labels
used: `eq:Smatrix` (ch03 L143), `def:rhoD` (ch06 L133), `def:Uent` (ch06 L293) — all verified
to exist (r1, `label_index.py`); no new labels; cert confirms 0 undefined and 0 multiply defined.

### P2 — one-sentence staleness correction (appH L1315; bytes unchanged from r1)

Old (188 B, 1 hit at the PRE pin):

```latex
\(H_{\mathrm{quad}}\) is not specified for this background, and the formula for \(K_0\) is written for constant \(\Theta\), whereas here the bivector \(\ell c_{kl}{}^mX_m\) is an operator.
```

New (345 B):

```latex
The formula for \(K_0\) at the operator bivector \(\ell c_{kl}{}^mX_m\) is derived in the paragraph on the charge \(K_0\) at the operator bivector of the rank-\(4\) point, and a conditional specification of \(H_{\mathrm{quad}}\) for this background is given in the paragraph on the specification of \(H_{\mathrm{quad}}\) at the rank-\(4\) point.
```

Kept: L1314 ("The comparison itself needs data the matrices do not yet supply." — still true),
L1316, L1317 (the three-item data list remains valid: (a) now conditionally specified, (b) is
item-182's isometry data, (c) follows from (a)+(b) under the one-particle reading).

### Stale passages elsewhere (kept, with reason)

Unchanged from r1: appH L1449–1451 (item-183 inputs/scope) kept verbatim — the statements are
about what the item-183 paragraph itself does, and P1 supplies a conditional input discharge;
appH L1453–1460 (Missing step) kept verbatim — the identification remains open; appH L16
(ledger label) and ch17 untouched.

### Pin table (r2; unit splice)

| quantity | value |
|---|---|
| PRE | sha1 `38279a92bdf076cc44f5c150f7f734c312cd4bf6`, 1,133,859 B, 5,792 lines (re-verified before splicing) |
| P1 payload (INS) | sha1 `63c4de24738ea5d45674fbd5a6ed05087b4ab0bb`, 4,979 B, CRLF=21 |
| POST after P1 | sha1 `6971bcfb640cdc4da3480ab721089d2103585f0e`, 1,138,838 B |
| P2 | old 188 B -> new 345 B (`replace_once`, uniqueness asserted; bytes unchanged from r1) |
| POST (final) | sha1 `1dbd2a67bee8e43e82f7d1898491659d78e2a50b`, 1,138,995 B |
| chain | 1,133,859 + 4,979 − 188 + 345 = 1,138,995 (asserted in the generator) |
| r1 -> r2 delta | INS +108 B (line 5 +102, line 19 +6); POST +108 B |
| anchor line | PRE 1453 -> POST 1474; payload POST lines 1453–1473 (corrected line 5 = POST 1457; corrected line 19 = POST 1471) |
| encoding | spliced file CRLF throughout (0 bare LF/CR verified), ASCII-only payload, UTF-8 no BOM |
| structural check | POST minus (payload, P2) == PRE byte-identical; ledger label L16 and Missing-step paragraph byte-identical to PRE |
| right margin | compile certificate r2: Overfull \hbox total **0**, >2pt **0** (baseline 0; no margin impact from the two inline additions); 519 pages, unchanged from r1 |

Pin caveat for the integrator (unchanged from r1): the PRE pin is the current working tree
(uncommitted item-183 r2 integration). If the tree moves before integration, re-run
`make185_r2.py` — its PRE pin assertion fails loudly and the anchors must be re-verified.

## Verification scripts

All under `proposals/185-a-rank4-hquad-specification/` (r2 script also copied to
`scratch/gk185/s185_lemma_r2.py`; logs saved beside the scripts). Symbolic output is a check,
not a proof; the reasoning is in "Research and reasoning" and proposal-r1.

| script | checks | result (r2 re-run) |
|---|---|---|
| `s185_sym.py` (unchanged) | as r1: canonical member for several \(\mathsf o\) + symbolic; degree separation; coefficient forcing; \(\mathsf L_w\) exclusion both signs; homogeneity identities; off-default scan | `==== 37 PASS, 0 FAIL ====` (`s185_sym-r2.log`) |
| `s185_lemma.py` (unchanged) | as r1: unified lemma, teeth, specializations, M\(_0\) chain, \(\mathcal H_-\) invariance | `==== 38 PASS, 0 FAIL ====` (`s185_lemma-r2.log`) |
| `s185_lemma_r2.py` (new; m2 extension) | r1 checks with the \(x_0/r\)-admissibility check replaced by symbolic + six values, plus M1-basis member \((x_0^2+x_1^2)/r^2\) and minus-sign sharpness teeth | `==== 48 PASS, 0 FAIL ====` (`s185_lemma_r2.log`) |
| `make185_r2.py` | generator: PRE pin (+lines/CRLF), content pins with controls, kit guards + 23 controls, escape-survival + control, uniqueness + controls, byte chain + control, INS/POST1/POST hard pins, unit-splice consistency | guards CLEAN; 23/23 CTRL FIRED; all controls FIRED; all pins OK (`generator-r2.log`) |

### Reproduction pack

Run from the repo root `C:\Users\redgi\Projects\namcg-lab@gpu`:

1. `python -I proposals/185-a-rank4-hquad-specification/s185_sym.py`
   Expected last line: `==== 37 PASS, 0 FAIL ====`
2. `python -I proposals/185-a-rank4-hquad-specification/s185_lemma.py`
   Expected last line: `==== 38 PASS, 0 FAIL ====`
3. `python -I proposals/185-a-rank4-hquad-specification/s185_lemma_r2.py`
   Expected last line: `==== 48 PASS, 0 FAIL ====`; the eleven `admissible (m2)`/`teeth (M1 basis)`
   lines all PASS (symbolic + six values for \(x_0/r\) and \((x_0^2+x_1^2)/r^2\); minus-sign
   variant passes at \(o=\tfrac12\), fails at \(o=1\)).
4. `python proposals/185-a-rank4-hquad-specification/make185_r2.py`
   Expected invariant outputs: `PRE ... 5792 lines (pin OK)`;
   `content pins: ... positive controls FIRE on the r1 payload and on a reintroduced mutation`;
   `payload guards: CLEAN`; 23 lines `CTRL-<name> FIRED`; no `CTRL-... DEAD`;
   `escape-survival: identical backslash-command multiset; control FIRED on corrupted payload`;
   `INS   sha1 63c4de24738ea5d45674fbd5a6ed05087b4ab0bb  4979 B  CRLF=21`;
   `POST1 sha1 6971bcfb640cdc4da3480ab721089d2103585f0e  1138838 B`;
   `POST  sha1 1dbd2a67bee8e43e82f7d1898491659d78e2a50b  1138995 B`;
   `byte chain: PRE 1133859 B + payload 4979 B - old 188 B + new 345 B = POST 1138995 B`;
   `unit splice: P1 title and P2 forward reference each occur once in POST`;
   anchor PRE 1453 -> POST 1474. (Re-running overwrites only r2 files inside the proposal folder.)
5. `python scripts/payload_kit.py selftest`
   Expected: `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`
6. Compile certificate (scratch dir outside the repo, e.g.
   `C:/Users/redgi/AppData/Local/Temp/gk185r2cert`):
   `python scripts/payload_kit.py cert C:/Users/redgi/AppData/Local/Temp/gk185r2cert chapters/appH-microscopic-proofs.tex=proposals/185-a-rank4-hquad-specification/appH-spliced-r2.tex --probe "forced rather than chosen" --probe "specializes to the two conditions" --probe "at every reversal-symmetric order exactly when" --probe "under the two readings of the preceding paragraph"`
   Expected: `CERT PASS`; rc=[0, 0, 0, 0]; undefined citations 0, undefined references 0,
   multiply defined 0; `Overfull hbox: total 0, > 2.0pt 0`; `Output written: 519 pages`;
   all four probes 1; throwaway-repo `git diff --check` rc=0; trailing-space control FIRED;
   scratch trees removed. (Executed this session: `cert-r2.log`.)

Kit lines (verbatim from `generator-r2.log` and `cert-r2.log`):

```
payload guards: CLEAN
CTRL-FIRED bom ... CTRL-FIRED orphan-name      (23 controls, all FIRED; full list in generator-r2.log)
escape-survival: identical backslash-command multiset; control FIRED on corrupted payload
PRE   sha1 38279a92bdf076cc44f5c150f7f734c312cd4bf6  1133859 B  5792 lines  (pin OK)
INS   sha1 63c4de24738ea5d45674fbd5a6ed05087b4ab0bb  4979 B  CRLF=21
POST1 sha1 6971bcfb640cdc4da3480ab721089d2103585f0e  1138838 B
POST  sha1 1dbd2a67bee8e43e82f7d1898491659d78e2a50b  1138995 B
CERT PASS   (rc=[0,0,0,0]; 0 undefined; 0 multiply defined; Overfull >2pt: 0; probes 1/1/1/1;
             git diff --check rc=0; control FIRED; 519 pages)
```

Parameter coverage and teeth: unchanged from r1 (symbolic \(\mathsf o\); \(\mathsf o=-1/5\);
\(\ell=3/7\); \(\gamma_2=5\); \(\gamma_3=-1/4\); both signs; \(c=2/3\); \(w=(1,1,-3/2,-3/2)\);
concrete lemma member at \(\mathsf o=1\); degree-separation teeth; lower-sign M\(_0\) teeth;
wrong-homogeneity teeth; missing-shift teeth) **plus** the r2 additions: symbolic + six-value
admissibility of \(x_0/r\) and \((x_0^2+x_1^2)/r^2\); the minus-sign sharpness tooth
(value \(-\ell^2/r^2\) at \(o=1\)); generator-side content pins with controls that fire on the
r1 payload and on a reintroduced mutation.

## Decisions Taken

1. **M1 applied verbatim** (gatekeeper's corrected snippet, review-r1 "Corrected snippet").
   Rejected: paraphrasing (the verbatim snippet is what the gatekeeper re-verifies); dropping
   the biconditional (it is true within the scoped class and answers the target).
2. **Result restructured as canonical-member-plus-class** with explicit scoping "within the
   polynomial subclass of symbols, at every reversal-symmetric order" (both options the review
   allowed; the restructuring additionally records that, modulo \(K_0\)-invisible \(c\), the
   canonical member is the unique polynomial admissible operator at every order). Rejected:
   minimal inline scoping alone (keeps the canonical-member-plus-class distinction invisible in
   the headline). The discharge claim is explicitly not weakened: it rests on descriptions
   (a)/(b)/(c), which are correctly scoped.
3. **m1 applied** ("under the two readings of the preceding paragraph and the normalization
   \(-\mathrm iK_0\)"), since the payload is touched anyway; the gatekeeper's complete wording
   kept verbatim, including the repeated "preceding paragraph" (rejected: rewording to avoid
   the repetition — a deviation from reviewed wording is not worth a new review cycle).
4. **L1444 misquote fixed** in the re-rendered proposal text ("not symmetric", about the
   operator); the r1 sign flag is recorded as resolved in favour of the printed text per
   review-r1 check 8; no PRIOR-CLAIM-ERROR; no claim depends on it.
5. **m2 applied via a new file** `s185_lemma_r2.py` (symbolic + six-value coverage; M1-basis
   member; sharpness teeth), r1 scripts untouched (supersession discipline). Rejected: editing
   `s185_lemma.py` in place (r1 artifact must stay byte-untouched); leaving m2 informational
   only (the extension is cheap and mirrors the gatekeeper's independent check).
6. **Generator hard pins**: INS/POST1/POST computed once by an in-memory dry run (no files
   written) and pinned in the shipped generator, so any drift in payload bytes or tree fails
   loudly. The ANCHOR escape bug in the first draft of the generator was caught by its own
   uniqueness assertion before any write and fixed (`fix_anchor_r2.py`, kept for the record).
7. **P2 unchanged** (the review raised nothing against it; unit-splice consistency is now
   pinned in the generator). Rejected: touching P2 without a finding.

## Milestone assessment

**Routine — no MILESTONE.md trigger fires.** The round-2 changes are wording-only (two payload
sentences, recording existing integrated content) plus a script-coverage extension; no new
mathematics, no label/scope/core change, no new no-go, no correction of a merged claim (the
L1444 detail resolved in favour of the printed text). The r1 milestone judgment stands:
significant sub-progress (conditional input discharge + new sub-lemma), not trigger 1; the
gatekeeper decides.

## Status-label recommendation

None. Problem A remains OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME
CONDITIONAL; consistent with the payload's scoped status sentence ("close nothing in
Problem~A"). Critical-path set re-derived live this session (ch17 L696–735): A, B, C, D1, E,
F, G-derived, N; H, I, J optional. No other problem's entry is touched; no label, priority or
completion classification changes anywhere in the package.

## Author decision needed

None. No label, scope, core-structure or assumption change is proposed; the corrections record
content the manuscript already carries.

## Remaining open step

Unchanged from r1. For Problem A's original target (ch17 L377–392): the error-controlled
identification of the algebraic inclusion generated by \(K_0\) (or of \([\hat X,\Phi]\)) with
\(H_D\) of a causal diamond, or with \(U_{\mathrm{ent}}[I(A:B)]\), for the general (non-quadratic)
matrix model before the composite metric is defined (appH L1453–1460) — untouched. After this
package, the concrete remaining steps on the comparison route, in dependency order:

1. Select the isometry data: the measurable field \(\upsilon\mapsto\mathsf e_\upsilon\) of unit
   vectors of \(\mathfrak K_>\), the reality condition on \(\mathsf e\) carrying \(\mathcal L\)
   into \(\mathcal L_{\mathrm{fl}}\), and the choice of \(\mathfrak K_>\) itself (item-182 inputs).
2. Derive the two readings (one-particle reading of the trace; commutator matrix of the
   derivations as the bivector on the fluctuations) from the fluctuation Fock structure —
   frontier edge `A.map.rank4-k0-two-readings-from-fock` (rank 4).
3. The order-weight principle for non-canonical symbols — edge
   `A.map.rank4-k0-order-weight-principle` (rank 3); the canonical member does not need it, and
   the unified lemma records exactly what \(\mathsf o\) does for general symbols.
4. Regulated trace, interactions, symbols of higher degree in \((x_0,x_1)\) — edges rank 5–6
   (downstream; avenue 5 not triggered: the canonical member is quadratic).
5. Vacuum selection and error control; the continuum limit; then the identification with
   \(H_D\)/\(U_{\mathrm{ent}}\) (the Missing step) and `ass:dictionary`.

## Special instructions for the gatekeeper (round 2)

1. **Scope of this round**: only the two payload sentences changed (line 5 = POST L1457, line
   19 = POST L1471); P2 unchanged; everything else in the payload and the whole r1 mathematical
   content is byte-identical (generator content pins + line-diff evidence above). Re-derive the
   changed claims: (i) the scoped biconditional is true (polynomial subclass, every
   reversal-symmetric order — the r1 degree separation, now correctly scoped; appH L1442–1443
   is the integrated form); (ii) the m1 clause matches the L1449 input list (five inputs; the
   two readings are the third and fourth items).
2. **Re-verify each earlier finding** per protocol 5: M1 (fixed verbatim — compare payload line
   5 against review-r1 "Corrected snippet" byte for byte); m1 (applied, complete wording);
   m2 (extended — `s185_lemma_r2.py` 48 PASS; the r1 two-value limitation no longer stands);
   Observation (fixed in this file; L1444 says "not symmetric").
3. **PRE pin**: `38279a92bdf076cc44f5c150f7f734c312cd4bf6`, 1,133,859 B, 5,792 lines — if the
   tree moved, stop and report; do not re-anchor silently.
4. **P1+P2 are a unit**; the generator pins title/forward-reference consistency; re-verify both
   anchors after any tree movement (pin assertions fail loudly).
5. **What must NOT be asserted** (check the payload does not): closure of Problem A; derivation
   of the vacuum; selection of \(\mathsf o\); identification with \(H_D\)/\(U_{\mathrm{ent}}\);
   anything about the continuum limit or `ass:dictionary`; that the matrix dynamics selects a
   particular \(H_{\mathrm{quad}}\) (payload line 3 says the matrices supply data, not the
   selection); any geometric modular flow (Route 5 constraint); **and** that the headline
   classifies all admissible symbols — descriptions (b)/(c) remain the full class, and the
   scoped biconditional must not be re-read as excluding \(g=x_0/r\)-type admissible symbols
   (they are outside the polynomial subclass, not counterexamples to it).
6. **Certificate**: `cert-r2.log` saved; re-run the cert command from the reproduction pack for
   a fresh certificate; `appH-spliced-r2.tex` is the exact POST bytes (sha1 `1dbd2a67...`);
   0 Overfull \hbox at all, versus the recorded baseline 0 — no margin regression; the two
   inline additions are well under the 90-byte inline guard (verified by the kit's long-inline
   guard passing on the r2 payload).
7. **Standing facts**: Problem A stays OPEN; no status/priority/completion label changes
   anywhere in the package; spacetime remains emergent (no fundamental metric introduced
   anywhere in the payload or this proposal).