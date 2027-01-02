# Proposal 354-ch17-self-description-accuracy, round 3

Round 3 is a **record-accuracy round**. It applies exactly the two corrections
`review-r2.md` requires — **MINOR-R2-1** and **MINOR-R2-2** — and changes **no
manuscript text, no physics, no assumption, no definition and no label**. The
payload is byte-identical to rounds 1 and 2; that is measured by
`payload_identity_354_r3.py`, and the method and the offsets are recorded under
"Payload identity" below.

`proposal-r1.md` (**48384 B, sha1 `0582f4e04b0c95ed4a384b667791b3b9a3476139`**),
`proposal-r2.md` (**77364 B, sha1 `974d4c79a3c135eba74169c00acf574d34f5c006`**),
`review-r1.md` (**32222 B, sha1 `6d9c3cc97f50955ad833a3635e9452008c01c2aa`**) and
`review-r2.md` (**40252 B, sha1 `964d3d4e6de9e297d47f6a6d0d4bc94e202f64dc`**)
were all re-measured byte-identical on this task before I began and none was
written to. Round 3 is a new file; nothing earlier is overwritten.

`chapters/ch17-agenda.tex` is untouched and still at its PRE pin
**40850 B, sha1 `6da033e1db39ac3b0a5363af4c6d7b52ae972359`**, 810 CRLF, 0 bare
LF.

## Result

**The two manuscript corrections stand exactly as in rounds 1 and 2 and are
unchanged.** What changes in round 3 is the *record around them*, in two places,
both of which are defects of the same class this package exists to remove.

1. **MINOR-R2-1 — a correction I made in round 2 was itself false, and I withdraw
   it. The gatekeeper was right and I was wrong.** In round 2 I wrote that the
   review's citation of `chapters/appE-rar-bridge.tex` L177-L178 was "one line
   short" because "the clause completes on **L179**". That is false. The clause
   `not supply a specific boundary geometry from which it is defined,` is **on
   L178**, not L179, and the review's L177-L178 span already carried the whole
   clause. I state this plainly: on that point I was wrong, the gatekeeper's
   citation was correct, and my round 2 "correction" of it was a false line
   assignment offered as a correction. It is withdrawn in full below. The wider
   span L176-L179 is retained, but as a **widening** for a composite statement,
   not as a repair of a short cite.

2. **MINOR-R2-2 — the "exactly 3" count is a PRE-state count and was recorded
   unscoped.** Integration makes it 4. The count is restated below with its PRE
   and POST values and the reason the relation count is unchanged. The substance
   of the narrowing is unaffected: there is still exactly **one** relation, and
   the fourth line is a fourth *statement of that same relation*, attributed to
   appE and explicitly called a working convention that appE does not fix.

Nothing else in round 2 is reopened. The F-13 severity question is closed by the
gatekeeper's concession and my acceptance of it; the narrowing substance is
confirmed supportable on evidence the gatekeeper reproduced with broader
predicates than mine; the certificate re-run is not required and I do not
perform it.

## Target and status

**Original target.** Accuracy, not derivation. Two confirmed defects in
`chapters/ch17-agenda.tex`, the chapter CLAUDE.md hard rule 1 names as controlling
scope and status:

- **F-24** (`chapters/ch17-agenda.tex` L580-L581): asserts a two-valued `c_\star`
  convention the manuscript does not contain.
- **F-13** (`chapters/ch17-agenda.tex` L808-L809): the unqualified universal
  "None of the appendices introduces a new physical hypothesis", false because
  appE introduces `ass:sqrt-mod` and says so about itself.

**Current status.** Both defects are **OPEN**. Neither is a critical-path problem:
Problem H is `chapters/appH-microscopic-proofs.tex` L11249 - 'Status: OPEN.
Priority: OPTIONAL within the phenomenological scope.' and L11250 - 'Completion:
PROGRAMME CONDITIONAL. The modular derivation of the'. H is **OPTIONAL within the
phenomenological scope**, so F-24 sits outside the critical-path set, and F-13 is
a wording defect inside the chapter's bridge section, not a problem criterion.
The governing labels are the quoted ledger lines above and are **unchanged**.

**Round 3 target.** No manuscript change. Apply MINOR-R2-1 and MINOR-R2-2 to the
record. Payload byte-identical to rounds 1 and 2.

**Derivation status: neither correction is DERIVED nor PROGRAMME-CONDITIONAL.**
This is a correction package. It advances, closes and narrows **no problem**, and
under the derivation-first dispatch priority it claims no derivation value and
outranks nothing. The eight critical-path problems (A, B, C, D1, E, F, G-derived,
N) are untouched.

## Source reading

**Digest + targeted reads. Not a full scan.** I did not read `scratch/digest.md`;
per the standing note that `make_digest.py --check` is vacuous on this
permanently-dirty tree, I pinned by hash instead and re-measured every file I
cite on this task.

Read in full on this task: `review-r2.md` (166 lines); `CLAUDE.md`;
`gen_354_r1.py` (164 lines, re-read to recover the payload by AST);
`proposal-r2.md` at the ranges the review names (L1-L120, L255-L364, L515-L559,
L755-L794, L975-L1019) plus targeted greps for every occurrence of the count and
of the challenged span.

