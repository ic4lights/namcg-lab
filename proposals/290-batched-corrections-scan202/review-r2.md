VERDICT: ACCEPT | MILESTONE: none | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: improving | OPEN: 0/0

## Verdict
All three r1 findings that needed work are fixed with the review's exact text, and nothing else in the payload changed. The PRE pins, my independent POST computation and the full-book certificate all match the pack, so the package is ready to integrate. PRIOR-CLAIM-ERROR still applies, for one reason only:
- **Why it applies:** merged manuscript text overstated a conditional result. That is `thm:Leff` plus its summaries in appJ and ch18, and K01–K04 correct it.
- **What does not count:** the withdrawn gk288 P6 was an error in the scan record, not in the manuscript. It is not part of this flag.

## Source reading
Digest + targeted reads. The full scan required by protocol 3(c) was done in r1 (`scratch/gk290/scan-attestation-{1..5}-of-5.md`).
- **Scan still valid:** I re-hashed all 30 entries of `scratch/gk290/manifest-sha1.txt` this round. All 30 match on SHA-1 and byte count, and the manifest covers all 30 current `chapters/*.tex` files, including ch18 (`6f32f4a3…`/4399). The scan therefore stands.
- **Working tree:** `git status` shows only the untracked proposal folder, and `git diff HEAD -- chapters bib` is empty.
- **Targeted reads, all in the spliced r2 files:**
  - appJ L45-70 and L118-132;
  - ch18 L15-32;
  - ch12 L200-230 (`thm:Leff` with K01);
  - appH L7084 (H07) and L2506-2512 (the L2510 routing site).
- **Ledger:** I read `reports/ledger.md` L9640-9670.

## Claim under review
The package makes 14 in-line corrections in 7 chapter files and appends 2 BibTeX entries. No label, status or scope line changes.
- **Problem G:** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." (unchanged).
- **ch17 L485 tag:** "CRITICAL PATH; mechanism CLOSED CONDITIONALLY, derivation OPEN" (unchanged; author item 1).
- **Critical-path set:** A, B, C, D1, E, F, G-derived and N. This agrees with CLAUDE.md, and nothing here changes it.

## Checks performed
1. **Payload diff, `items_src_r1.tex` → `items_src_r2.tex`** (both ASCII, LF):
   - H03 and H04 are deleted.
   - J01 becomes K02. Its OLD now spans appJ L51-55, and its NEW is review-r1 K02 verbatim, including J01's L_IR clause.
   - K03 and K04 are added verbatim.
   - H07 is changed: OLD is extended to the review's full anchor, and NEW is the review's text verbatim.
   - No other line differs. The generator's review-verbatim guard (review pin `4f1432e5…`, which I confirmed with sha1sum) is CLEAN, and its control FIRED.
2. **Proposal text:**
   - gk288 P6 is withdrawn, with the correct L3201/L2191/L2257 reasoning, and the "one notation" claim is struck.
   - L2510 is in the sweep routing list.
   - H06's reason now reads "dependency jargon, removable without loss".
   - "For the author" is copied verbatim.
3. **Findings 1-3 in context:**
   - **Finding 1 (H03/H04):** appH `\mathrm{ad}^x` occurrences are 4 in PRE and 4 in POST, so they are untouched. verify_290_r2 has no H03/H04 code; the only mention is a docstring note.
   - **Finding 2 (K02-K04):** all three read grammatically in place.
     - appJ item 5 runs through to "…is a choice / compatible with that mechanism, not a derived necessity."
     - appJ L118-124 reads as one coherent sentence ending "…required by Theorem~\ref{thm:Leff}. Every stronger…".
     - ch18's itemize reads "…conditional on the boundary-to-bulk conversion of Theorem~\ref{thm:Leff}, via the holographic boundary functional."
     - Once K01 is applied, saying that the theorem "requires" the conversion is accurate, because the theorem statement now carries the condition.
     - No "consistent regulation" or "can cancel the" remains in the spliced files.
   - **Finding 3 (H07):** it now has a subject and agrees with its title.
   - **Labels:** `ch:hbev` (ch12:2), `thm:Leff` (ch12:203) and `eq:Leff` (ch12:215) are each defined exactly once.
