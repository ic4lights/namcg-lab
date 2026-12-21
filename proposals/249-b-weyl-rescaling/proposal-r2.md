# Proposal 249-b-weyl-rescaling, round 2

*Round 2 — revision of round 1, addressing `review-r1.md` (ACCEPT WITH REQUIRED
REVISIONS). Exhaustive list of changes from `proposal-r1.md`: (1) **Step 5
rewritten** (MAJOR-1): the `G_eff` identification is re-routed through the
`Z` convention — the manuscript's own route, appH L5505–5509 (route (a) of the
review's RESEARCHER-DECISION) — the Euclidean `R[g]` coefficient is stated with
its correct negative sign, `eq:W-EH` is quoted in its actual Lorentzian form
with its no-sign-until-specified caveat, and the "established" label is
replaced by a conditional one; (2) **`a_2` → `a_1`** at the three sites naming
the heat-kernel coefficient (Result; H2; H5 — MINOR-1 flagged the first and
last, the middle carried the identical slip); (3) the **Result** and
**Claim classification** entries for the `G_eff` values are qualified to name
the `Z`-convention route and the declared condition `G_eff>0`; (4) round-2
records added (**Source reading** re-pin paragraph; **Author decision needed**
pointer to D7; **Decisions Taken** D7 row; **Special instructions** round-2
audit-trail bullet). `verify_249.py` is untouched and
was re-run this round (`python -I`): exit 0, output byte-identical to
`verify_249_output.txt` (21/21 PASS, 8/8 controls fire); its docstring still
points at `proposal-r1.md`, which remains on disk and is superseded by this
file for the reasoning. MINOR-2/O1 (appH L5497): no action, per the review.
All other text is byte-stable.*

## Result

The Weyl-rescaling replacement of the flat scaffold metric `g^(0)=η` by the
physical (conformal) metric `g=(1+σ/v)²η` in the scaffold one-loop action has
been carried out explicitly and verified by machine (21 sympy checks, 8 live
positive controls, all pass). The computation establishes the conformal-identity
chain, in four Euclidean dimensions with `Ω=1+σ/v`:

```
R[g=Ω²η] = −6 ΔΩ / Ω³,          √g = Ω⁴,
√g R[g]  = −6 Ω ΔΩ = 6 (∂Ω)² − 3 Δ(Ω²),
∫ √g R[g] = (6/v²) ∫ (∂σ)²      (up to the total derivative −3Δ(Ω²)).
```

Feeding this into the `Λ_UV²` curvature term of the scaffold one-loop action
(the displayed `W_E^(1)`, appH L5478–5486), with the operator built on `g`
(`ass:emergent-op`), the trace over the 32 real fluctuation components giving
`tr[(1/6)R·𝟙₃₂]=(16/3)R` and `(16/3)·6=32=N₀`, yields the `(∂σ)²` coefficient

```
− N₀ Λ_UV² (∂σ)² / (32 π² v²),
```

and the identifications `1/(16π G_eff) = N₀ Λ_UV²/(192 π²)` (i.e.
`1/G_eff = N₀ Λ_UV²/(12π)`, `A=1/(12π)`), which reproduce the induced
Einstein–Hilbert coefficient and the `eq:Z-sigma` term `−3/(4π G_eff v²)`
(the factor 2 from the Euclidean `(1/2)Z` kinetic convention; the
identification is made through the `Z`-convention matching of Steps 5–6,
under the declared condition `G_eff>0` (H7), not by a direct Euclidean
`R`-matching). This matches the already-integrated statements — appH
L5497–5511, the Chapter 8 remark `rem:ch8-scaffold-vs-emergent`, and the
Chapter 17 identification paragraph — term by term.

The computation is a heat-kernel (`a_1`) calculation, so — per ch03 L366–370,
"Every later heat-kernel formula is a calculation *within* Presentation B,
contingent on the dictionary" — it inherits the contingency on
`ass:dictionary` (Problem A, author-parked). It also assumes `ass:emergent-op`,
the conformal relation `eq:repairII-trace`, the flat-scaffold assumption
`ass:aux-metric`, the one-loop truncation, and the restriction of the Φ-block to
the conformal sector at `Ā=0`. Two scoping conclusions follow:

