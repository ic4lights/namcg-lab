# Proposal 356-problem-a-route-a-dictionary, round 1

Researcher agent. Repo `C:/Users/redgi/Projects/namcg-lab@gpu`, branch `local/gpu`, HEAD `2e84b73`.
Date 2027-01-02. Target: **Problem A, route (a)** — derivation of `ass:dictionary`.

---

## Result

**No new mathematics. A reproducible verification of the recorded critical-path obstruction, one
hidden-hypothesis correction inside the verification itself, a verified answer to the coordinator's
transfer question, and a target decision for the next package.** Stated plainly, because the
derivation-first directive (2026-11-20) requires it:

1. **The package does NOT advance a Problem A missing step.** It supplies none of the five named
   supplies of route (a), does not derive `ass:dictionary`, does not construct a Presentation-A
   carrier, does not produce a dynamical continuum limit, and does not derive the kinetic-sign datum.
   Problem A remains OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL. No status label is changed or
   proposed.

2. **Every mathematical content I derived is already recorded in the corpus.** This is the central
   finding and it is a negative finding about my own package, not about the manuscript:
   - the real 4-dimensional Lorentzian non-matching result is derived at appH L10472 by a
     characteristic-polynomial route (`N = \theta g \in \mathfrak{so}(g)`, `N^2 = -c`, constant term
     `-(\mathbf E\cdot\mathbf B)^2 \le 0 < c^2`); my CHECK 4 re-derives it by an independent
     trace/component route;
   - the equivalence `K = c g^{-1} \iff N^2 = -c` with `N = \theta g` **is appH L10472 verbatim**;
     my CHECK 11a verifies it for a generic invertible symmetric `g` rather than only for `g^2 = I`;
   - the orthogonal complex structure is **already named** at appH L10472 (`J := \hat\omega` with
     `\hat\omega^2 = -\mathbb I`) and appH L10479 ("for a Euclidean induced `g` an orthogonal complex
     structure gives `G \propto g`, but then `G` is Euclidean"); my CHECK 9a-9e/9g/11c/11d is a
     component-wise completion, not the discovery of the object;
   - the two-dimensional Lorentzian witness is **already recorded** at appH L10490 ("for `2m = 2` the
     relation can hold (`g_L = \mathrm{diag}(-1,1)`, `\theta = 2\epsilon` gives `K = -4g_L^{-1})`");
     my CHECK 9f reproduces it exactly at `a = 2`, including the number `-4`.

3. **What the package does add, and it is not nothing:**
   - **(a) Reproducibility of a critical-path no-go.** appH L11905 asserts "identities checked
     symbolically for generic `\Theta`" (clauses (i) and (iii)) and appH L10468 asserts "(symbolic and
     exact-rational checks)". No script in the repository reproduces them. This package makes 77
     checks reproducible from a single command, each paired with a control that can fail, and the
     harness itself is proved to have teeth. Any future package that claims to escape the kinetic-sign
     no-go must re-derive these identities; they are now mechanically checkable.
   - **(b) A hidden-hypothesis correction in the verification.** CHECKS 4, 9 and 10 of the script solve
     `K = \lambda g` where the corpus's matching condition is `K = \lambda g^{-1}`. Those coincide only
     when `g^{-1} = g`, true for every metric the script uses (`\eta`, `\eta_2`, `\delta`, all with
     `g^2 = I`) but a hypothesis nonetheless. CHECK 11a removes it by an exact identity valid for any
     invertible `g`. **The manuscript is correct; the gap was in the verification.**
   - **(c) A false-positive trap recorded.** `sp.solve` returns a SPURIOUS branch on the system
     `\Theta^T\Theta = \lambda\mathbb I` (CHECK 9d: `{t1=-t6, t2=t5, t4=-t3, \lambda=t3^2+t5^2+t6^2}`
     whose `(0,0)` entry is `t5^2+t6^2`, not `\lambda`). An agent using `solve` on this locus would get
     a wrong solution and could wrongly report the locus as non-trivial in the Lorentzian case. **No
     claim in this package rests on `solve` output**; every positive claim is verified by substitution.
   - **(d) Eleven defects diagnosed and fixed**, three of them in the recurring vacuous-control family
     that this pipeline has hit repeatedly (memory: `verify-pack-parameter-coverage`,
     `generator-join-guard-selftest`). Two of the three were caught only because a paired control
     existed; none was caught by reasoning alone.

4. **The coordinator's framing correction is CONFIRMED**, and the requested transfer analysis gives a
   NEGATIVE answer. Details in "Research and reasoning" §5 and "Decisions Taken" D3.

**Honest bottom line.** This package advances nothing on the missing step. What it does is (i) make the
obstruction that gates Problem A reproducible, (ii) remove a trap that would have produced a false
positive for anyone attacking the same locus, and (iii) record, with verified citations, that the
`S_\mathrm{matter}` origin-half route the coordinator proposed does **not** transfer to the carrier,
so that the next package is not sent down it. Under the derivation-first directive this belongs to the
deprioritized category, and I am submitting it as infrastructure plus a negative transfer result, not
as a derivation.

---

## Target and status

**Problem A: infrared dictionary** — `chapters/appH-microscopic-proofs.tex` L12-24, `\label{sec:status-A}`.

Verbatim ledger label (L15-17):

> `\paragraph{Ledger label.}`
> `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.`
> `Completion: PROGRAMME CONDITIONAL.`

Verbatim original target (L17-22):

> `The target is the Problem~A item of Section~\ref{sec:ch17-done}: Assumption~\ref{ass:dictionary}`
> `derived, or the chains of the other critical-path problems re-derived without invoking it. Neither`
> `is achieved; the general matrix-to-modular map, a sub-problem of the second for the chains that use`
> `the algebra of Definition~\ref{def:rhoD}, remains unproved.`

Matching Chapter 17 item (`chapters/ch17-agenda.tex` L722-724, inside `sec:ch17-done`):

> `Problem~A: Assumption~\ref{ass:dictionary} is derived, or`
> `the chains of the other items are re-derived without`
> `invoking it. Renaming the same map does not meet this item.`

**Discharge classification: PROGRAMME-CONDITIONAL, not DERIVED.** Per ch17 L716, "`DERIVED` means no
remaining assumed premise in the claimed chain". `ass:dictionary` remains assumed, so nothing in this
package changes that.

**Dependencies (re-derived from current sources, not from the frontier file).**

- ch17 L689-694: `Problems~A and~E are not placed in this sequence.` … `A derivation of B or F still
  invokes Assumption~\ref{ass:dictionary} is DERIVED only after Problem~A is.` So A gates the DERIVED
  label of B and F, and A is itself outside the dependency sequence — it may be attacked at any point.
- appH L11127-11142 (Problem G): missing step (i), the identification of a Presentation-A boundary cut
  with `\partial M`, "is gated by Problem~A"; missing step (iii) is "gated upstream by missing
  step~(i)". The paragraph heading at L11141 reads `Missing step (i) is gated by Problem~A: the
  dependency structure of the cut / \(\partial M\) identification`.
- **Discrepancy flagged, per instruction.** The dispatch's qualification is confirmed by the sources:
  ch17 L689-694 places **E outside** the sequence alongside A, so E is *not* gated by A; and the
  dependency enumeration at ch17 L668-687 begins at D1, and **no source states that D1 is gated by A**.
  The gating edge A → {DERIVED label of B, F; Problem G missing step (i)} is what the sources support.
  I did not read `reports/graph/frontier.yaml` (6.8 MB, per instruction); no claim here depends on it.

**Other critical-path problems, current status** (re-derived from the problem-ledger appendix headers):
B OPEN / CRITICAL PATH (L4746), C OPEN / CRITICAL PATH (L8158), D OPEN / CRITICAL PATH (L8394),
E OPEN / CRITICAL PATH for the matrix-derived label (L9442), F OPEN / CRITICAL PATH (L9695),
G OPEN / CRITICAL PATH (L10993), N OPEN / CRITICAL PATH for the matrix-derived label (L11684).
H (L11245), I (L11371), J (L11516) carry no CRITICAL PATH header in the ranges I read.

---

## Source reading

**Digest + targeted reads.** Not a full scan.

- `scratch/digest.md`: head `2e84b73d4fcb478ee0563928455c0e1544c9518d`, tree-hash `9b83d3c316dc8033`,
  chapters-hash `2af740e5b9dde2c9`, 30 files, `dirty-chapters: no`, no duplicate labels. Per memory
  (`make-digest-check-vacuous`) `DIGEST CURRENT` is not evidence of freshness on a permanently-dirty
  tree, so I re-hashed every citation by exact substring test instead of trusting the digest:
  `check_anchors_356_r1.py`, **83/83 anchors OK**, and `check_coordinator_cites_356_r1.py`,
  **22/22 coordinator citations verified**. Both suites re-run green at the end of this round.
- Read in full or in the ranges cited: the Problem A ledger entry (appH L10-39), the Problem A missing
  step and supply verdicts (appH L4718-4740, with L4740 read in its entirety — 6894 characters, in
  four chunks), the tree-level quartic transfer (appH L3206-3234), the selection paragraphs
  (appH L9345-9362), the four-coordinate / leaf-dimension statements the no-go depends on
  (appH L10460-10521, with L10460-10483 read verbatim this round), the kinetic-sign no-go
  (appH L11898-11911), the Problem E ledger header (appH L9438-9449), `def:matrix-coords-ext` and
  `ass:dictionary` (`chapters/ch03-matrix-action.tex` L186-260, L361-386, and L204-221 verbatim this
  round), `eq:g-from-e` (`chapters/ch04-vierbein-emergence.tex` L150-179), and the Chapter 17
  dependency and completion passages (L655-764).
- `reports/graph/a-closure-audit-20261227.md` read in full (239 lines).
- **Unreadable / not read:** `reports/graph/frontier.yaml` (6.8 MB, excluded by instruction). No file
  was unreadable for any other reason.
- **No manuscript file was modified.** `git status --porcelain` before and after this round shows only
  ` M reports/graph/frontier.yaml`, `?? proposals/356-problem-a-route-a-dictionary/`,
  `?? reports/deep-mode-20270102.md`, `?? reports/graph/a-target-and-obstruction-class-20270102.md`
  — all four pre-existing at dispatch and none written by me.

---

## Research and reasoning

### 1. The gating relation, re-derived

Route (a) of the Problem A missing step decomposes into five named supplies plus one further content
(appH L4740, verbatim):

> `Route~(a) of the missing step above decomposes into five named supplies, plus one further content of`
> `Assumption~\ref{ass:dictionary}: the Hilbert space, the Weyl map, the continuum limit, the error at`
> `each order in \(\Theta\), and the Presentation-A carrier of \(\Phi^I{}_A\) with its left action in`
> `Equation~\eqref{eq:Dmu-Phi}.`

The "further content" is the second clause of `ass:dictionary`
(`chapters/ch03-matrix-action.tex` L374-377):

> `Under this dictionary the quadratic commutator term`
> `in~\eqref{eq:Smatrix} is required to generate the kinetic term`
> `in~\eqref{eq:Smicro}, including its sign in the signature`
> `\((-,+,+,+)\); this is a matching condition, not an established result.`

The matching target is the **background** metric: `eq:Smicro`
(`chapters/ch03-matrix-action.tex` L239-241) is
`\int\mathrm{d}^4x\,\sqrt{-g^{(0)}}\,[\,-\,g^{(0)\mu\nu}(D_\mu\Phi)^\dagger D_\nu\Phi - V(\Phi^\dagger\Phi)\,]`,
contracted with `g^{(0)}`, and L249-252 records that "that the matrix action of Presentation~A
reproduces this sign is part of the unproved dictionary". The transfer tensor is
`K^{\mu\nu} = \Theta^{\alpha\mu}g_{\alpha\beta}\Theta^{\beta\nu}` (appH L10466;
`chapters/ch03-matrix-action.tex` L208), and `chapters/ch03-matrix-action.tex` L216-217 records the
condition whose failure is the obstruction:

> `four-dimensional leaf and a real Lorentzian \(g\), \(K^{-1}\) is`
> `nowhere proportional to \(g\), for every \(D\ge4\)`

`K^{-1} \propto g \iff K \propto g^{-1} \iff K = \lambda g^{-1}`. **This is the equation CHECKS 4/9/10
of my script must solve, and it is not the same as `K = \lambda g` unless `g^2 = I`** (§4 below).

The gating edge itself: appH L4735 records that route (b) "would re-derive the chains of the other
critical-path problems without it", and ch17 L692-694 makes the DERIVED label of B and F conditional on
A. appH L11127-11142 makes Problem G's missing step (i) gated by A. So A is upstream of the DERIVED
label of the whole matrix-derived scope.

### 2. The obstruction state, as the integrated text actually records it — corrected

The dispatch's original framing ("five supplies that all carry recorded obstructions") is **wrong**, and
the coordinator's correction is **right**. The corpus distinguishes four different verdict types, and
only one of them is an obstruction:

| Supply | Verdict type | Verbatim src |
|---|---|---|
| 1. Hilbert space | **construction gap** | appH L4740: "the Hilbert-space and Weyl-map data are recorded as realizations on \(L^2(\mathbb R^2)\) rather than as constructions from the matrix integral itself" |
| 2. Weyl map | **selection gap** | appH L4740: "the Weyl ordering being recorded as a two-parameter family of equivalences that closedness with respect to the matrix trace does not select" |
| 3. Continuum limit | **corpus absence, with an explicit no-go disclaimer** | appH L4740: "The continuum limit is supplied only kinematically" … "so that verdict is an absence over the integrated corpus and not a proof that no dynamical continuum limit exists" |
| 4. Error at each order in `\Theta` | **range gap** | appH L4740: "the recorded error statements do not extend beyond order \(\Theta^2\) for generic nonconstant \(\Theta\)" |
| 5. Presentation-A carrier | **obstructed** (the only one) | appH L4740: "The fifth supply is obstructed on a different basis in each class, and the two records are not one theorem." |
| + kinetic-sign datum | **bounded no-go** | appH L11905: "not derivable within this transfer class on real data and is a datum, free in sign for every class member" |

Supplies 1-4 are therefore **UNSUPPLIED, not obstructed** — selection and construction gaps, not
impossibility theorems. The coordinator's claim (i) is verified.

The fifth supply has two recorded bases, and appH L4740 is explicit that "the two records are not one
theorem":

- **Rank-4 background (left-action half).** Under (H1) unital symbol map preserving the product with
  star remainders carrying "at least one derivative on each factor", (H2) product-level consumption,
  (H4) `\operatorname{Pf}\Theta \ne 0`, and (H3) with the remainder exact or of derivative type: "the
  left-action half is a derivation of unattainability: it is realizable only where \(A(x)=0\)". The
  mechanism: `C_k = \Theta_{kl}A^l`, `\operatorname{Pf}\Theta = \ell^2 r^2 \ne 0` on `\Omega`, so
  `\Theta^{\sharp}` is invertible and `C_k = 0` forces `A(x) = 0`. Scoped: "the failure carries no
  semiclassical suppression and survives \(r\gg\ell\)" is scoped to the rank-4 background and to the
  recorded isotropy identity `\Theta(v)^{\mathsf T}\Theta(v) = \ell^2(v_2^2+v_3^2)\,\mathbb 1`, "an
  identity that `\operatorname{Pf}\Theta\ne0` does not imply".
- **Constant-`\Theta` Abelian class.** "records the printed left action as exactly incompatible with
  that class, the mismatch being a right-action product no commutator produces."

Two escapes are named at appH L4740, **with costs**:

1. "a realization that is not unital or does not preserve the product lies outside (H1), and dropping
   product preservation forfeits the product-level matching content of Assumption~\ref{ass:dictionary}
   because Equation~\eqref{eq:Smicro} is built from products";
2. "a remainder that could carry a multiplication part lies outside the first two cases of (H3) and is
   **unspecified rather than excluded**. Under the third case of (H3) the same half is not supplied by
   anything in the integrated corpus; **that is a corpus-absence claim and not a theorem**, and the two
   conclusion types are not interchangeable."

### 3. Entry-point determination, and the transfer question answered

The dispatch asked me to find "a source-named entry point not already covered by one of the five
obstructed supplies", and the coordinator asked specifically whether the `S_\mathrm{matter}` origin-half
material at appH L9351-9359 transfers to the carrier. **All four of the coordinator's citations are
verified verbatim** (`check_coordinator_cites_356_r1.py`, 22/22; the four are claims C3a-C3c, T1-T3,
K1-K5 in that script). appH L9352 verbatim:

> `At tree level nothing fixes this slice: the matter term \(S_{\mathrm{matter}}\) of Equation~\eqref{eq:Smatrix}`
> `is a symbolic placeholder that has never been specified, and lifts of Equation~\eqref{eq:Smatrix} to the`
> `bifundamental of Equation~\eqref{eq:Smicro} in which \(\Phi\) enters only through commutators are`
> `invariant under \(\Phi\mapsto\Phi+\kappa\,\mathbb I\), a symmetry that forbids any potential, whereas`
> `the lift of Equation~\eqref{eq:Smicro} with \(D_\mu\Phi=\partial_\mu\Phi-iA_\mu\Phi\) acting on the`
> `\(I\) index, and the bridge of Assumption~\ref{ass:dictionary}, are not shift-covariant, and`
> `Equation~\eqref{eq:V} is not shift-invariant; every local \(W(X)\) assigned in Presentation~B is`
> `therefore an added datum rather than an output of Equation~\eqref{eq:Smatrix}.`

**The transfer does NOT hold. I say so plainly, per the coordinator's own instruction that a transfer
which does not hold is a negative result worth recording.** Three independent reasons, each with a src:

- **(R1) The material is about a different object.** appH L9349 closes the selection paragraph with
  "nothing in this paragraph closes Problem~D, Problem~D1, or Problem~A", and L9359/L9360 repeat the
  disclaimer. The slice in question is the `(c_3,c_2,c_1,c_0)` slice of `eq:V` — Higgs-potential
  **slice selection**, not the dictionary and not the carrier.
- **(R2) L9352 itself records that specifying `S_\mathrm{matter}` does not remove the obstruction.**
  The same sentence that calls `S_\mathrm{matter}` unspecified also records that commutator-only lifts
  are invariant under `\Phi\mapsto\Phi+\kappa\mathbb I` whereas "the lift of
  `eq:Smicro` with `D_\mu\Phi=\partial_\mu\Phi-iA_\mu\Phi` … and the bridge of
  `ass:dictionary`, **are not shift-covariant**". That is a structural incompatibility between the left
  action and any commutator-produced lift, and it survives the specification of the matter sector.
- **(R3) Both halves converge on one obstruction.** The origin half's corpus absence and the
  left-action half's recorded incompatibility ("a right-action product no commutator produces", appH
  L4740) are the same statement seen from two sides: **the left action of `eq:Dmu-Phi` is not produced
  by any commutator.** Supplying `S_\mathrm{matter}` would fill the origin half's *corpus* gap and
  leave R2 untouched.

**Target decision for 356 (asked for explicitly, with src).** Of the two routes the coordinator
offered, the **left-action half at the rank-4 background** is the right target, and within it the
source-named unexcluded entry point is the **(H3)-third case**:

- src appH L4740: "a remainder that could carry a multiplication part lies outside the first two cases
  of (H3) and is **unspecified rather than excluded**";
- src appH L4740: "Under the third case of (H3) the same half is not supplied by anything in the
  integrated corpus; **that is a corpus-absence claim and not a theorem**".

The origin-half route is rejected as a *target* for two reasons: it is a **supplied-input** route, which
CLAUDE.md rule 3 bars from closing a problem (the coordinator said this too, and I confirm it), and R2
above shows it does not reach the obstructed half. `ass:frame-lock` ("remains an unexcluded mechanism",
appH L4740) is recorded as bearing on the Goldstone-eaten-by-a-connection mechanism, not on the carrier.

**One observation I could NOT establish, recorded as such.** appH L4740 presents the two escapes as
distinct. My reading is that they are linked: (H1) admits star remainders only "in the recorded form in
which every star term carries at least one derivative on each factor", so under (H1) the symbol of
`[\hat X_\mu,\Phi]` carries at least one derivative on `\Phi` and can produce no pure-multiplication
term in `\Phi`; the left action requires `i\Theta_{\mu\nu}A^\nu\Phi`, which carries **zero** derivatives
on `\Phi`. Hence a remainder "that could carry a multiplication part" in (H3) is available only by
leaving (H1)'s grading, i.e. the two escapes coincide and the (H3)-third case inherits the recorded
(H1) cost. **I did not derive this.** It rests on reading (H1)'s grading statement as a derivative count
and on appH L4740's own record that "the `A`-linear map is forced to be a **derivation** of the product"
— a derivation has no multiplication part by definition, so the corpus already contains the conclusion.
Classified **conjecture / text-level cross-read**, not established. It is recorded here only so the next
package does not re-derive it from scratch, and it must not be cited as a result.

### 4. The verification: what was checked, and the one correction

`verify_356_r1b.py`, 77 checks, **rc=0, ALL CHECKS PASS**, wall 16.2 s under a 540 s cap.

Reproduced from the corpus, all verified by substitution or exact-rational arithmetic with paired
controls that can fail:

- **CHECK 0** (appH L11905 (iii)): `\mathrm{pf} = E^i b_i` with `E^i = \Theta^{0i}`,
  `b_i = \tfrac12\epsilon_{ijk}\Theta^{jk}`; `\mathrm{pf}^2 = \det\Theta`. Sign convention recorded:
  with `E_i = \Theta_{0i}` one has `\mathrm{pf} = -E_i b_i`, and the identity the corpus uses is
  `\mathrm{pf}^2`.
- **CHECK 1** (appH L11905 (i)): `K_\eta = \Theta^T\eta\Theta` symmetric; coefficient chain
  `\tfrac12(2\pi)^{-2} = 1/(8\pi^2)` (appH L3218).
- **CHECK 2** (appH L3227 "The tensor `K` is congruent to `\eta`, with one negative and three positive
  eigenvalues"): signature `(-,+,+,+)` on 10/10 random real non-degenerate `\Theta`; rank-2 `\Theta`
  gives `\det K = 0` (the degenerate case recorded at L11905 (iii)).
- **CHECK 3** (appH L11905 (iii)): `(K^{-1})_{00} = |b|^2/\mathrm{pf}(\Theta)^2`, residual exactly 0
  symbolically; `K^{00} = \sum_i(\Theta^{0i})^2` (appH L10490).
- **CHECK 4**: the real 4-dimensional Lorentzian matching locus is `{0}`, by
  `\operatorname{tr}(B^2) = -2\sum_{i<j}(B^{ij})^2 \le 0` against
  `\operatorname{tr}(|\epsilon|^2\delta - \epsilon\epsilon^T) = 2|\epsilon|^2 \ge 0`. **This is an
  independent route to the result recorded at appH L10472 and L11905 (ii).**
- **CHECK 5** (appH L11905 (ii)): the complex locus is the (anti-)self-dual class, `\ast^2 = -1` on
  Lorentzian 2-forms so no real (A)SD 2-forms exist; family members are eigen-2-forms of `\ast` with
  eigenvalue in `\{+i,-i\}`; `c \ne \pm i` leaves a nonzero residual.
- **CHECK 6/8** (the R2 variant): `K_E = -\Theta^2` positive definite on 10/10 random real
  non-degenerate `\Theta`; the pointwise chain identity "direct contraction == K-tensor contraction"
  verified on a 6561-point grid for **both** the printed `\eta` contraction and the R2 `\delta`
  contraction, with non-vanishing teeth (`\max|\text{integrand}| = 1.334\times10^1`, so an `allclose`
  against zeros is not vacuous).
- **CHECK 7** (appH L3228-3229): the energy criterion and Cauchy interlacing — the spatial block of
  `K'` has `\ge 2` positive eigenvalues in all 40 random frames; `\sigma = +1` energy not bounded below
  in 40 frames; constant-block `K` gives `K(w,w) > 0` on 200 sampled `\eta`-timelike `w` and no random
  Lorentz frame with `K'^{00} < 0` in 30 samples.
- **CHECK 9/11** (the locus classification): see §4a.

#### 4a. The locus results, and why they are reproductions rather than discoveries

The corpus's matching condition is `K = \lambda g^{-1}`. **CHECK 11a establishes the exact identity**

```
g * ( Theta^T g Theta - lam g^{-1} )  =  -(( g Theta )^2 + lam I)
```

valid for a generic invertible symmetric `g` and any antisymmetric `\Theta`, by two lines using only
`\Theta^T = -\Theta`:

```
Theta^T g Theta = lam g^{-1}
  <=>  -Theta g Theta = lam g^{-1}          (Theta^T = -Theta)
  <=>   Theta g Theta = -lam g^{-1}
  <=>   Theta g Theta g = -lam I            (right-multiply by g)
  <=>   (Theta g)^2 = -lam I.
```

Since `g` is invertible the two equations have the **same solution set**. This is appH L10472's
`N = \theta g \in \mathfrak{so}(g)`, `N^2 = -c`, verified rather than discovered. (Left- and
right-multiplication both give `-cI` on the locus, so `(g\Theta)^2 = -\lambda I` holds too; the script
verifies the right-multiplication form, which is the corpus's.)

Consequences recorded:

- **CHECK 11c**: `v^T\Theta^2 v = -|\Theta v|^2` identically, so `\Theta^2` is negative semidefinite
  and `(g\Theta)^2 = -\lambda I` with `g = I` forces `\lambda \ge 0`.
- **CHECK 11d + 9a-9e**: on the 4-dimensional **Euclidean** locus (`g = \delta`) the complete solution
  set is `\Theta = \sqrt{\lambda}\,J` with `J` an **orthogonal complex structure** (`J^2 = -I`,
  `J^TJ = I`), `\lambda \ge 0`. A 2-parameter family `J = R J_0 R^T` (`R` a rotation in the planes
  (0,2) and (1,3)) is verified, and a control verifies it is **not** Lorentzian-orthogonal — the
  signature is load-bearing. appH L10479 already records the Euclidean side ("an orthogonal complex
  structure gives `G \propto g`, but then `G` is Euclidean"); what is added is the `\lambda \ge 0`
  bound and the exactness of the family, derived from the corpus's own equation rather than exhibited.
- **CHECK 9f**: the 2-dimensional **Lorentzian** locus is non-trivial, `\Theta = [[0,a],[-a,0]]` giving
  `K = -a^2\eta_2`, i.e. `\lambda = -a^2 < 0`. At `a = 2` this is exactly appH L10490's recorded
  `g_L = \mathrm{diag}(-1,1)`, `\theta = 2\epsilon`, `K = -4g_L^{-1}`. A control verifies that the
  corresponding rank-2 `4\times4` `\Theta` is **not** a 4-dimensional Lorentzian solution — the
  dimension is load-bearing, which is appH L10490's "forces `2m \le 2`".
- **CHECK 9g/9g' (the 2×2 lemma)**: for `J_c = [[0,-1],[1,0]]`,
  `J_c^T g_2 J_c - g_2 = [[c_g - a_g,\,-2b_g],[-2b_g,\,a_g - c_g]]`, so `J_c`-invariance forces
  `b_g = 0`, `c_g = a_g`: `g_2` is a multiple of the identity, hence **definite**. Run on both
  `J`-invariant 2-planes of `\mathbb R^4`, the signature entries of any nondegenerate `J`-invariant form
  are both **even**, so Lorentzian `(1,3)` cannot occur. **This is a component-wise route to the same
  conclusion appH L10479 and L10490 record by a determinant/leaf-dimension route.** The conclusion is
  recorded; the component-wise mechanism is not stated in the corpus.
- **CHECK 10**: on the locus, `Q = \Theta^T\Theta` satisfies `QgQ = \lambda^2 g` and
  `\det Q = \mathrm{pf}(\Theta)^4` (measured: `\det Q = (t_1t_6 - t_2t_5 + t_3t_4)^4`). **The
  off-locus control (10d) demonstrably fails**: residual `[0,0] =
  (t_1t_4-t_3t_6)^2 + (t_1t_5+t_2t_6)^2 + (t_2t_4+t_3t_5)^2 \ne 0`. This control is what caught my own
  error of asserting `QgQ = \lambda^2 g` as a generic identity; it holds only **on the locus**.

#### 4b. The correction the package actually makes

CHECKS 4, 9 and 10 as first written solve `K = \lambda g`. The corpus's condition is `K = \lambda
g^{-1}`. These coincide **iff `g^{-1} = g`**, which holds for `\eta = \mathrm{diag}(-1,1,1,1)`,
`\eta_2 = \mathrm{diag}(-1,1)` and `\delta = I` — every metric the script uses — but it is a hypothesis,
and an unrecorded hypothesis on the equation being solved is precisely what the gatekeeper is told to
look for. CHECK 11a removes it. **No verified result changes**, because every `g` in the script
satisfies `g^2 = I`; the value of the correction is that the script no longer carries an unstated
precondition, and that the equivalence with appH L10472 is now explicit.

### 5. Answer to the coordinator's course correction

| Coordinator claim | Verdict | src |
|---|---|---|
| Most supplies are UNSUPPLIED, not obstructed | **CONFIRMED** | appH L4740 (table in §2 above) |
| appH L4740 explicitly disclaims no-go status for the continuum limit | **CONFIRMED verbatim** | "an absence over the integrated corpus and not a proof that no dynamical continuum limit exists" |
| Hilbert-space / Weyl-map data are "realizations on `L^2(\mathbb R^2)` rather than as constructions from the matrix integral itself" | **CONFIRMED verbatim** | appH L4740 |
| Weyl ordering is "a two-parameter family of equivalences that closedness with respect to the matrix trace does not select" | **CONFIRMED verbatim** | appH L4740 |
| An entry point exists for the origin half of the carrier | **CONFIRMED as a corpus fact** | appH L4740 "The origin half of the carrier has no candidate specified in the integrated corpus"; appH L9352 "`S_{\mathrm{matter}}` … is a symbolic placeholder that has never been specified"; appH L9359 "none of the listed data, if specified, is excluded from realizing the slice" |
| Specifying `S_\mathrm{matter}` is a supplied input and does not close Problem A | **CONFIRMED** | CLAUDE.md rule 3; appH L9349/L9359/L9360 disclaimers |
| **Does the matter-sector material transfer to the carrier origin?** | **NO — the transfer does not hold** | reasons R1-R3 in §3 above |

One transcription error of mine was found and corrected during this verification: I had quoted
`-\mathrm iA_\mu\Phi` where the source reads `-iA_\mu\Phi` (appH L9352). The substantive claim is
unaffected; the citation script was patched (`patch_cites_T2b.py`) and re-run to 22/22.

---

## Claim classification

| # | Claim | Class |
|---|---|---|
| C1 | `\mathrm{pf} = E^ib_i`, `\mathrm{pf}^2 = \det\Theta`; `K_\eta` symmetric; `\tfrac12(2\pi)^{-2} = 1/(8\pi^2)` | **established identity** (corpus appH L11905 (i),(iii), L3218; verified) |
| C2 | `K_\eta` has signature `(-,+,+,+)`; `(K^{-1})_{00} = \|b\|^2/\mathrm{pf}^2`; `K^{00} = \sum_i(\Theta^{0i})^2` | **established identity** (appH L3227, L11905 (iii), L10490; verified 10/10 numeric + symbolic) |
| C3 | The real 4d Lorentzian matching locus `K = \lambda g^{-1}` is `\{\Theta = 0\}` | **established** — recorded at appH L10472, L11905 (ii), ch03 L216-217; my CHECK 4 is an **independent re-derivation**, not new |
| C4 | The complex locus is the (anti-)self-dual class, `\ast^2 = -1`, no real (A)SD 2-forms | **established** (appH L11905 (ii); verified) |
| C5 | `K = \lambda g^{-1} \iff (\Theta g)^2 = -\lambda I`, exact for any invertible `g` | **established identity — already recorded at appH L10472** (`N = \theta g`, `N^2 = -c`); CHECK 11a verifies the equivalence for generic `g` |
| C6 | `v^T\Theta^2v = -\|\Theta v\|^2`, hence `\lambda \ge 0` on the Euclidean locus | **established identity** (verified) |
| C7 | The complete 4d Euclidean locus is `\{\sqrt\lambda J : J` orthogonal complex structure`, \lambda \ge 0\}` | **established**; the orthogonal complex structure is **already named** at appH L10472/L10479. Added: the `\lambda\ge0` bound and exactness, derived from the corpus equation |
| C8 | The 2d Lorentzian locus is non-trivial; `a=2` gives `K = -4g_L^{-1}` | **established — already recorded at appH L10490**; CHECK 9f **reproduces** it including the number `-4` |
| C9 | 2×2 lemma: `J_c`-invariance of a nondegenerate `g_2` forces `g_2 \propto I`, hence definite; both-even signature entries exclude `(1,3)` | **established identity**; the **conclusion** is recorded (appH L10479, L10490), the **component-wise mechanism** is not stated in the corpus |
| C10 | On the locus `QgQ = \lambda^2g` and `\det Q = \mathrm{pf}(\Theta)^4`; these FAIL off the locus | **established identity, locus-restricted** (CHECK 10d is the control that enforces the restriction) |
| C11 | `sp.solve` returns a spurious branch on `\Theta^T\Theta = \lambda I` | **established tooling finding** (measured, CHECK 9d). No claim in this package uses `solve` output |
| C12 | Supplies 1-4 are construction/selection/range gaps, not impossibility theorems | **established by citation** (appH L4740, verbatim, 22/22 verified) |
| C13 | The `S_\mathrm{matter}` origin-half route does not transfer to the carrier | **interpretive judgement from verified citations** (R1-R3). Not a theorem; the underlying citations are established |
| C14 | The (H3)-third case is the source-named unexcluded entry point for the left-action half | **established by citation** (appH L4740, verbatim); the corpus itself grades it "a corpus-absence claim and not a theorem" |
| C15 | The two named escapes coincide via (H1)'s derivative grading | **CONJECTURE / text-level cross-read. NOT established. Do not cite as a result.** (§3 above) |
| C16 | This package advances a Problem A missing step | **FALSE — stated explicitly and not claimed anywhere in this proposal** |

---

## Proposed changes

**None. No manuscript file is modified, and no manuscript text change is proposed.**

Reason, stated so the gatekeeper can check it rather than take it on faith:

1. **No error was found in the corpus.** Every identity I checked reproduces. Three specific
   cross-checks of statements that could have conflicted all agree: ch03 L216-217 ("`K^{-1}` is nowhere
   proportional to `g`"), appH L10472 ("`K = c\,g^{-1}`") and appH L11905 (ii) ("nowhere proportional to
   `g^{(0)\mu\nu}`") are the same condition, since `K^{-1}\propto g \iff K \propto g^{-1}`. appH L10490's
   recorded witness `K = -4g_L^{-1}` reproduces from my independent 2d computation.
2. **The one correction (the `g^2 = I` coincidence) is a property of my script, not of the manuscript.**
   It belongs in the proposal folder, not in `chapters/`.
3. **The `sp.solve` finding is a tooling caution**, likewise not manuscript content.
4. CLAUDE.md: "A change must be the smallest text that accurately records the result." There is no new
   result to record.

**Stale passages elsewhere: none found.** I checked every passage this package cites (the 83-anchor
suite) against the current tree and all 83 occur verbatim on the stated line.

**Optional, not recommended.** appH L11905 asserts "identities checked symbolically for generic
`\Theta`" and appH L10468 asserts "(symbolic and exact-rational checks)" without a reproducible source.
A pointer to a verification script could be added, but scripts live in `scratch/` (git-ignored) or in
the proposal folder per CLAUDE.md, so a manuscript pointer would have no stable target. I recommend
against it and record it only so the option is visible.

---

## Verification scripts

All under `proposals/356-problem-a-route-a-dictionary/`. All LF (CR=0); the `.tex` CRLF rule does not
apply to proposal-folder Python and no `.tex` file was touched.

### Reproduction pack

Exact re-run commands (run from the repo root). Every run is capped.

```
python -I scripts/run_capped.py --timeout 540 -- python -I proposals/356-problem-a-route-a-dictionary/verify_356_r1b.py
python -I scripts/run_capped.py --timeout 300 -- python -I proposals/356-problem-a-route-a-dictionary/check_anchors_356_r1.py
python -I scripts/run_capped.py --timeout 300 -- python -I proposals/356-problem-a-route-a-dictionary/check_coordinator_cites_356_r1.py
```

Expected invariant output — **these are the numbers to check before re-deriving anything**:

| Script | Expected final line | Expected invariants |
|---|---|---|
| `verify_356_r1b.py` | `ALL CHECKS PASS`, `run_capped: rc=0` | `checks run: 77`; `wall` ~16 s. Line 1 of the output is `[FAIL] control: HARNESS TEETH: always-true predicate must be reported` — **this is the expected output of the teeth demonstration**, not a failure: `must_fail` is deliberately called with an always-true predicate, correctly reports it, and the next line `[PASS] must_fail harness has teeth (always-true predicate is reported)` confirms the harness fires and rolls the deliberate failure back. REPAIR-1c' residual `= -s1**2`; REPAIR-1d' residuals `['s2*t2', 's2*t1', '0']`; REPAIR-1b' `residual[0,1] = 2*t1**2`; CHECK 9d `(0,0)` entry `t5**2 + t6**2` vs `\lambda` `t3^2+t5^2+t6^2`; CHECK 9c control `(0,0)` entry `133/8` vs `\lambda` `1991/144`; CHECK 10c `\det Q = (t1*t6 - t2*t5 + t3*t4)**4`; CHECK 10d' `residual[0,0] = (t1*t4 - t3*t6)**2 + (t1*t5 + t2*t6)**2 + (t2*t4 + t3*t5)**2`; CHECK 8 `\max\|integrand\| = 1.334e+01`; CHECK 7 constant-block `K` diag `[1.0, -1.0, 1.0, 1.0]` |
| `check_anchors_356_r1.py` | `ALL ANCHORS OK` | `anchors checked: 83`; exit 0 |
| `check_coordinator_cites_356_r1.py` | `ALL COORDINATOR CITATIONS VERIFIED` | `claims checked: 22`; exit 0 |

Captured outputs on disk: `verify_356_r1b.out` (current, rc=0), `verify_356_r1.out` (the **original**
run, rc=1, wall 1.8 s, crash at line 244 — retained unmodified for auditability).

**Capped / non-terminating runs: none.** No run approached its cap; the longest was 17.0 s wall against
a 540 s cap. No background work was launched and none is live. The only run excluded from this package
is the original `verify_356_r1.py`, which terminated with `rc=1` (a `TypeError`, not a timeout).

### File inventory (sha1 prefixes, at the time of writing)

| File | Bytes | Role |
|---|---|---|
| `verify_356_r1.py` | 20194 | **original, unmodified** (sha1 `20720bd019fba588…`), kept for auditability |
| `verify_356_r1.out` | 2021 | original captured output, rc=1 |
| `verify_356_r1b.py` | 40900 | revised script, 77 checks |
| `verify_356_r1b.out` | current | rc=0, ALL CHECKS PASS |
| `check_anchors_356_r1.py` | 11021 | 83 exact-substring citation anchors |
| `check_coordinator_cites_356_r1.py` | 7614 | 22 coordinator claims |
| `patch_anchors_356_r1.py` | 4243 | **v1, ABORTED at its own `compile()` guard, wrote nothing** |
| `patch_anchors_356_r1b.py` | 4676 | v2, landed (10 replacements) |
| `patch_cites_T2.py` | 2130 | **malformed, never run** (see defect D13) |
| `patch_cites_T2b.py` | 2269 | landed |
| `patch_verify_r1b.py` | 12443 | BUG 1 + BUG 2 + BUG 3 repairs |
| `patch_verify_r1b_bug4.py` | 3153 | Matrix-iteration fix (2 sites) |
| `patch_verify_r1b_bug5.py` | 5998 | CHECK 8 grid/einsum fix |
| `patch_verify_r1b_round3.py` | 5924 | defects D6, D7, D8 |
| `patch_verify_r1b_round4.py` | 4808 | defect D9 |
| `patch_verify_r1b_round5.py` | 8346 | CHECK 11 addition (defects D11, D12 in its own guards) |

Every patch carries: anchor-exactly-once, `edited != original` asserted **before** any battery runs,
no-BOM, a `compile()` syntax guard **before** the write, and post-write marker presence/absence.

### Defect inventory

**Given by the dispatch, both confirmed by measurement before fixing:**

- **BUG 1 (vacuous control — the important one).** CHECK 1's `must_fail` asserted that a symmetric
  perturbation of `\Theta` breaks the symmetry of `K`. It cannot: `M^T\eta M` is symmetric for **every**
  `M`, so `K`-symmetry carries no information about the antisymmetry of `\Theta`. Measured: the
  residual simplifies to the zero matrix for both a diagonal symmetric perturbation and a purely
  spatial one. **Fixed** by (i) REPAIR-1a/1a', which *demonstrate* the fact that made it vacuous,
  (ii) REPAIR-1b/1b', a control on the symmetry of the contraction **form**, which can and does fail
  (`residual[0,1] = 2t_1^2`), and (iii) **relocation into CHECK 4**, the check whose component
  decomposition actually *consumes* antisymmetry: REPAIR-1c/1c' (`(00)` residual `-s_1^2`) and
  REPAIR-1d/1d' (`(0i)` residuals `['s_2t_2','s_2t_1','0']`). **The relocated controls were measured
  failing**, which is the positive control the dispatch required.
- **BUG 2 (crash at line 244).** `E4[perm[0]][perm[1]][perm[2]][perm[3]] = …` raised
  `TypeError: 'int' object does not support item assignment`: the construction had 3 nesting levels
  where 4 are needed. **Fixed at the construction** (four nested comprehensions), index expression
  unchanged, plus a REPAIR-2 check that all four index levels are lists, `E4[0][1][2][3] == 1`,
  `E4[0][1][3][2] == -1`, and every repeated-index slot is `0`.

**Found by me, latent in the original `verify_356_r1.py` and never reached because it crashed at line 244:**

- **BUG 3** `"K%dd" % (str(i)+str(j))` → `TypeError: %d format: a real number is required, not str`.
- **BUG 4** sympy 1.14.0 iterates a `Matrix` as **flattened scalars**
  (`[type(x).__name__ for x in sp.eye(3)][:5] == ['One','Zero','Zero','Zero','One']`), so
  `np.array([[float(x) for x in row] for row in Matrix])` → `TypeError: 'One' object is not iterable`.
  Two sites (r1b lines 500, 539; **original r1 lines 390, 429**). Fixed with `.tolist()` +
  `dtype=float`; post-control confirms `K_cb` diag `[1.0,-1.0,1.0,1.0]`.
- **BUG 5** CHECK 8: `df = -grid * f` → `ValueError: operands could not be broadcast together with
  shapes (9,9,9,9,4) (9,9,9,9)`; grid left 5-dimensional and einsum subscripts garbled
  (`"ma,ak->mk"`, `"mn,mx,nx->x"`). **Original r1 lines 430-446.** Fixed: `.reshape(-1,4)`,
  `df = -grid * f[:, None]`, subscripts `p`/`a,b`/`m,n`, plus non-vanishing teeth.

**My own self-inflicted defects during repair (all fixed, all recorded):**

- **D6 (round 3 FIX 1) — the SAME vacuous-control family as BUG 1.** I perturbed the contraction form
  by an **antisymmetric** matrix and expected the chain identity to break. It cannot:
  `\sum_{mn}N_{mn}Td_mTd_n = 0` identically because `Td_mTd_n` is symmetric in `(m,n)`. Measured max
  diff `0.0` against `1.795\times10^1` for a symmetric different form. Replaced with
  `Cbad = \mathrm{diag}(-1,1,1,2)`.
- **D7 (round 3 FIX 2)** the R2 direct chain used `df` instead of `Mn\,df`, computing `|df|^2` against
  `|Mn\,df|^2` (measured max diff `1.369\times10^2`). Fixed: the direct chain always applies `Mn`.
- **D8 (round 3 FIX 3)** I predicted the 2×2 lemma residual as `[[c_g-a_g,-b_g],[-b_g,a_g-c_g]]`;
  measured `[[-a_g+c_g,-2b_g],[-2b_g,a_g-c_g]]`, because `g_2`'s own off-diagonal `b_g` must also be
  subtracted. Conclusion unchanged; 9g' had already solved the **measured** residual.
- **D9 (round 4)** FIX 1's replacement assertion was backwards: it compared `integrand_direct` (built
  with `C_m`) against `integrand_an` (built from `Nanti` **alone**), which are different objects. The
  run gave `max diff = 1.334\times10^1`, exactly `\max|\text{integrand}|`, revealing
  `integrand_an == 0`. Split into (i) the antisymmetric quadratic form vanishes identically (measured
  `8.604\times10^{-16}`) and (ii) teeth that can fail: the chain built with `C_m+Nanti` equals the chain
  built with `C_m` on both routes (measured `1.776\times10^{-15}` and `3.553\times10^{-15}`).
- **D10 (round 5) — the vacuous-control family a third time.** CHECK 11c compared a `1\times1`
  `Matrix` against `sp.S.Zero`, a type mismatch that made **both** 11c and its paired control vacuous.
  Caught by the paired design, not by reasoning: the positive `check` FAILED while the negative
  `must_fail` "PASSED", which is the signature of a type mismatch. Fixed by comparing to
  `sp.zeros(1,1)` and adding 11c' which checks the `(0,0)` entry.
- **D11 (round 5)** my first `patch_verify_r1b_round5.py` assumed the target was CRLF; it is LF
  (CR=0, LF=762). The patch's own anchor-count guard aborted with 0 matches and wrote nothing. Fixed by
  **detecting** the EOL from the target bytes rather than assuming it.
- **D12 (round 5)** the patch-of-patch renamed `ANCHOR` to `ANCHOR_LF` but left a `text.count(ANCHOR)`
  behind → `NameError`. Caught before any write.
- **D13 (earlier round)** `patch_cites_T2.py` wrapped an anchor containing double quotes in `r"..."`;
  `r"\""` is a 2-character string, not an escape. Recognised before running; **never executed**;
  superseded by `patch_cites_T2b.py`, which anchors on a short unique fragment.
- **D14 (earlier round)** `patch_anchors_356_r1.py` v1 used `r'…K'^{00}…'`; the manuscript text contains
  a **literal apostrophe**, terminating the raw string → `SyntaxError`. Caught by the patch's own
  `compile()` guard **before** the write; the target was verified unchanged (11023 B, 0 CR, still
  parsed). Fixed in v2 with double-quoted raw strings.
- **My mathematical error (round 3).** I asserted `QgQ = \lambda^2g` as a **generic identity**. The
  measured residual was nonzero. It holds only **on the locus**. Recast as a locus necessary condition
  with the off-locus control 10d, which is exactly the control that caught it.
- **Symbols not declared real.** `sp.symbols("t1:7")` has no `real=True`, so `sp.im()` stayed
  unevaluated and a reality probe reported every branch as having a nonzero real solution. Fixed by
  using `real=True` symbols for the locus analysis in a separate probe rather than perturbing the
  verified checks.

**Tooling note for the gatekeeper.** An inline `python -I -c "…"` containing `open(` over a path with
the token `chapters/` is **BLOCKED** by `.claude/hooks/guard.py` ("shell write toward a protected path").
It fired twice on this task. Use the `Read`/`Grep` tools, or a script file inside `proposals/`. This is
a read-only operation being blocked by a write-oriented token match; it is not something I worked around
by writing to a protected path.

### Right-margin / build note

No `.tex` file was created or modified, so no Overfull `\hbox` can be introduced and no
`build_check.py` run is required for this package. The proposal is Markdown. If the integrator later
carries any text from §3 into `chapters/`, the payload must go through `scripts/payload_kit.py` with a
spliced-file compile certificate, per CLAUDE.md.

---

## Decisions Taken

- **D1 — Finish the dispatched task rather than open a new derivation.** The dispatch mandated a
  two-step deliverable (fix and re-run to green, then write `proposal-r1.md`), and the previous attempt
  died twice on a harness fault leaving no proposal. I completed step 1 to green (77 checks, rc=0) and
  wrote step 1's deliverable. Rejected alternative: starting the `\Theta^3` error-term computation
  (supply 4) inside this round. Reason: it is a new derivation of substantial size, and a second harness
  death would leave the repo with no proposal at all, which is the failure mode already observed twice.
- **D2 — Report the package as verification infrastructure, not as a derivation.** Rejected
  alternative: presenting CHECK 9/11 (orthogonal complex structures, the 2×2 lemma) as new mechanism.
  Reason: appH L10472, L10479 and L10490 already record the object, the Euclidean consequence and the
  2-dimensional witness including the number `-4`. Claiming otherwise would violate rule 6 (evidence over
  elegance) and the instruction not to inflate results to reach the breakthrough bar.
- **D3 — Target decision: the left-action half at the rank-4 background, (H3)-third case.** Rejected:
  the `S_\mathrm{matter}` origin-half route. Reasons R1-R3 in §3. This favours the NAMCG infrared
  derivation because it targets the only supply the corpus records as *obstructed* rather than merely
  *unsupplied*, and because the origin-half route is barred from closing anything by rule 3.
- **D4 — Do not propose manuscript changes.** Reason in "Proposed changes". Rejected alternative: adding
  a reproducibility pointer at appH L11905. Reason: scripts live in `scratch/` (git-ignored) or the
  proposal folder, so a manuscript pointer would have no stable target, and the edit would be cosmetic.
- **D5 — Record claim C15 (the two escapes coincide) as a conjecture and mark it not citable.**
  Rejected alternative: deriving it properly via the Weyl-algebra machinery of `eq:dict-again`,
  `C_k = \Theta_{kl}A^l` and `\Omega`. Reason: that machinery is not built in this package, appH L4740
  already records that the map "is forced to be a derivation of the product", and the dispatch warned
  "Do not manufacture an entry point the corpus does not support." Building it would have consumed the
  round and risked a sixth harness death.
- **D6 — Keep `verify_356_r1.py` and `verify_356_r1.out` unmodified.** Reason: auditability of the
  original state (sha1 `20720bd019fba588…` as dispatched). All repairs went to `verify_356_r1b.py` via
  byte-surgery patches, per the dispatch's tooling mitigation.
- **No `RESEARCHER-DECISION` flags were raised in a prior review** (this is round 1; no `review-r1.md`
  exists). No author intervention was needed on any choice above.

---

## Milestone assessment

**Routine.** No `MILESTONE.md` trigger applies.

Reasoning: a milestone trigger requires a critical-path step derived from the matrix theory, or a missing
link closed without new unsupported inputs. Nothing here derives a missing step (C16), and the two
candidate "positive" items — the orthogonal-complex-structure classification and the 2×2 lemma — are
reproductions of results the corpus already records (C7, C8, C9). The reproducibility contribution is
real but is infrastructure, not a derivation. I am not marking a candidate breakthrough, and the
gatekeeper should not read §4a as one.

---

## Status-label recommendation

**None. No label change is warranted, and none is proposed.**

Critical-path list re-derived from the current sources (problem-ledger appendix headers and Chapter 17):
A OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL (appH L16-17);
B OPEN / CRITICAL PATH (L4746); C OPEN / CRITICAL PATH (L8158); D OPEN / CRITICAL PATH (L8394);
E OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL (L9442-9443);
F OPEN / CRITICAL PATH (L9695); G OPEN / CRITICAL PATH (L10993);
N OPEN / CRITICAL PATH for the matrix-derived label (L11684). H (L11245), I (L11371), J (L11516) carry
no CRITICAL PATH header in the ranges read. This matches CLAUDE.md rule 1 (A, B, C, D1, E, F, G-derived,
N required; H, I, J optional).

**Affected labels: none.** Problem A remains OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL. The package
supplies no supply, derives no clause of `ass:dictionary`, and closes no missing step.

---

## Author decision needed

**None.** Every choice in this round was routine (route, method, notation, recording convention) and is
recorded in "Decisions Taken". No structural change to the NAMCG core is proposed. No scope change is
proposed. Spacetime remains emergent throughout: `g^{(0)}` is the background of `eq:Smicro` and the
composite metric of `eq:g-from-e` comes from a frame `e^A_\mu`, not from `\Theta`
(`chapters/ch04-vierbein-emergence.tex` L161-164), and nothing in this package asserts otherwise.

---

## Remaining open step

To close the original target of Problem A — `ass:dictionary` derived, or the chains of the other
critical-path problems re-derived without invoking it — the following remain open. Ranked derivation-first,
per the author directive of 2026-11-20:

**Positive-aimed avenues (a success criterion is derivation-grade data for a named missing step):**

1. **Supply 4 — the error at order `\Theta^3` for generic nonconstant `\Theta`.** appH L4740 records
   "the recorded error statements do not extend beyond order `\Theta^2` for generic nonconstant
   `\Theta`", and records a natural jet-dependent correction at order `\Theta^2` as "supplied by
   formality for every smooth Poisson bivector, while what remains open is its **selection by the matrix
   theory**". Success criterion: an explicit `\Theta^3` remainder computed from the matrix integral, or a
   proof that the formality remainder is selected. This is a bounded calculation with a positive success
   criterion and it does not require the carrier.
2. **Supply 2 — selection from the two-parameter Weyl family.** appH L4740 records the Weyl ordering as
   "a two-parameter family of equivalences that closedness with respect to the matrix trace does not
   select". Success criterion: a second selection principle internal to the matrix theory (e.g. the
   (H1) unitality-plus-product-preservation requirement, or trace closedness *plus* one further
   condition) that fixes the parameters. Positive-aimed: it would convert a recorded selection gap into a
   supplied Weyl map.
3. **Supply 5, (H3)-third case — the remainder that could carry a multiplication part.** appH L4740:
   "unspecified rather than excluded" and "a corpus-absence claim and not a theorem". Success criterion:
   an explicit realization whose commutator identity has a remainder carrying a multiplication part, with
   its cost accounted. **This is the source-named unexcluded entry point** (§3). Its upstream problem is
   that (H1)'s grading appears to forbid it (claim C15, conjecture); resolving C15 is therefore the
   gating sub-question, and my §3 observation is the only input that transfers there.
4. **Supply 1 — the Hilbert space as a construction from the matrix integral**, rather than as a
   realization on `L^2(\mathbb R^2)`. Largest of the four; no source decomposition exists for it.

**On the record, at the bottom, not proposed as the next package:**

5. **Supply 3 — a dynamical continuum limit.** appH L4740 disclaims no-go status ("an absence over the
   integrated corpus and not a proof"), so it is not closed; but no positive construction is in view and
   the only outcome I can see is the same corpus-absence statement in a wider class.
6. **Extending the kinetic-sign no-go to a wider transfer class.** appH L11905 names the escapes
   (complex (anti-)self-dual `\Theta`, inserted background tensors, etc.) with costs; the complex escape
   is blocked by the hermiticity of `\hat X^\mu` in `eq:NC` and `def:matrix-coords-ext`. Any further edge
   here produces the same bounded no-go in a further named class. **This package does exactly that and no
   more, and it is why the Result section calls the package infrastructure rather than a derivation.**
7. **The signature hypothesis relocation.** My §4a results relocate the triviality of the 4d Lorentzian
   locus from "the quadratic transfer class" to "the signature and the dimension", with the orthogonal
   complex structure as the named carrier, which is Problem E's datum (appH L9442-9445: "A scope
   retaining Assumption~\ref{ass:lorentzian} gives up the claim of emergent or matrix-derived Lorentzian
   signature"). **ch17 L689-694 places E outside the dependency sequence alongside A, so E is not gated
   by A and this relocation does not transfer into a Problem A step.** It is recorded because it is where
   the signature content of the matching condition actually lives, and because Problem E is the natural
   destination for a follow-up — not because it advances A.

**What would still be needed, in one sentence:** an explicit construction of the Hilbert space, Weyl map
and continuum limit from the matrix integral itself, with an error bound at each order in `\Theta`, plus
a Presentation-A carrier of `\Phi^I{}_A` whose left action is produced by the commutator — or a complete
re-derivation of the B, F and G chains that never invokes `ass:dictionary`.

---

## Special instructions for the gatekeeper

**Scope limits — what must NOT be asserted from this package:**

1. **Do not read §4a as new mathematics.** Every item in C3, C5, C7, C8 and C9 is recorded in the corpus
   at the srcs given. If the proposal is read as claiming a discovery of the orthogonal complex structure
   or of the 2-dimensional witness, that reading is wrong and should be struck. The only genuinely
   unrecorded item I claim is the component-wise mechanism of the 2×2 lemma (C9, second half) and the
   `\lambda \ge 0` bound (C6/C7) — both small.
2. **Do not read this as advancing Problem A.** C16 is explicitly FALSE and the Result section says so.
   No supply is supplied.
3. **Claim C15 is a conjecture.** It must not be cited, integrated, or used to motivate a closure of the
   (H3)-third case. The corpus's own grading ("a corpus-absence claim and not a theorem") applies to it.
4. **The transfer answer (C13) is an interpretive judgement** built on verified citations. The citations
   are established; the inference that specifying `S_\mathrm{matter}` does not reach the carrier is my
   reading of appH L9352's shift-covariance clause. Re-derive it if you disagree — the load-bearing text
   is the single sentence at appH L9352 quoted in §3.
5. **No status label changes**, no scope changes, no core changes, no manuscript edits.

**What I would re-check first, in order:**

1. **BUG 1's repair actually has teeth.** Run `verify_356_r1b.py` and confirm REPAIR-1c' reports
   residual `-s1**2` and REPAIR-1d' reports `['s2*t2','s2*t1','0']` — both nonzero. Then confirm the
   harness teeth line: line 1 `[FAIL] control: HARNESS TEETH…` followed by
   `[PASS] must_fail harness has teeth…`. If line 1 is absent, `must_fail` is not firing and **every
   control in the script is vacuous**.
2. **The `g^2 = I` correction (§4b).** Confirm that appH L10472, L11905 (ii) and ch03 L216-217 all state
   `K \propto g^{-1}` (equivalently `K^{-1} \propto g`) and not `K \propto g`, and that CHECK 11a's
   identity is what makes the two forms equivalent for generic `g`. This is the one place where my script
   was wrong before the correction, and it is the place a future package could reintroduce the error.
3. **The `sp.solve` spurious branch (CHECK 9d).** Independently run
   `sp.solve([Theta.T*Theta - lam*sp.eye(4)], ...)` on the 4d Euclidean system and confirm the returned
   branch fails by substitution. If `solve` is in fact reliable here, CHECK 9d is wrong and I want to
   know.
4. **CHECK 9f against appH L10490.** Confirm that `a = 2` in `\Theta = [[0,a],[-a,0]]` reproduces the
   corpus's `K = -4g_L^{-1}` with `g_L = \mathrm{diag}(-1,1)`. This is the one numeric coincidence
   between my independent computation and a recorded number, so it is the cheapest strong test of the
   script.
5. **The 83 anchors and 22 citations.** Both suites re-run green; re-run them against the current tree
   rather than trusting my captured output, since another chain may have integrated text since.
6. **Defect D10 (the third vacuous-control occurrence).** Worth checking whether the paired
   `check`/`must_fail` design in `verify_356_r1b.py` would catch this class in general. It caught D10
   only because the positive and negative halves disagreed; a defect that makes both halves wrong the
   same way would not be caught.

**Files that must not be touched:** nothing outside
`proposals/356-problem-a-route-a-dictionary/`. In particular `verify_356_r1.py` and `verify_356_r1.out`
are retained unmodified as the dispatched baseline.