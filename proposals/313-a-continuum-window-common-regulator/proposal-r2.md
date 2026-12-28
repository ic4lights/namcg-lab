# Proposal 313-a-continuum-window-common-regulator, round 2

Proposed ordinal 224. Problem A, route (b), sub-problem 2. This is item 223's open avenue (1).

## Response to review-r1

review-r1 was ACCEPT WITH REQUIRED REVISIONS, at the wording level. Each finding is handled below. The mathematics is unchanged: `verify_313.py` (same hash, b73b362a...) was re-run, and both outputs are byte-identical to round 1.

| Finding | Action | Where |
|---|---|---|
| **F1 (major).** wᵢ was missing before the plane-wave display | Applied verbatim: "...per unit volume of the symbols, `\(w_i\) times`". The species sum in the next sentence is now the weighted sum (vector 10, ghost -2, spinor -8 at 1/t^2; vector -4, spinor +4 at J), and that sum vanishes. Proposal Tier 1 item 3 is corrected to match. | payload; Result |
| **F2 (minor).** theta is signed, so densities need absolute values | Applied verbatim: the absolute value \|\theta_1\theta_2\| in \(d_i/(4t^2\|\theta_1\theta_2\|)\) and \(1/(4\pi^2\|\theta_1\theta_2\|)\) (pipes escaped for the table; the payload has bare pipes). The same fix is made in Result item 1, section 2 (HS measure, states per volume) and the claim table. | payload; proposal |
| **F3 (minor).** Trace class applies to the operator, not to its trace; the weights should be explicit | Applied verbatim: "`\(\mathrm e^{-tH_i}\)` is not trace class: per unit volume of the symbols its trace is ..., and the sum of these traces with the weights `\(w_i\)` vanishes ...". | payload; Result |
| **F4 (minor).** The t-integral identification is formal | Applied verbatim: "give formally, since these integrals diverge separately at small `\(t\)`, the traces ...". The same qualifier is added to Result item 2 and the claim table. | payload; proposal |
| **F5 (minor).** "Two-point part" overstated | Applied verbatim: "...the reflection positivity of the two-point function of the transverse components, and not that of the measure;". Tier 2 and the claim table are reworded to match. | payload; proposal |
| **F6 (minor, proposal only).** The S3d teeth were mis-described | Corrected under Teeth: (6, Weyl s=4) has c0 = 2 and c2 = -1.5, so it is not count-balanced; (4, Dirac) has c0 = 0 and c2 = -1.5, so it is count-balanced but not c2-balanced. Both teeth stay valid. No manuscript change. | Verification scripts |
| **F7 (informational).** | No action. The O1/O2 cost against appH 9100 remains the author's decision on package 311. The payload keeps "the content is supplied, not derived". | - |

The four snippets are applied by `build_payload_src_r2.py`, which asserts that each old sentence occurs exactly once in `payload_src_r1.tex`. r1 files are not modified. The r1 -> r2 payload source changes by +160 B (8161 -> 8321) and INS by +160 B (8204 -> 8364). The CRLF count is unchanged at 43, since no sentence was added or removed.

## Result

**Headline.** Item 223's one-loop cancellation at the constant block no longer depends on the formal step, under one common proper-time cut-off:

  Γ^{t₀}_ς = −½ Σᵢ wᵢ ∫_{t₀}^∞ (dt/t) e^{−tς} Tr e^{−tHᵢ}.

The cut-off acts on every species through its second-order operator Hᵢ. For the spinor this is the square of the Clifford operator on the chiral subspace, as in IKKT (3.14).

**Tier 1: exact, given the class**
1. **Trace class.** For fluctuations A with Schwartz Weyl symbols, each Duhamel term of Tr e^{−tHᵢ(X̄+A)} − Tr e^{−tHᵢ(X̄)} is trace class at every t > 0. The background operator e^{−tHᵢ} itself is not trace class, but per unit volume of the symbols its trace is dᵢ/(16π²t²θ₁²θ₂²), which is dᵢ/(4t²|θ₁θ₂|) per state of 𝓗 (the density of states is 1/(4π²|θ₁θ₂|)). The sum of these traces with the weights wᵢ is zero because c₀ = 0.
2. **Per-t identity.** At every proper time t,
   δ² Σᵢ wᵢ Tr e^{−tHᵢ} = c₀ τ₁(t) + 4c₂ τ₂(t),
   where τ₁ and τ₂ do not depend on the species. Integrating against −½e^{−tς} dt/t over t > 0 gives item 223's ½c₀T₁ − 2c₂T₂. This step is formal, because τ₁ and τ₂ taken separately have divergent t-integrals at small t (T₁ quadratically, T₂ logarithmically). The species identities hold at each t, so the Duhamel orders 1–3 cancel pointwise in t.
   - Consequence: at (D, s) = (10, 16), the first three variations of Γ^{t₀}_ς vanish for every t₀ > 0 and ς > 0.
   - Each species term is finite.
   - The t₀ → 0 limit of these variations is 0.
3. **Explicit formula for a transverse plane wave u = α e_p + c.c.** The species-i contribution to δ²Γ, per unit symbol volume, is wᵢ times
   |α|²/(4π²θ₁²θ₂²) ∫_{t₀}^∞ e^{−tς}(1 − e^{−|p|²/4t})[dᵢ/t² + 2kᵢ|Θp|²J(t)/t] dt.
   - Per species this is finite at t₀ > 0, including at ς = 0 when p ≠ 0.
   - Its planar part diverges like dᵢ/t₀ and like 2kᵢ|Θp|² ln(1/t₀).
   - At (10, 16) the wᵢ-weighted summed integrand is identically zero, at ς = 0 as well.
   - Tooth: at (6, 8), where c₀ = 0 and c₂ = −1, the sum diverges with log slope exactly −2|Θp|² times the prefactor.