1. **The strong reading of the item-248 conjecture C11 is refuted.** C11 was
   "a Weyl-rescaling computation would supply the `(∂σ)²` induced term *without*
   `ass:emergent-op`" (item-248 `proposal-r1.md` L244, tagged
   conjecture/mechanism, unworked). On the flat scaffold `R[g^(0)]=0`, so the
   scaffold operator produces no `Λ_UV²(∂σ)²` term; the substitution
   `g^(0)↦g` *is* the content of `ass:emergent-op`. Performing the substitution
   cannot derive the assumption it embodies. The weak reading holds: the
   computation supplies the term *conditional on* `ass:emergent-op`.
2. **For Problem B the computation supplies a candidate specified map
   `g^(0)↦g` in the conformal sector only.** It does not derive the fixed-volume
   tensor-block stationarity `δS_D=0`. Per ch17 L131–137 a result holding only
   for conformal fluctuations "must be flagged as such, because the tensor block
   is not conformal," and "a conformal-only derivation is a sub-case and leaves
   B OPEN." Problem B remains OPEN.

No status label is changed; no problem is closed.

## Target and status

**Problem** — B, replica Ward identity, `chapters/appH-microscopic-proofs.tex`
`sec:status-B` (L2199).

**Ledger label (appH L2202–2205, verbatim):** "Status: OPEN. Priority:
CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is
established, but the stationarity condition for the tensor block is not
derived."

**Original target / missing step (appH L2225–2234, verbatim):** "Derive from the
microscopic dynamics the entanglement-stationarity condition `δS_D=0` for the
allowed fixed-volume variations, and establish the area contribution and its
relation to the *emergent* metric without presupposing that metric or the
fluctuation split of Chapter 5. For variations of the auxiliary scaffold, the
replica insertion computes a response to `g^(0)_μν`; relating it to the emergent
metric still requires a specified map between them. Problem B therefore remains
open, although the fixed-algebra first-law identity is established."

The clause this package addresses is the last one — "relating it to the emergent
metric still requires a specified map between them." The package supplies a
candidate conformal-sector map and verifies the induced-coefficient chain that
such a map produces.

**Chapter 17 completion criterion (ch17 L121–137):** closure requires (i)
fixed-volume variations of the tensor (non-conformal) block from the microscopic
action, (ii) "a specified map `g^(0)↦g`," and (iii) no use of an already-existing
metric. "A conformal-only derivation is a sub-case and leaves B OPEN." This
package addresses clause (ii) in the conformal sector only; it does not address
clause (i).

**Chapter 17 caveat (ch17 L671–676, verbatim):** "Problems A and E are not placed
in this sequence. Each removes a premise (Assumption `ass:dictionary` and
Assumption `ass:lorentzian`) that several items above use, so either may be
attacked at any point. A derivation of B or F that still invokes
Assumption `ass:dictionary` is DERIVED only after Problem A is." And the
"finished" criterion (ch17 L696–710): "DERIVED means no remaining assumed premise
in the claimed chain, so a chain that still uses Assumption `ass:dictionary`, …
does not qualify"; Problem B as a lemma requires "the derivation does not invoke
Assumption `ass:dictionary`."

**Classification: PROGRAMME CONDITIONAL** (not DERIVED). The result is a
conditional, conformal-only computation contingent on `ass:dictionary` (via the
heat-kernel framework), `ass:emergent-op`, and the conformal relation. It is a
sub-case of the B criterion, not its closure.

**Dependencies.** This is item-248's avenue 1 (JOURNAL §6), identified there as
the item-247 gatekeeper's avenue (2) and the upstream-gating step for Problem B.
It feeds Problem F (`ass:emergent-op` discharge) and Problem A (`ass:dictionary`,
author-parked). Upstream gating: B's DERIVED status requires Problem A first
(ch17 L674–676).

## Source reading

Digest + targeted reads. `scratch/digest.md` was read for navigation but its
freshness was **not** relied on (the tree is dirty; `make_digest --check` is
vacuous here — every anchor was re-pinned by sha1 before use; pins in
`JOURNAL.md` §1). Targeted reads, all re-verified this round:

- appH L2199–2243 — Problem B ledger entry (label, missing step, stationarity
  criterion).
- appH L5452–5566 — the paragraph "Which metric the scaffold one-loop action
  induces (conditional; not closure)" (L5454–5495), the replacement paragraph
  (L5497–5511), and the scaffold `(∂σ)²` paragraph (L5513–5555).
