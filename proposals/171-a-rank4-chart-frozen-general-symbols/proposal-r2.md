# Proposal 171-a-rank4-chart-frozen-general-symbols, round 2

## Result

Round 2 changes wording and notation only (review-r1 findings 1-4; hunk list under Proposed changes); the mathematics, the claims and the numerics are those of round 1. This package gives a positive, derivation-grade answer to C11: the comparison of the chart products `Q(f)Q(g)` on the rank-4 chart with the frozen (constant-`Theta(x_*)`) products, for general smooth symbols, with explicit error bounds. It rests on one new exact identity and uses the item-170 lemma (appH L844-893) as an established input.

1. **Exact factorization (DERIVED, exact identity).** In complex notation `w = x_0 + i x_1`, `z = x_2 + i x_3`, the chart is `w = -ell zeta conj(p)`, `z = -ell zeta`, and for every base point `y_* = (zeta_*, p_*)`, `zeta_* != 0`:

       x = M o phi,   phi(zeta, p) = (zeta, p_* + (conj(zeta)/conj(zeta_*)) (p - p_*)),

   with `M(y) = x_* + Dx(y_*)(y - y_*)` the frozen map of appH L645, and `z o M = z`. The chart is the frozen map composed with a fibrewise rotation-dilation of the momenta. Hence `Q(f) = W(F o phi)` and `Q_*(f) = W(F)` with `F = f o M`, and `Q(x_k) - Q_*(x_k) = N_k` (consistent with appH L667, `Delta x_k = x^(2)_k`).
2. **Map comparison (DERIVED, explicit constant).** For `0 < s < r_*`, `sigma = s/r_*`, `gamma(sigma) = (3-3 sigma+sigma^2)/(3(1-sigma)^3)` and `f` in `C^1` with compact support in the slab `|z - z_*| <= s`:

       ||Q(f) - Q_*(f)||_HS <= sigma gamma(sigma)^{1/2} (2 pi)^{-1} || |p-p_*| grad_p F ||_{L^2(d^4y)},

   and the same with `F` replaced by `f o x` and the constant by `sigma(1+sigma)gamma(sigma)^{1/2}`. In the second form the momentum derivatives are the matrix commutators `(i/ell)[X_{j+1}, Q(f)]` of appH L865. The first power of `sigma` is attained for every nonzero window profile (exact argument, item 6 of Research).
3. **Products, G1 = chart minus frozen-model products (DERIVED).** From the telescoping identity (appH L664) in operator form:

       ||Q(f)Q(g) - Q_*(f)Q_*(g)||_HS <= ||Q(f)-Q_*(f)||_HS ||g||_A + ||f o M||_A ||Q(g)-Q_*(g)||_HS.

   On frozen windows (`f o M = Phi(R(y-y_*))`, item-170 profiles and `R`), all norms depend on `(ell, r_*, s, t, p_*)` only through `eps = ell r_*/(s t)`, `sigma` and the polar angle `theta_*` of `zeta_*` (exact window universality, `phi -> phi_sigma(u) = (u_zeta, (1 + sigma e^{i theta_*} conj(u_zeta)) u_p)`). The relative bound is `sigma gamma^{1/2} L_sigma`, with `L_sigma` an explicit profile constant. Adding the item-170 bound for the flat frozen pair gives

       ||Q(f)Q(g) - sum_{n<N} Q_*(B*_n(f,g))||_HS <= (sigma gamma(sigma)^{1/2} L_sigma + K_N eps^N) ||Q_*(g)||_HS :

   chart products of window symbols are the frozen Moyal products at `Theta(x_*)` up to relative `O(s/r_*) + O((4 N_win)^{-N/2})`, with no smallness of `ell`.
4. **G2 = the frozen-model defect of appH L732 for general symbols (DERIVED, with an explicit first-order constant).** For the comparison with the chart quantization of the frozen Moyal series, the order-0 terms cancel exactly, and

       ||Q(f)Q(g) - sum_{n<N} Q(B*_n(f,g))||_HS <= K^sigma_N eps^N ||Q(g)||_HS + sum_{1<=n<N} eps^n (||calD_n||/||Psi||) ||Q_*(g)||_HS,

   with `calD_n` vanishing at `sigma = 0`, and `calD_1` in closed form from the exact Poisson defect of `phi` (only the mixed blocks, `+-(conj(zeta)/conj(zeta_*) - 1)`), `||calD_1|| <= (sigma/(2(1-sigma))) || |d_zeta Phi||d_p Psi| + |d_p Phi||d_zeta Psi| ||`. The `sigma`-dependent part of this bound is at most of relative order `eps sigma = ell/t`; the bound also carries the chart truncation term `K^sigma_N eps^N`, and no comparison of the actual sizes of G1 and G2 is claimed (in the tested range G2 exceeds G1 at every point, because G2 contains the chart truncation remainder: over the 24 points of the six pair runs, G1/||Q_*g|| ranges over 3.4e-4..0.133 and G2/||Q_*g|| over 0.063..1.35, with G2/G1 >= 3.7; review-r1 finding 1).
5. **Numerical verification (genuine two-degree-of-freedom operators).** All bounds were checked on Weyl-quantized operators built as matrices on a 2D position grid (up to 3,136 x 3,136), with chart symbols evaluated literally as `f(x(y))` (the factorization is not used to build them), four complex/real compactly supported profiles, three directions, `p_* != 0`, `sigma` in {0.05, 0.15, 0.3, 0.5} and `eps` in {0.5, 0.2}; symbol-level checks run to `sigma = 0.9`. Worst ratios (all bounds hold with margin, worst 0.376 for lemma (a)) and teeth are in the reproduction pack. In the tested range (`eps >= 0.2`) the actual G2 is dominated by the chart order-`eps^2` truncation remainder; the `eps sigma` part is verified separately as the operator identity `||W(B_1(f,g) - B*_1(f,g) o x)||_HS = (2pi)^{-1}||calD_1||`.

**Classification.** A DERIVED sub-lemma within a PROGRAMME CONDITIONAL problem: the chart-versus-frozen half of the ch17 "error at each order in `Theta`" requirement on this background and Weyl pair, complementing item 170's chart-truncation half.

**Not established:** coverage of the coordinate symbols themselves (not compactly supported; their recorded window norms are not reproduced by these bounds); closed forms for `||calD_n||` with `n >= 2`; any uniformity as `s -> r_*` (the slab reaches `r = 0`, `gamma` diverges); C9; the continuum limit; any `(alpha,n)`/ordering/`kappa` selection; fluctuations; identification with `H_D` or `U_ent`. Problem A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

Notation (r2): `gamma(sigma)` is the tau-integral constant called `kappa(sigma)` in round 1 (renamed to avoid the ordering parameter `kappa` of appH L184-188); `calD_n`, `calD_1` (`\mathcal D_n`, `\mathcal D_1` in the payload) are the defect functions called `D_n`, `D_1` in round 1 (renamed to avoid the fields `D_k = Theta_kl d_l` of the item-170 paragraph). Where `kappa` below refers to the ordering parameter (selection lists), it is unchanged.

## Target and status

- **Ledger (problem-ledger appendix, appH L15-20, verbatim):** "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." ch17 L377-378: "OPEN; CRITICAL PATH for the matrix-derived label". No discrepancy.
- **Original target.** The Missing step (appH L895-902 at PRE): an error-controlled identification of the algebraic inclusion generated by `K_0` (or of `[X,Phi]`) with `H_D` or `U_ent`, for the general non-quadratic matrix model, before the composite metric. ch17 L390-392: a derivation "must specify the Hilbert space, Weyl map, continuum limit, and error at each order in `Theta`".
- **Sub-target.** C11 (item-169/170 numbering): the chart-versus-frozen comparison for general symbols, ranked first by review-r3 of item 170 ("C11, via the telescoping identity at appH L662-666"). The item-170 closer (appH L893) records it as untreated: "they control the products of the pair itself, not the frozen products of the preceding paragraphs, whose comparison with the chart products for general symbols is not treated".
- **Dependencies (all integrated):** appH L146-162 (background, chart, `Omega`, Weyl pair), L164-174 (Weyl pairs, `U_{alpha,n}`, `delta`), L176-182 (HS identity), L190-208 (local constant-`Theta` form, `Y_k`, `N_k`, model-window weight), L644-712 (frozen map `M`, `x^(2)`, telescoping identity L664, `r_kl`), L714-745 (frozen model `Q_*`, frozen-model defect L732), L747-842 (coordinate-window values), L844-893 (item 170: `||.||_A`, `B_n`, `R`, profiles, `K_N`, `eps`, commutator form of `d_p`).
- **Classification of the package:** DERIVED sub-lemma within a PROGRAMME CONDITIONAL problem. It is not a closure of Problem A or of any ch17 requirement.

