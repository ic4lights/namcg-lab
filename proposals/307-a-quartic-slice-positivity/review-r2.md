VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: flat | OPEN: 0/1

## Verdict
All five r1 findings are applied verbatim and correctly, and the mechanics all pass. One major correction remains. The on-slice ratio range "between −10⁻¹ and −3×10⁻³", which I supplied in r1 finding 3, is false on the payload's stated class. My new off-default runs with 9-product families and N between 21 and 41 give −0.356, −0.198 and −0.0008.

## Source reading
- **Mode:** digest plus targeted reads. This is not a 5th item, not structural and not a milestone, so no full scan was done.
- **Pin:** appH re-hashed at the start and the end: `decfa75a5483b5e92ddf2d13548afbfe735cafbd` / 1746776, equal to PRE.
- **Read in full:**
  - review-r1.md, proposal-r2.md;
  - the `diff` of payload_src r1 against r2;
  - onslice_r2.py, edit_src_r2.py;
  - verify_307.py `secE` (L168–192).
- **Manuscript:** the passages read in r1 (appH L15–24, L3105–3225; ch17 `sec:ch17-done`; ch03 L130–240) are unchanged under the identical pin. The payload adds no new `\ref`, `\label` or `\cite`.
- No files were unreadable.

## Claim under review
- **Claim:** as in r1. These are T1 (the symmetrisation lemma; the tadpole, exact at first order on null vectors and now formal when resummed at m=0), T2/T3 (four-leg first-order indefiniteness in the fuzzy torus, numerical for the continuum) and an undecided strict slice class.
- **Target:** Problem A, route (b), sub-problem 2, item 219's avenue h2.
- **Status quoted from the ledger:** "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- No label change is proposed.

## Checks performed
**Diff of r1 against r2 (my own `diff` of payload_src)**
- Exactly four hunks, covering the six review edits and nothing else:
  - L15–16: finding 4, two edits;
  - L27 → L27–28: finding 1;
  - L32–33: findings 2 and 3;
  - L37 → L38: finding 4.
- A programmatic check found the finding-1 snippet, extracted from review-r1's final code block, verbatim once in r2. Each of the five Replace/with strings occurs exactly once.
- `time-zero data` is absent, and the `\varrho` count is 12.

**Decision 8 (checked)**
- The far-ray N=21 run in my r1 table is L=2. Points at x¹ = 2.5 and 3.0 round to the same lattice site, since asp = 0.547. That gives 4 products, outside the stated "9 to 225 products".
- `onslice_r2.py` reproduces every pack ratio exactly: −0.0032, −0.0048, −0.0130, −0.0281, −0.0340, −0.1672 (L=2) and −0.0033. It ends with PASS.
- **Decision 8 is correct about that one run. The range still fails on the stated class:**

| N | m | family | L | ratio | negative |
|---|---|---|---|---|---|
| 23 | 1.0 | far-ray | 3 | **−0.356** | 3/9 |
| 25 | 1.0 | far-ray | 3 | **−0.198** | 3/9 |
| 39 | 0.7 | far-ray | 3 | **−0.0008** | 1/9 |
| 31 | 1.0 | far-ray | 3 | −0.096 | 1/9 |
| 35 | 0.7 | near-ray | 3 | −0.021 | 1/9 |
| 35 | 1.5 | far-ray | 3 | −0.0060 | 1/9 |
| 29 | 1.5 | near-ray | 3 | −0.0069 | 1/9 |
| 33 | 1.2 | near-ray | 3 | −0.014 | 3/9 |
| 37 | 0.7 | far-ray | 3 | −0.0036 | 1/9 |
| 41 | 0.7 | far-ray | 3 | −0.0064 | 1/9 |

- The off-slice runs stay inside the stated range [−0.75, −0.2]:
  - N=23 far-even: −0.578;
  - N=39 m=0.7 far-even: −0.242;
  - N=27 m=1.5 far-even: −0.346;
  - N=33 m=0.7 near-even: −0.591;
  - N=23 m=1.2 near (L=15, 225 products): −0.456.
- "One ninth to one half negative" holds in every in-class run.
- The indefiniteness itself is confirmed in every run. Only the stated on-slice magnitude band is wrong.

**Re-tiering and restatements**
- **Row 5:** reads "first order on null vectors: exact; resummed: formal (existence not shown, UV/IR)", exactly as required.
- **Field-vector fix:** Tier 1 item 3, Research (2), Result item 1, Research (1) and Decision 1 now say field vectors, not momentum vectors. All consistent.
- **h2 restatement:** in the Result, Stale passages, Remaining open step and the ledger line, h2 is decided negatively only on the ϱ-invariant closed-half-space class, at first order, in the regularisation. h2 proper remains open. Accurate.
- **"Described next":** the reference lands three sentences later, at "The null vectors of the Gaussian form include…". It is unambiguous in order. Acceptable.

