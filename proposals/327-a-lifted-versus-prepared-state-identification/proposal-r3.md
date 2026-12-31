# Proposal 327-a-lifted-versus-prepared-state-identification, round 3

Round 3 of the package. Addresses `review-r2.md` (sha256 `086ae9dbeb417390…` /
38,010 B) finding by finding: **N1, N2, N3, N5 (minor, required), N4, N6
(trivial, required), N7 (trivial, optional)**. Verdict: `ACCEPT WITH REQUIRED
REVISIONS | MILESTONE none | FLAGS none | PROGRESS improving | OPEN 0/0`.
Both round-1 majors (F1, F2) are confirmed genuinely closed by the gatekeeper.

**This round contains no new mathematics and no new research.** It applies the
six corrected snippets S1–S6, takes the optional N7 re-word, confirms
**disposition (b) — record by slug, no manuscript edit**, and supplies the
updated ledger record text for the orchestrator. `reports/ledger.md` is **not**
edited by me. **Ordinal 234 stays free.**

---

## Result

**Record-only corrections applied. The named missing object `dC^prep/dε|_0` is
still not computed, `ω_prep` is still not constructed, and sub-problem 1's
STATE clause is still OPEN.** Problem A is not advanced.

**(1) N1 closed (S1) — the symmetry clause on `W`, and the general form of the
cut-side term.** The round-2 formula `{W, C_0}` requires `W` **symmetric**, and
r2 never stated it: its model uses `W = diag(w1, w2)`, so check **D2**
("both cut-side terms symmetric") was never exercised on a non-symmetric
weight. The correct statement is:

```
  M_e = 1 + eps W,  W general  =>
  d/deps|_0 [ M_e^T C_e M_e ]  =  C_p  +  W^T C_0 + C_0 W,
  and  W^T C_0 + C_0 W  is symmetric for EVERY W once C_0 is symmetric,
  reducing to {W, C_0} exactly when W = W^T.
```

A density weights the one-particle inner product, so in the graph basis it acts
as a **symmetric multiplication operator**; that is the clause added to the
model statement of the round-3 sub-lemma (§8 below), to claim rows 7–8 and
new rows 21–22, and to the DRAFT. In `proposal-r2.md` the defect sat in its
§2 "The model"; rounds are never edited in place, so the corrected text is
restated here rather than patched into r2. The deficit of the r2
form for a general weight is exactly `(W^T - W) C_0`, nonzero, and `{W, C_0}`
itself fails to be symmetric. **The headline cancellation is unaffected**: it
rests only on `W` being *shared* between the two states, which is
corpus-anchored (`appH` L3596–3597, L3657–3659), not on `W` being symmetric.
Verified on a **generic non-symmetric symbolic** `W` and on a concrete
non-symmetric numeric `W` against exact exponentials: the general form has
residual exactly 0 (**G1**), the r2 form is off by exactly `(W^T - W) C_0 != 0`
and `{W, C_0} - {W, C_0}^T = -tr(C_0)(W^T - W) != 0` (**G2**, teeth; for a
covariance of nonzero trace the anticommutator is symmetric **iff** `W = W^T`), `W^T C_0 + C_0 W` is symmetric for every `W`
(**G3**), the two forms coincide exactly in the symmetric instance (**G4**),
the two-state cancellation survives a non-symmetric `W` (**G5**), and the
finite-difference residual against the general form is `7.36e-09` against
`5.51e+00` for the r2 form (**G6**, teeth).

**(2) N3 closed (S2) — the overstated Reading-B clause removed.** D6 excludes a
density that **differs between the two states**; it does not exclude *booking*
a shared density on the state side. The gatekeeper's bookkeeping-invariance
argument is now encoded as check **G7**: with `W` shared, adding the same
cut-side term `T = W^T C_0 + C_0 W` to both sides of the matching condition
leaves it unchanged, so Reading A and state-side booking give the *same*
condition; the condition changes only when the two sides carry different
densities. Reading A is what the corpus forces, and for the reason the r2
proposal already gave — `W` is one-particle-space data of the lifted algebra
determined by the background curvature alone, so no state can change it — not
from D6. Booking it on the state side would leave the stated lifted side
`-Q_0 (delta D_X + delta g) Q_0` incomplete.

**(3) N2 closed (S3) — the line citation.** The sentence stating that the
kernel of the two preceding paragraphs is `Q_{X,g}` with `mathsf G = mathsf G_X`
and `xi = 1` is at `appH` **L2578**, not L2582–2583; L2582–2583 is the unrelated
display `\mathsf D_x=L\,\Pi,\ \mathsf G_x^*\mathsf G_x=L(1-\Pi)`. Both facts are
now pinned to live bytes by **H1** and **H2**.

**(4) N4 closed (S4) — the typo.** `exi^{-1}` → `xi^{-1}`; the typo sits at
`proposal-r2.md` line 227.
I re-scanned: `exi` occurs 14 times in `proposal-r2.md`, and line 227 is the
**only** standalone occurrence under the pattern `(?<![A-Za-z])exi(?![A-Za-z])`;
the other 13 are substrings of `existing`, `pre-existing`, `exists`, `exist`,
`exit`, `exactly`, at lines 89, 117, 391, 537, 542, 672, 726, 805, 823, 883,
950, 1013, 1034. In `proposal-r3.md` the standalone token `exi` occurs only
inside quotations of the typo being corrected (the Result box, the findings
table, §4 and the ledger record text); no unquoted occurrence exists.

**(5) N5 closed (S5) — the D8 caveat carried in the ledger record.** Under
disposition (b) the package is recorded **by slug only**, so the ledger record
*is* the durable artifact and a future integrator reading the ledger rather
than the proposal folder would otherwise miss the collision. The caveat is
appended to the supplied record text before the final `Status:` sentence, and
every number in it is now machine-pinned from live bytes by Part H: **11**
occurrences of the form `(H<n>)` in `appH`, all on **L3735**; anchor at
**L3702**, offset **33**; `(ST1)`, `(ST2)`, `(ST3)` **0** occurrences across
the **30** `.tex` files under `chapters/`; `(S1)`/`(S2)` **13/9** occurrences in
`appH`.

**(6) N6 closed (S6) — the control-mapping note.** r1's `D1`/`D1a`/`D1b`
(canonical density and Hessian-cancellation teeth) are the r2 pack's
`E1`/`E1a`/`E1b`; `D3` and `D6` are **new** teeth for the round-2 density
model, not equivalents of `D1b`. Corrected in "Special instructions".

**(7) N7 taken (optional).** Decisions Taken **D5** is re-worded: the
differentiability of `delta D_X` and `delta g` is *a standing requirement of the
lifted side, already implied by the first-order Darboux setting*, not part of
the prepared-state hypothesis (H1). The substance is unchanged; the placement
is corrected.

**Pack: `verify_327_r3.py`, 48 checks, 0 failures; self-test 24 injected
perturbations, 0 dead controls.** It is a strict superset of `verify_327_r2.py`
(35 checks), which is kept byte-identical for audit. sha256
`c5f9be0778030249…` / 33,252 B.

**One incidental finding, recorded because it bears on N1.** The r3 pack's G6
writes `M_e^T` explicitly in the finite-difference target. The r2 pack's D7
wrote `M_e` on both sides — `O^T (M C M) O` rather than `O^T (M^T C M) O` —
which is correct for r2's model *only because* its `W = diag(w1,w2)` is
symmetric, so `M_e^T = M_e`. That is the same silent symmetry assumption N1
identifies, and it is why the r2 pack could not have exposed the gap itself.
No r2 *result* is wrong: every r2 conclusion is re-derived unchanged in the r3
pack under the same (symmetric) model.

**No payload, no splice, no generator, no PRE/INS/POST accounting, no compile
certificate, no build**: no candidate bytes exist, so the right-margin scan and
the Overfull-`\hbox`-above-2pt check are **not applicable**.

---

## Target and status

**Problem:** Problem A, route (b), Missing-step **sub-problem 1, STATE clause**
— the state-identification edge: whether the lifted quasi-free state `ω_lift`
(the restriction of the Gaussian kernel about `X` to the lifted algebra) is
identified with the state `ω_prep` prepared by the background dynamics on a
nonconstant background.

