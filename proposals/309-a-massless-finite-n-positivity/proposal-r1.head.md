# Proposal 309-a-massless-finite-n-positivity, round 1 (proposed ordinal 221)

## Result

**Target.** Problem A, route (b), sub-problem 2. This is avenue (1) of item 220: the massless case m = 0, which is the actual matrix action, with a consistent finite-N regulator. Problem A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. Nothing is closed.

**Headline.**
- **Finite N.** On the odd-N clock-and-shift regularisation:
  - The one-loop self-energy of the commutator-squared coupling has an exact closed form, M_N(p) = (2g²/N²)(G_N(0) − G_N(p)). Here G_N is the Green function of the regularised Laplacian, evaluated at the momentum label p.
  - So M_N ≥ 0, D_N ≥ Λ > 0, and item 220's x₊ pole is absent at every q, including q = 0, at every coupling (exact).
  - Positivity of the time-zero rotation form of the resummed two-point function is exact at Gaussian order. For g > 0 (high precision, two working precisions, **not proved**):
    - it holds at **every q ≠ 0** on every family computed (odd N from 9 to 29);
    - at **q = 0** (traceless data constant in x³, x⁴) it is **negative** on some families with N ≥ 19 (g²N² = 10 at N = 19, 21, 23, 25, 27; also N = 25 at g²N² = 100, 1000, 10⁴ with κ₃₄ = 0.7; N = 29 at g²N² = 3), and positive on all computed families with N ≤ 17.
  - So on the computed families, item 220's excluded set |q|² < x₊ shrinks to the single zero-transverse sector q = 0 of the finite torus, where positivity fails at some couplings. This is a finite-N obstruction at q = 0 (numerical, resolved at dps 50/80/100).
  - Two structural proof routes are shown to fail numerically. A Gaussian-shaped coupling with the same M ≥ 0 gives a negative form, so M ≥ 0 is not the mechanism.
- **Continuum (exact).** The class of the regulator decides the matter. A consistent regulator in which the nonplanar covariance is a finite positive sum of poles 1/(s + t_j) in s = |p|² gives a nonnegative form at every q ≠ 0, by interlacing. The heat-kernel cut-off with the same consistent coincident value gives a negative form at every q ≠ 0 and every ε > 0, by Hadamard plus item 220's analyticity argument.
- **N → ∞ at fixed θ₁.** With g²N² fixed, the planar part dominates at every fixed nonzero momentum. The resummed two-point function becomes a contact term (mass ~ N^{1/2}), so positivity survives only trivially.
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

8. G_N(p)/N⁴ → 1/(4π²|p|²) for 1 ≪ |p| ≪ N (lattice Green function). This gives:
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
  - Positivity "survives" only trivially: forms that are nonnegative at each N (numerically) have nonnegative limits, but the limit is zero.
  - With a counterterm (planar subtracted, fixed renormalised mass), the multiplier at e₁ → −2g²N²(W − 1/8) < 0, where W = lim G_N(0)/N⁴. The finite-N positivity is lost, and the kernel converges pointwise to item 220's finite-c form.
  - **UV/IR mixing:** Minwalla–Van Raamsdonk–Seiberg, JHEP 0002:020 (2000), hep-th/9912072 (abstract checked). It is not cited in the payload.
- **Exactly what is proved.**
  - Exact: the identities, D_N ≥ Λ, and the scaling of Λ and |p|².
  - Standard asymptotics, checked numerically: G_N(p)/N⁴ ~ 1/(4π²|p|²), and G_N(0)/N⁴ and G_N(e₁)/N⁴ converging to positive limits (monotone on the computed N).
  - Not proved: a theorem on the limiting form, and the finite-N positivity for g > 0.

### (5) Fork: hypotheses and relaxations (directives 2026-10-15 and 2026-11-20)

**Hypotheses of the bounded statements** (the limit no-go, and the failure of the structural routes):
- (H1) bosonic two-scalar truncation of eq:Smatrix, without S_matter or the connection sector;
- (H2) one loop, v contraction, with resummation of the one-loop self-energy only (not self-consistent);
- (H3) chaos 1 (two-point);
- (H4) fixed θ₁ and fixed g²N² in the limit;
- (H5) the clock-and-shift regularisation of the Gaussian part (no background solution);
- (H6) time-zero fields only (no momenta).

**Further hypothesis of the q = 0 failure:** (H7) the finite torus with its isolated zero-transverse sector, and traceless data. Relaxations: the continuum q → 0 through q ≠ 0 (where positivity holds on the families computed), or data with a transverse profile, whose q = 0 weight is O(1/N²) of the q-sum.

