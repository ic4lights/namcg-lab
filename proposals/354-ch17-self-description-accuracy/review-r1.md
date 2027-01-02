VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: first | OPEN: 0/1

## Verdict

The two edits are correct, safe and confined to `chapters/ch17-agenda.tex`; they change no status, priority, completion classification, criterion, programme-scope statement or assumption, and F-24 is a genuine false claim in the agenda chapter - but the proposal's own evidence record contains one materially false exhaustive statement ("the only numerical relation in the manuscript is ...") classified as **Established**, which must be narrowed before the package record is clean.

## Source reading

**Digest + targeted reads. Not a full scan.** Protocol 3(c) is not triggered (no definition, assumption, programme-scope statement or status passage changes) and this is not the fifth integrated item since the discharge, so the dispatch instruction is correct and I do not claim a full scan.

Digest status: `scratch/digest.md` is **current**, verified independently rather than by `--check`. `python scripts/make_digest.py --check` prints `DIGEST CURRENT`, which per the standing memory note is vacuous on this permanently-dirty tree, so I pinned by hash instead: the digest records `chapters/ch17-agenda.tex` as `(unchanged, 811 lines)` with hash `d21372c7cf79`, and the live file's sha256 first 12 hex is `d21372c7cf79` (811 CRLF lines, 0 bare LF, 40850 B, sha1 `6da033e1db39ac3b0a5363af4c6d7b52ae972359`). `chapters/appH-microscopic-proofs.tex` is marked `(CHANGED, 12023 lines)`, matching the live 12023 CRLF / 1886101 B / sha1 `2facdcda4aeea6198a92bbae25f39228d3232d27`. `dirty-chapters: yes` comes from the accepted, build-verified proposal-352 integration awaiting the author's commit; per `.claude/commands/run-cycle.md` L275-L278 that is not itself a scan trigger.

Read in full by me: `CLAUDE.md`; `MILESTONE.md` (all 52 lines - the researcher disclosed it could not read this, so its M3 quotation rests on `run-cycle` alone; I supply the missing check below); `chapters/ch17-agenda.tex` L118-L126, L336-L345, L387-L389, L411-L413, L420-L422, L430-L460, L491-L493, L514-L516, L535-L545, L560-L609, L613-L615, L753-L760, L793-L811; `chapters/appE-rar-bridge.tex` L1-L12, L158-L200, L244-L256; `chapters/appH-microscopic-proofs.tex` L1-L10, L11245-L11274, L11352-L11368; `chapters/appA-seeley-dewitt.tex`, `appB-modular.tex`, `appC-integrator.tex`, `appD-empirical.tex`, `appF-field-equation.tex`, `appG-sector-entropy.tex`, `appI-gaia-wide.tex`, `appJ-summary.tex`, `appK-endomorphism.tex`, `appL-coupling.tex` (headings and first 12 lines, plus whole-file scans); `scratch/scan-3a/verify-pass5-major.md` L18-L31, L270-L336, L504-L525; `reports/ledger.md` L11450-L11472; `.claude/commands/run-cycle.md` L96-L106, L135-L143, L244-L290; `namcg-book7.tex`; `proposals/354-ch17-self-description-accuracy/gen_354_r1.py`, `cert_354_r1.py`, and the saved certificate outputs.

Not read: `scratch/scan-3a/pass-5.md` (neither of us read it linearly); the remaining ~95% of `appH-microscopic-proofs.tex` (12024 lines) beyond the ranges above.

## Claim under review

**Original target.** Accuracy, not derivation. Two confirmed defects in the chapter CLAUDE.md hard rule 1 names as controlling scope and status:

- **F-24.** `chapters/ch17-agenda.tex` L580 - 'and not from galaxy data. The values \(c_\star=1\) and' / L581 - '\(c_\star=1/(2\pi)\) both appear in this manuscript; neither is' asserts a two-valued `c_\star` convention that the manuscript does not contain. `Status: OPEN. Priority: OPTIONAL within the phenomenological scope.` for Problem H (`chapters/appH-microscopic-proofs.tex` L11249 - 'Status: OPEN. Priority: OPTIONAL within the phenomenological scope.'), matching `chapters/ch17-agenda.tex` L538 - '\emph{OPEN; OPTIONAL research within the theory.} The claim given'. **H is not critical path**, so F-24 sits outside the critical-path set.
- **F-13.** `chapters/ch17-agenda.tex` L808 - 'the RAR, simple MOND, and baryons-only. None of the appendices' / L809 - 'introduces a new physical hypothesis. If an appendix appears to' states an unqualified universal immediately after an enumeration naming four of twelve appendices. This is inside `\section{Bridge to the appendices}` (L799 - '\section{Bridge to the appendices}'), which is not a problem criterion.

