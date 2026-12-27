VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/2

## Verdict
The central algebra is correct and reproduces. But the payload gives a wrong reason for its consistency with item 214 (iii), and in two places it states a leading-order-in-`|b|` result, or one that is conditional on B's inputs, as exact. Four verbatim text fixes are needed; no new physics.

## Source reading
- **Mode:** digest plus targeted reads. This is not a full scan: none is due (next 3(a) at 217), and the payload changes no definition, assumption, scope or status passage.
- **Tree:** the tree is dirty from the uncommitted integrations 209-214, as expected. I re-hashed appH PRE: `a217fd3e3768aa8c92cfea892fd32d8f7759d426` / 1716987, which matches the pin.
- **Read in full:**
  - appH L2655-3054: items 209-214, A's Missing step and B's ledger label;
  - appH L6222-6261: B's locality / Gauss-charge / edge-sector paragraph and the edge-integral paragraph;
  - A's ledger label at L13-21;
  - the appH L214 convention `[x_k,g]_⋆ = i{x_k,g}`;
  - ledger entries 209-214;
  - review 300-r2 (Scope).
- No unreadable files.

## Claim under review
- **Claim.** For one mode with `b_2=0`, at first order:
  - `D_ε=(1+ε𝒴)∂` exactly;
  - `𝒴_0=2s a_S b^T` relates item 214's variable to B's variable formed with the bivector of X;
  - in `Ã` the Gauss law is flat to `O(ε|b|³)`, so with the deformed cut the change is state + cut, with no third term;
  - in `A` the third term is state change minus a Gram Jacobian, with frozen-plane density `2αεs(a_S·b−3(a_S·n)(b·n))`, where `α` is lattice data;
  - B's edge rule applies at `∂R_ε`.
- **Original target.** Problem A, route (b), first sub-problem (the centre on nonconstant backgrounds). Ledger, verbatim: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." No label change is proposed and none is warranted.

## Checks performed
**Claim 1 (re-derived).**
- `q·b=0` gives `s(y+tb)=s(y)`, so `Ξ_sλ = s(λ(y+b)−λ(y−b)) = s ∫_{-1}^{1} b·∂λ(y+tb) dt`.
- `𝒜_b = 2 sinh(b·∂)/(b·∂) = 2 + (b·∂)²/3 + (b·∂)⁴/60 + …`.
- The factorisation is exact at first order in ε, to all orders in `|b|`.

**Claim 3 (re-derived), with the sign against 214's `δA=+D_ελ`.**
- With `[x,g]_⋆ = i{x,g}` (appH L214), `i[X^μ,λ]_⋆ = −{X^μ,λ} = −(∂X)θ_0∂λ` at Poisson order.
- 214's `A = a^μ(ω_0)_{μν} = −ω_0 a` gives `δA = ω_0(∂X)θ_0∂λ`.
- `∂X = 1 − εsζq^T` (X = y + εθ_0A, L2704). Using `q^Tθ_0 = −2b^T`, `ω_0(∂X)θ_0 = 1 + 2εs a b^T`.
- Restricted to Π (with `b_2=0`), `a_S Ξ_s ≈ 2s a_S(b·∂)` reproduces 214's `D_ε`, including the factor 2.
- With `Θ_X = (∂X)θ_0(∂X)^T`, `(∂X)^T ω_X = ω_0(∂X)^{-1}`, so `Ã = (1+ε𝒴_0)^{-1}A`. Then `δÃ = ∂λ` exactly at Poisson order.
- This is B's `A_ν = a^μω_{μν}` (L6231, "for every Poisson bivector"), pulled back to y.
- No error in 214: 214 explicitly chose the constant map, which is not a PRIOR-CLAIM-ERROR.
- Restriction to Π: `M_{S2}=0`. The momentum map's `(S,2)` entry multiplies `E_2`, which vanishes at the constant block, so the 3-component symplectic restriction holds.