- ch17 L120–149 — Problem B and C completion criteria.
- ch17 L660–714 — attack order, the `ass:dictionary`/Problem A caveat, the
  "finished" criterion.
- ch08 L255–324 — `ass:emergent-op` (L287–294) and
  `rem:ch8-scaffold-vs-emergent` (L296–315).
- ch03 L344–371 — `ass:dictionary` definition and the heat-kernel contingency
  (L366–370).
- ch17 L185–259 — `lem:psi-sigma`, `eq:repairII-trace`, the identification
  paragraph, `eq:Z-sigma`.
- `scripts/label_index.py ass:dictionary` — definition site and use sites.
- `reports/ledger.md` item-248 block; `proposals/248-f-coupled-phi-a-hessian/JOURNAL.md`
  §6 (avenue ranking) and `proposal-r1.md` L244 (C11).
- `reports/sme-scout-20261220-2316.md` — read header + ranked routes. Its six
  routes target a **different** B edge (Bessel pair-sum / flat-cone monodromy,
  T1/T2/T3); the report itself states at L16 that this route "discharges no
  clause of Problem B's missing step." It was therefore **not** followed for this
  target; it does, however, corroborate the ch17 DERIVED-gating on Problem A.

No full scan is claimed (no definition, assumption, scope statement or status
passage is changed).

**Round 2 re-verification.** File hashes re-pinned before use, unchanged from
`JOURNAL.md` §1: `appH` `13063fed…`/1,400,946 B, `ch17` `76e2d8bf…`/39,763 B,
`ch08` `0bfbb4c6…`/17,305 B; HEAD `58e69ae`. Re-read in full because the
revised Step 5 and the `a_1` corrections quote or rely on them: appH
L5452–5566 and L2195–2244; ch17 L118–150, L185–264, L658–715; ch08 L30–45,
L100–179, L200–229, L283–317, L352–371; ch03 L340–375; item-248
`proposal-r1.md` L236–251 (C11 record). Every manuscript anchor quoted by this
proposal, changed or unchanged, was re-checked verbatim against the live tree
this round; no line number was relied on from memory. Of the round-1
navigation reads listed above, the C11 record was re-verified directly
(item-248 `proposal-r1.md` L244); the `reports/ledger.md` item-248 block,
item-248 `JOURNAL.md` §6, the sme-scout report and the `label_index.py` run
were not re-read — none is quoted by the revised text. `verify_249.py`
re-run: exit 0, output byte-identical to the saved file.

## Research and reasoning

### Setup

Scaffold `g^(0)=η` (flat, `ass:aux-metric`, held fixed). Physical (conformal)
metric `g_μν=(1+σ/v)²η_μν=Ω²η_μν` with `Ω=1+σ/v` (`eq:repairII-trace`, an input;
from the vierbein/Repair II construction, conditional on `ass:nondeg`). In four
Euclidean dimensions `det(Ω²η)=Ω⁸`, hence `√g=Ω⁴`.

### Step 1 — conformal Ricci identity (established, machine-verified)

For `g=Ω²η` in `d=4`,
`R[g] = −6 ΔΩ/Ω³`. Verified symbolically for `σ=a·x₁²+b·x₁x₂` with `v` symbolic,
and on five concrete σ including harmonic (`x₁²+2x₂x₃−x₄²`, `x₁x₂x₃x₄`) and
non-harmonic (`x₁²+x₂²`, `x₁³`, `r²`) cases. The two-dimensional analogue
`R=−2ΔΩ/Ω³+2(∂Ω)²/Ω⁴` and the unit 2-sphere value `R=+2` fix the curvature
convention (R>0 on spheres).

### Step 2 — density identity (established)

`√g R[g] = Ω⁴·(−6ΔΩ/Ω³) = −6ΩΔΩ`. Since `Δ(Ω²)=2ΩΔΩ+2(∂Ω)²`, we have
`3Δ(Ω²)=6ΩΔΩ+6(∂Ω)²`, hence `−6ΩΔΩ = 6(∂Ω)²−3Δ(Ω²)`. Thus
`√g R[g] = −6ΩΔΩ = 6(∂Ω)² − 3Δ(Ω²)`, where `−3Δ(Ω²)` is a pure divergence.

### Step 3 — integral identity (established)

With `Ω=1+σ/v`, `∂Ω=∂σ/v`, so `6(∂Ω)²=(6/v²)(∂σ)²`. Up to the total derivative:
`∫√g R[g] = (6/v²)∫(∂σ)²`.