4. **Item 308/221 warning.** Restricted to the v-contraction of item 219/221 at ς = 0, this proper-time cut-off produces exactly the nonplanar kernel (1 − e^{−as})/s with a = 1/(4t₀) and coincident value C(0). That is item 221's heat-kernel cut-off class, for which item 221 proves the rotation form fails at every q ≠ 0. So the warning would apply to any nonzero self-energy. With the IKKT content no self-energy remains: at every t₀ > 0, at ς ≥ 0 (for transverse components) and in the limit t₀ → 0, the resummed one-loop two-point function is the m = 0 Gaussian. Its covariance is ϱ-reflection positive (item 218), and its time-zero rotation form is nonnegative.
5. **Pfaffian-phase lemma (finite matrices).**
   - Take the Hermitian-generator basis and Clifford blocks (γ¹…γ⁹ real symmetric, i·1). Then M[X]* = −M[RX], so Pf M[RX] equals the complex conjugate of Pf M[X].
   - With proper-rotation invariance, Im Pf M[X̄+A] has degree ≥ 10 − d in the components of A orthogonal to a background X̄ that spans d directions.
   - For d = 4 the phase therefore does not enter the first five variations wherever Pf M[X̄] ≠ 0.
   - Numerically the exponents are 6, 3, 2, 1 for d = 4, 7, 8, 9, at N = 4 and N = 5.

**Tier 2: conditional.** Everything above depends on the content (D = 10, s = 16, C = 0) being supplied, not derived; the O1/O2 decision on package 311 is still with the author. Within that, it holds at one loop, at the constant block, and for the modulus of the Pfaffian.
- What this gives for item 217's input (i) beyond the Gaussian order, in this class and at one loop, is **the reflection positivity of the two-point function of the transverse components**. It is not positivity of the measure, and it is not a reconstruction.

**Tier 3: bounded obstructions found (none is a no-go for the target)**
- A cut-off that differs between species destroys the cancellation, because the planar coefficients dᵢ and kᵢ depend on the species.
- A common window g(−□_X̄) keeps the identities but is not background-gauge invariant.
- The phase is not regularised by Γ^{t₀}. At the constant block, Tier 1 item 5 transfers only to a phase regularisation that is SO(6)-covariant and conjugated by reflections, and none is constructed.
- In the finite-matrix check, the Pfaffian with N = 2 or 3 was real for every sampled configuration. Phase tests must use N ≥ 4.

**Tier 4: open**
- The one-loop four-point function (the F⁴ term of IKKT (3.51)) and the higher chaoses.
- The positivity of the interacting measure.
- A remainder bound uniform in ς.
- ς = 0 for the connection and longitudinal components.
- A finite-N regulator that keeps the cancellation.
- Higher loops and nonconstant backgrounds.

Problem A is not closed, and no label changes.

## Target and status

- **Problem A**, appH ledger label, verbatim: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- **Original target** (ch17 l.721): "Assumption~\ref{ass:dictionary} is derived, or the chains of the other items are re-derived without invoking it."
- **Sub-target.** Route (b), sub-problem 2. Item 217 records the reconstruction input (i). Item 218 derived it at Gaussian order, and items 219–223 say "beyond the Gaussian order the reconstruction remains an input".
- **Dependencies.**
  - The S_matter content (package 311, O1/O2, AUTHOR).
  - The time-zero/wedge equality, item 217's input (ii), which is untouched here.
- **Classification:** PROGRAMME-CONDITIONAL. Nothing in this package is DERIVED for the programme.
- **Discrepancies:** none found between the ledger label, ch17 and the Missing step.

## Source reading

Digest plus targeted reads. `make_digest --check` gives DIGEST CURRENT, but that check is vacuous on this dirty tree, so I read every passage I use directly.

I re-hashed the PRE pin: appH `8869d13d2e836d4040e0dabbedf4f9289af40ea5` / 1769625, which matches.

Read in full:
- appH 14–24, the A ledger label.
- appH 3117–3327, items 217–223.
- appH 3327–3361, the Missing step.
- appH 7919–7945, the status-D one-loop paragraph that defines Hᵢ, wᵢ and Γ_ς.
- ch17 712–730.
- 312 review-r1 (the avenues), 311 sme-consult-r1, the 312 verify script, and ledger items 216–223 with the 311/307 records.
- IKKT1997 text extracted by the 311 SME (scratchpad `p1/ikkt.txt`): (3.14), (3.17), (3.18), (3.51), (A.17)–(A.20).

`label_index ass:dictionary`: defined at ch03:362, used throughout appH.

## Research and reasoning

### 1. The regulator, and why it is common

Γ^{t₀}_ς = −½ Σᵢ wᵢ ∫_{t₀}^∞ dt/t e^{−tς} Tr e^{−tHᵢ}, with Hᵢ = P²⊗1 + Σᵢ^{ab}⊗ad F_ab and P_a = ad X̂_a.

