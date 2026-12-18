# Proposal 228-f-h2-relax-dynamical-connection, round 2

## Result

**The r1 headline bounded no-go is RETRACTED. The Finding-1 redo (full quadratic form, full
Schur complement) reverses it: the H2 relaxation DOES produce a condensate-derivative term
with an `LUV^2` coefficient.** This is a genuine positive result, stated with its exact scope
and caveats.

The r1 block extraction (`verify228_r1.py` L120-126, `Wsc`) used the truncated model
`W = C - i r a` and silently dropped the `-i a_μ P^μ` coupling that the proposal's own stated
expansion (`proposal-r1.md` L133, "gives, exactly") and the script's own `Wfull` (L114)
include. Redoing the extraction with the **full** `W = ds·I + dP − i r a − i a P`
(`verify228_r2.py`, Section G) gives the **complete** quadratic a-mixing block:

- `B₁ = −i r Tr(dP^† a) + i r Tr(a^† dP)` — the a-(dφ) mixing, **one power** of `Phibar`
  (`r = v+σ`); this is the only channel r1 kept;
- `B₂ = −i ds Tr(aP) + i ds Tr(aP)^* = 2 ds Im Tr(aP)` — the a-P mixing with coefficient
  `ds = ∂σ`, **ZERO powers of `Phibar`**. This vertex comes from the `ds·I × (−i a P)` cross
  term and is exactly what the r1 truncation omitted (verified exhaustive: these two and the
  a-block `r²Tr(a^†a)` are the only quadratic-order a-mixing classes; check G2c).

The **full** Schur complement is therefore

```
(B₁+B₂)^T O_a^{-1} (B₁+B₂)  =  B₁²/O_a  +  2 B₁B₂/O_a  +  B₂²/O_a ,
```

with channel r-powers `0`, `−1`, `−2` (checks H3a/b/c). The `B₁²/O_a ~ r²/r²` channel is the
r1 cancellation (it survives, **restricted to `B₁`**); the `B₂` channels carry `r^{-1}` and
`r^{-2}` σ-dependence that r1's `Wsc` could not see (check H2: the full Schur is σ-dependent,
so r1's B4 `diff(schur,σ)=0` **fails** with the full `W`).

**The `B₂²/O_a` channel is an endomorphism (φ-mass) insertion.** Completing the square in real
components (check H4a/b) leaves the a-independent residual

```
-(ds²/r²) · Tr(P^† P) ,
```

i.e. the φ-operator's endomorphism shifts by `δO = −(ds²/r²)·1` (no derivatives of φ), with
kernel `𝔞 = (ds²/r²)·1 ⪰ 0` and `tr 𝔞 = 32·ds²/r² > 0` over the 32 real φ-components
(appH L4927-4930 normalisation). The recorded `LUV^2` coefficient is **linear in the
endomorphism** — `W_E^(1)` contains `−∫√g⁽⁰⁾ [LUV²/(32π²)] tr[(1/6)R − E]`
(appH L4947-4951) — so the H2-relaxed one-loop action **gains the new term**

```
δW  =  − LUV² (∂σ)² / (π² (v+σ)²)        (coefficient  − LUV² / (π² (v+σ)²) ) .
```

(check I1). **At the minimum `σ = 0` this equals the recorded induced Einstein--Hilbert
coefficient of the composite metric**, `−N₀ LUV²(∂σ)²/(32π²v²)` at `N₀ = 32`, i.e.
`−LUV²(∂σ)²/(π²v²)` (check I2; the `192/6 = 32` arithmetic). **So relaxing H2 makes the
auxiliary-connection elimination supply a `LUV²(∂σ)²` term with the `1/v²` structure that
r1 Sections 3-4 claimed it "cannot supply".**

**Honest scope of the positive result (all four caveats are load-bearing):**

1. **The coefficient runs with σ.** It is `−LUV²/(π²(v+σ)²)`, which agrees with the recorded
   constant induced coefficient `−LUV²/(π²v²)` **only at `σ = 0`**, deviating at `O(σ/v)`
   (checks I3, I4; series `−LUV²/(π²v²)(1 − 2σ/v + 3σ²/v² − …)`). This is therefore **not** a
   derivation of the constant-coefficient induced EH term of `ass:emergent-op`; it derives a
   σ-dependent coefficient that coincides at the minimum.
2. **The gauge-fixing/ghost completion is NOT performed.** The `B₂` vertex `Tr(aP)` is
   gauge-variant (check J1: the inhomogeneous gauge piece shifts it), so a gauge-invariant
   completion may cancel or shift the `B₂` channel. In the pure-trace slice `Phibar = rI` the
   gauge symmetry is completely broken (trivial stabilizer), so there is no residual gauge
   redundancy or ghost in the fluctuation sector — but whether the term survives a
   **manifestly gauge-invariant** computation (background not fixed to pure trace) is the
   **#1 open step** and is resolved neither way here.
