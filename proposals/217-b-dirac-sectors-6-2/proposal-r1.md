# Proposal 217-b-dirac-sectors-6-2, round 1

## Result

Positive and conditional, with one bounded no-go on the way. The headline is the item-216 removal of the first item-215 hypothesis (H1), now extended to the Dirac sectors, including (N_s, n_D) = (6,2). This required replacing the recorded pairing P by a pairing P_* that is *derived*, not chosen, for the Dirac fields.

1. **Bounded no-go for the recorded pairing P (Dirac part only).**
   - The recorded P is the reflection x² → −x² of the chart and of the matrix index together. It maps the radial-block bivector component Θ^12 to −Θ^12.
   - The bosonic Gaussian coefficient fields (ρ, ρK, ρΘ∂Θ) are even in Θ^12, and so are the coefficient fields of O_f = −(γD)². All of them are P-invariant.
   - The Dirac kernel ρ γ^μ Θ^{μν} ∂_ν is linear in Θ. For every spinor lift of P (both linear lifts; antilinear and adjoint variants reduce to these), the image of the background kernel is the kernel of the reversed orientation.
   - Hence, with P, the doubled Dirac data differ from the background at **zeroth** order along the whole slice. The Dirac part of the P-built replicas is then not the background integral.
   - The hypothesis class is: Poisson limit, Yukawa couplings dropped, radial block class with Θ^12 ≠ 0, the recorded doubled-data construction. Exact symbolic proof (sym217 E); the lattice gives teeth (lattice217 T3).
2. **Derived pairing P_*.** The chart reflection x² → −x² is a symmetry of the background Dirac kernel only together with the matrix-index map ΘPΘ^{-1} = (X_1 → −X_1).
   - This map is unique, since Θ is invertible. It holds for every F and b.
   - P_* = P ∘ (rotation by π of the (1,2) plane of the matrix index alone). It also preserves the bosonic coefficient fields (sym217 E-bos).
   - In the ten-dimensional model, X_1 → −X_1 exchanges the Γ11 chiralities. Pairing it with the reflection of one transverse matrix restores them. That reflection is inert on the background, the directions and the inert-scalar kernels, and its lift is (γ^1γ_5) ⊗ ρ^1 (sym217 H).
3. **The spinor lift is derived, and the data do not depend on it.** This was the pathfinder's "key missing input".
   - The linear lifts of X_1 → −X_1 are c·γ^1 (σ = −1) and c·γ_5γ^1 (σ = +1).
   - With Ψ̄ transformed so that the action is invariant, the kernel maps to σS^{-1}KS. Both lifts agree on Clifford-odd elements and flip sign on even ones.
   - The recorded kernel is Clifford-odd, so its doubled data are lift-independent.
   - Antilinear lifts reduce to linear ones. The antilinear structure B fixing every γ^μ is quaternionic (BB* = −1) and fixes the real span of Clifford products, which is where the kernel coefficients lie.
   - Adjoint variants also reduce, because ∂_ν(ρΘ^{μν}) = 0 for closed ω (ρΘ = −⋆ω), so the kernel is formally anti-self-adjoint.
   - Teeth: a Dirac mass or a Yukawa-type γ_5φ would make the data lift-dependent (sym217 C; lattice217 T1).
4. **Lemma extended to all sectors (exact, first order in t, every integer n ≥ 1, every proper-time limit).**
   - The recorded Dirac gluings have Cartesian monodromy (−1)^{n+1} (antiperiodic polar frame) or +1 (periodic). Both are scalars, so P_*, R_π, the rotations about Σ, and I act on the cover.
   - These maps carry γD to ±γD, so they preserve the less singular extension.
   - The completed replica's E_δ and Ω_δ = π(1−n)γ^{12}δ_Σ are invariant.
   - Therefore ℓ_n[doubled] = ℓ_n[c_{++}] + ℓ_n[ε c_{--}] and ℓ_n[c] = ℓ_n[c_{++}] hold for the whole content with P_*.
   - On rotation-invariant directions c_{--} = 0. So **H1 is derived along these directions for every n_D, at every cutoff order.**
   - With H2, at (6,2) the fixed-state value −4Y/24π, for every value of Y, is the first-order log response along a rotation-invariant direction of the fixed-state replica built on the doubled data of ρ_D defined with P_*.
