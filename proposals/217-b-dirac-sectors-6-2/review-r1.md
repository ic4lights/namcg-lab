VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/1

## Verdict
The mathematics checks out: the bounded no-go for P, the uniqueness of P_*, lift independence, the Dirac version of the lemma and the graded inversion count all hold, and the mechanics pass. One major wording issue blocks a bare ACCEPT. The package proves that P_* is the only pairing with chart part x²→−x² that is a symmetry of the background. It does not prove that P_* gives the conjugate (bra) of the half-space state. "ρ_D defined with P_*" is therefore a new conditional construction, and it has to be labelled as one.

## Source reading
- **Method:** digest plus targeted reads. No full scan was done; none is due (ordinal 141 is not a 3(a) ordinal, and see scope question (b) below).
- **appH hash:** re-hashed `a3865d5627f1a11570622a5d6f652ca6f6ad0bd4`, 1,317,914 B. This equals PRE. HEAD is 8a505a4. The only dirty chapters file is appH (items 211-216, expected).
- **appH read in full:**
  - L2199-2238: Problem B ledger label and Missing step.
  - L2344-2356: fermionic content, Dirac gluings, character.
  - L2406, L2412, L2415-2429: E_δ and Ω_δ (𝒥→½γ^{12}), the three replicas, Dirac weights.
  - L2605-2632: algebra replica and the Dirac fields on it.
  - L2660-2670: block-class paragraph, which is bosonic with n_D=0.
  - L2686-2760: rotation-covariant directions, P, DtN, the doubled-data ρ_D, Gauss law, the "Pairing" sentence.
  - L2761-2929: items 211-216 and the anchor.
- **ch17:** L119-137 (Problem B) and L668-735 (gating and criterion).
- **ledger:** ## 215 and ## 216.
- **review:** 216-r2, open avenues and scope.
- **Labels:** ass:dictionary (ch03:346), ass:emergent-op (ch08:288) and ass:EE (ch06:71) are each defined once.
- **Grep:** every `reflection \(P`, `under \(P\)`, `doubled data` and `glued to its image` site in chapters/ falls in L2690-2926.

## Claim under review
In the Poisson limit, at Gaussian order, one loop, α=1, on radial block backgrounds, to first order in t, with Yukawa couplings dropped:

1. **No-go.** The recorded P maps the Dirac background kernel to the kernel of the opposite orientation, for every spinor lift. So the P-doubled Dirac data differ from the background at zeroth order.
2. **P_*.** The pairing P_* = (chart x²→−x², matrix X_1→−X_1) is unique and preserves every coefficient field.
3. **Lifts.** The doubled data do not depend on the lift.
4. **Lemma and H1.** The item-216 lemma extends to the whole content with P_*. H1 is derived along rotation-invariant directions for every n_D. At (6,2), −4Y/24π is the log response of the P_*-built fixed-state replica, given H2.
5. **Inversion count.** Under L, the normalised (−,−) combination has no Λ_UV² term and no log term for every n_D.

**Target.** Problem B, verbatim from the ledger (appH L2203-2205): "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived." ch17 L121 gives "CRITICAL PATH; OPEN." The closure requirements are at ch17 L133-137 and L708-711. The B/A gating is at ch17 L675-677. The critical path is A, B, C, D1, E, F, G-derived and N, unchanged. There is no discrepancy between ch17 and the ledger.

## Checks performed
**Reproduction pack, re-run by me:**
- `sym217.py`: SYM217 PASS 61/61, exit 0, about 90 s.
- `lattice217.py` at the default seed: LATTICE217 seed 217 PASS 48/48.
- `lattice217.py` at my own off-default seed 55123: PASS 48/48.
  - T3: P breaks the kernel with max diff 1.48, and R_n changes by 8.39.
  - T2 (monodromy i) fires; T4 fires.
