# JOURNAL - item 241-b-per-ray-area-response, round r1

Work log, session of 2026-12-19. All paths relative to
`proposals/241-b-per-ray-area-response/`. Repository root
`C:/Users/redgi/Projects/namcg-lab@gpu`. Branch `local/gpu` (no git write
command run; read-only git only).

## Pins of record

| artifact | bytes | sha1 |
|---|---|---|
| `diag241_case1.py` | 2779 | `d325bc0dcdb9b3cf76bbccdcca40d2e9f9158689` |
| `diag241_dichotomy.py` | 3137 | `dba4c2f5f2d9a5c13d570f25c5f95921e27ebd46` |
| `diag241_disc.py` | 2751 | `8d64968bcfc3332ee78e27b2b2cc6b8e207d4789` |
| `diag241_n1.py` | 2871 | `31f3b87b42f6d7f2d041444d2896d22e4ed1be32` |
| `diag241_twist.py` | 1351 | `f9995dd51c21e38f30183e8588db610c831c90be` |
| `explore241.py` | 6127 | `e75b4dc99813ae8ccfef36ed062a5986d44f33a6` |
| `explore241b.py` | 6078 | `a46585d039b3647eca2aab48a427b55829aba9b7` |
| `explore241c.py` | 5736 | `31d2caf8cff774a1764c5a2e4e2b4829b757ac74` |
| `explore241d.py` | 3573 | `03148fd0073141b14414b79d876cd5cb490f80ca` |
| `explore241e.py` | 4617 | `a0d9bc829cb004ae1e86674c2a131aac22f97ff4` |
| `explore241f.py` | 5614 | `7e30d725497f92a269951ddb2411483ff4b6fa7e` |
| `explore241g.py` | 2335 | `bf51631d73f540ee0ad976072d4b7f04550298c7` |
| `explore241h.py` | 5854 | `3f4cd6c9748796b21fb9a0646e720ccbea1c22bc` |
| `payload_241_r1.tex` | 3505 | `a93ff9aea7a4571136fa7a010e98f87ac7e6a99f` |
| `proposal-r1.md` | 31506 | `a783a03ef4b9d00110a965b913d002b07060797e` |
| `verify241_r1.py` | 15263 | `ca7d8ae6cd34f2936b7cade5e8b292163f78d6e0` |
| `verify241_r1_output.txt` | 4722 | `d71a177ed1b58f58aea97be72b3ac44d4c9ffd12` |

External pins read (not written):

| file | bytes | sha1 | CRLF |
|---|---|---|---|
| `chapters/appH-microscopic-proofs.tex` (PRE) | 1372301 | `b6bc2d8609eecbc1cd56d53b46c5e6b822e862c8` | 7017 |

Predicted POST after the splice (computed in memory; no repo file written):
size 1375806, sha1 `377ed4de7340fb34b9faa9a0d00c71356f1fadb0`, CRLF 7033.

## Log