3. **Quadratic order in the fluctuations, one loop, flat scaffold, pure-trace background,
   `Abar = 0`.** Nothing beyond this class is claimed.
4. **PROGRAMME-CONDITIONAL** while `ass:dictionary` is invoked (ch17 L671-676 A-gating,
   quoted verbatim under *Target and status*).

**Not claimed:** that `ass:emergent-op` is discharged; that Problem F or B moved; that any
status label changed; that a constant-coefficient induced-action functional exists.

## Target and status

- **Edge:** `F.h2-relax-dynamical-connection`, gap F / chain 5, in `reports/graph/frontier.yaml`
  (pin re-verified this pass: sha1 `0e020cd1b9c157f8af011384a21c334f91e14254`).
- **Problem:** F. **Status/priority in the manuscript:** OPEN / CRITICAL PATH for the
  matrix-derived label. Live anchor (re-read this pass): appH L5098 "Problems~B, C, D and~F
  remain open." (the instance inside the paragraph *What the two preceding results imply for
  Problem F (conditional; not closure)*); `Problem~F remains open` occurs on 19 lines.
- **Original target:** the induced `LUV^2` curvature coefficient of the composite metric with
  a derived coefficient, i.e. discharging `ass:emergent-op` or replacing it by another derived
  ingredient (appH L5092-5095).
- **Dependencies:** the A gate — ch17 L671-676, verbatim: *"A derivation of B or F that still
  invokes Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A is."* So any positive
  F result here is **PROGRAMME-CONDITIONAL**, not `DERIVED`. Chain 4 stays PARKED.
- **Classification of this package:** the r1 headline (bounded no-go) is **retracted and
  corrected**; the corrected result is a **bounded positive datum** (a σ-running
  `LUV²(∂σ)²` coefficient coinciding with the recorded induced value at the minimum). It does
  **not** close anything. Problem F stays **OPEN / CRITICAL PATH**.
## Source reading

**Digest + targeted reads.** `scratch/digest.md` is compact and `make_digest --check` printed
`DIGEST CURRENT`, but the tree is permanently dirty (`dirty-chapters: yes`), so per the
standing rule the digest was treated as non-authoritative for line numbers and **every anchor
below was re-read against live bytes this pass**. Files read IN FULL: `review-r1.md` (43
lines), `proposal-r1.md` (481 lines, 4 chunks), `verify228_r1.py` (337 lines), `JOURNAL.md`
(r1), `scratch/gk228/cas_results.txt` and `scratch/gk228/a2_schur.py` (the A2 Check-3 model,
to adjudicate finding 5). Targeted reads: `chapters/ch03-matrix-action.tex` L205-254
(eq:Dmu-Phi L214-217, eq:Smicro L220-228, sign-correction note L233-237, eq:V L240-245),
L305-334 (eq:gauge-eom L317-327), L80-91 (ass:aux-metric L87-88);
`chapters/appH-microscopic-proofs.tex` L4920-4979 (the H2-fixed baseline; W_E^(1) display
L4946-4954; the no-condensate-derivative record L4957-4959; the composite-metric record
L4965-4979 incl. tr E L4972, conformal identity L4969, induced coefficient L4975-4977),
L5077-5098 (Problem-F implications; missing step L5092-5095); `chapters/ch17-agenda.tex`
L666-679 (A-gating L671-676); `chapters/ch08-heat-kernel.tex` L284-315 (ass:emergent-op
L287-294; rem:ch8-scaffold-vs-emergent L296-315); `chapters/ch04-vierbein-emergence.tex`
L22-31; `proposals/227-b-pstar-induced-action-wald-side/proposal-r2.md` L274-297 (the H1-H5
table). **No full scan is claimed** (no definition/assumption/scope/status change). r1
artifact pins re-verified: proposal-r1 `1173931e` (31,989 B), verify228_r1.py `de242bbe`
(18,514 B), output `7ba82056` (7,083 B), JOURNAL `f7cbef57` (8,957 B), review-r1 `baea7689`
(16,399 B) — all MATCH the dispatch.

## Research and reasoning

### 1. What the r1 truncation did (finding 1, the redo)

r1 expanded `Tr(W^†W)` with `Wsc = δ(ds·I + dP) − i r ε a` (L124) and read the blocks off the
`(ε, δ)` degrees. Because `Wsc` contains **no `P` at all**, its a-mixing is only `B₁`; the
`-i a P` coupling of the full `W` (L114, used only for the B1 "a enters algebraically" check)
never contributes to the mixing block. The proposal text (L133-144) described expanding the
full `W` and said the table "gives, exactly" — a text-implementation mismatch (finding 4).

