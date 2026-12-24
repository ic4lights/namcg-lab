VERDICT: ACCEPT | MILESTONE: M2 | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
F8 is fixed. Option (a) puts my r2 snippet into the payload verbatim, and that is the only change to the payload. The new exact script checks what the sentence says and has working controls. The record corrections, the F9 caveats and the note on a loop-corrected metric under H4 are all in place. INS, POST and the certificate match exactly, and no required revision remains.

## Source reading
**Digest + targeted reads. The r1/r2 coverage carries over.**
- **Digest.** `make_digest.py --check` printed DIGEST CURRENT.
- **Re-hash.** All 30 files in `chapters/*.tex` were checked against `scratch/gk267/manifest-sha1.txt`.
  - Only three files differ: appB `0ad481d1…`, ch06 `d56f4bf7…` and ch07 `0f94c11d…`. These are the same values I read in full in r1.
  - appH still matches: `85ed18dc29cb0a38d499d0f9831d4d2f8344acca`, 1,524,996 B.
- **Why the coverage carries over.** No file has changed since r1. The r1 basis therefore still covers the whole current tree: the literal full scan at ordinal 182, the full reads of ch06, ch07 and appB at their current hashes, and the targeted reads. I did not do a fresh full scan this round, and I do not claim one.
- **Re-read this round:**
  - appH L3555–3575 (the setting of item 265; 𝔍^ν = ρ⁻¹∂_μ(ρG^{μν}));
  - appH L3700–3716 (item 266's use of constant directions with δρ = 0, its closer, and the anchor).
- 3(c) is not triggered: no definition, assumption, scope or status passage changes. No file was unreadable.

## Claim under review
- **Claim.** Unchanged from r1/r2. This is a bounded no-go: within item 265's class with its two-jet qualifier, at order Λ², with ρ-conformal ball and volume prescriptions, no isotropic pointwise coefficient c(ω) (c nowhere zero) cancels item 266's defect. Lemma W and Lemma R support it. Lemma R (the order-ℓ² step) now rests only on the exact constant-block argument.
- **Target.** Problem B. Ledger, verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **ch17.** ch17 is unchanged by hash and reads "CRITICAL PATH; OPEN". Closure requires the tensor block, a specified map g⁽⁰⁾↦g, and no pre-existing metric.
- **Critical-path set:** A, B, C, D1, E, F, G-derived, N.
- No label change is proposed.

## Checks performed
**F8 (a): the payload change**
- `diff payload_src_r2.tex payload_src_r3.tex` shows one change only: r2 lines 21–23 become r3 lines 21–25.
- I extracted the snippet from review-r2.md myself (514 B). It equals r3 lines 21–25 byte for byte.
- r3 lines 1–20 equal r2 lines 1–20, and r3 lines 26 onward equal r2 lines 24 onward.
- The proposal's LaTeX block is byte-equal to `payload_src_r3.tex`.
- The pinned files are unchanged: r2 source `9c119bb4…`, `crho_span.py` `5fab1a32…`, `rank_check.py` `bc84360b…`, `crho_aniso.py` `874e3b42…`. Every r3 file hash matches the pack table.

**`exact_tangent_r3.py`**
- I read the script, re-ran it, and ran it again on seeds outside the default set.
- **Default run:** rc 0, output byte-identical to `exact_tangent_r3_out.txt`.
- **Seeds 4, 13, 99 and 7777:** all pass. Seed 4 has Pf < 0, which exercises the sign branch.
- **What it checks:**
  - E1 is the Euler identity ω·∇Pf = 2Pf, checked symbolically.
  - E2 is |∇Pf|² = |ω|², checked symbolically.
  - At rational nondegenerate ω₀ it computes, exactly: rank ∇Pf = 1, dim ker = 5, and δρ = 0 on the kernel.
  - It checks that the annihilator of the kernel is 1-dimensional and parallel to ∇Pf (rank[ann, dPf] = 1). This is precisely the step "a linear form vanishing on the tangent space is ∝ dρ".
  - 𝔍 is computed as ρ⁻¹∂_μ(ρ(G⁻¹)^{μν}) with G = WᵀW and ρ = Pf. This matches the item-265 current at appH L3563–3566. As the proposal says, 𝔍 vanishes trivially for constant ω; that is the point of the argument.
- **Positive controls:**
  - E1 with factor 1 gives a nonzero residual.
  - At ω₀ = 0 the kernel is 6-dimensional.
  - δρ along ω₀ equals 2|Pf| ≠ 0.
  - Each per-seed claim is guarded by an `assert`.
- **Hand check:** ∇Pf = (ω₂₃, −ω₁₃, ω₁₂, ω₀₃, −ω₀₂, ω₀₁), so |∇Pf|² = |ω|² and ω·∇Pf = 3Pf − Pf = 2Pf. ✓
- **The "is one of the directions" premise.** Item 266 (L3705–3706) already uses "constant directions with δρ=0" at a constant block in this setting. The premise therefore adds no new assumption.

**Quote-check re-binding (`make_payload_r3.py` L72–97)**
- Both new quotes are bound to `exact_tangent_r3_out.txt` through `et_ok`. `et_ok` requires E1 = 0, E2 = 0, six exact seed lines, the fired teeth, and a 6-dimensional kernel at ω₀ = 0.
- The binding to `rank_check` is gone.
- The "four-dimensional" injection control fires.

**Generator and mechanics**
- **`make_payload_r3.py`:** rc 0, output identical to `make_payload_r3_out.txt`. Every control fired:
  - the snippet-drift check;
  - the 23 kit controls;
  - the HTML-entity guard;
  - backslash survival (130 commands) and the \rho → CR control;
  - the r1-only wording check (absent, control fires 3/3) and the r2-only wording check (absent, control fires 2/2);
  - the quote-check (8 quotes, with the 0.42 control and the four-dimensional control);
  - source lines ≤ 120 B.
- **`post_check_r3.py`:** all True; the anchor lands at L3768.
- **`payload_kit.py selftest`:** SELFTEST PASS (23).
- **My own conversion and splice, without the kit:**
  - The anchor occurs exactly once, preceded by `\r\n\r\n`.
  - INS is the LF→CRLF conversion of the source plus one trailing `\r\n`, which makes the blank-line join: `251eca5e2ea5082b38f052bd0785995fdd7c571e`, 4,439 B, ASCII, 0 bare LF. It equals `payload_r3_crlf.tex`.
  - POST = `pre.replace(anchor, INS+anchor, 1)`: `c1a420e0758fbd852f11d827b71462e728be3045`, 1,529,435 B. It equals `appH-spliced-r3.tex`. The payload occupies L3715–3767 and the anchor sits at L3768.
  - The joins on both sides are a single blank line.
- **`cert`** (out of repo, my own scratch directory):
  - rc [0,0,0,0];
  - 0 undefined, 0 multiply defined, 0 bibtex warnings;
  - Overfull hbox total 0, > 2.0pt 0, max 0.000pt;
  - 627 pages;
  - probes 1 / 100 / 1 / 1;
  - diff-check control FIRED; scratch trees removed; CERT PASS.
  - The live appH re-hashed to `85ed18dc…` afterwards.

**Record corrections**
- **R4a and C3.** "17 of 18", the cause (a missing constraint redundancy, σ₃₅ = 7.0e-6) and the withdrawal of "tolerance artefact" all match my r2 probe.
- **The saved outputs agree:**
  - `crho_span_out_8.txt` gives aniso s=0.50 nullity 101 and rank(δω(p)) 4. The other nonconstant seed-8 rows give 102 and 5.
  - In `crho_aniso_out_8.txt`, the sv row at that background is […, 3.3e-01, 1.2e-11, 4.4e-15], with rk1jet 12.
- **C8's "≤ 6.2e-14".** This is the global maximum, taken from seed 21. The seed-8 row itself is 5.6e-15. The bound is true.
- **F9.** Both sentences are now qualified as exploratory and not gatekeeper-verified. They are tied to the unscripted l ≥ 3 argument, the unscripted basis completeness and the tested two-jets. The monotone decrease of the residual is recorded, and the record states that avenue (1) is not closed.
- **D10.** The loop-corrected, ω-dependent, non-conformal emergent metric is placed under H4 (F-gated, within-core). Only the tree-level G̃ ≠ G is still labelled a dictionary change.

**Not verified (unchanged; record only):** the l ≥ 3 argument (C10), the completeness of the l = 2 basis, and the SME literature leads.

## Findings
None blocking, major or minor.

**Status of earlier findings.** F8 is resolved by option (a). F9 is resolved. F1–F7 stay closed, as recorded in r2.

## Scope of what is established
**Proved (exact):**
- Lemma W and its fixed-volume variation.
- The 3D conformal identities and the R3 formulas.
- The reduction to δR_Π ∈ span{L₁, L₂}.
- The order-ℓ² selection. About every nondegenerate constant block, the admissible constant directions fill ker ∇Pf. So an isotropic coefficient that depends only on the value of ω passes order ℓ² iff it is a function of ρ. This is scripted exactly.

**Derived within the class (numerical, exact two-jets):**
- δR_Π ∉ span{L₁, L₂} at the 18 nonconstant backgrounds: relative distance 0.24–0.71, and the ρ-part is not in the span either.

**Record only, not in the payload:**
- The image of δω(p) about nonconstant backgrounds is 5-dimensional at 17 of 18 backgrounds. At seed 8, anisotropic, s=½, it is 4-dimensional. Whether that is a defective jet or a genuine drop in the admissible dimension is undetermined.

**Bounded no-go (M2), PROGRAMME-CONDITIONAL.**
- *Class:* item 265's H1–H8 with the two-jet qualifier; the local expansion; isotropic pointwise c(ω) depending only on the value of ω, nowhere zero; order Λ²; ρ-conformal balls and volume.
- *Status:* Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change. Not a breakthrough. M2 stands.

**Open relaxations (ranked):**
1. A covariance change of the state: Gauss-law projection or two-loop vertices, tested against −(4π/15)ℓ⁴c δ𝔖_nn. This is the only route whose output already has the ξ-term form.
2. H4: the background equation at order Λ², including a loop-corrected, ω-dependent, non-conformal emergent metric (F-gated, within-core).
3. Pointwise orientation-dependent densities, once their coverage is made rigorous by scripting the l ≥ 3 argument and the completeness of the basis. The residual decreases monotonically, so this avenue is not closed.
4. Replica selection at (6,2) (F-coupled).
5. The Lorentzian sign (E-gated).
6. Non-pointwise densities, weighted volumes, and the two-jet extension. The seed-8, s=½ question would be settled here.

Hypotheses a within-core route could relax: pointwise dependence on the value of ω (to jets or normals), the order in Λ, and the Gaussian covariance of the state.

## Recommended disposition
Integrate as-is.

**Integrator instructions:**
- **File:** `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex` (only file).
- **PRE:** sha1 `85ed18dc29cb0a38d499d0f9831d4d2f8344acca`, 1,524,996 B. Re-hash first; if it differs, stop and re-anchor.
- **Anchor:** `\paragraph{The interface-deformed cone operator (model classification; not closure).}`. It must occur exactly once (PRE L3715) and be preceded by `\r\n\r\n`.
- **Method:** byte-level `pre.replace(anchor, INS + anchor, 1)`.
  - INS is the bytes of `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\270-b-matrix-subsystem-stationarity\payload_r3_crlf.tex`: sha1 `251eca5e2ea5082b38f052bd0785995fdd7c571e`, 4,439 B, CRLF, ASCII, no BOM, ending `\r\n\r\n`.
  - Nothing is replaced.
- **POST:** sha1 `c1a420e0758fbd852f11d827b71462e728be3045`, 1,529,435 B. It must be byte-equal to `appH-spliced-r3.tex`. The payload occupies L3715–3767 and the anchor sits at L3768.
- **Then:** run `python scripts/build_check.py` (expect 0 Overfull above 2pt) and refresh the digest.
- **Do not:** change any label, or edit any other file in `chapters/`.

## Corrected snippet
None needed.

**Relevant files**
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\270-b-matrix-subsystem-stationarity\proposal-r3.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\270-b-matrix-subsystem-stationarity\payload_r3_crlf.tex`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\270-b-matrix-subsystem-stationarity\appH-spliced-r3.tex`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\270-b-matrix-subsystem-stationarity\exact_tangent_r3.py`
- `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk270r3\mp.txt`
