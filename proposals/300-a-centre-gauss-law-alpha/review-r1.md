VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/1

## Verdict
The core results hold. The pure-gauge intertwining (it is gauge covariance, `O_ε = Ad e^{iεc_0 s}`), the centre structure, the magnetic-mode obstruction, the Coulomb intertwiner and the fixed-cut tilt all re-derive independently, and the mechanics are clean. One displayed relation has the wrong sign under the book's own conventions, and three small wording fixes are needed before integration.

## Source reading
I used the digest plus targeted reads; this was not a full scan. PRE re-hashed to `2cdae0f3bd229fb73a6650e369f64aed6dbcd0ab` / 1708800 (the pin). The tree is dirty only because of the uncommitted integrations 209-213, as expected.

Read in full:
- appH L2599-2992: items 208-213, A's Missing step and the anchor.
- B's "Order L_UV^2: locality of the coupling … Gauss-law edge sector" paragraph (L6165-6190), including "Gauss charge at Σ" (L6174-6178) and "Relation to the contacts" (L6180).
- appH L850 and L891 (the convention `[f,g]_⋆ = i{f,g}+…`).
- The Faddeev-Popov convention `(T_X u)^ν = i[X^ν,u]` (L2352) and the off-shell sentence (L2382).
- ch06 L122-154 (Def 6.2 text).
- The dominant-representation / FFHS passages (L9360-9392).

The payload changes no definition, assumption, scope statement or status passage, so no full scan is triggered.

## Claim under review
At first order, for one mode with `q_1 = 0` (`b_2 = 0`), against the linearised Gauss generator `G_ε(λ) = E(D_ελ)`, `D_ε = ∂ + ε a_S Ξ_s`:
- (i) the invariant subalgebra has a centre made of momenta in `cl P_V range D`, which at the constant block is the electric centre;
- (ii) for pure-gauge modes, 212's `α_ε` carries the invariant subalgebra and its centre onto the deformed ones, and the centre is moved, not fixed;
- (iii) for magnetic modes, no generator with a componentwise `T_w` cut derivative intertwines; there is a leading-order convex statement; the Coulomb intertwiner exists but is not cut-compatible;
- (iv) the centre tilts at fixed cut, so the split needs a third term.

Original target (Problem A item of `sec:ch17-done`): "Assumption~\ref{ass:dictionary} is derived, or the chains of the other items are re-derived without invoking it." The sub-problem addressed is route (b): constructing the algebra "on nonconstant backgrounds, with its slice, canonical momenta, state and centre".

Ledger label, verbatim: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." The Chapter 17 critical-path set is A, B, C, D1, E, F, G-derived, N; I found no discrepancy.

## Checks performed

**Reproduction pack**
- `verify_300.py` default and `--offdef`: both give `SUMMARY: 0 FAIL`, no CTRL-DEAD, and outputs byte-identical (after EOL normalisation) to the recorded `.out` files.
- B1-B4, C2 and D2-D5 values match the stated invariants.
- The proposal's "8 CTRL-FIRED" is wrong: the script fires 7 controls (A2, A5, A7c, B7, C2 twice, D4). This is non-blocking.

**Kit**
- `payload_kit.py selftest`: SELFTEST PASS.
- `make_payload_r1.py`: all guards CLEAN with their controls fired; INS `845522c0…` / 8131 B.

**POST, computed independently**
- The full anchor occurs exactly once in PRE.
- `pre.replace(anchor, ins+anchor, 1)` gives `31ad832b1c27ff1db7461987b51506bce0997103` / 1716931, identical to the spliced file.
- INS ends CRLF+CRLF, with no bare LF or CR, no BOM and no non-ASCII bytes. The blank-line join after 213's closer is preserved.

**Certificate**
- Re-run out of repo: CERT PASS, 0 Overfull boxes above 2pt (max 0.000pt), probe count 1, diff-check control fired.

