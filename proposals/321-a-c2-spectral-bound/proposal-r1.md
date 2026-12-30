# Proposal 321-a-c2-spectral-bound, round 1

## Result

This package derives an **exact lattice factorization** of the first-order
mean-number coefficient `C_2` of the quasi-free state `omega_eps` under a
region-cut refinement, and uses it to **isolate the single analytic property
that decides convergence**: the decay of one discrete sine transform `G` of the
profile difference `g[y] = (chi_y - chi_{y+m})^2`. The growth question for
`C_2` under lattice refinement reduces, exactly, to whether `G` decays
exponentially or polynomially.

On top of this reduction the package records:

- **CONDITIONAL (numerical, d=1):** the analytic `tanh` global-ramp profile
  family gives a convergent `C_2` (values ~1e-4 at n=64..512, tracking a stable
  continuum value 1.03e-4), while the sharp region cut and the compact-support
  profile both **diverge** (fitted exponent +0.3 to +1.0). The band
  decomposition shows the growth is carried by the low-r (UV/IR) bands -- the
  lowest Laplacian mode paired with high modes -- and that the analytic profile
  empties those bands (weight 0.000) while concentrating 0.94 in the two
  highest (adjacent-mode, r near 1) bands.
- **RECORD (bounded negatives, not headlines):** (i) the hypothesis class of
  arXiv:2609.10840 does **not** match `omega_eps` (its states are pair-mode
  exponential generators with a built-in `(p,+)/(p,-)` pairing; `omega_eps` is
  `O_eps = exp(eps Xi)` with `Xi = [T, chi]` a general real antisymmetric
  matrix, no pair-mode structure) -- the geometric-independence/tail machinery
  does not apply; (ii) the compact-support-profile premise recorded in
  review-r2 of package 318 (avenue 1) is **falsified** by computation: the
  compact profile grows like the sharp cut, not near zero, and raising the
  smoothness class to C^inf does not rescue it.

**No manuscript payload is shipped this round.** The rigorous lattice-level
uniform bound (the exponential-decay / Riemann-sum / analyticity control that
would turn the conditional `tanh` convergence into a theorem) is **not
attempted**; it is the named open step. The package **closes nothing** in
Problem A. Problem A remains OPEN / CRITICAL PATH for the matrix-derived label /
PROGRAMME CONDITIONAL.

## Target and status

- **Problem:** Problem A, the infrared dictionary (Assumption `ass:dictionary`).
- **Exact current status (re-derived from the live source, not from any prior
  proposal):** `chapters/appH-microscopic-proofs.tex`, `sec:status-A`
  (lines 16-17): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived
  label. Completion: PROGRAMME CONDITIONAL." `chapters/ch17-agenda.tex` line 388:
  "OPEN; CRITICAL PATH for the matrix-derived label." Both anchors were
  re-read this session and are live.
- **Original target:** derive Assumption `ass:dictionary` -- specify the
  Hilbert space, the Weyl map, the continuum limit, and the error at each order
  in Theta for the map `[X_hat_mu, Phi] <-> i Theta_{mu nu} D^nu Phi` plus
  higher-derivative corrections -- **or** re-derive the other critical-path
  chains without invoking it. The first-order part of this target requires a
  bound, a convergence statement, or a sub-polynomial-growth statement for the
  eps^2 mean-number coefficient `C_2` of `omega_eps` under lattice refinement,
  for an explicitly stated smooth-cut family; and the spectral-distribution /
  fitted-exponent link is currently **NOT ESTABLISHED**.
- **Dependencies / gating (re-derived, ch17 lines 691-693):** "A derivation of
  B or F that still invokes Assumption `ass:dictionary` is DERIVED only after
  Problem A is." This growth control gates the whole first-order Gaussian chain
  (ledger items 227-229). No upstream gating problem blocks this edge; the edge
  is itself on the gating chain.
- **Classification of this package:** PROGRAMME-CONDITIONAL. It derives an exact
  algebraic reduction and conditional numerical evidence; it derives neither a
  rigorous bound nor a proof of divergence, so it closes no part of the
  original target.

Critical-path problems at the current full-GR / matrix-derived scope (from
ch17 and the problem-ledger appendix): A, B, C, D1, E, F, G-derived, N. H, I,
J remain optional within their stated scopes. No label is changed here.