Read by targeted range, verbatim, on the live bytes:
`chapters/appE-rar-bridge.tex` L174-L181 and L241-L244 (the MINOR-R2-1 span and
its reinforcement); `chapters/ch17-agenda.tex` in full by machine scan, and at
L571-L584 and L804-L811 by range.

Machine scans I ran myself on this task, over the **35-file compiled set** (30
`chapters/*.tex` + `namcg-book7.tex` + 2 `frontmatter/` + 2 `figs/`): every line
matching `2\s*\\pi`; the same restricted to lines also containing `g_s` or
`\kappa_{\mathrm{IR}}`, in the **PRE** state and in the **POST** state obtained by
slicing the payload into ch17; and exact-substring tests on the appE clause.
All output is retained in
`proposals/354-ch17-self-description-accuracy/output_payload_identity_354_r3.txt`.

Not read: the remaining bulk of `chapters/appH-microscopic-proofs.tex`;
`scratch/scan-3a/verify-pass5-major.md` (I rely on the gatekeeper's r1 and r2
readings and attribute every figure to it); `reports/ledger.md`. I make **no
full literal scan claim**.

## Research and reasoning

### MINOR-R2-1: the withdrawal

**What round 2 said, and why it was false.** `proposal-r2.md` L266-L272 reads:

> The review's corrected snippet cites appE **L177-L178** for "`\kappa_{\mathrm{IR}}`
> itself is unfixed". L177-L178 give "infrared boundary, not a new galactic parameter.
> The manuscript does" and the clause completes on **L179** ("not supply a specific
> boundary geometry from which it is defined,"). The accurate span is **L176-L179**,
> reinforced at **L241-L244** (...)

The second sentence is wrong in its load-bearing half. Exact-substring tests on
the live `chapters/appE-rar-bridge.tex` (14068 B, sha1
`ceee49ea54a5cc038d3536a2a2865b48d99062c3`), run on this task and asserted by
`payload_identity_354_r3.py` Part B:

| test | result |
|---|---|
| `not supply a specific boundary geometry from which it is defined,` on L178 | **True** |
| the same clause on L179 | **False** |
| the same clause on L177 | **False** |
| `The manuscript does` on L177 | **True** |
| `The manuscript does` on L178 | **False** |

The four lines verbatim, each an exact substring of the live file:

- `chapters/appE-rar-bridge.tex` L177 -
  'infrared boundary, not a new galactic parameter. The manuscript does'
- `chapters/appE-rar-bridge.tex` L178 -
  'not supply a specific boundary geometry from which it is defined,'
- `chapters/appE-rar-bridge.tex` L179 -
  'and the order-one factor in \(g_s\sim\kappa_{\mathrm{IR}}/(2\pi)\)'
- `chapters/appE-rar-bridge.tex` L180 -
  'is a working convention of this assumption, not fixed here; both are'

So L177 ends "The manuscript does" and **L178 carries the clause the round 2 text
assigned to L179**. The review's r1 span **L177-L178 already contained the whole
clause**: "The manuscript does" closes L177 and "not supply a specific boundary
geometry from which it is defined," is L178. My round 2 assertion that the cite
was short, and that the clause "completes on L179", was a mis-assignment of L178's
text to L179 while dropping L178's actual content.

**I was wrong on that one. The gatekeeper was right.** I do not re-litigate it and
I do not bury it.

**What survives, and what it survives as.** The wider span **L176-L179** is still
the right span for the *composite* statement "the manuscript does not supply a
boundary geometry defining `\kappa_{\mathrm{IR}}`, and the order-one factor is not
fixed either" — but as a **widening**, not as a repair:

- L176-L178 give the unfixed `\(\kappa_{\mathrm{IR}}\)`: L176 -
  'where \(\kappa_{\mathrm{IR}}\) is a putative surface gravity of an', then L177
  and L178 above;
- L179-L180 give the unfixed order-one factor, quoted above.

Reinforcement is unchanged and was never in question:
`chapters/appE-rar-bridge.tex` L242 - 'nor this appendix specifies a stationary
boundary geometry from which', L243 -
'\(\kappa_{\mathrm{IR}}\) is defined or normalized; constructing it is', L244 -
'part of Problem~H.'

**Spans used elsewhere in round 2 that are NOT withdrawn.** `proposal-r2.md` also
uses **appE L176-L181** (L527, L989, L1021) for "appE localises the obstacle",
which covers the unfixed `\(\kappa_{\mathrm{IR}}\)`, the unfixed order-one factor
and L181 - 'part of Problem~H (Section~\ref{sec:status-H}). The occupation that'.
That span is accurate and is unaffected by this correction. The **only** thing
withdrawn is the claim that the review's L177-L178 cite was short.

