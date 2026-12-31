# Proposal 335-a-cut-level-identification-sub-lemma, round 2

## Revision note, round 3 (per finding)

This is `proposal-r3.md`, the round-3 revision of `proposal-r2.md` (66,256 B,
sha256_16 `734639666e05ab7e`), in response to `review-r2.md` (27,791 B,
sha256_16 `f3eb46510fab621b`), verdict `ACCEPT WITH REQUIRED REVISIONS |
MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0`. All five
findings F9-F13 are minor and wording-only; each review-specified correction is
applied exactly as given in the review's "Corrected snippet". **No new physics,
no new assumption, no new claim, and no status, priority or completion-
classification change** enters. Spacetime and the metric remain emergent; no
structural change is proposed and none of the `REJECT`-on-non-emergence
condition arises. The title line retains the r2 wording because everything
outside the five corrections and this note is kept byte-identical to r2; this
note fixes the round.

**Two scope disclosures, both of the same defects F9 and F12 identify.**
(i) F9's negative sign is documented in two places in each r2 file, not one:
at proposal L816 (the review's cited location) and at proposal L133 (the
round-2 revision note's description of the same B5 tooth), and likewise in
`verify_335_r2.py` at the B5 docstring L565 (the review's cited location) and
at the module docstring L53 (the same tooth's summary line). Both copies of
each carry the identical documented sign error the review identifies, so both
are corrected; correcting one and not the other would leave the r3 files
internally contradictory about the same residual. (ii) The review's F12
location lists `proposal-r2.md` L684-687 **and** L309-310; L309-310 carries
the same blanket dispatchability statement in the local "(1)-(3)" numbering,
so it is split with the same substance as the L684 correction. Both
disclosures are wording-only; neither adds a claim.

**The r3 pack.** `verify_335_r3.py` (42,698 B, sha256_16 `903ce5e8f6c2f299`) is a byte-copy
of `verify_335_r2.py` with the F9 docstring sign fix only: its internal header,
usage lines and report label still read `verify_335_r2`, because the task
specification is that the file differ from r2 in the F9 docstring fix alone.
All 61 checks pass and the selftest fires all 62 controls; the captures
`output_verify_335_r3.txt` and `output_selftest_335_r3.txt` are deterministic
(byte-identical on re-run) and carry the same bytes as the r2 captures, since
the only script change is docstring text that is never printed (verified with
`cmp`). Built by `gen_335_r3.py` in this folder (deterministic; rerun with
`python -I gen_335_r3.py`).

Format per finding: **what changed -> why**.

- **F9 (sign slip; the B5 differing-density residual).** The pack defines
  `res = expand(lift - prep) - (dCl - dCp)` with `prep` built from `W'`, so
  the residual is `+{W-W',C_0}`, not the negative. Independently re-derived
  with sympy this round (n=3, the pack's own symbol helpers): entry `[0,1]`
  of `res` matches `+{W-W',C_0}` term for term
  (`C00*W01/2 + C00*W10/2 - C00*Wp01/2 - C00*Wp10/2 + ...`) and
  `res + {W-W',C_0}` is nonzero. Applied: proposal L816 `(residual
  `-{W-W',C_0}`, nonzero)` -> `(residual `+{W-W',C_0}`, nonzero)`, the
  review's exact wording; likewise proposal L133 and `verify_335_r3.py` L565
  (B5 docstring) and L53 (module docstring). The 333 ledger record already
  spells it positively (`ledger.md` L10460-10461: "differing densities leave
  the residual {W1-W2, C0}, generically nonzero"), which the r3 text now
  matches. No code, check or control changes; the residual is nonzero either
  way and the B5 control fires as before. The B4 tooth `-{W,C_0}` is correct
  as documented (re-verified this round) and is untouched.
- **F10 (stale D1-D5 statement).** Proposal L932: `**D1-D5 (r1) stand
  unchanged.**` is replaced by the review's exact qualified wording:
  `**D1-D5 (r1) stand, with two supersessions:** D2 and D5 hold as stated;
  D1's "positive content (C2, C7)" is superseded by F1/F3 (C2 is conditional,
  C7 is not new data) and D4's "requires only a gauge-fixing assumption" by F2
  (the corpus supplies the gauge as an input, so component 2 needs no new
  assumption).` The following sentence ("In particular D2 (scope to the `Xi`
  clause only) is not relaxed, and D5 (no label, scope or completion change)
  holds.") is kept verbatim: it elaborates D2 and D5, which the replacement
  states hold as stated, so no contradiction arises. **Why:** a stale D4
  could propagate into the by-slug ledger record.
- **F11 (C4b missing the constant-`theta_0` qualifier).** Proposal L734, claim
  row C4b: `**Established** as an asymmetry` -> `**Established** as an
  asymmetry (the orbit-invariant half for constant `theta_0`, as C4)`, the
  review's exact text. **Why:** the orbit-invariance record at `appH`
  L3653-3655 holds for constant `theta_0` (`appH` L2241), as row C4 and the F4
  qualifier already record; the new row now carries the same qualifier.
- **F12 (dispatchability statement conflict).** Proposal L684: `None of items
  1-3 is dispatchable within-core at the present HEAD;` is replaced by the
  review's exact wording: `Items 1-2 are gated on the author-held route-(a)
  supply and are not dispatchable within-core; item 3 requires no such supply
  but is bounded by the four recorded defects and was ranked by the review as
  the most promising within-core relaxation;`. The second cited location,
  L309-310 (`None of (1)-(3) is dispatchable at the present HEAD.`), is split
  with the same substance adapted to the local numbering: `Items (1)-(2) are
  gated on the author-held route-(a) supply and are not dispatchable
  within-core; item (3) requires no such supply but is bounded by the four
  recorded defects and was ranked by the review as the most promising
  within-core relaxation.` **Why:** the blanket statement conflicts with
  `review-r1.md`, which calls the `S_h`-representative clause "the most
  promising *within-core* item this review surfaces"; that ranking is the
  review's, cited here, not originated by this package.
- **F13 (scoped-sweep enumeration incomplete).** After `and L5094, an
  **input**.` (r2 L536; the review cites the L532-538 paragraph), the
  review's exact clause is added: `The single `ch03-matrix-action.tex`
  occurrence (L912, "prepared here") is prose, not a state record.` The
  anchor is re-verified live: `chapters/ch03-matrix-action.tex` L912 reads
  "(This is the algebra of Chapter~10, prepared here.)" -- the file's only
  `prepared` occurrence, and prose. **Why:** the per-file counts (18 `appH` +
  1 `ch03`) were given but the enumeration listed only the `appH` records.

**Package:** 335, round 2 (r2). Target: Avenue 1 of the chain-4 head edge
`A.route-b.lifted-versus-prepared-state-identification` -- the cut-level
identification sub-lemma, the **`Xi` clause** of the third 327 hypothesis
(shared cut). Base HEAD `cd4bc37`, branch `local/gpu`. No ordinal consumed; no
manuscript edit; no payload; no splice; no compile certificate; no build.

**Responds to:** `review-r1.md` (42,463 B, sha256_16 `e62b5b4ab4ff8966`),
verdict `ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none |
PROGRESS: first | OPEN: 0/3`. Findings F1-F8, the four smallest specific
corrections (items 1-4, whose wording is applied verbatim below), and the
recommended branch clarification are all addressed. No blocking findings were
returned.

**Scope of this round.** Every correction is a re-labelling, a re-scoping, or a
citation of material already in the corpus or in an accepted prior package.
**No new physics and no new assumption enters.** Spacetime and the metric remain
emergent; no structural change is proposed and none of the `REJECT`-on-non-
emergence condition arises.

**r1 files are byte-intact.** `proposal-r1.md`, `verify_335_r1.py`,
`output_verify_335_r1.txt`, `output_selftest_335_r1.txt` and `review-r1.md`
were not modified in this round; their hashes are listed in the Verification
scripts section.

---

## Revision note, round 2 (per finding)

Format: **finding -> what changed -> why**. "Pin" means a new entry in
`verify_335_r2.py`.

**F1 (major, C2 over-classified).** C2 is re-classified **Established ->
conditional**. The r1 Result paragraph (r1 L30-41) is replaced by the review's
corrected wording verbatim (correction 1 below). Section 2 now states that the
corpus names **no** generator for the lifted cut: the `Xi` of `appH` L2902
belongs to the constant-block **slice** analysis for modes with `b_2 = 0`, where
the cut is `1_R(J)` and `O_epsilon = exp(epsilon Xi)`; the lift section says
only that the lifted state's first-order change splits "as at the constant
block" (`appH` L3600-3602), which is an appeal to analogy, not a construction.
The dependency is stated explicitly: the cut-change term is algebra data
**given** a cut-dressing generator for the lift, supplied by the corpus only by
analogy and by 327 only within the model `P_e = M_e O_e` (rows 6-7, with the
missing upgrade named at 327 `proposal-r4.md` L898-900). **Why:** the r1 label
was corpus-grade on an object the corpus does not name in this setting.
**New pins:** A23 (the analogy sentence), A28 (absence of `Xi`, `O_epsilon` and
`alpha_epsilon` in `appH` L3540-3740; the slice range L2895-2935 carries 13, 9
and 3 occurrences, so the search is not vacuous), C7, C8, C9 (327 rows 6-7 and
the named missing upgrade).

**F2 (major, the gauge-fixing claim).** The claim "a gauge-fixing assumption the
corpus does not supply" is **wrong and is retracted**. The corpus does supply a
gauge-fixing that fixes an orbit representative: the `S_h`-minimiser, recorded
as "the gauge in which the Faddeev--Popov operator is symmetric" (`appH` L2445),
unique at first order for square-integrable `A` and `partial G` (L2266),
dependent on `A` only through `F` and unchanged under `A mapsto A + partial
lambda` (L2278), equivariant so that the cut goes to its `Ad_U` image (L2292),
with the lifted cut `1_{sigma^{-1}(R)}(J^Y)` being the joint projection of the
dressing of the **selected** tuple (L2289). All four recorded defects are
carried: input not derived from the matrix theory (L2295-2296); depends on `h`
(L2279); fails for the Lorentzian form (L2280); gauge copies away from the
first-order minimiser not treated (L2446). And the corpus's own answer, inside
the very paragraph r1 quoted for L3642-3643: the selection inputs buy
"canonicity ... and not constructibility" (L3659-3661). **Consequence, applied:**
the two obstruction components are **re-ranked**. Component 2 is no longer an
independent structural obstacle needing a new assumption; it reduces to (i) a
spelling gap in the 327 hypotheses and (ii) the primary absence. Sections 4, 5,
6 and the claim table are updated accordingly; the "what would remove the
obstruction" list drops "a gauge-fixing". **New pins:** A11-A22 (all twelve
`appH` records the correction cites), A8 retained.

**F3 (major, C7 presented as new).** C7 is no longer presented as new data. It
now cites the accepted 327 fork analysis (`proposal-r1.md` L203-204, "Natural if
both are states on the same lifted cut algebra; unproved as a theorem") and
(H1) itself (row 13, L381, "on the lifted cut algebra"), and states the delta:
what is new is (i) the structural **reason** (the cut-change term is built from
`C_0` and `Xi` alone) and (ii) the orbit-representative clause, which neither
327 record states. C3 is marked as **carried from 333**
(`proposal-r2.md` L192-197), and the "Distinctness from 333/334" section is
rewritten to separate what is carried from what is new. **New pins:** C1, C2,
C3, C20.

**Headline item (review disposition item 4).** The 327 spelling gap is now a
**named forward item, headlined** rather than buried inside the obstruction
section. It appears as its own Result subsection and as claim C9, carrying the
review's wording verbatim (correction 4 below). The gatekeeper's framing is kept
**exactly**: an incompleteness in the hypothesis spelling, **not** a prior-claim
error; no M3 trigger fires; (H3) is an input hypothesis; the DRAFT was never
integrated; no integrated sentence is contradicted. **New pins:** C16/C17 (the
definite article "lifted cut algebra" occurs 4 and 7 times in the two 327
records), C18/C19 (the word "representative" occurs **zero** times in both),
C14 (the DRAFT's own scope disclaimer), C5/C6 (the DRAFT sentences), A31 (the
phrase occurs nowhere in `chapters/**/*.tex`, so the DRAFT was never integrated).

**F4 (minor, B2 weaker than the corpus sentence).** C4 and the B2 docstring now
record that `theta_0` is **constant** (equivalently divergence-free) in the
Darboux class -- fixed at `appH` L2241, "this fixes `theta_0`" -- and that B2
tests **only the Hessian-contraction half** of `div(theta_0 partial lambda)`.
B2 is extended in scope by a new check **B6**, which verifies the **full**
divergence: zero for constant antisymmetric `theta_0`; for an `x`-dependent
antisymmetric `theta_0` the Hessian half still vanishes but the first term is a
nonzero polynomial. This matches the gatekeeper's T9a/T9b/T9c; B6 tests the
scalar contraction `div`, the object the corpus writes, whereas T9b reported the
components. **New pins:** A24 (L2241), A25 (L3654-3655, where the corpus names
the Hessian half **only**).

**F5 (minor, an exhaustiveness claim whose anchors do not carry it).** The
"only prepared-state constructions" enumeration is restated as a **scoped sweep
result with corrected anchors**. A sweep of `prepared` across
`chapters/**/*.tex` at this HEAD finds **19 occurrences over 30 files** (18 in
`appH`, 1 in `ch03-matrix-action.tex`). `L6853` and `L7113` -- two of r1's four
anchors -- are **scope closers** ("These statements are for the Poisson
limit, ..."), not constructions. The actual records are `L6800, L6802, L6831,
L6843, L6847, L7094, L7100, L7118, L7143`. Two further records r1 omitted are
now noted: `L5012-5013` is a **non-coverage** record belonging to Problem E, and
`L5094` is an **input**. Neither is a Darboux-lift construction, so the
substantive conclusion is unaffected. **New pins:** A29 (the sweep totals), A30
(the two closers carry no `prepared`; the nine records do).

**F6 (minor, a quotation not verbatim).** The `appH` L2913 quotation is restored
verbatim, **including `1_R(J)`**: "the sum of the change of the state with the
cut `1_R(J)` held fixed and the change of the cut with the state held fixed".
The A6 needle is extended to carry `1_R(J)` so the pack can detect the drift.

**F7 (minor, B4 near-tautological and half the object).** B4 is **extended, not
dropped**. It now **derives** the full 327 model cut-side factor from
`P_e = M_e O_e` with `M_e = I + eps W` (`W` symmetric) and `O_e = I + eps Xi`
(`Xi` antisymmetric): the `eps`-coefficient of `P_e^T C_e P_e` is
`dC + [C_0,Xi] + {W,C_0}`, matching 327 row 7 (L375) and DRAFT L555, and
independently re-derived by the gatekeeper at T8. A new check **B5** carries the
model-level cancellation with teeth for a **differing density** (residual
`+{W-W',C_0}`) and a **differing generator** (residual `[C_0,Xi-Xi']`); r1's B4
tooth (a differing `Xi`) is preserved inside B5 as corrupt mode 2. r1's B4
verification of `(A+C)-(B+C)=A-B` with the same `cut` variable is replaced.
Proposal r1 L56-58 is corrected to say the cancellation holds **within the 327
model**. **New pins:** C13 (DRAFT L555), C7, C8.

**F8 (minor, C4's `W` half restates established content without citing it).**
C4 now cites 327 rows 10-11 (L378-379) for the `W` half: `W` is
one-particle-space data of the lifted algebra, determined by the background
curvature alone; and the density term is state-independent, shared, and cancels
**conditional on both states living on the same lifted cut algebra** (a
well-definedness precondition, not an extra hypothesis). The genuinely new
content is labelled as such: the **asymmetry** -- `Xi` representative-dependent,
`W` orbit-invariant -- which neither 331, 332, 333 nor 334 states.
**New pins:** C10, C11, C12, A26 (`div(theta_0 b) = (1/2) theta_0 F`), A27 (the
induced density).

**Recommended clarification (not a finding).** One sentence now relates the
branch labels: reading **(S)** selects the graph-restriction density branch
**(D-1)** of 331, under which `W = 0` and the (H3) density clause is **vacuous
at first order**, while the complementary relabelling-Jacobian branch **(D-2)**
carries `W = +/- (1/4) theta_0 F` gated on N3. r1's "(S)/(D-1) branch" spelling
matches its source (333 `proposal-r2.md` L188-189) verbatim; the ledger spells
the complementary branch "(D-2)". This is a pre-existing repository spelling
variance, noted and not propagated (review Task 2(c)). **New pins:** C21, C22,
C23.

**r1 re-run, recorded as required.** Before building the r2 pack I re-ran
`verify_335_r1.py` in both modes under hard timeouts (`timeout 300` /
`timeout 420`, `python -I`): main exit 0 with
`--- verify_335_r1: 14 checks, 0 failures ---`; selftest exit 0 with
`--- selftest summary: 14 perturbations, 14 fired; 0 dead ---` then
`--- baseline after selftest: 14 checks, 0 failures ---`. Both re-runs are
`cmp`-**byte-identical** to `output_verify_335_r1.txt` and
`output_selftest_335_r1.txt`. I re-ran them a second time after the A31 control
fix below; identical again. **I did this, and I record that I did it.**

**One pack-hygiene fix, disclosed.** The first r2 selftest run reported
`62 perturbations, 61 fired; 1 dead`: `check_A31`'s corrupt branch had inverted
the assertion instead of changing the swept word, so the control passed rather
than firing. Fixed so that `corrupt` changes only the input (the phrase swept),
per the r1 convention that corrupt changes the input and not the logic; the
control now fires (`62 perturbations, 62 fired; 0 dead`). This is a control
mechanics fix, not a change to any measurement, and it is disclosed because the
dispatch requires every guarded check to carry a firing control.

---

## Result

Avenue 1 -- establish, as a lemma or a precise obstruction, that the prepared
state in the Darboux class shares the lifted cut dressing -- **does not land as
a positive derivation on the current corpus.** The outcome is a **precise
obstruction**, explicitly **not a no-go theorem**. The gatekeeper's r1 verdict
confirms this and records `OPEN: 0/3`.

**Named forward item (new in r2, headlined per review disposition item 4): the
327 lifted-cut-algebra spelling gap.** Verbatim from the review:

> 327 row 13, the DRAFT at L547 and L551-552, and row 15 all use 'the lifted
> cut algebra' / 'the same cut dressing' in the singular, while `appH` L3642-3643,
> L2289 and L2292 record that the cut depends on the orbit representative. Any
> future integration of the 327 DRAFT must add a representative (or gauge)
> clause fixing which orbit point 'the lifted cut algebra' denotes, for both
> states.

The framing is the gatekeeper's and is kept exactly: this is an **incompleteness
in the hypothesis spelling**, **not** a prior-claim error. Row 15 classifies
(H3) as "**input** (hypothesis)" and row 13 classifies (H1) as "**unresolved**",
so no derived content is asserted that the orbit-dependence could falsify; the
DRAFT is explicitly conditional and already records that it "does not construct
that state, does not identify the two states, and does not close sub-problem~1
or anything in Problem~A" (L574-576); and the DRAFT was **never integrated** --
the phrase "lifted cut algebra" occurs **zero** times across
`chapters/**/*.tex` (pin A31), so no integrated sentence is contradicted. **No
M3 trigger fires.** This package does not edit the 327 record; the clause is a
forward item for whoever integrates it.

**Headline (C1, unchanged in substance; component 2 re-ranked in r2).** The `Xi`
clause of the shared-cut hypothesis (H3) -- that the prepared state `omega_prep`
carries the same cut dressing `Xi` as the lifted state `omega_lift` -- is **not
derivable** from the matrix theory and corpus records at the current HEAD. The
blocking component is a **corpus absence**: the corpus does not construct the
prepared state in the Darboux lift class (`appH` L3602-3604, and the two closers
L3627-3628, L3695-3696). The secondary component is **re-scoped in r2** (F2):
it is not an independent structural obstacle needing a new gauge-fixing
assumption -- the corpus supplies one as an **input** -- but the spelling gap
above plus the primary absence. No class bounds the existence of `omega_prep` or
of the shared-cut property, so this is **not** a no-go; the claim is that the
integrated corpus does not supply the `Xi` clause and that its gate is a supply
gap plus a hypothesis-spelling gap.

**Conditional structural content (C2, C3, C7; re-classified in r2 per F1/F3).**
Verbatim from the review, correction 1:

> The cut dressing is a property of the algebra construction, not of the state's
> dynamics: in the constant-block state/cut split (`appH` L2909-2913) the
> cut-change term `[C_0,Xi]` is built from `C_0` (`appH` L3096) and `Xi` alone.
> In the Darboux-lift section the corpus records the cut
> `1_{sigma^{-1}(R)}(J^Y)` (`appH` L3577) and states that the lifted state's
> first-order change splits 'as at the constant block' (`appH` L3600-3602); it
> does not name a generator for the lifted cut, and `Xi` occurs nowhere in `appH`
> L3540-3740. The identification of the lifted cut's relabelling with the
> constant-block `Xi` of `appH` L2902 is therefore an appeal to that analogy,
> and the cut-side factor `[C_0,Xi]` (with `+{W,C_0}` in the 327 model) is
> model-conditional in the sense of 327 rows 6-7, not an established corpus
> object.

Verbatim from the review, correction 3 (C7):

> the well-definedness framing is already recorded in the accepted 327 fork
> analysis ('Natural if both are states on the same lifted cut algebra',
> `proposal-r1.md` L203-204) and inside (H1) itself (row 13, 'on the lifted cut
> algebra'); the new content here is the structural reason and the
> orbit-representative clause, which neither 327 record states.

**Orbit-representative freedom and the `Xi`/`W` asymmetry (C4, C5; corrected in
r2 per F2/F4/F8).** Verbatim from the review, correction 2:

> Even if `omega_prep` were constructed, the `Xi` clause would require the
> lifted and prepared cuts to be taken at the same gauge-orbit representative
> (`appH` L3642-3643, L2289, L2292). The corpus does supply a selection fixing
> such a representative -- the `S_h`-minimiser, recorded as 'the gauge in which
> the Faddeev--Popov operator is symmetric' (`appH` L2445), unique at first
> order for square-integrable `A` and `partial G` (L2266) and dependent on `A`
> only through `F` (L2278) -- but records it as an input not derived from the
> matrix theory (L2295-2296), as depending on `h` (L2279), as failing for the
> Lorentzian form (L2280), as not treating gauge copies away from the
> first-order minimiser (L2446), and as buying 'canonicity ... and not
> constructibility' (L3659-3661). What is missing is therefore not a
> gauge-fixing but any record connecting the prepared state to the selected
> representative; that is subsumed by the primary corpus absence.

(ASCII rendering note: the review's em-dashes are rendered as `--`; no backslash
command appears anywhere in this proposal.)

The first-order Jacobian density of the relabelling is orbit-invariant,
`div(theta_0 partial lambda) = 0`, **for constant `theta_0`** -- which is the
Darboux-class situation, `theta_0` being fixed at `appH` L2241. r1's check B2
tested only the Hessian-contraction half; r2 records the constancy hypothesis
(F4) and adds check B6 for the full divergence. The `W` half of this is
**already established** by 327 rows 10-11 (L378-379), cited per F8. What is
**new** here, and what neither 331, 332, 333 nor 334 states, is the **asymmetry**:
the `Xi` clause is representative-dependent while the `W` clause is
orbit-invariant, so the two clauses of (H3) are distinct objects in the
strongest sense.

**What is derivable and feeds the missing step (C3, corrected in r2).** The
cut-change part `[C_0, Xi]` is computable from the lifted one-particle data
(checks B1, B3, B7 for the split; B4 for the full model factor). So **if** the
prepared state shares `Xi`, `C_0` **and** `W` (the (H2) and (H3) clauses), the
cut-side factors cancel **within the 327 model** -- the cancellation is a
statement about the model `P_e = M_e O_e`, not a corpus-grade identity (F7
correction to r1 L56-58) -- and the named missing step `dC^prep/deps|_0` (327
row 17, L385, "unresolved -- the named missing step; not computed") reduces to
the state-change part. The `Xi` clause is the remaining obstruction to using
that cancellation.

**Ceiling (C8, unchanged).** Even a full derivation here would **not** close
Problem A: "Neither sub-problem is part of the statement of Assumption
`ass:dictionary`, and the two do not meet the item by themselves" (`appH`
L3719-3721).

**What would remove the obstruction (re-ranked in r2).** (1) A construction of
the prepared state on the lifted cut algebra, or a proof that the background
dynamics prepares such a state -- gated on the matrix-to-continuum supply
(route (a)), author-held and not dispatchable within-core. (2) A corpus or
derived statement of the restricted lifted covariance **with** the density
factor, replacing `P_e = M_e O_e` (named at 327 `proposal-r4.md` L898-900):
this would take C2/C3 from model-conditional to corpus-grade and directly
answers F1. (3) The representative clause: stating in (H1)/(H3) which orbit
point "the lifted cut algebra" denotes, and examining whether the `S_h`-selected
tuple's cut algebra is the one the background dynamics would prepare -- bounded
by the four recorded defects at `appH` L2279, L2280, L2295-2296, L2446. r1's
item "a gauge-fixing" is **removed**: the corpus supplies one as an input, and
what is missing is a record connecting `omega_prep` to the selected
representative, which is subsumed by (1). Items (1)-(2) are gated on the
author-held route-(a) supply and are not dispatchable within-core; item (3)
requires no such supply but is bounded by the four recorded defects and was
ranked by the review as the most promising within-core relaxation.

**One scoped status sentence (unchanged from r1).** Avenue 1 is discharged as a
bounded corpus-absence-plus-hypothesis-spelling obstruction: the `Xi` clause of
the shared-cut hypothesis remains gated on a construction of the prepared state
on the lifted cut algebra (or a proof the background dynamics prepares such a
state); Problem A remains `OPEN / CRITICAL PATH for the matrix-derived label /
PROGRAMME CONDITIONAL`, and no label, scope or completion claim changes.

---

## Target and status

**Problem.** Problem A (`sec:status-A`), label `ass:dictionary`. Avenue 1 of the
chain-4 head edge `A.route-b.lifted-versus-prepared-state-identification`, the
route-(b) sub-problem.

**Current status (re-read live from the problem-ledger appendix, `appH` L16-17):**
"Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion:
PROGRAMME CONDITIONAL." Corroborated by the 325/326 closers (`appH` L3627-3628,
L3695-3696). Unchanged by this package. The review confirms the labels and
reports `OPEN: 0/3`.

**Original target of Avenue 1** (`proposals/333-a-prepared-state-first-order-derivative/proposal-r2.md`
L305-313, verified verbatim by the review this round): "**Cut-level
identification sub-lemma** (most near-term positive data). Establish -- as a
lemma or a precise obstruction -- that the prepared state in the Darboux class
shares the lifted cut dressing (the 'shared cut' hypothesis above). ...
*Success:* a cut-matching lemma, or a named obstruction to it. *(This discharges
the `Xi` clause of the shared-cut hypothesis; the density clause remains
conditional on the reading question per 331/332.)*" The package satisfies the
second disjunct of the success criterion (a named obstruction); the review says
so explicitly ("This is a genuine discharge of avenue 1's second disjunct").

**Scope (fixed by the 333 record, the 334 gatekeeper review and the 335 r1
review; NOT relaxed here).** This avenue addresses the **`Xi` clause** of the
third 327 hypothesis only. The hypothesis as accepted reads "same cut dressing
`Xi` **and** same relabelling Jacobian density `W`" (327 `proposal-r4.md` row
15, L383: "**input** (hypothesis); corpus support for state-independence at rows
10-11"). The density `W` clause is conditional on the reading question, gated
within-core with undischarge protocol-3(a) scan debt. **A cut-matching lemma on
`Xi` alone would NOT fully discharge (H3); this package makes no claim of
discharging the density clause, and does not.**

**Branch clarification (new in r2, one sentence, labels already on the record).**
Reading **(S)** selects the graph-restriction density branch **(D-1)** of 331,
under which `W = 0` and the (H3) density clause is vacuous at first order, while
the complementary relabelling-Jacobian branch **(D-2)** carries `W = +/- (1/4)
theta_0 F` gated on N3 (333 ledger record, content-pinned as C22/C23; r1's
"(S)/(D-1)" spelling matches 333 `proposal-r2.md` L188-189 verbatim, pin C21).
No new mathematics; this only relates labels the record already carries.

**Dependencies.** Avenue 1 is upstream-gated on the same supply as 333's named
missing step `dC^prep/deps|_0` (327 row 17, L385) and 334's (H1)/(H2). Per the
dependency loop recorded by 333 and re-corroborated by 334, the route-(b) chain
depends on `omega_prep`, which depends on the matrix-to-continuum supply (route
(a)), the gating upstream problem, author-held and not dispatchable within-core.
The four (H1) relaxation routes (327 `proposal-r1.md` L191-197) all converge on
that supply; this package does not re-run them.

**Classification.** **PROGRAMME-CONDITIONAL / diagnostic. Not DERIVED.** This
package derives no step and closes nothing; it localises the `Xi`-clause gate,
supplies the structural analysis that distinguishes it from a bare
corpus-absence restatement, and surfaces one record-level forward item (the
327 spelling gap). The review's classification of the package agrees verbatim.

---

## Source reading

**Digest + targeted reads.** No full scan of every `chapters/**/*.tex` file was
performed; this round changes no definition, assumption, scope statement or
status passage and ships no manuscript edit, so targeted reads are the
appropriate protocol. Read in full or in the cited ranges **this round (r2)**:

- `proposals/335-.../review-r1.md` in full (42,463 B): findings F1-F8, the four
  smallest specific corrections, the milestone assessment, the routing
  recommendation, the ranked relaxations, and Task 2 (the prior-claim question).
- `proposals/335-.../proposal-r1.md` in full (the r2 revision base),
  `verify_335_r1.py` in full, and both r1 captures.
- `chapters/appH-microscopic-proofs.tex` (pinned, sha256_16 `360180a3619eddab`,
  1,820,239 bytes, 10,981 CRLF lines, 0 bare LF -- re-derived from live bytes by
  pin A1): **newly read this round** L2240-2300 (the selection paragraph: L2241
  `theta_0` fixed, L2266 uniqueness, L2278-2280 the `h`-dependence and the
  Lorentzian failure, L2289 the joint projections, L2292 the `Ad_U` equivariance,
  L2295-2296 the input status), L2440-2446 (L2445 the Faddeev--Popov gauge,
  L2446 the untreated gauge copies), L3653-3661 (the Jacobian density and the
  "canonicity ... not constructibility" sentence), L3675-3687 (the `div V = 0`
  idiom, which uses the same Hessian-only justification), L5010-5013 (the
  Problem E non-coverage record), L5092-5095 (the `ass:EE` input), and a
  mechanical sweep of `prepared` over all 30 `chapters/**/*.tex` files. Carried
  from r1 and re-pinned: L16-17, L2593, L2902, L2909-2913, L3096, L3577,
  L3596-3604, L3627-3628, L3642-3645, L3695-3696, L3719-3721, L3734-3735,
  L4487-4489.
- `chapters/ch17-agenda.tex` L686-760 (the critical-path enumerate at L720-752
  contains exactly 8 items: A L721, B L724, C L728, D1 L732, E L738, F L740,
  G-derived L743, N L747; H/I/J optional at L705).
- `MILESTONE.md` in full (52 lines), for the milestone assessment and in
  particular trigger 3 (L17-18) and the routine item "restatements with sharper
  scope" (L24-25).
- `proposals/327-.../proposal-r1.md` L200-206 (the (H3) fork analysis at
  L203-204) and `proposal-r4.md` L372-386 (rows 4-18), L470, L545-578 (the
  DRAFT), L896-902 (the missing upgrade).
- `proposals/333-.../proposal-r2.md` L180-198 (the three hypotheses, the
  (S)/(D-1) spelling, the left-hand-side computability).
- `reports/ledger.md` L10441-10475 (the 333 record; the (S)/(D-2) branch text).
  Content needles are used, not line numbers, so these pins are line-shift
  robust.
- `reports/graph/frontier.yaml` (consulted via the review's citations; not
  edited).

`reports/sme-scout-20261229-1113.md`: existence confirmed by the review
(29,709 B); its contents were not read this round and are **not independently
verified**. No citation check was needed: this package ships no BibTeX entry and
cites no external literature.

Digest status: `python scripts/make_digest.py --check` prints `DIGEST CURRENT`.
Per the standing note that `--check` is vacuous on this permanently-dirty tree,
every anchor and pin above was re-derived from live bytes (pin A1 and the grep
sweeps this round) rather than taken from the digest. No file was unreadable.

---

## Research and reasoning

### 1. The target and the gate structure

The 327 reduction (a conditional sub-lemma) reduces the first-order
identification `omega_lift = omega_prep` to covariance matching,
`dC^state_lift/deps|_0 = dC^state_prep/deps|_0`, conditional on three hypotheses:

- **(H1) quasi-free/differentiable:** `omega_prep` is quasi-free and its
  covariance is differentiable in `epsilon` near 0, **on the lifted cut algebra**
  (327 row 13, L381). Bounded as a corpus absence by 333; classified "unresolved
  -- the corpus absence; the gating hypothesis".
- **(H2) shared zeroth order:** the two states share the same covariance `C_0`
  at `epsilon = 0` (327 row 14). An input the corpus never derives; bounded by
  334.
- **(H3) shared cut:** the two states carry the same cut dressing `Xi` **and**
  the same relabelling Jacobian density `W` (327 row 15). **This package attacks
  the `Xi` clause of (H3); the `W` clause stays conditional on the reading
  question per 331/332 and the branch clarification above.**

Both (H1) and (H3) are spelled with the definite article ("the lifted cut
algebra", "the same cut dressing"), which presupposes a single object. Section 7
records why that presupposition needs a clause it does not have.

### 2. The state/cut split and the cut-change part (corrected per F1)

The corpus record (`appH` L2909-2913): for every quasi-free state `omega_eps` on
`Pi` whose covariances `C_eps` are differentiable in `eps`, the state
`omega_eps o alpha_eps` on `A^J_R` has covariances `O_eps^T C_eps O_eps`
restricted to `R`, whose first-order change is the restriction of

```
dC_eps/deps|_{eps=0} + [C_0, Xi].
```

`appH` L2913 states the decomposition verbatim (F6 restoration): "the sum of the
change of the state with the cut `1_R(J)` held fixed and the change of the cut
with the state held fixed, the decomposition taken in item~(vi) of the third
preceding paragraph."

Three algebraic facts, all verified in the r2 pack:

- **General split, no symmetry imposed (B7).** For `O = I + eps Xi` with `Xi`
  general and `C = C_0 + eps dC` with `C_0, dC` general, the `eps`-coefficient of
  `O^T C O` is `dC + Xi^T C_0 + C_0 Xi`.
- **Collapse (B7, B1).** That collapses to `dC + [C_0, Xi]` exactly when
  `Xi^T + Xi = 0`, the residual being `(Xi^T + Xi) C_0`. This isolates where the
  antisymmetry of `Xi` enters; r1's B1 presupposed it by antisymmetrising `Xi` at
  construction.
- **The full model factor (B4).** With `P_e = M_e O_e`, `M_e = I + eps W`
  (`W` symmetric, the induced density) and `O_e = I + eps Xi` (`Xi` antisymmetric),
  the `eps`-coefficient of `P_e^T C_e P_e` is `dC + [C_0,Xi] + {W,C_0}`. This is
  327 row 7 (L375) and DRAFT L555, derived here rather than assumed; dropping
  the density factor leaves the residual `-{W,C_0}` (the B4 control).

**The F1 correction, stated as a dependency.** The cut-change term is algebra
data **given** a cut-dressing generator for the lift. The corpus supplies such a
generator only (i) **by analogy**: the lift section says the lifted state's
first-order change splits "as at the constant block, for covariances
differentiable in `epsilon`" (`appH` L3600-3602, pin A23), and the `Xi` of
`appH` L2902 belongs to the constant-block **slice** analysis for modes with
`b_2 = 0`, where the cut is `1_R(J)` and `O_epsilon = exp(epsilon Xi)`; and
(ii) **within the 327 model** `P_e = M_e O_e` (rows 6-7: row 6 records that "the
corpus does not write the density factor into the restricted covariance"; row 7
classifies the factor as "established within the model, for symmetric `W`").
Pin A28 measures the absence: `Xi`, `O_epsilon` and `alpha_epsilon` occur
**zero** times in `appH` L3540-3740, while the slice range L2895-2935 carries 13,
9 and 3 occurrences. 327 `proposal-r4.md` L898-900 names the missing upgrade: "a
corpus or derived statement of the restricted lifted covariance **with** the
density factor, replacing `P_e = M_e O_e`" (pin C9). The algebra is sound; the
label "Established corpus object" was not.

The left-hand side `dC^state_lift/deps|_0` is likewise computable from the
matrix theory via the kernel-change record `delta Q = -Q_x delta P Q_x`
(`appH` L2593), the resolvent law and the state/cut split -- but that is **333's
result**, carried here (333 `proposal-r2.md` L192-197, pin C20), not new.

### 3. The attempted positive derivation, and where it fails

**Attempt.** The corpus's own bridge is the constant-block reduction: at
`epsilon = 0` the lift reduces to the constant block and "the state prepared by
the half-space is the vacuum of the free fields of `G` on `Pi`"
(`appH` L4487-4489, pin A4). The natural positive argument: the prepared state
is prepared by the background dynamics on the lifted algebra; the lifted cut is
`1_{sigma^{-1}(R)}(J^Y)` (`appH` L3577), the constant-block cut relabelled by
the symbol of the Darboux tuple; `Xi` generates that relabelling; therefore any
state on the lifted cut algebra -- including the prepared state -- has cut
dressing `Xi`, and the prepared cut-change `[C_0, Xi]` equals the lifted
cut-change.

**Where it fails, first at the well-definedness precondition.** The argument
requires the prepared state to *be* a state on the lifted cut algebra. The corpus
does not construct the prepared state: "The identification of this state with
the state prepared by the background dynamics is not constructed here"
(`appH` L3602-3604, pin A2), and both closers record the same absence
(L3627-3628, L3695-3696, pin A3, count 2).

**The scoped sweep (F5 correction).** A sweep of `prepared` across
`chapters/**/*.tex` at this HEAD finds **19 occurrences over 30 files** (18 in
`appH`, 1 in `ch03-matrix-action.tex`; pin A29). Of these: the Darboux-lift
absence records L3603, L3627, L3695; the constant-block half-space records L4488
and L4964; the Poisson-chart records L6800, L6802, L6831, L6843, L6847, L7094,
L7100, L7118, L7143; L5012-5013, a **non-coverage** record belonging to Problem
E; and L5094, an **input**. The single `ch03-matrix-action.tex` occurrence (L912, "prepared here") is prose, not a state record. `L6853` and `L7113` -- which r1 cited as state
anchors -- contain **no** occurrence of the word: both begin "These statements
are for the Poisson limit, ..." and are scope closers (pin A30). **No occurrence
is a Darboux-lift prepared-state construction**, so the substantive conclusion is
unchanged; r1's enumeration was incomplete and two of its four anchors were
closers. The imprecision was carried over from 333's ledger record, which the 333
gatekeeper accepted; r2 does not propagate it.

**The constant-block bridge does not close it.** At `epsilon = 0` the prepared
state (the vacuum) is a state on the constant-block algebra with trivial cut
dressing. For `epsilon != 0` the prepared state is prepared by the background
dynamics and the corpus does not construct it; the constant-block reduction gives
no information about the cut dressing on the non-constant background. By
continuity one might *expect* the prepared state to remain a state on the lifted
algebra, but that expectation is not a derivation. And per F1 the bridge is an
analogy appeal even for the generator: the corpus never names a cut-dressing
generator for the lifted cut.

### 4. The orbit-representative freedom, and the gauge the corpus does supply
(corrected per F2)

The orbit-covariance paragraph (`appH` L3636-3661) records that the construction
is well defined at every orbit point of the gauge orbit of the constant block,
but "the resulting cut depends on the representative" (L3642-3643, pin A8).
Under the orbit shift `G -> G + lambda` the profile moves `b -> b - partial
lambda` (L3644-3645). The mechanism is at L2289: the selected tuple `Y`'s joint
projections are `1_{sigma^{-1}(R)}(J^Y)`, "so it gives the cuts of `Y` with
relabelled regions" (pin A16). The cut is **equivariant, not invariant**: under
`X mapsto UXU^*` a unique selected tuple goes to `UYU^*` and the cut to its
image under `Ad_U` (L2292, pin A17).

**r1 was wrong to say the corpus supplies no gauge-fixing.** The corpus supplies
one, as an **input**:

- `appH` L2266: for square-integrable `A` and `partial G` the `S_h`-minimiser
  **is unique** (pin A11).
- `appH` L2278: to first order `Y-X` depends on `A` only through `F`, hence only
  on `C`; it is **unchanged under `A mapsto A + partial lambda`** and vanishes
  when `C` is constant (pins A12, A13) -- a canonical, gauge-invariant
  representative at first order.
- `appH` L2445: "the selection by `S_h` is **the gauge** in which the
  Faddeev--Popov operator is symmetric" (pin A20) -- the corpus explicitly calls
  it a gauge.
- `appH` L3659-3661, inside the very paragraph r1 quoted: "The selection inputs
  therefore buy canonicity -- to first order the selected tuple depends on `A`
  only through the curvature `F` -- and **not constructibility**" (pin A22).

**The four recorded defects, carried in full (F2).** (i) The positive-definite
form `h` and the selection by `S_h` are **inputs**; they do not derive the
selection from the matrix theory, and existence/uniqueness beyond first order is
not proved (`appH` L2295-2296, pins A18, A19). (ii) The minimiser **depends on
`h`**: two positive-definite forms give different tuples in general (L2279, pin
A14). (iii) For the Lorentzian form `eta_{mu nu}` `K` is indefinite, `S_h` is
unbounded below along the `partial G` whose Fourier support meets
`k_alpha K^{alpha beta} k_beta < 0`, and **the selection by a minimum fails**
(L2280, pin A15). (iv) Gauge copies **away from the first-order minimiser** are
not treated (L2446, pin A21).

**Re-ranking, the consequence F2 asks for.** With a canonical representative
already on the record, obstruction component 2 is **not** an independent
structural obstacle requiring a new assumption. It reduces to (i) the spelling
gap in the 327 hypotheses (Section 7) and (ii) the primary absence: nothing
connects the never-constructed `omega_prep` to the selected representative. The
`Xi`/`W` asymmetry survives this re-ranking and is the genuinely new structural
observation: `Xi` is representative-dependent, while the first-order Jacobian
density is orbit-invariant.

**The orbit-invariance record, with its hypothesis (F4).** `appH` L3653-3655
records the first-order Jacobian density of the relabelling as orbit-invariant,
`div(theta_0 partial lambda) = 0` "by antisymmetry of `theta_0` against the
Hessian of `lambda`" (pin A25) -- the corpus names the **Hessian half only**, as
does the same idiom at L3681-3684 for `div V`. Expanded,

```
div(theta_0 partial lambda)
  = sum_{mu,nu} (partial_nu theta^{mu nu}) partial_mu lambda
  + sum_{mu,nu} theta^{mu nu} partial_mu partial_nu lambda.
```

The second term vanishes **always** (antisymmetric `theta_0` against the
symmetric Hessian) -- that is r1's B2, preserved verbatim, tooth intact. The
first vanishes only if `partial_nu theta^{mu nu} = 0`, i.e. only if `theta_0` is
divergence-free. In the Darboux class `theta_0` is **constant**: `appH` L2241
fixes it -- the commutators `C^{mu nu} - i theta_0^{mu nu}` are Hilbert--Schmidt,
"this fixes `theta_0`, since a nonzero multiple of the identity is not
Hilbert--Schmidt" (pin A24). So the corpus statement is correct in context, and check B6
verifies both halves: zero for constant antisymmetric `theta_0`; for an
`x`-dependent antisymmetric `theta_0` the Hessian half still vanishes while the
first term is the nonzero polynomial

```
-2*tx01*x0*x1 - tx01*x2 - tx02*x1 - 2*tx02*x2*x3 - tx03*x2**2.
```

B6 tests the scalar contraction `div`, the object the corpus writes; the
gatekeeper's T9b reported the components. Both are nonzero.

The `W` half of this content is **already established** by 327 row 10 (L378:
"`W` is one-particle-space data of the lifted algebra, determined by the
background curvature alone", corpus anchors `appH` L3596-3597 and L3657-3659,
pinned here as A27 and A26) and row 11 (L379: "Hence the density term is
state-independent, shared, and cancels between the two states", established
**conditional on** both states living on the same lifted cut algebra -- "a
well-definedness precondition, not an extra hypothesis", pin C12). What is **new**
is the asymmetry: `Xi` representative-dependent, `W` orbit-invariant.

### 5. The precise obstruction, re-ranked (F2)

The `Xi` clause of (H3) is obstructed by:

1. **Corpus absence (primary, unchanged).** The prepared state in the Darboux
   class is not constructed (`appH` L3602-3604, L3627-3628, L3695-3696). Without
   a construction its cut dressing cannot be computed or verified, and the
   well-definedness precondition cannot be checked.
2. **The 327 hypothesis-spelling gap plus the primary absence (secondary,
   re-scoped in r2).** The cut depends on the orbit representative (`appH`
   L3642-3643, mechanism L2289, equivariance L2292), and the 327 (H1)/(H3)
   spelling presupposes a single "lifted cut algebra" without saying which orbit
   point it denotes. The corpus supplies a canonical first-order-unique
   representative as an **input gauge** (L2266, L2278, L2445) with four recorded
   defects, so this component needs **no new assumption**; what is missing is any
   record connecting the prepared state to the selected representative, which is
   subsumed by component 1.

The primary obstruction is a **supply gap**, not a structural no-go. No class
bounds the existence of `omega_prep` or of the shared-cut property. Component 2
is not a proof of impossibility and, as re-scoped, is not even an independent
obstacle: it is a hypothesis-spelling gap that the primary absence currently
masks.

### 6. What would remove the obstruction (re-ranked)

1. **A construction of the prepared state on the lifted cut algebra**, or a proof
   that the background dynamics prepares such a state. Gated on the
   matrix-to-continuum supply (route (a)), the upstream gate for the whole
   route-(b) chain, author-held and not dispatchable within-core (`appH`
   L3734-3735; frontier `not_dispatchable_post334`).
2. **A corpus or derived statement of the restricted lifted covariance with the
   density factor**, replacing `P_e = M_e O_e` (named at 327 `proposal-r4.md`
   L898-900). This would take C2/C3 from model-conditional to corpus-grade and
   directly answers F1. It is already named on the record as the residual.
3. **The representative clause**: state in (H1)/(H3) which orbit point "the
   lifted cut algebra" denotes, and examine whether the `S_h`-selected tuple's
   cut algebra is the one the background dynamics would prepare. Bounded by the
   four recorded defects (L2279, L2280, L2295-2296, L2446).

**Removed from r1's list:** "a gauge-fixing that picks the same representative as
the lifted state" -- the corpus already supplies such a gauge as an input
(F2). Items 1-2 are gated on the author-held route-(a) supply and are not dispatchable within-core; item 3 requires no such supply but is bounded by the four recorded defects and was ranked by the review as the most promising within-core relaxation; the
review's routing recommendation (park this edge; the reading question (S) is the
highest-value relaxation but is not a queue entry) is recorded here as the
review's, not originated by this package.

### 7. The 327 lifted-cut-algebra spelling gap (named forward item)

Verbatim from the review, disposition item 4:

> 327 row 13, the DRAFT at L547 and L551-552, and row 15 all use 'the lifted
> cut algebra' / 'the same cut dressing' in the singular, while `appH` L3642-3643,
> L2289 and L2292 record that the cut depends on the orbit representative. Any
> future integration of the 327 DRAFT must add a representative (or gauge)
> clause fixing which orbit point 'the lifted cut algebra' denotes, for both
> states.

**Mechanically measured.** The definite article occurs 7 times in 327
`proposal-r1.md` and 4 times in `proposal-r4.md` (pins C17, C16); the word
"representative" occurs **zero** times in both (pins C18, C19). The 327 r1
record's two "orbit" occurrences are "orbit covariance" (L65) and "`D2`
orbit-invariance" (L301) -- neither fixes a representative. The DRAFT sentences
are pinned verbatim (C5, C6), as are row 13 (C2), row 15 (C4) and the DRAFT's
own scope disclaimer (C14).

**Why this is not a prior-claim error, in the gatekeeper's framing.** Row 15
classifies (H3) as "**input** (hypothesis)", so it asserts no derived content the
orbit-dependence could falsify; row 13 classifies (H1) as "**unresolved**", i.e.
already open (pin C3); the DRAFT is explicitly conditional ("The reduction is
conditional on (H1)--(H3)", L573) and already records that it "does not construct
that state, does not identify the two states, and does not close sub-problem~1 or
anything in Problem~A" (L574-576, pin C14). An unstated gauge presupposition
inside a conditional input hypothesis is an incompleteness in the hypothesis
spelling, not a false implication, a sign/factor error, or an error in a merged
paragraph -- which is what MILESTONE.md trigger 3 requires. **No integrated
manuscript sentence is contradicted:** `appH` L3642-3643 is this package's own
source and is quoted correctly, and the 327 DRAFT was never integrated -- the
phrase "lifted cut algebra" occurs **zero** times across `chapters/**/*.tex` at
this HEAD (pin A31); the 30 chapter files were swept, not sampled. This package edits no
record and requests no label change.

---

## Claim classification

| # | Claim | Class |
|---|-------|-------|
| C1 | The `Xi` clause of (H3) is not derivable as a positive lemma from the current corpus within the Darboux-lift class. | **Obstruction** (primary: corpus absence. Secondary, re-scoped in r2 per F2: the 327 hypothesis-spelling gap plus the primary absence. Explicitly NOT a no-go; no class bounds existence) |
| C2 | The cut dressing is a property of the algebra construction, not of the state's dynamics; the cut-change term `[C_0,Xi]` is built from `C_0` and `Xi` alone. | **Conditional** (re-classified from "Established" per F1). The algebra is established (B1, B4, B7); its instantiation for the **lifted** cut rests on the corpus analogy `appH` L3600-3602 and on the 327 model `P_e = M_e O_e` (rows 6-7), not on a corpus-named generator. `Xi` occurs nowhere in `appH` L3540-3740 (A28) |
| C3 | The cut-change part `[C_0, Xi]` (and, in the 327 model, `+{W,C_0}`) is computable from the lifted one-particle data. | **Established algebraically** (B1, B3, B4, B7) / **model-conditional as applied to the lift** (C2 above). The lifted-side computability of the LHS is **carried from 333** (`proposal-r2.md` L192-197, pin C20), not new (F3) |
| C4 | The relabelling Jacobian density `W` is orbit-invariant: `div(theta_0 partial lambda) = 0`. | **Established for constant `theta_0`** (B2 Hessian half; B6 full divergence; the Darboux-class constancy at `appH` L2241, pin A24). The `W` half cites 327 rows 10-11 (L378-379, pins C10-C12) as already established (F8) |
| C4b | The `Xi` clause is representative-dependent while the `W` clause is orbit-invariant: the two clauses of (H3) are distinct objects. | **Established** as an asymmetry (the orbit-invariant half for constant `theta_0`, as C4) (`appH` L3642-3643 with L2289, L2292 against L3653-3655). This is the **new** content; neither 331, 332, 333 nor 334 states it (F8) |
| C5 | The cut dressing depends on the gauge orbit representative. | **Established** (corpus record `appH` L3642-3643; mechanism L2289; equivariance L2292) |
| C5b | The corpus supplies an `S_h` selection that fixes a canonical first-order-unique orbit representative, as an input gauge. | **Established** corpus record (`appH` L2266, L2278, L2445), carrying four recorded defects (L2279, L2280, L2295-2296, L2446). New in r2 per F2; it retracts r1's "a gauge-fixing the corpus does not supply" |
| C6 | The prepared state in the Darboux class is not constructed in the corpus. | **Established** corpus-absence (`appH` L3602-3604, L3627-3628, L3695-3696), stated in r2 as a **scoped sweep result** with corrected anchors (F5): 19 `prepared` occurrences over 30 chapter files, none a Darboux-lift construction |
| C7 | The `Xi` clause reduces to the well-definedness precondition (the prepared state is a state on the lifted cut algebra) plus the orbit-representative clause. | **Conditional**, and **not new data** (F3): the well-definedness framing is 327's (`proposal-r1.md` L203-204; row 13). The delta is the structural reason and the orbit-representative clause |
| C8 | Even a full derivation of the `Xi` clause would not close Problem A. | **Established** (ceiling `appH` L3719-3721) |
| C9 | The 327 (H1)/(H3) spelling presupposes a single "lifted cut algebra" without fixing an orbit representative; any future integration of the 327 DRAFT must add a representative (or gauge) clause. | **Established as a record-level observation** (both records quoted verbatim; the negative pin C18/C19 measured; the DRAFT never integrated, pin A31). **Conditional as to consequences.** An incompleteness in a conditional **input** hypothesis -- **not** a prior-claim error; no M3 trigger |
| C10 | Reading (S) selects the density branch (D-1), under which `W = 0` and the (H3) density clause is vacuous at first order; branch (D-2) carries `W = +/- (1/4) theta_0 F` gated on N3. | **Carried from the record** (333 ledger record; 333 `proposal-r2.md` L188-189; 331). Pins C21-C23. No new mathematics |

---

## Proposed changes

**No manuscript edit.** Disposition by slug, consistent with 327-334 (each was
accepted by slug with no manuscript edit). `chapters/`, `bib/`, `figs/`,
`code/`, `agents/`, `.claude/`, build files, `reports/` and `MILESTONE.md` are
untouched. No payload, no splice, no compile certificate, no build: no candidate
bytes exist, so the right-margin scan and the Overfull hbox above-2pt check are
not applicable.

The package ships no LaTeX, no bib entry, no generator. The 327 DRAFT
conditional sub-lemma (`proposal-r4.md` L541-577) remains the record's statement
of the reduction; this package localises the `Xi`-clause gate within it and
changes no text. **The representative (or gauge) clause named in Section 7 is a
forward item for whoever integrates the 327 DRAFT**; it is not proposed here as
an edit, and no 327 file is touched.

---

## Verification scripts

All under `proposals/335-a-cut-level-identification-sub-lemma/`. Deterministic,
no RNG, run as `python -I`, exit nonzero on any failure or dead control.

### `verify_335_r2.py` -- 61 checks, 0 failures

`verify_335_r2.py`, 42,698 B, sha256_16 `57db4d3fbfde4263`, LF, pure ASCII.

**Part A, corpus audit (31 checks).**

- A1: the `appH` pin re-derived from live bytes (`bytes=1820239
  sha256_16=360180a3619eddab CRLF=10981 bareLF=0`).
- A2-A10: r1's needles, preserved. **A6 is extended per F6** to carry
  `1_R(J)` and the second half of the L2913 sentence, so the pack can now detect
  the drift r1's needle missed.
- A11-A22 (F2, new): `appH` L2266 uniqueness; L2278 dependence on `A` only
  through `F` and invariance under `A mapsto A + partial lambda`; L2279
  `h`-dependence; L2280 Lorentzian failure; L2289 joint projections; L2292
  `Ad_U` equivariance; L2295 input status; L2296 not derived from the matrix
  theory; L2445 the Faddeev--Popov gauge; L2446 untreated gauge copies;
  L3659-3661 canonicity and not constructibility.
- A23 (F1, new): the analogy appeal "as at the constant block, for covariances
  differentiable in `epsilon`" (`appH` L3600-3602).
- A24-A25 (F4, new): `theta_0` fixed at L2241; the corpus justifies the
  orbit-invariance by the Hessian half **only** (L3654-3655).
- A26-A27 (F8, new): `div(theta_0 b) = (1/2) theta_0 F` (L3657); the one-particle
  space as the graph restriction with the induced density (L3596-3597).
- A28 (F1, new): **absence** check. `Xi`, `O_epsilon`, `alpha_epsilon` occur
  **0** times in `appH` L3540-3740; control searches the slice range L2895-2935,
  which returns 13 / 9 / 3, proving the search is not vacuous.
- A29-A31 (F5 and the headline, new): the scoped `prepared` sweep (total 19,
  30 files, 18 `appH` + 1 `ch03`); the two r1 anchors L6853/L7113 carry no
  `prepared` while the nine real records do; and "lifted cut algebra" occurs
  nowhere in `chapters/**/*.tex` (the 327 DRAFT was never integrated).

**Part B, algebra (7 checks).**

- B1 (r1 verbatim): the state/cut split `d/deps[O^T C O]|_0 = dC + [C_0,Xi]`,
  n=3 generic symbolic. Control: the wrong transpose.
- B2 (r1 verbatim, tooth preserved): the Hessian-contraction half, n=4 generic
  antisymmetric `theta_0`, generic smooth `lambda`. Control: a symmetric tensor.
  The corrupt tooth is `6*S00*x0 + 4*S01*x1 + 2*S11*x0 + 2*S12 + 2*S22*x3 +
  4*S23*x2`, **term for term** the r1 tooth and the gatekeeper's T12. Its F4
  scope note is in the docstring.
- B3 (r1 verbatim): `[C_0,Xi]` is symmetric. Control: a symmetric `Xi`.
- B4 (F7, new, replaces r1's B4): the **full 327 model factor derived** from
  `P_e = M_e O_e`; the `eps`-coefficient of `P_e^T C_e P_e` equals
  `dC + [C_0,Xi] + {W,C_0}`, n=3, residual exactly zero. Control: the density
  factor dropped (`M_e = I`), leaving the nonzero residual `-{W,C_0}` (entry
  `[0,1] = -C00*W01/2 - C00*W10/2 - C01*W00/2 - ...`).
- B5 (F7, new): the model-level cancellation `lift_first - prep_first ==
  dCl - dCp` when both states share `C_0`, `Xi` and `W`. **Two controls:** a
  differing density `W'` (residual `+{W-W',C_0}`, nonzero) and a differing
  generator `Xi'` (residual `[C_0,Xi-Xi']`, nonzero). The r1 B4 tooth is
  preserved as the second control.
- B6 (F4, new): the **full** divergence. Constant antisymmetric `theta_0`: both
  terms zero. `x`-dependent antisymmetric `theta_0`: Hessian term zero, first
  term the nonzero polynomial quoted in Section 4. Control: the varying case made
  constant, so the first term vanishes and the check fires.
- B7 (review T1/T2, new): the split with **no** symmetry imposed,
  `dC + Xi^T C_0 + C_0 Xi`, and its collapse to `dC + [C_0,Xi]` with residual
  `(Xi^T + Xi) C_0`. Control: `Xi` left general in the collapse step (nonzero
  residual, e.g. entry `[0,1] = 2*C01*X00 + C11*X01 + C11*X10 + ...`).

**Part C, record audit (23 checks, new in r2).** Pins the prior records the r2
corrections cite, so the corrections themselves are auditable: C1 (327 r1
L203-204, F3); C2-C4 (327 r4 rows 13, 15 and the row-13 classification); C5-C6
(the DRAFT sentences); C7-C8 (327 r4 rows 6-7, "established within the model"
count 2 and "the corpus does not write the density factor" count 2); C9 (the
missing upgrade at L898-900); C10-C12 (327 rows 10-11, F8); C13 (the DRAFT L555
factor); C14 (the DRAFT scope disclaimer); C15 (row 17, the named missing step);
C16-C19 (the spelling-gap counts: "lifted cut algebra" 4 and 7, "representative"
**0** and **0**); C20 (333 r2 L192-197, F3); C21-C23 (the branch labels and the
ledger's (S)/(D-2) text). For the expected-**zero** needles C18/C19 the control
substitutes a token that **does** occur ("lifted cut algebra"), since an absent
token would be vacuous; this is handled explicitly in `run_selftest`.

Coefficient extraction is element-wise after expand (`_coeff`), never the
matrix-level `.coeff` form (334 gatekeeper F3: `ImmutableDenseMatrix.coeff`
silently returns 0, a vacuous-green trap). The first-order truncation
`O = I + eps Xi` is harmless for a first-order statement (334 F4). Every guarded
check carries an injected positive control that fires. Symbolic output is a
check, not a proof.

### Reproduction pack

```
cd proposals/335-a-cut-level-identification-sub-lemma
python -I verify_335_r2.py             # main; exit 0 iff all green
python -I verify_335_r2.py --selftest  # inject one error per guarded check
```

Expected invariant outputs (Python 3.11.9 / sympy 1.14.0):

- Main: `--- verify_335_r2: 61 checks, 0 failures ---`, exit 0. Key invariants:
  A1 `bytes=1820239 sha256_16=360180a3619eddab CRLF=10981 bareLF=0`; A3
  `count=2`; A28 `counts={'Xi': 0, 'O_eps': 0, 'alpha_eps': 0}`; A29
  `total=19 files=30`; A31 `per_file={}`; B2 `Hessian-half contraction=0`; B4
  `residual zero=True`; B5 `holds=True`; B6 first term `0` for constant and
  `-2*tx01*x0*x1 - tx01*x2 - tx02*x1 - 2*tx02*x2*x3 - tx03*x2**2` for varying,
  Hessian term `0` in both; B7 both residuals `zero=True`; C16 `count=4`, C17
  `count=7`, C18 `count=0`, C19 `count=0`.
- Selftest: `--- selftest summary: 62 perturbations, 62 fired; 0 dead ---`, then
  `--- baseline after selftest: 61 checks, 0 failures ---`, exit 0. (62 controls
  for 61 checks because B5 carries two teeth.)

Both outputs are byte-identical on re-run (deterministic; verified twice this
round with `cmp`). Captured at `output_verify_335_r2.txt` (5,872 B, sha256_16
`9f48a93a60cb87e4`, CRLF 62) and `output_selftest_335_r2.txt` (8,757 B,
sha256_16 `a78e03529bd07985`, CRLF 125).

**r1 files, byte-intact (verified by hash at the end of this round):**
`proposal-r1.md` 30,352 B / `86d788ecbe85ae80`; `verify_335_r1.py` 16,959 B /
`e59bd3673d1aec5e`; `output_verify_335_r1.txt` 1,320 B / `3b5dbd58dcaefc62`;
`output_selftest_335_r1.txt` 2,010 B / `90515c5eb1b540c9`; `review-r1.md`
42,463 B / `e62b5b4ab4ff8966`.

**r1 re-run, recorded.** Both r1 modes were re-run before the r2 pack was built
and again after the A31 control fix, under `timeout 300` / `timeout 420` with
`python -I`: main `14 checks, 0 failures`, selftest `14 perturbations, 14 fired;
0 dead` then `baseline after selftest: 14 checks, 0 failures`, both `cmp`
byte-identical to the r1 captures.

---

## Decisions Taken

- **D6 (r2): apply the review's wording verbatim rather than re-invent it.**
  Corrections 1-4 are quoted verbatim in the Result and Section 7. The only
  rendering changes are ASCII: the review's em-dashes become `--`, and no
  backslash command appears anywhere in this proposal (the generator is written
  as plain `Xi`). Rejected alternative: paraphrasing, which would lose the
  gatekeeper's exact scope qualifiers and re-open the r1 drift.
- **D7 (r2): headline the spelling gap (review disposition item 4).** It appears
  as its own Result subsection, as Section 7, and as claim C9. Rejected
  alternative: leaving it inside Section 5 as r1 did, which the review
  identifies as the package's most consequential output being buried.
- **D8 (r2): extend B4 rather than drop it (F7 offers both).** The extension
  derives the full model factor `dC + [C_0,Xi] + {W,C_0}` from `P_e = M_e O_e`,
  which is derivation-grade verification of the object the reduction actually
  uses; dropping B4 would leave the `{W,C_0}` half unverified and would weaken
  the F7 correction to proposal L56-58. Rejected alternative: dropping B4.
- **D9 (r2): add B6, the full divergence (F4 says "optionally extend").** The
  extension makes the F4 record checkable and isolates the constancy hypothesis
  as a testable input rather than a silent one. It originates no new mathematics:
  it is the expansion of the corpus's own `div(theta_0 partial lambda)`.
  Rejected alternative: recording the hypothesis in text only.
- **D10 (r2): add B7, the split with no symmetry imposed.** The gatekeeper's
  T1/T2 noted the r1 pack could not show where the antisymmetry of `Xi` enters.
  Adding it makes the pack's scope honest. Rejected alternative: relying on the
  gatekeeper's independent T1/T2 without pinning the fact.
- **D11 (r2): add Part C, the record audit.** The r2 corrections are themselves
  citations of prior records; pinning them makes the corrections auditable and
  lets the spelling-gap headline be checked mechanically (C16-C19) rather than
  by reading alone. Rejected alternative: citing the records in prose only.
- **D12 (r2): keep every r1 file byte-intact and re-run the r1 pack first.**
  Done and recorded above. Rejected alternative: editing r1 in place, which
  would destroy the auditable r1 baseline the review was written against.
- **D13 (r2): the branch clarification uses the ledger's "(D-2)" spelling and
  notes the pre-existing variance with "(D-1)" without propagating either**
  (review Task 2(c)). Rejected alternative: silently normalising one spelling,
  which would misreport the record.
- **D14 (r2): no new physics, no new assumption.** Verified claim by claim: C2
  and C7 are re-labellings; C5b and C9 are citations of corpus records that
  already exist; C4b is an asymmetry between two records already on the record;
  C10 is carried from 331/333. The only new *content* is the record-level
  observation C9, which asserts no result beyond the two records it cites side by
  side (the review's own assessment of item 4).
- **D1-D5 (r1) stand, with two supersessions:** D2 and D5 hold as stated; D1's "positive content (C2, C7)" is superseded by F1/F3 (C2 is conditional, C7 is not new data) and D4's "requires only a gauge-fixing assumption" by F2 (the corpus supplies the gauge as an input, so component 2 needs no new assumption). In particular D2 (scope to the `Xi` clause
  only) is not relaxed, and D5 (no label, scope or completion change) holds.

---

## Milestone assessment

**None (routine).** No MILESTONE.md trigger fires, and this is unchanged by the
r2 corrections:

1. No step is derived -- the package derives nothing and says so.
2. Not a no-go: no class bounds the existence of `omega_prep` or of the
   shared-cut property, and the r2 text says so in the Result, Section 5 and the
   claim table.
3. No merged or accepted claim is shown wrong. The 327 (H1)/(H3) spelling is
   **incomplete, not false**: (H3) is an input hypothesis, (H1) is classified
   unresolved, the DRAFT is explicitly conditional and was never integrated
   (pin A31), and the integrated `appH` L3642-3643 is quoted correctly. Trigger 3
   (MILESTONE.md L17-18) requires an error in a merged paragraph, a sign/factor
   error or a false implication; none arises. The review states this
   independently and without softening, in both directions.
4. No status, priority or completion-classification change is proposed; the
   scoped status sentence preserves all three labels verbatim.
5. No structural or scope change; no core definition, assumption or scope
   statement is touched, and no critical-path dependency is made optional.

In MILESTONE.md's own words (L24-25) this is "restatements with sharper scope"
plus two record-level observations (the orbit/representative clause and the
`Xi`/`W` asymmetry). The r1 milestone assessment was confirmed correct by the
review; the r2 assessment is the same.

---

## Status-label recommendation

The current critical-path set re-derived from `chapters/ch17-agenda.tex`
L686-693 and the enumerate at L720-752 is **A, B, C, D1, E, F, G-derived, N**
(exactly 8 items: A L721, B L724, C L728, D1 L732, E L738, F L740, G-derived
L743, N L747); H, I and J remain optional within their stated scopes (L705).
This matches the problem-ledger appendix. Problem A remains
`Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion:
PROGRAMME CONDITIONAL.` **No status, priority or completion label is changed,
proposed or requested.**

---

## Author decision needed

**None.** This round changes no label, no scope and no core object. The reading
question (S) remains author-held and STRUCTURAL per the frontier record
(`gate_3`: ranked first by three consecutive granting reviews, not a queue
entry, undischarge protocol-3(a) scan debt); r2 neither proposes nor presupposes
it, and the branch clarification (C10) only relates labels the record already
carries.

---

## Remaining open step

To close the original target (a cut-matching lemma on the `Xi` clause), one would
need, in the order of the re-ranked Section 6:

1. **A construction of the prepared state `omega_prep` on the lifted cut
   algebra**, or a proof that the background dynamics prepares such a state.
   Gated on the matrix-to-continuum supply (route (a)), the upstream gate for the
   whole route-(b) chain, author-held and not dispatchable within-core.
2. **A corpus or derived statement of the restricted lifted covariance with the
   density factor**, replacing `P_e = M_e O_e` (327 `proposal-r4.md` L898-900).
   This is the step that would take C2/C3 from model-conditional to corpus-grade
   and directly answers F1.
3. **The representative clause** in (H1)/(H3): which orbit point "the lifted cut
   algebra" denotes, and whether the `S_h`-selected tuple's cut algebra is the
   one the background dynamics would prepare. Bounded by the four recorded
   defects at `appH` L2279, L2280, L2295-2296, L2446.

Until then, the `Xi` clause of (H3) stays an input hypothesis, the named missing
step `dC^prep/deps|_0` (327 row 17) stays named-missing, and sub-problem 1's
STATE clause stays OPEN. The spelling gap (C9) is a forward item for whoever
integrates the 327 DRAFT; it does not gate avenue 1, which the review records as
bounded on its second disjunct.

---

## Special instructions for the gatekeeper

- **Scope limits.** This package addresses the `Xi` clause of (H3) only. It makes
  no claim about the density `W` clause beyond citing 327 rows 10-11 and relating
  the (S)/(D-1)/(D-2) branch labels, and it does **not** discharge (H3). Do not
  read the obstruction as discharging the full shared-cut hypothesis.
- **What must not be asserted.** (i) That the `Xi` clause is false -- it is not
  derivable, not refuted. (ii) That this is a no-go -- no class bounds existence.
  (iii) That Problem A is advanced or closed -- the ceiling at `appH`
  L3719-3721 holds. (iv) That the constant-block bridge closes the `Xi` clause --
  it does not (Section 3). (v) That the orbit-representative freedom is a no-go,
  or that it needs a new assumption -- the corpus supplies an input gauge and the
  component reduces to the spelling gap plus the primary absence (F2).
  (vi) That the 327 spelling gap is a **prior-claim error** -- it is an
  incompleteness in a conditional input hypothesis; no M3 trigger fires.
  (vii) That the `S_h` selection **resolves** the representative question -- it
  buys canonicity and not constructibility (`appH` L3659-3661) and carries four
  recorded defects. (viii) That the cut-side cancellation is corpus-grade -- it
  holds **within the 327 model** (F7).
- **What to re-check.** (a) The 12 new F2 needles A11-A22 against live bytes,
  especially A22 (the "canonicity ... not constructibility" sentence, which sits
  inside the paragraph r1 quoted for L3642-3643) and A16/A17 (the mechanism and
  the equivariance). (b) A28's absence counts: 0 / 0 / 0 in `appH` L3540-3740
  against 13 / 9 / 3 in L2895-2935. (c) The B2 corrupt tooth, term for term,
  against review-r1 T12. (d) The B4 derivation from `P_e = M_e O_e` against T8,
  and the B5 teeth against T11/T11b/T11c. (e) The B6 first-term polynomial
  against T9a/T9b (note: B6 tests the scalar contraction, T9b the components).
  (f) The B7 collapse residual against T1/T2. (g) The Part C counts, especially
  C18/C19 (`representative` = 0) and C7/C8 (count 2 each). (h) The A31 absence of
  "lifted cut algebra" across `chapters/**/*.tex`, which carries the
  "never integrated" half of the C9 framing. (i) The r1 re-run and the A31
  control fix disclosed in the revision note.
- **Not independently verified by this package:** the contents of
  `reports/sme-scout-20261229-1113.md` (existence only, per the review). No
  citation check was needed: no BibTeX entry and no external literature is cited.
- **Distinctness from 333/334, corrected per F3.** **Carried, not new:** the
  well-definedness framing of (H3) (327 `proposal-r1.md` L203-204; row 13) and
  the computability of the lifted side (333 `proposal-r2.md` L192-197). **New in
  this package:** (i) the structural *reason* the `Xi` clause is the whole of the
  cut-side obstruction (the cut-change term is built from `C_0` and `Xi` alone);
  (ii) the orbit-representative clause and the measured spelling gap (C9), which
  neither 327 record states -- "representative" occurs zero times in both;
  (iii) the `Xi`/`W` asymmetry (C4b), which neither 331, 332, 333 nor 334 states;
  (iv) the retraction of r1's gauge-fixing claim and the re-ranking of the two
  obstruction components (C5b). The gate structure of the 327 reduction stands as
  r1 recorded it: (H1) by 333, (H2) by 334, (H3) `Xi` clause by this package,
  (H3) density clause by the reading question.