**Claim 4.** `(1−ε𝒴_0)(1+ε𝒴) = 1 + ε(𝒴−𝒴_0) + O(ε²)`, which is `O(ε|b|³)` on smooth functions. This is correct as stated, but only on smooth functions (see F1).

**Claim 2 / cut.**
- `𝒴_0` is a multiplication, so it commutes with `1_R(J)`.
- `(1−ε𝒴_0)O_εV_0 = O_ε(1−ε𝒴_0)V_0 + O(ε²) ⊂ O_εV_0 + O(ε²)`. Verified.

**Claim 5 (re-derived).**
- `inv(V_0,(1+ε𝒴_0)∂) = β_ε(inv(V_0,∂))`.
- The centre test space is `(1+ε𝒴_0)·(flat centre)`, so the Jacobian is `−½ ln det Gram`. Sign confirmed.
- Symmetry reduction: `L(1)=0` (same range); antisymmetric gives 0 (O(3)-invariant componentwise vacuum, orthogonal reference). These give `L = α(trY−3n·Yn)`.
- The mode substitution gives `2αεs(a_S·b−3(a_S·n)(b·n))`. Verified.

**Scripts.**
- `verify_301.py` default and `--offdef`: ALL PASS. Both outputs are byte-identical to the packaged `.out` files.
- Teeth checked: Y=1 against nn; variant-2 antisymmetric; L3 fails without the Jacobian and with a non-symplectic dressing; S7 one-sided segment.

**My own off-default run** (`C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk301.py`):
- k-grid [0.01, 80] with 44 points: `α = 0.00731` / `0.00840`, with the classical part dominant and the conditional part `+0.00111` / `−0.00213`.
- L3 with `Y=[[1.1,−0.6],[0.35,0.2]]`, k=1.3, N=36 and 72: matches to 1e-7, and the Jacobian is 14.22 → 27.98 (volume-extensive).
- Variant-2 symmetry: `L(tt)+L(nn) = −2.5e-9` and `L(1) ≈ 1e-9`.

**Payload mechanics.**
- `payload_kit.py selftest`: SELFTEST PASS (23 controls).
- `make_payload_r1.py`: output identical to `make_payload_r1.out`.
- Independent splice: the full anchor occurs once. INS `74ea100e0f175a5b2b443ff3afd7ce7de0af653a` / 5889 (CRLF, ASCII, ends CRLF). POST `0e12e1b9f1a81433ce196c974f76f3804b238404` / 1722876, and the blank-line join is preserved. All match.
- Cert re-run: CERT PASS, 0 undefined, 0 Overfull, 686 pages.

**Labels.** `sec:status-B`, `ass:emergent-op` and `\LUV` exist. No citations.

**Emergence.** Unaffected.

**Double-counting.** The payload does not decide the author-flagged question. It records only that the L² reference is variable-dependent, and leaves the reference unfixed. Keep the md headline "not an additional area term" out of the ledger.

## Findings
**F1 — major — payload (ii), last two sentences; closer "exact identities in (i) and (ii)".**
- **Finding.** "This does not contradict item (iii) there, which concerns operators acting in the same way on each component" misstates item 214 (iii).
- **Reason.**
  - 214 (iii)'s class is operators whose commutator with `1_R(J)` is `T_w` on each component. Review 300-r2 records it the same way. Component mixing is allowed in that class.
  - `𝒴_0` commutes with `1_R(J)` (commutator `T_0`), so it is inside the class, and 214 (iii) applies to it exactly. The task brief's premise that `𝒴_0` lies outside the class is incorrect.
  - The real reason there is no contradiction is the order in `|b|`. Take 214's test function: `λ` supported in a ball B of diameter below `2|b|`, and evaluate on B−b. There `∂λ=0`, so `𝒴_0∂λ=0`, but `𝒴∂λ = s a_S λ(y+b) ≠ 0`.
  - Hence `δÃ−∂λ = ε(𝒴−𝒴_0)∂λ` is O(ε) there, not `O(ε|b|³)`. 214's curl argument goes through unchanged in `Ã`. The same applies to 214 (iv)'s exact tilt: in `Ã` at the deformed cut it is carried by `𝒴−𝒴_0`.
  - So "the centre is that of the flat Gauss law" and "the tilt … is this relabelling" hold only at the order of `𝒴_0` (smooth test functions, leading `|b|`). The closer calls (ii) exact.
