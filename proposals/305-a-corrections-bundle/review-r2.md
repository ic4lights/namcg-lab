VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
F1 is fixed and the optional F2 is applied accurately. A4 is now byte-equal to the corrected snippet from review-r1. A1, A2a, A2b and A3 are unchanged from r1, and C1 differs from r1 only by the F2 word. My independent splice reproduces both pins, and the certificate passes again.

## Source reading
**Carried-forward rule 3(c) full scan, digest plus targeted reads.**
- I re-hashed all 30 `chapters/**/*.tex` files against `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk305-manifest.txt`. All 30 match, with no differences, so the r1 scan still holds.
- Ordinal 218 is not a 5th-integration item.
- I re-read in full:
  - review-r1;
  - proposal-r2;
  - the item-216 paragraph opening at appH L3061–3066, which carries the hypothesis for F2;
  - the r2 POST of A's Missing step (L3148–3158);
  - the r2 POST of ch03 L150–182.
- No files were unreadable.

## Claim under review
The package makes corrections and adds pointers. It contains no new mathematics.
- **Target:** Problem A. Its Ledger label reads verbatim: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- **Critical-path set:** A, B, C, D1, E, F, G-derived and N, unchanged from r1. I found no discrepancy.

## Checks performed
1. **A4 against the snippet.** I parsed the r2 Replace/with blocks from the proposal markdown. The A4 NEW text equals the "Corrected snippet" in review-r1 byte for byte. The A4 OLD text is unchanged from r1. None of these strings appear in A4: "Phi-transform", "transformation law", "by hand", "Presentation~B", "Lambda". In context (POST L3150–3155) the sentence parses, and "that assumption" refers to `ass:dictionary`.
2. **F2.** C1 now says "constant non-degenerate background".
   - This is accurate. Item 216 assumes Θ̄ is "constant, real and non-degenerate" (appH L3062).
   - Non-degeneracy is needed for K = Θ̄ηΘ̄ to be congruent to η, with signature (1,3), so that "the cone of K" exists.
   - The sign chain is unchanged and still correct: S_φ = +(8π²g²)⁻¹∫ρK∂f∂f, which is a negative multiple of the positive-energy form −ρK∂f∂f.
   - Leaving out the zero transverse background is acceptable. That hypothesis can be recovered from the paragraph C1 cites, and it does not affect the claim C1 makes.
3. **Identity with r1, from my own diff.** I compared the r1 and r2 markdown blocks and ran `diff edits_src_r1.txt edits_src_r2.txt`.
   - There are exactly two hunks: the A4 clause removal and the F2 word.
   - C1(r1) with "constant background" replaced by "constant non-degenerate background" equals C1(r2). The phrase occurs exactly once.
   - A1, A2a, A2b and A3 were taken from the proposal-r1 markdown. Spliced together with r2's A4 and C1, they reproduce the shipped r2 file exactly.
4. **Kit and generator.**
   - `payload_kit.py selftest`: SELFTEST PASS, 23 controls fired.
   - `make_payload_r2.py`: rc 0. Its output is byte-identical to the shipped `make_payload_r2.out`. 135 CTRL-FIRED, 0 DEAD, ALL GUARDS PASS.
   - Chapter files were not touched, per `git status`.
5. **Independent splice.** I took the blocks from the markdown, dropped the fence's trailing LF and converted LF to CRLF. Each OLD occurs once in PRE, and each NEW occurs once in POST.
   - appH: `8cab784b…` / 1735660 → `29a4deabb3974a59be67bb13c6a679c756ceb59c` / 1737225.
   - ch03: `97f4fd9c…` / 38011 → `b6998ecd6eb7b822335dc03a2cbe758dcf1c4eeb` / 38966.
   - Both POST files are byte-equal to the shipped spliced files. Neither has a lone LF or a BOM.
6. **Certificate**, re-run out of repo in the scratchpad.
   - CERT PASS. rc = [0, 0, 0, 0].
   - 0 undefined citations or references, 0 multiply defined.
   - Overfull hbox: 0 total, 0 above 2pt.
   - 690 pages, 4813007 bytes.
   - All 6 probes were found once each.
   - The `git diff --check` control fired.
