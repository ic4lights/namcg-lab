# Proposal 225-b-os-versus-krein-majorant-reading, round 1

## Result

**Branch B — honest fork statement. The fork is live; the recorded framework forces neither reading.**

The edge `B.nonblock-h2-os-versus-krein-majorant-reading` asks whether the recorded NAMCG construction forces ONE reading of the half-space state space / reconstruction hypothesis — the OS (Osterwalder–Schrader) reading, i.e. input (I) — or whether the gauge-fixed Krein/BRST-majorant reading is genuinely live alongside it. The answer from the recorded sources is: **both readings are live; neither is forced.**

- Input (I) is a *stated hypothesis*, not a derived result. The manuscript says so in as many words: "The reconstruction is an input here: its positivity is not established on nonconstant backgrounds, at first order in \(t\) or for the Gaussian measure beyond its two-point function, and it is not inherited from a reflection of the matrix integral, by the statement on the matrix algebra" (appH L3006).
- The gauge-structure selection (appH L2996–3000) selects \(P_\ast\) among the three recorded pairings *conditional on* the OS test-algebra condition; it does not derive that the state space IS the OS reconstruction.
- Lemma O (appH L2994) cuts against *both* readings equally: no reflection of the slice is induced by a symmetry of the matrix algebra, so neither reading's pairing is inherited from the matrix integral.
- The Krein/BRST-majorant reading is raised as "a real fork" by the item-218 reviews (review-r1 avenue 3, review-r2 avenue 3) and carried by the frontier as the rank-8 chain-3 head, but it is *not developed in the manuscript*: no BRST complex, no Krein-space state-space construction, and no derivation of the chart-alone selection from the matrix theory is recorded. What IS recorded is the sign structure the reading appeals to (appH L3002; proposal-218-r1 §3 G5).

This package closes nothing, changes no label, and produces no integrable text. It states the fork precisely, bounds what each branch implies for the chain-3 mechanism and for the status ceiling, identifies the missing ingredient, and ranks the open avenues derivation-first.

## Target and status

- **Problem:** B.nonblock-h2-os-versus-krein-majorant-reading (chain 3, rank 8), the OS-vs-Krein/BRST-majorant fork on input (I).
- **Current status (problem-ledger appendix + ch17):** Problem B is OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL. The fork edge itself is state `untried`, rank 8, with `closable_now`: "conditional — a scoped package only if the originator states one reading with its src; otherwise an honest fork statement (closes nothing)" (frontier.yaml L3842).
- **Original target (Problem B, ch17 L121–137; appH Missing step L2225–2235):** derive \(\delta S_D=0\) at fixed volume as a Ward identity of the microscopic action, with a specified map to the emergent metric and without presupposing a metric. The fork is a *sub-question* about the reading of the half-space state space that feeds the RDM interpretation of the chain-3 mechanism; it is not the Problem-B completion criterion.
- **Dependencies:** the fork is not gated on Problem A for its *statement*, but its resolution feeds the RDM reading of the whole chain-3 mechanism (items 220–224). The PROGRAMME-CONDITIONAL status ceiling is independent of the fork: ch17 L671–676 gates every B result that invokes Assumption~\ref{ass:dictionary} behind Problem A regardless of which reading is adopted.
- **Classification:** PROGRAMME-CONDITIONAL. This package originates no new derivation; it is a consequential dependency/consistency resolution (hard rules 3, 6, 8).

## Source reading

**digest + targeted reads.** Digest status: `scratch/digest.md` CURRENT (26,904 B); `--check` is vacuous on this permanently-dirty tree, so every anchor-critical pin was re-verified against live bytes (see Verification scripts). No file was unreadable. No full scan is claimed (protocol 3 does not fire: this package changes no definition, assumption, scope statement or status passage).

Files read in full or in the cited ranges:

