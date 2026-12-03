# Item 162 r2 - integration record (ordinal 87)

Integrated: 2026-12-03 03:40:53 (local time), branch local/gpu, ordinal 87.
Accepted text: review-r2.md VERDICT ACCEPT; integration contract followed exactly.

## PRE state (verified against contract before any write)

- `chapters/appH-microscopic-proofs.tex` sha1 `6165a5eb9061e270c28425339c99031da39d9b51`, 1,021,242 B: VERIFIED.
- Anchor `\paragraph{Induced Weyl term and the extra spin-two pole (conditional; not closure).}`: count 1,
  byte offset 998058, line 4644: VERIFIED (all three).
- No BOM; CRLF file untouched outside the spliced bytes.
- Backup of the PRE file: `scratch/integrator-backup/162-a-problem-n-sigma-translation-consumption/appH-microscopic-proofs.tex`
  (sha1 `6165a5eb9061e270c28425339c99031da39d9b51`).

## Operation

- payload = `insert-r2.tex[13:-2]` + CRLF CRLF; container prefix `@@BLOCK-A@@` + CRLF (13 B) verified literally;
  payload 4,438 B.
- Splice: new content = live[:998058] + payload + live[998058:].
- Splice result byte-identical to certified `appH-spliced-r2.tex`: VERIFIED (byte-for-byte).

## POST state (verified from disk after write)

- sha1 `f41cc84b2bb41ebe5c2c2197f125f63cc0f31fb4`: VERIFIED.
- size 1,025,680 B: VERIFIED (= PRE 1,021,242 + payload 4,438).
- byte-exact equality with `appH-spliced-r2.tex`: VERIFIED.
- No status label touched; no other file under chapters/ or bib/ touched; nothing staged or committed.

## build_check (`python -I scripts/build_check.py`, 2026-12-03 03:40:53)

- pass 1 OK, 489 pages; bibtex OK, 0 warnings; pass 2 OK, 489 pages; pass 3 OK, 489 pages.
- overfull hbox: total 0, >=2pt 0, max 0.00pt (fail threshold 2.00pt).
- undefined citations: 0, undefined references: 0; undefined/multiply-defined warnings: 0.
- pdf restored; `git diff --check`: clean (no ledger-CRLF artifact observed).
- BUILD_CHECK PASS pages=489.

Page count 489 matches the contract expectation (baseline 487 -> 489 flow, same delta as the r1-certified
spliced build).

## Disposition

Ordinal 87. Change left uncommitted in the working tree for author review. Pathfinder duty from the review
FLAGS (frontier.yaml chain-4 head edge) is outside this integration and remains queued for the orchestrator.