4. **Mechanics:**
   - `make_payload_r2.py`: rc=0, and its output is byte-identical to `make_payload_r2.out`. It reports 38 CTRL-FIRED, 0 DEAD and 14 items, and the regenerated spliced files hash identically.
   - `verify_290_r2.py`: ALL CHECKS PASS. H05: residual 0, root d⁴/(d⁴+4), and the tooth is True. W01: Hermitian True, and the tooth is False.
   - `payload_kit.py selftest`: SELFTEST PASS (23 controls).
   - **PRE pins:** all 8 live files match, including ch18 `6f32f4a39a3b130e6522d702e934e6427beedb15`/4399.
   - **Independent POSTs:** I wrote my own parser and CRLF exactly-once `replace` (scratchpad `post290.py`); for the bib I used PRE + CRLF + the insert normalised to CRLF. All 8 match the proposal's table. A no-separator bib variant gives `3f13026a…`/46311, so it is excluded. Every output is CRLF-only.
   - **Full-book certificate** (run outside the repository):
     - CERT PASS, rc=[0,0,0,0], with 0 undefined citations or references and 0 multiply-defined labels;
     - 0 Overfull boxes, max 0.000pt; 660 pages, 4627134 bytes;
     - probes 1/1/3/1/3/1/2, and the diff-check control FIRED;
     - identical to `cert-r2.log`.

## Findings
**r1 findings, re-checked:**
- Finding 1 (Major): resolved.
- Finding 2 (Major): resolved.
- Finding 3 (Minor): resolved.
- Finding 4 (Minor): resolved, since the reason is restated.
- Finding 6 (Minor): resolved, since L2510 is now routed.
- Findings 5, 7 and 8 needed no action, or are queued for later. They are recorded correctly.

