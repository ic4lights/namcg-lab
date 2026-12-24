VERDICT: ACCEPT | MILESTONE: M3 | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
This round only packages what review-r2 already accepted. The ch07 edits E1–E8 are byte-identical to r2, and the ch06 edit E9 is byte-identical to the snippet in my review-r2. I recomputed both POSTs myself from the live PREs and they match the pinned values. The two-file certificate passes on re-run.

## Source reading
- **Method:** digest plus targeted reads. This round is not a new literal full scan.
- **Hash check against `scratch/gk267/manifest-sha1.txt`:**
  - The manifest has 31 SHA-1 entries (30 `chapters/**/*.tex` files and `bib/namcg.bib`) plus a size section. There are 30 live chapter files and none is missing from the manifest.
  - Exactly three files differ, all at their item-267 POSTs:
    - appB: 0ad481d1…/8887 B
    - ch06: 54ae3e86…/22842 B
    - ch07: 95524cc0…/20739 B
  - The bib file is unchanged.
- **Coverage carries over** from r1/r2: the literal full scan at 182 plus my full reads of ch06, ch07 and appB. No full-scan trigger applies: this is ordinal 183, not a 5th item; there is no milestone digest trigger beyond the M3 already assessed; and no definition, assumption or status passage changes.
- **Re-read this round:** ch06 L502–512 in the r3 POST, to check that E9 reads correctly in context.
- No file was unreadable.

## Claim under review
- **Claim.** Same as r2: correct ch07 eq:deltaA-G to +c/(16πG_eff); introduce the posit eq:Top-norm in place of the eq:T-def rule in thm:mT Hypothesis 6; make the Strategy paragraph, the Remark, Exercise 4 and the Remark tail conditional on that posit.
- **Added in r3:** the ch06 sec:ch6-bridge sentence is made conditional on the same posit (E9, which resolves F11).
- **Target.** This is an M3 correction of merged text, routed from review-267-r1 F3. It is not a ledger problem.
- **Context problem B** (appH, verbatim as quoted in review-r2): "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." This package leaves it unchanged.

## Checks performed
1. **Proposal text diff, r2 to r3** (`diff proposal-r2.md proposal-r3.md`). The only changes are:
   - the r3 header and packaging note;
   - the "Files edited (r3)" line and the r3 source-reading line;
   - the F10 entry annotation and the new F11 paragraph;
   - one new classification-table row for E9;
   - the File 2 block and the r2→r3 diff table;
   - the E9 text block;
   - the r3 verification sections and the new artifact hashes;
   - Decision 7;
   - the F10 audit list, which now drops the ch06 bridge and starts at appJ L28–30;
   - the integration instructions for gatekeeper and integrator.

   The mathematics, the routed items and the r1/r2 sections are unchanged.
