# Proposal 353-composite-metric-definition-coherence, round 2

## Result

### What changed in round 2, and what did not

The gatekeeper's verdict on round 1 carried no blocking finding and stated explicitly
that the payload does not change:

- `proposals/353-composite-metric-definition-coherence/review-r1.md` L10 - 'VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR, AUTHOR-DECISION | PROGRESS: first | OPEN: 0/1'

F1, F2 and F3 are errors in this proposal's own supporting prose, not in the eleven
manuscript edits; F4 is the gatekeeper's own disclosure. Each is pinned below to the line
of `review-r1.md` that made it:

- `proposals/353-composite-metric-definition-coherence/review-r1.md` L58 - '**F1 — MAJOR — label-census "where" column is wrong in 4 of 5 rows.**'
- `proposals/353-composite-metric-definition-coherence/review-r1.md` L67 - '**F2 — MINOR — R8 mischaracterises Φ^{IA} and Φ^I{}_A as different objects.**'
- `proposals/353-composite-metric-definition-coherence/review-r1.md` L69 - '**F3 — MINOR — "the object cannot be typed at all within the prescription" overstates.**'
- `proposals/353-composite-metric-definition-coherence/review-r1.md` L71 - '**F4 — DISCLOSURE — scratch directory.**'

| finding | class | what changed in round 2 | what did NOT change |
|---|---|---|---|
| F1 | MAJOR | the section 1(f) label-census table's per-file column was wrong in 4 of 5 rows. It is now **measured**, not asserted: `census_353_r2.py` reads all 34 `.tex` files under `chapters/`, `figs/` and `frontmatter/` and prints every site with its file, line and macro. The corrected column is in section 1(f), every non-appH site is cited by line, and the counting convention is stated because it is load-bearing | the five totals (24, 17, 8, 42, 2), the eleven-site census, and every edit |
| F2 | MINOR | residual R8 and decision D10 called the polar-decomposition sites a "different object". ch04 derives its L42 from its L37, so ch04 treats the two writings as the same condensate field with the tangent index placed differently. The stated reason is corrected | the DISPOSITION: R8 stays a disclosed, uncorrected residual and D10 stays a decision not to correct it |
| F3 | MINOR | "the object cannot be typed at all within the prescription" overstates: ch04 does type it, as a three-index object, and says of it that it is not a vierbein. Reworded to "cannot be typed *as a vierbein*", and the argument is strengthened with ch04's own stronger statements | the claim that "fixing only the typing is wrong", and the non-separability determination |
| F4 | disclosure | the gatekeeper's own step-4 run left `%TEMP%\namcg353-cert-r1` behind, as residual R10 predicts. Round 2 re-ran step 4 and measured it: the directory was present with 0 entries afterwards and was removed by hand, `%TEMP%\namcg353*` re-measured empty (under "Capped or dropped runs") | `scripts/payload_kit.py` is not modified here; the proposal-only rule forbids it |

**The payload is unchanged.** The eleven edits E1, E2, E3a, E3b, E4, E5, E6, E7, E8, E9 and E10 are carried forward byte-identically. `patch_353_r2.py` asserts, before writing this file, that the span from `## Proposed changes` to `## Verification scripts` is byte-identical to round 1's; no anchor, substitution, guard or site list is touched. The five spliced files re-hash to the round-1 POST values, re-measured rather than recalled (step 1 of the reproduction pack).

