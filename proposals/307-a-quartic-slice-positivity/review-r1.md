VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/1

## Verdict
The core mathematics checks out: the reduction lemma, the m>0 first-order negativity and the regularised four-leg indefiniteness all hold. One major tiering error must be fixed before integration. The payload states as established that the resummed two-point function at m=0 is reflection positive. That claim is only formal, because the resummed Gaussian exists only when the coincident value c is infinite (UV/IR mixing). Four minor wording and number corrections are also needed.

## Source reading
- **Mode:** digest plus targeted reads. This is not a 5th item and is not structural, so no full scan was done.
- **Pin:** appH re-hashed at the start and at the end: `decfa75a5483b5e92ddf2d13548afbfe735cafbd` / 1746776, equal to the PRE pin. The dirty tree is expected.
- **Read in full:**
  - appH L1–24 (ledger label of Problem A);
  - L3105–3146 (item 217);
  - L3148–3193 (item 219);
  - L3195–3225 (Missing step);
  - the head of the Jordan cut (L3942ff);
  - the BW / GomisMehen caveat of the Rényi-trace paragraph (L6254ff, its closing scope sentence);
  - ch17 `sec:ch17-done` (L710–730);
  - ch03 L130–240 (eq:Smatrix, def:matrix-coords-ext);
  - proposal 306 review-r2 (open avenues).
- **Package read in full:** proposal-r1, notes.md, verify_307.py, make_payload_r1.py (guards section), payload source, cert log.
- No files were unreadable.

## Claim under review
- **Target:** Problem A, route (b), sub-problem 2. This is item 219's avenue h2: rotation positivity beyond the Gaussian order, on the way to an interacting state space for the BW step that item 217 lacks (L3141).
- **Status quoted from the ledger:** "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- **Chapter 17:** the Problem A item is "Assumption~\ref{ass:dictionary} is derived, or the chains of the other items are re-derived without invoking it." The current critical-path set is A, B, C, D1, E, F, G-derived and N, consistent with the ledger; no discrepancy found.
- **Claims:**
  - (T1a) A symmetrisation lemma.
  - (T1b) A first-order tadpole: positive at m=0, with the self-energy resummed; negative on null vectors at m>0.
  - (T2) The four-leg first-order form is indefinite on products of null vectors in a fuzzy-torus regularisation.
  - (T3) Persistence for N=21–41.
  - The strict class of functionals of the fields at x²=0 is left undecided.
  - No label change is proposed.

## Checks performed
**Reproduction pack**
- `verify_307.py`: ALL PASS 54/54. `--offdef`: ALL PASS 50/50.
- `payload_kit.py selftest`: SELFTEST PASS (23 controls).
- Generator: rc 0, 45 CTRL-FIRED, 0 DEAD. INS `934d78fe…`/8039 (CRLF only, ends with a blank-line join), POST `845ff915…`/1754815.
- My own splice, `pre.replace(anchor, payload+anchor)` at the full anchor: anchor count 1, POST sha1 and size equal, byte-identical to the shipped spliced file.
- Cert re-run (my own out-of-repo scratch): CERT PASS, rc [0,0,0,0], 0 undefined, 0 Overfull boxes, 696 pages, both probes 1, diff-check control fired.
- The payload has no `\cite` and changes no bib, so citecheck does not apply.
- The Grosse–Wulkenhaar abstracts are cited only in the proposal, not in the payload. I did not check them independently.

**T1, the lemma (re-derived)**
- Point maps: R̄ = σ̄₁ϱ̄, all commuting involutions. For F∘ϱ = F, (F∘R)(φ) = F(ϱσ₁φ) = F(σ₁φ).
- The chain is ∫conj(F∘σ₁)G d(σ₁)_*μ = ∫conj(F)(G∘σ₁)dμ = ∫conj(F)(G∘R)dμ = ∫conj(F∘R)G dμ. It uses R_*μ = μ and R² = 1. This is correct and exact.
- **Hypotheses are exactly stated:**
  - R-invariance of μ holds: unitary conjugation preserves ‖[u,v]‖², and the π-rotation preserves S₂.
  - μ_s ∝ e^{−S₂−V₊}cosh V₋ follows from e^{−V}+e^{−V∘σ₁} with V∘σ₁ = V₊−V₋. Only V₊ enters at first order.
- **It is outside 219's lemma.** The item-219 lemma (L3179–3180) needs all test functions supported in the half-space. Its negativity comes from ϱ-odd data (L3178). On ϱ-even data, S acts trivially.
- The Gaussian is σ₁-reflection positive: item 219's ϱ-RP conjugated by the inner π/2 rotation, which preserves S₂ and is not an automorphism-induced det +1 map. Correct.
- The lemma is elementary but correct and measure-general.

