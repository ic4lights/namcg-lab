# Proposal 180-conserved-stress-and-problem-ref-housekeeping, round 2

## Changes from r1

Review-r1 (ACCEPT WITH REQUIRED REVISIONS) findings and how each is addressed:

1. **Finding 1 (major, required): missing fourth instance at ch13 L338-339.** Addressed. New edit **S4** in
   `chapters/ch13-cores-galaxies.tex` (`sec:ch13-not`) replaces "NAMCG obtains an extra conserved\r\ntensor from
   entanglement." with the gatekeeper's corrected snippet **verbatim** (three lines, CRLF): "NAMCG obtains an extra
   tensor from / entanglement, conserved only jointly with the matter and tensor / stresses
   (Theorem~\ref{thm:conservation})." The ch13 POST pin, the backslash-delta pin (`S4-ch13: +\ref`), the stale-phrase
   assertion (`extra conserved`: PRE 1 -> POST 0) and a new-phrase probe (source and PDF) are added; make output and
   the certificate are regenerated. Line numbering note: the anchor line "acceleration scale \(a_0\). NAMCG obtains an
   extra conserved" is PRE L338 (the review's "L337-339" range includes the preceding line, which is unchanged).
2. **Finding 2 (blocking, procedural, full scan).** Gatekeeper/orchestrator scope; nothing done here.
3. **Finding 3 (minor, optional): ch13 L344-345 "a non-conserved extra density".** **Adopted** in the same S4
   replace-once, as "an extra density outside a conserved total stress". It is accurate in context: the sentence
   says that a rotation-curve fit would not support the framework if it used an ingredient the framework does not
   license. What the framework licenses is an extra stress that enters the total stress conserved by
   `eq:cons-thm`; it does not require (and the theorem's last line excludes) separate conservation of the extra
   piece. The old wording could be read as demanding separate conservation; the new wording states the actual
   requirement and nothing more. Stale phrase `non-conserved extra`: PRE 1 -> POST 0. The ch16 L157 heading is left
   unchanged, as the review advises.
4. **Finding 4 (record only, ch06 L68).** No action, as in r1.

Only `chapters/ch13-cores-galaxies.tex` changes relative to r1. The other 10 POST files are the r1 spliced files,
reused unchanged; `edit180_r2.py` asserts each equals its r1 POST pin (sha1 and length) and the on-disk r1 file
byte for byte, with a one-byte-mutation control. No r1 file was edited.

## Result

Correction and cross-reference package; no new mathematics.

1. **Stress wording (M3 kind, item-178 family), now four sites.** Each says the entanglement/extra stress is itself
   conserved or divergenceless: appE L16 "a conserved extra tensor"; appJ L118 and ch18 L6 "a divergenceless
   entanglement stress"; ch13 L338-339 "an extra conserved tensor from entanglement". Theorem~\ref{thm:conservation}
   (ch11 L115-138) gives, under its three hypotheses, only
   \(\nabla^\mu(T^{\rm matter}+T^{\rm tensor}+\Tent)_{\mu\nu}=0\), and states "Separate conservation of any one summand
   is not implied" (ch11 L137). Each site is re-worded to joint conservation. In addition ch13 L344-345 "a
   non-conserved extra density" is tightened to "an extra density outside a conserved total stress" (review Finding 3).
2. **Problem references.** Unchanged from r1: the 15 `Problem~\ref{sec:status-I}` sites (which print "Problem L.9")
   are fixed, 13 to "Problem~I (Section~\ref{sec:status-I})", P07 to "Problem~I", P15 to "Section~\ref{sec:status-I}".

No status, priority or completion label changes. Status-vocabulary counts are identical PRE and POST in every file.

## Target and status

As r1. Frontier edges `CORR.appE-appJ-ch18-conserved-extra-stress` (now also covering ch13 L338-339) and
`CORR.status-I-ref-sites`. Problem I (`sec:status-I`): "Status: OPEN. Priority: OPTIONAL falsifiable phenomenological
extension; ... Completion: PROGRAMME CONDITIONAL." Not touched. No critical-path problem (A, B, C, D1, E, F,
G-derived, N per the current Chapter 17 criterion) changes evidence or status. Classification: correction /
housekeeping, neither DERIVED nor PROGRAMME-CONDITIONAL output.

