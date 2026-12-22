VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
F1–F5 from review-r1 are all closed, and closed verbatim: apart from the five snippets, the only change between the two rounds is where the source lines break. The new `Rivelles2003` entry passes citecheck (VERIFIED), Rivelles' own text supports the F3 clause, and every mechanical check reproduces both expected POSTs.

## Source reading
**Mode: digest + targeted reads.** This was not a full scan.

- **Not a fifth item.** Ordinal 171 does not trigger 3(a).
- **No milestone.** 3(b) does not apply.
- **Protocol 3(c) is not triggered.** The appH change is one conditional paragraph. It changes no definition, assumption, scope statement or status passage. The bib change only appends an entry.
- **Live files re-hashed, both unchanged since r1:**
  - appH: `880697581c5247a78c67c0dae838c3fc061cb2df`, 1,432,597 B. This includes the uncommitted, accepted integrations 252–255.
  - `bib/namcg.bib`: `998b517f4569af2a6923c067ed5ec48f603ab4f3`, 42,597 B.
- **Reads that stand from r1.** The r1 targeted reads stand. They cover the B ledger entry at L2196–2370, the DtN paragraph at L3565–3576, the L2448/L2515 one-loop paragraph, the assumptions, and ch17 L650–712.
- **Read in this round:**
  - `proposal-r2.md`, `review-r1.md` and `sme-consult-r1.md`.
  - The r1→r2 payload diff.
  - The tail of `bib/namcg.bib` and its `@article` conventions.
  - The Rivelles hep-th/0212262 PDF body, fetched again and run through pdftotext; pp. 5–6.
- No files were unreadable.

## Claim under review
The claim is unchanged from r1. All statements hold in the Poisson limit, at first order about the constant block, with G^{-1} = ΘΘ^T, on the Euclidean section.

- **Identity.** R^{(1)}_{μν} = ½∂∂τ − sym(ω̄∂J), and 𝔍_{(1)} is the linearised Yang–Mills equation.
- **Small balls.** δA|_V = −(2π/15)ℓ⁴R_Π − (π/105)ℓ⁶ΔR_Π + O(ℓ⁸).
  - On δρ = 0 this becomes (4π/15)ℓ⁴∂₁𝔍¹_{(1)}(p).
  - It vanishes over all planes and points if and only if 𝔍_{(1)} = 0, given decay.
- **Entropy reading.** This holds only under the premise P_A.

The target is Problem B. Its entry in the problem-ledger appendix (L2203–2205) reads verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." Its missing step is to derive δS_D = 0 from the dynamics for the allowed fixed-volume variations, and to establish the area contribution and its relation to the emergent metric. The critical-path set (A, B, C, D1, E, F, G-derived, N) is unchanged, and ch17 and the ledger agree.

## Checks performed
All of the following were checked directly.

**Snippets are verbatim and only whitespace moved.** My own script is `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk256r2\chk.py`.
- It applies the five review-r1 snippets to `payload_src_r1.tex`, normalising whitespace. Each old passage occurs exactly once. F3 goes after the "vanishes at infinity." sentence.
- The result equals `payload_src_r2.tex` exactly once whitespace is normalised, and the token sequences are identical. Each snippet occurs once in r2.
- `diff r1 r2` shows five hunks, F1–F5.
- Blank-line count: 5 in r1 and 5 in r2.
- No line break falls inside inline math. The longest body line is 117 B.
- The only non-snippet changes are spaces turned into newlines, so the declared deviation is confirmed.

**Result item 2 is corrected.** It now reads "nonzero at the sampled off-shell directions" and states explicitly that the claim is not universal. That is correct.

