VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
The r2 payload applies all three corrected snippets from r1 word for word. The two extra downstream edits (D1, D2) are correct and needed now that L is stated for the normalised combination, and they claim no more than that. Nothing else in the payload changed. The reproduction pack, my independent POST recomputation and the out-of-repo compile certificate all pass.

## Source reading
- **Mode:** digest plus targeted reads. No full scan was done.
- **3(a):** I relied on the orchestrator's cadence (full scans ran at 133 and 138; the next is due at 143).
- **3(c):** not triggered. The package inserts one conditional paragraph only. The locality assumption L is local to that paragraph, and no definition, core assumption, scope statement or status passage changes.
- **Live appH:** re-hashed before and after the cert at 6568bdcf5f51afcecc49497d348196b3a91af7e6, which equals PRE. HEAD is 8a505a4. The dirty `chapters/` tree comes from the accepted items 211-215.
- **appH passages read:**
  - Problem B ledger label (L2202-2205);
  - the item-215 paragraph, for the hypothesis order and its "cross terms at first order in \(1-n\)" setting;
  - the anchor at L2906.
- **Spelling check:** "R\'enyi" occurs 4 times in appH, once in appE and once in ch06. D2's spelling matches.
- **Other material read:** the full r2 payload, review-r1, payload_r1_r2.diff and the proposal-r2 sections on D1, D2, m4 and m5.

## Claim under review
The claim is the same as in r1, with these r2 changes:
- **L restated:** L now covers the unbounded small-s part of \(\ell_n[\epsilon c_{--}]-n\ell_1[\epsilon c_{--}]\). It allows \(s^{(d-2)/2}\) for \(d<2\) and \(\ln s\) for \(d=2\), each times a Σ-integral of monomials of total dimension d.
- **Restriction on rotation-invariant directions:** the headline is limited to \(n_D=0\), and to the bosonic part for \(n_D>0\).
- **DtN sentence:** narrowed to "from the constant block to radial block backgrounds".
- **D1 and D2:** the conclusion now speaks of the normalised combination and of first-order Rényi data.

**Target, Problem B (appH L2203-2205, verbatim):** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived." This package removes one hypothesis from a conditional sub-lemma (item 215), not the target itself.

## r1 findings re-verified
- **M1 and m2 (L restatement): resolved.** The snippet appears in SRC2 exactly once and word for word; I extracted it from review-r1 and counted it. Under the new L:
  - d = 0 (\(s^{-1}\sim\LUV^2\)) and d = 2 (ln s) are even, so I-parity kills them;
  - d = 1 (\(s^{-1/2}\sim\LUV\)) survives;
  - the bounded part, which contains the finite term, lies outside L.

  So "no logarithmic term" now comes from the parity count rather than holding by fiat, and it no longer conflicts with "the finite term is not constrained". The parity count is n-independent: \(C_n[Ic;I\,\mathrm{bg}]=-C_n[c;\mathrm{bg}]\) holds for each n, so the n = 1 subtraction keeps oddness.
- **M2 and m3 (bosonic restriction, replicas wording): resolved.** The snippet appears exactly once, word for word.
- **m1 (DtN sentence): resolved.** The snippet appears exactly once, word for word.
- **m4 (lattice L6 description): resolved, in the proposal only.**
  - The lattice section and the script table now call L6 a linearity consequence of the lemma, not a test of the I-parity rule.
  - The manuscript lattice sentence (payload line 19) does not mention L6 or the selection rule.
- **m5 (review-215 avenue label): recorded** in the proposal for the ledger ## 216 entry. No manuscript text is affected.

**D1 (correct, necessary, not overclaiming).** L no longer controls the unnormalised \(\ell_n[\epsilon c_{--}]\), which carries bulk and slice-jump terms. Keeping "The difference" as the subject would have stated more than the assumption supports. The new subject is exactly the quantity L covers.

