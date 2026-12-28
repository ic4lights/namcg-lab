"""308 r2: build proposal-r2.md from proposal-r1.md by explicit replace-once edits (each asserted count 1)."""
s = open('proposal-r1.md', encoding='utf-8').read()


def rep(old, new):
    global s
    assert s.count(old) == 1, ('count', s.count(old), old[:80])
    s = s.replace(old, new, 1)


rep('# Proposal 308-a-slice-relative-bound, round 1 (proposed ordinal 220)',
    '# Proposal 308-a-slice-relative-bound, round 2 (proposed ordinal 220)')

RESP = r'''
### Response to review r1 (AWRR; M1, M2, m1-m4)

| Finding | Action in r2 | Where |
|---|---|---|
| **M1** finite c vs M >= 0 | Snippet C1 applied verbatim. The payload now says that the multiplier 2c - 2C_v(Theta p) is nonnegative only for the infinite coincident value of the unregularised covariance, and that the finite-local-c hypothesis makes it negative at small \|p\|. The `\varphi` pin goes 5 -> 6. A required-phrase guard "infinite coincident value" was added with a positive control. The proposal text of section (2) that said "2c - 2C_v(Theta p) >= 0 because C_v(Theta p) <= C_v(0)" was corrected to state that this holds only with c = C_v(0) = infinity. | payload L16-17; Research (2); Tier 1 item 2; Claim 6 |
| **M2** Bernstein1929 unverified | Snippet C2 applied verbatim. Bernstein1929 was replaced by Widder1941 (`widder.bib`, CRLF, appended). citecheck gives `NO-IDENTIFIER` (expected). I read Theorem 21 myself in the archive.org OCR `dli.ernet.206074`: see "Widder 1941: what I confirmed" below. The generator has new bib guards and citation list, a forbidden-phrase guard for `Bernstein1929` (plus `Bernstein` and `exponentially convex`), and a kit cite-key control. | payload L22; bib; generator |
| **m1** coefficient variable | Corrected. The coefficient (pi/2) m J_1(m tau_q) / (4 theta_1^4 tau_q^2 sqrt(2 tau_q)) multiplies (tau_q - T)^{-3/2}. Against (omega_q - lambda)^{-3/2} it carries the extra factor (tau_q/omega_q)^{3/2}, because delta = tau_q - T = (omega_q/tau_q)(omega_q - lambda) + O((omega_q - lambda)^2). `check_m1_r2.py` checks delta/(omega_q - lambda) -> omega_q/tau_q at 4 parameter sets, and rejects the r1 wording whenever q != 0. The payload is unaffected: it says "a positive multiple". | Tier 1 item 3 |
| **m2** lattice clause scope | Snippet C3 applied verbatim. The required phrase in the own guard was updated to the C3 sentence. | payload L33 |
| **m3** F2 teeth | Reworded. On closed-half-space data the Gaussian Gram is PSD and singular: min eig about -1e-16, and size - N null eigenvalues by the rank bound. It is not indefinite. The control shows only that the strict-PD predicate is sensitive to the null space. It is not where 307's indefiniteness lives: that was a first-order four-leg statement. | Tier 2 item 7; teeth summary |
| **m4** connection sector | Snippet C4 applied verbatim. | payload L2 |

**Errors found in C1-C4.** None in the mathematics. One point about the precision of the C2 locator, recorded rather than changed, because the dispatch required C1-C4 verbatim:
- Widder's Theorem 21 as *stated* assumes that f is **analytic** on (a, b).
- The payload, following C2, says "continuous". The continuous version is Widder's own remark at the end of the proof (p. 275): "it would be sufficient to assume that f(x) is continuous ... this with the fact that f(x + y) is of positive type would insure the analyticity of f(x)". Widder proves this there only by reference, to Boas and Widder [1940b] and Boas [1941].
- So the locator "Chapter VI, Theorem 21" covers the analytic statement, and the continuity relaxation sits in the remark that closes the same §21.
- If the gatekeeper wants the locator to be exact, the one-token change is `\cite[Chapter~VI, Theorem~21 and the closing remark of \S21]{Widder1941}`. It adds no `\varphi` and no other pinned token. I did not make this change, to keep C2 verbatim.
- Direction actually used. Only "positive type plus continuous => representation" (the negative results, by contraposition) needs the relaxation. The positive m = 0 result uses only the elementary direction (representation => positive type, Widder's necessity proof on pp. 273-274), which needs no analyticity hypothesis because w_q there is an explicit positive sum of K_0's.

### Widder 1941: what I confirmed (by hand, against the scan)

- **Source.** archive.org item `dli.ernet.206074`. Metadata title: "The Laplace Transform". The OCR text `206074-The Laplace Transform_djvu.txt` (630976 B) was downloaded to the session scratchpad, outside the repository. The title page reads "Princeton Mathematical Series ... 6. The Laplace Transform by David Vernon Widder".
- **Table of contents.** Chapter VI (the bilateral Laplace transform): "20. Kernels of positive type ... 270"; "21. Necessary and sufficient conditions for representation ... 272".
- **Definition 20** (p. 270). A real k(x, y), continuous in the square a <= x, y <= b, is of positive type if ∬ k(x, y) φ(x) φ(y) dx dy >= 0 for every real continuous φ.
- **Theorem 20** (p. 271, Mercer). Positive type is equivalent to positivity of the finite quadratic forms.
- **Theorem 21** (statement on **p. 273**, running head "§21 CONDITIONS FOR REPRESENTATION 273"): "A necessary and sufficient condition that the function f(x) can be represented in the form (3) f(x) = ∫_{-∞}^{∞} e^{-xt} dα(t), where α(t) is non-decreasing and the integral converges for a < x < b, is that f(x) should be analytic there and that the kernel f(x + y) should be of positive type in the square (a < 2x < b, a < 2y < b)."
  - The integrand of (3) is lost in the OCR. That it is the bilateral e^{-xt} dα(t) is confirmed by the running head "BILATERAL LAPLACE TRANSFORM" on p. 274 and by the necessity proof there, which uses ∫_{-∞}^{∞} e^{-(x+y)t} dα(t).
  - Necessity is proved on pp. 273-274 and sufficiency on pp. 274-275, via Theorem 20 and Corollary 19c.
- **Remark** (p. 275, end of §21): continuity of f suffices in place of analyticity (quoted above).
- **Application to the payload.**
  - Take (a, b) = (0, ∞) and x = s, y = t, the distances to the edge. Then the square condition is s, t > 0, and the kernel is w_q(s + t).
  - w_q is real and even in (p_1, p_2), so the kernel is real symmetric. For complex f_q the form splits into the forms of Re f_q and Im f_q, so Widder's real test functions suffice.
  - If α charged (-∞, 0), then w_q(r) >= e^{δr} α((-∞, -δ]) → ∞ for some δ > 0. Boundedness at infinity therefore puts ν_q on [0, ∞).
- **What I could not verify:** the Boas-Widder [1940b] and Boas [1941] papers behind the continuity remark (not fetched). That remark is Widder's own statement, at the page given.
'''
rep('### Tier 1: exact (derivations; scripts check the inputs and the signs)',
    RESP.strip('\n') + '\n\n### Tier 1: exact (derivations; scripts check the inputs and the signs)')