### Step 4 — feed into the one-loop action (established given the hypotheses)

The scaffold one-loop action's `Λ_UV²` curvature piece (appH L5480–5486) is
`−∫d⁴x√g^(0)(Λ_UV²/32π²)tr((1/6)R[g^(0)]−E(Φ̄))`. Building the operator on `g`
(`ass:emergent-op`) replaces `R[g^(0)]` by `R[g]`; the trace over the 32 real
components gives `tr[(1/6)R·𝟙₃₂]=(32/6)R=(16/3)R`. The `R[g]` piece is therefore
`−(Λ_UV²/32π²)(16/3)∫√g R[g] = −(Λ_UV²/6π²)∫√g R[g]`. Using Step 3,
`(16/3)·6=32=N₀`, this equals `−N₀Λ_UV²(∂σ)²/(32π²v²)` — the coefficient quoted
at appH L5507. The scaffold contrast is exact: on the flat scaffold
`R[g^(0)]=0`, and `trE(σ)=16λ(v²+4vσ+2σ²)` contains no `(∂σ)²` (appH
L5502–5505), so the scaffold operator supplies no `Λ_UV²(∂σ)²` term.

### Step 5 — `G_eff` matching (conditional; via the `Z` convention)

Step 4 gives the replacement's Euclidean `R[g]` coefficient as `−Λ_UV²/(6π²)`,
so a direct matching of the `R` coefficient to a positively normalized
Einstein–Hilbert term would return `1/(16πG_eff)=−Λ_UV²/(6π²)`, negative. No
direct `R`-matching is licensed at this point. The present chain's
Einstein–Hilbert matching statement, `eq:W-EH` (ch08 L209–213), is the
*Lorentzian* matching `W_L⊃(1/(16πG_eff))∫d⁴x√(−g)R_L`, defined "after
continuation," and ch08 L214–216 states it "supplies no physical value or
sign until the sector data, thresholds, counterterms, and continuation are
specified and evaluated"; ch08 L151–153 likewise defers: "Wick rotation and
the Euclidean-to-Lorentzian sign are applied only after the weighted sector
sum is specified." A Euclidean `R`-matching would instead require an
Euclidean-signature Einstein–Hilbert sign convention that no passage of the
chain states — precisely the continuation datum ch08 defers.

The identification is therefore made through the `(∂σ)²` coefficient, which
the Euclidean computation fixes directly. appH L5505–5509: building the
operator on `g` (`ass:emergent-op`) gives `−N₀Λ_UV²(∂σ)²/(32π²v²)`, "which
is the induced term of `eq:Z-sigma` with `1/(16πG_eff)=N₀Λ_UV²/(192π²)`."
The mechanism is the `Z` convention: `eq:Z-sigma` (ch17 L245–253) reads
`Z=2N−3/(4πG_eff v²)`, and in the Euclidean `(1/2)Z(∂σ)²` kinetic convention
(appH L5538) its induced term contributes
`(1/2)·(−3/(4πG_eff v²))·(∂σ)² = −3(∂σ)²/(8πG_eff v²)`. Both coefficients
are negative; matching them, `3/(8πG_eff v²)=N₀Λ_UV²/(32π²v²)`, gives
`1/(16πG_eff)=N₀Λ_UV²/(192π²)` (appH L5509), i.e. `1/G_eff=N₀Λ_UV²/(12π)`
and `A=1/(12π)` in `eq:Geff-structure` (ch08 L222–228). Step 6 verifies the
same identification at the `Z` level.

The identification is conditional on (H7): reading the induced term as the
Einstein–Hilbert normalization of `eq:W-EH` with a positive
`1/(16πG_eff)` requires the continuation and the conformal (ghost) sign, and
ch17 L233–236 declares `G_eff>0` "a declared condition (Chapter 8, Problem
F), not a derived result."

### Step 6 — `Z` matching (established, with a stated convention)

`eq:Z-sigma` reads `Z=2N−3/(4πG_eff v²)`, with the kinetic term written in the
Euclidean convention `(1/2)Z(∂σ)²` (appH L5538). The replacement's Euclidean
`(∂σ)²` coefficient is `−N₀Λ_UV²/(32π²v²)`; halving-inverted (the `(1/2)`
convention) gives `Z_ind=−N₀Λ_UV²/(16π²v²)`. And
`−3/(4πG_eff)=−3·(N₀Λ_UV²/12π)/(4π)=−N₀Λ_UV²/(16π²)`, so
`Z_ind=−3/(4πG_eff v²)`, the `eq:Z-sigma` term. The factor 2 is the Euclidean
`(1/2)Z` convention.