- `chapters/appH-microscopic-proofs.tex` (pin sha1 `d39752ea…`, 1,350,461 B, 6,769 CRLF, 21 status sentences): L2225–2235 (Problem-B Missing step); L2690–2773 (the chain-3 record, items 220–224, with the input-(I) hypothesis clauses at L2730, L2738, L2748, L2759, L2769); L2773–2812 (the Gauss-law edge sector and the Pairing sentence at L2796, re-tiered by item 219); L2954–2990 (items 216–217: the RDM along reflection-breaking directions; the Dirac fields, including L2979 "Which of \(P\) and \(P_\ast\) gives the conjugate … is not derived here"); L2991–3006 (item 218, the conjugate of the half-space state: the three pairings L2992, Lemma O L2994, the gauge selection L2996–3000, the reflected two-point forms L3002, the Consequence for \(\rho_D\) under input (I) L3004, the closer L3006); L4158–4186 (the recorded Krein/majorant structure in the Problem D/E paragraphs, L4169 and L4179).
- `chapters/ch17-agenda.tex`: L115–144 (the Problem-B criterion), L663–687 (the completion sequence; L671–676 the ass:dictionary gating).
- `reports/ledger.md` (pin sha1 `9969b893…`, 1,082,291 B): blocks ## 220, ## 221, ## 222, ## 223, ## 224 (L6353–6763).
- `reports/graph/frontier.yaml` (pin sha1 `ada9eb5f…`, 2,857,590 B): the edge record L3827–3847 with all post-notes, and the coupled positivity edge L3848–3869.
- `reports/sme-scout-20261215-1733.md` (pin sha1 `02bdbbb7…`): Task 3 (the RP/reconstruction side).
- `proposals/218-b-halfspace-conjugation/`: proposal-r1.md §3–4, proposal-r2.md avenue 3, review-r1.md avenue 3, review-r2.md avenue 3 (the origin of the fork).
- `proposals/220-b-pstar-connection-conditions-dtn/proposal-r2.md`, `proposals/224-b-pstar-nullspace-decomposition/proposal-r3.md` (how input (I) is stated as consumed).

## Research and reasoning

### 1. The two readings, stated from the recorded sources

**Reading 1 — the OS reading (input (I)).** The state space of the slice is the Osterwalder–Schrader reconstruction from the Euclidean Gaussian measure of the background with a pairing of the class "acts on the chart by \(x\mapsto\bar x=(x^1,-x^2,x^3,x^4)\) and on the fluctuations pointwise linearly, \(a(x)\mapsto L(x)\,a(\bar x)\), with a spinor lift" (appH L2992, L3004). The reconstruction imposes three conditions on the pairing (appH L3004; proposal-218-r1 §4):

- (a) invariance of the measure under the reflection;
- (b) a reflection-stable test algebra — for a gauge theory the gauge-invariant probes must map to gauge-invariant probes;
- (c) positivity of the reflected form.

On the radial block class, conditions (a)+(b) select \(P_\ast\) up to the constant \(c\) and the spinor lift (appH L3000, L3004), and condition (c) is verified at constant \(\bar\Theta\) at the two-point level for the scalar, Dirac and connection (gauge-invariant-probe) sectors (appH L3002). Under this hypothesis, \(\rho_D\) defined with \(P_\ast\) is the reduced density matrix of the state prepared by \(H_-\) for the whole content (appH L3004). This is the reading every chain-3 package since item 220 consumes as a stated hypothesis (appH L2730, L2738, L2748, L2759, L2769).

**Reading 2 — the gauge-fixed Krein/BRST-majorant reading.** The state space of the slice is not the OS reconstruction but a gauge-fixed (Krein-space) state space, and the physical inner product is the positive (majorant) form rather than the OS-positive form on the gauge-invariant algebra. The recorded content of this reading is the sign structure of the reflected two-point form on the connection components: under \(P_\ast\) the form on the components \(a^\mu\) at \(\alpha=1\) is indefinite, with \(a^1\) negative — a Krein structure — and the reflection of the chart alone gives the positive form, its majorant (appH L3002; proposal-218-r1 §3 G5: "P_* gives a^1 negative (the Krein structure; normal component A_2 is proportional to a^1). The chart alone gives a positive form, its majorant."). The item-218 reviews draw the consequence: "the majorant reading selects the chart-alone pairing" (review-r1 avenue 3; review-r2 avenue 3). The chart-alone pairing is the one with \(L=1\) (appH L2992), with the components \(a^\mu\) identified across the slice. The manuscript's own recorded use of "majorant … in the sense of Krein spaces" is at appH L4169 and L4179 (the Problem D/E commuting-background paragraphs), which is the structural analogue the fork appeals to.

### 2. What the framework forces, and what it does not

Three recorded facts bear on the fork:

