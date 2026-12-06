# Proposal 172-a-rank4-localized-coordinate-symbols, round 2

## Result

DERIVED bounded sub-lemma within a PROGRAMME CONDITIONAL problem (Problem A). On the recorded noncentral rank-4
stationary point (the `A_{4,12}` background, chart `x`, Weyl pair `(zeta,p)`):

1. **Localized coordinate symbols are matrix-side operators (exact, every base point).** For every real
   `chi in C_c^infty(Omega)`:
   - `X_k Q(chi) = Q(chi x_k + (i/2) D_k chi + B_2(x_k,chi))`, with
     `B_2(x_0,.) = -(l/4)(d_{zeta1}d_{p1} + d_{zeta2}d_{p2})`, `B_2(x_1,.) = -(l/4)(d_{zeta1}d_{p2} - d_{zeta2}d_{p1})`
     and `B_2(x_2,.) = B_2(x_3,.) = 0` (the Moyal series of a quadratic symbol stops at order 2);
   - `Y_k Q_*(chi) = Q_*(chi x_k + (i/2) Theta_kl(x_*) d_l chi)`;
   - hence `Q(chi x_k) = (1/2)(X_k Q(chi) + Q(chi) X_k) - Q(B_2(x_k,chi))`, with
     `Q(B_2(x_0,chi)) = (1/4) sum_j [p_j,[X_{j+1},Q(chi)]]` and
     `Q(B_2(x_1,chi)) = (1/4)([p_1,[X_3,Q(chi)]] - [p_2,[X_2,Q(chi)]])`.
2. **The 170/171 bounds cover `chi x_k` but do not isolate the recorded components (exact).** For `k = 2,3`,
   `x_k` is affine on the chart, `N_k = 0` and `Y_k = X_k`, yet
   `Q(chi x_k) - Q_*(chi x_k) = (1/2){X_k, Q(chi) - Q_*(chi)}`, i.e. the change of localizer alone, with symbol
   `x_k (chi o x - chi o M)`. Relative to `||Q_*(chi x_k)||_HS` it is of exact first order in `sigma` for every
   nonzero window profile (171's first-order attainment times an affine factor vanishing only on a null set; numerics T4,
   profile `Upsilon(|u_zeta|-1) Upsilon(|u_p|-1)` at the frame: `ratio/sigma = 1.7142` at `sigma = 0.0125` against the
   predicted limit `1.7146` for `k = 2`, and `1.4252` against `1.4253` for `k = 3`).
3. **Recovery of the recorded window norms with one localizer on both sides (exact identities + explicit bounds).**
   For a polynomial `P` of degree `d` in `y`, `W(P)Q(chi) = W(sum_{n<=d} B_n(P, chi o x))` exactly (HS). With
   `h = chi o x`, `P = P_r + i P_i`:
   `||W(P)Q(chi)||^2 = ||W(Ph)||^2 + Xi_P + ||W(B_{>=1})||^2 + 2 Re<W(Ph), W(B_{>=2})>`,
   `Xi_P = -(2pi)^-2 int {P_r,P_i} h^2 d^4y` (zero for real `P`).
   At the recorded frame, for the product profile `chi = Upsilon((|z-z_*|/s - 1)/varpi) Upsilon((|w-w_*|/t - 1)/varpi)`:
   - `||W(Ph)||^2 = Gbar_P := iint G_P(S,T) dmu_s dmu_t` exactly (layer cake), an average over `[s,s'] x [t,t']`
     of the window values `G_P` (coordinate window for `chi o x`, model window `G*_P` for `chi o M`; recorded in
     closed form for `r_00`, `r_02`, `a_0` and the frozen-model defects of the pairs (0,0), (0,2), defined the same
     way but not recorded for `N_k` and the other pairs);
   - `| ||W(P)Q(chi)||^2 - Gbar_P - Xi_P | <= 2 c_P ||W(B_{>=2})|| + ||W(B_{>=1})||^2`,
     `c_P^2 = G_P(s',t') - G_P(s,t)`, with explicit collar terms
     `||W(B_n)|| <= eps^{n-1}/(2^{n+1} pi) sum_{|beta|=n} (1/beta!) sup|d^beta P~| ||d^{beta'} h~||_{L^2}`;
   - uniformly (constant `C(d, Upsilon, sigmabar)`, not computed): relative residual
     `<= C (eps^2/varpi)(1 + eps/varpi)^{2d-2}`, `|Xi_P| <= C eps Gbar_P`, `Gbar_P <= (1 + C varpi) G_P(s,t)`.
   So at fixed collar width the localized HS norm of every `W(P)` equals the profile average of the coordinate-window
   (chart localizer) or model-window (frozen localizer) values `G_P` up to the explicit
   bracket term and relative `O(eps^2) = O((4 calN)^{-1})` (constants are not small: num172 gives `R/eps^2` about
   0.6-2.8 for `a_0` and 7-38 for `r_00` at `varpi` in {1, 0.5}); for `eps <= varpi` the sharp values are reached,
   up to `Xi_P`, to relative `O(varpi + eps^2/varpi)`, i.e. `O(eps)` at `varpi = eps`; the bound degenerates as `varpi -> 0` at fixed `eps`.
   The localizer must match the window (recorded `Lambda_s/lambda > 1` depends on `sigma` alone).

What is NOT established: base points off the recorded frame for the window values (the operator identities hold at
every base point), the value of the uniform constant `C`, selection of the Weyl pair / ordering datum, a continuum
limit, fluctuations, and the identification with `H_D` or `U_ent` demanded by the Missing step. Nothing closes.

## Changes from r1

Review-r1 verdict: ACCEPT WITH REQUIRED REVISIONS (findings 1, 2 required; 3 optional; 4 record). No mathematics,
no math script and no anchor changed. Hunks of `payload_src_r2.tex` against `payload_src_r1.tex`, applied byte-wise by
`derive172_r2.py` (each via `payload_kit.replace_once`, exactly once, with a stale-text guard and positive controls):

- **H1 (finding 1, required; payload lines 70-71).** The gatekeeper's corrected snippet, verbatim. Replaced
  "The recorded window values integrate the symbols of the unbounded operators \(X_kX_l-Y_kY_l\), \(N_k\) and
  \(Y_0\)." with "The recorded window values integrate the symbols of the unbounded operators \(X_0X_0-Y_0Y_0\),
  \(X_0X_2-Y_0Y_2\) and \(Y_0\) and of the frozen-model defects of the pairs \((0,0)\) and \((0,2)\); for \(N_k\)
  and the other pairs the values \(\mathcal G_P\) and \(\mathcal G^*_P\) are defined in the same way but not
  recorded in closed form.", and in the next sentence "profile averages of the recorded coordinate-window values up
  to" with "profile averages of the coordinate-window values up to". The rest of that sentence is unchanged.
  +214 B, +12 backslashes. All inline math in the new sentence is short (longest `\(X_0X_0-Y_0Y_0\)`); the
  certificate shows no overfull box.