### Step 7 — Chapter 17 cross-check (established; sign is a declared condition)

ch17 L229–240 states `√(−g)R=−6Ω□Ω=6(∂Ω)²` up to a total derivative and that
this "adds to the Lagrangian `+3(∂σ)²/(8πG_eff v²)` if the Einstein–Hilbert term
has the form of `eq:W-EH` with `G_eff>0`; that sign of `G_eff` is a declared
condition (Chapter 8, Problem F), not a derived result." The magnitude
`3/(8πG_eff v²)=N₀Λ_UV²/(32π²v²)` matches the Euclidean coefficient of Step 4;
the sign difference is the Euclidean/Lorentzian convention plus the conformal
(ghost) sign, which ch17 declares a condition. The two statements are consistent.

### Hypothesis class (what the result assumes)

- **(H1) `ass:emergent-op`** (ch08 L287–294): the fluctuation operator is built
  from the emergent metric `g`, not the scaffold `g^(0)`. Discharging this is
  Problem F.
- **(H2) `ass:dictionary`** (ch03 L345–364), via the heat-kernel/Presentation-B
  framework. The computation is a heat-kernel `a_1` calculation; ch03 L368–370
  makes every such formula contingent on the dictionary. Problem A (author-parked).
  This is the dispatch's ch17 caveat: a derivation of B invoking `ass:dictionary`
  is DERIVED only after Problem A.
- **(H3) `eq:repairII-trace`** (input C10): the conformal relation
  `g=(1+σ/v)²η`, from the vierbein/Repair II construction, conditional on
  `ass:nondeg`.
- **(H4) `ass:aux-metric`**: the flat scaffold `g^(0)=η`, held fixed.
- **(H5) One-loop truncation**: the `Λ_UV²` term from the heat-kernel `a_1`.
- **(H6) Conformal-sector restriction**: the Φ-block at `Ā=0`,
  `Φ̄=(v+σ)𝕀` (no tensor/`A_μ` fluctuations).
- **(H7) `G_eff` sign**: `G_eff>0` is a declared condition (Problem F), not derived.

Under (H1)–(H7) the computation gives the `(∂σ)²` coefficient and the
`G_eff`/`Z` matching. Spacetime remains emergent throughout: `g` is the emergent
conformal factor of the scaffold, not a fundamental metric.

### What would upgrade it

To upgrade toward Problem B's DERIVED status: (a) derive `δS_D=0` for the
fixed-volume variations of the tensor (non-conformal) block from the microscopic
action (ch17 L134–137; the appH missing step) — the primary missing step, not
addressed here; (b) specify the full map `g^(0)↦g` beyond the conformal sector;
(c) discharge `ass:emergent-op` (Problem F); (d) per ch17 L674–676, any
B-derivation invoking `ass:dictionary` is DERIVED only after Problem A.

### Comparison with the original target

The original target asks for `δS_D=0` **and** the area contribution related to
the emergent metric without presupposing it. This package supplies only the
conformal-sector map and the induced-coefficient verification; it does not derive
stationarity, does not relate the area contribution, and does presuppose the
conformal relation and `ass:emergent-op`. It is a strictly smaller, conditional
result. It is reported as such.

## Claim classification

**Established identities/derivations** (machine-verified in `verify_249.py`,
21 checks, each with a live positive control):

- `R[g=Ω²η]=−6ΔΩ/Ω³` (4D) — checks A1, A2.
- `√g=Ω⁴` — Part B.
- `√g R=−6ΩΔΩ=6(∂Ω)²−3Δ(Ω²)` — B1, B2, C1.
- `∫√g R=(6/v²)∫(∂σ)²` — C2.
- trace `h=8σ/v` — D1.
- `R^(1)=−(6/v)Δσ` — D2.
- 2-sphere `R=+2`, 2D conformal law (curvature convention) — E1, E2.
- `tr[(1/6)R·𝟙₃₂]=(16/3)R`; `(16/3)·6=32=N₀` — F1, F2.
- `(∂σ)²` coefficient `=−N₀Λ_UV²/(32π²v²)` — F3, F3b.
- `1/(16πG_eff)=N₀Λ_UV²/(192π²)`; `1/G_eff=N₀Λ_UV²/(12π)`; `A=1/(12π)` — G1–G5
  (arithmetic of the `Z`-convention matching, G4 included; the matching itself
  is conditional — Step 5 — with `G_eff>0` declared, H7).