## Source reading

**digest + targeted reads.** `scratch/digest.md` was read first (compact
digest; `chapters/` clean, `dirty-chapters: no`; head d7b6931). Targeted reads,
all in full for the passages relied on:

- `chapters/appH-microscopic-proofs.tex`: `sec:status-A` (L13-20, re-read this
  session); the Gauss-law / `alpha_eps` paragraphs and the first-order lift
  paragraph (L3089-3122); the closed-form paragraph (L3124-3145); the
  smooth-profile paragraph (L3147-3165); the Missing step (L3516-3546); the
  item-230 payload (L3548-3549); `sec:status-B` heading (L3551).
- `chapters/ch17-agenda.tex`: Problem A entry (L387-409, re-read); the gating
  relation (L691-693, re-read); the completion-criterion items (L720-752).
- `reports/ledger.md` L9790-9927: live-series items ## 220-230 (two ordinal
  series exist; the live one restarts at "## 195"). Item 227 = package 316,
  228 = 317, 229 = 318, 230 = 320. Item 228 records the four-fold closed form
  and the bounded no-cancellation; item 229 records the smooth `tanh` cut and
  review-r2's ranked relaxations (avenue 1 = compact-support profile).
- `reports/graph/frontier.yaml`: edge
  `A.omega-eps-C2-spectral-bound-or-nonconvergence` (chain 4 rank 1).
- `reports/sme-scout-20261229-1113.md`: routes R1-R4; R1 = this edge (TOP).
- `proposals/318-a-smooth-boundary-cut-growth/`: `smoothcut_318.py`,
  `r2_limit_318.py`, `r2_growth_318.py`, `review-r2.md`.
- `proposals/317-shale-closed-form-growth-control/closedform_317.py`;
  `proposals/316-omega-eps-quasi-free-state/scale_316.py`.

No file was unreadable. No full scan was performed (not required: this package
changes no definition, assumption, scope statement or status passage, and the
digest is current).

## Research and reasoning

### Setup (fixed by packages 316-318, re-used unchanged)

d-dimensional box lattice, n sites per axis, spacing a = 1/n, physical box of
size 1. The modular operator is `Delta_Pi` = the d-fold Kronecker product of the
1-d tridiagonal(2,-1) graph Laplacian of size n (positive definite). Its
eigenvalues and eigenvectors are

    lambda_k = 2 - 2 cos(k theta),  theta = pi/(n+1),  = 4 sin^2(k theta/2),
    v_k(y)   = sqrt(2/(n+1)) sin(k theta (y+1)),   k = 1..n,  y = 0..n-1.

The region cut is a real function chi[y] on the sites. The first-order generator
is `Xi = [T, chi]` with the weight/shift `w[y] = -(1/2)(chi[y] - chi[y+m])` and
`T[y, y+m] = T[y+m, y] = w[y]`; explicitly
`Xi[y, y+m] = +(1/2)(chi_y - chi_{y+m})^2` and `Xi[y+m, y] = -(...)`. The
separation is `m = max(1, round(b n))` for a fixed physical separation
b in {0.05, 0.1, 0.2}. The eps^2 mean-number coefficient is

    C_2 = lim_{eps->0} S(eps)/eps^2
        = (1/2) sum_{i<k} W(lambda_i/lambda_k) |Xi_ik|^2,
    W(r) = (1 - sqrt(r))^2 / sqrt(r).

This is the four-fold closed form of ledger item 228 (valid for every real
antisymmetric `Xi = [T, chi]` and every positive-definite `Delta_Pi`; `C_2 >= 0`
with equality iff `[Delta_Pi^{1/2}, Xi] = 0`). The weight `W(r)` blows up as
r -> 0: this is the UV/IR mechanism that drives growth.

Three cut families are compared, all at the same physical separation b:

1. **sharp** region cut: `chi[y] = 1` for `y < n//2`, else 0.
2. **tanh** (analytic global ramp, ledger item 229):
   `chi_s[y] = (1/2)(1 - tanh((y - n/2)/delta_s))` with `delta_s = c n`.