**(F1) The gauge-structure selection (appH L2996–3000).** The pairing maps every matrix gauge transformation \(\delta a^\mu=\{x^\mu,\lambda\}=\Theta^{\mu\nu}\partial_\nu\lambda\) to a gauge transformation if and only if \(L(x)=c\,\Theta(x)\,\bar P\,\Theta(\bar x)^{-1}\); on the radial block class \(\Theta(\bar x)=\Theta(x)\) and \(L=c\,\mathrm{diag}(-1,1,1,1)\), i.e. \(P_\ast\) up to \(c\) and \(a\mapsto-a\). The chart-alone pairing maps the gauge transformations to those generated by \(\Theta\bar P\), "which is not antisymmetric" (L3000), so it does not map gauge transformations to gauge transformations; neither does \(P\). This is an exact statement about the three pairings. **Its force is conditional:** it selects \(P_\ast\) among pairings satisfying OS condition (b). It does not establish that the state space IS the OS reconstruction, and it says nothing about a reading in which condition (b) is replaced by a BRST-compatibility requirement.

**(F2) Lemma O (appH L2994).** No linear or antilinear automorphism or anti-automorphism of the Weyl algebra fixing the background reflects the slice (in four dimensions, \(\det M=1\) by the Pfaffian argument; in the Poisson limit a diffeomorphism with \(\phi^\ast\omega=\pm\omega\) preserves the orientation). So neither \(P\) nor \(P_\ast\) nor any slice-reflecting pairing is induced by a symmetry of the matrix algebra. This is exact, and it cuts against **both** readings equally: the closer records that the reconstruction "is not inherited from a reflection of the matrix integral, by the statement on the matrix algebra" (L3006). Lemma O blocks the most direct route to *either* reading.

**(F3) The sign structure (appH L3002).** Under \(P_\ast\) the reflected form is positive semidefinite on the gauge-invariant probes (the field strengths, the Dirac fields with the lift \(\Gamma_n\), the transverse scalars) and indefinite on the components \(a^\mu\) (with \(a^1\) negative). Under the chart alone it is positive on the components. Under \(P\) it is not a reflection of the OS kind at all ("it is not a symmetry of the Dirac kernel, and in the connection sector it does not map gauge-invariant probes to gauge-invariant probes", L3002). This is the factual basis on which the two readings diverge: the OS reading restricts to the gauge-invariant probes (where \(P_\ast\) is positive), the majorant reading uses the positive form on the full component space (where the chart alone is positive).

### 3. Why neither reading is forced

The OS reading is a hypothesis, not a derivation. The manuscript states this explicitly (L3006): the reconstruction is an input, its positivity is established only at the two-point level at constant \(\bar\Theta\), and it is not inherited from the matrix integral. The gauge-structure selection (F1) selects \(P_\ast\) *conditional on* OS condition (b); it does not derive condition (b) from the matrix theory.

The Krein/BRST-majorant reading is raised as "a real fork" by the item-218 reviews and carried by the frontier as the rank-8 chain-3 head. It is not developed in the manuscript: no BRST complex, no Krein-space state-space construction for the half-space state, and no derivation of the chart-alone selection from the matrix theory is recorded. What is recorded is the sign structure (F3) that the reading appeals to, and the chart-alone pairing's recorded *failure* of the gauge-structure requirement (F1) — a failure that is fatal only *within* the OS framework, not within a BRST framework where the gauge symmetry is carried by the BRST complex rather than by the pairing.

The framework is compatible with both readings at the level of the recorded statements:

- The OS reading is compatible with the gauge structure (it selects \(P_\ast\) via F1) and with the recorded positivity on the gauge-invariant probes (F3).
- The Krein/BRST-majorant reading is compatible with the recorded Krein structure (F3: the indefinite form under \(P_\ast\) with the chart-alone majorant) and with the chart-alone pairing's recorded positivity on the components (F3).

What would resolve the fork is a derivation of the state space from the matrix integral — showing that the half-space state space IS the OS reconstruction (ruling out the Krein/BRST reading and establishing input (I)), or that it is a gauge-fixed Krein space with a BRST structure selecting the chart-alone pairing (ruling out the OS reading). Neither derivation is recorded. Lemma O (F2) blocks the most direct route for both.

### 4. What each branch implies for chain 3

