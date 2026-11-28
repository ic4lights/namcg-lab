ACCEPT | none | none
VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
The r2 payload correctly records a bounded, conditional result: the ghost block agrees with the supplied operator `M` at the level of the principal symbol, the Ricci re-entry is pinned under the eta-weighted summation convention, and there is a realisation gap within a stated hypothesis class. All four r1 findings (2 blocking, 2 major) are fixed and none is reopened. The reproduction pack, the splice and the compile certificate reproduce independently. No status, priority or completion label is touched, and Problem D stays OPEN.

## Source reading
Digest + targeted reads, plus the consumed protocol 3(a) full scan for ordinal 58 (`reports/full-scan-2026-11-27.md`, checklist `proposals/132-d-ghost-vector-block/out-gk132-scan-checklist.txt`).

Checked directly in this pass:
- **Tree state:** HEAD 29ff816, working tree clean.
- **PRE pin:** live `chapters/appH-microscopic-proofs.tex` sha1 is `b4be25b72ac05927b6df8bb1ae4feace2ff8d9b7`, which equals the pinned PRE.
- **Anchor:** `\section{Problem E: signature}` occurs exactly once, at L1744 (fixed-string count = 1). It closes the Problem D section (`\label{sec:status-D}` at L766), so the paragraph lands as the last paragraph of the Problem D ledger section.
- **Problem D ledger label (L769-772), quoted verbatim:** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. Reduced-scope result: D2, imposed local Lorentz symmetry, supports only a scope-limited Presentation-B model; D remains OPEN and the matrix-derived criterion is unmet."
- **Payload:** read in full.
- **Journals consumed:**
  - `out-gk132-r2-math-journal.txt`, which ends "R2-MATH-PASS: complete".
  - `out-gk132-repro-journal.txt`, which ends "GK132-REPRO-PASS: complete".

## Claim under review
**Claim.** On geometric frames (S², flat FLRW, Schwarzschild, Kasner), the module `A·D` with `D_a = e_a` (plus a `t_a` variant), `F = 0` and Levi-Civita curvature gives three results:
- **(i)** The ghost double bracket `Σ_a η^{aa}[D_a,[D_a,·]]` has the same principal symbol as `M`.
- **(ii)** The S-branch re-entry coefficient is `s_R·Ric_b^e`. The unweighted abstract-label trace is a separate diagnostic. It obeys `Σ_b R_{bxba} = Ric_{xa} + 2Σ_{η_bb=-1} R_{bxba}`.
- **(iii)** As a full operator the block is not `M` for any tested sign or frame. The obstruction is localised to the S-valued component of the ghost fluctuation and to the order-zero completion (`A_a`, `F ≠ 0`).

**Original target.** Problem D: the matrix-derived local Lorentz / connection content. This includes the matrix realisation of the supplied ghost operator `M` (supplied infrared input per `sec:status-F` / L1243-1245). Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.

## Checks performed
- **Pins (direct):** PRE sha1 and the anchor count, as above. Payload `payload-132-r2.tex` sha1 is `287bc478bb3ce796518c5c3669a334a15d6343e1`, 4251 bytes. Spliced file `appH-spliced-132-r2.tex` sha1 is `0e873a20772ebb26557995e7197096466e6d1934`, which equals POST.
- **Splice, repro and cert (consumed from the repro journal):**
  - The independent anchor-replace splice reproduces POST, with delta = 4251 = payload size and one blank line before the anchor.
  - Script A passes 7/7 and script B passes 20/20, both on fresh runs.
  - Off-default Schwarzschild `m=1` passes 20/20.
  - Two mutations each fail as expected, so the checks have teeth.
  - The out-of-repo cert gives control and splice pass2 rc=0, overfull>2pt=0, undef=0, mult=0, and pages 448 -> 450.
- **Label audit (direct):** I grepped the payload for status, priority, OPEN, DERIVED, CONDITIONAL and closure wording.
  - The only status-bearing text is the closing sentence: "Problem~D remains OPEN, CRITICAL PATH and PROGRAMME CONDITIONAL". This matches the L769-772 ledger label exactly, with no added qualifier and nothing dropped.
  - The heading says "(conditional; not closure)".
  - The negative is scoped as "decided against within this hypothesis class".
  - No other problem's label is mentioned.
- **Spot re-derivation (direct): the Clifford claim in (ii).** With `γ_a² = η_aa`, for `a ≠ b` we have `[γ_a,[γ_a,γ_b]] = 4η_aa γ_b`. The weighted sum is therefore `Σ_{a≠b} η^{aa}·4η_aa γ_b = 12γ_b` for every `b`. The unweighted sum gives 12 for `b = 0` and 4 for spatial `b`, so it is non-uniform. This matches the payload and the math journal's [12,4,4,4].
- **Emergence:** the frames serve only as consistency probes on a supplied background. Nothing makes the metric fundamental.

## Findings
**Prior findings (r1):**
- **F1 (blocking, sign of the trace identity):** FIXED. The displayed identity now carries +2. Script A's A2 checks it, and the −2 control is rejected (math journal F1 closeout; mutation 1 fails A2).
- **F2 (blocking, summation convention):** FIXED.
  - The payload pins standard Einstein summation, with the raised pair taken as the η-η raise of the lowered components.
  - It states (ii) as `s_R·Ric`: `+Ric` at the calibrated sign, and `s_R = −1` under the recorded identification at L1630.
  - It demotes the unweighted trace to an explicitly named diagnostic, and the "neither ±Ric" clause is removed.
  - The scan's convention sweep confirms that every live occurrence (L1628, L1630, L1654, L1742, L1966) reads as eta-weighted, so there is no collision.
  - The earlier PRIOR-CLAIM-ERROR candidate against L1630 is therefore not upheld.
