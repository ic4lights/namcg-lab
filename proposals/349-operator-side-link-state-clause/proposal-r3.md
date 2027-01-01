# Proposal 349-operator-side-link-state-clause, round 3

Round 3 of `proposals/349-operator-side-link-state-clause/`. It answers
`review-r2.md` (sha1 `6e0030918fed8a802bfd14f8f31ae5b8fa7a6681`, 245 lines;
verdict `ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS:
RESEARCHER-DECISION | PROGRESS: improving | OPEN: 0/1`): **one MAJOR finding**
(MAJOR 1), **two MINORs** (MINOR 1 relabel, MINOR 2 observation), and one
**OPTIONAL** clause the review states it does not require. Round 2 was never
integrated, so the integrator must use `payload_src_349_r3.tex` and **nothing**
from rounds 1 or 2.

This is a revision round, not a new derivation. The mathematics of the paragraph
is round 2's. The only *content* change is the hypothesis `M_1\ne0` carried at
the two locations MAJOR 1 names; everything else is re-pinning, re-running and
proposal-side labelling.

I wrote nothing outside `proposals/349-operator-side-link-state-clause/`. The
live `chapters/appH-microscopic-proofs.tex` is **untouched by me**: re-hashed at
the end of this task, 1,874,194 B, sha1
`dcab5d3544d8f5c7686ae089a3576b635382bc44`, 11,808 CRLF — byte-identical to the
PRE that round 2 was reviewed against. `git status --porcelain` restricted to
`chapters/ bib/ scripts/ namcg-book7.tex MILESTONE.md reports/` is **empty**. No
status, priority or completion label was touched anywhere. No git write command
was run and no branch was created, renamed, switched or deleted. Observed HEAD
`aceff22`; the dispatch named `bbc5adf`, and the author committed in between —
a read-only observation, not a change of mine.

---

## Result

**What round 3 establishes.** The round-3 payload is the round-2 payload with
exactly one hypothesis added, at exactly the two places the review's MAJOR 1
names, and with nothing else moved:

1. the affine-subclass separation now reads "the affine subclass separates the
   two conclusions recorded above, **on its members with \(M_1\ne0\)**", and the
   ratio clause now reads "on the affine subclass the ratio is constant while
   \(P_1\) is unbounded **whenever \(M_1\ne0\)**";
2. the correction is **byte-for-byte the review's own corrected snippet**, sliced
   out of `review-r2.md` by fence markers rather than retyped, in the review's
   `\ne0` form and not `\neq0`;
3. the hypothesis is **necessary, not cosmetic**, and I re-derived that
   independently: on every member of the 6-dimensional subvariety
   `\{Da : Da^Tw + w\,Da = 0\}` the raw-Moyal `P_1` is the **zero differential
   operator** (`q_1 = 0` on 16/16, `r_1 = 0` on 4/4, `s_1 = 0`), so the
   unqualified round-2 sentence was false over the declared class;
4. the optional degenerate-members clause was **DECLINED**, on a substantive
   ground: the snippet's descriptor names `Da^Tw + w\,Da`, which is
   **identically symmetric** and so can never be a nonzero antisymmetric matrix.
   The correct skew object is `W\,Da`, which is what the review's own *finding*
   text at L89 says. Details and the declined-snippet evidence are in §2.

**What round 3 does not establish.** Nothing new. No lemma is added, no class is
widened, no hypothesis is dropped, no status label moves. The package still
delivers neither branch of the original Problem A target; §10 says what would.

---

## Target and status

**Re-derived from the current sources this task, not recalled from round 2.**

- `chapters/appH-microscopic-proofs.tex` L13–24, the Problem A ledger label
  (`sec:status-A`), reads verbatim: *"Status: OPEN. Priority: CRITICAL PATH for
  the matrix-derived label. Completion: PROGRAMME CONDITIONAL. The target is the
  Problem~A item of Section~\ref{sec:ch17-done}: Assumption~\ref{ass:dictionary}
  derived, or the chains of the other critical-path problems re-derived without
  invoking it. Neither is achieved; the general matrix-to-modular map, a
  sub-problem of the second for the chains that use the algebra of
  Definition~\ref{def:rhoD}, remains unproved."* Unchanged from round 2.
- `chapters/ch17-agenda.tex` L711–717 (`sec:ch17-done`): *"The label
  Completed infrared derivation (matrix-derived) applies only if all the
  critical-path problems below are DERIVED. DERIVED means no remaining assumed
  premise in the claimed chain."* The enumerate at L719–751 lists **eight**
  items: A, B, C, **D1**, E, F, **G-derived**, N. Item 26 of that block states
  *"G-model and G-external do not meet this item."*
- The critical-path set is therefore **A, B, C, D1, E, F, G-derived, N
  required; H, I, J optional within their stated scopes.** Unchanged.
- This package sits on the head edge `A.beyond-first-order-algebra-all-orders`,
  route (b) sub-problem 1 (the operator-side link of the state clause). Its
  dependencies are 348's integrated state-clause paragraph block (appH
  L4366–4491 in PRE numbering) and the corpus affine datum at appH L4392–4399.
- **Classification: PROGRAMME-CONDITIONAL.** The payload's own closer restates
  all three label components verbatim and round 3 does not alter that closer
  (payload lines 92–103 are byte-identical to round 2's).

**Affected labels: none.** I propose no change to any status, priority or
completion classification, in manuscript text or elsewhere.

---

## Source reading

**Digest + targeted reads.** No full scan.

Justification, stated rather than assumed, since the dispatch asked me to verify
it: the round-3 change is a **pure insertion of 54 bytes of prose inside an
unintegrated payload**. It adds no `\label`, no `\cite`, no `\input`, no
definition, no assumption, no scope statement and no status passage; the
generator's `ban:new-label` and `ban:cite` guards enforce the first two and both
fire their injection controls. The payload's three-way byte split was measured,
not asserted: payload lines **1–77 and 91–103 are byte-identical** to round 2's
(`mk_payload_349_r3.py` and the line diff in §8), so the change is confined to
the S4 paragraph at lines 78–90.

Targeted reads actually performed this task:

| what | where | why |
|---|---|---|
| `review-r2.md` in full | 245 lines, sha1 `6e003091…` | the three findings, the corrected snippet, the optional clause |
| Problem A ledger entry | `chapters/appH-microscopic-proofs.tex` L13–24 | re-derive status/priority/completion |
| Chapter 17 criterion + enumerate | `chapters/ch17-agenda.tex` L709–752 | re-derive the critical-path set |
| the affine-dressing subclass paragraph | `chapters/appH-microscopic-proofs.tex` L4366–4400 | the recorded `M_1`, `M_2`, `P_1`, `\Pi_X` objects the hypothesis names |
| `payload_src_349_r2.tex` | 103 lines | the text being corrected |
| `verify_349_r2.py` groups C, G, N | L375–430, L774–812, L1149+ | confirm the pack is payload-independent and that G2 already carried `nzM1 > 0` |
| `fix_major2.py` step 0 | L105–120 | confirm MINOR 1's one-shot claim by reading |
| `proposal-r2.md` | §9 L524–551, pack L798–868, pins L1114–1119 | the two relabellings and the superseded pins |
| `scripts/payload_kit.py` cert probe block | L380–397 | confirm probes are whitespace-flattened PDF-text counts, so probe choice is sound |

**Payload-independence of the mathematical pack, verified rather than assumed.**
`verify_349_r2.py` opens `chapters/appH-microscopic-proofs.tex` (L818, L876) and
**never opens the payload source** — a grep for `payload_src` in that file
returns nothing. It therefore remains valid unchanged for round 3, and re-running
it is a regression check on the mathematics, not a re-verification of the
revised wording. The revised wording is covered by the new
`verify_major1_349_r3.py` (§6, step 5b).

**Digest status.** `scratch/digest.md` was not re-read this task; the tree is
permanently dirty, so `make_digest.py --check` carries no freshness evidence
here (standing lesson). Every anchor-critical fact above was re-hashed or
re-read from the live files instead.

---

## Research and reasoning

### 0. What round 3 changes, and why nothing else moves

**Three changes, all of them the review's own.**

| # | finding | action taken | manuscript effect |
|---|---|---|---|
| MAJOR 1 | `P_1` unboundedness asserted over the whole affine subclass without `M_1\ne0` | the review's corrected S4 block, **sliced verbatim** from `review-r2.md` L205–217, replaces the round-2 S4 block L187–199 | the only manuscript-text change |
| MINOR 1 | pack step 2 labelled "(idempotent)" but is a one-shot repair | relabelled **ONE-SHOT** with the review's exact replacement block (`review-r2.md` L226–237) | none; proposal-side |
| MINOR 2 | §9 header says "Two" over three bullets | header corrected to **Eight** for round 3's own list, and round 2's §9 is quoted with its count fixed | none; proposal-side |

**One decline.** The review's OPTIONAL degenerate-members clause (`review-r2.md`
L222) is **not installed**. §2 gives the reason, which is a mathematical error in
the snippet rather than a matter of taste.

**Why nothing else moves.** The payload is a pure insert before a pinned anchor.
Round 3 changes 54 bytes inside it. Consequences, each measured:

- the **anchor is unmoved**: PRE offset 594713, PRE line 4492, still occurs
  exactly once, still preceded by a CRLF blank line;
- the **payload occupies the same POST lines** 4492–4595 and the anchor stays at
  POST line 4596, because the insert gains 2 lines inside a block that already
  spans 104 lines;
- **PRE is untouched**, so no other chapter, label or citation can be affected;
- the **compile certificate reproduces round 2's margin numbers exactly**:
  Overfull hbox total **1**, above 2.0 pt **0**, max **0.245 pt**, **732 pages**
  both rounds, `rc=[0, 0, 0, 0]`, 0 undefined citations, 0 undefined references,
  0 multiply defined. The payload's file-wide longest line is **98 B** (line 1,
  the `\paragraph{…}` title) in both rounds and is unchanged;
- **no guard was removed.** Round 2's 96 guards are all still installed; round 3
  adds 2 REQ and 2 NEG for a total of **100 (69 req + 9 neg + 22 ban)**.

### 1. MAJOR 1 — applied verbatim, and independently re-verified

