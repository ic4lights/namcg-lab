VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/1

## Verdict
The central derivation is correct and I reproduced it independently: the midpoint identities, the per-line lemma with no inverse power of f₀, and the uniform O(|b|²) pairing through 𝒯. Two statements need fixing before acceptance. The stated hypothesis of (iii), "𝒯 has measure zero", is not what the proof uses. And one "exact" sentence in (ii) puts the singularity of κ at the tangency point, when it actually sits at a distance of order |b|² from it.

## Source reading
Digest plus targeted reads; this was not a full scan. The 3(a) scan was done at 212, the next is due at 217, and the payload changes no definition, assumption, scope or status. I re-hashed appH on the working tree: 29d16eeef5a06d545306fbe46fc1fc2608a08d5a / 1699077, which matches the pin.

Read in full:
- appH L2655–2939: items 209, 210, 211, 212, A's Missing step, and the start of B;
- appH L12–24: the Problem A ledger label;
- ch17 L684–729.

Other reads:
- grepped `chapters/` for other statements of the identification with 1_{R_ε}(J), or of the tangency, outside appH items 209–212. There are none.
- `reports/ledger.md` entries 209–212.

## Claim under review
**Claim.** The tangency set 𝒯 = {b_J·n = 0} does not affect the 209 (iv) pairing at relative order |b|², uniformly, so the support condition can be dropped. The paragraph adds:
- the size of κ near 𝒯;
- that the 212 cutoff is necessary;
- that 209 (vi)'s H_T reduces to slow variation up to 𝒯;
- conditional, and partly estimated, replica-data consequences.

**Original target.** Problem A, route (b), sub-problem 1, at first order. Ledger label, verbatim: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." There is no discrepancy with ch17 `sec:ch17-done` item 1.

## Checks performed
**(1) Midpoint identities and κ formula.** Re-derived by hand:
- ⟨f⟩_y = ∫_{-1/2}^{1/2} f(z_J + v b_J) dv;
- b·∂W = u₊ − u₋;
- the crossing condition (u₊−½)(u₋−½) < 0 is equivalent to |U−½| < |b·∂W|/2;
- on crossing pairs, 1_R(y) − 1_R(y+b) = −sgn(b·∂W), so κ = ½ cos(q·z) ζ·∂W/|b·∂W|.

All correct.

**Per-line lemma.** Re-derived independently with my own sympy code: exact series for the endpoints, and 1/f integrated term by term. The inverse powers of f₀ cancel. The result is 2εG₀ + (2ε³/3)(f₀²G₂ + 2f₀f₁G₁ + 2f₀f₂G₀ + f₁²G₀), with difference 0 from the proposal's formula. The single-interval property holds for every f₀ once ε|f₁| < 1.

**Sign and measure.** ∂ω = −|∂ω|n gives a per-line value of −cos(ζ·n)φ̄ψ/|ν·n|. Since d³x_⊥ = |ν·n| dσ, the lines sum to −∫cos(ζ·n)φ̄ψ dσ. Correct.

**My own resolution-controlled pairing run.** κ was taken from the 209 (ii) endpoint definition, not the proposal's midpoint form. Each vertical line was integrated exactly between the analytic crossing radii.
- Setup: ellipse with a = 1.3, c = 0.8; ζ = (0.6, 0.9); |q| = 1.7; φ and ψ different, centred on 𝒯.
- E/b² = 0.18488, 0.18592, 0.18619, 0.18625, with slopes 1.992, 1.998, 1.999.
- Anisotropic tanh profile: slopes 1.992–1.999.
- Off-centre run (x₀ = 0.25): slopes 1.992–1.999.
- Difference between the two profiles: slope 1.98–2.00, so ω enters at order |b|², and that order is attained.

**(3) Size of κ near 𝒯.**
- L^p for p < 2, not L², unbounded: re-derived (κ ~ 1/(|b|f₀) on an interval of length ~|b|f₀).
- Ellipsoid window: re-derived exactly. Q(z ± b/2) = 1 ± zᵀAb + Q(b)/4. The pair with τ = ½ needs |zᵀAb| > Q(b)/4, which is a distance of |b|/4 along b. The full τ range needs a chord of length ≥ |b|, which is |b|/2.

