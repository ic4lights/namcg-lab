SCAN PASS B1 | appH L1-3300 FULL | contradictions: none | prior-claim candidates: none

This pass gives no verdict. It covers one part of the split scan; the full-scan record is the union of passes A, B1 and B2 plus the reads done for the main review. This pass alone is not a full scan.

## Pins (checked before reading)
- **appH working tree:** `C:/Users/redgi/Projects/namcg-lab@gpu/chapters/appH-microscopic-proofs.tex`, sha1 `d10cee0251cc955ae38193bc305f00ff68dfe036`, 6,582 lines. Matches. HEAD is `8a505a4`.
- **Payload:** `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/214-a-rank4-scaling-from-coupling/payload_src_r2.tex`, sha1 `f656799896cf04b7b865c73282c62ad466c5e3bd`. Matches. I read all 35 lines.
- **Anchor:** the Problem A `\paragraph{Missing step.}` is at L2155, with its text at L2156-2162. A second `\paragraph{Missing step.}` sits at L2190 (Problem B), so the integrator has to anchor on the Problem A one after the item-213 paragraph at L2111-2153.
- **Journal:** `C:/Users/redgi/AppData/Local/Temp/claude/s/770595257545/scratchpad/scanB1-214.md`, updated after every batch. It is outside the repo because I am read-only there.

## Coverage (Read tool, progressive)
I read every line from L1 to L3300 in 30 batches. The longest line in the range is 3,014 characters (L2312), and every line came back complete.

| Batch | Lines | Content |
|---|---|---|
| 1-2 | L1-200 | Problem A ledger label (L15-20); free/Poisson and general sector; Weyl data; Θ² coboundary; pullback; chart-blindness; scalarity; rank-4 stationary point (L146: Σw_k ad_k² = (w₀−w₁)P₂₃); Weyl pairs and U_{α,n} (L164-174); trace; local form |
| 3-5 | L200-969 | per-order vanishing; dictionary-free cuts; windowed responses; unitarity of exp(κℓ²A); odd powers; extension tests; measure triple; reality class; state/modular; defect tails; fibre thresholds; label actions; left-action locus; products and window norms; remainder bounds (L893 status sentence matches the ledger); chart vs frozen products |
| 6-8 | L970-1500 | localized symbols; D_k transcription; Duflo–Moore/Plancherel flow; standard pair; Bose second quantization; Euler elements; quadratic fluctuations (L1324 "w₀=w₁"; S₂ with 1/(2g²) at L1327); symmetry class (L1354-1361); j_P; K₀; H_quad; two readings |
| 9-12 | L1500-2094 | functional calculus; modular comparison; lifting rule; regulated trace; U_{α,n} lift; candidate spaces; S₃ (L1673, −1/(2g²)); character rigidity; S₄ (L1735, −1/(4g²)); weight-flow sign; fullness (open step); background fixed (L1820-1842); configuration-dependent T_s/T'_s with D₀ (L1844-1878); affine gauge-covariant with U₀ and κ (L1880-1927); automorphisms (L1929-1985); item 209 (L1987-2048, S₃ in J-form at L2006); item 210 κ (L2050-2079); item 213 κ uses (L2081-2109) |
| 13 | L2094-2163 | item 213 scaling paragraph (L2111-2153); Problem A Missing step (L2155-2162) |
| 14-26 | L2163-2850 | Problem B ledger (L2167-2170) and Missing step; replica insertion; cone coefficient; G_T/G_A normalisation; gauge parameter; fermions/gluing; contacts; logarithmic coefficients; holonomy; Noether coefficient r; Moser variables; joint flow; gauge realisation; Schwinger–Dyson; Jacobians; algebra replica; Rényi; block-class modular flow; DtN; Gauss edge; Σ-data; mixtures; published statements |
| 27-28 | L2823-3058 | Problem C ledger (L2826-2830); Repair I obstruction; Status; Z; trace–tensor mixing; bilocal composite; Missing step (L3056) |
| 29-30 | L3059-3300 | Problem D ledger (L3062-3066); Missing step (L3089); Presentation-A symmetries; Leibniz defect; stabilizer and metaplectic generator; Poisson frame; R-family example (up to L3300) |

