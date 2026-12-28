# Proposal 309-a-massless-finite-n-positivity, round 2 (proposed ordinal 221)

## Result

### Round 2: response to review-r1 (verdict AWRR; M1 major, m1-m3 minor)

The r2 changes are limited to the review's findings. The mathematics of r1 is unchanged; no new claim is added.

| Finding | Action in r2 | Where |
|---|---|---|
| **M1** (major): the asymptotic 1/(4π²\|p\|²) holds only for κ₁₂ = κ₃₄ = 1 | Corrected snippet 1 applied verbatim: "For \(\kappa_{12}=\kappa_{34}=1\) and \(1\ll\lvert p\rvert\ll N\) the function". `\kappa` pin 14 → 16 (the snippet adds `\kappa_{12}` and `\kappa_{34}`). New section H3 in `verify_309.py`: the general form 1/(4π²κ₁₂κ₃₄Σ_μ p_μ²/κ_μ) passes, the bare form is rejected as a tooth at κ = (1, 0.5) (and (2, 2); off-default (0.7, 1.9), (1.3, 0.5)). Tier 2 item 8, Research (4) and claim 10 restated with the general form. | payload; verify_309.py; this file |
| **m1** (minor): interlacing sentence omits the right-most interval and the degree count | Corrected snippet 2 applied verbatim. | payload |
| **m2** (minor): "fixed coupling" ambiguous | Corrected snippet 3 applied verbatim ("At fixed \(g_{\mathrm{YM}}^2N^2\)"); a dedicated required-phrase guard with two positive controls (reverted to "At fixed coupling"; duplicated) added to `make_payload_r2.py`; "At fixed coupling" added to the forbidden list. | payload; generator |
| **m3** (minor, no payload change): q = 0 failure and data near the antipodal line | Fork list: (H7) restated as "data supported away from the antipodal line", recorded as observed on the cases computed (reviewer's truncation runs; not a claim). Headline, tiering and claim 5b no longer call it an obstruction comparable to item 220's x₊ window. Ranked relaxations replaced by the reviewer's order H1, H2, H4, H3, H7, then the listed-only item. Proposed ledger wording added (section "Proposed ledger wording"). | this file |

**Snippet check.** I re-derived each snippet before applying it and found no error.
- Snippet 1: the continuum Green function of −Σ_μ κ_μ∂_μ² in four dimensions is 1/(4π²(det κ)^{1/2} Σ_μ x_μ²/κ_μ), and det κ = κ₁₂²κ₃₄². At κ₁₂ = κ₃₄ = 1 this is 1/(4π²|p|²), so the restricted sentence is true. The next clause ("so with g²N² fixed the nonplanar part approaches that of the preceding paragraph") is then also stated at unit weights, which is where item 220's |p|² normalisation applies without a κ ↔ θ identification. The order-of-magnitude statements that follow hold for all κ (H3 shows R_gen/R1 within 0.1 at all four κ tested).
- Snippet 2: with K poles, D·Π_j(z + |q|² + t_j) has leading term θ₁²z^{K+1}, so degree K + 1. Sign changes: K − 1 zeros between consecutive poles; one to the left of all poles (D → −∞ as z → −∞, D → +∞ as z ↑ first pole); one to the right of all poles (D → −∞ just right of the largest pole, D → +∞ as z → +∞). Total K + 1, so all zeros are real and simple; since every pole is < 0 and D(0) > 0 with D increasing on the last interval, the last zero is < 0 too. The snippet is correct.
- Snippet 3: H4 is fixed g²N² (Research (4), Decisions Taken); the snippet matches it, and the preceding sentence already says "with \(g_{\mathrm{YM}}^2N^2\) fixed".

**Diff.** `diff_r1_r2.txt` (payload source, `verify_309.py`, generator). The r1 verify script is kept byte-for-byte as `verify_309_r1.py` (sha1 `3d4aa83e…`, = r1 pin); the edited `verify_309.py` has sha1 `2ef62b4b…`. Lines 1-63 of the new default output and lines 1-53 of the new off-default output are identical to the r1 outputs; only the H3 lines and the summary are new.

### Round 1 result (kept; wording adjusted per m3)

**Target.** Problem A, route (b), sub-problem 2. This is avenue (1) of item 220: the massless case m = 0, which is the actual matrix action, with a consistent finite-N regulator. Problem A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. Nothing is closed.

**Headline.**
- **Finite N.** On the odd-N clock-and-shift regularisation:
  - The one-loop self-energy of the commutator-squared coupling has an exact closed form, M_N(p) = (2g²/N²)(G_N(0) − G_N(p)). Here G_N is the Green function of the regularised Laplacian, evaluated at the momentum label p.
  - So M_N ≥ 0, D_N ≥ Λ > 0, and item 220's x₊ pole is absent at every q, including q = 0, at every coupling (exact).
  - Positivity of the time-zero rotation form of the resummed two-point function is exact at Gaussian order. For g > 0 (high precision, two working precisions, **not proved**):
    - it holds at **every q ≠ 0** on every family computed (odd N from 9 to 29);
    - at **q = 0** (traceless data constant in x³, x⁴) it is **negative** on some families with N ≥ 19 (g²N² = 10 at N = 19, 21, 23, 25, 27; also N = 25 at g²N² = 100, 1000, 10⁴ with κ₃₄ = 0.7; N = 29 at g²N² = 3), and positive on all computed families with N ≤ 17.
  - So on the computed families, item 220's excluded set |q|² < x₊ shrinks to the single zero-transverse sector q = 0 of the finite torus, where positivity fails at some couplings. This is a finite-N failure at q = 0 on the computed families (numerical, resolved at dps 50/80/100). On the cases computed (reviewer's truncation runs) it disappears when the data are supported away from the antipodal line, which points to a finite-volume feature of the q = 0 sector; this is an observation, not a claim, and the failure is not an infrared obstruction comparable to item 220's x₊ window.
  - Two structural proof routes are shown to fail numerically. A Gaussian-shaped coupling with the same M ≥ 0 gives a negative form, so M ≥ 0 is not the mechanism.
- **Continuum (exact).** The class of the regulator decides the matter. A consistent regulator in which the nonplanar covariance is a finite positive sum of poles 1/(s + t_j) in s = |p|² gives a nonnegative form at every q ≠ 0, by interlacing. The heat-kernel cut-off with the same consistent coincident value gives a negative form at every q ≠ 0 and every ε > 0, by Hadamard plus item 220's analyticity argument.
- **N → ∞ at fixed θ₁.** With g²N² fixed, the planar part dominates at every fixed nonzero momentum. The resummed two-point function becomes a contact term (mass ~ N^{1/2}), whose rotation form vanishes on data away from the edge.
  - Subtracting the planar part, as needed for a finite renormalised limit, brings back a negative multiplier at the lowest lattice momentum for large N. The pointwise limit is item 220's finite-c kernel, with its x₊ window.
  - Net: within one loop, the consistent regulator removes the x₊ pole at finite N but does not survive the renormalised continuum limit at fixed θ₁ (UV/IR mixing).
- **Item 217's input (i) beyond the Gaussian order remains an input.** At chaos 1 in this class, the finite-N two-point necessary condition holds on the computed families only. Nothing is constructed.

### Tiering

