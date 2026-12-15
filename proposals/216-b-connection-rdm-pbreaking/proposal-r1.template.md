# Proposal 216-b-connection-rdm-pbreaking, round 1

## Result

Positive, conditional, derivation-grade. It removes hypothesis H1 of item 215 for a stated class and bounds what is left elsewhere. H1 is the first of the two hypotheses added in the item-215 paragraph: "Along directions that break the reflection of the slice, the replica partition function is taken to be the integral over the background on the cover".

1. **Exact first-order identity (all orders in the cutoff).** Setting:
   - radial block backgrounds Θ^12 = 1/F(r²), Θ^34 = 1/b(x³,x⁴);
   - Poisson limit, Gaussian order, one loop, α = 1, bosonic sectors;
   - first order in t, with the reduced density matrix ρ_D of the state prepared by H_- and the recorded P pairing.

   Then, for every integer n ≥ 1 and every proper-time limit:

   ℓ_n[doubled data] = ℓ_n[c_{++}] + ℓ_n[ε c_{--}],  ℓ_n[c] = ℓ_n[c_{++}].

   Here c_{±±} are the parity components of the first-order coefficient fields under P (the reflection of the slice) and R_π (the rotation by π about Σ), and ε = ±1 on H_∓. Two consequences hold for every direction:
   - the background integral (the H1 object) is the exact mean of the first-order replica data of the states prepared by H_- and by H_+;
   - the H1 error is carried only by the component that is odd under both P and R_π.
2. **H1 derived on rotation-invariant directions.** On every direction with c_{--} = 0, in particular every rotation-invariant direction, the replica partition function of ρ_D equals the cover integral of the background to first order. This holds at every order in the cutoff, including the log and finite terms.
   - These directions include P-breaking ones on nonconstant b. The witness has δρ = 0 exactly, a nonzero P-odd coupling, Y-density 2∂₃v, and D[X] ≠ 0.
   - The item-215 data A, Y, Z depend only on the rotation average. Averaging preserves closedness, δρ = 0 and compact support.
   - So with H2 alone, every value of the item-215 first-order log functionals, at n_D = 0, is the log response of ρ_D itself. The bosonic contributions are covered for any n_D.
3. **General directions: selection rule (under a stated locality assumption L).** The remaining difference ℓ_n[ε c_{--}] is exactly odd under the total inversion I = −1 of the chart and the matrix index, because ε∘I = −ε. In bosonic (tensor-fibre) sectors every jet of dimension δ has I-parity (−1)^δ.
   - Under L, the proper-time expansion of the difference therefore contains only odd total dimension d. There is no Λ_UV² term and no logarithmic term.
   - So at the area and log orders H1 is replaced by L for every direction in the class.
   - Odd-dimension terms (an order-Λ_UV term) are allowed and not computed. The finite term is not constrained.
4. **Bound.** Dirac sectors are not covered: odd-rank Clifford coefficients break the parity count, and the P-invariance of the Dirac replicas with the recorded gluings is not examined. For n_D > 0, and so at (6,2), the Dirac part keeps H1.

Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. Nothing here derives stationarity or Assumption EE.

## Target and status

- **Problem B** (appH L2202-2205, verbatim): "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **ch17 L123:** "CRITICAL PATH; OPEN." No discrepancy.
- **Original target** (ch17 L123-137; appH Missing step L2225-2234):
  - derive δS_D = 0 for fixed-volume variations, including the non-conformal tensor block, from the microscopic action;
  - give the specified map g^(0) → g;
  - use no pre-existing metric.
- **Dependencies:**
  - Assumption dictionary (Problem A) and Assumption emergent-op. Per ch17 L671-676, a B derivation that invokes Assumption dictionary is DERIVED only after A.
  - The recorded P pairing and the doubled-data replica (appH L2712-2723).
  - The radial block class and its P-invariance (L2661-2711).
  - The item-211 and item-215 data (L2816-2905).
