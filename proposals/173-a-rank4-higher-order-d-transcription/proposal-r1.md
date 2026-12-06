# Proposal 173-a-rank4-higher-order-d-transcription, round 1

## Result

This round establishes an exact, all-order transcription of the chart partials of the rank-4 chart into the Hamiltonian
fields `D_k = Theta_kl d_l`, with explicit combinatorial constants. It extends item 170's first-order transcription
(appH L856-861) to every order n. It is not a first-order sharpening. It gives a closed form at every order.

In the complex fields
- `D_w = D_0 + i D_1 = ell z (d_2 - i d_3)`,
- `D_z = D_2 + i D_3 = -ell z (d_0 - i d_1)`,

where `w = x_0 + i x_1` and `z = x_2 + i x_3`, the Wirtinger chart fields are:
- `Z = (1/2)(d_{zeta_1} - i d_{zeta_2})`;
- `P = (1/2)(d_{p_1} + i d_{p_2})`.

These satisfy, exactly:

1. **First-order identities.**
   - `P = -D_z/(2 ell)`;
   - `Z = -(D_w - (w/z) D_z)/(2z)`.

   This is item 170's first-order transcription in complex form. The real forms of item 170 are reproduced (T1e, T1f).

2. **All-order closed form.** For all integers `m, m' >= 0`,

        Z^m P^{m'} = (-ell/z)^m  sum_{j=0}^m C(m,j) (w/z)^j  prod_{iota=j}^{m-1} (D_w/(2 ell) - iota)  (-D_z/(2 ell))^{j+m'}.

   - The proof is three lines (Research, section 2).
   - The conjugate formula holds for the conjugate fields. Every mixed monomial is the product of the two formulas.
   - The words of length below `m+m'` come only from expanding the falling products. Their coefficient moduli
     sum to `m!/j!`.
   - Every chart partial `d^beta` of item 170 is therefore an explicit finite combination of D-words. The
     coefficients are monomials in `ell/z`, `w/z` and their conjugates.

3. **Moyal terms in these fields.**

        B_n(f,g) = i^n sum_{m1+..+m4=n} (-1)^{m3+m4}/(m1!m2!m3!m4!) (Z^{m1} Zb^{m2} P^{m3} Pb^{m4} f)(P^{m1} Pb^{m2} Z^{m3} Zb^{m4} g).

   - With 2, this writes every `B_n` as an explicit bidifferential operator in the `D_k`.
   - `B_1 = -(i/2)(Theta^{-1})_{kl} D_k f D_l g` exactly.
   - Modulo shorter words, `B_n` is `(1/n!)(-(i/2)(Theta^{-1})_{kl} D_k (x) D_l)^n`. This is the "order Theta^n"
     content of ch17 L391 written in the dictionary's own fields.

4. **HS window constants.** Let `h` be smooth with compact support in `Omega`. Then

        ||Q(Z^m P^{m'} h)||_HS <= sum_j C(m,j) (m!/j!) sup|ell/z|^m sup|w/z|^j (2 ell)^{-(j+m')} K_j(h).

   - Here `K_j(h) = max_{iota <= m-j} (2 ell)^{-iota} ||(ad X_w)^iota (ad X_z)^{j+m'} Q(h)||_HS`, with
     `X_w = X_0 + i X_1` and `X_z = X_2 + i X_3`.
   - The bound uses `Q(D_k h) = -i[X_k, Q(h)]` (appH L210-218).
   - On a coordinate window `|z - z_*| <= s'`, `|w - w_*| <= t'` with `s' < r_*`, the suprema are at most
     `ell/(r_* - s')` and `(|w_*| + t')/(r_* - s')`.

