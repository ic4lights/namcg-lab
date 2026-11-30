# Proposal 143-a-rank4-weyl-pair-uniqueness, round 2

This round answers review-r1 (ACCEPT WITH REQUIRED REVISIONS, OPEN 0/1). The mathematics, the verification script and every r1 section not listed below are unchanged from `proposal-r1.md`, which still holds for Target choice, Adversary tests, Research and reasoning, Claim classification and Decisions D1 and D3. Only the findings are applied here, and the r1 files are kept as they were.

## Result
The result is unchanged from r1, with two qualifications from the review.
- The order-ℓ³ statement for general f is now worded as a formal series (F3).
- The integrated item-142 clause on uniqueness is replaced exactly once, so that the text stays true after integration (F1).

Problem A stays OPEN. This package does not derive `ass:dictionary`.

## Target and status
- Unchanged from r1.
- Problem A, verbatim from appH L16-17: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- No label change.

## Source reading
- Digest + targeted reads.
- Live appH re-hashed before pinning: `3322fef563f10700472eb1b744383a8a743b02b5`, 946,040 B. It is unchanged, since chain 144 has not integrated.
- I read `review-r1.md` in full and re-read the 142 clause at appH L162. Each replacement string was confirmed to occur once.

## Response to review-r1

**F1 (major): applied.** Decision D2 of r1 is withdrawn, because the 142 clause would become a false unscoped statement once this package is integrated. The generator now applies two edits to the same file.
- **Edit 1 (insert).** It inserts `payload-r2.tex` immediately before `\paragraph{Missing step.}` in `sec:status-A`, as in r1. The anchor occurs once.
- **Edit 2 (replace exactly once).** The clause sits in the item-142 paragraph, at PRE line 162. The generator asserts that it occurs once in PRE and once after the insert, and that the replacement lies before the payload. It recomputes POST by slicing. The positive control `CTRL-F1-count` fired.
  - Old (144 B): `constructed from the matrices; whether the constant-\(\Theta\) pair in which the \(\hat X_k\) are quadratic Weyl symbols is unique is not shown.`
  - New (151 B): `constructed from the matrices; the constant-\(\Theta\) pairs in which the \(\hat X_k\) are quadratic Weyl symbols are classified in the next paragraph.`
  - "Next paragraph" is correct because the payload is spliced directly after the 142 paragraph; the generator's join check verifies this.

**F2: applied as given.** The text now reads "... and has imaginary spectrum; since the linear part of \(q_0\) lowers the polynomial degree, the eigenvalues of \(\{q_0,\cdot\,\}\) on that eigenspace are those of its quadratic part, so \(a=b=1\) and \(c\in\mathbb Z\)."

**F3: applied as given.** There are two changes.
- The order sentence now reads "As a formal series in \(\ell\) at fixed \(x\), the difference \(Q_{\alpha,n}-Q\) is of order \(\ell^3\)."
- The scope sentence now reads "..., an exact classification within the stated class of pairs, a formal order count in \(\ell\), and exact symbolic computations."

The exact claims remain exact: the classification, the equality on symbols of degree at most 2 in (x_0, x_1), and the cubic constants.

**F4: applied as given.** "lies in the operator algebra and implements" became "is a bounded function of \(X_2\) and \(X_3\) and implements".

**F5: applied by defining the term at its first mention.**
- First mention: "its conjugates by operators implementing affine symplectic maps \(T\) (metaplectic operators times Heisenberg translations) are others, with \(q=x\circ T\)."
- Later mention: "for such an operator \(M\)". This replaces "for a metaplectic operator \(M\)".
- Paragraph 2 keeps "by the metaplectic covariance of the Weyl quantization". That phrase is correct for affine maps, because Heisenberg translations act covariantly as well.

**F6 (optional): changed.**
- New closer: "These two paragraphs therefore do not derive the dictionary assumption and do not close Problem~A."
- Reason: the block has two text paragraphs, so the r1 wording "This paragraph" was inaccurate. The new wording also no longer repeats the adjacent 142 closer verbatim.
- The generator's closer and token were updated (`do not close Problem~A.`), and the kit's closer guard and its control both pass.

**F7: fixed.**
- The new generator `mk_payload_143_r2.py` has its own docstring, which names itself and both edits.
- The comment now names the item-142 predecessor.
- Byte literals use raw strings, so the anchor and predecessor patterns are explicit.

