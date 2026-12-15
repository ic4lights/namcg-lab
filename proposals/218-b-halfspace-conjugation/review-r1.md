VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M3 | FLAGS: PRIOR-CLAIM-ERROR | PROGRESS: first | OPEN: 0/1

## Verdict
The core results hold up. I re-derived the orientation lemma, the gauge-covariance selection of P_*, and the Dirac reflected-form positivity exactly, and all mechanics pass. One major scope correction is still needed: the claim "reduced density matrix … for the whole content" must be scoped for the gauge-sector factorisation, edge modes and the measure. Three minor corrections are also required. The package also exposes a tier error in integrated text: L2701, L2708, L2907 and L2748 assert unconditionally that ρ_D is built with P. I flag this as PRIOR-CLAIM-ERROR (M3) and route it as a separate replace-type correction.

## Source reading
- **Method:** digest plus targeted reads. This was not a full scan, and the ordinal-142 insertion does not require one (see finding N3).
- **Tree state:** HEAD 8a505a4. appH re-hashed to 30fc1acf7da877a93f1a4fdc0c39f9015a86a272 (1,325,185 B), which matches PRE. The `chapters/` tree is dirty only in appH (items 211-217), as expected.
- **Read in full:**
  - appH L2199-2210 (Problem B ledger label);
  - appH L2686-2760 (rotation-covariant directions, the reflection of the slice L2701-2710, DtN L2712-2723, the Gauss-law edge sector including "Pairing" L2748, the edge integral);
  - appH L2900-2944 (tail of 215, item 216 L2906-2926, item 217 L2928-2941, anchor L2943);
  - appH L4110-4114 and L4293-4303 (the recorded OS usages: the Krein/majorant reading and the Problem E N=2 RP failure);
  - ch17 Problem B header (L119-123);
  - bib entries OsterwalderSchrader1973 and OsterwalderSchrader1975;
  - ledger ## 217 (L6221-6250) and the precedent entries ## 177/178 (tier corrections flagged M3 PRIOR-CLAIM-ERROR);
  - review headers for 217-r1 and 217-r2;
  - MILESTONE.md.
- **Not re-read:** ch17 L640-735. I relied on the proposal's quote, which agrees with the L119-123 header I read.
- No files were unreadable.

## Claim under review
- **Claim:** of the pairings considered for the H_- half-space state, P_* (chart x²→−x², index X_1→−X_1) is selected as the conjugation. The selection comes from the recorded matrix gauge transformations (Lemma G), not from a matrix-algebra symmetry, which is excluded in 4d (Lemma O). At constant Θ̄ the two-point reflected forms are positive for P_*. Under a named input (I), the OS reconstruction, ρ_D built with P_* is the reduced density matrix, and this discharges the M1 condition left open by item 217.
- **Original target:** Problem B. Ledger label (appH L2202-2205), verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived." ch17: "CRITICAL PATH; OPEN."

## Checks performed

**Direct re-derivation (mine):**
1. **Lemma O (orientation).**
   - α([x,y]) gives MΘMᵀ = εΘ, with ε = +1, −1, −1, +1 for linear auto, antilinear auto, linear anti-auto and antilinear anti-auto respectively.
   - Pf(MΘMᵀ) = det M·Pf Θ, and Pf(−Θ) = (−1)ⁿPf Θ with n = 2. Hence det M = 1. In the Poisson limit, φ*ω = ±ω preserves ω∧ω.
   - If the map fixes the background X^a = x^a, then R·M = 1, so the chart part has det 1. A slice reflection (det −1) is therefore excluded.
   - 2d control: n = 1 gives Pf(−Θ) = −Pf Θ. Correct.
   - Remark: the obstruction holds whenever the chart dimension is divisible by 4, not only in 4d. The manuscript wording "four-dimensional" is accurate for the stated setting.
2. **Lemma G (gauge-covariance selection).**
   - The image of Θ∂λ is ΘN∂(λ∘P̄) with N = Θ⁻¹LΘ(x̄)P̄.
   - Curl at a point where ∂μ = 0: NH − (NH)ᵀ = 0 for all symmetric H. This forces N = c(x)·1. Then dc∧dμ = 0 for all μ, so dc = 0. Closed implies exact on the chart.
   - The converse is immediate. The "iff" therefore holds with c a nonzero constant.
   - Radial block: I computed by hand ΘP̄Θ⁻¹ on the (1,2) block as [[0,θ],[−θ,0]]·diag(1,−1)·[[0,−1/θ],[1/θ,0]] = diag(−1,1); the (3,4) block is the identity. So L = c·diag(−1,1,1,1) for every F and b.
   - Pullback reading: P_* = P̄* on A = ωᵀa requires ΘP₁Θ⁻¹ = P̄, which holds. P = R_π^(12)∘P̄*.
