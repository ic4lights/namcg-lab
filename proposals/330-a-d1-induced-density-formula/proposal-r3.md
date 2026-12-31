# Proposal 330-a-d1-induced-density-formula, round 3

**Package:** 330 · **Round:** 3 (revision) · **Problem:** A (`ass:dictionary`, the matrix-to-modular
map) · **Route:** (b), sub-problem 1, the (D-1)/(D-2) density distinction · **Edge:** 328 avenue 1
(frontier `next_A1_lead`, rank 2) · **Date:** 2026-12-30 · **Base:** `2de51a3` (HEAD; no agent commits).

**Round-2 record (for the diff).** `proposal-r2.md` 49,920 B, sha256
`aa2308158729c448743a4af63d811e5d767835af716ba21c514ee00c751e8ca6`; gatekeeper `review-r2.md`
44,601 B, sha256 `424231abd73cd634480c88d4717a02a49113685988406bc001a682df912dfc8c` — verdict
**ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0**;
all nine r1 findings F1-F9 and the RESEARCHER-DECISION **CLOSED**; both flagged items adjudicated
(the r1 tally figure 9/5/1/2 = 17 **withdrawn as the review's own arithmetic error** — the correct
post-split tally is **10/5/1/2 = 18**, which r2 already records; ST8 confirmed as a teeth check with
C3/C5 carrying the orbit-dependence content). Three informational findings N1-N3 added, plus a
correction to the review's own r1 text (GK-11). `verify_330_r2.py` 36,088 B, sha256(16)
`6926bdf6276819a9`; `verify_330_r1.py` 29,768 B, sha256(16) `61a6c928daabf582`; `review-r1.md`
37,528 B, sha256 `6c374ec1ca43ab621e0fa2507642c25ac190ea72b9792a9d7c0fd9b988eae4e0`; `proposal-r1.md`
34,837 B, sha256 `3a2e0764d91c6315ecf836dabd7c8822ee480c043af2aa5eae18ed65f5a46077`. All six
hashes re-measured this round and match (verify pack pins P40-P45).

**Round-3 scope (honest framing).** The r2 verdict line reads ACCEPT WITH REQUIRED REVISIONS, but
the review's own severity labels for N1-N3 are **informational**, each carrying "Required action:
None required for acceptance", and the review's recommended disposition is "Accept the package as
recorded; do not integrate this round" with a by-slug ledger record consuming no ordinal. This
round therefore applies N1, N2, N3 and the GK-11 correction **as records**: it aligns the
orbit-dependence wording (N1), re-scopes the appH L2576 support accurately (N2), carries 328's
basis/multiplication-link caveat explicitly beside the (D-2) branch (N3), and records the
corrected GK-11 vanishing condition in the corrected form (corroboration only, not re-derived, per
the round-3 dispatch instruction). It changes **no mathematics**: every derivation, classification
and tag is carried from r2, the claim tally is unchanged at 10/5/1/2 = 18 (recounted), and the r2
CLOSED findings stay CLOSED (per-finding re-verification below). Verification is strengthened for
the changed wording (new check C6 with teeth ST10) and for the re-scoped/extended citations (new
pins P31-P39) and the baselines (new sha256 pins P40-P45). No manuscript payload; the DRAFT is
carried byte-unchanged and remains not-for-integration.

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
**not** vacuous on the branch that 327's own hypothesis (H3) and 328's accepted record name, (D-2) —
the latter a statement within 327's model, carrying the basis/multiplication-link caveat 328's
record names (N3).

Concretely, three results (r2 corrections F1/F2/F3/F7 applied; r3 amendments N1/N2/N3 applied; see
"Round-3 revision"):

- **Result A (conditional on reading (S)).** Reading (S) — *the induced density of the
  graph-restricted one-particle space is the density induced by the recorded ambient Euclidean /
  Lebesgue structure* — is the only ambient-density candidate the corpus records (the symplectic form
  carries no density; the relabelling flow moves the region, not the slice). Under (S) the
  graph-restriction pairing is the ambient Lebesgue integral over the graph, forcing
  \[
    w_\epsilon=\sqrt{1+|\nabla\eta|^2},
  \]
  with \(\eta\) the slice height; substituting the corpus height
  \(\eta=-\epsilon(\theta_0 b)_2+O(\epsilon^2)\) gives
  \[
    w_\epsilon \;=\; 1+\frac{\epsilon^2}{2}\,\bigl|\nabla(\theta_0 b)_2\bigr|^2\Big|_\Pi+O(\epsilon^3).
  \]
  The first-order coefficient is **exactly \(0\)**; the leading non-trivial coefficient is
  **profile-gradient-determined, not curvature-determined** (and **generally** orbit-dependent —
  a non-invariance statement, N1: the generic shift moves it, C3/C6; the legitimate special shift
  \(\lambda=y_2\) leaves it fixed, ST8/C6). **Scope of the increment over 328 (F7):** 328's accepted
  record (`proposal-r3.md` L690-692) *already* recorded that the corpus records the slice as a graph
  of first-order height \(-\epsilon(\theta_0 b)_2\) at L3569-3570, so the \(O(\epsilon)\) height is a
  corpus fact and only the density formula is 325's. What this package adds beyond that is (i) the
  ambient-density **reading (S)** itself and (ii) the explicit \(\sqrt{1+|\nabla\eta|^2}\) formula
  with its \(O(\epsilon^2)\) coefficient and its orbit-dependence. It does **not** discharge the
  (L-1) absence: reading (S) is not a corpus sentence, so the corpus still records no unconditional
  (D-1) formula.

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

- **Result C (established for the face identification; the density value is conditional) (F1, N1).**
  The first-order coefficients \(0\) (D-1) and \(\pm\tfrac12\theta_0 F\) (D-2) differ
  **structurally**: (D-1) is quadratic in the graph gradient and sees only the \((2)\)-component of
  \(\theta_0 b\); (D-2) is linear in the flow divergence and sees the full antisymmetric contraction.
  They agree at first order **only when \(\theta_0 F=0\)**. Moreover (D-1)'s \(O(\epsilon^2)\)
  coefficient is **generally orbit-dependent** (N1: a non-invariance statement — the generic shift
  \(\lambda=y_1y_3\) moves it, \(0\to0.58\) (C3/C6), while the legitimate shift \(\lambda=y_2\)
  leaves it fixed (ST8/C6); the qualifier is not cosmetic) while (D-2)'s first-order coefficient is
  **orbit-invariant and curvature-determined** (a theorem: \(\operatorname{div}(\theta_0\partial\lambda)=0\),
  J3). The *identification* of the two corpus records with the preimage and image
  faces of one flow rests only on the flow identity and the corpus readings and is **established**;
  the *density value* on the slice face is claim 8, **conditional** on reading (S). The 327
  conditional sub-lemma anchors its density factor \(W\) to *both* appH L3596-3597 (the (D-1) record)
  and appH L3657-3659 (the (D-2) record); those are two distinct objects, and the sub-lemma conflates
  them.

