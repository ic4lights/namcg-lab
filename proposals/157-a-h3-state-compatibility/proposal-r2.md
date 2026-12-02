# Proposal 157-a-h3-state-compatibility, round 2 (record-only revision round)

## Result
Round-1 payload stands ACCEPTED-unmodified (review-r1 verdict: "the manuscript payload is
unaffected and integrable as-is"). This round executes the single required action of review-r1
(finding 1): the D1 rho-evenness chain in the **record** `proposal-r1.md` (L97-99, round-1
numbering) is replaced by the gatekeeper-authorized corrected snippet. No manuscript, payload,
insert, or spliced artifact was touched. The corrected chain introduces **no new assumptions**:
it applies the stated C-condition `a_-(k,\sigma)=\overline{a_+(-k,-\sigma)}` exactly twice
(once at `(k,\sigma)` read right-to-left, once at `(-k,\sigma)` read left-to-right) to the
definition `\rho(\ell)=a_-(\ell)\overline{a_+(\bar\sigma\ell)}` evaluated at `(-k,\sigma)`;
each equality was independently re-derived this round and matches the gatekeeper's
"verified by my direct computation" annotation.

## Finding 1, quoted (review-r1.md, ## Findings, item 1)
"the displayed chain `\rho(-k,\sigma)=a_-(-k,\sigma)\overline{a_+(k,-\sigma)}
=\overline{a_+(k,-\sigma)}a_-(k,\sigma)=\rho(k,\sigma)` has two false intermediate equalities:
by the stated definition ρ(−k,σ)=a_-(−k,σ)conj(a_+(−k,−σ)) (not conj(a_+(k,−σ))); and the
second step silently requires a_-(−k,σ)=a_-(k,σ), which is not established. [...] Required
action: replace the chain in `proposal-r1.md` with the corrected version below [...]"

## Byte-level before/after (the one changed block, bytes 7044-7191 of the round-1 file, CRLF)
BEFORE (148 B, CRLF form):
```
\(\rho(-k,\sigma)=a_-(-k,\sigma)\,\overline{a_+(k,-\sigma)}
=\overline{a_+(k,-\sigma)}\,a_-(k,\sigma)=\rho(k,\sigma)\), even under
\(k\mapsto-k\).
```
AFTER (177 B, CRLF form; = review-r1 `## Corrected snippet` fenced block, 175 B LF form,
byte-exact, fences excluded):
```
\(\rho(-k,\sigma)=a_-(-k,\sigma)\overline{a_+(-k,-\sigma)}
=a_-(-k,\sigma)\,a_-(k,\sigma)=\overline{a_+(k,-\sigma)}\,a_-(k,\sigma)=\rho(k,\sigma)\), even under
\(k\mapsto-k\).
```
Delta: the first `\overline{a_+(k,-\sigma)}` argument `(k,-\sigma)` becomes `(-k,-\sigma)` and
its preceding `\,` is dropped (per the authorized snippet); the intermediate member
`a_-(-k,\sigma)\,a_-(k,\sigma)=` is inserted. The endpoint `=\rho(k,\sigma)\), even under
\(k\mapsto-k\).` is byte-identical, and the record keeps the `\(k\mapsto-k\)` spelling.
Net file delta +29 B: 28,535 -> 28,564.

**Surrounding-prose truth check (required):** "Reality: \(VC=CV\) reads ..." and
"The exact statement verified mechanically is: ..." were each re-read; both remain true of the
corrected chain (the C-condition statement is unchanged and is exactly what is substituted; the
mechanically verified endpoint statement `\rho(-k,\sigma)=\rho(k,\sigma)` and its four check
tokens are untouched). **No word-level truth fix needed; none made.**

## Finding 2, process correction (review-r1 informational finding / item-118 convention)
Round 1's `patch_r1.py` edited the hash-pinned record in place without pinning the pre-patch
bytes. This round: the superseded bytes of the round-1 record were copied **unchanged** to
`proposal-r1-submitted.md` **before** any edit, and both endpoints are pinned below. The new
fixer `fix_d1_r2.py` refuses to run unless the live target equals the pre-fix pin, so a second
application cannot silently double-apply.