3. **compact-support (NEW, this package):** exactly 1 to the left of a collar,
   exactly 0 to the right, with a C^inf smooth-step transition inside a collar
   of width `delta_s = c n`. Concretely `chi[y] = 1` for `y < y0`,
   `S((y1 - y)/delta_s)` for `y0 <= y <= y1`, `0` for `y > y1`, with
   `y0 = n/2 - delta_s/2`, `y1 = n/2 + delta_s/2`, and `S` the C^inf smooth step
   built from the bump `phi(u) = exp(-1/(u(1-u)))` (`S(0)=0`, `S(1)=1`, all
   derivatives vanish at the ends). A C^1 variant `3t^2 - 2t^3` is used as a
   smoothness-class control.

### The exact lattice factorization (ESTABLISHED identities E1-E3)

The point of the package is that `C_2` is not an irreducible two-index object
once the Laplacian eigenbasis is used. Write the eigenvector Wronskian

    Wron_ik(y) := v_i(y) v_k(y+m) - v_k(y) v_i(y+m).

**E1 (Wronskian factorization).** With `u_t(y) = (y + 1 + m/2) theta`,

    Wron_ik(y) = (2/(n+1)) [ sin((i-k) u_t) sin((i+k) m theta/2)
                              - sin((i+k) u_t) sin((i-k) m theta/2) ].

Derivation: expand `sin(i u) sin(k(u+m theta)) - sin(k u) sin(i(u+m theta))`
with product-to-sum, substitute `u = u_t - m theta/2`, and group the four
cosines into two `cos(X-Y) - cos(X+Y) = 2 sin X sin Y` pairs. The identity is
antisymmetric under `i <-> k`, as it must be. Verified numerically to
machine precision (max abs error 6.4e-16) at eight off-default `(n, m, i, k)`
pairs including `n = 17, 25` (odd), `m = 2, 9`, and extreme mode pairs
`(1, n-1)`.

**E2 (Xi factors through one sine transform).** Let `g[y] = (chi_y - chi_{y+m})^2`
and define the discrete sine transform

    G(q) := sum_{y=0}^{n-m-1} g[y] sin(q u_t(y)).

Then, since `Xi_ik(n) = (1/2) sum_y g[y] Wron_ik(y)`,

    Xi_ik(n) = (1/(n+1)) [ sin((i+k) m theta/2) G(i-k)
                            - sin((i-k) m theta/2) G(i+k) ].

So every matrix element of the generator is a fixed linear combination of the
two sine transforms `G(i-k)` and `G(i+k)` of the **single** profile-difference
sequence `g`. Verified numerically (worst relative error 8.9e-13) at four
(n, m, c) combinations and four mode pairs each.

**E3 (weight identity).** For `r = lambda_i/lambda_k`,

    W(r) = (1 - sqrt(r))^2 / sqrt(r) = (sqrt(lambda_i) - sqrt(lambda_k))^2
           / sqrt(lambda_i lambda_k).

On the box lattice `sqrt(lambda_k) = 2 sin(k theta/2)`, so

    W = (sin(i theta/2) - sin(k theta/2))^2 / (sin(i theta/2) sin(k theta/2)).

In the continuum `lambda_k = (pi k)^2` this becomes the clean form

    W((i/k)^2) = (k - i)^2 / (k i).

Verified exactly on the lattice at n = 16, 32, 64 and in the continuum limit.

**The reduction (the derivation-grade input).** Combining E1-E3 with the closed
form, `C_2` is controlled by the magnitude of `G(q)` -- the discrete sine
transform of the profile difference `g = (chi_y - chi_{y+m})^2`. The growth
question under refinement therefore reduces to a **single, named analytic
property**: the decay of `G`. If `g` (hence `G`) decays fast enough (exponentially,
or fast enough polynomially with the `1/(n+1)` and `W` factors) the sum
converges; if `g` has polynomial-tail weight at the mode resolutions that `W`
amplifies, `C_2` grows. This is exactly the property that distinguishes the
convergent `tanh` family from the divergent sharp/compact families, and it is
the property a future rigorous bound must control. It is the object the open
step (below) must bound.

### Numerical evidence (CONDITIONAL)

All numbers below are produced by the three scripts in this folder (see
Verification scripts); none is copied from an earlier proposal. d = 1.