- `R[η]=0` (flat scaffold) — H1.
- `trE(σ)` contains no `(∂σ)²` — H2.

**Conditional results** (given H1–H7):

- The replacement `g^(0)↦g` supplies the `Λ_UV²(∂σ)²` induced term with
  coefficient `−N₀Λ_UV²/(32π²v²)`, matching `eq:Z-sigma` and the induced
  Einstein–Hilbert term. *(headline; conditional)*
- The conformal sector admits a candidate specified map `g^(0)↦g` (partial
  candidate for B criterion clause (ii)).

**Refutation / bounded negative:**

- The strong reading of C11 is false: the substitution `g^(0)↦g` is the content
  of `ass:emergent-op`, and on a flat scaffold `R[g^(0)]=0` the scaffold operator
  supplies no `Λ_UV²(∂σ)²` term. *(direct consequence of H4; established)*

**Input / declared condition:**

- `eq:repairII-trace` (conformal relation) — input C10.
- `G_eff>0` sign — declared condition (Problem F).

**Unresolved:**

- Discharging `ass:emergent-op` (Problem F).
- Fixed-volume tensor-block stationarity `δS_D=0` (Problem B primary missing step).
- The full `g^(0)↦g` map beyond the conformal sector.
- `ass:dictionary` (Problem A, author-parked).

## Proposed changes

**No manuscript changes are proposed.** Rationale:

- The integrated text already states the result correctly and completely:
  appH L5497–5511 gives `√g R[g]=6(∂σ)²/v²` up to a total derivative, the
  replacement coefficient `−N₀Λ_UV²(∂σ)²/(32π²v²)`, and
  `1/(16πG_eff)=N₀Λ_UV²/(192π²)`, citing `ass:emergent-op`; the Chapter 8 remark
  `rem:ch8-scaffold-vs-emergent` (ch08 L296–315) states that the
  `Λ_UV²(∂σ)²` coefficient is zero with the scaffold operator and is the induced
  term with the operator built on `g`; the Chapter 17 identification paragraph
  (ch17 L226–253) states `√(−g)R=6(∂Ω)²` and the declared `G_eff` sign condition.
- This computation **verifies** those statements term by term (21 machine checks);
  it adds no claim the text lacks.
- The smallest-text rule (CLAUDE.md) forbids rewriting correct text or filing a
  routine restatement. No new `\label`, no new `\ref`, no payload. Because no
  manuscript edit is made, no Overfull-`\hbox` scan is required.

**Observations (no edit proposed):**

- **(O1)** appH L5497, "For the composite metric the corresponding coefficient
  vanishes," is elliptical: the referent of "the corresponding coefficient" is
  ambiguous and could be misread as asserting that the composite-metric `(∂σ)²`
  coefficient vanishes (false — it is `−N₀Λ_UV²/(32π²v²)` per L5507). The intended
  meaning, consistent with `rem:ch8-scaffold-vs-emergent`, is that the
  *scaffold-operator* coefficient vanishes. I do not propose a replacement because
  I cannot be certain of the intended referent; the substantive content
  (L5500–5511) is correct and verified. Flagged for the integrator's judgment.
- **(O2)** The contingency of the heat-kernel computation on `ass:dictionary`
  (ch03 L366–370) is recorded in ch03 but not restated in the appH paragraph. I
  record it explicitly in this proposal's hypothesis class (H2). No edit proposed;
  the ch03 record is adequate.

No status-label changes. No closure.

## Verification scripts

