VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
I accept r2. Fixes A–D appear verbatim in the payload, finding 5 is reworded in the proposal, and nothing else in the payload changed. The central identities (i) and (ii) sit in text that did not change, and they re-verify. The splice, the hashes and the compile certificate all reproduce exactly.

## Source reading
- **Mode:** digest plus targeted reads. This is not a full scan: 3(a) is due at 212, and the payload changes no definition, assumption, scope or status passage.
- **Digest:** `make_digest.py --check` printed DIGEST CURRENT. Because the tree is dirty, that check alone proves nothing about freshness, so I re-pinned the file myself.
- **PRE:** the SHA-1 of `chapters/appH-microscopic-proofs.tex` is 68740cdb593d055063229cec06e52f3684db9b3a, 1670064 B. This matches the given PRE.
- **Working tree:** dirty only in appH (integration 209) and in non-manuscript files.
- **Re-read:** the 209 paragraph (PRE L2655–2729), checked for the wording of item (vi): line 67 is the pairing-with-a-kernel input, and line 69 is "ω only at relative order |b|²".
- **Read in full:** `review-r1.md`, `diff_r1_r2.txt`, `fix_r2.py`, the generator diff, and the r2 payload source (49 lines).
- No unreadable files.

## Claim under review
The claims are unchanged from r1:
- **(i)** An exact first-order reduction: a cut change becomes an operator change at the fixed Jordan cut (q₁=0, b₂=0).
- **(ii)** An exact antisymmetry of the tangent half-space kernel, k_n(τ) = −k_n(1−τ).
- **(iii)** A formal Bisognano–Wichmann / first-law value.
- **(iv)** A conditional statement: under H_S′, the Λ² cut term is that of 1_{R_ε}(J).

The target is edge A.O1-a toward the Problem A item of `sec:ch17-done`. The Problem A label reads "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." It is unchanged.

## Checks performed
1. **Diff r1 → r2 (direct).**
   - `diff payload_src_appH_r1.tex payload_src_appH_r2.tex` has exactly three hunks: L8 (Fix D), the new L10 (Fix A), and L47–48 → L48–49 (Fixes C and B).
   - I matched each code block in `review-r1.md` programmatically against both payloads:
     - each old string occurs once in r1 and zero times in r2;
     - each new string occurs once in r2;
     - Fix A's unchanged lead sentence occurs once in both.
   - I read Fix A and Fix B in context. "Item~(vi) of the preceding paragraph" resolves to the 209 paragraph, which immediately precedes the anchor. That paragraph's L67 and L69 support both attributions.
2. **Finding 5.** `proposal-r2.md` L36, L86 and L110 now say "does not by itself exclude". The remaining phrase at L36 ("insufficient to control the size ordering at finite |b|Λ") is correctly scoped. The proposal's LaTeX block is byte-identical to `payload_src_appH_r2.tex` (count 1; head+src+tail equality is True).
3. **Re-verification of r1 findings.**
   - Findings 1–4 are closed by the verbatim fixes.
   - Finding 5 is closed in the proposal.
   - The r1 derivations of (i) and (ii) apply to text that did not change (L7–9 and L12–21 are byte-unchanged).
   - The (iii) checks and the (iv) dimension count also stand.
   - `verify_296.py` re-run: ALL CHECKS PASS (40), output byte-identical to `verify_296.out`.
4. **Mechanics.**
   - `payload_kit.py selftest`: SELFTEST PASS (23 controls).
   - `make_payload_r2.py` re-run: rc=0, with output byte-identical to `make_payload_r2.out`. All CTRL-FIRED, including the new r2-fixes control.
5. **Independent splice.**
   - The full anchor occurs once.
   - INS: 4d9c2490131bc70eb050c772cea5848d4c3ba076, 9777 B. It contains 54 CRLF, no bare LF or CR, no BOM, is ASCII only, and ends CRLF CRLF.
   - POST: 59c058c91ba33917e3c1006ea6f0ef8bf90e58a1, 1679841 B, equal to PRE + INS. Both hashes match the expected values.
   - The insertion follows the 209 closer.
6. **Certificate (out-of-repo).**
   - rc=[0,0,0,0]; 0 undefined or multiply defined references.
   - Overfull boxes: 0 in total, 0 above 2pt.
   - 674 pages; probe count 1; diff-check control FIRED; CERT PASS.
7. **Tiering and labels.**
   - The scoped closer (L51–53) is unchanged and still records H_S′ as not derived, with tangency, b₂≠0 and |b|Λ≫1 untreated, and "close nothing in Problem~A".
   - There are no status tokens, no new labels, no bib change, and no process language.
   - Emergence is preserved: G is the auxiliary Gaussian metric.

## Findings
None. All r1 findings (major 1–2, minor 3–5) are resolved.

## Scope of what is established
- **Exact:**
  - (i), as an identity of restricted quasi-free states. The cover-integral prescription along P̂_ε and the first-order link to P_ω, which is the 209 (vi) input, are now stated explicitly as inputs.
  - (ii), the antisymmetry k_n(τ) = −k_n(1−τ) for the tangent half-space, in B's cover scheme with constant limits, given differentiability.
- **Formal:** (iii), the unregularised BW kernel and the ω-dependent flat-∂R response.
- **Conditional (PROGRAMME-CONDITIONAL):** (iv), under H_S′, differentiability, nontangent support, B's hypotheses, and `ass:emergent-op` for the diamond reading.
- **Not established:** nothing is DERIVED for A.O1-a, and Problem A stays OPEN.
- **Bounded obstruction:** H_S does not by itself exclude Λ³ half-space terms; the lemma removes their τ-even part exactly.
- **Open avenues, ranked as in r1:**
  1. Derive H_S′ with a frozen-cone parametrix in B's proper-time scheme.
  2. The odd moment of f(τ, |b|Λ) at n→1.
  3. b₂≠0.
  4. Tangency points (H_T).
  5. |b|Λ ≳ 1.

## Recommended disposition
Integrate as-is, as ordinal 210.

**Integrator instructions:**
- Before splicing, re-pin PRE: 68740cdb593d055063229cec06e52f3684db9b3a, 1670064 B. If another integration has moved it, stop.
- Splice `proposals/296-a-hs-proper-time-replica/payload_appH_r2.crlf.tex` with the canonical `replace(anchor, payload+anchor, 1)`. The anchor is `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:` (count 1, PRE L2731).
- Assert INS 4d9c2490131bc70eb050c772cea5848d4c3ba076 / 9777 and POST 59c058c91ba33917e3c1006ea6f0ef8bf90e58a1 / 1679841.
- Run `python scripts/build_check.py`: expect 674 pp and 0 Overfull above 2pt. Then refresh the digest.

**Ledger wording:**
> 210 (296): Problem A, chain 4, edge A.O1-a. Exact first-order reduction of a cut change to an operator change at the fixed Jordan cut (q1=0), with the cover-integral prescription along P_eps-hat and the first-order link to P_omega (input of 209 (vi)) stated. Exact tangent-half-space antisymmetry lemma k_n(tau)=-k_n(1-tau), from purity and the point reflection, in B's cover scheme. Formal BW kernel, tiered formal. The slow-variation input of 209 (vi) does not by itself exclude Lambda^3 half-space terms; it is replaced by the assumption H_S' on the 1_R(J) kernel. Under H_S' the Lambda^2 cut term is that of 1_{R_eps}(J), and omega enters at first order in |b| (relative |b|Lambda*ell/ell_omega), not at the relative |b|^2 of 209 (vi). PROGRAMME-CONDITIONAL; H_S' not derived; A OPEN, no label change.

## Corrected snippet
None needed.
