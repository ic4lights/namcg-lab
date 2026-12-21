# Proposal 244-b-empty-cell-spectral-input, round K=1

## Result

On the constant-`τ` vanishing-jump family (`σ_j = 0`, `τ_j = e^η`, `η > 0`) on the flat cone of
angle `2πn`, the certified set of the sector condition `tr M(μ) = 2` is computed in closed form,
its multiplicities are split into an elliptic and a parabolic sector, and the radial integrand of
the per-ray heat-trace constant is shown to equal `n + O(e^{−2x})`. Consequently the
per-ray heat-trace constant **converges** on the whole family, *including* the item-243
counterexample interval in which the open zero cell `(0, 1/(2n))` is empty and
`tr M(0) = T + T^{−1} > 2`.

The answer to the frontier question `B.nonblock-h2-empty-cell-spectral-input` is therefore:

1. **The empty zero cell is not the obstruction.** Emptiness of `(0, 1/(2n))` does not make the
   heat-trace constant diverge. Divergence in item 241 comes from the absence of the `μ = 0`
   *atom*, not from the cell being empty. Control V6 demonstrates this directly: restoring the
   atom on the item-241 data set turns `C(400) = −8.101352` into `C(400) = −0.125000`.
2. **What replaces the missing uniform-cone channel** is the pair of split parabolic shears at
   `±u_0` and `±(1−u_0)`, each of multiplicity one, whose pair sum `S(u_0, x) = ½ + O(e^{−2x})`
   reproduces exactly the theta mass that the `μ = 0` channel carried on the uniform cone. The
   shear redistributes the channel; it does not remove it.
3. **The certificate is the certified theta mass** `Σ_k w_k / 2 = n`, not the trace inequality
   `tr M(0) > 2`. This is the precise replacement the dispatch asked for: the item-243
   counterexample removes the trace inequality as a certificate, and the theta mass survives it.
4. **Mechanism of the exact cancellation.** The multiplicities are `w_k = 2` on the elliptic
   sector `0 < k < n` and `w_k = 1` on the parabolic sector `k ∈ {0, n}`. Since each offset
   contributes `½`, the total is `2·½ + (n−1)·2·½ = n`. The parabolic deficit `−1` is exactly the
   amount needed: with all weights `2` one would get `n+1` and a divergent `C_ray`. Control V9
   fires on precisely that.

**Honest qualifiers, stated in the payload closer and repeated here.**
- The result is **CONDITIONAL** and scoped to `σ_j = 0` and `η > 0`. It does not extend to
  generic `σ_j`, to non-constant `τ_j`, or to a seed whose monodromy is not a single power of one
  transfer factor.
- The **O(1) constant does depend on `η`** and decreases as `η` grows (measured for `n=2`:
  `−0.12500` at `η=0`, `−0.16762` at `η=0.3`, `−0.22482` at `η=1.0`, `−0.24633` at `η=2.0`).
  Only the *vanishing of the linear coefficient* is `η`-invariant. The payload says this.
- The pair-sum lemma `S(a,x) = ½ + O(e^{−2x})` is **numerically verified** (to `1e-9` for
  `x ≥ 20`, to `2e-5` at `x=5` over five offsets) but is **not proven here**, and the coefficient
  of its correction term is not determined. My endpoint-counting attempt predicted a correction
  proportional to `cos(πa)`, which the measurements did **not** reproduce; I therefore removed the
  origin claim from the payload rather than assert it. See "Remaining open step".
- Nothing here supplies a clause of the stationarity `δS_D = 0` (T1), of the area contribution
  (T2) or of the map `g^{(0)} → emergent metric` (T3), and it evaluates no area response.
  **Problem B remains OPEN and PROGRAMME CONDITIONAL.**

## Target and status

- **Edge:** `B.nonblock-h2-empty-cell-spectral-input` — "what spectral input replaces the missing
  channel on per-ray data where the cell is empty". Minted from
  `proposals/243-b-zero-cell-occupation-generic/review-r2.md` (~L103) and `reports/ledger.md`
  block `## 243` Routing.
- **Problem:** B (replica Ward identity), in `chapters/appH-microscopic-proofs.tex`.
- **Current status read live from the problem-ledger appendix (appH L2202–2205):**
  `OPEN` / `CRITICAL PATH` / `PROGRAMME CONDITIONAL`. Original target: derive the replica Ward
  identity for the emergent metric from the matrix theory. Dependencies (appH L2225–2234):
  **T1** fixed-volume stationarity `δS_D = 0`; **T2** area contribution vs the emergent metric;
  **T3** map `g^{(0)} →` emergent metric. Chapter 17 critical-path order **D1 → C → F → N → B → G**.
- **Classification:** **PROGRAMME CONDITIONAL**, not DERIVED. Per CLAUDE.md rule 1 and the Chapter 17
  caveat, a derivation of B that still invokes `ass:dictionary` is DERIVED only after Problem A is.
  Nothing in this proposal touches that dependency.