**New this round:**
- **Minor, informational, non-blocking.** `reports/ledger.md` already has a header "## 204 - A.map.rank4-affinity-lemma" at L5698, dated 2026-12-13. This repeats an older pattern: headers 195-203 are each duplicated in the same way. Ordinal 204 follows the current run sequence correctly (## 203 at L9655). Add the duplication to the author's existing ledger-header-order item.

## Scope of what is established
- **DERIVED from the manuscript's own text or equations, or from verified literature:** K01-K04, W01, T01, T02, E01, H01, H02, H05, H06, H07 and H08.
- **Effect of K01-K04:** they make the boundary-to-bulk conversion of mass dimension one an explicit condition of `thm:Leff` and of all three summaries. This exposes the gap; it does not narrow it.
- **Problem G:** remains OPEN and PROGRAMME CONDITIONAL. No problem advances and no label changes. This is a correction package, not a no-go, so there is no avenue list.

## Recommended disposition
Integrate as-is.

**Integrator instructions.** Run alone. Check each PRE immediately before writing, then copy the spliced file byte-for-byte; or re-run `make_payload_r2.py` and copy its outputs. Verify each POST after writing. All `.tex` files are CRLF.

| Live file | Source file in `proposals/290-batched-corrections-scan202/` | PRE sha1 / bytes | POST sha1 / bytes |
|---|---|---|---|
| chapters/appH-microscopic-proofs.tex | appH-microscopic-proofs-spliced-r2.tex | d3ac8458dd9bfa8831491e608778c5d07e89b030 / 1631873 | 087d64171191576c2d64d48c9d5598f74f38a753 / 1632156 |
| chapters/ch12-hbev.tex | ch12-hbev-spliced-r2.tex | 96572a2dcde0bdb5ffa70509feef5231c0c609b0 / 16688 | 584f76e90ce57e6a514460d003d7ca33e0983dd3 / 16830 |
| chapters/ch02-preliminaries.tex | ch02-preliminaries-spliced-r2.tex | 5656eaea0e323dbba378b1122c1d11d0772a66ad / 23781 | 57a64d7e105cf50ea91aa762fb194bd0847c0b22 / 23776 |
| chapters/ch09-ultraviolet.tex | ch09-ultraviolet-spliced-r2.tex | 8a7de91b75c789be23fa38c35dbb29185ccf6216 / 16637 | f0cfc2f145399c4f3875a4d8f5a0e4469c66816e / 16609 |
| chapters/appE-rar-bridge.tex | appE-rar-bridge-spliced-r2.tex | 27fc388e6a124af2c46dcb9dff20585b19e73397 / 14068 | ceee49ea54a5cc038d3536a2a2865b48d99062c3 / 14068 |
| chapters/appJ-summary.tex | appJ-summary-spliced-r2.tex | 505a34f09c658e52121a2ec4636f471db4cef34f / 5814 | aca0b8ea434ca642a96973eba42d13e0d9c8baf2 / 6094 |
| chapters/ch18-epilogue.tex | ch18-epilogue-spliced-r2.tex | 6f32f4a39a3b130e6522d702e934e6427beedb15 / 4399 | 989de164f20b5fba5d19cb40c75893e443a29a2a / 4472 |
| bib/namcg.bib | namcg-spliced-r2.bib | 9990907df1522911e2f183348a5952bd762ed188 / 45613 | 44e884dbf55a1a2322a301abf0f654522bcb2c05 / 46313 |

- **PRE mismatch:** stop if any PRE does not match. Another integration has landed, so regenerate and re-review.
- **Order:** apply all 8 files, then run `python scripts/build_check.py` and expect PASS with 660 pages. Then refresh the digest.
- **K04:** if the author overrules it, do not copy the ch18 file. Set `N_ITEMS = 13`, delete the K04 block and regenerate. The other 7 POSTs are unaffected.

**Ledger wording (ordinal 204):**
```
## 204 - 290-batched-corrections-scan202 (researcher; r2 ACCEPT)
Date 2026-12-26. Correction batch; no problem targeted; no label changed (Problem G OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL, unchanged). Rounds 2 (r1 AWRR: H03/H04 dropped, gk288 P6 withdrawn as a false positive in the scan record; K02-K04 added; H07 grammar). MILESTONE none. FLAGS PRIOR-CLAIM-ERROR (merged thm:Leff and its appJ/ch18 summaries stated the L_UV^2 non-scaling / vacuum-energy regulation without the boundary-to-bulk conversion condition; corrected by K01-K04). 3(c) full scan done in r1 (manifest 30/30, re-hashed in r2).
14 items in 7 chapter files: K01 (ch12 thm:Leff conditioned on the boundary-to-bulk conversion), K02/K03 (appJ), K04 (ch18), W01 (ch02 Hermitian generators), T01/T02 (ch09), E01 (appE K_D->H_D), H01/H02 (cites Kontsevich2003formality, MorinelliNeebOlafsson2025Orthogonal), H05, H06, H07, H08 (appH); 2 bib entries appended.
Queued: appH L1333 a_k; stale 'preceding paragraph' pointers L7275/L7287/L7292; L4839 n=1 rewording; L8906 em dash; frontier note on Lorentzian boundedness of eq:Smatrix; Steinhaus-Weil SME. Routed to chapter-number sweep: appH L2476, L2510, L2583; ch17 L795-800.
Integrated uncommitted (author to commit); POSTs as in proposals/290-batched-corrections-scan202/review-r2.md; BUILD_CHECK <result> pages=<n>. Note: ordinal 204 also heads a 2026-12-13 entry at ledger L5698 (pre-existing duplicate numbering; author item).
```
Append only ASCII, CR-free lines, and make sure the block ends with `\n`.

## For the author
These items are status wording or author-only. Package 290 edits none of them.

1. **Problem G "CLOSED CONDITIONALLY".** Sources: gk288 B1, pass 4 B2, pass 5 F2.
   - The wording appears at ch17 L485 and at appH L8740-8742. appH L8734-8735 also says the boundary functional "regulates Λ_eff once an infrared entropy density is supplied".
   - After K01, `thm:Leff` carries a second, unnamed condition: the boundary-to-bulk conversion. This should enter the author's decision on that wording.
2. **ch17 L43-44.** "Replacement of a bulk quartic by an infrared boundary datum (Theorem~\ref{thm:Leff})" sits in the list of results obtained from named hypotheses. Its condition is not a named Assumption. The options are to name it as an assumption or to qualify the item. This is Chapter 17 text, so it is author-only.
3. **ch16 L59-64.** Item 11 is "Λ_eff is set by boundary entanglement after an ultraviolet subtraction", and L63-64 calls it a theorem "inside the list of assumptions". This is the same condition gap as item 2. It is a chain/scope statement.
4. **ch18 L23 ruling.** I judged it correctable prose (r1 Finding 2), not scope text. The author may overrule this; if so, drop K04.
5. **Earlier author items.** The proposal's author-only items 1-6 remain open:
   - closer consolidation;
   - status-wording drift (L893, the B closers, L5044, L5687, L7070 and L7289, the Problem E closers, and the missing "conditional; not closure" tags);
   - the appI uncited studies;
   - the ledger header order (## 209 before ## 200). Also, ledger headers 195-204 each appear twice; ## 204 is at L5698, dated 2026-12-13;
   - the Problem A title harmonisation between ch17 and appH.
6. **Chapter-number sweep sites in status passages.** The sweep will touch status passages at appH L2476 (A Missing step) and L2510 (B Missing step), and at ch17 L795-800 (appendix letters). The author should confirm before the sweep runs.

## Corrected snippet
None needed.

Paths:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\290-batched-corrections-scan202\proposal-r2.md
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\290-batched-corrections-scan202\items_src_r2.tex
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\290-batched-corrections-scan202\cert-r2.log
- C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\post290.py (independent POST check)
- C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\cert.out (re-run certificate)
