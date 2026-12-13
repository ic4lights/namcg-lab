VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/0

## Verdict
Both results hold up when I re-derive them, the pack reproduces byte-exactly, and the compile certificate passes. Two sentences of the payload still need small wording fixes. As written, each drops a hypothesis that the result needs, and the second, read literally, is contradicted by the point-reflection example in the same paragraph.

## Source reading
- **Mode:** digest plus targeted reads. `make_digest --check` prints DIGEST CURRENT with `dirty-chapters: yes`. On this tree that check proves nothing, so I re-hashed appH live: sha1 aa4428581812aa9a9b6e1890add03480397f93f7, 1,217,165 B. This matches the PRE pin. I read the working-tree files directly.
- **Protocol 3(a) full scan (due at ordinal 128):** I did not do it here. It is being discharged by the split-pass union (precedent: ordinal 123, scratch/gk199-scan/). Pass A covers every non-appH chapter file, pass B the appH complement, and both report into scratch/gk204-scan/.
- **appH ranges I read in full** (pass B covers the complement):
  - L15-20
  - L144-171
  - L1340-1377
  - L1664-1681
  - L1786-1851
- **appH lines seen only as single grep hits, not read as passages:** L1656, 1667, 1699, 1716, 1729, 1755, 1764, 1774, 1806-1811, 1835, 1842, 5890.
- **Other sources:**
  - ch17 L377-378 and L703-706
  - ch03 L135-150 (`eq:Smatrix`)
  - the `def:rhoD` definition site in ch06 (located by grep)
  - frontier.yaml, the edge entry and the post127 note only
  - review-203-r2 L104-136
- **Protocol 3(c):** not triggered. The payload inserts text only. It contains no `\label`, `\cite` or status token, and it changes no definition, assumption, scope or status passage.
- **Unreadable files:** none.
- **Journal:** the system role makes me read-only outside the proposal folder, so I kept the journal at C:/Users/redgi/AppData/Local/Temp/claude/s/770595257545/scratchpad/gk204/JOURNAL.md instead of scratch/gk204-r1/.

## Claim under review
- **The edge.** `A.map.rank4-affinity-lemma`. Its target is the item-202 open step (appH L1798-1809), with its hypotheses fixed by item 203 (L1837-1838):
  - T(X) = X;
  - the full kinetic action is preserved;
  - the A_{4,12} brackets are carried to themselves up to an overall sign.

  The step asks that every such T be of the recorded form X_k ↦ R_k^l U X_l U^* + c_k.