**The finding, in the review's words.** *"There \(P_1\) acts as the degree-two
homogeneous multiplier \(k^{T}M_1k\), hence is unbounded on \(L^2\)"* states the
unboundedness over "the affine subclass" without the hypothesis \(M_1\ne0\). The
inference "degree-two homogeneous multiplier ⇒ unbounded" holds only for a
**nonzero** multiplier." The declared class at payload lines 4–8 ("a dressing
\(a\) of degree at most two in the chart coordinate \(y\)") includes affine
dressings, and \(M_1=\theta_0^T(Da^Tw+w\,Da)\theta_0\) vanishes on a
6-parameter subvariety which contains \(Da=0\). On it \(\pi_1\equiv0\) and
\(P_1\equiv0\), which is bounded.

**How the correction was made, and why that matters.** I did **not** retype the
snippet. `mk_payload_349_r3.py` slices the OLD block (`review-r2.md` L187–199)
and the NEW block (L205–217) out of the review by their fence markers, asserts
the OLD block occurs **exactly once** in `payload_src_349_r2.tex`, and writes the
NEW block in its place. The script then verifies:

- `review-r2.md` sha1 prefix `6e003091` and 245 lines (a real pin; my first
  draft of this script had a **tautological** self-check here, recorded in §9);
- both blocks are 13 lines and ASCII, with no trailing whitespace;
- the payload carries `\ne0` exactly **2** times and `\neq` **0** times — the
  review's form, not `\neq0`;
- **deleting the two inserted phrases reproduces the OLD block exactly**, so the
  change is the two phrases and nothing hidden;
- everything outside S4 is byte-identical (4,197 B head + 853 B tail = 5,050 of
  5,933 B);
- byte arithmetic `5933 - 883 + 937 = 5987`;
- rule 7: the only digit runs in the payload are `0`, `1`, `2`, `3`, all
  structural. Round 2 carries **83** digit runs (matching the 83 recorded in
  `review-r2.md`); round 3 carries **87**, a delta of exactly
  `{'0': 2, '1': 2}` — the four structural digits of the two inserted
  `M_1\ne0`. **No measured number was added**, which is the property round 2's
  reviewer relied on when ruling D6 a non-issue.

Result: `MK PASS (0 failure(s))`, `output_mk_349_r3.txt`.

**The corrected S4 block, as installed** (`payload_src_349_r3.tex` lines
78–90; the two inserted phrases are the only content change, the rest is the
review's own rewrap):

```
Fourth, the affine subclass separates the two conclusions recorded above, on
its members with \(M_1\ne0\). There \(P_1\) acts as the degree-two homogeneous
multiplier \(k^{T}M_1k\), hence is unbounded on \(L^2\), while \(T_1\) is the
scale-invariant multiplier \(\pi_1(k)/L(k)\), hence bounded, \(P_2\) is
constant-coefficient so \(Q_{vv}\) vanishes identically, and the criterion
\(\epsilon S_1+\epsilon^2S_2<\lambda_{\min}(K_w)\) is available. Unboundedness
of \(P_1\) on \(L^2\) therefore neither follows from nor implies unavailability
of the operator-norm Neumann criterion. The five measured ratios recorded in
the obstruction paragraph above witness the \(y\)-dependence of the
coefficients without witnessing unboundedness: five points are not a
recorded limit, and on the affine subclass the ratio is constant while
\(P_1\) is unbounded whenever \(M_1\ne0\). The unboundedness itself is supplied
by the concentration step above.
```

**My own independent re-verification of the finding.** The dispatch said not to
re-derive what the review verified, and I did not re-derive the gatekeeper's
`indep4.py`. But "re-verify each of the review's three findings" requires me to
confirm the finding is *correct*, and a wording fix whose necessity I have not
checked myself would be an unverified transcription. So I wrote
`verify_major1_349_r3.py`, which recomputes everything **from the raw Moyal
product** and never from the corpus multiplier formula. Result
`VERIFY_MAJOR1 PASS`, **13 checks / 0 failures**, 4 controls all fired, 13.8 s.

The construction differs from the gatekeeper's, deliberately:

- the gatekeeper used weights `w=(5/3,2,11/4,2/3)` and a single antisymmetric
  pair `B_01=1, B_10=-1`, giving `a^2, a^3` constant;
- I use **the pack's own weights** `Wq=(1/2,1,3/2,2)` (`verify_349_r2.py` L221)
  and a **full** antisymmetric `B` with all six independent entries nonzero
  (`B_01..B_23 = 1..6`), giving
  `a^0 = 2y_1+4y_2+6y_3`, `a^1 = -y_0+4y_2+5y_3`,
  `a^2 = -4y_0/3-8y_1/3+4y_3`, `a^3 = -3y_0/2-5y_1/2-3y_2`.
  **All four components are nonconstant and nonzero**, so my member is an
  *interior* point of the declared class, not one with components switched off.
  The counterexample is therefore stronger than the minimum needed.

What was checked:

- **N1** — for a *symbolically generic* Jacobian `Da`, `S(Da) - S(Da)^T = 0`
  identically, because `W` is diagonal and `(Da^T W)^T = W Da`. Control fired:
  `W Da` is **not** identically symmetric, so "`W Da` antisymmetric" is a real
  constraint and "`Da^T w + w Da` antisymmetric" is not (§2).
- **N2** — the six pattern solutions `Da = W^{-1}B_(mn)` each satisfy `S = 0`
  exactly and are linearly independent (rank 6 of a 6×16 matrix), so the
  solution set is 6-dimensional `= 16 - 10`, matching the review's "6-parameter
  subvariety". `Da = 0` is a solution. Control fired: perturbing `Da[0,0]` by
  `1/7` leaves the subvariety, so it is **proper**.
- **N3** — on **all seven** members (the full-`B` member and the six patterns)
  `M_1` is nonzero on **0/16** entries **and** the raw-Moyal `P_1` is the zero
  differential operator: `q_1 = 0` on 16/16, `r_1 = 0` on 4/4, `s_1 = 0`, and
  `P_1` annihilates a degree-3 test field. This is the necessity of the
  qualifier, derived rather than asserted.
- **N3b contrast** — the pack's own affine member is off the subvariety: `M_1`
  nonzero on **14/16** and 14 nonzero `P_1` coefficients. That **14/16** matches
  pack G2's recorded output exactly ("NONZERO (14/16 entries of `M_1` nonzero)"),
  which the review quotes at L95 as the decisive point. Confirmed on re-run.
- **N4 teeth** — two rational perturbations off the subvariety (`Da[0,0] += 1/7`,
  `Da[1,2] -= 1/3`) give `S` nonzero on 1/16 and 2/16, `M_1` nonzero on 1/16 and
  2/16, and `P_1` nonzero with 1 and 2 coefficients. So the hypothesis
  `M_1\ne0` is satisfiable and the subvariety cuts the class in two rather than
  collapsing it.

The review's L182 remark that "`M_1` is symmetric on the affine subclass … so
`M_1\ne0\iff\pi_1\not\equiv0` and no second condition is needed" also checks
out: `S` symmetric gives `M_1^T = \theta_0^T S^T \theta_0 = M_1`, and for a real
symmetric matrix `k^TM_1k \equiv 0 \iff M_1 = 0` by polarization. No second
condition is needed and none was added.

### 2. The OPTIONAL degenerate-members clause — DECLINED

**The review's optional text** (`review-r2.md` L222): after "on its members with
\(M_1\ne0\)", add *"(\(M_1\) vanishes exactly when \(Da^{T}w+w\,Da\) is
antisymmetric, and then \(P_1\) vanishes identically)"*. The review calls it
"more informative than the minimum and costs nothing, but it is **not** required
for accuracy and I do not require it."

**Decision: DECLINE.** Three reasons, the first of them substantive.

**(a) The snippet's descriptor is false as written.** Let `S := Da^Tw + w\,Da`.
Since `W = \mathrm{diag}(w)` is diagonal, `(Da^TW)^T = W^T Da = W Da`, so
`S^T = W Da + Da^T W = S`: **`S` is identically symmetric for every `Da`**, not
merely on the subvariety. Verified symbolically for a generic `Da`
(`check_optional_clause_349_r3.py` §1, and `verify_major1_349_r3.py` N1). A
matrix that is symmetric *and* antisymmetric is zero in characteristic 0, so
"`S` is antisymmetric" is **equivalent to `S = 0`** and can never describe a
nonzero skew matrix. Read naturally, the snippet tells the reader that a
symmetric object is antisymmetric. That would put a false statement into the
manuscript — the same failure class as round 1's MINOR-3 snippet, which the
review itself withdrew at L122 as false.

The **correct** equivalent is `W\,Da` antisymmetric, since `S = (W Da) + (W Da)^T`
is twice the symmetric part of `W Da`. That is exactly what the review's own
*finding* text says at L89 — *"\(\{Da:\ Da^Tw+w\,Da=0\}\) (equivalently \(WDa\)
antisymmetric, since \(W=\mathrm{diag}(w)\) is symmetric)"*. The finding is
right; the optional snippet names the wrong object. The two are 133 lines apart
in the same review, and the snippet is the one that would have been integrated.

**(b) The dimension claim is right and I confirmed it**, so the decline is not
about the substance of the clause. A symmetric 4×4 matrix has 10 independent
entries, so `S = 0` is 10 scalar equations on the 16 entries of `Da`, giving
`16 - 10 = 6`; and `Da = W^{-1}B` with `B` antisymmetric solves `S = 0`
identically in the 6 free entries of `B`, on which `W Da = B` *is* antisymmetric.
All four of these are checked (`check_optional_clause_349_r3.py` §4,
`verify_major1_349_r3.py` N2).

**(c) "and then `P_1` vanishes identically" is a claim the required action does
not ask for.** It is *true* — I verified it on seven members including an
interior point (§1, N3) — but it is strictly more than MAJOR 1's required
action, it was not verified by the review on anything but one explicit member,
and CLAUDE.md asks for "the smallest text that accurately records the result".
Installing it would also have required re-pinning and re-certificating a payload
whose only defect was an omitted hypothesis.

**Rejected alternative, recorded.** Install a *corrected* version of the clause,
e.g. *"(\(M_1\) vanishes exactly when \(W\,Da\) is antisymmetric, equivalently
when \(Da^{T}w+w\,Da=0\), and then \(P_1\) vanishes identically)"*. Rejected
because (i) the review explicitly does not require it, (ii) it enlarges the
payload's asserted content beyond a review-requested fix, and (iii) it would
need its own guard set and its own certificate. It remains available: if the
gatekeeper or the author wants it, the wording above is the correct form, the
verification is `verify_major1_349_r3.py` N2/N3, and installing it costs one
re-pin and one re-certification. I have **not** installed it, and no guard, pin
or byte of the delivered payload depends on it.

### 3. MINOR 1 — pack step 2 is ONE-SHOT (relabelled, and the rc=1 verified)

