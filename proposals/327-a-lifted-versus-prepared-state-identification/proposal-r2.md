# Proposal 327-a-lifted-versus-prepared-state-identification, round 2

Round 2 of the package. Addresses `review-r1.md` (sha256 `6e4f5f130614fda8…` /
36,944 B) finding by finding: **F1, F2 (majors), F3, F4, F5, F6, F7, F8
(minors), F9, F10 (trivial)**. Verdict requested on the corrections; the
disposition chosen is **(b) record by slug, no manuscript edit**.

---

## Result

**Two corrections and one decision. No new derivation of the missing step.**
The named missing object `dC^prep/dε|_0` is still not computed, `ω_prep` is
still not constructed, and sub-problem 1's STATE clause is still **OPEN**.

**(1) F1 closed — the lifted side is now stated in full, and the round-1
formula is re-classified as an instance.** The first-order change of the
Gaussian kernel about `X` obeys the resolvent (Neumann) law

```
  Q_0 = (M_0)^{-1},  M_0 = D_X + g,  V = delta D_X + delta g,
  d/deps (M_0 + eps V)^{-1} |_{eps=0}  =  -Q_0 V Q_0          (exact)
```

with **no commuting hypothesis**. The corpus's own first-order kernel change
at `appH` L2588–2597 has exactly this shape, `delta Q = -Q_x delta P Q_x`,
with `delta P` the first-order change of the operator `mathsf D_x + g` whose
inverse is `Q_x`; the corpus itself sets `delta P = eps[N_chi,
mathsf D_x + xi^{-1} mathsf G_x^* mathsf G_x]` "for the gauge term about
`X`". Round 1's `-Q_0 (delta D_X) Q_0` differentiates only `D_X` and holds
`g` fixed; it is the `delta g = 0`, `N_chi = 0` instance and is therefore an
**extra assumption**, not an established identity. It is also not the shape
the corpus records in any instance. Verified in the pack: residual exactly 0
for non-commuting `D`, `g`, `delta D`, `delta g` (**B1**); the round-1 bare
formula leaves residual exactly `-Q_0 (delta g) Q_0 != 0` (**B2**, teeth);
the `O(eps^2)` truncation coefficient is `-V Q_0 V Q_0 != 0` (**B3**, teeth);
the conjugation identity `-Q[N,M]Q = [N,Q]` that lets the corpus rotation
piece fit the resolvent form holds with `[N,M] != 0` (**B4**, teeth).

**(2) F2 closed — RESEARCHER-DECISION resolved as READING A (the induced
density is cut-side), and established rather than asserted.** Model the
lifted restriction map as `P_e = M_e O_e` with `O_e = e^{eps Xi}` the cut
dressing and `M_e = 1 + eps W` the induced-density weight of the graph
restriction. Then, exactly,

```
  d/deps|_0 [ P_e^T C_e P_e ]  =  dC^state/deps|_0  +  [C_0, Xi]  +  {W, C_0},
```

where `dC^state/deps|_0` is the state's own covariance change at the cut held
fixed. Both cut-side terms depend on `(Xi, W, C_0)` **only**, never on the
state's own change, so they are shared by any two states on the same lifted
algebra with the same `C_0` and cancel. Verified symbolically (**D1**), by
finite difference to `1.36e-08` (**D7**), with both cut terms symmetric as a
covariance change must be (**D2**), and with `W = 0` recovering **exactly**
the integrated corpus split at `appH` L2911 (**D4**) — a conservative
extension of the corpus record, not a replacement. Teeth: `{W,C_0} != 0`
(**D3**); a *state-dependent* density leaves residual `-{delta W, C_0} != 0`
(**D6**), i.e. Reading B would break the cancellation; omitting the density
altogether leaves residual `1.80` against `1.36e-08` (**D7**). Consequently
**(H3) must be extended** to "the same cut dressing with generator `Xi` **and
the same relabelling Jacobian density**".

The state-independence of `W` is **corpus-anchored, not chosen**: `appH`
L3596–3597 makes the induced density part of *the one-particle space of the
lifted algebra*, and `appH` L3657–3659 records `div(theta_0 b) = (1/2)
theta_0 F`, `F = dA`, "so the first-order Jacobian of the relabelling is
determined by the background curvature alone". Both states are states on the
**same** lifted cut algebra, so they share its one-particle space and hence
share `W`. Reading B (density state-side) would require `W` to depend on the
state, which contradicts L3658–3659. **Honesty limit, carried explicitly:**
the corpus does not write the density factor into the restricted covariance,
so `P_e = M_e O_e` and the explicit additive form `{W, C_0}` are a *model*;
what is corpus-anchored is state-independence (hence cancellation), what is
model-conditional is the explicit form. Part D of the pack is therefore
**connected**, not dropped (see "Decisions Taken", D4).

**(3) Disposition (b): record by slug, no manuscript edit.** No payload, no
splice, no compile certificate, no build. `reports/ledger.md` is **not**
edited by me; the record text is supplied in "Proposed changes" for the
orchestrator. **Ordinal 234 stays free.**

**(4) F7, F8 and F9 are machine-checked, and one new flag is raised.** The
corrected DRAFT was run through `payload_kit.guards` in memory: **CLEAN, 0 dead
positive controls, closer token count 1, no non-ASCII byte**; the r1 block on
the same config reports `['start', 'closer-count', 'process-language']`, so
F7 and F9 were real guard failures (F9's marker line also trips
`process-language` on the word "round"). The new flag: this package's
hypothesis labels **(H1), (H2), (H3)** collide with the corpus's existing
(H1)–(H4) at `appH` **L3735** — the rank-4 derivation's four hypotheses, 33
lines after this package's proposed anchor — so any future integration must
rename or spell them out (decision **D8**). Nothing is changed this round.

**Pack: 35 checks, 0 failures; self-test 11 injected perturbations, 0 dead
controls.** (`verify_327_r2.py`, sha256
`872aa54af35848c3a111c83e34c100155ecd0d893f6482cc82dd24f2791bf8e4` /
20,335 B.)

---

## Target and status

**Problem:** Problem A, route (b), Missing-step **sub-problem 1, STATE
clause** — the state-identification edge: whether the lifted quasi-free state
`ω_lift` (the restriction of the Gaussian kernel about `X` to the lifted
algebra) is identified with the state `ω_prep` prepared by the background
dynamics on a nonconstant background.