Preserved-bytes pin pair:
- superseded (round-1 submitted) record: sha1 `1872c9179229f11a93c22cb624432f6e33cb8a41`, 28,535 B  (= `proposal-r1-submitted.md`, byte-identical copy verified at copy time)
- corrected record (this round):          sha1 `b2b0630de9a8b63e53239460034b8d70ac40c255`, 28,564 B

## Fixer and guard audit
`fix_d1_r2.py` (one-shot, `python -I fix_d1_r2.py [--selftest]`): pre-guards G1 pre-pin
(sha1+size), G2 CRLF-only, G3 old-chain count==1, G4 corrected-chain count==0, G5 forbidden-form
scan of the payload; write via `open(..., newline="\r\n")` of LF-normalized text; post-guards on
re-read bytes P1 corrected-chain once, P2 old-chain absent, P3 endpoint phrase `even under`
count 6 (unchanged), P4 EOL integrity (no bare LF, no stray CR), P5 `k\mapsto-k` count 10
(unchanged), P6 backslash-survival scan (`\rho`, `\overline`, `\mapsto`, `\sigma`, `\,`,
`\,a_-`). Every guard has an injected positive control; selftest result: **FIRED=11/11**
(C1 wrong-pre-pin->G1, C2 old-chain-absent->G3, C3 old-chain-twice->G3, C4
corrected-present-pre-fix->G4, C5 bare-LF->G2, C6 corrected-twice->P1, C7 stray-CR->P4, C8
forbidden-in-NEW->G5, C9 endpoint-phrase-lost->P3, C10 LF-only-output (fires P1 ahead of P4),
C11 clean-pass: real pre-fix data passes all guards and yields byte-exactly
`base.replace(CRLF-OLD, CRLF-NEW, 1)`, with `len(NEW)=175` pinned against the review block).

## Unchanged artifacts (re-hashed this round; all match the review-r1 / round-1 pins)
| file | sha1 | bytes | pin status |
|---|---|---|---|
| `payload_src_r1.tex` | `f0c3e8a6cf81d4eaf8983258268bfa71ce7ca702` | 2,069 | match |
| `insert-r1.tex` | `938a26f20332bd789e31d318c20dd3fa9d4132df` | 2,095 | match |
| `appH-spliced-r1.tex` | `b0758af7d08b0fcbb16a76c39fcfa8729378a971` | 1,008,344 | match |
| `chapters/appH-microscopic-proofs.tex` (live) | `3b8a0847add90974400a864fbdb4a8dc6bd87e8c` | 1,006,249 | match |

## Full folder file table (sha1 / bytes)
Reproduce with `python -I manifest_r2.py` (its stdout is the authoritative full table
**including** this self-referential file, which cannot embed its own hash).

| file | sha1 | bytes |
|---|---|---|
| `appH-spliced-r1.tex` | `b0758af7d08b0fcbb16a76c39fcfa8729378a971` | 1,008,344 |
| `cert_r1.out` | `8fed7d8ed01756c7b36c62ed9a9d1f74f81a301d` | 654 |
| `cert_r1_gatekeeper.out` | `e2e93dd7244f3d3b5442d05c4e5843529a593f1d` | 693 |
| `extract_snippet_r2.py` | `797cf04c0a2384a976c73f0e4ba482ea7af20265` | 300 |
| `fix_d1_r2.py` | `e6d711a66815c0533425fb32032dd15d3d00cf50` | 8,276 |
| `insert-r1.tex` | `938a26f20332bd789e31d318c20dd3fa9d4132df` | 2,095 |
| `make_payload_r1.py` | `5b1c0bfcaca072f74353c4191bc74eb256833422` | 3,973 |
| `manifest_r2.py` | `c494d4fc50ebbff1542638a6405bcd3e47f041e6` | 889 |
| `patch_r1.py` | `00226679bf0b9054b5e3396b14380097650dc7dc` | 1,430 |
| `payload_src_r1.tex` | `f0c3e8a6cf81d4eaf8983258268bfa71ce7ca702` | 2,069 |
| `probe_r2.py` | `5aa70e6aca20134b5066d28923905cafeb2f5c3d` | 548 |
| `proposal-r1-submitted.md` | `1872c9179229f11a93c22cb624432f6e33cb8a41` | 28,535 |
| `proposal-r1.md` (corrected) | `b2b0630de9a8b63e53239460034b8d70ac40c255` | 28,564 |
| `proposal-r2.md` | self-referential; see `manifest_r2.py` stdout | (see manifest) |
| `review-r1.md` | `185d00acac5f07c593c36fb32e8af8d4ed55aa6c` | 10,365 |
| `token_count_r1.py` | `e32a1518571fb9f2e73154ff753af0fea8301a62` | 1,471 |
| `verify_157_r1.out` | `8425e779c5bc3bc7e4e6914066eeee5532f192cb` | 1,254 |
| `verify_157_r1.py` | `f644fc0ff176f73be99c29f88874d7ca64bd64e5` | 14,226 |

