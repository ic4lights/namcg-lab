VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
I accept r2. The three F1 replacements went in word for word and nothing else in the paragraph changed. The S₂-metric and affine-invariance claims are correct, F2 is fixed, F3 is recorded, and the generator, kit selftest, independent splice and cert all reproduce the pinned hashes and pass.

## Source reading
- **Mode:** digest + targeted reads. This is a revision round that only re-checks the changed sentences. The payload changes no definition, assumption, scope passage or status passage, so rule 3(c) does not apply. It is not a 5th-item scan.
- **Before the splice (PRE):** I re-hashed `chapters/appH-microscopic-proofs.tex` in the working tree. It gives `29a4deabb3974a59be67bb13c6a679c756ceb59c` / 1737225 B, matching the pin.
- **Read:**
  - all of `review-r1.md` and `notes.md`;
  - the r1→r2 diffs of the proposal and the payload source;
  - appH L3108–3124 (item 217, with G^{ij} at L3113 and the ad ↔ θ∂ identities);
  - appH L6588 (the target of the F3 pointer);
  - payload r2 L17–42.
- The tree is dirty in chapters/appH and ch03, which is expected. No file was unreadable.

## Claim under review
- **Problem A.** As quoted in r1 from the appH ledger: Status OPEN, Priority CRITICAL PATH for the matrix-derived label, Completion PROGRAMME CONDITIONAL. This review changes none of these.
- **Target:** item 217's reconstruction input (i), route (b), sub-problem 2.
- **Claims:** the same as r1, except the half-space lemma and both no-go conclusions now carry the hypothesis that A leaves S₂ invariant.

## Checks performed
1. **PRE hash:** matches the pin (see Source reading).

2. **Payload diff r1→r2 (my own).**
   - `diff payload_src_appH_r1.tex payload_src_appH_r2.tex` shows exactly 3 changed lines: L32, L34 and L41.
   - Each new line matches the corresponding review-r1 F1 replacement text exactly.
   - Byte accounting: 9313 + 131 + 30 + 30 = 9504.
   - Backslash count goes from 449 to 466 (+17). I counted 13 from replacement 1 and 2 each from replacements 2 and 3, which matches.
   - The CRLF payloads differ in the same 3 lines only.
   - Of the proposal-md changes, all but one are the matching scope edits (Result 2/4, §3, claim table) and pack updates. The exception adds the "Batched follow-up" section, which is not payload text.

3. **Metric and invariance claims (re-derived by hand).**
   - **The metric of S₂.** With [x¹,x²] = iθ₁ and [x³,x⁴] = iθ₂, the symbol forms are ad₁ ↔ θ₁∂₂, ad₂ ↔ θ₁∂₁, ad₃ ↔ θ₂∂₄ and ad₄ ↔ θ₂∂₃, up to ±i, consistent with L3120.
     - So Σ_μ‖ad_μ f‖² = ∫ θ₁²(|∂₁f|² + |∂₂f|²) + θ₂²(|∂₃f|² + |∂₄f|²).
     - The inverse metric is g⁻¹ = diag(θ₁², θ₁², θ₂², θ₂²), so g = diag(θ₁⁻², θ₁⁻², θ₂⁻², θ₂⁻²).
     - Because g is diagonal and x² is g-orthogonal to Π, the restriction of g to Π = {x² = 0} is diag(θ₁⁻², θ₂⁻², θ₂⁻²) in (x¹, x³, x⁴).
     - That is the inverse of item 217's G^{ij} = diag(θ₁², θ₂², θ₂²), which is "the metric G⁻¹" of L3119. Verified.
   - **Affine invariance.** Take A x = Mx + b and change variables y = Ax.
     - The gradient term becomes ∫ ∇fᵀ (M g⁻¹ Mᵀ) ∇f dy / |det M|.
     - The mass term becomes m² ∫ |f|² dy / |det M|.
     - For m > 0, invariance for all f forces |det M| = 1. Then plane waves force M g⁻¹ Mᵀ = g⁻¹, i.e. Mᵀ g M = g.
     - For m = 0, M g⁻¹ Mᵀ = |det M| g⁻¹. Taking determinants in 4D gives |det M|⁻² = 1, so the same conclusion holds.
     - The converse is immediate. So "hence an isometry of the metric of S₂" is correct.
   - **"Among them".**
     - The π-rotation about the edge acts as −1 on the (x¹, x²) block, where g = θ₁⁻²·1. It is an isometry.
     - † acts as complex conjugation on symbols, which preserves |·|².
     - The double transpose t⊗t acts as diag(1, −1, 1, −1). It is a diagonal ±1 matrix and preserves the diagonal g. At the operator level it sends each ad_μ to ±ad_μ and is an HS isometry.
     - Both maps have det +1 and leave S₂ invariant. The double transpose maps {x² > 0} onto {x² < 0}. So both are genuinely in the excluded class, and "among them" holds.
   - **Logic of the det-1 sentence.** The lemma gives det A = −1 for S₂-invariant maps, and L6576 gives det = 1 for algebra-induced maps, so no S₂-invariant algebra-induced map qualifies. Valid.

