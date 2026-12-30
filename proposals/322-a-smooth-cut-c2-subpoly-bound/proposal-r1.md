# Proposal 322-a-smooth-cut-c2-subpoly-bound, round 1

## Result

A rigorous **sub-polynomial (logarithmic-squared) growth bound** on the first-order
mean number `C_2(n)` of the quasi-free state, for the **tanh smooth boundary cut** at
fixed physical width, uniform in the refinement at each fixed `(c,b)`. With
`E_g = g[0]+g[N-1]` the lattice-end data of `g[y]=(χ[y]-χ[y+m])^2`, `R = E_Dg+‖D²g‖_1`
and `Σ_k = Σ_p S_p/p^k + Σ_q T_q^fold/q^k`, the main theorem is

```
C_2(n)  ≤  (E_g²/2)·Σ_2  +  (R²(n+1)²/8)·Σ_4                                    (star)
```

and, for the tanh class (`R ≤ 16/(cn)`, so `R²(n+1)² ≤ 1024/c²` for `n≥1`),

```
C_2(n)  ≤  (35π²/48)·E_g²·ln²(n+1)  +  O(E_g² ln n)  +  K_0(c),    K_0(c) n-independent.
```

Because `E_g` is bounded uniformly in `n` for fixed `(c,b)` (it is the tanh end data,
exponentially small in `1/c` for `b<1/2`; ≈9·10⁻⁴ at `c=1/4, b=0.1`), the only
`n`-growing factor is `ln²(n+1)`. Hence `C_2(n) = O(ln² n)` under refinement:
**sub-polynomial growth**. This is the second disjunct of the success criterion of the
target edge `A.omega-eps-C2-spectral-bound-or-nonconvergence` ("a `C_2` that converges,
or grows sub-polynomially, under refinement, for the smooth cut"). The bound is an
**upper bound on growth**, not a proof of convergence and not an identification of a
limit; it does **not** derive Assumption `ass:dictionary`, does **not** resolve the
sharp-region tension (still conditional), and does **not** close Problem A. The edge is
the first attempt on the rank-1 edge (state was `untried`); whether the sub-polynomial
bound discharges the edge is the planner's and author's call, flagged below, not claimed.

Every constant is explicit; the (star) form is tight to within a factor ≈140–3600
(`C_2/(star) ∈ [2.80·10⁻⁴, 7.07·10⁻³]` over 54 grid points), the fully explicit form
looser (`C_2/explicit ∈ [2.96·10⁻¹², 4.90·10⁻⁸]`). All claims are established
derivations except those tagged conditional/unresolved in the claim table; the numerical
growth exponents (V10) are measurements, not proof.

## Target and status

**Problem.** A (infrared dictionary), problem-ledger appendix `sec:status-A`
(`chapters/appH-microscopic-proofs.tex` L12–24).

**Exact current status (re-read live, appH L15–24).** "Status: OPEN. Priority: CRITICAL
PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL. The target is the
Problem~A item of Section~`sec:ch17-done`: Assumption~`ass:dictionary` derived, or the
chains of the other critical-path problems re-derived without invoking it. Neither is
achieved; the general matrix-to-modular map, a sub-problem of the second for the chains
that use the algebra of Definition~`def:rhoD`, remains unproved."

**Original target (ch17 L721–723).** "Problem~A: Assumption~`ass:dictionary` is derived,
or the chains of the other items are re-derived without invoking it. Renaming the same
map does not meet this item." Gating (ch17 L688–693): "A derivation of B or F that still
invokes Assumption~`ass:dictionary` is DERIVED only after Problem~A is."

**Chosen edge and why it outranks alternatives.** `reports/graph/frontier.yaml` chain-4,
edge `A.omega-eps-C2-spectral-bound-or-nonconvergence` (L5551–5581),
`rank_post331: 1`, `state_post331: "untried (UNCHANGED) - OPEN"`. Its
`requires_symbols` (L5556–5558): "a bound on `C_2` — an upper or lower bound, a
convergence proof, or a sub-polynomial growth result — under refinement, for the smooth
cut, OR a derivation that none holds", plus the item-228/229 four-fold closed form
evaluated for that cut. `rank_reason` rule 2 (re-derived live): it is "the upstream
gating step of the whole first-order Gaussian chain … which gates the DERIVED status of
any B or F derivation that still invokes `ass:dictionary`". The granting lead
(`lead_for_researcher_post331` (a), L5581) is the tanh-family cancellation route
(review-r6 L106 avenue 1), which "must overcome non-vanishing end data of size
independent of `n` and gain from the INTERIOR of the collar, not from the ends"; the
integrated text localizes the obstruction at appH L3206 ("the boundary data of `g` at
the two lattice ends, and not in the smoothness class"). This package takes that lead
and delivers a bound whose growth sits **entirely in the lattice-end data** `E_g`, the
interior (R-)term being `n`-uniform — exactly the dichotomy appH L3206 anticipates.

It outranks position 2 (`A.omega-eps-compact-support-profile-fixed-width`,
`attempted-partial`; residual = the growth **rate** of the item-231 bound, which appH
L3206 and frontier L5611 record as "loose by seven orders … settles boundedness and says
nothing about the growth rate" — a sharpening of a statistic of an object the integrated
text records as carrying no rate data, deprioritized by the derivation-first clause) and
position 3 (`A.omega-eps-admissible-regions-reading`, `gating rather than a derivation`,
frontier L5629). It is **not** a rule-1-clause-2 package: the aim is a derivation (a
sub-polynomial growth result), not the extension of an accepted bounded no-go, and the
smooth cut lies **outside** the item-228 no-cancellation class in two clauses
(appH L3150–3151), so it is not an in-class re-attempt.

**Dependencies consumed.** item-228 closed form (appH L3124–3145); item-229 smooth-cut
extension of the closed form (appH L3147–3165); item-231 G-reduction, triangle bound,
reflection identity, weight bounds `T_q`, `T_ref`, and the `D²(h²)` identity
(appH L3167–3206). The `S_p` diagonal bound is **tightened** here (lemma U-L2 below).

**DERIVED or PROGRAMME-CONDITIONAL.** The result itself is an established derivation
(rigorous identities and inequalities, machine-verified). Problem A remains
**PROGRAMME CONDITIONAL / OPEN**: `ass:dictionary` is not derived. The payload closes
with "PROGRAMME CONDITIONAL" and states "nothing here closes Problem~A".

**Discrepancies flagged (none material).** ch17 L720–751 and appH L15–24 agree on
Problem A (OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL). The edge is a frontier
*planning* object, not a manuscript status label; no label is touched. The V10 fitted
exponents differ from item-229's recorded values at some `(b, range)` (see Research
§9); this is fit-range sensitivity on a sequence item-229 itself records as
non-monotone (appH L3158), and the theorem is exponent-independent.

## Source reading

**digest + targeted reads.** Digest status per dispatch: compact, `DIGEST CURRENT`,
`dirty-chapters: yes` (expected — appH carries the uncommitted item-231 integration).
Per the standing note that `make_digest --check` is vacuous on a dirty tree, all
anchor-critical content was read **live** from the working tree, not from the digest.

Read in full: appH L12–56 (Problem A ledger label + free/Poisson sector); appH
L3124–3249 (item-228 closed form, item-229 smooth profile, item-231 compact-family
bound and dichotomy localization, the insertion anchor paragraph); appH L3550–3599
(Missing step, supply verdicts); ch17 L685–759 (gating L688–693, criterion L720–751,
alternate scope); `reports/graph/frontier.yaml` L5545–5639 (chain-4 edges, this edge and
its two siblings); `MILESTONE.md`; `scripts/payload_kit.py` (guards L89–155,
`compile_cert` L340–424); package-321 `make_payload_r3.py` / `bound_321r3.py`
(pattern); package-318 `r2_limit_318.py` (lattice machinery).

**No full scan.** This package adds a new result paragraph; it changes **no definition,
no assumption, no scope statement, and no status passage** (the payload references
`sec:status-A` only to state that its status "are untouched by it"). Protocol 3(c) is
therefore **not triggered** by a definition/assumption change. (The gatekeeper's own
5th-item / pre-milestone full-scan cadence is unaffected and is its decision.)

## Research and reasoning

Notation: box lattice of `n` sites, spacing `a=1/n`, `θ=π/(n+1)`,
`Δ_Π` the tridiagonal graph Laplacian with `λ_k=4sin²(kθ/2)`; `χ_s[y]=½(1−tanh((y−n/2)/(cn)))`,
`c∈(0,1)` fixed (physical width `δ_s=cn`); `h[y]=χ[y]−χ[y+m]`, `g=h²`, `N=n−m`,
`m=max(1,round(bn))`; forward differences `Df[y]=f[y+1]−f[y]`, `D²f=D(Df)`.
`ĝ(q)=Σ_y g[y]w^y`, `w=e^{iqθ}`, `G(q)=Im[e^{iqθ(1+m/2)}ĝ(q)]` (item-231 G-reduction).
`S_p=Σ_i W(λ_i/λ_{i+p})`, `T_q=Σ_{i<k,i+k=q}W(λ_i/λ_k)`, `W(r)=(1−√r)²/√r`.

**1. Two-fold Abel identity (exact, no smoothness/support hypothesis).** Applying
discrete summation by parts twice — moving two forward differences onto `g`, with the
geometric sums `Σ_{y<N}w^y=(w^N−1)/(w−1)` and its `Σ y w^y ~ (w−1)^{-2}` companion —
gives the payload display:
```
ĝ(q) = [g[N−1]w^N − g[0]]/(w−1) − [Dg[N−2]w^N − Dg[0]w]/(w−1)² + (1/(w−1)²)Σ_{y=0}^{N−3}D²g[y]w^{y+2}.
```
The first two terms are the lattice-end (boundary) data; the sum is the interior. Verified
at machine precision (V1–V4: `|ĝ − RHS| < 10⁻⁷·max(1,|ĝ|)` for random and all grid `g`,
every `(n,q)`). This is the structural input that separates boundary from interior.

**2. Envelope.** `|G(q)| ≤ |ĝ(q)|` (the phase has modulus 1). From §1,
`|ĝ(q)| ≤ |g[N−1]w^N−g[0]|/|w−1| + |Dg[N−2]w^N−Dg[0]w|/|w−1|² + Σ|D²g[y]|/|w−1|²`.
Since `|w^N|=1` and `g≥0`: `|g[N−1]w^N−g[0]| ≤ g[N−1]+g[0] = E_g`;
`|Dg[N−2]w^N−Dg[0]w| ≤ |Dg[N−2]|+|Dg[0]| = E_Dg`; `Σ|D²g[y]| = ‖D²g‖_1`. Hence
`|ĝ(q)| ≤ E_g/|w−1| + (E_Dg+‖D²g‖₁)/|w−1|² = E_g/|w−1| + R/|w−1|²`. With
`|w−1| = 2|sin(qθ/2)| ≥ 2·(2(qθ/2)/π) = 2q/(n+1)` on `1≤q≤n+1` (using `sin x ≥ 2x/π`
on `[0,π/2]`, and `qθ/2 = qπ/(2(n+1)) ≤ π/2`),
```
|G(q)| ≤ E_g(n+1)/(2q) + R(n+1)²/(4q²).
```
The reflection `G(2(n+1)−q)=(−1)^{m+1}G(q)` (item-231, exact) extends this to the folded
range. The `E_g` term is the boundary contribution (`O(n/q)`), the `R` term the interior
(`O(n²/q²)`); this is where the appH L3206 dichotomy becomes quantitative.

**3. tanh-class derivative bounds (all `O(1/(cn))`, verified V8).** Write `χ[y]=χ̄(y/n)`,
`χ̄(x)=½(1−tanh((x−1/2)/c))`, `a=1/n`.
- `‖Dχ‖_∞ ≤ 1/(2cn)`: `Dχ[y]=a·χ̄'(ξ)` (mean value theorem), `sup|χ̄'|=sup sech²(u)/(2c)=1/(2c)`.
- `‖Dh‖₁ ≤ 2TV(χ) ≤ 2`: `Dh=Dχ[y]−Dχ[y+m]`, so `Σ|Dh| ≤ 2‖Dχ‖₁ = 2TV(χ)`; `χ` monotone
  from ≈1 to ≈0 gives `TV(χ)≤1` (item-231 L3197; re-verified).
- `‖D²χ‖₁ ≤ 2/(cn)`: `D²χ[y]=∫_{ya}^{(y+1)a}(χ̄'(x+a)−χ̄'(x))dx`, so
  `|D²χ[y]| ≤ a∫_{ya}^{(y+2)a}|χ̄''|` (each `s` counted ≤ once per `x`-slice of length ≤a);
  summing with the two-fold cover of `[0,1]` gives `‖D²χ‖₁ ≤ 2a∫₀¹|χ̄''|dx = 2a·(1/c) = 2/(cn)`,
  using `∫₀¹|χ̄''|dx = (1/c²)·c·∫_ℝ sech²(v)|tanh v|dv = 1/c` (since `∫_ℝ sech²|tanh| = 1`).
- `‖D²h‖₁ ≤ 4/(cn)`: `D²h=D²χ[y]−D²χ[y+m]`, triangle inequality.
- `D²(h²)[y] = Dh[y]²+Dh[y+1]²+2h[y+1]D²h[y]` (exact; item-231 L3195, re-verified V1–V4
  at `10⁻¹²`): expand both sides in `h[y],h[y+1],h[y+2]`.
- `‖D²g‖₁ ≤ 12/(cn)`: `g=h²`, so
  `‖D²g‖₁ ≤ ‖Dh‖_∞‖Dh‖₁ + ‖Dh‖_∞‖Dh‖₁ + 2‖h‖_∞‖D²h‖₁ ≤ 2·(1/(cn))·2 + 2·1·(4/(cn)) = 12/(cn)`,
  with `‖Dh‖_∞ ≤ 2‖Dχ‖_∞ ≤ 1/(cn)`, `‖Dh‖₁≤2`, `‖h‖_∞≤1`.
- `E_Dg ≤ 4/(cn)`: `Dg=D(h²)[y]=Dh[y](h[y+1]+h[y])`, so `|Dg[0]|,|Dg[N−2]| ≤ ‖Dh‖_∞·2‖h‖_∞ ≤ 2/(cn)`.
- `R = E_Dg+‖D²g‖₁ ≤ 4/(cn)+12/(cn) = 16/(cn)`.

**4. End data `E_g` bounded and exponentially small.** `E_g=(χ[0]−χ[m])²+(χ[N−1]−χ[n−1])²`.
`χ[0]=½(1+tanh(1/(2c)))` is `n`-independent; `χ[m]=½(1−tanh((m/n−1/2)/c))` with `m/n→b`,
and `χ∈[0,1]` gives `E_g≤2` **uniformly in `n`** for fixed `(c,b)` (verified: V8 checks the
formula at every grid point; V11c measures `E_g≈8.5·10⁻⁴…1.0·10⁻³` at `c=1/4,b=0.1`).
For `b<1/2` and small `c`, `χ` approaches its endpoint values only exponentially away from
the ramp, giving `E_g ~ e^{-(1−2b)/c}` (tanh asymptotics; a **strengthening**, not
load-bearing — the sub-polynomial conclusion needs only `E_g` bounded in `n`).

**5. Weight bounds.**
- **U-L2 (tightened, lemma).** `a_j=2sin(jθ/2)=√λ_j`; for `k=i+p`,
  `W(λ_i/λ_k)=(sin(iθ/2)−sin(kθ/2))²/(sin(iθ/2)sin(kθ/2))`. With
  `sin A−sin B=2cos((A+B)/2)sin((A−B)/2)`: numerator `≤4sin²(pθ/4) ≤ 4·(pθ/4)²=p²θ²/4`.
  Denominator: `sin(iθ/2)≥iθ/π`, `sin(kθ/2)≥kθ/π` (concavity `sin x≥2x/π` on `[0,π/2]`),
  so `≥ ikθ²/π²`. Hence `W ≤ (p²θ²/4)·π²/(ikθ²) = π²p²/(4i(i+p))`, and
  `S_p ≤ (π²p²/4)Σ_{i≥1}1/(i(i+p)) = (π²p²/4)·(H_p/p) = (π²p/4)H_p`
  (telescoping `Σ1/(i(i+p))=H_p/p`). This is tighter than item-231's `S_p≤πpH_p`
  (ratio `(π²/4)/π = π/4 ≈ 0.785`). Verified entrywise and in sum (V5–V6).
- `T_q ≤ (2π²/3)q + (8π²/3)q(1+ln(q/2))` (item-231 L3192, cited; re-verified V7 for
  `q∈[3,2n−1]`).
- `T_{2(n+1)−r} ≤ r⁵θ⁴/32` for `3≤r≤(n+1)/2` (item-231 L3192, cited; re-verified V7).

**6. Main bound (star).** Start from the item-231 triangle bound
`C_2 ≤ B(n) = ½Σ_{i<k}W(|G(k−i)|+|G(k+i)|)²/(n+1)²`. Apply `(a+b)²≤2a²+2b²` twice:
```
C_2 ≤ Σ_{i<k}W(|G(k−i)|²+|G(k+i)|²)/(n+1)²
    = Σ_p S_p·|G(p)|²/(n+1)² + Σ_q T_q^fold·|G(q)|²/(n+1)²,
```
(the diagonal sums `Σ_{i<k}W(λ_i/λ_{i+p})=S_p` and `Σ_{i<k,i+k=q}W=T_q`, folded by the
reflection). Square the envelope §2 and use `(x+y)²≤2x²+2y²`:
`|G(q)|²/(n+1)² ≤ E_g²/(2q²) + R²(n+1)²/(8q⁴)`. Substituting,
```
C_2 ≤ (E_g²/2)[Σ_p S_p/p² + Σ_q T_q^fold/q²] + (R²(n+1)²/8)[Σ_p S_p/p⁴ + Σ_q T_q^fold/q⁴]
    = (E_g²/2)Σ_2 + (R²(n+1)²/8)Σ_4.                                                        (star)
```
Verified at all 54 grid points (V9: `C_2 ≤ (star)`).

**7. Corollary and `K_2`.** `Σ_4` converges (`S_p/p⁴~ln p/p³`, `T_q/q⁴~ln q/q³`), bounded
by `ub_p4+ub_q4` (script). For `Σ_2`: with U-L2, `Σ_p S_p/p² ≤ (π²/4)Σ_p H_p/p ≤
(π²/4)·½ln²(n+1)+O(ln n) = (π²/8)ln²(n+1)+O(ln n)`; with the `T_q` bound,
`Σ_q T_q^fold/q² ≤ (8π²/3)·½ln²(n+1)+O(ln n) = (4π²/3)ln²(n+1)+O(ln n)`. Hence
`Σ_2 ≤ (π²/8+4π²/3)ln²(n+1)+O(ln n) = (35π²/24)ln²(n+1)+O(ln n)`, and
`(E_g²/2)Σ_2 ≤ (35π²/48)E_g²ln²(n+1)+O(E_g²ln n)`, i.e. `K_2 = 35π²/48 = π²/16+2π²/3 ≈ 7.1966`.
The R-term: `R²(n+1)² ≤ (16/(cn))²·4n² = 1024/c²` for `n≥1` (since `(n+1)²≤4n²`), so
`(R²(n+1)²/8)Σ_4 ≤ (128/c²)(ub_p4+ub_q4) = K_0(c)`, independent of `n`. This `K_0` matches
the script's `explicit_bound` (`K0=(128/c²)(ub_p4+ub_q4)`, line 304). Verified (V9:
`C_2 ≤ explicit` at all 54 points).