- **Not a PRIOR-CLAIM-ERROR.** 214 is correct, and the new result is consistent with it once correctly scoped.
- **Required action.** Snippets 1, 2 and 4 below.

**F2 — major (tiering) — payload (v), first sentence; closer "an exact statement … in (v)".**
- **Finding.** The payload says B's edge sector "enters with that boundary" without qualification.
- **Reason.** B's edge sector rests on stated inputs: the electric centre, the normalisation of the edge integral, and an edge operator with the principal symbol of the G-Laplacian (L6235, L6247). Applying it at `∂R_ε` is conditional on them, not exact.
- **Required action.** Snippets 3 and 4.

**F3 — minor — payload (iv), "So in A the third term is of order \LUV^2".**
- **Finding.** The sentence states the order without saying where it comes from.
- **Reason.** `\LUV` is the proper-time limit of eq:LUV-def. The nonzero coefficient is lattice data, and the proposal itself says it is not B's scheme. The order follows from dimensional analysis together with `α≠0` in these lattices.
- **Required action.** Snippet 5.

**F4 — minor — payload (iii), "with no third term".**
- **Finding.** The conclusion is stated without the scope of its premise.
- **Reason.** The conclusion inherits the "at the order of 𝒴_0" scope of the premise.
- **Required action.** Snippet 6.

## Scope of what is established
**Exact:**
- `D_ε=(1+ε𝒴)∂`, first order in ε, all orders in `|b|`;
- the factorisation into the `𝒴` part and the `−Ξ_h` cut part;
- `𝒴=𝒴_0+O(|b|³)` on smooth functions;
- `β_ε` is symplectic, commutes with every `1_R(J)`, and preserves the 212 cut to first order.

**At Poisson order (order of `𝒴_0`):**
- `Ã` is B's variable formed with `Θ_X` and pulled back;
- the flat Gauss law in `Ã`, the flat centre, and the relabelled normal `ñ`;
- state + cut with no third term, conditional on differentiability.

**Tier 3 (lattice):**
- `α ≈ 0.0073` / `0.0084` per spacing², with the volume-extensive cancellation;
- the symmetry form `α(trY−3n·Yn)` is exact in the frozen model.

**Conditional:** the edge sector at `∂R_ε`, under B's inputs.

**Open:**
- `ω_ε`;
- the reference of the classical term;
- `𝒴−𝒴_0` at the cutoff, which is where 214 (iii)'s exact obstruction lives;
- `b_2≠0`, several modes, higher orders;
- the background-electric term;
- `H_D` identification.

PROGRAMME-CONDITIONAL. Problem A stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL.

**Open avenues, ranked:**
1. `ω_ε` in `Ã` at Poisson order. This is the derivation-grade item; it is gated on the off-shell structure for `F≠0`.
2. The size of `[𝒴−𝒴_0, 1_R(J)]` in B's proper-time scheme for `|b|Λ≪1`. This decides whether the exact 214 (iii) obstruction survives at area order in `Ã`. Expected relative order `(|b|Λ)²`, not shown.
3. `b_2≠0` with the scout's cover-lift.
4. The classical-term reference from the matrix theory. This is gated on the author's double-counting flag.

Not a breakthrough.

## Recommended disposition
Revise: apply snippets 1-6, regenerate the payload, POST and cert, and re-run both verify modes. Revision is not expected to need new mathematics.

**Integrator instructions** (after an r2 ACCEPT):
- re-hash PRE (`a217fd3e…` / 1716987);
- canonical splice of the r2 CRLF payload before the unique full Missing-step anchor;
- verify the r2 POST;
- run `build_check.py`;
- edit nothing else.