The redo (`verify228_r2.py` Section G) scales **only the fluctuations** (`a → εa`, `P → πP`,
`dP → δdP`; `ds` stays fixed as the background condensate derivative) and extracts the
`(ε, π, δ)` coefficients of `Tr(W^†W)` for the **full** `W = ds·I + dP − i r a − i a P`. The
quadratic order in fluctuations is total degree `(ε+π+δ) = 2`, and the exhaustive class list
(check G2c) is exactly:

| class | vertex | powers of `Phibar` | derivatives |
|---|---|---|---|
| `(ε=2)` | a-block `r² Tr(a^†a)` | 2 | **none** |
| `(ε=1, δ=1)` | `B₁ = −i r Tr(dP^†a) + h.c.` | 1 | first order in `dφ, dσ` |
| `(ε=1, π=1)` | `B₂ = −i ds Tr(aP) + i ds Tr(aP)^*` | **0** | `dσ` (background), no `dφ` |

The a-block is **unchanged** by the full `W` (check G1: `-i a P` is cubic/quartic in `a`), so
C-c survives. `B₂` carries **zero powers of `r`** (check G2d) — this is the structural fact
the truncation destroyed. The truncation-detecting control G-CTRL1 fires: the r1 model
`Wsc_r1` contains no `P`, so its `B₂` vanishes identically.

### 2. The full Schur complement and the endomorphism channel

`O_a = r²·1` is algebraic (no principal symbol — C-f survives, check G1b), so the Gaussian
elimination is exact and the Schur correction to the φ-operator is
`δO = −(B₁+B₂)^† O_a^{-1} (B₁+B₂)`. The three channels (check H3):

- `B₁²/O_a ~ r²/r² = O(1)` — the r1 cancellation, **surviving restricted to `B₁`** (H1);
- `2B₁B₂/O_a ~ r·ds/r² = ds/r` — `r^{-1}` (H3b);
- `B₂²/O_a ~ ds²/r²` — `r^{-2}` (H3c). **This is new.**

The `B₂²` channel is computed by completing the square. Writing `a = X + iY`, `P = U + iW`
(real components), the `B₂`-restricted quadratic form is
`r²Σ(X²+Y²) + 2dsΣ(X[i,k]W[k,i] + Y[i,k]U[k,i])`, and the exact identity (check H4a)

```
r²Σ(X²+Y²) + 2dsΣ(XW + YU)  =  r²Σ[(X + ds·W^T/r²)² + (Y + ds·U^T/r²)²]
                               − (ds²/r²)Σ(U² + W²)
```

leaves the a-independent residual `−(ds²/r²)Tr(P^†P)` (check H4b). So the φ-operator gains
the **endomorphism** `δO = −(ds²/r²)·1` — a φ-mass insertion with **no derivatives of φ** —
with kernel `𝔞 = (ds²/r²)·1 ⪰ 0`, `tr 𝔞 = 32 ds²/r² > 0` (H4c; `B₂` injective on the
`B₂`-coupled components).

### 3. The `LUV^2` coefficient shift and the σ=0 match

The recorded mechanism (appH L4946-4954) makes the `LUV^2` coefficient **linear in the
endomorphism**: `W_E^(1) ⊃ −∫√g⁽⁰⁾[LUV²/(32π²)] tr[(1/6)R − E(Phibar)]`. With
`E_eff = E(Phibar) − (ds²/r²)·1`, the trace shifts by `+tr[(ds²/r²)·1] = +32 ds²/r²`, so

```
δW  =  −∫√g⁽⁰⁾ [LUV²/(32π²)] · 32 ds²/r²  =  −∫√g⁽⁰⁾ LUV² (∂σ)² / (π² r²) .
```

(check I1). This is a genuine `LUV²(∂σ)²`-type term with a condensate derivative — it
**reverses** the r1 no-go C-g/C-h and contradicts the reading of appH L4957-4959 /
rem:ch8-scaffold-vs-emergent *for the H2-relaxed class* (those records are about the
H2-**fixed** operator; the H2-relaxed elimination is a different object, which appH L5095
itself names as "not covered here").

At `σ = 0` the coefficient `−LUV²/(π²v²)` **equals** the recorded induced coefficient
`−N₀LUV²(∂σ)²/(32π²v²)` at `N₀ = 32` (check I2). But the coefficient runs as
`−LUV²/(π²(v+σ)²)` (checks I3, I4), so it is **not** the constant-coefficient induced EH term
of `ass:emergent-op`; it coincides with it only at the minimum. This is the honest shape of
the positive datum: the auxiliary-connection elimination is **not inert** — it generates a
`LUV²(∂σ)²` term with the `1/v²` structure — but the derived coefficient is σ-dependent and
the gauge-invariant completion is open.

### 4. The gauge question (the gatekeeper's required completion)