**(4) Bounded Ξ and cutoff removal.**
- ‖[Ξ, P]‖ ≤ 2‖Ξ‖, while T_κ is unbounded (209 (ii)), so no bounded Ξ realises T_κ.
- The cutoff bound follows from a per-line ∫|κ| ≤ C|ζ|.

**(6) Odd weight.** Re-derived |b·n(z)|/|b·n(z′)| = 1 − (1−2τ) b_∥·∂(b·n)/(2|b·n|) from the tangential motion. The normal-motion term carries b_∥·(1 − nnᵀ)∂ln|∂ω| times v_n/(b·n), and this ratio is bounded.
- Entropy: X·M1[K] = b_∥·∂(b·n) Φ/(6π|b|⁴), which is bounded. This uses 211's moment, stated there "for every direction of b transverse", so the step is legitimately conditional, not an estimate.
- n-scaling: ∫_{|b|} s^{2/n−2} ds gives (|b|Λ)^{4/n−1}(Λρ)^{1−2/n}. I re-derived this.

**Reproduction pack.** Default and `--offdef` outputs are byte-identical to the shipped `.out` files, each ending "SUMMARY: 0 FAIL". The teeth fire: C1 0.761, C2 0.079, C3 O(1).

**Payload mechanics.**
- `payload_kit selftest`: PASS (23 controls).
- `make_payload_r1.py`: output identical; all CTRL-FIRED.
- Independent POST with the full anchor (1 occurrence, 9 for the short form): c7104d63ed27fed4b9342241f6d37f0b49f23bc6 / 1708323, equal to the spliced file. CRLF only, ASCII.
- Cert re-run: rc [0,0,0,0], 0 undefined references, 0 Overfull, 682 pp, probe 1, CERT PASS.

**Cross-references.** The paragraph-order references (fourth preceding = 209, third = 210, second = 211, preceding = 212) all resolve correctly. The only `\ref` is `ass:emergent-op`.

**Visual-swarm credit.** It appears in the proposal only. Grepping the payload for visual, swarm, board, lead and figure returns nothing.

## Findings
**F1 — Major. Location: payload (iii), first sentence.**
- **Finding.** "If 𝒯 has measure zero in ∂R" is not the hypothesis the proof uses. On a transverse line, f₀ = 0 exactly when u₊ = u₋ = ½, that is, when the line passes through the midpoint of a chord of ∂R parallel to b_J with length |b_J|. On such a line no pair crosses, but the lemma's leading term 2εG₀ does not vanish as f₀ → 0. The per-line result is therefore discontinuous there, and the uniform O(|b|²) bound needs these lines to form a null set.
- **Reason.** "𝒯 null" does not imply this for arbitrary smooth ∂R: a smooth g can satisfy g(x) = g(x−h) on a positive-measure set while g′ ≠ 0 almost everywhere. A nonvanishing normal curvature along b_J on 𝒯 does imply it: g_tt ≠ 0 makes the chord midpoints a graph of codimension 2. The stadium example is the case where this set has positive measure.
- **Required action.** Restate the hypothesis as below and re-run the generator and cert. The closer already excludes degenerate tangencies, so it stays consistent.

**F2 — Minor, but in an "exact" statement. Location: payload (ii), second sentence.**
- **Finding.** "for every b the function κ is unbounded on each neighbourhood of the point" is false at fixed b. The singular set is the f₀ = 0 chord midpoints, which lie a distance of order |b|²/ρ from 𝒯; for the ellipse, the depth is c|b|²/8a². No pair crosses within that distance of the tangency point.
- **Required action.** Use the snippet below.

**F3 — Minor, optional. Location: payload (iii), quadrature sentence.**
- "the difference between two profiles scale as |b|^{1.96} to |b|^{2.01}": the cubic-twin difference scales as |b|^{3.94}. Suggested change: "the difference between two of them".

**Tiering checks.**
- **(5)** Correctly conditional.
- **(6), entropy.** Correctly conditional: on 210 (i), the frozen half-space, and 211's oblique-valid moment.
- **(7)** Correctly labelled an estimate. It contradicts no merged statement: 210 (iv) and 211 are explicitly scoped "away from the points where b is tangent", and their closers list tangency as untreated. 209 (vi) takes inertness as an input. 211's Rényi ω-rates for n = 2, 3, 4 are not contradicted, because (6) finds the ω-dependent density integrable for all n. So this is not PRIOR-CLAIM-ERROR and not M3.
- **(7), n = 4.** The displayed relative order (Λρ)^{1/2} is in fact large, not merely non-vanishing. The formula is printed, so this is not an overclaim.

