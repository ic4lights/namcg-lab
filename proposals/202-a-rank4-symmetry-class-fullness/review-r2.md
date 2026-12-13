VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
The r2 payload fixes F-1 and F-2 with wording that matches what appH L1354-1359 actually proves. The researcher's D2 rewording places the open step correctly without overstating the manuscript. The full pack reproduces under my own runs, the 537 to 539 page change is ordinary reflow at the end of the appendix, and no required correction remains.

## Source reading
Digest + targeted reads. No full scan is claimed.

- **Digest:** head 4e1886d, compact. I did not treat `DIGEST CURRENT` as proof the tree is fresh; I checked the files by hash instead.
- **PRE pin:** I re-verified it myself: `chapters/appH-microscopic-proofs.tex` sha1 `1ef012cd604c93d2ace131e1ed60128f3cc11e93`, 1,210,202 B. `git status` shows no changes under `chapters/`.
- **Protocol 3(a):** a full scan is not due at ordinal 126 (last done at 123, next due at 128).
- **Protocol 3(c):** judged from the payload bytes, it does not fire. The paragraph is a results paragraph and changes no definition, assumption, scope statement or status passage.
- **Read in full:** `proposal-r2.md`; `review-r1.md`; `payload_src_r2.tex`, compared against the r1 corrected snippet; `splice-r2.txt` (key lines); `pagediag202_r2.py` lines 1-40 and its output.
- **Manuscript ranges:** appH L16-17 (Problem A status); L146 (definition of A_{4,12}); L1340-1379 (the symmetry class and its proof at L1354-1361, and the Y(1⊗V)Y* maps at L1374); L1780-1787 (the paragraph just before the insertion point). ch17: grep for Problem A (L377, L704). I re-read none of the other r1 ranges; I rely on review-r1 for them.
- No files were unreadable.

## Claim under review
**The payload claims:**
- (a) [A_{4,12}, A_{4,12}] = span(E_2, E_3) is a proper ideal, so A_{4,12} is not simple, and the Morinelli–Neeb–Ólafsson (MNO) orthogonal-Euler-pair classification, which assumes a simple Lie algebra, does not apply.
- (b) The centre is trivial and Der = ad, so the identity component of Aut is inner.
- (c) Fullness of the recorded class X_k -> R_k^l U X_l U^* + c_k is stated as an outlined programme, not a theorem. Within the class of transformations that preserve the kinetic action, preserve the brackets up to sign and fix the background, the continuous part would be the flow Ad h_P^{it} for the time index on E_2 or E_3, plus the E_1 rotations and the 2,3 label rotation when all w_k are equal. "The analysis above" gives this for transformations of the recorded form. The open step is to show that every such transformation has the recorded form.
- (d) The uniqueness conclusion stays class-relative, and maps outside the class are not excluded.

**Original target:** frontier edge `A.map.rank4-symmetry-class-fullness`. Show that the class at appH L1354-1359 is the full symmetry group of the action, or name an explicit larger class.

Problem A, quoted verbatim from appH L16-17: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." ch17 L377 and L704 are consistent with this.

## Checks performed
**Verified directly in this round:**

**Pack re-run (all capped):**
- `payload_kit.py selftest`: SELFTEST PASS, 23 positive controls fired.
- `test_pins_r2.py`: ALL PINS VERIFIED; the mutation controls fire.
- `verify202_r2.py`: ALL 40 CHECKS PASSED. Its teeth re-run the same check functions on wrong data, which resolves F-6.
- `make202_r2.py`: all guards pass and 32 control lines fire. These cover backslash survival, the F-1 overclaim guard (fires on an injected "is full:"), status tokens, labels, 22 kit controls, anchor uniqueness, wrong anchor, blank-line join and idempotence. Its outputs are byte-identical before and after my re-run: `appH-spliced-r2.tex` `6a4d48af…` and `splice-r2.txt` `2b9d6840…`.
- `cert202_r2.py`: CERT PASS; 539 pages; Overfull hbox total 0, max 0.000pt; 0 undefined or multiply-defined references or citations; all 6 positive probes = 1; closer count 22 in the PDF and 22 in the source; negative probes 0, with the negative-probe control fired. The F-3 control prints False for the r1 test and True for the r2 test, so F-3 is fixed.

