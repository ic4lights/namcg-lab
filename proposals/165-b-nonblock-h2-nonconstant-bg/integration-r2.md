# Integration record — 165-b-nonblock-h2-nonconstant-bg, round 2

Date: 2026-12-04. Integrator run on branch `local/gpu` (HEAD 8c0a9fe, tree clean at
dispatch except untracked `proposals/165-b-nonblock-h2-nonconstant-bg/` files).
Review accepted: `review-r2.md` line 1 `VERDICT: ACCEPT | MILESTONE: none | FLAGS: none`;
round r2 matches `proposal-r2.md`; no LABEL-CHANGE-PROPOSED. Guard flag
`.claude/state/allow_chapters` verified present before editing (author-kept).

## Preconditions verified

- Branch: `git branch --show-current` = `local/gpu` (matches dispatch).
- Target PRE: `chapters/appH-microscopic-proofs.tex` sha1
  `c43583c5243602236c80800b0b2267ba0fcdbd4f`, 1,033,328 B (exact pin).
- Artifacts: `payload_src_r2.tex` sha1 8098780a (3,672 B), `insert-r2.tex` e92fd93f
  (3,679 B), `appH-spliced-r2.tex` 3a3f1773 (1,036,996 B) — all exact pins.
- Anchor re-anchored on TEXT per review finding 1: line
  `\paragraph{Nearest published statements and the reduced-action charge mechanism (conditional; not closure).}`
  occurs exactly once in the live tree (offset 274573 = the pins' live offset; line 1215;
  preceded by CRLFCRLF). No BOM, zero bare LF in PRE.
- Payload rendered canonically from `payload_src_r2.tex` per `make_payload_r2.py`
  (@@BLOCK-A@@ lines CRLF-joined, `payload = block + CRLF + CRLF`): payload string
  3,668 B sha1 prefix `2f1e3f1e`, block 3,664 B sha1 prefix `b3635cab` — both match pins.

## Splice

- Method: canonical replace `pre[:i] + payload + pre[i:]` at the unique anchor index,
  binary I/O (bytes throughout; no escape-processing layer). Outside-region byte identity
  `post.replace(payload, b'') == pre` verified.
- Backup of PRE written first:
  `scratch/integrator-backup/165-b-nonblock-h2-nonconstant-bg/chapters/appH-microscopic-proofs.tex`
  (sha1 c43583c5..., 1,033,328 B, verified after copy).

| item | value |
|---|---|
| PRE sha1 / bytes | c43583c5243602236c80800b0b2267ba0fcdbd4f / 1,033,328 |
| POST sha1 / bytes | 3a3f17734688035883fa2125921c15015cde1bbb / 1,036,996 |
| target POST (appH-spliced-r2.tex) | 3a3f1773... / 1,036,996 — **byte-identical: YES** |
| byte delta | +3,668 B (= payload string length) |
| anchor line before / after | 1215 / 1222 (+7: 6 block lines + blank-line join) |
| anchor offset | 274573 (text re-anchored; offset matched the live pin) |
| EOL / BOM after edit | CRLF-only, zero bare LF, no BOM |

## Invariant counts (PRE -> POST, byte counts in appH)

- `Problem~B remains open and PROGRAMME CONDITIONAL.`: 9 -> 10 (payload closer).
- `close nothing in Problem~B.`: 1 -> 1 (unchanged; this paragraph keeps the 163 wording elsewhere).
- `do not close Problem~A.`: 12 -> 12.
- `Status: OPEN`: 11 -> 11. `CRITICAL PATH`: 11 -> 11.
- `PROGRAMME CONDITIONAL`: 59 -> 60 (+1; the new closer sentence contains the string —
  the overlapping-count case flagged in the dispatch; actual counts reported).
- New labels: 0 (`\label{` 16 -> 16). Citations: 0 (`\cite` 230 -> 230; no BibTeX change).
  No status label, priority or completion classification touched anywhere.

## Build (`python scripts/build_check.py --fast`, run after the edit)

    pass 1 OK, 491 pages / bibtex OK, 0 warnings / pass 2 OK, 491 pages / pass 3 OK, 491 pages
    overfull hbox: total 0, >=2pt 0, max 0.00pt (fail threshold 2.00pt)
    undefined citations: 0, undefined references: 0
    undefined/multiply-defined warnings: 0
    pdf restored
    git diff --check: clean
    BUILD_CHECK PASS pages=491   (exit 0)

Pages 491 (= certificate 491). Overfull >2pt: 0 added (review cert baseline: total 0,
max 0.000 pt; build total 0). Tracked `namcg-book7.pdf` restored by build_check (not in
git status). No text was re-fixed; the accepted text went in verbatim.

## Final tree state

- `git status --porcelain`: ` M chapters/appH-microscopic-proofs.tex` + the untracked
  proposal-folder files only. `chapters/appH-microscopic-proofs.tex` is the sole modified
  tracked file (7 inserted lines per `git diff --stat -- chapters bib`); `bib/` clean.
- **Nothing staged, nothing committed** (author reviews and commits). No branch created
  or switched; no stash/reset/restore used on chapters/; PDF restore by build_check only.
- Rollback material if the author rejects: restore from
  `scratch/integrator-backup/165-b-nonblock-h2-nonconstant-bg/chapters/appH-microscopic-proofs.tex`
  (PRE bytes verified).

## Conclusion

INTEGRATED — POST byte-identical to the accepted, certificate-verified
`appH-spliced-r2.tex` (sha1 3a3f17734688035883fa2125921c15015cde1bbb). BUILD_CHECK PASS.
Left in the working tree, uncommitted, for the author.
