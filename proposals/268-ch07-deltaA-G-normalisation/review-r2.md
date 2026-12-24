VERDICT: ACCEPT | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: improving | OPEN: 0/0

## Verdict
The r2 ch07 payload is correct. E4, E5 and E7 are my review-r1 snippets byte for byte, F1–F6 are fixed, and the F3 record is now accurate. The only remaining problem is that the ch06 bridge now contradicts ch07's own Strategy paragraph, and this package created that contradiction. I am accepting the package together with a one-clause ch06 edit (E9, given verbatim below). I compiled and certified E9 together with the ch07 splice.

## Source reading
- **Method:** digest plus targeted reads. This is not a new literal full scan.
- **Hash check.** I re-hashed all `chapters/*.tex` and `bib/*.bib` against `scratch/gk267/manifest-sha1.txt` (62 entries). Exactly three files differ, all at the item-267 POST hashes:
  - appB: 0ad481d1…/8887 B
  - ch06: 54ae3e86…/22842 B
  - ch07: 95524cc09f1e3ccd825f20e5e24a48c77030f3f2/20739 B (unchanged since r1)

  The bib is unchanged.
- **Coverage carries over** from r1: the literal full scan at 182 plus my full reads of ch06, ch07 and appB in r1. No file has changed since.
- **No full-scan trigger applies.** This is ordinal 183, not a 5th item. The package changes no definition, assumption or status passage. E4 restates a theorem hypothesis inside ch07, which I read in full.
- **Re-read this round:**
  - ch06 L488–510 (sec:ch6-bridge);
  - in the POST ch07: L28–55 (Strategy), L225–275 (E3, eq:mass-identity, lem:arbitrary) and L310–380 (thm:mT and the Remark).
- No file was unreadable.

## Claim under review
- **Claim.** Correct ch07 eq:deltaA-G to coefficient +c/(16πG_eff). Introduce eq:Top-norm (λ = −c/16πG_eff) as a posit that replaces the eq:T-def rule in Hypothesis 6 of thm:mT. Make the Strategy paragraph, the Remark, Exercise 4 and the Remark tail conditional on that posit.
- **Target.** This is an M3 correction of merged text, routed from review-267-r1 F3. It is not a ledger problem.
- **Context problem B** (appH L2203–2205, verbatim): "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." ch17 L124 reads "CRITICAL PATH; OPEN." The two agree, and nothing in this package changes them.

## Checks performed
1. **Reproduction pack.** All of these matched:
   - `make_payload_r2.py`: rc 0. Output matches `make_payload_r2.out` up to line order. 182 CTRL-FIRED, 0 CTRL-DEAD.
   - Guards: CLEAN ×8 and escape-survival OK ×8, with html-entity and backslash-survival controls on every edit.
   - Snippets: E4, E5 and E7 verbatim OK, and the drift control FIRED.
   - Replace-once counts are 1 for all 8 edits, with the deltas stated in the proposal (total +2377 B).
   - The six r1-wording controls FIRED and those strings appear 0 times in POST. The r2 wording appears 6/6. The wrong-coefficient teeth control FIRED.
   - POST e7f71f31…/23116 B. The spliced file hash is unchanged after the re-run.
2. **My own POST.** I used a separate parser that splits `edits_r2.txt` and splices from the end of the file backwards, starting from the live PRE (95524cc0…/20739 B). Result: **e7f71f3156641e3b8f7573992653303fc8915962 / 23116 B**, CRLF only, no BOM. The only new label is eq:Top-norm, and no label is removed. `indep_post_r2.py` agrees.
3. **Snippet bytes, checked independently.** I wrote my own regex extraction of the three fences in review-r1.md. E4, E5 and E7 NEW are byte-identical to them, and E7 OLD equals the quoted OLD.
4. **Mathematics.**
   - `deltaA_norm_check.py` (default seed): rc 0, output byte-identical to the stored .out.
   - `onshell_record_r2.py`: ALL PASS, both controls FIRED.
   - **Off-default check** (my own script):
     - The on-shell residual minus k·m²T is 0 for λ ∈ {0, 1, 2/c, −2/c, 7/3}.
     - The off-shell coefficient at T(x₀) = 0 is (16πGλ + c)/(16πG). So cancellation requires λ = −k, which confirms the no-go class.
     - 10 random timelike vectors (seed 4242) give a quadratic-form map of rank 10; 9 vectors give rank 9.
     - The renormalised mass at λ = 2/c is 32πG·m²/(32πG + c²).
   - **E3 sign check.** With λ = −k the residual is k·m²T. Divided by −k this gives −m²T, which matches the eq:mass-identity display.
