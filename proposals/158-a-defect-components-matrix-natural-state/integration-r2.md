# Item 158 — integration note (r2 bytes)

- Date: 2026-12-02
- Integration ordinal: 83
- Branch: local/gpu (current branch; none created or switched)
- Verdict basis: proposals/158-a-defect-components-matrix-natural-state/review-r2.md — `VERDICT: ACCEPT | MILESTONE: none | FLAGS: none` (ACCEPT for the r2 bytes exactly)

## Target file: chapters/appH-microscopic-proofs.tex

- Pre-image: sha1 b0758af7d08b0fcbb16a76c39fcfa8729378a971, 1,008,344 B, CR count 4,697 (verified before write)
- Anchor: `\\paragraph{Missing step.}\r\nAn error-controlled identification` — exactly once, byte offset 66,016 (0-based), PRE line 443
- Payload INS: proposals/158-a-defect-components-matrix-natural-state/insert-r2.tex — sha1 a774ebda03ce000b1ebb6eddab995fb1126c4241, 1,993 B, 24 CRLF, 0 bare LF
- Post: sha1 825d838a19ac7c6379bf7686568174e2679ea7fc, 1,010,337 B; byte-equal to appH-spliced-r2.tex on disk
- Closer count `do not close Problem~A.`: 9 (pre) -> 10 (post)
- Anchor POST: byte offset 68,009, line 467; payload occupies POST lines 443–466
- Written once in binary mode (no EOL translation); re-read of the live file re-verified hash, size, closer count, anchor offset and line. All 23 guards passed before the single write.
- Backup of the pre-image: scratch/integrator-backup/158-a-defect-components-matrix-natural-state/appH-microscopic-proofs.tex

## Build (python scripts/build_check.py)

- pass 1 OK, 485 pages; bibtex OK, 0 warnings; pass 2 OK, 485 pages; pass 3 OK, 485 pages
- overfull hbox: total 0, >=2pt 0, max 0.00pt (fail threshold 2.00pt)
- undefined citations: 0, undefined references: 0; undefined/multiply-defined warnings: 0
- pdf restored; git diff --check: clean
- BUILD_CHECK PASS pages=485

## Housekeeping

- No status/priority/completion label touched (diff is insertion-only: 24 insertions, 0 deletions in the one chapter file).
- Nothing staged, nothing committed; change left in the working tree for the author. Tracked PDF restored by build_check (git status clean for namcg-book7.pdf).
- r1 artifacts superseded, left in folder
