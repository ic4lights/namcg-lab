# Proposal 247-b-stationarity-first-number, round 2

Round 2 of the item-247 package, addressing `review-r1.md`
(verdict `ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR,
RESEARCHER-DECISION | PROGRESS: first | OPEN: 1/1`). The central correction is settled and is
**not** re-litigated here. This round applies the wording corrections F1-F3, fixes the pack records
F4-F7, takes the optional F8, and regenerates the whole reproduction pack and the out-of-repo
compile certificate on the new bytes.

## Result

**All eight findings are addressed. The mathematics is unchanged from round 1.** Round 2 adds no new
derivation, changes no equation, introduces no new object, and closes nothing. What changes is:

1. **A fourth exactly-once in-line edit, R3** (F1). The sentence that states the corrected constant
   mode now names the condition that defines the space it comes from, nine lines after the display
   that states the ordinary-trace constraint. The juxtaposition the review identified — a profile
   value that contradicts the constraint displayed above it, signposted only implicitly — is removed
   in the sentence itself, not only in the inserted paragraph.
2. **Three payload wording corrections** (F2, F3, F8): the shape fork is named as an open question
   rather than asserted as an equivalence between two presentations of one family; the notation
   collision \(g_1,g_2\) is removed in favour of the explicit diagonal; the finite-text negative is
   phrased as "recorded in this appendix" rather than "given in this appendix".
3. **Corrected pack records** (F4, F5, F6, F7): the kit control count, the citation range for the
   named missing datum, the object-level scan's hypothesis class with a per-line classification of
   every broadened hit, and the reported line-count figure.

**The round-2 byte chain (every intermediate regenerated; the round-1 POST is superseded).**

| stage | sha1 | bytes | note |
|---|---|---|---|
| PRE — live `chapters/appH-microscopic-proofs.tex` | `df10164ac15ceef5e7312fb83f1a888a0dc78a45` | 1,396,124 | 7,238 CRLF; **unchanged pin**, as the review requires |
| after R1 (+20 B) | `5c5b0b7c072f6bbd2d1bd7feae6907dc01e059e1` | 1,396,144 | |
| after R2 (+102 B) | `c42957d832a5a65fbd61beee0e5d498085207950` | 1,396,246 | |
| after R3 (+65 B) | `915403a1ff9fc37450b4766f37ccb579b567d492` | 1,396,311 | 7,240 CRLF |
| INS — `payload_r2.tex` | `3b4af502707a36fcc4cc0279f020670e6034d108` | 3,748 | 56 CRLF (round 1: 3,779 B / 57 CRLF) |
| **POST — `appH-spliced-r2.tex`** | **`0658413f502579940f39d536d4abae9e960cf059`** | **1,400,059** | **7,296 CRLF; the live pin for integration** |
| superseded — round-1 POST | `b3da3240d50fd40fc838d7b28456ec4c7b500d70` | 1,400,025 | recorded for the audit trail; **must not be used** |

Byte accounting, recomputed independently of `payload_kit` by `verify_splice247r2.py` (S5):
\(1{,}396{,}124 + 187 + 3{,}748 = 1{,}400{,}059\), where 187 = 20 + 102 + 65 is the total of the
three in-line corrections. Backslash accounting (S6): 75,536 in POST = 75,384 in PRE + 152 in the
payload. Anchor: PRE line 2314 → POST line 2370; the payload occupies POST lines 2314-2369 (round 1
reported 2314-2370, one line longer, because the payload lost one CRLF in the F2/F3 rewording).

The POST is reproduced **twice, by two implementations that share no code**: by
`make_payload247r2.py` (which uses `payload_kit`) and by `verify_splice247r2.py` (which does not
import `payload_kit` at all and rebuilds the POST from its own `own_to_crlf()` and `build()`).
Both give `0658413f502579940f39d536d4abae9e960cf059` / 1,400,059 B. The generator is deterministic:
re-running it and comparing with `cmp` reports the output file identical.

