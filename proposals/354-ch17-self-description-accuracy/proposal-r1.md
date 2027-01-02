# Proposal 354-ch17-self-description-accuracy, round 1

## Result

Two confirmed accuracy defects in `chapters/ch17-agenda.tex` are corrected by two
in-line replacements totalling +107 bytes and +1 source line.

1. **F-24 (verify-pass5 claim F), CONFIRMED on the merits, MAJOR.**
   `chapters/ch17-agenda.tex` L580-L581 asserts that the values `c_\star=1` and
   `c_\star=1/(2\pi)` "both appear in this manuscript". An exhaustive scan of all
   22277 files in the repository, restricted to the 35 manuscript `.tex` files, finds
   **no occurrence of `c_\star=1` anywhere except the claim itself**. The only
   numerical relation in the manuscript is the proportionality
   `g_s\sim\kappa_{\mathrm{IR}}/(2\pi)`, stated as a working convention that appE
   explicitly does not fix.

2. **F-13 (verify-pass5 claim E), CONFIRMED on the merits; my severity view is MINOR,
   not MAJOR.** `chapters/ch17-agenda.tex` L808-L809 states the unqualified universal
   "None of the appendices introduces a new physical hypothesis" immediately after
   enumerating Appendices A-D only. The book has 12 appendix chapters, and appE
   introduces a named physical assumption. I found evidence neither scan report
   records: **appA L5, appB L5 and appC L5 each carry the sentence "It introduces no
   new physical hypothesis."**, and appF L6 carries "It introduces no new hypothesis."
   The ch17 sentence is therefore a summary of a per-appendix self-description
   convention that the named appendices actually carry, with a missing restrictor —
   not a fabricated universal. That materially lowers the severity.

Neither correction touches a status, priority or completion label, the completion
criterion, any assumption, definition or bridge axiom. The displayed criterion
equation `eq:gap-H` is **byte-identical** PRE vs POST (measured, 155 B,
sha1 `9f13fe9fe8109240e7bc98da548175d2c3c7fe42`).

**THE CORRECTION REACHES NO FILE OUTSIDE `chapters/`.** This is measured, not assumed,
and it is measured two ways.

*First*, `namcg-book7.tex` inputs 32 files, and postcheck P5 hashes all 32 before and
after: exactly one differs, `chapters/ch17-agenda.tex`.

*Second*, the dispatch warning is that the compiled book also inputs
`frontmatter/notation.tex`, `frontmatter/preface.tex` and the figures, which the
scan manifest `chapters/**/*.tex` does not cover. That warning is real and I checked
it: `figs/fig01-scalar-vs-gr.tex` and `figs/fig02-derivation-spine.tex` are pulled in
transitively by `chapters/ch01-geometrogenesis.tex`, so the compiled book does contain
five files outside `chapters/`. A scan of all five for the defective strings and for
the `c_\star` symbol returns **zero hits**. Neither defect has a mirror there, so
neither correction needs to reach them.

Proposal 354 therefore does **not** carry the write-scope question that blocks
proposal 353.

## Target and status

This is an **M3 / `PRIOR-CLAIM-ERROR`** correction, routed to the researcher by
`.claude/commands/run-cycle.md` L139: "**M3 / `PRIOR-CLAIM-ERROR`:** have the
researcher write the correction as a proposal; integrate it on the branch after an
`ACCEPT`." The same class as proposal 352, recorded at `reports/ledger.md` L11455 as
"An M3 correction to a materially false claim already in the manuscript."

It is **not** a derivation target and carries no critical-path problem with it. The
defects sit at:

- **F-24**, inside the Problem H criterion paragraph. ch17's own status line for
  Problem H, `chapters/ch17-agenda.tex` L538 - '\emph{OPEN; OPTIONAL research within the theory.} The claim given'
  marks H as **OPTIONAL** at the current scope, not critical path.
- **F-13**, inside `\section{Bridge to the appendices}`
  (`chapters/ch17-agenda.tex` L799 - '\section{Bridge to the appendices}'), which is
  not a problem criterion at all.

**Current critical-path list, derived from the agenda chapter on this task.** Eleven
`\paragraph{Problem ...}` entries, each with its status line read in full:

| Problem | ch17 line | status line as printed |
|---|---|---|
| B | L121-L123 | 'CRITICAL PATH; OPEN.' |
| C | L149-L150 | 'CRITICAL PATH; OPEN.' |
| D | L339-L340 | 'CRITICAL PATH; OPEN.' |
| A | L387-L388 | 'OPEN; CRITICAL PATH for the matrix-derived label.' |
| E | L411-L412 | 'OPEN; CRITICAL PATH for the matrix-derived label.' |
| F | L420-L421 | 'CRITICAL PATH; OPEN.' |
| G | L491-L492 | 'CRITICAL PATH; mechanism CLOSED CONDITIONALLY, derivation OPEN.' |
| N | L514-L515 | 'CRITICAL PATH for the matrix-derived label; OPEN.' |
| H | L537-L538 | 'OPEN; OPTIONAL research within the theory.' |
| I | L598-L599 | 'OPEN; OPTIONAL falsifiable phenomenological extension.' |
| J | L613-L614 | 'OPEN; OPTIONAL research within the stated model scope.' |

That is 8 critical-path (B, C, D, A, E, F, G, N) and 3 optional (H, I, J), matching
CLAUDE.md hard rule 1 at the full-GR / matrix-derived scope.

**Discrepancy flagged, not acted on.** CLAUDE.md hard rule 1 names "D1"; the agenda
chapter's paragraph is `chapters/ch17-agenda.tex` L339 - '\paragraph{Problem D: local Lorentz invariance from Presentation~A.}'
and L757 reads "Problem~D stays OPEN and CRITICAL PATH". This is pass-5 finding F-46,
a MINOR that the verification pass did not examine. I do not bundle it and I change
nothing; it is recorded under "Remaining open step".

**PROGRAMME-CONDITIONAL vs DERIVED:** neither correction is a derivation. Both are
corrections to a factual self-description. No problem's classification changes.

## Source reading

**Digest + targeted reads. Not a full scan.** I did not run
`scripts/make_digest.py --check` and I did not read `scratch/digest.md`; this package
rests on targeted reads plus exhaustive machine scans, all scripted and re-runnable.
Per the memory note that `--check` is vacuous on this permanently-dirty tree, I pinned
every file by sha1 and byte length instead.