**Under the OS reading (input (I) adopted).** The chain-3 results (items 220–224: the \(P_\ast\) connection-sector conditions and DtN recompute, the linear solution space, the clause-(1) extraction, the smooth-class coupling step, the null-space decomposition) are input-free mathematics whose reading as statements about the reduced density matrix takes input (I) as hypothesis (appH L2738, L2748, L2759, L2769). The RDM reading holds under (I), and the whole chain stays PROGRAMME CONDITIONAL until Problem A (ch17 L671–676). This is the status the chain already carries; the fork does not change it.

**Under the Krein/BRST-majorant reading (the chart-alone pairing adopted).** The chain-3 results would lose their RDM interpretation. The chart-alone pairing does not map gauge transformations to gauge transformations (F1), so the \(P_\ast\) system that items 220–224 solve is not the system selected by this reading. Moreover, the Pairing sentence (appH L2796, re-tiered by item 219) records that "with the reflection of the chart alone the doubled coefficients of the connection operator on that class jump across the slice, and the flat-cone statement is not established for them here" — so the flat-cone area response, which is the object of the chain-3 mechanism, is not established for the chart-alone pairing. The chain-3 results would remain valid as mathematics about the \(P_\ast\) system, but their reading as the RDM response of the half-space state would be lost.

### 5. The cost of each branch

**OS reading:** the chain-3 mechanism carries the weight of an underived hypothesis (input (I)). The hypothesis is consistent with the recorded two-point positivity (F3) but is not established beyond it, and the whole chain stays PROGRAMME CONDITIONAL regardless (ch17 L671–676). The cost is borne as a standing plan-hazard: every chain-3 package must state (I) as a hypothesis, which items 220–224 have done.

**Krein/BRST-majorant reading:** the chain-3 mechanism loses its RDM interpretation, and the flat-cone statement is not established for the chart-alone pairing (L2796). The reading itself is not developed in the manuscript (no BRST complex, no Krein-space construction), so adopting it would require new structure that no record supplies.

### 6. The missing ingredient, and the ranked avenues

The fork is a gap about the *origin of the half-space state space*. The missing ingredient is a derivation of the state space from the matrix integral: either (i) a derivation that it IS the OS reconstruction (which would establish input (I) and select \(P_\ast\)), or (ii) a derivation that it is a gauge-fixed Krein space with a BRST structure selecting the chart-alone pairing. Lemma O blocks the most direct route for both: the reflection is not induced by a symmetry of the matrix algebra.

Per the derivation-first directive (2026-11-20), the avenues are ranked with positive-aimed routes first:

1. **The positivity edge (rank 10, `B.nonblock-h2-pstar-positivity-first-order-t`): positive-aimed; proposed as the next package.** It establishes the positivity of the \(P_\ast\)-built reflected two-point form at first order in \(t\) on radial block backgrounds, beyond the constant-\(\bar\Theta\) two-point level. Success would establish OS condition (c) on a larger class, strengthening the OS reading and the RDM interpretation of the chain-3 mechanism, and would supply a derivation-grade input that input (I) consumes. The frontier record notes the coupling: "input (I) requires this positivity for the reconstruction it posits, so the edge and B.nonblock-h2-os-versus-krein-majorant-reading are coupled" (frontier.yaml L3858). The scout's RP-failure results (Lu–Shao; Grosse–Wulkenhaar series) counsel that this RP must be proved, not assumed by analogy — a constraint, not a no-go for NAMCG (pointers only, not independently verified by this package).
2. **The Krein/BRST route: recorded at the bottom, not proposed.** No record names machinery for it (no BRST complex, no Krein-space state-space construction for the half-space state). Its plausible outcome is the same no-go in a further named class: the chart-alone pairing's failure to map gauge transformations to gauge transformations is already recorded (F1), and within any framework that retains the NAMCG gauge structure this failure persists. It is recorded here so the named sub-problem is not lost, and is not proposed as the next package while avenue 1 is open.

A resolution of the fork *against* the OS reading (route (ii) above) would require developing the BRST/Krein structure the manuscript does not contain; this is a structural change to the NAMCG core and is flagged, not proposed (see Author decision needed / Remaining open step).

### 7. Comparison with the original target

