MATH-PASS: 0 blocking, 2 major, 4 minor; core identities re-derived and the full reproduction, splice and certificate re-run all match | provisional verdict: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION, SME-CONSULT | PROGRESS: first | OPEN: 0/2

## Verdict
The core of the proposal holds. The identity Q_0 = N+½, the selection of H_quad = W(h_2+2h_1) and its uniqueness, the criterion for which half-spaces give an inner flow, the diamond no-go within the adjoint-action class, and the exact constant-block Weyl translation are all correct. Two passages in the payload need changing before integration. One sentence pairs the Euclidean rotation with the η printed in eq:Smatrix, and as written that is false. The paragraph also leaves two inputs to the Bisognano–Wichmann step unstated.

## Source reading
This pass used the digest plus targeted reads; it is not a full scan, which is pass 2's job. I re-hashed appH: `498748e8d8ced87e355912aeb350528aa39abf5d` / 1728213, which matches the pin.

Passages read in full:
- appH L12–61 (Problem A ledger and the free/Poisson lemma), L1418–1449 (K_0 at constant Θ), L3060–3117 (item 216 and A's Missing step), L3833–3932 (the Jordan cut), L6146 (the Rényi-trace inner rotation), L6509–6530 (the conjugate of the half-space state, including "The reconstruction is an input here").
- ch03 L139–155 and L170–196 (eq:Smatrix, def:matrix-coords-ext, η = diag(−1,1,…,1)) and L345–364 (ass:dictionary).
- ch17 L395–410 and L720–723.

No file was unreadable.

## Claim under review
At the constant block, Gaussian order, for one scalar component outside the connection sector:
- the vacuum modular group of A^J_{R_a} is obtained from matrix data;
- its Euclidean continuation is Ad e^{iβQ_a};
- −iK_0 = Q_a − a²/(2θ_1) for a unique polynomial h;
- non-adapted half-spaces and diamonds give flows that are the adjoint action of no operator;
- the continued flow is a symmetry of the quartic term.

Original target: R-b2 of the Problem A Missing step (appH L3099–3103). Problem A's current label, verbatim: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." This package proposes no label change.

## Checks performed
**Ad translations.** Re-derived directly from ad_μ ↔ iΘ^{μν}∂_ν: ad_1 = iθ_1∂_2, ad_2 = −iθ_1∂_1, ad_3 = iθ_2∂_4, ad_4 = −iθ_2∂_3. So θ_1∂_1 = i ad_2, θ_2∂_3 = i ad_4 and θ_2∂_4 = −i ad_3, as the payload states.

**Bisognano–Wichmann normalization.** G^{-1} = diag(θ_1^{-2}, θ_1^{-2}, θ_2^{-2}, θ_2^{-2}). The proper time is x²/θ_1 and the proper distance is (x¹−a)/θ_1. With ln Δ = −2π(H_R − H_R′) this is the standard boost normalization. The spatial coefficients G^{ij} equal the inverse of the induced spatial metric, as they should.

**Q_0 = N+½.** With a = (X¹+iX²)/√(2θ_1), [a,a†] = 1 and a†a = (X¹²+X²²)/(2θ_1) − ½. Verified by hand and in truncated Fock space.

**K_0 selection.** −iK_0[W(h)] = ½W(x·∂h), as recorded at appH L1432. The Euler operator scales a degree-k homogeneous part by k/2. So the only polynomial solutions are h = h_2 + 2h_1 + const, and the target's constant −a²/(2θ_1) cannot be reached. Uniqueness holds for all degrees, not only up to degree 4 (the range of the C8 check).

**Inner criterion.** Took the G-rotation in the plane spanned by e_2 and a general unit normal ν = (θ_1 cos α, 0, θ_2 sin α cos γ, θ_2 sin α sin γ) and computed MΘ + ΘM^T symbolically. Every entry is proportional to sin α, in both signatures. So the rotation is symplectic exactly when ν ∝ dx¹, in closed form, which is stronger than the 24-normal sweep. Ad of an operator is a derivation, so a non-derivation cannot be the adjoint action of any operator. A multiplier weight ¼div V ≠ 0 breaks the Leibniz rule already at Θ⁰. Separately, div V ≠ 0 means V is not Θ-Hamiltonian.

**Quartic symmetry.** Unitary conjugation, an η-preserving index map and translations by multiples of the identity each leave Tr[X,X]² invariant. This is trivially true; finding M1 is about how the payload pairs the flows with η.

**Scripts.**
- `verify_304.py` with defaults and with `--offdef`: 69 PASS and 0 FAIL each, byte-identical to the saved outputs after line-ending normalization.
- My own symbolic and Fock check at θ = 2.3, a = −1.1, β = 2.2 passes.
- My own lattice runs:

  | L | m | precision (digits) | vacuum range of N_jj/(2πx_j) | thermal tooth (β = 10) |
  |---|---|---|---|---|
  | 36 | 0.1 | 150 | 0.9863–0.9994 | 0.17–0.90 |
  | 32 | 0.5 | 140 | 0.9847–0.9849 | 0.19–0.97 |

  The m = 0.5 case is flat in x but falls outside the 1% band (finding m2). Both thermal controls fire.
- `payload_kit selftest`: SELFTEST PASS, 23 controls fired.
- `make_payload_r1.py` re-run: output identical to the saved `make_payload_r1.out`.

**Independent splice** with the full anchor (exactly one occurrence, appH L3089–3090):
- PRE: 498748e8…/1728213.
- INS: 62747252…/6353 B, 35 CRLF, no bare LF, ASCII only, no BOM, no control characters.
- POST: `bc9aeaff43fe75b8f145d77a968b18da3ef174f0` / 1734566. This matches the expected pin and equals the spliced file byte for byte.

**Certificate re-run:** CERT PASS; 0 undefined citations or references; 0 Overfull hbox; probe 1; diff-check control fired.

**Citations.**
- HislopLongo1982: `citecheck` VERIFIED.
- BisognanoWichmann1976: `citecheck` gives NO-IDENTIFIER. I checked it by hand against Crossref 10.1063/1.522898 (J. Math. Phys. 17, 303, 1976, matching title and authors), so the record is verified.
- Both cited works support their standard theorems as used: wedge modular group equal to the boosts; double-cone modular flow equal to the conformal flow for the free massless scalar.
- Not independently verified: the time-zero/wedge generation fact. A candidate source exists: Araki 1963, J. Math. Phys. 4, 1343, DOI 10.1063/1.1703912, record checked. I did not read its text, so whether it supports the claim is unverified.

## Findings
**M1 (major). Payload sentence "Beyond the Gaussian order, the conjugation by \(e^{\mathrm i\beta Q_a}\), or by its boost analogue, composed with the inverse rotation, or boost, of the index pair \((1,2)\) of Equation~\eqref{eq:Smatrix}, which preserves the form contracting the indices, … so the continued flow is a symmetry of the quartic term".**
- The η of eq:Smatrix is diag(−1,1,…,1) with X¹ timelike (ch03 L178, L195), and the payload's own Lorentzian sentence and the G1 check rely on that.
- For that η, an index rotation of the pair (1,2) is not in O(η); the E8 control demonstrates exactly this breaking. So the Euclidean flow e^{iβQ_a} is not a symmetry of eq:Smatrix as printed. Only the boost/boost pairing is.
- The rotation branch holds only for a definite contraction, i.e. the Euclidean setting of the Jordan cut. Yet "the continued flow" in the sentence refers to the Euclidean rotation.
- Required action: pair the two branches explicitly (snippet below).

**M2 (major). Inputs to the Bisognano–Wichmann step are not named: "which in the reconstructed free field generate the algebra of a wedge".**
- (i) The "reconstructed free field" is the Osterwalder–Schrader reconstruction from the Euclidean Gaussian measure on symbols. Its reflection is not induced by the matrix algebra, and appH L6526 records "The reconstruction is an input here". The payload inherits this through the Jordan-cut vacuum but never names it. That is exactly the point at which "from the coordinate matrices alone" needs qualifying.
- (ii) The fact that time-zero fields generate the wedge algebra is unsourced (proposal §5: "no specific source was independently verified").
- Required action: the closer must list both items among the inputs. The time-zero fact must either carry a verified citation (Araki 1963 is a candidate; needs a new bib entry and `citecheck`) or be stated as an input in the text. This is a RESEARCHER-DECISION.
- The narrowing the proposal offers ("the time-zero algebra of the wedge") does not remove the dependence, because BW is a theorem about the wedge algebra.

**m1 (minor). Proposal prose, not the payload: "the first integrated statement that identifies the modular operator of a Presentation-A region algebra from matrix data".** appH L6146 already records the unitary Weyl map "built from the coordinate matrices alone", the inner rotation e^{iβN}, and BW for the wedge. What is new here is the Jordan-cut time-zero algebra, the edge shift, the K_0 selection with uniqueness, the half-space criterion, the diamond no-go, and the quartic remark. The novelty statement should be restated that way in reports and the frontier.

**m2 (minor). Proposal §3(b): the lattice "within 1%" band depends on the lattice mass.** At m = 0.5 the ratio is a flat 0.985. The weight stays linear, which is what the check is meant to show, but the band itself is not universal. This is evidence only and is not in the payload.

**m3 (minor). Payload: "built from \(J_1\) and the commutators \([X^\mu,\cdot\,]\) with \(\mu=2,3,4\)".** This is true on Cauchy data with π taken as an independent datum. In matrix terms, π is the ad_1 (time) derivative at x² = 0. One clause, e.g. "with \(\pi\) the momentum datum of the cut", would make this exact.

**m4 (minor). Honesty of "without ass:dictionary".** The claim is honest only in the constant-block sense, and it matches the precedent at L3854–3855: at constant Θ the Weyl intertwining is exact, so the dictionary's content (slowly varying field, covariant D, the matching of the sign) is not used. It is not "renaming" in the sense of ch17 L723 because the paragraph does not claim to meet the item; its closer says "do not derive Assumption~\ref{ass:dictionary}" and "does not close Problem~A". Reports must not present this as route-(b) progress beyond the constant block.

## Scope of what is established
**Derived exactly within the class (DERIVED):**
- the ad translations;
- Q_0 = N+½;
- Ad e^{iβQ_a} is the rotation about the edge;
- the K_0 selection h = h_2 + 2h_1, unique among polynomials up to a constant;
- the criterion that the edge rotation or boost preserves Θ exactly when ν ∝ dx¹;
- the non-derivation of non-adapted rotations and of the diamond flow, with or without its weight;
- invariance of the quartic term under the η-compatible composite.

**Conditional (PROGRAMME-CONDITIONAL):**
- that Ad(−iK_0) generates the Euclidean continuation of the modular flow of A^J_{R_a}. This rests on BW, the Osterwalder–Schrader reconstruction (an input), and time-zero/wedge generation (unsourced);
- the diamond flow being the modular flow (Hislop–Longo);
- ln Δ and H_D are formal.

**Bounded no-go:** the class is inner flows (adjoint action of a single operator), constant aligned block, Moyal product, Gaussian vacuum, flat half-spaces and balls of Π, massless component for the balls.

**Still open:** R-b2 itself (non-quadratic model, nonconstant backgrounds, error control, interacting vacuum), the emergent-region reading (ass:emergent-op, ass:lorentzian), and Problem A, which remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change is proposed and none is warranted.

**Relaxations ranked for the loop** (I agree with the proposal's ranking):
1. Relaxing H3: reflection positivity of the Gaussian, then quartic, matrix measure under the inner rotation by π composed with Hermitian conjugation. This conjugation has det +1 and preserves Θ, so the L6526 obstruction does not apply to it. With the printed η, the relevant composite for the actual action is the boost, so the Euclidean version needs the definite contraction (see M1).
2. Relaxing H1: transporting the result to Darboux-tuple backgrounds via Ad_U. Gated on R-b1(iv).
3. The U_ent route for time-paired half-spaces.
4. Relaxing H5: non-inner generator classes for diamonds (STRUCTURAL).
5. Relaxing H2: deformed products (a core change, not proposed).

## SME consultation request
1. Does Araki 1963 (J. Math. Phys. 4, 1343) establish that, for the free scalar field (massive and massless), the von Neumann algebra generated by time-zero fields and momenta smeared in an open half-space equals the algebra of the corresponding wedge? If not, what is the standard citable source for this time-slice equality?
2. Is it already known in the noncommutative-QFT literature (e.g. Grosse–Lechner and related wedge-local constructions) that, on the Moyal plane at constant Θ, the wedge modular flow is inner only for wedges whose edge is Θ-orthogonal to the time-paired plane, with generator ((x¹−a)² ± (x²)²)/(2θ)?

## Recommended disposition
Revise:
- Fix M1 with the snippet below.
- Fix M2 by naming the reconstruction input, and by citing the time-zero fact (after `citecheck` and a reading of the source) or stating it as an input.
- Optionally apply m3.
- Regenerate the payload, re-pin POST, and re-run the certificate.

## Corrected snippet
No new physics is involved. Replace the "Beyond the Gaussian order" sentence with:

```latex
Beyond the Gaussian order, when the indices are contracted with a definite form, as in the Euclidean setting of the Jordan cut, the conjugation by \(e^{\mathrm i\beta Q_a}\) composed with the inverse rotation of the index pair \((1,2)\) and with a translation of \(X^1\) and \(X^2\) by multiples of the identity fixes the background; with the form \(\eta\) of Equation~\eqref{eq:Smatrix} and \(X^1\) timelike, the same holds for the conjugation by the exponential of \(((X^1-a)^2-(X^2)^2)/(2\theta_1)\) composed with the inverse boost of that pair. In either case the continued flow is a symmetry of the quartic term to all orders in the fluctuations; for the other half-spaces no such composition fixes the background, because a linear map of the coordinate matrices implemented by a unitary conjugation preserves \(\Theta\).
```

For M2, the smallest wording change adds one assumption, which is already recorded at L6526. Use it only if no citation is added:

```latex
…which in the free field reconstructed from the Euclidean Gaussian measure, an input as in the paragraph on the conjugate of the half-space state in Section~\ref{sec:status-B}, generate the algebra of a wedge, a standard property of free fields taken here as an input.
```

Also add to the closer's "These statements are for…" list: "the reconstruction of the free field and the generation of the wedge algebra by its time-zero fields".

## Pass-2 checklist
1. Do the mandatory 3(a) full scan of every file in the `scratch/gk304` manifest.
2. Confirm that the payload changes no definition, assumption, scope statement or status passage. I concur that it changes none; it is one new conditional paragraph with no labels.
3. **Stale-text candidates:**
   - appH L49–52: "Which of these charges … and for which \(H_{\mathrm{quad}}\), is not derived here". It is still true as scoped, but now partly answered for half-spaces. Decide whether to require a pointer or route it to the batched corrections, as the proposal suggests.
   - appH L6175: the Rényi scope that excludes spectral-projector wedges.
   - ch06 L171–173 and ch17 L395–410: consistency of the reading.
4. Confirm across chapters that the first index of η is timelike (X¹) and consistent with the Jordan cut's Euclidean time x². This bears on M1.
5. Check that no passage claims or expects that K_0 gives the diamond modular Hamiltonian at constant Θ in an inner sense, which would now be contradicted.
6. Check that the item-216 paragraph is untouched and the blank-line join is intact (preceding bytes `A.\r\n\r\n`, confirmed here).
7. After revision: re-pin POST, re-run the certificate (Overfull ≤ 2pt), and run `citecheck` on any new bib entry (e.g. Araki 1963) and read the source for support.
8. Make sure the frontier and ledger records do not describe this as route-(b) closure or as a first modular identification (m1).

The journal is at `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\304-a-subproblem2-diamond-identification\review-math-r1.md`. My independent check scripts are in `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk\`: `gk304.py` (symbolic and Fock checks), `lat.py` (lattice runs) and `splice.py` (independent splice).
