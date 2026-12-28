# Proposal 310-ab-positivity-pointer-corrections, round 1

## Result

A pointer-only corrections package (proposed ordinal 222) with two in-line edits to `chapters/appH-microscopic-proofs.tex`. Neither edit adds mathematics, removes text or changes a label.

- **E1 (required by review 306-r1 F3; ledger "## 219", PENDING line).** The Problem B scope sentence in the paragraph on the conjugate of the half-space state says the reconstruction "is not inherited from a reflection of the matrix integral, by the statement on the matrix algebra". After item 219 this is incomplete in the two places F3 names, and E1 appends a pointer to the item-219 paragraph ("A reflection of the Gaussian fluctuation measure ...", in `sec:status-A`):
  - For a scalar component at the constant block, the whole Gaussian measure is now reflection positive under a reflection built from the matrices.
  - For maps that are not algebra maps, the relevant obstruction is item 219's statement: no S_2-invariant affine map is both a reflection-positive half-space pairing and a symmetry of the quartic term.
- **E2 (Part 2 consistency).** The free/Poisson lemma says that step 1 holds "with the inputs stated there". It does not mention that item 219 makes one of those inputs, the free-field reconstruction, follow from the matrix measure in exactly that class. E2 adds one sentence after the item-218 pointer and keeps the time-zero/wedge equality as an input.

No other stale passage was found (see Research). The certificate passes with 0 Overfull boxes and 0 undefined references.

## Target and status

- **Problem A** (ledger, appH L16-18): Status OPEN; Priority CRITICAL PATH for the matrix-derived label; Completion PROGRAMME CONDITIONAL. Original target: the Problem A item of `sec:ch17-done` (derive `ass:dictionary`, or route (b)). The edits affect route (b) sub-problem 2 bookkeeping only.
- **Problem B** (appH L3323): Status OPEN; Priority CRITICAL PATH; PROGRAMME CONDITIONAL. E1 edits a scope sentence of B's paragraph on the conjugate of the half-space state. It narrows a "not established" statement by pointing to an established result in another class and changes nothing in B's target.
- **Classification:** PROGRAMME-CONDITIONAL. Nothing is derived here; both edits are pointers.
- **Discrepancies:** none found. The agenda and ledger agree on A and B as critical path.

## Source reading

Digest + targeted reads (`make_digest.py --check`: DIGEST CURRENT; per memory this is weak evidence on the dirty tree, so the PRE was re-hashed directly: cce7586e.../1763474, matching the ledger 221 POST). Read in full:

- appH L13-110: the A ledger label, the free/Poisson lemma and the General sector.
- appH L3111-3321: item 217 (L3111), item 219 (L3148), item 220 (L3195), item 221 (L3246) and the Missing step.
- appH L6700-6727: the whole B paragraph on the conjugate of the half-space state, including the anchor sentence at L6727 (the anchor was formerly at L6588).
- Every other OS / reflection-positivity mention in appH: L8089, L10426, with greps for "reconstruction remains an input", "statement on the matrix algebra" and "reflection positiv".
- Ledger entries 216-221 and review 306-r1 F3.

This is not a full scan; the gatekeeper's 3(a)/3(c) full scan is due.

## Research and reasoning

**E1 fidelity check against item 219 (L3148-3193).**

- *First clause.* Item 219 defines ϱ = t ⊗ id from K (built from X^1, X^2) and shows S_2∘ϱ = S_2. The reflected covariance form is ≥ 0, so "a Gaussian measure is reflection positive exactly when its covariance is", and e^{-S_2} is RP for (ϱ, 1_(0,∞)(J_2)). The text states that "the positivity holds for the whole Gaussian measure and not only for its two-point function" for one scalar component at the constant block. The first clause ("for a scalar component ... positivity of the whole Gaussian measure under a reflection of the fluctuations built from the matrices") restates exactly this.
- *Scalar sector of B's pairing class.* Under the Weyl map, ϱ is f(x) ↦ f(x̄), i.e. L = 1 on a scalar. B's paragraph records that the three pairings agree on scalar fields. ϱ is therefore B's pairing on the scalar sector, and the exception is about B's object.
- *Wording "a reflection of the fluctuations" rather than "a reflection of the matrix integral".* ϱ is not a symmetry beyond the Gaussian order (L3184), so it is not a reflection of the matrix integral. That is why the clause speaks of the fluctuations.
- *Second clause.* L3188 states: "in this class no map that leaves S_2 invariant is both a reflection positive pairing of a half-space for the Gaussian measure and a symmetry of the quartic term". The class is affine maps with S_2(f∘A) = S_2(f), with conjugation, and for the quartic term also with orthogonal index maps (L3187).

