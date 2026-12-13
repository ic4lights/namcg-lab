# Proposal 203-a-rank4-fixes-background-reading, round 2

Revision round. No new mathematics. The review-r1 snippet is adopted verbatim for payload sentences 18 and 21, and
the proposal-text record of Step 2 and of the irreducibility line is corrected. All other payload sentences are
byte-identical to r1 (`diff payload_src_r1.tex payload_src_r2.tex` shows exactly lines 18 and 21).

## Response to review-r1

| # | Severity | Finding | Response | Where verified |
|---|---|---|---|---|
| 1 | major | s18 "... is then a consequence rather than an additional hypothesis" can be read as making the item-202 bracket hypothesis redundant, so a reader infers that the Y-maps satisfy it, which clashes with appH L1810-1811 | Replaced verbatim with the review snippet. The new s18 says only that the bracket relations hold at T(X) = X because it is X, so the item-202 condition constrains a background-fixing T only through configurations other than X. The old phrase is now a NEGATIVE pin (generator) and a NEGATIVE probe (PDF cert), each with a firing control. New verify check I1/I2 illustrates the sentence on a finite stand-in | make203_r2 `GUARD withdrawn r1 wording absent (2); CTRL fires`; cert203_r2 negative probe 0 + control True; verify I1, I2, tooth I2 |
| 2 | minor | s21 "What excludes those maps from the class" covers all Y(1⊗V)Y^*, but the lifted members, the U_{α,n} subgroup at L1636, lie inside the class | Replaced verbatim with the snippet ("Those of these maps that lie outside the class are excluded from it by its form, ..."). The old phrase is a negative pin and probe | same guards; positive probe "Those of these maps that lie outside the class" = 1 |
| 3 | minor | Proposal Step 2 said "none is valid under (S)", which overstates: L1355-1356 hold under both readings. Irreducibility was cited at L164 but is at L168 | Corrected in the Step 2 record below. L1355-1356 do not discriminate; L1357-1359 and L1665 do. Irreducibility is cited at L168 (re-read: "The operators \(X_k\) act irreducibly, since ..."). No payload change: the payload claim "This is the reading that the classification of that paragraph uses" rests on L1357-1359 | proposal text only |

I checked the snippet for errors before adopting it and found none:
- In s18, "the preceding paragraph" is the item-202 paragraph, since the payload is spliced directly after it and before "Missing step.".
- In s19, "there" still refers to that paragraph.
- In s21, "these maps" refers to the maps \(\mathcal Y(1\otimes\mathsf V)\mathcal Y^*\) of s20.
- s23's scoping "treat the maps ... beyond the statement above" still applies.
- No new label, cite or number is introduced.

## Result

This section is unchanged from r1 except for the two corrections below.

**Established, exact, insert-only.** Under the reading used in L1354-1359, a transformation fixes the background
when it maps the background configuration to itself, with its constant shifts included:

(F) `R_k^l U X_l U^* + c_k = X_k`.

Under (F):
- The R = 1 elements are `(1, λU_{α,n}, ℓ(−α,n,0,0))`. They form an additive group and act on fluctuations by
  `a ↦ UaU^*`.
- The flow is the element `(1, h_P^{it} = (2π)^{−2it}U_{2t,0}, c_0 = −2ℓt)`. Its conjugation part shifts X_0 by
  2ℓt (L1126, L1359) and its constant shift cancels that, so it fixes the background exactly.
- The class is the stabilizer of the background among transformations of the recorded form, and c is determined by
  (R, U).

**Bounded negative, exact.** The strict reading (S), with all c_k = 0, leaves no continuous symmetry for the time
index on E_2/E_3, and only the E_1 rotations when all w_k are equal. This contradicts L1359.

**Definitional specification for the item-202 open step.** "Fixes the background" means T(X) = X. Two consequences
are stated precisely:
- **Corrected in r2.** At X the A_{4,12} bracket relations are automatic. The item-202 bracket condition therefore
  constrains a background-fixing T only through configurations other than X. It is not made redundant, which keeps
  L1810-1811 intact.
- Every map X + a ↦ X + La fixes X, including the Y(1⊗V)Y^* maps that preserve S_2 (L1374).
- **Corrected in r2.** The members of those maps that lie outside the class are excluded from it by its form. The
  recorded data that distinguish among them come from the cubic term.