- **H2 (finding 2, required; payload line 22).** "since the affine factor vanishes only on a line." ->
  "since the affine factor vanishes only on a null set." +4 B.
- **H3 (finding 3, optional, adopted; payload lines 30, 32, 35, 50, 67, 69).** The scalar bracket term `X_P` ->
  `\Xi_P` at all six sites (`+\Xi_P+`, `\Xi_P&=`, `\(\Xi_P=0\)`, `-\Xi_P\Bigr|`, `-\Xi_P}{`, `\(|\Xi_P|`). +18 B,
  +6 backslashes. Collision check: `grep -n '\\Xi' chapters/appH-microscopic-proofs.tex` gives hits only at L1785
  (the broken-direction combination \(\Xi\), outside `sec:status-A`, which runs L13-967 before `sec:status-B` at
  L968) and L4253-4266 (\(\Xi_\pm=2j_\pm+1\) in the fibre-flux paragraph); the other chapter use is
  `chapters/ch10-lorentz-locking.tex` L157-224 (\(\Xi_\mu\)). None is in `sec:status-A`, none carries a subscript
  `P`, and each is defined locally in its own paragraph, so `\Xi_P`, defined in its display, does not collide (the same
  standard the r1 review applied to `\varpi`, `\Upsilon`, `\mathcal W`, `\mathcal G`, `\mu_s`). The math scripts
  were not touched: they print the bracket term under the label `X_P`, which is `\Xi_P` in the payload, so
  sym/op/num need no re-run.
- **Record 4.** The proposal now states that `payload_src_r1.tex` (and `payload_src_r2.tex`) is CRLF (73 CRLF, no
  bare LF; INS = source + one CRLF), not LF. No payload action.
- **Proposal restatements fixed (finding 1/2/3 consequences).** Result item 2 ("vanishing only on a null set"),
  Result item 3 (window values `G_P` recorded in closed form only for `r_00`, `r_02`, `a_0` and the (0,0)/(0,2)
  defects; "the localized HS norm of every `W(P)`" in place of the list with `N_k`), Target choice (recorded window
  norms listed without `N_k`; `||N_0||_HS` only inside a bound), Research section 2 (null set / hyperplane; "the
  products-remainder component `N_k`"), reproduction pack C1 (`x^(2)_0` has no recorded closed form, C1/C2 skip it),
  the Decisions bullet on `Gbar_P`, and every `X_P` -> `Xi_P` in prose (script-output labels noted).

Byte accounting: INS r1 8,306 B -> INS r2 8,536 B (+230 = 214 + 4 + 18); backslashes 705 -> 723 (+18 = 12 + 0 + 6);
command names r1 subset of r2, the only new name `\Xi`; CRLF count unchanged (74 in INS).

## Target and status

- **Problem A** (`chapters/appH-microscopic-proofs.tex` L12-20, `sec:status-A`): "Status: OPEN. Priority: CRITICAL
  PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." Re-read on the working tree (PRE sha1
  `19931a9aeb672a4609f7ca6bf4b94c75e2d8ed3c`, 1,063,463 B, items 170/171 integrated, uncommitted).
- **Chapter 17** (`chapters/ch17-agenda.tex` L377-392, `\paragraph{Problem A: the infrared dictionary.}`): "OPEN;
  CRITICAL PATH for the matrix-derived label"; a derivation "must specify the Hilbert space, Weyl map, continuum
  limit, and error at each order in Theta". Consistent with the ledger; no discrepancy found.
- **Original target / Missing step** (appH L958-965): "An error-controlled identification of the algebraic inclusion
  generated by K_0 (or of [X-hat, Phi]) with the modular Hamiltonian H_D of a causal diamond, or with the
  mutual-information functional U_ent[I(A:B)], that holds for the general (non-quadratic) matrix model before the
  composite metric is defined."
- **Critical-path set** (CLAUDE.md rule 1 and ch17): A, B, C, D1, E, F, G-derived, N at the full-GR /
  matrix-derived scope. Unchanged.
- **Dependencies used:** the recorded rank-4 paragraphs (appH L146-218: background, Weyl pairs, trace and HS
  identity, local constant-Theta form, per-order vanishing with `D_k`), the products-remainder / frozen-model /
  exact coordinate-window paragraphs (L644-842), item 170 (L844-893: `B_n`, `||.||_A`, `R`, `eps`, chart partials
  and their commutator forms) and item 171 (L895-956: `x = M o phi`, `phi_sigma`, first-order attainment).
