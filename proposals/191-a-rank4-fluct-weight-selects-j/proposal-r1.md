# Proposal 191-a-rank4-fluct-weight-selects-j, round 1

## Result

**Bounded negative, derivation-grade, with an exact hypothesis class.** The matrix theory
does **not** supply a selection weight for the rank-4 complex structure, within the class of
functionals of the recorded matrix data. Three components, each independently checkable:

1. **Recorded degeneracy of the quadratic datum (cited, not re-derived).** appH L1374 records
   that the unitaries `Y(1⊗V)Y*`, for every unitary `V` of `K` commuting with
   `e ↦ ē(−1−·)`, leave `S_2` invariant, are not of the symmetry class that fixes the
   background, and give other one-particle spaces with the same properties; hence `j_P` is
   selected *only* by requiring a symmetry of the action that fixes the background. Every
   functional of `S_2` — the Gaussian weight `exp(−cS_2)`, every perturbative weight of the
   matrix integral at quadratic order — therefore takes the same value on every member of the
   family and selects none.

2. **Tensor-factor separation (derived; verified).** The recorded operators act on the `H`
   factor and the candidate family acts on the `K` factor, so they commute and every functional
   of the fluctuation built from the recorded operators is family-invariant. A functional that
   would separate the members would have to see the `K` factor, which no recorded datum does.
   This is the structural mechanism behind component 1 and it extends it from `S_2` to the whole
   recorded operator set (Hessian, coordinates, inverse bivector, charge).

3. **Definability obstruction (derived from recorded inputs; verified).** A matrix-integral
   weight on the fluctuation space is not definable from the recorded data: the Hilbert–Schmidt
   trace of a transferred operator is `Tr(A)·dim K`, which diverges because `dim K = ∞`
   (appH L1502–1506), and no regulated trace on the fluctuation space is defined anywhere in the
   appendix (eight closers of the rank-4 chain record "a regulated trace" among the things not
   treated: L1393, L1450, L1472, L1521, L1546, L1569, L1592, L1603).

**Comparison side (derived).** The charge acts on the `H` factor alone (appH L1589), is
independent of the measurable field `υ ↦ e_υ` (L1469, L1500), and the transfer identity, the
content of the lifting rule on the transfer form and the item-190 evaluability confinement are
statements about the `H` factor. The modular comparison therefore has a left-hand side that does
not depend on the member of the family, so it selects none. The selection of the complex
structure is logically **prior to and independent of** the item-189/190 programme.

**Conclusion.** On this background no weight, measure or functional built from the recorded
matrix data selects a member of the family of candidate one-particle spaces. The selection of
`j_P` remains the stated symmetry input (review-182 input (a)) and not a derived datum. This
forecloses the "Gaussian / one-loop matrix weight selects `j_P`" route (review-182 avenue 2, as
a trace-built weight) and redirects the target to the four avenues ranked below.

**This closes nothing in Problem A.** No input is removed. Problem A stays
`OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL`.

## Target and status

- **Problem.** Problem A: matrix-to-modular map (appH `sec:status-A`, L12–20).
- **Current status, re-read live at PRE L15–20:** `Status: OPEN. Priority: CRITICAL PATH for the
  matrix-derived label. Completion: PROGRAMME CONDITIONAL.`
- **Chapter 17 gating, re-read live.** ch17 L671–676: Problems A and E are not placed in the
  critical-path sequence; each removes a premise (Assumption `ass:dictionary`,
  `ass:lorentzian`) that several items use, so either may be attacked at any point; a derivation
  of B or F that still invokes `ass:dictionary` is DERIVED only after Problem A is. ch17
  L693–710: the label *Completed infrared derivation (matrix-derived)* applies only if all
  critical-path problems are DERIVED, and DERIVED means no remaining assumed premise.
