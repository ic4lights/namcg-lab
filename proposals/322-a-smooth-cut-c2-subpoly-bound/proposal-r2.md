# Proposal 322-a-smooth-cut-c2-subpoly-bound, round 2

**Round 2 is a correction round.** It applies the two findings of `review-r1.md`
(verdict `ACCEPT WITH REQUIRED REVISIONS | MILESTONE none | FLAGS none | PROGRESS first
| OPEN 0/0`) and re-verifies everything else. **No new claim, no new physics, no scope
change, no payload change.** `proposal-r1.md` is a pinned control target and is not edited;
this file supersedes it as the proposal document.

## Result

Round 1 established a rigorous **sub-polynomial (logarithmic-squared) growth bound** on the
first-order mean number `C_2(n)` for the **tanh smooth boundary cut** at fixed physical
width, uniform in the refinement at each fixed `(c,b)`. With `E_g = g[0]+g[N-1]` the
lattice-end data of `g[y]=(χ[y]-χ[y+m])^2`, `R = E_Dg+‖D²g‖_1` and
`Σ_k = Σ_p S_p/p^k + Σ_q T_q^fold/q^k`, the main theorem is

```
C_2(n)  ≤  (E_g²/2)·Σ_2  +  (R²(n+1)²/8)·Σ_4                                    (star)
```

and, for the tanh class (`R ≤ 16/(cn)`, so `R²(n+1)² ≤ 1024/c²` for `n≥1`),

```
C_2(n)  ≤  (35π²/48)·E_g²·ln²(n+1)  +  O(E_g² ln n)  +  K_0(c),    K_0(c) n-independent.
```

Because `E_g` is bounded uniformly in `n` for fixed `(c,b)`, the only `n`-growing factor is
`ln²(n+1)`, so `C_2(n) = O(ln² n)` under refinement: **sub-polynomial growth**. This is the
second disjunct of the success criterion of the target edge
`A.omega-eps-C2-spectral-bound-or-nonconvergence`.

**None of that changes in round 2.** The two corrections are confined to the proposal
document:

- **F1 (required).** The exponential rate quoted for `E_g` in §4 and in claim-table row 13
  was misstated as `E_g ~ e^{-(1-2b)/c}`. The correct tanh-asymptotic rate is
  **`E_g ~ e^{-2(1-2b)/c}`**, because `E_g = g[0]+g[N-1] = h[0]²+h[N-1]²` is a sum of
  **squares** of `h ~ e^{-(1-2b)/c}`. Applied at both locations (§R1 below). The error was
  conservative, non-load-bearing and never shipped.
- **F2 (recommended).** The "loose by seven orders …" wording was attributed to "appH L3206
  **and** frontier L5611"; that wording belongs to **frontier L5611** alone (§R2 below).

The payload is **byte-identical** to the round-1 pin and is integration-ready exactly as
pinned (re-verified this round, §Payload pins). The honest scope statements are unchanged:
this is a **chain sub-lemma** — not a proof of convergence, not an identification of a limit,
not a derivation of `ass:dictionary`, not a closure of Problem A. The edge-discharge call
remains the planner's and the author's.

## Target and status

**Problem.** A (infrared dictionary), problem-ledger appendix `sec:status-A`
(`chapters/appH-microscopic-proofs.tex` L12–24).

**Exact current status (re-read live this round, appH L15–24).** "Status: OPEN. Priority:
CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL. The target is
the Problem~A item of Section~`sec:ch17-done`: Assumption~`ass:dictionary` derived, or the
chains of the other critical-path problems re-derived without invoking it."

**Original target (ch17 L721–723).** "Problem~A: Assumption~`ass:dictionary` is derived, or
the chains of the other items are re-derived without invoking it. Renaming the same map does
not meet this item." Gating (ch17 L688–693): "A derivation of B or F that still invokes
Assumption~`ass:dictionary` is DERIVED only after Problem~A is."

**Chosen edge.** `reports/graph/frontier.yaml` chain-4, edge
`A.omega-eps-C2-spectral-bound-or-nonconvergence`, `rank_post331: 1`,
`state_post331: "untried (UNCHANGED) - OPEN"`. Its `requires_symbols`: "a bound on `C_2` —
an upper or lower bound, a convergence proof, or a sub-polynomial growth result — under
refinement, for the smooth cut, OR a derivation that none holds". This package supplies the
**second disjunct** for the tanh smooth cut.

**Unchanged from round 1.** The edge, its rank, its `requires_symbols`, the dependencies
consumed (item-228 closed form, item-229 smooth-cut extension, item-231 G-reduction /
triangle bound / reflection identity / weight bounds / `D²(h²)` identity) and the comparison
against the two sibling edges are as stated in `proposal-r1.md` §"Target and status", which
round 2 does not re-open. The one sentence that round 2 *does* change there is the F2
attribution (§R2).

**DERIVED or PROGRAMME-CONDITIONAL.** The result is an established derivation (rigorous
identities and inequalities, machine-verified). Problem A remains **PROGRAMME CONDITIONAL /
OPEN**: `ass:dictionary` is not derived. The payload closes with "PROGRAMME CONDITIONAL" and
states "nothing here closes Problem~A".

**Discrepancies flagged.** None material, unchanged from round 1. The V10 fitted exponents
differ from item-229's recorded values at some `(b, range)`; this is fit-range sensitivity
on a sequence item-229 itself records as non-monotone (appH L3158), and the theorem is
exponent-independent.

## Source reading

**digest + targeted reads. No full scan.** Protocol 3(c) remains **not triggered**: round 2
changes no definition, no assumption, no scope statement and no status passage — it changes
two sentences of a proposal document and re-runs the round-1 verification.

Read live this round (the tree is dirty solely with the accepted, build-verified ordinal-231
integration, so every anchor-critical item was read from live bytes, not from the digest):

