# Item 180 journal

## r1 (2026-12-06, researcher)
- Checked HEAD 43100d5. `git diff --stat 43100d5` over the 11 target files is empty. The dirty files (appF, appH,
  ch01, ch04, bib) are not touched.
- Scan: 15 `Problem~\ref{sec:status-*}` sites outside appH, all `sec:status-I`, and 0 in appH. This matches the
  frontier edge list.
- Stress sites appE L16, appJ L118 and ch18 L6 are confirmed defects against thm:conservation (ch11 L137). appJ L35
  concerns the total stress and is not a defect.
- edit180_r1.py was first patched with a non-raw Python heredoc. That turned `\b` of `\begin` into a backspace and
  `\r` of `\ref` into CR. I excised the block and reinserted it through a Write-tool helper with raw strings. The
  file was checked for control bytes (none) and for the residual-ref assert, which fired before the fix.
- make180 first run: the kit's bare-LF control was DEAD on single-line blocks. Blocks are now guarded with their
  terminal CRLF. Result: MAKE180 PASS, 348 FIRED, 0 DEAD.
- cert180-r1.out: CERT PASS. 0 undefined refs and 0 Overfull boxes; 509 pages over the current dirty tree; probes
  14/2/1/1.
- The `__pycache__/` folder in this proposal folder is a by-product of importing edit180_r1 and can be ignored.
- Hashes: edit180_r1.py a1f5666c9d908673cad93a8b9d56a29507ac831b; make180.py edb1877317f8c516f5238224c47d6eab55694851.

## r2 (2026-12-06, researcher)
- Addressed review-r1. Finding 1: added S4 (ch13 PRE L338-339) using the review's corrected snippet verbatim.
  Finding 3 (optional): adopted in the same S4 replace-once (L344-345, "an extra density outside a conserved total
  stress"); judged accurate because the framework requires the extra stress to enter the conserved total
  (eq:cons-thm), not to be separately conserved. Finding 2 (full scan) is left to the gatekeeper/orchestrator.
- PRE re-hashed over the live tree: all 11 equal the r1 pins (ch13 f305038a11bd66ccca103867375ad4567e5f5e04 / 17258).
- New files only: edit180_r2.py (imports edit180_r1 unchanged, adds S4, pins the 10 reused r1 POST files byte for
  byte with a mutation control), make180_r2.py, make180-r2.out, ch13-cores-galaxies-spliced-r2.tex, cert180-r2.out,
  proposal-r2.md. No r1 file edited (edit180_r1.py a1f5666c..., make180.py edb18773... unchanged).
- make180_r2: rc 0, MAKE180-R2 PASS, 375 CTRL-FIRED, 0 DEAD, 19 payload guards CLEAN; S4 delta +\ref OK; ch13 changed
  PRE line ranges (338,339), (344,345), (408,408).
- ch13 r2 POST 3995a0adb2ad1fd4e9e244a2caab2da9d738ed60 / 17374 (r1 451b86f0... / 17270 superseded).
- payload_kit selftest: SELFTEST PASS (23 controls). cert180-r2.out: CERT PASS, rc [0,0,0,0], 0 undefined refs,
  Overfull hbox total 0, 509 pages / 3689812 B, probes 14/3/1/1/1/1, diff --check rc 0 with control FIRED.
- The out-of-repo scratch dir cert180r2 in the session scratchpad could not be removed (rm denied); it is outside
  the repository.
- Hashes: edit180_r2.py 47d507baaa43309d7cff9d0d35de027624fcf5fa; make180_r2.py 6d6ccaeca0010ee1cfa8e26779b6585cb4302556.
