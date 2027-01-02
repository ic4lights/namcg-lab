VERDICT: ACCEPT | MILESTONE: none | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: improving | OPEN: 0/1

## Verdict

Both required repairs ship byte-identical to the snippets my round-1 review prescribed, the new rule-free derivation survives independent re-derivation under my own operator algebra and my own 5x5 matching solve, and all six record items are closed with the pre-edit bytes preserved; but the 351 review's M4 record is still uncorrected and its snippet is still a live integration hazard, which is the one item I count open and which is an orchestrator action rather than a defect of this package.

## Source reading

**Digest plus targeted reads. Not a full scan. The protocol 3(a) full-scan debt REMAINS UNDISCHARGED.**

I chose option (ii) again. The manifest is 2326232 bytes over 30 manuscript files, with the problem-ledger appendix alone at 1885536 bytes over 12013 CRLF lines, and a literal scan is not completable inside this review. I did not perform one and I do not claim one.

Read in full this round: the round-2 proposal (all 492 lines, since it is a rewrite of round 1 rather than an edit of it, so the diff between them is uninformative); both round-2 payload sources byte-for-byte; my round-1 review in full, from which I re-extracted my own prescriptions programmatically rather than from memory; the round-2 groups R, S, T, U and V of the round-2 verification script at the implementation level; the docchain, generator, patch and table-count scripts and their saved outputs; both certificate outputs; the round-2 splice report; and the M4 region and snippet of the 351 review. Targeted reads of every passage cited below, each resolved to its exact line by script rather than by eye.

I re-hashed the load-bearing pin myself rather than trusting the digest checker on a permanently dirty tree: the problem-ledger appendix is 1885536 bytes, sha1 `5e68dd9d80bbf9fbd7120147bc2b0f86c6f0af56`, 12013 CRLF, 0 bare LF, no BOM. That matches the pin the generator refuses to splice without. No file was unreadable.

**The two corrections the researcher makes to my round-1 review, which I was told to adjudicate rather than accept. Both are right, and I withdraw my stated reasons.**

*MINOR-3.* My round-1 review attributed the 6-byte gap to CRLF pairs. That is wrong, and the researcher's arithmetic is why: a CRLF pair is 2 bytes on disk and 2 characters after decoding, so 22190 of them open a 0-byte gap, not a 22190 gap and not a 6 gap.

I measured it independently: on-disk total 2326232, decoded characters 2326226, gap 6, and exactly 3 non-ASCII characters in the corpus, each 3 bytes in UTF-8 and 1 character decoded, so 3 times 2 equals 6. The first is at

`chapters/appH-microscopic-proofs.tex` L11199 - "belongs to the state model"

and the other two, U+201C and U+201D, are on one line of

`chapters/ch05-lorentz-decomposition.tex` L360 - "is only a metric-sector target"

My round-1 explanation silently assumed universal-newline translation, which the survey does not perform: it reads bytes and decodes, so CRLF survives as two characters. **My stated cause was wrong; my numbers were right.**

*MINOR-4.* The researcher is also right that my 130 and the round-1 215 measure different predicates and that both are correct. Python's word-boundary operator treats the underscore as a word character, so it does not fire inside a nabla-underscore; I confirmed that directly, the boundary pattern against a nabla-underscore string returns no match while against a nabla-space string it does. Measured this round over all 30 files: substring 215, of which 145 are in the appendix; word-boundary 130; nabla-underscore 85; and the letter-lookahead pattern the script actually uses also 215. The identity 215 minus 130 equals 85 holds, and round 1's 102 matches none of the three predicates. **My 130 was the word-boundary count and was correctly reported; round 1's 102 is wrong under every predicate.**

Neither correction changes a substantive claim in either round, and neither affects the payload.

## Claim under review

Proposal 352 round 2 is a revision round on a correction package. It carries no target of its own toward the matrix-derived label.

**Original target.** Problem A, the infrared dictionary.

`chapters/appH-microscopic-proofs.tex` L16 - "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label."

`chapters/appH-microscopic-proofs.tex` L17 - "Completion: PROGRAMME CONDITIONAL. The target is the Problem~A item"

`Status: OPEN. Priority: CRITICAL PATH.` This package changes no status, no priority, no completion classification and no scope, and I verified that mechanically rather than taking it on report: the counts of `Status: OPEN`, `CRITICAL PATH`, `PROGRAMME CONDITIONAL` and `Completion:` are identical in PRE and POST (11, 22, 118, 11); POST adds 0 labels, 0 refs and 0 eqrefs (17, 694 and 378 in both); and no string suggesting a fundamental metric or a non-emergent spacetime appears.

The items I was asked to re-derive: (1) the two repairs ship byte-identical to my prescriptions; (2) MAJOR-1 is fixed by a rule-free derivation, group R; (3) MAJOR-2 is fixed by scoping, with T4 failing on the old wording and T5 passing on the new; (4) MINOR-1 to MINOR-6 are addressed. Plus (5) the two corrections to my review and (6) the positive controls.

## Checks performed

### The reproduction pack, reproduced, every run under a hard cap