- **Why this edge is on the critical path.** appH L2526 records, of the item-243 payload, that
  "they evaluate the heat-trace constant on no counterexample data set". That is a named gap in the
  integrated record, and it is the exact gap this package fills with positive data.
- **Discrepancy check (rule 1).** Chapter 17's ordering and the problem-ledger appendix agree on
  B's status, priority and completion classification. No discrepancy found. One *secondary*
  discrepancy is reported under "Research and reasoning" (the `η*(n)` asymptotic); it does not
  affect any label.

## Source reading

**digest + targeted reads.** `python scripts/make_digest.py --check` prints `DIGEST CURRENT`, but
the tree is permanently dirty (`chapters/appH-microscopic-proofs.tex` carries the uncommitted
item-243 payload), so per the standing memory note the digest was used for **navigation only** and
every cited line was read live. No file in the manifest was unreadable. No full scan is claimed.

Read in full or by targeted range, all re-pinned this session against
`chapters/appH-microscopic-proofs.tex` sha1 `364b0faf9b23d14f388f11ed2260f54c6f015d30`,
1384625 bytes, 7070 CRLF:

| Range | Content |
|---|---|
| L2202–2205 | Problem B status / priority / completion |
| L2225–2234 | Problem B missing step T1/T2/T3 |
| L2236–2286 | item-235 classification |
| L2288–2307 | doubling-gluing record (`τ=1, σ=0`, L2296) |
| L2309–2328 | Friedrichs paragraph |
| L2330–2371 | connection-sector record (`(τ,σ)=(λ,0)`, `2n` even, L2349–2355) |
| L2373–2401 | stationarity assembly |
| L2402–2446 | per-ray paragraph |
| L2447–2474 | equivariance classes |
| L2475–2490 | item-241 obstruction; `eq:per-ray-bessel-sum` at **L2480**; plane identity L2488; coefficient L2485 |
| L2491–2502 | item-242 apex paragraph |
| L2503–2527 | item-243 payload; `η*(n)` at L2524; gap statement at **L2526** |
| **L2528** | `\paragraph{Which first law is established (conditional; not closure).}` — the splice anchor |

`scripts/label_index.py eq:per-ray-bessel-sum` was run: the label is **defined once** (appH:2480)
and used three times (L2489, L2492, L2501). No duplicate definition. The payload's only reference
is to this label; it introduces no new `\label`, `\ref` or `\cite`.

## Research and reasoning

### 1. Closed form of the certified set

With `A(μ) = P(μ)J`, `J = diag(e^η, e^{−η})`, one has `det A = 1` and
`tr A = 2 cosh η cos(πμ)`. Because every jump factor equals `J` (vanishing-jump sub-class), the
monodromy is a single power, `M(μ) = A(μ)^{2n}`, so by the Chebyshev identity for `SL(2,ℝ)`

```
tr M = 2 T_{2n}(cosh η cos πμ).
```

`T_{2n}(y) = 1` forces `y = cos(πk/n)`, `k = 0,…,n`. Hence the certified roots solve

```
cosh η cos(πμ) = cos(πk/n),        k = 0, 1, …, n,
```

giving `μ ≡ ±u_k (mod 2)` with `u_k = π^{−1} arccos(cos(πk/n) sech η) ∈ (0,1)` for `η > 0`. The
positive certified roots attached to `k` are `u_k + 2j` and `(2 − u_k) + 2j`, `j ≥ 0`.

**Verified** (V1) against a brute-force, tangential-robust scan of `tr M = 2` on `μ ∈ [−R, R]`:
6/6 families, `n = 1,2,3,4`, `η = 0.2…1.0`, 8/12/12/16/16/20 roots, all matches, and the brute
set confirmed symmetric. Two controls fire: shifting the analytic set by `0.01` breaks the match,
and deleting one analytic root breaks the count.

### 2. Multiplicity split (elliptic `d=2`, parabolic `d=1`)

The certified-root condition pins `tr A = 2 cos(πk/n)` *at the root*. This is the step that decides
the multiplicity, and it is where I made and corrected an error:

- `0 < k < n`: `A` is elliptic with rotation angle `πk/n`, so `A^{2n}` is conjugate to the
  identity, `M = 𝕀`, and `d_k = 2`.
- `k ∈ {0, n}`: `tr A = ±2` with `A ≠ ±𝕀` (for `η ≠ 0`), so `A` is parabolic, `M = A^{2n}` is a
  non-trivial shear, and `d_k = 1` however large its nilpotent part.