- **Spinor.** Following IKKT (3.14), the fermion enters as ¼ Tr log((P² + (i/2)F·γ)(1+γ₁₁)/2), the square of the first-order operator on the chiral subspace. So "the fermion operator is first order" is no obstruction: any spectral function of D̸ that depends only on D̸² is a function of H_f, and the proper-time cut-off is one.
- **Gauge.** Hᵢ(UX̂U†) = Ad_U Hᵢ(X̂) Ad_U†, so Γ^{t₀} is background-gauge invariant.
- **Pauli–Villars.** Φ(λ) = Σⱼ βⱼ ln(λ+ς+Mⱼ²) is a Laplace transform in t, so the per-t identity integrates term by term.
- **Window.** g(−□_X̄) is spin-scalar, so the spin traces are unchanged. It is not background covariant at A ≠ 0.

### 2. Trace class and per unit volume

On HS(𝓗) ≅ L²(ℝ⁴, d⁴x/(4π²|θ₁θ₂|)):
- ad X̄^μ acts as multiplication by −(Θq)^μ on e_q.
- −□_X̄ has multiplier |Θq|² = θ₁²(q₁²+q₂²) + θ₂²(q₃²+q₄²).
- A translation-invariant multiplier m has trace V·∫d⁴q/(2π)⁴ m(q) on symbol volume V. On that volume 𝓗 has V/(4π²|θ₁θ₂|) states.
- This gives Tr e^{−t(−□)} = 1/(16π²t²θ₁²θ₂²) per unit symbol volume, which is 1/(4t²|θ₁θ₂|) per state (sympy S1e, evaluated at θ > 0).

**Difference terms.** Every factor V of a Duhamel term contains L_f or R_f for a Schwartz symbol f. The candidates are:
- {ad X̄_a, ad A^a};
- (ad A)²;
- ad[X̄, A] and ad[A, A], whose symbols iθ∂A and A⋆A − A⋆A are Schwartz.

The argument that such a term is trace class runs as follows:
- W(f) is trace class on 𝓗, so it factors as G·K with G and K Hilbert–Schmidt (polar decomposition), and L_f = L_G L_K.
- Then ‖e^{−rt(−□)}L_G‖²_HS = ∫∫|ĝ(p−p′)|² e^{−2rt|Θp|²} = ‖ĝ‖²∫e^{−2rt|Θp|²}, which is finite for r > 0 (the R_f case is identical).
- By cyclicity and the splitting E_r = E_{r/2}E_{r/2}, each Duhamel term is a trace of a product of two HS operators and bounded operators. The factors e^{−rtH₀}P̄ are bounded.

So no per-unit-volume device is needed for localized A. Per unit volume is used only for plane waves (§4), where it gives the self-energy kernel.

### 3. Per-t identity

d²/dλ² Tr e^{−t(H₀+λV₁+λ²V₂)}|₀ = −2t Tr(V₂E₁) + t²∫₀¹ Tr(V₁E_rV₁E_{1−r}) dr.

Split Vₖ = Uₖ⊗1 + Σ^{ab}⊗K_{k,ab}. Since tr Σ = 0 and tr(Σᵢ^{ab}Σᵢ^{cd}) = kᵢ(δ^{ac}δ^{bd} − δ^{ad}δ^{bc}):

  δ² Tr e^{−tHᵢ} = dᵢ τ₁ + 4kᵢ τ₂.

Here τ₁ and τ₂ are as in the payload display (verified as S3a, finite-difference against exact Duhamel, 3 contents × 3 t values × 3 species, at both parameter sets). The species sum is c₀τ₁ + 4c₂τ₂.

The Laplace identities ∫₀^∞ t e^{−tς}∫₀¹ e^{−t(ra+(1−r)b)} dr dt = 1/((ς+a)(ς+b)) and the tadpole identity (S1a, S1b) map these to item 223's T₁ and T₂.

At third order the spin traces with 0, 1, 2 or 3 generators all carry Σwᵢdᵢ = 0 or Σwᵢ tr(Σ…Σ) = 0 (appH 7926), which gives S3c. The derivatives of the t-integral are dominated by e^{−tς} for ς > 0, because the n-th Duhamel derivative grows at most polynomially in t. Hence δ, δ² and δ³ of Γ^{t₀}_ς vanish for ς > 0. No uniform remainder bound is claimed.

### 4. Transverse plane wave, closed forms

For u = A₅ = αe_p + ᾱe_{−p}, using ad e_p e_q = −2i sin(p∧q/2) e_{p+q}, with p∧q = p·Θq:
- δ(−□) = 0 and δ²(−□) = 2(ad u)², with diagonal 8|α|² sin²(p∧q/2).
- τ₁ = −|α|²(1 − e^{−|p|²/4t})/(2π²tθ₁²θ₂²).
- δF_{a5} = −(Θp)_a(αe_p − ᾱe_{−p}), which is anti-Hermitian.
- τ₂ = −|α|²|Θp|²(1 − e^{−|p|²/4t})J(t)/(4π²θ₁²θ₂²), with J(t) = ∫₀¹e^{−tr(1−r)|Θp|²} dr.
- The key Gaussian step is ∫d⁴q e^{ip·Θq} e^{−t|Θq−rΘp|²} with u = Θq. It gives e^{−|p|²/4t}/(16π²t²θ₁²θ₂²) because p·Θp = 0. The nonplanar exponent therefore carries the *Euclidean* |p|, as in item 219 ("the metric of S₂ gives the Euclidean length |p|").
- Verified by 4D Gauss–Hermite quadrature at θ₁ ≠ θ₂ (S2a, S2b). The tooth S2c, which puts |Θp| in place of |p|, fires.

