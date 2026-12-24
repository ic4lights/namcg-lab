# Proposal 270-b-matrix-subsystem-stationarity, round 3

## Result

Round 3 addresses review-r2 (ACCEPT WITH REQUIRED REVISIONS | M2 | RESEARCHER-DECISION | improving | OPEN 0/1). The claims are the same as in r1/r2. One payload sentence changes: the order-ℓ² sentence now rests on the exact constant-block argument instead of a numerical check. That check fails at one of the listed backgrounds (F8). The record is corrected for R2, R4a and C3 (F8). The exploratory sentences in "Remaining open step" are qualified (F9). The ranked avenues now follow review-r2, including its D5 note on a loop-corrected emergent metric.

**Established or derived within the class (unchanged, re-verified by the gatekeeper in r1/r2):**
1. **Lemma W.** For geodesic balls of a smooth 3-metric and any smooth weight c: ∫_{∂B_ℓ} c dA = 4πℓ²c(p) + ℓ⁴[(2π/3)Δc − (2π/9)cR](p) + O(ℓ⁶). The fixed-volume first variation, with c unchanged to second order at p, is −(2π/15)ℓ⁴c(p)δR_Π + (2π/3)ℓ⁴(δΔ)c + O(ℓ⁶).
2. **Lemma R (order ℓ²), now resting on the exact argument only.**
   - About a constant block, every constant δω with ∂Pf·δω = 0 is admissible exactly: it is closed, has δρ ≡ 0 and has δ𝔍 ≡ 0.
   - Every nondegenerate value of ω is a constant block, and ∇Pf·ω = 2Pf ≠ 0. So these directions fill the 5-dimensional tangent space of the level set of Pf.
   - Hence an isotropic coefficient that depends only on the value of ω passes order ℓ² iff it is a function of ρ.
   - This is now scripted exactly in `exact_tangent_r3.py`.
3. **Reduction.** Take c = c₀e^{F(ln ρ)}, with balls and volume taken in e^{2ψ(ln ρ)}G. Then fixed-volume stationarity at ℓ⁴ is equivalent to δR_Π(p) ∈ span{L₁, L₂}.
4. **Bounded obstruction (numerical, on exact two-jets).** The relative distance of δR_Π(p) from that span is 0.244 to 0.708 at the 18 tested nonconstant backgrounds. The ρ-part is not in the span either. No such coefficient (c nowhere zero), with any ρ-conformal ball prescription, supplies item 266's compensator.

**Record correction (F8).** About nonconstant backgrounds, the numerical image of δω(p) is 5-dimensional at **17 of the 18** nonconstant backgrounds. At seed 8, anisotropic, s = ½, it is numerically **4-dimensional**.
- **Cause.** A missing constraint redundancy: the 35 × 136 constraint matrix has full rank 35 there, with smallest relative singular value σ₃₅ = 7.0e-6, whereas elsewhere σ₃₅ ≈ 1e-16. The nullity is correspondingly 101, against 102 at the neighbouring backgrounds.
- **Not a tolerance artefact.** The nullity does not depend on the threshold, and the fifth singular value of the image (1.19e-11) is round-off amplified by the conditioning.
- My r2 statement calling it a tolerance artefact is withdrawn. The payload no longer relies on the numerical check.

Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. Nothing is closed.

## Target and status

- **Problem.** Problem B, appH `sec:status-B`. Live appH sha1 85ed18dc29cb0a38d499d0f9831d4d2f8344acca, 1,524,996 B, re-hashed this round and equal to the PRE pin. `make_digest.py --check`: DIGEST CURRENT.
- **Ledger label (verbatim).** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **ch17 (L121-138).** "CRITICAL PATH; OPEN." Closure requires three things:
  - fixed-volume variations of the tensor (non-conformal) block, derived from the microscopic action;
  - a specified map g⁽⁰⁾ ↦ g;
  - no already-existing metric.
- **Critical-path set.** A, B, C, D1, E, F, G-derived, N (unchanged; it agrees with review-r2).
- **Original target.** Derive δS_D = 0 for the allowed fixed-volume variations from the microscopic dynamics. Establish the area contribution and its relation to the emergent metric, without presupposing that metric.
- **Dependencies.**
  - ass:EE, def:rhoD and def:allowed;
  - Problem A (the nonconstant-Θ subsystem; author-parked);
  - Problem F (the value of c);
  - Problem E (the Lorentzian sign).