- **What the package claims:**
  1. **Bounded negative.** The open step is false as stated. Configuration-dependent conjugations T_s and configuration-dependent shifts of X_0 and X_1 (T'_s) satisfy all three conditions but are not of the recorded form.
  2. **Positive sub-lemma.** Take the conjugation form with constant R ∈ O(w), U unitary or antiunitary with U D_0 = D_0, and operators C_k that do not depend on Y. For such maps, T(X) = X plus invariance of the kinetic action forces C_k = R_k^l d_l with d real. The bracket condition is not needed, and the cubic term is essential.
- **Problem A, quoted verbatim from appH L15-20:** "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." ch17 L378 says "OPEN; CRITICAL PATH for the matrix-derived label". The two agree.
- **Current critical-path set (ch17 L703-706):** A, B, C, D1, E, F, G-derived, N.
- **Labels:** none touched, and no label change is proposed.

## Checks performed
**Pack re-run (direct):**
- `payload_kit selftest`: SELFTEST PASS, 23 positive controls fired.
- `test_pins_r1.py`: ALL PINS VERIFIED. SRC, INS, POST, CRLF-only and insert-only all pass, and the mutation controls fire.
- `make204_r1.py` (rc 0):
  - PRE pin confirmed.
  - The two-line anchor is unique at PRE L1844.
  - Escape survival holds and its control fires.
  - 15 content pins, the overclaim, status and label guards, and their controls all pass.
  - It regenerates `appH-spliced-r1.tex` with sha1 7f9ff623… and `splice-r1.txt` byte-identical to the shipped copy.
  - chapters/ is unchanged afterwards (appH sha1 still aa442858…).
- `verify204_r1.py`, default parameters: VERIFY204-R1 PASS.
- `verify204_r1.py`, off-default copy (NS = [2, 6, 9], SEEDS = [11, 12], ELL = 1.9, run in my scratchpad with `-I`): VERIFY204-R1 PASS, and the harness control fires.
- `cert204_r1.py` (rc 0):
  - pdflatex/bibtex/pdflatex/pdflatex, all rc = 0;
  - undefined and multiply-defined references 0;
  - Overfull hbox total 0, none above 2pt, max 0.000pt;
  - 541 pages;
  - the `git diff --check` control fires;
  - all 8 new probes = 1, closer 24 in both PDF and source, all negative probes 0 with their controls fired;
  - scratch removed;
  - CERT204-R1 PASS.

**Independent splice (my own code, in memory):**
- INS = CRLF(payload) + one CRLF line: sha1 ac58f9d19cd2749d50dedbc89e715e73c40d84cf, 6,590 B, 36 CRLF, CRLF-only.
- PRE.replace(anchor, INS + anchor, 1) is byte-equal to POST: sha1 7f9ff6234d297841c615d237ec3649600ca6b8b4, 1,223,755 B.
- Exactly one blank line separates the payload from the preceding closer and one separates it from `\paragraph{Missing step.}`.
- The backslash-command multiset is identical between source and spliced slice. The payload is ASCII with no control bytes.
- References: `eq:Smatrix` (ch03 L143) and `def:rhoD` (ch06 L133) both exist. There are no `\label` or `\cite` commands, so citecheck is not applicable.

**Re-derivation by hand (direct). Negative (1):**
- **Group property of T_s.** With V = e^{irP_u}, V^*u = e^{-ir}u, so ⟨u, VY_2V^*u⟩ = ⟨u, Y_2u⟩. Hence φ is constant along T and T_sT_t = T_{s+t}. For T', φ depends on Y_2 only.
- **T_s stays in the configuration set.** VXV^* − X = KX + XK^* + KXK^*, with K = (e^{iθ} − 1)P_u. This has finite rank, is Hermitian, and has range in span{u, X_k u} ⊂ D_0.
- **T_s preserves the action.** F(VYV^*) = VF(Y)V^*, so ΔS(VYV^*) − ΔS(Y) = Tr(KFV^* + FK^*) = Tr(F(V^*K + K^*)) = 0. The cyclic moves are legitimate because K = cP_u, u ∈ D_0, and F maps D_0 into itself.
- **Brackets.** Res(VYV^*) = V Res(Y) V^*. For T', the brackets of A_{4,12} have no E_0 or E_1 component, so c_{kl}^m = 0 for m ∈ {0, 1} and scalar shifts of Y_0, Y_1 leave the residual unchanged.
- **T_1 is not of the recorded form (g = x², a = P_u e_2).** The deviation from X + ta is e^{it²P_u} X e^{-it²P_u} − X. It vanishes at t² = 2π. At t = 1 it is nonzero, because otherwise X_2u ∝ u, and the multiplication operator X_2 has no eigenvectors. A recorded-form map that fixes X gives a deviation linear in t. So T_1 is not of that form.
- **T'_1 is not of the recorded form.** It differs from a + (finite rank) by a nonzero scalar, which cannot be finite-rank in infinite dimension.
- **Linearisation.** For g = x, dT_1|_X(a) = a + i⟨u, a_2u⟩[P_u, X], which is a gauge direction. For g = x², dT_1|_X = 1.

**Re-derivation by hand (direct). Positive (2):**
- **Reduction.** T(X) = X gives C = X − RUXU^*. Invariance of the contraction under O(w) and of the trace under unitary conjugation (complex-conjugated for antiunitary U, harmless since ΔS is real) reduce the condition to ΔS_{X+D} = ΔS_X, with D = R^{-1}U^*XU − X symmetric on D_0.
- **Degree three.** Scaling a ↦ ta separates degrees. The degree-3 term is linear in the background, so S_3(a; D) = 0 for all a.
- **Split.** With a_j = A and a_k = sB, k^(1) and k^(2) are antisymmetric in (j, k), giving S_3 = −(w_j w_k / g²)(s² Tr([D_j, B][A, B]) − s Tr([D_k, A][A, B])). By cyclicity, Tr([D_k, A][A, B]) = Tr(D_k[A, [A, B]]).
- **Witness.** [P_u, [P_u, B]] = B, and likewise for B'. Tr(DB) = 2 Re⟨v, Du⟩ and Tr(DB') = −2 Im⟨v, Du⟩.
- **Diagonal step.** Using (u ± v)/√2, the diagonal entries are equal. A third orthogonal vector extends this to non-orthogonal pairs. Finally, D_0 ∩ u^⊥ = {v' − ⟨u, v'⟩u} is dense in u^⊥, so D_k = d_k on D_0.
- **Conclusion.** U^*XU = R(X + d), so C = Rd. The degree-2 and degree-4 terms then agree automatically.
- **Point reflection.** R = −1 ∈ O(w), U = 1, C = 2X, so D = −2X, which is not scalar. S_1 = 0 by stationarity on the Schwartz space, and S_2, S_4 are even, so S_3 ≢ 0.