## Source reading

Digest + targeted reads; not a full scan. For r2, in addition to the r1 reads: review-r1 in full; ch13 L320-350
(`sec:ch13-not`, live tree and PRE-pinned); ch11 L116-138 (`thm:conservation`, re-read). The S4 text sits in the
"what this chapter is not" section and changes no definition, assumption, scope statement or status passage.

## Research and reasoning

S4 (first half) is the same defect as S1-S3: "extra conserved tensor" asserts \(\nabla^\mu\Tent_{\mu\nu}=0\), which
would need \(\nabla^\mu(T^{\rm matter}+T^{\rm tensor})_{\mu\nu}=0\) separately, excluded by the theorem's last line and
contradicted by `eq:exchange` (ch11). The corrected snippet copies the S3 qualifier. It sits in the MOND comparison;
the contrast drawn there (MOND modifies inertia or the field equation at a fixed scale; NAMCG adds a stress from
entanglement) survives intact without the word "conserved".

S4 (second half, Finding 3): "A successful rotation-curve fit that used an illegal drag, or an extra density outside a
conserved total stress, would not support the framework." The extra density of a fit must be the \(00\) component of
a stress that enters the conserved total `eq:cons-thm`; a density that is not part of such a total is outside the
framework. This is what the old "non-conserved" meant, without the separate-conservation reading.

Literature: none used or needed.

## Claim classification

| claim | class |
|---|---|
| `thm:conservation` concludes only joint conservation of the total stress (ch11 L127-137) | established (textual) |
| appE L16, appJ L118, ch18 L6 and ch13 L338-339 assert separate conservation of the entanglement/extra tensor | established (textual) |
| ch13 L344-345 "non-conserved extra density" is ambiguous; the new wording states the joint-conservation requirement | established (textual) |
| appJ L35 concerns the total stress | established (textual) |
| `\ref{sec:status-I}` prints a section number; 15 `Problem~\ref{sec:status-*}` sites outside appH, 0 inside | established (compile, scan) |

## Proposed changes

The integrator replaces each of the 11 files wholesale with its spliced file after re-checking the PRE pins: 10 files
from the r1 spliced files (unchanged), ch13 from `ch13-cores-galaxies-spliced-r2.tex`.

S1-S3 and P01-P15: exactly as in proposal-r1 ("Proposed changes"), byte strings in `edit180_r1.py` (`EDITS`, `REFS`),
imported unchanged by `edit180_r2.py`.

**S4 (new), `chapters/ch13-cores-galaxies.tex` PRE L338-L345** (`sec:ch13-not`). The old block occurs once. Replace

```latex
acceleration scale \(a_0\). NAMCG obtains an extra conserved
tensor from entanglement. If \(\mu_{\mathrm{ent}}\) happens to
mimic MOND in disks and fails in clusters, that is a phenomenological
coincidence to be measured, not a founding principle.

It is not a replacement for Chapters~3--12. A successful rotation-
curve fit that used an illegal drag, or a non-conserved extra
density, would not support the framework.
```
with
```latex
acceleration scale \(a_0\). NAMCG obtains an extra tensor from
entanglement, conserved only jointly with the matter and tensor
stresses (Theorem~\ref{thm:conservation}). If \(\mu_{\mathrm{ent}}\) happens to
mimic MOND in disks and fails in clusters, that is a phenomenological
coincidence to be measured, not a founding principle.

It is not a replacement for Chapters~3--12. A successful rotation-
curve fit that used an illegal drag, or an extra density
outside a conserved total stress, would not support the framework.
```
Lines 340-343 of the block are carried unchanged (make180_r2 step 6: changed PRE line ranges for ch13 are
(338,339), (344,345), (408,408)). Lines 1-3 of the replacement are the review-r1 corrected snippet verbatim.
Label used: `thm:conservation` (ch11 L116, defined once). No new label.