- `chapters/appH-microscopic-proofs.tex` L3204–3210 (the item-231 closer at L3206 and the
  insertion anchor at L3208) — read in full for the F2 attribution check and the anchor.
- `chapters/appH-microscopic-proofs.tex` L3147–3168 (item-229 smooth profile; the
  separation rule `m=max(1,round(bn))` at L3168; the fitted-exponent record at L3158).
- `reports/graph/frontier.yaml` L5596–5620 and L44 (the `post331_note` at L5611 carrying
  the "loose by seven orders" wording; the `post331_bookkeeping` at L44).
- `chapters/ch17-agenda.tex` L683–762 (the gating sentence at L691–693; H/I/J optional at
  L705; the completion criterion L713–751 with its eight critical-path items A, B, C, D1,
  E, F, G-derived, N at L720–751, and the Problem A item at L721–723) — read live to
  re-derive the critical-path list in §Status-label recommendation.
- `reports/graph/frontier.yaml` searched for "seven orders": the phrase occurs at L44 and
  L5611 only, and **nowhere in `chapters/appH-microscopic-proofs.tex`** — the fact that
  decides F2.
- `reports/graph/frontier.yaml` searched for "transfers to the gating": the phrase occurs
  at L44, L61 and L5579 (quoting review-r4 L201), **not** at L5612 — so §Remaining open
  step cites review-r4 L201 via the frontier, not a frontier line I had not checked.
- Every file in the package folder, and `review-r1.md` in full.

No unreadable files. No manuscript file was read for anything other than verification; none
was edited.

## Round-2 corrections

### §R1 — F1: the `E_g` exponential rate (required correction)

**Location 1 — `proposal-r1.md` §4, L179–181.** Original text (verbatim, with the document's
own line breaks):

```
For `b<1/2` and small `c`, `χ` approaches its endpoint values only exponentially away from
the ramp, giving `E_g ~ e^{-(1−2b)/c}` (tanh asymptotics; a **strengthening**, not
load-bearing — the sub-polynomial conclusion needs only `E_g` bounded in `n`).
```

Replaced by the reviewer's Corrected-snippet text (review-r1.md L73), with the unicode minus
signs rendered as ASCII hyphens for consistency with the document's existing style (the
brief permits this; the substance is unaltered):

```
For `b<1/2` and small `c`, `χ` approaches its endpoint values only exponentially away from
the ramp, so `h=χ[y]-χ[y+m] ~ e^{-(1-2b)/c}` and hence
`E_g = g[0]+g[N-1] = h[0]²+h[N-1]² ~ e^{-2(1-2b)/c}` (tanh asymptotics; a
**strengthening**, not load-bearing — the sub-polynomial conclusion needs only
`E_g` bounded in `n`).
```

**Location 2 — `proposal-r1.md` claim-table row 13, L279.** Original:

```
| 13 | `E_g ~ e^{-(1−2b)/c}` exponentially small in `1/c`, `b<1/2` | established derivation (tanh asymptotics); strengthening, not load-bearing |
```

Replaced by (exponent only; the class cell is unchanged — see Decisions Taken, item 3):

```
| 13 | `E_g ~ e^{-2(1-2b)/c}` exponentially small in `1/c`, `b<1/2` | established derivation (tanh asymptotics); strengthening, not load-bearing |
```

Equivalently `O(exp(-2(1-2b)/c))`, matching `c2_tanh_bound_322.py` L33, which already stated
the correct rate — so the correction restores internal consistency of the package.

**Coverage check.** `proposal-r1.md` contains the string `e^{-(1−2b)/c}` **exactly twice**
(L180 and L279) and no other occurrence of any `…2b…` exponent; this is asserted by check
V6d of `f1_rate_check_322r2.py`. There is therefore no third location to correct.

**Payload: no change, and none possible.** The shipped payload says only that the end data
"is exponentially small in \(1/c\) for \(b<1/2\), because \(\chi\) approaches its endpoint
values only exponentially away from the ramp" — a rate-free statement that is correct as
written. Checks V6/V6b confirm the sentence is present verbatim and that the only `e^{...}`
expressions anywhere in the payload are the two phase factors
`e^{\mathrm i q\theta}` and `e^{\mathrm i q\theta(1+m/2)}`. **The payload is untouched and
stays byte-identical.**

### §R2 — F2: attribution of the "loose by seven orders" wording (recommended)

**Location — `proposal-r1.md` L73–77.** Original:

```
It outranks position 2 (`A.omega-eps-compact-support-profile-fixed-width`,
`attempted-partial`; residual = the growth **rate** of the item-231 bound, which appH
L3206 and frontier L5611 record as "loose by seven orders … settles boundedness and says
nothing about the growth rate" — a sharpening of a statistic of an object the integrated
text records as carrying no rate data, deprioritized by the derivation-first clause) and
```

Replaced by (attribution tightened to frontier L5611 alone; what appH L3206 actually records
is stated in its place):

```
It outranks position 2 (`A.omega-eps-compact-support-profile-fixed-width`,
`attempted-partial`; residual = the growth **rate** of the item-231 bound, which frontier
L5611 records as "loose by seven orders … settles boundedness and says nothing about the
growth rate" — appH L3206 records the non-convergence, the non-identification of the limit
and the boundary/interior dichotomy, not that looseness — a sharpening of a statistic of
an object the integrated text records as carrying no rate data, deprioritized by the
derivation-first clause) and
```

**Verification of the finding, from live bytes (not copied from the review).**

- `reports/graph/frontier.yaml` **L5611** (`post331_note`) contains verbatim: "it is loose by
  seven orders of magnitude (C_2/bound between 2.864e-09 and 2.112e-08), so it settles
  boundedness and says nothing about the growth rate". The same wording appears at L44
  (`post331_bookkeeping`).
- `chapters/appH-microscopic-proofs.tex` contains the string "seven orders" **nowhere**
  (searched the whole file).