4. **F2.**
   - I re-ran `verify_306.py` on defaults: rc 0, 83 `^PASS` lines, ALL PASS.
   - The shipped `--offdef` output has 75 `^PASS` lines.
   - D1 values: on defaults 1.67e-5, 5.50e-4 and 2.54e-3; with `--offdef` 4.68e-4 and 2.06e-4. These match the corrected pack.
   - The pack now states the "PSD by construction" caveat. F3 is recorded in "Batched follow-up" with the r1 wording.

5. **Generator and kit.**
   - `make_payload_r2.py` (sha1 `8210a337…`, matching the pack) writes only inside the proposal folder. Its re-run output is byte-identical to `make_payload_r2.out`, and it regenerated identical INS/POST.
   - `payload_kit.py selftest`: SELFTEST PASS (23 controls).
   - The F1-phrase guard has a positive control for each revert, removal and extra occurrence, and all of them fired.

6. **Independent splice** (my own script, `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\splice306r2.py`).
   - The full anchor `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:` occurs exactly once.
   - INS: `7ecc5858f926a79cee3ab8027410ac199df2418d` / 9551 B. It has 47 CRLF, no bare LF, no bare CR and no non-ASCII bytes, and it ends `A.\r\n\r\n`.
   - POST: `decfa75a5483b5e92ddf2d13548afbfe735cafbd` / 1746776 B, equal to the shipped spliced file.
   - It is placed after item 217's closer and the blank line.

7. **Cert re-run** (out of repo, `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\cert306r2`):
   - pdflatex/bibtex rc [0,0,0,0];
   - 0 undefined, 0 multiply defined, 0 bibtex warnings;
   - Overfull hbox: 0 total, 0 above 2pt;
   - 694 pages;
   - both probes found 1;
   - the diff-check control fired;
   - CERT PASS.

8. **Notation.** The new text writes S₂(f∘A) with f a symbol, while S₂ is defined on matrices. This relies on the Weyl identification already used for f at L19 of the payload, so it is acceptable as written. It is not a finding.

## Findings
- **F1 (major, r1): resolved.** The hypothesis now appears in the lemma and in both no-go sentences, and the parenthetical's mathematics is correct.
- **F2 (minor, r1): resolved.**
- **F3 (minor, batched, r1): resolved as a record.** It must go into the ledger entry below. It stays pending for the next corrections bundle, and that edit will need a 3(c) full scan.
- **New findings:** none.
- **Bookkeeping note, not a finding.** `reports/ledger.md` already has an older "## 219 - B.p-pairing-tier-correction" header (L6314) from the 2026-12 B series. The current series (215–218 at L9738ff) continues with 219. The integrator should append after `## 218 - 305-a-corrections-bundle` as usual.

## Scope of what is established
The scope is unchanged from review-r1, except that the bounded no-go is now stated in its exact class.

**DERIVED within the class (exact):**
- ϱ is outside the L6576 class.
- The whole Gaussian measure is reflection positive for (ϱ, 1_(0,∞)(J₂)).
- OS reconstruction of the free field of G⁻¹ with time x² follows from matrix data, without `ass:dictionary`. This holds for one scalar component at the constant block and Gaussian order. Item 217's input (i) is thereby matrix-derived in that class.
- Time-zero rotation positivity holds in R_a.

**Bounded no-go (exact).** Both statements are for affine maps that leave S₂ invariant, optionally composed with conjugation (and, for the quartic part, with an orthogonal index map):
- no algebra-(anti)automorphism-induced map is a reflection-positive half-space pairing;
- no point map is both such a pairing and a quartic symmetry.

**Conditional:** orientation independence at finite N.

**OPEN:**
- time-zero/wedge equality;
- interacting-measure positivity;
- nonconstant backgrounds;
- connection and Dirac sectors beyond B's level;
- R-b2.

Problem A remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. There is no label change, no milestone and no breakthrough.

