PROVISIONAL VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
Round 2 applies F1–F8 and O1 word for word, and every check passes: the regeneration, the POSTs and the certificate. One payload sentence still needs a minor fix (N1). It calls the entropy coefficient Δ "the gap", but nine lines earlier the payload itself, and the manuscript, define the gap as −Δ. Because of that I cannot give a bare ACCEPT. This verdict is provisional until the 3(a) full-scan passes attest.

## Source reading
- **Coverage:** digest + targeted reads. This is the mathematics/payload pass only. The literal full scan for ordinal 187 runs in separate passes, which attest against `scratch/gk273/manifest-sha1.txt`.
- **Pins re-hashed on the live tree** (plain SHA-1):
  - appH `79a3a97e6f377cb7890072627b5efd96d2cb9369`, 1,529,941 B.
  - bib `f41cd0c0461d0c7574b3d0dd38da216a6cd87629`, 44,866 B.
  - Both are unchanged since r1.
- **Read in full:**
  - review-r1.md and proposal-r2.md.
  - `diff payload_src_r1.tex payload_src_r2.tex`.
  - payload_src_r2.tex (all 87 lines).
  - The joins in appH-spliced-r2.tex, L3764–3768 and L3853–3857.
  - appH L4251 and L4381, re-read for the sign of the gap.
  - Everything else is as read in r1.
- **Unreadable files:** none.

## Claim under review
- The claim is unchanged from r1:
  - (I1) and (I2) hold exactly and off shell.
  - The induced density takes the c_T/b/V·J form.
  - Δ = n_D − 4.
  - The defect split.
  - "Cancels iff c_T = 0".
  - The compensator can be rewritten as an entropy term plus a ξ-term.
- **Problem B** (appH L2203–2205): "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **ch17 L122–123:** "*CRITICAL PATH; OPEN.*" The two sources agree.
- **Critical-path set:** A, B, C, D1, E, F, G-derived, N.

## Checks performed
**F1–F8 verbatim.** I diffed the r1 and r2 sources myself. The only hunks are the nine F-pairs and the O1 re-wrap (old line 64 is now split after "therefore").

| Fix | What I checked against my r1 fence | Result |
|---|---|---|
| F7 | "40 first-jet directions and their 780" / "pair sums)" | line break as intended |
| F8 | "in the whole density" | exact |
| F4 | "…as" / "defined there." | exact |
| F6 | `\(-n_D\)`, "the excess of the antiperiodic Dirac gluing in \(c_A\)" | exact |
| F3 | inserted on its own line after "alone."; continues "…not derived here. With" | reads correctly, "With" still joins to the display |
| F2 | "of the induced" / "density in the presentation above, whose…" | exact |
| F1 | "…\|_V\); a further area" / "term cancels this remainder only by making the total area coefficient zero." | exact |
| F5 | both halves | join reads "…the sum of an entropy term … and, for c_T≠0, with the stress taken from the induced action, a term of the form…" |

- In F5b, the generator read `\neq` correctly and did not treat it as a line break.
- No words are joined, and the line breaks are sensible.
- The payload contains a literal `\(n_D>0\)`. There are 0 occurrences of `&gt;`, `&lt;` or `&amp;` in the source or the CRLF payload.
- The bib entry is byte-identical to r1.

**Generator.** The pinned inputs match:
- review-r1.md `179dd290…`
- make_payload_r2.py `8126d760…`
- payload_src_r2.tex `dd0cb9a7…`

I re-ran `make_payload_r2.py`:
- rc = 0, and the output is identical to the saved `make_payload_r2_out.txt`.
- It extracted 9 pairs (F7 F8 F4 F6 F3 F2 F1 F5 F5). The 9 NEW SHA-1 values match the diff table.
- Controls: 32 `CTRL-FIRED` lines (verbatim drift ×2, old-resolution, html-entity, `\rho`→CR, `\neq`→LF, backslash-survival, quote controls ×2, plus 23 kit controls) and 6 `BCTRL-FIRED` lines.
- The 8 r1-only phrases are absent.
- Payload and bib guards are CLEAN. The quote check reports 11/11.

**Kit selftest:** PASS, 23 controls.

**POSTs, recomputed independently** (`pre[:i] + INS + pre[i:]`):
- The anchor `\paragraph{The interface-deformed cone operator…}` occurs once, preceded by a CRLF blank line.
- appH INS `7fd50a809865987f5e1f51e43c23db93cea8beee`, 7,995 B, CRLF 88. It has no lone LF or CR, no non-ASCII bytes, no tabs and no trailing spaces, and it ends with a CRLF blank line.
- appH POST `e835a0e380c3bd32bc587565329d56d622b1cbd3`, 1,537,936 B, equal to appH-spliced-r2.tex.
- bib POST is `bib + CRLF + entry` = `2773ecfe179dcf7de3884ed17a9f6cba53962bec`, 45,195 B. The key is absent from the PRE bib.
- All values match the dispatch.