**Own numerical check (my scratchpad, `mycheck.py`):**
- For g_YM = 1.37, w = (−, +, +, +), n = 6 and three values of s, the L1673 S_3 formula, the t³ coefficient of the full −(1/4g²) Tr[·,·]² action, and the proposal's s-split closed form agree to 1e-6 or better. This checks the normalisation the special instructions asked about.
- The witness identities hold.
- This is a check, not a proof.

**Page delta.** The baseline is 539: item-203 cert outputs and the ledger build_check line at L5684 both show 539. Item 202's insert of similar size also gave +2. The cert's page condition is an exact-equality pin on the measured count. It is not a correctness guard, and the guards that matter (references, Overfull, probes, negative probes, `diff --check`) are unchanged in the template, so nothing was weakened. I judge +2 plausible and benign.

**Literature:** none is used. The preserver literature named in the proposal is not cited in the payload and is not independently verified.

## Findings
1. **Severity: minor (required).**
   - **Location:** payload src L24 (POST ≈ L1867), "…that do not depend on \(Y\), the kinetic action alone forces the recorded form, without the bracket condition."
   - **Finding:** the sentence omits the hypothesis T(X) = X, which the proof uses in its first step.
   - **Reason:** without T(X) = X, C is arbitrary.
   - **Required action:** state T(X) = X in the sentence (snippet below).
2. **Severity: minor (required).**
   - **Location:** payload src L34, classification sentence "…an exact derivation from the third-order term that a transformation of the conjugation form with parameters independent of the configuration is of the recorded form."
   - **Finding:** read literally this is false. The point reflection, given two sentences earlier in the same paragraph, is of the conjugation form with configuration-independent parameters and is not of the recorded form.
   - **Required action:** add the hypotheses "fixes the background and preserves the kinetic action" (snippet below).
3. **Severity: minor (no payload change).**
   - **Location:** proposal text "The missing hypothesis is an equivariance or gauge-quotient condition on T". Not in the payload.
   - **Finding:** this is slightly too narrow. The mechanism is generic: any symmetry γ of the three conditions, applied with a configuration-dependent parameter that is invariant along γ, gives a counterexample. Examples are the flow Ad h_P^{iτ(Y)} with its compensating shift, or, when all w_k are equal, configuration-dependent E_1 label rotations.
   - **Reason:** the flow example is still a "conjugation and shift", so the payload wording ("at most modulo these", "treat other configuration-dependent transformations") stays accurate. Label rotations are not conjugations, and a hypothesis that only quotients by gauge would not exclude them.
   - **Required action:** none for the payload. The next package, avenue A, must state its hypothesis so that it also handles configuration-dependent elements of the class itself.