**Exact current status, from the problem-ledger appendix (`appH` L16–17) and
the Chapter 17 item (`ch17-agenda.tex` L721–723):**
`Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
Completion: PROGRAMME CONDITIONAL.` Re-read from live bytes this round (the
`chapters/` tree is clean against `HEAD`; `appH` still hashes
`360180a3619eddab`, 1,820,239 B). The critical-path set re-derived from
`ch17-agenda.tex` L720–752 is **A, B, C, D1, E, F, G-derived, N**; Problem A is
in it. The `D1`/`G-derived` versus `D`/`G` naming discrepancy between
CLAUDE.md rule 1 / Chapter 17 and the appendix is a **pre-existing,
author-carried** discrepancy (ledger ordinal 233) and is **not** resolved or
restated here.

**Original target:** the derivation of `ass:dictionary` from the matrix model,
or the re-derivation of the other chains without it. The STATE clause is a
sub-component of route (b), not the target itself. The standing caveat
(`appH` L3719–3721, re-read: *"Neither sub-problem is part of the statement of
Assumption~\ref{ass:dictionary}, and the two do not meet the item by
themselves"*) holds: even a sub-problem 1 closure would not close Problem A.

**Dependencies:** unchanged from r2 — the 325 payload (`appH` L3557–3634),
ingredient `(iv)` *State*; the 326 payload (`appH` L3636–3700), which records
the induced density and its curvature determination; the Missing-step record
(`appH` L3702–3732); the colliding rank-4 hypotheses paragraph (`appH` L3735);
frontier edge `A.route-b.lifted-versus-prepared-state-identification`
(`reports/graph/frontier.yaml` L5924–5942): `rank_post336: 2`, `state:
untried`, `closure_relevance: gate`.

**DERIVED or PROGRAMME-CONDITIONAL:** **PROGRAMME-CONDITIONAL.** Nothing here
is DERIVED. Round 3 adds no result at all; it corrects the statement of a
conditional sub-lemma.

**No status, priority or completion label is changed, proposed or requested.**

---

## Source reading

**Digest + targeted reads.** `python scripts/make_digest.py --check` printed
`DIGEST STALE (head changed)`: `HEAD` has moved since the r2 review
(`228d735c…` → `2de51a3`), and that commit touched `chapters/appH-microscopic-
proofs.tex` (+145 lines). Per standing memory a `DIGEST CURRENT` line is no
evidence of freshness on this tree either way, so **I re-hashed every pin from
live bytes** rather than trusting the digest:

| file | sha256 (16) | bytes | status |
|---|---|---|---|
| `chapters/appH-microscopic-proofs.tex` | `360180a3619eddab` | 1,820,239 | ✓ matches the r2 review pin; `chapters/` clean vs `HEAD` |
| `chapters/ch17-agenda.tex` | `d21372c7cf796f05` | 40,850 | ✓ matches the r2 review pin (`d21372c7cf79`) |
| `proposal-r2.md` | `3c77b022b4319e0f` | 61,111 | ✓ matches the dispatch |
| `review-r2.md` | `086ae9dbeb417390` | 38,010 | ✓ matches the dispatch |
| `verify_327_r2.py` | `872aa54af35848c3` | 20,335 | ✓ matches the dispatch; kept byte-identical |
| `reports/ledger.md` | `3cf686b171a79086` | 1,567,002 | read for the slug-record precedent only |

**No unreadable files.** No literal full scan was performed, so this proposal
does not claim one; protocol 3(c) is **not triggered** (no definition,
assumption, scope statement or status passage changes — there is no manuscript
edit this round, and the symmetry clause changes the *statement* of an
un-integrated proposal, not a manuscript assumption).

Read in full: `proposal-r2.md` (1,040 lines), `review-r2.md`,
`verify_327_r2.py`. Read at the relied-upon ranges (`appH`): L1–30 (Problem A
ledger entry, L16–17 status verbatim); L2560–2604 (the gauge term of the
Gaussian kernel: `Q_{X,g}` definition L2577, the `G = G_X`, `xi = 1` sentence
**L2578**, the `D_x = L Pi` display L2582–2583, the `delta Q` / `delta P`
record L2586–2597); L2900–2929 (the state/cut split, L2911 exactly
`dC_ε/dε|_0 + [C_0,Ξ]`, and `C_0` "the vacuum of the constant block" L2914);
L3695–3735 (the 326 payload closer, the Missing-step paragraph L3702–3732, and
the rank-4 hypotheses paragraph **L3735 read in full**); and the printed first
line of every other `appH` line number this proposal cites (L2577, L2582–2583,
L2588–2597, L2911, L2914, L3096, L3596–3597, L3602–3604, L3657–3659,
L3694–3696, L3699–3700, L3719–3721, L4487–4489, L6843–6847,
L7093, L7113). `ch17-agenda.tex` L714–758 was read in full for the
critical-path enumeration and the Problem~A item.

Every number quoted in this proposal is either machine-pinned by the r3 pack
(Parts A, G, H) or was pinned by the r2 pack and re-run here unchanged.

---

## Research and reasoning

### 0. Disposition of the review findings

| Finding | Weight | Action this round | Where |
|---|---|---|---|
| **N1** symmetry clause on `W` | minor, required | **S1 applied**; general form `W^T C_0 + C_0 W` derived, checked (**G1**–**G6**) | §1, the sub-lemma (§8), claim rows 7–8 and new rows 21–23, the DRAFT |
| **N2** line citation L2582–2583 → L2578 | minor, required | **S3 applied**; pinned (**H1**, **H2**) | §3 |
| **N3** overstated Reading-B clause | minor, required | **S2 applied**; bookkeeping invariance encoded (**G7**) | Result box (2), §2, Decisions D3 |
| **N4** typo `exi^{-1}` | trivial, required | **S4 applied**; `exi` scan re-run | Result box (4), §4 |
| **N5** D8 caveat absent from the ledger record | minor, required | **S5 applied**; every number pinned (**H3**–**H6**) | ledger record text |
| **N6** control-mapping note | trivial | **S6 applied** | Special instructions item 4 |
| **N7** D5 placement | trivial, optional | **taken**; re-worded | Decisions Taken D5 |

No finding is disputed. No finding required new mathematics; the one formula
added (the general first-order term) is the correct generalisation of an
identity already in the pack, and it is established, not assumed.

### 1. N1 — the symmetry clause, and the general cut-side term

**The gap.** In the round-2 model `P_e = M_e O_e` with `M_e = 1 + eps W`, the
generator `Xi` is specified "real antisymmetric, as at `appH` L2909–2914", but
`W` carried no property at all. Expanding
`P_e^T C_e P_e = O_e^T M_e^T (C_0 + eps C_p) M_e O_e` to first order gives

```
  d/deps|_0  =  C_p  -  Xi C_0  +  W^T C_0  +  C_0 W  +  C_0 Xi
             =  C_p  +  [C_0, Xi]  +  (W^T C_0 + C_0 W).
```

The anticommutator `{W, C_0} = W C_0 + C_0 W` appears **only** when `W = W^T`.
The r2 pack's `_D()` builds `W = sp.diag(w1, w2)`, so every r2 check in Part D
was silently run on a symmetric weight — including **D2**, whose claim
("both cut-side terms are symmetric") is *why* the symmetry of a covariance
change was never questioned.

**Why the clause is natural, and what it does not settle.** A density weights
the one-particle inner product, so in the graph basis it acts as a symmetric
multiplication operator; the corpus instance is a scalar function,
`div(theta_0 b) = (1/2) theta_0 F` with `F = dA` (`appH` L3657–3659), whose
multiplication operator is symmetric. The clause therefore makes explicit a
property a density weight has. It does **not** settle the model-conditional
question already recorded at claim row 6: whether the density enters as a
multiplication factor `M_e = 1 + eps W` at all, rather than as a change of the
inner product used to define the restricted covariance, is not written by the
corpus. The symmetry clause sharpens the model; it does not promote it.

**What is verified.** On a generic symbolic `W` with four independent entries
(**G1**, residual exactly 0) and on the concrete non-symmetric
`Wn = [[1/3, 1], [-1/2, -1/5]]` (**G6**, finite difference against exact
exponentials, `7.36e-09`):

- **G1** the general first-order term is `C_p + [C_0, Xi] + W^T C_0 + C_0 W`.
- **G2** (teeth) two exact identities, both asserted as identities and then as
  non-vanishing: the r2 form differs from the true derivative by exactly
  `(W^T - W) C_0`, and `{W, C_0} - {W, C_0}^T = -tr(C_0)(W^T - W)`. For a
  covariance `C_0` of nonzero trace - which a positive-definite covariance
  has - the second identity says `{W, C_0}` is symmetric **iff** `W = W^T`.
  A covariance change must be symmetric, so `{W, C_0}` could not be the term
  for a general weight. (An earlier draft of this proposal mis-identified the
  antisymmetric part as `[C_0, W^T - W]`; that is wrong by a factor and a
  sign, and the pack now proves the correct identity rather than the proposal
  asserting one.)
- **G3** `W^T C_0 + C_0 W` **is** symmetric for every `W` once `C_0` is
  symmetric — so the required symmetry of the cut-side term does *not* need
  `W` assumed symmetric. This is the corrected content of claim row 8.
- **G4** the two forms coincide exactly when `W = W^T`: r2 is the symmetric
  instance of the r3 statement, not a different statement.
- **G5** the **cancellation is unaffected**: for two states sharing
  `(Xi, W, C_0)`, the difference of the first-order changes is `C_p1 - C_p2`
  exactly, with a non-symmetric `W`. The load-bearing property is *sharedness*,
  which is corpus-anchored.
- **G6** (teeth) the finite-difference residual against the general form is
  `7.36e-09`, against the r2 form `5.51e+00` — a ratio of `7.5e8`, far above
  the pack's `r0 > 100 r` non-vacuity floor.
- **G7** (N3) the bookkeeping invariance below.

**The r2 pack could not have caught this.** Its **D7** finite difference wrote
`O^T (M C M) O` rather than `O^T (M^T C M) O`. For `W` diagonal the two agree,
so **D7** was correct as run — but the omission is the same silent symmetry
assumption, and **G6** makes `M_e^T` explicit precisely so that a future
non-symmetric weight cannot pass unnoticed. `verify_327_r2.py` is kept
byte-identical; `verify_327_r3.py` reproduces its 35 checks **unchanged** and
adds G and H.

### 2. N3 — what D6 does and does not exclude

D6 shows that if the two states carried *different* densities `W` and
`W + delta W`, the residual is `-{delta W, C_0} != 0`. That excludes a density
that **differs between the two states**. It says nothing about which *side* a
shared density is booked on. The gatekeeper's point is correct and is now
machine-checked:

Let `T = W^T C_0 + C_0 W` be the shared cut-side term, `A = -Q_0 (delta D_X +
delta g) Q_0` the lifted state-change factor and `B = dC^prep/delta eps|_0` the
prepared state's. Under Reading A the matching condition is `A = B`. Under
state-side booking it is `A + T = B + T`. Since

```
  (A + T) - (B + T)  =  A - B,
```

the two conditions are **identical** whenever `T` is the same on both sides
(**G7**, first clause). The condition changes only if the two sides carry
different densities, `T_1 != T_2`, in which case the residual is `T_1 - T_2`
(**G7**, teeth). So Reading A is not *forced* by the cancellation — the r2
prose's "i.e. Reading B would break the cancellation" was wrong — it is forced
by the corpus: `W` is one-particle-space data of the lifted algebra
(`appH` L3596–3597) whose first-order change is determined by the background
curvature alone (`appH` L3657–3659), so no state can change it. What Reading A
buys is that the *stated lifted side* `-Q_0 (delta D_X + delta g) Q_0` is
complete; booking the density on the state side would leave that statement
incomplete without changing the matching condition.

The *decision* (Reading A) stands and is unchanged. Only the supporting
argument is corrected, and it now rests on the corpus rather than on D6.

### 3. N2 — the line citation

`appH` **L2578**, verbatim from live bytes:

```
The kernel of the two preceding paragraphs is \(Q_{X,g}\) with \(\mathsf G=\mathsf G_X\) and \(\xi=1\).
```

`appH` **L2582–2583** is the display

```
  \mathsf D_x=L\,\Pi,\qquad \mathsf G_x^*\mathsf G_x=L\,(1-\Pi),\qquad L=\lvert p\rvert^2,
```

which is unrelated to the claim. The substance of the r2 argument is
unaffected — a change of `X` moves `g` because `g = xi^{-1} mathsf G^* mathsf G`
is built from the gauge function of the fluctuations *about* `X`
(`appH` L2577) — and the substance was already cited correctly two sentences
earlier. This is a navigation error only. **H1** pins the sentence to line 2578
and asserts it occurs on no other line; **H2** pins L2582 to the display.

### 4. N4 — the typo

`exi^{-1}` → `xi^{-1}`. The scan in the Result box (4) records that line 227 is
the only standalone occurrence in `proposal-r2.md`; the other 13 hits are
substrings of `existing` / `pre-existing` / `exists` / `exist` / `exit` /
`exactly`. This proposal carries the corrected spelling and no `exi` typo.

### 5. N5 — the ledger caveat, and why it belongs in the record

Under disposition (b) the package is recorded **by slug only**, so the ledger
record text is the durable artifact; the r2 justification ("recorded where a
future integrator will see it") does not hold for a by-slug record. The gatekeeper's
assessment is accepted: the collision is a **notation overlap in a future
insertion**, not a mathematical conflict — the two hypothesis sets are about
different objects (a rank-4 symbol-map derivation versus state identification)
— and it does not affect the sub-lemma's validity. It must nonetheless be in
the record.

Every number in the caveat is now re-derived from live bytes rather than
inherited:

| fact | value | pinned by |
|---|---|---|
| occurrences of the form `(H<n>)` in `appH` | **11** | **H3** |
| the line they all sit on | **L3735** (the rank-4 paragraph) | **H3** |
| proposed anchor line | **L3702** (`\paragraph{Missing step.}`) | **H4** |
| offset | **33** lines | **H4** |
| `.tex` files under `chapters/` (recursive) | **30** | **H5** |
| occurrences of `(ST1)`, `(ST2)`, `(ST3)` tree-wide | **0** | **H5** |
| occurrences of `(S1)` / `(S2)` in `appH` | **13 / 9** | **H6** |

The recommendation is unchanged: any future integration must **spell the
hypotheses out in words** (the idiom the corpus uses in this neighbourhood),
with `(ST1)`–`(ST3)` as the fallback if short labels are required. `(S1)`/`(S2)`
are not free.

### 6. N6 — the control mapping

Corrected: r1's `D1`/`D1a`/`D1b` are the canonical-density and
Hessian-cancellation checks with the symmetric-contraction teeth, and their r2
equivalents are **`E1`/`E1a`/`E1b`** (all present in `verify_327_r2.py`, and
reproduced unchanged in `verify_327_r3.py`; `E1b` is already in the teeth
list). `D3` and `D6` are **new** teeth introduced for the round-2 density
model. The r3 pack adds `G2`, `G5` and `G6` as further teeth for the density
model under a non-symmetric weight.

### 7. N7 — Decisions Taken D5, re-worded

`(H1)` is the *prepared state's* hypothesis (`ω_prep` quasi-free with
`C^prep_e` differentiable in `eps`). Differentiability of `delta D_X` and
`delta g` alongside `delta D_X` is a **lifted-side** requirement, and in the
Darboux-lift setting it is already implied by the standing first-order setting
rather than being a new numbered hypothesis. D5 is re-worded accordingly
(see "Decisions Taken"); the hypothesis count reviewed by the gatekeeper is
unchanged at (H1)–(H3).

### 8. The corrected sub-lemma (round-3 statement)

> **First-order state-identification reduction (conditional sub-lemma,
> round-3 form).** Let `ω_lift` be the lifted quasi-free state, the
> restriction of the Gaussian kernel `Q_{X,g} = (mathsf D_X + g)^{-1}` about
> `X` to the lifted algebra, and `ω_prep` the state prepared by the
> background dynamics, on the same lifted cut algebra. Model the lifted
> restriction map as `P_e = M_e O_e`, with `O_e = e^{eps Xi}` the cut dressing
> (`Xi` real antisymmetric, as at `appH` L2909–2914) and `M_e = 1 + eps W` the
> induced-density weight, **`W` symmetric**: a density weights the one-particle
> inner product, so it acts as a symmetric multiplication operator in the
> graph basis. Assume **(H1)** `ω_prep` is quasi-free on the lifted cut algebra
> with covariances `C^prep_e` differentiable in `eps`; **(H2)** at `eps = 0`
> both states reduce to the same constant-block prepared state of covariance
> `C_0`, the identification of `C_0` with the restriction of `Q_{X,g}` being
> *part of (H2)*, not a notational convention; **(H3)** both carry the same cut
> dressing with generator `Xi` **and the same relabelling Jacobian density**
> `W`. Then the first-order change of each restricted covariance splits as
>
> ```
>   d/deps|_0 [ P_e^T C_e P_e ]  =  dC^state/delta eps|_0  +  [C_0, Xi]  +  {W, C_0},
> ```
>
> the cut-side factor depending only on `(Xi, W, C_0)`, hence identical for
> both states and cancelling. **For a weight not assumed symmetric the correct
> first-order term of `M_e^T C_e M_e` is `W^T C_0 + C_0 W`, which is symmetric
> and reduces to `{W, C_0}` when `W = W^T`; the cancellation below is
> unaffected either way, since it rests only on `W` being shared.** The
> first-order identification `ω_lift = ω_prep` is *equivalent* to matching the
> state-change factors
> `dC^state,lift/delta eps|_0 = dC^state,prep/delta eps|_0`. The left-hand
> side is the resolvent change of the kernel,
> `-Q_0 (delta D_X + delta g) Q_0` restricted to the lifted algebra; the
> right-hand side is the prepared state's covariance change and is the named
> missing step.
>
> *Scope:* first order in the background gradient, Darboux /
> Hilbert–Schmidt class, `b` smooth, Euclidean section, **Gaussian order**,
> and — for the explicit additive form — the model `P_e = M_e O_e` and the
> symmetry of `W`. *Not claimed:* construction of `ω_prep`, computation of
> `dC^prep/delta eps|_0`, identification of the two states, closure of
> sub-problem 1, closure of anything in Problem A.

Round 3 changes no step of this reduction. It adds one clause to the model
(`W` symmetric), one generalisation (the non-symmetric form), and one corrected
supporting argument (N3). The right-hand side is untouched and still absent.

### 9. Comparison with the original target

The original target is the derivation of `ass:dictionary` or the re-derivation
of the other chains without it. Round 3 advances neither. It applies
record-only precision corrections to an un-integrated proposal and strengthens
the evidence for one of them (N1) with a new check. The STATE clause remains
open for the reason recorded in rounds 1 and 2.

---

## Claim classification

| # | Statement | Class |
|---|---|---|
| 1 | State/cut split `d/dt\|_0[e^{-tXi}(C_0+tC_p)e^{tXi}] = C_p + [C_0,Xi]` (`appH` L2911) | **established** (integrated; re-verified **C1**) |
| 2 | Resolvent law `d/deps(M_0+eps V)^{-1}\|_0 = -Q_0 V Q_0`, exact, no commuting hypothesis | **established** (**B1**; truncation teeth **B3**) |
| 3 | Conjugation identity `-Q[N,M]Q = [N,Q]` for `Q = M^{-1}` | **established** (**B4**, `[N,M] != 0`) |
| 4 | The corpus record `delta Q = -Q_x delta P Q_x` has the resolvent shape with `V = delta P` the first-order change of `mathsf D_x + g` | **established** for the *form*; the corpus's own identification of `delta P` with the `[N_chi,.]`/`[mathcal L_s,.]` combination is **taken as given, not re-derived** |
| 5 | The round-1 formula `-Q_0 (delta D_X) Q_0` | **established only within the stated instance** `delta g = 0`, `N_chi = 0`; an **extra assumption** in general |
| 6 | The lifted restriction map models as `P_e = M_e O_e`, `M_e = 1 + eps W` | **model** (modelling choice; the corpus does not write the density factor into the restricted covariance) |
| 7 | `d/deps\|_0[P_e^T C_e P_e] = dC^state/deps\|_0 + [C_0,Xi] + {W,C_0}` | **established within the model, for symmetric `W`** (**D1**, **D7** finite difference `1.36e-08`) |
| 8 | Both cut-side terms are symmetric | **established within the model, for symmetric `W`** (**D2**) — *(r3, N1: D2 uses the pack's diagonal `W`)*. In general `W^T C_0 + C_0 W` is symmetric for **every** `W` once `C_0` is symmetric (**G3**), while `{W,C_0} - {W,C_0}^T = -tr(C_0)(W^T - W)`, so `{W,C_0}` is symmetric **iff** `W = W^T` for a covariance of nonzero trace (**G2**) |
| 9 | `W = 0` recovers the corpus split `appH` L2911 exactly | **established** (**D4**) — conservative extension, not replacement |
| 10 | `W` is one-particle-space data of the lifted algebra, determined by the background curvature alone | **established** (corpus `appH` L3596–3597, L3657–3659; identity re-verified **E1**, **E1a**, **E2**) |
| 11 | Hence the density term is state-independent, shared, and cancels between the two states | **established conditional on** both states living on the same lifted cut algebra (a well-definedness precondition, not an extra hypothesis); **unaffected by the symmetry of `W`** (**G5**, r3) |
| 12 | A density that **differs between the two states** breaks the cancellation | **established within the model** (**D6**: residual `-{delta W, C_0} != 0`). *N3 correction:* this does **not** exclude booking a **shared** density on the state side — the matching condition is unchanged then (**G7**) |
| 13 | (H1) `ω_prep` quasi-free with `eps`-differentiable covariances on the lifted cut algebra | **unresolved** — the corpus absence; the gating hypothesis |
| 14 | (H2) shared `C_0` at `eps = 0`; `C_0` identified with the restriction of `Q_{X,g}` | **input** (hypothesis). Constant-block *support* corpus-anchored `appH` L4487–4489 (**A12**); the *identification* is part of (H2), not notation |
| 15 | (H3) same cut dressing `Xi` **and** same relabelling Jacobian density `W` | **input** (hypothesis); corpus support for state-independence at rows 10–11 |
| 16 | First-order identification equivalent to matching the state-change factors | **conditional** on (H1)–(H3) |
| 17 | `dC^prep/delta eps\|_0` | **unresolved** — the named missing step; not computed |
| 18 | `ω_lift = ω_prep` | **not established** |
| 19 | The sub-lemma closes sub-problem 1's STATE clause | **not claimed (false)**; it localises the gap |
| 20 | The package's value | **diagnostic**; not a derivation of the missing step |
| 21 | **(r3, N1)** For `M_e = 1 + eps W` with `W` **not** assumed symmetric, `d/deps\|_0[M_e^T C_e M_e] = C_p + [C_0,Xi] + W^T C_0 + C_0 W` | **established within the model** (**G1**, residual exactly 0 on a generic symbolic `W`; **G6** finite difference `7.36e-09`) |
| 22 | **(r3, N1)** `{W, C_0}` is the correct term **only** for `W = W^T`; for generic `W` the r2 form is off by `(W^T - W) C_0 != 0`, and `{W, C_0} - {W, C_0}^T = -tr(C_0)(W^T - W) != 0` | **established** (**G2** teeth; **G4**) |
| 23 | **(r3, N3)** With `W` shared, booking the density on the state side leaves the matching condition unchanged; it changes only for differing densities | **established** (**G7**, both clauses) |

Rows 21–23 are new in r3. Rows 7, 8 and 12 are re-worded. No row is
strengthened.

---

## Proposed changes

### No manuscript edit. Disposition (b), confirmed and required.

`chapters/`, `bib/`, `figs/`, `code/`, `agents/`, `.claude/`, build files,
`reports/` and `MILESTONE.md` are **untouched**. No payload source, no
generator, no splice, no PRE/INS/POST accounting, no out-of-repo compile
certificate, and no build: **no candidate bytes exist**, so the right-margin
scan and the Overfull-`\hbox`-above-2pt check are **not applicable** this round.
`scripts/citecheck.py` is not applicable (the package introduces no `\cite` and
`bib/` is unmodified). No label is added, so `scripts/label_index.py` is not
applicable. `scripts/payload_kit.py selftest` passes (23 positive controls) but
no kit operation is applied to any file; the kit's `guards` function *was* run
in memory on the corrected DRAFT only (see "Verification scripts").

**The gatekeeper REQUIRES disposition (b), and I confirm it rather than merely
accepting it.** Reasons, in the gatekeeper's order of weight: (i) the F2
resolution introduces a **model-conditional** element (claim row 6) whose
explicit form additionally needed the N1 symmetry clause, so integrating a
paragraph whose cut-side term rests on a model the corpus does not write would
be a larger commitment than the result supports; (ii) the headline object
`dC^prep` is unconstructed, so the paragraph's right-hand side is absent;
(iii) under the 2026-11-20 derivation-first directive a diagnostic paragraph
adds text to `appH` without advancing the derivation, and the reduction's
payoff arrives when `dC^prep` is in hand and can be recorded *together with*
the object it matches; (iv) clean precedent — packages 323 and 324 are recorded
in `reports/ledger.md` L9952 and L9958 as *"ACCEPTED (… no manuscript edit; not
integrated)"*, by slug, consuming no ordinal.

**Ordinal 234 stays free** for the next integrated item. `reports/ledger.md` is
**not** edited by me; the updated record text is supplied below for the
orchestrator.

### Ledger record text (updated; for the orchestrator)

Pure ASCII, CR-free, follows the 323/324 heading format (slug, no ordinal).
The **S5 caveat** is the paragraph beginning "Forward-looking caveat recorded
(D8):", inserted before the final `Status:` sentence.

```
## 327-a-lifted-versus-prepared-state-identification - ACCEPTED (corrected
conditional sub-lemma; no manuscript edit; not integrated)
Date 2026-12-30. Problem A route-(b) Missing-step sub-problem 1, STATE clause;
frontier edge A.route-b.lifted-versus-prepared-state-identification
(rank_post336 2, state untried, closure_relevance gate). Rounds 3. r1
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
closer, anchor and marker line corrected as a record only. r2 gatekeeper
ACCEPT WITH REQUIRED REVISIONS | MILESTONE none | FLAGS none | PROGRESS
improving | OPEN 0 blocking / 0 major, both r1 majors confirmed closed by
independent re-derivation. r3 applied the seven record-only corrections; no
new result and no new research, the only formula added being the general
non-symmetric form stated in the gatekeeper's own S1 snippet and now proved in
the pack: N1 the symmetry clause - {W,C_0}
requires W symmetric, a density weights the one-particle inner product so it
acts as a symmetric multiplication operator in the graph basis, and for a
weight not assumed symmetric the correct first-order term of M_e^T C_e M_e is
W^T C_0 + C_0 W, which is symmetric and reduces to {W,C_0} when W = W^T, the
headline cancellation being unaffected because it rests only on W being
shared; N2 the line citation for the Q_{X,g}-with-G=G_X-and-xi=1 sentence
corrected from appH L2582-2583 to L2578; N3 the overstated Reading-B clause
replaced - D6 excludes a density that DIFFERS between the two states, not the
booking of a shared density on the state side, the matching condition being
unchanged when W is shared, and Reading A being what the corpus forces because
W is one-particle-space data determined by the background curvature alone;
N4 the typo exi^{-1} to xi^{-1}; N6 the r1/r2 control mapping corrected (r1
D1/D1a/D1b are the r2 pack E1/E1a/E1b; D3 and D6 are new teeth for the
round-2 density model); N7 the differentiability of delta D_X and delta g
re-recorded as a standing requirement of the lifted side already implied by
the first-order Darboux setting. Pack verify_327_r3.py: 48 checks / 0
failures, a strict superset of the r2 pack's 35; self-test 24 injected
perturbations / 0 dead controls. New Part G exercises a non-symmetric W and
establishes the general form W^T C_0 + C_0 W, with the r2 anticommutator form
off by (W^T - W) C_0 as teeth; new Part H pins the N2 and N5 facts to live
bytes. No manuscript edit, no payload, no splice, no compile certificate, no
build; recorded by slug, ordinal-free; ordinal 234 stays free. Open,
unchanged: dC^prep/delta eps|_0 is not computed; omega_prep is not constructed
on nonconstant backgrounds in the Darboux-lift setting; the full identification
omega_lift = omega_prep is not established; sub-problem 1's STATE clause stays
OPEN; (H1) is unproved and is the corpus absence; (H2)'s constant-block
identification and (H3)'s exhaustiveness of the cut-side first-order data
remain inputs. Problem A is not advanced toward deriving ass:dictionary; the
construction closes nothing.
Forward-looking caveat recorded (D8): this package's hypothesis labels
(H1)-(H3) collide with the corpus rank-4 hypotheses (H1)-(H4) at appH
L3735, 33 lines after the proposed anchor at L3702; all 11 occurrences of the
form (H<n>) in appH are on that line, (ST1)-(ST3) occur 0 times across the 30
.tex files under chapters/, while (S1)/(S2) are not free (13/9 occurrences in
appH). Any future integration must spell the hypotheses out in words or rename
them. Not a defect this round: no manuscript text is proposed.
Status: Problem A remains Status: OPEN / Priority: CRITICAL PATH for the
matrix-derived label / Completion: PROGRAMME CONDITIONAL. No status, priority
or completion-label change proposed or made. Milestone: none.
```

### Corrected DRAFT — **record only, NOT proposed for integration**

Retained solely so a later integration round starts from text that already
satisfies F6, F7, F8, F9 and the N1 symmetry clause. **Not** anchored for
splicing, **not** compiled, **not** certified, and **not** proposed for
integration. Anchor *would* be the unique two-line paragraph beginning
"Missing step." at `appH` L3702 (F8); the marker line is outside the fence
(F9); the closer is the corpus idiom (F7). **The D8 caveat applies to this
text**: the labels `(H1)`–`(H3)` collide with the corpus rank-4 hypotheses at
`appH` L3735, so a future integration must spell them out in words (or rename
them) before splicing. I have kept the r2 labels here for continuity with the
text the gatekeeper reviewed, and flagged the requirement in the paragraph
above rather than silently re-labelling reviewed text.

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
alone, where \(W\) is the symmetric induced density of the graph
restriction; the cut-side factors are identical and cancel, so the
identification at first order is equivalent to matching the state-change
factors,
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

The only **token-level** change from the r2 DRAFT is the insertion of
`symmetric` before "induced density" (S1); a token diff of the two fences
reports exactly one operation (255 -> 256 tokens, one insert). The three lines
that token sits in were reflowed so that no line exceeds 74 characters, and no
other character differs.

**No stale passage elsewhere is identified for replacement.** The corrections
do not contradict any integrated statement: the 325 payload's ingredient
`(iv)` makes no resolvent-formula claim, the 326 payload's density record is
*used*, not contradicted, and `appH` L2911's split is recovered exactly at
`W = 0`. The r1/r2 formulas lived only in un-integrated proposals, so no
`PRIOR-CLAIM-ERROR` arises.

---

## Verification scripts

All under `proposals/327-a-lifted-versus-prepared-state-identification/`.
Deterministic, no RNG, `python -I -B` (isolated mode, no bytecode), exit
nonzero on any failure.

### `verify_327_r3.py` — 48 checks, 0 failures

sha256 `c5f9be0778030249611eb1367d3f62112213e1367510ef4e5cc07ba0ce7f6b28` /
33,252 B. A **strict superset** of `verify_327_r2.py` (sha256
`872aa54af35848c3a111c83e34c100155ecd0d893f6482cc82dd24f2791bf8e4` / 20,335 B,
35 checks), whose 35 checks are reproduced **unchanged** except that D1 and D2
now carry the qualifier "(W symmetric)" in their detail strings. `verify_327_r2.py`
and `verify_327_r1.py` are kept byte-identical for audit.

| Part | Checks | Content |
|---|---|---|
| **A** (12) | A1–A12 | Corpus pins and anchors: `appH` sha256 prefix `360180a3`; the one-line stem "Missing step." occurs **9** times; the two-line anchor occurs **1** time; 325/326 payload probes; the state-fence record; the `Q_{X,g}` definition; the corpus `delta P` record; "determined by the background curvature alone"; the induced-density record; the `C_0` definition; the constant-block support |
| **B** (5) | B0–B4 | The resolvent law with `V = delta D + delta g` (B1); teeth that the r1 bare formula leaves exactly `-Q_0(delta g)Q_0 != 0` (B2); the `O(eps^2)` coefficient `-V Q_0 V Q_0 != 0` (B3); the conjugation identity (B4); non-commuting teeth `[V,M] != 0` (B0) |
| **C** (5) | C1–C4b | The corpus state/cut split (C1), finite difference `1.27e-08` (C3), teeth `[C_0,Xi] != 0` (C2), and the two-state reduction (C4, C4b) |
| **D** (7) | D1–D7 | The round-2 density model on a **symmetric** `W`: the split (D1); both cut terms symmetric (D2, now qualified); teeth `{W,C_0} != 0` (D3); `W = 0` recovers the corpus split (D4); two-state cancellation (D5); teeth that a *differing* density leaves `-{delta W,C_0} != 0` (D6); finite difference `1.36e-08` with density-omitted residual `1.80` (D7) |
| **E** (4) | E1–E2 | The induced-density identities: `div(theta_0 b) = (1/2) theta_0 F` (E1), the Hessian cancellation (E1a) with antisymmetrised teeth (E1b), and orbit invariance (E2) |
| **F** (2) | F1–F2 | `Q_{X,g}\|_{eps=0} = Q_0` (F1) and the lifted factor `-Q_0(delta D + delta g)Q_0` (F2) |
| **G** (7) | **G1–G7** | **NEW, N1/N3.** The generic non-symmetric `W`: the general first-order form `C_p + [C_0,Xi] + W^T C_0 + C_0 W` (G1); teeth with the two exact identities `(W^T-W)C_0` and `{W,C_0}-{W,C_0}^T = -tr(C_0)(W^T-W)` (G2); `W^T C_0 + C_0 W` symmetric for every `W` (G3); the two forms coincide exactly when `W = W^T` (G4); the cancellation survives a non-symmetric `W` (G5); finite difference `7.36e-09` versus `5.51e+00` for the r2 form (G6); the N3 bookkeeping invariance with teeth (G7) |
| **H** (6) | **H1–H6** | **NEW, N2/N5.** The kernel sentence at L2578 and on no other line (H1); L2582 is the `D_x = L Pi` display (H2); 11 `(H<n>)` occurrences all at L3735 (H3); the anchor at L3702 with offset 33 (H4); `(ST1)`–`(ST3)` 0 occurrences across 30 `.tex` files (H5); `(S1)`/`(S2)` 13/9 in `appH` (H6) |

Matrices used. Parts B/F: `D = [[3,1,0],[1,4,-1],[0,-1,5]]`, `g = diag(2,1,0)`,
`delta D = [[0,1,1],[1,0,-2],[1,-2,0]]`, `delta g = [[1,0,0],[0,0,1],[0,1,0]]`,
`N = [[0,2,-1],[-2,0,3],[1,-3,0]]` with `[N,M] != 0`. Parts C/D: `C_0 =
[[2,1/2],[1/2,3]]`, `C_p = diag(1/4,1/2)`, `Xi = [[0,3/2],[-3/2,0]]`,
`W = diag(1/3,-1/5)` (**symmetric**, as in r2). Part G adds the concrete
**non-symmetric** `Wn = [[1/3, 1], [-1/2, -1/5]]`, so `Wn^T - Wn =
[[0,-3/2],[3/2,0]] != 0`. Part G's symbolic model uses four independent
entries `w11, w12, w21, w22`, so no accidental symmetry can hold.

### `--selftest` — 24 injected perturbations, 0 dead controls

Every control must **fail** under a perturbation that mutates a key the target
check actually reads. The 11 r2 perturbations are unchanged (`B1_drop_dg`,
`dg`, `Xi`, `C1_comsign`, `tol`, `D3_w`, `dw`, `E1b_sym`, `F1_eps`,
`exp_stem`, `exp_anchor`) and 13 new ones were added, one per new check:
`G1_target`, `G_wsym`, `G_c0sym`, `G4_sym`, `G5_diff`, `G6_anti`, `G7_diff`,
`exp_kernel_line`, `exp_display_line`, `exp_hcount`, `exp_hline`,
`exp_stcount`, `exp_s1`. All 24 fired. Baseline re-run after the perturbations:
**48 checks, 0 failures.**

### Reproduction pack

```
cd C:/Users/redgi/Projects/namcg-lab@gpu
python -I -B proposals/327-a-lifted-versus-prepared-state-identification/verify_327_r3.py
python -I -B proposals/327-a-lifted-versus-prepared-state-identification/verify_327_r3.py --selftest
python -I -B proposals/327-a-lifted-versus-prepared-state-identification/guard_draft_327_r3.py proposals/327-a-lifted-versus-prepared-state-identification/proposal-r3.md
python -I -B scripts/payload_kit.py selftest
```

Expected invariant outputs (exit code 0 in all four cases):

| Command | Expected |
|---|---|
| baseline | last line `--- summary: 48 checks, 0 failures ---`; `PASS  A1   \| 360180a3619eddab`; `PASS  B1   \| V = delta D + delta g; residual = 0`; `PASS  B2   \| residual = -Q_0 (delta g) Q_0 != 0 (teeth)`; `PASS  D1   \| d/deps\|0 = Cp + [C0,Xi] + {W,C0} (W symmetric)`; `PASS  D4   \| W=0 recovers Cp+[C0,Xi]`; `PASS  D7   \| \|fd-target\| = 1.36e-08 ; density-omitted residual = 1.80e+00 (teeth)`; `PASS  G1   \| d/deps\|0 = Cp + [C0,Xi] + W^T C_0 + C_0 W (generic W)`; `PASS  G2   \| r2 form off by (W^T-W)C_0 != 0; {W,C0}-{W,C0}^T = -tr(C_0)(W^T-W) != 0 (teeth)`; `PASS  G6   \| \|fd - (Cp+[C0,Xi]+W^T C_0+C_0 W)\| = 7.36e-09 ; r2-form residual = 5.51e+00 (teeth)`; `PASS  H1   \| sentence at line [2578] (expected [2578])`; `PASS  H3   \| (H<n>) count=11 at line(s) [3735]` |
| `--selftest` | 24 lines each starting `FIRED`, then `baseline re-run: 48 checks, 0 failures`, then `--- selftest summary: 24 perturbations, 0 dead controls; baseline 0 failures ---` |
| DRAFT guard | `guards = [] CLEAN`; `closer-token count = 1`; `process-language words = none`; `non-ASCII bytes = 0`; `positive controls injected = 21 ; dead = 0`; `RESULT: PASS` |
| kit selftest | `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)` |

Captured outputs, committed in the proposal folder:
`output_verify_327_r3.txt` (sha256
`d9dfdefab626715c6cff68e9e726093b59d39c5ab8c51b133ea867ef9dbb5136` / 2,629 B)
and `output_selftest_327_r3.txt` (sha256
`1adebdbc16c0463a30908f9ee52bc9425dbed2663c73d62ab6ecc21d3aba7f06` / 1,754 B).
Both were regenerated by the commands above at the time of writing.
`guard_draft_327_r3.py` (sha256
`c52e0b8446c725cffda325a5ed4057dc49fa2d4122eedb7f17c36aa6c583b651` / 2,625 B)
is the DRAFT guard harness; it writes nothing outside this folder.

### The DRAFT guard run (in memory; no file written outside the proposal folder)

Reproducible with `guard_draft_327_r3.py` in this folder, which extracts the
single fenced `latex` block from a proposal file and runs the shared kit's guards
on it **in memory**. Measured output on `proposal-r3.md`:

```
fence payload bytes (CRLF) = 1999
guards                     = [] CLEAN
closer-token count         = 1
process-language words     = none
non-ASCII bytes            = 0
positive controls injected = 21 ; dead = 0
RESULT: PASS
```

Config: `GuardConfig(closer_token = b"Problem~A remains OPEN",
labels = K.chapter_labels())`, payload via `K.to_crlf_payload`. The 21 injected
controls all fire, so the guard result is not vacuous. The DRAFT's fence is
1,962 characters / 35 lines with the longest line 74 characters, and a
token-level diff against the r2 DRAFT reports exactly **one** change - the
inserted token `symmetric` (255 -> 256 tokens) - plus the reflow needed to keep
every line short. This is a hygiene check on record-only text, **not** a compile
certificate; no splice, no `cert` and no build is claimed.

**Two corpus-probe notes for the gatekeeper** (unchanged from r2). Probes for
"determined by the background curvature alone" and for the one-particle-space
phrase return 0 against the raw file text and their expected count against a
whitespace-collapsed view, because `appH` wraps them across CRLF lines. The pack
builds both a raw view (`n_raw`, line-anchored probes) and a collapsed view
(`n_flat`, phrase probes). A gatekeeper re-running probes by hand against the
raw bytes will see 0 and should not read that as a missing record.

**Tool output is a check, not a proof.** The reasoning for each identity is in
"Research and reasoning"; the scripts confirm the algebra on the stated matrices
and on the symbolic 2x2 model.

---

## Decisions Taken

**D1 — Disposition (b): record by slug, no manuscript edit. CONFIRMED and
REQUIRED.** The gatekeeper requires it rather than merely permitting it; I
confirm it independently on the same four grounds. *Rejected:* (a) integration
in a later round while `dC^prep` is still unconstructed and the cut-side term
is still model-conditional; shipping a payload this round (no candidate bytes
exist, and a certificate would attest nothing). *Consequence:* no ordinal
consumed; **234 stays free**; `reports/ledger.md` is not edited by me and the
updated record text is supplied above.

**D2 — N1: state the general form AND keep the symmetric instance, rather than
choosing one.** I did both: `W^T C_0 + C_0 W` is the general statement and
`{W, C_0}` is retained as its `W = W^T` instance, with the symmetry clause
added. *Reason:* the gatekeeper offered "add the clause, or generalise the
term"; adding the clause alone would leave a formula in the record whose
validity rests on an unstated property, and generalising alone would lose the
link to the r2 text the gatekeeper reviewed. The general form costs nothing —
it is the same first-order expansion. *Rejected:* dropping `{W, C_0}` entirely
(loses continuity with r1/r2 and with the corpus's own `W = 0` record); leaving
the clause implicit. *Cost carried honestly:* the general form is still
**within the model** (claim row 6); the symmetry clause sharpens the model but
does not promote it, and whether the density enters as a multiplication factor
at all remains open.

**D3 — F2: READING A (density is cut-side). Decision unchanged; supporting
argument corrected (N3).** Reading A is retained because `W` is one-particle-
space data of the lifted algebra (`appH` L3596–3597) determined by the
background curvature alone (`appH` L3657–3659), so no state can change it.
*Corrected:* the r2 prose claimed D6 showed "Reading B would break the
cancellation". D6 shows only that a density which **differs** between the two
states does not cancel; a **shared** density booked on the state side leaves
the matching condition **unchanged** (**G7**). Reading A is therefore forced by
the corpus, not by the cancellation, and what it buys is that the stated lifted
side `-Q_0 (delta D_X + delta g) Q_0` is complete. *Rejected:* the r2
overstatement (withdrawn); switching to state-side booking (would leave the
stated lifted side incomplete for no gain, since the condition is the same).

**D4 — Part D of the pack is CONNECTED, not dropped.** Unchanged from r2. Part
D is the identity that assigns the density to the cut side. In r3 Part D is
additionally **qualified** ("W symmetric" appears in the D1/D2 detail strings)
and Part G removes the symmetry restriction by proving the general form. *Rejected:* editing `verify_327_r2.py` in place — the r2 file is
byte-pinned in the r2 review and superseding it would destroy the auditable
version; the r3 pack is a superset instead.

**D5 — RE-WORD (N7, taken).** The general resolvent law needs `delta g` to
exist and be `eps`-differentiable alongside `delta D_X`. That requirement is
recorded as
**a standing requirement of the lifted side, already implied by the
first-order Darboux setting**, not as part of the prepared-state hypothesis
(H1). *Reason:* (H1) is the *prepared state's* hypothesis (`ω_prep` quasi-free
with `C^prep_e` differentiable); placing a lifted-side requirement there was
imprecise, as the gatekeeper found. The substance is unchanged and the
hypothesis count reviewed by the gatekeeper stays at (H1)–(H3). *Rejected:*
promoting it to a fourth numbered hypothesis (changes the reviewed hypothesis
list for a standing setting requirement, and would widen the D8 label
collision); dropping the requirement (the general law needs it).

**D6 — F3's "anywhere in the repository" remains withdrawn.** Unchanged from
r2. A tree-wide absence claim requires a literal full scan, which is
undischarged. The corrected statement is scoped to the Darboux-lift
construction.

**D7 — No label change, no author decision requested.** Unchanged. No status,
priority or completion label is touched.

**D8 — Hypothesis labels: recommend spelling them out, not renumbering; the
caveat now travels in the ledger record (N5).** This package's `(H1)`, `(H2)`,
`(H3)` collide with the corpus's existing `(H1)`–`(H4)` at `appH` **L3735**,
the rank-4 derivation's four hypotheses, **33** lines after this package's
proposed anchor at **L3702**. Verified from live bytes this round: **11**
occurrences of the form `(H<n>)` in `appH`, all on L3735 (**H3**); `(ST1)`,
`(ST2)`, `(ST3)` occur **0** times across the **30** `.tex` files under
`chapters/` (**H5**); `(S1)`/`(S2)` are **not** free, **13/9** occurrences in
`appH` (**H6**). *Chosen:* recommend the spelled-out form for any future
integration, with `(ST1)`–`(ST3)` as the fallback. *New this round:* the caveat
is appended to the ledger record text, because under disposition (b) the record
is the durable artifact and a by-slug record carries no pointer to the proposal
folder. *Assessment accepted from the gatekeeper:* the collision is a notation
overlap in a future insertion, not a mathematical conflict; the two hypothesis
sets concern different objects and the sub-lemma's validity is unaffected.
*Rejected:* keeping `(H1)`–`(H3)` unchanged (the collision persists); renaming
to `(S1)`–`(S3)` (collides); re-labelling the record-only DRAFT this round
(changes text the gatekeeper reviewed without a required action asking for it;
the flag is recorded beside it instead).

**D9 — NEW: the r2 pack is not edited; `verify_327_r3.py` is a superset.**
`verify_327_r2.py` and `verify_327_r1.py` are kept byte-identical. The r3 pack
reproduces all 35 r2 checks unchanged (only the D1/D2 detail strings gain the
qualifier "(W symmetric)") and adds G and H. *Reason:* both files are
sha256-pinned in prior reviews; overwriting either would destroy the
auditable version the gatekeeper re-ran. *Rejected:* patching D7 in place to
write `M_e^T` (the r2 D7 is correct for its symmetric `W`, and the honest
record of the near-miss is the r3 G6 comment plus this decision).

---

## Milestone assessment

**None. Routine.** Fresh assessment against the `MILESTONE.md` triggers,
agreeing with the gatekeeper's r2 assessment and unchanged by r3:

- **Trigger 1** (a remaining step derived) — does not fire. `dC^prep` is
  neither constructed nor computed; round 3 derives nothing new.
- **Trigger 2** (a new no-go ruling out a class) — does not fire. No no-go
  content; the N3 correction *removes* an overstatement rather than adding an
  obstruction.
- **Trigger 3** (a merged or accepted claim shown wrong) — does not fire.
  Every correction is to un-integrated proposal text; no integrated passage is
  contradicted, and the gatekeeper re-checked this at r2.
- **Trigger 4** (status / priority / completion change) — does not fire. None
  proposed or made.
- **Trigger 5** (structural change to the NAMCG core; scope change making a
  critical-path dependency optional) — does not fire. Spacetime and the metric
  remain emergent; nothing here makes them fundamental, and no dependency is
  made optional. The symmetry clause is a property of a weight in an
  un-integrated model, not a change to a core definition.

Per the 2026-10-14 directive a bounded conditional sub-lemma is **not** a
`BREAKTHROUGH`, and none is flagged. Round 3 is record-only precision work, the
lowest-weight outcome class under the 2026-11-20 derivation-first directive;
`MILESTONE.md` lists "restatements with sharper scope, dimensional or sign
corrections to non-load-bearing text, bookkeeping" among the items that are
**not** milestones, and this round is exactly that class.

*Note for the orchestrator, not a claim:* this is round 3, so under the default
`MAX_ROUNDS` of 4 a further revision round on this item would be the last inside
the cap. The package has no open blocker and no open flag, so the natural
stopping point is an `ACCEPT` on round 3 with disposition (b) recorded by slug.

---

## Status-label recommendation

**None.** The critical-path set re-derived from `ch17-agenda.tex` L720–752 is
**A, B, C, D1, E, F, G-derived, N**, with H, I, J optional within their stated
scopes; the problem-ledger appendix records the same set with the matrix-derived
priority. This package touches no label.

Affected labels, if any were to be considered: **none**. Problem A stays
`Status: OPEN`, `Priority: CRITICAL PATH for the matrix-derived label`,
`Completion: PROGRAMME CONDITIONAL`. Sub-problem 1's STATE clause stays open.
No label edit is made in any file and none is requested.

The pre-existing `D1`/`G-derived` versus `D`/`G` naming discrepancy between
CLAUDE.md rule 1 / Chapter 17 and the problem-ledger appendix is flagged, not
resolved, and is already author-carried (ledger ordinal 233).

---

## Author decision needed

**None.** No `RESEARCHER-DECISION` or `AUTHOR-DECISION` flag is open: the r1
flag was resolved in r2 (Reading A) and its supporting argument corrected in
r3 (N3) without changing the decision; the r2 review returned `FLAGS none`.
No structural change to the NAMCG core is proposed. No scope change making a
critical-path dependency optional is proposed.

The author-carried open questions listed at ledger ordinal 233 (protocol 3(a)
literal full scan; the chunked-scan-agent mechanism; the `D1`/`G-derived`
naming; the reversed-direction route note; the `ch06` L169 record) are
**unchanged** by this round and are not mine to resolve.

---

## Remaining open step

Exactly one object, unchanged from r1 and r2:

> **Compute `dC^prep/delta eps|_0`**, or equivalently construct `ω_prep` on
> the nonconstant background within the Darboux-lift class, so that the
> matching condition
> `-Q_0 (delta D_X + delta g) Q_0 |_{lifted} = dC^state,prep/delta eps|_0`
> can be evaluated rather than stated.

Supporting steps that remain open behind it: **(H1)** quasi-freeness of
`ω_prep` with `eps`-differentiable covariances on the lifted cut algebra
(unproved; the corpus absence); **(H2)** the identification of the lifted
`eps = 0` covariance with the constant-block prepared state `C_0` and with the
restriction of `Q_{X,g}` (input); **(H3)** the exhaustiveness of the cut-side
first-order data, `Xi` together with the relabelling Jacobian density `W`
(input); and, for the model-conditional part of the F2 resolution, a corpus or
derived statement of the restricted lifted covariance **with** the density
factor, replacing `P_e = M_e O_e`. The N1 symmetry clause is now closed; it was
a statement defect, not an open step.

Ranked avenues, the gatekeeper's r2 list with r3's contributions marked:

1. **Compute `dC^prep/delta eps|_0` or construct `ω_prep`** — the single
   object, and the upstream gating problem. Most promising. The nearest corpus
   material (`appH` L7093–7113, L6843–6847) is **not** route-(b)-consumable,
   because L7113 records that the wedge chart **uses `ass:dictionary`**; this
   avenue needs a construction that does not consume the assumption.
2. **Establish (H1)** — quasi-freeness with `eps`-differentiable covariances
   on the lifted cut algebra; it gates avenue 1 and carries the corpus absence.
   At Gaussian order the half-space record (`appH` L6843–6845) suggests
   quasi-freeness may be provable rather than assumable.
3. **Replace the model `P_e = M_e O_e` with a derived restricted covariance** —
   a corpus or derived statement of the lifted restriction **with** the density
   factor. *r3 note:* N1's symmetry clause is now closed and is the cheapest
   part of this avenue; what remains is the derived form itself. This would
   upgrade claim rows 6–9 from *model* to *established*, but it removes an
   input from a conditional reduction rather than deriving the missing step, so
   under the 2026-11-20 directive it ranks below 1 and 2. It is a sub-task of
   avenue 5, not an avenue of its own.
4. **Establish (H2)** — that the lifted `eps = 0` covariance and the
   constant-block prepared state's covariance are the same object (`C_0` at
   `appH` L3096/L2914 versus `Q_{X,g}` at L2577). Discharges a hypothesis
   rather than a notational cleanup.