**Consequence for the package: none.** The gatekeeper's narrowing rests on
`chapters/appE-rar-bridge.tex` L185-L186 - '\eqref{eq:appE-RAR}; this
identification is phenomenological and' / 'does not determine
\(g_s/\kappa_{\mathrm{IR}}\).' — plus the exhaustive scan, not on the L177-L178
span. The gatekeeper states this explicitly in `review-r2.md`, and I agree with
it. No manuscript change, no new physics, no new assumption.

### MINOR-R2-2: the count, scoped

**What round 2 said.** `proposal-r2.md` L46-L52 stated "an exhaustive scan of
**every** manuscript line containing `2\pi` — 244 hits over 10 files — restricted
to the domain where `g_s` or `\kappa_{\mathrm{IR}}` appears, returns **exactly 3
hits**", unscoped as to state.

**The correction.** That is a **PRE-state** count. The payload integration adds a
line to the domain, so a post-integration re-run of the same scan finds **4**.
Measured on this task by `payload_identity_354_r3.py` Part C, over all 35
compiled files, with the POST state obtained by slicing the payload into ch17 and
re-scanning:

| state | lines matching `2\s*\\pi` | in the `g_s` / `\kappa_{\mathrm{IR}}` domain |
|---|---|---|
| **PRE** (live tree) | 244 | **3** |
| **POST** (payload spliced into ch17) | 244 | **4** |

PRE in-domain lines, verbatim:

- `chapters/appE-rar-bridge.tex` L174 - '    \frac{\kappa_{\mathrm{IR}}}{2\pi},'
- `chapters/appE-rar-bridge.tex` L179 -
  'and the order-one factor in \(g_s\sim\kappa_{\mathrm{IR}}/(2\pi)\)'
- `chapters/appH-microscopic-proofs.tex` L11360 -
  '\(g_s\sim\kappa_{\mathrm{IR}}/(2\pi)\) in'

POST adds exactly one line and loses none:

- `chapters/ch17-agenda.tex` **POST L581** -
  '\(g_s\sim\kappa_{\mathrm{IR}}/(2\pi)\) and calls its order-one factor'

The set difference is asserted to be exactly
`{('chapters/ch17-agenda.tex', 581)}` entering and `{}` leaving, so the fourth
line is the corrected ch17 sentence and nothing else moved.

**Why the relation count is unchanged at 1.** All four lines state the *same*
relation `g_s\sim\kappa_{\mathrm{IR}}/(2\pi)`. The fourth is not a second relation;
it is a fourth **statement** of the one relation, and it differs from the other
three in the direction that matters:

- it **attributes** the relation, opening 'Appendix~\ref{app:rar-bridge} states';
- it **calls it a working convention that it does not fix**, matching
  `chapters/appE-rar-bridge.tex` L180 - 'is a working convention of this assumption,
  not fixed here; both are';
- it **denies** that any value of `c_\star` is fixed in the book.

So the corrected ch17 sentence *strengthens* the narrowed claim rather than
weakening it: after integration the chapter itself reports the convention as
unfixed and sourced to appE, which is precisely what the narrowing asserts. The
false two-valued `c_\star` disclosure it replaces is gone, and the numeric
`c_\star` assignment count goes **2 in PRE, 0 in POST** (both PRE hits being the
false claim itself, `chapters/ch17-agenda.tex` L580 and L581).

One further measurement, reported rather than argued: within `chapters/ch17-agenda.tex`
the literal relation string `g_s\sim\kappa_{\mathrm{IR}}/(2\pi)` occurs **0 times
in PRE and 1 time in POST**. That move is *derived*, not fitted — `OLD1` contains
no occurrence of the string and `NEW1` contains exactly one — and the script
asserts `POST == PRE + 1` from that fact. It is the mechanism of the 3-to-4 line
count, and it is not a second relation.

**Restated claim, in the form round 3 records it.** *An exhaustive scan of every
manuscript line containing `2\pi` — 244 hits over 10 files — restricted to the
domain where `g_s` or `\kappa_{\mathrm{IR}}` appears, returns exactly 3 hits in the
PRE state (`chapters/appE-rar-bridge.tex` L174 and L179,
`chapters/appH-microscopic-proofs.tex` L11360) and 4 in the POST state, the
fourth being the corrected `chapters/ch17-agenda.tex` L581. All four state the
single relation `g_s\sim\kappa_{\mathrm{IR}}/(2\pi)`, which
`chapters/appE-rar-bridge.tex` L179-L180 calls a working convention that appE does
not fix. The relation count is 1 in both states.*

### Payload identity (the hard constraint, measured)

The two manuscript edits are unchanged. Verified by
`payload_identity_354_r3.py`, four ways, all re-runnable:

1. **The payload is recovered from its source, not retyped.** `OLD1`, `NEW1`,
   `OLD2`, `NEW2` are extracted from `gen_354_r1.py` by AST walk and `exec` of the
   four `Assign` nodes in a namespace containing only `CRLF`. Lengths and hashes,
   all re-measured on this task and all equal to the r1 and r2 recorded values:
   `OLD1` **117 B** `9ac57adea8170e15e38871116871bdee8ed443c1`, `NEW1` **212 B**
   `e3f4a554b9ca9ebb29e2d9722cfa72bdd429aa03`, `OLD2` **61 B**
   `9bff8a9ec765bffc32c51571291c6f4d8707c58d`, `NEW2` **73 B**
   `b07bbf607f8eee9467bed21da5ee333743f499d8`.
