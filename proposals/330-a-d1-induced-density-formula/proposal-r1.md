# Proposal 330-a-d1-induced-density-formula, round 1

**Package:** 330 · **Round:** 1 · **Problem:** A (`ass:dictionary`, the matrix-to-modular map) ·
**Route:** (b), sub-problem 1, the (D-1)/(D-2) density distinction · **Edge:** 328 avenue 1
(frontier `next_A1_lead`, rank 2) · **Date:** 2026-12-30 · **Base:** `2de51a3` (HEAD; no agent commits).

---

## Result

**One sentence.** From the corpus's own recorded first-order data I resolve the (D-1)/(D-2)
conflation that package 328 exposed as the load-bearing defect: the two "induced densities" are the
induced densities of the **two faces of one recorded relabelling flow** \(T_\epsilon(y)=y+\epsilon\,\theta_0 b(y)\)
— the slice face is the flow **preimage** \(T_\epsilon^{-1}(\Pi)\), the region face is the flow
**image Jacobian** \(\det(DT_\epsilon)\) — and under the corpus's only recorded ambient structure I
derive a formula for (D-1) whose first-order coefficient is **exactly zero**, in structural contrast
to (D-2)'s first-order coefficient \(\tfrac12\theta_0 F\).

Concretely, three results:

- **Result A (conditional on reading (S)).** Reading (S) — *the induced density of the
  graph-restricted one-particle space is the density induced by the recorded ambient Euclidean /
  Lebesgue structure* — is the only ambient-density candidate the corpus records (the symplectic form
  carries no density; the relabelling flow moves the region, not the slice). Under (S) the
  graph-restriction pairing is the ambient Lebesgue integral over the graph, forcing
  \(w_\epsilon=\sqrt{1+|\nabla\eta|^2}\) with \(\eta\) the slice height; substituting the corpus
  height record \(\eta=-\epsilon(\theta_0 b)_2+O(\epsilon^2)\) gives
  \[
    w_\epsilon \;=\; 1+\frac{\epsilon^2}{2}\,\bigl|\nabla(\theta_0 b)_2\bigr|^2\Big|_\Pi+O(\epsilon^3).
  \]
  The first-order coefficient is **exactly \(0\)**; the leading non-trivial coefficient is
  **profile-gradient-determined, not curvature-determined**. This upgrades package 328's row 11 from
  *provenance-conditional* (325's formula taken as input) to a **conditional derivation from the
  corpus's own height record**. It does **not** discharge the (L-1) absence: reading (S) is not a
  corpus sentence, so the corpus still records no unconditional (D-1) formula.

- **Result B (established).** (D-2) \(=1+\epsilon\cdot\tfrac12\theta_0 F+O(\epsilon^2)\) (forward
  convention; the pullback convention gives \(-\tfrac12\theta_0 F\)). The corpus identity
  \(\operatorname{div}(\theta_0 b)=\tfrac12\theta_0 F,\ F=dA\) (appH L3657) is re-derived
  symbolically for a general constant antisymmetric \(\theta_0\), together with its orbit invariance
  \(\operatorname{div}(\theta_0\partial\lambda)=0\).

- **Result C (established).** The first-order coefficients \(0\) (D-1) and \(\tfrac12\theta_0 F\)
  (D-2) differ **structurally**: (D-1) is quadratic in the graph gradient and sees only the
  \((2)\)-component of \(\theta_0 b\); (D-2) is linear in the flow divergence and sees the full
  antisymmetric contraction. They agree at first order **only when \(\theta_0 F=0\)**. Moreover
  (D-1)'s \(O(\epsilon^2)\) coefficient is **orbit-dependent** while (D-2)'s first-order coefficient
  is **orbit-invariant and curvature-determined**. The 327 conditional sub-lemma anchors its
  density factor \(W\) to *both* appH L3596-3597 (the (D-1) record) and appH L3657-3659 (the (D-2)
  record); those are two distinct objects, and the sub-lemma conflates them.

**Consequence for the 327 sub-lemma (conditional on 327's model + reading (S)).** The
restriction-map density factor is \(\sqrt{w}=1+\tfrac{\epsilon^2}{4}|\nabla(\theta_0 b)_2|^2+O(\epsilon^3)\),
so \(W=\tfrac{d}{d\epsilon}\big|_0\sqrt{w}=0\) at first order; the cut-side factor
\([C_0,\Xi]+\{W,C_0\}\) reduces to \([C_0,\Xi]\) and the symmetry clause about \(W\) is **vacuous at
first order** under (S). The headline cancellation (which rests only on \(W\) being *shared*, per 328's
F7 narrowing) is unaffected. The non-trivial first-order structure sits in the state-side change
\(dC^{\mathrm{state}}/d\epsilon|_0\) (327 row 17, the named missing step) and the cut dressing \(\Xi\).
Under a (D-2) reading \(W=\pm\tfrac14\theta_0 F\) (non-trivial). The corpus does not record which
reading the sub-lemma consumes.

**No closure.** Nothing here derives `ass:dictionary`, meets the Problem A item of
Section~\ref{sec:ch17-done}, or changes any status, priority or completion label. Problem A remains
`Status: OPEN`, `Priority: CRITICAL PATH for the matrix-derived label`, `Completion: PROGRAMME
CONDITIONAL`. Spacetime and the metric remain emergent; the Euclidean structure used is the recorded
section convention \(h=\delta\) (appH L2243, L2576), an input, not derived geometry.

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
  from review-r3 (328) L100: *"Derive a formula for (D-1) and/or its relation to (D-2) — first: the
  conflation is the load-bearing defect this package exposed; resolving it either supplies the missing
  data or shows the clause is vacuous-at-order. Positive-aimed, correctly scoped."* Anchors the
  sources give: (D-1) at appH L3593-3597, (D-2) at appH L3653-3659 with the div identity at L3657.
  Ledger L10126-10127 records the (D-1)/(D-2) first-order distinction as *"a LEAD for future work,
  not a result."*
- **Why this edge is the top dispatchable positive-aimed derivation-grade option.** It is the most
  recent granting review's (328 r3) rank-1-of-four with the success criterion *"supplies the missing
  data"*; the frontier explicitly queues it under the derivation-first qualification
  (`derivation_first_qualification_post328_329slug`, frontier L184: *"328 avenue 1 (the
  (D-1)/(D-2) formula) — queued on the branch the review names first, with the vacuity branch
  recorded"*); it is **not** stalled or rejected (the only STALLED records in the ledger tail are 307
  at L9784 and 322 at L9946, neither on this route); it is dispatchable (no author gate, not blocked,
  not structural). Fresh chain-4 queue alternatives are weaker: next_2/next_3 are attempted with named
  residuals, next_4 is a rule-3 closeness restriction, next_6 is all-orders scope, next_7 is a bounded
  sub-lemma, next_8 is demoted, next_5 is blocked. The SME scout
  (`reports/sme-local-gpu-20261229-0149.md`) targets omega-eps growth-chain objects and does not touch
  this edge.
- **Dependencies.** appH L10040-10042 (live-verified): the matrix-derived route through
  `ass:Sent-density` depends on Problem A, so Problem A gates G-derived. ch17 L688-693: derivations
  invoking `ass:dictionary` (B/F) are DERIVED only after Problem A.
- **Critical-path set re-derived from live ch17 L720-752:** A (L721), B (L724), C (L728), D1 (L732),
  E (L738), F (L740), G-derived (L743), N (L747). Matches the standing scope. H, I, J remain optional.
- **DERIVED or PROGRAMME-CONDITIONAL:** **PROGRAMME-CONDITIONAL.** No label change; nothing closes.

---

## Source reading

**Digest + targeted reads** (no full scan claimed). `scratch/digest.md` reports `DIGEST CURRENT`,
`dirty-chapters: no`, head `2de51a3`, appH sha16 `360180a3619eddab` (1,820,239 B, 10,981 CR, 0 bare
LF, 10,982 CRLF lines), ch17 sha16 `d21372c7cf796f`. Live pins re-verified this round by byte scan
(verify pack block P/L): appH L15-24 (ledger label), L3563-3634 (constant-block restriction lift:
slice L3568-3571, cut L3577-3587, momenta/(D-1) L3589-3597, state L3598-3604, centre L3605-3615,
closer L3633-3634), L3636-3700 (orbit covariance: (D-2) L3653-3659 with div identity L3657, centre
L3662-3668, closer L3699-3700), L3702-3732 (Missing step), L3734-3735 (supply verdicts), L2649-2651
(Darboux lift/symbol), L2283-2292 (Moyal remainder), L2900-2914 (constant-block symplectic form
L2905, \(\Xi\) L2902, first-order covariance L2909-2912), L124-134 (trace record L126-133), L2241-2245
and L2574-2578 (Euclidean section \(h=\delta\), \(w=\delta\)), L10038-10043 (Problem A dependency for
`ass:Sent-density`), ch17 L710-752, ledger L10065-10153 (328 record; (D-1)/(D-2) lead L10126-10127;
Problem A unchanged L10145-10147), frontier L174-190 and L6024, 328 review-r3 L95-105, 328
proposal-r3, 327 proposal-r4 claim rows and sub-lemma, 325 proposal-r2 and verify pack.

**Discrepancy flagged (stale task pointers).** The dispatch task cites "Missing step around
L3516-3546" and "route-(b) region around L3556-3745"; those are pre-325/326 line numbers. The **live**
file has the Missing step at **L3702-3732** and the route-(b) region at **L3557-3700**. All citations
below use the live LF line numbers.

**LF-citation convention.** appH is CRLF with 0 bare LF, so LF line number = index in a `b"\n"` split
+ 1 = CRLF line number. `reports/ledger.md` carries **4 bare CR bytes** (verify pack L1); its LF line
numbers are cited (index in a `b"\n"` split + 1), never `splitlines()` (which shifts by +4 after LF
line 2522).

---

## Research and reasoning

### Part 1 — the two density objects and the conflation

The corpus records two distinct "induced density" statements, at different locations, with different
data:

- **(D-1)** appH L3593-3597: *"the lifted canonical commutators equal the constant-block ones on the
  graph-evaluated data up to that tilt and the induced density, and the one-particle space of the
  lifted algebra is the graph restriction of the constant-block one-particle space with the induced
  density."* The corpus records **no formula** for this density — the (L-1) absence (re-scanned this
  round, verify pack P19: no `sqrt`/`det`/`induced density is` token in L3557-3700).
