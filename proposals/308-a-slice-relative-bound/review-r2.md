VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
C1–C4 were applied verbatim, and every mechanical check and re-derivation reproduces. One small citation fix is still required: the payload credits a theorem for continuous functions to Widder's Theorem 21, but Theorem 21 as stated assumes f is analytic. The continuous version is only Widder's closing remark to §21. The imprecision came from my own r1 C2 snippet. The fix is to change the locator, not the mathematics.

## Source reading
- **Mode:** digest plus targeted reads. This is not a full scan, and none is required: there is no change to a definition, assumption, scope or status, and this is not a 5th-item or milestone verdict.
- **Dirty tree:** `chapters/appH` and `ch03` are modified in the working tree, as expected. I reviewed against the working tree and re-hashed the pins directly rather than relying on `--check`.
- **Pins, re-hashed:**
  - appH: `decfa75a5483b5e92ddf2d13548afbfe735cafbd` / 1746776. OK.
  - bib: `44e884dbf55a1a2322a301abf0f654522bcb2c05` / 46313. OK.
- **Read:**
  - all of review-r1 and proposal-r2;
  - `build_src_r2.py`, the r1→r2 payload-source diff, `widder.bib`, `citecheck_r2.out`;
  - the citation guards in the generator (L29–54);
  - appH L15–19, the Problem A ledger label;
  - Widder's OCR: §20 end, all of §21, pp. 272–275.
- No files were unreadable.

## Claim under review
- **Claim:** unchanged from r1, on the strict time-zero-field class at the constant block: two scalars, one loop (v contraction), chaos 1, c a finite local constant.
  - The first-order relative bound −G₁ ≤ CG₀ fails for every m ≥ 0.
  - For m > 0 with J₁(mτ_q) > 0: the first-order form is not positive semidefinite for any ε, and the resummed two-point rotation form fails because of a zero on the physical sheet off the real axis.
  - For m = 0: the resummed two-point rotation form is nonnegative per q for |q|² > x₊.
- **Target:** Problem A, route (b), sub-problem 2. This is item 217's reconstruction input (i) beyond the Gaussian order, avenue (1) of item 219.
- **Status, verbatim from appH L16–17:** "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- **Critical-path set:** A, B, C, D1, E, F, G-derived, N. Unchanged.

## Checks performed
- **C1–C4 verbatim.** My own `diff payload_src_appH_r1.tex payload_src_appH_r2.tex` shows exactly four hunks (L2, L16→16–17, L21→22, L32→33). Each matches review-r1's snippets byte for byte. `build_src_r2.py` asserts that each anchor occurs exactly once. Nothing else changed.
- **Generator** `make_payload_r2.py`: rc 0. Its output is identical to `make_payload_r2.out` after EOL normalisation: 58 CTRL-FIRED/BCTRL-FIRED lines, 0 DEAD. Hashes after the re-run:
  - INS `7e8973bc…` / 8065
  - POST `9da0a0e4…` / 1754841
  - BIB-POST `6a035774…` / 46513
- **`payload_kit.py selftest`:** SELFTEST PASS (23 controls).
- **`verify_308.py`** (`python -u`): ALL PASS 29/29, CTRL 11/11. It is line-identical to `verify_308.out` except for the timing lines.
- **`check_m1_r2.py`:** ALL PASS.
  - At q ≠ 0, δ/(ω_q − λ) → ω_q/τ_q, and the r1 wording is rejected.
  - At q = 0 the ratio is 1, so the r1 wording is accepted there, which is correct.
- **Independent splice** (my own script, full anchor with CRLF):
  - The anchor occurs once and is preceded by "…does not close Problem~A.\r\n\r\n", item 219's closer.
  - INS `7e8973bc1e320f44139f9354c77995f78c5f2d9a` / 8065: ends CRLF CRLF, 0 bare LF, 0 non-ASCII.
  - POST `9da0a0e4054020d54807be68807a2a1811b335aa` / 1754841. It equals the proposal's spliced file.
  - BIB: PRE is a prefix of BIB-POST, and the appended bytes are exactly `\r\n` followed by the CRLF Widder1941 entry. `6a035774a5b604ba35f4a6c2404a026abdbab0d7` / 46513.
  - No `Bernstein` in the INS or in BIB-POST, and `Widder1941` is absent from BIB-PRE.
  - All expected values match.
- **Cert re-run out of repo:**
  - rc [0, 0, 0, 0]; 0 undefined, 0 multiply defined; 0 bibtex warnings.
  - Overfull: 0 in total, max 0.000pt; 696 pp; probe 1; control FIRED; CERT PASS.
- **m1 re-derived by hand.**
  - Near τ_q the integrand is ≈ mJ₁(mτ_q)/(4θ₁⁴τ_q²√(2τ_q)) · 1/((τ_q−τ)²√(T−τ)).
  - Substituting T − τ = δu gives δ^{−3/2}·B(½, 3/2) = (π/2)δ^{−3/2}.
  - τ_q² − T² = ω_q² − λ² gives δ = (ω_q/τ_q)(ω_q − λ)(1 + o(1)), hence the factor (τ_q/ω_q)^{3/2}.
  - The proposal's Tier 1 item 3 is now correct. The payload's "positive multiple of J₁(mτ_q)" against (ω_q − λ)^{−3/2} is also correct.
