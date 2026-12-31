# Proposal 330-a-d1-induced-density-formula, round 2

**Package:** 330 · **Round:** 2 (revision) · **Problem:** A (`ass:dictionary`, the matrix-to-modular
map) · **Route:** (b), sub-problem 1, the (D-1)/(D-2) density distinction · **Edge:** 328 avenue 1
(frontier `next_A1_lead`, rank 2) · **Date:** 2026-12-30 · **Base:** `2de51a3` (HEAD; no agent commits).

**Round-1 record (for the diff).** `proposal-r1.md` 34,837 B, sha256
`3a2e0764d91c6315ecf836dabd7c8822ee480c043af2aa5eae18ed65f5a46077`; `verify_330_r1.py` 29,768 B,
sha256(16) `61a6c928daabf582`; gatekeeper `review-r1.md` 37,528 B, sha256
`6c374ec1ca43ab621e0fa2507642c25ac190ea72b9792a9d7c0fd9b988eae4e0` — verdict **ACCEPT WITH REQUIRED
REVISIONS**, 0 blocking, 2 major (F1, F2), 3 required-minor (F3, F4, F5), 4 informational (F6-F9),
flag **RESEARCHER-DECISION**. All three hashes re-measured this round and match the orchestrator's
record exactly.

---

## Result