- **(D-2)** appH L3653-3659: *"the Jacobian density of the relabelling at first order is
  orbit-invariant, \(\operatorname{div}(\theta_0\partial\lambda)=0\) … and canonical:
  \[\operatorname{div}(\theta_0 b)=\tfrac12\,\theta_0 F,\qquad F=dA,\] so the first-order Jacobian of
  the relabelling is determined by the background curvature alone."* This is a **formula**.

The 327 conditional sub-lemma writes its density factor as \(W\) and anchors it to both records
(327 proposal-r4 L556-557 calls \(W\) "the symmetric induced density of the graph restriction", which
is the (D-1) wording, while the only corpus *formula* for a first-order density is (D-2) at L3657).
Package 328 exposed this as a conflation and recorded the distinction as a LEAD, not a result
(ledger L10126-10127). This package resolves it.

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

Consequences (verify S2-S5):
- **Height re-derived.** The zero set of \(y_2+\epsilon\zeta_2\) is a graph of height
  \(\eta=-\epsilon\zeta_2|_\Pi+\epsilon^2\,\zeta_2|_\Pi\,\partial_2\zeta_2|_\Pi+O(\epsilon^3)\)
  (implicit-function iteration; the corpus records the first-order height \(-\epsilon(\theta_0 b)_2\)
  at L3569-3570; the \(O(\epsilon^2)\) correction is derived here, verify S3, residual \(O(\epsilon^3)\),
  ratio \(\approx 8\)).
