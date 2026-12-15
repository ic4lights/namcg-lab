# Proposal 219-b-p-pairing-tier-correction, round 1

## Result

This package corrects an integrated tier error (PRIOR-CLAIM-ERROR, M3). It was found as review 218-r1 P1, kept in
review 218-r2, and recorded in ledger ## 218. It also absorbs review 217-r1 m3.

**The error.** Six integrated appH sentences, in the Problem B chain, assert unconditionally that the reduced density
matrix of the half-space state is the integral doubled by the reflection P of the chart and the matrix index. Two
integrated items say otherwise:
- **Item 217 (L2931):** "Which of \(P\) and \(P_\ast\) gives the conjugate of the state prepared by \(H_-\) is not
  derived here".
- **Item 218 (L2956):** under the OS input (I), the pairing is \(P_\ast\). The P-doubled integral is that reduced
  density matrix only in the scalar and ghost sectors and on the bosonic background.

**Also false as stated.** One sentence (L2748, "Pairing") is false for the \(n_D\) Dirac fields of its paragraph. By
item 217, the P-doubled Dirac data differ from the background at zeroth order.

**One conclusion out of scope.** The Dirichlet-to-Neumann conclusion (L2715) was computed for P and for the chart
alone, not for \(P_\ast\).

**What the edits do.** Six replace-type edits (E1-E6) restore the correct tier:
- **Definitional sentences:** "taken here to be" or "defined with".
- **DtN conclusion:** re-scoped to the two pairings actually compared. The \(P_\ast\) comparison is explicitly not
  made.
- **Pairing sentence:** restated with \(P_\ast\) for the whole content and P for the bosonic sectors only.
- **Area response (L2717):** for rotation-invariant \(\varpi\), it is recorded to carry over to \(\rho_D\) defined
  with \(P_\ast\), by the integrated L2931 sentence.

No new mathematics, no new assumption and no label change. Problem B stays OPEN / CRITICAL PATH / PROGRAMME
CONDITIONAL.

## Target and status

- **Problem B.** Ledger label (appH L2202-2205, verbatim): "Status: OPEN. Priority: CRITICAL PATH. Completion:
  PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is
  not derived."
- **ch17.** L121 opens the Problem B passage; L664 is the item "Problem~B: derive the fixed-volume tensor-block
  stationarity". The full-GR critical-path set is unchanged.
- **Original target.** Derive fixed-volume stationarity of the tensor block, which discharges ass:EE.
- **Sub-object touched.** The definition and tier of \(\rho_D\), the half-space reduced density matrix used by the B
  replica chain (items 213-218).
- **Classification.** Correction of the integrated record. It is neither DERIVED nor PROGRAMME-CONDITIONAL as a new
  result: it re-tiers existing statements to match integrated items 217/218.