7. **Status lines.**
   - In appH, my pattern (Status:/Priority:/Completion:/CRITICAL PATH/PROGRAMME[ -]CONDITIONAL/DERIVED/OPEN.) gives 116 lines, identical before and after the splice.
   - ch03 has no matching lines before or after.
   - The generator's own status guard reports 113 lines identical.

## Findings
- **F1 (major):** resolved. A4 no longer names eq:Phi-transform or Λ, and route (a) is exactly as wide as `ass:dictionary`. No A→D1 dependency is added.
- **F2 (minor, optional):** applied, and accurate.
- **New findings:** none.

## Scope of what is established
- **Part 1.** Route (a) now spells out an obligation already contained in the existence clause of `ass:dictionary`: a Presentation-A carrier of Φ^I_A, with its left action. (Φ) itself is unresolved. The right factor Λ remains D1 content.
- **Part 2.** These are restatements of item 217:
  - the diamond branch is excluded for ad(−iK_0) at constant Θ. This is exact in that class.
  - step 1 holds for R_a with the wedge charge in Euclidean continuation. This is PROGRAMME-CONDITIONAL on OS reconstruction and the time-zero/wedge equality.
  - the geometric identification is conditional on `ass:emergent-op`.
- **Part 3.**
  - The weight e^{iS_matrix} is a convention, recorded as Section E uses it.
  - The conjugate orientation is an established tree-level, second-order identity on a constant non-degenerate background, in item 216's class.
  - "Does not supply the sign" is an established negative scope statement.
- **Nothing is DERIVED.** Problem A remains OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL. No label change.

## Recommended disposition
Integrate as-is.

**Integrator instructions**
1. **`chapters/appH-microscopic-proofs.tex`**
   - Re-hash the live PRE first; it must be `8cab784b302aa18d09cf4d3a52c5c3744088bac3` / 1735660.
   - Apply A4, A1, A2a, A2b and A3 exactly as in `proposals/305-a-corrections-bundle/edits_src_r2.txt` (CRLF), or copy `appH-microscopic-proofs-spliced-r2.tex`, but only if the PRE pin matches.
   - POST must be `29a4deabb3974a59be67bb13c6a679c756ceb59c` / 1737225.
2. **`chapters/ch03-matrix-action.tex`**
   - The live PRE must be `97f4fd9c3ea626606767870ccb8d7a672147d0ac` / 38011.
   - Apply C1.
   - POST must be `b6998ecd6eb7b822335dc03a2cbe758dcf1c4eeb` / 38966.
3. If either PRE differs, stop and re-anchor through the normal pipeline. Do not force the splice.
4. Run `python scripts/build_check.py`, then refresh the digest.
5. No ch17 edit is owed.

**Final ledger wording:** "218 (305 r2): corrections bundle. appH Problem A: A's Missing step, route (a), now names the Presentation-A carrier (the origin in the matrix model) of Phi^I_A with its left action in eq:Dmu-Phi (A-302-2); no transformation law or Lambda factor is added, which stays D1 content. Pointers from the free/Poisson lemma and General sector to the item-217 paragraph (diamond branch excluded for ad(-iK_0) at constant Theta; step 1 holds for R_a with the wedge charge in Euclidean continuation, with inputs; diamond antecedent fails in that class; half-space exception conditional on ass:emergent-op) (304 routing). ch03 at eq:Smatrix: weight e^{iS_matrix} at the printed sign, as Section E uses it; this weight is the complex conjugate of the e^{iS_L} orientation by direct computation on a constant non-degenerate background (item 216), with no literature attribution; does not supply the sign of ass:dictionary; 'IKKT / reduced-Yang--Mills kinetic term' replaced by 'IKKT-type commutator-squared term' (A-303-1). Gatekeeper r2 ACCEPT; carried-forward 3(c) scan (manifest unchanged); cert PASS, 0 overfull. No status change; Problem A OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL."

## Corrected snippet
None required.

Files:
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\305-a-corrections-bundle\proposal-r2.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\305-a-corrections-bundle\edits_src_r2.txt`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\305-a-corrections-bundle\appH-microscopic-proofs-spliced-r2.tex`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\305-a-corrections-bundle\ch03-matrix-action-spliced-r2.tex`
- `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk305-manifest.txt`