5. **Clifford-graded I-count.**
   - The lift of I is γ_5, and Ad_{γ5} = (−1)^rank. Counting the rank among the indices, every recorded Dirac jet has I-parity (−1)^{dimension}. This covers the kernel symbol (rank 1, one chart index), the O_f fields (even rank) and Ω_δ.
   - Under the item-216 locality assumption L, applied to the Dirac part, the normalised (−,−) combination has no Λ_UV² term and no log term for every n_D, including (6,2).
   - The 216 caveat that odd rank breaks the count is thereby refined: the count breaks only for terms whose (rank + index) parity differs from their dimension parity. Examples are a mass term or γ_5φ, both absent here.

What is **not** established:
- which replica is Tr ρ_D^n (replica selection, blocked on A);
- the odd-dimension (order Λ_UV) term and the finite term;
- second order in t; non-radial backgrounds; edge modes; Moyal corrections; the measure; the modular flow;
- stationarity; Assumption EE.

Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.

## Target and status

- **Problem B** (appH L2202-2205, verbatim): "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **ch17 L121-137:** "CRITICAL PATH; OPEN." No discrepancy.
- **Original target** (ch17 L121-137; appH Missing step L2225-2234):
  - δS_D = 0 for fixed-volume variations, including the non-conformal tensor block, from the microscopic action;
  - a specified map g^(0) → g;
  - no pre-existing metric.
- **Gating** (ch17 L671-676): a B derivation that uses Assumption dictionary is DERIVED only after Problem A.
- **Critical path** (ch17 L700-735): A, B, C, D1, E, F, G-derived, N. Unchanged.
- **Edge:** B.nonblock-h2-dirac-sectors-6-2-os-iparity (review-216-r2, Open avenue 1).
- **Dependencies used, not re-derived:**
  - item 215 (A, Y, Z; the three replica functionals; (6,2) = −4Y/24π; H1 and H2);
  - item 216 (lemma, assumption L, bosonic statements);
  - the fermion gluing paragraph (L2351-2354);
  - the Dirac content and weights (L2346-2349, L2414-2431);
  - the Dirac fields on the algebra replica (L2611-2632);
  - Ω_δ with 𝒥 → ½γ^{12} (L2421).
- **Classification:** PROGRAMME-CONDITIONAL. The package removes a hypothesis from a sub-lemma; it closes nothing.

## Source reading

**Method:** digest plus targeted reads. DIGEST CURRENT was printed, but the tree is dirty, so I re-hashed appH: a3865d5627f1a11570622a5d6f652ca6f6ad0bd4, 1,317,914 B. I re-hashed again after the usage-limit resume and it still equals PRE.

**Read in full:**
- **appH:**
  - Problem B ledger and Missing step (L2199-2258);
  - fermionic content and fermion replica gluing (L2346-2356);
  - fixed-state log coefficient, contacts and content dependence (L2396-2431);
  - the algebra replica and the Dirac fields on it (L2592-2632);
  - the item-211 tail, items 215 and 216, and the anchor (L2840-2929).
- **appH, targeted greps:** the P, DtN and pairing passages (L2690-2760).
- **ch17:** L115-137 and L640-735.
- **ledger:** ## 215 and ## 216.
- **reviews:** 216-r2 (in full); the 216 proposal r1 (the lemma section).
- **Pointers only:** the frontier edge entry.
- **SME scout Route 2** (Jaffe-Ritter, Kabat, Larsen-Wilczek, Lokhande-Mukhi): not used and not cited. Nonabelian connection backgrounds are not imported.
- **Labels** (label_index): ass:dictionary (ch03:346), ass:emergent-op (ch08:288) and ass:EE (ch06:71) are each defined once.

**Full scan:** not performed. The package is insert-only and changes no definition, assumption, scope or status passage, so 3(c) does not fire. Ordinal 141 is not a 3(a) ordinal.

## Research and reasoning

### Objects
The Dirac kernel is the Poisson limit of Tr Ψ̄Γ^μ[X_μ, Ψ]:
- K = ρ γ^μ Θ^{μν} ∂_ν, where μ is the matrix index (inside γ^μ) and ν is the chart index;
- there is no zeroth-order term, because Yukawa couplings are dropped;
- O_f = −(γD)²;
- the recorded one-loop weight is −½ ln det O_f.

The O_f fields are the second-order part K^{ab}·1 and the first-order part B^b = γ^μγ^ν Θ^{μa} ∂_a Θ^{νb}. The ω and E of the Laplace form are built from these. Each entry is a product of two γ's, so the O_f fields have even rank and commute with γ_5.