**Proposal target.** Two in-line replacements, +107 B and +1 source line, one file. No status, priority, completion classification, criterion, assumption, definition or bridge axiom changes. No file outside `chapters/`.

## Checks performed

**Reproduction pack - re-run, not read.** All under `scripts/run_capped.py` with explicit caps; every run terminated, none capped, nothing left running.

| check | result |
|---|---|
| `python scripts/payload_kit.py selftest` | `SELFTEST PASS (23 positive controls fired)` - live control, not a DEAD control |
| `needle_354_r1.py` | reproduces every recorded invariant exactly: `compiled-book file set: 33 files`; naive `c_\star=1` 2 hits; lookahead 1 hit (ch17 L580); spaced form 0; `g_s=\kappa` with no factor 0; numeric assignment 2; `both appear in this manuscript` 1; `None of the appendices` 1 - all in `chapters/ch17-agenda.tex` |
| `cites_354_r1.py` | `citations checked: 43   OK: 43   BAD: 0`, `ALL CITATIONS OK`; list length 43 printed, so the test is not vacuous |
| `cites2_354_r1.py` | `part-2 citations checked: 18   OK: 18   BAD: 0`, `ALL PART-2 CITATIONS OK`; length 18 printed |
| `postcheck_354_r1.py` | `ALL POST CHECKS PASS`, including P2 `numeric c_star assignments book-wide in the POST state: 0`, P4c `eq:gap-H` 155 B / `9f13fe9fe8109240e7bc98da548175d2c3c7fe42` identical, P5 `files outside chapters/ that differ: NONE` |
| `consistency_354_r1.py` | `CONSISTENCY FAILURES: 0`, `CONSISTENCY PASS` |
| `accounting_354_r1.py` | `ACCOUNTING FAILURES: 0`, `ACCOUNTING PASS`, `stray files: NONE` |
| `cert_354_r1.py` (candidate) | re-run, 20.5 s: `rc=[0,0,0,0]`, 0 undefined citations, 0 undefined references, 0 multiply defined, 0 bibtex `Warning--`, Overfull total 1 / >2.0pt **0** / max 0.245pt, 734 pages, 5075316 B, both probes 1, `git diff --check` rc=0, trailing-space control FIRED, scratch removed, `CERT PASS` |
| `cert_354_r1_baseline.py` | re-run, 20.8 s: identical harness, 734 pages, 5075022 B, Overfull total 1 / >2.0pt 0 / max 0.245pt, `CERT PASS` |

**Independent re-derivation of the splice** (I did not re-run `gen_354_r1.py`, which writes into the proposal folder; I reproduced its result from the bytes instead). `ch17-spliced-r1.tex` is 40957 B, sha1 `6437b15a88b238c3d1fd60528e7f54d7524be3c5`, 811 CRLF, 0 bare LF, no BOM. It satisfies `post == pre.replace(OLD1,NEW1).replace(OLD2,NEW2)` exactly; `OLD1`/`OLD2` occur once each in PRE and are gone from POST; `NEW1`/`NEW2` occur once each in POST; `len(OLD1)=117`, `len(NEW1)=212`, `len(OLD2)=61`, `len(NEW2)=73`; delta `+107` bytes and `+1` line. A line-level diff shows **exactly nine changed lines** and nothing else. The `eq:gap-H` block (PRE L571-L578) is byte-identical at 155 B / `9f13fe9f...`.

**PRIORITY 1 - no label, criterion, scope or assumption moves.** Verified from the bytes, by token census over the whole chapter PRE vs POST:

```
OPEN 16/16   CRITICAL PATH 11/11   PROGRAMME CONDITIONAL 2/2   COMPLETION 0/0
Status: 0/0   Priority: 0/0   Completion: 0/0   OPTIONAL 5/5
assumption 15/15   Assumption 34/34   hypothesis 3/3   definition 1/1
bridge axiom 0/0   criterion 6/6   scope 24/24   requires 6/6
Problem~H 4/4   \chapter 1/1   \section{ 9/9   \paragraph{ 21/21   \label 18/18
\eqref 27/27   \cite 1/1
\ref{ 95 -> 96   (the single added \ref{app:rar-bridge})
```