- **Dependencies.** Item 218 must be integrated first, because the E1/E3 forward references resolve to its heading.
  It is integrated (live appH 6d3f5fcc..., heading at L2943: "The conjugate of the half-space state and the matrix
  gauge transformations").
- **Discrepancies.** None found between ch17 and the ledger for B.

## Source reading

**Method:** digest + targeted reads. `make_digest.py --check` prints DIGEST CURRENT, which is vacuous on this dirty
tree. Live appH was re-hashed against the PRE pin: it matches.

**Read in full:**
- appH L2690-2760: the rotation-covariant/reflection, DtN and Gauss-law edge paragraphs, and the edge-integral
  paragraph start.
- appH L2906-2926: item 216.
- appH L2928-2958: items 217 and 218.
- appH L2202-2205: the B label.
- ch17 L121, L664, L707: the B entries.
- Review 218-r1 (P1, Corrected snippet, avenues).
- Review 218-r2 ("Findings").
- Proposal 218-r2 (P1 record).
- Review 217-r1 (m3 and scope answers).
- Ledger ## 218.

**Not done:** a full scan. This package changes definitional/scope passages (3(c)), and ordinal 143 is a 3(a)
ordinal. The gatekeeper's split-pass full scan is therefore mandatory.

**Error-pattern sweep (all `chapters/*.tex`):** I grepped for `reflection \(P`, `doubled by`, `doubled with`,
`glued to its image`, `defined with \(P`, `reduced density matrix`, `half-space`, `doubled data` and `P_\ast`. Every
hit outside appH is unrelated: ch11 L266 is a generic "functional of the reduced density matrix", and there are no
half-space or pairing hits in any other chapter. The appH hits are classified in the table under "Proposed changes".

## Research and reasoning

**Supporting integrated sentences (quoted from live appH):**
- **S1, L2931 (item 217):** "Which of \(P\) and \(P_\ast\) gives the conjugate of the state prepared by \(H_-\) is
  not derived here; defining \(\rho_D\) with \(P_\ast\) assumes that this conjugation is a symmetry of the background.
  In the bosonic sectors both are symmetries of the background, and along directions invariant under the rotations
  about \(\Sigma\) the two definitions give the same first-order replica data."
- **S2, L2931 (item 217):** "With \(P\) the doubled Dirac data therefore differ from the background at zeroth order
  along the whole slice, and the Dirac part of the replicas built with \(P\) is not the integral over the background."
  The same sub-paragraph says that \(P_\ast\) "also preserves the bosonic coefficient fields".
- **S3, L2935/L2939 (item 217):** \(P_\ast\), the rotations and \(I\) act on the cover with the recorded Dirac
  gluings. They preserve \(E_\delta\) and \(\Omega_\delta\). The kernel and the fields of \(\mathcal O_f\) are
  invariant under \(P_\ast\) (exact symbolic check recorded there).
- **S4, L2956 (item 218):** under (I), "\(\rho_D\) defined with \(P_\ast\) is the reduced density matrix ... for the
  whole content". The P-doubled integral "is that reduced density matrix in the scalar and ghost sectors and on the
  background of the bosonic sectors". "Along the other directions of the connection sector, statements made with
  \(P\) concern a different object".

**Per edit:**
- **E1 (L2701):** the review's corrected wording, verbatim.
  - The forward reference "the paragraph on the conjugate of the half-space state" is in the manuscript's
    "the paragraph on <heading head>" style. It matches the L2943 heading "The conjugate of the half-space state and
    the matrix gauge transformations" (the phrase occurs in no other heading).
  - The following sentence, "When the Euclidean action is invariant under \(P\) this is the half-plane integral on the
    background itself; ...", is about the defined object and stays true.
- **E2 (L2708):** adds "taken here to be". The relative clause "which is invariant under the rotation only if the
  action is invariant under \(P\)" now attaches to the P-doubled integral, as it did before. That is a true statement
  about that object.
- **E3 (L2715).** The DtN computation compares \(Q_+\) with \(Q_-\) (the chart alone, \(a^\mu\) identified) and with
  \(Q_-\circ P\). Both fail at the sampled degree-three directions.
  - What this licenses: the integral over the background is not the doubled integral for either of those two
    pairings (Gaussian half-space integrals prepare the same state iff their DtN data agree, by the paragraph's first
    sentence).
  - What it does not license: anything about \(P_\ast\).
  - The re-scope names the two pairings computed and states that the \(P_\ast\) comparison is not made. That is
    avenue 1 of review 218-r1 (recompute L2704-2706 and L2715-2717 with \(P_\ast\)), and it is not computed here.
- **E4 (L2717).** "Let \(\rho_D\) be ..., with the reflection \(P\)" becomes "..., defined with the reflection
  \(P\)". This is the same tier error in definitional form: L2907 cites it ("As in the paragraph on
  Dirichlet-to-Neumann data"). It is included under the orchestrator's instruction to fix other instances of the same
  error.
  - **Added sentence (transfer).** "Since \(\varpi\) is rotation-invariant, \(\rho_D\) defined with \(P_\ast\) has the
    same first-order replica data, by the paragraph on Dirac fields and the reflection of the slice." This is S1's
    last clause applied to the setting of L2717.
  - **Why S1 applies here.**
    - L2717's setting has \(n_D=0\), i.e. bosonic sectors only.
    - Its background, the constant block \(\bar\Theta\), is in the radial block class (constant \(F\), \(b\)) of
      items 216/217.
    - Its \(\varpi\) is rotation-invariant (that paragraph's hypothesis).
    - The vector index is glued without rotation, the gluing of item 216.
    - Item 216's identity holds "for every value of the proper-time limit", so the fixed-state flat-cone term is
      covered.
  - **What this is.** A transcription of an integrated statement, not new mathematics. The L2717-2719 area response
    (\(\delta S_D|_{\LUV^2}\), \(c_A=N_{\mathrm{tot}}/6\), \(c_A-c_T=4\) at \(n_D=0\) on nonconstant directions)
    therefore holds for \(\rho_D\) defined with \(P_\ast\) too. This is the conclusion review 218-r1 says survives.
- **E5 (L2748, "Pairing").** Review 218-r1 offers two options: "with the reflection \(P_\ast\)" or "of the bosonic
  sectors". Both statements are true:
  - With \(P_\ast\), the doubled data equal the background data on the radial block class for the whole content
    (S2 for the bosonic fields, S3 for the Dirac fields). The doubled integral is therefore the integral over the
    background, and the paragraph's statements (made on regular pulled-back backgrounds, with the antiperiodic Dirac
    gluing) apply.
  - With \(P\), this holds only for the bosonic sectors (S2).

  The new sentence states both, with "defined with" for the tier. The \(P_\ast\) form is the one that serves the B
  chain, because it covers \((N_s,n_D)=(6,2)\). The \(P\) half keeps the bosonic statement that was already true. The
  tail of the sentence (the chart alone: coefficients jump across the slice, flat-cone statement not established) is
  untouched. The first sentence of the "Pairing" sub-paragraph compares P with the chart alone at constant
  \(\bar\Theta\). That is a true comparison of two objects, and it is untouched.
- **E6 (L2907, item 216):** adds "taken here to be". The rest of the definition, including "with the reflection \(P\)
  ... and the fibre identified", is kept. Item 217 follows two paragraphs later and states the \(P_\ast\) version
  (L2935: "With \(\rho_D\) defined with \(P_\ast\), the first of the two hypotheses ... is therefore derived along
  these directions for every \(n_D\)"). So the 216 \(c_{--}=0\) conclusions already transfer in integrated text, and no
  extra sentence is needed.

**Literature:** none needed. There are no new citations.

## Claim classification

| Claim | Class |
|---|---|
| E1/E2/E6: P-doubled integral is the object *taken* as the RDM in those paragraphs | definitional (re-tier of existing text) |
| E3: background integral differs from the P-doubled and chart-doubled RDMs on sampled degree-3 directions | established (existing exact DtN computation, re-scoped) |
| E3: comparison for \(P_\ast\) | unresolved (not computed; avenue 1) |
| E4: \(\rho_D\) with \(P_\ast\) has the same first-order replica data for rotation-invariant \(\varpi\) | established in integrated text (L2931 + 216 identity), transcribed |
| E5: \(P_\ast\)-doubled data = background data on the radial block class, whole content | established (integrated 217 exact symbolic) |
| E5: P-doubled = background for the bosonic sectors only | established (integrated 216 L2909 / 217 L2931) |
| Which pairing gives the conjugate | conditional on (I) per item 218; otherwise unresolved |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex` only.
- PRE sha1 6d3f5fcc7065e53bec982651106bb991ba56c1a0 (1,334,514 B).
- POST sha1 b3f1f3d8f267f0e9820619c6d46afbd43a4f77ee (1,335,240 B, +726 B).
- The line count is unchanged. Only lines 2701, 2708, 2715, 2717, 2748 and 2907 change.
- Every OLD string below occurs exactly once in PRE, and every NEW string zero times in PRE (asserted).
- Everything outside the OLD spans is kept byte-for-byte.

### Edit table

| # | Line | Reason | dB |
|---|---|---|---|
| E1 | 2701 | tier, verbatim review wording + forward ref | +135 |
| E2 | 2708 | tier "taken here to be" | +17 |
| E3 | 2715 | re-scope DtN conclusion to pairings computed; P_* not made | +179 |
| E4 | 2717 | tier "defined with"; P_* transfer from L2931 | +188 |
| E5 | 2748 | false for Dirac with P; P_* whole content, P bosonic only | +190 |
| E6 | 2907 | tier "taken here to be" | +17 |

**E1 OLD**
```latex
is the Gaussian integral over that half-space glued to its image under the reflection \(P\colon x^2\mapsto-x^2\) of the chart and the matrix index.
```
**E1 NEW**
```latex
is taken here to be the Gaussian integral over that half-space glued to its image under the reflection \(P\colon x^2\mapsto-x^2\) of the chart and the matrix index; which pairing gives the conjugate of that state is treated in the paragraph on the conjugate of the half-space state.
```
**E2 OLD**
```latex
so its reduced density matrix is the integral over the background doubled by \(P\)
```
**E2 NEW**
```latex
so its reduced density matrix is taken here to be the integral over the background doubled by \(P\)
```
**E3 OLD**
```latex
For these directions the integral over the background is therefore not the reduced density matrix of the connection sector.
```
**E3 NEW**
```latex
For these directions the integral over the background is therefore not the reduced density matrix of the connection sector defined with \(P\) or with the reflection of the chart alone; the comparison for the pairing \(P_\ast\) of the paragraph on the conjugate of the half-space state is not made here.
```
**E4 OLD**
```latex
\(H_-\), with the reflection \(P\) of the preceding paragraph: the integral over \(H_-\) glued to its image under \(P\).
```
**E4 NEW**
```latex
\(H_-\), defined with the reflection \(P\) of the preceding paragraph: the integral over \(H_-\) glued to its image under \(P\). Since \(\varpi\) is rotation-invariant, \(\rho_D\) defined with \(P_\ast\) has the same first-order replica data, by the paragraph on Dirac fields and the reflection of the slice.
```
**E5 OLD**
```latex
On the radial block class with the reflection \(P\) the reduced density matrix is the integral over the background and the statements above apply;
```
**E5 NEW**
```latex
On the radial block class the reduced density matrix defined with the pairing \(P_\ast\) of the paragraph on Dirac fields and the reflection of the slice is the integral over the background for the whole content, and the statements above apply; defined with the reflection \(P\) it is so for the bosonic sectors only, by that paragraph;
```
**E6 OLD**
```latex
\(\rho_D\) is the reduced density matrix on the wedge
```
**E6 NEW**
```latex
\(\rho_D\) is taken here to be the reduced density matrix on the wedge
```

**References and labels.**
- No `\ref`, `\cite` or `\label` is added. The kit label guard ran on the six full POST lines.
- The two text references are both new strings, each occurring twice in POST:
  - "the paragraph on the conjugate of the half-space state" resolves to the L2943 heading.
  - "the paragraph on Dirac fields and the reflection of the slice" resolves to the L2928 heading "Dirac fields and the
    reflection of the slice".
- Neither collides with an existing "paragraph on ..." phrase. The 218 text's shorter "the paragraph on Dirac fields"
  is left as is.

**Other appH hits of the pattern, not edited (with reason):**
- **L2701, 2nd sentence** ("When the Euclidean action is invariant under \(P\) this is the half-plane integral ..."):
  a statement about the defined object; true.
- **L2706** ("the only first-order direction ... for which the scalar, connection and ghost operators are all
  \(P\)-invariant"): a statement about P-invariance; exact and true.
- **L2710 scope closer** ("the reflection \(x^2\mapsto-x^2\) of the chart and the matrix index"): a scope list, not an
  assertion.
- **L2715** "with the reflection \(P\) ..., \(Q_+\) and \(Q_-\circ P\) differ by a gauge rotation": a computation, true.
- **L2717** "The same holds for the reflection of the chart alone ...": true; untouched.
- **L2748, 1st sentence** (P vs chart alone at constant \(\bar\Theta\)): a true comparison.
- **L2854** "the integral over the background is not established as the reduced density matrix of the connection
  sector": "not established" holds for every pairing; not the same error.
- **L2909** "The coefficient fields of the background are invariant under \(P\)": bosonic setting; true.
- **L2922** "the invariance of their replicas under \(P\) with the recorded gluings is not examined": item 217 has since
  examined it (failure at zeroth order) and stated the \(P_\ast\) replacement two paragraphs later. This is mildly
  dated but not a tier error, and it is consistent as a scope statement of the 216 paragraph. Left untouched to keep
  the package minimal; the gatekeeper may ask for "here".
- **L2926 scope closer** ("and the reflection \(P\) ..."): a scope list.
- **L2956** (item 218): already conditional.

**Stale passages elsewhere:** none. There are no hits outside appH (sweep above).

## Verification scripts

All scripts are in `proposals/219-b-p-pairing-tier-correction/` and are run from the repo root. Outputs are saved as
`*-output.txt`.

**Reproduction pack:**
1. `python proposals/219-b-p-pairing-tier-correction/edit219_r1.py`
   - Expected invariants:
     - `EDIT E1..E6 applied exactly once` with deltas +135/+17/+179/+188/+190/+17.
     - Per-command deltas: E3 `\ast`+1; E4 `\varpi`,`\rho`,`\ast` +1 each; E5 `\ast`+1; others {}.
     - Inline-math pairs: E3 0->2, E4 4->7, E5 1->2.
     - `total backslashes PRE 72558 POST 72575 (delta 17)`.
     - `0 control bytes in new spans; CRLF count unchanged (6721)`.
   - Kit output: `payload guards: CLEAN` on the six full POST lines, then 19 `CTRL-FIRED` lines (bom, bare-lf, bare-cr,
     control-byte, double-blank, trailing-ws, label, display/inline/brace balance, long-inline, non-ascii,
     closure-claim, process-language, new-label, escape-tail, inline-split, double-backslash-cmd, orphan-name). The
     start, closer and cite guards are disabled because these are mid-line replacements, not paragraphs.
   - Pins:
     - `PRE sha1 6d3f5fcc7065e53bec982651106bb991ba56c1a0 1334514 B`
     - `POST sha1 b3f1f3d8f267f0e9820619c6d46afbd43a4f77ee 1335240 B (delta +726)`
   - Writes `appH-spliced-r1.tex` and `splice-r1.txt`.
2. `python proposals/219-b-p-pairing-tier-correction/test_pins_r1.py`
   - Expected invariants:
     - Live appH = PRE pin.
     - Inverse replacement E6..E1 (each new span found once, old absent in POST) gives `reconstructed PRE sha1
       6d3f5fcc... 1334514 B == PRE pin`.
     - `changed lines: [2701, 2708, 2715, 2717, 2748, 2907]`.
     - `CTRL-FIRED corrupted POST fails the pin`.
     - Probe counts: "taken here to be" 3, "paragraph on the conjugate of the half-space state" 2, "paragraph on Dirac
       fields and the reflection of the slice" 2 (all 0 in PRE).
     - Final line: `TEST PINS PASS`.
3. `python proposals/219-b-p-pairing-tier-correction/cert219_r1.py <scratch-dir-outside-repo>`
   - Expected invariants:
     - `rc=[0, 0, 0, 0]`, 571 pages.
     - `undefined citations: 0, undefined references: 0, multiply defined: 0`.
     - `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`.
     - 9 new-wording probes = 1 each.
     - `git diff --check rc=0`, with the trailing-space control FIRED.
     - `CERT PASS`.
     - 4 old-wording absent-probes = 0; the absent-probe control (shared substring present) = FIRED.
     - Final line: `CERT219 PASS`.
   - The E2 probe ends at "integral over" because a page break falls there in the PDF (verified by inspection).

**Right-margin scan:** 0 overfull boxes in the whole book with the spliced appH.

## Decisions Taken

- **L2748: chose both readings, \(P_\ast\) for the whole content and \(P\) for the bosonic sectors only, over a single
  option.**
  - Why: the \(P_\ast\) clause is the one that serves the B derivation chain (it covers \((6,2)\) Dirac content), and
    the \(P\) clause keeps an already-true bosonic statement.
  - Rejected: "of the bosonic sectors" alone. It is true, but it drops the \(n_D\) content that the paragraph's
    comparators use.
  - Rejected: "\(P_\ast\)" alone. It would silently delete a true statement.
- **L2715: re-scope plus scope note, rather than deferring the whole sentence.** The computation genuinely licenses the
  P and chart-alone statements. The \(P_\ast\) DtN comparison is avenue 1 (positive-aimed) and is not computed here.
- **L2717: included as a same-error instance**, using "defined with" (it is a "Let" definition), and added the
  \(P_\ast\) transfer sentence from integrated L2931. That records the surviving area-response result for the pairing
  that item 218 selects under (I). Rejected: leaving L2717 as is, since L2907 cites it as the source of the P
  definition.
- **L2907: no transfer sentence.** Item 217 states the \(P_\ast\) version two paragraphs later.
- **L2922: left unedited** (dated scope statement, not a tier error); listed for the gatekeeper.
- **Wording:** "taken here to be" for indicative definitions and "defined with" for "Let"/noun-phrase definitions. This
  matches item 217's existing "defining \(\rho_D\) with \(P_\ast\)" and "\(\rho_D\) defined with \(P_\ast\)".

## Milestone assessment

M3 (PRIOR-CLAIM-ERROR) is being **resolved** by this package. If it is accepted and integrated, the M3 flag carried
since 218-r1 should clear for these six sentences. Otherwise this is routine: there is no breakthrough.

## Status-label recommendation

**Current critical-path set (ch17 + ledger):** A, B, C, D1, E, F, G-derived, N.

**Affected:** B only. Unchanged: OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change is recommended.

## Author decision needed

None.

## Remaining open step

- **For this correction:**
  - the \(P_\ast\) versions of the L2704-2706 invariance conditions and of the L2715 DtN comparison (avenue 1 of review
    218-r1: positive-aimed, recorded inputs only);
  - the OS vs gauge-fixed Krein/BRST-majorant reading of the half-space state (avenue 3), which decides between
    \(P_\ast\) and the chart-alone pairing without (I).
- **For Problem B:** replica selection at (6,2) (gated on A), (I) itself, fixed-volume stationarity of the tensor
  block, and ass:EE.

## Special instructions for the gatekeeper

- **Scans.** Run the 3(a)/3(c) split-pass full scan (ordinal 143; definitional passages change).
- **Verify the E4 transfer sentence** against L2931's last clause and item 216's identity (L2909-2911). Confirm:
  - the L2717 setting (\(n_D=0\), constant \(\bar\Theta\) in the radial block class, rotation-invariant \(\varpi\),
    fibre glued without rotation) satisfies its hypotheses;
  - "first-order replica data" covers the fixed-state flat-cone term ("every value of the proper-time limit").
- **Verify E5 against S2/S3.** \(P_\ast\) preserves all coefficient fields (bosonic and Dirac) on the radial block
  class and acts on the cover with the antiperiodic gluing. P preserves the bosonic fields only.
- **Must not be asserted:** that \(P_\ast\) is derived to be the conjugation (it is conditional on (I)), or that the
  \(P_\ast\) DtN comparison was made.
- **Re-check** that the E1/E3 forward reference resolves uniquely to the L2943 heading, and that E4/E5's "the paragraph
  on Dirac fields and the reflection of the slice" resolves to L2928.
- **Integration order:** after item 218 (already integrated). Re-pin PRE at integration time; every old string is
  asserted exactly once.