The class at r1 L251-259 requires "a gauge fixing and regulator that preserve scaffold
rotations". The `B₂` vertex `2 ds Im Tr(aP)` is **gauge-variant**: under `a → UaU^† − i(dU)U^†` (the law making `D_μΦ = ∂_μΦ − iA_μΦ`, ch03 L216, covariant under `Φ → UΦ`, ch03 L281-283), even the U(1) shift `a → a + c·1` changes `Tr(aP)` by `c·Tr(P) ≠ 0` (check J1).
So the gauge-fixing/ghost completion is a real requirement, not a formality.

Structural observation (stated, not machine-checked): in the pure-trace slice
`Phibar = rI` the gauge symmetry `Φ → UΦ` is **completely broken** — the stabilizer
`{U : rU = rI} = {1}` is trivial — so there is no residual gauge redundancy in the fluctuation
sector and no ghost arises from the auxiliary-`a` elimination (which is a plain Gaussian,
`a` having no kinetic term). **But** whether the `LUV²(∂σ)²` term survives a *manifestly
gauge-invariant* computation (background not fixed to pure trace, or a covariant effective
action) is **the #1 open step**: it is proven here **neither** to cancel **nor** to survive.
The disposition required by the gatekeeper ("either a gauge-invariant cancellation is proven,
or the coefficient shifts, or the no-go's scope must change") resolves as: **the coefficient
shifts** (a new term appears) **and the no-go's scope must change** (the headline is
retracted); the gauge-invariant-completion branch is left OPEN and is the next package's
target.

## Claim classification

| # | claim | class | r1 → r2 status |
|---|---|---|---|
| C-a | `eq:Smicro` has no kinetic term for `A_μ`; `A` enters only through `D_μΦ`, algebraically | **established** (ch03 L220-228, L214-217; corroborated ch03 L317-327, appH L5095) | unchanged |
| C-b | The `A_μ` EOM is the current-conservation identity `eq:gauge-eom`, not a wave equation | **established** (ch03 L317-327) | unchanged |
| C-c | a-block `= r² Tr(a^†a)`: derivative-free, curvature-free, 2 powers of `Phibar` | **established** (G1, G1b; exact symbolic, **full W**) | unchanged — survives the full-W redo |
| C-d | a-(dφ) mixing carries exactly 1 power of `Phibar` | **established RESTRICTED to `B₁`** (G2a, H3a) | **narrowed**: true for `B₁` only; the full block also has `B₂` |
| C-e | The Schur complement is independent of `v` and `σ` | **FALSE as stated for the full Schur**; **established for the `B₁` subsector** (H1 vs H2, H3b/c) | **corrected**: r1 stated it for the truncated `W`; the full Schur is σ-dependent |
| C-f | The a-determinant gives only a `ln LUV` volume term, `m²`-independent coefficient; no `(∂σ)²` at any order in `s` | **established** (r1 C1-C3; `O_a = r²·1` algebraic, G1b) | unchanged — the B₂ issue does not touch the a-determinant |
| C-g | **No `LUV⁴`/`LUV²`/`ln LUV` term with a condensate derivative is produced by relaxing H2** | **RETRACTED** — reversed by the B₂ channel (I1) | **retracted**: the H2-relaxed action gains `δW = −LUV²(∂σ)²/(π²(v+σ)²)` |
| C-h | The H2 relaxation does not discharge `ass:emergent-op` and supplies no replacement ingredient | **RETRACTED in the "cannot supply" direction**; corrected: the elimination **does** supply a σ-running `LUV²(∂σ)²` term (I1-I4) | **corrected**: supplies a datum, not a discharge |
| C-i | `tr E(σ) = 16λ(v²+4vσ+2σ²)` derived from `eq:V` | **established** (r1 A1; A2 Check-1 MATCH; appH L4972) | unchanged (by-product, no payload) |
| C-j | `√g R[g] = 6(∂σ)²/v² + div(…)` exactly for `g=(1+σ/v)²η` | **established** (r1 E1; A2 Check-2 MATCH; appH L4969) | unchanged (by-product, no payload) |
| C-k | `(1/(16πG_eff))·6(∂σ)²/v² = N₀LUV²(∂σ)²/(32π²v²)`; `= LUV²(∂σ)²/(π²v²)` at `N₀=32` | **established** arithmetic (r1 E2, E3; A2 Check-2 MATCH; appH L4975-4977) | unchanged (by-product, no payload) |
| C-l | Freezing `a` recovers the appH L4935 operator and the appH L4950-4951 `LUV²` coefficient | **established** (r1 D1/D2; structural) | unchanged |
| C-m | "The Schur correction is homogeneous of degree zero in `Phibar`" for a non-pure-trace condensate | **reclassified**: the vertex counting was **invalid as stated** (B₂ has zero `Phibar` vertices); restrict to the `B₁` sector or redo over the full block | **reclassified** (finding 2) |
| C-n | A propagating connection sector would change the outcome | **conjecture / mechanism** | unchanged |
| C-o | Any F-side result is `DERIVED` only after Problem A while `ass:dictionary` is invoked | **established** (ch17 L671-676) | unchanged |
| **C-p** | The full quadratic a-mixing block is exactly `{B₁, B₂}` (no further vertex at quadratic order) | **established** (G2c exhaustive class list) | **new** |
| **C-q** | `B₂` carries zero powers of `Phibar`; `B₂²/O_a` is an endomorphism `(∂σ)²𝔞/r²`, `𝔞 ⪰ 0`, `tr 𝔞 > 0` | **established** (G2d, H3c, H4a/b/c) | **new** |
| **C-r** | The H2-relaxed action gains `δW = −LUV²(∂σ)²/(π²(v+σ)²)` | **established** (I1; conditional on the class below and on the open gauge completion) | **new** |
| **C-s** | At `σ=0`, `δW` equals the recorded induced coefficient at `N₀=32` | **established** arithmetic (I2) | **new** |
| **C-t** | The `δW` coefficient runs with σ and matches the recorded constant value only at `σ=0` | **established** (I3, I4; K1) | **new** |
| **C-u** | The `B₂` vertex is gauge-variant; a gauge-invariant completion may cancel or shift the channel | **established** (gauge-variation, J1) + **unresolved** (the completion itself, J2) | **new** |