- **m3:** the Tier 2 item 7 wording and the teeth summary now match my r1 finding: PSD and singular, size − N nulls, a null-space sensitivity control, not 307's indefiniteness. Accurate.
- **Extra correction in Research (2):** "≥ 0 holds only with c = C_v(0) = ∞ … C_v(Θp) ∝ φ(|p|²) ~ 1/|p|²" is correct and consistent with C1.
- **Widder OCR,** `dli.ernet.206074`, downloaded to my scratchpad and read directly at OCR lines 22310–22490:
  - Theorem 21 sits under the running head "§21 CONDITIONS FOR REPRESENTATION 273". It requires "that f(x) should be analytic there and that the kernel f(x + y) should be of positive type in the square (a < 2x < b, a < 2y < b)". The representation is with α non-decreasing.
  - Necessity is proved on pp. 273–274 and sufficiency on pp. 274–275.
  - The last paragraph of §21 on p. 275 reads: "We observe that it would be sufficient to assume that f(x) is continuous in (a < x < b). For, it could be shown, that this with the fact that f(x + y) is of positive type would insure the analyticity of f(x)". Its footnote cites Boas–Widder [1940b] and Boas [1941].
  - The researcher's report is accurate. Boas–Widder 1940b and Boas 1941 are not independently verified; Widder's own statement on p. 275 is verified.
- **Citecheck:** `Widder1941` gives NO-IDENTIFIER. I checked the record by hand against the scan's title page and metadata (Princeton, 1941, Princeton Mathematical Series 6). The theorem-level support was verified by reading.

## Findings
- **n1. Severity: minor (required).**
  - **Location:** payload L22, `\cite[Chapter~VI, Theorem~21]{Widder1941}`.
  - **Finding:** The sentence cites "the representation theorem for continuous functions w … [Theorem 21]". Theorem 21 as stated assumes analyticity. The continuous version is the closing remark of §21, on p. 275.
  - **Ruling on question (a): do not change "continuous" to "analytic".**
    - The w_q in the negative statements are very probably real-analytic on (0, ∞). The first-order w₀ + εw₁ is a Laplace transform of a distribution supported on [|q|, ∞). The resummed w_q is a 2D Fourier transform of 1/D, which is holomorphic off the cut and the poles z*, z̄*, and decays like 1/z.
    - The payload proves neither fact.
    - The contrapositive uses ("form ≥ 0 ⇒ representation") would then rest on an unstated lemma.
    - The continuity version needs only continuity of w_q on (0, ∞), which is evident. It is the cleaner dependency.
    - The m = 0 positive statement uses only the necessity direction, which needs neither hypothesis.
  - **Ruling on question (b):** the locator change is required for citation precision. The fault is mine: it originates in my r1 C2 snippet. Use the snippet below.
  - **Required action:**
    - Apply the snippet.
    - Update generator L51–52 (the exact-locator assert and its print line) to the new string.
    - Regenerate, and record the new INS, POST and cert. BIB-POST is unchanged.
    - Change the ledger wording to say "Thm 21 and closing remark of §21".
- No other findings. M1, M2 and m1–m4 are all closed.

## Scope of what is established
- **Exact, derived within the class:**
  - The per-q criterion: the form is ≥ 0 if and only if ν_q ≥ 0, for continuous w_q bounded at ∞. This rests on Widder Thm 21 plus the §21 remark.
  - The φ identity and its discontinuity.
  - For m > 0 and J₁(mτ_q) > 0: the first-order form is not PSD for any ε, and the resummed form fails at fixed q ≠ 0 for small ε.
  - For every m ≥ 0: no uniform C. The lattice monotonicity holds only for the orders computed.
  - For m = 0: rotation nonnegativity per q for |q|² > x₊. This holds under the finite-c hypothesis, which breaks M ≥ 0 at small |p|; the payload now says so.
- **Hypothesis class of the negative statements:** constant block; two scalars outside the connection sector; one loop (v); chaos 1; finite local c with C_v unregularised; Euclidean rotation positivity.
- **Open:**
  - chaos ≥ 2; time-zero momenta; the cubic connection bubble; a consistent regulator; q → 0;
  - positivity of the interacting measure; BW beyond the Gaussian order.
  - Item 217's input (i) beyond the Gaussian order remains an input.
- **Problem A:** OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change. Not a breakthrough.
- **Open avenues, ranked as in r1:**
  1. m = 0 with a consistent finite-N regulator, which keeps M ≥ 0 and covers q → 0.
  2. m = 0, chaos 2, the resummed ladder kernel on the strict slice.
  3. The cubic bubble at m = 0.
  4. Time-zero momenta.
  5. Listed only: m > 0 with J₁ < 0.

## Recommended disposition
Revise to r3 with only the one-token locator change and the matching generator guard update. Regenerate, re-cert, and keep everything else byte-identical. If r3 contains exactly this change, with BIB-POST unchanged and a passing cert, it can be accepted without further review of the mathematics.

## Corrected snippet
No new physics and no extra assumption is needed.

Payload L22: replace
```latex
a kernel of positive type~\cite[Chapter~VI, Theorem~21]{Widder1941}, a continuous
```
with
```latex
a kernel of positive type~\cite[Chapter~VI, Theorem~21 and the closing remark of \S21]{Widder1941}, a continuous
```

Generator L51: change the asserted string to `b'\\cite[Chapter~VI, Theorem~21 and the closing remark of \\S21]{Widder1941}'`. Update the L52 print to match. The `\S` must survive the escape guard, so check that the escape-survival control still fires.

Ledger wording for use at ACCEPT, replacing the last clause of the provisional text: "… Criterion: Widder 1941 Ch. VI Thm 21 and closing remark of §21 (continuity version). A OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL, unchanged."

**Files:**
- Proposal: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\308-a-slice-relative-bound\proposal-r2.md`
- Generator: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\308-a-slice-relative-bound\make_payload_r2.py`
- My splice check: `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\splice308r2.py`
- Widder OCR, outside the repo: `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\widder_dl\w.txt`

I made no writes in the repository. Re-running the generator rewrote the proposal's own outputs byte-identically.