5. **Establish (H3) exhaustiveness** — that the cut-side first-order data is
   exhausted by `Xi` together with `W`. The density half is corpus-anchored as
   state-independent, so only exhaustiveness remains.
6. **Beyond first order** (separate edge
   `A.beyond-first-order-algebra-all-orders`).

**Derivation-first ranking (2026-11-20 directive).** Avenues 1 and 2 are the
only ones whose success criterion is positive derivation-grade data for a named
missing step, and they are ordered 1 then 2 because 2 gates 1. Avenues 3, 4 and
5 remove *inputs* from a conditional reduction rather than deriving the missing
step; under the directive they rank below 1 and 2 and should not be proposed as
the next package while 1 or 2 is open. Avenue 6 is a separate edge. **No avenue
whose only plausible outcome is a further bounded no-go is proposed, and none is
listed at the bottom of this record.** Round 3 closes no avenue; it corrects
the statement of the reduction that avenues 1–5 consume.

---

## Special instructions for the gatekeeper

**Scope limits — all of these travel with the result.** First order in the
background gradient; Darboux / Hilbert–Schmidt class; `b` smooth; Euclidean
section; **Gaussian order**; and, for the explicit cut-side term, **the model
`P_e = M_e O_e` and the symmetry of `W`** (the symmetry clause is new in r3 and
is part of the scope, not an extra hypothesis). The result says nothing about
the Lorentzian form, general non-Darboux backgrounds, orders beyond the first,
the electric centre or the gauge-invariant subalgebra, or the square-
integrable `A` class.