**T1, the tadpole (re-derived)**
- ‖[u,v]‖² = ⟨u, ad_v² u⟩ and ad_v²u = v²u − 2vuv + uv².
- Moyal phases: e^{ik}⋆e^{ip}⋆e^{−ik} = e^{ip}e^{−ik·Θp}. So the multiplier of M is 2(C(0) − C(Θp)) ≥ 0, with kernel ∝ C̃(Θ⁻¹w).
- Σ_μ|Θ(Θ⁻¹w)|² = |w|², so k(w) = κ′/(|w|²+m²). Correct.
- **m>0:**
  - Per transverse mode the kernel is (2π²/|q|)e^{−|q|√(r²+m²)}. It is strictly log-concave, so the 2×2 Hankel determinant is negative (D4 confirmed), and there is a negative direction.
  - Dirichlet potentials range over all of C_c^∞(x¹>a).
  - The local term ⟨σ₁G, cG⟩ vanishes for every regulator, because the supports are disjoint. So the first-order negativity holds as the regulator-removal limit.
  - On null vectors, all leg–leg cross contractions vanish, which I verified by Wick. The first-order term is +(1/g²)⟨σ₁G, k∗G⟩.
  - This is exact, as claimed.
- **m=0:** k ∝ 1/|w|² is reflection positive, so the cross term is of positive type and the first-order term on null vectors is ≥ 0. That part is exact. The resummed statement is not (see the major finding below).

**T2, regularisation**
- A2–A5 hold to ≤1e-12 at N=15 (default) and N=13 (offdef): R is the inner parity conjugation, ϱ = σ₂ is the transpose, σ₁ = P∘T∘P, and V is invariant. The A6/A7 controls have teeth.
- The removed bonds in `build_gauss` are the x¹-bonds across the antipodal seam c = ±(N−1)/2, not at the edge. This gives a σ₁-symmetric nearest-neighbour Gaussian on a cylinder segment, which is exactly Markov and site-reflection positive.
- The conditional-covariance route gives leak ≤ 1e-16, consistent with E0.

**T2, four-leg reduction**
- On products of null vectors, each u-leg (and each v-leg) of θF has zero Gaussian contraction with the corresponding leg of F. All four legs must therefore contract into V.
- G₁ = −E₀[θF·F·V] = −(1/2g²)·∂⁴V. The code's t1/t3 terms match 2Re(⟨[u₁,v₁],[u₂,v₂]⟩ + ⟨[u₁,v₂],[u₂,v₁]⟩).
- **Is the null-vector test the right test?** Yes. In the finite model, V ≥ 0 is polynomial, so λ ↦ ⟨θF,F⟩_λ is C^∞ on [0,∞). With ⟨θF,F⟩₀ = 0, G₁(F) < 0 means RP fails for all small λ = g² > 0 at that fixed F. This makes it a genuine first-order no-go in the regularised model, not an artefact of the test.
- The mechanism is the nonlocality of the star product across the cut, at the fixed Moyal scale. The symbol half-space equals the range of the Jordan cut (L3166), so the half-space is the manuscript's own matrix-built subsystem, not an artefact of the regularisation.

**Independent check**
I wrote my own script: my own Weyl map, legs built from the full conditional covariance, and the four-leg coefficient extracted by ±1 sign-averaging of ‖[au₁+bu₂, cv₁+dv₂]‖², without using the t1/t3 formula.

| N | m | ratio λ_min/λ_max | negative |
|---|---|---|---|
| 29 | 0.9 | −0.63 | 34/81 |
| 37 | 1.0 | −0.53 | 35/81 |
| 31 | 0 | −0.54 | 35/81 |

The m=0 row confirms directly, in 2D, that the obstruction does not need m>0.

**Controls**
- E3 (site-local vertex gives 0) is the locality / Poisson-order check.
- E4/E5 (rank-one ℓ_ijℓ_kl, with sign ±) confirm the sign convention. They are meaningful but elementary.

**Persistence on the slice (off-default)**
For the on-slice ("ray") families, the ratio λ_min/λ_max is:

| family | N=21 | N=25 | N=31 | N=41 | N=51 |
|---|---|---|---|---|---|
| near-ray | −0.0032 | −0.0048 | −0.013 | −0.028 | −0.034 |
| far-ray | −0.17 (L=2) | — | — | −0.0033 | — |