**Reproduction pack and shared tooling**
- `verify_307.py`: ALL PASS (54/54).
- `payload_kit.py selftest`: SELFTEST PASS (23 controls).
- `make_payload_r2.py`: rc 0, 49 CTRL-FIRED, 0 DEAD.
  - INS `cfe59df73542ae984512478030132067b15d32d2` / 8392 (CRLF only, ends CRLF CRLF).
  - POST `fa69670313b5f70a51ec0bc418bf3d29a2a1882f` / 1755168.
  - Re-running it rewrote its outputs in the proposal folder only.
- **My own splice** at the full anchor:
  - anchor count 1;
  - INS and POST equal the expected values;
  - byte-identical to the shipped spliced file;
  - POST − PRE = |INS|;
  - the preceding text is item 219's closing sentence plus a blank line.
- **Cert re-run** in an out-of-repo scratch directory: CERT PASS.
  - rc [0,0,0,0]; 0 undefined; 0 Overfull boxes; 696 pages;
  - both probes 1; diff-check control FIRED.
- No citations are involved, so citecheck does not apply.

## Findings
1. **Major. Location:** payload L34, `between \(-10^{-1}\) and \(-3\times10^{-3}\) for families on it`; proposal Tier 3 item 5 ("on the slice: −3×10⁻³ to −10⁻¹, for families of ≥ 9 products and N ≤ 41"); onslice_r2.py assertion.
   - **Finding:** The stated on-slice ratio range is false on its own stated class: N 21–41, masses 0.7–1.5, 9–225 products.
   - **Reason:** The in-class runs in the table above give −0.356, −0.198 and −0.0008. The on-slice ratio varies irregularly with N and with the lattice positions of the sources, so no tight band is supported. This error comes from my own r1 finding-3 edit, which was based on too few runs. The researcher applied it faithfully.
   - **Required action:**
     - Apply the corrected snippet below.
     - Correct Tier 3 item 5 and add these runs to the table.
     - Widen or drop the band assertion in onslice_r2.py, and include the runs above.
     - Regenerate and re-cert, then report the new INS and POST.
   - The pinned tokens are unaffected.

No other defects. Findings 1–5 of r1 are closed.

## Scope of what is established
The scope is unchanged from r1, except as noted in the last bullet of "Exact within the regularisation".

**Exact**
- The symmetrisation lemma.
- The equivalence with σ₁-RP of μ_s on ϱ-invariant closed-half-space data (field vectors, not momenta).
- The form of μ_s, V₊ and V₋.
- The tadpole kernel.
- First order on null vectors: ≥ 0 at m=0 and negative values at m>0.
- Vanishing at Poisson order; the 4D parallel-momentum reduction; positive definiteness on the strict time-zero-field class.

**Formal**
- The resummed m=0 reflection positivity.

**Exact within the regularisation; numerical for the continuum**
- The four-leg first-order indefiniteness.
- The on-slice magnitude is irregular, from about 10⁻³ to about 0.4.

**Status**
- PROGRAMME-CONDITIONAL downstream.
- Problem A remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.
- h2 proper remains OPEN.

**Ranked relaxations (as in r1)**
1. Slice-class relative bound −G₁ ≤ C·G₀ (h2 proper).
2. Interaction picture on item 219's Fock space.
3. Cubic bubble.
4. A regularisation of c that keeps k reflection positive.
5. Second-order four-leg treatment (listed only).

## Recommended disposition
Revise (r3) with finding 1 only. After that it can be integrated.

## Corrected snippet
No new physics or assumptions are needed.

Replace verbatim:
```
the ratio of the least to the largest eigenvalue lies between \(-0.75\) and \(-0.2\) for families off the slice and between \(-10^{-1}\) and \(-3\times10^{-3}\) for families on it.
```
with:
```
the ratio of the least to the largest eigenvalue lies between \(-0.75\) and \(-0.2\) for families off the slice, and for families on it it is negative with a magnitude that varies irregularly with \(N\), the mass and the lattice positions of the sources, from below \(10^{-3}\) to about \(0.4\).
```

Provisional ledger wording for r3 (unchanged from r1): "220 (307): ϱ-even rotation positivity reduced to σ₁-RP of μ_s, exact. Tadpole first order on null vectors: ≥ 0 at m=0, negative at m>0, exact; resummed m=0 statement formal. Four-leg first-order indefiniteness on the closed half-space x¹ ≥ a: exact in the fuzzy torus, numerical for the continuum. h2 proper (time-zero-field marginal) undecided. A OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL, unchanged."

Files:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\307-a-quartic-slice-positivity\proposal-r2.md
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\307-a-quartic-slice-positivity\payload_src_appH_r2.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\307-a-quartic-slice-positivity\onslice_r2.py
- C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\os2.py
- C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\os3.py
