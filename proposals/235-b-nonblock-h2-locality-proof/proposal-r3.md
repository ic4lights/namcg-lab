# Proposal 235-b-nonblock-h2-locality-proof, round 3

## Result

**A complete spectral and radial classification of the interface-deformed replica-cone
angular operator, in the model class named by the item-232 review as avenue 1.** This is a
*model-level* partial datum. It does **not** derive Assumption L, does **not** prove the
polyhomogeneous expansion for slice-jumping coefficients, and does **not** name the
self-adjoint extension that NAMCG's doubling gluing actually produces.

Established in this package (all checked by two scripts, 41/41 and 47/47):

1. **Symmetry.** The uniform transmission family at the `2n` rays is symmetric for
   the `L^2(dχ)` pairing: the Wronskian is conserved across a ray, exactly (residual 0).
2. **The branch equations.** With `ℓ = π` the arc length between consecutive rays,
   `T(μ) = (τ+1/τ)cos(μℓ) + (σ/(τμ))sin(μℓ)` and
   `spec(L_J) = { μ² : T(μ) = 2cos(πk/n), k = 0,…,2n−1 }`. Equivalent to the monodromy
   form `T_{2n}(T(μ)/2) = 1` via `tr(A^m) = 2T_m(tr A/2)` on `SL(2)`.
3. **Independent confirmation.** A `P1` finite element solve of the quadratic form
   reproduces the branch-equation roots to `2.9e-4` (worst case `2.817e-04`)
   at `n=2`, `σ = 2, 6, 12`.
4. **A two-regime dichotomy.** For `τ = 1` every integer `m ≥ 1` stays a branch root for
   *every* `σ` (the mode `sin(mχ)` vanishes at every ray, so it satisfies the transmission
   conditions for all `σ`); for `τ ≠ 1` no integer is a root, since
   `T(m) = ±(τ+1/τ)` with `|τ+1/τ| > 2`. For `τ = 1`, `T(0) = 2+σπ`, which lifts the
   zero mode except at the isolated `σ` where it equals a branch target (`σ = −2/π`
   or `−4/π` at `n=2`). For `τ = 1` and any `σ < 0` the `k=0` branch equation has
   exactly one negative root (`tanh(νπ/2) = |σ|/(2ν)`), so there is at least one
   negative angular mode; the count is `2n` only at the strong-coupling test points,
   and for `τ ≠ 1` it depends on `(τ,σ)` and can be zero. The interface halves the
   degeneracy of the integer momenta (2 → 1).
5. **Radial / indicial structure.** Liouville transform `u = √r R` gives the 1D
   inverse-square family `−u'' + c/r² u` with `c = μ² − 1/4`. Indicial exponents `±μ`.
   Limit point at the apex iff `μ ≥ 1`; limit circle iff `0 ≤ μ < 1`; and for `μ² < 0`
   the radial form is **unbounded below**, proved exactly by the trial family
   `u(r) = r^{1/2}g(log r)`, which carries the form to
   `∫(|g'|² + (1/4−λ)|g|²)dx` with `λ = −c`, so `Q/‖u‖² → −∞` precisely for `λ > 1/4`.
6. **The off-lattice indicial exponents.** The interface moves the low-lying angular
   eigenvalues *off* the free cone lattice `Z/n`: at `n=2, σ=3` the roots `0.7164` and
   `0.8379` lie in `(0,1)` where the free cone has only `1/2`.

**Headline obstruction (new, and it bites, but it is `τ = 1`-specific).** For `τ = 1`
and any `σ < 0` the `k=0` branch equation `T(μ) = 2` has exactly one root at `μ = iν`
with `tanh(νπ/2) = |σ|/(2ν)`, so `L_J` has a negative angular eigenvalue `μ² < 0`, i.e.
`c < −1/4`, i.e. `λ > 1/4`, and the radial operator on the cone is unbounded below in
that sector: **attractive uniform data with `τ = 1` admit no bounded-below extension in
this model.** For `τ ≠ 1` the number of negative angular modes depends on `(τ,σ)` and can
be zero (witness `(2,1.7,−0.01)`, constrained-FEM lowest `0.1563 > 0`), so the
obstruction does not extend to `τ ≠ 1`. This is a constraint on the admissible interface
data, not a no-go for Problem B: it says the NAMCG gluing cannot be represented by
attractive uniform transmission data with `τ = 1` in this model.

## Target and status

Frontier edge `B.nonblock-h2-prove-locality-L-polyhomogeneous`, chain-3 head, rank 9.
Source: `chapters/appH-microscopic-proofs.tex` sha1 `969868f3808857c3351b1ffa0e6d761311bc0b44`,
1353883 B (re-hashed at the start of this round and again before anchoring).

- Ledger label (appH, `\paragraph{Ledger label.}` under `\section{Problem B: replica Ward identity}`,
  `\label{sec:status-B}`): **"Status: OPEN. Priority: CRITICAL PATH. Completion:
  PROGRAMME CONDITIONAL."**
- Chapter 17 (`chapters/ch17-agenda.tex`, L121–137): Problem B is **CRITICAL PATH; OPEN**.
  Closure requires fixed-volume variations of the tensor (non-conformal) block from the
  microscopic action, a specified map `g^{(0)} ↦ g`, and no use of an already-existing metric.
- Gate (`ch17-agenda.tex` L671–676): "A derivation of B or F that still invokes
  Assumption ass:dictionary is DERIVED only after Problem A is."