**Avenues explored here:**
- Finite c → consistent c: the x₊ pole is removed (exact).
- Regulator class: positive for the Stieltjes class, negative for the heat kernel (exact).
- Full half-space RP (relaxing H6 the other way): it fails in low sectors (numerical).
- FILS action split: fails (numerical).
- Counterterm: restores the x₊ window (Tier 2).

**Ranked open avenues** (derivation-first):
1. **(H1) Fermions of S_matter and the connection/ghost sector at one loop on the clock-and-shift torus.** In IKKT-type models with matching bosons and fermions, the planar and nonplanar one-loop scalar self-energies are expected to cancel between bosons and fermions (supersymmetry; standard lore, **not independently verified**, and NAMCG's S_matter content is not fixed in eq:Smatrix).
   - If the planar ∝ N part cancels while the net M stays ≥ 0, or vanishes, the obstruction to a nontrivial limit disappears and positivity at chaos 1 becomes Gaussian-trivial.
   - Positive-aimed. It needs the S_matter field content: gated on the definition of S_matter (ch03 eq:Smatrix). The transferable finding is the closed form M = (2g²/N²)(G(0) − G(p)) per bosonic loop, together with the trace-mode exclusion.
2. **(H2) Self-consistent (gap-equation) resummation at finite N.** M ≥ 0 and M(0) = 0 survive for any translation-invariant v-Gaussian. Test whether the dressed G_D changes the regulator class (positive) or the planar scaling.
3. **(H3) Chaos 2 at finite N** (item 220's avenue (2)), now with consistent c.
4. **(H4) Scaling g²N² ~ 1/N.** The limit is a free massive field of generated mass M₀. Positive, but it carries only a mass. Listed.
5. **Cubic bubble with connection fluctuations** (item 220's avenue (3)). It shares the H1 computation, so do it together with 1.
6. **Bottom, listed only:** a proof of finite-N positivity for g > 0 at q ≠ 0 by a further sufficient criterion, or an exact analysis of the q = 0 sector. The two natural ones fail, and a proof would settle only the finite-N statement, which the limit then trivialises.

## Claim classification

| # | Claim | Class |
|---|---|---|
| 1 | e_k e_p e_k^† = ω^σ e_p; parity inner; π-rotation about an edge site inner (odd N) | established (exact; matrix check N = 3, 5, 7) |
| 2 | M_N = (2g²/N²)(G_N(0) − G_N(p)) ≥ 0, = 0 iff p = 0; D_N ≥ Λ > 0 | established (exact) |
| 3 | G_N(0) − G_N(e₁) = (N⁴ − 1)/(8κ) | established (exact) |
| 4 | Gaussian-order time-zero positivity at finite N, every q | established (exact) |
| 5 | Finite-N time-zero positivity for g > 0 at q ≠ 0 | numerical on computed families; **unresolved** in general |
| 5b | Finite-N time-zero form at q = 0 negative for some couplings, N ≥ 19 | numerical (high precision, stable under dps); bounded obstruction on the computed families |
| 6 | Cross-kernel not of positive type; full x¹-RP fails at p_⊥ = 0 | numerical on computed families |
| 7 | Gaussian-shaped J gives a negative form | numerical tooth |
| 8 | Continuum interlacing lemma (finite Stieltjes sum, consistent c) | established (exact) |
| 9 | Heat-kernel cut-off: form fails at every q ≠ 0, ε > 0 | established (exact; Hadamard, Rolle, item 220's analyticity argument, Widder) |
| 10 | G_N(p)/N⁴ → 1/(4π²\|p\|²); G_N(0)/N⁴, G_N(e₁)/N⁴ → positive limits | standard asymptotics, numerically checked |
| 11 | Planar dominance at fixed θ₁, g²N²; contact-term limit; counterterm sign | conditional on 10 (asymptotic) |
| 12 | Item 217's input (i) beyond the Gaussian order | remains an input |
| 13 | Fermion cancellation of the planar part | conjecture (literature lore, not verified) |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`.
- **Placement:** one new paragraph, inserted immediately before the unique full anchor `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:`. That is, after item 220's paragraph, whose last sentence "They do not derive Assumption~\ref{ass:dictionary}, and this paragraph does not close Problem~A." is followed by a blank line. The anchor occurs once in PRE (PRE line 3246).
- **What is kept:** nothing is replaced, and all existing text is kept.
- **Other files:** no bib change, no ch17 edit owed, no label added.

```latex
