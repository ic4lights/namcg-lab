# Proposal 308-a-slice-relative-bound, round 3

## Result
Unchanged from r2. Round 3 makes one change, the review-r2 n1 citation locator. No mathematics, scope, guard
semantics or bib entry changes. Everything else is byte-identical to r2: payload, splice anchor and BIB-POST.

## Target and status
Unchanged from r2 (Problem A, route (b), sub-problem 2). The status is quoted verbatim from appH L16-17: "Status:
OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." The work is
PROGRAMME-CONDITIONAL, and the critical-path set A, B, C, D1, E, F, G-derived, N is unchanged.

## Source reading
Digest + targeted reads: review-r2.md, the r2 generator, and the r2 payload source. PRE pins were re-hashed
directly:
- appH: decfa75a5483b5e92ddf2d13548afbfe735cafbd / 1746776, OK.
- bib: 44e884dbf55a1a2322a301abf0f654522bcb2c05 / 46313, OK.

## Research and reasoning
n1, adopted as ruled. Widder's Theorem 21 (Chapter VI, §21) assumes f is analytic. The continuous version used by
the payload ("a continuous w_q ...") is the closing remark of §21 on p. 275, as verified by the gatekeeper from
the scan. Following the ruling on (a), the word "continuous" stays and only the locator changes. The m = 0
positive statement uses only the necessity direction.

## Claim classification
Unchanged from r2.

## Proposed changes
`chapters/appH-microscopic-proofs.tex`:
- **Payload.** The r2 payload with exactly one substitution (+31 B):
  - old: `a kernel of positive type~\cite[Chapter~VI, Theorem~21]{Widder1941}, a continuous`
  - new: `a kernel of positive type~\cite[Chapter~VI, Theorem~21 and the closing remark of \S21]{Widder1941}, a continuous`
- **Splice.** Insert before the same full anchor as in r2,
  `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:`. The anchor
  occurs once in PRE and is the first paragraph after item 219's paragraph.
- **Payload files.** The final payload is `payload_appH_r3.crlf.tex` and the spliced file is
  `appH-microscopic-proofs-spliced-r3.tex`.

`bib/namcg.bib`: unchanged from r2. Append Widder1941 (`widder.bib`). `namcg-spliced-r3.bib` is byte-identical to
`namcg-spliced-r2.bib`.

Ledger wording for the integrator: "Widder 1941, Ch. VI, Thm 21 and closing remark of §21".

## Verification scripts
- `build_src_r3.py`: applies n1 to `payload_src_appH_r2.tex` (anchor count 1) and writes
  `payload_src_appH_r3.tex` (sha1 294426b9a936a720dc037920534571e381d80d09, 8044 B). Output is in `build_src_r3.out`.
- `make_payload_r3.py`: a copy of `make_payload_r2.py` with these edits:
  - the source and output file names;
  - the exact-locator assert and its print (r2 L51-52, now L51-53), now on
    `\\cite[Chapter~VI, Theorem~21 and the closing remark of \\S21]{Widder1941}`, plus an assert that the old
    locator is absent;
  - the matching MUST entry;
  - a new control (r3 L75-79): deleting the backslash of `\S21` must make escape-survival fire. It fires, so `\S`
    is counted by the kit's `\\[A-Za-z]+` multiset.

  Output is in `make_payload_r3.out`.
- `cert-r3.log`: the out-of-repo compile certificate.
- `diff_r2_r3.txt`: the source, payload, generator and spliced-appH diffs. The bib is identical (cmp).

Reproduction pack (from the repository root):
```
python proposals/308-a-slice-relative-bound/build_src_r3.py
python proposals/308-a-slice-relative-bound/make_payload_r3.py
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/308-a-slice-relative-bound/appH-microscopic-proofs-spliced-r3.tex bib/namcg.bib=proposals/308-a-slice-relative-bound/namcg-spliced-r3.bib
```
Expected output from `make_payload_r3.py` (rc 0):
- 59 CTRL-FIRED/BCTRL-FIRED lines (r2's 58 plus `CTRL-FIRED escape-survival \S (backslash dropped)`), 0 DEAD.
- `escape-survival: CLEAN`.
- `PRE   sha1 decfa75a5483b5e92ddf2d13548afbfe735cafbd  1746776 B`
- `INS   sha1 b4d3677c7efd50df34a0b5f3ab10a10eafb73714  8096 B  CRLF=51`
- `POST  sha1 bbe1824ddc10b4cbc24a05b9b845af2fa997821b  1754872 B`, and the POST recomputed by slicing is equal.
- `BIB POST sha1 6a035774a5b604ba35f4a6c2404a026abdbab0d7 46513 B`, unchanged.

Expected cert output:
- rc=[0, 0, 0, 0]; 0 undefined, 0 multiply defined; bibtex Warning-- 0.
- `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`.
- 696 pages; `CERT PASS`.

Byte check: replacing `Theorem~21]` with `Theorem~21 and the closing remark of \S21]` in `payload_appH_r2.crlf.tex`
reproduces `payload_appH_r3.crlf.tex` exactly (+31 B).

## Decisions Taken
- n1 (a): keep "continuous" and cite the closing remark, as the gatekeeper ruled. The alternative, "analytic",
  would require an unstated analyticity lemma, so it is rejected.

## Milestone assessment
Routine.

## Status-label recommendation
None. Labels unchanged.

## Author decision needed
None.

## Remaining open step
Unchanged from r2.

## Special instructions for the gatekeeper
Verify only the following:
- there is a single +31 B substitution;
- the new `\S` control fires;
- INS/POST/BIB-POST match the pack;
- the cert shows 0 Overfull >2pt.
No other content changed.
