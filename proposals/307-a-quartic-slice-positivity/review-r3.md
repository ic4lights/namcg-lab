VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: flat | OPEN: 0/1

## Verdict
The r2 finding is closed: my snippet was applied verbatim, and I reproduced Decision 10's off-slice extremes independently. One major correction is still needed in the same sentence, payload line 34. The claim "between one ninth and one half of its eigenvalues are negative" is false on the payload's own stated class: one in-class family gives 51/100 negative. The off-slice band, like the on-slice one, is only an envelope of the families actually computed, and the wording has to say so.

## Source reading
- **Mode:** digest plus targeted reads. This is not a 5th item, not structural and not a milestone, so no full scan was done.
- **Digest:** `make_digest.py --check` prints DIGEST CURRENT. This is known to be vacuous on the dirty tree, so I re-hashed the pin directly.
- **Pin:** appH re-hashed at the start and the end: `decfa75a5483b5e92ddf2d13548afbfe735cafbd` / 1746776, equal to PRE.
- **Read in full:**
  - review-r2.md and proposal-r3.md;
  - sweep_r3.py, onslice_r3.py, edit_src_r3.py;
  - verify_307.py `build_gauss` and `secE` (L150–230);
  - appH L15–24 (Problem A ledger label).
- **Manuscript:** the passages read in r1 and r2 are unchanged under the identical pin. The payload adds no `\ref`, `\label` or `\cite`.
- No files were unreadable.

## Claim under review
- **Claim:** unchanged from r2: the T1 lemma, the tadpole result, the T2/T3 four-leg first-order indefiniteness, and an undecided strict slice class. The only change in r3 is the numerical sentence at payload line 34.
- **Target:** Problem A, route (b), sub-problem 2, item 219's avenue h2.
- **Status quoted from the ledger:** "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- No label change is proposed.

## Checks performed
**Shipped file hashes.** Every SHA-1 in the proposal's file table matches the file on disk: scripts, payload source, CRLF payload, spliced file and diff.

**Edit F1 and the diff (checks 2 and 4)**
- My own `diff` of payload_src r2 against r3 shows exactly one changed line, L34.
- I took my r2 snippet from review-r2's code block, applied F2's substitution to it, and found the result exactly once in r3.
- So F1 is verbatim and F2 touches only the two off-slice numbers.

**Decision 10: off-slice extremes reproduced independently (check 3)**
- I used my own r1 script (`chk/indep.py`). It has its own Weyl map, builds the legs from the conditional covariance, and extracts the four-linear coefficient by ±1 polarisation averaging. It does not use `secE`.
- Results:
  - N=33, m=0.7, far-even: ratio **−0.120**, 36/81 negative;
  - N=23, m=0.7, far generic: ratio **−1.394**, 100/225 negative;
  - N=21, m=1.5, far generic (L=10): −0.944.
- Null-leak is below 1e-16, and asymmetry is below 2e-14.
- **The old band [−0.75, −0.2] is false on the class, and the researcher was right to flag it.**

**sweep_r3.py coverage (check 3)**
- Ran it in full: CLASS SWEEP r3 PASS.
- Its SUMMARY lines are byte-identical to the shipped `sweep_r3.out`.
- It covers:
  - odd N from 21 to 41;
  - m in {0.7, 1.0, 1.2, 1.5};
  - six fixed source geometries;
  - only runs with L ≥ 3, so 9 to 225 products.
- The σ₁ parity check has genuine teeth: the defect is 0 for odd N and 1.0 for N = 22 and 24.
- However, the sweep covers six **fixed** source geometries, while the payload states a broader class: any sources within 3√θ₁ of the edge, ϱ-invariant or not. Envelope claims are therefore tested on six configurations, not on the class.

**New in-class counterexample (blocking for the wording)**

| N | m | family | L | ratio | negative |
|---|---|---|---|---|---|
| 25 | 1.2 | generic, x¹∈{2.5,3}, x²∈{−2,…,2} | 10 | −1.072 | **51/100** |
| 25 | 1.0 | same family | 10 | −1.047 | 50/100 |
| 31 | 1.2 | same family | 10 | −0.400 | 48/100 |

- The 51/100 count is robust:
  - the smallest |λ|/λ_max is 2.5e-5, far above roundoff;
  - the strict count (λ < 0) and the count with threshold −1e-6·max are both 51.
- Other in-class families stay inside the bands:
  - −0.343 at N=27, m=1.0, generic, 33/81;
  - −0.275 at N=31, m=0.7, even, x² up to 3;
  - −0.658 at N=23, m=0.7, same family as the previous row;
  - −0.527 at N=29, m=1.0, generic, L=10;
  - −0.145 at N=41, m=0.7, L=6;
  - on-slice: −0.018 at N=35, m=1.0.
- Indefiniteness held in every run, which is the core claim.
- **Why there is no band:** λ_min/λ_max depends on the family. It is not an invariant of the form. Any class-wide band therefore has no principled basis, and the numbers should be reported as observed on the families computed.

**Reproduction pack and tooling (check 5)**
- `payload_kit.py selftest`: SELFTEST PASS (23 controls).
- `make_payload_r3.py`: rc 0, 57 CTRL-FIRED, 0 DEAD.
  - INS `1388b23d2452f097d4ae50a40e8c62c7faf2df3b` / 8512 (CRLF=42).
  - POST `3881fe214dc6d391a3c0da571b9017d0d3bd5993` / 1755288.
