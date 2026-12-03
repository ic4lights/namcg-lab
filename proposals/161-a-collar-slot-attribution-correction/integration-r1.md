# Item 161 r1 - integration record (integration ordinal 86)

Date 2026-12-03. Branch local/gpu (pre-checked-out; never switched). Nothing staged,
nothing committed: the change is left UNCOMMITTED in the working tree for the author.
Basis: proposal-r1.md + review-r1.md (VERDICT: ACCEPT | MILESTONE: none | FLAGS: none |
PROGRESS: first | OPEN: 0/0), target chapters/appH-microscopic-proofs.tex.

## PRE / POST

- PRE  sha1 1e40050ce02b027607a2091635fb554b9b07656c, 1,020,109 B (live before splice;
  matched the proposal pin and the dispatch step-1 pin before any write)
- POST sha1 6165a5eb9061e270c28425339c99031da39d9b51, 1,021,242 B (re-read after write;
  equals appH-spliced-r1.tex byte-for-byte)
- Backup (byte-exact, sha1 verified equal to live before any write):
  scratch/integrator-backup/161-a-collar-slot-attribution-correction/chapters/appH-microscopic-proofs.tex

## Generator re-run (as the gatekeeper recommended)

python -I proposals/161-a-collar-slot-attribution-correction/make_payload_r1.py (repo root):
PRE guard 1e40050c/1,020,109 OK; payload guards CLEAN; controls fired 20 CTRL + 3 MCTRL +
2 JCTRL + 1 ECTRL (escape-delta-rho) + 1 KCTRL (closer-count 12 unchanged) + 1 ECTRL
(bare-lf); BLOCK A/B/C at pre offsets 69616/70377/71006, each count 1; INS net +1133 B
(payload 1653 B sha 2923196f); POST 6165a5eb9061e270c28425339c99031da39d9b51 / 1,021,242;
IDEMPOTENT PASS; GEN PASS. Regenerated artifacts byte-identical to the shipped pins:
insert-r1.tex 32c19c994a87918f31d52ccdf799101821e6b172 / 1,676 and appH-spliced-r1.tex
6165a5eb9061e270c28425339c99031da39d9b51 / 1,021,242.
Count note (gatekeeper minor finding): CTRL-FIRED lines are 20, not the 19 self-reported
by the proposal (extra fired control token-count:\nu_c); record 20 in the ledger entry.

## Splice as applied (REPLACE, three ordered replace-once operations)

Independent rebuild in scratch/int161_step45.py: old literals taken from proposal-r1.md
(sha8-checked), new blocks parsed from payload_src_r1.tex (2d520846/1,650, LF), joined
CRLF, each old count == 1 in the live tree (anchors unique; the false anchor "with the
label shift" occurred exactly once pre-splice):

- Block A: pre [69616, 69842)  old 226 B sha e6ba2621 -> new 1061 B sha f35f84b6
- Block B: pre [70377, 70548)  old 171 B sha 50556f9a -> new 313 B sha 64770247
- Block C: pre [71006, 71107)  old 101 B sha adb05c71 -> new 257 B sha 7d1b787c

True single diff window between live and result: pre [69766, 71104) (1,338 B) replaced by
post [69766, 72237) (2,471 B); prefix < 69766 and suffix from pre 71104 / post 72237 are
byte-identical (verified). Net len(result) - len(live) = 1,021,242 - 1,020,109 = +1,133.

Contract note (for the record, no action needed): the dispatch step-4 formula treats
insert-r1.tex as the contiguous new region, but that file is the @@BLOCK-A/B/C@@ artifact
container (3 markers + the three CRLF new blocks = 1,676 B); the literal expression
live[:69766] + insert_bytes + live[71104:] yields 1,020,447 B and contradicts the
dispatch's own POST size assertion. The accepted operation (the three replaces,
equivalently live[:69766] + result[69766:72237] + live[71104:]) was applied and satisfies
every dispatch assertion: len(result) == 1,021,242; sha1(result) == sha1(appH-spliced-r1.tex);
result == appH-spliced-r1.tex BYTE-EXACTLY (independent recomputation).

## Sanity asserts (values from scratch/int161_step45.py, all on result bytes)

- result.count(b'with the label shift') == 0                    -> 0  (was 1 in live)
- result.count(b'do not close Problem~A.') == 12                -> 12 (live 12)
- result.count(b'Status: OPEN') == 11                           -> 11 (live 11)
- result.count(b'CRITICAL PATH') == 11                          -> 11 (live 11)
- result.count(b'PROGRAMME CONDITIONAL') == 59                  -> 59 (live 59)
- paragraph-85 region (b'\paragraph{Complexified label structure' -> unique anchor
  b'Missing step.}\r\nAn error-controlled identification'; both counts 1; 5,346 B):
  byte-identical live vs result                                -> True
- bare LF: result.replace(b'\r\n', b'').count(b'\n') == 0       -> 0

## Build (python -I scripts/build_check.py)

No citations added (no bibtex step required; the script's own bibtex pass ran anyway).

- pass 1 OK, 487 pages
- bibtex OK, 0 warnings
- pass 2 OK, 487 pages
- pass 3 OK, 487 pages
- overfull hbox: total 0, >=2pt 0, max 0.00pt (fail threshold 2.00pt)
  -> adds 0 Overfull \hbox above 2pt vs the cert/pre-integration baseline (0)
- undefined citations: 0, undefined references: 0
- undefined/multiply-defined warnings: 0
- pdf restored (tracked namcg-book7.pdf unchanged; git ls-files -m lists no modification)
- git diff --check: clean
- BUILD_CHECK PASS pages=487

## Status labels and tree state

- No status / priority / completion-classification label was touched: the label counts
  above are identical PRE/POST and the Problem A ledger passage lies outside the diff
  window. No status label was added, removed or changed anywhere.
- reports/ledger.md and reports/graph/frontier.yaml were not touched (orchestrator-owned;
  their pre-existing modifications are untouched).
- Earlier uncommitted integrations (e.g. ordinal 85) remain in chapters/appH and other
  files byte-for-byte; this package's part is the three replace blocks at pre
  [69766, 71104) shown by git diff --stat (195 insertions total across pending changes).
- Nothing was committed or staged by the integrator; the only git operation run was
  build_check.py's internal restore of the tracked PDF.
