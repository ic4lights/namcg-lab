# Proposal 244-b-empty-cell-spectral-input, round 2

Pure revision of `review-r1.md` (sha1 `cf5576244a6f50aebb2facac12731a1b9aed3941`, 23479 B),
verdict `ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first |
OPEN: 2/3`, disposition "Revise, then integrate ... After the five corrections below, the
package is acceptable as a conditional, narrowly scoped bounded positive on
`B.nonblock-h2-empty-cell-spectral-input`; it closes nothing and changes no label."

No new physics, no new claims and no scope expansion are introduced in this round. Every r2
artifact carries a new filename; no r1 artifact is replaced. The two r1 documents named
explicitly by corrections 3 and 5 (`proposal-r1.md`, `JOURNAL.md`) receive only the
gatekeeper's own text corrections, recorded with before/after in Decisions Taken.

## Result

The r1 package is revised as instructed and re-verified end to end. The manuscript payload
grows by 466 authored bytes (4336 -> 4802 B; canonical 4399 -> 4871 B) and now states
exactly what the computation establishes: the pair-sum relation is presented as established
by the numerics and **not proved**, its Poisson-summation origin is demoted to a mechanism
reading, and the false identification of the split parabolic pair with the uniform-cone
`mu=0` "theta mass" is deleted and replaced by the four statements the review specifies. The
scoped closer, the pair-sum display and the reference surface are byte-identical to r1. The
tooling defects are fixed in a new generator whose every counted positive control calls the
predicate it claims to test (10 local guards, 19 injected controls all firing, 22 kit
controls), and the verification pack now carries 14 text-surface checks and 10 numeric
checks for the two corrected sentences on top of the full r1 pack: **127/127 checks PASS,
36/36 positive controls FIRED, exit 0**. The out-of-repo certificate on the splice of the
canonical payload into a copy of appH gives **CERT PASS** with 0 undefined references,
0 undefined citations, 0 multiply-defined labels, **0 Overfull hbox above 2pt (max 0.000pt)**,
587 pages, and a control run that gives **CERT FAIL with 1 Overfull hbox of 1469.141pt**, so
the zero-overfull claim is not vacuous.

Nothing is closed. Problem B stays `Status: OPEN. Priority: CRITICAL PATH. Completion:
PROGRAMME CONDITIONAL.` (appH `sec:status-B` L2200, status sentence L2203-2205, re-read live
this round). The inserted paragraph remains a conditional bounded positive on one family.

| Review correction | Findings | r2 action | Verified by |
|---|---|---|---|
| 1. F5+F3+F11, replace r1 payload L26-36 | F5 major, F3 major, F11 minor | review snippet 1 inserted byte-exactly | E10, G3f, H2, H4 |
| 2. F4, replace r1 payload L47-50 | F4 major | review snippet 2 inserted byte-exactly; the deleted sentences audited | E10, G3f, H2, H7 |
| 3. F1, `4446` -> `4399` | F1 blocking | `proposal-r1.md` L247 and L350 corrected (both occurrences) | re-grep: 0 residual `4446` |
| 4. F2 (+F6), generator controls | F2 blocking, F6 minor | dead and tautological controls deleted, label mutation made real, every control calls its predicate | `gen244_r2.py` 19/19, H5 |
| 5. F7+F9, documentation | F7 minor, F9 minor | guards wording corrected in both r1 documents; step-17 numbers marked SUPERSEDED in place | re-grep of both files |
| - | F8 minor | canonical CRLF payload shipped and pinned; the promised byte report is written | `gen244_r2_byte_report.txt`, G1 |
| - | F10 minor | `explore244_c.py` listed as a dead end alongside `explore244_a.py`; its empty output is **not** populated (Decision D4) | Scripts table below |

## Target and status

- Problem: **B - replica Ward identity**, edge `B.nonblock-h2-empty-cell-spectral-input`
  (frontier record `reports/graph/frontier.yaml` L29-40, a pointer with src, never authority).
- Manuscript authority, re-read live this round: `chapters/appH-microscopic-proofs.tex`
  `\section{Problem B: replica Ward identity}` L2199, `\label{sec:status-B}` L2200, and the
  ledger label at L2203-2205:
  `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law
  identity is established, but the stationarity condition for the tensor block is not
  derived.` **UNCHANGED by this package.**
- Missing step, appH L2225-2234: derive from the microscopic dynamics the entanglement
  stationarity condition `delta S_D = 0` for the allowed fixed-volume variations, and
  establish the area contribution and its relation to the *emergent* metric without
  presupposing that metric or the Chapter-5 fluctuation split; relating the replica-insertion
  response to the emergent metric still requires a specified map between them.
- Original target of the edge (as minted post-243): supply the spectral input that replaces
  the absent uniform-cone channel on per-ray data whose zero cell is **empty**, the branch the
  item-243 review names as the live descendant of avenue (1) and the highest-value follow-up.
- Dependencies: upstream gate `chapters/ch17-agenda.tex` `sec:ch17-order` L647-669 (order D1,
  C, F, N, then **B** as item 5 at L664-665, then G) and L671-676: "A derivation of B or F
  that still invokes Assumption `ass:dictionary` is DERIVED only after Problem A is." Problem A
  is author-parked on the routable side, so nothing above this edge is dispatchable, and no
  result here can lift that gate.
- Classification of this package: **PROGRAMME-CONDITIONAL**, not DERIVED. The inserted
  paragraph is a conditional bounded input inside the flat-cone scalar monodromy model,
  conditional on the two manuscript records at appH L2296 (`tau = 1`, `sigma = 0`) and
  L2349-2355 (`(tau,sigma) = (lambda,0)`, `2n` even), and it converts nothing.

