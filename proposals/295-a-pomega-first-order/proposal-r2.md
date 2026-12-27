# Proposal 295-a-pomega-first-order, round 2

Proposed ordinal 209. Problem A, chain 4, edges (1) `A.P-omega-first-order` and (2) `A.O1-a-omega-independence-LUV2-replica-entropy`. This round answers review-r1, whose verdict was ACCEPT WITH REQUIRED REVISIONS with flag RESEARCHER-DECISION.

**F1 decision: option (b).** Items (i)-(iv) are extended to the slice tuple (J_1,J_3,J_4): ζ_J and b_J replace ζ and b inside the arguments of ω, and the shifts are by the whole of b, under b_J ≠ 0. The modes with b_J = 0 are not left untreated, as the minimum would allow. They get a new exact item (v) for the first-order operator: κ ≡ 0 on lines, and an exact weak first-order formula, coming from a shell, that depends on R alone. The entropy for b_J = 0 stays untreated. Details are under Decisions Taken.

## Result

First-line claim. Take the constant block, first order in ε, and one real Fourier mode with q ≠ 0, for either the four J_μ or the slice tuple (J_1,J_3,J_4) of B's Jordan cut. Then:
- If b_J ≠ 0, P_ω has a first-order derivative on almost every line y_0 + ℤb but none in operator norm. It depends on R alone when ζ_J ∥ b_J. For the four J_μ that condition is F = 0. For the slice tuple it is weaker and holds for some modes with F ≠ 0. In the Poisson expansion of the pairing on smooth vectors, ω enters only at relative order |b|².
- If b_J = 0 (slice tuple, b along x²), the line derivative vanishes. The first-order weak change of the projection of M_ω + εB is given exactly by a boundary integral that depends on R alone, and it comes from an O(ε) shell.
- At the constant block, the replica data of P_ω do not depend on ω, exactly. At first order, for b_J ≠ 0, the L_UV² term depends on R alone only under the stated inputs, in the regime |b|L_UV ≪ 1, and only if first-order replica data exist.

What changed from r1, by finding:

| Finding | Change |
|---|---|
| F1 (major) | Option (b). The opening defines ζ_J and b_J. (i)-(iv) are restated for the tuple: I_± are averaged over [y_J, y_J ± b_J], the shifts are by the full b, κ uses 1_R(y_J), 1_R(y_J + b_J) and ⟨ζ_J·∂ω⟩/⟨b_J·∂ω⟩, and the chords run parallel to b_J. Under b_J ≠ 0 the line diagonal tends to 0. The (iii) claim "ζ not ∥ b ⇒ F ≠ 0 ⇒ ω-dependence" is replaced by the gauge condition ζ_J ∥ b_J, with an explicit note that this condition is F = 0 for four coordinates and weaker for three. The new item (v) covers b_J = 0. New check T8 covers m = 3 (T8a-T8d), with teeth. |
| F2 (major) | S2 applied verbatim. The continuation is adapted to the tuple: "in gauge directions" becomes "for ζ_J ∥ b_J", and "only through Ṗ_ω" becomes "only through the first-order change of P_ω", because Ṗ_ω is defined only for b_J ≠ 0. |
| F3 (minor) | S3 applied verbatim. |
| F4 (minor) | S1 merged with the F1(b) choice. "q ≠ 0" is added verbatim. "Take the four J_μ" becomes "take either the four J_μ or the tuple (J_1,J_3,J_4) of the Jordan cut of Section~\ref{sec:status-B}", and d^m k is kept, since m ∈ {3,4}. b_J = b ≠ 0 for the four J_μ follows from q ≠ 0 and invertible θ_0, which is now stated. |
| F5 (minor, pack) | `verify_295_r2.py`, a new file; r1's `verify_295.py` is untouched. `form()` uses the exact quadratic line-ellipse roots, so there is no root bracketing at all. It integrates **both** layers, s = +1 and s = −1, and asserts dropped lines = 0 (T6d), with a positive control (T6ctrl). It also adds the GK1 and GK3 geometries at kap = 0.9. |
| F6 (minor) | S4 applied verbatim. The closer's "do not" list also gains "show that the pairing of (iv) is the derivative of ⟨φ,P_εψ⟩". |

Established (all for one mode with q ≠ 0, at the constant block):
1. **(i), exact.** The operator identity is restated for any tuple. T8a checks it for m = 3 by 3D Gauss–Hermite Duhamel quadrature: |diff| ≤ 4e-17. Two teeth fire: shifting by the embedded b_J instead of b, and a leftover multiplication term.
2. **(ii), exact on lines, b_J ≠ 0.** For m = 3, the fibre finite-difference derivative equals κ_J, with relative error ≤ 6e-8 on 59 crossing fibres (T8b). Here b has nonzero time component b_2.
3. **(iii), exact.** If ζ_J = λb_J, then κ = −(λ/2)s cos(q·y). The J-components of X then equal those of the pure-gauge mode ζ = λb, so κ is the Ad_U derivative. T8c checks a mode with F ≠ 0 (|q∧a| = 0.91) and ζ ∦ b (|ζ_⊥b| = 0.86): κ_J is ω-independent for three ω, to 3e-10. This shows that r1's (iii) criterion fails for three coordinates. If ζ_J ∦ b_J, κ_J is ω-dependent (tooth).
4. **(iv), expansion level, unchanged in substance.** ∂R, n and n_ω are taken in ℝ⁴, so b·n = b_J·n and ζ·n = ζ_J·n. The quadrature now covers four m = 2 geometries, including GK1 and GK3: F − F_0 slopes are 1.98–1.99, ω-difference slopes 1.97–2.00, and the endpoint tooth gives 0.95–1.02.
5. **(v), new, exact for the first-order operator.** If b_J = 0, then q·y is a function of y_J (q·b = 0), and B = M_{ζ_J·∂ω} J_{cos(q·y)} commutes with M_ω. So κ ≡ 0, and P_ε changes only on an O(ε) shell. If ½ is a regular value, d/dε⟨φ,P_εψ⟩|₀ = −∫_{∂R} cos(q·y)(ζ_J·n) φ̄ ½(ψ(y+b) + ψ(y−b)) dσ, exactly.
   - The formula depends on R alone and equals the (iv) leading term + O(|b|²).
   - T8d checks it by finite-ε coarea quadrature for two ω: relative error 5e-5, which halves as ε halves.
   - Teeth: the κ = 0 pairing misses the change, and dropping the ½(S_b + S_{−b}) factor is resolved by the data (1.1e-2 against 5e-5).
   - ‖(P_ε − P_0)φ‖²/ε converges to a nonzero limit, so the change is a shell.
