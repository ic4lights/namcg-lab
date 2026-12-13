VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict
I accept the r2 payload. It is exactly the r1 payload with review-r1's two corrected snippets, each applied verbatim and once. The mathematics checks out again by my own re-derivation, every pack script and my own independent splice give the same bytes, and the compile certificate passes (541 pages, no Overfull box above 2pt, closer count 23 to 24).

## Source reading
- **Mode:** digest plus targeted reads. The digest shows `dirty-chapters: yes` because of accepted, uncommitted integrations, so I read the working-tree files directly. I re-hashed the live PRE appH file: sha1 aa4428581812aa9a9b6e1890add03480397f93f7, 1,217,165 B. This matches the pin.
- **Protocol 3(a) full scan, due at ordinal 128:** I did not do it here. It is being covered by the union of the review-r1 ranges (L15-20, 144-171, 1340-1377, 1664-1681, 1786-1851) and scan passes A and B, which come next.
- **Extra appH ranges I read this round:** L1668-1676 (the S_3 formula) and L1830-1843 (the item-203 paragraph and its closer). Single grep hits only: the closer occurrences, and L642, which is the one line with "close nothing in Problem~A" that lacks "and".
- **Protocol 3(c):** not triggered. I checked the payload bytes. It inserts text only, with no `\label`, no `\cite`, and no OPEN, CRITICAL, PROGRAMME or DERIVED tokens. It changes no definition, assumption, scope statement or status passage.
- **Unreadable files:** none.
- **Journal:** my scratch work is in C:/Users/redgi/AppData/Local/Temp/claude/s/770595257545/scratchpad/gk204r2/. I am read-only outside the proposal folder, so I did not use scratch/gk204-r2/.

## Claim under review
- **Edge:** `A.map.rank4-affinity-lemma`, unchanged from r1. It contains two results:
  - **Bounded negative.** The open step recorded by item 202, under the hypotheses item 203 fixed, is false as stated. Those hypotheses are T(X)=X, the kinetic action preserved, and the A_{4,12} brackets carried to themselves up to an overall sign. T_s and T'_s are counterexamples.
  - **Class-P cubic-term lemma.** Take conjugation-form maps with constant R, U unitary or antiunitary with U D_0 = D_0, and C independent of Y. For these, T(X)=X plus invariance of the kinetic action force the recorded form.
- **Problem A, verbatim from appH L15-20:** "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- **Critical-path set (ch17 L703-706):** A, B, C, D1, E, F, G-derived, N.
- **Labels:** no change is proposed.

## Checks performed
**Diff from r1 to r2 (direct):**
- In Python I applied the review-r1 F1 and F2 replacements to `payload_src_r1.tex`. Each old phrase occurred exactly once, and the result is byte-equal to `payload_src_r2.tex` (6,553 → 6,637 B).
- r2 is ASCII and uses LF line endings only.
- `surgery204_r2.py` reports `CHANGED lines [24, 34] | delta bytes 84` and its exactly-once control fires.

**Pack re-runs, all with `python -B`, all rc 0:**
- **`test_pins_r2`:** ALL PINS VERIFIED. The corrected phrases are present and the withdrawn ones absent, and the control separating r1 from r2 fires.
- **`make204_r2`:**
  - kit SELFTEST PASS with 23 controls;
  - the anchor is unique at PRE L1844, and the heading alone occurs 9 times;
  - the provenance, escape-survival, 16 content-pin, withdrawn-wording, overclaim, status and label guards all pass, with their controls fired;
  - the regenerated `appH-spliced-r2.tex` (a109bed8) and `splice-r2.txt` (eeaea90e) match the shipped copies;
  - chapters/ is untouched, with appH still at aa442858.