**Ledger wording** (for r2):

> 215 - 301-a-third-term-order. Problem A (OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL; unchanged). Exact D_eps=(1+eps Y)d (b_2=0); at Poisson order the 214 tilt is the change from omega_0 to B's variable built with Theta_X (Y_0=2s a_S b^T, commutes with 1_R); in that variable the first-order change is state + cut at the order of Y_0; 214 (iii)'s exact obstruction persists there through Y-Y_0 at scale |b|. In 214's variable the third term = dressed-state change minus Gram Jacobian (exact identity at order Y_0), area density alpha eps (trY-3 nYn), alpha~0.0073/0.0084 per spacing^2 (tier-3 lattice). Edge sector at dR_eps conditional on B's inputs. Double-counting flag not decided. PROGRAMME-CONDITIONAL; no label change.

## Corrected snippet
No extra assumptions are needed.

**1.** Replace:
```
In \(\tilde A\) the invariant subalgebra and its centre at a cut are therefore those of the flat Gauss law, and at \(1_R(J)\) the centre is generated by the normal flux of \(\tilde E\), which in \(E\) is the flux along \(\tilde n=n+2\epsilon s\,(b\cdot n)\,a_S\); the tilt of the centre at the fixed cut in item~(iv) of the preceding paragraph is this relabelling.
This does not contradict item~(iii) there, which concerns operators acting in the same way on each component.
```
with:
```
At the order of \(\mathcal Y_0\), in \(\tilde A\) the invariant subalgebra and its centre at a cut are therefore those of the flat Gauss law, and at \(1_R(J)\) the centre is generated by the normal flux of \(\tilde E\), which in \(E\) is the flux along \(\tilde n=n+2\epsilon s\,(b\cdot n)\,a_S\); at that order the tilt of the centre at the fixed cut in item~(iv) of the preceding paragraph is this relabelling.
Since \(\mathcal Y_0\) commutes with \(1_R(J)\), it lies in the class of item~(iii) there, and that obstruction, which uses \(\lambda\) supported on a scale below \(2\lvert b\rvert\), holds also in \(\tilde A\): for such \(\lambda\), \(\delta\tilde A-\partial\lambda=\epsilon(\mathcal Y-\mathcal Y_0)\partial\lambda\) is not of order \(\epsilon\lvert b\rvert^3\), and the tilt at that scale is carried by \(\mathcal Y-\mathcal Y_0\).
```

**2 and 4.** Replace:
```
These are exact identities in (i) and (ii), an exact reduction in (iii), a symmetry statement with lattice computations in (iv), and an exact statement with a symbolic expansion in (v).
```
with:
```
These are exact identities in (i), identities and a reduction at the order of \(\mathcal Y_0\) in (ii) and (iii), a symmetry statement with lattice computations in (iv), and in (v) a statement under the inputs of the paragraph on locality of the coupling on the replica cover, with a symbolic expansion.
```

**3.** Replace:
```
is the flux through the boundary of the deformed cut, so the edge sector recorded there enters with that boundary,
```
with:
```
is the flux through the boundary of the deformed cut, so, under the inputs recorded there, the edge sector enters with that boundary,
```

**5.** Replace:
```
So in \(A\) the third term is of order \(\LUV^2\), while in \(\tilde A\) it vanishes;
```
with:
```
So in \(A\) the third term is an area term, of order \(\LUV^2\) by dimension and nonzero in these lattice computations, while in \(\tilde A\) it vanishes at the order of \(\mathcal Y_0\);
```

**6.** Replace:
```
for magnetic modes as well, with no third term.
```
with:
```
for magnetic modes as well, with no third term at that order.
```

The new text must pass the cert again with 0 Overfull boxes above 2pt; snippet 1 adds inline math. Files: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\301-a-third-term-order\proposal-r1.md` and `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\301-a-third-term-order\payload_src_appH_r1.tex`.