**Exact current status, from the problem-ledger appendix (`appH` L16–17) and
the Chapter 17 item (`ch17-agenda.tex` L721–723):**
`Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
Completion: PROGRAMME CONDITIONAL.` The critical-path set re-derived from
`ch17-agenda.tex` L720–752 is **A, B, C, D1, E, F, G-derived, N**; Problem A
is in it. The problem-ledger appendix records the same problem with the
matrix-derived priority; the `D1`/`G-derived` versus `D`/`G` naming
discrepancy between CLAUDE.md rule 1 / Chapter 17 and the appendix is a
**pre-existing, author-carried** discrepancy (ledger ordinal 233, "Carried to
the author") and is **not** resolved or restated here.

**Original target:** the derivation of `ass:dictionary` from the matrix model,
or the re-derivation of the other chains without it. The STATE clause is a
sub-component of route (b), not the target itself.

**Dependencies:** the 325 payload (`appH` L3557–3634), ingredient `(iv)`
*State*; the 326 payload (`appH` L3636–3700), which records the induced
density and its curvature determination; the Missing-step record
(`appH` L3702–3732). Frontier edge
`A.route-b.lifted-versus-prepared-state-identification`
(`reports/graph/frontier.yaml` L5924–5942): `rank_post336: 2`,
`state: untried`, `closure_relevance: gate`.

**DERIVED or PROGRAMME-CONDITIONAL:** **PROGRAMME-CONDITIONAL.** This is a
conditional sub-lemma with a corrected lifted side. Nothing here is DERIVED.
Per CLAUDE.md rule 3 a conditional result closes no problem, and the standing
caveat means that even a sub-problem 1 closure would not meet the Problem A
item.

**No status, priority or completion label is changed, proposed or requested.**

---

## Source reading

**Digest + targeted reads.** Digest mode: compact; `dirty-chapters: yes`, the
dirty state coming from the accepted 325/326 integrations awaiting the author
commit, so working-tree files were read directly and the dirty flag was not
treated as a scan trigger. **No unreadable files.** No literal full scan was
performed, so this proposal does not claim one; protocol 3(c) is **not
triggered** (no definition, assumption, scope statement or status passage is
changed — there is no manuscript edit this round).

Read in full: `proposal-r1.md` (sha256 `6750e80b96b34c7e…` / 23,709 B),
`review-r1.md` (sha256 `6e4f5f130614fda8…` / 36,944 B),
`verify_327_r1.py` (sha256 `2dcb9748b8f1438c…` / 9,909 B).

Read at the relied-upon ranges (`chapters/appH-microscopic-proofs.tex`,
sha256 `360180a3619eddab…` / 1,820,239 B, CRLF): L1–30 (Problem A ledger
entry); L2560–2649 (gauge term of the Gaussian kernel; `Q_{X,g}` definition
L2577–2578; the `delta Q` / `delta P` record L2588–2597); L2896–2940 (the
state/cut split L2909–2914); L3088–3127 (`C_0` definition L3096);
L3550–3759 (325 payload L3557–3634, 326 payload L3636–3700, Missing step
L3702–3732); L4478–4507 (constant-block support L4487–4489); L6841–6848 and
L7092–7113 (the prepared-state leads named by F3). `ch17-agenda.tex`
L690–784. `reports/graph/frontier.yaml` L5915–5959. `reports/ledger.md`
L9950–9988 (slug-record precedent and the ordinal state).

Every corpus phrase quoted below was matched against the live bytes by the
pack's Part A probes (A1–A12), on a whitespace-collapsed view because
`appH` wraps several of them across CRLF lines. All returned their expected
counts; two probes that returned 0 on the raw view are recorded under
"Verification scripts".

---

## Research and reasoning

### 1. F1 — the lifted state-change factor, corrected

**The law.** For an invertible operator-valued family `M_eps = M_0 + eps V`,

```
  (M_0 + eps V)^{-1}  =  Q_0 - eps Q_0 V Q_0 + eps^2 Q_0 V Q_0 V Q_0 - ...
  =>  d/deps (M_eps)^{-1} |_{eps=0}  =  -Q_0 V Q_0,
```

an identity in the entries, with no hypothesis that `V` and `M_0` commute.
Applied to the Gaussian kernel `Q_{X,g} = (mathsf D_X + g)^{-1}`
(`appH` L2577–2578, with `g = xi^{-1} mathsf G^* mathsf G` and `mathsf G =
mathsf G_X`), a background change moves **both** summands, so

```
  V  =  delta D_X + delta g,     dC^state,lift/delta eps|_0  =  -Q_0 V Q_0
                                            (restricted to the lifted algebra)
```

**Why `delta g != 0` here.** `g` is built from the gauge function `G_X` of
the fluctuations *about* `X`, and `appH` L2582–2583 states that the kernel of
the two preceding paragraphs is `Q_{X,g}` with `mathsf G = mathsf G_X` and
`xi = 1`. A change of `X` therefore changes `g`. Round 1 held it fixed
without saying so.

**The corpus has the same shape.** `appH` L2588–2589 records

```
  F(Q_{X,g_{h'}}, J'_{h'}) - F(Q_{X,g_h}, J'_h) = dF[delta Q] + O(eps^2),
  delta Q = eps ( [N_chi, Q_x] - Q_x delta g Q_x ),
```

and L2593–2597 concludes `delta Q = -Q_x delta P Q_x` with
`delta P = eps[N_chi, mathsf D_x] - eps xi^{-1}[mathcal L_s,
mathsf G_x^* mathsf G_x]`, "in place of
`eps[N_chi, mathsf D_x + xi^{-1} mathsf G_x^* mathsf G_x]` for the gauge term
about `X`". Two facts follow, and only these two are claimed:

- **(a) Form.** `delta Q = -Q_x delta P Q_x` is the resolvent law with
  `V = delta P`, the first-order change of `mathsf D_x + g`. Using
  `-Q[N,M]Q = [N,Q]` for `Q = M^{-1}` (check **B4**, with `[N,M] != 0`), the
  rotation piece `[N_chi, Q_x]` is exactly `-Q_x[N_chi, M]Q_x`, so
  `delta Q/eps = -Q_x ([N_chi, M] + delta g) Q_x`. The corpus record and the
  resolvent law agree in form, entrywise.
- **(b) Instance.** For the gauge term about `X` the corpus itself sets
  `delta P = eps[N_chi, mathsf D_x + g]`, i.e. the **full** operator change.
  So the corpus never differentiates `D_x` alone.

**What is *not* claimed.** I did not re-derive the corpus's identification of
`delta P` with the combination `eps[N_chi, mathsf D_x] -
exi^{-1}[mathcal L_s, mathsf G_x^* mathsf G_x]`; that requires the definitions
of `mathcal L_s` and `N_chi` and is the corpus's own computation. It is taken
as integrated text and is not contradicted by anything checked here. Also,
the corpus's `delta P` record is for the **orbit-rotation** deformation by
`e^{eps N_chi}`, whereas the deformation parameter of *this* edge is the
background-gradient parameter of the Darboux lift; the two share the resolvent
*form*, and the claim is about the form, not about the two `V`s being equal.

**Re-classification.** The claim-table row
*"Lifted state-change factor `-Q_0 (delta D_X) Q_0` | established"* becomes
*"established **within the stated instance** `delta g = 0`, `N_chi = 0`; an
extra assumption in general"*, and the general law replaces it as the
statement of record. The pack docstring (`verify_327_r1.py` L16–17) already
stated `d/deps Q_X = -Q0 (dD_X + dg) Q0`; the r2 pack implements the docstring
rather than the proposal body, which is the reconciliation F1 asked for.

### 2. F2 — the induced density: READING A, established

**The question.** The lifted covariance is the kernel *restricted to the
lifted algebra*, and that algebra's one-particle space is "the graph
restriction of the constant-block one-particle space with the induced density"
(`appH` L3596–3597). Round 1 never said which factor of the state/cut split
the density term belongs to.

**The model.** Let `C_e` be the state's covariance on the constant-block
one-particle space and let the restriction map at parameter `eps` be

```
  P_e  =  M_e O_e,     O_e = e^{eps Xi},     M_e = 1 + eps W,
```

`O_e` the cut dressing (`Xi` real antisymmetric, as at `appH` L2909–2914) and
`M_e` the induced-density weight. The restricted covariance is
`P_e^T C_e P_e` with `C_e = C_0 + eps C_p`. Expanding to first order gives
exactly (**D1**)

```
  d/deps|_0 [ P_e^T C_e P_e ]  =  C_p  +  [C_0, Xi]  +  {W, C_0}.
```

**Why this settles the assignment.** The state enters only through `C_p`.
The two other terms are functions of `(Xi, W, C_0)` alone. Hence for any two
states on the same lifted algebra with the same `C_0`:

```
  d/deps|_0 [lifted]  -  d/deps|_0 [prepared]  =  C_p^lift  -  C_p^prep,
```

the cut-side block cancelling identically (**D5**). The density term is
cut-side. **Reading A.**

**Why Reading A is corpus-forced, not merely natural.** `W` is *one-particle
space data of the lifted algebra* (`appH` L3596–3597), and its first-order
change is `div(theta_0 b) = (1/2) theta_0 F` with `F = dA`, "determined by the
background curvature alone" (`appH` L3657–3659; verified as **E1**, with the
Hessian cancellation **E1a** and the orbit invariance `div(theta_0 d lambda) =
0` **E2**). A state cannot change the curvature of the background. Reading B
would require `W` to be state-dependent, contradicting L3658–3659. The
precondition "both states live on the same lifted cut algebra" is not an extra
hypothesis but a well-definedness requirement: covariances on different
one-particle spaces cannot be matched at all, so if `ω_prep` were constructed
on a different cut the edge itself would have to be re-stated (ranked avenue
5, and a narrowing).

