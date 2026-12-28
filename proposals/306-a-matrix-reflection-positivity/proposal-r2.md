# Proposal 306-a-matrix-reflection-positivity, round 2 (proposed ordinal 219)

## Round-2 response to review-r1 (ACCEPT WITH REQUIRED REVISIONS; F1 major, F2 minor, F3 batched)

- **F1 (major), applied verbatim.** I checked each replacement before applying it and found no error.
  - Replacement 1. The lemma now assumes `S_2(f∘A) = S_2(f)` for all `f`. Check of the parenthetical "hence an isometry of the metric of `S_2`, which restricts to `G^{-1}` on `Pi`":
    - Under the Weyl map, `θ_1∂_1, θ_1∂_2, θ_2∂_3, θ_2∂_4` act as `±i ad_μ` (item 217, L3120). So the symbol form of `S_2` is `∫ (g^{μν} ∂_μ f̄ ∂_ν f + m^2|f|^2)`, up to the positive Weyl normalisation, with inverse metric `g^{-1} = diag(θ_1^2, θ_1^2, θ_2^2, θ_2^2)`.
    - Its restriction to `Pi = {x^2 = 0}` in `(x^1, x^3, x^4)` is `diag(θ_1^{-2}, θ_2^{-2}, θ_2^{-2})`. This is the inverse of item 217's `G^{ij} = diag(θ_1^2, θ_2^2, θ_2^2)` (L3113), that is, the metric `G^{-1}`.
    - For affine `A = (M, b)`, `S_2(f∘A) = S_2(f)` for all `f` forces `|det M| = 1` (mass term) and `M g^{-1} M^T = g^{-1}` (gradient term). So `A` is an isometry of `g`. The "hence" is correct, and the converse also holds.
  - Replacement 2. Both instances named, the inner π-rotation composed with `†` and the transpose in both number bases, leave `S_2` invariant: the rotation acts in the `(x^1, x^2)` plane, where `g` is `θ_1^{-2}·1`, and the transpose acts by `diag(1, -1, 1, -1)`. So "among them" stays true.
  - Replacement 3 restricts the quartic conclusion to the same class.
  - Effect: the no-go claims now carry exactly the hypothesis the proof uses. In the proposal I made the matching edits to Result items 2 and 4, to (3) and to the claim table.
  - Token pins are unchanged (`\varrho`=14, `\theta`=9, `\Theta`=5, `\mathrm`=30). New pins: `\mathbb`=1, `S_2`=11, `\circ`=8, `\Pi`=2.
- **F2 (minor), fixed.** In the reproduction pack:
  - the PASS-line counts are now 83 (defaults) and 75 (`--offdef`);
  - the D1 range is now 1.67e-5 to 2.54e-3;
  - the pack now says that D1 is PSD by construction. The test is a positive-weight sum of rank-one terms from the discretised factorization, so it re-checks that factorization and nothing more. The independent content is in the teeth (D2, D2b, D3, D4, D5t, D6) and in the analytic factorization (Research §2).
  - I re-ran `verify_306.py` on defaults: rc 0, 83 `^PASS` lines, `ALL PASS`.
- **F3 (minor, batched).** Recorded under "Batched follow-up" below. It is not part of this payload.


## Result

The H3 composite does not work as stated. A different map built from the matrices does, at the Gaussian order:

1. **ESTABLISHED (exact): a matrix-level reflection for the Gaussian measure.**
   - Definition. Take the partial transpose `rho` on the `(X^1,X^2)` tensor factor of `H = H_12 (x) H_34`, built with the antiunitary `K` that satisfies `K X^1 K^-1 = X^1` and `K X^2 K^-1 = -X^2`. It uses only the coordinate matrices, and `K` is unique up to a phase.
   - Properties:
     - it is a linear HS-isometric involution and commutes with the dagger;
     - it anticommutes with `J_2` and `ad_1`, and commutes with `J_1, J_3, J_4` and `ad_2, ad_3, ad_4`;
     - on Weyl symbols it acts as `x^2 -> -x^2`.
   - It is **not** an algebra (anti-)automorphism, so the det-1 obstruction at L6576 does not apply to it.
   - The Euclidean Gaussian measure `e^{-S_2}` about the constant block is reflection positive for `(rho, 1_(0,inf)(J_2))`. This holds for the whole Gaussian measure, not only for its two-point function.
   - OS reconstruction then produces, from matrix data, the Hilbert space, the vacuum and `H >= 0`, with `e^{-sH}` coming from the inner translations `Ad e^{-isX^1/theta_1}`. These are the free field of `G^{-1}` on `Pi` with time `x^2`.
   - Consequence: **the first input of item 217 (OS reconstruction) becomes matrix-derived for one scalar component, at the constant block and the Gaussian order.** The time-zero/wedge equality is still an input.
2. **BOUNDED NO-GO (exact): H3 as stated fails.**
   - The inner pi-rotation composed with the dagger acts on Hermitian fluctuations as the rotation by pi about the edge. That rotation is not reflection positive for either the half `x^2>0` or the half `x^1>a`; an odd test function gives exactly minus the positive form.
   - General lemma: for a half-space positive half and an affine map `A` of `R^4` that leaves `S_2` invariant (an isometry of the metric of `S_2`, which restricts to `G^{-1}` on `Pi`), positivity holds **iff** `A` is the reflection across the boundary (`det A = -1`).
   - So no map induced by an algebra (anti-)automorphism that leaves `S_2` invariant gives a reflection-positive Gaussian with a half-space positive half. This covers the H3 composite and the full transpose; L6576 forces their determinant to be 1.
   - Hypothesis class: half-space positive halves; maps acting on symbols by affine maps leaving `S_2` invariant (optionally composed with conjugation); the free Gaussian measure.
3. **ESTABLISHED (exact, Gaussian): the relaxation that survives for H3.** On time-zero data supported in `R_a`, the rotation form is positive. Its kernel is `K_0`-Bessel, which is a Laplace transform of a positive measure. This is the Euclidean form of `Delta^{1/2} >= 0` on time-zero field vectors. It does not construct a state space.
4. **BOUNDED NO-GO (exact), quartic.**
   - `rho` maps `star_Theta` to `star_{P Theta P}`, which reverses `theta_1`. The commutator square `||[u,v]||^2` therefore changes: for plane waves the mean densities differ by `sin(theta_1 kappa^2) sin(theta_2 lambda^2)`.
   - In the class of affine point maps composed with an orthogonal index map and conjugation, invariance of the commutator square forces `M Theta M^T = +-Theta`, hence `det M = 1`. Gaussian half-space positivity forces `det = -1`.
   - So no map in this class that leaves `S_2` invariant does both. Beyond the Gaussian order the reconstruction stays an input.
