# Proposal 243-b-zero-cell-occupation-generic, round 1

Frontier edge: `B.nonblock-h2-zero-cell-occupation-generic` (rank 10, minted post-242,
`state: untried`, `prior_attempts: []`). Round K = 1. No gatekeeper review existed for this
edge; this is its first round.

---

## Result

The target as posed is **not deliverable in either disjunct**, and the reason is derived, not
measured. Four statements are established (exact algebra on the recorded per-ray class, each
verified symbolically and/or numerically with positive controls in this folder):

- **Theorem A (apex trace identity).** On the vanishing-jump sub-class (`sigma_j = 0`, any
  nonzero `tau_j`), `M(0)` is a product of upper-triangular matrices, hence upper triangular with
  diagonal `(T, T^-1)`, `T = prod_j tau_j`. Therefore `tr M(0) = T + T^-1`, an identity involving
  no `sigma_j` and no ray ordering. When every `tau_j > 0` this is `>= 2`, with equality exactly
  when `T = 1`. **Consequence:** the scenario the item-241 obstruction describes - certified roots
  carrying no channel at the bottom of the spectrum *because that trace falls below 2* - is
  unreachable on this sub-class.
- **Theorem B (complete n=1 solution).** For `n = 1`, `tau_0, tau_1 > 0`, `sigma = 0`:
  `tr M(mu) = (T + T^-1) cos^2(pi mu) - (tau_0/tau_1 + tau_1/tau_0) sin^2(pi mu)`, the second
  coefficient being `(tau_0^2+1)(tau_1^2+1)/T`. The trace decreases strictly on `[0,1/2]`, so
  there is exactly one certified root there; it lies in the open zero cell `(0,1/2)` exactly when
  `T != 1`, with `cos(pi mu_1) = (tau_0+tau_1)/sqrt((tau_0^2+1)(tau_1^2+1))`. **Both directions of
  the zero-cell criterion are a theorem on this sub-class at n=1.** It reproduces the item-242
  payload's dilation formulas exactly (checks V4a-V4e).
- **Theorem C (the criterion is false in general).** For uniform vanishing-jump data
  `tau_j = e^eta`, `sigma_j = 0`: `tr M(mu) = 2 T_{2n}(cosh eta cos(pi mu))`, the certified roots
  solve `cosh eta cos(pi mu) = cos(pi k/n)`, and the smallest positive root satisfies
  `cos(pi mu_1) = 1/cosh eta`, **independently of n**, while `T = e^{2n eta} != 1` for every
  `eta != 0`. The cell `(0,1/(2n))` is occupied exactly when `cosh eta cos(pi/(2n)) < 1`. Hence
  for every `n >= 2` an open interval of `eta` has `tr M(0) > 2` with the cell **empty**. The
  threshold `eta*(n) = arccosh(sec(pi/(2n)))` has the expansion `pi/(2n) + pi^3/(48n^3) + O(n^-5)`
  (symbolic series), so `T*(n) = e^{2n eta*(n)} = e^pi (1 + pi^3/(24n^2) + O(n^-4))` approaches
  `e^pi`; at every `T > e^pi` the cell is empty for all sufficiently large `n` although
  `tr M(0) = T + T^-1 > 2`. **The empirical criterion's sufficient direction is false.**
- **Theorem D (the recorded data).** Both recorded NAMCG transmission data sets lie on the
  vanishing-jump sub-class with `T = 1`: the scalar gluing has `tau_j = 1, sigma_j = 0`
  (appH L2296), and the connection-sector data are `(tau, sigma) = (lambda, 0)` with
  `lambda in {-1,+1,+1,+1}` and `2n` even, so `T = lambda^{2n} = 1` on every eigencomponent
  (appH L2349-2355). Hence on **every** recorded datum `tr M(0) = 2` exactly and `M(0)` is a
  non-trivial shear (`[[1, 2 pi n],[0,1]]` for the scalar gluing). The bottom root is then
  `mu = 0` with `d = 1`, the open zero cell is empty, and the uniform-cone channel that
  item-241 identifies as missing is **present**.

**Resolution of the target's dichotomy.** Disjunct (A) - "prove that the NAMCG doubling gluing
produces data with `tr M(0) > 2`" - is **false on every recorded NAMCG datum**: `tr M(0) = 2`
exactly, by Theorem A applied to the two recorded gluings. The parenthetical dependence on the
empirical criterion is separately void: by Theorem C, `tr M(0) > 2` does not imply occupation even
where the criterion's antecedent holds. Disjunct (B) - "find the spectral input replacing the
missing channel when the cell is empty" - resolves as follows: on the recorded data the cell *is*
empty, and no replacement input is needed, because the channel standing in for the uniform cone's
zero angular channel is the `mu = 0` root itself, with `d = 1`, since `M(0)` is a non-trivial
shear. **The dichotomy conflates "the open cell `(0,1/(2n))` is empty" with "the `mu = 0` channel
is missing". On the NAMCG datum both halves of the target's premise are settled in the negative,
and the obstruction of item-241 does not bite on it** - item-241's divergence is stated for
generic certified data with `tr M(0) != 2` (appH L2482), a class the recorded gluings do not lie
in.

This is a **bounded** package. It derives no clause of the stationarity condition, no area
contribution and no scaffold-to-emergent map; it touches none of T1/T2/T3; it computes no area
response and evaluates the heat-trace constant on no counterexample data set. Problem B stays
`Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.`

---

## Target and status

**Frontier edge** (`reports/graph/frontier.yaml`, re-pinned live this session:
`95b537c06e1296f20b7e8495d5d65e62e5bf6499` / 3,874,733 B, matching the dispatch):

- `id: B.nonblock-h2-zero-cell-occupation-generic`, L4367-4389; `state: untried`;
  `prior_attempts: []`; `rank: 10`; `closable_now: yes`.
- `named_as` (L4368), verbatim from review-242-r2 L60 avenue (1): "occupation of the zero cell on
  generic per-ray data - prove the NAMCG doubling gluing produces tr M(0)>2 data, or find the
  spectral input replacing the missing channel when the cell is empty; highest-value,
  derivation-grade for avenue (i) if it succeeds".
- `missing_inputs` (L4377-4380): no generic certified data set with the cell occupied is on the
  record; no source computes the alternative deliverable; the emergent-metric reading stays gated
  on T3.
- `standing_caveats` (L4388), three, all inherited and binding, including item (3): "the
  ~1/sqrt(mu) correction - the per-ray root separations are CONSTANT in mu, NOT tightening".
- Sibling `B.nonblock-h2-zero-cell-criterion-proof` (L4391-4411, rank 11, avenue 2) was **not**
  bundled. Its boundary against this package is recorded in "Research and reasoning" below and in
  "Remaining open step".
- Consumed history `B.nonblock-h2-apex-channel-completion` (L4349-4365, `state:
  attempted-integrated`, rank 87) read for its `prior_attempts` and `standing_caveat_F7`.

