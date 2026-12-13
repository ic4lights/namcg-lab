# Proposal 205-a-trace-class-correction, round 1

## Result

The finding of full-scan pass B1 ((d)1) is **real**. In the item-201 paragraph of
`chapters/appH-microscopic-proofs.tex` (L1780) the odd powers \(\mathsf L_{\mathrm P}^{2k+1}\), \(k\ge1\), are called
"trace class". They act on \(\mathfrak K=L^2(\mathbb C,\mathrm d^2\mathsf q)\) as multiplication operators, and a nonzero
multiplication operator on \(L^2\) of a non-atomic measure is never compact, so it is never trace class. What the
stated reasoning proves, and what L1782 uses ("for every odd integrable \(f\)"), is that the **functions** are
integrable, \(\mathsf L_{\mathrm P}^{2k+1}\in L^1(\mathbb C,\mathrm d^2\mathsf q)\). The error goes back to item-201 r1, which used
the false equivalence "\(w\in L^1\Leftrightarrow M_w\) trace class" (proposal-r1 L43; also "\(E(B)\) trace class iff
\(\nu(B)<\infty\)", L56). Its verifier (section F) tested integrability only.

The same clause has a second, smaller error: "\(|\mathsf L_{\mathrm P}|\sim2\operatorname{Re}(1/\mathsf q)\)" has the wrong sign
structure, because the right side takes both signs. The correct asymptotic is \(\mathsf L_{\mathrm P}=2\operatorname{Re}(1/\mathsf q)+O(|\mathsf q|^{-2})\).

The correction is three in-line replacements (L1780, L1783, L1785; +330 B). After it, every claim in the paragraph is
true. The paragraph's conclusions (no selection; the mass symmetry; the Apollonius threshold remark; the bounded
negative of L1784) are **unaffected**, because they use only integrability and oddness. No status, priority,
completion, definition, assumption or scope passage is touched.

## Target and status

- Problem A (appH ledger L15-20, unchanged by this package): **Status: OPEN. Priority: CRITICAL PATH** for the
  matrix-derived (full-GR) scope. Ch17 lists A among A, B, C, D1, E, F, G-derived, N. This was re-read via the digest
  pointers and the status passage; no discrepancy was found.
- The passage corrected is the item-201 conditional paragraph "The matrix-determined multiplicity operators are
  invariant under the family conjugation ..." (appH L1776-1786). It is a bounded negative within the recorded rank-4
  corpus and closes nothing in Problem A.
- Classification of this package: **correction of a prior integrated claim** (PRIOR-CLAIM-ERROR). It derives nothing
  new for A. Problem A stays OPEN, PROGRAMME-CONDITIONAL at this step.

## Source reading

Digest + targeted reads. Read in full: appH L1619-1629 (definition of a regulated trace: \(\Lambda\mathsf a\) trace
class for every Hermitian Hilbert-Schmidt \(\mathsf a\)), L1760-1786 (items 192/201), and the item-201 folder
(proposal-r1.md, review-r1.md, verify201_r1.py §F). I also grepped every "trace class" occurrence in appH (L176, 260,
274, 320, 1113, 1142, 1615-1629, 1780-1785); only L1780/1783/1785 apply the term to multiplication operators on
\(\mathfrak K\). Reports were read but not edited: `reports/ledger.md` `## 201`, `reports/graph/frontier.yaml`. This
was not a full scan, and no full scan is required (see 3(c) below).

## Research and reasoning

**Could "trace class" have a non-standard meaning here?** Checked; it does not.
- appH defines no symbol-class or kernel-class meaning of the term.
- The term is used in the standard operator sense throughout, including in the paragraph the item-201 text calls on
  ("\(\Lambda\mathsf a\) is trace class", L1621).
- Item-201 r1 used it in the operator sense too ("\(M_w\) trace class", "\(E(B)\) trace class"). It identified the trace
  with \(\int w\,\mathrm d^2\mathsf q\), which is the canonical normal *weight* on the multiplication algebra, not the
  operator trace.
- The operators live on \(\mathfrak K=L^2(\mathbb C,\mathrm d^2\mathsf q)\) (L1777) with Lebesgue measure. That measure is
  non-atomic, and no other Hilbert space is in play.

