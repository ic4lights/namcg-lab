# Proposal 219-b-p-pairing-tier-correction, round 2

## Changes from r1

Review 219-r1 (ACCEPT WITH REQUIRED REVISIONS, provisional on the 3(a)/3(c) full scan; OPEN 0/0). Every finding is
addressed. The review's Corrected snippet is used verbatim; I found no error in it.

| Finding | Severity | Action in r2 |
|---|---|---|
| 1. E4 transfer sentence interrupts the antecedent of "Then ... these doubled data" at L2717 and states a conclusion before its data | minor (required) | E4 split. **E4a** (L2717) keeps only the tier change "defined with the reflection \(P\)" (r1 E4 NEW minus the transfer sentence). **E4b** (L2721) puts the transfer sentence after "...breaks these statements)." with OLD `breaks these statements). Along these directions` (occurs once in PRE, asserted), review wording verbatim. |
| 2. L2922 "is not examined" conflicts globally with L2931/L2939, which examine it | minor (required) | New **E7** (L2922): OLD `with the recorded gluings is not examined; for` (once in PRE, asserted) -> `with the recorded gluings is not examined here; for` (+5 B). |
| 3. E2 "so" reading; E3/E5 attribution of \(P_\ast\) | none (recorded) | No action, as the review directs. |
| 4. Scan proviso | (procedural) | No text change. The 3(a)/3(c) split-pass full scan remains with the gatekeeper. |

E1, E2, E3, E5 and E6 are byte-identical to r1 (same OLD/NEW strings and deltas; asserted again in `edit219_r2.py`).

**Reading check of E4b in place.** The sentence before the new one reads "The same holds for the reflection of the
chart alone, ... and for the transition matrix of \(\Psi_-\) and \(\Psi_+\) (... breaks these statements)." In E4b,
"the same holds" therefore refers, like that sentence, to the displayed area response \(\delta S_D|_{\LUV^2}\) (now
fully computed for \(P\)). The sentence is followed by "Along these directions the area coefficient ... is therefore
its flat-cone value, \(c_A=N_{\mathrm{tot}}/6\) ...". That conclusion now covers \(\rho_D\) defined with \(P\), with
the chart alone and with \(P_\ast\), which is what review 219-r1 records as established. L2717 again reads "defined
with the reflection \(P\) ...: the integral over \(H_-\) glued to its image under \(P\). Then
\(\operatorname{Tr}\rho_D^n\) is the integral ... with these doubled data". "These doubled data" are unambiguously the
\(P\)-doubled data.

**Mechanical consequences.**
- POST is re-pinned at c3c1be54ee170af1ac6170a4666a02143a440f48 (1,335,270 B, +756 B against PRE; r1 was +726). The
  arithmetic: 726 - 188 (r1 E4) + 8 (E4a) + 205 (E4b) + 5 (E7) = 756.
- The changed-line set is {2701, 2708, 2715, 2717, 2721, 2748, 2907, 2922}.
- All r1 files are untouched. New files use r2 names.

## Result

This package corrects an integrated tier error (PRIOR-CLAIM-ERROR, M3). It was found as review 218-r1 P1, kept in
review 218-r2, and recorded in ledger ## 218. It also absorbs review 217-r1 m3.

Several integrated appH sentences in the Problem B chain assert unconditionally that the reduced density matrix of the
half-space state is the integral doubled by the reflection \(P\). Integrated items 217 (L2931) and 218 (L2956) say the
pairing that gives the conjugate is not derived, and that it is \(P_\ast\) under input (I).

Three other passages are also wrong as they stand:
- The L2748 "Pairing" sentence is false for the \(n_D\) Dirac fields with \(P\).
- The L2715 DtN conclusion was computed only for \(P\) and the chart alone.
- The L2922 "not examined" is stale against L2931/L2939.

Eight replace-type edits (E1-E3, E4a, E4b, E5-E7) restore the correct tier:
- **Definitional sentences:** they now read "taken here to be" or "defined with".
- **DtN conclusion:** re-scoped to the two pairings computed. The \(P_\ast\) comparison is explicitly not made.
- **"Pairing" sentence:** restated with \(P_\ast\) for the whole content and \(P\) for the bosonic sectors only.
- **Area response:** recorded, after its computation, to carry over to \(\rho_D\) defined with \(P_\ast\) for
  rotation-invariant \(\varpi\). This transcribes L2931.
- **L2922:** scoped with "here".

The package adds no new mathematics, no new assumption and no label change. Problem B stays OPEN / CRITICAL PATH /
PROGRAMME CONDITIONAL.