### ch13 r1 -> r2 diff (spliced files)

```
338,339c338,340
< acceleration scale \(a_0\). NAMCG obtains an extra conserved
< tensor from entanglement. If \(\mu_{\mathrm{ent}}\) happens to
---
> acceleration scale \(a_0\). NAMCG obtains an extra tensor from
> entanglement, conserved only jointly with the matter and tensor
> stresses (Theorem~\ref{thm:conservation}). If \(\mu_{\mathrm{ent}}\) happens to
344,345c345,346
< curve fit that used an illegal drag, or a non-conserved extra
< density, would not support the framework.
---
> curve fit that used an illegal drag, or an extra density
> outside a conserved total stress, would not support the framework.
```

### PRE / POST pins (PRE re-hashed 2026-12-06 over the live tree; all equal the r1 PRE pins)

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
| chapters/ch13-cores-galaxies.tex | f305038a11bd66ccca103867375ad4567e5f5e04 / 17258 | **3995a0adb2ad1fd4e9e244a2caab2da9d738ed60 / 17374** (r1 451b86f0... / 17270 superseded) | **ch13-cores-galaxies-spliced-r2.tex** |
| chapters/ch14-dissipation.tex | b01bd8322474cda0ccc6297fa4ce1b00ea1bce81 / 17372 | f074631d092fb6b63cef70215fc0f320e1a5e7a1 / 17432 | ch14-dissipation-spliced-r1.tex |
| chapters/ch17-agenda.tex | 1a5fb39b47ff9e8eec0f7da349b1e048b1f764db / 39763 | 76e2d8bfbb938631eae3295fa3caef30097e6e34 / 39763 | ch17-agenda-spliced-r1.tex |

None of the 11 PRE files is among the dirty working-tree files (appF, appH, ch01, ch04, bib).

## Verification scripts

All in the proposal folder, run from the repository root. r1 scripts (`edit180_r1.py`, `make180.py`) are untouched.

- `edit180_r2.py`: imports `edit180_r1` (`FILES`, `EDITS`, `REFS`) and appends S4. Same discipline as r1: raw strings,
  PRE sha1/length pins via `pk.read`, `pk.replace_once` with PRE line pins, stale phrases PRE 1 -> POST 0 (now also
  `extra conserved`, `non-conserved extra` with CTRL lines), stale-text re-application control on all 19 edits,
  residual `Problem~\ref{sec:status-I}` assertion. `check_pins` asserts the 10 unchanged POST files equal the r1 pins
  and the on-disk r1 spliced files, that ch13 r2 POST equals its pin and that r1 -> r2 for ch13 is exactly S4, with a
  one-byte-mutation control. Writes only `ch13-cores-galaxies-spliced-r2.tex`.
- `make180_r2.py`: `make180.py` steps 1-6 over the 19 edits (kit guards with all positive controls on each block;
  backslash-delta pins with `S4-ch13: +\ref` and a second eaten-backslash control on S4; `\ref` resolution and label
  pins; status vocabulary; residual scan; line locality), plus step 7 (S4 source probes, PRE 0 / POST 1, with a
  control) and step 8 (`check_pins`).

### Reproduction pack