The only count that moves is `\ref{`, by the one added reference. The criterion sentence, `eq:gap-H`, the discipline sentences at L584-L588 and L590-L596, the enumeration at L802-L807 and the norm sentence at L809-L811 are all byte-identical. **Confirmed: no status, no priority, no completion classification, no criterion, no assumption, no definition, no bridge axiom.**

On "scope statement" specifically: the F-13 sentence is a *descriptive* claim about the book's contents, not a programme-scope statement of the kind CLAUDE.md hard rule 1 and the ledger use (`scope-limited Presentation-B model`, `OPTIONAL within the phenomenological scope`). Narrowing it does not narrow any problem's scope, and the generic normative rule at L809-L811 - which is the book's actual scope discipline - is byte-identical. I therefore judge that it is not a scope statement in the rule sense, and that 3(c) is not triggered. That is my judgement, stated so it can be checked.

**PRIORITY 2 - F-24 confirmed independently.** Repository-wide walk of 26051 files for six spellings of the symbol (`c_\star`, `c_{\star}`, `c_\ast`, `c^{\star}`, spaced `c _ \star`, literal `c_star`): 1877 hits, of which **8 in `chapters/`** and 0 in `frontmatter/`, `figs/`, `bib/` or the book root. The 8 manuscript hits are exactly as claimed: `chapters/appE-rar-bridge.tex` L250 (two on one line), `chapters/appH-microscopic-proofs.tex` L11362 (one), `chapters/ch17-agenda.tex` L577, L579, L580, L581, L584 (five). Restricted to the 35 manuscript `.tex` files, `c_\star=1` matches naively at ch17 L580 and L581 (the latter only as a prefix of `c_\star=1/(2\pi)`); the negative-lookahead variant leaves **exactly one manuscript hit, ch17 L580 - the claim itself**. The spaced form `c_\star = 1` (>=1 space each side) returns **0**. `g_s=\kappa` with no factor returns **0**. In the POST state, numeric assignments to `c_\star` book-wide: **0**. **F-24 CONFIRMED.**

**PRIORITY 3 - the two claimed errors in `scratch/scan-3a/verify-pass5-major.md`. BOTH CONFIRMED. The researcher is right on both.**

*(a) Stale appH line numbers.* The report cites `scratch/scan-3a/verify-pass5-major.md` L322 - '`chapters/appH-microscopic-proofs.tex` L11350 - \(g_s\sim\kappa_{\mathrm{IR}}/(2\pi)\) in' and L323 - 'L11352 - \(g_s=c_\star\kappa_{\mathrm{IR}}\) in Chapter~\ref{ch:agenda} before claiming'. On the live file those exact strings are at **L11360** and **L11362**, a +10 shift. Its L325 - 'appH L11351-L11352 explicitly calls g_s = c_star kappa_IR the undetermined factor' is likewise now L11361-L11362. Its appH pin is stale too: the report records at L507-L508 '1885536 bytes, sha1 5e68dd9d80bbf9fbd7120147bc2b0f86c6f0af56, 12013 CRLF lines'; the live file is 1886101 B / `2facdcda4aeea6198a92bbae25f39228d3232d27` / 12023 CRLF, which is byte-for-byte the POST-352 pin recorded at `reports/ledger.md` L11457, and `reports/ledger.md` L11465 - 'PRE L4646-L12013 plus 10' - predicts exactly this shift for both cites. The report's ch17, appE and appL citations are **not** shifted; I re-verified every one at its stated line (ch17 L579/L580/L581/L584, appE L161/L174/L179/L189/L250, appL L1/L4/L23).

*(b) Count versus line list.* The report says at L314 'There are **8 occurrences in 3 files**' and then lists at L315 'ch17 L577, L579, L580, L581, L584; appE L250; appH L11352' - **7 lines**. My independent scan reconciles it exactly: 8 occurrences over 7 lines, because `chapters/appE-rar-bridge.tex` L250 - '\(g_s=c_\star\kappa_{\mathrm{IR}}\) and \(c_\star\) fixed by the' carries two. The count 8 is right; the list is short one occurrence. Note the list also carries the stale appH number, so it has two defects that partly conceal each other.