| command, all via the capped runner | cap | result |
|---|---|---|
| pair-checker selftest | 180 s | `SELFTEST: 0 failure(s)`, 11 controls |
| shared-kit selftest | 380 s | `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)` |
| the round-2 generator | 380 s | 49 OK, 0 FAIL, 38 `CTRL-FIRED`, `FAILURES: 0`, `VERDICT   : ALL OK` |
| the round-2 verification script | 560 s | **51 checks, 0 failures**, 31.3 s |
| the round-1 verification script | 400 s | **100 checks, 0 failures**, 12.8 s |
| the round-1 Weyl script | 400 s | **77 checks, 0 failures** |
| the round-1 bridge script | 400 s | **13 checks, 0 failures** |
| the docchain script | 280 s | 7 OK, 1 `CTRL-FIRED`, `VERDICT: ALL OK` |
| the pair-patch script, re-run | 280 s | `0 applied, 11 already in place`, idempotent |
| the table-count script | 280 s | 5 OK, `ALL OK (5 cell(s) cross-checked)` |
| the splice certificate | 570 s | `CERT_352_R2_SPLICE: PASS`, 20.8 s |
| the baseline certificate | 570 s | `CERT_352_R2_BASELINE: PASS`, 20.8 s |
| the pair-checker on both proposals | 280 s | `TOTAL: OK 67`, `RESULT: CLEAN` |

51 plus 100 plus 77 plus 13 is 241, matching the claimed total with 0 failures. I ran the pair-checker selftest first, as instructed, since the coordinator changed that tool mid-run; the change is real and its selftest covers it, including the control that a zero-parse result reports rc=3 rather than CLEAN, and the two separator controls for the en dash and em dash.

The shared tooling is modified in the worktree, but that is tooling, not manuscript. I confirmed with `git status --porcelain` that the only entries are the run ledger, the pair-checker and two untracked proposal folders: no manuscript path, no bibliography path and no tracked PDF. HEAD is `6bc590c`. The recorded generator output matches my run on the pin block and on `FAILURES: 0`.

### Claim 1, byte-identity of the two repairs: VERIFIED literally

I did not compare against a retyped version of my prescription. I extracted the six fenced latex blocks out of my round-1 review itself and tested whether each prescribed repair is a substring of the shipped payload, and whether the matching span contains any inserted word.

All three pass. The site-1 MAJOR-1 prescription, the site-1 MAJOR-2 prescription and the site-2 MAJOR-1 prescription are each verbatim substrings with no inserted word. The shipped site-1 text reads, line by line:

`proposals/352-composition-convention-clause/payload_src_r2.tex` L2 - "which is \(y\)-independent but \(k\)-dependent, so the composition does not"
`proposals/352-composition-convention-clause/payload_src_r2.tex` L3 - "have the pointwise symbol: in the rule for the symbol defined above, the"
`proposals/352-composition-convention-clause/payload_src_r2.tex` L4 - "\(k\)-derivatives fall on \(1/L\) and the \(y\)-derivatives on"
`proposals/352-composition-convention-clause/payload_src_r2.tex` L5 - "\(\sigma_{P_1}\). Its standard symbol is"

and its closing clauses are

`proposals/352-composition-convention-clause/payload_src_r2.tex` L11 - "does not make the composition pointwise. The symbol is still a polynomial of"
`proposals/352-composition-convention-clause/payload_src_r2.tex` L12 - "degree one in \(y\), hence unbounded in \(y\) wherever \(\nabla_y\sigma_{P_1}\ne0\)."

while site 2 reads

`proposals/352-composition-convention-clause/payload_src_r2_site2.tex` L2 - "make the composition pointwise: the \(k\)-derivatives fall on \(1/L\) and the"
`proposals/352-composition-convention-clause/payload_src_r2_site2.tex` L3 - "\(y\)-derivatives on \(\sigma_{P_1}\), so the correction is nonzero but"

The one deviation the researcher disclosed and reverted is reverted: the string `composition rule` occurs in neither payload. The prescribed wording is present at

`proposals/352-composition-convention-clause/payload_src_r2.tex` L3 - "in the rule for the symbol defined above"

All three banned round-1 strings, `under the standard rule`, `and not on`, and `at fixed \(k\ne0\)`, are absent from both payloads. The displayed formula is character-identical to round 1, and the round-1 content that must survive does survive: `Its standard symbol is`, both display delimiters, the truncation clause and the y-independence clause at site 1, and the Fourier-multiplier grounding at site 2.

One note on scope. A string the generator forbids does occur elsewhere in POST, at

`chapters/appH-microscopic-proofs.tex` L6784 - "the cut-offs, and not on \(a\), \(\tau\), \(s\le s_0\) or \(\delta/\sqrt s\)."

which is pre-existing, unrelated, and outside both inserted blocks. The guard is a payload guard and the payloads are clean.

### Splice arithmetic, exact, recomputed independently

I recovered the replaced regions by byte alignment rather than by trusting the reported line numbers. PRE and POST share a 593030-byte prefix and a 1282733-byte suffix. The two replaced blocks are 256 bytes starting at PRE byte 593000, the head of

`chapters/appH-microscopic-proofs.tex` L4466 - "exactly of degree one in \(y\), and the composition \(P_0^{-1}P_1\) has the"

and 279 bytes starting at PRE byte 602551, the head of

`chapters/appH-microscopic-proofs.tex` L4642 - "symbol of \(P_0^{-1}\) is \(1/L(k)\), which is \(y\)-independent, so every term"

