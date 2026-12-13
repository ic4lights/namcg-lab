VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
I recommend accepting the payload as submitted. Lines 18 and 21, the only changed lines, match the review-r1 snippet byte for byte, and both r1 findings are closed. The central derivation still checks out on independent re-runs. The pack, my own splice and the compile certificate all reproduce the claimed pins.

## Source reading
**Digest + targeted reads. This is not a full scan.**
- `make_digest.py --check` printed `DIGEST CURRENT`. The digest shows `dirty-chapters: yes`, which comes from accepted integrations the author has not yet committed, so I read the working-tree files directly.
- PRE pin re-verified: `chapters/appH-microscopic-proofs.tex` sha1 6a4d48aff7348091e7a65ffe78fa9bcea3193837, 1,212,364 B.
- Read in appH:
  - L15-20 (the Problem A ledger label);
  - L1354-1359 (the symmetry class);
  - L1374 (the Y-maps);
  - L1630-1637 (the lifted `U_{α,n}` family);
  - L1665 ("compensating shifts");
  - L1798-1822 (the item-202 bracket hypothesis, L1810-1811, the closer at L1818, and the Missing-step anchor);
  - a grep of every "do not … resolve the reading" closer (L1656-1786).
- Read in ch17: L668-680 and L726 (completion criterion).
- **Protocol 3(a):** not due at ordinal 127; the next one is due at 128.
- **Protocol 3(c):** not triggered. I checked from the payload bytes that the change is insert-only. It adds no `\label`, no `\cite`, no `ass:*` or definition environment, and no status, priority or scope token.
- No file was unreadable.

## Claim under review
**The claim.** In appH L1354, "fix the background" means reading (F): `R_k^l U X_l U^* + c_k = X_k`. Under (F):
- the elements with R = 1 are `(1, λU_{α,n}, ℓ(−α,n,0,0))`;
- the flow `(1, h_P^{it}, c_0 = −2ℓt)` fixes the background exactly;
- the strict reading (S), with c = 0, contradicts L1359;
- for the item-202 open step, the hypothesis is fixed as T(X) = X.

The r2 corrections are scoped as follows:
- **Sentence 18:** the item-202 bracket condition constrains a background-fixing T only through configurations other than X.
- **Sentence 21:** only the Y-maps that lie outside the class are excluded from it by its form.

**Edge target.** `A.map.rank4-fixes-background-reading`, three hops below the Problem A Missing step.

**Problem A**, quoted verbatim from appH L16-17: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." ch17 L671-676 places A outside the sequence as the premise-removing problem for `ass:dictionary`. The critical-path set is unchanged: A, B, C, D1, E, F, G-derived and N.

## Checks performed
1. **Payload diff r1 to r2.**
   - `diff` shows exactly lines 18 and 21 changed.
   - `scratch/gk203-r2/snip.py` compares those lines with the two `latex` blocks of review-r1: both equal the snippet exactly.
   - The source is LF-only and pure ASCII, 24 lines counted by split; the proposal says 23 because the file ends in a newline.
2. **Finding 1 (major), re-verified: closed.**
   - New sentence 18 reads the item-202 hypothesis (L1798-1800: "preserve the A_{4,12} bracket relations up to an overall sign and fix the background") as a condition on the map. At X, that condition holds trivially because T(X) = X.
   - It no longer says the condition is a "consequence rather than an additional hypothesis". So it no longer suggests that the Y-maps satisfy the bracket condition, and it is consistent with L1810-1811 ("Symmetries outside the bracket-preserving class, including the multiplicity-unitary maps … are not excluded").
   - "The preceding paragraph" resolves to the item-202 paragraph, which ends at PRE L1818 directly above the insertion point.
3. **Finding 2 (minor), re-verified: closed.** "Those of these maps that lie outside the class" leaves the lifted `U_{α,n}` members (L1636) inside the class.
4. **Finding 3 (minor, proposal text only), re-verified: closed.** The corrected Step 2 record says:
   - L1355-1356 do not discriminate between (F) and (S);
   - L1357-1359 and L1665 do;
   - irreducibility is at L168.
5. **Central equations, re-derived independently.** I re-ran `scratch/gk203-r1/gk.py` (sympy). It gives:
   - `UX_0U* − X_0 = αℓ` and `UX_1U* − X_1 = −ℓn`;
   - an X_0 shift of `2ℓt` under the flow, so c_0 = −2ℓt;
   - the angular identity checks to 0;
   - the shift constraints solve to `{c2: 0, c3: 0}`.

   The strict-reading negative still holds. With R = 1, U commutes with every X_k, so U is a constant by irreducibility (L168), and that contradicts L1359's flow.
6. **Verify section I** (`verify203_r2.py` L244-276).
   - It is an su(2) stand-in with T(X + a) = X + aᵀ, which is real-linear on Hermitian fluctuations. It fixes X. On conjugates gXg* the brackets break, and the tooth with L = identity fires.
   - It is labelled illustrative and "not A_{4,12}" in the docstring and the proposal.
   - Nothing in the payload cites it. The payload's "finite-matrix computations" was already present in the r1 text and refers to the r1 checks. It is not presented as manuscript evidence.