5. **Wirtinger truncation bound.** This is item 170's truncation bound re-derived with the complex pairing bound
   `|sigma(a,b)| <= |a_zeta||b_p| + |a_p||b_zeta|`:

        ||Q(f)Q(g) - sum_{n<N} Q(B_n(f,g))||_HS <= 2^N sum_k ||Z^k P^{N-k} f||_A ||Q(P^k Z^{N-k} g)||_HS / (k!(N-k)!).

   - The same holds with any factor conjugated.
   - On item 170's model windows it equals `K^C_N eps^N ||Q(g)||_HS`.
   - Together with item 170's Cauchy-Schwarz bound for `||.||_A` (`Delta_zeta = 4 Z Zb`, `Delta_p = 4 P Pb`) and
     item 4, the truncation error at every order is bounded by HS norms of nested commutators of `Q(f)`, `Q(g)`
     with `X_0 +- i X_1` and `X_2 +- i X_3`, with explicit coefficients.

6. **Combinations with items 171 and 172.**
   - **Item 171 (frozen).** Under the frozen map `M`, `Z` and `P` become constant fields: freeze the coefficients
     at `x_*` and replace `D_k` by `D*_k = Theta_kl(x_*) d_l`. These fields commute, so `B*_n` is given by the same
     formula with the falling product replaced by the power `(D*_w/(2 ell))^{m-j}`. The chart and frozen terms
     therefore differ at every order only by coefficient drift, the shorter words, and `D*_k -> D_k`.
   - **Item 172 (localized).** `B_2(x_0,chi) + i B_2(x_1,chi) = -ell Z P chi = -(1/(4z))(D_w - (w/z) D_z) D_z chi`.

7. **C9, resolved positively as an identity.** Read the appH L140 pullback paragraph with `(zeta,p)` and its
   canonical constant bivector as the ambient coordinates and `x` as the leaf coordinates, as appH L162 records.
   - The Jacobian of the inverse map is `dx_a/dy_I`.
   - The second-jet tensor `d^2x_a/dy_I dy_K` is constant: it is nonzero only for `a = 0, 1`, with entries `+-ell`.
   - By the chain rule, the matrix-selected `B_2` of L140 equals item 170's `B_2` on this chart. This is checked
     symbolically, with a positive control that drops the second-jet tensor.

**Not established.**
- The norms of the shorter words for given profiles; no numerical value of `K^C_N` is computed for specific profiles.
- A closed form for item 171's `||D_n||_{L^2}` with `n >= 2`.
- Any selection of the Weyl pair, the ordering or kappa.
- The continuum limit, and fluctuations.
- The identification of the algebraically generated set with `H_D` or `U_ent`, which is the Missing step.
- The bounds degenerate as `s' -> r_*`.

Problem A stays **"Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME
CONDITIONAL."** Spacetime remains emergent. Every object here is built from the matrices, their Weyl pair and the
chart of one-point values.

## Target and status

- **Problem A.** The ledger (appH L15-20, re-read) gives: "Status: OPEN. Priority: CRITICAL PATH for the
  matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- **ch17 L377-392.** OPEN; CRITICAL PATH for the matrix-derived label. A derivation must specify "the Hilbert space,
  Weyl map, continuum limit, and error at each order in Theta". The ch17 L671-676 gating applies: B or F results
  that invoke Assumption `ass:dictionary` are DERIVED only after A.
- **No discrepancy.** The ledger and ch17 agree.
- **Original target.** The Missing step (appH L1032-1039) is an error-controlled identification of the algebraic
  inclusion generated by `K_0` (or `[X,Phi]`) with `H_D` or `U_ent` for the general non-quadratic matrix model.
- **Critical-path set** at the full-GR / matrix-derived scope (ch17, re-derived): A, B, C, D1, E, F, G-derived, N.
- **Edge.** Chain 4, `A.map.rank4-statelevel-egorov-bridge`. The edge named by review-170-r3 L125/L135,
  proposal-170-r3 L226 and review-172-r2 L125 is "explicit higher-order D-transcription constants on coordinate
  windows".