2. **ch07 part of `edits_r3.txt`.** Its first 7301 bytes are byte-identical to `edits_r2.txt` (`cmp`). The file contains 9 blocks: 8 for ch07 and 1 for ch06.
3. **E9 bytes, my own extraction.** I wrote my own regex over the two ```latex fences of review-r2.md (sha1 3a96831f…). Block 9's OLD and NEW are byte-identical to those fences.
4. **My own POSTs** (`gk268r3/chk.py`: LF to CRLF, each OLD checked for count 1 in the live PRE, then spliced):
   - ch07: 95524cc0…/20739 B → **e7f71f3156641e3b8f7573992653303fc8915962 / 23116 B**
   - ch06: 54ae3e86…/22842 B → **d56f4bf75de4cf42c4ac94b77ee205cf2f5f679d / 23022 B**
   - Both have 0 bare LF, 0 bare CR and no BOM, and both are byte-equal to the `*-spliced-r3.tex` files.
5. **`make_payload_r3.py`:** rc 0. Its output equals the stored `.out` up to line order. It gives:
   - 206 CTRL-FIRED and 0 CTRL-DEAD;
   - CLEAN ×9 and escape-survival OK ×9;
   - "E1-E8 identical to edits_r2.txt: OK" and review-r2 E9 OLD/NEW verbatim OK, with the drift control FIRED;
   - "edit 9: … +180";
   - "stale ch06 bridge sentence: PRE 1, POST 0";
   - both POST lines as pinned, and GENERATOR OK.

   The rewritten spliced files keep their hashes.
6. **`indep_post_r3.py`:** "edits 9". Both POSTs are as pinned, each equals its spliced file, and there are no bare LF or CR.
7. **Kit selftest:** SELFTEST PASS (23 controls).
8. **Certificate, re-run by me** with both spliced files and the same five probes:
   - CERT PASS; rc [0,0,0,0]; 0 undefined citations or references, 0 multiply defined;
   - Overfull total 0, none above 2pt;
   - 627 pages, 4413127 B. This matches `cert_r3.out` and my own two-file certificate from r2;
   - the probes return 1,1,1,1,2. The fifth phrase occurs once in E7 (ch07) and once in E9 (ch06);
   - the diff --check control FIRED.
9. **Mathematics.** None is new in r3. The r2 re-derivation stands (review-r2, check 4). E9's content is reading (a) of R6, which I verified in r2.
10. **Citations.** None are new.

## Findings
- **F1–F6:** closed in r2 and unchanged.
- **F11:** closed. E9 is integrated verbatim and certified together with the ch07 change.
- **No new findings.**
- **Outside items, routed. They do not attach to this package's text:**
  - **F7: PRIOR-CLAIM-ERROR on merged text.** At ch07 eq:Top-FP, L141–147, "holds for that full theory" is still wrong. It is routed as its own correction item; the next item should be a short F7 correction.
  - **F8:** state the sign convention at appH L4196.
  - **F9 (STRUCTURAL):** c = 1 versus c = 2/v.
  - **F10:** tier audit, now starting at appJ L28–30.
  - **On-shell reformulation of thm:mT** (obligations d1–d3).
- The eq:deltaA-G PRIOR-CLAIM-ERROR is the M3 basis and is corrected by this package.
- In the ch06 bridge context, L504 hard-codes "Chapter~7". This is pre-existing, not introduced here, and minor; it is worth folding into the F10 audit.

## Scope of what is established
This is unchanged from review-r2.
- **DERIVED** (first order about Minkowski; the area prefactor stays conditional on Problem F):
  - the corrected eq:deltaA-G, with coefficient +c/(16πG_eff);
  - cancellation ⟺ eq:Top-norm;
  - eq:T-def gives λ = 2/c, for which the terms add;
  - the source stress λ = −2/c cancels ⟺ c² = 32πG_eff.
- **PROGRAMME-CONDITIONAL:** thm:mT's conclusion m_T = 0 in the off-shell formulation, now explicitly resting on the posited eq:Top-norm. The ch06 bridge now says the same.
- **Bounded no-go.** For arbitrary off-shell, compactly supported traceless T, with T^op given by eq:T-def, the hypotheses are inconsistent.
- **Problem B** stays OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL. No label change.
- **Ranked relaxations:**
  1. on-shell reformulation, discharging d1–d3, which removes the posit for every λ;
  2. derive the source-stress identification with G_T = G_A;
  3. F9 via Repair II (c = 2/v);
  4. F7.

## Recommended disposition
Integrate as-is, as one atomic two-file change: both files or neither.

**Integrator instructions**
1. **Re-hash both files and abort on any mismatch, touching neither file.**
   - `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\ch07-massless-tensor.tex` must be sha1 95524cc09f1e3ccd825f20e5e24a48c77030f3f2 / 20739 B.
   - `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\ch06-entanglement-equilibrium.tex` must be sha1 54ae3e868f0e306d37d03c777919cbb486857435 / 22842 B.
2. **Apply the edits by either method:**
   - **(a)** Apply the 9 replace-once blocks of `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\268-ch07-deltaA-G-normalisation\edits_r3.txt` (sha1 474b80ae…). Each block's OLD and NEW text excludes the newline that comes just before the `@@@ NEW` and `@@@ END` lines. Convert LF to CRLF, and assert each OLD occurs exactly once in its PRE. Blocks 1–8 go to ch07 and block 9 to ch06.
   - **(b)** Copy the bytes of `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\268-ch07-deltaA-G-normalisation\ch07-massless-tensor-spliced-r3.tex` and `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\268-ch07-deltaA-G-normalisation\ch06-entanglement-equilibrium-spliced-r3.tex` over the two chapter files.
3. **Check both POSTs.** If either differs, revert both files to their PREs.
   - ch07: **e7f71f3156641e3b8f7573992653303fc8915962 / 23116 B**
   - ch06: **d56f4bf75de4cf42c4ac94b77ee205cf2f5f679d / 23022 B**
   - Both must be CRLF only, with no BOM.
4. **Build.** Run `python scripts/build_check.py`. Expect 0 undefined references, 0 multiply defined and no Overfull \hbox above 2pt. Then refresh the digest.
5. **Ledger entry.** Record:
   - item 268, M3, two-file integration;
   - PRIOR-CLAIM-ERROR: eq:deltaA-G corrected; the F7 eq:Top-FP claim is still open and routed;
   - routed items: F7, F8, F9 (STRUCTURAL), the F10 audit starting at appJ L28–30 (with the "Chapter~7" hard reference at ch06 L504 noted), and the on-shell thm:mT reformulation;
   - no label change.

## Corrected snippet
None needed.

Relevant paths:
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\268-ch07-deltaA-G-normalisation\proposal-r3.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\268-ch07-deltaA-G-normalisation\edits_r3.txt`
- `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk268r3\chk.py`