## Source reading

**Digest + targeted reads.** `scratch/digest.md` was used for navigation only; the standing
dirty-tree caveat applies (`make_digest --check` is vacuous on this permanently dirty tree),
so every pin below was recomputed live from the files themselves.

Read IN FULL this round: `review-r1.md` (23479 B); `CLAUDE.md`; `.claude/agents/researcher.md`;
`payload_src_r1.tex`; `JOURNAL.md`; the two corrected ```latex``` blocks of `review-r1.md`
L100-112 and L118-125; `scripts/payload_kit.py` (the functions this pack calls:
`to_crlf_payload`, `read`, `chapter_labels`, `splice_before`, `GuardConfig`, `guards`,
`positive_controls`, `check_payload`, `compile_cert`, `selftest`).

Targeted reads: appH L2199-2216 (Problem B ledger label), L2223-2236 (missing step),
L2521-2534 (the item-243 payload tail, the insert anchor and the paragraph that follows it);
`ch17-agenda.tex` L645-676 (order and gating); `reports/graph/frontier.yaml` L27-42 (the
minted edge, its src ranges and its caveat - pointer only).

No file in the manifest was unread; no full scan is claimed, and none is required: this
package changes no definition, no assumption and no status passage in the manuscript.
Nothing was unreadable.

## Research and reasoning

### The finding-by-finding map

| # | Severity | Review defect | r2 resolution | Machine check |
|---|---|---|---|---|
| F1 | blocking | `proposal-r1.md` L247/L350 quote the r1 canonical payload as 4446 B; the true value is 4399 B | both occurrences corrected to `4399` (1384625 + 4399 = 1389024); residual count 0; every r2 number recomputed live rather than copied, which is the lesson of this finding | re-grep of `proposal-r1.md`: `4446` 0, `4399` 5 |
| F2 | blocking | `gen244_r1.py` L139-141 is a dead control (`is None if False else True` never calls `splice_before`); L60-61 is tautological | both deleted; `gen244_r2.py` counts only controls that call the code they test; 19 injected controls, all firing | `gen244_r2_output.txt` `controls fired: 19 of 19` |
| F3 | major | the payload attributes the pair-sum correction to Poisson summation / the Schlafli endpoint `theta = pi` as a derived mechanism | demoted in the corrected text to "a mechanism reading, not a derived statement"; the attribution sentence is gone | H2 forbidden needle `is Poisson summation` absent |
| F4 | major | the payload identifies the split parabolic pair with the theta mass the uniform-cone `mu=0` channel carried, "redistributed by the shear" - false, since that channel is the non-integrable term | replaced by the review's snippet: pair carries theta mass one; no inheritance from the `mu=0` channel; the finite mass `n` comes from the bulk lattice; convergence rests on `u_0 = pi^{-1} arccos(sech eta) > 0` for every `eta > 0` | H2 (8 required, 6 forbidden), H7 (7 deleted phrases absent everywhere), N1, N2, N2b, N3 |
| F5 | major | the pair-sum lemma is introduced as "The identity is what the computation establishes" with no proof qualifier | replaced by "which the computation establishes and does not prove", with the decay rate attributed to the numerics and an explicit statement that neither an analytic proof of `S` nor the coefficient of the correction is supplied | H2 required needle `establishes and does not prove` |
| F6 | minor | the label-mutation control at `gen244_r1.py` L98 is a no-op (`replace` of a string absent from the payload) | mutation made real: `payload + b'\n\label{x}\n'`, plus controls for an inserted `\ref` and an inserted `\cite` that r1 left guard-only | `CTRL-FIRED ctrl G3e an appended duplicate label is caught (the r6 no-op mutation replaced)` |
| F7 | minor | "13 local guards each with an injected positive control" overstates coverage | wording replaced in `proposal-r1.md` and `JOURNAL.md` step 17 with the review's sentence; the r2 generator has no such residue (every guard is covered by at least one control that calls it) | re-grep of both r1 documents |
| F8 | minor | the payload source sha1 is not pinned, the generator docstring promises a byte report it never writes, and no output files ship | authored and canonical sources pinned by sha1 **and** length and cross-checked against `to_crlf_payload`; `gen244_r2_byte_report.txt` written; four output files shipped | G1, G1b, byte report, all four `*_output.txt` |
| F9 | minor | `JOURNAL.md` step 17 carries stale byte numbers (4246 B, POST 1388932 = PRE + 4307) | marked SUPERSEDED **in place** with the corrected values (4336 B LF / 4399 B CRLF; POST 1389024 = PRE + 4399); the r1 text is kept verbatim as the record | re-read of JOURNAL.md L136-154 |
| F10 | minor | `explore244_c_output.txt` is 0 bytes and `explore244_c.py` is absent from the Scripts table | listed as a dead end alongside `explore244_a.py` (Decision D4: the empty output is not populated, since a pure revision round adds no computation) | Scripts table below |
| F11 | minor | comma splice across the display ("...correction, \\begin{equation} ... \\end{equation}, The identity is...") | resolved by snippet 1: the lead-in ends in a comma and the display is followed by a complete sentence | H4 (display byte-identical), cert (0 overfull) |

### Correction 1 (F5 + F3 + F11) - the corrected text, as inserted

Replaces r1 payload L26-36 (11 lines) with the review's 13-line block; the display L28-32 is
unchanged, which H4 proves byte-for-byte against the r1 canonical payload. In
`payload_src_r2.tex` this is L26-38:

```latex
For \(a\) in \((0,1)\) the pair of lattices attached to one offset sums to one half up
to an exponentially small correction,
\begin{equation}
  S(a,x)\;=\;\sum_{j\ge0}\mathrm e^{-x}I_{a+2j}(x)
            \;+\;\sum_{j\ge0}\mathrm e^{-x}I_{(2-a)+2j}(x)
            \;=\;\tfrac12+O(\mathrm e^{-2x}),
\end{equation}
which the computation establishes and does not prove: the decay rate is what the
numerics resolve, while neither an analytic proof of \(S\) nor the coefficient of the
correction is supplied here. What is established is the density statement itself, that a
spacing-two lattice of Bessel orders reproduces the uniform density, one half per offset
pair. Attribution of the correction to Poisson summation is a mechanism reading, not a
derived statement.
```

The transcription is machine-checked, not trusted: guard E10 of `edit244_payload_r2.py`
re-extracts both fenced ```latex``` blocks from the pinned `review-r1.md` and asserts byte
equality with the literals inserted. Guard G4 additionally compares the command multiset
before and after with **signed** per-token deltas (`cdelta`), because `Counter.__sub__`
silently drops negative entries and therefore cannot report a removed command; the predicted
delta for correction 1 is `{\theta: -1, \arccos: +1, \operatorname: +1, \eta: +2}` with `\(`
and `\)` each `+3`, and the measured delta matches. This is the item-144 escape-eating hazard
under control: every payload literal is built from raw strings and the generator re-checks
backslash survival.

### Correction 2 (F4) - the corrected text, as inserted

Replaces r1 payload L47-50 (4 lines) with the review's 8-line block; in
`payload_src_r2.tex` this is L49-56:

```latex
empty. What replaces the missing uniform-cone
channel is therefore not a root inside the cell but the pair of split parabolic shears at
\(\pm u_0\) and \(\pm(1-u_0)\), each of weight one, which together carry theta mass one.
No part of the certified mass is inherited from the uniform-cone \(\mu=0\) channel: that
channel carries the non-integrable term identified in the obstruction above, and the finite
mass \(n\) on the uniform cone comes from the bulk lattice. What restores convergence on the
empty-cell data is that the certified set is a spacing-two lattice whose smallest offset
\(u_0=\pi^{-1}\arccos(\operatorname{sech}\eta)\) is strictly positive for every \(\eta>0\).
```

The four sentences the review requires are all present (H2 required needles), and the six
r1 defect phrases are absent (H2 forbidden needles), including
`that is the same theta mass` and `redistributed by the shear`.

### Why the corrected statements are supported

The two corrected sentences are the only places where r2 asserts something the r1 payload did
not, and both are checked numerically in PART C of `verify244_r2.py` rather than argued in
prose. All numbers below were measured this round.

- **N1 - the split parabolic pair carries theta mass one and the certified set carries `n`.**
  Certified set `cosh(eta) cos(pi mu) = cos(pi k/n)`, `k = 0..n`; `u_k =
  pi^{-1} arccos(cos(pi k/n) sech eta)`; elliptic `w_k = 2` for `0 < k < n` (`A` elliptic,
  `A^{2n}` conjugate to `I`, so `M = I`), parabolic `w_k = 1` for `k in {0, n}`
  (`tr A = +-2`, `A != +-I`, `M` a non-trivial shear). Certified theta mass
  `sum_k w_k / 2 = n` exactly, for `n = 1, 2, 3, 5` at `eta = 0.3, 0.8`, with the parabolic
  pair alone equal to `1.000000000000` and `|u_n - (1 - u_0)| <= 1.1e-16`.
- **N2 - the finite mass is the bulk lattice, not the `mu=0` atom.** At `x = 20`,
  bulk lattice + `mu=0` atom = 1 / 2 / 3 for `n = 1, 2, 3` to within `4.7e-14`, while the
  bulk lattice **alone** deviates by `0.0898` and the atom is `0.089780312`, within `0.64%`
  of `(2 pi x)^{-1/2} = 0.089206206`. This is the quantitative content of "the finite mass
  `n` on the uniform cone comes from the bulk lattice" and of "that channel carries the
  non-integrable term": the atom's contribution is bounded by its own `x`-independent tail
  behaviour, which N2b measures as divergent.
- **N2b - the atom tail diverges.** `I(400)/I(100) = 2.094400` against the square-root-law
  prediction `sqrt(400/100) = 2.111111` (0.79%), with `I(100) = 7.295183`,
  `I(400) = 15.279032`. A term whose integrand grows like `x^{-1/2}` in this normalisation
  has a divergent tail integral, so it cannot be part of a finite theta mass.
- **N3 - `u_0 > 0` for every `eta > 0`, and `u_0 = 0` exactly at `eta = 0`.**
  `u_0 = 0.015908866995` (`eta = 0.05`), `0.094091980909` (`eta = 0.3`), `0.275582985671`
  (`eta = 1.0`), strictly increasing in `k`, mirror `u_n = 1 - u_0` to `0.0e+00`, for
  `n = 1..4`. The leading law is `u_0 = (eta/pi)(1 + O(eta^2))`: `u_0/(eta/pi)` deviates by
  `1.67e-05` at `eta = 0.01` and `4.16e-04` at `eta = 0.05`. At `eta = 0`, `u_0 = 0.0e+00`
  exactly and strict positivity fails - the parabolic pair collides with the `mu=0` channel,
  which is why the corrected sentence is scoped to `eta > 0`.