**Round-2 artefacts added.** `census_353_r2.py` and `out-r2-census.txt` (the F1 measurement, read-only over the manuscript); `audit_353_r2.py` (the citation audit retargeted at this file, with a new pass that compares the section 1(f) table against the census capture cell by cell and carries two corruption controls); `patch_353_r2.py` (this file's own construction, with its report in `out-r2-patch.txt`); `pins_353_r2.py` and `out-r2-final-pins.txt`. Every round-1 file is untouched: `proposal-r1.md` is still 82714 B, sha1 `8af502ba596c8b0fa9bf9908da77b8e85c49d8b1`, and `census_353_r2.py` re-pins it on every run.

**One root defect, in two aspects, at eleven sites.** The root is a single displayed equation — the
"naive"/derivative vierbein prescription

```
e^A_\mu(x)\equiv\langle\partial_\mu\Phi^{IA}(x)\rangle
```

— which `chapters/ch04-vierbein-emergence.tex` refutes and abandons, but which is printed as *the*
definition of the emergent vierbein at **seven sites outside ch04** and retained as ch04's own
obstruction record at **four sites inside ch04**.

A repo-wide byte scan (not a read) of `chapters/`, `figs/` and `frontmatter/` gives the complete
census; `verify_353_r1.py` §(6a) re-runs it and asserts the count is 11 with 4 inside ch04:

| # | site | status in this package |
|---|------|------------------------|
| 1 | `chapters/ch01-geometrogenesis.tex` L54 | corrected (E1) |
| 2 | `chapters/ch01-geometrogenesis.tex` L231 | corrected (E2) |
| 3 | `chapters/ch02-preliminaries.tex` L120 | corrected (E3b) |
| 4 | `chapters/ch02-preliminaries.tex` L545 | corrected (E6) |
| 5 | `chapters/ch03-matrix-action.tex` L929 | corrected (E8) |
| 6 | `figs/fig02-derivation-spine.tex` L17 | corrected (E9) — **not seen by pass 5 or its verification pass** |
| 7 | `frontmatter/notation.tex` L18 | corrected (E10) — **not seen by pass 5 or its verification pass** |
| 8 | `chapters/ch04-vierbein-emergence.tex` L42 | **unchanged** — ch04's refutation record |
| 9 | `chapters/ch04-vierbein-emergence.tex` L49 | **unchanged** — ch04's statement of the prescription |
| 10 | `chapters/ch04-vierbein-emergence.tex` L71 | **unchanged** — ch04's obstruction argument |
| 11 | `chapters/ch04-vierbein-emergence.tex` L127 | **unchanged** — ch04's `definition` environment |

**Claim B (F-01) and Claims I/J (F-35/F-37) are one root defect, not two.** They are two *aspects*
of it, and the aspects are not separable:

- **Aspect 1 (typing).** The internal index `I` occurs exactly once on the right and is absent from
  `e^A_\mu` on the left; no contraction is available and none is stated. This is the aspect
  pass 5 confirmed as B(i) and as defect 2 of Claim J.
- **Aspect 2 (attribution).** `ch02` and `ch03` point the reader at Chapter 4 for a definition that
  Chapter 4 disowns. This is the aspect pass 5 confirmed as B(ii) and as defect 1 of Claim J.

Neither aspect can be repaired alone. **Fixing only the typing is wrong**, not merely
incomplete. ch04 does type the object, with three indices, and what ch04 says of the
typed object is that it is not a vierbein; the dangling-index defect is specific to the
sites that drop the third index:

- `chapters/ch04-vierbein-emergence.tex` L104 - 'Definition~\ref{def:vierbein}, leaves the index \(I\) uncontracted,'
- `chapters/ch04-vierbein-emergence.tex` L106 - 'Lorentz-equivariant linear contraction of \(\partial_\mu\Lambda\)'
- `chapters/ch04-vierbein-emergence.tex` L107 - 'produces a vierbein fluctuation. Definition~\ref{def:vierbein} is'
- `chapters/appH-microscopic-proofs.tex` L8367 - '$\operatorname{Hom}_{\mathrm{SO}(3,1)}(\mathrm{d}\Omega,V\otimes V)=\operatorname{Hom}_{\mathrm{SO}(3,1)}(\mathrm{d}\Omega,\operatorname{Sym}^{2}V)=0$,'
- `chapters/ch04-vierbein-emergence.tex` L44 - 'The definition advertised in the source notes,'
- `chapters/ch04-vierbein-emergence.tex` L47 - '\mathcal{E}^A{}_{\mu I}(x)'
- `chapters/ch04-vierbein-emergence.tex` L49 - '\langle\partial_\mu\Phi^{IA}(x)\rangle,'
- `chapters/ch04-vierbein-emergence.tex` L51 - 'then yields the zero tensor. A zero tensor is not a frame.'
- `chapters/ch04-vierbein-emergence.tex` L119 - '\(\langle\sigma\rangle=0\), define the three-index object'
- `chapters/ch04-vierbein-emergence.tex` L122 - '\mathcal{E}^{A}{}_{\mu I}(x)'
- `chapters/ch04-vierbein-emergence.tex` L132 - 'the extra index \(I\), and no Lorentz-equivariant linear contraction'

so the object cannot be typed *as a vierbein* within the prescription, and there is no
Lorentz-equivariant linear contraction to insert that would make it one. Supplying one
would be a new mathematical claim, which this package does not make. ch04's own typing
also shows what "fixing only the typing" would buy: the prescription written with the
index ch04 keeps evaluates to the zero tensor at the constant vacuum (the citations
above beginning at ch04 L44), so typing it correctly does not produce a frame at all.
**Fixing only the attribution** leaves an ill-typed formula displayed as the
book's definition, and — at site 7 — as the book's *default* meaning of `e^A_\mu`. The only correct
move is to replace the leg with the definition ch04 already gives and already uses, which repairs
both aspects at once because the replacement is well-typed and is not abandoned.

**The abandonment is deliberate, not an artefact.** ch04 devotes a whole section to it and states the
abandonment in as many words (evidence in "Research and reasoning" §1).

**The correction is a WORDING / coherence correction, not a core-definition change.** Every object it
introduces already exists in the manuscript and is already the book's live definition; no definition,
assumption, theorem, status, priority or completion label is added, removed or changed; the metric
stays composite (built from the condensate `Φ`) and spacetime stays emergent. Test applied and
recorded in "Research and reasoning" §6.

**Eleven in-place edits across five files, +213 bytes net.** ch04 is never opened for writing and is
re-pinned as untouched.

**Compile certificate PASS**: 734 pages, `rc=[0,0,0,0]`, 0 undefined citations, 0 undefined
references, 0 multiply defined, 0 bibtex `Warning--`, Overfull \hbox total 1 with **0 above 2pt**
(max 0.245pt), 7/7 PDF probes = 1, throwaway-repo `git diff --check` rc=0 with its trailing-space
control fired (rc=2), scratch trees removed.

**Nothing is derived and nothing is closed.** This package makes the manuscript's statement of the
composite metric internally consistent with the chapter that owns it. Problem A and Problem C keep
Status OPEN / Priority CRITICAL PATH / Completion PROGRAMME CONDITIONAL.

### Two corrections to the scan record

1. `scratch/scan-3a/verify-pass5-major.md` L30 - 'I and J are **one root defect in two locations**, with a third location at ch02 L120 (Claim B).'
   and L496 - '**Yes.** Same formula, same abandoned definition, same index violation, three locations:'
   The *conclusion* (one root defect) is right and this package confirms it. The *site count* is
   incomplete: there are seven sites outside ch04, not three. Pass 5's Claim B section does note
   ch02 L545 as a repetition, and Claim I's header range 'ch01 L52-L56, L224-L243' covers ch01 L231,
   so five of the seven are inside its stated ranges.
2. Two sites were missed entirely, because pass 5's grep was scoped to `chapters/`. Its own words, at L491-L493 of `scratch/scan-3a/verify-pass5-major.md`:
   - L491 - 'The label `eq:vierbein-next` (ch03 L928) is defined and **never referenced** - my grep over all of'
   - L492 - '`chapters/` returns exactly one hit, its own `\label`. So the false attribution is not caught by'
   - L493 - 'any cross-reference.'
   The misses are `figs/fig02-derivation-spine.tex` L17 and `frontmatter/notation.tex` L18. The
   second miss is the more consequential: `frontmatter/notation.tex` L34 - 'Where a later chapter needs a second meaning for a symbol, the local'
   / L35 - 'definition is restated at the start of that section. The table above is' / L36 - 'the default.'
   makes that table the book's **default** meaning of `e^A_\mu`, and it currently sets that default to
   the abandoned prescription while the row immediately below sets `g_{\mu\nu}` correctly:
   - `frontmatter/notation.tex` L18 - '\(e^A_\mu\) & emergent vierbein \(\langle\partial_\mu\Phi^{IA}\rangle\) & Ch.~4 \\'
   - `frontmatter/notation.tex` L19 - '\(g_{\mu\nu}\) & composite metric \(\eta_{AB}e^A_\mu e^B_\nu\) & Ch.~4 \\'

   A fix confined to ch01-ch03 would therefore be overridden by the front matter it is meant to
   correct. That is why E10 is in this package even though the dispatch named ch01-ch03; it is
   flagged for the gatekeeper in "Special instructions".

---

## Target and status

**Not a problem-ledger problem.** This is a prior-claim-error accuracy defect (M3 class) in the
*statement* of the composite metric and the emergent vierbein. It has no ledger row of its own.

**It is consumed by, and bears on, two current critical-path ledger problems.** Re-derived from
`chapters/appH-microscopic-proofs.tex` on this task:

- **Problem A — infrared dictionary**, `sec:status-A`, section head at
  `chapters/appH-microscopic-proofs.tex` L12 - '\section{Problem A: infrared dictionary}'
  - `chapters/appH-microscopic-proofs.tex` L16 - 'Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.'
  - `chapters/appH-microscopic-proofs.tex` L17 - 'Completion: PROGRAMME CONDITIONAL. The target is the Problem~A item'
- **Problem C — conformal mode and Cassini**, `sec:status-C`, section head at
  `chapters/appH-microscopic-proofs.tex` L8154 - '\section{Problem C: conformal mode and Cassini}'
  - `chapters/appH-microscopic-proofs.tex` L8158 - 'Status: OPEN. Priority: CRITICAL PATH. Completion:' (continued L8159 'PROGRAMME CONDITIONAL.')
  - `chapters/appH-microscopic-proofs.tex` L8173 - '\paragraph{Obstruction to the stated Repair I frame.}'

Problem C is where the ledger records the Repair I obstruction, and ch04 routes the *corrected*
Repair I to it:
`chapters/ch04-vierbein-emergence.tex` L149 - 'independent coframe, which is part of Problem~C.'

**Critical-path set re-derived from the ledger on this task** (all lines `Status: OPEN`):
A, B, C, D, E, F, G, N are `CRITICAL PATH` (A, E, N qualified "for the matrix-derived label");
H, I, J are `OPTIONAL` within their stated scopes. This matches CLAUDE.md rule 1 and MILESTONE.md
trigger 1 (A, B, C, D1, E, F, G-derived, N).

**Discrepancy flagged, not resolved:** the ledger names the problems `D` and `G`, while CLAUDE.md and
MILESTONE.md use `D1` and `G-derived`. The ledger's own completion classifications already carry the
reduced-scope wording, so the two naming conventions describe the same rows. No label is touched and
no reconciliation is proposed.

**Classification of this package:** WORDING CORRECTION, researcher-level. It claims no derivation
(`DERIVED` = no). It leaves A and C `PROGRAMME CONDITIONAL`.

---

## Source reading

**Digest + targeted reads. NOT a full scan.** No claim of a full scan is made.

Read **in full**:
- `CLAUDE.md` (in context); `MILESTONE.md` (3879 B).
- `chapters/ch04-vierbein-emergence.tex` (455 lines, 19928 B, sha1 `8900666d5e0f35f59fab493ae64da8e7884b6f11`).
- `frontmatter/notation.tex` (36 lines, 1681 B, sha1 `44c88273d891fc129d010665daae297189695022`).
- `figs/fig02-derivation-spine.tex` (41 lines, 1226 B, sha1 `3499418da8b3a07bb3c62f9fa7bc2cfe0dac6701`).
- `scratch/scan-3a/known-corrections.md` (4480 B).

Read **by range**:
- `scratch/scan-3a/verify-pass5-major.md` (41272 B): headers; verdict table L15-L31; Claim B section
  L169-L206; Claims I/J section L434-L500; the "(iii) places where pass 5 mis-described its own
  finding" section L569-L615. **Not** read end to end.
- `chapters/ch01-geometrogenesis.tex`: L40-L84, L165-L180, L218-L256, L330-L336, L390-L400.
- `chapters/ch02-preliminaries.tex`: L28-L46, L74-L90, L105-L154, L532-L586.
- `chapters/ch03-matrix-action.tex`: L210-L228, L260-L280, L808-L835, L908-L936.
- `chapters/appH-microscopic-proofs.tex`: L12-L25, L8143-L8174, L8340-L8400, plus a grep for the
  `Status:`/`Priority:`/`Completion:` lines of every ledger problem.
- `chapters/ch17-agenda.tex` L18-L40 and L218-L233.
- `README.md` L24-L35; `reports/ledger.md` L2338-L2360 and L3830-L3850;
  `reports/readme-accuracy-audit-2026-11-26.md` L6, L16, L22;
  `proposals/180-conserved-stress-and-problem-ref-housekeeping/review-r2.md` L52-L81.
- `scripts/payload_kit.py` L44-L45, L60-L70, L84-L173, L216-L240, L278-L326, L338-L425.
- Targeted single-line reads (via the citation harness; every quoted line is re-verified as an
  exact substring by `verify_353_r1.py`) in ch05, ch09, ch10, ch16, ch18.

Machine scans (not reads): repo-wide byte scan of `chapters/`, `figs/`, `frontmatter/` for
`\partial_\mu\Phi^{IA}`, `\Phi^{IA}`, `\partial_\mu\Phi`, `emergent vierbein` and `condensate
gradient` — 26 matching lines, each classified below; a bare-`v` scan of ch01; a scan for
`condensate scale` across all `.tex`/`.bbl` outside `proposals/`, `reports/`, `archive/`, `scratch/`.

**Round-2 reads.** The three findings are about this proposal's prose and about ch04's own
statements, so round 2 read the review and re-read ch04:

- `review-r1.md` (18163 B) read in full. The verdict line and findings F1-F4 are quoted
  from it; the per-file figures in its corrected snippet enter `census_353_r2.py` only in
  section (5), as the comparison target, each with the review line it came from.
- `chapters/ch04-vierbein-emergence.tex` re-read at L36-L57 and L116-L137 - the
  `eq:naive-vierbein` display written with its three indices, and `def:vierbein` in full -
  for F2 and F3. Round 1 read L31-L56, L80-L110, L116-L137, L139-L150 and L392-L400, so
  L116-L137 was already covered and L36-L57 is the new part.
- single-line reads, each re-verified as an exact substring by `audit_353_r2.py`, in ch01
  L49, ch03 L924, ch04 L47, L62, L63, L119, L122, L132, ch05 L31, L33, L34, L47, L50,
  ch06 L92, ch07 L357, ch10 L144, L180, L202, ch16 L36, L88, ch17 L30, L207, L331, L352,
  L717, L737.
- machine scan, not a read: `census_353_r2.py` reads all 34 `.tex` files under
  `chapters/`, `figs/` and `frontmatter/` byte-wise for the five label strings. That is a
  byte scan and is recorded as one.

**Digest status.** `scratch/digest.md` was not re-read this round and `scripts/make_digest.py --check`
was not run. Per the memory note `make-digest-check-vacuous`, on this permanently-dirty tree
`DIGEST CURRENT` is not evidence of freshness. **No anchor in this proposal relies on the digest**:
every line number was re-pinned against the live bytes by `verify_353_r1.py`, which reports
175/175 exact substring matches.

**Unreadable files:** none.

---

## Research and reasoning

### 1. What position does ch04 take, and is the abandonment deliberate?

Deliberate, argued, and recorded as deliberate. The evidence, in ch04's own words:

**(a) It is the subject of a whole section.**
- `chapters/ch04-vierbein-emergence.tex` L31 - '\section{The constant-vacuum obstruction}'

**(b) ch04 names the formula as the source notes' prescription and shows it vanishes.**
- `chapters/ch04-vierbein-emergence.tex` L37 - '  \langle\Phi^I{}_A\rangle=v\,\delta^I{}_A.'
- `chapters/ch04-vierbein-emergence.tex` L39 - 'If this expectation value is independent of \(x\), then'
- `chapters/ch04-vierbein-emergence.tex` L42 - '\langle\partial_\mu\Phi^{IA}\rangle=0.'
- `chapters/ch04-vierbein-emergence.tex` L44 - 'The definition advertised in the source notes,'
- `chapters/ch04-vierbein-emergence.tex` L51 - 'then yields the zero tensor. A zero tensor is not a frame.'
- `chapters/ch04-vierbein-emergence.tex` L53 - 'This is not a notational quibble. A textbook that passes from'
- `chapters/ch04-vierbein-emergence.tex` L55 - 'intermediate step is asserting an identity that is false. There are'
- `chapters/ch04-vierbein-emergence.tex` L56 - 'two candidate repairs. Only Repair~II is carried through in this book;'

The phrase "This is not a notational quibble" (L53) is ch04 explicitly foreclosing the reading that
the other chapters' formulas are a typesetting slip.

**(c) It states the abandonment and gives the live definition.**
- `chapters/ch04-vierbein-emergence.tex` L80 - '\paragraph{Repair II: identify the vacuum itself with a frame.}'
- `chapters/ch04-vierbein-emergence.tex` L88 - 'repair, equation~\eqref{eq:naive-vierbein} is abandoned as a'
- `chapters/ch04-vierbein-emergence.tex` L89 - 'definition. The vierbein \emph{is} the normalized vacuum,'
- `chapters/ch04-vierbein-emergence.tex` L94 - '\frac1v\,\langle\Phi^{A}{}_\mu(x)\rangle,'
- `chapters/ch04-vierbein-emergence.tex` L96 - 'after the internal and tangent bases have been identified.'

So the live definition is `eq:vev-is-frame` (ch04 L91), `e^A_\mu(x) \equiv (1/v)\,\langle\Phi^{A}{}_\mu(x)\rangle`
"after the internal and tangent bases have been identified".

**(d) It carries the abandoned object only as a labelled record, and says so.**
- `chapters/ch04-vierbein-emergence.tex` L116 - '\begin{definition}[Repair~I prescription of the source notes]'
- `chapters/ch04-vierbein-emergence.tex` L129 - 'prescription the source notes write as a vierbein, with the'
- `chapters/ch04-vierbein-emergence.tex` L131 - '\(I\) with a tangent index used. It is not a vierbein: it carries'
- `chapters/ch04-vierbein-emergence.tex` L108 - 'therefore kept only as a record of the prescription in the source'
- `chapters/ch04-vierbein-emergence.tex` L109 - 'notes; it is not a constructed frame. In the rest of the book the'
- `chapters/ch04-vierbein-emergence.tex` L110 - 'frame is the Repair~II frame~\eqref{eq:vev-is-frame}, or a'

**(e) It adds a remark that the two repairs do not agree, and a closing summary.**
- `chapters/ch04-vierbein-emergence.tex` L139 - '\begin{remark}[The two repairs do not agree]'
- `chapters/ch04-vierbein-emergence.tex` L145 - 'in \(V\otimes V\); the two share no irreducible summand'
- `chapters/ch04-vierbein-emergence.tex` L392 - 'What has been done is narrower and indispensable: a composite metric'
- `chapters/ch04-vierbein-emergence.tex` L395 - 'is addressed only by positing, in Repair~II, a spacetime-dependent'
- `chapters/ch04-vierbein-emergence.tex` L397 - '(no such profile is derived), while the Repair~I formula of'
- `chapters/ch04-vierbein-emergence.tex` L398 - 'Definition~\ref{def:vierbein} is not a constructed frame'

**(f) The rest of the book is already written against Repair II.** Label census. The five
**totals** are from `verify_353_r1.py` section (3). The **per-file breakdown is measured,
not asserted**: `census_353_r2.py` section (2) reads every `.tex` file under `chapters/`,
`figs/` and `frontmatter/` - 34 files, each pinned by byte count and sha1 in its section
(0) - and prints every use site with its file, line and macro. Round 1 printed a per-file
column that no script in this folder produced. The gatekeeper's finding F1 is correct; the
column below replaces it, and `audit_353_r2.py` pass (E) now compares this table against
the census capture cell by cell.

The counting convention is stated because it is load-bearing. A **use site** is one
occurrence of `\eqref{lab}`, `\ref{lab}`, `\autoref{lab}` or `\cref{lab}` whose
argument is exactly the label. The count is of **occurrences, not lines**, so a line
carrying two references counts twice; that is the convention `verify_353_r1.py` section
(3) uses and the one that reproduces the five totals. The bracketed figure is the number
of **distinct lines**, because `grep -c` counts lines and the two conventions differ for
two of the five labels: `eq:vev-is-frame` has 24 occurrences on 22 lines (appH L9340 and
L9344 each carry two references) and `ass:nondeg` has 42 occurrences on 35 lines (appH
carries 24 on 17). A reader who checks this table with a line-counting grep will see
those two rows differ and should not read the difference as a discrepancy.

| label | defined | used, occurrences [distinct lines] | per file, occurrences |
|---|---|---|---|
| `eq:vev-is-frame` (Repair II frame) | 1 (ch04 L91) | **24** [22] | appH 16, ch04 3, ch09 2, ch10 2, ch16 1 |
| `eq:g-from-e` (composite metric) | 1 (ch04 L161) | **17** [17] | appH 12, ch04 3, ch03 1, ch06 1 |
| `def:vierbein` (Repair I record) | 1 (ch04 L117) | 8 [8] | ch04 4, ch17 2, appH 1, ch09 1 |
| `ass:nondeg` | 1 (ch04 L171) | **42** [35] | appH 24, ch04 7, ch17 6, ch10 2, ch16 2, ch07 1 |
| `eq:naive-vierbein` (the abandoned leg) | 1 (ch04 L46) | **2** [2] | ch04 2 |

Both `eq:naive-vierbein` sites are inside ch04 (L88 and L100); that row was correct in
round 1. **ch17 carries no reference to `eq:vev-is-frame` and none to `eq:g-from-e`.**
Round 1 listed ch17 in both of those rows; that was spurious and is removed. A negative
cannot be cited by a line, so it is established by measurement plus an accounting
argument: `census_353_r2.py` section (3) classifies *every* raw occurrence of each label
string in the tree and reports, per label, `raw = used + defined + unclassified` with
`unclassified = 0` (25 = 24+1+0, 18 = 17+1+0, 9 = 8+1+0, 43 = 42+1+0, 3 = 2+1+0), so no
occurrence is hidden by a fifth macro form; section (4) reports 0 use sites behind an
unescaped `%`, so none is commented out; section (5) compares the measured per-file
column against the figures the gatekeeper reports, naming the review line each figure
came from, and prints `disagreements: 0`; section (6) runs four controls, the last of
which recounts every file with an independent whole-text regex and requires agreement
with the line-by-line census on all 170 file-by-label pairs.

Every use site outside appH in the table above is cited by line immediately below, so the
column can be checked without re-running anything. appH's sites - 16, 12, 1 and 24
occurrences over 14, 12, 1 and 17 lines - are listed site by site in
`out-r2-census.txt` section (2); quoting 53 appH occurrences here would add bulk without
adding a check, since `verify_353_r1.py` section (3) already prints the first six sites
of each label and the census capture lists all of them.

- **eq:vev-is-frame** - 8 non-appH sites:
- `chapters/ch04-vierbein-emergence.tex` L110 - 'frame is the Repair~II frame~\eqref{eq:vev-is-frame}, or a'
- `chapters/ch04-vierbein-emergence.tex` L158 - 'Repair~II,~\eqref{eq:vev-is-frame}, or supplied separately as an'
- `chapters/ch04-vierbein-emergence.tex` L396 - 'condensate that is identified with the frame~\eqref{eq:vev-is-frame}'
- `chapters/ch09-ultraviolet.tex` L294 - 'A chosen non-degenerate frame (Repair~II,~\eqref{eq:vev-is-frame}, or an'
- `chapters/ch09-ultraviolet.tex` L396 - '\eqref{eq:vev-is-frame} (or from an assumed non-degenerate coframe),'
- `chapters/ch10-lorentz-locking.tex` L187 - 'Repair~II,~\eqref{eq:vev-is-frame} (or an independently'
- `chapters/ch10-lorentz-locking.tex` L385 - '\(e^A_\mu=\Phi^A{}_\mu/v\) of~\eqref{eq:vev-is-frame}.'
- `chapters/ch16-falsifiers.tex` L34 - 'phase (Repair~II,~\eqref{eq:vev-is-frame};'

- **eq:g-from-e** - 5 non-appH sites:
- `chapters/ch03-matrix-action.tex` L219 - 'here to be the emergent metric of Equation~\eqref{eq:g-from-e} or the'
- `chapters/ch04-vierbein-emergence.tex` L219 - 'It must not be confused with~\eqref{eq:g-from-e}. Heat-kernel'
- `chapters/ch04-vierbein-emergence.tex` L285 - 'means~\eqref{eq:g-from-e}.'
- `chapters/ch04-vierbein-emergence.tex` L322 - 'Equation~\eqref{eq:g-from-e} borrows its signature from \(\eta_{AB}\).'
- `chapters/ch06-entanglement-equilibrium.tex` L92 - '\emph{emergent} metric~\eqref{eq:g-from-e}, not of the auxiliary'

- **def:vierbein** - 7 non-appH sites:
- `chapters/ch04-vierbein-emergence.tex` L104 - 'Definition~\ref{def:vierbein}, leaves the index \(I\) uncontracted,'
- `chapters/ch04-vierbein-emergence.tex` L107 - 'produces a vierbein fluctuation. Definition~\ref{def:vierbein} is'
- `chapters/ch04-vierbein-emergence.tex` L375 - 'Definition~\ref{def:vierbein}.'
- `chapters/ch04-vierbein-emergence.tex` L398 - 'Definition~\ref{def:vierbein} is not a constructed frame'
- `chapters/ch09-ultraviolet.tex` L399 - 'Definition~\ref{def:vierbein}'
- `chapters/ch17-agenda.tex` L31 - 'Definition~\ref{def:vierbein} is not a constructed frame'
- `chapters/ch17-agenda.tex` L227 - 'Definition~\ref{def:vierbein} does not define a vierbein'

- **ass:nondeg** - 18 non-appH sites:
- `chapters/ch04-vierbein-emergence.tex` L102 - 'Assumption~\ref{ass:nondeg} holds, supplies a non-degenerate'
- `chapters/ch04-vierbein-emergence.tex` L112 - '(Assumption~\ref{ass:nondeg}); statements that use the explicit form'
- `chapters/ch04-vierbein-emergence.tex` L159 - 'assumption (Assumption~\ref{ass:nondeg}),'
- `chapters/ch04-vierbein-emergence.tex` L177 - 'If Assumption~\ref{ass:nondeg} fails, \(g_{\mu\nu}\) is degenerate and'
- `chapters/ch04-vierbein-emergence.tex` L182 - 'which Assumption~\ref{ass:nondeg} holds.'
- `chapters/ch04-vierbein-emergence.tex` L317 - 'vacuum is part of Assumption~\ref{ass:nondeg}, not a new principle.'
- `chapters/ch04-vierbein-emergence.tex` L394 - '(Assumption~\ref{ass:nondeg}); the constant-vacuum obstruction'
- `chapters/ch07-massless-tensor.tex` L357 - 'Assumptions~\ref{ass:nondeg} and~\ref{ass:lorentzian};'
- `chapters/ch10-lorentz-locking.tex` L144 - '(that is, wherever Assumption~\ref{ass:nondeg} holds and no'
- `chapters/ch10-lorentz-locking.tex` L180 - '\ref{ass:local-lorentz}, and~\ref{ass:nondeg}, there exists a'
- `chapters/ch16-falsifiers.tex` L36 - 'Assumption~\ref{ass:nondeg}).'
- `chapters/ch16-falsifiers.tex` L88 - '\ref{ass:nondeg} & load-bearing & condensed frame is non-degenerate \\'
- `chapters/ch17-agenda.tex` L30 - 'Assumption~\ref{ass:nondeg}). The Repair~I formula of'
- `chapters/ch17-agenda.tex` L207 - 'Assumption~\ref{ass:nondeg} holds. The vacuum is then the frame,'
- `chapters/ch17-agenda.tex` L331 - 'sector, under Assumptions~\ref{ass:frame-lock} and~\ref{ass:nondeg}.'
- `chapters/ch17-agenda.tex` L352 - 'Assumptions~\ref{ass:frame-lock} and~\ref{ass:nondeg}.'
- `chapters/ch17-agenda.tex` L717 - '\ref{ass:lorentzian}, \ref{ass:frame-lock}, \ref{ass:nondeg},'
- `chapters/ch17-agenda.tex` L737 - '(Assumptions~\ref{ass:frame-lock} and~\ref{ass:nondeg}).'

- **eq:naive-vierbein** - 2 non-appH sites:
- `chapters/ch04-vierbein-emergence.tex` L88 - 'repair, equation~\eqref{eq:naive-vierbein} is abandoned as a'
- `chapters/ch04-vierbein-emergence.tex` L100 - '\eqref{eq:naive-vierbein}. The two are not equivalent. Repair~II'

Corroborating sites outside ch04:
- `chapters/ch05-lorentz-decomposition.tex` L22 - '\(\bar e^A_\mu=\delta^A_\mu\) (the Repair~II frame, or an assumed'
- `chapters/ch09-ultraviolet.tex` L294 - 'A chosen non-degenerate frame (Repair~II,~\eqref{eq:vev-is-frame}, or an'
- `chapters/ch10-lorentz-locking.tex` L186 - '\item the frame \(e^A_\mu=\Phi^A{}_\mu/v\) of'
- `chapters/ch10-lorentz-locking.tex` L385 - '\(e^A_\mu=\Phi^A{}_\mu/v\) of~\eqref{eq:vev-is-frame}.'
- `chapters/ch16-falsifiers.tex` L34 - 'phase (Repair~II,~\eqref{eq:vev-is-frame};'
- `chapters/ch17-agenda.tex` L28 - '\item Composite metric from a non-degenerate condensate frame'
- `chapters/ch17-agenda.tex` L31 - 'Definition~\ref{def:vierbein} is not a constructed frame'
- `chapters/ch17-agenda.tex` L227 - 'Definition~\ref{def:vierbein} does not define a vierbein'
- `chapters/ch18-epilogue.tex` L18 - '\item a composite metric defined from the condensate,'
- `chapters/appH-microscopic-proofs.tex` L8352 - 'metric~\eqref{eq:g-from-e} of the Repair~II frame~\eqref{eq:vev-is-frame}; the'

And ch03 itself is already on the correct side at L219:
- `chapters/ch03-matrix-action.tex` L219 - 'here to be the emergent metric of Equation~\eqref{eq:g-from-e} or the'

so the L920-L935 bridge is the outlier *within ch03*, not ch03's position.

**Conclusion.** The abandonment is deliberate. ch04 is the authority on the definition, and it says
the prescription is abandoned, is not a vierbein, and is kept only as a record.

### 2. Why the other chapters are wrong rather than merely informal

Three independent checks, all against the live bytes:

1. **ch02's own rule.** `chapters/ch02-preliminaries.tex` L40 - 'condensate. These three alphabets are never mixed silently.'
   preceded by L36 - 'Coordinate indices \(\mu,\nu,\rho,\sigma\) transform under',
   L37 - 'diffeomorphisms. Tangent-space (Lorentz) indices \(A,B,\ldots\)',
   L38 - 'transform under local \(\mathrm{SO}(3,1)\). Internal gauge indices',
   L39 - '\(I,J,\ldots\) transform under the microscopic gauge group of the'.
   ch02 L117 introduces `\(\Phi^I{}_A\)` (I up, A down) and L120 then writes `\Phi^{IA}` contracted
   into `e^A_\mu`. That is exactly the silent mixing L40 forbids, in the chapter that states the rule.
2. **ch03's own vacuum.** `chapters/ch03-matrix-action.tex` L271 - '  \langle\Phi^I{}_A\rangle=v\,\delta^I{}_A,'
   and the identification is stated at L273 - 'which is available when the internal dimension is at least four and a'
   / L274 - 'basis has been chosen that identifies four internal directions with' / L275 - 'the tangent directions.'
   So ch03 knows the identification is a *choice* that must be stated; the bridge at L929 performs it
   silently.
3. **The front matter's own default.** `frontmatter/notation.tex` L36 - 'the default.'
   combined with L18 and L19 above. The table gives `g_{\mu\nu}` correctly and `e^A_\mu` wrongly, in
   adjacent rows, and declares itself the default.

A further check that the defect is not a live cross-reference problem: the labels attached to the two
false displays are defined and **never referenced**, which is why no build error caught this —
`eq:composite-metric` (ch01 L53) used 0; `eq:vierbein-next` (ch03 L928) used 0; `fig:spine`
(ch01 L250) used 0. `eq:composite-vierbein` (ch02 L119) is used twice, both inside ch02 (L123, L585),
exactly as pass 5 recorded at its L198-L199.

### 3. Why the correction replaces the leg rather than repairing it

The replacement text is not new mathematics. It is ch04's own expression, copied:
- `chapters/ch04-vierbein-emergence.tex` L94 - '\frac1v\,\langle\Phi^{A}{}_\mu(x)\rangle,'
with the identification clause taken from ch04 L96 and from ch03 L274. The index placement
`\Phi^{A}{}_\mu` is ch04's, so the corrected sites agree with the definition they point to rather
than inventing a third convention.

ch04 also sanctions the two forms this package uses where `v` is not in scope:
- `chapters/ch04-vierbein-emergence.tex` L134 - 'Section~\ref{sec:status-C}). The factor \(1/v\) is the normalisation'
- `chapters/ch04-vierbein-emergence.tex` L135 - 'the notes use when \(\Phi\) has the engineering dimension of \(v\);'
- `chapters/ch04-vierbein-emergence.tex` L136 - 'if a formula in the notes omits \(1/v\), it is using units \(v=1\).'

### 4. Symbol scope — a constraint that shaped the edits

`v` is **not** defined in ch01 or ch02. Measured: the only bare `v` in all of
`chapters/ch01-geometrogenesis.tex` is at L229, inside the spine display itself, and
`condensate scale` occurs in no `.tex` file outside ch03. `v` *is* defined and glossed in ch03:
- `chapters/ch03-matrix-action.tex` L270 - '  \label{eq:VEV}'
- `chapters/ch03-matrix-action.tex` L824 - '\(v\) & condensate scale; appears in the working conditional \(\Geff\) parameterization'
and in the front matter: `frontmatter/notation.tex` L14 - '\(v\) & condensate vacuum expectation value & Ch.~3 \\'.

So the guard `G3` in `gen_payload_353_r1.py` restricts `(1/v)⟨Φ^A{}_μ⟩` to ch03, the ch01 spine
(same display as L229, which already uses `v`), fig02 (L15 already uses `v`) and the notation table
(L14 defines `v`). ch01 L54 keeps the metric relation only; ch02 uses the units convention.
**The pre-existing non-definition of `v` in ch01 is disclosed as a residual, not corrected here**:
E2 adds a second use of a symbol the same display already uses at L229 rather than introducing a new
one, and adding a definition of `v` to ch01 would be a scope increase beyond this defect.

### 5. Index-alphabet constraint — why E3 is split in two

ch02 L40 forbids silent mixing, so no block may swap `\Phi^I{}_A` for `\Phi^{A}{}_\mu` without
saying the bases are identified. E3a adds that clause to ch02 L117; E3b carries the leg and the units
clause. Splitting keeps `\label{eq:composite-vierbein}` (ch02 L119) out of every edited block, so
`payload_kit`'s `new-label` guard stays armed instead of being satisfied vacuously — the
"generator join-guard self-test" vacuous-guard class, 4th occurrence recorded in memory.

**A first draft of this package was wrong here and was caught before shipping.** It would have
printed `\Phi^{A}{}_\mu` at ch02 L120 while L117 printed `\Phi^I{}_A`, with no identification clause
— replacing one violation of ch02 L40 with another. The split into E3a/E3b is the repair.

### 6. Why this is a wording correction and not a core-definition change

Test applied (the dispatch's rule): *does the correction merely make ch01, ch02 and ch03 consistent
with what ch04 already says, or does it change the core definition?*

It is the first. Concretely:
- The object it writes in (`eq:vev-is-frame`, ch04 L91) **already exists** and is **already** the
  book's live definition, used at 24 sites.
- The hypothesis it cites (`ass:nondeg`, ch04 L171) **already exists**, used at 42 sites.
- No `\label` is added or removed anywhere (guard `G1`: 0 labels in the old blocks, 0 in the new,
  with a positive control).
- No `definition`, `assumption`, `theorem`, status, priority or completion classification is added,
  removed or altered.
- The metric stays composite: `g_{\mu\nu}=\eta_{AB}e^A_\mu e^B_\nu` with `e^A_\mu` built from `Φ`.
  Nothing makes the metric or spacetime fundamental.
- The *core definition* — `def:composite-metric` (ch04 L156), `eq:g-from-e` (ch04 L161),
  `ass:nondeg` (ch04 L171) — is in ch04, which this package never opens for writing.

The test that *would* have made it a core change is "ch04 has not already established a live frame".
That does not hold: ch04 L88-L96 establishes it, and 24 sites use it. So the correction stays with
the researcher and does not route to the fundamentality agent.

**Precedent.** The identical defect was already fixed once, in `README.md`, on 2026-11-26, by the
same substitution, with no manuscript file touched:
- `README.md` L28 - 'index `I` and an emergent tangent-space index `A`. The vierbein, and through it the metric, is a composite formed in the frame-locking condensate vacu'
- `README.md` L31 - 'e^A_mu(x) = (1/v) < Phi^A_mu(x) >,        g_mu nu = eta_AB e^A_mu e^B_nu,'
- `reports/ledger.md` L2351 - 'reproduced the discarded Repair-I derivative prescription instead of Repair II e = (1/v) <Phi> per'

This package applies to the manuscript exactly the substitution the README already carries.

### 7. Why this is not a REJECTED or stalled route

The defect was recorded twice and never actioned in `chapters/`:
- the 2026-11-26 README audit (BLOCKING finding 2), which fixed the README and left the manuscript;
- the 2026-12-06 follow-up item "N7 stale gradient-vierbein definitions":
  `reports/ledger.md` L3840 - 'L409-411; N7 stale gradient-vierbein definitions; Problem G n-th-preceding-paragraph off-by-one (appH L4790-4800);'
  and `proposals/180-conserved-stress-and-problem-ref-housekeeping/review-r2.md` L66 - '- N7 stale gradient-vierbein definitions;'

Nothing in `reports/ledger.md` marks this correction REJECTED. The four KNOWN appH items in
`scratch/scan-3a/known-corrections.md` (KN vs Weyl symbol; composition reason; false unboundedness at
`k_1=0`; the superseded 351 review M4) all bear on `appH` only; none bears on ch01-ch04, figs or
front matter, so none constrains this package.

### 8. Residuals disclosed (not corrected here, with reasons)

| # | residual | why not corrected |
|---|---|---|
| R1 | `v` is used in ch01 (L229, and after E2 at L231) without being defined in ch01 | pre-existing; adding a definition is a scope increase beyond the confirmed defect. E2 reuses a symbol the same display already uses |
| R2 | ch01's spine (L227-L233) and fig02 (L15-L23) print the identification implicitly, with no restatement of the clause | ch01 L172-L173 states the locking in the same chapter; ch03 L274 states it; ch04 L96 states it at the definition. The spine is a schematic chain and already did this before the edit |
| R3 | ch03 L934-L935 - '\(\mathcal{G}_{\mu\nu}(\langle\hat X\rangle)\). After that chapter,' / 'geometry is an output of the action written here.' | ch03's existing rhetorical claim; unchanged by this defect; judging it is a separate call outside the confirmed defect |
| R4 | ch03's bridge does not mention the promotion of the constant vacuum to a spacetime-dependent configuration | "posits" (E7) carries ch04's own qualifier at L25 and L395, and ch03 L277-L278 already frames the vacuum as an assumption recorded by the book |
| R5 | ch01 has pre-existing hard-coded chapter numbers on 15 lines (L146, L154, L174, L182, L201, L206, L211, L223, L271, L344, L345, L377, L385, L391, L396); the new text uses `\ref` | pre-existing style drift; the edits reduce hard-coding in the sentences they touch and do not add any |
| R6 | ch02 L573-L575 and L585 need no change | both stay accurate after the edits; `eq:composite-vierbein` keeps its label and both of its references |
| R7 | `eq:vierbein-next`, `eq:composite-metric`, `fig:spine`, `eq:higgs-frame` remain defined and unreferenced | pre-existing; adding cross-references is a scope increase. Recorded because pass 5 correctly observed that the unreferenced label is why the false attribution was never caught |
| R8 | the polar decomposition writes `\Phi^{IA}` (ch04 L62-L63, ch05 L33-L34, ch05 L47-L50, ch10 L202) while ch01 L49, ch02 L117 and ch03 L924 write `\Phi^I{}_A` | a different **equation**, not a different field: ch04 derives its L42 (`\langle\partial_\mu\Phi^{IA}\rangle=0`) from its L37 (`\langle\Phi^I{}_A\rangle=v\,\delta^I{}_A`), so ch04 itself treats the two writings as the same condensate with the tangent index placed differently; the sites listed carry the polar decomposition `eq:polar` and its expansions, not the vierbein prescription; pre-existing; unexamined; outside the confirmed defect |
| R9 | the E3a PDF probe is shortened | measured pdftotext artefact, evidenced in `out-r1-cert-diag.txt`; the clause is correct in the PDF and in the spliced source |
| R10 | `scripts/payload_kit.py`'s `compile_cert(..., keep=False)` leaves the top-level scratch directory behind. It removes only the two subdirectories D and G that it creates under its `scratch` argument (L350-L351, locators) - `scripts/payload_kit.py` L419 - '_rm(D); _rm(G)' - and then reports `scripts/payload_kit.py` L420 - 'not os.path.exists(D) and not os.path.exists(G)'. The `scratch` argument itself is never removed. Measured twice by running step 4 and listing `%TEMP%`: a passing certificate prints `scratch trees removed: True` and leaves `namcg353-cert-r1` present with 0 entries and 0 bytes. The report is true about D and G and misleading about the scratch root | shared, author-approved tooling, and the proposal-only rule forbids editing it here. Not corrected. Recorded with the exact lines so the one-line fix (remove `scratch` too, or report the root separately) can be made where it belongs. Until then every run of step 4 leaves an empty directory that has to be removed by hand, and the cleanup claim under "Capped or dropped runs" depends on that hand step |

Evidence for R8's corrected reason. ch04's own step from the constant vacuum to the
derivative is the whole of the point: L42 is derived from L37, so the two index
placements are one field in two equations, not two fields.

- `chapters/ch04-vierbein-emergence.tex` L37 - '\langle\Phi^I{}_A\rangle=v\,\delta^I{}_A.'
- `chapters/ch04-vierbein-emergence.tex` L42 - '\langle\partial_\mu\Phi^{IA}\rangle=0.'
- `chapters/ch04-vierbein-emergence.tex` L62 - '\label{eq:polar}'
- `chapters/ch04-vierbein-emergence.tex` L63 - '\Phi^{IA}(x)=\bigl(v+\sigma(x)\bigr)\,\Lambda^A{}_I(x),'
- `chapters/ch05-lorentz-decomposition.tex` L31 - 'Start from the polar field~\eqref{eq:polar},'
- `chapters/ch05-lorentz-decomposition.tex` L33 - '\label{eq:polar-again}'
- `chapters/ch05-lorentz-decomposition.tex` L34 - '\Phi^{IA}(x)=\bigl(v+\sigma(x)\bigr)\,\Lambda^A{}_I(x),'
- `chapters/ch05-lorentz-decomposition.tex` L47 - '\label{eq:delta-Phi}'
- `chapters/ch05-lorentz-decomposition.tex` L50 - '+\delta\Phi^{IA},'
- `chapters/ch10-lorentz-locking.tex` L202 - 'gauge \(\Phi^{IA}=(v+\sigma)\delta^{IA}\) plus tensor and vector'
- `chapters/ch01-geometrogenesis.tex` L49 - 'matrix-valued order parameter \(\Phi^I{}_A(x)\) carrying an internal'
- `chapters/ch02-preliminaries.tex` L117 - '\(\Phi^I{}_A\) is fundamental. After condensation one defines'
- `chapters/ch03-matrix-action.tex` L924 - '\(\langle\Phi^I{}_A\rangle=v\delta^I{}_A\), and the coordinate algebra'

ch04 states no global raise/lower convention for `\Phi` before L42 - the only mention of an index being raised in the chapter, L252, is about `\Theta` and the auxiliary metric - so the claim above is about what ch04's own step does, not about a convention the manuscript states. That limits the correction to the reason and leaves the disposition alone: these sites carry `eq:polar` and its expansions, which is a different equation from the vierbein prescription, and nothing in this package edits them.


---

## Claim classification

| claim | class |
|---|---|
| The leg `\partial_\mu\Phi^{IA}` occurs on exactly 11 lines in `chapters/`+`figs/`+`frontmatter/`: 7 outside ch04, 4 inside | **established** (byte scan; re-asserted by `verify_353_r1.py` §6a) |
| ch04 abandons the prescription deliberately and gives `eq:vev-is-frame` as the live definition | **established** (ch04 L31-L56, L80-L110, L116-L137, L139-L150, L392-L400) |
| `eq:vev-is-frame` is the book's live frame (24 use sites) and `eq:naive-vierbein` has 2, both inside ch04 | **established** (label census; totals re-asserted by `verify_353_r1.py` section (3)) |
| The per-file breakdown of those use sites - 24 = appH 16 + ch04 3 + ch09 2 + ch10 2 + ch16 1; 17 = appH 12 + ch04 3 + ch03 1 + ch06 1; 8 = ch04 4 + ch17 2 + appH 1 + ch09 1; 42 = appH 24 + ch04 7 + ch17 6 + ch10 2 + ch16 2 + ch07 1 - and in particular that ch17 carries no reference to `eq:vev-is-frame` or `eq:g-from-e` | **established** (measured by `census_353_r2.py` section (2) over 34 pinned files; section (3) macro-form completeness with 0 unclassified; section (4) 0 commented sites; section (5) agreement with the review figures; section (6) 4 controls). Round 1 asserted this column without measuring it: F1 |
| ch04 types the prescription as a three-index object and says of it that it is not a vierbein | **established** (ch04 L47, L119, L122, L131-L133; the zero-tensor step at ch04 L44-L51). Round 1 wrote "cannot be typed at all"; F3 corrected the overstatement. The non-separability determination is unchanged |
| `\Phi^{IA}` and `\Phi^I{}_A` are the same condensate field written with the tangent index in different places | **established in the manuscript as ch04 uses it** (ch04 derives L42 from L37). ch04 states no global raise/lower convention for `\Phi` before L42, so this is a claim about ch04's own step, not about a stated convention. Round 1 called them different objects: F2 corrected that |
| Claim B and Claims I/J are one root defect in two aspects, and the aspects are not separable | **established** (argument in "Result"; no edit removes one aspect without leaving the other) |
| No Lorentz-equivariant linear contraction of `∂_μΛ` yields a vierbein fluctuation | **established in the manuscript as recorded** (ch04 L104-L107; appH `sec:status-C` L8173, L8367). This package does **not** re-derive it; it relies on the ledger record |
| The seven outside-ch04 sites are false as written | **established** (each contradicted by ch04 L88-L96 and, at sites 3 and 5, by ch02 L40 / ch03 L274) |
| `frontmatter/notation.tex` L18 sets the book's default meaning of `e^A_\mu` to the abandoned prescription | **established** (L34-L36 + L18 + L19) |
| Pass 5's site count (three) is incomplete; two sites were missed because its grep was scoped to `chapters/` | **established** (repo-wide scan; pass 5's own L492-L493 states the scope) |
| The replacement text is ch04's own expression, not new mathematics | **established** (ch04 L94 verbatim; ch04 L96 for the clause) |
| Omitting `1/v` denotes units `v=1` | **established as a convention the manuscript states** (ch04 L134-L136). It is a convention, not a derived normalisation |
| The correction is a wording correction, not a core-definition change | **established** by the test in §6 (no label, definition, assumption or status changed; ch04 untouched) |
| `v` is undefined in ch01 and in ch02 before L120 | **established** (bare-`v` scan; `condensate scale` occurs only in ch03) |
| The README carries the same substitution, fixed 2026-11-26, with no manuscript file touched | **established** (README L28, L31; ledger L2351) |
| The package compiles with no new margin breach | **established by measurement** (cert: Overfull total 1, 0 above 2pt, max 0.245pt) |
| Correcting these sites advances the derivation of Assumption `ass:dictionary` (Problem A) or discharges Problem C | **NOT claimed.** No such claim is made or implied |
| The promotion of the vacuum to a spacetime-dependent configuration | **unresolved** in the manuscript (ch04 L395-L397 "no such profile is derived"); untouched here |
| A corrected Repair I frame | **unresolved** (ch04 L148-L149: needs additional background tensors or an independent coframe, part of Problem C) |

No citation in this package is drawn from outside the repository. No literature source is cited, so
none needed verification.

---

## Proposed changes

All eleven edits are **in-place replacements** applied with `scripts/payload_kit.replace_once`, which
asserts the old block occurs exactly once and recomputes the byte accounting. No block contains a
`\label`. Nothing is inserted as a new paragraph and nothing is deleted. The spliced POST files are
shipped in this folder and byte-pinned.

Byte accounting (measured, from `out-r1-gen.txt`):

| file | PRE | POST | Δ | sha1 POST |
|---|---|---|---|---|
| `chapters/ch01-geometrogenesis.tex` | 17268 B / 398 CRLF | 17326 B / 400 CRLF | +58 | `57aa90e9bd3992e484af891b3fa8a9a20038c758` |
| `chapters/ch02-preliminaries.tex` | 23859 B / 585 CRLF | 24011 B / 589 CRLF | +152 | `f7e4385476e5fcd4701df81ef1742b2dc99d5421` |
| `chapters/ch03-matrix-action.tex` | 38966 B / 934 CRLF | 38976 B / 934 CRLF | +10 | `814c74e6e990aee0be262c9b3903727653dad1de` |
| `figs/fig02-derivation-spine.tex` | 1226 B / 41 CRLF | 1221 B / 41 CRLF | −5 | `dfb8c2f2b3148a53353597de71a96fd38a7d4cdc` |
| `frontmatter/notation.tex` | 1681 B / 35 CRLF | 1679 B / 35 CRLF | −2 | `731c5cf8e0bf8b05327d46b22f2cc600af006760` |
| **total** | | | **+213** | |
| `chapters/ch04-vierbein-emergence.tex` | 19928 B | 19928 B | **0 — untouched** | `8900666d5e0f35f59fab493ae64da8e7884b6f11` (re-pinned) |

### `chapters/ch01-geometrogenesis.tex`

**E1.** Anchor: the `equation` environment inside the paragraph beginning
`chapters/ch01-geometrogenesis.tex` L51 - '\(A\in\{0,1,2,3\}\). The metric is a composite,'.
First original sentence kept: L51. Last original line kept: L52 `\begin{equation}` and L53
`  \label{eq:composite-metric}`. Replaced: L54-L56.

```latex
% OLD (L54-L56)
  e^A_\mu(x)\equiv\langle\partial_\mu\Phi^{IA}(x)\rangle,\qquad
  g_{\mu\nu}(x)=\eta_{AB}\,e^A_\mu(x)\,e^B_\nu(x).
\end{equation}

% NEW
  g_{\mu\nu}(x)=\eta_{AB}\,e^A_\mu(x)\,e^B_\nu(x),
\end{equation}
built from a non-degenerate condensate frame \(e^A_\mu\)
(Chapter~\ref{ch:vierbein-emergence},
Assumption~\ref{ass:nondeg}).
```

Kept: the label `eq:composite-metric`, the metric relation, and the sentence at L51. `v` is not used
(here it is undefined; residual R1). The frame is now attributed to the chapter that defines it.
Labels referenced and verified to exist: `ch:vierbein-emergence` (ch04 L2), `ass:nondeg` (ch04 L171).

**E2.** Anchor: inside the `eq:spine` display, the line following
`chapters/ch01-geometrogenesis.tex` L229 - '\langle\Phi\rangle=v\,\delta^I{}_A'. Replaced: L231 only.
Kept: L223-L230 and L232-L243, and the label `eq:spine` (L225).

```latex
% OLD (L231, four leading spaces)
    e^A_\mu=\langle\partial_\mu\Phi^{IA}\rangle \\

% NEW
    e^A_\mu=\langle\Phi^{A}{}_\mu\rangle/v \\
```

**E3a.** Anchor: `chapters/ch02-preliminaries.tex` L117. Replaced: L117 only. Kept: L115-L116 and
L118-L124.

```latex
% OLD (L117)
\(\Phi^I{}_A\) is fundamental. After condensation one defines

% NEW
\(\Phi^I{}_A\) is fundamental. After condensation, with the internal
and tangent bases identified, one defines
```

The clause is ch04's own (L96 - 'after the internal and tangent bases have been identified.') and is
supported by ch03 L274. It is required by ch02's own L40 rule.

**E3b.** Anchor: the `eq:composite-vierbein` display. First original line kept: L119
`  \label{eq:composite-vierbein}`. Replaced: L120-L122. Kept: L123-L124 (rewritten by E4).

```latex
% OLD (L120-L122)
  e^A_\mu(x)\equiv\langle\partial_\mu\Phi^{IA}(x)\rangle
\end{equation}
and only then reconstructs \(g_{\mu\nu}\) by~\eqref{eq:vierbein-def}.

% NEW
  e^A_\mu(x)\equiv\langle\Phi^{A}{}_\mu(x)\rangle
\end{equation}
and only then reconstructs \(g_{\mu\nu}\) by~\eqref{eq:vierbein-def},
in units in which the condensate scale is one.
```

The units clause is the convention ch04 L136 sanctions; `v` is not used (undefined in ch02; R1).
`eq:vierbein-def` (ch02 L82) keeps its single reference.

**E4.** Anchor: `chapters/ch02-preliminaries.tex` L123-L124. Replaced: both lines. Kept: L122's
ending (as rewritten by E3b) and L125 onward.

```latex
% OLD (L123-L124)
Equation~\eqref{eq:composite-vierbein} is not justified in this
chapter. It is the definition that Chapter~4 must earn.

% NEW
Equation~\eqref{eq:composite-vierbein} is not justified in this
chapter. Chapter~\ref{ch:vierbein-emergence} supplies the
normalization and the non-degeneracy hypothesis
(Assumption~\ref{ass:nondeg}).
```

This is the fix for aspect 2 (B(ii)): the forward pointer no longer promises a definition that
ch04 disowns. "is not justified in this chapter" is kept and remains true — ch02 does not justify
it; ch04 does.

**E5.** Anchor: `chapters/ch02-preliminaries.tex` L133, inside the degrees-of-freedom paragraph
begun at L131 - 'remove four, and six remain, matching the metric. When the vierbein is'.
Replaced: L133 only. Kept: L126-L132 and L134-L135.

```latex
% OLD (L133)
expectation values of derivatives of \(\Phi\). Gauge redundancies of

% NEW
expectation values of \(\Phi\). Gauge redundancies of
```

Required by the correction: with the live frame the sixteen numbers are expectation values of `Φ`,
not of its derivative. The counting arithmetic (six components) is unaffected, as pass 5 recorded at
its L202.

**E6.** Anchor: the exercise item at `chapters/ch02-preliminaries.tex` L544
- '\item \textbf{Composite-frame warning.}'. Replaced: L545 only. Kept: L544 and L546-L550,
including "(The answer is Chapter~10; write the question cleanly now.)".

```latex
% OLD (L545, four leading spaces)
    Suppose \(e^A_\mu=\langle\partial_\mu\Phi^{IA}\rangle\) and

% NEW
    Suppose \(e^A_\mu=\langle\Phi^{A}{}_\mu\rangle\) and
```

The exercise stays answerable and becomes coherent with the chapter it points to: ch10 L186 and
L385 both work with `e^A_\mu=\Phi^A{}_\mu/v`.

### `chapters/ch03-matrix-action.tex`

**E7.** Anchor: `chapters/ch03-matrix-action.tex` L925-L926, inside the section
`sec:ch3-bridge` headed at L920 - '\section{Bridge to Chapter~4}'. Replaced: L925-L926. Kept:
L923-L924 and L927 onward.

```latex
% OLD (L925-L926)
supplies a cutoff. Nothing yet is a metric. Chapter~4 defines the
emergent vierbein as the condensate gradient

% NEW
supplies a cutoff. Nothing yet is a metric. Chapter~4 posits the
emergent vierbein as the normalized condensate vacuum
```

"posits" is ch04's own word (L25 - 'turns that vacuum into geometry conditionally: it posits the Repair~II';
L395 - 'is addressed only by positing, in Repair~II, a spacetime-dependent'), and it matches ch03's
own framing at L277-L278 - 'The source notes assume that a vacuum of the form~\eqref{eq:VEV}' /
'exists. This book records that as an assumption.'

