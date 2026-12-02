# Integration record — ordinal 79 (proposal 154, `154-a-odd-q-extension-selection`)

Integrator run 2026-12-02 on branch `local/gpu`, per gatekeeper ACCEPT
`proposals/154-a-odd-q-extension-selection/review-r4.md` (line 1:
`VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0`),
with the review-r2.md L32 integrator requirements restated in review-r4.md.
Payload = r2-certified bytes `insert-r2.tex`, integrated with the certificate waiver (no
out-of-repo certificate re-run); the live `scripts/build_check.py` run below is the live build.

## Inputs verified before splice (all pins matched exactly)
- INS `insert-r2.tex`: sha1 `897f9345251ce4335d21a71d0df55fa60aed32ab`, 5091 B, exactly
  15 CRLF endings, pure ASCII, ends CRLF. Verified.
- PRE live `chapters/appH-microscopic-proofs.tex`: sha1 `37d26e1cc9ed9d98843416183675c86d4b362874`,
  995450 B. Verified at splice time (matches the review pin; no re-anchoring needed).
- Expected POST `appH-spliced-r2.tex`: sha1 `e24431f60c4c7d703be16c04d2d94c33fe1b0afa`, 1000541 B.
- Guard flag `.claude/state/allow_chapters` present (author-permanent). Branch
  `git branch --show-current` = `local/gpu`.

## Anchor uniqueness evidence
Two-line anchor = line exactly `\paragraph{Missing step.}` (CRLF) immediately followed by a
line beginning `An error-controlled identification`: found **exactly once**, first and only
occurrence at byte offset **53122** = **line 361**, exactly the pinned PRE offset
(`pre.count(ANCHOR)==1`, `pre.find(ANCHOR)==53122`). The bare line
`\paragraph{Missing step.}` alone occurs at lines 361, 396, 1191, 2471, 3792, 4013, 4161, 4356
(8 exact-match lines; the two-line anchor, the required criterion, is unique).

## Splice
Byte-surgery by `proposals/154-a-odd-q-extension-selection/make_splice_79.py` (kept in the
proposal folder): POST = PRE[:53122] + INS + PRE[53122:], pure concatenation, no bytes added
or stripped. All assertions (pins, anchor, prefix/suffix identity, POST == `appH-spliced-r2.tex`
byte-for-byte, closer token 3→4, line delta +15, ledger L16-20 identical) passed before the
single write (abort-before-write). Script output: `SPLICE-79 OK`.
Backup of the pre-splice live file: `scratch/integrator-backup/79-154-a-odd-q-extension-selection/chapters/appH-microscopic-proofs.tex`
(sha1 `37d26e1c…`, verified).

## POST verification
- After write: live `chapters/appH-microscopic-proofs.tex` = sha1 `e24431f60c4c7d703be16c04d2d94c33fe1b0afa`, 1000541 B (= POST pin, = `appH-spliced-r2.tex`).
- After build_check: live file re-hashed = sha1 `e24431f60c4c7d703be16c04d2d94c33fe1b0afa`, 1000541 B (unchanged; build_check restores only the tracked PDF).
- Closer token `they do not close Problem~A`: PRE 3 (lines 324/337/359) → POST 4.
- Line count: +15. Problem-A ledger lines 16-20 ("Status: OPEN. Priority: CRITICAL PATH for
  the matrix-derived label." / "Completion: PROGRAMME CONDITIONAL. …") byte-identical;
  `git diff --stat -- chapters bib` shows insertions only (0 deletions), so no status,
  priority or completion label line was touched anywhere.
- Inserted paragraph `\paragraph{Extension-selection tests on the symmetric odd member.}`
  occupies bytes 53122–56212…; the anchor `\paragraph{Missing step.}` + `An error-controlled
  identification` follows intact immediately after the payload's trailing blank line.

## Build (live, `python scripts/build_check.py`, repo root) — PASS
```
pass 1 OK, 481 pages
bibtex OK, 0 warnings
pass 2 OK, 481 pages
pass 3 OK, 481 pages
overfull hbox: total 0, >=2pt 0, max 0.00pt (fail threshold 2.00pt)
undefined citations: 0, undefined references: 0
undefined/multiply-defined warnings: 0
pdf restored
git diff --check: clean
BUILD_CHECK PASS pages=481
```
481 pages as expected; 0 undefined refs/citations; 0 multiply-defined labels; max Overfull
\hbox 0.00 pt (no box >= 2 pt; total overfull count 0); tracked PDF restored by the script
(`git status --porcelain -- namcg-book7.pdf` empty); `git diff --check` clean — no ledger
artifact complaint this run.

## Git discipline
Nothing committed or staged. No git write command was run by the integrator (read-only
status/diff/sha1sum only; the only tracked-file restore was `build_check.py`'s own PDF
restore). The change is left uncommitted in the working tree for the author. Pre-existing
pending changes preserved byte-for-byte: the 193 insertion-only lines of the current
`git diff --stat -- chapters` include this package's 15 lines; the rest are earlier pending
integrations, untouched. `reports/ledger.md` and `reports/graph/frontier.yaml` modifications
are the orchestrator's pending work, untouched.