**Conservatism.** Setting `W = 0` recovers `C_p + [C_0, Xi]`, i.e. exactly the
integrated corpus split at `appH` L2911 (**D4**). The r2 statement therefore
*extends* the corpus record by one additive term that vanishes in the
constant-density case; it does not replace it.

**Teeth, and the Reading-B counterexample.** `{W,C_0} != 0` (**D3**). If the
two states carried *different* densities `W` and `W + delta W`, the residual
is `-{delta W, C_0} != 0` (**D6**) — so the cancellation is not robust to
Reading B, which is precisely why the decision had to be established rather
than left implicit. Omitting the density from the finite-difference target
leaves residual `1.80` against `1.36e-08` (**D7**).

**Honesty limit.** The corpus does not write the restricted lifted covariance
with a density factor. `P_e = M_e O_e` and the explicit form `{W, C_0}` are a
**model** of how a one-particle-space weight enters a covariance. What would
settle it definitively: the corpus writing the lifted restriction with the
density, or a derivation of the restricted covariance from the graph
restriction without the model. Until then the correct statement is:
*state-independence of the density is corpus-anchored and forces the
cancellation; the explicit additive form is model-conditional and consistent
with the corpus at `W = 0`.* This is recorded as such in the claim table and
must travel with any future integration.

### 3. The corrected sub-lemma (round-2 statement)

> **First-order state-identification reduction (conditional sub-lemma,
> round-2 form).** Let `ω_lift` be the lifted quasi-free state, the
> restriction of the Gaussian kernel `Q_{X,g} = (mathsf D_X + g)^{-1}` about
> `X` to the lifted algebra, and `ω_prep` the state prepared by the
> background dynamics, on the same lifted cut algebra. Assume **(H1)**
> `ω_prep` is quasi-free on the lifted cut algebra with covariances
> `C^prep_e` differentiable in `eps`; **(H2)** at `eps = 0` both states
> reduce to the same constant-block prepared state of covariance `C_0`, the
> identification of `C_0` with the restriction of `Q_{X,g}` being *part of
> (H2)*, not a notational convention; **(H3)** both carry the same cut
> dressing with generator `Xi` **and the same relabelling Jacobian density**
> `W`. Then the first-order change of each restricted covariance splits as
>
> ```
>   d/deps|_0 [ P_e^T C_e P_e ]  =  dC^state/delta eps|_0  +  [C_0, Xi]  +  {W, C_0},
> ```
>
> the cut-side factor depending only on `(Xi, W, C_0)`, hence identical for
> both states and cancelling. The first-order identification
> `ω_lift = ω_prep` is *equivalent* to matching the state-change factors
> `dC^state,lift/delta eps|_0 = dC^state,prep/delta eps|_0`. The
> left-hand side is the resolvent change of the kernel,
> `-Q_0 (delta D_X + delta g) Q_0` restricted to the lifted algebra; the
> right-hand side is the prepared state's covariance change and is the named
> missing step.
>
> *Scope:* first order in the background gradient, Darboux /
> Hilbert–Schmidt class, `b` smooth, Euclidean section, **Gaussian order**.
> *Not claimed:* construction of `ω_prep`, computation of
> `dC^prep/delta eps|_0`, identification of the two states, closure of
> sub-problem 1, closure of anything in Problem A.

The reduction still converts "identify two states" into "compute one
covariance change". Round 2 makes its left-hand side the right object and
completes its hypothesis list. It does not touch the right-hand side.

### 4. F3 — the absence claim, scoped

Round 1 wrote "not available anywhere in the repository". That is broader
than the record and broader than what was checked (no literal full scan).
Corrected statement:

> Within the **Darboux-lift construction**, the corpus records that the
> identification of the lifted state with the state prepared by the
> background dynamics is not constructed (`appH` L3602–3604; the 326 payload
> repeats the absence at L3694–3696), and the frontier's `missing_inputs`
> for this edge says the same. No tree-wide absence claim is made.

**Nearest corpus material, named as F3 requires** (leads for ranked avenues
(ii)–(iii), *not* supplies of `dC^prep/delta eps|_0`):

- `appH` **L7093–7113** — `ρ_D` is the reduced density matrix on the wedge
  `x^1 > 0` of the slice `x^2 = 0` of "the state prepared by
  `H_- = {x^2 < 0}`", on the radial-block background
  `Theta^{12} = 1/F(r^2)`, `Theta^{34} = 1/b(x^3,x^4)`, first order in `t`
  along `omega_t = omega-bar + t dvarpi`; `c` is the first-order change of the
  coefficient fields of the Gaussian action with insertions `ell_n[c]`;
  L7096–7100 give the `P` / `R_pi` symmetry identities, including "The state
  prepared by `H_+` has the doubled data with `-epsilon` in place of
  `epsilon`".
- `appH` **L6843–6847** — Dirichlet-to-Neumann data: `Q_-(f)` the value of
  the Euclidean action on `H_-` at the solution with data `f`, so the state
  prepared by the Gaussian integral over `H_-` is `Psi_-(f) proportional to
  e^{-Q_-(f)}`; "Two Gaussian half-space integrals prepare the same state if
  and only if `Q_+ = Q_-`".

**Why they do not supply `dC^prep/delta eps|_0`.** Three reasons, in order of
weight. *(i)* They are **replica-data statements in the Poisson limit**, not
covariances on a lifted cut algebra; `Q_-` is a quadratic form on slice data,
not a two-point function on the lifted algebra. *(ii)* They live on
**radial-block backgrounds in the Poisson-limit chart**, not on the
Darboux-lift lifted cut algebra, so the two settings do not overlap. *(iii)*
Decisively for route (b): `appH` **L7113** states "The wedge is a region of
the chart of the Poisson limit, **which uses
Assumption~\ref{ass:dictionary}**". Consuming these records for route (b)
would reintroduce the very assumption route (b) exists to avoid. They are
therefore leads for a route-(a) or Poisson-limit attack, not inputs to this
edge. Reason (iii) is new in this round and is the reason the gatekeeper's
avenue 1 should not be read as "consume L7094/L7098 directly".

### 5. F4 — `C_0` versus `Q_{X,g}`