**Independent re-derivations**
1. **Moyal identities.** By hand: `i[c,f]_⋆ = −s(f(y+b) − f(y−b)) = −Ξ_s f`, using `s(y−b) = s(y)` because `q·b = 0`. Likewise `i[s,f]_⋆ = Ξ_c f`. ✓
2. **The sign of `D_ε`.** I ran an independent plane-wave script (scratchpad `gk300.py`, `θ1 = 2.3`, `θ2 = −0.7`, random `a`, `k`) with the book's map (`δa = Θ∂λ ↦ δA = −dλ`, L6174) and `δa = i[X,λ]`. It gives `δA = +(dλ + ε a Ξ_s λ)` componentwise, ratio 1.000 in every component. So `D_ε = ∂ + ε a_S Ξ_s` is right, but the payload's "`δA = −D_ελ`" has the wrong overall sign (see M1).
3. **Pure gauge.**
   - `[Ξ_h, ∂] = −Ξ_{∂h}`, so `O∂ = D_ε O` requires `∂h = −a s`, which holds for `h = c_0 c`, `a = c_0 q`. ✓
   - Structurally, `X = UxU*` with `U = e^{iεc_0 s}` gives `x + εθ∂G = x + εθ(c_0 q cos)`. So the intertwiner is `Ad_U = e^{iε ad_g} = e^{εΞ_{c_0 c}}` (by A3), exactly the 209 (iii) unitary.
   - 211 (ii)'s `h` with `ζ_J = 2c_0 b_J` is `c_0 cos` exactly, because the ratio of averages is constant.
   - `κ` is bounded, so 212 (ii) applies without a cutoff. ✓
4. **Centre structure.**
   - A Weyl operator `W(f,g)` commutes with all `G` iff `f ⊥ range D`.
   - The centre within `V ⊕ V` is `f = 0`, `g ∈ V ∩ F^⊥ = cl P_V range D`.
   - At the constant block this gives `E(1_R∂ψ)`, which by integration by parts is the boundary flux minus the interior constraints. That is formal, since `E_n` is distributional (m1).
   - It matches B's "electric centre, generated by that charge" (L6178) and Def 6.2's "electric centre of the connection sector".
5. **Magnetic obstruction.**
   - The ball construction needs no geometric hypothesis: choose `y_0 ∈ R` with `b·y_0 > max_{R̄} b·y − |b|²/2`.
   - `N∂λ` lives outside `R`. The `S_{−b}` parts sit on `B+b`, which is disjoint from `B−b` when `diam B < 2|b|`.
   - The curl identity is re-derived by hand and matches A6.
   - The argument also holds for non-smooth `h` (distributional `∂h`): test with `χ` and `χ x_j`. It also covers component-mixing `Ξ̃` whose commutator with `1_R` is componentwise, since `N` only has to commute with `1_R`.
6. **Fourier obstruction.** The `k → k+q` sector needs `a_S sin(k·b) ∈ span(k_S, q_S)`. For magnetic `a_S` this fails whenever `det(a_S, k_S, q_S) ≠ 0`. ✓
7. **Convex leading-order statement.** I verified it via a zero-crossing argument:
   - If `v ∦ b`, then `v·n = 0` meets the open hemisphere `{b·n > 0}`, which forces the constant to be 0 and hence `v = 0`.
   - If `v = μb`, then `μ cos(q·z)` must be constant, so `μ = 0`, because `q_S ≠ 0` and strict convexity make `cos(q·z)` nonconstant.
   - A7c and A7d (`v = θ_1 a' e_1`) were checked by hand.