1. **source reading.** Read appH L2200-2217, L2255-2284, L2305-2329, L2373-2474, L2528-2577, L2694-2733 in full; re-read the item-240 C4 n=2 closed form at L2434-2442. Verified the PRE pin and the anchor (count 1, period outside the closing paren). Extracted the full frontier record for B.nonblock-h2-per-ray-area-response.
2. **mechanism study (explore241e-h).** Lattice-guided root finding; vectorized tr M (fixed an einsum broadcast bug by matmul); integrand-tail diagnostic showing the per-ray Bessel sum approaches n with a 1/sqrt(x) tail; first regularization attempt with an I_0 reference (later REJECTED).
3. **s2 re-run.** Re-ran proposals/038-lambda2-frame-entropy/s2_twisted_cone_constant.py: all twelve (n,a) pairs reproduce C(n,a)=B_2(a)/(2n)-n/12 to <=1.4e-11. Established that the twisted lattice sum has a vanishing tail while the per-ray root sum does not.
4. **diag241_n1.** n=1 sharp test. Plane identity sum_m ive(|m|,x)=1 to 1e-16 at six x. Per-ray tail ratio (1-sum)/ive(0,x) -> 0.9998 for tau=(1.1,0.9), sigma=(0.1,-0.1); -> 0.002 for tau=(1.05,0.95), sigma=(0.0,0.2), which carries a sub-unit root at 0.1698. First sighting of the dichotomy.
5. **diag241_twist.** Twisted lattice (n=1, a=0.3): sum -> 1 with the tail vanishing by x=20 (1.5e-14); int_0^X (sum-1) dx = -0.20999901 stable from X=20 to 900, giving C=-0.105. Confirms the Bessel-sum machinery is exact on the twisted uniform cone, so the per-ray failure is not in the machinery.
6. **diag241_dichotomy.** Four data sets. Three with mu_min ~ 0.98-1.0 diverge like -sqrt(X/2pi) (C(400)=-7.97 against the predicted -7.9789). One with mu_min=0.1698 behaves differently. Uniform n=1 control C=7.9e-15.
7. **diag241_case1.** The sub-unit-root case: dC/dlogX constant (-0.00796 over X=150..6400); integrand tail -1.246e-6 at x=6400 = -0.00797/x exactly. Established the LOG regime and its 1/x tail.
8. **diag241_disc.** sigma=0 dilation family tau=(1+d,1-d): mu_min ~ 0.032 d -> 0, C(100)=C(400)=C(1600) exactly, C ~ -0.0807 d^2. A CONVERGENT subclass, and the continuity argument that the obstruction is a representation defect.
9. **verify241_r1 (first run).** 12 checks + 11 controls. 8/12 passed, 5/11 fired. Three defects found: (a) C2 used a sign-change scan on uniform data, where tr M - 2 = -4 sin^2 is tangential and never changes sign -> rewrote C2 analytically; (b) ker_dim used matrix_rank, precision-limited at a simple root -> switched to the ||M-I||_F dichotomy; (c) the C2 and second C7 controls had inverted polarity.
10. **verify241_r1 (packaged run).** 12/12 checks passed, 11/11 controls fired. Output saved to verify241_r1_output.txt. Root-range policy fixed: |mu| <= 2.2 X + 20 (e^{-x}I_nu is ~5e-5 of its nu=0 value at nu = x/2).
11. **payload_241_r1.tex.** Written with exact byte control: CRLF-only, UTF-8 no BOM, trailing blank line embedded. 3505 B, sha1 a93ff9aea7a4571136fa7a010e98f87ac7e6a99f, 16 CRLF. Backslash-survival guards (11 tokens) and the CRLF/BOM/trailing-blank assertions all passed.
12. **splice prediction.** Anchor byte-copied, count verified 1. POST computed in memory: 1375806 B, sha1 377ed4de7340fb34b9faa9a0d00c71356f1fadb0, 7033 CRLF. No repo file written.
13. **margin scan.** Minimal document at C:\Users\redgi\AppData\Local\Temp\margin241r1\margin241.tex (book preamble from namcg-book7.tex). Two pdflatex passes: 0 Overfull \hbox, 0 Underfull \hbox, 0 undefined control sequences, PDF produced. Threshold 2 pt: PASS. Temp dir left in place for author cleanup.
14. **proposal-r1.md.** Written. Headline: bounded obstruction to the Bessel-sum substitution, with the exact mechanism, both divergence regimes, the validated uniform reductions, the convergent subclass, and the ranked open avenues. No label, scope, definition or status change proposed.

## Rejected during the session

- The `I_0` counterterm regularization (`explore241h.py`): residual drift ~1e-3 per 150 in X, and it over-corrects the convergent subclass. Not canonical; rejected (Decisions Taken, item 2).
- Reporting the `sigma = 0` value `-0.0796 d^2` as the headline: a fit on one family at the trivial cone; rejected (Decisions Taken, item 1).
- Asserting the physical constant is finite: only conditional on the continuity argument; downgraded to a conditional claim.

_Log written 2026-12-19 11:29._

# JOURNAL - item 241-b-per-ray-area-response, round r2

Work log, session of 2026-12-19 (continuation). Append-only: everything above this
line is the frozen r1 record. All paths relative to
`proposals/241-b-per-ray-area-response/`.

## R8 record hygiene