- `make217_r1`: guards CLEAN, all controls fired, POST caadd596….
- `test_pins_r1`: ALL PINS VERIFIED.
- `cert217_r1`: CERT217-R1 PASS.
  - pdflatex, bibtex, pdflatex, pdflatex: rc all 0.
  - 0 undefined, 0 multiply defined.
  - Overfull >2pt: 0 (max 0.000pt). 569 pp.
  - The diff-check control fired. 15 closers in both PDF and source.
- `payload_kit selftest`: PASS (23 controls).

**Script hashes:**

| Script | sha1 prefix | Matches pack |
|---|---|---|
| sym217.py | ba0628a7 | yes |
| lattice217.py | f1bf392a | yes |
| make217_r1.py | cb728c00 | yes |
| test_pins_r1.py | cb71d28d | yes |
| cert217_r1.py | 75c30781 | yes |
| edit217_r1.py | 2287ce3f | yes |

**Independent recomputation** (my own Python, byte-level):

| Item | Value |
|---|---|
| SRC | 0564cee3e05dfee40573a2fb703f570b29be1885, 6,798 B |
| INS | 0f1b05ed2ab9b6b07977a3edcdf0dd7d0afc53a3, 6,814 B, 15 CRLF including the trailing blank line |
| Anchor | the two-line anchor occurs exactly once, at PRE L2928 |
| POST | `pre[:i]+INS+pre[i:]` = caadd596a9057e74d1f67f61e896b94e393c27ee, 1,324,728 B, byte-identical to appH-spliced-r1.tex |
| Closer "Problem~B remains open and PROGRAMME CONDITIONAL." | 14 → 15 |
| Backslashes (counted with bytes([92])) | 328 in SRC, 328 in INS; `\rho`, `\gamma`, `\epsilon` survive |
| Control bytes | 0 |
| Lone LF or CR | 0 |
| Status tokens, `\label`, `\cite`, process language | none |
| Refs | ass:dictionary, ass:emergent-op, ass:EE, all resolving |

**Independent re-derivation** (`C:/Users/redgi/AppData/Local/Temp/claude/s/770595257545/scratchpad/gk/chk.py`: explicit Euclidean Cl(4), block Θ̄ with θ₁=0.7, θ₂=−1.3):
- **(1) No-go.** P_2ΘP_2 flips Θ^12. Under both Clifford lifts of P (σ=±1), the transformed kernel is not the background and equals the reversed-orientation kernel. By hand: the bosonic and O_f fields contain Θ^12 only as Θ^12·∂Θ^12. Θ^12·∂Θ^34 cross terms vanish because the variables separate, so these fields are P-even. Confirmed by sym217 E.
- **(2) Uniqueness of P_*.** I solved for a general 4×4 spinor map S with chart reflection P_2, without assuming a Clifford lift. The solution space is one-dimensional for each σ, and it is a lift of P_1, never of P_2. ΘP_2Θ^{-1} = diag(−1,1,1,1). Since P_* fixes Θ as a mixed tensor, every covariantly built bosonic coefficient field is invariant as well.
- **(3) Lifts.** γ^1 has σ=−1 and γ_5γ^1 has σ=+1, with the kernel map σS^{-1}XS. The two lifts agree on rank 1 and rank 3 and disagree on 1, γ_5 and γ^{12}. This does not depend on dropping the mass or Yukawa terms in the recorded class: the kernel there has no even-rank term on the background or along the directions. In the 10d embedding, the Yukawa coupling Γ^{4+i} is odd in Cl(10), so lift independence persists there under the paired 10d lift. The 4d "teeth" sentence is a statement about 4d terms only (see m2).
- **(5) Gluings.** −e^{2πinσ} = (−1)^{n+1} for both σ=±½ at integer n. This is scalar and equals its own inverse, so the orientation reversal by P_* is harmless. Ω_δ = 2π(1−n)·½γ^{12}δ_Σ matches appH L2421. Ad(γ_5γ^1)γ^{12} = −γ^{12}, and the normal 12-component also flips, so Ω_δ is invariant. I, with lift γ_5 and σ=+1, sends γD to +γD.
- **(7) Inversion count.** B^b has one free index, rank 2 and dimension 1+k, so its parity is (−1)^{1+k}, which matches its dimension. The kernel has value parity +1 and dimension 0. Ω_δ is even. The count is correct as stated.

