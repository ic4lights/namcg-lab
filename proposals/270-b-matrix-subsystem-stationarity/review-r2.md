VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M2 | FLAGS: RESEARCHER-DECISION | PROGRESS: improving | OPEN: 0/1

## Verdict
F1–F7 are resolved. The new payload is byte-correct and certifies cleanly. But one payload sentence claims a check that fails at one of the stated backgrounds, and the record wrongly calls that failure a tolerance artefact (my r1 F5 made the same mistake). One more round is needed for a sentence that needs no new physics.

## Source reading
**Digest + targeted reads. The r1 coverage carries over.**
- **Digest.** `make_digest.py --check` printed DIGEST CURRENT.
- **Re-hash.** All 30 files in `chapters/` were checked against `scratch/gk267/manifest-sha1.txt`.
  - Only appB `0ad481d1…`, ch06 `d56f4bf7…` and ch07 `0f94c11d…` differ. These are the same values I read in full in r1.
  - appH is still `85ed18dc29cb0a38d499d0f9831d4d2f8344acca`, 1,524,996 B.
  - Nothing has changed since r1, so the r1 coverage still applies: the literal full scan at 182, the full reads of ch06, ch07 and appB, and the targeted reads.
- **Re-read this round:**
  - appH L3561–3600 (the setting of item 265) and L3663–3714 (item 266 and the anchor);
  - ch17 L119–138;
  - the uses of g⁽⁰⁾ in appH.
- 3(c) is not triggered. No file was unreadable.

## Claim under review
- **Claim.** Unchanged from r1. This is a bounded no-go. Isotropic pointwise coefficients c(ω) (c nowhere zero), with ρ-conformal ball prescriptions, at order Λ², in item 265's class with its two-jet qualifier, cannot cancel item 266's defect. Lemma W and Lemma R support it.
- **Target.** Problem B. Ledger, verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **ch17.** "CRITICAL PATH; OPEN". Closure requires the tensor block, a specified map g⁽⁰⁾↦g, and no pre-existing metric.
- **Critical-path set:** A, B, C, D1, E, F, G-derived, N.
- No label change is proposed.

## Checks performed
**F1 and F3: the snippet**
- Lines 42–43 of `payload_src_r2.tex` are byte-equal to my r1 snippet (206 B, extracted independently).
- `diff` against r1 shows only lines 42–45 → 42–43.
- The proposal's LaTeX block is byte-equal to `payload_src_r2.tex`.
- None of the exploratory material (orientation, harmonics, 0.01, codimension, first-jet) leaks into the payload. Its "not covered" list is still neutral.

**Generator and mechanics**
- `make_payload_r2.py` was re-run: rc 0, output identical to `make_payload_r2_out.txt`. Every control fired:
  - snippet drift;
  - the 23 kit controls;
  - HTML entity;
  - backslash survival and \rho → CR;
  - r1-only wording (3/3);
  - quote-check.
- `post_check_r2.py`: all True, anchor at L3766.
- `payload_kit.py selftest`: SELFTEST PASS (23).
- **My own CRLF conversion and splice.** Anchor count 1, preceded by `\r\n\r\n`.
  - INS `a494d01bc01c607dabe2647a47e23e41bfaddf33`, 4,256 B, ASCII, 0 bare LF.
  - POST `0e31d244d3f6b146b04c536db5eff78a0af3a3f9`, 1,529,252 B, equal to `appH-spliced-r2.tex`.
- **`cert`** (out of repo):
  - rc [0,0,0,0];
  - 0 undefined, 0 multiply defined, 0 bibtex warnings;
  - Overfull total 0, max 0.000pt;
  - 627 pages; probes 1/100/1;
  - diff-check control FIRED; CERT PASS.
  - The live appH re-hashed to 85ed18dc afterwards.
- `ass:EE` is defined once. There are no citations.
- The repeated closer matches house style: every appH paragraph closes this way.

**F4.** The corrected (δΔ̃)w = e^{−2ψ}w[W′L₁ + (W″+W′²+Ψ′W′)L₂] matches my r1 derivation. ✓

**F5 and file pins**
- `crho_span.py` is still `5fab1a32…`, the r1 pin.
- The item-265 jet scripts are byte-identical to `proposals/265-b-nonconstant-theta/`.
- `crho_aniso.py` prints singular values. All r2 hashes match the table.