- Original target: derive from the microscopic dynamics the entanglement-stationarity
  condition `δS_D = 0` for the allowed fixed-volume variations, and establish the area
  contribution and its relation to the *emergent* metric.
- Missing step (appH, `\paragraph{Missing step.}`): two clauses — derive `δS_D = 0`; and
  establish the area contribution and its relation to the emergent metric, "relating it to
  the emergent metric still requires a specified map between them".
- Dependencies: Problem A (via `ass:dictionary`), and the locality assumption L at
  appH L2979 for the `c₋₋ ≠ 0` directions.
- Classification: **PROGRAMME-CONDITIONAL**, unchanged.

The frontier record names four missing inputs. Status after this round:

| # | missing input (frontier) | status after r1 |
|---|---|---|
| 1 | no source proves the polyhomogeneous expansion for slice-jumping coefficients | **not advanced** |
| 2 | the self-adjoint extension at Σ is not free and must be named | **partially advanced** — the model classifies a distinguished 2-parameter sub-family completely and classifies the apex extension; *which* point NAMCG picks is not derived |
| 3 | control of the interface where coefficients jump | **advanced at the model level** — complete spectral characterization, the τ-dichotomy, and the τ=1 attractive-interface obstruction (for τ≠1 the negative-mode count can vanish) |
| 4 | the Dirac half of L (appH L2994) not exercised | **not touched** |

## Source reading

**Digest + targeted reads.** Digest head `2424c83`, `dirty-chapters: no`, 30 files.
No unreadable files.

Read in full this round: `MILESTONE.md`; `scratch/digest.md`;
`reports/graph/frontier.yaml` (L1–60); `reports/sme-scout-20261215-1733.md` (full);
`reports/sme-scout-20261214-0446.md` Route 1 (L20–80);
`proposals/232-b-locality-L-polyhomogeneous/proposal-r1.md` (full, 767 lines);
`proposals/232-b-locality-L-polyhomogeneous/review-r1.md` (full, 82 lines);
`chapters/appH-microscopic-proofs.tex` L2199–2236 (Problem B ledger + Missing step),
L2300–2330 (replica cone coefficient; the "branch regular at m=0" statement at L2330),
L2955–3000 (the item-216 paragraph containing Assumption L at L2979, the `c₋₋=0` and
`c₋₋≠0` directions, and the item-217 Dirac paragraph);
`chapters/ch17-agenda.tex` L121–137 and L671–676.

`appH-microscopic-proofs.tex` was re-hashed twice (before reading and before anchoring):
sha1 `969868f3808857c3351b1ffa0e6d761311bc0b44`, 1353883 B both times. No full scan is
claimed; no definition, assumption, scope statement or status passage is changed by this
proposal.

## Research and reasoning

### The model and why it is the right one

The item-232 review ranked as avenue 1 the scout Route-1 model-class sub-step: the model
operator `−∂_r² − r⁻¹∂_r + r⁻² L_J` with `L_J` a Sturm–Liouville operator on the angular
circle carrying jump data. The scout (`reports/sme-scout-20261214-0446.md` L54) reads:
"Here L_J is a Sturm–Liouville operator on S¹_α with a piecewise-constant coefficient
jump at two antipodal points. Both L_J's spectrum and the extension at r = 0 are then
explicit." The present model refines the scout's "two antipodal points" to the `2n`
rays `χ_j = jπ`. This proposal executes that sub-step.

**Geometry.** The `n`-sheeted branched cover of the chart is the flat cone of total angle
`2πn`: `ds² = dr² + r²dχ²`, `χ ∈ [0, 2πn)`. This is Euclidean away from `r=0`, where the
curvature is a delta because the total angle is `2πn` rather than `2π`. appH L2303 records
that "`G` and `g_ρ` are conical with the same angle `2πn`", which is the manuscript's own
statement of the cone angle. The slice `{x²=0}` lifts to the `2n` rays `χ_j = jπ`,
`j = 0,…,2n−1`, **equally spaced by `ℓ = π`** in the `χ` coordinate of circumference `2πn`.
(Earlier framings of this package that used arc length `π/n` were wrong; check C5 is a
positive control that fires on `ℓ = π/n`.) The free angular spectrum of `−d_χ²` on that
circle is `μ = k/n`, `k ∈ ℤ`, doubly degenerate for `k ≠ 0`.

**The transmission family.** At each ray,
`u(χ_j⁺) = τ u(χ_j⁻)`, `u'(χ_j⁺) = τ⁻¹(u'(χ_j⁻) + σ u(χ_j⁻))`, `τ > 0`, `σ ∈ ℝ`, the same
data at every ray. Symmetry for the `L²(dχ)` pairing follows from the Wronskian
identity `W⁺ = W⁻` across a ray, verified symbolically with residual exactly 0;
self-adjointness would require the domain/extension argument.

**Reduction to `SL(2)`.** The transfer matrix across one ray is
`P = [[cos(μℓ), sin(μℓ)/μ], [−μ sin(μℓ), cos(μℓ)]]` and the jump matrix is
`J = [[τ, 0], [σ/τ, 1/τ]]`; `det P = det J = 1` exactly. The shift `χ ↦ χ+ℓ` is a symmetry
of the transmission data, so the sector condition `e^{iβ}` is an eigenvalue of `JP`; with
`det(JP) = 1` this gives `T(μ) := tr(JP) = 2cos β`. Well-definedness on the circle of
circumference `2πn` forces `e^{2inβ} = 1`, i.e. `β = πk/n`, hence the branch equations.
Closed form: `T(μ) = (τ+1/τ)cos(μℓ) + (σ/(τμ))sin(μℓ)`, verified as an exact identity.