The review's finding: step 2 of the round-2 reproduction pack is labelled
"(idempotent)" with expected output "`FIX PASS`, '0 failure(s)'", but re-running
it on the delivered tree gives `AssertionError: a DIFFERENT backup already
exists: … (96f9c49f…) vs … (1578b8a6…)`, rc=1. `fix_major2.py` is a one-shot
repair whose step-0 guard deliberately refuses to clobber an auditable
`.vN.bak` with different bytes.

**Confirmed by reading and then by running.** `fix_major2.py` L105–120 asserts
`back == old` **before** writing anything. I ran it on the delivered tree with
the five relevant hashes recorded immediately before and immediately after:

```
1578b8a6… payload_src_349_r2.tex          96f9c49f… payload_src_349_r2.tex.v1.bak
8271a0bc… make_payload_349_r2.py          c612866f… make_payload_349_r2.py.v3.bak
a554e2d2… appH-spliced-349-r2.tex
```

`rc=1`, the `AssertionError` text matches the review's quote verbatim, and
`diff` of the two hash listings is **empty**: *no byte moved*. The guard fires
before any write, exactly as the review says. Recorded in
`output_fix_major2_rerun_349_r3.txt`.

**Action taken.** Pack step 2 is relabelled **ONE-SHOT** in §"Verification
scripts" below using the review's exact replacement block (`review-r2.md`
L226–237), including the restore-first precondition and the statement that steps
3–7 independently pin the effect. No manuscript effect; the review's required
action is "none for integration".

### 4. MINOR 2 — the §9 header count

Round 2's §9 header read "**Two** verification defects of my own" over **three**
bullets (L529, L540, L546). The review graded it an observation with no required
action and offered the reading "two verification defects plus one code defect
caught by a control".

**Action taken.** Round 2's §9 is not rewritten — it is a historical record of
round 2 and editing it would destroy the audit trail the review relies on. Round
3 carries its **own** §9 with an **explicit count that matches its list** (eight
defects, eight bullets), and states round 2's count discrepancy here so the
record is complete. This applies the lesson rather than repeating it.

### 5. Re-pinning SRC / INS / POST