**Lemma (standard).** Let \(\mu\) be non-atomic and \(w\in L^\infty\) with \(w\neq0\) on a set of positive measure. Then
\(M_w\) on \(L^2(\mu)\) is not compact.
*Proof.* Pick \(\varepsilon>0\) with \(\mu(E)>0\) for \(E=\{|w|>\varepsilon\}\). Non-atomicity gives disjoint
\(E_n\subset E\) with \(0<\mu(E_n)<\infty\). Set \(e_n=1_{E_n}/\mu(E_n)^{1/2}\). These are orthonormal, hence weakly null,
while \(\|M_we_n\|\ge\varepsilon\). A compact operator maps weakly null sequences to norm-null ones, so \(M_w\) is not
compact. For unbounded \(w\), such as \(\mathsf L_{\mathrm P}^{3}\), apply the same argument to the bounded truncation, or
note that an unbounded operator is not even bounded. \(\square\)

Trace class implies compact, so no nonzero multiplication on \(\mathfrak K\) is trace class, nor is it Hilbert-Schmidt.
Teeth: on the atomic space \(\ell^2\), \(\operatorname{diag}(a)\) with \(a\in\ell^1\) *is* trace class. The obstruction
therefore comes from the measure, not from the decay of \(w\).

**What is true (the corrected content).**
1. *Asymptotics.* \(\mathsf L_{\mathrm P}=\ln|1+1/\mathsf q|^2=2\operatorname{Re}(1/\mathsf q)+O(|\mathsf q|^{-2})\) (sympy
   series), so \(|\mathsf L_{\mathrm P}|=O(|\mathsf q|^{-1})\).
2. *Integrability.* \(\int_{R<|\mathsf q|<2R}|\mathsf L_{\mathrm P}|^p\) scales as \(R^{2-p}\). Measured annulus ratios are
   2.000 for \(p=1\) (divergent), 0.4999 for \(p=3\) and 0.1249 for \(p=5\) (convergent).
   - Near \(\mathsf q=0\), \(|\mathsf L_{\mathrm P}|\approx2|\ln|\mathsf q||\), and \(\int r|\ln r|^p\,\mathrm dr<\infty\). The
     disk integrals over \(\rho<|\mathsf q|<1/4\) converge as \(\rho\to0\): 13.278457 for \(p=3\), 357.958 for \(p=5\).
   - The singularity at \(-1\) is the image of the one at \(0\) under the measure-preserving involution.
   - In between, \(\mathsf L_{\mathrm P}\) is bounded on a bounded region.

   Hence \(\mathsf L_{\mathrm P}^{2k+1}\in L^1\) for \(k\ge1\), and \(\mathsf L_{\mathrm P}\notin L^1\).
3. *Non-integrable (L1783).*
   - The flow multipliers satisfy \(|\mathrm e^{\mathrm it\mathsf L_{\mathrm P}}|=1\).
   - The resolvents \((\mathsf L_{\mathrm P}-z)^{-1}\), \(z\notin\mathbb R\), tend to \(-1/z\neq0\) at infinity. The spectrum is
     all of \(\mathbb R\), since \(\mathsf L_{\mathrm P}\to\pm\infty\) at \(0,-1\).
   - \(1_{\{\operatorname{Re}\mathsf q>-1/2\}}\) has infinite area.

   All three have annulus ratio 4, i.e. area growth, so "not even integrable" is true. "Not trace class" is also true,
   but after the correction the old sentence would wrongly suggest a contrast with the odd powers.
4. *L1782 is unaffected.* The mass argument uses \(f\) odd and integrable, the involution \(\mathsf q\mapsto-1-\mathsf q\)
   (measure-preserving, \(\mathsf L_{\mathrm P}\mapsto-\mathsf L_{\mathrm P}\)) and nothing about trace class. Numerically,
   \(m_>=30.979639=-m_<\) for \(f=\mathsf L_{\mathrm P}^3\). This is a consistency check: the chart construction mirrors
   the involution.
5. *L1784 and the closer are unaffected.* The negative is that no matrix-determined regulated trace derives the
   selection within the recorded corpus, and it never needed the odd powers to be trace class. The correction only
   removes a (false) suggestion that the odd powers are admissible regulator kernels.

**Fork record (no-go hygiene).** Removing the false claim exposes a sharper statement. It is not put in the payload,
because it is new mathematics and needs its own package.
- By the definition at L1621, an admissible regulator \(\Lambda\) has \(\Lambda\mathsf a\in S_1\) for all
  \(\mathsf a\in S_2\). By the closed graph theorem and \(S_2\)-duality, \(\Lambda\) is Hilbert-Schmidt.
- A nonzero operator commuting with \(1\otimes M_{L^\infty}\) is decomposable, so its \(L^2\) kernel sits on the
  measure-zero diagonal. It is therefore never Hilbert-Schmidt on \(\mathcal H\otimes\mathfrak K\).
