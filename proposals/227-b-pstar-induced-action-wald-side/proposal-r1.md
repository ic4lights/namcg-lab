# Proposal 227-b-pstar-induced-action-wald-side, round 1

Frontier edge `B.nonblock-h2-induced-action-wald-side` (rank 8, standing head,
`state: untried`). Dispatch: pathfinder chain-3 pick, round 1.

## Result

**BRANCH B — the honest bounded / no-input outcome.** The induced-action functional
is **not stated in any source**, and the sources do not merely fail to state it: they
record positively that it cannot be read off the displayed action, and they name the
upstream step whose discharge would supply it.

Three results, all bounded, none a closure:

1. **A declared-protocol search over every `chapters/*.tex` finds no induced-action
   functional** (42 mention sites of "induced action / Wald / Gibbons--Hawking" across
   4 files; none states a functional of the emergent metric with a derived coefficient).
   The two coefficients the edge would need are recorded in the manuscript as a **name**
   (ch06 L234: `1/(4G_eff)` "is a name for the coefficient of `\delta A`") and as a
   **declared condition** (ch17 L235-236: the sign of `G_eff` "is a declared condition ... not a
   derived result").

2. **The gating relation is stated in the manuscript itself**, not only in the frontier
   record. appH L5092-5095: *"the missing step of Problem~F includes discharging
   Assumption~\ref{ass:emergent-op}, or replacing it by another derived ingredient."*
   ch08 `rem:ch8-scaffold-vs-emergent` (L296-315): *"Discharging
   Assumption~\ref{ass:emergent-op} is part of Problem~F."* (L313-314) This is stronger and more
   precise than the frontier record's "supplied by nothing upstream": the obstruction is
   a **documented dichotomy** (scaffold operator vs emergent-metric operator) whose
   scaffold side is recorded as failing, with a stated mechanism that is itself **not
   derived** anywhere (ch08 poses it as an exercise, L381-385).

3. **A consistency finding: the wald-side edge and the Problem-F block need the same
   object.** ch17's B closure criterion requires "a specified map `g^(0) -> g`"
   (ch17 L134-137); `ass:emergent-op` (ch08 L287-294) asserts the fluctuation operator is built on `g`, not `g^(0)`; appH records that discharging it is part of Problem F. The B Missing step's
   "relation to the *emergent* metric" clause and the Problem-F block are therefore the
   **same missing object seen from two sides**. A discharge of `ass:emergent-op` would
   deliver to the B Missing step; it would **not** by itself deliver
   `\delta S_D=0`, which stays a separate clause.

**No manuscript payload is earned.** This is a bounded dependency/consistency result of
the item-225 class (a fork statement may legitimately ship no text). It changes nothing.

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
  (\(\delta S_D=0\)) is untouched by this package and remains the completion criterion.
- **Dependencies (all live, re-derived from current sources):**
  - `ass:emergent-op` (`chapters/ch08-heat-kernel.tex` L287-294) — an **assumption**;
    "The displayed action does not supply the operator" (`rem:ch8-scaffold-vs-emergent`).
  - Problem F Missing step (appH L4565-4572) — gauge-fixed operators, weights,
    per-sector proper-time limits, thresholds, continuation, counterterm scheme, then
    \(a_1\) and curvature-linear \(a_2\).
  - `F.eh-locked-tensor`: `state: blocked-by:author-direction` (item 128 PAUSED by
    author 2026-11-25/26, rank 30). `F.coeff`: `state: closed-by-123-integrated`, but
    item 123 is a **conditional Alternate-scope truncation record explicitly NOT
    closure** (its own review: "F remains Status: OPEN, Priority: CRITICAL PATH,
    Completion: PROGRAMME-CONDITIONAL").
  - `ass:dictionary` (Problem A) — gates the chart identification; **chain 4 PARKED**
    (ch17 L671-676: "A derivation of B or F that still invokes
    Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A is.").
- **Classification: PROGRAMME-CONDITIONAL.** Unchanged. No label touched.

## Source reading

**Digest + targeted reads.** `make_digest.py --check` printed `DIGEST CURRENT`, but the
tree is permanently dirty (`dirty-chapters: yes` in the digest header), so per the
standing memory note that check is **not** evidence of freshness. Every anchor-critical
line was re-read against live bytes and every pin re-hashed (group P of the verification
script, all MATCH the dispatch). No file was unreadable.

Read in full:
- the complete frontier edge record and its post140 / post143 / post225 / post226 notes;
- the `F.coeff` and `F.eh-locked-tensor` frontier records;
- appH L2199-2243 (Problem B head, ledger label, Missing step, first paragraph after);
- appH L2526-2545 (Moser/covariant variables, the Iyer--Wald "Consequence" paragraph);
- appH L2584-2592 (fibre-linear measure factors, Poisson limit);
- appH L2913-2962 (the item-215 paragraph in full: data A, Y, Z, the metric and
  holonomy data, the three replicas, the \((6,2)\) content, the closer);
- appH L3680-3692 (boost-invariant completed action, "not examined");
- appH L4552-4573 (Problem F head, ledger label, Missing step);
- appH L5014-5030 and L5077-5100 (scaffold rotations; "What the two preceding results
  imply for Problem F");
- appH L5205-5216 (the \(\LUV^2\) quadratic form and the induced-EH sign condition);
- ch17 L112-146 (bearing, Problem B and C criteria), L224-255 (induced EH density,
  `eq:Z-sigma`), L660-694 (ordering, the `ass:dictionary` gating, alternate scope);
- ch08 L278-330 (`ass:emergent-op` L287-294, `rem:ch8-scaffold-vs-emergent` L296-315), L120-145
  (`eq:W-expand`), L378-392 (the exercise list);
- ch06 L205-240 (`eq:first-law` L218-224, the area-term paragraph L230-234);
- ch04 L1-40 (the frame is posited);
- `reports/ledger.md` `## 220`-`## 226` blocks (tail) and the induced-action mentions
  within them.

Not read in full (targeted greps only, and nothing in this proposal rests on them):
the remaining `chapters/*.tex` files, `reports/sme-scout-*.md` (pointers only), and the
item-220..226 proposal folders (consumed records; I re-prove none of them).

## Research and reasoning

### (i) What the area clause requires exactly

Two clauses, from two sources, and they must be read together:

- appH L2228-2230: *"establish the area contribution and its relation to the
  **emergent** metric without presupposing that metric"* and *"relating it to the
  emergent metric still requires a specified map between them."*
- ch17 L134-137: *"Closure requires ... a specified map \(g^{(0)}\mapsto g\), and no use
  of an already-existing metric."*

So the clause is **not** "compute an area". It is: produce a **map** from the scaffold
metric to the emergent metric, and show the area contribution is expressed through it,
without presupposing the target. The replica insertion on the scaffold computes a
response to \(g^{(0)}_{\mu\nu}\); the emergent-metric statement needs the map.

### (ii) Every induced-action / EH-coefficient mention, and what each establishes or withholds

| # | src | what it states | what it withholds |
|---|---|---|---|
| 1 | ch06 L230-234 | `\delta A` "is computed from the emergent metric"; `1/(4\Geff)` is "the Bekenstein--Hawking relation that Chapter~8 will match to the heat kernel" | **"Until then, \(1/(4\Geff)\) is a name for the coefficient of \(\delta A\)."** The prefactor identification is explicitly *not justified* here |
| 2 | ch08 L287-294 `ass:emergent-op` | the fluctuation operator `\mathcal O_\eta` "is built from the emergent metric ... and not from the scaffold" | It is an **assumption**, in a chapter that says of its own heat kernel: "This is an assumption of the chapter, not a consequence of the action" (L283-285) |
| 3 | ch08 L296-315 `rem:ch8-scaffold-vs-emergent` | **the mechanism**: with the operator built from \(g^{(0)}\) and the internal connection at a background value, "no term of the one-loop action that grows with \(\LUV\) ... contains a derivative of the condensate", so the `\LUV^2` curvature term multiplies the curvature of \(g^{(0)}\) | The mechanism is **asserted, not derived**; ch08 L381-385 poses the comparison as an **exercise**. "Discharging `ass:emergent-op` is part of Problem~F" |
| 4 | ch08 L120-145 `eq:W-expand` | the sector heat-kernel expansion whose `\LUV^2` term carries the curvature coefficient | "The expansion `eq:W-expand` and Theorem `thm:Geff` are stated for operators built on \(g\), that is, **under this assumption**" (L313-314) |
| 5 | ch17 L226-236 | the induced EH **density is computed exactly** for the Repair-II trace class: `\(\sqrt{-g}R=-6\Omega\Box\Omega = 6(\partial\Omega)^2\)` up to a total derivative | "that sign of \(G_{\mathrm{eff}}\) is a **declared condition** (Chapter~8, Problem~F), **not a derived result**". Also: it is a density identity on a posited conformal factor, not a varied functional |
| 6 | appH L2526-2545 | the **Iyer--Wald identity is used** for an induced density \(L_r\); the charge relation of \cite{IyerWald1994} holds for every \(r\) | "the Iyer--Wald identity for the induced density **does not select** \(r\); the response \(T_\eta\) to \(\gamma\) is **not identified here with** \(T^{\mathrm{op}}_{\mu\nu}\) of `eq:first-law`"; "use no metric other than the pull-back of the matrix contraction \(\eta\), and **give no value or sign of** \(G_{\mathrm{eff}}\)" |
| 7 | appH L2584-2592 | the substitution `\(\Lambda^2_{UV,s}\mapsto(1+2\sigma_s)\Lambda^2_{UV,s}\)` and `\(1/G_A-1/G_T=(1+2\sigma_v)2\Lambda^2_{UV,v}/\pi\)` | "They do not ... **derive** `ass:emergent-op`, or **identify \(G\) with the emergent metric**" |
| 8 | appH L5014-5024 | the one-loop conformal-mode kinetic term "keeps the sign of `lem:msigma`"; the opposite-sign term of `eq:Z-sigma` "is **not produced in this calculation**" | it "arises from the induced Einstein--Hilbert term, that is, from the operator built on the emergent metric" — i.e. from the assumption, not from the calculation |
| 9 | appH L5077-5097 | **the strongest record**: "neither the displayed action nor its quantum corrections give the composite-metric fluctuation ... an induced Einstein--Hilbert term"; "These structures need an ingredient that ties derivative indices to tangent indices"; `ass:emergent-op` "is **assumed, not derived**" | "the scaffold contributes ... only through the curvature of \(g^{(0)}\), **not through that of the composite metric**; the missing step of Problem~F includes discharging `ass:emergent-op`, **or replacing it by another derived ingredient**"; "No value or sign of \(G_{\mathrm{eff}}\) follows" |
| 10 | appH L5205-5216 | mode coefficients; a positive induced EH term on the two transverse-traceless-type modes **only if** \(N_{\mathrm{tot}}>24\) | "a statement about the Maxwell-kernel coefficient on these modes" — a **sign/condition**, not a functional |
| 11 | appH L3105-3112 | the induced EH term "adds to the kinetic coefficient of \(\sigma\)" | "so it does **not** fix a physical pole mass, mixing or Cassini coupling"; `eq:Z-sigma` is conditional on the sign of `eq:Smicro` and the declared curvature convention |
| 12 | appH L3686-3688 | — | "Whether higher-order terms, a kinetic term for \(\omega_\mu\), or **an induced action change this is not examined**" |
| 13 | appH L2961 (item-215 closer) | — | **"They do not treat the induced-action side of these data"** ... "its identification with a region of the emergent spacetime **uses** `ass:emergent-op`" |

**What is recorded on the area side (the one partial positive).** The item-215 paragraph
(appH L2916-2919 for the data, L2935 for the identification) identifies the **area-carrying datum structurally**:
\[
\mathsf A=\frac{F'(0)}{F(0)^3}\int_\Sigma\delta a\,\mathrm d^2x,
\qquad
R_{ijij}=-8F'(0)F(0)^{-3}\ \text{on}\ \Sigma,
\qquad
\mathsf A=-\tfrac18\int_\Sigma R_{ijij}\,\delta a\,\mathrm d^2x ,
\]
and records that \(\mathsf Y\) is "the part of the change of the normal-plane curvature
**not carried by the area variation**". So on the item-215 class the
**area / non-area split of the data is recorded**; what is *not* recorded is the
**coefficient** identifying the area term with an induced Einstein--Hilbert coefficient.
The comparison object exists structurally; its normalisation does not. (The algebra of
this identification is checked in group C1 of the verification script.)

**Why the ch17 density identity is not a surrogate.** It is (a) a *density identity* on
a posited conformal factor \(\Omega=1+\sigma/v\), not a functional whose first-order
variation is computed; (b) on a **different background class** (the Repair-II pure-trace
conformal mode, Problem C territory) from the item-215 class (rank-4 nonblock radial
block backgrounds with mixed, P-breaking components and \(\delta\rho=0\)); (c) with a
coefficient that is a declared condition. None of (a)-(c) is repaired by any other
source.

### (iii) The Problem-F dependency, verified from current sources

The chain, every link quoted above:

```
B Missing step, clause 2 ("relation to the EMERGENT metric")   appH L2228-2233
   needs a specified map g^(0) -> g                            ch17 L134-137
   == the object ass:emergent-op asserts                        ch08 L287-294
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
precise and slightly different in emphasis: it records the coefficient as an
**assumption** (`ass:emergent-op`) whose *discharge* is part of Problem F, together with
a positive record that the displayed action does not produce it. Both statements are
true; the manuscript's is the one with src. Nothing in this proposal turns on the
difference, but the frontier wording could be read as implying the coefficient is merely
awaiting a computation, which the manuscript does not say.

### (iv) What a resolution of the upstream block would deliver — and would not

**Would deliver** (conditional on a discharge of `ass:emergent-op`, i.e. on deriving
that `\mathcal O_\eta` is built on `g` or replacing it with another derived ingredient):
- the induced Einstein--Hilbert coefficient as a **computed** quantity rather than a
  name (ch06) or a declared condition (ch17);
- with ch17's "specified map \(g^{(0)}\mapsto g\)", the B Missing step's **second**
  clause: the area contribution expressed through the emergent metric;
- the induced-action side that item-215 explicitly withholds, making the A/Y/Z
  comparison well-posed rather than formal.

**Would NOT deliver:**
- \(\delta S_D=0\) at fixed volume (the **first** clause, and the actual completion
  criterion). It stays gated separately.
- DERIVED status for B at the matrix-derived scope: ch17 L674-676 — "A derivation of B
  or F that still invokes `ass:dictionary` is DERIVED only after Problem~A is", and the
  chart identification uses `ass:dictionary` (appH L2961). Problem A is chain 4,
  PARKED.
- any value or sign of \(G_{\mathrm{eff}}\) (appH L5097-5098 states none follows).

### The non-emergence hazard (recorded; not routed through)

The only named machinery for a wald-side induced action in the literature — the scout
Route 3 leads (Jacobson--Myers, Dong, Jacobson--Satz, Donnelly--Wall,
Frolov--Fursaev--Zelnikov) — is **local field theory on a given metric** (the post-140
note records exactly this). Such machinery *presupposes* the metric whose emergence is
the target, so consuming a conclusion from it would assume the conclusion. Per the
standing exclusion this route is **excluded outright**: not pursued, not proposed. It is
recorded here only so the next dispatch does not re-open it by omission. **No argument
in this package consumes a given metric**; every statement above is sourced from the
manuscript's own emergent-spacetime construction.

### Ranked open avenues (author directive 2026-11-20 / 2026-11-15)

The obstruction of `rem:ch8-scaffold-vs-emergent` depends on five hypotheses. Listed,
with the relaxation each admits:

| hyp | statement | relaxation that could remove it |
|---|---|---|
| H1 | operator built from \(g^{(0)}\) | build it from `g` — **this is `ass:emergent-op` itself**, i.e. the block |
| H2 | internal connection **held at a background value** | let the connection sector fluctuate (core NAMCG content, items 211-226) |
| H3 | condensate \(\bar\Phi=(v+\sigma)\mathbb I\) (pure trace) | allow non-trace internal structure (the rank-4 class) |
| H4 | flat scaffold | non-flat scaffold |
| H5 | one loop | higher loops |

**AV-1 (positive-aimed, within-core, derivation-grade data for the F missing step).**
Relax **H2**: compute the `\LUV^2` curvature coefficient of the one-loop action with the
internal connection **dynamical** rather than frozen. This is core NAMCG content — the
connection sector, the \(\kappa_X\) weight and the \(\rho^2X\) torsion invariant are the
objects of items 211-226, and appH L5211-5215 already records that "for the connection
sector alone, \(\rho^2X\) has the opposite sign and dominates". If a term containing a
derivative of the condensate is produced, that is derivation-grade data for the named
missing step "discharging `ass:emergent-op`, or replacing it by another derived
ingredient" (appH L5092-5095). If it is not produced, the result is a bounded no-go in
the wider class H2-relaxed, with H1/H3/H4/H5 still open. **This is the avenue whose
success criterion is a positive output for a named missing step**, so it ranks first.
Whether it succeeds is unresolved; nothing here asserts it does.

**AV-2 (positive-aimed, but GATED — recorded, not proposed).** Relax H1 *and* H3
together: derive the "ingredient that ties derivative indices to tangent indices"
(appH L5086-5088) from the matrix algebra. This would discharge `ass:emergent-op`
outright. **Gated:** ch04 L29-32 records that the frame is *posited* ("it posits the
Repair~II spacetime-dependent condensate as the frame ... No Einstein equation is
derived here") and the chart identification uses `ass:dictionary`, which is Problem A —
chain 4, PARKED (ch17 L671-676). Per the derivation-first qualification this is a
**lead line, not a mintable edge**, unless a source names a route past the gate; none
does. What transfers from this package: the precise identification of *which* assumption
carries the block, and the record that the scaffold-side mechanism is undrived (so a
gate-past route would have to supply both sides).

**AV-3 (negative-aimed; bottom of the record).** Extend the ch17 induced-EH density
identity to the item-215 class. The classes differ in background, sector content and
setting (see (ii)); the plausible outcome is a class mismatch, i.e. the same no-go in a
further named class. Recorded at the bottom per the derivation-first rule; **not
proposed as the next package** while AV-1 is open.

**AV-4 (EXCLUDED).** The given-metric literature route. Excluded outright by the
non-emergence hazard. Not proposed.

**What transfers upstream (required by the directive).** AV-1 and AV-2 are Problem-F
targets, not B targets. If the orchestrator queues either, its output lands on the
Problem-F missing step ("discharging `ass:emergent-op`"), and the B Missing step's
second clause is a *consumer* of that output, not a co-target. A package aimed at the B
Missing step's **first** clause (\(\delta S_D=0\)) is a different target with no
source-named route and stays upstream-gated on Problem A for DERIVED status.

## Claim classification

| claim | class |
|---|---|
| The four source pins match the dispatch | **established** (verified this task, group P) |
| 42 mention sites; no chapter states an induced-action functional with a derived coefficient | **established** (declared search protocol, group S; the protocol is fixed before the verdict, so it cannot be tuned) |
| ch06 records `1/(4G_eff)` as a name; ch17 records the sign as a declared condition | **established** (verbatim quotes, groups A/S) |
| `ass:emergent-op` is an assumption; the displayed action does not supply the operator; discharging it is part of Problem F | **established** as *what the manuscript states* (verbatim, three independent src) |
| the wald-side edge and the Problem-F block need the same object (the map `g^(0) -> g`) | **established** as a documentary consistency result (ch17 L134-137 + ch08 L287-294 + appH L5092-5095) |
| the scaffold-side mechanism of `rem:ch8-scaffold-vs-emergent` is asserted, not derived | **established** (ch08 poses the comparison as an exercise, L381-385; no derivation found in a full-chapter grep) |
| on the item-215 class the area datum is `\mathsf A` and `\mathsf Y` is the non-area part | **established** (appH L2935, consumed record; algebra re-checked, group C1) |
| `N_tot = N_s+2-4n_D = 0` at (6,2); fixed-state datum `-4Y`; replica difference `= 4Y` with cancelling area parts | **established** (groups C2-C4; consumed item-215 record, arithmetic re-verified) |
| a discharge of `ass:emergent-op` would supply the induced-EH coefficient and the area clause | **conditional** (on the discharge; would NOT give `\delta S_D=0`, and would not give DERIVED status while `ass:dictionary` is invoked) |
| AV-1 (relaxing H2) could produce a condensate-derivative term | **conjecture / unresolved** — stated as an avenue, **not** asserted to succeed |
| AV-2 is gated on Problem A | **established** as a gating relation (ch04 L29-32 + ch17 L671-676) |
| the scout Route 3 literature supplies a usable functional | **not independently verified**, and **excluded** regardless (non-emergence hazard) |
| `\delta S_D=0` at fixed volume for the tensor block | **unresolved** — the completion criterion, untouched by this package |

## Proposed changes

**NONE.** No manuscript payload is earned.

Reasoning: the result is a bounded dependency/consistency statement whose content is a
*survey of what the sources already say*. Every individual sentence it records is
already in `chapters/` (quoted verbatim above with src). Inserting a paragraph would
duplicate existing text without adding a derivation, which the smallest-change rule
forbids. The item-225 precedent governs: a bounded/fork statement may legitimately ship
no text. The value of this package is that the **dispatch decision** for the next item
is now recorded with src — the wald-side edge's closability is resolved (Branch B), the
exact gating relation is pinned to three independent passages, and AV-1 is queued as the
positive-aimed successor with a stated success criterion.

Stale passages elsewhere: **none identified.** The only wording drift found is the
frontier record's "blocked Problem-F output" versus the manuscript's "assumption whose
discharge is part of Problem F" (recorded as a discrepancy flag above, in
`reports/graph/frontier.yaml`, which is outside my write scope and which I do not edit).

## Verification scripts

All in `proposals/227-b-pstar-induced-action-wald-side/`.

**Reproduction pack** (re-run exactly):

```
cd proposals/227-b-pstar-induced-action-wald-side
python -I verify227_r1.py
```

Expected invariant output: the final line is `VERIFY227R1 PASS` with
`TOTAL 72 pass, 0 fail` and exit code 0. Script sha1
`aa2315096d2b76e56eb549c17388509e3e92e9b6`; saved output
`verify227_r1_output.txt`, sha1 `57933d1006a1114e5cacb4815465aa3b387e8ede`, 96 lines.

Groups, and the positive control for each that proves the group can fail:

| group | checks | positive control (must FIRE) |
|---|---|---|
| P | 4 sha1 pins + 3 byte sizes | `P-CTRL` a wrong sha1 differs from the live hash |
| A | 28 quoted anchors, whitespace-normalised, each with a **declared expected count** | `A-CTRL1` an absent string counts 0; `A-CTRL2` the status sentence counts 22, so `==1` is false |
| L | 13 labels each defined **exactly once**, + `ass:emergent-op` used >1 | `L-CTRL` a fabricated label defines 0 times |
| C1 | `\mathsf A = -\frac18\int R_{ijij}\,\delta a` consistent with `\mathsf A=(F'(0)/F(0)^3)\int\delta a` | `C1-CTRL` prefactor `-1/4` leaves a nonzero residual |
| C2 | `N_{\mathrm{tot}}=N_s+2-4n_D` gives 0 at (6,2) | `C2-CTRL` `N_{\mathrm{tot}}(6,1)=4 \neq 0` |
| C3 | fixed-state functional at (6,2) is `-4\mathsf Y` | `C3-CTRL1` periodic vanishes at (6,2); `C3-CTRL2` a wrong content does not |
| C4 | `\tau_\Omega`(16A+2Y) `+` `-(3/2)\bar a_1`(-16A+2Y) `= 4Y`; area parts cancel; agrees with the replica difference at (6,2) | `C4-CTRL1` identical contributions leave a nonzero A-coefficient |
| S | the branch-deciding search: mention scan runs; the name/declared-condition disclaimers present; the item-215 and Problem-F records present | `S-CTRL` the absence check can report absence |

**Two failures were found and fixed during the run, and are recorded here rather than
hidden:** (1) five anchors failed because TeX wraps lines mid-quote — fixed by
whitespace-normalised matching with declared expected counts; (2) five anchors failed on
a halved backslash escape introduced by the patch heredoc — fixed by re-extracting the
exact bytes from the source. Separately, **C4 initially failed on my own arithmetic**
(wrote the second contribution twice with a spurious `-3/2` factor); the record's two
contributions are `(16A+2Y)` and `(-16A+2Y)`, summing to `4Y`. Corrected and
cross-checked against the replica difference (C4c). The controls fired correctly in
every case, which is why these were caught.

Symbolic output is a check, not a proof. The reasoning for every arithmetic claim is in
"Research and reasoning" above.

## Decisions Taken

1. **Branch B, not Branch A.** The dispatch's own closability condition ("a scoped
   package only if the originator states the induced-action functional with its src")
   is not met: no source states it. Manufacturing a surrogate from the ch17 density
   identity was considered and **rejected** — it is a density identity on a posited
   conformal factor with a declared coefficient, on a different background class from
   the item-215 directions. Recording it as a surrogate would overstate the sources.
2. **No manuscript payload.** Item-225 precedent. A survey of what the sources already
   say does not earn insert-only text; every sentence would duplicate existing src.
3. **Reported the frontier-vs-manuscript wording discrepancy** (iii) rather than
   silently adopting either wording. The manuscript's wording has src; the frontier
   record is a pointer, never authority.
4. **AV-1 ranked above AV-2** despite AV-2 being the more direct discharge, because
   AV-2 is gated on a PARKED chain and no source names a route past the gate. Ranking a
   gated avenue first would be the planner originating a preference the sources do not
   state.
5. **Did not re-prove any consumed record.** Items 220-226, the item-217 class (P),
   item-218 Lemma O and TIE-3 are cited as records, not re-derived. The item-226 no-go
   and the (*) replacement are untouched. The LINEAR framing of the `P_*` system is
   taken as permanent.
6. **Input (I) left a hypothesis.** Nothing in this package leans on either side of the
   item-225 OS-vs-Krein/BRST-majorant fork, and the fork stays live.
7. **The given-metric literature route was excluded, not merely deprioritised**, and is
   recorded in the proposal so the next dispatch does not re-open it by omission.

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger applies. Nothing is derived that closes or
partially closes a critical-path step; no label changes; no core-structure change; no
prior-claim error found in the integrated text. The package resolves a *dispatch
question* (the edge's closability) and pins a *gating relation* with src. I do not
claim a breakthrough; the gatekeeper decides.

## Status-label recommendation

Critical-path list re-derived from the current sources (not copied):

- **ch17 `sec:ch17-done`** names, for the matrix-derived label: A, B, C, D1, E, F,
  G-derived, N (ch17 L653, L694-726 region; D1 at L653/L715, G-derived at L726).
- **appH ledger section heads** carry the status lines: A (L16), B (L2203), C (L3023),
  D (L3259), E (L4303), F (L4556), G (L5793), N (L6439) — all
  `Status: OPEN. Priority: CRITICAL PATH.`; H (L6004), I (L6130), J (L6275) all
  `Priority: OPTIONAL`.
- **Correspondence, flagged not escalated:** ch17 names the critical-path items **D1**
  and **G-derived**; the appH ledger section heads are **Problem D** and **Problem G**,
  with D1 / G-derived as the sub-scopes named in the ch17 completion criterion
  (appH L3244, L3408, L3561 use "Problem~D1" inside the D section). This is a
  naming correspondence between the criterion and the ledger, not a status
  disagreement.
- Problem B: `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.`
  — quoted verbatim at L2203-2205.

**Labels affected: none.** Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.
The exact-sentence status count is **22** (verified live, `A-CTRL2`); a payload would
have made 23 — there is no payload.

## Author decision needed

**None.** Every judgement call above is routine (route, presentation, whether a payload
is earned) and is recorded under "Decisions Taken". Nothing here changes a label, a
scope statement, Chapter 17 scope, the critical-path set, or a core assumption. No
structural change to the NAMCG core is proposed.

## Remaining open step

To close the **original** target of Problem B (both clauses) the following would still
be needed, in order:

1. **The first clause** — derive \(\delta S_D=0\) at fixed volume for the tensor
   (non-conformal) block from the microscopic action (appH L2226-2227; ch17 L126-137).
   This is the completion criterion and is untouched here.
2. **The second clause** — a derived map \(g^{(0)}\mapsto g\), i.e. a discharge of
   `ass:emergent-op` or a replacement derived ingredient (ch17 L134-137; appH
   L5092-5094). Nearest open route: **AV-1** (relax H2, the frozen internal
   connection).
3. **DERIVED status at the matrix-derived scope** additionally requires Problem A
   (`ass:dictionary`), which is chain 4 and PARKED (ch17 L674-676).

## Special instructions for the gatekeeper

- **Scope limits.** This is a bounded dependency/consistency package. It establishes
  **no new mathematics about the induced action**. Do not read "the area datum is
  `\mathsf A`" as an establishment of the area contribution: the *split* is recorded,
  the *coefficient* is not.
- **What must not be asserted:** that an induced-action functional exists; that
  `ass:emergent-op` is discharged; that AV-1 succeeds (it is a conjecture); that the
  given-metric literature supplies anything usable (it is excluded and was not
  verified); that any label changed; that Problem B moved.
- **Re-check, in this order:** (a) the four pins (group P); (b) the three src passages
  that carry the gating relation — appH L5092-5095, ch08 L313-314, ch17 L134-137 —
  against live bytes, since the whole Branch-B determination rests on them; (c) the
  declared search protocol in group S, in particular that it was fixed before the
  verdict and is not tuned to it; (d) the C4 arithmetic, which I got wrong once.
- **The one place I could be wrong:** my claim that the ch08 mechanism is "asserted,
  not derived" rests on a full-chapter grep of ch04/ch08 plus the exercise-list reading
  of ch08 L381-385. If a derivation of it exists in a chapter I did not read in full,
  that row of the survey table (row 3) and the AV-1 ranking both weaken. I flag this as
  the package's main residual risk.
- I made **no** `\ref` additions (no payload), so no label verification burden beyond
  group L. No citations were added; the two bib keys I quote in passing
  (`IyerWald1994`, `JacobsonKangMyers1994`) are existing manuscript entries quoted from
  appH, not new records — **not independently verified** against `bib/namcg.bib` this
  round, and none is proposed for addition.