Before appending, `JOURNAL.md` was byte-copied to `JOURNAL_241_r1_backup.md` and
asserted byte-identical (6,268 B, sha1 `795fa0c58a69b977982eb8b2191428f8d9469ad1`).

**Deviation from the dispatch.** R8 named `scratch/JOURNAL_241_r1_backup.md`.
CLAUDE.md forbids `scratch/` for this agent and restricts writes to the assigned
proposal folder, so the backup was written inside
`proposals/241-b-per-ray-area-response/` instead. The backup itself is
byte-identical to the pre-append `JOURNAL.md`; only the location differs.

## r1 pins (re-verified live in r2; all FROZEN, none moved)

| artifact | bytes | sha1 |
|---|---|---|
| `payload_241_r1.tex` | 3505 | `a93ff9aea7a4571136fa7a010e98f87ac7e6a99f` |
| `proposal-r1.md` | 31506 | `a783a03ef4b9d00110a965b913d002b07060797e` |
| `review-r1.md` | 20657 | `6b7ea54c5542d5c96c8b6111fae2c5c3f968b0ca` |
| `verify241_r1.py` | 15263 | `ca7d8ae6cd34f2936b7cade5e8b292163f78d6e0` |
| `verify241_r1_output.txt` | 4722 | `d71a177ed1b58f58aea97be72b3ac44d4c9ffd12` |

External pin re-verified live: `chapters/appH-microscopic-proofs.tex` (PRE)
1,372,301 B, sha1 `b6bc2d8609eecbc1cd56d53b46c5e6b822e862c8`, 7,017 CRLF pairs.
Unchanged from r1.

## r2 pins

| artifact | bytes | sha1 |
|---|---|---|
| `gen241_r2.py` | 11336 | `5c4bc535abd6947e2c2667cee04647e48dc6bb25` |
| `gen241_r2_output.txt` | 2614 | `5e4a799427fb5bddecd97daf2a763811278c507f` |
| `payload_241_r2_canonical.tex` | 3751 | `f931ab126fc05a44e9ec43facdb4ba52d43768be` |
| `marginscan241_r2.py` | 2869 | `7f36e44a8d557a5d54a5a7dea1c563704e409db2` |
| `marginscan241_r2_output.txt` | 554 | `fc3652833fba655f4796863b11a3038f24db0b15` |
| `cert241_r2.py` | 2756 | `8d3332f236ccc4201e8203b25235a252146d8145` |
| `cert241_r2_output.txt` | 1535 | `cb3c828368f3a1e55b12c5eebbfce4e63d130578` |
| `cert241_r2_baseline_output.txt` | 523 | `42ca1a5c115ec37ba95c91080604ef38f9c2c103` |
| `verify241_r1_rerun_r2_output.txt` | 4722 | `d71a177ed1b58f58aea97be72b3ac44d4c9ffd12` |
| `payload_kit_selftest_r2_output.txt` | 80 | `8c49bb3d89acdafe15a6d139cbf9d7133a9e29b7` |
| `JOURNAL_241_r1_backup.md` | 6268 | `795fa0c58a69b977982eb8b2191428f8d9469ad1` |

`verify241_r1_rerun_r2_output.txt` is byte-identical to the frozen
`verify241_r1_output.txt` (same sha1), confirming the pack was not touched.

**POST prediction for integration, recomputed from scratch (r1's prediction is
NOT carried forward):** size `1,376,052 = 1,372,301 + 3,751`; sha1
`817b678badc8904ef0369c732b73d6e44f8590b2`; CRLF `7,033 = 7,017 + 16`.
(The r1-payload prediction `377ed4de...` / 1,375,806 / 7,033 is superseded.)

## Log (continuing the r1 numbering)

15. **Gatekeeper verdict received.** ACCEPT WITH REQUIRED REVISIONS, MILESTONE
    none, FLAGS none, PROGRESS first, OPEN 0/1. Two required revisions (R1 = F1,
    R2 = F2), six optional findings (F3-F8), five certification requirements
    (R4-R8). `review-r1.md` read in full including the "Corrected snippet" section.
16. **R8 backup.** `JOURNAL.md` byte-copied to `JOURNAL_241_r1_backup.md`,
    byte-identity asserted. Deviation from the dispatch path recorded above.