**Growth of C_2 under refinement** (`explore_321.py`, `investigate_321.py`;
fitted exponent alpha from a log-log fit over n = 32..256):

| family | b | alpha | C_2 range |
|---|---|---|---|
| sharp | 0.05 | +0.486 | 2.69e-1 -> 1.02e0 |
| sharp | 0.10 | +0.445 | 2.93e-1 -> 1.01e0 |
| sharp | 0.20 | +0.432 | 2.84e-1 -> 9.47e-1 |
| compact c=0.10 | 0.10 | +0.992 | 1.74e-2 -> 8.38e-1 |
| compact c=0.25 | 0.10 | +0.318 | 2.49e-1 -> 6.92e-1 |
| compact c=0.50 | 0.10 | +0.495 | 2.17e-1 -> 8.75e-1 |
| tanh c=0.25 | 0.05 | -0.021 | ~1e-6..1e-5 |
| tanh c=0.25 | 0.10 | +0.023 | ~1e-4 |
| tanh c=0.25 | 0.20 | +0.073 | ~1e-3 |

The compact-support profile grows with a fitted exponent in **+0.3 to +1.0**
(the range across b and c), i.e. it diverges on the tested range; the sharp cut
diverges with alpha ~ +0.43 to +0.49; the analytic `tanh` family has alpha
within +0.1 of zero and values of order 1e-4 or smaller.

**tanh convergence** (`investigate_321.py`, Q2, b = 0.1, c = 0.25):

    n = 64 : C_2 = 7.335448e-05
    n = 128: C_2 = 1.085905e-04
    n = 256: C_2 = 1.097486e-04
    n = 512: C_2 = 1.009657e-04

which tracks the continuum-limit value computed independently (Q3):

    C_2_cont(tanh, K=150) = 1.024455e-04
    C_2_cont(tanh, K=300) = 1.028729e-04
    C_2_cont(tanh, K=600) = 1.030974e-04

stable across mode cutoffs K. The compact family over the same range diverges:
n = 64: 5.13e-1, n = 128: 5.73e-1, n = 256: 6.92e-1, n = 512: 8.51e-1.

**Band decomposition** (`investigate_321.py`, Q1; C_2 split into log bins of
r = lambda_i/lambda_k, low-r = UV/IR side first):

    n=128, b=0.1, m=13:
      sharp    C_2=1.5874  bands 0.242 0.147 0.222 0.199 0.123 0.068
               top blocks (1,10)(1,8)(1,12)(1,6)(1,30)
      compact  C_2=1.1461  bands 0.176 0.128 0.286 0.174 0.151 0.085
               top blocks (1,14)(1,11)(1,12)(1,5)(1,9)
      tanh     C_2=2.17e-4 bands 0.000 0.000 0.000 0.061 0.395 0.544
               top blocks (1,4)(2,5)(1,2)(3,6)(1,6)

The same picture at n = 256 (sharp C_2 = 2.03, compact 1.38, tanh 2.20e-4 with
bands 0.000/0.000/0.000/0.058/0.385/0.557). The mechanism is now explicit:
**growth is carried by the low-r (UV/IR) bands -- the lowest Laplacian mode
(i=1) paired with high modes, where `W(lambda_1/lambda_k) ~ k` grows** -- and
the analytic `tanh` global-ramp profile empties the three lowest bands (weight
0.000) and concentrates 0.94 of `C_2` in the two highest (adjacent-mode, r near
1) bands, while the sharp and compact families populate the low-r bands and
grow. The band weight is stable under refinement (n = 128 vs 256), so this is a
structural feature of the profile class, not a finite-size artifact.

**Smoothness-class control** (`explore_321.py`, check 4): the C^inf compact
profile and the C^1 step profile differ by relative 0.314, 0.303, 0.269 at
n = 32, 64, 128. Raising the smoothness class from C^1 to C^inf changes `C_2`
by ~30% but does **not** remove the growth. The divergence of the compact family
is therefore **not** a Fourier-tail / smoothness effect; it is carried by the
band structure (the low-r bands), which the smoothness class does not touch.

### Avenue 2: arXiv:2609.10840 hypothesis-class mismatch (RECORD, bounded)

