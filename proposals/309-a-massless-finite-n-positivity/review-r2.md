VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
I recommend accepting r2. It applies the three corrected snippets from review-r1 word for word and changes nothing else in the payload. I re-derived the anisotropic correction (M1), and the H3 tooth fires where it should. Every hash, splice, generator output, verify output and the compile certificate matches the pack.

## Source reading
- **Mode:** digest plus targeted reads. This is not a full scan, and none is required: this is not a 5th item or a milestone, and no definition, assumption, scope or status passage changes. The modified `chapters/` files are the expected uncommitted integrations.
- **Pins re-hashed directly:**
  - appH: `bbe1824ddc10b4cbc24a05b9b845af2fa997821b` / 1754872 (= PRE), at the start and again after the certificate.
  - bib: `6a035774a5b604ba35f4a6c2404a026abdbab0d7` / 46513, unchanged.
- **Read:** review-r1.md in full; proposal-r2.md (the round-2 table, the fork list including H7, the ranked avenues, the claim table and the proposed ledger wording); diff_r1_r2.txt in full; my own diff of `payload_src_appH_r1.tex` against `_r2.tex`. The appH, ch17 and ch03 passages read in r1 are unchanged, since appH equals PRE.
- **Unreadable files:** none.

## Claim under review
- **Claim.** Same as r1: item 220's avenue (1), the m = 0 case on the odd-N clock-and-shift torus.
  - Exact: M_N = (2g²/N²)(G_N(0) − G_N(p)) ≥ 0, so the x₊ pole is absent. Also exact: the sum rule, Gaussian-order positivity, the interlacing lemma and the heat-kernel no-go.
  - Numerical, on the computed families: positivity at q ≠ 0, and negativity at q = 0 on some families with N ≥ 19.
  - Asymptotic, under H4: the planar part dominates and the limit is a contact term.
  - Only wording changes in r2.
- **Original target.** Problem A, `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.` This package works on route (b), sub-problem 2: item 217's input (i) beyond the Gaussian order.
- **Critical-path set:** A, B, C, D1, E, F, G-derived, N. No discrepancy.

## Checks performed
1. **PRE re-hash.** `bbe1824d…` / 1754872, before and after. ✓
2. **Snippets and payload diff.**
   - My `diff` of the r1 and r2 payload sources shows exactly three changed passages (source lines 31, 35 and 36). Each matches review-r1's corrected snippets 1–3 byte for byte. Nothing else changed.
   - The proposal's latex block is byte-identical to `payload_src_appH_r2.tex` (sha1 `424b7c2c…`).
   - The CRLF payload equals the LF source plus the trailing blank line.
   - The `\kappa` count in the payload is 16, and the pin was updated to match.
3. **m3 and the ranking.**
   - The fork-list entry (H7) is stated correctly, including the cases where the negativity persists (N = 31 with 4 sites dropped; small cuts at N = 23, 25 and 31). It is labelled an observation, and both the q = 0 headline and claim 5b no longer compare the failure to item 220's x₊ window.
   - The ranked avenues follow review-r1's order (H1, H2, H4, H3, H7, then the listed-only item).
   - The proposed ledger sentence "disappears for data supported away from the antipodal line" slightly over-compresses the evidence, because the negativity persisted for small cuts. I give corrected wording below. This touches the ledger only, not the manuscript, so it does not block acceptance.
4. **The new H3 section of the verify script.**
   - Hand re-derivation: substituting u_μ = v_μ/√κ_μ in the continuum Fourier integral of 1/(4π²Σκ_μu_μ²) gives the Jacobian 1/(κ₁₂κ₃₄). With the 4D transform 4π²/|k|², the result is G/N⁴ → 1/(4π²κ₁₂κ₃₄Σ_μ p_μ²/κ_μ). At κ = (2,2) this predicts bare/R1 = 1/2, which the script output shows exactly. ✓
   - Default run: 48/48 PASS, CTRL 10/10.
     - At κ = (1, 0.5) the general-form ratios are 1.047–1.068 and the bare-form ratios 1.89–2.14. The tooth fires (maximum deviation 1.135).
     - At κ = (2, 2) the general form gives 1.0000 and the bare form 0.5000; the tooth fires.
   - Off-default run: 40/40 PASS, CTRL 8/8. At κ = (0.7, 1.9) and (1.3, 0.5) the tooth fires (0.504 and 1.175).
   - Both outputs are identical to `verify_309_r2.out` and `verify_309_offdef_r2.out` up to line endings.
   - Script hashes: `verify_309.py` = `2ef62b4b…`; `verify_309_r1.py` = `3d4aa83e…`, which equals the r1 pin, so the r1 script was kept unchanged.
5. **Generator and kit selftest.**
   - `make_payload_r2.py` (`89030a08…`): output identical to `make_payload_r2.out`, 49 CTRL-FIRED, no DEAD control. The new required-phrase guard and the forbidden old phrasings both have controls that fire.
   - `payload_kit.py selftest`: PASS (23 controls).
6. **Independent splice** at the full anchor, which occurs once in PRE. It is preceded by item 220's closer "…does not close Problem~A.\r\n\r\n".
   - INS `7550aaa5affb41604803877af1c8e5eaac68c60f` / 8602 bytes; 41 CRLF, no bare LF, ASCII only.
   - POST `cce7586ee4d57aabb47937097453e931017d7786` / 1763474 bytes, equal to `appH-microscopic-proofs-spliced-r2.tex`. ✓