The corpus has **two distinct symbols**: `C_0` is "the covariance of the
vacuum of the constant block" (`appH` L3096, L2914), while `Q_{X,g}` is "the
inverse of `mathsf D_X + g`, the kernel of the Gaussian action about `X`"
(`appH` L2577). Their identification is **an input, part of (H2)**, not a
notational convention. Round 1's Result box wrote "`C_0` (the constant-block
Gaussian kernel / vacuum)" with a slash, which read as a definition. Corrected
in the round-2 sub-lemma above and in the claim table. The constant-block
*support* claim remains corpus-anchored and was verified by the gatekeeper at
`appH` L4487–4489 ("the state prepared by the half-space is the vacuum of the
free fields of `G` on `Pi`"); the pack re-pins it as **A12**.

### 6. F5 — Gaussian order added to the scope limits

Added. The lifted state is the kernel of the *Gaussian action*
(`appH` L2577); the 325 review classified its state ingredient as
"conditional (Gaussian order)"; quasi-freeness of `ω_prep` is likewise a
Gaussian-order statement. The scope limits now read: first order in the
background gradient; Darboux / Hilbert–Schmidt class; `b` smooth; Euclidean
section; **Gaussian order**; excluding the Lorentzian form, non-Darboux
backgrounds, orders beyond the first, and the electric centre /
gauge-invariant subalgebra.

### 7. F6 — notation

(i) The displayed derivative is now `dC^{state}/d eps|_0` — the derivative
**at the cut held fixed** — and the full restricted covariance's derivative is
written out separately as `d/delta eps|_0 [P_e^T C_e P_e]`, so the two cannot
be confused. (ii) Corpus spellings are used throughout: `Q_{X,g}`, `Q_x`,
`Q_0` for the `eps = 0` kernel, `delta D_X`, `delta g`, `delta P`,
`mathsf D_X`, `N_chi`, `Xi`, `W`, `C_0`. The r1 spellings `Q` and `delta D_X`
alone are retired.

### 8. F7 / F8 / F9 — the DRAFT, corrected as a record only

Under disposition (b) **no DRAFT is shipped for integration**. The corrected
wording is nevertheless recorded below so that a later round integrating this
result starts from text that already satisfies F7, F8 and F9, and so the
gatekeeper can check the closer guard would pass. The three fixes: **F7** the
block closes with the corpus idiom "Problem~A remains OPEN; its completion
remains PROGRAMME CONDITIONAL." (matching `appH` L3633–3634 and L3699–3700,
and containing the kit's `closer_token = b"Problem~A remains OPEN"`); **F8**
the anchor is relocated to the unique two-line paragraph beginning
"Missing step." at `appH` L3702 (the one-line stem occurs 9 times — pinned by
**A2** — so the two-line form is mandatory; the two-line anchor occurs once —
pinned by **A3**); **F9** the marker line sits outside the fence.

**The three fixes are machine-checked, not asserted.** The recorded block was
extracted from this file, converted to CRLF bytes, and run through
`payload_kit.guards` with `closer_token = b"Problem~A remains OPEN"` and the
full chapter label set: **guards CLEAN, 0 dead positive controls, closer token
count 1, no marker line inside the fence, and no non-ASCII byte** (the block
had one en-dash, `(H1)–(H3)`, now written `(H1)--(H3)`; the corpus sets
hypothesis labels as plain parenthesised text rather than math, 11 occurrences
of the form `(H<n>)` in `appH`). The same
run on the **r1** block reports `['start', 'closer-count', 'process-language']`
— the r1 closer defect F7 identified, plus a `process-language` failure caused
by the word "round" in the marker line F9 asked to strip. So F7 and F9 are
closed together and both were real guard failures, not style points. This was
run in memory; no file outside the proposal folder was written and no kit
splice operation was applied.

**A label collision the r1 wording inherits, flagged for any future
integration.** This package numbers its hypotheses **(H1), (H2), (H3)**, as
did r1 and the r1 review. `appH` **L3735** — the paragraph "Supply verdicts
for route~(a) and a bounded obstruction to the Presentation-A carrier", 33
lines after this package's proposed anchor at L3702 and in the same
Missing-step neighbourhood — already uses **(H1), (H2), (H3), (H4)** for a
*different* set: "The scope of the rank-\(4\) derivation is four hypotheses:
(H1) a unital symbol map … (H2) product-level consumption of the dictionary …
(H3) the commutator identity exact on the class … (H4) \(\Theta\)
nondegenerate on the class". A grep for `(H1)` in `appH` therefore returns the
rank-4 hypotheses, not these. This is not a defect in the present round (no
manuscript text is proposed), but the r1 review's F2 required action prescribed
wording that uses the colliding labels, so it must be settled before any
integration: either rename this package's hypotheses — `(ST1)`, `(ST2)`,
`(ST3)` occur **0** times across all 30 `.tex` files under `chapters/`
(recursively), whereas `(S1)` and `(S2)` are **not** free (13 and 9
occurrences in `appH`) — or spell them
out in words, which is the idiom the corpus uses elsewhere. I recommend
spelling them out, since short parenthesised labels in this neighbourhood are
demonstrably ambiguous. Recorded as decision **D8**.

### 9. F10 — significance, recorded honestly

The cancellation the sub-lemma headlines **is linear algebra**: an identical
additive term subtracts out. Round 2 adds no algebraic depth — the resolvent
law and the state/cut split are both standard, and the density term is a
first-order expansion of a product. Its content lies in the hypotheses
(H1)–(H3) it presumes. Its value is **diagnostic**: it names exactly which
statements must be proved, and it isolates the gap to one object,
`dC^prep/delta eps|_0`, whose left-hand side is now correctly stated. Under
the 2026-11-20 derivation-first directive this does **not** outrank attacking
`dC^prep` itself, and the ledger record supplied below weights it accordingly.
I do not weight this package above its content.

### 10. Comparison with the original target

The original target is the derivation of `ass:dictionary` or the
re-derivation of the other chains without it. Round 2 does not advance either.
It corrects a false formula in an un-integrated proposal and completes the
hypothesis list of a conditional reduction. The STATE clause remains open for
the reason recorded in round 1.

---

## Claim classification

| # | Statement | Class |
|---|---|---|
| 1 | State/cut split `d/dt|_0[e^{-tXi}(C_0+tC_p)e^{tXi}] = C_p + [C_0,Xi]` (`appH` L2911) | **established** (integrated; re-verified **C1** in a 3x3 convention by the gatekeeper r1 and by **C1/C3** here) |
| 2 | Resolvent law `d/deps(M_0+eps V)^{-1}|_0 = -Q_0 V Q_0`, exact, no commuting hypothesis | **established** (**B1**, residual exactly 0; truncation teeth **B3**) |
| 3 | Conjugation identity `-Q[N,M]Q = [N,Q]` for `Q = M^{-1}` | **established** (**B4**, `[N,M] != 0`) |
| 4 | The corpus record `delta Q = -Q_x delta P Q_x` has the resolvent shape with `V = delta P` the first-order change of `mathsf D_x + g` | **established** for the *form* (**B1** + **B4** + the corpus text L2588–2597); the corpus's own identification of `delta P` with the `[N_chi,.]`/`[mathcal L_s,.]` combination is **taken as given, not re-derived** |
| 5 | Round-1 formula `-Q_0 (delta D_X) Q_0` | **established only within the stated instance** `delta g = 0`, `N_chi = 0`; an **extra assumption** in general. Re-classified from "established" |
| 6 | The lifted restriction map models as `P_e = M_e O_e`, `M_e = 1 + eps W` | **model** (modelling choice; the corpus does not write the density factor into the restricted covariance) |
| 7 | `d/deps|_0[P_e^T C_e P_e] = dC^state/deps|_0 + [C_0,Xi] + {W,C_0}` | **established within the model** (**D1**, **D7** finite difference `1.36e-08`) |
| 8 | Both cut-side terms are symmetric | **established within the model** (**D2**) |
| 9 | `W = 0` recovers the corpus split `appH` L2911 exactly | **established** (**D4**) — conservative extension, not replacement |
| 10 | `W` is one-particle-space data of the lifted algebra, determined by the background curvature alone | **established** (corpus `appH` L3596–3597, L3657–3659; identity re-verified **E1**, **E1a**, **E2**) |
| 11 | Hence the density term is state-independent, shared, and cancels between the two states | **established conditional on** both states living on the same lifted cut algebra (a well-definedness precondition, not an extra hypothesis) |
| 12 | Reading B (state-dependent density) would break the cancellation | **established within the model** (**D6**: residual `-{delta W, C_0} != 0`) |
| 13 | (H1) `ω_prep` quasi-free with `eps`-differentiable covariances on the lifted cut algebra | **unresolved** — the corpus absence; the gating hypothesis |
| 14 | (H2) shared `C_0` at `eps = 0`; `C_0` identified with the restriction of `Q_{X,g}` | **input** (hypothesis). Constant-block *support* corpus-anchored `appH` L4487–4489 (**A12**); the *identification* is part of (H2), not notation (**F4**) |
| 15 | (H3) same cut dressing `Xi` **and** same relabelling Jacobian density `W` | **input** (hypothesis), extended this round; corpus support for state-independence at rows 10–11 |
| 16 | First-order identification equivalent to matching the state-change factors | **conditional** on (H1)–(H3) |
| 17 | `dC^prep/delta eps|_0` | **unresolved** — the named missing step; not computed |
| 18 | `ω_lift = ω_prep` | **not established** |
| 19 | The sub-lemma closes sub-problem 1's STATE clause | **not claimed (false)**; it localises the gap |
| 20 | The package's value | **diagnostic** (**F10**); not a derivation of the missing step |

---

## Proposed changes

### No manuscript edit. Disposition (b).

`chapters/`, `bib/`, `figs/`, `code/`, `agents/`, `.claude/`, build files,
`reports/` and `MILESTONE.md` are **untouched**. No payload source, no
generator, no splice, no PRE/INS/POST accounting, no out-of-repo compile
certificate, and no build: **no candidate bytes exist**, so the right-margin
scan and the Overfull-`\hbox`-above-2pt check are **not applicable** this
round (the r1 gatekeeper ran no build for the same reason, `review-r1.md`
L159). `scripts/payload_kit.py selftest` was run to confirm the shared kit is
intact — `SELFTEST PASS (23 positive controls fired; splice/replace/bib
invariants hold)`, exit 0 — but no kit operation is applied to any file.
`scripts/citecheck.py` is not applicable: the package introduces no
`\cite`, and `bib/` is unmodified. No label is added, so
`scripts/label_index.py` is not applicable.

**Reasons for (b), with the gatekeeper's recommendation accepted:**
(i) the headline object `dC^prep` is unconstructed, so a manuscript paragraph
would record a conditional reduction whose right-hand side is absent;
(ii) under the 2026-11-20 derivation-first directive a diagnostic paragraph
adds text to `appH` without advancing the derivation, and the reduction's
payoff arrives when `dC^prep` is in hand and can be recorded *together with*
the object it matches; (iii) clean precedent in this run — packages 323 and
324 are recorded in `reports/ledger.md` L9952 and L9958 as "ACCEPTED (… no
manuscript edit; not integrated)", by slug, consuming **no** integration
ordinal. I additionally note that r2's F2 resolution introduces a
*model-conditional* element (row 6 of the claim table); integrating a
paragraph whose cut-side term rests on a model the corpus does not write would
be a larger commitment than the result supports.