17. **Generator written (`gen241_r2.py`).** Item-240 pattern: seven documented
    edits applied to the frozen r1 payload, each asserted to occur exactly once
    with its replacement absent, emitting `payload_241_r2_canonical.tex`
    deterministically. Net +246 B (3,505 -> 3,751).
18. **Unicode conversion (R1 requirement).** The gatekeeper's two corrected
    snippets contain U+2014 EM DASH. The payload must stay ASCII-only, so each
    em dash was rendered as the ASCII TeX em dash `---`, keeping the surrounding
    spaces exactly as in the snippet. No other character was changed; the
    corrected content is otherwise verbatim. Both conversions are recorded in
    `proposal-r2.md` with the exact before/after bytes.
19. **Guards (R4/R5).** `payload_kit.check_payload` on the canonical payload with
    a GuardConfig adapted to this payload's distinct closer
    (`...Problem~B, which remains open.\r\n\r\n`, `closer_token`
    `which remains open.`), `labels = chapter_labels() | {eq:per-ray-bessel-sum}`,
    `allow_new_labels=True`, `max_inline=90`. Result: guards CLEAN, 21/21 kit
    positive controls FIRED. Five project-specific regression guards were added
    through `extra_forbidden` (the removed mu=1 criterion, the removed precision
    claim, the strict sum bound, and a universality-claim prohibition) with one
    injected mutation each: 4/4 FIRED. Total 25/25 controls fired.
20. **Backslash survival.** `escape_survival(r1, r2)` reports the command
    multiset change `(ge 2->5, min 0->2, mu 11->13, times 0->1)`, which equals
    the delta predicted by the seven raw-string edits exactly. This is the
    item-144 class check: a non-raw generator string would have desynchronised
    the two. The ledger ## 235 false-positive class (an ordinary English word at
    a line start tripping `escape-tail`) does not apply: no payload line begins
    with a fragment of that list, and the guard is clean.
21. **payload_kit selftest.** `python -I scripts/payload_kit.py selftest`:
    PASS, 23 positive controls fired, splice/replace/bib invariants hold.
22. **Verification pack re-run.** `verify241_r1.py` re-run untouched:
    12/12 checks passed, 11/11 positive controls fired, output byte-identical to
    the frozen `verify241_r1_output.txt`. F5 disposition therefore not-applied
    (the pack is frozen), recorded against the review.