- **Classification.** A DERIVED bounded sub-lemma (exact identities at every order, explicit inequalities) inside a
  PROGRAMME CONDITIONAL problem. It supplies the "error at each order in Theta" component of ch17 L391-392 on this
  background. It does not supply the continuum limit or the identification.

## Source reading

The reading was digest plus targeted reads: `make_digest.py --check` printed DIGEST CURRENT. This was not a full
scan. No definition, assumption, scope or status passage is changed, so protocol 3(c) is not triggered. Every file
was readable.

Read in full:
- appH L1-60: the ledger and the free sector;
- appH L138-219: coboundary dichotomy, matrix-side selection (L140), chart-blindness, scalarity, the rank-4
  stationary point (L146-162), Weyl pairs (L164-174), the matrix trace (L176-188), local constant-Theta (L190-208),
  and per-order vanishing (L210-218);
- appH L780-1043: the tail of the coordinate-window paragraph, items 170 (L844-893), 171 (L895-956) and 172
  (L958-1030), the Missing step (L1032-1039) and the next section header;
- ch17 L375-393 and L668-678;
- the frontier chain-4 `lead_for_researcher`;
- review-170-r3 L115-145, proposal-170-r3 L215-235, review-171-r2 (Not established / ranked), review-172-r2
  L100-140, review-169-r3 L80-100 (C9 definition);
- SME scout 20261205-1701 (Route 1: invariant-field symbol classes; Route 6: explicit-remainder template).

PRE was re-hashed at the start and by the generator: sha1 `6b78f57bfe32fe5059dffa0a689a5ef3e09396b1`, 1,071,999 B.
It matches the pin.

## Research and reasoning

### 1. Complex frame (exact)

- **Coordinates.** On the chart `x_0 = -ell zeta.p`, `x_1 = ell(zeta_1 p_2 - zeta_2 p_1)`, `x_2 = -ell zeta_1`,
  `x_3 = -ell zeta_2` (appH L158). In complex form, `w = -ell zeta pbar` and `z = -ell zeta`, so `pbar = w/z`.
- **Fields.** With `Theta_kl = ell c_kl^m x_m` (`Theta_02 = ell x_2`, `Theta_03 = ell x_3`, `Theta_12 = ell x_3`,
  `Theta_13 = -ell x_2`), one gets `D_w = D_0 + i D_1 = ell z(d_2 - i d_3)` and `D_z = D_2 + i D_3 = -ell z(d_0 - i d_1)`.
- **Consequences** (all checked in T0):
  - `[D_w, D_z] = 2 ell D_z`;
  - `D_w, D_z` commute with `D_wb, D_zb` and annihilate `wb, zb`;
  - `D_w(w/z) = -2 ell w/z`.
- **Hamiltonian-field form.** On y-space, `D_k = {x_k, .}`. The chart partials are the Hamiltonian fields of the
  linear functions: `d_{p_j} = {zeta_j, .}` and `d_{zeta_j} = -{p_j, .}`. With `zeta = -z/ell` and `pbar = w/z` this
  gives `P = -D_z/(2 ell)` and `Z = (1/(2 ell zeta))(D_w - pbar D_z) = -(D_w - (w/z) D_z)/(2z)` (T1a-d). Expanding
  in real components recovers item 170's `d_{p_j} = -D_{j+1}/ell` and its two `d_{zeta_j}` formulas (T1e, T1f).

### 2. All-order closed form (proof)

- **Euler fields.** `zeta Z = D_w/(2 ell) + pbar P`. Here `zeta Z` and `pbar P` are the Euler fields of `zeta` and
  `pbar` on y-space (holomorphic Wirtinger, independent variables), so they commute, and `D_w/(2 ell) = zeta Z - pbar P`
  commutes with `pbar P`.
- **Falling product.** Since `[Z, zeta] = 1`, `zeta^m Z^m = prod_{0<=iota<m} (zeta Z - iota)`.
- **Vandermonde.** The falling-factorial Vandermonde identity for commuting `A = D_w/(2 ell)` and `S = pbar P` gives
  `prod (A + S - iota) = sum_j C(m,j) (S)_j (A)_{m-j}`.
