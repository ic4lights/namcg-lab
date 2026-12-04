# Integration record - item 164, round 1 (ordinal 89)

- Item: `proposals/164-a-rank4-noncentral-left-action-locus/` - paragraph "Incompatibility locus of the printed left action at the noncentral rank-4 background".
- Verdict applied (review-r1.md L7, verbatim): `VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/0`
- Date: 2026-12-03. Branch: `local/gpu` (no branch created, switched or touched).
- Target: `chapters/appH-microscopic-proofs.tex`, Section sec:status-A, one INSERT before the "Missing step." paragraph. Nothing else in the file changed; outside-region byte identity verified.

## PRE (verified live before any write)

- sha1 `610b8f2531e33742ccd661f98bb4c741e0fc44a5`, 1,028,906 B (ordinal-88 POST state; matches the landing contract).
- Anchor (as quoted in proposal-r1.md "Anchor" block): `\paragraph{Missing step.}` CRLF `An error-controlled identification of the algebraic inclusion generated` - count 1, byte offset 78,914, line 638, preceded by CRLFCRLF (live[78910:78914] == CR LF CR LF), inside sec:status-A (immediately after `\label{sec:status-A}`).
- Anchor-definition note: the one-line prefix `\paragraph{Missing step.}` alone occurs 9 times (one per ledger problem section); uniqueness holds for the full proposal anchor. Dispatch-prompt slips (not tree failures): the quoted 2-byte slice `live[78912:78914]` cannot hold CRLFCRLF (checked `live[78910:78914]` == CRLFCRLF); payload adds 6 CRLF lines, so the anchor moves 638 -> 644 (not "647 / +9"; recomputed as instructed).

## Payload

- `insert-r1.tex` 4,433 B; block = `insert-r1.tex[13:-2]` sha1 `484596dd0cb23f658a3b79f3f55403fef7b76064` (prefix `484596dd0c`), 4,418 B.
- payload = block + CRLFCRLF: sha1 `a98cf00540b3187ea7108d1094ecdc8de6b95e65` (prefix `a98cf00540`), 4,422 B; 6 CRLF lines; ASCII-only; zero `\cite`; no new labels.
- Splice: `new = live[:78914] + payload + live[78914:]` (canonical replace; POST costs exactly the payload bytes).

## POST (byte-exact, re-verified after write from disk)

- sha1 `c43583c5243602236c80800b0b2267ba0fcdbd4f`, 1,033,328 B, size delta +4,422.
- Identical byte-for-byte to `proposals/164-a-rank4-noncentral-left-action-locus/appH-spliced-r1.tex` (the certified file).
- Zero bare LF; no BOM; ends CRLF; 4,976 CRLF-terminated lines (line count after).
- Anchor region intact: unique full anchor count 1, now line 644 (offset 83,336); one-line `Missing step.` count 9 -> 9 (payload contains none).
- Closer `close nothing in Problem~A.` count 0 -> 1.
- Invariants unchanged: `do not close Problem~A.` 12; `Status: OPEN` 11; `CRITICAL PATH` 11; `PROGRAMME CONDITIONAL` 59.
- No status/priority/completion label touched anywhere; Problem A stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL; O1 untouched; no `bib/` change.

## Build

- Command: `python -I scripts/build_check.py` (three pdflatex passes + bibtex after pass 1).
- Result: BUILD_CHECK PASS, pages=491 (matches the gatekeeper certificate 491 pp).
- bibtex OK, 0 warnings; undefined citations 0; undefined references 0; undefined/multiply-defined warnings 0.
- Overfull \hbox: total 0, >= 2pt 0 (fail threshold 2.00 pt) - adds no Overfull \hbox above 2 pt versus the accepted baseline.
- Tracked PDF restored by the script; `git diff --check`: clean. (The script's own `git restore -- namcg-book7.pdf` was the only git write command run.)

## Backups (byte-identical to PRE, verified on write)

- `scratch/appH-pre89.bak`
- `scratch/integrator-backup/164-a-rank4-noncentral-left-action-locus/chapters/appH-microscopic-proofs.tex`

## Working tree

- NOTHING staged or committed by the integrator; change left in the working tree for the author.
- Pre-existing untouched state: `M reports/graph/frontier.yaml` (orchestrator frontier record, present at dispatch) and the untracked `proposals/164-.../` folder.