A pair (L_c, L_m) acts as follows:
- L_c acts on the chart, L_m on the matrix index;
- the spinor lift satisfies S^{-1}γ^μS = σ L_m{}^μ{}_a γ^a;
- the kernel fields transform as (g·κ)^ν(x) = σ S κ^b(L_c^{-1}x) S^{-1} L_c{}^ν{}_b.

The derivation of this law runs as follows. Ψ'(x') = SΨ(x) and Ψ̄' = Ψ̄ σS^{-1} keep the action invariant. Then σSγ^aS^{-1} = L_m{}^μ{}_a γ^μ, which gives κ^ν(L_c x) = κ[L_m Θ L_c^T]^ν. Invariance holds iff L_m Θ(L_c^{-1}x) L_c^T = Θ(x).

### No-go for P and derivation of P_*
- **P = (P_2, P_2):** P_2 Θ P_2 flips the sign of Θ^12. So P·κ = κ[Θ^12 → −Θ^12] ≠ κ (sym217 E, both lifts).
- **Even fields:** O_f and the bosonic fields contain Θ^12 only in products Θ^12·∂Θ^12. Cross terms Θ^12·∂Θ^34 vanish, because Θ^34 = 1/b(x³,x⁴) and Θ^12 = 1/F(r²). These fields are therefore invariant.
- **Uniqueness:** for L_c = P_2, invariance forces L_m = Θ P_2 Θ^{-1}. For the radial block, J diag(1,−1) J^{-1} = diag(−1,1), so L_m = P_1 for every F and b. The symbolic check is on a constant block: the solution space for S is one line per σ, spanned by lifts of P_1 and not of P_2.
- **Interpretation:** P_* = (P_2, P_1) = P ∘ (1, R_π^{(12)}). The fibre-only rotation preserves the bosonic background fields, because T2 has only matrix components μν ∈ {12, 34}. The check covers ρK and ρΠ∂Θ for P_*, P, R_π and R(α); the chart-only reflection fails, as recorded.

### Lift independence (all lifts)
- **Linear lifts:** S_+ = c γ_5 S_−. On odd elements the kernel map σS^{-1}XS agrees for both lifts; on even elements it flips sign. Ad agrees on even elements. Phases drop out. Checked for P, P_1, R_π, I and R(α).
- **Antilinear lifts:** B with Bγ^{μ*}B^{-1} = γ^μ spans a one-dimensional space, and BB* = −1. It fixes all 16 real products; B' = Bγ_5 gives (−1)^rank. Antilinear lifts therefore act on real-coefficient kernels as linear lifts. Teeth: iγ^{12} is not fixed.
- **Adjoint variants:** Pf(ω)ω^{-1} = −⋆ω, so ∂_ν(ρΘ^{μν}) = −½ε^{μνρσ}∂_νω_{ρσ} = 0 for closed ω. Checked:
  - for a general closed direction (13 monomials × 4 potentials, symbolic);
  - for the radial block with general F and b;
  - teeth: a non-closed direction fails.

  Hence the kernel is formally anti-self-adjoint, and K ↦ −K^† reduces to the identity.
- **Consequence:** the doubled Dirac data are independent of every lift choice. The spinor lift is derived from the recorded Clifford structure and is **not** an extra hypothesis.

### Ten-dimensional chirality
Construction: Γ^μ = γ^μ ⊗ 1_8 and Γ^{4+i} = γ_5 ⊗ ρ^i (with ρ^i the Cl(6) gammas), which gives Cl(10). Results:
- Γ11 anticommutes with every Γ^A;
- both lifts of a single reflection X^1 → −X^1 anticommute with Γ11;
- the lift of the paired reflection (X^1 → −X^1 together with X^5 → −X^5) commutes with Γ11 and equals (γ^1γ_5) ⊗ ρ^1;
- the kernel map of the paired lift on γ^μ ⊗ 1_8 equals that of the 4d lift γ^1γ_5.

The transverse reflection is inert in the recorded setting: X_i = 0 on the background and along the directions, the inert-scalar Gaussian kernels are even, and the Yukawa couplings are dropped.

Not claimed: the decomposition of the 16-component Weyl spinor into the n_D = 2 recorded Dirac fields beyond this tensor-product check.