**Tier 1: exact (derivations; the scripts check the inputs).**
1. **Matrix identities (odd N, symmetric Weyl order).** e_k e_p e_k^† = ω^{σ(k,p)} e_p, e_{−k} = e_k^†, and parity is inner. Conjugation by e_k is the translation by y(k) = (−k₂, k₁, −k₄, k₃) on the dual lattice. The π-rotation about an edge site of the (x¹, x²) plane is therefore inner. (Checked directly with matrices at N = 3, 5, 7.)
2. **UV/IR identity.** M_N(p) = 2Σ_{k≠0} C̃(k)(1 − cos(2πσ(k,p)/N)), with C̃(k) = g²/(N²Λ(k)). The relabelling k ↦ y(k) preserves Λ and gives σ(k,p) = p·y. So M_N = (2g²/N²)(G_N(0) − G_N(p)). M_N ≥ 0 holds because ad_v is Hermitian (and also because |G_N(p)| ≤ G_N(0)). Equality holds only at p = 0, the trace, which drops out of ‖[u,v]‖².
3. **Sum rule.** Σ_μ κ_μ(1 − cos(2πy_μ/N)) = Λ(y)/2 gives Σ_{y≠0} Σ_μ κ_μ(1 − cos)/Λ = (N⁴ − 1)/2. In the isotropic case, G_N(0) − G_N(e₁) = (N⁴ − 1)/(8κ).
4. **Gaussian-order positivity at finite N.** At fixed p₂, the p₁-transform of 1/(κS(p₁) + A), A > 0, is a positive combination of x^r and x^{N−r} with 0 < x < 1, which gives a Hankel PSD. For A = 0 (p₂ = 0, q = 0, traceless data) it is the quadratic (N² − 1)/12 − r(N − r)/2, whose form on mean-zero data is that of st.
5. **Continuum interlacing lemma.** Take C(s) = Σ_j ρ_j/(s + t_j) with ρ_j, t_j > 0, c = C(0), m = μ = 0 and q ≠ 0. Then:
   - D′ = θ₁² + 2εΣρ_j/(z + |q|² + t_j)² > 0;
   - D → ∓∞ on the two sides of each pole, and D → −∞ as z → −∞;
   - D(0) = θ₂²|q|² + 2ε(C(0) − C(|q|²)) > 0.

   So the K + 1 zeros of the degree-(K+1) numerator are real, simple and negative, and they interlace with the poles. Hence 1/D = Σ r_i/(z + τ_i) with r_i = 1/D′(−τ_i) > 0, and w_q(r) = Σ r_i K₀(√τ_i r)/(2π), a positive sum. The form is ≥ 0 by item 219's K₀-Laplace representation (the elementary direction).
6. **Heat-kernel counterexample.** Take C(s) = (1 − e^{−as})/s, with c = a.
   - h = c − C ≥ 0, so D ≥ θ₁²z + θ₂²|q|² > 0 on z ≥ 0.
   - g(w) := wD = P₂(w) + 2εe^{−aw}, with w = z + |q|², is entire of order 1.
   - If g had finitely many zeros, then g = R e^{bw} (Hadamard). This is impossible, because exponential polynomials with distinct exponents are linearly independent over ℂ[w] and P₂ ≠ 0.
   - g‴ = −2εa³e^{−aw} ≠ 0, so g has at most 3 real zeros, and w = 0 is one of them (it is removable for D).
   - Hence D has infinitely many nonreal zeros. Each is a pole of 1/D off (−∞, 0], contradicting the analyticity of the transform of an exponentially convex w_q (item 220's argument, which uses Widder's criterion with continuity).
   - So the form is not ≥ 0 at any q ≠ 0, for every ε > 0.
7. **N → ∞ scaling (exact parts).**
   - The identity in item 3 holds at every N.
   - At fixed θ₁ the torus period is L = (2πθ₁N)^{1/2} (fuzzy-torus relation θ = L²/(2πN)). A fixed physical momentum k has |p| = kL/2π, so |p|² ∝ N, and Λ(p) ≈ (2π/N)²|p|² = O(1/N).

**Tier 2: standard asymptotics, numerically checked (not proved here).**

8. G_N(p)/N⁴ → 1/(4π²κ₁₂κ₃₄Σ_μ p_μ²/κ_μ) for 1 ≪ |p| ≪ N (lattice Green function; r2, M1), which is 1/(4π²|p|²) at κ₁₂ = κ₃₄ = 1, the case the payload states. At unit weights this gives:
   - nonplanar part (2g²N²)/(4π²|p|²) = O(1/N), the same order as Λ, so the nonplanar coefficient of item 220 is recovered with g²N² fixed;
   - planar part 2g²N² G_N(0)/N⁴ = O(1).

   Computed values:
   - G_N(0)/N⁴: 0.15378, 0.15445, 0.15471, 0.15480, 0.15485 at N = 11, 17, 25, 33, 41; and 0.15411 … 0.15486 at N = 13 … 45 off-default. Increasing in N.
   - G_N(e₁)/N⁴ = G_N(0)/N⁴ − (N⁴ − 1)/(8N⁴) > 0: 0.02879 … 0.02985 (N = 11 … 41) and 0.02911 … 0.02986 (N = 13 … 45).
   - Ratio G_N(p)·4π²|p|²/N⁴ at N = 41: 1.138 (p = (3,0,0,0)), 0.899 ((4,4,0,0)), 0.877 ((5,3,2,0)); at N = 45: 1.143, 0.916, 0.898. These are finite-|p| corrections. I state no envelope.
9. **Counterterm** (planar part subtracted, mass μ² fixed in units of θ₁, so μ²_lat ∝ 1/N):
   - D_ren(e₁) = Λ(e₁) + μ²_lat − 2(g²/N²)G_N(e₁) → −2g²N²·lim G_N(e₁)/N⁴ < 0.
   - Computed (E = g²N² = 5, μ²_lat = 0.5/N): 0.075 (N = 11), −0.130, −0.214, −0.247, −0.263 (N = 17, 25, 33, 41).
   - Off-default (E = 1): 0.209, 0.053, 0.004, −0.017, −0.029 (N = 13, 21, 29, 37, 45).

**Tier 3: numerical, on the computed families only.**

10. **Time-zero Hankel PSD at every q (q = 0 on traceless data) on these families, g > 0.** Computed at dps 40 and 70, with the per-q minimum relative eigenvalues agreeing to 10⁻¹² relative. The families are listed below. The worst q is always the largest |q|, where the Hankel is most ill-conditioned (decaying exponentials); the values are tiny but resolved.

    | N | E = g²N² (λ = E/N⁴) | (κ₁₂, κ₃₄) | worst q | min rel eig | q = 0 min rel eig |
    |---|---|---|---|---|---|
    | 9 | 5 | (1, 1) | (4,4) | 5.01e-6 | 1.02e-2 |
    | 11 | 200 | (1, 1) | (5,5) | 1.29e-7 | 1.56e-3 |
    | 13 | 50 | (1, 0.4) | (6,6) | 1.83e-12 | 1.22e-4 |
    | 15 | 2 | (0.7, 1.9) | (7,7) | 4.77e-10 | 3.01e-6 |
    | 17 | 0.5 | (1, 1) | (8,8) | 3.76e-14 | 3.35e-7 |
    | 19 | 20 | (1.3, 0.5) | (9,9) | 1.59e-17 | 2.07e-8 |
    | 21 | 5 | (0.6, 1.5) | (10,10) | 7.80e-14 | 6.62e-10 |
    | 23 | 1 | (1, 1) | (11,11) | 1.24e-18 | 8.69e-11 |

    **q = 0 failures (section E2 and scans; every q ≠ 0 PSD on the full scans).** Full-scan minimum relative eigenvalues at q = 0:
    - g²N² = 10, κ = (1,1): −1.111e-9 (N = 19), −1.044e-9 (N = 21), −4.504e-10 (N = 23), −4.899e-10 (N = 25);
    - g²N² = 10, κ = (1, 0.6), N = 27: −1.400e-9;
    - g²N² = 3, κ = (1, 0.8), N = 29: −1.213e-9 (`scanall.py`).

    Partial-q scans (`scanq0.py`):
    - N = 25, κ₃₄ = 0.7: negative at g²N² = 10, 100, 1000, 10⁴, and +5.8e-12 at g²N² = 1;
    - N = 23: −1.67e-9 at 10⁴, positive at 100 and 1000;
    - N = 19 and 21: positive at 100, 1000, 10⁴;
    - N = 15: positive at 10 … 10⁴.

    The q = 0 sign is non-monotone in the coupling, and q = 0 at dps 100 equals dps 60 (N = 25, g²N² = 1000). At q ≠ 0 the smallest values (e.g. 4.08e-23 at N = 27, q = (13,13)) are resolved at dps 50 and are positive.

    Exploratory runs (double precision; `explore.py`, `explore2.py`; not part of the pack) at N = 5 … 13 with λ ∈ {10⁻³, 10⁻², 0.1, 0.3, 1, 3} and κ ∈ {(1,1), (1,0.5)} were also all positive.