**One sentence.** From the corpus's own recorded first-order data I resolve the (D-1)/(D-2)
conflation that package 328 exposed as the load-bearing defect: the two "induced densities" are the
induced densities of the **two faces of one recorded relabelling flow** \(T_\epsilon(y)=y+\epsilon\,
\theta_0 b(y)\) — the slice face is the flow **preimage** \(T_\epsilon^{-1}(\Pi)\), the region face
is the flow **image Jacobian** \(\det(DT_\epsilon)\) — and under the corpus's only recorded ambient
structure (reading (S), an **input**) the graph-restriction density has first-order coefficient
**exactly zero**, in structural contrast to (D-2)'s first-order coefficient \(\pm\tfrac12\theta_0 F\)
(the sign a convention the corpus's own transport resolves against the forward sign). The 327
symmetry clause is then **branch-conditional**: vacuous at first order on the (S)/(D-1) branch, and
**not** vacuous on the branch that 327's own hypothesis (H3) and 328's accepted record name, (D-2).

Concretely, three results (F1/F2/F3/F7 corrections applied; see "Round-2 revision"):

- **Result A (conditional on reading (S)).** Reading (S) — *the induced density of the
  graph-restricted one-particle space is the density induced by the recorded ambient Euclidean /
  Lebesgue structure* — is the only ambient-density candidate the corpus records (the symplectic form
  carries no density; the relabelling flow moves the region, not the slice). Under (S) the
  graph-restriction pairing is the ambient Lebesgue integral over the graph, forcing
  \[
    w_\epsilon=\sqrt{1+|\nabla\eta|^2},
  \]
  with \(\eta\) the slice height; substituting the corpus height record
  \(\eta=-\epsilon(\theta_0 b)_2+O(\epsilon^2)\) gives
  \[
    w_\epsilon \;=\; 1+\frac{\epsilon^2}{2}\,\bigl|\nabla(\theta_0 b)_2\bigr|^2\Big|_\Pi+O(\epsilon^3).
  \]
  The first-order coefficient is **exactly \(0\)**; the leading non-trivial coefficient is
  **profile-gradient-determined, not curvature-determined** (and orbit-dependent). **Scope of the
  increment over 328 (F7):** 328's accepted record (`proposal-r3.md` L690-692) *already* recorded
  that the corpus records the slice as a graph of first-order height \(-\epsilon(\theta_0 b)_2\) at
  L3569-3570, so the \(O(\epsilon)\) height is a corpus fact and only the density formula is 325's.
  What this package adds beyond that is (i) the ambient-density **reading (S)** itself and (ii) the
  explicit \(\sqrt{1+|\nabla\eta|^2}\) formula with its \(O(\epsilon^2)\) coefficient and its
  orbit-dependence. It does **not** discharge the (L-1) absence: reading (S) is not a corpus
  sentence, so the corpus still records no unconditional (D-1) formula.

- **Result B (established up to the sign convention the corpus records) (F3).**
  \(\det(DT_\epsilon)=1+\epsilon\cdot\tfrac12\theta_0 F+O(\epsilon^2)\) for the **forward** map; the
  **pullback** \(\det(DT_\epsilon)^{-1}\), which is the convention the corpus's own transport
  realises (appH L3582-3586, \(R_\epsilon=T_\epsilon^{-1}(R)\), with the boundary term carrying the
  minus sign), gives \(1-\epsilon\cdot\tfrac12\theta_0 F+O(\epsilon^2)\). The corpus never assigns a
  sign to "the Jacobian density of the relabelling" (L3653-3659 states only
  \(\operatorname{div}(\theta_0 b)=\tfrac12\theta_0 F\)), so (D-2) is established **up to** a
  convention the corpus resolves against the forward sign; the magnitude and the
  curvature-determination are convention-independent. The corpus identity
  \(\operatorname{div}(\theta_0 b)=\tfrac12\theta_0 F,\ F=dA\) (appH L3657) is re-derived
  symbolically for a general constant antisymmetric \(\theta_0\), together with its orbit invariance
  \(\operatorname{div}(\theta_0\partial\lambda)=0\).

- **Result C (established for the face identification; the density value is conditional) (F1).**
  The first-order coefficients \(0\) (D-1) and \(\pm\tfrac12\theta_0 F\) (D-2) differ
  **structurally**: (D-1) is quadratic in the graph gradient and sees only the \((2)\)-component of
  \(\theta_0 b\); (D-2) is linear in the flow divergence and sees the full antisymmetric contraction.
  They agree at first order **only when \(\theta_0 F=0\)**. Moreover (D-1)'s \(O(\epsilon^2)\)
  coefficient is **orbit-dependent** while (D-2)'s first-order coefficient is **orbit-invariant and
  curvature-determined**. The *identification* of the two corpus records with the preimage and image
  faces of one flow rests only on the flow identity and the corpus readings and is **established**;
  the *density value* on the slice face is claim 8, **conditional** on reading (S). The 327
  conditional sub-lemma anchors its density factor \(W\) to *both* appH L3596-3597 (the (D-1) record)
  and appH L3657-3659 (the (D-2) record); those are two distinct objects, and the sub-lemma conflates
  them.

**Consequence for the 327 sub-lemma (conditional on 327's model; branch-conditional) (F2).** The
restriction-map density factor is \(\sqrt{w}\). On the **(S)/(D-1)** branch,
\(\sqrt{w}=1+\tfrac{\epsilon^2}{4}|\nabla(\theta_0 b)_2|^2+O(\epsilon^3)\), so
\(W=\tfrac{d}{d\epsilon}\big|_0\sqrt{w}=0\) at first order, the cut-side factor
\([C_0,\Xi]+\{W,C_0\}\) reduces to \([C_0,\Xi]\), and the symmetry clause about \(W\) is **vacuous at
first order**. On the **branch that 327's own hypothesis (H3) and 328's accepted record name** —
327 `proposal-r4.md` L551-552, "carrying the same cut dressing with generator \(\Xi\) and **the same
relabelling Jacobian density**" (H3), i.e. the (D-2) object, and 328 `proposal-r3.md` L693-699,
"The sub-lemma's \(W\) is **(D-2)**, the cut-relabeling Jacobian, which *is* non-trivial" — one has
\(W=\pm\tfrac14\theta_0 F\neq 0\) and the symmetry clause is **not** vacuous. The headline
cancellation (which rests only on \(W\) being *shared*, per 328's F7 narrowing) is unaffected on
either branch. The non-trivial first-order structure sits in the state-side change
\(dC^{\mathrm{state}}/d\epsilon|_0\) (327 row 17, the named missing step) and the cut dressing
\(\Xi\). **Branch caveat (recorded, not resolved here):** the manuscript corpus does not record which
object the sub-lemma consumes; 327's own text uses both wordings, which is the conflation resolved
above. The vacuity statement is therefore branch-conditional in both directions and is recorded as
such. Which branch the ledger record should foreground is the RESEARCHER-DECISION resolved in
"Decisions Taken" (option (b): foreground the branch question itself).

**No closure.** Nothing here derives `ass:dictionary`, meets the Problem A item of
Section~\ref{sec:ch17-done}, or changes any status, priority or completion label. Problem A remains
`Status: OPEN`, `Priority: CRITICAL PATH for the matrix-derived label`, `Completion: PROGRAMME
CONDITIONAL`. Spacetime and the metric remain emergent; the Euclidean structure used is a recorded
ambient-structure **input** (the flat label-space measure of appH L126-133 and L3671), not derived
geometry.

---

## Target and status

- **Problem.** A — `ass:dictionary`, the matrix-to-modular map. Ledger label (appH L15-17,
  live-verified): `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion:
  PROGRAMME CONDITIONAL.`
- **Original target** (ch17 L721-723, `sec:ch17-done` item 1): "Assumption~\ref{ass:dictionary} is
  derived, or the chains of the other items are re-derived without invoking it. Renaming the same map
  does not meet this item." Route (b) sub-problem 1 (appH L3709-3719): construct the Presentation-A
  algebra (Definition~\ref{def:rhoD}) on nonconstant backgrounds with slice, canonical momenta, state
  and centre; sub-problem 2: an error-controlled identification with \(H_D\) or \(U_{\mathrm{ent}}\).
- **Exact edge attacked.** 328 avenue 1, frontier `next_A1_lead` (frontier L179, rank 2), verbatim
  from 328 `review-r3.md` L100. Anchors the sources give: (D-1) at appH L3593-3597, (D-2) at appH
  L3653-3659 with the div identity at L3657. Ledger L10126-10127 records the (D-1)/(D-2)
  first-order distinction as *"a LEAD for future work, not a result."*
- **Why this edge.** It is the most recent granting review's (328 r3) rank-1-of-four with the success
  criterion *"supplies the missing data"*; the frontier queues it under the derivation-first
  qualification (`derivation_first_qualification_post328_329slug`, frontier L184); it is **not**
  stalled or rejected (the only STALLED records in the ledger tail are 307 at L9784 and 322 at
  L9946); it is dispatchable. The SME scout (`reports/sme-local-gpu-20261229-0149.md`) targets
  omega-eps growth-chain objects and does not touch this edge.
- **Dependencies.** appH L10040-10042 (live-verified): the matrix-derived route through
  `ass:Sent-density` depends on Problem A, so Problem A gates G-derived. ch17 L688-693: derivations
  invoking `ass:dictionary` (B/F) are DERIVED only after Problem A.
- **Critical-path set re-derived from live ch17 L720-752:** A (L721), B (L724), C (L728), D1 (L732),
  E (L738), F (L740), G-derived (L743), N (L747). Matches the standing scope. H, I, J remain
  optional.
- **DERIVED or PROGRAMME-CONDITIONAL:** **PROGRAMME-CONDITIONAL.** No label change; nothing closes.

---

## Source reading

**Digest + targeted reads** (no full scan claimed; protocol-3(a) full scan stays pinned at ordinal
234, not due this round — no payload integrated, no definition/assumption/scope/status change).
`scratch/digest.md` reports `DIGEST CURRENT`, `dirty-chapters: no`, head `2de51a3`.

**Live re-verification this round (LF-line convention).** appH is CRLF with 0 bare LF (1,820,239 B,
10,981 CR, 10,981 CRLF; the `b"\n"`-split yields 10,982 elements, the last empty — F6), so LF line =
CRLF line = index in a `b"\n"` split + 1. `reports/ledger.md` carries 4 bare CR bytes; its LF line
numbers are cited, never `splitlines()`. Re-read in full and re-pinned against live bytes (verify
pack block P): appH L15-24, L124-134 (trace pairing L126-133), L2241-2251 (selection form L2243),
L2572-2579 (\(w=\delta\) L2576), L2649-2651, L2896-2915 (symplectic form L2905, symmetric-map caveat
L2908, covariance identity L2909-2912), L3557-3702 (slice/flow/cut, (D-1) L3593-3597, transport
L3582-3586, (D-2) L3653-3659 with div identity L3657, "graph restriction" L3663, "flat density"
L3671), L3702-3732 (Missing step), L10038-10043; ch17 L710-752; ledger LF L10126-10127, L10141,
L10145-10147; 327 `proposal-r4.md` L545-560 (H3 at L551-552, \(W\) wording at L556-557); 328
`proposal-r3.md` L685-702 (height increment L690-692, \(W\) is (D-2) at L693-699). The DRAFT anchor
block appH L3694-L3702 re-measured: **432 bytes, sha256(16) `3fcf1239a6d3089f`, 1 occurrence** (the
bare `\paragraph{Missing step.}` occurs 9×, so it is not a valid anchor alone).

**Discrepancy flagged (stale task pointers, carried from r1).** The dispatch task cites "Missing
step around L3516-3546" and "route-(b) region around L3556-3745"; those are pre-325/326 line
numbers. The **live** file has the Missing step at **L3702-3732** and the route-(b) region at
**L3557-3700**. All citations below use the live LF line numbers.

---

## Round-2 revision: finding-by-finding resolution

Every finding in `review-r1.md` is addressed. Locations are r1 line numbers; resolutions are in this
file. No finding is ignored; one disagreement with the review's suggested tally is stated honestly.

| Finding | Severity | Resolution in r2 |
|---|---|---|
| **F1** claim 11 tagged `established` while depending on conditional claim 8 | major | **Split row 11** into 11a (face identification — **established**, rests only on the flow identity + corpus readings) and 11b (slice-face density value — **conditional** on claim 8 / reading (S)). Result C and the DRAFT reworded so the distinctness-as-fact heading no longer carries the (S)-conditional formula. Claim table now 18 rows. |
| **F2** vacuity consequence selects the branch 327 (H3) / 328 do not, and labels (D-2) a "mistake" | major | **Branch-conditional in both directions.** 327 (H3) `proposal-r4.md` L551-552 and 328 `proposal-r3.md` L693-699 recorded beside the consequence; the "mistakenly" framing of (D-2) deleted; verify M4 restated branch-neutrally; new self-test teeth ST6-ST9. RESEARCHER-DECISION resolved as option (b) (foreground the branch question). |
| **F3** (D-2) sign: corpus transport realises the minus sign | required-minor | Result B re-tagged **"established up to the sign convention the corpus records"**; appH L3582-3586 (\(R_\epsilon=T_\epsilon^{-1}(R)\), boundary term with minus sign) cited; contrast-table (D-2) cell carries \(\pm\tfrac12\theta_0 F\); verify pins P20/P21. |
| **F4** two supports for reading (S) (L2243, L2576) are the index-set selection form, not the label-space measure | required-minor | Reading (S) re-anchored on **L126-133** (trace pairing, flat measure on \(\mathbb R^4\)) and **L3671** ("flat density"), with L2905 for the density-free symplectic pairing. L2243/L2576 re-stated as the **selection form on the matrix index set**, \(\delta\) one recorded example, not a fixed convention. Verify pins P22-P25. |
| **F5** verify blocks C1-C4, D5 PASS on hardcoded literals; no self-test probes them | required-minor | **Block C rebuilt constructively**: two separating profiles built from an actual \(A\) (with \(F=dA\)) and \(G\) (\(b=A-dG\)); coefficients **computed**, not asserted; orbit covariance computed; free parameters swept (C5). D5 constructive. New teeth **ST6-ST9** fire on C/D5/claims-9-10. |
| **F6** "10,982 CRLF lines" off by one | informational | Corrected to **10,981 CRLF lines** (10,982 is the `b"\n"`-split element count, last empty); ch17 sha256(16) `d21372c7cf796f05` (digest stores 14 hex). Verify pin L3. |
| **F7** part of the "upgrade" over 328 already in 328's record | informational | Result A's upgrade claim **scoped** to the increment 328 does *not* already record: reading (S) + the explicit \(\sqrt{1+|\nabla\eta|^2}\) formula with its \(O(\epsilon^2)\) coefficient and orbit-dependence. 328 L690-692 (height already a corpus fact) cited. |
| **F8** (D-2) "hence symmetric" sits against appH L2908 | informational | Added clause: appH L2908 records that a symmetric map such as \(1+\epsilon T_w\) **changes \(\sigma\) at first order**, and the corpus covariance identity L2909-2912 is derived from the \(\sigma\)-preserving **orthogonal** \(O_\epsilon\); so the (D-2) branch with nonzero symmetric \(W\) is in tension with the corpus's \(\sigma\)-preservation — a completeness gap on an already-model-conditional consequence, not an error. Verify pin P26/P27. |
| **F9** DRAFT grammar + right-margin caution | informational | DRAFT re-drafted: "it does **not** derive Assumption~\ref{ass:dictionary} at all"; the long density formula moved to a display; right-margin caution recorded for any future integration. |
| **RESEARCHER-DECISION** which branch to foreground | flag | Resolved as **option (b)** — foreground the branch question itself, record both branches symmetrically, name "which object the sub-lemma consumes" as the next derivation-grade target. See "Decisions Taken". |

**Honest disagreement with the review (stated, not silently deviated).** The review's F1 required
action suggests the post-split tally "9 established / 5 conditional / 1 input / 2 unresolved" (17
rows). Re-counting the r1 table (10 established: rows 1,2,3,4,5,9,10,11,14,17) and applying the
preferred split (row 11 → 11a established + 11b conditional) gives **10 established / 5 conditional
/ 1 input / 2 unresolved = 18 rows**, not 17: the split *adds* a conditional row without removing an
established one, and claim 5 stays established under the F3 sign-convention caveat (the derivation is
established; only the sign is a convention). I record 10/5/1/2 and flag the one-item difference from
the review's suggested tally rather than propagate it.

---

## Research and reasoning

### Part 1 — the two density objects and the conflation

The corpus records two distinct "induced density" statements, at different locations, with different
data:

- **(D-1)** appH L3593-3597: the lifted canonical commutators equal the constant-block ones on the
  graph-evaluated data up to that tilt and the induced density, and the one-particle space of the
  lifted algebra is the graph restriction of the constant-block one-particle space with the induced
  density. The corpus records **no formula** for this density — the (L-1) absence (re-scanned this
  round, verify pack P19: no `sqrt`/`det`/`induced density is` token in L3557-3700).
- **(D-2)** appH L3653-3659: the Jacobian density of the relabelling at first order is
  orbit-invariant, \(\operatorname{div}(\theta_0\partial\lambda)=0\), and canonical:
  \[\operatorname{div}(\theta_0 b)=\tfrac12\,\theta_0 F,\qquad F=dA,\]
  so the first-order Jacobian of the relabelling is determined by the background curvature alone.
  This is a **formula**.

The 327 conditional sub-lemma writes its density factor as \(W\) and anchors it to both records
(327 `proposal-r4.md` L556-557 calls \(W\) "the symmetric induced density of the graph restriction",
the (D-1) wording, while its hypothesis **(H3)** at L551-552 names "the same **relabelling Jacobian
density**", the (D-2) wording; and the only corpus *formula* for a first-order density is (D-2) at
L3657). Package 328 exposed this as a conflation and recorded the distinction as a LEAD, not a result
(ledger L10126-10127). 328's accepted record goes further and concludes the sub-lemma's \(W\) *is*
(D-2) (`proposal-r3.md` L693-699). This package resolves the conflation and records the branch
question (F2).

### Part 2 — slice/flow duality (established)

Corpus first-order data: label space \(\mathbb R^4\), coordinates \(y=(y_1,y_2,y_3,y_4)\), slice
\(\Pi=\{y_2=0\}\), first-order profile \(b=A-\partial G\) (L3565), constant antisymmetric \(\theta_0\)
(Darboux relation), \(\zeta=\theta_0 b\), first-order symbol \(\sigma^\mu=y^\mu+\epsilon\zeta^\mu\)
(L2650, L3565-3566), dressed slice coordinate \(J'_2=\sigma^2=y_2+\epsilon\zeta_2\) (L3568-3569), and
the relabelling flow \(T_\epsilon(y)=y+\epsilon\,\theta_0 b(y)\) (from the cut record L3586:
\(R_\epsilon=\{y:\,y+\epsilon\,\theta_0 b(y)\in R\}\)).

**Identity.** \((T_\epsilon(y))_2=y_2+\epsilon\zeta_2(y)=\sigma^2(y)\) — the flow's second component
*is* the dressed slice coordinate (verify S1, symbolic). Hence
\[
  T_\epsilon^{-1}(\Pi)=\{y:\,(T_\epsilon(y))_2=0\}=\{y:\,\sigma^2(y)=0\}=\text{dressed slice}.
\]
The dressed slice is exactly the **flow preimage** of the constant-block slice. The two recorded
first-order motions of \(\Pi\) — the dressed slice (zero set of \(\sigma^2\)) and the flow image
\(T_\epsilon(\Pi)\) — are the preimage and image faces of the *same* flow.

Consequences (verify S2-S5): the height re-derived to
\(\eta=-\epsilon\zeta_2|_\Pi+\epsilon^2\,\zeta_2|_\Pi\,\partial_2\zeta_2|_\Pi+O(\epsilon^3)\)
(first order a corpus fact, L3569-3570; second order derived, residual \(O(\epsilon^3)\), ratio
\(\approx 8\)); the two recorded motions move the slice in **opposite** normal directions at first
order; and \(T_\epsilon\) carries the dressed slice back to \(\Pi\) up to \(O(\epsilon^2)\) normal.

### Part 3 — Result A: the (D-1) formula under reading (S) (conditional)

**Reading (S) (F4 re-anchored).** *The induced density of the graph-restricted one-particle space is
the density induced by the recorded ambient Euclidean / Lebesgue structure.* The flat label-space
measure is what the corpus records: the trace pairing integrates against \(\int fg\) on \(\mathbb
R^4\), \(\operatorname{Tr}W_\Theta(f)W_\Theta(g)=(2\pi)^{-2}|\operatorname{Pf}\Theta|^{-1}\!\int fg\)
(L126-133), and the integration by parts is against "the flat density" (L3671); the constant-block
pairing uses the symplectic form \(\sigma((f_1,g_1),(f_2,g_2))=\langle f_1,g_2\rangle-\langle
g_1,f_2\rangle\) (L2905), which carries **no** density. The positive-definite form \(h\) of appH
L2243 and the \(w=\delta\) of appH L2576 are the **selection form on the matrix index set**, not the
label-space density, and \(\delta_{\mu\nu}\) there is one recorded example ("such as \(\delta_{\mu\nu}\)
of the Euclidean section") rather than a fixed convention. No curved or weighted ambient density is
recorded. **Reading (S) is therefore not an arbitrary choice but the unique recorded candidate — yet
it is still a reading, not a corpus sentence, so Result A stays conditional.** (The gatekeeper's
informative check GK-11 — that the vanishing of (D-1)'s first-order coefficient is *not*
metric-independent, so (S) genuinely carries the load — is consistent with this; it is not
re-derived here and is cited only as corroboration that the `conditional` tags are not over-cautious.)

**Derivation.** With \(\iota:\Pi\to\mathbb R^4\), \(\iota(y_\parallel)=(y_\parallel,\eta(y_\parallel))\),
\(D\iota=[\,I_3;\,(\nabla\eta)^{\mathsf T}\,]\), so \(D\iota^{\mathsf T}D\iota=I_3+\nabla\eta\,
\nabla\eta^{\mathsf T}\) and by the matrix determinant lemma \(\det=1+|\nabla\eta|^2\) (verify D1,
\(n=3\)). The ambient-Lebesgue-induced volume density is \(w=\sqrt{1+|\nabla\eta|^2}\); the
surface-measure identity is verified against an independent triangulated-mesh computation (verify D2,
rel.\ err.\ \(\sim 2.5\times10^{-6}\)). Substituting the corpus height
\(\eta=-\epsilon\zeta_2+O(\epsilon^2)\):
\(\nabla\eta=-\epsilon\nabla\zeta_2|_\Pi+O(\epsilon^2)\), \(|\nabla\eta|^2=\epsilon^2|\nabla\zeta_2|^2|_\Pi+O(\epsilon^3)\), hence
\[
  w_\epsilon=1+\frac{\epsilon^2}{2}\,\bigl|\nabla(\theta_0 b)_2\bigr|^2\Big|_\Pi+O(\epsilon^3).
\]
First-order coefficient **exactly \(0\)** (verify D3a); leading non-trivial coefficient
\(\tfrac12|\nabla(\theta_0 b)_2|^2|_\Pi\), **profile-gradient-determined, not
curvature-determined** (verify D3b); constant profile gives \(w\equiv 1\) exactly (verify D4).

### Part 4 — Result B/C: (D-2) and the contrast (established, sign-convention noted)

**(D-2) (F3).** Forward Jacobian:
\(\det(DT_\epsilon)=\det(I+\epsilon\nabla\zeta)=1+\epsilon\,\mathrm{tr}(\nabla\zeta)+O(\epsilon^2)=1+\epsilon\,\mathrm{div}(\zeta)+O(\epsilon^2)\)
(verify J4), and \(\mathrm{div}(\zeta)=\mathrm{div}(\theta_0 b)=\tfrac12\theta_0 F\) (verify J1, J5;
orbit invariance J3). So the forward (D-2) is \(1+\epsilon\cdot\tfrac12\theta_0 F+O(\epsilon^2)\).
The corpus's only recorded first-order transport for the relabelling (appH L3582-3586) is the
**boundary transport**
\[
  \frac{\mathrm d}{\mathrm d\epsilon}\big\langle\phi,1_{R_\epsilon}\psi\big\rangle\Big|_{\epsilon=0}
  =-\int_{\partial R}(\theta_0 b\cdot n)\,\bar\phi\psi\,d\sigma,\qquad
  R_\epsilon=T_\epsilon^{-1}(R),
\]
which realises the **pullback** convention and carries the minus sign; the pullback
\(\det(DT_\epsilon)^{-1}\) gives \(1-\epsilon\cdot\tfrac12\theta_0 F+O(\epsilon^2)\). The corpus
assigns no sign to "the Jacobian density of the relabelling" itself, so (D-2) is established **up to**
this convention; the magnitude and curvature-determination are convention-independent.

**Contrast (verify C1-C5, constructive).**

| | (D-1) under (S) | (D-2) |
|---|---|---|
| first-order coeff | \(0\) | \(\pm\tfrac12\theta_0 F\) (sign a convention; F3) |
| structure | quadratic in graph gradient; sees only \((2)\)-component | linear in flow divergence; full antisymmetric contraction |
| \(O(\epsilon^2)\) coeff | \(\tfrac12\|\nabla(\theta_0 b)_2\|^2\), **orbit-dependent** | (different object) |
| orbit covariance | first-order coeff trivially invariant; \(O(\epsilon^2)\) coeff **not** | first-order coeff **orbit-invariant**, curvature-determined |
| agree at first order | \(\iff \theta_0 F=0\) | \(\iff \theta_0 F=0\) |

The two control profiles in verify C2 are now **constructed from an actual \((A,G)\)** (F5): profile 1
(\(A=(y_2,0,0,0)\), \(G=0\)) has \(|\nabla(\theta_0 b)_2|=0\) on \(\Pi\) but \(\theta_0 F\neq 0\);
profile 2 (\(A=d\chi\), \(\chi=y_1y_3\), \(G=0\)) has \(\theta_0 F=0\) but \(|\nabla(\theta_0
b)_2|\neq 0\). Under the orbit shift \(G\mapsto G+\lambda\) (\(b\mapsto b-\partial\lambda\)):
\(\mathrm{div}(\theta_0\partial\lambda)=0\) so (D-2)'s first-order coefficient is invariant (and
\(F=dA\) is unchanged, L2651), while \(|\nabla(\theta_0(b-\partial\lambda))_2|^2\) generally differs
from \(|\nabla(\theta_0 b)_2|^2\), so (D-1)'s leading non-trivial coefficient is orbit-dependent
(verify C3, computed).

**Resolution of the conflation (F1 split).** (D-1) and (D-2) are the induced densities of the **two
faces of one recorded flow** \(T_\epsilon\): the slice face is the preimage
\(T_\epsilon^{-1}(\Pi)\) (density \(w=\sqrt{1+|\nabla\eta|^2}\), first-order coefficient \(0\)), the
region face is the image Jacobian \(\det(DT_\epsilon)=1+\epsilon\,\mathrm{div}(\zeta)\) (first-order
coefficient \(\pm\tfrac12\theta_0 F\)). The **face identification is established** (claim 11a); the
**slice-face density value is conditional** on reading (S) (claim 11b, via claim 8). They are **not**
the same object; the 327 sub-lemma's \(W\), anchored to both records, conflates them.

### Part 5 — consequence for the 327 sub-lemma (conditional on 327's model; branch-conditional, F2)

327's model: lifted restriction map \(P_e=M_eO_e\) with \(M_e=1+\epsilon W\) (density factor,
symmetric \(W\)) and \(O_e=e^{\epsilon\Xi}\) (cut dressing, antisymmetric \(\Xi\)); first-order split
of the restricted covariance \(dC^{\mathrm{state}}/d\epsilon|_0+\{W,C_0\}+[C_0,\Xi]\) (re-derived
numerically in verify M2). The density factor from the pairing is \(M_e=\sqrt{w}\).

- **Under (S)/(D-1):** \(\sqrt{w}=1+\tfrac{\epsilon^2}{4}|\nabla\zeta_2|^2+O(\epsilon^3)\), so
  \(W=\tfrac{d}{d\epsilon}\big|_0\sqrt{w}=0\). The first-order cut-side density term \(\{W,C_0\}\)
  vanishes; the symmetry clause about \(W\) is **vacuous at first order** (328's vacuity branch, now
  derived under an explicit reading). The headline cancellation (resting only on \(W\) *shared*) is
  unaffected.
- **Under 327's (H3)/(D-2):** \(W=\pm\tfrac14\theta_0 F\) (verify M3), non-trivial, real (328's
  conditional reality chain, on Euclidean conventions), a multiplication operator. **Branch caveat
  (F8):** appH L2908 records that "a symmetric map such as \(1+\epsilon T_w\) changes \(\sigma\) at
  first order", and the corpus covariance identity L2909-2912 (\(dC_\epsilon/d\epsilon|_0+[C_0,\Xi]\),
  no density term) is derived from the \(\sigma\)-preserving **orthogonal** \(O_\epsilon\). The
  (D-2) branch with a nonzero symmetric multiplication \(W\) is therefore in tension with the
  corpus's \(\sigma\)-preservation; this is a completeness gap on a consequence already conditional on
  327's *model*, not an error in it.
- **Detection (verify M4, branch-neutral):** the two branches give different first-order cut-side
  factors — the (D-2) branch adds \(\{\tfrac14\theta_0 F\cdot I,\,C_0\}\neq 0\) relative to the
  (D-1) branch — so the conflation is detectable and the branches are distinguishable. This is
  recorded as a branch distinction, **not** as a "mistake" on either side.

**Scope limit.** This consequence is conditional on 327's *model* (a modelling choice; the corpus does
not write the density factor into the restricted covariance) and, on the (D-1) side, on reading (S).
It does not touch the state-side missing step (327 row 17: \(dC^{\mathrm{prep}}/d\epsilon|_0\)
unresolved), the tilt of the momenta (which 327's model does not separate), or the (L-1)/(L-2)
absences.

### Part 6 — no closure; scope

- No derivation of `ass:dictionary`; no meeting of the ch17 Problem A item; no re-derivation of any
  critical-path chain without `ass:dictionary`.
- (L-1) (no corpus formula for (D-1)) **stands**: reading (S) is not a corpus record.
- (L-2) (no real graph basis) **unresolved**: not addressed here.
- The named missing step \(dC^{\mathrm{prep}}/d\epsilon|_0\) (327 row 17) **unresolved**.
- No status, priority or completion label changes. Spacetime remains emergent.

---

## Claim classification

| # | Claim | Tag |
|---|-------|-----|
| 1 | (D-1) and (D-2) are distinct corpus records (L3593-3597 vs L3653-3659) | **established** (corpus reading, both pinned) |
| 2 | Slice/flow duality: dressed slice \(=T_\epsilon^{-1}(\Pi)\) | **established** (identity from recorded first-order symbol) |
| 3 | Slice height \(=-\epsilon(\theta_0 b)_2+O(\epsilon^2)\) | **established** (corpus L3568-3571 + implicit-function re-derivation) |
| 4 | \(\operatorname{div}(\theta_0 b)=\tfrac12\theta_0 F\), \(F=dA\) | **established** (corpus L3657 + re-derivation J1/J5) |
| 5 | (D-2) \(=1+\epsilon\cdot\tfrac12\theta_0 F+O(\epsilon^2)\) (forward); pullback \(-\epsilon\cdot\tfrac12\theta_0 F\) | **established up to the sign convention the corpus records** (det expansion J4 + div identity; transport L3582-3586, F3) |
| 6 | Reading (S): induced density = ambient-Euclidean-induced | **input** (unique recorded candidate; not a corpus sentence) |
| 7 | (D-1) \(=\sqrt{1+\|\nabla\eta\|^2}\) under (S) | **conditional** (derivation from corpus height + (S)) |
| 8 | (D-1) \(=1+\tfrac{\epsilon^2}{2}\|\nabla(\theta_0 b)_2\|^2+O(\epsilon^3)\), first-order coeff \(0\) | **conditional** (follows from 7) |
| 9 | First-order coefficients \(0\) vs \(\pm\tfrac12\theta_0 F\) differ structurally | **established** |
| 10 | (D-1) \(O(\epsilon^2)\) coeff orbit-dependent; (D-2) first-order coeff orbit-invariant | **established** |
| 11a | The two records are the induced densities of the preimage and image faces of one flow \(T_\epsilon\) | **established** (flow identity S1; corpus readings L3593-3597, L3653-3659) |
| 11b | The slice-face density is \(1+\tfrac{\epsilon^2}{2}\|\nabla(\theta_0 b)_2\|^2+O(\epsilon^3)\) | **conditional** (claim 8; on reading (S)) |
| 12 | 327 sub-lemma: branch-conditional — vacuous at first order under (S)/(D-1); **not** vacuous under 327's (H3)/(D-2) | **conditional** (on 327's model; branch-conditional, F2) |
| 13 | Under (D-2) reading \(W=\pm\tfrac14\theta_0 F\) | **conditional** |
| 14 | (L-1): no corpus formula for (D-1) | **established** (corpus absence, re-scanned P19) |
| 15 | (L-2): no real graph basis | **unresolved** (standing absence, not addressed) |
| 16 | Named missing step \(dC^{\mathrm{prep}}/d\epsilon|_0\) | **unresolved** |
| 17 | No closure of Problem A; no label change | **established** |