```
python scripts/payload_kit.py selftest
python proposals/180-conserved-stress-and-problem-ref-housekeeping/make180_r2.py
```
Expected (saved as `make180-r2.out`): `SELFTEST PASS (23 positive controls fired ...)`; rc 0; `payload guards: CLEAN`
x19; 375 `CTRL-FIRED`, 0 `DEAD`; `backslash-survival S4-ch13 delta {'\\ref': 1} -> OK`;
`CTRL-FIRED backslash-survival S4-ch13`; `CTRL-FIRED S4 stale phrase 'extra conserved'` and `'non-conserved extra'`;
`diff chapters/ch13-cores-galaxies.tex PRE line ranges [(338, 339), (344, 345), (408, 408)]`; both `S4 probe ... PRE 0
POST 1 -> OK`; ten `= r1 spliced file (byte-identical, reused)` lines; `ch13 ... r2 POST
3995a0adb2ad1fd4e9e244a2caab2da9d738ed60 17374 B (... r1->r2 = S4 only)`; `CTRL-FIRED reused-file pin`; every status
vocabulary line `UNCHANGED`; residual scan `[]` / `[]` and `CTRL-FIRED residual scan (PRE view finds 15 sites)`;
`MAKE180-R2 PASS`.

Certificate (full book, out of repo, over the current working tree, 11 POST files):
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
 chapters/ch14-dissipation.tex=proposals/180-.../ch14-dissipation-spliced-r1.tex \
 chapters/ch17-agenda.tex=proposals/180-.../ch17-agenda-spliced-r1.tex \
 chapters/ch13-cores-galaxies.tex=proposals/180-.../ch13-cores-galaxies-spliced-r2.tex \
 --probe "Problem I (Section" --probe "conserved only jointly with the matter" \
 --probe "divergenceless only jointly" --probe "that tensor is conserved only" \
 --probe "NAMCG obtains an extra tensor from entanglement" --probe "outside a conserved total stress"
```
Saved as `cert180-r2.out` (run 2026-12-06 over the current dirty tree, including the pending item-176/178 changes):
- the 11 POST sha1 lines as in the pin table;
- `sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]`;
- `undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0`;
- `bibtex Warning--: 0`;
- `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`;
- `Output written: 509 pages, 3689812 bytes` (r1: 3689512; +300 B from S4);
- probes 14 / 3 / 1 / 1 / 1 / 1 ("conserved only jointly with the matter" rises from 2 to 3 with S4; the two new S4
  probes each find 1);
- `git diff --check rc=0`, control `FIRED`; `scratch trees removed: True`;
- `CERT PASS`.

## Decisions Taken

- Finding 3 adopted (not skipped): the replacement is accurate in context (see Changes from r1, item 3) and removes
  the only remaining separate-conservation reading in `sec:ch13-not`. Rejected: leaving it (keeps an ambiguity in a
  file already edited) and a longer rewrite citing `eq:cons-thm` (unnecessary; S4 two lines earlier already cites the
  theorem).
- S4 is one replace-once spanning PRE L338-L345 (both changes plus the four unchanged lines between), so the two ch13
  wording changes form a single exactly-once edit as instructed; line locality confirms only L338-339 and L344-345
  change.
- r1 decisions (P07 short form, P15 Section form, ch06 L68 unchanged, S1 citation range) stand.

## Milestone assessment

Routine housekeeping; the stress-wording part is M3 in kind (correction of merged claims, PRIOR-CLAIM-ERROR family of
review-178-r2), now four sites. Not a breakthrough.

## Status-label recommendation

None. Current critical-path set per Chapter 17: A, B, C, D1, E, F, G-derived, N; none affected. Problem I stays
OPEN / OPTIONAL / PROGRAMME CONDITIONAL.

## Author decision needed

None.

## Remaining open step

None for these edges once integrated. Problem I itself (the dynamical origin of the drag) remains open as recorded in
`sec:status-I`.

## Special instructions for the gatekeeper

- Re-run `make180_r2.py` and the certificate; confirm the 10 reused POST files are byte-identical to r1 and ch13 r1 ->
  r2 is exactly S4.
- Confirm S4 lines 1-3 equal the review-r1 corrected snippet byte for byte (CRLF).
- Check the Finding-3 wording in context; it must not be read as claiming more than `eq:cons-thm`.
- The full-scan slices (Finding 2) remain the orchestrator's dispatch; this round does not claim one.