**Problem B, problem-ledger appendix** (`chapters/appH-microscopic-proofs.tex`, re-pinned live:
`f0d6b98e7e0618f5b42179f0f29d88ea112405c5` / 1,379,493 B / 7,045 CRLF pairs, matching the
frontier's post-242 re-pin):

- L2199-2205: `\section{Problem B: replica Ward identity}`, `\label{sec:status-B}`,
  "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL."
- L2225-2234, the missing step: derive `delta S_D = 0` for the allowed fixed-volume variations,
  establish the area contribution and its relation to the *emergent* metric without presupposing
  that metric or the Chapter 5 fluctuation split, and supply the specified map from the auxiliary
  scaffold to the emergent metric.
- Classification: **PROGRAMME-CONDITIONAL**, and per `chapters/ch17-agenda.tex` L674-676 (verbatim)
  "A derivation of B or F that still invokes Assumption~\ref{ass:dictionary} is DERIVED only after
  Problem~A is." Problem A is wholly author-parked, so no B result can be DERIVED-status this
  cycle. This package therefore cannot and does not claim DERIVED status.

**Attack order** (`chapters/ch17-agenda.tex` L647-669, `sec:ch17-order`): D1, C, F, N, **B (item
5, L664-665)**, G. `ch17-agenda.tex` re-pinned live: `76e2d8bfbb938631eae3295fa3caef30097e6e34` /
39,763 B / 793 CRLF, unchanged post-242.

---

## Source reading

**Digest + targeted reads.** Not a full scan.

- `scratch/digest.md` read first; compact-mode pin `c8f7420761cedb2f70ef150e80af05b032653e50` /
  28,324 B as dispatched. `make_digest --check` is vacuous on this permanently-dirty tree
  (memory: `make-digest-check-vacuous`), so it was not relied on; `chapters/appH-microscopic-proofs.tex`
  is marked CHANGED in the digest and was re-pinned live instead.
- Read in full: `chapters/appH-microscopic-proofs.tex` L2199-2504 (the whole Problem B ledger
  region: ledger label L2199-2205, missing step L2225-2234, item-235 classification L2236-2286,
  the doubling-gluing identification L2288-2307, the Friedrichs discharge L2309-2329, the
  connection-sector transmission data L2330-2372, item-239 L2373-2401, item-240 L2402-2446, the
  equivariance classes L2447-2474, item-241 L2475-2489, item-242 L2491-2501) and
  `chapters/ch17-agenda.tex` L645-678.
- Read: `reports/graph/frontier.yaml` (the target edge, its sibling and the consumed edge, all
  quoted above); `reports/ledger.md` `## 241` and `## 242`;
  `proposals/242-b-apex-channel-completion/review-r2.md` L41-66 (Scope of what is established, the
  five ranked avenues) and `proposal-r2.md`; `proposals/242-b-apex-channel-completion/verify242_r1.py`
  V7 (the seven-family list, L286-314) and its frozen conventions (L26-30);
  `reports/sme-scout-20261219-0359.md` (`93fe3b1baf8e0e9b203036a6941c509bb3d416e9` / 48,952 B);
  `scripts/payload_kit.py`; `MILESTONE.md` L6-39.
- **Full-scan question flagged for the gatekeeper.** CLAUDE.md rule 3(c) makes a full scan
  mandatory for a proposal that changes "a definition, an assumption, a scope statement or a status
  passage". This payload does not change any existing passage; it *adds* a scope statement about
  the extent of the zero-cell criterion, which bears on the already-scoped sentence at appH L2500.
  I did not read every file in the manifest. The gatekeeper owes a full scan at integration
  ordinal 158 in any case (ledger `## 242` Bookkeeping; item 242 at ordinal 157 was scan-exempt),
  so the two can be discharged together. If the gatekeeper reads 3(c) as triggered, the scan is
  already owed and no extra cost arises.
- No file was unreadable.

---

## Research and reasoning

### Conventions (frozen, taken from the item-240/241/242 records)

Flat cone of total angle `2 pi n`, scalar field without matrix fibre, `2n` rays at
`chi_j = j pi`, arc length `ell = pi`. Wronskian-conserving jumps
`u(chi_j^+) = tau_j u(chi_j^-)`, `u'(chi_j^+) = tau_j^{-1}(u'(chi_j^-) + sigma_j u(chi_j^-))`,
i.e. `J(tau,sigma) = [[tau,0],[sigma/tau,1/tau]]` and the arc transfer
`P(mu) = [[cos(mu ell), sin(mu ell)/mu],[-mu^2 sin(mu ell)/mu, cos(mu ell))]`, so `P(0) =
[[1,ell],[0,1]]`. Monodromy `M(mu) = (P J_{2n-1}) cdots (P J_0)`, sector condition
`tr M(mu) = 2`, certified roots `mu_k >= 0`, multiplicities `d_k = dim ker(M(mu_k) - I)`.
These are the conventions of `proposals/241-b-per-ray-area-response/verify241_r1.py` as frozen in
`verify242_r1.py` L26-30, and they reproduce appH L2476-2481 exactly.

**Deliberate widening of one hypothesis.** The item-241 paragraph assumes `tau_j > 0`. This
package states the trace identity for `tau_j != 0`, because the recorded connection-sector datum
has `lambda = -1` on the antiperiodic eigencomponent and appH L2352 records that it "lies outside
the `tau > 0` uniform family". The inequality `tr M(0) >= 2` is then explicitly scoped to
"when every `tau_j` is positive". This is a scope widening of an *identity*, not of a conclusion,
and it is what makes Theorem D cover the connection sector.

### Theorem A (established identity)

With `sigma = 0`: `J_j = diag(tau_j, tau_j^{-1})` and `P(0) = [[1,ell],[0,1]]`, so
`P(0) J_j = [[tau_j, ell tau_j^{-1}],[0, tau_j^{-1}]]` is upper triangular for every `j`.
`M(0)` is the product of the `2n` such matrices in the recorded order, hence upper triangular with
diagonal `(prod_j tau_j, prod_j tau_j^{-1}) = (T, T^{-1})`. Therefore `tr M(0) = T + T^{-1}`.
For `tau_j > 0`, `T > 0` and AM-GM gives `T + T^{-1} >= 2` with equality iff `T = 1`. The identity
is insensitive to `sigma` (which never enters `P(0)` or `diag`) and to ray ordering (diagonal
entries of triangular matrices multiply commutatively).

*Verification:* symbolic at `n = 1,2,3` (V1, residual exactly 0, plus `M(0)_{10} = 0` and
`det M(0) = 1`); 24 random `sigma = 0` data sets at `n = 1..8`, worst deviation `1.421e-14` (W1);
positive control W6/V5: with `sigma != 0` the identity fails, the symbolic residual being
`ell(ell s_0 s_1 + s_0 t_1^2 + s_0 + s_1 t_0^2 + s_1)/(t_0 t_1)` and the numeric worst deviation
`5.811e+02`.

*Verification of Theorem C's trace formula:* V7 checks `tr M(mu) = 2 T_{2n}(cosh eta cos(pi mu))`
exactly at `n = 1,2,3,4` (residual 0 after rewriting in exponentials), together with `det M(mu) = 1`
and `tr(P J) = 2 cosh eta cos(pi mu)`; V8 checks the root set of `T_{2n}(x) - 1` exactly at
`n = 1..4`; V9 is the positive control (`sigma != 0` breaks the formula). A first run of V7 failed
at every `n` because the loop built `A^n` instead of `A^{2n}` - the monodromy runs over `2n` rays -
and the failure was fixed rather than tuned away.

### Theorem B (established, n = 1, sigma = 0)

With two rays, `M(mu) = P(mu) J_1 P(mu) J_0`. Writing `c = cos(pi mu)`, `s = sin(pi mu)/mu` and
expanding gives `tr M(mu) = (T + T^{-1}) c^2 - (tau_0/tau_1 + tau_1/tau_0) s^2` with the
`mu ell`-normalisation `ell = pi`; the second coefficient equals
`(tau_0^2 + 1)(tau_1^2 + 1)/T` because `tau_0/tau_1 + tau_1/tau_0 = (tau_0^2+tau_1^2)/(tau_0 tau_1)`
and `tau_0^2 + tau_1^2 + 2 = (tau_0^2+1)(tau_1^2+1)/(tau_0 tau_1)` - the check V4c confirms the
identity `t_0/t_1 + t_1/t_0 = 2(1+d^2)/T` on the dilation member. The trace is therefore a
convex combination of `A = 2 + (T-1)^2/T` at `mu = 0` and `B = -(tau_0+tau_1)^2/T` at `mu = 1/2`,
with `A > 0 > B` for `T != 1`, so it decreases strictly and has exactly one root in `[0,1/2]`.
Solving `A c^2 + B(1-c^2) = 2` for `c^2` gives
`c^2 = (2 - B)/(A - B)`; V3c/D shows `A - B` simplifies and V3d records the exact identity
`c^2 - 1 = -(t_0 t_1 - 1)^2/((t_0^2+1)(t_1^2+1))`, whence `c^2 < 1` iff `T != 1` and `c^2 > 0`
always. That is both directions of the criterion at `n = 1`.

*Consistency with the integrated payload.* The item-242 payload (appH L2494-2496) states the
dilation-family trace `(T + 1/T) cos^2 - (2(1+d^2)/T) sin^2` with `T = 1 - d^2`, and the roots
`{m +- delta}` with `sin(pi delta) = d^2/sqrt(4+d^4)`. Checks V4a (trace match, diff 0), V4b
(`T = 1-d^2`), V4c, V4d (`sin^2(pi mu) = d^4/(4+d^4)` on the integer sector) and V4e
(`cos^2(pi mu) = 4d^2/(4+d^4)` on the half-integer sector) reproduce all of them from Theorem B.
This is a genuine cross-check, not a restatement: V4e initially failed with the wrong sign and
was corrected only after the payload's own value was matched.

### Theorem C (established; the criterion is false in general)

For uniform `tau_j = e^eta`, `sigma_j = 0` every jump matrix is the same
`J = diag(e^eta, e^{-eta})`, so `M(mu) = A^{2n}` with the single `2 x 2` matrix
`A = P(mu) J`. Two facts fix its trace powers. First `det A = det P(mu) det J = 1`, because
`det P(mu) = cos^2(mu pi) + sin^2(mu pi) = 1` in the frozen normalisation. Second
`tr A = cos(mu pi)(e^eta + e^{-eta}) = 2 cosh eta cos(mu pi)`. For any `A in SL(2)` the Cayley-
Hamilton power identity gives `tr(A^m) = 2 T_m(tr A / 2)` with `T_m` the Chebyshev polynomial of
the first kind, so
`tr M(mu) = 2 T_{2n}(cosh eta cos(pi mu))`.
The sector condition `tr M = 2` is therefore `T_{2n}(x) = 1` at `x = cosh eta cos(pi mu)`, and the
polynomial `T_{2n}(x) - 1` has exactly the `2n` roots `x = cos(pi k/n)`, `k = 0..2n-1`, with
multiplicities (V8, exact). Hence the certified roots solve `cosh eta cos(pi mu) = cos(pi k/n)`.
All roots lie in `[-1,1]`, so `cos(pi mu) <= sech eta` at every certified root; the smallest
positive one is `k = 0`, giving `cos(pi mu_1) = 1/cosh eta`, **independent of `n`**. The cell
`(0, 1/(2n))` contains `mu_1` iff `mu_1 < 1/(2n)` iff `cos(pi mu_1) > cos(pi/(2n))` iff
`cosh eta cos(pi/(2n)) < 1`. Since `T = e^{2n eta} != 1` for `eta != 0`, `tr M(0) = T + T^{-1} > 2`
throughout (Theorem A, exact), yet the inequality fails as soon as
`eta > eta*(n) = arccosh(sec(pi/(2n)))`.

*Threshold expansion (established, symbolic).* `arccosh(sec a) = a + a^3/6 + a^5/24 + O(a^6)`
(sympy series, checks D3a/D3b/D3d, coefficients 1, 1/6, 1/24). With `a = pi/(2n)`:
`eta*(n) = pi/(2n) + pi^3/(48 n^3) + O(n^-5)` and
`T*(n) = e^{2n eta*(n)} = e^pi (1 + pi^3/(24 n^2) + O(n^-4))`. The numeric ratios converge to 1
in 50-digit arithmetic (`9.41e-06, 3.68e-08, 1.44e-10, 5.61e-13` at `n = 256, 4096, 65536,
1048576`), the deviation shrinking as the predicted `O(n^-2)`. **The numeric table is corroboration
only; the coefficients come from the series.** Note the double-precision difference
`eta*(n) - pi/(2n)` suffers catastrophic cancellation for large `n` (at `n = 1024` the difference
is `~2e-10` against terms of size `~1.5e-3`), which is why the convergence test is run in 50-digit
arithmetic.

*n = 1 has no threshold.* There the cell is `(0,1/2)` and `cos(pi mu_1) = sech eta > 0` for every
finite `eta`, so `mu_1 < 1/2` always (D0). The naive `arccosh(sec(pi/2))` is a double-precision
artifact of `sec(pi/2)` and is not a threshold; the script says so and skips `n = 1`.

*Boundary strictness.* At `eta = eta*(n)` the cell condition is an equality and the cell is open,
so the root `mu_1 = 1/(2n)` exactly is **not** in it. Checked algebraically (no `acos`
round-trip) at `n = 2,3,8,64` (D2b).

*Numerical corroboration.* `explore243_b.py` B2 tabulates `n = 1..8` at five `eta` values:
`tr M(0)` matches `2 cosh(2n eta)` to all printed digits, `mu_1` matches
`arccos(sech eta)/pi` to 8 decimals, and the cell column flips from YES to NO exactly across
`eta*(n)` - e.g. `n = 2`, `tau = e^{0.9}`: `tr M(0) = 36.6256 > 2` but `mu_1 = 0.254165 > 0.25`,
cell EMPTY. B3: 12 random `sigma = 0` sets at `n = 2,3` give 12/12 occupied cells with exactly one
sign change each - occupation is generic on that class only in the small-anisotropy regime, which
is what Theorem C quantifies.

### Theorem D (established; the recorded data)

Scalar gluing: appH L2296, "the transmission data are therefore `tau=1` and `sigma=0` at every
ray, the unique member of the uniform family with trivial jump matrix". Then `T = 1`,
`tr M(0) = 2`, and `M(0) = P(0)^{2n} = [[1, 2n ell],[0,1]] = [[1, 2 pi n],[0,1]]`, a non-trivial
shear (W4: off-diagonal `6.283185 = 2 pi` at `n = 1`, `12.566371 = 4 pi` at `n = 2`).
Connection sector: appH L2349-2350, `(tau, sigma) = (lambda, 0)` on every eigencomponent,
`lambda in {-1,+1,+1,+1}`; appH L2355, "The number of rays `2n` is even". Hence
`T = lambda^{2n} = 1` for every eigencomponent including `lambda = -1`, `tr M(0) = 2`, and
`M(0)` is a non-trivial shear (W5, checked on every eigencomponent; for `lambda = -1`,
`(P J)^2 = [[1, 2 ell],[0,1]]`, so `(P J)^{2n} = [[1, 2 pi n],[0,1]]`).

Since `tr M(0) = 2`, `M(0) - I != 0` is nilpotent of rank 1, so `dim ker(M(0) - I) = 1`: the root
`mu = 0` is certified with `d = 1`. This is exactly the statement appH L2482 makes for uniform
data and appH L2301/L2357 make for the angular spectrum ("the free cone lattice
`mu^2 = (k/n)^2`"). The open cell `(0, 1/(2n))` is empty because the next certified root is
`mu = 1/n > 1/(2n)`. So on every recorded datum: `tr M(0) = 2` (not `> 2`), the cell empty, and
the uniform-cone zero channel present at `mu = 0` with `d = 1`.

### Why the dichotomy is mis-posed, and what replaces it

The target's parenthetical assumes `tr M(0) > 2` is the route to a certified root inside
`(0, 1/(2n))`. Theorem C shows that inference is false outside `n = 1`. The target's second
disjunct assumes the relevant question is what *replaces* a missing channel. Theorem D shows that
on the recorded data nothing is missing: the `mu = 0` channel is present with `d = 1`, which is
precisely why appH L2482 can write the uniform Bessel sum as
`e^{-x}[I_0(x) + 2 sum_{m>=1} I_{m/n}(x)]` and why the item-241 checks reproduce the plane
identity and the flat-cone term `(1/12)(1/n - n)` at `n = 1,2,3` to `1.5e-11` (appH L2488).
Item-241's divergence is a property of the three generic certified data sets it checked
(`tr M(0) != 2`, `mu_min >= 0.44`, appH L2482), not of the NAMCG datum.

**This does not close anything.** Item-241's conclusion stands: the certified root set does not
determine `C_ray` on the per-ray class, and the missing ingredient it names - the radial
contribution at the apex of the sub-unit channel (appH L2489) - is untouched here. T1, T2 and T3
are untouched.

### Hypotheses the negative rests on, and the relaxation of each (author directive 2026-11-20)

The obstruction to disjunct (A) depends on five hypotheses. Each is listed with the relaxation
that could remove it, what this package found when that relaxation could be explored, and whether
the avenue stays open.

| # | Hypothesis | Relaxation that could remove it | Status after exploration |
|---|---|---|---|
| H1 | `sigma_j = 0` on the recorded data (appH L2296, L2349-2350) | a gluing with non-vanishing jumps | **Closed by the record, not by this package.** appH L2293-2296 states the doubling gluing makes the field continuous across each ray with the doubled coefficients entering as a bounded jumping potential, so `tau=1, sigma=0` is "the unique member of the uniform family with trivial jump matrix"; appH L2347-2349 forces the identified jumps of both the field and the normal derivative to vanish on every connection-sector eigencomponent. The trace formula for `sigma != 0` uniform data was derived anyway (V6: `tr M(0) = 2 T_{2n}((2+sigma ell)/2)`, exact at `n=1,2`) so the class is characterised, but the record excludes it as NAMCG data. Note the `sigma < 0` branch is additionally blocked by the item-235 bounded no-go (appH L2274-2278), which stands and is neither re-attempted nor extended. |
| H2 | `2n` even, so `lambda^{2n} = 1` | an odd number of rays, or a closure monodromy `!= 1` | **Structural.** The cone of angle `2 pi n` has `2n` rays by construction; appH L2355 records the evenness as the reason every component's closure monodromy is the periodic one. No within-core relaxation identified. |
| H3 | scalar field without matrix fibre; `M` is `2x2` | the matrix-fibre lift | **Open, and named by the record as out of scope.** appH L2305 lists "the matrix-fibre lift" among what the identification does not treat. A fibre would replace `diag(tau_j, tau_j^{-1})` by a matrix jump and Theorem A's triangularity would fail. This is a genuine positive-aimed avenue but it is a core extension, not a within-core route. |
| H4 | flat cone of angle `2 pi n`, `ell = pi`, uniform rays | a squashed or non-conical background; non-uniform ray positions | **Open.** The frontier band already carries a `squashed-cone` edge (rank 16). Theorem A survives non-uniform ray *positions* (the identity is order-independent) but Theorem C's Chebyshev reduction uses uniformity. |
| H5 | the sector condition is `tr M(mu) = 2` with the certified-root multiplicities `d_k` | a different boundary condition at the apex, or a different sector equation | **Gated upstream.** Item-242 discharged the apex branch selection conditionally on the two manuscript records (the Friedrichs extension; the form domain being the closure of smooth sections), and item-237's resolvent identification remains PROGRAMME-CONDITIONAL. This is avenue (3) of the ledger ranking, upstream-gated on item-237, and is not dispatchable. |

**Avenue explored and honestly abandoned (avenue 4, closed form of `C_ray`).** `explore243_c.py`
attempted `C_ray` from `eq:per-ray-bessel-sum` on the counterexample class. The uniform `tau != 1`
rows are **truncation-limited**: `explore243_c.py` truncates the Bessel sum at `m = 40n` (L115),
which for `X = 200..400` is far too few terms, and the computed values track `-X/2` rather than any
asymptotic law. They were recorded in `explore243_c_output.txt` C2 and are **not** used for any
claim. The `n = 1` row (C1) is likewise not convergent. The NAMCG datum's `C_ray` is *not*
recomputed here: the integrability and the flat-cone constant on that datum are carried by appH
L2488 (reproduced to `1.5e-11` at `n = 1,2,3`), which is a manuscript record, not this package's
output. Pursuing a correct truncation would be avenue (4), for which no source names a success
criterion.

### Ranked open avenues (derivation-first, author directive 2026-11-20)

1. **The apex radial contribution at the sub-unit channel** - the ingredient appH L2489 names as
   the missing one, and the only route here whose success criterion is a positive
   derivation-grade output for a named missing step. Success criterion: a finite, data-dependent
   constant for `C_ray` on certified data outside the dilation sub-family, computed from the
   per-ray radial operator *with* the apex rather than from the Bessel-sum substitution, reducing
   to `(1/12)(1/n - n)` on the uniform datum. **What transfers from this package:** Theorem A
   supplies the exact bottom-of-spectrum channel datum (`tr M(0) = T + T^{-1}`, and `= 2` with a
   `d = 1` `mu = 0` channel on the recorded data) that any such computation must reproduce as its
   boundary case; Theorem D fixes the normalisation it must hit; Theorem B supplies the exact
   `n = 1` root as a check. Related to ledger avenue (4) but sharper: avenue (4) as recorded asks
   for a closed form beyond the dilation sub-family, whereas the named missing ingredient is the
   apex radial term itself.
2. **A re-scoped zero-cell criterion (boundary with avenue 2, recorded not bundled).** Avenue 2
   (`B.nonblock-h2-zero-cell-criterion-proof`, rank 11) is recorded as "a proof of the zero-cell
   criterion, including the necessary direction". Theorem B proves **both** directions on the
   `sigma = 0` sub-class at `n = 1`; Theorem C **refutes the sufficient direction in general**, so
   avenue 2 is not attainable as a general theorem and can only be attained as a class-restricted
   statement (e.g. both directions on `sigma = 0` at `n = 1`, plus whatever holds on the
   dilation sub-family at `n >= 2`, where item-242's `{m +- delta}` lattice gives
   `mu_min = delta -> 0` as `d -> 0` and hence occupation). The necessary direction at `n >= 2`
   on non-uniform `sigma = 0` data remains open; on that class `tr M(0) = T + T^{-1} >= 2` always,
   so it is equivalent to "`T = 1` implies the cell is empty", which is **not** proved here.
   This is a consequential narrowing of a rank-11 edge's target and the orchestrator should see it
   before dispatching that edge. It is recorded as a boundary, not bundled.
3. **Matrix-fibre / non-scalar sector (H3).** Positive-aimed but a core extension; flag for the
   author/fundamentality route, not proposed as a researcher package.
4. **Squashed or non-conical backgrounds (H4).** Positive-aimed; the frontier already carries a
   rank-16 `squashed-cone` edge, so this is a routing question rather than a new target.
5. **Avenue (3), the resolvent/Friedrichs identification.** Upstream-gated on item-237
   (PROGRAMME-CONDITIONAL). Not dispatchable; recorded for completeness.
6. **Avenue (5), the ledger missing step itself (T1/T2/T3).** The target problem, unchanged.

Avenues whose only plausible outcome is the same no-go in a further named class are **not** listed
above the line: H1 and H2 are closed by the record and H5 is upstream-gated, so none of the three
is proposed as a next package.

### SME scout intersection (weighed, honestly bounded)

`reports/sme-scout-20261219-0359.md` (`93fe3b1baf8e0e9b203036a6941c509bb3d416e9` / 48,952 B) was
read. It predates items 241 and 242 and carries **no zero-cell content**; no connection is
invented. Its closest route is R2 (an angular heat-trace expansion of `L_J` as a functional of
`(tau_j, sigma_j)`); Theorem A supplies exactly the bottom-of-spectrum datum such an expansion
would need, and Theorem C supplies a class on which that datum is `T + T^{-1}` with `T` free of
`n`. That is a partial intersection, recorded as a lead and not as a scout-driven result. A
scout-driven SME dispatch is not due (next about ordinal 160).

### Quarantine compliance

The review-r1-242 trapezoid-artifact quarantine is respected: neither `628.8` nor `1.25e13` is
quoted anywhere in this package as a measured functional value, and the generator carries a
project guard `no-quarantined-artifacts` matching `628\.8|1\.25e13` whose positive control fires.
No functional value at all is computed or quoted in this package: every number here is a monodromy
datum, a root, a threshold or a tolerance.

### Literature

No new citation is introduced and no bibliography entry is needed; the payload adds no `\cite`.
Nothing external was relied on. (Consequently `scripts/citecheck.py` was not run - there is no
`.bib` change to check. Stated explicitly so the gatekeeper does not read its absence as an
omission.)

---

## Claim classification

| Claim | Class |
|---|---|
| `tr M(0) = T + T^{-1}` on `sigma = 0`, `tau_j != 0`; `>= 2` with equality iff `T = 1` when all `tau_j > 0` | **established** (exact algebra; symbolic V1 at n=1,2,3 residual 0; numeric W1 worst 1.421e-14; positive controls V5/W6) |
| `n = 1`, `sigma = 0` closed-form trace, strict monotonicity, unique root, `cos(pi mu_1)` and `sin^2(pi mu_1)` formulas; both directions of the criterion on this sub-class | **established** (V2, V3a-d, W2a-f; reproduces appH L2494-2496 via V4a-e) |
| uniform `sigma = 0`: `tr M(mu) = 2 T_{2n}(cosh eta cos(pi mu))`, roots `cosh eta cos(pi mu) = cos(pi k/n)`, `cos(pi mu_1) = 1/cosh eta` independent of `n` | **established** (V7 exact at n=1..4, residual 0; V8 exact root set at n=1..4; W3a over 48 data sets, worst 5.169e-16; V9 teeth) |
| cell occupied iff `cosh eta cos(pi/(2n)) < 1`; threshold `eta*(n)`; `eta*(n) = pi/(2n) + pi^3/(48n^3) + O(n^-5)`; `T*(n) = e^pi(1 + pi^3/(24n^2) + O(n^-4))` | **established** (W3b 48/48; symbolic series D3a/D3b/D3d; 50-digit convergence D3c; the numeric table is corroboration only) |
| for every `n >= 2` an open interval of `eta` has `tr M(0) > 2` with the cell empty; at every `T > e^pi` the cell is empty for all sufficiently large `n` | **established** (Theorem C; W7 teeth at n=2,3,4,8, eta=1.2) |
| `tr M(0) = 2T_{2n}((2 + sigma ell)/2)` for uniform `tau = 1`, `sigma != 0` | **established** as an identity (V6, n=1,2, residual 0). **Not** a NAMCG datum: excluded by appH L2296/L2349. The `sigma < 0` branch is additionally inside the item-235 bounded no-go (appH L2274-2278), which stands. |
| on every recorded NAMCG datum `tr M(0) = 2`, `M(0)` a non-trivial shear, `mu = 0` certified with `d = 1`, the open cell empty, the uniform-cone channel present | **established**, conditional on the two manuscript records that fix the transmission data (appH L2296 scalar; appH L2349-2355 connection sector). The data identification is a **manuscript record**, not re-derived here; the monodromy consequence is derived (W4, W5). |
| disjunct (A) of the target is false on every recorded datum | **conditional** on the same two records |
| the `mu = 0` channel is present on the recorded datum, so no replacing spectral input is needed there | **conditional**, same dependency; consistent with appH L2482 and L2301/L2357, which are records |
| item-241's divergence does not bite on the recorded datum | **established** as a reading of appH L2482 (the divergence is stated for data with `tr M(0) != 2`); **not** a new computation of `C_ray` |
| avenue 2's target is not attainable as a general theorem | **established** for the sufficient direction (Theorem C); the necessary direction at `n >= 2` on non-uniform `sigma = 0` data is **unresolved** |
| H1 closed by the record; H2 structural; H3/H4 open; H5 upstream-gated | **input** (manuscript records) + **unresolved** for H3/H4 |
| `C_ray` rows in `explore243_c_output.txt` C2 | **not a claim** - truncation-limited, recorded and not used |

---

## Proposed changes

**One file, one insertion, no deletion, no replacement of existing text.**

- File: `chapters/appH-microscopic-proofs.tex`
- Payload: `proposals/243-b-zero-cell-occupation-generic/payload_243_r1_canonical.tex`
  (sha1 `4722aaf70fefdab8fa213cf14bb4f9a97e550144`, 4,679 B, 25 CRLF pairs, pure ASCII, no BOM,
  ends `\r\n\r\n` with the trailing blank line embedded).
- Position: immediately after the item-242 payload block (appH L2491-2501 and its trailing blank
  line L2502), immediately before the anchor below. This keeps the new conditional paragraph next
  to Problem B's ledger region and after the most recent payload, per the CLAUDE.md convention.
- **Anchor** (quoted, occurs exactly once in the file - verified by the generator, at line 2503,
  byte offset 359,972, preceded by a blank line):

  `\paragraph{Which first law is established (conditional; not closure).}`

- **What is kept:** every existing sentence. In particular appH L2500's scoped sentence "In the
  seven data sets checked a certified root occupies the zero cell `(0,1/(2n))` exactly when
  `\operatorname{tr}M(0)>2`" is **not** contradicted and **not** changed - it is already scoped to
  the seven data sets, and the payload's own sentence "The seven-family agreement is therefore a
  measurement on a class and not a criterion" does the scoping work without touching it. No status,
  priority or completion passage is touched.
- **Stale passages elsewhere:** none proposed for change. Two record-level observations are
  reported instead (see "Special instructions for the gatekeeper"): the ambiguity of the phrase
  "For uniform data" at appH L2482, and the un-corrected parenthetical inside the consumed edge's
  `standing_caveat_F7` at `reports/graph/frontier.yaml` L4361 (outside my write scope; the minted
  target edge at L4388 carries the corrected wording as its caveat (3)).

**Splice plan (pure byte string, no regex):**

```
PRE  = chapters/appH-microscopic-proofs.tex  sha1 f0d6b98e7e0618f5b42179f0f29d88ea112405c5  1,379,493 B  7,045 CRLF
anchor = b"\\paragraph{Which first law is established (conditional; not closure).}"   # unique, offset 359972
POST  = PRE[:359972] + payload + PRE[359972:]
        payload sha1 4722aaf70fefdab8fa213cf14bb4f9a97e550144  4,679 B  25 CRLF, ends CRLF CRLF
        predicted POST sha1 1255742bbe74b80060ca8d8cc39ca50d09973d47  1,384,172 B  7,070 CRLF
        deltas: +4,679 B, +25 lines, 0 deletions; anchor moves line 2503 -> line 2528
```

The integrator must recompute PRE live at splice time (another chain's integration may have moved
the text) and re-verify the anchor's uniqueness.

**Payload text** (canonical, CRLF):

```latex
\paragraph{The apex monodromy trace on the vanishing-jump class and the extent of the zero-cell criterion (bounded; not closure).}
Keep the setting of the paragraphs on the per-ray transmission data and on the apex radial contribution: the flat cone of angle \(2\pi n\), the scalar field without matrix fibre, the Wronskian-conserving jumps with \(\tau_j\neq0\) and \(\sigma_j\) real at the \(2n\) rays \(\chi_j=j\pi\), and the monodromy \(M(\mu)=(PJ_{2n-1})\cdots(PJ_0)\) of the per-ray class. Write \(T=\prod_j\tau_j\) and \(\ell=\pi\). When every \(\sigma_j\) vanishes the arc transfer at the apex is the shear \(P(0)\) with entries \(1,\ell,0,1\) and each jump matrix is \(\operatorname{diag}(\tau_j,\tau_j^{-1})\), so \(M(0)\) is a product of upper-triangular matrices and is upper triangular, with diagonal \((T,T^{-1})\). Hence
\begin{equation}
  \operatorname{tr}M(0)=T+T^{-1},
\end{equation}
which, when every \(\tau_j\) is positive, is at least \(2\), with equality exactly when \(T=1\). The identity involves no \(\sigma_j\) and no ray ordering, so on this sub-class the trace at the apex is the single number \(T+T^{-1}\), and the scenario in which the certified roots carry no channel at the bottom of the spectrum because that trace falls below \(2\) is not available to them.
At \(n=1\) the trace condition is solved completely on this sub-class. For \(\tau_0,\tau_1>0\) the trace is
\begin{equation}
  \operatorname{tr}M(\mu)=\Bigl(T+T^{-1}\Bigr)\cos^2(\pi\mu)-\Bigl(\frac{\tau_0}{\tau_1}+\frac{\tau_1}{\tau_0}\Bigr)\sin^2(\pi\mu),
\end{equation}
whose second coefficient equals \((\tau_0^2+1)(\tau_1^2+1)/T\), so the trace decreases strictly on \([0,1/2]\), from \(2+(T-1)^2/T\) at \(\mu=0\) to \(-(\tau_0+\tau_1)^2/T\) at \(\mu=1/2\). There is exactly one certified root in \([0,1/2]\); it lies in the open zero cell exactly when \(T\neq1\), and it satisfies
\begin{equation}
  \cos(\pi\mu_1)=\frac{\tau_0+\tau_1}{\sqrt{(\tau_0^2+1)(\tau_1^2+1)}},
  \qquad
  \sin^2(\pi\mu_1)=\frac{(T-1)^2}{(\tau_0^2+1)(\tau_1^2+1)} .
\end{equation}
The zero-cell criterion of the preceding paragraph is therefore a theorem in both directions on this sub-class at \(n=1\), and the dilation sub-family \(\tau_{0,1}=1\pm d\) lies in it.
The criterion does not extend beyond \(n=1\), even within that sub-class. For uniform data \(\tau_j=e^{\eta}\), \(\sigma_j=0\), the trace is \(2T_{2n}(\cosh\eta\,\cos(\pi\mu))\) with \(T_{2n}\) the Chebyshev polynomial of the first kind, so the certified roots solve \(\cosh\eta\,\cos(\pi\mu)=\cos(\pi k/n)\) and the smallest positive one satisfies
\begin{equation}
  \cos(\pi\mu_1)=\frac{1}{\cosh\eta},
\end{equation}
independently of \(n\), while \(T=e^{2n\eta}\) differs from \(1\) for every \(\eta\neq0\). The zero cell \((0,1/(2n))\) is occupied exactly when \(\cosh\eta\,\cos(\pi/(2n))<1\), so for every \(n\ge2\) an open interval of \(\eta\) has \(\operatorname{tr}M(0)>2\) with the zero cell empty. The threshold \(\eta^\ast(n)\) at which that equality holds satisfies \(\eta^\ast(n)=\pi/(2n)+\pi^3/(48n^3)+O(n^{-5})\), so \(T^\ast(n)=e^{2n\eta^\ast(n)}=e^{\pi}\bigl(1+\pi^3/(24n^2)+O(n^{-4})\bigr)\) approaches \(e^{\pi}\) as \(n\to\infty\); at every \(T>e^{\pi}\) the zero cell is therefore empty for all sufficiently large \(n\), although \(\operatorname{tr}M(0)=T+T^{-1}>2\). The seven-family agreement is therefore a measurement on a class and not a criterion: three of those seven are vanishing-jump members, and the counterexample is the constant-\(\tau\) vanishing-jump family, which those seven do not contain.
The recorded transmission data lie on the vanishing-jump sub-class with \(T=1\): the scalar gluing has \(\tau_j=1\) and the connection-sector data \((\tau,\sigma)=(\lambda,0)\) have \(\tau_j=\lambda\) with \(2n\) even, so \(T=\lambda^{2n}=1\) on every eigencomponent. On every such datum \(\operatorname{tr}M(0)=2\) and \(M(0)\) is a non-trivial shear, so the root at the bottom of the spectrum is \(\mu=0\) itself with \(d=1\), the open zero cell is empty, and the uniform-cone channel that the per-ray obstruction identifies as missing is present.
These statements are for the flat cone of angle \(2\pi n\), the scalar transmission data with the recorded gluings, and the monodromy of the per-ray class. They prove the apex trace identity, the complete \(n=1\) solution, the counterexample interval and the position of the recorded transmission data; they compute no area response, they evaluate the heat-trace constant on no counterexample data set, they supply no clause of the stationarity or of the map, and they add no closure to the missing step of Problem~B, which remains open.
```

The payload introduces **no new `\label`**, **no `\ref`**, **no `\cite`**, and no new macro beyond
those already used in the surrounding paragraphs (`\paragraph`, `\operatorname`, `\cosh`,
`\cosh\eta`, `\arccosh` is **not** used, `\bigl/\bigr`, `\prod_j`, `\neq`, `\ge`, `\to`,
`\infty`, `\ast`, `\cdots`, `\mathbb` is not used). The only cross-reference is the prose
"Problem~B", which resolves through the existing `sec:status-B` section title and is used the same
way by the item-241 and item-242 payloads.

---

## Verification scripts

All under `proposals/243-b-zero-cell-occupation-generic/`. Run each from that directory with
`python -I <script>` (interpreter-isolated; no local `json.py`-style shadowing risk).

| Script | What it checks | Recorded output |
|---|---|---|
| `verify243_r1_symbolic.py` | sympy, exact: V1 `tr M(0) = T + 1/T` at n=1,2,3 plus `M(0)_{10}=0`, `det=1`; V2 the n=1 closed form; V3a-d the root identities incl. `c^2-1 = -(t_0t_1-1)^2/((t_0^2+1)(t_1^2+1))`; V4a-e consistency with the item-242 payload (trace, `T=1-d^2`, `sin^2(pi mu)=d^4/(4+d^4)`, `cos^2(pi mu)=4d^2/(4+d^4)`); V5 teeth (`sigma != 0` residual); V6 the `sigma != 0` uniform trace `2T_{2n}((2+sigma ell)/2)`; **V7** the uniform-family trace `tr M(mu) = 2T_{2n}(cosh eta cos(pi mu))` exact at n=1..4 with `det M = 1` and `tr(PJ) = 2 cosh eta cos(pi mu)`; **V8** the root set of `T_{2n}(x)-1` exact at n=1..4; **V9** teeth (`sigma != 0` breaks V7) | `verify243_r1_symbolic_output.txt` - **41 PASS, 0 FAIL** |
| `verify243_r1.py` | numpy numeric: W1/W1b Theorem A on 24 random `sigma=0` sets, n=1..8; W2a-f Theorem B (closed form, monotonicity, unique root, both root formulas, cell membership); W3a-c Theorem C (root formula over 48 sets, cell condition 48/48, `T != 1`); W4 the recorded scalar datum; W5 the connection sector on every eigencomponent incl. `lambda=-1`; W6 teeth; W7 teeth (counterexample interval non-empty at n=2,3,4,8) | `verify243_r1_output.txt` - **15 PASS, 0 FAIL** |
| `explore243_d.py` | the n-independent threshold: D0 (n=1 has no threshold, and the naive `arccosh(sec(pi/2))` is a floating-point artifact); D1a-c monotonicity and the limit `pi`; D2a-b the empty-cell region and strict boundary; D3a-d the symbolic series `arccosh(sec a) = a + a^3/6 + a^5/24 + O(a^6)` and 50-digit convergence | `explore243_d_output.txt` - **0 FAIL** |
| `explore243_b.py` | B1 Theorem A random sets; B2 the uniform family table (the counterexample); B3 random `sigma=0` at n=2,3; B4 the NAMCG datum (the scan finds no positive root because the root is at `mu=0` - informative, not a bug) | `explore243_b_output.txt` |
| `explore243_a.py` | the unvectorised first pass; superseded by `explore243_b.py`. Its A2 matched the n=1 closed form to 8 decimals (the three `nan` rows are exactly `T=1`). Kept for provenance | `explore243_a_output.txt` |
| `explore243_c.py` | C1 the NAMCG datum (`tr M(0)=2`, `M(0)=[[1,2 pi n],[0,1]]`); C2 `C_ray` on data either side of the derived threshold - **truncation-limited at `m=40n`, recorded and not used for any claim** | `explore243_c_output.txt` |
| `gen243_r1.py` | fail-closed payload generator: G1 byte invariants; G2 `payload_kit` guards; G3 six project regression guards; G4 escape survival; G5 splice accounting | `gen243_r1_output.txt` |
| `cert243_r1.py` | out-of-repo compile certificate | `cert243_r1_output.txt` |

### Reproduction pack

```
cd proposals/243-b-zero-cell-occupation-generic

python -I verify243_r1_symbolic.py     # expect: "SUMMARY: 41 PASS, 0 FAIL"
                                       #   invariant: V1 residual exactly 0 at n=1,2,3
                                       #   invariant: V4d sin^2 = d**4/(d**4 + 4)
                                       #   invariant: V4e cos^2 = 4*d**2/(d**4 + 4)
                                       #   invariant: V7 residual exactly 0 at n=1,2,3,4
                                       #   invariant: V8 got 2n roots at n=1..4
                                       #   invariant: V5 and V9 residuals != 0 (teeth)
python -I verify243_r1.py              # expect: "SUMMARY: 15 PASS, 0 FAIL"
                                       #   invariant: W1 worst deviation < 1e-11
                                       #   invariant: W4 tr M(0) = 2, off-diagonal 2*pi*n
                                       #   invariant: W7 n=2,3,4,8 at eta=1.2 cell EMPTY
                                       #   invariant: W6 worst deviation > 1 (teeth)
python -I explore243_d.py              # expect: "SUMMARY: 0 FAIL"
                                       #   invariant: D3b cubic coefficient 1/6
                                       #   invariant: D3d a^5 coefficient 1/24
                                       #   invariant: T*(4096) - e^pi < 1e-3
python -I gen243_r1.py                 # expect: "payload guards: CLEAN", 28 CTRL-FIRED
                                       #   (22 kit + 6 project), deltas {} in G4,
                                       #   POST sha1 1255742bbe74b80060ca8d8cc39ca50d09973d47
python -I cert243_r1.py                # expect: "CERT PASS"
                                       #   invariant: Overfull hbox total 0, max 0.000pt
                                       #   invariant: undefined citations/references 0
                                       #   invariant: 4/4 PDF-text probes
                                       #   writes ~1.4 GB of scratch OUTSIDE the repo and
                                       #   removes it; needs ~4 minutes
```

Right-margin scan (author directive 2026-11-26): `cert243_r1.py` compiles the spliced payload in an
out-of-repo copy and reports `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt` over 585 pages, with
an injected trailing-space control that fires (`git diff --check rc=2`). No Overfull `\hbox` above
2pt is added.

### Project regression guards (six, each with an injected positive control that fires)

`no-criterion-theorem-general` (the payload must not assert the criterion as a general theorem),
`no-cray-finiteness-generic` (must not assert `C_ray` finite on generic data),
`no-namcg-occupies-cell` (must not assert the NAMCG datum occupies the open cell),
`no-criterion-extends` (must not assert the criterion extends beyond n=1),
`no-quarantined-artifacts` (`628\.8|1\.25e13`), `no-status-label-change` (must not contain a
status/priority/completion label change). All six fire on injected text; `gen243_r1_output.txt`
lines 29-34.

---

## Decisions Taken

1. **Do not bundle avenue 2.** The dispatch forbade it and the mathematics agrees: avenue 2 is a
   proof target, this package supplies a refutation of one direction and a proof of both on a
   sub-class. The boundary is recorded in "Research and reasoning" and "Remaining open step" so
   the orchestrator can re-scope the rank-11 edge before dispatching it. Rejected: folding Theorem
   B/C into a joint package, which would have made the rank-11 edge's target ambiguous.
2. **State Theorem A for `tau_j != 0`, not `tau_j > 0`.** The recorded connection-sector datum has
   `lambda = -1` and appH L2352 records it as outside the `tau > 0` family; an identity scoped to
   `tau_j > 0` would not cover Theorem D's second half. The inequality is separately scoped to
   positive `tau_j`. Rejected: keeping the item-241 `tau_j > 0` hypothesis, which would have left
   the antiperiodic eigencomponent untreated.
3. **Add the `e^pi` threshold refinement to the payload.** It converts "for every `n>=2` an open
   interval of `eta` fails" (existential) into "at every `T > e^pi` the cell is empty for all
   sufficiently large `n`" (uniform in `n`), which forecloses the dismissal that the failure
   region is a thin sliver near the threshold. Cost: one extra sentence, one more generator and
   certificate run. Rejected: leaving it in the scripts only, where the gatekeeper would not meet
   it while reading the manuscript text.
4. **Do not claim monotonicity of `T*(n)`.** Strict decrease was verified numerically for
   `n = 2..4096` but is not proved; the payload states only the series limit and the approach to
   `e^pi`, both derived from the symbolic expansion. Rejected: writing "decreases strictly to
   `e^pi`", which would have been an unproved claim in manuscript text.
5. **Exclude `n = 1` from the threshold statements and say why.** `arccosh(sec(pi/2))` is infinite;
   a naive evaluation returns 38.025 from `sec(pi/2) = 1.6e16` in double precision. The script
   prints this artifact explicitly (D0) rather than hiding it.
6. **Abandon avenue 4 (`C_ray`) in this round.** The `explore243_c.py` rows are truncation-limited
   at `m = 40n`. Recording them as data would have been a fit presented as a derivation. They are
   kept in the output file with the limitation stated, and no claim rests on them.
7. **Propose no edit to appH L2482 or L2500.** Both are scoped correctly in context; the minimal
   -insertion rule and the fact that neither is this package's target outweigh the ambiguity noted
   below. Rejected: a narrowing edit to L2482 bundled into this package.
8. **Report the frontier F7 wording as a record only.** `reports/graph/frontier.yaml` is outside my
   write scope and the correction is already carried at L17 (`correction_1over_sqrt_mu_post242`),
   L30 and L36. No file there was touched.
9. **No new citation, no bibliography change.** Nothing external is relied on, so `citecheck.py`
   was not run; this is stated explicitly rather than left as an apparent omission.

---

## Milestone assessment

**Routine. No milestone trigger applies.** Checked against `MILESTONE.md` L8-22:

1. *Derives an important remaining step for B* - **no.** T1 (stationarity), T2 (area contribution)
   and T3 (scaffold-to-emergent map) are untouched; the package computes no area response.
2. *A new no-go ruling out a class of routes the manuscript currently keeps open* - **no, and this
   is the one borderline call, stated explicitly.** Theorem C refutes the zero-cell criterion's
   sufficient direction in general, but the manuscript does not keep that route open: appH L2500
   already scopes the criterion to "the seven data sets checked", and review-242-r2 L58 already
   records it as "**not a theorem**". The refutation bounds a *frontier* target's hypothesis, not
   a manuscript-open route. I therefore do not claim trigger 2, and I recommend `no_gos_summary`
   stays at 56. The gatekeeper may disagree; the reason for my assessment is the scoping already
   in the integrated text.
3. *An already merged or accepted claim is wrong* - **no.** appH L2500 is correctly scoped and is
   not contradicted. One self-caught error in my own draft payload (an early version claimed the
   seven families contained no vanishing-jump member; `verify242_r1.py` V7 L288-294 shows three
   of the seven are) was corrected before submission and never reached manuscript text.
4. *A status, priority or completion-classification change* - **no.** None proposed.
5. *A structural change to the NAMCG core or a scope change making a critical-path dependency
   optional* - **no.**

---

## Status-label recommendation

**None.** The critical-path list re-derived from the current sources is unchanged:
`chapters/ch17-agenda.tex` L650-669 orders D1, C, F, N, B, G within the full-GR / matrix-derived
scope, and L671-676 removes A and E from the sequence while gating B's DERIVED status on Problem A.
Problem B's ledger label at appH L2203-2205 reads "Status: OPEN. Priority: CRITICAL PATH.
Completion: PROGRAMME CONDITIONAL." and no work in this package warrants a change: the original
target (derive `delta S_D = 0`, the area contribution and its relation to the emergent metric, and
the scaffold-to-emergent map) is not derived, and the package delivers a bounded monodromy-level
result plus a bounded negative. No label edit is made in the LaTeX.

---

## Author decision needed

**None.** No label, scope, core-assumption or Chapter 17 change is proposed, and nothing here
requires an author choice. The two routing observations below are for the orchestrator and the
gatekeeper, not the author:

- the rank-11 sibling edge `B.nonblock-h2-zero-cell-criterion-proof` should be re-scoped before
  dispatch, because its stated target ("a proof of the zero-cell criterion, including the
  necessary direction") is not attainable in general (Theorem C refutes the sufficient direction);
- the matrix-fibre lift (H3) is the only relaxation of this package's hypothesis that is both
  positive-aimed and not upstream-gated, and it is a core extension, so if the orchestrator wants
  it pursued it belongs on the fundamentality route.

---

## Remaining open step

**For the original target (the frontier edge as posed):** nothing further can close it, because
both disjuncts are settled in the negative on the recorded data. The edge should be recorded as
`attempted-integrated` with the outcome "disjunct (A) false on every recorded NAMCG datum
(Theorems A and D); disjunct (B) resolved - the `mu = 0` channel is present with `d = 1`, no
replacement input needed; the empirical criterion's sufficient direction false in general
(Theorem C)". Its `closable_now` should stop reading "yes".

**For Problem B's missing step (what would actually close it):** derive from the microscopic
dynamics (i) `delta S_D = 0` for the allowed fixed-volume variations, (ii) the area contribution
and its relation to the emergent metric without presupposing that metric or the Chapter 5
fluctuation split, and (iii) the specified map from the auxiliary scaffold to the emergent metric
(appH L2225-2234). The nearest named missing ingredient is the apex radial contribution at the
sub-unit channel (appH L2489), ranked first above. And per ch17 L674-676, any B derivation that
still invokes `ass:dictionary` is DERIVED only after Problem A, which is author-parked.

**Exact remaining work inside this package's own scope (if the gatekeeper wants it extended):**
the necessary direction of the cell criterion at `n >= 2` on non-uniform `sigma = 0` data, which
on that class reduces to "`T = 1` implies the cell is empty" and is neither proved nor refuted
here. That is avenue 2's business and is deliberately not attempted.

---

## Special instructions for the gatekeeper

**Scope limits - what must not be asserted from this package.**

1. No area response, no heat-trace constant on any counterexample, no clause of stationarity, no
   map. The payload's own closer says so; do not let a summary upgrade it.
2. Theorem D and the resolution of disjunct (B) are **conditional on two manuscript records**:
   that the scalar gluing has `tau=1, sigma=0` (appH L2296) and that the connection-sector data
   are `(tau,sigma) = (lambda,0)` with `2n` even (appH L2349-2355). Those records were **not**
   re-derived here. If either record fails, Theorem D fails with it. The monodromy algebra after
   the records is exact.
3. Theorem C's counterexample is on the uniform vanishing-jump family. It does **not** refute the
   criterion on the seven families of `verify242_r1.py` V7, and it does not contradict appH L2500,
   which is already scoped to those seven. Do not read the payload as retracting L2500.
4. The `C_ray` rows in `explore243_c_output.txt` C2 carry **no** data. They are truncation-limited
   at `m = 40n`. If a claim appears to rest on them, it is unsupported.
5. `no_gos_summary` should stay at 56 (see the milestone assessment, trigger 2).

**What to re-check first-hand.**

- **Theorem A's triangularity argument**, in the frozen conventions of `verify242_r1.py` L26-30.
  In particular that `P(0) J_j` is upper triangular for `sigma = 0` and that the product order
  `(P J_{2n-1}) cdots (P J_0)` does not affect the diagonal.
- **Theorem B's monotonicity and the `c^2` solution.** V3d's identity
  `c^2 - 1 = -(t_0 t_1 - 1)^2/((t_0^2+1)(t_1^2+1))` is the load-bearing step for "both
  directions"; check the sign.
- **V4e.** This check initially failed with `c^2 = (A+2)/(A-B)` giving `(d^2-2)^2/(d^4+4)`; the
  correct form is `c^2 = (-2-B)/(A-B)` giving `4d^2/(4+d^4)`, matching appH L2500. Verify against
  the payload, not against my output file.
- **The Chebyshev power identity in Theorem C.** The load-bearing steps are `det(P(mu) J) = 1`,
  `tr(P(mu) J) = 2 cosh eta cos(pi mu)`, and `tr(A^m) = 2 T_m(tr A/2)` for `A in SL(2)`, plus
  `M = (P J)^{2n}` because all `2n` jump matrices are equal. V7 now checks the resulting formula
  exactly at `n = 1..4`, but the power identity itself is a standard `SL(2)` fact and is worth an
  independent look. Note the loop-count trap: an earlier run built `A^n` and failed at every `n`.
- **The payload's "three of those seven are vanishing-jump members".** Source:
  `proposals/242-b-apex-channel-completion/verify242_r1.py` L288-294 - families 1, 2, 3 have
  `sigma = [0,0]`, `[0,0]`, `[0]*4`; families 4-7 have nonzero `sigma`. And that none of the seven
  has constant `tau`.
- **The `lambda = -1` eigencomponent.** W5 checks it; the manual computation is
  `(P J_{-1})^2 = [[1, 2 ell],[0,1]]`, so `(P J_{-1})^{2n} = [[1, 2 pi n],[0,1]]`.
- **The `n = 1` threshold exclusion** (D0) and the double-precision artifact it documents.

**Two record-level observations, reported and not acted on.**

- `chapters/appH-microscopic-proofs.tex` L2482 reads "For uniform data this is the representation
  used above: the root `mu=0` has `d=1`, because `M(0)` is then a non-trivial shear, ...". Under
  the in-context reading (the uniform datum of the doubling gluing, `tau=1, sigma=0`) this is
  correct and is what Theorem D derives. Under the broader reading "any shift-invariant uniform
  data", it would be false for `sigma != 0`, where `tr M(0) = 2 T_{2n}((2+sigma ell)/2) != 2`
  generically (V6). I propose **no edit**: the in-context reading is the natural one, the sentence
  is not this package's target, and a narrowing edit would violate the minimal-insertion rule.
  Flagged so the gatekeeper can judge.
- `reports/graph/frontier.yaml` L4361, the consumed edge's `standing_caveat_F7`, still carries the
  parenthetical "(separation tightening ~1/sqrt(mu))" without an inline correction, while the
  post-242 adjudication records the separations as CONSTANT in mu. The corrections are carried at
  L17 (`correction_1over_sqrt_mu_post242`), L30 and L36 (`correction_note_post242`), and the minted
  target edge at L4388 carries the corrected wording as its caveat (3). This is a frontier-file
  wording matter outside my write scope; no file there was touched. The item-241 root-scan
  completeness caveat binds regardless, and this package carries its own completeness argument:
  every root claim here is either an exact closed form (Theorems B, C) or an exhaustive
  high-resolution scan on a class whose root structure is known in closed form.

**Re-pin discipline.** PRE was verified live twice this session
(`f0d6b98e7e0618f5b42179f0f29d88ea112405c5` / 1,379,493 B / 7,045 CRLF) and the anchor is unique
at line 2503. The integrator must recompute both at splice time.

---

## Artifact pins

Live-verified at the end of this round.

**Repository inputs (read-only, unchanged by this package):**

| File | sha1 | Bytes | CRLF |
|---|---|---|---|
| `chapters/appH-microscopic-proofs.tex` (PRE) | `f0d6b98e7e0618f5b42179f0f29d88ea112405c5` | 1,379,493 | 7,045 |
| `chapters/ch17-agenda.tex` | `76e2d8bfbb938631eae3295fa3caef30097e6e34` | 39,763 | 793 |
| `reports/graph/frontier.yaml` | `95b537c06e1296f20b7e8495d5d65e62e5bf6499` | 3,874,733 | - |
| `reports/sme-scout-20261219-0359.md` | `93fe3b1baf8e0e9b203036a6941c509bb3d416e9` | 48,952 | - |
| `scratch/digest.md` (compact pin, as dispatched) | `c8f7420761cedb2f70ef150e80af05b032653e50` | 28,324 | - |

**Package artifacts:**

| File | sha1 | Bytes | CRLF |
|---|---|---|---|
| `payload_243_r1.tex` (authored source, LF) | `bc4fad8e91af744373a20413b6c5c244bb1e12ed` | 4,652 | 0 |
| `payload_243_r1_canonical.tex` | `4722aaf70fefdab8fa213cf14bb4f9a97e550144` | 4,679 | 25 |
| `gen243_r1.py` | see folder listing | 8,116 | 0 |
| `gen243_r1_output.txt` | `550d92976607d3f3827f7885bd366efa2dca28a2` | 1,880 | 42 |
| `cert243_r1.py` | `ca6b2372ede188ec771443a46f58f407302aac96` | 2,873 | 0 |
| `cert243_r1_output.txt` | `bd662d560817f1a3534d64aee2a05644b0ccaad1` | 1,231 | 21 |
| `verify243_r1_symbolic.py` | `64aecb80891f811e6dabc405f085fe9098700e1a` | 10,042 | 0 |
| `verify243_r1_symbolic_output.txt` | `026353c274091aafd9919b4c3fefc09a0110bb8e` | 5,028 | 81 |
| `verify243_r1.py` | `ddd74574f255d14e9c81a7bf9fb292c87b5bcb7b` | 10,244 | 0 |
| `verify243_r1_output.txt` | `e88f9166b366f19879e9e8a89d0ba7738a4f41c8` | 4,857 | 65 |
| `explore243_a.py` / `_output.txt` | `4a754d26be049da6986ccffab7565e1a2c029348` / `b68460a558437a4497cd4e2a546f34fb32307b93` | 5,610 / 6,915 | 0 / 83 |
| `explore243_b.py` / `_output.txt` | `449e04ec32cff12a71f1162649a1d38b6c4522a2` / `e91c5b5461925c5d42e65ef57248fa72184243c7` | 7,344 / 5,815 | 0 / 66 |
| `explore243_c.py` / `_output.txt` | `14cd61745cd59b22a62fca1b1cb8546826fea11d` / `a7e9de22e3d42b132a965b9099b9b7b371f89515` | 7,202 / 3,868 | 0 / 46 |
| `JOURNAL.md` | `6de1b4f308956774f1a6d0cf2d2b265095b2f3b1` | 6,334 | 0 |
| `explore243_d.py` / `_output.txt` | `ac9be63345d6da60c924b90c86273274d67d821d` / `3fb0edf60c5e5815c6f1d5bc2459899beb89c6e8` | 8,704 / 7,324 | 0 / 105 |

**Predicted POST** (recompute live before splicing):
`1255742bbe74b80060ca8d8cc39ca50d09973d47` / 1,384,172 B / 7,070 CRLF; anchor moves line 2503 ->
line 2528; deltas `+4,679 B, +25 lines, 0 deletions`.

**Superseded pins** (earlier rounds of this same package, kept for the audit trail per the
pinned-file-supersession convention): canonical payload `211e446d79f69273c277e4bdcb67541916b929c7`
/ 4,235 B (r1 initial), `24389e7b55b076d3154fdc736e44a6110bb99c6a` / 4,616 B (after the `e^pi`
refinement), `22f508b0c2f55b79f62696e4b2e15caefd80d027` / 4,631 B (after the clarity edits), with
corresponding POST predictions `67982ed8...`/1,383,728, `aac23240...`/1,384,109 and
`1e6988c1...`/1,384,124. Each was re-generated and re-certified; only the last is proposed.
`verify243_r1_symbolic.py` was extended in the same round (V7/V8/V9) from
`9b0a3437a5b364c137261ad58a1201324e2956c1` / 6,990 B, 24 PASS; its output went from
`fc186cf2d3cda56706b22a8cc0f0e2398291261e` / 2,997 B to the pins above, 41 PASS.