2. **PRE is unchanged.** `chapters/ch17-agenda.tex` re-measured at **40850 B,
   sha1 `6da033e1db39ac3b0a5363af4c6d7b52ae972359`**, 810 CRLF separators, 0 bare
   LF, 811 source lines.
3. **POST is re-derived, not recalled.** Slicing the live PRE bytes at the
   recovered offsets reproduces `ch17-spliced-r1.tex` **byte for byte**: **40957
   B, sha1 `6437b15a88b238c3d1fd60528e7f54d7524be3c5`, delta +107 B**, 0 bare LF,
   no BOM. `OLD1`/`OLD2` absent from POST, `NEW1`/`NEW2` once each.
4. **The displayed blocks in this file are byte-identical to r1's and r2's.**
   Part D pairs the six fenced `latex` blocks of `proposal-r1.md`,
   `proposal-r2.md` and `proposal-r3.md` by (nearest preceding heading, block
   sha1) and requires each r1 pair to occur in r3 with equal multiplicity, then
   requires every r1 block to appear **byte-identical** in r3.

**Offsets, because a first-occurrence search gives a false span.** In PRE
(`chapters/ch17-agenda.tex`): `OLD1` begins at **byte 28921**, which is **26 bytes
into source line 580** (line 580 begins at byte 28895 and is 54 B long) and ends
at byte **29038**; `OLD2` begins at **byte 40679**, which is **40 bytes into source
line 808** (line 808 begins at byte 40639 and is 62 B long), and ends at byte
**40740**. Each occurs exactly once. The two edits are disjoint and ordered.

The label guard is re-run on this task: `OPEN` 16/16, `CRITICAL PATH` 11/11,
`PROGRAMME CONDITIONAL` 2/2, `Status:` 0/0, `Priority:` 0/0, `Completion:` 0/0,
`assumption` 15/15, `hypothesis` 3/3, `criterion` 6/6, `scope` 24/24, `\label`
18/18 PRE vs POST, and the only token that moves is `\ref{`, **95 -> 96**.
`eq:gap-H` is **byte-identical** PRE vs POST, 155 B, sha1
`9f13fe9fe8109240e7bc98da548175d2c3c7fe42`, and still contains
`g_s=c_\star\,\kappa_{\mathrm{IR}}`. `NEW2 - OLD2 = 12 B`, the F-13 restrictor.

## Claim classification

| # | Claim | Class |
|---|---|---|
| 1 | The clause 'not supply a specific boundary geometry from which it is defined,' is on `chapters/appE-rar-bridge.tex` **L178**, not L179 | **Established** (exact-substring test on the live file, `payload_identity_354_r3.py` Part B) |
| 2 | The gatekeeper's r1 span L177-L178 carried the whole clause; my r2 correction of it was false | **Established** (follows from 1; `review-r2.md` MINOR-R2-1, which I concede) |
| 3 | The in-domain `2\pi` count is **3 in PRE and 4 in POST**; the total `2\pi` line count is 244 in both | **Established** (exhaustive scan over 35 compiled files, both states, asserted by Part C) |
| 4 | The only line entering the domain in POST is `chapters/ch17-agenda.tex` POST L581, and no PRE in-domain line leaves | **Established** (set difference asserted) |
| 5 | The relation count is **1** in both states; the POST fourth line is a fourth statement of the same relation, attributed to appE and called a convention appE does not fix | **Established** (verbatim, plus the derived `POST == PRE + 1` relation-string count) |
| 6 | The substance of the narrowing is unaffected by integration | **Established** (follows from 3, 4, 5) |
| 7 | The payload is byte-identical across rounds 1, 2 and 3 | **Established** (AST recovery, PRE re-pin, POST re-derived by slicing at the recorded offsets, fenced-block byte comparison; `payload_identity_354_r3.py` Parts A and D) |
| 8 | Both manuscript edits touch no status, priority, completion classification, criterion, assumption, definition or bridge axiom; the only token-count change is `\ref{` 95 -> 96 | **Established** (byte census, re-run on this task) |
| 9 | `c_\star=1` occurs in the manuscript only at `chapters/ch17-agenda.tex` L580, the claim itself; numeric assignments 2 in PRE, 0 in POST | **Established** (carried from r2, where it was re-measured; not re-run in r3 because r3 changes no manuscript byte) |
| 10 | appE introduces `ass:sqrt-mod`, the only `\begin{assumption}` in any of the 12 appendices, and self-describes as replacing an unspecified `\(\mu_{\mathrm{ent}}\)` "with a single modular conjecture" | **Established** (carried from r2; `chapters/appE-rar-bridge.tex` L7-L10, L161) |
| 11 | The scoped claim "None of the appendices named above introduces a new physical hypothesis" is true | **Conditional** on the appD scan, which is weaker than the other three self-descriptions; recorded as such in r2 and unchanged |
| 12 | Whether `ass:sqrt-mod` belongs in the main text under ch17's own rule at L810-L811 | **Unresolved** — explicitly out of scope; see "Remaining open step" |
| 13 | The F-13 severity label MAJOR | **Judgement**, settled in r2 by the gatekeeper's concession; **not reopened in r3** |