**Why E1 departs from the ledger wording (Decision D1).** The anchor moved from L6588 to L6727 with its text unchanged, and `sec:status-A` resolves. The orchestrator's adaptation conditions are therefore not met literally. The recorded second clause, however, reads "in the point-map class, none is also a symmetry of the quartic term", which has two problems:
1. "Point-map class" occurs nowhere in the manuscript (grep: 0 hits).
2. Read literally, the clause drops the two hypotheses of L3188, namely S_2-invariance and the conjunction with being a reflection-positive half-space pairing. Review 306-r1 F1 was precisely a finding about the S_2-invariance hypothesis being dropped.

E1 therefore restores those hypotheses verbatim from L3188, in B's vocabulary ("the Gaussian part of the weight" in place of the A-local symbol S_2, which B's paragraph does not define). It uses "that paragraph" for the second reference to avoid repeating the long locator. The first clause is verbatim. The verbatim ledger wording is retained below as the rejected alternative, so the gatekeeper can choose.

**E2 (Part 2).**
- The lemma sentence (L66-72) cites "the inputs stated there". Item 217's closer lists these as "the reconstruction of the free field and the equality of its time-zero and wedge algebras, taken as inputs, and the free-field theorems cited".
- Item 219 L3175 states: "For this component, at the constant block and the Gaussian order, that input therefore follows from the matrix measure through ϱ, without Assumption ass:dictionary ...; the equality of the time-zero and wedge algebras remains an input."
- The 217 class (constant block, one scalar component outside the connection sector, Gaussian order) is the 219 class, so "In the same class" is accurate. The lemma sentence stays true but no longer gives the reader the current input list.
- The pointer says "below", and the item-219 paragraph comes after the lemma (the script asserts the order).
- E2 does not mention ass:dictionary. The lemma's own scope does not need it, and adding it would risk an overclaim; the scope guard forbids the token.

**Passages checked and not edited.**

| Passage | Reason no edit is needed |
|---|---|
| General sector L101-107 ("with the inputs stated there") | Parallel statement, still true. The lemma pointer two paragraphs earlier suffices, and the "at most 2 edits / smallest text" rule applies. |
| Item 217 closer (L3141) | Lists the reconstruction as an input, but item 219 immediately follows and says verbatim that the input follows in that class. Adjacent, not stale. |
| Missing step (L3287-3317) | Names the route-(b) sub-problems only, and 219 does not complete either. |
| Items 220/221 closers (L3243, L3284) | "beyond the Gaussian order the reconstruction remains an input" is consistent with 219. |
| L8089 and L10426 (OS failure of the finite-N Euclidean measures on the invariant polynomial algebra, for the time reflection θ) | Different object (finite-N full measure, θ on the translation labels) from 219's Gaussian fluctuation measure about the constant block, which "is not a configuration of finite matrices" (L3154). No contradiction, and no pointer is owed. |
| Free/Poisson lemma "Which of these charges ... is not derived here (for half-spaces at constant Θ, see below)" | Already points forward. 219 does not answer which charge. |

Literature: none newly used. Cite keys in the edited lines (OsterwalderSchrader1973/1975, BisognanoWichmann1976, HislopLongo1982) were pre-existing; the script confirms they are present in bib.

## Claim classification

- E1 clause 1: pointer to an **established** (within-class, exact) derivation, item 219.
- E1 clause 2: pointer to an **established** bounded no-go, item 219 L3188, with its hypotheses.
- E2: pointer to an **established** within-class result (219 L3175). The time-zero/wedge equality remains an **input** (unresolved).
- Neither edit changes the **unresolved** status of the reconstruction beyond the Gaussian order or on nonconstant backgrounds.

## Proposed changes

File `chapters/appH-microscopic-proofs.tex`, PRE cce7586ee4d57aabb47937097453e931017d7786 / 1763474. Both edits are in-line replacements, each asserted unique.

### E1: Problem B, paragraph on the conjugate of the half-space state, scope paragraph (PRE line 6727)