All three pins move, as the review predicted ("the generator must be re-pinned
(SRC, INS, POST) and the certificate re-run, since the byte counts move").
Computed **twice, independently**: by the generator and by `pins_349_r3.py`,
which is read-only and cross-checks its splice against the generator's artefact
byte for byte. Both agree; `PINS PASS (0 failure(s))`.

| pin | round 2 | round 3 | delta |
|---|---|---|---|
| **SRC** `payload_src_349_r3.tex` | `1578b8a6d30bd450ba3282d01826ad19cd082b03`, 5,933 B, 102 LF | `d2157a941972b0d2395c44691fbd2f92b1ff2ea5`, **5,987 B**, 102 LF | **+54 B** |
| **INS** (`pk.to_crlf_payload` of SRC) | `40aa39a654a591100ba2af96d098264bdf4ad442`, 6,039 B, 104 CRLF | `35d724dfd8d13ebd42eecefef35e5cabd86dcbec`, **6,093 B**, 104 CRLF | **+54 B** |
| **PRE** (live `chapters/appH…`) | `dcab5d3544d8f5c7686ae089a3576b635382bc44`, 1,874,194 B, 11,808 CRLF | **unchanged** | 0 |
| **POST** | `a554e2d283fdae93faeba04b584f90852510503b`, 1,880,233 B, 11,912 CRLF | `09101be1b23e84a354baa252f0316096b93979b5`, **1,880,287 B**, 11,912 CRLF | **+54 B** |
| anchor | PRE offset 594713, PRE line 4492, 93 B, occurs once | **unchanged** | 0 |
| payload POST lines | 4492–4595 | **4492–4595** | 0 |

Arithmetic and identity checks, all from `output_pins_349_r3.txt`:

- `INS` arithmetic `5987 + 102 LF + 4 (the CRLF CRLF tail) = 6093`; INS ends
  `CRLF CRLF`; escape survival clean;
- `POST` arithmetic `1874194 + 6093 = 1880287`; slice-recomputed POST identical
  to `pk.splice_before` output;
- POST CRLF `11912 = 11808 + 104`; the PRE prefix is unmoved; POST contains the
  payload once and the anchor once;
- **deleting the payload slice from POST reproduces PRE byte for byte** — a pure
  insert, zero deletions;
- **the generator's `appH-spliced-349-r3.tex` is byte-identical to the
  independent splice** (1,880,287 B, `09101be1…`);
- the POST delta equals the SRC delta: **+54 B**.

Superseded round-3 drafts: none. No round-3 artefact was edited in place, so
there is no `.vN.bak` for round 3 and no superseded hash to quote. The
round-2 pins above are superseded by these and survive only as the round-2 files
themselves.

### 6. The full re-run: guards, pack, certificates

Every command is listed with its exact re-run line and expected invariant output
in the "Verification scripts" section. Summary of what came back:

**Generator** (`make_payload_349_r3.py`, derived from round 2's by `mk_gen_349_r3.py`
through asserted replacements, each stating its expected occurrence count):

```
SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)
package guards: 100 (69 req + 9 neg + 22 ban), injected controls fired: 31
REQ deletion controls: 69/69 fired
generator controls fired : 155
generator controls dead  : 0
fixed-length-8 variant on the same 33-byte corruption: MISSED
LIVE appH untouched: dcab5d3544d8f5c7686ae089a3576b635382bc44  1874194 B  11808 CRLF
POST arithmetic: 1874194 + 6093 = 1880287  OK; slice-recomputed POST identical
GENERATOR PASS
```

Round 2 for comparison: 96 guards (67 + 7 + 22), 29 injected controls, 67/67 REQ
deletion controls, 150 controls fired, 0 dead. The deltas are exactly the four
new guards and their controls.

**The four new guards, and why they are installed the way they are.**

- REQ `s4:separates-on-M1-nonzero-members` = `on its members with \(M_1\ne0\)`
- REQ `s4:ratio-unbounded-when-M1-nonzero` = `is unbounded whenever \(M_1\ne0\)`
- NEG `neg:s4-separates-unqualified` = regex `conclusions recorded above[.] There`
- NEG `neg:s4-ratio-unbounded-unqualified` = regex `is unbounded[.] The unboundedness`

The two NEG regexes are deliberately **backslash-free** (`[.]`, not `\.`). The
round-2 lesson recorded in `patch_349_r2_neg.py` is that a mis-escaped regex
installs a **dead** guard while its control still passes, because the control
tested a transcription of the pattern rather than the installed bytes. Both new
NEG controls report `ECTRL-FIRED`, and `mk_gen_349_r3.py` reads all four guards
**back out of the edited generator** and tests them against the actual round-3
bytes:

```
[OK] INSTALLED neg:s4-separates-unqualified misses the round-3 payload
[OK] INSTALLED neg:s4-ratio-unbounded-unqualified misses the round-3 payload
[OK] INSTALLED s4:separates-on-M1-nonzero-members matches the round-3 payload
[OK] INSTALLED s4:ratio-unbounded-when-M1-nonzero matches the round-3 payload
MKGEN PASS  (0 failure(s))
```

That is the C1 lesson applied proactively rather than repaired after the fact.

**Duplication guard.** Still the bounded adjacent-duplication guard with a
**varying** span (8..512), per the standing lesson that a fixed span misses the
historical 33-byte doubling. Three controls fire and the fixed-length-8 variant
**MISSES** the same 33-byte corruption, which is the recorded reason the span
varies.

**Mathematical pack** (`verify_349_r2.py`, **unchanged** — see "Source reading"
for why it is payload-independent):

```
checks / controls run : 88
failures              : 0
elapsed               : 258.5s
RESULT                : ALL CHECKS AND CONTROLS PASS
run_capped: rc=0 wall=261.2s
```

Round 2 recorded 129.5 s for the same 88 checks. The 2× wall-clock difference is
machine load, not a change: every group is uniformly slower (A 0.0→0.0, B
1.1→2.5, C 11.8→32.3, D 13.4→35.8, E 13.5→36.1, F 53.2→116.3, G 88.6→195.5, H
89.0→196.7), and the check and control **counts and every PASS/FAIL verdict are
identical**. Group G2's recorded output reproduces verbatim, including "NONZERO
(14/16 entries of `M_1` nonzero)" and "`S_1/\lambda_{min}(K_w) = 4.3870`".

**New pack** (`verify_major1_349_r3.py`): `VERIFY_MAJOR1 PASS`, 13 checks / 0
failures, 4 controls fired, 13.8 s.

**Certificates.** Both re-run on `appH-spliced-349-r3.tex` with **fresh**
out-of-repo scratch names (`cert349r3a`, `cert349r3b`), which the kit removes
(`scratch trees removed: True`).

| metric | round-2 baseline | round 3 cert 6a | round 3 cert 6b |
|---|---|---|---|
| spliced sha1 / size | `a554e2d2…`, 1,880,233 B | `09101be1…`, 1,880,287 B | same |
| `rc` sequence | `[0, 0, 0, 0]` | `[0, 0, 0, 0]` | `[0, 0, 0, 0]` |
| undefined citations / references / multiply defined | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| **Overfull hbox total** | 1 | **1** | **1** |
| **Overfull above 2.0 pt** | 0 | **0** | **0** |
| **max Overfull** | 0.245 pt | **0.245 pt** | **0.245 pt** |
| pages | 732 | **732** | **732** |
| `git diff --check` | rc=0, 0 lines | rc=0, 0 lines | rc=0, 0 lines |
| trailing-space control | rc=2 → FIRED | rc=2 → FIRED | rc=2 → FIRED |
| wall | 48.8 s / 38.8 s | 53.6 s | 59.3 s |

Cert 6a's probe list is round 2's seven probes **plus the two new phrases**:

```
probe 'on its members with': 1          <-- NEW, proves the qualifier compiled
probe 'is unbounded whenever': 1        <-- NEW, proves the qualifier compiled
probe 'concentration step': 4
probe 'without witnessing unboundedness': 1
probe 'five points are not a recorded limit': 1
probe 'frozen at a fixed value': 1
probe 'grows without bound whenever': 1
probe 'square integrable near': 1
probe 'PROGRAMME CONDITIONAL': 123
```

All seven round-2 counts reproduce exactly (4/1/1/1/1/1/123), and both new
probes fire at 1. Cert 6b keeps round 2's exact seven probes for comparability
and reproduces them exactly: **1/1/1/1/5/21/1**.

**Margin discipline, measured not assumed.** The review states at L220 that "the
longest new line is 76 characters". Measured against the actual bytes, the
longest line *touched by the revision* is **79 B** (payload line 89, up from
65 B); the other changed lines are 76, 78, 77, 71, 74 and 32 B. The payload's
file-wide maximum is **98 B** (line 1, the `\paragraph{…}` title) in both rounds
and is unchanged. So the review's conclusion is right — the margin budget is
unaffected — but its number is 3 B low. The certificate is the real gate and it
reports the same single 0.245 pt box as round 2. See §7.1.

### 7. Discrepancies found this task (reported, not defended)

The review's own standing rule, L120: *"a mis-citation in a frozen review is
reported, not defended."* Four items, none of them a finding against the
package, none of them affecting an integrated claim.

**7.1 The review's line-length figure is 3 B low.** `review-r2.md` L220 says
"longest new line is 76 characters". The longest changed line measures **79 B**.
All payload lines are ASCII (verified by the generator's hygiene guard), so bytes
and characters coincide. Effect: none — the file-wide maximum is 98 B and the
certificate reproduces round 2's Overfull numbers exactly. Reported so that a
later reader measuring 79 B does not think the payload drifted.

**7.2 The review attributes weights to the pack that the pack does not use.**
`review-r2.md` L91 says the gatekeeper built its counterexample "with the pack's
own weights \(w=(5/3,2,11/4,2/3)\)". The pack's weights are
`Wq = [1/2, 1, 3/2, 2]` (`verify_349_r2.py` L221), and `(5/3, 2, 11/4, 2/3)`
appears **nowhere** in this repository (a repo-wide grep for `Rational(11, 4)`
hits only `.venv` sympy tests). The gatekeeper's arithmetic is internally
consistent with *its* weights — `Da_01 = 1/(5/3) = 3/5` and `Da_10 = -1/2` — but
the attribution to the pack is wrong. Effect: none on the conclusion, since the
argument is weight-independent for any positive diagonal `W`; my own
counterexample uses the pack's weights and is stronger (§1).

**7.3 The review's optional-clause snippet mis-describes `S`.** Substantive;
§2. The review's *finding* text at L89 has it right (`W Da` antisymmetric); the
*snippet* at L222 names `Da^Tw + w\,Da`, which is identically symmetric. Had the
snippet been integrated as written, a false statement would have entered the
manuscript — the same species as the round-1 MINOR-3 snippet the review withdrew
at L122. **This is the ground for the DECLINE, and it is the one item of the
four with a concrete consequence.**

**7.4 My own round-2 record overstates the payload's label uses.** Round 2's
"Proposed changes" says the payload "adds three **uses**" of labels
(`ass:dictionary`, `def:rhoD`, `sec:ch17-done`). Measured on both rounds'
payloads, the payload contains `\ref{ass:dictionary}` once and
`\ref{def:rhoD}` once and **no** `\ref{sec:ch17-done}`: `sec:ch17-done` is
referenced by the **anchor** the payload is inserted before, which is pre-existing
348 text, not payload text. The payload adds **two** uses, defines **zero**
labels, and cites **nothing**. All three labels were re-verified to exist exactly
once this task: `ass:dictionary` at `chapters/ch03-matrix-action.tex:362`,
`def:rhoD` at `chapters/ch06-entanglement-equilibrium.tex:176`,
`sec:ch17-done` at `chapters/ch17-agenda.tex:711`. No duplicate is introduced and
`ban:new-label` enforces that. Corrected here rather than carried forward.

### 8. Diff summary against round 2

**Payload.** 103 lines in both rounds. Seven lines differ, all inside S4
(lines 78–90); lines **1–77 and 91–103 are byte-identical**. Delta **+54 B**.

| line | round 2 | round 3 | B |
|---|---|---|---|
| 78 | `…recorded above. There` | `…recorded above, on` | 79 → 76 |
| 79 | `\(P_1\) acts as the degree-two homogeneous multiplier …` | `its members with \(M_1\ne0\). There \(P_1\) acts …` | 77 → 78 |
| 80 | `unbounded on \(L^2\), while \(T_1\) is the scale-invariant multiplier` | `multiplier \(k^{T}M_1k\), hence is unbounded on \(L^2\), while \(T_1\) is the` | 69 → 77 |
| 81 | `\(\pi_1(k)/L(k)\), hence bounded, \(P_2\) is constant-coefficient so` | `scale-invariant multiplier \(\pi_1(k)/L(k)\), hence bounded, \(P_2\) is` | 68 → 71 |
| 82 | `\(Q_{vv}\) vanishes identically, and the criterion` | `constant-coefficient so \(Q_{vv}\) vanishes identically, and the criterion` | 50 → 74 |
| 89 | `\(P_1\) is unbounded. The unboundedness itself is supplied by the` | `\(P_1\) is unbounded whenever \(M_1\ne0\). The unboundedness itself is supplied` | 65 → **79** |
| 90 | `concentration step above.` | `by the concentration step above.` | 25 → 32 |

Lines 78–82 and 90 are pure **rewrap**: the review's NEW block reflows the whole
paragraph, so the two inserted phrases shift every following line. The content
change is exactly the two phrases, verified by deleting them from round 3 and
recovering the round-2 block byte for byte (§1).

**Generator.** `make_payload_349_r3.py`, derived from `make_payload_349_r2.py`
(35,284 B, `8271a0bc…`) by `mk_gen_349_r3.py` through **asserted** replacements,
each stating its expected occurrence count, with a pre-write teeth test. Changed:
the SRC pin and its line-count expectation; the S4 REQ/NEG guard tables; the
section-8 print label, which said "round-1 artefacts" while pinning round-2
artefacts; and three stale header/comment lines. The remaining `round-1` mentions
(generator lines 31, 34, 470, 471, 529, 532) are **legitimate** — they are NEG
table comments describing historical round-1 wording that must stay absent — and
were left alone deliberately. `MKGEN PASS`, 92 `[OK]`, 0 failures.

**Mathematics.** `verify_349_r2.py` is **byte-unchanged** (`75d0918d…`, 63,031 B,
1,219 lines) and re-runs to the same 88 checks / 0 failures. `diag_349_e5.py` is
unchanged and re-runs to `failures 0`, max EXP-route residual `7.546e-06`,
two-route gap `1.944e-12` — every number identical to round 2.

**New this round.** `mk_payload_349_r3.py`, `payload_src_349_r3.tex`,
`check_optional_clause_349_r3.py`, `mk_gen_349_r3.py`, `make_payload_349_r3.py`,
`pins_349_r3.py`, `verify_major1_349_r3.py`, `appH-spliced-349-r3.tex`, and eight
output logs.

**Not changed.** `chapters/`, `bib/`, `scripts/`, `MILESTONE.md`, `reports/`,
`namcg-book7.tex`, and every round-1 and round-2 artefact in this folder.

### 9. Eight verification defects of my own this round

Recorded because they are the same failure classes the round-2 review and the
standing lessons name, and because the gatekeeper should know which controls
caught them. The count in this header matches the number of bullets below.

1. **A tautological self-check.** My first `mk_payload_349_r3.py` pinned the
   review by sha1 with `note(sha1(rev.encode(…)) == "6e003091"[:0] + sha1(rev.encode(…)))`
   — a comparison of an object with itself, which can never fail. **Caught by
   reading.** Fixed by pinning the real prefix `6e003091` and the 245-line count.
   This is the round-2 §9 bullet-2 class in a new disguise.
2. **A wrong expectation about a digit-run count.** The same script asserted the
   payload's digit-run count was *unchanged* from round 2. The two insertions
   legitimately add four structural digit runs (`M_1\ne0` twice). **Caught by a
   FAIL.** Replaced with a precise teeth check: round 2 = 83 runs (matching the
   83 recorded in `review-r2.md`), round 3 = 87, delta exactly `{'0': 2, '1': 2}`.
3. **Asserting `S + S^T == 0` for a symmetric `S`.** In my first
   `check_optional_clause_349_r3.py`. `S` is symmetric, so `S + S^T = 2S`, not 0.
   **Caught by a FAIL.** Replaced with `S + S^T == 2*S`. The bug was in my
   *check*, not in the conclusion — and noticing it is what produced §2's reason
   (a), since the correct identity is exactly the symmetry argument.
4. **A skew count with inverted message logic.** The same script counted `skew`
   as pairs where `WDa[i,j] + WDa[j,i] == 0` identically (which is 0 for symbolic
   `Da`) yet asserted `skew == 6`, with the pass/fail message backwards.
   **Caught by reading.** Rewritten to assert that none of the 6 skew
   combinations vanishes identically, i.e. that they are genuine constraints.
5. **A second writer racing the generator.** My first `pins_349_r3.py` wrote
   `appH-spliced-349-r3.tex` itself, the same path the generator writes. Two
   writers on one artefact is how an unauditable byte gets in. **Caught by design
   review before it ran.** Rewritten read-only, with a byte-identity
   cross-check against the generator's output instead of a competing write.
6. **An ASCII guard that failed on a deliberate injected control.**
   `mk_gen_349_r3.py` asserted "the generator is ASCII". Round 2's generator
   legitimately carries 2 non-ASCII bytes at line 140 — the `"obstruction\xc3\xa9"`
   injected control that proves the source-ASCII hygiene guard has teeth.
   **Caught by a FAIL.** Fixed by comparing the non-ASCII byte **sets** across
   rounds instead of asserting emptiness: round 2 carries `[169, 195]`, round 3
   carries `[169, 195]`, so no new non-ASCII was introduced.
7. **A stale label in derived code.** The section-8 print of the derived
   generator said "round-1 artefacts" while pinning round-2 artefacts, and three
   header/comment lines still described round 1. **Caught by a grep.** Fixed by
   targeted asserted replacements; the self-check was narrowed to the specific
   section-8 strings rather than a blanket `round-1` ban, because four remaining
   mentions are legitimate NEG-table comments (§8).
8. **A 3-D `sp.Matrix` in a rank computation.** `verify_major1_349_r3.py` built
   `sp.Matrix([[[…]]])`, which sympy flags as a deprecated non-Expr container and
   which then failed with `ValueError: too many values to unpack` on 3-index
   access. **Caught by a FAIL.** Replaced by filling a `6×16` matrix directly.
   The rank result (6) is unchanged.

Items 1, 4, 5 and 7 were caught by reading or review rather than by a control.
That is worth stating plainly: four of my eight defects this round would have
shipped green.

### 10. Comparison with the original target

The original target is a derivation of `ass:dictionary` (Hilbert space, Weyl
map, continuum limit, error at each order in `Θ`, Presentation-A carrier) **or**
a re-derivation of the other critical-path chains without it. Round 3 delivers
**neither**, and was never scoped to. It repairs one false universal claim inside
an unintegrated paragraph so that the paragraph, when integrated, asserts only
what its own pack proves.

What that is worth: the paragraph's fourth statement now separates the two
conclusions on exactly the set on which the separation holds, and the degenerate
6-dimensional set on which it fails is now *identified* rather than silently
included. That removes a latent inconsistency between the payload and pack G2 —
the payload was **weaker than its own verified statement**, which is the review's
decisive point at L95 — and it removes a route by which a later reader could have
inferred unboundedness on the whole affine subclass. It closes no missing step.

---

## Claim classification

| claim | class |
|---|---|
| The review's corrected S4 block, sliced from `review-r2.md` L205–217 and installed verbatim; the OLD block occurs exactly once in the round-2 source; deleting the two inserted phrases recovers the OLD block byte for byte | **established** (mechanical, re-runnable) |
| `S = Da^Tw + w\,Da` is identically symmetric for every `Da`, because `W` is diagonal | **established** (symbolic identity, generic `Da`; N1) |
| `S = 0` is equivalent to `W\,Da` antisymmetric, and "S antisymmetric" is equivalent to `S = 0` | **established** (N1, N2b; `check_optional_clause` §2–3) |
| `\{Da : S = 0\}` is a 6-dimensional linear subspace (`16 - 10`), contains `Da = 0`, and is parametrised exactly by `Da = W^{-1}B`, `B` antisymmetric | **established** (N2, rank 6 of an explicit 6×16 matrix) |
| On every member of that subvariety the raw-Moyal `P_1` is the zero differential operator (`q_1 = 0` 16/16, `r_1 = 0` 4/4, `s_1 = 0`) and annihilates a degree-3 test field | **established** (N3, seven members including an interior point, computed from the raw Moyal product) |
| Off the subvariety `S`, `M_1` and `P_1` are nonzero again (two rational perturbations) | **established** (N4) — this is a *teeth* check, not a claim about all off-subvariety dressings |
| `M_1 \ne 0 \iff \pi_1 \not\equiv 0` on the affine subclass, so no second condition is needed | **established** (review L182; `M_1` symmetric since `S` is, and `k^TMk \equiv 0 \iff M = 0` for real symmetric `M` by polarization) |
| Round-2's unqualified sentence was false over the declared class | **established** (follows from N3; the review's MAJOR 1, independently confirmed) |
| The payload's file-wide longest line is 98 B and the longest changed line is 79 B | **established** (measured on the bytes) |
| The compile certificate reproduces round 2's margin and page numbers | **established** (cert 6a/6b, both `CERT PASS`) |
| `M_1` is the recorded object at appH L4394 and `P_1` acts on plane waves as `k^TM_1k` at appH L4398–4399 | **established corpus datum** (re-verified by pack G1 on re-run; not new) |
| The optional degenerate-members clause would be *informative* if installed in corrected form | **conjecture about editorial value** — no mathematical content beyond N2/N3, and not installed |
| The DECLINE of the optional clause is the right editorial call | **judgement**, stated with its reasons in §2 so the gatekeeper can overrule it |
| The weights `(5/3, 2, 11/4, 2/3)` are not the pack's | **established** (repo-wide grep; pack L221) — an observation about the review's record, not about the mathematics |
| Everything in §"Remaining open step" | **unresolved** — unchanged from round 2 |

No claim in this proposal is a fit, a phenomenological input or a supplied
premise. No new assumption is introduced: `M_1\ne0` is the pack's own
`nzM1 > 0` assertion and appH L4394's recorded object, exactly as the review
says at L97.

---

## Proposed changes

### File 1 (the only manuscript change): `chapters/appH-microscopic-proofs.tex`

**Operation: a pure insertion before an anchor. No existing sentence, equation or
label is replaced, removed or reworded. Zero deletions.** Identical in form to
round 2; only the inserted bytes differ.

- **Anchor (93 B, occurs exactly once, PRE offset 594713, PRE line 4492, POST
  line 4596, preceded by a CRLF blank line):**

```
\paragraph{Missing step.}
Either route of the Problem~A item of Section~\ref{sec:ch17-done}:
```

  The two-line form is **necessary**: the generator's control `the two-line
  anchor is necessary: the one-line form is ambiguous` fires, and `anchor pin
  rejects a doubled anchor` (control reports "anchor occurs 2 times") and
  `anchor pin rejects a one-byte deletion elsewhere` (control reports offset
  594712) both fire.
- **Insertion point:** immediately before the anchor, i.e. at the end of 348's
  integrated state-clause paragraph block and its denials/closer (appH
  L4366–4491 in PRE numbering), so the new paragraph becomes the last
  operator-side paragraph before the `Missing step.` record. This is the
  convention the seven existing closers follow.
- **Payload:** `payload_src_349_r3.tex`, **5,987 B** source (LF), sha1
  `d2157a941972b0d2395c44691fbd2f92b1ff2ea5`, normalised to CRLF and given the
  trailing `CRLF CRLF` blank-line join by `pk.to_crlf_payload` →
  **INS 6,093 B, sha1 `35d724dfd8d13ebd42eecefef35e5cabd86dcbec`, 104 CRLF**.
- **POST:** `PRE 1,874,194 + INS 6,093 = 1,880,287 B`, sha1
  `09101be1b23e84a354baa252f0316096b93979b5`, 11,912 CRLF, **0 deletions**;
  slice-recomputed POST identical to `pk.splice_before` output; deleting the
  payload slice from POST reproduces PRE **byte for byte**; payload occupies
  **POST lines 4492–4595**, anchor at **POST line 4596**.
- **Spliced file for the certificate:**
  `proposals/349-operator-side-link-state-clause/appH-spliced-349-r3.tex`
  (1,880,287 B, `09101be1…`), byte-identical to the independent splice computed
  by `pins_349_r3.py`. No `.vN.bak` exists for round 3: nothing was edited in
  place.
- **Round-2 artefacts are superseded, not deleted.** `payload_src_349_r2.tex`
  (`1578b8a6…`, 5,933 B), `appH-spliced-349-r2.tex` (`a554e2d2…`, 1,880,233 B)
  and the two `.vN.bak` files (`96f9c49f…`, `c612866f…`) all remain in the
  folder with their hashes unchanged, verified before and after the `fix_major2.py`
  run in §3. Anything quoting the round-2 pins is quoting the superseded draft.

**Labels.** The payload adds **no** `\label` (`ban:new-label` enforces this, and
its injection control fires) and **no** `\cite` (`ban:cite`). It contains
**two** `\ref` uses — `ass:dictionary` once and `def:rhoD` once — and **zero**
references to `sec:ch17-done`, which is referenced by the pre-existing anchor
text instead. This corrects round 2's "three uses" (see §7.4). All three labels
were re-verified this task to be defined exactly once:
`ass:dictionary` at `chapters/ch03-matrix-action.tex:362`, `def:rhoD` at
`chapters/ch06-entanglement-equilibrium.tex:176`, `sec:ch17-done` at
`chapters/ch17-agenda.tex:711`. No duplicate label is introduced.

**Stale passages elsewhere.** None. The payload is an insert; no existing
sentence is superseded by it, and round 3 supersedes round 2's payload entirely
(rounds 1 and 2 were never integrated). The integrator must splice
`payload_src_349_r3.tex` and must **not** splice any round-1 or round-2 payload.

**The full round-3 payload text** (LF source; the integrator's kit normalises to
CRLF). The seven lines changed from round 2 are 78–82, 89 and 90.

```latex
\paragraph{The operator-side link: the concentration step derived, and the obstruction relocated.}
This paragraph supplies the operator-level step that the obstruction paragraph
above records through a measured ratio, and relocates the obstruction. The class
is the constant-\(\theta_0\) Darboux class on the Euclidean section with weights
\(w\) and \(\xi=1\), a dressing \(a\) of degree at most two in the chart
coordinate \(y\), the reduction of the label-indexed operators recorded above to
a single scalar field, with that index frozen at a fixed value, and symbols
whose Fourier transform vanishes at the origin.

First, the Moyal commutator truncates exactly. For \(\deg a\le2\),
\[
  [a^l,\phi]_\star=\mathrm i\,\theta_0^{mn}(\partial_ma^l)(\partial_n\phi),
  \qquad
  [y^l,\phi]_\star=\mathrm i\,\theta_0^{ln}\partial_n\phi ,
\]
the second on the whole symbol algebra: the even Moyal orders cancel in a
commutator, the odd ones double, and the \(n\ge3\) terms of a quadratic \(a\)
vanish. The truncation fails at cubic degree, where the \(n=3\) term survives.
Hence \(\mathrm{ad}_{y^l}\) is the constant-coefficient first-order operator
\(\mathrm i\theta_0^{ln}\partial_n\), and \(P_0=\sum_lw_l\,\mathrm{ad}^2_{y^l}\)
is a constant-coefficient second-order differential operator with symbol
\(L(k)=k^{T}K_wk\); \(P_1\) and \(P_2\) are second-order differential operators
with no higher order appearing over the declared class, and on the checked
family the coefficients of \(P_1\) are affine in \(y\) and those of \(P_2\) at
most quadratic in \(y\).

Second, the concentration step. Write \(\phi_t(y)=\phi(y-tv)\), let
\(q_{bn}\), \(r_b\) and \(s\) denote the coefficients of \(P_1\) as a
second-order differential operator, and set
\[
  D_v=\sum_{bn}(\partial_vq_{bn})\,\partial_b\partial_n
      +\sum_b(\partial_vr_b)\,\partial_b ,
\]
a constant-coefficient second-order operator, because the coefficients of
\(P_1\) are affine. Then, exactly, and with no inequality beyond the triangle
inequality,
\[
  P_1\phi_t=\bigl(P_1\phi+t\,D_v\phi\bigr)_t .
\]
The term \(D_v\phi\) must be shifted together with \(\phi\): the unshifted form
\(P_1\phi_t=t\,D_v\phi+(P_1\phi)_t\) is false whenever \(D_v\phi\) is
non-constant. Since \(\|\phi_t\|=\|\phi\|\),
\[
  \|P_1\phi_t\|\ \ge\ t\,\|D_v\phi\|-\|P_1\phi\| ,
\]
so \(P_1\) is unbounded on \(L^2\) whenever \(D_v\phi\ne0\), at a rate linear
in \(t\). This is the concentration step, derived rather than measured.

Third, the obstruction sits on the composition, not on \(P_1\) alone. The
symbol of \(P_0^{-1}\) is \(1/L(k)\), which is \(y\)-independent, so every term
of the composition beyond the pointwise product \(\sigma_{P_1}/L\) carries a
\(y\)-derivative of \(1/L\) and vanishes; \(P_0^{-1}\) is therefore a Fourier
multiplier and commutes with translation. Hence \(T_1=P_0^{-1}P_1\) obeys
\[
  T_1\phi_t=\bigl(T_1\phi+t\,P_0^{-1}D_v\phi\bigr)_t ,
\]
and the identity holds in \(L^2\), not merely formally: the integrals of
\(P_1\phi\) and of \(D_v\phi\) both vanish, so \(1/L\) applied to either is
square integrable near \(k=0\) in four dimensions. \(T_1\) is unbounded on the
zero-mode subspace whenever \(D_v\phi\ne0\); on the affine subclass \(D_v\)
vanishes identically and \(T_1\) is bounded, as the fourth statement records.
Moreover \(P_0\phi_t=(P_0\phi)_t\) freezes the denominator, so the ratio of
\(\|P_1\phi_t\|\) to \(\|P_0\phi_t\|\) grows without bound whenever
\(D_v\phi\ne0\): \(P_1\) admits no finite relative bound, and the
relative-boundedness hypothesis on which analytic perturbation theory about
\(P_0+\epsilon P_1+\epsilon^2P_2\) would rest is unavailable for this
decomposition. The \(P_2\) contribution enters the same family one order
higher,
\[
  P_2\phi_t=\bigl(P_2\phi+t\,D_v^{(2)}\phi+\tfrac{t^{2}}{2}\,Q_{vv}\phi\bigr)_t ,
\]
where \(D_v^{(2)}\) is the operator \(D_v\) built from the coefficients of
\(P_2\), and \(Q_{vv}=\sum_{bn}(\partial_v^{2}q^{(2)}_{bn})\,\partial_b\partial_n\)
is constant-coefficient; whenever \(Q_{vv}\phi\ne0\) the operator-norm Neumann
criterion fails for every \(\epsilon\ne0\), that criterion being sufficient and
not necessary, so its failure is not a divergence statement.

Fourth, the affine subclass separates the two conclusions recorded above, on
its members with \(M_1\ne0\). There \(P_1\) acts as the degree-two homogeneous
multiplier \(k^{T}M_1k\), hence is unbounded on \(L^2\), while \(T_1\) is the
scale-invariant multiplier \(\pi_1(k)/L(k)\), hence bounded, \(P_2\) is
constant-coefficient so \(Q_{vv}\) vanishes identically, and the criterion
\(\epsilon S_1+\epsilon^2S_2<\lambda_{\min}(K_w)\) is available. Unboundedness
of \(P_1\) on \(L^2\) therefore neither follows from nor implies unavailability
of the operator-norm Neumann criterion. The five measured ratios recorded in
the obstruction paragraph above witness the \(y\)-dependence of the
coefficients without witnessing unboundedness: five points are not a
recorded limit, and on the affine subclass the ratio is constant while
\(P_1\) is unbounded whenever \(M_1\ne0\). The unboundedness itself is supplied
by the concentration step above.

These are statements within the class named above, for dressings of degree at
most two, on that scalar reduction, and on symbols whose Fourier transform
vanishes at the origin. They do not derive
Assumption~\ref{ass:dictionary}; they do not construct the Presentation-A
algebra or the algebraic inclusion generated by \(K_0\); they do not supply the
reduced state or the modular Hamiltonian of Definition~\ref{def:rhoD}; they do
not address the identification sub-problem; they do not extend the centre
beyond first order; no Lorentzian section is treated. The relative-bound
statement rules out one route to the resolvent series and establishes no
other; the bounded-geometry relaxation named above remains open. This
operator-side paragraph leaves Problem~A OPEN, CRITICAL PATH for the
matrix-derived label, and its completion PROGRAMME CONDITIONAL.
```

---

## Verification scripts

All scripts live in `proposals/349-operator-side-link-state-clause/`. Run from
the repository root `C:/Users/redgi/Projects/namcg-lab@gpu`. Every command is
wrapped in `scripts/run_capped.py`, whose outer `timeout` is at or below the
10-minute cap; it prints `run_capped: rc=N wall=Ns` and exits 124 on a cap. No
computation was left running in the background at the end of this task.

```
# 0. payload kit self-test
python -I -W ignore scripts/run_capped.py --timeout 240 -- python -I -W ignore scripts/payload_kit.py selftest
#   expect: SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)

# 1. NEG-guard repair (idempotent)
python -I -W ignore scripts/run_capped.py --timeout 240 -- python -I -W ignore proposals/349-operator-side-link-state-clause/patch_349_r2_neg.py
#   expect: PATCH PASS (no byte moved; already applied); 7x "C1 CTRL OK",
#   3x "C2 CTRL OK", "C2b CTRL OK", "C3 CTRL OK"

# 2. MAJOR-2 fidelity repair (ONE-SHOT)
python -I -W ignore scripts/run_capped.py --timeout 240 -- python -I -W ignore proposals/349-operator-side-link-state-clause/fix_major2.py
#   ONE-SHOT. On the delivered tree payload_src_349_r2.tex is the POST-fix
#   bytes 1578b8a6... while .v1.bak holds the pre-fix draft 96f9c49f..., so the
#   step-0 backup guard fires and the script exits rc=1 with an AssertionError.
#   That is correct behaviour, not a broken package: it refuses to clobber an
#   auditable backup. To re-run, first restore payload_src_349_r2.tex from
#   .v1.bak and make_payload_349_r2.py from .v3.bak, then execute; expect
#   "FIX PASS", "0 failure(s)", and
#   "POST LINE pins unchanged: payload 4492-4595, anchor 4596".
#   The effect of this step is independently pinned by steps 3-7, which
#   reproduce SRC/INS/POST and verify_349_r2.py from the delivered bytes.
#   ROUND-3 OBSERVATION: I executed it as printed and recorded the five relevant
#   hashes immediately before and after (output_fix_major2_rerun_349_r3.txt).
#   rc=1, the AssertionError text matches review-r2.md L103 verbatim, and the
#   before/after hash listing diffs EMPTY: the guard asserts before writing and
#   no byte moved.

# 3. payload builder: slices the review's OLD/NEW blocks, never retypes them
python -I -W ignore scripts/run_capped.py --timeout 240 -- python -I -W ignore proposals/349-operator-side-link-state-clause/mk_payload_349_r3.py
#   expect: MK PASS (0 failure(s)); "byte arithmetic: 5933 - 883 + 937 = 5987";
#   "round 2 carries 83 digit runs (review-r2.md records 83)";
#   "round 3 carries 87 digit runs ... delta {'0': 2, '1': 2}";
#   "SRC_r3 d2157a941972b0d2395c44691fbd2f92b1ff2ea5  5987 B  102 LF"

# 3b. the optional-clause algebra (the ground for the DECLINE, section 2)
python -I -W ignore scripts/run_capped.py --timeout 240 -- python -I -W ignore proposals/349-operator-side-link-state-clause/check_optional_clause_349_r3.py
#   expect: CHECK PASS (0 failure(s)); "S - S^T = 0 IDENTICALLY";
#   "'S antisymmetric' <=> 'S = 0'"; "the L222 descriptor ... mis-describes S
#   as a skew matrix.  The correct skew object is W Da (review L89)"

# 4. generator builder: derives make_payload_349_r3.py from round 2 by asserted
#    replacements, then reads the four new guards BACK OUT of the edited file
python -I -W ignore scripts/run_capped.py --timeout 240 -- python -I -W ignore proposals/349-operator-side-link-state-clause/mk_gen_349_r3.py
#   expect: MKGEN PASS (0 failure(s)), 92 [OK]; in particular the four lines
#   "INSTALLED neg:s4-separates-unqualified misses the round-3 payload",
#   "INSTALLED neg:s4-ratio-unbounded-unqualified misses the round-3 payload",
#   "INSTALLED s4:separates-on-M1-nonzero-members matches the round-3 payload",
#   "INSTALLED s4:ratio-unbounded-when-M1-nonzero matches the round-3 payload"

# 5. generator
python -I -W ignore scripts/run_capped.py --timeout 240 -- python -I -W ignore proposals/349-operator-side-link-state-clause/make_payload_349_r3.py
#   expect: GENERATOR PASS
#   SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)
#   SRC   d2157a941972b0d2395c44691fbd2f92b1ff2ea5  5987 B  102 LF  OK
#   INS   35d724dfd8d13ebd42eecefef35e5cabd86dcbec  6093 B  104 CRLF
#   "POST arithmetic: 1874194 + 6093 = 1880287  OK; slice-recomputed POST identical"
#   "POST pin OK (09101be1b23e84a354baa252f0316096b93979b5, 1880287 B, 11912 CRLF);
#    payload at POST lines 4492-4595, anchor at POST line 4596"
#   "package guards: 100 (69 req + 9 neg + 22 ban), injected controls fired: 31"
#   "REQ deletion controls: 69/69 fired"
#   "fixed-length-8 variant on the same 33-byte corruption: MISSED"
#   "generator controls fired : 155" / "generator controls dead  : 0"
#   "LIVE appH untouched: dcab5d3544d8f5c7686ae089a3576b635382bc44  1874194 B  11808 CRLF"

# 5b. independent read-only recomputation of every pin, plus a byte-identity
#     cross-check against the generator's spliced artefact
python -I -W ignore scripts/run_capped.py --timeout 240 -- python -I -W ignore proposals/349-operator-side-link-state-clause/pins_349_r3.py
#   expect: PINS PASS (0 failure(s));
#   "PRE dcab5d3544d8f5c7686ae089a3576b635382bc44  1874194 B  11808 CRLF";
#   "anchor offset 594713 (round 2 pinned 594713)"; "anchor line 4492";
#   "INS arithmetic: 5987 + 102 LF + 4 (the CRLF CRLF tail) = 6093";
#   "deleting the payload slice from POST reproduces PRE BYTE FOR BYTE
#    (a pure insert, zero deletions)";
#   "the generator's appH-spliced-349-r3.tex is BYTE-IDENTICAL to this
#    independent splice (1880287 B, sha1 09101be1b23e84a354baa252f0316096b93979b5)"

# 5c. NEW: independent re-verification of the review's MAJOR 1 from the raw
#     Moyal product (the necessity of the M_1 != 0 qualifier)
python -I -W ignore scripts/run_capped.py --timeout 540 -- python -I -W ignore proposals/349-operator-side-link-state-clause/verify_major1_349_r3.py
#   expect: VERIFY_MAJOR1 PASS; "checks run: 13   failures: 0"; 4 CTRL FIRED;
#   N3: all 7 subvariety members "M1 nonzero 0/16, P1 coeffs nonzero 0,
#   P1(phi_t)=0: True"; N3b contrast "M_1 nonzero on 14/16 ... 14 nonzero
#   coefficients" (matches pack G2's recorded 14/16); N4 teeth 1/16 and 2/16

# 6. the mathematical pack, UNCHANGED from round 2 (payload-independent; see
#    "Source reading").  ~130 s on an idle machine, ~260 s under load.
python -I -W ignore scripts/run_capped.py --timeout 560 -- python -I -W ignore proposals/349-operator-side-link-state-clause/verify_349_r2.py
#   expect: "checks / controls run : 88", "failures : 0",
#   "RESULT : ALL CHECKS AND CONTROLS PASS", rc=0

# 6a. out-of-repo compile certificate.  Use a FRESH scratch directory name
#     outside the repository; the kit removes it and reports
#     "scratch trees removed: True".
python -I -W ignore scripts/run_capped.py --timeout 560 -- python -I -W ignore scripts/payload_kit.py cert "C:/Users/redgi/AppData/Local/Temp/cert349r3a" chapters/appH-microscopic-proofs.tex=proposals/349-operator-side-link-state-clause/appH-spliced-349-r3.tex --probe "on its members with" --probe "is unbounded whenever" --probe "concentration step" --probe "without witnessing unboundedness" --probe "five points are not a recorded limit" --probe "frozen at a fixed value" --probe "grows without bound whenever" --probe "square integrable near" --probe "PROGRAMME CONDITIONAL"
#   expect: CERT PASS; "09101be1b23e84a354baa252f0316096b93979b5
#   chapters/appH-microscopic-proofs.tex (1880287 B)"; "rc=[0, 0, 0, 0]";
#   "undefined citations: 0, undefined references: 0, multiply defined: 0";
#   "Overfull hbox: total 1, > 2.0pt 0, max 0.245pt"; "732 pages";
#   probes 1/1/4/1/1/1/1/1/123;
#   "git diff --check rc=0, 0 lines"; trailing-space control "rc=2 -> FIRED"

# 6b. second certificate, round 2's exact probe list, for comparability
python -I -W ignore scripts/run_capped.py --timeout 560 -- python -I -W ignore scripts/payload_kit.py cert "C:/Users/redgi/AppData/Local/Temp/cert349r3b" chapters/appH-microscopic-proofs.tex=proposals/349-operator-side-link-state-clause/appH-spliced-349-r3.tex --probe "derived rather than measured" --probe "five measured ratios" --probe "affine subclass separates" --probe "no higher order appearing" --probe "paragraph leaves Problem" --probe "vanishes identically" --probe "constant-coefficient so"
#   expect: CERT PASS; same sha1/size/Overfull/pages; probes 1/1/1/1/5/21/1
#   (identical to round 2's cert 6b)

# 7. Lemma B two-route diagnostic, unchanged.  ~86 s idle, ~146 s under load.
python -I -W ignore scripts/run_capped.py --timeout 560 -- python -I -W ignore proposals/349-operator-side-link-state-clause/diag_349_e5.py
#   expect: "failures 0"; "max EXP-route residual : 7.546e-06";
#   "[PASS] the two independent evaluation routes agree ... max gap 1.944e-12"
```

**Reproduction pack — invariants, not just green lines.** The load-bearing
identities a gatekeeper should re-derive rather than trust:

1. `S^T = S` for every `Da` when `W` is diagonal (one line of index algebra);
2. `S = (W Da) + (W Da)^T`, so `S = 0 \iff W Da` antisymmetric;
3. `\dim\{Da : S = 0\} = 16 - 10 = 6`, with `Da = W^{-1}B` an exact
   parametrisation;
4. on `S = 0`, `M_1 = \theta_0^T S \theta_0 = 0` and hence the plane-wave
   multiplier `k^TM_1k \equiv 0`; and `P_1 \equiv 0` as a differential operator
   (this is the one that needs the raw Moyal product, and it is N3);
5. `k^TM_1k` homogeneous of degree 2 with `M_1 \ne 0` is unbounded on `L^2`,
   while `\pi_1(k)/L(k)` is scale invariant and bounded (pack G2/G3, unchanged);
6. `1874194 + 6093 = 1880287` and `11808 + 104 = 11912`.

**Mechanics-only caveat, stated plainly.** The kit checks mechanics: parameter
coverage, off-default values, byte accounting, compile. Counterexample teeth for
the *mathematics* are my job and are installed as `CTRL FIRED` / `ECTRL-FIRED` /
`REQ deletion controls` lines inside `verify_349_r2.py`,
`verify_major1_349_r3.py` and `make_payload_349_r3.py`; the gatekeeper should
re-derive the central identities rather than trust the green lines.

**Capped or dropped runs: none.** Every computation above completed under its
cap with `rc=0`, except pack step 2, which exits `rc=1` **by design** and is
documented as such. No run was split, replaced or abandoned. The two long runs
(the mathematical pack at 261 s and the diagnostic at 146 s) ran inside the
560 s cap; no background work remains.

---

## Decisions Taken

Routine choices that change no status, priority, completion label, Chapter 17
scope, critical-path set or core assumption. All decided in favour of the NAMCG
infrared derivation and the full-GR (matrix-derived) derivation. The review's
only flag was `RESEARCHER-DECISION`, discharged by D-R3-1 below; no flag is left
open and nothing is deferred to the author.

- **D-R3-1 (the `RESEARCHER-DECISION`). DECLINE the review's optional
  degenerate-members clause.** Reason: the snippet's descriptor names
  `Da^Tw + w\,Da`, which is **identically symmetric**, so as written it asserts
  that a symmetric matrix is antisymmetric. The correct skew object is `W\,Da`,
  which is what the review's own finding text at L89 says. Installing the snippet
  would put a false statement into the manuscript — the same failure class as the
  round-1 MINOR-3 snippet the review withdrew at L122. Rejected alternatives:
  (i) install it verbatim as the review wrote it — rejected because it is false;
  (ii) install a corrected version using `W\,Da` — rejected because the review
  explicitly does not require it, it exceeds MAJOR 1's required action, and it
  would need its own guards and certificate; the corrected wording is recorded in
  §2 so the gatekeeper or author can overrule at no cost beyond one re-pin and
  one re-certification; (iii) stay silent about the decline — rejected because a
  silent omission of an offered option is how a reviewer's finding gets lost.
- **D-R3-2. Slice the corrected snippet from `review-r2.md` rather than retype
  it.** Reason: the dispatch and the review both specify the review's `\ne0`
  form, and a retype invites exactly the drift the round-1/round-2 record is
  full of. The builder asserts the OLD block occurs once, that both blocks are 13
  lines, that `\ne0` appears twice and `\neq` zero times, and that deleting the
  two inserted phrases recovers the OLD block byte for byte. Rejected
  alternative: hand-edit `payload_src_349_r2.tex` in place — rejected because it
  destroys the auditable round-2 bytes and the round-2 pins.
- **D-R3-3. Re-verify MAJOR 1 independently rather than accepting the review's
  verification.** Reason: "re-verify each of the review's three findings" is an
  explicit requirement, and a wording fix whose necessity I have not derived
  myself would be an unverified transcription. My construction is deliberately
  **stronger** than the review's: the pack's own weights and a full antisymmetric
  `B`, so the counterexample is an interior point of the declared class with all
  four components nonconstant, and it is checked on seven members rather than
  one. Rejected alternative: re-run only the review's `indep4.py` — it was a
  throwaway script, is not in the repository, and cannot be re-run by the
  gatekeeper.
- **D-R3-4. Leave `verify_349_r2.py` byte-unchanged and re-run it as a regression
  check.** Reason: it never opens the payload source (verified by grep), so the
  revision cannot invalidate it, and rebuilding it would churn a 63 KB pinned
  artefact for no gain. Rejected alternative: fork it to `verify_349_r3.py` —
  rejected because a fork of identical bytes is a duplicate pin, not evidence.
  The *new* wording is covered by the separate `verify_major1_349_r3.py`.
- **D-R3-5. Make `pins_349_r3.py` read-only with a byte-identity cross-check
  instead of a second splice.** Reason: two writers on one artefact path is how
  an unauditable byte gets in (§9, item 5). The cross-check is strictly stronger
  than a competing write: it proves the generator's output and an independent
  splice agree, which a rewrite cannot.
- **D-R3-6. Install the NEG guards with backslash-free regexes (`[.]`, not `\.`)
  and read them back out of the edited generator before testing.** Reason: the
  round-2 dead-guard lesson is that a mis-escaped regex installs a dead guard
  whose control still passes, because the control tested a transcription. Both
  new NEG controls report `ECTRL-FIRED` and `mk_gen_349_r3.py` tests the
  installed bytes. Rejected alternative: copy round 2's control style — that is
  the style that failed.
- **D-R3-7. Do not rewrite round 2's §9; give round 3 its own §9 with a matching
  count and record round 2's discrepancy here.** Reason: round 2's §9 is a
  historical record the review quotes by line number; editing it would break the
  audit trail MINOR 2 is about. MINOR 2's required action is "none", so the
  correct response is to apply the lesson forward.
- **D-R3-8. Report the four discrepancies in §7 rather than absorbing them.**
  Reason: the review's own standing rule at L120. Three are about the review's
  record (line length, weights attribution, the optional snippet) and one is
  about my own round-2 record (the label-use count). None affects an integrated
  claim, and none is defended.
- **D-R3-9. Keep cert 6b's probe list identical to round 2's.** Reason: probe
  counts are comparable across rounds only if the probes are, and 6b is the
  comparability certificate. The two new phrases are probed in 6a instead, where
  they reproduce round 2's seven counts exactly alongside them.
- **D-R3-10. Do not reconstruct or re-run the round-1 and round-2 repair
  chains.** Round 1 was never integrated; round 2's repairs are pinned by their
  `.vN.bak` hashes and were re-verified as non-mutating in §3. Re-running a
  one-shot repair to "show it works" would risk the bytes it protects.

---

## Milestone assessment

**None. Routine.** No `MILESTONE.md` trigger applies.

Reasons, stated so the gatekeeper can check them: no critical-path problem's
original target is derived; the package changes 54 bytes of prose inside an
unintegrated paragraph to attach a hypothesis the paragraph's own pack already
carries; no missing step of the head edge
`A.beyond-first-order-algebra-all-orders` is closed; no gap is minted or retired
in `reports/graph/frontier.yaml`; no definition, assumption or scope statement in
the NAMCG core is changed; no status, priority or completion label moves. The
new mathematics in `verify_major1_349_r3.py` is real but it is a **counterexample
to a sentence in an unintegrated draft**, not a derivation of a missing step.
Rounds 1 and 2 were assessed the same way and the gatekeeper agreed
(`MILESTONE: none`) both times.

---

## Status-label recommendation

**Re-derived from the current sources this task** (see "Target and status"), not
recalled from round 2.

- `chapters/ch17-agenda.tex` L711–717 and the `sec:ch17-done` enumerate at
  L719–751: the *Completed infrared derivation (matrix-derived)* label requires
  **eight** items — Problem A, B, C, **D1**, E, F, **G-derived**, N — and
  "DERIVED means no remaining assumed premise in the claimed chain". G-model and
  G-external expressly do not meet the G item.
- `chapters/appH-microscopic-proofs.tex` L13–24 (the Problem A ledger label)
  carries the same three components: Status OPEN, Priority CRITICAL PATH for the
  matrix-derived label, Completion PROGRAMME CONDITIONAL.

**Affected labels: none.** This package proposes no change to any status,
priority or completion classification, in manuscript text or elsewhere. Problem A
stays **Status OPEN, Priority CRITICAL PATH for the matrix-derived label,
Completion PROGRAMME CONDITIONAL**, and the round-3 payload's closer restates all
three verbatim (payload lines 102–103, byte-identical to round 2). The
critical-path set is unchanged: A, B, C, D1, E, F, G-derived, N required; H, I,
J optional within their stated scopes.

---

## Author decision needed

**None.**

No core change is proposed. The hypothesis `M_1\ne0` is not an added assumption:
it is the pack's own `nzM1 > 0` assertion and the object recorded at appH L4394.
The one editorial choice round 3 makes that the review left open — declining the
optional clause — is decided here (D-R3-1) with its reasons and the corrected
alternative wording recorded, so that no author intervention is required to
proceed. If the author later *wants* the degenerate-members clause in the
manuscript, §2 gives the correct form and the verification that supports it; that
would be a new round with its own pins and certificate, not a change to this one.

Nothing here changes the NAMCG core, makes a critical-path dependency optional,
or introduces a fundamental spacetime or metric. Spacetime stays emergent
throughout: every object is a symbol on the Euclidean section of the constant-
`theta_0` Darboux class, and the Moyal/star calculus is the recorded one.

---

## Remaining open step

Unchanged from round 2, and round 3 moves none of these items. What would still
be needed to close the **original** target (derive `ass:dictionary`, or
re-derive the other critical-path chains without it):

1. **The state clause beyond the affine subclass.** The resolvent series for
   `Q_X` is analysed here only through the relative-boundedness route, which is
   unavailable for the decomposition `P_0 + epsilon P_1 + epsilon^2 P_2`. A
   convergent treatment needs either (a) a relative bound established for this
   pair — which round 1's Lemma C rules out for *this* decomposition, so a
   different decomposition or a different norm is required — or (b) the corpus's
   own bounded-geometry relaxation (appH L4473–4475: symbols with bounded
   derivatives in weighted norms), which is **named and left open** and which
   nothing in this package derives.
2. **The general matrix-to-modular map**, the sub-problem of route (b)'s second
   branch that the chains using `def:rhoD`'s algebra need (appH L20–22).
   Untouched.
3. **The Hilbert space, Weyl map, continuum limit and error at each order in
   `Theta`** (ch17 L400–402), and the **Presentation-A carrier of `Phi^I_A`** on
   nonconstant backgrounds with its modular Hamiltonian identified from matrix
   data (ch17 L403–409). Untouched.
4. **The identification sub-problem** and the **centre beyond first order**, both
   expressly denied by the payload's closer.
5. **The Lorentzian section** (Problem E). Not engaged; `no Lorentzian section is
   treated`.

**What round 3 moves.** Only the internal consistency of item 1's statement. The
affine subclass is now recorded as separating the two conclusions **on
`M_1 \ne 0`**, with the complementary 6-dimensional set identified (and, in this
proposal but not in the payload, verified to carry `P_1 \equiv 0`). That removes
a false universal from a draft and aligns the payload with pack G2. It is not a
derivation, it closes no step, and the bounded negative remains bounded by its
hypotheses: one decomposition, one norm, one scalar reduction, symbols vanishing
at the origin.

---

## Special instructions for the gatekeeper

**Scope limits — what must not be asserted from this package.**

1. Do **not** read the bounded negative as closing anything. It rules out one
   route for one decomposition in one norm on one scalar reduction, and it
   establishes no other. The resolvent series beyond the affine subclass is
   **open**. Round 3 sharpens the hypothesis on that statement; it does not widen
   or close it.
2. Do **not** read `M_1\ne0` as a new assumption. It is the pack's own
   `nzM1 > 0` (G2, `verify_349_r2.py` L793–797) and appH L4394's recorded
   object. The review says so at L97 and I confirm it.
3. Do **not** read N3's "P_1 is the zero operator on seven members" as a claim
   about *all* dressings off the subvariety. N4 shows two perturbations off it
   give nonzero `P_1`; the general off-subvariety behaviour is **not** claimed.
4. Do **not** read the DECLINE of the optional clause as a disagreement with the
   review's mathematics. The review's *finding* text (L89) is correct; only the
   *snippet* (L222) names the wrong object. §7.3 states this precisely.
5. Do **not** read the certificate's `Overfull total 1, max 0.245pt` as new: it
   is the **same single pre-existing box** as round 2, at the same size, on the
   same 732 pages. Round 3 adds no box.
6. Do **not** treat any status, priority or completion label as changed. None is.
7. Do **not** splice any round-1 or round-2 payload. Round 3 supersedes both.

**What to re-check first.**

- **§2, the DECLINE.** This is the one place round 3 departs from an offer the
  review made, and I initiated it. Confirm that (i) `S = Da^Tw + w\,Da` really is
  identically symmetric for every `Da` when `W` is diagonal — one line of index
  algebra, and `check_optional_clause_349_r3.py` §1 does it symbolically for a
  generic `Da`; (ii) the review's L89 finding text says `W Da` while L222's
  snippet says `Da^Tw + w\,Da`; and (iii) you agree that installing L222 verbatim
  would put a false descriptor into the manuscript. If you judge the decline
  wrong, the corrected wording is in §2 and costs one re-pin and one certificate.
- **§1, the necessity of the qualifier.** `verify_major1_349_r3.py` N3 computes
  `P_1` from the raw Moyal product on seven members of the subvariety and gets
  `q_1 = r_1 = s_1 = 0`. That is the claim that makes MAJOR 1 a MAJOR rather than
  a style point. Re-derive it if you can; my weights are the pack's `(1/2, 1, 3/2,
  2)`, not the review's `(5/3, 2, 11/4, 2/3)`, and the conclusion is
  weight-independent.
- **§7.2, the weights attribution.** The review says "the pack's own weights
  `w=(5/3,2,11/4,2/3)`"; the pack's are `(1/2,1,3/2,2)` at L221 and the former
  appears nowhere in the repository. Reported, not defended, per the review's own
  rule. It does not affect the conclusion.
- **§7.4, my own round-2 error.** Round 2 claimed the payload adds three label
  uses; it adds two (`ass:dictionary`, `def:rhoD`). `sec:ch17-done` belongs to
  the anchor. Corrected here. If you find a third use I have missed, say so.
- **§9, the eight defects.** Four were caught by reading or review rather than by
  a control (items 1, 4, 5, 7). Check that the fixes are the ones **installed**,
  not the ones described — specifically that `mk_payload_349_r3.py` pins the real
  sha1 prefix `6e003091` and not a tautology, and that `pins_349_r3.py` opens
  `appH-spliced-349-r3.tex` read-only.
- **Pins.** SRC `d2157a94…` 5,987 B; INS `35d724df…` 6,093 B; PRE
  `dcab5d35…` 1,874,194 B; POST `09101be1…` 1,880,287 B; anchor PRE line 4492 /
  POST line 4596; payload POST lines 4492–4595. The **round-2** pins
  (`1578b8a6…`, `40aa39a6…`, `a554e2d2…`, 1,880,233 B) and the **round-2 draft**
  pins (`96f9c49f…`, `66e5f49b…`, `98a56ebf…`, 1,880,259 B) are superseded and
  survive only as files and `.vN.bak` backups; anything quoting them is quoting a
  draft.
- **The live appH.** `chapters/appH-microscopic-proofs.tex` is 1,874,194 B, sha1
  `dcab5d3544d8f5c7686ae089a3576b635382bc44`, 11,808 CRLF, no BOM — re-hashed at
  the end of this task and unchanged. `git status --porcelain` over `chapters/`,
  `bib/`, `scripts/`, `namcg-book7.tex`, `MILESTONE.md` and `reports/` is empty.
- **The appH L4464–4468 composition-symbol gap.** Out of scope per the dispatch,
  and round 3 does not touch it. The review records it at L115 as "status
  mitigated, not closed"; I have not re-adjudicated it and make no claim about it.

**Re-verification of the review's three findings, stated explicitly.**

- **MAJOR 1 — re-verified and CONFIRMED correct.** The unqualified claim was
  false over the declared class; I exhibit a stronger counterexample (§1, N3) and
  the required fix is installed verbatim from the review's snippet (§1).
- **MINOR 1 — re-verified and CONFIRMED correct.** `fix_major2.py` is a one-shot
  whose guard asserts before writing; I executed it on the delivered tree and the
  five hashes did not move (§3). Relabelled in the pack with the review's exact
  block.
- **MINOR 2 — re-verified and CONFIRMED as an observation.** Round 2's §9 header
  says "Two" over three bullets. No required action; round 3 carries its own §9
  with a matching count and records the discrepancy here (§4, §7).

**Nothing else changed.** The payload differs from round 2 in exactly seven
lines, all inside S4, by exactly +54 B (§8). The mathematical pack and the
diagnostic are byte-unchanged and re-run to identical counts. The generator
differs from round 2's only in the SRC pin, the four new guards, and the stale
labels of §9 item 7. No manuscript file, no build file, no report and no ledger
entry was touched.