5. **Kit selftest:** SELFTEST PASS (23 controls).
6. **Certificate (my run, ch07 r2 alone).** CERT PASS:
   - rc [0,0,0,0]; 0 undefined references, 0 undefined citations, 0 multiply defined;
   - Overfull total 0, none above 2pt;
   - 627 pages, 4412636 B;
   - the four PDF-text probes each return 1;
   - diff --check control FIRED.
7. **Certificate (my run, ch07 r2 plus ch06 E9).** CERT PASS:
   - rc [0,0,0,0]; all reference and citation counts 0;
   - Overfull total 0;
   - 627 pages, 4413127 B;
   - probes "together with an" = 2 (one occurrence is pre-existing elsewhere), "they do not cancel" = 1, "has two parts" = 1;
   - diff --check control FIRED.
8. **ch06 E9 bytes.** PRE 54ae3e868f0e306d37d03c777919cbb486857435/22842 B. OLD occurs once. POST **d56f4bf75de4cf42c4ac94b77ee205cf2f5f679d / 23022 B** (+180 B), CRLF only. The longest line is 68 characters.
9. **Citations.** None are new. Jacobson2016 is unchanged; citecheck gives NO-IDENTIFIER. As in r1, I did not re-fetch it.

## Findings
**r1 findings re-verified:**
- **F1:** closed. The restated Hypothesis 6 and the Remark now say explicitly that the posit replaces the eq:T-def rule in prop:ward and sec:ch7-stress, so Hypotheses 4 and 6 are no longer jointly inconsistent.
- **F2:** closed. E7 is verbatim.
- **F3:** closed. The record now separates four readings: (a) with the posit, (b) off-shell without it (the hypotheses are inconsistent), (c) Ward condition replacing Fierz–Pauli (renormalised mass), and (d) on-shell (m_T = 0 for every λ, subject to d1–d3). This is accurate. Obligation (d1) is a correct and useful observation: no nonzero solution of eq:FP-eom has compact spacetime support, so lem:arbitrary's class contains no nonzero on-shell variation.
- **F4:** applied. E3 reads correctly.
- **F5:** applied.
- **F6:** applied as E8, which is faithful to the restated theorem.
- **F7–F10:** routed, and nothing in r2 changes them.

**F11. Major, created by this package; resolved by E9 below.**
- **Location:** ch06 sec:ch6-bridge, L505–507: "The stress-tensor term tracks \(m_T^2 T_{\mu\nu}\). Compatibility of the two forces \(m_T=0\)".
- **Finding:** this is a contradiction that the package creates, not only a pre-existing overstatement.
  - Before this package, the Remark already noted that the coefficient equality was part of Hypotheses 5–6 "as written". But the book never said the equality *fails*.
  - E7 now states it outright: "For the metric stress they do not cancel". That is the stress that prop:ward defines and that the bridge refers to. E7 also corrects, word for word, the sentence the bridge repeats.
  - Integrated alone, the book would print the sentence and its explicit correction one chapter apart, in the same argument.
  - The other F10 passages (appJ, ch16, ch01, ch05) summarise "the theorem", whose hypotheses now include the posit. They overstate by omission but are not newly contradicted, so they stay routed.
- **Required action:** integrate E9 together with the ch07 edits. E9 makes the bridge conditional in the same way as E7 and needs no new assumption. I verified it by compiling and certifying it (Checks 7–8).

**Researcher decision, option (i): accepted.**
- The stated reasons hold. Option (ii) would need (d1) a new class of allowed on-shell variations given by Cauchy data, (d2) a re-check of def:allowed(3) under the Fierz–Pauli constraints, and (d3) a statement about the block's constraint structure, which is not established.
- Each of these needs its own derivation. Option (i) records honestly what exists and keeps the hypothesis set consistent.

**Flags.**
- **PRIOR-CLAIM-ERROR** records two merged errors: eq:deltaA-G (sign, coefficient and dimension), which this package corrects (the M3 basis), and F7 (eq:Top-FP, "holds for that full theory"), which is still open and routed.
- **No flag attaches to the r2 or E9 payload text itself.**
- RESEARCHER-DECISION is resolved and dropped.

