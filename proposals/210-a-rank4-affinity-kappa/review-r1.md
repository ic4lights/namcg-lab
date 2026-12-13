VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/1

## Verdict
The mathematics is correct and every mechanical check passes. Two short wording fixes are needed before integration. The paragraph must say plainly that, inside the item-206 setting, truncation compatibility is equivalent to κ = 0. And one sentence overstates what norm continuity does: it removes only μ, not the whole shift.

## Source reading
Digest + targeted reads. This is not a full scan.
- I did not rely on the digest's "DIGEST CURRENT" because the tree is dirty. I re-hashed the live appH instead: `eefe0b303ac09e34461a56d5809c018222341362`, 1,261,155 B. This matches PRE and the hash you gave.
- Read in full:
  - appH L1-20 (Problem A ledger label);
  - appH L160-178 (Weyl pairs, the U_{α,n} identities at L166);
  - appH L1318-1335 (S_2; constant shifts are zero directions and not Hilbert–Schmidt);
  - appH L1818-2062 (items 202, 204, 206, 208, 209, the Missing step, the head of Problem B);
  - ch17-agenda L640-690.
- I located ch03 eq:Smatrix (L143). I relied only on its commutator structure as recorded at appH L1832.
- Records: the κ lines of review-206-r2, review-208-r1 and review-209-r1; ledger headers ## 206-## 209 and their κ lines; JOURNAL.md.
- 3(c) does not apply. This is a pure insertion of one conditional paragraph. The local term "compatible with finite-rank truncation" is defined inside the paragraph, as items 206-209 did with their local properties. No definition, assumption, scope statement or status passage is changed.
- Ordinal 134 is not a 3(a) ordinal. No files were unreadable.

## Claim under review
**The claim.** Item 206 left a scalar remainder κ (T = T_c + κ). The package says:
- (1) κ_{μ,M} is a free 32-parameter family under (A)+(G)+(S);
- (2) T agrees with T_c modulo constant shifts;
- (3) at finite N, the commutant of U(N) is {r·a + s·Tr(a)·1};
- (4) norm continuity gives μ = 0;
- (5) truncation compatibility (Tr) gives κ = 0;
- (6) covariance under U_{α,n} gives M = R on the e_0, e_1 shifts.

**Original target.** This is the frontier edge `A.map.rank4-affinity-scalar-sector-kappa`, a sub-lemma under the Problem A Missing step.

**Problem A status, verbatim from appH L15-17:** "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." The package changes nothing here.

## Checks performed
**Re-derived by hand (direct verification):**
- **(1) Converse.**
  - L(VfV*) = R·UVaV*U* + μ·Tr a + M·c, using Tr(VaV*) = Tr a, VcV* = c, and WU = UV.
  - W·L(f)·W* gives the same expression, because W fixes real scalars, including when U is antiunitary.
  - κ(X) = 0.
  - ΔS(T(Y)) = ΔS(T_c(Y)) = ΔS(Y), because the commutators are unchanged and T_c is in the class.
  - The parameter count is 16 + 16 = 32, and each (μ, M) gives a distinct κ because Tr a and c vary independently.
- **(2) Translation quotient.**
  - T(Y + c′) = X + L(a + c + c′) = T(Y) + Mc′.
  - T(Y) − T_c(Y) is a scalar, so [T(Y)] = [T_c(Y)].
  - The finite-rank part of T(Y) is R·UaU*.
- **(3) Finite-N commutant.** The Hermitian N×N matrices split as R·1 plus the trace-free part. The complexified trace-free part is sl(N,C), which is irreducible for N ≥ 2. There is no map between the trivial piece and the trace-free piece. So the commutant is 2-dimensional, which matches s = (t − r)/N.
- **(4) Norm continuity.**
  - For Q_j/j: HS norm √j/j = j^{−1/2}, operator norm 1/j, trace 1.
  - A finite-rank b on an infinite-dimensional space has a kernel, so ‖b + s‖ ≥ |s|.
  - Hence HS or operator-norm continuity forces μ = 0.
  - μ·Tr is bounded in trace norm, and ‖Q_j/j‖₁ = 1 does not tend to 0, so trace-norm continuity is not enough.
  - Class elements are continuous from HS to operator norm, since ‖RUaU*‖ ≤ |R|·‖a‖_HS.