- **Opposite normal directions.** The flow image \(T_\epsilon(y_\parallel,0)=(y_\parallel+\epsilon\zeta_\parallel,\
  \epsilon\zeta_2)\) is a graph of height \(+\epsilon\zeta_2\) over the shifted base, while the slice
  sits at \(-\epsilon\zeta_2\): the two recorded motions move the slice in **opposite** normal
  directions at first order (verify S4). This is the slice-level content of the lifted-vs-prepared
  tension (the prepared state is *not* constructed; appH L3603-3604).
- **The flow carries the dressed slice back to \(\Pi\).** The second component of
  \(T_\epsilon(y_\parallel,\eta(y_\parallel))\) is \(\eta+\epsilon\zeta_2(y_\parallel,\eta)=O(\epsilon^2)\)
  (verify S5, residual \(\sim 10^{-18}\)): consistent with \(T_\epsilon^{-1}(\Pi)=\) slice.

### Part 3 — Result A: the (D-1) formula under reading (S) (conditional)

**Reading (S).** *The induced density of the graph-restricted one-particle space is the density
induced by the recorded ambient Euclidean / Lebesgue structure.* This is the **only** ambient-density
candidate the corpus records: the constant-block pairing uses the symplectic form
\(\sigma((f_1,g_1),(f_2,g_2))=\langle f_1,g_2\rangle-\langle g_1,f_2\rangle\) (L2905), which carries
**no** density; the trace pairing is an integral against the flat measure,
\(\operatorname{Tr}W_\Theta(f)W_\Theta(g)=(2\pi)^{-2}|\operatorname{Pf}\Theta|^{-1}\!\int fg\)
(L126-133); the Weyl identification is an isometry up to that constant (L3589-3591); the section is
Euclidean, \(h=\delta\), \(w=\delta\) (L2243, L2576); and integration by parts is against "the flat
density" (L3671). No curved or weighted ambient density is recorded. **Reading (S) is therefore not an
arbitrary choice but the unique recorded candidate — yet it is still a reading, not a corpus sentence,
so Result A stays conditional.**

