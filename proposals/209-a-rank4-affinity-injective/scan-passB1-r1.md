SCAN PASS B1 | appH L1-3200 FULL | contradictions: none | prior-claim candidates: none

This pass issues no verdict. It is one part of the split-pass union (A + B1 + B2 + main-review reads), so the record must not call it a single full scan.

## Pins (checked before reading)
- **appH working tree:** `C:/Users/redgi/Projects/namcg-lab@gpu/chapters/appH-microscopic-proofs.tex`, sha1 `5beb9bdcf2bf702770f1c8e5c2b6580f761b236e`, 6,374 lines. Matches.
- **Payload:** `C:/Users/redgi/Projects/namcg-lab@gpu/proposals/209-a-rank4-affinity-injective/payload_src_r1.tex`, sha1 `f4fb617dc5e65b449b030a3f30023ff9e5bf3a9f`. Matches. I read all 63 lines.
- **Anchor:** "An error-controlled identification of the algebraic inclusion generated" occurs exactly once, at L1988. It follows the Problem A `\paragraph{Missing step.}` at L1987.
- **Journal location:** my agent definition makes me read-only on the repo, so the journal is at `C:/Users/redgi/AppData/Local/Temp/claude/s/770595257545/scratchpad/passB1-journal.md`, not at `scratch/gk209-scan/`. Copy it in if you want it alongside the precedent.

## Coverage (Read tool, progressive)
I read every line from L1 to L3200 in 31 batches. Lines up to 3,074 characters long (L144) were shown in full, with no truncation.

| Batch | Lines | Content |
|---|---|---|
| 1-3 | L1-269 | Problem A ledger label (L15-20); free/Poisson; Weyl data; Θ² coboundary; pullback; chart-blindness; scalarity; rank-4 point (L146-162); Weyl pairs incl. irreducibility, U_{α,n}, spec X₁ = ℓℤ (L164-174); trace; local form; per-order vanishing; dictionary-free cuts (L220-268) |
| 4-8 | L270-959 | windowed responses; exp(κℓ²A); odd powers; extension tests; measure triple; reality class; state/modular; defect tail; fibre thresholds; label actions (L616-631); left-action locus; products and window norms; remainder bounds (L893 status sentence matches the ledger); chart vs frozen products |
| 9-10 | L960-1239 | localized symbols; D_k transcription; Duflo–Moore (L1102: irreducibility "by the paragraph on Weyl pairs"); standard pair; Bose second quantization |
| 11-15 | L1239-1767 | Euler elements; quadratic fluctuations with S₂ and D (L1323-1335); symmetry class (L1354-1360); j_P; K₀; H_quad; readings; functional calculus; modular comparison; lifting rule; regulated trace; U_{α,n} lift (L1654); S₃ (L1669-1699); character rigidity; S₄ (L1731-1755); weight-flow sign |
| 16-18 | L1768-2027 | three candidates; multiplicity operators; Lie structure / fullness (L1788-1818); background fixed (L1820-1842); configuration-dependent symmetries with D₀ (L1844-1878); affine gauge-covariant with U₀ and affinity (L1880-1927); automorphisms of U₀ with R_v and Z (L1929-1985); Problem A Missing step (L1987-1994); Problem B ledger (L1999-2002) |
| 19-27 | L2028-2622 | Problem B paragraphs (replica, G_T/G_A, fermions, contacts, log coefficients, holonomy, Noether, Moser, gauge realisation, Schwinger–Dyson, Jacobians, algebra replica, Rényi, block-class modular flow, DtN, Gauss edge, Σ-data, mixtures, published statements); Problem C ledger (L2618-2622) |
| 28-31 | L2623-3200 | Problem C (Repair I obstruction, Z, mixing, bilocal composite, Missing step L2848); Problem D ledger (L2854-2858), Missing step, Presentation-A symmetries, stabilizer, Poisson frame, leading-order EOM, real locked block (head, up to L3200) |