**Changed mathematics, re-derived by hand.**
- **F5.** With δρ = 0 we have τ = 0. The off-shell identity R_Π = □τ − θ₁²∂₂²τ − 2∂₁𝔍¹ then gives R_Π = −2∂₁s¹. So δA|_V = −(2π/15)ℓ⁴(−2∂₁s¹) = (4π/15)ℓ⁴∂₁s¹(p). This is correct, and the clause "in a Poisson limit not taken here" respects L2515.
- **F1.** The new wording is logically correct. The coefficient is pointwise, and it need not vanish only where the equation is violated near p.
- **F2 and F4.** Both match L3576 and the Δ = +∇² sign I verified in r1.

**Payload hygiene.**
- `payload_r2_crlf.tex` is identical to the LF source converted to CRLF: sha1 `84ed845d…`, 9,110 B, 101 CRLF, no bare LF.
- It is ASCII only, with 0 `\label`.
- It contains exactly one `\cite`, which is `\cite{Rivelles2003}`.
- It contains one "PROGRAMME" and 0 "Status:", and has a single closing status sentence. There is no closure claim and no label change.
- It ends with `CONDITIONAL.\r\n\r\n`, and the PRE context just before the anchor is `L.\r\n\r\n`, so the blank-line joins hold on both sides.

**Anchor and appH POST.**
- The anchor occurs exactly once in PRE.
- My own splice, pre[:i] + payload + pre[i:], gives POST `9cc220aa4c961c1c066ee8fdd0978850ecbeb43c`, 1,441,707 B. That is byte-equal to `appH-spliced-r2.tex` and equals the expected value.

**Bib entry and bib POST.**
- `bib_payload_r2.bib`: sha1 `dec755b26ebed004196d22130f75776744345dca`, 325 B, 11 CRLF, no bare LF, ends `}\r\n`.
- PRE has 1,415 lines, all CRLF, and ends `}\r\n` after `MorinelliNeeb2023Euler`. "Rivelles" occurs 0 times in PRE.
- PRE + `\r\n` + entry gives `79a2d7dcac7824fde02fadbddb06d0afc9c9e68c`, 42,924 B. That is byte-equal to `bib-spliced-r2.bib` and equals the expected value.
- POST has 134 keys, no duplicates, and `Rivelles2003` once.
- The field layout matches the existing `@article` entries (ArakiZsido2005, Longo2019Coherent): aligned `key     = {…}` fields, `archivePrefix = {arXiv}` last, and one blank line as separator.

**Scripts re-run.** Every run matched the recorded output.
- `payload_kit.py selftest`: SELFTEST PASS (23 positive controls).
- `gen_payload_256_r2.py`: rc 0. Its output is identical to `gen_output_r2.txt` after CR normalisation.
- `check_quoted_256_r2.py`: QUOTE-CHECK PASS (25 quotes, 6 controls).
- `verify256.py` A/B/C/D/E: PASS counts 29/14/6/6/43. Each output is identical to its recorded file.
- `python scripts/citecheck.py proposals/256-b-bounded-region-wedge/bib-spliced-r2.bib Rivelles2003`: `VERIFIED doi ok; arxiv ok`, rc 0.
- After all runs, the live files and the payload hashes are unchanged and `git status` is unchanged.

**Certificate**, built by me outside the repo with both spliced files.
- The hash lines show `9cc220aa…` (1,441,707 B) and `79a2d7dc…` (42,924 B).
- pdflatex, bibtex, pdflatex, pdflatex: rc [0, 0, 0, 0].
- 0 undefined citations, 0 undefined references, 0 multiply-defined, 0 bibtex warnings.
- Overfull boxes: 0 in total, 0 above 2 pt. 601 pages.
- Probes: "Small balls…" 1, "Rivelles" 1, the title 1.
- `git diff --check` is clean, and its control fired. CERT PASS.