11. **Failed structural routes:**
    - **(a) FILS-type action split.** The nonplanar part is a ferromagnetic coupling J(z) ∝ 1/Λ(z). Its cross-line kernel J(s + t, z_⊥) is not of positive type: per-sector minimum relative eigenvalue −1.16e-3 at p_⊥ = 0 (N = 11) and −1.42e-3 (N = 13, κ = (0.7, 1.9)). It is also negative in many low sectors p_⊥ ≠ 0 at N ≥ 11 (`explore3.py`).
    - **(b) Full x¹-reflection RP** (all x² data, a symmetry of D_N). It is negative in the sector p_⊥ = (0,0,0): −2.04e-2 (N = 11, λ = 0.3), −4.70e-2 (N = 13, λ = 1, κ = (0.7, 1.9)). At κ = (0.7, 1.9) it is also negative in the sectors (1,0,0) and (0,1,0). So the time-zero restriction is essential, and time-zero positivity is not a sector-wise consequence.
12. **Teeth:**
    - **Gaussian-shaped J** (e^{−|z|²/2}, with M ≥ 0 and D > 0): the time-zero form is negative, −2.79e-2 (N = 11) and −3.68e-2 (N = 13).
    - **Planar-subtracted kernel** (λ = 10/N⁴, μ² = 0.01): fails at small q, at the worst q = (0,1), with min rel eig −1.0. It is PSD on |q|² ≥ 8 (1.7e-8 and 3.6e-8). This mirrors item 220's |q|² < x₊.
    - **Item 220's finite-c kernel:** pole at P² > 0 for |q|² < x₊.

**What this does to h2 / item 217 (i).**
- The x₊ *pole* of item 220 at m = 0 is an artefact of the inconsistent coincident value. At finite N it is absent (exact).
- On the computed families, the resummed time-zero form is positive at every q ≠ 0 but not at q = 0 for some couplings at N ≥ 19 (numerical). So "q → 0" is answered as follows:
  - through the nonzero lattice momenta |q| ≥ 2π/L, which fill q > 0 as N → ∞, yes on the computed families;
  - at the isolated zero-transverse sector of the finite torus, no.
- The q = 0 failure sits where the full x¹-reflection already fails sector-wise (p_⊥ = 0; Tier 3, 11b). That is an interpretation: the mechanism is not proved.
- In the continuum the outcome depends on the regulator class (exact both ways).
- At fixed θ₁ the one-loop consistent scheme cannot be carried into a nontrivial renormalised limit: the planar mass ∝ N^{1/2}·(…) forces either a trivial (contact) limit or the counterterm that restores the x₊ window. The missing ingredient therefore sits in what cancels or controls the planar part. Fermions and the connection sector are the candidates (see the fork list).

## Target and status

- **Problem A** (appH L15–24, re-read this task): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
  - **Target:** ass:dictionary derived (route (a)), or the critical-path chains re-derived without it (route (b)).
  - **Ch17 `sec:ch17-done`**, Problem A item: consistent with this. No discrepancy found.
- **Sub-target.** Route (b), sub-problem 2 (appH Missing step, PRE L3246ff). More specifically, item 217's reconstruction input (i) beyond the Gaussian order. Item 219 made it matrix-derived at the Gaussian order (constant block, one scalar). Item 220 split h2 at chaos 1, leaving m = 0 positive only for |q|² > x₊ under finite c. This package is item 220's avenue (1).
- **Dependencies:**
  - BW beyond the Gaussian order needs an interacting state space (item 217).
  - R-b2 needs nonconstant backgrounds (R-b1).
  - The planar part ties to the field content of eq:Smatrix (S_matter).
- **Classification:**
  - DERIVED within the stated class: Tier 1 items 1–7.
  - PROGRAMME-CONDITIONAL downstream.
  - Positivity at finite N for g > 0: numerical only.
- **Critical-path set** (CLAUDE.md, Ch17, ledger): A, B, C, D1, E, F, G-derived, N. Unchanged.

## Source reading

- **Mode:** digest plus targeted reads. This is not a full scan, and none is required: no definition, assumption, scope or status passage changes.
- **Digest and pins:** `make_digest.py --check` printed DIGEST CURRENT, which is vacuous on the dirty tree. I re-hashed the PRE pin directly at start and after the cert: appH `bbe1824ddc10b4cbc24a05b9b845af2fa997821b` / 1754872, and bib `6a035774a5b604ba35f4a6c2404a026abdbab0d7` / 46513 (unchanged).
- **Read in full:**
  - appH L3100–3260: items 216–220 tail (item 217 Jordan-cut modular group; item 219 reflection of the Gaussian measure; item 220 rotation positivity at one loop) and A's Missing step;
  - ledger "## 216" … "## 220" and the 307 STALLED record;
  - 308: review-r3, notes, proposal-r2 (all of its mathematics), and make_payload_r3.py;
  - eq:Smatrix (ch03 L139–162).
- **Read in part:** 307's verify script function list (I used my own independent implementation).
- **Labels:** `label_index.py ass:dictionary` gives the definition at ch03:362. It is the only `\ref` in the payload. No new labels.
- **Unreadable files:** none.

## Research and reasoning

### (1) Regulator and exact finite-N structure

- **Regularisation.** Odd N. On H₁₂ ⊗ H₃₄ (dimension N²), the four commutators [X^μ, ·] of S₂ are replaced by commutators with the clock C and shift Sh of each factor, with weights κ₁₂ and κ₃₄. The basis is e_p = ω^{−h p₁p₂} C^{p₁} Sh^{p₂} ⊗ (same), with h = 2⁻¹ mod N and C·Sh = ω Sh·C. This is the setting the manuscript already uses (item 220, "the regularisation by the clock and shift matrices of odd order N").
- **Twisted product and Gaussian part.**
  - e_k e_p = ω^{hσ(k,p)} e_{k+p}, hence e_k e_p e_{−k} = ω^{σ(k,p)} e_p.
  - ‖[C, φ]‖² etc. give the multiplier Λ(p) = Σ κ_μ 4 sin²(πp_μ/N).
  - With Hermitian embeddings, X = Re/Im of the unitaries, the Hermitian commutator squares reproduce ‖[U, φ]‖². This is a regularisation of the Gaussian part, not a finite-N background solution: item 219 already records that the constant block is not a finite-matrix configuration.
- **Quartic term.** V = ‖[u, v]‖²/(2g²) is kept exactly.
- **Self-energy.**
  - E|v_k|² = g²/(N²Λ(k)), since ‖e_k‖² = N².
  - E[ad_v²] = Σ_k C̃(k) ad_{e_k} ad_{e_{−k}}, with multiplier 2Σ C̃(1 − cos 2πσ/N) (check A4 against explicit matrices).
  - The relabelling y = (−k₂, k₁, −k₄, k₃) is a bijection of Z_N⁴ preserving Λ (equal weights within each pair) and gives σ(k,p) = p·y. Hence M_N = (2g²/N²)(G_N(0) − G_N(p)).
  - **UV/IR in closed form:** the nonplanar part at momentum p is the regularised v-propagator evaluated at the *position* p.
  - In position space this is a ferromagnetic long-range coupling of strength ∝ 1/Λ(z) at separation z.
