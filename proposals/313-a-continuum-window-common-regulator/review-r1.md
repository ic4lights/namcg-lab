VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/1

## Verdict
The core result holds. I re-derived the density factors, the per-t species identity, the closed forms for the transverse plane wave, the match with item 221's kernel, and the Pfaffian conjugation and degree bound. All of them check out. One displayed formula leaves out the species weight wᵢ (major, a one-word fix), and four sentences need small wording fixes before the exact text can be accepted.

## Source reading
I used the digest plus targeted reads, as instructed; this is not a full-scan item.
- `make_digest --check` prints `DIGEST CURRENT`, but that check means nothing on this dirty tree, so I read the working tree directly.
- The PRE pin matches: appH `8869d13d2e836d4040e0dabbedf4f9289af40ea5`/1769625.

Read in full:
- appH 14–24 (the Problem A ledger label);
- appH 3117–3325 (items 217–223, including 223's paragraph in full);
- appH 3327–3357 (the Missing step);
- appH 7919–7944 (the status-D one-loop paragraph that defines Hᵢ, wᵢ and Γ_ς);
- appH 9100 (the transverse-content passage);
- 311 review-r1 (the verdict, F2–F5 and the O1/O2 options);
- the IKKT1997 arXiv text, fetched independently: (3.14), (3.17)–(3.18), (3.51), (A.17)–(A.20).

The payload uses one label, `ass:dictionary` (it resolves), and one citation, `IKKT1997` (it resolves). No file was unreadable.

## Claim under review
Under one proper-time cut-off t₀ shared by all species, item 223's one-loop cancellation at the constant block becomes non-formal:
- the traces are finite (trace class for Schwartz A; finite per unit volume for plane waves);
- the species identities hold at every t;
- the first three variations vanish for every t₀ > 0 and ς > 0;
- there is an explicit transverse plane-wave formula, finite at ς = 0;
- the regulator falls in item 221's class (1−e^{−as})/s with a = 1/(4t₀);
- the transverse two-point function is the m = 0 Gaussian;
- at finite N, Pf M[RX] is the complex conjugate of Pf M[X], and Im Pf has degree ≥ 10−d.

Target: Problem A, route (b), sub-problem 2 (item 217's input (i) beyond Gaussian order). Ledger, verbatim: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

## Checks performed

**Reproduction pack**

| Run | Result | Matches pack |
|---|---|---|
| `verify_313.py` (default) | 61 PASS, 14 TOOTH-FIRED, ALL PASS, rc 0 | yes (S2b 6.5767736205e-03; S4d −1.043039e-01 vs −1.043040e-01; S6f 6.063; S6g 3.000/2.000/1.000) |
| `verify_313.py --offdef` | 61 PASS, 14 TOOTH-FIRED, ALL PASS, rc 0 | yes (S4d −8.041363e-02; S6f 6.002) |
| `payload_kit.py selftest` | SELFTEST PASS, 23 controls | — |
| `make_payload_r1.py` | GENERATOR OK, 6 package controls fired, INS `1990be8f…`/8204 B/43 CRLF, POST `fe1e610f…`/1777829 | yes |

- The generator did not modify `chapters/`.
- **Independent splice** (my own script, canonical replace(anchor, payload+anchor), LF→CRLF): POST `fe1e610f2797714de92e5420685b9add9079acb2`/1777829, byte-identical to `appH-spliced-r1.tex`.
  - The full anchor `\paragraph{Missing step.}\r\nEither route of the Problem~A item…` occurs exactly once.
  - Item 223's closer is directly adjacent, and the blank line before the anchor is preserved.
  - No lone LF, no non-ASCII bytes, and every backslash survives.
- **Cert, run by me:** rc [0,0,0,0]; undefined 0/0; multiply defined 0; Overfull hbox total 0 (>2pt: 0); 702 pages; both probes 1; diff-check control FIRED; CERT PASS.

**Independent re-derivation (analytic)**
- **Density.** Tr over HS(𝓗) of the multiplier e^{−t|Θq|²} per unit symbol volume is ∫d⁴q/(2π)⁴ e^{−t|Θq|²} = π²/(t²θ₁²θ₂²)/(16π⁴) = 1/(16π²t²θ₁²θ₂²).
  - 𝓗 has 1/(4π²|θ₁θ₂|) states per unit volume, so the trace is 1/(4t²|θ₁θ₂|) per state.
  - This is consistent with Θ¹²=θ₁, Θ³⁴=θ₂ (appH 3118) and with ad X̄^μ e_q = −(Θq)^μ e_q. The signs of θ need absolute values (see F2).
- **Per-t identity.** d²/dλ² Tr e^{−tH(λ)} = −2tTr(V₂E₁) + t²∫Tr(V₁E_rV₁E_{1−r}).
  - Since tr Σ = 0, and Σ_{abcd} k(δ^{ac}δ^{bd}−δ^{ad}δ^{bc}) K_ab K_cd = 4kΣ_{a<b}, the result is dᵢτ₁ + 4kᵢτ₂ with τ₁ and τ₂ exactly as displayed.
  - S1a and S1b then give ½c₀T₁ − 2c₂T₂. The ½ and −2 factors check.
  - At third order, the spin traces with 0–3 generators all carry weighted sums that vanish (appH 7922). The sum is therefore zero pointwise in t, and so for every t₀ and ς.
- **Plane wave.** With δ(−□) = 0 and δ²(−□) = 2(ad u)², the diagonal of (ad u)² is 8|α|²sin²(p∧q/2). This gives τ₁ = −|α|²(1−e^{−|p|²/4t})/(2π²tθ₁²θ₂²).
  - δF_{a5} = −(Θp)_a(αe_p−ᾱe_{−p}).
  - Because p·Θp = 0, the r-shift leaves the cosine unchanged, so I₂ = e^{−tr(1−r)|Θp|²}I₁ and the nonplanar exponent carries the Euclidean |p|.
  - τ₂ is as stated, and −½∫dt/t e^{−tς}(dᵢτ₁+4kᵢτ₂) equals the displayed integrand.
  - Large t (ς = 0, p ≠ 0): both terms are O(t⁻³). Small t: dᵢ/t₀ and 2kᵢ|Θp|²ln(1/t₀).
  - At (6,8): c₀ = 0 and c₂ = −1, so the sum goes like −2|Θp|²ln(1/t₀) times the prefactor. Correct.
  - Weighted species values: vector 10, ghost −2, spinor −8 for the 1/t² term; vector −4, spinor +4 for the J term. These sum to 0, and the proposal's numbers (+135.4/−27.3/−108.1) include wᵢ.
- **Item 221 kernel.** (θ₁θ₂)⁻²∫_{t₀}^∞(4πt)⁻²e^{−|p|²/4t}dt = (θ₁θ₂)⁻²(1−e^{−|p|²/4t₀})/(4π²|p|²). Its coincident value equals the planar ∫_{t₀}dt/(16π²t²θ₁²θ₂²). This is exactly item 221's class with a = 1/(4t₀) and coincident value C(0) (appH 3283).
- **Pfaffian.** In an orthonormal Hermitian basis, ad X = i·(real antisymmetric).
  - With σ = (γ¹…γ⁹ real symmetric, i·1), M* = −Σ_{a≤9}γ^a⊗adX_a + σ¹⁰⊗adX₁₀ = −M[RX].
  - The matrix dimension is 16(N²−1), so Pf(−M) = Pf M, and Pf M[RX] = conj Pf M[X].
  - (γ, i·1) with σ̄ = (γ, −i·1) is a valid Euclidean SO(10) Weyl choice.
- **Degree bound.** Im Pf is SO(W)-invariant and odd under O(W)∖SO(W), with W the 10−d directions orthogonal to X̄ and O(W) acting trivially on the other variables. By the first fundamental theorem, it lies in the ideal generated by the n×n determinants of the N²−1 W-vectors, so its degree is ≥ n = 10−d.
  - This also explains why the Pfaffian is real at N = 2 and 3: there N²−1 < 10, so no determinants exist.
  - For d = 4: the background Pfaffian is real, the phase is O(A⁶), and the first five variations of the phase vanish where Pf M[X̄] ≠ 0.

**My own numerics** (scratchpad `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk313\gk_check*.py`)
- My own Clifford search and my own Parlett–Reid Pfaffian, at N = 4 with seed 11 (different from the pack's seed 5):
  - antisymmetry holds to 9e-16;
  - M* + M[RX] = 0 exactly;
  - Pf(RX) − conj Pf(X) = 0;
  - Pf²/det − 1 is 2e-13;
  - the slopes are 1.002, 2.000, 3.006 and 6.012 for d = 9, 8, 7 and 4. At λ ≥ 0.01 the slopes were not yet asymptotic, so the exponents need small λ.
- I₂ by quadrature at (θ₁,θ₂) = (3.1, 0.27) and (0.8, 1.7) agrees with the closed form to 1e-13.

**Literature.** IKKT1997, from the arXiv text fetched here:
- (3.14) is the one-loop action with the fermion entering as ¼Tr log((P² + (i/2)F·Γ)(1+Γ₁₁)/2), so only the modulus is regularised.
- (3.51) is the F⁴ leading term.
- (A.17)–(A.20) give the anomaly term δ, and Case 2 (Pᵢ = 0 in one direction) gives δ = 0.

All three attributions are supported. citecheck returns NO-IDENTIFIER, as recorded in 312; I verified the record by hand through arXiv hep-th/9612115.

## Findings

**F1 (major). Location: the payload sentence before the plane-wave display.**
- **Finding:** "species \(i\) contributes to the second variation, per unit volume of the symbols, [display]". The display contains dᵢ and kᵢ but not wᵢ.
- **Reason:** Species i actually contributes wᵢ times the display. That factor is −2 for the ghosts and −½ for the spinor. Without it, the next sentence's "species sum vanishes" is false as an unweighted sum (10+1+16 ≠ 0). The pack's numbers include wᵢ.
- **Required:** change to "species \(i\) contributes to the second variation, per unit volume of the symbols, \(w_i\) times".

**F2 (minor). Location: the trace-class sentence.**
- **Finding:** "\(d_i/(4t^2\theta_1\theta_2)\) per state … density \(1/(4\pi^2\theta_1\theta_2)\)".
- **Reason:** θ is signed in the manuscript (item 218 writes \(|\theta_1|\)). A density must be positive.
- **Required:** use \(|\theta_1\theta_2|\) in both places.

**F3 (minor). Location: same sentence.**
- **Finding:** "\(\operatorname{Tr}\mathrm e^{-tH_i}\) is not trace class".
- **Reason:** Trace class is a property of the operator, not of its trace.
- **Required:** "\(\mathrm e^{-tH_i}\) is not trace class: per unit volume of the symbols its trace is …"; also make the weights explicit in the species sum.

**F4 (minor). Location: "which, integrated against … over \(t>0\), give the traces \(\tfrac12c_0T_1-2c_2T_2\)".**
- **Reason:** Taken separately, the t-integrals of τ₁ and τ₂ diverge at small t (T₁ quadratically, T₂ logarithmically), so this identification is formal. That is the one formal step left in a paragraph whose point is non-formality.
- **Required:** add "formally" (snippet below).

**F5 (minor). Location: "this gives beyond the Gaussian order, in this class and at one loop, its two-point part for the transverse components".**
- **Reason:** "Two-point part" of a reconstruction is vague. What is established is that the reflection positivity of the transverse two-point function persists. It is not a reconstruction, and it does not show the measure is positive. This is the overclaim risk for item 217's input (i).
- **Required:** the wording in the snippet below.

**F6 (minor, proposal document only, no action in the manuscript).** The proposal calls the S3d teeth "count-balanced and Dirac contents". In fact the (6, Weyl s=4) tooth has c₀ = 2 and c₂ = −1.5, which is not count-balanced. Only (4, Dirac) is count-balanced. The teeth are still valid.

**F7 (informational, no action).** The non-formal masslessness of the six transverse components adds weight to the cost recorded in 311 F5 against appH 9100 ("additional infrared fields unless they are gapped"). There is no contradiction: 9100 is conditional, and item 223 already records "no one-loop mass". This belongs to the author's O1/O2 decision.

**Scope checks requested**
- Nothing presupposes O2. The text says "the content supplied as in the preceding paragraph" and "the content is supplied, not derived".
- The ς = 0 claims are limited to transverse components: "of a transverse component" and "with the statement at \(\varsigma=0\) for the transverse components". The general claim stays at ς > 0.
- Item 221 is correctly cited as a no-go for the regulator class, not for this content.
- Process language: none. No status lines changed (17). No new labels.

## Scope of what is established
- **Proved, exact:**
  - the per-unit-volume densities;
  - trace class for the Duhamel terms with Schwartz A (standard Hilbert–Schmidt argument, acceptable at the level stated);
  - the per-t identity δ²ΣwᵢTr e^{−tHᵢ} = c₀τ₁ + 4c₂τ₂ and its third-order analogue;
  - the transverse closed forms and their divergence structure;
  - the match of the proper-time v-covariance with item 221's class;
  - for finite matrices: M* = −M[RX], Pf M[RX] = conj Pf M[X], and deg Im Pf ≥ 10−d.
- **Conditional** on the supplied content (D=10, s=16, C=0), the constant block, one loop and the modulus only: the first three variations of Γ^{t₀}_ς vanish for every t₀ > 0 and ς > 0, and for transverse components also at ς = 0 and as t₀ → 0. The transverse two-point function is the m = 0 Gaussian, which is ϱ-reflection positive, with a nonnegative rotation form.
- **The phase lemma at the constant block** is conditional on an SO(6)-covariant phase regularisation that is conjugated by reflections. None is constructed.
- **Classification:** PROGRAMME-CONDITIONAL. Problem A stays OPEN. No label changes.
- **Bounded obstructions, verified within their classes:**
  - species-dependent cut-offs fail because the planar coefficients dᵢ/t₀ᵢ and kᵢ ln(1/t₀ᵢ) force t₀ᵢ to be common;
  - the common window keeps the identities but is not background-gauge covariant;
  - Γ^{t₀} does not regularise the phase.
- **Open avenues, ranked:**
  1. the one-loop four-point function (chaos-2) under the same cut-off. Its first term comes only from four ad δF insertions, it is UV-finite as t₀ → 0, and it is positive-aimed;
  2. a finite-N common regulator. The per-t identity carries over verbatim, and the error comes from Σ-traces of ad F̄, which are first order in the non-central part;
  3. a covariant phase regularisation at the constant block. With it the degree-6 bound becomes non-formal;
  4. ς = 0 for the connection and longitudinal components. The summed integrand already vanishes pointwise, so only the per-species integrability is missing.

  All of these stay gated on the content (311, author) and on item 217's input (ii).

## Recommended disposition
Revise, then re-submit as r2 with a new generator, pins and cert. This is a wording-level revision: no new mathematics is needed, and the re-derivation above carries over. I give no integrator instructions, because the integrator may only apply the exact text accepted.

## Corrected snippet
No extra assumptions. Replace these sentences in `payload_src_r1.tex` verbatim:

1. Replace the sentence starting "At the constant block \(\operatorname{Tr}…" with:
```latex
At the constant block \(\mathrm e^{-tH_i}\) is not trace class: per unit volume of the symbols its trace is \(d_i/(16\pi^2t^2\theta_1^2\theta_2^2)\), that is \(d_i/(4t^2|\theta_1\theta_2|)\) per state of \(\mathcal H\), whose states have density \(1/(4\pi^2|\theta_1\theta_2|)\) per unit volume, and the sum of these traces with the weights \(w_i\) vanishes at every \(t\) since \(c_0=0\).
```
2. Replace "which, integrated against \(-\tfrac12\mathrm e^{-t\varsigma}\,\mathrm dt/t\) over \(t>0\), give the traces \(\tfrac12c_0T_1-2c_2T_2\) of the preceding paragraph." with:
```latex
which, integrated against \(-\tfrac12\mathrm e^{-t\varsigma}\,\mathrm dt/t\) over \(t>0\), give formally, since these integrals diverge separately at small \(t\), the traces \(\tfrac12c_0T_1-2c_2T_2\) of the preceding paragraph.
```
3. Replace "species \(i\) contributes to the second variation, per unit volume of the symbols," with:
```latex
species \(i\) contributes to the second variation, per unit volume of the symbols, \(w_i\) times
```
4. Replace "this gives beyond the Gaussian order, in this class and at one loop, its two-point part for the transverse components;" with:
```latex
this gives beyond the Gaussian order, in this class and at one loop, the reflection positivity of the two-point function of the transverse components, and not that of the measure;
```

**Suggested ledger wording for after the r2 ACCEPT:** "224 (313): Problem A route (b) sub-problem 2, conditional. Under a common proper-time cut-off t₀ the one-loop cancellation of item 223 holds per proper time (species identities at each t), with trace-class Duhamel terms for Schwartz fluctuations. The transverse self-energy is zero for every t₀ > 0 and ς ≥ 0, so the transverse two-point function is the m = 0 Gaussian, non-formally. The regulator is item 221's (1−e^{−as})/s class with a = 1/(4t₀), and it does not act because no self-energy remains. Finite-N Pfaffian lemma: Pf M[RX] = conj Pf M[X], and deg Im Pf ≥ 10−d. The content is supplied, not derived; one loop, constant block, modulus only. A stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL."

Journal: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\313-a-continuum-window-common-regulator\review-journal-r1.md`