- **Discrepancies.** None new.
- **Classification.** PROGRAMME-CONDITIONAL. Not DERIVED for Problem B.

## Source reading

**Digest + targeted reads.**
- Re-read this round:
  - review-r2.md and proposal-r2.md in full;
  - appH L3561-3572 (item 265's setting: ρ = |Pf ω|, 𝔍, G = ωᵀω);
  - appH L3700-3714 (item 266's use of constant-block directions with δρ = 0, and the anchor).
- The r1/r2 targeted reads and the gatekeeper's coverage carry over. appH was re-hashed and is unchanged.
- No definition, assumption, scope or status passage changes, so 3(c) is not triggered. No file was unreadable.

## Research and reasoning

R0, R1, R3, R5 and R6 of r1/r2 stand except where corrected below.

### R2 (corrected, F8). Lemma R rests on the exact constant-block argument

Item 265's setting (appH L3563-3566) has ρ = |Pf ω| and 𝔍^ν = ρ⁻¹∂_μ(ρG^{μν}). Let ω₀ be constant and nondegenerate, and let δω be constant.
- dδω = 0 trivially.
- 𝔍 is built from derivatives of ρG, so 𝔍[ω₀ + tδω] ≡ 0 for all t. Hence δ𝔍 ≡ 0.
- δρ = sign(Pf ω₀)·∇Pf(ω₀)·δω.

Write Pf = ω₀₁ω₂₃ − ω₀₂ω₁₃ + ω₀₃ω₁₂. Then:
- **Euler identity.** ω·∇Pf = 2Pf. So ∇Pf(ω₀) ≠ 0 whenever Pf(ω₀) ≠ 0.
- Moreover |∇Pf|² = |ω|² in components.
- Hence ker ∇Pf(ω₀) is exactly 5-dimensional, and on it δρ = 0.
- A linear form on Λ² that vanishes on that kernel is a multiple of ∇Pf(ω₀), and therefore of dρ.

Every nondegenerate value is the value of a constant block, which is a background in item 265's setting. Item 266 (L3705-3706) already uses constant-block directions with δρ = 0 within this setting. So the order-ℓ² condition 4πℓ²δc(p) = 0 on all admissible directions forces dc(ω(p)) ∝ dρ(ω(p)) at every nondegenerate value. A coefficient that depends only on the value of ω is therefore a function of ρ (level sets of Pf are connected; r2 R2).

**Scripted exactly (`exact_tangent_r3.py`, sympy).**
- E1, the Euler residual, is 0.
- E2, |∇Pf|² − |ω|², is 0.
- At 6 random rational nondegenerate ω₀: rank ∇Pf = 1 and dim ker = 5; δρ = 0 and 𝔍 = 0 on the kernel; the annihilator is 1-dimensional and parallel to ∇Pf.
- Teeth: the Euler identity with factor 1 fails, and at ω₀ = 0 the kernel is 6-dimensional.

This is the content of the review-r2 corrected snippet, now in the payload verbatim. As in r2, the ℓ² selection largely restates the manuscript's constant-block observation. It is a constraint, not progress on Problem A.

### R4a (corrected, F8). The rank of δω(p) about nonconstant backgrounds

Withdrawn from r2: "a tolerance artefact … ill-conditioned (nullity 101)". The corrected account, following the gatekeeper's independent probe (`scratchpad/gk270r2/s8.py`) and consistent with my saved outputs, is this.

- At **17 of the 18** nonconstant backgrounds, the image of δω(p) on the admissible space is numerically 5-dimensional. `rank_check_out.txt` shows five singular values ≥ 0.136 relative, and the annihilator of the image equals ∇Pf to 1 − |cos| ≤ 5.6e-16.
- At **seed 8, anisotropic, s = ½** the image is numerically **4-dimensional**.
  - The cause is a **missing constraint redundancy**. The 35 × 136 constraint matrix has full rank 35, with σ₃₅ = 7.0e-6 relative, whereas at seed 8 s = 1, seed 8 s = 1/10 and seed 5 s = ½ the 35th singular value is about 1e-16 (a generic redundancy).
  - My own output agrees. The admissible nullity there is 101 (`crho_span_out_8.txt` and `crho_aniso_out_8.txt`), against 102 at the other seed-8 nonconstant backgrounds.
  - The fifth singular value of the image, 1.19e-11 ≈ 1e-16/7e-6, is round-off amplified by the conditioning. Thresholds of 1e-9, 1e-11 and 1e-13 give the same nullity.
- **Consequences.**
  - `rank_check_out.txt`'s summary phrase "image rank 5" is wrong at that background. The pinned script is not edited; this record supersedes the phrase.
  - The same phenomenon gives rk1jet = 12 there (C8 record).
  - C8 is not threatened: δR_Π lies in the 1-jet span to ≤ 6.2e-14 there as well.
  - The span-test range 0.244-0.708 is not affected (that row gives 0.3316; the endpoints come from seeds 21 and 5).
  - The payload's order-ℓ² sentence no longer cites any numerical check (F8 (a)).
- Whether seed 8, s = ½ is a defective two-jet (an accidental loss of the generic redundancy) or a genuine drop in the admissible dimension at that background is **not determined**. Nothing in the payload depends on it.

### R6 (exploratory, record only; F9 caveats made explicit)

The content is unchanged from r2 R6. The reading is now qualified as follows.
- It is **exploratory and not gatekeeper-verified.** The gatekeeper re-ran `crho_aniso.py 13` and found it consistent, but did not verify the two premises below.
- It is conditional on:
  - (i) the **unscripted** l ≥ 3 argument (C10);
  - (ii) the **unscripted** completeness of the {EE, BB, EB, EC, BC} × (ρ, κ, σ) basis, which needs E, B and C to form a frame and the three invariants to be complete;
  - (iii) the tested two-jets.
- **The residual falls monotonically as the class enlarges**, as the minima over the 18 backgrounds show:
  - 0.244 for {L₁, L₂};
  - 0.141 with constant-coefficient EE, BB, EB;
  - 0.0644 with ρ-dependent coefficients;
  - 0.0190 with (ρ, κ)-dependent coefficients;
  - **0.0102** with all 52 columns.

  The negative reading is decisive in **precision**: the gap is more than 10 orders of magnitude over the positive control (≤ 1.8e-14). It is **not** decisive in **coverage**. A larger or differently organised pointwise class could lower the residual further. **Avenue (1) is not closed.**

### D5 note from review-r2 (adopted)

An ω-dependent, non-conformal **loop correction** to the emergent metric is within-core. It does not change the dictionary: G stays the tree-level dictionary metric, and the correction is part of the effective dynamics at order Λ². It is therefore not STRUCTURAL. It belongs with H4, the background equation at order Λ², which is F-gated, and is recorded there in the ranked list below.

My r2 classification of (h4)(ii) as "STRUCTURAL" is narrowed to the **tree-level** identification of the emergent metric with a G̃(ω, G) ≠ G. That remains a dictionary change and is not pursued.

### Literature

Unchanged. No citation enters the payload. The SME leads remain **not independently verified**.

### Comparison with the original target

Nothing derives δS_D = 0. The package removes isotropic, pointwise, ρ-conformal configuration-dependent area coefficients as the compensator.

## Claim classification

| # | Claim | Class |
|---|---|---|
| C1 | Lemma W and its fixed-volume variation | established (exact, verified) |
| C2 | 3D conformal identities; R3 formulas (as corrected in r2) | established |
| C3 | Admissible δω(p) fill ker ∂Pf | **established exactly about every constant block** (`exact_tangent_r3.py`; review F6/F8). About nonconstant backgrounds: numerically at **17 of the 18**; numerically 4-dimensional at seed 8, anisotropic, s = ½, through a missing constraint redundancy (σ₃₅ = 7.0e-6), not a tolerance artefact. Record only; the payload does not use the nonconstant check |
| C4 | Lemma R (the ℓ² selection of functions of ρ) | established (exact, constant-block argument) |
| C5 | Reduction to δR_Π ∈ span{L₁, L₂} | established |
| C6 | δR_Π ∉ span (0.24-0.71); the ρ-part ∉ span | derived within the class (numerical, exact two-jets, 18 backgrounds) |
| C7 | No such coefficient with a ρ-conformal prescription supplies the compensator | conditional (item 265 class H1-H8 plus the two-jet qualifier; local expansion; isotropy; order Λ²; c nowhere zero) |
| C8 | δR_Π, L₁ and L₂ are first-jet functionals of δh_Π (rank 13; 12 at seed 8, aniso, s = ½, for the same cause as C3) | derived within the class (numerical) — record only |
| C9 | Lemma W_aniso | established (exact sympy) — record only |
| C10 | l ≥ 3 harmonics do not enter at ℓ⁴ | conditional argument, **unscripted** — record only |
| C11 | Pointwise c(ω, N): residual 0.0102-0.162, decreasing monotonically with the class | EXPLORATORY, not gatekeeper-verified; conditional on C10, the unscripted basis completeness and the tested two-jets; decisive in precision, not in coverage — record only |
| C12 | (h4)(i)/(ii) remarks | conjecture-level remarks — record only |
| C13 | A matrix subsystem's Λ² term has the form ∫c dA | conjecture/mechanism |

## Proposed changes

### `chapters/appH-microscopic-proofs.tex` (only file)

- **Anchor** (unchanged; exactly once, at PRE L3715): `\paragraph{The interface-deformed cone operator (model classification; not closure).}`
- **Operation.** Insert the payload immediately before the anchor, after item 266's paragraph and its blank line: `pre.replace(anchor, payload + anchor, 1)`. Nothing is replaced.
- **Labels and citations.** No new label. The only `\ref` is `ass:EE`, defined once. No citation.
- **PRE.** sha1 85ed18dc29cb0a38d499d0f9831d4d2f8344acca, 1,524,996 B (re-hashed).
- **INS.** `payload_r3_crlf.tex`: sha1 **251eca5e2ea5082b38f052bd0785995fdd7c571e**, **4,439 B**, 53 CRLF, 0 bare LF, 0 bare CR, ASCII, no BOM.
- **POST.** sha1 **c1a420e0758fbd852f11d827b71462e728be3045**, **1,529,435 B**. The payload occupies L3715-3767 and the anchor moves to L3768. POST was recomputed independently without the kit (`post_check_r3.py`) and is identical. It must equal `appH-spliced-r3.tex`.
- **Stale passages elsewhere.** None.

**r2 → r3 diff (payload source).** Every other line is byte-identical; the generator asserts this.

| r2 source lines | r3 source lines | change | finding |
|---|---|---|---|
| 21-23: "\emph{Order \(\ell^2\).} On the directions of the preceding paragraph the values \(\delta\omega(p)\) fill the / five-dimensional tangent space … (checked at the / backgrounds below). The term of order \(\ell^2\) therefore vanishes on all these directions if and only if the" | 21-25: "\emph{Order \(\ell^2\).} About a constant block every constant \(\delta\omega\) … / … / … fill the five-dimensional / tangent space at \(\omega(p)\) of the level set of \(\operatorname{Pf}\omega\). The term of order \(\ell^2\) / therefore vanishes on all these directions if and only if the" | review-r2 §Corrected snippet, byte-equal (514 B, extracted from review-r2.md by the generator) | F8 (a) |
| — | — | source 9c119bb4… 4,204 B → 6a9f6374… 4,385 B; INS a494d01b… 4,256 B → 251eca5e… 4,439 B; POST 0e31d244… 1,529,252 B → c1a420e0… 1,529,435 B | — |

```latex
\paragraph{Configuration-dependent area coefficients and the \(\LUV^2\) defect (derivation within the class; bounded obstruction; not closure).}
The preceding paragraph takes the coefficient \(c\) of \(A_G(\partial D)\) constant. A subsystem regulated by the
matrix algebra need not give a constant coefficient: the \(G\)-volume per matrix state, \((2\pi)^2\rho\), varies
about nonconstant backgrounds, and the paragraph on locality of the \(\LUV^2\) term records the form
\(\int_{\partial D}c\,\mathrm dA_G\) for proper-time limits that enter pointwise. Keep the setting, the balls and the
directions of the preceding two paragraphs, and let \(c\) be a smooth function of the value of \(\omega\) that does
not depend on the normal of \(\partial D\). For geodesic balls of a smooth three-metric and every smooth \(c\),
\[
  \int_{\partial D}c\,\mathrm dA=4\pi\ell^2c(p)
  +\ell^4\Bigl(\frac{2\pi}{3}\,\Delta c-\frac{2\pi}{9}\,c\,R\Bigr)(p)+O(\ell^6)
\]
(Riemann normal coordinates), so that at fixed volume, along a direction for which \(c\) is unchanged to second order
at \(p\),
\[
  \delta\int_{\partial D}c\,\mathrm dA_G\Big|_V
  =-\frac{2\pi}{15}\,\ell^4c(p)\,\delta R_\Pi(p)+\frac{2\pi}{3}\,\ell^4\,(\delta\Delta)c\,(p)+O(\ell^6),
\]
with \(\delta\Delta\) the first-order change of the Laplace--Beltrami operator of the metric induced on \(\Pi\).
If \(c\) changes at \(p\), the term \(4\pi\ell^2\delta c(p)\), of lower order in \(\ell\), is added.

\emph{Order \(\ell^2\).} About a constant block every constant \(\delta\omega\) that leaves \(\operatorname{Pf}\omega\)
unchanged to first order is one of the directions of the preceding paragraph, and every nondegenerate value of
\(\omega\) is a constant block, so on these directions the values \(\delta\omega(p)\) fill the five-dimensional
tangent space at \(\omega(p)\) of the level set of \(\operatorname{Pf}\omega\). The term of order \(\ell^2\)
therefore vanishes on all these directions if and only if the
differential of \(c\) at \(\omega(p)\) is proportional to that of \(\rho\). Among coefficients that depend on the
value of \(\omega\) alone, only functions of \(\rho\) pass, as for the proper-time limits of the paragraph on
locality of the \(\LUV^2\) term.

\emph{Order \(\ell^4\).} Let \(c=c_0e^{F(\ln\rho)}\) with \(c_0\neq0\), and let the balls and their volume be taken
in a metric \(e^{2\psi(\ln\rho)}G\), which includes \(G\). With \(V=\mathrm d\ln\rho\), the formulas above and the
scalar curvature \(e^{-2\varphi}(R-4\Delta\varphi-2\lvert\mathrm d\varphi\rvert^2)\) of the three-metric
\(e^{2\varphi}h\) show that the fixed-volume first variation is a nonzero multiple of
\[
  \delta R_\Pi(p)-a\,(\delta\Delta)\ln\rho\,(p)-b\,\delta\bigl(G_\Pi^{ij}\bigr)V_iV_j(p)+O(\ell^2),
\]
with constants \(a\) and \(b\) fixed by the first two derivatives of \(F\) and \(\psi\) at \(\ln\rho(p)\).
Stationarity therefore requires \(\delta R_\Pi(p)\), as a linear function of the direction, to lie in the span of
the other two. At exact rational two-jets of \(\bar\omega\) with \(\mathfrak J=\partial\mathfrak J=0\) at \(p\) and the
slice \(x^2=0\) totally geodesic at \(p\), anisotropic and isotropic, at three gradient scales, on the whole space of
about one hundred directions computed in floating point, the relative distance of \(\delta R_\Pi(p)\) from that span
lies between \(0.24\) and \(0.71\), and the part of \(\delta R_\Pi(p)\) carried by \(\rho\) alone, \(-2\) times the
first-order change of \(-\nabla_n\nabla_n\ln\rho+\tfrac12\Box_G\ln\rho\), is not in the span either. At the
constant block both functionals vanish together with \(\delta R_\Pi(p)\). Hence no such coefficient,
with balls of any metric \(e^{2\psi(\ln\rho)}G\), supplies the term required by the preceding paragraph.

These statements are for the setting of the preceding two paragraphs, coefficients that are local functions of the
value of \(\omega\), the prescriptions stated and the two-jets tested. A coefficient that depends on the normal of
\(\partial D\), a Noether-charge density of the action at \(\partial D\), a change of the covariance of the state and
terms of other orders in \(\LUV\) are not covered. They do not compute a coefficient from the matrix algebra, do not
construct a bounded-region subsystem for nonconstant \(\Theta\), and do not derive Assumption~\ref{ass:EE}.
Problem~B remains open and PROGRAMME CONDITIONAL.
```

This block is byte-equal to `payload_src_r3.tex` (LF form); the CRLF payload is `payload_r3_crlf.tex`.

**Right margin.** The out-of-repo certificate reports Overfull hbox total 0, none > 2.0 pt, max 0.000 pt.

## Verification scripts

All files are in `proposals/270-b-matrix-subsystem-stationarity/`. The r1/r2 files are unchanged:
- `payload_src_r1.tex` abf00174…;
- `payload_src_r2.tex` 9c119bb4…, pinned by the r3 generator;
- `crho_span.py` 5fab1a32…, `rank_check.py` bc84360b…, `crho_aniso.py` 874e3b42….

Generators run from the repository root. `exact_tangent_r3.py` runs from anywhere. Every run takes ≤ 10 min (`exact_tangent_r3.py` takes about 10 s).

**New r3 files (sha1):**

| file | sha1 |
|---|---|
| exact_tangent_r3.py | 0f55c0d1cb2838f85bcefbfe343af78d3751dd15 |
| exact_tangent_r3_out.txt | 8cf3524f9b88ca8540da4d8593facdd4227f57d4 |
| make_payload_r3.py | a116cf06c8e07b6a56e05521534da4f5902cf114 |
| make_payload_r3_out.txt | 9280fea8a48c475bef91383b03653246232d4cae |
| payload_src_r3.tex | 6a9f637436e7d668912e3bfbf5d7af66e2408dbe |
| payload_r3_crlf.tex | 251eca5e2ea5082b38f052bd0785995fdd7c571e |
| appH-spliced-r3.tex | c1a420e0758fbd852f11d827b71462e728be3045 |
| post_check_r3.py | 65758df489351a115c48272d364ca389be1fa72d |
| post_check_r3_out.txt | 5c773a3fe129bc75a349c6e8384aee949b032b78 |
| cert_r3_out.txt | 33bc4597e6594fc0c893ff6f5896612a412fb177 |

**Quote-check binding (F8).** The r2 binding of "five-dimensional tangent space" to `rank_check_out.txt`'s SUMMARY line is **retired**. Two quotes are now bound to `exact_tangent_r3_out.txt`:
- "About a constant block every constant δω that leaves Pf ω unchanged to first order";
- "fill the five-dimensional tangent space at ω(p) of the level set of Pf ω".

The binding requires E1 = 0, E2 = 0, six seed lines with `rank dPf=1 dim ker dPf=5 drho on ker=[0] max|J| on ker=0 annihilator dim=1 rank[ann,dPf]=1`, and the fired teeth. Matching is whitespace-flattened, because the quotes span source lines. A new control injects "four-dimensional" and checks that the quote-check fires.

**Reproduction pack.**
1. `python proposals/270-b-matrix-subsystem-stationarity/exact_tangent_r3.py` (seeds 1 2 3 5 8 21 by default; any other seeds are off-default). Expected:
   - `E1 Euler residual (sum w dPf/dw - 2Pf) = 0`
   - `E2 residual (|grad Pf|^2 - |w|^2) = 0`
   - `TOOTH E1 with factor 1: residual = w01*w23 - w02*w13 + w03*w12 (nonzero: FIRED)`
   - for each seed: `rank dPf=1 dim ker dPf=5 drho on ker=[0] max|J| on ker=0 annihilator dim=1 rank[ann,dPf]=1 drho(omega0 direction)=2|Pf|`
   - `TOOTH omega0=0: dim ker dPf = 6 (6, not 5: FIRED)`
2. `python proposals/270-b-matrix-subsystem-stationarity/make_payload_r3.py` (from the root). Expected:
   - `PRE 85ed18dc29cb0a38d499d0f9831d4d2f8344acca 1524996 anchor line 3715`
   - `SRC r2 9c119bb4a46893f4e220ce2d3d121dfbbde9f5d1 4204 -> r3 6a9f637436e7d668912e3bfbf5d7af66e2408dbe 4385 ; snippet bytes 514 byte-equal to review-r2.md: True; lines 21-23 (r2) -> 21-25 (r3); all other lines identical`
   - `CTRL-FIRED snippet-drift`
   - `payload guards: CLEAN` and 23 kit `CTRL-FIRED` lines
   - `CTRL-FIRED html-entity (own guard)`
   - `backslash survival: OK 130 commands`, `CTRL-FIRED backslash-survival`, `CTRL-FIRED backslash-survival (\rho -> CR)`
   - `r1-only wording: ABSENT 3 phrases`, `CTRL-FIRED r1-only wording (r1 payload: 3/3)`
   - `r2-only wording: ABSENT 2 phrases`, `CTRL-FIRED r2-only wording (r2 payload: 2/2)`
   - `quote-check: CLEAN 8 quotes; RES_full range 0.244 0.708 ; RES_dilaton min 0.0901 ; PC max 8.8e-16 ; exact order-l^2 statement backed by exact_tangent_r3_out.txt: True`
   - `CTRL-FIRED quote-check (0.42 injected)`, `CTRL-FIRED quote-check (four-dimensional injected)`
   - `source lines <= 120 B (header exempt): OK`
   - `INS 251eca5e2ea5082b38f052bd0785995fdd7c571e 4439 B CRLF 53 bare LF 0 bare CR 0 ASCII True BOM False`
   - `POST c1a420e0758fbd852f11d827b71462e728be3045 1529435 B; anchor now line 3768 ; payload lines 3715 - 3767`
   - `POST independent sha1 c1a420e0758fbd852f11d827b71462e728be3045 len 1529435`
3. `python proposals/270-b-matrix-subsystem-stationarity/post_check_r3.py` (from the root; no kit). Expected:
   - PRE 85ed18dc… 1524996;
   - payload 251eca5e… 4439, equal: True;
   - POST c1a420e0… 1529435, equal to appH-spliced-r3.tex: True;
   - anchor line 3768.
4. Run the certificate:

   `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/270-b-matrix-subsystem-stationarity/appH-spliced-r3.tex --probe "Configuration-dependent area coefficients" --probe "PROGRAMME CONDITIONAL" --probe "Hence no such coefficient" --probe "is a constant block, so on these directions"`

   Expected:
   - `rc=[0, 0, 0, 0]`
   - 0 undefined, 0 multiply defined, 0 bibtex warnings
   - `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`
   - 627 pages
   - probes 1 / 100 / 1 / 1
   - diff-check control FIRED
   - scratch trees removed
   - `CERT PASS`

   appH re-hashed to 85ed18dc… afterwards.
5. The r1/r2 analysis scripts are unchanged and still back the order-ℓ⁴ numbers: `ball_lemma.py 1 2 7`, `crho_span.py 5|8|21`. `rank_check.py 5 8 21` is now record-only: its SUMMARY phrase "image rank 5" is superseded by R4a (17/18).

## Decisions Taken

- **D1-D3, D5 (r1/r2).** Kept. The next package is still avenue (2), the covariance change of the state. Review-r2 found the reasons adequate. D5's reason (a) is now weakened as follows. Avenue (1) is "explored, negative in precision but not in coverage", and **not** "exhausted" (F9). It stays open at rank 3.
- **D9 (RESEARCHER-DECISION, F8): option (a).** The payload's order-ℓ² sentence is replaced by the review-r2 corrected snippet, verbatim and byte-asserted. The "five-dimensional tangent space" quote-check is **re-bound** to the exact constant-block statement (`exact_tangent_r3.py`).
  - **Reasons.**
    - The exact argument proves the sentence with no numerics, at every nondegenerate value. It needs no new assumption, since item 266 already uses constant-block directions in this setting.
    - It removes from the manuscript a check that fails at one listed background.
    - It keeps the manuscript claim independent of the unresolved question of whether seed 8, s = ½ is a defective jet.
  - **Rejected: (b)**, a numerical clause scoped to "all but one" with an explanation. I cannot yet say whether that background loses the generic redundancy accidentally or genuinely has a smaller admissible dimension. Writing either explanation into the manuscript would be unsupported, and the clause adds nothing the exact argument does not already give.
- **D10 (D5 note, review-r2).** Adopted. A loop-corrected, ω-dependent, non-conformal emergent metric is within-core and is listed under H4 (F-gated). Only the tree-level re-identification of the emergent metric stays labelled as a dictionary change.

## Milestone assessment

Same claim as r1/r2, assessed by the gatekeeper as **M2 (bounded no-go in a new class)**. The hypothesis class is:
- item 265's H1-H8 with the two-jet qualifier;
- the local expansion;
- isotropic pointwise coefficients that depend only on the value of ω, with c nowhere zero;
- order Λ²;
- ρ-conformal prescriptions.

Not M1, M3, M4 or M5. No BREAKTHROUGH.

## Status-label recommendation

**Critical-path set:** A, B, C, D1, E, F, G-derived, N. **Problem B:** OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. **No label change.**

## Author decision needed

None.

## Remaining open step

**To close Problem B's original target.** Unchanged:
- a first-order contribution to δS_D, derived from the matrix dynamics, that cancels c(4π/15)ℓ⁴δ𝔖_nn(p) about nonconstant backgrounds;
- the area-term derivation for the emergent metric, with a specified map g⁽⁰⁾ ↦ g;
- the identification with ass:EE's S_D (Problem A for nonconstant Θ).

**Where the missing ingredient sits.** The first two points are derived within the class; the third and fourth are exploratory.
- The defect δR_Π(p) = −2δ𝔖_nn(p) on shell is a first-jet functional of δh_Π, in a space of dimension about 13 (C8, record).
- Isotropic pointwise densities reach only span{L₁, L₂} (payload).
- *Exploratory, not gatekeeper-verified.* Orientation-dependent pointwise densities reach a space of rank 15-16 that misses it at the tested two-jets. The residual has minimum 0.0102 and falls monotonically as the class enlarges (0.244 → 0.141 → 0.0644 → 0.0190 → 0.0102).
- *Exploratory, not gatekeeper-verified.* That reading is conditional on the unscripted l ≥ 3 argument, the unscripted completeness of the {EE, BB, EB, EC, BC} × (ρ, κ, σ) basis (E, B and C a frame) and the tested two-jets. It is decisive in precision but **not in coverage**. It therefore **suggests, but does not establish,** that the compensator is not a pointwise edge density at order Λ². The state and a corrected background equation are the leading candidates. A pointwise density is **not excluded**.

**Ranked open avenues** (the review-r2 list, derivation-first):
1. **A covariance change of the state (next package, D5).**
   - Construct first-order covariance changes of the one-loop Gaussian state about the tested two-jets: the Gauss-law projection of the matrix state, or two-loop vertices.
   - Test 2π∫ζδ⟨T_nn⟩ against −(4π/15)ℓ⁴cδ𝔖_nn as linear functionals on the admissible space.
   - Consumes the item-266 CHM moment lemma and the target column −2δ𝔖_nn.
   - No gate for the test. Identifying it with the matrix subsystem is Problem A.
2. **H4: the background equation at order Λ², including a loop-corrected, ω-dependent, non-conformal emergent metric (F-gated; within-core, not STRUCTURAL).** What transfers is that the target is a first-jet functional of δh_Π, so a corrected equation or metric whose Λ² term is first-jet in the metric is the right type. The test is the same span test once F fixes c.
3. **Avenue (1) with its coverage made rigorous.**
   - Script the l ≥ 3 argument and the completeness of the l = 2 basis and its invariants.
   - Then re-run the span test with any missing columns.
   - The monotone decrease of the residual means this avenue is **not closed**.
4. **Replica selection at (6,2)** (F-coupled).
5. **The Lorentzian sign** (E-gated).
6. **Non-pointwise densities, weighted volumes and the two-jet extension.** Of these, weighted volumes reduce to ν(ρ) (r2 R5 (h4)(i), unscripted), and the two-jet extension is where the seed-8, s = ½ redundancy question would be settled.

Recorded and not pursued: the tree-level identification of the emergent metric with a non-conformal G̃(ω, G) ≠ G, which is a dictionary change.

**What transfers to Problem A (upstream gate).**
- *Established (exact).* By Lemma R, any isotropic regulator of a future nonconstant-Θ Jordan cut that depends only on the value of ω must depend on it through ρ.
- *Exploratory, not gatekeeper-verified, under the same conditions (unscripted l ≥ 3 argument and basis completeness, tested two-jets).* At the tested backgrounds, an orientation-dependent pointwise regulator (for example from matrix-basis cells) did not supply the compensator at Λ² within the l = 2 class tested. This is not a statement that no such regulator can.

## Special instructions for the gatekeeper

- **Payload.** Verify that lines 21-25 of `payload_src_r3.tex` are byte-equal to the review-r2 snippet: the generator extracts it from review-r2.md, pins `payload_src_r2.tex` by sha1, and asserts this with a drift control. Verify that every other line equals r2.
  - INS: 251eca5e… 4,439 B. POST: c1a420e0… 1,529,435 B. Re-run `cert`.
- **Exact backing.** Re-run `exact_tangent_r3.py`, with off-default seeds if desired. Check that its 𝔍 computation is the item-265 current. For constant ω it vanishes trivially, which is the point of the argument, not a weakness of the check.
- **Do not let the text assert** any numerical check about nonconstant backgrounds for the order-ℓ² sentence (none remains), or anything about orientation-dependent, Noether-charge or state terms beyond "not covered".
- **Record corrections to check.**
  - R4a and C3: 17 of 18, the cause as in your probe.
  - F9 qualifiers in "Where the missing ingredient sits" and "What transfers to Problem A".
  - D10, the loop-corrected metric placed under H4.
- **Scan.** Digest + targeted reads. 3(c) is not triggered.