8. **Coulomb intertwiner.** `K∂λ = Ξ_r λ` and `K^T` maps into gradients. ✓ On compactly supported test functions both operators map into `L²(R³)`. The intertwiner is antisymmetric.
9. **Fixed-cut tilt (iv).** `O^T D_ε λ = ∂μ + εΞ_r μ + O(ε²)`. For `ψ` supported in `B`, with `B±b ⊂ R`, the vector `1_R Ξ_r ψ` has nonzero curl on `B−b`, so `S_ε ≠ S_0` at first order. ✓ The same argument applied to `λ` supported outside `R̄` shows that, for magnetic modes, no cut-compatible `α_ε` carries the fixed-cut algebra. That is a stronger statement than the payload makes; the payload's own claim is safe.
10. **Cross-references.** Checked against the current tree: fifth preceding paragraph = 209, third = 211, second = 212. The paragraph on locality of the coupling is L6165, and the Faddeev-Popov paragraph is L2350. Labels `sec:status-B` and `ass:emergent-op` resolve.

**Literature.** The payload cites nothing, so citecheck is not applicable. Proposal-side abstract readings (CHR, Donnelly, Frenkel-Hartnoll) are analogy only and were not independently verified here.

**Author flag.** I confirmed that the manuscript does not address double counting between a Gauss-law representation-dimension area term and B's heat-kernel coefficient. FFHS appears only in the Problem G edge-entropy passages (L9364ff), and L6180's "not added" concerns only the U(1) edge, Kabat and holonomy readings.

## Findings

**M1 (major). Location:** payload (i), sentence 2.
- **Finding:** "acts on A along Π as `δA = −D_ελ`" with `δa^μ = i[X^μ,λ]` contradicts the book's conventions. With `[f,g]_⋆ = i{f,g}+…` (L850/891) and `δa = {x,λ} ↦ δA = −dλ` (L6174), `i[x,λ] = −{x,λ}` gives `δA = +D_ελ`. My independent script confirms this.
- **Reason:** the printed relation is false. No conclusion depends on it, since only the overall sign of `λ` is affected.
- **Required action:** drop the minus sign (snippet 1). This also matches the Faddeev-Popov convention `i[X,u]` at L2352.

**m1 (minor). Location:** (i), last sentence.
- **Finding:** equating `E(1_R∂ψ)` with the normal flux is a formal integration by parts, because `E_n` is distributional.
- **Required action:** insert "formally" (snippet 2).

**m2 (minor). Location:** (iii), Coulomb sentence.
- **Finding:** "exists for every mode … but … is not `T_w`" is false for pure-gauge modes, where `r = 0`, `K = 0` and the commutator is `T_w`.
- **Required action:** scope the clause to `q_S∧a_S ≠ 0` (snippet 3).

**m3 (minor). Location:** (iv).
- **Finding:** "the split acquires a third term" reads as asserting a nonzero term. Only finite models show it nonzero; the continuum value is uncomputed. The proposal's own guard asks for this not to be asserted.
- **Required action:** reword (snippet 4).

**m4 (minor, proposal only; no manuscript action).**
- The reproduction pack says "8 CTRL-FIRED"; the actual count is 7.
- "What transfers upstream" says that for pure gauge "the centre is no longer an input". This overstates the result: the choice of the gauge-invariant subalgebra, and the normalisation, remain inputs. Keep this out of the ledger.

## Scope of what is established
**Exact (first order, one mode, `b_2 = 0`, linearised momentum-linear Gauss generator):**
- the Moyal and shift identities;
- the invariant-subalgebra and centre structure for any closed `V`, with the constant-block electric centre (flux reading formal);
- pure-gauge covariance of 212's `α_ε` with its centre: the centre is carried along, not fixed, and the 212 (ii) split holds for the entropy with centre, under 212 (ii)'s differentiability;
- the magnetic no-go;
- the Coulomb intertwiner's existence;
- the fixed-cut tilt for `Ξ_h`.

**The no-go's exact class:** `q_S∧a_S ≠ 0`; linear generators on test functions whose commutator with `1_R(J)` is `T_w` on each component, with the same `w` on all three; any bounded open `R`; any `w`. The intertwiner sought is between the momentum-linear Gauss generators `∂` and `D_ε`, with the background-electric (field-linear) term excluded. Including that term would only add conditions.

**Conditional:** the strictly-convex, leading-order-in-`|b|` exclusion of electric-only modes.