The per-species second variation is −½∫dt/t e^{−tς}(dᵢτ₁ + 4kᵢτ₂), which equals the payload display. Its behaviour:
- **Large t** (ς = 0): the integrand is O(t⁻³), so it is finite.
- **Small t:** the planar terms give dᵢ/t₀ and 2kᵢ|Θp|² ln(1/t₀). The nonplanar terms converge because of e^{−|p|²/4t}.

Numerics (S4a–S4e, default and off-default):
- Species values are finite. For example, at t₀ = 10⁻³ and ς = 0: vector +135.4, ghost −27.3, spinor −108.1, sum ~10⁻¹³.
- The vector alone scales as 1/t₀ (S4c).
- At (6, 8) the log slope is −1.043039e−1 against a prediction of −1.043040e−1 (S4d).

### 5. Item 308/221's warning

Proper-time regularisation of the v-propagator at ς = 0 gives a nonplanar covariance at Θp equal to
(θ₁θ₂)⁻² ∫_{t₀}^∞ (4πt)⁻² e^{−|p|²/4t} dt = (θ₁θ₂)⁻² (1 − e^{−|p|²/4t₀})/(4π²|p|²).

Its coincident value is the limit (θ₁θ₂)⁻²/(16π²t₀) (S1c, S1d, S5). This is exactly C(s) = (1 − e^{−as})/s with a = 1/(4t₀) and coincident value C(0), the second continuum class of item 221. There the rotation form is not nonnegative at any q ≠ 0, for every coupling.

**Decision: the warning applies to the regulator, not to this result.** Under the common cut-off, the full IKKT one-loop self-energy is identically 0, so the regulator never enters the two-point function.

### 6. Obstructions searched

- **(a) Fermion operator of first order.** Not an obstruction (§1).
- **(b) Pfaffian phase.** Not regularised. The lemma of Tier 1 item 5 is as follows:
  - In an orthonormal Hermitian basis, ad X is i × (real antisymmetric).
  - With σ = (γ¹…γ⁹, i·1), M[X]* = −Σγ⊗ad X_{1..9} + i·1⊗ad X₁₀ = −M[RX].
  - Since dim M = 16(N²−1) is even, Pf M[RX] = conj Pf M[X]. This is IKKT's case 2 argument (A.19)–(A.20) applied to a reflection.
  - Proper rotations leave Pf invariant (S6h, SO(6) on directions 5–10). Improper ones conjugate it (S6i).
  - Im Pf is therefore SO(W)-invariant and odd under O(W)∖SO(W), where W ⊥ span X̄ and dim W = 10 − d.
  - By the first fundamental theorem for O(n), such a polynomial lies in the ideal of n × n determinants of the W-vectors, so its degree is at least 10 − d.
  - Numerics with parity projection in λ, at N = 4 (default) and N = 5 (off-default): slopes 6.06/6.00 for d = 4, and 3.000, 2.000, 1.000 for d = 7, 8, 9 (teeth).
  - At N = 2 and 3 the Pfaffian was real for every sampled configuration. This is recorded in notes only; it is why the test uses N ≥ 4.
- **(c) Anomalies.** In the 0-dimensional model the only anomaly-type term is IKKT's δ in (A.17), which is the phase, covered by (b). Gauge anomalies of the reduced 4D field theory are not used and not claimed.
- **(d) ς → 0.** No failure at orders 2 and 3: the integrand vanishes pointwise, and the per-species integrals converge for transverse u. For the connection and longitudinal components this is not checked (open).
- **(e) t₀ → 0.** Trivial for the sum. Per species it diverges (§4).
- **(f) A non-common cut-off** (t₀ depending on the species). The 1/t₀ᵢ terms do not cancel. This is a bounded obstruction to that variant only.

### 7. Comparison with the original target

This does not derive Assumption ass:dictionary and does not re-derive any chain. It turns one conditional input of route (b) sub-problem 2, the reconstruction beyond Gaussian order, into a non-formal statement at its two-point level, still conditional on the supplied content.

### Literature

- **IKKT1997 (hep-th/9612115).**
  - (3.14) and (3.51), and the appendix case 2, were read in the extracted text.
  - The record was verified by the 312 gatekeeper (arXiv; NPB 498, 467).
  - citecheck returns NO-IDENTIFIER for this key (as recorded in 312), so the record check rests on that manual arXiv verification.
- **Not independently verified:**
  - the Nishimura–Vernizzi statements on the phase for lower-dimensional configurations (not cited);
  - the reality of the SU(2) and SU(3) Pfaffian in the literature (not cited; numerics only);
  - the fact, used in notes only and not in the payload, that the one-loop β coefficient of the reduced theory is b = −(c₀/6 + 2c₂). It reproduces 11/3, 3, 2 and 0 for (4,0), (4,4), (6,8) and (10,16).

## Claim classification