**The monodromy pitfall.** `tr(A^m) = 2T_m(tr A/2)` for every `A ∈ SL(2)` gives the
monodromy form `T_{2n}(T(μ)/2) = 1`. At `n=2` this factors with a **double root at `T=0`**,
which carries no sign change. A sign-change root finder on the monodromy polynomial misses
those roots entirely. This was the cause of an apparent disagreement with the finite
element solve in an earlier revision; the fix was to scan each branch equation
`T(μ) = 2cos(πk/n)` separately. Recorded here because it is the kind of error that would
repeat.

**The dichotomy.** At `τ = 1`, `sin(μℓ)` at integer `μ = m` is `sin(mπ) = 0`, so
`T(m) = 2cos(mπ) = ±2`, which is a branch target for every `m`. The carrier is `sin(mχ)`,
which vanishes at every ray and hence satisfies the transmission conditions for every `σ`.
`cos(mχ)` fails, because it does not vanish at the rays. At `τ ≠ 1`, `T(m) = ±(τ+1/τ)` with
`|τ+1/τ| > 2`, outside `[-2,2]`, so no integer is a root. The `m = 0` case is separate:
`T(0) = (τ+1/τ) + (σ/τ)ℓ`, which for `τ=1, σ≠0` is `2+σπ`, not a branch target — the
interface **lifts the zero mode**.

**Radial side.** Per angular eigenvalue `μ²` the radial equation is Bessel of order `μ`;
the two behaviours at the apex are `r^{+μ}` and `r^{-μ}`, both in `L²(r dr)` near 0 exactly
when `0 ≤ μ < 1`. Under `u = √r R` the radial operator is `−u'' + c/r² u` with
`c = μ² − 1/4`, limit point at 0 iff `c ≥ 3/4` iff `μ ≥ 1`. The trial family
`u(r) = r^{1/2}g(log r)` carries the form `∫(|u'|² − λ|u|²/r²)dr` to
`∫(|g'|² + (1/4−λ)|g|²)dx` exactly (the cross term is the total derivative
`(1/2)(|g|²)'`), while `‖u‖²_{L²(dr)} = ∫e^{2x}|g|²dx`. Translating `g` to sit at
`x ∈ [X, X+W]` gives `Q/‖u‖² = e^{-2X}·bracket / ∫e^{2y}|g(y)|²dy` with
`bracket = π²/(2W) − (λ−1/4)(3W/8)` for the bump `g = sin²(π(x−X)/W)`; the weighted
denominator is bounded by `e^{2(X+W)}‖g‖²`, so the ratio still tends to `−∞` as
`X→−∞` iff the bracket is negative. The bracket is negative for some width exactly when
`λ > 1/4`, i.e. `μ² < 0` (forward direction, proved by the trial family). For `λ ≤ 1/4`
the bracket is positive for every width — the converse then follows from the sharp
one-dimensional Hardy constant `1/4` (external classical input, not derived here).

**Comparison with the original target.** The original target is a derivation from the
microscopic dynamics on the actual NAMCG cover, with a specified map to the emergent
metric. Nothing here touches that. The model is a 2D scalar cone with uniform
shift-invariant transmission data; the NAMCG operator is 4D with a matrix fibre, a
nontrivial background `Θ`, and gluing data that is not known to be uniform. The model
result is a *constraint and a classification*, not a derivation of the target.

**Assumption L connection — stated, not derived.** Assumption L (appH L2979) asserts that
the unbounded part of `ℓ_n[εc₋₋] − nℓ_1[εc₋₋]` as `s→0` is a sum of `s^{(d−2)/2}` for
`d<2` plus a `ln s` term for `d=2`, each times an integral over Σ of monomials of total
dimension `d`, with a derivative and a connection counting one and an endomorphism two. The
grading law (`I` multiplies a jet of dimension `δ` by `(−1)^δ`) kills even `d`, leaving only
`d=1`, i.e. the `s^{-1/2}` term, which the manuscript records as "allowed by this argument
and not computed". **Whether the branch-equation roots `μ` control the powers of `s` in
Assumption L is not derived here.** The indicial exponents live at the apex `r=0` of the
cone; the variable `s` of Assumption L is a proper-time limit. No identity between them is
established in this package, and none should be read from it.

### Literature

Not independently verified beyond existence. The following are cited in the item-232 review
and the scout reports and are **not** in `bib/namcg.bib`; no claim in this proposal depends
on them: Mazzeo–Vertman arXiv:1103.0448; Vertman arXiv:1301.7290; Bahuaud–Dryden–Vertman
arXiv:1105.5119; Gilkey–Kirsten–Vassilevich hep-th/0101105. The limit-point/limit-circle
dichotomy, the sharp 1D Hardy constant `1/4` and the Chebyshev/Frobenius trace identity are
classical and are proved or verified here directly rather than cited.

## Claim classification