- appH **L3206** does record, verbatim: "The result above is a bound on \(C_2\) uniform in
  the refinement, not a proof of convergence of \(C_2(n)\) to a continuum value, and it does
  not identify the limit"; and the dichotomy: "The dichotomy between cut families is
  therefore located in the boundary data of \(g\) at the two lattice ends, and not in the
  smoothness class of the cut".

The reviewer's F2 is therefore correct as stated, and the replacement is accurate to the
live sources.

## Research and reasoning

### The F1 rate, re-derived independently (not copied from review-r1)

This is the only new mathematics in round 2, and it is a *verification* of a corrected
statement, not a new result. Script: `f1_rate_check_322r2.py`; output:
`output_f1_rate_r2.txt` (EXIT=0, "All F1 rate checks passed.", "Done (V0-V6).").

**Setup.** `χ[y] = χ̄(y/n)` with `χ̄(x) = (1 − tanh((x − 1/2)/c))/2`, `m = max(1, round(bn))`,
`N = n − m`, `h[y] = χ[y] − χ[y+m]`, `g = h²`, `E_g = g[0] + g[N-1]`.

**Step 1 — exact logistic form (V0, verified symbolically to `0` by sympy).** With
`u = (x − 1/2)/c`, `1 − tanh(u) = 2/(e^{2u} + 1)`, hence exactly

```
χ̄(x) = 1/(exp(2(x-1/2)/c) + 1).
```

This form is used for all numerics because the `(1 − tanh)/2` form cancels to ≈9·10⁻⁹
relative at the arguments here (V0n measures exactly that residual and attributes it to the
reference form, not to the rewrite).

**Step 2 — the two ends.** Write `A = e^{-1/c}`, `B = e^{-(1-2b)/c}`. For `0 < b < 1/2`,

```
χ̄(0) = 1/(1+A),    χ̄(b) = 1/(1+B),    χ̄(1-b) = B/(1+B),    χ̄(1) = A/(1+A),
```

the last two by the exact reflection `χ̄(1-x) = 1 − χ̄(x)` (V0b, symbolic `0`). Hence,
**exactly** (V1, symbolic `0`):

```
h[0]   = χ̄(0) - χ̄(b)   = (B - A)/((1+A)(1+B)),
h[N-1] = χ̄(1-b) - χ̄(1) = (B - A)/((1+A)(1+B)),
```

so **both lattice ends carry the same leading factor**. Dividing by `B`:

```
h[0]/B = (1 - A/B)/((1+A)(1+B)) = (1 - e^{-2b/c})/((1+A)(1+B)),
E_g/B² = 2(1 - e^{-2b/c})² / ((1+A)²(1+B)²)  →  2(1 - e^{-2b/c})².
```

**The decisive point the round-1 text missed:** the term `A = e^{-1/c}` is *not* negligible
against `B = e^{-(1-2b)/c}` — their ratio is `A/B = e^{-2b/c}`, which is `O(1)` at fixed
`b` and small `c`. Dropping it is precisely what produced the wrong exponent.

**Consequences (both asserted).**
(i) `E_g ~ e^{-2(1-2b)/c}` with the `O(1)` prefactor `2(1-e^{-2b/c})²`.
(ii) `E_g/e^{-(1-2b)/c} = B·(E_g/B²) → 0`, so the round-1 statement is not merely loose but
false as an asymptotic equivalence.

**Measured (V2), at the two `c` values the review names, `m/n = b` exactly, `n = 10⁶`:**

| `c` | `b` | measured `E_g/e^{-2(1-2b)/c}` | prefactor `2(1-e^{-2b/c})²` | residual-corrected | dev/resid |
|-----|-----|------------------------------|-----------------------------|--------------------|-----------|
| 0.1 | 0.05 | 0.79889903 | 0.79915280 | 0.79888305 | +2.0·10⁻⁵ |
| 0.1 | 0.1 | 1.49418162 | 1.49529014 | 1.49415175 | +2.0·10⁻⁵ |
| 0.05 | 0.05 | 1.49534990 | 1.49529014 | 1.49529009 | +4.0·10⁻⁵ |
| 0.05 | 0.1 | 1.92748503 | 1.92740837 | 1.92740793 | +4.0·10⁻⁵ |

The measured ratio matches the derived residual-corrected prediction `2(1-e^{-2b/c})²/((1+A)²(1+B)²)`
to **4·10⁻⁵**, i.e. the *entire* deviation from the bare prefactor is accounted for by the
`O(e^{-1/c})` denominator derived in Step 2. This independently confirms the reviewer's
formula `2(1-e^{-2b/c})²` — it is not copied: the derivation above is carried out from the
profile definition, and the residual factor is predicted, not fitted.

**Refinement (V3), on the actual lattice `m = max(1, round(bn))`:**

| `(c,b)` | n=2⁸ | n=2¹² | n=2¹⁶ | n=2¹⁹ | prefactor |
|---------|------|-------|-------|-------|-----------|
| (0.1, 0.05) | 0.910127 | 0.805286 | 0.799281 | 0.798875 | 0.799153 |
| (0.05, 0.1) | 2.590480 | 1.961967 | 1.929545 | 1.927615 | 1.927408 |

The deviation collapses by more than 100× from `n=2⁸` to `n=2¹⁹` and is `< 10⁻³` at `n=2¹⁹`
in both cases. It is **not monotone** (it changes sign between `n=2¹⁶` and `n=2¹⁹` at
`(0.1,0.05)`), because it is the sum of a positive `O(e^{-1/c})` residual (the
`(1+A)²(1+B)²` denominator) and a negative `O(1/n)` offset from `(N-1)/n = 1-b-1/n` and
`round(bn)`; the two cross. The script asserts collapse, not monotonicity.

**Refutation of the round-1 rate (V4).** `E_g/e^{-(1-2b)/c}` over
`n = 2⁸, 2¹², 2¹⁶, 2¹⁹`:

| `(c,b)` | ratios |
|---------|--------|
| (0.1, 0.05) | 1.123·10⁻⁴, 9.938·10⁻⁵, 9.864·10⁻⁵, 9.859·10⁻⁵ |
| (0.1, 0.1) | 5.842·10⁻⁴, 5.060·10⁻⁴, 5.015·10⁻⁴, 5.013·10⁻⁴ |
| (0.05, 0.05) | 2.897·10⁻⁸, 2.310·10⁻⁸, 2.279·10⁻⁸, 2.277·10⁻⁸ |
| (0.05, 0.1) | 2.915·10⁻⁷, 2.208·10⁻⁷, 2.171·10⁻⁷, 2.169·10⁻⁷ |

All four tend to **0**, decreasing with `n` in every case (V4c also confirms the two
candidate rates differ by exactly the factor `e^{-(1-2b)/c}`, to 10⁻¹²).

**Load-bearing status (V5), unchanged.** The sub-polynomial conclusion needs only
"`E_g` bounded uniformly in `n` for fixed `(c,b)`" (claim 11), proved from `χ ∈ [0,1]`
without using the rate. V5 re-measures `E_g ≤ 2` over `c ∈ {0.05,0.1,0.25,0.5}`,
`b ∈ {0.05,0.1,0.2}`, `n ∈ {16,…,4096}` (sup over the grid `2.73·10⁻²`). The rate is a
strengthening only, exactly as round 1 stated.

**Character of the error (as the review records it).** Conservative: the true `E_g` is
*smaller* than claimed, and `E_g` enters the bound as `E_g²` in an upper bound, so the
round-1 statement over-stated `E_g` and loosened nothing that was proved. Non-load-bearing:
the theorem uses the *measured* `E_g` at every grid point, never the asymptotic rate.
Never shipped: the payload carries no exponent (V6/V6b).

### Everything else

Unchanged from `proposal-r1.md` §"Research and reasoning" §§1–10 and re-verified by the
gatekeeper at round 1; round 2 re-runs the package's own script rather than re-deriving it
(§Verification scripts). The gatekeeper's independent re-derivations (two-fold Abel identity,
envelope, tanh-class bounds, U-L2, `K_2 = 35π²/48`, the `1024/c²` fix, `Σ_4`
n-independence) stand and are not restated here.

**Literature checked vs not verified.** No external literature is required or used. The
quasi-free comparison machinery named in the SME runner-up lead (arXiv:2612.27574) remains
**not used and not independently verified**, as in round 1. No citation is added.

## Claim classification

Unchanged from round 1 except row 13, whose exponent is corrected.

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
| 11 | `E_g` bounded uniformly in `n` for fixed `(c,b)` | established derivation (§4, V8; re-measured r2 V5) |
| 12 | `C_2(n)=O(ln²n)` sub-polynomial at fixed `(c,b)` | **established derivation (main result)** |
| 13 | `E_g ~ e^{-2(1-2b)/c}` exponentially small in `1/c`, `b<1/2` | established derivation (tanh asymptotics); strengthening, not load-bearing |
| 14 | V10 fitted growth exponents | **numerical measurement, conditional** (not proof; fit-range sensitive; §9) |
| 15 | Sharp-region tension (does the dictionary consume smoothed regions?) | unresolved (separate edge `next_3`; appH L3164 conditional) |
| 16 | Convergence of `C_2(n)` + identification of the limit | unresolved (next step feeding `ass:dictionary`) |
| 17 | Derivation of `ass:dictionary` (Problem A target) | unresolved (this package does not address it) |

**Row 13, classification.** Established *derivation* is the correct class for the corrected
statement: §R1 derives it from the profile definition with three algebraic identities verified
symbolically to zero, and the numerics confirm it to 4·10⁻⁵ against a *predicted* residual.
It remains a strengthening, not load-bearing (V5).

**Round-2 additions, classified.** The three algebraic identities (logistic form, reflection,
`h[0] = (B-A)/((1+A)(1+B))`): **established identities** (sympy `simplify → 0`). The
measured ratios and the residual agreement: **numerical measurement** supporting the
established statement, not itself a proof. Nothing in round 2 is a conjecture or an input.

## Proposed changes

### Manuscript: none

**No manuscript file is changed in round 2.** The round-1 payload is unchanged and remains
the only proposed manuscript edit: one purely additive insertion into
`chapters/appH-microscopic-proofs.tex`, spliced **before** the unique anchor

```latex
\paragraph{Overall sign of the tree-level transfer of the quartic term on a constant background (not closure).}
```

at appH PRE line 3208 (byte offset 476668, preceded by `CRLF CRLF`), yielding payload POST
lines 3208–3229. The full payload text, the anchor verification, the byte accounting and the
right-margin analysis are exactly as given in `proposal-r1.md` §"Proposed changes", which
round 2 does not restate or alter. **The integrator must re-verify the anchor against the
live tree at integration time.**

### Proposal document: two sentences (the whole of round 2)

`proposal-r1.md` is a pinned control target and is **not** edited, so each correction is
carried in this file as a before/after pair in §R1–§R2. In the table below, **File** is where
the corrected text now lives and **Anchor** is the original passage in `proposal-r1.md` that
it replaces.

| # | File | Anchor (quoted boundary) | Change |
|---|------|--------------------------|--------|
| 1 | `proposal-r2.md` §R1 | `proposal-r1.md` L179–181, from "For `b<1/2` and small `c`" to "bounded in `n`)." | rate corrected to `e^{-2(1-2b)/c}`, with the `h`-level rate stated first |
| 2 | `proposal-r2.md` §R1 | `proposal-r1.md` L279, claim-table row 13 | exponent corrected, class cell unchanged |
| 3 | `proposal-r2.md` §R2 | `proposal-r1.md` L73–77, from "It outranks position 2" to "derivation-first clause) and" | attribution tightened to frontier L5611; what appH L3206 records stated in its place |