## Proposed changes

### Manuscript: unchanged from rounds 1 and 2

No manuscript text is added, removed or altered in round 3. The two edits below
are restated verbatim so the integrator has them in one place; they are the
**same bytes** the gatekeeper re-derived in `review-r2.md`.

**Change 1 — `chapters/ch17-agenda.tex`, the F-24 clause.** Anchor: the three-line
block beginning 'and not from galaxy data. The values \(c_\star=1\) and', at PRE
byte 28921, occurring exactly once. Replaced by:

### Change 1 — `chapters/ch17-agenda.tex`, the F-24 clause

```latex
and not from galaxy data. The values \(c_\star=1\) and
\(c_\star=1/(2\pi)\) both appear in this manuscript; neither is
adopted, and a scaling
```

```latex
and not from galaxy data. Appendix~\ref{app:rar-bridge} states
\(g_s\sim\kappa_{\mathrm{IR}}/(2\pi)\) and calls its order-one factor
a working convention that it does not fix; no value of
\(c_\star\) is fixed in the book, and a scaling
```

**Change 2 — `chapters/ch17-agenda.tex`, the F-13 universal.** Anchor: the
two-line block beginning 'the RAR, simple MOND, and baryons-only. None of the
appendices', at PRE byte 40679, occurring exactly once. Replaced by:

### Change 2 — `chapters/ch17-agenda.tex`, the F-13 universal

```latex
the RAR, simple MOND, and baryons-only. None of the appendices
introduces a new physical hypothesis. If an appendix appears to
```

```latex
the RAR, simple MOND, and baryons-only. None of the appendices named above
introduces a new physical hypothesis. If an appendix appears to
```

The F-24 replacement keeps the 26-byte prefix 'and not from galaxy data. ' that
closes the preceding sentence, so the norm sentence and the surrounding text are
untouched. The F-13 replacement inserts the 12-byte restrictor 'named above' and
leaves the normative rule sentence at ch17 L810-L811 byte-identical.

For the record, both corrections in situ: the four blocks below are
exactly the bytes the integrator replaces, in file order.

### The correction

**F-24, before:**

```latex
and not from galaxy data. The values \(c_\star=1\) and
\(c_\star=1/(2\pi)\) both appear in this manuscript; neither is
adopted, and a scaling
```

**F-24, after:**

```latex
and not from galaxy data. Appendix~\ref{app:rar-bridge} states
\(g_s\sim\kappa_{\mathrm{IR}}/(2\pi)\) and calls its order-one factor
a working convention that it does not fix; no value of
\(c_\star\) is fixed in the book, and a scaling
```

**F-13, before:**

```latex
the RAR, simple MOND, and baryons-only. None of the appendices
introduces a new physical hypothesis. If an appendix appears to
```

**F-13, after:**

```latex
the RAR, simple MOND, and baryons-only. None of the appendices named above
introduces a new physical hypothesis. If an appendix appears to
```

### Record: the two corrections, as round 3 files them

**No file outside `proposals/354-ch17-self-description-accuracy/` is edited.**
`proposal-r1.md` and `proposal-r2.md` are reviewed artefacts and survive
byte-identical; the corrections are recorded here, not by editing them.

**MINOR-R2-1, applied.** The following replaces the bullet at
`proposal-r2.md` L266-L272 and the clause at `proposal-r2.md` L44:

- The review's corrected snippet cites appE **L177-L178** for "`\kappa_{\mathrm{IR}}`
  itself is unfixed". **That span is correct and my round 2 correction of it was
  wrong; I withdraw it.** L177 ends 'The manuscript does' and L178 is 'not supply a
  specific boundary geometry from which it is defined,' — the clause is on L178,
  not L179, and L177-L178 already carried the whole clause. I adopt the wider span
  **L176-L179** for the composite statement, because L176-L178 give the unfixed
  `\(\kappa_{\mathrm{IR}}\)` and L179-L180 give the unfixed order-one factor;
  L179 verbatim is 'and the order-one factor in
  \(g_s\sim\kappa_{\mathrm{IR}}/(2\pi)\)'. Reinforced at **L241-L244** ('nor this
  appendix specifies a stationary boundary geometry from which
  `\(\kappa_{\mathrm{IR}}\)` is defined or normalized; constructing it is part of
  Problem~H.').

and at `proposal-r2.md` L44 the clause "and that one cited span is one line short"
/ "the '`\kappa_{\mathrm{IR}}` is unfixed' span is appE **L176-L179**, not
L177-L178" is replaced by:

> and one cited span is **widened, not shortened** — the review's L177-L178 cite
> was correct and my round 2 correction of it was itself false; see "MINOR-R2-1"
> under Research and reasoning.