- **`verify204_r2`:** VERIFY204-R2 PASS. The counts match the pack exactly. Compared with r1, the diff is 3 lines (the docstring and the PASS/FAIL tags only).
- **Off-default copy of verify204_r2:** I ran it with NS=[2,6,8], SEEDS=[21,22], ELL=2.3 and `-I` in my scratchpad. Result: PASS, and the harness control fires.
- **`cert204_r2`:**
  - pdflatex, bibtex, pdflatex, pdflatex, all rc 0;
  - undefined and multiply-defined references: 0;
  - Overfull hbox total 0, max 0.000pt;
  - 541 pages;
  - `git diff --check` gives 0 lines, and its control fires;
  - all 10 new probes = 1, and the closer appears 24 times in both the PDF and the source;
  - negative probes = 0 with their controls fired;
  - scratch removed; CERT204-R2 PASS.
- **Closer count:** PRE has 23 occurrences of "and close nothing in Problem~A." and the spliced file has 24, so 23 → 24 is confirmed.

**Independent splice (my own script, `splice.py`):**
- PAY sha1 3239b01d8aba918d3d4f9a665093f3cf89d537c3, 6,637 B.
- INS = the payload with CRLF line endings plus one empty CRLF line: sha1 029dd5da44a0541c5bde285bfdd8b4127be49230, 6,674 B, 36 CRLF, CRLF-only.
- The two-line anchor occurs exactly once, at PRE L1844.
- PRE.replace(anchor, INS+anchor, 1) gives POST sha1 a109bed8cfac5b23981a67d14e9fbca768553c78, 1,223,839 B. This is byte-equal to the shipped spliced file.
- The insert is insert-only, and the preceding closer keeps its blank-line join.
- Backslash survival: 375 backslash commands in the source and the same multiset in the spliced segment. The segment is ASCII.
- References: `\eqref{eq:Smatrix}` and `\ref{def:rhoD}` only. Both exist, as verified in r1 and by the kit's label guard over 598 labels.

**Re-derivation of the cubic lemma (by hand, direct):**
- **Reduction.** By invariance under R^{-1}U^*(·)U, ΔS(X+RUaU^*) = S(X+D+a) − S(X+D), with D = R^{-1}U^*XU − X. The degree-3 term is linear in the background, so S_3(a;D) = 0 for all a.
- **Split.** Take a_j = A, a_k = sB. Only the (j,k) and (k,j) terms survive, which gives S_3 = −(w_j w_k/g²)[s² Tr([D_j,B][A,B]) − s Tr(D_k[A,[A,B]])].
- **Witness.** [P_u,[P_u,B]] = B, and likewise for B'. Also Tr(DB) = 2Re⟨v,Du⟩ and Tr(DB') = −2Im⟨v,Du⟩.
- **Conclusion.** The off-diagonal entries vanish and the diagonal entries are equal via (u±v)/√2. Since D_0 ∩ u^⊥ is dense in u^⊥, D_k = d_k with d_k real.
- **Point reflection.** It has D = −2X, which is not scalar, so S_3 ≢ 0 and the S_3 term is necessary.
- **Own numerical check (`cub.py`):** n=7, g=0.83, w=(−,+,+,+), random Hermitian D, three values of s. The t³ coefficient of the full quartic action matches the closed-form split to 5.5e-13, and the witness identity holds exactly. This is a check, not a proof.

**Re-derivation of the negative (by hand, direct):**
- T_1(X+tP_u e_2) − X − tP_u e_2 = e^{it²P_u} X e^{-it²P_u} − X.
- This is zero at t² = 2π. At t = 1 it is zero only if [P_u, X_2] = 0, which fails because u is not an eigenvector of X_2. So the map is not linear in t, and T_1 is not of the recorded form.
- The T'_1 scalar-versus-finite-rank argument and the group property are unchanged from r1, and I re-confirmed them.

**C9 to C12 (proposal text only):**
- I confirmed by grep that none of them is in the payload. "label rotation" appears in the payload only in the r1 invariance sentence, "the label rotations that preserve diag(w)".
- **C9 inverse:** T(γ_{−φ(Y)}Y) = γ_{φ(Y)}γ_{−φ(Y)}Y = Y, using invariance of φ along γ. Correct.
- **C10 to C12** are correctly marked as not derived, conditional or unresolved.

**Literature:** none cited, so citecheck is not applicable.