**Derivation.** With \(\iota:\Pi\to\mathbb R^4\), \(\iota(y_\parallel)=(y_\parallel,\eta(y_\parallel))\),
\(D\iota=[\,I_3;\,(\nabla\eta)^{\mathsf T}\,]\) (\(4\times 3\)), so
\(D\iota^{\mathsf T}D\iota=I_3+\nabla\eta\,\nabla\eta^{\mathsf T}\) and by the matrix determinant lemma
\(\det=1+|\nabla\eta|^2\) (verify D1, symbolic, \(n=3\)). The ambient-Lebesgue-induced volume density
is \(w=\sqrt{1+|\nabla\eta|^2}\); the surface-measure identity
\(\int_{\mathrm{graph}}F\,dS=\int_\Pi F(\iota)\sqrt{1+|\nabla\eta|^2}\,dy_\parallel\) is verified
against an independent triangulated-mesh computation (verify D2, rel.\ err.\ \(\sim 2.5\times10^{-6}\)).
Substituting the corpus height \(\eta=-\epsilon\zeta_2+O(\epsilon^2)\):
\(\nabla\eta=-\epsilon\nabla\zeta_2|_\Pi+O(\epsilon^2)\), \(|\nabla\eta|^2=\epsilon^2|\nabla\zeta_2|^2|_\Pi+O(\epsilon^3)\), hence
\[
  \boxed{\;w_\epsilon=1+\frac{\epsilon^2}{2}\,\bigl|\nabla(\theta_0 b)_2\bigr|^2\Big|_\Pi+O(\epsilon^3).\;}
\]
First-order coefficient **exactly \(0\)** (verify D3a: \((w-1)/\epsilon\to 0\) linearly, ratio \(2\));
leading non-trivial coefficient \(\tfrac12|\nabla(\theta_0 b)_2|^2|_\Pi\), **profile-gradient-
determined, not curvature-determined** (verify D3b: residual \(O(\epsilon^2)\), ratio \(4\)). Control:
constant profile gives \(w\equiv 1\) exactly (verify D4).

### Part 4 — Result B/C: (D-2) and the contrast (established)

**(D-2).** Forward Jacobian: \(\det(DT_\epsilon)=\det(I+\epsilon\nabla\zeta)=1+\epsilon\,\mathrm{tr}(\nabla\zeta)+O(\epsilon^2)=1+\epsilon\,\mathrm{div}(\zeta)+O(\epsilon^2)\)
(verify J4), and \(\mathrm{div}(\zeta)=\mathrm{div}(\theta_0 b)=\tfrac12\theta_0 F\) (verify J1, J5;
orbit invariance J3). So (D-2) \(=1+\epsilon\cdot\tfrac12\theta_0 F+O(\epsilon^2)\); the pullback
convention gives \(1-\epsilon\cdot\tfrac12\theta_0 F+O(\epsilon^2)\).

**Contrast (verify C1-C4).**

| | (D-1) under (S) | (D-2) |
|---|---|---|
| first-order coeff | \(0\) | \(\tfrac12\theta_0 F\) |
| structure | quadratic in graph gradient; sees only \((2)\)-component | linear in flow divergence; full antisymmetric contraction |
| \(O(\epsilon^2)\) coeff | \(\tfrac12\|\nabla(\theta_0 b)_2\|^2\), **orbit-dependent** | (different object) |
| orbit covariance | first-order coeff trivially invariant; \(O(\epsilon^2)\) coeff **not** | first-order coeff **orbit-invariant**, curvature-determined |
| agree at first order | \(\iff \theta_0 F=0\) | \(\iff \theta_0 F=0\) |

