# Integration record — ordinal 82, proposal 157 (item 157-a, H3 state compatibility)

Integrated 2026-12-02 on branch `local/gpu` per gatekeeper `review-r2.md` (VERDICT: ACCEPT, FLAGS: none).
Edited `chapters/appH-microscopic-proofs.tex` in the working tree only. **Left uncommitted for the author.**
No status label was touched. No bib entry added (insert contains 0 `cite` occurrences; bibtex run clean anyway).

## Hashes and sizes (sha1, computed at splice time)

| Artifact | Path | sha1 | bytes |
|---|---|---|---|
| PRE  (live appH before splice) | `chapters/appH-microscopic-proofs.tex` | `3b8a0847add90974400a864fbdb4a8dc6bd87e8c` | 1,006,249 |
| INS  (insert-r1.tex) | `proposals/157-a-h3-state-compatibility/insert-r1.tex` | `938a26f20332bd789e31d318c20dd3fa9d4132df` | 2,095 |
| SRC  (payload_src_r1.tex) | `proposals/157-a-h3-state-compatibility/payload_src_r1.tex` | `f0c3e8a6cf81d4eaf8983258268bfa71ce7ca702` | 2,069 |
| POST (written; == `appH-spliced-r1.tex` byte-for-byte) | `chapters/appH-microscopic-proofs.tex` | `b0758af7d08b0fcbb16a76c39fcfa8729378a971` | 1,008,344 |

PRE and INS matched the review-r2 pins before the write; POST re-hashed to `b0758af7…` / 1,008,344 after
`build_check.py` (build did not alter the file). Backups: `scratch/integrator-backup/082-157-a-h3-state-compatibility/appH-pre.tex`
and `appH-post.tex`.

## Guards (splice_integrate_082.py, all fired before the write; file-based, no heredocs)

- G1: `INS == payload_kit.to_crlf_payload(payload_src_r1.tex)` — OK.
- G2: INS EOL integrity — 25 CRLF, 0 bare LF, 0 stray CR — OK.
- G3: two-line anchor `\paragraph{Missing step.}` CRLF + `An error-controlled identification` occurs
  EXACTLY ONCE at byte 63,921 (PRE line 418); bare `\paragraph{Missing step.}` occurs 9 times — OK.
- G4: `POST = pre[:63921] + INS + pre[63921:]` equals `appH-spliced-r1.tex` byte-for-byte; sha1/size/BOM (UTF-8
  no BOM) — OK.
- G5: closer token `do not close Problem~A.` 8 → 9; payload occupies POST lines 418–442; anchor heading moves
  PRE line 418 → POST line 443 — OK.

Splice script: `proposals/157-a-h3-state-compatibility/splice_integrate_082.py` (output G0–G5 + WRITE OK lines).

## build_check.py (python scripts/build_check.py)

```
pass 1 OK, 483 pages
bibtex OK, 0 warnings
pass 2 OK, 483 pages
pass 3 OK, 483 pages
overfull hbox: total 0, >=2pt 0, max 0.00pt (fail threshold 2.00pt)
undefined citations: 0, undefined references: 0
undefined/multiply-defined warnings: 0
pdf restored
git diff --check: clean
BUILD_CHECK PASS pages=483
```

483 pages as expected; 0 Overfull \hbox above 2pt (adds nothing to the baseline); 0 undefined/multiply-defined;
tracked PDF restored via git restore; `git diff --check` clean.

## git state after integration

`git status --porcelain`: only ` M chapters/appH-microscopic-proofs.tex`, the orchestrator-owned
` M reports/graph/frontier.yaml` / ` M reports/ledger.md` (pending at task start), and untracked
proposals/reports/scratch entries (including this package's files and the backup). Nothing else modified.
`git diff --stat -- chapters bib`: `chapters/appH-microscopic-proofs.tex | 260 +++++... 1 file changed,
260 insertions(+)` — total pending manuscript diff (earlier uncommitted integrations plus this package's
25 lines at POST 418–442). No `git add`, `git commit`, or any other git write command was run (build_check's
tracked-PDF restore is the only exception).

**Left uncommitted for the author.**