## Source reading

**Digest + targeted reads** (no full scan; the package changes no definition, assumption, scope or status passage). Round 2: `review-r1.md` in full; appH L705-712, L745, L842 (closer precedent "and it closes nothing in Problem~A", three occurrences in this section, two of them in the form adopted) and L893 (item-170 closer, left untouched); PRE re-hashed at r2: sha1 `352d3688db65e5bd11e5ba45e2de13c94e607286`, 1,056,058 B, unchanged. Round-1 reading record follows. `python scripts/make_digest.py --check` printed `DIGEST CURRENT` (digest marks `dirty-chapters: yes`; I therefore re-hashed PRE myself: appH sha1 `352d3688db65e5bd11e5ba45e2de13c94e607286`, 1,056,058 B, equal to the orchestrator pin and to item 170's POST).

Read in full: `CLAUDE.md`; `scratch/digest.md` head and appH outline; appH L12-91 (ledger label, free/Poisson, general sector), L138-218 (order-`Theta^2` dichotomy through per-order vanishing), L638-902 (incompatibility locus, products remainder, frozen local model, coordinate-window values, item-170 paragraph, Missing step); ch17 L365-393; `proposals/170-*/proposal-r3.md` and `review-r3.md` in full; `proposals/170-*/remainder170.py` head and output tail (method template); `reports/ledger.md` tail (items 169-170); `reports/sme-scout-20261205-1701.md` L13-42 and L69-72 (Routes 1 and 5), L84-86. `scripts/payload_kit.py` API (L20-165, L490-520). No file was unreadable.

No `\ref`, `\label` or `\cite` is added, so no label-index run is needed for the payload; the payload relies on no labelled definition or assumption beyond the prose references "the paragraphs on the products remainder and on the frozen local model" and "the preceding paragraph", which are exact titles/positions at PRE (L644, L714, L844).

## Research and reasoning

Conventions are those of appH: `y = (zeta, p)` with `[zeta_j, p_k] = i delta_jk`, Weyl quantization `W`, Moyal product `a * b = ab + (i/2){a,b} + ...` with `{zeta_j, p_k} = delta_jk`, HS identity `||W(H)||_HS = (2pi)^{-1} ||H||_{L^2(d^4y)}` (appH L176-182: the pair has Pfaffian of modulus one, and `rho d^4x = d^4y` since `|det Dx| = ell^4|zeta|^2 = Pf Theta`). `Q(f) = W(f o x)`, `Q_*(h) = W(h o M)`, `M(y) = x_* + Dx(y_*)(y - y_*)` (appH L645, L716).

### 1. Exact factorization `x = M o phi`

With `w = x_0 + i x_1`, `z = x_2 + i x_3`, `zeta = zeta_1 + i zeta_2`, `p = p_1 + i p_2`:
`conj(zeta) p = zeta.p + i(zeta_1 p_2 - zeta_2 p_1)`, so `w = -ell zeta.p + i ell(zeta_1p_2 - zeta_2p_1) = -ell conj(conj(zeta) p) = -ell zeta conj(p)`, and `z = -ell zeta` (appH L156). `w` is bilinear in `(zeta, conj p)`, so its linearization at `y_*` is
`w_M = -ell(zeta_* conj(p) + zeta conj(p_*) - zeta_* conj(p_*))`, and `z_M = z`. Solving `w_M(zeta, p') = w(zeta, p)`:
`zeta_*(conj(p') - conj(p_*)) = zeta(conj(p) - conj(p_*))`, i.e. `p' - p_* = (conj(zeta)/conj(zeta_*))(p - p_*)`. Hence `x = M o phi` with `phi(zeta,p) = (zeta, p_* + lambda(zeta)(p - p_*))`, `lambda = conj(zeta)/conj(zeta_*)`. As a real 2x2 matrix, multiplication by `lambda` is a rotation times `|zeta|/|zeta_*|`; `lambda - 1 = conj(zeta - zeta_*)/conj(zeta_*)` has modulus `|zeta - zeta_*|/|zeta_*| = |z - z_*|/r_*`; `det D phi = |zeta|^2/|zeta_*|^2`. Consequences: `f o x = (f o M) o phi`; `x - M = x^(2)(y - y_*)` (appH L190) with `w - w_M = -ell(zeta - zeta_*)(conj(p) - conj(p_*))`, modulus `ell|v_zeta||v_p|`; for `F = x_k o M` (affine) `F o phi - F = x^(2)_k`, so `Q(x_k) - Q_*(x_k) = N_k` (appH L194, L667). Checked symbolically at a general base point (factor171.py F1-F5, F9, F10).

### 2. Map comparison, lemma (a)

Let `f in C^1` have compact support in the slab `S_s = {|z - z_*| <= s}`, `0 < s < r_*`, `F = f o M`. Since `z o M = z = -ell zeta`, `F(zeta, .) = 0` unless `|zeta - zeta_*| <= s/ell`, i.e. `a(zeta) := |zeta - zeta_*|/|zeta_*| <= sigma`; and `phi` preserves `zeta`, so `F o phi - F` vanishes off the same set. For such `zeta` put `lambda_tau = 1 + tau(lambda - 1)`; then `|lambda_tau| = |zeta_* + tau(zeta - zeta_*)|/|zeta_*| >= 1 - tau a > 0`. By the fundamental theorem of calculus,
`F(phi(y)) - F(y) = int_0^1 ((lambda - 1)(p - p_*)) . grad_p F(zeta, p_* + lambda_tau(p - p_*)) dtau`,
so by Cauchy-Schwarz (in the dot product and in `tau`)
`|F o phi - F|^2 <= a^2 |p - p_*|^2 int_0^1 |grad_p F(zeta, p_* + lambda_tau(p-p_*))|^2 dtau`.
At fixed `zeta` and `tau`, substitute `p' = p_* + lambda_tau(p - p_*)`: `d^2p = d^2p'/|lambda_tau|^2`, `|p - p_*| = |p' - p_*|/|lambda_tau|`. Hence
`int |F o phi - F|^2 d^2p <= a^2 (int_0^1 |lambda_tau|^{-4} dtau) int |p'-p_*|^2 |grad_p F(zeta,p')|^2 d^2p'`,
and `int_0^1 |lambda_tau|^{-4} dtau <= int_0^1 (1 - tau a)^{-4} dtau = gamma(a)`, with `gamma(a) = ((1-a)^{-3} - 1)/(3a) = (3 - 3a + a^2)/(3(1-a)^3)` increasing on `(0,1)`, `gamma(0) = 1` (factor171 F6). With `a <= sigma` and integrating over `zeta`, `||F o phi - F||_2 <= sigma gamma(sigma)^{1/2} || |p - p_*| grad_p F ||_2`, and the HS identity gives lemma (a). The constant is essentially sharp for the tau-integral (sampled worst ratio 0.990, factor171 F11a).

### 3. Lemma (b) (reverse form)

With `F_x = f o x`, `F = F_x o phi^{-1}`, `phi^{-1}(zeta,p) = (zeta, p_* + lambda^{-1}(p - p_*))`. Join `F_x o phi^{-1}` to `F_x` by `mu_tau = lambda^{-1}((1-tau) + tau lambda)`, `0 <= tau <= 1`; the difference is `int_0^1 ((1 - lambda^{-1})(p-p_*)).grad_p F_x(zeta, p_* + mu_tau(p - p_*)) dtau`, `|1 - lambda^{-1}| = |zeta - zeta_*|/|zeta| =: b`, `|mu_tau| = |zeta_* + tau(zeta - zeta_*)|/|zeta|`. The same steps give the factor `b^2 int_0^1 |mu_tau|^{-4} dtau <= a^2 (|zeta_*|/|zeta|)^2 (|zeta|/|zeta_*|)^4 gamma(a) = a^2 (|zeta|/|zeta_*|)^2 gamma(a) <= sigma^2 (1 + sigma)^2 gamma(sigma)`. Hence lemma (b) with constant `sigma(1+sigma)gamma(sigma)^{1/2}` (factor171 F11b, worst sampled ratio 0.936). In this form `grad_p (f o x) = (d_p f) o x` with the pushforward `d_{p_j} = -D_{j+1}/ell` of appH L856, i.e. `Q(d_{p_j} f) = (i/ell)[X_{j+1}, Q(f)]` (appH L865): the chart-versus-frozen error is controlled by the commutators of `Q(f)` with the matrices `X_2, X_3`, weighted by `|p - p_*|` (itself a function of the matrices on `zeta != 0`, appH L158-160).

### 4. The first power is attained (map comparison)

On windows (section 6) `(Phi o phi_sigma - Phi)/sigma -> V.grad_{u_p} Phi` in `L^2` as `sigma -> 0` (uniformly, with uniformly bounded support, for `Phi in C^1_c`), where `V(u) = e^{i theta_*} conj(u_zeta) u_p` (complex product read as a vector of `R^2`). `V` is a rotation-dilation field of the `u_p`-plane with dilation part `Re(e^{i theta_*} conj(u_zeta)) = zhat_* . u_zeta`, nonzero off a line. Where it is nonzero, `V.grad Phi(u_zeta, .) = 0` makes `Phi(u_zeta, .)` constant along spirals that leave every compact set, so `Phi(u_zeta, .) = 0`; by continuity `Phi = 0`. Hence `||Q(f) - Q_*(f)||_HS / (sigma ||Q_*(f)||_HS)` tends to the nonzero limit `||V.grad Phi||/||Phi||` for every nonzero profile. Numerically (scan): first-order coefficients 0.235-0.349 of `n_Phi` for the four profiles and two directions; fitted exponents 0.993 (E) and 0.990 (G1) over `sigma in {0.02, 0.04, 0.08}` (ctrl). Sharpness is claimed for the map comparison only; for G1 the first-order terms of the two telescoping summands could cancel for special pairs, and no such claim is made.

### 5. Products (G1) and Weyl pairs

Telescoping (appH L664) in operator form: `Q(f)Q(g) - Q_*(f)Q_*(g) = (Q(f)-Q_*(f))Q(g) + Q_*(f)(Q(g)-Q_*(g))`, so `||.||_HS <= ||E f||_HS ||Q(g)||_op + ||Q_*(f)||_op ||E g||_HS` and `||W(H)||_op <= ||H||_A` (item 170, appH L847) gives the displayed bound with `||g||_A = ||g o x||_A` and `||f o M||_A`. For a Weyl pair, `Q_{alpha,n}(h) = U Q(h(.+delta)) U^{-1}` (appH L170), so `Q_{alpha,n}(f) - U Q_*(f(.+delta)) U^{-1} = U (Q(f(.+delta)) - Q_*(f(.+delta))) U^{-1}`; translation by `delta = ell(-alpha, n, 0, 0)` moves `w` only, so the translates stay in the slab and all general bounds hold with translates.

### 6. Windows: exact universality and the constant `L_sigma`

Frozen window class: `f o M = Phi(R(y - y_*))`, `g o M = Psi(R(y - y_*))`, `R = diag(ell/s, ell/s, r_*/t, r_*/t)`, profiles `C^infty` with support in the product of two closed unit disks (item 170). Then `F` is supported in `|zeta - zeta_*| <= s/ell`, i.e. in the slab. Since `phi - y_*` acts on `p - p_*` by multiplication by `lambda`, which commutes with the scalar `r_*/t`, `R(phi(y) - y_*) = phi_sigma(R(y - y_*))` with `phi_sigma(u) = (u_zeta, (1 + sigma e^{i theta_*} conj(u_zeta)) u_p)`: indeed `lambda - 1 = conj(zeta - zeta_*)/conj(zeta_*) = (s/ell) conj(u_zeta) / ((r_*/ell) e^{-i theta_*}) = sigma e^{i theta_*} conj(u_zeta)` (factor171 F7). `R = eps^{1/2} S` with `S` symplectic (the product of the `zeta`- and `p`-scales of `S` is `(ell r_*)/(s t eps) = 1`), so `W(H(R(y - y_*)))` is unitarily equivalent to the `hbar = eps` Weyl quantization of `H`; every norm below is therefore a function of `(eps, sigma, theta_*)` and the profiles (numerically: changing `(ell, r_*, p_*)` from `(0.05, 1, (0.3,-0.5))` to `(0.02, 3, (-1.2, 0.8))` at fixed `(sigma, eps, theta_*)` changes `E_f, G1, G2, R2chart, ||Q(g)||_op` by at most `1.4e-10` relative, ctrl C6). Scalings: `d^4y = eps^{-2} d^4u`, so `||Q_*(f)||_HS = ||Phi||_2/(2 pi eps)` and `(2pi)^{-1}|| |p-p_*| grad_p F ||_2 = n_Phi/(2 pi eps)` (`|p - p_*| |grad_p F| = |u_p||grad_{u_p} Phi|`); `||.||_A` is invariant under affine changes of variable, so `||g o x||_A = ||Psi o phi_sigma||_A` and `||f o M||_A = ||Phi||_A`. Inserting into section 5 gives `||G1||_HS <= sigma gamma^{1/2} L_sigma ||Q_*(g)||_HS`. `L_sigma` depends on `theta_*` only through `||Psi o phi_sigma||_A`, which is finite and continuous in `(sigma, theta_*)` for `sigma < 1` (smooth compactly supported composite).

### 7. Frozen truncation (item 170 applied to the frozen pair)

`Q_*(f) = Q(f')` with `f' = f o M o x^{-1} in C_c^infty(Omega)` (support in the slab, inside `zeta != 0`), and `f' o x = F = Phi(R(y - y_*))` is exactly an item-170 window symbol; item 170's `B_n(f', g') o x` is the flat order-`n` term of `(F, G)`, which is `B*_n(f,g) o M`. So appH L878 gives `||Q_*(f)Q_*(g) - sum_{n<N} Q_*(B*_n(f,g))||_HS <= K_N eps^N ||Q_*(g)||_HS` with item 170's `K_N(Phi, Psi)`. With section 6 and the triangle inequality, the combined display of the payload follows. Both small parameters are available together exactly in the recorded regime of appH L208 (`s << r_*` and `s t >> ell r_*`; at `t = s`: `s^2 >> ell r_*`, `s << r_*`).

### 8. The frozen-model defect (G2) for general symbols

Symbol of `Q(f)Q(g) - sum_{n<N} Q(B*_n(f,g))`: `Q(f)Q(g) = W((F o phi) * (G o phi))`, and `Q(B*_n(f,g)) = W(B*_n(f,g) o M o phi) = W(B^0_n(F,G) o phi)`. Expanding the chart product to order `N` (item 170's `B_n(f,g) o x = B^0_n(F o phi, G o phi)`):
`symbol = Rem_N(F o phi, G o phi) + sum_{n<N} [B^0_n(F o phi, G o phi) - B^0_n(F,G) o phi]`, and the `n = 0` bracket is `(FG) o phi - (FG) o phi = 0`. On windows every order-`n` term carries `eps^n` (one `zeta`- and one `p`-derivative per order, scales `ell/s` and `r_*/t`), so the `n`-th bracket is `eps^n calD_n o R(. - y_*)` with `calD_n = B^1_n(Phi o phi_sigma, Psi o phi_sigma) - B^1_n(Phi, Psi) o phi_sigma`, and its HS norm is `eps^n ||calD_n||_2 /(2 pi eps) = eps^n (||calD_n||/||Psi||) ||Q_*(g)||_HS`. `Rem_N` is bounded by appH L878 applied to the chart symbols `f, g` themselves, whose profiles are `Phi o phi_sigma`, `Psi o phi_sigma` (`f o x = (Phi o phi_sigma)(R(y - y_*))`; the item-170 scaling argument needs only `f, g in C_c^infty(Omega)`, which the slab guarantees even though `Phi o phi_sigma` is supported in `|u_p| <= 1/(1 - sigma)`), giving `K^sigma_N eps^N ||Q(g)||_HS`. `calD_n(0) = 0` since `phi_0 = id`; `calD_n` is smooth in `sigma`.

`calD_1`: `{H o phi, K o phi} = grad H(phi)^T (D phi J D phi^T) grad K(phi)`. With `D phi = [[1, 0], [C, Lambda]]` (`Lambda` the matrix of multiplication by `lambda`, `C = d_zeta(lambda (p - p_*))`), `D phi J D phi^T - J = [[0, Lambda^T - 1], [-(Lambda - 1), C Lambda^T - Lambda C^T]]`, and the `(p,p)` block vanishes identically (factor171 F8: printed block `0`; F8a-d). Hence `calD_1 = (i/2)[(Gamma grad_{u_zeta} Phi).grad_{u_p} Psi - grad_{u_p} Phi.(Gamma grad_{u_zeta} Psi)] o phi_sigma`, `Gamma` the matrix of multiplication by `sigma e^{i theta_*} conj(u_zeta)` (window form of `Lambda - 1`, evaluated at `u_zeta`, which `phi_sigma` does not move). On the support `|u_zeta| <= 1`, so `|Gamma| <= sigma`, and `||h o phi_sigma||_2 <= (1 - sigma)^{-1}||h||_2` (`det D phi_sigma = |1 + sigma e^{i theta_*} conj(u_zeta)|^2 >= (1 - sigma)^2`), which gives the payload's bound on `||calD_1||`. The closed form equals the definition to `<= 1e-4` relative `L^2` (pair runs, C5b), and the operator-level identity `||W(B_1(f,g) - B*_1(f,g) o x)||_HS = (2pi)^{-1}||calD_1||` holds on the grid (C5c). Order count: relative to `||Q_*(g)||_HS`, G2 is `eps sigma c_1 + O(eps^2 sigma) + K^sigma_N eps^N (1 - sigma)^{-1}`, with `eps sigma = (ell r_*/(s t))(s/r_*) = ell/t`. For comparison, the integrated coordinate-symbol defect (appH L732, symbol `S_00 = ell^2/2` against `x_0^2 ~ t^2`) is `~ eps^2 sigma^2/2` relative; the coordinate symbols are outside the compact-support class, so this is a consistency of orders, not a derived special case.

### 9. Relation to the integrated text

- The commutator analogue (appH L196-204: frozen commutator remainder `<= (s/r_*)` times the frozen term, at every order in `ell`) is the commutator counterpart of the G1 bound: both are first order in `s/r_*` and need no smallness of `ell`.
- The item-170 bound controls the chart Moyal truncation (parameter `eps`); this package controls the chart-to-frozen transfer (parameter `sigma`). Together they give the chart products of window symbols in terms of the constant-`Theta(x_*)` Moyal calculus of the flat Abelian class (appH L90ff), with the two independent relative errors `O(sigma)` and `O(eps^N)`, and the chart quantization of that calculus with error `O(eps sigma) + O(eps^N)`.
- For the coordinate symbols, the general first-order term `E(x_k) = N_k` reproduces the recorded generator of `r_kl` (appH L652-667); their recorded window norms (L673-842) are not reproduced, as those symbols are not compactly supported.

### 10. Literature

No literature result is imported and no citation enters the payload. SME scout Route 5 (freeze-unfreeze/globalization; arXiv:2512.12646, arXiv:1806.06401, arXiv:2605.19079) and Route 1 (Beltita-Beltita arXiv:1203.0974; Hormander DOI 10.1002/cpa.3160320304) were triaged as leads only; the derivation above uses none of them, and their content is **not independently verified** here. The factorization `x = M o phi` is specific to this chart and is derived from appH L156 alone.

### 11. Fork record (directive 2026-10-15 / 2026-11-20)

This is a positive result, not a no-go. Its limits and the avenues they open, ranked derivation-first:
1. **Localized coordinate symbols** (positive-aimed): apply the lemmas to `chi x_k` with `chi` a window cutoff, to derive the recorded window norms of appH L673-842 as special cases with explicit cutoff errors; consumes sections 2 and 5 directly.
2. **All-order symbol of G2** (positive-aimed): `phi` is fibre-linear with a conformal factor, so the pulled-back product `(H o phi^{-1}) * (K o phi^{-1})` composed with `phi` is the chart star product; a closed form of `calD_n` for all `n` would turn the G2 bound into an exact per-order identity (ch17 "error at each order in `Theta`").
3. **Matrix-only statement** (positive-aimed): lemma (b) already expresses the error through `[X_2, Q(f)]`, `[X_3, Q(f)]` and `p - p_*` (a function of the matrices); stating windows and profiles through matrix functional calculus would remove the chart from the hypotheses.
4. Continuum limit, `(alpha,n)`/ordering/`kappa` selection, fluctuations, identification with `H_D`/`U_ent`: unchanged; no edge is opened by this package.

## Claim classification

| # | claim | class |
|---|---|---|
| K1 | `x = M o phi`, `phi = (zeta, p_* + (conj zeta/conj zeta_*)(p-p_*))`, `z o M = z`; `Q(f) = W((f o M) o phi)`; `Q(x_k) - Q_*(x_k) = N_k` | established identity (exact; symbolic F1-F5, F9, F10) |
| K2 | lemma (a): `||Q(f)-Q_*(f)||_HS <= sigma gamma(sigma)^{1/2} (2pi)^{-1} || |p-p_*| grad_p(f o M) ||_2`, `f in C^1_c(slab)` | established derivation (section 2; F6, F11a; scan worst 0.345; operator worst 0.376) |
| K3 | lemma (b): same with `f o x` and `sigma(1+sigma)gamma^{1/2}`; commutator reading via appH L865 | established derivation (section 3; F11b; scan worst 0.341; operator worst 0.365) |
| K4 | first power of `sigma` attained in the map comparison for every nonzero window profile | established derivation (section 4); numerics (exponents 0.993/0.990) are corroboration |
| K5 | G1 operator bound; Weyl-pair transport | established derivation (section 5) |
| K6 | window universality in `(eps, sigma, theta_*)`; relative G1 bound `sigma gamma^{1/2} L_sigma` | established derivation (section 6; C6 numerics 1.4e-10) |
| K7 | chart products = frozen Moyal series at `Theta(x_*)` up to `(sigma gamma^{1/2} L_sigma + K_N eps^N)` relative | established derivation, conditional only on the integrated item-170 lemma (section 7) |
| K8 | G2 decomposition; `calD_n(0) = 0`; closed `calD_1` from the Poisson defect; `||calD_1||` bound; order `eps sigma = ell/t` | established derivation (section 8; F8; C5, C5b, C5c numerics) |
| K9 | `||calD_n||` for `n >= 2` only as defined quantities `O(sigma)` (no closed constants) | established qualitative bound; closed form unresolved |
| K10 | coordinate symbols, recorded window norms as special cases; continuum limit; selection; fluctuations; identification with `H_D`/`U_ent` | unresolved; not claimed |
| K11 | SME Route 1/5 literature | not used; not independently verified |

## Proposed changes

### Changes from r1 (hunk list; applied by `derive171_r2.py` to the hash-pinned `payload_src_r1.tex`)

| hunk | finding | r1 text | r2 text | count |
|---|---|---|---|---|
| H1 | 1 (major) | `The chart products are closer to the chart quantization of the frozen products,` | `The chart products can also be compared with the chart quantization of the frozen products,` (review's corrected snippet, verbatim) | 1 |
| H2 | 1 (optional wording) | `is thus of order \(\varepsilon\sigma=\ell/t\) up to ... itself is of order \(\sigma\).` | `is thus at most of order \(\varepsilon\sigma=\ell/t\) up to ... itself is at most of order \(\sigma\).` | 1 |
| H3 | 2 | `D_n` | `\mathcal D_n` | 4 |
| H4 | 2 | `D_1` | `\mathcal D_1` | 2 |
| H7 | right-margin (kit `long-inline` fired on the renamed inline definition, 98 B > 90 B) | `\(\mathcal D_n=B^1_n(...)-B^1_n(\Phi,\Psi)\circ\phi_\sigma\)` | `\(\mathcal D_n\) is \(B^1_n(...)-B^1_n(\Phi,\Psi)\circ\phi_\sigma\)` (same definition, split) | 1 |
| H5 | 3 | `\kappa(\sigma)` | `\gamma(\sigma)` | 6 |
| H6 | 4 (optional) | `and Problem~A remains OPEN, CRITICAL PATH and PROGRAMME CONDITIONAL.` | `and it closes nothing in Problem~A.` | 1 |

No other byte changes. Command-name delta r1 -> r2 is exactly `\kappa -6, \gamma +6, \mathcal +6` (asserted, with a positive control). `\gamma` does not occur in the Problem A section; `\mathcal D` does not occur there either, and the only other `\mathcal` in the payload is the integrated `(4\mathcal N)^{-1/2}`. Finding 5 (optional "there" in the integrated item-170 closer at L893) is not applied: that text is integrated and is not edited by this package (D4, D8).

**File: `chapters/appH-microscopic-proofs.tex`.** Insert one new paragraph in `sec:status-A`, immediately **before** the two-line anchor

    \paragraph{Missing step.}
    An error-controlled identification of the algebraic inclusion generated

which occurs exactly once (PRE line 895) and is directly preceded by the item-170 paragraph ending "...identify the algebraically generated set with \(H_D\) or \(U_{\mathrm{ent}}\), and Problem~A remains OPEN, CRITICAL PATH and PROGRAMME CONDITIONAL." followed by one blank line (the generator asserts this adjacency). Nothing is replaced or removed; all existing text stays. The paragraph adds no `\label`, `\ref` or `\cite`; its last sentence is the single scoped status sentence, in the section's form "and it closes nothing in Problem~A" (appH L711-712, L745, L842). The block below is byte-identical, after LF normalisation, to `payload_src_r2.tex`; the spliced payload `payload-r2.bin` is this block in CRLF plus one trailing blank line.

```latex
\paragraph{Chart and frozen products of general symbols on the rank-\(4\) chart.}
Keep the background, the chart \(x\), the pair \((\zeta,p)\), the base point \(y_*=(\zeta_*,p_*)\), the frozen map \(M\), the frozen model \(Q_*(h)=W(h\circ M)\) and the components \(N_k\) of the paragraphs on the products remainder and on the frozen local model, and the Hilbert--Schmidt identity, the norm \(\|\cdot\|_A\), the terms \(B_n\), the matrix \(R\), the profiles, \(K_N\) and \(\varepsilon\) of the preceding paragraph.
Write \(\|H\|_A\) also for functions \(H\) of \(y\), so that \(\|h\|_A=\|h\circ x\|_A\), and let \(B^*_n(f,g)\) be the order-\(n\) term of the Moyal product at the constant bivector \(\Theta(x_*)\), so that \(B^*_n(f,g)\circ M\) is the order-\(n\) term of the pair applied to \(f\circ M\) and \(g\circ M\).
Read \(\zeta\), \(p\), \(w=x_0+\mathrm ix_1\) and \(z=x_2+\mathrm ix_3\) as complex numbers.
Then the chart is \(w=-\ell\zeta\bar p\), \(z=-\ell\zeta\), and exactly
\[
x=M\circ\phi,\qquad \phi(\zeta,p)=\Bigl(\zeta,\;p_*+\frac{\bar\zeta}{\bar\zeta_*}\,(p-p_*)\Bigr),
\]
while \(z\circ M=z\): the chart is the frozen map composed with a rotation and dilation of the momenta about \(p_*\) by the factor \(\bar\zeta/\bar\zeta_*\).
Hence, with \(F=f\circ M\), one has \(Q(f)=W(F\circ\phi)\) and \(Q_*(f)=W(F)\), and \(Q(x_k)-Q_*(x_k)=N_k\) for the coordinate symbols.
Fix \(0<s<r_*\), put \(\sigma=s/r_*\) and \(\gamma(\sigma)=(3-3\sigma+\sigma^2)/(3(1-\sigma)^3)\), and let \(f\) be continuously differentiable with compact support in the slab \(|z-z_*|\le s\).
On that slab \(|\bar\zeta/\bar\zeta_*-1|\le\sigma\), and the factor \(1+\tau(\bar\zeta/\bar\zeta_*-1)\) has modulus at least \(1-\tau\sigma\) for \(0\le\tau\le1\).
The Cauchy--Schwarz inequality along the segment joining \(F\) to \(F\circ\phi\), the change of variables in \(p\) and the Hilbert--Schmidt identity therefore give
\[
\bigl\|Q(f)-Q_*(f)\bigr\|_{\mathrm{HS}}\le\frac{\sigma\,\gamma(\sigma)^{1/2}}{2\pi}\,\bigl\||p-p_*|\,\nabla_pF\bigr\|_{L^2},
\]
with the \(L^2\) norm in \(\mathrm d^4y\), and the same with \(F\) replaced by \(f\circ x\) and \(\sigma\gamma(\sigma)^{1/2}\) by \(\sigma(1+\sigma)\gamma(\sigma)^{1/2}\); in that form \(\nabla_p(f\circ x)\) is the symbol of the commutators \(Q(\partial_{p_j}f)=(\mathrm i/\ell)[X_{j+1},Q(f)]\) of the preceding paragraph.
The telescoping identity of the paragraph on the products remainder reads
\[
Q(f)Q(g)-Q_*(f)Q_*(g)=\bigl(Q(f)-Q_*(f)\bigr)Q(g)+Q_*(f)\bigl(Q(g)-Q_*(g)\bigr),
\]
so for \(f,g\) of this kind
\[
\bigl\|Q(f)Q(g)-Q_*(f)Q_*(g)\bigr\|_{\mathrm{HS}}\le\bigl\|Q(f)-Q_*(f)\bigr\|_{\mathrm{HS}}\,\|g\|_A+\|F\|_A\,\bigl\|Q(g)-Q_*(g)\bigr\|_{\mathrm{HS}}.
\]
For a Weyl pair the same bounds hold for \(Q_{\alpha,n}\) and the conjugated frozen model \(U_{\alpha,n}Q_*(h(\cdot+\delta))U_{\alpha,n}^{-1}\), with \(f\) and \(g\) replaced by their translates.
On the windows of the frozen model, \(f\circ M=\Phi(R(y-y_*))\) and \(g\circ M=\Psi(R(y-y_*))\) with profiles as in the preceding paragraph, the coordinates \(u=R(y-y_*)\) turn \(\phi\) into
\[
\phi_\sigma(u)=\bigl(u_\zeta,\;(1+\sigma\mathrm e^{\mathrm i\vartheta_*}\bar u_\zeta)\,u_p\bigr),
\]
with \(\vartheta_*\) the polar angle of \(\zeta_*\), so that, for fixed profiles, the norms below depend on \(\ell\), \(r_*\), \(s\), \(t\) and \(p_*\) only through \(\varepsilon\), \(\sigma\) and \(\vartheta_*\).
With \(n_\Phi=\||u_p|\nabla_{u_p}\Phi\|_{L^2}\) and \(n_\Psi\) likewise,
\[
\bigl\|Q(f)Q(g)-Q_*(f)Q_*(g)\bigr\|_{\mathrm{HS}}\le\sigma\,\gamma(\sigma)^{1/2}L_\sigma\,\|Q_*(g)\|_{\mathrm{HS}},
\]
where
\[
L_\sigma=\frac{\|\Psi\circ\phi_\sigma\|_A\,n_\Phi+\|\Phi\|_A\,n_\Psi}{\|\Psi\|_{L^2}},
\]
and the bound of the preceding paragraph, applied to the symbols \(f\circ M\circ x^{-1}\) and \(g\circ M\circ x^{-1}\), adds the frozen truncation:
\[
\Bigl\|Q(f)Q(g)-\sum_{n<N}Q_*\bigl(B^*_n(f,g)\bigr)\Bigr\|_{\mathrm{HS}}\le\bigl(\sigma\,\gamma(\sigma)^{1/2}L_\sigma+K_N\varepsilon^N\bigr)\,\|Q_*(g)\|_{\mathrm{HS}}.
\]
Relative to \(\|Q_*(g)\|_{\mathrm{HS}}\), the chart products of window symbols are therefore the frozen Moyal products at \(\Theta(x_*)\) up to the first power of \(s/r_*\) and the \(N\)-th power of \((4\mathcal N)^{-1/2}\), with no smallness of \(\ell\) assumed.
The first power is attained in the comparison of \(Q(f)\) with \(Q_*(f)\): the limit \((\mathrm e^{\mathrm i\vartheta_*}\bar u_\zeta u_p)\cdot\nabla_{u_p}\Phi\) of \((\Phi\circ\phi_\sigma-\Phi)/\sigma\) as \(\sigma\to0\) vanishes only for \(\Phi=0\), since off a line of \(u_\zeta\) the field \(u_p\mapsto\mathrm e^{\mathrm i\vartheta_*}\bar u_\zeta u_p\) has a nonzero dilation part and a compactly supported function constant along its orbits vanishes.
The chart products can also be compared with the chart quantization of the frozen products, whose defect for the coordinate symbols is the one recorded in the paragraph on the frozen local model.
Since \(B_0(f,g)=fg=B^*_0(f,g)\), the symbol of \(Q(f)Q(g)-\sum_{n<N}Q(B^*_n(f,g))\) is the chart truncation remainder plus the differences \(B_n(f,g)-B^*_n(f,g)\) with \(1\le n<N\), and on the windows
\[
\Bigl\|Q(f)Q(g)-\sum_{n<N}Q\bigl(B^*_n(f,g)\bigr)\Bigr\|_{\mathrm{HS}}\le K^\sigma_N\varepsilon^N\|Q(g)\|_{\mathrm{HS}}+\sum_{1\le n<N}\varepsilon^n\,\frac{\|\mathcal D_n\|_{L^2}}{\|\Psi\|_{L^2}}\,\|Q_*(g)\|_{\mathrm{HS}},
\]
where \(K^\sigma_N\) is \(K_N\) for the profiles \(\Phi\circ\phi_\sigma\) and \(\Psi\circ\phi_\sigma\), to which its scaling argument applies since \(f\circ x=(\Phi\circ\phi_\sigma)(R(y-y_*))\), and \(\mathcal D_n\) is \(B^1_n(\Phi\circ\phi_\sigma,\Psi\circ\phi_\sigma)-B^1_n(\Phi,\Psi)\circ\phi_\sigma\), with \(B^1_n\) the order-\(n\) term of the Moyal product of unit bivector in \(u\).
Each \(\mathcal D_n\) vanishes at \(\sigma=0\).
For \(n=1\), the bivector of the pair transported by \(\phi\) differs from it only in the mixed blocks, by multiplication with \(\bar\zeta/\bar\zeta_*-1\) and its transpose, so that
\[
\mathcal D_1=\tfrac{\mathrm i}{2}\bigl(\Gamma\nabla_{u_\zeta}\Phi\cdot\nabla_{u_p}\Psi-\nabla_{u_p}\Phi\cdot\Gamma\nabla_{u_\zeta}\Psi\bigr)\circ\phi_\sigma,\qquad \Gamma=\sigma\mathrm e^{\mathrm i\vartheta_*}\bar u_\zeta,
\]
with \(\Gamma\) the matrix of this multiplication on \(\mathbb R^2=\mathbb C\), and
\[
\|\mathcal D_1\|_{L^2}\le\frac{\sigma}{2(1-\sigma)}\,\bigl\||\nabla_{u_\zeta}\Phi|\,|\nabla_{u_p}\Psi|+|\nabla_{u_p}\Phi|\,|\nabla_{u_\zeta}\Psi|\bigr\|_{L^2}.
\]
Relative to \(\|Q_*(g)\|_{\mathrm{HS}}\), the defect of the frozen products in the chart quantization is thus at most of order \(\varepsilon\sigma=\ell/t\) up to the truncation term, while the gap to the frozen model itself is at most of order \(\sigma\).
These are exact identities, operator inequalities with explicit constants for symbols of compact support in the slab, and exact symbolic and numerical computations; they do not cover the coordinate symbols, which are not of compact support and whose recorded window norms these bounds do not reproduce, give no closed form for \(\|\mathcal D_n\|_{L^2}\) with \(n\ge2\), degenerate as \(s\to r_*\), do not select the Weyl pair or the ordering datum, supply a continuum limit, treat fluctuations or identify the algebraically generated set with \(H_D\) or \(U_{\mathrm{ent}}\), and it closes nothing in Problem~A.
```

**Stale passages elsewhere.** The item-170 closer (appH L893) says the comparison of the frozen products with the chart products "for general symbols is not treated". After integration it remains literally correct as a statement about that paragraph, and the new paragraph follows it directly, so no edit is proposed (a minimal-change choice; see Decisions D4, D8; review-r1 finding 5 is optional and is not applied, since this package does not edit integrated item-170 text). No other passage restates C11 as open. The reports-side record of C11 (ledger/frontier, orchestrator-owned) should change from "open" to "treated for compactly supported window symbols (G1 relative O(s/r_*), G2 relative O(ell/t) + truncation); coordinate symbols and closed calD_n (n>=2) open".

## Verification scripts

All in `proposals/171-a-rank4-chart-frozen-general-symbols/`, run from the repo root under the execution cap. Symbolic and numerical output is a check, not a proof; the proofs are in Research and reasoning.

| script (sha1) | what it checks |
|---|---|
| `factor171.py` (`a4f320a9`) | sympy, general base point: F1 `x = M o phi`; F2 conformality of `lambda`, `|lambda - 1|`, det; F3 segment modulus; F4 `x - M = x^(2)`, `F o phi - F = x^(2)_k`; F5 `z o M = z`; F6 `gamma` closed form, `gamma(0)=1`, monotone; F7 window form, no `ell`/`t` dependence, `|Gamma| = |u_zeta|`; F8 Poisson defect: vanishes at `zeta_*`, antisymmetric, `(zeta,zeta)` and `(p,p)` blocks zero, `(zeta,p)` block `(Lambda - 1)^T`; F9 Jacobians; F10 complex form; F11 sampled `tau`-integral constants of lemmas (a), (b) for `sigma <= 0.95`. Teeth: T1 non-conformal factor fails F1; T2 wrong `gamma` fails F6; T3 unconjugated factor `zeta/zeta_*` fails F10c. |
| `ops171.py` (`aaf02f3f`) | genuine 2-dof Weyl operators on a position grid (kernel `(2pi)^{-2} int H((a+b)/2,p) e^{ip.(a-b)} dp`, matrices up to 3,136 x 3,136); chart symbols evaluated literally as `Phi(R(M^{-1}(x(y)) - y_*))`. Modes: `ctrl` (HS identity, commutator/sign control, grid stability, universality C6, `sigma`-exponents C7, tooth T3), `scan` (lemmas (a), (b) at symbol level for `sigma` in {0.01..0.9}, 4 profiles x 2 directions, first-order coefficients), `AB1 AB2 CD1 CD2 BC1 BC2` (three profile pairs, directions 0.7, 2.1, -1.0 rad, `p_* = (0.3,-0.5)`, `sigma` in {0.05,0.15} / {0.3,0.5}, `eps` in {0.5, 0.2}; claims C1-C5, C5b, C5c; teeth T1, T2). |
| `make171.py` (`fdee187d`) | r1 generator (kept, superseded): pins PRE, asserts anchor uniqueness and adjacency to the item-170 closer, kit guards + controls, escape-survival (two controls), required tokens, no-ref guard, canonical splice, POST by slicing. |
| `relabel171_r2.py` | r2, notation only: writes `factor171_r2.py` and `ops171_r2.py` from the hash-pinned r1 scripts by `kappa -> gamma` (x9 / x10) and `D_1 -> calD_1` (x0 / x9), with pinned counts, targets absent in r1, inverse map reproducing r1 byte for byte, hash-drift control; `compare` mode checks that every r2 output equals the r1 output under the same map, modulo wall-time fields (control: one changed digit is detected). The r1 scripts stay byte-identical. |
| `factor171_r2.py`, `ops171_r2.py` | the relabelled scripts (printed labels in r2 notation; arithmetic unchanged). |
| `derive171_r2.py` | r2: derives `payload_src_r2.tex` from the hash-pinned `payload_src_r1.tex` (hunks H1-H7 with exact counts), stale-text guards (all five fire on r1; negative control `\mathcal D_1` silent), exact command-name delta with a positive control. |
| `make171_r2.py` | r2 generator: copy of `make171.py` with r2 names; pins PRE and `payload_src_r2.tex`; new closer/closer-token; forbidden-token guard (bare `D_1`/`D_n`, `\kappa`, `closer to`, `remains OPEN`) via the kit's `extra_forbidden`, each with an injected positive control plus a negative control; required tokens for the renamed displays and the new wording (two mutation controls); rename counts; canonical splice. |

### Reproduction pack, round 2 (run from the repo root)

```
python scripts/run_capped.py --timeout 120 -- python -I P/relabel171_r2.py
  -> factor171.py sha1 a4f320a9... -> factor171_r2.py sha1 2826744ac674c4fbaea9a89abc5e6937349ff30c
     ops171.py sha1 aaf02f3f... -> ops171_r2.py sha1 6b79bbf1494f974dc69e79809a48ebfe57f840d1 ; CTRL-FIRED hash-drift
python scripts/run_capped.py --timeout 300 -- python -I P/factor171_r2.py    > P/factor171-r2.out
python scripts/run_capped.py --timeout 600 -- python -u -I P/ops171_r2.py MODE > P/ops171-MODE-r2.out
  (MODE in ctrl scan AB1 AB2 CD1 CD2 BC1 BC2; run solo they take the r1 times; run all at once they take ~3-7 min each)
python scripts/run_capped.py --timeout 120 -- python -I P/relabel171_r2.py compare
  -> every file: "r1-mapped vs r2: IDENTICAL (mod wall time)" ; CTRL-FIRED compare ; RELABEL171 compare: PASS
python scripts/run_capped.py --timeout 120 -- python -I P/derive171_r2.py
  -> H1 x1, H2 x1, H3 x4, H4 x2, H7 x1, H5 x6, H6 x1 ; stale-text: CLEAN ; CTRL-FIRED stale-text (5/5 on r1) ;
     CTRL-FIRED stale-D (negative control silent) ; command-name delta {\kappa: -6, \gamma: 6, \mathcal: 6} ;
     CTRL-FIRED command-name survival ; payload_src_r2.tex sha1 d5618c4b435d5548ef40e22996818e003e442218 7341 B
python scripts/run_capped.py --timeout 300 -- python -I P/make171_r2.py
python scripts/run_capped.py --timeout 600 -- python scripts/payload_kit.py cert <scratch-outside-repo> \
    chapters/appH-microscopic-proofs.tex=P/appH-spliced-r2.tex \
    --probe "Chart and frozen products of general symbols" --probe "rotation and dilation of the momenta" \
    --probe "can also be compared with the chart quantization"
```

Kit lines (`make171_r2.out`, `cert171-r2.out`):

    anchor unique; directly preceded by the item-170 closer: OK
    payload_src_r2.tex sha1 d5618c4b435d5548ef40e22996818e003e442218 7341 B: pinned OK
    payload guards: CLEAN
    CTRL-FIRED x 23 kit controls (bom ... orphan-name)
    CTRL-FIRED forbid-bare-D (\(D_1\) injected); CTRL-FIRED forbid-bare-D (\|D_n\| injected); CTRL-FIRED forbid-kappa;
      CTRL-FIRED forbid-comparative; CTRL-FIRED forbid-old-closer; negative control: injected \mathcal D_1 leaves forbid-bare-D silent
    escape-survival: CLEAN; CTRL-FIRED escape-survival (\varepsilon -> \x0b); CTRL-FIRED escape-survival (\bar -> \x08)
    required-tokens: CLEAN; CTRL-FIRED required-tokens (\frac and \mathcal D mutations); rename counts \mathcal D x6, \gamma(\sigma) x6: OK
    CTRL-FIRED no-ref guard
    PRE   sha1 352d3688db65e5bd11e5ba45e2de13c94e607286  1056058 B
    INS   sha1 c2703432e2c2a093c42ed9c5a1f55e1ec69729c6  7405 B  CRLF=63
    POST  sha1 19931a9aeb672a4609f7ca6bf4b94c75e2d8ed3c  1063463 B
    anchor PRE line 895, POST line 958 ; payload POST lines 895-957 ; POST recomputed by slicing: OK
    CERT: pdflatex; bibtex; pdflatex; pdflatex rc=[0,0,0,0]; undefined citations 0, undefined references 0, multiply defined 0;
      bibtex Warning-- 0; Overfull hbox: total 0, > 2.0pt 0, max 0.000pt; 499 pages, 3618470 bytes; probes 1/1/1;
      git diff --check rc=0 (control FIRED); scratch trees removed; CERT PASS (wall 157.8 s)

Byte accounting: POST - PRE = 1,063,463 - 1,056,058 = 7,405 = INS. `payload_src_r2.tex` has 7,341 B in 62 LF lines (r1 7,285 B; delta +56 B = H1 +12, H2 +16, H3 +36, H4 +18, H7 +7, H5 0, H6 -33); CRLF conversion adds 62 B and the trailing blank CRLF adds 2 B. Artifacts: `payload-r2.bin` (`c2703432`), `appH-spliced-r2.tex` (`19931a9a`). Right-margin scan of the r2 build: 0 Overfull boxes; all inline formulas within the kit's 90-B limit after H7.

### Reproduction pack, round 1 (unchanged; r1 notation)

Let `P = proposals/171-a-rank4-chart-frozen-general-symbols`.

```
python scripts/run_capped.py --timeout 300 -- python -I P/factor171.py
  -> FACTOR171 PASS=28 FAIL=0 TEETH_FIRED=3 ; F8 p-p block of the Poisson defect: 0 ;
     F11a worst 0.9900 ; F11b worst 0.9357
python scripts/run_capped.py --timeout 600 -- python -u -I P/ops171.py ctrl   (~40 s)
  -> CTRL-HS identity grid 0.308389 symbol 0.308409 ; commutator rel 1.93e-07 (wrong-sign control 2.000) ;
     grid stability spread 12 vs 20 max rel dev 6.59e-04 ; C6 universality max rel dev 1.38e-10 ;
     TOOTH-FIRED T3 (1.539e-01 > 3.468e-02) ; C7 exponents G1 0.990, E_f 0.993 ;
     G1/(sigma ||Q*g||) = 0.0907, 0.0902, 0.0894 at sigma = 0.02, 0.04, 0.08 ; OPS171[ctrl] PASS=6 FAIL=0 TEETH_FIRED=1
python scripts/run_capped.py --timeout 600 -- python -u -I P/ops171.py scan   (~3 min)
  -> worst lemma(a) ratio 0.3453, worst lemma(b) ratio 0.3406 ; first-order coefficients 0.235..0.349 ;
     OPS171[scan] PASS=3 FAIL=0
python scripts/run_capped.py --timeout 600 -- python -u -I P/ops171.py AB1   (and AB2 CD1 CD2 BC1 BC2; ~100 s each)
  -> each: OPS171[..] PASS=12 FAIL=0 ; tooth T1 fired in AB1, CD1, BC1 ; T2 fired in all six
python scripts/run_capped.py --timeout 300 -- python -I P/make171.py
python scripts/run_capped.py --timeout 600 -- python scripts/payload_kit.py cert <scratch-outside-repo> \
    chapters/appH-microscopic-proofs.tex=P/appH-spliced-r1.tex \
    --probe "Chart and frozen products of general symbols" --probe "rotation and dilation of the momenta" \
    --probe "chart quantization of the frozen products"
```

Worst ratios over all six pair runs (left side over bound; must be `<= 1`):

| claim | worst |
|---|---|
| C1 lemma (a), operator | 0.376 |
| C2 lemma (b), operator | 0.365 |
| C3op G1 operator form | 0.321 |
| C3 G1 stated window form (`L_sigma`) | 0.0123 |
| C4 `||Q(g)||_op <= ||Psi o phi_sigma||_A` / `||Q_*(f)||_op <= ||Phi||_A` | 0.190 / 0.199 |
| C5 G2 bound with `||calD_1||` | 0.0029 |
| C5expl G2 bound with the explicit `||calD_1||` bound | 0.0029 |
| `||calD_1||` over its explicit bound | 0.257 |

Equalities:
- C5b, closed `calD_1` against its definition: max relative `L^2` deviation `1.09e-08`.
- C5c, `||W(B_1 - B*_1 o x)||_HS / ((2pi)^{-1}||calD_1||)`: in `0.9909..1.0075`.
- Grid HS of `E_f` against the symbol `L^2`: max relative deviation `1.82e-02` (pair CD at `eps = 0.5`, the coarsest `zeta`-resolution); `<= 1.01e-02` for CD at `eps = 0.2` and `<= 4.3e-03` for the other pairs.

The C3 and C5 bounds are valid but loose, because the A-norms of compactly supported bumps are large. The operator form C3op and lemma (a) are within a factor of about 3 of the true values. The superseded first AB run, made before the `zeta`-resolution fix, is kept as `ops171-AB-pre-gridfix.out`: all its bound ratios were already `<= 0.33`, and its grid-against-symbol control failed at 5.5e-2, which is how the under-resolution was diagnosed.

Kit lines (`make171.out`, `cert171-r1.out`):

    anchor unique; directly preceded by the item-170 closer: OK
    payload guards: CLEAN
    CTRL-FIRED x 23 kit controls (bom ... orphan-name); escape-survival: CLEAN; CTRL-FIRED escape-survival (\varepsilon -> \x0b control);
      CTRL-FIRED escape-survival (\bar -> \x08 control); required-tokens: CLEAN; CTRL-FIRED required-tokens; CTRL-FIRED no-ref guard
      (27 CTRL-FIRED lines total)
    PRE   sha1 352d3688db65e5bd11e5ba45e2de13c94e607286  1056058 B
    INS   sha1 d0e6ff09ea0f8e9e1d09eac9e68fb5ca7e6180c9  7349 B  CRLF=63
    POST  sha1 0932b2ae114105fd96c050fb7f6627a89a84ee66  1063407 B
    anchor PRE line 895, POST line 958 ; payload POST lines 895-957 ; POST recomputed by slicing: OK
    CERT: pdflatex; bibtex; pdflatex; pdflatex rc=[0,0,0,0]; undefined citations 0, undefined references 0, multiply defined 0;
      Overfull hbox: total 0, > 2.0pt 0, max 0.000pt; 499 pages, 3618464 bytes; probes 1/1/1;
      git diff --check rc=0 (control FIRED); scratch trees removed; CERT PASS

Byte accounting: POST - PRE = 1,063,407 - 1,056,058 = 7,349 = INS. `payload_src_r1.tex` (sha1 `dcd86dd4`) has 7,285 B in 62 LF lines; CRLF conversion adds 62 B and the trailing blank CRLF adds 2 B. Artifacts: `payload-r1.bin` (`d0e6ff09`), `appH-spliced-r1.tex` (`0932b2ae`).

**Right-margin scan.** The first certificate run failed with one Overfull `\hbox` of 26.6 pt at the `L_sigma` display (log: "detected at line 930"), so the display was split into two. The final spliced build has 0 Overfull boxes. All inline formulas pass the kit's long-inline guard (`max_inline` 90 B).

## Decisions Taken

- **D1 (target and route).** C11 via the telescoping identity (appH L664), as ranked first by item 170's review-r3. Instead of bounding `f o x - f o M` by Taylor remainders of `f` (which would bring in `x^(2)` and second derivatives of `f` in `x`), I derived the exact factorization `x = M o phi` and reduced the whole comparison to a fibrewise rotation-dilation of the momenta. Reason: it gives explicit constants with no smallness of `ell`, exposes the single parameter `sigma = s/r_*`, and reproduces `Delta x_k = x^(2)_k` exactly. Rejected: a Taylor/BCH route in `x` (constants depend on `x`-Hessians of `f`, not window-uniform).
- **D2 (window class).** Windows are defined by frozen profiles (`f o M = Phi(R(y - y_*))`), not by item-170's chart profiles (`f o x = Phi(R(y - y_*))`). Reason: the frozen Moyal remainder must be controlled by item 170 for the flat pair, which needs window profiles for `f o M`; chart profiles are covered anyway by lemma (b) and by `K^sigma_N` in G2 (a chart-class symbol is a frozen-class symbol with profile `Phi o phi_sigma^{-1}`). Rejected: stating everything in the chart class (it would put `phi_sigma^{-1}` inside the frozen-truncation constant).
- **D3 (bundle G2).** The L732-type defect (chart quantization of frozen products) is bundled because it shares the factorization, the window reduction and the item-170 input, and because the target statement asks for the frozen-window defect results to transfer. Its `n >= 2` constants are left as defined quantities (`calD_n`, `O(sigma)`), not closed forms (scope honesty, item K9).
- **D4 (no edit of the item-170 closer).** The closer at appH L893 ("whose comparison with the chart products for general symbols is not treated") stays: it is a true statement about that paragraph, the new paragraph follows it immediately, and the smallest change that records the result is one new paragraph. Rejected: rewording an accepted integrated closer.
- **D5 (Weyl pairs).** General bounds transported to every Weyl pair by conjugation, with the conjugated frozen model; no window statement for `(alpha,n) != (0,0)` beyond that, and no pair selection.
- **D6 (numerics).** Genuine 2-dof operators on a position grid, chart symbols evaluated literally from `x(y)` and `M^{-1}`, so the factorization is tested, not assumed; grid built in window units from `(eps, sigma)` only so that universality can be tested to rounding level. No `RESEARCHER-DECISION` flags exist (round 1).
- **D7 (round 2, closer form; finding 4).** The paragraph now ends "and it closes nothing in Problem~A." This is the section's established scoped status sentence: it appears at appH L711-712, L745 and L842. It avoids two consecutive paragraphs ending with the identical "Problem~A remains OPEN, CRITICAL PATH and PROGRAMME CONDITIONAL." The full labels remain stated in the ledger header (appH L16-17) and in the immediately preceding item-170 closer. Rejected: keeping the duplicate closer. That form is also admissible, but adds nothing.
- **D8 (round 2, finding 5).** Not applied. The integrated item-170 closer stays byte-identical, and any "there" pointer would be a separate change to integrated text.
- **D9 (round 2, script notation).** The r1 scripts print `kappa` and `D_1` in check labels, so they are relabelled mechanically to `gamma` and `calD_1` by `relabel171_r2.py`. The relabel is invertible and hash-pinned, and the r1 scripts stay byte-identical. The relabelled scripts were re-run, and `compare` shows the outputs identical to r1 under the label map except for wall time. Rejected: leaving the old labels with only a mapping note, which would be inconsistent with the payload notation the gatekeeper asked for. Rejected: editing the pinned r1 scripts in place.
- **D10 (round 2, H7).** The rename lengthened the inline definition of `\mathcal D_n` past the kit's 90-B inline limit. It is split as "\(\mathcal D_n\) is \(...\)", which keeps the same difference and changes no content. Rejected: a new display, which costs more space for a definition that fits inline.

## Milestone assessment

Routine, with a substantive sub-lemma. It is a derivation-grade transfer of the integrated frozen-window comparison to general compactly supported symbols, with explicit constants, and it supplies the chart-to-frozen half of ch17's "error at each order in `Theta`" on windows of this background. It does not derive the Missing step, a critical-path step, or a missing link without inputs (the background, Weyl pair and windows remain inputs as recorded). No MILESTONE trigger is claimed.

## Status-label recommendation

Critical path at the full-GR / matrix-derived scope (ch17 and the problem-ledger appendix): A, B, C, D1, E, F, G-derived, N. **No label changes.** Problem A stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL.

## Author decision needed

None.

## Remaining open step

To close Problem A's original target, still needed:
1. The error-controlled identification of the algebraic inclusion generated by `K_0` (or of `[X, Phi]`) with `H_D` or `U_ent` for the general non-quadratic matrix model (the Missing step, unchanged).
2. The continuum limit (ch17 L390-392), with no routable edge.
3. Selection of the background, the Weyl pair, `(alpha, n)`, the ordering datum and `kappa`; fluctuations about the background.
On the C-edge record: C11 is treated for compactly supported window symbols. Open on this edge, ranked derivation-first: (i) localized coordinate symbols (`chi x_k`) to recover the recorded window norms with explicit cutoff errors; (ii) closed all-order `calD_n` (exact per-order G2 identity); (iii) matrix-only statement via lemma (b); then C9 and the higher-order D-transcription constants of item 170.

## Special instructions for the gatekeeper

- **Re-derive** `x = M o phi` (section 1; complex form `w = -ell zeta conj(p)`), lemma (a) including the `tau`-integral constant `gamma` (section 2), lemma (b) constant `sigma(1+sigma)gamma^{1/2}` (section 3, an improvement over a looser first draft), the window map `phi_sigma` and `R = eps^{1/2} S` (section 6), and the `calD_1` closed form from `D phi J D phi^T - J` (section 8, `(p,p)` block zero).
- **Check the sharpness claim is limited** to the map comparison `Q(f) - Q_*(f)` (not G1), and that the "vanishes only for `Phi = 0`" argument uses the dilation part off a line (pure rotation would not suffice).
- **Run off-default parameters**: `ops171.py` modes accept edits of `sigs`/`epss`/profiles; factor171 F11 samples `sigma` up to 0.95.
- **Must not be asserted**: any closure; coverage of the coordinate symbols or of the recorded window norms; closed `n >= 2` constants; uniformity as `s -> r_*`; selection; continuum limit; identification with `H_D` or `U_ent`; that G1 is sharp at first order for every pair.
- The item-170 closer (L893) is intentionally left unchanged (D4, D8); if the gatekeeper prefers a one-clause pointer there, that is a separate wording decision.
- **Round 2 checks:**
  - Confirm that the diff `payload_src_r1.tex -> payload_src_r2.tex` consists exactly of hunks H1-H7. `derive171_r2.py` re-applies them to the pinned r1 source.
  - Confirm there is no remaining comparative between G1 and G2, either in the payload or in the proposal prose. Result item 4 now states only the order of the `sigma`-dependent part of the G2 bound, and records that in the tested range G2 exceeds G1.
  - Confirm the closer form against appH L711-712, L745 and L842.
  - Confirm that `relabel171_r2.py compare` reports PASS.