Each occurs exactly once in PRE. Both are partial-line: the first ends mid-L4469 and the second ends mid-L4645, and I confirmed both joins in POST.

Replacing the first block by the first payload and the second by the second payload reproduces the round-2 spliced file byte-for-byte. Payload total 1100 minus replaced total 535 is plus 565, matching

`proposals/352-composition-convention-clause/splice_report_r2.txt` L5 - "delta = +565 B"

and POST is 1886101 bytes with sha1

`proposals/352-composition-convention-clause/splice_report_r2.txt` L4 - "POST  sha1 2facdcda4aeea6198a92bbae25f39228d3232d27  1886101 B"

POST has 12023 CRLF lines: 12013 plus 8, site 1 replacing 4 lines with 12, plus 2, site 2 replacing 4 with 6. Site 1 stays at PRE L4466 to POST L4466 and site 2 moves PRE L4642 to POST L4650, a shift of plus 8 rather than the plus 7 of round 1.

### Claim 2, group R, the rule-free derivation: INDEPENDENTLY RE-DERIVED

This is the load-bearing new mathematics, so I rebuilt it from scratch in `scratch/gk352/gkU_groupR.py` with my own theta matrix, my own operator composition, my own operator-pair builder, my own plane-wave conjugation symbol and my own 5x5 solve. Nothing is imported from the proposal folder. The script now ends in a fourth block, U4, added this round to test the T5 proxy directly; the version that ran the first three blocks is preserved unedited beside it at 8894 bytes, sha1 `ecf7711935f4f99ee07ac8307f854b573fa89485`, and the patched file is 11081 bytes, sha1 `1a3250801d98b18502ee55cc1829eb9f6fdde227`.

My builder reproduces the corpus records first, so a wrong operator cannot hide behind a wrong operand:

`chapters/appH-microscopic-proofs.tex` L4214 - "\(L(k)=\sum_lp_l^2=k^{T}K_wk\), \(K_w=\theta_0^{T}w\theta_0\), reproducing the"

The first operator is a 4-term operator, so the silently-zero-operator class is absent. The y-degree of the symbol is 1, matching

`chapters/appH-microscopic-proofs.tex` L4466 - "exactly of degree one in"

and the k-degree is 2 with vanishing second y-derivatives, matching

`chapters/appH-microscopic-proofs.tex` L4558 - "sharp: \(\sigma_{P_1}\) has degree two in \(k\), degree exactly one in \(y\)"
`chapters/appH-microscopic-proofs.tex` L4559 - "and vanishing second \(y\)-derivatives, so \(P_1\) lies in the Shubin class"

The y-gradient is `(-4k_1^2, 0, 0, 0)`, matching my round-1 measurement.

Then the solve. The operator is linear; it is not multiplication by `L` alone, since applying it to `y_0` and subtracting `L y_0` leaves `-2i k_0`. The 5x5 matching matrix over the basis `{1, y_0, y_1, y_2, y_3}` has determinant `L(k)^5`, which sympy prints as `(2*k0**2 + k1**2 + 4*k2**2 + 3*k3**2)**5/32`, the same object, since `L` is half that quadratic form. The unique solution equals `sigma_{P_1}/L - i(grad_k 1/L).(grad_y sigma_{P_1})` with residual 0, and the y-linear coefficients are `g_j/L` with no correction, so the whole correction sits in the constant coefficient.

I re-derived all of this at 10 configurations: 5 weight sets, the three the corpus uses plus my own `[7/5, -3/2, 9/4, 1/3]` and `[3, -1/2, 5/3, 2]`, crossed with kappa in {0, 3}, each with determinant `L^5`, each matching the formula, each with a nonzero y-independent correction.

The two non-vacuity controls reproduce under my own code. The pointwise product does not solve the rule-free equation; its residual is `-i(grad_k L / L).(grad_y sigma_{P_1})`, which sympy returns in closed form as `16ik_0k_1^2/(2k_0^2 + k_1^2 + 4k_2^2 + 3k_3^2)` at the corpus default weight set; the same correction evaluated at my own off-default k points gives `211680i/292681` at `(-5/3, 7/2, 1/4, -2)` and `5856903360000i/3103717257169` at `(-7/4, 11/3, -1/5, 2/7)`. That residual is `-L` times the correction, so it is not the correction restated. This is the control doing real work: it distinguishes "the equation is satisfied" from "the formula was substituted into the equation".

**Does it really name no convention?** Half yes, and the distinction matters, so I state it precisely. The operator is computed by plain differentiation of a fixed constant-coefficient operator on a fixed function. No composition rule, no ordering and no quantization name enters its evaluation, and the script's operator builder does exactly that through a direct application. So "no composition rule invoked and no quantization named" is accurate.

But the derivation is not convention-*free*, and the proposal does not claim that it is. The right-hand side is the symbol as defined at

`chapters/appH-microscopic-proofs.tex` L4465 - "\(\sigma_{P_1}(y,k)=e^{-\mathrm ik\cdot y}P_1e^{\mathrm ik\cdot y}\) is"