- **Powers of S.** `(S)_j = pbar^j P^j`, the falling factorial of an Euler field.
- **Normal ordering.** `A pbar = pbar (A - 1)`, from `D_w(pbar) = -2 ell pbar`. Hence `(A)_{m-j} pbar^j = pbar^j prod_{iota=j}^{m-1} (A - iota)`.
- **Result.** Multiplying by `zeta^{-m} = (-ell/z)^m` and composing with `P^{m'}` gives the closed form. The
  coefficients sit to the left, and the order "product over iota, then `D_z` power" matters, since
  `[D_w, D_z] != 0`. The control T2d fires when the order is swapped.
- **Conjugate and mixed monomials.** The conjugate formula follows by complex conjugation. The unbarred fields
  annihilate the barred coefficients `zbar^{-1}` and `p = wb/zb`, and commute with the barred fields, so mixed
  monomials factor (T2e).
- **Coefficient sum.** The polynomial `prod_{iota=j}^{m-1} (T - iota)` has coefficient moduli summing to
  `prod (1 + iota) = m!/j!` (T2f).

### 3. Moyal terms

- **Complex form.** Write `sigma(d1,d2) = sum_j (d1_{zeta_j} d2_{p_j} - d1_{p_j} d2_{zeta_j})`. In Wirtinger
  fields `sigma = 2(Z (x) P + Zb (x) Pb - P (x) Z - Pb (x) Zb)`, the left factor of each tensor acting on f and the
  right on g. Then `B_n = (i/2)^n sigma^n / n!` gives the stated multinomial (T3a, n <= 4, against the real form).
- **Exact first order.** `B_1 = (i/2){f,g} = (i/2) Theta_kl d_k f d_l g`. With `d = Theta^{-1} D` and
  `(Theta^{-1})^T = -Theta^{-1}`, this gives `B_1 = -(i/2)(Theta^{-1})_{kl} D_k f D_l g` (T3c; the sign-flip control
  fires).
- **Matrix inverse.** `Theta^{-1}` here is the matrix inverse, not the structure function; review-169 flagged
  confusing the two. On Omega it has entries of size `1/(ell r)`.
- **Leading words.** Write `d_{y_I} = e_I^a D_a` exactly (first order). Products of n such fields equal
  `e...e D...D` modulo words of length below n. So, modulo shorter words in either slot,
  `B_n == (i/2)^n/n! (omega^{IJ} e_I^a e_J^b)^n D^n (x) D^n` with `omega^{IJ} e_I^a e_J^b = -(Theta^{-1})_{ab}`.
  This was checked with plane waves `e^{i lam k.x}`: the difference has degree at most `2n-1` in `lam`, while `B_n`
  has degree `2n` (T3e, n = 1, 2, 3).

### 4. HS window bound

- **Triangle inequality.** The HS identity (appH L176-180) is an `L^2(rho)` identity, so
  `||Q(c u)||_HS <= sup_{supp u} |c| ||Q(u)||_HS`.
- **Expansion.** Expand `prod (A - iota)` in powers of `A`. The coefficient moduli sum to `m!/j!`.
- **Commutator form.** `||Q(A^i v)||_HS = (2 ell)^{-i} ||(ad X_w)^i Q(v)||_HS`, because
  `Q(D_w v) = -i[X_0 + i X_1, Q(v)]` (appH L210-218), and likewise for `D_z`.
- **Window suprema.** On a coordinate window, `|z| >= r_* - s'` and `|w| <= |w_*| + t'`.
- **Numerical check.** N3 checks the identity pointwise (relative error <= 1.2e-14) and the inequality for a compact
  bump at five parameter sets:
  - frame and off-frame `w_*`;
  - `ell` in {0.01, 0.05, 0.2, 1};
  - `(m, m')` in {(2,1), (3,0), (1,2), (2,0)}.

  The control that drops the `j >= 1` terms gives relative error 0.99.