7. **Certificate.**
   - rc [0,0,0,0]; 0 undefined references or citations; 0 multiply defined; 0 bibtex warnings.
   - Overfull hbox: 0 (maximum 0 pt). 698 pages.
   - `git diff --check` is clean, and its control fires. CERT PASS.
   - appH and bib re-hash to PRE afterwards.

The mathematics outside the three changed passages is the same as r1, which I re-derived in review-r1 (sections a–e). It is not repeated here.

## Findings
**Earlier findings:**
- **M1 (major): closed.** The sentence is now restricted to κ₁₂ = κ₃₄ = 1, which is the regime where the 1/(4π²|p|²) form holds, and the general form is now tested by H3 with a tooth.
- **m1 (minor): closed.** The interlacing sentence now covers the interval to the right of the largest pole and gives the degree count.
- **m2 (minor): closed.** "At fixed g_YM²N²" replaces the ambiguous "fixed coupling".
- **m3 (minor): closed in the proposal.** The ledger wording needs a small sharpening, supplied below as the final ledger wording. No payload change.

**New findings:** none.

## Scope of what is established
No change from review-r1.

**DERIVED within the class** (constant block, two scalars, m = 0, one loop with the v contraction, chaos 1, odd-N clock-and-shift regularisation):
- the closed form for M_N, with D_N ≥ Λ > 0, so there is no tachyon at any q;
- the sum rule;
- Gaussian-order positivity at finite N;
- the continuum interlacing lemma;
- the heat-kernel no-go.

**Numerical on the computed families only:**
- positivity at q ≠ 0;
- negativity at q = 0, with N ≥ 19, on data that reaches the antipodal line.

**Asymptotic** (standard, checked numerically; H4, with unit weights for the 1/(4π²|p|²) form): the planar part dominates, the limit is a contact term, and the counterterm brings the x₊ window back.

**Status.** Item 217's input (i) beyond the Gaussian order remains an input. Problem A stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL. This is a bounded advance; it does not close A and is not a breakthrough.

**Relaxations, ranked:**
1. **(H1)** The S_matter fermions plus the connection/ghost sector at one loop. This is gated on the field content of S_matter.
2. **(H2)** A self-consistent finite-N gap equation.
3. **(H4)** Other scalings of g²N².
4. **(H3)** Chaos 2 with a consistent c.
5. **(H7)** Data away from the antipodal line, or the continuum q → 0 through q ≠ 0.
6. **Listed only:** a proof of finite-N positivity at q ≠ 0.

## Recommended disposition
Integrate as-is, as ordinal 221.

**Integrator instructions:**
1. Re-hash `chapters/appH-microscopic-proofs.tex`. It must be `bbe1824ddc10b4cbc24a05b9b845af2fa997821b` / 1754872. If it is not, stop and re-anchor.
2. Splice `proposals/309-a-massless-finite-n-positivity/payload_appH_r2.crlf.tex` (INS `7550aaa5affb41604803877af1c8e5eaac68c60f` / 8602) immediately before the single occurrence of `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:`. Use the canonical replace(anchor, payload + anchor).
3. Expect POST `cce7586ee4d57aabb47937097453e931017d7786` / 1763474, byte-equal to `appH-microscopic-proofs-spliced-r2.tex`.
4. No bib change: bib must stay `6a035774…` / 46513. No other file changes.
5. Run `python scripts/build_check.py`; expect 0 undefined references and 0 Overfull above 2pt. Then refresh the digest.

**Final ledger wording** (replaces the proposal's draft; ASCII only):
> 221 (309; A route (b) sub-problem 2, item 220 avenue (1)): m = 0 one-loop two-point function on the odd-N clock-and-shift torus. Exact: M_N = (2g^2/N^2)(G_N(0) - G_N(p)) >= 0, D_N >= Lambda > 0, so item 220's x_+ pole is absent at every q; sum rule; Gaussian-order time-zero positivity; continuum interlacing lemma (finite positive Stieltjes sums, coincident value C(0), q != 0); heat-kernel no-go (every q != 0, every eps > 0). Numerical on the computed families: time-zero form PSD at every q != 0; at q = 0 negative on some families with N >= 19 on data reaching the antipodal line. On the gatekeeper's truncation runs the q = 0 negativity disappears once enough sites next to the antipodal line are dropped (N = 19: one; N = 31: seven, not four) and persists for small cuts at N = 23, 25, 31; observation pointing to a finite-volume feature, not a claim, and not an infrared obstruction comparable to item 220's x_+ window. Asymptotic (standard, H4 fixed theta_1 and g^2N^2; the 1/(4 pi^2 |p|^2) form at unit weights, general form 1/(4 pi^2 k12 k34 sum p_mu^2/k_mu)): planar part dominates, contact-term limit; the planar counterterm restores the x_+ window. Item 217's input (i) beyond the Gaussian order remains an input. Open relaxations, ranked: (H1) S_matter fermions + connection/ghost sector at one loop (gated on S_matter field content; transfers the per-loop closed form and trace exclusion); (H2) self-consistent finite-N gap equation; (H4) other scalings of g^2N^2; (H3) chaos 2 with consistent c; (H7) data away from the antipodal line / continuum q -> 0 through q != 0; listed only: a finite-N proof at q != 0. A stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL.

## Corrected snippet
None needed for the manuscript. The only correction is to the ledger wording, given above.

Files:
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\309-a-massless-finite-n-positivity\proposal-r2.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\309-a-massless-finite-n-positivity\payload_appH_r2.crlf.tex`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\309-a-massless-finite-n-positivity\appH-microscopic-proofs-spliced-r2.tex`
- My verify re-runs: `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\v309r2_def.out` and `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\v309r2_off.out`
- My generator re-run: `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\mp309r2.out`
