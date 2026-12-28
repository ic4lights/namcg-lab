VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
All of the r1 findings are resolved, and the researcher was right about the one phrase they changed. My r1 condition "definite on that pair" is not sufficient, and the replacement condition is both correct and necessary. The mechanics are clean: the pins, splice, generator and certificate all reproduce.

## Source reading
**Digest + targeted reads. No new full scan was needed.** The r1 3(a) full scan (hash carry-forward plus a fresh read of the delta) still applies because the tree is unchanged:
- appH re-hashes to `498748e8d8ced87e355912aeb350528aa39abf5d` / 1728213, which is the PRE pin. It still matched after the generator and certificate runs.
- All 30 `chapters/**/*.tex` files match `scratch/gk304/manifest-sha1.txt` exactly (path, SHA-1 and byte count), with no missing or extra files.

Targeted reads this round:
- appH label lines L13 (sec:status-A), L3119 (sec:status-B) and L6531 (sec:status-C);
- L6145 (the Rényi-trace paragraph title, the target of M1's back-reference);
- L6170 (the "Beyond the Gaussian order … Bisognano–Wichmann step is not available" caveat);
- L6511 (the paragraph on the conjugate of the half-space state, inside sec:status-B, the target of M2);
- the 200 bytes before the anchor (the closer of item 216).

I also read in full `review-r1.md`, `proposal-r2.md` and `verify_304_r2_m1.py`. No file was unreadable.

## Claim under review
The claim is unchanged from r1. At the constant block, Gaussian order, for one scalar outside the connection sector:
- the Jordan-cut half-space modular flow continues to Ad e^{iβQ_a};
- −iK_0 = Q_a − a²/(2θ_1) for the unique polynomial symbol h_2 + 2h_1;
- the flow is inner only for half-spaces with normal ∝ dx¹;
- the diamond conformal flow is inner for no operator, so in this class Ad(−iK_0) cannot give the diamond charge;
- a quartic-term symmetry statement, now corrected.

The target is R-b2 of Problem A's Missing step. Problem A: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." No label change is proposed.

## Checks performed
1. **The edits are exactly as claimed (my own diff).** I rebuilt r2 from the r1 payload source programmatically:
   - applied the four review Replace/with blocks verbatim, each matching exactly once;
   - applied the m3 insertion, matching once;
   - applied the single phrase swap "that is definite on that pair" → "that is a multiple of the identity on that pair and does not mix it with the other indices".

   The result is byte-identical to `payload_src_appH_r2.tex`. Nothing else changed.
2. **The M1 counterexamples (independent numpy check).**
   - **f = diag(1, 2.3, 1, 1)** is positive definite. Its rotation defect is 0.64, and the quartic term changes by −32.7 under conjugation + rotation + translation.
   - **f = 1 + 0.4(e₁e₃ᵀ + e₃e₁ᵀ)** has eigenvalues 0.6–1.4 and is the identity on the pair. Its rotation defect is 0.26, and the quartic term changes by +44.3.
   - **Positive controls:** f = diag(3, 3, 1, 5), which is λ·1 on the pair and block-diagonal, is rotation-invariant (defect 1e−16, ΔS₄ = 0). η is boost-invariant (ΔS₄ = 0), and η under rotation fails (ΔS₄ = −50.3).
   - **The researcher's proof of necessity and sufficiency** (f|pair commutes with J, so it equals λ1 + μJ, and symmetry forces μ = 0; the off-diagonal block is a fixed vector of R(β), so it is 0) is correct.
   - **My r1 error:** the pass-2 remark was true for the diagonal ±1 form η, where definite on the pair means ±1 on the pair. Generalising it to "a form … definite on that pair" in the snippet was wrong. The r2 phrase is the correct replacement. This was review text, not merged text, so it is not a PRIOR-CLAIM-ERROR.
3. **`verify_304_r2_m1.py`** (SHA-1 `396742a2…`, matches the pack): default 15/15 PASS, off-default 15/15 PASS. Both runs are byte-identical to the stored `.out` files.
   - The teeth are genuine: the anisotropic and mixing definite forms (M1b, M1d), rotation ∉ O(η), and the inverse rotation failing to restore the background (M1c, tolerance 1e−3).
   - M1c's Fock truncation is confined to a 12-dimensional low block of 140 or 160. That is adequate for s ≤ 0.55.
   - **`verify_304.py`** (SHA-1 `ea98731f…`): 69/69 PASS for both default and `--offdef`, identical to the stored outputs.
4. **Generator and kit.** `make_payload_r2.py` (SHA-1 `c22ca2f1…`) gives output identical to `make_payload_r2.out`:
   - 34 CTRL-FIRED lines, all guards CLEAN, and the r2 content guard covers 8 required and 3 forbidden phrases;
   - the token counts are re-verified independently: \theta 17, \Theta 11, \mathrm 22, \partial 7, \eta 3, \label 0.

   `payload_kit.py selftest` gives SELFTEST PASS (23 controls).
5. **Independent splice.** The full anchor occurs exactly once in PRE. `replace(anchor, payload+anchor)` gives:
   - INS `cfe372d1fa34d8b5cb7ba7a945e268fddcc22eb3` / 7447;
   - POST `8cab784b302aa18d09cf4d3a52c5c3744088bac3` / 1735660, equal to the stored spliced file. 1735660 − 1728213 = 7447.

   The payload has no BOM, 0 bare LF and 0 bare CR, ends in CRLF CRLF, and joins after the blank line that ends item 216.
6. **Certificate**, run in my scratchpad outside the repo: rc = [0, 0, 0, 0], with 0 undefined citations, references or multiply-defined labels. Overfull hboxes: 0 in total, none above 2pt. The `git diff --check` control fired, the scratch tree was removed, and the result is CERT PASS. The repository status is unchanged apart from expected files.
7. **Reference targets.** "the paragraph on the conjugate of the half-space state in Section~\ref{sec:status-B}" resolves: L6511 lies inside sec:status-B (L3119–6530). "the paragraph on the R\'enyi trace of the constant-\(\Theta\) state" resolves to L6145, and its closer at L6170 contains the BW caveat that is now cited.
8. **Literature.** No bib change. The time-zero/wedge equality is now an input, not a citation, as M2 required.

## Findings
**Re-verification of the r1 findings:**
- **M1:** resolved. The text is verbatim except for the corrected phrase, which I verified as the right necessary and sufficient condition. The boost branch, the "rotation does not preserve η" clause and the L6175 non-extension clause are present.
- **M2a and M2b:** resolved, verbatim. Both inputs are named in the body and in the closer.
- **M3:** resolved, verbatim. The diamond branch is tied to the free/Poisson lemma within the class.
- **m1 (novelty):** addressed in reports guidance (R2.5); the "first identification" phrase is withdrawn.
- **m2 (lattice band):** recorded as mass-dependent evidence, not in the payload.
- **m3:** applied.
- **m4 and m5:** recorded as reports constraints (R2.6).

**New findings:** none that need action.
- **Observation, no action:** the new paragraph and the item-216 paragraph before it both end "…this paragraph does not close Problem~A". In each case the phrase is the end of that paragraph's own scope sentence, and L142–148 sets a precedent for it. I do not treat it as a redundant repeated status line.

**Tiering check:**
- The exact identities are stated as exact.
- The modular statements are conditioned on BW, Hislop–Longo and the two named inputs.
- The quartic symmetry is explicitly kept from extending BW.
- The closer limits the scope to the constant block, Gaussian order and one scalar, and says "does not close Problem~A".

No label, definition, assumption or scope statement changes.

## Scope of what is established
**DERIVED, exactly within the class (constant aligned block, Moyal product, one scalar outside the connection sector):**
- the ad translations;
- Q_0 = N + ½;
- Ad e^{iβQ_a} is the edge rotation, and Ad e^{isB} is the edge boost;
- the K_0 selection h = h_2 + 2h_1, unique up to a constant;
- the inner criterion: the flow is inner exactly when the normal is ∝ dx¹;
- the diamond flow is not a derivation, so Ad(−iK_0) cannot give the diamond conformal Killing charge;
- quartic invariance under the composite, either:
  - with the rotation and a form that is λ·1 on the pair and block-diagonal, or
  - with the boost, η and X¹ timelike.

**PROGRAMME-CONDITIONAL:**
- that Ad(−iK_0) generates the Euclidean continuation of the modular flow of A^J_{R_a}. This rests on BW, the OS-reconstruction input (L6526) and the time-zero/wedge input;
- the diamond modular flow (Hislop–Longo);
- ln Δ and H_D are formal.

**Bounded no-go, exact class:** inner flows at the constant block, Gaussian vacuum, flat half-spaces and balls of Π, massless component for the balls.

**Still OPEN:**
- R-b2: the non-quadratic model, nonconstant Θ, error control, the interacting vacuum, and BW beyond the Gaussian order;
- the emergent-region reading.

Problem A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

**Relaxations, ranked (unchanged from r1):**
1. **H3:** reflection positivity of the matrix measure under the inner π-rotation composed with Hermitian conjugation. This could make the reconstruction input matrix-derived.
2. **H5:** non-inner generator classes. This is the only route left to a diamond H_D at the constant block. STRUCTURAL.
3. **H1:** Darboux-tuple transport. Gated on R-b1(iv).
4. **The U_ent route.**
5. **H2:** deformed products. A core change, not proposed.

## Recommended disposition
Integrate as-is, as ordinal 217.

**Integrator instructions:**
1. Re-hash `chapters/appH-microscopic-proofs.tex`. It must be PRE `498748e8d8ced87e355912aeb350528aa39abf5d` / 1728213. If it is not, stop and re-anchor.
2. Splice canonically with `replace(anchor, payload+anchor)`, inserting exactly once:
   - anchor: `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:`
   - payload: the bytes of `payload_appH_r2.crlf.tex` (INS `cfe372d1…` / 7447).
3. Confirm POST is `8cab784b302aa18d09cf4d3a52c5c3744088bac3` / 1735660. No bib change.
4. Run `python scripts/build_check.py`. It requires 0 undefined or multiply-defined references and no Overfull hbox above 2pt. Then refresh the digest.
5. Queue the **required batched stale-text corrections package**. It covers:
   - appH L32–33: exclude the diamond branch for Ad(−iK_0) at constant Θ, with a pointer to the new paragraph;
   - appH L49–56: a pointer, and a note that the H_D lemma's diamond antecedent fails in the inner class;
   - appH L71–77: the matching is now performed for adapted half-spaces at the constant block.

   That package triggers a 3(c) full scan.

**Final ledger wording:**
"217 (304 r2): appH, Problem A section, before the Missing step. One conditional paragraph. At the constant block, Gaussian order, for one scalar outside the connection sector:
- the Jordan-cut half-space algebra's modular flow continues to Ad e^{iβQ_a};
- −iK_0 = Q_a − a²/(2θ_1) for the unique polynomial H_quad symbol h_2 + 2h_1;
- the flow is inner only for half-spaces with normal ∝ dx¹;
- the diamond conformal flow is inner for no operator, so K_0 cannot give the diamond charge of the free/Poisson lemma in this class (bounded no-go);
- the composite is a quartic symmetry with either the rotation and a form that is a multiple of the identity on the pair and does not mix it with the other indices, or the boost with η and X¹ timelike. It does not extend BW beyond the Gaussian order.

Inputs: OS reconstruction; time-zero/wedge equality; BW and Hislop–Longo. Not a first modular identification (cf. the Rényi-trace paragraph). Not route-(b) progress beyond the constant block. Not the rank-4 comparison 2π(−iK_0) = −ln Δ. No label change. Problem A: OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. Required batched follow-up: appH L32–33, L49–56, L71–77 pointers (3(c))."

## Corrected snippet
None. The r2 payload `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\304-a-subproblem2-diamond-identification\payload_appH_r2.crlf.tex` is the accepted text.

Files:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\304-a-subproblem2-diamond-identification\proposal-r2.md
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\304-a-subproblem2-diamond-identification\payload_src_appH_r2.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\304-a-subproblem2-diamond-identification\appH-microscopic-proofs-spliced-r2.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\304-a-subproblem2-diamond-identification\verify_304_r2_m1.py
- C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex
