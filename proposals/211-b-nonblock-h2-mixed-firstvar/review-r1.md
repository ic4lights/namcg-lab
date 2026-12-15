VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/0

## Verdict
All six central claims (C1–C6) re-derive correctly by hand and in an exact symbolic check I wrote independently of `jet211`. One sentence in the payload needs a wording fix: the fixed-area witness is defined ambiguously, and under an admissible reading its stated value D[E_s] = −∂₃b/F(0)² is false. The fix needs no new physics, but the bytes, pins and certificate change, so a round is required.

## Source reading
Digest + targeted reads, no full scan.
- **Full scan not required.** 3(a) does not apply because ordinal 135 is not a 5th item. 3(c) does not apply: the payload inserts one conditional paragraph and edits no definition, assumption, scope or status passage.
- **3(d):** I treated `DIGEST CURRENT` as no evidence and re-hashed the live file: `chapters/appH-microscopic-proofs.tex` sha1 b866cbb4acd54416dc0033e81e6f5e2d98f4e978, 1,267,609 B, which matches PRE. `git diff HEAD -- chapters` is empty in the current tree, so the 208–210 integrations appear to be committed now. This does not affect the review.
- **Passages read in full from the live tree:**
  - Problem B ledger label, body and Missing step (appH L2090–2148).
  - The whole run L2550–2707: the order-Λ² closer; the block-class modular flow; rotation-covariant directions with δρ=0 and the reflection P; Dirichlet-to-Neumann / connection-sector area response; Gauss-law edge; edge integral; the item-165 Σ-data paragraph; the item-207 sector-mixture paragraph; the "Nearest published statements" anchor paragraph.
  - Presentation A in the Poisson limit (L4790–4870: E_s, 𝓑_σ, X).
  - X as a torsion invariant (L4984–4996).
  - ch17 L121–137 (Problem B) and L640–712 (order of work, finished criterion).
- **Also read:** review-207-r2 (scope and open avenues), review-165-r2 (scope and avenues), ledger ## 207 (L5830ff) and the ## 165 header (L3244).
- **Unreadable files:** none.

## Claim under review
On the item-165 radial block class (Poisson limit, Gaussian order, one loop, α=1, Euclidean section, Θ¹²=1/F(r²), Θ³⁴=1/b(x³,x⁴), Σ={x¹=x²=0}), along the exact Poisson family ω_t = ω̄ + t dϖ:

- **C1:** D[X] = −D[tr BB] = 2∂ln b·∂(δa/b²) for every first-order δω.
- **C2:** For closed δω with δρ=0, D[E_s] = −4F′F⁻³δa + ¼∂ln b·∂(δa/b²) − (d₄∂₃b − d₃∂₄b)/(2F²). The d-term is not fixed by δa; a fixed-area witness is given.
- **C3:** A nonconstant δa/b² needs mixed components. A rotation-invariant witness has D[X] = 4∂₃b/b.
- **C4:** In the weighted datum the tangential coefficient is (N_tot − 8κ_X)/4 = (N_s − 6)/4, stated at n_D=0.
- **C5:** Integrated forms: the κ_X channel gives −κ_X∫R_Σδa, and the d-term integrates to −∫b curl d.
- **C6:** For constant b, the 165/207 proportionality extends to every closed δρ=0 direction.

**Original target:** Problem B Missing step, i.e. derive δS_D = 0 for fixed-volume (tensor-block) variations from the microscopic dynamics, together with the area term and its relation to the emergent metric.

Ledger label, verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."

ch17: "CRITICAL PATH; OPEN." B is fifth in the dependency order. A derivation of B that invokes Assumption dictionary is DERIVED only after Problem A.

The critical-path set re-derived from ch17 L650–712 together with the ledger is A, B, C, D1, E, F, G-derived and N; H, I and J are optional. This matches the dispatch, with no discrepancy.

## Checks performed