**What must NOT be asserted.**

- That `ω_lift = ω_prep`. Not established. The reduction is an equivalence
  under (H1)–(H3), and (H1) is unproved.
- That sub-problem 1's STATE clause, or Problem A, is closed or advanced.
- That the round-1 formula `-Q_0 (delta D_X) Q_0` is correct in general. It is
  the `delta g = 0`, `N_chi = 0` instance only.
- That the explicit cut-side term `{W, C_0}` is corpus-derived. It is
  **model-conditional**, and since r3 it is additionally **conditional on `W`
  being symmetric**; the general form is `W^T C_0 + C_0 W`. The corpus-anchored
  part is *state-independence of `W`* (`appH` L3596–3597, L3657–3659), hence
  the cancellation. Please check that any record keeps these three apart:
  model / symmetry / corpus-anchored state-independence.
- That the cancellation depends on the symmetry of `W`. It does not (**G5**);
  it depends only on `W` being shared.
- That D6 excludes state-side *booking* of the density. It excludes a density
  that **differs between the two states** only (**G7**).
- That a tree-wide absence of `ω_prep` is established. Only the
  Darboux-lift-scoped absence is (`appH` L3602–3604, L3694–3696).
- That avenue 1's corpus adjacency (`appH` L7093–7113) can be consumed
  directly for route (b). `appH` L7113 says that chart uses `ass:dictionary`.
