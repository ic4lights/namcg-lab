# Proposal 239-b-stationarity-assembly, round 1

## Result

**The recorded structure does not derive the fixed-volume tensor-block stationarity.** The
assembly named by the frontier edge `B.nonblock-h2-stationarity-assembly` decomposes the
missing step (appH L2225-2234) into three sub-targets, and the item-235..238 conditional
inputs feed only one of them:

- **(T2) the area contribution** — established in the one-loop Poisson-limit class, as a
  recorded result: the first-order area response of the replica entropy is
  \(\delta S_D|_{\LUV^2}=\delta A_G(\Sigma)/(4G)\) with \(G\) the heat-kernel coefficient
  (appH L2854-2858, with the coefficient relation L2445-2449). Its reading as the
  *emergent*-metric area term requires the map (T3).
- **(T3) the map \(g^{(0)}\mapsto g\)** — not supplied. It is Assumption~\ref{ass:emergent-op}
  (ch08 L287-315), "assumed, not derived" (appH L5225); the identification of the coframe
  with \(\langle\Phi\rangle/v\) "is not derived" (appH L5289-5292); discharging it is part of
  Problem~F (appH L5230-5232).
- **(T1) the stationarity \(\delta S_D=0\)** — not derivable from the recorded structure. By
  the fixed-algebra first-law identity (appH L2210-2219), \(\delta S_D=0\) is the condition
  \(\operatorname{Tr}(\delta\rho_D H_D^{(0)})=0\) on the modular Hamiltonian
  \(H_D=-\ln\rho_D\) and the allowed state variations \(\delta\rho_D\). The item-235..238
  transmission data are **state-independent operator-domain / heat-trace data** of the
  one-loop cover operators: they fix the ray conditions, the angular spectrum and the
  heat-trace coefficients (hence T2), and carry **no data for \(H_D\) or for
  \(\delta\rho_D\)**. The identification of \(H_D\) with the matrix algebra is the missing
  step of Problem~A (appH L2190-2197).

**The obstruction is a localisation, not a no-go.** The stationarity is not shown impossible;
it is shown not reachable from the transmission-data family, whose success criterion is a
positive derivation of a *different* object (the area sector). The missing ingredient sits on
the modular/state side (Problem~A) and on the map (Problem~F); the Chapter 17 gating
(ch17 L674-676) applies: a derivation of B invoking Assumption~\ref{ass:dictionary} is
DERIVED only after Problem~A.

The dispatch question is answered: stationarity **No**, area contribution **Yes (conditional,
recorded)**, map **No**. No status, priority or completion label is changed; Problem B remains
**OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL**.