**E8.** Anchor: the `eq:vierbein-next` display. First original line kept: L928
`  \label{eq:vierbein-next}`. Replaced: L929 only. Kept: L927, L930-L935.

```latex
% OLD (L929, two leading spaces)
  e^A_\mu(x)\equiv\langle\partial_\mu\Phi^{IA}(x)\rangle,

% NEW
  e^A_\mu(x)\equiv\frac1v\,\langle\Phi^{A}{}_\mu(x)\rangle,
```

`v` is in scope here (ch03 L270-L271 `eq:VEV`; glossary L824). The expression is ch04 L94 verbatim
apart from the `(x)` placement, which ch04 L94 also carries.

### `figs/fig02-derivation-spine.tex`

**E9.** Anchor: the node line at L17, inside the `tikzpicture` begun at L1 and input by
`chapters/ch01-geometrogenesis.tex` L247 - '\input{figs/fig02-derivation-spine.tex}'. Replaced: L17
only. Kept: L15 - '    {$\langle\Phi\rangle=v\delta^I{}_A$};' (which puts `v` in scope) and L23
- '{$g_{\mu\nu}=\eta_{AB}e^A_\mu e^B_\nu$};' (already correct).

```latex
% OLD (L17, four leading spaces)
    {$e^A_\mu=\langle\partial_\mu\Phi^{IA}\rangle$};

% NEW
    {$e^A_\mu=\langle\Phi^{A}{}_\mu\rangle/v$};
```