The Problem-B original target (derive \(\delta S_D=0\) at fixed volume from the microscopic dynamics, with a specified map to the emergent metric) is untouched by this fork. The fork is about the *reading* of the half-space state space that feeds the RDM interpretation of the chain-3 mechanism; the Missing step (appH L2225–2235) is upstream-gated on Problem A for DERIVED status and is not affected by which reading is adopted. The PROGRAMME-CONDITIONAL status ceiling is also unaffected: ch17 L671–676 gates every B result that invokes Assumption~\ref{ass:dictionary} behind Problem A regardless.

## Claim classification

| # | Claim | Classification | Src |
|---|---|---|---|
| 1 | The OS reading (input (I)) is a stated hypothesis, not a derived result | established (the manuscript says so) | appH L3004, L3006 |
| 2 | The gauge-structure argument selects \(P_\ast\) among the three pairings, conditional on OS condition (b) | established (exact statement) | appH L2996–3000 |
| 3 | Lemma O: no reflection of the slice is induced by a symmetry of the matrix algebra | established (exact) | appH L2994 |
| 4 | Under \(P_\ast\) the reflected form is PSD on the gauge-invariant probes and indefinite on the components \(a^\mu\); under the chart alone it is positive on the components | established (exact/numerical as recorded) | appH L3002; proposal-218-r1 §3 |
| 5 | The chart-alone pairing does not map gauge transformations to gauge transformations | established (exact) | appH L3000 |
| 6 | The flat-cone statement is not established for the chart-alone pairing | established (recorded as such) | appH L2796 |
| 7 | The Krein/BRST-majorant reading selects the chart-alone pairing | input/conjecture (raised in the reviews, not derived in the manuscript) | review-218-r1/r2 avenue 3; proposal-218-r1 §3 |
| 8 | The framework does not force one reading; both are live | established (by analysis of 1–7) | this package |
| 9 | The chain-3 results are conditional on input (I) under the OS reading | established (as recorded) | appH L2738, L2748, L2759, L2769 |
| 10 | The missing ingredient is a derivation of the half-space state space from the matrix integral | unresolved step | this package; appH L3006 |
| 11 | The positivity edge supplies a derivation-grade input the OS reading consumes | conditional (success would establish OS condition (c) beyond two points) | frontier.yaml L3858; this package §6 |

## Proposed changes

**none.** The fork is live; no integrable text is warranted. The analysis is recorded in this proposal and the frontier edge already carries the fork; no manuscript passage changes. No status sentence is added (the whole-file count stays 21). No `\label`, `\cite`, anchor or payload is introduced. This is the outcome the task anticipated ("most likely outcome of this item is analysis WITHOUT new integrable text; do not manufacture a payload").

Stale passages elsewhere: none identified. The item-219 re-tiering of the Pairing sentence (appH L2796) is consistent with this analysis and is cited, not changed.

## Verification scripts

`proposals/225-b-os-versus-krein-majorant-reading/verify_pins.py` — reproduces the source pins and the line-number probes this package cites, against the live bytes. It checks: the sha1 and size of appH, ledger.md, frontier.yaml and the scout report; the appH CRLF count (6,769), bare-LF count (0) and status-sentence count (21); the line-number probes at L2226, L2730, L2738, L2748, L2759, L2769, L2796, L2991, L2992, L2994, L2996, L3000, L3002, L3004, L3006, L4169, L4179; and two positive controls (L2770 and L3005 must NOT carry the cited probes, proving the probes are not vacuous).

**Reproduction pack.** Re-run command and expected invariant output:

```
cd <repo-root>
python -I proposals/225-b-os-versus-krein-majorant-reading/verify_pins.py
```

Expected: 27 `MATCH`/`FOUND` lines, the two positive controls `MATCH`, and the final line `ALL CHECKS PASS`, exit code 0. Any `MISMATCH`/`MISSING`/`FAILED` line is a failure (exit 1). Observed on the pins above: `ALL CHECKS PASS`, exit 0.

Symbolic output is a check, not a proof. This package originates no new mathematics; the verification is the source reading, which the script reproduces mechanically.

## Decisions Taken

1. **Branch B (honest fork statement), not Branch A.** The OS reading is a stated hypothesis (input (I)), not a derived result; the manuscript says so explicitly (appH L3006). The gauge-structure selection (appH L2996–3000) selects \(P_\ast\) conditional on the OS condition (b), but does not derive that the state space IS the OS reconstruction. The Krein/BRST-majorant reading is raised as "a real fork" by the item-218 reviews and is compatible with the recorded sign structure. Forcing Branch A would require restating input (I) as if resolved, which the task forbids and which the evidence does not support. *Rejected alternative:* Branch A with the OS reading stated as "the reading the framework adopts" — this would be accurate as a description of the manuscript's practice but would misrepresent the fork as settled, which it is not, and would violate the do-not-manufacture-a-resolution instruction.

