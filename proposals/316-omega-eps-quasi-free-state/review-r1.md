VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: first | OPEN: 0/6

## Verdict

The central mathematics (E1 reduction, the `β_ε` creation block, and the mean-number/Hilbert–Schmidt identity) is correct and I re-derived it independently and re-ran the whole pack green, but the package's bounding statement N2 carries numbers that the reproduction pack cannot produce, its "fixed physical |b|" hypothesis class is false in d=2 and d=3, two further numbers are unsourced, one sentence overstates the negative into a divergence, the draft states the mean-number equality without the implementability scope the proposal itself flags, and two of the draft's symbols already mean other things in the problem-ledger appendix.

## Source reading

**Digest + targeted reads. No full scan.** Rule 3(c) is not triggered: this round ships no integration payload (a DRAFT paragraph only), and it changes no definition, no assumption, no scope statement and no status passage in the manuscript — the package's own "Status-label recommendation: None" and "Proposed changes: no payload" are consistent with what I verified against the tree. I therefore did not read every manifest file and do not claim a full scan.

Digest status: `scratch/digest.md` used for navigation only. `make_digest.py --check` prints `DIGEST CURRENT` but is vacuous on this permanently-dirty tree; I re-hashed the anchor file myself rather than relying on it.

Targeted reads performed (all against the working tree, not `HEAD`):
- `chapters/appH-microscopic-proofs.tex` L13–26 (Problem A ledger label), L2757–2774 (`T_w`, the `1_R T 1_R = 0` hypothesis, the covariance assertion), L2896–2935 (the whole item-(ii) `b₂=0` paragraph and the anchor paragraph), L3062–3075 (the `β_ε` collision), L3438–3469 (Problem A missing step, routes (a)/(b)), L3466–3477 (Problem B ledger label), plus grep scans of `C_0`, `J_0`, `β_ε`, `Δ_Π`, `\mathbb K`, `\mathcal O_\epsilon`, `M_\epsilon` across all of `chapters/`.
- `chapters/ch17-agenda.tex` L62–106 and L705–764 (`sec:ch17-done`).
- `reports/routing-316-20261228.md` (full), `reports/graph/a-closure-audit-20261227.md` L140–199, `reports/ledger.md` (grep only, entry 298), `MILESTONE.md` (full), `namcg-book7.tex` L1–30 (geometry).

File pin re-verified directly: `chapters/appH-microscopic-proofs.tex` is 1788675 bytes, CRLF 10714, bare LF 0 — matches the live pin the orchestrator gave me. No unreadable files.

## Claim under review

The package makes five claims about the first-order Gaussian state `ω_ε` on the `b₂=0` slice:

- **E1**: `O_εᵀC₀O_ε = diag(M_ε^{-1/2}, M_ε^{1/2})` with `M_ε = O_εᵀΔ_ΠO_ε`, so the state with the covariances asserted at appH L2766 is exactly `ω₀∘α_ε`.
- **E2**: the creation block relative to the `J₀`-splitting is `β_ε = ½(O_ε − Δ_Π^{1/2}O_εΔ_Π^{-1/2})`, vanishing at `O_ε=1` and at `[O_ε,Δ_Π]=0`.
- **E2b/E2c**: `⟨N⟩ = Tr(Δ_Π^{1/2}β_εᵀΔ_Π^{-1/2}β_ε)`, the Hilbert–Schmidt norm in the *one-particle metric of ω₀*, not the plain Frobenius norm.
- **N1 (bounded negative)**: on sharp-cut lattice realisations the sum grows under refinement at fixed box, in d=1,2,3, and is quadratic in ε.
- **N2 / P1**: the growth is attributed substantially to sharpness of `1_R`; at every finite matrix size the sum is finite, so `ω₀∘α_ε` is quasi-equivalent to `ω₀` there.

**Original target.** This is not a target in itself; it is the rank-4 edge `A.omega-eps-in-B-variable`, which the closure audit records as discharging R-b1(iv) *at first order*, and which the ledger entry 298 lists as "first-order Gaussian state omega_eps" among open avenues. The gating target it serves is Problem A.

