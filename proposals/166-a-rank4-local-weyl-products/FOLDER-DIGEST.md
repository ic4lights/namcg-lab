# FOLDER-DIGEST — item 166, round 2 (2026-12-04)

Edge: A.map.rank4-local-weyl-products. Payload splices one paragraph before the
Problem A `Missing step.` anchor in `chapters/appH-microscopic-proofs.tex`.
Live PRE sha 3a3f17734688035883fa2125921c15015cde1bbb (1,036,996 B; `make_digest.py
--check` → DIGEST CURRENT at r2; anchor re-verified from live bytes at byte **83,336**
(0-based), line 644, count 1, CRLFCRLF-preceded).

Round-1 note correction (review finding 4): the r1 digest said "byte 83,363" — that is
the start of the anchor's SECOND line (+27 B); the anchor proper begins at 83,363−27 =
**83,336**, line 644. Anchor and spliced bytes were always correct; only the note was
wrong. The r1 "digest STALE" flag is also corrected: the review disproved it (live sha
matched the PRE pin); r2 confirms DIGEST CURRENT.

Round 2 (review-r1: ACCEPT WITH REQUIRED REVISIONS) applies findings 1-3 to the payload
(one-token display `Q_*`→`Q`; model-window opener + exact/leading-order scope; regime
chain `t\gg(\ell r_*)^{1/2}\gg\ell^2` as `\ell\to0`) and finding 4 here. Superseded-by-
copy: r1 files retained byte-identical; r1 payload `7292bbd479`/1,972 → r2 payload
`1d4208368c`/2,160 (+188 B, 4 edits). **Only the r2 bytes may be integrated** (review
disposition: do not integrate r1 bytes).

## r2 artifacts (integration-relevant)

| file | bytes | sha1 (10) | role |
|---|---|---|---|
| proposal-r2.md | 21245 | cc141c916a | round-2 proposal (findings addressed, decisions) |
| review-r1.md | 10801 | f7ea314ada | gatekeeper review (4 findings, scoping) |
| payload_src_r2.tex | 2160 | 1d4208368c | r2 manuscript payload (ASCII, CRLF, no BOM) |
| insert-r2.tex | 2160 | 1d4208368c | byte-identical copy for the integrator |
| appH-spliced-r2.tex | 1039156 | db4ea3286c | POST = PRE + payload (cert input) |
| make_payload_r2.py | 7597 | 6d3bd92739 | RAW generator: kit guards + 6 finding guards, controls fire |
| verify166_products_r2.py | 19658 | 04207919df | 53 checks + 5 teeth (rename + CTRL-E) |
| verify166_products_r2.out | 4692 | fe104f8a58 | `MOY166 PASS=53 FAIL=0 TEETH_FIRED=5`; CTRL-E `= 657/16` |
| _patch_verify_r2.py | 2884 | f0e5bb4ee9 | audit: r1→r2 verify byte-surgery |
| pins166_r2.py | 1718 | f2df3f4679 | r2 + superseded-r1 pins → `PINS PASS` |
| cert_r2.out | 683 | 32b0ae34c6 | `CERT PASS` rc=[0,0,0,0], 493 pp, Overfull >2pt = 0, capped run |

## r1 artifacts (superseded, preserved byte-identical; pins166_r2 checks the two load-bearing ones)

TARGET.md 4193/0eb4903de6 · proposal-r1.md 19110/40dac257ed ·
verify166_products.py 18092/d0fdabf19c · verify166_products.out 4286/b05dec795c ·
make_payload_r1.py 4522/16ba3ab462 · payload_src_r1.tex 1972/7292bbd479 ·
insert-r1.tex 1972/7292bbd479 · appH-spliced-r1.tex 1038968/1fb61e038e ·
cert_r1.out 666/09f029a248 · pins166_r1.py 1404/f3631f70b6

## Reproduce r2 (hard caps per author directive 2026-12-04; each completes < 60 s except cert ~19 s)

From the folder:
`timeout 300 python -I verify166_products_r2.py`
→ `MOY166 PASS=53 FAIL=0 TEETH_FIRED=5`, info line `CTRL-E Q_*-side HS value = 657/16`
(= review-166 closed form at ℓ=1, r_*=2, s=2, t=3; Q-side value 9/16 — inequality tooth).

From the repo root:
- `timeout 300 python -I proposals/166-a-rank4-local-weyl-products/make_payload_r2.py`
  → guards CLEAN, `payload guards: CLEAN` (22 kit CTRL) + 6 r2 CTRL fires (CTRL-F1-DISP,
  CTRL-F1-KEEP, CTRL-F2-WIN, CTRL-F2-EXACT, CTRL-F3-REG, CTRL-JOIN),
  `PRE 3a3f17734688/1036996 → INS 1d4208368c/2160 → POST db4ea3286c/1039156`, `GEN PASS`
  (rewrites payload_src_r2.tex, insert-r2.tex, appH-spliced-r2.tex byte-identically).
- `python -I proposals/166-a-rank4-local-weyl-products/pins166_r2.py` → `PINS PASS`.
- `python -I scripts/payload_kit.py selftest` → `SELFTEST PASS (23 positive controls fired)`.
- `python -I scripts/run_capped.py --timeout 570 -- python -I scripts/payload_kit.py cert "%TEMP%/cert166_r2b" chapters/appH-microscopic-proofs.tex=proposals/166-a-rank4-local-weyl-products/appH-spliced-r2.tex`
  → `CERT PASS`, Overfull >2pt = 0 (matches cert_r2.out; run_capped rc=0 wall≈18.8 s).

Note for future runs: the Bash tool eats backslashes inside heredocs — byte-level patch
scripts with match patterns were written with the Write tool, not heredocs.

No files outside this folder were changed; no git write command was run; no
status/priority/completion label touched.