### 5. Wirtinger truncation bound

- **Pairing bound.** Cauchy-Schwarz on each dot product gives `|sigma(a,b)| <= |a_zeta||b_p| + |a_p||b_zeta|`
  (N1a; a single term fails, N1b).
- **Remainder kernel.** Bound the kernel by `|sigma/2|^N/N!` (N1c) and expand binomially.
- **Fourier moduli.** The Wirtinger fields have Fourier multipliers of moduli `|a_zeta|/2` and `|a_p|/2` (N1d). So
  `|a_zeta|^k |a_p|^{N-k} |f^| = 2^N |FT(Z^k P^{N-k} f)|`, and the same with any conjugates.
- **Assembly.** Young plus Plancherel (identical to item 170) gives the displayed bound with constant
  `2^N/(k!(N-k)!)`.
- **Numerical check (N2).** Isotropic two-dof Gaussians, exact Moyal product
  `(1+ab)^{-2} exp(-(a+b)|y|^2/(1+ab))`, `N = 1..5`, `a, b` in {0.05, ..., 5}, 180 cases:
  - LHS <= RHS everywhere;
  - the maximum LHS/RHS is 0.2525 (N=2, a=0.05, b=1);
  - removing `2^N` gives 23 violations (the control fires).
- **Window scaling.** Under `u = R(y - y_*)`, `Z = (ell/s) Z_u` and `P = (r_*/t) P_u` (F4). The f-factor contributes
  `(ell/s)^k (r_*/t)^{N-k}` and the g-factor `(r_*/t)^k (ell/s)^{N-k}`, so the product is `eps^N` with
  `eps = ell r_*/(st)`.

### 6. Frozen form and C9

- **Frozen form.** `M` is affine with Jacobian `Dx(y_*)`. It pushes `Z` and `P` to their values at `y_*`:
  `Z_* = -(D*_w - (w_*/z_*) D*_z)/(2 z_*)` and `P_* = -D*_z/(2 ell)` (F1). These commute, so the binomial gives
  powers (F2; the falling-product control fires). `B*_n` is the complex multinomial in `Z_*, P_*` (F3, n <= 3).
- **C9.** In appH L140 the map `x(y)` goes from leaf to ambient, with `M` the Jacobian of its inverse and `N` its
  second jet. On this background (appH L162) the ambient coordinates are `(zeta,p)` with the canonical constant
  bivector, and the leaf coordinates are `x`. The chain rule gives
  `d_I d_K (F o x) = (dx_a/dy_I)(dx_b/dy_K) d_a d_b F + (d^2 x_a/dy_I dy_K) d_a F`. So L140's `B_2` is the
  constant-bivector Moyal `B_2` pulled back, which is item 170's `B_2`. The tensor `N` is constant because `x` is
  quadratic in `y`: `N^0_{zeta_j p_j} = -ell`, `N^1_{zeta_1 p_2} = ell`, `N^1_{zeta_2 p_1} = -ell` (T5a, T5b; the
  control dropping N fires, T5c).

### Literature

The SME Route 1 (Beltita-Beltita invariant-field symbol classes; Hormander) is a structural analogue. The seminorms
here, sup and HS norms of iterated `D_k`-derivatives, are its invariant-field symbol seminorms. Nothing is imported
from it, and no citation is added. The Vandermonde identity for falling factorials and the Euler-operator identity
`zeta^m d^m = (zeta d)_m` are standard algebra, proved inline. No literature claim enters the payload.

### Comparison with the original target

ch17 requires "error at each order in Theta". This package supplies it on the rank-4 Weyl algebra:
- every order-n Moyal term in the dictionary's own fields, with explicit coefficients;
- explicit HS error bounds at every truncation order, in matrix-commutator form, on coordinate windows.

It does not supply the continuum limit or the H_D/U_ent identification, which remain the gate of the Missing step.

## Claim classification