- **Original target of this edge** (frontier `A.map.rank4-fluct-weight-selects-j`, rank 4,
  chain-4 head, state `untried`): a matrix-integral weight about the rank-4 stationary point
  that selects `j_P`, or some other `j_V`, replacing the selection input — review-182-r1 avenue
  2, verbatim at review-r1.md L152: "A matrix-integral weight about this point that selects
  j_P, or some other j_V. This would replace input (a)."
- **Dependencies.** Downstream of items 188–190 (lifting rule appH L1562–1566; content on the
  transfer form L1571–1592; evaluability confinement L1594–1603). Constrained by the item-155
  measure-triple bounded class (appH L376–399) and by the adversary-P A4 divergent-trace hazard.
- **Classification: PROGRAMME-CONDITIONAL.** This is a sub-lemma of the Missing step
  (appH L1605–1612), not the Missing step. It is DERIVED only in the sense of a bounded negative
  with a stated hypothesis class.

## Source reading

**Digest + targeted reads.** `scratch/digest.md` read first (head `d50e162`, chapters-hash
`704ea7bbf0556f6d`, `dirty-chapters: yes`; `DIGEST CURRENT` is vacuous on this tree, so every
load-bearing pin was re-hashed against the working tree before use — see Verification scripts).
Not a full scan; protocol 3(c) does not fire (insert-only payload, no definition, assumption,
scope statement or status passage changed) and 3(a) is not due (next full scan ordinal 118).

Read in full: the Problem A ledger entry (appH L12–20); the rank-4 stationary point and its Weyl
pairs and trace (L146–208); the extension-selection and matrix-measure bounded class
(L326–465); the Euler-element classification and the comparison requirement (L1300–1322); the
quadratic fluctuations paragraph in full (L1323–1394); the charge `K_0` paragraph (L1396–1451);
the specification of `H_quad` (L1453–1472); the two readings (L1474–1521); the factorwise
calculus (L1523–1546); the modular-comparison paragraph (L1548–1569); item 189 (L1571–1592);
item 190 (L1594–1603); the Missing step (L1605–1612). ch17 L660–719. The frontier edge record
and its post110–post114 notes. review-182-r1 findings and avenues. review-190-r1 findings.
`sme-scout-20261210-1436.md` in full.

