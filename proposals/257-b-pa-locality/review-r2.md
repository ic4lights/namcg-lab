VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
I accept it. All five r1 findings are resolved: snippets (a)–(d) appear word for word, and F3 and F5 are fixed as asked. The r1 → r2 source diff contains only those six changes. The new double-of-half-space claim is correct, which I checked both symbolically and numerically at off-default settings. Every reproduction and certificate line matches the pack exactly.

## Source reading
- **Coverage: digest + targeted reads, with my r1 scan coverage carried forward.** In r1 I certified a 4-pass scan of fc20cb3a plus a delta attestation, reading the 4 hunks in full. The tree has not changed since, so that statement still holds:
  - live appH sha1 is 9cc220aa4c961c1c066ee8fdd0978850ecbeb43c, 1,441,707 B, which equals PRE;
  - bib sha1 is 79a2d7dcac7824fde02fadbddb06d0afc9c9e68c;
  - `git status` is the same as at r1.
  - This is not a literal full scan of every file.
- **Digest:** the dirty-tree state consists of items 252–256, which are accepted and awaiting the author's commit. I read the working-tree files directly.
- **Targeted reads this round:**
  - appH L3917 is the title of the paragraph that snippet (c) names. It appears there verbatim, after the anchor at L2806, so "below" is correct.
  - appH L3933 contains "a locality assumption analogous to the second hypothesis of the preceding paragraph, here for coefficients that jump across the slice" and "Terms of odd dimension, among them one of order \(\LUV\), are allowed by this argument and not computed".
  - appH L3739: the cited smooth-data sentence.
  - appH L3759: "the flat-cone statement is not established for them here".
- **Unreadable files:** none.
- **3(c):** not triggered. This is one added conditional paragraph; no definition, assumption, scope or status passage is edited.

## Claim under review
- **Claim:** unchanged from r1. Under H_loc and H_Λ, the LUV² term of the doubled-replica entropy for a smooth bounded D ⊂ Π is (A_G(∂D)/48π)Σ w tr𝕀 Λ². This replaces premise P_A of item 256.
- **Bounded finding:** if the proper-time limits depend on the Θ-magnitude, stationarity fails off the isotropic locus.
- **Changes in r2:**
  - the j=0 step is now stated geometrically: the double of a half-space is (ℝ⁴, G) via a piecewise-linear isometry;
  - H_loc is tied to the existing L3933 assumption;
  - the remaining changes are wording only.
- **Target:** Problem B. "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived." (appH L2203-2205, unchanged).

## Checks performed
- **r1 → r2 diff.**
  - `diff payload_src_r1.tex payload_src_r2.tex` and a difflib opcode list each show exactly 6 replace blocks: F2(c), F1(a), F1(b), F3, F5, F4(d). Nothing else changed.
  - Snippets (a)–(d) match my r1 text word for word; only line wrapping differs.
  - Re-running `make_src_r2.py` gives six "replaced exactly once" lines and src sha1 08661984…, 9,579 B.
- **verify_double_r2.py.**
  - Re-run output is identical to the saved `.out`: 8 PASS.
  - By hand: R_G e₂ = e₂ − 2n/n₂. So (M e₂)₂ = (−e₂ + 2n/n₂)₂ = 1 > 0, which means M preserves H₊. The pullback by P of a constant G is PGP, so Φ*G = MᵀGM = PGP on H₊. Φ fixes Π pointwise, so it commutes with the cyclic gluing across D and lifts to the branched covers.
- **My own off-default check** (`C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk257r2\dbl.py`):
  - random dense positive-definite G, with the normal index k cycled through 0–3;
  - isometry residual ≤ 1.3e-15, Π fixed exactly, side component = 1;
  - the tooth fires (|PGP−G| from 0.9 to 9.5);
  - control: a diagonal G gives PGP = G, so the tooth correctly does not fire.
- **F3.**
  - The FEM values −0.00786 and −0.00978 and the Bessel value −0.01080 are in the saved outputs.
  - "about −0.01 … near the value −0.0108 of the corresponding Bessel problem" now attributes the numbers correctly.
  - The quote-check r2 output is identical to the saved one: 14 OK, CTRL-FIRED, ALL PASS.
- **F5.** "and enter pointwise" is present, so the pointwise reading is now marked as a prescription.
- **Generator** `gen_payload_257_r2.py`: rc 0, output identical to `gen_output_r2.txt`. Guards CLEAN, all 23 kit controls and all 8 XCTRL fired.
- **Kit selftest:** SELFTEST PASS (23 controls).
- **Independent POST** (`…\scratchpad\gk257r2\post.py`):
  - anchor count 1, preceded by `ITIONAL.\r\n\r\n`;
  - INS 4a8784a47d7b2d2b26bcfbeaab72ce87189175ba, 9,686 B, 106 CRLF, 0 bare LF;
  - POST b06c801a20df0400a88c6faff418020fa58f65dc, 1,451,393 B, equal to `appH-spliced-r2.tex`;
  - payload = CRLF(src) + blank line;
  - ASCII only, `\rho` survives, 0 `\label`, exactly one closer.