## Target and status

- **Problem B.** Ledger label (appH L2202-2205, verbatim): "Status: OPEN. Priority: CRITICAL PATH. Completion:
  PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is
  not derived."
- **ch17.** L664: "Problem~B: derive the fixed-volume tensor-block stationarity from the microscopic action, not only
  for conformal variations." The full-GR critical-path set (A, B, C, D1, E, F, G-derived, N) is unchanged.
- **Original target:** fixed-volume stationarity of the tensor block, which discharges ass:EE.
- **Sub-object touched:** the definition and tier of \(\rho_D\) in the B replica chain (items 213-218).
- **Classification:** a correction of the integrated record. It is neither DERIVED nor PROGRAMME-CONDITIONAL as a new
  result.
- **Dependencies:** item 218, already integrated (heading at L2943).
- **Discrepancies:** none between ch17 and the ledger.

## Source reading

Method: digest + targeted reads. This is not a full scan; the gatekeeper's 3(a)/3(c) split-pass scan is mandatory.

- **Re-hash:** live appH sha1 6d3f5fcc7065e53bec982651106bb991ba56c1a0, 1,334,514 B, equal to the PRE pin.
- **r2 reads:** review 219-r1 in full; appH L2717, L2719, L2721 and L2922 in full (to anchor E4a, E4b and E7); the r1
  scripts and outputs.
- **r1 reads, still valid:** the r1 source reading covers the rest (appH L2690-2760, L2906-2958, L2202-2205; ch17
  L121/L664/L707; reviews 217-r1, 218-r1 and 218-r2; ledger ## 218). The appH sha1 is unchanged since r1.

## Research and reasoning

The r1 reasoning for E1, E2, E3, E5 and E6 is unchanged; see proposal-r1.md, "Research and reasoning". Review 219-r1
re-derived it, including the E5 tier question.

**E4a.** This is the r1 E4 tier change alone. It is the same tier error in "Let" form, and L2907 cites it as the source
of the \(P\) definition.

**E4b (transfer).** The sentence is the last clause of integrated L2931 applied to the L2717 setting: "along directions
invariant under the rotations about \(\Sigma\) the two definitions give the same first-order replica data". The
hypotheses hold in that setting:
- \(n_D=0\);
- constant \(\bar\Theta\) lies in the radial block class;
- \(\varpi\) is rotation-invariant;
- the vector index is glued without rotation;
- the fixed-state replica is among the recorded ones.

Under those hypotheses, the item-216 identity (L2909-2911) with \(P_\ast\) in place of \(P\) gives
\(c_{+-}=c_{--}=0\) for both pairings. Then \(\ell_n[\text{doubled}]=\ell_n[c]\) at every \(n\) and every proper-time
limit. Review 219-r1 re-derived this independently. r2 changes only where the sentence sits, so that it follows the
data it compares.

**E7.** "here" scopes the L2922 sentence to the item-216 paragraph. The examination it disclaims is carried out two
paragraphs later (L2931, L2939: failure with \(P\) at zeroth order; \(P_\ast\) acts with the recorded gluings).

**Literature:** none needed. No citations are added.

## Claim classification

| Claim | Class |
|---|---|
| E1/E2/E4a/E6: P-doubled integral is the object *taken* as the RDM in those paragraphs | definitional (re-tier of existing text) |
| E3: background integral differs from the P- and chart-doubled RDMs on sampled degree-3 directions | established (existing exact DtN computation, re-scoped) |
| E3: comparison for \(P_\ast\) | unresolved (not computed) |
| E4b: \(\rho_D\) with \(P_\ast\) has the same first-order replica data for rotation-invariant \(\varpi\) | established in integrated text (L2931 + 216 identity), transcribed |
| E5: \(P_\ast\)-doubled data = background data on the radial block class, whole content | established (integrated 217) |
| E5: P-doubled = background for the bosonic sectors only | established (integrated 216/217) |
| E7: invariance of Dirac replicas under P not examined in the 216 paragraph | scope statement (true; examined at L2931/L2939) |
| Which pairing gives the conjugate | conditional on (I) per item 218; otherwise unresolved |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex` only.
- PRE sha1 6d3f5fcc7065e53bec982651106bb991ba56c1a0 (1,334,514 B, 6,721 lines).
- POST sha1 c3c1be54ee170af1ac6170a4666a02143a440f48 (1,335,270 B, +756 B, 6,721 lines).
- Only lines 2701, 2708, 2715, 2717, 2721, 2748, 2907 and 2922 change.
- Every OLD string occurs exactly once in PRE, and every NEW string zero times in PRE (asserted).
- Everything outside the OLD spans is kept byte-for-byte.

### Edit table

| # | Line | Reason | dB |
|---|---|---|---|
| E1 | 2701 | tier, verbatim review-218 wording + forward ref | +135 |
| E2 | 2708 | tier "taken here to be" | +17 |
| E3 | 2715 | re-scope DtN conclusion to pairings computed; P_* not made | +179 |
| E4a | 2717 | tier "defined with" (no transfer sentence) | +8 |
| E4b | 2721 | P_* transfer from L2931, after the computation | +205 |
| E5 | 2748 | false for Dirac with P; P_* whole content, P bosonic only | +190 |
| E6 | 2907 | tier "taken here to be" | +17 |
| E7 | 2922 | "not examined here" | +5 |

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
**E4a OLD**
```latex
\(H_-\), with the reflection \(P\) of the preceding paragraph: the integral over \(H_-\) glued to its image under \(P\).
```
**E4a NEW**
```latex
\(H_-\), defined with the reflection \(P\) of the preceding paragraph: the integral over \(H_-\) glued to its image under \(P\).
```
**E4b OLD**
```latex
breaks these statements). Along these directions
```
**E4b NEW**
```latex
breaks these statements). Since \(\varpi\) is rotation-invariant, the same holds for \(\rho_D\) defined with \(P_\ast\), which has the same first-order replica data by the paragraph on Dirac fields and the reflection of the slice. Along these directions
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
**E7 OLD**
```latex
with the recorded gluings is not examined; for
```
**E7 NEW**
```latex
with the recorded gluings is not examined here; for
```