rep('1. **Criterion (Bernstein).**', '1. **Criterion (Widder 1941, Ch. VI, Thm 21, p. 273; continuity: remark on p. 275).**')
rep("   - By Bernstein's theorem on exponentially convex functions, this form is nonnegative for all f_q iff w_q = ∫e^{−λr} dν_q with ν_q ≥ 0 (for continuous w_q bounded at ∞, ν_q lives on [0, ∞)).",
    "   - By the representation theorem for kernels w(s+t) of positive type (Widder 1941, Ch. VI, Thm 21), this form is nonnegative for all f_q iff w_q = ∫e^{−λr} dν_q with ν_q ≥ 0 (for continuous w_q bounded at ∞, ν_q lives on [0, ∞)).")
rep('   - M = E[ad_v²] has multiplier 2c − 2C_v(Θp), with c = C_v(0).',
    '   - M = E[ad_v²] has multiplier 2c − 2C_v(Θp), with c = C_v(0). Since φ(s) ~ 1/s as s → 0 for every m, this is ≥ 0 only for the infinite coincident value of the unregularised covariance. With c a finite local constant (the hypothesis of items 3-6) the multiplier is negative at small |p| (review M1).')
rep('   - As λ → ω_q⁻, the integral diverges like (ω_q − λ)^{−3/2}·(π/2)·mJ₁(mτ_q)/(4θ₁⁴τ_q²√(2τ_q)).',
    '   - As λ → ω_q⁻, the integral diverges like (τ_q − T)^{−3/2}·(π/2)·mJ₁(mτ_q)/(4θ₁⁴τ_q²√(2τ_q)). Against (ω_q − λ)^{−3/2} the coefficient carries the extra factor (τ_q/ω_q)^{3/2}, since τ_q − T = (ω_q/τ_q)(ω_q − λ)(1 + o(1)) (review m1; `check_m1_r2.py`).')