The near-ray negativity does not decay with N. It falls outside the payload's stated on-slice range.

**4D transfer**
With parallel transverse momenta the θ₂ phases vanish, so cos(q·x⊥) factors multiply pointwise. The 4D form is ∫cos⁴ times the 2D form, with mass² m² + θ₂²q². V₋ ∝ sin A sin B vanishes (C1). This is exact, and it inherits the tier of the 2D result.

**Strict slice class**
K₀(x) = ∫₁^∞ e^{−xt}(t²−1)^{−1/2}dt. The Laplace transform is injective, and tensor powers of a positive definite form are positive definite. Correct on polynomial functionals.

## Findings
1. **Major. Location:** payload source L27 (the "For \(m=0\)" sentence); proposal Tier 1 item 3, claim-table row 5.
   - **Finding:** The resummed Gaussian is stated to be reflection positive "by the standard criterion", with no formality caveat.
   - **Reason:**
     - The multiplier of M is 2(C(0) − C(Θp)). It is nonnegative only if c = C(0), which is infinite.
     - The multiplier of k∗ is C(Θp), which grows without bound as p → 0 for every m. This is the UV/IR-mixing pole.
     - With a finite renormalised c, the resummed precision Q(p) + m² + 2g²c − 2g²C(Θp) is negative at small p, so the measure does not exist.
     - With c regulated consistently, the regulator also acts on k. The proposal itself notes that such regulators can destroy complete monotonicity.
     - So the claim "C⁻¹ + g²M ≥ C⁻¹" uses an infinite c, and the resummed statement is formal. Only the first-order statement on null vectors (≥ 0 at m = 0) is exact.
   - **Required action:** Use the corrected sentence below. Re-tier row 5 as "first order on null vectors: exact; resummed: formal (existence not shown, UV/IR)". Update the token pin `\varrho` from 13 to 12 and regenerate.
2. **Minor. Location:** payload L32.
   - **Finding:** "with one line of bonds parallel to the edge removed" reads as if the bonds at the edge were cut.
   - **Reason:** The code removes the x¹-bonds across the antipodal seam.
   - **Required action:** Replace `with one line of bonds parallel to the edge removed` with `with the bonds that cross the line opposite to the edge removed`.
3. **Minor. Location:** payload L33.
   - **Finding:** The on-slice ratio range is too narrow for the stated N range.
   - **Reason:** I measured −0.0032 (N=21, near-ray), −0.0048 (N=25) and −0.0033 (N=41, far-ray), all inside "N from 21 to 41".
   - **Required action:** Replace `between \(-10^{-1}\) and \(-10^{-2}\) for families on it` with `between \(-10^{-1}\) and \(-3\times10^{-3}\) for families on it`. Add these runs to the table.
4. **Minor. Location:** payload L15, L16, L37.
   - **Finding:** "time-zero data" in item 217 (L3114) includes the momenta. The momenta are ϱ-odd, and on them the rotation form is minus the σ₁ form. So "Functionals of the time-zero data are ϱ-invariant" is false as worded.
   - **Required action:**
     - Replace `Functionals of the time-zero data are \(\varrho\)-invariant,` with `Functionals of the time-zero fields are \(\varrho\)-invariant, unlike those of the time-zero momenta,`.
     - Replace `among them the functionals of the time-zero data in \(R_a\)` with `among them the functionals of the time-zero fields in \(R_a\)`.
     - Replace `On functionals of the time-zero data in \(R_a\) alone` with `On functionals of the time-zero fields in \(R_a\) alone`.
     - Fix the same point in proposal §(1) and Decision 1: the Δ^{1/2} correspondence covers the field vectors, not the momentum vectors.
5. **Minor (proposal and ledger only).**
   - **Finding:** "Item 219's open-avenue h2 is answered by this paragraph in its stated class" overstates.
   - **Reason:** h2 was posed (306 review-r2 L112) as rotation positivity of the slice marginal, which this package explicitly leaves undecided.
   - **Required action:** In the proposal and the ledger, say that h2 is decided negatively on the ϱ-invariant closed-half-space class, at first order, in the regularisation, and that h2 proper (the slice marginal) remains open as a relative-bound question.

No LaTeX, label, anchor or margin defects were found. There is no process language. The single closing status sentence is correct.

