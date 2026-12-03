# Item 160 r2 — integration record

- Date: 2026-12-02
- Integration ordinal: 85
- Accepted by: gatekeeper composite verdict pass, `proposals/160-a-rank4-matrix-label-refinement/review-r2.md`
  (`VERDICT: ACCEPT | MILESTONE: none | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: improving | OPEN: 0/0`)
- Branch: local/gpu (nothing committed; change left in the working tree for the author)

## Bytes

- PRE  `chapters/appH-microscopic-proofs.tex`: sha1 aa23b6e2ae7e7cbcd378a8f6d66f2cd9f709e602, 1,014,774 bytes — verified before write.
- INSERT `proposals/160-a-rank4-matrix-label-refinement/insert-r2.tex`: sha1 d458334b2509969329a4afb36346e77609079d98, 5,335 bytes, pure CRLF — verified before splice.
- POST (written, re-hashed on disk after write): sha1 1e40050ce02b027607a2091635fb554b9b07656c, 1,020,109 bytes = 1,014,774 + 5,335 — verified.

## Splice

- Method: pure byte insertion via `scratch/apply160r2.py` run with `python -I`; every pin asserted before the write; POST prefix and suffix verified byte-identical to PRE around the insertion point.
- Offset: 72,446 (0-based), start of the line `\paragraph{Missing step.}` (PRE line 542).
- Anchor: unique two-line anchor `Missing step.}` CRLF `An error-controlled identification` (at byte 72,457; full anchor `\paragraph{Missing step.}\CRLF An error-controlled identification` at 72,446, count 1). The paragraph "Complexified label structure and matrix-side label actions" lands immediately BEFORE that `\paragraph{Missing step.}` line.

## Build check

- Command: `python -I scripts/build_check.py` from repo root; rc 0.
- pass 1 OK, 487 pages; bibtex OK, 0 warnings; pass 2 OK, 487 pages; pass 3 OK, 487 pages.
- Overfull \hbox: total 0, >=2pt 0, max 0.00pt (fail threshold 2.00pt).
- Undefined citations: 0; undefined references: 0; undefined/multiply-defined warnings: 0.
- PDF restored; `git diff --check`: clean. BUILD_CHECK PASS pages=487.

## Note

Pure insertion: the integrated ordinal-84 paragraph (appH L495–503 region) is untouched by this integration, and its attribution correction remains a separate follow-up researcher package per the r2 review disposition (PRIOR-CLAIM-ERROR flag re-ruled for the record). No problem status label was added, removed, or changed by this integration.

## Files

- Modified in working tree: `chapters/appH-microscopic-proofs.tex` (PRE -> POST above; this item's +5,335 bytes).
- Backup of PRE: `scratch/integrator-backup/160-a-rank4-matrix-label-refinement/chapters/appH-microscopic-proofs.tex` (sha1 aa23b6e2…).
