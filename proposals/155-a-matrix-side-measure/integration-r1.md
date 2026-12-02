# Integration record — item 155 r1, integrated ordinal 80 (2026-12-02)

Integrator run on branch `local/gpu` per gatekeeper ACCEPT `review-r1.md` (first line
`VERDICT: ACCEPT`, round r1 matching `proposal-r1.md`, no LABEL-CHANGE-PROPOSED flag; Recommended
disposition: "Integrate as-is as ordinal 80"). Guard flag `.claude/state/allow_chapters` present.
No bib entry in this package (payload carries zero `\cite`; proposal and review confirm no bib
changes) — `bib/` untouched.

## Pins verified before write (all matched; abort-before-write script `make_splice_80.py`)

- PRE (live `chapters/appH-microscopic-proofs.tex` at splice time):
  sha1 `e24431f60c4c7d703be16c04d2d94c33fe1b0afa`, 1,000,541 B, 4,630 lines — matches dispatch pin
  and proposal.
- `payload_src_r1.tex`: sha1 `917b56e9f042e3a35bffd936ab030e3c559f8a91`, 2,277 B — matches the
  proposal's file table (LF source pin).
- INS: no `insert-r1.tex` existed at dispatch; GENERATED from `payload_src_r1.tex` with
  `scripts/payload_kit.py::to_crlf_payload` (the gatekeeper-pinned canonical fold) and saved as
  `insert-r1.tex`. Empirical result: sha1 `33912450a801e63235f1ee5348d87c975e876439`, 2,303 B =
  2,277 source + 24 CR bytes + 2-byte blank-line join; 25 CRLF terminators (24 payload lines + the
  join blank line). Matches the dispatch/review INS pin exactly.
- Anchor: the two-line pair `\paragraph{Missing step.}` CRLF + `An error-controlled identification`
  occurs exactly ONCE, at byte offset 58,213 = PRE line 376. Bare substring
  `\paragraph{Missing step.}`: 9 occurrences (one inline non-CRLF variant at byte 262,389; the
  earlier "8" was a CRLF-suffixed count) — never used as the anchor. Anchor/offset checks passed.
- Splice identity: POST constructed in memory as `PRE[:58213] + INS + PRE[58213:]`; asserted
  sha1 `687abc1b2d2fea7151441f2f98599b46958d4f4c`, 1,002,844 B (POST pin) AND byte-identical to
  `appH-spliced-r1.tex` on disk, all BEFORE any file was modified.

## Write and post-write sanity

- Backup taken first: `scratch/integrator-backup/080-155-a-matrix-side-measure/chapters/appH-microscopic-proofs.tex`
  (byte copy of PRE, git-ignored scratch).
- Live file after write: sha1 `687abc1b2d2fea7151441f2f98599b46958d4f4c`, 1,002,844 B = POST pin.
  Byte-exact splice, CRLF preserved, no BOM.
- Line count: 4,655 = 4,630 + 25 (INS carries 25 CRLF terminators; the dispatch's "(24)" counted
  payload lines — empirical value used per the dispatch's own instruction).
- Closer token `do not close Problem~A.`: 6 -> 7 (+1, as certified).
- Anchor still unique (1); payload occurrence 1; Problem A ledger lines L16-20 byte-identical to PRE.
- `git diff --stat -- chapters bib`: `chapters/appH-microscopic-proofs.tex | 218 +...`,
  218 insertions(+), 0 deletions(-) — insertions only (this package's 25 lines plus the author's
  earlier pending appH integrations, preserved byte for byte). `bib/` absent from the diff.

## Build (`python scripts/build_check.py`, repo root, after write)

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

- Pages: 483 — matches the gatekeeper-certified 481 -> 483 splice-flow cascade (Finding 3 of the
  review); recorded as 483, not the 481 baseline.
- Max Overfull \hbox 0.00pt: adds nothing above the pre-integration baseline (0 boxes >= 2pt).
- `git diff --check` fully clean (the pre-announced ledger.md whitespace artifact did not fire).
- `namcg-book7.pdf` not modified in git status (tracked PDF restored by `build_check.py` itself).
- Post-build re-hash: live appH still `687abc1b2d2fea7151441f2f98599b46958d4f4c` (POST pin).

## Git hygiene

No git write commands were run (no add/commit/checkout/switch/branch/stash/reset/restore/push/merge/
rebase); the sole restore was `build_check.py`'s own tracked-PDF restore. No status label touched.
Everything left UNCOMMITTED in the working tree for the author's own review and commit.

## Artifacts written by this integration

- `chapters/appH-microscopic-proofs.tex` (POST bytes only)
- `proposals/155-a-matrix-side-measure/make_splice_80.py` (this run's splice script)
- `proposals/155-a-matrix-side-measure/insert-r1.tex` (generated CRLF payload, pin-verified)
- `proposals/155-a-matrix-side-measure/integration-r1.md` (this file)
- `scratch/integrator-backup/080-155-a-matrix-side-measure/chapters/appH-microscopic-proofs.tex` (PRE backup)