| Claim | Class |
|---|---|
| Complex frame identities, brackets, coefficient actions (1) | established (exact identity; T0, T1) |
| All-order closed form and its conjugate/mixed products (2) | established (proof plus exact checks: m+m' <= 4 at two ell values, hiorder m+m' <= 7) |
| Coefficient-sum m!/j! | established (T2f, proof) |
| Complex multinomial form of B_n | established (algebra; T3a n <= 4) |
| B_1 = -(i/2) Theta^{-1} D D; leading words of B_n | established (T3c, T3e) |
| HS transcription bound with window suprema | established (inequality from the identity plus the HS identity; N3) |
| Wirtinger truncation bound and window scaling | established (same proof structure as item 170; N1, N2, F4) |
| Frozen form of the transcription | established (F1-F3) |
| C9: L140 B_2 = item-170 B_2 on this chart | established (chain rule; T5) |
| Size of shorter-word contributions for given profiles; K^C_N values | unresolved (not computed) |
| Continuum limit; H_D/U_ent identification | unresolved (Missing step) |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`.

**Where:** one new paragraph inserted immediately before the unique two-line anchor
`\paragraph{Missing step.}` + CRLF + `An error-controlled identification of the algebraic inclusion generated`
(PRE line 1032). It sits directly after the item-172 paragraph, whose closer `... and it closes nothing in Problem~A.`
plus the blank line is asserted by the generator.

**What is kept:** all existing text. Nothing is replaced. No label is added, and no `\ref` or `\cite` is used.

The payload is `payload-r1.bin`: CRLF, 7,845 B, 64 CRLF, generated from `payload_src_r1.tex` (LF source):

```latex
\paragraph{Transcription of the Moyal terms into the fields \(D_k\) at every order on the rank-\(4\) chart.}
(... full text: proposals/173-a-rank4-higher-order-d-transcription/payload_src_r1.tex ...)
```

The full text is in `payload_src_r1.tex`, 64 lines, and is not repeated here so that no copy can drift. It ends:
"... do not select the Weyl pair or the ordering datum, supply a continuum limit, treat fluctuations or identify the
algebraically generated set with \(H_D\) or \(U_{\mathrm{ent}}\), and it closes nothing in Problem~A."

Stale passages elsewhere:
- **Item 171 (appH L956).** Its closing sentence says it "give[s] no closed form for ||D_n|| with n >= 2". That stays
  true: the new paragraph gives the symbol-level frozen/chart difference, not that norm, and says so.
- **C9.** No sentence in appH names C9 as open, so no replacement is needed.

## Verification scripts

Folder: `proposals/173-a-rank4-higher-order-d-transcription/`. Run every command from the repository root.

| Script | Checks | Output |
|---|---|---|
| `derive173.py [ell] [maxorder]` | T0 frame and brackets; T1 first order (complex and the item-170 real forms); T2 all-order closed form (holomorphic, conjugate, mixed, coefficient sum) with 4 positive controls; T3 B_n complex = real (n <= 4), B_1 inverse-bivector form, leading words; T4 the item-172 instance; T5 C9. Evaluation at 60-digit precision at 3 seeded rational points, with a degree-8 polynomial and a rational test function | `derive173.out` (ell=3/7, order 4); `derive173-ell5over2.out` (ell=5/2, order 4) |
| `hiorder173.py [ell] [maxorder]` | the closed form in exact rational arithmetic for m+m' <= 7, with the power-control | `hiorder173.out` |
| `frozen173.py` | F1 frozen fields; F2 power form plus falling-product control; F3 B*_n n <= 3; F4 Wirtinger window scaling; at ell = 3/7 and 5/2 | `frozen173.out` |
| `num173.py [N1|N2|N3]` | N1 kernel steps (2e5 samples) with control; N2 Wirtinger truncation bound on Gaussians (180 cases) with the 2^N control; N3 window HS bound, five off-default parameter sets, with the drop-j control | `num173.out`, `num173-N2.out`, `num173-N3.out` |
| `make173.py` | PRE pin; anchor uniqueness; item-172 tail adjacency; kit guards plus every CTRL; 10 extra forbidden-token guards with controls; escape survival with 4 controls; 31 required tokens with 2 controls; no-ref guard; notation-collision check against sec:status-A (16 new symbols absent, 15 reused definitions present, each with a control); canonical splice and POST slicing | `make173.out` |
| `scripts/payload_kit.py cert` | out-of-repo compile certificate | `cert173-r1.out` |

### Reproduction pack

```
python proposals/173-a-rank4-higher-order-d-transcription/derive173.py 3/7 4      # SUMMARY: ALL EXPECTED (unexpected outcomes: 0)
python proposals/173-a-rank4-higher-order-d-transcription/derive173.py 5/2 4      # SUMMARY: ALL EXPECTED; N nonzero entries [(0,-5/2),(1,-5/2),(1,5/2)]
python proposals/173-a-rank4-higher-order-d-transcription/hiorder173.py 3/7 7     # PASS ... CTRL ... FIRED
python proposals/173-a-rank4-higher-order-d-transcription/frozen173.py           # SUMMARY: ALL EXPECTED
python proposals/173-a-rank4-higher-order-d-transcription/num173.py              # SUMMARY: ALL EXPECTED; N2e max LHS/RHS < 1; N2f violations > 0
python proposals/173-a-rank4-higher-order-d-transcription/make173.py             # see lines below
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/173-a-rank4-higher-order-d-transcription/appH-spliced-r1.tex --probe "Transcription of the Moyal terms into the fields"
```

Expected invariants:
- **Coefficient sum.** `prod_{iota=j}^{m-1}(T - iota)` has coefficient moduli summing to `m!/j!` (T2f).
- **Second-jet tensor.** It is constant, with entries `{-ell, -ell, +ell}`: `(a=0, -ell)`, `(a=1, -ell)`, `(a=1, +ell)`.
- **Leading words.** In T3e the degree in lam is `-1/3/5` against `2/4/6` for `n = 1/2/3`.
- **Kit and splice lines from `make173.out`:**

```
payload guards: CLEAN ; every CTRL-FIRED (kit) ; 10 extra CTRL-FIRED ; escape-survival: CLEAN + 4 CTRL-FIRED
required-tokens: CLEAN ; notation-collision: CLEAN ; reused-symbol definitions: CLEAN
PRE   sha1 6b78f57bfe32fe5059dffa0a689a5ef3e09396b1  1071999 B
INS   sha1 589af7624564d4c9081b7c00446e7009409005b1  7845 B  CRLF=64
POST  sha1 a2e063d79ea34959956f9b1b1ea5b63cfaa43d8c  1079844 B
anchor PRE line 1032, POST line 1096 ; payload POST lines 1032-1095 ; POST recomputed by slicing: OK
```

**CERT lines from `cert173-r1.out`:**

```
a2e063d79ea34959956f9b1b1ea5b63cfaa43d8c chapters/appH-microscopic-proofs.tex (1079844 B)
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
probe 'Transcription of the Moyal terms into the fields': 1
git diff --check rc=0 ; control FIRED ; CERT PASS
```

**Right-margin scan:** 0 Overfull hbox. An earlier draft had a 39.7 pt and then a 71.0 pt box from the
HS-bound display. They were removed by naming `K_j(h)` in a second display.

## Decisions Taken

- **Main target over the C9 fallback (`TARGET.md`).** The all-order closed form makes the transcription
  derivation-grade, so the edge is closable in one package. C9 shares the second-jet chain rule and is bundled as a
  corollary instead of being run as a separate package.
- **Complex (Wirtinger) fields.** Item 170's real `d_{zeta_j}` frame mixes `D_0..D_3` with coefficients
  `c/r^4, c'/r^4`. The complex fields decouple the holomorphic and antiholomorphic families. That makes the
  all-order normal form closed (Euler and falling products). The real forms are recovered exactly (T1e, T1f).
  - Rejected: a real-frame recursion with constant structure matrices `D_m e = M e - ell e c`. It is valid, but its
    constants come from iterated matrix products and have no closed form.