## Payload facts checked against the range
Every item in the payload's shared context exists in L1-3200 and agrees with how the payload uses it:
- **Background:** A_{4,12}, w_k, X_k = iℓE_k (L146-150).
- **Irreducibility:** proved at L168 and used again at L1102, L1151, L1833.
- **U_{α,n} conventions:** L166 and L1828. The payload's ℓα = −c₀ and ℓn = c₁, in the convention U*X_μU = X''_μ, follow from U⁻¹X₀U = X₀ − ℓα and U⁻¹X₁U = X₁ + ℓn.
- **Spectrum:** X₁ has spectrum ℓℤ (L168, L231).
- **D₀ and U₀:** defined at L1846 and L1882.
- **Affinity:** defined at L1884.
- **The class:** L1354.
- **R_v and Z:** L1938 and L1978-1983. L1983 claims only that 2^{-1/4}Z(·⊗1)Z* preserves S₄; the payload excludes that map through S₃. There is no conflict.

I re-derived these by hand:
- **S₂ for a single label.** From D at L1330, (Da)_j = Σ_{l≠j} w_l[X_l,[X_l,α]] and Tr(α[X,[X,α]]) = ‖[X,α]‖²_HS. This matches payload L25.
- **S₃.** From L1673, using Tr([A,B]C) = Tr(A[B,C]) and the μ↔ν symmetry, S₃ = −(1/g²)Σ_μ w_μ Tr(X_μ J_μ). This matches payload L20-21. S₃ is also d/dt S₄[a + tX] at t = 0, with S₄ as given at L1735.
- **τ scaling.** Since Tr(β⁴) = Σb_i⁴, S₄[La] = τS₄[Ra]. This is consistent with the Λ²G argument and the split-signature exclusion at L1908-1917.
- **Commutator lemma.** The variant [A,[A,C]] = C with A = P_u − P_{v'} holds, and it stays traceless. It is consistent with the original lemma at L1874.
- **Parity argument for Z.** Under Z, the e₁ component lands on even angular modes and the e₂ component on odd ones. Multiplication by ζ₁ or ζ₂ flips the parity, so the diagonal blocks of Z*X₂Z vanish.
- **Automorphism images.** L248-252 and L1263 say automorphisms preserve span(E₂,E₃) and that orientation-reversing ones send X₁ to −X₁ modulo V. This is consistent with payload L52 (R'E₁ = ±E₁ + δ₁).
- **Domains.** L1846 says the X_k map D₀ into itself and U_{α,n} maps D₀ onto itself. This is consistent with payload L54-57.
- **Statuses.** The Problem A ledger label (L16-17) reads: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." The payload's closing "close nothing in Problem~A" keeps it. The Missing step (L1987-1994) is untouched and the payload does not contradict it.

## Labels
- The payload defines no `\label`. Its only `\ref` is `def:rhoD`, defined at `chapters/ch06-entanglement-equilibrium.tex` L133.
- Each label in appH L1-3200 is defined once among the `.tex` files. The only second hit is the build artifact `chapters/appH-microscopic-proofs.aux`.

## Findings
- **Contradictions with the payload:** none.
- **Duplicate or conflicting labels:** none.
- **Status text the payload would contradict:** none.
- **PRIOR-CLAIM-ERROR candidates:** none. I spot-re-derived these existing claims and all hold:
  - L1356: a = ±1 under the Lorentzian w.
  - L1916: inertia argument.
  - L1939-1946: centralizer and commutator characterization of the rank-one reflections.
  - L2646-2660: representation decomposition (half-integer vs integer).
  - L2984: H is symmetric.
  - L3086-3119: frame bracket, ω²₃, g_cand and R = 4κb².
  - L3146: μ = 2 component equals bb'.
- **Minor, non-blocking.** Two scope sentences in item 208's paragraph, which the payload directly follows, are answered by the payload:
  - L1977: "A homomorphism of \(\mathcal U_0\) into itself that is one-to-one but not onto is not covered."
  - L1985: "…including the example above, for which the terms \(S_2\) and \(S_3\) are not examined…"

  Both describe only what that paragraph itself does, so they are not contradictions. A forward pointer is optional, in the style of L1714 ("this rigidity is established in the next paragraph").

END OF SCAN PASS B1 209
