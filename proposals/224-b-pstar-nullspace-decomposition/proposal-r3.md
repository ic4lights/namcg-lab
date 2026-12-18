# Proposal 224-b-pstar-nullspace-decomposition, round 3

Round-3 revision addressing the **single** required revision from the final-verdict gatekeeper review
`review-r2.md` (`ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION |
PROGRESS: improving | OPEN: 0/1`; sha1 `1e0d6555d98ce732d1bd76a80312c09304e87380`, 14,513 B).  The
core arbitrary-degree null-space decomposition, all round-1/2 corrections (**F1/F2/F3/Q1**), the
forward/reverse reconstruction, the compile certificate and the scan-union discharge are **CLOSED AND
GREEN** and are **not reopened or reworked** here.  This round applies the one payload wording fix
(payload line-4 clause) and re-derives the downstream splice/cert pins.  No round-1 or round-2 file is
overwritten or deleted.

## Result

The mathematical content of the package is **unchanged from round 2** and remains as the gatekeeper
recorded it in `review-r2.md`: within the recorded linear `P_*` framework of items 220-223, for every
degree `d >= 1` and every invertible constant block (`theta_1 theta_2 != 0`), on polynomial profiles of
total degree at most `d`,

```
null(P_*-system) = span{r} (+) G_d ,   r = (-theta_2/(2 theta_1), 0, 0, x^3),   nullity = binom(d+4,3),
```

with `G_d` the closed-gauge modes (`d varpi = 0`) parametrised by `Psi: Phi -> (2 d_s Phi, d_3 Phi,
d_4 Phi)` via the Poincare homotopy on the star-shaped chart domain, plus the smooth-class direct sum
conditional on regularity at `r^2 = 0`.  The gatekeeper independently re-derived this in `review-r1.md`
and re-checked the changed claims in `review-r2.md`; nothing here re-opens it.

**Round-3 change (this revision) - the sole required revision.**  The payload line-4 clause that
asserted `r` "satisfies all `81` residuals identically in `theta`" carried an **unanchored count**: the
number 81 appears nowhere in `chapters/` as a residual-count antecedent (the manuscript records the
conjunction as 1 `delta-rho` + 2 metric conditions + 64 coupling = 67), and the payload's own line 2
mirrors that description without ever defining a 1+16+64 decomposition.  The clause is replaced by the
review's primary wording, which removes the count entirely and stays strictly inside the verified scope
(`r` satisfies the full unreduced `P_*` system, hence the recorded conjunction):

- OLD (56 B): `satisfies all \(81\) residuals identically in \(\theta\)`
- NEW (75 B): `satisfies every residual of the \(P_\ast\) system identically in \(\theta\)`

No new physics, no new assumptions, no scope change.  The surrounding sentence keeps its grammar
("...and every closed-gauge mode satisfies them..."), with "them" now reading as "every residual of the
`P_*` system".  The package is **integration-ready** against the round-3 pins.

It does **not** derive the Problem-B Missing step.  Problem B remains `OPEN` / `CRITICAL PATH` /
`PROGRAMME CONDITIONAL`; the scoped status sentence is added once, taking the exact-sentence count in
`chapters/appH-microscopic-proofs.tex` from 20 to 21.  Read as a statement about the reduced density
matrix, the result inherits input (I) (the selection of `P_*` by the Osterwalder-Schrader
reconstruction) and stays PROGRAMME CONDITIONAL until Problem A discharges the
`Assumption~\ref{ass:dictionary}` gating of `chapters/ch17-agenda.tex`.

## Target and status

**Dispatched target.**  Frontier head edge
`B.nonblock-h2-pstar-nullspace-decomposition-beyond-computed-degrees` (rank 7, chain-3 head): the
null-space decomposition beyond the computed degrees, a structural route to "rescalings
direct-sum closed-gauge" at arbitrary degree, upgrading the item-221 per-degree statement.  This is
the named second continuation of the Problem-B `P_*` chain.

**Problem B, as recorded in the manuscript.**  `chapters/appH-microscopic-proofs.tex` L2203-2205:
"Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is
established, but the stationarity condition for the tensor block is not derived."