**Hand re-derivation (direct verification).**
- **C1.** Θ̄ is block-diagonal, so δΘ³⁴ = −Θ̄³⁴δω₄₃Θ̄³⁴ = δω₃₄/b² for any δω, at every point.
  - At Σ only ∂_γΘ̄³⁴ is nonzero, because ∂_iΘ̄¹² ∝ x^i.
  - δG_γγ′ = −2bδω₃₄δ_γγ′, since δG₃₄ = 0 exactly. Hence δa = −2bw with w = δω₃₄.
  - The two pieces give D[X] = −4w|∂b|²/b³ + (−4∂b·∂w/b² + 8w|∂b|²/b³) = 2∂ln b·∂(−2w/b). This is the claimed formula.
  - tr BB = −X follows from ΘGΘᵀ = Θ(ΘᵀΘ)⁻¹Θᵀ = 1, which holds for any invertible antisymmetric Θ.
  - Neither closedness nor δρ=0 is used.
- **C2.**
  - δρ = −bδω₁₂ − Fδω₃₄ gives δω₁₂ = Fq with q = −w/b.
  - From G⁻¹ = −Θ²: δG^{ij} = 2q/F²·δ and δG^{γγ′} = −2q/b²·δ.
  - δG^{iγ} = −(Fb²)⁻¹J_{ik}δω_{kγ} − (F²b)⁻¹δω_{iγ′}J_{γ′γ}.
  - The closedness component (1,2,γ) gives J_{ik}∂_iδω_{kγ} = −∂_γδω₁₂. Hence ∂_iδG^{iγ} = ∂_γq/b² + ε_γ/(F²b), with ε = (d₄, −d₃).
  - Background value: Ē_s = −2F′/F³ − ½b⁻²Δln b + ¼b⁻²|∂ln b|².
  - Assembling δa·Ē_s + b²δE_s: the Δln b terms cancel (−q + q) and the |∂ln b|² terms cancel (½ − 2 + 2 − ½).
  - What remains is −8b²qF′/F³ + ½∂ln b·∂q − (d₄∂₃b − d₃∂₄b)/(2F²), which is (E).
- **C3.**
  - The closedness identity is correct.
  - Witness: δω₁₂ = 2∂_s(sA) = x³F and δω₃₄ = −bx³, so the first-order δρ vanishes identically.
  - δω_{i3} = −(Jx)^i∂₃A, which is nonzero off Σ. d₃ = ∂₁(x²g) − ∂₂(x¹g) = 0, d₄ = 0, and δa/b² = 2x³.
- **C4.** N_tot − 8κ_X = N_s + 2 − 4n_D − 8 + 4n_D = N_s − 6.
- **C5.**
  - Integrating by parts, ∫2∂ln b·∂u = −2∫uΔln b = ∫R_Σδa, using R_Σ = −2b⁻²Δln b for the metric b²δ.
  - The curl identity is correct.
  - The (N_s − 6)/8 factor is correct.
- **C6.** Immediate from ∂b = 0.
- **Consistency with 207.** On the block-diagonal path δa/b² = −2Q(0) is constant on Σ, so D[X] = 0 and d_γ = 0, which reproduces 207. Nothing in 207 is contradicted or widened.
- **Rotation-average sentence.** This is valid for pointwise linear data at Σ that are invariant under the joint rotation.

**My own exact symbolic check** (`C:\Users\redgi\AppData\Local\Temp\claude\s\770595257545\scratchpad\gk211\indep.py`; does not use `jet211`).
- Setup: F with an r⁴ term and b with a full 2-jet. δρ=0 is imposed exactly by integrating ϖ₂ in x¹, and the first-order Θ_t is used.
- Results:
  - Seeds 11, 23 and 101 give D[X], D[trBB] and D[E_s] equal to the predictions exactly, with nonzero d_γ, δa and tang.
  - Rotation witness: D[X] = −6/5 = 4b₃/b₀, d = 0.
  - Fixed-area witness: δa = 0, D[X] = 0, and D[E_s] matches the formula with d₄ = 2.
- Coverage limits: this is a check at the origin on polynomial jets, not a proof. The hand derivation above is the proof.