7. **Reproduction pack, re-run.**
   - `payload_kit.py selftest`: SELFTEST PASS (23 controls).
   - `test_pins_r2.py`: ALL PINS VERIFIED, with controls firing.
   - `verify203_r2.py`: 21 OK, 8 TOOTH FIRED, `FAILURES: 0 []`, VERIFY203-R2 PASS.
   - `make203_r2.py`:
     - SELFTEST PASS;
     - "withdrawn r1 wording absent (2); CTRL fires";
     - `payload guards: CLEAN`;
     - 22 CTRL-FIRED;
     - POST aa442858…, 1,217,165 B.
     - The regenerated `appH-spliced-r2.tex` is byte-identical to the pre-run copy.
   - `cert203_r2.py`:
     - rc = [0, 0, 0, 0];
     - 0 undefined citations or references, 0 multiply defined;
     - Overfull total 0 (0 above 2pt);
     - **539 pages**;
     - all 8 positive probes count 1, and "is of the recorded form" counts 2 (one pre-existing);
     - all 4 negative probes count 0, with every control True;
     - closer count 23 in both PDF and source;
     - `git diff --check` clean, with its control firing;
     - scratch removed;
     - CERT203-R2 PASS.
   - Script sha1 prefixes match the proposal: verify 86e6ca26, make 8586b381, test_pins a64b7b9c, cert 8c2d1f0a.
8. **Independent splice** (`scratch/gk203-r2/sp.py`).
   - INS = source LF→CRLF plus a trailing CRLF: sha1 598788bd0e7618b4d37b96f9bdb8679f920e68d4, 4,801 B, 24 CRLF, 0 bare LF, 0 bare CR, ASCII only, no control characters.
   - The two-line anchor occurs exactly once, at PRE L1820. The bare heading occurs 9 times. The anchor is preceded by "and close nothing in Problem~A.\r\n\r\n".
   - POST = PRE[:i] + INS + PRE[i:]: sha1 aa4428581812aa9a9b6e1890add03480397f93f7, 1,217,165 B. This equals the pack's spliced file.
   - Backslashes survive: 188 in total, including `\alpha` ×9, `\mathcal` ×8 and `\ref{def:rhoD}` ×1.
   - Closer "and close nothing in Problem~A." goes from 22 to 23. A substring grep counts 23 → 24 because L642 contains the same phrase mid-line; that occurrence is not a closer.
9. **Labels, citations, numbers.**
   - The only reference is `def:rhoD`, which exists (ch06 L133, verified in r1; the cert shows 0 undefined references).
   - No `\cite` and no bib change, so `citecheck.py` was not applicable.
   - There are no new numbers.
10. **Stale-statement check.**
    - L1665 says "not resolved here", and the closers at L1656-1786 and L1816-1817 say "They do not … resolve the reading". These are scoped to their own paragraphs and remain true; the new paragraph resolves the reading afterwards, which is ordinary appendix chronology.
    - The Missing step text does not mention the reading.
11. **Prose checks.** No process language. One scoped closer.

## Findings
None. All three r1 findings are closed, and no new finding arises.

## Scope of what is established
**Established exactly, as an identification of the manuscript's own usage (scoped, edge-level DERIVED):**
- (F) is the reading that L1357-1359 and L1665 use.
- The elements with R = 1 are `(1, λU_{α,n}, ℓ(−α,n,0,0))`. They form an additive group and act on fluctuations by `a ↦ UaU*`.
- The flow element `(1, h_P^{it}, −2ℓt e_0)` fixes the background exactly. The X_0 shift recorded at L1359 is that of its conjugation part.
- The class is the stabilizer of the background among transformations of the recorded form.

**Bounded negative.**
- **Hypothesis class:** affine transformations of the recorded form with every c_k = 0.
- **Result:** there is no continuous symmetry for the time index on E_2/E_3, and only the E_1 rotations remain when all w_k are equal. This contradicts L1359.
- **Limit:** it says nothing beyond the affine form.

**Definitional specification.** For the open item-202 step, the hypothesis is fixed as T(X) = X. The bracket condition then bites only on configurations other than X; it is not made redundant.

**Still OPEN:**
- the affinity lemma;
- fullness of the symmetry class;
- whether the full action excludes the Y-maps outside the class;
- the selection of `j_P`;
- the interacting action;
- the identification with H_D;
- `ass:dictionary`.

Problem A remains "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." The package closes nothing and proposes no label change.

**Avenues, ranked (unchanged from r1):**
1. **Affinity lemma.** Hypotheses: T(X) = X, the full kinetic action preserved, and the bracket condition on configurations other than X. Route: cubic-term invariance, then Der = ad and Aut⁰ inner.
2. **Y-map residual at L1374.** Does full-action invariance exclude every member outside the class?
3. **Fullness.** Gated on 1.
4. **Gauge-relaxed or strict readings.** Already bounded; lowest priority.

## Recommended disposition
Integrate as-is at ordinal 127. The accepted pins are:
- **payload source:** sha1 b15966c2a085f9bfbc28989bd248ead83424a2fe, 4,776 B, LF;
- **INS:** sha1 598788bd0e7618b4d37b96f9bdb8679f920e68d4, 4,801 B, 24 CRLF;
- **POST:** sha1 aa4428581812aa9a9b6e1890add03480397f93f7, 1,217,165 B, from PRE 6a4d48aff7348091e7a65ffe78fa9bcea3193837.

Insert immediately before the unique two-line anchor at PRE L1820. The integrator must re-verify PRE before splicing. The r1 pins (6d65302b…, 9b962108…) are superseded.

## Corrected snippet
None needed.

Relevant paths:
- C:/Users/redgi/Projects/namcg-lab@gpu/proposals/203-a-rank4-fixes-background-reading/payload_src_r2.tex
- C:/Users/redgi/Projects/namcg-lab@gpu/proposals/203-a-rank4-fixes-background-reading/proposal-r2.md
- C:/Users/redgi/Projects/namcg-lab@gpu/scratch/gk203-r2/sp.py
- C:/Users/redgi/Projects/namcg-lab@gpu/scratch/gk203-r2/snip.py

END OF REVIEW 203-r2