**Literature (F3).** Rivelles hep-th/0212262v3, pp. 5–6, read again.
- He works with a flat background (η) at first order in θ. Eq. (17) gives the metric, eq. (19) R_{μν}, and eq. (20) R = ¼θ□F.
- The text that follows reads: "on-shell and in the absence of matter … the Ricci tensor and the scalar curvature both vanish but not the Riemann tensor so that the metric (17) is not that of a flat space-time".
- This supports the clause "To first order about flat space … a linearised Ricci tensor that vanishes on the Maxwell shell while the Riemann tensor does not, is in~\cite{Rivelles2003}".
- The rest of the clause ("anisotropic constant block … keeps the term in τ and the term in J off the shell") makes no claim of novelty. It agrees with the SME's "not found" finding.
- Crossref confirmed the journal metadata (Phys. Lett. B 558, 191–196, 2003) via citecheck.

## Findings
**F1–F5 (r1): all resolved.** Each was verified against the r2 payload as described above.

**F6:** recorded in r1; no action was needed.

**New findings:** none.

## Scope of what is established
This is unchanged from review-r1.

**Established identities** (Poisson limit, first order, constant block, Euclidean section):
- 𝔍_{(1)} equals the linearised Yang–Mills equation.
- The formula for Ric^{(1)}, and R^{(1)} = □τ.
- The formula for R_Π.
- The ball expansion through ℓ⁶, the same for chart and geodesic balls.
- On δρ = 0, (4π/15)ℓ⁴∂₁𝔍¹. This is zero where the equation holds near p and need not vanish elsewhere. The equivalence holds over all planes and points, given decay.
- The sourced form (4π/15)ℓ⁴∂₁s¹.
- The constant block solves the tree-level equation only if C_antisym = 0.

**Attribution.** The flat-background, first-order version is Rivelles (2003).

**Conditional (PROGRAMME-CONDITIONAL):** the entropy reading. It depends on P_A, `ass:dictionary`, `ass:emergent-op` and `ass:lorentzian`.

**Still open:**
- P_A and its coefficient (gated on F).
- The state term, the log and finite terms, and the one-loop balance. That balance needs a Poisson-limit form of the finite-N equation at L2448.
- The τ sector.
- Nonconstant backgrounds, second order and Moyal corrections.
- `ass:EE`.

Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change is proposed.

**Open relaxations, ranked as in r1:**
1. Locality of P_A for the ρ-weighted operators, including the cut or edge sector (H7).
2. A covariant version of (I2) about nonconstant tree-level solutions (H3).
3. The state term and the one-loop balance (H6).
4. The τ sector (H8; touches C).
5. Second order, and the Lorentzian reading without `ass:lorentzian` (gated on E).

## Recommended disposition
Integrate as-is. The integrator makes two edits.

1. **Pre-check.** Confirm the live files:
   - `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex`: sha1 `880697581c5247a78c67c0dae838c3fc061cb2df`, 1,432,597 B.
   - `C:\Users\redgi\Projects\namcg-lab@gpu\bib\namcg.bib`: sha1 `998b517f4569af2a6923c067ed5ec48f603ab4f3`, 42,597 B.
2. **appH edit.** Insert the exact bytes of `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\256-b-bounded-region-wedge\payload_r2_crlf.tex` immediately before the unique line `\paragraph{The interface-deformed cone operator (model classification; not closure).}`, which is PRE L2705.
   - Payload: sha1 `84ed845dd5a2cbe615b9640f237eddc69e9bc080`, 9,110 B, 101 CRLF.
   - Expected POST: `9cc220aa4c961c1c066ee8fdd0978850ecbeb43c`, 1,441,707 B, byte-equal to `appH-spliced-r2.tex`.
3. **bib edit.** At the end of the file, after the closing `}\r\n` of `MorinelliNeeb2023Euler`, append `\r\n` followed by the exact bytes of `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\256-b-bounded-region-wedge\bib_payload_r2.bib`.
   - Payload: sha1 `dec755b26ebed004196d22130f75776744345dca`, 325 B.
   - Expected POST: `79a2d7dcac7824fde02fadbddb06d0afc9c9e68c`, 42,924 B, byte-equal to `bib-spliced-r2.bib`.
4. **Build.** Run `python scripts/build_check.py`.

## Corrected snippet
None needed.

My check script: `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk256r2\chk.py`