**Derivation-first assessment (directive 2026-11-20).**
- The positive content is modest. The lemma is an exact but elementary identity. Once corrected, the m=0 tadpole positivity is exact only at first order on null vectors.
- Most of the package's weight is a bounded obstruction. Still, it genuinely redirects h2: the Euclidean σ₁-OS route on closed-half-space data, which carries edge-hyperplane null vectors, fails at first order. That leaves the slice-only relative bound and the Hamiltonian route.
- Under rule 8 it qualifies as progress. Further no-go variants of this class (the proposal's own avenue 6) should not be dispatched.

## Scope of what is established
**Exact**
- The symmetrisation lemma, for any R-invariant measure and ϱ-invariant F, G.
- The equivalence of rotation positivity on ϱ-invariant closed-half-space data with σ₁-RP of μ_s on those data.
- The form of μ_s, and the facts about V₊ and V₋.
- The tadpole kernel k = κC̃(Θ⁻¹w) = κ′/(|w|²+m²).
- First order on null vectors: ≥ 0 at m=0 and takes negative values at m>0, for the v-contraction only, with no cubic bubble.
- Vanishing at Poisson order; the 4D parallel-momentum reduction; positive definiteness of the Gaussian form on the time-zero-field class.

**Formal**
- Reflection positivity of the resummed two-point function at m=0.

**Exact within the regularisation; numerical for the continuum constant block**
- The four-leg first-order indefiniteness: in the fuzzy torus with odd N and the seam-cut lattice Gaussian, for N=21–51 tested, masses 0–1.5, and on-slice sources.

**Class of the no-go**
The constant block; two transverse scalars; V = (1/2g²)‖[u,v]‖²; first order in V; σ₁-RP of μ_s (equivalently the rotation) on ϱ-invariant functionals of the closed half-space x¹ ≥ a; the fuzzy-torus regularisation.

**Status**
- PROGRAMME-CONDITIONAL downstream. Problem A remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. h2 proper remains OPEN.

**Relaxations that could still favour the derivation, ranked**
1. Restrict the class to time-zero fields only (relax b): a relative bound −G₁ ≤ C·G₀ on the slice class, which has no null direction. This is the most promising, and is the proposal's avenue 1.
2. Relax f (Euclidean splitting): an interaction picture on item 219's Fock space, with the caveat that x² is the Moyal partner of x¹.
3. Relax d: add the cubic connection bubble to the two-point test.
4. Relax the regularisation of c, to find whether some regularisation of the coincident value keeps k reflection positive at m=0. This is needed to make the resummed statement non-formal.
5. (Listed only) A second-order or resummed treatment of the four-leg term. Item 219 already records that the c/e pairing class (GomisMehen) is not removed by any inner choice.

## Recommended disposition
Revise (r2) with findings 1–5. Regenerate with the `\varrho` pin at 12, and re-cert. Then it can be integrated.

## Corrected snippet
For finding 1, no new assumptions are needed. Replace verbatim:

```
For \(m=0\), \(k\) is a multiple of the covariance \(1/\lvert w\rvert^2\) of the massless field in four dimensions, which is reflection positive for \(\sigma_1\); this coupling is then of positive type, and the Gaussian measure of \(u\) with this action, the two-point function at first order with the self-energy resummed, is reflection positive for \(\sigma_1\) by the standard criterion, so its rotation form is positive on \(\varrho\)-invariant data.
```

with:

```
For \(m=0\), \(k\) is a multiple of the covariance \(1/\lvert w\rvert^2\) of the massless field in four dimensions, which is reflection positive for \(\sigma_1\), so this coupling is of positive type and the first-order term is nonnegative on the null vectors described next.
The Gaussian measure of \(u\) with this action, the two-point function at first order with the self-energy resummed, is then reflection positive for \(\sigma_1\) by the standard criterion only formally: the Fourier multiplier of \(M\) is \(2c\) minus twice that of \(k\ast\), which grows without bound at small momenta, so it is nonnegative only for the infinite coincident value, and a regularisation of \(c\) that keeps \(k\) reflection positive is not given here.
```

Findings 2–4 are applied as quoted above.

**Ledger wording to use at r2 acceptance (provisional):** "220 (307): ϱ-even rotation positivity reduced to σ₁-RP of μ_s, exact. Tadpole first order on null vectors: ≥ 0 at m=0, negative at m>0, exact; resummed m=0 statement formal. Four-leg first-order indefiniteness on the closed half-space x¹ ≥ a: exact in the fuzzy torus, numerical for the continuum. h2 proper (time-zero-field marginal) undecided. A OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL, unchanged."

Files:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\307-a-quartic-slice-positivity\proposal-r1.md
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\307-a-quartic-slice-positivity\payload_src_appH_r1.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\307-a-quartic-slice-positivity\review-journal-r1.md
- C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\chk\indep.py