The file uses `$...$` rather than `\(...\)`; the replacement keeps that convention. The caption at
ch01 L248 and the reference at fig02 L41 are unchanged.

### `frontmatter/notation.tex`

**E10.** Anchor: the `e^A_\mu` row of the notation `tabular`, L18, between L17 (kept) and L19
(kept). Replaced: L18 only. Kept: the whole table structure, the `Symbol & Meaning & Introduced`
header (L11), the `v` row (L14), the `g_{\mu\nu}` row (L19), and the closing paragraph L34-L36.

```latex
% OLD (L18)
\(e^A_\mu\) & emergent vierbein \(\langle\partial_\mu\Phi^{IA}\rangle\) & Ch.~4 \\

% NEW
\(e^A_\mu\) & emergent vierbein \((1/v)\langle\Phi^{A}{}_\mu\rangle\) & Ch.~4 \\
```

"Ch.~4" stays correct: ch04 L91 defines the frame. `v` is defined two rows above (L14). The row keeps
two ampersands and one row terminator (guard `G5`). The parenthetical goes from 39 to 37 source
characters; the rendered width is checked by the certificate's Overfull scan, which reports 0 boxes
above 2pt.

### Stale passages elsewhere

None. Every other occurrence of the leg is inside ch04 (sites 8-11) and is ch04's obstruction and
refutation record; deleting or rewriting any of them would erase the evidence that makes this
correction necessary, and would change ch04's mathematics. ch02 L573-L575 and L585 stay accurate as
written (R6). `README.md` was fixed on 2026-11-26 and needs no change.