| Claim | Class |
|---|---|
| Per-unit-volume trace dᵢ/(16π²t²θ₁²θ₂²) of e^{−tHᵢ} and 1/(4π²\|θ₁θ₂\|) states per volume | established |
| Duhamel difference terms trace class for Schwartz A | established (standard HS argument, §2) |
| Per-t identity δ²ΣwTr e^{−tH} = c₀τ₁ + 4c₂τ₂ | established |
| Identification of the t-integrals of τ₁ and τ₂ with item 223's T₁ and T₂ | formal (separately divergent at small t) |
| Orders 1–3 vanish at every t₀ > 0, ς > 0 at (10, 16), and in the t₀ → 0 limit | established given the content; conditional (content supplied) |
| Transverse closed form, planar/nonplanar divergences, ς = 0 finiteness | established (closed form plus quadrature) |
| Proper-time kernel = item 221 class with a = 1/(4t₀) | established |
| Transverse one-loop two-point function = m = 0 Gaussian, non-formal, ς ≥ 0 | conditional (content, one loop, modulus) |
| Reflection positivity of the transverse two-point function, as the one-loop part of item 217's input (i); not measure positivity | conditional |
| PV and window keep the identities; window not gauge covariant; species-dependent cut-off fails | established |
| Pf(RX) = conj Pf(X) and degree ≥ 10 − d of Im Pf | established (finite matrices); numerical exponents |
| Phase lemma at the constant block | conditional on an unconstructed covariant regularisation |
| Four-point function, chaos ≥ 2, interacting measure, uniform remainder | unresolved |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`. One new paragraph, inserted immediately before the unique anchor
`\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:` (PRE line 3327).
- The anchor is preceded by item 223's closer, "…the reconstruction remains an input.\r\nThey do not derive Assumption~\ref{ass:dictionary}, and this paragraph does not close Problem~A.\r\n\r\n". The generator asserts this.
- Nothing is replaced, and all existing text stays.
- No stale passage elsewhere needs to change. Item 223's own scope line ("they do not treat the limit ς→0, a regularisation at finite N …") stays true as written, because it is scoped to its own formal statement. The new paragraph records the refinement.

```latex
\paragraph{The one-loop self-energy at the constant block with a common proper-time cut-off (conditional; not closure).}
Keep the constant block, the content, the operators \(H_i\) and the notation of the preceding paragraph, and regularise the one-loop effective action by one proper-time cut-off \(t_0>0\) common to all species,
\[
\Gamma^{t_0}_\varsigma=-\frac12\sum_iw_i\int_{t_0}^\infty\frac{\mathrm dt}{t}\,\mathrm e^{-t\varsigma}\operatorname{Tr}\mathrm e^{-tH_i},
\qquad\varsigma\ge0,
\]
with the spinor entering through its operator \(H_i\), the square of its Clifford operator on the chiral subspace as in~\cite[Equation~(3.14)]{IKKT1997}, so that the cut-off is common although that operator is of first order, and only the modulus of the fermion determinant is regularised.
Each \(H_i\) is covariant under unitary conjugation of the matrices, so \(\Gamma^{t_0}_\varsigma\) is invariant under the background gauge transformations.
At the constant block \(\mathrm e^{-tH_i}\) is not trace class: per unit volume of the symbols its trace is \(d_i/(16\pi^2t^2\theta_1^2\theta_2^2)\), that is \(d_i/(4t^2|\theta_1\theta_2|)\) per state of \(\mathcal H\), whose states have density \(1/(4\pi^2|\theta_1\theta_2|)\) per unit volume, and the sum of these traces with the weights \(w_i\) vanishes at every \(t\) since \(c_0=0\).
For fluctuations whose Weyl symbols are Schwartz functions, the terms of the Duhamel expansion at fixed \(t>0\) of the difference of \(\operatorname{Tr}\mathrm e^{-tH_i}\) between \(\bar X+A\) and \(\bar X\) are trace class: each contains a left or right multiplication by such a symbol, a product of two multiplications by square-integrable symbols, and each of these composed with \(\mathrm e^{-rt(-\Box_{\bar X})}\), \(r>0\), is a Hilbert--Schmidt operator.
With \(E_r=\mathrm e^{-rt(-\Box_{\bar X})}\), \(0\le r\le1\), the terms with one generator again drop out and
\[
\delta^2\sum_iw_i\operatorname{Tr}\mathrm e^{-tH_i}=c_0\,\tau_1(t)+4c_2\,\tau_2(t),
\]
with the species-independent traces
\[
\tau_1=-t\operatorname{Tr}\bigl[\delta^2(-\Box)\,E_1\bigr]+t^2\int_0^1\operatorname{Tr}\bigl[\delta(-\Box)\,E_r\,\delta(-\Box)\,E_{1-r}\bigr]\,\mathrm dr,
\]
\[
\tau_2=t^2\int_0^1\sum_{a<b}\operatorname{Tr}\bigl[\mathrm{ad}\,\delta F_{ab}\,E_r\,\mathrm{ad}\,\delta F_{ab}\,E_{1-r}\bigr]\,\mathrm dr,
\]
which, integrated against \(-\tfrac12\mathrm e^{-t\varsigma}\,\mathrm dt/t\) over \(t>0\), give formally, since these integrals diverge separately at small \(t\), the traces \(\tfrac12c_0T_1-2c_2T_2\) of the preceding paragraph.
The terms with up to three factors cancel by the same species identities at each \(t\), so with the content above the first three variations of \(\Gamma^{t_0}_\varsigma\) at \(\bar X\) vanish for every \(t_0>0\) and \(\varsigma>0\), each species contributing a finite term, and their limit as \(t_0\to0\) is zero.
For a transverse component \(u=\alpha e_p+\bar\alpha e_{-p}\), with \(e_p\) the Weyl image of \(\mathrm e^{\mathrm ip\cdot x}\), species \(i\) contributes to the second variation, per unit volume of the symbols, \(w_i\) times
\[
\frac{|\alpha|^2}{4\pi^2\theta_1^2\theta_2^2}\int_{t_0}^\infty\mathrm e^{-t\varsigma}\bigl(1-\mathrm e^{-|p|^2/4t}\bigr)\Bigl(\frac{d_i}{t^2}+\frac{2k_i\,|\Theta p|^2J(t)}{t}\Bigr)\mathrm dt,
\]
with \(k_i=\operatorname{tr}(\Sigma_i^{12}\Sigma_i^{12})\), \(J(t)=\int_0^1\mathrm e^{-tr(1-r)|\Theta p|^2}\,\mathrm dr\), \(|\Theta p|^2\) the multiplier of \(-\Box_{\bar X}\) and \(|p|\) the Euclidean length, the terms \(1\) and \(\mathrm e^{-|p|^2/4t}\) being the planar and nonplanar parts.
Each is finite for \(t_0>0\), also at \(\varsigma=0\) for \(p\neq0\); as \(t_0\to0\) the planar parts diverge like \(d_i/t_0\) and \(2k_i|\Theta p|^2\ln(1/t_0)\) and the nonplanar parts converge.
With the content above the integrand of the species sum vanishes identically, also at \(\varsigma=0\), whereas for \(D=6\), \(s=8\), where \(c_0=0\) and \(c_2=-1\), the sum diverges like \(-2|\Theta p|^2\ln(1/t_0)\) times the prefactor (exact, with numerical checks).
Restricted to the contraction of one transverse component \(v\) in the term \(V\) of the paragraph on rotation positivity, the same cut-off at \(\varsigma=0\) gives a nonplanar covariance at \(\Theta p\) that is a positive multiple of \((1-\mathrm e^{-|p|^2/4t_0})/|p|^2\), with coincident value its limit at \(p=0\): this is the cut-off of the paragraph on the massless one-loop two-point function at finite \(N\), with parameter \(1/(4t_0)\), for which the rotation form is not nonnegative on the time-zero fields at any \(q\neq0\).
With the content above no self-energy remains on which the cut-off could act: at every \(t_0>0\) and \(\varsigma\ge0\), and in the limit \(t_0\to0\), the resummed one-loop two-point function of a transverse component is the Gaussian one with \(m=0\), without the formal step and the shift of the preceding paragraph.
Its covariance is reflection positive for \(\varrho\) with the positive half \(x^2>0\), by the formula of the paragraph on a reflection of the Gaussian fluctuation measure, and its rotation form on the time-zero fields is nonnegative.
For the reconstruction from the Euclidean Gaussian measure, an input of the paragraph on the modular group of the Jordan-cut algebra, this gives beyond the Gaussian order, in this class and at one loop, the reflection positivity of the two-point function of the transverse components, and not that of the measure; the one-loop four-point function, whose leading term has the form of the quartic terms of~\cite[Equation~(3.51)]{IKKT1997}, the higher chaoses and the positivity of the interacting measure are not treated.
A combination \(\sum_j\beta_j\ln(H_i+\varsigma+M_j^2)\) with coefficients \(\beta_j\) and masses \(M_j\) common to all species, or a common window \(g(-\Box_{\bar X})\) multiplying each \(\ln(H_i+\varsigma)\) inside the trace, keeps the identities by the same argument (also checked numerically at \(N=3\) about commuting matrices), the window without background gauge invariance; a cut-off that differs between species does not, since the planar parts above have species-dependent coefficients.
The phase of the fermion determinant is not regularised by \(\Gamma^{t_0}_\varsigma\).
For finite traceless Hermitian matrices, in an orthonormal basis of Hermitian generators and with the ten \(16\times16\) Clifford blocks of the chiral spinor taken as nine real symmetric ones and \(\mathrm i\) times the identity, the fermion matrix obeys \(M[X]^\ast=-M[RX]\), with \(R\) the reflection of the tenth matrix, so \(\operatorname{Pf}M[RX]\) is the complex conjugate of \(\operatorname{Pf}M[X]\), as in the case of a vanishing matrix in~\cite[Appendix]{IKKT1997}.
Since the Pfaffian is invariant under proper rotations of the matrices, for \(\bar X\) spanning \(d\) directions the imaginary part of \(\operatorname{Pf}M[\bar X+A]\) is a polynomial in \(A\) invariant under the rotations of the other \(10-d\) directions and odd under their reflections, hence of degree at least \(10-d\) in the components of \(A\) along them; for \(d=4\) the phase does not enter the first five variations wherever \(\operatorname{Pf}M[\bar X]\neq0\) (exact; the exponents \(6\), \(3\), \(2\), \(1\) for \(d=4,7,8,9\) are also found numerically at \(N=4\) and~\(5\)).
At the constant block this applies to a regularisation of the phase covariant under the rotations of the six transverse directions and conjugated by their reflections; no such regularisation is constructed here.
These statements are for the constant block, one loop, the content supplied as in the preceding paragraph, the cut-off stated and the modulus of the fermion determinant, with the statement at \(\varsigma=0\) for the transverse components; they concern the variations of order up to three and not a bound on the remainder uniform in \(\varsigma\), and the statement on the phase is for finite matrices.
They do not treat higher loops, nonconstant backgrounds, the Lorentzian contraction, a regularisation at finite \(N\) that keeps the cancellation or the interacting measure; the content is supplied, not derived, and beyond the two-point function at one loop the reconstruction remains an input.
They do not derive Assumption~\ref{ass:dictionary}, and this paragraph does not close Problem~A.
```

- **References and citations.** `\ref{ass:dictionary}` resolves (ch03:362). `\cite{IKKT1997}` resolves (bib l.102).
- **Bibliography and labels.** No bib change, no new label.
- **Cross-references.** The paragraphs it refers to by name are "the paragraph on rotation positivity" (item 219), "the paragraph on the massless one-loop two-point function at finite N" (item 221), "the paragraph on a reflection of the Gaussian fluctuation measure" (item 218) and "the paragraph on the modular group of the Jordan-cut algebra" (item 217). Each heading exists verbatim in the same section and matches item 223's own naming style.

## Verification scripts

- `verify_313.py`, with output in `verify_313.out` (default) and `verify_313_offdef.out` (`--offdef`). It runs checks S1–S6, as listed in the docstring.
- Round-2 re-runs: `verify_313_r2.out` and `verify_313_offdef_r2.out`, each byte-identical to its r1 output.
- `build_payload_src_r2.py` applies the four review-r1 snippets to `payload_src_r1.tex`, each old sentence exactly once, and writes `payload_src_r2.tex` (LF).
- `make_payload_r2.py` (a new file; r1 is unmodified), with output in `make_payload_r2.out`. It is the generator: PRE pin, anchor and item-223 adjacency asserts, kit guards, escape survival, package guards (17 status lines unchanged) and the r2 wording guard, with 5 controls including one that must fire on the r1 payload. It writes `appH-spliced-r2.tex` and POST.
- `cert_r2.out` is the out-of-repo compile certificate.
- `build_proposal_r2.py` derives this document from proposal-r1.md by exactly-once edits.
- The r1 artefacts (`make_payload_r1.*`, `payload_src_r1.tex`, `appH-spliced-r1.tex`, `cert_r1.out`) are kept unchanged for audit.

**Reproduction pack** (run from the repo root, each run under 3 min):

```
python proposals/313-a-continuum-window-common-regulator/verify_313.py
  -> 61 PASS, "TEETH FIRED: 14", "RESULT: ALL PASS"
     invariants: S2b quad = closed to 1e-8 (e.g. 6.5767736205e-03); S4d slope -1.043039e-01 vs pred -1.043040e-01;
     S6f d=4 slope 6.063; S6g 3.000/2.000/1.000; S6d Pf(RX) = conj Pf(X)