6. **(vi), unchanged otherwise.** At the constant block, ω-independence is exact. The first-order statement is conditional, for b_J ≠ 0 only, after S2 and S3.

Not established (closer):
- that the (iv) pairing is d/dε⟨φ,P_εψ⟩;
- uniform remainders and tangency points;
- |b|L_UV ≳ 1;
- the entropy for b_J = 0;
- several modes and second order;
- the slice, momenta, state and algebra on nonconstant backgrounds.

The (v) statement concerns the projection of M_ω + εB, not of the exact ω(J^X).

## Target and status

- **Problem A** (appH `sec:status-A`, ledger L13-20, verbatim): `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.` Review-r1 confirmed this independently.
- **Original target** (ch17 `sec:ch17-done` A item; appH Missing step at PRE L2655). Route (a): derive `ass:dictionary`. Route (b): re-derive the other critical-path chains without it. Route (b) includes the nonconstant-background algebra sub-problem (slice, momenta, state, centre).
- **Edges.** These are D4 steps 1 and 1b of review-293-r2's "Not established" list. They feed `A.P-omega-slice-momenta-state-on-range` and, through the slice tuple, B's Jordan-cut area term (appH L3399-3445).
- **Classification:** PROGRAMME-CONDITIONAL. Nothing is DERIVED for a critical-path target.
- **Discrepancies:** none. The r1 note on the 293 paragraph's "square-integrable A" class still applies. This payload states its own class.

## Source reading

Digest + targeted reads. I re-hashed appH before any work: c851444e9f6998acf16374447aeef9613ace8b32 / 1656708, which matches the pin. The `chapters/` tree is clean (git status shows only `reports/graph/frontier.yaml`, this folder and the scout report).

Read for this round:
- review-r1 in full;
- the r1 proposal, payload source, `verify_295.py` and generator;
- appH L2595-2660, the full "A cut without a selected tuple" paragraph and the Missing-step anchor;
- appH L3395-3450, the Jordan cut, the slice x² = 0 and the tuple (J_1,J_3,J_4). Of these, L3433 is the definition of 𝒜^J_D; the other tuple use sites are L3838, L3922 and L3971 (grep);
- the section labels between L2600 and L3500. Only `sec:status-B` at L2685 occurs, so the Jordan cut is in Section `sec:status-B`;
- the gatekeeper's off-default scripts (`fixform.py`, `fixform3.py`) for the exact GK1 and GK3 parameters, so I used the same ζ and q.

The r1 source reading (ch06 `sec:ch6-modular`, ch03 `eq:LUV-def`, appH L5374-5418, the scout report) stands; those passages were not re-read, because nothing that depends on them changed except wording in (vi). No unreadable files.

## Research and reasoning

### 1. The tuple extension (F1, option (b))

Let 𝒥 be the index set of the tuple (m = 4, or m = 3 with 𝒥 = {1,3,4}). Write y_J for the coordinates y_μ with μ ∈ 𝒥, and ζ_J, b_J likewise. ω is a function on ℝ^m. On functions of y ∈ ℝ⁴ it acts through y_J.

- **Operator.** J^X_μ = M_{x^μ} + εJ_{(θ0A)^μ} for μ ∈ 𝒥, exactly, because the Jordan map is linear.
  - The Duhamel derivative at M_{x_J} along V = ζ_J J_{e^{iqy}}, applied to e^{ip·y}, gives the following. With P = p + (1−τ)k̃, where k̃ is k embedded in ℝ⁴:
    ∫d^mk/(2π)^m ω̃(k) ∫dτ ½ i(k·ζ_J) e^{iqy} e^{i(p+k̃)·y}(e^{iP·b} + e^{−iP·b}).
  - Since k̃·b = k·b_J, the k-integral is (ζ_J·∂ω)(y_J + (1−τ)b_J) times e^{iqy}e^{ip(y±b)}.
  - So D_ω[ζ_J J_g]φ = e^{iqy}(I_+φ(y+b) + I_−φ(y−b)), with I_± = ½∫_0^1(ζ_J·∂ω)(y_J ± ub_J)du.
  - The shift is by b, because the Moyal product shifts by ½θ0q in all four coordinates. Only the ω-argument is projected.
  - D_ω[M_{(θ0A)_J}] is multiplication by (θ0A)_J·∂ω, so the cancellation of r1 §1 goes through unchanged.
  - Real mode: I_−(y) = I_+(y−b), since (y−b)_J = y_J − b_J, and cos(q·(y−b)) = cos(q·y).
  - T8a uses two generic parameter sets with b_2 ≠ 0: the shift-by-b_J tooth fires at 3.7e-3 and 5.5e-3 of |rhs|, against a quadrature error below 1e-16.
- **Lines.** The line y_0 + ℤb has diagonal ω(y_{0J} + jb_J). If b_J ≠ 0, this tends to 0 as |j| → ∞, because ω vanishes at infinity on ℝ^m.
  - The rest of r1 §2 applies verbatim with ζ → ζ_J and b → b_J in the ω-arguments. This covers the Riesz projection, the divided difference, and the null set of lines meeting {ω = ½}, which is {y: ω(y_J) = ½} + ℤb and is null in ℝ⁴ iff {ω = ½} is null in ℝ^m.
  - The fibre problem depends only on (y_{0J}, q·y_0), so the m = 2 computations of T3, T4 and T5/T6 are reduced models. The payload says "for m = 2" where it quotes them.
  - T8b checks the m = 3 fibres directly.