5. **Orientation (question 4).** At finite N, the printed `e^{iS}` and its conjugate `e^{iS_L}` both reach the same Euclidean weight `e^{-S_E}` on the Section-E contours, with conjugate phases (conditional for N>=3). So the positivity statement does not depend on the orientation. It does not fix the item-216 sign. The passage from finite N to the N=infinity constant block is not made.
6. **OPEN.** The interacting measure: RP under any reflection; the nonconstant background; the time-zero/wedge equality.

Problem A remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. Nothing is closed.

## Target and status

- **Problem A** (appH L15-24, ledger label): Status OPEN, Priority CRITICAL PATH for the matrix-derived label, Completion PROGRAMME CONDITIONAL.
- **Original target** (Ch17 `sec:ch17-done`, Problem A item): "Assumption ass:dictionary is derived, or the chains of the other items are re-derived without invoking it." The appH ledger matches; no discrepancy found.
- **Sub-target.** Route (b), sub-problem 2 (appH Missing step L3148ff): an error-controlled identification of the `K_0`-generated inclusion with the modular Hamiltonian, for the general matrix model.
- **Item 217** (L3111-3146) has two inputs: (i) the free field reconstructed from the Euclidean Gaussian measure, which is the reconstruction input of L6588 (sec:status-B, "The reconstruction is an input here ... not inherited from a reflection of the matrix integral, by the statement on the matrix algebra"); (ii) the time-zero/wedge equality.
- **Dependencies.**
  - Item 217's BW step needs the state space.
  - BW beyond the Gaussian order needs an interacting state space (L3141 caveat).
  - R-b2 as a whole also needs nonconstant backgrounds (R-b1).
- **This package.** It is DERIVED within the class for input (i) at the Gaussian order (one scalar, constant block). It is PROGRAMME-CONDITIONAL for everything downstream: input (ii), BW, and the emergent reading through ass:emergent-op and ass:lorentzian.

Critical-path set re-derived from Ch17 L716-750 and the ledger: A, B, C, D1, E, F, G-derived, N. This matches CLAUDE.md.

## Source reading

Digest + targeted reads. `make_digest --check` printed `DIGEST CURRENT`; the tree is dirty, so that line is not evidence of freshness. I re-hashed appH at the start against PRE `29a4deab.../1737225`, and it matched.

Read in full:
- appH: L1-40 (A ledger); L3083-3110 (item 216); L3111-3146 (item 217); L3148-3178 (Missing step); L3895-3945 (Jordan cut); L6207-6232 (Renyi trace, constant Theta); L6573-6590 (conjugate of the half-space state: the L6576 statement on the matrix algebra, L6578 gauge selection of `P_*`, L6584 reflected two-point forms, L6588 scope and the input sentence); L7889-7905 (regulated Lorentzian integral, Definition (A)).
- ch03 L125-215; appA L150-170 (`S_E = -iS_L`); Ch17 L705-740.
- proposals: 304 review-r2 (relaxations ranked, H3); 304 proposal-r2 (H3 lines).
- The SME scout `reports/sme-scout-20261227-2000.md` has no reflection-positivity route.

The 302 review-r3 was not re-read in full. Its route-(a) R0/R1c decision is not affected by this package.

**Line-number note.** The orchestrator pointed to "L6511-6527" and "L6140-6176". In the current tree those passages are at L6573-6588 (conjugate of the half-space state) and L3895ff (Jordan cut). L6140-6176 currently holds the Problem B measure-Jacobian paragraphs.

## Research and reasoning

### (1) Matrix-level reflection and positive half

At the constant block the representation is irreducible, since the Weyl map is unitary from HS to `L^2(R^4)` (Renyi paragraph, L6208). So `H = H_12 (x) H_34`, with the two Heisenberg pairs generating commuting type-I factors.

`K` is an antiunitary on `H_12` with `K X^1 K^-1 = X^1` and `K X^2 K^-1 = -X^2`. In the Schrodinger representation in `q` of `X^1` it is complex conjugation, and also in the number basis of `X^1 + iX^2`. If `K'` is another such map, `K' K^-1` is a unitary commuting with the irreducible pair, hence a phase. The phase drops out of `A -> K A^dag K^-1`.

Define `rho = t (x) id`, where `t(A) = K A^dag K^-1` is a linear unitary on `HS(H_12)`.

Identities (exact; script section A, truncated Fock, where they hold exactly because truncated `X^1` is real symmetric and truncated `X^2` is imaginary antisymmetric):
- `rho L_{a(x)1} = R_{a^t (x) 1} rho`, and `(X^1)^t = X^1`, `(X^2)^t = -X^2`. Hence:
  - `rho ad_1 = -ad_1 rho`;
  - `rho ad_2 = +ad_2 rho`;
  - `rho J_1 = J_1 rho` and `rho J_2 = -J_2 rho`;
  - the operators of the 34 factor commute with `rho`.
- Symbol action (sympy, section B). In the Weyl kernel `K(q',q'') = (2 pi theta)^-1 ∫ f((q'+q'')/2, p) e^{ip(q'-q'')/theta} dp`, transposition is `p -> -p`, that is `x^2 -> -x^2`. I checked this on a generic Gaussian symbol with linear terms; a control shows it differs from `f` itself.
- `rho` is neither an automorphism nor an anti-automorphism (A4, with a control showing the full transpose is an anti-automorphism). So the L6576 class, "linear or antilinear automorphism or anti-automorphism ... affine on generators", does not contain it. **No contradiction with L6576.**
- Inner translations `T_s = Ad e^{-isX^1/theta_1}` shift `X^2` by `s`, and `rho T_s = T_{-s} rho` (A5).
- **Positive half.** `P_+ = 1_(0,inf)(J_2)` is matrix-defined, since `J_2 = (L+R)/2` of `X^2`. Under the Weyl map it is the set of symbols supported in `x^2 > 0`.

### (2) Gaussian reflection positivity, then OS reconstruction

`S_2 = (1/2g^2) Σ_mu ||[X^mu,phi]||^2 (+ m^2/(2g^2)||phi||^2)`. It is invariant because `rho` is an HS isometry and each `ad_mu` is mapped to `±ad_mu` (A3).