Problem A, quoted verbatim from the problem-ledger appendix (`chapters/appH-microscopic-proofs.tex` L16–17, scope qualifier included):

> "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

Problem B, verbatim (L3474–3476):

> "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."

`Status: OPEN. Priority: CRITICAL PATH.` for both. This package closes neither.

## Checks performed

**Reproduction pack — re-run by me, all green, outputs match the pack exactly.**

- `python verify_316.py` from inside the proposal folder: `56 checks, 0 failures`, exit 0. Symplectic eigenvalues min=1, max=1. `[Ξ,1_R]=T_w` relative error 0. P2 reduction errors 1.4e-13, 9.1e-14, 1.6e-13, 9.9e-14. `⟨N⟩=0` for the undeformed state in d=1,2,3. P6 growth factors 3.46 / 3.12 / 3.78. ε-ratio 3.993. Check count decomposes as 9+12+9+8+8+10 = 56, and the controls are 8 (P5) + 3 (P6) = 11, matching the proposal's "eleven controls in all".
- `python scale_316.py`: table reproduced (d=1 0.0262→0.0907; d=2 0.0802→0.2505; d=3 0.2777→1.0507), and I extended it: d=1 to n=128 gives 0.0711, d=2 to n=16 gives 0.4196, d=3 to n=10 gives 1.8848. `ortho_err` 5.6e-16, `xi_antisym_err` 0 throughout.
- `python dep_316.py`: ε-law at (d=1,n=64) = 0.00150156, 0.00600365, 0.053786, 0.567321; consecutive ratios 3.998, 8.959, 10.548 against the pure-quadratic 4, 9, 11.11.

Note: `python -I dep_316.py` fails with `ModuleNotFoundError: No module named 'scale_316'` because `-I` does not put the script directory on `sys.path`. The pack's documented command (`python dep_316.py` from the proposal folder) works. Worth a one-line fix in the pack.