- **Gauge condition.** If ζ_J = λb_J (needs b_J ≠ 0), then ⟨ζ_J·∂ω⟩/⟨b_J·∂ω⟩ = λ, so κ = −(λ/2)s cos.
  - The tuple components of X are x^μ + εζ^μ cos(q·y) = x^μ + ελb^μ cos(q·y) for μ ∈ 𝒥. They are exactly those of the mode ζ' = λb, which is pure gauge: ζ' = θ0∂G with G = (λ/2) sin(q·y), so a' = (λ/2)q ∥ q and F' = 0.
  - Hence ω(J^X) = ω(J^{X'}) identically, and the r1 §4 covariance argument gives the Ad_U derivative.
  - For four coordinates, ζ_J = ζ, and ζ ∥ b ⇔ a ∥ q ⇔ F = 0. For three, the component ζ_2 is free, so F ≠ 0 is allowed. This is the gatekeeper's correction, verified in T8c.
- **Poisson expansion.** R as a set in ℝ⁴ is the cylinder {y_J ∈ R}. Its normal n has no x² component, so b·n = b_J·n and ζ·n = ζ_J·n.
  - The substitution y = z − b/2 makes every ω-average symmetric about z_J. The layer has width |b_J·n|, and x² is a spectator.
  - r1 §5 goes through with the leading term −∫cos(q·y)(ζ·n)φ̄ψ dσ over the cylinder. The remainder is O(|b|²): O(|b_J|²) from the averages and O(|b|²) from the Taylor expansion of φ and ψ in all four coordinates.
  - The supports must avoid b_J·n = 0, as before.

### 2. The b_J = 0 modes (new item (v))

- **Setup.** Take 𝒥 = {1,3,4}, b = βe_2. Since q·b = 0, q_2 = 0, so q·y = q·y_J and cos(q·y) is a function of y_J.
  - I_+ = ½(ζ_J·∂ω)(y_J), because the segment is degenerate, and c(y−b) = c(y).
  - So B = M_g ½cos(q·y)(S_b + S_{−b}) = M_g J_{cos(q·y)}, with g = ζ_J·∂ω.
  - J_{cos}φ = ½cos(q·y)(φ(y+b) + φ(y−b)) holds for any b, because cos(q·(y±b)) = cos(q·y).
  - S_{±b} commutes with every multiplication by a function of y_J. So M_ω, M_{g cos(q·y)} and C = ½(S_b + S_{−b}) commute pairwise.
- **Joint calculus.** Fourier-transform in y_2, with momentum P. C becomes cos(Pβ), and P_ε = 1{ω(y_J) + ε g(y_J)cos(q·y_J)cos(Pβ) > ½}, exactly, for the first-order operator.
  - On a line, κ = 0, because s ≡ 0 when the diagonal is constant.
  - P_ε − P_0 is supported where |ω − ½| ≤ ε sup|g|: a shell of width O(ε/|∂ω|).
- **Coarea.** Suppose ½ is a regular value. For smooth compactly supported φ, ψ, φ̂ψ̂ is continuous in y_J and rapidly decaying in P. Then:
  - d/dε⟨φ,P_εψ⟩|₀ = ∫dP/2π ∫_{∂R_J} (g cos(q·y)cos(Pβ)/|∂ω|) φ̂̄ψ̂ dσ_J;
  - with g/|∂ω| = −ζ_J·n on ∂R (n = −∂ω/|∂ω|, outward), this is −∫_{∂R_J×ℝ} cos(q·y)(ζ_J·n) φ̄ Cψ dσ.
  - Sign check: for radial ω, ω(r) + εω'(r)a > ½ ⇔ r < r_0 − εa + O(ε²), so the boundary moves by −εa, consistent with R_ε of (iv).
- **Consequences.**
  - The formula has no ω-dependence beyond R. With Cψ = ψ + O(|b|²) for smooth ψ, it equals the (iv) leading term + O(|b|²).
  - ‖(P_ε − P_0)φ‖² = ε∫|g cos(q·y) cos(Pβ)|/|∂ω| |φ̂|² + o(ε): a shell, so ε^{1/2} in norm on generic vectors.
  - The line derivative (κ = 0) therefore does not give the weak first-order change. This is the gatekeeper's counterexample, now with its exact value.
- **What (v) is about.** It concerns P_ε of M_ω + εB. The O(ε²) norm remainder of ω(J^X) does not commute in general, and its effect on the weak derivative is not analysed. The payload says "the projection P_ε of M_ω + εB" and "an exact statement for the first-order operator".
- **Checks.** T8d:
  - radial ω on ℝ³ (two profiles, ball r_0 = 2.5);
  - φ = f(y_J)h(y_2) and ψ = f_2(y_J)h(y_2), with h Gaussian, so ∫dP e^{−P²}cos(Pβ) = √π e^{−β²/4};
  - Newton solve for the moved boundary at each (angle, P) node, at ε = 2e-4 and 1e-4.
  - Results: exact 0.255521; gauss 0.255496 and 0.255509; quartic 0.255501 and 0.255511. The error ratio is 2.00, so the error is linear in ε.
- **Why not in (vi).** H_S as phrased pairs Ṗ with a kernel. For b_J = 0 the cut change is a shell, with norm change ε^{1/2}, and whether the regularised entropy is differentiable along it is not known. Hence (vi)'s first-order statement is restricted to b_J ≠ 0, and the closer lists "the entropy … for b_J = 0" as untreated.

### 3. F5: the verify pack

- **r1 harness.** It bracketed one root per line with `brentq(f, −3w−1, 3w+1)`, dropped lines whose bracket contained two roots, and assumed the layer next to that root.
- **r2 `form()`.**
  - Along a line base + t b̂, Q is quadratic, so t_in and t_out are closed-form.
  - Both layers are integrated: the s = +1 layer is (max(t_in, t_out−β), t_out), and the s = −1 layer is (t_in − β, min(t_in, t_out − β)). These are exact for convex R, including chords shorter than β.
  - On every node, the s computed from `inR` must equal the layer's sign. Otherwise the line counts as dropped. Lines with a non-positive discriminant miss R, have s ≡ 0, and contribute exactly 0.
  - T6d asserts dropped = 0 and prints the counts and the relative weight of the s = −1 layer. T6ctrl injects a corrupted root (t_out + 0.05) and confirms that the sign check fires.
- **"Nearest exit root".** The gatekeeper's remedy was to choose the exit root nearest the bump. The exact two-root integration supersedes it: no root is chosen, both layers are integrated on every line, and the result is identical wherever the gatekeeper's remedy applies.
- **Poisson limit.** It now integrates the whole ellipse with 3000 Gauss–Legendre nodes instead of a ±6w arc, so the far side is included.
- **Results.**
  - Default disc and r1 off-default ellipse: the F values are identical to r1 to 6 digits. In the off-default ellipse the bump sits on the entry side (b·n = −0.986), so all of its weight is in the s = −1 layer, and r1's single-root harness had in effect computed that layer, through the internal sign in `kappa`.
  - GK1 (ellipse 3×2, b̂ at 1.1, ζ = (−0.5, 0.6), q = 0.3ê⊥, bump at 2.2, w = 0.35, kap = 0.9): 238 lines meet R and 162 miss R (exact zero), 0 dropped; s = −1 weight 4.7e-10. F − F_0 slopes 1.99, 1.99, 1.99. Difference slopes 1.97 and 1.97, with diff/β² converging to −2.50e-3 and 1.16e-2. Endpoint tooth 0.96. These agree with the gatekeeper's numbers.
  - GK3 (disc 2.5, b̂ = e_2, ζ = (1, 0.3), q = (0.5, 0), bump at 1.2, w = 0.35, kap = 0.9): 346 lines meet R and 54 miss it, 0 dropped. Slopes 1.98, 1.98, 1.98. Differences 1.97 and 2.00. Tooth 0.95.

### 4. Fork list (updated, derivation-first)

r1 §7 stands, with these changes.
- Avenue 0 of the review, the slice extension with b_J ≠ 0, is done here, and b_J = 0 is done at the level of the first-order operator.
- Ranked open avenues:
  1. **H_S in B's proper-time replica on the constant block, for the slice tuple.** Σ_n's cross block near ∂D is explicit there, and this is the step that turns (vi) into a derivation at leading order in |b|L_UV. Positive.
  2. **H_T: the tangency points**, O(|b|²) or O(|b| ln|b|). Positive and local.
  3. **`A.P-omega-slice-momenta-state-on-range`.** For b_J ≠ 0, B shifts in x² by b_2 ≠ 0 in general, so P_ω no longer commutes with ad_1 at first order. The slice construction of L3426-3434 therefore has to be redone. It can consume κ_J, the ζ_J ∥ b_J gauge identification and (v). Positive and upstream of H_D.
  4. **Entropy response to the b_J = 0 shell** (new). Is the replica entropy differentiable along a shell-type cut change? The exact weak formula of (v) is the input. Mixed.
  5. **|b|L_UV ≳ 1 with a converged regulator; the O1-b map.** Mixed.
  6. *(Bottom.)* Second order, or several modes in norm topology.

## Claim classification

| # | Claim | Class |
|---|---|---|
| C1 | J^X = M_{x_J} + εJ_{(θ0A)_J}; ω(J^X) = M_ω + εB + O(ε²) | established identity |
| C2 | B = cos(q·y)(I_+S_b + I_−S_{−b}), I_± averaged over [y_J, y_J ± b_J], shifts by the full b, no multiplication part | established derivation (+ T1 for m = 2 and T8a for m = 3) |
| C3 | no gap at ½ | established |
| C4 | for b_J ≠ 0: fibre analyticity a.e. and fibre derivative = κ_J | established (+ T3 for m = 2, T8b for m = 3) |
| C5 | ‖P_ε − P_0‖ ↛ 0 near chords parallel to b_J where c ≠ 0 | established two-point argument + m = 2 computation |
| C6 | ζ_J ∥ b_J ⇒ κ = −(λ/2)s cos = the Ad_U derivative; for m = 3 this includes F ≠ 0 modes | established (+ T2b, T8c) |
| C7 | ζ_J ∦ b_J: κ depends in general on ω, only near ∂R; flat ∂R with ω = h(n·y) gives R only | established |
| C8 | weak form = −∫cos(ζ·n)φ̄ψ + O(\|b\|²) | expansion-level derivation (non-uniform; supports away from tangency) + quadrature in 4 geometries |
| C9 | two-level model ε² ln(1/ε) | model computation |
| C10 | b_J = 0: κ ≡ 0, exact weak first-order formula of the projection of M_ω + εB, R alone, shell (ε^{1/2}) | established derivation for the first-order operator (+ T8d) |
| C11 | constant block: replica data ω-independent | established |
| C12 | first order, b_J ≠ 0: L_UV² term = that of 1_{R_ε}(J), ω-independent at leading order in \|b\| | conditional (existence and differentiability of first-order replica data, H_S, H_T, B's hypotheses, \|b\|L_UV ≪ 1) |
| C13 | the ω-dependence is not a contact term or a proper-time-limit change | established structural observation |
| C14 | the (iv) pairing equals d/dε⟨φ,P_εψ⟩ for b_J ≠ 0 | unresolved; listed in the closer |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex` (only file).

**Anchor.** Insert immediately before the full anchor `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:`, as specified:
- The full anchor occurs exactly once; the short form occurs 9 times. The generator asserts both.
- It sits at PRE line 2655, directly after the closer "… derive the dictionary assumption, and close nothing in Problem~A." of "A cut without a selected tuple", and a blank line.
- Insert-only: no existing sentence is removed or replaced.

**Labels used:** `sec:status-B` (appH L2685, ×3), `eq:LUV-def` (ch03 L119), `ass:emergent-op` (ch08 L288). All are unchanged from r1, and all exist. There are no new labels and no citations.

**Stale passages:** none. The preceding paragraph's closer scopes its own content (r1 D-e stands).

The exact r1→r2 change record is `diff_r1_r2.txt`: a sentence-level unified diff written by `make_payload_r2.py`, with 29 source lines removed, 44 added and 20 unchanged. The block below is the LF view of `payload_src_appH_r2.tex` (sha1 81bfbcce…). The integrated bytes are `payload_appH_r2.crlf.tex` (sha1 824aff11…, 13356 B, 76 CRLF).

```latex
\paragraph{The projection \(P_\omega\) at first order about the constant block (derivation within the class; not closure).}
Keep the notation and the first-order class of the preceding paragraph and take either the four \(J_\mu\) or the tuple \((J_1,J_3,J_4)\) of the Jordan cut of Section~\ref{sec:status-B}, with \(\omega\) and \(R\) on \(\mathbb R^m\) regarded as a function and a set of \(y\in\mathbb R^4\) through the coordinates \(y_J\) of the tuple, with \(\int(1+\lvert k\rvert^2)\lvert\widetilde\omega(k)\rvert\,\mathrm d^mk<\infty\), and with one real Fourier component \(A_\alpha=a_\alpha\cos(q\cdot y)\), \(a\) constant and \(q\neq0\).
Put \(\zeta=\theta_0a\) and \(b=\tfrac12\theta_0q\), so that \(q\cdot b=0\), and let \(\zeta_J\) and \(b_J\) be their components along the tuple.
For the four \(J_\mu\), \(\zeta_J=\zeta\) and \(b_J=b\neq0\), since \(\theta_0\) is invertible; for the three, \(b_J=0\) when \(b\) points along \(x^2\).
Items (ii) to (iv) assume \(b_J\neq0\), and (v) treats \(b_J=0\).

(i) \emph{The operator at first order.} The Jordan operator is linear in the matrix and \(\mathcal J_{x^\mu}=\mathcal M_{x^\mu}\), so \(J^X=\mathcal M_{x_J}+\epsilon\,\mathcal J_{(\theta_0A)_J}\) exactly, and
\[
  \omega(J^X)=\mathcal M_\omega+\epsilon B+O(\epsilon^2),\qquad
  B\phi(y)=c(y)\,\phi(y+b)+c(y-b)\,\phi(y-b),
\]
with \(c(y)=\cos(q\cdot y)\,I_+(y)\) and \(I_\pm(y)=\tfrac12\int_0^1(\zeta_J\cdot\partial\omega)(y_J\pm ub_J)\,\mathrm du\), which for the four \(J_\mu\) are those of the preceding paragraph, and \(I_-(y)=I_+(y-b)\).
The shifts are by the whole of \(b\); \(\zeta_J\) and \(b_J\) enter only the arguments of \(\omega\).
The derivative \(D_\omega\) of the preceding paragraph, with \(\mathrm d^mk\) and \(k\cdot\mathcal M_{x_J}\), gives the plane-wave formula there with these \(I_\pm\) and the term \(-(\zeta_J\cdot\partial\omega)\phi\), which is cancelled by \(D_\omega[\mathcal M_{(\theta_0A)_J}]\), the multiplication by \((\theta_0A)_J\cdot\partial\omega\), so \(B\) has no multiplication part.
It couples \(y\) only to \(y\pm b\): to first order \(\omega(J^X)\) acts on each line \(y_0+\mathbb Zb\) as a Jacobi matrix with diagonal \(\omega(y_{0J}+jb_J)\).

(ii) \emph{No gap; the derivative on each line.} The spectrum of \(\mathcal M_\omega\) is the closure of the range of \(\omega\), an interval with \(\tfrac12\) in its interior, since \(\omega\) is continuous, exceeds \(\tfrac12\) on \(R\) and tends to \(0\) at infinity.
A perturbation of norm \(\epsilon\lVert B\rVert\) moves the spectrum by at most that amount, so no gap at \(\tfrac12\) wider than \(2\epsilon\lVert B\rVert+O(\epsilon^2)\) opens, and the perturbation theory of isolated spectral parts does not apply to \(P_\omega\).
On a line that does not meet \(\{\omega=\tfrac12\}\), which is almost every line when that set has measure zero, \(\tfrac12\) is at a positive distance from the spectrum of the Jacobi matrix, whose diagonal tends to \(0\) since \(b_J\neq0\).
There the projection onto its spectrum above \(\tfrac12\) is analytic in \(\epsilon\) near \(0\), and its derivative at \(0\) couples \(y\) and \(y+b\) with the divided difference of the indicator times \(c(y)\); since \(\omega(y_J+b_J)-\omega(y_J)=\langle b_J\cdot\partial\omega\rangle_y\), this is
\[
  \kappa(y)=-\tfrac12\bigl(1_R(y_J)-1_R(y_J+b_J)\bigr)\cos(q\cdot y)\,
  \frac{\langle\zeta_J\cdot\partial\omega\rangle_y}{\langle b_J\cdot\partial\omega\rangle_y},\qquad
  \langle f\rangle_y=\int_0^1f(y_J+ub_J)\,\mathrm du .
\]
The radius of analyticity is not uniform: \(\langle b_J\cdot\partial\omega\rangle_y\to0\) for pairs \(y_J\in R\), \(y_J+b_J\notin R\) that approach a chord of \(\partial R\) parallel to \(b_J\).
Where \(c\) does not vanish at the ends of such a chord, \(\epsilon c\) mixes the two points of a pair at an angle close to \(\pi/4\) on lines on which \(\omega(y_J)-\omega(y_J+b_J)\) is small compared with \(\epsilon\lvert c(y)\rvert\) and the other points stay away from \(\tfrac12\), so \(\lVert P_\epsilon-P_0\rVert\) does not tend to \(0\).
For \(m=2\), a disc and an ellipse with \(\zeta\perp b\), the computed supremum over lines of \(\lVert P_\epsilon-P_0\rVert\) is \(1\) at \(\epsilon=10^{-2},10^{-3},10^{-4}\).
Thus \(P_\omega\) has no first-order expansion in operator norm, and \(\kappa\) defines an unbounded operator \(\dot P_\omega\).
A multiplication perturbation \(\epsilon\mathcal M_g\) would move \(\partial R\) by a layer of width of order \(\epsilon\) and give \(\lVert(P_\epsilon-P_0)\phi\rVert\) of order \(\epsilon^{1/2}\) for \(\phi\) continuous and nonzero on \(\partial R\); \(B\) has no such part, and in a two-level model of the pairs near a chord their contribution to \(\lVert(P_\epsilon-P_0)\phi\rVert^2\) is of order \(\epsilon^2\ln(1/\epsilon)\).

(iii) \emph{Gauge and curvature directions.} If \(\zeta_J=\lambda b_J\), then \(\kappa=-\tfrac\lambda2\bigl(1_R(y_J)-1_R(y_J+b_J)\bigr)\cos(q\cdot y)\).
This is bounded and depends on \(R\) alone; the components of \(X\) along the tuple are then those of the mode with \(\zeta=\lambda b\), that is \(a\parallel q\) and \(F=0\), and \(\kappa\) is the derivative of the conjugation of \(1_R(J)\) by the unitaries \(e^{\mathrm i\epsilon G}\), \(G=\tfrac\lambda2\sin(q\cdot y)\), as the covariance in (i) of the preceding paragraph requires.
For the four \(J_\mu\) the condition \(\zeta_J\parallel b_J\) is \(F=0\); for the three it is weaker, and some modes with \(F\neq0\) satisfy it.
If \(\zeta_J\) is not parallel to \(b_J\), \(\kappa\) depends in general on \(\omega\) beyond \(R\), through the ratio of the averages of \(\zeta_J\cdot\partial\omega\) and \(b_J\cdot\partial\omega\) on the segments of length \(\lvert b_J\rvert\) that cross \(\partial R\), hence only through \(\omega\) near \(\partial R\).
Where \(\partial R\) is flat and \(\omega\) depends there only on the normal coordinate, the ratio is \((\zeta_J\cdot n)/(b_J\cdot n)\), with \(n\) the normal, and \(\kappa\) depends on \(R\) alone.

(iv) \emph{The Poisson expansion.} Take \(\partial R\), its outward normal \(n\) and \(n_\omega=\partial\omega/\lvert\partial\omega\rvert\) in \(\mathbb R^4\), so that \(b\cdot n=b_J\cdot n\) and \(\zeta\cdot n=\zeta_J\cdot n\), and let \(\phi\), \(\psi\) be smooth with compact supports on which \(b\cdot n\) does not vanish on \(\partial R\).
In
\[
  \langle\phi,\dot P_\omega\psi\rangle=\int\kappa(y)\bigl(\bar\phi(y)\psi(y+b)+\bar\phi(y+b)\psi(y)\bigr)\,\mathrm d^4y
\]
write \(y=z-\tfrac b2\).
Each average is over a segment symmetric about \(z_J\), so it is the value at \(z\) up to \(O(\lvert b\rvert^2)\), and the ratio is \((\zeta\cdot n_\omega)/(b\cdot n_\omega)\) at \(z\).
The points \(z\) lie in a layer about \(\partial R\) of width \(\lvert b\cdot n\rvert\), symmetric up to \(O(\lvert b\rvert^2)\), so the terms odd in the distance from \(\partial R\) cancel.
Among them is the only term of order \(\lvert b\rvert\) that depends on \(\omega\), through the derivative of \(n_\omega\) along itself, \((1-n_\omega n_\omega^{\mathrm T})\,\partial\ln\lvert\partial\omega\rvert\). Hence
\[
  \langle\phi,\dot P_\omega\psi\rangle=-\int_{\partial R}\cos(q\cdot y)\,(\zeta\cdot n)\,\bar\phi\,\psi\,\mathrm d\sigma+O(\lvert b\rvert^2).
\]
The leading term depends on \(R\) alone: it is the derivative at \(\epsilon=0\) of the form of \(1_{R_\epsilon}\), with \(R_\epsilon=\{y:y+\epsilon\zeta\cos(q\cdot y)\in R\}\) the region \(R\) pulled back by the symbol \(y+\epsilon\theta_0A\) of \(X\).
So \(\omega\) enters only at relative order \(\lvert b\rvert^2=\tfrac14\lvert\theta_0q\rvert^2\), with two more powers of \(\theta_0q\) than the leading term.
In quadrature computations for \(m=2\), two discs and two ellipses with oblique \(b\), the correction and the difference between two \(\omega\) with the same \(R\), a monotone reparametrisation and an anisotropic profile, scale as \(\lvert b\rvert^{1.97}\) to \(\lvert b\rvert^{2.00}\) with nonzero coefficients; averages taken from the end of the segment instead give order \(\lvert b\rvert\).

(v) \emph{Modes with \(b_J=0\).} For the three coordinates let \(b\) point along \(x^2\).
Then \(q\cdot y\) depends on \(y_J\) alone, since \(q\cdot b=0\), and \(B=\mathcal M_{\zeta_J\cdot\partial\omega}\,\mathcal J_{\cos(q\cdot y)}\), where \(\mathcal J_{\cos(q\cdot y)}\) is the multiplication by \(\cos(q\cdot y)\) times \(\tfrac12(S_b+S_{-b})\), with \(S_{\pm b}\phi(y)=\phi(y\pm b)\); \(B\) commutes with \(\mathcal M_\omega\).
Every line has the constant diagonal \(\omega(y_{0J})\), so \(\kappa=0\), and the projection \(P_\epsilon\) of \(\mathcal M_\omega+\epsilon B\) onto its spectrum above \(\tfrac12\) differs from \(1_R(J)\) only on a shell about \(\partial R\) of width of order \(\epsilon\).
If \(\tfrac12\) is a regular value of \(\omega\), the joint spectral calculus of these commuting operators and the coarea formula give, for smooth \(\phi\), \(\psi\) with compact supports, exactly
\[
  \frac{\mathrm d}{\mathrm d\epsilon}\langle\phi,P_\epsilon\psi\rangle\Big|_{\epsilon=0}
  =-\int_{\partial R}\cos(q\cdot y)\,(\zeta_J\cdot n)\,\bar\phi(y)\,\tfrac12\bigl(\psi(y+b)+\psi(y-b)\bigr)\,\mathrm d\sigma .
\]
This depends on \(R\) alone and agrees with the leading term of (iv) up to \(O(\lvert b\rvert^2)\), while \(\lVert(P_\epsilon-P_0)\phi\rVert^2/\epsilon\) has a limit that is nonzero in general.
For these modes the derivative on lines therefore vanishes and does not give the first-order change of the form, which comes from a shell, as for a multiplication perturbation.

(vi) \emph{Replica data.} At the constant block \(P_\omega=1_R(J)\) for every \(\omega\) with \(\{\omega>\tfrac12\}=R\), so the replica data of the Gaussian state restricted by \(P_\omega\) do not depend on \(\omega\): for the tuple \((J_1,J_3,J_4)\) they are those of the Jordan cut of Section~\ref{sec:status-B}, with its \(\LUV^2\) term under the hypotheses stated there.
At first order the slice, the momenta and the state are not constructed here; if the replica data are defined and differentiable in \(\epsilon\), their change is the sum of the change of the state with the cut \(1_R(J)\) held fixed, which does not involve \(\omega\), and the change of the cut, which involves \(\omega\) only through the first-order change of \(P_\omega\) and, for \(\zeta_J\parallel b_J\), depends on \(R\) alone.
For \(b_J\neq0\) and \(\zeta_J\) not parallel to \(b_J\), suppose that the first-order change of the regularised entropy with the cut is the pairing of \(\dot P_\omega\) with a kernel that varies slowly on the scale \(\lvert b\rvert\) away from the points where \(b\) is tangent to \(\partial R\), and that those points do not contribute at this order.
This needs \(\lvert b\rvert\LUV\ll1\), which for \(\LUV\) of Equation~\eqref{eq:LUV-def} and \(\lvert\theta_0\rvert\) of order \(\Theta\) means \(\lvert q\rvert\,\Theta^{1/2}\ll1\), background modes longer than the Moyal length.
Then by (iv) the cut enters as the Jordan cut \(1_{R_\epsilon}(J)\), and \(\omega\) only at relative order \(\lvert b\rvert^2\), so that the \(\LUV^2\) term is that of \(1_{R_\epsilon}(J)\) at first order in \(\epsilon\) and leading order in \(\lvert b\rvert\), and does not depend on \(\omega\).
The dependence on \(\omega\) is one of the subsystem, not of an operator: it is neither a contact term \(Q_sR_G\) of an endomorphism nor a change of the proper-time limit shared by the effective action and the replica entropy, and in the argument above it is kept out of the \(\LUV^2\) term by the smallness of \(\lvert b\rvert\LUV\).

These are an exact first-order operator identity in (i), exact statements on each line with finite-matrix computations in (ii), exact statements in (iii), an expansion in \(\lvert b\rvert\) with quadrature computations in (iv), an exact statement for the first-order operator in (v), and an exact statement at the constant block and a conditional one in (vi), with finite-matrix and quadrature checks for the three coordinates.
The regularity of the replica data in the cut and the inertness of the tangency points are inputs of (vi), and the area term of \(1_{R_\epsilon}(J)\) is that of Section~\ref{sec:status-B} under its hypotheses.
At first order in \(\epsilon\) and for \(b_J\neq0\) the derivative of \(P_\omega\) exists on almost every line, with the pairing of (iv) on smooth vectors, and not in operator norm, and it depends on \(\omega\) beyond \(R\) only if \(\zeta_J\) is not parallel to \(b_J\) and, in the Poisson expansion, only at relative order \(\lvert b\rvert^2\); for \(b_J=0\) it vanishes on lines, and the first-order change of the form, from a shell, depends on \(R\) alone.
They do not show that the pairing of (iv) is the derivative of \(\langle\phi,P_\epsilon\psi\rangle\), bound the remainder in (iv) uniformly or near the tangency points, compute replica traces of \(P_\omega\) or the entropy for \(\lvert b\rvert\LUV\gtrsim1\) or for \(b_J=0\), treat several Fourier components, orders beyond the first, the slice, the momenta, the state or the algebra on nonconstant backgrounds, the electric centre or a gauge-invariant subalgebra, identify the regions with diamonds without Assumption~\ref{ass:emergent-op}, derive the dictionary assumption, and close nothing in Problem~A.
```

Snippet audit against the review:
- **S2** is present verbatim: "At first order the slice, the momenta and the state are not constructed here; if the replica data are defined and differentiable in \(\epsilon\), their change is the sum of".
- **S3** is present verbatim: "and in the argument above it is kept out of the \(\LUV^2\) term by the smallness of \(\lvert b\rvert\LUV\)."
- **S4** is present verbatim: "exists on almost every line, with the pairing of (iv) on smooth vectors, and not in operator norm,".
- **S1** is merged with F1(b), as the review permits ("merged with your F1 choice"):
  - "\(a\) constant and \(q\neq0\)" is verbatim.
  - "take the four \(J_\mu\)" is widened to "take either the four \(J_\mu\) or the tuple \((J_1,J_3,J_4)\) …".
  - d^4k stays d^mk, because m = 3 is now in scope.

## Verification scripts

All are run from the repository root. Each run is capped at 10 minutes and finishes in under about 1 minute; the cert takes about 4 minutes. r1 files are kept unchanged (`verify_295.py` 9bebe8b8…, `payload_src_appH_r1.tex` 182e1ee0…).

| File | sha1 | Content |
|---|---|---|
| `verify_295_r2.py` | 2c392b9b140ebac7fc7131e3c6f2ab4955514bfa | 63 checks, 23 of them teeth (T1-T4, T7 as r1; T5/T6 rebuilt; T6ctrl, T6d; T8a-d) |
| `verify_295_r2.out` | 754996017abd0b87082bed29e155cbeaff80d7d3 | expected output (deterministic; a re-run gave the same sha1) |
| `make_payload_r2.py` | 844a77177348e58268a07a50ff9b274e4d27e13c | PRE pin, kit guards, own guards, splice, diff_r1_r2 |
| `make_payload_r2.out` | 02c7e284be4a8dfb4f2ee4f9f4ea8faf6e3c4094 | generator output |
| `payload_src_appH_r2.tex` | 81bfbcceafaba39e43d25ecb337c395d099be885 | LF payload source |
| `payload_appH_r2.crlf.tex` | 824aff11a3c471291d1b96b78538e5277029f3f5 | CRLF payload, 13356 B |
| `appH-microscopic-proofs-spliced-r2.tex` | 68740cdb593d055063229cec06e52f3684db9b3a | spliced copy (= POST) |
| `diff_r1_r2.txt` | 47456ce4083276dc5bdfc06749751780a626e89b | exact r1→r2 source diff |
| `cert-r2.log` | 3ed819f250b1afc2b8bd9f768afd527577ad65bf | compile certificate |
| `lattice_entropy_295.py/.out` | unchanged from r1 | exploratory; not in the payload |

Reproduction pack:

```
python proposals/295-a-pomega-first-order/verify_295_r2.py
  -> T1..T4, T7 lines identical to r1 (T1 |diff|~1e-16; T3 rel err <= 4e-8; T4b 1.000 x3; T4d 0.891 .. 0.957)
     TEETH-FIRED T6ctrl corrupted layer has s != +1 at some node (guard fires)
     T6d dropped lines = 0 in all four geometries: default disc (254 meet / 146 miss), off-default ellipse
         (400/0, s=-1 weight 1.0: bump on the entry side), GK1 (238/162, s=-1 weight 4.7e-10), GK3 (346/54)
     T6 slopes of F-F0: disc 1.99 x3; ellipse 1.99 x3; GK1 1.99 x3; GK3 1.98 x3
     T5a/T5b slopes: disc 1.99/1.98; ellipse 1.97/1.97; GK1 1.97/1.97 (diff/b^2 -> -2.50e-03, 1.16e-02);
         GK3 1.97/2.00 (-1.62e-03, -2.31e-03); T5c endpoint teeth 1.02, 0.98, 0.96, 0.95
     T8a m=3 Duhamel |diff| 3.98e-18, 4.22e-17; shift-by-b_J tooth 3.7e-03, 5.5e-03 of |rhs|
     T8b m=3 fibre FD = kappa_J: 4.8e-08 (aniso, 29 fibres), 5.9e-08 (quartic, 30 fibres)
     T8c zeta_J = lam b_J, |q^a - a^q| = 0.91: max 3.3e-10 for three omega; tooth "|zeta_perp b| = 0.86 yet
         omega-independent"; zeta_J not || b_J tooth max diff 1.39e-02
     T8d b_J=0: w=0.6495 c=0.0184 constant; exact 0.255521, gauss 0.255496 0.255509, quartic 0.255501 0.255511,
         err ratio 2.00; factor tooth rel diff 1.11e-02 vs 4.8e-05; (iv)-difference slope 1.997;
         norm^2/eps 0.518898 0.518895
     last line "ALL CHECKS PASS (63)"
python proposals/295-a-pomega-first-order/make_payload_r2.py
  -> PRE c851444e9f6998acf16374447aeef9613ace8b32 1656708 B
     anchor: full Missing-step anchor occurs exactly once (short form occurs 9 times)
     payload guards: CLEAN ; 23 kit CTRL-FIRED lines (bom ... orphan-name, token-count:\LUV)
     backslash-survival: CLEAN ; CTRL-FIRED backslash-survival
     status/hard-number tokens: CLEAN ; CTRL-FIRED status-tokens
     r1 gauge-criterion sentence absent: CLEAN ; CTRL-FIRED
     INS 824aff11a3c471291d1b96b78538e5277029f3f5 13356 B 76 CRLF
     POST 68740cdb593d055063229cec06e52f3684db9b3a 1670064 B (= PRE + INS: True)
     insert at PRE line 2655
     diff_r1_r2.txt 47456ce40832: 29 source lines removed, 44 added, 20 unchanged (r1 61 lines, r2 76 lines)
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/295-a-pomega-first-order/appH-microscopic-proofs-spliced-r2.tex --probe "Modes with"
  -> 68740cdb... (1670064 B); rc=[0,0,0,0]; undefined 0; multiply defined 0; bibtex warnings 0;
     Overfull hbox total 0, >2.0pt 0, max 0.000pt; 672 pages; probe 1; git diff --check rc=0;
     control FIRED; scratch removed; CERT PASS
```

The token pins are \LUV 7, \ref 4 (sec:status-B ×3 and ass:emergent-op), \eqref 1, \kappa 8 and \dot 4. The payload has 26 CTRL-FIRED lines in total. It contains no `\cite` and no new label.

Right-margin scan: 0 Overfull hboxes (>2pt: 0, max 0.000pt) in the spliced build. Every inline formula is within the kit's 90-byte cap.

## Decisions Taken

- **D-F1 (RESEARCHER-DECISION): option (b).**
  - Reasons:
    - The slice tuple is the one B's Jordan cut uses. Option (a) would cut the package's only link to B's L_UV² area term, which is the reason edge 2 matters for the infrared chain.
    - The extension is a derivation, not an assumption. The operator algebra in §1 is exact for any tuple (T8a), the fibre statements carry over under b_J ≠ 0 (T8b), and the gauge condition is corrected to ζ_J ∥ b_J (T8c).
  - Rejected: option (a). It is sound but loses the B anchor, and it leaves (vi)'s "for the tuple (J_1,J_3,J_4)" sentence orphaned.
- **D-F1b (beyond the review's minimum): b_J = 0 treated in (v), not just recorded as untreated.**
  - The commuting structure makes the first-order operator's weak derivative exactly computable. The result is positive and derivation-grade: it depends on R alone. It answers the gatekeeper's counterexample with its value, not only its existence.
  - Kept narrow: it is stated for the projection of M_ω + εB, the entropy for b_J = 0 is listed as untreated, and (vi)'s first-order statement is restricted to b_J ≠ 0.
  - Fallback, if the gatekeeper prefers the minimum: delete item (v), replace "and (v) treats \(b_J=0\)" with "and modes with \(b_J=0\) are not treated", renumber (vi) to (v), and delete the clause "for \(b_J=0\) it vanishes on lines, … depends on \(R\) alone" and "an exact statement for the first-order operator in (v)," in the closer. Nothing else depends on (v).
- **D-F5: exact two-root integration in place of nearest-exit-root bracketing.** It removes root selection altogether and integrates the s = −1 layer instead of estimating its weight, with the dropped-line count asserted and controlled. Rejected: keeping `brentq` with a nearest-root heuristic, which still silently omits the second layer.
- **D-S1 merge.** S1's "q ≠ 0" is verbatim. Its "take the four J_μ" and d^4k are widened, as required by option (b); the review offers S1 "under option (a)" as the tuple fix.
- r1 D-a to D-e stand.

## Milestone assessment

Routine.
- Both edges are answered more completely in a stated class: the slice tuple, with b_J ≠ 0 and b_J = 0 at the first-order-operator level.
- No critical-path step is derived from the matrix theory. (vi)'s first-order statement keeps its inputs: existence and differentiability, H_S, H_T, B's hypotheses, and |b|L_UV ≪ 1.
- Not a breakthrough.

## Status-label recommendation

The critical-path list (ch17 criterion / appH ledger) is A, B, C, D1, E, F, G-derived and N. Problem A stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL. B is unaffected. No label change is recommended. The payload carries no status tokens (guarded).

## Author decision needed

None.

## Remaining open step

For edge 2:
- derive H_S in B's proper-time replica for the slice tuple (fork 1);
- derive H_T (fork 2);
- show that the (iv) pairing is d/dε⟨φ,P_εψ⟩ for b_J ≠ 0 (C14);
- treat the entropy response for b_J = 0 (fork 4);
- treat |b|L_UV ≳ 1;
- treat several modes and second order.

For Problem A, the Missing step is unchanged. Next is `A.P-omega-slice-momenta-state-on-range`. For b_J ≠ 0 it must handle the x² shift b_2 of B, which breaks commutation with ad_1 at first order.

## Special instructions for the gatekeeper

- **F1(b) core.** Re-derive that the m = 3 Duhamel derivative shifts φ by the full b, with ω-arguments y_J ± u b_J. The point is that k̃·b = k·b_J for k̃ supported on 𝒥. Also check that ζ_J ∥ b_J makes the tuple components of X equal to those of the pure-gauge mode λb.
- **Item (v).**
  - Check that q_2 = 0 when b ∥ e_2: it follows from q·b = 0.
  - Check that B = M_{ζ_J·∂ω}J_{cos(q·y)} and that the three operators commute.
  - Check the sign of the coarea formula (n outward, g/|∂ω| = −ζ_J·n).
  - (v) must not be read as a statement about the exact ω(J^X) or about the entropy.
- **F5.** Please re-run the GK1 and GK3 lines and an off-default of your own, for example kap = 0.3 or a different bump width. `form()` now integrates both layers exactly.
- **Must not be asserted:**
  - that r1's T6 numbers were wrong: they are reproduced to 6 digits;
  - that (vi) holds for b_J = 0;
  - that the slice construction exists on the first-order background.
- If (v) is judged out of scope, the fallback edit is listed under D-F1b. It is a mechanical deletion; the generator's token pins would change to \kappa 7 and \ref 4.