4. **Item-202 sentence at L1808-1809, and PRIOR-CLAIM-ERROR.**
   - **Finding:** that sentence records an open step of "an outlined program, not a theorem proved here". It does not assert that the step is true. The inserted paragraph refers back to "the open step recorded above" and states that the step as stated fails and can hold at most modulo these maps.
   - **Ruling:** the record is consistent without amending L1808-1809. This is not a PRIOR-CLAIM-ERROR and not M3. No forward qualifier is required.
5. **Note (no action).**
   - **Finding:** the negative is the standard field-dependent-symmetry phenomenon. It is degenerate in the sense the dispatch suspected: it is pointwise of the recorded form, with configuration-dependent U, and the class excludes it only through the constancy of U.
   - **Why it still counts:** it correctly shows that the open step was mis-posed, and that it has to be stated on gauge orbits, or for configuration-independent maps.
   - **Significance:** the value is modest but real. It stops later work on a false lemma. The positive lemma is a genuine cubic-term sub-lemma, and the two results share their setting and evidence, so they belong together in one package.

## Scope of what is established
**Established derivation (exact):**
- On the configuration set X + (finite rank, range in D_0) + real scalars, T_s and T'_s are one-parameter groups of bijections. Each fixes X, preserves ΔS, and carries bracket solutions to solutions of the same sign.
- Neither is of the recorded form.
- **Hypothesis class of the negative:** the three conditions as literally stated, with no condition linking the values of T at different configurations, and the kinetic action with C = 0 and no matter.

**Established derivation within class P (DERIVED within that class only):**
- Assume constant R ∈ O(w), U unitary or antiunitary with U D_0 = D_0, and C configuration-independent. Then T(X) = X plus ΔS invariance imply the recorded form, and so membership of the class.
- The cubic term is necessary: S_2 + S_4 alone do not suffice.

**Still OPEN:**
- the open step modulo configuration-dependent symmetries;
- the reduction of a general T to class P;
- the Y(1⊗V)Y^* residual (L1374);
- fullness;
- the selection of j_P;
- the identification with H_D;
- ass:dictionary.

Problem A remains "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." The edge is PROGRAMME-CONDITIONAL and open. Nothing closes.

**Relaxations that could still favour the derivation, ranked:**
1. **Restricted (h1).** Require T to be configuration-independent (affine or real-linear on fluctuations), or state the step on orbits of every configuration-dependent symmetry, not only gauge orbits (see Finding 3). Then reduce to class P, where the cubic-term lemma finishes it.
2. **Real-linear class X + a ↦ X + La.** S_4 invariance gives a commutator-norm preserver problem. It would also settle the L1374 Y-map residual inside the linear class.
3. **Gauge-slice version plus quotient of the scalar sector (relaxes h4).**
4. **Interacting or fermionic action (relaxes h2).** Expected to give the same negative. Lowest priority.

## Recommended disposition
Revise. Apply the two wording corrections below, regenerate the pack (new SRC, INS and POST pins, cert, test_pins), and resubmit as round 2. The re-review should be quick. The mathematics and the anchor are accepted. These r1 pins are not accepted for integration because the payload must change: SRC 9e6e4714…, INS ac58f9d1…, POST 7f9ff623….

## Corrected snippet
No new physics or assumptions are needed.

Replace src L24 clause:
```latex
..., and operators \(C_k\) on \(\mathcal D_0\) that do not depend on \(Y\), the condition \(T(X)=X\) and the kinetic action force the recorded form, without the bracket condition.
```
Replace the end of src L34:
```latex
..., and an exact derivation from the third-order term that a transformation of the conjugation form with parameters independent of the configuration is of the recorded form when it fixes the background and preserves the kinetic action.
```
The cert probe "without the bracket condition" survives both edits.

END OF REVIEW 204-r1