---

## Verification scripts

All in `proposals/353-composite-metric-definition-coherence/`. Final sha1 of each shipped
script:

| file | bytes | sha1 |
|---|---|---|
| `gen_payload_353_r1.py` | 13332 | `e868f3eacfddadb05b47c864b1597b57ab62f942` |
| `verify_353_r1.py` | 32800 | `3dd99f81e026b2b635253f850223e6f760b0fb80` |
| `cert_353_r1.py` | 4359 | `cf78755f25eeeaac1f71775f898e817cfc93bdaf` |
| `audit_353_r1.py` | 7020 | `8b327d1f0003758770978e7462175705e6a310ca` |
| `diag_353_r1_probe.py` | 4447 | `d871efdc6807152d7cf52b5c16382d897a29c7de` |
| `apply_353_r1_fixes.py` | 6111 | `244617727a15a6948793c34fe7fbe1810d4699a0` |
| `patch_353_r1.py` ... `patchN_353_r1.py`, `diag_353_f1.py` | spent | spent |
| `tworun_353_r1.py` | measured in step 0 | `see out-r1-final-pins.txt` |
| `pins_353_r1.py` | not pinned | `see out-r1-final-pins.txt` - pinning it is a regress |
| `out-r1-gen.txt`, `out-r1-verify.txt`, `out-r1-cert.txt`, `out-r1-cert-diag.txt`,
`out-r1-audit.txt`, `out-r1-tworun.txt` | not pinned | not pinned - see the note below |
| `out-r1-final-pins.txt` | regenerated last | cannot contain its own hash |
| five `*.spliced.tex` | — | see the POST table above |
| `census_353_r2.py` | 16591 | `4827530a36936d663c484fc49d4cb816acf0e6bb` |
| `audit_353_r2.py` | 15521 | `03c096037d3841e62ec03406368c639e2364ca82` |
| `patch_353_r2.py`, `patch_353_r2b.py`, `patch_353_r2c.py`, `patch_353_r2d.py`, `patch_353_r2e.py` | spent | spent |
| `pins_353_r2.py` | not pinned | `see out-r2-final-pins.txt` - pinning it is a regress |
| `out-r2-census.txt`, `out-r2-patch.txt`, `out-r2-verify.txt`, `out-r2-audit.txt`, `out-r2-audit-r1.txt`, `out-r2-cert.txt` | not pinned | not pinned - the `run_capped` footer is a clock reading (see below) |
| `out-r2-final-pins.txt` | regenerated last | cannot contain its own hash |

The run captures listed in the table above are deliberately NOT pinned by byte count or
sha1, and `tworun_353_r1.py` is the measurement that decision rests on. Each capture ends with a
`run_capped: rc=0 wall=<t>s` footer printed by `scripts/run_capped.py`, and that value is a
clock reading. Over N=8 back-to-back runs of `audit_353_r1.py` through the wrapper, the values
recorded in the shipped `out-r1-tworun.txt`: the audit's own output, run directly, is
byte-identical every time (989 B, sha1 `3970e626...`); the footer-stripped wrapped output
equals those bytes exactly on all eight runs; one `AUDIT-353 PASS` line is common to all eight
and to the direct runs; and every differing line across all pairs is a footer line. Yet the
wrapped captures take **two** distinct sha1 values, `9e79498d...` and `d55f95e9...`, because
the footer width differed between runs of that batch. Same checked content, two hashes. A pin
on a wrapped capture is therefore not a re-runnable invariant, and a gatekeeper who re-ran the
pack would see a mismatch that means nothing. Those hashes, the footer widths and the split
between them are readings from one batch, not invariants: a re-run can split them differently,
and may print a single footer width, in which case the wrapped captures would collapse to one
hash while the pin stayed no safer. What a re-run must reproduce is the three `(a)`, `(b)`,
`(c)` lines and the `TWORUN-353 PASS` line, and those are the only values step 0 of the
reproduction pack quotes.

One correction is recorded because it is the reason the test measures rather than asserts. An
earlier draft required two wrapped runs to differ. They do not always: two consecutive runs
sometimes print the same footer width, and an earlier pair of this package's own runs did.
A test whose outcome depends on clock granularity is not a test. The invariants to re-check are
the final lines quoted in the reproduction pack (`GEN-353 OK`, the `RESULT: ALL PASS - ...`
line, `CERT-353 PASS`, `AUDIT-353 PASS - ...`); `out-r1-final-pins.txt` records the byte count
and sha1 of the copies shipped here.

That file is regenerated by `pins_353_r1.py`, which must be run LAST, after every other edit to
the folder, because it cannot contain its own hash. Before writing it runs a drift check on
`proposal-r1.md` and refuses to certify a proposal that has drifted from the reproduction pack.
The check is scoped to the two places a stale number would actually do damage: every fenced
expected-output block (the script prints how many; none may contain a stale count), and four
positive invariants that must be present - `175/175 citations OK`, `175/175 exact substring
matches`, `86 shorthand tokens covered`, `175 (path, line) pairs`. It also asserts that all
thirteen mandated section markers are present exactly once and in order.

The scoping is itself a correction. The first version of the drift check banned those substrings
anywhere in the file, and it fired on this proposal's own explanation of the ban: the note here
and the step-0 text have to quote the stale strings in order to say they must not appear as
invariants. A guard that fires on its own documentation cannot be satisfied by any correct
proposal, which is vacuity in the opposite direction from the usual kind, so it was resscoped
rather than loosened. The positive-invariant half is what makes the check bite: a proposal that
had regressed to the 165-citation pack would no longer carry a stale count inside a fenced
block, but would fail the `175/175 citations OK` requirement.

The pins run itself is deliberately NOT captured to a file. An earlier attempt redirected it to
`out-r1-pins.txt`, and the shell creates a redirect target before the script starts, so the
enumeration inside `pins_353_r1.py` saw that file at 0 bytes and recorded its sha1 - the sha1 of
the empty string, `da39a3ee...` - in the very file that was about to be filled. A self-reference
cannot be closed by pinning; it is closed by not creating the artifact. `out-r1-final-pins.txt`
is the record, and it excludes itself.

Every one-shot script in this folder named `patch*_353_r1.py`, together with `diag_353_f1.py`,
is SPENT. Each asserts that its anchor matches exactly once, so re-running any of them now
fails by design. They are kept as the audit trail of what changed in this round and why:

- `patch_353_r1.py` — three in-place corrections to this proposal (the pass-5 grep-scope line
  attribution, a duplicated sentence that its first correction absorbed, and the R5
  hard-coded-line count, which is fifteen lines not six).
- `patch2_353_r1.py` — dropped a pseudo-rendered unicode prefix from two citation lines and
  self-checked that each cleaned quote is an exact substring of `frontmatter/notation.tex`
  before writing.
- `patch3_353_r1.py` — repaired a corruption introduced by shell quoting, not by a script:
  a `python -c` argument passed in double quotes containing unescaped backticks made bash run a
  backticked filename as a command substitution, so one anchor lost its leading token and the
  replacement duplicated it. This was caught by grep, not by any script's assertion.
- `patch4_353_r1.py` — rewrote two malformed multi-line citations in "Remaining open step"
  into the mandated single-line form, with quote self-checks.
- `patch5_353_r1.py`, `patch6_353_r1.py`, `patch7_353_r1.py` — three successive attempts at fix
  F1 (the `frontmatter/notation.tex` L14 citation). All three failed their own exactly-once
  assertion: the first anchor omitted the closing backtick of the code span, the second inserted
  one where the live line actually carries an apostrophe closing a pseudo-rendered quote.
  `diag_353_f1.py` is the byte-level first-divergence dump that diagnosed this. The chain was
  then abandoned rather than patched a fourth time.
- `apply_353_r1_fixes.py` — supersedes patch5/6/7. It does F1 *structurally*: locate the live
  line by its `L14 - ` marker, split at the TeX-source marker, extract the span, assert the span
  equals the live line, and rebuild from the extracted bytes instead of a retyped string. It
  also carries F2 (ten added citations, `EXPECTED_CITATIONS` 165 -> 175) and F3 (audit reword
  plus its meta-control). It printed `APPLY-353-FIXES OK`.
- `patch8_353_r1.py` — reworded the audit summary line, which had read "154 controls fired";
  the correct outcome is that every control fails and the spurious-pass count is 0. The count
  itself is two per citation and has moved; the audit prints it, so it is not repeated here.