- **N4 - the `O(e^{-2x})` rate is resolved, and the precision floor is stated.** At
  `a = 0.25`, `S - 1/2 = 5.9339e-10` at `x = 10` and `2.0228e-13` at `x = 14`, nine times
  above the `2.2e-14` double-precision floor, giving rate `1.995984` with `|rate - 2| =
  0.0040`. The corrected text claims only that "the decay rate is what the numerics
  resolve"; N4 is the measurement that makes that claim true and simultaneously shows why no
  coefficient is asserted.

Comparison with the original target: the edge asked for the spectral input replacing the
absent uniform-cone channel on empty-cell per-ray data. That input is supplied and is now
stated without the false inheritance claim: the certified spacing-two lattice with strictly
positive smallest offset `u_0`, weights `w_k = 2` (elliptic) and `w_k = 1` (parabolic pair),
theta mass `n`, and a per-ray radial integrand `D(x) = n + O(e^{-2x})` so that the subtracted
heat-trace integrand is exponentially small and the per-ray constant converges across the
whole family including the counterexample interval. It supplies no clause of the stationarity
of the domain-functional variation and no clause of the map from seed data to the emergent
metric, and it evaluates no area response. The target therefore remains open.

### Literature checked vs not verified

No literature is cited by this package and none is relied on. No new BibTeX entry is
proposed, so `scripts/citecheck.py` is not applicable this round; the r1 package likewise
introduced no citation. The Chebyshev identity `tr M = 2 T_{2n}(cosh eta cos pi mu)` and the
elliptic/parabolic classification are elementary `SL(2,R)` facts used in r1 and re-checked
numerically in PART C, not imported from a source. `scripts/label_index.py` was used in r1
for `eq:per-ray-bessel-sum` (defined once, referenced three times) and H5 re-verifies that
surface live; the label is unchanged in r2.

### Two imprecisions found IN the corrected snippets (reported, not fixed)

The review's snippets are authoritative in a pure revision round, so both are inserted
byte-exactly. Two observations are recorded for the gatekeeper rather than silently
"improved":

1. Snippet 2 ends with "the certified set is a spacing-two lattice whose smallest offset
   `u_0 = ...`". Strictly the positive certified set is a **union** of `2(n+1)` spacing-two
   lattices, with offsets `u_k` and `2 - u_k` for `k = 0..n`, `j >= 0` (the payload states
   this exactly at its L15-18). The phrase is loose about the union but correct about the
   part that carries the weight: the smallest offset overall is `u_0` (since `u_k` is
   increasing in `k`), and the convergence argument needs only `u_0 > 0`. No claim in the
   paragraph depends on the set being a single lattice.
2. In the surviving r1 line "Summing this over the `n+1` offsets with the weights above
   gives the radial integrand ...", the antecedent of "this" shifts slightly once correction 1
   replaces the sentence that introduced the pair sum: it now refers to the block ending
   "...is a mechanism reading, not a derived statement" rather than to a single identity
   sentence. The next display spells out `D(x) = sum_k w_k S(u_k,x)`, so the mathematics is
   unambiguous.

Neither observation contradicts the text, and neither was acted on.

## Claim classification

| Statement | Class |
|---|---|
| Certified-root condition `cosh eta cos(pi mu) = cos(pi k/n)`, `k = 0..n`, and `u_k = pi^{-1} arccos(cos(pi k/n) sech eta)` | established derivation (r1, re-checked N1/N3) |
| `w_k = 2` elliptic for `0 < k < n`; `w_k = 1` parabolic for `k in {0,n}` | established derivation (`SL(2,R)` trace classification, r1 B1/V-series) |
| Certified theta mass `sum_k w_k/2 = n` | established derivation; N1 numeric confirmation to `1e-12` |
| `u_0 > 0` for `eta > 0`, `u_0 = 0` at `eta = 0`, `u_n = 1 - u_0` | established derivation; N3/N3c numeric confirmation |
| `S(a,x) = 1/2 + O(e^{-2x})` | **established numerically, not proved** - the corrected text says exactly this (F5) |
| the decay rate `2` and the resolved value `1.995984` | measurement; the coefficient is **not** asserted (F5) |
| Poisson-summation origin of the correction | **conjecture / mechanism reading only** (F3) |
| the split parabolic pair carries theta mass one and nothing is inherited from the `mu=0` channel | established within the model; N1/N2/N2b confirm (F4) |
| `D(x) = n + O(e^{-2x})`, so the per-ray heat-trace integrand converges across the family | conditional result, resting on the numerically established `S` |
| the flat-cone scalar monodromy model, `sigma_j = 0`, `tau_j = e^eta`, `eta > 0` | scope hypothesis, inherited from the item-239/240/243 records |
| appH L2296 and L2349-2355 as the recorded transmission data | manuscript input (phenomenological record of the integrated text), not derived here |
| the two conditional records' relation to the emergent metric | **unresolved** - the map is a missing step of Problem B and is untouched |
| anything about generic `sigma_j`, non-constant `tau_j`, or non-single-power monodromy | **out of scope**; the payload says so explicitly |

## Proposed changes

### File 1 - `chapters/appH-microscopic-proofs.tex` (integrator only)

Insert `payload_244_r2_canonical.tex` (sha1 `a9d39b03dbeb4df0433290a2e347fb8b83c9f72f`,
4871 B, 67 CRLF, ending `CRLF CRLF`, pure ASCII, no BOM) **before** the unique anchor, with
no deletion.