- Consequently **every nonzero admissible regulator breaks the family invariance**, and the only invariant admissible
  regulator is \(\Lambda=0\).
- The L1779 dichotomy remains true as stated, but the open question moves. It is no longer whether the invariance can
  be broken. It is which non-multiplication Hilbert-Schmidt operator on \(\mathfrak K\) (or on the coupled factors) the
  matrix theory singles out.

Ranked open avenues, derivation-first:
1. Matrix-determined Hilbert-Schmidt operators on \(\mathfrak K\) that are not multiplications. Examples: the
   heat-kernel or resolvent of a recorded \(\mathfrak K\)-side differential operator, such as the transported Hessian
   restricted to the multiplicity factor, if one is recorded. Test whether its \(\mathfrak K_>\)-weight is strictly
   positive and is not supplied by definition. This could give positive data for selection input (a), which is gated
   on the regulated trace being matrix-determined (appH L1772).
2. A tensor-coupled kernel from the transport \(\mathcal Y\) itself (the only recorded coupling structure, L1771),
   regularized by a matrix-intrinsic cutoff.
3. (Bottom.) Extending the no-selection result to all invariant kernels is vacuous by the observation above, and is
   not proposed.

**Literature.** None needed. The lemma is textbook (e.g. Reed-Simon I, multiplication operators; compact operators
map weakly null sequences to norm-null ones). It is cited here only as standard and is not added to the manuscript or
`bib/`.

## Claim classification

| Claim | Class |
|---|---|
| No nonzero multiplication operator on \(\mathfrak K\) is compact, hence none is trace class | established (proof above) |
| \(\mathsf L_{\mathrm P}^{2k+1}\in L^1(\mathbb C,\mathrm d^2\mathsf q)\), \(k\ge1\); \(\mathsf L_{\mathrm P}\notin L^1\) | established (asymptotics + local log bound; numerics) |
| \(\mathsf L_{\mathrm P}=2\operatorname{Re}(1/\mathsf q)+O(\lvert\mathsf q\rvert^{-2})\) (sign of old "\(\lvert\mathsf L\rvert\sim\)" wrong) | established (sympy) |
| Flow multipliers, resolvents, \(1_{\mathfrak K_>}\) not integrable | established |
| L1782/L1784 conclusions unaffected | established (they use integrability/oddness only) |
| Every nonzero admissible regulator breaks family invariance | established observation, NOT in payload; for a later package |
| Avenues 1-2 yield positive selection data | conjecture / unresolved |

## Proposed changes

File: `chapters/appH-microscopic-proofs.tex`, PRE sha1 `a109bed8cfac5b23981a67d14e9fbca768553c78` (1,223,839 B).
There are three in-line replacements. Each OLD string occurs exactly once in PRE and each NEW string zero times. All
other bytes of each line are kept. The full bytes are in `make205_r1.py` (raw byte literals) and in `splice-r1.txt`.