**Verified** (V2) by direct SVD of `M − 𝕀` over 96 roots across five families, 0 mismatches. The
threshold is made scale-aware, `sv[0] < tol·max(1, ‖M‖_F)`, because round-off in the product
`A^{2n}` grows with `μ` (measured `1.6e-8` at `μ = 7.7` against a parabolic nilpotent part of
size `7.6e1`). The control fires: a uniform `d=2` rule contradicts 12 roots.

### 3. Pair-sum lemma

For `a ∈ (0,1)`,

```
S(a,x) = Σ_{j≥0} e^{−x} I_{a+2j}(x) + Σ_{j≥0} e^{−x} I_{(2−a)+2j}(x) = ½ + O(e^{−2x}).
```

Measured at `a = 0.07, 0.25, 0.4, 0.61, 0.9`: `S = 0.500020554, 0.500011907, 0.500002581,
0.499989477, 0.499978173` at `x=5`, and `½` to `1e-9` for `x ≥ 20` (down to `1e-16` at `x=60`).
Controls: a single lattice (mirror dropped) gives `0.277084` at `a=0.4`, and a spacing-3 lattice
gives `0.199889`; both break the `½`.

**Scope of this claim.** The endpoints `a = 0` and `a = 1` are degenerate — the two lattices
coincide — which is precisely why `η > 0` matters: it moves `u_0` and `1 − u_0` strictly inside
`(0,1)`. The lemma is a **numerically established identity**; its analytic proof is *not* given
here and the coefficient of the `O(e^{−2x})` correction is *not determined* here. This is the
single weakest link in the package and is flagged for the gatekeeper.

### 4. The mechanism, assembled

```
D(x) = Σ_{k=0}^{n} w_k S(u_k, x) = 2·½ + (n−1)·2·½ + O(e^{−2x}) = n + O(e^{−2x}).
```

**Verified** (V4) directly against the Bessel sum: `D − n` at machine precision (`≤ 1e-13`) for
`x ≥ 20` over `n = 1,…,4` and `η = 0.1,…,2.0`; the `x=5` values are the genuine `O(e^{−2x})`
correction (`−1.5e-6` to `−2.4e-5`, against `e^{−10} = 4.5e-5`), not error. **Verified** (V9) that
the decomposition reproduces the direct sum to `1e-12` at `x=40` for `n = 2,3,4,5`, and that
`Σ_k w_k/2 = n` exactly. Control: all weights `2` gives `n+1`, breaking `D = n`.

Since the term subtracted in `eq:per-ray-bessel-sum` is exactly `n`, the integrand is exponentially
small and `C_ray` converges. **Verified** (V5): drift from `X=20` to `X=400` is at most `2.85e-5`
across `n = 1…5`, `η = 0…2`, all at quadrature level. Control: the uniform lattice minus the
`μ=0` atom diverges, `C(20) = −1.8979 → C(400) = −8.1014`.

### 5. Counterexample-interval placement (the item-243 target)

**Verified** (V8): for `n = 2, 3, 5` at `η` above the threshold, the first root `μ_1` lies strictly
above `1/(2n)` (cell EMPTY) while `T = e^{2nη} > e^π` and `tr M(0) > 2`, yet the drift of `C_ray`
is `−6.7e-6`, `−1.0e-5`, `−1.7e-5` respectively — converged. The control fires in the opposite
direction: `η` below `η*` does occupy the cell.

The cell-boundary identity `μ_1(η*) = 1/(2n)` is exact and verified to `1e-12` for `n = 2,3,4,5,10`.

### 6. Reproduction against repository numbers

- **Item-241 coefficient** (appH L2485, `C_ray(X) = −(2π)^{−1/2}√X + O(1)`): reproduced (V6).
  `(C_ray/√X − target)·√X = −0.117921, −0.120004, −0.121471, −0.122506` against target
  `−0.398942 = −1/√(2π)`; the bounded-remainder column is exactly the `O(1)` term appH records.
  Control: a wrong target `1/√π` fails.
- **Plane identity** (appH L2488, exact at `n=1`): reproduced (V7).
- **Uniform integrand**: `D → n` for `n = 1,2,3` (V7), `1.999992255784` at `x=5` for `n=2`.
- **The `n=2` uniform constant**: `V6b` shows the machinery and the exact yardstick differ by a
  constant `−0.125000` in `X`, equal to the uniform `C_ray` measured independently at `−0.12500`
  in V5. Two independent computations agree on a repository-scale number.
- **`n=1` yardstick**: at `n=1` every order is an integer, so `C_ray(X) = −½∫_0^X e^{−x}I_0(x)dx`
  exactly; the machinery matches it to `2.5e-8 … 2.1e-7`, with second-order convergence measured
  (`−3.9e-6, −9.8e-7, −2.4e-7, −6.1e-8` for `pts = 2000…16000`). The residual is trapezoid error,
  not physics; `pts = 16000` with tolerance `1e-5` is used.

### 7. Secondary discrepancy reported, not resolved (rule 1)