rep('   - Since ν₀ = 0 there: if J₁(mτ_q) > 0, then G₀ + εG₁ is not PSD for **any** ε > 0, whatever the real local constant (Bernstein plus Laplace uniqueness on the open window).',
    '   - Since ν₀ = 0 there: if J₁(mτ_q) > 0, then G₀ + εG₁ is not PSD for **any** ε > 0, whatever the real local constant (Widder Thm 21 plus Laplace uniqueness on the open window).')
rep("   - On closed-half-space data (x¹ ≥ a, all x²) the same predicate **fails**, with at least size − N null eigenvalues (Markov: rank ≤ N). This is the required teeth: the closed half-space is the class where 307's indefiniteness lives.",
    "   - On closed-half-space data (x¹ ≥ a, all x²) the Gram is **PSD and singular**, not indefinite: min eig about −1e-16 (round-off), with size − N null eigenvalues (Markov: rank ≤ N). The strict-PD predicate therefore fails there. This control shows only that the predicate is sensitive to the null space. It is not where 307's indefiniteness lives, which was a first-order four-leg statement (review m3).")
rep("### (1) The slice form and the Bernstein criterion", "### (1) The slice form and the positive-type criterion (Widder 1941)")
rep("- **Bernstein** (exponentially convex functions): a continuous w on (0, ∞) with PSD kernel w(s+t) is ∫_ℝ e^{−λr}dν, ν ≥ 0. Boundedness at ∞ restricts ν to [0, ∞).",
    "- **Widder 1941, Ch. VI, Thm 21 (p. 273)** with the continuity remark (p. 275): a continuous w on (0, ∞) with kernel w(s+t) of positive type is ∫_ℝ e^{−λr}dα(λ), α non-decreasing. Boundedness at ∞ restricts the measure to [0, ∞). The kernel is real symmetric, so complex data reduce to real data.")
rep("- The multiplier 2c − 2C_v(Θp) ≥ 0 because C_v(Θp) ≤ C_v(0). This is 307's tadpole statement, re-derived here and not copied.",
    "- The multiplier 2c − 2C_v(Θp) ≥ 0 holds only with c = C_v(0) = ∞ (the unregularised coincident value): C_v(Θp) ∝ φ(|p|²) ~ 1/|p|² is unbounded as p → 0. With c finite, as in items 3–6, the multiplier is negative at small |p|, so M ≥ 0 is broken there. This is 307 r1's tiering finding; review M1 corrected the r1 text \"≥ 0 because C_v(Θp) ≤ C_v(0)\", which is true only for c = ∞. The payload now says this explicitly (C1).")
rep("- **Divergence.** Put δ = τ_q − T. Then ∫ dτ/((τ_q − τ)²√(T − τ)) ≈ δ^{−3/2}∫₀^∞ du/((1 + u)²√u) = (π/2)δ^{−3/2}. Check D1 gives ratio 1.0 at δ = 10⁻⁴ on 5 parameter sets.",
    "- **Divergence.** Put δ = τ_q − T. Then ∫ dτ/((τ_q − τ)²√(T − τ)) ≈ δ^{−3/2}∫₀^∞ du/((1 + u)²√u) = (π/2)δ^{−3/2}. Check D1 gives ratio 1.0 at δ = 10⁻⁴ on 5 parameter sets. The natural variable is δ, not ω_q − λ: δ/(ω_q − λ) → ω_q/τ_q (`check_m1_r2.py`).")