- `patch9_353_r1.py` — the bookkeeping resync this section needed after F2 and after the audit
  was added: five stale citation counts, the shipped-file table, the spent-script note, a new
  reproduction-pack step for the audit, a "Citation convention" subsection, and the
  revised-in-place note.
- `patch10_353_r1.py` — resynced the shorthand-token count quoted in three places from 85 to
  86, because patch9's new step-3 text quotes the audit's pass-(D) line and so contributes one
  more shorthand token. That token is covered by `CITES`, so coverage is unaffected.
- `patch11_353_r1.py` — replaced the audit capture hash in the table and made the spent-script
  wording count-aware. Its final post-check assertion was mis-specified: it expected two
  occurrences of its own filename and the file contains three (the table row, the spent-list
  intro, and its own bullet). The assertion fired after `write_bytes`, so patch11's edits are
  intact and only its exit code was wrong (rc=1). The spent script is left as it ran; the
  discrepancy is recorded here rather than corrected in place.
- `patch12_353_r1.py` — removed the capture pins from the table and added the N=8 measurement
  that justifies it (Y1), made the spent-script wording count-free (Y2), recorded the patch11
  assertion defect (Y3), and added `tworun_353_r1.py` plus a reproduction-pack step 0 for it
  (Y4). Its own first draft asserted that two wrapped runs MUST differ; `tworun_353_r1.py`
  falsified that (five of eight runs printed the same footer width), so the test measures and
  asserts only the invariants.
- `patch13_353_r1.py` — named `pins_353_r1.py` in the table, described how the pins file is
  regenerated, and recorded patch12 and patch13 here. Both of its substantive edits were wrong
  and were corrected by patch14: it pinned the pins generator at a hash that its own next
  revision invalidated, and it described the drift check as a whole-file ban after the check had
  been resscoped.
- `patch14_353_r1.py` — made the pins row pin-free and replaced the false description of the
  drift check with what the script does, including why the first version was vacuous.
- `patch15_353_r1.py` — records the pins-capture self-reference and why the pins
  run is left uncaptured, tightens "the six captures" to the six named in the table, and
  completes the spent-script list.