**Not established:**
- the affinity lemma;
- fullness of the class;
- the selection of j_P;
- the interacting action;
- H_D;
- `ass:dictionary`.

Problem A stays OPEN.

## Target and status

- **Edge:** `A.map.rank4-fixes-background-reading` (Problem A, chain 4; frontier.yaml L2152; rank_post126 4, the
  upstream gating edge of the item-202 program, review-202-r2 L108 "upstream and gating").
- **Problem A (appH L15-20, verified live):** Status OPEN. Priority CRITICAL PATH for the matrix-derived label.
  Completion PROGRAMME CONDITIONAL. ch17 L671-676 (A not placed in the sequence; removes
  Assumption `ass:dictionary`), L703-706 (item: `ass:dictionary` derived, or chains re-derived without it).
  No discrepancy between appH and ch17 found for A.
- **Original target of the edge (frontier closable_now):** "state and justify what 'fixes the background' must mean
  for the recorded selecting flow given the recorded X_0 shift, with its src; an honest negative ... admissible".
- **Original target of Problem A:** derivation of the matrix-to-modular map (`ass:dictionary`). This package is three
  hops below it (Missing step appH L1844-1851 POST / L1820-1827 PRE -> selection input (a) L1374 -> symmetry class
  L1354 -> its reading).