python proposals/313-a-continuum-window-common-regulator/verify_313.py --offdef
  -> 61 PASS, "TEETH FIRED: 14", "RESULT: ALL PASS"  (theta=(2.1,0.35), N=5 Pfaffian: d=4 slope 6.002; S4d -8.041363e-02 vs -8.041364e-02)
python proposals/313-a-continuum-window-common-regulator/build_payload_src_r2.py
  -> r1 sha1 dbd1161b430e2ffc46501e0649111d7126c985c5 8161 B
     r2 sha1 5c2e3ed18dca5183f3ced6e102bbf6ebe9f10f08 8321 B, 4 replacements each exactly once
python proposals/313-a-continuum-window-common-regulator/make_payload_r2.py
  -> payload guards: CLEAN; 34 CTRL-FIRED (23 kit + 6 package + 5 r2-wording); escape survival OK (161 backslash commands)
     GUARD status=True crlf=True noeps=True nolabel=True closer=True accounting=True slice=True
     status lines unchanged: 17; GUARD r2-wording=True (required 5, forbidden 4)
     CTRL-FIRED r2-missing-wi / r2-unsigned-density / r2-vague-two-point / r2-formally / r2-on-r1-payload
     PRE   sha1 8869d13d2e836d4040e0dabbedf4f9289af40ea5  1769625 B
     INS   sha1 573e05aa630046956672c41dcc2035c78bbb85b3  8364 B  CRLF=43
     POST  sha1 030cad22f36e441ad83d24351421df3898d5085e  1777989 B
     anchor PRE line 3327, POST line 3370; payload POST lines 3327-3369; refs ['ass:dictionary']; cites ['IKKT1997']; GENERATOR OK
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/313-a-continuum-window-common-regulator/appH-spliced-r2.tex --probe "common proper-time cut-off" --probe "and not that of the measure" --probe "diverge separately at small"
  -> 030cad22f36e441ad83d24351421df3898d5085e chapters/appH-microscopic-proofs.tex (1777989 B)
     rc=[0, 0, 0, 0]; undefined citations 0, undefined references 0, multiply defined 0; bibtex Warning-- 0
     Overfull hbox: total 0, > 2.0pt 0, max 0.000pt; 702 pages; probes 1/1/1
     git diff --check rc=0, control FIRED; CERT PASS