**References and labels.**
- No `\ref`, `\cite` or `\label` is added. The kit label guard ran on the eight full POST lines.
- "the paragraph on the conjugate of the half-space state" occurs in E1 and E3 and resolves to the L2943 heading.
- "the paragraph on Dirac fields and the reflection of the slice" occurs in E4b and E5 and resolves to the L2928
  heading.

**Other appH hits of the pattern, not edited:** as in r1 (L2701 second sentence, L2706, L2710, the L2715 computation,
the L2721 chart-alone sentence, the L2748 first sentence, L2854, L2909, L2926, L2956). Review 219-r1, Finding 4,
confirmed these are true as stated. L2922 has moved from this list into E7. **Stale passages elsewhere:** none.

## Verification scripts

All scripts are in `proposals/219-b-p-pairing-tier-correction/` and are run from the repo root. Outputs are saved as
`*_r2-output.txt`. TeX backslashes are built from `bytes([92])` (written `@`). No heredoc or non-raw escapes are used.

**Reproduction pack.**

1. `python proposals/219-b-p-pairing-tier-correction/edit219_r2.py`
   - Guard self-check: `CTRL-FIRED replace_once rejects non-unique anchor (count 70)`.
   - Edits: `EDIT E1..E7` each applied exactly once, at lines 2701/2708/2715/2717/2721/2748/2907/2922.
     - Byte deltas: +135/+17/+179/+8/+205/+190/+17/+5.
     - Backslash counts (old -> new): E1 4->4, E2 2->2, E3 0->5, E4a 8->8, E4b 0->9, E5 2->5, E6 3->3, E7 0->0.
     - Command deltas: E3 `\ast`+1; E4b `\varpi`,`\rho`,`\ast` +1 each; E5 `\ast`+1; all others {}. All of these are
       asserted.
     - Inline-math pairs: E3 0->2, E4a 4->4, E4b 0->3, E5 1->2.
   - Totals:
     - `total backslashes PRE 72558 POST 72575 (delta 17)`.
     - `CTRL-FIRED control-byte scan counts an injected 0x0C`.
     - `0 new control bytes in POST; CRLF count unchanged (6721); line count unchanged`.
   - Kit guards: `payload guards: CLEAN`, then 19 kit `CTRL-FIRED` lines.
     - `guarded lines (POST): [2701, 2708, 2715, 2717, 2721, 2748, 2907, 2922]` (asserted).
   - Pins:
     - `PRE  sha1 6d3f5fcc7065e53bec982651106bb991ba56c1a0 1334514 B`
     - `POST sha1 c3c1be54ee170af1ac6170a4666a02143a440f48 1335270 B (delta +756)`
   - Writes `appH-spliced-r2.tex` and `splice-r2.txt`.