rep("- **Bernstein, Acta Math. 52 (1929) 1–66, DOI 10.1007/BF02592679.** The record was verified by `citecheck.py`. That exponential convexity and its Laplace representation originate there (§15) is attested only by secondary sources found by search: arXiv:1604.07909, 1505.00084 and 1502.04201, abstracts and search snippets. **The section-level support is not independently verified.** The statement used is standard (also in Widder, *The Laplace Transform*, 1941, Ch. VI), which is likewise not independently verified here.",
    "- **Widder, *The Laplace Transform*, Princeton University Press, 1941** (Princeton Mathematical Series 6), Ch. VI §§20–21. Theorem 21 is on p. 273 and the continuity remark on p. 275. Both were confirmed by hand against the archive.org scan `dli.ernet.206074` (details under \"Widder 1941: what I confirmed\"). citecheck gives `NO-IDENTIFIER` (no DOI or arXiv ID exists for this book), so the record is not machine-verified. The theorem-level support is verified by reading.\n- **Bernstein1929 (r1) is withdrawn.** Its section-level support was never read, and the gatekeeper found that the Encyclopedia of Mathematics lists the paper as Acta Math. 52 (1928).")
rep("| 1 | Bernstein criterion for the slice form at fixed q | established (cited theorem; reduction exact) |",
    "| 1 | Positive-type criterion for the slice form at fixed q (Widder Thm 21, p. 273; continuity remark p. 275) | established (cited theorem read at page level; reduction exact) |")
rep("| 6 | Resummed, m = 0: two positive poles; nonnegative for \\|q\\|² > x₊; IR pole for \\|q\\|² < x₊ | established (exact; E3/E4) |",
    "| 6 | Resummed, m = 0: two positive poles; nonnegative for \\|q\\|² > x₊; IR pole for \\|q\\|² < x₊ | established (exact; E3/E4) under the finite-c hypothesis, which breaks M ≥ 0 at small \\|p\\| (conditional on that hypothesis) |\n| 6a | M ≥ 0 only for the infinite coincident value; finite c makes the multiplier negative at small \\|p\\| | established (φ ~ 1/s) |")
rep("| 7 | Lattice: strict-slice Gaussian Gram PD; closed-half-space Gram singular | established within the regularisation (F1/F2) |",
    "| 7 | Lattice: strict-slice Gaussian Gram PD; closed-half-space Gram PSD and singular (not indefinite) | established within the regularisation (F1/F2) |")
rep("- **Payload:** `payload_appH_r1.crlf.tex`, generated from `payload_src_appH_r1.tex`.",
    "- **Payload:** `payload_appH_r2.crlf.tex`, generated from `payload_src_appH_r2.tex`. That source is `payload_src_appH_r1.tex` with review snippets C1–C4 applied verbatim by `build_src_r2.py`; each anchor occurs exactly once. The full r1 → r2 diff is in `diff_r1_r2.txt`.")
src2 = open('payload_src_appH_r2.tex', encoding='utf-8').read()
i = s.index('```latex\n\\paragraph{Rotation positivity')
j = s.index('```\n', i + 10)
s = s[:i] + '```latex\n' + src2 + s[j:]
OLD_BIB = ("**File `bib/namcg.bib`** (for the integrator; appended at the end with a CRLF separator, as in `namcg-spliced-r1.bib`):\n\n"
           "```bibtex\n@article{Bernstein1929,\n  author  = {Bernstein, Serge},\n  title   = {Sur les fonctions absolument monotones},\n"
           "  journal = {Acta Mathematica},\n  volume  = {52},\n  pages   = {1--66},\n  year    = {1929},\n  doi     = {10.1007/BF02592679}\n}\n```\n\n"
           "`python scripts/citecheck.py proposals/308-a-slice-relative-bound/bernstein.bib Bernstein1929` → `Bernstein1929                VERIFIED       doi ok`. "
           "This means only that the record exists and matches. The support for the specific theorem is as stated under Literature.")