**My own splice check:** script `scratch/gk202-r2/indep.py`, written to avoid backslash literals in its own source.
- Source `f4449fbc…`: 2,129 B, LF only, ASCII.
- CRLF conversion: 19 backslashes in the source and 19 after conversion. CR count = LF count = CRLF count, so there are no stray CR or LF bytes.
- INS = CRLF(source) + one blank CRLF: sha1 `ebf7841b47f976e4cf5b74f72c3165d864202427`, 2,162 B, 32 CRLF. This matches the pack.
- The two-line anchor occurs exactly once in PRE and is preceded by a blank line.
- PRE[:i] + INS + PRE[i:] equals POST byte for byte. Removing the INS slice from POST gives PRE back. POST is 1,212,364 B, which is PRE + 2,162. Payload occupies POST L1788-1819 and the anchor moves to L1820.
- No BOM. The payload contains none of: "is full:", "bounded fullness theorem", "absolute within", `\cite`, `\label`, `\ref`, Status/CRITICAL/PROGRAMME/OPEN, or process language. Every line has balanced `$`.
- File-level counts are unchanged: `Status:` 11, `CRITICAL PATH` 12, `PROGRAMME CONDITIONAL` 61, `\label{` 16, `\cite` 242. The closer count goes from 21 to 22, and the payload carries exactly one closer.

**Page delta (target 3):**
- I re-ran `pagediag202_r2.py`. It compiles PRE and POST from scratch; fresh `diag202pre_*` and `diag202post_*` temp directories confirm real compiles. My output is identical to the researcher's.
- PRE compiles to 537 pages, so the baseline is independently reproduced in this round.
- The insertion and the anchor are on p.272 in both builds.
- In PRE the appendix ends on p.522 at 1,818 characters. In POST p.522 is full (2,959 characters), 313 characters spill onto p.523, and p.524 is a 35-character header-only page from the openright layout. The Conclusion moves from p.523 to p.525, and every later page shifts by exactly +2.
- This is ordinary reflow at the end of the appendix, not a layout error.

**Re-derivation of the changed claim (F-2 scoping, label-form computation):**
- Ad(0,a) is the identity on E_0, E_1 and acts on span(E_2, E_3) as multiplication by a complex number a = |a|e^{iθ}.
- When diag(w) restricted to (E_2, E_3) is indefinite (time index on E_2 or E_3), the condition R^T diag(w) R = diag(w) needs |a| = 1 and a rotation preserving a Lorentzian 2-form, so θ ∈ {0, π} and a = ±1. When all w_k are equal (definite form), any |a| = 1 works.
- For b ≠ 0, the column R E_0 = E_0 + v with v ∈ span(E_2, E_3) nonzero. Its w-orthogonality to the columns R E_2 and R E_3, which span the whole (E_2, E_3) plane, forces v = 0 for any nondegenerate w, a contradiction. So b = 0.
- This agrees with appH L1356 for every nondegenerate w, not only the w values tested in verify section 5.

**Lie-theoretic claims (a) and (b):** these are unchanged from r1, where I re-derived them independently with exact arithmetic. verify202_r2 sections 1-4 reconfirm them.

**Test target 1 (D2), checked against the manuscript text:**
- L1354 begins "Among the transformations X_k -> R_k^l U X_l U^* + c_k …, those that preserve the action and fix the background …". L1355-1359 then derive: R is an automorphism up to sign; Ad(b,a); b = 0 and a = ±1 (or |a| = 1); U unitary; c_2 = c_3 = 0; U = const·|ζ|^{iα}e^{iβφ}; so the flow, plus the E_1 rotations when all w_k are equal.
- So the background-fixing and action-preservation analysis is already carried out in the manuscript, but only for transformations of the recorded form. My r1 snippet named that analysis as the open step, which misplaced the gap. The researcher's correction is right.
- The payload's class (kinetic action, brackets up to sign, fixed background) restricted to the recorded form is contained in the manuscript's class (action-preserving, background-fixing). So "the analysis above gives it for transformations of the recorded form" restates L1359; it does not extend it.
- The supporting clause "their label matrix is an automorphism … up to sign" is the step L1355 derives. The payload asserts nothing more than appH proves.

**Test target 2:** the payload's "with the rotations generated by E_1 and the rotation of the labels 2,3 added when all w_k are equal" matches L1359 ("the rotations generated by E_1, with the rotation of the labels 2,3, are added") and L1356 ("|a| = 1 if all w_k are equal").

**Literature:**
- The payload adds no `\cite` and no bib entry, so no `citecheck` run on `bib/` is due.
- In r1 I checked the arXiv:2508.10960 abstract; it supports the simple-algebra hypothesis, and the payload's statement that this classification does not apply is consistent with it.
- Declining F-5 is acceptable because F-5 was optional.