3. **What appH records about P-invariance.**
   - L2701 ("When the Euclidean action is invariant under P … In the block class … this holds … (exact)"), L2706 (the coupling of the connection operator) and L2909 ("coefficient fields of the background are invariant under P") all concern the gauge-fixed α = 1 Gaussian action.
   - No passage claims P-invariance of the gauge-invariant Maxwell part.
   - The payload sentence "the recorded invariance of the connection operator under P does not extend to its gauge-invariant part" is therefore accurate and contradicts nothing recorded.
4. **Dirac positivity (exact, by hand).**
   - S = (iγ·v)⁻¹ with v = Θp. The residue at p₂ = iω gives the coefficient C = (θ₁ωγ¹ − iγ·v_⊥)/(2ωθ₁²).
   - Γ_n = γ_μΘ^{μ2}/|dx²|_G = sgn(θ₁)γ¹, using G⁻¹ = ΘΘᵀ.
   - Γ_nC = (|θ₁|ω + H)/(2ωθ₁²), where H = −i·sgn·γ¹γ·v_⊥ is Hermitian and H² = |v_⊥|² = θ₁²ω².
   - The eigenvalues are therefore {0, 0, 1/|θ₁|, 1/|θ₁|}: PSD, matching F1.
   - γ₅Γ_nC: γ₅ commutes with H (even rank) and the trace vanishes, so it is Hermitian and indefinite.
   - γ²C contains the anti-Hermitian part θ₁ωγ²γ¹ with a real coefficient, so it is non-Hermitian.
5. **Field-strength positivity under P_*.**
   - G is diagonal at block Θ̄, so a diagonal rescaling commuting with x²→−x² maps the problem to the standard Maxwell field, whose gauge-invariant F correlators satisfy OS positivity.
   - G1 therefore follows from a standard result. The payload honestly labels it "numerical … exact at one rational point". That is acceptable.
6. **Lift selection versus item 217's lift-independence.**
   - There is no conflict. The doubled data involve the lift through conjugation S⁻¹KS and the sign σ, which agree for γ¹ and γ₅γ¹ (217).
   - The reflected two-point form involves a single factor of the lift, so it distinguishes them.
   - The payload uses (a) and (b) for the selection "up to c and the lift", and (c) only as a consistency check. This is coherent.

**Scripts re-run:**
- `sym218.py`: SYM218 PASS 48/48, rc = 0.
- `payload_kit selftest`: PASS, 23 controls fired.
- `make218_r1.py`:
  - all guards CLEAN, every CTRL fired, none DEAD;
  - PRE 30fc1acf… 1,325,185 B;
  - INS 41b01e1e… 8,913 B, CRLF = 17;
  - POST b88485a5ce66ad554c06a8b445611ac9fd109fb3, 1,334,098 B;
  - anchor at PRE L2943, payload at POST L2943-2959, closer 15→16.
- `test_pins_r1.py`: ALL PINS VERIFIED.
- `cert218_r1.py`:
  - CERT218-R1 PASS, rc = [0,0,0,0];
  - 0 undefined citations, 0 undefined references, 0 multiply defined;
  - Overfull hbox: 0 in total, 0 above 2pt;
  - 571 pages;
  - all 14 probes appear once; negative probes 0; diff-check control FIRED; scratch removed.

**Independent recomputation** (my own script in the scratchpad):
- SRC 3238addefc1b4069ce12d9ab6dce6b6d2a2a58cc, 8,895 B, 0 CR.
- INS 41b01e1e…, 8,913 B, 17 CRLF.
- The anchor occurs exactly once, at L2943, preceded by a blank line.
- POST b88485a5…, 1,334,098 B, byte-identical to `appH-spliced-r1.tex`.
- 409 backslashes counted via `bytes([92])`.
- 0 control bytes and 0 non-ASCII bytes.
- Closer count 15 → 16.
- Status tokens (Status:, CRITICAL PATH, DERIVED, \label) all 0.
- My ref regex failed because the heredoc stripped a backslash. The refs and cites were verified by the generator's kit guard and by the cert (0 undefined).

