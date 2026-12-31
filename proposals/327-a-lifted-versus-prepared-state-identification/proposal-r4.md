# Proposal 327-a-lifted-versus-prepared-state-identification, round 4

Round 4 of the package, a wrap-up round. Addresses `review-r3.md`
(sha256 `e4a00f7c5f6747b8…` / 32,333 B) finding by finding:
**N8, N9, N11, N12 (minor, required)** and **N10 (trivial, optional — taken)**.
The r3 verdict was `ACCEPT WITH REQUIRED REVISIONS | MILESTONE none | FLAGS
none | PROGRESS improving | OPEN 0/0`, with all seven round-2 findings N1–N7
confirmed closed by independent re-derivation.

**This round contains no new mathematics, no new result and no new research.**
It applies the four required corrections using the gatekeeper's own snippets
S-A through S-D, takes the optional N10 re-word, confirms
**disposition (b) — record by slug, no manuscript edit**, and supplies the
updated ledger record text for the orchestrator. `reports/ledger.md` is **not**
edited by me. **Ordinal 234 stays free.** No payload, no `payload_kit` splice,
no generator, no PRE/INS/POST accounting, no compile certificate and no build:
**no candidate bytes exist**, so the right-margin scan and the Overfull-`\hbox`-above-2pt
check are **not applicable**.

---

## Result

**Record-only corrections applied. The named missing object `dC^prep/dε|_0` is
still not computed, `ω_prep` is still not constructed, and sub-problem 1's
STATE clause is still OPEN. Problem A is not advanced.**

**(1) N8 closed (S-A) — the trace identity is 2×2-only, and the right
hypothesis is positive-definiteness.** The r3 statement
`{W,C_0} - {W,C_0}^T = -tr(C_0)(W^T - W)` is true for 2×2 and **false for
n ≥ 3**. It is replaced by the dimension-general form

```
  {W,C_0} - {W,C_0}^T  =  -{W^T - W, C_0}                                        (D-G)
```

which holds in every dimension, and whose 2×2 specialization is the trace form
because in n = 2 the only index pair is `(1,2)` and `λ_1 + λ_2 = tr(C_0)`. The
corollary's hypothesis is corrected too: for a **positive-definite** covariance
`C_0` the eigenbasis identity `{S,C_0}_ij = (λ_i+λ_j) S_ij` with
`S = W^T - W` gives `{W,C_0}` symmetric **iff** `W = W^T` in **any** dimension,
because `λ_i + λ_j > 0` there; **"nonzero trace" is not sufficient once n ≥ 3**
and suffices only in the 2×2 case. Applied in §1 (the G2 bullet), claim row 22
(with its **"within the model"** qualifier restored), and the `ck_G2` docstring.
**No new assumption is introduced**: positive-definiteness of a covariance was
already implicit in the word "covariance" and in r3's own parenthetical "which a
positive-definite covariance has"; the correction only makes the route explicit
and drops the insufficient hypothesis. Verified independently in n = 3 by
`verify_327_r4_n8.py` (13 checks, 0 failures; 4 injected controls, 0 dead),
which reproduces the gatekeeper's numeric counterexample exactly:
`{S,C_0}_(1,2) = 99/20 = 4.95` against `tr(C_0) S_(1,2) = 9`.

**I extended the correction to three further locations in r3 that carried the
same identity**, which the review did not name: the Result box (r3 L49–50), claim
row **8** (r3 L476) and the Part G row of the pack-description table (r3
L708). Leaving them would have reproduced the defect inside the same package.
This is a scope note for the gatekeeper, not a new claim: the identity is the
same one, in the same package, and the correction is the same (see
Decisions Taken **D3**).

**(2) N9 closed (S-B) — the ledger heading is one line and the record ends with
a newline.** The r3 record split its `##` heading across two lines (74 + 58
characters), which Markdown does not parse as one heading, and it had no
trailing LF. The heading is now a single **133**-character line — within the
existing ledger heading maximum of 346 measured across all 476 `##` headings —
and the block carries a trailing LF. The **body is byte-identical to the r3
body**; only the heading join and the final newline change. The rebuilt record
is pinned at **5,734 bytes, sha256 `34968bf2e9027263…`**, matching the
gatekeeper's recommended appendable form exactly, and is reproduced by
`extract_record_327_r4.py` (13 guards, 0 failures; 12 injected mutations,
**0 dead controls**). The record contains **no** trace identity and **no**
"nonzero trace" claim, so N8 requires no change to it beyond the heading
(verified: 0 occurrences of `trace`, `tr(C`, `nonzero` in the record text).
**`reports/ledger.md` is not edited by me**; the text is supplied below for the
orchestrator.

**(3) N11 closed (S-C) — `ck_D7` now states its symmetry limit.** Its
docstring records that the expression it writes is `O^T M C M O` with `M` on
both sides, which equals the model's `O^T M^T C M O` only when `W = W^T`, so it
is a self-consistency check of the expression it builds and **cannot** expose a
symmetry gap, whereas `ck_G6` does, with `M^T` explicit. The `ck_G6` comment now
refers to "this pack's D7 (unchanged from r2)" instead of "the r2 pack's D7".
**No code change**: D7 is a valid internal-consistency check of what it writes.

**(4) N12 closed (S-D) — `ck_G7`'s docstring now says what is checked.** It
states that the bookkeeping invariance is the **group law of matrix addition**,
restated rather than derived, and that the substantive support for Reading A is
the corpus record at `appH` L3596–3597 and L3657–3659. **No code is added**:
making G7 substantive would be origination, which the gatekeeper explicitly
did not require. This also answers r3's Special-instructions item 3 honestly —
G7 restates the invariance rather than exhibiting it.

**(5) N10 taken (optional) — Special-instructions item 5 re-worded.** The r3
item named fourteen teeth as controls the self-test fires; the 24 perturbations
actually cover nine of them. The remaining five (`B0`, `B3`, `B4`, `C4b`, `D7`)
were verified by the gatekeeper by injection this round, and item 5 now says so.

**Pack: `verify_327_r4.py` — 48 checks, 0 failures; self-test 24 injected
perturbations, 0 dead controls.** The check count is **unchanged** from r3.
`verify_327_r4.py` differs from `verify_327_r3.py` only in documentation: an
AST diff with docstrings and comments blanked reports the executable code
**identical**, with both positive controls firing (a one-character code change
is detected; a docstring-only change is not). `verify_327_r3.py` is kept
**byte-identical** because `review-r3.md` pins it.

**No status, priority or completion label is changed, proposed or requested.**
Problem A stays `Status: OPEN`, `Priority: CRITICAL PATH for the matrix-derived
label`, `Completion: PROGRAMME CONDITIONAL`.

---

## Target and status

**Problem:** Problem A, route (b), Missing-step **sub-problem 1, STATE clause**
— whether the lifted quasi-free state `ω_lift` (the restriction of the Gaussian
kernel `Q_{X,g}` about `X` to the lifted algebra) is identified with the state
`ω_prep` prepared by the background dynamics.

**Exact current status, re-read from live bytes this round.** The Problem A
ledger entry (`appH` L15–17) reads verbatim:

```
\paragraph{Ledger label.}
Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
Completion: PROGRAMME CONDITIONAL.
```