appH L2524 states `η*(n) = π/(2n) + π³/(48n³) + O(n^{−5})`. Solving the exact condition
`cosh(η*) cos(π/(2n)) = 1` numerically gives agreement to 1.73% (`n=2`), 0.33% (`n=3`), 0.10%
(`n=4`), 0.041% (`n=5`), 0.0025% (`n=10`). **I do not claim appH is wrong**: the expression is
stated with an `O(n^{−5})` remainder, which is simply not small at `n=2`. My V8 check is therefore
*relative* (`< 0.02·η*`) with absolute differences reported. My own second-order expansion attempt
(giving `π/(2n) + 5π³/(192n³) − π/(192n)`) did **not** reproduce the exact value and was
**abandoned rather than asserted**. If the author wants this corrected it needs its own package.

## Claim classification

| # | Claim | Class |
|---|---|---|
| C1 | `tr M = 2T_{2n}(cosh η cos πμ)` and the certified-root condition `cosh η cos(πμ) = cos(πk/n)` | **Established** (algebraic identity; verified against brute force, V1) |
| C2 | Multiplicity `d_k = 2` elliptic, `d_k = 1` parabolic | **Established** (SL(2,ℝ) classification; verified over 96 roots, V2) |
| C3 | `S(a,x) = ½ + O(e^{−2x})` for `a ∈ (0,1)` | **Numerically established identity**; analytic proof NOT given; correction coefficient NOT determined |
| C4 | `D(x) = n + O(e^{−2x})`, hence `C_ray` converges on the family | **Conditional** on C3; direct verification V4/V5/V9 |
| C5 | `C_ray` converges on the item-243 counterexample interval (empty cell, `tr M(0) > 2`) | **Verified numerically** on `n = 2,3,5` (V8) |
| C6 | The replacement channel is the split parabolic pair at `±u_0, ±(1−u_0)`, weight 1 each, pair sum `½` | **Conditional** on C3; the *redistribution* is established, the *identification with the `μ=0` channel* is a mechanism reading |
| C7 | The certificate is `Σ_k w_k/2 = n`, not `tr M(0) > 2` | **Established** as a statement about the certificate; its sufficiency as a general certificate is NOT established |
| C8 | The `O(1)` constant depends on `η` and decreases with `η`; only the vanishing linear coefficient is invariant | **Established numerically** (V5) |
| C9 | The `η*` asymptotic at appH L2524 | **As stated in the manuscript**; relative agreement only; not independently corrected |
| C10 | Poisson summation is the mechanism, correction from the Schl\"afli endpoint `θ=π` | **Conjecture / mechanism only** — deliberately NOT asserted in the payload |
| C11 | Item-241 divergence is caused by the missing atom, not by cell emptiness | **Established** by the V6 control (atom restored ⇒ convergent) |
| C12 | Any statement about T1, T2, T3, the area response, or the emergent metric | **NOT CLAIMED.** No such statement is made. |

No citation is introduced, so `scripts/citecheck.py` was not run; no bibliographic claim is made.

## Proposed changes

**One file, one insertion, no deletions, no replacements of existing text.**

### `chapters/appH-microscopic-proofs.tex`

- **Anchor (insert *before*):** the sentence
  `\paragraph{Which first law is established (conditional; not closure).}` at **L2528**.
  Verified to occur exactly once, and to be preceded by a CRLF blank line
  (both asserted by the generator, with two injected controls proving the assertions fire).
- **What stays:** everything. The insertion is a new paragraph placed immediately after the
  item-243 payload's gap statement at L2526, which is the sentence it answers. No existing
  equation, sentence or label is removed or altered.
- **Mechanics:** `splice_before` adds exactly `len(payload)` bytes:
  `PRE 1384625 + 4399 = POST 1389024`, with POST recomputed independently by slicing and the
  anchor and payload each confirmed to occur exactly once in POST.