that is, conjugation-on-1, and the identification of the unknown symbol by its plane-wave conjugation is the same definition read the other way. The derivation therefore presupposes the conjugation reading of the symbol, which is exactly what the paragraph's own preceding definition fixes, and exactly what my round-1 check verified: conjugation-on-1 equals the Kohn-Nirenberg polynomial rule on this operator pair at all four kappa, and differs from Weyl ordering by `c'/2` for a coefficient-derivative pair in the same variable. The proposal says this plainly at

`proposals/352-composition-convention-clause/proposal-r2.md` L98 - "The rule is identified by the paragraph's own preceding definition, not by a name."

and I confirm it. Defect (iii) of my round-1 finding was that the payload asserted a convention with a definite article while the corpus fixes none; the repair removes the article and points at the paragraph's own definition, which is the correct move and which the rule-free derivation now justifies rather than merely asserts.

A corpus fact that supports the repair and that I measured fresh: the strings `Kohn`, `Nirenberg`, `Kohn-Nirenberg`, `composition rule` and `the standard rule` have **0** occurrences anywhere in the appendix, while `Weyl` has 141 and `Moyal` has 109, and `standard symbol` has exactly 1, at

`chapters/appH-microscopic-proofs.tex` L4464 - "quadratic witness its standard symbol"

The corpus therefore names no composition convention at all, which is precisely the gap the round-1 payload's definite article papered over.

One consequence worth recording for the author, which the proposal does not draw: on this witness the Kohn-Nirenberg and Weyl symbols of `P_1` coincide, because the bridge truncates to zero. The y-degree is 1 so the order-2 term dies, and the order-1 term vanishes since the y-gradient carries no `k_0` dependence. So group R's answer is the same under either symbol reading *for this operator pair*, while the *composition* symbol differs by a factor of 2 between the two composition rules, which I re-measured at three k sets in round 1. The rule-free derivation pins the symbol definition, not the composition rule, and the payload's phrasing is right to leave it that way.

### Claim 3, MAJOR-2's scoping: T4 can fail, and T5's predicate is sound

T4 is the control that the round-1 clause is false, and I tested whether it can fail rather than accepting a PASS. Its predicate is that the y-degree is 0 and `L` is nonzero at `k = (2/5, 0, -3/4, 1)`. At that point `L = 557/200` and the y-degree is 0, so the predicate holds; at an off-hyperplane point with `k_1 = -1/3` the same predicate gives y-degree 1 and evaluates to False. **The control can fail, so it is not vacuous.** I also reproduced `L = 557/200` and the vanishing y-gradient there with my own builder.

T5's counts check out: 4 weights crossed with 4 kappa gives the 16 on-hyperplane configurations, and 16 crossed with 3 k points, none of which has `k_1 = 0`, gives 48 off it. The assertion pins both numbers, so a silently shrinking loop cannot pass.

One precision point, recorded as an observation rather than a finding. T5's off-hyperplane branch evaluates the y-degree on the symbol of `P_1` rather than on the composition symbol. The inference is valid, because the correction is y-independent, verified at 10 configurations, and `1/L` is a nonzero y-independent factor, so the two degrees agree; and I confirmed the proxy equality myself rather than inferring it: 40 new checks at all 5 weight sets crossed with kappa in {0, 3}, comparing the y-degree of the symbol of `P_1` with the y-degree of the composition symbol. They agree symbolically, both equal to 1, the correction itself has y-degree 0 in every configuration, and at my own off-hyperplane points the gradient is nonzero and the correction is nonzero, while at the on-hyperplane point both degrees collapse to 0. But T5 alone does not test the composition symbol; the chain closes only with the y-independence check. A sentence in the script saying so would make that explicit.

The researcher also disclosed and fixed a real bug here, at

`proposals/352-composition-convention-clause/verify_352_r2.py` L338 - "test must range over the other three components only"
`proposals/352-composition-convention-clause/verify_352_r2.py` L339 - "# draft tested all four and reported FAIL on a point that was in fact correct."

The first draft required all four k components nonzero at a point where `k_1` is zero by construction, and reported FAIL on a point that was in fact correct. The fix is right and the disclosure is the right kind.

### Claim 4, MINOR-1 to MINOR-6: all six closed

*MINOR-1.* The stale docstring is fixed. The pre-edit bytes are preserved as the round-1 pre-edit script, 19942 bytes, sha1 `85bbe9c3149e459d058bbf1f42f55c4f7000bd6b`, and the patched file is 20834 bytes, sha1 `d62423d713f850e1050caee8f370db086c8edf03`. The old line was

`proposals/352-composition-convention-clause/verify_352_r1_r1orig.py` L37 - "NOT ESTABLISHED HERE, and not claimed: the Kohn-Nirenberg to Weyl symbol bridge"

and it is replaced by an explicit resolution note that keeps the genuinely unresolved items unresolved. Both round-1 scripts still pass after the edit, 100/0 and 77/0, so the docstring change broke nothing.

*MINOR-2.* The associativity claim is struck, and the strike is better than a strike: the truncation-validity scope is now an explicit condition rather than an implicit assumption. The script's own comment records that the first draft reported 2 counterexamples at `nmax = 3` and that the test was invalid as stated, because for non-terminating operands the truncated answer is not the rule's answer. The monomial and low-degree-random classes are exact and carry the assertion; the degree-4 and corpus-pair classes are reported with no claim either way, and the disclosure is printed by the script itself. That is the discipline my round-1 finding asked for.

*MINOR-3 and MINOR-4.* Closed, and both corrections to my review are right, as set out in Source reading above.

*MINOR-5.* The baseline artifact is shipped and I ran baseline mode myself rather than reading its output: PASS, one overfull box, none above 2.0 pt, maximum 0.245 pt, 734 pages at 5073834 bytes, the probe `every Moyal correction vanishes` present once in the baseline, and that probe asserted absent from the spliced bytes. That is a two-sided probe leg, so the baseline cannot pass by the same route as the splice. The disclosed limitation is real: the shared kit injects its git-diff control only when the replacement list is non-empty, so baseline mode carries no git-diff leg. Splice mode does, and its control fired.

*MINOR-6.* Both docstrings now carry the pairing note, and the note is more than a note: it separates what the pairing-free check asserts, what the theta-specific check asserts and what the comparison check does, the last using no theta at all, and says plainly that the y-space Moyal map and the phase-space composition symbol are different bilinear maps. My own round-1 error in this area, copying the theta contraction into an antisymmetrized product, is exactly what that note prevents.

### The certificate: real, and I accept it in place of the build check for this package, on the stated condition

I re-read both saved outputs and re-verified the numbers. Splice: PASS, sequence pdflatex, bibtex, pdflatex, pdflatex with all four rc=0, 0 undefined citations, 0 undefined references, 0 multiply defined, one overfull box, none above 2.0 pt, maximum 0.245 pt, 734 pages at 5075022 bytes, all six probes at least 1, diff-check rc=0, the injected trailing-space control at rc=2 and FIRED, scratch trees removed. Baseline: identical overfull numbers at 5073834 bytes. **The splice adds no overfull box at all and the single box is pre-existing**, which is the claim at

`proposals/352-composition-convention-clause/proposal-r2.md` L296 - "so the payload adds no overfull box at all"

**Do I accept an out-of-repo certificate in place of the build check? Yes, for this package, with the condition the package itself states.** The certificate is the stronger instrument for text that is not yet in the tree: it compiles the spliced file out of repo, so it cannot be satisfied by a tree that was never modified; its probe leg checks that the payload text actually reached the PDF, and in baseline mode it checks a phrase is absent, which is a two-sided leg; and its git-diff leg has a fired control. The build check cannot be run against text that is not in the manuscript tree, and running it would require writing there, which I am not permitted to do. The two thresholds differ, and the difference is real:

`scripts/build_check.py` L83 - "OVERFULL_FAIL_PT = 2.0"
`scripts/build_check.py` L102 - "w2 = [o for o in overfull if o[0] >= 2.0]"

The first fails at or above 2.0 pt while the kit's counter counts strictly above its threshold, so a box of exactly 2.0 pt would pass the certificate and fail the build. Immaterial at a maximum of 0.245 pt, but the two predicates are not the same and the proposal says so. The condition, carried at

`proposals/352-composition-convention-clause/proposal-r2.md` L474 - "2. The integrator must run `scripts/build_check.py` against the real tree after integration. The out-of-repo certificate does not check the real tree, the real CRLF endings, or the tracked-PDF restore path. Note also the `>= 2.0` vs `> 2.0` predicate difference recorded above."

is that the integrator still runs the build check against the real tree, because only that checks the real tree, the real CRLF endings and the tracked-PDF restore path.

### Positive controls: is each one a vacuous guard?

The class the coordinator asked about: a script whose operator is silently zero passes every check it ran. I checked each control rather than counting control-fired lines.

| control | vacuous? | how I know |
|---|---|---|
| pair-checker selftest, 11 controls | no | includes the zero-pairs control asserting rc=3 and no CLEAN, so a CLEAN cannot come from parsing nothing |
| shared-kit selftest, 23 controls | no | reported 23 fired; I ran it |
| generator FORBID, 3 patterns x 2 sites | no | run against the **real round-1 payload files** read from disk, not synthetic strings, and each is asserted to fire; plus insert-teeth that catch each pattern when reinserted |
| generator REQUIRE, per site | no | each fires on the round-1 payload and each has a delete-teeth that catches removal of one required phrase |
| the generator's 38 control-fired lines | no | censused: 19 distinct kit defect classes, each injected twice, once per site. 19 kinds x 2 is not a repeated no-op |
| vocabulary controls | no | a deliberately misspelled symbol macro and a deliberately misspelled nabla are both reported unknown, so the escape-eating failure mode is caught |
| R2c / R2d | no | R2c shows the pointwise product does not solve; R2d shows the residual is `-L` times the correction, so R2c tests the equation rather than restating the formula. I re-derived both under my own code |
| S1 / S1c | no | S1 refutes the literal reading of the rejected clause; S1c shows the rule-free solution does solve |
| S2c / S2d | no | the perturbation shift is not the pointwise shift, and carries no y-dependence beyond the expected term |
| S3b | no | on the affine subclass the correction vanishes identically, so the gradient dependence is real and not an artifact of the witness |
| T1c | no | the gradient is not identically zero off the hyperplane, so the scoping condition has content |
| **T4** | **no** | **I tested it at an off-hyperplane point and its predicate evaluates False, so it can fail** |
| T5c | no | the degree predicate reports a violation on the affine subclass |
| T6c | no | at `k = 0`, L vanishes, so the origin is excluded rather than papered over |
| **U1c** | **no** | the same left-minus-right comparison, applied to a deliberately non-associative bilinear operation, catches 4 of 4 probes. This is the control that stops the comparison being silently zero, the vacuous-guard class in its purest form. I read the comparison: it expands, then cancels and compares to zero |
| certificate git-diff control | no | trailing space injected, rc=2, FIRED. Absent in baseline mode, disclosed |
| certificate two-sided probe leg | no | baseline probe present in the baseline and asserted absent from the spliced bytes |
| docchain teeth control | no | two-sided: clean on disk (0) and fires on the reversed first draft (10) |
| patch-script replay guard | no | the predicate fires on a synthetic two-citation line |

One caveat, not a defect: the table-count script cross-checks five count cells against saved outputs and I confirmed all five match, but two of its own rows have no saved output mapped, so its own row is partly self-referential. Its cell reading 5 OK and 3 skipped does match the saved output, which prints 5 OK and 3 APPLIED-SKIPPED.

### A mis-posed guard I found in my own work this round

My own check asserted "correction nonzero" at `k = (2/5, 0, -3/4, 1)` and failed. The check was mis-posed: that point lies **on** the hyperplane `{k_1 = 0}`, where the y-gradient vanishes and the correction must vanish. The failure re-confirms T2, T4 and T6 rather than exposing a defect in the package, and I report it because it is the same class as the mis-parenthesized condition I found in my own round-1 script. A gatekeeper who does not report their own mis-posed guards is not auditing honestly.

### Citation checking

The pair-checker on both proposals gives `TOTAL: OK 67`, `RESULT: CLEAN`, with no unparsed citation-shaped line. The document-edit chain is exactly reversible: the docchain script reverses all four later patches to a 47094-byte first draft carrying exactly the 10 unparsed lines `[60, 74, 78, 94, 102, 125, 176, 210, 252, 404]`, then re-applies them forward and reproduces the file on disk byte-for-byte at 58830 bytes, sha1 `cc20993efd63ff2354a792de3960006d6fbb0364`. It exec's each patch's replacement list out of the patch script rather than copying it, so the check cannot drift from the edits it verifies, and it pins no digest of the proposal. That is a genuinely strong reproducibility artifact and it addresses the concern I raised in round 1 about counts the saved output does not contain.

No new or changed BibTeX entries are in this package, so the citation checker has nothing to check and I ran none. No external literature is cited or needed; every pseudodifferential fact I required I re-derived from the corpus's own definitions.

### Capped runs

All my runs terminated with rc=0 under an explicit cap. The one non-terminating run in this chain is the researcher's, disclosed with its exact command and cap, and it was replaced by an in-script re-test rather than retried:

`proposals/352-composition-convention-clause/proposal-r2.md` L396 - "A standalone probe of the two candidate associativity counterexamples"

That is the correct handling under the execution-cap directive. I leave no background work behind.

## Findings

### No blocking findings.

### No major findings against this package.

### MAJOR-3, carried from round 1 and still open: the 351 review's M4 record is uncorrected

**Severity:** major, on the record, and outside this package. **Location:** the 351 review at L116, L122 and L233.

**Status.** I checked the file rather than assuming. It is 31512 bytes, sha1 `d0dbfae86c48abf106fcd6a18ca786aea637c4b9`, and all three defective passages are still present. L116 still reads

`proposals/351-different-free-part-or-no-neumann/review-r1.md` L116 - "Both are the **Weyl**-rule reason"

L122 still asserts

`proposals/351-different-free-part-or-no-neumann/review-r1.md` L122 - "Weyl composition equals the pointwise quotient exactly"

and the snippet at L233 still reads

`proposals/351-different-free-part-or-no-neumann/review-r1.md` L233 - "pointwise symbol \(\sigma_{P_1}/L\) under the Weyl composition rule, where"

**Reason.** As established in round 1 and not retracted: the formula M4 quotes is the one-sided rule, not the antisymmetrized Moyal product; under the genuine Weyl product a y-independent left factor leaves the `-(partial_k a)(partial_y b)` half, which I measured to be exactly half the Kohn-Nirenberg correction at three k sets. The evidence M4 cites checks a rule whose docstring at

`proposals/351-different-free-part-or-no-neumann/verify_351_r1.py` L176 - "derivatives fall on f and the k derivatives on g, as the Moyal"

mislabels that one-sided rule as the Moyal bidifferential operator. The same docstring continues

`proposals/351-different-free-part-or-no-neumann/verify_351_r1.py` L177 - "bidifferential operator requires.  `moyal` above differentiates BOTH"

so the 351 pack knew about the y-space versus phase-space distinction and then attached the Moyal name to the one-sided phase-space rule. M4's headline stands; its identification of the reason and its verification do not. Its snippet is unsound as literally written and must not be integrated.

**Required action.** None for this package, which correctly takes no action and records the item at

`proposals/352-composition-convention-clause/proposal-r2.md` L177 - "the 351 gatekeeper's M4 snippet is unsound as literally written"

The orchestrator must issue the record correction separately, because the 351 review is a separate gatekeeper output and its snippet is a live integration hazard. This is the one open major finding. The run ledger carries the same position at

`reports/ledger.md` L11379 - "Protocol 3(a) literal full-scan debt remains pinned at ordinal 238 and UNDISCHARGED"

and at

`reports/ledger.md` L11422 - "Next free integration ordinal stays 248"

### MINOR-7, new: the folder retains a complete round-1 manuscript file that the integrator notes do not name

**Severity:** minor. **Location:** the round-1 spliced manuscript file in this proposal folder, 1885994 bytes, sha1 `ba11696d9bfba6365e59b62d2ab62809db2e2421`, alongside the two round-1 payload sources at 646 B and 347 B and the round-1 splice report.

**Finding.** The folder holds 85 entries: 84 files and one bytecode directory. Most are legitimate history: patch, recover, revert and recording versions, preserved pre-edit bytes, and saved outputs. But the round-1 spliced file is a *complete* manuscript file carrying the round-1 text, including the two clauses this package exists to remove, and it differs from the live round-2 spliced file only in those two blocks. The integrator notes at

`proposals/352-composition-convention-clause/proposal-r2.md` L492 - "Additional integrator notes specific to this package: import only `payload_src_r2.tex` and `payload_src_r2_site2.tex`; re-pin PRE by sha1 `5e68dd9d80bbf9fbd7120147bc2b0f86c6f0af56` before splicing and abort if the tree has moved; preserve CRLF and write UTF-8 without BOM; expect POST sha1 `2facdcda4aeea6198a92bbae25f39228d3232d27` at 1886101 B."

warn against importing the two round-1 payload sources but do not name the round-1 spliced file, which is the more dangerous artifact because it is a whole manuscript file rather than a fragment.

**Reason.** An integrator selecting "the spliced file" by name pattern in this folder can pick up the round-1 bytes. The mitigation already present is sufficient but implicit: the notes require re-pinning PRE by sha1 and expecting the POST sha1 and byte count quoted above, and the round-1 file matches neither.

**Required action.** Not required for integration, since the sha1 pin already excludes it. Recommended: name the round-1 spliced file in the integrator notes next to the payload warning, or move it to a subfolder. One line.

### Observations, not findings

1. **The site-1 wording is compressed, and the compression is mine.** The researcher wrote the clearer "composition rule" wording and reverted it specifically to match my prescription verbatim. I withdraw the preference for the terser form: either wording is accurate, the disambiguating clause follows immediately, and re-opening wording I fixed would be moving the goalposts. I require no change.
2. **"degree one in y" and "the correction is nonzero" are used in the corpus's structural idiom.** Pointwise, both degenerate on `{k_1 = 0}`, where the composition symbol has y-degree 0 and the correction vanishes. The same idiom appears in the preserved text at
   
   `chapters/appH-microscopic-proofs.tex` L4466 - "exactly of degree one in"
   
   and at
   
   `chapters/appH-microscopic-proofs.tex` L4558 - "degree exactly one in"
   
   Both are outside this package's scope, so the payload is consistent with its surroundings. The only k-pointwise conclusion in the package, the unboundedness clause, is correctly scoped to `wherever \(\nabla_y\sigma_{P_1}\ne0\)`, so no false inference is drawn. If the author wants uniform precision, `not identically zero` is the one-word fix at site 2; the same scoping would apply to the two preserved lines, which I am not proposing to change.
3. **T5 tests the symbol of `P_1`, not the composition symbol.** The inference is sound and I have now verified the proxy myself at 40 configurations (see Claim 3 above), so this is no longer an open question about the mathematics. It remains a documentation gap in the researcher's script: one sentence recording that the branch tests the symbol of `P_1` and that the equality of degrees follows from the y-independence check would let a future reader see the chain without re-deriving it.
4. **The recover script exits rc=2 by design**, disclosing 1 HIT and 1 MISS. Correct and disclosed, but a folder-wide automated run would report a failure. Worth a comment in the script's header.
5. **A bytecode cache directory exists in `scripts/`**, holding 8 caches including one for the pair-checker. The researcher disclosed a bytecode-cache write there and set the no-bytecode flag before the import, which I confirmed is present in the patch script. No tracked file changed. My own isolated runs may also have written caches; either way nothing tracked is affected.

## Scope of what is established

**Established, and re-derived by me independently this round.** The rule-free characterization: the operator applied to 1 gives `L(k)`; it is linear and not multiplication by `L`; the 5x5 matching matrix on y-degree at most 1 symbols has determinant `L(k)^5` and hence a unique solution; and that unique solution is `sigma_{P_1}/L - i(grad_k 1/L).(grad_y sigma_{P_1})`, at 10 (weight, kappa) configurations including two of my own weight sets. The pointwise product does not solve it, and the residual is `-L` times the correction. The y-gradient of the symbol is `(-4k_1^2, 0, 0, 0)` at the corpus witness and vanishes identically on `{k_1 = 0}`. At `k = (2/5, 0, -3/4, 1)` the round-1 clause is false and `L = 557/200`. The scoped clause holds over the 64 tested configurations. The corpus names no composition convention: 0 occurrences of Kohn, Nirenberg, `composition rule` or `the standard rule`, against 141 of Weyl and 109 of Moyal. The splice is exact, the certificate is real and two-sided, and no label, scope or emergence property changes.

**Conditional or scoped, and how.** The rule-free derivation is rule-free but not convention-free: it takes the symbol to mean the conjugation symbol the paragraph defines at L4465, and under the Weyl symbol the right-hand side would change. On this witness the two symbols coincide for `P_1`, while the composition symbol differs by a factor of 2 between the two composition rules. T5's domain is the 64 tested configurations, and the proposal says so. The corpus-absence claims are corpus facts over the searched classes, not theorems. The associativity claim is struck and carries no claim in either direction for the degree-4 and corpus-pair classes.

**Derivation status.** This is a correction package. It is DERIVED in the sense that the corrected identity is now proved by a rule-free route that does not depend on any composition rule the corpus never fixed, and PROGRAMME-CONDITIONAL in the sense that nothing here closes anything. Problem A remains

`chapters/appH-microscopic-proofs.tex` L16 - "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label."

with

`chapters/appH-microscopic-proofs.tex` L17 - "Completion: PROGRAMME CONDITIONAL. The target is the Problem~A item"

and the concentration step at

`chapters/appH-microscopic-proofs.tex` L4639 - "in \(t\). This is the concentration step, derived rather than measured."

is untouched. Nothing here makes spacetime or the metric fundamental.

**What remains open, ranked.**

1. **Most promising, and it is not mathematics: the 351 M4 record.** It is a live integration hazard, a gatekeeper snippet that attaches a Kohn-Nirenberg-defined symbol to the Weyl rule, sitting in an untracked review file, uncorrected two rounds later. One edit closes it and removes the hazard.
2. **The composition-convention gap itself.** The book defines symbols by conjugation at
   
   `chapters/appH-microscopic-proofs.tex` L4465 - "\(\sigma_{P_1}(y,k)=e^{-\mathrm ik\cdot y}P_1e^{\mathrm ik\cdot y}\) is"
   
   and names the Weyl calculus at
   
   `chapters/appH-microscopic-proofs.tex` L4164 - "\(\sigma^\mu=y^\mu+\epsilon a^\mu\) in the Weyl calculus of the constant block"
   
   and never states which rule composes symbols. The corrected text makes this consequential rather than latent, because the correction differs by a factor of 2 between the two. A one-clause convention statement would remove a real ambiguity. Per the proposal's own analysis this is a notation-scope decision belonging to the author and the fundamentality agent, and it would make such a package STRUCTURAL with a mandatory full scan. I am recording the avenue, not proposing it as research.
3. **The `{k_1 = 0}` hyperplane**, if any future step needs unboundedness at a specific k. Nothing in the current chain does.
4. **The bridge machinery**, closed and correct at `c''/4`, becomes load-bearing only for a step whose symbol has y-degree 2.
5. **Lowest priority: the folder hygiene of MINOR-7** and the five observations above.

## Recommended disposition

**Integrate as-is.** The manuscript-bound text is correct, verified, compiling out of repo with no new overfull box, and byte-identical to the repairs I prescribed. The two sequencing conditions are confirmed and are carried correctly in the package:

1. **The protocol 3(a) full-scan debt is undischarged, and I still hold that position.**
   
   `proposals/352-composition-convention-clause/proposal-r2.md` L60 - "**Protocol 3(a) full-scan debt: UNDISHARGED, and nothing in this package assumes otherwise.**"
   
   and
   
   `proposals/352-composition-convention-clause/proposal-r2.md` L473 - "Integration at ordinal 248 requires a dedicated scan chain or an explicit author waiver."
   
   My round-1 review was neither a full scan nor a waiver, and neither is round 2's. **What the orchestrator must arrange:** either a dedicated four-pass full-scan chain discharges the debt before ordinal 248 is consumed, or the author explicitly waives 3(a) for this item. Absent one of those, integrating at ordinal 248 is out of protocol and the ledger should record it as such rather than present it as clean.
2. **The integrator must run the build check against the real tree after integration.** The package carries this at
   
   `proposals/352-composition-convention-clause/proposal-r2.md` L474 - "The integrator must run"
   
   Confirmed, including the at-or-above versus strictly-above threshold difference.

Three non-blocking recommendations ride along: issue the 351 M4 record correction separately; name the round-1 spliced file in the integrator notes; and add the one-sentence note to T5 plus the header comment to the recover script.

## Corrected snippet

**None required.** The two repairs my round-1 review prescribed are shipped byte-identical and I verified that literally rather than by inspection, so there is no further manuscript text for me to supply.

For the record, the three items below are recommendations, not corrections, and none of them changes a displayed formula or adds an assumption:

- MINOR-7: add the round-1 spliced file to the integrator's do-not-import list in the integrator notes of the round-2 proposal, next to the two round-1 payload sources.
- Observation 3: one sentence near T5 in the round-2 verification script recording that its off-hyperplane branch tests the symbol of `P_1`, and that the equality of degrees with the composition symbol follows from the y-independence check.
- Observation 4: a header comment on the recover script noting that its rc=2 exit is the designed outcome of a disclosed MISS.

I am not prescribing the wording changes in Observations 1 and 2. Observation 1 is my own compression and I withdraw the preference for it; Observation 2 is corpus idiom shared with preserved text outside this package's scope, and changing it would enlarge the package without making any inference safer.