| # | claim | class |
|---|---|---|
| 1 | The transmission family is symmetric for the `L²(dχ)` pairing (Wronskian conserved) | **established** (exact symbolic, residual 0) |
| 2 | `det P = det J = 1`; `T(μ)` closed form | **established** (exact symbolic) |
| 3 | `spec(L_J) = {μ² : T(μ) = 2cos(πk/n)}` | **established** within the model (Bloch reduction + `SL(2)`), independently confirmed by FEM to `2.9e-4` |
| 4 | Monodromy form `T_{2n}(T/2)=1` equivalent to the branch form | **established** (Frobenius identity, symbolic `SL(2)` + numeric) |
| 5 | `τ=1` ⇒ all integers `m≥1` are branch roots for every `σ`; `τ≠1` ⇒ none | **established** (exact, plus FEM) |
| 6 | `μ=0` is lifted for `τ=1, σ≠0` except at isolated `σ` where `T(0)` hits a branch target | **established** (exception at `σ=−2/π,−4/π`, `n=2`, FEM-confirmed) |
| 7 | `τ=1, σ<0` ⇒ at least one negative angular mode (`k=0` branch, `tanh(νπ/2)=|σ|/(2ν)`); `2n` only at strong-coupling points; `τ≠1` count can be zero | **established** (τ=1 lower bound exact; `2n` FEM-verified at tested points only; general count OPEN) |
| 8 | Degeneracy of integer momenta halves, 2 → 1 | **established** (FEM at `n=2`, `μ=1`) |
| 9 | Indicial exponents `±μ`; Liouville transform to `c = μ²−1/4` | **established** (exact symbolic) |
| 10 | Limit point at apex iff `μ ≥ 1` | **established** (Weyl alternative, threshold verified) |
| 11 | Radial form unbounded below for `λ = −c > 1/4`; bounded below for `λ ≤ 1/4` | forward **established** (exact trial family, closed forms by quadrature); converse **input** (sharp 1D Hardy inequality, external classical) |
| 12 | The interface moves low-lying angular eigenvalues off `Z/n` | **established** (branch equations + FEM) |
| 13 | Attractive uniform data with `τ=1` are inadmissible for a bounded-below cone operator | **conditional** — holds in the uniform-transmission model with `τ=1` (for `τ≠1` the count can vanish), not for the NAMCG gluing |
| 14 | The model class is the one named by item-232 avenue 1 | **input** (from the review text; verified by reading) |
| 15 | Branch-equation roots control the powers of `s` in Assumption L | **unresolved** — explicitly not claimed |
| 16 | NAMCG's doubling gluing corresponds to a specific `(τ,σ)` | **unresolved** |
| 17 | The 4D matrix-fibre NAMCG operator inherits this classification | **conjecture / not examined** |
| 18 | Problem B is closed by this package | **false** — not claimed |

## Proposed changes

One conditional paragraph, appended after the `\paragraph{Missing step.}` block of
`\section{Problem B: replica Ward identity}`. Nothing is removed or replaced.

**Anchor (must occur exactly once; integrator to re-verify against the live tree).**
The final sentence of the Missing step paragraph:

> `Problem~B therefore remains open, although the fixed-algebra first-law identity is established.`

followed by the blank line and the next heading
`\paragraph{Which first law is established (conditional; not closure).}`

The payload is inserted **between** that sentence and the next `\paragraph`, i.e. the
splice replaces the anchor sentence with `anchor sentence + CRLF + payload`. The anchor
sentence stays.

**Round-3 placement and byte-count facts.** The anchor sentence is unique in the live tree
only up to whitespace normalization: the raw file wraps it as `therefore remains\r\nopen,`
(line break between "remains" and "open,") at appH L2233–2234, and the following heading
`\paragraph{Which first law is established (conditional; not closure).}` is unique; the
integrator must re-verify both against the live tree before splicing. Payload byte-count
convention (the gatekeeper re-extracted exactly these): 3,644 B LF with no trailing newline;
3,694 B with CRLF; 3,645 B with a trailing LF. The round-3 change is a byte-neutral rewrap
(3,644 B unchanged). Proposed integration ordinal 150 (accepted counter 7; full scan due at
153), pending the gatekeeper's guard re-run.