**F2: rank 13, and 12 at seed 8, s=½ (independent probe, `scratchpad/gk270r2/s8.py`)**
- **What happens at that background.** The constraint matrix (35 × 136) has full rank 35. Its smallest relative singular value is 7.0e-6.
- **What happens elsewhere.** At seed 8 s=1, seed 8 s=1/10 and seed 5 s=½, the 35th singular value is about 1e-16: a generic redundancy that is missing at seed 8, s=½.
- **Not a threshold effect.** Thresholds of 1e-9, 1e-11 and 1e-13 give the same nullity, 101. The image of δω(p) has 5th singular value 1.19e-11 ≈ 1e-16/7e-6, which is round-off amplified by the conditioning. So it is numerically **4-dimensional**.
- **Consequences.**
  - rk1jet = 12 is the same phenomenon.
  - It does not threaten C8: there, δR_Π ∈ 1-jet span to 5.6e-15.
  - Nor the span range: the endpoints 0.244 and 0.708 come from seeds 21 and 5, and this row gives 0.3316.
  - It does affect the payload's Lemma R parenthetical (F8).
- **F6, checked again.** About a constant block, a constant δω with ∂Pf·δω = 0 is closed, has δρ ≡ 0 and has δ𝔍 ≡ 0. ∇Pf·ω = 2Pf ≠ 0, so the level-set tangent is 5-dimensional. Item 266 (L3705–3706) already uses constant-block directions within this setting. So the exact route is available.

**Exploratory material (record only)**
- `aniso_lemma.py 11 41`: residuals 0, tooth −221π/2700.
- Hand check of W_aniso:
  - the flat r⁴ term is ½∂∂T̊ · (4π/15)(3δδ), which gives (4π/15)∂^i∂^jT̊_ij;
  - the area factor −r²Ric(θ,θ)/6 gives −(4π/15)(1/3)Ric·T̊. ✓
- `crho_aniso.py 13`, off-default:
  - 52-column residuals 0.081–0.273, joint 0.094/0.254;
  - rk1jet 13; PC ≤ 8.5e-15; CHECKS 1.1e-13.
  - This is consistent with the record.
- `lstsq` uses rcond=None. Normalised noise columns can only lower the residual, so the negative reading is conservative with respect to precision.

**Not verified.**
- The l ≥ 3 argument (C10).
- The completeness of the l = 2 basis and its invariants (3 invariants; E, B, C a frame).
- The SME literature leads.

## Findings
**F8 (major).**
- **Location:** payload src lines 21–23, "fill the five-dimensional tangent space … (checked at the backgrounds below)"; R2 ("stays accurate"); R4a ("tolerance artefact … ill-conditioned"); C3 ("24 backgrounds").
- **Finding.** At seed 8, anisotropic, s=½, one of the payload's own backgrounds, the computed image is 4-dimensional, and this does not depend on the threshold. The cause is a missing constraint redundancy (σ₃₅ = 7.0e-6, against about 1e-16 at the other backgrounds I probed). It is not a tolerance artefact. My r1 F5 statement that "`rank_check.py` … gives 5" was wrong for this case, and I correct it here.
- **Reason.** The manuscript would record a check that does not hold at one listed background. The conclusion (only functions of ρ pass) is still true, but by the exact constant-block argument.
- **Required action (RESEARCHER-DECISION on the wording).** Choose one:
  - (a) **Recommended.** Rest the sentence on the exact constant-block argument (snippet below). Retire the "five-dimensional tangent space" quote-check binding to `rank_check`, or re-bind it to the exact statement.
  - (b) Keep a numerical clause, scoped to "all but one", and add an explanation of why seed 8, s=½ differs (a defective background or a genuine drop in the admissible dimension).

  In both cases, correct R2, R4a and C3 in the record: 17 of the 18 nonconstant backgrounds, cause as found above. Then regenerate the payload, recompute INS and POST and re-run `cert`.