```

**Teeth:**
- S2c: a wrong nonplanar norm.
- S3d (×6): two unbalanced contents, each at t = 0.05, 0.4 and 2.3, give a nonzero per-t sum equal to c₀τ₁ + 4c₂τ₂. These are (D = 6, Weyl s = 4), with c₀ = 2 and c₂ = −1.5, which is not count-balanced, and (D = 4, Dirac), with c₀ = 0 and c₂ = −1.5, which is count-balanced but not c₂-balanced. (Round 1 called both count-balanced; corrected per review-r1 F6.)
- S4c: the vector alone diverges like 1/t₀.
- S4d: the (6, 8) log slope.
- S6g (×3): exponents 10 − d.
- S6i: an improper rotation conjugates Pf.

File hashes: `verify_313.py` b73b362a908d2110ea5c03b201ab5f20be75387e (unchanged); `make_payload_r2.py` ddfc9dc95bdfeb6ffc61728afdb1635bae5368ec; `build_payload_src_r2.py` 44347a402a9dc0c6339ae0dcfed305295b876f74; `payload_src_r2.tex` 5c2e3ed18dca5183f3ced6e102bbf6ebe9f10f08; `appH-spliced-r2.tex` 030cad22f36e441ad83d24351421df3898d5085e. r1 files are unchanged: `make_payload_r1.py` fd10d585ec068a931c6af09b44419c222c05cb45, `payload_src_r1.tex` dbd1161b430e2ffc46501e0649111d7126c985c5.

## Decisions Taken

1. **Regulator: proper time on Hᵢ, rather than PV or a background window.**
   - It is background-gauge invariant and common by construction, and it is IKKT's own presentation of the fermion through the square.
   - PV and the window are recorded as also keeping the identities. The window was rejected as the main regulator because it is not gauge covariant.
2. **Notation.**
   - t₀ instead of ε, because ε is item 219's coupling constant.
   - r for the Duhamel parameter, because s is the spinor component count.
   - βⱼ for the PV coefficients, because cⱼ would clash with c₀ and c₂.
   - A generator guard with a control enforces the first two.
3. **The ς = 0 claim is restricted to transverse components.** These are the only ones whose per-species large-t integrability I verified. The general claim is kept at ς > 0. This favours an honest, extendable statement over an over-broad one.
4. **Item 308/221's warning.** It is decided as "applies to the regulator class, not to this content", and this is recorded in the manuscript as a positive structural point. A nonzero self-energy would be exposed to the item 221 no-go.
5. **Pfaffian lemma: included, as finite-matrix exact.** It answers question 2 (the phase as an obstruction) at the order that matters, using IKKT's own reflection argument. The constant-block transfer is stated as conditional.
6. **No edit to item 223's text.** Its scope sentence stays true. Adding text is the smallest accurate change.
7. **No PRIOR-CLAIM-ERROR.** Item 223's "formal for operators" was accurate. This package strengthens it and corrects nothing.

8. **Round 2: the gatekeeper's snippets are applied verbatim, with no rewording.** The F1–F5 fixes only narrow the text or make it precise, and the mathematics is unchanged. The cert probes are switched to rendered phrases that are new in r2, because probes match PDF text and not TeX source (a first attempt with a source-string probe returned 0 and CERT FAIL; this was not a payload defect, and the rerun passed with all three probes at 1).

## Milestone assessment

Routine, with no breakthrough. It makes one conditional input of route (b) sub-problem 2 non-formal at the two-point level, still with the content supplied. No critical-path step is derived from the matrix theory without supplied inputs.

## Status-label recommendation

The current critical-path list, from ch17 and app:status, is A, B, C, D1, E, F, G-derived and N. Affected label: A only, which should stay OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL. No change.

## Author decision needed

None new. The O1/O2 matter-content decision on package 311 remains with the author. This package keeps the "content supplied" wording, which is valid under either option.

## Remaining open step

To close Problem A, route (a) or route (b) is still needed in full. Within route (b) sub-problem 2, and beyond this package, the open avenues are ranked derivation-first:

1. **One-loop four-point / chaos-2 positivity at the constant block.**
   - The first nonzero term is order A⁴, coming only from four ad δF insertions with Σwᵢ tr(Σ⁴) ≠ 0. With the same cut-off it is UV-finite as t₀ → 0 (four heat kernels in 4D), so it is a well-defined object.
   - Its reflection and rotation positivity on the time-zero fields would extend input (i) to the four-point level.
   - Positive-aimed, and not gated beyond the content.
2. **A finite-N common regulator with a controlled non-central error** (item 223 avenue 2).
   - The per-t identity transfers verbatim. At finite N the extra terms are the Σ-traces of ad F̄ ≠ 0, which are first order in the non-central part.
   - A bound on them at large N would give a finite-N version.
3. **ς = 0 and the remainder bound** for the connection and longitudinal components.
4. **A covariant regularisation of the phase at the constant block.** It would make the phase lemma non-formal there.
5. **Listed only:** other contents. The count-balanced ones fail by item 223 and by S4d, giving the same no-go in a further class.

Gated: all of the above remain conditional on the content (package 311, AUTHOR). The time-zero/wedge equality, item 217's input (ii), is untouched.

## Special instructions for the gatekeeper

- Round 2: check that payload_src_r2.tex differs from r1 by exactly the four review-r1 snippets (`build_payload_src_r2.py` asserts each exactly once; `diff payload_src_r1.tex payload_src_r2.tex` shows 4 changed lines).
- Do not let the paragraph be read as deriving the content, positivity of the interacting measure, the reconstruction beyond the transverse two-point function, or ass:dictionary.
- Re-derive:
  - the per-t identity (spin traces);
  - the closed forms for τ₁ and τ₂, especially that the nonplanar exponent uses the Euclidean |p| because p·Θp = 0;
  - the identification with item 221's cut-off (a = 1/(4t₀), coincident value C(0));
  - M[X]* = −M[RX] in the stated basis.
- Check the invariant-theory step: an O(n)-odd, SO(n)-invariant polynomial has degree ≥ n in the W-vectors.
- Off-default: run `--offdef`. Also try other seeds, or N = 6 for S6 (slow but under 10 min).
- Trace-class argument (§2): check that the polar factorisation W(f) = G·K with G and K Hilbert–Schmidt, together with the e^{−rt(−□)}L_G HS bound, is acceptable at the stated level of detail.
- The ς = 0 claim is for transverse components only. Make sure the text never extends it.