**8. Why this is sub-polynomial and where the growth sits.** For fixed `(c,b)`, `E_g` and
`K_0(c)` are `n`-independent; the only `n`-growing factor is `ln²(n+1)`. The growth is
**entirely** in the lattice-end data `E_g` (the `O(n/q)` boundary Abel term of §1–2); the
interior (R-)term is `n`-uniform because `R=O(1/(cn))` cancels the `(n+1)²` factor. This
realizes the appH L3206 dichotomy ("located in the boundary data of `g` at the two
lattice ends, and not in the smoothness class") for the tanh family, and follows the
granting lead: the bound gains from the interior being controlled (`R=O(1/n)`), not from
the ends vanishing (they do not — `E_g≠0` but is exponentially small).

**9. Numerical growth data (V10) — measurements, not proof; discrepancies with item-229.**
Fitted exponents of `C_2(n)` at `c=1/4`: `b=0.05` → `−0.683` (n=16..128); `b=0.10` →
`−0.335` (n=16..128), `+0.083` (n=64..1024); `b=0.20` → `+0.218` (n=16..128); sharp →
`+0.410` (n=32..256). item-229 (appH L3157–3159) records `−0.24, −0.01, +0.13` for
`b=0.05,0.1,0.2` (δ_s=n/4, n≤128), sharp `+0.46..+0.53`, and states the sequence is
**non-monotone** (L3158). The differences are fit-range sensitivity (the `n=16` point is
an outlier: `2.396·10⁻⁴` vs `6.98·10⁻⁵` at `n=32` for `b=0.1`); over the direct
comparison range `n=64..1024` the `b=0.1` exponent is `+0.083`, within 0.1 of zero and
consistent with item-229's `−0.01`. The sharp/smooth ratio reproduces item-229
(`C_2_smooth/C_2_sharp ≤ 10⁻³`: `1.62·10⁻⁴, 1.22·10⁻⁴, 1.37·10⁻⁴` at `n=32,64,128`).
**The theorem is exponent-independent** — it is a rigorous bound, not a fit — so these
discrepancies do not affect it; they are reported for honesty and because item-229's own
text records the non-monotonicity.

**10. Counterexample teeth (V11).** (a) **Sharp** family: `R=O(1)` (measured `R=4.0`, not
`O(1/n)`), so the tanh-class hypothesis fails and (star) degrades to **polynomial** `n²`
(the `R²(n+1)²` term grows); the sub-polynomial conclusion is specific to `R=O(1/(cn))`
families — the hypothesis is load-bearing. (b) **Compact C²-step** family (item-231):
`E_g=0` by the strictly-interior-collar hypothesis, so the `E_g²ln²` term vanishes and the
bound reduces to `K_0(c)` (n-uniform) — recovering the item-231 structure with the
tightened U-L2 constant. (c) **Endpoint isolation**: `C_2^end/(E_g²ln²n)` stays `O(1)`
(`7.1·10⁻⁴…3.2·10⁻³`), confirming the leading coefficient structure (the measured constant
is below the proven `35π²/48`).

**Literature checked vs not verified.** No external literature is required: the result is
a self-contained derivation from the item-228/229/231 lattice machinery (discrete Abel
summation, concavity of `sin`, tanh asymptotics) plus standard inequalities. The
quasi-free comparison machinery named in the SME runner-up lead (relative entropy, Araki
bound; arXiv:2612.27574) is **not** used and **not** independently verified here; it is
recorded as a separate author-gated lead (frontier L5575, L5581(b)). No citation is added
to the manuscript by this package.

## Claim classification

| # | Claim | Class |
|---|-------|-------|
| 1 | Two-fold Abel identity (boundary + interior split of `ĝ`) | established derivation (V1–V4, machine precision) |
| 2 | Envelope `|G(q)|≤E_g(n+1)/(2q)+R(n+1)²/(4q²)` | established derivation (§2) |
| 3 | `‖Dχ‖_∞≤1/(2cn)`, `‖D²χ‖₁≤2/(cn)`, `‖D²h‖₁≤4/(cn)` | established derivation (§3, V8) |
| 4 | `‖Dh‖₁≤2TV(χ)≤2` | established (item-231 L3197, re-verified V8) |
| 5 | `D²(h²)[y]=Dh[y]²+Dh[y+1]²+2h[y+1]D²h[y]` | established identity (item-231 L3195, re-verified V1–V4) |
| 6 | `‖D²g‖₁≤12/(cn)`, `E_Dg≤4/(cn)`, `R≤16/(cn)` | established derivation (§3, V8) |
| 7 | U-L2: `S_p≤(π²p/4)H_p` (tightens item-231 `πpH_p`) | established derivation (§5, V5–V6) |
| 8 | `T_q≤(2π²/3)q+(8π²/3)q(1+ln(q/2))`, `T_ref≤r⁵θ⁴/32` | established (item-231 L3192, cited; re-verified V7) |
| 9 | Main bound (star): `C_2≤(E_g²/2)Σ_2+(R²(n+1)²/8)Σ_4` | established derivation (§6, V9 all 54 points) |
| 10 | Corollary: `C_2≤(35π²/48)E_g²ln²(n+1)+O(E_g²ln n)+K_0(c)`, `K_2=35π²/48`, `K_0=(128/c²)(ub_p4+ub_q4)` | established derivation (§7, V9) |
| 11 | `E_g` bounded uniformly in `n` for fixed `(c,b)` | established derivation (§4, V8) |
| 12 | `C_2(n)=O(ln²n)` sub-polynomial at fixed `(c,b)` | **established derivation (main result)** |
| 13 | `E_g ~ e^{-(1−2b)/c}` exponentially small in `1/c`, `b<1/2` | established derivation (tanh asymptotics); strengthening, not load-bearing |
| 14 | V10 fitted growth exponents | **numerical measurement, conditional** (not proof; fit-range sensitive; §9) |
| 15 | Sharp-region tension (does the dictionary consume smoothed regions?) | unresolved (separate edge `next_3`; appH L3164 conditional) |
| 16 | Convergence of `C_2(n)` + identification of the limit | unresolved (next step feeding `ass:dictionary`) |
| 17 | Derivation of `ass:dictionary` (Problem A target) | unresolved (this package does not address it) |

## Proposed changes

**File: `chapters/appH-microscopic-proofs.tex`** — one purely additive insertion.

**Anchor (quoted, confirmed unique by the generator).** The paragraph header at appH
L3208:
```latex
\paragraph{Overall sign of the tree-level transfer of the quartic term on a constant background (not closure).}
```
The generator asserts this anchor occurs exactly once and is preceded by `CRLF CRLF`.

**Insertion point / boundary.** The payload is spliced **before** the anchor
(`splice_before`). The text immediately above (item-231, appH L3206) ends
"…and nothing here closes Problem~A. PROGRAMME CONDITIONAL." followed by one blank line;
the payload is its own paragraph ending "…PROGRAMME CONDITIONAL." plus the closer blank
line. After splicing: item-231 paragraph, blank, **payload paragraph**, blank, "Overall
sign" paragraph. Generator report: anchor PRE line 3208 → POST line 3230; payload POST
lines 3208–3229.

**What is kept.** The entire item-228/229/231 text and everything from the anchor onward
are **unchanged**. No existing sentence is edited, removed or replaced.

**Stale passages elsewhere.** **None.** Two existing scope statements bear on the
insertion and remain accurate because each is a *self-description* of its own paragraph,
not a claim about the whole manuscript:
- appH L3165 (item-229): "None of this controls the growth, derives a bound or a
  cancellation mechanism … and closes nothing in Problem~A." — still true of item-229
  (it derived no bound); the new paragraph downstream derives one. No falsehood.
- appH L3206 (item-231): "The bound is a statement about the compactly supported family
  defined above; it does not apply to the smooth profile of the preceding paragraph …" —
  still true; the new paragraph bounds the smooth profile, complementing (not contradicting)
  the compact-family bound. The dichotomy sentence at L3206 ("located in the boundary data
  of `g` at the two lattice ends") is the observation the new bound realizes.

No forward-reference edit to L3165/L3206 is proposed: the minimal accurate change is the
single insertion, and the new paragraph naturally follows and builds on item-231
(it says "as the preceding paragraph anticipated").

**Payload (fenced `latex`; this is the exact content of `payload_src_r1.tex`, LF/ASCII/
no-BOM, 3186 B; the integrator normalizes to CRLF).** Right-margin discipline: the only
display that could not fit a line (the two-fold Abel identity) is split with the book's
`aligned` pattern (appH L799–805); the compile certificate confirms 0 Overfull above 2pt.

```latex
\paragraph{A uniform sub-polynomial bound for the tanh smooth-cut family from the lattice-end data (not closure).}
Keep the box lattice, the regulator \(\Delta_\Pi\), the separation rule \(m=\max(1,\operatorname{round}(bn))\) and the closed form of the two preceding paragraphs, and take the smooth profile \(\chi_s[y]=\tfrac12(1-\tanh((y-n/2)/(cn)))\) at fixed physical width \(\delta_s=cn\), with \(g[y]=(\chi[y]-\chi[y+m])^2\) and \(N=n-m\). Define the lattice-end data \(E_g=g[0]+g[N-1]\), \(E_{\mathrm Dg}=|Dg[0]|+|Dg[N-2]|\) and \(R=E_{\mathrm Dg}+\|D^2g\|_1\). The two-fold Abel identity, exact for every \(g\) with no smoothness or support hypothesis, is
\[
\begin{aligned}
\hat g(q)&=\frac{g[N-1]w^N-g[0]}{w-1}-\frac{Dg[N-2]w^N-Dg[0]w}{(w-1)^2}\\
&\quad+\frac{1}{(w-1)^2}\sum_{y=0}^{N-3}D^2g[y]\,w^{y+2},\qquad w=e^{\mathrm i q\theta},
\end{aligned}
\]
where \(\hat g(q)=\sum_y g[y]w^y\) and \(G(q)=\operatorname{Im}[e^{\mathrm i q\theta(1+m/2)}\hat g(q)]\). Since \(|w-1|=2|\sin(q\theta/2)|\ge2q/(n+1)\) on \(1\le q\le n+1\), the envelope
\[
|G(q)|\le\frac{E_g(n+1)}{2q}+\frac{R(n+1)^2}{4q^2}
\]
holds on the folded range, and the reflection \(G(2(n+1)-q)=(-1)^{m+1}G(q)\) extends it. For the tanh class \(\|D\chi\|_\infty\le1/(2cn)\), \(\|Dh\|_1\le2\,\mathrm{TV}(\chi)\le2\) and \(\|D^2\chi\|_1\le2/(cn)\) give, through the exact identity \(D^2(h^2)[y]=Dh[y]^2+Dh[y+1]^2+2h[y+1]D^2h[y]\), the bounds \(\|D^2g\|_1\le12/(cn)\), \(E_{\mathrm Dg}\le4/(cn)\) and \(R\le16/(cn)\); the end data \(E_g=(\chi[0]-\chi[m])^2+(\chi[N-1]-\chi[n-1])^2\) is exponentially small in \(1/c\) for \(b<1/2\), because \(\chi\) approaches its endpoint values only exponentially away from the ramp. Combining the envelope with the triangle bound, the diagonal weight bounds \(S_p\le(\pi^2p/4)H_p\) and \(T_q\le(2\pi^2/3)q+(8\pi^2/3)q(1+\ln(q/2))\), and the reflection bound \(T_{2(n+1)-r}\le r^5\theta^4/32\), yields
\[
C_2(n)\le\frac{E_g^2}{2}\,\Sigma_2+\frac{R^2(n+1)^2}{8}\,\Sigma_4,\qquad \Sigma_k:=\sum_p\frac{S_p}{p^k}+\sum_q\frac{T_q^{\mathrm{fold}}}{q^k},
\]
the \(q\)-sums running over the folded range. Since \(\sum_pS_p/p^2\le(\pi^2/8)\ln^2(n+1)+O(\ln n)\) and \(\sum_qT_q^{\mathrm{fold}}/q^2\le(4\pi^2/3)\ln^2(n+1)+O(\ln n)\) while \(R^2(n+1)^2\le1024/c^2\), the right side is
\[
\frac{35\pi^2}{48}\,E_g^2\ln^2(n+1)+O\bigl(E_g^2\ln n\bigr)+K_0(c),
\]
with \(K_0(c)\) independent of \(n\). This is a sub-polynomial growth result for the smooth cut, uniform in the refinement at each fixed \((c,b)\), and it locates the growth entirely in the lattice-end data of \(g\), as the preceding paragraph anticipated. It is a bound on the growth of \(C_2\), not a proof of convergence and not an identification of a limit; the constants are explicit but loose numerically. It does not resolve the sharp-region tension, which remains conditional, and it does not treat \(b_2\neq0\) or orders beyond the first. It is a lattice-level statement about the matrix model of Definition~\ref{def:rhoD}; the passage to the dictionary of Assumption~\ref{ass:dictionary} and the status of the target in Section~\ref{sec:status-A} are untouched by it, and nothing here closes Problem~A. PROGRAMME CONDITIONAL.
```

**Payload machinery (package-321 pattern).**
- `payload_src_r1.tex` (LF/ASCII/no-BOM, 3186 B,
  sha256 `4e603445a9664c9eb12b33af3f4c08679d129a5db39b2e3a1f6c9b393016e310`).
- `make_payload_r1.py` (8678 B,
  sha256 `369965866c37cfdd07c2ff882cd3507bd83ed1eab73a88d2826eeadc2c9732d3`): pins PRE,
  loads the payload source, asserts LF/ASCII/no-BOM, converts via
  `payload_kit.to_crlf_payload`, runs `payload_kit.GuardConfig`/`check_payload`
  (`max_inline=90`, closure-check, escape-checks, token-counts, scoped
  process-language override `(?<!\{)round` permitting `\operatorname{round}(bn)`),
  runs the round-1 positive controls `r1_controls`, `escape_survival`, `splice_before`,
  byte accounting `len(post)==len(pre)+len(pay)`, and `compile_cert` out-of-repo.
- **Kit guards + positive controls (all FIRED; `output_payload_r1.txt`):**
  `CTRL-FIRED` closer / closer-count / closure-claim / process-language / new-label /
  escape-tail / inline-split / double-backslash-cmd / orphan-name / token-count;
  `CTRL322-FIRED` wrong-log2-coefficient (`35π²/48`→`35π²/24`), convergence-overclaim,
  wrong-R-bound (`12/(cn)`→`16/(cn)`), all 8 token pins, and the prose-word round-trip
  (researcher/gatekeeper/integrator/orchestrator/proposal/as proposed/this package/round/
  ROUND fire; `\operatorname{round}` and braced `{round` exempt — negative control
  `CTRL322-PASS` did NOT fire). `escape-survival`: identical backslash-command multiset
  (201 backslashes; item-144 guard).
- **Out-of-repo compile certificate (`CERT PASS`):** `rc=[0,0,0,0]`; undefined citations
  0, undefined references 0, multiply-defined 0; `bibtex Warning--: 0`; **Overfull hbox
  total 1, >2.0pt 0, max 0.245pt** (the pre-existing baseline box at appH L3205; the
  payload adds none); 712 pages; PDF probes
  `uniform sub-polynomial bound for the tanh smooth-cut family`→1,
  `sub-polynomial growth result for the smooth cut`→1, `lattice-end data`→3;
  `git diff --check` rc=0 with the injected trailing-space control **FIRED**; scratch
  trees removed.
- **Byte accounting (exact):** PRE 1811292 B + INS 3210 B = POST 1814502 B.
  PRE sha1 `f4f130e1afbcb35ac0be1d6b03c934ebee9630f4`;
  INS (CRLF payload) sha1 `fc706a40f83f5bef51eac023916ae78c6314457e`,
  sha256 `3de49b2de9925e36fe7d849485589865fa1795bb9c732c0f35785f5f8b5f4156`;
  POST sha1 `57a9dbf0b0adab8b9c025e4fc333a43f4ca2967f`,
  sha256 `cec237385f46ac44a11174ac63998359b809878ebb04d7066b739647171f226f`.
- **Labels verified** (0 undefined, 0 multiply-defined by the certificate):
  `def:rhoD`, `ass:dictionary`, `sec:status-A`. No new `\label` is introduced.

**Right-margin discipline.** The single over-long display (two-fold Abel identity)
overflowed by 40.29pt at the 407pt text width (7in - 0.9in - 0.45in). The diagnostic
`diag_overfull_322.py` (baseline vs spliced, out-of-repo; run pre-fix) localized it: the
baseline carries only the pre-existing 0.245pt box (appH L3205, the item-231 Psi display),
while the pre-fix spliced payload added the 40.29pt box at the Abel identity. The display
was split with `aligned` into two lines (~225pt and ~215pt). The post-fix certificate
confirms `Overfull hbox: total 1, > 2.0pt 0, max 0.245pt` - the payload adds no box above 2pt.

## Verification scripts

All under `proposals/322-a-smooth-cut-c2-subpoly-bound/`. Re-run with `python -I`
(isolated mode; the scripts are deterministic).

| script | size / sha256 | what it checks |
|--------|---------------|----------------|
| `c2_tanh_bound_322.py` | 26378 B / `ac202e6394c488242f41f64a0138fba4df1a77a05be3fae906cff71c99a0d893` | V0 analytic vs numeric eigendecomposition; V1–V4 exact identities (two-fold Abel, G-reduction, reflection, `D²(h²)`, trace==spectral, triangle bound); V5–V7 weight bounds (entrywise U-L2, `S_p`, `T_q`, `T_ref`); V8 tanh-class derivative + end-data bounds; **V9 main theorem** (star) and explicit bound at all 54 grid points; V10 growth measurement vs item-229; V11 counterexample teeth (sharp polynomial, compact `E_g=0`, endpoint isolation). |
| `make_payload_r1.py` | 8678 B / `369965866c37cfdd07c2ff882cd3507bd83ed1eab73a88d2826eeadc2c9732d3` | payload guards + positive controls + escape-survival + splice + out-of-repo compile certificate. |
| `diag_overfull_322.py` | (proposal folder) | baseline-vs-spliced Overfull \hbox localization, out-of-repo. |

**Reproduction pack.**

```
# 1. Math verification (expect EXIT=0, "All assertions passed.", "Done (V0-V11).")
cd C:/Users/redgi/Projects/namcg-lab@gpu
python -I proposals/322-a-smooth-cut-c2-subpoly-bound/c2_tanh_bound_322.py
```
Expected invariant outputs (from `output_r1.txt`, deterministic — re-run reproduced
byte-identical V9/V10/V11 lines):
- V9: `OK at all 54 grid points`; `C_2/(star) in [2.803e-04, 7.066e-03]`;
  `C_2/explicit in [2.964e-12, 4.896e-08]`; `K2 = 35 pi^2/48 = 7.1966`.
- V11(a) sharp: `R=4.000e+00` (O(1), hypothesis fails), `(star)` grows `1.1e+04→7.2e+05`.
- V11(b) compact: `E_g=0.000e+00`, `(star)≈6.5e+02…7.0e+02`, `explicit=1.5916e+05`.
- V11(c): `C_2^end/(E_g^2 ln^2 n)` stays `7.1e-4…3.2e-3` (O(1)).

```
# 2. Payload generator + certificate (expect EXIT=0, "CERT PASS")
python -I proposals/322-a-smooth-cut-c2-subpoly-bound/make_payload_r1.py
```
Expected invariant outputs (from `output_payload_r1.txt`): all `CTRL-FIRED`/`CTRL322-FIRED`
lines; `escape-survival … (201 backslashes)`; `PRE sha1 f4f130e1… 1811292 B`;
`INS sha1 fc706a40… 3210 B`; `POST sha1 57a9dbf0… 1814502 B`;
`Overfull hbox: total 1, > 2.0pt 0, max 0.245pt`; `Output written: 712 pages`;
probes `1 / 1 / 3`; `git diff --check rc=0` + control `FIRED`; `CERT PASS`.

```
# 3. Overfull diagnostic (expect base >2pt 0; splice >2pt 0 after the aligned fix)
python -I proposals/322-a-smooth-cut-c2-subpoly-bound/diag_overfull_322.py
```

**Parameter coverage / teeth (item-117 lesson).** The grid is `n∈{32,64,128,256,512,1024}`,
`c∈{0.1,0.25,0.5}`, `b∈{0.05,0.1,0.2}` (54 points), and V11 supplies three
counterexample teeth: the sharp family falsifies the `R=O(1/(cn))` hypothesis (bound goes
polynomial), the compact family sets `E_g=0` (bound goes n-uniform), and endpoint
isolation confirms the `E_g²ln²n` leading structure. The script asserts the (star) and
explicit bounds at **every** grid point, not a default.

## Decisions Taken

1. **Route: the tanh-family lattice-end-data bound (granting lead (a)), not the SME
   runner-up quasi-free machinery.** Reason: lead (a) (review-r6 L106 avenue 1) targets
   exactly this edge's object and the appH L3206 dichotomy, and yields a positive
   derivation-grade result; the SME runner-up (frontier L5575) is author-gated, the SME
   itself calls its expected outcome "a conditional sharpening, not a discharge," and it
   imports external machinery this self-contained derivation does not need. Rejected:
   waiting on the author-gated lead; importing arXiv:2612.27574 (not independently
   verified, not required).
2. **Bound the closed form, do not change the cut profile.** This edge bounds the
   item-228/229 closed form for the existing tanh profile; it is **not** the sibling
   `compact-support-profile-fixed-width` edge (a different profile). Kept distinct per
   frontier L5573/L5602 (never merged).
3. **Tighten U-L2 to `S_p≤(π²p/4)H_p`.** Reason: the sharper concavity bound
   `sin(iθ/2)≥iθ/π` gives `W≤π²p²/(4i(i+p))` directly; it is `π/4≈0.785` times item-231's
   `πpH_p` and feeds the `K_2=35π²/48` coefficient. Rejected: keeping the looser
   `πpH_p` (would give `K_2=(π/2+…)` and a looser corollary). Verified entrywise (V5–V6).
4. **`R`-term constant `1024/c²` (not `256/c²`).** Self-check during drafting caught
   that `R≤16/(cn)` gives `R²(n+1)²≤(256/c²)(1+1/n)²≤1024/c²` for `n≥1`; the naive
   `256/c²` would require `(n+1)²≤n²` and is false. The script's `K_0=(128/c²)(ub_p4+ub_q4)`
   already encodes `1024/c²` (`128=1024/8`); the payload prose was corrected to match
   before submission. This is the numerical-factor check the dispatch requires.
5. **Split the two-fold Abel display with `aligned`.** Reason: the single-line display
   overflowed by 40.29pt (right-margin discipline); `aligned` is the book's established
   multi-line pattern (appH L799–805) and keeps the identity exact. Rejected: moving the
   `w=e^{iqθ}` definition to prose (still ~30pt margin — too tight); `multline` (odd
   first/last alignment for a single equation).
6. **No status/priority/completion label change; no definition/assumption/scope change.**
   The package adds a result paragraph only. The edge-discharge decision is left to the
   planner/author (see Status-label recommendation), mirroring how package-321's discharge
   was routed (frontier L5610).
7. **Report the V10/item-229 exponent discrepancies rather than reconcile them.** Reason:
   the theorem is exponent-independent; the discrepancies are fit-range sensitivity on a
   sequence item-229 records as non-monotone (appH L3158). Hiding them would violate
   evidence-over-elegance.

## Milestone assessment

**No milestone trigger claimed; PROGRESS improving.** The result is a rigorous
derivation discharging the rank-1 edge's success criterion (sub-polynomial growth for the
smooth cut) — a gating **sub-lemma** of the first-order Gaussian chain, derived from the
matrix (lattice) theory without new unsupported inputs. It is **not** the
matrix-to-dictionary map (trigger 1's example for Problem A), does **not** derive
`ass:dictionary`, does **not** prove convergence, and does **not** close Problem A or the
edge (discharge is the planner's/author's call). Prior `C_2`-bound packages (317, 318, 321)
were each `MILESTONE none`. If the gatekeeper considers a rigorous growth bound for the
smooth cut to be "an important remaining step derived from the matrix theory" (trigger 1,
"illustrative, not exhaustive"), it could be marked a candidate; I flag that possibility
but do not assert the bar, consistent with the instruction not to inflate. No trigger 2/3/4/5
applies (no no-go, no merged-claim error, no label change, no core/scope change).

## Status-label recommendation

**None. No manuscript status, priority or completion label is changed or proposed.**

Critical-path list re-derived live from ch17 L713–751 and the problem-ledger appendix:
the label *Completed infrared derivation (matrix-derived)* requires all of **A, B, C, D1,
E, F, G-derived, N** DERIVED (ch17 L720–751); H, I, J are optional within their scopes
(ch17 L705; CLAUDE.md rule 1). This package touches no item's label. Problem A remains
**OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL** (appH
L16–17, re-read live).

**For the planner's record only (not a manuscript label, not proposed by me):** the frontier
edge `A.omega-eps-C2-spectral-bound-or-nonconvergence` is `state_post331: untried`. This
package is the first attempt and supplies a sub-polynomial growth result satisfying the
second `requires_symbols` disjunct. Whether that **discharges** the edge (state →
attempted-partial/consumed) or leaves it open pending convergence + limit identification
is the planner's and author's call, exactly as package-321's compact-family discharge was
routed (frontier L5610: "the planner and the author's call"). I make no frontier edit and
no label edit.

## Author decision needed

**None.** The package changes no definition, assumption, scope statement, status passage,
priority or completion label; it introduces no core change and makes no critical-path
dependency optional. The only open call — whether the sub-polynomial bound discharges the
frontier edge — is a planner/author planning decision recorded above, not a manuscript
label/scope/core change, and is therefore not flagged here.

## Remaining open step

This bound is a sub-lemma in the first-order Gaussian chain; it does **not** close
Problem A's original target (`ass:dictionary` derived, or the chains re-derived without
it). What would still be needed:
1. **Convergence + identification of the limit** of `C_2(n)` (the bound gives growth, not
   a limit). This is the continuum question (review-r4 L195; avenue 2 at review-r6 L106):
   convergence plus limit identification is "the next step that would actually feed
   `ass:dictionary`", recorded as a lead on `A.omega-eps-continuum-regulator` (frontier L5611).
2. **Sharp-region admissibility** — whether `ass:dictionary` consumes smoothed regions
   (appH L3164, conditional). Separate edge `A.omega-eps-admissible-regions-reading`
   (`next_3`); a bound proved for a smoothed region could sit outside what the dictionary
   consumes until this is resolved.
3. **The gating matrix-to-modular map** — the derivation of `ass:dictionary` (route (a))
   or re-derivation of the chains without it (route (b)), with its Presentation-A carrier
   sub-problems (appH L3557–3590). None of the three is addressed by this package; per
   frontier L5612/review-r4 L201, none of the `C_2`-bound avenues "transfers to the
   gating matrix-to-modular map."

## Special instructions for the gatekeeper

**Scope limits — what must NOT be asserted from this package:**
- That `C_2(n)` **converges**, or that a **limit** is identified. The result is an upper
  bound on growth (`O(ln²n)`), explicitly "not a proof of convergence and not an
  identification of a limit."
- That the **edge is discharged/closed/consumed**, or any frontier state change. The
  sub-polynomial bound satisfies the second `requires_symbols` disjunct; discharge is the
  planner's/author's call.
- That **Problem A** is advanced toward DERIVED, or that `ass:dictionary` is derived. The
  payload states "nothing here closes Problem~A"; the bound is a chain sub-lemma.
- That the bound is **tight**. (star) is loose by ≈140–3600×, the explicit form by ≈10⁷–10¹¹×;
  it "settles the growth class, not the rate" (cf. item-231's seven-orders looseness).
- That the result is **uniform in `c`**: `K_0(c)=128/c²·Σ_4` blows up as `c→0`; the
  sub-polynomial conclusion is at each **fixed** `(c,b)`.
- That it applies to the **sharp** cut or to `b_2≠0` or beyond first order. The sharp
  family falsifies the `R=O(1/(cn))` hypothesis (V11a); the payload scopes to `b_2=0`,
  first order.

**What to re-check (re-derive independently):**
- The `K_2=35π²/48=π²/16+2π²/3` arithmetic and the `Σ_2` logarithmic bounds
  `(π²/8)ln²` and `(4π²/3)ln²` (§7).
- The **`R`-term constant `1024/c²`** (§7, Decisions 4): `R≤16/(cn)` ⇒
  `R²(n+1)²≤(256/c²)(1+1/n)²≤1024/c²` for `n≥1`; confirm this matches the script's
  `K_0=(128/c²)(ub_p4+ub_q4)` and that no residual `256/c²` remains in the payload.
- U-L2 (`S_p≤(π²p/4)H_p`): the `W≤π²p²/(4i(i+p))` chain and `Σ1/(i(i+p))=H_p/p` (§5).
- The tanh-class bounds, especially `‖D²χ‖₁≤2/(cn)` via `‖D²χ‖₁≤2a∫|χ̄''|` and
  `∫₀¹|χ̄''|dx=1/c` (§3) — the continuum-scaling constant.
- The two-fold Abel identity (§1) and the envelope (§2), and that the (star) reduction
  (star)→explicit uses `(a+b)²≤2a²+2b²` and `R²(n+1)²≤1024/c²` (§6–7).
- The V10/item-229 exponent discrepancies (§9) are honestly reported and do not enter the
  theorem.
- The certificate: 0 undefined/multiply-defined refs, 0 Overfull above 2pt (only the
  pre-existing 0.245pt baseline box), byte accounting `1811292+3210=1814502`, and that
  the `aligned` split renders the identity exactly.

**Not claimed:** any status/priority/completion change; any definition/assumption/scope
change (protocol 3(c) not triggered); any convergence, limit, discharge, or Problem-A
closure. Spacetime remains emergent throughout (lattice matrix-model statement only).