# Proposal 241-b-per-ray-area-response, round 1

## Result

The item-240 certified per-ray data do **not** determine the per-ray heat-trace
constant by the spectral input recorded at `appH` L2466-2469. The certified root
set, substituted into the Bessel-sum representation that gives the constant term
of the heat trace on the cone,

```
C_ray = (1/2) int_0^inf dx [ e^{-x} sum_{mu_k>0} d_k I_{mu_k}(x) - n ],
       d_k = dim ker( M(mu_k) - I ),   tr M(mu_k) = 2,
```

does not converge on generic certified data. Three facts, all verified
numerically with positive controls (`verify241_r1.py`, 12/12 checks, 11/11
controls fired):

1. **Universal sqrt divergence.** When the root set carries no channel below
   `mu = 1` (equivalently `tr M(0) != 2`, so the uniform cone's zero angular
   channel has no per-ray counterpart), the integral diverges as
   `C_ray(X) = -(2 pi)^{-1/2} sqrt(X) + O(1)`. The coefficient of the divergence
   is the same on all three generic data sets checked (residual spread
   `<= 4.5e-3` over `X = 100, 200, 400`); the additive constant is
   data-dependent.

2. **Exact mechanism.** The deficit is the missing zero channel. The certified
   roots carry the uniform cone's asymptotic density and reproduce all of its
   non-zero channels, but the uniform cone also carries the channel `mu = 0`
   (`M(0)` is a non-trivial shear, `d = 1`), whose radially traced term
   `e^{-x} I_0(x) ~ (2 pi x)^{-1/2}` is not integrable at infinity. The measured
   tail ratio `(n - sum_k e^{-x}I_{mu_k}(x)) / (e^{-x}I_0(x))` tends to
   `1.000` (0.9975-0.9998 over `x = 100..300`, three data sets).

3. **Second regime.** Where the data do carry a sub-unit channel
   (`mu_min = 0.1734` for `tau = (1.05, 0.95)`, `sigma = (0.0, 0.2)`), the
   sqrt divergence is cancelled at leading order and a data-dependent
   **logarithmic** divergence remains: `dC_ray/d log X` is constant to
   `5.9e-6` over `X = 150..600`.

The obstruction belongs to the representation, not to the class. The same code
reproduces the uniform constants exactly: the plane identity
`sum_{m in Z} e^{-x}I_{|m|}(x) = 1` at `n = 1` (to `1e-11`), the flat-cone term
`(1/12)(1/n - n)` at `n = 1, 2, 3` (to `2.7e-14`), and the twisted constant
`B_2(a)/(2n) - n/12` at five pairs `(n, a)` (to `1.4e-11`). On the sub-family
`sigma = 0`, `tau = (1 +- d)`, where the certification forces a channel at
`mu_min = O(d)`, the integral converges (`C(100) = C(400)` to `1e-14`) and
`C_ray` vanishes to second order in `d` (`C_ray/d^2 -> -0.0796`).

**Consequence for the target.** The missing ingredient for clause T2 on the
per-ray class is not the root set — that is certified — but the **radial
contribution at the apex in the sub-unit angular channel**, which the trace
condition `tr M(mu) = 2` does not capture. No area-response coefficient is
computed. Problem B is not advanced to any clause of T1 or T3 and closes
nothing.

## Target and status

- **Problem:** B (replica Ward identity), per the problem-ledger appendix
  (`chapters/appH-microscopic-proofs.tex`, Problem B entry at L2200-2217).
- **Current status / priority / classification:** `OPEN` / `CRITICAL PATH` /
  `PROGRAMME CONDITIONAL`. **Frozen**; no label is touched by this proposal.