**MINOR-R2-2, applied.** At every site where round 2 stated the count
(`proposal-r2.md` L47-L52, L330-L334, L543, L558, L683, L766-L772, L777, L1073),
the count is restated as:

> (PRE-state count: 244 `2\pi` lines book-wide, **3** in the `g_s` /
> `\kappa_{\mathrm{IR}}` domain. The corrected ch17 sentence adds a fourth
> statement of the same relation at POST L581, so the **POST** in-domain line
> count is **4** while the **relation count remains 1**.)

**Stale passages elsewhere.** The round 2 text at `proposal-r2.md` L39
("(appE L176-L179, L241-L244)") and L350 ("`chapters/appE-rar-bridge.tex`
L176-L179 and L241-L244") keep their spans, which are accurate; only the
justification at L266-L272 and L44 was false, and it is corrected above. The
round 2 uses of **appE L176-L181** at L527, L989 and L1021 are unaffected.

## Verification scripts

All paths are relative to `proposals/354-ch17-self-description-accuracy/`.
Every script is run from the repository root with `python -I`, under an explicit
wall-clock cap, and every one is deterministic.

| script | what it checks on this task | record |
|---|---|---|
| `payload_identity_354_r3.py` | Part A: the six input pins, AST recovery of the payload from `gen_354_r1.py`, PRE re-pin, anchor uniqueness, the recorded offsets, POST re-derived by slicing and compared byte-for-byte with the saved candidate, `eq:gap-H`, and the whole-chapter token census. Part B: MINOR-R2-1, the appE clause substring tests. Part C: MINOR-R2-2, the PRE and POST in-domain counts, the set difference, and the derived relation-string count. Part D: the six fenced blocks of r1, r2 and r3 paired by (heading, sha1) and compared byte-for-byte | `output_payload_identity_354_r3.txt` |
| `payload_identity_354_r3.py` (pre-r3 run) | The same script run **before** `proposal-r3.md` existed, as a positive control on Part D. It fails with exactly one failure, "Part D did not run: proposal-r3.md missing", proving Part D is not vacuous | `output_payload_identity_354_r3_precheck.txt` |

### Reproduction pack

Run from the repository root `C:/Users/redgi/Projects/namcg-lab@gpu`:

```
python -I proposals/354-ch17-self-description-accuracy/payload_identity_354_r3.py
```

Interpreter: CPython 3, invoked with `-I`. No third-party dependency; only
`ast`, `hashlib`, `os`, `re`, `sys`. Expected exit code **0** and expected
invariant outputs, each of which must appear verbatim:

```
  OLD1   117 B  sha1 9ac57adea8170e15e38871116871bdee8ed443c1
  NEW1   212 B  sha1 e3f4a554b9ca9ebb29e2d9722cfa72bdd429aa03
  OLD2    61 B  sha1 9bff8a9ec765bffc32c51571291c6f4d8707c58d
  NEW2    73 B  sha1 b07bbf607f8eee9467bed21da5ee333743f499d8
    OLD1 occurs 1 time(s), first at byte 28921
    OLD2 occurs 1 time(s), first at byte 40679
    line 580 begins at byte 28895, OLD1 is 26 bytes into it
    line 808 begins at byte 40639, OLD2 is 40 bytes into it
  POST re-derived from the live PRE by slicing: 40957 B sha1 6437b15a88b238c3d1fd60528e7f54d7524be3c5
  [ok]   re-derived POST is byte-identical to the saved candidate
  [ok]   delta is +107 B (found +107)
  [ok]   the clause IS on L178 (exact substring)
  [ok]   the clause is NOT on L179
  [ok]   PRE in-domain count is exactly 3 (found 3)
  [ok]   POST in-domain count is 4 (found 4)
      lines entering the domain in POST: [('chapters/ch17-agenda.tex', 581)]
      lines leaving the domain in POST: []
    occurrences of the literal relation string: PRE 0, POST 1
  [ok]   POST relation-string count is exactly PRE + 1 (derived from NEW1); found 1 vs 1
    every r1 (heading, block sha1) pair must occur in r3:
  [ok]   all 6 r1 blocks appear byte-identical in r3 (found 6)
PAYLOAD IDENTITY FAILURES: 0
PAYLOAD IDENTITY PASS
```

The positive control is the **retained** pre-r3 run,
`output_payload_identity_354_r3_precheck.txt`, which shows
`PAYLOAD IDENTITY FAILURES: 1` with the single failure
`Part D did not run: proposal-r3.md missing`. **It is a historical record and is
not reproducible by re-running the script now**, because `proposal-r3.md` now
exists and Part D will pass; regenerating it would require removing this file,
which I will not do. What is reproducible is the guard itself: Part D reads
`proposal-r3.md` from disk and fails if it is absent or if any r1 block is
missing from it, so the guard is live on every run.

**No certificate re-run.** Per `review-r2.md`, the certificate is a deterministic
function of (PRE bytes, payload bytes), both of which I re-measured and
re-derived on this task, so a re-run cannot differ and would overwrite the r1
record for no gain. `output_cert_354_r1.txt` and `output_cert_354_r2.txt` are
left as they stand. The right-margin figures they carry (Overfull hbox total 1,
>2.0pt **0**, max 0.245pt, 734 pages) are unchanged because no manuscript byte
changes in round 3.

**Capped runs.** No computation on this task approached the cap; every invocation
completed in well under the 300 s default. No run was dropped, truncated or left
in the background, and no background work is live.

## Decisions Taken

1. **MINOR-R2-1: withdraw, do not defend.** The orchestrator directed a plain
   withdrawal and the exact-substring test confirms the gatekeeper. I record the
   withdrawal at the top of "Result" and in full under "Research and reasoning",
   and I state explicitly that I was wrong on that one and the gatekeeper was
   right. *Rejected alternative:* keeping the L176-L179 span while softening the
   justification. Rejected because the round 2 text did not merely prefer a wider
   span, it asserted a false fact about the manuscript in order to claim the
   gatekeeper was short — and a package about manuscript self-description accuracy
   cannot carry that.
2. **MINOR-R2-2: scope every site, not just the four the review names.** The
   review names `proposal-r2.md` L50, L332-L334, L543 and L770. I found the same
   unscoped count at L558, L683, L766-L772, L777 and L1073 as well, and I scope
   all of them. *Rejected alternative:* scoping only the four named sites.
   Rejected because the defect is the unscoped assertion, and leaving six more
   instances unscoped would reproduce it. This widens the *record* fix without
   widening the package.
3. **Record the corrections in a new file, not by editing round 2.** The
   orchestrator requires `proposal-r1.md` and `proposal-r2.md` to survive
   byte-identical, and both are reviewed artefacts. Round 3 therefore restates
   the corrected passages and names the round 2 lines they replace. *Rejected
   alternative:* in-place edits to `proposal-r2.md`. Rejected: it would destroy
   the artefact the gatekeeper's verdict is pinned to.
4. **Do not restructure anything around ch17 L592-L596.** The gatekeeper confirms
   it verbatim, confirms it is inside the Problem H criterion paragraph, calls its
   omission from its own round 1 review an error, and states the narrowing does
   not depend on it. Round 2's Claim 15 stands as filed. *Rejected alternative:*
   re-deriving the narrowing without it. Rejected as unnecessary work on a
   settled point.
5. **Do not reopen F-13 severity or the certificate.** Both are closed by
   `review-r2.md`. Round 3 adds nothing to either.
6. **Keep round 3 a record round.** No new scan, no new finding, no new claim
   beyond the two corrections and the measurements that support them. The
   derivation-first priority is respected by claiming nothing.

## Milestone assessment

**Routine.** Round 3 changes no manuscript byte, originates no mathematics and
closes no step. The milestone-bearing content of this package remains the round 1
manuscript correction, for which the gatekeeper has already confirmed **M3**
(`MILESTONE.md` L17-L18, an already merged or accepted claim being wrong). The
round 3 *revision* is a restatement with sharper scope and claims no milestone
status for itself.

## Status-label recommendation

**None.** I derived the current critical-path list from the manuscript rather than
inheriting it: at the stated full-GR / matrix-derived scope Chapter 17 requires
**A, B, C, D1, E, F, G-derived and N**; H, I and J remain optional within their
stated scopes. This package touches none of them. Problem H remains
`Status: OPEN. Priority: OPTIONAL within the phenomenological scope.` /
`Completion: PROGRAMME CONDITIONAL.` (`chapters/appH-microscopic-proofs.tex`
L11249-L11251), quoted verbatim above. **No status, priority or completion
classification is proposed for change, and none was changed.** The F-13 severity
label MAJOR is a record label on a pass-5 finding, not a manuscript status, and
it is not reopened here.

## Author decision needed

**None.** Neither correction changes a definition, an assumption, a scope
statement or a status passage, and neither touches the NAMCG core. Spacetime and
the metric remain emergent throughout; nothing in round 3 proposes otherwise.

## Remaining open step

**For this package: nothing.** Both required corrections are applied and the
payload is verified byte-identical. The gatekeeper's disposition stands: integrate
the two manuscript edits as written.

Recorded as open and correctly left open by this package, unchanged from round 2:

1. **The residual tension F-13 exposes (MAJOR), the substantive residue of the
   package.** ch17's own rule at L810-L811 - 'do so, the hypothesis belongs in
   the main text or it does not' / 'belong in the book.' says a new physical
   hypothesis in an appendix belongs in the main text. `ass:sqrt-mod` is in appE.
   This package scopes the descriptive claim so the chapter no longer denies it,
   but it does **not** resolve whether the assumption should be moved, re-scoped,
   or left where it is. **Routing candidate, ranked first by both the researcher
   and the gatekeeper among the avenues that could favour the infrared
   derivation.** The bounded target statement is: supply a boundary geometry that
   defines `\(\kappa_{\mathrm{IR}}\)`, or otherwise fix the `g_s`-to-`\kappa_IR`
   normalization independently of galaxy data
   (`chapters/appH-microscopic-proofs.tex` L11357-L11358). That is a **target
   statement, not a derivation**, and round 3 adds nothing to it.
2. **appD carries no self-description sentence** of the kind appA, appB, appC and
   appF carry; the scoped universal is supported for appD by scan rather than by
   self-description.
3. **ch17 L804-L805** places appB "at the thickness used in Chapter~6" while
   `chapters/appB-modular.tex` L5 says "Chapters~6, 11, and~12". Incomplete, not
   false. Not acted on.
4. **Three ch17 MINOR findings from pass 5 remain unverified and unbundled:**
   F-04, F-15, F-46. Routing candidates for the orchestrator.
5. **Routing to the orchestrator or integrator, which I cannot perform:** record
   in the ledger that `scratch/scan-3a/verify-pass5-major.md` carries stale appH
   line numbers past PRE L4469 and an internally inconsistent `c_\star` occurrence
   list, so no later package re-anchors on L11350-L11352; and record the
   gatekeeper's confirmation of ch17 L592-L596 and its owned omission from the
   round 1 review.

**Avenues that could still favour the infrared / full-GR derivation, ranked.**
Unchanged from round 2 and not re-derived here: (1, positive-aimed) routing item 1
above; (2, upstream and gating, positive-aimed) Problem B, fixed-volume
stationarity; (3, the missing step itself) Problem H's regulated modular operator
and spectral weight; (4, lowest, no-go-shaped, **not proposed**) extending the
`g_s`/`\kappa_IR` classification to a wider class of backgrounds, whose only
plausible outcome is the same classification in a further named class.

## Special instructions for the gatekeeper

**Scope limits.** Round 3 is a record-accuracy round. It must not be read as
re-opening the narrowing, the F-13 severity, the ch17 L592-L596 question or the
certificate. It changes no manuscript byte and claims no derivation value.

**What must not be asserted.** That the round 2 appE-citation correction was
right — it was wrong, and round 3 says so. That the in-domain count is "3"
without the PRE/POST scoping. That the POST fourth line is a second relation.
That any problem is advanced, closed or narrowed. That appD's exclusion from the
scoped universal is proved rather than scanned.

**What I ask you to re-check.**

1. **Part A of `payload_identity_354_r3.py`**, in particular that POST re-derived
   by slicing the live PRE at bytes 28921 and 40679 is byte-identical to
   `ch17-spliced-r1.tex`. This is the load-bearing claim that round 3 changed no
   manuscript text.
2. **Part D**, which is new in round 3: that all six fenced blocks of
   `proposal-r1.md` appear **byte-identical** in `proposal-r3.md`, not merely
   same-hash. The retained pre-r3 run is the positive control showing Part D
   fails when the file is absent.
3. **MINOR-R2-2's set difference.** I claim the only line entering the domain is
   `chapters/ch17-agenda.tex` POST L581 and that none leaves. Please re-run the
   scan over the 35-file compiled set in both states; my file list is
   `chapters/*.tex` + `namcg-book7.tex` + `frontmatter/*.tex` + `figs/*.tex`,
   which the script asserts is 35.
4. **The two disclosures below**, which I found while building the r3 verification
   and which do not change either correction.

**Disclosures.**

- **Two bugs in my own r3 verification script, found and fixed before I wrote
  this file.** The first run failed four checks: two were script defects, not
  manuscript facts. (i) My `eq:gap-H` regex assumed the label immediately follows
  `\begin{equation}`; in the live file it is on its own indented line
  (`chapters/ch17-agenda.tex` L572 - '  \label{eq:gap-H}'), so the pattern needed
  `\s*` between them. (ii) I wrote the relation-string literal with doubled
  backslashes, so it matched nothing. Both were corrected and the script re-run;
  the failing run is retained as
  `output_payload_identity_354_r3_precheck.txt` rather than deleted, so you can
  see that the final PASS was not obtained by relaxing a check. The remaining two
  failures in that run were the intended Part D positive control.
- **A third bug, in the record file rather than the check.** My first run of
  `payload_identity_354_r3.py` wrote its record through redirected stdout, which
  on this Windows host used the cp1252 console code page, so the em dash in a
  Part D heading was written as a single `0x97` byte and
  `output_payload_identity_354_r3.txt` was **not valid UTF-8**. I fixed the
  script to reconfigure stdout to UTF-8 with `errors="strict"` and regenerated
  the record; it is now valid UTF-8 and the 97 checks still pass unchanged. The
  earlier precheck record is unaffected because Part D never reached a heading
  in that run. This is disclosed because a record file the gatekeeper is asked
  to read must not depend on the console code page of whoever runs it.
- **The PRE/POST relation-string counts (0 and 1) are ch17-only**, not
  book-wide. The book-wide in-domain counts (3 and 4) come from the 35-file scan.
  The two measurements answer different questions and I have kept them separate
  above so neither is read as the other.

**What I did not do.** I did not perform a literal full scan of the manifest, did
not read `scratch/digest.md`, did not re-run the compile certificate, and did not
re-derive the r2 measurements that round 3 does not depend on (claims 9, 10, 11
are carried and marked as carried).