**Missing step (L2225-2234), untouched by this proposal.**  Derive `delta S_D = 0` from microscopic
dynamics for the allowed fixed-volume variations; establish the area contribution and the
emergent-metric relation without presupposing the metric; the specified map `g^(0) -> g` is still
required.

**Dependencies.**  Items 220 (connection conditions / DTN), 221 (linear solution space), 222 (clause-1
extraction) and 223 (smooth class / claim 8) supply the structural chain that this proposal consumes as
an established record; nothing in items 220-223 is re-proved or contradicted.  Problem A gates the RDM
reading: `chapters/ch17-agenda.tex` L674-676 states that a derivation of B or F that still invokes
`Assumption~\ref{ass:dictionary}` is DERIVED only after Problem A is.

**Classification: PROGRAMME-CONDITIONAL.**  Not DERIVED.  No status, priority or completion label is
proposed to change.  This round changes no mathematical claim; it is a wording fix plus re-pinning.

## Source reading

`digest + targeted reads`.  The digest was not regenerated for this task (`scripts/make_digest.py` and
`scripts/build_check.py` are orchestrator-exclusive and were **not** run); instead every anchor-critical
pin was re-hashed directly from the live files, which is the stronger freshness check on this
permanently-dirty tree.  `make_digest.py --check` was not relied on.

Read in full for round 3:

- `review-r2.md` (the final-verdict review: verdict, the single MAJOR wording finding, the corrected
  snippet, the permitted alternatives, the MINOR resolved POST-line note, the pre-existing report-only
  candidates P1/M1-M8 which are **not** item-224 work, and the recommended disposition) IN FULL.
- `proposal-r2.md`, `payload_src_r2.tex`, `splice224_r2.py`, `cert224_r2.py`, `splice_run_r2.txt`,
  `cert_run_r2.txt`, `JOURNAL.md` (round-2 entries) IN FULL.
- `scripts/payload_kit.py` (guards, `positive_controls`, `check_payload`, `to_crlf_payload`,
  `splice_before`, `replace_once`, `compile_cert`, `splice_report`).
- The live PRE region `chapters/appH-microscopic-proofs.tex` around the anchor (L2730-2764) and the
  Problem-B ledger entry, to confirm the anchor uniqueness and the status count.

Live pins, re-verified at revision time (re-hashed from live files; integration has NOT happened):

| file | sha1 | bytes |
|---|---|---|
| `chapters/appH-microscopic-proofs.tex` (PRE) | `1851ca8cbc1c96be79f3a033964c0fc5c5a8a167` | 1,347,220 |
| `payload_src_r2.tex` (r2 payload, parent of the r3 payload) | `506b42799630ccea37d32616e5f4db4c03947d4a` | 3,238 |
| `review-r2.md` | `1e0d6555d98ce732d1bd76a80312c09304e87380` | 14,513 |

PRE has 6,759 CRLF lines, 0 bare LF, no BOM.  The status exact sentence
`Problem~B remains open and PROGRAMME CONDITIONAL.` occurs **20** times.  `OLD_A` (149 B) and `OLD_B`
(262 B) each occur exactly once.  The anchor prefix `locality of the coupling on the replica cover`
occurs **3** times (so the splice matches the FULL unique anchor line, never the prefix).  No file was
unreadable.

## Research and reasoning

### The wording fix and why it is correct

The round-2 payload line 4 read, in the relevant part:

```
The converse inclusions are elementary: \(r\) satisfies all \(81\) residuals identically in \(\theta\),
a degree-independent symbolic identity, and every closed-gauge mode satisfies them because
\(\mathrm d\varpi=0\) forces \(\delta\Theta=0\); ...
```

The count 81 is the total number of residuals in the **unreduced** system used by the item-221/222
computations (1 `delta-rho` + 16 metric + 64 coupling).  That number is sourced in-repo
(`proposals/221-.../pstar_nullspace.py`), so CLAUDE.md rule 7 is not violated; but it is **not anchored
in the manuscript**: `chapters/` nowhere records a residual count of 81 (the only `\b81\b` hit, appH
L5734, is an unrelated fuzzy-sphere decimal), and the manuscript records the conjunction as
1 `delta-rho` + 2 metric conditions + 64 coupling = 67 (appH L2730/2733/2737/2744).  The payload's own
line 2 mirrors the manuscript description ("the two metric conditions") without defining a 1+16+64
split, so the line-4 "81" dangles and mismatches the reader's arithmetic.