- `proposals/249-b-weyl-rescaling/verify_249.py` — sympy verification, 21 checks
  and 8 named positive controls, run with `python -I`. Parts: A (4D conformal
  identity, symbolic + 5 concrete σ), B (density identity), C (integral
  identity), D (linearized cross-check, trace `h=8σ/v`, `R^(1)`), E (curvature
  convention via the 2-sphere and the 2D conformal law), F (coefficient matching,
  `N₀=32`), G (`G_eff`/`Z` matching), H (scaffold contrast, `R[η]=0`, `trE` has
  no `(∂σ)²`). Each check carries a positive control that must fire: wrong Ω
  power, wrong coefficient, dropped divergence term, wrong `v` power, the trace
  `4σ/v` slip, wrong `(d−1)(d−2)` factor, wrong `N₀=16`, and a sign flip. The
  Ricci routine uses the corrected Christoffel
  `Γ^a_{bc}=(1/2)g^{ad}(∂_b g_{dc}+∂_c g_{db}−∂_d g_{bc})`; an earlier version's
  index bug was caught by the 2-sphere `R=2` and non-harmonic-σ tests (see
  `JOURNAL.md` §4).
- `proposals/249-b-weyl-rescaling/verify_249_output.txt` — saved output.

**Reproduction pack.** Re-run command (interpreter, script path):

```
cd proposals/249-b-weyl-rescaling
python -I verify_249.py > verify_249_output.txt 2>&1; echo EXIT=$?
```

Expected invariant output (exit 0), the lines a gatekeeper should see:

```
SUMMARY: 21 checks, 21 PASS, 0 FAIL
CONTROLS: 8 fired, 0 NOT-FIRED
ALL CHECKS PASS; ALL CONTROLS FIRE
EXIT=0
```

Runtime ~10 s, well under the 300 s cap. sympy 1.14.0. The script exits nonzero
if any check fails or any control fails to fire, so a silent pass is impossible.

## Decisions Taken