- **(5) Truncation compatibility.**
  - Q_j·f·Q_j is a fluctuation (its range is in D_0).
  - L(cQ_j)_k = (Rc)_k·UQ_jU* + j·(μc)_k.
  - UQ_jU* → 1 strongly, also for antiunitary U.
  - Boundedness of the first term forces μc = 0; the limit then forces Rc = Mc.
  - Class elements satisfy (Tr): ‖Q_jaQ_jx − ax‖ ≤ ‖a‖·‖Q_jx − x‖ + ‖(Q_j − 1)ax‖ → 0.
  - The item-206 example: L(cQ_j)_0 = c_0·Q_j + j·c_2, which diverges when c_2 ≠ 0.
- **(6) U_{α,n} covariance.**
  - L166 gives U·X_0·U^{-1} = X_0 + ℓα and U·X_1·U^{-1} = X_1 − ℓn, so s = ℓ(α, −n, 0, 0). This agrees with L1828.
  - T_c(X) = X gives U*X_kU = R_k^l·X_l + C_k, with C_k a real scalar that U fixes.
  - Then W·X·W* = X + Rs, while T(X + s) = X + Ms, so M = R on span(e_0, e_1).
  - At Y = X + a, μ cancels because Tr(VaV*) = Tr a, so μ stays free.
  - Class elements satisfy this extended covariance.

**Scripts:**
- I re-hashed the pack and all 7 hashes match the proposal.
- `verify210_r1.py` passed at the default (148/0) and at my off-default values: 70 7 11 (148), 15 2 3 (143, N = 2 as documented), 200 8 77 (148), 50 3 12345 (148).
- The corrected V4 threshold is sound:
  - err(j) ≥ j|c_2| − 2‖Rc‖ is the triangle inequality with ‖(UQ_jU* − 1)x‖ ≤ 2.
  - The slope bound |err(D)/D − |c_2|| ≤ 2‖Rc‖/D also follows.
  - The old check (err(D) vs err(4)) was indeed fragile for small c_2.
- `payload_kit.py selftest`: PASS, 23 controls fired.
- `make210_r1.py`: rc 0; guards CLEAN; all CTRLs fired; POST `ba5784…`.
- `test_pins_r1.py`: ALL PINS VERIFIED.
- `cert210_r1.py` (my run):
  - CERT PASS: 553 pages, 0 overfull boxes (max 0.000pt), 0 undefined, 0 multiply defined.
  - Each of the 11 probes occurs once; the closer count is 28 in the PDF and in the source.
  - The 6 negative probes are 0, and their controls fired.
  - git diff --check control fired; scratch removed.

**Independent POST.** I wrote my own splice script (scratchpad `post210b.py`). It reproduces:
- INS `b7e7dec9…`, 6,239 B: 30 CRLF, 0 bare LF, ends with a blank CRLF line.
- The anchor occurs exactly once, and is preceded by the item-209 closer plus CRLF CRLF.
- POST `ba5784804f16dcb4a10b632b8e3d17612fd2f32d`, 1,267,394 B.
- The closer count goes from 27 to 28.

**Hygiene:**
- Backslash survival: every occurrence of kappa (8), alpha (7), mathsf (19), operatorname (6), mapsto (3) and lvert/rvert (2/2) carries its backslash.
- No tabs or control bytes; ASCII only.
- No status tokens (OPEN, CLOSED, DERIVED, PROGRAMME, CRITICAL, Status:, Priority, Completion, breakthrough).
- No `\label` and no `\cite`. The only `\ref` is `def:rhoD` (defined at ch06 L133). Citecheck is not needed.

**No label change.**

## Findings
1. **Severity: major (framing).**
   - **Location:** payload line 23, "Hence compatibility with finite-rank truncation … lies in the class."
   - **Finding:** On the crucial question, (Tr) is not κ-exclusion by definition. It is a sequential (normality-type) continuity property that is meaningful for any real-linear L. It names no trace, scalar sector or finite-rank preservation, unlike the item-206 L1924 characterisation. So it is a natural, independent formulation. However, the package itself proves both directions inside (A)+(G)+(S): every class element is compatible, and compatibility implies κ = 0. So within the setting, (Tr) is exactly equivalent to κ = 0, and the package rewrites the remainder as an equivalent regularity input rather than weakening it. The payload leaves this implicit.
   - **Required action:** add one sentence stating the equivalence (see Corrected snippet). It follows from statements already in the payload and needs no new physics.