**R1 (line 1780).** This replaces the clause from "are trace class, because" up to "odd under the involution". The
text before it ("...the odd powers \(\mathsf L_{\mathrm P}^{2k+1}\) with \(k\ge1\) ") and after it (", so they break the
exchange as multiplication operators.") is kept.

OLD1 (200 B):
```latex
are trace class, because \(|\mathsf L_{\mathrm P}|\sim2\operatorname{Re}(1/\mathsf q)\) decays like \(|\mathsf q|^{-1}\) at infinity while the cube is integrable, and they are odd under the involution
```
NEW1 (501 B):
```latex
are integrable functions, \(\mathsf L_{\mathrm P}^{2k+1}\in L^1(\mathbb C,\mathrm d^2\mathsf q)\), because \(\mathsf L_{\mathrm P}\sim2\operatorname{Re}(1/\mathsf q)\) decays like \(|\mathsf q|^{-1}\) at infinity while the cube is integrable there and the logarithmic singularities at \(\mathsf q=0\) and \(\mathsf q=-1\) are integrable; as multiplication operators they are not trace class, since no nonzero multiplication operator on \(\mathfrak K\) is compact; and they are odd under the involution
```

**R2 (line 1783).** This replaces the first clause, up to the semicolon. The Apollonius remark after the semicolon is
kept.

OLD2 (99 B):
```latex
The flow multipliers, the resolvents and the projection onto \(\mathfrak K_>\) are not trace class;
```
NEW2 (113 B):
```latex
The flow multipliers, the resolvents and the projection onto \(\mathfrak K_>\) are not even integrable functions;
```

**R3 (line 1785, the result sentence).**

OLD3 (47 B): `with their trace-class and involution behaviour`
NEW3 (62 B): `with their integrability, trace-class and involution behaviour`

The "They do not ..." line (L1786) and its status clause "close nothing in Problem~A" are unchanged. POST sha1 is
`4d65cdfa1000ea3c888b2863c7e5e9cd53739d12` (1,224,169 B, +330 B). Removed 346 B, inserted 676 B. Lines and CRLF
stay at 6219/6219. The prefix of 253,773 B and the suffix of 968,074 B are byte-identical, and the changed lines are
exactly [1780, 1783, 1785]. No `\ref` or `\label` is added. The existing `def:rhoD` and `def:Uent` refs on L1785 are
untouched; the kit label guard checked them against the chapter label set.

**Other passages with the same error (record only; not manuscript, not edited).** None in `chapters/`. The other
"trace class" uses at L260/274/320/1621-1629 are correct operator statements. The error is repeated in the following
reports:
- `reports/ledger.md` L5454 ("trace-class regulator EXISTS"), L5480 and L5519 ("T3 (odd powers trace class ...").
- `reports/graph/frontier.yaml` L21, L34, L366, L2055 and L2089 ("a matrix-determined involution-breaking trace-class
  regulator EXISTS"). The accurate replacement is: "an involution-breaking integrable function of \(L_P\) exists
  (odd powers); it is not a trace-class operator, and as a multiplication it is not an admissible regulator kernel".
  This is the single writer's call.

**3(c) does not fire.** The package changes a mathematical sentence and the paragraph's own result summary inside a
conditional paragraph. It changes no definition, assumption, programme scope statement or status passage.

## Verification scripts

All are run from the repo root (`C:/Users/redgi/Projects/namcg-lab@gpu`). Outputs are saved next to the scripts.

| Command | Expected invariant output |
|---|---|
| `python -B proposals/205-a-trace-class-correction/verify205_r1.py` | `verify205_r1: 17 PASS / 0 FAIL -> VERIFY PASS`; annulus ratios ~2.000 (p=1), ~0.500 (p=3), ~0.125 (p=5); disk0 \(p=3\) 13.278457; C ratios ~4; `D.norm-bounded-below` ≥ 0.5 with `<g,e_n>` → 0; `E.mass-symmetry m_> = 30.979639, m_< = -30.979639` |
| `python -B proposals/205-a-trace-class-correction/make205_r1.py` | `PRE ... a109bed8... 1223839 B`, `pair 1/2/3 guards: CLEAN`, 40 `CTRL-FIRED` lines, 0 `CTRL-DEAD`, `POST 4d65cdfa1000ea3c888b2863c7e5e9cd53739d12 1224169 B (delta +330)`, `changed lines [1780, 1783, 1785]`, `payload guards: CLEAN`, `escape survival: ... [('\\in', 1), ('\\mathbb', 1), ('\\mathfrak', 1), ('\\mathrm', 2), ('\\mathsf', 4)] == pinned`, `MAKE PASS` |
| `python -B proposals/205-a-trace-class-correction/test_pins_r1.py` | `test_pins_r1: 15 PASS / 0 FAIL -> PINS PASS` (computed independently with `bytes.replace`; spliced file == recomputed; removed 346, inserted 676) |
| `python -B proposals/205-a-trace-class-correction/cert205_r1.py <scratch-outside-repo>` (≤600 s) | `rc=[0, 0, 0, 0]`, `undefined ... 0`, `Overfull hbox: total 0, > 2.0pt 0`, `Output written: 541 pages`, four presence probes = 1, three absence probes = 0 (control: "trace class" present 11×), `git diff --check rc=0`, trailing-space control `FIRED`, `CERT PASS`, `CERT205 PASS` |

**Guards and their controls**
- Own guards (make205_r1.py, each with an injected control that FIRED): old-once, new-absent-pre, new-no-eol,
  new-ascii, backslash-survival (pinned command-multiset delta; the control strips one command backslash),
  inline-count and inline-balance, all per pair.
- Kit guards on the three changed POST lines (CRLF unit): `pk.check_payload` with `start=None, closer=None`, with all
  kit controls FIRED.
- Whole-file checks: CRLF count, no bare LF/CR, the changed-line set, and the rest of each changed line identical.

Script sha1 (r1): `verify205_r1.py` fac838cc..., `make205_r1.py` 24614d98..., `test_pins_r1.py` aca6e0e7...,
`cert205_r1.py` a651352b..., `splice-r1.txt` 9239d751.... The working-tree appH was re-hashed after all runs and is
still PRE.

**What the item-201 scripts tested.** `verify201_r1.py` §F checks *integrability* only: the annulus integrals of
\(|L_P|\) and \(|L_P|^3\), and \(|w|=1\) / area growth for the flow multiplier, the resolvent and the projection. Its
docstring and the "positive-projection-infinite-trace" check identify trace with area. No operator-ideal property was
tested. Review-201-r1 re-derived the same integrability facts.

## Decisions Taken

1. **Contrast at L1783.** I chose "not even integrable functions" over keeping "not trace class". The old wording is
   literally true, but after R1 it would imply that the odd powers are trace class and the others are not. The
   corrected contrast (integrable vs not) is the one L1782 uses. Rejected: deleting the sentence, which would lose the
   true and useful non-integrability record.
2. **Keep an explicit non-trace-class clause in R1.** This prevents the error from coming back and records why the
   odd powers are not admissible regulator kernels by themselves. Rejected: silently replacing "trace class" by
   "integrable", which would leave the operator status unstated.
3. **Fold in the sign fix** \(|\mathsf L_{\mathrm P}|\sim\to\mathsf L_{\mathrm P}\sim\), because it sits in the same clause
   and is false as written. Also add the log-singularity justification, which the old "because" clause omitted.
4. **R3 keeps "trace-class"** in the list ("integrability, trace-class and involution behaviour"), since the paragraph
   now states the trace-class behaviour correctly (none). This is the minimal diff.
5. **Keep the HS-admissibility observation out of the payload** (fork record, avenue ranking). It is new mathematics,
   and putting it into a correction package would mix review classes. It is queued as a positive-aimed lead.

## Milestone assessment

**M3 (correction of a materially false prior integrated claim).** The integrated item-201 text asserted an
operator-ideal property that is false for every nonzero multiplication operator on \(\mathfrak K\). The correction
restores accuracy without changing any conclusion. This is not a breakthrough, and it moves no critical-path step.

## Status-label recommendation

Critical-path set re-derived from ch17 (the list at L704-731: A, B, C, D1, E, F, G-derived, N) and the ledger
(A: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL", appH
L16-17). Affected labels: none. All remain unchanged.

## Author decision needed

None. The author directive of 2026-10-14 pre-approves correction proposals that go through normal review.

## Remaining open step

For the correction itself: none. It is complete once integrated.

For Problem A at this point, the step is unchanged: the selection datum / input \(\mathsf j_{\mathrm P}\) (or a
matrix-determined regulator that selects \(\mathfrak h_{\mathrm{fl}}\)) remains underived. The observation recorded in
the fork record (every nonzero admissible regulator is Hilbert-Schmidt and so breaks family invariance) points the next
attempt at avenue 1: a matrix-determined non-multiplication Hilbert-Schmidt operator on the multiplicity factor and its
\(\mathfrak K_>\)-weight. Separately, the ledger and frontier summaries listed above should be corrected by their single
writer.

## Special instructions for the gatekeeper

- Re-derive the lemma: no nonzero multiplication operator on \(L^2\) of a non-atomic measure is compact. Confirm that
  "trace class" in appH is the standard operator notion (L1621) and that \(\mathfrak K\) carries Lebesgue measure
  (L1777).
- Re-check the integrability of \(\mathsf L_{\mathrm P}^{2k+1}\), \(k\ge1\), at infinity and at both log singularities.
  Also re-check that \(\mathsf L_{\mathrm P}\notin L^1\), and that the flow multipliers, resolvents (\(z\notin\mathbb R\))
  and \(1_{\mathfrak K_>}\) are not integrable. Run the checks at off-default values; `verify205_r1.py` exposes the
  annulus radii, \(z\), \(t\) and \(\rho\).
- Confirm that L1782 (mass symmetry) and L1784 (the bounded negative) use only integrability and oddness.
- Must not be asserted: that the odd powers are admissible regulators; that this package changes any result of item
  201 beyond the operator-ideal wording and the asymptotic sign; anything about Problem A's status.
- The HS-admissibility observation in the fork record is **not** in the payload and is not submitted for acceptance
  here.
- Re-run make/test_pins/cert. PRE must still be `a109bed8...` at integration time; otherwise re-anchor (the OLD strings
  are exactly-once and anchor-independent of line numbers).