```latex
\paragraph{The interface-deformed cone operator (model classification; not closure).}
Keep the setting of the paragraph on directions with \(c_{--}\neq 0\): the Poisson limit,
the Gaussian order, one loop, \(\alpha=1\), radial block backgrounds and the bosonic
sectors. Replace the \(n\)-sheeted cover of the chart by its flat model, the cone of
total angle \(2\pi n\) with \(\mathrm ds^2=\mathrm dr^2+r^2\,\mathrm d\chi^2\) and
\(\chi\in[0,2\pi n)\), on which the slice lifts to the \(2n\) rays \(\chi_j=j\pi\),
equally spaced by \(\ell=\pi\), and replace the jumping coefficients by uniform
transmission data at every ray,
\[
  u(\chi_j^+)=\tau\,u(\chi_j^-),\qquad
  u'(\chi_j^+)=\tau^{-1}\bigl(u'(\chi_j^-)+\sigma\,u(\chi_j^-)\bigr),
\]
with \(\tau>0\) and \(\sigma\) real. The Wronskian is conserved across a ray, so this
family is symmetric for the \(L^2(\mathrm d\chi)\) pairing, and the angular operator
\(L_J=-\partial_\chi^{\,2}\) with these data is symmetric on the circle of circumference
\(2\pi n\); only symmetry follows from the Wronskian identity, while self-adjointness
would require the domain/extension argument. With \(P\) the transfer matrix across one
ray and \(J\) the jump,
\(\det P=\det J=1\), and \(T(\mu)=\operatorname{tr}(JP)\) is
\[
  T(\mu)=(\tau+\tau^{-1})\cos(\mu\ell)
        +(\tau\mu)^{-1}\sigma\sin(\mu\ell).
\]
The shift
\(\chi\mapsto\chi+\ell\) is a symmetry, the sector condition is an eigenvalue of \(JP\),
and \(\det(JP)=1\) gives \(T(\mu)=2\cos\beta\) with \(e^{2\mathrm i n\beta}=1\), so
\(\operatorname{spec}(L_J)\) is the set of \(\mu^2\) with \(T(\mu)=2\cos(\pi k/n)\) for
\(k=0,\dots,2n-1\); equivalently \(T_{2n}(T(\mu)/2)=1\) with \(T_{2n}\) the Chebyshev
polynomial of the first kind. For \(\tau=1\) every integer \(m\ge1\) is then a root for
every \(\sigma\), carried by \(\sin(m\chi)\), and \(T(0)=2+\sigma\ell\) lifts the zero mode
except at the isolated values of \(\sigma\) where it equals a branch target; for
\(\tau\neq1\) no integer is a root. Per angular eigenvalue the radial operator
is \(-\partial_r^2-r^{-1}\partial_r+\mu^2r^{-2}\), with indicial exponents \(\pm\mu\);
under \(u=\sqrt r\,R\) it is \(-\partial_r^2+c\,r^{-2}\) with \(c=\mu^2-1/4\), which is
limit point at the apex exactly for \(\mu\ge1\) and limit circle for \(0\le\mu<1\). The
trial family \(u=r^{1/2}g(\log r)\) carries the form to
\(\int(|g'|^2+(1/4-\lambda)|g|^2)\,\mathrm dx\) with \(\lambda=-c\), so the form is unbounded below for \(\lambda>1/4\), that is \(\mu^2<0\) (for
\(\lambda\le 1/4\) it is bounded below by the sharp one-dimensional Hardy inequality).
For \(\tau=1\) and any \(\sigma<0\) the branch equation \(T(\mu)=2\) has exactly one root
at \(\mu=\mathrm{i}\nu\) with \(\tanh(\nu\pi/2)=|\sigma|/(2\nu)\), so \(L_J\) has a negative
angular eigenvalue, the radial form in that sector is unbounded below, and attractive
uniform data with \(\tau=1\) admit no bounded-below extension in this model; for
\(\tau\neq1\) the number of negative angular modes depends on \((\tau,\sigma)\) and can
be zero. These statements are for the flat cone of angle \(2\pi n\) with
uniform shift-invariant transmission data, a scalar field without matrix fibre, and the
free Laplacian plus the point interaction. They do not derive the locality assumption
for coefficients that jump across the slice, stated below in this section, do not prove a polyhomogeneous
expansion for such coefficients, do not identify which transmission data the NAMCG
doubling gluing produces, do not treat the Dirac sector, and do not establish
fixed-volume stationarity of the tensor block. Problem~B remains open
and PROGRAMME CONDITIONAL.
```

**Stale passages elsewhere:** none identified. This paragraph does not restate or
contradict any existing claim; it is scoped strictly to the model.

**No status, priority or completion classification is touched.**

## Verification scripts

Both live in this folder. Re-run from the repository root:

```
python proposals/235-b-nonblock-h2-locality-proof/verify235_r1_spectrum.py
python proposals/235-b-nonblock-h2-locality-proof/verify235_r1_radial.py
```

The radial script does `from verify235_r1_spectrum import fem_delta_spectrum_eig`; Python
puts the script's own directory on `sys.path`, so both commands above work from the
repository root as written. Runtime: about 5 min and about 2 min respectively (round 3
adds three constrained-FEM solves to the spectrum script and one symbolic extraction to
the radial script). Neither
script writes anything.

| file | sha1 | bytes | checks |
|---|---|---|---|
| `verify235_r1_spectrum.py` | `5b3d9caee8f6db311efb90b6373b8737e8c72c21` | 33202 | 41/41 |
| `verify235_r1_spectrum_output.txt` | `c8ade12006f222aaaa96a9c34c769cbedabe2fb6` | 6222 | saved stdout, exit 0 |
| `verify235_r1_radial.py` | `0782ced507db17d6f611775c7fd1929126560c32` | 21030 | 47/47 |
| `verify235_r1_radial_output.txt` | `5d26801166ae3c71e7914c4493f76a724c804f2b` | 8000 | saved stdout, exit 0 |