**Ordinal 234 stays free** for the next integrated item.

### Ledger record text (for the orchestrator; `reports/ledger.md` is not edited by me)

```
## 327-a-lifted-versus-prepared-state-identification - ACCEPTED (corrected
conditional sub-lemma; no manuscript edit; not integrated)
Date 2026-12-30. Problem A route-(b) Missing-step sub-problem 1, STATE clause;
frontier edge A.route-b.lifted-versus-prepared-state-identification
(rank_post336 2, state untried, closure_relevance gate). Rounds 2. r1
researcher delivered a conditional first-order reduction localising the STATE
clause to one object; r1 gatekeeper ACCEPT WITH REQUIRED REVISIONS | MILESTONE
none | FLAGS RESEARCHER-DECISION | PROGRESS first | OPEN 0 blocking / 2 major
(F1 the lifted side differentiated only D_X and silently held the gauge term g
fixed, contradicting appH L2577-2578, the corpus kernel-change record
L2588-2597 and the pack's own docstring; F2 the induced density of the lifted
one-particle space was unassigned between state-side and cut-side). r2
researcher closed both majors and all eight remaining findings: F1 by stating
the full resolvent law d/deps (M_0 + eps V)^{-1}|_0 = -Q_0 V Q_0 with
V = delta D_X + delta g, matching the shape of the corpus record
delta Q = -Q_x delta P Q_x, and re-classifying the r1 formula as the
delta g = 0, N_chi = 0 instance (an extra assumption); F2 by resolving the
RESEARCHER-DECISION as READING A - the induced density is cut-side, modelled
as P_e = M_e O_e giving the split dC^state/deps|_0 + [C_0,Xi] + {W,C_0} with
both cut terms functions of (Xi, W, C_0) only, hence shared and cancelling,
and (H3) extended to "same cut dressing with generator Xi AND same
relabelling Jacobian density"; the state-independence of W is corpus-anchored
(appH L3596-3597 one-particle-space data; L3657-3659 determined by the
background curvature alone), while the explicit additive form {W,C_0} is
model-conditional and the corpus does not write the density factor into the
restricted covariance. Minors F3-F10 closed: the absence claim scoped to the
Darboux-lift construction with appH L7093-7113 and L6843-6847 named as leads
for avenues (ii)-(iii) and the reason they do not supply dC^prep given (they
are Poisson-limit replica data on radial-block backgrounds, and L7113 states
the wedge chart uses ass:dictionary); C_0 versus Q_{X,g} recorded as part of
(H2), not notation; Gaussian order added to the scope limits; the displayed
derivative disambiguated as dC^state/deps|_0 with corpus spellings; the DRAFT
closer, anchor and marker line corrected as a record only. Pack
verify_327_r2.py: 35 checks / 0 failures; self-test 11 injected perturbations
/ 0 dead controls. No manuscript edit, no payload, no splice, no compile
certificate, no build; recorded by slug, ordinal-free; ordinal 234 stays free.
Open, unchanged: dC^prep/delta eps|_0 is not computed; omega_prep is not
constructed on nonconstant backgrounds in the Darboux-lift setting; the full
identification omega_lift = omega_prep is not established; sub-problem 1's
STATE clause stays OPEN; (H1) is unproved and is the corpus absence;
(H2)'s constant-block identification and (H3)'s exhaustiveness of the
cut-side first-order data remain inputs. Problem A is not advanced toward
deriving ass:dictionary; the construction closes nothing.
Status: Problem A remains Status: OPEN / Priority: CRITICAL PATH for the
matrix-derived label / Completion: PROGRAMME CONDITIONAL. No status, priority
or completion-label change proposed or made. Milestone: none.
```

### Corrected DRAFT — **record only, NOT proposed for integration**

Retained solely so a later integration round starts from text that already
satisfies F6, F7, F8 and F9. **Not** anchored for splicing, **not** compiled,
**not** certified, and **not** proposed for integration this round. Anchor
*would* be the unique two-line paragraph beginning "Missing step." at
`appH` L3702 (F8); the marker line is outside the fence (F9); the closer is
the corpus idiom (F7).

```latex
\paragraph{State identification: a first-order reduction to covariance
matching (conditional; not closure).}
Within the Darboux class, at Gaussian order, the first-order
identification of the lifted quasi-free state with the state prepared by
the background dynamics reduces to a single covariance-matching condition.
Both states are assumed quasi-free on the lifted cut algebra with
covariances differentiable in \(\epsilon\) (H1); reducing at
\(\epsilon=0\) to the same constant-block prepared state of covariance
\(C_0\), which is the restriction of the constant-block kernel \(Q_{X,g}\)
(H2), an input; and carrying the same cut dressing with
generator \(\Xi\) and the same relabelling Jacobian density
(H3). The first-order change of each restricted covariance
then splits into the change of the state at fixed cut and a cut-side
factor \([C_0,\Xi]+\{W,C_0\}\) built from the lifted one-particle data
alone, where \(W\) is the induced density of the graph restriction; the
cut-side factors are identical and cancel, so the identification at first
order is equivalent to matching the state-change factors,
\[
  \frac{\mathrm dC^{\mathrm{state}}_{\mathrm{lift}}}{\mathrm d\epsilon}
  \bigg|_{\epsilon=0}
  \;=\;
  \frac{\mathrm dC^{\mathrm{state}}_{\mathrm{prep}}}{\mathrm d\epsilon}
  \bigg|_{\epsilon=0}.
\]
The left-hand side is the resolvent change of the Gaussian kernel
\(Q_{X,g}=(\mathsf D_X+g)^{-1}\), namely
\(-Q_{0}\,(\delta\mathsf D_X+\delta g)\,Q_{0}\) restricted to the lifted
algebra, the full first-order change recorded above; the right-hand side
is the prepared state's covariance change, which is not constructed on
nonconstant backgrounds in this class. The reduction is conditional on
(H1)--(H3), is first order and at Gaussian order,
does not construct that state, does not identify the two states, and does
not close sub-problem~1 or anything in Problem~A. Problem~A remains OPEN;
its completion remains PROGRAMME CONDITIONAL.
```

