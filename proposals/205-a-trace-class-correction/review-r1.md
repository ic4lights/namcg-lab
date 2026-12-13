VERDICT: ACCEPT | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: first | OPEN: 0/0

## Verdict
The integrated item-201 sentence calling the odd powers L_P^{2k+1} (k≥1) "trace class" is false, and so is its claim "|L_P| ~ 2Re(1/q)". The three in-place replacements are correct and minimal, change no conclusion and no label, and the splice and compile certificate reproduce exactly. I accept the package and uphold the prior-claim error.

## Source reading
Digest + targeted reads. This was not a full scan. The digest is dirty because of accepted integrations that are not yet committed, so I read the working-tree files directly. I checked the PRE pin myself: appH is sha1 `a109bed8cfac5b23981a67d14e9fbca768553c78`, 1,223,839 B, and it was unchanged after all runs.

Passages read in full:
- appH L14-18: Problem A ledger label.
- appH L1615-1629: definition of the regulated trace and the operator-sense uses of "trace class".
- appH L1760-1786: items 192 and 201, including the whole corrected paragraph L1776-1786.
- `scratch/gk204-scan/passB1-journal.md` L99-100: the origin finding (d)1.
- `MILESTONE.md` triggers.

I grepped all of `chapters/` for "trace class|trace-class". It occurs only in appH, at L176, 1615, 1621, 1628, 1629, 1780 and 1785. Every use other than L1780 and L1785 is a correct operator-sense statement.

Protocol 3(c) is not triggered: I checked that the three replacements touch no definition, assumption, scope statement or status passage. Protocol 3(a) is not due (it was discharged at 128; the next is 133). If the orchestrator treats this M3 verdict as starting a milestone digest under 3(b), a full scan is still owed before that digest. I did not perform it.

## Claim under review
The claim has three parts:
- **L1780:** replace "trace class" with "integrable functions, L_P^{2k+1} ∈ L^1(ℂ, d²q)", correct the asymptotic sign, add the reason the log singularities are integrable, and state explicitly that the odd powers are not trace class as multiplication operators.
- **L1783:** "not trace class" becomes "not even integrable functions".
- **L1785:** the result summary becomes "integrability, trace-class and involution behaviour".

The original target is the accuracy of the item-201 conditional paragraph inside Problem A. Problem A ledger, verbatim (appH L16-17): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." Chapter 17's critical-path set is A, B, C, D1, E, F, G-derived and N. The package changes none of these.

## Checks performed
**Re-derived independently before reading the proposal's argument:**
1. **"Trace class" is meant in the standard operator sense.**
   - L1621 defines the regulated trace in the operator sense: Λa must be trace class for every Hermitian Hilbert-Schmidt a.
   - L1777 sets 𝔎 = L²(ℂ, d²q) with Lebesgue measure, which is non-atomic.
   - L1780 itself speaks of "multiplication operators of 𝔎" and says they "break the exchange as multiplication operators".
   - Lemma: take disjoint sets E_n ⊂ {|w|>ε} of finite positive measure and normalized indicator vectors e_n. These are orthonormal, so they converge weakly to zero, yet ‖M_w e_n‖ ≥ ε. M_w is therefore not compact, and so neither trace class nor Hilbert-Schmidt.
   - L_P^3 is in any case unbounded near q = 0 and q = −1.
   - The old claim is false. It also contradicted L1629, which classes a trace-class multiplicity density as an imported regulator.
2. **L_P^{2k+1} is integrable.**
   - L_P = ln|1+1/q|². A sympy series in w = 1/q gives L_P = 2Re w − Re w² + …, i.e. 2Re(1/q) + O(|q|^{-2}).
   - At infinity, ∫|q|^{-p} d²q converges if and only if p > 2.
   - Near 0, |L_P| ≈ 2|ln|q||, and ∫ r|ln r|^p dr < ∞. The point −1 is the image of 0 under the measure-preserving map q ↦ −1−q.
   - My own numerics: annulus ratios 2.000 for p=1, 0.500 for p=3 and 0.0312 = 2^{-5} for p=7 (off-default). Disk integrals with p=7 converge at both singular points for ρ = 1e-6, 1e-10 and 1e-14.
   - Conclusion: L_P^{2k+1} ∈ L^1 for k ≥ 1, and L_P ∉ L^1.
3. **The L1783 objects are not integrable.** The flow multipliers have |e^{itL_P}| = 1. The resolvents (L_P − z)^{-1} tend to −1/z ≠ 0 at infinity. The indicator of the half-plane 𝔎_> has infinite area. The pack's annulus ratios of ≈4 (pure area growth) at t = 1.3 and z = 0.7 + 0.9i agree.
4. **The paragraph's conclusions do not depend on the old claim.** L1782 uses only "odd integrable f" and the measure-preserving involution. L1784 never used trace class.
5. **The sign error is real.** 2Re(1/q) takes both signs, so it cannot be asymptotic to |L_P|.

**Pack re-run (all with `python -B`):**
- `payload_kit selftest`: SELFTEST PASS, 23 controls fired.
- `test_pins_r1`: 15 PASS / 0 FAIL.
- `verify205_r1`: 17 PASS / 0 FAIL. Values match the pack: m_> = 30.979639 = −m_<, and disk0 for p=3 is 13.278457.
- `make205_r1`: 40 CTRL-FIRED, 0 DEAD, MAKE PASS. Escape-survival multiset equals the pin.
- `cert205_r1` (out of repo): rc = [0,0,0,0]; 0 undefined references; Overfull hbox total 0, 0 above 2pt; 541 pages (baseline 541); 4/4 presence probes; 3/3 absence probes = 0; `git diff --check` clean with the trailing-space control FIRED; CERT205 PASS.