### Gluings and cover action
- **Recorded fixed-state gluing:** Cartesian monodromy −e^{2πinσ} = (−1)^{n+1} for integer n (L2352). The periodic gluing has +1. Both are scalar multiples of 1.
- **How the maps act:**
  - P_* reverses the sheet order and maps the monodromy η to η^{-1} = η;
  - R_π, the rotations and I commute with a scalar monodromy.
- **Extension:** these maps carry γD to ±γD, so the domain of the less singular extension, which is fixed by the first-order operator, is preserved.
- **Deltas:** E_δ is uniform; Ω_δ = 2π(1−n)(½γ^{12})δ_Σ. Under P_*, Ad(γ_5γ^1)γ^{12} = −γ^{12} while the 12-component of the two-form flips, so Ω_δ is invariant. R_π and I are trivial on γ^{12} and on the normal bivector.
- **Lattice:** the monodromy i (not equal to its inverse) breaks the identity (T2). This matches the recorded remark that "a holonomy in the gluing … breaks these statements" (L2721).

Note on the continued n: −e^{2πinσ} lies in the group generated by γ^{12}, and P_* conjugates it to its inverse. I do not claim anything at non-integer n.

### Lemma (Dirac extension) and H1
The item-216 proof carries over word for word:
- background invariance under P_* and R_π;
- invariance of ℓ_n;
- the (P_*, R_π) decomposition;
- ε∘P_* = ε∘R_π = −ε.

For the Dirac part, ℓ_n is the first-order insertion of the kernel-field change, regulated by one proper-time limit on O_f. Rotation-invariant ϖ gives rotation-invariant Θ_t, hence rotation-invariant kernel fields (with the spinor lift exp(α/2 γ^1γ^2)), hence R_π-even fields, hence c_{--} = 0.

The item-216 rotation-average argument (the data A, Y, Z depend only on the rotation average) reaches every value of (A, Y, Z). So at (6,2), every value of −4Y/24π is attained on directions where H1 now holds for the full content.

### I-count
- **Lift and action:** I = (−1, −1) with S_I = γ_5 and σ = +1. Ad_{γ5} = (−1)^rank.
- **Kernel:** I·κ(x) = −γ_5κ(−x)γ_5 = κ(−x). The value has parity +1 and the jets have (−1)^k, so the dimension is 0 as expected.
- **O_f:** K[Θ(−x)](x) = K[Θ](−x) and B[Θ(−x)](x) = −B[Θ](−x).

These were checked for a general quadratic Θ field with symbolic coefficients (sym217 G). The I-parity is (−1)^{indices + rank + derivatives} = (−1)^δ, which is the 216 count with rank counted as indices. Under L for the Dirac part, Λ_d = 0 for even d.

Teeth: a mass term m(x)·1 and γ_5φ(x) both have dimension 1 but I-parity +1 (G5).

### Lattice (lattice217.py)
**Model:**
- the kernel-level Dirac operator of a radial block in the (x¹,x²) plane, with the (x³,x⁴) block at fixed momentum as the on-site term iθ'(k₄γ³ − k₃γ⁴);
- a symmetrised generic Clifford-odd term;
- a 4-component fibre and 2n sheets glued at A with scalar monodromy η;
- R_n = Tr(K_n^{-1}dK_n) − n Tr(K_1^{-1}dK_1).

**Results**, for n = 2, 3 and η = ±1, seeds 217 and 90731: 48/48 checks pass.

| Check | Statement | Result |
|---|---|---|
| L0 | the two lifts give identical doubled data | max block diff 0 |
| L1-L4 | identity, (−,−) carrier, mean of the two states, background sees only (+,+) | ≤ 1e−14 relative |
| L5 | (−,−) teeth | O(1) |
| T1 | Clifford-even direction: lift-dependent doubled data | fires |
| T1b | its first-order datum vanishes on the odd background | holds; the mass enters first at second order |
| T2 | monodromy i | fires |
| T3 | recorded P: background not invariant, R_n changes | fires |
| T4 | R_π-breaking background | fires |

### Fork analysis (directives 2026-10-15 and 2026-11-20)
The no-go for P depends on four hypotheses:
- (a) the pairing transforms the matrix index together with the chart;
- (b) the kernel is linear in Θ;
- (c) Θ^12 ≠ 0 on the slice;
- (d) Yukawa couplings are dropped.

Relaxations:
- (a): relaxed by P_*. This was explored here and is positive.
- (b): one could work with O_f-level doubled data only. That is not a fermionic state, so I did not pursue it.
- (c): intrinsic to the class.
- (d): Yukawa terms vanish on the background and along the directions.

