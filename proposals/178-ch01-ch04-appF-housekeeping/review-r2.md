VERDICT: ACCEPT | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: improving | OPEN: 0/0

## Verdict
Round 2 fixes both review-r1 findings and changes nothing else. I reproduced all three POST files byte for byte from the current PRE files, and the full-book certificate passes with 0 undefined references and no Overfull hbox. The package can be integrated as pinned.

## Source reading
- **Mode:** digest + targeted reads. I did not do a full scan in this round. The 5-item cadence (98 → 103) is not due at ordinal 102. Protocol 3(c) was handled in review-r1; r2 only changes wording inside spans that were already reviewed.
- **Digest:** `dirty-chapters` is expected, because integrations 175 and 177 are still uncommitted. I re-hashed the PRE files in the working tree, and all match the dispatch:
  - ch01: `d823e999…` / 16,920
  - ch04: `8c812aee…` / 19,570
  - appF: `1628b18a…` / 3,211
  - The certificate tree also matches the pack: appH `5ad72b56…`, bib `1acf6e41…`.
- **Read in full:**
  - `review-r1.md` and `proposal-r2.md`
  - all r1 and r2 block files
  - ch04 POST L262–284 and ch01 POST L300–315
  - ch11 L58–74 (§"Entropic piece", `eq:Tent-var` at L66)
- **Label definitions:** checked by grep for `thm:conservation` (ch11 L116) and `eq:conservation-preview` (ch01 L194).

## Claim under review
These are housekeeping and correction edits to merged prose. They are unchanged from r1 apart from two revised blocks:
- **ch04, PRE L269–274:** re-tiers the "computes pieces of 𝒢" claim. r2 uses the corrected snippet from review-r1.
- **ch01, PRE L307–310:** states the conditionality of `thm:conservation` explicitly (optional Finding 2).

No critical-path problem is targeted. The referenced problems keep their labels verbatim from the problem-ledger appendix:
- B: `Status: OPEN. Priority: CRITICAL PATH.`
- F: `Status: OPEN. Priority: CRITICAL PATH.`
- I: `Status: OPEN. Priority: OPTIONAL falsifiable phenomenological`

## Checks performed
1. **r1 → r2 diff.** I ran my own line diff of the r1 and r2 spliced files.
   - **ch04:** only POST L275–279 changed. `new_ch04_A_r2.tex` is byte-identical to the fenced "Corrected snippet" in review-r1 (my own extraction: True, 738 B / 738 B).
   - **ch01:** only POST L309–311 changed.
     - The parenthetical "(Theorem~\ref{thm:conservation})" is removed and the theorem is cited once, inline: "…whose conservation is established, under the hypotheses of Theorem~\ref{thm:conservation}, only jointly with the matter and tensor stresses, sources…".
     - This is accurate. It matches the theorem's "Separate conservation of any one summand is not implied", and it does not assert non-conservation.
     - It reads correctly. The commas set off the qualifier, and the relative clause still ends before "sources".
     - Nothing is cited twice.
   - **appF:** the r2 POST is byte-identical to the r1 POST.
2. **PRE → POST.** I diffed the live PRE files against the POST files myself.
   - Changed spans:
     - ch01: L268, L279–280, L308(→L308–311) and L330–332(→L333–337);
     - ch04: L270–274(→L270–280);
     - appF: L1 and L93–94(→L93–96).
   - These are exactly the seven stated r1 spans. Nothing else changed.
   - Byte hygiene in all three POST files: CRLF with bare LF 0, no BOM, non-ASCII 0, trailing whitespace 0. The final-newline form is the same as in PRE.
3. **Reproduction.** I ran the pack in an out-of-repo mirror:
   `C:\Users\redgi\AppData\Local\Temp\claude\e183f96696156b12\9cd9332b-cbe9-4fa7-8f0d-ee67449c893c\scratchpad\m178r2b`
   - The submitted r2 outputs were withheld from the mirror before the run.
   - `mkblocks_r2.py` and `make178_r2.py` both returned rc 0 with `MAKE178-R2 PASS`.
   - The run output is identical to `make178-r2.out` (line-ending-normalised comparison).
   - All 5 regenerated files are byte-identical to the submitted ones.
   - Guards: `payload guards: CLEAN` ×7, `DEAD` 0, `CTRL-FIRED verbatim`.