- **Positivity of the quadratic form.**
  - M_N ≥ 0, since ad_v is Hermitian, so ad_v² ≥ 0 and the expectation is ≥ 0. Equivalently, G_N is a positive-definite function, so |G_N(p)| ≤ G_N(0).
  - M_N(p) = 0 iff cos(2πp·y/N) = 1 for all y with 1/Λ(y) > 0, i.e. iff p = 0.
  - The trace mode u₀ (p = 0) does not enter ‖[u, v]‖² and has Λ = 0. It is a free flat direction, excluded: traceless observables only.
  - Hence D_N ≥ Λ > 0 on p ≠ 0, with no tachyon at any q.

### (2) The finite-N criterion (Question 2)

- **Hankel form.** Data at x² = 0 on R_a = {a+1, …, a+n}, n = (N − 1)/2. At odd N the reflection fixes exactly one site (2x ≡ 2a has a unique solution), here the edge site a. The rotation form at fixed q is the Hankel form Σ f̄_s w_q(s+t) f_t, s, t ∈ {1..n}, with w_q(r) = Σ_{p₁,p₂} cos(2πp₁r/N)/D_N(p).
- **The right finite version of Widder's criterion** is plain Hankel positive-semidefiniteness of [w_q(s+t)]_{s,t=1..n}. This is the truncated Hamburger moment condition for w_q(2), …, w_q(2n). It is necessary and sufficient for the two-point form, and it is what is computed.
- **Sufficient condition** (the lattice analogue of "positive combination of exponentials"): w_q(r) = Σ_j c_j x_j^r with c_j ≥ 0 and real x_j on 2 ≤ r ≤ 2n. Bases x_j ∈ (0,1) (decaying) and 1/x_j (the periodic image) both give PSD rank-one terms.
- **Transfer-matrix (Stieltjes) positivity** would additionally require the x_j to be positive. That is the Hausdorff/Stieltjes version, needed for a positive transfer matrix e^{−H}. At Gaussian order it holds: x and x^{−1}·x^N, both positive.
- **Whether the self-energy keeps a positive spectral representation.** At finite N, M_N(p₁) is a trigonometric polynomial of full degree in p₁, so D_N is a polynomial in S(p₁) of degree up to n. Then 1/D_N is not a positive combination of nearest-neighbour propagators 1/(a + κS(p₁)) for each p₂ in general: the per-(p₂, q) Hankel fails in some sectors (Tier 3, 11b). Time-zero positivity, when it holds, comes from the p₂ sum, not sector by sector. This is why no structural proof is available.

### (3) Continuum lemma: which consistent regulators work

- **Positive side.** If the regulated C is a positive Stieltjes sum in s = |p|² with c = C(0), then h = C(0) − C(s) = Σρ_j s/(t_j(s + t_j)) is increasing and concave with the right analytic class, and the interlacing argument (Tier 1, item 5) gives 1/D as a positive sum of poles in P² < 0. Item 220's x₊ pole came from c < C(0) = ∞ (h unbounded below).
  - I prove only the finite-sum case. That suffices for the payload and needs no outside theorem.
  - The general positive measure case would follow from the representation theory of Stieltjes / complete Bernstein functions (Schilling–Song–Vondraček, *Bernstein Functions*, de Gruyter 2010, chapters 6–7). The exact theorem number was **not independently verified**, so it is not cited in the payload.
- **Negative side.** The heat-kernel cut-off (Tier 1, item 6). The point is that a consistent finite coincident value alone does not suffice. On the lattice, the Gaussian-shaped tooth is the analogue.
- **Remark** (not in the payload): no continuum regulator for v that keeps a positive Källén–Lehmann measure in k² has a finite C(0) in 4D. The Stieltjes-in-|Θp|² regulators above, e.g. 1/(s + a²), are not reflection positive for v itself: e^{−b√(r² + a²)} is not completely monotone. The lattice is reflection positive for v and has finite c. This is why the matrix regulator is the natural one.

### (4) N → ∞ at fixed θ₁ (Question 3)

- **Fuzzy-torus relation.** θ = L²/(2πN) and spacing a = L/N, so a ~ (θ/N)^{1/2} and L ~ (θN)^{1/2}. This is standard for clock-and-shift tori (cf. Ambjørn–Makeenko–Nishimura–Szabo, JHEP 0005 (2000) 023, hep-th/0004147; abstract checked, double-scaling details not independently verified).
- **Orders at fixed physical momentum k.** |p|² ~ θNk²/(2π), Λ = O(1/N), and the nonplanar part ~ 2g²N²/(4π²|p|²) = O(1/N). So the ratio kinetic : nonplanar is fixed iff g²N² is fixed. The planar part is 2g²N²·G_N(0)/N⁴ = O(1).
- **Mass.** In units with θ₁²P², m² ∝ g²N²·N/θ₁, so the mass grows like N^{1/2}.
- **Consequence.** The resummed propagator at fixed momentum is planar-dominated, a contact term. The rotation form on data at positive distance from the edge tends to zero.
  - The limit form is that of a contact term: forms nonnegative at each N (numerically) have nonnegative limits, but the limit vanishes on data away from the edge.
  - With a counterterm (planar subtracted, fixed renormalised mass), the multiplier at e₁ → −2g²N²(W − 1/8) < 0, where W = lim G_N(0)/N⁴. The finite-N positivity is lost, and the kernel converges pointwise to item 220's finite-c form.
  - **UV/IR mixing:** Minwalla–Van Raamsdonk–Seiberg, JHEP 0002:020 (2000), hep-th/9912072 (abstract checked). It is not cited in the payload.
- **Exactly what is proved.**
  - Exact: the identities, D_N ≥ Λ, and the scaling of Λ and |p|².
  - Standard asymptotics, checked numerically: G_N(p)/N⁴ ~ 1/(4π²κ₁₂κ₃₄Σ_μ p_μ²/κ_μ) (= 1/(4π²|p|²) at unit weights; H3 checks the general form and rejects the bare one at κ ≠ 1), and G_N(0)/N⁴ and G_N(e₁)/N⁴ converging to positive limits (monotone on the computed N).
  - Not proved: a theorem on the limiting form, and the finite-N positivity for g > 0.

### (5) Fork: hypotheses and relaxations (directives 2026-10-15 and 2026-11-20)

**Hypotheses of the bounded statements** (the limit no-go, and the failure of the structural routes):
- (H1) bosonic two-scalar truncation of eq:Smatrix, without S_matter or the connection sector;
- (H2) one loop, v contraction, with resummation of the one-loop self-energy only (not self-consistent);
- (H3) chaos 1 (two-point);
- (H4) fixed θ₁ and fixed g²N² in the limit;
- (H5) the clock-and-shift regularisation of the Gaussian part (no background solution);
- (H6) time-zero fields only (no momenta).