**Reproduction pack** (all script hashes match the pack: ca9eaf6b, 4ac039dd, 0b9855e7, 35671c14, a74ca1ef, bebefc55).
- `verify211_sym.py`: `VERIFY211-SYM PASS`, all three formulas True, controls [True, True, True]. It took 203 s, not the stated ~145 s, but stayed within the cap.
- `verify211.py` default: `CONTROLS fired=22 dead=0`, `PASS=39 FAIL=0`. Witness values 2 and −32/9; fixed-area values −1/2 and 16/75, as stated.
- `verify211.py` off-default (seed 424242, four new backgrounds): `CONTROLS fired=22 dead=0`, `PASS=39 FAIL=0`.
- `payload_kit.py selftest`: PASS, 23 controls fired.
- `make211_r1.py`: all GUARD lines clean and all 22 `CTRL-FIRED`. PRE, INS (744236a0…, 6,320 B, CRLF=37) and POST (434721857b…, 1,273,929 B) all match.
- `test_pins_r1.py`: `ALL PINS VERIFIED`.
- `cert211_r1.py`: `CERT PASS`, rc [0,0,0,0], 555 pages, 0 undefined and 0 multiply defined, Overfull total 1, none above 2 pt, max 0.220 pt; `CERT211-R1 PASS`.

**Independent splice recomputation** (my own script). SRC 42c2ae4e (6,282 B, LF only) becomes INS 744236a0 (6,320 B, 37 CRLF, ends CRLF CRLF, no lone CR or LF).
- The two-line anchor occurs once.
- POST = 434721857bd11454da5687fd33833e85ca4d281c, 1,273,929 B, delta +6,320. It is byte-equal to `appH-spliced-r1.tex`.
- The insert follows the item-207 closer plus a CRLF blank line.

**Backslash integrity.**
- Byte-safe counts: `\rho` 12, `\bar` 4 (`\bar\omega` 1, `\bar\Theta` 3).
- 0 control bytes (no 0x08, 0x0C, 0x09 or bare CR) and 0 non-ASCII bytes.
- Injecting `\rho`→CR and `\bar`→0x08 makes both `pk.escape_survival` and the control-byte check fire; the clean source passes.
- My own first hygiene script lost backslashes through the shell heredoc, which is the same failure mode the researcher disclosed. I redid the check with `bytes([92])`.

**Closers and status tokens.**
- B closer count goes from 11 to 12. PROGRAMME CONDITIONAL appears only inside the closer.
- 0 `Status:` and 0 CRITICAL tokens.
- No `\label` and no `\cite`. The references `ass:dictionary`, `ass:emergent-op` and `ass:EE` resolve (kit guard; cert shows 0 undefined).

**PDF closer count (11 vs 12).** Confirmed as a text-extraction artifact. "Problem B remains (any)" occurs 12 times in the PDF text, and the new own-closer is present once.

**Path and sign checks.**
- ω_t = ω̄ + t dϖ is closed for all t, so Θ_t is Poisson wherever it is invertible. No block-diagonal path is reused.
- The N₁₃₄ sign is never used: only closedness components (1,2,γ) and, in my check, (i,3,4) enter.

**Literature.** None cited and none needed.

## Findings

1. **Severity: minor (required).**
   - **Location:** payload, scalar-channel block: "by adding to \(\varpi_2\) the terms that restore \(\delta\rho=0\)".
   - **Finding:** The witness is not uniquely defined. Adding c·x²x⁴ to ϖ₂ keeps the direction closed, keeps δρ=0, and keeps δa=0 on Σ, but shifts d₄ by −c. With c=2 one gets D[E_s] = 0 exactly; I checked this exactly with `indep_fa2.py`, seed 23. So the asserted value −∂₃b/F(0)² holds only for the natural choice. That choice is the term divisible by x¹, which is what `verify211.py`'s `fixed_volume` adds.
   - **Required action:** apply the Corrected snippet and regenerate SRC, INS, POST, pins and the certificate.
2. **Minor (informational, no action required).**
   - **Location:** cert.
   - **Finding:** The 0.22 pt overfull box is new: the baseline at item 210 was total 0. It is below the 2 pt threshold, so it complies with the 2026-11-26 directive.
   - **Optional action:** if the researcher regenerates anyway, the wide weighted-datum display could be split.
3. **Minor (optional, not required).**
   - **Location:** integrated d-term.
   - **Finding:** While verifying, I found that the closedness component (i,3,4) gives curl d = Δ_⊥δω₃₄ on Σ. The integrated d-term is therefore −∫bΔ_⊥δω₃₄, a transverse second jet of the area-type density. This is invariant under the ambiguity in Finding 1: curl d = 2 in both of my witness variants.
   - **Optional action:** the researcher may record this as a sharper reading of "δa does not determine". It is not a condition of acceptance.