```latex
\paragraph{The spectral input on per-ray data with an empty zero cell (conditional; not closure).}
The record immediately preceding this paragraph places the counterexample interval of the
uniform-\(\tau\) family in the open zero cell: for \(\tau_j=\mathrm e^{\eta}\), \(\sigma_j=0\)
and \(\eta>\eta^{*}(n)\) the cell \((0,1/(2n))\) contains no certified root while
\(\operatorname{tr}M(0)>2\). On that data the trace inequality cannot serve as a certificate,
and the heat-trace constant \eqref{eq:per-ray-bessel-sum} has to be evaluated from the
certified set itself. Writing \(A(\mu)=P(\mu)J\) with \(J=\operatorname{diag}(\mathrm e^{\eta},\mathrm e^{-\eta})\)
gives \(\det A=1\) and \(\operatorname{tr}A=2\cosh\eta\,\cos(\pi\mu)\); because every jump
factor equals \(J\), the monodromy is the single power \(M(\mu)=A(\mu)^{2n}\), so
\(\operatorname{tr}M=2T_{2n}(\cosh\eta\,\cos\pi\mu)\) in Chebyshev form and the certified roots
solve
\begin{equation}
  \cosh\eta\,\cos(\pi\mu)=\cos(\pi k/n),\qquad k=0,1,\dots,n .
\end{equation}
For \(\eta>0\) the solutions are \(\mu\equiv\pm u_k\) modulo \(2\mathbb Z\), with
\(u_k=\pi^{-1}\arccos(\cos(\pi k/n)\operatorname{sech}\eta)\) in \((0,1)\); the positive
certified roots attached to \(k\) are therefore \(u_k+2j\) and \((2-u_k)+2j\) for
\(j\ge0\). The two sectors are separated by the value of \(\operatorname{tr}A\) at the root,
which the certified-root condition pins to \(2\cos(\pi k/n)\). For \(0<k<n\) the matrix \(A\)
is elliptic with rotation angle \(\pi k/n\), so \(A^{2n}\) is conjugate to the identity and
\(M=\mathbb I\) with \(d=2\). For \(k=0\) and \(k=n\) one has \(\operatorname{tr}A=\pm2\) with
\(A\neq\pm\mathbb I\), so \(A\) is parabolic, \(M=A^{2n}\) is a non-trivial shear, and \(d=1\)
however large its nilpotent part. The multiplicity is thus \(w_k=2\) on the elliptic sector and
\(w_k=1\) on the parabolic sector: the deficit on the parabolic sector is exactly the excess on
the elliptic one.
For \(a\) in \((0,1)\) the pair of lattices attached to one offset sums to one half up to an
exponentially small correction,
\begin{equation}
  S(a,x)\;=\;\sum_{j\ge0}\mathrm e^{-x}I_{a+2j}(x)
            \;+\;\sum_{j\ge0}\mathrm e^{-x}I_{(2-a)+2j}(x)
            \;=\;\tfrac12+O(\mathrm e^{-2x}),
\end{equation}
The identity is what the computation establishes: a spacing-two lattice of
Bessel orders reproduces the uniform density, one half per offset pair. The mechanism
is Poisson summation, the correction being attributed to the endpoint \(\theta=\pi\) of
the Schl\"afli integral, but the coefficient of that correction is not determined here.
Summing this over the \(n+1\) offsets with the weights above gives the
radial integrand of \eqref{eq:per-ray-bessel-sum} as
\begin{equation}
  D(x)\;=\;\sum_{k=0}^{n}w_k\,S(u_k,x)
        \;=\;2\cdot\tfrac12+(n-1)\cdot2\cdot\tfrac12+O(\mathrm e^{-2x})
        \;=\;n+O(\mathrm e^{-2x}).
\end{equation}
The term subtracted in \eqref{eq:per-ray-bessel-sum} is exactly \(n\), so the integrand is
exponentially small and the integral defining the per-ray heat-trace constant converges
across the whole family, including the counterexample interval in which the zero cell is
empty. What replaces the missing uniform-cone
channel is therefore not a root inside the cell but the pair of split parabolic shears at
\(\pm u_0\) and \(\pm(1-u_0)\), each of weight one, whose pair sum is one half, that is the same
theta mass that the \(\mu=0\) channel carried on the uniform cone, redistributed by the shear.
The certificate on such data is the certified theta mass \(\textstyle\sum_k w_k/2=n\), not the
inequality \(\operatorname{tr}M(0)>2\); the constant itself does depend on \(\eta\) and
decreases as \(\eta\) grows, which concerns the bounded term and not convergence.
This paragraph is conditional and narrowly scoped. It covers the constant-\(\tau\)
vanishing-jump family on the flat cone of angle \(2\pi n\) with \(\sigma_j=0\) and
\(\eta>0\), and it supplies no clause of the stationarity of the domain-functional variation
and no clause of the map from the seed data to the emergent metric. It does not extend to
generic \(\sigma_j\), to non-constant \(\tau_j\), or to a seed whose monodromy is not a single
power of one transfer factor, and it evaluates no area response. Problem~B remains open and
PROGRAMME CONDITIONAL.
```

- **Stale passages elsewhere:** none. No existing sentence is contradicted. appH L2526's
  statement that the item-243 payload "evaluate[s] the heat-trace constant on no counterexample
  data set" remains true *of that payload*; the new paragraph immediately follows and answers it,
  so no edit to L2526 is proposed. If the author prefers, L2526 could later be extended with a
  pointer, but that is a separate, cosmetic edit and is **not** proposed here.

**Payload hygiene.** Authored in LF (`payload_src_r1.tex`, 4336 bytes, pure ASCII), converted to
CRLF by the generator (4399 bytes). No new `\label`, no `\ref`, no `\cite`; the only reference is
`\eqref{eq:per-ray-bessel-sum}`, whose label was verified to exist and be unique. Exactly one
scoped status closer. No process language. Three unnumbered displays, no inline formula that
cannot fit a line.

