# Proposal 180-conserved-stress-and-problem-ref-housekeeping, round 1

## Result

This is a correction and cross-reference package. It contains no new mathematics.

1. **Stress wording (M3 kind, same family as item 178).** Three merged sentences say that the entanglement stress is
   itself conserved or divergenceless:
   - appE L16: "a conserved extra tensor";
   - appJ L118: "a divergenceless entanglement stress";
   - ch18 L6: "a divergenceless entanglement stress".

   Theorem~\ref{thm:conservation} (ch11 L115-138) gives, under its three hypotheses, only
   \(\nabla^\mu(T^{\rm matter}+T^{\rm tensor}+\Tent)_{\mu\nu}=0\). It states "Separate conservation of any one summand
   is not implied" (ch11 L137). All three sites are real defects. Each is re-worded to the joint-conservation content,
   following the accepted item-178 text at appF L93-96 and ch01 L309-311. appJ L35 refers to the **total** stress
   ("The total stress (matter + tensor + entanglement) is divergenceless", followed by the displayed sum). It is not a
   defect and is left unchanged.
2. **Problem references.** A `\ref{sec:status-X}` prints the ledger section number, for example "L.9", not a problem
   letter. "Problem~\ref{sec:status-I}" therefore prints "Problem L.9". A full scan of `chapters/*.tex` for
   `Problem(s)~\ref{sec:status-*}`, any letter and allowing a line break, finds exactly 15 sites:
   - all 15 are `sec:status-I`;
   - none is in the problem-ledger appendix (`appH`), so nothing there is skipped;
   - none is in ch01, ch04 or appF;
   - all 15 are fixed.

   The fix uses the item-178 form "Problem~I (Section~\ref{sec:status-I})" with two context exceptions, P07 and P15
   (see the table).

No status, priority or completion label changes. The status vocabulary counts are identical PRE and POST in every
edited file.

## Target and status

- Frontier edges `CORR.appE-appJ-ch18-conserved-extra-stress` (rank 72, MINOR, M3 tier) and `CORR.status-I-ref-sites`
  (rank 73, HOUSEKEEPING). Both are ledger item-178 "Remaining follow-ups"; review-178-r2 Finding 3 is record-only.
- Problem I, read from the problem-ledger appendix `sec:status-I` (appH L4941) and ch17 L581-582: "OPEN; OPTIONAL
  falsifiable phenomenological extension". This package does not touch it.
- The stress wording bears on how the conservation result of `thm:conservation` is described in the summary
  (appJ), the RAR bridge (appE) and the conclusion (ch18). No critical-path problem (A, B, C, D1, E, F, G-derived, N)
  changes evidence or status.
- Classification: correction/housekeeping. It is neither DERIVED nor PROGRAMME-CONDITIONAL output.

## Source reading

Digest + targeted reads; this is not a full scan. I read the following:
- `thm:conservation` in full (ch11 L108-140);
- appE L1-45;
- appJ L20-50, L84-92 and L112-123;
- ch18 L1-24;
- appF L88-96 and ch01 L262-311 (the accepted item-178 wording);
- review-178-r2 L60-95;
- the two frontier edges;
- the ch17 Problem I paragraph (L581-593, L744-752);
- each of the 15 reference sites with about 4 lines of context, plus the `\section` structure of every edited file.

Other `conserv`/`divergence` hits in appE, appJ and ch18 were checked and are not defects:
- appJ L35 and L41: total stress.
- appJ L90: "compatibility with a covariantly conserved stress remain unresolved". This is a statement about the
  drag, not a conservation claim.
- ch18 L20: "covariant conservation of the total stress including T^ent".

The package changes no definition, assumption, scope statement or status passage. ch17 L593 is a cross-reference
inside the Problem I paragraph. It is not a scope sentence, and its text otherwise stays byte-identical, so protocol
3(c) is not triggered (the gatekeeper should confirm this).

## Research and reasoning

**Why the stress sites are wrong.** The theorem's conclusion is a single equation for the sum. With hypotheses 1-3
(diffeomorphism-scalar \(S_{\rm IR}\), Einstein equation `eq:EFE-total`, on-shell matter and condensate), Noether's
second theorem gives \(\nabla^\mu T^{\rm total}_{\mu\nu}=0\) only. \(\nabla^\mu\Tent_{\mu\nu}=0\) alone would also
need \(\nabla^\mu(T^{\rm matter}+T^{\rm tensor})_{\mu\nu}=0\) separately. That holds when matter and the tensor
sector decouple from \(S_{\rm ent}\), and the theorem excludes this by its last line. "Conserved extra tensor" and
"divergenceless entanglement stress" therefore overstate the theorem. The repair copies the qualifier the theorem
itself gives and introduces nothing new.

