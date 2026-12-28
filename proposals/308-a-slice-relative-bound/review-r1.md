VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/2

## Verdict
I re-derived the central mathematics and it holds: the per-q positivity criterion, the identity for φ, the density below threshold and its (−3/2) divergence, the Rouché zero off the axis with its Im z*, and the m = 0 two-pole form with positive residues. Two major corrections are still needed. The payload asserts M ≥ 0 and then uses a finite coincident value c without saying that the two are incompatible (the lesson of 307 r1). It also cites a 1929 source for the exact theorem without having read it, while a theorem-level source (Widder 1941, Ch. VI, Thm 21) can be checked.

## Source reading
- **Mode:** digest plus targeted reads. This is not a full scan; none is required (no definition, assumption, scope or status change; not a 5th-item or milestone verdict).
- **Pins, re-hashed directly** (`--check` is vacuous on this dirty tree):
  - appH PRE `decfa75a5483b5e92ddf2d13548afbfe735cafbd` / 1746776, equal to the pin;
  - live `bib/namcg.bib` `44e884dbf55a1a2322a301abf0f654522bcb2c05` / 46313, equal to the generator's BIB PRE.
- **Read in full:**
  - appH L15–24 (Problem A ledger label) and L3111–3225: item 217 (Jordan-cut modular group), item 219 (reflection of the Gaussian measure) and the Missing step;
  - ch17 L711–726 (`sec:ch17-done`, Problem A item);
  - ledger entries 216–219 and the 307 STALLED entry;
  - 307 review-r1 (the finite-c / infinite-c finding and its corrected sentence); the headers of 307 review-r2 and review-r3 and the ledger summary of their lessons.
  - All package files: proposal-r1, notes, verify_308.py (header, sections D and E), generator output, payload src/CRLF, bernstein.bib, cert.
- **Not re-read:** 306 review-r2 in full. Its content is carried by ledger 219, which I read.
- No files were unreadable.

## Claim under review
- **Claim:**
  - At the constant block, with two scalars, at one loop (contraction of v) and chaos 1, with c a finite local constant, the first-order relative bound −G₁ ≤ C·G₀ fails on the strict time-zero-field class for every m ≥ 0.
  - For m > 0 with J₁(mτ_q) > 0, the first-order form is not PSD for any ε, and the resummed two-point rotation form fails because of a zero on the physical sheet off the real axis.
  - For m = 0, the resummed two-point rotation form is nonnegative at each q with |q|² > x₊.
- **Original target:** Problem A, route (b), sub-problem 2: item 217's reconstruction input (i) beyond the Gaussian order (avenue (1) of item 219).
- **Status quoted verbatim (appH L16–17):** "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." Ch17's Problem A item matches; no discrepancy.
- **Critical-path set** (Ch17 / ledger, re-derived): A, B, C, D1, E, F, G-derived, N. Unchanged.

## Checks performed
- **Reproduction pack:**
  - `python -u verify_308.py`: ALL PASS 29/29, CTRL 11/11. Line-identical to `verify_308.out`, except timing lines.
  - `--offdef`: ALL PASS 27/27, CTRL 11/11, identical to `verify_308_offdef.out`.
  - `payload_kit.py selftest`: SELFTEST PASS (23 controls).
  - Generator: rc 0, output byte-identical to `make_payload_r1.out`, 0 DEAD.
  - File hashes equal the proposal table.
- **Independent splice** (my own script, full anchor with CRLF):
  - The anchor occurs once and is preceded by item 219's closer and a blank line.
  - INS `0443bed06d7d370a2f1689f2ba5e283386d405e6` / 7690: ends CRLF+CRLF, 0 bare LF, 0 non-ASCII.
  - POST `20b162e9c57c760ba15da18c042d6320f3aa7e2d` / 1754466, which matches the expected values.
  - Bib: PRE is a prefix of the spliced file; the 247 appended bytes are exactly CRLF + entry. POST `3bff0b6c…` / 46560 matches.