2. **Severity: minor (required).**
   - **Location:** payload line 13, "Two regularity properties that every element of the class has remove the shift on the full configuration space."
   - **Finding:** This is inaccurate. Norm continuity removes only μ; the M − R part survives it, as the proposal's own Decision 3 says.
   - **Required action:** reword (see snippet).
3. **Severity: minor (optional).**
   - **Location:** line 11, "The Hilbert–Schmidt fluctuations … carry only this action".
   - **Finding:** If μ ≠ 0, L does not map HS fluctuations into HS fluctuations, and μ·Tr is not even defined on HS operators that are not trace class. The sentence is correct only as a statement modulo constant shifts.
   - **Suggested action:** begin the sentence with "Modulo constant shifts, …".
4. **Severity: note (proposal text, not payload).**
   - **Finding:** Decision 1 and avenue 2 call (Tr) "the natural compatibility with the finite-N truncations". A naive large-N limit does not give (Tr). Finite-N covariant maps r·a + s_N·Tr(a)·1 with s_N·N → λ give μ = 0 but M = R + λ, which violates (Tr). This is a caution for the ledger and the planner, not a defect in the payload, which makes no such claim.

The pack, POST, cert, anchor and closer all check out (no mechanics findings).

## Scope of what is established
**Established identities (all within item 206's hypotheses, with w not split, C = 0 and no matter):**
- the exact 32-parameter description of κ under (A)+(G)+(S);
- T(Y + c′) = T(Y) + Mc′, and T agrees with T_c modulo constant shifts;
- the finite-N commutant result.

**Conditional (DERIVED as sub-lemmas):**
- HS or operator-norm continuity gives μ = 0;
- (Tr) gives κ = 0, and within the setting (Tr) is equivalent to κ = 0;
- U_{α,n} covariance gives M = R on e_0 and e_1.

**PROGRAMME-CONDITIONAL for Problem A.**

**Still open:**
- (Tr), continuity, and U_{α,n} covariance from the matrix model;
- the X_2 and X_3 columns of M, and μ, without regularity;
- (A), fullness, j_P, H_D, `ass:dictionary`, and the Missing step.

Problem A stays OPEN / CRITICAL PATH. This is not a breakthrough.

**Open avenues (ranked):**
1. **Translation quotient as the working configuration space.** It needs no hypothesis: check whether every downstream consumer of the symmetry class (j_P selection, flow vs H_D, the one-particle space) is insensitive to κ. If so, κ is harmless without needing (Tr).
2. **Affinity (A) from scaling or smoothness.** Every result in items 204-210 depends on it.
3. **(Tr), or HS-norm continuity, from a finite-N regularization.** Any such derivation must control s_N = o(1/N) (Finding 4). Norm continuity (μ = 0 only) is the more reachable half.
4. **The open avenues of review-209:** non-factorized B_kl for m ≥ 2, non-σ_I homomorphisms, and antilinear I.
5. **Further background symmetries to fix the X_2 and X_3 columns of M.** No covariance can fix μ, because the trace is invariant.
6. **Translation behaviour of the matter term.**

## Recommended disposition
Revise: apply the two snippet edits, regenerate SRC/INS/POST and re-run the cert (expect new hashes). I expect a short r2 to be acceptable.

## Corrected snippet
No new assumptions.
- **Line 13:** replace "Two regularity properties that every element of the class has remove the shift on the full configuration space." with:
  `Two regularity properties that every element of the class has constrain the shift on the full configuration space: the first removes \(\mu\), the second the whole shift.`
- **After line 23** (the sentence ending "…which is of the recorded form and lies in the class."), add:
  `Under the affinity and gauge-covariance properties and the kinetic action, compatibility with finite-rank truncation is therefore equivalent to \(\kappa=0\).`
- **Optional, line 11:** `Modulo constant shifts, which in the paragraph on quadratic fluctuations are zero directions that are not Hilbert--Schmidt, the Hilbert--Schmidt fluctuations carry only this action.`

Files: `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/210-a-rank4-affinity-kappa/proposal-r1.md`, `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/210-a-rank4-affinity-kappa/payload_src_r1.tex`, and my POST check script `C:/Users/redgi/AppData/Local/Temp/claude/s/770595257545/scratchpad/post210b.py`.

END OF REVIEW 210-r1