and the Missing-step paragraph (`appH` L3702) begins `\paragraph{Missing step.}`
with route (a) / route (b) at L3703–3711. The standing caveat at `appH`
L3719–3721 holds and is honoured: *"Neither sub-problem is part of the statement
of Assumption~\ref{ass:dictionary}, and the two do not meet the item by
themselves"* — so even a sub-problem 1 closure would not close Problem A.
`chapters/appH-microscopic-proofs.tex` still hashes `360180a3619eddab`
(1,820,239 B) and `chapters/ch17-agenda.tex` still hashes `d21372c7cf796f05`
(40,850 B); `git status --porcelain` shows nothing under `chapters/`. The
critical-path set re-derived from `ch17-agenda.tex` L720–752 is **A, B, C, D1,
E, F, G-derived, N**; Problem A is in it. The `D1`/`G-derived` versus `D`/`G`
naming discrepancy between CLAUDE.md rule 1 / Chapter 17 and the appendix is a
**pre-existing, author-carried** discrepancy (ledger ordinal 233) and is
**not** resolved or restated here.

**Original target:** the derivation of `ass:dictionary` from the matrix model,
or the re-derivation of the other chains without it. The STATE clause is a
sub-component of route (b), not the target itself.

**Dependencies:** unchanged from r3 — the 325 payload (`appH` L3557–3634),
ingredient `(iv)` *State*; the 326 payload (`appH` L3636–3700); the Missing-step
record (`appH` L3702–3732); the colliding rank-4 hypotheses paragraph
(`appH` L3735); frontier edge
`A.route-b.lifted-versus-prepared-state-identification` (`reports/graph/frontier.yaml`
L5924–5942): `rank_post336: 2`, `state: untried`, `closure_relevance: gate`.

**DERIVED or PROGRAMME-CONDITIONAL:** **PROGRAMME-CONDITIONAL.** Nothing here
is DERIVED. Round 4 adds no result; it corrects the *statement* of a conditional
sub-lemma and the documentation of its verification pack.

---

## Source reading

**Digest + targeted reads.** `python scripts/make_digest.py --check` prints
`DIGEST STALE (head changed)` (`HEAD = 2de51a3`), which I reproduce rather than
rely on: per standing memory a digest line is not evidence of freshness on this
permanently-dirty tree, so **every pin below was re-hashed from live bytes**.
No file was unreadable. **No literal full scan is claimed**, so this proposal
does not assert one; protocol 3(c) is **not triggered** — the package ships no
manuscript edit, changes no definition, assumption, scope statement or status
passage, and the DRAFT it carries is byte-identical to the r3 DRAFT that the
gatekeeper already guarded.

| file | sha256 (16) | bytes | status |
|---|---|---|---|
| `chapters/appH-microscopic-proofs.tex` | `360180a3619eddab` | 1,820,239 | ✓ matches the r2/r3 pins |
| `chapters/ch17-agenda.tex` | `d21372c7cf796f05` | 40,850 | ✓ matches the r2/r3 pins |
| `reports/ledger.md` | `3cf686b171a79086` | 1,567,002 | ✓ read for the record precedent only; **not edited** |
| `proposal-r3.md` | `0b307730338ce5d8` | 68,697 | ✓ matches the dispatch |
| `review-r3.md` | `e4a00f7c5f6747b8` | 32,333 | ✓ matches the dispatch |
| `verify_327_r3.py` | `c5f9be0778030249` | 33,252 | ✓ matches the r3 review pin; **kept byte-identical** |

Read in full this round: `proposal-r3.md` (1,107 lines), `review-r3.md`,
`verify_327_r3.py` (839 lines), `guard_draft_327_r3.py`. Read at the
relied-upon ranges: `appH` L8–33 (the Problem A ledger entry and its status,
L15–17 verbatim) and L3698–3737 (the 326 payload closer, the Missing-step
paragraph L3702–3732, and the rank-4 hypotheses paragraph L3735, which carries
the colliding `(H1)`–`(H4)` labels). Every number quoted below is either
machine-pinned by a script in this folder or was pinned by the r3 pack and
re-run here unchanged.

---

## Research and reasoning

### 0. Disposition of the review findings

| Finding | Weight | Action this round | Where |
|---|---|---|---|
| **N8** trace identity asserted unqualified | minor, required | **S-A applied**; dimension-general form + positive-definite route; verified in n = 3 | Result box (1), §1, claim rows 8 and 22, the Part G table row, the `ck_G2` docstring |
| **N9** ledger heading wraps; no trailing LF | minor, required | **S-B applied**; 133-char single-line heading + trailing LF, body byte-identical | ledger record text below; `extract_record_327_r4.py` |
| **N10** item 5 overstates teeth coverage | trivial, optional | **taken**; re-worded | Special instructions item 5 |
| **N11** `ck_D7` lacks the symmetry qualifier; `ck_G6` mis-attributes | minor, required | **S-C applied**; docstring note + comment re-worded; no code change | `verify_327_r4.py` |
| **N12** `ck_G7` claims more than it tests | minor, required | **S-D applied**; docstring restated; no code added | `verify_327_r4.py` |
| **O1–O3** observations | none | noted; no action required | — |

No finding is disputed. No finding required new mathematics.

### 1. N8 — the dimension-general statement, derived

Let `C_0` be symmetric and `S = W^T - W`, so `S` is antisymmetric. Then, using
only `(XY)^T = Y^T X^T` and `C_0^T = C_0`,

```
  {W,C_0}^T  =  (W C_0 + C_0 W)^T  =  C_0 W^T + W^T C_0  =  {W^T, C_0},

  hence   {W,C_0} - {W,C_0}^T  =  {W - W^T, C_0}  =  -{S, C_0}.        (D-G)
```

This is dimension-general — no property of `n = 2` is used (**E1**, n = 3
generic symbolic). It says immediately that `{W,C_0}` is symmetric **iff**
`{S,C_0} = 0`.

**Where the trace form came from, and why it is 2×2-only.** Diagonalise
`C_0 = U Λ U^T` with `U` orthogonal and `Λ = diag(λ_1, …, λ_n)`, and put
`Ŝ = U^T S U` (still antisymmetric). Then

```
  U^T {S,C_0} U  =  Ŝ Λ + Λ Ŝ,      (Ŝ Λ + Λ Ŝ)_ij  =  (λ_i + λ_j) Ŝ_ij.
```

so `{S,C_0} = 0` iff `(λ_i + λ_j) Ŝ_ij = 0` for every pair `i < j`. Two
consequences:

- **n = 2.** The only pair is `(1,2)` and `λ_1 + λ_2 = tr(C_0)`, so
  `{S,C_0} = tr(C_0) S` and (D-G) becomes the trace form
  `{W,C_0} - {W,C_0}^T = -tr(C_0)(W^T - W)` — exact in 2×2 only. The sign is
  **plus**: `{J,C_0} = +tr(C_0) J` for `J = [[0,1],[-1,0]]` (**E3**, **E4**;
  the flipped sign fails, **E5**). This is why the r3 `ck_G2` check was green:
  it builds 2×2 matrices.
- **n ≥ 3.** The pairs `(i,j)` and `(k,l)` are different, so no single scalar
  `tr(C_0)` reproduces `(λ_i + λ_j)`; the trace form is **false** (**E2**,
  generic symbolic, and **E11**, the numeric positive-definite counterexample
  `{S,C_0}_(1,2) = 99/20` against `tr(C_0) S_(1,2) = 9`).