**Not verified:** the full text of the MNO paper; the content of the Koot paper (which the package does not use).

## Findings
**r1 findings re-verified:**
- **F-1 (BLOCKING): resolved.** Fullness is stated as "an outlined program, not a theorem proved here". The classification sentence reads "with the fullness argument left open". The r1 overclaim tokens are absent from both the source and the PDF, and the guards have working controls.
- **F-2 (MAJOR): resolved.** Both the time-index qualifier and the all-w_k-equal exception are present and match L1356 and L1359.
- **F-3: resolved.** The cert branch tests `ok is True`, and the output is ASCII only.
- **F-4: resolved.** Feed 3 is recorded and weighed in D4. This is a proposal-folder record only.
- **F-5: declined.** Acceptable: the item was optional and there is no existing bib key.
- **F-6: addressed.** The teeth are now pipeline teeth.

**New findings:** none at blocking or major severity. Two observations, neither requiring action:
- **O-1 (wording, no action).** "the open step is to show that every such transformation is of the recorded form" names a lemma whose truth is not established; it could fail. The surrounding phrase "an outlined program, not a theorem proved here", together with the closer's disclaimer that the background reading is unresolved, keeps the sentence from being an assertion. I do not require "to decide whether".
- **O-2 (proposal record only).** In `proposal-r2.md` L133-134 the token `\ref` has been mangled into a line break followed by "ef", an escape artefact in the markdown. Integrated bytes are unaffected; my check confirms 0 `\ref` in INS.

**Other notes:**
- The paragraph before the insertion point (PRE L1786) also ends with "and close nothing in Problem~A.". This follows the established one-closer-per-item convention of items 191-201 and is not a repeated-closer defect.
- Process note: my first verify log went to `scratch/gk202-r2-verify.txt` and I then moved it into `scratch/gk202-r2/`. It is git-ignored scratch, and nothing else was written outside `scratch/gk202-r2/` apart from the pack's own temp directories and the byte-identical regenerated pack outputs.

## Scope of what is established
- **Established (DERIVED, exact):**
  - A_{4,12} is not simple: its derived algebra span(E_2, E_3) is a proper ideal.
  - The centre is trivial, Der = ad, and Aut^0 is inner.
  - The eigenvalue and involution identities at L1259 and L1264 hold.
  - The label-form scoping at L1356 holds for every nondegenerate w.
  - These confirm records already in the manuscript.
- **Bounded by hypothesis class:** the MNO orthogonal-Euler-pair classification does not apply. The MNO fundamental-group results are not excluded.
- **Restated, not new:** within the recorded affine form, the continuous symmetries are the flow (plus the all-equal rotations), as L1354-1359 already proves.
- **Outlined, PROGRAMME-CONDITIONAL, OPEN:** fullness within the bracket-preserving, background-fixing class. Two steps are open:
  - the affinity lemma, that every such transformation has the recorded form;
  - the reading of "fix the background" (the rank-5 edge).
- **OPEN:** the edge's original target (the full symmetry group, or an explicit larger class); the Y(1⊗V)Y* maps at L1374; interacting actions. Problem A stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL, with no label touched.
- **Ranked avenues that could still favour the derivation:**
  1. Resolve the rank-5 "fixes-background-reading" edge. It is upstream and gating.
  2. The affinity lemma for bracket- and action-preserving maps of an irreducible G_π representation, for example via Mackey/Stone–von Neumann uniqueness together with Der = ad. It is now precisely located, and combined with (1) it would yield the bounded fullness statement from L1354-1359.
  3. The Y(1⊗V)Y* residual at L1374.
  4. The ANS/Schober normal-form layer.
  5. Koot spectral nesting, which serves the rank-6 edge more than this one.

## Recommended disposition
Integrate as-is. The accepted bytes are:
- payload source `payload_src_r2.tex`: sha1 `f4449fbc7c1e539df379c62ac6b71d855c670444`, 2,129 B, LF;
- spliced insertion INS: sha1 `ebf7841b47f976e4cf5b74f72c3165d864202427`, 2,162 B, 32 CRLF;
- insert-only immediately before the unique two-line anchor `\paragraph{Missing step.}` + CRLF + "An error-controlled identification of the algebraic inclusion generated" at PRE L1788;
- expected POST: sha1 `6a4d48aff7348091e7a65ffe78fa9bcea3193837`, 1,212,364 B.

The integrator should re-verify the PRE pin and the anchor against the live tree before splicing, and expect a 539-page build (+2 pages of reflow at the end of the appendix).

## Corrected snippet
None required.
