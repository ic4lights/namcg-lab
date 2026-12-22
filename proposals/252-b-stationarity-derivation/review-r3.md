VERDICT: ACCEPT | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: improving | OPEN: 0/0

## Verdict
Round 3 adds only the required N1 qualifier, using my review-r2 snippet byte for byte. E1 and E2 are unchanged from r2. POST, my own independent rebuild and the out-of-repo certificate all agree. No required revision remains.

## Source reading
**Digest + targeted reads.**
- **Digest:** `python scripts/make_digest.py --check` prints DIGEST CURRENT.
- **Live appH:** it re-hashes to `fc20cb3a9474460171788328fc63ee75102df0d5` / 1,403,744 B, which equals PRE.
- **Full-scan obligation:** the 3(b)+3(a) obligation for this M3 verdict was discharged by the certified 4-pass coverage at `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk252\scan-attestation-{1..4}-of-4.md`. That coverage is still valid because PRE is unchanged. I did not repeat the full scan this round.
- **Working tree:** `git status` shows only the pre-existing entries plus this proposal folder. There is no diff in `chapters/` or `bib/`.
- **Targeted reads, all in POST (`appH-spliced-r3.tex`):**
  - L2252–2262, the N1 site in context;
  - L2357–2373, the N2 passage and the E1 join;
  - L3161–3167, E2 in its paragraph;
  - the "returns the formula of that paragraph" sentence at L3178 (D10).
- No file was unreadable.

## Claim under review
- **Problem B (`sec:status-B`), verbatim and unchanged in POST:** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **Original target:** δS_D = 0 on the fixed-volume tensor-block class, derived from the matrix dynamics.
- **This package:** C1–C7 of r2, unchanged:
  - the mis-normalisation correction (M3);
  - the normalised response Tr(G₁BG₁P);
  - the corrected all-B criteria;
  - the shape fork, resolved negatively;
  - the variance identity and the conditional non-scalar-ness of H_D^(0).
- **New in r3:** the in-place N1 qualifier at L2255. The package does not claim δS_D = 0.

## Checks performed
**Reproduction pack (run directly):**
- `payload_kit.py selftest`: SELFTEST PASS, 23 controls fired.
- `gen_payload_252_r3.py`: rc 0. Its stdout is byte-identical to `gen_output_r3.txt` (70 CTRL lines). It reports:
  - N1 count 1 in PRE and in post-E1/E2;
  - the duplicate/absent mutation control, the backslash-survival control and the qualifier/"below" control all FIRED;
  - all 6 edit orders commute;
  - POST3 `0dc6d437…` / 1,410,190 B.
- `git status` was unchanged after the run.

**Item (1), E1/E2 byte identity (my own script, `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk252r3.py`):**
- INS is `bfe536d2c45b7df3f1730f864162690f22a21664` / 5,883 B. It equals the CRLF conversion of `payload_src_r2.tex` (aaa025cf…).
- OLD is 255 B, NEW is 641 B; the source files are unchanged since r2.
- I rebuilt post-E1/E2 myself: PRE, splice before the anchor, then a single replace. It equals r2 POST `b8cb58d9…` / 1,410,013 B byte for byte. So E1 and E2 are identical to what I reviewed in r2.