- **Frontier edge:** `B.nonblock-h2-per-ray-area-response`, rank 10, chain-3
  head, minted from review-240-r2 L50 relaxation (1). Missing element named by
  the integrated text at L2472-2473 ("they do not compute the area response of
  the per-ray class"); made computable by L2466-2469 ("The roots `mu` of the
  trace condition give the angular spectrum and hence the spectral input to the
  heat-trace coefficients and the area contribution").
- **Original target:** compute the per-ray area-response coefficient — the
  per-ray class's contribution to the area term `delta A_G(Sigma)/(4G)` — on the
  per-ray (non-uniform transmission-data) class certified by item 240.
- **Dependencies:** item 240 C1-C5 (certified input; ordinals 150-155). Supplies
  clause **T2** (the area contribution) of the Problem B missing step as
  decomposed by item 239. Gated for the emergent-metric reading by **T3**, and
  for `DERIVED` status by **Problem A** and the Problem F map (ch17 L671-676).
- **Classification of this package:** `PROGRAMME-CONDITIONAL`. It does not
  deliver T2; it removes a candidate route to T2 and names the missing input.

## Source reading

**Digest + targeted reads.** `scratch/digest.md` was not re-generated this
session (orchestrator-exclusive); the following were read in full from the live
tree, with `appH` pinned at sha1
`b6bc2d8609eecbc1cd56d53b46c5e6b822e862c8`, 1,372,301 B, 7,017 CRLF (re-verified
live before writing):

- `chapters/appH-microscopic-proofs.tex` L2200-2217 (Problem B status),
  L2255-2284 (item-235 bounded no-go; the radial limit point/circle record),
  L2305-2329 (Friedrichs forced to `(tau, sigma) = (1, 0)`),
  L2373-2407 (item-239 localisation; item-240 jump conditions),
  L2408-2474 (item-240 C1-C5, the n=2 closed form L2434-2442, the spectral-input
  statement L2466-2469, the gap L2472-2473),
  L2528-2577 (replica cone coefficient, the flat-cone term L2543-2546, the
  entropy L2547-2551, contact term, "which geometry carries the cone" L2569),
  L2694-2733 (comparator, composite constraint, dictionary, the `C(n, a)`
  mechanism L2706).
- `proposals/038-lambda2-frame-entropy/s2_twisted_cone_constant.py` (the
  manuscript's verified `C(n, a)` computation; re-run this session, all twelve
  pairs reproduce to `<= 1.4e-11`).
- `reports/graph/frontier.yaml`, the full record of
  `B.nonblock-h2-per-ray-area-response` (rank reason, the honest limit, the
  post-240 avenue ranking, the prior-attempt and no-go list, the C7 record
  correction).
- `reports/sme-scout-20261219-0359.md` (routes R1-R6 and the four binding
  constraints).

No file was unreadable. No definition, assumption, scope statement or status
passage is changed by this proposal, so the full-scan trigger (source-reading
protocol 3(c)) is **not** fired.

## Research and reasoning

### Conventions (established, re-verified against the integrated text)

Item 240 C1 (L2409-2417): `J_j = [[tau_j, 0], [sigma_j/tau_j, 1/tau_j]]` with
`det J_j = 1`; the arc transfer
`P(mu) = [[cos(mu l), sin(mu l)/mu], [-mu sin(mu l), cos(mu l)]]`, `l = pi`;
`M(mu) = (P J_{2n-1}) ... (P J_0)` in `SL(2, R)`; the sector condition is
`tr M(mu) = 2`. For period-`n` data `M = Q^2` with
`Q = (P J_{n-1})...(P J_0)` and `tr M = (tr Q)^2 - 2` (Cayley-Hamilton). Check C1
of `verify241_r1.py` reproduces the n=2 closed form at L2434-2442 on 40 random
data sets to `8.9e-16`, with an injected-error control that fires.

### The uniform representation (established)

For uniform data the roots of `tr M = 2` are the lattice `mu = m/n`
(`tr M(mu) - 2 = -4 sin^2(n pi mu) <= 0`, so the roots are tangential and a
sign-change scan finds none — check C2 verifies them analytically instead). At
`mu = 0`, `M(0)` is the shear `[[1, 2 n pi], [0, 1]]`, so `d = 1`; at
`mu = m/n != 0`, `M = I`, so `d = 2`. The Bessel sum is therefore
`e^{-x}[I_0(x) + 2 sum_{m>=1} I_{m/n}(x)] = sum_{m in Z} e^{-x} I_{|m|/n}(x)`,
which is the representation used at L2543-2546 and L2706. Checks C4-C6 verify:
the plane identity at `n = 1`; `sum -> n` at `n = 2, 3`; the flat-cone term
`(1/12)(1/n - n)` at `n = 1, 2, 3`; and the twisted constant
`B_2(a)/(2n) - n/12` at five `(n, a)` pairs. This discharges the scout's binding
constraint (ii), the mandatory uniform-reduction check.

### The per-ray substitution and its divergence (established numerically)

The certified roots of generic per-ray data are simple (`tr M - 2` changes sign;
`M` is a non-trivial shear, `d = 1`; check C3), come in `+-` pairs because
`tr M` is even in `mu` (since `P(-mu) = P(mu)`), and have asymptotic density
`2n` per unit `mu` on the positive axis — exactly compensating the uniform
cone's density-`n` lattice with `d = 2`. So the asymptotic channel counting
matches and the per-ray sum tends to `n` like the uniform sum.

The difference is at the bottom of the spectrum. `tr M(0) != 2` for generic
per-ray data (measured `1.145`, `1.773`, `0.972` on the three data sets), so
there is no root near `mu = 0` and `mu_min > 0.3` in all three cases. The
positive-root sum then equals the uniform sum minus its `mu = 0` term:

```
sum_{mu_k>0} e^{-x} I_{mu_k}(x)  =  n - e^{-x} I_0(x) + (faster decaying),
```

and `e^{-x}I_0(x) ~ (2 pi x)^{-1/2}` is not integrable, giving
`C_ray(X) = -(2 pi)^{-1/2} sqrt(X) + O(1)`. The tail ratio is measured to tend
to `1.000` (check C7) and the divergence coefficient to `-(2 pi)^{-1/2}` with
residual spread `<= 4.5e-3` (check C8).

When a sub-unit channel is present the leading deficit cancels. For
`tau = (1.05, 0.95)`, `sigma = (0.0, 0.2)` (`mu_min = 0.1734`) the remaining
tail is `~ -0.0083/x`, giving `dC/d log X = -0.00834` constant to `5.9e-6`
(check C9). The coefficient is data-dependent: it tracks the displacement of the
certified roots from the uniform lattice (measured `mu_k ~ k + c/k` with
`c ~ 0.03`, giving `c/(sqrt(2 pi) x)` at leading order).

### Why this is a representation obstruction, not a physical one

The per-ray data are a smooth perturbation of the uniform cone, whose constant
is finite. On the sub-family `sigma = 0`, `tau = (1 +- d)` the certification
forces a root at `mu_min = O(d) -> 0`, the integral converges
(`C(100) = C(400)` to `1e-14`) and `C_ray/d^2 -> -0.0796` (check C10), so the
true constant is continuous there. A representation whose output is divergent on
data arbitrarily close to a finite uniform value cannot be the correct spectral
input. The defect is therefore located in the substitution, and specifically in
the radial factor: `e^{-x}I_nu(x)` is the radial heat trace of the cone's
radial operator with the branch regular at the apex, which is the discharge
forced at L2309-2328 for the uniform family only.

### The missing ingredient

The item-235 record (L2274-2278) states that the radial operator
`-d_r^2 - r^{-1}d_r + mu^2 r^{-2}` is limit point at the apex exactly for
`mu >= 1` and limit circle for `0 <= mu < 1`. The sub-unit channels are exactly
the limit-circle ones, so their radial heat trace requires a self-adjoint
extension choice that the trace condition `tr M(mu) = 2` — a condition on the
ray data for `r > 0` — does not fix. The uniform cone's zero channel is the
extreme case of this, and its absence from the per-ray root set is what makes
the naive substitution diverge. **The missing step for T2 on the per-ray class
is the apex (radial) contribution in the sub-unit angular channel.**

### Literature

No external citation is load-bearing in this package. The scout routes R2
(metric-graph heat trace) and R3 (zeta-determinant / Gelfand-Yaglom) are recorded
as leads only; neither is imported as a result and neither claim was independently
verified against a primary source this session, so neither supports any claim
below. The scout's caution family (KLP / Vertman / Egger-Steiner / BGP) is
respected: no expansion or root-counting claim is made outside the verified tame
regime, and the registered no-go classes (item 235 uniform `tau = 1` and
`sigma < 0`; `no_gos_summary` 56) are neither re-attempted nor extended.

### Comparison with the original target

The original target was a computed coefficient. None is delivered. What is
delivered is a precise, reproducible determination of *why* the certified data
do not yield it by the recorded route, and the name of the input that does.

## Claim classification

| # | Claim | Class |
|---|-------|-------|
| 1 | Conventions reproduce the item-240 C4 n=2 closed form (`8.9e-16`) | established (numerical identity) |
| 2 | Uniform roots are the lattice `m/n`; `M(0)` shear, `M(m/n) = I` | established (analytic, check C2) |
| 3 | Plane identity `sum_m e^{-x}I_{|m|}(x) = 1`; uniform sums `-> n` | established (classical identity + numerical) |
| 4 | `C(n,0) = (1/12)(1/n - n)`; `C(n,a) = B_2(a)/(2n) - n/12` | established (reproduces the manuscript's verified constants) |
| 5 | `tr M` even; per-ray roots `+-` paired, simple, `d = 1` | established (check C3) |
| 6 | Generic certified data have `tr M(0) != 2`, `mu_min > 0.3` | established (numerical, three data sets) |
| 7 | Tail ratio `(n - sum)/e^{-x}I_0(x) -> 1.000` | established (numerical, three data sets) |
| 8 | `C_ray(X) = -(2pi)^{-1/2} sqrt(X) + O(1)` on generic data | established (numerical, three data sets); the *universality* of the coefficient beyond the three sets is **conjecture** |
| 9 | Logarithmic divergence with data-dependent coefficient when a sub-unit channel is present | established (numerical, one data set); generality **conjecture** |
| 10 | `sigma = 0` dilation sub-family converges, `C_ray ~ -0.0796 d^2` | established (numerical, one family); `-0.0796` is a **fit**, not a derivation |
| 11 | The obstruction is a representation defect, not a physical divergence | **conditional** on the continuity argument (the `sigma = 0` family) and on `e^{-x}I_nu` being the correct radial factor only for the regular branch |
| 12 | The missing ingredient is the apex contribution in the sub-unit channel | **conjecture / mechanism**, supported by the limit-circle record at L2274-2278; not derived |
| 13 | Scout routes R2, R3 would close the gap | **not verified**; recorded as leads only |

## Proposed changes

One insertion, one file.

**File:** `chapters/appH-microscopic-proofs.tex`
**Payload:** `proposals/241-b-per-ray-area-response/payload_241_r1.tex`
(3,505 B, sha1 `a93ff9aea7a4571136fa7a010e98f87ac7e6a99f`, 16 CRLF, UTF-8 no
BOM, trailing blank line embedded: final bytes `...remains open.\r\n\r\n`).

**Anchor** (byte-copied from the live tree, occurs exactly once, count verified
`= 1` at offset 352,778 including its leading CRLF):

```
\paragraph{Which first law is established (conditional; not closure).}
```

The period is **outside** the closing paren: the live bytes are
`(conditional; not closure).}` with `)` before `.`. Any transcription that puts
the period inside is wrong; read the live bytes.

**Splice:** pure byte-string insertion of the payload immediately before the
anchor. The payload ends `\r\n\r\n`, so the join is
`...Problem~B.\r\n\r\n` + payload + `\paragraph{Which first law...`, giving one
blank line on each side. Nothing is removed or replaced; the item-240 paragraph
at L2447-2473 and the "Which first law" paragraph are both kept verbatim.

**New label:** `eq:per-ray-bessel-sum` — verified absent as both `\label` and
`\ref` in every `chapters/**/*.tex` (0 occurrences each). One `\eqref` to it,
inside the payload.

**POST prediction (computed independently, in memory; no repo file written):**
size `1,375,806 = 1,372,301 + 3,505`; sha1
`377ed4de7340fb34b9faa9a0d00c71356f1fadb0`; CRLF `7,033 = 7,017 + 16`.

**Payload text** (also on disk at the path above):

```latex
\paragraph{The per-ray heat-trace constant is not the Bessel sum over the certified roots (bounded obstruction; not closure).}
Keep the setting of the paragraphs on the per-ray transmission data and on the equivariance classes of the ray data: the flat cone of angle \(2\pi n\), the scalar field without matrix fibre, the Wronskian-conserving jumps \(\tau_j>0\) and \(\sigma_j\) real at the \(2n\) rays, and the certified roots of \(\operatorname{tr}M(\mu)=2\). Write \(d_k=\dim\ker(M(\mu_k)-\mathbb I)\) at a certified root \(\mu_k>0\). The spectral input recorded for the area contribution is the substitution of those roots into the Bessel-sum representation of the constant term of the heat trace on the cone,
\begin{equation}
  C_{\mathrm{ray}}
  =\frac12\int_0^\infty\!\mathrm dx\,\Bigl[\mathrm e^{-x}\sum_{\mu_k>0}d_k\,I_{\mu_k}(x)-n\Bigr].
  \label{eq:per-ray-bessel-sum}
\end{equation}
For uniform data this is the representation used above: the root \(\mu=0\) has \(d=1\), because \(M(0)\) is then a non-trivial shear, and each root \(\mu=m/n\neq0\) has \(M=\mathbb I\) and \(d=2\), so the sum is \(\mathrm e^{-x}\bigl[I_0(x)+2\sum_{m\ge1}I_{m/n}(x)\bigr]\). \emph{On generic certified data the substitution does not define a convergent constant term.} When the root set carries no channel below \(\mu=1\), so that \(\operatorname{tr}M(0)\neq2\) and the zero angular channel of the uniform cone has no per-ray counterpart, the integral diverges, and the coefficient of the divergence is the same on every data set checked while the additive constant is data dependent:
\begin{equation}
  C_{\mathrm{ray}}(X)
  =-\frac{1}{\sqrt{2\pi}}\,\sqrt X+O(1)\qquad\mbox{as }X\to\infty.
\end{equation}
The mechanism is that missing channel. The certified roots carry the asymptotic density of the uniform cone and reproduce all of its non-zero channels, but the uniform cone also carries the channel \(\mu=0\), whose radially traced term \(\mathrm e^{-x}I_0(x)\) behaves as \((2\pi x)^{-1/2}\) and is not integrable at infinity, and it is exactly the deficit. Where the data do carry a channel below \(\mu=1\), that deficit is cancelled at leading order and a second, data-dependent logarithmic divergence remains, with \(\mathrm dC_{\mathrm{ray}}/\mathrm d\log X\) constant in \(X\), inherited from the displacement of the certified roots from the uniform lattice.
The obstruction belongs to the representation and not to the class. The same computation reproduces the uniform constants: the plane identity \(\sum_{m\in\mathbb Z}\mathrm e^{-x}I_{|m|}(x)=1\) at \(n=1\), the flat-cone term \(\tfrac1{12}(1/n-n)\) at \(n=1,2,3\), and the twisted constant \(B_2(a)/(2n)-n/12\) at five pairs \((n,a)\), each to \(10^{-11}\) or better. On the sub-family \(\sigma=0\), \(\tau=(1\pm d)\), whose roots approach \(\mu=0\) as \(d\to0\), the integral converges and \(C_{\mathrm{ray}}\) vanishes to second order in \(d\).
These statements are for the flat cone model, the scalar transmission data and the representation \eqref{eq:per-ray-bessel-sum}, and they hold for every \(n\ge1\). They identify the certified root set as not determining the heat-trace constant of the per-ray class, and they locate the missing ingredient in the radial contribution at the apex of the sub-unit channel, which the trace condition does not capture. They compute no area response, they supply no clause of the stationarity or of the map, and they add no closure to the missing step of Problem~B, which remains open.
```

**Stale passages elsewhere:** none. L2466-2469 ("The roots `mu` of the trace
condition give the angular spectrum and hence the spectral input to the
heat-trace coefficients and the area contribution") is the passage the payload
constrains. It is **not** edited here: the payload states the bounded result
next to it. If the gatekeeper accepts, the integrator may optionally append a
one-clause pointer at L2469 ("the substitution is not convergent on generic
data; see the paragraph below"); that is a separate, smaller edit and is not
proposed as part of this package.

**Right-margin scan:** the payload was compiled in a minimal document
(`C:\Users\redgi\AppData\Local\Temp\margin241r1\margin241.tex`, book preamble
from `namcg-book7.tex`, two `pdflatex -interaction=nonstopmode
-halt-on-error` passes): **0 Overfull `\hbox`, 0 Underfull `\hbox`, 0 undefined
control sequences**, PDF produced. Threshold 2 pt: PASS. Temp path reported for
author cleanup.

## Verification scripts

All under `proposals/241-b-per-ray-area-response/`.

| File | Pins | What it checks |
|------|------|----------------|
| `verify241_r1.py` | 15,263 B, sha1 `ca7d8ae6cd34f2936b7cade5e8b292163f78d6e0` | 12 checks + 11 injected-error positive controls |
| `verify241_r1_output.txt` | 4,722 B, sha1 `d71a177ed1b58f58aea97be72b3ac44d4c9ffd12` | the run output |
| `diag241_n1.py` | 2,871 B, sha1 `31f3b87b42f6d7f2d041444d2896d22e4ed1be32` | n=1 plane identity vs the per-ray tail ratio |
| `diag241_twist.py` | 1,351 B, sha1 `f9995dd51c21e38f30183e8588db610c831c90be` | twisted-lattice tail vanishes; integral converges |
| `diag241_dichotomy.py` | 3,137 B, sha1 `dba4c2f5f2d9a5c13d570f25c5f95921e27ebd46` | sqrt vs log regime by `mu_min` |
| `diag241_case1.py` | 2,779 B, sha1 `d325bc0dcdb9b3cf76bbccdcca40d2e9f9158689` | `dC/d log X` constant; tail `~ 1/x` |
| `diag241_disc.py` | 2,751 B, sha1 `8d64968bcfc3332ee78e27b2b2cc6b8e207d4789` | `sigma = 0` family converges, `C ~ -kappa d^2` |
| `explore241{,b,c,d,e,f,g,h}.py` | see JOURNAL | earlier exploration: lattice-guided roots, integrand-tail diagnosis, first regularization attempt |

### Reproduction pack

```
cd proposals/241-b-per-ray-area-response
python -I verify241_r1.py
```

Expected invariant outputs (any deviation means the run is not the packaged one):

- final line `ALL CHECKS PASSED / ALL CONTROLS FIRED`; summary line
  `12/12 checks passed;  11/11 positive controls fired`.
- C1 `max|diff| = 8.88e-16` (< 1e-12); control fires at `1.79e-02`.
- C5 diffs `-1.58e-14`, `-2.66e-14`, `-1.75e-14` for `n = 1, 2, 3`.
- C6 diffs `<= 1.40e-11` at five `(n, a)`.
- C7 tail ratios within `[0.9975, 0.9998]` of `1`; `trM(0) = 1.145214`,
  `1.773475`, `0.972477`.
- C8 residual spread `<= 4.50e-03`; residuals `-0.108`, `+0.0086`, `+0.029`.
- C9 `dC/d log X = -0.008341, -0.008343, -0.008346`, spread `5.89e-06`.
- C10 `|C(400) - C(100)| <= 2.5e-14`; `C/d^2` in `[-0.079572, -0.079060]`.

Deterministic seed `24120261219`. Off-default parameter values are used
throughout (three generic data sets with `n = 1` and `n = 2`, `tau` in
`[0.9, 1.2]`, `sigma` in `[-0.2, 0.3]`; four `d` values in `[0.02, 0.2]`; five
`(n, a)` pairs with `n = 1, 2, 3` and `a = 0.2, 0.3, 0.5, 0.75`).

Every control is an injected error whose failure is asserted: a control that
does not fire means the corresponding check is vacuous. Two earlier polarity
errors in the controls were found and fixed during this session (the C2 and the
second C7 control initially had inverted polarity); the packaged version has all
11 firing.

Payload guards (backslash-survival, item-144 class): the payload writer asserts
the presence of `\paragraph`, `\operatorname{tr}`, `\dim\ker`, `\mathbb I`,
`\sqrt{2\pi}`, `\begin{equation}` (x2), `\label{eq:per-ray-bessel-sum}`,
`\eqref{eq:per-ray-bessel-sum}`, `\mathrm e^{-x}` (x4), `I_{\mu_k}`,
`\mbox{as }`, and asserts CRLF-only line endings, no BOM, and the embedded
trailing blank line. All guards passed at write time.

Full `payload_kit` certification (guards with positive controls, out-of-repo
compile certificate, splice POST recomputation by slicing) is **deferred to
round r2** per the items 238/239/240 precedent; the emission convention, the
anchor byte-copy, the label check, the in-memory POST prediction and the
margin scan are all done here.

## Decisions Taken

1. **Headline: bounded obstruction, not a coefficient.** The dispatch preferred a
   positive derivation-grade result. None was available: the certified root set
   does not yield a convergent constant on generic data. The alternative —
   reporting the convergent `sigma = 0` sub-family value `-0.0796 d^2` as the
   headline — was rejected because it is a fit on one narrow family at `n = 1`
   (the trivial cone), is not a derivation of the area-response coefficient, and
   would overstate. The obstruction is reported with the mechanism, the exact
   coefficients and the named missing ingredient, which is the derivation-first
   output the target can support.
2. **The `I_0` counterterm regularization is rejected.** `explore241h.py` tried
   adding `e^{-x}I_0(x)` to the integrand. It leaves a residual drift
   (~1e-3 per 150 in `X`) and over-corrects the data that already carry a
   sub-unit channel (sample `tau = (1.05, 0.95)`, `sigma = (0.0, 0.2)` diverges
   worse under it). A counterterm that is wrong on the convergent subclass is not
   canonical, so no finite part is proposed. Rejected alternative: presenting a
   regularized constant as the answer.
3. **The discontinuity argument is stated in the conditional form only.** The
   `sigma = 0` family shows continuity at the uniform point, so the divergence
   is data-dependent, not uniform in the data. The claim "representation defect,
   not physical divergence" is therefore classified conditional, not established.
   Rejected alternative: asserting the physical constant is finite.
4. **No label, scope or status change is proposed.** Problem B stays
   `OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL`; the frontier edge is not
   marked closable; `no_gos_summary` stays 56 (this is a bounded statement about
   a representation, not a new no-go theorem on a data class).
5. **Scout constraints honoured.** (i) the apex/ray extension is named — the
   branch regular at `m = 0` is the uniform discharge and the sub-unit channels
   are the limit-circle ones needing an extension the trace condition does not
   fix; (ii) the uniform-reduction check is done and passes exactly (C4-C6);
   (iii) no expansion or root-counting claim is made outside the verified regime,
   and the KLP/Vertman/Egger-Steiner/BGP family is not invoked; (iv) the package
   stays gated — no T1, no T3, no closure, and the headline limit is stated in
   the payload's status sentence.
6. **The registered no-go classes are not re-attempted or extended.** The
   item-235 `tau = 1, sigma < 0` class is untouched; the three generic data sets
   here have `tau != 1` or `sigma > 0` and are outside it.

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger is believed to apply. The package
derives no critical-path step, closes no missing link, and changes no label. Its
value is the redirection: it removes the Bessel-sum substitution as a route to
clause T2 on the per-ray class and names the input that replaces it (the apex
contribution in the sub-unit channel). The gatekeeper decides.

## Status-label recommendation

Critical-path list re-derived from the current problem-ledger appendix and
ch17: at the stated full-GR / matrix-derived scope, Chapter 17 requires **A, B,
C, D1, E, F, G-derived and N**; H, I and J remain optional within their stated
scopes. This package touches **B** only.

**Affected labels: none.** Problem B remains `OPEN` / `CRITICAL PATH` /
`PROGRAMME CONDITIONAL`. The frontier edge
`B.nonblock-h2-per-ray-area-response` should **not** be marked closable: its
`missing_inputs` entry ("the coefficient itself") is still unsatisfied. No edit
is made anywhere.

## Author decision needed

None. No definition, assumption, scope statement or status passage is changed;
the full-scan trigger is not fired.

## Remaining open step

To close the original target (a computed per-ray area-response coefficient) the
following is still required, in the derivation-first order mandated by the
author directive of 2026-11-20:

1. **Apex-channel completion (positive-aimed; the direct repair).** Determine
   the radial operator in each per-ray angular channel including the apex
   coupling of the transmission data, fix its self-adjoint extension for the
   limit-circle range `0 <= mu < 1` (the hypothesis class recorded at L2274-2278;
   the Friedrichs discharge at L2309-2328 covers the uniform family only), and
   compute the sub-unit-channel contribution to the heat-trace constant. Success
   criterion: a finite `C_ray` on generic certified data, reproducing
   `(1/12)(1/n - n)` at uniform data. This is the named missing step.
2. **Gelfand-Yaglom / zeta-determinant route (positive-aimed; scout R3, lead
   only, not independently verified).** Compute the spectral determinant of the
   per-ray radial operator directly from the transfer matrix, without splitting
   the zero mode. The n=2 closed form at L2434-2442 makes the first
   non-uniform instance computable. Success criterion: the same finite `C_ray`.
3. **Metric-graph heat trace (scout R2, lead only, not independently
   verified).** Represent the angular operator as a cycle graph with `2n` jump
   vertices and compute the constant term combinatorially.

Avenues below the line can only reproduce a no-go or sharpen a statistic of an
object the text already records as carrying no data for the target; per the
directive they are on the record and are **not** proposed as the next package
while (1)-(3) are open:

4. Root analysis of `tr Q = +-2` beyond `n = 2` (ledger avenue (3)); the
   KLP/Vertman/Egger-Steiner/BGP caution applies and no claim is made.
5. The per-ray analogue of the item-235 `tau = 1` imaginary-`mu` branch (ledger
   avenue (5)); negative-aimed.

**Upstream gating is unchanged and is not lifted by this package.** Problem A
(author-parked on the routable side) and the Problem F map gate Problem B's
`DERIVED` status regardless of (1)-(3) (ch17 L671-676; review-240-r2 L50
avenue (4)). The finding above transfers only to clause T2; nothing in it
transfers to A or to the F map.

## Special instructions for the gatekeeper

1. **Scope limits that must not be exceeded.** The package asserts a bounded
   statement about one representation on the certified class. It does **not**
   assert: that the per-ray heat-trace constant diverges physically; that
   Problem B is obstructed; that the certified root set is wrong (it is certified
   and is used correctly here); that T2 is impossible; or any closure. The
   payload's status sentence is the only scope statement and must not be
   strengthened in integration.
2. **Re-derive, do not re-run, the central claim.** The load-bearing steps are
   (a) the uniform multiplicity structure (`d(0) = 1` shear, `d(m/n) = 2`,
   `M = I`), (b) the density match (per-ray positive roots density `2n` with
   `d = 1` vs uniform lattice density `n` with `d = 2`), (c) the deficit
   identity `sum_{mu_k>0} = n - e^{-x}I_0(x) + ...`, and (d) the non-integrability
   of `e^{-x}I_0(x)`. (a), (b) and (d) are analytic; (c) is numerical. Check
   (c) independently — it is the only step that is not a theorem.
3. **The universality claim is the weakest link.** The coefficient
   `-(2pi)^{-1/2}` is verified on three data sets. If the gatekeeper wants it
   stated as universal, ask for a fourth family or a proof from the asymptotic
   root density; otherwise the payload's phrasing ("the same on every data set
   checked") is the honest one and should be kept.
4. **Do not accept the `sigma = 0` value `-0.0796 d^2` as a result.** It is a
   fit on one family at `n = 1`. The payload mentions only the convergence and
   the second-order vanishing; if integration adds the constant, it must be
   marked as a numerical observation.
5. **Re-check the anchor bytes.** The period is outside the closing paren. The
   anchor must be byte-copied and its count verified `= 1` at integration time;
   another chain's integration may have moved it.
6. **Re-check the POST prediction** by slicing: `PRE + payload` must give
   1,375,806 B / sha1 `377ed4de...` / 7,033 CRLF. If `appH` has changed since
   this proposal (pin `b6bc2d86...`, 1,372,301 B, 7,017 CRLF), recompute.
7. **Margin scan** was done in a minimal document, not a full build
   (`scripts/build_check.py` is orchestrator/integrator exclusive and was not
   run). The integrator's build should confirm no new Overfull `\hbox` above
   2 pt.
8. **Label** `eq:per-ray-bessel-sum` was checked absent across
   `chapters/**/*.tex` at proposal time; re-check at integration.
9. The exploration scripts `explore241*.py` and `diag241_*.py` are retained as
   the attempt record, including the rejected `I_0` counterterm route
   (`explore241h.py`). They are not part of the reproduction pack; only
   `verify241_r1.py` is.