Remaining open avenues, ranked derivation-first:
1. **Replica selection at (6,2)** (0 vs −4Y). Blocked on Problem A. What transfers from this package:
   - the Dirac doubled data are lift-independent;
   - the selection question is now posed for ρ_D defined with P_* without H1.
2. **Prove L** (polyhomogeneous expansion). This now covers the Dirac part too: same edge, wider payoff.
3. **The d = 1 Σ-datum** along (−,−) directions, Dirac included.
4. **Second order in t.** At this order the Clifford-even (mass-type) structure enters (T1b).
5. **(Bottom) the pairing P for Dirac fields.** Its zeroth-order slice jump of the orientation is a further no-go class. Not proposed as a next package.

## Claim classification

| # | Claim | Class |
|---|---|---|
| 1 | Recorded P maps the Dirac background kernel to the reversed orientation; O_f and bosonic fields invariant | established (exact symbolic, general F and b) |
| 2 | The matrix-index map making x² → −x² a kernel symmetry is uniquely X_1 → −X_1 | established (algebra; symbolic on a constant block) |
| 3 | P_* preserves the bosonic, kernel and O_f fields of the radial block class | established (symbolic, general F and b) |
| 4 | Lift independence of the doubled kernel data (linear, antilinear, adjoint) | established (Clifford algebra and the divergence identity) |
| 5 | 10d: single reflection flips chirality; paired lift (γ^1γ_5) ⊗ ρ^1 | established (explicit representation) |
| 6 | Scalar monodromy ⇒ P_*, R_π, I act on the Dirac covers; extension and deltas preserved | established (argument; lattice confirms the monodromy part) |
| 7 | Lemma ℓ_n[dbl] = ℓ_n[c++] + ℓ_n[εc--] for the Dirac part, P_* pairing | established within the class (argument of 216; lattice) |
| 8 | H1 derived on rotation-invariant directions for every n_D, incl. (6,2) | conditional (on the recorded replicas, the P_* definition of ρ_D, ass:dictionary, ass:emergent-op) |
| 9 | (6,2) −4Y/24π = log response of the P_*-doubled fixed-state replica | conditional (H2) |
| 10 | No Λ² and no log in the (−,−) combination, Dirac part | conditional (L applied to Dirac) |
| 11 | Which replica is Tr ρ_D^n; d = 1 and finite terms; stationarity | unresolved |

## Proposed changes

**File:** chapters/appH-microscopic-proofs.tex. The change is insert-only, with nothing replaced.

**Anchor:** the unique two-line anchor at PRE L2928:
- `\paragraph{Nearest published statements and the reduced-action charge mechanism (conditional; not closure).}`
- `The nearest published analogues compute entanglement`

It sits directly after the item-216 paragraph, whose closer "…or derive Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL." is followed by a blank CRLF line.

**Kept:** all existing text, including the item-216 sentence "for \(n_D>0\), and hence at \((N_s,n_D)=(6,2)\), the Dirac part of the functionals keeps the first hypothesis". That sentence stays correct for the pairing P. The new paragraph states the P_* result and the P no-go.

**Refs:** ass:dictionary, ass:emergent-op and ass:EE, all verified. No \label and no \cite.

