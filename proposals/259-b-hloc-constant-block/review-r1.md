VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M2 | FLAGS: none | PROGRESS: first | OPEN: 0/1

## Verdict
The mathematics holds. I re-derived the kink coefficients at n = 2 and 3 and C'(1) by a different method, and they agree to about 1e-6 relative or better. The Mazzeo-Vertman hypotheses are met for the flat branched torus. The new small-ball obstruction at order Λℓ² does not falsify any integrated sentence. Four corrections are still required. The main one (F1, major): the payload states the obstruction for "the replica entropy" without saying which reading of item 257's ρ_D it covers. It holds only for the readings built from the doubled data of one half-space. The transition-matrix reading listed in that same paragraph carries no such term at first order.

## Source reading
- **Mode.** Digest plus targeted reads, together with the accepted substitute for a full scan. This is **not a literal full scan of the current tree** (rule 4).
- **Pins.** `make_digest --check` printed DIGEST CURRENT (dirty flag expected). Live pins re-hashed: appH d7bb58c2… (1,460,721 B) and bib 512f1c1d… (43,314 B), both equal to PRE. HEAD appH, normalised to CRLF, hashes to fc20cb3a… (1,403,744 B), which is the certified scan pin.
- **Scan obligations.**
  - **3(c) is triggered, on a conservative reading.** E2 turns an existing cited-fact sentence into an explicit assumption. That changes the tier of the downstream claims in its paragraph ("for every background of this class … the flat-cone value").
  - **3(b) is triggered** because I assign M2.
  - **How both were discharged (ordinal-158 precedent).**
    - I read all four attestations in full: `scratch/gk252/scan-attestation-{1..4}-of-4.md` (pass 1 appH L1-2440, pass 2 L2441-4900, pass 3 L4901-7357, pass 4 the 29 non-appH files, 420,040 B).
    - I also did my own delta attestation of `git diff -U0 -- chapters bib`. It has exactly four hunks, and I read every changed line in full:
      - bib +25 lines (Rivelles2003, KarczmarekSabellaGarnier2014);
      - appH @2255 (+3 lines, the item-252 qualifier);
      - appH @2369, inserting new L2372-3014 (items 253-258);
      - appH @3087 → L3732 (item-252 correction).
    - The 29 other .tex files are unchanged against HEAD and total 420,040 B.
- **Targeted reads.**
  - appH: L2199-2315, L2372-3015, L3399-3482 (first-law and replica cone coefficient paragraphs), L3945-3970 (paragraph containing the FU-1 sentence, in full), L4120-4165 (reflection-breaking paragraph with the jump-locality assumption).
  - ch17 L648-713.
  - Ledger blocks ## 255-258.
  - Reviews 256-r2, 257-r2 and 258-r2: verdict lines and the H_loc and odd order-Λ_UV items.
  - MILESTONE.md, and the digest header.
- **Unreadable files:** none.

## Claim under review
- **Problem B ledger label (appH L2203-2205), verbatim:** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **Original target (L2226-2234).** Derive δS_D = 0 for the allowed fixed-volume variations from the microscopic dynamics, and establish the area term and its relation to the emergent metric.
- **ch17 placement.** Item 5 of the critical-path sequence. Completion item 2 requires that ass:EE no longer be an assumption, that the variations include the non-conformal tensor block, and that the derivation not invoke ass:dictionary.
- **Current critical-path set:** A, B, C, D1, E, F, G-derived, N. ch17 and the ledger agree.
- **Package claims.**
  - (i) H_loc at the constant block. For every smooth bounded D ⊂ Π, T_n(s) = (1/12)(1/n−n)A_G(∂D)/(4πs) + O(|ln s|). There is no s^{-1/2} term and no s^{-1} ln s term.
  - (ii) The first-order s^{-1/2} term of kinked doubled data is computed. It gives S_D|_LUV = −(1/256√π) Σ w tr I Λ ∫(4κ_σ + tr k_∥ + 3k_νν) dA_G.
  - (iii) For a small ball this is −(√π/16)ℓ²Λ̃(κ_σ + (5/12) tr k)(p). On δρ = 0 with 𝔍_(1) = 0, tr k equals minus H_Π^(1), which is generically nonzero. Fixed-volume small-ball stationarity of this replica entropy therefore fails at order Λℓ².
  - (iv) FU-1: the L3948 sentence is re-tiered to an explicit assumption.