- `patch16_353_r1.py` — added five rows to "Capped or dropped runs" (the tworun
  first draft at rc=1, the two pins runs at rc=1, the dropped `out-r1-pins.txt`, and
  patch11's rc=1) and made reproduction-pack step 5 quote all five printed lines, including
  `scratch removed: False`.
- `patch17_353_r1.py` — recorded residual R10, the `compile_cert` scratch-root leak
  in `scripts/payload_kit.py`, with two mandated-form citations into the kit; corrected an
  overclaim about what that leak does; and resynced the citation and control counts
  77 -> 79 and 154 -> 158 after those two citations were added.
- `patch18_353_r1.py` — added the gatekeeper-facing bullet recording that two
  citations point into shared tooling and that R10 proposes changing it. Its first attempt
  matched zero anchors because it assumed four-space indentation where the live file carries
  two; both the anchor and the replacement were re-specified and re-applied.
- `patch19_353_r1.py` — replaced the audit and wrapped-capture hashes quoted in the
  unpinned-captures note with the values in the shipped `out-r1-tworun.txt`, and stated that
  those values are clock readings rather than invariants; removed patch15's stale "this patch"
  self-reference; completed the spent-script list through patch18; and made the spent-script
  count count-free. A byte-count check could not have caught AA1: 77 -> 79 and 154 -> 158 are
  same-width substitutions, so the capture stayed at 1017 bytes while its sha1 moved.
- `patch20_353_r1.py` — removed a footer split that patch19 had just quoted. The
  split is a reading from one batch: re-running `tworun_353_r1.py` after patch19 gave the same
  two sha1 values under a different split, so the number patch19 wrote was stale within the
  same round. The note now claims only what is batch-independent, and names the single-width
  case that reproduction-pack step 0 already warns about. Quoting a clock reading is the same
  error at one level up, which is why the fix deletes the number instead of updating it.

Two lessons are recorded because they are why this folder carries so many spent scripts. First, a
citation whose text contains backticks or a pseudo-rendered quote must be patched by extracting
the live bytes, never by retyping them. Second, shell quoting is a live source of silent
corruption: every edit to this proposal is now made by a script file run with `python -I`, and
every such edit is re-checked by `audit_353_r1.py` before the round is closed.

`out-r1-final-pins.txt` records the final byte count and sha1 of every file in this folder,
including the spent scripts. It is regenerated last, so it cannot contain its own hash.

### Citation convention

Three densities of citation appear in this package and the audit distinguishes them, so that a
gatekeeper reading a bare `chNN L<n>` knows what has and has not been tested.

- **Full citation** (the mandated form): a path, then `L<number>`, then a dash, then the
  verbatim text in single quotes. The quoted text is an exact substring of that line after
  splitting the file on CRLF. This proposal carries 144 of them; `audit_353_r2.py`
  re-parses and re-tests all of them against the live bytes, and runs two controls per
  citation (line+1 and a one-character corruption) that must all fail. Both counts move by
  two per citation added, so they are resynced whenever a citation is added; the audit
  prints all of them. Round 1 carried 79, audited by `audit_353_r1.py`; round 2 adds 65,
  every one generated from the live manuscript bytes by `patch_353_r2.py` rather than
  typed, which is the discipline the round-1 shell-quoting incident taught.
- **Verification-pack citation**: `verify_353_r1.py` holds a `CITES` list of 175
  (path, line, text) triples. These are the manuscript lines the eleven *edits* depend on,
  including lines this proposal never quotes. The audit requires every shorthand token to be
  covered by one of the two sets.
- **Shorthand**: `chNN L<n>` in running text, resolved through the audit's `ALIAS` table.
  101 tokens, 0 uncovered. `ALIAS` gained ch06 and ch07 in round 2, because F1's
  corrected column names a line in each of them for the first time.
- **Locators, not citations**: the read-range lists under "Source reading" and the line ranges
  in the POST table name a place to read. They carry no quoted text and are not tested by
  either script.

Every number in this proposal is either quoted from a cited line or measured by a script in this
folder. No number is unsourced.

Round 1 breached that in one place and the gatekeeper's F1 found it: the section 1(f)
per-file column was neither quoted nor measured, while the five totals beside it were. It
is measured now, by `census_353_r2.py`, whose capture is `out-r2-census.txt`; section (5)
of that script also compares the measured column against the review's figures, names the
review line each figure came from, and prints the agreement. The totals were already
sourced from `verify_353_r1.py` section (3) and are unchanged. Every other number in this
proposal is either a byte count or a sha1 read off a file by a script in this folder, or a
line quoted from the manuscript.

### Reproduction pack

Run from the repository root, in this order. Every command carries an explicit cap.

**0. Capture-reproducibility measurement** (optional; about 3 s; justifies the unpinned
captures). Runs `audit_353_r1.py` directly twice and through `scripts/run_capped.py` eight
times, then reports which bytes are invariant and which are not.

```
python -I scripts/run_capped.py --timeout 280 -- python -I proposals/353-composite-metric-definition-coherence/tworun_353_r1.py
```

Expected invariant output (exit 0):
```
  (a) footer-stripped == direct output, on every run: True
  (b) all differing lines are run_capped footers: True
  (c) one identical AUDIT-353 PASS line across all 8 wrapped runs and the direct run: True
TWORUN-353 PASS
```
The `MEASURE:` line reports the number of distinct footer strings and distinct sha1 values;
two distinct sha1 values over eight runs is the expected outcome and is the evidence for the
note under the shipped-file table. A single distinct sha1 would mean this batch happened to
print one footer width, not that the pin is safe - the script says so explicitly in that case.

**1. Generator** — applies the eleven edits in memory, runs the kit guards and their controls,
writes the five spliced files.

```
python -I proposals/353-composite-metric-definition-coherence/gen_payload_353_r1.py
```

Expected invariant output (exit 0):
```
payload guards: CLEAN
CTRL-FIRED   (x19, one per kit guard)
GEN-353 G1 label-neutrality OK (0 labels in old, 0 in new; control fired)
GEN-353 G2 escape-guard teeth OK (clean CLEAN; corrupted -> ['orphan-name'])
GEN-353 G3 symbol-scope OK (v only in ch03, ch01 spine, fig02, notation)
GEN-353 G4 no-regression OK (abandoned leg absent; E3a carries the clause)
GEN-353 G5 notation-row shape OK (2 ampersands, 1 row terminator, content kept)
residual abandoned-leg sites in the spliced files: 0 []
GEN-353 OK
```
Byte invariants: the five `POST` lines match the POST table above exactly; `naive-leg 0` on all five;
`ch04  untouched and re-pinned, sha1 8900666d5e0f`.

**2. Verification pack** — read-only; pins, citations, label census, site census, edit landing.

```
python -I proposals/353-composite-metric-definition-coherence/verify_353_r1.py
```

Expected invariant output (exit 0), final line verbatim:
```
RESULT: ALL PASS - 175/175 citations OK, 4 citation controls fired, 9 PRE pins verified, 5 POST pins verified, 11 edits landed, 18 labels resolved, site census 11 (7 out + 4 in ch04)
```
Intermediate invariants that must hold: `parsed 175 citations: 175 OK, 0 BAD`; all four `CTRL-OK`
lines; `occurs on 11 lines: 7 outside ch04, 4 inside ch04`; every one of the 18 labels `defined 1`;
`residual sites: 0 []`.

What each of the 175 citations is: an exact substring test at the claimed line, after splitting the
file on CRLF. A citation that does not match byte-for-byte fails the run. Four deliberately wrong
citations must **not** match — including, as a two-directional control, the *new* notation-table text
at `frontmatter/notation.tex` L18, which must be absent from the PRE file.

**2b. Independent label census** - the measurement behind the corrected section 1(f)
table. Read-only over the manuscript; writes nothing. Run it after step 2 and before
step 3, because `audit_353_r2.py` pass (E) compares the proposal's table against this
script's capture.

```
python -I scripts/run_capped.py --timeout 280 -- python -I proposals/353-composite-metric-definition-coherence/census_353_r2.py
```

Expected invariant output (exit 0), final line verbatim:
```
CENSUS-353-R2 PASS - per-file census measured from 34 .tex files over 5 labels; 0 unclassified raw occurrences; 0 commented use sites; 0 disagreements with the review figures; 4 controls fired
```
Intermediate invariants that must hold: the section (0) pin line
`PASS  proposal-r1.md   82714 B sha1 8af502ba596c`; `34 .tex files under
chapters/figs/frontmatter`; the five `raw = used + defined + unclassified   OK` lines;
`disagreements: 0`; and four `CTRL-` lines, of which CTRL-D must report
`on 170 file x label pairs`. The `run_capped` footer is a clock reading and is not
pinned, for the reason recorded under the shipped-file table.

**3. Proposal-citation audit** — read-only. Parses every citation this proposal writes in the
mandated form, re-tests each against the live bytes, and runs its own controls. Run this after
any further edit to `proposal-r1.md`; it is the only check that reads the proposal itself.

```
python -I proposals/353-composite-metric-definition-coherence/audit_353_r2.py
```

Expected invariant output (exit 0), final line verbatim:
```
AUDIT-353-R2 PASS - 144/144 full citations verified against the live bytes; 101 shorthand tokens covered; 288 controls run with 0 spurious passes; negative control OK; census agreement cell-by-cell with 2 corruption controls; F1/F2/F3 corrections present and every round-1 wording occurrence framed
```
Intermediate invariants that must hold: `parsed 144 citations`; `144 OK, 0 BAD`;
`verify_353_r1.py CITES covers 175 (path, line) pairs`; `101 shorthand tokens; 0
uncovered`; `parsed 5 table rows from the proposal, 5 label blocks from the census`;
both corruption controls report `detected: True`; `meta-control: injected wrong citation
rejected: True`; `8 required strings present; 4 banned strings, 2 occurrence(s), all framed`; and pass (D)
`POST text of E3b at ch02 L120 of the LIVE file: CTRL-OK (absent)`, which proves the
correction has not already been integrated. **0 spurious passes is the correct outcome**:
each control is a deliberately wrong citation and must FAIL. A control that passes means
the parser is broken and every PASS above is void; the meta-control closes that vacuity
risk by injecting a citation known to be wrong and requiring its rejection. Pass (E) has
the same structure: it compares the proposal's section 1(f) table against the census
capture cell by cell, then re-runs the comparison against a copy with one total changed
and a copy with one per-file entry removed, and both must be caught.

**3a. Round-1 citation audit, re-run** - `proposal-r1.md` survives untouched and is still a
reviewed artefact, so round 2 re-runs its audit rather than assuming it still holds. The
two audits share no target.

```
python -I proposals/353-composite-metric-definition-coherence/audit_353_r1.py
```

Expected invariant output (exit 0), final line verbatim:
```
AUDIT-353 PASS - 79/79 full citations verified against the live bytes; 86 shorthand tokens covered; 158 controls run with 0 spurious passes; negative control OK
```
Capture: `out-r2-audit-r1.txt`. Both audits run in round 2 and both pass: 144/144 on
`proposal-r2.md` and 79/79 on `proposal-r1.md`.

**4. Compile certificate** — out-of-repo `pdflatex; bibtex; pdflatex; pdflatex`, log scan, PDF
probes, throwaway-repo `git diff --check` with a control that must fire.

```
python -I scripts/run_capped.py --timeout 580 -- python -I proposals/353-composite-metric-definition-coherence/cert_353_r1.py
```

Expected invariant output (exit 0, wall ≈ 21 s):
```
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 1, > 2.0pt 0, max 0.245pt
Output written: 734 pages, 5075885 bytes
probe 'built from a non-degenerate condensate frame': 1
probe 'After condensation, with the internal': 1
probe 'in units in which the condensate scale is one': 1
probe 'supplies the normalization and the non-degeneracy hypothesis': 1
probe 'posits the emergent vierbein as the normalized condensate vacuum': 1
probe 'Nothing yet is a metric': 1
probe 'condensate vacuum expectation value': 1
throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
control (trailing space injected): git diff --check rc=2 -> FIRED
scratch trees removed: True
CERT PASS
CERT-353 PASS
```
The right-margin rule (no Overfull \hbox above 2pt) is satisfied: **0 boxes above 2pt, max 0.245pt**.

**5. Probe diagnostic** (optional; explains the shortened E3a probe). Recreates a ~5 GB scratch tree
outside the repository and removes it in a `finally`.

```
python -I scripts/run_capped.py --timeout 580 -- python -I proposals/353-composite-metric-definition-coherence/diag_353_r1_probe.py
```

Expected invariant output (exit 0). The script prints five result lines; all five are quoted
here because the fifth is a disclosure, not decoration:
```
long probe  in PDF text (raw): False
long probe  in PDF text (flat): False
short probe in PDF text (flat): True
long probe  in spliced SOURCE (flat): True
scratch removed: False
```
`scratch removed: False` is what the `finally` block reported on the run whose output is
captured: removing a ~5 GB tree hit a Windows handle delay, so the script reported the state it
could verify rather than assuming success. The tree was removed afterwards by a retry loop, and
`%TEMP%\namcg353*` was re-measured empty as one of the last actions of this round - see
residual R10 for why that re-measurement is a manual step rather than something the kit
guarantees. This is recorded because a
gatekeeper who re-runs step 5 and reads `True` would otherwise find the capture and the run
disagreeing, and because reporting a cleanup that was not verified is the same error as reporting
a derivation that was not done.

With the extracted window reading
`'After condensation, with the internal and tangent bases 2.3. Variation of the Einstein-Hilbert action 11 identified, one defines'`.
This is the measurement behind residual R9: the running section head and the page number are
interleaved into the extracted text at a page boundary, so the long probe string is split by page
furniture while the clause itself is correct in the PDF.

### Capped or dropped runs

| run | command | cap | outcome |
|---|---|---|---|
| cert, first attempt | `python -I scripts/run_capped.py --timeout 580 -- python -I .../cert_353_r1.py` | 580 s | completed, rc=0, wall 21.0 s. Superseded by the final run after E10 was added; capture overwritten in place at `out-r1-cert.txt` |
| cert diagnostic, first attempt | `... diag_353_r1_probe.py` | 580 s | **non-terminating**: `UnicodeEncodeError` on cp1252 stdout at the window dump; the compile itself had passed. Script fixed (`sys.stdout.reconfigure`) and re-run to completion, wall 20.5 s |
| probe-extraction diagnostic (earlier round of work) | manual `pdftotext` on a kept scratch PDF | — | dropped: superseded by `diag_353_r1_probe.py`, which is reproducible |
| `tworun_353_r1.py`, first draft | `python -I scripts/run_capped.py --timeout 280 -- python -I .../tworun_353_r1.py` | 280 s | **rc=1, and the failure was the script's, not the measurement's**: TEST 2 asserted that two wrapped runs must differ. Falsified — five of eight runs printed the same footer width. Rewritten to measure and to assert only the invariants; the second version passes (rc=0, wall 3.0 s) |
| `pins_353_r1.py`, first run | `python -I scripts/run_capped.py --timeout 120 -- python -I .../pins_353_r1.py` | 120 s | **rc=1**: `SELF.name` on a `str`. The pins file had already been written, so the defect was cosmetic. Fixed, re-run |
| `pins_353_r1.py`, second run | as above | 120 s | **rc=1**: its whole-file substring ban fired on this proposal's own explanation of the ban. Rescoped to fenced blocks plus four positive invariants rather than loosened; third run passes (rc=0) |
| the `out-r1-pins.txt` capture | shell redirect of the pins run into the proposal folder | — | **dropped**. Self-referential: the shell creates a redirect target before the script starts, so the enumeration recorded the sha1 of the empty string inside the file about to be filled. Deleted; the pins run is left uncaptured and `out-r1-final-pins.txt` is the record |
| `patch11_353_r1.py` | `python -I scripts/run_capped.py --timeout 120 -- python -I .../patch11_353_r1.py` | 120 s | **rc=1 after a successful write**: its post-check expected two occurrences of its own filename and the file contains three. The edits are intact; the discrepancy is recorded here rather than corrected in the spent script |
| `census_353_r2.py`, first run | `python -I scripts/run_capped.py --timeout 280 -- python -I .../census_353_r2.py` | 280 s | **rc=1, and the failure was the script's, not the measurement's**: CTRL-C's probe string carried a literal backslash-percent, which `uncommented_prefix` correctly skips, so the probe was not behind a comment; CTRL-D called `len()` on an int. Both fixed by a byte-exact patch with exactly-once anchors; second run rc=0, wall 1.0 s |
| `audit_353_r2.py`, first draft | never run | - | **discarded before execution**: its pass (E) tested whether a bare total string ("24") occurs somewhere in the proposal, which is vacuous - any prose contains "24". Rewritten, before `proposal-r2.md` existed, to parse the section 1(f) table and the census capture and compare them cell by cell, with two corruption controls that must fire |
| `patch_353_r2.py` | `python -I scripts/run_capped.py --timeout 280 -- python -I .../patch_353_r2.py` | 280 s | recorded in `out-r2-patch.txt` |
| `patch_353_r2.py`, runs 1-4 | `python -I scripts/run_capped.py --timeout 280 -- python -I .../patch_353_r2.py` | 280 s | **four rc=1 runs, all script defects, all before any write**: (1) `cite()` had no suffix spec, so the two manuscript lines carrying an ASCII apostrophe (ch04 L285, ch09 L399) tripped its own guard; (2) the shorthand-bullet scan compared a `.strip()`ed line against a string with leading spaces and ran off the end of the line list; (3) the author-decision scan looked for "which is not recommended." where the round-1 line reads "which is why it is not recommended."; (4) the payload-invariant guard FIRED, because the check itself used the wrong bound - it compared the span from `## Proposed changes` to `## Decisions Taken` rather than to `## Verification scripts`. Run 4 is the guard working on a bad check, and it is recorded here because a guard that has never fired is the vacuous-guard class this folder has hit four times. Run 5: rc=0, wall 0.3 s |
| `patch_353_r2b.py` | `python -I scripts/run_capped.py --timeout 120 -- python -I .../patch_353_r2b.py` | 120 s | rc=0, wall 0.2 s. Syncs the shipped-script row for `audit_353_r2.py` and the two step-3 lines that quote its output, after pass (F) changed from "banned strings absent" to "every occurrence framed" and the pass (E) controls were retagged `CTRL-EXPECTED` |
| `patch_353_r2c.py` | `python -I scripts/run_capped.py --timeout 120 -- python -I .../patch_353_r2c.py` | 120 s | rc=0. Adds the `out-r2-audit-r1.txt` capture entry, step 3a, and the R10/F4 measurement below |
| `patch_353_r2d.py` | `python -I scripts/run_capped.py --timeout 120 -- python -I .../patch_353_r2d.py` | 120 s | rc=0, wall 0.2 s. Resynced the six count strings this proposal quotes about itself to freshly measured values, using the audit's own regexes, and asserted a fixed point. It found the shorthand count stale at 99 against a measured 101, because the `patch_353_r2.py` runs 1-4 row above names two manuscript lines. Recorded because a proposal that quotes a stale count is the same defect as one that quotes an unmeasured count, which is what finding F1 was about |
| `patch_353_r2e.py` | `python -I scripts/run_capped.py --timeout 120 -- python -I .../patch_353_r2e.py` | 120 s | rc=0 if this row is present: the row is written by the run it describes, so its presence in the table is the evidence and nothing stronger is claimed. It names `patch_353_r2d.py` in the spent row and discloses that run above |
| step 4 (certificate), round 2 | `python -I scripts/run_capped.py --timeout 580 -- python -I .../cert_353_r1.py` | 580 s | rc=0, wall 20.8 s; every invariant line identical to round 1 (`out-r2-cert.txt` against `out-r1-cert.txt`). Left `%TEMP%\namcg353-cert-r1` present with 0 entries, exactly as R10 predicts and as the gatekeeper's F4 reports; removed by hand afterwards, and `%TEMP%\namcg353*` re-measured empty as one of the last actions of this round |

No computation was launched in the background, and no live work remains - but the second half of
that sentence needs the measurement rather than the assertion. `compile_cert(..., keep=False)`
removes only its two subdirectories (residual R10), so each run of step 4 leaves
`%TEMP%\namcg353-cert-r1` behind as an empty directory while printing `scratch trees removed:
True`. Measured twice by listing `%TEMP%` after a passing certificate: present, 0 entries,
0 bytes. It was removed by hand after each run, and `%TEMP%\namcg353*` was re-measured empty as
one of the last actions of this round. A gatekeeper who re-runs step 4 should expect the empty
directory and should not read the kit's `True` as covering it. No `__pycache__` is left in the
proposal folder: `verify_353_r1.py`, `audit_353_r1.py`, `tworun_353_r1.py` and
`pins_353_r1.py` each set `sys.dont_write_bytecode` before importing anything.

### Notes for the gatekeeper re-running this pack

- **Order matters.** Run the generator before the verifier: `verify_353_r1.py` imports `EDITS` and
  `block` from `gen_payload_353_r1.py` (module import only, `main()` is not executed) and reads the
  spliced files the generator writes.
- **The generator pins PRE by sha1 and length.** If the integrator has already applied these edits,
  re-running it fails at `pk.read(...)` with a pin mismatch. That is the intended behaviour: it
  detects that the target has moved. Do not "fix" it by loosening the pin.
- **The `appH` pin records the state read, not a target.** `chapters/appH-microscopic-proofs.tex` is
  currently modified in the working tree by another chain
  (`git status`: ` M chapters/appH-microscopic-proofs.tex`). The pin
  `1886101 B / 12023 CRLF / 2facdcda4aeea6198a92bbae25f39228d3232d27` is that working-tree state.
  This package does **not** edit appH. If appH moves before integration, that single pin line will
  report FAIL; re-pin it to the then-current sha1 and re-run. The seven appH *citations* are
  independent exact-line substring tests and will fail on their own if appH shifts, which is the
  real signal.
- **Two citations point into shared tooling, and residual R10 proposes changing it.** The R10
  row quotes `scripts/payload_kit.py` at L419 and L420, and the audit verifies those against
  the live bytes like every other citation. If the one-line cleanup fix R10 recommends is ever
  applied, those line numbers move and the audit will report two BAD citations. That is the
  harness working, not this package going stale: re-pin the two lines to their new numbers, or
  drop R10 from the residual table once the fix has landed. `scripts/payload_kit.py` is not
  modified in this round (`git status` lists only `chapters/appH-microscopic-proofs.tex`,
  `reports/ledger.md` and `scripts/verify_pairs.py` as modified, all by other chains).
- **A mistyped hash was caught by the pack.** An earlier draft of `verify_353_r1.py` carried a
  39-character sha1 for `figs/fig02-derivation-spine.tex`. The POST-pin test rejected it. The value
  now pinned is the measured one. Recorded here because it is the same failure class as the
  invented-figure incident and the author directive forbids unsourced numbers.
- **The scripts were revised in place during round 1.** `verify_353_r1.py`, `cert_353_r1.py`
  and `diag_353_r1_probe.py` were each edited after their first run; `audit_353_r1.py` and
  `apply_353_r1_fixes.py` were added mid-round (F2 expanded the citation list from 165 to 175,
  and F1 was rebuilt structurally after three failed anchor attempts). The hashes in the table
  above are the final on-disk versions and are the ones the reproduction pack names. This
  proposal's own sha1 is not self-referential and is recorded only in
  `out-r1-final-pins.txt`, which is regenerated after the last edit to this file.
- **Round 2 adds scripts and touches none of the round-1 ones.** `proposal-r1.md`,
  `review-r1.md`, `verify_353_r1.py`, `gen_payload_353_r1.py`, `cert_353_r1.py`,
  `diag_353_r1_probe.py`, `tworun_353_r1.py`, `pins_353_r1.py`,
  `apply_353_r1_fixes.py`, the spent `patch*_353_r1.py` files, the five `*.spliced.tex`
  files and all six `out-r1-*.txt` captures are untouched. `census_353_r2.py` section (0)
  re-pins `proposal-r1.md` on every run and `out-r2-final-pins.txt` records the rest.
- **Two audits now exist and they audit different files.** `audit_353_r1.py` audits
  `proposal-r1.md` and still passes against the unchanged round-1 artefact;
  `audit_353_r2.py` audits `proposal-r2.md`. Run both. The round-1 audit is the evidence
  that the prose round 1 was built on still says what the manuscript says.
- **`proposal-r2.md` is generated, not hand-written.** Every citation in it is extracted
  from the live manuscript bytes by `patch_353_r2.py`; the prose blocks are literal strings
  in that script. Re-running the script on an unchanged `proposal-r1.md` reproduces the
  file, and `out-r2-patch.txt` records what it did. If a citation ever fails in
  `audit_353_r2.py`, the fix is in the manuscript or in the script's site list, not in the
  proposal text.

---

## Decisions Taken

No `RESEARCHER-DECISION` flag was raised on this item; round 1 originates these decisions. Each
favours making the manuscript's statement of the composite metric consistent with the chapter that
owns it, and none changes a label, a scope statement or a core assumption.

| # | decision | reason | alternatives rejected |
|---|---|---|---|
| D1 | Include `frontmatter/notation.tex` (E10) although the dispatch named ch01-ch03 | the table declares itself the default (L34-L36), so a ch01-ch03-only fix would be overridden by the front matter it corrects | (a) fix only ch01-ch03 and record the notation site as a residual — rejected: leaves the book's default meaning of `e^A_\mu` wrong; (b) defer E10 to a separate package — rejected: the defect is one root defect and splitting it across packages would let the partial fix integrate first |
| D2 | Use "posits", not "defines" or "derives", in the ch03 bridge | ch04's own word (L25, L395); ch03 L277-L278 already records the vacuum as an assumption of the book | "defines" (false — ch04 abandons it); "derives" (false and a status overclaim); "assumes" (duplicates ch03 L278 and loses ch04's terminology) |
| D3 | Keep ch01 L54 free of `v` and attribute the frame to ch04 | `v` is undefined in ch01 (only bare occurrence is L229) | printing `(1/v)⟨Φ^A{}_μ⟩` at L54 — rejected: introduces an undefined symbol at the book's first display of the composite metric |
| D4 | State the ch02 frame in units ("in units in which the condensate scale is one") | `v` is undefined in ch02 before L120; ch04 L134-L136 sanctions the units convention for an omitted `1/v` | defining `v` in ch02 — rejected: adds a definition, a scope increase |
| D5 | Split the ch02 edit into E3a (clause) + E3b (leg and units) | keeps `\label{eq:composite-vierbein}` out of every block so the kit's `new-label` guard stays armed; the clause is required by ch02's own L40 | one block spanning L117-L122 — rejected: contains the label, disarming the guard (the vacuous-guard class) |
| D6 | Replace the leg with `\Phi^{A}{}_\mu` as ch04 writes it | it is literally ch04 L94, so the corrected sites agree with the definition they point to | `\Phi^{I}{}_\mu`; `⟨∂_μΦ^I{}_A⟩` (still the abandoned object); a new contraction — rejected: would be new mathematics |
| D7 | Do not touch ch04's four leg sites (L42, L49, L71, L127) | they are ch04's obstruction and refutation record; removing them erases the evidence that makes the correction necessary | "cleaning up" all 11 sites — rejected: would delete ch04's argument and change ch04's mathematics |
| D8 | Do not add cross-references for the never-referenced labels | pre-existing; adding references is a scope increase beyond the confirmed defect | referencing `eq:vierbein-next` from ch03 L931 — rejected: not needed for correctness, recorded as R7 |
| D9 | Do not correct ch03 L934-L935 | ch03's existing rhetorical claim, unchanged by this defect | rewording it — rejected: outside the confirmed defect, would need its own judgement |
| D10 | Do not correct the polar-decomposition index placement (R8) | a different equation of the same condensate field, not a different object (F2); pre-existing, unexamined | a repo-wide index normalisation — rejected: far outside scope and would touch ch04, ch05, ch10 |
| D11 | Use a local `block()` helper instead of `pk.to_crlf_payload` | `to_crlf_payload` appends a blank line; with it a single-line anchor swallowed the following blank line and E1 "passed" while adding +63 phantom bytes | using the kit helper — rejected: silently wrong byte accounting |
| D12 | Do not propose any status, priority or completion change | none is warranted; the package derives nothing | — |