**No stale passage elsewhere is identified for replacement.** The correction
does not contradict any integrated statement: the 325 payload's ingredient
`(iv)` makes no resolvent-formula claim (gatekeeper r1 verified this), the
326 payload's density record is *used*, not contradicted, and `appH`
L2911's split is recovered exactly at `W = 0`. The r1 formula lived only in
the un-integrated proposal, so no `PRIOR-CLAIM-ERROR` arises.

---

## Verification scripts

All under `proposals/327-a-lifted-versus-prepared-state-identification/`.
Deterministic, no RNG, `python -I -B` (isolated mode, no bytecode), exit
nonzero on any failure.

### `verify_327_r2.py` — 35 checks, 0 failures

sha256 `872aa54af35848c3a111c83e34c100155ecd0d893f6482cc82dd24f2791bf8e4` /
20,335 B. Supersedes `verify_327_r1.py` (sha256
`2dcb9748b8f1438c3aea3ef41494c3ec61e33894ffd8c69694f136501bd53b56` /
9,909 B, 20 checks), which is kept byte-identical for audit.

| Part | Checks | Content |
|---|---|---|
| **A** (12) | A1–A12 | Corpus pins and anchors: `appH` sha256 prefix `360180a3`; the one-line stem "Missing step." occurs **9** times; the two-line anchor occurs **1** time; 325/326 payload probes; the state-fence record; the `Q_{X,g}` definition; the corpus `delta P` record; "determined by the background curvature alone"; the induced-density record; the `C_0` definition; the constant-block support |
| **B** (5) | B0–B4 | **F1.** Resolvent law with `V = delta D + delta g` (B1, residual exactly 0); teeth that the r1 bare formula leaves exactly `-Q_0(delta g)Q_0 != 0` (B2); the `O(eps^2)` coefficient `-V Q_0 V Q_0 != 0` (B3); the conjugation identity `-Q[N,M]Q = [N,Q]` with `[N,M] != 0` (B4); non-commuting teeth `[V,M] != 0` (B0) |
| **C** (5) | C1–C4b | The corpus state/cut split `C_p + [C_0,Xi]` (C1), finite difference `1.27e-08` (C3), teeth `[C_0,Xi] != 0` (C2), and the two-state reduction with identical cut factor (C4, C4b) |
| **D** (7) | D1–D7 | **F2.** Symbolic 2x2 model `P_e = M_e O_e`, `O_e = I + e Xi`, `M_e = I + e W`, `C_e = C_0 + e C_p`: the split `C_p + [C_0,Xi] + {W,C_0}` (D1); both cut terms symmetric (D2); teeth `{W,C_0} != 0` (D3); `W = 0` recovers the corpus split (D4); two-state cancellation with the density (D5); teeth that a *differing* density leaves `-{delta W,C_0} != 0` (D6); finite difference `1.36e-08` with density-omitted residual `1.80` (D7) |
| **E** (4) | E1–E2 | The induced-density identities: `div(theta_0 b) = (1/2) theta_0 F` (E1), the Hessian cancellation (E1a) with antisymmetrised teeth (E1b), and orbit invariance `div(theta_0 d lambda) = 0` (E2) |
| **F** (2) | F1–F2 | `Q_{X,g}|_{eps=0} = Q_0` (F1) and the lifted factor `-Q_0(delta D + delta g)Q_0` (F2) |

Matrices used (non-commuting, so no accidental cancellation):
`D = [[3,1,0],[1,4,-1],[0,-1,5]]`, `g = diag(2,1,0)`,
`delta D = [[0,1,1],[1,0,-2],[1,-2,0]]`,
`delta g = [[1,0,0],[0,0,1],[0,1,0]]`; for B4,
`N = [[0,2,-1],[-2,0,3],[1,-3,0]]` with `[N,M] != 0`.

### `--selftest` — 11 injected perturbations, 0 dead controls

Every control must **fail** under a perturbation that mutates a key the target
check actually reads (`build_cfg()` returns a mutable dict; the perturbation
keys are `B1_drop_dg`, `C1_comsign`, `D3_w`, `E1b_sym`, `F1_eps`, `dw`, plus
the corpus-count keys `exp_stem`, `exp_anchor`, `hs`). All 11 fired:
`B1` predicts the r1 bare formula; `delta g := 0` (`B2`); `Xi := 0` (`C2`);
`C1` commutator sign flipped; `C3` tolerance `1e-6 -> 1e-20`; `D3` symbolic
density zeroed; `D6` density difference `dw := 0`; `E1b` contraction made
antisymmetric; `F1` evaluated at `eps = 1`; `A2` expected stem count `9 -> 1`;
`A3` expected anchor count `1 -> 7`. Baseline re-run after the perturbations:
35 checks, 0 failures.

An earlier draft of this pack had **five dead no-op perturbations** (a
`dict.__setitem__(...) or p[...]` expression that never assigned; `C_p`
negated on both sides of C1 so it cancelled; `W` and `Xi` set to themselves;
`hs` set but unread by `ck_F1`). The pack was rewritten so that every check
reads its perturbation-sensitive quantity from `build_cfg()`. This is
recorded because a green self-test on that draft would have been meaningless.

### Reproduction pack

```
cd C:/Users/redgi/Projects/namcg-lab@gpu
python -I -B proposals/327-a-lifted-versus-prepared-state-identification/verify_327_r2.py
python -I -B proposals/327-a-lifted-versus-prepared-state-identification/verify_327_r2.py --selftest
python -I -B scripts/payload_kit.py selftest
```

Expected invariant outputs (exit code 0 in all three cases):

| Command | Expected |
|---|---|
| baseline | last line `--- summary: 35 checks, 0 failures ---`; line 1 `PASS  A1   \| 360180a3619eddab`; `PASS  B1   \| V = delta D + delta g; residual = 0`; `PASS  B2   \| residual = -Q_0 (delta g) Q_0 != 0 (teeth)`; `PASS  D1   \| d/deps|0 = Cp + [C0,Xi] + {W,C0}`; `PASS  D4   \| W=0 recovers Cp+[C0,Xi]`; `PASS  D6   \| differing density leaves -{dW,C0} != 0 (teeth)`; `PASS  D7   \| \|fd-target\| = 1.36e-08 ; density-omitted residual = 1.80e+00 (teeth)` |
| `--selftest` | 11 lines each starting `FIRED`, then `baseline re-run: 35 checks, 0 failures`, then `--- selftest summary: 11 perturbations, 0 dead controls; baseline 0 failures ---` |
| kit selftest | `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)` |

Captured outputs, committed in the proposal folder:
`output_verify_327_r2.txt` (sha256
`1d50e47bac14cf52b4936795bbbc1f3259b42d8e9d873635344d36c058621f58` /
1,745 B) and `output_selftest_327_r2.txt` (sha256
`fbbaf443592c15f131dbdf93c34c85c1c71d059b1ed40568de4a817fe3060564` /
904 B). Both were regenerated by the commands above at the time of writing.

**Two corpus-probe notes for the gatekeeper.** Probes for "determined by the
background curvature alone" and for the one-particle-space phrase return 0
against the raw file text and their expected count against a
whitespace-collapsed view, because `appH` wraps them across CRLF lines. The
pack therefore builds both a raw view (`n_raw`, used for line-anchored
probes) and a collapsed view (`n_flat`, used for phrase probes). A gatekeeper
re-running probes by hand against the raw bytes will see 0 and should not read
that as a missing record.

**Tool output is a check, not a proof.** The reasoning for each identity is in
"Research and reasoning"; the scripts confirm the algebra on the stated
matrices and on the symbolic 2x2 model.