**The correct hypothesis is positive-definiteness, not "nonzero trace".** On
the antisymmetric basis the map `S ↦ {S,C_0}` is diagonal with entries
`λ_i + λ_j`, so its determinant is `∏_{i<j}(λ_i + λ_j)`. Positive-definiteness
makes every factor strictly positive, hence the determinant is nonzero and
`{S,C_0} = 0` forces `S = 0`, i.e. `W = W^T`; the converse is immediate. That
is the **iff** in any dimension (**E6**, **E7**, **E8** with
`det = 192 = (3+1)(3+5)(1+5)`, **E12**, **E13**). "Nonzero trace" does **not**
suffice once n ≥ 3, because it does not exclude `λ_i + λ_j = 0` for some pair:
`C_0 = diag(1,1,-1)` has `tr(C_0) = 1 ≠ 0` and `λ_1 + λ_3 = 0`, and
`S = E_13 - E_31 ≠ 0` gives `{S,C_0} = 0` — a symmetric `{W,C_0}` with
`W ≠ W^T` (**E9**). In n = 2 the two conditions coincide, since the single
factor *is* `tr(C_0)` (**E10**). The sharp statement is therefore: the iff holds
whenever `λ_i + λ_j ≠ 0` for all `i ≠ j`, and positive-definiteness is the
natural sufficient condition.

**Corrected passage (S-A applied), replacing the r3 §1 G2 bullet and claim row
22:**

```
The second identity is dimension-specific: in the 2x2 model,
\{W,C_0\}-\{W,C_0\}^T=-\operatorname{tr}(C_0)(W^T-W),
whose dimension-general form is
\{W,C_0\}-\{W,C_0\}^T=-\{W^T-W,\,C_0\}.
For a positive-definite covariance C_0 the eigenbasis identity
\{S,C_0\}_{ij}=(\lambda_i+\lambda_j)S_{ij} with S=W^T-W gives
\{W,C_0\} symmetric if and only if W=W^T, in any dimension;
"nonzero trace" suffices only in the 2x2 case.
Established within the model (G2 teeth; G4).
```

**What is NOT claimed.** The sub-lemma remains a statement about the
round-2/3 density model `P_e = M_e O_e` on a 2×2 block, conditional on the
corpus-induced-density reading. The n = 3 results above are about the *algebraic
identity*, not about the model: they say the corrected statement is not
dimension-limited, not that the model is. Nothing here derives the missing step.

### 2. N9 — the ledger record form

The r3 record's heading was `## 327-…-identification - ACCEPTED (corrected`
(74 characters) followed by `conditional sub-lemma; no manuscript edit; not
integrated)` (58 characters). An ATX heading is one line, so the title would
have truncated at "(corrected" and the remainder would have parsed as body
text. The fix joins the two lines with a space, giving a **133**-character
heading — inside the existing maximum of 346 characters over the 476 `##`
headings already in `reports/ledger.md` — and appends a trailing LF, per the
standing ledger-append lesson (a missing trailing LF merged the `## 188` header
on 2026-12-10).

Three forms were re-derived and compared against the pins in `review-r3.md`,
all three matching:

| form | bytes | sha256 (16) | pin |
|---|---|---|---|
| r3 fence as supplied, no trailing LF | 5,733 | `df235a4c69f67f8d` | MATCH |
| r3 fence + 1 trailing LF | 5,734 | `438ae212a655ccfc` | MATCH |
| **N9 one-line heading + trailing LF (recommended)** | **5,734** | **`34968bf2e9027263`** | **MATCH** |

The **body is byte-identical** to the r3 body (guard-checked), so the record
still carries the D8/N5 caveat before its final `Status:` sentence, and the
verdict history it records is unchanged. The record contains no trace identity
and no "nonzero trace" claim, so N8 does not touch it. **I do not write to
`reports/ledger.md`**; the orchestrator appends the block below after asserting
it ends with `\n` and that the *appended block* is pure ASCII and CR-free (never
the whole ledger file, which carries em-dashes and 4 legacy CRs).

### 3. N11 — what `ck_D7` does and does not test

`ck_D7` computes `F(s) = O^T (M (C_0 + s C_p) M) O` with `M = 1 + s W` — `M` on
both sides, no `M^T` — and differentiates it. Because both sides of its
comparison are built from the same expression, it passes for a **non-symmetric**
`W` (the gatekeeper measured a residual of `1.99e-08` under injection). It is
therefore a correct *internal-consistency* check of the expression it writes,
and it verifies a weaker statement than the model claims: it cannot expose the
symmetry gap. `ck_G6` writes `M^T` explicitly and does expose it. The r3
disclosure of this near-miss was honest and is corroborated; the only defect was
that the qualifier lived in `_D()`, `ck_D1` and `ck_D2` but not in `ck_D7` —
the check whose *expression* carries the assumption. The docstring now says so,
and the `ck_G6` comment points at "this pack's D7 (unchanged from r2)" rather
than at the r2 pack, since byte-identical code lives in both. **No r2 or r3
result is affected**: every Part D weight in this package is symmetric, so
`M^T = M` and the asserted conditions are unchanged.

### 4. N12 — what `ck_G7` does and does not test

`ck_G7` computes `(A+T) - (B+T) - (A-B) == 0` with `T = W^T C_0 + C_0 W` and a
teeth `T_2 = T + d·diag(0,1)`. Clause 1 holds for **any** `A`, `B`, `T`: it is
the group law of matrix addition, and no model quantity (`W`, `C_0`, `Ξ`, the
lifted/prepared split) enters. The teeth is likewise pure arithmetic. The
docstring now states this plainly and names the corpus record at `appH`
L3596–3597 and L3657–3659 as the substantive support for Reading A. **No new
code is added** — turning G7 into a substantive verification would require
deriving that the density is legitimately shareable between the two sides,
which is a property of the lifted state and not of matrix algebra; that would be
origination, and the gatekeeper explicitly did not require it. The decision
(Reading A) and its corpus grounding are unchanged from r3.

### 5. N10 — the teeth-coverage prose

The r3 Special-instructions item 5 named fourteen teeth (`B0`, `B2`, `B3`, `B4`,
`C2`, `C4b`, `D3`, `D6`, `D7`, `E1b`, `G2`, `G5`, `G6`, `G7`) as controls the
self-test fires "or their targets". The 24 perturbations cover **nine** of them
(`B2`, `C2`, `D3`, `D6`, `E1b`, `G2`, `G5`, `G6`, `G7`). The other five were
verified by the gatekeeper by injection this round (`B0` with `V := I`, `B3`
with `δD = δg = 0`, `B4` with `N := I`, `D7` with `W := 0` and with
`tol := 1e-30`, and `C4b`, which reads no config key and is structurally
non-vacuous); the gatekeeper reports **0 dead controls**. Item 5 is re-worded
accordingly below. The substance was never in doubt; only the prose
overstated.

### 6. Comparison with the original target

The original target is the derivation of `ass:dictionary` or the re-derivation
of the other chains without it. Round 4 advances neither. It corrects the scope
of one algebraic identity inside an un-integrated proposal and the documentation
of the pack that verifies it. The STATE clause remains open for the reason
recorded in rounds 1–3.

---

## Claim classification

Rows changed this round are marked **(r4)**. Rows 1–7 and 9–21 are unchanged
from r3 and are reproduced so the classification is complete and checkable.

