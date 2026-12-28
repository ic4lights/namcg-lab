VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/1

## Verdict
I re-derived every exact claim by hand and they hold. Both packs reproduce byte-for-byte, the splice, hashes and certificate match, and my own high-precision code at off-default parameters confirms the q = 0 negativity and the q ≠ 0 positivity. One payload sentence is false as written: the lattice Green-function asymptotic holds only for κ₁₂ = κ₃₄ = 1, but the paragraph allows any weights. Two small completeness and wording fixes are also needed.

## Source reading
- **Mode:** digest plus targeted reads. This is not a full scan, and none is required: this is not a 5th item, not a milestone, and no definition, assumption, scope or status passage changes. The dirty `chapters/` tree is expected (uncommitted integrations).
- **Pins re-hashed directly** (the digest check is vacuous on this tree): appH `bbe1824ddc10b4cbc24a05b9b845af2fa997821b` / 1754872 (= PRE), at start and again after the certificate; bib `6a035774…` / 46513 (unchanged).
- **Read in full:**
  - appH L15–24 (Problem A ledger label);
  - appH L3111–3276: the paragraphs of items 217, 219 and 220, and A's Missing step;
  - ch17 L715–723 (completion criterion, Problem A item);
  - ch03 L139–186 (eq:Smatrix, S_matter, matter fields);
  - ledger "## 219", the 307 STALLED record, "## 220";
  - first lines and envelope findings of the 307 r1–r3, 308 r1–r3 and 306 r2 reviews.
- **Package:** proposal-r1.md, notes.md, verify_309.py, mpcheck.py, scanall/scanq0/scansmallq.py, make_payload_r1.py, the payload source and CRLF payload, cert-r1.log.
- **Unreadable files:** none.

## Claim under review
- **Claim.** Item 220's avenue (1): the m = 0 case with a consistent finite-N regulator (odd-N clock-and-shift torus). It has four parts:
  1. Exact: the closed form M_N = (2g²/N²)(G_N(0) − G_N(p)), so D_N ≥ Λ > 0 and the x₊ pole is gone at every q. Also exact: the sum rule and Gaussian-order positivity.
  2. Exact: a continuum interlacing lemma for finite Stieltjes sums, and a heat-kernel counterexample.
  3. Standard asymptotics: planar dominance and a contact-term limit at fixed θ₁ and g²N²; the counterterm brings back the x₊ window.
  4. Numerical, on the computed families: PSD at every q ≠ 0; at q = 0, negative on some families with N ≥ 19.
- **Original target.** Problem A: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." The target is Assumption~\ref{ass:dictionary} derived, or the critical-path chains re-derived without it. This package works on route (b), sub-problem 2: item 217's input (i) beyond the Gaussian order.
- **Critical-path set** (re-derived from ch17 and the ledger): A, B, C, D1, E, F, G-derived, N. No discrepancy.

## Checks performed

**Direct re-derivation (by hand):**
- **(a) Matrix identities.** With CS = ωSC: C^{k₁}S^{k₂}·C^{p₁}S^{p₂}·S^{−k₂}C^{−k₁} = ω^{k₁p₂−k₂p₁}·(same e_p) ✓. Parity maps e_k to e_{−k}. Translations in Z_N are generated for odd N. So the π-rotation about an edge site is inner ✓.
- **(b) Closed form for M_N.**
  - [e_k,[e_{−k},e_p]] = (2 − ω^σ − ω^{−σ})e_p ✓.
  - For a real field, E|a_k|² = g²/(N²Λ(k)), using ‖e_k‖² = N² ✓.
  - The relabelling y = (−k₂,k₁,−k₄,k₃) gives σ = p·y, and Λ(y) = Λ(k) needs equal weights within each pair ✓.
  - Hence M_N = (2g²/N²)(G(0) − G(p)) ✓. For p ≠ 0 pick y = e_μ with p_μ ≠ 0; then M_N > 0 ✓.
  - The sum rule follows from 1 − cos = 2sin², summed with weights κ_μ, which gives Λ/2. Its isotropic split needs κ₁₂ = κ₃₄, and the payload states this ✓.
- **(c) Gaussian order.** The ring propagator at A > 0 is ∝ (x^r + x^{N−r}), and both terms give rank-one PSD Hankels. At A = 0: Σ_{p≠0} cos(2πpr/N)/(4sin²(πp/N)) = (N²−1)/12 − r(N−r)/2. On mean-zero data the constant and the s, t, s², t² terms drop out, leaving |Σ s f_s|² ≥ 0 ✓.
- **(d) Interlacing.**
  - D′ > 0.
  - D tends to +∞ to the left of each pole and to −∞ to its right; D → −∞ as z → −∞; D → +∞ as z → +∞.
  - D(0) = θ₂²|q|² + 2ε(C(0) − C(|q|²)) > 0 needs q ≠ 0.
  - This gives K + 1 real zeros, which equals the numerator degree, so all zeros are real, simple and < 0. Residues 1/D′ > 0, giving a positive K₀ sum ✓.
  - Hypotheses: finitely many ρ_j, t_j > 0; m = μ = 0; coincident value C(0); q ≠ 0.