- That the hypothesis labels `(H1)`–`(H3)` are free. They collide with the
  corpus rank-4 hypotheses at `appH` L3735; see the D8 caveat in the ledger
  record text.

**What to re-check.**

1. **S1 as applied.** That the symmetry clause in §1, claim rows 7–8 and new
   rows 21–23, the round-3 sub-lemma (§8) and the DRAFT say what the
   gatekeeper required, and that the DRAFT's only token-level change is the
   insertion of `symmetric` (verified by diff: 255 → 256 tokens, one insert).
2. **The general form.** That `W^T C_0 + C_0 W` is the correct first-order term
   of `M_e^T C_e M_e` for a general weight, that `{W, C_0}` is its `W = W^T`
   instance, and that **G2**'s deficit `(W^T - W) C_0` is stated at the right
   strength. Note that `verify_327_r3.py`'s **G6** found and corrected a real
   near-miss in its own first draft (the finite-difference target initially
   wrote `M_e` where `M_e^T` was required); the r2 pack's **D7** has the same
   shape and is correct only because its `W` is diagonal. Please confirm that
   this is recorded honestly and that no r2 *result* is affected.
3. **S2 as applied.** That the N3 replacement in the Result box (2), §2 and
   Decisions D3 no longer overstates what D6 shows, and that **G7** genuinely
   exhibits the bookkeeping invariance rather than restating it.