The fix replaces the count with a reference to the system itself:

```
OLD: satisfies all \(81\) residuals identically in \(\theta\)
NEW: satisfies every residual of the \(P_\ast\) system identically in \(\theta\)
```

This is **strictly inside the verified scope**: the round-1/2 evidence establishes that `r` solves the
full unreduced `P_*` system identically in `theta` (a degree-independent symbolic identity; `delta-rho =
0` via `A = -theta_2/(2 theta_1)`, and the closed-gauge/metric residuals vanish on the reduced set by
the F1 structural argument).  "Every residual of the `P_*` system" is therefore true and is the smallest
accurate record (the gatekeeper's B1 pass judged this wording; `review-r2.md` "Corrected snippet").  The
grammar of the following clause is preserved: "...and every closed-gauge mode satisfies **them**..."
now has "them" = "every residual of the `P_*` system".

**Hard rules honoured.**  (i) No unanchored count is reintroduced - the number 81 is removed entirely
from the payload (verified: `"81"` does not occur in `payload_src_r3.tex`, and `"(81)"` /
`"all \(81\) residuals"` do not occur in the spliced POST).  (ii) The 1+16+64 decomposition is **not**
spelled out in the payload - `review-r2.md` rules that out as exceeding the minimal-text rule.  (iii) No
new physics, no new assumptions, no scope change.

### What is NOT changed

The theorem, the F1/F2/F3/Q1 closures, the reconstruction, the certificate logic, edits (2)/(3) (the
two coherence clauses), the GuardConfig, and the item-220/221/222/223 records are all unchanged from
round 2.  The splice literals `OLD_A`/`NEW_A`/`OLD_B`/`NEW_B`/`ANCHOR`/`STATUS` and the whole
GuardConfig are byte-identical to round 2 (verified after surgery).  The pre-existing report-only
candidates (Problem J tail P1 and M1-M8) noted in `review-r2.md` are **not** item-224 work and are not
acted on here.

## Claim classification

Unchanged from round 2 (the round-3 edit is a wording fix, not a new claim):

- **Established (derived) within the recorded linear framework:** `null(P_*) = span{r} (+) G_d` for
  every `d >= 1`, `theta_1 theta_2 != 0`, polynomial profiles of degree `<= d`; `r` solves the full
  system identically in theta; every closed-gauge mode solves it; the two families meet only at zero;
  nullity `C(d+4,3) = 1 + dim G_d`; `d >= 1` necessary; the F1 sub-lemma that the 16 metric residuals
  are automatic on the reduced set (non-load-bearing).
- **Conditional:** the smooth-class direct sum (regularity hypothesis at `r^2 = 0` plus star-shapedness).
- **Input:** the reading as a statement about the reduced density matrix (input (I), the
  Osterwalder-Schrader selection of `P_*`).
- **Unresolved:** `delta S_D = 0` from microscopic dynamics (the Problem-B Missing step), the area
  contribution, the emergent-metric relation without presupposing the metric, and the map
  `g^(0) -> g`.
- **Classification: PROGRAMME-CONDITIONAL, not DERIVED.**

## Proposed changes

### Edit (1) - the main deliverable, insert-only (payload wording corrected per review-r2)

The insert-only arbitrary-degree null-space-decomposition paragraph (`payload_src_r3.tex`) is spliced
immediately before the unique anchor (the Order-`LUV^2` "locality of the coupling" paragraph, appH
L2763), i.e. after the item-223 paragraph.  The ONLY change from `payload_src_r2.tex` is the line-4
clause OLD->NEW above (+19 B); lines 1-3 and 5-9 are byte-identical.  The payload starts with
`\paragraph{...}` and ends with the single scoped status sentence `Problem~B remains open and PROGRAMME
CONDITIONAL.` followed by the blank-line closer.

### Edits (2) and (3) - coherence fixes (UNCHANGED from round 1/2, per Q2 ACCEPT)

Byte-identical to round 2 (verified after surgery):

- `OLD_A` (149 B) -> `NEW_A` (126 B), delta -23 B: the item-222 clause at appH L2747.
- `OLD_B` (262 B) -> `NEW_B` (257 B), delta -5 B: the item-223 clause at appH L2758, replaced over the
  whole coordinated tail (keeps the surviving formal-profile scoping, drops "neither").

### Stale passages elsewhere - flagged, deliberately NOT edited (per Q3 KEEP)

appH L2735 (item-221 "holds within this polynomial class at the computed degrees") stays
flagged-not-edited, as in rounds 1-2.

## Verification scripts

All scripts live in `proposals/224-b-pstar-nullspace-decomposition/`.  The r3 splice/cert are derived
from their r2 parents by byte-safe surgery (`_mk_splice_r3.py`, `_mk_cert_r3.py`; the payload by
`_mk_payload_r3.py`), asserting the r2 pin before editing and verifying the byte-heavy literals and
GuardConfig are preserved after.  The cert generator builds backslash/newline bytes from integer lists
(`bytes([92])`, `bytes([10])`) so it cannot suffer escape-eating.

### Reproduction pack (EXACT round-3 counts)

```
python proposals/224-b-pstar-nullspace-decomposition/_mk_payload_r3.py
python proposals/224-b-pstar-nullspace-decomposition/splice224_r3.py
python proposals/224-b-pstar-nullspace-decomposition/cert224_r3.py C:/Users/redgi/cert224r3
```

Expected invariant outputs:

- **_mk_payload_r3** (fast): `MK_PAYLOAD_R3 OK`; r3 payload sha1
  `144a433916de4813fd062b3354aea747f5a3a1f4` / 3,257 B; OLD clause 56 B, NEW clause 75 B, clause delta
  +19 B; INS (CRLF) sha1 `4d7206d308eabbd65ebc3ae5781c79deb404cfb0` / 3,269 B, CRLF=10.
- **splice-r3**: `payload guards: CLEAN`; exactly **27** control lines - 23 kit `CTRL-FIRED` plus
  `CTRL-token FIRED` x2 plus `CTRL-overclaim-*-FIRED` x2; `PRE sha1
  1851ca8cbc1c96be79f3a033964c0fc5c5a8a167  1347220 B`; `INS sha1
  4d7206d308eabbd65ebc3ae5781c79deb404cfb0  3269 B  CRLF=10`; `POST sha1
  d39752ea2e28b887f800e1f73129dc4c80562bcf  1350461 B`; `OLD_A->NEW_A delta -23 B; OLD_B->NEW_B delta
  -5 B`; `anchor PRE line 2763, POST line 2773`; `payload POST lines 2763-2772`; `PRE CRLF 6759
  bare-LF 0 BOM False`; `POST CRLF 6769 bare-LF 0`; `status exact-sentence count PRE 20 -> POST 21`;
  `byte accounting: POST 1350461 = PRE 1347220 + INS 3269 + (-23) + (-5)`; final line `SPlice224_r3
  OK`.
- **cert-r3**: final line `CERT224R3 PASS`.  Invariants: spliced-file pin
  `d39752ea2e28b887f800e1f73129dc4c80562bcf` / 1,350,461 B; sequence `pdflatex; bibtex; pdflatex;
  pdflatex` with `rc=[0, 0, 0, 0]`; `undefined citations: 0, undefined references: 0, multiply defined:
  0`; `bibtex Warning--: 0`; `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`; `Output written: 575
  pages, 4097847 bytes`; all **11** NEW probes = 1 (including the new-wording probe `satisfies every
  residual of the`: 1); every CTRL present-control present (3/3); every ABSENT probe absent in both the
  PDF and the spliced bytes (**7/7**) with injection teeth `True` (including `all \(81\) residuals`: 0);
  `git diff --check rc=0` with the trailing-space control `FIRED` (rc=2); `scratch trees removed:
  True`.

Byte accounting closes: `POST 1,350,461 = PRE 1,347,220 + INS 3,269 + (-23) + (-5)`.  The r2 INS was
3,250 B and the r3 INS is 3,269 B, exactly the +19 B clause delta; the CRLF count is unchanged (10), so
the anchor stays at PRE L2763 / POST L2773 and the payload spans POST lines 2763-2772 (line 2772 the
blank-line closer), exactly as in round 2.

The certificate's scratch build tree is `C:/Users/redgi/cert224r3`, **outside** the repository; the
script removes its build sub-trees and reports `scratch trees removed: True`.  Nothing is built inside
the repository.

Right-margin discipline: the certificate reports `Overfull hbox: total 0` for the whole 575-page book,
so the payload adds no overfull box at all and none can be attributed to it under the 2 pt threshold
(directive 2026-11-26 / item 130).

### Corrected-snippet record (OLD/NEW bytes verbatim)

The single payload clause changed in round 3 (`payload_src_r3.tex` line 4), quoted verbatim:

```
OLD (56 B): satisfies all \(81\) residuals identically in \(\theta\)
NEW (75 B): satisfies every residual of the \(P_\ast\) system identically in \(\theta\)
```

Both are ASCII; the delta is +19 B.  The corrected line-4 sentence in `payload_src_r3.tex` reads:

```
The converse inclusions are elementary: \(r\) satisfies every residual of the \(P_\ast\) system
identically in \(\theta\), a degree-independent symbolic identity, and every closed-gauge mode
satisfies them because \(\mathrm d\varpi=0\) forces \(\delta\Theta=0\); the two families meet only at
zero because \(\mathrm d\varpi(r)\neq0\).
```

## Decisions Taken

1. **Wording choice (RESEARCHER-DECISION): the review's primary NEW is adopted.**  The clause
   `satisfies all \(81\) residuals identically in \(\theta\)` becomes `satisfies every residual of the
   \(P_\ast\) system identically in \(\theta\)`.  Rationale: it removes the unanchored count entirely,
   it is the smallest accurate record (the gatekeeper's B1 pass judged this wording in `review-r2.md`),
   and it keeps the claim strictly inside the verified scope (`r` satisfies the full unreduced system).
   Rejected alternatives (both permitted by `review-r2.md` and equally accurate): "all residuals of the
   `P_*` system" and "the full `P_*` system" - neither is more precise than the primary, and the primary
   is the one the review puts forward as the default.  Also rejected: keeping any number by spelling out
   the 1+16+64 decomposition, which `review-r2.md` rules out as exceeding the minimal-text rule and
   which would reintroduce a count the manuscript does not anchor.
2. **Hard rules honoured.**  No unanchored count reintroduced (81 removed entirely); the 1+16+64
   decomposition not spelled out in the payload; no new physics, no new assumptions, no scope change.
3. **Edits (2)/(3) untouched (Q2 respected).**  `OLD_A`/`NEW_A`/`OLD_B`/`NEW_B` are byte-identical to
   rounds 1-2 (verified after surgery).
4. **appH L2735 stays flagged-not-edited (Q3 respected).**
5. **Cert probe set extended only as the clause fix requires.**  One NEW present-probe
   `satisfies every residual of the` (the r2 NEW set never probed the changed clause, so this verifies
   the fix landed, exactly once) and one ABSENT probe `r'all \(81\) residuals'` (the old unanchored-count
   clause, with bytes-level injection teeth).  The probe LOGIC, the 3 present-controls and the git-diff
   control are unchanged.  Probe shape 11 NEW / 3 CTRL / 7 ABSENT.
6. **F3 NOTE offsets refreshed to r3 (comment accuracy, downstream of the +19 B delta).**  The
   "for arbitrary profiles" pre-existing hits shifted 767586/767744 (r2) -> 767605/767763 (r3), exactly
   +19 B = the payload delta; the cert comment now cites the r3 offsets and records the shift history.
   This is a comment-only change with no functional effect; the count-2 justification and the
   payload-level `overclaim-arbitrary-profiles` guard with its firing tooth are unchanged.
7. **LINEAR framing kept permanently.**  No nonlinear or quadratic claim; the system is treated as
   linear in the jets throughout.
8. **Byte-safe surgery.**  `payload_src_r3.tex`, `splice224_r3.py` and `cert224_r3.py` are derived from
   their r2 parents by exact string surgery, asserting the r2 pin before editing and verifying the
   byte-heavy literals and GuardConfig are byte-preserved after.  This avoids any re-typing risk in the
   backslash-heavy clause strings.
9. **Byte-unchanged retention.**  All 26 frozen r1/r2 artifacts (including the `*_prev.py` files and
   every `*_r1.txt` / `*_r2.txt`) were re-hashed before and after this round's work and confirmed
   byte-identical; no r1/r2 file was overwritten or deleted.

## Round-2 to round-3 change list

**The change is exactly the one payload clause plus its downstream pins; nothing else.**

Changed (NEW r3 files; nothing overwritten):

- `payload_src_r3.tex` (`144a433916de4813fd062b3354aea747f5a3a1f4`, 3,257 B): line-4 clause OLD->NEW
  (the sole required revision), +19 B vs `payload_src_r2.tex`; lines 1-3 and 5-9 byte-identical; `"81"`
  absent.
- `splice224_r3.py` (`49a30dcb0b09e0717dfdb403cb61d5ffb9cc8166`, 10,059 B): derived from r2 by surgery;
  payload/output/tag renames + round-3 docstring.  `OLD_A`/`NEW_A`/`OLD_B`/`NEW_B`/`ANCHOR`/`STATUS`
  literals and the GuardConfig byte-identical to r2.
- `appH-spliced-r3.tex` (`d39752ea2e28b887f800e1f73129dc4c80562bcf`, 1,350,461 B): new POST.
- `cert224_r3.py` (`83d0d25bdc36ce8d4821c13c46a6778b58100747`, 5,960 B): r3 POST pin, tag, F3 NOTE
  offsets refreshed to r3, plus the two required probe-set updates (1 NEW + 1 ABSENT).  Probe logic,
  present-controls and git-diff control unchanged.
- `_mk_payload_r3.py`, `_mk_splice_r3.py`, `_mk_cert_r3.py`: byte-safe surgery helpers (audit).
- `splice_run_r3.txt`, `cert_run_r3.txt`: captured r3 outputs.
- `proposal-r3.md` (this file): wording decision, corrected-snippet record, r3 reproduction pack,
  round-2 -> round-3 change list.
- `JOURNAL.md`: round-3 entries appended incrementally (R3-M1..M5).

Unchanged (round-1 and round-2 artifacts retained byte-identical): `payload_src_r1.tex`,
`payload_src_r2.tex`, `splice224_r1.py`, `splice224_r1_prev.py`, `splice224_r2.py`, `cert224_r1.py`,
`cert224_r1_prev.py`, `cert224_r2.py`, `explore_decomposition.py`, `explore_decomposition_r2.py`,
`verify_decomposition.py`, `appH-spliced-r1.tex`, `appH-spliced-r2.tex`, `explore_run_r1.txt`,
`explore_run_r2.txt`, `verify_run_r1.txt`, `splice_run_r1.txt`, `splice_run_r2.txt`, `cert_run_r1.txt`,
`cert_run_r2.txt`, `proposal-r1.md`, `proposal-r2.md`, `review-r1.md`, `review-r2.md`,
`_mk_splice_r2.py`, `_mk_cert_r2.py`.

Manuscript edits unchanged from rounds 1-2: edits (2)/(3) (coherence clauses) and the flagged-not-edited
L2735 are byte-identical.  Only edit (1)'s payload line-4 clause changed (the required revision).

## Milestone assessment

**Routine.**  No `MILESTONE.md` trigger applies.  This round applies a single wording fix and re-pins;
it derives no new mathematics, closes no problem, and does not touch the Problem-B Missing step.  The
arbitrary-degree theorem was already established and gatekeeper-re-derived in rounds 1-2; round 3 only
makes the payload's residual reference manuscript-anchored.  Under the derivation-first dispatch
priority this is housekeeping on an already-accepted package, not a derivation.

## Status-label recommendation

**None.**  Problem B remains `OPEN` / `CRITICAL PATH` / `PROGRAMME CONDITIONAL`, exactly as recorded at
`chapters/appH-microscopic-proofs.tex` L2203-2205.  The payload adds one scoped status sentence and
changes no label, priority or completion classification.

Critical-path list re-derived from the current Chapter 17 criterion and the problem-ledger appendix for
this task: A, B, C, D1, E, F, G-derived and N at the full-GR / matrix-derived scope; H, I and J
optional within their stated scopes.  This proposal affects no entry in that list.

## Author decision needed

**None.**  The single RESEARCHER-DECISION item (the wording choice) is resolved in "Decisions Taken" in
favour of the NAMCG infrared / full-GR derivation route (the smallest manuscript-anchored record that
keeps the claim inside the verified scope) and is not deferred to the author.  No core assumption,
scope statement or label is changed.

## Remaining open step

Unchanged from round 2.  To close the original Problem-B target, the following are still required and
none is addressed here:

1. Derive `delta S_D = 0` from the microscopic dynamics for the allowed fixed-volume variations.
2. Establish the area contribution and the emergent-metric relation **without presupposing the metric**.
3. Supply the specified map `g^(0) -> g`.
4. Discharge the `Assumption~\ref{ass:dictionary}` gating via Problem A: per
   `chapters/ch17-agenda.tex` L674-676, a derivation of B or F that still invokes that assumption is
   DERIVED only after Problem A is.  Until then this package's RDM reading stays PROGRAMME CONDITIONAL.

## Special instructions for the gatekeeper

**Scope limits - what must not be asserted.**

- Not closure of Problem B, and not progress on `delta S_D = 0`, the area contribution, the
  emergent-metric relation, or the map `g^(0) -> g`.
- Not a new mathematical claim: the round-3 edit is a wording fix that keeps the established claim
  strictly inside the verified scope.  Do not read the corrected clause as new physics.
- The corrected clause must NOT reintroduce any unanchored count, and the 1+16+64 decomposition must
  NOT appear in the payload.
- Not a claim for arbitrary profiles: the polynomial statement is for profiles of total degree at most
  `d`, `d >= 1`; the smooth statement carries the regularity hypothesis at `r^2 = 0` and the
  star-shapedness hypothesis.
- Not a derivation of the RDM statement independent of input (I); the whole reading is PROGRAMME
  CONDITIONAL until Problem A.
- Not a nonlinear result.  The framing is linear in the jets, permanently.
- The pre-existing report-only candidates in `review-r2.md` (Problem J tail P1 and M1-M8) are NOT
  item-224 work; they are not acted on here and must not be folded into this package.

**What to re-check (round 3).**

1. The corrected payload line-4 clause: confirm it reads `satisfies every residual of the \(P_\ast\)
   system identically in \(\theta\)`, that `"81"` is absent from `payload_src_r3.tex`, that the
   1+16+64 decomposition is not spelled out, and that the grammar of "...satisfies them..." is intact.
2. The r3 splice pins: INS `4d7206d3...`/3,269 B/CRLF=10, POST `d39752ea...`/1,350,461 B, byte
   accounting `1,347,220 + 3,269 - 23 - 5 = 1,350,461`, status `20 -> 21`, anchor PRE L2763 / POST
   L2773, payload POST lines 2763-2772, CRLF 6,759 -> 6,769, 0 bare LF, no BOM, and that the anchor was
   matched on the FULL unique line (count 1), not the prefix (prefix count 3).
3. The r3 certificate: `CERT224R3 PASS`, `rc=[0,0,0,0]`, 0 undefined/multiply-defined refs, 0
   bibtex warnings, 0 Overfull >2pt, 11/11 NEW probes (incl. `satisfies every residual of the`: 1),
   3/3 CTRL, 7/7 ABSENT with teeth (incl. `all \(81\) residuals`: 0), git diff clean with the
   trailing-space control FIRED, POST pin asserted, scratch removed.
4. That edits (2)/(3) and L2735 are byte-unchanged from rounds 1-2 (Q2/Q3), that the splice literals and
   GuardConfig are byte-preserved, and that every r1/r2 artifact is byte-identical.
5. The F3 NOTE offset refresh (767605/767763, +19 shift) is comment-only and downstream of the payload
   delta; confirm it carries no functional effect.