- **(e) Heat-kernel counterexample.**
  - h = a − (1 − e^{−as})/s ≥ 0, since 1 − e^{−x} ≤ x.
  - g(w) = P₂(w) + 2εe^{−aw}, with P₂ = θ₁²w² + ((θ₂² − θ₁²)|q|² + 2εa)w − 2ε, so g(0) = 0.
  - Hadamard: an order-1 function with finitely many zeros has the form Re^{bw}. The cases b = 0, b = −a and other b each contradict P₂ ≠ 0 by linear independence ✓.
  - g‴ = −2εa³e^{−aw} ≠ 0, so g has at most 3 real zeros.
  - A nonreal zero of g is a zero of D off (−∞,0]. By the identity theorem, item 220's positive-measure transform (analytic off (−∞,0]) would equal 1/D, which is impossible ✓.

**Scripts:**
- `verify_309.py` default: 46/46, CTRL 8/8. Off-default: 38/38, CTRL 6/6. Both outputs are identical to the pack files.
- Generator re-run: output identical to `make_payload_r1.out`, 47 CTRL-FIRED, 0 DEAD.
- `payload_kit.py selftest`: PASS (23 controls).
- Independent splice at the full anchor (1 occurrence):
  - INS `a30dafd6bc2e5d39f18748b18ff659209323e1f9` / 8406, CRLF = 41, no bare LF, ASCII only.
  - POST `41eef76f4e9408abff81ffec12f71431342f57fe` / 1763278 ✓.
  - The proposal's latex block is byte-identical to `payload_src_appH_r1.tex`.
- Certificate re-run: rc [0,0,0,0], 0 undefined, 0 overfull (max 0 pt), 698 pp, control FIRED, CERT PASS. appH and bib re-hash to PRE afterwards.

**My own code** (scratchpad `gk309.py`: a different G reduction and an orthonormal Helmert mean-zero basis):

| Family | q = 0 (min/max eigenvalue) | q ≠ 0 |
|---|---|---|
| N = 19, E = 10, κ = (1,1) | −2.376e-10, identical at dps 40 and 70 | (0,1), (1,1), (9,9) positive |
| N = 23, E = 7, κ = (1, 0.5) | −1.37e-9 | positive |
| N = 21, E = 30, κ = (1.2, 0.8) | −5.9e-11 | positive |

- The recommended `scanall.py 31 4 0.9 50`: q = 0 gives −3.85e-9; all 135 q ≠ 0 are positive (worst 8.6e-25).
- Gaussian-J tooth: it also fails at q ≠ 0 (N = 11, 13, 15; −1.8e-2 … −2.4e-2), so the "not from M_N ≥ 0 alone" sentence also covers the q ≠ 0 positivity.
- Anisotropic Green function at N = 41: G_N(p)/N⁴·4π²κ₁₂κ₃₄Σ_μ p_μ²/κ_μ is O(1) and κ-independent, but the payload's bare 1/(4π²|p|²) form is off by factors of 2 to 4 at κ = (1, 0.5) and (2, 2) (finding M1).
- Data truncated away from the antipode: the q = 0 negativity disappears at N = 19 (dropping one site) and at N = 31 (dropping 7 sites; it persists when dropping 4). At N = 23, 25 and 31 it persists for small cuts. See finding m3.

**Literature:** the payload cites nothing new. MVS and AMNS appear in the proposal only and were not re-fetched, so they are not independently verified by me, and nothing rests on them. Hadamard's factorisation theorem is a textbook result.

## Findings

**M1. Severity: major.**
- **Location:** payload, the sentence beginning "For \(1\ll\lvert p\rvert\ll N\) the function \(G_N(p)/N^4\) approaches \(1/(4\pi^2\lvert p\rvert^2)\)".
- **Finding:** the paragraph allows any κ₁₂, κ₃₄ > 0, but the limit 1/(4π²|p|²) holds only at κ₁₂ = κ₃₄ = 1. In general it is 1/(4π²κ₁₂κ₃₄Σ_μ p_μ²/κ_μ), which I checked numerically. The comparison with item 220's |p|² also needs a κ ↔ θ identification that the payload does not state. The pack's H checks use κ = (1,1) only.
- **Required action:** restrict the sentence to κ₁₂ = κ₃₄ = 1 (snippet below), update the `\kappa` token pin (14 → 16), and regenerate and re-certify. The order-of-magnitude statements that follow hold for all κ and can stay.

**m1. Severity: minor.**
- **Location:** the interlacing sentence ("…and also to the left of all of them, and is positive at \(z=0\); its zeros are therefore real…").
- **Finding:** the sentence omits the interval to the right of the largest pole and the degree count. Without them, "therefore real" does not follow as written.
- **Required action:** apply the snippet below.

