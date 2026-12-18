# Proposal 227-b-pstar-induced-action-wald-side, round 2

Frontier edge `B.nonblock-h2-induced-action-wald-side` (rank 8, standing head).
Round 2 addresses gatekeeper review-r1
(`ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first |
OPEN: 0/2`, sha1 `7ddc95030fa902b923e30d563f9ddf7e78bb0f4a`, 15,484 B).

This file is the **complete, self-contained** revised package. Round-1 artifacts
(`proposal-r1.md`, `verify227_r1.py`, `verify227_r1_output.txt`) are frozen and
byte-identical. A change list mapping F1-F5 to its corrections is at the end.

## Result

**BRANCH B — the honest bounded / no-input outcome (unchanged, independently
verified).** The induced-action functional is **not stated in any source**, and the
sources do not merely fail to state it: they record what blocks it and they name the
upstream step whose discharge would supply it.

Three results, all bounded, none a closure:

1. **A declared-protocol search over every `chapters/*.tex` finds no induced-action
   functional.** The regex returns **42 mention sites** across 4 files (appH 38,
   ch02 1, ch10 1, ch12 2). Of these, **16 are "Wald" substring matches inside
   "Osterwalder–Schrader"** (appH L2730, 2738, 2748, 2759, 2769, 2778, 3011×2,
   3013×2, 4186×2, 4373×2, 6641×2), leaving a **semantic count of 26**. The scan is
   a **superset**, so noise cannot hide a functional and the negative is unaffected.
   Of the semantic sites, none states a functional of the emergent metric with a
   derived coefficient; in particular ch10 L328 ("The induced action on \(g_{\mu\nu}\)
   is the Lie derivative") is a **transformation law**, not an effective-action
   functional. The two coefficients the edge would need are recorded in the
   manuscript as a **name** (ch06 L234: `1/(4G_eff)` "is a name for the coefficient
   of `\delta A`") and as a **declared condition** (ch17 L235-236: the sign of
   `G_eff` "is a declared condition ... not a derived result").

2. **The gating relation is stated in the manuscript itself**, and the scaffold-side
   mechanism **is derived** (round-1 correction, F1). The obstruction is a documented
   scaffold-vs-emergent dichotomy. The mechanism is **derived in appH L4922-4979 for
   the square-locked-block class with the internal connection held at a background
   value and not integrated** (no `\LUV^4`, `\LUV^2` or `\ln\LUV` term contains a
   condensate derivative outside a total derivative; the `\LUV^2` curvature term is
   the universal scaffold term, `\mathcal N_0=32`), and the same paragraph performs
   the comparison ch08 L381-385 poses as an exercise; ch08 itself states the
   mechanism without derivation. The coefficient obtained for the composite metric
   (appH L4976-4977, `1/(16\pi G_{\mathrm{eff}})=\mathcal N_0\LUV^2/(192\pi^2)`) is
   **conditional on `ass:emergent-op`** and on the Repair-II trace class, so it is
   not a derived induced-action functional of the emergent metric for the item-215
   class: **Branch B stands.** AV-1 (relax H2) is unaffected — appH L4922-4979 is
   the H2-fixed baseline against which the H2-relaxed computation would be compared.
   The gating chain itself: appH L5092-5095 ("the missing step of Problem~F includes
   discharging Assumption~\ref{ass:emergent-op}, or replacing it by another derived
   ingredient") and ch08 L313-314 ("Discharging
   Assumption~\ref{ass:emergent-op} is part of Problem~F"). This is stronger and
   more precise than the frontier record's "supplied by nothing upstream".

3. **A documentary consistency finding (scoped, F5): the wald-side edge and the
   Problem-F block turn on the same emergent-metric specification gap — two sides of
   one missing ingredient.** ch17's B closure criterion requires "a specified map
   `g^(0) -> g`" (L134-137); `ass:emergent-op` (ch08 L287-294) asserts the
   fluctuation operator is built on `g`, not `g^(0)`; appH records that discharging
   it is part of Problem F. **Qualification (not an identity):** `ass:emergent-op`
   is formally an assumption about the **fluctuation operator**, while ch17's
   criterion is a requirement about a **metric map** `g^(0) -> g`; the manuscript
   does not literally assert their identity, so the correspondence is an
   **interpretive step**, classified below as *documentary consistency* and
   **not** as a mathematical identity. A discharge of `ass:emergent-op` would
   deliver to the B Missing step's emergent side; it would **not** by itself deliver
   `\delta S_D=0`, which stays a separate clause.

**No manuscript payload is earned** (gatekeeper duty-6: confirmed, no payload is
required). Complete as a recorded scoped result — ledger + frontier only; no
integration ordinal consumed; the accepted counter stays 7; the next integrated item
remains ordinal 150; the periodic 3(a) scan stays due at ordinal 153.

## Target and status

- **Problem:** B — replica Ward identity. Edge `B.nonblock-h2-induced-action-wald-side`.
- **Exact current status, quoted from the problem-ledger appendix**
  (`chapters/appH-microscopic-proofs.tex` L2202-2205, verified live):
  > Status: OPEN. Priority: CRITICAL PATH. Completion:
  > PROGRAMME CONDITIONAL. The first-law identity is established, but
  > the stationarity condition for the tensor block is not derived.
- **Original target (appH L2225-2234, "Missing step", verbatim):**
  > Derive from the microscopic dynamics the entanglement-stationarity
  > condition \(\delta S_D=0\) for the allowed fixed-volume variations,
  > and establish the area contribution and its relation to the
  > *emergent* metric without presupposing that metric or the
  > fluctuation split of Chapter~5. For variations of the auxiliary
  > scaffold, the replica insertion computes a response to
  > \(g^{(0)}_{\mu\nu}\); relating it to the emergent metric still
  > requires a specified map between them. Problem~B therefore remains
  > open, although the fixed-algebra first-law identity is established.
- **ch17 criterion (L134-137, verbatim):**
  > Closure requires fixed-volume variations of the tensor (non-conformal)
  > block from the microscopic action, a specified map
  > \(g^{(0)}\mapsto g\), and no use of an already-existing metric. A
  > conformal-only derivation is a sub-case and leaves B OPEN.
- **This edge's slice of the target:** the *second* clause only — "establish the area
  contribution and its relation to the *emergent* metric". The first clause
  (\(\delta S_D=0\)) is untouched and remains the completion criterion.
- **Dependencies (all live, re-derived from current sources):**
  - `ass:emergent-op` (ch08 L287-294) — an **assumption**; "The displayed action
    does not supply the operator" (`rem:ch8-scaffold-vs-emergent`, ch08 L296-315).
  - Problem F Missing step (appH L4565-4572) — gauge-fixed operators, weights,
    per-sector proper-time limits, thresholds, continuation, counterterm scheme,
    then \(a_1\) and curvature-linear \(a_2\).
  - `F.eh-locked-tensor`: `state: blocked-by:author-direction` (item 128 PAUSED by
    author 2026-11-25/26, rank 30). `F.coeff`: `state: closed-by-123-integrated`,
    but item 123 is a **conditional Alternate-scope truncation record explicitly
    NOT closure**.
  - `ass:dictionary` (Problem A) — gates the chart identification; **chain 4
    PARKED** (ch17 L671-676: "A derivation of B or F that still invokes
    Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A is.").
- **Classification: PROGRAMME-CONDITIONAL.** Unchanged. No label touched.

## Source reading

**Digest + targeted reads** (not a full scan; protocol 3(a) is due at ordinal 153
and 3(c) does not fire — the package ships no manuscript text). `make_digest.py
--check` printed `DIGEST CURRENT`, but the tree is permanently dirty
(`dirty-chapters: yes`), so per the standing note that check is **not** evidence of
freshness; every anchor-critical line was re-read against live bytes and all pins
re-hashed. No file was unreadable.

Read in full (round 1): the complete frontier edge record and its post140/post143/
post225/post226 notes; the `F.coeff` and `F.eh-locked-tensor` records; appH
L2199-2243, L2526-2545, L2584-2592, L2913-2962, L3680-3692, L4552-4573,
L5077-5100, L5205-5216; ch17 L112-146, L224-255, L660-694; ch08 L278-330,
L120-145, L378-392; ch06 L205-240; ch04 L1-40; ledger `## 220`-`## 226`.

**Read in full (round 2, new):** review-r1.md in its entirety; **appH L4922-4979**
(the F1 mechanism derivation — the passage round 1 missed); **appH L5583-5604**
(the product-background induced action with derived `W_R`, `W_X`); ch02 L160-167;
ch10 L325-332; ch12 L8-14 and L84-90; appH L2590 (the row-7 closer, single line);
appH L5083-5088 and L5213-5214 (the F4 offsets); ch04 L24-28.

Not read in full (targeted greps only; nothing in this proposal rests on them): the
remaining `chapters/*.tex`, `reports/sme-scout-*.md` (pointers only), and the
item-220..226 proposal folders (consumed records; none re-proved).

## Research and reasoning

### (i) What the area clause requires exactly

Two clauses, from two sources, read together:

- appH L2228-2230: *"establish the area contribution and its relation to the
  **emergent** metric without presupposing that metric"* and, at L2232-2233,
  *"relating it to the emergent metric still requires a specified map between them."*
- ch17 L134-137: *"Closure requires ... a specified map \(g^{(0)}\mapsto g\), and no
  use of an already-existing metric."*

The clause is **not** "compute an area". It is: produce a **map** from the scaffold
metric to the emergent metric, and show the area contribution is expressed through
it, without presupposing the target.

### (ii) Induced-action / EH-coefficient mentions relevant to the edge's functional criterion

The table below is **scoped to the mentions relevant to the edge's functional
criterion** — i.e. every site that could plausibly be offered as an induced-action
functional or an EH coefficient, plus the boundary/transformation-law sites the
review names for completeness. It is not a claim to have read every occurrence of
the string "Wald" in the manuscript; 16 of the 42 regex hits are
Osterwalder–Schrader citations (F3).

| # | src | what it states | what it withholds / why it does not violate Branch B |
|---|---|---|---|
| 1 | ch06 L230-234 | `\delta A` "is computed from the emergent metric"; `1/(4\Geff)` is "the Bekenstein--Hawking relation that Chapter~8 will match to the heat kernel" | **"Until then, \(1/(4\Geff)\) is a name for the coefficient of \(\delta A\)."** The prefactor identification is explicitly *not justified* |
| 2 | ch08 L287-294 `ass:emergent-op` | the fluctuation operator `\mathcal O_\eta` "is built from the emergent metric ... and not from the scaffold" | An **assumption**, in a chapter that says of its own heat kernel: "This is an assumption of the chapter, not a consequence of the action" |
| 3 | ch08 L296-315 `rem:ch8-scaffold-vs-emergent`; **derivation at appH L4922-4979** | The mechanism (no `\LUV`-growing term contains a condensate derivative; the `\LUV^2` curvature term multiplies the curvature of `g^(0)`) **is DERIVED in appH L4922-4979 for the square-locked-block class with the internal connection held at a background value and not integrated**: `\mathcal O_{\bar\Phi}=-g^{(0)\mu\nu}\bar D_\mu\bar D_\nu+E(\bar\Phi)` with `E` containing no derivative of `\bar\Phi`; L4957-4959 records the no-condensate-derivative fact; L4960-4961 gives `\mathcal N_0=32`; L4965-4979 performs the comparison ch08 L381-385 poses as an exercise | The derivation is **class-scoped** (square locked block, connection held and not integrated, one loop, the stated proper-time limits) and is marked "conditional; not closure". ch08 itself states the mechanism without derivation. The composite-metric coefficient is **conditional on `ass:emergent-op`** and on the Repair-II trace class — not a derived functional of the emergent metric for the item-215 class |
| 4 | ch08 L131-145 `eq:W-expand` | the sector heat-kernel expansion whose `\LUV^2` term carries the curvature coefficient | "The expansion `eq:W-expand` and Theorem `thm:Geff` are stated for operators built on \(g\), that is, **under this assumption**" (ch08 L313) |
| 5 | ch17 L226-236 | the induced EH **density is computed exactly** for the Repair-II trace class: `\(\sqrt{-g}R=-6\Omega\Box\Omega = 6(\partial\Omega)^2\)` up to a total derivative | "that sign of \(G_{\mathrm{eff}}\) is a **declared condition** (Chapter~8, Problem~F), **not a derived result**" (L235-236). A density identity on a posited conformal factor, not a varied functional |
| 6 | appH L2526-2545 | the **Iyer--Wald identity is used** for an induced density \(L_r\); the charge relation holds for every \(r\) | "the Iyer--Wald identity for the induced density **does not select** \(r\); the response \(T_\eta\) ... is **not identified here with** \(T^{\mathrm{op}}_{\mu\nu}\)"; "give no value or sign of \(G_{\mathrm{eff}}\)" |
| 7 | appH L2590 | the fibre-linear measure-factor result and its `1/G_A-1/G_T` form | Exact manuscript text (L2590): *"they do not establish fixed-volume stationarity of the tensor block, derive Assumption~\ref{ass:EE}, or identify \(G\) with the emergent metric (Assumption~\ref{ass:emergent-op})."* |
| 8 | appH L5014-5024 | the one-loop conformal-mode kinetic term "keeps the sign of `lem:msigma`"; the opposite-sign term of `eq:Z-sigma` "is **not produced in this calculation**" | it "arises from the induced Einstein--Hilbert term, that is, from the operator built on the emergent metric" — from the assumption, not the calculation |
| 9 | appH L5077-5097 | **the strongest record**: "neither the displayed action nor its quantum corrections give the composite-metric fluctuation ... an induced Einstein--Hilbert term"; "These structures need an ingredient that ties derivative indices to tangent indices" (L5084-5085); `\mathcal O_\eta` "is such an ingredient; it enters as Assumption~\ref{ass:emergent-op}, which is **assumed, not derived**" (L5086-5088) | "the scaffold contributes ... only through the curvature of \(g^{(0)}\), **not through that of the composite metric**; the missing step of Problem~F includes discharging `ass:emergent-op`, **or replacing it by another derived ingredient**" (L5092-5095); "No value or sign of \(G_{\mathrm{eff}}\) follows" (L5097-5098) |
| 10 | appH L5205-5216 | mode coefficients; a positive induced EH term on the two transverse-traceless-type modes **only if** \(N_{\mathrm{tot}}>24\) | "a statement about the Maxwell-kernel coefficient on these modes" — a **sign/condition**, not a functional. The `\(\rho^2X\)` sign is at **L5213-5214**: "For the connection sector alone, \(\rho^2X\) has the opposite sign and dominates" |
| 11 | appH L3105-3112 | the induced EH term "adds to the kinetic coefficient of \(\sigma\)" | "so it does **not** fix a physical pole mass, mixing or Cassini coupling"; `eq:Z-sigma` is conditional on the sign of `eq:Smicro` and the declared curvature convention |
| 12 | appH L3686-3688 | — | "Whether higher-order terms, a kinetic term for \(\omega_\mu\), or **an induced action change this is not examined**" |
| 13 | appH L2961 (item-215 closer) | — | **"They do not treat the induced-action side of these data"** ... "its identification with a region of the emergent spacetime **uses** `ass:emergent-op`" |
| 14 | **appH L5583-5604** (product backgrounds \(M\times K\)) | **The two-derivative part of the induced action has DERIVED coefficients**: `W_R=\int_0^\infty \frac{ds}{s^2}(v^K-\tau^K)(s)` and `W_X=-\frac18\int_0^\infty\frac{ds}{s^2}\tau^K(s)`, both finite without a cutoff; `W_X<0` for nonzero flux of `K`, `W_R` has no fixed sign; the tensor coefficient is `c_T=\tfrac16W_R-4W_X` | **Does not violate Branch B.** Closer (L5604, verbatim): "They do not construct \(K\) or fix the sign of \(W_R\), so no value or sign of \(G_{\mathrm{eff}}\) follows; they do not derive the replica selected by the matrix state, **identify \(G\) or \(\hat g\) with the emergent metric of Chapter~\ref{ch:vierbein-emergence}**, or treat Moyal corrections, non-product backgrounds or a finite fibre." The emergent identification is explicitly withheld, and the class is the Poisson limit on product backgrounds, not the item-215 rank-4 class |
| 15 | ch02 L162-164 (`eq:GHY`) | the Gibbons--Hawking--York boundary term, added so the covariant-derivative boundary integral vanishes | A **boundary-term construction** for the variational problem; carries no induced-action functional and no EH coefficient for the emergent metric |
| 16 | ch10 L328 | "The induced action on \(g_{\mu\nu}\) is the Lie derivative~\eqref{eq:lie-g}" | A **transformation law** (how the metric responds to diffeomorphisms), **not an effective-action functional**. This is the site most likely to be misread as positive-looking; it is not |
| 17 | ch12 L11, L87 (`eq:GHY-again`) | the GHY term for the HBEV boundary action | Problem-G boundary machinery; no induced-action functional for the emergent metric |

**What is recorded on the area side (the one partial positive).** The item-215
paragraph (appH L2916-2919 for the data, L2935 for the identification) identifies the
**area-carrying datum structurally**:
\[
\mathsf A=\frac{F'(0)}{F(0)^3}\int_\Sigma\delta a\,\mathrm d^2x,
\qquad
R_{ijij}=-8F'(0)F(0)^{-3}\ \text{on}\ \Sigma,
\qquad
\mathsf A=-\tfrac18\int_\Sigma R_{ijij}\,\delta a\,\mathrm d^2x ,
\]
and records that \(\mathsf Y\) is "the part of the change of the normal-plane curvature
**not carried by the area variation**". On the item-215 class the **area / non-area
split of the data is recorded**; what is *not* recorded is the **coefficient**
identifying the area term with an induced Einstein--Hilbert coefficient. The
comparison object exists structurally; its normalisation does not. (Checked in
group C1.)

**Why the ch17 density identity is not a surrogate.** (a) a *density identity* on a
posited conformal factor \(\Omega=1+\sigma/v\), not a functional whose first-order
variation is computed; (b) on a **different background class** (the Repair-II
pure-trace conformal mode) from the item-215 class (rank-4 nonblock radial block
backgrounds, mixed P-breaking components, \(\delta\rho=0\)); (c) with a coefficient
that is a declared condition. None of (a)-(c) is repaired elsewhere.

**Why appH L4922-4979 is not a surrogate (F1, the new row 3 / row 14 logic).** It is
a derivation **for the square locked block with the internal connection held at a
background value and not integrated**, one loop, at the stated proper-time limits,
marked "conditional; not closure". Its composite-metric coefficient is obtained
*"as in Assumption~\ref{ass:emergent-op}"* — i.e. by **assuming** the very thing the
edge needs derived — and on the Repair-II trace class. It therefore supplies the
**baseline**, not the functional.

### (iii) The Problem-F dependency, verified from current sources

```
B Missing step, clause 2 ("relation to the EMERGENT metric")   appH L2228-2233
   needs a specified map g^(0) -> g                            ch17 L134-137
   ...and the emergent-metric identification the item-215 data
   rely on uses ass:emergent-op                                 appH L2961
   == the same emergent-metric specification gap                (interpretive;
      (two sides of one missing ingredient - NOT a literal
       identity: an assumption about the OPERATOR vs a
       requirement about a METRIC MAP)                          F5)
   ass:emergent-op asserts the operator is built on g          ch08 L287-294
   which "the displayed action does not supply"                 ch08 L296-299
   whose discharge "is part of Problem F"                       ch08 L313-314
   == "the missing step of Problem F includes discharging
      ass:emergent-op, or replacing it by another derived
      ingredient"                                               appH L5092-5095
   and Problem F's Missing step is the full gauge-fixed
   operator/weight/threshold/continuation/counterterm
   specification plus a_1, a_2                                  appH L4565-4572
   whose dedicated edges are F.eh-locked-tensor (author-paused)
   and F.coeff (conditional truncation only, NOT closure)       frontier records
```

**Discrepancy flag (reported, not resolved):** the frontier edge record says the
induced-EH coefficient "is a **blocked Problem-F output**". The manuscript is more
precise: it records the coefficient as an **assumption** (`ass:emergent-op`) whose
*discharge* is part of Problem F, together with a positive record that the displayed
action does not produce it. Both are true; the manuscript's has src. The frontier
wording could be read as implying the coefficient merely awaits a computation, which
the manuscript does not say. Nothing in this package turns on the difference.

### (iv) What a resolution of the upstream block would deliver — and would not

**Would deliver** (conditional on a discharge of `ass:emergent-op`):
- the induced Einstein--Hilbert coefficient as a **computed** quantity rather than a
  name (ch06 L234) or a declared condition (ch17 L235-236);
- with ch17's "specified map \(g^{(0)}\mapsto g\)", the B Missing step's **second**
  clause;
- the induced-action side that item-215 explicitly withholds (appH L2961), making the
  A/Y/Z comparison well-posed rather than formal.

**Would NOT deliver:**
- \(\delta S_D=0\) at fixed volume (the **first** clause, the actual completion
  criterion);
- DERIVED status for B at the matrix-derived scope: ch17 L674-676 — "A derivation of
  B or F that still invokes `ass:dictionary` is DERIVED only after Problem~A is", and
  the chart identification uses `ass:dictionary` (appH L2961). Problem A is chain 4,
  PARKED;
- any value or sign of \(G_{\mathrm{eff}}\) (appH L5097-5098).

### The non-emergence hazard (recorded; not routed through)

The only named literature machinery for a wald-side induced action — the scout
Route 3 leads (Jacobson--Myers, Dong, Jacobson--Satz, Donnelly--Wall,
Frolov--Fursaev--Zelnikov) — is **local field theory on a given metric** (the
post-140 note records exactly this). Such machinery *presupposes* the metric whose
emergence is the target. Per the standing exclusion this route is **excluded
outright**: not pursued, not proposed. Recorded so the next dispatch does not re-open
it by omission. **No argument in this package consumes a given metric.**

### Ranked open avenues

The obstruction of `rem:ch8-scaffold-vs-emergent` depends on five hypotheses:

| hyp | statement | relaxation that could remove it |
|---|---|---|
| H1 | operator built from \(g^{(0)}\) | build it from `g` — **this is `ass:emergent-op` itself**, i.e. the block |
| H2 | internal connection **held at a background value and not integrated** | let the connection sector fluctuate and be integrated (core NAMCG content, items 211-226) |
| H3 | condensate \(\bar\Phi=(v+\sigma)\mathbb I\) (pure trace) | allow non-trace internal structure (the rank-4 class) |
| H4 | flat scaffold | non-flat scaffold |
| H5 | one loop | higher loops |

**AV-1 (positive-aimed, within-core, derivation-grade data for the F missing step).**
Relax **H2**: compute the `\LUV^2` curvature coefficient with the internal connection
**dynamical** rather than frozen. This is core NAMCG content — the connection sector,
the \(\kappa_X\) weight and the \(\rho^2X\) torsion invariant are the objects of
items 211-226, and appH L5213-5214 already records that "for the connection sector
alone, \(\rho^2X\) has the opposite sign and dominates". **appH L4922-4979 is
precisely the H2-fixed baseline** against which an H2-relaxed computation would be
compared, so the round-1 correction *sharpens* AV-1 rather than weakening it. If a
term containing a derivative of the condensate is produced, that is derivation-grade
data for the named missing step "discharging `ass:emergent-op`, or replacing it by
another derived ingredient" (appH L5092-5095). If not, the result is a bounded no-go
in the H2-relaxed class with H1/H3/H4/H5 still open. **This is the avenue whose
success criterion is a positive output for a named missing step**, so it ranks first.
Whether it succeeds is unresolved; nothing here asserts it does.

**AV-2 (positive-aimed, but GATED — recorded, not proposed).** Relax H1 *and* H3
together: derive the "ingredient that ties derivative indices to tangent indices"
(appH L5084-5085) from the matrix algebra. This would discharge `ass:emergent-op`
outright. **Gated:** ch04 L25-28 records that the frame is *posited* ("it posits the
Repair~II spacetime-dependent condensate as the frame ... No Einstein equation is
derived here") and the chart identification uses `ass:dictionary`, which is
Problem A — chain 4, PARKED (ch17 L671-676). Per the derivation-first qualification
this is a **lead line, not a mintable edge**, unless a source names a route past the
gate; none does. What transfers from this package: the precise identification of
*which* assumption carries the block, and the record that appH L4922-4979 already
supplies the scaffold side for the square-locked-block class — so a gate-past route
would have to supply the **emergent** side and the index-tying ingredient, against an
existing derived baseline.

**AV-3 (negative-aimed; bottom of the record).** Extend the ch17 induced-EH density
identity to the item-215 class. The classes differ in background, sector content and
setting; the plausible outcome is a class mismatch, i.e. the same no-go in a further
named class. Recorded at the bottom per the derivation-first rule; **not proposed as
the next package** while AV-1 is open.

**AV-4 (EXCLUDED).** The given-metric literature route. Excluded outright by the
non-emergence hazard. Not proposed.

**What transfers upstream.** AV-1 and AV-2 are Problem-F targets, not B targets. If
the orchestrator queues either, its output lands on the Problem-F missing step
("discharging `ass:emergent-op`"), and the B Missing step's second clause is a
*consumer* of that output, not a co-target. A package aimed at the B Missing step's
**first** clause (\(\delta S_D=0\)) is a different target with no source-named route
and stays upstream-gated on Problem A for DERIVED status.

## Claim classification

| claim | class |
|---|---|
| The source pins match the dispatch | **established** (verified this task, group P) |
| 42 mention sites, of which 16 are Osterwalder–Schrader false positives, leaving 26 semantic; none states a functional of the emergent metric with a derived coefficient | **established** (declared search protocol, groups S and F3; the protocol is fixed before the verdict, so it cannot be tuned) |
| ch06 records `1/(4G_eff)` as a name; ch17 records the sign as a declared condition | **established** (verbatim quotes) |
| `ass:emergent-op` is an assumption; the displayed action does not supply the operator; discharging it is part of Problem F | **established** as *what the manuscript states* (verbatim, three independent src) |
| the scaffold-side mechanism **is derived** in appH L4922-4979 for the square-locked-block, connection-held class | **established** (read in full this round; corrects the round-1 claim) |
| the appH L4976-4977 coefficient and the ch17 L232-233 induced term agree in magnitude | **established** (group C5; the **sign** is a declared condition and is not asserted) |
| appH L5583-5604 computes derived `W_R`, `W_X` but withholds the emergent identification | **established** (verbatim closer L5604) |
| the wald-side edge and the Problem-F block turn on the **same emergent-metric specification gap (two sides of one missing ingredient)** | **documentary consistency** — an interpretive step, **not** a mathematical identity (`ass:emergent-op` concerns the *operator*; ch17's criterion concerns a *metric map*) |
| on the item-215 class the area datum is `\mathsf A` and `\mathsf Y` is the non-area part | **established** (appH L2935, consumed record; algebra re-checked, group C1) |
| `N_tot = N_s+2-4n_D = 0` at (6,2); fixed-state datum `-4Y`; replica difference `= 4Y` with cancelling area parts | **established** (groups C2-C4; consumed item-215 record, arithmetic re-verified) |
| a discharge of `ass:emergent-op` would supply the induced-EH coefficient and the area clause | **conditional** (would NOT give `\delta S_D=0`, and would not give DERIVED status while `ass:dictionary` is invoked) |
| AV-1 (relaxing H2) could produce a condensate-derivative term | **conjecture / unresolved** — stated as an avenue, **not** asserted to succeed |
| AV-2 is gated on Problem A | **established** as a gating relation (ch04 L25-28 + ch17 L671-676) |
| the scout Route 3 literature supplies a usable functional | **not independently verified**, and **excluded** regardless (non-emergence hazard) |
| `\delta S_D=0` at fixed volume for the tensor block | **unresolved** — the completion criterion, untouched |

## Proposed changes

**NONE.** No manuscript payload is earned. Gatekeeper duty-6 confirms: no payload is
required. Every corrected sentence records what `chapters/` already says (appH
L4922-4979 and L5583-5604 are existing text); an insert-only paragraph would
duplicate existing src, which the smallest-change rule forbids. The item-225
precedent governs. Consequently **no integration ordinal is consumed**: the accepted
counter stays 7, the next integrated item remains ordinal 150, and the periodic 3(a)
full scan stays due at ordinal 153.

Stale passages elsewhere: **none identified** in `chapters/`. The one wording drift
found is the frontier record's "blocked Problem-F output" versus the manuscript's
"assumption whose discharge is part of Problem F" (discrepancy flag above), in
`reports/graph/frontier.yaml`, outside my write scope and not edited here.

## Verification scripts

All in `proposals/227-b-pstar-induced-action-wald-side/`. The round-1 artifacts are
**frozen** and re-hashed by the round-2 script so the gatekeeper can confirm they
were not touched.

**Reproduction pack** (re-run exactly):

```
cd proposals/227-b-pstar-induced-action-wald-side
python -I verify227_r2.py
```

Expected invariant output: the final line is `VERIFY227R2 PASS` with
`TOTAL 125 pass, 0 fail` and exit code 0 (174 lines of output). Group sizes:
P 13, A 50, L 14, C1 1, C2 1, C3 3, C4 5, C5 5, S 6, F 21, plus 6 standalone
controls (P-CTRL, A-CTRL1, A-CTRL2, L-CTRL, S-CTRL, F-CTRL, F1b-CTRL, F3-CTRL
counted in their groups).

| file | sha1 | status |
|---|---|---|
| `proposal-r1.md` | `714460c1c6280ea6f79705801c60e8297cff9cd8` | FROZEN (34,012 B) |
| `verify227_r1.py` | `aa2315096d2b76e56eb549c17388509e3e92e9b6` | FROZEN |
| `verify227_r1_output.txt` | `57933d1006a1114e5cacb4815465aa3b387e8ede` | FROZEN |
| `review-r1.md` | `7ddc95030fa902b923e30d563f9ddf7e78bb0f4a` | input (15,484 B) |
| `proposal-r2.md` | `ddf50377fea1a1a8406cd0de0f537454da8708b0` | this file (pre-final-edit pin) |
| `verify227_r2.py` | `3a18ca6141a0927004ed92ee6ffdb3136294a473` | round-2 pack |
| `verify227_r2_output.txt` | `e4efb6acd378dd8f720022e4a7ad392dbd3092a3` | 174 lines, 125/125 |

Groups and their positive controls (each proves the group can fail):

| group | checks | positive control (must FIRE) |
|---|---|---|
| P | 4 manuscript pins + 3 byte sizes, **plus the 3 frozen r1 artifacts and review-r1** | `P-CTRL` a wrong sha1 differs from the live hash |
| A | 50 quoted anchors, whitespace-normalised, each with a **declared expected count** | `A-CTRL1` an absent string counts 0; `A-CTRL2` the status sentence counts 22, so `==1` is false |
| L | 13 labels each defined **exactly once**, + `ass:emergent-op` used >1 | `L-CTRL` a fabricated label defines 0 times |
| C1 | `\mathsf A = -\frac18\int R_{ijij}\,\delta a` consistent with `\mathsf A=(F'(0)/F(0)^3)\int\delta a` | `C1-CTRL` prefactor `-1/4` leaves a nonzero residual |
| C2 | `N_{\mathrm{tot}}=N_s+2-4n_D` gives 0 at (6,2) | `C2-CTRL` `N_{\mathrm{tot}}(6,1)=4 \neq 0` |
| C3 | fixed-state functional at (6,2) is `-4\mathsf Y` | `C3-CTRL1` periodic vanishes; `C3-CTRL2` a wrong content does not |
| C4 | `\tau_\Omega` + `-(3/2)\bar a_1` = `4Y`; area parts cancel; agrees with the replica difference at (6,2) | `C4-CTRL1` identical contributions leave a nonzero A-coefficient |
| C5 | **NEW (F1):** the appH L4976-4977 coefficient `\mathcal N_0\LUV^2/(32\pi^2)` equals the ch17 L232-233 induced coefficient `3/(8\pi G_{\mathrm{eff}})` under `1/(16\pi G_{\mathrm{eff}})=\mathcal N_0\LUV^2/(192\pi^2)`, both reducing to `\LUV^2/\pi^2` at `\mathcal N_0=32`; ratio exactly 1 | `C5-CTRL1` `\mathcal N_0=16` breaks it; `C5-CTRL2` multiplier 3 (not 6) breaks it |
| S | the branch-deciding search: mention scan runs; the name/declared-condition disclaimers present; the item-215 and Problem-F records present | `S-CTRL` the absence check can report absence |
| F | **NEW (F1-F5):** the corrected result-2 wording present; the retracted "anywhere" claim **absent**; the conditional coefficient recorded; AV-1 kept on H2; the two new survey rows and the GHY/Lie sites present; `W_R`/`W_X` named; the table scoped; the Osterwalder false-positive class noted **and the 42/16/26 counts reproduced live**; the four corrected line offsets; the softened F5 wording; the documentary-consistency classification kept | `F-CTRL` an absent-probe reports absence; `F3-CTRL` the Osterwalder filter catches the substring case |

**Defects found and fixed during this round, recorded rather than hidden:**
1. My first C5 draft reported a **"factor 2 discrepancy"** between the appH and ch17
   coefficients. That was an **algebra slip in my exploratory code** (an extra `1/\pi`
   and a doubled multiplier), not a property of the manuscript. Re-derived cleanly:
   `3/(8\pi G_{\mathrm{eff}}) / [1/(16\pi G_{\mathrm{eff}})] = 6` exactly, and the two
   records agree with ratio exactly 1. The clean check is what ships.
2. Four r2 anchors failed on first run (wrong expected counts and two line-wrap /
   parenthesisation mismatches: `"have coefficients..."` not `"has..."`;
   `\((\partial\sigma)^2\)` with the parens inside the math; two sites for the
   `W_R` closer). All corrected against live bytes.
3. Round-1 defects (already recorded in r1's JOURNAL and reproduced in the frozen
   r1 output): five anchors failed on TeX mid-quote wraps, five on a halved
   backslash escape, and C4 failed on my own arithmetic.

Symbolic output is a check, not a proof. The reasoning for every arithmetic claim is
in "Research and reasoning" above.

## Decisions Taken

1. **Branch B retained** (gatekeeper-verified). No re-litigation.
2. **F1 corrected in the direction the review specifies**, using its
   Corrected-snippet wording, and the derivation is now recorded as **established**
   with its class scope. The round-1 claim that the mechanism is asserted
   rather than derived is **retracted**, and group F now probes that it is
   absent.
3. **AV-1's ranking is kept on its stated success criterion**, not on the retracted
   justification. The correction *strengthens* AV-1: appH L4922-4979 is the H2-fixed
   baseline it would be compared against.
4. **AV-2's transfer paragraph drops the "mechanism undrived" justification** as
   instructed, and instead records what transfers: the scaffold side is already
   derived for the square-locked-block class, so a gate-past route must supply the
   emergent side and the index-tying ingredient.
5. **The survey table is completed AND its heading scoped** ("mentions relevant to
   the edge's functional criterion"), satisfying F2 both ways rather than choosing
   one. 17 rows now, including the two strongest positive-looking sites.
6. **F3 is recorded rather than the regex tightened**, because the scan is a
   superset and tightening would silently change a count the gatekeeper already
   reproduced. The 42/16/26 decomposition is now a live probe (F3b).
7. **F5 softened to "the same emergent-metric specification gap (two sides of one
   missing ingredient)"** with the operator-vs-metric-map qualification stated
   inline, and the classification kept at *documentary consistency*. Not upgraded to
   mathematical identity.
8. **No payload**, per the review's recommended disposition.
9. Scope bounds held: items 220-226, the item-217 class (P), item-218 Lemma O and
   TIE-3 are cited as records, not re-derived; the item-226 no-go and (*) untouched;
   LINEAR framing permanent; input (I) stays a hypothesis and the item-225 fork is
   untouched; no label changed.

## Round-1 to round-2 change list

| finding | correction | location in this file |
|---|---|---|
| **F1 (major)** — the round-1 claim that the mechanism is asserted rather than derived is false; appH L4922-4979 derives it | Result 2 rewritten with the review's Corrected-snippet wording: the mechanism **is derived** for the square-locked-block, connection-held class; the composite coefficient is conditional on `ass:emergent-op` and the Repair-II trace class; **Branch B stands**; AV-1 unaffected and sharpened | **Result 2**; **survey row 3**; **classification rows** 5-6 (new); **AV-1** paragraph; **AV-2** transfer paragraph (justification dropped) |
| **F2 (major)** — the table is not exhaustive | Two new rows added: **row 14** appH L5583-5604 (derived `W_R`, `W_X`; emergent identification withheld at L5604) and the expanded **row 3** (appH L4922-4979). Plus **rows 15-17** for ch02 L162-164 (`eq:GHY`), ch10 L328 (Lie derivative — a transformation law), ch12 L11/L87 (`eq:GHY-again`). Table heading **scoped** to "the mentions relevant to the edge's functional criterion" | **Survey section (ii)**, rows 3, 14, 15, 16, 17; heading scoped |
| **F3 (minor)** — 16 of 42 hits are Osterwalder–Schrader | Result 1 now states **42 total / 16 false positives / 26 semantic**, lists the appH line numbers, notes ch10 L328 is a transformation law, and records that the scan is a **superset** so the negative is unaffected | **Result 1**; **survey section (ii) preamble**; **classification row 2**; live probe `F3b` |
| **F4 (minor)** — line offsets | "ties derivative indices to tangent indices" → **appH L5084-5085** (the review said L5083-5084; L5083 is the preceding line — recorded, not silently adopted); the follow-up "such an ingredient ... assumed, not derived" stays **L5086-5088**; ch04 frame-positing → **L25-28** ("No Einstein equation is derived here" ends L28); `\(\rho^2X\)` sign → **L5213-5214**; row 7 now carries the manuscript's **exact appH L2590** text | **Survey rows 7, 9, 10**; **AV-1**, **AV-2**; probes `F4a`-`F4d` |
| **F5 (minor)** — "the same missing object" over-strong | Softened to **"the same emergent-metric specification gap (two sides of one missing ingredient)"** with the inline qualification that `ass:emergent-op` is an assumption about the **fluctuation operator** while ch17's criterion is a requirement about a **metric map**; the dependency chain's `==` now carries an explicit interpretive note; classification kept at **documentary consistency**, not upgraded | **Result 3**; **dependency chain (iii)**; **classification row 8**; probe `F5a`/`F5b` |

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger applies (gatekeeper concurs: MILESTONE
none). Nothing is derived that closes a critical-path step; no label changes; no
core-structure change. Round 2 is a record correction from existing sources.

## Status-label recommendation

Critical-path list re-derived from the current sources:

- **ch17 `sec:ch17-done`** names, for the matrix-derived label: A, B, C, D1, E, F,
  G-derived, N (ch17 L653, L715, L726).
- **appH ledger section heads**: A (L16), B (L2203), C (L3023), D (L3259), E (L4303),
  F (L4556), G (L5793), N (L6439) — all `Status: OPEN. Priority: CRITICAL PATH.`;
  H (L6004), I (L6130), J (L6275) all `Priority: OPTIONAL`.
- **Correspondence, flagged not escalated:** ch17 names **D1** and **G-derived**; the
  appH section heads are **Problem D** and **Problem G**, with D1 / G-derived as the
  sub-scopes named in the ch17 completion criterion (appH L3244, L3408, L3561 use
  "Problem~D1" inside the D section). A naming correspondence, not a status
  disagreement.
- Problem B: `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME
  CONDITIONAL.` — verbatim at L2203-2205.

**Labels affected: none.** The exact-sentence status count is **22** (verified live,
`A-CTRL2`); there is no payload, so it stays 22.

## Author decision needed

**None.** Every judgement call is routine and is recorded under "Decisions Taken".
No label, scope statement, Chapter 17 scope, critical-path set or core assumption
changes. No structural change to the NAMCG core is proposed.

## Remaining open step

To close the **original** target of Problem B (both clauses):

1. **The first clause** — derive \(\delta S_D=0\) at fixed volume for the tensor
   (non-conformal) block from the microscopic action (appH L2226-2227; ch17
   L126-137). The completion criterion; untouched here.
2. **The second clause** — a derived map \(g^{(0)}\mapsto g\), i.e. a discharge of
   `ass:emergent-op` or a replacement derived ingredient (ch17 L134-137; appH
   L5092-5095). Nearest open route: **AV-1** (relax H2), now with appH L4922-4979 as
   the derived H2-fixed baseline to be compared against.
3. **DERIVED status at the matrix-derived scope** additionally requires Problem A
   (`ass:dictionary`), chain 4, PARKED (ch17 L674-676).

## Special instructions for the gatekeeper

- **Scope limits.** Bounded dependency/consistency package; **no new mathematics
  about the induced action**. "The area datum is `\mathsf A`" establishes the
  *split*, not the *coefficient*.
- **What must not be asserted:** that an induced-action functional exists; that
  `ass:emergent-op` is discharged; that AV-1 succeeds; that the given-metric
  literature supplies anything usable; that any label changed; that Problem B moved.
- **Re-check, in this order:** (a) the pins, including that the three frozen r1
  artifacts are byte-identical (group P); (b) the gating citations appH L5092-5095,
  ch08 L313-314, ch17 L134-137 against live bytes; (c) the **new** group C5
  coefficient identity — I got this wrong once (a spurious factor 2 from my own
  algebra) and the clean result is ratio exactly 1; (d) the F-group teeth, in
  particular that F1b really proves the retracted claim is absent and F3b reproduces
  42/16/26 live.
- **One deviation from the review, reported not hidden:** F4 gives the
  "ties derivative indices" citation as L5083-5084; against live bytes the phrase
  spans **L5084-5085** (L5083 is "quadratic tests of Section~..."). I cite the
  live value and accept `F4a` matching either. Similarly ch04 is cited as L25-28
  rather than L25-27 so that "No Einstein equation is derived here" (which ends
  L28) is inside the range.
- **Residual risk now much reduced.** Round 1's main risk was an unread appH range;
  the review supplied it and I read L4922-4979, L5583-5604, ch02, ch10 and ch12 in
  full this round. The remaining unread ranges are the `chapters/*.tex` files not
  bearing on this edge, which nothing here rests on.
- No `\ref` additions (no payload). No citations added; `IyerWald1994` and
  `JacobsonKangMyers1994` are existing manuscript entries quoted in passing and are
  confirmed present in `bib/namcg.bib` by the review — I did not re-run citecheck
  this round, so treat that as **review-verified, not independently re-verified**.