## Scope of what is established
**DERIVED within the class** (constant block, one mode, first order, b_J ≠ 0):
- the midpoint form of κ;
- the per-line lemma;
- the uniform 209 (iv) pairing without the support condition, under the corrected chord-null hypothesis (for example, nondegenerate tangency);
- the necessity of a condition (stadium);
- the L^p properties of κ;
- that no bounded Ξ realises T_κ, and the cutoff-removal bound.

**PROGRAMME-CONDITIONAL:**
- 209 (vi)'s H_T, given slow variation up to 𝒯;
- the window contribution at relative order |b|Λ, for a Λ³-bounded kernel;
- the entropy tangency contribution at relative order (|b|Λ)², through R alone.

**Estimate:** the n = 2 logarithm, and the n = 3, 4 power growth. If the oblique-moment transfer holds, these obstruct only the identification with 1_{R_ε}(J), not ω-independence.

Problem A remains OPEN.

**Ranked avenues:**
1. Compute the oblique-b moment of K_n in the frozen cone for n = 2, 3, 4. This decides (7) either way.
2. Compute the window kernel in an osculating-paraboloid frozen model, to sharpen the entropy window bound.
3. Route target O1-a through ω-independence alone; the R-only terms do not obstruct it.
4. Treat degenerate tangencies: the chord-null condition, and the L^p and window claims.

## Recommended disposition
Revise, as round 2:
- apply R1 and R2, and optionally F3;
- regenerate the payload and record the new INS and POST;
- re-run the cert.

No new mathematics is needed.

## Corrected snippet
No extra assumptions; the curvature clause is a sufficient condition I verified above.

**R2.**

Replace:
```
\(f_0\) is proportional to the distance of the line from \(\mathcal T\), and by (i)
```
with:
```
\(f_0\) vanishes on the lines through the midpoints of the chords of \(\partial R\) parallel to \(b_J\) of length \(\lvert b_J\rvert\), which lie within a distance of order \(\lvert b\rvert^2\) of the point, and is proportional to the distance of the line from them, and by (i)
```

Replace:
```
So for every \(b\) the function \(\kappa\) is unbounded on each neighbourhood of the point, integrable there to every power below \(2\), and not square integrable.
```
with:
```
So for every \(b\) the function \(\kappa\) is unbounded near those midpoints, integrable there to every power below \(2\), and not square integrable.
```

**R1.**

Replace:
```
(iii) \emph{The pairing without the support condition.} If \(\mathcal T\) has measure zero in \(\partial R\), then by (i), for all smooth \(\phi\), \(\psi\) with compact supports,
```
with:
```
(iii) \emph{The pairing without the support condition.} On a line of (i), \(f_0=0\) exactly when the line passes through the midpoint of a chord of \(\partial R\) parallel to \(b_J\) of length \(\lvert b_J\rvert\), and then no pair on it crosses \(\partial R\) there.
If these lines form a set of measure zero, as when the normal curvature of \(\partial R\) along \(b_J\) does not vanish on \(\mathcal T\), then by (i), for all smooth \(\phi\), \(\psi\) with compact supports,
```

**F3 (optional).** Replace `and the difference between two profiles scale` with `and the difference between two of them scale`.

**Draft ledger wording, for use after acceptance in round 2.** "appH: one conditional paragraph before A's Missing step. Tangency set 𝒯 in the first-order change of P_ω: exact midpoint form of κ; transverse-line lemma 2εG₀ + O(ε³), uniform as f₀ → 0; 209 (iv) pairing O(|b|²) without the support condition, provided the f₀ = 0 chord-midpoint lines are null (for example, nondegenerate tangency), with a stadium counterexample; κ ∉ L², and no bounded Ξ realises T_κ; 209 (vi) H_T reduced to slow variation up to 𝒯; conditional window bound |b|Λ, entropy (|b|Λ)² R-only; n = 2, 3, 4 near-𝒯 growth as an estimate under the oblique-moment transfer. Problem A OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL; unchanged."

Files:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\299-a-tangency-HT\proposal-r1.md
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\299-a-tangency-HT\payload_src_appH_r1.tex
- C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk299\sym.py
- C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk299\pair.py