- Anchor (quoted, occurs exactly once, verified live):
  `\paragraph{Which first law is established (conditional; not closure).}`
  at line 2528, byte offset 365104, preceded by `CRLF CRLF`.
- Boundary before (kept): appH L2526 ends the item-243 payload
  "... and they add no closure to the missing step of Problem~B, which remains open.",
  L2527 blank.
- Boundary after (kept): L2529 "The identity above is a statement on a fixed diamond
  algebra: only ...".
- What is kept: everything above L2528 and everything from L2528 on, byte-identical. The
  insert is pure insertion; `len(POST) = len(PRE) + len(payload)` = 1384625 + 4871 =
  1389496, and `POST` sha1 `a88867eebc603ea5aae7cb15f3d041946d1433a6` (predicted
  independently by `gen244_r2.py` and reproduced by `cert244_r2.py`). **POST is not written
  to the repository by any script in this package.**
- The payload itself is unchanged from r1 except the two review snippets. Its closer survives
  verbatim (H3): "This paragraph is conditional and narrowly scoped. ... Problem~B remains
  open and PROGRAMME CONDITIONAL." with `PROGRAMME CONDITIONAL` occurring exactly once.
- Reference surface (H5, G3e): three `\eqref{eq:per-ray-bessel-sum}`, no new `\label`, no
  `\ref`, no `\cite`; `eq:per-ray-bessel-sum` is defined exactly once in `chapters/`
  (appH L2480).

### File 2 - `proposal-r1.md` (corrections 3 and 5; applied this round)

- L247 and L350: `PRE 1384625 + 4446 = POST 1389024` -> `PRE 1384625 + 4399 = POST 1389024`.
  The backticked string occurs **twice** identically, so the edit is a bulk replace with an
  assertion of zero residual `4446`; an `== 1` assertion failed first and the count is
  recorded here because it is exactly the class of error F1 is about. The review notes appH
  L380 and `JOURNAL.md` L175 are already correct; neither was touched.
- Scripts table (~L365): "13 local guards each with an injected positive control" ->
  "13 local guards, 7 with an injected local control and the remainder covered by the kit's
  controls, except the `no \cite` and `no \ref` guards, which are guard-only", per the
  review's sentence.
- New sha1 `4cf16d190f0989fbc489cb8bff1b6e1072a0803c`, 35480 B (was `681d744172d59fd9`,
  35371 B). No r1 mathematics, claim, verdict or status was altered.

### File 3 - `JOURNAL.md` (correction 5 and the r2 record)

- Step 17 opens with a bracketed SUPERSEDED note: the shipped authored file is 4336 B LF /
  4399 B CRLF and the POST quoted in that step is superseded by 1389024 B = PRE + 4399, with
  "The numbers in this step are kept verbatim as the r1 record."
- Step 17's `1388932 B = PRE + 4307 (the payload)` carries an inline
  `[SUPERSEDED: 1389024 B = PRE + 4399, step 21 and gen244_r2.py]`.
- Step 17's guards wording receives the same replacement as File 2.
- A new round-2 section (steps 22-37) is appended after the `<!-- more steps appended below
  -->` marker: numbered work steps, the F1-F11 mapping, the dead ends, the two snippet
  imprecisions, the explicit no-label-change line, and a final live-pins table.
- New sha1 `f6d2bf6d41c2db327a7bda4b643130a1aa0da689`, 27332 B. Additions are pure ASCII
  (the file carries 2 pre-existing non-ASCII bytes); the file remains LF.

### Stale passages elsewhere

None. The r2 payload introduces no new label, no new equation number and no citation, so no
other manuscript passage is affected by the insert; the two corrected regions are internal to
the payload. `reports/ledger.md` and `reports/graph/frontier.yaml` are **not** touched by
this package (they are outside my write scope and are the orchestrator's/planner's).

## Verification scripts

All paths are inside `proposals/244-b-empty-cell-spectral-input/`. Every run below was
executed under a hard timeout cap (300-580 s), in the foreground, with no backgrounded runs
and no zombie shells. Each script prints `RESULT`/`SUMMARY`/`CERT` lines and exits 0 on
success.

### Scripts table