The sentence before it ("This difference is odd under I") still refers to the unnormalised \(\ell_n\). That is correct, because the oddness holds exactly for each n and therefore for the combination.

**D2 (correct, necessary, not overclaiming).** \(\ell_n-n\ell_1\) fixes \((\ln Z_n-n\ln Z_1)/(1-n)\), so "Rényi data" is the honest object. The item-215 functionals are defined "at first order in \(1-n\)" within the same replica continuation item 215 already uses.

Note (no action required): reaching the \(n\to1\) functionals from integer-n vanishing relies on that standard replica continuation. This is not a new assumption and is inherited from item 215.

**Downstream consistency with the corrected L:**
- "no term of order \(\LUV^2\) and no logarithmic term": d = 0 and d = 2 are killed. Consistent.
- "Terms of odd dimension, among them one of order \(\LUV\), are allowed … and not computed": consistent. d = 1 is the only odd term below 2. Higher odd orders vanish as \(s\to0\) and are harmlessly "allowed".
- "the finite term is not constrained": the bounded part is outside L. Consistent.
- The Dirac exclusion is unchanged.

**Inverse replacement.** Applying the five r2→r1 inverse replacements to payload_src_r2.tex (each replacement text occurs exactly once in SRC2) reproduces payload_src_r1.tex exactly (`inverse equals r1: True`). A word-level diff shows only the M1/m2, M2/m3, m1, D1 and D2 changes.

## Checks performed
**Scripts re-run** (hashes match the pack: make d2242a08eb33, test_pins 520cfcdc9293, cert e3ed36b78098, edit 2b25d868a1d8):

| Check | Result |
|---|---|
| `payload_kit.py selftest` | `SELFTEST PASS (23 positive controls)` |
| `make216_r2.py` | rc 0; output byte-identical to the pack after EOL normalisation. Guards CLEAN: 26 content pins; 10 replaced-wording guards, each firing on the r1 payload; escape survival with controls (rho, bar, epsilon, to); overclaim and status tokens; anchor uniqueness, blank-line join and idempotence controls fire |
| `test_pins_r2.py` | `ALL PINS VERIFIED`; insert-only; closer 13 → 14; controls fire |
| `cert216_r2.py` | `CERT216-R2 PASS`: rc [0,0,0,0]; 0 undefined citations and references; 0 multiply defined; Overfull hbox total 0 (> 2pt: 0, max 0.000pt); 567 pp; 11 new probes each found once in the PDF; closer count 14 in the PDF and in source; negative probes (including the replaced r1 wording) 0; scratch removed |

The live appH hash was unchanged after the cert.

**Independent POST recomputation** (my own script; backslashes counted with bytes([92]), no heredoc in the payload path):
- PRE: 6568bdcf…, 1,309,428 B.
- SRC2: e59910bd7009e5ced350ccd4823b8d937bd5eb62, 8,463 B, LF-only.
- Backslashes: 417 → 440. 0 control bytes. 0 non-ASCII bytes.
- Anchor `\paragraph{Nearest published statements`: occurs once, at PRE L2906, preceded by a blank CRLF line.
- INS = CRLF(SRC) + CRLF: 2a294cc32417c9267b7f7350191302405494ed9a, 8,486 B, 22 CRLF.
- POST = PRE[:i] + INS + PRE[i:]: a3865d5627f1a11570622a5d6f652ca6f6ad0bd4, 1,317,914 B. This matches the pin.
- Closer "Problem~B remains open and PROGRAMME CONDITIONAL.": 13 → 14.
- Tokens: Status:, Priority:, Completion:, CRITICAL PATH, DERIVED, CLOSED, \label and \cite all occur 0 times.
- Refs: ass:dictionary, ass:emergent-op and ass:EE, all defined; the cert shows 0 undefined.

**Re-derivation.** The changed claims are the L form and the parity selection on the normalised combination, and I re-derived both above. The first-order identity, the witness and the averaging argument are unchanged from r1, where I re-derived them by hand. sym216 and lattice216 are unchanged (2d05dc24…, f2831f31…), and I re-ran both in r1.