- **Edge:** frontier `A.map.rank4-statelevel-egorov-bridge`, residual 1 of review-171-r2 ("Localized coordinate
  symbols chi x_k, recovering the recorded window norms (appH L747-842) with explicit cutoff errors").
- **Classification of this package:** DERIVED sub-lemma (exact identities and explicit inequalities) inside a
  PROGRAMME CONDITIONAL problem; it does not derive the Missing step.

## Target choice

Kept the dispatched target (not switched to C9). Reason: the dictionary of Assumption `ass:dictionary` acts on
coordinate symbols (`[X-hat, Phi]`), and before this package the recorded window norms of L747-842 were integrals of
symbols of *unbounded* operators (`r_00`, `r_02`, `a_0`, i.e. `X_0X_0 - Y_0Y_0`, `X_0X_2 - Y_0Y_2`, `Y_0`, and the
frozen-model defects of the pairs (0,0), (0,2)) over sharp windows, attached to no operator (no window value of
`N_k` is recorded; `||N_0||_HS` enters only inside a bound); 171 states explicitly that its bounds "do not cover the coordinate symbols ... whose recorded window norms
these bounds do not reproduce". The package supplies (a) the matrix-side form of the localized coordinate symbols
`Q(chi x_k)`, (b) the exact reason the 171-type comparison cannot reproduce the recorded components (localizer
change at the same order `sigma`), and (c) operator meaning for the recorded window norms with explicit cutoff
errors. This is product-level error control on the coordinate symbols the dictionary consumes, i.e. an input to the
error-controlled half of the Missing step, not a statistic of an object recorded as carrying no data. It is not the
identification with `H_D`/`U_ent`, and I say so in the payload. Hence no TARGET.md switch was needed.

## Source reading

Digest + targeted reads (not a full scan). r2: PRE re-hashed (sha1 `19931a9a...`, 1,063,463 B, unchanged);
review-r1 read in full; appH grepped for `\Xi` (H3 collision check); no other new reads were needed. `scratch/digest.md` was reported DIGEST CURRENT with `dirty-chapters: yes`
(the 170/171 integrations awaiting the author's commit), so I read the working tree directly. Read in full: appH
L1-220 (Problem A ledger label, free/Poisson and general sectors, flat Abelian class, order-Theta^2 paragraphs,
rank-4 stationary point, Weyl pairs, matrix trace, local constant-Theta form, per-order vanishing), L638-965
(incompatibility locus, products remainder, frozen local model, exact coordinate-window values, item-170 and
item-171 paragraphs, Missing step); ch17 L370-395; `proposals/171-*/review-r2.md` (scope, ranked avenues,
disposition); `reports/graph/frontier.yaml` `post171_note` and the residual post-171 record;
`reports/sme-scout-20261205-1701.md` (triage only: its Problem A items concern a Duflo-Moore reading of `rho`,
"not independently verified" there and not used here); `MILESTONE.md`. `python scripts/label_index.py
ass:dictionary` run (used sites listed; no new `\ref` is added by this payload). Unreadable files: none.

## Research and reasoning

Conventions (appH rank-4 paragraphs): `y = (zeta,p)`, `[zeta_j,p_j] = i`, `{f,g} = d_zeta f . d_p g - d_p f . d_zeta g`,
Moyal terms `B_n(f,g) = (1/n!)(i/2)^n Pi^n(f (x) g)`, `Pi = sum_j (d_{zeta_j} (x) d_{p_j} - d_{p_j} (x) d_{zeta_j})`;
`||W(f)||_HS^2 = (2pi)^{-2} int |f|^2 d^4y`; chart `x_0 = -l zeta.p`, `x_1 = l(zeta_1p_2 - zeta_2p_1)`,
`x_2 = -l zeta_1`, `x_3 = -l zeta_2`; `Theta_kl = l c_kl^m x_m`.

### 1. Localization identities
`x_k o x` is a polynomial of degree <= 2 in `y`, so `B_n(x_k, g) = 0` for `n >= 3`; `B_1(x_k,g) = (i/2){x_k,g}` and
`{x_k, chi o x} = (Theta_kl d_l chi) o x = (D_k chi) o x` (recorded, L210-218; re-verified for generic `chi`).
`B_2(x_k,g) = -(1/8) sigma^{ab}sigma^{cd} d_a d_c x_k d_b d_d g`; the only nonzero Hessian entries are
`d_{zeta_j}d_{p_j} x_0 = -l` and `d_{zeta_1}d_{p_2}x_1 = l`, `d_{zeta_2}d_{p_1}x_1 = -l`, which give the stated
`B_2(x_0,.)`, `B_2(x_1,.)`; consistency: `B_2(x_0,x_0) = l^2/2 = S_00`, `B_2(x_1,x_1) = -l^2/2 = S_11` (recorded `S`).
Hence `X_kQ(chi) = W(x_k * h) = Q(chi x_k + (i/2) D_k chi + B_2(x_k,chi))`; `B_2` symmetric and `B_1` antisymmetric
give `Q(chi)X_k = Q(chi x_k - (i/2) D_k chi + B_2(x_k,chi))` and the half-sum formula. For the frozen model, `a_k`
is affine at `y_*`, `{a_k, a_l} = Theta_kl(x_*)` and `a_k = x_k o M`, so `a_k * (chi o M) = ((x_k chi + (i/2)
Theta_kl(x_*) d_l chi)) o M` with no second-order term. The commutator forms of the chart partials (recorded in
the item-170 paragraph: `Q(d_{p_j}h) = (i/l)[X_{j+1},Q(h)]`, `Q(d_{zeta_j}h) = i[p_j,Q(h)]`) give the double
commutators; `[p_j, X_m]` is a scalar so the nesting order is irrelevant. All checked exactly in `sym172.py`.
Operator-level check on `L^2(R^2)` (two degrees of freedom, kernels with exact Gaussian momentum integrals done by
64x64 Gauss-Hermite): `W(x_0)W(h)`, `W(x_1)W(h)`, `W(x_2)W(h)`, `X_0X_2W(h)` and `(X_0X_0 - Y_0Y_0)W(h)` at a base
point with `p_* != 0` all agree with `W(sum_{n<=d}B_n(P,h))` to <= 3e-17 absolute (scale 1e-2..1e-1); dropping
`B_2(x_0,h)` changes the operator by 5.5e-3 (teeth) (`op172.py`).

### 2. Localized `chi x_k` and the 170/171 bounds
`chi x_k` is smooth with compact support in `Omega`, so the item-170 and item-171 bounds apply. At the frame, in
`u = R(y - y_*)`, `a_0 = -t u_{p1}`, `a_1 = t u_{p2}`, `a_2 = -r_*(1 + sigma u_{zeta1})`, `a_3 = -r_* sigma u_{zeta2}`
(`sym172.py`), so `(chi x_k) o M` is a window symbol with profile `Phi a~_k`. But for `k = 2,3`: `x_k = a_k`
exactly, so `X_k = Y_k`, `N_k = 0`, `B_2(x_k,.) = 0`, and `Q(chi x_k) = (1/2){X_k,Q(chi)}`,
`Q_*(chi x_k) = (1/2){X_k,Q_*(chi)}`; their difference is the localizer change with symbol `x_k(h - h_*)`. With
171's `(Phi o phi_sigma - Phi)/sigma -> D_Phi != 0` and `a~_2 = -r_*(cos theta_* + sigma u_{zeta1})` (general
base point; at the frame `cos theta_* = 1`), the ratio `||a~_k(Phi o phi_sigma - Phi)|| / ||a~_k Phi||` divided by
`sigma` tends to `||D_Phi||/||Phi||` if `cos theta_* != 0`, and to `||u_{zeta1}D_Phi||/||u_{zeta1}Phi||` otherwise
(the factor vanishes only on a null set, a hyperplane, so `u_{zeta1} D_Phi != 0`). So the 171-type comparison of
`chi x_k` mixes the products-remainder component `N_k` with a localizer change of the same order `sigma`, and cannot reproduce the recorded
values. This is why the recovery below uses one localizer on both sides.

### 3. One-sided localization and the norm identity
For polynomial `P` and Schwartz `h`, `W(P)W(h) = W(P * h)` with `P * h = sum_{n<=deg P} B_n(P,h)` (finite Moyal
series; standard, and verified on kernels in `op172.py`); `W(h)` maps `L^2` into the Schwartz space, so
`W(P)W(h)` is HS with compactly supported symbol. Expanding `|Ph + B_{>=1}|^2` gives the identity with
`2 Re <Ph, B_1>`; for `P = P_r + i P_i` and real `h`,
`2 Re(conj(Ph) B_1(P,h)) = -{P_r,P_i} h^2 + (1/2)({P_r, P_i h^2} - {P_i, P_r h^2})`, and the bracket terms are total
derivatives of compactly supported functions (exact sympy identity, `sym172.py`), which gives `Xi_P`. For real `P`
and `h`, `B_n` is `i^n` times real, so `Xi_P = 0` and also `Re<Ph, B_3> = 0`.

### 4. Windows, layer cake, collar
At the frame `p_* = 0`, `zeta_* = (r_*/l, 0)`: `|z - z_*| = s|u_zeta|`, `|w - w_*| = t |1 + sigma conj(u_zeta)| |u_p|`
on the chart (171's `phi_sigma`), and `z o M = z`, `|w o M - w_*| = r_*|v_p| = t|u_p|`, so `M^{-1}(W_{s,t})` is the
recorded model window. With `chi` the product profile, `h^2 = F(|Delta z|) G(|Delta w|)` with `F, G` nonincreasing
and equal to 1 near 0, so Fubini gives `int |P|^2 h^2 = iint G_P(S,T) dmu_s dmu_t` (layer cake), `mu_s, mu_t`
probability measures on `[s,s']`, `[t,t']`; hence `G_P(s,t) <= Gbar_P <= G_P(s',t')`. `B_n(P,h)`, `n >= 1`, carries
`n >= 1` derivatives of `h`, so it vanishes off the collar; Cauchy-Schwarz with `||Ph 1_collar||^2 <= c_P^2` bounds
the cross term, which gives the two-sided bound. In `u`: `{.,.}_y = eps {.,.}_u` (sympy) and `d^4y = (s t/(l r_*))^2 d^4u = eps^{-2} d^4u`, so
`B_n(P,h) = eps^n B^1_n(P~,h~)` and `||W(B_n)||_HS = (2pi)^{-1} eps^{n-1} ||B^1_n(P~,h~)||_{L^2(d^4u)}`,
and `|B^1_n(f,g)| <= 2^{-n} sum_{|beta|=n} (1/beta!) |d^beta f| |d^{beta'} g|` (multinomial expansion of `Pi^n`, as in
item 170), which gives the explicit collar bound.

### 5. Uniform corollary (constant not computed)
For `(1+varpi)sigma <= sigmabar < 1` and `varpi <= 1`, the chart window in `u` contains
`{|u_zeta| <= 1, |u_p| <= 1/2}` and the outer window is contained in `{|u_zeta| <= 2, |u_p| <= 2/(1-sigmabar)}`;
equivalence of norms on the finite-dimensional space of polynomials of degree <= d (with Markov's inequality for
derivatives) gives `sup_{outer}|d^beta P~| <= C ||P~||_{L^2(window)}`, and `||P~||^2_{L^2(window)} <= eps^2 (2pi)^2
G_P(s,t)`. `h~` is a product of `Upsilon` composed with smooth functions that are bounded with bounded derivatives
on the collar, where `|u_zeta|` and `|u_p|` are bounded away from 0, so `sup|d^alpha h~| <= C varpi^{-|alpha|}` on a
set of measure `<= C varpi`: `||d^alpha h~||_{L^2} <= C varpi^{1/2 - |alpha|}`. Then `||W(B_n)|| <= C eps^n
varpi^{1/2-n} Gbar^{1/2}`, `c_P^2 <= C varpi G_P(s,t)`, `|Xi_P| <= C eps Gbar` (`{P_r,P_i}` is bounded by
`sup|grad P~|^2`), and summing gives the stated forms (`(sum_{k<d} x^k)^2 <= d^2 (1+x)^{2d-2}`).

### 6. Numerical verification (num172.py)
Normalization `r_* = 1`, `t = 1`, `s = sigma`, `l = eps sigma`: in `u` every quantity depends on `(sigma, eps)` and an
overall power of `t` only (sympy shows `r_00 = t^2[2 sigma u_{p1}(u_zeta.u_p) + sigma^2 (u_zeta.u_p)^2 + eps^2 sigma^2/2]`,
etc.). Quadrature: polar Gauss-Legendre in `|u_zeta|` and `|q|`, `q = (1 + sigma conj u_zeta) u_p` (exact chart
window), uniform angles; profile `Upsilon(tau) = f(1-tau)/(f(1-tau)+f(tau))`, `f = exp(-1/tau)`; all derivatives of
`h~` up to order 4 symbolic. Results are in the reproduction pack below.

### Literature
No new literature is used or cited. The finite Moyal series for a polynomial factor and the Weyl-symbol calculus
are standard (verified here directly on kernels rather than cited). The scout's Duflo-Moore reading is not used and
remains "not independently verified".

### Comparison with the original target
The Missing step asks for an error-controlled identification with `H_D` or `U_ent` for the general model. This
package gives error control for the coordinate-symbol products on the recorded background (operator meaning and
explicit cutoff errors for the recorded window norms, and the matrix-side form of `Q(chi x_k)`). It does not touch
the identification, the continuum limit, selection, or fluctuations.

## Claim classification

| Claim | Class |
|---|---|
| `X_kQ(chi)`, `Y_kQ_*(chi)` identities, `B_2(x_k,.)` formulas, half-sum formula, double-commutator forms | established (exact identity; sympy + 2-dof kernels) |
| `k=2,3`: `Q(chi x_k) - Q_*(chi x_k) = (1/2){X_k, Q(chi)-Q_*(chi)}` with `N_k = 0` | established (exact) |
| first order in `sigma` of that gap for every nonzero window profile | established (from 171's attainment + affine factor; numerics T4) |
| `W(P)Q(chi) = W(sum_{n<=d}B_n(P,chi o x))` | established (standard; kernel-verified) |
| norm identity with `Xi_P` | established (exact divergence identity) |
| layer-cake identity `||W(Ph)||^2 = Gbar_P` | established (Fubini; numerics C2 against recorded closed forms) |
| two-sided collar bound and explicit `||W(B_n)||` bound | established (inequalities with explicit constants) |
| uniform relative bounds with constant `C(d,Upsilon,sigmabar)` | established with a non-computed constant (norm-equivalence argument) |
| window values only at the recorded frame | scope limit (stated) |
| any statement about `H_D`, `U_ent`, continuum limit, selection, fluctuations | unresolved (not claimed) |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex` only. Insert one new paragraph immediately before the unique
anchor `\paragraph{Missing step.}` + CRLF + `An error-controlled identification of the algebraic inclusion
generated` (PRE L958), i.e. directly after the item-171 paragraph whose last sentence ends "...identify the
algebraically generated set with \(H_D\) or \(U_{\mathrm{ent}}\), and it closes nothing in Problem~A." (verified
unique, `make172.py`). No existing sentence is replaced or removed; nothing elsewhere is stale (the item-171
sentence "they do not cover the coordinate symbols, which are not of compact support and whose recorded window
norms these bounds do not reproduce" remains true of the 171 bounds themselves, and the new paragraph states how the
localized symbols relate to it). No `\ref`, `\cite`, `\label` is added; no bibliography change.

New symbols, grep-checked over `sec:status-A` (L12-965): `\varpi` (0 prior uses), `\Upsilon` (0), `\mathcal W`
(0), `\mathcal G` (0), `\overline{\mathcal G}` (0), `\Xi_P`/`c_P` (0 in `sec:status-A`; see Changes from r1, H3), `P_{\mathrm r}`, `P_{\mathrm i}` (0),
`\tilde P`, `\tilde h` (0). `\chi` is used elsewhere in the section only locally (a quadratic gauge function in the
Weyl-pair paragraph; a window function in the windowed-responses paragraph, the same role as here); the new
paragraph defines it. The collar width is deliberately not `\delta` (Weyl-pair shift) nor `\kappa` (ordering family);
the generator forbids both. `\mu_s`, `\mu_t` are local measures (the section uses `\mu` only as an index).

Payload (exactly as in `payload_src_r2.tex`, which is CRLF; `payload-r2.bin` = source + one CRLF):

```latex
\paragraph{Localized coordinate symbols and the recorded window norms on the rank-\(4\) chart.}
Keep the background, the chart \(x\), the pair \((\zeta,p)\), the base point \(y_*\), the frozen map \(M\), the models \(Q\) and \(Q_*\), the pair \(Y_k=W(a_k)\), the components \(N_k\) and \(x^{(2)}_k\), the symbols \(r_{kl}\), the Hilbert--Schmidt identity, the chart partials \(\partial_{\zeta_j},\partial_{p_j}\), the fields \(D_k\), the matrix \(R\), \(\varepsilon\) and \(\sigma\) of the preceding paragraphs, read the terms \(B_n\) on functions of \(y\), and let \(\chi\) be real, smooth and compactly supported in \(\Omega\).
Each \(x_k\circ x\) has degree at most \(2\) in \(y\), so the Moyal series of \(x_k\) with \(\chi\) stops at second order, and exactly
\[
X_kQ(\chi)=Q\bigl(\chi x_k+\tfrac{\mathrm i}{2}D_k\chi+B_2(x_k,\chi)\bigr),\qquad
Y_kQ_*(\chi)=Q_*\bigl(\chi x_k+\tfrac{\mathrm i}{2}\Theta_{kl}(x_*)\,\partial_l\chi\bigr),
\]
with \(B_2(x_2,\chi)=B_2(x_3,\chi)=0\) and
\[
B_2(x_0,\chi)=-\tfrac{\ell}{4}\bigl(\partial_{\zeta_1}\partial_{p_1}+\partial_{\zeta_2}\partial_{p_2}\bigr)\chi,\qquad
B_2(x_1,\chi)=-\tfrac{\ell}{4}\bigl(\partial_{\zeta_1}\partial_{p_2}-\partial_{\zeta_2}\partial_{p_1}\bigr)\chi .
\]
The localized coordinate symbols are therefore functions of the matrices and of \(Q(\chi)\):
\[
Q(\chi x_k)=\tfrac12\bigl(X_kQ(\chi)+Q(\chi)X_k\bigr)-Q\bigl(B_2(x_k,\chi)\bigr),
\]
where \(Q(B_2(x_0,\chi))=\tfrac14\sum_j[p_j,[X_{j+1},Q(\chi)]]\) and \(Q(B_2(x_1,\chi))=\tfrac14\bigl([p_1,[X_3,Q(\chi)]]-[p_2,[X_2,Q(\chi)]]\bigr)\) by the commutator forms of the chart partials, while \(Q_*(\chi x_k)=\tfrac12(Y_kQ_*(\chi)+Q_*(\chi)Y_k)\).
The symbols \(\chi x_k\) are smooth with compact support in \(\Omega\), so the bounds of the two preceding paragraphs apply to them, but they do not isolate the recorded components: for \(k=2,3\) the symbol \(x_k\) is affine on the chart and \(N_k=0\), while
\[
Q(\chi x_k)-Q_*(\chi x_k)=\tfrac12\Bigl(X_k\bigl(Q(\chi)-Q_*(\chi)\bigr)+\bigl(Q(\chi)-Q_*(\chi)\bigr)X_k\Bigr)
\]
is the change of localizer alone, with the symbol \(x_k\) times \(\chi\circ x-\chi\circ M\); on the windows of the frozen model of the preceding paragraph, relative to \(\|Q_*(\chi x_k)\|_{\mathrm{HS}}\), it is of exact first order in \(\sigma\) for every nonzero profile, by the first-order attainment there, since the affine factor vanishes only on a null set.

The recorded window norms are recovered with one localizer on both sides.
For a polynomial \(P\) of degree \(d\) in \(y\), \(W(P)Q(\chi)=W\bigl(\sum_{n\le d}B_n(P,\chi\circ x)\bigr)\) exactly, a Hilbert--Schmidt operator with compactly supported symbol; in particular \((X_kX_l-Y_kY_l)Q(\chi)\) has the symbol \(\sum_{n\le4}B_n(r_{kl},\chi\circ x)\), and \(N_kQ(\chi)\) the symbol \(\sum_{n\le2}B_n(x^{(2)}_k,\chi\circ x)\).
Write \(h=\chi\circ x\), \(B_{\ge m}=\sum_{m\le n\le d}B_n(P,h)\), and \(P=P_{\mathrm r}+\mathrm iP_{\mathrm i}\) with \(P_{\mathrm r},P_{\mathrm i}\) real.
The first-order cross term is a total derivative up to \(-\{P_{\mathrm r},P_{\mathrm i}\}h^2\), with the bracket of the pair, so that exactly
\[
\begin{aligned}
\bigl\|W(P)Q(\chi)\bigr\|_{\mathrm{HS}}^2&=\bigl\|W(Ph)\bigr\|_{\mathrm{HS}}^2+\Xi_P+\bigl\|W(B_{\ge1})\bigr\|_{\mathrm{HS}}^2\\
&\quad+2\operatorname{Re}\bigl\langle W(Ph),W(B_{\ge2})\bigr\rangle_{\mathrm{HS}},\\
\Xi_P&=-\frac{1}{(2\pi)^2}\int\{P_{\mathrm r},P_{\mathrm i}\}\,h^2\,\mathrm d^4y,
\end{aligned}
\]
and \(\Xi_P=0\) for real \(P\).
At the frame \(p_*=0\), \(\zeta_*=(r_*/\ell,0)\) of the paragraph on exact coordinate-window values, let \(\mathcal W_{s,t}\) be the coordinate window \(|z-z_*|\le s\), \(|w-w_*|\le t\) in \(\Omega\), let \(\mathcal G_P(s,t)\) be \((2\pi)^{-2}\) times the integral of \(|P|^2\) over \(x^{-1}(\mathcal W_{s,t})\) against \(\mathrm d^4y\), and let \(\mathcal G^*_P(s,t)\) be the same over the model window \(|v_\zeta|\le s/\ell\), \(|v_p|\le t/r_*\), which is the preimage of \(\mathcal W_{s,t}\) under \(M\).
For \(P=r_{00}\), \(r_{02}\), \(a_0\), the constant defect \(\ell^2/2\) and the drift of \(\Theta\) these are the recorded closed forms of that paragraph and of the two before it.
Let \(\Upsilon\) be smooth and nonincreasing with \(\Upsilon=1\) on \((-\infty,0]\) and \(\Upsilon=0\) on \([1,\infty)\), fix \(0<\varpi\le1\) with \((1+\varpi)s<r_*\), put \(s'=(1+\varpi)s\), \(t'=(1+\varpi)t\) and
\[
\chi=\Upsilon\Bigl(\frac{|z-z_*|/s-1}{\varpi}\Bigr)\,\Upsilon\Bigl(\frac{|w-w_*|/t-1}{\varpi}\Bigr).
\]
Then \(h\) is \(1\) on \(x^{-1}(\mathcal W_{s,t})\) and vanishes off \(x^{-1}(\mathcal W_{s',t'})\), and exactly
\[
\bigl\|W(Ph)\bigr\|_{\mathrm{HS}}^2=\overline{\mathcal G}_P:=\iint\mathcal G_P(S,T)\,\mathrm d\mu_s(S)\,\mathrm d\mu_t(T),
\]
with \(\mu_s\) the probability measure \(-\mathrm d\bigl(\Upsilon((S/s-1)/\varpi)^2\bigr)\) on \([s,s']\) and \(\mu_t\) likewise: an average of the recorded window values, between \(\mathcal G_P(s,t)\) and \(\mathcal G_P(s',t')\).
Every \(B_n(P,h)\) with \(n\ge1\) vanishes where \(h\) is locally constant, so the Cauchy--Schwarz inequality on the collar \(x^{-1}(\mathcal W_{s',t'}\setminus\mathcal W_{s,t})\) gives, with \(c_P=(\mathcal G_P(s',t')-\mathcal G_P(s,t))^{1/2}\),
\[
\begin{aligned}
\Bigl|\bigl\|W(P)Q(\chi)\bigr\|_{\mathrm{HS}}^2-\overline{\mathcal G}_P-\Xi_P\Bigr|
&\le2c_P\bigl\|W(B_{\ge2})\bigr\|_{\mathrm{HS}}\\
&\quad+\bigl\|W(B_{\ge1})\bigr\|_{\mathrm{HS}}^2,
\end{aligned}
\]
and the same with \(Q_*(\chi)\), \(\chi\circ M\) and \(\mathcal G^*_P\), since \(z\circ M=z\) and \(|w\circ M-w_*|=r_*|v_p|\) at the frame.
In \(u=R(y-y_*)\), with \(\tilde P(u)=P(y)\) and \(\tilde h(u)=h(y)\), the collar terms are explicit:
\[
\bigl\|W(B_n(P,h))\bigr\|_{\mathrm{HS}}\le\frac{\varepsilon^{\,n-1}}{2^{n+1}\pi}\sum_{|\beta|=n}\frac{1}{\beta!}\,\sup\bigl|\partial^\beta\tilde P\bigr|\,\bigl\|\partial^{\beta'}\tilde h\bigr\|_{L^2},
\]
with the supremum over the collar, the \(L^2\) norm in \(\mathrm d^4u\) and
\[
\tilde h(u)=\Upsilon\bigl((|u_\zeta|-1)/\varpi\bigr)\,\Upsilon\bigl((|1+\sigma\bar u_\zeta|\,|u_p|-1)/\varpi\bigr),
\]
or the same with \(\sigma\) replaced by \(0\) for \(\chi\circ M\).
Equivalence of norms on polynomials of degree at most \(d\) and \(\|\partial^\alpha\tilde h\|_{L^2}\le C\varpi^{1/2-|\alpha|}\) then give a constant \(C\), depending only on \(d\), \(\Upsilon\) and an upper bound \(\bar\sigma<1\) for \((1+\varpi)\sigma\), such that for every nonzero \(P\) of degree at most \(d\)
\[
\Bigl|\frac{\|W(P)Q(\chi)\|_{\mathrm{HS}}^2-\Xi_P}{\overline{\mathcal G}_P}-1\Bigr|\le C\,\frac{\varepsilon^2}{\varpi}\Bigl(1+\frac{\varepsilon}{\varpi}\Bigr)^{2d-2},
\]
with \(|\Xi_P|\le C\varepsilon\,\overline{\mathcal G}_P\) and \(\overline{\mathcal G}_P\le(1+C\varpi)\,\mathcal G_P(s,t)\), and the same for \(Q_*(\chi)\) and \(\mathcal G^*_P\).
The recorded window values integrate the symbols of the unbounded operators \(X_0X_0-Y_0Y_0\), \(X_0X_2-Y_0Y_2\) and \(Y_0\) and of the frozen-model defects of the pairs \((0,0)\) and \((0,2)\); for \(N_k\) and the other pairs the values \(\mathcal G_P\) and \(\mathcal G^*_P\) are defined in the same way but not recorded in closed form.
At a fixed collar width, the squared Hilbert--Schmidt norms of these operators localized by \(Q(\chi)\) are thus the profile averages of the coordinate-window values up to the explicit bracket term and a relative error of order \(\varepsilon^2=(4\mathcal N)^{-1}\), and those localized by \(Q_*(\chi)\) the averages of the model-window values; for \(\varepsilon\le\varpi\) the sharp values are reached, up to the same bracket term, to relative order \(\varpi+\varepsilon^2/\varpi\), of order \(\varepsilon\) at \(\varpi=\varepsilon\), and the bound degenerates as \(\varpi\to0\) at fixed \(\varepsilon\).
The localizer has to match the window: the recorded ratio \(\Lambda_s/\lambda\) of the coordinate-window to the model-window value of the constant defect depends on \(\sigma\) alone and exceeds \(1\).
These are exact operator identities at every base point, an exact layer-cake identity and two-sided bounds with explicit collar terms at the recorded frame, and uniform relative bounds whose constant is not computed; they do not treat base points off the frame for the window values, select the Weyl pair or the ordering datum, supply a continuum limit, treat fluctuations or identify the algebraically generated set with \(H_D\) or \(U_{\mathrm{ent}}\), and it closes nothing in Problem~A.
```

## Verification scripts

All in `proposals/172-a-rank4-localized-coordinate-symbols/`; run from the repo root.

Hashes (sha1): `sym172.py` 3ee3e314, `op172.py` 55c82cc6, `num172.py` 307e8fd6 (all unchanged from r1),
`make172.py` 69dc88d3 and `payload_src_r1.tex` 7662e495 (8,304 B, CRLF; r1 files, unchanged), `derive172_r2.py`
7799491f, `make172_r2.py` dacb832f, `payload_src_r2.tex` d69c4190 (8,534 B, CRLF), `payload-r2.bin` 70b5adbb
(8,536 B, CRLF), `appH-spliced-r2.tex` 6b78f57b (1,071,999 B). Each command below is capped at 10 min (`timeout 590`); expected invariant output follows.

1. `python proposals/172-a-rank4-localized-coordinate-symbols/sym172.py` (about 1 min) -> `sym172.out`.
   14 `CHECK ... True` lines and `ALL SYMBOLIC CHECKS PASSED`. Invariants: `{x_k,x_l} = Theta_kl(x)`;
   `B_2(x_0,.) = -(l/4)(dz1dp1+dz2dp2)`, `B_2(x_1,.) = -(l/4)(dz1dp2-dz2dp1)`, `B_2(x_2,.) = B_2(x_3,.) = 0`,
   `B_n(x_k,.) = 0` for `n >= 3`; `{x_k, chi o x} = (Theta_kl d_l chi) o x` for generic `chi`;
   `B_2(x_0,x_0) = l^2/2`, `B_2(x_1,x_1) = -l^2/2`; the two double-commutator forms; `[x_k,g]_* = i{x_k,g}`;
   `B_2(a_k,.) = 0`, `{a_k,a_l} = Theta_kl(x_*)`; `a_k` in `u` = `[-t up1, t up2, -r_* - s uz1, -s uz2]`;
   `r_00(u)` and `r_02(u)` as stated; `{f,g}_y = eps {f,g}_u`; `x_2 = a_2`, `x_3 = a_3`; the cross-term divergence
   identity; `B_n(P,h) = i^n x real` for real `P,h`, `n = 1..4`.
2. `python -u proposals/172-a-rank4-localized-coordinate-symbols/op172.py` (about 20 s) -> `op172.out`.
   Two-degree-of-freedom kernel checks: `W(x_0)W(h)`, `W(x_1)W(h)`, `W(x_2)W(h)`, `(X_0X_0 - Y_0Y_0)W(h)` with
   `p_* != 0`, `X_0X_2W(h)` all equal `W(sum B_n)` with `max|diff| <= 2.7e-17` (scales 8e-3..1.2e-1); TEETH: dropping
   `B_2(x_0,h)` gives `max|diff| = 5.55e-03` -> `TEETH bit`; `ALL OPERATOR CHECKS PASSED`.
3. `python -u proposals/172-a-rank4-localized-coordinate-symbols/num172.py C` (under 10 min) -> `num172-C.out`.
   Cases `(sigma, eps, varpi)` = (0.1,0.4,0.4), (0.3,0.2,0.2), (0.6,0.1,0.1), (0.6,0.05,0.3), chart and frozen,
   six symbols (defect `l^2/2`, `a_0`, `x^(2)_0`, `r_00`, `r_02`, drift). Invariants:
   `C1 worst rel. deviation from recorded closed forms: 2.33e-10` (sharp `G(W)` and `G(W')` vs appH L673-681,
   L733-735, L769-785 and the implied `a_0` model value; `x^(2)_0` has no recorded closed form, so C1/C2 skip it
   and only C4 is checked for it), `C2 worst layer-cake rel. deviation: 3.86e-08`,
   `C3 worst cross-term identity rel. deviation: 5.13e-07`, `C4 two-sided bound holds on all cases: True`,
   `PART C PASSED`.
4. `python -u proposals/172-a-rank4-localized-coordinate-symbols/num172.py C5v1` -> `num172-C5v1.out`
   (`varpi = 1`, `sigma` in {0.1, 0.3}, `eps` in {0.1, 0.05, 0.025}): residual `R = (N - Gbar - Xi_P)/Gbar` (the scripts print the bracket term as `X_P`) obeys the
   explicit bound everywhere; `R/eps^2` is stable (`worst ratio of R/eps^2 between eps and eps/2: 1.011`);
   e.g. frozen `sigma = 0.1`, `eps = 0.025`: `a_0` 0.5960, `r_00` 9.534, `r_02` 4.885, `x^(2)_0` 4.852 (in units
   of `eps^2`).
5. `python -u proposals/172-a-rank4-localized-coordinate-symbols/num172.py C5v05` -> `num172-C5v05.out`
   (`varpi = 0.5`, `sigma` in {0.1, 0.3, 0.6}): bound everywhere, `worst ratio ... 1.060`; then C5b at
   `varpi = eps` (`sigma = 0.3`): `R/eps` = 1.5..1.8 (`a_0`) and 49..71 (`r_00`), collar term
   `Gbar/G(W) - 1` about `2.6..3.3 eps` (`a_0`) and `4.5..7.0 eps` (`r_00`).
6. `python -u proposals/172-a-rank4-localized-coordinate-symbols/num172.py T` -> `num172-T.out`.
   T1/T2 (`sigma = 0.3`, `eps = 0.1`, `a_0`, `varpi` = 0.1, 0.025, 0.00625): `N/G(W)` = 1.51, 1.86, 4.11 (chart),
   so the tail-free bracket `[G(W), G(W')]` is violated for `varpi < eps` (`N > G(W')`: True) and
   `||B>=1||^2 varpi/(eps^2 G(W))` stays at 2.2, 1.99, 1.93: the `eps^2/varpi` blow-up of the sharp limit.
   T3 (`varpi = 0.5`): chart-localized `N/Gbar_coord - 1` scales as `eps^2` (e.g. `r_00`, `sigma = 0.3`:
   27.93, 26.90 in units of `eps^2` at `eps` = 0.1, 0.05) while `N/Gbar_model - 1` stays at 1.52, 1.11 (and 34.8,
   30.7 at `sigma = 0.6`): wrong pairing does not converge. T4: localizer gap for `k = 2,3` with `N_k = 0`:
   `ratio/sigma` -> 1.7146 (`k = 2`), 1.4253 (`k = 3`), asserted to 5% at `sigma = 0.0125`;
   `T4: first-order localizer gap with N_2 = N_3 = 0 confirmed`.
7. `python proposals/172-a-rank4-localized-coordinate-symbols/num172.py quick` (about 2 min): smoke test of C and C5
   at reduced grids (gatekeeper can edit `cases` / `grid_se` for off-default parameters).
8. `python proposals/172-a-rank4-localized-coordinate-symbols/derive172_r2.py` -> `derive172_r2.out`:
   `payload_src_r1.tex sha1 7662e495... 8304 B, CRLF=73 (CRLF, not LF): pinned OK`; `H1 applied exactly once (+214 B)`;
   `H2 applied exactly once (+4 B)`; `H3 applied: 6 sites, each exactly once (+18 B)`; the stale-text guard fires on
   all four stale patterns in the r1 source (`X_P`, `on-a-line`, `old-operator-list`, `old-recorded-averages`), is
   CLEAN on the r2 source, and its four positive controls fire (`CTRL-FIRED stale:...`);
   `command names: r1 subset of r2; new names: ['\\Xi']`;
   `backslashes: r1 705, r2 723, delta +18 = H1 +12 + H2 +0 + H3 +6`;
   `wrote payload_src_r2.tex sha1 d69c4190f0651d13cdba1deeeb0e6226797c3972 8534 B CRLF=73 (delta +230 B)`.
9. `python proposals/172-a-rank4-localized-coordinate-symbols/make172_r2.py` -> `make172_r2.out`:
   `anchor unique; directly preceded by the item-171 closer: OK`; `payload_src_r2.tex sha1 d69c4190... 8534 B: pinned OK`;
   `payload guards: CLEAN`; 36 `CTRL-FIRED` lines (the 23 kit controls; 5 r1 forbidden-token controls; 4 new
   stale-text forbidden-token controls `stale-XP`, `stale-line`, `stale-Nk-recorded`, `stale-recorded-avg`;
   2 escape-survival controls; required-tokens; no-ref) and the `\mathcal W_{s,t}` negative control;
   `escape-survival: CLEAN`; `required-tokens: CLEAN` (r1 tokens with `|\Xi_P|...` in place of `|X_P|...`, plus
   `\Xi_P&=-\frac{1}{(2\pi)^2}`, the corrected snippet sentence, "profile averages of the coordinate-window values up
   to", "vanishes only on a null set.");
   `PRE   sha1 19931a9aeb672a4609f7ca6bf4b94c75e2d8ed3c  1063463 B`,
   `INS   sha1 70b5adbb036379402a107f63e4d5bff38a504a75  8536 B  CRLF=74`,
   `POST  sha1 6b78f57bfe32fe5059dffa0a689a5ef3e09396b1  1071999 B`, anchor PRE line 958 / POST line 1032, payload
   POST lines 958-1031, `POST recomputed by slicing: OK`.
10. `python scripts/payload_kit.py selftest` -> `selftest172-r2.out`:
   `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`.
11. `python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/172-a-rank4-localized-coordinate-symbols/appH-spliced-r2.tex --probe "Localized coordinate symbols and the recorded window norms"`
   -> `cert172-r2.out`: POST sha1 `6b78f57b...` (1,071,999 B), `rc=[0, 0, 0, 0]`, undefined citations 0, undefined
   references 0, multiply defined 0, bibtex warnings 0, `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`,
   503 pages, probe 1, `git diff --check` rc=0 with control FIRED, scratch trees removed, `CERT PASS`.

The r1 outputs `make172.out` and `cert172-r1.out` remain as the r1 record. Independent splice check (inline, this
round): `POST r2 = PRE[:i] + INS r2 + PRE[i:]` at the anchor offset, `INS r2 = payload_src_r2.tex + CRLF`,
`len(POST r2) - len(POST r1) = 230 = len(INS r2) - len(INS r1)`, and INS r2 differs from INS r1 on exactly the
payload lines 22, 30, 32, 35, 50, 67, 69, 70, 71 (H2 at 22; H3 at 30, 32, 35, 50, 67, 69; H1 at 70-71).

## Decisions Taken

- **Target kept** (see "Target choice"): residual 1 of review-171-r2 is the only residual touching the coordinate
  symbols the dictionary consumes; C9 stays queued.
- **Recovery statement built on the exact layer-cake average `Gbar_P`, not on the sharp value.** First attempt
  compared the localized norm with the sharp `G_P(s,t)` at `varpi = eps`: correct `O(eps)` rate but large constants
  (the collar factor alone is about `(1+varpi)^{2d+4} - 1`; e.g. `r_00`, chart, `sigma = 0.3`, `eps = varpi = 0.1`:
  C5b gives `R = 5.45` and `Gbar/G(W) - 1 = 0.556`, so `N/G(W) - 1 = 9.0`). Comparing with `Gbar_P` (an exact average of the recorded closed forms, for the symbols that have one) removes
  the collar error and leaves an `O(eps^2)` residual at fixed collar width. Rejected: sharp-only statement (weaker
  and misleading about constants).
- **Uniform constant left uncomputed**, with explicit computable bounds given instead; rejected: quoting
  numerically fitted constants in the manuscript (they would be numbers appearing nowhere else).
- **Window values only at the recorded frame**; the operator identities are stated at every base point. Rejected:
  claiming base-point uniformity of the window recovery (shears do not preserve coordinate windows).
- **Notation**: collar width `\varpi`, step `\Upsilon`, windows `\mathcal W_{s,t}`, values `\mathcal G_P`.

- **r2: finding 3 adopted** (rename `X_P` -> `\Xi_P`): it removes the clash with the matrix coordinates `X_k`
  in the same display at no cost; `\Xi` has no use in `sec:status-A`. Rejected: keeping `X_P` (legal but confusable).
- **r2: corrected snippet taken verbatim** from review-r1 rather than reworded, so the re-review can be mechanical.

## Milestone assessment

Routine. A DERIVED bounded sub-lemma on the error-control side of the Problem A edge; it does not derive the
matrix-to-dictionary map or the identification with `H_D`/`U_ent`, establishes no new no-go ruling out a class of
routes, finds no error in merged text, proposes no label or structural change.

## Status-label recommendation

Current critical-path list (ch17 + ledger): A, B, C, D1, E, F, G-derived, N. Affected labels: none. Problem A stays
"Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."

## Author decision needed

None.

## Remaining open step

To close Problem A's Missing step one still needs an error-controlled identification of the algebraic inclusion
generated by `K_0` or `[X-hat,Phi]` with `H_D` or `U_ent` for the general model, plus (ch17) the continuum limit and
the error at each order in Theta. On this edge, in derivation-first order:
1. (positive, on path) C9 and the higher-order D-transcription constants (error at each order in Theta,
   conditional) -- queued residual 4 of review-171-r2.
2. (positive, on path) the window recovery at base points off the frame: the coordinate windows are not invariant
   under the shear flows, so one needs either sheared windows or a chart-covariant window family; the operator
   identities of this package already hold everywhere.
3. (positive) a computed value of the uniform constant `C(d, Upsilon, sigmabar)` for `d <= 4` (finite-dimensional
   norm-equivalence constants), turning the uniform `O(eps^2)` statement into a numerical bound.
4. (sharpening only, bottom) closed all-order `calD_n` and a matrix-only lemma (b) (review-171-r2 residuals 2 and 3).
Unrouted and untouched: the continuum limit, selection of `(alpha, n)`/ordering/`kappa`, fluctuations,
identification with `H_D`/`U_ent`.

## Special instructions for the gatekeeper

- Do not let the payload be read as covering base points off the recorded frame for the window values, as giving
  the value of `C`, or as an identification with `H_D`/`U_ent`.
- Re-check: (i) the `B_2(x_1,.)` sign (sympy line 2 of `sym172.out`; also `B_2(x_1,x_1) = -l^2/2 = S_11`);
  (ii) the factor `eps^{n-1}/(2^{n+1} pi)` in the collar bound (`||W(f)||_HS = (2pi)^{-1} eps^{-1} ||f~||_{L^2(d^4u)}`
  and `B_n = eps^n B^1_n`); (iii) the sign of `Xi_P` (sympy identity and C3 numerics agree to 5e-7);
  (iv) that the two-sided bound holds at off-default `(sigma, eps, varpi)`, e.g. run
  `python proposals/172-a-rank4-localized-coordinate-symbols/num172.py quick` and edit `cases` / `grid_se`;
  (v) the claim "first order in sigma for every nonzero window profile" relies on 171's attainment argument.
- The numbers in the reproduction pack are script outputs, not manuscript content; the payload quotes none of them.
