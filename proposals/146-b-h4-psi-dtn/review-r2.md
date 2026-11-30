VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
All six round-1 findings are resolved, each with exactly the snippet I gave in review-r1. Under option (a) the paragraph is consistent with the 141 and 144 paragraphs, the mathematics is unchanged, and the generator, guards and a fresh out-of-repo cert reproduce the pinned bytes.

## Source reading
- **Mode:** digest plus targeted reads, not a full scan. `make_digest.py --check` prints `DIGEST CURRENT`.
- **Tree state:** `chapters/` and `bib/` are clean against HEAD.
- **PRE, re-hashed live:** eeb15cd337824e578acd750dab6067632c6d3883 / 957084 B, as expected since nothing has integrated.
- **appH passages re-read for Finding 1:** L656-658 (141) and L687 and L694 (144). The rest of the reading is as in review-r1.

## Claim under review
- **Claim:** unchanged from round 1. These are the DtN obstruction within the 144 class and Lemma 2 (the first-order Λ² area response of the connection sector equals its flat-cone value along the δρ=0 directions). The package also corrects one clause of the 144 paragraph.
- **Problem B:** Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. No label change.

## Checks performed
**Diff from r1 to r2 (`payload_src`).** Exactly four lines changed, and every change is one of the r1 findings:
- **Finding 5:** "An invertible linear change … unchanged when the action is composed with it".
- **Finding 1(a):** "with the reflection \(P\) of the preceding paragraph: the integral over \(H_-\) glued to its image under \(P\)".
- **Finding 3:** "with \(\delta\rho=0\)".
- **Finding 1(a), alternative reflection:** "The same holds for the reflection of the chart alone, with the components \(a^\mu\) identified across the slice".
- **Finding 4:** "the factor given by the dimension of the fibre".
- **Finding 2:** the non-exhaustive list of ingredients.

`build_src_r2.py` applies these as count-asserted replacements on the r1 source. The only differences between `make_payload_r2.py` and `make_payload_r1.py` are the file names.

**Finding 1, consistency with 141 and 144.**
- ρ_D is now the P-doubled integral: P reflects the chart and the matrix index. This is the definition used at 144 L687, and it is the convention under which 141 L656-658 holds. My r1 check showed D_OS = 0 for the 141 radial block.
- Lemma 2 still holds as stated under joint P. With the upper field taken as F a∘P, the gluing is the identity and the ε=0 kernel is Box⊗1. The doubled coupling is still antisymmetric in the fibre, and the metric part is fibre-scalar, so the half-turn step is unchanged.
- "For these directions the integral over the background is therefore not the reduced density matrix" remains correct under P, because D_OS ≠ 0 at degree 3.
- The proposal-level claims from r1 that conflicted with 141 and 144 are withdrawn (proposal-r2, Decisions Taken).

**Finding 6, the 144 clause.** OLD and NEW are unchanged (a7fbb908… / 167 B → ad115f5b… / 214 B). Under option (a) the 144 premise ("reduced density matrix is the integral over the background doubled by P") is exactly the ρ_D of the new paragraph. The remaining claim, "does not give its modular flow", is still true. The forward pointer to the next paragraph is accurate. This is a scope correction, not a PRIOR-CLAIM-ERROR.

**Generator (`make_payload_r2.py`).**
- Guards: payload, ESC and TAIL all CLEAN.
- Controls: 24 CTRL-FIRED and 0 DEAD (19 kit controls plus 5 proposal controls).
- INS: 3960ca9d95f2eee86f57fa8457101db6a643730f / 7100 B, CRLF=13.
- POST: 134a5aaa63af4e843b95a80b8e2de536cc22e866 / 964231 B, which equals PRE + 7100 − 167 + 214.
- SLICE-CHECK OK.
- `git diff --no-index` against live appH shows only the clause at L694 and the 13-line insertion before L698.

**Bytes.**
- The insert equals `payload_src_r2.tex` after LF→CRLF.
- ASCII only, with no control bytes and no lone LF.
- `\rho` ×7 and `\delta` ×12, all intact. That is r1's 6 and 11 plus the new `\(\delta\rho=0\)`.
- No bare command words, one closer, and no process language.

**Fresh out-of-repo cert.**
- Build: rc=[0,0,0,0]; 0 undefined and 0 multiply-defined references; 0 Overfull \hbox (max 0.000pt); 471 pp.
- Probes 3/3: "first-order area response of the connection sector", "is treated in the next paragraph", "an ingredient outside this class".
- The diff-check control FIRED, and the result is CERT PASS.
- My first cert attempt returned CERT FAIL. That was my error: I used a math-markup probe, which cannot match PDF text. The rerun above, with text probes, passed.

**Scripts.** The mathematics is unchanged since r1, so I did not re-run `dtn_r1.py` and `lattice_replica_r1.py` this round. Their r1 re-runs (57 and 108 PASS, plus off-default runs) stand.

## Findings
None. Findings 1-6 of review-r1 are closed.

## Scope of what is established
Unchanged from review-r1:
- **Exact:** Lemma 1, and the DtN obstruction at the sampled directions under both reflections.
- **Exact on the identity-glued cover:** the drop-out of the antisymmetric coupling, and the half-turn reduction.
- **PROGRAMME-CONDITIONAL:** the Λ² formula and c_A − c_T = 4 on nonconstant δρ=0 directions. The conditions are the Poisson limit, Gaussian order, first order, α=1, n_D=0, Dirichlet data with no edge sector, the flat-cone term, ass:dictionary and ass:emergent-op. DERIVED is gated on Problem A.
- **Still open:** stationarity, ass:EE, G_T = G_A, and the map g^(0)→g.
- **Ranked avenues:** as in review-r1. Nonconstant background first, then the relational edge sector, second order, Dirac fields, α≠1 and Moyal order. Problem A remains the upstream gate.

## Recommended disposition
Integrate as-is at ordinal 71.
- **Generator:** `proposals/146-b-h4-psi-dtn/make_payload_r2.py`.
- **Insert:** `proposals/146-b-h4-psi-dtn/insert-r2.tex`, sha1 3960ca9d95f2eee86f57fa8457101db6a643730f, 7100 B.
  - Placement: immediately before the unique line beginning `\paragraph{Nearest published statements and the reduced-action charge mechanism`.
  - It also carries the exactly-once replacement of OLD a7fbb908… (167 B) by NEW ad115f5b… (214 B) in the 144 paragraph.
- **Expected POST on PRE eeb15cd3… / 957084 B:** `proposals/146-b-h4-psi-dtn/appH-spliced-r2.tex`, sha1 134a5aaa63af4e843b95a80b8e2de536cc22e866, 964231 B.

**If chain 145 (sec:status-A only) lands first:**
1. Re-hash the live appH to get NEWPRE.
2. Confirm that the anchor and the OLD clause each still occur exactly once, and that the anchor is still preceded by the 144 closer and a blank line.
3. Run `python proposals/146-b-h4-psi-dtn/make_payload_r2.py <NEWPRE_SHA1> <NEWPRE_BYTES>`.
4. Require all of the following:
   - INS is unchanged (3960ca9d… / 7100 B);
   - POST bytes = NEWPRE bytes + 7147;
   - SLICE-CHECK OK, every CTRL-FIRED and 0 DEAD;
   - a fresh out-of-repo `payload_kit cert` with CERT PASS, using text probes.
5. Record the new POST sha1.
6. Run `scripts/build_check.py` alone afterwards.

Any change to the INS bytes means the text has changed, and it must come back for review.

## Corrected snippet
None needed.