| # | Statement | Class |
|---|---|---|
| 1 | State/cut split `d/dt\|_0[e^{-tXi}(C_0+tC_p)e^{tXi}] = C_p + [C_0,Xi]` (`appH` L2911) | **established** (integrated; re-verified **C1**) |
| 2 | Resolvent law `d/deps(M_0+eps V)^{-1}\|_0 = -Q_0 V Q_0`, exact, no commuting hypothesis | **established** (**B1**; truncation teeth **B3**) |
| 3 | Conjugation identity `-Q[N,M]Q = [N,Q]` for `Q = M^{-1}` | **established** (**B4**, `[N,M] != 0`) |
| 4 | The corpus record `delta Q = -Q_x delta P Q_x` has the resolvent shape with `V = delta P` the first-order change of `mathsf D_x + g` | **established** for the *form*; the corpus's own identification of `delta P` with the `[N_chi,.]`/`[mathcal L_s,.]` combination is **taken as given, not re-derived** |
| 5 | The round-1 formula `-Q_0 (delta D_X) Q_0` | **established only within the stated instance** `delta g = 0`, `N_chi = 0`; an **extra assumption** in general |
| 6 | The lifted restriction map models as `P_e = M_e O_e`, `M_e = 1 + eps W` | **model** (modelling choice; the corpus does not write the density factor into the restricted covariance) |
| 7 | `d/deps\|_0[P_e^T C_e P_e] = dC^state/deps\|_0 + [C_0,Xi] + {W,C_0}` | **established within the model, for symmetric `W`** (**D1**, **D7** finite difference `1.36e-08`; **D7** is a self-consistency check of the expression it writes and cannot expose a symmetry gap, r4/N11) |
| 8 | Both cut-side terms are symmetric | **established within the model, for symmetric `W`** (**D2** — *(r3, N1: D2 uses the pack's diagonal `W`)*). In general `W^T C_0 + C_0 W` is symmetric for **every** `W` once `C_0` is symmetric (**G3**), while ***(r4, N8)*** `{W,C_0} - {W,C_0}^T = -{W^T-W,C_0}` in every dimension; its 2×2 specialization `-tr(C_0)(W^T-W)` is false for n ≥ 3 (**E2**, **E11**). `{W,C_0}` is symmetric **iff** `W = W^T` for a **positive-definite** `C_0`, in any dimension; "nonzero trace" suffices only in 2×2 (**E8**–**E10**) |
| 9 | `W = 0` recovers the corpus split `appH` L2911 exactly | **established** (**D4**) — conservative extension, not replacement |
| 10 | `W` is one-particle-space data of the lifted algebra, determined by the background curvature alone | **established** (corpus `appH` L3596–3597, L3657–3659; identity re-verified **E1**, **E1a**, **E2**) |
| 11 | Hence the density term is state-independent, shared, and cancels between the two states | **established conditional on** both states living on the same lifted cut algebra (a well-definedness precondition, not an extra hypothesis); **unaffected by the symmetry of `W`** (**G5**, r3) |
| 12 | A density that **differs between the two states** breaks the cancellation | **established within the model** (**D6**: residual `-{delta W, C_0} != 0`). *N3 correction:* this does **not** exclude booking a **shared** density on the state side — the matching condition is unchanged then (**G7**, which restates the group law of matrix addition rather than deriving the invariance, r4/N12) |
| 13 | (H1) `ω_prep` quasi-free with `eps`-differentiable covariances on the lifted cut algebra | **unresolved** — the corpus absence; the gating hypothesis |
| 14 | (H2) shared `C_0` at `eps = 0`; `C_0` identified with the restriction of `Q_{X,g}` | **input** (hypothesis). Constant-block *support* corpus-anchored `appH` L4487–4489 (**A12**); the *identification* is part of (H2), not notation |
| 15 | (H3) same cut dressing `Xi` **and** same relabelling Jacobian density `W` | **input** (hypothesis); corpus support for state-independence at rows 10–11 |
| 16 | First-order identification equivalent to matching the state-change factors | **conditional** on (H1)–(H3) |
| 17 | `dC^prep/delta eps\|_0` | **unresolved** — the named missing step; not computed |
| 18 | `ω_lift = ω_prep` | **not established** |
| 19 | The sub-lemma closes sub-problem 1's STATE clause | **not claimed (false)**; it localises the gap |
| 20 | The package's value | **diagnostic**; not a derivation of the missing step |
| 21 | **(r3, N1)** For `M_e = 1 + eps W` with `W` **not** assumed symmetric, `d/deps\|_0[M_e^T C_e M_e] = C_p + [C_0,Xi] + W^T C_0 + C_0 W` | **established within the model** (**G1**, residual exactly 0 on a generic symbolic `W`; **G6** finite difference `7.36e-09`) |
| 22 | **(r3, N1; corrected r4, N8)** `{W, C_0}` is the correct term **only** for `W = W^T`; for generic `W` the r2 form is off by `(W^T - W) C_0 != 0`, and ***(r4)*** the antisymmetric part is `-{{W^T-W, C_0}}` in every dimension, of which `-tr(C_0)(W^T-W)` is the 2×2 specialization only | **established within the model** (**G2** teeth; **G4**; the dimension-general form verified in n = 3 by **E1**) |
| 23 | **(r3, N3)** With `W` shared, booking the density on the state side leaves the matching condition unchanged; it changes only for differing densities | **established as arithmetic** (**G7**, both clauses); the *shareability* of the density is a property of the lifted state and is **not** established here |
| 24 | **(r4, N8, new)** For symmetric `C_0` the map `S ↦ {S,C_0}` on antisymmetric `S` is diagonal in the eigenbasis with entries `λ_i + λ_j`, so its determinant is `∏_{i<j}(λ_i+λ_j)`; it is injective whenever no two eigenvalues sum to zero, and positive-definiteness is sufficient | **established** (pure matrix algebra; **E6**–**E10**, **E13**; outside the density model, so it is not model-conditional) |

Row 22's classification carries the **"within the model"** qualifier that rows
7, 8 and 21 already carried and that r3 dropped. Row 23 is re-worded to match
the N12 finding. Row 24 is new; it is a statement about matrices, not about the
model, and it is the reason the N8 hypothesis is positive-definiteness. No row
is strengthened: rows 8 and 22 are *narrowed* (a 2×2-specific identity replaced
by a dimension-general one plus an explicit scope limit).

---

## Proposed changes

### No manuscript edit. Disposition (b), confirmed.

`chapters/`, `bib/`, `figs/`, `code/`, `agents/`, `.claude/`, build files,
`reports/` and `MILESTONE.md` are **untouched**. No payload source, no
generator, no `payload_kit` splice, no PRE/INS/POST accounting, no out-of-repo
compile certificate, and no build: **no candidate bytes exist**, so the right-margin
scan and the Overfull-`\hbox`-above-2pt check are **not applicable** this round.
`scripts/citecheck.py` is not applicable (no `\cite`, `bib/` unmodified).
`scripts/label_index.py` is not applicable (no label added).
`scripts/payload_kit.py selftest` passes (23 positive controls) but no kit
operation is applied to any file.

**Disposition (b) — record by slug — is confirmed, and I confirm it rather than
merely accepting it.** The gatekeeper states that nothing in r3 warrants
(a) integration; the four grounds still hold and r4 adds no new reason to
integrate: (i) round 4 adds **no result**, only scope corrections to a
conditional sub-lemma; (ii) the Missing step (sub-problem 1, STATE clause) is
**not** derived, so no status, priority or completion classification may move
(`CLAUDE.md` rules 2 and 3; no closure by scope); (iii) the corrected clause is
a scope-limited statement about a 2×2 model block conditional on the
corpus-induced-density reading, and integrating it would put model-scoped text
into the problem-ledger appendix without the derivation that would justify it;
(iv) disposition (b) consumes **no ordinal** — `reports/ledger.md` L9987
`Next free ledger ordinal 234; next proposal ID 327.` stays free and no
`## 327` heading exists yet.

**Ordinal 234 stays free** for the next integrated item. `reports/ledger.md` is
**not** edited by me.

### Ledger record text (updated for N9; for the orchestrator)

Pure ASCII, CR-free, **single-line** slug heading with no ordinal, trailing LF,
body byte-identical to the r3 record. Pinned: **5,734 bytes**, sha256
`34968bf2e9027263123f0d62962a0a18119cce2c354ac63cf9b7b7d964a99ff4`. The same
bytes are on disk as `ledger_record_327_r4.txt` in this folder, so the
orchestrator can append the file instead of retyping the block. The
**D8/N5 caveat** is the paragraph beginning "Forward-looking caveat recorded
(D8):", before the final `Status:` sentence. Append only after asserting the
block ends with `\n`, and assert ASCII/CR-freedom on the **appended block**,
never on the whole ledger file.

```
## 327-a-lifted-versus-prepared-state-identification - ACCEPTED (corrected conditional sub-lemma; no manuscript edit; not integrated)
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

### Corrected DRAFT — **unchanged from r3; record only, NOT proposed for integration**

The DRAFT is **byte-identical** to the r3 DRAFT: none of N8–N12 touches it (it
contains neither the trace identity nor any trace-hypothesis claim), and
re-labelling reviewed text without a required action asking for it is
rejected (r3 decision D8). It is retained so a later integration round starts from text that already
satisfies F6–F9 and the N1 symmetry clause, and so the guard can be re-run on
this round's file. **Not** anchored for splicing, **not** compiled, **not**
certified, and **not** proposed for integration. Anchor *would* be the unique
two-line paragraph beginning "Missing step." at `appH` L3702; the marker line
is outside the fence; the closer is the corpus idiom. **The D8 caveat applies**:
the labels `(H1)`–`(H3)` collide with the corpus rank-4 hypotheses at `appH`
L3735, so a future integration must spell them out in words (or rename them)
before splicing.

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

**No stale passage elsewhere is identified for replacement.** The corrections
do not contradict any integrated statement: the trace identity never reached the
manuscript (the gatekeeper re-checked every integrated passage this package
touches and found none contradicted), so no `PRIOR-CLAIM-ERROR` arises, and the
r1/r2 formulas lived only in un-integrated proposals.

---

## Verification scripts

All under `proposals/327-a-lifted-versus-prepared-state-identification/`.
Deterministic, no RNG, run as `python -I -B` (isolated mode, no bytecode), exit
nonzero on any failure.

### `verify_327_r4.py` — 48 checks, 0 failures (count unchanged from r3)

Built from `verify_327_r3.py` by `build_pack_r4.py`, which asserts every anchor
occurs exactly once before writing. `verify_327_r3.py` is **not** edited: it is
sha256-pinned in `review-r3.md` and kept byte-identical. Five text edits are
applied — an r4 header block and the four docstring/comment corrections (S-A on
`ck_G2`, S-C on `ck_D7` and the `ck_G6` comment, S-D on `ck_G7`). **No asserted
condition, config key, control or expected count changes.**

| Part | Checks | Content |
|---|---|---|
| **A** (12) | A1–A12 | Corpus pins and anchors, unchanged from r3 |
| **B** (5) | B0–B4 | The resolvent law and its teeth, unchanged |
| **C** (5) | C1–C4b | The corpus state/cut split and the two-state reduction, unchanged |
| **D** (7) | D1–D7 | The density model on a **symmetric** `W`; **D7** now carries the N11 symmetry note |
| **E** (4) | E1–E2 | The induced-density identities, unchanged |
| **F** (2) | F1–F2 | `Q_{X,g}\|_{eps=0} = Q_0` and the lifted factor, unchanged |
| **G** (7) | G1–G7 | The symmetry clause; **G2**'s docstring now carries the N8 scope; **G7**'s docstring now states what it checks |
| **H** (6) | H1–H6 | The N2/N5 record facts pinned to live bytes, unchanged |

### `verify_327_r4_astdiff.py` — 3 guards, 0 failures

Proves `verify_327_r4.py` differs from `verify_327_r3.py` only in documentation:
both files are parsed, every docstring is blanked, and the normalized AST dumps
are compared function by function plus for the `CHECKS` and `PERTURBATIONS`
tables. Result: **executable code IDENTICAL**. Both positive controls fire —
**CTRL-A** a one-character code change is **detected**; **CTRL-B** a
docstring-only change is **not** detected.

### `verify_327_r4_n8.py` — 13 checks, 0 failures; self-test 4 perturbations, 0 dead

The independent N8 verification (Section 1 above). It is a **separate** script
and adds **no** check to the pack, so the pack count stays at 48.

| Check | Content |
|---|---|
| **E1** | (D-G) `{W,C_0}-{W,C_0}^T = -{W^T-W,C_0}` in n = 3, generic symbolic (**residual identically 0**) |
| **E2** | teeth: the trace form **fails** in n = 3 (generic symbolic) |
| **E3** | the trace form **holds** in n = 2, generic symbolic |
| **E4** | 2×2 collapse `{J,C_0} = +tr(C_0) J` — the sign is **plus** |
| **E5** | teeth: the flipped sign fails |
| **E6** | eigenbasis identity `{S,C_0}_ij = (lam_i+lam_j) S_ij` on a diagonal `C_0` |
| **E7** | the same identity through an orthogonal diagonaliser of a concrete positive-definite `C_0` (`U^T C_0 U = diag(3,1,5)`, `U` orthogonal) |
| **E8** | `det = 192 = ∏_{i<j}(λ_i+λ_j) ≠ 0` and all `λ_i > 0` ⟹ `{S,C_0}=0` forces `S=0`, unique solution |
| **E9** | teeth: `C_0 = diag(1,1,-1)`, `tr = 1 ≠ 0`, kernel dimension 2 — an explicit `S ≠ 0` with `{S,C_0} = 0`, so "nonzero trace" is insufficient in n ≥ 3 |
| **E10** | in n = 2 with `tr(C_0) ≠ 0` the only solution is `S = 0`, so the trace hypothesis suffices there and only there |
| **E11** | the gatekeeper's numeric positive-definite counterexample in exact rationals: `{S,C_0}_(1,2) = 99/20` against `tr(C_0) S_(1,2) = 9` |
| **E12** | instance of the iff: a non-symmetric `W` gives a non-symmetric `{W,C_0}` (teeth); a symmetric `W` gives a symmetric one |
| **E13** | the `C_0` used by E7/E12 is asserted symmetric with eigenvalues `[1,3,5]`, all positive |

### `extract_record_327_r4.py` — 13 guards, 0 failures; self-test 12 mutations, 0 dead

Rebuilds the ledger record from the r3 fence in the N9 form, re-derives all
three pinned forms (all MATCH), and writes `ledger_record_327_r4.txt`. Guards
cover the single-line heading, its 133-character length, byte-identity of the
body, the trailing LF, ASCII/CR/BOM freedom, the absence of an ordinal, the D8
caveat's position, the absence of the trace identity, and the absence of any
left-over wrapped-heading fragment. The 12 injected mutations include the r3
defect itself (the heading re-split) and all fire.

### `guard_r4_text.py` — 6 guards on this proposal, 5 positive controls

Checks that the `latex` fence in `proposal-r4.md` is byte-identical to the r3
DRAFT; that every **block** (contiguous run of non-blank lines) stating the
trace identity carries a dimension/scope marker somewhere in that block, so the
identity cannot be read as dimension-general; that every block asserting the
"nonzero trace" hypothesis is corrected or scoped; that claim row 22 carries
"within the model"; that there is no process language; and that the corrected
statements are present. Block granularity is deliberate: a bullet or paragraph
is the unit a reader takes in. All five injected controls fire, including one
that strips every marker from a trace block.

### `splice_r4_placeholders.py` and `patch_r4_text.py` — build steps, already applied

`splice_r4_placeholders.py` filled this file's two placeholders from the r3
bytes rather than retyping them: the ledger record from the r3 fence rebuilt in
the N9 form, and the DRAFT fence copied verbatim. It is idempotent — re-run, it
finds no placeholder, verifies the spliced result and exits 0.
`patch_r4_text.py` applied three text patches (moving a dimension qualifier onto
the line that states the identity, rewording one negative sentence) and widened
two marker lists in `guard_r4_text.py`; re-running it exits nonzero by design,
because its anchors have been consumed. Neither touches anything outside this
folder.

### Reproduction pack

```
cd C:/Users/redgi/Projects/namcg-lab@gpu
P=proposals/327-a-lifted-versus-prepared-state-identification
python -I -B $P/build_pack_r4.py
python -I -B $P/verify_327_r4.py
python -I -B $P/verify_327_r4.py --selftest
python -I -B $P/verify_327_r4_astdiff.py
python -I -B $P/verify_327_r4_n8.py
python -I -B $P/verify_327_r4_n8.py --selftest
python -I -B $P/extract_record_327_r4.py
python -I -B $P/extract_record_327_r4.py --selftest
python -I -B $P/guard_draft_327_r3.py $P/proposal-r4.md
python -I -B $P/guard_r4_text.py
python -I -B $P/splice_r4_placeholders.py
python -I -B scripts/payload_kit.py selftest
```

Two further scripts are **build steps already applied**, not checks:
`splice_r4_placeholders.py` filled the two placeholders in this file from the
r3 bytes (it is idempotent - re-run, it verifies the spliced result and exits
0), and `patch_r4_text.py` applied the three text patches and two guard-marker
widening described under "Verification scripts". Re-running `patch_r4_text.py`
exits nonzero by design, because its anchors have been consumed.

Expected invariant outputs (exit code 0 in every case):

| Command | Expected |
|---|---|
| `build_pack_r4.py` | `source verify_327_r3.py  33252 B  sha256 c5f9be0778030249  (pin MATCH)`; `anchor guards: 5 edits, CLEAN`; five `applied` lines; `wrote verify_327_r4.py : 36213 B  sha256 2bf0260bfcd0ea80  roundtrip OK` |
| `verify_327_r4.py` | last line `--- summary: 48 checks, 0 failures ---`; `PASS  A1   \| 360180a3619eddab`; `PASS  D1   \| d/deps\|0 = Cp + [C0,Xi] + {W,C0} (W symmetric)`; `PASS  D7   \| \|fd-target\| = 1.36e-08 ; density-omitted residual = 1.80e+00 (teeth)`; `PASS  G1   \| d/deps\|0 = Cp + [C0,Xi] + W^T C_0 + C_0 W (generic W)`; `PASS  G6   \| \|fd - (Cp+[C0,Xi]+W^T C_0+C_0 W)\| = 7.36e-09 ; r2-form residual = 5.51e+00 (teeth)`; `PASS  H1   \| sentence at line [2578] (expected [2578])`; `PASS  H3   \| (H<n>) count=11 at line(s) [3735]` |
| `verify_327_r4.py --selftest` | 24 `FIRED` lines; `baseline re-run: 48 checks, 0 failures`; `--- selftest summary: 24 perturbations, 0 dead controls; baseline 0 failures ---` |
| `verify_327_r4_astdiff.py` | `r3 -> r4 executable code: IDENTICAL`; `CTRL-A … -> DETECTED`; `CTRL-B … -> NOT detected (correct)`; `--- summary: 3 guard(s), 0 failure(s) ---` |
| `verify_327_r4_n8.py` | last line `--- summary: 13 checks, 0 failures ---`; `PASS  E8   \| det = 192 = prod_(i<j)(lam_i+lam_j) != 0 and all lam_i > 0 => S = 0`; `PASS  E9   \| tr(C_0) = 1 != 0 but kernel dim 2: S != 0 with {S,C_0} = 0 (teeth)`; `PASS  E11  \| {S,C_0} != tr(C_0) S exactly (teeth); e.g. (1,2) entry 99/20 vs 9` |
| `verify_327_r4_n8.py --selftest` | 4 `FIRED` lines; `baseline re-run: 13 checks, 0 failures`; `--- selftest summary: 4 perturbations, 0 dead controls; baseline 0 failures ---` |
| `extract_record_327_r4.py` | three `PIN MATCH` lines; `heading length == 133  133`; `wrote ledger_record_327_r4.txt : 5734 B  34968bf2e9027263  roundtrip OK`; `--- summary: 13 guards, 0 failures ---` |
| `extract_record_327_r4.py --selftest` | 12 `FIRED` lines; `--- selftest summary: 12 mutations, 0 dead controls; baseline 0 failures ---` |
| `guard_draft_327_r3.py proposal-r4.md` | `fence payload bytes (CRLF) = 1999`; `guards = [] CLEAN`; `closer-token count = 1`; `process-language words = none`; `non-ASCII bytes = 0`; `positive controls injected = 21 ; dead = 0`; `RESULT: PASS` |
| `guard_r4_text.py` | 6 `PASS` lines; 5 `FIRED` controls; `--- summary: 6 guards, 0 failures; 5 controls, 0 dead ---` |
| `splice_r4_placeholders.py` (re-run) | `no placeholder left - already spliced; verifying instead`; 5 `OK` lines; `--- summary: 5 guards, 0 failures ---` |
| `payload_kit.py selftest` | `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)` |

Captured outputs are committed in this folder: `output_build_pack_327_r4.txt`,
`output_verify_327_r4.txt`, `output_selftest_327_r4.txt`,
`output_verify_327_r4_astdiff.txt`, `output_verify_327_r4_n8.txt`,
`output_selftest_327_r4_n8.txt`, `output_extract_record_327_r4.txt`,
`output_extract_record_327_r4_selftest.txt`, `output_splice_r4.txt`,
`output_guard_draft_327_r4.txt`, `output_guard_r4_text.txt`.

**Two output identities worth recording.** `output_verify_327_r4.txt` is
**byte-identical** to `output_verify_327_r3.txt` (both 2,629 B, sha256
`d9dfdefab626715c…`), and `output_selftest_327_r4.txt` is **byte-identical** to
`output_selftest_327_r3.txt` (both 1,754 B, sha256 `1adebdbc16c0463a…`). That
is the expected consequence of D4: no printed detail string, count or control
changed, so the r4 run reproduces the r3 run exactly. Any difference would mean
an executable change slipped in, which `verify_327_r4_astdiff.py` separately
excludes.

### File pins for this round

This file cannot pin its own hash, so its own sha256 is recorded by the
gatekeeper on acceptance; every *other* artifact is pinned below.

| file | bytes | sha256 (16) | note |
|---|---|---|---|
| `proposal-r1.md` … `review-r3.md` | — | — | prior rounds, unmodified this round |
| `verify_327_r4.py` | 36,213 | `2bf0260bfcd0ea80` | 48 checks; documentation-only vs r3 |
| `verify_327_r3.py` | 33,252 | `c5f9be0778030249` | **unchanged**; matches the r3 review pin |
| `verify_327_r4_n8.py` | 13,468 | `ec5f95679e44dbca` | 13 checks; separate from the pack |
| `verify_327_r4_astdiff.py` | 4,893 | `97553b23bffaf2df` | 3 guards, 2 controls |
| `extract_record_327_r4.py` | 9,175 | `0df28c30411ff61c` | 13 guards, 12 mutations |
| `guard_r4_text.py` | 7,054 | `8f6a4ce28eaf1e55` | 6 guards, 5 controls |
| `build_pack_r4.py` | 8,639 | `7e254fe926d9a9fc` | regenerates the r4 pack from pinned r3 bytes |
| `splice_r4_placeholders.py` | 5,711 | `29a414128d15ef92` | one-shot, idempotent verify path |
| `patch_r4_text.py` | 4,110 | `efb7955638b47ac4` | one-shot build step, already applied |
| `ledger_record_327_r4.txt` | 5,734 | `34968bf2e9027263` | the appendable N9 form; matches the r3 review pin |

**Tool output is a check, not a proof.** The reasoning for every identity is in
"Research and reasoning" §1; the scripts confirm the algebra on the stated
matrices and on the generic symbolic models.

---

## Decisions Taken

**D1 — Disposition (b): record by slug, no manuscript edit. CONFIRMED.** The
gatekeeper states nothing in r3 warrants (a) integration; I confirm on the same
four grounds (§"Proposed changes"). *Rejected:* (a) integration while
`dC^prep` is unconstructed and the cut-side term is model-conditional; shipping
a payload this round (no candidate bytes exist, so a certificate would attest
nothing). *Consequence:* no ordinal consumed; **234 stays free**;
`reports/ledger.md` is not edited by me.

**D2 — NEW: the pack is a new file `verify_327_r4.py`, not an in-place edit of
`verify_327_r3.py`.** `review-r3.md` pins `verify_327_r3.py` at sha256
`c5f9be0778030249…`, and r3 decision D9 keeps every prior pack byte-identical
for audit. Editing r3 in place would destroy the auditable version the
gatekeeper re-ran and byte-compared. `build_pack_r4.py` regenerates the r4 pack
from the pinned r3 bytes with five asserted single-occurrence anchors, and
`verify_327_r4_astdiff.py` proves the result differs only in documentation.
*Rejected:* in-place docstring edits (loses the pinned artifact); a patch file
(harder to re-run than a regeneration script).

**D3 — NEW: the N8 correction is applied to five locations, three of which the
review did not name.** The trace identity appears in `proposal-r3.md` at the
Result box (L49–50), §1's G2 bullet (L269–270), claim row 8 (L476), claim row
22 (L490) and the Part G table row (L708). The review named §1, row 22 and the
`ck_G2` docstring. Correcting only the named ones would leave the same defective
identity standing three times in the same package, which is worse than
over-applying a correction the finding plainly motivates. The extra edits are
the *same* substitution, add no claim, and are flagged here so the gatekeeper
can check them. *Rejected:* correcting only the named locations (leaves the
defect in the package); deleting the identity everywhere (loses the 2×2 fact,
which is true and is what `ck_G2` checks).

**D4 — NEW: `ck_G2`'s printed detail string is left unchanged.** The r4 pack's
`G2` still prints, **in the 2×2 model it builds**,
`{W,C0}-{W,C0}^T = -tr(C_0)(W^T-W) != 0 (teeth)`. That is true for 2×2 only,
and the docstring immediately above it now states the scope. Changing the
printed string would invalidate the expected-output table the gatekeeper
verified at r3, for a cosmetic gain.
*Rejected:* appending "(2x2 model)" to the detail string (changes the
reproduction-pack expectation the gatekeeper already checked); leaving the
docstring unqualified (that was the N8 finding). If the gatekeeper prefers the
suffix, it is a one-line change and the expected-output line updates with it.

**D5 — N10 taken.** Item 5 is re-worded to say the self-test perturbs nine of
the named teeth and that the remaining five were verified by the gatekeeper by
injection this round. *Rejected:* adding the five perturbations to the r4 pack
(would change the control count from 24 and the check surface, for a prose
issue the gatekeeper rated trivial and already resolved by its own injection).

**D6 — NEW: no new check is added to the pack; the count stays at 48.** The N8
dimension-general claims live in the separate `verify_327_r4_n8.py`. *Reason:*
the dispatch requires the check count to be kept; the N8 correction is a scope
correction to a statement, and the gatekeeper verified the n = 3 algebra itself.
*Rejected:* folding E1–E13 into the pack (changes the count and the review
surface for no mathematical gain).

**D7 — No label change, no author decision requested.** Unchanged from r3. No
status, priority or completion label is touched, proposed or requested.

---

## Milestone assessment

**None. Routine.** Fresh assessment against the `MILESTONE.md` triggers,
agreeing with the gatekeeper's r3 assessment:

- **Trigger 1** (a remaining step derived) — does not fire. `dC^prep` is
  neither constructed nor computed; round 4 derives nothing.
- **Trigger 2** (a new no-go ruling out a class) — does not fire. No no-go
  content. The N8 correction *narrows* a statement; it rules nothing out.
- **Trigger 3** (a merged or accepted claim shown wrong) — does not fire. The
  trace identity never reached the manuscript; N8 is a defect in an
  un-integrated proposal, and the gatekeeper re-checked every integrated
  passage and found none contradicted. **No `PRIOR-CLAIM-ERROR`.**
- **Trigger 4** (status / priority / completion change) — does not fire. None
  proposed or made.
- **Trigger 5** (structural change to the NAMCG core; scope change making a
  critical-path dependency optional) — does not fire. Spacetime and the metric
  remain emergent; nothing here makes them fundamental, and no dependency is
  made optional.

This is the listed non-milestone class: *"restatements with sharper scope,
dimensional or sign corrections to non-load-bearing text, bookkeeping."* Per the
2026-10-14 directive a corrected conditional sub-lemma is **not** a
`BREAKTHROUGH`, and none is flagged.

---

## Status-label recommendation

**None.** The critical-path set re-derived from `ch17-agenda.tex` L720–752 is
**A, B, C, D1, E, F, G-derived, N**, with H, I and J optional within their
stated scopes; the problem-ledger appendix records the same set with the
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

**None.** No `RESEARCHER-DECISION` or `AUTHOR-DECISION` flag is open: the r1
flag was resolved in r2 (Reading A) and its supporting argument corrected in r3
(N3) without changing the decision; the r2 and r3 reviews both returned
`FLAGS none`. No structural change to the NAMCG core is proposed. No scope
change making a critical-path dependency optional is proposed.

The author-carried open questions at ledger ordinal 233 (protocol 3(a) literal
full scan; the chunked-scan-agent mechanism; the `D1`/`G-derived` naming; the
reversed-direction route note; the `ch06` L169 record) are **unchanged** by this
round and are not mine to resolve.

---

## Remaining open step

Exactly one object, unchanged from r1, r2 and r3:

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
factor, replacing `P_e = M_e O_e`. N8 was a statement defect, not an open step,
and is now closed.

Ranked avenues, the gatekeeper's r3 list, with r4's contribution marked:

1. **Most promising — derive the symmetry clause from the corpus rather than
   positing it.** The N3 reading is anchored at `appH` L3596–3597 and
   L3657–3659; a derivation that the induced density on the lifted one-particle
   space is a *symmetric* multiplication operator in the graph basis would
   upgrade the sub-lemma from conditional to derived and would be a genuine step
   on the STATE clause. This is the upstream gating relation for route (b).
   *r4:* unaffected; N8 concerns the algebra of the model, not this derivation.
2. **Second — extend the 2×2 block result to the actual dimension of the lifted
   one-particle space.** The corpus does not state that the lifted one-particle
   space is two-dimensional. *r4: this avenue is now cheaper on the algebra
   side* — `verify_327_r4_n8.py` **E1/E8/E12** show the corrected symmetry
   statement is dimension-general and needs only positive-definiteness, so what
   remains is the *model* dimension, not the identity.
3. **Third — the state-side/cut-side bookkeeping at `appH` L2909–2914.** *r4
   note (N12):* `G7` shows the invariance is trivial once a *shared* density is
   assumed; the open content is whether the density is legitimately shareable
   between the two sides, which is a property of the lifted state, not of matrix
   algebra.
4. **Fourth — the gauge-term identification at L2577–2597.** N2 fixed the
   anchor; the identification itself remains an input to the sub-lemma.

**Derivation-first ranking (2026-11-20 directive).** Avenue 1 is the only one
whose success criterion is positive derivation-grade data for a named missing
step, and it ranks first. Avenue 2 ranked second at r3; N8 discharges its
*algebraic* half - the symmetry statement is now known to be dimension-general -
so what remains there is the corpus question of the lifted one-particle space's
dimension, which is not derivation-grade. It therefore ranks below avenue 1 and
alongside avenues 3 and 4, which remove *inputs* from a conditional reduction
rather than deriving the missing step. **No avenue whose only plausible outcome
is a further bounded no-go is proposed, and none is listed at the bottom of this
record.** Round 4 closes no avenue.

---

## Special instructions for the gatekeeper

**Scope limits — all of these travel with the result.** First order in the
background gradient; Darboux / Hilbert–Schmidt class; `b` smooth; Euclidean
section; **Gaussian order**; and, for the explicit cut-side term, **the model
`P_e = M_e O_e` on a 2×2 block with `W` symmetric**. The n = 3 results of
`verify_327_r4_n8.py` are about matrix algebra, not about the model, and do not
extend the model's scope. The result says nothing about the Lorentzian form,
general non-Darboux backgrounds, orders beyond the first, the electric centre or
the gauge-invariant subalgebra, or the square-integrable `A` class.

**What must NOT be asserted.**

- That `ω_lift = ω_prep`. Not established. The reduction is an equivalence
  under (H1)–(H3), and (H1) is unproved.
- That sub-problem 1's STATE clause, or Problem A, is closed or advanced.
- That the identity `{W,C_0} - {W,C_0}^T = -tr(C_0)(W^T - W)` is
  dimension-general. **It is 2×2-only and false for n ≥ 3 (N8).** The
  dimension-general form is `-{W^T-W, C_0}`.
- That "nonzero trace" is a sufficient hypothesis for `{W,C_0}` symmetric ⟹
  `W = W^T`. **It is not, once n ≥ 3 (N8)**; positive-definiteness is.
- That the explicit cut-side term `{W, C_0}` is corpus-derived. It is
  **model-conditional** and, since r3, **conditional on `W` being symmetric**;
  the general form is `W^T C_0 + C_0 W`. The corpus-anchored part is
  *state-independence of `W`* (`appH` L3596–3597, L3657–3659), hence the
  cancellation. Keep the three apart: model / symmetry / corpus-anchored
  state-independence.
- That the cancellation depends on the symmetry of `W`. It does not (**G5**);
  it depends only on `W` being shared.
- That D6 excludes state-side *booking* of the density, or that **G7** exhibits
  the bookkeeping invariance. D6 excludes a density that **differs between the
  two states**; **G7** restates the group law of matrix addition (N12).
- That a tree-wide absence of `ω_prep` is established. Only the
  Darboux-lift-scoped absence is (`appH` L3602–3604, L3694–3696).
- That avenue 1's corpus adjacency (`appH` L7093–7113) can be consumed directly
  for route (b). `appH` L7113 says that chart uses `ass:dictionary`.
- That the hypothesis labels `(H1)`–`(H3)` are free. They collide with the
  corpus rank-4 hypotheses at `appH` L3735; see the D8 caveat in the ledger
  record text.

**What to re-check.**

1. **S-A as applied**, in all five locations (§1, claim rows 8 and 22, the
   Result box, the Part G table row) and in the `ck_G2` docstring — including
   the three locations the review did not name (**D3**), and that the
   "within the model" qualifier is restored on row 22 as on rows 7, 8 and 21.
2. **The N8 algebra independently**, not from the pack: that
   `{W,C_0} - {W,C_0}^T = -{W^T-W,C_0}` is dimension-general, that the trace
   form is 2×2-only with sign **plus**, and that the sharp hypothesis is
   `λ_i + λ_j ≠ 0` for all `i ≠ j` with positive-definiteness sufficient.
   `verify_327_r4_n8.py` **E1**–**E13** are the machine evidence; the reasoning
   is in §1.
3. **S-B as applied.** That the rebuilt record's heading is one 133-character
   line, that the body is byte-identical to the r3 body, that the block ends
   with a trailing LF, and that its sha256 is `34968bf2e9027263…`. Confirm the
   record still needs no N8 edit (it contains no trace identity).
4. **S-C and S-D as applied**, and that **no executable code changed**:
   `verify_327_r4_astdiff.py` reports IDENTICAL with both controls firing, and
   the pack still runs 48 checks / 0 failures with 24 perturbations / 0 dead.
5. **The teeth controls (re-worded per N10).** The non-vacuity controls are
   `B0`, `B2`, `B3`, `B4`, `C2`, `C4b`, `D3`, `D6`, `D7`, `E1b` (r2) plus `G2`,
   `G5`, `G6`, `G7` (r3). **The self-test perturbs nine of them** (`B2`, `C2`,
   `D3`, `D6`, `E1b`, `G2`, `G5`, `G6`, `G7`); **the remaining five (`B0`, `B3`,
   `B4`, `C4b`, `D7`) were verified by the gatekeeper by injection this round**
   (r3 review, "Checks performed"), with 0 dead controls. The r1 control list's
   `D1b` maps to the r2/r3/r4 pack's **`E1b`**, not to `D3`/`D6` (S6).
6. **The self-test is not vacuous.** 24 perturbations, each mutating a key the
   named check reads; all 24 fired on the r4 pack.
7. **The corpus probes.** Two probes need the whitespace-collapsed view (r3
   "Verification scripts"); a raw-byte re-run will read 0.
8. **The DRAFT guard run.** The r4 DRAFT is byte-identical to the r3 DRAFT, so
   `guard_draft_327_r3.py` on `proposal-r4.md` must report the same
   `fence payload bytes (CRLF) = 1999`, `guards = [] CLEAN`, closer-token count
   1 and 21 positive controls with 0 dead.

**Tooling.** `payload_kit.py selftest` passes (23 controls) but no kit operation
is applied; `citecheck.py` and `label_index.py` are not applicable (no `\cite`,
no new label). No build was run because no candidate bytes exist; if a later
round integrates, the full out-of-repo compile certificate is a precondition,
against the 325/326 baseline `total 1, > 2.0pt 0, max 0.245pt`, and the
integrator must re-verify the anchor against the **working tree**, not `HEAD`.

**No label change** is made or requested. Problem A stays `OPEN` /
`CRITICAL PATH` / `PROGRAMME CONDITIONAL`. Spacetime and the metric remain
emergent.