**What is kept.** Everything else in `proposal-r1.md` stands as written and is superseded
only by the existence of this file. No equation of the theorem is edited, removed or
replaced. `proposal-r1.md` itself is **not modified** (pinned control target; see §Supersession).

**Stale passages elsewhere.** None. The correction does not touch the payload, so no
manuscript passage becomes stale, and the two scope statements that bear on the insertion
(appH L3165 item-229 self-description; appH L3206 item-231 self-description) remain accurate
for the reasons given in `proposal-r1.md`.

## Verification scripts

All under `proposals/322-a-smooth-cut-c2-subpoly-bound/`. Re-run with `python -I`
(isolated mode; deterministic).

| script | size / sha256 | what it checks | round |
|--------|---------------|----------------|-------|
| `f1_rate_check_322r2.py` | 14689 B / `e5b8cbebca1299dd00c58d95b682f22db1594bcf3512c201e8894577ba081243` | **new in round 2.** V0/V0b/V1 three algebraic identities, symbolically (sympy → `0`) and numerically; V2 corrected rate + derived residual; V3 refinement convergence on the lattice; V4 refutation of the round-1 rate; V5 `E_g ≤ 2` (rate-free load-bearing claim); V6 payload rate-freeness and package-internal consistency | r2 |
| `c2_tanh_bound_322.py` | 26378 B / `ac202e6394c488242f41f64a0138fba4df1a77a05be3fae906cff71c99a0d893` | V0 analytic vs numeric eigendecomposition; V1–V4 exact identities; V5–V7 weight bounds; V8 tanh-class derivative + end-data bounds; V9 main theorem at all 54 grid points; V10 growth measurement; V11 counterexample teeth | r1, re-run r2 |
| `make_payload_r1.py` | 8678 B / `369965866c37cfdd07c2ff882cd3507bd83ed1eab73a88d2826eeadc2c9732d3` | payload guards + positive controls + escape-survival + canonical splice + out-of-repo compile certificate | r1, re-run r2 |
| `diag_overfull_322.py` | 3490 B / `816976a549ff97a63d10831aad64372bd6225e4c725684c7c6c22f5fceb0d352` | baseline-vs-spliced Overfull \hbox localization, out-of-repo | r1 (not re-run; the certificate covers the same claim) |

Captures (r1 captures are **not** overwritten; the r2 captures are new files):

| file | sha256 | size | note |
|------|--------|------|------|
| `output_math_r2.txt` | `fee0ce29d3af98b2b84a8114139cace6afe7515e9388ce79083e6d1ece310c6d` | 4694 B | **byte-identical to `output_r1.txt`** — the math script is deterministic and unchanged |
| `output_payload_r2.txt` | `e8a4e94d8d8e5dace9111a01ec020a64e33f15310f3a887ae517c85573f87722` | 3740 B | **byte-identical to `output_payload_r1.txt`** — the generator re-run reproduces the certificate exactly |
| `output_f1_rate_r2.txt` | `aa365e78a4e058df6256c3792493aa842721c41d8fc59dbf7cda97e9d19c4baf` | 4975 B | new: the F1 rate verification |
| `output_r1.txt`, `output_payload_r1.txt`, `output_diag_overfull.txt` | (see §Supersession) | | unchanged r1 captures |

### Reproduction pack

```
# 1. Math verification (round-1 script, re-run).  EXPECT: EXIT=0,
#    "All assertions passed.", "Done (V0-V11).", and output byte-identical to
#    output_r1.txt / output_math_r2.txt.
cd C:/Users/redgi/Projects/namcg-lab@gpu
python -I proposals/322-a-smooth-cut-c2-subpoly-bound/c2_tanh_bound_322.py
```

Invariant outputs: V9 `OK at all 54 grid points`; `C_2/(star) in [2.803e-04, 7.066e-03]`;
`C_2/explicit in [2.964e-12, 4.896e-08]`; `K2 = 35 pi^2/48 = 7.1966`; V11(a) sharp `R=4.000e+00`
with `(star)` growing `1.1e+04→7.2e+05`; V11(b) compact `E_g=0.000e+00`, `explicit=1.5916e+05`;
V11(c) `C_2^end/(E_g^2 ln^2 n)` in `7.1e-4…3.2e-3`.

```
# 2. Round-2 F1 rate verification.  EXPECT: EXIT=0, "All F1 rate checks passed.",
#    "Done (V0-V6).", and every line prefixed OK (no FAIL).
python -I proposals/322-a-smooth-cut-c2-subpoly-bound/f1_rate_check_322r2.py
```

Invariant outputs: `V0 … [sympy simplify -> 0]` ×3; `V0n … worst rel 8.96e-09`;
`V1n … max ABS diff 2.50e-16`; V2 table with `dev/resid` `+2.00e-05, +2.00e-05, +4.00e-05,
+4.00e-05`; V3 `|dev| < 1e-3 at n=2^19` (`2.78e-04` and `2.07e-04`); V4 ratios all `< 1e-3`
and decreasing; V5b `sup E_g … 2.7311e-02 <= 2`; V6d `exactly twice`.

```
# 3. Payload generator + out-of-repo compile certificate.  EXPECT: EXIT=0, "CERT PASS",
#    and output byte-identical to output_payload_r1.txt / output_payload_r2.txt.
python -I proposals/322-a-smooth-cut-c2-subpoly-bound/make_payload_r1.py
```