### Exact hypothesis class of the corrected result

The positive result **C-r/C-s/C-t** holds in the following class, and only in it:

> The Presentation-B action `eq:Smicro` (ch03 L220-228) with the potential `eq:V`
> (ch03 L240-245), on a **flat scaffold** `g⁽⁰⁾` satisfying `ass:aux-metric`, expanded about
> a smooth pure-trace background `Phibar = (v+σ)I` with `Abar = 0`, to **quadratic order in
> the fluctuations** `(P, a)`, with the internal connection `a_μ` **integrated exactly**
> (Gaussian, since it is auxiliary), at **one loop**, with a **proper-time regulator** of the
> form used at appH L4940-4945, and with the **recorded endomorphism-linear `LUV²`
> coefficient** (appH L4947-4951) taken as the heat-kernel mechanism. **The gauge-fixing and
> ghost completion is NOT performed**; the result is stated in the pure-trace gauge slice,
> where the gauge symmetry is completely broken (C-u).

Hypotheses **H1** (operator built from `g⁽⁰⁾`), **H3** (pure-trace condensate), **H4** (flat
scaffold) and **H5** (one loop) of the item-227 table remain **open**; this package relaxes
**H2 only**. The A-gating caveat applies verbatim to every positive claim here (ch17
L671-676): any F result invoking `ass:dictionary` is PROGRAMME-CONDITIONAL.

### Finding-5 record: the A2 Check-3 sector distinction

Recorded so the label collision cannot mislead future rounds (review-r1 finding 5). The A2
Check-3 helper (`scratch/gk228/a2_schur.py`) modeled the **Φ-fluctuation sector** with the
connection **frozen at `A = 0`** in the kinetic part (a2_schur.py L2-3, L13, L29-35); its
"`O_a` {0,2}" and "tadpole {1,3}" classes are the **eq:V Φ-fluctuation potential blocks**,
and its "literal vertex does NOT appear" refers to eq:V potential vertices. The vertex quoted
in the r1 proposal, `Tr(Phibar^† a^† a Phibar)`, is the **eq:Smicro kinetic a-a vertex**
`(−i a_μ Φ̄)^†(−i a_ν Φ̄) = Φ̄^† a_μ^† a_ν Φ̄` — the gatekeeper's re-derivation **confirms** its
ordering and 2-leg count. **A2 neither confirms nor refutes the connection-sector counting**;
the "not machine-checked" label on C-m was accurate for that reason. What must change about
C-m is the **B₂ gap** (finding 2), not A2's Φ-fluctuation classes.

### Ranked open avenues after the finding-1 redo (derivation-first)

Per the author directive of 2026-11-20, avenues whose success could yield positive
derivation-grade data for a named missing step rank above avenues whose only plausible outcome
is the same no-go in a further named class.

1. **[POSITIVE-AIMED, within-core, the direct continuation] The gauge-invariant completion of
   the B₂ channel.** The finding-1 redo produced a genuine `LUV²(∂σ)²` coefficient (C-r) whose
   survival under a manifestly gauge-invariant treatment is unresolved (C-u). Success criterion:
   prove (or disprove) that `δW = −LUV²(∂σ)²/(π²(v+σ)²)` survives a gauge-covariant
   elimination (e.g. a background-covariant effective action, or Faddeev--Popov with the
   completely-broken slice made explicit). This is derivation-grade for the Problem-F missing
   step (appH L5092-5095): a coefficient derived from the matrix theory supplying the
   `LUV²(∂σ)²`/`1/v²` structure. **This is the next package.**