**My own replacement splice** (I typed the OLD/NEW bytes from the proposal text myself):

| Pair | Lengths (B) | OLD count in PRE | NEW count in PRE |
|---|---|---|---|
| 1 | 200 → 501 | 1 | 0 |
| 2 | 99 → 113 | 1 | 0 |
| 3 | 47 → 62 | 1 | 0 |

- POST is `4d65cdfa1000ea3c888b2863c7e5e9cd53739d12`, 1,224,169 B, with 6219/6219 CRLF and no bare LF.
- Only lines [1780, 1783, 1785] change, and the result is byte-identical to the pack's `appH-spliced-r1.tex`.
- Backslashes survive: the `\mathsf` count rises by exactly 4.

**Not applicable:** no citations or bib entries were added, so citecheck was not needed.

## Findings
1. **Severity: minor (optional, non-blocking).**
   - **Location:** NEW1, "\(\mathsf L_{\mathrm P}\sim2\operatorname{Re}(1/\mathsf q)\)".
   - **Finding:** As a strict ratio asymptotic this fails on the imaginary axis. There Re(1/q) = 0 while L_P ≈ 1/y² (L_P(50i) = 4.0e-4).
   - **Reason:** The sentence goes on to say "decays like |q|^{-1}", so the phrase reads as leading-order behaviour, and the |q|^{-1} bound it relies on is true. It is strictly more accurate than the old text.
   - **Required action:** none. A later wording pass could use "L_P = 2Re(1/q) + O(|q|^{-2})" if line width allows.
2. **Severity: minor (pre-existing, outside the payload; follow-up).**
   - **Location:** appH L1779, "breaking this invariance requires a kernel mixing the two tensor factors".
   - **Finding:** A product kernel A⊗B, with A Hilbert-Schmidt on ℋ and B a non-multiplication Hilbert-Schmidt operator on 𝔎, fails to commute with the multiplications and so breaks the invariance without coupling the factors. Under the L1626 equivalence, the correct condition is a kernel whose 𝔎-action is not a multiplication.
   - **Required action:** none in this package; the correction should stay minimal. The researcher's planned avenue-1 package (a non-multiplication Hilbert-Schmidt operator on 𝔎) should amend this clause.
3. **Severity: record only.**
   - **Location:** reports only. `reports/ledger.md` L5454, L5480 and L5519, and `reports/graph/frontier.yaml` L21, L34, L366, L2055 and L2089.
   - **Finding:** These still say "trace-class regulator EXISTS".
   - **Required action:** none in the manuscript. The single writer should correct them as the proposal suggests.

## Scope of what is established
- **Proved:**
  - No nonzero multiplication operator on 𝔎 is compact, so none is trace class or Hilbert-Schmidt.
  - L_P^{2k+1} ∈ L^1(ℂ, d²q) for k ≥ 1, and L_P ∉ L^1.
  - The flow multipliers, resolvents and 𝔎_> projection are not integrable.
  - The item-201 conclusions (no selection, mass symmetry, Apollonius remark, the bounded negative at L1784) are unchanged.
- **Classification:** this is a correction of an integrated claim. It derives nothing for Problem A, which stays OPEN, CRITICAL PATH, PROGRAMME CONDITIONAL. No label changes.
- **Confirmed not in the payload:** the fork observation that every nonzero admissible regulator is Hilbert-Schmidt, so every family-invariant admissible regulator is 0 and every nonzero one breaks family invariance. As an avenue it is plausible:
  - Λa ∈ S₁ for all a ∈ S₂ makes Λ Hilbert-Schmidt, via the closed graph theorem and S₂-duality, at least for bounded Λ. Domain issues for unbounded Λ need care.
  - Operators commuting with 1⊗L^∞(𝔎) are decomposable, and nonzero decomposable operators over a non-atomic measure are not compact.

  It needs its own package with full proof, and it would sharpen L1779 and L1784.
- **Ranked open avenues:**
  1. A matrix-determined non-multiplication Hilbert-Schmidt operator on 𝔎, for example a heat kernel or resolvent of a recorded 𝔎-side operator, if one is recorded. Test whether its 𝔎_>-weight is strictly positive and is not supplied by definition.
  2. A coupled kernel built from the transport 𝒴 with a matrix-intrinsic cutoff.

  Extending the no-selection result to invariant admissible kernels is vacuous and should not be pursued.

## Recommended disposition
Integrate as-is:
- **PRE:** sha1 `a109bed8cfac5b23981a67d14e9fbca768553c78`, 1,224,839 B is wrong; it is 1,223,839 B.
- **POST:** sha1 `4d65cdfa1000ea3c888b2863c7e5e9cd53739d12`, 1,224,169 B (+330), CRLF preserved, changed lines exactly 1780, 1783 and 1785.

Accepted strings (sha1 prefixes, OLD → NEW):

| Pair | OLD | NEW |
|---|---|---|
| 1 | 6bf6020cc8dd | 67e0b8074770 |
| 2 | ae426396b369 | a2aa0a43554f |
| 3 | 05fd4fcf1bb6 | 457a45ecebb6 |

Their exact bytes are those in `make205_r1.py` and `splice-r1.txt` in `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/205-a-trace-class-correction/`. If PRE has moved by integration time, re-anchor on the exactly-once OLD strings.

## Corrected snippet
None required.

END OF REVIEW 205-r1