- **Edge:** B.nonblock-h2-mixed-connection-rdm-pbreaking (review-215-r1 avenue 3; review-215-r2 avenue 2).
- **Classification of this package:** PROGRAMME-CONDITIONAL. It removes a hypothesis from a sub-lemma (item 215) of the B route and closes nothing.
- **Wording discrepancy (flagged).** review-215-r2 "Open avenues" item 5 reads "Removing H2 (the cover-background replica integral off the reflection-symmetric slice)". That describes the content that the item-215 payload, proposal-r2 and ledger ## 215 call H1 (the first hypothesis); the payload's second hypothesis is the log-coefficient form "recorded density + O(K²)". This package uses the payload's own definitions and refers in the manuscript text to "the first/second of the two hypotheses of the preceding paragraph". So no label H1/H2 enters the manuscript.

## Source reading

**Method:** digest plus targeted reads. `make_digest.py --check` printed DIGEST CURRENT, but the tree is dirty, so I re-hashed the live appH instead: 6568bdcf5f51afcecc49497d348196b3a91af7e6, 1,309,428 B, which equals PRE.

**Read in full:**
- **appH:**
  - Problem B ledger label and Missing step (L2199-2258);
  - content dependence and the replicas σ_per, σ_cmp, σ_fs, with the bundle-curvature entropy (L2414-2440);
  - the radial block / modular flow paragraph (L2661-2689);
  - the rotation-covariant directions and P paragraph (L2690-2711);
  - DtN and the first-order area response (L2712-2724);
  - the Gauss-law edge sector, including Pairing (L2725-2751);
  - the edge integral (L2752-2760);
  - items 202/207 (L2761-2815), 211 (L2816-2855) and 215 (L2856-2905);
  - Nearest published statements (L2906);
  - the Presentation A operators: ρ, K, the connection-sector coupling, the ghosts (L4989-5060).
- **ch17:** L115-137 and L640-735.
- **ledger:** ## 211 and ## 215.
- **reviews:** 215-r1 ("Open avenues"), 215-r2 (in full).
- **Pointers only:** the frontier edge entry, and SME scout 20261213-1751 Routes 2, 3 and 7. None is used as a source; nothing is cited.
- **Labels** (`label_index.py`): ass:dictionary (ch03:346), ass:emergent-op (ch08:288), ass:EE (ch06:71), each defined once.

**Full scan:** not performed. The change is insert-only and alters no definition, assumption, scope or status passage, so protocol 3(c) does not fire. Ordinal 140 is not a 3(a) item.

## Research and reasoning

### Setting and object
The setting is that of the item-215 paragraph:
- radial block background ω̄ = −F dx¹∧dx² − b dx³∧dx⁴, with F = F(r²) and b = b(x³,x⁴);
- directions ω_t = ω̄ + t dϖ, first order in t;
- bosonic sectors: N_s scalars, the connection sector in Feynman background gauge, and ghosts of weight −2.

The Gaussian action is fixed by three coefficient fields, the measure ρ = 1/|PfΘ| and:
- T1 = ρK^{μν}, with K^{μν} = Σ_α Θ^{αμ}Θ^{αν};
- T2_{μν}{}^σ = ρ Θ^{λσ} ∂_λ Θ_{μν}, the coupling a^μ{Θ_μν, a^ν} (appH L5044-5052).

Every index transforms as a vector under linear maps of the chart and the matrix index together. This is the O(4) covariance of the matrix action with η = δ.

ρ_D is recorded at L2712-2723. Its definition: the state prepared by H_-, glued to its P-image (P is the reflection of the chart and the matrix index), with the fibre identified across the slice. Then Tr ρ_D^n = the cover integral with the doubled data on every sheet. The doubled data are the coefficients on H_- and their P-image on H_+. H1 replaces this by the cover integral of the background itself.

### Lemma (exact)
Let ℓ_n[c] be the first-order insertion on the n-sheeted cover of the unperturbed background, with one proper-time limit per operator. This means ℓ_n[c] = (1/2)∫_s^∞ dτ Tr(δD e^{−τD_n}) plus the measure term, or any regulated variant that depends on the operator only. It is a linear functional of c whose kernel is built from the unperturbed cover theory.