## Findings
1. **review-r1 F1: resolved.** Payload L24 now states "the condition T(X)=X and the kinetic action force the recorded form". This is verbatim and appears once.
2. **review-r1 F2: resolved.** Payload L34 now ends "…when it fixes the background and preserves the kinetic action." The point reflection fixes X but reverses S_3, so it no longer contradicts the sentence.
3. **review-r1 F3: resolved in the proposal text.** The generic mechanism C9 and the restated avenue 1 now require a configuration-independence hypothesis, not only a gauge-quotient one.
4. **review-r1 F4 and F5:** no action was required and none was taken. The ruling stands: L1808-1809 is consistent, and there is no PRIOR-CLAIM-ERROR.
5. **Minor, no action (proposal text only, not in the payload). Location:** §Result (2).
   - The universal invariant φ = g(ΔS) also needs g(0) = 0 to give φ(X) = 0.
   - The "sign + by continuity" remark tacitly assumes the bracket sign depends continuously on τ for each configuration. This is not needed, because the condition allows either overall sign.
   - Neither point affects the payload. Avenue-1 work should state both explicitly if it reuses C9.

## Scope of what is established
**Established derivation:**
- **The two families.** On the configuration set X + (finite rank, with range in D_0) + real scalars, T_s and T'_s are one-parameter groups of bijections. Each fixes X, preserves ΔS, and carries bracket solutions to solutions.
- **Not of the recorded form.** Neither family is of the recorded form.
- **Hypothesis class of the negative:**
  - (h1) no condition links the values of T at different configurations;
  - (h2) the action is the kinetic action with C = 0 and no matter;
  - (h3) the brackets lie in span(E_2, E_3);
  - (h4) the configuration space admits finite-rank conjugations and scalar shifts.

**DERIVED within class P only:** T(X) = X plus ΔS invariance imply the recorded form, and the cubic term is necessary. This is PROGRAMME-CONDITIONAL for the edge.

**Still OPEN:**
- the open step modulo configuration-dependent symmetries;
- the reduction of a general T to class P;
- the Y(1⊗V)Y^* residual at L1374;
- fullness;
- the selection of j_P;
- the identification with H_D;
- ass:dictionary.

Problem A remains "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." Nothing closes.

**Open avenues, ranked:**
1. **Configuration-independent T (relaxes h1).** T affine or real-linear on fluctuations, or the step stated on orbits of a specified symmetry group. The hypothesis must also handle configuration-dependent elements of the class itself, such as the flow with its compensating shift and the E_1 rotations. Then reduce to class P, where this package's lemma finishes the argument.
2. **Real-linear class X + a ↦ X + La.** S_4 invariance gives a commutator-norm preserver problem, and solving it also settles the L1374 residual.
3. **Gauge slice plus a quotient of the scalar sector (relaxes h4).**
4. **Interacting or fermionic action (relaxes h2).** Lowest priority.

## Recommended disposition
Integrate as-is at ordinal 128, once scan passes A and B report no conflict, which completes the 3(a) union. Accepted pins:
- **PRE:** chapters/appH-microscopic-proofs.tex, sha1 aa4428581812aa9a9b6e1890add03480397f93f7 (1,217,165 B)
- **Payload:** C:/Users/redgi/Projects/namcg-lab@gpu/proposals/204-a-rank4-affinity-lemma/payload_src_r2.tex, sha1 3239b01d8aba918d3d4f9a665093f3cf89d537c3 (6,637 B, LF)
- **INS:** sha1 029dd5da44a0541c5bde285bfdd8b4127be49230 (6,674 B, 36 CRLF), inserted immediately before the unique two-line anchor at PRE L1844 (`\paragraph{Missing step.}` followed by "An error-controlled identification of the algebraic inclusion generated")
- **POST:** C:/Users/redgi/Projects/namcg-lab@gpu/proposals/204-a-rank4-affinity-lemma/appH-spliced-r2.tex, sha1 a109bed8cfac5b23981a67d14e9fbca768553c78 (1,223,839 B)

The r1 pins are superseded.

## Corrected snippet
None needed.

END OF REVIEW 204-r2