## Proposed changes

**File `chapters/appH-microscopic-proofs.tex`: two edits, both produced by `mk_payload_143_r2.py`.**
1. **Insert** `payload-r2.tex` (5,219 B, CRLF = 12, ASCII, sha1 `f3de00f6d9b662bf898f379f0f3ed8e47df94f5b`) before the Missing step. The source is `payload_src_r2.tex`. The authoritative bytes are in `payload-r2.tex`.
2. **Replace** the item-142 clause exactly once, as quoted under F1.

Nothing else changes. There is no new label and no citation. The only `\ref` is `ass:dictionary` (ch03:346).

## Verification scripts (reproduction pack)

Run all commands from the repo root.

**1. Verification script.** Command: `python proposals/143-a-rank4-weyl-pair-uniqueness/s143_weyl_pairs.py`. The script is unchanged (sha1 `6677eb95...`).
- Re-run in r2: `SUMMARY pass=38 fail=0 controls_fired=9`, rc 0.
- The output is byte-identical to `s143_weyl_pairs.out`; the r2 copy is `s143_weyl_pairs_r2rerun.out`.

**2. Generator.** Command: `python proposals/143-a-rank4-weyl-pair-uniqueness/mk_payload_143_r2.py`. Output is in `mk_payload_143_r2.out`, sha1 of the script `12c34421...`.
- `payload guards: CLEAN`, with 19 kit `CTRL-FIRED` lines, `CTRL-status-surface FIRED` and `CTRL-F1-count FIRED`.
- `PRE   sha1 3322fef563f10700472eb1b744383a8a743b02b5  946040 B`
- `INS   sha1 f3de00f6d9b662bf898f379f0f3ed8e47df94f5b  5219 B  CRLF=12`
- The kit's own `POST` line (`d9a0c4c7...` / 951,259 B) is the insert-only intermediate, printed again as `MID`.
- `join OK: predecessor = item-142 rank-4 stationary point paragraph; successor = Missing step`
- `F1 replace: OLD 144 B -> NEW 151 B, delta +7 B, at PRE line 162`
- **Final POST: `be1c1fb2dce3c6ead8a008924f5c0bb63d953670`, 951,266 B.** This equals 946,040 + 5,219 + 7, and is written to `appH-spliced-r2.tex`.

**3. Certificate.** Command: `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/143-a-rank4-weyl-pair-uniqueness/appH-spliced-r2.tex --probe "Weyl pairs of the rank" --probe "classified in the next paragraph" --probe "formal order count"`. Output is in `cert_143_r2.out`.
- The certified file is `be1c1fb2...`, 951,266 B.
- Build return codes `rc=[0, 0, 0, 0]`, with 0 undefined or multiply defined references.
- `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`
- 467 pages.
- Each probe was found once, and the diff-check control fired.
- `CERT PASS`

## Decisions Taken
- **D1 and D3:** unchanged from r1.
- **D2 is replaced.**
  - r1 kept the 142 clause and added text that answers it.
  - r2 replaces the clause, because the minimal accurate record has to remove the statement that the insertion makes false (review F1).
  - The replacement says only where the classification is, and adds no claim.
- **D4 (F6).** The closer changes to the two-paragraph wording, for accuracy.

## Milestone assessment
Routine.

## Status-label recommendation
- Critical-path set: A, B, C, D1, E, F, G-derived and N.
- Problem A is unchanged.
- No change.

## Author decision needed
None.

## Remaining open step
This is unchanged from r1. The review's ranked avenues are carried forward:
1. Matrix-side selection of (α, n), through the regulated trace, the action, or covariance under the inner translations.
2. Θ²/Θ³ invariants modulo the (α, n) family.
3. Criteria beyond quadratic symbols.
4. A bridge from this noncentral class to the commutative class of `ass:dictionary`.

## Special instructions for the gatekeeper
- Verify that edit 2 lies inside the item-142 paragraph, and that the payload directly follows that paragraph, so "the next paragraph" is accurate.
- Verify the final POST, `be1c1fb2...` / 951,266 B, by independently applying both edits to PRE.
- The only textual changes to the payload relative to r1 are F2-F6. An opcode diff of `payload_src_r1.tex` against `payload_src_r2.tex` should show exactly 7 replacements.
- Do not let these claims be asserted:
  - that the selection criterion is derived;
  - that the result bears on the commutative class;
  - that the Θ³ data are selected.