NEW_BIB = ("**File `bib/namcg.bib`** (for the integrator). Append at the end with a CRLF separator, as in `namcg-spliced-r2.bib`. "
           "This replaces r1's Bernstein1929, which is **not** to be added.\n\n"
           "```bibtex\n@book{Widder1941,\n  author    = {Widder, David Vernon},\n  title     = {The {L}aplace Transform},\n"
           "  publisher = {Princeton University Press},\n  address   = {Princeton},\n  year      = {1941}\n}\n```\n\n"
           "`python scripts/citecheck.py proposals/308-a-slice-relative-bound/widder.bib Widder1941` → `Widder1941                   NO-IDENTIFIER  not independently verified`. "
           "This is expected: the book has no DOI or arXiv ID. The theorem-level support was confirmed by reading the scan "
           "(Ch. VI, Theorem 21, p. 273; continuity remark p. 275).")
rep(OLD_BIB, NEW_BIB)
rep("- New `\\cite{Bernstein1929}` (new bib entry).",
    "- New `\\cite[Chapter~VI, Theorem~21]{Widder1941}` (new bib entry; key absent from bib PRE, asserted by the generator).")
rep('''**Proposed ledger wording:** "220 (308): strict time-zero-field class, chaos 1, one loop (v contraction), c a finite local constant. First-order relative bound −G₁ ≤ CG₀ false for every m ≥ 0 (threshold; exact). m>0, J₁(mτ_q)>0: first-order form not PSD for any coupling; resummed two-point rotation form fails (physical-sheet pole; exact). m=0: resummed two-point rotation positive for |q|²>x₊ (exact). New bib Bernstein1929. A OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL, unchanged."''',
    '''**Proposed ledger wording** (the gatekeeper's provisional text, adopted unchanged): "220 (308): strict time-zero-field class, chaos 1, one loop (v contraction), c a finite local constant (breaks M ≥ 0 at small |p|). First-order relative bound −G₁ ≤ CG₀ false for every m ≥ 0 (threshold; exact). m>0, J₁(mτ_q)>0: first-order form not PSD for any coupling; resummed two-point rotation form fails (physical-sheet zero off the axis; exact). m=0: resummed two-point rotation form nonnegative per q for |q|²>x₊ (exact under the finite-c hypothesis). Criterion: Widder 1941 Ch. VI Thm 21. A OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL, unchanged."''')
i = s.index('| `make_payload_r1.py` |')
j = s.index('| `notes.md` |')
s = s[:i] + '''| `make_payload_r1.py` / `.out` | `7123bd3d…` / `0b6b89e8…` | r1 generator (kept for audit; superseded) |
| `build_src_r2.py` / `.out` | `e57ac505b356354f6b068c4cbe00fed6665129e4` / `e9594f3f12cecf0023284fb6f28f44e37d38aea5` | applies C1–C4 verbatim to the r1 source (each anchor count 1); writes `widder.bib` |
| `payload_src_appH_r2.tex` | `8892a3c2194554f4a1ffc776617f4e95e02910f4` (8013 B) | LF source |
| `widder.bib` | `cd9531e49d032d4ed93621fa241e5e96e789e84d` (191 B) | bib entry (LF; the generator converts to CRLF) |
| `citecheck_r2.out` | `3292d8846ffb279dc1a168676b53ebfe9cef4d0d` | `Widder1941 NO-IDENTIFIER not independently verified` |
| `make_payload_r2.py` | `80428f5eeb3fc0e706450bc4c63276cdca9e663a` | r1 guards + r2 guards (PRE pins for appH and bib, Widder bib guards, citation set, kit cite-key control, required phrase, forbidden Bernstein, `\\varphi` = 6) |
| `make_payload_r2.out` | `031e5cfac0bb7e0a2012c2deb2e7ae3faceec2fa` | rc 0; 58 CTRL-FIRED/BCTRL-FIRED lines, 0 DEAD |
| `payload_appH_r2.crlf.tex` | `7e8973bc1e320f44139f9354c77995f78c5f2d9a` (8065 B) | INS |
| `appH-microscopic-proofs-spliced-r2.tex` | `9da0a0e4054020d54807be68807a2a1811b335aa` (1754841 B) | POST |
| `namcg-spliced-r2.bib` | `6a035774a5b604ba35f4a6c2404a026abdbab0d7` (46513 B) | BIB POST |
| `cert-r2.log` | `75a4ab51e590b1a0137a4aa045b98c448a70a289` | CERT PASS |
| `check_m1_r2.py` / `.out` | `fd3a4b88b9a604506ddf5ac6c92becfb3f7d4a6d` / `f5b3bcb849b1dcfe30191475e180b0484dce38fa` | m1: δ/(ω_q − λ) → ω_q/τ_q; r1 wording rejected for q ≠ 0 |
| `diff_r1_r2.txt` | `917a409907779551a6592fd53d466b0404e4cc4c` | r1 → r2 diff of the payload source, bib entry and generator |
| `mk_proposal_r2.py` | n/a | builds this file from proposal-r1.md by replace-once edits |
| r1 artefacts (`payload_*_r1*`, `*-spliced-r1.*`, `bernstein.bib`, `cert-r1.log`) | unchanged | kept for audit; superseded |
''' + s[j:]
rep("- **F2: the positive-definiteness predicate that passes on the strict slice FAILS on closed-half-space data, which is where 307's indefiniteness lives, with ≥ size − N null eigenvalues.**",
    "- **F2:** the strict positive-definiteness predicate that passes on the strict slice fails on closed-half-space data. The Gram there is PSD and singular (min eig about −1e-16, size − N null eigenvalues), not indefinite. The control shows the predicate's sensitivity to the null space only (review m3).")