**m2. Severity: minor.**
- **Location:** "At fixed coupling the planar part therefore dominates".
- **Finding:** "fixed coupling" is ambiguous between g_YM fixed and g²N² fixed. The scaling hypothesis is g²N² fixed (the proposal's H4).
- **Required action:** apply the snippet below.

**m3. Severity: minor, no payload change required.**
- **Location:** the interpretation of the q = 0 failure (proposal headline, ledger).
- **Finding:** the payload's data class (sites 1 ≤ s ≤ (N−1)/2) is stated exactly, so its sentence is literally true. My truncation tests show the q = 0 negativity needs data reaching toward the antipodal part of the half-ring: it vanishes at N = 19 when one site is dropped, and at N = 31 when 7 are dropped. That points to a finite-volume character.
- **Required action:** in the ledger entry and the fork list, record the relaxation "data supported away from the antipodal line". Present it as observed on the cases computed, not as a claim. Do not describe the q = 0 failure as an infrared obstruction comparable to item 220's x₊ window.

**Honesty checks passed:**
- No class-wide envelope is stated, and the 307 lesson is respected. "On the families computed" is explicit, and the payload has no decimals.
- "Positivity survives only trivially" appears in the proposal only. The payload's contact-term sentence is honestly scoped under "the asymptotic statements in N use the standard asymptotics of the lattice Green function, checked numerically". The 4D lattice Green function at the origin (W₄ ≈ 0.1549) and the 1/(4π²r²) tail are standard.
- "Replaced by the single sector q = 0" is an honest reading on these families: the pole absence is exact, and the q ≠ 0 positivity is labelled numerical.
- The closer, the tiering and the title are consistent with items 217–220.
- No stale text: item 220's "a consistent regularisation of c and C_v is not given" remains true of that paragraph, and the new paragraph follows it directly.
- Right margin: 0 overfull.

## Scope of what is established

**DERIVED within the class** (constant block, two scalars outside the connection sector, m = 0, one loop with the v contraction, chaos 1, odd-N clock-and-shift regularisation of S₂):
- the closed form for M_N, with M_N ≥ 0 and D_N ≥ Λ > 0, so no tachyon at any q;
- the sum rule;
- Gaussian-order time-zero positivity at finite N;
- the continuum interlacing lemma (finite positive Stieltjes sums with the coincident value C(0), q ≠ 0);
- the heat-kernel no-go (every q ≠ 0, every ε > 0).

**Numerical on the computed families only:**
- positivity at q ≠ 0 for g > 0;
- negativity at q = 0 for some families with N ≥ 19;
- failure of the FILS and full x¹-reflection routes;
- the teeth.

**Asymptotic (standard, checked numerically):** planar dominance, a mass ∝ N^{1/2}, and the counterterm bringing back the x₊ window, under H4 (fixed θ₁ and g²N²).

**Status.** Item 217's input (i) beyond the Gaussian order remains an input. Problem A stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL. This is a bounded advance that redirects the target to the planar part; it is not a breakthrough.

**Relaxations, ranked:**
1. **(H1) Field content.** The one-loop contributions of the S_matter fermions and of the connection/ghost sector on the same torus. This is gated on S_matter's field content, which eq:Smatrix leaves unspecified (ch03 L155, L182–186), so routing it as gated is correct. The transferable input is the per-loop closed form (2g²/N²)(G(0) − G(p)) and the trace exclusion. Fermion cancellation is unverified lore and must not be asserted.
2. **(H2) Self-consistent finite-N gap equation.** Does it change the regulator class or the planar scaling?
3. **(H4) Other scalings of g²N² with N.** These give a nontrivial but mass-only limit.
4. **(H3) Chaos 2 with a consistent c.**
5. **(H7) Data away from the antipodal line,** or a continuum q → 0 through q ≠ 0. This would test whether the q = 0 failure is finite-volume (see m3).
6. **Listed only:** a proof of finite-N positivity at q ≠ 0.

## Recommended disposition
Revise: apply the three snippets below verbatim, update the `\kappa` pin to 16, regenerate, re-certify and re-pin INS and POST, and add the m3 note to the fork list. A short r2 limited to these changes should be acceptable.

## Corrected snippet
No extra assumptions are needed.

1. Replace
```
For \(1\ll\lvert p\rvert\ll N\) the function
```
with
```
For \(\kappa_{12}=\kappa_{34}=1\) and \(1\ll\lvert p\rvert\ll N\) the function
```

2. Replace
```
increases from \(-\infty\) to \(+\infty\) between consecutive poles \(z=-\lvert q\rvert^2-t_j\), and also to the left of all of them, and is positive at \(z=0\); its zeros are therefore real, simple and negative and interlace with the poles,
```
with
```
increases from \(-\infty\) to \(+\infty\) between consecutive poles \(z=-\lvert q\rvert^2-t_j\), to the left of all of them and to the right of all of them, and is positive at \(z=0\); since \(D\) times the product of the factors \(z+\lvert q\rvert^2+t_j\) is a polynomial of degree one more than the number of poles, its zeros are real, simple and negative and interlace with the poles,
```

3. Replace
```
At fixed coupling the planar part therefore dominates
```
with
```
At fixed \(g_{\mathrm{YM}}^2N^2\) the planar part therefore dominates
```

Files:
- Review journal: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\309-a-massless-finite-n-positivity\review-journal-r1.md`
- My independent check: `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk309.py`
- Truncation variant: `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk309c.py`
- Tooth and anisotropy check: `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk309b.py`