4. **S3/S4/S5/S6/N7 as applied.** Line by line against the snippets in
   `review-r2.md`. In particular that the ledger record text carries the D8
   caveat before the final `Status:` sentence, is pure ASCII and CR-free, and
   consumes no ordinal.
5. **The teeth controls.** `B0`, `B2`, `B3`, `B4`, `C2`, `C4b`, `D3`, `D6`,
   `D7`, `E1b` (r2) plus `G2`, `G5`, `G6`, `G7` (new) are the non-vacuity
   controls; the self-test fires all of them or their targets. The r1 control
   list's `D1b` maps to the r2/r3 pack's **`E1b`**, not to `D3`/`D6` (S6).
6. **The self-test is not vacuous.** 24 perturbations, each mutating a key the
   named check reads; all 24 fired. Please confirm each of the 13 new mutations
   changes a quantity the named check reads.
7. **The corpus probes.** Two probes need the whitespace-collapsed view
   ("Verification scripts"); a raw-byte re-run will read 0.
8. **The DRAFT guard run.** Guards CLEAN with closer-token count 1 and 0 dead
   positive controls; the r1 block on the same config reports
   `['start', 'closer-count', 'process-language']`. Please confirm the
   one-word DRAFT edit does not change the guard outcome.

**Tooling.** `payload_kit.py selftest` passes (23 controls) but no kit
operation is applied; `citecheck.py` and `label_index.py` are not applicable
(no `\cite`, no new label). No build was run because no candidate bytes exist;
if a later round integrates, the full out-of-repo compile certificate is a
precondition, against the 325/326 baseline `total 1, > 2.0pt 0, max 0.245pt`,
and the integrator must re-verify the anchor against the **working tree**, not
`HEAD`.

**No label change** is made or requested. Problem A stays `OPEN` /
`CRITICAL PATH` / `PROGRAMME CONDITIONAL`. Spacetime and the metric remain
emergent.