Mixed representation:
- the covariance is `(-theta_1^2 d_2^2 + omega^2)^-1`, with kernel `e^{-omega|s-s'|/|theta_1|}/(2|theta_1| omega)` and `omega^2 = G^{ij}k_ik_j + m^2` (G as in item 217);
- for `f` supported in `x^2>0`, the reflected form factorizes: `∫∫ conj f(x̄) C f = c ∫ d^3k/omega |∫ f e^{-omega y^2/|theta_1| - i k·y⃗}|^2 >= 0`.

This is the standard free-field computation. It is re-checked numerically as Gram-matrix PSD tests (D1), across 3 default and 2 off-default parameter sets that include negative `theta_1`, negative `theta_2`, `m^2 > 0` and several `a`. A teeth test (D6) uses the same reflection with test functions that straddle the slice, and the Gram matrix comes out indefinite.

A Gaussian measure is reflection positive iff its covariance is: `E[conj(Theta F) F]` on the exponentials `e^{i phi(f)}` reduces to the covariance form, which is the standard Glimm-Jaffe lemma. I did not re-verify a page or theorem number, so I cite the OS papers for the reconstruction, not for this lemma; the lemma is a two-line computation on exponentials. The OS reconstruction then gives:
- `H_OS` = the Fock space over `L^2(R^3, d^3k/omega)`;
- `H = dGamma(omega/|theta_1|)`, the generator of `x^2`;
- the generator of `tau = x^2/theta_1` is `dGamma(omega)`, consistent with `H_{R_a}` in item 217.

### (3) H3 composite and the general half-space lemma

`Ad e^{i pi Q_a}` acts on symbols as `f∘R`, with `R` the rotation by pi about `(a,0)` in the (1,2) plane (item 217). The dagger acts on symbols as conjugation. So the composite is `f -> conj(f∘R)`, which is trivial on Hermitian fields.

Lemma (half-space).
- Let `H` be an open half-space and `A` an affine map of `R^4` with `S_2(f∘A) = S_2(f)` for all `f` (an isometry of the metric of `S_2`) and `A(H) = int(H^c)`. Set `S := R_H A`.
- `S` preserves `H`, so it preserves `∂H` and the normal. Hence `S` commutes with `R_H` and acts on the boundary transform `f̂` by a unitary `U_S` on `L^2(d^3k/omega)`: phases for tangential translations, `k`-rotations for the orthogonal part.
- The `A`-form equals `B(Sf, f) = <U_S f̂, f̂>`. The boundary transforms of test functions in `H` are dense (sharp-time data give `e^{-omega t} ĥ`). So positivity forces `U_S >= 0`, and a positive unitary is `1`, which gives `S = id`.
- **Hence `det A = -1`.**

Instances (all exact, with numerical teeth):
- (D2) The H3 composite with half `x^2>0`: `S` is the reflection `x^1 -> 2a - x^1`. Negative eigenvalues appear, and an `x^1`-odd pair gives exactly `-(rho form)` (D2b, equal to 1e-6 relative).
- (D4) Half `x^1>a`: `S` is the reflection of `x^2`. Negative.
- (D3) The full transpose, `(x^2,x^4) -> -(x^2,x^4)`, with half `x^2>0`. Negative.

L6576 gives `det M = 1` for all algebra-(anti)automorphism-induced affine maps (Pfaffian argument; C4 re-checks `Pf(M T M^T) = det M Pf T` and `Pf(-T) = Pf(T)` in 4D). So none of them that leaves `S_2` invariant is RP with a half-space positive half. **Bounded no-go; class stated in the Result.**

Relaxation that survives (D5), with the positive half equal to time-zero data in `R_a`:
- On such data `R` acts as `x^1 -> 2a - x^1`.
- The equal-time kernel at fixed `(k_3,k_4)` is `∫ dk_1/(2pi) e^{ik_1u}/(2|theta_1| omega) = K_0(M|u|/|theta_1|)/(2 pi theta_1^2)`.
- `K_0(mu u) = ∫_mu^inf e^{-su}(s^2-mu^2)^{-1/2} ds` is a Laplace transform of a positive measure, so the Gram matrix is PSD.

Numerics: this is positive at every parameter set. Teeth (D5t): data straddling the edge give an indefinite matrix.

My first D5 run failed because the Gaussian `x^1`-bumps leaked across `x^1 = a`. With sharp `x^1` support it passes. I record this as a lesson on the support condition, not as a weakness of the claim. Momenta, which are `x^2`-odd data, are not covered, so this positivity does not construct the wedge state space.

### (4) Quartic term

- **Star covariance.** `(f∘A) ⋆_Θ (g∘A) = (f ⋆_{MΘM^T} g)∘A`, by the chain rule in the bidifferential exponent. For `rho`, `M = P`, and `PΘP` reverses `theta_1` only.
- **Plane waves.** The mean of `|[cos kx, cos lx]_⋆|^2` is `sin^2(½ kΘl)` (C1b). For `k = (kappa,0,lambda,0)` and `l = (0,kappa,0,lambda)`, the difference between `Θ` and `PΘP` is exactly `sin(theta_1 kappa^2) sin(theta_2 lambda^2)` (C1, sympy).
- **Matrix check.** In the matrix truncation, `||[u,v]||^2` changes by 2-9% under `rho` (A6). Unitary conjugation and the full transpose preserve it (controls).
- **Lemma.** Write `N_Θ(f,g) = ||[f,g]_Θ||^2`. If `N_{Θ'} = N_Θ` for all `f, g`, then scaling `f(λx)` and taking the leading `λ^4` term (the Poisson bracket) with wave packets gives `(kΘ'l)^2 = (kΘl)^2` for all `k, l`, hence `Θ' = ±Θ`. Script C2 solves the polynomial coefficient system and finds exactly two solutions.
- **Index maps.** With orthogonal index maps, the quartic `Σ||[u_mu,u_nu]||^2` restricted to two nonzero components reduces to `N`. The homogeneous quartic part must be invariant on its own, by scaling.
- **Conclusion.** Quartic invariance forces `det M = 1` (Pfaffian), and Gaussian half-space RP forces `det = -1`. **No map in the class does both.**
- **Interpretation (conjecture-level, cited only by abstract).** A nondegenerate rank-4 Θ gives every coordinate a noncommuting partner. Every cut time is therefore space-time noncommutative: Gomis-Mehen (hep-th/0005129, abstract verified) report a non-unitary S-matrix for that case in NC scalar field theory. Bahns (arXiv:0908.4537, AHP 11 (2010) 1273, abstract verified) states that the Lorentzian construction connects to the Euclidean NC approach only if time commutes. Grosse-Wulkenhaar (arXiv:1406.7755, abstract verified) gives RP evidence only for a special Moyal phi^4 limit, with no proof. None of these is imported into the payload beyond the one GomisMehen2000 sentence, which is marked "not decided here".