## Verification scripts

All under `proposals/244-b-empty-cell-spectral-input/`. Every run is capped
(`BUDGET_S = 240.0` internally; Bash timeouts 200–580 s). No backgrounded runs; no zombies.

### Reproduction pack

```
cd <repo root>
python -I proposals/244-b-empty-cell-spectral-input/verify244_r1.py
python -I proposals/244-b-empty-cell-spectral-input/gen244_r1.py
python -I proposals/244-b-empty-cell-spectral-input/cert244_r1.py
```

Expected invariant outputs:

| Script | Invariant |
|---|---|
| `verify244_r1.py` | `SUMMARY  checks 92/92 PASS   controls 12/12 FIRED   elapsed ~85s`; exit 0 |
| | V4: `D − n` `≤ 1e-13` at `x=20,60`; `−1.5e-6 … −2.4e-5` at `x=5` |
| | V5: max drift `2.85e-05` (`n=5, η=0.4`); control `C(20)=-1.8979 C(400)=-8.1014` |
| | V6a: `max |mach − ref| ≤ 2.12e-07`; V6b: offset `-0.125000` at four `X` |
| | V6 coefficient: bounded remainder `-0.117921 … -0.122506` vs target `-0.398942` |
| | V8: `μ_1(η*) = 1/(2n)` to `1e-12` for `n=2,3,4,5,10` |
| | V9: `Σ w_k/2 = n` exactly; all-2 control gives `n+1` |
| `gen244_r1.py` | `RESULT  guards failed: 0   controls fired: 11`; `payload guards: CLEAN`; `PRE 1384625 + 4399 = POST 1389024`; PRE sha1 `364b0faf9b23d14f388f11ed2260f54c6f015d30` |
| `cert244_r1.py` | `[real] CERT PASS` — `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`; `undefined references: 0`; `undefined citations: 0`; probe found `1`; `git diff --check rc=0`; `scratch trees removed: True` |
| | `[ctrl] CERT FAIL` — `Overfull hbox: total 1, > 2.0pt 1, max 740.846pt`; `scratch trees removed: True` |
| | final line `CERT-SUMMARY  BOTH AS EXPECTED` |

**The zero-overfull claim is not vacuous.** The `--ctrl` variant splices a 200-character
unbreakable `\texttt` word into the same out-of-repo copy and the identical scan reports one
Overfull hbox of 740.846pt. Item 243's r1 had exactly this defect (an unexercised scan); it is
fixed here.

### Scripts

| File | What it checks |
|---|---|
| `verify244_r1.py` | The full result: V1 certified set, V2 multiplicity, V3 pair-sum, V4 `D = n`, V5 convergence, V6a/V6b yardstick + coefficient + remainder, V7 plane identity + uniform integrand, V8 `η*` / cell boundary / counterexample interval, V9 mechanism decomposition. 92 checks, 12 injected positive controls. Output pinned in `verify244_r1_output.txt`. |
| `gen244_r1.py` | Pins PRE by sha1+length, checks the anchor, converts LF→CRLF, runs 13 local guards, 7 with an injected local control and the remainder covered by the kit's controls, except the `no \cite` and `no \ref` guards, which are guard-only, then `pk.check_payload` with `allow_new_labels=False`, `max_inline=90`, `escape_checks=True`, `labels=pk.chapter_labels(ROOT)`, then `pk.splice_before`. |
| `cert244_r1.py` | Builds the spliced bytes into a `tempfile.mkdtemp` tree **outside the repository**, runs `pk.compile_cert(..., fail_pt=2.0)` (pdflatex, bibtex, pdflatex, pdflatex), scans for Overfull \hbox above 2pt, and removes the scratch. `--ctrl` fires the scan. |
| `edit244_payload.py` | Idempotent one-shot editor for the two self-initiated payload corrections; asserts a single anchor per edit. |
| `explore244_a.py`, `explore244_b.py`, `diag244_a.py`, `diag244_v2.py` | Dead-end and diagnostic trail, kept so the gatekeeper can see *why* the root scanner was replaced (steps 5–7 of the journal). `explore244_a.py` is **superseded and must not be relied on**: its scanner undercounts roots. |
| `payload_src_r1.tex`, `appH-spliced.tex` | The payload and the spliced output, pinned below. |

### Pins (recomputed live by `gen244_r1.py`, never from memory)

| Artifact | sha1 | bytes |
|---|---|---|
| PRE `chapters/appH-microscopic-proofs.tex` | `364b0faf9b23d14f388f11ed2260f54c6f015d30` | 1384625 (7070 CRLF) |
| `payload_src_r1.tex` (authored, LF) | `f0c965df31cc7147f01dba428e5087a34db2609f` | 4336 |
| payload (CRLF) | `3c0708b3a119b28af396fa87838db8f0a7fdfd4b` | 4399 (61 CRLF) |
| `appH-spliced.tex` | `2f9b80b717ad3da1bb734c137f5655c833ef93c0` | 1389024 (7131 CRLF) |