| Script / file | sha1 | bytes | Role | Controls |
|---|---|---|---|---|
| `edit244_payload_r2.py` | `0328cc1b5d556c3a7d661f1bda0222ab1424d256` | 19813 | applies corrections 1 and 2 to the pinned r1 payload; writes `payload_src_r2.tex` + `payload_244_r2_canonical.tex` | 17 injected, all fire; 22 kit |
| `payload_src_r2.tex` | `3a676771a39865fdbbea49fe300d106c1d4417ca` | 4802 | authored payload, LF, 66 lines | pinned by sha1 + length |
| `payload_244_r2_canonical.tex` | `a9d39b03dbeb4df0433290a2e347fb8b83c9f72f` | 4871 | canonical CRLF payload, 67 CRLF, ends `CRLF CRLF`, ASCII, no BOM (F8) | cross-checked against `to_crlf_payload(src)` in both scripts |
| `gen244_r2.py` | `d79681b818e421a3bf7b9398b8897e213067a021` | 17431 | pins, guards, splice accounting, byte report; **10 local guards** (G1, G1b, G3a-G3f, G4, G5) | **19 injected, all fire; 22 kit** - every guard is covered by at least one control that calls it, including the `no \ref` and `no \cite` guards r1 left guard-only (F7 residue closed) |
| `gen244_r2_byte_report.txt` | `ddbfe218e969a14f03a374972e33b71b9f1f84b2` | 3132 | the byte report the r1 docstring promised (F8) | - |
| `verify244_r2.py` | `271119523976f3c28d3d60f82270aa0446279add` | 20994 | PART A = the r1 numeric pack re-run in full with its budget clock reset; PART B = 7 text-surface checks H1-H7; PART C = 28 numeric checks N1-N4 for the two corrected sentences, with 10 controls | 36 fired: 12 (A) + 14 (B) + 10 (C); every PART C control applies the **same** predicate to a mutated input |
| `cert244_r2.py` | `9ed3b4978080a184916d6a3ac5741236c37dda89` | 5506 | out-of-repo compile certificate on the splice into a COPY of appH; `--real-only`, `--ctrl-only` or both | real: PDF text probe; ctrl: 300-char unbreakable inline-math run; kit: injected trailing-space control |
| `explore244_a.py` | `a333de7c762173861b5e78871804b9728e45c1e3` | 6601 | **dead end / superseded** (F10): its root scanner undercounts tangential double roots (40 roots found where ~120 are expected at `n=2, eta=0.3`); a caveat the gatekeeper confirmed real with its own naive scan. **Do not run as evidence.** | - |
| `explore244_c.py` | `32cd6494ad6bd6e6cb9de80cf4eaa091dd5e0eeb` | 6230 | **dead end** (F10): the true per-ray Bessel integrand exploration, never run to completion (`explore244_c_output.txt` is 0 bytes); superseded by `verify244_r1.py`'s `D_of` under V4/V5 at far stronger tolerance. Listed, not populated (Decision D4). | - |
| `explore244_b.py` | `5af5aa84e6d296e6fc81fc94b9d9c121b2806573` | 5913 | not a dead end: it verified the closed-form certified set against a brute-force tangential-robust scan, 18/18 families (journal step 6). Its early prediction `D -> n+1` was falsified (step 8) and replaced by the multiplicity-split analysis. | - |
| `verify244_r1.py` | `75f50006fc37cb506e19251060c3af6d12643737` | 23844 | the r1 pack, re-run in full as PART A of `verify244_r2.py` | 12 fired |

Output files shipped: `edit244_payload_r2_output.txt` (2625 B), `gen244_r2_output.txt`
(3266 B), `verify244_r2_output.txt` (18609 B), `cert244_r2_output.txt` (1125 B),
`cert244_r2_ctrl_output.txt` (1075 B). They carry CRLF because Python's stdout wrapper on
Windows translates newlines; that is an artifact of capture, not of content.

### Reproduction pack

Run from `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/244-b-empty-cell-spectral-input`.
Every command is capped; the certificates are the slow ones.

```
python -I -X utf8 edit244_payload_r2.py    > edit244_payload_r2_output.txt 2>&1   # <60 s
python -I -X utf8 gen244_r2.py             > gen244_r2_output.txt 2>&1            # <120 s
python -I -X utf8 verify244_r2.py          > verify244_r2_output.txt 2>&1         # <300 s
python -I -X utf8 cert244_r2.py --real-only > cert244_r2_output.txt 2>&1          # <600 s
python -I -X utf8 cert244_r2.py --ctrl-only > cert244_r2_ctrl_output.txt 2>&1     # <600 s
```

Expected invariant outputs (these are the values the scripts assert; a mismatch is a failure,
not a tolerance):

| Step | Invariant output |
|---|---|
| edit | `RESULT  guards failed: 0   controls fired: 17 of 17 injected   kit controls: 22`, exit 0 |
| edit | E10: the two ```latex``` blocks re-extracted from the pinned `review-r1.md` are byte-identical to the inserted literals |
| gen | `RESULT  guards failed: 0   controls fired: 19 of 19 injected   kit controls: 22`, exit 0 |
| gen | `POST 1389496 = PRE 1384625 + payload 4871`; `anchor at byte 365104, line 2528` |
| gen | byte report rows: PRE 1384625 B / 7070 CRLF; authored 4802 B / LF 65; canonical 4871 B / CRLF 67; r1 canonical superseded `3c0708b3a119b28af396fa87838db8f0a7fdfd4b` 4399 B / CRLF 61; POST `a88867eebc603ea5aae7cb15f3d041946d1433a6` 1389496 B "not written to disk" |
| verify | `SUMMARY  checks 92/92 PASS   controls 12/12 FIRED` (PART A), then `SUMMARY-R2  checks 127/127 PASS   controls 36/36 FIRED   elapsed ~85s   PART A rc=0`, exit 0 |
| verify | H1: `21 new snippet lines, longest 92 B (limit 100), all present in the payload: True; payload-wide longest unbreakable word 54 B and longest inline-math body 57 B over 60 spans (limits 100/90); payload-wide longest source line 115 B vs r1 115 B` |
| verify | N1 parabolic pair `1.000000000000`, theta mass `= n` for n=1,2,3,5; N2 bulk+atom = 1/2/3 (dev <= 4.7e-14), bulk alone deviates by `0.0898`, atom vs `(2pi x)^-1/2` = `0.089206206` (0.64%); N2b ratio `2.094400` vs `2.111111` (0.79%); N3 `u_0` = `0.015908866995` / `0.094091980909` / `0.275582985671`, mirror `0.0e+00`; N3c `u_0 = 0.0e+00` at eta=0; N4 `S-1/2` = `5.9339e-10` / `2.0228e-13`, floor `2.2e-14`, rate `1.995984` |
| cert real | `rc=[0, 0, 0, 0]`; `undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0`; `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`; `Output written: 587 pages, 4163329 bytes`; probe found `1`; `git diff --check rc=0, 0 lines` with the trailing-space control `rc=2 -> FIRED`; `scratch trees removed: True`; `CERT PASS` |
| cert ctrl | `CERT FAIL` with `Overfull hbox: total 1, > 2.0pt 1, max 1469.141pt`, 587 pages, 4163362 bytes, scratch removed - the scan has teeth |