## Withdrawn-form scan (post-fix `proposal-r1.md`)
`W#` 0, `W\#` 0, "even in sigma" 0, `even in \sigma` 0, `CWC` 0; `\(k\mapsto-k\)` spelling
retained (10 occurrences). The forbidden strings appear only as guard literals inside
`fix_d1_r2.py` (the permitted place per review-r1).

## Integration pins (restated verbatim from review-r1 Recommended disposition; unchanged)
- Re-hash live `chapters/appH-microscopic-proofs.tex` at splice time: must be
  `3b8a0847add90974400a864fbdb4a8dc6bd87e8c` / 1,006,249 B (re-confirmed this round; abort on drift).
- Splice on the unique two-line anchor `\paragraph{Missing step}` CRLF + `An error-controlled
  identification`, byte 63,921 (PRE line 418); never anchor on the bare heading (9 occurrences).
- INS = `proposals/157-a-h3-state-compatibility/insert-r1.tex`, sha1
  `938a26f20332bd789e31d318c20dd3fa9d4132df`, 2,095 B, 25 CRLF, 0 bare LF.
- Expected POST = `pre[:63921]+ins+pre[63921:]`: sha1 `b0758af7d08b0fcbb16a76c39fcfa8729378a971`,
  1,008,344 B = `appH-spliced-r1.tex` on disk. Closer token 8->9; payload inserted at POST lines
  418-442 (anchor moves 418->443).
- Then `python scripts/build_check.py`: expect 483 pages, 0 Overfull >2pt, 0 undefined; leave
  uncommitted for the author.

## Milestone assessment
Routine (record-only fix; no manuscript change, no status change).

## Status-label recommendation
None. Problem A verbatim in the problem-ledger appendix stays
"Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME
CONDITIONAL." Nothing in this round bears on it.

## Author decision needed
None.

## Remaining open step
Unchanged from round 1: the payload integrates as-is (ordinal-82 candidate); closing Problem A's
original target still needs the ranked avenues of review-r1 "Scope of what is established"
(avenue 1: defect components of a matrix-natural state).

## Special instructions for the gatekeeper
Verify: (i) the four frozen-file re-hashes; (ii) `proposal-r1-submitted.md` byte-identical to the
round-1 pin `1872c917...`/28,535; (iii) `python -I fix_d1_r2.py --selftest` prints FIRED=11/11;
(iv) the corrected block in `proposal-r1.md` is byte-identical to the review-r1 `## Corrected
snippet` fenced block (CRLF-joined) and appears exactly once with the old block absent;
(v) no change to any `.tex` or to `review-r1.md`, `patch_r1.py`, `make_payload_r1.py`,
`verify_157_r1.py`, `token_count_r1.py`, `cert_r1*.out`, `verify_157_r1.out`. Scripts
`probe_r2.py`, `extract_snippet_r2.py`, `manifest_r2.py` are this round's read-only probes.