rep("python proposals/308-a-slice-relative-bound/make_payload_r1.py          # expect rc 0, lines below\npython scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/308-a-slice-relative-bound/appH-microscopic-proofs-spliced-r1.tex bib/namcg.bib=proposals/308-a-slice-relative-bound/namcg-spliced-r1.bib --probe \"Rotation positivity of the one-loop two-point function\"",
    "python proposals/308-a-slice-relative-bound/build_src_r2.py             # expect C1..C4 applied (anchor count 1); src sha1 8892a3c2...\npython -u proposals/308-a-slice-relative-bound/make_payload_r2.py       # expect rc 0, lines below\npython -u proposals/308-a-slice-relative-bound/check_m1_r2.py           # expect ALL PASS\npython scripts/citecheck.py proposals/308-a-slice-relative-bound/widder.bib Widder1941   # expect NO-IDENTIFIER\npython scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/308-a-slice-relative-bound/appH-microscopic-proofs-spliced-r2.tex bib/namcg.bib=proposals/308-a-slice-relative-bound/namcg-spliced-r2.bib --probe \"Rotation positivity of the one-loop two-point function\"")
i = s.index('- **Generator lines:**')
j = s.index('## Decisions Taken')
s = s[:i] + '''- **Generator lines (r2):**
  - `PRE re-hash: OK (decfa75a5483b5e92ddf2d13548afbfe735cafbd / 1746776)`; `full anchor occurrences in PRE: 1`; `anchor is the first paragraph after the item-219 paragraph: OK`
  - `BIB PRE re-hash: OK (44e884dbf55a1a2322a301abf0f654522bcb2c05 / 46313)`
  - `bib guards: CLEAN` + 6 `BCTRL-FIRED`; `bib append: PRE prefix intact, appended = CRLF + entry, no Bernstein1929: OK`
  - `BIB PRE sha1 44e884dbf55a1a2322a301abf0f654522bcb2c05 46313 B; ENTRY 198 B; BIB POST sha1 6a035774a5b604ba35f4a6c2404a026abdbab0d7 46513 B` (46513 − 46313 = 200 = 2 + 198)
  - `payload guards: CLEAN` + 24 kit `CTRL-FIRED`
  - `citations in payload: Widder1941 only, once, with [Chapter~VI, Theorem~21] (new bib entry)`; `CTRL-FIRED citation-set (Widder1941 -> Bernstein1929)`; `CTRL-FIRED kit cite-key rejects Bernstein1929 (not in bib PRE + Widder1941)`
  - escape survival CLEAN + 4 CTRL-FIRED; no-label-wording CLEAN + CTRL
  - `guard required-phrase infinite coincident value: CLEAN` + `CTRL-FIRED required-phrase infinite coincident value`
  - `guard forbidden-phrase Bernstein1929: CLEAN` + `CTRL-FIRED forbidden-phrase Bernstein1929`
  - `guard scope-content: CLEAN (15 required, 12 forbidden)` + `CTRL-FIRED scope-content required x15` / `forbidden x12`; no-decimal-numbers CLEAN + CTRL
  - `refs: ['ass:dictionary']`; `no new labels: OK`
  - `PRE   sha1 decfa75a5483b5e92ddf2d13548afbfe735cafbd  1746776 B`
  - `INS   sha1 7e8973bc1e320f44139f9354c77995f78c5f2d9a  8065 B  CRLF=51`
  - `POST  sha1 9da0a0e4054020d54807be68807a2a1811b335aa  1754841 B` (POST − PRE = 8065 = |INS|)
  - `anchor PRE line 3195, POST line 3246`; payload POST lines 3195–3245
  - `POST recomputed by slicing: sha1 9da0a0e4054020d54807be68807a2a1811b335aa  1754841 B  equal=True`
  - token pins {θ₁ 11, θ₂ 4, Θ 6, ε 9, **φ 6**, τ_q 10, ω_q 11, J_1 9}, each ±1 rejected (16 CTRL-FIRED); 0 DEAD
- **CERT (r2, out of repo):**
  - `9da0a0e4054020d54807be68807a2a1811b335aa chapters/appH-microscopic-proofs.tex (1754841 B)`; `6a035774a5b604ba35f4a6c2404a026abdbab0d7 bib/namcg.bib (46513 B)`
  - `sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]`
  - `undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0`; `bibtex Warning--: 0`
  - `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`
  - `Output written: 696 pages, 4844596 bytes`; `probe ...: 1`
  - `control (trailing space injected): git diff --check rc=2 -> FIRED`; `scratch trees removed: True`; `CERT PASS`
- **Re-runs this round:** `verify_308.py` (unchanged, sha1 77af9787…) gives CTRL fired 11/11, ALL PASS (29/29). `payload_kit.py selftest` gives SELFTEST PASS (23 positive controls).

''' + s[j:]
rep("6. **New citation (Bernstein1929)** rather than an uncited theorem name. The record is verified; section-level support is not independently verified.",
    "6. **Citation: Widder1941, Ch. VI, Thm 21** (review M2), replacing Bernstein1929. The theorem was read at page level (p. 273; continuity remark p. 275). C2 was kept verbatim as dispatched; the exact-locator alternative (\"Theorem~21 and the closing remark of \\S21\") is offered to the gatekeeper. Rejected: keeping Bernstein1929 (support unread, year discrepancy 1928/1929), and citing without a locator (less checkable).")