Invariant outputs: `PRE … sha1 f4f130e1… 1811292 B`; `anchor unique at byte 476668
(line 3208)`; `INS sha1 fc706a40… 3210 B CRLF=22`; `payload guards: CLEAN`; all
`CTRL-FIRED` / `CTRL322-FIRED` lines and `CTRL322-PASS` (the negative control must NOT fire);
`escape-survival … (201 backslashes, item-144 guard)`; `POST sha1 57a9dbf0… 1814502 B`;
`anchor PRE line 3208, POST line 3230`; `payload POST lines 3208-3229`;
`Overfull hbox: total 1, > 2.0pt 0, max 0.245pt`; `Output written: 712 pages`;
probes `1 / 1 / 3`; `git diff --check rc=0` with the trailing-space control `FIRED`;
`scratch trees removed: True`; `CERT PASS`; `PAYLOAD sha256 3de49b2d…`;
`SPLICE sha256 cec23738…`.

**Note for the integrator.** `make_payload_r1.py` writes `appH-spliced-r1.tex` into the
proposal folder by design (line 178–179). The round-2 re-run therefore rewrote that file;
it was backed up before the run and verified **byte-identical** afterwards (`cmp` clean,
sha256 `cec23738…`, 1,814,502 B). Only its mtime changed.

**Parameter coverage / teeth (item-117 lesson), unchanged.** The theorem grid is
`n∈{32,64,128,256,512,1024}`, `c∈{0.1,0.25,0.5}`, `b∈{0.05,0.1,0.2}` (54 points), with the
three V11 counterexample teeth. The round-2 script adds coverage in the *rate* direction:
four `(c,b)` pairs × four refinement sizes for the corrected rate, the refutation of the
round-1 rate at the same four pairs, `E_g ≤ 2` over 12 `(c,b)` pairs × 8 sizes, and a
symbolic (not merely numeric) check of the three identities. The V2 tolerance is set against
a *predicted* residual factor, not fitted, and V2b separately reports the deviation from the
bare prefactor (7.4·10⁻⁴) so a reader can see both.

## Supersession pin table

`proposal-r1.md` is a pinned control target and was **not** edited. Every round-1 artifact
was hashed live at the start and end of round 2. **All ten are unchanged.**

| r1 artifact | sha256 | size (B) | status |
|-------------|--------|----------|--------|
| `proposal-r1.md` | `bd9f272f354c8d0779c072bb72802679bd74ce6925732e6068ba19d4cf2c5c6c` | 41537 | UNCHANGED (matches the dispatch pin) |
| `review-r1.md` | `2d00df313a7356cfcba6d617094f06d97b35efc355df6e6fc295e92ce884132b` | 16803 | UNCHANGED (matches the dispatch pin) |
| `c2_tanh_bound_322.py` | `ac202e6394c488242f41f64a0138fba4df1a77a05be3fae906cff71c99a0d893` | 26378 | UNCHANGED |
| `make_payload_r1.py` | `369965866c37cfdd07c2ff882cd3507bd83ed1eab73a88d2826eeadc2c9732d3` | 8678 | UNCHANGED |
| `diag_overfull_322.py` | `816976a549ff97a63d10831aad64372bd6225e4c725684c7c6c22f5fceb0d352` | 3490 | UNCHANGED |
| `payload_src_r1.tex` | `4e603445a9664c9eb12b33af3f4c08679d129a5db39b2e3a1f6c9b393016e310` | 3186 | UNCHANGED |
| `appH-spliced-r1.tex` | `cec237385f46ac44a11174ac63998359b809878ebb04d7066b739647171f226f` | 1814502 | UNCHANGED (rewritten byte-identically by the generator re-run) |
| `output_r1.txt` | `fee0ce29d3af98b2b84a8114139cace6afe7515e9388ce79083e6d1ece310c6d` | 4694 | UNCHANGED |
| `output_payload_r1.txt` | `e8a4e94d8d8e5dace9111a01ec020a64e33f15310f3a887ae517c85573f87722` | 3740 | UNCHANGED |
| `output_diag_overfull.txt` | `23533f3c5e7c28559f363db8626652f14987223d3f03efd1b6f67d27e0904007` | 1204 | UNCHANGED |

New in round 2 (additive only): `f1_rate_check_322r2.py` (14689 B), `output_f1_rate_r2.txt`
(4975 B), `output_math_r2.txt` (4694 B), `output_payload_r2.txt` (3740 B).

**Supersession statement.** `proposal-r2.md` supersedes `proposal-r1.md` as the proposal
document for package 322. The supersession is *correction-only*: the theorem, the payload,
the claim classes and every scope statement are carried forward verbatim, and the only
semantic changes are the two sentences of §R1–§R2.

## Payload pins

Re-verified this round by re-running `make_payload_r1.py` (output `output_payload_r2.txt`,
byte-identical to the round-1 capture):

| quantity | value | check |
|----------|-------|-------|
| PRE (live `chapters/appH-microscopic-proofs.tex`) | 1,811,292 B, sha256 `21f9e956…`, sha1 `f4f130e1…`, CRLF 10836, bare LF/CR 0, no BOM | matches the r1 pin and the generator's internal pin |
| anchor | unique (count 1), byte offset 476668, line 3208, preceded by `CRLF CRLF` | generator assert |
| INS (CRLF payload) | **3,210 B**, sha256 `3de49b2de9925e36fe7d849485589865fa1795bb9c732c0f35785f5f8b5f4156`, sha1 `fc706a40…`, CRLF 22 | matches the r1 pin |
| byte accounting | 1,811,292 + 3,210 = **1,814,502** | generator assert `len(post)==len(pre)+len(pay)` |
| POST (spliced) | **1,814,502 B**, sha256 `cec237385f46ac44a11174ac63998359b809878ebb04d7066b739647171f226f`, sha1 `57a9dbf0…` | equal to `appH-spliced-r1.tex` |
| certificate | `CERT PASS`, `rc=[0,0,0,0]`, 0 undefined references, 0 undefined citations, 0 multiply-defined, `bibtex Warning--: 0`, Overfull hbox total 1 / **>2.0pt 0** / max 0.245pt, **712 pages**, probes 1/1/3, `git diff --check rc=0` with the control FIRED | matches the r1 certificate line for line |
| guards | `payload guards: CLEAN`; **23** kit `CTRL-FIRED` and **22** `CTRL322-FIRED` positive controls fired (3 forbidden-text defects, 8 token pins, the process-language override teeth and the prose round-trip); the single `CTRL322-PASS` negative control did **not** fire; escape-survival **201 backslashes** | matches the r1 record (counts recounted from `output_payload_r2.txt`) |