2. **[GATED ON PROBLEM A] A genuine kinetic term for the internal connection.** Still the only
   route that changes the *outcome class* (a propagating sector gives `O_a` a principal symbol
   and a genuine Seeley--DeWitt expansion). **Corrected transferable datum for this gated
   route:** the "no principal symbol" datum **survives** (`O_a = r²·1` is algebraic, C-f/G1b),
   but the r1 "exact power counting (2 vs 1 `Phibar` vertices)" datum is **incomplete** — the
   full mixing has richer leg structure (`B₂` has zero `Phibar` vertices, C-q), so any
   Presentation-A computation must defeat the B₂ channel, not just the B₁ counting.
   *Classification: conjecture / mechanism (C-n). Not asserted to succeed.*
3. **[Recorded; "shown NOT to help" is now WITHDRAWN] Relaxing H3 — non-trace internal
   structure.** The r1 claim "shown NOT to help this question" (avenue 2 header) was based on
   the degree-zero vertex counting (C-m), which is **invalid as stated** (B₂ has zero `Phibar`
   vertices). Whether relaxing H3 helps is now **open**; it is not proposed as the next package
   (its only plausible near-term outcome is a further named class), so it ranks below the
   positive-aimed avenues 1-2 per the derivation-first rule.
4. **H4 (non-flat scaffold) and H5 (higher loops).** **Corrected rationale:** the r1 statement
   "neither creates a condensate-derivative term in the `LUV`-growing coefficients" addressed
   only the **a-determinant channel**, not the **Schur/endomorphism channel** (C-r). Whether H4
   or H5 modifies the B₂-channel coefficient is open; recorded at the bottom, not proposed.
5. **AV-4 (given-metric literature route).** EXCLUDED outright by the non-emergence hazard.
   Not proposed, not sketched.

**Upstream gating statement.** The named missing step of Problem F (appH L5092-5095) is gated
on Problem A through `ass:dictionary` for every route that would change the outcome class
(avenue 2). The positive-aimed avenue 1 (gauge-invariant completion of the B₂ channel) is
**within-core** and does **not** require new field content, but any positive F result it yields
remains PROGRAMME-CONDITIONAL while `ass:dictionary` is invoked.

## Proposed changes

**NO PAYLOAD this round.** The B₂ analysis produced a genuinely **new** coefficient
(C-r/C-s: `δW = −LUV²(∂σ)²/(π²(v+σ)²)`, coinciding with the recorded induced value at
`σ=0`), but it is **not yet derivation-grade for the named missing step**, for two reasons
that make an insert-only paragraph premature:

1. **The gauge-invariant completion is unresolved (C-u).** The `B₂` vertex is gauge-variant
   (J1); a gauge-covariant elimination may cancel or shift the channel. Inserting the
   coefficient into the manuscript now would record a value that the very next step (avenue 1)
   could remove or alter. The disciplined move is to resolve the gauge question **first** and
   insert only a settled coefficient.
2. **The coefficient runs with σ (C-t).** It matches the recorded constant induced coefficient
   only at `σ=0`; it is **not** a derivation of the constant-coefficient induced EH term of
   `ass:emergent-op`. A manuscript insertion would have to carry the σ-running caveat and the
   open-gauge caveat, i.e. it would be a conditional statement about an unresolved object —
   which the research-value rule discourages as a standalone submission.

The by-products (C-i, C-j, C-k) **remain no-payload**: they reproduce values already in the
manuscript (appH L4972, L4969, L4975-4977) and strengthen the evidence for those passages
without changing any statement.

**Anchor recorded for the follow-up payload** (so the work is not lost): the established
Problem-F scoped-status form in `chapters/appH-microscopic-proofs.tex` is
`Problems~B, C, D and~F remain open.` (appH L5098, the instance inside the paragraph *What the
two preceding results imply for Problem F (conditional; not closure)*; grep: 2 lines), and
`Problem~F remains open` occurs on 19 lines. A follow-up payload — **only after the gauge
completion (avenue 1) settles the coefficient** — would insert beside the L5092-5095
missing-step statement, be labelled conditional, keep the PROGRAMME-CONDITIONAL status while
`ass:dictionary` is invoked, add **no** new `\label` or `\cite`, and carry the σ-running and
gauge caveats verbatim.

## Verification scripts

| file | what it checks |
|---|---|
| `verify228_r2.py` | Sections G-K below. Run with `python -I verify228_r2.py`. |
| `verify228_r2_output.txt` | byte-identical stdout of that run (6,554 B). |

**Reproduction pack.**

```
cd proposals/228-f-h2-relax-dynamical-connection
python -I verify228_r2.py > verify228_r2_output.txt 2>&1
```

Expected invariant output (last line): `SUMMARY   pass=21  fail=0  controls fired=9`, with
`grep -c '^PASS' -> 21`, `grep -c '^CTRL-FIRED' -> 9`, `grep -c '^FAIL\|^CTRL-FAILED' -> 0`,
exit code 0, and the output **byte-identical on re-run** (`cmp` clean).

