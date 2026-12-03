# Integration record - item 159 round 2 (ordinal 84)

Date: 2026-12-02. Integrator applied gatekeeper ACCEPT (review-r2.md, line 7:
`VERDICT: ACCEPT | MILESTONE: no | FLAGS: none`) for proposal-r2.md, round 2 match.
Branch local/gpu (already checked out). No branch operations, no staging, no commits.
`.claude/state/allow_chapters` verified present before editing; not created or removed.

## Byte accounting

- PRE  chapters/appH-microscopic-proofs.tex
  sha1 825d838a19ac7c6379bf7686568174e2679ea7fc, 1,010,337 B (matched live tree)
- INS  proposals/159-a-finite-measure-collar-weyl-classification/insert-r2.tex
  sha1 99ea2c6431219a996ab11fe860c8a9a7a6993215, 4,437 B, CRLF=75, bare LF=0
  (matched the proposal-r2.md pin table and the live file)
- POST chapters/appH-microscopic-proofs.tex
  sha1 aa23b6e2ae7e7cbcd378a8f6d66f2cd9f709e602, 1,014,774 B
  byte-identical to proposals/159-a-finite-measure-collar-weyl-classification/appH-spliced-r2.tex

Operation: pure insertion, new_bytes = pre[:68009] + insert_bytes + pre[68009:].
All drift preconditions checked before writing: PRE hash/size, anchor sequence
`Missing step.}\r\nAn error-controlled identification` exactly once, closer count
`do not close Problem~A.` = 10, INS hash/size, INS all-CRLF. Insertion-only is
byte-proven: result equals the gatekeeper reference splice (PRE + INS) exactly.

## Anchor and layout

- Anchor PRE: byte offset 68009 = start of `\paragraph{Missing step.}`, line 467
  (anchor text `Missing step.}` begins at byte 68020).
- Anchor POST: byte offset 72446, line 542.
- Payload occupies POST lines 467-540 (content), join blank line 541
  (payload ends CRLF CRLF); anchor resumes at line 542.
- Closer `do not close Problem~A.`: 10 -> 11.
- CRLF preserved after write: 0 bare LF in the whole file.

## Bibliography

No BibTeX entries in the accepted package and no citations in the payload;
bib/namcg.bib untouched. build_check bibtex pass: 0 warnings.

## Build

`python scripts/build_check.py`: BUILD_CHECK PASS pages=485
(pass 1 OK 485 pp; bibtex OK 0 warnings; pass 2 OK 485 pp; pass 3 OK 485 pp;
overfull hbox total 0, >=2pt 0, max 0.00pt, fail threshold 2.00pt;
undefined citations 0, undefined references 0, undefined/multiply-defined
warnings 0; tracked PDF restored; git diff --check clean).
Matches the r2 out-of-repo certificate (485 pp, 0 overfull >2pt, 0 undefined).
No Overfull \hbox added vs the pre-integration baseline.

## Scope and hygiene

- Only chapters/appH-microscopic-proofs.tex modified by this integration.
- No status label, priority or completion-classification text touched.
- No status-label change proposed or required by this package.
- Backup of the untouched target: scratch/integrator-backup/
  84-159-finite-measure-collar-weyl/chapters/appH-microscopic-proofs.tex
  (sha1 825d838a19ac7c6379bf7686568174e2679ea7fc).
- Nothing staged or committed. git status shows only the pre-existing session-start
  entries (appH, frontier.yaml, ledger.md, proposals/158, proposals/159,
  sme-scout report) with appH still M, now containing this uncommitted integration
  on top of the earlier pending one.