The two control profiles in verify C2 separate the coefficients: one with \(|\nabla\zeta_2|=0\) but
\(\theta_0 F\neq 0\), one with \(\theta_0 F=0\) but \(|\nabla\zeta_2|\neq 0\). Under the orbit shift
\(G\mapsto G+\lambda\) (\(b\mapsto b-\partial\lambda\)): \(\mathrm{div}(\theta_0\partial\lambda)=0\)
so (D-2)'s first-order coefficient is invariant (and \(F=dA\) is unchanged, L2651), while
\(|\nabla(\theta_0(b-\partial\lambda))_2|^2\neq|\nabla(\theta_0 b)_2|^2\) in general, so (D-1)'s
leading non-trivial coefficient is orbit-dependent (verify C3).

**Resolution of the conflation.** (D-1) and (D-2) are the induced densities of the **two faces of one
recorded flow** \(T_\epsilon\): the slice face is the preimage \(T_\epsilon^{-1}(\Pi)\) (density
\(w=\sqrt{1+|\nabla\eta|^2}\), first-order coefficient \(0\)), the region face is the image Jacobian
\(\det(DT_\epsilon)=1+\epsilon\,\mathrm{div}(\zeta)\) (first-order coefficient \(\tfrac12\theta_0 F\)).
They are **not** the same object; the 327 sub-lemma's \(W\), anchored to both records, conflates them.

### Part 5 — consequence for the 327 sub-lemma (conditional on 327's model + (S))