The anchor occurs once: `and it is not inherited from a reflection of the matrix integral, by the statement on the matrix algebra. The statement on the matrix algebra is for maps acting affinely`. The text is inserted before the period after "matrix algebra". Everything else on the line is kept.

Before:
```latex
... at first order in \(t\) or for the Gaussian measure beyond its two-point function, and it is not inherited from a reflection of the matrix integral, by the statement on the matrix algebra. The statement on the matrix algebra is for maps acting affinely ...
```
After:
```latex
... at first order in \(t\) or for the Gaussian measure beyond its two-point function, and it is not inherited from a reflection of the matrix integral, by the statement on the matrix algebra, except at the constant block, where for a scalar component the paragraph on a reflection of the Gaussian fluctuation measure in Section~\ref{sec:status-A} gives the positivity of the whole Gaussian measure under a reflection of the fluctuations built from the matrices; for maps that are not algebra maps, that paragraph records that no affine map of the chart that leaves the Gaussian part of the weight invariant, also when composed with conjugation and an orthogonal map of the component index, is both a reflection positive pairing of a half-space and a symmetry of the quartic term. The statement on the matrix algebra is for maps acting affinely ...
```
Inserted bytes (`edit_E1_add_r1.tex`): sha1 c8a927869e80d82fa99682f1ff94e17efbb80c97, 588 B, no CRLF (mid-line).

Rejected alternative (the verbatim ledger "## 219" wording; see D1):
```latex
, except at the constant block, where for a scalar component the paragraph on a reflection of the Gaussian fluctuation measure in Section~\ref{sec:status-A} gives the positivity of the whole Gaussian measure under a reflection of the fluctuations built from the matrices; for maps that are not algebra maps, the paragraph on a reflection of the Gaussian fluctuation measure in Section~\ref{sec:status-A} records that, in the point-map class, none is also a symmetry of the quartic term
```

### E2: Problem A, free/Poisson lemma (PRE lines 70-72; new lines after line 71)

The anchor occurs once: `Killing flow; the diamond antecedent of the lemma on \(H_D\) therefore` CRLF `fails in that class.` CRLF `Mutual information follows`. Six new lines are inserted between "fails in that class." and "Mutual information follows". All existing text is kept.

Before:
```latex
Killing flow; the diamond antecedent of the lemma on \(H_D\) therefore
fails in that class.
Mutual information follows from the Araki formula. This records the
```
After:
```latex
Killing flow; the diamond antecedent of the lemma on \(H_D\) therefore
fails in that class.
In the same class, the reconstruction of the free field from the
Euclidean Gaussian measure, one of those inputs, follows from the
matrix measure through a reflection of the fluctuations built from the
coordinate matrices, as recorded in the paragraph on a reflection of
the Gaussian fluctuation measure below; the equality of the time-zero
and wedge algebras remains an input.
Mutual information follows from the Araki formula. This records the
```
Inserted bytes (`edit_E2_add_r1.tex`): sha1 cb3ddf5270607dcb65bca8b5a74c5f1e9d82417e, 384 B, 6 CRLF.