The scout (R1) named arXiv:2609.10840 (Coudreuse-Rademacher-Tse) as a possible
route: particle number of lattice bosonic quasi-free states as an infinite sum
of independent geometric random variables, with exponential tails and a CLT at
vanishing lattice spacing. **The scout had not fetched the body; this session
did (via ar5iv), and the hypothesis class does not match.**

The paper's states are `Psi_nu = exp(A_nu) Omega` with
`A_nu = sum_p nu_p [a*_{(p,+)} a*_{(p,-)} - a_{(p,+)} a_{(p,-)}]`,
`nu in l^2_R(Lambda)`, on a lattice with a built-in `(p,+) <-> (p,-)` mode
pairing. Theorem 2.4 splits the particle number into independent geometric
variables `G_p ~ Geo(sech^2 nu_p)` **because the generator is a sum of
commuting site-local pair terms in the mode basis**. NAMCG's `omega_eps` is
`O_eps = exp(eps Xi)` with `Xi = [T, chi]` a general real antisymmetric matrix
with **no pair-mode structure**; its mean number is computed in the `Delta_Pi`
eigenbasis, where `O_eps` is dense. The geometric-independence / exponential-tail
machinery does not apply. **This is my own body reading of the paper this
session; the hypothesis-class quote is not from the scout.**

Structural residue (mechanism-level corroboration only, **not** a derivation):
the weight identity E3 gives `W(r) = 4 sinh^2(t/2)` with `r = e^{-2t}`, which
matches the paper's mean `2 sum_p sinh^2(nu_p)`. This is a consistency of
mechanism, not a transfer of the paper's convergence result.

### Avenue 1: compact-support-profile premise falsified (RECORD, bounded)

review-r2 of package 318 ranked avenue 1 as the compact-support profile at fixed
physical width, on the premise that it "keeps the physical-width scaling
associated with alpha near 0". **This premise is false.** The compact profile
(this package, C^inf transition inside a collar of width `delta_s = c n`) grows
with fitted exponent +0.3 to +1.0 over n = 32..256 -- the same growth as the
sharp cut, not near zero. review-r2(318) is an advisory planning record, not
manuscript text, so no M3 package is needed to record this; it is recorded here
with the computed numbers so that no later package re-walks avenue 1. The
smoothness class (C^inf compact) does not rescue the profile: the growth is
carried by the band structure (low-r bands), not by the Fourier tail of the
profile (smoothness-class control above).

### Comparison with the original target

The original target requires a bound / convergence / sub-polynomial-growth
statement for `C_2` under refinement **for an explicitly stated smooth-cut
family**, plus the spectral-distribution / fitted-exponent link. This package:

- states the smooth-cut families explicitly (sharp, tanh, compact-support);
- derives the exact reduction isolating the deciding property (decay of `G`);
- gives conditional numerical convergence for the `tanh` family and conditional
  divergence for the sharp and compact families, with the band mechanism;
- does **not** give a rigorous bound or a proof of divergence.

So the spectral-distribution / fitted-exponent link is **advanced** (the band
mechanism is now explicit and the deciding property is named) but **not
ESTABLISHED** (no theorem). The target remains OPEN.

## Claim classification

| # | Claim | Class |
|---|---|---|
| E1 | Lattice Wronskian factorization (two-sine form) | **established** (algebraic identity, verified numerically to 6.4e-16, off-default) |
| E2 | `Xi_ik` factors through the single sine transform `G` of `g=(chi_y-chi_{y+m})^2` | **established** (algebraic identity, verified to 8.9e-13) |
| E3 | Weight identity `W(r)=(1-sqrt r)^2/sqrt r`; lattice sine form; continuum `(k-i)^2/(ki)` | **established** (algebraic identity, exact on lattice, limit in continuum) |
| R | Reduction: growth of `C_2` reduces to decay of `G` (exponential vs polynomial) | **established** (consequence of E1-E3 + item-228 closed form) |
| N1 | `tanh` family converges at d=1 (C_2 ~ 1e-4, tracks continuum 1.03e-4) | **conditional** (numerical, n=64..512, stable across K; no theorem) |
| N2 | Band mechanism: growth carried by low-r bands; analytic profile empties them (0.000) and concentrates 0.94 in the two high-r bands | **conditional** (numerical band decomposition, stable n=128 vs 256) |
| N3 | Compact-support and sharp families diverge (fitted exponent +0.3..+1.0) | **conditional** (numerical fit over n=32..256; not a proof of divergence) |
| N4 | Smoothness class C^inf vs C^1 does not remove growth (rel diff ~0.3) | **conditional** (numerical control) |
| A2 | arXiv:2609.10840 hypothesis class does not match `omega_eps` | **record** (bounded negative; my body reading this session) |
| A2' | `W(r)=4 sinh^2(t/2)` residue matching the paper's mean | **conjecture / mechanism-level corroboration only** (not a derivation) |
| A1 | review-r2(318) avenue-1 compact-profile premise is false | **record** (bounded negative, falsified by computation) |
| U | Rigorous lattice-level uniform bound (decay of `G`) | **unresolved** (named open step; not attempted) |