**Item (2), N1:**
- **Old bytes:** I typed the old string myself as `Schwinger--Dyson insertion, pairing the response\r\n` (50 B). It occurs once in PRE and once in post-E1/E2.
- **New bytes:** I typed my r2 snippet myself (227 B, 3 CRLF lines). Its sha1 is `e2f782b4…`, and it equals the CRLF form of `replace_new_n1_r3.tex`.
- **Independent POST:** r2 POST with that one replace gives `0dc6d437120c7cfbb92c6105a7d52646d00b4443` / 1,410,190 B, equal to the pack. Applying N1 first and then E1/E2 gives the same bytes.
- **Line endings:** 0 bare LF and 0 bare CR.
- **Pointers:** both "below" pointers point forward. The normalisation paragraph title is at POST L2372 and the SD paragraph title ("Schwinger--Dyson insertion, measure Jacobians …") at POST L3154, both after N1 at L2255–2257.
- **Reading L2254–2262 in context:** "In the Gaussian conical-contact class of the paragraph on the Schwinger--Dyson insertion below, as written there and therefore not normalised as a replica of Tr ρ_D^n (see the paragraph on the normalisation of the conical-contact class below), pairing the response ∂_εS_D = Tr(G₁BG₁P) − ½Tr(G₁B) with a traceless symmetric B gives Tr(BY)/2 …"
  - The sentence is grammatical.
  - The response is now qualified, where it is stated, as that of the class as written.
  - The Y criterion that follows inherits the qualifier. This resolves N1.
- **Hygiene:** "not normalised as a replica" occurs at three lines (2255 N1, 2399 E1, 3165 E2). There is no `\ref`, `\label` or `\cite` in N1.

**Item (3), certificate (my own run, out of repo):**
- rc [0,0,0,0]; 0 undefined citations or references; 0 multiply defined; bibtex warnings 0.
- Overfull hbox: 0 total, 0 above 2pt.
- 593 pages; probes 1/1/1/3/1.
- The trailing-space control FIRED; CERT PASS.
- My output matches `cert_252_r3_output.txt` line for line.

**Item (4), N2 and D10:**
- **N2:** L2355–2361 is now listed as "covered by E1". I confirmed that E1 starts at POST L2372, directly after the L2370 closer, and names "the criterion Y = λI and the family … recorded above". This resolves N2.
- **D10:** POST L3178 reads "c_n = −½Tr(G_nB) returns the formula of that paragraph". I re-derived it:
  - ∂_nA_n|₁ = −2P gives ∂_nG_n|₁ = 2G₁PG₁, so ∂_nc_n|₁ = −Tr(G₁PG₁B).
  - Then c₁ − ∂_nc_n = Tr(G₁BG₁P) − ½Tr(G₁B), which is the class-as-written display.
  - So the sentence is correct as stated, and "that paragraph" (the SD paragraph) now carries the E2 correction at L3165.
  - Declining the optional parenthetical is acceptable.
  - One small inaccuracy in the rationale: D10 reason 1 says L3100 sits in the same `\paragraph` as E2. It actually sits in the following measure-Jacobian paragraph (POST L3167). This affects only the rationale in the proposal file, not any manuscript text.

**Item (5), labels and closure:**
- Lines containing Status/Priority/Completion/CRITICAL PATH/DERIVED: 22 in PRE and 22 in POST, with an empty diff.
- E1 ends with the scoped closer "Problem~B remains open and PROGRAMME CONDITIONAL."
- N1 and E2 add no status sentence.
- No text asserts that δS_D = 0 is derived, that P is computed, or that a fixed-volume fluctuation-space class has been identified.

**Not verified:** as in r2, the modelling premise that the true matrix cover has the form 𝟙_n⊗A + g(n)P̃_n with ε-independent P̃_n. It is stated as a premise in the payload.

## Findings
- **r2 N1 (minor, required): resolved.** The snippet is applied verbatim, with CRLF, count 1, forward pointers and a certified margin.
- **r2 N2 (bookkeeping): resolved.**
- **r2 N3 (optional): not taken, as permitted.**
- **F5:** the ledger erratum to ## 246 and ## 247 is still pending. It is orchestrator bookkeeping on acceptance, not a manuscript finding.
- **New, minor, non-blocking, no action:** D10 reason 1 misplaces the L3178 sentence's paragraph, as noted above. The decision itself stands.
- There are no blocking or major findings.

## Scope of what is established
Unchanged from review-r2.