**Not independently verified:**
- the analytic existence of the expansion in L (stated as an assumption);
- the Dirac sectors (excluded).

**Citations:** none added.

## Findings
None blocking, major or minor that requires action.

## Scope of what is established
**DERIVED within the stated class.** The class is: Poisson limit, Gaussian order, one loop, \(\alpha=1\), radial block backgrounds, first order in t, bosonic sectors, recorded doubled-data replicas, and P acting on the chart and the matrix index with the fibre identified. Within it:
- the background coefficient fields are invariant under P, \(R_\pi\) and rotations;
- the exact identity \(\ell_n[\text{doubled}]=\ell_n[c_{++}]+\ell_n[\epsilon c_{--}]\) holds, as does the mean-of-two-states identity;
- on \(c_{--}=0\) directions (all rotation-invariant directions, including P-breaking ones), the first item-215 hypothesis is derived at every cutoff order, at \(n_D=0\), and for the bosonic part at \(n_D>0\).

**Conditional:**
- On general directions, there are no \(\LUV^2\) or log Rényi differences. This needs L and the standard replica continuation to first order in \(1-n\).
- The item-215 log functionals are responses of \(\rho_D\). This still needs the second hypothesis, Assumption dictionary and Assumption emergent-op.

**Open:**
- the d = 1 (order \(\LUV\)) term and the finite part along (−,−) directions;
- Dirac sectors, including \((6,2)\);
- second order in t; non-radial backgrounds; the chart-only reflection; edge modes; Moyal corrections; the measure; the modular flow of \(\rho_D\);
- stationarity and Assumption EE.

The package is PROGRAMME-CONDITIONAL. Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change, no milestone, not a breakthrough.

## Open avenues (ranked)
1. **Dirac sectors at (6,2):** P/OS invariance of the fermion replicas under the recorded gluings, then a Clifford-graded I-count. This would remove the first item-215 hypothesis from \(-4\mathsf Y/24\pi\).
2. **Prove L** for \(\ell_n-n\ell_1\) with coefficients that jump across the slice, via a polyhomogeneous expansion on the blow-up of Σ. This would make the general-direction area/log statement unconditional in the bosonic sectors.
3. **Compute the d = 1 Σ-datum** of \(\rho_D\) along (−,−) directions.
4. **Widen the class** to backgrounds invariant only under P and \(R_\pi\).
5. **Second order in t** via the pairwise parity decomposition.
6. **Chart-only reflection** (likely a bounded no-go).

## Recommended disposition
Integrate as-is. The operation is insert-only, placing INS immediately before the unique two-line anchor "\paragraph{Nearest published statements …}" at PRE L2906 (payload at POST L2906-2927).

| Pin | sha1 | Size |
|---|---|---|
| PRE | 6568bdcf5f51afcecc49497d348196b3a91af7e6 | 1,309,428 B |
| SRC | e59910bd7009e5ced350ccd4823b8d937bd5eb62 | 8,463 B |
| INS | 2a294cc32417c9267b7f7350191302405494ed9a | 8,486 B, 22 CRLF including the trailing blank |
| POST | a3865d5627f1a11570622a5d6f652ca6f6ad0bd4 | 1,317,914 B |

Closer count 13 → 14. The integrator must re-hash PRE before splicing. The ledger ## 216 entry should carry the m5 note.

Relevant files:
- C:/Users/redgi/Projects/namcg-lab@gpu/proposals/216-b-connection-rdm-pbreaking/payload_src_r2.tex
- C:/Users/redgi/Projects/namcg-lab@gpu/proposals/216-b-connection-rdm-pbreaking/appH-spliced-r2.tex
- C:/Users/redgi/Projects/namcg-lab@gpu/chapters/appH-microscopic-proofs.tex

## Corrected snippet
None required.

END OF REVIEW 216-r2