| section | checks | controls that must fire |
|---|---|---|
| G | G1/G1b a-block unchanged (full W); G2a `B₁`; G2b `B₂`; G2c exhaustive class list; G2d `B₂` has 0 powers of `r` | **G-CTRL1 DETECTS the r1 truncation** (`Wsc_r1` has no `P` → `B₂=0`), G-CTRL2 (degree sensitivity to `B₂`'s r-power) |
| H | H1 r1 `B₁`-only Schur σ-independent; H2 full Schur σ-**dependent** (r1 B4 fails); H3a/b/c channel r-powers `0,−1,−2`; H4a/b/c endomorphism via completing the square | H-CTRL1 (`B₂` with `r` kills the `r^{-2}` channel), H-CTRL2 (dropping `B₂²` hides σ-dependence) |
| I | I1 `δW = −LUV²(∂σ)²/(π²r²)`; I2 σ=0 match with the recorded induced term at `N₀=32`; I3 coefficient runs with σ; I4 series | I-CTRL1 (`N₀≠32` breaks the match), I-CTRL2 (constant-coefficient reading wrong) |
| J | J1 `B₂` vertex gauge-variant; J2 structural (complete breaking; gauge completion open) | J-CTRL1 (assuming `Tr(aP)` gauge-invariant is wrong) |
| K | K1 match at σ=0 / running elsewhere over the range; K2 full-Schur σ-derivative nonzero over the range | K-CTRL1 (match at σ≠0 detected), K-CTRL2 (σ-independence detected) |

Every control computes a **deliberately wrong** quantity (the r1 truncation, a wrong r-power,
a dropped channel, a wrong `N₀`, a gauge-invariance assumption, a σ≠0 match) and is asserted
to be **detected**; a control that fails to fire increments `FAIL`. Section K uses exact
`Rational` parameters over `v ∈ {0.3, 1, 1.3, 7.5, 100}`, `σ/v ∈ {−0.9, −0.1, 0, 0.31, 3}`
(both signs of σ). **G-CTRL1 is the truncation-detecting control required by the dispatch:**
it proves the r1-style extraction (`Wsc_r1`, no `P`) has `B₂ ≡ 0`, so the r1 B4 σ-independence
was an artifact of the truncation.

**Parameter-coverage caveat (item-117 lesson).** The checks are over the parameter ranges
listed in K1/K2; they are *not* a proof over all `(v, σ, λ)`. C-r is exact-symbolic for the
pure-trace class within the stated hypothesis class; the gauge completion is not computed.

**Not done:** no `payload_kit` guards, no `label_index.py` run, no `citecheck.py` run, no
scratch compile — because no payload is proposed. No citation is added; **no external
literature is cited or relied on anywhere in this package**, so nothing is marked "not
independently verified" for want of a fetch.

## Decisions Taken

1. **Redo Section B with the FULL `W` and report the complete mixing block (finding 1).**
   Reason: the review's BLOCKING finding; the r1 extraction used the truncated `Wsc`. The redo
   (Section G) is exhaustive (G2c) and machine-checked. *Alternative rejected:* resubmitting
   the r1 no-go with a caveat — rejected because the full-W computation **reverses** the
   headline, so a caveat would understate the result.
2. **Report the corrected result as a bounded POSITIVE datum, not as a closure.** Reason: the
   coefficient is σ-running (matches only at σ=0) and the gauge completion is open (C-u); the
   result does not discharge `ass:emergent-op`. *Alternative rejected:* claiming the induced EH
   term is derived — rejected, the coefficient is not constant and the gauge question is open.
3. **No payload.** Reason given under *Proposed changes*. *Alternative rejected:* shipping a
   conditional paragraph now — rejected because the gauge completion could remove the
   coefficient, making the insertion premature.
4. **Retract C-g/C-h, narrow C-d/C-e, reclassify C-m (findings 1-2).** Reason: the full-W
   computation falsifies them as stated. *Alternative rejected:* preserving the r1 classifications
   with scope notes — rejected, they are false for the full `W` and must be corrected.
5. **Record the finding-5 sector distinction explicitly.** Reason: the A2 Check-3 label
   collision (Φ-fluctuation sector vs connection sector) could mislead future rounds; the
   distinction is recorded under *Claim classification*.
6. **Rank the gauge-invariant completion of the B₂ channel as avenue 1 (positive-aimed).**
   Reason: the author directive of 2026-11-20 (derivation-first); it is the direct continuation
   of the new positive datum and is within-core. *Alternative rejected:* ranking the
   genuine-kinetic-term route (old avenue 1) first — rejected, it is gated on Problem A and
   changes the outcome class rather than advancing the new datum.

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger is claimed. The package (i) does not close a
critical-path problem, (ii) does not discharge `ass:emergent-op`, (iii) proposes no label or
scope change, and (iv) retracts a no-go and supplies a σ-running positive datum whose
gauge-invariant completion is open. Whether the gatekeeper regards the B₂-channel coefficient
(C-r) as breakthrough-grade is for the gatekeeper; this researcher does not inflate it, since
the coefficient is σ-running and the gauge completion is unresolved.

## Status-label recommendation

Re-derived from the current sources: Chapter 17 requires A, B, C, D1, E, F, G-derived and N at
the full-GR / matrix-derived scope. **Problem F stays OPEN / CRITICAL PATH**; `ass:emergent-op`
stays **assumed, not derived** (appH L5088). **Proposed label changes: NONE.**

## Author decision needed

**None.** The one structural question the result raises — whether a gauge-covariant completion
preserves or cancels the B₂-channel coefficient — is a *research* question (avenue 1), not an
author decision, and it is recorded as the next package rather than pursued here. No core
definition, assumption or scope statement is changed by this package.

## Remaining open step

To close the original target of Problem F, the missing step at appH L5092-5095 still requires
**discharging `ass:emergent-op`, or replacing it by another derived ingredient**. What this
package adds: the H2-relaxed auxiliary-connection elimination is **not inert** — it generates
`δW = −LUV²(∂σ)²/(π²(v+σ)²)` (C-r), which at `σ=0` equals the recorded induced coefficient
(C-s). What is still needed to turn this into a discharge or replacement:

1. **The gauge-invariant completion (avenue 1, the immediate next step):** prove or disprove
   that `δW` survives a manifestly gauge-covariant treatment (C-u). This is the gating step for
   the new datum.
2. A **constant** `LUV²(∂σ)²` coefficient (the running `−LUV²/(π²(v+σ)²)` is not the induced EH
   coefficient of `ass:emergent-op`, C-t), and
3. the operator built from the **composite** metric `g` rather than the scaffold `g⁽⁰⁾` (this
   *is* `ass:emergent-op`, i.e. hypothesis H1).

All remain gated on Problem A through `ass:dictionary` (ch17 L671-676) on every route that
would change the outcome class. Chain 4 stays PARKED.

## Special instructions for the gatekeeper

- **Scope limits.** C-r/C-s/C-t are bounded to the class stated under *Exact hypothesis class*.
  They must **not** be read as: a discharge of `ass:emergent-op`; a derivation of the
  constant-coefficient induced EH term; a no-go for Problem F in general; a statement about a
  propagating connection sector or about Presentation A; or a gauge-invariant result (the
  gauge completion is **open**, C-u); nor an exhaustive accounting of the new `LUV²(∂σ)²` content of the H2-relaxed action — the `2B₁B₂/O_a` cross channel (H3b) enters the φ-operator as a first-order-derivative part with coefficient `∂σ/r`, whose `LUV²` content under the full heat kernel (terms quadratic in the first-order coefficient, outside the recorded endomorphism-linear mechanism) is not analyzed and not excluded here; the avenue-1 package must compute the full coefficient.
- **Must not be asserted:** that `ass:emergent-op` is discharged; that the induced EH term is
  derived; that the B₂ channel survives gauge fixing; that Problem F or B moved; that any label
  changed; that the given-metric literature supplies anything usable.
- **Re-check first:** (i) the full-W extraction and the exhaustive class list G2c — the whole
  corrected result rests on `B₂` being present and having zero `Phibar` powers; (ii) the
  completing-the-square identity H4a and the endomorphism conclusion H4b — if the residual is
  not `−(ds²/r²)Tr(P^†P)`, C-r fails; (iii) the linearity of the recorded `LUV²` coefficient in
  the endomorphism (appH L4947-4951) — C-r uses it as the heat-kernel mechanism; (iv) the
  σ=0 arithmetic I2 (the `192/6=32` match).
- **The truncation-detecting control:** G-CTRL1 must fire (it proves the r1 extraction had
  `B₂ ≡ 0`). If it does not fire, the redo is not established.
- **Do not re-quote** the item-224 r1 "16 metric residuals" negative (ruled FALSE), the
  item-220 r1 "quadratic" framing (FALSE; the LINEAR framing is permanent; "quadratic order in
  the fluctuations" here is expansion-order language), or the item-226 unqualified smooth-class
  direct sum (proved FALSE).
- **Control integrity.** All 9 controls compute wrong quantities and are asserted detected; a
  non-firing control increments `FAIL`. Re-run with off-default parameters in Section K if you
  want teeth beyond the ranges listed.
- **Honest limitation.** The computation is at quadratic order in the fluctuations and treats
  the Gaussian elimination of `a` exactly; the gauge-fixing/ghost completion is **not**
  performed; terms beyond quadratic in `σ` and the full non-linear effective action were
  **not** computed.