Read in full:

- `CLAUDE.md` (all 162 lines).
- `scratch/scan-3a/verify-pass5-major.md`: L1-L35 (verdict table), L272-L336 (claims E
  and F), L504-L613 (what the verifier read; where pass 5 mis-described itself).
  The file is 41272 B, sha1 `7b9ddbd5068603f4496eacef51556867ac3ae9ce` — the pin in
  the dispatch, re-measured and confirmed.
- `scratch/scan-3a/pass-5.md`: L405-L434, L588-L677, L2270-L2291.
- `chapters/ch17-agenda.tex` L121-L128, L537-L600, L793-L811, plus whole-file machine
  scans. Not read linearly.
- `chapters/appE-rar-bridge.tex` L1-L12, L158-L256, L290-L312. Not read linearly.
- `chapters/appL-coupling.tex` L1-L25 of 62.
- `chapters/appD-empirical.tex` L1-L35 of 123, plus a whole-file regex scan.
- `chapters/appA-seeley-dewitt.tex` L1-L10, `chapters/appB-modular.tex` L1-L9,
  `chapters/appC-integrator.tex` L1-L6, `chapters/appF-field-equation.tex` L6.
- `reports/ledger.md` L11432-L11471 and the last 40 lines.
- `.claude/commands/run-cycle.md` L99-L104, L136-L142, L246-L252 (grep context).
- `scripts/payload_kit.py`: the `guards`, `check_payload`, `replace_once`,
  `compile_cert`, `chapter_labels` and `escape_survival` sources.

Machine scans over the whole repository (scripted, output saved): every file for the
`c_\star` symbol family; every compiled-book file for both defective strings; all 12
appendix chapters for hypothesis vocabulary and for `\begin{assumption}`.

**Unreadable / not read:** I did not read `MILESTONE.md` (the guard hook blocks shell
reads of it and the Grep for `M3` returned no match, so the M3 definition I quote comes
from `.claude/commands/run-cycle.md` L139, which I did read). I did not read the
remaining ~60% of `pass-5.md`, nor appE, appL, appD or appH beyond the ranges above.

## Research and reasoning

### F-24: the claim is false, and here is the exhaustive evidence

The claim under test, `chapters/ch17-agenda.tex` L580 - 'and not from galaxy data. The values \(c_\star=1\) and'
together with
`chapters/ch17-agenda.tex` L581 - '\(c_\star=1/(2\pi)\) both appear in this manuscript; neither is'

**Measurement 1 — the symbol inventory.** `verify_354.py` walked 22277 files and found
2265 `.tex` files, of which 35 are manuscript (`chapters/`, `frontmatter/`, `figs/`,
`bib/`, plus the book root), 1277 are under `proposals/` and 953 are elsewhere
(`scratch/` and similar). Searching the manuscript files for any of six spellings of
the symbol (`c_\star`, `c_{\star}`, `c_\ast`, `c^{\star}`, a case-insensitive
`c _ star` word form, and the literal `c_star`) gives **8 occurrences in 3 files**:

- `chapters/appE-rar-bridge.tex` L250 — two occurrences on one line;
- `chapters/appH-microscopic-proofs.tex` L11362 — one;
- `chapters/ch17-agenda.tex` L577, L579, L580, L581, L584 — five.

**Measurement 2 — the value 1.** Restricted to the 35 manuscript files, the naive
substring `c_\star=1` matches **two lines, ch17 L580 and L581, and both are the claim
itself** — L581 matches only because `c_\star=1/(2\pi)` contains `c_\star=1` as a
prefix. A negative lookahead excluding a following digit, `/` or `(` removes that
prefix artefact and leaves **exactly one manuscript hit, ch17 L580**. The spaced form
`c_\star = 1` returns **0 manuscript hits**. A search for `g_s=\kappa` with no factor
(which would be `c_\star=1` in disguise) returns **0 hits manuscript-wide**.

**A self-reference artefact, recorded because it changes a quoted figure.** The
repository-wide totals from `verify_354.py` are **not stable across runs**, because
this proposal file quotes the searched strings. `needle_354_r1.py` exists to remove
that instability: it scans only the compiled book (the book root plus the 32 files
`namcg-book7.tex` inputs) and prints the same counts, which do not grow. Its current
output is `c_\star=1` naive 2 hits, lookahead 1 hit, spaced 0 hits, `g_s=\kappa` with
no factor 0 hits, any numeric assignment to `c_\star` 2 hits, and the phrase
`None of the appendices` 1 hit — every one of them in `chapters/ch17-agenda.tex`. On the first run, before this proposal
existed, the repository-wide count for `c_\star=1` was **54**; on a re-run after the
proposal was written it is **196**, and the spaced form went from 0 to 2. The
manuscript-restricted figures above are unaffected and are the ones that decide the
finding. **The gatekeeper must re-check the manuscript-restricted lines, not the
repository-wide totals.**

The first-run split is still worth recording, because it is why the dispatch
instruction to "search the whole repository, not just chapters/" matters in both
directions: of the 54 repository-wide hits, 52 were copies of ch17 under `proposals/`
(spliced previews), `scratch/` (compile mirrors and integrator backups) and the two
scan reports. A repository-wide grep alone would have reported 54 hits and could have
been read as support for the claim; the manuscript-restricted scan decides against it.

**Measurement 3 — what does appear.** The only numerical relation anywhere in the
manuscript is the proportionality:

- `chapters/appE-rar-bridge.tex` L174 - '    \frac{\kappa_{\mathrm{IR}}}{2\pi},'
  (inside `eq:appE-y`, within `ass:sqrt-mod`),
- `chapters/appE-rar-bridge.tex` L179 - 'and the order-one factor in \(g_s\sim\kappa_{\mathrm{IR}}/(2\pi)\)'
- `chapters/appH-microscopic-proofs.tex` L11360 - '\(g_s\sim\kappa_{\mathrm{IR}}/(2\pi)\) in'

and appE says of it, `chapters/appE-rar-bridge.tex` L180 - 'is a working convention of this assumption, not fixed here; both are'