### (5) Orientation (items 216/218)

The Section-E paragraph (L7889ff) shows that on `R_u` the printed weight gives `Re iS_b = -sin(pi u/2) S_E`, with `S_E` the definite contraction. Script E1 checks that at `u=1` the phases give `iS_b = -S_E` exactly.

For the conjugate orientation `e^{-iS} = e^{iS_L}`, the conjugate rotation gives `-S_E` as well (E2). Definition (A) at L7890 records that the opposite sign gives the complex-conjugate integral for real `O`.

So the Euclidean measure tested is the one that both orientations reach at finite N, and the RP statement is orientation-independent. Two limits remain:
- Item 216's sign (the transferred kinetic form under `e^{iS}`) is a statement about the real-time reading. It is not fixed by this. (My remark, not in the payload: the OS theory has positive energy, and the printed `e^{iS}` would compute its anti-time-ordered functional. That reading is standard but not verified here.)
- The constant block is N=infinity, so the finite-N contour theorem does not reach it.

### Avenue fork (author directive 2026-10-15 / 2026-11-20), ranked derivation-first

Hypotheses the quartic no-go depends on: (h1) a single reflection map acting as a point map on symbols, with an index map and conjugation; (h2) half-space positive halves; (h3) the full 4D nondegenerate block, with the time inside the block; (h4) Euclidean RP as the route to a state space; (h5) the constant block.

1. **(h2 relaxed, positive-aimed) Rotation positivity of time-zero data at quartic order.**
   - Why it is promising: the H3 composite with the index rotation is a quartic symmetry (item 217). On time-zero data it reduces to the reflection `x^1 -> 2a - x^1` within the slice. So the slice-marginal of `e^{-S_E}` is `R_{π/2}`-invariant at all orders.
   - Test: is the slice-marginal RP across `x^1 = a`, perturbatively at first order in `1/g^2`?
   - What success would deliver: a Euclidean `Delta^{1/2}`-positivity for the interacting wedge on field data. That is the data item 217's L3141 caveat lacks.
   - Missing ingredient: momenta (`x^2`-odd data).
2. **(h4 relaxed, positive-aimed) Interaction picture on the matrix-derived Fock space.** The Gaussian Hilbert space is now matrix-derived. Treat the quartic in a Hamiltonian/interaction picture adapted to space-time NC (Bahns-Doplicher-Fredenhagen-Piacitelli type; not verified, no fetch done). This could give a perturbative interacting vacuum on `H_OS` without Euclidean RP.
3. **(h1 relaxed) Twisted/braided reflection positivity.** `rho` intertwines `star_Θ` with `star_{PΘP}`. Look for a twisted product pairing for which `<rho(F) ∘_tw F>` is positive (Jaffe-Liu planar para-algebras, twisted RP; not verified). Speculative.
4. **(h5) Transport of `rho` to Darboux-tuple backgrounds** via `Ad_U` (L2217-2232). This is gated on R-b1(iv), and the Gaussian part is not invariant there.
5. **(bottom) A commuting time direction**, using a degenerate block or a fifth commuting matrix. This relaxes the nondegeneracy assumption, makes time local and lets an inner parity give det -1. It changes the background class and the emergent dimension count. It is listed only, not proposed (it would need an author decision on ass:nondeg).
6. **(bottom, same-no-go class)** Searching for other point-map reflections. The lemma excludes them all.

Findings that transfer upstream: `rho` and the L_* gauge-covariance identity (A7/A8) give the matrix-level form of the pairing `P_*` that Problem B's L6584-6586 uses as an input. At the constant block and Gaussian order, the "Consequence for rho_D" hypothesis of L6586 ("Suppose that the state space ... is the reconstruction") now has a matrix-level reflection for the scalar sector. For the connection sector it holds only at the level recorded there (two-point functions on gauge-invariant probes).

## Claim classification