- **Notation.** Wirtinger fields are named `\mathsf Z` and `\mathsf P`, because item 170 already uses
  `\partial_\zeta^{\beta_\zeta}` for the real multi-index. The other choices avoid collisions as follows:
  - the sum index is `j`; the product index is `\iota`;
  - the commutator style is `\operatorname{ad}X_w`, matching appH L202;
  - `M`, `N` and `\mathcal C` are avoided (frozen map, truncation order / `N_k` components, a use in Problem D);
  - the HS quantity is `\mathcal K_j(h)`, which has 0 uses in sec:status-A.
- **Wirtinger form of the truncation bound.** It transcribes directly. It has a single sum over k instead of over
  4-component multi-indices, and it uses the tighter complex pairing bound. Item 170's real bound is kept and not
  replaced.

## Milestone assessment

Routine, with one point for the gatekeeper's judgement.
- **Trigger 1 does not fire.** The package derives, from the matrix data alone, the "error at each order in Theta"
  component that ch17 L391-392 names, on the rank-4 Weyl algebra. But it is a sub-component of Problem A's
  derivation criterion, not the Missing step, which is the identification with H_D/U_ent. The continuum limit is
  also absent.
- **Self-assessment.** A bounded DERIVED sub-lemma. No claim of breakthrough.