1. **Background invariance.** The background coefficient fields (ρ, T1, T2) are invariant under:
   - P: x² → −x², with index 2 flipped;
   - R_π: (x¹,x²) → −(x¹,x²), with indices 1 and 2 flipped;
   - the whole rotation group of the (x¹,x²) plane acting on chart and index.

   This is exact for general functions F(r²) and b(x³,x⁴); sym216 checks (B) do it with undefined sympy Functions. It restates in operator terms the recorded facts at L2666 and L2696. Note that Θ̄ itself is not P-invariant, since Θ^12 flips sign. The coefficient fields are invariant because every term carries Θ^12 an even number of times, which is why the statement is made at the level of (ρ, T1, T2).
2. **Invariance of ℓ_n.** P and R_π lift to the cover:
   - R_π as the rotation by π about Σ, which maps the branched cover to itself and does not see where the cut is;
   - P as φ → −φ.

   The bosonic gluing is without rotation, so a constant fibre matrix commutes with it. The completed replica's uniform E_δ and Ω_δ = 2π(1−n)𝒥δ_Σ are invariant: under P both dx¹∧dx² and 𝒥 flip, and 𝒥 commutes with rotations. Hence ℓ_n[g·c] = ℓ_n[c] for g ∈ {P, R_π}.
3. **Decomposition.** Write c = c_{++} + c_{+-} + c_{-+} + c_{--} by (P, R_π) parity, and let ε = +1 on H_-, −1 on H_+. Since P·c = c_{+·} − c_{-·}, the doubled data are c_{+·} on H_- ∪ H_+ plus ε c_{-·}.
   - ε is odd under P and under R_π (ε∘R_π = −ε, because x² → −x²) and invariant under the (x³,x⁴) rotations.
   - So εc_{-+} is R_π-odd and P-even, and εc_{--} is R_π-even and P-even.
   - By the invariance in step 2, ℓ_n kills every component that is odd under P or under R_π:

     ℓ_n[doubled] = ℓ_n[c_{++}] + ℓ_n[εc_{--}],  ℓ_n[c] = ℓ_n[c_{++}].

   This is exact for each n and each s, and so at every order of the cutoff expansion and in the finite part. The H_+ state has doubled data c_{+·} − εc_{-·}, so ℓ_n[bg] = ½(ℓ_n[dbl_-] + ℓ_n[dbl_+]) for every c. Normalisation at n = 1 is covered by the same identity. ∎

The DtN paragraph (L2712-2723) found that only the even part of δG enters, at order Λ_UV² about constant Θ̄ for rotation-invariant ϖ. This lemma generalises that statement to radial block backgrounds, every cutoff order, and the full (P, R_π) decomposition.

### Rotation-invariant directions
If ϖ is invariant under the combined rotations, then R(α)_*Θ_t = Θ_t, because R(α) is a genuine symmetry of the map Θ ↦ (ρ, T1, T2). So c is rotation-invariant, hence R_π-even, and c_{--} = 0. H1 then holds exactly at first order.

**Non-vacuity on nonconstant b (sym216 (W)).** Take
ϖ = A(x¹dx² − x²dx¹) + (Φ + ½r²v)dx⁴, with r²A = −(1/2b)∫₀^{r²} F(σ)(∂₃Φ + ½σ∂₃v)dσ.

The checks use F = F0 + F1 s + F2 s², a general second-order jet in s = r², with b, Φ, v general sympy Functions. They give:
- δρ = 0 exactly;
- δT1 and δT2 annihilated by the infinitesimal rotation generator;
- (−,−) parts of δT1 and δT2 identically zero;
- a P-odd part of δT2 that is nonzero at a sample point (a sample b, Φ, v), so the direction breaks the reflection;
- Δ_⊥δω_34 = 2∂₃v on Σ (the Y-density);
- D[√G_Σ X] equal to the recorded 2∂_γ ln b ∂_γ(δa/b²) (item 211 C1, a consistency check, not a re-derivation), and nonzero at the sample point.

**All item-215 values are reached.** The pointwise Σ-data at a point of Σ are rotation-invariant scalars, and the rotation fixes the point. So D[·](g·δω) = D[·](δω), which gives D[·](Avg δω) = D[·](δω). This is the item-211 statement "depend on a direction only through its rotation average".

Averaging preserves the class. For orthogonal g the combined action on ω is the pullback, which commutes with d. δρ is linear with rotation-invariant background coefficients. Compact support on Σ is kept.