- **Cert, re-run out of repo:** rc [0,0,0,0]; 0 undefined, 0 multiply defined; 0 overfull; 696 pp; probe 1; control FIRED; CERT PASS.
- **Re-derivations (by hand):**
  - ad_v², planar c, nonplanar phase e^{−ik·Θp}. Multiplier 2c − 2C_v(Θp).
  - C_v(Θp): with k′_i = θ_i k_i, x̃ = (p₂, −p₁, p₄, −p₃), so |x̃| = |p|, independent of θ. C_v(Θp) ∝ mK₁(m|p|)/|p|.
  - φ identity: K₀(m√s) = ∫τJ₀(mτ)/(τ²+s); −2∂_s gives φ; integrate by parts with J₀′ = −J₁. Correct. The m → 0 limit gives 1/s. Discontinuity πmJ₁(mτ)/(2τ). Correct.
  - Abel map and window density: on |q| < λ < ω_q the partial-fraction residue is 1/(θ₁⁴(τ_q² − τ²)²). Correct. Terms at ω_q are supported on [ω_q, ∞).
  - Divergence: ∫₀^∞ u^{−1/2}(1+u)^{−2} du = B(½, 3/2) = π/2. The natural variable is δ = τ_q − T = (ω_q/τ_q)(ω_q − λ) + …. My numerics give 1.11803 = ω/τ_q, which confirms this (see m1).
  - Rouché: z* = −ω² + 2εφ_up(−τ_q²)/θ₁², so Im z* = πεmJ₁(mτ_q)/(θ₁²τ_q). Correct. The zero lies in Im z > 0, where D_up = D.
  - Analyticity: the 2D transform of e^{−λ|x|} is 2πλ(λ² + P²)^{−3/2}, and ∫dν/λ² = W(0)/2π. Correct.
  - m = 0: 1/D = x/(θ₁²(x − x₊)(x − x₋)), with x₋ < 0 < x₊. Both partial-fraction coefficients are positive. Correct.
  - Mass shift: −∂_{ω²}K₀(ωr) = (r/2ω)K₁(ωr), so the ratio grows like r. Correct.
  - Coefficient of V from (1/4g²)Σ_{μν}‖[X^μ, X^ν]‖²: (1/2g²). Correct. ε > 0 and ε ∝ g². Correct.
- **Own numerics** (`C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk308.py`):
  - φ identity at complex s and at new m; truncation error ~1e-6, as expected.
  - Im z* by direct `findroot`, off-default, including θ₁ ≠ θ₂ and the second J₁ lobe (mτ = 8): ratios 0.985, 0.983, 0.999.
  - m = 0 reconstruction to 1e-16, including β < 0.
  - These are checks, not proofs.
- **Citations:**
  - `citecheck Bernstein1929`: VERIFIED. This covers the record only. Encyclopedia of Math lists the paper as Acta Math. 52 (1928), which reports no exponential-convexity theorem. arXiv:1604.07909 does not mention Bernstein.
  - **Widder, *The Laplace Transform* (Princeton, 1941), archive.org OCR `dli.ernet.206074`:**
    - Ch. VI §20 defines a kernel of positive type.
    - Theorem 21 (p. ~272): f(x) = ∫e^{−xt}dα(t), with α non-decreasing on (a, b), if and only if f(x + y) is of positive type on the square. The remark there says continuity suffices.
    - Checked through a fetch summary of the OCR. The researcher must confirm it against the page.

## Findings
- **M1. Severity: major. Location:** payload L16 ("With \(c\) taken as a finite local constant…"), together with L7 ("\(M=\mathbb E[\mathrm{ad}_v^2]\ge0\)").
  - **Finding:** The payload states M ≥ 0 and then resums with c finite.
  - **Reason:** φ(s) ~ 1/s as s → 0 for every m. So 2c − 2C_v(Θp) ≥ 0 only for the infinite coincident value. With c finite the multiplier is negative at small |p|; this is the source of the |q|² < x₊ pole. This is exactly 307 r1's tiering finding. Because the payload never says so, a reader takes the m = 0 "(exact)" positivity as following from M ≥ 0. It is in fact exact only for the function 1/D defined under a renormalisation hypothesis that breaks M ≥ 0.
  - **Required action:** Apply the snippet C1 below. Update the `\varphi` token pin from 5 to 6, regenerate, and re-cert.