**PRIORITY 4 - F-13 and the new evidence.** All verified verbatim:

- `chapters/appA-seeley-dewitt.tex` L5 - 'It introduces no new physical hypothesis. Conventions follow'
- `chapters/appB-modular.tex` L5 - 'Chapters~6, 11, and~12. It introduces no new physical hypothesis.'
- `chapters/appC-integrator.tex` L5 - 'in Chapter~15. It introduces no new physical hypothesis. The force'
- `chapters/appF-field-equation.tex` L6 - "Einstein's equation. It introduces no new hypothesis." (note: 'no new hypothesis', not 'no new physical hypothesis' - the proposal quotes it correctly)
- 12 appendix chapter files `appA`-`appL`, 12 `\chapter` commands, one each. `chapters/ch17-agenda.tex` mentions `Appendix~A`, `~B`, `~C`, `~D` once each and `Appendix~E` through `~L` **zero times each**.
- `chapters/appE-rar-bridge.tex` L161 - '\begin{assumption}[Square-root modular response]' is the **only** `\begin{assumption}` in any appendix; the other 16 are in `ch03`-`ch14`.
- `chapters/appD-empirical.tex`: zero regex hits for `assum|conjectur|hypothes|postulat|ansatz|new physical` over all 123 lines; no self-description sentence; title at L1 - '\chapter{SPARC Rotation Curves: A Coefficient-Level Consistency Check}'; closest analogue at L29-L30 - 'computed from the SPARC mass models. No additional galactic parameters are introduced.'
- `chapters/appL-coupling.tex` L1 title '(Outside the Proved Chain)', L4 self-scope, L22-L23 - '\(\gamma\) are free. No equation in the monograph fixes them.'

**Evidence neither report records, which I found and which cuts against the researcher's MINOR.** `chapters/appE-rar-bridge.tex` L9 - 'conjecture whose failure would leave Appendix~\ref{app:empirical}' inside L4-L10: 'This appendix states the strongest logical contact ... It does not solve Problem~H. It does not derive \(g_\dagger\) from \(\Phi^I{}_A\). It replaces an unspecified \(\mu_{\mathrm{ent}}\) with a single modular conjecture whose failure would leave Appendix~\ref{app:empirical} as a coefficient ranking and nothing more.' So appE does not merely *carry* a formal `\begin{assumption}` environment - **it says in prose that it introduces a modular conjecture**. The universal is false on appE's own self-description, not only on an environment count.

**PRIORITY 5 - write scope. CONFIRMED, and 354 does not carry 353's question.** `namcg-book7.tex` declares 32 `\include` targets (0 `\input`); with the book root that is 33 files, and the transitive closure through `chapters/ch01-geometrogenesis.tex` is 35. Exactly **5 files outside `chapters/`** are compiled: `figs/fig01-scalar-vs-gr.tex`, `figs/fig02-derivation-spine.tex`, `frontmatter/notation.tex`, `frontmatter/preface.tex`, `namcg-book7.tex`. A needle scan of all 35 for both defective strings and for `c_\star` returns **zero hits in those five**; all 13 hits are in `chapters/appE`, `chapters/appH` and `chapters/ch17`. `postcheck_354_r1.py` P5 re-run: `files in the compiled book that differ: ['chapters/ch17-agenda.tex']`, `files outside chapters/ that differ: NONE`. The only new token is `\ref{app:rar-bridge}`, defined once at `chapters/appE-rar-bridge.tex` L2 and used twice PRE (`appH` L11361, L11471), now three times; no new label, no duplicate. Stale-passage scan over all 35 book files for `two-valued`, `both appear`, `1/(2\pi)`, `None of the appendices`, `introduces a new physical hypothesis`, `no new physical hypothesis`, `no new hypothesis`: every hit is in `chapters/`, and none depends on the corrected clauses. **The correction reaches no file outside `chapters/`.** No BibTeX entry is added or changed (`\cite` count 1/1), so `scripts/citecheck.py` is not applicable to this package.