327's model: lifted restriction map \(P_e=M_eO_e\) with \(M_e=1+\epsilon W\) (density factor, symmetric
\(W\)) and \(O_e=e^{\epsilon\Xi}\) (cut dressing, antisymmetric \(\Xi\)); first-order split of the
restricted covariance \(dC^{\mathrm{state}}/d\epsilon|_0+\{W,C_0\}+[C_0,\Xi]\) (re-derived numerically
in verify M2). The density factor from the pairing is \(M_e=\sqrt{w}\) (the pairing-preserving rescaling
of 325's E2c-type identity).

- **Under (S):** \(\sqrt{w}=1+\tfrac{\epsilon^2}{4}|\nabla\zeta_2|^2+O(\epsilon^3)\), so
  \(W=\tfrac{d}{d\epsilon}\big|_0\sqrt{w}=0\). The first-order cut-side density term \(\{W,C_0\}\)
  vanishes; the symmetry clause about \(W\) is **vacuous at first order** (328's vacuity branch, now
  derived under an explicit reading). The headline cancellation (resting only on \(W\) *shared*) is
  unaffected.
- **Under a (D-2) reading:** \(W=\pm\tfrac14\theta_0 F\) (verify M3), non-trivial, real (328's
  conditional reality chain, on Euclidean conventions), a multiplication operator (hence symmetric).
- **Teeth (verify M4):** if (D-1) is mistakenly taken to be the relabelling Jacobian, the first-order
  density factor is \(\tfrac14\theta_0 F\neq 0\), adding \(\{\tfrac14\theta_0 F\cdot I,\,C_0\}\neq 0\)
  to the first-order factor — the conflation is detectable and changes the result.

**Scope limit.** This consequence is conditional on 327's *model* (a modelling choice; the corpus does
not write the density factor into the restricted covariance) **and** on reading (S). It does not touch
the state-side missing step (327 row 17: \(dC^{\mathrm{prep}}/d\epsilon|_0\) unresolved), the tilt of
the momenta (which 327's model does not separate), or the (L-1)/(L-2) absences.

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
| 5 | (D-2) \(=1+\epsilon\cdot\tfrac12\theta_0 F+O(\epsilon^2)\) | **established** (det expansion J4 + div identity) |
| 6 | Reading (S): induced density = ambient-Euclidean-induced | **input** (unique recorded candidate; not a corpus sentence) |
| 7 | (D-1) \(=\sqrt{1+\|\nabla\eta\|^2}\) under (S) | **conditional** (derivation from corpus height + (S)) |
| 8 | (D-1) \(=1+\tfrac{\epsilon^2}{2}\|\nabla(\theta_0 b)_2\|^2+O(\epsilon^3)\), first-order coeff \(0\) | **conditional** (follows from 7) |
| 9 | First-order coefficients \(0\) vs \(\tfrac12\theta_0 F\) differ structurally | **established** |
| 10 | (D-1) \(O(\epsilon^2)\) coeff orbit-dependent; (D-2) first-order coeff orbit-invariant | **established** |
| 11 | The two densities are the induced densities of the two faces of one flow | **established** (flow identity + 5 + 8) |
| 12 | 327 sub-lemma: \(W=0\) at first order under (S); symmetry clause vacuous at first order | **conditional** (on 327's model + (S)) |
| 13 | Under (D-2) reading \(W=\pm\tfrac14\theta_0 F\) | **conditional** |
| 14 | (L-1): no corpus formula for (D-1) | **established** (corpus absence, re-scanned P19) |
| 15 | (L-2): no real graph basis | **unresolved** (standing absence, not addressed) |
| 16 | Named missing step \(dC^{\mathrm{prep}}/d\epsilon|_0\) | **unresolved** |
| 17 | No closure of Problem A; no label change | **established** |

---

## Proposed changes

**Default this round: NO manuscript payload.** The derivation is presented in this proposal for
gatekeeper assessment. Rationale: the headline result (Result A) is conditional on reading (S), an
interpretive reading that is *not* a corpus sentence, and it sits in the route-(b)/Missing-step scope
neighborhood (appH L3557-3732); integrating a conditional paragraph there now risks being read as
introducing a new interpretation into a scope-sensitive region without author sign-off. The standing
caveat (appH L3719-3721) — the two sub-problems "do not meet the item by themselves" — is untouched.

**Optional DRAFT (for the gatekeeper's convenience only; NOT proposed for integration this round).**
If the gatekeeper, after re-derivation, judges a clearly-scoped conditional paragraph warranted, it may
be drafted in a later round. The anchor is recorded for that purpose: the unique 432-byte block spanning
appH **L3694-L3702** (from "are at first order in the background gradient for smooth \(b\) in the"
through "\paragraph{Missing step.}"), sha256-16 `3fcf1239a6d3089f`, **1 occurrence** (the bare
`\paragraph{Missing step.}` occurs 9×, so it is not a valid anchor alone). Any such payload must (i) be
scoped as conditional on reading (S), (ii) change no definition, assumption, scope statement or status
passage, and (iii) close with the standing status sentence. It would **not** by itself trigger protocol
3(c) (it changes no definition/assumption/scope/status), but the gatekeeper should still read the
surrounding route-(b) region. Assumption wordings (e.g. `ass:bdy-EE`) are off limits without an author
decision and are not touched.

```latex
% DRAFT - OPTIONAL - not for integration until a gatekeeper ACCEPT and author sign-off.
% Conditional on reading (S): the induced density is the one induced by the recorded
% ambient Euclidean/Lebesgue structure (the only recorded candidate; appH L2905, L126-133,
% L2243, L2576, L3671). Anchored after the orbit-covariance closer, before the Missing step.
\paragraph{The two induced-density records are distinct objects.}
The induced density of the graph-restricted one-particle space recorded above
(graph restriction with the induced density) and the first-order Jacobian density of the
relabelling recorded in the orbit-covariance paragraph
(\(\operatorname{div}(\theta_0 b)=\tfrac12\theta_0 F\)) are the induced densities of the two
faces of the same relabelling flow \(T_\epsilon(y)=y+\epsilon\,\theta_0 b(y)\): the slice face
is the flow preimage \(T_\epsilon^{-1}(\Pi)\), the region face is the flow image Jacobian
\(\det(DT_\epsilon)\). Under the recorded ambient Euclidean structure the graph-restriction
density is \(w_\epsilon=\sqrt{1+|\nabla\eta|^2}\) with \(\eta\) the slice height, hence
\(w_\epsilon=1+\tfrac{\epsilon^2}{2}|\nabla(\theta_0 b)_2|^2+O(\epsilon^3)\), whose first-order
coefficient vanishes; this differs structurally from the relabelling Jacobian, whose first-order
coefficient is \(\tfrac12\theta_0 F\). The two agree at first order only when \(\theta_0 F=0\).
This is a conditional clarification of the density records; it derives
Assumption~\ref{ass:dictionary} not at all. Problem~A remains OPEN; its completion remains
PROGRAMME CONDITIONAL.
```

**Stale passages elsewhere:** none. No existing equation or sentence is removed or replaced.

---

## Verification scripts

**Pack:** `proposals/330-a-d1-induced-density-formula/verify_330_r1.py` (this folder). Blocks:
P (corpus pins + (D-1)-formula absence re-scan), S (slice/flow duality), D (induced-density formula),
J ((D-2) re-derivation), C (contrast), M (327-model consequence), L (LF-citation convention).

**Reproduction pack (exact re-run commands and expected invariant outputs):**

```
cd C:/Users/redgi/Projects/namcg-lab@gpu
python -I proposals/330-a-d1-induced-density-formula/verify_330_r1.py
python -I proposals/330-a-d1-induced-density-formula/verify_330_r1.py --selftest
```

Expected invariant outputs (captured in `output_verify_330_r1.txt` and
`output_selftest_330_r1.txt` in this folder):

- **Main run:** `--- summary: 45 checks, 0 failures ---`, exit 0. Key invariants:
  - `P19`: no explicit (D-1) formula token in appH L3557-3700 (`hits=[]`) — the (L-1) absence.
  - `S1`: `(T_eps(y))_2 - sigma^2(y) = 0` identically.
  - `S3`: height 2-term expansion residual \(O(\epsilon^3)\), ratios \(\approx[7.85,7.92,7.96]\).
  - `S4`: slice height and flow-image height opposite signs.
  - `D1`: \(\det(I+\nabla\eta\nabla\eta^{\mathsf T})=1+|\nabla\eta|^2\) (\(n=3\)).
  - `D2`: surface-measure identity mesh vs formula, rel err \(\approx 2.5\times10^{-6}\).
  - `D3a`: (D-1) first-order coefficient \(0\); \((w-1)/\epsilon\) ratios \(\approx[2.0,2.0,2.0]\).
  - `D3b`: (D-1) second-order coefficient \(\tfrac12|\nabla\zeta_2|^2=1.2200\); residual ratios \(\approx[3.99,4.0,4.0]\).
  - `J1`: \(\operatorname{div}(\theta_0 A)-\tfrac12\theta_0^{\mu\nu}F_{\mu\nu}=0\) (general constant antisymmetric \(\theta_0\)).
  - `J3`: \(\operatorname{div}(\theta_0\,d\lambda)=0\).
  - `C1`: (D-1) first coeff \(0.0\) vs (D-2) first coeff \(0.440000\).
  - `M2`: \(W=0\Rightarrow dC_{\mathrm{lift}}/d\epsilon|_0=C_1+[C_0,\Xi]\).
  - `M4`: conflation adds \(\{0.1750\,I,C_0\}\neq 0\), \(\|\delta\|\approx 4.22\).
- **Selftest:** all five injected perturbations FIRE; `--- selftest: ALL PERTURBATIONS FIRED ---`,
  `0 missed perturbations`, exit 0. (ST1 height-sign flip; ST2 spurious first-order density term;
  ST3 symmetric \(\theta_0\); ST4 drop the \(O(\epsilon^2)\) height term; ST5 no conflation.)

**Tooling note:** the pack uses `sympy` 1.14.0 and `numpy` 2.4.6 (run with `-I` per the environment
rule). Symbolic output is a check, not a proof; the reasoning is in "Research and reasoning" above.
No manuscript payload is spliced this round, so no `payload_kit`/compile-certificate step applies;
the anchor for any future payload is recorded in "Proposed changes".

---

## Decisions Taken

1. **Edge choice.** 328 avenue 1 (frontier `next_A1_lead`, rank 2) — *"Derive a formula for (D-1)
   and/or its relation to (D-2)."* Chosen because it is the top dispatchable positive-aimed
   derivation-grade Problem A edge: the most recent granting review's rank-1-of-four with the success
   criterion "supplies the missing data", explicitly queued under the derivation-first qualification,
   not stalled/rejected/bounded, dispatchable (no author gate). Rejected alternatives: fresh chain-4
   queue items are attempted-with-residuals or rule-restricted; the SME scout targets do not touch this
   object. The dispatch task pre-cleared this choice.
2. **Reading (S) adopted as the working conditional.** Reading (S) (induced density = ambient-
   Euclidean-induced) is adopted as the *explicit conditional* under which Result A is stated, because
   it is the unique ambient-density candidate the corpus records. Rejected alternatives: positing a
   density without the ambient-structure justification (rejected — the corpus records only flat/Euclidean
   pairings); treating (D-1) as the relabelling Jacobian (rejected — that is the conflation this package
   resolves, and verify M4 shows it changes the result). Reading (S) is classified as **input**, not
   established, and Result A stays **conditional**.
3. **Scope: first order in the background gradient.** The derivation is stated at first order in the
   background gradient (the corpus regime, appH L3693-3695), with the \(O(\epsilon^2)\) height
   correction derived explicitly. Rejected: claiming all-orders results (not supported).
4. **No payload this round.** Default is no manuscript edit; the derivation is presented for
   gatekeeper assessment. A clearly-marked optional DRAFT is recorded with its anchor for a possible
   later round. Rejected: integrating a conditional paragraph into the scope-sensitive route-(b) region
   without gatekeeper/author sign-off.
5. **Label-space geometry kept emergent.** The Euclidean structure used is the recorded section
   convention \(h=\delta\) (an input); no fundamental metric is introduced. Spacetime remains emergent.

---

## Milestone assessment

**Routine — no milestone trigger claimed.** This package resolves a conflation and supplies a
conditional formula plus a structural contrast; it derives no critical-path step, meets no ch17 item,
and changes no label. It does not trigger MILESTONE.md triggers 1-5. Whether any milestone applies is
the gatekeeper's decision, not mine; I claim none.

---

## Status-label recommendation

**No label change.** Problem A remains `Status: OPEN`, `Priority: CRITICAL PATH for the matrix-derived
label`, `Completion: PROGRAMME CONDITIONAL` (appH L15-17). The critical-path set re-derived from live
ch17 L720-752 is A, B, C, D1, E, F, G-derived, N (unchanged). This package supplies derivation-grade
*clarification* of a named missing component but does not derive `ass:dictionary` or meet the Problem A
item, so no status/priority/completion label is proposed. (If the gatekeeper judges the (D-1)/(D-2)
resolution merits a ledger note, that is a bookkeeping matter for the author/integrator, not a label
change.)

---

## Author decision needed

**None.** Reading (S) is recorded as an explicit conditional (input), not imposed as a core change; no
definition, assumption, scope statement or status passage is altered; no author-gated core territory is
touched. The optional payload (if ever pursued) is flagged for gatekeeper, not author, decision, and
changes no assumption wording.

---

## Remaining open step

To close the original Problem A target, one would still need, in addition to everything below this
package leaves open:
1. **The reading question.** Establish from the matrix theory (not a reading) which ambient density, if
   any, the graph-restriction pairing consumes — i.e. replace reading (S) with a derivation, or show the
   clause is density-free.
2. **(L-1).** A corpus (or matrix-derived) formula for the one-particle induced density of the
   graph-restricted space, unconditional on (S).
3. **(L-2).** A real graph basis (or the weaker real structure) from the commuting spectral data.
4. **The named missing step.** \(dC^{\mathrm{prep}}/d\epsilon|_0\) (327 row 17) — the state-side
   identification, which is where the non-trivial first-order structure actually sits once the density
   clause is resolved.
5. **Routes (a)/(b) in full.** A derivation of `ass:dictionary` from the matrix model (route (a)) or a
   re-derivation of the critical-path chains without it (route (b)), per ch17 L721-723.

This package addresses the density-object conflation only; items 1-5 remain open.

---

## Special instructions for the gatekeeper

- **Scope limits.** This is a conditional clarification at first order in the background gradient, in
  the Darboux class, on the Euclidean section. It is **not** a derivation of `ass:dictionary`, **not** a
  closure of Problem A or any critical-path target, and **not** a change to any definition, assumption,
  scope statement or status passage.
- **Must NOT be asserted.** Do not assert that (D-1) has a corpus formula (the (L-1) absence stands);
  do not assert reading (S) is a corpus record (it is an input); do not assert the 327 sub-lemma is
  closed (its state-side missing step is untouched); do not assert any label change.
- **Re-check items.** (1) Re-derive the slice/flow duality \((T_\epsilon)_2=\sigma^2\) and the
  preimage identity from appH L3568-3571 and L3586. (2) Re-derive \(\operatorname{div}(\theta_0 b)=\tfrac12\theta_0 F\)
  and confirm the symmetric-\(\theta_0\) failure (verify J2). (3) Re-derive \(w=\sqrt{1+|\nabla\eta|^2}\)
  and the expansion \(1+\tfrac{\epsilon^2}{2}|\nabla(\theta_0 b)_2|^2+O(\epsilon^3)\); confirm the
  first-order coefficient is exactly \(0\). (4) Confirm the orbit-dependence of (D-1)'s \(O(\epsilon^2)\)
  coefficient vs the orbit-invariance of (D-2)'s first-order coefficient. (5) Re-run the verify pack and
  selftest; confirm 45/0 and all-five-fired. (6) Confirm no files outside `proposals/330-a-d1-induced-
  density-formula/` were changed.
- **Honesty.** Package 328's outcome was an explicitly bounded corpus-absence claim ("not a proof of
  non-derivability"); this package does not overstate it. The formula for (D-1) is conditional on
  reading (S); the vacuity-at-first-order conclusion is conditional on 327's model + (S). Negative/
  conditional aspects are reported as such.