No citations are added, so citecheck does not apply.

## Findings
**M1 (major): P_* is a unique background symmetry, not a derived conjugation.**
- **Location:** proposal Decisions §1 ("P_* is derived rather than chosen"); payload, the *Orientation* and *Gluings* sub-paragraphs.
- **Finding:** What is derived is a uniqueness statement. P_* is the only pairing with chart part x²→−x² that is a symmetry of the background Dirac kernel. That ρ_D, the reduced density matrix of the state prepared by H_−, *is* the P_*-glued object is a further input: it assumes that the conjugation of that state acts as a background symmetry, a reflection-positivity-type condition. If the conjugation were the recorded P, the P_*-glued object would be the transition-type object instead.
- **Two distinct objects for bosons.** In the bosonic sectors both P and P_* are background symmetries. They differ by the fibre-only rotation R_π^{(12)}. Along general directions they define different doubled-data objects, and appH L2701 records the P version as "the reduced density matrix". They coincide along rotation-invariant directions, where c_{--}=0 for either pairing.
- **Effect on the result:** item 216 rested on the recorded P definition. This item rests on a new definition, P_*, for the content with Dirac fields. Neither pairing is derived from the matrix theory. The payload's own phrase "ρ_D defined with P_*" is accurate, but nothing tells the reader that this choice is a condition.
- **Required action:** add the one sentence given in the corrected snippet below. In the proposal and the ledger ## 217 entry, replace "derived rather than chosen" with "forced among background symmetries with chart part x²→−x²; its identification with the conjugation of the half-space state is not derived."

**m1 (minor): "three recorded gluings".**
- **Location:** payload, "applies to the Dirac part with each of the three recorded gluings".
- **Finding:** there are two Dirac gluings (antiperiodic and periodic) and three replicas; the completed replica is the periodic gluing plus deltas (appH L2429).
- **Required action:** write "in each of the three recorded replicas".

**m2 (minor): the Yukawa remark is a 4d statement.**
- **Location:** "A Dirac mass, or a Yukawa-type term γ_5φ, would make the data depend on the lift."
- **Finding:** this holds in Cl(4). In Cl(10) the Yukawa term is odd and the paired lift keeps the data lift-independent.
- **Suggested action (optional):** "…in the four-dimensional Clifford algebra…". The inversion-count sentence about γ_5φ is correct as written.

**m3 (minor, existing prose, tier audit): "Pairing" sentence at appH L2748.**
- **Finding:** the sentence reads "On the radial block class with the reflection P the reduced density matrix is the integral over the background and the statements above apply." It sits in a paragraph whose setting carries n_D (L2726). Read as covering the full content, it is false for n_D>0 by the new no-go. In context it concerns the connection sector (edge charges, "the doubled coefficients of the connection operator"), so I do not flag it as PRIOR-CLAIM-ERROR.
- **Recommended action:** a one-phrase scope repair, "the reduced density matrix of the bosonic sectors", either bundled into r2 as a second byte-safe edit with its own pins or recorded for a later item.

**Answers to the three scope questions:**
- **(a) No PRIOR-CLAIM-ERROR.** L2701, L2717 and L2907-2926 are explicitly bosonic or n_D=0. Item 216 already says, at L2922: "the invariance of their replicas under P with the recorded gluings is not examined; for n_D>0 … the Dirac part … keeps the first hypothesis". That sentence stays true for P. The only borderline text is L2748 (m3).
- **(b) Not a 3(c) structural change.** No recorded definition is altered: the recorded P definition is bosonic-scoped. The new construction is stated alongside it. M1 makes its conditional status explicit.
- **(c) Within the autonomy envelope.** There is no label change. Spacetime stays emergent: the chart is the Poisson-limit chart under ass:dictionary, and the wedge identification is under ass:emergent-op, both stated in the payload.

