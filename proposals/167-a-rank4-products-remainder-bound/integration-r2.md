# Integration record — item 167 r2, ordinal 92 (2026-12-04)

Package: chart-vs-frozen products remainder on the A_{4,12} stationary background (Problem A section,
sec:status-A). Verdict relied on: `review-r2.md` — `VERDICT: ACCEPT | MILESTONE: none | FLAGS: none`,
disposition "Integrate as-is". No LABEL-CHANGE flag. Proposal round 2 / review round 2 (rounds match).
Driver: `scratch/splice167.py` (python -I), canonical `payload_kit.splice_before` (scripts/payload_kit.py).

## Preconditions
- Branch `local/gpu` verified (`git branch --show-current`); no branch created/switched.
- Guard flag `.claude/state/allow_chapters` present (author-kept); not created/deleted.
- `git status --porcelain` at start: `M chapters/appH-microscopic-proofs.tex` (ordinal-91 pending
  integration, preserved byte-for-byte), `M reports/graph/frontier.yaml`, `M reports/ledger.md`
  (pre-existing orchestrator coordination files, outside integrator scope, untouched), untracked
  `proposals/166-*` and `proposals/167-*`. No `bib/` change in this package (payload `\cite` count 0).

## Pre-flight (live bytes, integrator-measured)
- PRE `chapters/appH-microscopic-proofs.tex` sha1 **db4ea3286cc37f0630ecaad74741e53521058c73**, 1,039,156 B,
  0 bare LF, no BOM — matches ACCEPT pin.
- INS `payload-r2.tex` sha1 **966011194940e6bb3f8935614aaa46badf62b664**, 4,018 B, CRLF-only (70), ASCII,
  no BOM, ends CRLF-CRLF — matches ACCEPT pin.
- Anchor `\paragraph{Products of the frozen local model at the stationary point.} Fix \(y_*=(\zeta_*,p_*)\) with`
  (with trailing CRLF): count exactly **1**, live byte **83,336**, line **644**, blank-line (CRLFCRLF) preceded
  — matches ACCEPT.
- Pre-edit backup FIRST: `scratch/integrator-backup/167-a-rank4-products-remainder-bound/chapters/appH-microscopic-proofs.tex`
  sha1 db4ea3286cc37f0630ecaad74741e53521058c73 (= PRE), verified by sha1sum.

## Splice and POST
`pk.splice_before` asserts: anchor unique, blank-line preceded, payload ends CRLFCRLF, payload absent from PRE,
replace/slice agreement, byte accounting. splice_report:
- POST sha1 **75492d2df57f50283819a254824396b7111a352e**, 1,043,174 B = PRE + 4,018 exactly — matches ACCEPT pin.
- anchor PRE line 644 -> POST line 714; payload occupies POST lines 644–713.
- Written file re-hashed on disk to the POST value; 0 bare LF; no BOM; anchor count 1 at line 714.
- Slice identity asserted before write: POST[:83336] == PRE[:83336] and POST[87354:] == PRE[83336:] —
  the ordinal-91 pending text and all other bytes untouched.

Driver-run note: the first driver execution ABORTED BEFORE ANY WRITE (assert precedes file write) on the
closer-token invariant measured contiguously; see next section. Driver corrected to a line-wrap-aware
measurement; re-run OK; PRE on disk was unchanged between runs (assert fired pre-write).

## Invariants (baseline = live PRE bytes as measured above; any dispatch-stated historical total is superseded by the live file)
| token | PRE | POST | delta | expected |
|---|---|---|---|---|
| `closes nothing in Problem~A.` (contiguous) | 1 | 1 | 0 | see note |
| `closes nothing in Problem~A.` (unfolded, CRLF->space TeX join) | 1 | 2 | **+1** | +1 |
| `Status: OPEN` | 11 | 11 | 0 | 0 |
| `CRITICAL PATH` | 11 | 11 | 0 | 0 |
| `PROGRAMME CONDITIONAL` | 60 | 60 | 0 | 0 |
| `\label{` definitions | 16 | 16 | 0 | 0 |

NOTE (live-PRE supersession): the dispatch expected the closer `closes nothing in Problem~A.` to read
PRE 1 -> POST 2. Live PRE contiguous count is 1, but the payload's closer sentence is HARD-WRAPPED across a
CRLF (`...and it closes nothing in\r\nProblem~A.`), so the contiguous byte count is unchanged (1 -> 1) while
the unfolded count is 1 -> 2: the payload adds exactly one closer sentence, as intended. The splice's POST
byte hash equals the gatekeeper-certified POST exactly, which independently fixes the bytes; no text was
altered to chase a count. Status/priority/completion tokens appear 0 times in the payload and were not
altered; no status label touched. `\cite` 0, new `\label` 0 in payload.

## Build
`python scripts/build_check.py`: pass 1 OK 493 pages; bibtex OK 0 warnings; pass 2 OK 493 pages; pass 3 OK
493 pages; **Overfull hbox total 0, >=2pt 0, max 0.00pt** (adds zero boxes above the 0-box baseline recorded
in review-r2's cert); undefined citations 0; undefined references 0; undefined/multiply-defined warnings 0;
tracked PDF restored (git status shows `namcg-book7.pdf` unmodified).
`git diff --check`: overall exit 1 is caused SOLELY by 54 flagged trailing-whitespace lines in
`reports/ledger.md` (lines 3298–3351, the orchestrator's appended item-166 ledger record, present and flagged
BEFORE this integration — the known ledger CRLF-vs-LF autocrlf artifact, memory `ledger-crlf-diffcheck-artifact`,
not a manuscript failure; reports/ is not integrator-writable). Restricted to scope, `git diff --check -- chapters bib`
is CLEAN (only the known autocrlf CRLF->LF notice on appH). Manuscript checks: all PASS.

## Final working-tree state (left UNCOMMITTED — author reviews and commits)
- `M chapters/appH-microscopic-proofs.tex` — `git diff --stat`: 103 insertions(+), 0 deletions =
  33 lines (pending ordinal 91, item 166) + 70 lines (this package), byte-verified PRE+4,018 = POST.
- `M reports/graph/frontier.yaml`, `M reports/ledger.md` — pre-existing orchestrator changes, untouched.
- Untracked: `proposals/166-a-rank4-local-weyl-products/`, `proposals/167-a-rank4-products-remainder-bound/`.
- No git add/commit/stash/reset/checkout/switch/stash anywhere; no branch created or switched;
  no status/priority/completion label changed.

## Paths
- Changed: `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex`
- Backup: `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\integrator-backup\167-a-rank4-products-remainder-bound\chapters\appH-microscopic-proofs.tex` (sha1 = PRE)
- Driver: `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\splice167.py`
- Record: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\167-a-rank4-products-remainder-bound\integration-r2.md`