**Open avenues, ranked (carried from r1):**
1. **h2:** rotation positivity of the slice marginal at first order in 1/g².
2. **h4:** an interaction picture on the matrix-derived Fock space.
3. **Non-S₂-invariant or non-affine pairings:** now visibly outside the no-go class, but they would need to preserve the measure some other way. Speculative.
4. **h1:** twisted or braided pairings intertwining ⋆_Θ with ⋆_{PΘP}.
5. **h5:** transport by Ad_U to Darboux backgrounds, gated on R-b1(iv).
6. **Degenerate block:** this relaxes `ass:nondeg` and would need an AUTHOR-DECISION, so it is listed only.

## Recommended disposition
Integrate as-is.

**Integrator instructions:**
1. Re-hash `chapters/appH-microscopic-proofs.tex` and require PRE `29a4deabb3974a59be67bb13c6a679c756ceb59c` / 1737225 B. If it differs, stop and re-anchor through the gatekeeper.
2. Insert the bytes of `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\306-a-matrix-reflection-positivity\payload_appH_r2.crlf.tex` (sha1 `7ecc5858f926a79cee3ab8027410ac199df2418d`, 9551 B) immediately before the unique anchor `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:`, as one canonical replace(anchor, payload+anchor). No other file changes. In particular, do not edit L6588 (F3 is batched).
3. Require POST `decfa75a5483b5e92ddf2d13548afbfe735cafbd` / 1746776 B, byte-equal to `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\306-a-matrix-reflection-positivity\appH-microscopic-proofs-spliced-r2.tex`.
4. Run `python scripts/build_check.py`. It must show 0 undefined, 0 multiply defined and 0 Overfull boxes above 2pt, and the PDF must be restored. Then refresh the digest.

**Final ledger wording (append after `## 218 - 305-a-corrections-bundle`; check the appended lines are ASCII-only with no CRs):**
```
## 219 - 306-a-matrix-reflection-positivity (researcher; r2 ACCEPT; Problem A, route (b) sub-problem 2)
- Integrated: one appH paragraph in sec:status-A before Problem A's "Missing step", "A reflection of the Gaussian fluctuation measure ... (derivation within the class; not closure)". INS 7ecc5858f926a79cee3ab8027410ac199df2418d / 9551 B; PRE 29a4deabb3974a59be67bb13c6a679c756ceb59c / 1737225; POST decfa75a5483b5e92ddf2d13548afbfe735cafbd / 1746776. Cert PASS, 0 overfull.
- Derived within the class (exact): the partial transpose rho = t (x) id (t(A) = K A^dagger K^-1, matrix-defined; not an algebra (anti)automorphism, outside the L6576 statement) leaves S_2 invariant; e^{-S_2} is reflection positive as a whole Gaussian measure for (rho, 1_(0,inf)(J_2)); OS reconstruction gives the Fock space, vacuum and dGamma(omega/|theta_1|) of the free field of G^-1 with time x^2 from matrix data without ass:dictionary (one scalar component, constant block, Gaussian order). Item 217's reconstruction input (i) is thereby matrix-derived in that class; the time-zero/wedge equality remains an input. Time-zero rotation positivity in R_a (Delta^{1/2} reading).
- Bounded no-go (exact), for affine maps leaving S_2 invariant (with conjugation; quartic part also with orthogonal index maps): a half-space pairing is reflection positive only if det A = -1, so no algebra-induced map (H3 pi-rotation o dagger, double transpose among them) qualifies; no point map is both such a pairing and a quartic symmetry (rho maps star_Theta to star_{P Theta P}). Orientation independence conditional at finite N only.
- Status unchanged: Problem A OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No milestone, no label change.
- Open avenues (ranked): (1) h2, first-order rotation positivity of the slice marginal; (2) h4, interaction picture on the matrix-derived Fock space; (3) pairings outside the S_2-invariant affine class; (4) h1, twisted/braided pairings; (5) h5, Ad_U transport to Darboux backgrounds (gated on R-b1(iv)); (6) degenerate block (ass:nondeg; author decision, listed only).
- PENDING (F3, next corrections bundle; needs 3(c) full scan): appH L6588 Problem B scope sentence ("...and it is not inherited from a reflection of the matrix integral, by the statement on the matrix algebra") - append ", except at the constant block, where for a scalar component the paragraph on a reflection of the Gaussian fluctuation measure in Section~\ref{sec:status-A} gives the positivity of the whole Gaussian measure under a reflection of the fluctuations built from the matrices; for maps that are not algebra maps, the paragraph on a reflection of the Gaussian fluctuation measure in Section~\ref{sec:status-A} records that, in the point-map class, none is also a symmetry of the quartic term".
```

## Corrected snippet
None needed.