| # | Claim | Tag |
|---|---|---|
| 1 | Definition of `rho`; uniqueness of `K` up to phase; identities with `J`, `ad`, the dagger, `T_s`; symbol action `x^2 -> -x^2` | established (exact) |
| 2 | `rho` is not an (anti-)automorphism, so L6576 does not apply | established |
| 3 | Gaussian RP for `(rho, 1_(0,inf)(J_2))`, whole measure | established (exact; standard free-field computation) |
| 4 | OS reconstruction yields the Fock space, vacuum and `H` of the free field of `G^{-1}` with time `x^2`, from matrix data | established, given the OS theorem (cited) |
| 5 | Input (i) of item 217 follows from the matrix measure for one scalar at constant block and Gaussian order | established within the class |
| 6 | L_*`rho` maps matrix gauge transformations to gauge transformations and preserves the alpha=1 action and the F-norm | established (exact); its positivity is not treated |
| 7 | H3 composite is not RP for halves `x^2>0` and `x^1>a`; half-space lemma `det A = -1` for affine `A` leaving `S_2` invariant; no automorphism-induced map leaving `S_2` invariant is RP | bounded no-go (exact) |
| 8 | Rotation positivity on time-zero data in `R_a` | established (Gaussian; exact via `K_0` Laplace representation) |
| 9 | `rho` is not a quartic symmetry; no map in the point-map class that leaves `S_2` invariant does both | bounded no-go (exact) |
| 10 | Space-time NC implies non-unitarity for the matrix fluctuations | conjecture (literature on NCFT only; "not decided") |
| 11 | Orientation independence of the tested Euclidean measure | conditional (finite N, N>=3 conditional per Section E; the N=infinity passage is not made) |
| 12 | Time-zero/wedge equality; BW beyond Gaussian; interacting RP | unresolved |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`. One new paragraph, inserted immediately before A's `\paragraph{Missing step.}`, which is directly after the item-217 paragraph. No existing text is replaced or removed.

- **Anchor** (full, occurs exactly once in PRE): `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:` (PRE line 3148).
- **Splice:** canonical `replace(anchor, payload+anchor)`.
- **Payload:** `payload_appH_r2.crlf.tex` (CRLF). `make_payload_r2.py` generates it from `payload_src_appH_r2.tex`, which it derives from `payload_src_appH_r1.tex` by applying the three F1 replacements, each exactly once.
- **Changed against r1:** only the three F1 sentences. Everything else in the paragraph is byte-identical; see `diff_r1_r2.txt`.

```latex
\paragraph{A reflection of the Gaussian fluctuation measure built from the coordinate matrices at the constant block (derivation within the class; not closure).}
Keep the setting and the scalar component \(\phi\) of the preceding paragraph, with the Euclidean weight \(\mathrm e^{-S_2}\),
\[
S_2=\frac{1}{2g_{\mathrm{YM}}^2}\sum_\mu\bigl\|[X^\mu,\phi]\bigr\|^2+\frac{m^2}{2g_{\mathrm{YM}}^2}\|\phi\|^2,
\qquad m\ge0,
\]
whose first term is the quadratic part about the constant block of the weight \(\mathrm e^{-S_{\mathrm E}}\) of the paragraph on the regulated Lorentzian integral at finite \(N\) in Section~\ref{sec:status-E}.
At finite \(N\) the weight \(\mathrm e^{\mathrm iS}\) of Equation~\eqref{eq:Smatrix} with the printed sign reaches \(\mathrm e^{-S_{\mathrm E}}\) on the contours there, conditionally for \(N\ge3\), and for real observables the opposite orientation gives the complex conjugate integral, hence the same weight with conjugate phases; the constant block is not a configuration of finite matrices, and that passage is not made here.
The orientation therefore does not enter what follows, and the sign recorded in the paragraph on the overall sign of the tree-level transfer of the quartic term is not fixed by it.
At the constant block the pairs \((X^1,X^2)\) and \((X^3,X^4)\) act irreducibly on the factors of \(\mathcal H=\mathcal H_{12}\otimes\mathcal H_{34}\).
Let \(K\) be the antiunitary operator on \(\mathcal H_{12}\) with \(KX^1K^{-1}=X^1\) and \(KX^2K^{-1}=-X^2\), unique up to a phase (complex conjugation in the number basis of \(X^1+\mathrm iX^2\)), and define on the Hilbert--Schmidt fluctuations the partial transpose
\[
\varrho(A\otimes B)=KA^\dagger K^{-1}\otimes B,
\]
extended linearly.
It is a linear involution, isometric in the Hilbert--Schmidt norm, it commutes with \(\phi\mapsto\phi^\dagger\), it anticommutes with \(J_2\) and \(\mathrm{ad}_1\), and it commutes with \(J_1\), \(J_3\), \(J_4\), \(\mathrm{ad}_2\), \(\mathrm{ad}_3\) and \(\mathrm{ad}_4\); under the Weyl map it is \(f(x)\mapsto f(\bar x)\) with \(\bar x=(x^1,-x^2,x^3,x^4)\) (exact).
Hence \(S_2\circ\varrho=S_2\), \(\varrho\) maps the range of \(1_{(0,\infty)}(J_2)\) onto that of \(1_{(-\infty,0)}(J_2)\), and \(\varrho T_s=T_{-s}\varrho\) for the inner translations \(T_s\phi=\mathrm e^{-\mathrm isX^1/\theta_1}\phi\,\mathrm e^{\mathrm isX^1/\theta_1}\), which translate \(J_2\) and preserve \(S_2\).
The map \(\varrho\) is neither an automorphism nor an anti-automorphism of the algebra of the matrices, so the statement on the matrix algebra in the paragraph on the conjugate of the half-space state in Section~\ref{sec:status-B}, which concerns such maps, does not apply to it.
Under the Weyl map the range of \(1_{(0,\infty)}(J_2)\) consists of the symbols supported in \(x^2>0\), and for every such test function \(f\), with \(C\) the covariance of \(\phi\),
\[
\iint\overline{f(\bar x)}\,C(x,y)\,f(y)\,\mathrm d^4x\,\mathrm d^4y
=c\int\frac{\mathrm d^3k}{\omega}\,\Bigl|\int f(y)\,\mathrm e^{-\omega y^2/|\theta_1|-\mathrm ik\cdot\vec y}\,\mathrm d^4y\Bigr|^2\ge0,
\]
where \(c>0\), \(\vec y=(y^1,y^3,y^4)\) and \(\omega^2=G^{ij}k_ik_j+m^2\).
A Gaussian measure is reflection positive exactly when its covariance is, so \(\mathrm e^{-S_2}\) is reflection positive for \(\varrho\) with the positive half \(1_{(0,\infty)}(J_2)\).
The construction of~\cite{OsterwalderSchrader1973,OsterwalderSchrader1975} then gives, from the matrix data, a Hilbert space, a vacuum and a positive generator \(H\) with \(\mathrm e^{-sH}\) induced by \(T_s\) for \(s\ge0\).
By the formula above they are the Fock space, the vacuum and the second quantization of \(\omega/|\theta_1|\) of the free field of the metric \(G^{-1}\) on \(\Pi\) with time \(x^2\), that is, the free field reconstructed from the Euclidean Gaussian measure that the preceding paragraph takes as an input.
For this component, at the constant block and the Gaussian order, that input therefore follows from the matrix measure through \(\varrho\), without Assumption~\ref{ass:dictionary}, and the positivity holds for the whole Gaussian measure and not only for its two-point function; the equality of the time-zero and wedge algebras remains an input.
For the connection fluctuations, \(\varrho\) composed with \(a^\mu\mapsto L^\mu{}_\nu a^\nu\), \(L=\operatorname{diag}(-1,1,1,1)\), maps \([X^\mu,\lambda]\) to \([X^\mu,\varrho\lambda]\) and preserves the norm of the field strength and the Gaussian connection action at \(\alpha=1\); it is the pairing \(P_\ast\) of the paragraph on the conjugate of the half-space state as a map of the fluctuations, and its positivity, recorded there for two-point functions of gauge-invariant probes, is not treated here.
The inner rotation by \(\pi\) of the preceding paragraph, composed with \(\phi\mapsto\phi^\dagger\), acts on symbols as \(f\mapsto\overline{f\circ R}\), with \(R\) the rotation by \(\pi\) about the edge \(\{x^1=a,\ x^2=0\}\).
It is not reflection positive with the positive half \(x^2>0\), nor with \(x^1>a\): \(R\) is the reflection across the boundary composed with \(x^1\mapsto2a-x^1\), respectively with \(x^2\mapsto-x^2\), and for a test function odd under the latter the form of \(R\) is minus the positive form of the reflection across the boundary.
More generally, let \(A\) be an affine map of \(\mathbb R^4\) with \(S_2(f\circ A)=S_2(f)\) for all \(f\), hence an isometry of the metric of \(S_2\), which restricts to \(G^{-1}\) on \(\Pi\), mapping an open half-space \(\mathsf H\) onto the interior of its complement.
Then \(A\) is the reflection across \(\partial\mathsf H\) composed with an isometry \(S\) preserving \(\mathsf H\), which acts on the boundary data of the formula above by a unitary operator; the form of \(f\mapsto\overline{f\circ A}\) is the positive form composed with that operator, and it is nonnegative for all test functions supported in \(\mathsf H\) only if the operator is positive, hence the identity, that is only if \(S=1\) and \(\det A=-1\).
By the statement on the matrix algebra every map induced by an automorphism or anti-automorphism acting affinely on the coordinate matrices has determinant \(1\), so none of them that leaves \(S_2\) invariant, the inner rotation composed with conjugation and the transpose in the number bases of both pairs among them, makes the Gaussian measure reflection positive with a half-space as positive half.
On data at \(x^2=0\) supported in \(R_a\) the form of the rotation is positive: there \(R\) acts as \(x^1\mapsto2a-x^1\), and at fixed \((k_3,k_4)\) the equal-time covariance in \(x^1\) is a positive multiple of the modified Bessel function of order zero of \(Mu/|\theta_1|\), a Laplace transform of a positive measure in \(u\), where \(u\) is the sum of the distances to the edge and \(M^2=\theta_2^2(k_3^2+k_4^2)+m^2\).
This is the positivity of \(\Delta^{1/2}\) on the vectors of the time-zero fields, and it does not construct the state space.
Beyond the Gaussian order \(\varrho\) is not a symmetry.
Under the Weyl map \((f\circ A)\star(g\circ A)=(f\star'g)\circ A\), with \(\star'\) the product of \(M\Theta M^{\mathrm T}\) for the linear part \(M\) of \(A\), so \(\varrho\) carries the commutator square \(\|[u,v]\|^2\) of two fluctuation components, a term of the quartic part of \(S_{\mathrm E}\), to the same functional with \(\theta_1\) reversed.
For plane waves of momenta \(k=(\kappa,0,\lambda,0)\) and \(l=(0,\kappa,0,\lambda)\) the mean densities of the two functionals differ by a positive multiple of \(\sin(\theta_1\kappa^2)\sin(\theta_2\lambda^2)\), which is nonzero for suitable \(\kappa\), \(\lambda\) (exact).
More generally, invariance of the commutator square under \(f\mapsto f\circ A\), composed with an orthogonal map of the component index and with conjugation, requires at leading order in a rescaling of the momenta \((k\cdot M\Theta M^{\mathrm T}l)^2=(k\cdot\Theta l)^2\) for all \(k\) and \(l\), hence \(M\Theta M^{\mathrm T}=\pm\Theta\) and \(\det M=1\).
So in this class no map that leaves \(S_2\) invariant is both a reflection positive pairing of a half-space for the Gaussian measure and a symmetry of the quartic term, and beyond the Gaussian order the reconstruction remains an input.
Every direction of a nondegenerate block has a noncommuting partner, so the time of such a cut does not commute with a coordinate of its slice, the space-time noncommutative class in which noncommutative scalar field theories have no perturbatively unitary \(S\)-matrix~\cite{GomisMehen2000}; whether this applies to the fluctuations of Equation~\eqref{eq:Smatrix} is not decided here.
These statements are for the constant block, one scalar component outside the connection sector, with the stated remark on the connection fluctuations, and the Gaussian order, except for the statements on the quartic term; the identities for \(\varrho\) and for the forms are exact, with symbolic and numerical checks.
They do not treat nonconstant backgrounds, on which \(\varrho\) is not shown to be a symmetry of the Gaussian part, the interacting measure, the cubic and matter terms of Equation~\eqref{eq:Smatrix}, or the equality of the time-zero and wedge algebras.
The time \(x^2\) is the time of the reconstruction; its identification with a time of the emergent spacetime uses Assumption~\ref{ass:emergent-op}, and Assumption~\ref{ass:lorentzian} is not discharged.
They do not derive Assumption~\ref{ass:dictionary}, and this paragraph does not close Problem~A.
```

**Labels and refs verified** (`scripts/label_index.py`):

| Label | Location |
|---|---|
| sec:status-E | appH:7877 |
| sec:status-B | appH:3181 |
| eq:Smatrix | ch03:143 |
| ass:dictionary | ch03:362 |
| ass:emergent-op | ch08:288 |
| ass:lorentzian | ch04:328 |

The payload adds no `\label`.

**Citations.** The keys OsterwalderSchrader1973, OsterwalderSchrader1975 and GomisMehen2000 are all already in `bib/namcg.bib`, so there is no bib change. GomisMehen2000 was checked against the arXiv abstract (hep-th/0005129, NPB 591 (2000) 265): it says space-time NC theories have no unitary S-matrix and space-only NC theories are perturbatively unitary.

**Stale passages elsewhere, not changed in this package; for the next corrections bundle.**
- (a) appH L6588: "its positivity is not established ... for the Gaussian measure beyond its two-point function, and it is not inherited from a reflection of the matrix integral". In its own setting (Poisson limit, radial block, pairings `P`/`P_*`) this sentence stays literally true, because `rho` is not a symmetry of the full matrix integral. At the constant block the new paragraph supersedes the "beyond two-point" clause for the scalar sector. Suggested pointer for a later bundle: append ", except at the constant block, where for a scalar component the paragraph on a reflection of the Gaussian fluctuation measure in Section~\ref{sec:status-A} gives the positivity of the whole Gaussian measure under a reflection of the fluctuations built from the matrices".
- (b) appH L3114 (item 217, "an input as in the paragraph on the conjugate ..."). The new paragraph sits right after it and states the narrowing, so no edit is needed.

## Verification scripts

Folder: `proposals/306-a-matrix-reflection-positivity/`.

- `verify_306.py` (sha1 `833e6364b102aa9c5a273821026e447ad59de39c`). Sections A (truncated Fock identities, quartic non-invariance, controls, L_* gauge), B (sympy Weyl-kernel transpose), C (plane-wave density, `Θ' = ±Θ` lemma, Pfaffian), D (Gaussian RP Gram tests: positive for `rho`; teeth for the pi-rotation, full transpose and straddling functions; time-zero rotation positivity plus teeth), E (orientation phases).
- `make_payload_r2.py` (sha1 `8210a3379165cf6f220482c0494ea04237b1070b`), the r2 payload generator, and its output `make_payload_r2.out`. It carries every r1 guard and positive control, and adds the F1-phrase guard and its controls.
- `cert-r2.log`, the r2 compile certificate.
- `diff_r1_r2.txt`, the unified diff of the payload source and of the proposal, r1 to r2.
- The r1 files (`make_payload_r1.py`, `make_payload_r1.out`, `cert-r1.log`, `payload_*_r1*`, `appH-...-spliced-r1.tex`) are kept unchanged for audit.
- `notes.md`, the progress journal.

**Reproduction pack** (run from the repo root; each command takes less than 3 minutes):

```
python proposals/306-a-matrix-reflection-positivity/verify_306.py            # -> last line "ALL PASS" (83 lines starting PASS)
python proposals/306-a-matrix-reflection-positivity/verify_306.py --offdef   # -> "ALL PASS" (75 lines starting PASS; other seeds, theta signs, m^2, a)
python proposals/306-a-matrix-reflection-positivity/make_payload_r2.py
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/306-a-matrix-reflection-positivity/appH-microscopic-proofs-spliced-r2.tex --probe "A reflection of the Gaussian fluctuation measure" --probe "invariant is both a reflection positive pairing"
```

Expected invariants:
- `A2`: `rho ad_1 = -ad_1 rho`, `rho J_2 = -J_2 rho`; all others `+`.
- `A4`: `|rho(AB) - rho(A)rho(B)|` and `|rho(AB) - rho(B)rho(A)|` are both about 4e2, so `rho` is not an (anti)automorphism.
- `A6`: relative change of `||[u,v]||^2` under `rho` is about 2e-2 to 9e-2; the controls are exact.
- `B1`: PASS.
- `C1`: the difference equals `sin(theta1 kappa^2) sin(theta2 lambda^2)`.
- `C2`: exactly the two solutions `T' = ±T`.
- `D1`: min eig/max ≥ 0. Defaults give values from 1.67e-5 to 2.54e-3; `--offdef` gives 2.06e-4 and 4.68e-4. D1 is PSD by construction, because the discretised factorization is a positive-weight sum of rank-one terms. It therefore re-checks only that factorization, not the positivity independently. The independent content is in the teeth (`D2`, `D2b`, `D3`, `D4`, `D5t`, `D6`) and in the analytic factorization of Research §2.
- `D2`, `D3`, `D4`: min eig/max ≤ -2e-2.
- `D2b`: rot = -rho to 1e-6 relative (e.g. -2.1287 vs 2.1287).
- `D5`: ≥ 0 (4e-6 to 1e-4); `D5t` and `D6` are ≤ -0.25.
- `E1`, `E2`: `-(2 N0s + Nss)/(4 g^2) = -S_E`.

Kit and pin lines (verbatim from `make_payload_r2.out`, except that the 24 kit `CTRL-FIRED` lines, the 4 escape-survival controls, the no-label control, the scope-content controls and the 16 token-pin controls are summarised; all are present in the file and all FIRED):

```
PRE re-hash: OK (29a4deabb3974a59be67bb13c6a679c756ceb59c / 1737225)
full anchor occurrences in PRE: 1
anchor is the first paragraph after the item-217 paragraph: OK
F1 replacement 1 applied exactly once (+131 B)
F1 replacement 2 applied exactly once (+30 B)
F1 replacement 3 applied exactly once (+30 B)
payload_src_appH_r2.tex: sha1 d47cb43d6aee59cdbbe835a924f7b7a514b15468  9504 B
payload guards: CLEAN
cite keys present in bib: ['GomisMehen2000', 'OsterwalderSchrader1973', 'OsterwalderSchrader1975']
escape-survival: CLEAN
guard no-label-wording: CLEAN
guard scope-content: CLEAN (9 required, 5 forbidden)
guard F1-hypothesis phrases: CLEAN {'leaves \\(S_2\\) invariant': 2, 'S_2(f\\circ A)=S_2(f)': 1}
CTRL-FIRED F1-phrase removed: leaves \(S_2\) invariant
CTRL-FIRED F1-phrase removed: S_2(f\circ A)=S_2(f)
CTRL-FIRED F1-phrase extra occurrence
CTRL-FIRED F1-phrase: replacement 1 reverted to r1 wording
CTRL-FIRED F1-phrase: replacement 2 reverted to r1 wording
CTRL-FIRED F1-phrase: replacement 3 reverted to r1 wording
guard r1 F1 wording absent: CLEAN
PRE   sha1 29a4deabb3974a59be67bb13c6a679c756ceb59c  1737225 B
INS   sha1 7ecc5858f926a79cee3ab8027410ac199df2418d  9551 B  CRLF=47
POST  sha1 decfa75a5483b5e92ddf2d13548afbfe735cafbd  1746776 B
anchor PRE line 3148, POST line 3195
payload POST lines 3148-3194
POST recomputed by slicing: sha1 decfa75a5483b5e92ddf2d13548afbfe735cafbd  1746776 B  equal=True
token pins accepted: {'\\varrho': 14, '\\theta': 9, '\\Theta': 5, '\\mathrm': 30, '\\mathbb': 1, 'S_2': 11, '\\circ': 8, '\\Pi': 2}
compile certificate (cert): out-of-repo copy of namcg-book7.tex, chapters/, bib/, figs/, frontmatter/, graphics
decfa75a5483b5e92ddf2d13548afbfe735cafbd chapters/appH-microscopic-proofs.tex (1746776 B)
sequence: pdflatex; bibtex; pdflatex; pdflatex  rc=[0, 0, 0, 0]
undefined citations: 0, undefined references: 0, multiply defined: 0, "There were undefined": 0
bibtex Warning--: 0
Overfull hbox: total 0, > 2.0pt 0, max 0.000pt
Output written: 694 pages, 4830166 bytes
probe 'A reflection of the Gaussian fluctuation measure': 1
probe 'invariant is both a reflection positive pairing': 1
throwaway repo (core.autocrlf=input): git diff --check rc=0, 0 lines
control (trailing space injected): git diff --check rc=2 -> FIRED
scratch trees removed: True
CERT PASS
```

## Decisions Taken

1. **The reflection is the partial transpose, not the H3 composite.** H3 as stated (π-rotation ∘ †) is det +1 and is provably not RP for any half-space positive half (lemma). The orchestrator's goal was to make the reconstruction input matrix-derived, and `rho` achieves that at the Gaussian order. Rejected: abandoning the target at the H3 no-go (that would violate the "no-go is a fork" directive); and redefining the positive half so that H3 "works" (time-zero positivity is recorded, but it does not construct a state space, and selling it as a reconstruction would overclaim).
2. **The positive half is `1_(0,inf)(J_2)`, not "supported in R_a".** OS needs a time half. `R_a` is a subset of the slice and enters only through input (ii). The time-zero `R_a` version is recorded as the relaxation (D5).
3. **The quartic is stated as a bounded no-go in an explicit class, plus a ranked fork.** No claim that the interacting measure fails RP for every reflection.
4. **The connection-sector P_* remark is included** (one sentence, exact algebra). It gives Problem B's selected pairing a matrix-level form. Its positivity is explicitly not claimed beyond the recorded two-point level.
5. **Single splice, with no edit to L6588** (confirmed by review-r1 F3: batch). The minimal-change rule applies, the stale-text pointer is queued for the next corrections bundle, and that sentence stays true in its own setting.
6. **Mass term `m^2 >= 0` is included** to cover IR-regulated variants. The `m = 0` case is the item-217 setting, and both are tested.
7. **F1 replacements applied verbatim (r2).** I checked them and found no error (see "Round-2 response"). Rejected: my own rewording, since the reviewer's text is exact and adds only the hypothesis the proof uses; and a wider class such as "affine maps of determinant 1", which the lemma does not cover.
8. **Additional token pins (r2).** `\mathbb`, `S_2`, `\circ` and `\Pi` are pinned, so the r2 sentences are locked against silent drift. Each pin also rejects ±1.

## Batched follow-up (not part of this payload)

- **F3 pending pointer for the next corrections bundle (ledger entry):**
  - Location: appH L6588, the Problem B scope sentence ("...or for the Gaussian measure beyond its two-point function, and it is not inherited from a reflection of the matrix integral, by the statement on the matrix algebra").
  - Wording to append: ", except at the constant block, where for a scalar component the paragraph on a reflection of the Gaussian fluctuation measure in Section~\ref{sec:status-A} gives the positivity of the whole Gaussian measure under a reflection of the fluctuations built from the matrices; for maps that are not algebra maps, the paragraph on a reflection of the Gaussian fluctuation measure in Section~\ref{sec:status-A} records that, in the point-map class, none is also a symmetry of the quartic term".
  - Editing B's scope passage triggers a 3(c) full scan, so this belongs with the corrections bundle and not with this payload.

## Milestone assessment

Candidate sub-lemma, not a breakthrough. It turns one named input of item 217 (the OS reconstruction) into a matrix-derived step: a matrix-defined reflection, positive half and transfer matrix, with no dictionary. This holds only at Gaussian order, for one scalar, at the constant block.

It closes no critical-path step:
- the time-zero/wedge equality remains an input;
- BW beyond the Gaussian order is blocked by an exact no-go in the point-map class;
- nonconstant backgrounds are untreated.

"Routine-plus": a consequential sub-lemma and a redirecting no-go, with no milestone trigger claimed.

## Status-label recommendation

Current critical-path list (Ch17 L716-750 and the ledger): A, B, C, D1, E, F, G-derived, N. The affected label is Problem A, and it stays **unchanged**: OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. Problem B's labels are also unchanged.

## Author decision needed

None. Avenue 5 (a commuting time direction) would need one, on relaxing ass:nondeg, but it is listed only and not proposed.

## Remaining open step

To remove item 217's inputs beyond this package, and to advance R-b2:
1. **Time-zero/wedge equality** for the reconstructed field (input ii). This is standard for free fields (time-slice / Araki-type results), but it is not sourced from a read text here. It needs a derivation or a verified citation.
2. **The interacting state space.** Pursue fork avenue 1 (rotation positivity of the slice-marginal at first order in `1/g^2`, under the H3 composite with the index rotation, which is a quartic symmetry), then avenue 2 (interaction picture on the matrix-derived Fock space).
3. **Nonconstant backgrounds** (gated on R-b1(iv)). Is `Ad_U rho Ad_U^-1` a symmetry of the Gaussian part on Darboux-tuple backgrounds?
4. **The identification of `Ad(-iK_0)` with `H_D`** for the general matrix model, which is R-b2 proper.

## Special instructions for the gatekeeper

- Re-derive these:
  - (a) `rho ad_1 = -ad_1 rho` and `rho ad_2 = +ad_2 rho`. They come from `rho L_{a(x)1} = R_{a^t(x)1} rho` with `(X^1)^t = X^1` and `(X^2)^t = -X^2`.
  - (b) The symbol action, by transposing the Weyl kernel.
  - (c) The mixed-representation factorization.
  - (d) The half-space lemma. Check that `S` preserves `H` and commutes with `R_H`, and that the density of boundary transforms holds.
  - (e) The star covariance `(f∘A)⋆(g∘A) = (f⋆_{MΘM^T}g)∘A`.
  - (f) The plane-wave identity `sin^2(½(A+B)) - sin^2(½(B-A)) = sin A sin B`.
- Do **not** allow:
  - any claim that the interacting measure is RP;
  - any claim that the time-zero/wedge equality is derived;
  - any claim that the H3 composite reconstructs a state space;
  - any claim that the orientation result fixes item 216's sign;
  - any reading of the GomisMehen2000 sentence as a result about Equation eq:Smatrix.
- Check that "does not apply to it" (L6576 class) is accurate. `rho` is linear but not multiplicative in either order (A4).
- Off-default checks to run: `--offdef`. Also try `n`, `m` truncations of your choice in section A; the identities are exact at any truncation.
- **r2 re-check scope (per review-r1):** the three changed sentences, the new INS/POST hashes and the cert. INS `7ecc5858f926a79cee3ab8027410ac199df2418d` / 9551 B; POST `decfa75a5483b5e92ddf2d13548afbfe735cafbd` / 1746776 B; PRE unchanged.
- Note the D5 history: the first run failed because of support leakage across the edge. The passing test uses sharp `x^1` support.
- The orchestrator's line pointers (L6511-6527, L6140-6176) are stale. The current passages are L6573-6588 and L3895ff.