23. **Right-margin scan.** `marginscan241_r2.py`, minimal document with the
    manuscript's line-breaking parameters, two pdflatex passes:
    `C:\Users\redgi\AppData\Local\Temp\margin241r2__7ulgawa\`.
    0 Overfull \hbox, 0 Underfull \hbox, 0 undefined references. Threshold 2 pt:
    PASS. Temp dir left for author cleanup (the r1 dir `margin241r1` also remains).
24. **Out-of-repo compile certificate (R6).** `cert241_r2.py` spliced the
    canonical payload before the anchor in a copy outside the repository and
    compiled the full manuscript. `pdflatex; bibtex; pdflatex; pdflatex`
    rc = [0,0,0,0]; 0 undefined citations; 0 undefined references; 0
    multiply-defined; 0 bibtex Warning--; Overfull \hbox total 0, > 2.0 pt 0,
    max 0.000 pt; output 583 pages; 10/10 text probes found exactly once
    (paragraph head, both corrected regime sentences and their detail clauses,
    the corrected precision sentence, both F6 hedges, and the unchanged
    neighbourhood of the F3 edit); throwaway-repo `git diff --check` rc = 0 with
    the trailing-space control FIRED. **CERT PASS.**
25. **Page-count baseline.** The same certificate run with no replacement gives
    581 pages, 0 overfull, rc [0,0,0,0] (`cert241_r2_baseline_output.txt`). The
    spliced build is 583 pages, so the payload adds 2 pages; the payload alone
    renders to 2 pages in the minimal document, which accounts for the delta.
    The pass criteria are unchanged from baseline.
26. **Splice accounting (R7).** PRE re-verified live (pin unchanged). Anchor
    byte-copied from the live file, count 1, offset 352,780, appH line 2,475,
    period outside the closing paren. `splice_before` POST independently
    recomputed by slicing and found identical. POST 1,376,052 B, sha1
    `817b678badc8904ef0369c732b73d6e44f8590b2`, CRLF 7,033. No repository file
    was written.
27. **proposal-r2.md.** Written with the per-finding dispositions, the exact
    before/after edit blocks, the F4 record correction, the certification block
    and the reproduction pack.

## Finding dispositions (r2)

| finding | severity | disposition |
|---|---|---|
| F1 | major, required | ADOPTED verbatim from the review's corrected snippet, em dashes converted to ASCII `---`; bounded to the three checked data sets; "the same on every data set checked" kept, not strengthened |
| F2 | minor, required | ADOPTED: "each to \(1.5\times10^{-11}\) or better" |
| F3 | minor, optional | ADOPTED: `\mu_k \ge 0` in both places (prose line 2 and display line 5); the pack's C5 already includes the zero channel, so no pack change was needed |
| F4 | minor, observation | RECORDED (proposal-r1.md is frozen): the limit-point/limit-circle record is at appH L2267-2273, not L2274-2278; verified against the live file |
| F5 | minor, observation | NOT APPLIED: `verify241_r1.py` left frozen per the orchestrator recommendation; the C9-ctrl label repeats F1's mis-statement but the control's teeth are intact; see the review |
| F6 | minor, observation | ADOPTED as a light hedge on the two declarative readings (claims #11 conditional, #12 conjecture); "sub-unit channel" kept, because it names the limit-circle range 0 <= mu < 1 recorded at L2267-2273, which is not the divergence-regime criterion F1 removes |
| F7 | minor, observation | RECORDED, no action: the universality of the coefficient beyond the three checked sets stays untested; the payload's "every data set checked" phrasing is kept and is now protected by a regression guard |
| F8 | minor, observation | RECORDED, no action: "every n >= 1" stays a scope statement; n-independence rests on the structural mechanism |

_Log written 2026-12-19 (r2)._

## Addendum (r2, after the first JOURNAL append)

Two cosmetic defects in `gen241_r2.py` were fixed after the append above; the
canonical payload is unaffected (its sha1 is unchanged at
`f931ab126fc05a44e9ec43facdb4ba52d43768be`, 3,751 B, 16 CRLF).

1. A dead variable `SRC` pointing at a non-existent file was removed.
2. The predicted-deltas dictionary was printed unsorted, so its `repr` order
   followed Python's per-process hash randomisation and
   `gen241_r2_output.txt` was not byte-reproducible between runs. It is now
   printed sorted; two consecutive runs give the identical output file.

Superseding pins (the r2 pins table above records the pre-fix hashes):

| artifact | bytes | sha1 |
|---|---|---|
| `gen241_r2.py` | 11273 | `446a509a33ca81db5e2e8990c343e5b8c5dacee4` |
| `gen241_r2_output.txt` | 2614 | `9fc6af132d2d321d22e4b8724205d512edf7366b` |

Re-verified after the fix: `payload guards: CLEAN`; 25 `CTRL-FIRED`, 0 `DEAD`;
`escape_survival` deltas equal to the predicted edit deltas; PRE pin unchanged;
anchor count 1 at offset 352,780; POST prediction
`817b678badc8904ef0369c732b73d6e44f8590b2` / 1,376,052 B / CRLF 7,033.

_Addendum written 2026-12-19 (r2)._

## Addendum 2 (r2, final pins)

Final artifact pins for round r2. All r1 frozen artifacts are unchanged
(`payload_241_r1.tex` `a93ff9aea7a4571136fa7a010e98f87ac7e6a99f`,
`proposal-r1.md` `a783a03ef4b9d00110a965b913d002b07060797e`,
`review-r1.md` `6b7ea54c5542d5c96c8b6111fae2c5c3f968b0ca`,
`verify241_r1.py` `ca7d8ae6cd34f2936b7cade5e8b292163f78d6e0`,
`verify241_r1_output.txt` `d71a177ed1b58f58aea97be72b3ac44d4c9ffd12`).

| artifact | bytes | sha1 |
|---|---|---|
| `proposal-r2.md` | 37384 | `1fef7d8e4d83f3c97279ba3d83aa072fd5823454` |
| `payload_241_r2_canonical.tex` | 3751 | `f931ab126fc05a44e9ec43facdb4ba52d43768be` |
| `gen241_r2.py` | 11273 | `446a509a33ca81db5e2e8990c343e5b8c5dacee4` |
| `gen241_r2_output.txt` | 2614 | `9fc6af132d2d321d22e4b8724205d512edf7366b` |
| `marginscan241_r2.py` | 2869 | `7f36e44a8d557a5d54a5a7dea1c563704e409db2` |
| `marginscan241_r2_output.txt` | 554 | `fc3652833fba655f4796863b11a3038f24db0b15` |
| `cert241_r2.py` | 2756 | `8d3332f236ccc4201e8203b25235a252146d8145` |
| `cert241_r2_output.txt` | 1535 | `cb3c828368f3a1e55b12c5eebbfce4e63d130578` |
| `cert241_r2_baseline_output.txt` | 523 | `42ca1a5c115ec37ba95c91080604ef38f9c2c103` |
| `fencecheck241_r2.py` | 1489 | `c1bc8e7025992487cf1f3d98b77ad51034d5d84d` |
| `fencecheck241_r2_output.txt` | 291 | `956211c3abf3756a4561f39f35329505a451e3ae` |
| `verify241_r1_rerun_r2_output.txt` | 4722 | `d71a177ed1b58f58aea97be72b3ac44d4c9ffd12` |
| `payload_kit_selftest_r2_output.txt` | 80 | `8c49bb3d89acdafe15a6d139cbf9d7133a9e29b7` |

Integration prediction (recomputed from scratch; the r1 prediction is
superseded): POST `chapters/appH-microscopic-proofs.tex` = 1,376,052 B, sha1
`817b678badc8904ef0369c732b73d6e44f8590b2`, 7,033 CRLF pairs; payload at POST
lines 2,475-2,490; anchor moved from appH line 2,475 to 2,491.

Certification summary: payload guards CLEAN, 25/25 positive controls fired
(21 kit + 4 project regression guards), `payload_kit` selftest PASS (23
controls), margin scan 0 Overfull / 0 Underfull at the 2 pt threshold,
out-of-repo compile certificate PASS (rc [0,0,0,0], 0 undefined references and
citations, 0 overfull above 2 pt, 583 pages against a 581-page no-replacement
baseline, 10/10 probes), fence check PASS (the proposal's `latex` fence plus
its embedded trailing blank line is the canonical payload byte for byte).

Two `%TEMP%` directories were created and are left for author cleanup:
`C:\Users\redgi\AppData\Local\Temp\margin241r2__7ulgawa\` and
`C:\Users\redgi\AppData\Local\Temp\margin241r1\` (r1). The compile-certificate
scratch trees were removed by the kit itself.

_No repository file outside this proposal folder was written. No git write
command, no `build_check.py`, no `make_digest.py`._

_Final addendum written 2026-12-19 (r2)._

## Addendum 3 (r2, closing)

One further check was added after Addendum 2 and is now part of the package:
`snippetcheck241_r2.py`, which extracts the gatekeeper's two corrected snippets
and their two "from" texts from `review-r1.md` (L102, L111, L98, L107) and
asserts that the ASCII-converted snippets occur verbatim in the canonical
payload, that the unconverted U+2014 forms do not, and that both "from" texts
are substrings of the frozen r1 payload. Result: PASS
(`snippetcheck241_r2_output.txt`). It is the mechanical form of gatekeeper
instruction 1 in `proposal-r2.md`.

Superseding pins:

| artifact | bytes | sha1 |
|---|---|---|
| `proposal-r2.md` | 38131 | `91054471f06c1fc8be162b6503d20f92d607986a` |
| `snippetcheck241_r2.py` | 1775 | `4a66290b8033bd72e3755a13fbcaedda683f4e73` |
| `snippetcheck241_r2_output.txt` | 585 | `b5c360844985c697a47441046355c6788216dc71` |

All other r2 pins are as in Addendum 2. This is the last append; `proposal-r2.md`
is final at the sha1 above.

_Closing addendum written 2026-12-19 (r2)._
