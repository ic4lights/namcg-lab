# JOURNAL — proposal 239-b-stationarity-assembly, round 1

Date: 2026-12-18. Agent: researcher. Branch: local/gpu (read-only; no git writes).

## Round 1 artifacts (this folder)

| file | sha1 | size (B) |
|---|---|---|
| `proposal-r1.md` | `440cfc7140a14ba07977502e81cb5fe82edcd810` | 32,625 |
| `verify239_r1.py` | `eac7f20e893289fa568e25988934beb93e2f0de9` | 10,967 |
| `verify239_r1_output.txt` | `c12bad3f4cf3a8b70645b04160b4e7c7bcdf304e` | 1,426 |
| `JOURNAL.md` | self-pin deferred (fixed-point loop) | - |

Pin of `proposal-r1.md` above is post-fix (the only edit after the
initial write was the claim-table row-9 escape fix, `\(` opened with a backtick instead of
`\)`, corrected via an exactly-once Python string replace, count verified = 1 before the swap).

## Inputs read (pins re-verified at session start; all MATCH the dispatch)

| file | sha1 | size (B) |
|---|---|---|
| `chapters/appH-microscopic-proofs.tex` | `8285d3b6f8f38c724e173f53a05025b8dd726bee` | 1,364,799 |
| `chapters/ch17-agenda.tex` | `76e2d8bfbb938631eae3295fa3caef30097e6e34` | 39,763 |
| `reports/ledger.md` | `1da1dd38a877a2a656fd956d0922a5cbd4c320d5` | 1,173,840 |
| `reports/graph/frontier.yaml` | `4629afc2ecbb6a8acf296abc5211abbb1c7c4014` | 3,561,304 |
| `scratch/digest.md` | `a4abf20b8ab1e1a1ecb290807266ad9ca7892c56` | 27,753 |
| `chapters/ch06-entanglement-equilibrium.tex` | (read; target ranges only) | |
| `chapters/ch08-heat-kernel.tex` | (read; target ranges only) | |
| `reports/sme-scout-20261218-0859.md` | (read; leads only) | |

## Actions taken (this round)

1. Read digest + targeted reads (list in proposal "Source reading"); re-hashed all load-bearing
   pins; confirmed the L2373 anchor occurs exactly once by direct string count on the current
   file bytes.
2. Assembled the analysis: decomposition of the missing step into (T1) stationarity,
   (T2) area contribution, (T3) map; traced the item-235..238 transmission data to the area
   sector only; localised the stationarity to the modular side (Problem A) and the map
   (Problem F). No re-derivation of the integrated lineage.
3. Wrote `verify239_r1.py` (22 checks, sections A-E; five positive controls, all FIRE; sympy
   only) and captured its stdout to `verify239_r1_output.txt` (`TOTAL: 22 checks, 0 failures`,
   exit 0).
4. Wrote `proposal-r1.md` (full package, required section order, DRAFT payload fence anchored
   between the item-238 payload end and the L2373 anchor).
5. Fixed one escape typo in the claim table (row 9) via exactly-once replace; re-scanned the
   file for unbalanced math delimiters (the four flagged lines are intentional multi-line math
   spans; delimiters balance across lines) and for stray backticks outside fences (none).
7. Verification pack re-run once after the fix: output byte-identical (sha1
   `c12bad3f4cf3a8b70645b04160b4e7c7bcdf304e` unchanged), exit 0.
8. No file outside this proposal folder was created, modified, deleted, renamed, staged or
   committed. No git write commands were run. No scratch/ directory was used.

## Verification re-run command

`cd proposals/239-b-stationarity-assembly && python verify239_r1.py` — expected
`TOTAL: 22 checks, 0 failures`, `ALL CHECKS PASS`, exit 0, five `FIRE` lines.
---

## Round 2 (2026-12-18) — certification + findings disposition

Pre-r2 JOURNAL.md state (the r1 entry above is untouched): sha1
63a1825b30094179d3327adf20a6f8a10dbe703e, 3,230 B.

Gatekeeper review-r1 verdict (verbatim, first line confirmed by direct read):
VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION |
PROGRESS: first | OPEN: 0/0.