**F9 (minor).**
- **Location:** Remaining open step, "Where the missing ingredient sits" ("So the compensator is not a pointwise edge density at order Λ²"); "What transfers to Problem A" ("also cannot by itself supply").
- **Finding.** These record sentences state the exploratory R6 result without its caveats.
- **Required action.** Qualify both sentences as exploratory and not gatekeeper-verified. They are conditional on:
  - the unscripted l ≥ 3 argument;
  - the unscripted completeness of the {EE, BB, EB, EC, BC} × (ρ, κ, σ) basis, which needs E, B, C to be a frame;
  - the tested two-jets.

  Also note that the residual falls monotonically as the class is enlarged (0.244 → 0.0102 at its minimum). The negative reading is decisive in precision (a gap of more than 10 orders of magnitude over the positive control) but not in coverage. A future item must not treat avenue (1) as closed.

**Closed from r1.**
- F1: sentence deleted ✓.
- F2: the codimension picture is recorded and C8 independently agrees with `jetdep.py`. The rank of 12 is explained under F8 ✓.
- F3 ✓. F4 ✓.
- F5: disclosed, but mischaracterised; superseded by F8.
- F6: adopted ✓.
- F7: declined. That is acceptable, because the range is scoped to the two-jets tested.

## Scope of what is established
**Proved (exact):**
- Lemma W and its fixed-volume variation.
- The 3D conformal identities and the R3 formulas.
- The reduction to δR_Π ∈ span{L₁, L₂}.
- The ℓ² selection at the constant block, which needs no numerics.

**Derived within the class (numerical, exact two-jets):**
- δR_Π ∉ span{L₁, L₂} at 18 + 6 + 16 backgrounds.
- δR_Π, L₁ and L₂ are first-jet functionals of δh_Π (rank 13 generically).

**Bounded no-go (M2).**
- *Class:* item 265's H1–H8 plus the two-jet qualifier; the local expansion; isotropic pointwise c(ω), nowhere zero; order Λ²; ρ-conformal balls and volume.
- *Status:* PROGRAMME-CONDITIONAL. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. Not a breakthrough.

**D5 assessment (RESEARCHER-DECISION from r1).** The choice of avenue (2) is adequate:
- Item 266 already records that a balancing contribution "requires a change of the covariance".
- It is the only route whose output has the ξ-term form of eq:first-law.

Demoting (1) is reasonable as a prioritisation, but rests on exploratory evidence whose coverage is unscripted (F9). Demoting (3)(ii) is acceptable for a tree-level G̃(ω, G). However, an ω-dependent, non-conformal **loop correction** to the emergent metric would be within-core rather than a dictionary change. That relaxation belongs with H4, the Λ² background equation (F-gated), and should be noted there, not labelled STRUCTURAL.

**Open relaxations (ranked):**
1. A covariance change of the state (D5).
2. H4, including a loop-corrected emergent metric (F-gated).
3. Avenue (1), with its coverage made rigorous: script the l ≥ 3 argument and the completeness of the basis.
4. Replica selection at (6,2).
5. The Lorentzian sign (E-gated).
6. Non-pointwise densities, weighted volumes and the two-jet extension.

## Recommended disposition
Revise, then r3:
- apply F8, option (a) recommended;
- correct the record for R2, R4a, C3 and F9;
- regenerate the payload and recompute INS and POST from PRE 85ed18dc… (1,524,996 B), with the anchor unchanged;
- re-run `cert` with a margin check;
- do not integrate r2.

## Corrected snippet
No new physics; it rests on the F6 argument verified above. Replace payload source lines 21–23 (through "…if and only if the") with:
```latex
\emph{Order \(\ell^2\).} About a constant block every constant \(\delta\omega\) that leaves \(\operatorname{Pf}\omega\)
unchanged to first order is one of the directions of the preceding paragraph, and every nondegenerate value of
\(\omega\) is a constant block, so on these directions the values \(\delta\omega(p)\) fill the five-dimensional
tangent space at \(\omega(p)\) of the level set of \(\operatorname{Pf}\omega\). The term of order \(\ell^2\)
therefore vanishes on all these directions if and only if the
```
The next line ("differential of \(c\) at \(\omega(p)\) is proportional to that of \(\rho\). …") and everything after it stay unchanged. No extra assumptions.

**Relevant files**
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\270-b-matrix-subsystem-stationarity\proposal-r2.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\270-b-matrix-subsystem-stationarity\payload_src_r2.tex`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\270-b-matrix-subsystem-stationarity\rank_check_out.txt`
- `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk270r2\s8.py`
- `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk270r2\aniso13.txt`