**Tally: 10 established / 5 conditional / 1 input / 2 unresolved = 18 rows.** (Established: 1,2,3,4,5,
9,10,11a,14,17. Conditional: 7,8,11b,12,13. Input: 6. Unresolved: 15,16. See the honest-disagreement
note under "Round-2 revision" on the one-item difference from the review's suggested 17-row tally.)

---

## Proposed changes

**Default this round: NO manuscript payload** (unchanged from r1, endorsed by the review). The
derivation is presented in this proposal for gatekeeper assessment. Rationale: the headline result
(Result A) is conditional on reading (S), an interpretive reading that is *not* a corpus sentence,
and it sits in the route-(b)/Missing-step scope neighborhood (appH L3557-3732); integrating a
conditional paragraph there now risks being read as introducing a new interpretation into a
scope-sensitive region without author sign-off. The standing caveat (appH L3719-3721) — the two
sub-problems "do not meet the item by themselves" — is untouched.

**Optional DRAFT (re-drafted for F1/F2/F9; for the gatekeeper's convenience only; NOT proposed for
integration this round).** The r1 DRAFT embedded the (S)-conditional formula under a heading asserting
distinctness as fact (F1) and carried no branch caveat (F2); the review directed that any payload be
re-drafted after F1/F2 are applied. This re-draft separates the established face-identification from
the conditional density value, adds the branch caveat, and fixes the grammar and the long inline
formula (F9). It remains **not for integration** until a gatekeeper ACCEPT and author sign-off, and
the gatekeeper should re-derive it before any future integration. Anchor (re-measured): the unique
432-byte block spanning appH **L3694-L3702**, sha256-16 `3fcf1239a6d3089f`, **1 occurrence**.

```latex
% DRAFT - OPTIONAL - not for integration until a gatekeeper ACCEPT and author sign-off.
% Re-drafted r2: separates the established face identification (flow identity) from the
% (S)-conditional density value, and carries the branch caveat. Conditional on reading (S):
% the induced density is the one induced by the recorded ambient flat label-space measure
% (appH L126-133, L3671; the symplectic form L2905 carries no density). Anchored after the
% orbit-covariance closer, before the Missing step.
\paragraph{The two induced-density records are the two faces of one flow.}
The induced density of the graph-restricted one-particle space recorded above
(graph restriction with the induced density) and the first-order Jacobian density of the
relabelling recorded in the orbit-covariance paragraph
(\(\operatorname{div}(\theta_0 b)=\tfrac12\theta_0 F\)) are the induced densities of the two
faces of the same relabelling flow \(T_\epsilon(y)=y+\epsilon\,\theta_0 b(y)\): the slice face
is the flow preimage \(T_\epsilon^{-1}(\Pi)\), the region face is the flow image Jacobian
\(\det(DT_\epsilon)\). Under the recorded ambient flat measure the graph-restriction density is
\(w_\epsilon=\sqrt{1+|\nabla\eta|^2}\) with \(\eta\) the slice height, whose first-order
coefficient vanishes; this differs structurally from the relabelling Jacobian, whose first-order
coefficient is \(\pm\tfrac12\theta_0 F\). The two agree at first order only when \(\theta_0 F=0\).
Which density object the lifted-algebra sub-lemma's density factor consumes is not recorded in
the corpus; under the graph-restriction reading the associated symmetry clause is vacuous at
first order, and under the relabelling-Jacobian reading it is not. This is a conditional
clarification of the density records; it does not derive Assumption~\ref{ass:dictionary} at all.
Problem~A remains OPEN; its completion remains PROGRAMME CONDITIONAL.
```

**Right-margin caution (F9, forward-looking only).** If this DRAFT is ever integrated, the long
density formula must be checked against the 2pt Overfull \hbox threshold under author directive
2026-11-26; in the re-draft above the formulae are already in displays or short enough for inline
math, but a build scan is required at integration time. No build is required this round because
nothing is spliced.

**Stale passages elsewhere:** none. No existing equation or sentence is removed or replaced.

---

## Verification scripts

**Pack:** `proposals/330-a-d1-induced-density-formula/verify_330_r2.py` (this folder), 36,088 B,
sha256(16) `6926bdf6276819a9`. Blocks: P (corpus pins + (D-1)-formula absence re-scan + DRAFT-anchor
pin + F3/F4/F8 re-scoped pins), S (slice/flow duality), D (induced-density formula), J ((D-2)
re-derivation), **C (contrast, constructive — F5)**, M (327-model consequence, branch-neutral M4), L
(LF-citation convention + live line-count facts, F6).

**Reproduction pack (exact re-run commands and expected invariant outputs):**

```
cd C:/Users/redgi/Projects/namcg-lab@gpu
python -I proposals/330-a-d1-induced-density-formula/verify_330_r2.py
python -I proposals/330-a-d1-induced-density-formula/verify_330_r2.py --selftest
```

Expected invariant outputs (captured in `output_verify_330_r2.txt` 3,981 B sha256(16)
`fc47c43b551f4851` and `output_selftest_330_r2.txt` 4,742 B sha256(16) `44340dc603cdc08b`):

- **Main run:** `--- summary: 56 checks, 0 failures ---`, exit 0. Key invariants:
  - `P19`: no explicit (D-1) formula token in appH L3557-3700 (`hits=[]`) — the (L-1) absence.
  - `P20/P21`: the corpus transport realising the pullback sign (F3), L3585-3586.
  - `P22-P25`: flat label-space measure (L130 trace pairing) and the index-set selection form
    (L2243 "positive-definite form"/"such as", L2576 `w=\delta`) re-scoped (F4).
  - `P26/P27`: appH L2908 symmetric-map caveat (F8).
  - `P28/P29/P30`: DRAFT anchor 432 B / `3fcf1239a6d3089f` / 1 occurrence.
  - `S1`: `(T_eps(y))_2 - sigma^2(y) = 0` identically. `S3`: height residual \(O(\epsilon^3)\),
    ratios \(\approx[7.85,7.92,7.96]\).
  - `D1`: \(\det(I+\nabla\eta\nabla\eta^{\mathsf T})=1+|\nabla\eta|^2\) (\(n=3\)). `D2`: rel err
    \(\approx 2.5\times10^{-6}\). `D3a`: (D-1) first coeff \(0\), ratios \(\approx[2,2,2]\). `D3b`:
    second coeff \(1.2200\), residual ratios \(\approx[3.99,4,4]\).
  - `J1`: \(\operatorname{div}(\theta_0 A)-\tfrac12\theta_0^{\mu\nu}F_{\mu\nu}=0\). `J3`:
    \(\operatorname{div}(\theta_0\,d\lambda)=0\).
  - **`C1`-`C5` (constructive, F5):** `C1` profile-1 \((c_1=0,\;c_2=-1)\); `C2` the two constructed
    profiles separate \((0,-1)\) vs \((0.58,0)\); `C3` orbit shift leaves \(c_2=-1\) invariant and
    moves \(c_1\;0\to0.58\); `C4` agreement iff \(c_2=0\); `C5` separation holds across
    \(\theta_0^{(0,1)}\in\{-2,-1,-0.5,0.5,1,2\}\).
  - `D5`: graph first coeff \(0\) vs relabelling Jacobian \(-1\) (constructed from profile 1).
  - `M2`: \(W=0\Rightarrow dC_{\mathrm{lift}}/d\epsilon|_0=C_1+[C_0,\Xi]\). `M4`: the (D-2) branch
    adds \(\{0.1750\,I,C_0\}\neq 0\) vs the (D-1) branch, \(\|\delta\|\approx 4.22\) (branch-neutral).
  - `L3`: appH CRLF lines \(=10{,}981\); split elements \(=10{,}982\) (F6).
- **Selftest:** all **nine** injected perturbations FIRE; `--- selftest: ALL PERTURBATIONS FIRED ---`,
  `0 missed perturbations`, exit 0. ST1-ST5 are the r1 positive controls (height-sign flip; spurious
  first-order density term; symmetric \(\theta_0\); dropped \(O(\epsilon^2)\) height term; no
  conflation). **ST6-ST9 are new (F5)** and probe block C / D5 / the claims-9-10 dependencies:
  - `ST6` profile-1 base-dependent perturbation (\(A_1=y_2+y_1\)) makes \(c_1\neq 0\), so the
    profile-separation check fails — the separation is not a hardcoded tautology.
  - `ST7` symmetric \(\theta_0\) makes \(c_2=0\) for profile 1, so the (D-2) coefficient no longer
    separates — the separation depends on the antisymmetry hypothesis.
  - `ST8` orbit shift \(\lambda=y_2\) under which \((\theta_0 b)_1\) is unchanged makes \(c_1\)
    invariant, so the \(c_1\)-dependence condition fails — the C3 check computes \(c_1\) genuinely.
  - `ST9` flat profile (\(c_2=0\)) makes the graph and relabelling first-order coefficients coincide,
    so D5's "they differ" condition fails — D5's teeth are real.

**Parameter coverage (F5 / verify-pack parameter-coverage lesson).** The corrected block-C claims are
tested across their free parameters, not only defaults: C5 sweeps \(\theta_0^{(0,1)}\) over
\(\{-2,-1,-0.5,0.5,1,2\}\) and confirms the separation is structural; the orbit-covariance check C3
uses a generic \(\lambda=y_1y_3\) (c1 changes) and ST8 uses the special \(\lambda=y_2\) (c1
invariant), bracketing the dependence. Counterexample teeth: ST6/ST7/ST8/ST9 each break a corrected
check by perturbing the underlying claim.

**Tooling note:** the pack uses `sympy` and `numpy` (run with `-I` per the environment rule).
Symbolic output is a check, not a proof; the reasoning is in "Research and reasoning" above. No
manuscript payload is spliced this round, so no `payload_kit`/compile-certificate step applies; the
anchor for any future payload is recorded in "Proposed changes".

---

## Decisions Taken

1. **RESEARCHER-DECISION resolved (F2 branch selection): option (b).** The review asked which branch
   the ledger record should foreground — the (S)/(D-1) branch (vacuous at first order) or 327's
   (H3)/(D-2) branch (not vacuous). **Resolution: foreground the branch question itself.** Record the
   package as having localised the conflation and identified *which* object the sub-lemma consumes as
   the next derivation-grade target, with both branches and their consequences recorded symmetrically.
   *Reasoning:* (i) it is what the evidence supports — 327's (H3) (L551-552) and 328's accepted
   record (L693-699) both name the (D-2) object, so foregrounding the (D-1) vacuity result would
   imply the vacuity question is settled when the cited sources point the other way; (ii) it is
   derivation-first — it converts the package's main output into a named, dispatchable next step
   ("determine which density object the sub-lemma's \(W\) is") rather than a conditional result on the
   branch the sources disfavor; (iii) it changes **no** status, priority or completion label and keeps
   spacetime emergent, so it returns to the researcher, not the author (consistent with the 323
   precedent of resolving an r1 RESEARCHER-DECISION in r2). *Alternatives rejected:* option (a)
   (foreground (S)/(D-1)) — records a vacuity result on the branch the cited sources disfavor, risks
   implying the question is settled; option (c) (both symmetric, no foregrounding) — least risky but
   weakest signal to the planner and does not mint the next target. The vacuity statement is recorded
   branch-conditional in both directions (Result C consequence; claim 12).
2. **Claim 11 split (F1), preferred option (ii).** Row 11 split into 11a (face identification —
   established) and 11b (slice-face density value — conditional on claim 8 / (S)). Rejected: option
   (i) (re-tag the whole row conditional) — it would under-state the established face identification,
   which rests only on the flow identity. Tally recorded as 10/5/1/2 = 18, with the one-item
   difference from the review's suggested 17-row tally flagged honestly rather than propagated.
3. **(D-2) sign carried as \(\pm\) (F3).** Result B re-tagged "established up to the sign convention
   the corpus records"; the corpus transport (L3582-3586) realises the pullback (minus) sign. The
   structural contrast and the agreement condition \(\theta_0 F=0\) are sign-independent, so nothing
   downstream breaks. Rejected: tagging the forward sign as unconditionally established.
4. **Reading (S) re-anchored (F4).** The ambient-structure claim is anchored on the flat label-space
   measure (L126-133, L3671) and the density-free symplectic pairing (L2905); the index-set selection
   form (L2243, L2576) is re-stated as a selection-form fact with \(\delta\) one recorded example.
   Reading (S) remains classified as **input**. Rejected: citing the index-set form \(h\) for a
   label-space density (off-point; invites the objection that (S) is less uniquely recorded).
5. **Verify block C rebuilt constructively (F5).** The separating profiles are built from an actual
   \((A,G)\) with \(F=dA\) and \(b=A-dG\); coefficients computed; teeth ST6-ST9 added. Rejected:
   leaving C1-C4/D5 as expository literals (the review's alternative (ii)) — the constructive rebuild
   gives real teeth and is the stronger record.
6. **Edge choice (carried from r1).** 328 avenue 1 (frontier `next_A1_lead`, rank 2). Rejected
   alternatives: fresh chain-4 queue items are attempted-with-residuals or rule-restricted; the SME
   scout targets do not touch this object.
7. **No payload this round (carried from r1, endorsed by the review).** The DRAFT is re-drafted for
   F1/F2/F9 but remains not-for-integration. Rejected: integrating a conditional paragraph into the
   scope-sensitive route-(b) region without gatekeeper/author sign-off.
8. **Label-space geometry kept emergent (carried from r1).** The ambient structure used is a recorded
   flat-measure input; no fundamental metric is introduced. Spacetime remains emergent.

---

## Milestone assessment

**Routine — no milestone trigger claimed.** This package resolves a conflation and supplies a
conditional formula, a structural contrast and a branch-localisation; it derives no critical-path
step, meets no ch17 item, and changes no label. It does not trigger MILESTONE.md triggers 1-5 (no
missing step derived — \(dC^{\mathrm{prep}}/d\epsilon|_0\), 327 row 17, is untouched; no no-go; no
accepted claim shown wrong; F2 is a defect in *this* proposal's r1 characterisation of 328, not in
328's record). Whether any milestone applies is the gatekeeper's decision, not mine; I claim none.

---

## Status-label recommendation

**No label change.** Problem A remains `Status: OPEN`, `Priority: CRITICAL PATH for the matrix-derived
label`, `Completion: PROGRAMME CONDITIONAL` (appH L15-17). The critical-path set re-derived from live
ch17 L720-752 is A, B, C, D1, E, F, G-derived, N (unchanged). This package supplies derivation-grade
*clarification* of a named missing component but does not derive `ass:dictionary` or meet the Problem
A item, so no status/priority/completion label is proposed.

---

## Author decision needed

**None.** Reading (S) is recorded as an explicit conditional (input), not imposed as a core change;
no definition, assumption, scope statement or status passage is altered; no author-gated core
territory is touched. The RESEARCHER-DECISION (F2 branch selection) is resolved above as option (b) —
a wording/scope-of-record choice that changes no label and keeps spacetime emergent, so it does not
return to the author. The optional payload (if ever pursued) is flagged for gatekeeper, not author,
decision.

---

## Remaining open step

To close the original Problem A target, one would still need, in addition to everything below this
package leaves open:
1. **The branch question (F2, the resolved RESEARCHER-DECISION target).** Determine from 327's
   (H1)-(H3) and 328's record which density object the sub-lemma's \(W\) actually is — the cheapest
   next derivation-grade step, and the one this package localises but does not settle.
2. **The reading question.** Establish from the matrix theory (not a reading) which ambient density,
   if any, the graph-restriction pairing consumes — i.e. replace reading (S) with a derivation, or
   show the clause is density-free.
3. **(L-1).** A corpus (or matrix-derived) formula for the one-particle induced density of the
   graph-restricted space, unconditional on (S).
4. **(L-2).** A real graph basis (or the weaker real structure) from the commuting spectral data.
5. **The named missing step.** \(dC^{\mathrm{prep}}/d\epsilon|_0\) (327 row 17) — the state-side
   identification, which is where the non-trivial first-order structure actually sits once the density
   clause is resolved.
6. **Routes (a)/(b) in full.** A derivation of `ass:dictionary` from the matrix model (route (a)) or a
   re-derivation of the critical-path chains without it (route (b)), per ch17 L721-723.

This package addresses the density-object conflation and localises the branch question only; items
1-6 remain open.

---

## Special instructions for the gatekeeper

- **Scope limits.** This is a conditional clarification at first order in the background gradient, in
  the Darboux class, on the Euclidean section. It is **not** a derivation of `ass:dictionary`,
  **not** a closure of Problem A or any critical-path target, and **not** a change to any definition,
  assumption, scope statement or status passage.
- **Must NOT be asserted.** Do not assert that (D-1) has a corpus formula (the (L-1) absence stands);
  do not assert reading (S) is a corpus record (it is an input); do not assert the 327 sub-lemma is
  closed (its state-side missing step is untouched); do not assert the vacuity result on the branch
  the cited sources disfavor without the branch caveat; do not assert any label change.
- **Re-check items.** (1) Re-derive the slice/flow duality \((T_\epsilon)_2=\sigma^2\) and the
  preimage identity from appH L3568-3571 and L3586. (2) Re-derive \(\operatorname{div}(\theta_0
  b)=\tfrac12\theta_0 F\) and confirm the symmetric-\(\theta_0\) failure (verify J2/ST3/ST7). (3)
  Re-derive \(w=\sqrt{1+|\nabla\eta|^2}\) and the expansion
  \(1+\tfrac{\epsilon^2}{2}|\nabla(\theta_0 b)_2|^2+O(\epsilon^3)\); confirm the first-order
  coefficient is exactly \(0\). (4) **Re-derive the constructive block C**: confirm profile 1
  (\(A=(y_2,0,0,0)\)) gives \(c_1=0,\;c_2=-\theta_0^{(0,1)}\) and profile 2 (\(A=d(y_1y_3)\)) gives
  \(c_2=0,\;c_1=\tfrac12((\theta_0^{(1,0)})^2+(\theta_0^{(1,2)})^2)\); confirm the orbit shift leaves
  \(c_2\) invariant and moves \(c_1\). (5) Confirm the F2 branch caveat against 327 L551-552 and 328
  L693-699. (6) Confirm the F4 re-scoping against appH L2243/L2576 (selection form) vs L126-133/L3671
  (flat measure). (7) Re-run the verify pack and selftest; confirm **56/0** and **all-nine-fired**.
  (8) Confirm no files outside `proposals/330-a-d1-induced-density-formula/` were changed.
- **Honesty.** The (D-1) formula is conditional on reading (S); the vacuity-at-first-order conclusion
  is branch-conditional (vacuous under (S)/(D-1), not under 327's (H3)/(D-2)); the (D-2) sign is a
  convention the corpus resolves against the forward sign. The one-item difference from the review's
  suggested classification tally is flagged, not hidden. Negative/conditional aspects are reported as
  such. The gatekeeper's informative check GK-11 (the (D-1) first-order vanishing is not
  metric-independent) is cited only as corroboration and is not re-derived here.