```latex
\paragraph{Dirac fields and the reflection of the slice (conditional; not closure).}
Keep the setting of the preceding paragraph and add \(n_D\) Dirac fields with the kernel \(\rho\,\gamma^\mu\Theta^{\mu\nu}\partial_\nu\) of the paragraph on fermionic content, the Yukawa couplings dropped, and \(\mathcal O_f=-(\gamma^\mu D_\mu)^2\). The kernel is linear in \(\Theta\) and its coefficients have odd Clifford rank; the coefficients of \(\mathcal O_f\) have even rank, since \(\gamma_5=\gamma^1\gamma^2\gamma^3\gamma^4\) commutes with \(\mathcal O_f\).

\emph{Orientation.} The reflection \(P\) of the chart and the matrix index maps \(\Theta^{12}\) to \(-\Theta^{12}\). The bosonic coefficient fields and those of \(\mathcal O_f\) are even in \(\Theta^{12}\) on the radial block class and are invariant, but for every spinor lift of \(P\) the image of the background kernel is the kernel with \(\Theta^{12}\) reversed. With \(P\) the doubled Dirac data therefore differ from the background at zeroth order along the whole slice, and the Dirac part of the replicas built with \(P\) is not the integral over the background. The reflection \(x^2\mapsto-x^2\) of the chart is a symmetry of the background kernel only together with the map \(\Theta P\Theta^{-1}\) of the matrix index, the reflection \(X_1\mapsto-X_1\), for every \(F\) and \(b\). This pair, \(P_\ast\), is \(P\) composed with the rotation by \(\pi\) of the \((1,2)\) plane of the matrix index alone, and it also preserves the bosonic coefficient fields.

\emph{Spinor lifts.} The linear maps \(S\) with \(S^{-1}\gamma^\mu S=\sigma\,L^\mu{}_a\gamma^a\) for the matrix part \(L\) of \(P_\ast\) are the multiples of \(\gamma^1\) (\(\sigma=-1\)) and of \(\gamma_5\gamma^1\) (\(\sigma=1\)). With \(\bar\Psi\) transformed so that the action is invariant, the kernel maps to \(\sigma S^{-1}KS\), and the two lifts agree on elements of odd rank and differ by a sign on even ones. The doubled kernel data are therefore independent of the lift. Antilinear lifts give the same data: the antilinear map that fixes every \(\gamma^\mu\) is quaternionic and fixes the real span of the Clifford products, where the kernel coefficients lie. So do lifts composed with the adjoint, because \(\partial_\nu(\rho\,\Theta^{\mu\nu})=0\) for closed \(\omega\) makes the kernel formally anti-self-adjoint. A Dirac mass, or a Yukawa-type term \(\gamma_5\phi\), would make the data depend on the lift. In the ten-dimensional matrix model the reflection \(X_1\mapsto-X_1\) exchanges the two chiralities. Composed with the reflection of one transverse matrix, which leaves the background, the directions and the kernels of the inert scalars unchanged, it preserves them, and its lift is \(\gamma^1\gamma_5\) times a flavour matrix that drops out of the flavour-blind kernel.

\emph{Gluings and the first-order identity.} At integer \(n\) the recorded Dirac gluings have the Cartesian-frame monodromy \((-1)^{n+1}\) (antiperiodic polar frame) or \(+1\) (periodic), a multiple of the identity. So \(P_\ast\), the rotations about \(\Sigma\) and \(I\) act on the cover; they carry \(\gamma^\mu D_\mu\) to \(\pm\) itself, so they preserve the less singular extension. They also preserve the uniform \(E_\delta\) and \(\Omega_\delta=\pi(1-n)\gamma^{12}\delta_\Sigma\), because \(\gamma^{12}\) and the normal component of a two-form change sign together. The argument of the preceding paragraph then applies to the Dirac part with each of the three recorded gluings, for every integer \(n\ge1\) and every value of the proper-time limit, with \(P_\ast\) in place of \(P\). It applies equally to the bosonic part, since \(P_\ast\) commutes with \(R_\pi\) and \(I\). Along directions invariant under the rotations about \(\Sigma\), \(c_{--}=0\) for the whole content. With \(P_\ast\), the first of the two hypotheses of the paragraph on mixed-component directions is therefore derived along these directions for every \(n_D\), at every order in the cutoff. With the second, at \((N_s,n_D)=(6,2)\) the fixed-state functional \(-4\mathsf Y/24\pi\), for every value of \(\mathsf Y\), is the first-order logarithmic response along a rotation-invariant direction of the fixed-state replica built on the doubled data of \(\rho_D\) defined with \(P_\ast\).

\emph{Inversion parity.} The lift of \(I\) is \(\gamma_5\), and conjugation by it multiplies an element of Clifford rank \(r\) by \((-1)^r\). With the rank counted among the indices, \(I\) multiplies a jet by \((-1)^\delta\), where \(\delta\) is its dimension. This holds for the kernel (rank one, one chart index, dimension zero), for the coefficients of \(\mathcal O_f\), whose ranks are even, and for \(\Omega_\delta\). The parity count of the preceding paragraph therefore holds for the Dirac part. Under the locality assumption stated there, applied to the Dirac part, the combination \(\ell_n[\epsilon\,c_{--}]-n\,\ell_1[\epsilon\,c_{--}]\) has no term of order \(\LUV^2\) and no logarithmic term for every \(n_D\), including \((6,2)\). A mass term or a term \(\gamma_5\phi\), of even rank and dimension one, would break this count.

The lift relations, the invariance of the kernel and of the fields of \(\mathcal O_f\) under \(P_\ast\), \(R_\pi\) and the rotations, the failure of the kernel under \(P\), the uniqueness of \(X_1\mapsto-X_1\), the divergence identity and the parities were checked in exact symbolic arithmetic for general \(F\) and \(b\). On a lattice cover with the Dirac kernel of a radial block and monodromy \(\pm1\), the first-order identity, the mean over the two states and the independence of the lift hold to rounding for \(n=2,3\). The identity fails for the monodromy \(\mathrm i\) and for a background that breaks \(R_\pi\), and with \(P\) in place of \(P_\ast\) the doubled data differ from the background.

These statements are for the Poisson limit, the Gaussian order, one loop, \(\alpha=1\), radial block backgrounds, first order in \(t\), the three recorded replicas with the recorded Dirac gluings at integer \(n\), the Yukawa couplings dropped, and the pairing \(P_\ast\). They do not decide which replica is \(\operatorname{Tr}\rho_D^n\), do not treat the pairing \(P\) for the Dirac fields beyond the statement above, terms of odd dimension, the finite term, second order in \(t\), non-radial backgrounds, edge modes, Moyal corrections or the measure of the matrix integral, and do not give the modular flow of \(\rho_D\). The wedge is a region of the chart of the Poisson limit, which uses Assumption~\ref{ass:dictionary}, and its identification with a region of the emergent spacetime uses Assumption~\ref{ass:emergent-op}. They do not establish fixed-volume stationarity of the tensor block or derive Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME CONDITIONAL.
```

