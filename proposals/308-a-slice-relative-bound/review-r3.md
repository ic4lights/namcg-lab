VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
Round 3 makes exactly the one-token locator change that review-r2 required (n1). BIB-POST is unchanged, the hashes match the pack, the new `\S21` escape control fires, and the compile certificate passes. So the conditional acceptance set out in review-r2 applies.

## Source reading
- **Mode:** digest plus targeted reads. This is not a full scan, and none is required: there is no change to a definition, assumption, scope or status, and this is not a 5th-item or milestone verdict.
- **Working tree:** `chapters/appH` and `ch03` are modified in the working tree, as expected. I reviewed against the working tree and re-hashed the pins directly.
- **Files read:** `review-r2.md` in full, `proposal-r3.md` in full, and the r2→r3 diffs of the payload source and the generator.
- **Unreadable files:** none.

## Claim under review
- **Claim:** the mathematics is unchanged from r2, which I reviewed in full in review-r1 and review-r2. Round 3 only changes the citation locator for the continuous form of Widder's representation theorem.
- **Target:** Problem A, route (b), sub-problem 2.
- **Status, verbatim from appH L16–17:** "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

## Checks performed
1. **PRE pins, re-hashed directly.**
   - appH: `decfa75a5483b5e92ddf2d13548afbfe735cafbd` / 1746776. OK.
   - bib: `44e884dbf55a1a2322a301abf0f654522bcb2c05` / 46313. OK.
2. **Payload source diff.** My own `diff payload_src_appH_r2.tex payload_src_appH_r3.tex` gives a single hunk at L22.
   - The only change is `Theorem~21]` → `Theorem~21 and the closing remark of \S21]`. This is review-r2's snippet byte for byte.
   - Applying the same substitution to the r2 CRLF payload reproduces the r3 payload exactly: one occurrence, +31 B.
3. **Generator diff (r2→r3).** The changes are:
   - file names and docstring;
   - the exact-locator assert and its print;
   - a new assert that the old locator is absent;
   - the matching MUST entry;
   - the new control at L75–79.

   No other guard logic changed.
4. **Generator re-run** (`make_payload_r3.py`):
   - rc 0. Output is identical to `make_payload_r3.out` after EOL normalisation.
   - 59 CTRL-FIRED/BCTRL-FIRED lines, 0 DEAD, `escape-survival: CLEAN`.
   - `CTRL-FIRED escape-survival \S (backslash dropped)`: the new control is live.
5. **`payload_kit.py selftest`:** SELFTEST PASS (23 controls).
6. **Independent splice** (my own script) at the full CRLF anchor:
   - The anchor occurs exactly once and is preceded by `…does not close Problem~A.\r\n\r\n`, item 219's closer.
   - INS `b4d3677c7efd50df34a0b5f3ab10a10eafb73714` / 8096. It ends CRLF CRLF and has 0 bare LF and 0 non-ASCII bytes.
   - POST `bbe1824ddc10b4cbc24a05b9b845af2fa997821b` / 1754872. It equals `appH-microscopic-proofs-spliced-r3.tex`.
   - BIB-POST `6a035774a5b604ba35f4a6c2404a026abdbab0d7` / 46513:
     - PRE is a prefix of it;
     - the appended tail is exactly `\r\n` followed by the CRLF `@book{Widder1941,…}` entry;
     - it is identical to the r2 BIB-POST (cmp);
     - `Widder1941` is absent from BIB-PRE, and `Bernstein` appears in neither the INS nor BIB-POST.
   - All three expected values match.
7. **Compile certificate, re-run outside the repo:**
   - rc [0, 0, 0, 0]; 0 undefined citations or references; 0 multiply defined; 0 bibtex warnings.
   - Overfull hbox: 0 in total, max 0.000pt.
   - 696 pages.
   - The diff-check control fired.
   - CERT PASS.
8. **Repository state after the checks:** `chapters/appH` and `bib/namcg.bib` re-hashed to their PRE values. I made no writes in the repository. The generator only rewrote its own outputs in the proposal folder, byte-identically.
9. **Mathematics:** not re-reviewed, as review-r2's disposition allows, because the diff confirms that no mathematical text changed. Widder p. 275, the closing remark of §21, was verified from the scan in review-r2. Boas–Widder 1940b and Boas 1941 remain not independently verified, and the payload does not rely on them.