Hence every (A, Y, Z) value, and in particular the 215 independence construction, is realised by a rotation-invariant direction, on which H1 is now derived. With H2 this gives the complete first-order log functionals of item 215 for ρ_D itself at n_D = 0. The data A, Y, Z, the τ relation and the (6 − N_s) coefficient are used, not re-derived.

### General directions: selection rule under L
The difference is C_n[c] := ℓ_n[εc_{--}]. It is a nonzero object in general: on the lattice it is nonzero, and in the NAMCG class sym216 (M) exhibits a δρ = 0 direction whose (−,−) part has nonzero dimension-one jets.

**Inversion.** Let I = −1 on chart and index, so I = R_π ∘ R_π^Σ, with R_π^Σ the rotation by π of the (x³,x⁴) plane.
- I acts on the cover: it fixes Σ setwise, maps the slice to itself and swaps the cut half-line, which the cover functional does not see.
- I maps the radial block class to itself (b → b∘(−1)).
- I commutes with P and R_π, and ε∘I = −ε.
- Therefore C_n[I·c; I·bg] = −C_n[c; bg]. This is exact for each n and s.

**Assumption L (stated in the payload).** The s-expansion of C_n is Σ_d s^{(d−2)/2} Λ_d, where Λ_d is a sum of Σ-integrals of monomials of total dimension d. The monomials are taken in the jets at Σ of c and of the background; a derivative and a connection count 1 and an endomorphism counts 2.
- This is a locality hypothesis of the same kind as H2: H2 assumes the analogous structure for the background-integral log coefficient, and L assumes it for the first-order insertion of a coefficient perturbation that is nonsmooth only at Σ.
- It is not derived here.

**Parity count.** For a Laplace-type operator, the base dimension of each coefficient type has the parity of its index number:
- metric: 0, with 2 indices;
- connection: 1, with 1 + f indices;
- endomorphism: 2, with f indices.

Here f is the number of fibre indices, which is even for tensor fibres: f = 0 for scalars and ghosts, f = 2 for the connection sector's End(V), V being the vector of the matrix index. In the raw T-language the same holds: T1 has dimension 0 and 2 indices, T2 has dimension 1 and 3 indices, ρ has dimension 0 and no indices.

So I multiplies a jet of dimension δ by (−1)^δ, and a monomial of total dimension d by (−1)^d. This includes background jets: F-jets have even dimension, b-jets have dimension equal to their derivative count, and the fixed tensors (e₂, the normal bivector, δ, ε) are not transformed because I preserves Σ and the slice. Oddness then forces Λ_d = 0 for even d. Hence:
- no d = 0 term: the Λ_UV² area datum of ρ_D equals that of the background integral along every direction;
- no d = 2 term: no logarithmic difference.

So the item-215 log functionals hold for ρ_D along every closed δρ = 0 direction (bosonic sectors) under H2 + L, without H1.

**What survives.** Odd d is allowed. Examples:
- a d = 1 term (order Λ_UV) built from (−,−) jets such as ∂₂δT1^{ij} on Σ, the trace of δT1 along Σ, or δT2 at Σ;
- half-integer finite pieces;
- the finite part, which is non-local.

These are not computed.

**Why it is a selection rule and not a vanishing argument for each jet.** The scalar-sector connection jet ∂₂ω_β (−,−) has d = 2. It is killed by tangential parity (one free tangential index), which is the content of the I-count. The selection rule does not say that the (−,−) data vanish; sym216 (M) shows they do not.

### Dirac sectors (bound)
Spinor coefficients take values in Cl(4). Odd-rank elements (γ^μ, γ^{μνρ}) have odd index number with even base dimension, so the I-count fails. In addition, the OS reflection on spinors and its compatibility with the antiperiodic and periodic gluings are not examined here. The package therefore claims nothing for Dirac sectors. At (6,2) the item-215 fixed-state value −4Y/24π remains conditional on H1 for its Dirac part.