**PRIORITY 6 - residuals.** All three are honestly disclosed under "Remaining open step" and none is papered over: (1) the appE-assumption versus L810 norm-sentence tension, left open and routed; (2) appD's missing self-description, disclosed with its weaker scan-only support; (3) `chapters/ch17-agenda.tex` L805-L806 - 'at the thickness used in Chapter~6. Appendix~C records the' versus `chapters/appB-modular.tex` L5 - 'Chapters~6, 11, and~12.', incomplete not false. I also verified the D/D1 item the proposal declines to act on: `chapters/ch17-agenda.tex` L339 is `\paragraph{Problem D: ...}`, L345 does use `(D1)`, L754 uses `(D2)`, L757 - 'tested as such, but Problem~D stays OPEN and CRITICAL PATH and the'; the problem-ledger appendix has a single `\section{Problem D: local Lorentz}` at appH L8390 with L8394 - 'Status: OPEN. Priority: CRITICAL PATH.' So ch17 is not false, the variance is between the control documents and the manuscript, and hard rule 2 forbids touching it here. Correct call.

**Completion-criterion cross-check (mandatory).** I re-derived the problem inventory from `chapters/ch17-agenda.tex` and cross-checked it against the problem-ledger appendix. Eleven `\paragraph{Problem ...}` entries; the proposal's table is accurate on all eleven line numbers and status strings. Eight critical path (B L123, C L150, D L340, A L388, E L412, F L421, G L492, N L515) and three optional (H L538, I L599, J L614). The ledger appendix agrees: `Status: OPEN. Priority: CRITICAL PATH` at appH L4746 (B), L8158 (C), L8394 (D), L9695 (F), L10993 (G); `CRITICAL PATH for the matrix-derived label` at L16/L9442 (A, E) and L11684 (N); `OPTIONAL` at L11249 (H), L11375 (I), L11520 (J). This matches CLAUDE.md hard rule 1 at the full-GR / matrix-derived scope. **No discrepancy between the agenda and the ledger, and the package changes neither.**

## Findings

**MAJOR-1. Location:** `proposals/354-ch17-self-description-accuracy/proposal-r1.md` L13-L15 (Result), L183-L192 (Measurement 3), and Claim-classification row 2. **Finding:** the proposal asserts that "The only numerical relation in the manuscript is the proportionality `g_s\sim\kappa_{\mathrm{IR}}/(2\pi)`" and classifies it **Established (exhaustive machine scan)**. That is false as an exhaustive statement. **Reason:** the manuscript fixes `g_s` to a numerical or empirical value in six further places - `chapters/appD-empirical.tex` L20 - 'single scale fixed at the published value', L55, L65 - 'the free fit returns', `chapters/appE-rar-bridge.tex` L184 - 'the   empirical comparison, setting \(g_s=g_\dagger\) reproduces', `chapters/ch13-cores-galaxies.tex` L281 - 'The default scale is the published SPARC value', and `chapters/appH-microscopic-proofs.tex` L11259-L11260 - 'against SPARC with \(g_s\) fixed to the empirical value'. My scans for `g_s = <non-backslash>` return 8 manuscript hits, not 1. **This does not touch the finding or the edit**: F-24 stands on the *absence* of `c_\star=1` anywhere, which I confirmed independently, and the replacement text makes no exhaustiveness claim about `g_s` - it claims only that "no value of \(c_\star\) is fixed in the book", which is true, since `g_\dagger` fixes `g_s` in SI units and `chapters/appE-rar-bridge.tex` L185-L186 - 'this identification is phenomenological and does not determine \(g_s/\kappa_{\mathrm{IR}}\)' says so explicitly, while `\kappa_{\mathrm{IR}}` itself is unfixed (appE L177-L178). **Required action:** narrow the sentence in the Result section, in Measurement 3's heading and in Claim row 2 to what is actually established - the only relation that purports to fix the *order-one factor of `g_s` against `\kappa_{\mathrm{IR}}`* - and cite appE L184-L186 as the reason the empirical `g_\dagger` fixings do not fix `c_\star`. Corrected wording supplied under "Corrected snippet". No new physics or assumption is needed.