Preserved pre-fix bytes (sha1 chain, per the rewrite discipline):
`verify235_r1_spectrum.py.bak` `ccb5fe23d5ae3c8efa0881c83d792fbad962c340` (18924);
`..._r1a.py.bak` `d6a19880982d470776b632b2c6ced2f02a25d103` (15205);
`..._r1b.py.bak` `930e50d400d17aecb6daafe0c3c0abdb2c8a21e2` (14736);
`..._r1c.py.bak` `9e7f22697465d764546429bdbf1eb430d1dbcf7b` (19769);
`..._r1d.py.bak` `69f4b8750e80e15e8b4239037c66f27b32277bc2` (19421);
`verify235_r1_radial_r1a.py.bak` `0fe431a99ed14abab9b6dd7726a2d2aaae32cc04` (17667);
`..._r1b.py.bak` `f12ee57e9f0b6fdd17d999f8241f9e824dccc2a7` (17704);
`..._r1c.py.bak` `2a04d16beb7f7ddf2e1841e2b3cb294bf4969a7f` (18946);
`verify235_r1_spectrum_r1e.py.bak` `9f7e08b5bc5d432d6df743c16133c5043c0c6355` (19959,
the round-1 29-check spectrum script, preserved before the round-2 edits);
`verify235_r1_radial_r1d.py.bak` `e0bb8314cba650f4a926ece069cb4a1fa72882a7` (20974,
the round-1 radial script, preserved before the round-2 edits);
`verify235_r1_spectrum_r1f.py.bak` `042264bfed03b2e8519e423c778e7f85b953afe0` (30830,
the round-2 38-check spectrum script, preserved before the round-3 edits);
`verify235_r1_radial_r1e.py.bak` `f927c22026e653c7033af79483fc151c6066fe60` (19902,
the round-2 radial script, preserved before the round-3 edits).

### Reproduction pack

| command | expected invariant output |
|---|---|
| `python .../verify235_r1_spectrum.py` | final line `VERIFY235-R1-SPECTRUM: 41/41`; `C1a`/`C1b` `det = 1 exactly`; `C2` `residual = 0`; `CW` `residual = 0`; `C3a` worst symbolic residual `0.000e+00` |
| same | `C5` (positive control, wrong arc length `π/n`) worst residual `4.000e+00`, must be `> 1e-3` |
| same | `C6a` FEM↔roots worst `2.817e-04` at `n=2, σ=12`; `C6b` `4` negative modes at the tested point `n=2, σ=−2` |
| same | `C6c` τ=1 `k=0` branch `tanh(νπ/2)=|σ|/(2ν)` exactly one root at `σ=−0.01,−0.1,−0.5,−1,−2,−6` |
| same | `C6d` FEM `2n` at strong coupling `(2,−6)→4,(3,−3)→6,(4,−2)→8` and `<2n` in weak coupling `(2,−.01)→1,(2,−.1)→1,(2,−.5)→1,(2,−1)→3,(3,−.3)→1` |
| same | `C6e` τ=1.7 `σ=−0.01`: census `0`, constrained-FEM lowest `0.1563 > 0` (bounded below) |
| same | `C6f` at `(2,1,−2)` naive sign-change `3` and touching-aware `3` vs FEM `4` (degenerate `|μ|`); monodromy `p(T)=T_4(T/2)−1=T²(T²−4)/2` double root at `T=0` |
| same | `C8a` `8/8` integers `1..8` are roots at `σ = 3, 7, −2`; `C8a2` `T(0) = 11.42478` at `σ=3` |
| same | `C8a3` zero-mode exceptions in-pack: `σ=−2/π` `T(0)=0` (double target k=1,3) → TWO FEM zeros; `σ=−4/π` `T(0)=−2` → ONE; generic `σ=−0.5` → NONE |
| same | `C8b` integers that stay: `[]` at `τ = 1.7` and `τ = 0.6` |
| same | `C9a` residual ratio `0.250` (second-order convergence); `C9b` sin/cos residual ratio `8.208e-05` |
| same | `C10` multiplicity of `μ=1` is `2` at `σ=0` and `1` at `σ=3` |
| `python .../verify235_r1_radial.py` | final line `VERIFY235-R1-RADIAL: 47/47`; all `R1*` residuals `0` |
| same | `R3a`/`R3c` difference is exactly `v(x)Derivative(v(x),x)` / `g(x)Derivative(g(x),x)` (a total derivative) |
| same | `R3a2a/b/c` transformed constant extracted from the form derivation = `1/4+c` = `μ²` via `λ=−c`, `c=μ²−1/4` at `μ²=2.25, 0.81, −0.36`; wrong-sign `λ=+c` control FAILS |
| same | `R3d` bump closed forms agree with quadrature to `< 1e-9·W` and `< 1e-9/W` |
| same | `R3d-f` weighted ratios `bracket/(e^{2X}J)` at `X=−10,−60,−200` are `−1.533e-65, −4.121e-22, −1.650e+100` at `λ=0.3` (`J=5.2754e+73`) |
| same | `R3g` brackets positive for `λ = 0.25, 0.1, 0, −0.5` at every width |
| same | `R4b` `2n` negative angular modes at the tested point `n=2, σ=−2` and `n=3, σ=−3` |

### Right-margin scan

No manuscript file is edited by this round, so no book build was run. The payload was
compiled **standalone outside the repository** in a temporary directory (created and
deleted; nothing written inside the repo) against a document replicating the book preamble:
`documentclass[11pt,openright]{book}`, the same `geometry` (`paperwidth=7in`,
`inner=0.9in`, `outer=0.45in`), `lmodern`, `microtype`, `amsmath/amssymb/amsthm/mathtools`,
`setspace` at `\setstretch{1.12}` and `\emergencystretch=2em`. Two `pdflatex
-interaction=nonstopmode` passes:

```
payload bytes                 3644
Overfull lines                0        (threshold: any box wider than 2pt fails)
Undefined / LaTeX Error lines 0
Output written on cert.pdf (2 pages)
```