### Lattice confirmation (lattice216.py)
**Model:**
- columns x¹ ∈ Z + ½ (|x¹| < 6), rows x² ∈ {−6..6};
- slice = row 0, A = row-0 sites with x¹ > 0, Σ = origin (between sites);
- fibre NF ∈ {1, 2}: P_f = diag(1, −1) and R_f = −1 for NF = 2 (the fibre is the normal plane);
- background: radial hopping plus m² + μ(r) x̂x̂ᵀ, which is P- and R_π-invariant (asserted), so the kernel is not fibre-diagonal;
- replica: n sheets, row-0 A sites shared between consecutive sheets, row-0 entries split in halves;
- R_n[dM] = −½[Tr(M_n⁻¹dM_n) − n Tr(M_1⁻¹dM_1)], computed exactly with no finite differences.

**Results.** For n = 2, 3 and NF = 1, 2, with random envelope-localised directions (P-breaking), seeds 216 and 90731:

| Check | Statement | Result |
|---|---|---|
| L1 | doubled = background when c_{--} = 0 | |diff| ≤ 2.5e−16 |
| L2 | difference equals the (−,−) difference | holds |
| L2b | background blind to (−,−) | holds |
| L3 | background = mean of the two states | holds |
| L4 | background sees only (+,+) | holds |
| L5 (teeth) | (−,−) difference nonzero | O(10⁻²–10⁻¹), comparable to the response |
| L6 | difference odd under R_π (the reduced-plane image of I) | holds |
| C1 (control) | P-invariant but R_π-breaking background makes L1 fail on a (−,+) direction | fires |
| C2 (control) | P-breaking background makes L1 fail | fires |

### Fork analysis (directive 2026-10-15 / 2026-11-20)
The remaining obstruction is the (−,−) component at odd orders, plus the Dirac part. Its hypotheses and their relaxations:

1. **Bosonic sectors only.** Relaxation: the Dirac OS reflection plus a Clifford parity count, splitting even- and odd-rank coefficients. Explored: no. Odd-rank pieces are exactly where the count fails.
2. **Locality L for the (−,−) insertion.** Relaxation: prove L from a polyhomogeneous cone expansion with coefficients smooth on the blow-up. Avg(εc) is smooth in (r, φ, x^β) on r ≥ 0. Explored: no; it is a standard but nontrivial analysis step.
3. **First order in t.** Relaxation: second order, where ℓ is replaced by a two-point functional. The same P/R_π decomposition applies pairwise. Explored: no.
4. **P pairing with the fibre identified.** Relaxation: the chart-only pairing (L2750), where the doubled coefficients jump. The lemma does not apply because the background is not invariant under the chart-only reflection. Explored: noted only.
5. **Radial block backgrounds.** Relaxation: non-radial F, where R_π-invariance is lost. The lemma needs only P and R_π, so backgrounds invariant under these two keep it. Explored: no.

**Ranked open avenues (derivation-first):**
1. **Dirac sectors at (6,2).** Establish the OS-reflection invariance of the antiperiodic and periodic Dirac replicas and redo the I-count with the Clifford grading. If it succeeds, H1 is removed from the (6,2) fixed-state value −4Y/24π. Gated on the fermion gluing record (appH L2351), not on A.
2. **Derive L** for first-order insertions with coefficients smooth on the blow-up of Σ. It would turn the general-direction statement into an unconditional one at the area and log orders.
3. **The odd-order (Λ_UV) term of ρ_D along (−,−) directions.** This is a new, computable Σ-datum of the true state. It is positive-data-aimed but off the log-order target.
4. Second order in t (pairs of parity components).
5. Bottom: the chart-only pairing. Its likely outcome is a further no-go in a named class.

## Claim classification