- **Certificate** (out of repo, in my scratch directory): rc [0,0,0,0], 0 undefined, 0 multiply defined, Overfull 0 (max 0.000pt), 603 pages, probe found 1, diff-check control FIRED, CERT PASS. The live appH was unchanged afterwards.
- **Literature:** no change. The Solodukhin 2011 verification from r1 stands, and there is no new BibTeX entry.

## Findings
- **F1 (major, r1): resolved.**
  - Snippets (a) and (b) are applied.
  - The geometry is verified: the double is flat and isometric to (ℝ⁴, G(y)), and the only remaining jumps are in coefficients of dimension ≥ 1.
- **F2 (major, r1): resolved.**
  - Snippet (c) ties H_loc to the L3933 assumption, extended to closed ∂D. The paragraph it names exists, and "below" is correct.
  - F2 required only this pointer, not re-tiering L3739. Leaving L3739 to FU-1 is therefore correct.
  - S2 (L3739 states as a cited fact something Solodukhin only structures) remains a minor tier issue in existing prose. It does not block this package, and I surface it again as FU-1.
- **F3 (minor, r1): resolved.**
- **F4 (minor, r1): resolved.** Snippet (d) is applied verbatim.
- **F5 (minor, r1): resolved.**
- **F6 (style): no action**, as directed in r1.
- **S1 (FU-2): optional, not false.** S3 is addressed by snippet (c).
- **New findings: none.**

## Scope of what is established
Unchanged from review-r1, plus one new established identity. Briefly:

- **Established:**
  - the conjugation identity, unitarity and form-domain preservation, so heat traces agree on every cover;
  - G-volume per state = (2π)²ρ;
  - the Θ-magnitude variations and the two facts behind the rescaling counterexample;
  - **new:** the double of a constant-metric half-space is isometric to (ℝ⁴, G) by a piecewise-linear map that fixes Π. Its chart components with one normal index flip sign.
- **Conditional (PROGRAMME-CONDITIONAL), on H_loc (smooth-data structure plus the L3933 assumption for closed ∂D) and H_Λ (constant limits, or ρ-only limits at first order on δρ=0):**
  - the LUV² term equals the flat-cone coefficient times A_G(∂D);
  - there is no s^{-1/2} term for smooth data;
  - item 256's small-ball equivalence holds without P_A, also using ass:dictionary, ass:emergent-op and ass:lorentzian.
- **Bounded no-go (exact class):** Poisson limit, constant block, δρ=0, first order, LUV² term, with a limit that depends on the Θ-magnitude at fixed ρ and enters pointwise.
- **Open:**
  - equality with the ass:EE entropy;
  - a matrix-algebra bounded-region subsystem;
  - a proof of H_loc;
  - the electric centre, the limits and the coefficient (F-gated);
  - Moyal corrections, the odd order-LUV term, log and finite terms, Dirac fields, second order;
  - ass:EE itself.
- **Problem B:** OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL, unchanged. Not DERIVED. No label change. Not a milestone or a breakthrough.
- **Open relaxations, ranked (same as r1):**
  1. a cut-sector bounded-region subsystem of the matrix algebra, with LUV² entropy equal to this replica entropy;
  2. proper-time limits from the matrix cell count (ρ-only);
  3. a proof of H_loc for kinked or jumping doubled data, plus the s^{-1/2} coefficient and its small-ball variation;
  4. the state term and the one-loop balance;
  5. the covariant extension and second order;
  6. the Lorentzian reading and equality with ass:EE (E-gated).
- **Text follow-ups:** FU-1 (re-tier L3739) and FU-2 (optional).

## Recommended disposition
Integrate as-is.

**Integrator instructions:**
- **File:** `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex`.
- **PRE:** sha1 9cc220aa4c961c1c066ee8fdd0978850ecbeb43c, 1,441,707 B. Re-hash before splicing; if it differs, stop.
- **Payload:** `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\257-b-pa-locality\payload_r2_crlf.tex`, sha1 4a8784a47d7b2d2b26bcfbeaab72ce87189175ba, 9,686 B, 106 CRLF, 0 bare LF.
- **Anchor:** the unique line `\paragraph{The interface-deformed cone operator (model classification; not closure).}` (PRE L2806, count 1).
- **Splice:** `pre[:i] + payload + pre[i:]`, inserted immediately before the anchor, with no other change.
- **Expected POST:** sha1 b06c801a20df0400a88c6faff418020fa58f65dc, 1,451,393 B, equal to `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\257-b-pa-locality\appH-spliced-r2.tex`. The anchor should then sit at L2912 and the payload at L2806-2911.
- **After splicing:** run `python scripts/build_check.py`. Do not edit the bib.

## Corrected snippet
None required.