## Payload against the range
- **Background, signature and stationarity.** L146-150 gives A_{4,12}, the signs w_k and X_k = iℓE_k, and the stationarity condition (w₀−w₁)P₂₃ = 0. L1324 states w₀ = w₁. L1916 excludes signature with two of each sign, which is the payload's "not of split signature". Consistent.
- **Normalisation of S₂, S₃, S₄.** S₂ (L1327), S₃ (L1673 and L2006) and S₄ (L1735) all carry g_YM⁻². `eq:Smatrix` (ch03 L143-149) has kinetic term −(1/4g²)Tr[X,X]², so S_g = g⁻²S₁.
  - I re-derived from this that S_n(g·f) = g^{n−2}s_n(f). That gives the payload's s₂ + g s₃ + g² s₄ and the rule "δ_λ changes the coupling g to λg".
  - The gauge action f ↦ VfV* + g⁻¹γ_V and the uniformity relation T_{g'} = δ_{g'/g}∘T_g∘δ_{g/g'} also follow.
- **D₀, U₀ and the class.** D₀ is defined at L1846, U₀ at L1882, and the class at L1354, with the reading T(X)=X at L1838. The payload's claims that a constant n(0) has vanishing finite-rank part and that UU₀U* = U₀ rest on L1902 and on U·D₀ = D₀. Both are consistent.
- **Item 210 (κ, truncation).** L2074 says truncation compatibility is equivalent to κ=0 *under the affinity property*.
  - With affine σ(x,c) = μx + Mc, the payload's limit formula σ(x,c) − Rc = lim σ(x+jc, 0) forces μc = 0 for all c and (M−R)c = 0. That reproduces κ=0.
  - L2067 records that Y₀ ↦ Y₀ + Tr a₂ is not compatible. This is consistent with the payload.
- **Item 213 (scaling).** L2136 has σ positively homogeneous, and L2140 removes κ by truncation *under homogeneity*. I re-derived both steps (σ(c,0)=0, then σ(0,c)=Rc, then σ(x,c)=Rc).
  - The payload's counterexample (arctan, sgn) is not homogeneous, so it lies outside item 213's hypothesis class. The payload qualifies item 213 without contradicting it.
  - The payload's extension of the "modulo constant shifts" uses matches L2139.
  - The payload's appeal to T_s and m₃(u) matches L2142-2151.
  - The interval step (t ∈ g_YM/I, then all real r) parallels L2116-2120. I checked the comparison of two t values by hand.
- **Problem A status.** The ledger label at L16-17 reads, verbatim: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." The Missing step (L2155-2162) is untouched. The payload closes with "close nothing in Problem~A", which agrees with both.

## Labels
- The payload defines no `\label`. Its refs are `\eqref{eq:Smatrix}` (ch03 L143) and `\ref{def:rhoD}` (ch06 L133). Each is defined once.
- The 8 labels defined in appH L1-3300 (`app:status`, `sec:status-A`/`B`/`C`/`D`, `eq:bilocal-frame-op`, `eq:bilocal-frame-expansion`, `eq:bilocal-coinc-locked`) are each defined exactly once across `chapters/*.tex`.

## Findings
- **Contradictions with the payload:** none.
- **Duplicate or conflicting labels:** none.
- **Status text the payload would contradict:** none.
- **PRIOR-CLAIM-ERROR candidates:** none. I spot re-derived these existing claims and all hold:
  - L2151: ⟨u,[H₁,[H₁,X₂]]u⟩ = −2ℓ³m₃(u), via a cumulant computation with H₁ = [X₂,P_u]. Also the second t-derivative s²[H₁,[H₁,X₂]].
  - L2115: the map |Tr a₂| has the scaling property and is not affine.
  - L2006: S₃ = d/dt S₄[a+tX] at t=0, and its J-form.
  - L2850-2895: the Repair I representation decompositions have no common summand, and rank(e) ≤ 3.
  - L2959-2973: the 3/32(∂ψ)² term and the cross-term coefficient 2/v.
  - L3196-3203: i[G,X̄^μ] = A^μ_ν X̄^ν for the metaplectic generator.
  - L3292-3294: [V₂,V₃] = b′V₂.
- **Minor, non-blocking, pre-existing style only.** None of these is a contradiction or a false claim, and none is a payload issue.
  - Hard-coded chapter numbers ("Chapter~8/3/5/3/17/10") at L2161, 2162, 2195, 2918, 2933, 3069. The CLAUDE.md convention is to use `\ref`. The Chapter 8 reference does point to `ch08-heat-kernel`.
  - `Equation~\ref{...}` instead of `\eqref` for equation labels at L2917 and L2976.

END OF SCAN PASS B1 214