**Independent re-derivations (mine, not the researcher's).**

- `OᵀC₀O = diag(M^{-1/2},M^{1/2})`: from `M^{-1}=OᵀΔ^{-1}O` and `OOᵀ=I`, `(OᵀΔ^{-1/2}O)² = OᵀΔ^{-1}O`; uniqueness of the SPD square root gives the result. `OᵀJ₀O = J_ε` likewise. Verified.
- `β` block: from `H_± = {(f, ±iΔ^{-1/2}f)}`, `f' = ½(F − iΔ^{1/2}G)`, `h' = ½(F + iΔ^{1/2}G)`, giving `α̃ = ½(O + Δ^{1/2}OΔ^{-1/2})` and `β = ½(O − Δ^{1/2}OΔ^{-1/2})`. Matches E2 exactly.
- `[Ξ,1_R] = T_w`: with `P=1_R`, `TP+PT−2PTP`, and the manuscript's L2765 hypothesis `PTP=0`, this is exactly `T`. Verified as an identity, not an approximation.
- **Analytic O(ε²) check of E2b, which pins the weighting and β simultaneously.** Expanding `C_ε` to second order and inserting into `⟨N⟩ = ¼Tr(Δ^{1/2}C_ff) + ¼Tr(Δ^{-1/2}C_gg) − ½N` gives `⟨N⟩ = (ε²/2)[Tr(Ξ²) − Tr(Δ^{1/2}ΞΔ^{-1/2}Ξ)]`. The Shale sum with `β = εβ₁` and `Δ^{1/2}β₁ᵀΔ^{-1/2} = β₁` gives the same expression. Two independent routes, one answer. This is the strongest single piece of evidence in the package and it is not a numerical coincidence.
- **Thermal validation of `mean_number` (new check, outside the suite).** For `C = coth(βε/2)·C₀` the suite's function returns `Σ(c_k−1)/2` to 1.3e-16 at β=0.5 and 2e-16 at β=1.7 — the exact thermal mean number. This validates the left-hand side of E2b independently of the Shale identity.
- **Convention invariance.** `β` and the Shale sum are invariant under `Δ → cΔ`, so the lattice Laplacian's missing `1/a²` is harmless. No finding.
- **Off-default parameter grid (7 points, ε up to 2.0, d up to 3), run to test coverage beyond the suite's defaults.** `(1,24,5,0.9)`, `(1,10,1,0.05)`, `(2,7,2,0.15)`, `(2,5,3,1.2)`, `(3,4,1,0.6)`, `(1,20,4,2.0)`, `(3,6,2,0.25)`. Reduction and `J_ε` errors ≤ 1.5e-13; orthogonality ≤ 5.6e-16; symplecticity ≤ 3.3e-16; `⟨N⟩` vs Shale relative ≤ 3.3e-12. The `β([O,Δ]=0)` null check returns O(1e-13) at every one of them. The identities are not tuned to the default points.

**Controls — teeth test.**

- Control 1 (wrong powers of Δ in β): the swapped weighting gives 0.114037 against the correct 0.01530333, so the control fires with a 7× gap. Teeth confirmed.
- Control 3 (unweighted Frobenius): 0.0306849 against 0.01530333. Fires. Teeth confirmed.
- Control 4 (wrong conjugation order): I measured `max|O J₀ Oᵀ − J_ε| = 0.2262` at (1,8,2,0.3), relative 0.1665; the correct order gives 2.4e-15. Fires decisively. But the proposal quotes "fails by 0.18", which matches neither the absolute nor the relative value at that point, nor at (1,8,2,0.7), (2,6,1,0.3) or (1,12,3,0.7). See M3.
- Control 2 ("wrong sign in β"): the Shale sum is quadratic in β, so a *global* sign flip of β is invisible to it. The control as written mutates to `β⁺ = ½(O + Δ^{1/2}OΔ^{-1/2})`, which is a different mutation and does fire. The genuine sign error is caught instead by P3, which is linear in β (I measured the first-order deviation at 0.031, 0.070 and 0.481 relative at three off-default points, so P3 has teeth). Coverage is adequate; the label on control 2 is misleading.
- Controls 5–8, 9–11: fire as described. Controls 9–11 test the polarity of `mono_inc`, not the computation; they are weak but correctly polarised.
- I independently confirmed the `explore_316.py` failure mode the proposal is worried about: with the wrong mode transform `diag(Vᵀ,Vᵀ)` the identity gives `⟨N⟩=1.384` against the true 0.0153 (it fails loudly, not "to 13 digits by a trace coincidence"), and `⟨N⟩` for the undeformed state comes out 1.286 ≠ 0, so the `⟨N⟩=0` control catches it. See M4.

**DRAFT paragraph.**

- Anchor: the sentence "They do not construct the state ω_ε … and close nothing in Problem~A." I counted it directly in the file: **exactly 1 occurrence**. The draft keeps it in full and inserts after it. Verified.
- Notation scan across all of `chapters/`: `\mathbb K` 0 occurrences, `\mathcal O_\epsilon` 0, `M_\epsilon` 0 — all free. `\beta_\epsilon` **1 occurrence**, appH L3069, where it denotes a *map* composed with `ω₀`. `J_0` occurs at L5745/5759/5761 as a factor of the monodromy product `(PJ_{2n-1})⋯(PJ_0)`. `C_0` at L2911/2913/2914 is the constant-block covariance (the draft is consistent with its immediate context) but also the heat-trace coefficient at L4315/4322/4389/4461 and a relative-bound constant at L5460 — a pre-existing collision the draft inherits, not creates. See M6.
- Margin: I extracted the draft's ```latex fence (2142 bytes) and compiled it twice with `pdflatex -interaction=nonstopmode -halt-on-error` in a scratch document replicating the book's geometry (paperwidth 7in, inner 0.9in, outer 0.45in ⇒ textwidth 5.65in), 11pt, lmodern, microtype, amsmath/mathtools, setspace 1.12, `emergencystretch=2em`. **0 Overfull \hbox**, also across 40 line-position variants and even with `emergencystretch=0`. The two near-width inline formulas the researcher flagged are acceptable as drafted. No compile certificate is claimed for a draft, and none was needed.
- House style: 11 of the 15 `\begin{equation}` blocks in appH are unlabelled, so the draft's unlabelled display is consistent. The draft introduces no labels. Verified.

**Citations and shared tooling — not run, with reasons.**

- `scripts/citecheck.py`: not applicable. The package adds or changes no `.bib` entry, and the draft cites no external work. The Shale–Stinespring criterion is *named* in the proposal but not cited anywhere in the draft, so there was nothing to check and no literature claim to verify. I did not verify any external reference this round.
- `scripts/payload_kit.py selftest` and `cert`: not applicable. There is no payload and no splice this round. No SHA-1 or byte-count comparison against a pack was possible beyond the source-file pin, which I did check directly.

**Milestone assessment (my own judgement, against `MILESTONE.md`).** No trigger fires. Not 1 — no critical-path step is derived; ω_ε is not constructed. Not 2 — the negative is bounded, conditional and range-limited, and the manuscript keeps ω_ε as an open avenue rather than claiming constructibility. Not 3 — I found no previously merged claim that this package shows to be wrong. Not 4 — no label change is proposed. Not 5 — no structural change. **MILESTONE: none.**

## Findings

**M1 — major — `proposal-r1.md` §5 / N2, "the divergence is driven substantially by the sharpness of 1_R".**
*Claim tested:* that smoothing the cut reduces the sum by the quoted factors, with the numbers 0.0118 → 0.0129 → 0.0146 and "factor ~3 at n=32".
*What I did:* read `dep_316.py` in full and re-ran it; then built my own smoothing variants at d=1, ε=0.3, `m = max(1, round(0.1n))`.
*Result:* `dep_316.py` computes smoothing **only at d=3, n=8**, with widths in *sites* (`chi_smooth(n, frac=0.5, s)`), giving 1.05068 → 0.0574414 → 0.0385228 (an 18×–27× reduction). It does not compute anything at d=1, n=32/64/128, and does not hold a physical width fixed. Its logistic-in-sites convention at (d=1,n=32) gives 1.5e-6 (s=1) and 1.2e-7 (s=2) — not "factor ~3". My own linear-ramp variants at fixed physical width give: sharp 0.038599→0.053786→0.071071 (×1.841); W=0.05 0.024876→0.025758→0.028573 (×1.149); W=0.10 0.0097356→0.012495→0.014870 (×1.527); W=0.20 0.000905→0.000945→0.001342 (×1.482). The 0.0118/0.0129/0.0146 triple is in the same ballpark as my W=0.10 run but is not that run.
*Reason:* the numbers appear nowhere in the package or the repository. Hard rule 7.
*Required action:* ship the script that produces them, or strike them and replace with a qualitative statement plus the `dep_316.py` numbers that do exist. Do not integrate N2's quantitative content until then.

**M2 — major — the "fixed physical |b|" hypothesis class is false in d=2 and d=3, and the DRAFT asserts it.**
*Claim tested:* "increases under refinement of any lattice realisation at fixed box and fixed |b| in one, two and three dimensions".
*What I did:* checked the refinement rule `m = max(1, round(0.1n))` against every table row; tested m-sensitivity; ran d=2 at genuinely fixed physical separation.
*Result:* `|b| = m/n`. In d=1: n=16→0.125, 32→0.0938, 64→0.0938, 128→0.1016, 256→0.1016 — approximately fixed, and the m-rounding is immaterial (at n=64, m=5,6,7 give 0.05370/0.05379/0.05360; at n=128, m=12,13,14 give 0.07127/0.07107/0.07082, all within 0.5%). In d=2, `m=1` for n=6,8,12 ⇒ |b| = 0.167, 0.125, 0.083. In d=3, `m=1` for n=5,6,8 ⇒ |b| = 0.2, 0.167, 0.125. Both are **fixed lattice separation with shrinking physical separation**. d=3 cannot be tested at fixed physical |b| at feasible sizes (n=20 with m=2 is N=8000). My own d=2 run at genuinely fixed |b|=0.1 (n=10,m=1 → 0.188481; n=20,m=2 → 0.595763; n=30,m=3 → 1.12124) is monotone increasing, so the conclusion survives a corrected computation in d=2; d=3 is untested at fixed |b|.
*Reason:* the sentence as drafted would put a false description of the evidence into the manuscript. The underlying monotonicity is supported in d=1 and, by my check, in d=2; d=3 supports only the fixed-lattice-separation statement.
*Required action:* restate the hypothesis class per the corrected snippet below. No new mathematics is needed for d=1 and d=2; for d=3 the honest statement is monotonicity at one-lattice-site separation.

**M3 — major — two unsourced numbers.**
(i) §4: "the plain Frobenius norm at d=1,n=8,m=2,ε=0.3 is 0.0179 against the true 0.0153". I computed every natural variant at that point: correct weighting 0.01530333; swapped weighting 0.114037; plain Frobenius `Tr(βᵀβ)` = **0.0306849**; commutator-square 0.367906. Nothing yields 0.0179. The qualitative contrast (Frobenius is the wrong norm) stands; the number does not.
(ii) §"teeth": the wrong-conjugation control "fails by 0.18". I measure 0.2262 absolute / 0.1665 relative at (1,8,2,0.3).
*Required action:* correct 0.0179 → 0.0307 and either give the point and norm for 0.18 or drop the magnitude. Rule 7.

**M4 — major — §5 overstates the negative.**
*Claim tested:* "Unconditional: the Shale sum diverges on the ranges tested, hence ω_ε is not a finite-energy vector state in the ω_0 Fock space on those ranges."
*Result:* the sums do not diverge on a finite range — they are finite and increasing at every finite n (that is P1, which the package states correctly two claims later). "On those ranges" cannot be the domain of a divergence. And at finite N every quasi-free state is a normal state with finite ⟨N⟩, so "not a finite-energy vector state" is false at finite size and only meaningful as a limit statement.
*Required action:* restate as a growth/limit statement: the sum increases monotonically over the computed refinement ranges at fixed box, so the continuum limit, if it exists at all, is not approached from below by a bounded sequence on these realisations; the continuum statement is not established here.

**M5 — major — the DRAFT states the mean-number equality and the quasi-equivalence without the scope the proposal itself assigns to them.**
The proposal's open step 2 correctly records that the continuum Shale–Stinespring criterion is imported, not proved, and the dispatch record (`reports/routing-316-20261228.md`) records that the CCR criterion "must be derived, not cited". But the draft says flatly "the mean number of quanta of ω₀∘α_ε in the Fock space of ω₀ equals Tr(…)" and then "at every finite matrix size it is finite, so ω₀∘α_ε is quasi-equivalent to ω₀ there". As written, the equality reads as a theorem for the continuum state, and the "finite ⇒ quasi-equivalent" inference is the continuum (Shale) argument applied at finite size, where quasi-equivalence does not need it. The conditional step the orchestrator asked me to look for is marked in the proposal but **not** in the text that would be integrated.
*Required action:* scope both sentences to the finite-dimensional setting and say explicitly that the continuum limit of the sum is not taken here (corrected snippet below). If the researcher wants to keep the quasi-equivalence clause, it needs its actual basis stated and referenced, which is new work and belongs in a later round, not in this correction.

**M6 — major — two symbol collisions with the problem-ledger appendix.**
- `\beta_\epsilon`: occurs exactly once in the entire book, appH L3069 — "the change of the state ω₀∘β_ε, β_ε the map above" — where it is an algebra *map*, roughly 140 lines after the anchor and inside the same Problem A ledger section. The draft's `\beta_\epsilon` is a one-particle *matrix*. Integrating as written creates two different `β_ε` in one section.
- `J_0`: occurs at L5745/5759/5761 as a factor of the monodromy product `(PJ_{2n-1})⋯(PJ_0)`. More seriously, inside the very paragraph the draft attaches to, `J_2` and `J^X_2` denote the **Jordan operator** of `x²` (L2897, L2900, L2903, L2929), so `J_0` in that notation system reads as the Jordan operator of another coordinate.
*Required action:* rename both before integration. The corrected snippet below removes `J_0` entirely (the splitting can be referred to descriptively) and writes the creation block as `\beta_\epsilon^{\mathrm{cr}}`. The researcher may pick any free symbols; these are suggestions, not a decree.

**m1 — minor — "is quadratic in ε" is unqualified.** The computed range is ε ∈ {0.05, 0.1, 0.3, 1.0}; the last consecutive ratio is 10.55 against the pure-quadratic 11.11. Say "on the range computed".

**m2 — minor — "increases under refinement of any lattice realisation" is too strong.** Monotone over the tested ranges only (n ≤ 256 in d=1, n ≤ 12 in d=2, n ≤ 8 in d=3). Say "over the ranges computed".

**m3 — minor — "makes its growth sublinear" is a misleading contrast.** The sharp case is also sublinear in n (exponent ≈ 0.44 against ≈ 0.16–0.30 for the smoothed variants I measured); both increase monotonically. The real contrast is the prefactor, not the exponent.

**m4 — minor — `explore_316.py` provenance is misdescribed, and special instruction 2 to the gatekeeper is misleading.** The proposal says the file's transform is `diag(Vᵀ,Vᵀ)` and that the wrong direction "reproduces the identity to 13 digits by a trace coincidence". The shipped file uses `Vhat = block2(N, V_of(d), Z, Z, V_of(d))`, i.e. the correct `diag(V,V)` at line 121. And I measured the wrong transform: `⟨N⟩ = 1.384` against the true 0.0153 — the identity fails loudly — and `⟨N⟩(undeformed) = 1.286 ≠ 0`, so the `⟨N⟩=0` control catches it. There is no 13-digit coincidence to worry about. Fix the description so the next reviewer is not sent looking for a phantom.

**m5 — minor — the draft restates an assertion already in the manuscript.** appH L2766 already asserts the covariance statement that E1 proves. The draft's first half re-asserts it rather than marking it as the identity behind L2766. Under the smallest-text rule this should be phrased as a proof-of, not a second copy of, the existing claim (corrected snippet does this).

**m6 — minor — non-standard referent.** "Keep the notation of the paragraph on the modes with `b₂=0`" matches nothing in the file (0 occurrences) and is ambiguous; house style at L2933 is "the four preceding paragraphs", and item (ii) is the third preceding paragraph relative to the insertion point. Use "item~(ii) of the third preceding paragraph".

**m7 — minor — "verified to 1e-13".** True at the suite's four points; across my seven off-default points the worst relative error is 3.3e-12. Say "to 1e-12 or better across the tested points".

**Positive findings, recorded so they are not lost.** The DRAFT does not assert disjointness anywhere (special instruction 1 respected). The anchor occurs exactly once and is kept in full. No new labels. Margin-clean under a faithful replication of the book's geometry. The `⟨N⟩=0` and `β(O=1)=0` null checks both have teeth at off-default parameters. The ε-quadratic behaviour, the growth factors and the dimension table are all reproducible. The dispatch's scope item — *deriving* the Shale criterion rather than importing it — is not met, and the package discloses that rather than hiding it.

## Scope of what is established

**Derived and verified (established identities, not conditional):**
- `O_εᵀC₀O_ε = diag(M_ε^{-1/2}, M_ε^{1/2})` and `O_εᵀJ₀O_ε = J_ε`, as exact algebraic identities for any real orthogonal `O_ε`. DERIVED.
- The creation block `β_ε = ½(O_ε − Δ_Π^{1/2}O_εΔ_Π^{-1/2})` with its two vanishing cases, DERIVED by hand and confirmed numerically.
- `[Ξ,1_R] = T_κ` exactly, under the manuscript's own L2765 hypothesis `1_R T 1_R = 0`. DERIVED.
- The mean-number identity `⟨N⟩ = Tr(Δ_Π^{1/2}β_εᵀΔ_Π^{-1/2}β_ε)` **at finite matrix size**, verified three independent ways (suite, my analytic O(ε²) cross-check of the weighting, and a thermal-state test of the left-hand side). DERIVED at finite size.

**Conditional / not established:**
- The same identity as a statement about the continuum state. PROGRAMME CONDITIONAL on the Shale–Stinespring criterion, which the package imports and does not derive. Still OPEN.
- The quasi-equivalence of `ω₀∘α_ε` and `ω₀` in the continuum. Not established; not claimed by the corrected text.
- The bounded negative N1 is established **only** within: sharp region projection `1_R`, first order in ε, `b₂=0`, fixed physical box, the specific crossing weight `κ(y) = −½(χ(y)−χ(y+m))`, refinement `m = max(1,round(0.1n))`, and the tested ranges (n ≤ 256 in d=1 at approximately fixed physical |b|; n ≤ 12 in d=2 and n ≤ 8 in d=3 at **fixed lattice separation**). It is a growth statement on those realisations, not a divergence theorem and not a no-go for the continuum. DERIVED within that class; the continuum question remains OPEN.

**Nothing is closed.** Problem A remains `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.` Problem B remains `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.` No label change is proposed or warranted.

**Relaxations that could still favour the infrared / full-GR derivation, ranked.** I am naming which hypotheses of the bounded negative a within-core route could relax; I am not proposing the research.
1. **A different admissible `Ξ` within the manuscript's own class.** appH L2902 admits any real, antisymmetric, bounded `Ξ` with `[Ξ,1_R(J)] = T_w`, including `Ξ_h` with `h` bounded. The package computes exactly one member of that class. Whether another member has a smaller Hilbert–Schmidt norm as the box grows is untested, and it is the only knob that stays entirely inside the core hypothesis rather than changing the regulator. Most promising.
2. **Smoothing with physical width held fixed.** My measurements show the growth prefactor drops by a factor of 4–6 (×1.15–1.53 against ×1.84 over the same refinement range) but monotonicity survives. This weakens the negative without overturning it; it is the knob the package itself identifies, and M1's missing script is exactly the missing evidence for it.
3. **Anisotropic or transverse-only refinement.** The negative is stated for isotropic refinement at fixed box; refining only transverse to `∂R` changes the pair count differently and is untested.
4. **Beyond first order in ε, and `b₂≠0`.** The sum is quadratic in ε, so first order is the leading term and higher orders cannot rescue convergence at small ε; but `b₂≠0` changes the support of `T_κ` (appH L2916–2917) and is a genuinely different regime, not a continuation of this one. Least promising as a route to convergence, most promising as a route to a differently-shaped obstruction.

## Recommended disposition

**Revise, then integrate in round 2 with a payload and a compile certificate.** Do not integrate the round-1 DRAFT as written: M2 and M5 would put a false description of the hypothesis class and an unscoped conditional statement into the manuscript, and M6 would create two `β_ε` and two `J_0` in one ledger section. The mathematics that the DRAFT would record is sound; the defects are all in scope-wording, two numbers, and notation. M1 must be resolved before any N2 content is integrated, but N2 is not in the DRAFT paragraph, so it does not block the paragraph itself.

`RESEARCHER-DECISION` is raised for two choices that do not touch any status, priority or completion label: (a) which free symbols to use for the creation block and the complex structure in place of `β_ε` and `J_0`; (b) whether to ship the smoothing script behind N2's numbers or to strike them and integrate N2 qualitatively. Both favour the infrared derivation: (a) because the notation must survive integration without ambiguity, (b) because a shipped script turns M1 from an unsourced claim into evidence for relaxation 2 above.

## Corrected snippet

No new physics and no new assumptions. Changes: `J_0` removed in favour of a descriptive phrase; `β_ε` renamed `β_ε^{\mathrm{cr}}`; the mean-number equality and the finiteness scoped to finite matrix size with the continuum limit explicitly not taken; the refinement sentence restated to match what was computed; the L2766 assertion marked as proved rather than restated; the house-style referent. The closing status sentence is unchanged from the draft. I compiled this variant in the same scratch harness across six line-position variants: **0 Overfull \hbox**. It still requires a compile certificate when spliced, as the proposal already commits to.

```latex
\paragraph{The state \(\omega_\epsilon\) of the first-order Gaussian operator
(reduction to implementability; first order, \(b_2=0\); not closure).}
Keep the notation of item~(ii) of the third preceding paragraph, with
\(\Delta_\Pi\) the nonnegative Laplacian of \(\Pi\) and
\(\mathcal O_\epsilon=O_\epsilon\oplus O_\epsilon\) on
\(\mathbb K=\mathbb K_f\oplus\mathbb K_\pi\). Let \(C_0\) be the covariance of
the constant-block vacuum and \(M_\epsilon=O_\epsilon^{\mathrm T}\Delta_\Pi
O_\epsilon\). Then \(\mathcal O_\epsilon^{\mathrm T}C_0\mathcal O_\epsilon\) is
the covariance \(\mathrm{diag}(M_\epsilon^{-1/2},M_\epsilon^{1/2})\), which is
the identity behind the covariances asserted above, and relative to the
\(\pm\mathrm i\) eigenspace splitting of the complex structure of that vacuum
the creation block of \(\mathcal O_\epsilon\) is
\begin{equation}
\beta_\epsilon^{\mathrm{cr}}=\tfrac12\left(O_\epsilon-\Delta_\Pi^{1/2}
O_\epsilon\Delta_\Pi^{-1/2}\right),
\end{equation}
which vanishes when \(O_\epsilon=1\) or when \([O_\epsilon,\Delta_\Pi]=0\).
At every finite matrix size the mean number of quanta of
\(\omega_0\circ\alpha_\epsilon\) in the Fock space of \(\omega_0\) equals
\(\mathrm{Tr}\left(\Delta_\Pi^{1/2}(\beta_\epsilon^{\mathrm{cr}})^{\mathrm T}
\Delta_\Pi^{-1/2}\beta_\epsilon^{\mathrm{cr}}\right)\), the Hilbert--Schmidt
norm in the one-particle metric of \(\omega_0\), and it is finite there.
For \(\Xi=[T_\kappa,1_R]\) with \(\kappa\) supported on pairs at separation
\(b\) crossing \(\partial R\) and \(1_R\) the sharp region projection, this sum
is quadratic in \(\epsilon\) on the range computed, and over the ranges
computed it increases under refinement of the lattice at fixed box in all three
dimensions; the refinement keeps the separation at one lattice site in two and
three dimensions, so the physical separation there decreases with the box, and
within one site of \(b\) in one dimension.
This does not construct \(\omega_\epsilon\) as a state on a single Hilbert
space in the continuum, does not take the continuum limit of the sum, does not
treat \(b_2\neq0\) or orders beyond the first, and closes nothing in
Problem~A.
```

Files relied on, absolute paths: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\316-omega-eps-quasi-free-state\proposal-r1.md`, `...\verify_316.py`, `...\scale_316.py`, `...\dep_316.py`, `...\explore_316.py`, `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex`, `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\ch17-agenda.tex`, `C:\Users\redgi\Projects\namcg-lab@gpu\reports\routing-316-20261228.md`, `C:\Users\redgi\Projects\namcg-lab@gpu\reports\graph\a-closure-audit-20261227.md`, `C:\Users\redgi\Projects\namcg-lab@gpu\MILESTONE.md`. My scratch verification scripts are outside the repository at `C:\Users\redgi\AppData\Local\Temp\gk316\` (`gk316_d.py`, `gk316_e.py`, `margin_r2.tex`, `draft_r2.tex`); nothing in the repository was written.