The derivation-first qualification did not trigger as a stop: the edge was dispatched
deliberately (chain-3 head, minted post-238, `closable_now` records "an honest bounded outcome
is admissible and closes nothing"), and the package reports the bounded outcome with the
localisation and the ranked avenues rather than extending an accepted no-go.

## Target and status

**Problem** (frontier edge `B.nonblock-h2-stationarity-assembly`,
`reports/graph/frontier.yaml` L4132-4149, pin `4629afc2ecbb6a8acf296abc5211abbb1c7c4014` /
3,561,304 B verified this session): chain-3 head, rank 9, state untried,
`prior_attempts: []`. `named_as`: review-238-r1 L81 avenue 2 / review-238-r2 L46 avenue (2) /
proposal-238-r1 Remaining open step item 2 / ledger ## 238 Routing / the manuscript anchors
appH L2204-2205, L2225-2234, L2369-2370. `closable_now` (L4148): "yes as a scoped
positive-aimed derivation package (researcher): assemble the identified transmission data
into the first-law variation on the cover across all sectors and show it vanishes for the
allowed fixed-volume variations without presupposing the emergent metric ... an honest bounded
outcome is admissible and closes nothing (no closure by scope); Problem B stays OPEN until the
Missing step itself is derived for the stated scope."

**Problem B ledger entry** (`chapters/appH-microscopic-proofs.tex`, pin
`8285d3b6f8f38c724e173f53a05025b8dd726bee` / 1,364,799 B verified), verbatim:

- L2202-2205: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The
  first-law identity is established, but the stationarity condition for the tensor block is
  not derived."
- L2225-2234 (Missing step): "Derive from the microscopic dynamics the entanglement-stationarity
  condition \(\delta S_D=0\) for the allowed fixed-volume variations, and establish the area
  contribution and its relation to the *emergent* metric without presupposing that metric or
  the fluctuation split of Chapter~5. For variations of the auxiliary scaffold, the replica
  insertion computes a response to \(g^{(0)}_{\mu\nu}\); relating it to the emergent metric
  still requires a specified map between them. Problem~B therefore remains open, although the
  fixed-algebra first-law identity is established."

**Chapter 17** (`chapters/ch17-agenda.tex`, pin
`76e2d8bfbb938631eae3295fa3caef30097e6e34` verified), verbatim:

- L664-665 (order): "Problem~B: derive the fixed-volume tensor-block stationarity from the
  microscopic action, not only for conformal variations."
- L674-676 (gating): "A derivation of B or F that still invokes Assumption~\ref{ass:dictionary}
  is DERIVED only after Problem~A is."

**Classification: PROGRAMME-CONDITIONAL.** The gating applies verbatim (the analysis lives in
the Poisson-limit chart language that uses Assumption~\ref{ass:dictionary}). Dependencies:
items 235-238 (consumed, ordinals 150-153), the first-law identity (established), the replica
insertion identity (conditional), the area-response paragraph (recorded), Problem~A (upstream
gate, author-parked on the routable side), Problem~F (the map).

## Source reading

**digest + targeted reads.** The compact digest `scratch/digest.md`
(`a4abf20b8ab1e1a1ecb290807266ad9ca7892c56` / 27,753 B, pin verified) was used for
navigation; `make_digest --check` is treated as vacuous on this permanently-dirty tree, so all
load-bearing pins were re-hashed at session start (listed under Verification scripts). No file
was unreadable.

Read IN FULL (the passages cited, edited or relied on):

- `chapters/appH-microscopic-proofs.tex`: L2190-2197 (Problem A missing step, gating context);
  L2199-2234 (Problem B entry, status, first-law identity, missing step); L2236-2371 (the
  item-235/236/237/238 payloads, read as consumed lineage); L2373-2393 (the anchor paragraph
  "Which first law is established"); L2395-2435 (replica insertion identity); L2437-2474
  (replica cone coefficient, area term, coefficient comparison); L2827-2860 (rotation-covariant
  directions with \(\delta\rho=0\); Dirichlet-to-Neumann data; first-order area response);
  L3100-3152 (doubling structure; Dirac reflection; pairing selection); L5214-5292 (the
  scaffold-vs-emergent status; the \(\Theta\)-built metric; "this identification is not
  derived").
- `chapters/ch06-entanglement-equilibrium.tex`: L28-83 (the two claims; Assumption
  \ref{ass:EE}); L109-116 (fixed volume); L213-283 (the first law, eq:first-law-zero, allowed
  variations).
- `chapters/ch08-heat-kernel.tex`: L280-320 (Assumption~\ref{ass:emergent-op}; the
  scaffold-vs-emergent remark).
- `chapters/ch17-agenda.tex`: L115-137 (Problem B criterion), L647-676 (order and gating).
- `reports/graph/frontier.yaml`: L4132-4149 (the target edge), L3362 (the item-231 dependency
  record), header pins.
- `reports/ledger.md`: ## 235-## 238 (L7691-7836, the lineage).
- `reports/sme-scout-20261218-0859.md`: read for leads only; its routes target the
  gluing-identification step (item 236, consumed), not the stationarity assembly; no route is
  imported as evidence.
- Lineage (read, not re-derived): `proposals/238-b-connection-sector-transmission-data/`
  (proposal-r1, review-r2), and the ledger entries ## 235-238.

No full scan is claimed (not required of the researcher; the full-scan obligation attaches to
the gatekeeper review if triggered).

## Research and reasoning

**Step 1 — the decomposition (from the recorded missing step).** The missing step (appH
L2225-2234) asks for three things: (T1) \(\delta S_D=0\) for the allowed fixed-volume
variations from the microscopic dynamics; (T2) the area contribution; (T3) its relation to the
emergent metric, "without presupposing that metric", via "a specified map" from the scaffold
\(g^{(0)}\). These are logically distinct: (T2) is a value of a variation, (T3) is an
identification of the metric it varies, (T1) is a vanishing condition.

**Step 2 — the recorded route and its three inputs.** The replica insertion identity (appH
L2395-2435, conditional on the path-integral assumptions) gives
\(\partial_\varepsilon S_D=\partial_n\langle\mathcal I_n\rangle_n|_{n=1}-\langle\mathcal
I_1\rangle_1\), so \(\partial_\varepsilon S_D=0\iff \partial_n\langle\mathcal I_n\rangle|_{1}
=\langle\mathcal I_1\rangle_1\) (verified, Section A). The same paragraph records the inputs
this application needs for non-conformal tensor-block variations (L2430-2435): "a specified
source or background deformation representing that block in the replica action, together with
the map from the auxiliary scaffold \(g^{(0)}\) to the emergent metric and the corresponding
area variation. Those inputs are not supplied by the displayed microscopic action." So the
recorded route requires (i) the tensor-block source deformation, (ii) the map (T3), (iii) the
area variation (part of T2).

**Step 3 — what the transmission data are.** The item-235..238 identifications are
operator-domain data of the one-loop operators on the replica cover: the ray transmission
\((\tau,\sigma)\) per sector, the angular spectrum, the radial boundedness, the Friedrichs
domain. They are computed from the doubling structure and the form-domain argument; they are
properties of the operators (symbols and domains), not of a state. They feed the heat-trace
coefficients of the cover operators (the flat-cone term, appH L2440-2444, "independent of the
connection and of the endomorphism"), hence the \(\LUV^2\) replica entropy and its first-order
background variation — the area response (appH L2854-2858):
\(\delta S_D|_{\LUV^2}=\frac{1}{48\pi}\sum_s w_s\operatorname{tr}\mathbb I_s\Lambda^2_{\mathrm{UV},s}
\,\delta A_G(\Sigma)=\delta A_G(\Sigma)/(4G)\) (verified, Section B, using the Einstein
coefficient relation L2449). This is (T2), established in the class.

**Step 4 — what the stationarity is.** By the fixed-algebra first-law identity (appH
L2210-2219), \(\delta S_D=\operatorname{Tr}(\delta\rho_D H_D^{(0)})\), so the stationarity
\(\delta S_D=0\) is the condition \(\operatorname{Tr}(\delta\rho_D H_D^{(0)})=0\) on the
modular Hamiltonian \(H_D=-\ln\rho_D\) and the allowed state variations \(\delta\rho_D\)
(ch06 def:allowed: variations of the condensate preserving the local vacuum character). This
is a condition on the *state* side. The modular identification — which operator of the matrix
algebra is \(H_D\) — is the missing step of Problem~A (appH L2190-2197).

**Step 5 — the localisation (the new synthesis).** The transmission data determine the
operators \(O_s\); the stationarity condition determines a relation between \(H_D\) and
\(\delta\rho_D\). These are different objects: \(H_D=-\ln\rho_D\) is a functional of the state
\(\rho_D\), not of the operator \(O_s\). A structural witness (Section D) makes this precise on
a fixed two-level algebra: the heat trace \(\operatorname{Tr}e^{-sH}\) is a state-independent
operator trace (its free symbols contain no state variable), while the stationarity residual
\(\operatorname{Tr}(\delta\rho\,H_D)=t\ln((1-p)/p)\) depends on the state parameter \(p\) and
vanishes only at the maximally mixed state. Two states with the same operator data (same \(H\),
same heat trace) have different residuals. Hence the stationarity residual is not a functional
of the operator/transmission data, and no extension of the transmission-data family can decide
it. **This is a localisation, not a no-go:** it says the transmission-data route cannot reach
the stationarity; it does not say the stationarity is undervivable by a route that supplies the
modular identification.

**Step 6 — the map and the gating.** (T3) is Assumption~\ref{ass:emergent-op}, assumed not
derived (ch08 L287-315; appH L5225, L5289-5292); discharging it is part of Problem~F, and the
item-231 dependency record (frontier L3362) states that discharging it "would deliver the B
area clause and the induced-EH coefficient but NOT \(\delta S_D=0\) and NOT DERIVED status for
B". The Chapter 17 gating (ch17 L674-676) applies to any derivation in the chart language.

**Step 7 — the answer to the dispatch question.** Stationarity (T1): not derivable from the
recorded structure (Steps 4-6). Area contribution (T2): established in the class, conditionally
(Step 3), with its emergent reading gated on (T3). Map (T3): not supplied (Step 6). The
item-235..238 inputs feed the area sector only.

**Comparison with the original target.** The original target is the full missing step
(T1+T2+T3). This package establishes that the transmission-data assembly reaches T2 only and
localises T1 and T3 to Problem~A and Problem~F. It does not close the target; it constrains
the route.

## Claim classification

| # | Claim | Class |
|---|-------|-------|
| 1 | The missing step decomposes into (T1) stationarity, (T2) area contribution, (T3) map | **Established — recorded** (appH L2225-2234 structure) |
| 2 | The replica insertion identity \(\partial_\varepsilon S_D=\partial_n\langle\mathcal I_n\rangle\|_1-\langle\mathcal I_1\rangle_1\) and the three inputs (i)-(iii) for tensor-block variations | **Established — recorded** (appH L2416-2426, L2430-2435); re-derived and checked, Section A |
| 3 | The area contribution \(\delta S_D\|_{\LUV^2}=\delta A_G(\Sigma)/(4G)\) in the one-loop class | **Established — recorded** (appH L2445-2449, L2854-2858); coefficient relation checked, Section B |
| 4 | The item-235..238 transmission data are state-independent operator-domain / heat-trace data | **Established — structural** (the data are domains/symbols/heat traces of the operators; items 235-238 integrated) |
| 5 | The stationarity \(\delta S_D=0\) is the condition \(\operatorname{Tr}(\delta\rho_D H_D^{(0)})=0\) on \(H_D\) and \(\delta\rho_D\) | **Established — recorded** (appH L2210-2219) |
| 6 | The stationarity residual is a state functional, not an operator functional | **Conditional — structural witness** (Section D, D1-D6); the witness shows the dependence on a fixed algebra, its NAMCG realisation is the analysis of Step 5 |
| 7 | The map \(g^{(0)}\mapsto g\) is Assumption~\ref{ass:emergent-op}, assumed not derived | **Established — recorded** (ch08 L287-315; appH L5225, L5289-5292) |
| 8 | The stationarity is gated on Problem~A (modular identification; ch17 gating) | **Established — recorded** (appH L2190-2197; ch17 L674-676) |
| 9 | Even discharging the map would not give \(\delta S_D=0\) | **Established — recorded** (item-231 dependency record, frontier L3362) |
| 10 | The assembly is blocked; the missing ingredient is localised to the modular side (Problem~A) and the map (Problem~F) | **Conditional — my analysis** synthesising 1-9; a localisation, not a no-go |
| 11 | Dispatch answer: stationarity No, area contribution Yes (conditional), map No | **Established — from 1-9** |

Unresolved steps consumed as scope: the modular identification (Problem~A, author-parked); the
map (Problem~F); the tensor-block source deformation in the replica action; the finite-matrix
continuum limit (Problem~A); the non-radial / per-ray / fibre-lift / Dirac-half /
polyhomogeneous inputs (the recorded open list of the item-238 payload).

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex` (Problem B section, `\label{sec:status-B}`).

**Insertion point (insert-only).** After the item-238 payload and before the anchor paragraph.
The item-238 payload ends at L2371 with `CONDITIONAL.`; L2372 is blank; the anchor is L2373:

```
\paragraph{Which first law is established (conditional; not closure).}
```

Anchor uniqueness re-verified this session by direct string count: the contiguous string
`\r\n\r\n\paragraph{Which first law is established (conditional; not closure).}` occurs exactly
once (count = 1). The payload is inserted after the item-238 blank line and before the anchor;
it ends with its own status sentence plus a blank line so the anchor paragraph follows
unchanged.

**What is kept.** All existing text is kept: the item-235/236/237/238 payloads and their scoped
non-treatment statements remain accurate about those paragraphs; the anchor paragraph and
everything after it are untouched. No equation is removed or replaced. No existing claim is
falsified: the new paragraph records a localisation adjacent to the assembly it analyses.

**Bibliography:** none. `cite_keys=set()` — the payload cites no literature; it refers to
Assumption~\ref{ass:emergent-op} and Problem~A by their existing labels (verified present:
`ass:emergent-op` at ch08 L288, `sec:status-A` at appH L13). No new BibTeX entries, so no
`citecheck` run is required this round.

**Payload mechanics (deferred to the revision round, item-237/238 precedent).** The fence below
is the DRAFT text. The revision round will ship canonical CRLF bytes (UTF-8, no BOM), the
`payload_kit` guards with the wrapped-closer `GuardConfig`, the backslash-survival guard, and
the out-of-repo compile certificate. Every number and identity in the fence is either recorded
(cited by line) or pack-verified (mapping under Verification scripts).

**DRAFT payload (not for integration until a gatekeeper ACCEPT and the revision round):**

```latex
\paragraph{The stationarity assembly and its localisation (bounded; not closure).}
Keep the setting of the paragraph on the transmission data of the connection sector and the
first-law identity above. The fixed-volume tensor-block stationarity \(\delta S_D=0\) of the
missing step decomposes into the stationarity itself, the area contribution, and the map from
the scaffold metric \(g^{(0)}\) to the emergent metric. The replica insertion identity above
converts the stationarity into an identity for the action insertion on the cover and records
that non-conformal tensor-block variations require a specified source deformation, the map and
the corresponding area variation, which the displayed microscopic action does not supply. The
identified transmission data of the preceding paragraphs are operator-domain data of the
one-loop operators on the cover: they determine the ray conditions, the angular spectrum and
the heat-trace coefficients, hence the area contribution, which is recorded at order
\(\LUV^2\) as the first-order area response of the replica entropy. They carry no data for the
modular Hamiltonian \(H_D=-\ln\rho_D\) or for the state variations \(\delta\rho_D\) of the
fixed-algebra identity, which is where the stationarity condition
\(\operatorname{Tr}(\delta\rho_D H_D^{(0)})=0\) lives, and the identification of \(H_D\) with
the matrix algebra is the missing step of Problem~A. The map from \(g^{(0)}\) to the emergent
metric is Assumption~\ref{ass:emergent-op}, which is assumed and not derived. The stationarity
is therefore not assembled from the transmission data: the assembly is localised to the
modular identification of Problem~A and the map of Problem~F, and a derivation of the
stationarity that invokes Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A.
These statements are for the Poisson limit, the Gaussian order, one loop, the fixed-state
replica, the radial block class, the flat cone model and the even ray count. They do not
derive the stationarity, the map or Assumption~\ref{ass:EE}, and they close nothing in
Problem~B. Problem~B remains open and PROGRAMME CONDITIONAL.
```

**Stale passages elsewhere:** none. The new paragraph does not contradict any recorded
statement; it records a localisation of the assembly the item-238 payload lists as not
performed. (The item-235/236/237/238 non-treatment lists stay as they are: they scope those
paragraphs.)

**Right-margin discipline:** every inline math fragment in the payload is short (longest:
\(\operatorname{Tr}(\delta\rho_D H_D^{(0)})=0\)); no display formula is needed; the
\(\delta S_D=\delta A_G(\Sigma)/(4G)\) identity is *not* set in the payload (it is cited, not
re-derived), so no long inline formula is introduced. The compile certificate in the revision
round will confirm no Overfull \hbox above 2pt is added.

## Verification scripts

**Files (this folder):**

- `verify239_r1.py` — the verification pack (sha1/size pinned in `JOURNAL.md`). 22 checks in
  sections A-E (A: replica insertion identity; B: area-coefficient relation; C: first-law
  decomposition; D: localisation witness; E: positive controls). Dependencies: `sympy` only
  (no numpy, no scipy).
- `verify239_r1_output.txt` — the saved stdout (sha1/size pinned in `JOURNAL.md`).

**Reproduction pack.**

- Command: `cd proposals/239-b-stationarity-assembly && python verify239_r1.py` (system Python
  with sympy; exit 0 iff every check passes).
- Expected invariant output (mechanically checkable before re-deriving):
  - `TOTAL: 22 checks, 0 failures` and `ALL CHECKS PASS`, exit code 0;
  - `A1` PASS — \(\partial_\varepsilon S_D=\partial_n\langle\mathcal I_n\rangle|_1-\langle\mathcal I_1\rangle_1\)
    from the definitions, for a generic \(\langle\mathcal I_n\rangle_n\);
  - `B3` PASS — \(\frac{X}{48\pi}\,\delta A=\frac{\delta A}{4G}\) with \(G=12\pi/X\) from
    \(1/(16\pi G)=X/(192\pi^2)\);
  - `D2`/`D4` PASS — the residual \(t\ln((1-p)/p)\) differs for \(p=3/10\) and \(p=2/5\) at the
    same operator data;
  - five `FIRE` lines (A-CTRL, A-CTRL2, B-CTRL, C-CTRL, D-CTRL): every positive control fires
    on its injected wrong input.
- Teeth: the five injected-error controls each flip exactly their target identity (a misapplied
  \((1-n\partial_n)\) operator; a wrong target sign; a wrong area factor; a wrong stationarity
  sign; a state-independent-residual claim). A control that does not fire fails its own check.
- Pins re-verified at session start (all MATCH the dispatch):
  - `chapters/appH-microscopic-proofs.tex` sha1
    `8285d3b6f8f38c724e173f53a05025b8dd726bee`, 1,364,799 B;
  - `chapters/ch17-agenda.tex` sha1 `76e2d8bfbb938631eae3295fa3caef30097e6e34`, 39,763 B;
  - `reports/ledger.md` sha1 `1da1dd38a877a2a656fd956d0922a5cbd4c320d5`, 1,173,840 B;
  - `reports/graph/frontier.yaml` sha1 `4629afc2ecbb6a8acf296abc5211abbb1c7c4014`, 3,561,304 B;
  - `scratch/digest.md` sha1 `a4abf20b8ab1e1a1ecb290807266ad9ca7892c56`, 27,753 B.
- Anchor: direct string count of the L2373 anchor (with preceding blank) = 1 (performed this
  session on the current file bytes).
- Payload-identity mapping (every number/identity in the DRAFT fence → source):
  decomposition → recorded L2225-2234; replica-insertion equivalence → pack A1-A4; three
  inputs → recorded L2430-2435; area contribution → recorded L2445-2449, L2854-2858 (cited,
  not re-derived; coefficient relation pack B1-B4); first-law identity / stationarity
  condition → recorded L2210-2219; transmission data state-independence → pack D1-D6
  (structural witness); map → recorded ch08 L287-315, appH L5225, L5289-5292; Problem~A gate →
  recorded L2190-2197, ch17 L674-676; "DERIVED only after Problem~A" → recorded ch17
  L674-676.

## Decisions Taken

1. **Route.** Pursued the assembly analysis as dispatched. The derivation-first stop did not
   trigger: the edge was dispatched deliberately with `closable_now` recording that "an honest
   bounded outcome is admissible and closes nothing", and the plausible outcome was a positive
   *localisation* (a named missing step for the obstruction), not a wider no-go. Rejected
   alternative: forcing a positive stationarity derivation — the record supplies no object for
   \(H_D\) or the map, and inventing one would be an unsupported input.
2. **Bounded result, not a no-go.** The package reports the assembly as *blocked and
   localised*, not the stationarity as impossible. Rejected alternative: a stronger
   "stationarity fails" claim — the heat-kernel area response is the fixed-state-replica
   geometry response, and the record does not settle its identification with the Assumption
   \ref{ass:EE} state variation, so a failure claim is not supportable.
3. **Payload shipped as a bounded record.** Although the result is not positive, a DRAFT fence
   is supplied because the localisation constrains the target (rule 8) and follows the
   item-235..238 lineage pattern of scoped records. Rejected alternative: no payload — the
   localisation would then live only in the proposal and the ledger routing.
4. **Dirac-sector scoping (orchestrator discretion exercised, per the dispatch).** The Dirac
   half of the locality assumption stays gated/blocked elsewhere (item-238 payload L2367-2368;
   the polyhomogeneous edge). The payload's sector list names the transmission data
   collectively and does not assert a Dirac-sector stationarity contribution; the scope sentence
   names the class. Recorded here; the Dirac half is not attacked.
5. **Even-ray scoping stated honestly.** The item-238 lattice result is even-ray-specific
   (odd-ray counterexamples \(m=3,5\), proposal-238-r1 item 4); the payload's scope sentence
   names the even ray count. Recorded.
6. **No re-derivation of lineage.** Items 235-238 are consumed; the package cites their
   integrated statements and re-verifies only the older recorded identities it relies on (the
   replica insertion identity, the area-coefficient relation, the first-law decomposition).
7. **No `\cite` in the payload** (`cite_keys=set()`), per the task rule; the assumptions and
   problems are referenced by their existing labels.

## Milestone assessment

**Routine.** No MILESTONE.md trigger fires from this package: Problem B remains OPEN (the
assembly is localised, not derived); no status, priority or completion label changes; no core
change; no scope change. The result answers a dispatched research question with a bounded
localisation; whether any trigger fires is the gatekeeper's call, not asserted here.

## Status-label recommendation

**None.** Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL (appH L2202-2205,
verbatim), and the ch17 gating (L674-676) applies verbatim. The current critical-path list
re-derived from ch17 L650-669 and the problem-ledger appendix: D1, C, F, N, B, G in the stated
order, with A and E attackable at any point (L671-676) — consistent with the standing rules; no
label is affected by this package.

## Author decision needed

**None.** No core change, no scope change, no label change, no structural question. (The
localisation recommends, for the orchestrator's routing only, that the stationarity target be
gated on Problem~A; this is a routing observation, not an author decision.)

## Remaining open step

What would still be needed to close Problem B's original target (fixed-volume tensor-block
stationarity \(\delta S_D=0\) from the microscopic action, the area contribution, and the map):

1. **Problem A (upstream gate).** The modular identification — an error-controlled
   identification of the algebraic inclusion generated by \(K_0\) (or \([\hat X,\Phi]\)) with
   \(H_D\) (appH L2190-2197) — supplies the object \(H_D\) on which the stationarity condition
   \(\operatorname{Tr}(\delta\rho_D H_D^{(0)})=0\) lives. Until then any B derivation invoking
   Assumption~\ref{ass:dictionary} stays PROGRAMME CONDITIONAL (ch17 L674-676). This is the
   only avenue whose success directly supplies a named missing object for the stationarity.
2. **The map (Problem~F).** Discharging Assumption~\ref{ass:emergent-op} (or replacing it by
   another derived ingredient, appH L5230-5232) supplies the map (T3) and completes the area
   clause (T2), but per the item-231 record does **not** give \(\delta S_D=0\).
3. **The tensor-block source deformation** (input (i), appH L2430-2432): a specified source or
   background deformation representing the tensor block in the replica action. Tied to the map.
4. **The other recorded open inputs** (the item-238 payload's non-treatment list): non-radial
   backgrounds; per-ray or non-uniform data; the matrix-fibre lift; the Dirac half of the
   locality assumption; edge modes of the gauge sector at \(\Sigma\); the polyhomogeneous
   expansion; the finite-matrix continuum limit. None of these can decide the stationarity from
   the transmission-data side (Step 5); they bear on the area sector and the class scope.

**Ranked avenues (derivation-first, per the 2026-11-20 directive).**
1. *Problem~A — the modular identification.* Success criterion: positive derivation-grade data
   for a named missing step (the object \(H_D\) for the stationarity). Upstream gate;
   author-parked on the routable side, so not dispatchable here, but it is the only avenue
   whose success directly supplies the stationarity's missing object.
2. *Discharging Assumption~\ref{ass:emergent-op} (the map).* Success criterion: the map (T3)
   and the completed area clause (T2). Positive-aimed but partial: it does not give
   \(\delta S_D=0\) (item-231 record), so it does not close B's stationarity.
3. *The tensor-block source deformation.* Success criterion: a specified representative of the
   block in the replica action. Positive-aimed input for the assembly; tied to the map.
4. *Record-only (bottom): extending the transmission-data family* (per-ray, non-radial,
   fibre-lift, Dirac half, higher orders). Its only plausible outcome for the stationarity is
   the same localisation in a further named class (Step 5), so it is not proposed as the next
   package while anything positive-aimed is open; it remains live for the area sector and the
   class scope.

**Transfer to the upstream gating problem.** Nothing in this package transfers to Problem~A
beyond the shared chart language; the localisation identifies \(H_D\) as the object A must
supply but does not advance A's derivation.

## Special instructions for the gatekeeper

- **Scope limits — what must not be asserted.** The payload is a *localisation*, not a no-go
  and not a closure. It must not be read as: the stationarity is impossible; the stationarity
  fails; Problem B is closed; the area contribution is established for the emergent metric
  (its emergent reading is gated on the map); the transmission data are useless (they fix the
  area sector). The payload's scope sentence names the class (Poisson limit, Gaussian order,
  one loop, fixed-state replica, radial block class, flat cone, even ray count).
- **The load-bearing claim to re-derive or scrutinise.** Step 5 / Claim 6: that the stationarity
  residual \(\operatorname{Tr}(\delta\rho_D H_D^{(0)})\) is a functional of the state and not of
  the operator/transmission data. The witness (Section D) is on a fixed two-level algebra and
  shows the state-dependence structurally; whether the NAMCG state is determined by the operator
  data (in which case the witness would not apply) is the point to check. If the NAMCG state
  \(\rho_D\) is a functional of the one-loop operator data alone, the localisation weakens to
  "the residual is determined by the operator data plus the state prescription", and the
  package's conclusion (the assembly does not reach the stationarity from the transmission data
  alone) still holds but the reason is restated.
- **Do not check the area response as new.** The area contribution is cited from appH
  L2854-2858 / L2445-2449 (recorded, conditional); the pack re-verifies only the coefficient
  algebra (Section B), not the heat-kernel computation.
- **Even-ray and Dirac scoping.** The payload names the even ray count and does not assert a
  Dirac-sector stationarity contribution; confirm this matches the item-238 scoping
  (proposal-238-r1 item 4; review-r1 L71).
- **ch17 gating.** Confirm the payload does not claim DERIVED status for B and repeats the
  gating verbatim.
- **Pack teeth.** If you re-run, expect `TOTAL: 22 checks, 0 failures`, exit 0, with five
  `FIRE` lines. Off-default values to try: the \(p=0.49/0.51\) pair in D5 (near the maximally
  mixed state) and the \(p=3/10\) vs \(2/5\) residual gap in D4.
- **Ordinal note.** This item would integrate at ordinal 154 (after 238 at 153); the periodic
  full-scan obligation was discharged at ordinal 153 (item 238 r1 review), so no full scan is
  due for this item unless the gatekeeper's rule-3/4 triggers apply (the payload changes no
  definition, assumption, scope or status passage, so 3(c)/(d) are not triggered).