**Not verified:** whether OS 1973 (CMP 31) itself covers spinor fields. Citecheck was not required because no bib entry changed.

## Findings

**N1. Severity: major.**
- **Location:** payload, "Consequence for ρ_D", the sentence "\(\rho_D\) defined with \(P_\ast\) is the reduced density matrix of the state prepared by \(H_-\) for the whole content"; and the scope paragraph.
- **Finding:** in a gauge theory, input (I), with gauge-invariant probes, gives no tensor factorisation across Σ. A wedge reduced density matrix of the connection sector exists only with an extended space or centre choice. The manuscript records that choice as an input (L2738, electric centre). The P_*-doubled integral, with Dirichlet data on all a^μ identified across the slice, is the extended-space object. The ghosts are also not in the OS space. The scope paragraph omits "edge modes" and "the measure of the matrix integral", both of which items 216 and 217 list.
- **Reason:** "for the whole content" without this qualifier overstates what (I) yields.
- **Required action:** qualify the sentence and extend the scope (see Corrected snippet).

**N2. Severity: minor (required).**
- **Location:** both `\cite{OsterwalderSchrader1973}`.
- **Finding:** the reconstruction is attributed to OS 1973 alone. The 1973 reconstruction proof was completed in OS 1975, and the manuscript elsewhere (L4112, L4299, L6567) cites both.
- **Required action:** cite `OsterwalderSchrader1973,OsterwalderSchrader1975`, and update the generator's cite guard and the pins.

**N3. Severity: minor (required).**
- **Location:** "Suppose that the state space of the slice is the reconstruction … from the Euclidean Gaussian measure".
- **Finding:** off the background the measure is generically not P_*-invariant, so (I) is coherent only for the background measure, with the perturbed H_- state a vector in that space. The scope phrase "its positivity is not established … at first order in t" otherwise reads as if (I) concerned the perturbed measure.
- **Required action:** write "the Euclidean Gaussian measure of the background".

**N4. Severity: minor (recommended).**
- **Finding:** (I) is an emergent-chart reflection positivity. The ledger records RP failure of matrix measures under index reflections at finite N (L4293-4303, Problem E).
- **Reason:** without a pointer, the two can read as being in tension. Lemma O already shows that the slice reflection is not a matrix map.
- **Required action:** optionally add one clause in the scope: "it is not inherited from a reflection of the matrix integral, by the statement on the matrix algebra."

**P1. Severity: blocking for the follow-up, not for this payload. PRIOR-CLAIM-ERROR (tier), M3.**
- **Location:** integrated appH text.
  - L2701: "The reduced density matrix of the state prepared by the half-space \(x^2<0\) is the Gaussian integral over that half-space glued to its image under the reflection \(P\colon x^2\mapsto-x^2\) of the chart and the matrix index."
  - L2708: "so its reduced density matrix is the integral over the background doubled by \(P\)".
  - L2907: "\(\rho_D\) is the reduced density matrix on the wedge … with the reflection \(P\) of the chart and the matrix index".
  - L2748: "On the radial block class with the reflection \(P\) the reduced density matrix is the integral over the background and the statements above apply".
- **Finding:**
  - These sentences assert unconditionally that the conjugation is P. The integrated item-217 paragraph (L2931) records that "Which of \(P\) and \(P_\ast\) gives the conjugate of the state prepared by \(H_-\) is not derived here". The tier is therefore wrong unconditionally.
  - Under (I) the content is also wrong in the bosonic connection sector off rotation-invariant directions. Lemma G (exact) shows that P does not preserve gauge-invariant probes. Its doubled object equals the P_*-doubled one composed with the index-only rotation R_π^(12), which is not a background symmetry once c_{--} ≠ 0.
  - L2748 sits in a paragraph that keeps n_D Dirac fields. It is false for them by item 217's integrated result (the P-doubled Dirac data differ from the background at zeroth order).