No closing status line is added: both edits sit inside existing paragraphs whose closers ("Problem~B remains open and PROGRAMME CONDITIONAL." and the lemma's "...two steps not derived here.") are kept unchanged. No other stale passage is owed, and no chapter-17 edit is owed.

## Verification scripts

- `proposals/310-ab-positivity-pointer-corrections/make_payload_r1.py`: the generator. Output is in `make_payload_r1.out`, the spliced file in `appH-microscopic-proofs-spliced-r1.tex`, and the inserted bytes in `edit_E1_add_r1.tex` and `edit_E2_add_r1.tex`.
- `proposals/310-ab-positivity-pointer-corrections/cert-r1.log`: the compile certificate.

Reproduction pack (run from the repository root):

```
python proposals/310-ab-positivity-pointer-corrections/make_payload_r1.py
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/310-ab-positivity-pointer-corrections/appH-microscopic-proofs-spliced-r1.tex --probe "except at the constant block, where for a scalar component" --probe "In the same class, the reconstruction of the free field"
```

Expected invariant output (pasted from `make_payload_r1.out` / `cert-r1.log`):

```
PRE re-hash: OK (cce7586ee4d57aabb47937097453e931017d7786 / 1763474)
item-219 paragraph: unique, inside sec:status-A: OK
E2 precedes item-219 paragraph ("below"): OK; E1 lies in sec:status-B: OK
E1 old occurrences in current text: 1 ; E1 replaced exactly once (+588 B)
E2 old occurrences in current text: 1 ; E2 replaced exactly once (+384 B)
POST recomputed by slicing equal: True
payload guards: CLEAN (E1 full line; E2 block); kit CTRL-FIRED 20 for E1 and 20 for E2, 0 DEAD
E1/E2 escape-survival: CLEAN
backslash-command delta PRE->POST: {'\\ref': 1} ; CTRL-FIRED backslash-survival (\ref eaten to CR)
CRLF: PRE and POST have no bare LF / bare CR; CRLF count PRE 10563 POST 10569 (+6) ; CTRL-FIRED CRLF
guard Status:/Priority:/Completion: lines byte-identical PRE vs POST (17 lines)
guard POST minus the two insertions == PRE; label-bearing lines unchanged (119 lines)
CTRL-FIRED status-line change ; CTRL-FIRED label wording added on an edited line
guard no-label-wording in new text: CLEAN
guard scope-content: CLEAN (6 required, 6 forbidden) ; CTRL-FIRED x6 / x6
E1 INS sha1 c8a927869e80d82fa99682f1ff94e17efbb80c97  588 B
E2 INS sha1 cb3ddf5270607dcb65bca8b5a74c5f1e9d82417e  384 B
PRE   sha1 cce7586ee4d57aabb47937097453e931017d7786  1763474 B
POST  sha1 61e9460dbbcfc409c3aae1747ef8f07217ed2042  1764446 B
CERT: rc=[0,0,0,0]; undefined citations 0, undefined references 0, multiply defined 0; bibtex warnings 0;
      Overfull hbox total 0, >2.0pt 0, max 0.000pt; 698 pages; both probes 1;
      git diff --check rc=0 (control FIRED); scratch removed; CERT PASS
```

Byte accounting: POST = PRE + 588 + 384 = 1764446. Labels used: `sec:status-A` (defined at appH L13, unique). No new label, citation or bib entry.

## Decisions Taken

- **D1: E1 restores the hypotheses of L3188 in place of the recorded "point-map class, none is also a symmetry" clause.**
  - Reason: the recorded clause uses an undefined term and drops the S_2-invariance and reflection-positive-pairing hypotheses, which is the defect class of 306-r1 F1.
  - Rejected: the verbatim wording, shown above for the gatekeeper's choice. The first clause is kept verbatim. The second clause still names the item-219 paragraph, as "that paragraph" right after the full locator.
- **D2: Part 2 makes one edit (E2), not two.**
  - The General-sector sentence is parallel and true.
  - The lemma pointer covers the reader's path.
  - Smallest text applies.
- **D3: E2 is placed after the item-218 sentence, not inside it.** Splitting "with the inputs stated there, for the half-spaces ..." would rewrite accepted text.

## Milestone assessment

Routine.

## Status-label recommendation

Current critical-path set (ch17 criterion / appH ledger): A, B, C, D1, E, F, G-derived, N. Affected labels: none. A and B are unchanged (OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL); the script asserts the Status/Priority/Completion lines are byte-identical.

## Author decision needed

None.

## Remaining open step

Unchanged by this package:
- **Problem A, route (b) sub-problem 2:** the time-zero/wedge equality; reconstruction beyond the Gaussian order (item 221 open relaxations H1, H2, H4, H3, H7); nonconstant backgrounds.
- **Problem B:** the reconstruction for the whole content (Dirac and connection sectors) and on nonconstant backgrounds; the replica identification of Tr ρ_D^n.

## Special instructions for the gatekeeper

- A 3(a)/3(c) full scan is due: this is the 5th integration since the item-217 scan, and E1 edits a Problem B scope passage.
- D1 departs from the ledger's verbatim wording. Check E1 clause 2 against L3187-3188, and choose between it and the rejected verbatim alternative.
- Neither edit may be read as making ϱ a symmetry of the matrix integral, as covering the Dirac/connection sectors, as extending beyond the constant block and Gaussian order, or as deriving ass:dictionary. The scope guard forbids these tokens.
- E2's "In the same class": check that the class of item 217 (L3141 closer) equals item 219's class (L3189), with one scalar outside the connection sector in both.