| # | decision | reason | rejected alternative |
|---|---|---|---|
| D1 | Target = item-248 avenue 1 (the `g^(0)↦g` Weyl-rescaling replacement), the upstream-gating step for B | derivation-first dispatch priority; the only unworked, positive-aimed avenue feeding B's missing-step clause "a specified map between them" | the SME scout's Bessel pair-sum route (a different B edge; self-declared to discharge no clause of B's missing step) |
| D2 | Classify the result as a conditional derivation + bounded scoping, not a closure | the computation is conformal-only and contingent on `ass:dictionary`/`ass:emergent-op`; ch17 L137 says a conformal-only derivation leaves B OPEN | presenting it as deriving B's missing step |
| D3 | Refute the strong reading of C11 (item-248 conjecture) | the substitution `g^(0)↦g` is the content of `ass:emergent-op`; a flat scaffold has `R[g^(0)]=0`. A bounded negative, reported honestly (rule 6). C11 is an unworked item-248 conjecture, not integrated text, so no PRIOR-CLAIM-ERROR / manuscript correction | claiming the computation supplies the term "without" `ass:emergent-op` |
| D4 | No manuscript change | the integrated text is already accurate; smallest-text rule; the computation verifies it | adding the explicit derivation to appH (redundant with the ch17 identification; a routine restatement) |
| D5 | Flag appH L5497 as an ambiguity observation only, no replacement | I cannot be certain of the intended referent; the substantive content is correct | proposing a specific rewrite I am not sure about |
| D6 | Record the `ass:dictionary` contingency (via the heat-kernel framework) in the hypothesis class | the dispatch's ch17 caveat; ch03 L366–370 makes every heat-kernel formula contingent on the dictionary. A scoping fact, not a new claim | omitting the contingency, which would overstate the result |
| D7 | (round 2; resolves review-r1's RESEARCHER-DECISION) Re-route Step 5's `G_eff` identification through the `Z` convention — route (a) | Matches the integrated manuscript's own route (appH L5505–5509; ch17 identification paragraph) and the verification pack's G4 identity; needs no sign argument beyond the already-declared H7; removes r1's sign error and the `eq:W-EH` misquotation | Route (b): direct Euclidean `R`-coefficient matching with an explicit Wick-rotation sign flip — reaches the same value but re-introduces a continuation-sign argument the manuscript does not make at the matching site, and diverges from the integrated route |

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger fires. The result does not derive a
critical-path step (B remains OPEN), does not close any problem, and changes no
status. It verifies and bounds an existing conditional claim and refutes the
strong reading of an unworked conjecture. The item-247 gatekeeper's avenue (2) /
item-248 avenue 1 advances from "unworked" to "worked, conditional, bounded," but
no milestone criterion (ch17 L696–710) is met: B is not a lemma (the tensor block
is not addressed, `ass:dictionary` is still invoked), and no problem reaches
DERIVED.

## Status-label recommendation

**None.** Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL
(appH L2202–2205). No label change is warranted: the result is a conformal-only
conditional computation that leaves B OPEN per ch17 L137. The affected
critical-path problems (A, B, C, D1, E, F, G-derived, N) are unchanged. No label
edit is made in any LaTeX (there is no LaTeX change).

## Author decision needed

**None.** No structural change, no label change, no scope change to a
critical-path dependency is proposed. The `ass:dictionary` contingency and the
conformal-only scope are recorded in this proposal. If the author wishes to make
the `ass:dictionary` contingency explicit in the appH paragraph, or to clarify
the appH L5497 wording (O1), those are routine clarifications, not author
decisions, and are not bundled here. The `RESEARCHER-DECISION` flag of
`review-r1.md` (the Step 5 route) is resolved by the researcher in D7
(route (a)); no author decision is required.

## Remaining open step

To close Problem B's original target (derive `δS_D=0` and relate the area
contribution to the emergent metric without presupposing it):

1. Derive the fixed-volume tensor-block (non-conformal) stationarity `δS_D=0`
   from the microscopic action (`eq:Smicro` / `eq:Smatrix`). This computation is
   conformal-only and does not address it.
2. Specify the full map `g^(0)↦g` beyond the conformal sector (the tensor block),
   so the scaffold response is related to the emergent metric for all allowed
   variations.
3. Discharge `ass:emergent-op` (Problem F) — establish from the microscopic
   dynamics that the fluctuation operator is built on the emergent metric.
4. Per ch17 L674–676, any B-derivation invoking `ass:dictionary` is DERIVED only
   after Problem A (`ass:dictionary` derived, or the chains re-derived without
   it).

This computation supplies a candidate conformal-sector map and verifies the
induced-coefficient chain; it is a sub-case, not closure.

## Special instructions for the gatekeeper

- **Scope limit.** The result is a conformal-only conditional computation. Do not
  assert that it derives Problem B's missing step, closes B, or supplies the
  `(∂σ)²` term "without" `ass:emergent-op`. The strong reading of C11 is refuted.
- **Re-check the Ricci routine.** `verify_249.py` uses a corrected Christoffel;
  an earlier version had an index bug caught by the 2-sphere `R=2` and
  non-harmonic-σ tests. Please confirm the positive controls are live (they fire)
  and re-derive `R[g=Ω²η]=−6ΔΩ/Ω³` independently.
- **Re-check the coefficient chain.** `(16/3)·6=32=N₀`; `(∂σ)²` coefficient
  `−N₀Λ_UV²/(32π²v²)`; `1/(16πG_eff)=N₀Λ_UV²/(192π²)`;
  `Z_ind=−3/(4πG_eff v²)` via the Euclidean `(1/2)Z` convention.
- **Sign reconciliation.** My Euclidean coefficient `−N₀Λ_UV²/(32π²v²)` versus
  ch17's Lorentzian `+3(∂σ)²/(8πG_eff v²)`: the difference is the
  Euclidean/Lorentzian convention plus the ghost sign, which ch17 L236–240
  declares a condition (Problem F). Do not read the sign difference as an
  inconsistency.
- **`ass:dictionary` contingency is real.** It enters via ch03 L366–370 (every
  heat-kernel formula is contingent on the dictionary). The computation is not
  assumption-free; the hypothesis class H1–H7 must travel with the result.
- **appH L5497 (O1).** I flag it but do not assert it is an error. If the
  gatekeeper judges it a material misstatement, a minimal clarification may be
  warranted, but I propose none.
- **Round-2 audit trail.** The r1→r2 diff is confined to the changes listed in
  the round-2 revision note above, plus this bullet; everything else is
  byte-stable (the diff was audited hunk by hunk). `verify_249.py` and
  `verify_249_output.txt` are unchanged. Re-verify: (i) the revised Step 5's
  `Z`-convention arithmetic `(1/2)·(−3/(4πG_eff v²))=−3/(8πG_eff v²)` and
  `3/(8πG_eff v²)=N₀Λ_UV²/(32π²v²)` ⇒ `1/(16πG_eff)=N₀Λ_UV²/(192π²)`,
  `A=1/(12π)`; (ii) the quotes ch08 L151–153, L209–216, L222–228, L363;
  ch17 L233–236, L245–253; appH L5505–5509, L5538.
- **No files outside `proposals/249-b-weyl-rescaling/` were changed.**