| Claim | Class |
|---|---|
| Background (ρ, T1, T2) invariant under P, R_π and rotations, general F, b | established (exact symbolic) |
| Lemma ℓ_n[dbl] = ℓ_n[c_{++}] + ℓ_n[εc_{--}], ℓ_n[c] = ℓ_n[c_{++}], mean over the two states | established derivation (symmetry), within the recorded doubled-data replica, bosonic sectors, Poisson limit, Gaussian order, first order; lattice-confirmed |
| H1 at first order along c_{--} = 0 directions, all cutoff orders | conditional (on the recorded replica and pairing, ass:dictionary, ass:emergent-op), derived within it |
| Witness: P-breaking, rotation-invariant, δρ = 0, Y-density 2∂₃v, D[X] ≠ 0 | established (exact symbolic; nonvanishing at a sample point) |
| All 215 values reached on rotation-invariant directions | established (rotation invariance of Σ-data plus averaging) |
| No Λ_UV² or log difference for general directions | conditional on assumption L (stated) |
| Odd-order terms allowed, finite term unconstrained | established (scope statement) |
| Dirac sectors keep H1 | unresolved (bound) |
| Stationarity, Assumption EE, the emergent metric | unresolved (not addressed) |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`.

**Operation:** insert-only. The new paragraph goes immediately after the item-215 paragraph, whose last sentence is "... They do not establish fixed-volume stationarity of the tensor block or derive Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.", and before the unique two-line anchor (PRE L2906-2907):

```
\paragraph{Nearest published statements and the reduced-action charge mechanism (conditional; not closure).}
The nearest published analogues compute entanglement
```

**Anchor uniqueness:** the anchor occurs once, preceded by a blank CRLF line (asserted in the generator).

**Kept text:** nothing is replaced and every existing sentence stays. The item-211 sentence "For directions that break the reflection of the slice, the integral over the background is not established as the reduced density matrix of the connection sector" stays true: the new paragraph establishes equality of first-order replica partition functions, not of the density matrices, and does not give the modular flow. No stale passage elsewhere.

**Closer:** "Problem~B remains open and PROGRAMME CONDITIONAL." goes from 13 to 14.

**Labels and citations:** no new label and no citation. Refs ass:dictionary, ass:emergent-op and ass:EE are each used once and are defined.

**Pins:**
- PRE: 6568bdcf5f51afcecc49497d348196b3a91af7e6, 1,309,428 B.
- SRC: @@SRC@@.
- INS: @@INS@@.
- POST: @@POST@@.

```latex
@@PAYLOAD@@
```

## Verification scripts

All scripts are in `proposals/216-b-connection-rdm-pbreaking/`. Each is run from the repository root, and every run is capped at 10 min.

| Script | sha1[:12] | What it checks | Re-run | Expected |
|---|---|---|---|---|
| `sym216.py` | @@H:sym216.py@@ | background invariances (B); witness (W); (−,−) data in the class (M); controls C1-C3 | `python proposals/216-b-connection-rdm-pbreaking/sym216.py` | last line `SYM216 PASS 27/27`; checks B, C1 (P-breaking Θ^12 fires), C2 (non-radial fires), W (δρ = 0, (−,−) = 0, P-odd ≠ 0, Δ_⊥δω_34 = 2∂₃v, D[X] = recorded and ≠ 0), C3 (doubled A breaks δρ = 0), M (δρ = 0, nonzero dimension-one (−,−) data) |
| `lattice216.py` | @@H:lattice216.py@@ | lemma, mean identity, teeth, R_π-oddness, two failing controls | `python proposals/216-b-connection-rdm-pbreaking/lattice216.py` and the same with `90731` | `LATTICE216 seed 216 PASS 40/40` and `LATTICE216 seed 90731 PASS 40/40`; L1 diffs ≤ 1e−15 absolute |
| `make216_r1.py` | @@H:make216_r1.py@@ | PRE pin, kit guards and controls, escape survival (rho, bar, epsilon), content pins, overclaim guard, splice, POST by slicing | `python proposals/216-b-connection-rdm-pbreaking/make216_r1.py` | the lines below |
| `test_pins_r1.py` | @@H:test_pins_r1.py@@ | pins and insert-only | `python proposals/216-b-connection-rdm-pbreaking/test_pins_r1.py` | `ALL PINS VERIFIED`, closer 13 → 14 |
| `cert216_r1.py` | @@H:cert216_r1.py@@ | out-of-repo compile certificate | `python proposals/216-b-connection-rdm-pbreaking/cert216_r1.py` | `CERT216-R1 PASS` |

`sym216.py` took 320 s wall time here, which is over the 5-min default cap, so run it under the 10-min cap.

Supporting files: `sym216-output.txt`, `lattice216-output.txt`, `lattice216-seed90731-output.txt`, `make216_r1-output.txt`, `test_pins_r1-output.txt`, `cert216_r1-output.txt`, `splice-r1.txt`, `appH-spliced-r1.tex`, `pins_r1.txt` and `JOURNAL.md`. `proposal-r1.md` is assembled by `build_proposal216_r1.py`, whose latex block equals `payload_src_r1.tex` byte for byte.

**make216_r1.py, kit lines:**
```
@@MAKE@@
```

**cert216_r1.py, CERT lines:**
```
@@CERT@@
```

## Decisions Taken

- **Target: remove H1 rather than look for a P-preserving direction with D[X] ≠ 0** (the alternative in review-215-r1 avenue 3).
  - Reason: the lemma shows the P-breaking part is harmless along R_π-even directions, so no P-preserving witness is needed. Removing H1 covers every value of the 215 functionals, whereas a witness would cover a single direction.
- **Pairing: the recorded P pairing with the fibre identified (L2712), not the chart-only pairing.**
  - Reason: it is the manuscript's definition of ρ_D and the Osterwalder–Schrader-type pairing for the vector index.
  - Recorded in the payload: the chart-only pairing is not treated.
- **General directions: stated as conditional on an explicit locality assumption L, rather than claimed outright.**
  - Reason: Avg(εc_{--}) is nonsmooth at Σ, and the s-expansion of such insertions is not proved here.
  - Why L is acceptable: it is of the same kind as H2, which is already in the manuscript.
- **Dirac sectors excluded explicitly.** Reason: the parity count fails for odd Clifford rank, and the OS reflection on the recorded gluings is not examined.
- **No edge-mode or superselection prescription is used.** The statements concern the Gaussian bulk sectors on the cover with the recorded Dirichlet data. Edge modes are listed as not treated, per the frontier instruction that any prescription must be an explicit hypothesis; none is introduced.
- **Manuscript wording:** "the first/second of the two hypotheses of the preceding paragraph", not H1/H2, because the manuscript has no such labels. The review-215-r2 wording mismatch is flagged here only.

## Milestone assessment

Routine. This is a derivation-grade removal of a hypothesis from a conditional sub-lemma of Problem B (item 215). It is not a critical-path step derived from the matrix theory and does not touch stationarity. Not a breakthrough.

## Status-label recommendation

- **Critical-path list** (ch17 L647-676 and L693-735; the appH ledger labels): A, B, C, D1, E, F, G-derived, N.
- **Affected labels:** none.
- **Problem B stays:** OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Author decision needed

None.

## Remaining open step

**To close Problem B's original target:**
- derive δS_D = 0 for fixed-volume tensor-block variations from the microscopic action;
- give the map g^(0) → g, and not use Assumption dictionary (Problem A first).

**Within this sub-chain:**
1. Dirac sectors: OS-reflection invariance of the Dirac replicas with the recorded gluings, and a Clifford-graded parity count. These are needed for H1-free statements at (6,2).
2. A proof of L.
3. Replica selection at (6,2), which decides between 0 and −4Y (blocked: Dirac gluing and A).
4. H2, second order in t, non-radial F.
5. The induced-action side of A, Y, Z.
6. The odd-order Λ_UV datum of ρ_D along (−,−) directions.

## Special instructions for the gatekeeper

**Must not be asserted:**
- that the background integral is the reduced density matrix. Only the first-order replica partition functions agree, along c_{--} = 0 directions;
- anything about the modular flow;
- any H1-free statement for Dirac sectors or at (6,2) for the Dirac part;
- any statement at odd orders or finite parts for (−,−) directions;
- stationarity or Assumption EE.

**Please re-check:**
1. The lemma's parity bookkeeping: ε is P-odd and R_π-odd; εc_{-+} is R_π-odd; εc_{--} is R_π-even.
2. That ℓ_n is R_π-invariant for the doubled data. The cover's rotation by π does not see the cut location.
3. That I acts on the cover and on the class. ε∘I = −ε, because I flips x².
4. The I-parity count for the connection sector's End(V) coefficients, and that background jets (F even, b with derivative-count dimension) obey (−1)^d.
5. That averaging preserves closedness, δρ = 0 and compact support.

**Suggested off-default runs:**
- lattice216.py with other seeds, e.g. `python proposals/216-b-connection-rdm-pbreaking/lattice216.py 4471`;
- sym216.py is deterministic.