- **F3 (major, typing of the zero-order content):** FIXED.
  - The FLRW coefficient `−6Ä/A − 3Ȧ²/A²` is re-pinned under the chosen convention. At `s_R = +1` the Ä part cancels and the Ȧ² part persists.
  - The zero-order content is now typed as "curvature/anholonomy and torsion-square content" instead of the blanket "torsion-square".
- **F4 (major, test scope and the `t_a` model):** FIXED, items α through ε.
  - The displayed identity is now tested at all (x,a).
  - B1 runs on all four frames.
  - B5 is widened to a 32-cell sweep over 8 assignments.
  - The `t_a` model is repaired so that `t_a` enters only the identity component, and the payload states this.
  - The script header is aligned with the pinned convention.

**New nits (r2 math pass) and their disposition:**
- **NIT-1 (proposal prose, not manuscript text):** the braced transcription of the KEEP-guards. **Optional.** It does not reach `chapters/`, and the generator guards the correct unbraced bytes with proven teeth.
- **NIT-2 (payload):** the identification `R_{ab}{}^{ae} = −Ric_b{}^e` is written in braced form. **Optional.** It renders identically to the live L1630 text and creates no contradiction.
- **NIT-3 (payload):** the typed-defect phrasing for the FLRW torsion-only probe. **Optional.** The aggregate sentence is true as written, and sharpening it is cosmetic.

None of the three NITs affects correctness, scope or rendering, so none is required for acceptance.

**INFO:** the "both pair orderings" test with swap=1 is degenerate, because the lowered Levi-Civita Riemann tensor is pair-symmetric. The claim is trivially true and the script records this. No action needed.

No new blocking, major or minor findings.

## Accepted text
The integrator applies exactly these bytes:
- **Payload:** `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\132-d-ghost-vector-block\payload-132-r2.tex`, sha1 `287bc478bb3ce796518c5c3669a334a15d6343e1`, 4251 bytes. It is CRLF throughout (10 CRLF, no lone LF), has no BOM, and ends CRLF CRLF.
- **Splice rule:** in `chapters/appH-microscopic-proofs.tex`, with PRE sha1 `b4be25b72ac05927b6df8bb1ae4feace2ff8d9b7` (886271 bytes), replace the unique occurrence of `\section{Problem E: signature}` with the payload bytes followed by that same anchor string.
- **Expected result:** POST sha1 `0e873a20772ebb26557995e7197096466e6d1934`, 890522 bytes, byte-identical to `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\132-d-ghost-vector-block\appH-spliced-132-r2.tex`.
- **Pre-splice checks:** re-verify the PRE hash and an anchor count of 1 immediately before splicing. If the PRE hash differs, stop and do not re-anchor without re-review.
- **Build:** run `python scripts/build_check.py`, which must report no undefined or multiply defined references and no Overfull \hbox above 2pt.

## Classification of claims
- **(i) Symbol agreement:** established by computation on the four tested frames. It is a consistency check of the supplied principal symbol, not new physics.
- **(ii) Re-entry coefficient `s_R·Ric` under the pinned convention, the unweighted-trace identity, and the Clifford weighted-uniformity statement:** established identities within the stated class and convention. The convention pin is a reading of the printed class relation, consistent with all live occurrences. It is not a change to a definition or a status.
- **(iii) The non-realisation of `M` by the bare ghost block:** a bounded negative result, valid only within the exact hypothesis class:
  - geometric backgrounds S², flat FLRW, Schwarzschild and Kasner;
  - `D_a = e_a`, optionally with `t_a`;
  - `F = 0`;
  - Levi-Civita curvature;
  - vector fluctuations in `A·D` only;
  - all tested sign assignments.

  It does not close the realisation question beyond this class.
- **Problem D:** still OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL. Nothing here derives the matrix realisation of the ghost operator.

**Open avenues the result leaves (the payload names the first two), ranked:**
1. **Most promising: adjoin the S-valued component of the ghost fluctuation.** The re-entry already cancels the endomorphism part of `M` at the calibrated sign, so the remaining defect sits in components this class omits.
2. **The order-zero completion** (`A_a`, `F ≠ 0`). It could absorb the zero-order curvature/anholonomy residue, such as the persistent `Ȧ²` term.
3. **A derived (not supplied) choice of `s_R`.** This would reconcile the calibrated sign with the identification sign at L1630.

Each avenue is a hypothesis relaxation, not a result.

## Scan statement
The ordinal-58 protocol 3(a) full scan (`reports/full-scan-2026-11-27.md`, with checklist) was performed over every current `chapters/**/*.tex` file. It found zero drift and no collision with item 132's insertion or its convention pin.

The tree is unchanged since that scan: HEAD 29ff816 is clean, and the live appH hash equals the PRE that the scan read. The scan therefore discharges the 3(a) duty for ordinal 58. The MAJOR-tier items it lists are pre-existing, belong to the author, and do not concern item 132. Once ordinal 58 is integrated, the counter resets, and the next mandatory full scan falls at ordinal 63.
