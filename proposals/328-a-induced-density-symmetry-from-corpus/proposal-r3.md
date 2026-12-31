# Proposal 328-a-induced-density-symmetry-from-corpus, round 3

Round 3, addressing `review-r2.md` (gatekeeper, `ACCEPT WITH REQUIRED
REVISIONS`, sha256 `a1c2559d799714703368767e80fe46521fea1b9ef4b6fbc1dbb3a5eaec1615f6`,
31,438 B, 192 lines). Round 2 is `proposal-r2.md` (sha256 `d483ba18ce6e781c`,
71,014 B, 1,064 lines), **preserved byte-identical**; round 3 adds a new file and
edits nothing in round 2.

Round 3 applies findings **F8** (required) and **F9** (required) and
**F10** (optional, applied). No new physics and no new assumption is introduced by
any correction. The mathematical content of round 2 is unchanged except the
section 4(iii) equivalence, which is **narrowed** to an exact characterization
(F9, with new machine evidence **D8**), and the `reports/ledger.md` line
citations, which are **restored** to the LF convention (F8).

**No manuscript edit, no payload, no splice, no generator, no compile
certificate, no build.** No candidate bytes exist, so the right-margin scan and
the Overfull-`\hbox`-above-2pt check are **not applicable**.

**Disposition: (b) confirmed.** The gatekeeper's recommended disposition is
*"Record by slug in `reports/ledger.md`, after the F8/F9 corrections are applied
(F10 folded into the same pass). No ordinal is consumed; 234 stays free."* The F8,
F9 and F10 corrections are applied below, so I record my confirmation of **(b)**;
the decision itself is the gatekeeper's, the record is written by the orchestrator
after the round-3 verdict, and I do not presume integration. Ledger **L9987**
independently records "Next free ledger ordinal 234; next proposal ID 327", so
ordinal 234 being free is a corpus fact, not a request.

The record, when written, carries four things and **no result**: (i) the retraction
of review-r1's F6 citation "corrections" as a `splitlines()`/bare-CR artifact,
together with the LF-convention rule; (ii) the F7 narrowing (post-N1 the symmetry
clause is not gating for the sub-lemma's split); (iii) the (D-1)/(D-2)
distinction as a **lead**, not a result; (iv) no status, priority or completion
change.

**No status, priority or completion label is changed, proposed or requested.**
Spacetime and the metric remain emergent.

---

## Result

**The corpus records no data from which the symmetry clause follows without
additionally supplying (L-1) or (L-2). This is a corpus-absence claim over the
recorded corpus at HEAD `2de51a3`: it is not a proof of non-derivability, not a
refutation, and not a no-go over any theory class.** The corpus records the
induced density only as an *attribute* of the lifted one-particle space and as a
CCR-correction factor; it records **no formula** for the density, **no basis**
(the phrase "graph basis" occurs **0** times across `chapters/*.tex`, and
`basis`, `orthonormal`, `eigenbasis` and `span` are each absent from the entire
Darboux-lift region L3556-3700), **no pairing recorded on the lifted
one-particle space** (the constant-block pairing at `appH` L2905 is recorded on
`Pi`), and it does **not** identify the one-particle-space density with the
cut-relabeling Jacobian density. A strict non-derivability would require a
counter-model, which this package does not construct; the clause may well be
derivable from the corpus plus a construction the corpus does not record.

The clause therefore does **not** move from posited to derived, and the package
does **not** assert that it cannot be derived.

The package is nonetheless **derivation-grade on the localisation**: it derives
a *one-directional* reduction of the clause to two named links (sufficiency
only), re-derives the corpus's own divergence identity, establishes the reality
chain for the first-order density, and shows the two density objects the edge
conflates are distinct at first order. The positive content is:

1. **Reduction lemma (multiplication-operator symmetry trichotomy) —
   SUFFICIENCY ONLY.** If **(L-1)** the density enters as pointwise
   multiplication by `rho`, so that its matrix in the graph basis is
   `W_ij = <e_i, rho e_j>`, and **(L-2)** the graph basis is real — equivalently,
   the transpose formalism `M_e^T C_e M_e` of the 327 model has a real structure,
   so that transpose symmetry rather than Hermitian symmetry is the relevant
   condition — then `W` is real and symmetric, because
   `W_ji = <e_j, rho e_i> = <e_i, rho e_j> = W_ij` by commutativity of pointwise
   multiplication. **The converse is not claimed.** This **repairs** the posited
   argument "a density weights the one-particle inner product so it acts as a
   symmetric multiplication operator": the weighting is *how* the density enters,
   commutativity/reality is *why* the operator is symmetric. Two round-1
   overstatements are corrected here and now carry machine evidence: `W` is
   **not** diagonal in the pack's own basis with a generic multiplier (**D6**),
   so symmetry is not inherited from diagonality; and the failure of transpose
   symmetry in the complex case is caused by the **sesquilinear pairing**, not by
   complexness alone (**D3b**). The weighting claim now has teeth (**D7**, exact
   rationals), and the exact operator class it isolates is characterized in **D8**
   (F9): every multiplication operator is in that class, and when `rho` has
   repeated values - including D7's own `rho = diag(1,2,1,3,1,2)` - so are
   symmetric blocks on equal-`rho` index sets, so the class is **not** only the
   multiplication operators. Verified with **D0**-**D8** and perturbations
   **S3**, **S6**-**S8**.
2. **Corpus identity re-derived.** `div(θ₀ b) = ½ θ₀ F`, `F = dA`, follows from the
   corpus's *own* definitions (`b = A − ∂G` at L3565, `F = dA` at L3657, `θ₀`
   constant at L2225), and the orbit invariance `div(θ₀ ∂λ) = 0` follows from the
   antisymmetry of `θ₀` against the Hessian of `λ`. Verified symbolically
   (**B1**–**B4**) and at a concrete 4-dimensional point (**B5**, both sides
   `−0.718124535261`); the `½` factor is shown load-bearing by a symmetric-`θ₀`
   teeth (**B2**).
3. **Reality chain.** `θ₀` real follows from `[Y,Y] = i θ₀·1` with `Y` self-adjoint
   (a commutator of self-adjoint operators is skew-adjoint); `b = A − ∂G` and
   `F = dA` are real under the Euclidean conventions. Hence the first-order
   relabelling-Jacobian density `½ θ₀ F` is **real** — *conditional on the
   Euclidean reality conventions*, which the corpus does not record as a sentence.
   Verified (**C1**–**C3**), with a complex-`θ₀` teeth (**C2**).
4. **Two-density contrast.** Under the package-325 provenance the one-particle-space
   density **(D-1)** is `1 + O(ε²)` — *trivial at first order* — while the
   cut-relabeling Jacobian density **(D-2)** is `1 ± ε·½ θ₀ F` — *non-trivial at
   first order*. So the symmetry clause about the literal one-particle-space
   density is **vacuous at the sub-lemma's order**, and the sub-lemma's `W` is
   **(D-2)**, which the corpus does **not** attach to the one-particle space.
   Verified (**E1**–**E3**); the (D-1) formula is *provenance-conditional* (325's,
   not the corpus's), although the corpus **does** record the slice as a graph of
   first-order height `−ε(θ₀b)₂` at L3569–3570, so the `O(ε)` *height* is a corpus
   fact and only the density *formula* is 325's.

**Exact hypothesis class of the absence claim.** Derivability from the *recorded
corpus data only*, at HEAD `2de51a3`, within the Darboux-lift class (`appH`
L3557–3634, L3636–3700), at first order in the background gradient, Euclidean
section, smooth `b`, Gaussian order. The claim is about **corpus absence**, not
about the **truth** of the clause, not about **wider records**, and not about
other orders, signatures or classes. It is not a theorem of non-derivability and
not an accepted bounded no-go over any theory class; the frontier edge itself
records "It is NOT an accepted bounded no-go, no class bounds it"
(`frontier.yaml` L5991).

### Findings from review-r1 and where each was addressed in round 2

| finding | required action | where applied in this round |
|---|---|---|
| **F1** (major) | Restate the headline and claim-table row 13 in absence form; the class stays **established** but attached to the absence statement, not to a non-derivability theorem | Result opening paragraph (gatekeeper snippet, verbatim); "Exact hypothesis class" paragraph; claim-table row 13 (verbatim); §4 closing; "What must NOT be asserted" |
| **F2** (major) | Replace the "iff"/"exactly" with the one-directional statement; delete the "diagonal … hence symmetric" gloss; separate basis-reality from pairing type | Result item 1; §4 "Consequence (the reduction; one direction)" (gatekeeper snippet, verbatim); trichotomy table; new checks **D3b**, **D6**; claim rows 8, 9, 14; perturbations **S6**, **S7** |
| **F3** (minor) | Scope row 3 to "no formula for the induced density and no pairing recorded on the lifted one-particle space (the constant-block pairing at `appH` L2905 is recorded on `Pi`)" | Claim-table row 3 (verbatim); §1 with an r2-added precision note on L3589–3591 / L3663–3665 |
| **F4** (minor, optional) | Add a discriminating instance and a perturbation for D5 | Applied: new check **D7** (exact rationals, T1 / T2 / `M_sigma`) and perturbation **S6**; **D5** is now labelled a consistency check, not teeth; perturbation **S7** for D6 |
| **F5** (minor) | Say "on 52 lines" or give the occurrence count; optionally record the stronger probe | Result and §4 say "52 **lines**"; new checks **A18** (six synonyms, all 0 in L3556-3700) and **A19** (52 lines / 61 substring / 49 word; 0/0/0 in the lift region); claim row 2 |
| **F6** (minor) | Correct four drifted line citations; add the missing pin row | **Half applied; the citation half is withdrawn in round 3 (F8).** The pin row was added correctly (`patch_add_pin_328_r1.py`, `3724222b3fdcabb4` / 1,285 B). The four "corrections" to the ledger citations inherited review-r1's `splitlines()`/+4 artifact and are **withdrawn**: the round-1 citations were correct under the LF convention (L9987; L10050-10051; L10025-10031; L9988-10064; L10048). See "F8" below and the mapping table there. |
| **F7** (minor) | Add one sentence at the end of Discrepancy 1 recording that post-N1 the clause is not gating for the sub-lemma's split | Discrepancy 1 closing sentence (gatekeeper snippet, verbatim); new claim row 20 |

**Further drifts I found in round 1 beyond F6's four.** One of the three is
true and stays; the other two were themselves the `splitlines()` artifact and are
**withdrawn in round 3** (F8), with the gatekeeper's replacement text:

- r1's check-table said "**B** (5)" but Part B emits **six** checks (`B1`-`B4`,
  `B5a`, `B5`); 16 + 6 + 3 + 6 + 3 = 34, matching the pack's own summary. r1's
  table summed to 33 against a reported 34. *(true, numbering-independent, kept)*
