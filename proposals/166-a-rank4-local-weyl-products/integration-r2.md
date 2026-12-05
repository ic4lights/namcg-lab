# Integration record — item 166 (ordinal 91), round 2

Date: 2026-12-04. Branch: local/gpu (checked out, not switched). Verdict relied on:
`review-r2.md` — `VERDICT: ACCEPT | MILESTONE: none | FLAGS: none`, disposition
"integrate as-is". Guard flag `.claude/state/allow_chapters` verified present.

## Pre-flight verification (all from live bytes, before any edit)

- Payload `insert-r2.tex`: sha1 `1d4208368ca3b3e985f14de83b3e2efcff8f1f40`, 2,160 B — match.
  CRLF-clean (0 bare LF), ends CRLF-CRLF; `to_crlf_payload` a byte-no-op. No `\cite`, no
  `\label`, no `\ref`/`\eqref` targets; payload guards CLEAN, all 20 positive controls FIRED
  (`scripts/payload_kit.py`).
- Target `chapters/appH-microscopic-proofs.tex` PRE: sha1 `3a3f17734688035883fa2125921c15015cde1bbb`,
  1,036,996 B — match; 0 bare LF.
- Two-line anchor (`\paragraph{Missing step.}` + its content line, Problem A): exactly 1
  occurrence at live byte offset 83,336 (0-based), line 644, preceded by CRLFCRLF. (The bare
  `\paragraph{Missing step.}` command occurs 9 times in the file; the two-line anchor is unique.)
- `git status --porcelain` outside `chapters/`, `bib/`: only the untracked `proposals/166-.../`
  folder; no modifications elsewhere. No bib entry in the package; `bib/` untouched.

## Operation

Canonical splice `replace(anchor, payload + anchor, 1)` via `scripts/payload_kit.py`
(`pk.splice_before`), driver `scratch/splice166.py` (-I). Payload inserted immediately before
the anchor as a new paragraph; nothing else changed.

- Payload lands at POST lines 644–676 (33 lines incl. trailing blank), matching the reviewer's
  record; the anchor moves to POST line 677.
- POST `chapters/appH-microscopic-proofs.tex`: sha1 `db4ea3286cc37f0630ecaad74741e53521058c73`,
  1,039,156 B = PRE + 2,160 exactly — byte-exact match to the expected POST.
- 0 bare LF introduced; UTF-8 without BOM; CRLF preserved throughout.

## Invariant counts (live bytes)

| token | PRE | POST | expected |
|---|---|---|---|
| `closes nothing in Problem~A.` | 0 | 1 | 0 -> 1 (payload closer) |
| `Status: OPEN` | 11 | 11 | unchanged |
| `CRITICAL PATH` | 11 | 11 | unchanged |
| `PROGRAMME CONDITIONAL` | 60 | 60 | unchanged (see note) |
| `\label{` definitions in appH | 16 | 16 | no new labels |

Note: the dispatch expected `PROGRAMME CONDITIONAL` = 59 unchanged. The hash-pinned PRE file
itself (sha1 `3a3f1773...`, the expected PRE) contains 60; the payload adds 0. The true
invariant — unchanged PRE -> POST — holds at 60 -> 60. The 59 figure in the dispatch was stale;
no manuscript text was altered to chase it.

No status label touched anywhere (rule 2).

## Build (`python scripts/build_check.py`)

- pass 1 OK, 493 pages; pass 2 OK, 493 pages; pass 3 OK, 493 pages.
- bibtex OK, 0 warnings (no citations added; run as part of the standard check).
- Overfull \hbox: total 0, >= 2pt 0, max 0.00 pt (threshold 2.0 pt) — adds nothing to baseline.
- Undefined citations 0, undefined references 0, undefined/multiply-defined warnings 0.
- Tracked PDF restored (`git restore -- namcg-book7.pdf`); `git diff --check` clean.
- `BUILD_CHECK PASS pages=493`.
- The `git diff --stat` "CRLF will be replaced by LF" notice on appH is the known autocrlf
  artifact, not a diff-check failure.

## Working-tree state after integration

- `git status --porcelain`: `M chapters/appH-microscopic-proofs.tex` only (plus the untracked
  proposals folder). `git diff --stat -- chapters bib`: 1 file changed, 33 insertions — all of
  them this package.
- **Uncommitted (author to commit).** Nothing was staged, committed, stashed, restored or
  branch-changed; `bib/` untouched.

## Backup

`scratch/integrator-backup/166-a-rank4-local-weyl-products/chapters/appH-microscopic-proofs.tex`
(sha1 `3a3f17734688035883fa2125921c15015cde1bbb`, 1,036,996 B — the verified PRE).