2. `python proposals/219-b-p-pairing-tier-correction/test_pins_r2.py`
   - Live appH = PRE pin.
   - Inverse replacement E7..E1 (each new span once, old absent in POST) gives
     `reconstructed PRE sha1 6d3f5fcc... 1334514 B == PRE pin`.
   - `changed lines: [2701, 2708, 2715, 2717, 2721, 2748, 2907, 2922] ... lines 6721 delta B 756`.
   - `CTRL-FIRED corrupted POST fails the pin`.
   - E4 split check: the transfer sentence is on line 2721 after "breaks these statements). Since" and absent from line
     2717.
   - E7 check: line 2922 reads "not examined here; for".
   - Final line: `TEST PINS PASS`.
3. `python proposals/219-b-p-pairing-tier-correction/cert219_r2.py <scratch-dir-outside-repo>` (asserts that the
   scratch directory is outside the repository)
   - Build: `rc=[0, 0, 0, 0]`, 571 pages.
   - `undefined citations: 0, undefined references: 0, multiply defined: 0`.
   - `Overfull hbox: total 0, > 2.0pt 0, max 0.000pt`.
   - `git diff --check rc=0`, with the trailing-space control FIRED. `CERT PASS`.
   - New-wording probes: all 11 occur **exactly once** in the PDF text, including:
     - E4a: "defined with the reflection P of the preceding paragraph";
     - E4b: "which has the same first-order replica data by the paragraph on Dirac fields and the reflection of the
       slice. Along these directions";
     - E7: "with the recorded gluings is not examined here; for".
     - The exactly-once control (the common phrase "the reduced density matrix" counts 7 > 1) FIRED.
   - Old-wording probes: all 7 are absent (0), including:
     - "breaks these statements). Along these directions";
     - "with the recorded gluings is not examined; for";
     - the r1 placement "has the same first-order replica data, by the paragraph".
     - The absent-probe control (shared substring present, 1) FIRED.
   - Scratch trees removed. Final line: `CERT219 r2 PASS`.
   - Note on the E4b absent probe: the E4b new probe ending ". Along these directions" is found literally in the same
     PDF text. That shows the plain-text rendering of this passage is literal, so the absent probe is not vacuous.

**Right-margin scan:** 0 overfull boxes in the whole book with the spliced appH.

## Decisions Taken

- **Finding 1:** adopted the review's E4a/E4b split verbatim. Rejected alternative: placing the transfer after the
  displayed equation at L2719. That would precede the chart-alone and transition-matrix sentence and break the "The
  same holds ..." chain.
- **Finding 2:** adopted "here" (+5 B). Rejected alternative: a forward reference to the item-217 paragraph. It would
  be longer, and L2931 already states the result where it is derived.
- **All r1 decisions stand:** E5 states both pairings; E3 re-scopes plus a scope note; E6 has no transfer sentence;
  the wording is "taken here to be" / "defined with".

## Milestone assessment

M3 (PRIOR-CLAIM-ERROR) is resolved by this package once it is integrated. The flag clears for L2701, L2708, L2715,
L2717, L2748 and L2907, and for the stale L2922 scope sentence. Otherwise this is routine; there is no breakthrough.

## Status-label recommendation

- **Current critical-path set (ch17 + ledger):** A, B, C, D1, E, F, G-derived, N.
- **Affected:** B only, which stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change.

## Author decision needed

None.

## Remaining open step

Ranked open avenues, positive-aimed first, as in review 219-r1:
1. Recompute the L2704-2706 conditions and the L2715 DtN comparison with \(P_\ast\), using recorded inputs only.
2. Settle the OS (I) reading against the gauge-fixed Krein/BRST-majorant reading of the half-space state. This decides
   the pairing without (I).
3. Replica selection at (6,2). This is gated on Problem A.
4. \(P_\ast\) reflection positivity on radial backgrounds at first order in \(t\).
5. The locality assumption at L2922 and L2937.
6. Lemma O at finite N.

For Problem B itself: (I), fixed-volume stationarity of the tensor block, and ass:EE.

## Special instructions for the gatekeeper

- Run the 3(a)/3(c) split-pass full scan (passes A, B1, B2); the r1 verdict was provisional on it.
- Re-check:
  - that L2717 now leaves "Then ... these doubled data" attached to \(P\) only;
  - that E4b's "the same holds" refers to the displayed area response, as the preceding "The same holds" sentence
    does;
  - that the r2 POST differs from r1 POST only by E4a/E4b/E7.
- Must not be asserted: that \(P_\ast\) is derived to be the conjugation, or that the \(P_\ast\) DtN comparison was
  made.
- Re-pin PRE at integration time; every OLD string is asserted exactly once.