Note on reading the certificate lines: `cert244_r2.py` prints `overfull lines: N`, which
counts **log lines** matching the overfull pattern, including the kit's own summary line. In
the real run that count is 1 and the line it counts reads `total 0, > 2.0pt 0, max 0.000pt`.
The substantive numbers are the kit's `total` / `> 2.0pt` / `max` fields.

Caveat on single-mode runs: `cert244_r2.py` always ends with
`CERT-SUMMARY  BOTH AS EXPECTED`, which in a single-mode invocation means "no failure in the
mode(s) run", not "both modes were run". The two output files shipped here are from separate
invocations (`--real-only` and `--ctrl-only`); together they cover both expectations.

## Decisions Taken

- **D1 - r1 documents corrected in place, not superseded by a new file (corrections 3 and
  5).** The dispatch forbids overwriting r1 artifacts. The review's corrections 3 and 5 name
  `proposal-r1.md` and `JOURNAL.md` explicitly and require edits to them. I read "do not
  overwrite" as forbidding replacing the r1 record, not as forbidding the two-token and
  wording corrections the gatekeeper mandates; leaving a blocking finding (F1) unaddressed in
  the reviewed record is worse than a minimal edit. Applied: F1 both occurrences, F7 wording
  in both files, F9 supersession markers in place with the r1 text kept verbatim. Rejected:
  (a) leaving the stale `4446` in place and noting it here - F1 is blocking and its whole
  content is that a quoted number was wrong; (b) rewriting step 17 - that would destroy the
  r1 record the supersession markers exist to preserve.
- **D2 - F10: list `explore244_c.py` as a dead end; do not populate its output.** The
  dispatch allowed either. Populating it means running new code in a pure revision round, and
  the quantity it targets (`D(x)`, the per-ray Bessel integrand) is already computed by
  `verify244_r1.py`'s `D_of` under V4/V5 at far stronger tolerance, so the run would add no
  evidence. Rejected: running it and shipping an output file - it would be an unevidenced
  new artifact in a round whose scope is corrections.
- **D3 - H1 margin policy.** A payload-wide source-line-length limit is not the right
  predicate: r1's longest source line is 115 B and the whole-book certificate reports 0
  Overfull hbox, because LaTeX breaks prose at spaces. Enforcing 100 B payload-wide produced
  a spurious FAIL on a pre-existing r1 line. The r2 check therefore enforces line length only
  on the 21 new snippet lines (longest 92 B) and enforces payload-wide the two quantities
  that can actually produce a breach - the longest unbreakable word (54 B) and the longest
  inline-math body (57 B) - with the payload-wide line maximum reported as information.
  Three H1 controls (a 300-char inline run, a 120-char word, an over-long enforced line)
  prove the predicate has teeth. Rejected: a payload-wide 100 B limit (fails on r1 text the
  certificate proves harmless); no length check at all (loses the right-margin directive).
- **D4 - control design: shared predicates.** My first PART C draft contained two
  silently-vacuous controls (standalone arithmetic assertions that were false by
  construction, e.g. `abs(np.sum([2.,2.,2.]*0.5)-3.0) > 1e-12`). Every PART C control now
  calls the same `pred_*` function the real check calls, on mutated data, and requires
  `False`. This is the r1 F2/F6 defect class eliminated by construction rather than by
  inspection. Rejected: keeping the arithmetic assertions with a hand-check.
- **D5 - the r2 generator's own near-miss.** My first G4 control ("a removed r1 command is
  caught") was silent because the r2 payload no longer contains `\theta`, so the replacement
  was a no-op - the same defect class as F6, in my own r2 code, caught only by checking the
  fired count against the injected count. Replaced by a real command substitution
  (`\operatorname{sech}` -> `\mathrm{sech}`), which fires. Recorded in the journal (step 28)
  because a silent control is invisible otherwise.
- **D6 - the review's snippets are inserted byte-exactly.** Two imprecisions were found in
  them (see above). In a pure revision round the review's text is authoritative and I am not
  authorised to originate replacement wording; both are reported instead of fixed. Rejected:
  silently tightening snippet 2 to "a union of spacing-two lattices".
- **D7 - `cdelta` signed command deltas.** `Counter.__sub__` drops non-positive entries, so
  `cmds(new) - cmds(old)` cannot report a removed command; the escape-survival guard uses a
  signed delta over the union of keys. This is what made D5 detectable at all.
- **D8 - runtime discipline.** Every run capped in the foreground (edit <60 s, gen <120 s,
  verify <300 s with a 240 s internal budget, each certificate <600 s); no backgrounded
  runs; all scratch trees created outside the repository via `tempfile.mkdtemp` and removed
  in a `finally`. The stale part files `_v1.py` and `_v2.py` used to assemble
  `verify244_r2.py` were deleted, since the assembled file has been patched since and the
  parts would mislead a reader.

## Milestone assessment