**Proved, exact within the stated class:**
- The merged fixed-space class equals the n-copy normalised replica plus ln Z₁. This is a PRIOR-CLAIM-ERROR in merged text, now corrected in place at L3165 (E2) and qualified at L2255 (N1).
- The normalised response is ∂_εS_D = Tr(G₁BG₁P). This holds under the term-by-term continuation proviso, with P independent of ε, at Gaussian order, first order in ε and finite N.
- The corrected all-B criteria are μA₁², μA₁ and 0.
- No nonzero branch-supported P satisfies them in the normalised class.
- In the class as written, a branch-supported family member exists iff the range of Π_c lies in one eigenspace of A₁. It exists for eigenvector supports and fails for site supports of the Jacobi chains.
- The variance identity holds.

**Conditional:**
- Non-scalar-ness of H_D^(0). It requires a faithful regulated density matrix carrying the flat-cone term and a product over sectors, or else the BW/Sewell premises of the Rényi-trace paragraph.

**Classification:**
- The package is PROGRAMME-CONDITIONAL.
- Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change.
- This is not a breakthrough.

**Bounded no-go class:** H1 (Gaussian contact), H2 (fixed geometry, ε-independent P), H3 (first order), H4 (all-B quantifier), H5 (finite N, A₁ invertible), H6 (branch support).

**Ranked open relaxations:**
1. Drop H4: derive Tr(B G₁PG₁) = 0 for on-shell fixed-volume deformations. In the Poisson limit this is G_A = G_T with m_T = 0, and it is ungated.
2. Drop H2: background-dependent tip data with δP cancelling, via the second field or the edge sector.
3. Drop H1: non-Gaussian Schwinger–Dyson contact terms at the tip.
4. Identify the fixed-volume class in fluctuation space.
5. Second order in ε, or non-invertible A₁.

## Recommended disposition
Integrate as-is at ordinal 167, with three edits to `chapters/appH-microscopic-proofs.tex`, applied to PRE sha1 `fc20cb3a9474460171788328fc63ee75102df0d5` / 1,403,744 B.

The cleanest route is to run `gen_payload_252_r3.py` and copy `appH-spliced-r3.tex`, after first re-hashing the live file and confirming it still equals PRE. The edits commute.

- **E1, insertion.** Insert `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\252-b-stationarity-derivation\payload_r2_crlf.tex` (sha1 `bfe536d2c45b7df3f1730f864162690f22a21664`, 5,883 B, 76 CRLF).
  - **Anchor:** the unique line `\paragraph{The interface-deformed cone operator (model classification; not closure).}` (PRE L2370), which is preceded by a CRLF blank line.
  - **Placement:** immediately before the anchor, so the blank line stays before the payload. In POST the payload is at L2372–2447.
- **E2, replace once.** Replace the 255 B of `replace_old_r2.tex` (CRLF), which begin `\(2\operatorname{Tr}(G_1BG_1P)=\operatorname{Tr}(G_1B)\). In this class` and end `Schwinger--Dyson identity.`, with the 641 B of `replace_new_r2.tex`.
  - The old bytes occur once, at PRE L3087. In POST the corrected line is L3165.
- **N1, replace once.** Replace `Schwinger--Dyson insertion, pairing the response` + CRLF (50 B, sha1 `294193bacce1f1a9c74cb32af8b8cd1f37535ce0`, count 1, at PRE L2255) with the three CRLF lines of `replace_new_n1_r3.tex` (227 B, sha1 `e2f782b422e0c5038768d4f4a9bfef508e421e44`). In POST these are L2255–2257.
- **Expected POST:** sha1 `0dc6d437120c7cfbb92c6105a7d52646d00b4443`, 1,410,190 B. Then run `python scripts/build_check.py`, which should show 0 undefined, 0 multiply defined and 0 Overfull above 2pt.
- **Orchestrator, on acceptance:**
  - append the F5 erratum to ledger blocks ## 246 and ## 247;
  - record M3 (PRIOR-CLAIM-ERROR, corrected in place).

## Corrected snippet
None needed.