- `onslice_r3.py`: ON/OFF-SLICE BANDS r3 PASS, 26 in-class runs, 2 CTRL-FIRED. Every ratio equals the pack values, including −1.3936, −0.1197, −0.7600 and −0.0003.

**Independent splice (check 6)**
- The full anchor occurs once.
- INS and POST equal the expected values, and the result is byte-identical to the shipped spliced file.
- POST − PRE = 8512 = |INS|.
- The payload ends CRLF CRLF, has no lone LF or CR, no non-ASCII and no BOM.
- It is preceded by item 219's closing sentence and a blank line.

**Cert (check 7)**
- Out-of-repo scratch run: CERT PASS.
- rc [0,0,0,0]; 0 undefined; 0 Overfull boxes; 696 pages.
- Title probe 1; diff-check control FIRED.

No citations are involved, so citecheck does not apply.

## Findings
1. **Major. Location:** payload L34, `between one ninth and one half of its eigenvalues are negative` and `lies between about \(-1.4\) and \(-0.1\) for families off the slice`. The same claims appear in proposal Tier 3 item 5 ("Negative fraction: 1/9 to 1/2, inclusive"), claim row 9, and the asserts in `onslice_r3.py` and `sweep_r3.py`.
   - **Finding:** The negative-fraction bound is false on the stated class: 51/100 at N=25, m=1.2, with an in-class generic family of 100 products. The off-slice band −1.4 to −0.1 is reproduced, but it is only an envelope of the six swept geometries, and the sentence states it class-wide.
   - **Reason:** The payload defines its class by product count, source distance, N and mass, not by the six geometries tested. A class-wide numerical envelope over a family-dependent, non-invariant ratio has now failed three times: on-slice in r2, off-slice in r3, and the negative fraction here.
   - **Decision 10 ruling:**
     - Correcting the off-slice numbers was right.
     - The numbers −1.4 and −0.1 are honest as observed extremes.
     - They must be scoped to "the families computed", and the off-slice ratio must also be stated as irregular.
   - **Required action:**
     - Apply the corrected snippet below.
     - Update Tier 3 item 5 and claim row 9.
     - Add the three runs above to the table and to `onslice_r4.py`. Use the 51/100 run as a control that the old 1/2 bound is violated in class.
     - Relax the negative-fraction asserts to "≥ 1/9 and ≤ 0.55 on the computed families".
     - Update the required and forbidden guards in `make_payload_r4.py`, including a forbidden `between one ninth and one half`.
     - Regenerate, re-cert, and report the new INS and POST.

r2 finding 1 is closed. No other defects.

## Scope of what is established
The scope is as in r2, with these updates:

**Exact within the regularisation; numerical for the continuum**
- The four-leg first-order indefiniteness holds on every family computed, both by `secE` and by my independent script.
- The magnitude depends on the family:
  - off the slice, the ratio runs from −0.12 to −1.39 on the families computed;
  - on the slice, the magnitude runs from 3×10⁻⁴ to 0.36;
  - the negative fraction runs from 1/9 to 0.51.
- No band holds class-wide.

**Exact**
- The symmetrisation lemma and the σ₁-RP reduction, on field vectors.
- The tadpole kernel, and the first-order sign on null vectors.

**Formal**
- The resummed m=0 statement.

**Status**
- PROGRAMME-CONDITIONAL downstream.
- Problem A remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.
- h2 proper remains OPEN.

**Ranked relaxations (unchanged from r1/r2)**
1. A relative bound −G₁ ≤ C·G₀ on the time-zero-field class (h2 proper).
2. Interaction picture on item 219's Fock space.
3. Cubic bubble.
4. A regularisation of c that keeps k reflection positive.
5. Second-order four-leg treatment (listed only).

## Recommended disposition
Revise once more (r4), with finding 1 only. After that it can be integrated.

## Corrected snippet
No new physics or assumptions are needed. Replace the whole of payload L34, from `On families of \(9\) to \(225\) products` to the end of the line, with:
```
On every family computed, of \(9\) to \(225\) products built from Dirichlet potentials with sources within \(3\sqrt{\theta_1}\) of the edge, \(\varrho\)-invariant or not and including sources on the time-zero slice, for \(N\) from \(21\) to \(41\) at fixed \(\theta_1\) and masses from \(0.7\) to \(1.5\) in units of \(\theta_1^{-1/2}\), from one ninth to about one half of its eigenvalues are negative; the ratio of the least to the largest eigenvalue varies irregularly with \(N\), the mass and the lattice positions of the sources, from about \(-0.1\) to about \(-1.4\) on the families computed off the slice, and with a magnitude from below \(10^{-3}\) to about \(0.4\) on those on it.
```

Provisional ledger wording for r4 (unchanged): "220 (307): ϱ-even rotation positivity reduced to σ₁-RP of μ_s, exact. Tadpole first order on null vectors: ≥ 0 at m=0, negative at m>0, exact; resummed m=0 statement formal. Four-leg first-order indefiniteness on the closed half-space x¹ ≥ a: exact in the fuzzy torus, numerical for the continuum. h2 proper (time-zero-field marginal) undecided. A OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL, unchanged."

Files:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\307-a-quartic-slice-positivity\proposal-r3.md
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\307-a-quartic-slice-positivity\payload_src_appH_r3.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\307-a-quartic-slice-positivity\sweep_r3.py
- C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\chk\indep_r3.py
- C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\chk\indep_r3b.py
- C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\chk\indep_r3c.py
- C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\sweep_r3_gk.out