- **M2. Severity: major. Location:** payload L21 and the new bib entry.
  - **Finding:** The exact criterion that every later step uses is attributed to `Bernstein1929`, whose section-level support was not read by anyone.
  - **Reason:** Rule 6: an unverified citation cannot carry the central criterion. A verifiable theorem-level source exists: Widder 1941, Ch. VI, Thm 21. Its hypotheses (f continuous on the interval; kernel f(x + y) of positive type for real test functions) match the use here. For complex f_q, the kernel is real and symmetric, so Re and Im decouple. Bounded at ∞ means no mass at t < 0.
  - **Required action:** Apply snippet C2. Replace the Bernstein1929 entry with Widder1941 (entry below). Run citecheck (expect NO-IDENTIFIER), confirm Thm 21 and its page by hand, and record this in the proposal. Update the generator's bib guards and citation list, regenerate, and re-cert.
- **m1. Severity: minor. Location:** proposal Tier 1 item 3 (not the payload).
  - **Finding:** The coefficient is written against (ω_q − λ)^{−3/2}. It is the coefficient of (τ_q − T)^{−3/2}.
  - **Reason:** Against (ω_q − λ) it is missing a factor (τ_q/ω_q)^{3/2}. D1 tests the correct δ.
  - **Required action:** Correct the proposal text. No payload change.
- **m2. Severity: minor. Location:** payload L32, the lattice clause.
  - **Finding:** "for the orders computed" may be read as governing only the second conjunct.
  - **Reason:** The monotonicity in d is also only computed, at N = 21/31/41 (and 23/29/37 off-default).
  - **Required action:** Apply snippet C3.
- **m3. Severity: minor. Location:** proposal Tier 2 item 7, F2 "teeth".
  - **Finding:** The closed-half-space Gram is PSD and singular (min eig −1e-16, size − N nulls). It is not indefinite.
  - **Reason:** The control shows only that the strict-PD predicate is sensitive to the null space. It is not where "307's indefiniteness lives": that indefiniteness was a first-order four-leg statement.
  - **Required action:** Reword the proposal record. Nothing is in the payload.
- **m4. Severity: minor. Location:** payload L2.
  - **Finding:** Items 217 and 219 restrict to components outside the connection sector; this paragraph does not.
  - **Required action:** Snippet C4. This is a consistency fix.

## Scope of what is established
- **Exact (DERIVED within the class):**
  - The per-q criterion: form ≥ 0 ⇔ ν_q ≥ 0, for continuous w_q bounded at ∞ (Widder, Thm 21).
  - The φ representation and its discontinuity.
  - For m > 0 and J₁(mτ_q) > 0: no first-order PSD for any ε, for any real local constant. The resummed one-loop rotation form fails for fixed q ≠ 0 and small ε.
  - For every m ≥ 0 and c > 0: no uniform C. The ratio grows like the distance.
  - For m = 0: the resummed one-loop two-point function is rotation-nonnegative per q for |q|² > x₊. This is under the stated hypothesis of a finite local c, which breaks M ≥ 0 at small |p|.
  - The lattice monotonicity holds only for the orders computed. No envelope is stated, and the payload has no decimals.
- **Hypothesis class** of the negative statements: constant block; two scalars; one loop (v only); chaos 1; c a finite local constant with C_v unregularised; Euclidean rotation positivity.
- **Not established:**
  - chaos ≥ 2; time-zero momenta; cubic connection bubble; a consistent regulator; q → 0 at m = 0;
  - positivity of the interacting measure; any interacting reconstruction; Bisognano–Wichmann beyond the Gaussian order.
  - Item 217's input (i) beyond the Gaussian order remains an input.