4. **References.** `eq:Tent-var` is defined once (ch11 L66, aux 11.3) and is used once, in the ch04 POST. In all three files, labels are unchanged (22 / 35 / 6), and the certificate shows 0 undefined references and 0 multiply defined labels.
5. **Kit and certificate.**
   - `payload_kit.py selftest`: `SELFTEST PASS (23 positive controls fired…)`.
   - Out-of-repo certificate run over the current tree with the three POST files. The cert reprinted the POST hashes and sizes, and they match the pins.
     - rc `[0,0,0,0]`
     - 0 undefined citations, 0 undefined references, 0 multiply defined
     - bibtex `Warning--` 0
     - Overfull hbox total 0 (> 2pt: 0)
     - 507 pages, 3,671,657 bytes
     - probes 3/1/1/1/1/1/1/1
     - `git diff --check` rc 0, and its control FIRED
     - `CERT PASS`, identical to `cert178-r2.out`
   - `git status` shows no change made by this review. The untracked `proposals/176-…/review-r1.md` belongs to another chain.
6. **Status and wording.** The status vocabulary counts are 0 in both PRE and POST for all three files, and no label changed. A grep for process language ("researcher", "as proposed", "reviewer", "gatekeeper") in the r2 blocks found nothing.

## Findings
None blocking or major.
- Finding 1 from review-r1 is resolved: the snippet was adopted verbatim.
- Finding 2 is resolved as described in check 1.
- Finding 3 (record only) is unchanged. The out-of-scope stale occurrences are listed correctly under "Remaining open step":
  - appE L16, appJ L118 and ch18 L6;
  - 15 further `Problem~\ref{sec:status-I}` sites.

## Scope of what is established
The following is established by textual comparison:
- `thm:Geff` supplies no physical value of \(\Geff\).
- ch11 defines \(\Tent_{\mu\nu}\) variationally (`eq:Tent-var`) and does not evaluate it.
- `thm:conservation` gives, under its hypotheses, only joint conservation of the total stress.
- ch16 carries the chain and the falsifiers, and ch17 carries the completion agenda.

The correction of "conserved extra tensor" and "divergenceless entanglement stress" fixes a merged misstatement of what a theorem gives, so it is M3 in kind and `PRIOR-CLAIM-ERROR` carries over. The correction is fully contained in this package, and no theorem, dependency or status depends on it. No label change is involved: B and F stay OPEN / CRITICAL PATH, and I stays OPEN / OPTIONAL. This is not a breakthrough.

## Recommended disposition
Integrate as pinned. The integrator should replace each file wholesale with its r2 spliced file after re-checking the PRE pins.

| file | PRE sha1 / bytes | POST sha1 / bytes | source |
|---|---|---|---|
| `chapters/ch01-geometrogenesis.tex` | `d823e999acd49774a63a10a13f3e9eec7de5baac` / 16,920 | `63b868f62589f9e3aa18c438d51494df3dc0074c` / 17,296 | `ch01-spliced-r2.tex` |
| `chapters/ch04-vierbein-emergence.tex` | `8c812aee6f8e70e9cdb58ece21240af65a2171e4` / 19,570 | `c17edefd44ad2e8b07d4ac2388d3401071231411` / 19,956 | `ch04-spliced-r2.tex` |
| `chapters/appF-field-equation.tex` | `1628b18ac23b1059d0539daef8734c987ef462aa` / 3,211 | `ccbc82a191eb9d8798be13390f9cb631c7e58624` / 3,333 | `appF-spliced-r2.tex` |

All source files are in `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\178-ch01-ch04-appF-housekeeping\`. M3 stops the loop for the author under `MILESTONE.md` after integration.

## Corrected snippet
None needed.