**Numerical illustration only:** the third term in finite quasi-free models.

**Open:** `ω_ε`; the continuum third term; the normalisation of the classical term; the relation to B's edge sector; `b_2 ≠ 0`; several modes and higher orders; on-shell and constraint preservation for `F ≠ 0`; the dictionary.

**Classification:** PROGRAMME-CONDITIONAL. Problem A remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change is warranted.

**Relaxations that could still favour the IR / full-GR derivation, ranked:**
1. **Order of the third term.** Compute its order in `L_UV` from the tilt `1_R Ξ_r`, using the invariant algebra at the deformed cut directly, as (i) allows for any `V`. If it is below `L_UV²`, the split is usable at the area order for all modes without any intertwiner.
2. **Drop the componentwise cut derivative.** Use a gauge-dressed, component-mixing cut for the connection sector, built from `Ξ_h + N_0`, and test whether its `L_UV²` change equals that of `1_{R_ε}(J)`. This is likely a STRUCTURAL change to the connection-sector cut, which is a fundamentality-agent item.
3. **A centre-free (gauge-fixed) region algebra.** Test whether the choice dependence is boundary-local and leaves the 211 area change invariant.
4. **`q_S = 0` modes.** A small item.
5. **The background-electric constraint term and Lorentzian on-shell modes.** Probably the same obstruction.
6. **An SU(N) matrix-level Gauss law.** This is gated on the author's double-counting decision.

The hypothesis a within-core route would relax is the componentwise `T_w` cut derivative (avenue 2), or the requirement that `α_ε` transport the constraint at all (avenue 1).

## Recommended disposition
Revise with the four verbatim fixes below, regenerate the payload (INS, POST, cert), and resubmit as r2. A narrow re-review is enough. Not a breakthrough.

## Corrected snippet
No new physics or assumptions.

1. (M1) Replace:
`acts on \(A\) along \(\Pi\) as \(\delta A=-D_\epsilon\lambda\), with`
with:
`acts on \(A\) along \(\Pi\) as \(\delta A=D_\epsilon\lambda\), with`

2. (m1) Replace:
`which are, modulo the generators with \(\psi\) vanishing on \(\partial R\), the normal electric flux through \(\partial R\)`
with:
`which are formally, modulo the generators with \(\psi\) vanishing on \(\partial R\), the normal electric flux through \(\partial R\)`

3. (m2) Replace:
`but by the argument above its commutator with \(1_R(J)\) is not \(T_w\) on each component.`
with:
`but for \(q_S\wedge a_S\neq0\), by the argument above, its commutator with \(1_R(J)\) is not \(T_w\) on each component.`

4. (m3) Replace:
`and the split acquires a third term, the change of the constraint with the state and the cut held fixed.`
with:
`and the decomposition of that split needs a third term, the change of the constraint with the state and the cut held fixed.`

**After r2 is accepted (integrator instructions):**
- Re-verify PRE against the then-current tree.
- Insert the regenerated CRLF payload immediately before the unique full anchor `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:`, using the canonical splice.
- Check the new POST hash and length against the r2 pack.
- Run `scripts/build_check.py`.
- Edit no other passage.

**Suggested ledger wording:** "214 (300-a-centre-gauss-law-alpha): Problem A route (b), first order, one mode, b_2=0, linearised Gauss generator. Centre of the invariant subalgebra = momenta in cl P_V range D_eps (constant block: electric centre, flux reading formal); alpha_eps of 212 carries the invariant subalgebra and centre for pure-gauge modes (centre moved, not fixed; split holds); bounded no-go for magnetic modes (no generator with componentwise T_w cut derivative intertwines; Coulomb intertwiner exists, not cut-compatible); fixed-cut tilt, third term computed only in finite models. A unchanged: OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL."

Relevant files:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\300-a-centre-gauss-law-alpha\proposal-r1.md
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\300-a-centre-gauss-law-alpha\payload_src_appH_r1.tex
- C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk300.py (sign check)