rep("7. **No decimal numbers in the payload** (lesson from 307). The lattice statement is monotonicity \"for the orders computed\", and values stay in the proposal.",
    "7. **No decimal numbers in the payload** (lesson from 307). The lattice statement is monotonicity \"for the orders computed\", and values stay in the proposal.\n8. **M1 handled by stating the hypothesis, not by changing the class.** The finite-c hypothesis stays, because it is the class in which the negative statements are exact and the m = 0 positive statement is computed. The payload now says that it breaks M ≥ 0 at small |p|. Repairing this is open avenue 1 (a consistent finite-N regulator, which keeps M ≥ 0); that route favours the matrix-derived case.")
rep("- **Check the Bernstein usage.** It is used only as \"PSD ⇒ Laplace representation with ν ≥ 0\". In the resummed argument, the analyticity of the transform also needs ∫dν/λ² < ∞; this follows from W(0) < ∞ at q ≠ 0.",
    "- **Check the Widder usage.** The negative results use \"positive type + continuous ⇒ representation with α non-decreasing\", which is Thm 21 together with the continuity remark on p. 275. The m = 0 positive result uses only the elementary converse. In the resummed argument, the analyticity of the transform also needs ∫dν/λ² < ∞, which follows from W(0) < ∞ at q ≠ 0. Decide whether the C2 locator should name the closing remark of §21 (one-token change, no pin affected).\n- **M1 sentence.** Check that the payload no longer lets a reader infer the m = 0 positivity from M ≥ 0: C1 states that finite c makes the multiplier negative at small |p|.")
rep("- **Scope of the m = 0 statement.** It is conditional on |q|² > x₊ and on c being a finite local constant. It does not cover q → 0.",
    "- **Scope of the m = 0 statement.** It is conditional on |q|² > x₊ and on c being a finite local constant, which breaks M ≥ 0 at small |p|. It does not cover q → 0.")
open('proposal-r2.md', 'w', encoding='utf-8', newline='\n').write(s)
print('written', len(s.encode()))