**The payload is byte-identical to the round-1 pin and is integration-ready exactly as
pinned. F1 required no payload change and made none.**

## Decisions Taken

1. **Apply the reviewer's Corrected snippet verbatim, with unicode minus signs rendered as
   ASCII hyphens.** Reason: the brief permits the rendering and the document already uses
   ASCII hyphens overwhelmingly (544 vs 65 occurrences of U+2212 in `proposal-r1.md`), and
   the corrected exponents read consistently as `e^{-(1-2b)/c}` / `e^{-2(1-2b)/c}`. The
   substance is unaltered: same symbols, same order, same parenthetical. Rejected: keeping
   U+2212 (mixed with the ASCII minus already present in `e^{-`, i.e. internally
   inconsistent within one expression).
2. **Re-derive the F1 rate independently rather than reproduce the review's measurement.**
   Reason: the dispatch requires independent confirmation. The derivation (§R1) is carried
   out from the profile definition and yields the reviewer's prefactor `2(1-e^{-2b/c})²`
   *and* an additional `O(e^{-1/c})` residual factor `1/((1+A)²(1+B)²)` that the review does
   not state; the measured ratio matches the residual-corrected prediction to 4·10⁻⁵, which
   is a sharper check than the review's. Rejected: copying the review's numbers (would not
   be independent, and would have missed the residual).
3. **Correct only the exponent in claim-table row 13; leave the class cell unchanged.**
   Reason: minimal-change discipline — F1 names the exponent, and the existing class
   ("established derivation (tanh asymptotics); strengthening, not load-bearing") remains
   accurate for the corrected statement, now backed by an independent derivation. Rejected:
   annotating the class cell with "re-derived in round 2" (a non-required edit that would
   enlarge the diff beyond the finding).
4. **Do not add the `b→0` prefactor-degeneracy observation to the corrected text.** The
   prefactor `2(1-e^{-2b/c})²` vanishes as `b→0⁺`, and at `b=0` the separation rule
   degenerates to `m=1` (adjacent sites) where the end data is `O(1/n)`, not exponentially
   small. Reason to keep it out of the snippet: the brief requires the snippet as given and
   forbids new claims or scope change. It is recorded here instead, as a scope remark: the
   stated asymptotic is for `b` fixed in `(0,1/2)`, which is the range the family actually
   uses — the manuscript's smooth-cut records use `b = 0.05, 0.1, 0.2` (appH L3158) and this
   package's grid uses `b ∈ {0.05,0.1,0.2}`. **No payload change follows**: the payload's
   rate-free sentence is about the tanh class at the separation rule `m=max(1,round(bn))`
   and asserts no exponent. Rejected: widening the snippet to carry the `b→0` caveat (new
   content, out of scope for a correction round).
5. **Do not re-run `diag_overfull_322.py`.** Reason: it is unchanged, the gatekeeper already
   re-ran it at round 1 (base >2pt 0, splice >2pt 0), and the round-2 compile certificate
   independently re-establishes `>2.0pt 0` on the same bytes. Re-running would cost two
   `pdflatex` passes for no new information. Rejected: re-running for completeness (the
   certificate already covers the claim, and the r1 capture is honestly labelled pre-fix).
6. **Record the generator's rewrite of `appH-spliced-r1.tex` explicitly.** Reason: the
   script writes that file by design, so a re-run touches it even though the content is
   identical; a reader comparing mtimes would otherwise see an unexplained change. Backed up
   before the run, `cmp`-verified after. Rejected: silently overwriting (hides the fact) or
   refusing to re-run the generator (the dispatch requires it).
7. **Carry forward the round-1 scope statements without restating them in full.** Reason:
   they are unchanged and the gatekeeper has them in `proposal-r1.md`; restating risks
   drift. The load-bearing ones are repeated in §Result and §Special instructions where the
   verdict depends on them.

## Milestone assessment

**No milestone trigger claimed; PROGRESS unchanged from round 1.** Round 2 is a correction
round: it applies two minor findings, adds an independent verification of one of them, and
re-verifies the certificate chain. It derives no new result about `C_2`, closes no step of
the first-order Gaussian chain, and does not touch `ass:dictionary`. The round-1 assessment
stands verbatim: a rigorous growth bound for the smooth cut is a gating **sub-lemma** of the
first-order Gaussian chain, derived from the matrix (lattice) theory without new unsupported
inputs, but it is not the matrix-to-dictionary map, does not prove convergence, and does not
close Problem A or the edge (discharge is the planner's/author's call). Prior `C_2`-bound
packages (317, 318, 321) were each `MILESTONE none`. No trigger 2/3/4/5 applies.

## Status-label recommendation

**None. No manuscript status, priority or completion label is changed or proposed.**

Critical-path list re-derived from ch17 L713–751 and the problem-ledger appendix: the label
*Completed infrared derivation (matrix-derived)* requires all of **A, B, C, D1, E, F,
G-derived, N** DERIVED (ch17 L720–751); H, I, J are optional within their scopes (ch17
L705; CLAUDE.md rule 1). This package touches no item's label. Problem A remains
**OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL** (appH L16–17,
re-read live). Round 2 changes no label and proposes none.

**For the planner's record only (not a manuscript label, not proposed by me):** the frontier
edge `A.omega-eps-C2-spectral-bound-or-nonconvergence` is `state_post331: untried`. Round 1
supplied a sub-polynomial growth result satisfying the second `requires_symbols` disjunct;
round 2 changes nothing about that. Whether the bound **discharges** the edge is the
planner's and author's call, exactly as routed in round 1. No frontier edit and no label edit
is made by this package.