**MINOR-1. Location:** Decision 4, `proposal-r1.md` L576-L587. **Finding:** the stated reason for rejecting the variant "no value of `c_\star` is adopted anywhere in this manuscript" - that it "would introduce a fresh unqualified manuscript-wide universal into the very chapter being corrected for one" - does not distinguish it from the chosen variant "no value of `c_\star` is fixed in the book", which is the same kind of unqualified book-wide universal. **Reason:** I verified the chosen one is *true* in the POST state (0 numeric `c_\star` assignments book-wide) and is sourced to `chapters/appE-rar-bridge.tex` L250 - '\(g_s=c_\star\kappa_{\mathrm{IR}}\) and \(c_\star\) fixed by the' and `chapters/appH-microscopic-proofs.tex` L11361 - 'Appendix~\ref{app:rar-bridge} with the undetermined factor', so this is not a repeat of the defect being corrected. The reasoning, however, is inconsistent as written. **Required action:** none for integration. Restate the distinguishing reason (`fixed` rather than `adopted`, and exhaustively verified by the same scan that establishes F-24) or drop the comparison.

**MINOR-2. Location:** "Change 1 - Anchor", `proposal-r1.md` L368-L390. **Finding:** "The replacement span is the three source lines ch17 L580-L582" together with the byte figures 117 B / 212 B is imprecise. **Reason:** the kit anchor `OLD1` begins mid-L580 at `The values`, so it is 117 B, whereas the displayed three-line block is 143 B and the displayed four-line replacement is 238 B. The *delta* is +95 B either way and the resulting POST is byte-identical either way (the 26-byte prefix 'and not from galaxy data. ' is common to both), so there is no splice risk - but an integrator reading the byte figures against the displayed block would find the numbers do not match. **Required action:** none for integration; state that 117/212 are the kit anchor lengths, not the displayed line-block lengths.

**MINOR-3. Location:** "Source reading", `proposal-r1.md` L100-L104. **Finding:** the proposal discloses that it neither read `scratch/digest.md` nor ran `make_digest.py --check`, and that it could not read `MILESTONE.md`. **Reason:** CLAUDE.md source-reading step 1 asks for the digest first. Harmless here - I verified the digest is current by hash and reproduced every substantive figure the probes would have produced - but the M3 label then rests on `run-cycle` alone. I read `MILESTONE.md` and confirm trigger 3, L17-L18 - 'Finds that an **already merged or accepted claim is wrong** (error in a merged paragraph, a sign/factor error, a false implication).' **Required action:** none; recorded so the orchestrator knows the M3 code is now independently grounded.

**On the F-13 severity, my own view (the dispatch asked me not to inherit either label): I file it MAJOR, not MINOR.** The researcher's four reasons are real and I do not dismiss them, but three facts outweigh them. (i) appE's own opening paragraph says it "replaces an unspecified `\mu_{\mathrm{ent}}` with a single modular conjecture" (`chapters/appE-rar-bridge.tex` L9), so the universal is contradicted by appE's self-description, not merely by a formal-environment count - the "true subset claim with a missing restrictor" framing is weaker than the proposal presents it, because the excluded appendix asserts the opposite of the predicate. (ii) The assumption is load-bearing *inside the same chapter*: `chapters/ch17-agenda.tex` L588 - 'Assumption~\ref{ass:sqrt-mod}.' and L586-L588 - 'reproduces the retired \(\nu_{\mathrm{exp}}\) and kills', with appE L189-L190 - 'Assumption~\ref{app:rar-bridge} is the missing sentence of Problem~H. It is not implied by Theorem~\ref{thm:mT}.' An agent told "no appendix introduces a new physical hypothesis" would not audit appE, which is precisely the propagation mechanism the proposal invokes for F-24 in the same chapter; applying two different standards to two false self-descriptions in one chapter is the inconsistency. (iii) The residual it exposes is live, not cosmetic: after the fix, the generic rule at POST L810-L812 - 'do so, the hypothesis belongs in the main text or it does not' / 'belong in the book.' - still binds appE and is still violated, and the package correctly leaves that open. **This does not change the verdict, the repair or the disposition**: the +12-byte restrictor is the right minimal fix, Decision 2's refusal to name the exception is right (it would require adjudicating appF-appL inside a wording correction), and Decision 3's refusal to narrow the norm sentence is right. Severity here is a record label, not a call for a bigger edit.

**No blocking findings.**

## Scope of what is established

**Proved, established by exhaustive machine scan and verbatim quotation (not conditional):**