## Status-label recommendation

- **Critical-path list** (ch17 plus ledger, re-derived): A, B, C, D1, E, F, G-derived, N.
- **Labels.** Problem A is unchanged: OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL. No
  label change is recommended.

## Author decision needed

None.

## Remaining open step

1. **Continuum limit.** The continuum limit for the A_{4,12} background (ch17 L391), still without a routable edge.
2. **Identification.** The error-controlled identification of the algebraic inclusion with `H_D` or `U_ent` (appH
   L1032-1039).
3. **Ordering selection.** Selection of `(alpha,n)`, the ordering datum and kappa (SME Route 3 classification first).
4. **Optional sharpening, lowest rank.** Explicit `K^C_N` values for fixed profiles, and a closed form of item 171's
   `||D_n||` for `n >= 2` using the frozen/chart difference given here. This is sharpening only and should not be
   routed ahead of items 1-3.

**Transfer.** The commutator-form error bounds are the input any identification step would consume. They are
matrix-intrinsic, stated through `ad X_k` and `Q`, at every order.

## Special instructions for the gatekeeper

- **Proof of the closed form.** Re-derive the three steps in section 2. The critical points are:
  - `D_w(pbar) = -2 ell pbar`;
  - the order of the product over iota and the `D_z` power (control T2d);
  - the commuting of the barred and unbarred families (T0e, T0f).
- **Inverse bivector.** `Theta^{-1}` in `B_1` is the matrix inverse. Do not conflate it with the structure function
  (the review-169 artifact).
- **C9 roles.** Check against appH L140 and L162 that the ambient and leaf roles are as stated: ambient `(zeta,p)`,
  leaf `x`, so that "the Jacobian of its inverse" is `dx/dy`.
- **Off-default runs.** Re-run `derive173.py` at another ell (for example `7/3`) and `num173.py N3`.
- **Gaussian test limitation.** For isotropic Gaussians the odd `B_n` vanish, so N2 exercises the even truncation
  steps more strongly. The bound itself is proved for general f, g.
- **Do not assert:**
  - that Problem A, the dictionary assumption or the Missing step is closed or derived;
  - that the continuum limit is supplied;
  - that `K^C_N` is computed.
- **Payload size.** The paragraph is long (7.8 KB, comparable to item 172's 8.5 KB). Each displayed equation is a
  claimed identity with its own check.