4. **Note on value (no action).**
   - **Finding:** This is not a widening of the item-207 class. 207 is a bounded no-go on block-diagonal mixtures; this package gives positive, exact first-order data along genuinely Poisson fixed-volume tensor-block directions, which is the class the Missing step names. It locates κ_X in the first-order datum as −κ_X∫R_Σδa, and it exhibits a fixed-area scalar datum that any stationarity mechanism would have to cancel.
   - **Caveat:** these are density-level Σ-data. The connection sector carries the κ_X channel at n_D=0. At constant Θ̄ every nonconstant δρ=0 rotation-invariant direction already breaks P for the connection sector (recorded at L2581). Whether any direction with D[X] ≠ 0 on these backgrounds has an established connection-sector reduced density matrix is open. The payload's reflection caveat states this accurately and does not overclaim.
   - **Assessment:** derivation-grade conditional input; routine; not a breakthrough.

Earlier findings: none (round 1).

## Scope of what is established
- **Proved, conditional on the item-165 class:**
  - Scope: Poisson limit, Gaussian order, one loop, α=1, Euclidean section, radial block background, first order in t at Σ, endomorphism part only, weights at n_D=0.
  - Claims C1–C6, plus rotation invariance of the pointwise data.
  - Classification: PROGRAMME-CONDITIONAL; nothing is DERIVED for Problem B.
- **Not established:**
  - that these are the first-order entropy variation of the connection sector along P-breaking directions;
  - any stationarity of S_D;
  - the area term relative to the emergent metric;
  - the other log-order terms (Σ curvature, bundle curvature, edge and holonomy terms, the conical delta);
  - non-radial backgrounds, second order, Dirac weights, the Lorentzian section.
- **Assumptions still used:** Assumption dictionary (wedge chart) and Assumption emergent-op (identification of the wedge with a region of the emergent spacetime).
- **Status:** Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change.

**Open avenues, ranked:**
1. The complete first-order log-order Σ-functional along these mixed directions. Test whether the intrinsic-curvature Σ term combines with −κ_X∫R_Σδa, and whether the d-term, i.e. ∫bΔ_⊥δω₃₄, cancels against edge or extrinsic terms.
2. The connection-sector reduced density matrix along P-breaking directions on nonconstant backgrounds, i.e. the doubling prescription with a heat kernel that is not fibre-diagonal. Without this, the κ_X datum has no entropy reading.
3. Whether a direction with D[X] ≠ 0 that preserves P for the connection sector exists on nonconstant b. Such a direction would bypass avenue 2.
4. Non-radial F, which adds a (12)-channel.
5. Dirac weights per gluing (gated on A / Assumption EE).
6. Second order in t.

## Recommended disposition
Revise with the exact one-phrase change below, regenerate SRC, INS, POST, pins and the certificate, and resubmit. Round 2 should only need the new byte pins checked and the snippet compared. Anchor, placement, closer and labels are otherwise verified.

## Corrected snippet
No extra assumptions. In `payload_src_r1.tex`, replace

`by adding to \(\varpi_2\) the terms that restore \(\delta\rho=0\) has`

with

`by adding to \(\varpi_2\) the term that vanishes at \(x^1=0\) and restores \(\delta\rho=0\) has`

This term is unique: it is h = −(2b)⁻¹∫₀^{x¹}F(s² + (x²)²)(s² + (x²)²) ds. It gives d₃ = 0 and d₄ = 2(1 + x³) on Σ, so D[E_s] = −∂₃b/F(0)² at the origin.

Files referenced:
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\211-b-nonblock-h2-mixed-firstvar\proposal-r1.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\211-b-nonblock-h2-mixed-firstvar\payload_src_r1.tex`
- `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex`
- `C:\Users\redgi\AppData\Local\Temp\claude\s\770595257545\scratchpad\gk211\indep.py`
- `C:\Users\redgi\AppData\Local\Temp\claude\s\770595257545\scratchpad\gk211\indep_fa2.py`
- `C:\Users\redgi\AppData\Local\Temp\claude\s\770595257545\scratchpad\gk211\verify211_off.py`
- `C:\Users\redgi\AppData\Local\Temp\claude\s\770595257545\scratchpad\gk211\post.py`

END OF REVIEW 211-r1