Findings disposition:
- Minor 1 (RESEARCHER-DECISION, map-sentence compression): ADOPTED — the gatekeeper exact
  sharpening from review-r1.md Finding 1, extracted programmatically (not retyped); r2 fence
  of record + verified byte-diff shipped (diff confined to the OLD region; reversal identity
  asserted in build239_payload.py and verify239_r2.py A3).
- Minor 2 (attribution item-231 vs item-227): ADOPTED as proposal-record correction (r2
  record operative; frontier L3362 re-verified live: the record is "the item-227 dependency
  record (standing)", quoted inside the item-231 edge).
- Minor 3 (citation range off-by-one): ADOPTED as proposal-record correction (appH L2445
  re-verified live: the independence phrase starts L2445; the displayed term is L2441-2444).
- Observation (near-identical closers): ADDRESSED — wrapped-closer GuardConfig (this
  payload closer wraps across two fence lines, item-238 pattern); closer token pinned unique;
  blank-line join pinned in the splice accounting.

r2 artifacts (sha1 / bytes):
- proposal-r2.md: aba09ecc230a16817cb739a24023ba8682249787 / 32,429
- verify239_r2.py: d101b04a496df9cb27eff9dd8da204ed06127471 / 9,716
- verify239_r2_output.txt: 8b1dbc40b9cabf8879530d934d52f503aee772f3 / 2,015
  (33 checks, 0 failures, 5 controls FIRE)
- scratch/payload239_r2_canonical.tex: bf6ba5318e0facd2853c209c8368c952bbb4f8b0 / 2,450
  (34 backslashes, 29 CRLF pairs, 28 fence lines)
- scratch/build239_payload.py: e6cb838fd61ef3e474f7dc2eda0761723e9071be / 7,413
- scratch/emit239_payload.py: 65915806ca3027b8f5d902953f35cd53f4af0723 / 4,988
- scratch/guard239_r2.py: ca756af6ae8ea2a4f0cdf8a960547ba9736ce9bf / 3,652
- scratch/cert239_r2.py: 8af775b4426f896b96f2d3a34c50fe1f786fad84 / 4,061
- scratch/_239_fill_r2.py: 3da92cd74fa689433124f09f79f6cf35b4b5fc89 / 3,706 (one-time
  certification-fill script)
- scratch/_239_fence_dump.txt: b1dcc624ec97531383521bd838334985fbfc37b7 / 2,419 (fence dump
  used for the proposal insert)

Certification results:
- build: BUILD PASS (pins as above).
- emit: EMIT CROSS-CHECK PASS (proposal-r2.md fence == canonical; independent
  reconstruction from r1 fence + review sharpening == fence of record).
- guard: escape_survival {}; payload guards CLEAN; all 24 positive controls FIRED;
  GUARD PASS.
- payload_kit selftest: SELFTEST PASS (23 controls).
- cert: CERT PASS — anchor PRE line 2373 -> POST line 2402; payload POST lines 2373-2401;
  Problem B label lines L2202-2205 byte-identical; item-238 payload exactly once in PRE and
  POST; rc=[0,0,0,0]; undefined citations/references/multiply-defined 0/0/0; Overfull total
  0, >2.0pt 0, max 0.000pt (baseline); 579 pages; probes x1 each; git diff --check rc=0 +
  control FIRED; PRE 8285d3b6.../1,364,799 B; INS bf6ba531.../2,450 B; POST
  681437c7bbeba54084fc1aef3b8ba6770a17d022/1,367,249 B.
- r1 pack re-run: exit 0, stdout byte-identical to verify239_r1_output.txt (sha1 c12bad3f...
  unchanged).

r1 artifacts remain byte-immutable (re-verified live): proposal-r1.md
440cfc71.../32,625; review-r1.md 92190ace.../16,998; verify239_r1.py eac7f20e.../10,967;
verify239_r1_output.txt c12bad3f.../1,426.

No files outside proposals/239-b-stationarity-assembly/ and scratch/ (git-ignored) were
changed. No git write commands were run. build_check.py / make_digest.py NOT run.