**Why the references are wrong.** `\label{sec:status-I}` sits after `\section{Problem I: dynamical origin of the
drag}` in the appendix that prints last. `\ref` yields that appendix's section counter, so the text reads
"Problem L.9". The "Problem~I (Section~\ref{sec:status-I})" form keeps the clickable pointer and prints the correct
letter. It is the form accepted at ch01 L279 in item 178.

**Per-site wording decisions.**
- P07, ch11 L332: the same section ("Exchange with matter") already carries the full form 6 lines earlier at L326,
  so the short "Problem~I" is used.
- P15, ch17 L593: the sentence sits inside `\paragraph{Problem I: dynamical origin of the drag.}` and says where the
  static-tail assumptions are *recorded*. "Section~\ref{sec:status-I}" is the accurate pointer there, and
  "Problem~I (Section ...)" would repeat the paragraph's own heading.
- All other sites use the full form.

**Not changed (checked, not a defect in this package's sense):**
- ch06 L67-68, "that is the content of Problems~A and~B in Appendix~\ref{sec:status-A}--\ref{sec:status-B}". The
  letters are already printed in words, and "Appendix L.1-L.2" is a standard way to cite appendix sections.
- The many "Problem~X (Section~\ref{sec:status-X})" and "Section~\ref{sec:status-X}" sites (for example ch01 L64,
  appE L179, ch04 L105) are already in the correct form.

Literature: none used or needed.

## Claim classification

| claim | class |
|---|---|
| `thm:conservation` concludes only joint conservation of the total stress (ch11 L127-137) | established (textual) |
| appE L16, appJ L118 and ch18 L6 assert separate conservation of the entanglement/extra tensor | established (textual) |
| appJ L35 concerns the total stress | established (textual) |
| `\ref{sec:status-I}` prints a section number (cert probe: "Problem I (Section" appears 14 times = 13 new full forms + ch01 L279) | established (compile) |
| exactly 15 `Problem~\ref{sec:status-*}` sites exist outside appH, 0 inside appH | established (scan, make180 step 5) |

## Proposed changes

The integrator should replace each file wholesale with its spliced file after re-checking the PRE pins. Every change
is an in-line replace-once. Nothing else in any file changes (make180 step 6 lists the changed PRE line ranges).

### Stress wording

**S1, `chapters/appE-rar-bridge.tex` L15-17** (`sec:appE-share`). The old text occurs once. Replace

```latex
NAMCG, after Theorems~\ref{thm:mT}--\ref{thm:conservation}, is
Einstein gravity plus a conserved extra tensor obtained by
varying an entanglement functional of baryonic regions. In a
```
with
```latex
NAMCG, after Theorems~\ref{thm:mT}--\ref{thm:conservation}, is
Einstein gravity plus an extra tensor obtained by varying an
entanglement functional of baryonic regions; under the hypotheses
of Theorem~\ref{thm:conservation} that tensor is conserved only
jointly with the matter and tensor stresses. In a
```
The next sentence, "static disk that statement has three immediate consequences, none of which uses SPARC.", is
kept. None of the three consequences (L21-30) or the fourth (L32ff) uses separate conservation.

**S2, `chapters/appJ-summary.tex` L117-118** (`sec:recovery-status`). Replace

```latex
gravity with a structural \(G_{\mathrm{eff}}\), a massless spin-2
sector, a divergenceless entanglement stress, and a consistent
```
with
```latex
gravity with a structural \(G_{\mathrm{eff}}\), a massless spin-2
sector, an entanglement stress that is divergenceless only jointly
with the matter and tensor stresses (Theorem~\ref{thm:conservation}),
and a consistent
```
L119, "regulation of the leading vacuum-energy term.", and everything after it are kept. appJ L33-43 (the total
stress) is untouched.

**S3, `chapters/ch18-epilogue.tex` L5-6** (opening paragraph). Replace

```latex
matrix order parameter to an infrared equation that is Einstein gravity
plus a divergenceless entanglement stress, with a structural heat-kernel
```
with
```latex
matrix order parameter to an infrared equation that is Einstein gravity
plus an entanglement stress, conserved only jointly with the matter
and tensor stresses (Theorem~\ref{thm:conservation}), with a structural heat-kernel
```
L7 onward is kept, including "That chain is complete only under the named assumptions ...".

### Problem references (every site; each old line occurs once in its file)

| tag | file : PRE line | old | new |
|---|---|---|---|
| P01 | appC-integrator : 168 | `requires the response calculation of Problem~\ref{sec:status-I},` | `... of Problem~I (Section~\ref{sec:status-I}),` |
| P02 | ch02-preliminaries : 486 | `in Problem~\ref{sec:status-I}. Because \(I(A:B)\) is built from` | `in Problem~I (Section~\ref{sec:status-I}). Because ...` |
| P03 | ch06-entanglement-equilibrium : 343 | `origin is Problem~\ref{sec:status-I}. It is flagged here so that` | `origin is Problem~I (Section~\ref{sec:status-I}). It is ...` |
| P04 | ch10-lorentz-locking : 415 | `connection remains Problem~\ref{sec:status-I}.` | `connection remains Problem~I (Section~\ref{sec:status-I}).` |
| P05 | ch11-conservation : 227 | `in Problem~\ref{sec:status-I}.` (before the blank line and `\begin{proposition}`) | `in Problem~I (Section~\ref{sec:status-I}).` |
| P06 | ch11-conservation : 326 | `Problem~\ref{sec:status-I}.` (before the blank line and "This is still not a model") | `Problem~I (Section~\ref{sec:status-I}).` |
| P07 | ch11-conservation : 332 | `calculation of Problem~\ref{sec:status-I}.` | `calculation of Problem~I.` (same section as P06) |
| P08 | ch11-conservation : 368 | `remains Problem~\ref{sec:status-I}.` | `remains Problem~I (Section~\ref{sec:status-I}).` |
| P09 | ch13-cores-galaxies : 408 | `part of Problem~\ref{sec:status-I}. Chapter~15 integrates a` | `part of Problem~I (Section~\ref{sec:status-I}). Chapter~15 ...` |
| P10 | ch14-dissipation : 29 | `dynamics, as required by Problem~\ref{sec:status-I}.` | `dynamics, as required by Problem~I (Section~\ref{sec:status-I}).` |
| P11 | ch14-dissipation : 150 | `nor the sign of \(\Gamma\); Problem~\ref{sec:status-I} states the` | `...; Problem~I (Section~\ref{sec:status-I}) states the` |
| P12 | ch14-dissipation : 199 | `dynamical calculation in Problem~\ref{sec:status-I} is supplied.` | `... in Problem~I (Section~\ref{sec:status-I}) is supplied.` |
| P13 | ch14-dissipation : 313 | `Problem~\ref{sec:status-I}. Observable consequences such as` | `Problem~I (Section~\ref{sec:status-I}). Observable ...` |
| P14 | ch14-dissipation : 363 | `    Problem~\ref{sec:status-I}, state the passivity condition.` | `    Problem~I (Section~\ref{sec:status-I}), state the ...` |
| P15 | ch17-agenda : 593 | `assumptions are recorded in Problem~\ref{sec:status-I}; no static-tail` | `assumptions are recorded in Section~\ref{sec:status-I}; no static-tail` |

The exact old and new byte strings, including the elided parts, are the raw strings in `edit180_r1.py` (`EDITS`,
`REFS`). The rest of each line is unchanged.

**Sites skipped:** none. **appH sites:** none exist (0 `Problem~\ref{sec:status-*}` in
`chapters/appH-microscopic-proofs.tex`), so nothing is left for the chain active there. ch01 L279, ch01 L268 and ch04
are already in the correct form from item 178 and are not touched.

Labels used (each verified as defined once by make180 step 3): `thm:conservation` (ch11 L116), `thm:mT` (ch07 L276),
`sec:status-I` (appH L4943). No new label is added.

### PRE / POST pins

| file | PRE sha1 / bytes | POST sha1 / bytes | spliced file |
|---|---|---|---|
| chapters/appE-rar-bridge.tex | 610044a67f19d5c1f5c40121b7b21698ed9137e6 / 13921 | ac5f76962a5ae3dd9f2743cc8d0c3afd92f1b8e5 / 14044 | appE-rar-bridge-spliced-r1.tex |
| chapters/appJ-summary.tex | 97d712d72c0ffeebd16a357b4421065ce8b4be4e / 5721 | 505a34f09c658e52121a2ec4636f471db4cef34f / 5814 | appJ-summary-spliced-r1.tex |
| chapters/ch18-epilogue.tex | f529a3690c924011463c8966791580a3f5c2b2f2 / 4319 | 6f32f4a39a3b130e6522d702e934e6427beedb15 / 4399 | ch18-epilogue-spliced-r1.tex |
| chapters/appC-integrator.tex | 223e0c4694449e2dd152143c4c284d8e8e3b3e22 / 7889 | 0a88b1f183299d732528804a08aa2fb1cd91aeb8 / 7901 | appC-integrator-spliced-r1.tex |
| chapters/ch02-preliminaries.tex | a3526d1fc2b9b617d2560d5c7ff68221b5c7e895 / 23615 | b009e50e31263479452dde65434c37eaa74e239b / 23627 | ch02-preliminaries-spliced-r1.tex |
| chapters/ch06-entanglement-equilibrium.tex | fa2221221e0c3ba7c8c1e1c22e38d11ac87af029 / 20170 | 693d82a1fe35cdf7d7b74c14e2476848246f9506 / 20182 | ch06-entanglement-equilibrium-spliced-r1.tex |
| chapters/ch10-lorentz-locking.tex | cc39a5baa3d692fd97b01bb8ba81b061c57cc2c4 / 18486 | 13aa049fead9528eaab0afeeac36d6d820813061 / 18498 | ch10-lorentz-locking-spliced-r1.tex |
| chapters/ch11-conservation.tex | eaba42f96af5dfef63604da73c0d8622d8d46708 / 18360 | ccb796f5ddebb7abc561b27c4172ded77806b827 / 18379 | ch11-conservation-spliced-r1.tex |
| chapters/ch13-cores-galaxies.tex | f305038a11bd66ccca103867375ad4567e5f5e04 / 17258 | 451b86f0592faf516fe54c919c8af9ed5650c13e / 17270 | ch13-cores-galaxies-spliced-r1.tex |
| chapters/ch14-dissipation.tex | b01bd8322474cda0ccc6297fa4ce1b00ea1bce81 / 17372 | f074631d092fb6b63cef70215fc0f320e1a5e7a1 / 17432 | ch14-dissipation-spliced-r1.tex |
| chapters/ch17-agenda.tex | 1a5fb39b47ff9e8eec0f7da349b1e048b1f764db / 39763 | 76e2d8bfbb938631eae3295fa3caef30097e6e34 / 39763 | ch17-agenda-spliced-r1.tex |

`git diff --stat 43100d5 --` over these 11 files prints nothing: each PRE equals HEAD 43100d5 and none is among the
dirty files (appF, appH, ch01, ch04, bib). The PRE pins were re-hashed after the certificate run.

## Verification scripts

All scripts live in the proposal folder. Run them from the repository root.

- `edit180_r1.py` applies the byte-level edits:
  - every old and new text is a raw string;
  - each PRE file is pinned by sha1 and length through `pk.read`;
  - every edit goes through `pk.replace_once` (exactly-once, byte accounting) and has a PRE line-number pin;
  - the stress-site stale phrases must occur exactly once in PRE and zero times after the edit;
  - a stale-text control checks that re-applying each of the 18 edits to POST is refused;
  - `Problem~\ref{sec:status-I}` must be absent from every POST file.
- `make180.py` runs the following checks, then writes the spliced files:
  1. kit `check_payload` on each of the 18 new blocks, with every positive control. Each block is guarded with its
     terminal CRLF so that the bare-LF control has a line ending to break; without it the control is vacuous on
     single-line blocks (observed and fixed).
  2. Backslash survival: the backslash-command multiset delta of each block is pinned to `+\ref` for S1-S3, `-\ref`
     for P07 and empty otherwise. One control eats a backslash from S1 and must fire.
  3. `\ref` resolution in all 11 POST files, plus single-definition pins for `sec:status-I`, `thm:conservation` and
     `thm:mT`, with a missing-label control.
  4. Status-vocabulary counts PRE = POST per file (OPEN, CLOSED CONDITIONALLY, CRITICAL PATH, OPTIONAL, PROGRAMME
     CONDITIONAL, DERIVED, CLOSED, SOLVED), with an injected control.
  5. A residual scan of `Problems?~?\s*\ref{sec:status-` over every chapter in the POST view, with appH listed
     separately. The control requires that the PRE view finds exactly 15 sites.
  6. Changed PRE line ranges per file, plus checks for bare LF and BOM.

### Reproduction pack

```
python proposals/180-conserved-stress-and-problem-ref-housekeeping/make180.py
```
Expected invariant output (saved as `make180-r1.out`):
- `payload guards: CLEAN` x18;
- 348 `CTRL-FIRED`, 0 `DEAD`;
- `residual Problem~ref sites outside the ledger appendix (POST): []`;
- `Problem~ref sites inside the ledger appendix (untouched, listed only): []`;
- `CTRL-FIRED residual scan (PRE view finds 15 sites)`;
- every status vocabulary line ends in `UNCHANGED`, and ch17 is `[16, 2, 11, 5, 2, 7, 2, 0]` in both PRE and POST;
- `MAKE180 PASS`;
- the PRE/POST sha1 values in the table above.

Kit lines (excerpt): `payload guards: CLEAN`, `CTRL-FIRED bare-lf`, `CTRL-FIRED escape-tail`,
`CTRL-FIRED double-backslash-cmd`, `CTRL-FIRED label:no-such-label-kit`, `CTRL-FIRED process-language`,
`CTRL-FIRED closure-claim` (for every block).

Certificate (full book, out of repo, over the current working tree with the 11 spliced files):
```
python scripts/payload_kit.py cert <scratch-outside-repo> \
 chapters/appE-rar-bridge.tex=proposals/180-conserved-stress-and-problem-ref-housekeeping/appE-rar-bridge-spliced-r1.tex \
 chapters/appJ-summary.tex=proposals/180-.../appJ-summary-spliced-r1.tex \
 chapters/ch18-epilogue.tex=proposals/180-.../ch18-epilogue-spliced-r1.tex \
 chapters/appC-integrator.tex=proposals/180-.../appC-integrator-spliced-r1.tex \
 chapters/ch02-preliminaries.tex=proposals/180-.../ch02-preliminaries-spliced-r1.tex \
 chapters/ch06-entanglement-equilibrium.tex=proposals/180-.../ch06-entanglement-equilibrium-spliced-r1.tex \
 chapters/ch10-lorentz-locking.tex=proposals/180-.../ch10-lorentz-locking-spliced-r1.tex \
 chapters/ch11-conservation.tex=proposals/180-.../ch11-conservation-spliced-r1.tex \
 chapters/ch13-cores-galaxies.tex=proposals/180-.../ch13-cores-galaxies-spliced-r1.tex \
 chapters/ch14-dissipation.tex=proposals/180-.../ch14-dissipation-spliced-r1.tex \
 chapters/ch17-agenda.tex=proposals/180-.../ch17-agenda-spliced-r1.tex \
 --probe "Problem I (Section" --probe "conserved only jointly with the matter" \
 --probe "divergenceless only jointly" --probe "that tensor is conserved only"
```
Saved as `cert180-r1.out`:
- `sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]`;
- `undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0`;
- `bibtex Warning--: 0`;
- `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`;
- `Output written: 509 pages, 3689512 bytes`;
- probes 14 / 2 / 1 / 1;
- `git diff --check rc=0`, and its control `FIRED`;
- `CERT PASS`.

The certificate was run over the current dirty tree, which includes the pending item-176/178 working-tree changes
to appH, ch01, ch04, appF and bib. The page and byte counts therefore reflect that tree.

## Decisions Taken

- P07 uses the short form "Problem~I" because the full form appears 6 lines earlier in the same section. P15 uses
  "Section~\ref{sec:status-I}" because the sentence is inside the Problem I paragraph of ch17. I rejected the uniform
  full form at these two sites as redundant in context.
- ch06 L68 (`Appendix~\ref{sec:status-A}--\ref{sec:status-B}`) is left unchanged. The letters A and B are already in
  the words, so it is not the defect class targeted here.
- S1 keeps the theorem citation range `thm:mT`--`thm:conservation` and adds an explicit Theorem reference for the
  joint-conservation qualifier, as ch01 L309-311 does.

## Milestone assessment

Routine housekeeping. The stress-wording part corrects a merged misstatement of what `thm:conservation` gives
(appE, appJ, ch18), so it is M3 in kind, as review-178-r2 judged for the ch01/appF instances. It is not a
breakthrough.

## Status-label recommendation

Current critical-path set (ch17 completion criterion and the problem-ledger appendix): A, B, C, D1, E, F, G-derived
and N. No label is affected. Problem I stays OPEN / OPTIONAL. No change is recommended.

## Author decision needed

None.

## Remaining open step

- Nothing remains for these two frontier edges once this package is integrated.
- Unrelated follow-ups stay on the frontier, notably `CORR.hardcoded-chapter-numbers`. Several edited lines keep
  hard-coded "Chapter~15", "Chapter~11" and similar references (for example ch13 L408 and ch06 L344); this package
  leaves them as they are.

## Special instructions for the gatekeeper

- Confirm that the three stress sites claim separate conservation and that appJ L35 does not.
- Confirm that the new wording asserts nothing beyond the conclusion of `thm:conservation` and keeps "under the
  hypotheses" where the theorem's hypotheses are invoked.
- Re-run the residual scan independently, in particular for line-broken `Problem~` / `\ref` forms; the make180 regex
  allows `\s*`.
- Confirm that P15 is not a scope statement, so no full scan is required.
- Do not assert that any problem's status changed.