## Scope of what is established
- **DERIVED (first order about Minkowski; area prefactor conditional on Problem F):**
  - G⁽¹⁾[cT] = −(c/2)E[T];
  - eq:deltaA-G with coefficient +c/(16πG_eff);
  - cancellation ⟺ eq:Top-norm;
  - eq:T-def gives λ = 2/c, for which the terms add;
  - the source-stress λ = −2/c cancels ⟺ c² = 32πG_eff.
- **PROGRAMME-CONDITIONAL:** thm:mT's m_T = 0 rests on the posited eq:Top-norm, in the off-shell formulation.
- **Bounded no-go.** Class: arbitrary off-shell, compactly supported traceless T, with T^op given by eq:T-def. In that class the hypotheses are inconsistent.
- **Problem B** stays OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL. No label change; the only new label is eq:Top-norm.
- **Relaxations, ranked:**
  1. **On-shell reformulation, discharging d1–d3.** Conditional: if it succeeds it removes the posit for any λ. It is not established.
  2. Derive the source-stress identification with G_T = G_A (appH sec:status-B).
  3. F9: fix c = 2/v via Repair II (STRUCTURAL), which turns eq:Top-norm into 8πG_eff v² = 1.
  4. F7: correct eq:Top-FP.
- **Routed items:** F8 (appH L4196 sign convention) and the F10 tier audit (appJ L28–30 first, then ch16, ch01, ch05, and optionally ch17).

## Recommended disposition
Integrate as a two-file atomic change. Do not integrate ch07 without E9.

**Integrator instructions:**
1. **Re-hash first and abort on mismatch.**
   - `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\ch07-massless-tensor.tex` must be PRE 95524cc09f1e3ccd825f20e5e24a48c77030f3f2 / 20739 B.
   - `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\ch06-entanglement-equilibrium.tex` must be PRE 54ae3e868f0e306d37d03c777919cbb486857435 / 22842 B.
2. **ch07.** Do one of the following:
   - apply the 8 replace-once edits of `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\268-ch07-deltaA-G-normalisation\edits_r2.txt` (LF to CRLF, each OLD count 1); or
   - copy the bytes of `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\268-ch07-deltaA-G-normalisation\ch07-massless-tensor-spliced-r2.tex`.

   POST must be **e7f71f3156641e3b8f7573992653303fc8915962 / 23116 B**.
3. **ch06 (E9).** Make one replace-once edit, LF to CRLF, using the OLD and NEW below (OLD count 1). POST must be **d56f4bf75de4cf42c4ac94b77ee205cf2f5f679d / 23022 B**. My byte reference copy is `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk268r2\ch06-spliced-gk.tex`. The scratch folder may have been cleared; the hash is the authority.
4. **Build.** Run `python scripts/build_check.py`. Expect 0 undefined references, 0 multiply defined and no Overfull above 2pt. Then refresh the digest.
5. **Ledger entry.** Record: M3; PRIOR-CLAIM-ERROR (eq:deltaA-G corrected; F7 routed); routed items F7, F8, F9 (STRUCTURAL), the F10 audit (appJ first) and the on-shell thm:mT item. No label change.

## Corrected snippet
E9 needs no extra assumptions. It mirrors E7 and refers to the posit already introduced by this package.

E9: ch06 sec:ch6-bridge. OLD (lines 506–507; occurs once):
```latex
stress-tensor term tracks \(m_T^2 T_{\mu\nu}\). Compatibility of the
two forces \(m_T=0\), after which the surviving kinetic operator is
```
NEW:
```latex
stress-tensor term tracks \(m_T^2 T_{\mu\nu}\), together with an
Einstein-operator term. If the Einstein-operator terms of the two
sides cancel, which is the normalisation~\eqref{eq:Top-norm} posited
in Theorem~\ref{thm:mT}, compatibility of the two forces \(m_T=0\),
after which the surviving kinetic operator is
```

Relevant paths:
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\268-ch07-deltaA-G-normalisation\proposal-r2.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\268-ch07-deltaA-G-normalisation\edits_r2.txt`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\268-ch07-deltaA-G-normalisation\ch07-massless-tensor-spliced-r2.tex`
- `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk268r2\mine.py`
- `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk268r2\ch06edit.py`