The two places that write the constant leave it open:
`chapters/appE-rar-bridge.tex` L250 - '\(g_s=c_\star\kappa_{\mathrm{IR}}\) and \(c_\star\) fixed by the'
`chapters/appH-microscopic-proofs.tex` L11361 - 'Appendix~\ref{app:rar-bridge} with the undetermined factor'

**Two corrections to the verify report, both measured.**

*(a) Its appH line numbers are stale.* It cites appH L11350 and L11352. The current
file carries those strings at **L11360 and L11362**, a +10 shift, exactly the shift
`reports/ledger.md` L11465 records for appH past PRE L4469 ("PRE L4646-L12013 plus
10"). Its appH pin is also stale: the report records 1885536 B, sha1
`5e68dd9d80bbf9fbd7120147bc2b0f86c6f0af56`, 12013 CRLF lines; the live file is
**1886101 B, sha1 `2facdcda4aeea6198a92bbae25f39228d3232d27`, 12023 CRLF, 0 bare LF**,
matching `reports/ledger.md` L11457 for POST-352. The ch17, appE and appL citations
are **not** shifted and I verified all of them at the stated lines.

*(b) Its occurrence count and its line list disagree by one, harmlessly.* It says
"8 occurrences in 3 files" and then lists 7 lines. appE L250 carries two occurrences
on one line. My count reconciles exactly: 8 occurrences over 7 lines.

**Why the defect matters.** The sentence sits inside the Problem H completion
criterion and its stated purpose is to disclose an ambiguity a reader would otherwise
have to find. A reader sent to look for `c_\star=1` will not find it, and an agent
citing ch17 L580-L581 would be citing a two-valued convention that the manuscript
does not contain. That is a false statement about the manuscript's own contents, in
the chapter CLAUDE.md hard rule 1 names as controlling scope and status.

### F-13: the universal is false, but it is a missing restrictor, not a fabrication

The claim under test, `chapters/ch17-agenda.tex` L808 - 'the RAR, simple MOND, and baryons-only. None of the appendices'
together with `chapters/ch17-agenda.tex` L809 - 'introduces a new physical hypothesis. If an appendix appears to'

The enumeration immediately above names four appendices:
`chapters/ch17-agenda.tex` L802 - 'The main text is complete. Appendix~A records the Seeley--DeWitt'
`chapters/ch17-agenda.tex` L807 - 'Appendix~D records the SPARC ranking of \(\nu_{\sqrt{}}\) against'

**Measurement 4 — how many appendices there are.** 12 appendix chapter files,
`appA` through `appL`, each carrying exactly one `\chapter` (12 `\chapter` commands
over 12 files). ch17 mentions `Appendix~A`, `~B`, `~C`, `~D` once each and
`Appendix~E` through `Appendix~L` **zero times each**.

**Measurement 5 — the counterexample.** appE introduces a named physical assumption:

- `chapters/appE-rar-bridge.tex` L161 - '\begin{assumption}[Square-root modular response]'
- `chapters/appE-rar-bridge.tex` L189 - 'Assumption~\ref{ass:sqrt-mod} is the missing sentence of'
- `chapters/appE-rar-bridge.tex` L190 - 'Problem~H. It is not implied by Theorem~\ref{thm:mT}. It is'

A scan of all 12 appendix chapters for `\begin{assumption}` returns **appE alone**.
So appE is the single formal counterexample among the twelve.

appL is the weaker case the two scan reports both note: it introduces three free
parameters, `chapters/appL-coupling.tex` L23 - '\(\gamma\) are free. No equation in the monograph fixes them.',
but it scopes itself out at `chapters/appL-coupling.tex` L4 - 'This appendix records a purely phenomenological modification that'
and in its own title, `chapters/appL-coupling.tex` L1 - '\chapter{A Phenomenological Redshift-Dependent Multiplier (Outside the Proved Chain)}'

**Measurement 6 — new evidence neither scan report records.** The named appendices
carry the very sentence ch17 attributes to them:

- `chapters/appA-seeley-dewitt.tex` L5 - 'It introduces no new physical hypothesis. Conventions follow'
- `chapters/appB-modular.tex` L5 - 'Chapters~6, 11, and~12. It introduces no new physical hypothesis.'
- `chapters/appC-integrator.tex` L5 - 'in Chapter~15. It introduces no new physical hypothesis. The force'
- `chapters/appF-field-equation.tex` L6 - "Einstein's equation. It introduces no new hypothesis."

appD carries no such self-description, but a regex scan of all 123 of its lines for
`assum|conjectur|hypothes|postulat|ansatz|new physical` returns **zero hits**, its
title is `chapters/appD-empirical.tex` L1 - '\chapter{SPARC Rotation Curves: A Coefficient-Level Consistency Check}'
and it says `chapters/appD-empirical.tex` L30 - 'parameters are introduced.'

**Measurement 7 — the enumeration itself is accurate**, which matters because the fix
scopes the universal to it. appA's title is "Seeley--DeWitt Coefficients at Working
Thickness" and L4 says it "records the heat-kernel formulae used in Chapter~8";
appB's title is "Modular Hamiltonians and the Replica Formula" and L4-L5 place it in
Chapters 6, 11 and 12; appC's title is "Verlet Laboratory and Energy Identity" and
L4-L5 place it in Chapter 15; appD compares baryons-only, simple MOND and the RAR at
L40-L41. All four match ch17 L802-L808.

*(One incompleteness, flagged and not acted on: ch17 L804-L805 places appB "at the
thickness used in Chapter~6" while appB L5 says "Chapters~6, 11, and~12". Incomplete,
not false.)*

**Mitigation, verified.** ch17 does cite the assumption by label 220 lines earlier,
`chapters/ch17-agenda.tex` L588 - 'Assumption~\ref{ass:sqrt-mod}.' The assumption is
not hidden.

### My severity view on F-13: MINOR

I do not inherit either scan report's label. Pass 5 filed F-13 as MINOR, upgraded it
to MAJOR, and the verifier confirmed the finding but called the upgrade arguable and
offered "MINOR-MAJOR". My own view is **MINOR**, for four reasons:

1. **The predicate is one the named appendices assert about themselves, verbatim**
   (Measurement 6). The defect is a missing restrictor on a true subset claim, not an
   invented universal. That is a different kind of error from F-24, where no support
   exists anywhere.
2. **The repair is 12 bytes** and introduces no new claim.
3. **No reader is misled about physics.** ch17 L588 cites the assumption by label, and
   appE self-scopes at L4-L10.
4. **The normative rule survives unscoped.** `chapters/ch17-agenda.tex` L809 - 'introduces a new physical hypothesis. If an appendix appears to'
   and L810 - 'do so, the hypothesis belongs in the main text or it does not'
   speak of "an appendix" generically. The fix leaves them byte-identical, so the
   book's discipline is not weakened.

**The strongest argument for MAJOR, recorded rather than adopted:** this is a false
universal in the chapter that defines the completion criterion, and an agent told
"no appendix introduces a new physical hypothesis" would not audit appE through appL.
I judge that counter-argument real but bounded, because the rule sentence two lines
later is unscoped and because ch17 itself cites the counterexample. The gatekeeper
should weigh it; I am not inflating to a label.

### The correction

Two `replace_once` edits, both anchored on text verified to occur exactly once.

**Edit 1 (F-24).** Replaces ch17 L580-L582 (117 B) with 212 B:

```latex
and not from galaxy data. Appendix~\ref{app:rar-bridge} states
\(g_s\sim\kappa_{\mathrm{IR}}/(2\pi)\) and calls its order-one factor
a working convention that it does not fix; no value of
\(c_\star\) is fixed in the book, and a scaling
```

The first two words are unchanged from the original line. The resulting sentence reads
in full: "...with the order-one constant `c_\star` obtained from the calculation and
not from galaxy data. Appendix E states `g_s\sim\kappa_{\mathrm{IR}}/(2\pi)` and calls
its order-one factor a working convention that it does not fix; no value of `c_\star`
is fixed in the book, and a scaling `\Delta k\propto\sqrt{g_{\mathrm{N}}/\kappa_{\mathrm{IR}}}`
alone does not fix `c_\star`." Every clause is sourced: the proportionality and the
"not fixed" are appE L174/L179-L180; "no value is fixed" is appE L250 ("fixed by the
calculation", i.e. by the future Problem H calculation) and appH L11361 ("the
undetermined factor").

**Edit 2 (F-13).** Replaces ch17 L808-L809 (61 B) with 73 B — the insertion of the
three words "named above":

```latex
the RAR, simple MOND, and baryons-only. None of the appendices named above
introduces a new physical hypothesis. If an appendix appears to
```

Only the first line changes; the norm sentence is byte-identical.

### Comparison with the original target

The original target of this package is accuracy, not derivation. Neither correction
advances a missing step of any problem. Under the derivation-first dispatch priority
this is a correction package, and I do not claim derivation value for it. Its value is
that CLAUDE.md hard rule 1 makes the agenda chapter the text other agents are told to
trust, so a false self-description inside it propagates.

## Claim classification

| # | Claim | Class |
|---|---|---|
| 1 | `c_\star=1` occurs in the manuscript only at ch17 L580, the claim itself | **Established** (exhaustive machine scan, `verify_354.py`, re-runnable) |
| 2 | The only numerical relation for `g_s` in the manuscript is `g_s\sim\kappa_{\mathrm{IR}}/(2\pi)`, a proportionality appE calls a working convention it does not fix | **Established** (appE L174/L179-L180, appH L11360, quoted verbatim) |
| 3 | Therefore ch17 L580-L581 is false as to `c_\star=1` | **Established** (follows from 1 and 2) |
| 4 | The book has 12 appendix chapters and ch17 names 4 of them | **Established** (Measurement 4) |
| 5 | appE introduces a named physical assumption not implied by `thm:mT` | **Established** (appE L161, L189-L190, quoted) |
| 6 | Therefore ch17 L808-L809's unqualified universal is false | **Established** (follows from 4 and 5) |
| 7 | appA, appB, appC each self-describe as introducing no new physical hypothesis; appF likewise | **Established** (Measurement 6, quoted) |
| 8 | appD introduces no new physical hypothesis | **Established by scan, not by self-description** — zero regex hits over 123 lines plus title and L30. Weaker than 7; recorded as such |
| 9 | The scoped claim "None of the appendices named above introduces a new physical hypothesis" is true | **Conditional** on 7 and 8 |
| 10 | F-13 is MINOR rather than MAJOR | **Judgement**, argued above, with the MAJOR counter-argument recorded |
| 11 | The correction reaches no file outside `chapters/` | **Established** (postcheck P5, sha1 comparison over all 32 book files) |
| 12 | The candidate adds no Overfull \hbox and no page | **Established** (baseline and candidate certificates, same harness) |
| 13 | That appE's assumption should be moved to the main text, or that appE's status relative to the proved chain should be restated in ch17 | **Unresolved** — explicitly out of scope here; see "Remaining open step" |

## Proposed changes

One file: `chapters/ch17-agenda.tex`. **No file outside `chapters/` is edited.**
No status, priority or completion label is touched. No equation is removed or replaced.
The completion criterion is not restated, narrowed, widened or reinterpreted.

### Change 1 — `chapters/ch17-agenda.tex`, the F-24 clause

**Anchor.** The replacement span is the three source lines ch17 L580-L582. The
sentence *before* it, ending `chapters/ch17-agenda.tex` L579 - 'with the order-one constant \(c_\star\) obtained from the calculation'
is **kept byte-identical**. The sentence *after* it, beginning
`chapters/ch17-agenda.tex` L584 - 'not fix \(c_\star\). A computed spectrum that does not reproduce'
is **kept byte-identical**. The displayed equation `eq:gap-H` (ch17 L571-L578) is
**kept byte-identical**, verified by postcheck P4c.

**Replaced (exactly these three lines, and they stay replaced):**

```latex
and not from galaxy data. The values \(c_\star=1\) and
\(c_\star=1/(2\pi)\) both appear in this manuscript; neither is
adopted, and a scaling
```

**Replacement:**

```latex
and not from galaxy data. Appendix~\ref{app:rar-bridge} states
\(g_s\sim\kappa_{\mathrm{IR}}/(2\pi)\) and calls its order-one factor
a working convention that it does not fix; no value of
\(c_\star\) is fixed in the book, and a scaling
```

**Kept, and what is not claimed.** The criterion sentence "Problem H is solved if the
response ... reproduces `\eqref{eq:nu-target}` with no SPARC input. In the
single-ladder case this requires `\eqref{eq:gap-H}` with the order-one constant
`c_\star` obtained from the calculation and not from galaxy data" is untouched. The
discipline sentences at ch17 L584-L588 and L590-L596 are untouched. Nothing here
claims that `c_\star` has been computed, or that Problem H is any closer to solution.

**Label.** `\ref{app:rar-bridge}` is verified: defined once at
`chapters/appE-rar-bridge.tex` L2, previously used twice, now three times. No new
label is introduced. No duplicate label is created.

### Change 2 — `chapters/ch17-agenda.tex`, the F-13 universal

**Anchor.** `chapters/ch17-agenda.tex` L808 - 'the RAR, simple MOND, and baryons-only. None of the appendices'
and `chapters/ch17-agenda.tex` L809 - 'introduces a new physical hypothesis. If an appendix appears to'

**Replaced (exactly these two lines):**

```latex
the RAR, simple MOND, and baryons-only. None of the appendices
introduces a new physical hypothesis. If an appendix appears to
```

**Replacement:**

```latex
the RAR, simple MOND, and baryons-only. None of the appendices named above
introduces a new physical hypothesis. If an appendix appears to
```

**Kept.** The norm sentence L809-L811 is byte-identical and remains **generic** —
"If an appendix appears to do so", not "if one of the appendices named above appears
to do so". The enumeration L802-L807 is untouched. Nothing here claims that appE
through appL are free of new physical elements; the scoped sentence simply no longer
denies it.

**Stale passages elsewhere.** I found none. The strings "both appear in this
manuscript", "None of the appendices" and "introduces a new physical hypothesis" occur
**only** in `chapters/ch17-agenda.tex` across all 32 compiled-book files (postcheck P1
and probe2 section 2). No frontmatter, figure or bib file mirrors either passage.

## Verification scripts

All scripts live in `proposals/354-ch17-self-description-accuracy/`. All were run from
the repository root under `scripts/run_capped.py` with an explicit timeout. **No run
was capped or dropped; none is left running.** The repository was not modified: after
all runs, `chapters/ch17-agenda.tex` is still at its PRE pin.

| Script | What it checks | Output |
|---|---|---|
| `needle_354_r1.py` | **The stable compiled-book needle counts**: the same needles as `verify_354.py` but restricted to the book root plus its 32 inputs, so the figures do not grow when a proposal quotes them | `output_needle_354_r1.txt` |
| `verify_354.py` | Repository-wide `c_\star` inventory; the `c_\star=1` needle with and without a negative lookahead; numeric-assignment scan; the 1/(2π) relations; the 12-appendix count; verbatim dumps of ch17 L799-L811, appE L158-L195, appL L1-L25; sha1/CRLF pins | `verify_354.out`. **Its length is not an invariant**: 1281 lines on the first run, 2682 on the final run, because the repository-wide scan also hits this proposal, which quotes the strings it searches for. Use the manuscript-restricted figures in the reproduction pack, not the line count. |
| `probe_354.py` | Appendix labels; ch17 line-length profile; verbatim dumps with char counts; pending-proposal overlap; label uniqueness for the 5 labels used | `probe_354.out` |
| `probe2_354.py` | The 32-file compiled-book include list; both defective strings searched across every book file; frontmatter/figs check; ledger prior rulings | `probe2_354.out` |
| `probe3_354.py` | Section titles of all 12 appendices; hypothesis vocabulary per appendix; appA-appD cleanliness; ch17's mention count for each appendix letter A-L | `probe3_354.out` |
| `probe4_354.py` | Every pass-5 finding heading naming ch17; the four enumeration claims checked against appA-appD; appD hypothesis scan | `probe4_354.out` |
| `probe5_354.py` | ch17 problem inventory with status lines; ch17 label-string counts; appH current pin vs the stale verify-report pin; git status of the four files | `probe5_354.out` |
| `cites_354_r1.py` | **Exact-substring test of 43 manuscript citations at their claimed line numbers**, with a printed list length so a vacuous parse cannot pass | `output_cites_354_r1.txt` |
| `cites2_354_r1.py` | **Exact-substring test of the 18 non-`.tex` citations** (ledger, run-cycle, the two scan reports) and the five ch17 citations part 1 does not carry. 61 citations verified in total | `output_cites2_354_r1.txt` |
| `gen_354_r1.py` | PRE pin; payload guards + 20 positive controls each; anchor uniqueness; disjointness; `replace_once` with independent slice recomputation of POST; byte/CRLF/BOM hygiene; line diff; label-count guard; writes the candidate | `output_gen_354_r1.txt`, `ch17-spliced-r1.tex` |
| `postcheck_354_r1.py` | P1 false claim gone book-wide; P2 no numeric `c_\star` assignment in POST; P3 scoped universal present once and norm sentence untouched; P4 added/kept strings; **P4c `eq:gap-H` byte-identical**; P5 only ch17 differs | `output_postcheck_354_r1.txt` |
| `cert_354_r1.py` | Out-of-repo compile certificate on the candidate | `output_cert_354_r1.txt` |
| `cert_354_r1_baseline.py` | The **same harness on the unmodified file**, so the delta is measured rather than quoted from a report | `output_cert_354_r1_baseline.txt` |
| `consistency_354_r1.py` | **Cross-check of this proposal against the outputs**: re-measures every byte count, sha1, anchor count, status-token count and quoted output line the proposal states, from the live files; checks the proposal's own hygiene; reports PASS/FAIL | `output_consistency_354_r1.txt` |
| `patch_354_proposal.py`, `patch2_354_proposal.py`, `patch3_354_proposal.py`, `patch4_354_proposal.py`, `patch5_354_cite_scripts.py`, `patch6_354_proposal.py`, `patch7_354_proposal.py`, `patch8_354_proposal.py`, `patch9_354_proposal.py`, `patch10_354_proposal.py`, `patch11_354_proposal.py`, `patch12_354_proposal.py`, `accounting_354_r1.py` | One-shot editors and the accounting check. **The editors are not re-runnable by design**: each asserts its anchor occurs exactly once, so a second run raises `AssertionError` instead of double-applying. `accounting_354_r1.py` is re-runnable and is the check that found D1 and D2 | `output_accounting_354_r1.txt` |
| (stdout captures) | The stdout of `gen_354_r1.py`, `postcheck_354_r1.py`, `cites_354_r1.py` and `cites2_354_r1.py`, kept alongside the records those scripts write themselves. They carry the kit's `payload guards: CLEAN` and the 40 `CTRL-FIRED` lines and the citation verdicts, which the scripts' own output files do not | `output_gen_354_r1_console.txt`, `output_postcheck_354_r1_console.txt`, `output_cites_354_r1_console.txt`, `output_cites2_354_r1_console.txt`, `verify_354_console.out` |

### Reproduction pack

Run from the repository root. Every command below completed; none was capped.

```
python scripts/run_capped.py --timeout 200 -- python -I proposals/354-ch17-self-description-accuracy/needle_354_r1.py
python scripts/run_capped.py --timeout 240 -- python -I proposals/354-ch17-self-description-accuracy/verify_354.py
python scripts/run_capped.py --timeout 200 -- python -I proposals/354-ch17-self-description-accuracy/probe_354.py
python scripts/run_capped.py --timeout 240 -- python -I proposals/354-ch17-self-description-accuracy/probe2_354.py
python scripts/run_capped.py --timeout 200 -- python -I proposals/354-ch17-self-description-accuracy/probe3_354.py
python scripts/run_capped.py --timeout 200 -- python -I proposals/354-ch17-self-description-accuracy/probe4_354.py
python scripts/run_capped.py --timeout 200 -- python -I proposals/354-ch17-self-description-accuracy/probe5_354.py
python scripts/run_capped.py --timeout 200 -- python -I proposals/354-ch17-self-description-accuracy/cites_354_r1.py
python scripts/run_capped.py --timeout 200 -- python -I proposals/354-ch17-self-description-accuracy/cites2_354_r1.py
python scripts/run_capped.py --timeout 240 -- python -I proposals/354-ch17-self-description-accuracy/gen_354_r1.py
python scripts/run_capped.py --timeout 240 -- python -I proposals/354-ch17-self-description-accuracy/postcheck_354_r1.py
python scripts/run_capped.py --timeout 590 -- python -I proposals/354-ch17-self-description-accuracy/cert_354_r1.py
python scripts/run_capped.py --timeout 590 -- python -I proposals/354-ch17-self-description-accuracy/cert_354_r1_baseline.py
python scripts/run_capped.py --timeout 240 -- python -I proposals/354-ch17-self-description-accuracy/consistency_354_r1.py
python scripts/run_capped.py --timeout 120 -- python -I proposals/354-ch17-self-description-accuracy/accounting_354_r1.py
```

**Expected invariant outputs.**

- `verify_354.out`: `MANUSCRIPT 'c star' hits total: 8`; `Appendix chapter files (chapters/app[A-L]*.tex): 12`; `TOTAL \chapter across appA-appL files: 12`. For the needles, re-check the **manuscript** lines only: under `TEST 1` the manuscript hits for `c_\star=1` are `chapters/ch17-agenda.tex L580` and `L581`, and the manuscript hits for the spaced form are none. **Do not compare the repository-wide totals across runs** — they were 54 and 0 on the first run and 196 and 2 after this proposal was written, because the proposal quotes the strings it searches for.
- `needle_354_r1.py`: `compiled-book file set: 33 files`; then `c_\star=1  (naive substring) -> 2 hit(s)`, `(not followed by digit, / or () -> 1 hit(s)`, `(>=1 space each side) -> 0 hit(s)`, `g_s=\kappa with no factor -> 0 hit(s)`, `any numeric assignment to c_\star -> 2 hit(s)`, `phrase 'both appear in this manuscript' -> 1 hit(s)`, `phrase 'None of the appendices' -> 1 hit(s)`. Every listed hit is in `chapters/ch17-agenda.tex`.
- `cites_354_r1.py`: `citations checked: 43   OK: 43   BAD: 0` then `ALL CITATIONS OK`.
  **Defect found and fixed inside this package, disclosed here.** On the first run both
  citation scripts printed their verdict to stdout only, so the saved
  `output_cites*_354_r1.txt` ended at the count line and an auditor reading the saved
  record could not see the verdict. `consistency_354_r1.py` caught this as two FAILs.
  `patch5_354_cite_scripts.py` appends the verdict to the file each script writes; both
  scripts were then re-run and still report `43 OK: 0 BAD` and `18 OK: 0 BAD`. The counts
  are unchanged because only the file-writing line was touched, and both scripts still
  `assert bad == 0` before writing, so a BAD citation raises and writes nothing.
- `cites2_354_r1.py`: `part-2 citations checked: 18   OK: 18   BAD: 0` then `ALL PART-2 CITATIONS OK`.
- `gen_354_r1.py`: `payload guards: CLEAN` twice, then 20 `CTRL-FIRED` lines each (40 total), `POST recomputed independently by slicing: MATCH`, `PRE bytes=40850 sha1=6da033e1db39ac3b0a5363af4c6d7b52ae972359`, `POST bytes=40957 sha1=6437b15a88b238c3d1fd60528e7f54d7524be3c5  delta=+107 bytes`, and all seven label counts `OK`.
- `accounting_354_r1.py`: `ACCOUNTING FAILURES: 0` and `ACCOUNTING PASS`, with `stray files: NONE`. It checks that every `.py` in this folder, every saved record, and the candidate are named in this proposal, so the reproduction pack accounts for the whole folder. It is the check that found the two table defects described in the script table; both are fixed and it now passes. It is re-runnable and reads nothing outside this folder. Its per-file tally is in `output_accounting_354_r1.txt` and is deliberately not quoted here.
- `consistency_354_r1.py`: 92 `[OK ]` lines, `CONSISTENCY FAILURES: 0`, `CONSISTENCY PASS`. It re-derives from the live files rather than from this text: the PRE pin 40850 B / `6da033e1...`; the POST pin 40957 B / `6437b15a...` / delta +107; that POST equals PRE with both edits applied and that neither OLD string survives; that the `eq:gap-H` block is byte-identical (155 B, `9f13fe9f...`); that all seven status-token counts are equal PRE vs POST; that `OLD1`/`OLD2`/`NEW1`/`NEW2` have the stated lengths 117/61/212/73 B; that every quoted output line really occurs in the named output file; that exactly one long line is new (POST L809, 74 B, against PRE L808 at 62 B); and that the three shifted pairs PRE L695/L697/L769 equal POST L696/L698/L770 byte for byte.
- `postcheck_354_r1.py`: `numeric c_star assignments book-wide in the POST state: 0`, `PRE ch17 ... : 2`, `'None of the appendices named above' occurs 1 time(s)`, `PRE eq:gap-H block 155 B sha1=9f13fe9fe8109240e7bc98da548175d2c3c7fe42` equal to the POST line, `files outside chapters/ that differ: NONE`, `ALL POST CHECKS PASS`.
- `cert_354_r1.py` and `cert_354_r1_baseline.py`, compared:

| metric | baseline (PRE) | candidate (POST) | delta |
|---|---|---|---|
| pdflatex/bibtex return codes | `[0, 0, 0, 0]` | `[0, 0, 0, 0]` | none |
| undefined citations / references / multiply defined | 0 / 0 / 0 | 0 / 0 / 0 | none |
| bibtex `Warning--` | 0 | 0 | none |
| Overfull \hbox total | 1 | 1 | none |
| Overfull \hbox above 2.0pt | 0 | 0 | none |
| max Overfull \hbox | 0.245pt | 0.245pt | none |
| pages | 734 | 734 | none |
| PDF bytes | 5075022 | 5075316 | +294 |
| `git diff --check` | rc=0, 0 lines | rc=0, 0 lines | none |
| trailing-space control | FIRED (rc=2) | FIRED (rc=2) | none |
| scratch trees removed | True | True | none |

The single Overfull \hbox is pre-existing and identical in both runs; the correction
adds nothing above the 2pt fail threshold, satisfying the right-margin directive.

The source-line-length profile also moves, and the movement is measured rather
than inferred. `gen_354_r1.py` reports PRE `lines>72 = 16` and POST
`lines>72 = 17`. Comparing long lines **by content** rather than by line number,
exactly one line is new: POST L809, 74 B,
`the RAR, simple MOND, and baryons-only. None of the appendices named above`,
against PRE L808, 62 B,
`the RAR, simple MOND, and baryons-only. None of the appendices` - a difference of
exactly the +12 B of Edit 2. The other three entries a naive line-number
comparison would flag (POST L696, L698, L770) are PRE L695, L697 and L769 shifted
by the one line Edit 1 inserts; byte-comparing those pairs confirms they are
identical. A 74 B source line is not a margin breach: the table above measures the
rendered boxes, and the maximum is 0.245 pt in both runs.

- Post-run repository state: `git status --porcelain` shows only the three
  pre-existing modifications (`chapters/appH-microscopic-proofs.tex`,
  `reports/ledger.md`, `scripts/verify_pairs.py`) and the untracked proposal folders.
  `chapters/ch17-agenda.tex` re-hashes to `6da033e1db39ac3b0a5363af4c6d7b52ae972359`,
  40850 B — the PRE pin.

### Notes on the kit output

`payload guards: CLEAN` and all 40 `CTRL-*` lines are in
`output_gen_354_r1_console.txt`. One kit function behaves differently here than in its
documented use and the difference is deliberate: `escape_survival` compares the
backslash-command multiset of the text a payload *replaces* against the payload. For
an insertion that preserves its source it returns an empty map; for a **correction
that changes content** it is expected to be non-empty. For NEW1 it returns
`{'\\kappa': (0,1), '\\ref': (0,1), '\\star': (2,1), '\\sim': (0,1), '\\mathrm': (0,1)}`
— every entry is an intended change (the two `c_\star` values being deleted, the
appE proportionality and its `\ref` being added). For NEW2 it returns no difference.
What the guard exists to catch is a *corrupted* command such as `\rho` becoming a CR;
no such entry appears. The gatekeeper should check this explicitly rather than read a
non-empty map as a failure.

## Decisions Taken

1. **Bundle F-24 and F-13 into one package.** They share the file, the evidence base
   (the same two verified claims E and F of the same scan chain), the kind of defect
   (a false self-description of the manuscript inside the agenda chapter), and the
   single-file manuscript update. `reports/ledger.md` L11467 already routes them as
   one item: "(3) ch17 self-description, claims E and F". Rejected: two separate
   packages, which would split one verified evidence base across two gatekeeper runs.

2. **Scope the F-13 universal rather than delete it or name the exception.**
   *Chosen:* insert "named above" (+12 B). *Rejected:* deleting the sentence, which
   would remove a true subset claim and lose the appendix self-description convention
   that appA/appB/appC/appF carry. *Rejected:* adding "Appendix E states one,
   Assumption~\ref{ass:sqrt-mod}", which would require adjudicating whether appF,
   appG, appI, appJ, appK, appL and appH each introduce a new physical element — a
   judgement this package has not made and should not make inside a wording
   correction. Scoping avoids that adjudication entirely, because the scoped claim
   covers only A-D.

3. **Leave the norm sentence unscoped.** The generic "If an appendix appears to do
   so" is the book's discipline and is not the defect. Narrowing it would weaken the
   rule; deleting it would remove the only forward-looking statement in the section.
   Rejected: scoping it too.

4. **Wording of the F-24 replacement.** *Chosen:* "no value of `c_\star` is fixed in
   the book", bounded to the book and sourced to appE L180 and appH L11361.
   *Rejected:* "no value of `c_\star` is adopted anywhere in this manuscript" — an
   earlier draft of this proposal. It was rejected because it would introduce a fresh
   unqualified manuscript-wide universal into the very chapter being corrected for
   one, even though postcheck P2 verifies it. *Rejected:* a variant that keeps the
   phrase "the values ... both appear", which cannot be made true. *Rejected:*
   deleting the clause with no replacement, which is smaller but discloses nothing and
   leaves the reader without the one true fact the sentence exists to convey.
   **The gatekeeper may prefer the deletion variant; it is strictly smaller and
   strictly safer. The chosen variant is preferred only because it preserves the
   sentence's disclosure function.**

5. **Do not bundle F-04, F-15 or F-46.** All three name ch17 in pass 5, all three are
   MINOR, none was among the ten claims the verification pass examined, and none is in
   routing-queue item (3). Bundling them would put unverified findings into a
   verified package. Recorded under "Remaining open step" instead.

6. **Do not act on the D / D1 discrepancy.** CLAUDE.md hard rule 1 says "D1"; ch17
   L339 says "Problem D". This is pass-5 F-46. Changing it would touch a status-
   bearing label ("Problem~D stays OPEN and CRITICAL PATH" at ch17 L757), which hard
   rule 2 forbids without author approval for that exact change.

7. **Severity of F-13: MINOR.** Stated with reasons and with the MAJOR
   counter-argument recorded, rather than inheriting pass 5's upgrade or the
   verifier's MINOR-MAJOR band.

## Milestone assessment

**M3 / `PRIOR-CLAIM-ERROR`.** Both defects are prior claims about the manuscript that
are not true of it, and one (F-24) is a materially false statement inside the chapter
that controls scope and status. `.claude/commands/run-cycle.md` L139 routes this class
to the researcher as a proposal to be integrated after an `ACCEPT`. Proposal 352, the
immediately preceding integration, was the same class
(`reports/ledger.md` L11455). No other milestone trigger applies: no scope change, no
structural change, no label change, no new assumption.

## Status-label recommendation

**None. No label change is proposed and none was made.**

The critical-path list was re-derived from the agenda chapter on this task and is
tabulated above: 8 critical-path (B, C, D, A, E, F, G, N) and 3 optional (H, I, J),
consistent with CLAUDE.md hard rule 1. Neither defect touches a problem entry, a
status line, a priority or a completion classification.

Measured, not asserted: inside `chapters/ch17-agenda.tex` the byte counts of the label
strings are identical PRE and POST — `OPEN` 16/16, `CRITICAL PATH` 11/11,
`PROGRAMME CONDITIONAL` 2/2, `COMPLETION` 0/0, `Status:` 0/0, `Priority:` 0/0,
`Completion:` 0/0. These are string counts inside one chapter, **not** the
book-wide problem census; I did not recount the problem-ledger appendix and make no
claim about it. `reports/ledger.md` L11461 records the book-wide figures as of the
last integration (OPEN 11, CRITICAL PATH 22, PROGRAMME CONDITIONAL 118, Completion 11);
those are quoted from the ledger, not re-measured by me.

## Author decision needed

**None.** In particular, the write-scope question that blocks proposal 353 **does not
arise here**: postcheck P5 measures that the only file in the compiled book that
differs is `chapters/ch17-agenda.tex`, and no file in `frontmatter/`, `figs/`, `bib/`
or the book root is touched. The integrator can apply this package inside the existing
`chapters/` write scope.

## Remaining open step

For the two findings in this package: **nothing**. Both corrections are complete,
certified and ready for integration.

Recorded as open, not acted on:

1. **The residual tension F-13 exposes.** ch17's own rule, L810-L811 - 'do so, the hypothesis belongs in the main text or it does not' / 'belong in the book.'
   says a new physical hypothesis in an appendix belongs in the main text.
   `ass:sqrt-mod` is in appE. This package scopes the descriptive claim so the chapter
   no longer denies it, but it does **not** resolve whether the assumption should be
   moved, re-scoped, or left where it is. Resolving that would move or restate an
   assumption, which is outside an M3 wording correction and would need its own
   package. **Routing candidate.**
2. **appD carries no self-description sentence** of the kind appA, appB, appC and appF
   carry. The scoped universal is supported for appD by scan (zero hypothesis
   vocabulary over 123 lines) rather than by a self-description. If the author wants
   the scoped claim to be self-supporting, appD would need its own sentence — a
   separate change.
3. **ch17 L804-L805 places appB "at the thickness used in Chapter~6"** while appB L5
   says "Chapters~6, 11, and~12". Incomplete, not false. Not acted on.
4. **Three ch17 MINOR findings from pass 5 remain unverified and unbundled:** F-04
   (ch02 L378 versus ch17 L497), F-15 (ch17 L716-L718 and ch16 L131-L133, two
   assumption inventories), F-46 (ch17 uses both "D" and "D1"). None was examined by
   the verification pass. **Routing candidates for the orchestrator.**
5. **The verify report's appH citations are stale by +10 past PRE L4469.** Any future
   package citing appH must re-anchor on content. This package re-anchored: its appH
   citations are L11360, L11361 and L11362, measured on the live file.

## Special instructions for the gatekeeper

**Scope limits — what must not be asserted.**

- Do not assert that either correction changes a completion criterion, a scope
  statement, an assumption, a definition or a bridge axiom. It changes none. The
  displayed criterion equation `eq:gap-H` is byte-identical (postcheck P4c, 155 B,
  sha1 `9f13fe9fe8109240e7bc98da548175d2c3c7fe42`).
- Do not assert that the F-13 fix narrows the book's discipline. The norm sentence at
  ch17 L809-L811 is byte-identical and remains generic; verify this yourself.
- Do not assert that appE through appL are free of new physical elements. The scoped
  sentence says nothing about them.
- Do not assert that `c_\star` has been computed or that Problem H advanced.

**What to re-check.**

1. Re-run `cites_354_r1.py` and `cites2_354_r1.py`. Each prints its list length (43
   and 18) before the verdict, so a check that parsed nothing cannot report success.
   Two earlier passes in this chain reported false CLEAN results from checks that
   parsed nothing. Together the two scripts verify all 61 citations in this proposal.
2. Re-run `verify_354.py` and confirm `MANUSCRIPT 'c star' hits total: 8` and that the
   only manuscript hit for `c_\star=1` is ch17 L580. Note the naive substring test
   also matches ch17 L581, because `c_\star=1/(2\pi)` contains `c_\star=1` as a
   prefix; the negative-lookahead variant in the script is the decisive one.
3. Re-run both certificates and difference them against each other rather than against
   any figure in a report. The baseline run is included precisely so the overfull and
   page figures are measured in one harness.
4. Check `escape_survival` as described under "Notes on the kit output": a non-empty
   map for NEW1 is expected and every entry is an intended content change.
5. **The verify report's appH line numbers are stale by +10.** If you re-derive
   anything from appH, use L11360-L11362, not L11350-L11352.
6. Weigh the F-13 severity yourself. I argue MINOR and record the MAJOR counter-
   argument; I am not asking you to adopt my label.
7. Decision 4 offers a strictly smaller deletion variant for F-24. If you prefer it,
   say so and I will regenerate; the guards, certificate and postcheck all re-run
   mechanically.