**Other checks:** no stale passages are created, no LaTeX or margin issues were found, and there is no process language.

## Scope of what is established
**Proved (exact, within the class):** Poisson limit, Gaussian order, one loop, α=1, radial block, first order in t, Yukawa dropped, recorded gluings at integer n. Within it:
- the P no-go, at zeroth order, for every Clifford lift;
- uniqueness of the matrix-index map, P_1;
- invariance of all coefficient fields under P_*, R_π, the rotations and I;
- lift independence (linear, antilinear and adjoint);
- action of the scalar-monodromy maps on the cover;
- the Dirac version of the lemma, ℓ_n[dbl] = ℓ_n[c++] + ℓ_n[εc--], with P_*;
- Clifford-graded inversion parity;
- the 10d chirality exchange for a single reflection, and the paired lift (γ^1γ_5)⊗ρ^1.

**Conditional:**
- H1 along rotation-invariant directions for every n_D, including (6,2). This needs ρ_D defined with P_* (M1), ass:dictionary and ass:emergent-op.
- −4Y/24π as the log response at (6,2), which also needs H2.
- No Λ², no log in the (−,−) combination, which needs L for the Dirac part.

The status is PROGRAMME-CONDITIONAL.

**Not established:**
- which pairing is the conjugation of the half-space state;
- replica selection (gated on A);
- the d=1 and finite terms;
- second order in t, non-radial backgrounds, edge modes, Moyal corrections, the measure, the modular flow;
- stationarity and Assumption EE.

Problem B is still OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

**Bounded no-go class (P):** pairing acts on the chart and the matrix index with the same reflection; the kernel is linear in Θ; Θ^12≠0 on the slice; Yukawa dropped.

## Open avenues (ranked)
1. **Replica selection at (6,2)** (0 vs −4Y) for the P_*-defined ρ_D. Gated on A; the transferable inputs are lift independence and H1.
2. **Derive the conjugation of the half-space state** from the matrix theory, or from the emergent-geometric reflection. The tangent-frame reflection of A_ν induces ΘP_2Θ^{-1} = P_1 on the matrix index, which points to P_*, but this is not derived. Settling it would turn M1's condition into a result for the whole content.
3. **Prove L** (polyhomogeneous expansion). It now covers the Dirac part too.
4. **The d=1 Σ-datum** along (−,−) directions, Dirac included.
5. **Second order in t**, where Clifford-even structures enter (T1b).
6. **(Bottom) The recorded P for Dirac fields.** It is a transition-type object with a γ^{12} defect along the slice. Not recommended.

## Recommended disposition
Revise (r2) and then integrate. The required changes are the M1 sentence and the m1 wording; m2 and m3 are optional. Regenerate SRC, INS and POST and the certificate. Current pins (r1, superseded once the payload changes):

| Pin | Value |
|---|---|
| PRE | a3865d5627f1a11570622a5d6f652ca6f6ad0bd4 (1,317,914 B) |
| SRC | 0564cee3… (6,798 B) |
| INS | 0f1b05ed… (6,814 B, 15 CRLF) |
| POST | caadd596a9057e74d1f67f61e896b94e393c27ee (1,324,728 B) |
| Anchor | PRE L2928 |
| Closer | 14 → 15 |

## Corrected snippet
Insert after "…and it also preserves the bosonic coefficient fields." in the *Orientation* sub-paragraph. It needs no new physics; it states an existing condition.

```latex
Which of \(P\) and \(P_\ast\) gives the conjugate of the state prepared by \(H_-\) is not derived here; defining \(\rho_D\) with \(P_\ast\) assumes that this conjugation is a symmetry of the background. In the bosonic sectors both are symmetries of the background, and along directions invariant under the rotations about \(\Sigma\) the two definitions give the same first-order replica data.
```

m1: replace "with each of the three recorded gluings" with "in each of the three recorded replicas".

END OF REVIEW 217-r1