2. **No integrable text.** The fork analysis does not produce a new mathematical result; it states what the framework does and does not force. The task warns against manufacturing a payload, and the fork is already recorded in the frontier and the ledger. Adding a manuscript paragraph would duplicate the frontier record and add no derivation.

3. **The positivity edge ranked above the Krein/BRST avenue.** Per the derivation-first directive, the positive-aimed avenue (the rank-10 positivity edge, which supplies a derivation-grade input the OS reading consumes) is ranked first; the Krein/BRST avenue (no named machinery; plausible outcome is the same no-go in a further named class) is recorded at the bottom and not proposed as the next package. This follows the author directive that avenues whose only plausible outcome is the same no-go go on the record at the bottom while anything positive-aimed is open.

4. **No status-label recommendation.** The fork does not affect any label. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Milestone assessment

**routine.** No MILESTONE trigger. The package states a fork that the records already carry; it does not derive a new result, close a missing step, change a label, or trigger M1–M5. The fork is a consequential dependency resolution (hard rule 8), not a breakthrough.

## Status-label recommendation

No label change. The critical-path list derived from the current ch17 criterion and the problem-ledger appendix: A, B, C, D1, E, F, G-derived, N. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. The fork does not affect any label, priority or completion classification.

## Author decision needed

**none.** The fork is live and is recorded as such; no author decision is required to state it. (If a future package were to propose developing the Krein/BRST structure for the half-space state, that would be a structural change to the NAMCG core and would go to the author; this package does not propose it.)

## Remaining open step

The fork is resolved by a derivation of the half-space state space from the matrix integral:

- **OS route (positive-aimed, proposed next):** establish the OS positivity beyond the two-point level and on nonconstant backgrounds — the rank-10 positivity edge `B.nonblock-h2-pstar-positivity-first-order-t`. Success would establish input (I) on a larger class and strengthen the RDM reading of the chain-3 mechanism. It would not by itself rule out the Krein/BRST reading, but it is the derivation-grade input the OS reading consumes and the only positive-aimed avenue the records name.
- **Krein/BRST route (recorded, not proposed):** develop the BRST complex and the Krein-space state space within the NAMCG framework and derive the chart-alone selection. No record names machinery for this route; its plausible outcome is the same no-go in a further named class.
- **Blocked route:** a reflection of the matrix integral is blocked by Lemma O for both readings (appH L2994, L3006).

The Problem-B Missing step (\(\delta S_D=0\) from microscopic dynamics, appH L2225–2235) is upstream-gated on Problem A for DERIVED status and is untouched by this fork. Chain 4 (Problem A) remains parked per scout Task 4 ("no routable edge, do not manufacture an A edge").

## Special instructions for the gatekeeper

- The package asserts **no new mathematical result**. It states what the recorded framework forces and does not force. Re-check, against the live bytes: (i) the quotation of appH L3006 ("The reconstruction is an input here"); (ii) the gauge-structure selection at L2996–3000 and its conditionality on OS condition (b); (iii) the sign structure at L3002 and the chart-alone majorant; (iv) the Pairing sentence at L2796 and its re-tiering by item 219; (v) Lemma O at L2994 and its bearing on both readings.
- **Must not be asserted:** that input (I) is derived; that the OS reading is forced; that the Krein/BRST reading is developed in the manuscript; that the chart-alone pairing is selected by any derivation; any status change; any new manuscript text.
- The fork is live. This package does not resolve it and does not propose to resolve it. The ranked avenues are pointers, not results.
- The literature pointers (scout Task 3: the Gupta–Bleuler/Krein triplet analyses as the closest logical-shape template; the RP-failure results as constraints) are **pointers only, not evidence, and are not independently verified by this package**. They are cited from `reports/sme-scout-20261215-1733.md`, which marks them arXiv-verified at abstract level.
- The do-not-re-prove list is respected: items 220–224 records, the item-217 class (P), item-218 Lemma O and TIE-3 are consumed as stated; this package re-derives none of them and touches none of them beyond citing them.