- **Why this overrides earlier reviews:** 217-r1 and the ledger entry ## 217 judged these passages "bosonic-scoped, not a prior-claim error". This package removes that defence for the connection sector.
- **Precedent:** tier errors were flagged M3 PRIOR-CLAIM-ERROR in items 177, 178 and 183.
- **Required action:** a separate replace-type correction package with its own pins and a 3(c) full scan, since it changes definitional passages. The smallest correction is in the Corrected snippet. The rotation-invariant results (216 c_{--} = 0; the L2717-2719 area response, where ϖ is rotation-invariant) transfer to P_* via the integrated 216/217 identity, so their conclusions survive. The DtN comparisons at L2715 ("…the integral over the background is therefore not the reduced density matrix of the connection sector") were computed for P and for the chart alone, not for P_*. The correction must re-scope that sentence or leave it to avenue 1.

**Answers to the orchestrator's questions.**
- **(b)** The insertion is a conditional result stated alongside existing text. It does not modify a definition, and its relation to the P-built objects is stated under (I). It needs no 3(c) scan as an insert. The P1 correction package does.
- **(c)** No label change is implied. The payload has no status tokens, and B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Scope of what is established

**Exact (proved):**
- Lemma O, within its class: nondegenerate 4d Weyl algebra; (anti)linear (anti)automorphisms acting affinely, or (anti)Poisson diffeomorphisms; composed with O(D) index maps and gauge transformations.
- Lemma G on general Θ; P_* on the radial block class.
- The pullback reading.
- Maxwell part invariant under P_* only; α = 1 sum invariant under all three pairings (constant Θ̄).
- The Dirac reflected-form signs at constant Θ̄, two-point level.

**Standard-backed but labelled numerical:** field-strength PSD under P_*.

**Conditional on (I), ass:dictionary and ass:emergent-op; PROGRAMME-CONDITIONAL:**
- the conjugation is P_* up to c and the lift;
- ρ_D is the P_*-doubled integral, in the extended-space sense (after N1).

**Still open:** (I) itself; replica selection; stationarity; ass:EE. Problem B remains OPEN.

**Open avenues, ranked:**
1. Recompute the connection-sector conditions (L2704-2706) and the DtN comparisons (L2715-2717) with P_*. This is positive-aimed, uses only recorded inputs, and is needed for the P1 correction of L2715.
2. The P1 replace-type correction (L2701/2708/2907/2748), with a 3(c) scan.
3. Relax (I) toward the gauge-fixed Krein/majorant reading. That reading selects the chart-alone pairing, which L2721 already treats, so deciding between the OS and BRST-majorant readings of the half-space state is a real fork.
4. Replica selection at (6,2), gated on A.
5. P_* positivity on radial backgrounds at first order in t.
6. Locality assumption L.
7. (Lowest) Lemma O at finite N.

## Recommended disposition
Revise, then integrate as a ≤1-round fix.
- **Current pins:** PRE 30fc1acf…; SRC 3238adde… (8,895 B); INS 41b01e1e… (8,913 B, 17 CRLF); POST b88485a5… (1,334,098 B); anchor at PRE L2943; closer 15→16.
- The N1-N3 edits change SRC, INS and POST. Regenerate them, update the cite guard to allow the two OS keys, and re-certify.
- After ACCEPT, route P1 as an M3 correction package.

## Corrected snippet
No new physics or assumptions.

Consequence paragraph:
```latex
Suppose that the state space of the slice is the reconstruction of~\cite{OsterwalderSchrader1973,OsterwalderSchrader1975} from the Euclidean Gaussian measure of the background with a pairing of the class above.
...
\(\rho_D\) defined with \(P_\ast\) is the reduced density matrix of the state prepared by \(H_-\) for the whole content, in the sense of the doubled integral with the fields identified across the slice used in the preceding paragraphs.
```
In the positivity sentence, use `the positivity of~\cite{OsterwalderSchrader1973,OsterwalderSchrader1975}`.

Scope, after "…or Moyal corrections.":
```latex
The factorisation of the connection sector at \(\Sigma\), its edge modes and the measure of the matrix integral are not treated.
```

For the P1 follow-up (separate package), first sentence of L2701:
```latex
The reduced density matrix of the state prepared by the half-space \(x^2<0\) is taken here to be the Gaussian integral over that half-space glued to its image under the reflection \(P\colon x^2\mapsto-x^2\) of the chart and the matrix index; which pairing gives the conjugate of that state is treated in the paragraph on the conjugate of the half-space state.
```
L2708 and L2907 need the analogous "taken here to be" wording. L2748 needs "with the reflection \(P_\ast\)" or "of the bosonic sectors".

END OF REVIEW 218-r1