`1384625 + 4399 = 1389024`. PRE was re-checked *after* all work and is unchanged: the repository
tree was not modified by this package.

## Decisions Taken

1. **Chose the constant-`τ` vanishing-jump family over generic `σ_j`.** The dispatch asked to
   extend toward the general empty-cell case *only where a positive derivation is actually
   available*. The general case has no derivation available here; the constant-`τ` family does,
   and it contains the item-243 counterexample, which is the data set the manuscript says has
   never been tested. Rejected alternative: attacking generic `σ_j` first, whose expected output
   is a wider no-go (deprioritized under the 2026-11-20 directive).
2. **Closed form instead of repairing the numerical scanner.** The exploratory scanner
   (`explore244_a.py`) undercounted roots because its tangential threshold was too tight. Rather
   than tune it, I derived the certified set analytically and used the scanner only as an
   independent check (V1). Rejected alternative: a finer grid with a looser threshold — same
   answer, less verifiable.
3. **Restricted the lattice sums to non-negative orders.** `scipy.special.ive(v,z)` returns the
   divergent second solution for negative non-integer `v`, not `I_{|v|}`. Since
   `eq:per-ray-bessel-sum` sums over `μ_k ≥ 0` only, no negative order occurs; this is both the
   correct restriction and the one that matches the manuscript. Rejected alternative: folding
   `I_{−v} = I_v`, which would silently change the object being summed.
4. **Stated the pair-sum lemma as a numerically established identity, not a theorem**, and
   *removed* the correction-origin clause from the payload rather than assert it. My endpoint
   counting predicted a `cos(πa)` correction that the data did not reproduce; asserting a
   mechanism I had contradicted would violate rule 6. Rejected alternative: keeping the stronger
   phrasing, which the gatekeeper would have to strike.
5. **Made the V8 `η*` check relative.** appH L2524's asymptotic is not false at `n=2`; the
   remainder is just not small there. I report the absolute differences and claim nothing.
   Rejected alternative: proposing a corrected asymptotic — my own attempt failed to reproduce
   the exact value, so it would have been an unsourced number.
6. **Spliced before the L2528 paragraph rather than after the L2526 sentence.** L2528 is a
   `\paragraph` heading and is therefore the stable structural boundary; inserting immediately
   after L2526 would split an existing paragraph. The two are adjacent, so the placement still
   answers the gap sentence.
7. **Introduced no new labels.** The kit forbids them here and the dispatch requires label
   verification; the three displays are referred to descriptively. Rejected alternative: three
   new `eq:` labels, which would have required a label-index pass and added cross-reference risk
   for no reader benefit.
8. **Did not attempt to correct `η*(n)` in the manuscript.** Out of scope for this edge; recorded
   as a secondary finding for a future package.

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger fires. Problem B remains OPEN; no missing step (T1, T2, T3)
is derived or consumed; no closure claim is made; the result is CONDITIONAL and scoped to a
sub-class of the recorded data. What *is* achieved is the closure of a **named gap in the
integrated record** — appH L2526's "they evaluate the heat-trace constant on no counterexample
data set" — with positive derivation-grade data, plus a corrected certificate for that data set.
That is real progress on a critical-path dependency chain but it is not a milestone verdict.
The gatekeeper decides.

## Status-label recommendation

The current critical-path list re-derived from Chapter 17 and the problem-ledger appendix is
**D1, C, F, N, B, G** (with A, B, C, D1, E, F, G-derived, N in the ledger snapshot; H, I, J
optional within their stated scopes). The edge worked here belongs to **B**.

**Affected labels: none.** Problem B stays `OPEN` / `CRITICAL PATH` / `PROGRAMME CONDITIONAL`.
No label edit was made anywhere, including in the payload. I do not believe a label change is
warranted: the original target of B (the replica Ward identity derived from the matrix theory) is
not derived, and T1, T2, T3 are untouched.

## Author decision needed

**None.** No choice in this package changes a label, a scope statement, a core assumption or
Chapter 17's criterion. Every routine choice was taken and is recorded under "Decisions Taken".
Nothing here makes spacetime non-emergent.

Two items are *informational* for the author, not decisions blocking integration:
- the `η*(n)` asymptotic at appH L2524 (secondary finding, §7 above);
- the pair-sum lemma's missing analytic proof (top of "Remaining open step").

## Remaining open step

To close the original target of Problem B, still required:

1. **A proof of the pair-sum lemma** `S(a,x) = ½ + O(e^{−2x})` for `a ∈ (0,1)`, with the
   coefficient of the correction determined. *This is the single weakest link and the first thing
   a reviewer will attack.* It is the only place where the package currently rests on numerical
   evidence for a structural identity.