- r1 claim row 19 cited "ledger L10048" for the uncomputed missing step;
  that citation is CORRECT under the LF convention (L10047-10048: "Open,
  unchanged: dC^prep/delta eps|_0 is not computed"). Review-r1's F6
  "correction" to L10051-10052 was a splitlines() artifact (the ledger
  carries 4 bare CRs) and is retracted; LF L10051-10052 is the
  (H1)/(H2)/(H3) sentence.
- r1 "Dependencies" cited the 327 record as "ledger L9988-10064"; that
  citation is CORRECT (heading at L9988, last line L10064 under the LF
  convention). Review-r1's F6 "correction" to L9992-10068 was the same
  artifact and is retracted.

### Findings from review-r2 and where each is addressed in round 3

| finding | required action | where applied in this round |
|---|---|---|
| **F8** (minor, required) | Restore the LF-convention ledger citations (ordinal sentence **L9987**; 327 block **L9988-10064**; N1 **L10025-10031**; uncomputed `dC^prep` **L10047-10048**; (H1) sentence **L10051**) in the header, Dependencies, Discrepancies 1 and 4, claim rows 15/19/20 and re-check item 7; replace Further-drifts bullets 2-3; keep bullet 1; add one sentence recording the cause and the rule | Header disposition; Dependencies; Discrepancy 1 (with the quotation left untouched); Discrepancy 4 (gatekeeper snippet, verbatim); claim rows 15/19/20; re-check items 7 and 8; Decision D3; the Further-drifts lead-in and bullets 2-3 (gatekeeper text, verbatim); the LF-rule sentence and the verification block below; and, beyond the review's list, the five further locations tabulated in the mapping table |
| **F9** (minor, required) | Replace the "i.e. (within diagonal multipliers) the multiplication operators themselves" equivalence in section 4(iii) with the exact characterization | Section 4(iii) (gatekeeper snippet, verbatim modulo the `rho` notation, Decision D14); Result item 1; new claim row 21; new pack check **D8** with perturbation **S8**; the must-NOT-assert list; re-check item 2 |
| **F10** (minor, optional) | Cite the phrase "the symmetric induced density of the graph restriction" as `proposal-r4.md` L556, sub-lemma statement as corrected by N1, not as the N1 correction text | Section 1, "The sub-lemma's `W` is (D-2)"; new pack check **A23** |

Review-r2's verdict is `ACCEPT WITH REQUIRED REVISIONS`, `MILESTONE: none`,
`FLAGS: none`, `PROGRESS: improving`, `OPEN 0/3`. Its closure table records F1,
F2, F3, F4, F5 and F7 as **CLOSED** and F6 as **PARTIAL** (pin row correct,
citations wrong). Round 3 completes F6 by withdrawing the wrong half. No blocking
and no major finding; F8 and F9 are required, F10 optional and applied.

### F8 - the LF-convention rule, and the citation restoration verified on live bytes

**The rule, in the sentence this package now records.** `reports/ledger.md`
carries 4 legacy bare CRs; `splitlines()`-style readers report line numbers +4
after line 2522; all ledger citations use the LF convention (`grep -n` / editor
numbering), per 327 `review-r4.md` L26 and `frontier.yaml` L142.

**The cause, measured on the live bytes this round (pack A20 / A21 / A22).** The
ledger is 1,572,736 B (`0150eb97dd0fa35f`) and carries exactly **4** bare CR bytes
at offsets 239278, 487516, 684912 and 732712, with **0** CRLF pairs. All four
precede the byte offset at which LF line 2523 begins, so the LF convention counts
10,064 lines where a universal-newline reader counts 10,068: every line after LF
line 2522 is numbered **+4**. These are the same four offsets, the same two line
counts and the same shift that `review-r2.md` L55 publishes and that package 319's
`review-r1.md` L46 independently records, so **A21** reproduces the gatekeeper's
measurement rather than making a new one, and the ledger has not moved between the
two. The ordinal sentence sits at LF **L9987** and at
universal-newline L9991 - the same +4, measured, not assumed. Both convention
sources are verbatim: 327 `review-r4.md` L26 ("`reports/ledger.md` carries 4 lone
CRs and no CRLF, so Python text mode (universal newlines) reports 9,992 lines
where a byte/LF split reports 9,988. The proposal's citation of the ordinal line
as **ledger L9987** is correct under the LF convention, which is the one that
matters; my first pass appeared to contradict it and was my own artifact."), and
`frontier.yaml` L142 (`post337_bookkeeping`: "Ledger line numbers in this entry
are the LF convention (the file carries 4 lone CRs; review-r4 (327) L26 records
that the LF convention is the one that matters)."). A third, independent
corroboration: the frontier edge's own `named_as` (`frontier.yaml` L5980) cites the
N1 correction at "ledger L10025-10031" and (H1) at "ledger L10051-10052", both
LF-correct. `chapters/appH-microscopic-proofs.tex` and `chapters/ch17-agenda.tex`
are pure CRLF (10,981 and 810 CR bytes, every one inside a CRLF pair), so their
line numbers are unambiguous and no convention question arises for them.

**Every restored citation re-verified against the live bytes** (pack **A20**; each
needle must sit on the cited line):

| LF line | needle that must sit on it | what it is |
|---|---|---|
| L9976 | `## 233 - 326-a-darboux-lift-relaxation` | the 326 record heading |
| L9984 | `Milestone code: none` | the 326 record tail |
| L9987 | `Next free ledger ordinal 234; next proposal ID 327` | the ordinal/counter sentence |
| L9988 | `## 327-a-lifted-versus-prepared-state-identification` | the 327 record heading |
| L10025 | `N1 the symmetry clause` | the N1 correction, first line |
| L10031 | `shared;` | the N1 correction, last line |
| L10043 | `New Part G` | 327's Part G, first line |
| L10047 | `ordinal 234 stays free. Open,` | the uncomputed-`dC^prep` statement, first line |
| L10048 | `dC^prep/delta eps|_0 is not computed` | the uncomputed-`dC^prep` statement, second line |
| L10051 | `(H1) is unproved and is the corpus absence` | the (H1) sentence |
| L10052 | `(H3)'s exhaustiveness` | the (H1)/(H2)/(H3) sentence, second line |
| L10064 | `Milestone: none.` | the 327 record's last line |

No further `## ` heading occurs inside L9989-L10064, so the 327 record runs
**L9988-L10064** with the heading at L9988 (**A20**).

**The complete citation mapping - every affected location, not only the review's
list.** The rule is mechanical: LF = the round-2 number minus 4 on these lines.
The middle column is the `splitlines()` numbering this package inherited from
review-r1; the last column marks whether review-r2's F8 list named the location.
The five rows marked **no** are locations the review did not list (Decision D10).

| location in `proposal-r2.md` | r2 citation (splitlines, +4) | r3 citation (LF) | in review-r2's list? |
|---|---|---|---|
| L21-23 header, disposition | L9991 | **L9987** | yes |
| L117 the r1-findings F6 row | L10055, L10029-10035, L9991 | **withdrawn**; the row now records the retraction | **no** |
| L126-131 Further-drifts bullets 2-3 | L10051-10052, L9992-10068 | **replaced by the gatekeeper's text** (L10047-10048; L9988-10064) | yes |
| L175 Dependencies | L9992-10068 | **L9988-10064** | yes |
| L186 Discrepancy 1, the frontier quote | L10051-10052 | **unchanged** - a verbatim quotation of `frontier.yaml` L5980, which is LF-correct (Decision D11) | listed; no change due |
| L190 Discrepancy 1, the (H1) sentence | L10055 | **L10051** | yes |
| L195 Discrepancy 1, the N1 correction | L10029-10035 | **L10025-10031** | yes |
| L218-221 Discrepancy 4 | L9991 | **L9987** + the LF-rule sentence | yes |
| L240 / L248 Source reading, range read | L9986-10068 | **L9982-10064** | **no** |
| L561 claim row 15 | L10029-10035, L10055 | **L10025-10031, L10051** | yes |
| L565 claim row 19 | L10051-10052 | **L10047-10048** | yes |
| L566 claim row 20 | L10029-10035 | **L10025-10031** | yes |
| L592 Proposed changes, disposition | L9991 | **L9987** | **no** |
| L768-769 Decision D3 | L10029-10035, L10055 | **L10025-10031, L10051** | **no** |
| L1040 re-check item 6 | L10029-10035, L10051-10055 | **L10025-10031, L10047-10051** | **no** |
| L1042-1044 re-check item 7 | L9991, L10029-10035, L10051-10052, L10055, L9992-10068 | **L9987, L10025-10031, L10047-10048, L10051, L9988-10064** | yes |

**Two round-2 bullets were false against the live bytes and are withdrawn as
`splitlines()` artifacts** (the gatekeeper's replacement text is used verbatim
above): (a) "L10048 is a sentence about 327's Part G" - LF L10048 **is** the
cited statement ("unchanged: dC^prep/delta eps|_0 is not computed"); Part G is LF
L10043-L10045. (b) "L9988-9991 is the tail of the 326 record" - LF L9988 **is**
the 327 heading; the 326 record runs L9976-L9987, so its tail is LF L9984-L9987.
The mechanism of (a) is worth stating because it is why the bullet looked true: r2
read the *splitlines* number, and splitlines-L10048 = LF-L10044, which **is** a
Part G sentence - `review-r2.md` L55 records exactly that identity. The bullet
therefore described a real line under one convention while asserting it about a
different line under the other.

**Review-r1's F6 citation "corrections" are retracted** (the gatekeeper retracts
them in review-r2 and this package adopts the retraction): the numbers L9991,
L10055, L10029-10035 and L9992-10068 are the `splitlines()` numbering of LF
L9987, L10051, L10025-10031 and L9988-10064. The round-1 citations were correct.
This corrects the *package's own* record and a review record; it corrects no
integrated claim, so no `PRIOR-CLAIM-ERROR` arises and no milestone trigger fires.

**Machine-checked, not asserted.** Pack **A24** scans `proposal-r3.md` itself:
every restored LF citation must be present, and every stale +4 number may appear
only inside a paragraph that records the retraction or the convention. Its
positive control **S11** feeds it a counterfeit paragraph and fires.

---

## Target and status

**Problem:** Problem A, route (b), Missing-step **sub-problem 1**, the *symmetry
clause* of the package-327 conditional sub-lemma — whether the induced density on
the lifted one-particle space is a symmetric multiplication operator in the graph
basis. Frontier edge `A.route-b.induced-density-symmetry-from-corpus`,
`rank_post337: 1`, `state: untried`, `closure_relevance: gate`
(`frontier.yaml` L5978–6000).

**Exact current status, re-read from live bytes this round.** The Problem A ledger
entry (`appH` L15–17) reads verbatim:

```
\paragraph{Ledger label.}
Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
Completion: PROGRAMME CONDITIONAL.
```

The Missing-step paragraph (`appH` L3702) records route (a) / route (b) at
L3703–3711; sub-problem 1 (constructing the Presentation-A algebra on
nonconstant backgrounds, "with its slice, canonical momenta, state and centre")
at L3712–3714. The standing caveat at `appH` L3719–3721 holds and is honoured
verbatim: *"Neither sub-problem is part of the statement of
Assumption~\ref{ass:dictionary}, and the two do not meet the item by
themselves"* — so **even a sub-problem 1 closure would not close Problem A**.
`chapters/appH-microscopic-proofs.tex` still hashes `360180a3619eddab`
(1,820,239 B) and `chapters/ch17-agenda.tex` still hashes `d21372c7cf796f05`
(40,850 B); both re-hashed from live bytes this round (pack checks **A1**,
**A2**). The critical-path set re-derived from `ch17-agenda.tex` L720–752 is
**A, B, C, D1, E, F, G-derived, N**; Problem A is in it, and `ch17` L688–693
places A and E outside the sequence.

**Original target:** the derivation of `ass:dictionary` from the matrix model, or
the re-derivation of the other chains without it (`ch17` L721–723). The symmetry
clause is a sub-component of route (b) sub-problem 1, not the target itself.

**Dependencies:** the 325 payload (`appH` L3557–3634, ingredient (iii) *Momenta*);
the 326 payload (`appH` L3636–3700, the orbit-covariance and dressed-centre
paragraph carrying the `div(θ₀ b) = ½ θ₀ F` identity at L3657); the Missing-step
record (`appH` L3702–3732); the package-327 conditional sub-lemma (recorded by
slug, `reports/ledger.md` **L9988-10064**); the frontier edge above.

**DERIVED or PROGRAMME-CONDITIONAL:** **PROGRAMME-CONDITIONAL.** Nothing here is
DERIVED toward the missing step. The package derives a *one-directional reduction*
of the clause and a *corpus-absence* claim; it does not derive the clause, the
state identification, or `ass:dictionary`.

### Discrepancies flagged (not silently adopted)

1. **The frontier edge misattributes the symmetry clause as "(H1)".** The edge's
   `named_as` (`frontier.yaml` L5980) says the symmetry clause "is hypothesis
   (H1) of the 327 conditional sub-lemma, recorded at ledger L10051-10052 as
   unproved and as the corpus absence." That quotation is verbatim and its ledger
   citation is **LF-correct** - LF L10051-10052 is the (H1)/(H2)/(H3) sentence,
   and the same field cites the N1 correction at "ledger L10025-10031", also
   LF-correct - so round 3 changes nothing inside it (Decision D11). But in
   package 327, **(H1) is `ω_prep` quasi-freeness** (`proposal-r4.md` row 13,
   L381: "(H1) `ω_prep` quasi-free with `eps`-differentiable covariances on the
   lifted cut algebra - **unresolved** - the corpus absence; the gating
   hypothesis"; ledger **L10051**: "(H1) is unproved and is the corpus absence").
   The **symmetry clause is a *model* component**, not a labeled hypothesis:
   `proposal-r4.md` row 6 (L374, "The lifted restriction map models as
   `P_e = M_e O_e`, `M_e = 1 + eps W` - **model** (modelling choice; the corpus
   does not write the density factor into the restricted covariance)") and the N1
   correction (ledger **L10025-10031**). Deriving the symmetry clause would
   **not** close (H1); (H1) is `ω_prep` quasi-freeness, a different corpus
   absence. This package reports the clause's status against the **model**
   component it actually belongs to.
   A second narrowing: post-N1 (327 rows 21-22) the sub-lemma's first-order split
   is stated for **every** `W` as `C_p + [C_0,Xi] + W^T C_0 + C_0 W`, and the
   cancellation rests only on `W` being shared (row 11), so the symmetry clause is
   not gating for that split; the frontier edge's `rank_reason` calling it "a
   NAMED hypothesis of the conditional sub-lemma" is wrong on both counts.
2. **The dispatch parenthetical is imprecise.** The task brief says the symmetry
   clause is "part of the (H1)–(H3) conditioning." It is part of the sub-lemma's
   *model* conditioning (row 6, N1) but is **not** one of the labeled hypotheses
   (H1)–(H3): (H1) is `ω_prep` quasi-freeness (unresolved), (H2) the shared `C_0`
   identification (input), (H3) the same cut dressing `Ξ` **and** same relabelling
   Jacobian density `W` (input; rows 13–15).
3. **The edge names (D-1) but anchors (D-2).** The edge head and first
   `requires_symbols` bullet name the one-particle-space induced density (D-1,
   `appH` L3594–3597); the second bullet and the 327 sub-lemma's `W` are the
   cut-relabeling Jacobian density (D-2, `appH` L3657–3659). The task brief
   likewise says "the induced density (the object at `appH` L3594-3597 **and**
   L3657-3659)", treating the two as one. They are **distinct at first order**
   (Result item 4). This package treats the clause under **both** readings and
   shows the distinction is load-bearing.
4. **Stale ledger ordinal line.** `reports/ledger.md` **L9987** records
   "Next free ledger ordinal 234; next proposal ID 327", which package 327
   consumed by slug; the frontier bookkeeping records "next proposal ID 328"
   (`frontier.yaml` L142). Noted, not resolved here; the ledger is not edited
   by me. All ledger citations in this package use the LF convention
   (`grep -n` / editor numbering): `reports/ledger.md` carries 4 legacy bare
   CRs, so `splitlines()`-style readers report line numbers +4 after line
   2522 (see 327 `review-r4.md` L26 and `frontier.yaml` L142). Review-r1's
   F6 "corrections" to L9991/L10055/L10029-10035 were this artifact and are
   retracted; the round-1 citations (L9987; L10050-10051; L10025-10031;
   L9988-10064; L10048) were correct.

---

## Source reading

**Digest + targeted reads.** No literal full scan is claimed and none is
required: this package ships no manuscript edit and changes no definition,
assumption, scope statement or status passage, so protocol 3(c) is not triggered,
and this is not an integration, so 3(a) does not apply. Per standing memory a
digest line is not evidence of freshness on this permanently-dirty tree, so
**every load-bearing pin was re-hashed from live bytes this round** (pack checks
**A1**, **A2**, **A17**, and the new **A20**-**A23**). `chapters/` is clean
(`git status --porcelain chapters/` empty); HEAD `2de51a3`, branch `local/gpu`.
`make_digest.py` was not re-run (read-only). No file was unreadable.

Read in full or at the relied-upon ranges this round: `review-r2.md` (all 192
lines); `proposal-r2.md` (all 1,064 lines); `review-r1.md` (all 216 lines);
`verify_328_r2.py` (all 758 lines); `audit_superset_328_r2.py` and
`rebuild_check_328_r2.py` (all); `reports/ledger.md` **L9950-10064 under the LF
convention** (the 326 record tail, the 327 record in full, N1, Part G, the
(H1)/(H2)/(H3) sentence, the ordinal/counter line) plus a raw-byte inspection that
located the 4 bare CRs; `reports/graph/frontier.yaml` L136-149 (the post337
bookkeeping and the LF-convention rule) and L5974-6001 (the edge block, all
fields printed in full); 327 `proposal-r4.md` L548-566 (the sub-lemma statement
carrying the quoted phrase) and claim-table rows 6, 11, 13, 15, 17, 21, 22; 327
`review-r4.md` L22-31 (the convention note, in full);
`proposals/319-route-a-assumption-dictionary/review-r1.md` L44-50, read for the one
line that records the same four bare-CR offsets independently of this package (that
citation is recorded by hash and size in the table below but is **not**
machine-pinned by a pack check, unlike the ledger, frontier and 327 pins: it
corroborates a measurement **A21** makes independently, so the two do not depend on
each other). The
`chapters/` and 327
claim-table reads are round 2's, re-pinned against the live bytes this round by
**A1**-**A13** and **A23**; round 3 changes no corpus citation of theirs.

| file | sha256 (16) | bytes | read |
|---|---|---|---|
| `chapters/appH-microscopic-proofs.tex` | `360180a3619eddab` | 1,820,239 | anchors re-pinned by **A1**, **A3**-**A13** (pure CRLF: 10,981 CR bytes, every one inside a CRLF pair, so its line numbers are unambiguous) |
| `chapters/ch17-agenda.tex` | `d21372c7cf796f05` | 40,850 | pin **A2**; the L720-752 critical-path set, unchanged from round 2 |
| `reports/ledger.md` | `0150eb97dd0fa35f` | 1,572,736 | **L9950-10064 (LF)**; raw bytes: 4 bare CRs, 0 CRLF pairs, 10,064 LF lines vs 10,068 universal-newline lines |
| `reports/graph/frontier.yaml` | `866e47a5463a6755` | 5,653,945 | L136-149 and L5974-6001, all fields verbatim |
| `proposals/327-.../proposal-r4.md` | `4245206817082310` | 64,992 | L548-566 (the sub-lemma statement) and rows 6, 11, 13, 15, 17, 21, 22 |
| `proposals/327-.../review-r4.md` | `b136d298933afb46` | 22,996 | L22-31, the convention note, in full |
| `proposals/328-.../review-r2.md` | `a1c2559d79971470` | 31,438 | in full; **L55** is the line-numbering investigation F8 rests on |
| `proposals/319-.../review-r1.md` | `4998409c23b36959` | 30,158 | L44-50; **L46** records the same four bare-CR offsets, an independent prior record |
| `proposals/328-.../proposal-r2.md` | `d483ba18ce6e781c` | 71,014 | in full |

Every number quoted below is either machine-pinned by a script in this folder
(**A1**-**A24**, **B**, **C**, **D**, **E**) or was pinned by package 327 and
re-checked against the live bytes here. The four bare-CR offsets and the two line
counts are **measured from the live ledger this round** and pinned by **A21**, and
they agree exactly with what `review-r2.md` L55 already publishes (4 bare CRs at
offsets 239278 / 487516 / 684912 / 732712, all before LF line 2523; 10,068
universal-newline lines against 10,064 LF lines; the +4 shift after line 2522)
and, independently, with package 319's `review-r1.md` L46, which records the same
four offsets. **A21 is therefore a reproduction of the gatekeeper's measurement,
not a new one**, and the ledger has not moved between the two. 327
`review-r4.md` L26 records the line-count symptom at the ledger state it reviewed
(9,992 against 9,988) and `frontier.yaml` L142 records the 4 lone CRs; neither
records the offsets. `chapters/` is clean and HEAD is `2de51a3` on `local/gpu`,
re-checked at the end of this round.

---

## Research and reasoning

### 1. The two density objects, and why the conflation matters

The corpus uses the phrase "induced density" at exactly three lines in the
Darboux-lift region (pack check **A7**: `appH` L3595, L3597, L3664). Two *distinct*
objects sit behind the phrase:

**(D-1) the induced density of the graph-restricted one-particle space.** Recorded
at `appH` L3594–3597, verbatim:

> "the lifted canonical commutators equal the constant-block ones on the
> graph-evaluated data up to that tilt and the induced density, and the one-particle
> space of the lifted algebra is the graph restriction of the constant-block
> one-particle space with the induced density."

and again at L3663–3664 ("the one-particle data of the lifted algebra (graph
restriction with the induced density, the symplectic form transported by the Weyl
isometry)..."). **The corpus records NO formula for (D-1)** — no expression, no
basis, no inner product in which it lives.

**(D-2) the first-order Jacobian density of the cut relabelling.** Recorded at
`appH` L3653–3659, verbatim:

> "the Jacobian density of the relabelling at first order is orbit-invariant,
> \(\operatorname{div}(\theta_0\partial\lambda)=0\) by antisymmetry of
> \(\theta_0\) against the Hessian of \(\lambda\), and canonical:
> \[\operatorname{div}(\theta_0 b)=\tfrac12\,\theta_0 F,\qquad F=dA,\]
> so the first-order Jacobian of the relabelling is determined by the background
> curvature alone."

This object **has** a formula, is non-trivial at first order, is real (Result
item 3), and is orbit-invariant. The cut it comes from is the relabelling
`R_ε = {y : y + ε θ₀ b(y) ∈ R}` at `appH` L3586.

**Pairings the corpus does and does not record (r2 precision note, added under
F3).** The corpus records a pairing at the constant block: `appH` L2905, "For test
functions \(f\) of the fields and \(g\) of the momenta on \(\Pi\), with the
symplectic form \(\sigma((f_1,g_1),(f_2,g_2))=\langle f_1,g_2\rangle-\langle
g_1,f_2\rangle\), the map \((f,g)\mapsto(O_\epsilon f,O_\epsilon g)\) preserves
\(\sigma\), since \(O_\epsilon\) is real orthogonal." It also records that this
form transports: L3589–3591, "The Weyl identification of \(Y\) is an isometry up
to the constant \((2\pi)^{-2}\lvert\mathrm{Pf}\,\theta_0\rvert^{-1}\), so the
constant-block symplectic form transports", and L3663–3665 lists "the symplectic
form transported by the Weyl isometry" among the lifted one-particle data. So the
absence claim must be read precisely: what is absent is **a formula for the
induced density**, **a Hilbert inner product**, and **a basis** on the lifted
one-particle space. What is present is a *symplectic* (antisymmetric, bilinear)
form on test functions at the constant block, recorded as transporting under an
isometry, with no density attached and no basis named. A symplectic form is not a
Hilbert inner product and carries no density, so neither L2905 nor L3589–3591
supplies (L-1) or (L-2). This is a **narrowing I add in r2** beyond review-r1's
row-3 wording, which parenthetically scopes only to L2905; it is offered so the
row cannot be read as "no pairing anywhere", and it weakens no absence that the
argument uses.

**The sub-lemma's `W` is (D-2).** Package 327's (H3) is "same cut dressing `Ξ`
**and** same relabelling Jacobian density `W`" (`proposal-r4.md` row 15, L383),
and the sub-lemma statement it corrects calls `W` "the symmetric induced density
of the graph restriction" (`proposal-r4.md` L556, the sub-lemma statement as
corrected by N1; the phrase begins on L556 and wraps to L557) while row 10 anchors
it at *both* L3596-3597 and L3657-3659. So
327 *also* sits on the (D-1)/(D-2) boundary. The corpus does **not** record that
(D-1) and (D-2) are the same object, nor a formula for (D-1), nor that (D-2) is
attached to the one-particle space. This is the structural reason the clause does
**not follow** from the recorded corpus: the edge's subject (D-1) is unrecorded,
and the sub-lemma's `W` (D-2) is recorded but not as one-particle-space data.
(Round 1 said "the structural reason the clause is not derivable"; round 2 states
the same fact in absence form per F1.)

### 2. The corpus divergence identity, re-derived from the corpus's own definitions

**Claim (established; re-derived, not imported).** With `θ₀` constant and
antisymmetric (`appH` L2225: "θ₀ constant and nondegenerate"; the Darboux relation
`[Y^μ,Y^ν] = i θ₀^{μν}` with `Y` self-adjoint forces `θ₀` real and antisymmetric,
Result item 3), `b = A − ∂G` (L3565), `F = dA` (L3657, L2649):

```
  div(θ₀ b)
    = θ₀^{αβ} ∂_α b_β
    = θ₀^{αβ} ∂_α (A_β − ∂_β G)              (b = A − ∂G)
    = θ₀^{αβ} ∂_α A_β − θ₀^{αβ} ∂_α ∂_β G
    = θ₀^{αβ} ∂_α A_β                          (∂_α∂_β G symmetric; θ₀ antisymmetric)
    = θ₀^{αβ} · ½ (∂_α A_β − ∂_β A_α)          (antisymmetrise; θ₀ antisymmetric)
    = ½ θ₀^{αβ} F_{αβ},   F = dA = ∂A − ∂A.    (F_{αβ} = ∂_α A_β − ∂_β A_α)
```

The `½` factor and the vanishing of the `G` term both require `θ₀` antisymmetric;
the pack's teeth **B2** (symmetric `θ₀`) shows the residual is then `y₁ ≠ 0`, so
the antisymmetry is load-bearing. The orbit invariance `div(θ₀ ∂λ) = 0`
(**B3**) is the same antisymmetry against the Hessian of `λ`. The first-order
coefficient of `det(I + ε Dζ)`, `ζ = θ₀ b`, is `div(θ₀ b) = ½ θ₀ F` (**B4**), and
the concrete 4-dimensional point check (**B5**) gives both sides `−0.718124535261`
at `pt = (3/10, −2/10, 5/10, 1/10)` with a rational antisymmetric `θ₀` and smooth
`A, G`. **Sign convention:** the forward map `det(D T_ε)` gives `+½ θ₀ F`; the
pullback density `det(D T_ε)^{-1}` (which 325's F7 uses) gives `−½ θ₀ F`. The
magnitude and the curvature-determination are convention-independent.

This identity is *already in the corpus* (L3657); re-deriving it from the corpus's
own definitions confirms it is internally consistent and pins exactly which
properties (`θ₀` constant + antisymmetric, `b = A − ∂G`, `F = dA`) it rests on. It
is **not** new mathematics and derives no missing step.

### 3. The reality chain for the first-order density

**Claim (conditional; convention-level step flagged).** The first-order density
`½ θ₀ F` of (D-2) is **real**:

- `θ₀` **real**: `[Y^μ, Y^ν] = i θ₀^{μν}` (`appH` L2225) with `Y^μ` self-adjoint.
  A commutator of self-adjoint operators is skew-adjoint (**C1**), so `i θ₀^{μν}·1`
  is skew-adjoint, which forces `θ₀^{μν}` **real** (**C2**; the teeth `θ₀ = 2+3i`
  fires with residual `6.0`).
- `b = A − ∂G` **real** and `F = dA` **real** under the Euclidean conventions:
  `X^μ = x^μ + ε θ₀^{μα} A_α` with `A` square-integrable and `G` self-adjoint
  (`appH` L2649), so `A`, `∂G`, `b`, `F` are real-valued data.
- Hence `½ θ₀ F` is real (**C3**: `½ θ₀ F = 0.91`, imag `0`).

**The convention-level step, flagged not hidden.** The inference "the symbol of a
self-adjoint operator is real" (Weyl calculus, Euclidean section) is *not* a
recorded sentence in the corpus; it is a standard convention-level inference. I
classify it **conditional**, not established-as-recorded. The reality of (D-2)
therefore rests on the Euclidean reality conventions, which the corpus uses but
does not state as a hypothesis. This is one reason the absence claim is scoped to
the Euclidean section.

### 4. The reduction lemma: one direction, and what it does and does not say

**Claim (established as pure mathematics, ONE DIRECTION; application conditional).**
Let `ρ` be the density and `M_ρ` the operator it is supposed to define. In the
327 model the relevant symmetry is **transpose** symmetry `W = W^T`, because the
model writes the first-order term as `W^T C_0 + C_0 W`. Its dependence on the
basis and the pairing is a trichotomy, verified in **D1**-**D8**:

| case | basis | multiplier | pairing | result | check |
|---|---|---|---|---|---|
| real, real `ρ` | real orthonormal sine modes | real | bilinear | `W` **real symmetric** | **D1** |
| real, complex `ρ` | real | complex | bilinear | `W` complex **symmetric**, **not real** | **D2** |
| complex, real `ρ` | phase-rotated | real | **sesquilinear** | `W` **Hermitian**, **NOT transpose-symmetric** | **D3** |
| complex, real `ρ` | phase-rotated | real | **bilinear** | `W` **symmetric**, not Hermitian, not real | **D3b** (r2) |

Three facts follow, and each one corrects or sharpens a round-1 statement.

**(i) The mechanism is commutativity, not the weighting, and not diagonality.**
`W_{ij} = Σ_p ρ_p e_{pi} e_{pj} = (E^T diag(ρ) E)_{ij}`, so
`W_{ji} = Σ_p ρ_p e_{pj} e_{pi} = W_{ij}` by commutativity of pointwise
multiplication. **Round 1's gloss "`M_ρ` is diagonal in that basis, hence
symmetric" was false and is deleted (F2).** `W` is symmetric but **not diagonal**
for the pack's own sine basis (`n = 6`, `k = 3`) with a generic multiplier: the
maximum off-diagonal entry is `2.829e-01` while the symmetry residual is
`5.6e-17` (**D6**). With a *constant* multiplier the Gram matrix is `ρ E^T E = ρI`,
which **is** diagonal (off-diagonal `4.5e-16`), so the non-diagonality is a
property of a non-constant multiplier, not of the basis. Perturbation **S7** makes
this falsifiable: with constant `ρ` the "not diagonal" clause fails.

**(ii) Basis-reality and pairing type are different hypotheses (F2).** Round 1
wrote "(L-2) the graph basis is real — so transpose symmetry is the relevant
symmetry", conflating the two. **D3b** separates them: a **complex** basis with a
**bilinear** pairing still gives a symmetric `W` (residual `6.2e-17`), though not
Hermitian (`2.084e+00`) and not real (imag `1.042e+00`). So D3's failure of
transpose symmetry is a consequence of the **sesquilinear** pairing bundled with
the complex basis, not of complexness alone.

**(iii) The weighting claim now has teeth (F4).** Round 1's **D5** is a
*consistency* check: both of its residuals vanish identically by commutativity, so
it cannot distinguish "the weighting matters" from "the weighting does not
matter". It is retained as a consistency check and **D7** supplies the
discriminating instance, in **exact rational arithmetic** (no float threshold):

| operator | symmetric for the **unweighted** real product | symmetric for the **`ρ`-weighted** product |
|---|---|---|
| `T1`, symmetric non-diagonal (discrete Laplacian) | **yes**, residual exactly `0` | **no**, residual exactly `−124` |
| `T2 = diag(1/ρ) S`, `S` symmetric non-diagonal | **no**, residual exactly `−47/2` | **yes**, residual exactly `0` (since `diag(ρ) T2 = S`) |
| `M_σ = diag(σ)`, a multiplication operator | **yes**, `0` | **yes**, `0`, and `[M_σ, diag(ρ)] = 0` |

and for symmetric `T` the weighted residual equals exactly `u^T [T, diag(ρ)] v`
(verified: `−124 = −124`). So the two real inner products have **different
symmetry classes** - neither contains the other - and the only operators symmetric
for both are those commuting with `diag(ρ)` (every multiplication operator is in
this class; when the values of `ρ` are distinct these are the only ones, since
`[T,diag(ρ)]_{ij} = T_{ij}(ρ_j − ρ_i)`; with repeated values the class also
contains symmetric blocks on equal-`ρ` index sets - D7's own `ρ` has them).
"M_ρ is symmetric" is therefore a fact about `M_ρ` being a **multiplication**
operator, not a triviality true of every operator, and not a consequence of the
weighting. **Round 2's "i.e. (within diagonal multipliers) the multiplication
operators themselves" was false for repeated `ρ` and is replaced here (F9);**
**D8** verifies the exact characterization, including a counterexample inside
D7's own instance. Perturbation **S6** makes the D7 discrimination falsifiable:
replace `T1` by a diagonal (commuting) operator and the discriminating asymmetry
vanishes, so the check fails; perturbation **S8** makes D8 falsifiable: put the
same kind of block on an **unequal**-`ρ` index set and it no longer commutes.

**Consequence (the reduction; one direction).** If **(L-1)** the density enters
as pointwise multiplication by `rho`, so that its matrix in the graph basis is
`W_ij = <e_i, rho e_j>`, and **(L-2)** the graph basis is real -- equivalently,
the transpose formalism `M_e^T C_e M_e` of the 327 model has a real structure,
so that transpose symmetry rather than Hermitian symmetry is the relevant
condition -- then `W` is real and symmetric, because
`W_ji = <e_j, rho e_i> = <e_i, rho e_j> = W_ij` by commutativity of pointwise
multiplication. Reality of the covariance factor needs `rho` real; transpose
symmetry does not (D2). The converse is **not** claimed: the clause could hold
under weaker hypotheses, for instance a real structure rather than a globally
real basis. In a complex basis with **sesquilinear** pairing and real `rho`,
`W` is Hermitian and transpose symmetry fails (D3); the failure there is a
consequence of the pairing, not of complexness alone, since a complex basis
with a bilinear pairing still gives a symmetric `W`.

The corpus supplies neither (L-1) nor (L-2), so the clause does not follow from
the recorded corpus without adding one of them.

- **(L-1) is absent.** The corpus's nearest record is the *condensed* CCR sentence
  at L3593–3595 ("the lifted canonical commutators equal the constant-block ones
  on the graph-evaluated data up to that tilt and the induced density"), which is
  a statement about *graph-evaluated data*, **not an operator identity** that the
  density acts as multiplication in a named basis. No such operator identity is
  recorded.
- **(L-2) is absent.** "graph basis" occurs **0** times in `chapters/*.tex`
  (**A6**), and the word "basis" occurs on **0 lines**, as a **substring 0** times
  and as a **word 0** times anywhere in the Darboux-lift region L3556-3700,
  although across `appH` it occurs on **52 lines** (substring 61, word 49)
  (**A16**, **A19**). The stronger probe recorded in review-r1 is now machine-
  checked: `orthonormal`, `eigenbasis`, `span`, `frame`, `complete set` and
  `resolution of the identity` are **each** absent from L3556-3700 as well
  (**A18**; across `appH` they occur 32, 12, 112, 425, 0 and 0 times). The lift
  construction records no basis under any name. The corpus CCR data *is* real
  (`Ξ` real antisymmetric, L2902; `O_ε` real orthogonal, L2905), which *supports*
  a real basis but does **not record** one.

Round 1 closed this section with "the clause cannot be derived from the corpus
alone: it would require assuming itself", which assumes the very decomposition it
was proving. Round 2 does not make that inference. What is proved is the absence:
the corpus records no formula for (D-1), no basis, no pairing on the lifted
one-particle space, and no identification of (D-1) with (D-2), so the clause does
not follow from the recorded corpus without (L-1) or (L-2). A strict
non-derivability would need a counter-model, which this package does not construct.

### 5. The two densities differ at first order, so the clause is vacuous on (D-1)

**Claim (provenance-conditional for (D-1); established for (D-2)).** Under the
package-325 provenance (the non-integrated derivation behind the corpus payload),
the one-particle-space density is the graph volume density
`w = sqrt(1 + |∇h|²)`, and for the slice graph of first-order height `−ε(θ₀ b)₂`
this is `w = sqrt(1 + ε² |∇η|²) = 1 + (ε²/2)|∇η|² + O(ε⁴)`, so
`dw/dε|₀ = 0` (**E1**): **(D-1) is trivial at first order**. By contrast the
relabeling Jacobian density has first-order coefficient `½ θ₀ F ≠ 0` (**E2**,
concrete value `91/100`), so **(D-2) is non-trivial at first order** (**E3**,
contrast `0` vs `91/100`).

Two consequences, both scoped:

- The symmetry clause about the *literal* one-particle-space density **(D-1)** is
  **vacuous at the sub-lemma's order**: a density equal to `1 + O(ε²)` contributes
  nothing at first order, so "symmetric at first order" is automatic and carries
  no information. (This is *provenance-conditional*: the formula
  `w = sqrt(1+|∇h|²)` is 325's, **not** the corpus's — the corpus records no
  formula for (D-1), which is precisely the (L-1) absence. The corpus **does**
  record the slice as a graph of first-order height `−ε(θ₀b)₂` at L3569–3570, so
  the `O(ε)` height is a corpus fact; only the density formula is 325's. This
  sharpens row 11 without promoting it.)
- The sub-lemma's `W` is **(D-2)**, the cut-relabeling Jacobian, which *is*
  non-trivial and *is* recorded (with formula), but which the corpus does **not**
  attach to the one-particle space. So the clause as literally stated (about the
  one-particle-space density) and the clause the sub-lemma needs (about
  `W` = (D-2)) are **different statements**, and the corpus records data for only
  the second, without the basis/multiplication link (L-1) that would make it a
  one-particle-space multiplication operator.

This is why the package treats the clause under **both** readings (Decision D1):
under (D-1) the clause is vacuous-at-order and unrecorded; under (D-2) the density
is recorded but the multiplication/basis link is absent. Neither reading yields a
derivation.

### 6. Comparison with the original target

The original target is the derivation of `ass:dictionary`, or the re-derivation of
the other chains without it. This package derives **neither**. It:

- localises the symmetry clause's gap to two named links (L-1, L-2) that the next
  package can attack, in one direction only;
- re-derives the corpus's divergence identity and reality chain, confirming the
  corpus is internally consistent on the (D-2) density;
- repairs the posited justification (symmetry from commutativity/reality, not from
  weighting), now with a discriminating instance;
- exposes the (D-1)/(D-2) conflation as load-bearing.

It is **diagnostic**: derivation-grade data for *where* the missing step sits, not
a derivation *of* the missing step. The named missing step (`dC^prep/dε|₀`, or
equivalently the state identification) is unchanged and remains open.

---

## Claim classification

Rows changed this round are marked **(r3)**; rows marked **(r2)** were changed in
round 2. Rows 1, 4-7, 12, 16-18 are unchanged since round 1 and are reproduced so
the classification is complete and checkable.

| # | Statement | Class |
|---|---|---|
| 1 | The corpus records the induced density only as an attribute of the lifted one-particle space (L3594–3597, L3663–3664) and as a CCR-correction factor (L3593–3595), with **no formula** | **established** (corpus fact; **A3**, **A4**, **A7**) |
| 2 **(r2)** | "graph basis" occurs **0** times in `chapters/*.tex`; "basis" occurs on **0 lines / 0 substring / 0 word** in the Darboux-lift region L3556-3700 (52 lines / 61 substring / 49 word across `appH`); `orthonormal`, `eigenbasis`, `span`, `frame`, "complete set", "resolution of the identity" are each absent from L3556-3700 | **established** (**A6**, **A16**, **A18**, **A19**) |
| 3 **(r2)** | The corpus records no formula for the induced density and no pairing recorded on the lifted one-particle space (the constant-block pairing at `appH` L2905 is recorded on `Pi`), and does not identify (D-1) with (D-2) | **established** (corpus absence; **A7** + full read of L3556-3700) |
| 4 | `div(θ₀ b) = ½ θ₀ F`, `F = dA`, from `b = A−∂G` (L3565), `F = dA` (L3657), `θ₀` constant (L2225) | **established** (re-derived; **B1**–**B5**; `½` needs `θ₀` antisymmetric, teeth **B2**) |
| 5 | Orbit invariance `div(θ₀ ∂λ) = 0` | **established** (re-derived; **B3**; corpus L3653–3655) |
| 6 | `θ₀` real follows from `[Y,Y] = iθ₀·1`, `Y` self-adjoint | **established** (**C1**–**C2**; teeth **C2**) |
| 7 | `b = A−∂G`, `F = dA` real under Euclidean conventions; hence `½ θ₀ F` real | **conditional** (convention-level; **C3**; the "symbol of self-adjoint is real" step is not a recorded sentence) |
| 8 **(r2)** | **Sufficiency:** if the density enters as pointwise multiplication and the basis (or formalism) is real, then `W` is real symmetric; symmetry follows from commutativity, **not** from the weighting (**D5**, **D7**) and **not** from diagonality (**D6**); with a sesquilinear pairing and real `ρ`, `W` is Hermitian and transpose symmetry fails, and that failure is caused by the pairing, not by complexness alone (**D3**, **D3b**). **The converse is not claimed** | **established** (pure mathematics, one direction; **D0**–**D7**) |
| 9 **(r2)** | (L-1) the density enters as pointwise multiplication by `ρ` in the graph basis | **unresolved** (corpus's nearest record is the condensed CCR sentence L3593–3595, not an operator identity) |
| 10 | (L-2) the graph basis is real / recorded | **unresolved** ("graph basis" = 0 and six synonyms absent, **A6**/**A18**; corpus CCR data real L2902/L2905 supports but does not record a basis) |
| 11 **(r2)** | Under 325 provenance, (D-1) `= 1 + O(ε²)` is trivial at first order | **input** (325's provenance, not the corpus; **E1**). The corpus *does* record the slice as a graph of first-order height `−ε(θ₀b)₂` (L3569–3570), so the `O(ε)` height is a corpus fact; only the density formula is 325's |
| 12 | (D-2) `= 1 ± ε·½θ₀ F` is non-trivial at first order | **established** (re-derived; **E2**; formula recorded at L3657) |
| 13 **(r2)** | The corpus records no formula for (D-1), no basis, no pairing on the lifted one-particle space, and no identification of (D-1) with (D-2); hence the clause does not follow from the recorded corpus without (L-1) or (L-2) | **established** as a corpus-absence claim; NOT a theorem of non-derivability, NOT a refutation |
| 14 **(r2)** | The clause **follows from** corpus + (L-1) + (L-2) (sufficiency; the converse is not claimed and could fail) | **conditional** (from 8, 9, 10) |
| 15 **(r3: citation restored)** | The symmetry clause is a **model** component (327 row 6, N1), **not** (H1) | **established** (327 `proposal-r4.md` rows 6, 13; ledger L10025-10031, L10051) |
| 16 | The frontier edge `named_as` misattributes the clause as "(H1)" | **established** (`frontier.yaml` L5980 vs 327 row 13) |
| 17 | Problem A remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL | **established** (`appH` L16–17; no label change) |
| 18 | Even sub-problem 1 closure does not close Problem A | **established** (standing caveat `appH` L3719–3721) |
| 19 **(r2; r3: citation restored)** | The missing step `dC^prep/dε\|₀` remains uncomputed | **established** (327 row 17; ledger L10047-10048) |
| 20 **(r2, new; r3: citation restored)** | Post-327-N1 the sub-lemma's first-order split is stated for **every** `W` and the headline cancellation rests only on `W` being shared, so the symmetry clause is **not gating** for that split; it is needed only to reduce to the anticommutator form `{W,C_0}` | **established** (327 `proposal-r4.md` rows 11, 21, 22; ledger L10025-10031) |
| 21 **(r3, new)** | For symmetric `T`, being symmetric for both real products means `T diag(ρ) = diag(ρ) T`; every multiplication operator is in that class, and when the values of `ρ` are distinct these are the only ones, since `[T,diag(ρ)]_{ij} = T_{ij}(ρ_j − ρ_i)`; with repeated values the class also contains symmetric blocks on equal-`ρ` index sets - D7's own `ρ` has them | **established** (pure mathematics, one operator class; **D8**, teeth **S8**) |

No claim is strengthened beyond its evidence. Rows 9-10 are the **unresolved**
links; row 8 is established **in one direction only**; row 13 is an absence claim,
not a theorem; row 11 is an input (325's provenance), flagged as such; row 21 is
pure linear algebra about one operator class and supplies no corpus data; rows
1-7, 12, 14-20 are established or explicitly conditional.

---

## Proposed changes

### No manuscript edit. No payload. Disposition (b), confirmed.

`chapters/`, `bib/`, `figs/`, `code/`, `agents/`, `.claude/`, build files,
`reports/` and `MILESTONE.md` are **untouched**. No payload source, no generator,
no `payload_kit` splice, no PRE/INS/POST accounting, no out-of-repo compile
certificate, and no build: **no candidate bytes exist**, so the right-margin scan
and the Overfull-`\hbox`-above-2pt check are **not applicable** this round.
`scripts/citecheck.py` is not applicable (no `\cite`, `bib/` unmodified).
`scripts/label_index.py` is not applicable (no label added).

**Disposition (b) confirmed.** Review-r2 recommends recording by slug in
`reports/ledger.md` after the F8/F9 corrections are applied, with F10 folded into
the same pass, no ordinal consumed and ordinal 234 left free. The F8, F9 and F10
corrections are applied in this round, so I confirm that disposition. I do
**not** presume integration: the gatekeeper decides whether and when the record is
written, the orchestrator writes it after the round-3 verdict, and
`reports/ledger.md` is not edited by me. Ledger **L9987** records "Next free
ledger ordinal 234; next proposal ID 327" independently. The record should carry
the retraction of review-r1's F6 citation corrections, the LF-convention rule, the
F7 narrowing, and the (D-1)/(D-2) distinction as a **lead** and not a result.

**No DRAFT LaTeX is shipped**, so there is no text to anchor, splice or compile.
If a later round integrates, the full out-of-repo compile certificate is a
precondition and the integrator must re-verify any anchor against the **working
tree**, not `HEAD`.

**No stale passage elsewhere is identified for replacement.** The package
contradicts no integrated statement: the corpus's `div(θ₀ b) = ½ θ₀ F` (L3657) is
*confirmed*, not corrected; the (H1) misattribution and the `rank_reason`
overstatement live in the advisory frontier edge and in the dispatch, not in
manuscript text. **No `PRIOR-CLAIM-ERROR` arises.**

**One advisory-record correction is proposed (F7), not a manuscript change.** The
frontier edge `A.route-b.induced-density-symmetry-from-corpus` carries two
documented defects in its own fields: the `(H1)` misattribution (`named_as`,
L5980) and a `rank_reason` (L5997) calling the clause "a NAMED hypothesis of the
conditional sub-lemma" when it is a model component and, post-N1, not gating.
Correcting the edge is advisory bookkeeping for the planner; it needs no author
decision, changes no status label, and is **not** made by me.

---

## Verification scripts

All under `proposals/328-a-induced-density-symmetry-from-corpus/`. Deterministic,
no RNG, run as `python -I -B` (isolated mode, no bytecode), exit nonzero on any
failure. Round 3 **adds files and edits none**: `proposal-r1.md`, `review-r1.md`,
`proposal-r2.md`, `review-r2.md`, `verify_328_r1.py`, `verify_328_r2.py`,
`patch_verify_328_r1.py`, `patch_add_a16_328_r1.py`,
`patch_proposal_a16_328_r1.py`, `patch_add_pin_328_r1.py`,
`audit_superset_328_r2.py`, `rebuild_check_328_r2.py` and every r1/r2 captured
output are byte-identical to their pins; the re-hash is a recorded measurement in
`output_pins_328_r3.txt` (21 baseline pins, reported `PIN-OK` or `PIN-FAIL`), not
an assertion.

### `verify_328_r3.py` - 46 checks, 0 failures; self-test 11 perturbations, 0 dead controls

A strict superset of the round-2 pack (40 checks): `A1`-`A19` and parts **B**,
**C**, **D0**-**D7**, **E** are copied byte-for-byte, and six checks are added.

| Part | Checks | Content |
|---|---|---|
| **A** (24) | A1-A24 | Corpus pins and anchors (**A1**-**A19**, unchanged) plus five round-3 checks. **A20** every restored LF-convention ledger citation sits on its cited line (12 needles, L9976-L10064) and no further `## ` heading occurs inside L9989-L10064, so the 327 record runs L9988-L10064 with the heading at L9988. **A21** the bare-CR artifact is real and located: exactly 4 CR bytes at offsets 239278 / 487516 / 684912 / 732712, 0 CRLF pairs, 10,068 universal-newline lines = 10,064 LF lines + 4, every CR before the byte offset at which LF line 2523 starts, and the ordinal sentence itself sits at LF L9987 where a universal-newline reader says L9991. **A22** the rule is recorded in the two sources that record it: 327 `review-r4.md` L26 and `frontier.yaml` L142 (`post337_bookkeeping`), the latter citing L9987. **A23** the F10 attribution: the phrase begins at 327 `proposal-r4.md` L556 and wraps to L557, and "symmetric induced density" occurs 0 times in 327 `review-r4.md` and 0 times in the ledger N1 text L10025-L10031. **A24** citation hygiene of `proposal-r3.md` itself: every restored LF citation present, and no stale +4 number outside a retraction/artifact paragraph |
| **B** (6) | B1-B5 | The divergence identity - unchanged from r1 |
| **C** (3) | C1-C3 | The reality chain - unchanged from r1 |
| **D** (10) | D0-D8 | The trichotomy and its r2 teeth (**D0**-**D7**, unchanged) plus **D8**, the F9 characterization: the entrywise identity `[T,diag(rho)]_ij = T_ij(rho_j - rho_i)` verified symbolically for a general symmetric `T` and a general `diag(rho)`; a symmetric **non-diagonal** block on D7's own equal-`rho` index set `{0,2,4}` commuting exactly (unweighted residual 0, weighted residual 0) and therefore symmetric for both products while **not** a multiplication operator; the off-default repeated-`rho` control `diag(2,5,2,1,7,2)` with the block on `{0,2,5}` (weighted residual 0); and the distinct-`rho` control `diag(1,2,3,4,5,6)`, where an off-diagonal symmetric candidate has commutator entry `7/3 = T_01(rho_1 - rho_0)` while a multiplication operator commutes |
| **E** (3) | E1-E3 | The two densities - unchanged from r1 |

Part A carries 24 checks (19 inherited + 5 new) and Part D carries 10 (9
inherited + 1 new), with B, C and E unchanged at 6, 3 and 3: 24 + 6 + 3 + 10 + 3
= 46. Perturbations are `S1`-`S11`; `S8`-`S11` are new and give **D8**, **A20**,
**A21** and **A24** teeth respectively.

**One inherited string is superseded and is deliberately NOT edited.** `D7`'s
printed summary still ends with the round-2 gloss "only a multiplication operator
is symmetric for both", which is the false part of F9. `D7`'s *residuals* - the
part the check actually verifies - are correct and unchanged; only that trailing
gloss is wrong, and `D8` states the correction explicitly in its own output ("the
round-2 'i.e. ... the multiplication operators themselves' equivalence is false
for repeated rho"). The r2 code is preserved byte-for-byte by design, because the
audit's TEXT-subsequence assertion is what makes "r3 is a superset of r2, nothing
edited" machine-checkable; editing one inherited line would require declaring an
exception and would weaken that assertion. The gloss is therefore recorded here as
superseded rather than silently rewritten, and re-check item 10 below asks the
gatekeeper to read the two outputs together.

### `patch_verify_328_r3.py` - one-shot builder, already applied

Reads `verify_328_r2.py`, applies nine anchored insertions, writes
`verify_328_r3.py`, and never touches the source. Post-build guards are
fail-closed: no CR byte; the inserted regex literal and the LF needles survive
byte-for-byte (backslash- and escape-survival guards); the result compiles; each
new check name appears exactly once; each new helper is used at least twice; and
five inherited markers (`check("A19"`, `check("D7"`, `expect_fire("S7 `, the
`verify_328_r1.py` pin, `verify_328_r3.py`) survive. Its `--selftest` injects four
defects and asserts each is caught: **4 positive controls, 0 dead**. Re-running
the build aborts by design (exit 1).

**One defect in my own first build attempt, recorded.** The first version of that
guard required the literal string `verify_328_r2.py` to survive in the built file.
It did not, and the guard fired: all three occurrences of that string in the r2
source sit in the module docstring and the Run block, which the r3 edits
legitimately replace. The guard was wrong, not the build. It was replaced by the
five-marker loop above. Pre-fix `patch_verify_328_r3.py` was `005c22f1c15872e1` /
31,650 B; post-fix it is `a950e08a4ca0783b` / 31,757 B. The shipped
`verify_328_r3.py` is post-fix, and `rebuild_check_328_r3.py` reproduces it from
the post-fix builder.

### `audit_superset_328_r3.py` - 7 assertions, 0 failures; self-test 7 controls, 0 dead

Proves round 3 added checks and deleted or edited nothing:

1. **PIN** (x2) - `verify_328_r1.py` still hashes `d80a93f075270ab5` / 26,021 B
   and `verify_328_r2.py` still hashes `34b4a8889917cc92` / 36,706 B.
2. **RUN** - both packs executed as subprocesses; every r2 check appears in r3
   with the same status; the added set is exactly `[A20, A21, A22, A23, A24, D8]`;
   counts 40 and 46.
3. **TEXT** - all 694 r2 code lines (everything after the module docstring) occur
   in r3's 1,039 code lines in order: insertions only.

Its self-test proves the detectors are not vacuous: a dropped check, a status
flip, a wrong extra set, a non-subsequence, and (positively) that the subsequence
detector accepts a true subsequence, that the pin detector fires on a wrong hash
and on a wrong size, and that it accepts the true r2 pin. **7 controls, 0 dead.**

**One defect in my own first run of this audit, recorded.** Its PIN detail string
was malformed - five format specifiers against a four-element tuple - so the first
run raised `TypeError` before any assertion executed. The message now prints the
expected pin and either "pin ok" or the mismatch tuple. Pre-fix
`77fbb17db9f114f6` / 8,557 B; post-fix `1cf4e811beb42a97` / 8,553 B. The defect
was found by running the script rather than by its own self-test, and is recorded
here because the pre-fix state would otherwise be unreproducible.

### `patch_proposal_328_r3.py` - one-shot proposal builder, already applied

Reads `proposal-r2.md`, replaces 31 recorded **line ranges** with round-3 text and
writes `proposal-r3.md`; every r2 line outside a replaced range is copied
byte-for-byte. Each range carries a boundary assertion - its first line must start
with a recorded prefix and its last line must end with a recorded suffix, matched
after normalising en/em dashes to ASCII hyphens so that typography cannot
masquerade as drift - the ranges must be disjoint, and they are applied bottom-up
so earlier line numbers stay valid. Any drift in the r2 numbering therefore
aborts the build instead of silently corrupting the proposal. Post-build guards:
no CR byte; the thirteen `## ` sections present exactly once; the round-3 title
present and the round-2 title absent; every restored LF citation present and no
stale +4 number outside a retraction/artifact paragraph; no placeholder text; and
the round-3 markers (`F8`, `F9`, `F10`, `D8`, `A20`-`A24`, `D15`, `46 checks`)
present. `--selftest` injects four defects - a drifted source line, an
overlapping range, a mangled citation and a deleted section heading - and asserts
each is caught: **4 positive controls, 0 dead**. The first of those four was
itself defective on the first run (it drifted a line outside every range and so
proved nothing); it is replaced and the defect is recorded in re-check item 10.

**Correction history of this builder, recorded in full.** The first draft was
corrected by `fix_patch_proposal_328_r3.py` before that builder was ever run:
dash-normalised boundary matching (r2 mixes ASCII hyphens and en/em dashes), four
edit ranges the first draft omitted, and three wording corrections. Pre-fix
`64e239ff7940a0c0` / 47,743 B. The four ranges that script added were the findings
heading L108, the whole Verification-scripts section L615-736, Decision D6's
closing sentence L796-797 and the ranked-avenues lead-in L922-925. The builder was
then corrected five more times by short in-place edits: (i) replacing the vacuous
P1 control and extending re-check item 10; (ii) correcting the
`audit_superset_328_r3.py` pin row below and recording that audit's first-run
defect; (iii) disambiguating the two findings headings by round; (iv) reflowing
Decision D10 and correcting Decisions D14 and D15; (v) reflowing re-check item 8
and adding a 31st range for the Tooling paragraph (L1056-1060), whose inherited
sentence "no build was run" is misleading once this round ships two builds. Edits
(i)-(v) were applied by one-off commands rather than by saved scripts, so the
**intermediate builder states are not reproducible**; what is reproducible, and
what `rebuild_check_328_r3.py` verifies, is that the **shipped** builder rebuilds
the **shipped** `proposal-r3.md` byte-for-byte. The builder's own size and sha256
are in `output_pins_328_r3.txt`. Two earlier drafts of this paragraph claimed the
builder was corrected once, or three times; both claims were wrong and are
corrected here.

### `rebuild_check_328_r3.py` - reproducibility of BOTH one-shot builds

Imports both builders as modules, re-runs `build()` and `post_guards()` **in
memory** on the pinned sources, and compares byte-for-byte with the shipped
`verify_328_r3.py` (rebuilt from `verify_328_r2.py`) and `proposal-r3.md`
(rebuilt from `proposal-r2.md`). It also detects any hand edit made to either
target after its build.

### `manifest_328_r3.py` - folder manifest

Writes `output_pins_328_r3.txt`: the size and sha256 (16) of every file in this
folder, with the 21 r1/r2 baseline pins re-checked and reported. Run last, after
every other script has been captured.

### Reproduction pack

```
cd C:/Users/redgi/Projects/namcg-lab@gpu
P=proposals/328-a-induced-density-symmetry-from-corpus

python -I -B $P/verify_328_r3.py                     # 46 checks, 0 failures
python -I -B $P/verify_328_r3.py --selftest          # 11 perturbations, 0 dead
python -I -B $P/audit_superset_328_r3.py             # 7 assertions, 0 failures
python -I -B $P/audit_superset_328_r3.py --selftest  # 7 controls, 0 dead
python -I -B $P/rebuild_check_328_r3.py              # IDENTICAL, 0 failures
python -I -B $P/patch_verify_328_r3.py --selftest    # 4 positive controls, 0 dead
python -I -B $P/patch_verify_328_r3.py               # ABORTS by design, exit 1
python -I -B $P/patch_proposal_328_r3.py --selftest  # 4 positive controls, 0 dead
python -I -B $P/patch_proposal_328_r3.py             # ABORTS by design, exit 1
python -I -B $P/verify_328_r2.py                     # r2 baseline still green
python -I -B $P/verify_328_r1.py                     # r1 baseline still green
python -I -B $P/manifest_328_r3.py                   # LAST; writes the pin manifest
```

Expected invariant outputs. Exit 0 for every command except the two builder
re-runs, which exit 1 by design. The exact captured lines are in the output files
named at the end of this section; the invariants below are what must hold.

| Command | Expected invariant |
|---|---|
| `verify_328_r3.py` | last line `--- summary: 46 checks, 0 failures ---`. The six new checks pass under the names `A20`, `A21`, `A22`, `A23`, `A24`, `D8`, with: A20 - 12 cited lines, mismatches none, block tail ok = True; A21 - 4 bare CRs at [239278, 487516, 684912, 732712], 0 CRLF pairs, 10068 = 10064 + 4, shift 4; A22 - both L26 and L142 carry the rule and L142 cites L9987; A23 - the phrase begins at L556, wraps = True, 0 occurrences in 327 `review-r4.md` and 0 in the N1 text; A24 - restored LF citations present = 11/11, stale outside a retraction paragraph = 0; D8 - the identity holds symbolically = True and the equal-`rho` block has both residuals 0. The inherited `A17`, `A19` and `D7` lines are unchanged from their r2 text |
| `verify_328_r3.py --selftest` | baseline `--- summary: 46 checks, 0 failures ---`; eleven `FIRED` lines named `S1` through `S11` (`S8` block on an unequal-`rho` index set, `S9` citations under `splitlines()` numbering, `S10` bare-CR artifact removed, `S11` stale +4 citation outside a retraction paragraph); last line `--- selftest summary: 11 perturbations, 0 dead controls ---` |
| `audit_superset_328_r3.py` | `PASS PIN-r1`, `PASS PIN-r2`, `PASS RUN-exit`, `PASS RUN-superset`, `PASS RUN-extra`, `PASS RUN-count`, `PASS TEXT-subsequence`; last line `--- audit summary: 7 assertions, 0 failures ---` |
| `audit_superset_328_r3.py --selftest` | seven `FIRED` lines named `T1` through `T7`; `--- audit selftest: 7 controls, 0 dead ---` |
| `rebuild_check_328_r3.py` | `PASS GUARDS-verify`, `PASS REBUILD-verify`, `PASS ONDISK-verify`, both `223a15d08ce392d5 / 56103 B`; `PASS GUARDS-proposal`, `PASS REBUILD-proposal`, `PASS ONDISK-proposal`, both with the `proposal-r3.md` hash; `--- rebuild check: IDENTICAL, 0 failures ---` |
| `patch_verify_328_r3.py --selftest` | four `FIRED` lines named `C1` through `C4`; `--- builder selftest: 4 positive controls, 0 dead ---` |
| `patch_verify_328_r3.py` | `BUILD-FAIL: verify_328_r3.py already exists; the builder is one-shot`, exit 1 |
| `patch_proposal_328_r3.py --selftest` | four `FIRED` lines named `P1` through `P4`; `--- proposal builder selftest: 4 positive controls, 0 dead ---` |
| `patch_proposal_328_r3.py` | `BUILD-FAIL: proposal-r3.md already exists; the builder is one-shot`, exit 1 |
| `verify_328_r2.py` | last line `--- summary: 40 checks, 0 failures ---` (the round-2 baseline, unchanged) |
| `verify_328_r1.py` | last line `--- summary: 34 checks, 0 failures ---` (the round-1 baseline, unchanged) |
| `manifest_328_r3.py` | `r1/r2 baseline pins checked: 21, failures: 0`; every r1/r2 file listed `PIN-OK` |

Captured outputs are in `output_verify_328_r3.txt`,
`output_selftest_328_r3.txt`, `output_audit_superset_328_r3.txt`,
`output_audit_selftest_328_r3.txt`, `output_rebuild_check_328_r3.txt`,
`output_patch_selftest_328_r3.txt` and
`output_patch_proposal_selftest_328_r3.txt`; the folder manifest carrying every
file's size and sha256, including this proposal's own, is
`output_pins_328_r3.txt`.

**Tool output is a check, not a proof.** The reasoning for every identity is in
"Research and reasoning" sections 2-5; the scripts confirm the algebra on the
stated models and on generic symbolic / concrete-point / exact-rational
instances.

### File pins for this round

| file | bytes | sha256 (16) | note |
|---|---|---|---|
| `proposal-r1.md` | 51,564 | `999e354d633d5792` | round 1, preserved byte-identical |
| `review-r1.md` | 27,668 | `08829941c88136f1` | round-1 review; its F6 citation corrections are retracted here |
| `proposal-r2.md` | 71,014 | `d483ba18ce6e781c` | round 2, preserved byte-identical |
| `review-r2.md` | 31,438 | `a1c2559d79971470` | gatekeeper review addressed by this round |
| `verify_328_r1.py` | 26,021 | `d80a93f075270ab5` | round-1 pack, untouched (pinned by **A17**) |
| `patch_verify_328_r1.py` | 2,672 | `8a3eb5caab58087d` | r1 one-shot build step, already applied |
| `patch_add_a16_328_r1.py` | 1,868 | `69073ccfd0411f43` | r1 one-shot build step, already applied |
| `patch_proposal_a16_328_r1.py` | 6,425 | `95bc55bf90b7ae54` | r1 one-shot build step, already applied |
| `patch_add_pin_328_r1.py` | 1,285 | `3724222b3fdcabb4` | r1 one-shot build step, already applied |
| `output_verify_328_r1.txt` | 3,474 | `419128a47d7e33e7` | r1 captured baseline |
| `output_selftest_328_r1.txt` | 3,720 | `7cd7b243801bb45e` | r1 captured self-test |
| `verify_328_r2.py` | 36,706 | `34b4a8889917cc92` | round-2 pack, untouched (pinned by the r3 audit) |
| `patch_verify_328_r2.py` | 19,027 | `a308796ce82b8b21` | r2 one-shot builder, already applied |
| `audit_superset_328_r2.py` | 7,010 | `d55476094efb2822` | r2 superset audit |
| `rebuild_check_328_r2.py` | 2,235 | `be0c5fd45d87fa5d` | r2 in-memory rebuild reproducibility |
| `output_verify_328_r2.txt` | 5,004 | `d08bf1f3036372f5` | r2 captured pack output |
| `output_selftest_328_r2.txt` | 5,364 | `4fc42f39f5154c27` | r2 captured self-test output |
| `output_audit_superset_328_r2.txt` | 801 | `9f541c1a8ea8d42e` | r2 captured audit output |
| `output_audit_selftest_328_r2.txt` | 236 | `fa4f2e3e4f0f34e1` | r2 captured audit self-test |
| `output_rebuild_check_328_r2.txt` | 332 | `b5e2be5fe44620cf` | r2 captured rebuild output |
| `output_patch_selftest_328_r2.txt` | 321 | `c2bb7524dc748503` | r2 captured builder self-test |
| `patch_verify_328_r3.py` | 31,757 | `a950e08a4ca0783b` | **r3** one-shot builder, already applied (post-fix; pre-fix `005c22f1c15872e1` / 31,650 B) |
| `verify_328_r3.py` | 56,103 | `223a15d08ce392d5` | **r3** pack: 46 checks, 0 failures |
| `audit_superset_328_r3.py` | 8,553 | `1cf4e811beb42a97` | **r3** superset audit (post-fix; pre-fix `77fbb17db9f114f6` / 8,557 B) |
| `rebuild_check_328_r3.py` | 3,154 | `8b9d6a7ab818c6ab` | **r3** in-memory rebuild reproducibility, both builds |
| `manifest_328_r3.py` | 4,074 | `7bfec3127fa83cc0` | **r3** folder manifest |
| `fix_patch_proposal_328_r3.py` | see manifest | see manifest | **r3** pre-run correction pass on the proposal builder, already applied |
| `patch_proposal_328_r3.py` | see manifest | see manifest | **r3** one-shot proposal builder; it cannot be pinned inside the file it generates |
| `proposal-r3.md` | see manifest | see manifest | **this file**; its size and sha256 are in `output_pins_328_r3.txt` |
| `output_*_328_r3.txt` | see manifest | see manifest | **r3** captured outputs, all hashed in the manifest |

Every "see manifest" row is a file whose hash cannot be recorded inside this
proposal without ceasing to be the file it claims to be (Decision D15).
`output_pins_328_r3.txt` is generated last, and `rebuild_check_328_r3.py`
re-checks only the two build targets, so if this proposal is edited after the
manifest is written the manifest must be regenerated and `verify_328_r3.py`
re-run to prove **A24** still passes on the edited text.

---

## Decisions Taken

**D1 — Treat the clause under BOTH density readings (D-1) and (D-2).** (Carried
from r1 unchanged.) The frontier edge and the dispatch conflate the
one-particle-space induced density (D-1, `appH` L3594–3597) with the
cut-relabeling Jacobian density (D-2, `appH` L3657–3659). The package reports the
clause's status under each. *Rejected:* picking one reading (would hide that the
edge's named subject is (D-1) while 327's `W` is (D-2)). *Favours the
derivation:* it localises the gap exactly, so the next package knows which object
to supply data for.

**D2 — Report a CORPUS-ABSENCE claim, not a non-derivability theorem, with the
positive localisation.** (r1 decision D2, **amended in r2 under F1**.) Round 1
called the result "a precise bounded negative" and said the clause "cannot be
derived from the corpus alone: it would require assuming itself". That inference
assumes the decomposition it was proving. Round 2 states only what is proved: the
corpus records no formula for (D-1), no basis, no pairing on the lifted
one-particle space, and no identification of (D-1) with (D-2), so the clause does
not follow from the recorded corpus without (L-1) or (L-2). A strict
non-derivability would need a counter-model or a metatheorem; neither is
constructed, and avenue 2 below is a live route that could supply (L-2) from
corpus data plus standard spectral theory. *Rejected:* (i) the round-1
non-derivability phrasing (overstated, F1); (ii) positing a graph basis and
calling it derived (invention); (iii) claiming the clause is false (it is not a
refutation).

**D3 - Flag the (H1) misattribution; do not adopt it.** (Carried from r1, with
the F7 narrowing added; ledger citations restored to the LF convention in r3.) The
frontier edge calls the symmetry clause "(H1) of the 327 sub-lemma". Per 327
`proposal-r4.md` rows 6/13 and ledger **L10025-10031**, **L10051**, (H1) is
`ω_prep` quasi-freeness; the symmetry clause is a *model* component. Round 2 adds
the second narrowing (F7): post-N1 the clause is **not gating** for the
sub-lemma's first-order split, which is stated for every `W` and whose
cancellation rests only on `W` being shared. *Rejected:* silently adopting the
edge's label. This is documentation bookkeeping in an advisory record, not an
author decision, and it changes no status label.

**D4 — No label change, no author decision requested.** (Carried from r1.) No
status, priority or completion label is touched, proposed or requested. No
structural change to the NAMCG core; no scope change making a critical-path
dependency optional. Spacetime and the metric remain emergent.

**D5 — The (D-1) triviality and the reality of (D-2) keep their conditionality
visible.** (Carried from r1.) (D-1)'s `1 + O(ε²)` formula is 325's provenance
(row 11: **input**); the reality of (D-2) rests on Euclidean reality conventions
(row 7: **conditional**). Round 2 sharpens row 11 with a corpus fact the review
pointed out — the corpus records the slice as a graph of first-order height
`−ε(θ₀b)₂` at L3569–3570 — without promoting the row.

**D6 — Apply F4 with a NEW pack, keeping round 1 byte-identical.** (r2 decision.)
The instruction offered either a new file or an in-place update with re-pinning.
I chose a new file `verify_328_r2.py` produced by an anchored builder, because
(a) the gatekeeper re-ran and pinned the r1 pack, so an in-place edit would
invalidate a hash it has already recorded, and (b) the builder plus
`audit_superset_328_r2.py` and `rebuild_check_328_r2.py` make "r2 ⊃ r1, nothing
edited" a machine-checkable claim rather than an assertion. *Rejected:* editing
`verify_328_r1.py` in place (breaks the r1 pin the review records); shipping no
F4 change (the review recommends teeth, and the discriminating instance is
cheap and exact). Round 3 repeats the same choice: `verify_328_r3.py` comes from
an anchored builder, and `audit_superset_328_r3.py` plus
`rebuild_check_328_r3.py` make "r3 is a superset of r2, nothing edited" a
machine-checkable claim rather than an assertion.

**D7 — D5 is retained but relabelled a consistency check, not teeth.** (r2
decision, under F4.) D5's two residuals vanish identically by commutativity, so
it cannot discriminate. Rather than delete it (which would break the r1 ⊂ r2
superset) I keep it and add **D7**, the exact-rational discriminating instance,
plus perturbation **S6**. The proposal now says explicitly which check carries
the teeth.

**D8 — Add the pairing precision note under F3 rather than leaving row 3 at the
review's wording.** (r2 decision.) Row 3 uses the gatekeeper's snippet verbatim.
In the body I add the fuller corpus picture — the symplectic form on `Π` (L2905),
its transport under the Weyl isometry (L3589–3591), and its listing among the
lifted one-particle data (L3663–3665) — because a bare "no pairing on the lifted
one-particle space" is readable as "no pairing anywhere", which L3663–3665
complicates. The note is flagged as an r2 narrowing and explains why it supplies
neither (L-1) nor (L-2). *Rejected:* silently omitting L3663–3665 (a reader
finding it later would read the absence claim as over-stated).

**D9 - Confirm disposition (b) without presuming integration.** (r2 decision,
re-confirmed in r3.) The gatekeeper's disposition is conditional on the F8/F9
corrections, which are applied; I record confirmation and stop. I do not write to
`reports/ledger.md`, consume an ordinal, or ship a payload.

**D10 - Apply the LF restoration to EVERY ledger citation, not only to the ones
review-r2 listed, and record the mapping.** (r3 decision, under F8.) The rule is
mechanical - LF = the round-2 universal-newline number minus 4 on these lines -
and review-r2's list names twelve locations; five more carry the same artifact
(the r1-findings F6 row, the Source-reading read range, the Proposed-changes
disposition sentence, Decision D3, and r2's re-check item 6). Fixing only the
listed ones would leave stale citations inside the very record whose defect class
F6/F8 targets. The full mapping is tabulated under "F8". *Rejected:* an
edit-to-the-list (leaves the record wrong); restoring the citations with no
mapping table (the gatekeeper could not check completeness).

**D11 - Leave the one quoted ledger citation inside a quotation unchanged.** (r3
decision, under F8.) Discrepancy 1 quotes the frontier edge's `named_as`, which
cites "ledger L10051-10052"; that quotation is verbatim and LF-correct, so it is
kept and annotated rather than "corrected". *Rejected:* silently altering a
quotation (it would no longer be a quotation, and the frontier's own citation is
right).

**D12 - Back the F9 correction with machine evidence (D8 + S8) rather than
restating the gatekeeper's characterization.** (r3 decision, under F9.) The
corrected sentence is a mathematical claim about an operator class, and the
repository convention is that a central equation carries a reproduction pack. D8
verifies the entrywise identity symbolically for a general `T` and a general
`diag(ρ)`, exhibits the counterexample inside D7's own instance, adds an
off-default repeated-`ρ` control and a distinct-`ρ` control; S8 gives it teeth.
*Rejected:* text only (the claim would then rest on the review's word rather than
on a check the gatekeeper can re-run).

**D13 - Add a citation guard (A24) on `proposal-r3.md`, with a positive control.**
(r3 decision, under F8.) The disposition records this package by slug into
`reports/ledger.md`, so the citations enter a permanent record; A24 makes the
restoration checkable rather than asserted, and S11 proves the guard is not
vacuous. It is a hygiene check on this package's own text - no physics, no new
assumption, and it constrains nothing outside this folder. *Rejected:* no guard (a
later edit could silently re-introduce the artifact).

**D14 - Render the gatekeeper's ASCII snippets in this proposal's notation,
wording verbatim.** (r3 decision.) Review-r2's snippets transliterate `rho` and
`--`; the corrected passages use `ρ` and the proposal's own dash style (the
snippets themselves already contain `M_ρ`). Round-3 text uses an ASCII hyphen for
line ranges and for parenthetical dashes where round-2 text used en/em dashes;
the numbers, the wording and the punctuation structure are kept exactly, and no
round-2 line outside a replaced range is touched, so both dash styles remain in
the file. *Rejected:* importing the ASCII form verbatim (two notations for one
symbol inside one paragraph); re-wording the snippets (they are the smallest
corrections); normalising the dashes of the whole file (that would edit round-2
text this round must not change).

**D15 - No file can pin its own hash; the folder manifest carries those.**
(r3 decision.) Four pin-table rows are therefore marked "see manifest" rather
than carrying a hash: `proposal-r3.md` (self-referential),
`patch_proposal_328_r3.py` (it generates the file that would carry its hash, so
recording the hash inside it would change it), `fix_patch_proposal_328_r3.py`
(the state it left the builder in is recorded by the manifest, not by the
proposal the corrected builder generates), and the r3 output captures (produced
after this proposal is final). All of them, plus every other file in the folder
and a re-hash of the 21 r1/r2 baseline pins, are recorded by
`manifest_328_r3.py` in `output_pins_328_r3.txt`, which is generated last.
*Rejected:* a self-hash row (arithmetically impossible); pinning the builder by
editing it after the build (that would break `rebuild_check_328_r3.py`).

---

## Milestone assessment

**None. Routine.** Fresh assessment against the `MILESTONE.md` triggers after the
round-3 corrections, made independently of review-r2's own assessment (which also
returned **none**):

- **Trigger 1** (a remaining step derived) - does **not** fire. Round 3 derives
  nothing: it applies three corrections. The named missing step (`dC^prep/dε|₀`,
  the state identification) is neither constructed nor computed, and the
  divergence identity re-derived in round 2 is already in the corpus (L3657).
- **Trigger 2** (a new no-go ruling out a class) - does **not** fire. The result is
  still the round-2 corpus-absence claim, explicitly *not* a theorem of
  non-derivability, *not* a refutation and *not* a no-go over any theory class
  (`frontier.yaml` L5991: "It is NOT an accepted bounded no-go, no class bounds
  it"), and avenues 1-4 remain live routes.
- **Trigger 3** (a merged or accepted claim shown wrong) - does **not** fire, and
  round 3 makes this firmer: the retraction it records is of **review-r1's F6
  citation corrections**, which live in a review record and in this package's own
  round-2 text, not in any integrated claim. No `PRIOR-CLAIM-ERROR`. The corpus's
  `div` identity is confirmed, not corrected.
- **Trigger 4** (status / priority / completion change) - does **not** fire. None
  proposed or made.
- **Trigger 5** (structural change to the NAMCG core; scope change making a
  critical-path dependency optional) - does **not** fire. Spacetime and the metric
  remain emergent; no dependency is made optional.

Round 3 **narrowed** one round-2 statement (section 4(iii), F9) and **restored** a
set of citations (F8) rather than adding a result; the new check **D8** verifies a
piece of linear algebra the correction asserts, and supplies no corpus data. Per
the 2026-10-14 directive this is **not** a `BREAKTHROUGH`, and none is flagged. The
gatekeeper decides.

---

## Status-label recommendation

**None.** The critical-path set re-derived from `ch17-agenda.tex` L720–752 is
**A, B, C, D1, E, F, G-derived, N**, with H, I and J optional within their stated
scopes. This package touches no label.

Affected labels, if any were to be considered: **none**. Problem A stays
`Status: OPEN`, `Priority: CRITICAL PATH for the matrix-derived label`,
`Completion: PROGRAMME CONDITIONAL`. Sub-problem 1's symmetry clause and STATE
clause stay open. No label edit is made in any file and none is requested.

The pre-existing `D1`/`G-derived` versus `D`/`G` naming discrepancy between
CLAUDE.md rule 1 / Chapter 17 and the problem-ledger appendix is flagged, not
resolved, and is already author-carried.

---

## Author decision needed

**None.** No `RESEARCHER-DECISION` or `AUTHOR-DECISION` flag is open, and none is
created by this round. Review-r2 raised no `RESEARCHER-DECISION` ("F8/F9/F10 are
corrections with uniquely smallest fixes, not direction choices"), so there is
nothing to resolve here; the choices it left open are decided in "Decisions Taken"
D10-D15 in favour of the derivation route. No structural change to the NAMCG core
is proposed; no scope change making a critical-path dependency optional is
proposed.

The (H1) misattribution and the `rank_reason` overstatement (Discrepancy 1) and
the (D-1)/(D-2) conflation (Discrepancy 3) are **documentation discrepancies in
advisory records**, not manuscript text and not author decisions.

---

## Remaining open step

Exactly one object, unchanged from package 327:

> **Compute `dC^prep/dε|₀`**, or equivalently construct `ω_prep` on the nonconstant
> background within the Darboux-lift class, so that the matching condition
> `-Q_0 (δD_X + δg) Q_0|_{lifted} = dC^state,prep/dε|₀` can be evaluated rather
> than stated.

To close the **symmetry clause** specifically (the object of this edge), one must
supply **one** of:

- **(L-1)** a corpus or derived statement that the induced density acts as a
  *multiplication operator* in the graph basis — an operator identity, not the
  condensed CCR sentence at L3593–3595;
- **(L-2)** a *constructed real graph basis* on the lifted one-particle space, or
  more weakly a **real structure** (antiunitary conjugation) on it, since
  transpose symmetry is a statement about a real formulation rather than about a
  basis per se — from the commuting spectral data (`appH` L3573–3576: the cut,
  slice coordinate and slice tuple are functions of the one commuting tuple
  `J^Y`, whose spectral projections commute), with recorded reality and
  orthonormality;
- a derived **formula for (D-1)** and/or its **identification with (D-2)**, which
  the corpus does not record.

Supporting steps that remain open behind it: **(H1)** `ω_prep` quasi-freeness
(unproved; the corpus absence); the **dimension** of the lifted one-particle
space; the **shareability** of the density between the two sides; the **gauge-term
identification** at `appH` L2577–2597.

### Ranked avenues (derivation-first, 2026-11-20 directive)

Avenues whose exploration could yield **positive derivation-grade data** for a
named missing step rank first. Round 2 adopted review-r1's re-ranking, which
places the (D-1)/(D-2) resolution above the covariance-side route; I concur,
because the conflation is the load-bearing defect this package exposed and avenue
2 cannot mean anything until the object is fixed. Review-r2 proposes no
re-ranking - its verdict is `ACCEPT WITH REQUIRED REVISIONS` on three
corrections, none of which adds or removes an avenue - and round 3 adds none:
avenue 1 stays first and avenue 3 stays the construction route. The (D-1)/(D-2)
contrast that the Proposed-changes disposition asks the record to carry is a
**lead** for avenue 1, not a result. The F9 correction (D8) closes no avenue: it
characterizes one operator class inside the reduction lemma and supplies no corpus
data.

1. **Derive the formula for (D-1) and/or its relation to (D-2).** The corpus
   records no formula for the one-particle-space density. Deriving it — or proving
   it equals the relabelling Jacobian (D-2), or proving the distinction is
   immaterial at the sub-lemma's order — would resolve the conflation and either
   supply the missing data or show the clause is vacuous-at-order.
   Positive-aimed. **Ranked first by review-r1; adopted.**
2. **Derive the density factor in the restricted lifted covariance.** The object
   327 row 6 records absent and the object the model `P_e = M_e O_e` supplies by
   hand. A derivation of the factor — and of its symmetry — would convert the
   model component into derived data. *It must resolve avenue 1 as a
   precondition*, since it is the same object attacked from the covariance side.
3. **Construct a real graph basis from the commuting spectral data** (`appH`
   L3573–3576), with recorded reality and orthonormality, or — the relaxation
   review-r1 names — a **real structure** on the lifted one-particle space. This
   supplies **(L-2)** directly. Corpus support the round-1 ordering under-weighted
   and now recorded: `appH` L2902 (`Ξ` real antisymmetric), L2905 (`O_ε` real
   orthogonal, preserves `σ`), L3573–3576 (commuting spectral projections),
   L3589–3591 (Weyl isometry transports the constant-block symplectic form),
   L2921–2922 (`P` lifts to an isometry of the cover). Positive-aimed: a
   construction, not a negative. **This is the avenue that a strict
   non-derivability reading would have excluded, and it is why F1's correction
   matters for the route choice, not only for the wording.**
4. **Record the Darboux-class reality conventions.** Promotes row 7 from
   conditional to established. Documentation step, lowest impact, cheap.

**On the record, NOT proposed as the next package** (only plausible outcome is
the same absence claim in a wider class, or invention):

- Extending the absence claim to wider classes (other orders, signatures,
  non-Darboux backgrounds, general non-quadratic states), and in particular
  attempting to upgrade it to a non-derivability theorem without a counter-model.
  The claim is already scoped; widening it adds no derivation-grade data.
- **Positing** a graph basis (or an inner product, or a density formula) and
  calling the result a derivation. This is invention, not derivation.
- Re-minting or re-ranking the frontier edge on the strength of the symmetry
  clause being "a NAMED hypothesis" or "gating": per Discrepancy 1 / F7 it is
  neither, post-N1.

---

## Special instructions for the gatekeeper

**Scope limits — all of these travel with the result.** First order in the
background gradient; Darboux / Hilbert–Schmidt class; `b` smooth; **Euclidean
section**; **Gaussian order**; and derivability from the **recorded corpus data
only** at HEAD `2de51a3`. The result says nothing about the Lorentzian form,
general non-Darboux backgrounds, orders beyond the first, the electric centre or
the gauge-invariant subalgebra, the square-integrable `A` class, or the truth of
the clause outside the corpus.

**What must NOT be asserted.**

- That the symmetry clause is **derived**. It is **not**.
- That the symmetry clause is **not derivable** from the corpus, that it
  **requires** (L-1)+(L-2), or that deriving it "would require assuming itself".
  What is proved is an **absence**: the corpus records no formula for (D-1), no
  basis, no pairing on the lifted one-particle space, and no identification of
  (D-1) with (D-2). A strict non-derivability would need a counter-model, which
  does not exist here. (F1.)
- That the reduction is an **iff**. Only **sufficiency** is proved; the converse
  is explicitly not claimed and could fail (e.g. a real structure rather than a
  globally real basis, or Hermitian rather than transpose symmetry). (F2.)
- That `M_ρ` is **diagonal** in the graph basis, or that its symmetry follows
  from diagonality. `W` is symmetric and **not** diagonal for the pack's own basis
  with a generic multiplier (**D6**). (F2.)
- That transpose symmetry fails in a complex basis **because the basis is
  complex**. It fails because of the **sesquilinear pairing**; a complex basis
  with a bilinear pairing gives a symmetric `W` (**D3b**). (F2.)
- That the corpus records **no pairing anywhere**. It records the symplectic form
  on `Π` (L2905) and its transport (L3589–3591, L3663–3665); what it records
  nowhere is a Hilbert inner product, a density formula or a basis on the lifted
  one-particle space. (F3.)
- That "52" is an occurrence count. It is a **line** count; the substring occurs
  61 times and the word 49 times, and the lift region is 0 under all three
  methods (**A19**). (F5.)
- That Problem A, sub-problem 1, or the STATE clause is closed or advanced.
- That the symmetry clause is **"(H1) of the 327 sub-lemma"**, or that it is
  **gating** for the sub-lemma's first-order split. It is a model component
  (327 row 6) and, post-N1, the split is stated for every `W` and the
  cancellation rests only on `W` being shared (327 rows 11, 21, 22). (F7.)
- That (D-1)'s triviality (`1 + O(ε²)`) is a **corpus** fact (row 11: input, 325's
  formula), or that the reality of (D-2) is a **corpus** fact (row 7:
  convention-conditional).
- That the result **rules out a class** of theories or models, or is a theorem-
  level no-go.
- That the trichotomy lemma **derives the missing step**. It localises the clause
  to (L-1)+(L-2) in one direction; it supplies neither link.
- That `ω_prep` is constructed, or that `ω_lift = ω_prep`. Neither is established.
- That the (D-1)/(D-2) distinction is *resolved*. It is **exposed**; this package
  does not prove they are distinct as operators, only that their first-order
  behaviour differs under the 325 provenance.
- That the operators symmetric for **both** real products are exactly the
  multiplication operators. They are not, when `ρ` has repeated values: D7's own
  `ρ = diag(1,2,1,3,1,2)` has the equal-`ρ` index set `{0,2,4}`, and a symmetric
  non-diagonal block on it commutes with `diag(ρ)` exactly (**D8**). The
  equivalence holds only for **distinct** `ρ` values. (F9.)
- That the ledger citations in this package use `splitlines()`/universal-newline
  numbering. They use the **LF** convention (`grep -n` / editor numbering); the
  two differ by **+4** after LF line 2522 because `reports/ledger.md` carries
  4 legacy bare CRs (**A20**, **A21**). (F8.)
- That review-r1's F6 citation "corrections" stand. They are **retracted** as the
  same artifact; the round-1 citations were correct. (F8.)
- That the phrase "the symmetric induced density of the graph restriction" is in
  the ledger N1 correction text. It is in package 327's **sub-lemma statement**
  (`proposal-r4.md` L556, wrapping to L557, as corrected by N1); it occurs 0 times
  in 327 `review-r4.md` and 0 times in the N1 text (**A23**). (F10.)
- That round 3 adds a result. It adds **corrections and their machine evidence**;
  the mathematics of rounds 1-2 is unchanged except the section 4(iii)
  equivalence.

**What to re-check.**

1. **The one-directional reduction (section 4)** and its three corrections: that
   (i) symmetry comes from commutativity and not from the weighting or from
   diagonality (**D6**, **D7**); that (ii) basis-reality and pairing type are
   distinct hypotheses (**D3b**); and that (iii) **D7** really discriminates -
   check the exact rationals by hand: `T1` symmetric non-diagonal, unweighted
   residual `0`, weighted residual `−124`, equal to `u^T[T1,diag(ρ)]v`;
   `T2 = diag(1/ρ)S` weighted `0`, unweighted `−47/2`; `M_σ` both `0`. Confirm
   that no step asserts the converse.
2. **The F9 correction (section 4(iii), D8).** Re-derive `[T,diag(ρ)]_{ij} =
   T_{ij}(ρ_j − ρ_i)` by hand, then confirm the three D8 facts: the symbolic
   identity for a general `T`; the symmetric non-diagonal block on `{0,2,4}`
   commuting exactly with D7's own `ρ`; and the distinct-`ρ` control. Off-default
   probe: `ρ = diag(2,5,2,1,7,2)` with the block on `{0,2,5}`.
3. **The corrected headline and row 13**, that they state an absence and not a
   non-derivability, and that the class **established** is attached to the absence
   statement.
4. **Row 3 and the section 1 pairing note**, including my r2-added narrowing
   (L3589-3591, L3663-3665).
5. **The corpus divergence identity (B1-B5)** and the sign convention (forward
   `+`, pullback `−`).
6. **The two-density contrast (E1-E3)** and the provenance-conditionality of
   row 11, including the r2 sharpening from `appH` L3569-3570.
7. **The (H1) flag and the F7 narrowing**: re-read 327 `proposal-r4.md` rows 6,
   11, 13, 15, 21, 22 and ledger **L10025-10031** (N1) and **L10047-10051** (LF),
   and confirm that the clause is a model component and not gating for the split.
8. **The F8 restoration.** Re-run **A20**/**A21**/**A22** and check the mapping
   table line by line against the live ledger under the LF convention, including
   the five locations review-r2's list did not name (the r1-findings F6 row, the
   Source-reading range, the Proposed-changes disposition, Decision D3, and r2's
   re-check item 6, which is item 7 above). Confirm that no stale +4 number
   survives outside a retraction paragraph (**A24**, control **S11**), and that
   the two withdrawn bullets are gone.
9. **The corpus pins (A1-A19)**, especially **A18**/**A19** (the synonym probe and
   the three counting methods).
10. **The self-tests are not vacuous.** The pack has 11 perturbations and 0 dead
    controls; the verify builder has 4 positive controls; the proposal builder has
    4; the audit has 7. The r3 verify builder's own post-guard caught one invalid
    guard of mine on the first build attempt (it required the string
    `verify_328_r2.py` to survive in the built file, which the doc-head and Run
    edits legitimately remove); it is replaced and the shipped build is post-fix.
    The proposal builder's first self-test run exposed a second defect of mine:
    its P1 control drifted a source line that lies **outside every edit range**,
    so it proved nothing and reported DEAD. P1 now drifts a genuine range
    boundary in both directions (a first-line prefix and a last-line suffix) and
    requires both to abort; it also raises if either mutation fails to apply, so
    the control cannot become vacuous silently.
11. **The superset claim**, via `audit_superset_328_r3.py` and
    `rebuild_check_328_r3.py`: r3 is a superset of r2 by check name and status,
    all 694 r2 code lines are present in order, and both shipped r3 files are
    byte-identical to in-memory rebuilds from their pinned sources.
12. **The r1/r2 baselines are untouched**: `verify_328_r1.py`
    `d80a93f075270ab5` / 26,021 B, `verify_328_r2.py` `34b4a8889917cc92` /
    36,706 B, and `proposal-r1.md`, `proposal-r2.md`, `review-r1.md`,
    `review-r2.md` plus every r1/r2 output re-hash to their pins; the re-hash is
    recorded in `output_pins_328_r3.txt`.
13. **A quotation-fidelity nit found while re-checking F10; recorded, NOT
    fixed.** Section 1 quotes 327's (H3) as "same cut dressing `Ξ` **and**
    same relabelling Jacobian density `W`" and cites 327 `proposal-r4.md` row 15,
    L383. That line renders the generator in ASCII as `Xi`, not as `Ξ`; they
    are the same generator (appH L2902 writes `\Xi`, real antisymmetric), but the
    quotation is therefore **not verbatim from the cited line**. The sentence is
    inherited round-2 text (`proposal-r2.md` L315-316, a file with no CR bytes, so
    its numbering is unambiguous) and lies outside every round-3 replaced range -
    the F10 edit replaces r2 L317-318 only - and round 3 makes no correction
    beyond the gatekeeper's F8/F9/F10 list, so I leave it unchanged and record it
    here. At integration the gatekeeper or integrator may prefer `Xi` inside the
    quotation, or the quotation marks dropped; either is a text change, not a
    result change. No pack check depends on it.

**Tooling.** `payload_kit.py` is **not applied** (no payload, no splice).
`citecheck.py` and `label_index.py` are **not applicable** (no `\cite`, no new
label). No **manuscript** build was run because no candidate `.tex` bytes exist;
the only round-3 builds are the two one-shot builders above, and
`rebuild_check_328_r3.py` proves both shipped targets are byte-identical to
in-memory rebuilds from their pinned sources. If a later round integrates, the
full out-of-repo compile certificate is a precondition and the integrator must
re-verify any anchor against the **working tree**, not `HEAD`.

**No label change** is made or requested. Problem A stays `OPEN` /
`CRITICAL PATH for the matrix-derived label` / `PROGRAMME CONDITIONAL`. Spacetime
and the metric remain emergent.