## Author decision needed

**None.** Round 2 changes no definition, assumption, scope statement, status passage,
priority or completion label; it introduces no core change and makes no critical-path
dependency optional. The only open call — whether the sub-polynomial bound discharges the
frontier edge — is a planner/author planning decision, not a manuscript
label/scope/core change, and is not flagged here.

Two author-gated questions are carried from round 1 and from the round-1 review, **not
engaged or resolved by this package**: (i) the protocol-3(a) literal full scan is
UNDISCHARGED and re-pinned to ordinal 232, with the substitute protocol and the
chunked-scan-agent-vs-substitute decision open; (ii) the D1 / G-derived versus D / G naming
discrepancy between CLAUDE.md rule 1 / Chapter 17 and the problem-ledger appendix.

## Remaining open step

Unchanged from round 1. This bound is a sub-lemma in the first-order Gaussian chain; it does
**not** close Problem A's original target (`ass:dictionary` derived, or the chains re-derived
without it). What would still be needed:

1. **Convergence + identification of the limit** of `C_2(n)` (the bound gives growth, not a
   limit). This is the continuum question and "the next step that would actually feed
   `ass:dictionary`", recorded as a lead on `A.omega-eps-continuum-regulator`.
2. **Sharp-region admissibility** — whether `ass:dictionary` consumes smoothed regions
   (appH L3164, conditional). Separate edge `A.omega-eps-admissible-regions-reading`
   (`next_3`).
3. **The gating matrix-to-modular map** — the derivation of `ass:dictionary` (route (a)) or
   re-derivation of the chains without it (route (b)). None of the three is addressed by this
   package, and per review-r4 L201 (quoted verbatim at frontier L44 and L61) none of the
   `C_2`-bound avenues
   "transfers to the gating matrix-to-modular map."

Round 2 adds no new open step and closes none.

## Special instructions for the gatekeeper

**Scope limits — what must NOT be asserted from this package:**

- That `C_2(n)` **converges**, or that a **limit** is identified. The result is an upper
  bound on growth (`O(ln²n)`), explicitly "not a proof of convergence and not an
  identification of a limit."
- That the **edge is discharged/closed/consumed**, or any frontier state change. Discharge
  is the planner's/author's call.
- That **Problem A** is advanced toward DERIVED, or that `ass:dictionary` is derived. The
  payload states "nothing here closes Problem~A"; the bound is a chain sub-lemma.
- That the bound is **tight**. (star) is loose by ≈140–3600×, the explicit form by
  ≈10⁷–10¹¹×; it "settles the growth class, not the rate".
- That the result is **uniform in `c`**: `K_0(c)=128/c²·Σ_4` blows up as `c→0`; the
  sub-polynomial conclusion is at each **fixed** `(c,b)`.
- That it applies to the **sharp** cut, to `b_2≠0`, or beyond first order.
- **New in round 2:** that the corrected rate `E_g ~ e^{-2(1-2b)/c}` is *load-bearing*, or
  that anything in the theorem depends on it. It does not (V5): the theorem uses the measured
  `E_g`. Also that the round-2 derivation is anything other than a verification of a
  corrected statement — it adds no new theorem.
- **New in round 2:** that the asymptotic holds at `b=0`. The prefactor
  `2(1-e^{-2b/c})²` vanishes there and the separation degenerates to `m=1`; the stated rate
  is for `b` fixed in `(0,1/2)` (Decisions Taken, item 4).

**What to re-check:**

- **F1 itself.** The three algebraic identities of §R1 are asserted symbolically (`sympy
  simplify → 0`) and numerically; re-derive `h[0] = (B-A)/((1+A)(1+B))` independently and
  confirm that dropping the `A = e^{-1/c}` term is what produces the round-1 exponent. The
  residual factor `1/((1+A)²(1+B)²)` is my addition to the review's statement — check it, or
  disregard it if you prefer the bare prefactor (V2b reports that comparison too).
- **The tolerances.** V2 asserts agreement to 1·10⁻³ against a *predicted* residual; the
  measured agreement is 4·10⁻⁵. V3 asserts collapse of `|dev|` by >100× and `< 10⁻³` at
  `n=2¹⁹`, deliberately **not** monotonicity (the deviation changes sign; §R1 explains why).
  If you consider the non-monotonicity a defect in the argument, the explanation is the
  crossing of the `O(e^{-1/c})` residual against the `O(1/n)` offset.
- **F2.** Verify from live bytes that "seven orders" occurs in `reports/graph/frontier.yaml`
  (L44, L5611) and nowhere in `chapters/appH-microscopic-proofs.tex`, and that appH L3206
  records the non-convergence, the non-identification of the limit and the dichotomy.
- **The pins.** That every r1 artifact is unchanged (§Supersession), that INS is
  `3de49b2d…` / 3,210 B and POST `cec23738…` / 1,814,502 B, that the generator re-run
  reproduces both byte-identically with `CERT PASS`, and that `appH-spliced-r1.tex` is
  byte-identical despite the generator rewriting it.
- **The math script.** `output_math_r2.txt` is byte-identical to `output_r1.txt`, so the
  round-1 V0–V11 verification is reproduced exactly by the unchanged script.
- That **no manuscript file** is touched by round 2 (`git status` shows the same three
  modified tracked files as before this round: the accepted ordinal-231 integration in
  `chapters/appH-microscopic-proofs.tex`, plus `reports/graph/frontier.yaml` and
  `reports/ledger.md`, none of them edited here).

**Not claimed:** any status/priority/completion change; any definition/assumption/scope
change (protocol 3(c) not triggered); any convergence, limit, discharge, or Problem-A
closure; any new theorem. Spacetime remains emergent throughout (lattice matrix-model
statement only).