The round-3 payload is the round-2 payload after the content-neutral R1 rewrap (moving
"total" from line 4 to line 5 so no line begins with the escape-tail fragment "angle");
it is byte-neutral at 3644 B (LF, no trailing; 3694 B CRLF; 3645 B with a trailing LF) and
byte-identical to the gatekeeper's certified rewrapped file (sha1
`de2e689b5e7534bfc31c0a5ddd0ad1e138af5ce7`). `payload_kit` guards run CLEAN on it with all
22 positive controls firing, and the gatekeeper's canonical-splice certificate on the
rewrapped splice PASSES (POST 1,357,581 B, sha1 `8ca118bb…`, 0 Overfull >2pt, 0 undefined).
The payload carries two display blocks and no inline formula that does not fit a line, and
243 backslashes survive (item-144 check). The integrator must still re-run
`python scripts/payload_kit.py check_payload` on the final bytes (expected CLEAN) and
`python scripts/build_check.py` after splicing, because the surrounding book text changes
the line breaking.

## Decisions Taken

1. **Target the model-class sub-step, not a direct attack on Assumption L.** The item-232
   review ranked avenue 1 as the most promising; the dispatch forbids re-running item-232's
   model *check*. This package does the model *derivation*, which is a different and larger
   object. Rejected alternative: attacking the polyhomogeneous expansion directly, which
   has no known entry point and would not be verifiable in this round.
2. **Uniform shift-invariant transmission data, not per-ray data.** The uniform family is
   the only one for which the Bloch reduction closes in closed form; per-ray data would
   give a `2n`-parameter monodromy with no closed branch equation. The loss is recorded:
   the full classification of extensions with a jump across Σ is strictly larger.
3. **`τ = 1` kept as the distinguished case.** It is the value-continuous case, it is the
   only one for which the integer momenta survive, and it is therefore the case that can be
   compared to the free cone. Rejected: treating `τ ≠ 1` as primary, which would discard
   the only anchor to the known spectrum.
4. **The radial boundedness claim is proved by an exact trial family, not by a finite
   element solve.** An earlier revision used a graded-mesh `P1` solve and got answers wrong
   by 8 orders of magnitude across 12 decades; the conditioning failure was the cause, not
   the physics. Rejected: any numerics-based boundedness claim.
5. **No claim connecting the indicial exponents to the powers of `s` in Assumption L.**
   The tempting identification (`r^{±μ}` ↔ `s^{(d−2)/2}`) is not derived and is explicitly
   refused. Recorded as unresolved.
6. **The σ<0 result is recorded as an obstruction to the *model*, not to Problem B.** Per
   the author directive, a no-go is bounded by its hypotheses: the hypothesis is uniform
   shift-invariant transmission data on a flat cone with a scalar field. Nothing here
   constrains the NAMCG gluing, which is not known to be of this form.
7. **One proposed manuscript change, not several.** The result is a single coherent model
   classification; splitting it across ledger sections would fragment the scope statement.
8. **(round 2) The negative-mode claim is rewritten to the τ=1 provable statement, not
   defended.** Review F1 showed "σ<0 creates exactly 2n negative angular modes" is false
   outside the strong-coupling test region (counterexamples (2,1,−0.01)→1, (5,1,−1)→7,
   (2,1.7,−0.01)→0). The package keeps only what is proved: for τ=1, σ<0 the k=0 branch
   has exactly one negative root, giving at least one negative mode and unboundedness in
   that sector. Rejected: keeping "2n" with a proof sketch — the general count is open and
   the witness shows it can fail, so it is recorded as OPEN, not proved.
9. **(round 2) The negative-mode count is the FEM eigenvalue count with multiplicity, not
   the branch-scan root count.** At (2,1,−2) the branch scan finds 3 distinct roots but the
   FEM has 4 negative eigenvalues (μ=−0.9962 doubly degenerate), traced to the monodromy
   double root at T=0. The pack now checks C6d/C6f to keep these distinct; the branch-scan
   count must not be read as the mode count.
10. **(round 2) The Hardy converse is marked an external classical input, not derived.**
    Review F8: the bump family proves unboundedness for λ>1/4; the bounded-below direction
    for λ≤1/4 needs the sharp 1D Hardy inequality, which is cited, not proved here.
11. **(round 3) The payload is rewrapped content-neutrally to clear the `payload_kit`
    escape-tail guard, not worked around (R1).** The guard's item-144 fragment list has a
    known false-positive class — ordinary English words at line start (here "angle", a
    fragment of `\triangle`); no payload-side workaround exists and disabling
    `escape_checks` is not authorized. The sanctioned fix is the byte-neutral rewrap moving
    "total" from line 4 to line 5; the result is byte-identical to the gatekeeper's
    certified rewrapped payload (sha1 `de2e689b5e7534bfc31c0a5ddd0ad1e138af5ce7`, 3,644 B).
    Author-facing note recorded (Decisions/hygiene above).
12. **(round 3) Symmetry-only alignment completed (R2).** The Results heading and the
    transmission-family paragraph now read "Symmetry", matching the payload and claim-table
    item 1; the spectrum docstring was aligned in-script. Wronskian conservation gives
    symmetry of the form on the constraint set; self-adjointness needs the domain/extension
    argument the payload names.
13. **(round 3) The vacuous R3a2 tautology is replaced by a substantive check (R4).** The
    transformed constant is now extracted from the original x-space form density after
    removing the total derivative and verified to equal μ² through λ=−c, c=μ²−1/4 at three
    μ² values, with a wrong-sign (λ=+c) positive control that fires.