**Certificate** (my own run, out of repo; `scratch/gk273/cert_gk_r2.txt`): CERT PASS.
- rc = [0,0,0,0], 629 pages.
- 0 undefined, 0 multiply defined, 0 bibtex warnings.
- Overfull: 0 in total, maximum 0.000pt. The source lines of 131–175 characters reflow cleanly.
- All four probes hit, and the diff-check control fired.

**Mathematics of the changed sentences, re-derived:**
- F6: Δ = −4κ_X − n_D = −4 + 2n_D − n_D = n_D − 4. ✓
- F1: (c_T + k)·δA|_V = 0 iff k = −c_T on the item-265 directions, where δA|_V ≠ 0. ✓
- F7: 40 + 40·39/2 = 820. ✓
- F5: −c_A = (Δ + t) − (c_T + t), and t = 0 is singled out by the induced-action stress. ✓

**Record corrections, all verified in proposal-r2:**
- The §5 sentence is restated and the r1 Result bullet is withdrawn.
- C6 is softened to an equality with the off-shell-fit value.
- The Dirac-extension dependency is added to C10, C11 and C13.
- The ranked avenues are adopted.
- R-e (the L4400 pointwise wording) is routed separately and kept out of the payload. I agree: it is a wording audit of merged text on a separate claim. It is not a PRIOR-CLAIM-ERROR, because the pointwise reading is true.

## Findings
**N1 — minor.**
- **Location:** payload source line 73, "an entropy term of area coefficient \(\Delta\), the gap of the normalisation paragraph,".
- **Finding:** The apposition says Δ is the gap. The gap of the normalisation paragraph is 1/G_A − 1/G_T = 2Λ²/π > 0 at n_D = 0 (L4251), that is, c_A − c_T = 4 − n_D (L4381). Line 64 of the same payload says "−Δ = 4 − n_D is the gap". At n_D = 0, Δ = −4, so the two sentences contradict each other in sign.
- **Reason:** This sentence was already in r1 and I missed it there. F5 edited this sentence, so it is in scope now.
- **Required action:** Apply the snippet below. Expected r3 values (computed by me):

| Item | SHA-1 | Size |
|---|---|---|
| INS | `d4e532f2cf8b2e4c7b79c34e1be4b84ce286f646` | 8,001 B |
| appH POST | `b8034580b48f43afe5fdee035b73a266c43ad83a` | 1,537,942 B |
| bib POST | `2773ecfe…` | unchanged |

  The certificate must be re-run.

All r1 findings are closed: F1, F2 and F3 (major) and F4–F8 (minor), plus O1.

## Scope of what is established
This is unchanged from my r1 review:
- **DERIVED:** (I1) and (I2), exact, for every closed nondegenerate ω, in the Poisson limit.
- **PROGRAMME-CONDITIONAL:** the density form, the uniqueness of c_T, Δ = n_D − 4, the split, "cancels iff c_T = 0", and the (a)+(b) rewriting. These rest on the recorded one-loop Λ² density, the fixed-state replica, the item-265/266 class and the local expansion. For n_D > 0, including (6,2), they also rest on the Dirac extension, which is not derived and which the payload now states.
- **Not supplied:** neither the entropy term nor the ξ-term is supplied.
- **Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.** No label change. Milestone: none.

**Ranked avenues** (as in r1, adopted by the researcher):
1. Dirac extension of the item-257 bounded-region local expansion.
2. The (6,2) entropy term of coefficient −1 after the Gauss edge.
3. H4 Iyer–Wald identity of the (I2) density.
4. Replica selection.
5. Orientation-dependent or non-pointwise densities.
6. Lorentzian sign.

## Recommended disposition
Revise in r3 with N1 only. Then regenerate, check that the hashes match the table above, and re-run the certificate. No other changes are needed. There are no integrator instructions, because the verdict is not ACCEPT.

## Corrected snippet
No new physics and no extra assumptions. Replace
`area coefficient \(\Delta\), the gap of the normalisation paragraph,`
with
```latex
area coefficient \(\Delta\), minus the gap of the normalisation paragraph,
```

Files:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\273-b-adler-zee-defect-split\proposal-r2.md
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\273-b-adler-zee-defect-split\payload_src_r2.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk273\gen_r2_out.txt
- C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk273\cert_gk_r2.txt
- C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk273\math-journal.md (appended)