- **Problem A:** still OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL. No label change.
- **Derivation-first judgement:** This genuinely redirects h2. It shows that the first-order relative bound is an empty target (the threshold argument does not depend on the norm). It replaces that target with the resummed spectral criterion and gives a conditional positive result in the matrix-relevant massless case. It is not merely a no-go extended to a new class. The m > 0 part is a bounded obstruction in the class of the auxiliary mass. Not a breakthrough.
- **Open avenues, ranked:**
  1. m = 0 with a consistent finite-N regulator. This keeps M ≥ 0 and removes the x₊ pole: it relaxes hypothesis (c) and covers q → 0. This is the most promising.
  2. m = 0, chaos 2, resummed ladder kernel of the four-leg term on the strict slice. This relaxes (d).
  3. The cubic scalar–connection bubble at m = 0: does the nonplanar part keep a pure pole, with no signed continuum?
  4. Time-zero momenta (ϱ-odd data).
  5. Listed only: m > 0 with J₁ < 0. The auxiliary mass is not in the matrix action.

## Recommended disposition
Revise (r2). Apply C1–C4, swap the bib entry, regenerate (pins, bib guards), re-cert, and fix m1 and m3 in the proposal. Then r2 can ACCEPT if nothing else changes.

## Corrected snippet
No new physics is needed for any of these. C1 makes the existing hypothesis explicit.

**C1** (payload L16)

Replace:
```latex
With \(c\) taken as a finite local constant and absorbed with \(m^2\) into a constant \(\mu^2\ge0\), the two-point function
```
with:
```latex
Since \(\varphi(s)\) grows without bound as \(s\) tends to zero for every \(m\), this multiplier is nonnegative only for the infinite coincident value of the unregularised covariance.
With \(c\) instead taken as a finite local constant, under which the multiplier is negative at small \(\lvert p\rvert\), and absorbed with \(m^2\) into a constant \(\mu^2\ge0\), the two-point function
```

**C2** (payload L21)

Replace:
```latex
By Bernstein's theorem on exponentially convex functions~\cite{Bernstein1929}, a continuous
```
with:
```latex
By the representation theorem for continuous functions \(w\) on an interval with \(w(s+t)\) a kernel of positive type~\cite[Chapter~VI, Theorem~21]{Widder1941}, a continuous
```

Bib entry (replaces Bernstein1929; CRLF, appended as before):
```bibtex
@book{Widder1941,
  author    = {Widder, David Vernon},
  title     = {The {L}aplace Transform},
  publisher = {Princeton University Press},
  address   = {Princeton},
  year      = {1941}
}
```

**C3** (payload L32)

Replace:
```latex
this ratio increases with the distance and its largest value increases with \(N\) for the orders computed.
```
with:
```latex
for the orders computed this ratio increases with the distance and its largest value increases with \(N\).
```

**C4** (payload L2)

Replace:
```latex
take two real scalar components \(u\) and \(v\) there, both with
```
with:
```latex
take two real scalar components \(u\) and \(v\) there, outside the connection sector, both with
```

**Provisional ledger wording, for use at r2 ACCEPT:** "220 (308): strict time-zero-field class, chaos 1, one loop (v contraction), c a finite local constant (breaks M ≥ 0 at small |p|). First-order relative bound −G₁ ≤ CG₀ false for every m ≥ 0 (threshold; exact). m>0, J₁(mτ_q)>0: first-order form not PSD for any coupling; resummed two-point rotation form fails (physical-sheet zero off the axis; exact). m=0: resummed two-point rotation form nonnegative per q for |q|²>x₊ (exact under the finite-c hypothesis). Criterion: Widder 1941 Ch. VI Thm 21. A OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL, unchanged."

My review journal is at `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\308-a-slice-relative-bound\review-journal-r1.md`; it is the only file I wrote in the repository. My own check script is at `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk308.py`.