## Checks performed
**Independent re-derivation of the kink functional (different method; off-default n).**
- **Method.** I used the quadratic-form eigenvalue variation δT = −s∫[(−h^{ij} + wδ^{ij})∂_i∂'_jK + w∂_sK] with h = 2|u¹|k and w = (κ_σ + tr k)|u¹|. The cone kernel came from its own Bessel mode sum (scipy `ive`, coincident-point closed forms T_rr and T_χχ derived by hand). Angular weights were 4n, 4n/3 and 8n/3. Script: `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk259\qf_kink.py`.
- **n = 2 results.**

  | Coefficient | Independent | Proposal |
  |---|---|---|
  | κ_σ | 0.0071455445497 | 1/(8π^{5/2}) = 0.0071455445505 |
  | tr k_∥ | 0.00238184818 | 1/(24π^{5/2}) |
  | k_νν | 0.00476369637 | 1/(12π^{5/2}) |

- **n = 3.** The values (0.012961, 0.0045602, 0.0084004) equal −m_{−1}/4π², (2m_1−m_{−1})/4π² and −2m_1/4π² computed from the package's own m_p(3).
- **C'(1)** by central difference: (0.0088155, 0.0022039, 0.0066116), against 4/256√π, 1/256√π and 3/256√π (agreement 1e-6).
- **Entropy step.** S = −C'(1)Λ follows from ∫_{Λ^{-2}} s^{-3/2} ds = 2Λ. It reproduces 1/(48π) at order Λ_UV².
- **Ball average.** ∫k_νν = (4πℓ²/3) tr k and ∫tr k_∥ = (8πℓ²/3) tr k, so the total is 16πℓ²(κ_σ + (5/12) tr k). Confirmed.
- **∂_n m_p(1).** Checked by hand from ∫sech⁴ = 2/3, ∫sech⁵ = 3π/16 and ∫sech³ = π/4.

**H_loc sub-lemma, re-derived.**
- The Fermi form: x = Y + u²ν + u¹e gives the metric (h − u²K)h^{-1}(h − u²K). Since e ⊥ T Π, there are no mixed terms.
- g − g_0 = O(x) on the blow-up, so |h|_{g_0} → 0 as MV require.
- First-order terms: −tr K ∂_{u²}, 2u²K^{ab}∂_a∂_b and √g = √h(1 − u² tr K). All are odd under the lift χ → χ+π, which is an isometry of the cone of angle 2πn. The first-order Duhamel trace therefore vanishes.
- G_0 = 0 follows by dilation, given locality.
- **Off-default FEM run** `fem_circle_259.py --rc 1.3`: circle D/√s ≈ −0.0186 against −0.031 at R_c = 1. The ratio 1.67 ≈ 1.3², which is the K² scaling expected at relative order s. Teeth check: the kinked-weight control (TOOTH) gives −0.199…−0.204 against −0.2155. ALL PASS.

**Mazzeo-Vertman (arXiv:1103.0448, Adv. Math. 231 (2012) 1000-1040).** I read it at the statement level via ar5iv; I did not read every line of §3.
- Thm 4.2 hypotheses, verbatim: "Let (M^m, g) be a compact simple edge space, where g is an asymptotically admissible metric". The operator is the Friedrichs extension of the Hodge Laplacian on k-forms. The log index set is ℑ = {ℓ : ℓ+m−b even}.
- The odd-m assumption is used only for the torsion statements (Thm 1.1, §4 after Prop. 4.3, §5).
- Standing assumption: "constancy of the indicial roots". It holds here, because the fibre is a circle of fixed length 2πn.
- **Imported:** existence and exponents only. With m = 4 and b = 2 this gives s^{-1}, s^{-1/2} and s^{-1} ln s; the remainder O(|ln s|) is supported.
- **Over-reading in the proposal (prose, §3(b)).** It says "edge coefficients are integrals over Σ of data at Σ (MV §4)". MV actually say the ff coefficients "typically involve not only similar local quantities on the edge B and on all of M, but also global quantities over F". Locality of C_0, G_0 and C_1 is therefore a derived localisation/parametrix step, not something MV state (see F2).

**Obstruction (sympy).**
- `verify_259_slice.py --th1 3 --th2 1/2` gives det G^{-1} = Pf⁴, solution space of dimension 103, dK ≢ 0 (example −27/8), and a P-even control with dK = 0. ALL PASS.
- My cross-check of κ_σ = 0: on δρ = 0, √G = ρ² (L2818). Confirmed.

**Reproduction pack and shared tooling.**

| Run | Result |
|---|---|
| `verify_259_moments.py --nlist 0.55,1.1,9` | ALL PASS; D3 = 2.6e-7 off-default; CTRL-Q and CTRL-A fired |
| `check_quoted_259.py` | QUOTE-CHECK ALL OK; three controls fired |
| `payload_kit selftest` | PASS, 23 controls fired |
| Generator | deterministic, hashes identical; 55 controls fired, 0 dead |
| My own POST recompute (byte slicing) | see below |
| `cert` on both spliced files | rc = [0,0,0,0]; 0 undefined, 0 multiply defined; bibtex 0 warnings; Overfull 0 (> 2 pt: 0); 609 pp; control fired; CERT PASS |
| `citecheck` | `MazzeoVertman2012 VERIFIED doi ok; arxiv ok`; key unique; field conventions match the existing entries |

- **POST recompute.**
  - appH: 5f6114942f0a2980b90575669127f07d7dccbd79, 1,469,939 B. This equals 1,460,721 + 8,913 − 153 + 458 and matches the expected value.
  - bib: 184f5bf7…, 43,674 B.
  - Both files have 0 bare LF and no BOM. INS is 104 CRLF and ends with a blank line before the anchor.
  - The anchor and the FU-1 sentence each occur exactly once in PRE.
- **Not re-run:** `fem_kink_259.py`. My analytic check supersedes it.

## Findings
**F1 (major). Location:** E1, the obstruction sentences beginning "Along such directions the order-\(\LUV\) term of the replica entropy of small balls is therefore stationary … only where …" and the next sentence.
- **Finding.** The paragraph on locality of the Λ_UV² term (L2810-2812) defines ρ_D in three readings: P-gluing, chart-reflection gluing, or the transition matrix of Ψ_− and Ψ_+. The obstruction holds only for the doubled data of one half-space.
- **Reason.**
  - The transition matrix carries the actual data, which are smooth across Π.
  - At first order those data are the mean of the two doubled data plus a smooth part that is odd under P.
  - At the constant block P lifts to an isometry of the cover branched along ∂D ⊂ Π (χ → π−χ), so the odd part contributes exactly zero at first order. This is the same mechanism as the "mean over the two states" identity at L4142ff and the package's own SMO control.
  - As written, the sentence reads as an obstruction for item 257's ρ_D in all its readings, which is overbroad.
- **Required action.** Scope the sentence (snippet a). Adding the transition-matrix sentence (snippet a′) is optional.

**F2 (minor, required). Location:** E1 scope sentence "The existence of the expansion is taken from~\cite{MazzeoVertman2012}, and \(C_1=0\) uses the first-order term of the parametrix about the frozen model."
- **Finding.** The values C_0 and G_0 = 0 also depend on localisation at ∂D, which MV do not state as jet-locality. So does the reduction of the kinked-data s^{-1/2} term to the frozen cone; MV do not cover Lipschitz data at all.
- **Required action.** Snippet (b).

**F3 (minor, required). Location:** E2.
- **Finding.** "this is the local expansion assumed in …" is inexact. The L3948 statement allows only integer powers (dimension 2k) and applies to a plane Σ. Item 257's assumption is in powers of s^{1/2} for closed ∂D and includes the jump-locality clause.
- **Required action.** Snippet (c).

**F4 (minor, required). Location:** E1, "so that \(k\) is minus the extrinsic curvature of \(\Pi\) in \(H_-\) …".
- **Finding.** The sign convention is not fixed, so the sign of "tr k is minus the first-order mean curvature" cannot be reproduced. The obstruction itself does not depend on the sign.
- **Required action.** Snippet (d).

**F5 (record only).** The proposal's MV attribution in §3(b) is an over-reading (see Checks). The payload is fixed by F2.

**F6 (record only).** Notation: K here means the second fundamental form. Elsewhere in appH, K^{μν} is the operator coefficient and K is the Fock cutoff. It is defined locally, so no action is needed.

**Milestone (my judgement differs from the researcher's "routine").** This is **M2**.
- Items 256-258 keep open the route in which small-ball fixed-volume stationarity of the doubled-ρ_D replica entropy follows from the linearised tree-level equation. They establish only the Λ_UV² part and leave "the order-\(\LUV\) term of the odd part" untreated (L2908, L4142ff).
- This result closes that route, within its class, for the single-state doubled readings. On 𝔍_(1) = 0 the Λ_UV² term vanishes, so any nonzero order-Λ_UV term breaks stationarity. Note that this happens even on volume-preserving, non-symplectic diffeomorphism directions: the gluing across the chart slice is not covariant.
- **Not M3 / PRIOR-CLAIM-ERROR.** I checked L2774-2793, L2857-2861 and L2894-2910, item 255 (L2645-2692), item 258 (L2947-2958) and L4142ff. Every sentence is scoped to Λ_UV², to smooth or P-invariant data, or to "not computed". None is falsified.
- **Not M1.** H_Λ, the ass:EE identification and the E and F gates all remain.

## Scope of what is established
- **Derived within the class (one imported theorem).**
  - The flat branched torus is a compact simple edge space with an asymptotically admissible metric. MV Thm 4.2 applies, with exponents s^{-1}, s^{-1/2} and s^{-1} ln s, and remainder O(|ln s|).
- **Derived, given localisation/parametrix at zeroth and first order.**
  - C_0 = (1/12)(1/n−n)A/4π, G_0 = 0 and C_1 = 0 at the constant block, for every smooth bounded D.
  - This discharges item 257's H_loc at the constant block through s^{-1/2}. Item 258's Λ_UV² statement then rests only on H_Λ.
- **Established (exact or numerically verified).** The cone moments, the first-order kink functional, and the diffeomorphism identity q = (3/2)m_1.
- **Conditional (PROGRAMME CONDITIONAL).**
  - The S_D|_Λ_UV formula, conditional on constant limits and the commutative-cone continuation.
  - The small-ball obstruction.
- **Open.**
  - The s⁰ coefficients and G_2.
  - H_loc for nonconstant or first-order-perturbed data, which is the Λ_UV² stationarity input of items 256 and 257.
  - Dirac fields, second order, Moyal corrections, H_Λ, and the ass:EE identification.
- **Labels.** Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label changes.
- **Bounded no-go class:** constant block, first order, bosonic sectors with n_D = 0, Euclidean section, constant proper-time limits, the commutative-cone continuation, the chart slice x² = 0, the doubled data of one half-space, and small balls.
- **Ranked relaxations that could still favour the IR / full-GR derivation.**
  1. **(h1) Transition-matrix / mean reading.** This reading is already one of item 257's readings, and the order-Λ_UV term is exactly absent from it at first order. Still to do: entropy positivity or interpretation (it is a pseudo-entropy), or a derivation that the matrix vacuum selects it.
  2. **(h3) Lorentzian reading (E-gated).** Reflection-odd Euclidean data continue to imaginary extrinsic curvature, so a term linear in them has no real counterpart. This is time-symmetric data in the Jacobson sense.
  3. **(h6) A first-order maximal preparing slice through p.** The algebra of a curved-slice Jordan cut is not built. Slice selection by the dynamics is open.
  4. **(h2, h4) Second order and Dirac fields.** These change coefficients only.
  5. **(h5) ρ-dependent limits.** No help at first order.

  Separately, the derivation-grade next target for Λ_UV² stationarity is H_loc for smooth first-order-perturbed data. That needs a weighted Laplace-type edge expansion, or the same Duhamel localisation.

## Recommended disposition
Revise in r2: apply snippets (a)-(d), regenerate, re-certify, and record the new hashes. The researcher may choose whether to add the optional transition-matrix sentence (a′), but it must stay as worded or be equivalently justified. No SME consult is needed.

When r2 is accepted, the integrator instructions will be:
- appH: insert the regenerated CRLF payload immediately before the unique anchor `\paragraph{The interface-deformed cone operator (model classification; not closure).}`, and apply the E2 replace-once.
- bib: append `bib-insert-r1-crlf.bib` after a CRLF.
- Then pin both new POST hashes and run `build_check.py`.

## Corrected snippet
No new assumptions are needed for (a)-(d). Snippet (a′) rests on the reflection argument above, which I verified.

(a) Replace "Along such directions the order-\(\LUV\) term of the replica entropy of small balls is therefore stationary" with:
```latex
Along such directions the order-\(\LUV\) term of the replica entropy of small balls, for the readings of the
paragraph on locality of the \(\LUV^2\) term with the doubled data of one half-space, is therefore stationary
```
(a′, optional) Append after "…so it is absent from the mean over the two states.":
```latex
At first order this mean is also the replica of the transition matrix of \(\Psi_-\) and \(\Psi_+\) of that
paragraph: its data differ from the mean by a part that is odd under \(P\) and smooth across \(\Pi\), whose
first-order contribution vanishes since \(P\) lifts to an isometry of the cover at the constant block.
```
(b) Replace the scope sentence with:
```latex
The existence of the expansion is taken from~\cite{MazzeoVertman2012}; the values of \(C_0\), \(G_0\) and
\(C_1\), and the reduction of the term in \(s^{-1/2}\) of the kinked data to the cone, use the localisation
of the trace at \(\partial D\) and the parametrix about the frozen model at zeroth and first order.
```
(c) In E2 NEW, replace "this is the local expansion assumed in" with "this is the smooth-data case of the local expansion assumed in".

(d) After "for the normal pointing into \(H_+\)" insert ", the extrinsic curvature being half the normal derivative of the induced metric".

Relevant files:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\259-b-hloc-constant-block\proposal-r1.md
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\259-b-hloc-constant-block\gen_payload_259.py
- C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk259\qf_kink.py (gatekeeper's independent check)