---

## Decisions Taken

**D1 — Disposition: (b) record by slug, no manuscript edit.** Accepted the
gatekeeper's recommendation. Reasons at "Proposed changes". *Rejected:*
(a) integration in the same round as the F1/F2 fixes — the gatekeeper
explicitly advised against it when the fixes change the mathematics
(`review-r1.md` L162), and they do: F1 changes the stated left-hand side and
F2 adds a term and a hypothesis. Shipping a payload plus the full
out-of-repo compile certificate for a paragraph whose right-hand side is
absent and whose cut-side term is model-conditional would be a larger
commitment than the result supports. *Consequence:* no ordinal consumed;
**234 stays free**; `reports/ledger.md` is not edited by me and the record
text is supplied above.

**D2 — F1 resolution: state the full law AND mark the instance.** The
gatekeeper offered (a) scope to `delta g = 0` / `N_chi = 0` as "the smallest
correction" or (b) state the full first-order change. I did both, in that
order of priority: the **general resolvent law with `V = delta D_X + delta g`
is the statement of record**, and the round-1 formula is retained only as the
explicitly marked `delta g = 0`, `N_chi = 0` instance. *Reason:* option (a)
alone would leave a formula in the record that the corpus's own kernel-change
record contradicts in shape, and the general law costs no new physics — it is
the standard Neumann expansion plus the corpus's L2588–2597. *Rejected:*
option (a) alone (leaves the contradiction visible); dropping the r1 formula
entirely (loses the audit trail of what was wrong and why). The claim-table
row is re-classified as required either way.

**D3 — F2: READING A (density is cut-side).** Chosen and established, not
merely asserted. *Reason:* Reading A is corpus-forced — `appH` L3596–3597
makes the induced density one-particle-space data of the lifted algebra and
L3657–3659 makes its first-order change "determined by the background
curvature alone", so no state can change it; both states live on the same
lifted cut algebra, so they share `W`. Reading B would require `W` to depend
on the state, contradicting L3658–3659, and **D6** shows it would break the
cancellation (residual `-{delta W, C_0} != 0`). *Rejected:* Reading B
(contradicted by the corpus record and by the teeth); leaving the assignment
implicit (that was the r1 defect). *Cost carried honestly:* the explicit
additive form `{W, C_0}` is model-conditional (claim row 6); the corpus does
not write the density factor into the restricted covariance. *(H3)* is
extended accordingly, and the extension is recorded as an input, not a result.

**D4 — Part D of the pack is CONNECTED, not dropped.** The gatekeeper's
alternative was to drop the docstring claim that the sub-lemma rests on Part
D. I kept it and made it load-bearing: Part D *is* the identity that assigns
the density to the cut side, which is the F2 decision. *Reason:* dropping it
would leave the decision asserted rather than established, which is exactly
what F2 forbade. The docstring claim is now accurate.

**D5 — New scoping hypothesis recorded rather than silently absorbed.** The
general law needs `delta g` to exist and be `eps`-differentiable alongside
`delta D_X`. This is recorded as part of (H1)'s differentiability clause
rather than introduced as a new numbered hypothesis, to keep the hypothesis
count the gatekeeper reviewed. Flagged here so the gatekeeper can overrule.

**D6 — F3's "anywhere in the repository" is withdrawn, not narrowed.** A
tree-wide absence claim requires a literal full scan (protocol 3(a)), which
is undischarged (last literal scan ordinal 222 / gk310). The corrected
statement is scoped to the Darboux-lift construction, which is what the
sources actually record. *Rejected:* keeping the broader claim with a hedge.

**D7 — No label change, no author decision requested.** The r1
RESEARCHER-DECISION (F2) is resolved by me as above, favouring the NAMCG
infrared derivation: a corrected, hypothesis-complete reduction is the
input avenue 3 needs before avenues 1–2 can be checked against a matching
condition. No status, priority or completion label is touched.

**D8 — Hypothesis labels: recommend spelling them out, not renumbering.**
This package's `(H1)`, `(H2)`, `(H3)` collide with the corpus's existing
`(H1)`–`(H4)` at `appH` L3735, the rank-4 derivation's four hypotheses, 33
lines after this package's proposed anchor. I verified `(ST1)`, `(ST2)`,
`(ST3)` occur 0 times across the 30 `.tex` files under `chapters/`
(recursively) and are therefore available, while
`(S1)`/`(S2)` are not (13/9 occurrences). *Chosen:* recommend the spelled-out
form for any future integration, with `(ST1)`–`(ST3)` as the fallback if short
labels are required. *Reason:* a bare `(H1)` in the Missing-step neighbourhood
is demonstrably ambiguous, and renaming to another bare label only relocates
the ambiguity; the corpus already spells hypotheses out in words in several
places. *Rejected:* keeping `(H1)`–`(H3)` unchanged (the collision persists);
renaming to `(S1)`–`(S3)` (collides); treating the collision as immaterial
(it would bite at integration, and the r1 review's own F2 wording uses the
colliding labels). This is a **forward-looking flag only** — no manuscript
text is proposed this round, so nothing is changed here. The internal
notation of this proposal keeps `(H1)`–`(H3)` for continuity with r1 and the
r1 review, and the flag is recorded where a future integrator will see it.

---

## Milestone assessment

**None. Routine.** Fresh assessment against the `MILESTONE.md` triggers,
agreeing with the gatekeeper's r1 assessment and unchanged by r2:

- **Trigger 1** (a remaining step derived) — does not fire. `dC^prep` is
  neither constructed nor computed; the result is explicitly conditional.
- **Trigger 2** (a new no-go ruling out a class) — does not fire. There is no
  no-go content; Reading B is excluded by the corpus record, which is not an
  obstruction to the programme.
- **Trigger 3** (a merged or accepted claim shown wrong) — does not fire. The
  `delta g` defect lived only in the un-integrated r1 proposal; the
  gatekeeper verified no integrated passage is contradicted, and r2 changes no
  integrated text.
- **Trigger 4** (status / priority / completion change) — does not fire. None
  proposed or made.
- **Trigger 5** (structural change to the NAMCG core; scope change making a
  critical-path dependency optional) — does not fire. Spacetime and the
  metric remain emergent; nothing here makes them fundamental, and no
  dependency is made optional.

Per the 2026-10-14 directive a bounded conditional sub-lemma is **not** a
`BREAKTHROUGH`, and none is flagged. r2 is a correctness fix plus a
hypothesis completion, which is the lowest-weight outcome class under the
2026-11-20 derivation-first directive.

---

## Status-label recommendation

**None.** The critical-path set re-derived from `ch17-agenda.tex` L720–752 is
**A, B, C, D1, E, F, G-derived, N**, with H, I, J optional within their stated
scopes; the problem-ledger appendix records the same set with the
matrix-derived priority. This package touches no label.

Affected labels, if any were to be considered: **none**. Problem A stays
`Status: OPEN`, `Priority: CRITICAL PATH for the matrix-derived label`,
`Completion: PROGRAMME CONDITIONAL`. Sub-problem 1's STATE clause stays open.
No label edit is made in any file and none is requested.

The pre-existing `D1`/`G-derived` versus `D`/`G` naming discrepancy between
CLAUDE.md rule 1 / Chapter 17 and the problem-ledger appendix is flagged, not
resolved, and is already author-carried (ledger ordinal 233).

---

## Author decision needed

**None.** The r1 `RESEARCHER-DECISION` (F2) is resolved by the researcher as
Reading A with the reasons and the rejected alternative recorded in "Decisions
Taken" D3. No structural change to the NAMCG core is proposed. No scope change
making a critical-path dependency optional is proposed.

The author-carried open questions listed at ledger ordinal 233 (protocol 3(a)
literal full scan; the chunked-scan-agent mechanism; the `D1`/`G-derived`
naming; the reversed-direction route note; the `ch06` L169 record) are
**unchanged** by this round and are not mine to resolve.