**Further hypothesis of the q = 0 failure:** (H7) the finite torus with its isolated zero-transverse sector, traceless data, and data supported on the whole half-ring 1 ≤ s ≤ (N−1)/2, up to the antipodal line. Relaxation: **data supported away from the antipodal line** (review-r1 m3). Observed on the cases computed (reviewer's truncation runs, not a claim): the q = 0 negativity disappears at N = 19 when one site next to the antipodal line is dropped and at N = 31 when 7 are dropped (it persists when 4 are dropped); at N = 23, 25 and 31 it persists for small cuts. This points to a finite-volume character of the q = 0 failure. It is therefore not recorded as an infrared obstruction comparable to item 220's x₊ window, which is a set of continuum transverse momenta. A second relaxation is the continuum q → 0 through q ≠ 0, where positivity holds on the families computed.

**Avenues explored here:**
- Finite c → consistent c: the x₊ pole is removed (exact).
- Regulator class: positive for the Stieltjes class, negative for the heat kernel (exact).
- Full half-space RP (relaxing H6 the other way): it fails in low sectors (numerical).
- FILS action split: fails (numerical).
- Counterterm: restores the x₊ window (Tier 2).

**Ranked open avenues** (derivation-first; order as in review-r1):
1. **(H1) Field content: the S_matter fermions and the connection/ghost sector at one loop on the same torus**, together with the cubic bubble with connection fluctuations (item 220's avenue (3), same computation). Positive-aimed: if the planar ∝ N part is cancelled or controlled while the net M stays ≥ 0, a nontrivial limit at fixed θ₁ without counterterm becomes possible. **Gated** on the field content of S_matter, which eq:Smatrix leaves unspecified (ch03 L155, L182-186). Transferable findings: the per-loop closed form (2g²/N²)(G(0) − G(p)) and the trace exclusion. Fermion cancellation in IKKT-type models is unverified lore and is not asserted.
2. **(H2) Self-consistent finite-N gap equation.** M ≥ 0 and M(0) = 0 survive for any translation-invariant v-Gaussian. Test whether the dressed covariance changes the regulator class (the Stieltjes class gives positivity, exact in the continuum) or the planar scaling.
3. **(H4) Other scalings of g²N² with N.** For example g²N² ~ 1/N gives a nontrivial but mass-only limit (a free massive field). Positive but carries only a mass.
4. **(H3) Chaos 2 with a consistent c** (item 220's avenue (2)).
5. **(H7) Data supported away from the antipodal line, or the continuum q → 0 through q ≠ 0.** Tests whether the q = 0 failure is finite-volume (observed on the cases computed, m3). Its likely outcome only refines the finite-N statement, so it is ranked below the positive-aimed avenues.
6. **Listed only:** a proof of finite-N positivity at q ≠ 0 for g > 0 by a further sufficient criterion. The two natural criteria fail numerically, and a proof would settle only the finite-N statement, which the fixed-θ₁ limit then trivialises.

## Claim classification

| # | Claim | Class |
|---|---|---|
| 1 | e_k e_p e_k^† = ω^σ e_p; parity inner; π-rotation about an edge site inner (odd N) | established (exact; matrix check N = 3, 5, 7) |
| 2 | M_N = (2g²/N²)(G_N(0) − G_N(p)) ≥ 0, = 0 iff p = 0; D_N ≥ Λ > 0 | established (exact) |
| 3 | G_N(0) − G_N(e₁) = (N⁴ − 1)/(8κ) | established (exact) |
| 4 | Gaussian-order time-zero positivity at finite N, every q | established (exact) |
| 5 | Finite-N time-zero positivity for g > 0 at q ≠ 0 | numerical on computed families; **unresolved** in general |
| 5b | Finite-N time-zero form at q = 0 negative for some couplings, N ≥ 19, on data reaching the antipodal line | numerical (high precision, stable under dps) on the computed families; disappears for data away from the antipodal line on the cases computed (observation, m3); not an infrared obstruction comparable to item 220's x₊ window |
| 6 | Cross-kernel not of positive type; full x¹-RP fails at p_⊥ = 0 | numerical on computed families |
| 7 | Gaussian-shaped J gives a negative form | numerical tooth |
| 8 | Continuum interlacing lemma (finite Stieltjes sum, consistent c) | established (exact) |
| 9 | Heat-kernel cut-off: form fails at every q ≠ 0, ε > 0 | established (exact; Hadamard, Rolle, item 220's analyticity argument, Widder) |
| 10 | G_N(p)/N⁴ → 1/(4π²κ₁₂κ₃₄Σ_μ p_μ²/κ_μ), = 1/(4π²\|p\|²) at κ₁₂ = κ₃₄ = 1 (the payload states the unit-weight case); G_N(0)/N⁴, G_N(e₁)/N⁴ → positive limits | standard asymptotics, numerically checked (H, H3) |
| 11 | Planar dominance at fixed θ₁, g²N²; contact-term limit; counterterm sign | conditional on 10 (asymptotic) |
| 12 | Item 217's input (i) beyond the Gaussian order | remains an input |
| 13 | Fermion cancellation of the planar part | conjecture (literature lore, not verified) |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`.
- **Placement:** one new paragraph, inserted immediately before the unique full anchor `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:`. That is, after item 220's paragraph, whose last sentence "They do not derive Assumption~\ref{ass:dictionary}, and this paragraph does not close Problem~A." is followed by a blank line. The anchor occurs once in PRE (PRE line 3246).
- **What is kept:** nothing is replaced, and all existing text is kept.
- **Other files:** no bib change, no ch17 edit owed, no label added.

```latex
\paragraph{The massless one-loop two-point function with a consistent coincident value at finite \(N\) (derivation within the class; bounded obstruction; not closure).}
Keep the setting of the preceding paragraph with \(m=0\), and regularise its Gaussian part by the clock and shift matrices of odd order \(N\): the commutators with \(X^1,X^2\) and with \(X^3,X^4\) in \(S_2\) are replaced by those with the clock and shift matrices of the two factors of a space of dimension \(N^2\), with weights \(\kappa_{12},\kappa_{34}>0\), while \(V\) keeps the commutator of the matrices \(u\) and \(v\).
In the basis \(e_p\), \(p\in\mathbb Z_N^4\), of symmetrically ordered products of these matrices, with \(\|e_p\|^2=N^2\), one has \(e_ke_pe_k^\dagger=\omega^{\sigma(k,p)}e_p\), where \(\omega=\mathrm e^{2\pi\mathrm i/N}\) and \(\sigma(k,p)=k_1p_2-k_2p_1+k_3p_4-k_4p_3\); on the lattice \(\mathbb Z_N^4\) of the symbols, Fourier dual to \(p\), conjugation by \(e_k\) is a translation and conjugation by the parity matrix of the first factor is \((x^1,x^2)\mapsto(-x^1,-x^2)\), so the rotation by \(\pi\) about an edge site of the \((x^1,x^2)\) plane is inner (exact).
The Gaussian part has the multiplier \(\Lambda(p)=\sum_\mu\kappa_\mu\,4\sin^2(\pi p_\mu/N)\), with \(\kappa_1=\kappa_2=\kappa_{12}\) and \(\kappa_3=\kappa_4=\kappa_{34}\).
Since \(\sigma(k,p)=p\cdot y\) for \(y=(-k_2,k_1,-k_4,k_3)\), and \(\Lambda(y)=\Lambda(k)\), the multiplier of \(M=\mathbb E[\mathrm{ad}_v^2]\) is
\[
M_N(p)=\frac{2g_{\mathrm{YM}}^2}{N^2}\bigl(G_N(0)-G_N(p)\bigr),
\qquad
G_N(p)=\sum_{y\neq0}\frac{\cos(2\pi p\cdot y/N)}{\Lambda(y)},
\]
the Green function of the regularised Laplacian evaluated at the momentum label \(p\).
The planar and nonplanar parts are thus the values at \(0\) and at \(p\) of one function, the coincident value is that of the covariance entering the nonplanar part, and \(M_N\ge0\), with equality only at \(p=0\), the trace, which does not enter \(V\) (exact).
So the resummed two-point function of \(u\) on the traceless fluctuations is a positive multiple of \(1/D_N\), with \(D_N=\Lambda+M_N\ge\Lambda>0\), and the pole at \(P^2>0\) recorded in the preceding paragraph for \(\lvert q\rvert^2<x_+\) has no counterpart at any \(q\), \(q=0\) included, and at any coupling (exact).
For \(\kappa_{12}=\kappa_{34}=\kappa\), the identity \(\sum_\mu\kappa_\mu(1-\cos(2\pi y_\mu/N))=\Lambda(y)/2\) gives \(G_N(0)-G_N(e_1)=(N^4-1)/(8\kappa)\) (exact).
For data at \(x^2=0\) on the sites \(x^1=a+s\), \(1\le s\le(N-1)/2\), on which the rotation acts as \(x^1\mapsto2a-x^1\), the form at fixed \(q\) is \(\sum_{s,t}\overline{f_q(s)}\,w_q(s+t)\,f_q(t)\), with \(w_q(r)\) the sum of \(\cos(2\pi p_1r/N)/D_N(p)\) over \(p_1\) and \(p_2\).
At \(g_{\mathrm{YM}}=0\) the sum over \(p_1\) of each term with \(p_2\) fixed is a positive combination of \(x^r\) and \(x^{N-r}\) with \(0<x<1\), or, for \(p_2=0\) at \(q=0\), a quadratic polynomial in \(r\) whose form on traceless data is that of \(st\), so the form is nonnegative at every \(q\), at \(q=0\) on traceless data (exact).
For \(g_{\mathrm{YM}}>0\) no proof is given here.
Computed in two working precisions on the families computed, one or two couplings and pairs of weights for each odd \(N\) from \(9\) to \(27\), the form is positive semidefinite at every \(q\neq0\).
At \(q=0\), on traceless data constant in \(x^3\) and \(x^4\), it is positive semidefinite on the families computed with \(N\le17\) and negative on some of those with \(N\ge19\), among them \(g_{\mathrm{YM}}^2N^2=10\) at \(N=19\), \(21\), \(23\), \(25\) and \(27\).
On these families the set \(\lvert q\rvert^2<x_+\) where the preceding paragraph finds a pole is thus replaced by the single sector \(q=0\), where the form is not nonnegative at every coupling.
Two structural routes to a proof at \(q\neq0\) fail.
In position space the nonplanar part of \(D_N\) couples the symbols at separation \(z\) with a positive strength proportional to \(1/\Lambda(z)\), and its part across the line \(x^1=a\) is not a kernel of positive type on the orders computed, so it is not a sum of reflected pairs; and for data at all \(x^2\) the form of the reflection \(x^1\mapsto2a-x^1\), a symmetry of \(D_N\), is negative on the orders computed for data constant in \(x^2\), \(x^3\) and \(x^4\).
A coupling of Gaussian shape in place of \(1/\Lambda(z)\), with the same properties \(M_N\ge0\) and \(D_N>0\), gives a negative form on the time-zero fields, so the positivity found does not follow from \(M_N\ge0\) alone.
In the continuum the class of the regularisation decides the matter.
Let the nonplanar covariance at \(\Theta p\), as a function of \(s=\lvert p\rvert^2\), be regularised as \(C(s)=\sum_j\rho_j/(s+t_j)\), with finitely many \(\rho_j,t_j>0\), and take the coincident value \(C(0)\).
For \(q\neq0\) the function
\[
D(z)=\theta_1^2z+\theta_2^2\lvert q\rvert^2+2\epsilon\bigl(C(0)-C(z+\lvert q\rvert^2)\bigr),
\qquad z=P^2,
\]
increases from \(-\infty\) to \(+\infty\) between consecutive poles \(z=-\lvert q\rvert^2-t_j\), to the left of all of them and to the right of all of them, and is positive at \(z=0\); since \(D\) times the product of the factors \(z+\lvert q\rvert^2+t_j\) is a polynomial of degree one more than the number of poles, its zeros are real, simple and negative and interlace with the poles, \(1/D=\sum_ir_i/(z+\tau_i)\) with \(r_i=1/D'(-\tau_i)>0\) and \(\tau_i>0\), \(w_q\) is a positive sum of the functions \(K_0\), and the rotation form of the resummed two-point function is nonnegative on the time-zero fields at every \(q\neq0\) (exact).
For the cut-off \(C(s)=(1-\mathrm e^{-as})/s\), \(a>0\), also with the coincident value \(C(0)\), the function \(D\) is entire and positive on \(z\ge0\), while \((z+\lvert q\rvert^2)D(z)\), a quadratic polynomial plus \(2\epsilon\,\mathrm e^{-a(z+\lvert q\rvert^2)}\), is entire of order one and not a polynomial times an exponential, so by Hadamard's factorisation theorem it has infinitely many zeros, of which at most three are real, since its third derivative has no zero; by the argument of the preceding paragraph the rotation form is then not nonnegative on the time-zero fields at any \(q\neq0\), for every \(\epsilon>0\) (exact).
A consistent coincident value is therefore not sufficient by itself, and neither regularisation is derived from the matrix model.
At fixed \(\theta_1\) the torus of the clock and shift matrices has period of order \((\theta_1N)^{1/2}\), so a fixed nonzero momentum has \(\lvert p\rvert^2\) of order \(N\).
For \(\kappa_{12}=\kappa_{34}=1\) and \(1\ll\lvert p\rvert\ll N\) the function \(G_N(p)/N^4\) approaches \(1/(4\pi^2\lvert p\rvert^2)\), so with \(g_{\mathrm{YM}}^2N^2\) fixed the nonplanar part approaches that of the preceding paragraph, while \(\Lambda(p)\) and the nonplanar part at fixed momentum are of order \(1/N\) and the planar part \(2g_{\mathrm{YM}}^2N^2\,G_N(0)/N^4\) is of order one, with \(G_N(0)/N^4\) positive and increasing on the orders computed.
At fixed \(g_{\mathrm{YM}}^2N^2\) the planar part therefore dominates at every fixed nonzero momentum, the mass of the resummed two-point function grows like \(N^{1/2}\) at fixed \(\theta_1\), and its rotation form on the time-zero fields tends to that of a contact term, which vanishes on data at a positive distance from the edge.
Subtracting the planar part and adding a mass fixed in units of \(\theta_1\), a term that the quadratic part of \(S_{\mathrm E}\) does not contain, gives at \(p=e_1\) a multiplier whose limit is \(-2g_{\mathrm{YM}}^2N^2\) times the limit of \(G_N(e_1)/N^4\), which is positive on the orders computed, so the positivity at finite \(N\) is lost for large \(N\), and at fixed momentum the subtracted kernel approaches the kernel of the preceding paragraph with finite \(c\), with its window \(\lvert q\rvert^2>x_+\).
These statements are for the constant block, two scalar components, \(m=0\), the contraction of \(v\) at one loop and the two-point function; the asymptotic statements in \(N\) use the standard asymptotics of the lattice Green function, checked numerically, and the cubic coupling to the connection fluctuations, the four-leg term of \(V\), the time-zero momenta and the higher chaoses are not treated.
They do not construct an interacting state space, the positivity of the two-point function does not give the positivity of the interacting measure, and beyond the Gaussian order the reconstruction remains an input.
They do not derive Assumption~\ref{ass:dictionary}, and this paragraph does not close Problem~A.
```

The block above is byte-identical to `payload_src_appH_r2.tex` (LF). The CRLF payload is `payload_appH_r2.crlf.tex`. Relative to r1 exactly three passages change (review-r1 snippets 1-3, verbatim); see `diff_r1_r2.txt`.

**Proposed ledger wording** (for the integrator's `reports/ledger.md` entry; not manuscript text):

> 309 (A route (b) sub-problem 2, item 220 avenue (1)): m = 0 one-loop two-point function on the odd-N clock-and-shift torus. Exact: M_N = (2g²/N²)(G_N(0) − G_N(p)) ≥ 0, D_N ≥ Λ > 0, so item 220's x₊ pole is absent at every q; sum rule; Gaussian-order time-zero positivity; continuum interlacing lemma (finite positive Stieltjes sums, coincident value C(0), q ≠ 0); heat-kernel no-go (every q ≠ 0, every ε > 0). Numerical on the computed families: time-zero form PSD at every q ≠ 0; at q = 0 negative on some families with N ≥ 19. On the cases computed (gatekeeper truncation runs) the q = 0 negativity disappears for data supported away from the antipodal line, pointing to a finite-volume feature; observation, not a claim, and not an infrared obstruction comparable to item 220's x₊ window. Asymptotic (standard, H4 fixed θ₁ and g²N²; unit weights for the 1/(4π²|p|²) form): planar part dominates, contact-term limit; the planar counterterm restores the x₊ window. Item 217's input (i) beyond the Gaussian order remains an input. Open relaxations, ranked: (H1) S_matter fermions + connection/ghost sector at one loop (gated on S_matter field content; transfers the per-loop closed form and trace exclusion); (H2) self-consistent finite-N gap equation; (H4) other scalings of g²N²; (H3) chaos 2 with consistent c; (H7) data away from the antipodal line / continuum q → 0 through q ≠ 0; listed only: a finite-N proof at q ≠ 0. A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

**Stale passages elsewhere.**
- None need replacement.
- Item 220's paragraph says "a consistent regularisation of \(c\) and \(C_v\) is not given". It stays true of that paragraph, and the new paragraph follows it directly.
- The 308 lattice sentence ("with the bonds across the line opposite to the edge removed") concerns a different Gaussian construction. It is untouched.

## Verification scripts

| File | sha1 | Purpose |
|---|---|---|
| `verify_309.py` | `2ef62b4b1e5c2bbbf958b6eb893818fe5ad2e4d1` | r2: sections A–H (with E2: the q = 0 failures) plus H3 (anisotropic Green asymptotics, bare-form tooth); `--offdef` for off-default sets |
| `verify_309_r1.py` | `3d4aa83e03ea6cc44277b787ed28c161300a95a0` | r1 version, kept byte-for-byte (supersession record) |
| `mpcheck.py` | `ba0b2079178d3e606817d03249ea95cb8c0d07ca` | mpmath time-zero Hankel at finite N; reduced cos-transform; usage `python -u mpcheck.py N lam k12 k34 [dps] [cshift]` |
| `make_payload_r2.py` | `89030a0858fa21419a45374b255ac1182b69d05c` | r2 generator (payload_kit); r1 generator `make_payload_r1.py` (`c3f9cdb0…`) kept |
| `scanq0.py`, `scanall.py`, `scansmallq.py` | – | q = 0 and full-q scans with mpcheck (usage: `python -u scanall.py N g2N2 k34 dps`) |
| `payload_src_appH_r2.tex` | `424b7c2c78133d528bd8f7db8cc7233288ddc2f6` | r2 source (LF); r1 source `0b11ae00…` kept |
| `diff_r1_r2.txt` | – | unified diffs r1 → r2: payload source, verify script, generator |
| `explore.py`, `explore2.py`, `explore3.py` | – | Exploratory, double precision; not part of the pack |

### Reproduction pack

Run from the proposal folder, each under 5 min.

```
cd proposals/309-a-massless-finite-n-positivity
python -u verify_309.py            > verify_309_r2.out          # expect: SUMMARY ALL PASS 48/48; CTRL 10/10 fired
python -u verify_309.py --offdef   > verify_309_offdef_r2.out   # expect: SUMMARY ALL PASS 40/40; CTRL 8/8 fired
```

**Expected invariants (default run):**
- **A1–A5:**
  - err ≤ 1e-13 for e_k e_p e_{−k} = ω^σ e_p, e_{−k} = e_k^†, and P e_k P⁻¹ = e_{−k};
  - E[ad_v²] multiplier, err ~ 1e-14.
- **B1:** Σ = (N⁴ − 1)/2 exactly (3280 at N = 9; 7320 at N = 11 with κ = (1, 0.4)).
- **B2:** G(0) − G(e₁) = 820 at N = 9.
- **C1/C2:** min M > 0, M(0) = 0, D ≥ Λ.
- **D1:** dps 50, min rel eig > 0: 5.88429e-9 (N = 11), 3.73478e-8 (N = 13).
- **E:** the table in Tier 3, with dps 40 and 70 agreeing.
- **E2:** q = 0 negative (−1.11085e-9 at N = 19; −4.89867e-10 at N = 25). dps 50 and 80 agree at every q. Every q ≠ 0 is PSD.
- **E2 off-default:** N = 21: −1.04353e-9; N = 23: −4.50408e-10; N = 27 (κ₃₄ = 0.6): −1.40039e-9.
- **Controls:**
  - F1: −2.792e-2.
  - F2: D_ren(e₁) = −0.248; worst −1.0 at q = (0,1); PSD on |q|² ≥ 8.
  - F3: −2.04e-2.
  - F4: −1.16e-3.
  - G3: x₊ pole.
- **G1/G2:** poles ≤ 0, interlacing, residues > 0 (12 + 3 cases, including |q|² = 1e-8).
- **G4:** nonreal zeros z* = −3.9325874 + 5.2336199i and −1.0780117 + 3.5037734i, with D > 0 on [0, 50].
- **H:** [G(0) − G(e₁)]·8/(N⁴ − 1) = 1.000000000000 at every N. G_N(0)/N⁴ increasing, 0.15378 → 0.15485.
- **H3 (r2, M1), N = 41, p ∈ {(3,0,0,0), (4,4,0,0), (5,3,2,0)}; R1 = G/N⁴·4π²|p|² at κ = (1,1):**
  - κ = (1, 0.5): general form R_gen/R1 = 1.0620, 1.0675, 1.0469 (PASS, within 0.1); bare form R_bare/R1 = 2.1239, 2.1351, 1.8944 → `CTRL-FIRED ... bare 1/(4pi^2|p|^2) form rejected (max dev 1.135 > 0.1)`.
  - κ = (2, 2): R_gen/R1 = 1.0000 (exact scaling); bare 0.5000 → CTRL-FIRED (max dev 0.500).
  - Off-default (N = 45): κ = (0.7, 1.9): R_gen/R1 = 0.9417, 0.9603, 0.9719; bare 0.4956, 0.5054, 0.5480 → FIRED (0.504). κ = (1.3, 0.5): R_gen/R1 = 1.0796, 1.0877, 1.0542; bare 2.1593, 2.1755, 1.8045 → FIRED (1.175).
  - Momenta have a nonzero (x¹,x²)-plane component: p = (0,0,4,0) at κ = (1, 0.5) gives bare/R1 ≈ 0.96 and would not test the tooth (recorded in the H3 docstring).

**Off-default run:**
- N = 7 matrix checks;
- κ = (0.7, 1.9), (1.3, 1.3);
- E-families N = 11, 15, 19, 23;
- F at N = 13 with κ = (0.7, 1.9) (F3 also negative in (1,0,0) and (0,1,0));
- G with other θ, ε, a;
- H at N = 13 … 45.

**Teeth summary:**
- Gaussian-shaped J fails (so the positive result is not vacuous in M ≥ 0).
- The counterterm kernel fails at small q only (the finite-c analogue).
- Full-RP fails at p_⊥ = 0 (so the time-zero restriction matters).
- The cross kernel fails (so the FILS route is dead).
- The 308 finite-c pole is present.
- The heat-kernel cut-off has nonreal zeros.

**Generator.** `python proposals/309-a-massless-finite-n-positivity/make_payload_r2.py` (from the repo root). Expected output (`make_payload_r2.out`):
- `PRE re-hash: OK (bbe1824ddc10b4cbc24a05b9b845af2fa997821b / 1754872)` (first action of the script);
- `full anchor occurrences in PRE: 1` (full anchor `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:`);
- anchor is the first paragraph after item 220;
- BIB re-hash `6a035774a5b604ba35f4a6c2404a026abdbab0d7 / 46513` (unchanged);
- `payload guards: CLEAN`;
- 49 `CTRL-FIRED`, 0 `CTRL-DEAD` (r1: 47; +2 required-phrase controls);
- `escape-survival: CLEAN`, with 4 escape controls fired;
- no-label-wording, no-cite, no-decimal-numbers clean, controls fired;
- `guard scope-content: CLEAN (22 required, 18 forbidden)` (r1: 19/14; the three corrected snippets are required; the three superseded r1 phrasings and "At fixed coupling" are forbidden), each control fired;
- `guard required-phrase At fixed \(g_{\mathrm{YM}}^2N^2\): CLEAN (count 1)`, `CTRL-FIRED required-phrase (reverted to "At fixed coupling")`, `CTRL-FIRED required-phrase (duplicated)`;
- refs `['ass:dictionary']`, no new labels;
- token pins {\Lambda 10, \kappa 16, \theta_1 4, \epsilon 3, \omega 2, \sigma 3, G_N 9} (kit count, letter boundary), each with ±1 controls fired (\kappa=15 and \kappa=17 rejected).

**Pins:**
```
PRE   sha1 bbe1824ddc10b4cbc24a05b9b845af2fa997821b  1754872 B
INS   sha1 7550aaa5affb41604803877af1c8e5eaac68c60f  8602 B  CRLF=41
POST  sha1 cce7586ee4d57aabb47937097453e931017d7786  1763474 B
anchor PRE line 3246, POST line 3287; payload POST lines 3246-3286
POST recomputed by slicing: sha1 cce7586e…  1763474 B  equal=True
BIB   unchanged 6a035774a5b604ba35f4a6c2404a026abdbab0d7 / 46513
```
INS grows by 196 B over r1 (8406 → 8602), equal to the source growth 8364 → 8560; the three snippets add no line. Files: `payload_appH_r2.crlf.tex`, `appH-microscopic-proofs-spliced-r2.tex`.

**Compile certificate** (`cert-r2.log`; `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/309-a-massless-finite-n-positivity/appH-microscopic-proofs-spliced-r2.tex`):
```
cce7586ee4d57aabb47937097453e931017d7786 chapters/appH-microscopic-proofs.tex (1763474 B)
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 698 pages, 4860703 bytes
control (trailing space injected): git diff --check rc=2 -> FIRED
scratch trees removed: True
CERT PASS
```
After the cert, appH and the bib re-hash to PRE. Nothing was written in the repository outside this folder. (A `__pycache__` folder from importing `mpcheck` sits inside the proposal folder.)

**Literature.**
- **Checked (arXiv abstract pages):**
  - Minwalla, Van Raamsdonk, Seiberg, hep-th/9912072, JHEP 0002:020: UV/IR mixing.
  - Ambjørn, Makeenko, Nishimura, Szabo, hep-th/0004147, JHEP 0005 (2000) 023: lattice / twisted reduced-model regularisation of NC gauge theory.
  - Both are used in the proposal only, not in the payload.
- **Not independently verified:**
  - the theorem numbering in Schilling–Song–Vondraček (CBF ↔ Stieltjes);
  - supersymmetric cancellation of the one-loop self-energy in IKKT-type models;
  - Fröhlich–Israel–Lieb–Simon 1978 on RP for long-range couplings (the FILS-type criterion here is derived directly: e^{ΣK φθφ} with K PSD is RP).
- The payload cites nothing new. Hadamard's factorisation theorem is named, as a textbook result.

## Decisions Taken

- **Regulator.** The odd-N clock-and-shift regularisation of the Gaussian part, as the dispatch asked and as items 220 and 307 already use.
  - Rotation, transpose and reflection are exact there, and the trace mode is excluded (traceless observables).
  - Rejected: fuzzy-disc / Landau-level truncation. It keeps rotation exactly but loses translation invariance, so the self-energy becomes nondiagonal.
- **Finite-N criterion.** Hankel PSD on the half lattice, the truncated-moment form of Widder's criterion. I also report the sufficient positive-exponential form and the Stieltjes / transfer version, but I did not use them as the test.
- **No claim of finite-N positivity for g > 0.** Two natural proof routes fail, so the payload states it on the computed families only. This follows the 307 lesson: there is no class-wide envelope.
  - The payload states: one or two couplings and weights per odd N from 9 to 27; PSD at every q ≠ 0; at q = 0, positive for N ≤ 17 and negative on some families with N ≥ 19, naming g²N² = 10 at N = 19 … 27.
  - The q = 0 failure was found by my own off-family check at N = 25 after the first draft. I kept it as a finding rather than narrowing the family list, because it answers the dispatch's "including q → 0" directly.
- **Continuum lemma restricted to finite Stieltjes sums,** with an elementary proof, to avoid an unverified theorem citation.
- **Heat-kernel counterexample included** to show that "consistent c" is not sufficient. The lattice Gaussian-J tooth is its finite-N analogue.
- **Limit statement phrased with g²N² fixed,** which is the normalisation at which item 220's nonplanar coefficient is recovered. The counterterm is described as a term that the quadratic part of S_E does not contain: the matrix action has no u mass term.
- **No new bib entries.** MVS and AMNS stay in the proposal only.

- **r2 (review-r1).** I applied the three corrected snippets verbatim after re-deriving each (no error found). For m3 I recorded the antipodal-line relaxation as an observation on the reviewer's cases and ranked it fifth, because its likely outcome only refines a finite-N statement; the positive-aimed avenues (H1, H2) stay first. I added H3 to `verify_309.py` with a tooth (the bare form must fail off unit weights) and kept the r1 script byte-for-byte as `verify_309_r1.py`. Rejected alternative for M1: keep all κ and state the general anisotropic form in the payload. That would need a κ ↔ θ identification to compare with item 220's |p|², which the payload does not supply; the restriction is the smaller accurate text.

## Milestone assessment

Routine.
- No critical-path step is derived.
- The exact results (finite-N UV/IR identity; regulator-class lemma and counterexample) narrow item 220's obstruction and locate the missing ingredient in the planar part, that is, in field content or a self-consistency mechanism.
- Finite-N positivity for g > 0 is numerical only.

## Status-label recommendation

Problem A stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL, unchanged. The critical-path set, re-derived, is A, B, C, D1, E, F, G-derived and N. No label is affected.

## Author decision needed

None.

## Remaining open step

To move item 217's input (i) beyond the Gaussian order:
- **(i)** a proof (not numerics) of time-zero positivity of the resummed two-point function at finite N, or a regulator from the matrix model with the Stieltjes property;
- **(ii)** control of the planar part so that a nontrivial limit at fixed θ₁ exists without the counterterm. The candidate is the S_matter fermions plus the connection and ghost sector at one loop on the same torus (avenue 1);
- **(iii)** chaos ≥ 2, the four-leg term, the time-zero momenta and the cubic bubble;
- **(iv)** positivity of the interacting measure and an interacting state space.

The time-zero/wedge equality and BW beyond the Gaussian order remain inputs. R-b1 (nonconstant backgrounds) is untouched.

## Special instructions for the gatekeeper

- **Do not let the payload or ledger assert:**
  - finite-N positivity for g > 0 beyond the computed families;
  - that positivity survives the limit in any nontrivial sense;
  - that the Stieltjes-class regulators are matrix-derived;
  - any fermion cancellation.
- **Re-check these by hand:**
  - the relabelling y(k) and Λ(y) = Λ(k), which needs equal weights within each pair;
  - the normalisation (2g²/N²) from ‖e_p‖² = N²;
  - the interlacing argument (signs of D near the poles; D(0) > 0 needs q ≠ 0);
  - the heat-kernel argument (order one; linear independence of e^{−aw}, e^{bw} and polynomials; Rolle bound with g‴ ≠ 0; zeros of g at w ≠ 0 are zeros of D);
  - the scaling claims (|p|² ∝ N at fixed θ₁ and k; g²N² fixed).
- **r2 re-checks:** the three snippets are byte-identical to review-r1's corrected snippets (see `diff_r1_r2.txt`); the `\kappa` pin is 16; the H3 tooth fires at κ = (1, 0.5); the m3 note appears only in this file and in the proposed ledger wording, as an observation, never as an infrared obstruction comparable to item 220's x₊ window.
- **Run at off-default values.** Recommended in r1 and run by the reviewer: `python -u scanall.py 31 4 0.9 50`. For H3, try another κ, e.g. change the `secH3` call to (0.5, 1.0): the general form should pass and the bare form should be rejected.
  - Expected from the pattern on the families computed: every q ≠ 0 positive, and q = 0 possibly negative. This is not a prediction of a theorem.
  - A negative q ≠ 0 value would refute the q ≠ 0 statement beyond the families. The payload's per-family wording would stay true, but the narrative would change, so report it.
- Check that the payload does not read "q = 0 included" as a positivity claim: that sentence is about the absence of the pole only (D_N ≥ Λ). The later sentences state the q = 0 failure of the form.
- The payload has no decimal numbers and cites nothing new. Its only `\ref` is ass:dictionary.