**Consequence for the 327 sub-lemma (conditional on 327's model; branch-conditional) (F2, N3).** The
restriction-map density factor is \(\sqrt{w}\). On the **(S)/(D-1)** branch,
\(\sqrt{w}=1+\tfrac{\epsilon^2}{4}|\nabla(\theta_0 b)_2|^2+O(\epsilon^3)\), so
\(W=\tfrac{d}{d\epsilon}\big|_0\sqrt{w}=0\) at first order, the cut-side factor
\([C_0,\Xi]+\{W,C_0\}\) reduces to \([C_0,\Xi]\), and the symmetry clause about \(W\) is **vacuous at
first order**. On the **branch that 327's own hypothesis (H3) and 328's accepted record name** —
327 `proposal-r4.md` L551-552, "carrying the same cut dressing with generator \(\Xi\) and **the same
relabelling Jacobian density**" (H3, pinned at P39), i.e. the (D-2) object, and 328
`proposal-r3.md` L693-699, "The sub-lemma's \(W\) is **(D-2)**, the cut-relabeling Jacobian, which
*is* non-trivial" — one has \(W=\pm\tfrac14\theta_0 F\neq 0\) and the symmetry clause is **not**
vacuous. **Record caveat (N3):** that statement is within 327's *model*, and 328's accepted record
conditions it on a basis/multiplication link the corpus does not supply — the corpus attaches the
relabelling Jacobian to the cut, not to the one-particle space ("the corpus records data for only
the second, **without the basis/multiplication link** ... that would make it a one-particle-space
multiplication operator", 328 L697-699; "the multiplication/basis link is absent", L703). 328's
record labels the missing link "(L-1)" ("density-acts-as-multiplication", 328 ledger record
L10110) — a label **distinct from this package's (L-1)** (no corpus formula for (D-1)); the (L-2)
label (real graph basis) is shared. The headline
cancellation (which rests only on \(W\) being *shared*, per 328's F7 narrowing) is unaffected on
either branch. The non-trivial first-order structure sits in the state-side change
\(dC^{\mathrm{state}}/d\epsilon|_0\) (327 row 17, the named missing step) and the cut dressing
\(\Xi\). **Branch caveat (recorded, not resolved here):** the manuscript corpus does not record which
object the sub-lemma consumes; 327's own text uses both wordings, which is the conflation resolved
above. The vacuity statement is therefore branch-conditional in both directions and is recorded as
such. Which branch the ledger record should foreground is the RESEARCHER-DECISION resolved in
"Decisions Taken" (option (b): foreground the branch question itself; unchanged in r3).

**No closure.** Nothing here derives `ass:dictionary`, meets the Problem A item of
Section~\ref{sec:ch17-done}, or changes any status, priority or completion label. Problem A remains
`Status: OPEN`, `Priority: CRITICAL PATH for the matrix-derived label`, `Completion: PROGRAMME
CONDITIONAL`. Spacetime and the metric remain emergent; the Euclidean structure used is a recorded
ambient-structure **input** (the flat label-space measure of appH L126-133 and L3671), not derived
geometry.

---

## Target and status

- **Problem.** A — `ass:dictionary`, the matrix-to-modular map. Ledger label (appH L15-17,
  live-verified this round): `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
  Completion: PROGRAMME CONDITIONAL.`
- **Original target** (ch17 L721-723, `sec:ch17-done` item 1, live-verified): "Assumption~\ref{ass:dictionary} is
  derived, or the chains of the other items are re-derived without invoking it. Renaming the same map
  does not meet this item." Route (b) sub-problem 1 (appH L3709-3719): construct the Presentation-A
  algebra (Definition~\ref{def:rhoD}) on nonconstant backgrounds with slice, canonical momenta, state
  and centre; sub-problem 2: an error-controlled identification with \(H_D\) or \(U_{\mathrm{ent}}\).
- **Exact edge attacked.** 328 avenue 1, frontier `next_A1_lead` (frontier L179, rank 2,
  live-verified: `rank: 2`, "NONE MINTED - named lead", src quotes 328 `review-r3.md` L100),
  whose success criterion is "resolving it either supplies the missing data or shows the clause is
  vacuous-at-order". Anchors the sources give: (D-1) at appH L3593-3597, (D-2) at appH
  L3653-3659 with the div identity at L3657. Ledger L10126-10127 records the (D-1)/(D-2)
  first-order distinction as *"a LEAD for future work, not a result."* The frontier has been
  re-pinned post-328/329 (live this round): next_1 (`A.route-b.induced-density-symmetry-from-corpus`)
  is attempted-open after 328; `next_A1_lead` remains the named lead at rank 2; L186 records "Next
  free ledger ordinal 234; next proposal ID 330"; L190 `next_full_scan_ordinals_post328_329slug:
  [234]`.
- **Why this edge.** It is the most recent granting review's (328 r3) rank-1-of-four; it is **not**
  stalled or rejected (STALLED scan re-run this round: the only STALLED records at ledger LF
  \(\geq 9700\) are **307 at L9784** and **322 at L9946** — unchanged); it is dispatchable (the
  orchestrator dispatched it; this is its revision round). The two most recent SME scout reports
  (`reports/sme-scout-20261229-1113.md`, `reports/sme-local-gpu-20261229-0149.md`) contain no
  induced-density / relabelling / graph-restriction content (grep-verified this round), so the
  carried r1/r2 claim that the scouts do not touch this edge stays accurate.
- **Dependencies.** appH L10040-10042 (live-verified): the matrix-derived route through
  `ass:Sent-density` depends on Problem A, so Problem A gates G-derived. ch17 L688-693 (live): a
  derivation of B or F that still invokes `ass:dictionary` is DERIVED only after Problem A.
- **Critical-path set re-derived from live ch17 L720-752:** A (L721), B (L724), C (L728), D1 (L732),
  E (L738), F (L740), G-derived (L743), N (L747). Matches the standing scope. H, I, J remain
  optional (ch17 L705, live).
- **DERIVED or PROGRAMME-CONDITIONAL:** **PROGRAMME-CONDITIONAL.** No label change; nothing closes.

---

## Source reading

**Digest + targeted reads** (no full scan claimed; protocol-3(a) full scan stays pinned at ordinal
234, not due this round — no payload integrated, no definition/assumption/scope/status change; the
r2 review confirmed a non-bare-ACCEPT verdict does not discharge the debt, and the recommended
disposition — a by-slug record consuming no ordinal — leaves it exactly at 234).
`scratch/digest.md` reports `DIGEST CURRENT` (re-run this round); `chapters/` and `bib/` are **clean
at `2de51a3`** (`git status --short -- chapters/ bib/ namcg-book7.tex` empty); branch `local/gpu`.

**Live re-verification this round (LF-line convention).** appH is CRLF with 0 bare LF (re-measured:
1,820,239 B, 10,981 CR, 10,981 CRLF, `b"\n"`-split yields 10,982 elements the last empty), so LF
line = CRLF line = index in a `b"\n"` split + 1. `reports/ledger.md` carries 4 bare CR bytes
(re-measured; 1,588,197 B, 10,246 LF lines); its LF line numbers are cited, never `splitlines()`.
The 327/328 proposal files are **pure LF** (0 CR: 328 `proposal-r3.md` 105,420 B / 1,501 LF lines;
327 `proposal-r4.md` 64,992 B / 1,022 LF lines), so the same convention applies to them. Read in
full and re-pinned against live bytes this round:

- `review-r2.md` in full (the authoritative source for this round; hash-pinned, pack P43);
  `proposal-r2.md` in full (hash-pinned, P41); `verify_330_r2.py` in full and re-run as baseline
  (**56 checks / 0 failures; all nine perturbations FIRED**, byte-identical invariants to the
  captured r2 outputs); `review-r1.md` GK-11 section (targeted read, hash-pinned P42).
- appH L15-17 (Problem A label), L126-133 (trace pairing), L130-131, L2243 (selection form),
  L2288, L2339 (weights of the quadratic operator), L2424 (\(h=\sqrt\xi\,w\)), L2531 (Gaussian
  operator), L2576 (Euclidean-section \(w=\delta\)), L2579 (\(h=\sqrt\xi\,w\)), L2650-2651,
  L2905-2912 (symplectic form, symmetric-map caveat, covariance identity), L3557-3702 region
  (slice/flow/cut, (D-1) L3593-3597, transport L3582-3586, (D-2) L3653-3659 with div identity
  L3657, "graph restriction" L3663, "flat density" L3671), L3694-L3702 (DRAFT anchor block,
  re-measured: **432 bytes, sha256(16) `3fcf1239a6d3089f`, 1 occurrence**; the bare
  `\paragraph{Missing step.}` occurs 9×, so it is not a valid anchor alone), L3702-3732 (Missing
  step), L10038-10043 (Problem A gates `ass:Sent-density`).
- ch17 L688-693, L705, L710-752 (critical-path items at L721, L724, L728, L732, L738, L740, L743,
  L747).
- ledger LF L10101-10153 (the 328 accepted record, read for the N3 caveat and the record format),
  L10126-10127, L10141, L10145-10147; STALLED scan re-run (result above).
- frontier LF L144-161 (`recommended_dispatch_post337` queue: next_1 attempted-open, next_2
  "ATTEMPTED TWICE", next_3 "attacked by package 327 ... Residuals named", next_4 rule-3 closeness,
  next_5 not unblocked, next_6 all-orders, next_7 bounded sub-lemma, next_8 demoted — the carried
  alternative-rejection list stays accurate), L177-192 (`next_A1_lead` L179,
  `derivation_first_qualification_post328_329slug` L184, `next_proposal_id_post328_329slug` L186,
  `next_full_scan_ordinals_post328_329slug: [234]` L190).
- 328 `proposal-r3.md` L685-703 (height increment L690-692; \(W\) is (D-2) at L693-699 with the
  basis/multiplication-link clause at L697-699; Decision D1 at L701-703).
- 327 `proposal-r4.md` L374 (row 6, model), L385 (row 17, unresolved — the named missing step),
  L389 (row 21), L545-562 (H1-H3 at L547-553; \(W\) wording at L555-557).
- `scratch/gk330/gk_gk11.py`, `gk_gk11b.py`, `gk_gk11c.py` — the gatekeeper's own GK-11 re-test
  scripts (read-only; git-ignored scratch), read **to fix the component identification of the
  corrected vanishing condition** recorded in Part 3 below. Reading them is source reading, not
  re-derivation; this package does not re-derive GK-11 (round-3 dispatch instruction: corroboration
  only).
- The two most recent SME scout reports (grep-verified: no induced-density / relabelling /
  graph-restriction tokens).

No unreadable files. The r2 dispatch's stale-pointer discrepancy note is carried: the task's
"Missing step around L3516-3546" / "route-(b) region around L3556-3745" are pre-325/326 line
numbers; the **live** file has the Missing step at **L3702-3732** and the route-(b) region at
**L3557-3700**. All citations below use the live LF line numbers.

---

## Round-3 revision: finding-by-finding resolution

Every item the round-3 dispatch names is addressed. Locations are r2 line numbers; resolutions are
in this file. The review's own severity labels govern: N1-N3 are informational ("Required action:
None required for acceptance"); they are applied here as records, and the r2 CLOSED findings are
re-verified below to stay CLOSED.

### N1-N3 and the GK-11 correction

| Item | Severity (review's own) | Resolution in r3 |
|---|---|---|
| **N1** claim 10 says "orbit-dependent" where Part 4 says "generally"; ST8 shows a special orbit shift can leave \(c_1\) fixed | informational | **"generally" added at every unqualified predicate occurrence**: Result A (L46), Result C (L73), contrast table \(O(\epsilon^2)\)-coeff cell (L303) and orbit-covariance cell (L304, now explicit: "not invariant under every shift (non-invariance: C3/C6; the special shift \(\lambda=y_2\) leaves it fixed — ST8/C6)"), Part 4 sentence (L313), claim-table row 10 (L379). The claim is stated as a **non-invariance** statement throughout; C3 (generic shift moves \(c_1\), \(0\to0.58\)) and C5 (the sweep) carry it, with C6 pinning both bracketing halves at two \(\theta_0\) values and ST10 giving C6 teeth. Tag stays **established** (non-invariance established by C3/C6; invariance is the theorem J3). The nominal "orbit-dependence" in the F7 scope sentence (L52) is left as a noun; the qualifier lives in row 10 and Part 4. |
| **N2** appH L2576's \(w=\delta\) is a Gaussian-kernel weight related to the index-set selection form by \(h=\sqrt\xi\,w\), not literally the selection form; it is secondary support | informational | **Re-scoped accurately** in Part 3: L2243 remains the **selection form on the matrix index set** (\(h\) a positive-definite form, \(\delta_{\mu\nu}\) one recorded example — "such as \(\delta_{\mu\nu}\) of the Euclidean section"); L2576's \(w=\delta\) is now stated as the **weight vector of the Gaussian operator** \(L=\sum_l w_l(\mathrm{ad}^x_l)^2\) (L2531, L2339), **related to the index-set form by \(h=\sqrt\xi\,w\)** (L2424, L2579) — a **secondary** support for reading (S), not literally the selection form \(S_h\); neither object is a label-space density. The load-bearing supports (L126-133 trace pairing, L3671 "flat density", L2905 density-free symplectic pairing) are unchanged and stay pinned (P22/P15/P11). New pins P31-P35. "Decisions Taken" item 4 updated accordingly. |
| **N3** 328's accepted record also names a missing basis/multiplication link that the proposal does not restate beside the (D-2) branch | informational | **Carried explicitly** in three places so any ledger record can cite it: the Result consequence paragraph (N3 record caveat, with the 328 L697-699/L703 quotes and the label-collision note), Part 5's (D-2) branch bullet ("Record caveat (N3)") and the Part 5 Scope limit, and claim 12's dependency string. The label collision is flagged: 328's record labels the missing link "(L-1)" ("density-acts-as-multiplication", 328 ledger record L10110) — **distinct from this package's (L-1)** (no corpus formula for (D-1)); the (L-2) label (real graph basis) is shared. New pins P36-P38 (328 L693/L698/L703) and P39 (327 H3 L552). The proposed by-slug ledger record below carries the caveat beside the (D-2) branch. |
| **GK-11 correction** (the review's correction of its own r1 text): the first-order coefficient vanishes for a metric **block-diagonal in the slice/normal split**, not merely for one without slice-crossing components | record | **Recorded in Part 3 in the corrected form**, attributed to review-r2 ("A correction to my own r1 review"), with the definitional component content (the components crossing the slice-normal direction and the base directions vanish). The citation stays **corroboration only and is not re-derived** (round-3 dispatch instruction); no derivation block is added to the r3 pack for GK-11, and no classification changes (reading (S) stays an `input`; rows 7-8 stay `conditional`). The component identification was fixed by reading the gatekeeper's own re-test scripts (`scratch/gk330/gk_gk11*.py`, recorded under Source reading); a bounded observation about the test's zeroing set is in "Special instructions". |

### r2 CLOSED findings stay CLOSED after the r3 edits

| r1 finding / flag | r2 status | r3 re-verification |
|---|---|---|
| **F1** claim 11 split (11a established / 11b conditional) | CLOSED | Rows 11a/11b untouched in r3; Result C's face-identification sentence unchanged (only the orbit-dependence qualifier amended). The split stays sound. |
| **F2** branch-conditional vacuity; no "mistake" framing; RESEARCHER-DECISION option (b) | CLOSED | r3 adds the N3 caveat **beside** the (D-2) branch — it strengthens the branch caveat without selecting a branch; M4 stays branch-neutral (N3 note added to its comment only); ST6-ST9 kept and firing. |
| **F3** (D-2) sign: corpus transport realises the minus sign | CLOSED | Result B, the contrast-table \(\pm\tfrac12\theta_0 F\) cell and pins P20/P21 untouched; reproducing. |
| **F4** reading (S) re-anchored on L126-133/L3671/L2905 | CLOSED | r3 **extends** the re-scoping (N2): L2243 stays the selection-form support; the load-bearing anchors are unchanged and re-pinned (P11/P12/P15/P22-P25). |
| **F5** constructive block C; teeth ST6-ST9 | CLOSED | C1-C5/D5 untouched and reproducing (C2 separation \(0.58\); C5 sweep); r3 adds C6 (constructive, two \(\theta_0\) values) and ST10 (C6 teeth). |
| **F6** line counts 10,981 CRLF / 10,982 split elements | CLOSED | L3 re-pinned live this round (10,981 CRLF; 10,982 split elements; 1,820,239 B re-measured). |
| **F7** increment over 328 scoped | CLOSED | Result A's F7 scope paragraph carried; the N1 "generally" qualifier is consistent with its scoping (the increment is the formula, its \(O(\epsilon^2)\) coefficient and its orbit-dependence, now precisely stated). |
| **F8** symmetric-map caveat (appH L2908) | CLOSED | P26/P27 and the Part 5 branch caveat untouched; reproducing. |
| **F9** DRAFT grammar + right-margin caution | CLOSED | The DRAFT is carried **byte-unchanged** from r2 (the r2 review found it correctly conditioned and branch-caveated); anchor facts re-measured (432 B / `3fcf1239a6d3089f` / 1 occurrence; P28-P30). Forward-looking requirement recorded: at any future integration the DRAFT's branch sentence should carry the N3 caveat. |
| **RESEARCHER-DECISION** which branch to foreground | CLOSED (option (b)) | The foregrounding decision is unchanged; N3 is carried beside the branch question as the review recommends ("Carry Finding N3's caveat with it"). |

**Resolved tally disagreement (no longer live).** The r2 proposal recorded an honest disagreement
with the review-r1 F1 suggested tally (9/5/1/2 = 17). The r2 review **adjudicated**: the review-r1
figure was the gatekeeper's own arithmetic error and is **withdrawn**; the correct post-split tally
is **10/5/1/2 = 18** (the review's own re-count: established = rows 1,2,3,4,5,9,10,11a,14,17;
conditional = 7,8,11b,12,13; input = 6; unresolved = 15,16). The r3 tally is unchanged at
**10/5/1/2 = 18** (recounted below): N1 changes row 10's wording, not its tag; N2/N3 do not touch
the classification.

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
density**", the (D-2) wording, pinned at P39; and the only corpus *formula* for a first-order density
is (D-2) at L3657). Package 328 exposed this as a conflation and recorded the distinction as a LEAD,
not a result (ledger L10126-10127). 328's accepted record goes further and concludes the sub-lemma's
\(W\) *is* (D-2) (`proposal-r3.md` L693-699), **conditioning it on the absent
basis/multiplication link** (N3; see Part 5). This package resolves the conflation and records the
branch question (F2).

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

**Reading (S) (F4 re-anchored; N2 support re-scoped).** *The induced density of the graph-restricted
one-particle space is the density induced by the recorded ambient Euclidean / Lebesgue structure.*
The flat label-space measure is what the corpus records: the trace pairing integrates against
\(\int fg\) on \(\mathbb R^4\), \(\operatorname{Tr}W_\Theta(f)W_\Theta(g)=(2\pi)^{-2}|\operatorname{Pf}\Theta|^{-1}\!\int fg\)
(L126-133), and the integration by parts is against "the flat density" (L3671); the constant-block
pairing uses the symplectic form \(\sigma((f_1,g_1),(f_2,g_2))=\langle f_1,g_2\rangle-\langle
g_1,f_2\rangle\) (L2905), which carries **no** density. The positive-definite form \(h\) of appH
L2243 is the **selection form on the matrix index set** (\(\delta_{\mu\nu}\) one recorded example —
"such as \(\delta_{\mu\nu}\) of the Euclidean section"), not the label-space density. The
Euclidean-section weight \(w=\delta\) of appH L2576 is the weight vector of the Gaussian operator
\(L=\sum_l w_l\,(\mathrm{ad}^x_l)^2\) (L2531, L2339), **related to the index-set form by
\(h=\sqrt\xi\,w\)** (L2424, L2579) (N2): it is a **secondary** support for reading (S) — a recorded
relation between two index-set-side objects — and is **not literally the selection form** \(S_h\);
neither object is a label-space density. No curved or weighted ambient density is recorded.
**Reading (S) is therefore not an arbitrary choice but the unique recorded candidate — yet it is
still a reading, not a corpus sentence, so Result A stays conditional.** (The gatekeeper's
informative check GK-11 — that the vanishing of (D-1)'s first-order coefficient is *not*
metric-independent, so (S) genuinely carries the load — is consistent with this; it is not re-derived
here and is cited only as corroboration that the `conditional` tags are not over-cautious. The r2
review corrects its own r1 record of the vanishing condition: for a general constant ambient metric
the first-order coefficient of \(\det(\text{pullback})\) is **not** zero, and it vanishes when the
metric is **block-diagonal in the slice/normal split** — definitionally, when the components crossing
the slice-normal direction and the base directions vanish — not merely when the components the r1
text loosely called slice-crossing are absent (review-r2, "A correction to my own r1 review"). This
proposal records that corrected form only, attributed; it neither re-derives the condition nor
upgrades the citation beyond corroboration.)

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

**Contrast (verify C1-C6, constructive; N1 qualifier applied).**

| | (D-1) under (S) | (D-2) |
|---|---|---|
| first-order coeff | \(0\) | \(\pm\tfrac12\theta_0 F\) (sign a convention; F3) |
| structure | quadratic in graph gradient; sees only \((2)\)-component | linear in flow divergence; full antisymmetric contraction |
| \(O(\epsilon^2)\) coeff | \(\tfrac12\|\nabla(\theta_0 b)_2\|^2\), **generally orbit-dependent** (N1) | (different object) |
| orbit covariance | first-order coeff trivially invariant; \(O(\epsilon^2)\) coeff **not** invariant under every shift (non-invariance: a generic shift moves it, C3/C6; the special shift \(\lambda=y_2\) leaves it fixed — ST8/C6) | first-order coeff **orbit-invariant**, curvature-determined |
| agree at first order | \(\iff \theta_0 F=0\) | \(\iff \theta_0 F=0\) |

The two control profiles in verify C2 are **constructed from an actual \((A,G)\)** (F5): profile 1
(\(A=(y_2,0,0,0)\), \(G=0\)) has \(|\nabla(\theta_0 b)_2|=0\) on \(\Pi\) but \(\theta_0 F\neq 0\);
profile 2 (\(A=d\chi\), \(\chi=y_1y_3\), \(G=0\)) has \(\theta_0 F=0\) but \(|\nabla(\theta_0
b)_2|\neq 0\). Under the orbit shift \(G\mapsto G+\lambda\) (\(b\mapsto b-\partial\lambda\)):
\(\mathrm{div}(\theta_0\partial\lambda)=0\) so (D-2)'s first-order coefficient is invariant (and
\(F=dA\) is unchanged, L2651), while \(|\nabla(\theta_0(b-\partial\lambda))_2|^2\) generally differs
from \(|\nabla(\theta_0 b)_2|^2\), so (D-1)'s leading non-trivial coefficient is **generally**
orbit-dependent (N1) — a **non-invariance statement, not universal movement**: C3/C6 exhibit the
generic shift \(\lambda=y_1y_3\) that moves \(c_1\) (\(0\to0.58\)), while the legitimate shift
\(\lambda=y_2\) leaves it fixed (ST8/C6).

**Resolution of the conflation (F1 split).** (D-1) and (D-2) are the induced densities of the **two
faces of one recorded flow** \(T_\epsilon\): the slice face is the preimage
\(T_\epsilon^{-1}(\Pi)\) (density \(w=\sqrt{1+|\nabla\eta|^2}\), first-order coefficient \(0\)), the
region face is the image Jacobian \(\det(DT_\epsilon)=1+\epsilon\,\mathrm{div}(\zeta)\) (first-order
coefficient \(\pm\tfrac12\theta_0 F\)). The **face identification is established** (claim 11a); the
**slice-face density value is conditional** on reading (S) (claim 11b, via claim 8). They are **not**
the same object; the 327 sub-lemma's \(W\), anchored to both records, conflates them.

### Part 5 — consequence for the 327 sub-lemma (conditional on 327's model; branch-conditional, F2/N3)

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
  conditional reality chain, on Euclidean conventions), a multiplication operator. **Record caveat
  (N3):** 328's accepted record conditions this identification on a basis/multiplication link the
  corpus does not supply (328 `proposal-r3.md` L693-699: the corpus attaches the relabelling
  Jacobian to the cut, not to the one-particle space — "the corpus records data for only the second,
  without the basis/multiplication link ... that would make it a one-particle-space multiplication
  operator"; L703: "the multiplication/basis link is absent"). 328's record labels the missing link
  "(L-1)" ("density-acts-as-multiplication", 328 ledger record L10110) — **distinct from this
  package's (L-1)** (no corpus formula for (D-1)); the (L-2) label (real graph basis) is shared.
  The "not vacuous" statement is therefore a statement **within 327's model**, with the
  multiplication-operator status itself unrecorded. **Branch caveat (F8):** appH L2908 records that
  "a symmetric map such as \(1+\epsilon T_w\) changes \(\sigma\) at first order", and the corpus
  covariance identity L2909-2912 (\(dC_\epsilon/d\epsilon|_0+[C_0,\Xi]\), no density term) is derived
  from the \(\sigma\)-preserving **orthogonal** \(O_\epsilon\). The (D-2) branch with a nonzero
  symmetric multiplication \(W\) is therefore in tension with the corpus's \(\sigma\)-preservation;
  this is a completeness gap on a consequence already conditional on 327's *model*, not an error in
  it.
- **Detection (verify M4, branch-neutral):** the two branches give different first-order cut-side
  factors — the (D-2) branch adds \(\{\tfrac14\theta_0 F\cdot I,\,C_0\}\neq 0\) relative to the
  (D-1) branch — so the conflation is detectable and the branches are distinguishable. This is
  recorded as a branch distinction, **not** as a "mistake" on either side.

**Scope limit.** This consequence is conditional on 327's *model* (a modelling choice; the corpus does
not write the density factor into the restricted covariance) and, on the (D-2) side, on the absent
basis/multiplication link that 328's accepted record names (L693-699, L703; N3): the corpus does not
attach the relabelling Jacobian to the one-particle space, so even the (D-2) branch's
multiplication-operator reading is a statement within 327's model. On the (D-1) side it is conditional
on reading (S). It does not touch the state-side missing step (327 row 17:
\(dC^{\mathrm{prep}}/d\epsilon|_0\) unresolved), the tilt of the momenta (which 327's model does not
separate), or the (L-1)/(L-2) absences (this package's labels).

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
| 10 | (D-1) \(O(\epsilon^2)\) coeff **generally** orbit-dependent (non-invariance: C3/C6; the special shift \(\lambda=y_2\) leaves it fixed — ST8/C6); (D-2) first-order coeff orbit-invariant | **established** |
| 11a | The two records are the induced densities of the preimage and image faces of one flow \(T_\epsilon\) | **established** (flow identity S1; corpus readings L3593-3597, L3653-3659) |
| 11b | The slice-face density is \(1+\tfrac{\epsilon^2}{2}\|\nabla(\theta_0 b)_2\|^2+O(\epsilon^3)\) | **conditional** (claim 8; on reading (S)) |
| 12 | 327 sub-lemma: branch-conditional — vacuous at first order under (S)/(D-1); **not** vacuous under 327's (H3)/(D-2) | **conditional** (on 327's model; branch-conditional, F2; the (D-2) side is within the data 328 supplies — the basis/multiplication link is absent, N3) |
| 13 | Under (D-2) reading \(W=\pm\tfrac14\theta_0 F\) | **conditional** |
| 14 | (L-1): no corpus formula for (D-1) | **established** (corpus absence, re-scanned P19) |
| 15 | (L-2): no real graph basis | **unresolved** (standing absence, not addressed) |
| 16 | Named missing step \(dC^{\mathrm{prep}}/d\epsilon|_0\) | **unresolved** |
| 17 | No closure of Problem A; no label change | **established** |

**Tally: 10 established / 5 conditional / 1 input / 2 unresolved = 18 rows.** (Established:
1,2,3,4,5,9,10,11a,14,17. Conditional: 7,8,11b,12,13. Input: 6. Unresolved: 15,16.) **Recounted
this round:** the N1 amendment changes row 10's wording, not its tag; N2/N3 do not touch the
classification; the tally is unchanged from r2. The r2 review adjudicated the r1 tally question —
10/5/1/2 = 18 is the correct post-split tally and the review-r1 17-row suggestion is withdrawn as
the reviewer's own arithmetic error — so the disagreement recorded in r2 is resolved and no longer
live.

---

## Proposed changes

**Default this round: NO manuscript payload** (unchanged from r1/r2, endorsed again by the r2
review: "Accept the package as recorded; do not integrate this round"). The derivation is presented
in this proposal for gatekeeper assessment. Rationale: the headline result (Result A) is conditional
on reading (S), an interpretive reading that is *not* a corpus sentence, and it sits in the
route-(b)/Missing-step scope neighborhood (appH L3557-3732); integrating a conditional paragraph
there now risks being read as introducing a new interpretation into a scope-sensitive region without
author sign-off. The standing caveat (appH L3719-3721) — the two sub-problems "do not meet the item
by themselves" — is untouched.

**Recommended disposition (the r2 review's):** a **by-slug ledger record consuming no ordinal**,
which keeps the protocol-3(a) full-scan debt pinned at ordinal **234** (frontier L190; L186 records
"Next free ledger ordinal 234; next proposal ID 330"). The proposed record text is below for the
orchestrator's by-slug record (`reports/` has a single writer; this package writes none of it).

**PROPOSED by-slug ledger record (text for the orchestrator; NOT written by this package):**

```text
## 330-a-d1-induced-density-formula - ACCEPTED (conditional clarification; by-slug record;
## ordinal-free; not integrated)

Date 2026-12-30. Problem A (ass:dictionary), route-(b) sub-problem 1, the (D-1)/(D-2) density
distinction; edge 328 avenue 1 (frontier next_A1_lead, rank 2). BASE 2de51a3.

Claim (bounded, conditional clarification; per the gatekeeper's disposition): the two "induced
densities" of route-(b) sub-problem 1 are the induced densities of the two faces of one recorded
relabelling flow T_eps(y) = y + eps*theta_0*b(y) - the slice face is the flow preimage
T_eps^{-1}(Pi), the region face is the flow image Jacobian det(DT_eps). Under reading (S) (an
input: the induced density is the one induced by the recorded ambient flat label-space measure,
appH L126-133, L3671; the symplectic form L2905 carries no density) the graph-restriction density
is w = sqrt(1+|grad eta|^2), whose first-order coefficient is exactly 0, versus (D-2)'s
+- (1/2) theta_0 F (sign a convention the corpus transport resolves against the forward sign).
The 327 symmetry clause is branch-conditional: vacuous at first order on the (S)/(D-1) branch;
not vacuous on the branch 327's (H3) and 328's accepted record name, (D-2) - a statement within
327's model, with the basis/multiplication link 328 names absent (328 proposal-r3.md L693-699,
L703; 328 labels it "(L-1)", distinct from this package's (L-1)/(L-2)). The conflation in 327's
sub-lemma wording (both records anchored to W) is resolved. No closure: nothing derives
ass:dictionary; (L-1) (no corpus formula for (D-1)) stands; the named missing step
dC^prep/delta eps|_0 (327 row 17) is untouched.

Record carries: (i) the corrected classification tally 10 established / 5 conditional / 1 input /
2 unresolved = 18 (adjudicated at review-r2; the review-r1 17-row suggestion withdrawn as the
reviewer's own arithmetic error); (ii) the N1 qualifier - (D-1)'s O(eps^2) coefficient is
GENERALLY orbit-dependent (non-invariance: the generic shift moves it, C3/C6; the special shift
lambda=y2 leaves it fixed, ST8/C6), not universally moving; (D-2)'s first-order coefficient is
orbit-invariant (theorem); (iii) the N2 support re-scoping - appH L2243 is the index-set
selection form (delta one recorded example); L2576's w=delta is the Euclidean-section Gaussian
weight, related by h=sqrt(xi) w (L2424, L2579), a secondary support, not literally the selection
form; (iv) the N3 caveat beside the (D-2) branch (above); (v) GK-11 cited as corroboration only
(the first-order vanishing is not metric-independent), with the review-r2 corrected vanishing
condition (block-diagonal in the slice/normal split); (vi) no status, priority or completion
change.

Standing caveat: the headline is conditional on reading (S), an input and not a corpus sentence;
the vacuity statement is branch-conditional in both directions; the (D-2) sign is a convention.
Evidence classes: face identification established (flow identity + corpus readings); (D-1)
formula conditional on (S); (D-2) established up to sign convention; div identity an established
re-derivation of a corpus identity (appH L3657); 327 consequence conditional on 327's model.
No manuscript edit, no payload, no splice, no compile certificate, no build; recorded by slug,
ordinal-free; ordinal 234 stays free. Status: Problem A remains Status: OPEN / Priority:
CRITICAL PATH for the matrix-derived label / Completion: PROGRAMME CONDITIONAL. Spacetime and
the metric remain emergent. Milestone: none.
```

**Optional DRAFT (carried BYTE-UNCHANGED from r2; for the gatekeeper's convenience only; NOT
proposed for integration this round).** The r2 review found the re-draft "correctly conditioned and
branch-caveated" and recommended it "should **not** be integrated on the strength of this review";
the r3 amendments (N1/N2/N3) are ledger-record points, and the DRAFT mentions neither orbit
covariance nor the L2576 support, so no DRAFT text change is required by them. It remains
**not for integration** until a gatekeeper ACCEPT and author sign-off, and the gatekeeper should
re-derive it before any future integration. **Forward-looking requirement (recorded, r3):** if the
DRAFT is ever pursued, its branch sentence ("under the relabelling-Jacobian reading it is not
[vacuous]") should carry the N3 caveat — the statement is within 327's model, with the
basis/multiplication link 328 names absent. Anchor (re-measured this round): the unique 432-byte
block spanning appH **L3694-L3702**, sha256-16 `3fcf1239a6d3089f`, **1 occurrence** (pack
P28-P30).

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
2026-11-26; in the carried DRAFT the formulae are already in displays or short enough for inline
math, but a build scan is required at integration time. No build is required this round because
nothing is spliced.

**Stale passages elsewhere:** none. No existing equation or sentence is removed or replaced.

---

## Verification scripts

**Pack:** `proposals/330-a-d1-induced-density-formula/verify_330_r3.py` (this folder), 44,232 B,
sha256 `b681dc6c611f287ca9bf483532f59d28ccebaabd743b7cd859a9a4804feed2fb` (sha256(16)
`b681dc6c611f287c`). Blocks: P (corpus pins + (D-1)-formula absence re-scan + DRAFT-anchor pin +
F3/F4/F8 pins + **N2 pins P31-P35** + **N3 pins P36-P38** + 327 H3 pin P39 + **baseline sha256
pins P40-P45**), S (slice/flow duality), D (induced-density formula), J ((D-2) re-derivation),
**C (contrast, constructive — F5; + C6 bracketing — N1)**, M (327-model consequence, branch-neutral
M4 with the N3 note in its comment), L (LF-citation convention + live line-count facts). All r2
checks are inherited unchanged (56 of them); r3 adds 16 (9 pins + 6 baseline hashes + C6).

**Reproduction pack (exact re-run commands and expected invariant outputs):**

```
cd C:/Users/redgi/Projects/namcg-lab@gpu
python -I proposals/330-a-d1-induced-density-formula/verify_330_r3.py
python -I proposals/330-a-d1-induced-density-formula/verify_330_r3.py --selftest
```

Expected invariant outputs (captured in `output_verify_330_r3.txt` 5,140 B, sha256(16)
`5ce24e076c62f3c9`, and `output_selftest_330_r3.txt` 5,986 B, sha256(16) `d631bd5a6ce19fdac`):

- **Main run:** `--- summary: 72 checks, 0 failures ---`, exit 0. Key invariants:
  - `P19`: no explicit (D-1) formula token in appH L3557-3700 (`hits=[]`) — the (L-1) absence.
  - `P20/P21`: the corpus transport realising the pullback sign (F3), L3585-3586.
  - `P22-P25`: flat label-space measure (L130 trace pairing) and the index-set selection form
    (L2243 "positive-definite form"/"such as", L2576 `w=\delta`) (F4, extended by N2).
  - `P31-P35` (N2): appH L2424 and L2579 `h=\sqrt\xi\,w`; L2531 "Gaussian operator"; L2339
    "Weights of the quadratic operator"; L2576 "Keep the notation of the preceding paragraph".
  - `P36-P38` (N3): 328 `proposal-r3.md` L693 "cut-relabeling Jacobian", L698
    "basis/multiplication link", L703 "multiplication/basis link is absent"; `P39`: 327
    `proposal-r4.md` L552 "relabelling Jacobian density" (H3).
  - `P40-P45`: the six r1/r2 baseline files sha256-identical (deliverable: baselines remain
    byte-identical).
  - `P28/P29/P30`: DRAFT anchor 432 B / `3fcf1239a6d3089f` / 1 occurrence.
  - `S1`: `(T_eps(y))_2 - sigma^2(y) = 0` identically. `S3`: height residual \(O(\epsilon^3)\),
    ratios \(\approx[7.85,7.92,7.96]\).
  - `D1`: \(\det(I+\nabla\eta\nabla\eta^{\mathsf T})=1+|\nabla\eta|^2\) (\(n=3\)). `D2`: rel err
    \(\approx 2.5\times10^{-6}\). `D3a`: (D-1) first coeff \(0\), ratios \(\approx[2,2,2]\). `D3b`:
    second coeff \(1.2200\), residual ratios \(\approx[3.99,4,4]\).
  - `J1`: \(\operatorname{div}(\theta_0 A)-\tfrac12\theta_0^{\mu\nu}F_{\mu\nu}=0\). `J3`:
    \(\operatorname{div}(\theta_0\,d\lambda)=0\).
  - **`C1`-`C6` (constructive):** `C1` profile-1 \((c_1=0,\;c_2=-1)\); `C2` the two constructed
    profiles separate \((0,-1)\) vs \((0.58,0)\); `C3` orbit shift leaves \(c_2=-1\) invariant and
    moves \(c_1\;0\to0.58\); `C4` agreement iff \(c_2=0\); `C5` separation holds across
    \(\theta_0^{(0,1)}\in\{-2,-1,-0.5,0.5,1,2\}\); **`C6` (N1)** brackets the orbit-dependence at
    two \(\theta_0\) values: default — \(c_2=-1.00\) invariant under both shifts, \(c_1\;0.00\to
    0.58\) (generic \(\lambda=y_1y_3\), moves) / \(0.00\) (special \(\lambda=y_2\), fixed);
    \(a_{01}=2\) — \(c_2=-2.00\) invariant under both, \(c_1\;0.00\to2.08\) / \(0.00\).
  - `D5`: graph first coeff \(0\) vs relabelling Jacobian \(-1\) (constructed from profile 1).
  - `M2`: \(W=0\Rightarrow dC_{\mathrm{lift}}/d\epsilon|_0=C_1+[C_0,\Xi]\). `M4`: the (D-2) branch
    adds \(\{0.1750\,I,C_0\}\neq 0\) vs the (D-1) branch, \(\|\delta\|\approx 4.22\) (branch-neutral).
  - `L3`: appH CRLF lines \(=10{,}981\); split elements \(=10{,}982\) (F6).
- **Selftest:** all **ten** injected perturbations FIRE; `--- selftest: ALL PERTURBATIONS FIRED ---`,
  `0 missed perturbations`, exit 0. ST1-ST5 are the r1 positive controls (height-sign flip; spurious
  first-order density term; symmetric \(\theta_0\); dropped \(O(\epsilon^2)\) height term; no
  conflation). ST6-ST9 (r2, F5) probe block C / D5 / the claims-9-10 dependencies. **ST10 is new
  (N1)** and gives C6 teeth:
  - `ST10` \(\theta_0\) with \(a_{01}=a_{12}=0\) makes \(\theta_0^{(1,0)}=\theta_0^{(1,2)}=0\), so
    on profile 1 the generic orbit shift \(\lambda=y_1y_3\) does **not** move \(c_1\) (it stays
    \(0\)): C6's "generic shift moves \(c_1\)" half fails — C6 computes the bracketing genuinely
    rather than asserting the non-invariance.

**Parameter coverage (F5/N1; verify-pack parameter-coverage lesson).** C6 tests its bracketing at
two \(\theta_0\) values (default and \(a_{01}=2\)); C5 sweeps \(\theta_0^{(0,1)}\) over
\(\{-2,-1,-0.5,0.5,1,2\}\) and confirms the separation is structural; the orbit-covariance checks
C3/C6 use a generic \(\lambda=y_1y_3\) (\(c_1\) changes) and ST8/C6 use the special \(\lambda=y_2\)
(\(c_1\) invariant), bracketing the dependence; ST10 breaks C6 from the other side (\(c_1\)
invariant under the *generic* shift when \(\theta_0\) couples nothing). Counterexample teeth:
ST6/ST7/ST8/ST9/ST10 each break a check by perturbing the underlying claim.

**Baseline integrity (deliverable).** The r1/r2 baselines remain byte-identical:
`proposal-r1.md` 34,837 B sha256 `3a2e0764d91c6315ecf836dabd7c8822ee480c043af2aa5eae18ed65f5a46077`;
`proposal-r2.md` 49,920 B sha256
`aa2308158729c448743a4af63d811e5d767835af716ba21c514ee00c751e8ca6`; `review-r1.md` 37,528 B sha256
`6c374ec1ca43ab621e0fa2507642c25ac190ea72b9792a9d7c0fd9b988eae4e0`; `review-r2.md` 44,601 B sha256
`424231abd73cd634480c88d4717a02a49113685988406bc001a682df912dfc8c`; `verify_330_r1.py` 29,768 B
sha256 `61a6c928daabf58207d9b501ad428dee92ae6f7c787cae9ad3a3c45028a68812`; `verify_330_r2.py`
36,088 B sha256 `6926bdf6276819a9b46437793df8f4479a90533a781a6b099825dab53c146b09`. Re-measured at
round start (all match the orchestrator's record) and re-pinned in the pack (P40-P45, checking on
every run). The r2 pack was re-run as a baseline this round: 56/0 and all nine perturbations fired,
with invariants byte-identical to the captured r2 outputs.

**Tooling note:** the pack uses `sympy` and `numpy` (run with `-I` per the environment rule).
Symbolic output is a check, not a proof; the reasoning is in "Research and reasoning" above. No
manuscript payload is spliced this round, so no `payload_kit`/compile-certificate/`build_check`
step applies; the anchor for any future payload is recorded in "Proposed changes".

---

## Decisions Taken

1. **RESEARCHER-DECISION resolved (F2 branch selection): option (b)** (carried from r2, unchanged).
   The review asked which branch the ledger record should foreground. **Resolution: foreground the
   branch question itself** — record the package as having localised the conflation and identified
   *which* object the sub-lemma consumes as the next derivation-grade target, with both branches and
   their consequences recorded symmetrically. r3 carries the N3 caveat beside the (D-2) branch, as
   the review recommends ("Carry Finding N3's caveat with it"). *Reasoning (carried):* the evidence
   supports it (327 (H3) and 328's record both name the (D-2) object); it is derivation-first (it
   mints the next target); it changes no label and keeps spacetime emergent, so it returns to the
   researcher, not the author. *Alternatives rejected (carried):* option (a) (foreground (S)/(D-1)) —
   implies the vacuity question is settled when the cited sources point the other way; option (c)
   (both symmetric, no foregrounding) — weakest signal to the planner.
2. **Claim 11 split (F1), preferred option (ii)** (carried): row 11 split into 11a (face
   identification — established) and 11b (slice-face density value — conditional). Tally recorded as
   10/5/1/2 = 18; the r2 review adjudicated this tally in r3's favour and withdrew the review-r1
   17-row suggestion.
3. **(D-2) sign carried as \(\pm\) (F3)** (carried): Result B "established up to the sign convention
   the corpus records"; the corpus transport (L3582-3586) realises the pullback (minus) sign.
4. **Reading (S) re-anchored (F4), supports re-scoped (N2)** (carried + extended): the
   ambient-structure claim is anchored on the flat label-space measure (L126-133, L3671) and the
   density-free symplectic pairing (L2905); the index-set selection form (L2243) is a selection-form
   fact with \(\delta\) one recorded example; the Euclidean-section weight \(w=\delta\) (L2576) is
   the Gaussian-operator weight related by \(h=\sqrt\xi\,w\) (L2424, L2579) — secondary support, not
   literally the selection form (N2). Reading (S) remains classified as **input**. *Rejected:* citing
   the index-set form for a label-space density (off-point); calling \(w=\delta\) literally the
   selection form (the review's point); dropping L2576 entirely (it is a real, if secondary,
   recorded relation).
5. **Verify block C rebuilt constructively (F5)** (carried): separating profiles built from an
   actual \((A,G)\); coefficients computed; teeth ST6-ST9. r3 adds C6 (bracketing) and ST10 (C6
   teeth).
6. **Edge choice (carried from r1).** 328 avenue 1 (frontier `next_A1_lead`, rank 2). Rejected
   alternatives: the minted head edge next_1 is attempted-open after 328 (a revision round does not
   re-choose the edge); the other queue items are attempted-with-residuals or rule-restricted; the
   two most recent SME scouts do not touch this object (grep-verified this round).
7. **No payload this round (carried from r1/r2, endorsed by the r2 review).** The DRAFT is carried
   byte-unchanged and remains not-for-integration; the N3 caveat is a forward-looking requirement at
   any future integration. Rejected: integrating a conditional paragraph into the scope-sensitive
   route-(b) region without gatekeeper/author sign-off.
8. **Label-space geometry kept emergent (carried from r1).** The ambient structure used is a
   recorded flat-measure input; no fundamental metric is introduced. Spacetime remains emergent.
9. **N1: align the wording to "generally orbit-dependent" at every unqualified predicate occurrence**
   (Result A, Result C, both contrast-table cells, Part 4, claim row 10), state the claim as a
   non-invariance statement, and back it computationally with C6 (both bracketing halves, two
   \(\theta_0\) values) and ST10 (teeth). *Reasoning:* ST8/GK-J exhibit a legitimate orbit shift
   (\(\lambda=y_2\)) under which \(c_1\) does not move, so the unqualified form could be
   mis-transcribed into a ledger record as "every shift moves \(c_1\)"; the review's corrected
   snippet is applied. *Rejected:* leaving the unqualified form (transcription risk); qualifying
   every nominal occurrence (noise — the noun "orbit-dependence" in the F7 scope sentence names the
   property, and the precise statement lives in row 10/Part 4); the contrast-table orbit-covariance
   cell's "not [invariant]" was already the precise non-invariance statement and is kept, now with
   the C6/ST8 pointers.
10. **N2: re-scope L2576 as the Gaussian-kernel weight** \(w=\delta\) of
    \(L=\sum_l w_l(\mathrm{ad}^x_l)^2\) (L2531, L2339), related to the index-set selection form by
    \(h=\sqrt\xi\,w\) (L2424, L2579) — secondary support, not literally the selection form; L2243
    remains the selection-form support; the load-bearing supports are unchanged. Pins P31-P35.
    *Rejected:* calling \(w=\delta\) literally the selection form (the review's point); dropping the
    L2576 citation (it is a real recorded relation, and the review's corrected snippet keeps it with
    the \(h=\sqrt\xi\,w\) relation).
11. **N3: carry the basis/multiplication-link caveat explicitly** in the Result consequence, Part 5
    ((D-2) bullet + Scope limit) and claim 12, with the 328 quotes and the label-collision note
    (328's "(L-1)" = density-acts-as-multiplication, distinct from this package's (L-1); (L-2)
    shared). Pins P36-P38 (+P39 for 327 H3). The proposed by-slug record carries it beside the
    (D-2) branch. *Rejected:* relying on the existing implicit Scope-limit coverage (the review
    recommends carrying it explicitly for any ledger record, and the branch foregrounding makes the
    (D-2) side load-bearing for the record); adopting 328's "(L-1)" label without the collision note
    (it would collide with this package's (L-1)).
12. **GK-11: record the corrected vanishing condition, corroboration only, not re-derived.** The r2
    review corrected its own r1 text: the first-order coefficient of \(\det(\text{pullback})\)
    vanishes for a constant ambient metric **block-diagonal in the slice/normal split** (definitionally:
    the components crossing the slice-normal direction and the base directions vanish), not merely
    for one without the components the r1 text loosely called slice-crossing. r3 records this
    corrected form in Part 3, attributed to review-r2; the citation stays corroboration-only; **no
    derivation block is added to the r3 pack for GK-11** (round-3 dispatch instruction: "corroboration
    only, not re-derived"; the review's disposition: "No new physics or assumptions are needed ...
    require wording only"; "Effect on this proposal: none"). The component identification was fixed
    by reading the gatekeeper's own re-test scripts (`scratch/gk330/gk_gk11*.py`), recorded under
    Source reading; a bounded observation about the test's zeroing set is in "Special instructions".
    *Rejected:* adding an independent re-derivation block (would re-derive GK-11 against the dispatch
    instruction, add gatekeeper burden for an item the review marks as having no effect on the
    proposal, and change no classification either way).
13. **Disposition: no manuscript payload; recommend the by-slug ledger record consuming no
    ordinal** (the r2 review's recommended disposition; frontier L186/L190 confirm next free ordinal
    234 and proposal ID 330). The proposed record text is in "Proposed changes" for the
    orchestrator; `reports/` has a single writer and this package writes none of it. *Rejected:*
    integrating a conditional paragraph into the scope-sensitive route-(b) region (the review's own
    recommendation is against it).

---

## Milestone assessment

**Routine — no milestone trigger claimed.** This package resolves a conflation and supplies a
conditional formula, a structural contrast and a branch-localisation; r3 amends wording, re-scopes
one support citation, carries one caveat explicitly and records one corrected condition — it derives
no critical-path step, meets no ch17 item, and changes no label. It does not trigger MILESTONE.md
triggers 1-5 (no missing step derived — \(dC^{\mathrm{prep}}/d\epsilon|_0\), 327 row 17, is
untouched; no no-go; no accepted claim shown wrong; the two errors found in the r2 round were in the
review's own r1 text, not in merged text, and the review corrected them). The r2 review assessed
milestone: none, and r3 changes no assessment input. Whether any milestone applies is the
gatekeeper's decision, not mine; I claim none.

---

## Status-label recommendation

**No label change.** Problem A remains `Status: OPEN`, `Priority: CRITICAL PATH for the matrix-derived
label`, `Completion: PROGRAMME CONDITIONAL` (appH L15-17, live-verified). The critical-path set
re-derived from live ch17 L720-752 is A, B, C, D1, E, F, G-derived, N (unchanged). This package
supplies derivation-grade *clarification* of a named missing component but does not derive
`ass:dictionary` or meet the Problem A item, so no status/priority/completion label is proposed.

---

## Author decision needed

**None for this package.** Reading (S) is recorded as an explicit conditional (input), not imposed
as a core change; no definition, assumption, scope statement or status passage is altered; no
author-gated core territory is touched. The RESEARCHER-DECISION (F2 branch selection) was resolved
in r2 as option (b) and is unchanged in r3 — a wording/scope-of-record choice that changes no label
and keeps spacetime emergent. The optional payload (if ever pursued) is flagged for gatekeeper, not
author, decision. (Noted, not raised: the chunked-scan-agent / substitute-protocol question remains
an open carried author question per frontier L190 and the r2 review; this package neither resolves
nor depends on it — the recommended by-slug disposition leaves the scan debt at 234.)

---

## Remaining open step

To close the original Problem A target, one would still need, in addition to everything below this
package leaves open:
1. **The branch question (F2, the resolved RESEARCHER-DECISION target; N3 carried).** Determine from
   327's (H1)-(H3) and 328's record which density object the sub-lemma's \(W\) actually is — the
   cheapest next derivation-grade step, and the one this package localises but does not settle —
   carrying beside it the basis/multiplication-link caveat 328's record names (the corpus attaches
   the relabelling Jacobian to the cut, not to the one-particle space).
2. **The reading question.** Establish from the matrix theory (not a reading) which ambient density,
   if any, the graph-restriction pairing consumes — i.e. replace reading (S) with a derivation, or
   show the clause is density-free. The r2 review's GK-11 re-test sharpens it: any derivation must
   also say *which* ambient structure the matrix theory selects, since the first-order vanishing is
   not metric-independent (corrected condition: block-diagonal in the slice/normal split).
3. **(L-1).** A corpus (or matrix-derived) formula for the one-particle induced density of the
   graph-restricted space, unconditional on (S).
4. **(L-2).** A real graph basis (or the weaker real structure) from the commuting spectral data.
5. **The named missing step.** \(dC^{\mathrm{prep}}/d\epsilon|_0\) (327 row 17) — the state-side
   identification, which is where the non-trivial first-order structure actually sits once the density
   clause is resolved.
6. **Routes (a)/(b) in full.** A derivation of `ass:dictionary` from the matrix model (route (a)) or
   a re-derivation of the critical-path chains without it (route (b)), per ch17 L721-723.

This package addresses the density-object conflation and localises the branch question only; items
1-6 remain open.

---

## Special instructions for the gatekeeper

- **Scope limits.** This is a conditional clarification at first order in the background gradient, in
  the Darboux class, on the Euclidean section. It is **not** a derivation of `ass:dictionary`,
  **not** a closure of Problem A or any critical-path target, and **not** a change to any definition,
  assumption, scope statement or status passage. r3 changes no mathematics; it amends wording
  (N1), re-scopes one support citation (N2), carries one caveat explicitly (N3) and records one
  corrected condition (GK-11, corroboration only).
- **Must NOT be asserted.** Do not assert that (D-1) has a corpus formula (the (L-1) absence
  stands); do not assert reading (S) is a corpus record (it is an input); do not assert the 327
  sub-lemma is closed (its state-side missing step is untouched); do not assert the vacuity result on
  the branch the cited sources disfavor without the branch caveat; do not assert any label change;
  **do not assert the orbit-dependence of (D-1)'s \(O(\epsilon^2)\) coefficient as universal
  movement** (it is a non-invariance statement: C3/C6 exhibit a shift that moves \(c_1\); the
  legitimate shift \(\lambda=y_2\) leaves it fixed — N1); **do not assert \(w=\delta\) (L2576) is
  literally the index-set selection form** (it is the Gaussian weight, related by \(h=\sqrt\xi\,w\) —
  N2); **do not assert the (D-2) branch's "not vacuous" conclusion outside 327's model or without
  the basis/multiplication-link caveat** (N3); do not conflate 328's "(L-1)" label
  (density-acts-as-multiplication) with this package's (L-1) (no corpus formula for (D-1)); do not
  assert the GK-11 vanishing condition beyond the corrected form recorded from review-r2 (it is
  corroboration only, not re-derived here).
- **Re-check items.** (1) Re-derive the slice/flow duality \((T_\epsilon)_2=\sigma^2\) and the
  preimage identity from appH L3568-3571 and L3586. (2) Re-derive \(\operatorname{div}(\theta_0
  b)=\tfrac12\theta_0 F\) and confirm the symmetric-\(\theta_0\) failure (verify J2/ST3/ST7). (3)
  Re-derive \(w=\sqrt{1+|\nabla\eta|^2}\) and the expansion
  \(1+\tfrac{\epsilon^2}{2}|\nabla(\theta_0 b)_2|^2+O(\epsilon^3)\); confirm the first-order
  coefficient is exactly \(0\). (4) Re-derive the constructive block C **including the new C6**:
  confirm profile 1 (\(A=(y_2,0,0,0)\)) gives \(c_1=0,\;c_2=-\theta_0^{(0,1)}\) and profile 2
  (\(A=d(y_1y_3)\)) gives \(c_2=0,\;c_1=\tfrac12((\theta_0^{(1,0)})^2+(\theta_0^{(1,2)})^2)\);
  confirm the orbit shift leaves \(c_2\) invariant and moves \(c_1\) under the generic shift
  (\(0\to0.58\)) and leaves \(c_1\) fixed under \(\lambda=y_2\); confirm ST10 breaks C6 from the
  \(a_{01}=a_{12}=0\) side. (5) Confirm the F2 branch caveat and the **N3 caveat** against 327
  L551-552/L556-557 and 328 L693-699/L703 (pins P36-P39). (6) Confirm the **N2 re-scoping** against
  appH L2243/L2576 (selection form / Gaussian weight) and L2424/L2579 (\(h=\sqrt\xi\,w\)) vs the
  load-bearing L126-133/L3671 (flat measure) (pins P23-P25, P31-P35). (7) Re-run the verify pack
  and selftest; confirm **72/0** and **all-ten-fired**. (8) Confirm the **baselines remain
  byte-identical** (pins P40-P45; hashes in "Verification scripts"). (9) Confirm the r2 CLOSED
  findings stay CLOSED (the per-finding table above). (10) Confirm the tally recount:
  **10/5/1/2 = 18**, row tags unchanged (N1 changes row 10's wording only). (11) Confirm no files
  outside `proposals/330-a-d1-induced-density-formula/` were changed.
- **Honesty.** The (D-1) formula is conditional on reading (S); the vacuity-at-first-order conclusion
  is branch-conditional (vacuous under (S)/(D-1), not under 327's (H3)/(D-2), the latter within
  327's model with the basis/multiplication link absent); the (D-2) sign is a convention the corpus
  resolves against the forward sign; the orbit-dependence of (D-1)'s \(O(\epsilon^2)\) coefficient is
  a non-invariance statement ("generally"), not universal movement. The r1 tally disagreement is
  resolved (the r2 review withdrew its 17-row figure as its own arithmetic error); the r3 tally
  10/5/1/2 = 18 is recounted, not copied. Negative/conditional aspects are reported as such.
- **Two bounded observations (not findings against this proposal).** (i) *GK-J intermediate
  expression:* your r2 review's GK-J records the special-shift profile as "\((\theta_0 b)_1 =
  \theta_0[1][0](y_2 - 1)\)"; with \(b' = A - d\lambda = (y_2, -1, 0, 0)\) the computed expression is
  \(\theta_0[1][0]\,y_2\) (the shifted \(-1\) falls into component 1, where \(\theta_0[1][1]=0\) by
  antisymmetry), differing by the constant \(-1\). The base gradient vanishes either way, so your
  conclusion (\(c_1\) fixed, ST8 fires, and now C6's special half) is unaffected. Recorded as an
  observation on the review's own verification text, in the spirit of your r2 self-corrections.
  (ii) *GK-11 zeroing set:* reading your re-test scripts (`scratch/gk330/gk_gk11c.py`), the
  block-diagonal test zeroes \(\{g_{01},g_{02},g_{03},g_{12},g_{13}\}\), which includes two
  base-base components (\(g_{02},g_{03}\) in your 0-based naming) in addition to the three
  normal-base cross-components. I record your **verbal** corrected form (block-diagonal in the
  slice/normal split) in Part 3, whose definitional content is the vanishing of the normal-base
  cross-components; whether the cross-component set alone is minimal I do **not** verify this round
  (dispatch: corroboration only, not re-derived). Flagged only so any ledger record carries the
  verbal form rather than the zeroing set.