## Findings
None. n1 is closed, and M1, M2 and m1–m4 were already closed in r2.

## Scope of what is established
This section is unchanged from review-r2.
- **Exact, derived within the class:**
  - The per-q criterion: the form is nonnegative if and only if ν_q ≥ 0, for continuous w_q bounded at infinity. This rests on Widder Ch. VI Thm 21 and the closing remark of §21.
  - The φ identity and its discontinuity.
  - For m > 0 and J₁(mτ_q) > 0: the first-order form is not positive semidefinite for any ε, and the resummed form fails at fixed q ≠ 0 for small ε.
  - For every m ≥ 0: no uniform relative-bound constant C exists.
  - For m = 0: rotation nonnegativity per q for |q|² > x₊. This holds under the finite-c hypothesis, which breaks M ≥ 0 at small |p|; the payload says so.
- **Hypothesis class of the negative statements:** constant block; two scalars outside the connection sector; one loop (v); chaos 1; finite local c with C_v unregularised; Euclidean rotation positivity.
- **Still open:**
  - chaos ≥ 2; time-zero momenta; the cubic connection bubble; a consistent regulator; q → 0;
  - positivity of the interacting measure; BW beyond the Gaussian order.
  - Item 217's input (i) beyond the Gaussian order remains an input.
- **Problem A:** OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. The result is PROGRAMME-CONDITIONAL. There is no label change, and this is not a breakthrough.
- **Open avenues, ranked:**
  1. m = 0 with a consistent finite-N regulator, which keeps M ≥ 0 and covers q → 0.
  2. m = 0, chaos 2, the resummed ladder kernel on the strict slice.
  3. The cubic bubble at m = 0.
  4. Time-zero momenta.
  5. Listed only: m > 0 with J₁ < 0.

## Recommended disposition
Integrate as-is, as ordinal 220.

**Integrator instructions:**
- **appH (`chapters/appH-microscopic-proofs.tex`):**
  1. Re-verify that PRE is `decfa75a5483b5e92ddf2d13548afbfe735cafbd` / 1746776. If any other integration has moved the tree, re-anchor and re-hash; do not reuse the pinned POST.
  2. Insert `proposals/308-a-slice-relative-bound/payload_appH_r3.crlf.tex` (`b4d3677c…` / 8096) immediately before the unique anchor `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:`, using canonical replace(anchor, payload + anchor).
  3. Confirm POST is `bbe1824ddc10b4cbc24a05b9b845af2fa997821b` / 1754872.
- **Bib (`bib/namcg.bib`):**
  1. Re-verify that PRE is `44e884dbf55a1a2322a301abf0f654522bcb2c05` / 46313.
  2. Append `\r\n` followed by the CRLF Widder1941 entry, from `widder.bib` normalised to CRLF.
  3. Confirm the result is `6a035774a5b604ba35f4a6c2404a026abdbab0d7` / 46513, byte-identical to `namcg-spliced-r3.bib`.
- **Build:** run `python scripts/build_check.py`. It must show 0 undefined or multiply defined references and 0 Overfull hbox above 2pt. Then refresh the digest.

**Final ledger wording (ordinal 220):**
"220 — 308-a-slice-relative-bound (r3, ACCEPT). appH Problem A, route (b) sub-problem 2: on the strict time-zero-field class at the constant block, with two scalars, one loop (v contraction), chaos 1 and finite local c, there is a per-q rotation-positivity criterion: the form is nonnegative if and only if ν_q ≥ 0. Within that class:
- The first-order relative bound −G₁ ≤ CG₀ fails for every m ≥ 0.
- For m > 0 with J₁(mτ_q) > 0, the first-order form is not PSD for any ε, and the resummed two-point form fails because of an off-axis physical-sheet zero.
- For m = 0, the resummed form is nonnegative per q for |q|² > x₊, under the finite-c caveat.

This is a bounded no-go together with a conditional positive window. Item 217's input (i) beyond the Gaussian order remains an input. Criterion: Widder 1941 Ch. VI Thm 21 and closing remark of §21 (continuity version). A OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL, unchanged."

## Corrected snippet
None needed.

**Files:**
- Proposal: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\308-a-slice-relative-bound\proposal-r3.md`
- Payload: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\308-a-slice-relative-bound\payload_appH_r3.crlf.tex`
- Bib entry: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\308-a-slice-relative-bound\widder.bib`
- My splice check: `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\splice308r3.py`