1. `c_\star=1` occurs in the 35-file manuscript exactly once outside the claim's own prefix artefact - `chapters/ch17-agenda.tex` L580. The spaced form occurs 0 times. `c_\star` occurs 8 times in 3 files. In the POST state, 0 numeric assignments to `c_\star` exist book-wide.
2. `chapters/ch17-agenda.tex` L580-L581 is therefore false as to `c_\star=1`. **DERIVED**, and the correction is **DERIVED** from appE L174/L179-L180 and appH L11360-L11362 with no new assumption.
3. appE introduces `ass:sqrt-mod` (`chapters/appE-rar-bridge.tex` L161), the only `\begin{assumption}` in any of the 12 appendices, and self-describes as introducing "a single modular conjecture" (L9). The unqualified universal at ch17 L808-L809 is therefore false. **DERIVED.**
4. appA L5, appB L5, appC L5 carry "It introduces no new physical hypothesis."; appF L6 carries "It introduces no new hypothesis."; appD carries no such sentence and zero hypothesis vocabulary. ch17 names A-D of 12 appendices. **Established by verbatim quotation and whole-file scan.**
5. Both edits touch no status, priority, completion classification, criterion, assumption, definition or bridge axiom; the only token-count change in the chapter is `\ref{` 95 -> 96. `eq:gap-H` byte-identical at 155 B / `9f13fe9f...`. **Established by byte census.**
6. The correction reaches no file outside `chapters/`; the compiled book gains no undefined reference, no overfull box above 2pt and no page. **Established by two re-run out-of-repo certificates against a re-run baseline in the same harness.**
7. Both errors the researcher claims in `scratch/scan-3a/verify-pass5-major.md` are real: its appH cites are stale by +10 (L11350/L11352 -> L11360/L11362, with a stale 1885536 B / `5e68dd9d...` / 12013-line pin against the live 1886101 B / `2facdcda...` / 12023-line POST-352 pin), and its "8 occurrences in 3 files" list carries 7 lines because appE L250 holds two. **Established.**

**Conditional / judgement, not established:**

8. The scoped claim "None of the appendices named above introduces a new physical hypothesis" is true for appA, appB and appC by self-description, and for appD only by scan (no self-description sentence, zero hypothesis vocabulary). The proposal records this asymmetry itself (Claim row 8, "Weaker than 7"). Acceptable for a 12-byte restrictor; not a proof about appD's contents.
9. The F-13 severity label. My view is MAJOR, the researcher's is MINOR, pass 5 upgraded to MAJOR and the verification pass offered MINOR-MAJOR. This is a judgement, recorded as such, and it changes no action.

**Open, and correctly left open by this package:**

10. Whether `ass:sqrt-mod` belongs in the main text under ch17's own rule. **PROGRAMME-CONDITIONAL in the sense that it is unresolved, not that it is closed.** The package scopes the descriptive claim so the chapter no longer denies it; it does not resolve the tension, and I endorse that: resolving it would move or restate an assumption, outside an M3 wording correction. **Routing candidate.**
11. appD's missing self-description sentence; the ch17 L805-L806 appB chapter-range incompleteness; the D/D1 naming variance against CLAUDE.md hard rule 1 and `MILESTONE.md` trigger 1; and the three unbundled ch17 MINORs F-04, F-15, F-46. All disclosed, none acted on, all correctly outside this package.
12. **Nothing in this package advances, closes or narrows any problem.** Problem H remains `Status: OPEN. Priority: OPTIONAL within the phenomenological scope. Completion: PROGRAMME CONDITIONAL.` (appH L11249-L11251). The eight critical-path problems are untouched. No label change is proposed, and none was made.

**Avenues that could still favour the infrared / full-GR derivation, ranked** (per the 2026-10-15 directive; none originates here, and none is a defect of this package):

- **(most promising) Resolve routing item 10** - whether `ass:sqrt-mod` moves to the main text, is restated in ch17, or stays in appE under an explicit scope qualifier. This is the only live logical tension the package exposes, it is inside the Problem H criterion chain, and appH L11359-L11363 already names the concrete work ("reconcile the convention `g_s\sim\kappa_{\mathrm{IR}}/(2\pi)` ... with the undetermined factor `g_s=c_\star\kappa_{\mathrm{IR}}`"). Settling it would remove a standing inconsistency between the agenda chapter and the problem-ledger appendix.
- **Upstream gating problem B.** CLAUDE.md's derivation-first priority and the ledger both put B's fixed-volume stationarity ahead of dependent edges. Nothing in this package touches it; it remains the ranking priority.
- **Verify the remaining routing-queue items** (`reports/ledger.md` L11467 items 1, 2, 4, 5, 6), which are unbundled here by design.