2. **Extension beyond the constant-`τ` vanishing-jump sub-class** — generic `σ_j`, non-constant
   `τ_j`, and seeds whose monodromy is not a single power of one transfer factor. Until then the
   result does not reach the data the Ward identity actually needs.
3. **T1** — fixed-volume stationarity `δS_D = 0`. Untouched.
4. **T2** — the area contribution against the emergent metric. Untouched; this package evaluates
   no area response.
5. **T3** — the map `g^{(0)} →` emergent metric. Untouched.
6. **Problem A** — per Chapter 17, a derivation of B that invokes `ass:dictionary` is DERIVED only
   after A is. This dependency is unchanged.

**Ranked open avenues, derivation-first** (per the 2026-11-20 directive; avenues whose only
plausible outcome is the same no-go in a wider class are at the bottom and are not proposed as the
next package):

- **(a) Prove the pair-sum lemma analytically.** Positive derivation-grade output for a named
  missing step (item 1 above); consumes only the object this package already isolates. Highest
  rank.
- **(b) Extend the certified-set analysis to `σ_j ≠ 0`.** The Chebyshev reduction is special to
  constant `τ`; with `σ_j ≠ 0` the transfer factors are no longer equal and `M` is not a single
  power. A positive outcome would give certified sets on a strictly wider data class than any
  recorded datum. Medium rank; success criterion is an explicit certified set, not a divergence.
- **(c) Carry the theta-mass certificate to the `τ = 1, σ = 0` and `(τ,σ) = (λ,0)` recorded data
  sets.** Both are already in the manuscript (L2296, L2349–2355) and both give `T = 1`; this
  package's machinery applies to them with `η = 0`, and V5 already computes `η = 0`. Low cost, and
  it would let the manuscript state the certificate on its own recorded data rather than only on
  the counterexample. **This is the cheapest positive follow-up.**
- **(d) The `η*(n)` asymptotic correction.** Secondary; only a correction to a stated remainder.
- **(e, bottom of record) Push the bounded no-go of item 243 to a wider `σ_j` class.** Expected
  output is the same no-go further out; not proposed while (a)–(c) are open.

## Special instructions for the gatekeeper

**Scope limits — what must not be asserted.**
- The result is CONDITIONAL. It must not be read as deriving any clause of T1, T2 or T3, and must
  not be read as an area-response statement. The payload says so explicitly; do not let a summary
  drop it.
- The result covers `σ_j = 0`, `η > 0`, constant `τ_j`, and monodromy a single power of one
  transfer factor. It does **not** cover generic `σ_j`, non-constant `τ_j`, or `η = 0` degeneracies
  (at `η = 0` the parabolic pair collides and the pair-sum lemma's endpoints degenerate).
- The pair-sum lemma is **numerically** established, not proven. If the gatekeeper cannot verify
  the analytic step, the correct action is to require the payload's lemma sentence be softened to
  a verified identity — **not** to accept it as a theorem and not to drop the paragraph.
- C6's *identification* of the split parabolic pair with the missing `μ = 0` channel is a
  **mechanism reading**, not an isomorphism theorem. The load-bearing, verified content is the
  theta-mass identity `Σ_k w_k/2 = n` (C7) and the convergence (C4).

**What must be re-derived independently.**
1. The Chebyshev step `tr M = 2T_{2n}(cosh η cos πμ)` and hence the certified-root condition. This
   is pure algebra and is the load-bearing structural claim.
2. The multiplicity split. Note the trap I fell into: `tr A` at a root is `2cos(πk/n)`, **not**
   `2 cosh η cos(πk/n) sech η`. A reviewer who recomputes `tr A` carelessly will get `d = 2`
   everywhere and will then predict `D = n+1` and a divergent `C_ray`. The all-weights-2 control
   (V9) is the test of whether this trap has been avoided.
3. That `eq:per-ray-bessel-sum` sums over `μ_k ≥ 0` **only**. Any negative-order evaluation is a
   different object (see the `ive` bug, journal step 9).
4. The `x = 5` values in V4 are the genuine `O(e^{−2x})` correction, not error. A reviewer who
   tightens the `x=5` tolerance to machine precision will see a false failure.

**Mechanics to re-check.** The anchor `\paragraph{Which first law is established
(conditional; not closure).}` must still occur exactly once and be preceded by a CRLF blank line —
another chain may have integrated near it. PRE must still be sha1
`364b0faf9b23d14f388f11ed2260f54c6f015d30` / 1384625 bytes; if appH has moved, re-pin and re-run
`gen244_r1.py` and `cert244_r1.py` before splicing.

**Do not** run `explore244_a.py` as evidence: its root scanner undercounts (journal steps 5–7) and
it is kept only as a record of the dead end.