**None - routine.** No MILESTONE.md trigger applies. This is a revision round: it changes no
status, priority or completion label, derives no new step of the Problem B missing step,
closes nothing, and introduces no new object. The inserted paragraph was already accepted by
the gatekeeper in r1 as "a conditional, narrowly scoped bounded positive"; r2 makes its
statements accurate and its tooling sound. The review's own disposition - "it closes nothing
and changes no label" - is the correct milestone reading, and I do not claim otherwise.

## Status-label recommendation

**None; no label change is proposed or implied.**

Critical-path list re-derived from the live sources this round: `ch17-agenda.tex`
`sec:ch17-order` L647-669 gives the order D1, C, F, N, **B** (item 5, L664-665), G, with A
and E outside the sequence and the gate at L671-676; the problem-ledger appendix at appH
`sec:status-B` L2200 gives `Status: OPEN. Priority: CRITICAL PATH. Completion:
PROGRAMME CONDITIONAL.` (L2203-2205). Both were read live. This package touches neither.
Affected labels: **none**.

## Author decision needed

None. The review records `No AUTHOR-DECISION and no LABEL-CHANGE-PROPOSED is required`, and
this round introduces no question of that kind. No STRUCTURAL item arises: nothing in r2
changes the NAMCG core, a definition, an assumption or a scope statement.

## Remaining open step

The original target - the Problem B missing step at appH L2225-2234 - remains open, and no
step of it is discharged here. Concretely, what is still needed:

1. A **proof** (not a measurement) of `S(a,x) = 1/2 + O(e^{-2x})`, and the coefficient of
   the correction, so that `D(x) = n + O(e^{-2x})` and hence the convergence of the per-ray
   heat-trace integral become derived rather than numerically established. The corrected
   payload now says this is not supplied; supplying it is the next derivation-grade step on
   this edge.
2. The **map from the seed data to the emergent metric**: the payload's `n` is a theta mass
   of the flat-cone scalar monodromy model, and nothing here relates it to the area response
   or to `g^{(0)}_{mu nu}` versus the emergent metric. The missing step names this explicitly.
3. **Stationarity**: no clause of `delta S_D = 0` for allowed fixed-volume variations is
   derived, and the payload says so.
4. **Widening the class**: generic `sigma_j`, non-constant `tau_j`, and monodromy that is not
   a single power of one transfer factor are all out of scope by the payload's own closer.
5. The **upstream gate**: per ch17 L671-676, any DERIVED status for B remains gated by
   Problem A, which is author-parked. Nothing in this package moves that gate.

## Special instructions for the gatekeeper

- This is a pure revision round. The scope of what may be re-verified is the five corrections
  and their consequences, not the r1 mathematics afresh. The r1 mathematics was accepted;
  PART A re-runs it unchanged and reports `92/92 PASS, 12/12 FIRED`.
- **Re-check the two snippets against `review-r1.md` L100-112 and L118-125 byte-for-byte.**
  Guard E10 does this programmatically, but an independent read is the point of the round.
- **What must not be asserted.** That `S(a,x) = 1/2 + O(e^{-2x})` is proved; that the decay
  rate `2` or any coefficient is derived; that the Poisson-summation origin is established;
  that the certified set is a single spacing-two lattice (see imprecision 1); that anything
  is inherited from the uniform-cone `mu=0` channel (this is the F4 correction and it is
  negative); that Problem B or the edge is closed; that any label changed.
- **Re-verify the pins live**, not from this document: PRE `364b0faf9b23d14f388f11ed2260f54c6f015d30`
  / 1384625 B / 7070 CRLF; authored `3a676771a39865fdbbea49fe300d106c1d4417ca` / 4802 B;
  canonical `a9d39b03dbeb4df0433290a2e347fb8b83c9f72f` / 4871 B / 67 CRLF; POST (predicted,
  never written) `a88867eebc603ea5aae7cb15f3d041946d1433a6` / 1389496 B; review
  `cf5576244a6f50aebb2facac12731a1b9aed3941` / 23479 B. The r1 canonical value `4399` B is
  recomputed live by `kit.to_crlf_payload`, never hardcoded.
- **Re-run the controls, and check the counts.** `gen244_r2.py` must report `19 of 19`
  injected controls firing and `guards failed: 0`; `verify244_r2.py` must report
  `127/127` and `36/36`; the real certificate must PASS with `max 0.000pt` and the control
  certificate must FAIL with an overfull box above 2pt. A control count that does not match
  the injected count is the F2/F6 defect and should be treated as blocking.
- **Two weak links retained honestly.** (i) The `O(e^{-2x})` rate rests on numerics with a
  stated precision floor (`2.2e-14`, margin 9x at `x = 14`); the rate `1.995984` deviates
  from `2` by `0.0040`, so the text claims only that the numerics resolve the rate. (ii) The
  `mu=0` atom's `0.64%` agreement with `(2 pi x)^{-1/2}` is a leading-order comparison, not
  an identification; no exact asymptotic equality is claimed.
- **The certificate's `overfull lines: 1` in the real run is the kit's summary line**, whose
  content reads `total 0, > 2.0pt 0, max 0.000pt`. Read the fields, not the line count.
- **`CERT-SUMMARY BOTH AS EXPECTED` in a single-mode run means "no failure in the modes
  run".** The two shipped output files come from separate invocations.
- **No file outside `proposals/244-b-empty-cell-spectral-input/` was written, no git write
  command was run, and no branch operation was performed.** The `proposal-r1.md` and
  `JOURNAL.md` edits are inside this folder and are recorded with before/after and new sha1s.
- No file in this package makes spacetime or the metric fundamental; the emergent status of
  both is untouched, and the payload's own closer limits it to the flat-cone scalar monodromy
  model.