14. **(round 3) The F3 zero-mode exceptions are checked inside the pack (R5).** C8a3
    verifies T(0)=0 (double target k=1,3) → two FEM zeros at σ=−2/π, T(0)=−2 (target k=2) →
    one at σ=−4/π, and none at generic σ=−0.5, so claim-table item 6 no longer relies solely
    on gatekeeper artifacts. The stale census docstrings were reworded to the adjudicated
    degeneracy account (R3) and the radial R4b labels marked "at the tested point" (R6).

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger fires. This is a model-level sub-lemma plus a
bounded obstruction; it does not derive a critical-path step from the matrix theory, does
not close a missing link without new unsupported inputs, and changes no status, priority or
completion classification. It closes the item-232 review's avenue-1 sub-step, which is real
progress on the record but not a milestone.

## Status-label recommendation

Critical-path list re-derived from `ch17-agenda.tex` L121–137 and the problem-ledger
appendix: at the current full-GR / matrix-derived scope Chapter 17 requires **A, B, C, D1,
E, F, G-derived and N**; H, I and J remain optional within their stated scopes. This is
consistent with `CLAUDE.md` rule 1 and with the frontier record.

**No label change is recommended.** Problem B remains `OPEN / CRITICAL PATH / PROGRAMME
CONDITIONAL`. The proposed paragraph ends with the existing scoped status sentence and
changes nothing.

## Author decision needed

None.

## Remaining open step

To move from this model classification to anything bearing on Problem B, the following are
still required, in the order the dependency chain runs:

1. **Identify the gluing.** Determine from the microscopic action which transmission data
   (or which operator domain) the NAMCG doubling gluing actually produces on the cover.
   This is missing input (2) and it gates everything else: without it the model
   classification is an existence theorem about a family that may not contain the NAMCG
   operator. *This is the next package.*
2. **Non-uniform and per-ray data.** Extend the branch-equation analysis to ray-dependent
   `(τ_j, σ_j)`, which is the case the `R_π` and inversion-`I` symmetries of appH
   (Assumption L block, L2979) actually impose. The uniform case is a sub-case; the symmetric case is what the
   manuscript's parity argument needs.
3. **The 4D matrix-fibre lift.** The model is 2D scalar. The NAMCG operator has a matrix
   fibre, a background `Θ`, and ghosts. Whether the classification survives the lift is
   unknown.
4. **The polyhomogeneous expansion (missing input (1)).** Still not advanced. The
   off-lattice indicial exponents found here are evidence that the expansion at the apex is
   *not* a Puiseux series in `r^{1/n}` when the interface is present, which is a constraint
   on what any proof would have to produce — but no proof is given.
5. **The Dirac half of L (missing input (4)).** Not touched.

Ranked derivation-first per the 2026-11-20 directive: item 1 is the only avenue whose
success criterion is a positive derivation-grade datum for a named missing step, and item 2
is its natural extension. Item 4 is gated on items 1–3 and should not be attempted before
them. Item 3 is gated on item 1.

## Special instructions for the gatekeeper

**Scope limits — what must NOT be asserted from this package.**

- It is **not** a derivation of Assumption L, of the polyhomogeneous expansion, or of
  Problem B. The paragraph is scoped to a flat cone with uniform transmission data and a
  scalar field.
- It is **not** a result about the emergent metric or about any auxiliary/background
  metric standing in for one. No metric statement is made.
- The σ<0 unboundedness is a statement about the **model**, under the hypothesis of
  uniform shift-invariant transmission data with `τ=1` (for `τ≠1` the negative-mode count
  can vanish). It must not be read as constraining the NAMCG gluing.
- No claim connects the indicial exponents `±μ` to the powers `s^{(d−2)/2}` of Assumption
  L. If the paragraph is read as suggesting one, narrow it.

**What to re-derive.**

1. The Bloch reduction: that the sector condition is an eigenvalue of `JP` and that
   `det(JP)=1` gives `T = 2cos β`, and that circle-well-definedness forces `β = πk/n`.
   This is the load-bearing step; if it is wrong everything else falls.
2. The closed form `T(μ) = (τ+1/τ)cos(μℓ) + (σ/(τμ))sin(μℓ)` and the arc length `ℓ = π`
   (not `π/n`). Check C5 is the positive control for this and it fires.
3. The trial-family computation in R3c/R3d, in particular the Jacobian bookkeeping:
   `‖u‖²_{L²(dr)} = ∫e^{2x}|g|²dx`, **not** `∫|g|²dx`. An earlier revision of this
   proposal got that wrong and predicted an eigenvalue equivalence that does not hold; the
   corrected version claims only the form identity. Please check that the corrected version
   is what the paragraph says.
4. The negative-mode claim was corrected per review F1: the payload now states the τ=1
   provable lower bound (the `k=0` branch has exactly one negative root for every σ<0) and
   delimits "`2n`" to the strong-coupling test points, with the τ≠1 can-be-zero witness
   `(2,1.7,−0.01)`. Please re-derive the τ=1 `k=0` monotone-crossing argument and confirm
   that no residual "exactly `2n` for all σ<0" statement survives anywhere in the package.
5. The double-root pitfall in `T_{2n}(T/2)=1` at `n=2`: confirm that the branch-equation
   route, not the monodromy route, is what the scripts actually compute.

**Re-run** both scripts and confirm the invariant outputs in the reproduction pack before
re-deriving anything.