---

## Remaining open step

Exactly one object, unchanged from r1 and now with a correctly stated
left-hand side:

> **Compute `dC^prep/delta eps|_0`**, or equivalently construct `ω_prep` on
> the nonconstant background within the Darboux-lift class, so that the
> matching condition
> `-Q_0 (delta D_X + delta g) Q_0 |_{lifted} = dC^state,prep/delta eps|_0`
> can be evaluated rather than stated.

Supporting steps that remain open behind it: **(H1)** quasi-freeness of
`ω_prep` with `eps`-differentiable covariances on the lifted cut algebra
(unproved; the corpus absence); **(H2)** the identification of the lifted
`eps = 0` covariance with the constant-block prepared state `C_0` and with
the restriction of `Q_{X,g}` (input); **(H3)** the exhaustiveness of the
cut-side first-order data, now `Xi` together with the relabelling Jacobian
density `W` (input, extended this round); and, for the model-conditional part
of the F2 resolution, a corpus or derived statement of the restricted lifted
covariance **with** the density factor, replacing `P_e = M_e O_e`.

Ranked avenues for the next round, the gatekeeper's r1 list with r2's
contributions marked:

1. **Compute `dC^prep/delta eps|_0` or construct `ω_prep`** — the single
   object, and the upstream gating problem. *r2 update:* the nearest corpus
   material is `appH` L7093–7113 and L6843–6847, but `appH` L7113 records
   that the wedge chart **uses `ass:dictionary`**, so those records are not
   route-(b) inputs; avenue 1 needs a construction that does not consume the
   assumption.
2. **Establish (H1)** — quasi-freeness with `eps`-differentiable covariances
   on the lifted cut algebra; the hypothesis carrying the corpus absence. At
   Gaussian order the half-space Gaussian integral (`appH` L6843–6845)
   suggests quasi-freeness may be provable rather than assumable.
3. **Complete the lifted side** — **DONE this round** (F1, F2). The
   matching condition's left-hand side is now `-Q_0(delta D_X + delta g)Q_0`
   restricted, with the density assigned to the cut side and (H3) extended.
   Nothing further is required here.
4. **Establish (H2)** — that the lifted `eps = 0` covariance and the
   constant-block prepared state's covariance are the same object
   (`C_0` at `appH` L3096/L2914 versus `Q_{X,g}` at L2577). Removes an input
   from the base point. *r2 note:* F4 records that this identification is
   part of (H2), so establishing it discharges a hypothesis rather than a
   notational cleanup.
5. **Establish (H3)** — that the cut-side first-order data is exhausted by
   `Xi` together with `W`. *r2 note:* narrowed and sharpened — the density
   half is corpus-anchored as state-independent, so what remains open is
   exhaustiveness, i.e. that no third cut-side first-order datum exists.
6. **Beyond first order** (separate edge
   `A.beyond-first-order-algebra-all-orders`).

**Derivation-first ranking (2026-11-20 directive).** Avenues 1 and 2 are the
only ones whose success criterion is positive derivation-grade data for a
named missing step, and they are ordered 1 then 2 because 2 gates 1. Avenue 3
was the correctness fix and is now closed. Avenues 4 and 5 remove *inputs*
from a conditional reduction rather than deriving the missing step; under the
directive they rank below 1 and 2 and should not be proposed as the next
package while 1 or 2 is open. Avenue 6 is a separate edge. **No avenue whose
only plausible outcome is a further bounded no-go is proposed.** The
model-conditional element of the F2 resolution (replacing `P_e = M_e O_e`
with a derived restricted covariance) is a sub-task of avenue 5, not an
avenue of its own.

---

## Special instructions for the gatekeeper

**Scope limits — all of these travel with the result.** First order in the
background gradient; Darboux / Hilbert–Schmidt class; `b` smooth; Euclidean
section; **Gaussian order** (added this round, F5). The result says nothing
about the Lorentzian form, general non-Darboux backgrounds, orders beyond the
first, the electric centre or the gauge-invariant subalgebra, or the square-
integrable `A` class.

**What must NOT be asserted.**

- That `ω_lift = ω_prep`. Not established. The reduction is an equivalence
  under (H1)–(H3), and (H1) is unproved.
- That sub-problem 1's STATE clause, or Problem A, is closed or advanced.
- That the round-1 formula `-Q_0(delta D_X)Q_0` is correct in general. It is
  the `delta g = 0`, `N_chi = 0` instance only (F1).
- That the explicit cut-side term `{W, C_0}` is corpus-derived. It is
  **model-conditional**: the model is `P_e = M_e O_e`, which the corpus does
  not write. The corpus-anchored part is *state-independence of `W`*
  (`appH` L3596–3597, L3657–3659), hence the cancellation. Please check that
  any record keeps these two apart.
- That a tree-wide absence of `ω_prep` is established. Only the
  Darboux-lift-scoped absence is (`appH` L3602–3604, L3694–3696).
- That avenues 1's corpus adjacency (`appH` L7093–7113) can be consumed
  directly for route (b). `appH` L7113 says that chart uses
  `ass:dictionary`.

**What to re-check.**

1. **The F1 correction.** That `V = delta D_X + delta g` is the right object
   for the lifted side, and that claim row 4's two parts (form established /
   corpus identification taken as given) are correctly separated. In
   particular: I did **not** re-derive the corpus's `delta P` combination, and
   I did **not** claim the corpus's orbit-rotation `V` equals this edge's
   `V`.
2. **The F2 decision.** That Reading A is corpus-forced rather than merely
   convenient, and that **D6** genuinely exhibits the Reading-B failure. The
   teeth threshold is `r0 > 100 r` with `r = 1.36e-08` and `r0 = 1.80`; please
   confirm that is a fair non-vacuity margin rather than a tuned one.
3. **The model-conditional boundary.** Whether claim rows 6–9 and 11 are
   classified at the right strength, and whether the honesty limit in
   "Research and reasoning" §2 is stated strongly enough.
4. **The teeth controls.** `B0`, `B2`, `B3`, `B4`, `C2`, `C4b`, `D3`, `D6`,
   `D7`, `E1b` are the non-vacuity controls; the self-test fires all of them
   or their targets. Note that r1's control list named `D1b`, which does not
   exist in the r2 pack — the r2 equivalents are `D3` and `D6`.
5. **The self-test is not vacuous.** The first draft had five dead
   perturbations; the rewrite routes every perturbation through `build_cfg()`.
   Please confirm each of the 11 mutations changes a quantity the named check
   reads, rather than an unrelated one.
6. **The corpus probes.** Two probes need the whitespace-collapsed view
   ("Verification scripts"); a raw-byte re-run will read 0.
7. **The ledger record text.** It is supplied for the orchestrator; I have
   not written to `reports/ledger.md`. Please check it against the slug-record
   precedent at ledger L9952 and L9958 and confirm it consumes no ordinal.
8. **The DRAFT guard run.** The recorded block was run through
   `payload_kit.guards` in memory: CLEAN, 0 dead controls, closer count 1, no
   non-ASCII byte. The r1 block on the same config reports
   `['start', 'closer-count', 'process-language']`. Please confirm the
   `process-language` failure on the r1 block is what F9's marker line causes
   and that stripping it is sufficient, and confirm the `(H1)`–`(H4)`
   collision at `appH` L3735 is real by reading that line.

**Tooling.** `payload_kit.py selftest` passes (23 controls) but no kit
operation is applied; `citecheck.py` and `label_index.py` are not applicable
(no `\cite`, no new label). No build was run because no candidate bytes
exist; if a later round integrates, the full out-of-repo compile certificate
is a precondition, against the 325/326 baseline `total 1, > 2.0pt 0, max
0.245pt`.

**No label change** is made or requested. Problem A stays `OPEN` /
`CRITICAL PATH` / `PROGRAMME CONDITIONAL`. Spacetime and the metric remain
emergent.