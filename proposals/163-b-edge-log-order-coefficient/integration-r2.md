# Integration record - item 163 (b-edge-log-order-coefficient), integration ordinal 88

- Date: 2026-12-03
- Branch: local/gpu (already checked out; no branch created or switched)
- Integrator action: single-file manuscript edit, left UNCOMMITTED for the author (no git
  add/commit/checkout/stash/reset/restore/push run by the integrator; scripts/build_check.py
  restored the tracked PDF as its only permitted git write).

## Verdict (accepted review)

Verdict line, verbatim from `review-r2.md`:

    VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Round provenance: r1 payload frozen, shipped under the r2 ACCEPT

`review-r1.md` (round 1) issued ACCEPT WITH REQUIRED REVISIONS (three record-level findings
F1/F2/F3: withdrawn L858 convention flag, S5 mispair relabelling, closer-string record);
`review-r2.md` (round 2) confirms all three closed in the r2 record and that no payload byte
moved: "Payload bytes did not move => r1 certificate applies; no re-cert needed". The integrated
text is therefore the byte-frozen r1 payload (`insert-r1.tex`, unchanged on disk since r1,
sha1 83240a9464028c2c30f66d125eb829d43f72a9d7 / 3,237 B) shipped under the r2 ACCEPT.

## File changed (the only one)

`chapters/appH-microscopic-proofs.tex`. No changes anywhere in `bib/` (payload carries zero
citations; `cite_keys=None`).

## Byte contract (all verified against the live working tree immediately before the write)

| item | value |
|---|---|
| PRE  file | sha1 `f41cc84b2bb41ebe5c2c2197f125f63cc0f31fb4`, 1,025,680 B; 4,961 CRLF terminators, 0 bare LF, no BOM |
| payload block | `insert-r1.tex` bytes [13:-2]: 3,222 B, sha1 `f2426806423fd78ebe5d752bc5746d8ed02dc61b` |
| rendered payload | block + CRLFCRLF: 3,226 B, sha1 `f2dcaa93d1383927d38e95aa40b9d4237135a835` |
| anchor | `\paragraph{Nearest published statements` - count 1, byte offset 266,925, line 1200, preceded by CRLFCRLF |
| splice | `new = live[:266925] + payload + live[266925:]`; byte-identical (asserted before and after write) to `proposals/163-b-edge-log-order-coefficient/appH-spliced-r1.tex` |
| POST file | sha1 `610b8f2531e33742ccd661f98bb4c741e0fc44a5`, 1,028,906 B; 4,970 CRLF terminators, 0 bare LF, no BOM |

Backups (restore path; no git used): `scratch/appH-pre88.bak` and
`scratch/integrator-backup/163-b-edge-log-order-coefficient/chapters/appH-microscopic-proofs.tex`
(both sha1 `f41cc84b2bb41ebe5c2c2197f125f63cc0f31fb4`, the PRE bytes).

## Build (`python scripts/build_check.py`)

    pass 1 OK, 489 pages
    bibtex OK, 0 warnings
    pass 2 OK, 489 pages
    pass 3 OK, 489 pages
    overfull hbox: total 0, >=2pt 0, max 0.00pt (fail threshold 2.00pt)
    undefined citations: 0, undefined references: 0
    undefined/multiply-defined warnings: 0
    pdf restored
    git diff --check: clean
    BUILD_CHECK PASS pages=489

Pre-integration baseline (gatekeeper certificate, review-r1.md): 489 pp, 0 Overfull >2pt,
0 undefined/multiply-defined. Pages unchanged (489); no Overfull box above 2pt added (0 before,
0 after). Tracked `namcg-book7.pdf` restored by the script; `git status` shows it unmodified.

## Invariants on `chapters/appH-microscopic-proofs.tex`

| string / check | PRE | POST | required POST |
|---|---|---|---|
| `close nothing in Problem~B.` (new payload closer) | 0 | 1 | 1 |
| `do not close Problem~A.` | 12 | 12 | 12 |
| `Status: OPEN` | 11 | 11 | 11 |
| `CRITICAL PATH` | 11 | 11 | 11 |
| `PROGRAMME CONDITIONAL` | 59 | 59 | 59 |
| anchor `\paragraph{Nearest published statements` | 1 | 1 | 1 |
| payload first 60 bytes (`\paragraph{Order \\(\\LUV^2\\): the edge integral and the logar`) | 0 | 1 | 1 |
| bare LF | 0 | 0 | 0 |
| BOM | none | none | none |

Payload join verified: `back[266921:266925] == CRLFCRLF` and the payload's first 40 bytes sit at
offset 266,925; the new paragraph precedes the anchor paragraph exactly once.

## Status labels

No status, priority or completion-classification label was added, removed or changed. Problem B
remains `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.` in the
problem-ledger appendix; nothing in the payload claims DERIVED.

## Working tree at integration (pre-existing, preserved byte for byte)

Modified before this integration and untouched by it: `reports/graph/frontier.yaml`,
`reports/ledger.md` (orchestrator bookkeeping). Untracked and untouched: `proposals/158-*-`
through `proposals/163-*/` folders, `reports/sme-scout-20261202-1232.md`,
`reports/sme-scout-20261203-0405.md`. `chapters/appH-microscopic-proofs.tex` also carried earlier
integrations' pending edits before this one; all are preserved, and this package's part is the
single inserted paragraph at line 1200 (the 9 added CRLF lines / 3,226 bytes above).

## Disposition

Integrated as accepted. Everything is left UNCOMMITTED in the working tree on `local/gpu` for the
author's own diff review and commit.