## Recommended disposition

**Integrate the two manuscript edits as written, after the researcher narrows Finding MAJOR-1 in the proposal record.** Specifically:

- The two replacements in `chapters/ch17-agenda.tex` are correct, minimal, sourced, and verified against a re-run baseline certificate. Integrate them.
- Prefer the chosen F-24 variant over the deletion variant the proposal offers (Decision 4). It is not merely safer-by-disclosure: POST ch17 now states the `1/(2\pi)` convention accurately and attributes it, which is what `chapters/appH-microscopic-proofs.tex` L11359-L11362 tells the reader to reconcile against `g_s=c_\star\kappa_{\mathrm{IR}}` in Chapter 17. The deletion variant would leave appH's instruction pointing at a chapter that never mentions the convention.
- Do **not** extend the package: no scoping of the norm sentence, no naming of appE as an exception, no appD self-description sentence, no D/D1 edit. All are correctly excluded.
- Record in the ledger that the commissioned verification report `scratch/scan-3a/verify-pass5-major.md` carries stale appH line numbers past PRE L4469 and an internally inconsistent `c_\star` occurrence list, so that no later package re-anchors on L11350-L11352.
- Keep routing item 10 open; it is the substantive residue of this package.

## Corrected snippet

No new physics and no new assumption. Two edits to `proposal-r1.md` only; the manuscript text is unchanged.

**(a) Result section, replacing L13-L15.** Current: "The only numerical relation in the manuscript is the proportionality `g_s\sim\kappa_{\mathrm{IR}}/(2\pi)`, stated as a working convention that appE explicitly does not fix." Replace with:

```
The only relation in the manuscript that purports to fix the order-one
factor of \(g_s\) against \(\kappa_{\mathrm{IR}}\) is the proportionality
\(g_s\sim\kappa_{\mathrm{IR}}/(2\pi)\), stated as a working convention that
appE explicitly does not fix (appE L179-L180). Elsewhere the manuscript
fixes \(g_s\) to the empirical acceleration \(g_\dagger\) for comparison
purposes only (appD L20, L55, L65; appE L184; ch13 L281; appH L11259-L11260),
and appE L185-L186 states that this identification "is phenomenological and
does not determine \(g_s/\kappa_{\mathrm{IR}}\)". None of these fixes a value
of \(c_\star\), and \(\kappa_{\mathrm{IR}}\) itself is unfixed (appE L177-L178).
```

**(b) Claim-classification row 2.** Current: "The only numerical relation for `g_s` in the manuscript is `g_s\sim\kappa_{\mathrm{IR}}/(2\pi)`, a proportionality appE calls a working convention it does not fix | **Established**". Replace the claim cell with: "The only relation fixing the order-one factor of `g_s` against `\kappa_{\mathrm{IR}}` is `g_s\sim\kappa_{\mathrm{IR}}/(2\pi)`, a proportionality appE calls a working convention it does not fix; the empirical `g_s=g_\dagger` fixings do not determine `g_s/\kappa_{\mathrm{IR}}` (appE L185-L186) | **Established** (appE L174/L179-L180/L184-L186, appH L11259-L11260 and L11360, appD L20/L55/L65, ch13 L281, quoted)". Measurement 3's heading "what does appear" needs the same narrowing.

**(c) Optional, MINOR-1.** In Decision 4, after "even though postcheck P2 verifies it", add: "The chosen variant differs in that `fixed` is the word appE and appH themselves use (appE L250 'fixed by the calculation'; appH L11361 'the undetermined factor'), and the POST-state scan shows 0 numeric `c_\star` assignments book-wide, so the universal is verified rather than asserted."

**(d) Optional, MINOR-2.** In "Change 1 - Anchor", change "Replaces ch17 L580-L582 (117 B) with 212 B" to "Replaces the 117 B kit anchor beginning mid-L580 at `The values` and ending at L582 with a 212 B payload; the displayed three-line block is 143 B and the displayed replacement is 238 B, with the same +95 B delta and the same POST".