(The block above is the exact content of payload_src_r1.tex, sha1 0564cee3…. That file is authoritative.)

**Stale passages elsewhere:** none are made false.
- The item-216 sentence on the Dirac part is still correct for the pairing P, and the new paragraph states the P result explicitly.
- The ledger ## 217 entry should record the P no-go and the P_* pairing.

## Verification scripts

| Script | Checks | Expected |
|---|---|---|
| sym217.py | A Clifford; B lift spaces (P, R_π, I, R(α), P_1) and explicit lifts; C lift (in)dependence, with teeth; D antilinear/quaternionic, with teeth; E P_*/R_π/R(α) invariance (kernel, O_f), recorded P fails (kernel) / O_f holds, reversed-orientation identity, I maps the class, x₂-dependent teeth, uniqueness, bosonic fields, chart-only teeth; F divergence identity, with teeth; G I-parities for general quadratic Θ, with mass/Yukawa teeth; H 10d chirality and paired lift | `SYM217 PASS 61/61` (about 50 s); the E I-check uses a rational b with even and odd parts, and general Θ is covered by G |
| lattice217.py [seed] | L0-L5, T1, T1b, T2, T3, T4 for n = 2, 3 and η = ±1 | `LATTICE217 seed 217 PASS 48/48`; seed 90731 48/48 |
| edit217_r1.py | byte-safe wording edits to the source (idempotent) | `SRC bytes 6798 backslashes 328` |
| make217_r1.py | kit selftest; PRE pin; anchor; guards and controls; splice; POST by slicing | CLEAN; POST caadd596…; closer 14 → 15 |
| test_pins_r1.py | PRE/SRC/INS/POST pins; insert-only; position; closer count; controls | `ALL PINS VERIFIED` |
| cert217_r1.py | out-of-repo compile: 4 passes, probes, negative probes, overfull scan | `CERT217-R1 PASS`; 0 undefined; Overfull > 2pt: 0 (max 0.000pt); 569 pp |

### Reproduction pack
```
python -u proposals/217-b-dirac-sectors-6-2/sym217.py          # cap 600 s; SYM217 PASS 61/61
python proposals/217-b-dirac-sectors-6-2/lattice217.py          # LATTICE217 seed 217 PASS 48/48
python proposals/217-b-dirac-sectors-6-2/lattice217.py 90731    # LATTICE217 seed 90731 PASS 48/48
python proposals/217-b-dirac-sectors-6-2/make217_r1.py          # payload guards: CLEAN; POST caadd596...
python proposals/217-b-dirac-sectors-6-2/test_pins_r1.py        # ALL PINS VERIFIED
python proposals/217-b-dirac-sectors-6-2/cert217_r1.py          # CERT217-R1 PASS
```

**Invariants:**

| Item | Value |
|---|---|
| Lifts of X_1 → −X_1 | γ^1 (σ = −1), γ_5γ^1 (σ = +1); S_+S_−^{-1} = −γ_5 |
| Lift of I | γ_5 |
| Lift of R_π | γ^1γ^2 |
| Antilinear structure | BB* = −1 |
| Matrix-index map for the chart reflection | Θ P_2 Θ^{-1} = diag(−1,1,1,1) |
| Divergence identity | Pf(ω)ω^{-1} = −⋆ω |