- **Dependencies:** appH L146-168 (realization, `U_{alpha,n}`, irreducibility), L1097-1128 (`h_P`, flow, X_0 shift),
  L1323-1376 (S_2, the class L1354-1359, input (a) L1374), L1637-1666 (items 193/197: lifted family, "compensating
  shifts" sentence L1665), L1669-1699 (cubic term), L1788-1819 (item 202: open affinity step).
- **Classification of this package:** DERIVED (exact) for the reading and its consequences; PROGRAMME-CONDITIONAL /
  OPEN for everything Problem A needs beyond it. Closes nothing.

- **r2 note.** The quoted A status line and the ch17 rows were re-read and are unchanged since r1. The PRE pin was re-verified: sha1 6a4d48aff7348091e7a65ffe78fa9bcea3193837, 1,212,364 B.

## Source reading

Digest + targeted reads, not a full scan.
- `scratch/digest.md` reports `dirty-chapters: yes`, from accepted integrations not yet committed. I therefore read the working-tree files directly.
- r2 re-reads:
  - appH L164, L166 and L168. The irreducibility sentence "The operators \(X_k\) act irreducibly ..." is on L168.
  - L1354-1359.
  - L1665.
  - L1810-1811 ("Symmetries outside the bracket-preserving class, ...").
- The r1 reading list is otherwise unchanged; see proposal-r1.md "Source reading".
- No file was unreadable.
- Protocol 3(c) is not triggered: the payload is insert-only and touches no definition, assumption, scope or status passage.

## Research and reasoning

Steps 1, 3, 4 and 5 of proposal-r1 stand unchanged, with one exception: the irreducibility citation in Step 5 is now
**appH L168**, not L164. Steps 2 and 6 are recorded here in corrected form.

**Step 2, corrected record (which sentences of L1354-1359 discriminate between (F) and (S)).** Let T = (R, U, c).
- **L1355-1356 hold under both (F) and (S).** They do not discriminate.
  - Under either reading, `UX_lU^*` is an affine combination of the X_k: with constants c_k under (F), and with zero constants under (S).
  - Scalars drop out of commutators, so R preserves the structure constants up to sign (L1355).
  - The identity-component analysis giving b = 0, a = ±1 or |a| = 1 (L1356) uses only R.
  - r1's sentence "none is valid under (S) as written" overstated this and is withdrawn.
- **L1357 discriminates.**
  - For R = 1, (F) gives `UX_kU^* = X_k − c_k`, so the brackets give `Σ_m c_kl^m c_m = 0`, that is c_2 = c_3 = 0 (verify D1).
  - The sentence's own reason, "which constant shifts leave unchanged", has content only if shifts are allowed.
  - Under (S) all c_k vanish a priori, so there would be nothing to force.
- **L1358 discriminates.**
  - "Constant shifts of X_0 and X_1 force this function to be ... |ζ|^{iα}e^{iβφ}" requires non-zero c_0 and c_1, which is (F).
  - Under (S) it would give only α = β = 0 (verify C1/C2).
- **L1359 discriminates.** It puts the flow in the class while recording its X_0 shift, which is consistent only under (F) (Step 3, B2/B3).
- **L1665 states (F) directly:** "The class is defined by transformations that fix the background through compensating shifts".

So the payload claim "This is the reading that the classification of that paragraph uses" stands on L1357-1359 and
L1665. The payload states it without the r1 overstatement: its sentence 8 lists the L1355 consequence and the
R = 1 consequences without claiming that L1355 discriminates.

**Step 6, corrected record (consequences for the gated edges).**
- (a) This part is unchanged. The class is the stabilizer of X among the transformations of the recorded form, and `c_k = X_k − R_k^l U X_l U^*` must be scalar.
- (b) **Corrected.**
  - For T with T(X) = X, the image of X satisfies the A_{4,12} relations because it is X.
  - The item-202 bracket condition therefore constrains a background-fixing T **only through configurations other than X**.
  - It is not made redundant by (F). In particular, a background-fixing T need not satisfy it: L1810-1811 records the multiplicity-unitary maps as outside the bracket-preserving class.
  - The open step's hypothesis is still fixed as T(X) = X.
- (c) **Corrected.**
  - Every `X + a ↦ X + La` fixes X. L1374 records that the Y-maps preserve S_2.
  - Among the Y-maps, the lifted members, the U_{α,n} subgroup (L1636), lie inside the class.
  - The members outside the class are excluded from it by its form.
  - The recorded data that distinguish among them come from the cubic term (L1669-1699).

Fork record, ranked avenues and literature: unchanged from proposal-r1 (no new sources; none cited in the payload).

## Claim classification

| # | Claim | Class |
|---|---|---|
| C1 | `U_{α,n}X_0U^* = X_0 + ℓα`, `U_{α,n}X_1U^* = X_1 − ℓn`, X_2, X_3 fixed; `h_P^{it} = (2π)^{−2it}U_{2t,0}` | established (re-derives L166, L1124) |
| C2 | (F) is the reading the recorded classification uses; discriminating sentences L1357-1359 and L1665 (L1355-1356 hold under both) | established (r2-corrected scope) |
| C3 | R = 1 elements `(1, λU_{α,n}, ℓ(−α,n,0,0))`, additive group law, fluctuation action `a ↦ UaU^*` | established |
| C4 | Flow = `(1, h_P^{it}, c_0 = −2ℓt)` fixes the background exactly | established |
| C5 | (S) leaves no continuous symmetry (E_2/E_3 time index), only E_1 rotations (all w equal); contradicts L1359 | established bounded negative (hypothesis: recorded affine form with c = 0) |
| C6 | Class = stabilizer of X in the recorded form; c fixed by (R,U); at T(X) = X the bracket relations are automatic, so the item-202 condition constrains such T only off the background | established (r2-corrected wording) |
| C7 | Background fixing does not exclude Y(1⊗V)Y^*; members outside the class are excluded by its form; recorded discriminating data are the cubic term | established (consequence of C6 + L1374, L1636, L1669-1699) |
| C8 | Affinity lemma | unresolved |
| C9 | Fullness; selection of j_P; dictionary assumption | unresolved |
| C10 | NC-gauge "translations are inner" analogy | context only; not cited, not used |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`. **Insert-only** (+24 CRLF lines, 4,801 B). No existing sentence
is amended (L1126, L1354, L1359, L1374, L1665 untouched). **Placement** unchanged from r1: after the item-202
paragraph (its last line `and close nothing in Problem~A.` at PRE L1818) and its blank line, immediately before the
unique two-line anchor (PRE L1820-1821; occurs once; the bare heading occurs 9 times and is not used):

```
\paragraph{Missing step.}
An error-controlled identification of the algebraic inclusion generated
```

Inserted text = `payload_src_r2.tex` (LF source, sha1 b15966c2..., 4,776 B) converted to CRLF with a trailing blank
line (INS sha1 598788bd..., 4,801 B). Changed relative to r1: lines 18 and 21 only, now reading:

```latex
For a transformation that fixes the background, the image of the background satisfies the \(\mathcal A_{4,12}\) bracket relations because it is the background, so the bracket condition of the preceding paragraph constrains such a transformation only through configurations other than the background.
```
```latex
Those of these maps that lie outside the class are excluded from it by its form, and the recorded data that distinguish among them come from the third-order term of the kinetic action, which the paragraph on that term records as preserved by the lifted family and broken by the recorded non-lifted example.
```

The complete r2 paragraph (byte-exact with `payload_src_r2.tex`):

```latex
\paragraph{The background fixed by the symmetry class of the rank-\(4\) point.}
Keep the background with its signs \(w_k\), the realization on \(\mathcal H=L^2(\mathbb R^2,\mathrm d^2\zeta)\), the unitaries \(U_{\alpha,n}\), the density \(h_{\mathrm P}\), the flow \(\operatorname{Ad}h_{\mathrm P}^{\mathrm it}\), the form \(S_2\), the unitary \(\mathcal Y\) and the symmetry class \(X_k\mapsto R_k{}^lUX_lU^*+c_k\) of the paragraph on quadratic fluctuations of the rank-\(4\) point.
A transformation of this form fixes the background when it maps the configuration \(X_k\) to itself, its constant shifts included:
\[
R_k{}^l\,UX_lU^*+c_k=X_k\qquad(k=0,\dots,3).
\]
This is the reading that the classification of that paragraph uses.
There \(UX_lU^*\) is an affine combination of the \(X_k\), which makes \(R\) an automorphism of \(\mathcal A_{4,12}\) up to sign; for \(R\) the identity, \(UX_kU^*=X_k-c_k\), so the brackets require \(\sum_mc_{kl}{}^mc_m=0\), which gives \(c_2=c_3=0\) and leaves \(c_0\) and \(c_1\) free; and \(U\) is required to shift \(X_0\) and \(X_1\) by constants.
Since \(U_{\alpha,n}X_0U_{\alpha,n}^{-1}=X_0+\ell\alpha\) and \(U_{\alpha,n}X_1U_{\alpha,n}^{-1}=X_1-\ell n\), the elements with \(R\) the identity are, up to a unimodular constant in \(U\), the transformations with \(U=U_{\alpha,n}\) and \((c_0,c_1,c_2,c_3)=\ell(-\alpha,n,0,0)\).
They compose by adding \((\alpha,n)\) and the shifts, and they act on the fluctuations by \(\mathsf a_k\mapsto U\mathsf a_kU^*\), the shifts dropping out.
The flow is the element with \(U=h_{\mathrm P}^{\mathrm it}=(2\pi)^{-2\mathrm it}U_{2t,0}\) and \(c_0=-2\ell t\): its conjugation shifts \(X_0\) by \(2\ell t\), its constant shift cancels that, and it fixes the background exactly.
The shift of \(X_0\) by \(2\ell t\) recorded for the flow is therefore that of its conjugation part, which is the part that acts on the fluctuations, and it is consistent with the flow belonging to the class.
The kinetic action depends on the matrices only through their commutators, so the constant shifts leave it unchanged, and \(S_2\) is invariant under \(\mathsf a_k\mapsto U\mathsf a_kU^*\).
Under the stricter reading \(R_k{}^lUX_lU^*=X_k\), with all \(c_k=0\), an element with \(R\) the identity has \(U\) commuting with every \(X_k\), so \(U\) is a unimodular constant, since the \(X_k\) act irreducibly.
For the time index on \(E_2\) or \(E_3\) that reading leaves no continuous symmetry acting on the fluctuations, contrary to the classification recorded there; when all \(w_k\) are equal it leaves only the rotations generated by \(E_1\).
Under the reading above, the class is the stabilizer of the background among the transformations of the recorded form.
The shifts are fixed by \((R,U)\) through \(c_k=X_k-R_k{}^lUX_lU^*\), so the class is the set of pairs \((R,U)\) for which every \(X_k-R_k{}^lUX_lU^*\) is a multiple of the identity.
For a transformation that fixes the background, the image of the background satisfies the \(\mathcal A_{4,12}\) bracket relations because it is the background, so the bracket condition of the preceding paragraph constrains such a transformation only through configurations other than the background.
This fixes the hypothesis of the open step recorded there: a transformation \(T\) of the configurations fixes the background when \(T(X)=X\).
In this sense the background is fixed by every map \(X+\mathsf a\mapsto X+L\mathsf a\) with \(L\) real-linear on the Hermitian Hilbert--Schmidt fluctuations, including the maps \(\mathcal Y(1\otimes\mathsf V)\mathcal Y^*\) of the paragraph on quadratic fluctuations, which also leave \(S_2\) invariant.
Those of these maps that lie outside the class are excluded from it by its form, and the recorded data that distinguish among them come from the third-order term of the kinetic action, which the paragraph on that term records as preserved by the lifted family and broken by the recorded non-lifted example.
These are an exact identification of the reading used by the recorded classification, an exact description of its elements with the label matrix the identity, and exact symbolic and finite-matrix computations.
They do not prove that every transformation that preserves the action and fixes the background is of the recorded form, prove that the stated symmetry class is the full symmetry group of the action, derive the selection of \(\mathsf j_{\mathrm P}\) or elevate the symmetry input to a derivation from the matrix integral, treat the maps \(\mathcal Y(1\otimes\mathsf V)\mathcal Y^*\) beyond the statement above, an interacting action or symbols of higher degree, identify the generator of the flow with \(H_D\) of Definition~\ref{def:rhoD}, derive the dictionary assumption, and close nothing in Problem~A.
```

Labels referenced: `def:rhoD` (ch06 L133; verified by the kit label guard over 598 labels). No new label, no `\cite`, no bib change. Stale passages elsewhere: none (prior package closers saying the reading is unresolved are scoped to their own packages and remain true).

## Verification scripts

All scripts are in `proposals/203-a-rank4-fixes-background-reading/`. Outputs are saved as `*_r2-output.txt`. The r1 files are untouched.

- **`verify203_r2.py`** (sha1 86e6ca26...)
  - Checks A-H are verify203_r1 verbatim (19 OK, 7 teeth).
  - New section I is a finite su(2) stand-in for sentence 18. It is illustrative only and is not A_{4,12}.
    - **I1:** `T(X+a) = X + a^T` fixes X, and the brackets hold at T(X) = X.
    - **I2:** for 20 random g, `Y = gXg^*` satisfies the brackets, but T(Y) violates them (min residual > 1e-3).
    - **Tooth I2:** with L = identity the violation disappears. FIRED.
  - So the bracket condition constrains a background-fixing T only off the background.
- **`make203_r2.py`** (sha1 8586b381...)
  - This is the r1 generator with the r2 SRC/INS/POST pins.
  - The content pins `bracket-consequence` and `form-excludes` are replaced by `bracket-other-configs` and `outside-class-excluded`.
  - New negative pins cover the withdrawn r1 wording ("a consequence rather than an additional hypothes", "What excludes those maps from the class"). Each has a re-injection control that must fire.
  - All other guards and controls are as in r1.
  - It writes `appH-spliced-r2.tex` and `splice-r2.txt`.
- **`test_pins_r2.py`** (sha1 a64b7b9c...): an independent check of the PRE/SRC/INS/POST pins, BOM and EOL, and insert-only, with controls.
- **`cert203_r2.py`** (sha1 8c2d1f0a...): an out-of-repo compile certificate.
  - **New positive probes, each required = 1:** "image of the background satisfies the", "only through configurations other than the background", "Those of these maps that lie outside the class".
  - **Negative probes, each required = 0, with one firing control each:** "is full:", "is therefore the full symmetry group", "a consequence rather than an additional hypothes", "What excludes those maps from the class".

**Reproduction pack.** Run from the repository root.

```
python scripts/run_capped.py --timeout 300 -- python proposals/203-a-rank4-fixes-background-reading/verify203_r2.py
  expect: 21 OK, 8 'TOOTH ... FIRED', 'FAILURES: 0 []', 'VERIFY203-R2 PASS'
  invariants as r1 (A2 +ell*alpha, A3 -ell*n, A6 +2*ell*t, B2 c_0=-2*ell*t, D1 {c2:0,c3:0}) plus I1 OK, I2 OK
python scripts/run_capped.py --timeout 300 -- python proposals/203-a-rank4-fixes-background-reading/make203_r2.py
  expect: SELFTEST PASS (23 positive controls fired ...); content pins (14) incl. bracket-other-configs,
  outside-class-excluded; 'GUARD  withdrawn r1 wording absent (2); CTRL fires on each re-injected phrase';
  'payload guards: CLEAN'; 22 'CTRL-FIRED'; POST aa4428581812aa9a9b6e1890add03480397f93f7 1217165 B
python scripts/run_capped.py --timeout 120 -- python proposals/203-a-rank4-fixes-background-reading/test_pins_r2.py
  expect: 'ALL PINS VERIFIED'
python scripts/run_capped.py --timeout 590 -- python proposals/203-a-rank4-fixes-background-reading/cert203_r2.py
  expect: rc=[0, 0, 0, 0]; 'Overfull hbox: total 0, > 2.0pt 0'; 'Output written: 539 pages'; new probes 1 each;
  'is of the recorded form' 2 (one pre-existing); closer 23 (22 before); all 4 negative probes 0 with every
  control True; 'scratch removed: True'; 'CERT203-R2 PASS'
```

Pins (`splice-r2.txt`):

```
PRE   sha1 6a4d48aff7348091e7a65ffe78fa9bcea3193837  1212364 B
SRC   sha1 b15966c2a085f9bfbc28989bd248ead83424a2fe  4776 B (LF, 23 lines)
INS   sha1 598788bd0e7618b4d37b96f9bdb8679f920e68d4  4801 B  CRLF=24 (CRLF-only)
POST  sha1 aa4428581812aa9a9b6e1890add03480397f93f7  1217165 B  (PRE + 4801)
anchor PRE line 1820, POST line 1844; payload POST lines 1820-1843
CERT  539 pages, Overfull > 2pt: 0, undefined refs/cites: 0, multiply defined 0, closer count 22 -> 23
```

The r1 pins (INS 6d65302b..., POST 9b962108...) are superseded and must not be used.

## Decisions Taken

- **Review snippet adopted verbatim (findings 1 and 2).** I checked it for errors and found none. The referents in s18, s19, s21 and s23 resolve correctly, and no label, citation or number is introduced.
  - **Alternative rejected: deleting s18.** That would drop the useful statement of *where* the item-202 condition bites, namely off the background, which the affinity-lemma package consumes.
- **Old phrases become negative guards in both layers.** They are guarded at the source/INS level (generator) and at the PDF level (cert), so a regression to r1 wording cannot pass silently.
- **Section I added to verify, with no new manuscript mathematics.** It is a finite stand-in illustrating that the r2 s18 condition is non-vacuous off the background. It is labelled illustrative. It is not cited in the payload.
- **Decisions carried over unchanged from r1:**
  - reading (F);
  - insert-only;
  - a bounded Y-map sentence;
  - no literature.

## Milestone assessment

Routine. This is a reading-resolution sub-result three hops below the Problem A Missing step. It derives no critical-path step and removes no input.

## Status-label recommendation

I re-derived the critical-path set from ch17 and appH: A, B, C, D1, E, F, G-derived and N, unchanged. Problem A stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL. No label change is recommended.

## Author decision needed

None.

## Remaining open step

This is unchanged from proposal-r1. Everything in the Problem A Missing step (POST L1844-1851) remains. Ranked derivation-first:

1. **Affinity lemma.**
   - Hypotheses: T(X) = X, the full kinetic action preserved, and bracket compatibility on configurations other than X (r2 s18 records where that condition bites).
   - Route: linearize at X, use cubic/quartic invariance to force commutator compatibility, then apply the item-202 results Der = ad and Aut^0 inner.
2. **Y-map residual at L1374.** Does full-action invariance exclude every non-lifted member? The rigidity paragraphs L1701-1730 cover the continuous multiplication subgroups.
3. **Fullness.** Gated on 1.
4. **Bottom of the list:** (S) and gauge-relaxed readings, already bounded.

## Special instructions for the gatekeeper

- Confirm that the payload diff against r1 is exactly lines 18 and 21 (`diff payload_src_r1.tex payload_src_r2.tex`), and that both lines equal the review-r1 snippet byte for byte.
- Re-check that the new s18 does not imply that the Y-maps satisfy the item-202 bracket condition. It should be consistent with L1810-1811.
- Re-check that the new s21 leaves the lifted U_{α,n} members (L1636) inside the class.
- Confirm the corrected Step 2 record:
  - L1355-1356 do not discriminate;
  - L1357-1359 and L1665 do;
  - irreducibility is at L168.
- Run the cert's negative probes and their controls. The withdrawn phrases must count 0, and every control must be True.
- Must not be asserted:
  - that the affinity lemma, fullness, the selection of j_P or the dictionary assumption follow;
  - that the Y(1⊗V)Y^* maps break the full action;
  - that this closes anything in Problem A.
- Scope flag: insert-only, so 3(c) is not triggered.