**Pins re-hashed live before any use** (the tree is dirty since the author's commit `d50e162`):

| file | sha1 | bytes | CRLF lines |
|---|---|---|---|
| `chapters/appH-microscopic-proofs.tex` | `a003755ca56f31bee5e49fb0fc8678d1def67197` | 1,162,614 | 5,944 |
| `bib/namcg.bib` (not touched) | `998b517f4569af2a6923c067ed5ec48f603ab4f3` | 42,597 | 1,415 |

Both match the dispatch pins exactly. No file outside `proposals/191-*/` was written.

## Research and reasoning

### The question, stated precisely

After item 190 the physical-selection question is one-hop: any `H_quad` whose modular comparison
*is* the recorded identity has its one-particle operator `h` in the transfer form
`T = {A⊗1_{K_>}}`, and on `T` the comparison forces `A = 2k + c·1`. The residual question is
whether the matrix theory itself picks out a member of the family of candidate one-particle
spaces — equivalently, a complex structure `j_V` — replacing the symmetry input.

### The recorded family and the recorded selection input

appH L1364 proves uniqueness of the complex structure that is orthogonal for `Re Tr(ab)`,
commutes with a one-parameter orthogonal group without fixed vectors and makes its generator
positive; for the Plancherel flow this gives `j_P` and `h_fl = Y(H⊗K_>)`,
`K_> = L²({Re q > −1/2})` (L1365–1371). L1373 records that `j_P` commutes with `D`, the gauge
map, the ghost operator and conjugation by `π(G_π)`. L1374 records the degeneracy:

> "The same holds for `Y(1⊗V)Y*` for every unitary `V` of `K` that commutes with
> `e↦ē(−1−·)` …; these leave `S_2` invariant but are not of the class above, and their positive
> complex structures give other one-particle spaces with the properties stated here, so `j_P` is
> selected only by requiring a symmetry of the action that fixes the background."

So the manuscript already records (i) the family, (ii) its invariance of `S_2`, and (iii) that
the selection principle is the stabilizer symmetry. review-182-r1 finding 1 (L99–105) records
that the factorization properties "do not discriminate `j_P`. Only the inherited-from-S
restriction selects it", and that the Weyl symplectic form is built from the trace form and
`j_P` and is not supplied by `S_2`.

### Component 2: the tensor-factor separation (the new derivation)

The recorded structure is a tensor factorization. appH L1340–1342: `Y` is a unitary from
`H⊗K` onto the Hilbert–Schmidt operators on `H`. L1349: `D = Y(D_H⊗1)Y*`, so the Hessian acts on
the `H` factor. L1476–1487 and L1538: the derivations `[X_k,·]` transport to `X_k⊗1`, the
commutator matrix transports to `iΘ̂_kl⊗1`, and the inverse transports by the factorwise
calculus; L1589 states the consequence outright — "the charge, built from `Θ̂^{-1}`, the
coordinates and the commutators, acts on the `H` factor alone and cannot see an operator that
mixes the multiplicity factor". The candidate family (L1374) is `Y(1⊗V)Y*`, which acts on the
`K` factor.

Operators on different tensor factors commute. Hence for every recorded operator `O` (of the
form `O_H⊗1`) and every family unitary `U_V = 1⊗V`,

```
U_V O = O U_V ,   U_V unitary,
```

and for any functional `F(a) = Re⟨a, O a⟩` of the fluctuation built from the recorded operators,

```
F(U_V a) = Re⟨U_V a, O U_V a⟩ = Re⟨a, U_V* O U_V a⟩ = Re⟨a, O a⟩ = F(a).
```

The recorded quadratic form is of this shape (`S_2` is built from `D`), so the recorded invariance
of L1374 is the instance of this identity, and the same identity extends it to every functional of
the recorded operators: the Hessian spectrum, the one-loop determinant, the heat kernel, the
ζ-regularized determinant, the resolvent, and every perturbative weight of the matrix integral at
quadratic order. A functional that would separate the members would have to act non-trivially on
the `K` factor; no recorded datum does, because the isometry data `e`, `e_υ` and `K_R` are stated
inputs the charge does not see (L1393, L1500) and the charge is independent of `e_υ` (L1469).

**Honest limitation, recorded.** I did **not** re-derive appH's specific trace-form quadratic
form `S_2 = (1/2g²)Σ w_k Tr(a_k(Da)_k)` (L1327) from the factorization. A finite-dimensional
probe of the naive matrix-trace form `Tr(a D_H a)` under a right-multiplication action does
**not** reproduce the invariance; the invariance holds for the tensor-inner-product form
`Re⟨a,(D_H⊗1)a⟩`, which is what the verification script checks. Whether appH's trace form and
the tensor inner product identify on the fluctuation space is not settled here, and the payload
therefore cites L1374 rather than re-deriving it. Pinning this identification down is a
remaining open step (see below); it would upgrade component 1 from cited to derived but would not
change the conclusion, since L1374 records the invariance either way.

### Component 3: the definability obstruction

appH L1502–1506 records `Tr_HS(Y(A⊗1)Y*) = Tr(A)·dim K` with `dim K = ∞`, so the trace of the
transferred charge diverges. A matrix-integral weight on the fluctuation space is a functional
built from such traces; with `dim K = ∞` and no regulated trace defined in the appendix, it is not
definable from the recorded data. This is independent of components 1–2: even a weight that broke
the degeneracy would first have to be defined.

### Why this escapes (and does not contradict) the item-155 bounded class

appH L376–399 bounds a **different** selection: the self-adjoint extensions of the chart-side
symmetric odd member `S = G_{n,j,n+1}`, labelled by a unitary `U` between defect spaces, on this
background and this density. Its conclusion is that every functional of the measure triple
`(ρ, ⋆, Tr)` is blind to `U` and that positivity excludes the whole family at once. The complex
structure `j_V` is a different object (a polarization of the fluctuation space, not an extension
parameter of a chart-side operator), so L376–399 does not cover it. The payload says this
explicitly. What the two share is the phenomenon: the matrix side yields exclusion data, not
selection data.

### Why the comparison cannot select either

The comparison is `2π(−iK_0) = −ln Δ_M`. Its left-hand side is `dΓ_F` of the one-particle charge,
and the charge acts on the `H` factor alone (L1589), so the left-hand side does not depend on the
member. The item-189 content and the item-190 confinement are statements about the transfer form
and the `H` factor, and they hold verbatim for the transfer form of every member. So the
comparison selects the same charge for every member and selects no member. (The right-hand side's
dependence on the member is not settled here: the modular group of the standard subspace is
`Δ_{L_H}^{it}⊗1` (L1378), which does not involve `V`, but the algebra `M` and the state `Ψ_F`
are not analysed for the `V`-twisted spaces. This is recorded as an open step, not claimed.)

### Comparison with the original target

The original target asked for a weight that **selects**. The result is that no recorded weight
**can** select, with the hypothesis class stated. The target is therefore not met; it is bounded.
Per the author directive of 2026-11-20 the bounded negative is reported with the relaxations it
leaves open, ranked derivation-first.

## Claim classification

| # | Claim | Class |
|---|---|---|
| C1 | The family `Y(1⊗V)Y*` leaves `S_2` invariant; `j_P` is selected only by the stabilizer symmetry | **Established, cited** (appH L1374; not re-derived here) |
| C2 | Recorded operators act on the `H` factor, the family on the `K` factor; they commute | **Established derivation** from recorded structure (L1349, L1374, L1476–1487, L1538, L1589); verified |
| C3 | Every functional of the fluctuation built from the recorded operators is family-invariant; a separating functional would have to see `K` | **Conditional** on C2; verified in a finite-dimensional tensor model |
| C4 | `Tr_HS(Y(A⊗1)Y*) = Tr(A)·dim K` diverges; no regulated trace is defined | **Established, cited** (L1502–1506) + **verified** consistency |
| C5 | A matrix-integral weight on the fluctuation space is not definable from the recorded data | **Conditional** on C4 and on the absence of a regulated trace |
| C6 | The comparison's left-hand side is member-independent; the comparison selects none | **Conditional** on C2/C3 and on the charge paragraph |
| C7 | The item-155 bounded class covers a different selection and does not cover `j_V` | **Established, cited** (L376–399, read in full) |
| C8 | appH's trace-form `S_2` and the tensor inner product identify on the fluctuation space | **Unresolved** — recorded as a remaining step, not claimed |
| C9 | The right-hand side `−ln Δ_M` is member-independent | **Unresolved** — not claimed |

No claim is a phenomenological input or a fit. No citation is added; the only references used are
`def:rhoD` and `def:Uent`, both verified to exist (ch06 L133 and L293) and both already used by
the preceding paragraphs.

## Proposed changes

One file, one insert-only hunk. **No existing sentence is edited, removed or replaced.**

### `chapters/appH-microscopic-proofs.tex`

- **Anchor** (unique two-line; the heading alone occurs 9 times raw and must never be used):
  - first line: `\paragraph{Missing step.}`
  - second line begins: `An error-controlled identification of the algebraic inclusion generated`
  - live at **PRE L1605–1606**; the two-line anchor occurs exactly once (verified).
- **Insertion point:** immediately before the anchor, consuming the anchor's preceding blank line
  per the canonical join. The payload ends `CRLF CRLF`.
- **What is kept:** everything outside the payload byte-identical. In particular appH L1566,
  L1569, L1590, L1592, L1602–1603 (the item-188 scoped sentences and the item-189/190
  surviving-datum sentences and closers) are **not** touched and the integrator must not edit them.
- **Payload:** `payload_src_r1.tex` (LF on disk), 13 lines, one paragraph, 14 CRLF lines after
  normalisation. Heading: *"The recorded matrix data supplies no selection weight for the complex
  structure."* Closes with the single scoped status sentence and the explicit
  "and close nothing in Problem~A." No `\label`, no `\cite`, no status or priority language, no
  fixed critical-problem list, no process language.
- **Byte chain:** PRE `a003755ca56f31bee5e49fb0fc8678d1def67197` (1,162,614 B, 5,944 lines) →
  POST `fa0c7fbeb6d87a07101b950c44b67e7a41657ebb` (1,166,979 B). INS (CRLF, splice this form,
  never the LF source) `a3b9676692d67926f9326edbaf10429aaf0e88a5` (4,365 B, CRLF 14). LF source
  `1dac1a4ba1696a5ec61f6d72fab953441b66717c` (4,349 B, 13 lines). Anchor moves PRE L1605 →
  POST L1619; payload occupies POST L1605–1618.
- **Stale passages elsewhere:** none. The payload refines no existing sentence; it records a
  bounded negative adjacent to the item-189/190 paragraphs and before the Missing step.

## Verification scripts

All in `proposals/191-a-rank4-fluct-weight-selects-j/`. Re-run commands and expected invariant
outputs:

### `s191_family.py` — the selection degeneracy

```
python s191_family.py
```
Expected final line: `ALL CHECKS PASS`; `checks run: 24   controls: 20   failures: 0`.
Finite-dimensional model of the recorded tensor structure (`H = C^m`, `K = C^n`,
`D = kron(D_H, I_n)`, `U_V = kron(I_m, V)`), over four dimension pairs `(m,n) ∈ {(2,2),(3,2),
(3,3),(4,3)}` with random Hermitian `D_H`, random unitary `V`, and a control unitary `W` on the
`H` factor that does not commute with `D_H`. Checks: family commutes with the Hessian; family
fixes the Hessian operator (`U D U* = D`, not merely its spectrum — the spectrum is a unitary
invariant and would be vacuous); recorded quadratic form invariant; H-factor functional invariant;
multiplicity-sector functional **not** invariant (the boundary); Gaussian weight invariant.
Every check has a control that must fire; the boundary assertion has a `control_holds` witness
(scalar `C` restores invariance) proving it is not a tautology.
Output saved to `s191_family-out.txt`.

### `s191_trace.py` — the definability obstruction

```
python s191_trace.py
```
Expected final line: `ALL CHECKS PASS`; `checks run: 11   controls: 2   failures: 0`.
Checks `Tr(Y(A⊗1)Y*) = Tr(A)·dim K` exactly for `dim K ∈ {1,2,3,5,8,13}`; linear growth with no
finite limit; controls: a mixed operator breaks the form, a non-unitary transfer breaks it, a
traceless `A` gives zero at every `dim K` (so the divergence is not a norm artifact), with
`control_holds` witnesses for the last two. Output saved to `s191_trace-out.txt`.

### Teeth accounting (item 190 finding F1)

Two controls were found **vacuous on the first run** and were fixed before acceptance:
the Hessian-spectrum control (a spectrum is a unitary invariant, so the control could never fire —
replaced by an operator-identity check with a non-commuting-unitary control) and the
multiplicity-functional control (wrong perturbation supplied — replaced by a `control_holds`
witness). A third vacuous control in `s191_trace.py` (K1/K3 used `control` where the predicate is
true) was fixed the same way. **Final state: 0 vacuous controls, 0 dead controls.** Every control
fires on a perturbed input.

### Generator and certificate

```
python -X utf8 make191_r1.py        # writes appH-spliced-r1.tex, splice-r1.txt
python -X utf8 cert191_r1.py        # out-of-repo pdflatex certificate
```
`make191_r1.py` runs `payload_kit.selftest()` first (**SELFTEST PASS, 23 positive controls
fired**), then the PRE pin, escape-survival (item 144), eight content pins with mutation controls,
negative pins, the kit payload guards over 598 chapter labels, anchor-uniqueness, blank-line-join
and idempotence controls, and the POST byte accounting. **CTRL FIRED: 6 in the generator + 23 in
the kit selftest = 29; CTRL DEAD: 0.**
`cert191_r1.py` verifies the POST pin and runs the out-of-repo certificate. Result:
**CERT PASS** — `rc=[0,0,0,0]`, 0 undefined citations, 0 undefined references, 0 multiply defined,
0 Overfull hbox > 2pt (max 0.000pt), 527 pages, all three probes found, `git diff --check` rc=0
with the injected trailing-space control firing (rc=2). Output saved to `cert191_r1-out.txt`.

### Reproduction pack

1. `python -c "import hashlib;b=open('chapters/appH-microscopic-proofs.tex','rb').read();print(hashlib.sha1(b).hexdigest(),len(b),b.count(b'\r\n'))"`
   → `a003755ca56f31bee5e49fb0fc8678d1def67197 1162614 5944`.
2. `python s191_family.py` → `ALL CHECKS PASS`, 24 checks / 20 controls / 0 failures.
3. `python s191_trace.py` → `ALL CHECKS PASS`, 11 checks / 2 controls / 0 failures.
4. `python -X utf8 make191_r1.py` → `PRE sha1 a003755…`, `POST sha1 fa0c7fbe…`, 1166979 B,
   `SELFTEST PASS`, all CTRL lines fired.
5. `python -X utf8 cert191_r1.py` → `CERT PASS`, 527 pages, 0 overfull > 2pt.

## Decisions Taken

1. **Headline shape: bounded negative, not a positive selection.** The dispatch prefers a
   positive derivation-grade weight. I attempted the positive route and it is blocked by the
   recorded degeneracy (appH L1374) and by the absence of a definable weight (L1502–1506, eight
   closers). Reporting a fabricated or over-claimed positive would violate rule 6. The negative is
   therefore the honest headline, packaged per recovery rule 3 with its exact hypothesis class and
   ranked relaxations. **Rejected alternative:** extending the item-155 measure-triple no-go to a
   new class as the headline — deprioritized by the dispatch, and unnecessary, since the
   tensor-factor separation is a structurally different argument.
2. **Cite appH L1374 rather than re-derive the `S_2` invariance.** My finite-dimensional probe of
   the naive trace-form quadratic form did not reproduce the invariance, and I could not resolve
   the identification within the package. Re-deriving it and getting it wrong would be worse than
   citing a recorded established result. The limitation and the remaining step are recorded
   explicitly (C8). **Rejected alternative:** claiming the re-derivation.
3. **State the tensor-factor separation as the mechanism, scoped to functionals of the recorded
   operators.** Verified in a finite-dimensional tensor model with real teeth. The boundary
   (a `K`-seeing functional breaks it) is checked, so the degeneracy is not an artifact of an
   over-symmetric model.
4. **Do not develop the transport/transfer-identity lead** (review-189-r1 avenue 3), per the
   orchestrator's out-of-scope assessment. No genuine remainder was found while working; the
   transport does not extend as a homomorphism (bounded negative, appH L1544).
5. **No citation added.** The scout's quasi-free rigidity route (R1) is a lead, not a derivation,
   and no new BibTeX record is verified here; adding one would risk rule 7.
6. **Insert-only, before the Missing-step anchor**, following the items 186–190 precedent, so
   protocol 3(c) does not fire and no scope or status passage is touched.

## Milestone assessment

**Routine. No milestone code fires.** This is a bounded negative on one selection input of the
rank-4 chain. It does not derive a critical-path step, does not close the Missing step, removes no
input, and changes no label. Against `MILESTONE.md`: it is not a BREAKTHROUGH (no critical-path
step derived); it is sub-progress in the sense that it forecloses one named avenue and localises
the obstruction, but that is ordinary ledger movement, not a milestone trigger. The gatekeeper
decides.

## Status-label recommendation

Re-derived from the current sources: Chapter 17 (L693–710) requires A, B, C, D1, E, F, G-derived
and N for the matrix-derived label; the problem-ledger appendix records Problem A at appH L15–20
as `OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL`. **Affected labels:
none. No label change is proposed or made.** The package adds a bounded negative adjacent to the
existing Problem A entries and leaves every status, priority and completion line byte-identical.

## Author decision needed

**None.** No structural change, no scope change, no label change. The one judgement call — whether
to spend a future package on pinning down the identification C8 (appH's trace-form `S_2` versus
the tensor inner product) — is a research-priority call for the orchestrator, not an author
decision; it is recorded as a remaining step below.

## Remaining open step

To close the original target (a matrix-derived selection of the complex structure) the following
would be needed, in ranked order:

1. **A regulated trace on the fluctuation space that is not conjugation-invariant.** This is the
   only recorded-data route that could break the component-2 degeneracy, because the degeneracy is
   exact for every trace-built functional. No source defines such a trace (eight closers record it
   as not treated). **Most positive-aimed avenue.**
2. **State or defect data.** appH L438–441 records that the background supplies no state whose
   defect components are known, so this route imports data the measure triple does not carry.
3. **The full interacting action.** Not recorded (L1393, L1521, L1546); the mixed
   background-fluctuation terms are not family-invariant, so they are the only recorded-form
   objects that could in principle separate the members, but they are not derived.
4. **Elevating the stabilizer-symmetry principle (input (a)) to a derivation** from the matrix
   integral, rather than stating it as the selection principle.
5. **(Sub-step, not an avenue.)** Pin down C8: whether appH's trace-form `S_2` and the tensor
   inner product identify on the fluctuation space. This would upgrade C1 from cited to derived
   but would not change the conclusion.
6. **(Sub-step, not an avenue.)** Settle C9: the member-dependence of the right-hand side
   `−ln Δ_M` for the `V`-twisted spaces.

Avenues whose only plausible outcome is the same no-go in a wider class are recorded here and are
**not** proposed as the next package while anything positive-aimed is open.

## Special instructions for the gatekeeper

- **Scope limits.** The payload is a bounded negative. It must not be read as closing Problem A,
  as removing the symmetry input, or as deriving the selection. The integrated closer says so
  explicitly; check that it survives.
- **What must not be asserted.** That appH's trace-form `S_2` was re-derived from the factorization
  (C8 is unresolved and the payload says so); that the right-hand side `−ln Δ_M` is
  member-independent (C9 is unresolved and not claimed); that the item-155 class was extended
  (it was not — the payload states the two are different selections).
- **What to re-check.** (i) The tensor-factor commutation and the functional invariance, including
  that the boundary check genuinely breaks; (ii) that no vacuous control remains (the first run had
  three, all fixed — re-run and confirm `failures: 0`); (iii) the POST byte accounting
  (PRE + 4,365 B); (iv) that appH L1566, L1569, L1590, L1592, L1602–1603 are byte-identical;
  (v) the certificate's 0 overfull > 2pt and 0 undefined.
- **Reading of L1374.** The payload cites L1374 as the recorded invariance and selection
  principle. Read it as the constraint statement the new paragraph refines, in the precedent of
  review-190-r1 finding F3.
- **Anchor discipline.** The heading `\paragraph{Missing step.}` occurs 9 times raw; never anchor
  on it. The two-line anchor is unique.
- **Honest narrowing, stated for the record.** This package does **not** derive: the selection;
  the removal of the symmetry input; a re-derivation of the recorded `S_2` invariance; a regulated
  trace; interactions; higher-degree symbols; the order weight `o`; the vacuum; the identification
  of `−iK_0` or `dΓ_F(k)` with `H_D` or `U_ent`; the dictionary assumption. It closes nothing in
  Problem A.