**Pins:**

| Pin | sha1 | Size |
|---|---|---|
| PRE | a3865d5627f1a11570622a5d6f652ca6f6ad0bd4 | 1,317,914 B |
| SRC | 0564cee3e05dfee40573a2fb703f570b29be1885 | 6,798 B (LF) |
| INS | 0f1b05ed2ab9b6b07977a3edcdf0dd7d0afc53a3 | 6,814 B, 15 CRLF incl. trailing blank |
| POST | caadd596a9057e74d1f67f61e896b94e393c27ee | 1,324,728 B |

- Anchor at PRE L2928; payload at POST L2928-2942.
- Closer count 14 → 15.

**Script sha1:**

| Script | sha1 |
|---|---|
| sym217.py | ba0628a72547 |
| lattice217.py | f1bf392aeb13 |
| make217_r1.py | cb728c00fa25 |
| test_pins_r1.py | cb71d28d74bd |
| cert217_r1.py | 75c30781e9dc |
| edit217_r1.py | 2287ce3f15ba |

**Kit lines** (from make217_r1-output.txt):
- `SELFTEST PASS (23 positive controls fired…)`;
- `payload guards: CLEAN`;
- 23 `CTRL-FIRED` lines;
- the generator's own controls: escape survival (rho, bar, epsilon, gamma), overclaim, label, anchor uniqueness, blank-line join, idempotence.

## Decisions Taken

1. **Pairing for the Dirac sector: P_*, not P.**
   - Reason: P is not a symmetry of the background Dirac kernel, so the doubled-data construction with P is a transition-matrix-type object for the fermions.
   - The matrix-index map is uniquely forced (ΘPΘ^{-1}), so P_* is derived rather than chosen. It favours the derivation because H1 then extends to the full content, incl. (6,2).
   - Rejected: (i) O_f-level doubling, which is not a fermionic state, since the doubled kernel squared ≠ doubled O_f by slice terms; (ii) the chart-only reflection, which makes the bosonic coupling jump, as recorded.
2. **The spinor lift is derived, not assumed.** All lift choices give the same data, so no hypothesis is introduced.
3. **Record the P no-go inside the same paragraph, as one sentence plus scope.** It is not a separate package, because it is a by-product of the positive route.
4. **The 10d chirality remark is one sentence.** I do not claim the full 16-component reduction.

## Milestone assessment
Routine. This is a conditional hypothesis removal in a B sub-lemma. No critical-path step is derived from the matrix theory, and it is not a breakthrough.

## Status-label recommendation
The current critical path from ch17 L700-735 is A, B, C, D1, E, F, G-derived, N. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change is proposed.

## Author decision needed
None. The pairing choice for the Dirac sector is forced, and it is recorded in Decisions Taken.

## Remaining open step
- Replica selection at (6,2) for ρ_D defined with P_*, which decides 0 vs −4Y. Gated on A.
- Proof of L, which would make the general-direction statement unconditional for all sectors.
- The d = 1 and finite terms; second order in t; non-radial backgrounds; edge modes; Moyal corrections; the measure; the modular flow of ρ_D.
- Then fixed-volume stationarity of the tensor block from the matrix action, the area term relative to the emergent metric, and Assumption EE as a lemma, without Assumption dictionary.

## Special instructions for the gatekeeper
- Re-derive the no-go: P_2ΘP_2 flips Θ^12, and the kernel is linear in Θ. Check that O_f is even on the radial class (the cross terms vanish because of the separated variables).
- Re-derive the uniqueness L_m = ΘP_2Θ^{-1} = P_1 and the kernel transformation law (the σ placement).
- Check lift independence on odd elements and the reduction of antilinear lifts (quaternionic B).
- The statement "H1 derived" is for ρ_D **defined with P_***. Do not let it be read as a statement about the recorded P for Dirac fields. Item 216's bosonic statements with P are untouched; with P_* they hold as well.
- Do not assert replica selection, closure, stationarity or a label change.
- sym217 runs in about 50 s (cancel-based simplification). The I-class check in E uses a concrete rational b; the general-Θ I-parities are in G.
- Off-default values: lattice seed 90731 and η = −1 at n = 3 (the graded-type gluing).