**Emergence check.** Every replacement expresses `e^A_\mu` and `g_{\mu\nu}` as built from the
condensate `Φ` and the condensate scale `v`, with the internal/tangent identification stated as a
choice (ch02 E3a; already stated in ch03 L274 and ch04 L96). No edit makes the metric or spacetime
fundamental, and no route to a fundamental metric is proposed.

---

## Milestone assessment

**MILESTONE.md trigger 3 applies.** `MILESTONE.md` L17-L18 - 'Finds that an **already merged or accepted claim is wrong** (error in a merged paragraph, a sign/factor error, a false implication). This stops the loop immediately, regardless of other progress.'

The merged claims at `chapters/ch02-preliminaries.tex` L123-L124, `chapters/ch03-matrix-action.tex`
L925-L926 and `frontmatter/notation.tex` L18 are false as written: each attributes to Chapter 4 a
definition that Chapter 4 disowns, and the notation table sets the book's default meaning of `e^A_\mu`
to the object ch04 calls "not a vierbein" (L131). This is not a sign or dimensional correction to
non-load-bearing text — the composite metric and the emergent vierbein are the central objects of the
programme, and the notation table is the book's default glossary for them.

**Triggers that do NOT apply:** 1 (no remaining step is derived), 2 (no no-go is established),
4 (no status, priority or completion change is proposed), 5 (no structural change to the NAMCG core
and no scope change making a critical-path dependency optional).

The gatekeeper decides whether trigger 3 fires on a coherence correction of this size.

---

## Status-label recommendation

**None. No label is added, removed or changed, and none is proposed.**

Critical-path set re-derived from the problem-ledger appendix on this task (all `Status: OPEN`):

| problem | ledger label | priority | completion |
|---|---|---|---|
| A infrared dictionary | `sec:status-A`, appH L16 | CRITICAL PATH for the matrix-derived label | PROGRAMME CONDITIONAL |
| B replica Ward identity | `sec:status-B`, appH L4746 | CRITICAL PATH | PROGRAMME CONDITIONAL |
| C conformal mode and Cassini | `sec:status-C`, appH L8158 | CRITICAL PATH | PROGRAMME CONDITIONAL |
| D local Lorentz | `sec:status-D`, appH L8394 | CRITICAL PATH | PROGRAMME CONDITIONAL (reduced-scope: D2, imposed local …) |
| E signature | `sec:status-E`, appH L9442 | CRITICAL PATH for the matrix-derived label | PROGRAMME CONDITIONAL |
| F coefficients A,B,C | `sec:status-F`, appH L9695 | CRITICAL PATH | PROGRAMME CONDITIONAL (reduced-scope) |
| G HBEV | `sec:status-G`, appH L10993 | CRITICAL PATH | PROGRAMME CONDITIONAL (reduced-scope: G-model and …) |
| N control of the effective expansion | `sec:status-N`, appH L11684 | CRITICAL PATH for the matrix-derived label | PROGRAMME CONDITIONAL |
| H modular origin | `sec:status-H`, appH L11249 | OPTIONAL within the phenomenological scope | — |
| I dynamical origin of the drag | `sec:status-I`, appH L11375 | OPTIONAL falsifiable phenomenological | — |
| J spherical ECG solutions | `sec:status-J`, appH L11520 | OPTIONAL within the stated ECG model | — |

This matches CLAUDE.md rule 1 and MILESTONE.md trigger 1. The naming discrepancy (`D`/`G` in the
ledger versus `D1`/`G-derived` in CLAUDE.md and MILESTONE.md) is flagged in "Target and status" and
is not resolved here.

**Affected labels: none.** A and C are untouched by this package.

---

## Author decision needed

**One question is pending with the author. It is not resolved here, and round 2 does not
narrow the package in anticipation of an answer.**

The gatekeeper's verdict on round 1 carried `FLAGS: PRIOR-CLAIM-ERROR, AUTHOR-DECISION`.
Round 1 read the file-scope question as a routine decision recorded in D1 and wrote
`**None.**` here. The gatekeeper overrode that reading, so the question now stands with
the author and round 1's characterisation of it is withdrawn. The eleven edits stand
exactly as in round 1.

The question: the correction reaches `frontmatter/notation.tex` (E10) and
`figs/fig02-derivation-spine.tex` (E9), both outside `chapters/`, while CLAUDE.md names
the integrator's editing scope as `chapters/`. The two options, as the gatekeeper framed
them:

1. **Authorise both files.** The correction integrates as specified.
2. **Narrow to `chapters/`.** E9 and E10 are dropped. No other edit depends on them and
   the remaining nine are byte-independent of them. The consequence is that
   `frontmatter/notation.tex` L18 - the book's *default* gloss for `e^A_\mu` - keeps the
   abandoned prescription, and fig02's spine keeps the identification implicit.

What round 1 recommended, and what remains recommended, is option 1: a ch01-ch03-only fix
is overridden by the front matter it corrects, because the notation table declares itself
the default at L34-L36. That is D1, and it is the gatekeeper's recommendation as well. It
is a recommendation, not a decision, and the package is submitted at eleven edits either
way.

`PRIOR-CLAIM-ERROR` is not a pending question. It records that round 1's section 1(f)
per-file column was unsourced; F1 corrects it by measurement, and `audit_353_r2.py` pass
(E) now makes the same column checkable mechanically.

---

## Remaining open step

**For the confirmed defect: nothing.** Once E1-E10 are integrated, all seven sites outside ch04 carry
ch04's live definition or a pointer to it, ch04's four record sites are unchanged, no label changes,
and the build is clean. The defect is closed as a coherence defect.

**For the programme, this closes nothing.** What would still be needed:

1. **Problem C's missing step** — a corrected Repair I frame. This package does not touch it:
   `chapters/ch04-vierbein-emergence.tex` L148 - 'corrected Repair~I would need additional background tensors or an'
   `chapters/ch04-vierbein-emergence.tex` L149 - 'independent coframe, which is part of Problem~C.'
2. **The promotion of the vacuum** — the constant representative vacuum `eq:const-vev` (ch04 L36-L37)
   to a spacetime-dependent condensate is still posited, not derived:
   `chapters/ch04-vierbein-emergence.tex` L397 - '(no such profile is derived), while the Repair~I formula of'.
   Until that is derived, the composite metric remains PROGRAMME CONDITIONAL through
   `ass:nondeg`, and Chapter 17's first closed item stays closed only "as arguments from named
   hypotheses to named conclusions"
   (`chapters/ch17-agenda.tex` L23 - 'The following are closed \emph{as arguments from named hypotheses').
3. **Problem A** — Assumption `ass:dictionary` is still not derived from the matrix model, and
   nothing here bears on that:
   `chapters/appH-microscopic-proofs.tex` L18 - 'of Section~\ref{sec:ch17-done}: Assumption~\ref{ass:dictionary}'
   `chapters/appH-microscopic-proofs.tex` L20 - 'without invoking it. Neither is achieved; the general'
4. **Residuals R1-R8** above, each of which is a separate, smaller judgement call. R8 (the polar
   decomposition's `\Phi^{IA}` versus `\Phi^I{}_A`) is the one most likely to grow into a real
   index-convention question and is recorded here as the candidate for a follow-up package; it was
   **not** examined beyond the census in round 1 or in round 2. Round 2 corrected only
   R8's stated reason (F2): the two writings are the same condensate field in a different
   equation, not two different objects. A follow-up package on R8 would therefore be a
   question about index-placement convention rather than about two distinct fields - a
   narrower question than round 1's wording implied. The disposition (uncorrected,
   outside the confirmed defect) is unchanged.

---

## Special instructions for the gatekeeper

**Scope limits — what this package does and does not assert.**

- It asserts that seven sites outside ch04 display a prescription ch04 abandons, and that replacing
  them with ch04's own `eq:vev-is-frame` makes the manuscript consistent. It does **not** assert that
  the composite metric is derived, that `ass:nondeg` is discharged, that the vacuum promotion is
  derived, or that anything is closed.
- It does **not** re-derive the Repair I obstruction. It relies on ch04 L104-L107 and the ledger
  record at `sec:status-C` (appH L8173, L8367). If the gatekeeper doubts that record, this package's
  conclusion changes: the obstruction is what makes "repair the typing" the wrong move.
- It does **not** claim a full scan. Source reading is "digest + targeted reads", itemised above.
- It does **not** touch ch04, ch05-ch18, `bib/`, `reports/`, `MILESTONE.md`, or any build file.

**What must not be asserted downstream.** No status, priority or completion label changes. No text
may say the composite metric is now derived, or that Problem C is advanced, or that the defect's
correction discharges any hypothesis. The ch02 sentence "Equation~\eqref{eq:composite-vierbein} is
not justified in this chapter" is deliberately **kept**: ch02 still does not justify it; ch04 does.

**What to re-check hardest.**

1. **E10 and the file-scope extension (D1).** `frontmatter/notation.tex` is the one file the dispatch
   did not name and the scan never saw. Check that (a) L34-L36 really do make the table the default,
   (b) the corrected row is consistent with L14 (`v`, Ch. 3) and L19 (`g_{\mu\nu}`, Ch. 4), and
   (c) the tabular still typesets — the certificate reports 0 Overfull boxes above 2pt, but the cell
   is denser than before and only the log scan tests that.
2. **The "one root defect" determination.** The argument is that neither aspect is separable. Test it
   by trying to write a correction that fixes only the typing at any of the seven sites. If you can,
   the determination is wrong and this package is over-broad.
3. **D6, the replacement expression.** `\Phi^{A}{}_\mu` is ch04 L94's. Check that copying it does not
   silently assume the identification at sites where the identification is not stated (residuals R2
   and R4 are where I think the exposure is: ch01's spine, fig02, and ch03's bridge).
4. **The `v`-scope guard G3.** It is a regex over the new blocks, not a semantic check. Verify by
   hand that ch01 L54 and ch02 L120 contain no `v` and that ch03 L929, ch01 L231, fig02 L17 and
   notation L18 each have `v` in scope in their own file.
5. **The byte accounting.** +213 B net. The kit's `replace_once` recomputes POST; confirm the five
   POST sha1 values in the table match `out-r1-gen.txt` and the shipped spliced files.
6. **The four citation controls and the edit-landing control** in `verify_353_r1.py`. If any of them
   stops firing, every PASS in that run is void.
7. **The appH pin caveat** in the reproduction pack notes.

**Known weak points, stated plainly.**

- Residual R2 is real: after E2/E9 the ch01 spine and fig02 print `\Phi^{A}{}_\mu` with the
  identification implicit. I judged this acceptable because both already performed the identification
  implicitly at L227-L229 / L15 before the edit, and because ch01 L172-L173 and ch03 L274 state it in
  their own chapters. If the gatekeeper judges that ch02 L40's rule binds the spine too, the fix is a
  clause in the ch01 caption at L248 or in fig02, and it should be a separate round.
- The certificate's Overfull scan reports **total 1** box book-wide, max 0.245pt. I did not verify
  that this one box is pre-existing rather than introduced; the count is identical before and after
  E10, which is the evidence I have.
- `out-r1-cert.txt` was overwritten in place when E10 was added, so the four-file certificate run is
  not preserved as a separate capture. Its content is recorded in this proposal's byte table.

**Round 2 - what to re-check hardest, given that the payload did not change.**

1. **The payload is unchanged.** The span of this file from `## Proposed changes` to
   `## Verification scripts` is byte-identical to round 1's; `patch_353_r2.py` asserts
   that before writing, and `verify_353_r1.py` re-lands all eleven edits and re-hashes the
   five spliced files. If that assertion ever fails, a prose correction has contaminated
   the accepted payload.
2. **The corrected section 1(f) column is measured, not transcribed.**
   `census_353_r2.py` was written before the table was edited and reads the manuscript
   itself; the review's figures enter only in its section (5), as the comparison target,
   with the review line each came from. Re-run it and check `disagreements: 0`. Then check
   the one thing it cannot check for itself: that section (5)'s right-hand column really is
   what `review-r1.md` L60-L63 (prose) and L122-L125 (the corrected snippet) say.
3. **The occurrence/line distinction.** The table counts occurrences; `grep -c` counts
   lines. The two differ for `eq:vev-is-frame` (24 against 22) and `ass:nondeg` (42
   against 35), and the table says so in advance. A re-check that reports a discrepancy on
   those two rows has found the convention, not an error.
4. **F2 and F3 are reason corrections, not disposition corrections.** R8 stays a
   disclosed, uncorrected residual and D10 stays a decision not to correct it. Check that
   no edit changed and that neither residual was quietly promoted into a claim.
5. **The F3 rewording does not weaken the non-separability argument.** ch04 L131-L133 says
   the three-index object is not a vierbein and that no Lorentz-equivariant linear
   contraction of it yields a vierbein fluctuation; ch04 L44-L51 says the prescription
   typed as ch04 types it evaluates to the zero tensor at the constant vacuum. Both are
   cited. The argument that "fixing only the typing is wrong" now rests on ch04's own
   stronger statements rather than on a claim that the object is untypable, which is a
   narrower and better-supported claim.
6. **The scope question is still open.** "Author decision needed" records it; nothing in
   this round resolves it and nothing in this round narrows the package for it.