No claim above is a status, priority or completion-label change. The `sinh^2`
residue (A2') is explicitly marked as mechanism-level corroboration only and
must not be read as importing the paper's convergence result.

## Proposed changes

**None to the manuscript this round.** No payload is shipped (per the resume
instruction). The proposal text carries the full argument so the gatekeeper can
review without a payload. If a payload is wanted in round 2, the natural (and
only) insertion is a conditional paragraph in `chapters/appH-microscopic-proofs.tex`
next to the item-229 smooth-profile paragraph (anchor: the paragraph ending
"L3147-3165", immediately before the Missing step at L3516), recording the exact
reduction R and the conditional numerical convergence/divergence, closing with
one scoped status sentence. That paragraph would replace no existing text; it
would be inserted after the item-229 paragraph. The anchor must be re-verified
against the live tree at integration time (another chain may have moved it).

Stale passages elsewhere: none identified. The item-228 closed form and the
item-229 smooth-profile paragraph remain correct; this package adds to them.

## Verification scripts

All three scripts live in `proposals/321-a-c2-spectral-bound/`. Re-run from the
repository root. They import the 316/317/318 builders by absolute-path insert,
so no repository state is mutated.

1. **`explore_321.py`** -- constructs the compact-support profile (C^inf smooth
   step and C^1 variant) and runs the growth. Checks: (0) the compact chi is
   exactly 0/1 outside the collar and a tanh control fires; (1) Richardson
   transfer of the item-228 closed form to the compact Xi (rel err ~1e-7);
   (2) growth runs compact vs sharp vs tanh at b in {0.05, 0.1, 0.2} with fitted
   exponents; (3) `||Xi||_F^2` and `C_2`; (4) C^inf vs C^1 smoothness class.
2. **`investigate_321.py`** -- spectral distribution and tanh convergence.
   Checks: (Q1) band distribution of `C_2` in log bins of r at n=128, 256;
   (Q2) tanh and compact `C_2` under refinement to n=512; (Q3) continuum-limit
   `C_2` for the tanh across mode cutoffs K=150/300/600.
3. **`verify_321.py`** -- the verification pack with teeth. Verifies E1, E2, E3
   numerically across off-default `(n, m, i, k)` and carries four positive
   controls that FIRE when a claim is dropped:
   - PC-1: a sign flip in the E1 second sine term breaks E1.
   - PC-2: dropping the `G(i+k)` term in E2 breaks E2.
   - PC-3: the continuum weight formula `(k-i)^2/(ki)` applied to lattice
     eigenvalues breaks E3 (it is a continuum limit, not exact on the lattice).
   - PC-4: band perturbation -- interpolating the analytic tanh profile toward
     the compact-support profile MOVES spectral weight out of the high-r
     (adjacent-mode) bands into the low-r (UV/IR) bands, firing the claim "the
     analytic profile empties the low-r bands".

### Reproduction pack

Exact re-run commands and expected invariant outputs (so the gatekeeper can
reproduce mechanically before re-deriving):

```
python -I proposals/321-a-c2-spectral-bound/verify_321.py
```
Expected invariants (all must hold):
- E1 worst error `< 1e-12` (observed 6.38e-16); PC-1 fires `True`.
- E2 worst relative error `< 1e-10` (observed 8.87e-13); PC-2 fires `True`.
- E3 lattice rel err `< 1e-12` at n=16/32/64; continuum rel err `< 1e-12`;
  PC-3 fires `True`.
- PC-4: compact low-r weight exceeds analytic by `> 0.05` at b=0.1 and b=0.2;
  at b=0.1, lam=0 low3-r=0.000 / high2-r=0.939 / C2=2.17e-4, lam=1 low3-r=0.590
  / high2-r=0.236 / C2=1.146.
- Final line: `ALL CHECKS PASS (identities E1-E3 verified; PC-1..PC-4 fired).`

```
python -I proposals/321-a-c2-spectral-bound/explore_321.py
```
Expected invariants:
- check (0): `max left-of-collar = 1.000000`, `min right-of-collar = 0.000000`,
  tanh control `True`.
- check (2), b=0.1: sharp alpha `+0.445`, compact c=0.25 alpha `+0.318`,
  tanh c=0.25 alpha `+0.023`.
- check (4): C^inf vs C^1 rel diff `0.314, 0.303, 0.269` at n=32,64,128.

```
python -I proposals/321-a-c2-spectral-bound/investigate_321.py
```
Expected invariants:
- Q2 tanh b=0.1: `7.335448e-05, 1.085905e-04, 1.097486e-04, 1.009657e-04` at
  n=64,128,256,512; compact c=0.25: `5.13e-1, 5.73e-1, 6.92e-1, 8.51e-1`.
- Q3: `C2_cont(tanh, K=150)=1.024455e-04`, `K=300=1.028729e-04`,
  `K=600=1.030974e-04`.
- Q1 n=128 b=0.1: tanh bands `0.000 0.000 0.000 0.061 0.395 0.544`, C2=2.17e-4.

Every number cited in this proposal is produced by one of these three scripts or
is sourced from the repository (ledger items 227-230, ch17, appH). No number is
invented.

## Decisions Taken

- **Headline choice.** The orchestrator required the headline to be either (a) a
  derived bound/convergence/sub-polynomial-growth statement or (b) a derivation
  of non-convergence. Neither a rigorous bound nor a proof of divergence is
  available this round (the resume instruction forbade attempting the rigorous
  bound). The package therefore headlines the **exact reduction R** (the
  derivation-grade input that isolates the deciding property) together with the
  conditional numerical convergence/divergence and the band mechanism, and
  records the two bounded negatives. This is the honest outcome: it advances the
  spectral-distribution / fitted-exponent link without overclaiming a theorem.
  Rejected alternative: forcing a "bound" headline by promoting the numerical
  fit to a theorem -- rejected, it would be an assumed target inserted into a
  calculation.
- **Avenue order.** Avenue 2 (2609.10840) was checked first because the scout
  ranked it R1 and the scout had not fetched the body; the body fetch resolved
  it as a bounded mismatch. Avenue 1 (compact-support profile) was checked next
  (318 review-r2 avenue 1) and its premise was falsified. Avenue 3 (the
  spectral-distribution link) is where the positive content lives and is the
  basis of the reduction. Avenue 4 (divergence derivation for the sharp class)
  is deferred to the open step.
- **No payload.** Per the resume instruction, no manuscript payload is shipped;
  the proposal text carries the argument. The payload is listed first among
  remaining-work items for round 2.
- **Claim classification.** E1-E3 and R are classified **established** only
  because they are algebraic identities verified numerically to machine
  precision with positive controls; the numerical convergence/divergence and
  band mechanism are classified **conditional** (numerical + mechanism), never
  as theorems. The `sinh^2` residue is classified **conjecture / mechanism-level
  corroboration only**.

## Milestone assessment

**Routine.** No MILESTONE.md trigger fires. The package derives an exact
algebraic reduction and conditional numerical evidence for a critical-path
missing step, but it does not derive the step itself, closes nothing, and
introduces no core-structure change. It is not a candidate breakthrough: the
rigorous bound is unresolved, and the numerical convergence/divergence is
conditional. The gatekeeper decides.

## Status-label recommendation

None. Problem A remains **OPEN / CRITICAL PATH for the matrix-derived label /
PROGRAMME CONDITIONAL** (re-derived from `sec:status-A` and ch17 L388 this
session). The critical-path set at the current full-GR / matrix-derived scope
(A, B, C, D1, E, F, G-derived, N) is unchanged. No label is edited in any LaTeX
(this package ships no LaTeX).

## Author decision needed

**None.** No RESEARCHER-DECISION was deferred; the headline choice, avenue
order, no-payload decision and claim classification are recorded under Decisions
Taken. No STRUCTURAL (core-structure) question arises: the package works within
the NAMCG core and keeps spacetime and the metric emergent.

## Remaining open step

The **named open step** (not claimed, not attempted this round): the **rigorous
lattice-level uniform bound** -- an exponential-decay (or fast-enough
polynomial-decay) control on the discrete sine transform
`G(q) = sum_y (chi_y - chi_{y+m})^2 sin(q u_t(y))` of the profile difference,
combined with the Riemann-sum / analyticity control that would turn the
conditional `tanh` convergence (N1) into a theorem and, in the sharp/compact
case, turn the numerical divergence (N3) into a proof. Concretely, the open
step is:

1. Prove a uniform (in n) bound or divergence for
   `C_2(n) = (1/2) sum_{i<k} W(lambda_i/lambda_k) |Xi_ik(n)|^2` for the `tanh`
   family, using E2 to reduce it to the decay of `G`; equivalently, establish
   that the analytic global-ramp profile makes `G` decay fast enough to beat the
   `W` amplification of the low-r bands.
2. Prove the matching divergence (or a sub-polynomial lower bound) for the sharp
   and compact-support families, using the band mechanism (N2) to show the
   low-r-band weight does not vanish under refinement.

First remaining-work items for round 2, in order:
1. **The rigorous bound / divergence** (the open step above). This is the
   critical-path content; the reduction R is the input it consumes.
2. **The manuscript payload** (a conditional paragraph next to the item-229
   smooth-profile paragraph), to be shipped only after (1) gives a theorem-grade
   statement, run through `scripts/payload_kit.py` guards and the out-of-repo
   compile certificate.

A lead for a later package: the reduction R suggests attacking the `tanh`
convergence by an analyticity / exponential-decay argument on `G` directly
(the profile difference `g` of an analytic global ramp is supported on a collar
of width `delta_s = c n` and is smooth, so its sine transform should decay
exponentially in `q delta_s`); if that decay is uniform in n it would give the
theorem. The sharp/compact divergence then follows from the low-r-band weight
being bounded away from zero under refinement.

## Special instructions for the gatekeeper

- **Scope limits.** This package closes nothing in Problem A. Do not read the
  conditional numerical convergence (N1) or divergence (N3) as a theorem; they
  are numerical evidence over n = 32..512 (convergence) and n = 32..256
  (divergence fit), with no uniform bound.
- **What must not be asserted.** (i) Do not assert that arXiv:2609.10840's
  convergence result transfers to `omega_eps` -- the hypothesis classes do not
  match (A2); the `sinh^2` residue (A2') is mechanism-level corroboration only.
  (ii) Do not assert the compact-support profile is convergent or "near zero" --
  its premise (318 review-r2 avenue 1) is falsified (A1). (iii) Do not read the
  band mechanism (N2) as establishing the spectral-distribution /
  fitted-exponent link as a theorem -- it is numerical and the link is advanced,
  not ESTABLISHED.
- **What to re-check.** (a) The E1 Wronskian sign: the identity uses a MINUS
  between the two sine terms; `verify_321.py` PC-1 confirms a sign flip breaks
  it -- re-derive the product-to-sum grouping if you doubt the sign. (b) The E2
  sine-transform sum runs `y = 0..n-m-1` (where both `v(y)` and `v(y+m)` are
  defined); an earlier draft sliced `ut` over all n and broadcast-failed -- the
  current script uses `ut[:n-m]`. (c) The fitted exponents alpha are log-log
  fits over a finite n range, not asymptotic rates; do not read them as limits.
  (d) The continuum value 1.03e-4 (Q3) is computed at finite mode cutoff
  K=150/300/600 and is stable but not proven to be the K -> infinity limit.
- **Reproduction.** Run the three commands in the Reproduction pack; every
  invariant listed there must match before re-deriving. The verification pack
  has teeth (PC-1..PC-4 all fire) and covers off-default parameters (odd n,
  extreme mode pairs, multiple separations) per the item-117 lesson.