**What this does NOT do** (carried forward from round 1, unchanged in substance, updated where
round 2 touched the wording). It does not supply the deformation \(B\) representing the block in the
replica action, the map from the auxiliary scaffold \(g^{(0)}\) to the emergent metric, or the area
variation — the three inputs recorded as not supplied at appH **L2753-2758** (F5 tightens the range
round 1 gave as L2745-2758). It does not determine whether the branch-locus-supported \(P\) is a
member of the one-parameter family \(P=\tfrac12A_1(\mathbb I+\lambda A_1)\); round 2 makes this
*more* explicit, not less (F2). It does not evaluate
\(\partial_\varepsilon S_D\) for any nontrivial deformation. It does not change the transversality
equation \(2(a+tb)'+b=0\), the dimension of the solution space, the count \(N(N+1)/2-1\), or the
bounded no-go at appH L2295-2310, nor does it extend that no-go to any wider class. It does not
touch any status, priority or completion label. Problem~B remains OPEN / CRITICAL PATH /
PROGRAMME CONDITIONAL.

## Target and status

Unchanged from round 1, re-verified against live bytes this round.

Edge `B.missing-step-tensor-block-stationarity`, chain-3 head, rank 10 in
`reports/graph/frontier.yaml`.

Live ledger label, `chapters/appH-microscopic-proofs.tex` L2202-2205:

> Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived.

**Original target:** derive \(\delta S_D=0\) for fixed-volume tensor-block variations from the
microscopic matrix action, not only for conformal variations
(`chapters/ch17-agenda.tex` L664-665).
**Dependencies:** `ass:dictionary` (defined `ch03-matrix-action.tex`), `ass:emergent-op` (defined
`ch08-heat-kernel.tex`), plus the upstream gating problem A.
**Classification of this package:** PROGRAMME-CONDITIONAL. No dependency of the original target is
discharged, and round 2 discharges none.

The PLAN-HAZARD 1 adjudication of round 1 stands and is not revisited: the counted family and its
constraint live in the Poisson-limit chart, so every statement here invokes `ass:dictionary`; the
*computation* is not blocked and may be recorded, but any *derivation of B* built on it is DERIVED
only after Problem A (`ch17-agenda.tex` L671-676). PLAN-HAZARD 3 (the shape fork) is now handled
more conservatively than in round 1, per F2: the payload names the fork as recorded OPEN and asserts
no equivalence between its two presentations.

**Byte-integrity of the status passage.** The ledger label block at appH L2202-2205 is byte-intact:
PRE lines 1-2282 are byte-identical to POST lines 1-2282 (`verify_splice247r2.py` S8, asserted by
byte comparison, not by line count), the `STATUS_BLOCK` literal occurs exactly once in both PRE and
POST, and the payload's closing status line is the mandated
`Problem~B remains open and PROGRAMME CONDITIONAL.`

## Source reading

**Digest + targeted reads.** No full scan is claimed, and none is required of me this round: the
package changes no definition, no assumption, no scope statement and no status passage, so
CLAUDE.md rule 3(c) is not triggered. Rule 3(b) is triggered by the gatekeeper's M3 assessment, and
the gatekeeper recorded that it did not perform the scan either; that pass belongs to the
orchestrator's dispatch, not to this revision.

Files read in full or in the quoted ranges this round, all against live bytes:

| file | sha1 | what was read |
|---|---|---|
| `CLAUDE.md`, `.claude/agents/researcher.md` | — | read in full at dispatch |
| `proposals/247-b-stationarity-first-number/review-r1.md` | 27,099 B | read in full (findings F1-F8, corrected snippets R3 / F2 / F3 / F7, "Scope of what is established", "Recommended disposition", "Milestone and flag reasoning") |
| `proposals/247-b-stationarity-first-number/proposal-r1.md` | 44,472 B | re-read in the ranges this round amends: L43-48 (F6/F7 figures), L50 and L621 (F5 citation), L289-310 (claim table), L311-448 (proposed changes), L449-546 (pack), L547-672 (decisions through special instructions) |
| `chapters/appH-microscopic-proofs.tex` | `df10164ac15ceef5e7312fb83f1a888a0dc78a45`, 1,396,124 B, 7,238 CRLF | L2200-2206 (status block), L2278-2300 (the counted family, the three edit anchors, the start of the bounded no-go), L2295-2312 (the bounded no-go in full), L2745-2762 (F5: the named missing datum), L3088-3092 (checking the ledger's "appH L3090" reference), L3152-3163 (appH L3159) |
| `reports/ledger.md` | `c7e412cdd9098d98f42d06fe1bd7555e515c86a4`, 1,248,086 B, 8,699 LF lines, 0 CRLF | L8570-8590 (the `## 246` block, for the F6 external-record check and the follow-up lead) |
| `reports/graph/frontier.yaml` | 4,042,008 chars | searched for the F6/F7 figures (0 hits); no line relied on |
| `MILESTONE.md` | `9bf988a16eb179241cabe0953fdada3663d76984`, 3,879 B | read in full this round, to ground the milestone assessment (round 1 did not read it) |
| `scripts/payload_kit.py` | (read-only) | `splice_report`, `compile_cert`, `main` CLI, re-read for the cert invocation |

Not read: the remaining 26 chapter files, `bib/`, `code/`, `figs/`, `frontmatter/`,
`chapters/ch17-agenda.tex` beyond the two lines quoted above. `scratch/digest.md` was not re-hashed;
the anchor-critical pins were measured directly instead, per the standing note that
`make_digest --check` is vacuous on this permanently-dirty tree.

## Research and reasoning

### (0) Finding-by-finding response to `review-r1.md`

**F1 (MAJOR) — residual internal inconsistency left by Edit 2. ADDRESSED, option (a) taken.**

The review's diagnosis is correct and I do not dispute it. After R1, the display at appH L2278-2282
states \(c=-a-\tfrac{t}{2}b\) for the family whose constraint is the ordinary trace; R2 then puts
\(c=-\theta_1^2\theta_2^{-2}C\) into a sentence whose grammatical subject is still "the fixed-volume,
transverse, rotation-invariant tensor-block deformation space" derived from that family. At
\((a,b)=(C,0)\) the display gives \(c=-C\) and the edited sentence gives
\(c=-\theta_1^2\theta_2^{-2}C\); the two agree only on the isotropic locus. The resolving paragraph
was 19 lines further down, after the bounded no-go.

*Action.* R3 is added as a fourth exactly-once in-line edit, using the review's recommended text
**verbatim**. It lands at PRE L2291-2292, inside the same sentence R2 amends at L2293. The
integrated sentence reads:

> whose general solution is \(a=-tB(t)-\int^{t}\tfrac12 B+C\) for arbitrary \(B\) and constant \(C\);
> **imposing the \(G\)-trace condition in place of the ordinary one,** the fixed-volume, transverse,
> rotation-invariant tensor-block deformation space is one free function together with the
> one-parameter constant mode \(a=C,\ b=0\ \bigl(c=-\theta_1^2\theta_2^{-2}C\bigr)\), the constant
> relative rescaling of the two blocks; on the isotropic locus \(\theta_1^2=\theta_2^2\) this is
> \(c=-C\).

The signpost is now in the sentence, not 19 lines away. The antecedent chain for "the ordinary one"
is: the display at L2281 (\(c=-a-\tfrac{t}{2}b\)) → R1 at L2283, which now names that condition
"vanishing ordinary trace" → R3 at L2291, which names the replacement. The chain is eight lines long
and every link is in the same paragraph; the payload itself uses the phrase "the ordinary-trace
condition" at its L16, so the two texts agree on the name.

*Two records of accuracy, so the gatekeeper does not read them as edits to the anchor.* (i) The
review places R3 at "appH L2290-2291"; against live bytes the anchor occupies **L2291-2292** (the
text begins on L2291 with "and constant \(C\);"). The anchor *text* is verbatim what the review
gave and occurs exactly once, at offset 337821, 121 bytes. I used the text, not the line numbers, as
the anchor, per the rule that a line citation is a place to read and not evidence. (ii) R3's anchor
does not overlap R2's: R3 ends at offset 337942, R2 starts at 337985, and the 43-byte gap between
them is ` together with the one-parameter constant\r\n`. Pairwise disjointness of all three edit
intervals is asserted by the generator, with an injected positive control that proves the assertion
fires on overlapping intervals.

*Options rejected.* (b) moving the resolving paragraph to immediately after L2293: rejected, because
the payload's own backward references ("the counted family displayed above", "the bounded no-go
recorded above") would both break, and the paragraph would land between the no-go's statement and
its hypotheses, which is worse than the juxtaposition it fixes. (c) leaving it as-is: rejected by the
review and by me; it recreates the condition that produced the original error.

**F2 (MAJOR) — payload ambiguity that reopens an established result and asserts the open fork.
ADDRESSED, verbatim.**

Both halves of the finding are correct. "It does not determine whether the one-parameter family
\(P=\tfrac12A_1(\mathbb I+\lambda A_1)\) lies in the solution set" reads, against appH L2263-2267
(\(G_1=A_1^{-1}\) invertible makes the solution set exactly that family), as if an established
result were in doubt, and "the solution set" was undefined inside the payload. "The polynomial family
and the branch-locus support are alternative presentations of the solution family" asserted exactly
the equivalence that appH L2269-2272 records as OPEN and that this package's own claim table
(proposal-r1.md L304) lists as open.

*Action.* `payload_r2.tex` L44-48 now reads, verbatim as the review recommended:

```latex
Second, it does not resolve the shape fork recorded above: whether the \(P\) supported at the branch
locus in this class is a member of the one-parameter family
\(P=\tfrac12\,A_1\bigl(\mathbb I+\lambda A_1\bigr)\), which is the solution set of the all-\(B\)
criterion, is not determined here because the explicit form of that \(P\) is not given.
```

The open question is named ("the shape fork recorded above"), "the solution set" is scoped to "the
solution set of the all-\(B\) criterion" so it is defined inside the payload, and no equivalence
between the two presentations is asserted. The compile certificate probes the new wording directly:
`it does not resolve the shape fork recorded above` → 1 occurrence.

**F3 (MINOR) — notation collision. ADDRESSED.**

Correct, and verified against live bytes this round rather than taken on report. appH **L6221** defines
\(g_2=\vartheta^{-2}[1-\tfrac32c_0\operatorname{arctanh}c_0-\tfrac12(\vartheta-1)]\) as "the finite part
of \(\langle(v^0)^4/(v\cdot v)^2\rangle\", and the same line carries the warning "(in the next display
\(g^2\) is its square, not the coupling)"; \(g_2\) is then used at L6223, L6225 and L6233. So the symbol
is taken, the warning is real, and reusing \(g_1,g_2\) for the block metric values would collide. Decision 7
of round 1 declined to reuse \(b\) for exactly this reason.

*Action.* `payload_r2.tex` L6-7 now reads
`With \(G=\operatorname{diag}(\theta_1^{-2},\theta_1^{-2},\theta_2^{-2},\theta_2^{-2})\), the`, and
the corroboration sentence (L22-25) writes \(F^2\) and \(\beta^2\) for the two block values. Verified
by token count: `g_1` occurs 0 times and `g_2` occurs 0 times in `payload_r2.tex`. Option (b) of the
review (rename to \(\gamma_1,\gamma_2\)) was not taken; the explicit diagonal is strictly shorter and
consistent with Decision 7.

**F4 (MINOR) — reproduction-pack count wrong. ADDRESSED, and the diagnosis sharpened.**

The count is corrected to **22**. One refinement of the review's diagnosis, recorded because it
matters for where the error was: the round-1 *run* was not wrong. `guard-run-r1.txt` lines 3-24 are
22 `CTRL-FIRED` kit lines, none dead. The error was in the *proposal text* at proposal-r1.md L502,
which said "(21 controls, all FIRED)". So this is a transcription error in the pack, not a missing
guard.

*Action.* `guard-run-r2.txt` now prints an explicit summary line `KIT-CONTROLS 22, DEAD 0`
immediately after the 22 control lines, so the count cannot drift from the run again. The kit lines
are byte-identical between the two rounds (the same 22 guards); the generator's own controls grew
from 11 to 16 because R3 adds four (exactly-once, not-the-identity, signpost-names-the-\(G\)-trace
condition, signpost-is-not-a-no-op) and the disjointness assertion adds one. Total `CTRL-*` lines in
`guard-run-r2.txt`: 38 = 22 kit + 16 own, all fired, 0 dead.

**F5 (MINOR) — citation range loose. ADDRESSED.**

Verified against live bytes. appH **L2753-2758** is the sentence that records the inputs as not
supplied:

> Applying the identity to non-conformal tensor-block variations still requires a specified source or
> background deformation representing that block in the replica action, together with the map from
> the auxiliary scaffold \(g^{(0)}\) to the emergent metric and the corresponding area variation.
> Those inputs are not supplied by the displayed microscopic action. Problems~B, C, D, F and~G remain
> open.

L2745-2752 is the preceding \(\partial_n\langle\mathcal I_n\rangle_n|_{n=1}=\langle\mathcal
I_1\rangle_1\) identity and the replica-formula caveat, as the review says.

*Action.* Every citation of the range in this proposal is L2753-2758 (Result; Claim classification;
Remaining open step). Round 1's L50 and L621 are superseded. No manuscript impact: the payload cites
no line numbers, and the certificate confirms this by containing no such probe. The review's note
that ledger `## 246` cites L2753-2757 is consistent with the live text (the sentence runs to L2758,
which also carries "Problems~B, C, D, F and~G remain open").

**F6 (MINOR) — "exactly 3 bridge lines" overstates completeness. ADDRESSED; the figure is
reproduced and its hypothesis class stated.**

The finding is correct: "exactly 3" was an artifact of the four chosen object-2 strings. I
reproduced the review's broadened scan and it agrees line for line. `gapscan247r2.py` prints both
string lists verbatim, because a string scan is only as meaningful as its lists:

```
OBJ1_BROAD = ['A_n', 'G_n', 'A_1', 'G_1', 'Z_n', 'S_{E,n}', 'c_n', 'G_1BG_1P',
              'block quadratic form', 'conical-contact']
OBJ2_BROAD = ['Theta', 'delta G', 'varpi', 'delta rho', 'delta omega', 'g^{(0)}']
```

Results, all from `gapscan-r2.txt`:

- The round-1 narrow scan still returns **3** bridge lines (appH L3053, L3097, L3424), so round 1's
  number is reproduced, not retracted.
- The broadened scan returns **7** lines: L2763, L3053, L3097, L3177, L3424, L3469, L6388.
- Dropping `c_n` from `OBJ1_BROAD` returns **exactly the review's 6**: L2763, L3097, L3177, L3424,
  L3469, L6388. The script asserts `review set == (broad minus c_n)` → True and
  `broad is a superset of the review set` → True, and names the single differing line (L3053).
  So the two counts differ on exactly one line, and that line is a setting sentence ("Keep the
  notation \(c_n\) of the preceding paragraph and the setting of the paragraph on the replica cone
  coefficient"), not a map.
- The round-1 narrow list and the broad list are *not* nested in the way the numbers suggest: the
  intersection of the review's 6 with round 1's 3 is {L3097, L3424}. L3053 is a narrow-list bridge
  but not a broad-list intersection; L2763, L3177, L3469, L6388 are broad-only.

Per-line classification of all seven broad lines, which is the substantive content of the finding:

| line | match | what the line actually is |
|---|---|---|
| appH L2763 | `Z_n` / `Theta` | "Replica on the matrix chart": \(Z_n\) is the replica partition function on the \(n\)-sheeted cover, \(\Theta\) a background field pulled back to it. No tensor-block deformation, no conical operator. |
| appH L3053 | `c_n` / `Theta` | carried-over notation plus the radial block background class. A setting sentence. |
| appH L3097 | `Z_n` / `Theta` | **name collision**: the match is \(\mathbb Z_n\), the cyclic group acting on the matrix index, not the replica partition function. Carries no replica quantity at all. |
| appH L3177 | `Z_n` / `\delta G`, `varpi`, `\delta\rho` | first-order area response. \(Z_n\) genuine; \(\delta G\) the background metric perturbation below the slice; the `P` here is the chart reflection "the reflection \(P\) of the preceding paragraph", not the conical-contact operator. |
| appH L3424 | `Z_n` / `Theta`, `varpi` | \(\ln Z_n\) genuine; radial block background; the `P` is "the reflection \(P\) of the chart", not the conical operator. |
| appH L3469 | `A_1` / `Theta` | **name collision**: \((A_1,A_2)\) are components of the gauge one-form \(A=A_\nu dx^\nu\). The `P` discussed is the chart pairing/pullback. |
| appH L6388 | `A_1` / `Theta` | **name collision**: \((A_1J)^a\) are fuzzy-sphere matrix coordinates; \(\Theta_f\) are interval projectors, not the block-class \(\Theta\). |

No broad line carries a tensor-block object, a realization-map verb, or an identifier of the
conical-contact operator; the script asserts the last of these as a sharper invariant (`P_ID`) than
round 1 had, and it holds. Three of the seven hits are pure name collisions, which is the strongest
form of the review's point: broadening the vocabulary increases hits without increasing content.

**Hypothesis class of the F6 negative result** (this is what any figure quoting it must carry):
line-local co-occurrence over the two printed string lists, in the 30 `chapters/*.tex` files at appH
sha1 `df10164ac15ceef5e7312fb83f1a888a0dc78a45`. The 0-hit intersection over the *listed* strings is
line-independent; the per-line classification above is **not** — it depends on my reading of seven
lines, which the gatekeeper should re-read. This is a statement about the recorded text, not a proof
that no realization map exists.

*The review's required action is not triggered.* It asked that any "exactly 3" figure reaching
`reports/ledger.md` or `reports/graph/frontier.yaml` carry its hypothesis class. I counted occurrences
in both files: "bridge line" 0, "17,092" 0, "17092" 0, "17062" 0, "17,062" 0, "gapscan" 0 in each.
The bare figure never reached either external record, so nothing outside this proposal folder needs
correcting on this point, and I have written to neither file.

**F7 (MINOR) — reported line total inflated. ADDRESSED; the figure is adopted, the stated mechanism
is narrowed.**

The required figure is adopted: **17,062**. Round 1's proposal-r1.md L44 said "17,092 CRLF lines",
which is wrong on both counts — it is neither the number of CRLF terminators nor the number of text
lines. `gapscan247r2.py` now prints all four quantities with their definitions and asserts the
identities, so the figure is reproducible rather than asserted:

```
files scanned                              30
CRLF terminators   sum(text.count(CRLF))   17062
round-1 split() total                      17092  (= terminators + 30)
text lines  (terminators + unterminated)   17091  (= terminators + 29)
files ending in CRLF                       1  (appH-microscopic-proofs.tex)
identities hold                            YES
REPORTED FIGURE (round-2): 17062 CRLF-terminated lines across 30 files
```

*The narrowing, stated rather than hidden.* The review's mechanism is that `split('\r\n')` "yields a
trailing empty element" per file. That is literally true for **one** of the 30 files: only
`appH-microscopic-proofs.tex` ends in a CRLF terminator. The other 29 chapter files have **no final
line terminator at all**, so for those the extra `split()` element is a real unterminated last line,
not an empty string. The arithmetic the review requires is unaffected — 17,092 − 17,062 = 30 = the
file count either way — and the required figure 17,062 is adopted unchanged, as is the review's own
point that matching is unaffected because empty strings match nothing. Only the stated mechanism is
narrowed. I record this because a gatekeeper re-running the check with the review's mechanism in
mind would find 1 of 30 and could otherwise read my output as a discrepancy.

**F8 (MINOR, optional) — unconditional phrasing on a finite-text negative. TAKEN.**

`payload_r2.tex` L51-52 now reads "and no map between the two is recorded in this appendix". The
change is phrasing only, as the review says: proposal-r1.md L303 already classified the scan as "not
a proof of impossibility" and Decision 5 stated the limit. The certificate probes it:
`no map between the two is recorded` → 1 occurrence.

### (a) The round-2 edit geometry

Four exactly-once in-line edits and one insertion, all in one file, all against the unchanged PRE
pin. Offsets and line numbers are from `verify_splice247r2.py` S3, measured on live bytes:

| edit | PRE offset | bytes old → new | delta | PRE lines | span |
|---|---|---|---|---|---|
| R1 | 337328 | 251 → 271 | +20 | 2283-2285 | the sentence naming the trace type |
| R3 | 337821 | 121 → 186 | +65 | 2291-2292 | the signpost (F1) |
| R2 | 337985 | 81 → 183 | +102 | 2293 | the corrected constant mode |
| INS | 339253 | 3,748 | +3,748 | inserted before live PRE L2312 | the resolving paragraph |

Gaps, so the disjointness claim is checkable: R1 ends at 337579 and R3 starts at 337821, a 242-byte
gap containing the transversality display and the start of the general solution; R3 ends at 337942
and R2 starts at 337985, a 43-byte gap ` together with the one-parameter constant\r\n`. The
generator applies R1, R2, R3 in that order and asserts pairwise disjointness of the three intervals
before applying any of them; R3's anchor sits at a lower offset than R2's, so applying R2 first does
not move R3's anchor.

*Line-coordinate convention.* All offsets and all line numbers in the table above are in **live PRE**
coordinates, i.e. against `chapters/appH-microscopic-proofs.tex` at sha1
`df10164ac15ceef5e7312fb83f1a888a0dc78a45` before any edit. `splice-report-r2.txt` and
`guard-run-r2.txt` print the insertion anchor as "PRE line 2314", which is the **corrected**-PRE
coordinate. The two differ by two lines, and only R2 causes it:

```
R1  251 B -> 271 B   CRLF 2 -> 2   (delta 0 lines)
R2   81 B -> 183 B   CRLF 0 -> 2   (delta +2 lines)
R3  121 B -> 186 B   CRLF 1 -> 1   (delta 0 lines)
total +187 B, +2 CRLF
```

So the insertion anchor is live PRE L2312 (offset 339253), corrected PRE L2314, POST L2370; the
payload occupies POST lines 2314-2369. The corrected PRE is 1,396,311 B / 7,240 CRLF, and
`verify_splice247r2.py` S7 checks `7296 = 7240 + 56` against the corrected PRE, not the live one.
Round 1 reported the same anchor as "live L2312" and the same POST line 2371; the POST line moved to
2370 only because the round-2 payload is one CRLF shorter than the round-1 payload.

### (b) The mathematics is unchanged

No equation in this package changed between rounds, so no derivation is new. The load-bearing
computations are the ones the gatekeeper already has:

\(\operatorname{Tr}(G^{-1}\delta G)=\theta_1^2(2a+tb)+2\theta_2^2c\) on the counted ansatz, with
\(G=\operatorname{diag}(\theta_1^{-2},\theta_1^{-2},\theta_2^{-2},\theta_2^{-2})\) and
\(G^{-1}=K=\operatorname{diag}(\theta_1^2,\theta_1^2,\theta_2^2,\theta_2^2)\); the ordinary-trace
condition \(c=-a-\tfrac t2 b\) and the \(G\)-trace condition
\(c=-\tfrac{\theta_1^2}{\theta_2^2}(a+\tfrac t2 b)\) coincide as equations exactly at
\(\theta_1^2=\theta_2^2\); transversality \(2(a+tb)'+b=0\) is \(\theta\)-independent, so both
closures leave one free function plus one constant mode; the fixed-volume constant mode is
\((C,0,-(\theta_1^2/\theta_2^2)C)\), proportional to
\(\operatorname{diag}(1,1,-\theta_1^2/\theta_2^2,-\theta_1^2/\theta_2^2)\); and the corroboration at
appH L3381, \(\delta G=2\phi(G_\perp-G_\parallel)\), is \(G\)-traceless with ordinary trace
\(4\phi(F^2-\beta^2)\). Both verification scripts were re-run on the round-2 tree and are green:
`verify247.py` 34 checks / 14 positive controls / 0 failures; `verify247b.py` 17 checks / 5 positive
controls / 0 failures.

One consistency point worth recording, because F1 is about exactly this kind of juxtaposition. The
bounded no-go at appH L2299-2301 says the only first-order direction with \(\delta\rho=0\) for which
the scalar, connection and ghost operators are all \(P\)-invariant is "the constant relative
rescaling of the two blocks". That is a \(\delta\rho=0\) statement naming a *direction*, and the
corrected mode is that direction: the payload states it as proportional to
\(\operatorname{diag}(1,1,-\theta_1^2/\theta_2^2,-\theta_1^2/\theta_2^2)\) and does **not** claim the
mode satisfies \(\delta\rho=0\). The review's "Not findings" section reaches the same conclusion. No
edit at L2295-2310 is proposed.

Similarly, appH L3159 ("Since \(\sqrt G=\rho^2\), these are the variations at fixed \(G\)-volume
density, and \(\delta G\) is traceless") is **not** edited, and round 1's Decision 4 stands: the
statement is locally justified by its own preceding clause, and appH L3381 exhibits a \(G\)-traceless,
non-ordinarily-traceless \(\delta\rho=0\) direction. The review's "Not findings" section agrees, while
noting L3159 "stays ambiguous". It is recorded as a follow-up lead in JOURNAL.md, not fixed, per the
dispatch's scope discipline.

### (c) Literature

No citation is added, changed or removed. `citecheck.py` was not run, because the payload introduces
no `\cite` and no BibTeX record. Nothing in this round rests on a literature claim.

## Claim classification

Round 1's table is carried forward unchanged except where F5-F7 amended a record; new round-2 rows
are marked.

| claim | class |
|---|---|
| \(\operatorname{Tr}(G^{-1}\delta G)=\theta_1^2(2a+tb)+2\theta_2^2c\) on the counted ansatz | established derivation (verify247.py C5, verify247b.py C11a) |
| \(\operatorname{Tr}(G^{-1}\delta G)=4\,\delta\ln\rho\) for general antisymmetric \(\delta\Theta\) | established derivation (verify247.py C2) |
| the ordinary-trace and fixed-volume constraints coincide iff \(\theta_1^2=\theta_2^2\) | established derivation (verify247.py C5c, verify247b.py C11c) |
| the appH L3381 \(\delta G\) is \(G\)-traceless with ordinary trace \(4\phi(F^2-\beta^2)\) | established derivation (verify247b.py C10, C10b) |
| transversality is \(\theta\)-independent; the solution space is unchanged | established derivation (verify247.py C6, verify247b.py C11d) |
| the fixed-volume constant mode is \((C,0,-(\theta_1^2/\theta_2^2)C)\) | established derivation (verify247b.py C11e) |
| that mode is the constant relative rescaling of the two blocks for all \(\theta_1\theta_2\neq0\) | established derivation (verify247.py C4, C7, C12, C12d) |
| appH L2281/L2293 record the ordinary-trace representative, not the fixed-volume one | established (verify247.py C5, verify247b.py C11e), corroborated by appH L3381 |
| the bounded no-go's statement and hypothesis class are unaffected | established, by inspection of appH L2295-2310 (it names a direction, not coordinates) |
| appH L3159 is locally justified and is not edited | established by reading its own preceding clause; the residual ambiguity is **recorded, not resolved** |
| R3 removes the F1 juxtaposition inside the sentence | established by byte comparison of the edited sentence (S3, S9) and by the cert probe `condition in place of the ordinary one` → 1 |
| the round-2 POST is `0658413f...` / 1,400,059 B | established, reproduced by two independent implementations (generator + verify_splice247r2.py) |
| 17,062 CRLF terminators across the 30 chapter files | established, measured and identity-checked (gapscan247r2.py F7 block) |
| the review's stated F7 mechanism holds for 29 of the 30 files | **disputed, with reason**: it holds for 1 of 30; the other 29 files have no final terminator, so their extra `split()` element is a real line. The figure and arithmetic are adopted. |
| no line of any `chapters/*.tex` supplies a realization map for \(B\) or \(P\) | **conditional**: reproducible obstruction over the stated hypothesis class (the two printed string lists, line-local co-occurrence, 30 files at the pinned sha1); **not** a proof of impossibility |
| the per-line classification of the 7 broad lines | **input** (my reading of 7 lines); re-readable, and the one part of F6 that is not mechanical |
| fixed volume is equivalent to \(\operatorname{Tr}(G_1B)=0\) when \(B\) is generated by a metric variation, so the corrected constraint changes the admissible \(B\) | **conditional** result (verify247.py C8), conditional on the unsupplied chart-to-matrix map |
| the explicit branch-locus \(P\) exists and is polynomial in \(A_1\) | **unresolved**; the shape fork is OPEN and round 2 asserts nothing about it (F2) |
| a derivation of B invoking `ass:dictionary` becomes DERIVED only after Problem A | established, quoted from ch17 L671-676 |
| the five ranked avenues in the review's "Scope of what is established" | **input** (the gatekeeper ranks; it does not originate). Round 2 neither re-ranks nor re-derives them. |

No phenomenological input, no fit and no conjecture is used anywhere in this package.

## Proposed changes

One file: `chapters/appH-microscopic-proofs.tex`. Four in-line corrections and one insertion, applied
in this order by `make_payload247r2.py`. Everything not named below is byte-identical to PRE.

### R1 (in-line, replaces two sentences) — unchanged from round 1

Anchor: the sentence beginning `have vanishing trace identically in the two profiles` at PRE L2283
and ending `is traceless.` at PRE L2285. Offset 337328, 251 bytes, exactly once.

Replaced (exactly, CRLF-joined):

```latex
have vanishing trace identically in the two profiles \(a,b\), and the paragraph on rotation-covariant directions records the first-order
\(\delta\rho=0\) directions as the variations at fixed \(G\)-volume density, on
which \(\delta G\) is traceless.
```

Replacement (+20 B):

```latex
have vanishing ordinary trace identically in the two profiles \(a,b\). The paragraph on rotation-covariant directions records the first-order
\(\delta\rho=0\) directions as the variations at fixed \(G\)-volume density, on which the
\(G\)-trace of \(\delta G\) vanishes.
```

**Kept unchanged:** the display at L2278-2282, including `c=-a-\tfrac{t}{2}\,b`, which is not removed;
the sentence beginning `Imposing transversality, which the gauge fixing of` at L2285 and everything
after it; the whole paragraph L2274-2293.

### R2 (in-line, replaces one sentence) — unchanged from round 1

Anchor: PRE L2293, offset 337985, 81 bytes, exactly once.

Replaced:

```latex
mode \(a=C,\ b=0\) \((c=-C)\), the constant relative rescaling of the two blocks.
```

Replacement (+102 B):

```latex
mode \(a=C,\ b=0\) \(\bigl(c=-\theta_1^2\theta_2^{-2}C\bigr)\), the constant relative
rescaling of the two blocks; on the isotropic locus
\(\theta_1^2=\theta_2^2\) this is \(c=-C\).
```

**Kept unchanged:** the preceding sentence (as amended by R3) at L2290-2292; the bounded no-go
paragraph L2295-2310 in full, including L2299-2301.

### R3 (in-line, replaces part of one sentence) — NEW in round 2, F1

Anchor: PRE L2291-2292, offset 337821, 121 bytes, exactly once. Verbatim from the review's "Corrected
snippet R3", with the line range corrected from L2290-2291 to L2291-2292 against live bytes.

Replaced:

```latex
and constant \(C\); the fixed-volume, transverse, rotation-invariant tensor-block
deformation space is one free function
```

Replacement (+65 B):

```latex
and constant \(C\); imposing the \(G\)-trace condition in place of the
ordinary one, the fixed-volume, transverse, rotation-invariant tensor-block deformation space is one free function
```

**Kept unchanged:** the words `and constant \(C\);` and `the fixed-volume, transverse,
rotation-invariant tensor-block deformation space is one free function`, which are carried through
verbatim; the transversality display at L2287-2289; the general solution at L2290. R3 adds words and
removes none.

### INS (insertion before a unique anchor) — payload reworded per F2, F3, F8

Anchor, quoted verbatim and confirmed to occur exactly once at **live PRE L2312** (offset
339253). It is line 2314 of the *corrected* PRE and line 2370 of POST; the splice report prints the
corrected-PRE coordinate. See the coordinate note below.

```latex
\paragraph{The interface-deformed cone operator (model classification; not closure).}
```

`payload_r2.tex` (3,748 B, 56 CRLF) is inserted immediately before it, preserving the CRLF blank-line
join. Everything from live PRE L2312 onward is byte-identical. The full payload is reproduced below so the
gatekeeper can diff it against `payload_r1.tex` without opening either file. Changes from round 1 are
exactly three: L6-7 (F3), L44-48 (F2), L51-52 (F8).

```latex
\paragraph{The fixed-volume condition on the counted tensor-block family (correction; not closure).}
The counted family displayed above constrains the two block profiles by
\(c=-a-\tfrac{t}{2}\,b\), the vanishing of the ordinary coordinate trace of \(\delta G\).
That condition is not the first-order \(\delta\rho=0\) condition recorded elsewhere as the
variations at fixed \(G\)-volume density; on the block class the two are different conditions.
With \(G=\operatorname{diag}(\theta_1^{-2},\theta_1^{-2},\theta_2^{-2},\theta_2^{-2})\), the
fixed-volume condition on the displayed family is the vanishing of the \(G\)-trace
\[
\operatorname{Tr}\bigl(G^{-1}\delta G\bigr)
=\theta_1^2\bigl(2a+tb\bigr)+2\theta_2^2\,c ,
\]
so that the condition reads
\[
c=-\frac{\theta_1^2}{\theta_2^2}\Bigl(a+\frac{t}{2}\,b\Bigr),
\]
whereas the ordinary-trace condition is \(c=-a-\tfrac{t}{2}\,b\). The two are different linear
conditions on the profiles and coincide as equations exactly on the isotropic locus
\(\theta_1^2=\theta_2^2\); off it, imposing the ordinary condition in place of the fixed-volume
condition selects a different subspace of deformations.
The distinction is corroborated by the first-order metric data recorded elsewhere in this
appendix, where at \(\delta\rho=0\) the metric variation takes the block form
\(\delta G=2\phi\,(G_\perp-G_\parallel)\). On the radial block background
\(\Theta^{12}=1/F(r^2)\) and \(\Theta^{34}=1/\beta\), with \(\beta\) the background scale and
not the profile \(b(t)\), that variation has
\(\operatorname{Tr}(G^{-1}\delta G)=0\) and ordinary trace \(4\phi\,(F^2-\beta^2)\), which
vanishes only when \(F=\beta\). A fixed-volume variation is therefore one with vanishing
\(G\)-trace, and the ordinary trace is not the fixed-volume condition off the isotropic locus.
The transversality equation \(2(a+tb)^\prime+b=0\) does not involve \(\theta_1\) or
\(\theta_2\), so replacing the ordinary trace by the \(G\)-trace leaves the structure of the
solution space unchanged: one free function together with one constant mode. The constant mode
of the fixed-volume condition is
\[
a=C,\qquad b=0,\qquad c=-\frac{\theta_1^2}{\theta_2^2}\,C ,
\]
whose direction is proportional to
\[
\operatorname{diag}\Bigl(1,\,1,\,-\theta_1^2/\theta_2^2,\,-\theta_1^2/\theta_2^2\Bigr).
\]
This is the constant relative rescaling of the two blocks for every \(\theta_1\theta_2\neq 0\),
not only on the isotropic locus. The mode \((a,b,c)=(C,0,-C)\) is the same direction exactly
when \(\theta_1^2=\theta_2^2\).
Three limits on what this records. First, it supplies no deformation representing the block in
the replica action, no map from the auxiliary scaffold to the emergent metric, and no area
variation; those inputs remain the ones recorded above as not supplied. Second, it does not
resolve the shape fork recorded above: whether the \(P\) supported at the branch locus in this
class is a member of the one-parameter family
\(P=\tfrac12\,A_1\bigl(\mathbb I+\lambda A_1\bigr)\), which is the solution set of the all-\(B\)
criterion, is not determined here because the explicit form of that \(P\) is not given.
Third, it does not evaluate the stationarity response for any nontrivial deformation: the
operators \(A_n\), \(B\), \(P\) and \(G_n\) act on the matrix and fluctuation space, while the
counted family is a four-dimensional chart deformation, and no map between the two is recorded
in this appendix. The correction changes the constraint recorded in the counted family and the
constant mode; it does not change the transversality equation, the dimension of the solution
space, or the bounded no-go recorded above.
Problem~B remains open and PROGRAMME CONDITIONAL.
```

Scope of the inserted paragraph: it claims nothing about the replica action, the area term, the
branch-locus \(P\), the shape fork, or Problem B's status beyond the closing line.

### Stale passages elsewhere, recorded but NOT edited here

Per the dispatch's scope discipline, the package stays confined to the item-246 passage. Each of
these is recorded in `JOURNAL.md` as a follow-up lead only.

- **`reports/ledger.md` L8577-8578** (`## 246` block) records "PLUS a one-parameter constant mode
  (a,b,c) = (C,0,-C), the 'constant relative rescaling of the two blocks' of appH L3090" — the
  superseded value. The review asks for an erratum line appended to that block, not a rewrite. That
  is orchestrator/integrator bookkeeping; I have written to `reports/ledger.md` not at all.
- **The same ledger line's "appH L3090" reference is stale.** In live bytes appH L3090 is the
  central-charge tip computation (\(c_A-c_T=4\kappa_X-\ldots\)), not the counted family, which is at
  L2274-2293 with the constant mode at L2291-2293. Any erratum should carry the live reference.
- **appH L3159** keeps the ordinary-vs-\(G\) trace ambiguity, locally justified by its own preceding
  clause. Not edited (Decision 4, round 1; confirmed by the review's "Not findings").
- **appH L2262-2267 and L2269-2272** (the item-246 criterion and the shape fork) are unchanged; F2
  makes the payload agree with them rather than changing them.
- **appH L2753-2758** (the named missing datum) is unchanged and remains the correct statement of
  what is missing; only this proposal's citation of it was tightened (F5).

## Verification scripts

All under `proposals/247-b-stationarity-first-number/`. Run with `python -I`. Round-1 scripts
`verify247.py`, `verify247b.py`, `gapscan247.py` and `make_payload247r1.py` are left **byte-intact**
as the audit trail; every round-2 script is a new file. Symbolic output is a check, not a proof;
every check ships an injected positive control that must fire, and a dead control aborts the run.

| script | re-run command | expected invariant output |
|---|---|---|
| `make_payload247r2.py` | from the repo root: `python -I proposals/247-b-stationarity-first-number/make_payload247r2.py` | `payload guards: CLEAN`; `KIT-CONTROLS 22, DEAD 0`; 16 own `CTRL-*` lines all FIRED; `POST sha1 0658413f... 1400059 B`; exit 0 |
| `verify_splice247r2.py` | `python -I verify_splice247r2.py` | `S1`-`S10`, `N1`-`N3` all `PASS`; last line `ALL SPLICE CHECKS PASS`; exit 0 |
| `gapscan247r2.py` | `python -I gapscan247r2.py [repo-root]` | F7 block with `identities hold YES` and `17062`; `broad intersection lines: 7`; `review set == (broad minus c_n): True`; last line `invariants: ALL HOLD`; exit 0 |
| `verify247.py` | `python -I verify247.py` | last line `checks: 34   positive controls: 14   failures: 0`; exit 0 |
| `verify247b.py` | `python -I verify247b.py` | last line `checks: 17   positive controls: 5   failures: 0`; exit 0 |
| `payload_kit.py selftest` | from the repo root: `python -I scripts/payload_kit.py selftest` | `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)` |
| compile certificate | from the repo root: `python -I scripts/payload_kit.py cert C:/Users/redgi/AppData/Local/Temp/namcg247cert-r2 chapters/appH-microscopic-proofs.tex=proposals/247-b-stationarity-first-number/appH-spliced-r2.tex --probe "condition in place of the ordinary one" --probe "on the isotropic locus" --probe "it does not resolve the shape fork recorded above" --probe "no map between the two is recorded" --probe "remains open and PROGRAMME CONDITIONAL"` | `CERT PASS`, exit 0; scratch dir **outside** the repo |

Saved outputs: `guard-run-r2.txt`, `splice-report-r2.txt`, `splice-verify-r2.txt`, `gapscan-r2.txt`,
`verify247-output-r2.txt`, `verify247b-output-r2.txt`, `cert-r2.txt`, `appH-spliced-r2.tex`,
`payload_r2.tex`. Every computation ran under a hard wall-clock cap (Bash `timeout`, 300 s default);
nothing was backgrounded and waited on.

`splice-report-r1.txt` was **deleted**, not regenerated, per the review's "regenerate or delete".
Reason: regenerating a round-1 splice report would print a round-2 POST under a round-1 filename and
misrepresent the audit trail. Deletion is lossless: all 17 non-blank lines of
`splice-report-r1.txt` occur in `guard-run-r1.txt` (0 missing, re-checked this round before
deleting), and the round-1 POST pin it recorded is superseded in any case. The deletion is recorded in
`JOURNAL.md`.

### What each script checks

`verify_splice247r2.py` (S1-S10, N1-N3) is the independent recomputation the dispatch required. It
does **not** import `payload_kit`; it has its own `own_to_crlf()` and `build()`. S1 the PRE pin;
S2 the payload pin, CRLF and hygiene; S3 the three anchor offsets, byte lengths and PRE line numbers,
plus pairwise disjointness; S4 the POST sha1 and size rebuilt from scratch; S5 the byte accounting
1,396,124 + 187 + 3,748 = 1,400,059; S6 the backslash accounting 75,536 = 75,384 + 152; S7 the EOL
hygiene (CRLF 7,296 = corrected PRE 7,240 + payload 56; 0 bare LF; 0 bare CR; no BOM; valid UTF-8);
S8 the status block byte-intact (PRE lines 1-2282 identical to POST lines 1-2282, `STATUS_BLOCK`
exactly once in each); S9 the anchor moved from PRE line 2314 to POST line 2370 and the payload
occupies POST lines 2314-2369; S10 the closer line present exactly once. Negative controls: N1 a
duplicated anchor must be rejected; N2 a payload without the closer blank line must be rejected;
N3 a POST missing one backslash must fail the accounting. All pass.

`gapscan247r2.py` adds to round 1's four invariants: the F7 four-quantity block with its identities,
the broadened F6 scan with both lists printed verbatim, the equality of the broad-minus-`c_n` set
with the review's 6-line set, the per-line classification of all seven hits, and the sharper `P_ID`
invariant that no broad line carries an identifier of the conical-contact operator.

### Reproduction pack

Source of truth is the saved files, not this section: `guard-run-r2.txt` (2,746 B, 58 CRLF lines,
sha1 `2c4e677c708d66133179bf88370f65d239badbfa`), `splice-verify-r2.txt`, `cert-r2.txt` and
`gapscan-r2.txt`. The blocks below are pasted from those files with two compressions, marked where
they occur: the 22 kit `CTRL-FIRED` lines are collapsed onto one line separated by ` / `, and the
`S8`/`S9`/`S10` and `N1`/`N2`/`N3` result lines are collapsed onto shared lines. Every other line,
including every hash, byte count and probe count, is byte-verbatim. The generator's final
`wrote ...appH-spliced-r2.tex` line is omitted here and is present in the saved file.


```
PRE   sha1 df10164ac15ceef5e7312fb83f1a888a0dc78a45  1396124 B  CRLF=7238
STATUS-LABEL-BLOCK present exactly once in PRE
payload guards: CLEAN
CTRL-FIRED bom / bare-lf / bare-cr / control-byte / double-blank / trailing-ws /   [COLLAPSED: 22 lines in the saved file]
label:no-such-label-kit / display-balance / inline-balance / brace-balance / long-inline /
non-ascii / start / closer / closer-count / closure-claim / process-language / new-label /
escape-tail / inline-split / double-backslash-cmd / orphan-name
KIT-CONTROLS 22, DEAD 0
PAYLOAD  sha1 3b4af502707a36fcc4cc0279f020670e6034d108  3748 B  CRLF=56
EDIT-ANCHORS  R1@337328(251B)  R3@337821(121B)  R2@337985(81B)  pairwise disjoint
R1   old occurs 1 time(s) in the running text
R1   applied; running sha1 5c5b0b7c072f6bbd2d1bd7feae6907dc01e059e1  1396144 B
R2   old occurs 1 time(s) in the running text
R2   applied; running sha1 c42957d832a5a65fbd61beee0e5d498085207950  1396246 B
R3   old occurs 1 time(s) in the running text
R3   applied; running sha1 915403a1ff9fc37450b4766f37ccb579b567d492  1396311 B
PRE   sha1 915403a1ff9fc37450b4766f37ccb579b567d492  1396311 B
INS   sha1 3b4af502707a36fcc4cc0279f020670e6034d108  3748 B  CRLF=56
POST  sha1 0658413f502579940f39d536d4abae9e960cf059  1400059 B
anchor PRE line 2314, POST line 2370
payload POST lines 2314-2369
POST  sha1 0658413f502579940f39d536d4abae9e960cf059  1400059 B  CRLF=7296
STATUS-LABEL-BLOCK byte-intact in POST
POST superseded: round-1 sha1 b3da3240d50fd40fc838d7b28456ec4c7b500d70  1400025 B
CTRL-FIRED R1 exactly-once guard rejects a duplicated anchor
CTRL-FIRED R2 exactly-once guard rejects a duplicated anchor
CTRL-FIRED R3 exactly-once guard rejects a duplicated anchor
CTRL-FIRED R1 correction is not the identity on PRE
CTRL-FIRED R2 correction is not the identity on PRE
CTRL-FIRED R3 correction is not the identity on PRE
CTRL-FIRED R3 signpost names the G-trace condition
CTRL-FIRED R3 signpost is not a no-op on the running text
CTRL-FIRED disjointness test rejects overlapping edit intervals
CTRL-FIRED anchor uniqueness rejects a duplicated anchor
CTRL-FIRED splice rejects a PRE already containing the payload
CTRL-FIRED splice rejects a payload without the closer blank line
CTRL-escape-survival FIRED (10 backslash tokens present in payload and POST)
CTRL-FIRED escape-survival guard rejects a payload with one backslash removed
CTRL-backslash-accounting FIRED (75536 backslashes in POST = 75384 + 152)
CTRL-FIRED backslash accounting rejects a POST missing one backslash
```

```
S1  PASS   PRE  sha1 df10164ac15ceef5e7312fb83f1a888a0dc78a45  1396124 B  CRLF 7238
S2  PASS   payload sha1 3b4af502707a36fcc4cc0279f020670e6034d108  3748 B  CRLF 56
S3  PASS   R1 offset 337328 251 bytes PRE line 2283
           R3 offset 337821 121 bytes PRE line 2291
           R2 offset 337985 81 bytes PRE line 2293
S4  PASS   POST sha1 0658413f502579940f39d536d4abae9e960cf059  1400059 B
S5  PASS   1396124 + 187 + 3748 = 1400059
S6  PASS   75536 = 75384 + 152
S7  PASS   CRLF 7296 = corrected PRE 7240 + payload 56; bare LF 0; bare CR 0; BOM no; UTF-8 True
S8  PASS   S9  PASS   S10  PASS      [COLLAPSED: 3 lines in the saved file]
N1  PASS   N2  PASS   N3  PASS      [COLLAPSED: 3 lines in the saved file]
ALL SPLICE CHECKS PASS
```

```
compile certificate (cert): out-of-repo copy of namcg-book7.tex, chapters/, bib/, figs/, frontmatter/, graphics
0658413f502579940f39d536d4abae9e960cf059 chapters/appH-microscopic-proofs.tex (1400059 B)
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 589 pages, 4179670 bytes
probe 'condition in place of the ordinary one': 1
probe 'on the isotropic locus': 3
probe 'it does not resolve the shape fork recorded above': 1
probe 'no map between the two is recorded': 1
probe 'remains open and PROGRAMME CONDITIONAL': 38
throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
control (trailing space injected): git diff --check rc=2 -> FIRED
scratch trees removed: True
CERT PASS
```

Right-margin discipline (author directive 2026-11-26): the certificate reports **0** Overfull
\(\hbox\) in total, **0** above 2.0 pt, max 0.000 pt, over **589 pages**. The payload adds no
right-margin breach. The kit's own `long-inline` guard (max 90 bytes) fired on its positive control
and did not fire on the payload. `scripts/build_check.py` was **not** run, because it restores the
tracked PDF and writes into the repository; the integrator owns that step. The certificate's scratch
tree was `C:/Users/redgi/AppData/Local/Temp/namcg247cert-r2`, outside the repository, and the kit
removed it (`scratch trees removed: True`).

## Decisions Taken

All eight findings are wording, notation and record corrections that change no status, priority,
completion label, Chapter 17 scope, critical-path set or core assumption, so each is a
`RESEARCHER-DECISION` I resolve myself, favouring the infrared / full-GR derivation.

1. **F1: option (a), the minimal in-line signpost R3, taken verbatim.** Rejected (b), moving the
   resolving paragraph to immediately after L2293: the payload's two backward references
   ("the counted family displayed above", "the bounded no-go recorded above") would both break, and
   the paragraph would sit between the no-go's statement and its hypotheses. Rejected (c), leaving the
   juxtaposition: it recreates the condition that produced the original error, and the review does not
   recommend it.
2. **F1: the anchor is the review's text, not its line numbers.** The review places R3 at L2290-2291;
   live bytes put it at L2291-2292. I used the text, verified exactly-once at offset 337821, and
   recorded the discrepancy rather than editing the anchor to match a line citation. Rejected
   alternative: silently re-anchoring to L2290, which would not have matched.
3. **F3: the explicit diagonal over renaming to \(\gamma_1,\gamma_2\).** The explicit form is shorter,
   introduces no new symbol, and is consistent with round-1 Decision 7 (which declined to reuse \(b\)
   for the same collision reason). Rejected alternative: `\gamma_1,\gamma_2`, which would add two
   symbols to avoid a collision that the explicit diagonal avoids outright.
4. **F8: taken although the review marked it optional.** The phrasing "recorded in this appendix" is
   strictly more honest about a line-local string scan than "given in this appendix", and it costs no
   bytes of content. Rejected alternative: leaving "given", which overstates a finite-text negative.
5. **F7: adopt the figure 17,062, adopt the arithmetic, dispute only the stated mechanism.** The
   dispute is recorded in the proposal, in the script's docstring and in the claim table, because a
   silent adoption would leave the gatekeeper re-finding a "discrepancy" that is in fact a narrowing.
   Rejected alternatives: (i) adopting the mechanism as stated, which is false for 29 of the 30 files;
   (ii) refusing the figure, which would leave a wrong number in the pack.
6. **F6: reproduce the broadened scan and state the class; do not extend the claim.** The broad scan
   raises hits from 3 to 6 (7 with `c_n`) without raising content — three of the seven hits are pure
   name collisions. Rejected alternative: reporting only the 6 and dropping round 1's 3, which would
   lose the fact that the two lists are not nested.
7. **F6: no external record is corrected, because none carries the figure.** Verified by counting
   "bridge line", "17,092", "17092", "17062", "17,062" and "gapscan" in `reports/ledger.md` and
   `reports/graph/frontier.yaml`: 0 hits in both. Rejected alternative: editing either file to add the
   class, which the dispatch's scope discipline forbids and which no finding requires.
8. **Delete `splice-report-r1.txt` rather than regenerate it.** Regenerating would print a round-2
   POST under a round-1 name. Deletion is lossless (0 of 17 non-blank lines missing from
   `guard-run-r1.txt`, re-checked before deleting) and removes a stale file carrying the superseded
   pin `b3da3240...`. Rejected alternative: keeping it with a stale-marker header, which would edit a
   round-1 audit file.
9. **Round-1 scripts are left byte-intact; every round-2 script is a new file.** This follows the
   standing pinned-file supersession rule: no hash-pinned round-1 artifact is edited in place, so the
   auditable old version survives. `make_payload247r1.py`, `verify247.py`, `verify247b.py` and
   `gapscan247.py` are untouched.
10. **Scope discipline honoured.** The package stays confined to the item-246 passage. The
    `reports/ledger.md` L8577-8578 erratum, its stale "appH L3090" reference, and the appH L3159
    ambiguity are recorded in `JOURNAL.md` as follow-up leads and **not** fixed.
11. **The round-1 mathematics is not re-derived.** Nothing in it changed, and re-deriving it would
    spend the round on output the gatekeeper already has. The scripts were re-run on the round-2 tree
    and are green, which is the check that matters here.

## Milestone assessment

**M3, as assessed by the gatekeeper at round 1; round 2 changes no milestone status.** I read
`MILESTONE.md` in full this round (round 1 did not), so this assessment is grounded in the trigger
list rather than in the dispatch's paraphrase of it.

- **Trigger 3 fires** (already merged or accepted claim is wrong): the erroneous identification is in
  integrated text at appH L2283-2285 and L2293, and it is a false implication rather than a
  cosmetic slip. This is the gatekeeper's assessment and I do not contest it. Note that the trigger
  concerns a claim that is *already merged*; the correction itself is not merged, and the integrator
  owns that step.
- **Triggers 1, 2, 4 and 5 do not fire.** No critical-path step is derived (trigger 1); the gapscan
  does not rule out a mathematical class of routes, it is a statement about the recorded text
  (trigger 2); no status, priority or completion-classification change is proposed (trigger 4); no
  structural change to the NAMCG core and no scope change making a critical-path dependency optional
  is proposed (trigger 5).
- Round 2 adds **no new trigger**. It applies wording corrections to text the gatekeeper has already
  assessed and regenerates the pack. Nothing in it is "significant progress" of the milestone kind;
  it is the discharge of a milestone finding.
- The gatekeeper's own caveat stands and is not mine to discharge: because M3 fires, CLAUDE.md source
  reading rule 3(b) makes a full semantic scan of every `chapters/**/*.tex` file mandatory before the
  milestone verdict is recorded, and the gatekeeper recorded that it did not perform it. The
  milestone verdict is therefore a verified finding plus a trigger judgement, not a completed
  milestone verdict. I claim no full scan.

## Status-label recommendation

The critical-path list was re-derived at round 1 from `chapters/ch17-agenda.tex` L664-669 and the
live ledger label at appH L2202-2205, and nothing in this round changes it: Chapter 17's stated
sequence includes Problem B (L664-665) and Problem G (L666-668); Problems A and E are explicitly
outside the sequence (L671-676). The ledger records Problem B as OPEN / CRITICAL PATH /
PROGRAMME CONDITIONAL, and the ledger label block at appH L2202-2205 is byte-intact in the round-2
POST (S8).

**Affected labels: none.** No status, priority or completion classification is changed or recommended
for change. The inserted paragraph ends with `Problem~B remains open and PROGRAMME CONDITIONAL.`,
matching the ledger; the certificate probe `remains open and PROGRAMME CONDITIONAL` returns 38, which
is the count across the whole spliced file, not a claim about this paragraph. The kit's
`closure-claim` guard fired on its positive control and did not fire on the payload.

## Author decision needed

**None.** The review's `RESEARCHER-DECISION` flag covered F1-F3, which are wording and notation
choices; each is resolved above with reasons and rejected alternatives. The one item that would
require an author decision — constructing a chart-to-matrix realization of a tensor-block deformation,
the review's avenue 3 — would introduce a new core object. It is **not** proposed here, it is not
sketched, and it is flagged only as an open avenue. Spacetime remains emergent throughout.

## Remaining open step

To close the original target — derive \(\delta S_D=0\) for fixed-volume tensor-block variations from
the microscopic matrix action — all of the following are still missing. Round 2 removes none of them.

1. the specified source or background deformation \(B\) representing the tensor block in the replica
   action (appH **L2753-2758**, F5-corrected range);
2. the map from the auxiliary scaffold \(g^{(0)}\) to the emergent metric, and the corresponding area
   variation (same passage);
3. the explicit branch-locus \(P\) in the Gaussian conical-contact class (appH L2302-2308), and hence
   a resolution of the shape fork between the polynomial family \(P=\tfrac12A_1(\mathbb I+\lambda
   A_1)\) and branch-locus-supported \(P\) — which round 2 now names as open rather than framing as a
   choice of presentation (F2);
4. discharge of Problem A, without which any derivation of B invoking `ass:dictionary` is not DERIVED
   (ch17 L671-676);
5. derivation of \(\langle\mathcal I_n\rangle_n\) for a deformation above, and of `ass:EE`
   (appH L2306-2309).

This package corrects the constraint and the constant-mode representative that (3) and (5) would be
expressed in, and it no longer overstates what the object-level scan shows. It does not touch (1),
(2) or (4).

## Special instructions for the gatekeeper

1. **Round 2 introduces no new mathematics.** The round-1 re-derivation obligation is unchanged and
   is the load-bearing one: re-derive \(\operatorname{Tr}(G^{-1}\delta G)=\theta_1^2(2a+tb)+2\theta_2^2c\)
   independently of the scripts before accepting the correction (verify247.py C5, verify247b.py
   C11a/C11b). What is new in round 2 and must be checked is narrower: that R3 changes only words;
   that R3 + R2 produce a single non-contradictory sentence (F1 discharged); and that the F2 wording
   asserts no resolution of the shape fork.
2. **Do not use the round-1 pins.** The live pin for integration is POST
   `0658413f502579940f39d536d4abae9e960cf059` / 1,400,059 B / 7,296 CRLF. The round-1 POST
   `b3da3240d50fd40fc838d7b28456ec4c7b500d70` / 1,400,025 B is superseded and appears in this folder
   only as a recorded record. PRE is unchanged at `df10164ac15ceef5e7312fb83f1a888a0dc78a45` /
   1,396,124 B; if another chain has integrated into appH since, `pk.replace_once` raises on drift
   rather than mis-splicing, and the whole pack must be regenerated again.
3. **F4 verification point.** Check the control count against `guard-run-r2.txt` lines 4-25 (22 kit
   lines) and the explicit `KIT-CONTROLS 22, DEAD 0` line. The round-1 *run* was already correct at
   22; only the round-1 *proposal text* was wrong.
4. **F7: I adopt the figure and dispute the mechanism.** If you re-run the count and find that only
   1 of the 30 files ends in CRLF, that is the narrowing I recorded, not a failure of my scan. The
   four quantities and their identities are printed by `gapscan247r2.py`; the reported figure is
   17,062.
5. **F6: the claim is bounded by the two printed string lists and by line-local co-occurrence.** Do
   not accept a stronger statement. The per-line classification of the seven hits is my reading and
   is the one non-mechanical part of the finding; re-read those seven lines if you want to check it
   independently. The bare "exactly 3" figure reached neither `reports/ledger.md` nor
   `reports/graph/frontier.yaml` (0 hits for each of the six search strings in both), so no external
   record needs correcting.
6. **R3's anchor text is the review's verbatim; its line range is not.** Live bytes put the anchor at
   L2291-2292, not L2290-2291. The text occurs exactly once at offset 337821. Do not read the
   one-line difference as an edit to the anchor.
7. **Convention check, carried from round 1.** \(\theta_1,\theta_2\) are defined by
   \(G=\operatorname{diag}(\theta_1^{-2},\theta_1^{-2},\theta_2^{-2},\theta_2^{-2})\), equivalently
   \(\mathrm{Pf}\,\Theta=\theta_1\theta_2\) and \(\rho=(\theta_1\theta_2)^{-1}\). Verify against the
   block class at appH L3151-3157, and in particular that the L3381 background
   \(\Theta^{12}=1/F\), \(\Theta^{34}=1/\beta\) gives \(G=\operatorname{diag}(F^2,F^2,\beta^2,\beta^2)\)
   (verify247b.py C10 asserts it) and not the reciprocal. The symbol \(\beta\) is the radial
   background scale only, introduced to avoid collision with the profile \(b(t)\); it introduces no
   new background.
8. **What must not be asserted in integration** (carried from round 1, unchanged): that the
   fixed-volume condition was previously *wrong* as a matter of the manuscript's intent — the text at
   L2283-2285 asserts an identification that L3381 contradicts, and the correction removes the
   conflation without accusing; that the no-go at L2295-2310 is weakened or strengthened, or that its
   hypothesis class is touched; that the shape fork is resolved in either direction; that Problem B is
   any closer to closure than the ledger records; and that the gapscan shows no realization map can
   exist.
9. **Files I did not write to.** Nothing outside
   `proposals/247-b-stationarity-first-number/` was created, modified, deleted, staged or committed by
   me; `chapters/`, `bib/`, `reports/`, `scripts/`, `MILESTONE.md` and `.claude/` are untouched. No
   git write command was run. The only deletion in this round is
   `proposals/247-b-stationarity-first-number/splice-report-r1.txt`, inside the assigned folder and
   explicitly authorised by the review.