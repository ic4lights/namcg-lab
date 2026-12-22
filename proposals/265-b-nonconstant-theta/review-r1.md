VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M2 | FLAGS: none | PROGRESS: first | OPEN: 0/2

## Verdict
The core result holds up under an independent re-derivation: the off-shell covariant Ricci identity, its reduction to (I2), the Einstein form, the (4π/15)ℓ⁴ small-ball coefficient and the off-block nonvanishing. Two parts of the payload say more than the package shows. The tree-level equation is called "the" Einstein equation with an independent source, and the obstruction is stated for actual solutions although it was tested only on two-jets.

## Source reading
- **Method.** Digest plus targeted reads, plus the 3(b) route for the milestone. This is not a literal full scan.
- **Digest.** `make_digest.py --check` printed DIGEST CURRENT. I re-hashed the live files: appH is 54c307be…cd1dcb3a and bib is 750790b3… (both equal to PRE).
- **Read in full.**
  - appH L2199-2270: the B ledger label, the Missing step and the exact criterion.
  - appH L2372-3560: items 252-264, including the A(w) identity, the exact twist, (I2) and the small balls, item 257's local expansion, and items 258-264.
  - appH L4190-4235: the Moser paragraph, with the tree-level equation 𝔍 = 0.
  - appH L7060-7075: the torsion invariant, inside `sec:status-F` (L6262-7558).
  - ch17 L650-712.
  - Ledger ## 256 and ## 264, plus the milestone lines of 252-264.
  - The item-256 SME consult on Steinacker.
- **3(b) route.**
  - The certified 4-pass scan of sha1 fc20cb3a (scratch/gk252/scan-attestation-1..4-of-4.md). I checked that fc20cb3a is the CRLF form of `HEAD:chapters/appH-microscopic-proofs.tex`.
  - My own delta attestation of `git diff -U0 -- chapters bib`. Every changed line was read in full: appH hunks L2255-2257, L2372-3560 (1189 lines), L4278 and L4494, and the bib's +62 lines (Rivelles2003, KarczmarekSabellaGarnier2014, MazzeoVertman2012, CasiniMazzitelliTeste2015, Mollabashi2021).
  - The delta contains no statement that the payload makes false.
- **3(c).** Not triggered. The change is a pure insertion and no definition, assumption, scope or status passage is edited. I checked this myself.
- No file was unreadable.

## Claim under review
- **Claim.**
  - C1: in the Poisson limit with η = δ, for every closed nondegenerate ω, Ric(G) = sym[−∇∇ln ρ + 𝔗 + T𝔍 − ω∂(ω𝔍)], off shell. It reduces to (I2) at the constant block.
  - C3: where 𝔍 = 0, Ein = 𝔖, and 𝔖 is conserved.
  - C4-C5: on fixed-volume geodesic balls in hypersurfaces with K̄(p) = 0, δA|_V = (4π/15)ℓ⁴ δEin(n,n)(p). On δρ = 0 and the linearised shell this is δ𝔖(n,n)(p). It is zero at the constant block and nonzero off it.
  - C6-C7 (conditional): the ΛUV² term is not stationary about nonconstant backgrounds.
- **Original target (L2225-2234).** Derive δS_D = 0 from the microscopic dynamics on the allowed fixed-volume variations, with the area term related to the emergent metric. Ch17 L704-707 makes B a lemma only without ass:EE or ass:dictionary and with the non-conformal tensor block.
- **Problem B (L2203-2205, verbatim):** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL." No label change is proposed. The appH ledger and ch17 agree.

## Checks performed
1. **C1, my own implementation.** Script: scratchpad/gk265/gkid.py.
   - It builds exact Fraction jets of ω = ω₀ + dA, with A cubic and ω₀ a generic non-block antisymmetric matrix.
   - The Christoffel symbols and Ricci tensor come from G = ωᵀω through explicit G⁻¹ jet formulas.
   - The torsion is taken from its definition, ∂_μ ω_{νA} − ∂_ν ω_{μA}, not from closedness.
   - 𝔍 = ∂_μ G^{μν} + V_μ G^{μν}, with V = ½ tr(Θ∂ω).
   - Result: the residual is exactly 0 at 6 off-shell seeds, with |Ric| up to 1.7e6.
   - Both teeth (weight 1/3, and +ω∂𝔍) give 16 of 16 nonzero entries.
   - Using a generic ω₀ also tests the O(4) and scaling reduction.
2. **The proof argument.**
   - `prove_identity_field.py` works in `QQ.frac_field(θ1)` and tests exact zero, so the identity holds identically in θ1. No degree bound or θ1 sampling is involved, and the 80 + 40 + 780 evaluations are a genuine proof.
   - The weight count is right: Ric and every term on the right carry two derivatives, so Δ = L(j2) + Q(j1) with no cross term.
   - The degree-2 and degree-3 ϖ monomials span the closed first-derivative and second-derivative jets (by the Poincaré lemma on homogeneous forms).
   - Polarisation over a spanning set (not a basis) is valid.
   - I re-ran L (80 directions, 0 nonzero), teeth (2 | 2, sample −1/6), and Q with my own chunk bounds 0-9, 9-22 and 22-40: 324 + 325 + 171 = 820 evaluations, 0 nonzero.
   - `verify_identity_exact.py 10`: all 0.
3. **(I2) reduction.** At first order, 𝔗 and T𝔍 are second order, −∇∇ln ρ becomes ½∂∂τ, and −sym ω̄∂J reproduces L2717-2719 term by term.
4. **Einstein form.** The trace gives R = −□ln ρ + tr𝔗 + (𝔍-terms), so Ein = 𝔖 where 𝔍 = 0. Conservation of 𝔖 follows trivially from Bianchi, because 𝔖 equals Ein there (Steinacker makes the same remark).
   - `check_einstein_onshell.py` reproduced: 3.89e-11, teeth 0.114 and 0.491, min max|Ein| = 10.2.
5. **Small-ball coefficient.** I derived it analytically. Gray's expansions in 3D are V = (4/3)πℓ³(1 − Rℓ²/30) and A = 4πℓ²(1 − Rℓ²/18).
   - At fixed volume, A = A₀ − (2π/15)Rℓ⁴.
   - The Gauss equation gives R_Π = −2Ein(n,n) + K² − K·K, with no first-order extrinsic part when K̄(p) = 0.
   - So δA|_V = (4π/15)ℓ⁴ δEin(n,n).
   - ∫₀^ℓ 4πr² (ℓ² − r²)/(2ℓ) dr = 4πℓ⁴/15.
   - `check_ball_constants.py` reproduced.
6. **Off-block nonvanishing, my own float check.** Script: scratchpad/gk265/gkvar.py.
   - Complex-step linearisation about generic non-block ω₀.
   - Backgrounds have 𝔍 = ∂𝔍 = 0 at p. ∂𝔍 has rank 15 of 16 in the second derivatives, and the right-hand side lies in its range automatically, consistent with a Noether identity.
   - Directions are in the null space of the 35 constraints.
   - Results:
     - max|δEin| ranges from 22.7 to 3.6e4, and |δEin − δ𝔖| is at most 1.5e-9.
     - The constant-ω₀ controls (generic and block) give |δEin| at or below 4e-12.
   - `variation3.py` reproduced: 54 cases, min 0.148, Gauss relative error 1.2e-14, 18 controls at or below 3.5e-14.
   - `exact_example.py 5 0 1 3`: 0, 0, True.
7. **Steinacker attribution.** I read arXiv:2002.02742 in the body (pp. 25-26).
   - Eq. (5.67) is an off-shell contorsion identity.
   - Eqs. (5.69)-(5.70) give the on-shell Ricci tensor through torsion and ρ, using the equation of motion (5.47) with a mass term.
   - Eqs. (5.72)-(5.73) give Einstein equations with an effective energy-momentum tensor quadratic in the torsion, for the IKKT cosmological, hs-valued background. Steinacker's G is conformally rescaled from his γ.
   - The payload's "analogous … on the shell" is accurate. The citation is not used as the source of the identity.
   - `citecheck` on my copy of the spliced bib: `Steinacker2020torsion VERIFIED doi ok; arxiv ok`.
8. **Mechanics.**
   - `payload_kit.py selftest`: PASS (23 controls).
   - The generator reproduced every pin: INS ee503efa… / 8,442 B / 92 CRLF; POST e76438b8… / 1,519,791 B; BIB INS 7624cb67… / 413 B; BIB POST f41cd0c0… / 44,866 B.
   - My independent Python recompute, `pre[:i] + payload + pre[i:]`, matches. The anchor occurs exactly once, at L3561.
   - The payload is ASCII, with no bare LF or CR, no trailing whitespace, and ends with `L.\r\n\r\n`.
   - The proposal's LaTeX block equals the payload apart from the final blank line, and the bib block equals the entry.
   - My own cert, run outside the repo: rc [0,0,0,0], 0 undefined or multiply-defined, 0 bibtex warnings, Overfull 0 (max 0.000pt), 623 pp, probes 1/1, diff-check control FIRED, CERT PASS.
   - The superseded `jetlib.py` and `onshell_jets.py` are imported by no pack script.

## Findings

**F1 — Severity major.**
- **Location:** payload, \emph{Small balls} ("does not vanish in general", "which the linearised tree-level equation does not imply") and \emph{Entropy} ("About a nonconstant solution … therefore not stationary").
- **Finding:** Nonvanishing is shown only on two-jets at p (background with 𝔍 = ∂𝔍 = 0 at p; directions with δ𝔍 = ∂δ𝔍 = 0 at p). The payload concludes it for solutions near p and for the field statement over all points.
- **Reason:** That every admissible two-jet extends to a solution of 𝔍 = 0, and of its linearisation, near p is plausible but not argued. My rank-15 observation is consistent with a Noether identity; it is not a proof. The M2 headline rests on this step.
- **Required action, one of:**
  - (a) supply the extension argument (formal integrability with the Noether identity, plus Cauchy–Kovalevskaya in a gauge); or
  - (b) qualify the text as in the snippet below.

**F2 — Severity major.**
- **Location:** payload, \emph{Einstein form}: "The tree-level equation of the Yang--Mills term is therefore the Einstein equation of \(G\) with the source \(\mathfrak S\)". The same claim appears in proposal C3 and the "Net" paragraph ("derived to be the Einstein equation").
- **Finding:** 𝔖 is a function of the same ω that defines G, and Ein = 𝔖 is implied by 𝔍 = 0, not shown to be equivalent to it. "Is the Einstein equation … with the source" reads as an independent matter source and as an equivalence.
- **Required action:** state the implication and the non-independence (snippet below).

**F3 — Severity minor.**
- **Location:** payload, "both sides are affine in the second derivatives of \(\omega\) and quadratic in its first derivatives".
- **Finding:** As worded, this allows coefficients of the second derivatives that depend on the first derivatives. A cross term of that kind would escape the L-check, which is run at j1 = 0. The proof is sound only because there is no cross term, which follows from the two-derivative weight count, and that reason is not stated. "780 sums of two of them" is also ambiguous.
- **Required action:** snippet below.

**F4 — Severity minor.**
- **Location:** payload, \emph{Entropy}, "With the local expansion … for this background".
- **Finding:** Item 257's readings are constructed for the chart slice x² = 0. Here Π is any hypersurface with K̄(p) = 0, for example a geodesic one, so the premise is also extended to curved Π. The same issue arose as review-256 F2.
- **Required action:** state the extension (snippet below).

**F5 — Severity minor.**
- **Location:** payload, "Its change has the form of a first-order energy density at \(p\)".
- **Finding:** No stress tensor or modular Hamiltonian is identified with 𝔖. The phrase imports an entanglement-equilibrium reading that the package explicitly disclaims.
- **Required action:** state the weight neutrally (snippet below).

**O1 — Severity optional.**
- The payload's "do not prove the local expansion about nonconstant backgrounds" is true. However, the paragraph on perturbed data (L3182-3188) already gives C₀, G₀ and C₁ for the scalar and ghost operators for G with constant ρ of any amplitude, with data smooth across Π.
- A clause pointing to it would be more accurate. It also marks the constant-ρ̄ subclass (V̄ = 0, with T̄ still nonzero) as the least conditional case of the entropy reading.

**O2 — Severity optional, proposal only.** `payload_src_r1.tex` is described as LF, but it is byte-identical to the CRLF payload.

**Other checks, no finding.**
- Items 254-257 are constant-block statements and stay true. Their scope sentences exclude nonconstant backgrounds and are not made stale.
- Spacetime stays emergent: G is built from ω.
- No Jacobson equilibrium premise is used.
- Labels and citations resolve. There is one scoped closing status sentence, no process language, and margins are clean.

## Scope of what is established
- **Established, derived within the class.** C1 is an exact off-shell identity in the Poisson limit with η = δ and four matrix coordinates. It is proved by computer algebra over Q(θ1) and independently re-implemented. C2 (the reduction to (I2)) and the Einstein form C3 follow.
- **Established (analytic plus numerical).** The small-ball formula δA|_V = (4π/15)ℓ⁴ δEin(n,n)(p) holds for geodesic balls in hypersurfaces with K̄(p) = 0. On the admissible two-jets it equals δ𝔖(n,n)(p): zero at the constant block, nonzero off it (54 + 4 independent cases).
- **Conditional (C6-C7).** The entropy reading depends on item 257's local expansion (extended to this background and Π), constant proper-time limits, ass:dictionary, ass:emergent-op and ass:lorentzian.
- **Classification.** PROGRAMME CONDITIONAL sub-lemma plus a bounded no-go. Problem B is still OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL.
- **No-go class (H1-H8).** H1 Poisson limit; H2 Euclidean section with η = δ; H3 Yang–Mills term only; H4 background solving the tree-level equation near p, with no source; H5 first order; H6 geodesic balls in hypersurfaces with K̄(p) = 0, to order ℓ⁴; H7 the entropy is the ΛUV² area term only; H8 δρ = 0 plus the linearised equation. Under F1 the no-go is subject to the two-jet extension.
- **What it rules out.** The area-term-only route, "ΛUV² area term plus tree-level equation implies fixed-volume stationarity" (items 256-257, follow-up lead (2) of review-256-r2), fails away from the constant block. This is M2 in the same sense as the precedent items 253 and 255.
- **Is this just the expected structure?** In part. A non-vacuum background needs a compensating term, as in any entanglement-equilibrium balance, and Steinacker 2020 already notes for his background that the tree-level geometry is not Ricci-flat. The genuinely new content is the exact identification of the defect as δ𝔖, built from torsion and dilaton, in the manuscript's own class.
- **Order counting.** The defect is c_A·(4π/15)ℓ⁴ δ𝔖, of order ΛUV²ℓ⁴. In item 257's one-loop replica entropy the only ΛUV² term is the area term; the other data enter at order ΛUV or lower. Any compensating term must therefore scale as ΛUV² and come from outside that class.

**Open relaxations, ranked:**
1. **One-loop source at order ΛUV²** (relaxes H4; avenue 3; F-coupled). The induced ρR and κ_X ρ²X terms enter the field equation at exactly the order of the defect. This is the most natural place for a compensator.
2. **State or first-law term** (relaxes H7; avenue 1). It must supply −c_A(4π/15)ℓ⁴ δ𝔖(n,n) at order ΛUV², which rules out O(1) matter-state contributions of the fluctuation vacuum.
3. **𝔖 as the stress of the Maxwell–axion fluctuation sector or of the tree density** (avenue 2). This would fix the form a compensator must take.
4. **The constant-ρ̄ subclass** (narrows H7's premise via L3182-3188). Here the defect comes only from T̄, and the scalar and ghost local expansion is already in the manuscript.
5. **δρ ≠ 0, the conformal or τ sector** (relaxes H8; touches C).
6. **Lorentzian section** (relaxes H2; E-gated for the reading only).
7. **Cubic term** (relaxes H3).
8. **Record only:** second order, chart balls, and the order-ΛUV kink term. These would repeat the obstruction.

## Recommended disposition
Revise. Apply F1-F5, which change wording only and need no new physics. Then regenerate INS and POST, recertify (cert plus margin), and resubmit as r2. If F1 is met by option (b), the M2 classification stands with the two-jet qualifier. If it is met by option (a), the argument must be supplied and checked. No label change. No integration until r2 is accepted.

## Corrected snippet
**F2.** Replace "The tree-level equation of the Yang--Mills term is therefore the Einstein equation of \(G\) with the source \(\mathfrak S\), built from \(\rho\) and the torsion." with:
```latex
Where the tree-level equation of the Yang--Mills term holds, the Einstein tensor of \(G\) is therefore
\(\mathfrak S\), built from \(\rho\) and the torsion; \(\mathfrak S\) is a function of the same \(\omega\) and not an
independent source, and the equation implies \(R_{\mu\nu}-\tfrac12G_{\mu\nu}R=\mathfrak S_{\mu\nu}\) without being
shown equivalent to it.
```
**F3.** Replace "At a point both sides are affine in the second derivatives of \(\omega\) and quadratic in its first derivatives, with coefficients rational in the value of \(\omega\)." with:
```latex
At a point every term carries two derivatives, so both sides are the sum of a linear form in the second
derivatives of \(\omega\) and a quadratic form in its first derivatives, with no mixed term and with coefficients
rational in the value of \(\omega\).
```
Also replace "on the 780 sums of two of them" with "on the 780 sums of two distinct first-derivative directions".

**F1, option (b).**
- After "…while it vanishes for the constant block." insert:
```latex
That every such two-jet of \(\bar\omega\) and of the direction is the two-jet at \(p\) of a solution near \(p\) of the
tree-level equation and of its linearisation is not shown here.
```
- Replace "which the linearised tree-level equation does not imply" with "which the conditions imposed at \(p\) by the linearised tree-level equation do not imply".
- Replace "About a nonconstant solution of the tree-level equation the \(\LUV^2\) term is therefore not stationary on the directions…" with "About a nonconstant solution of the tree-level equation the \(\LUV^2\) term is therefore not stationary on the directions…, whenever their two-jets at \(p\) are of the kind tested,".
- Add "the extension of two-jets at \(p\) to solutions near \(p\)," to the list in the scope sentence that begins "They do not prove…".

**F4.** Replace "With the local expansion of the paragraph on locality of the \(\LUV^2\) term for this background and constant proper-time limits" with:
```latex
With the local expansion of the paragraph on locality of the \(\LUV^2\) term, extended to this background and to
regions of the hypersurface \(\Pi\), and constant proper-time limits
```
In the scope sentence, replace "the local expansion and the proper-time limits stated" with "the local expansion, its extension to \(\Pi\) and the proper-time limits stated".

**F5.** Replace "Its change has the form of a first-order energy density at \(p\) weighted by \(\tfrac{4\pi}{15}\ell^4\), the integral of \((\ell^2-r^2)/(2\ell)\) over a flat ball of radius \(\ell\)." with:
```latex
The factor \(\tfrac{4\pi}{15}\ell^4\) is the integral of \((\ell^2-r^2)/(2\ell)\) over a flat ball of radius \(\ell\);
no stress tensor or modular Hamiltonian is identified with \(\mathfrak S\) here.
```
None of these corrections adds an assumption.

**For r2.**
- appH: insert the revised payload immediately before the unique anchor `\paragraph{The interface-deformed cone operator (model classification; not closure).}` (PRE L3561), CRLF, ending `\r\n\r\n`, against PRE 54c307bed6c549dda45b5718a149a777c1bd5cb4. Pin the new INS and POST.
- bib: append `Steinacker2020torsion` unchanged with `append_bib`: BIB INS 7624cb67… / 413 B, BIB POST f41cd0c0… / 44,866 B, provided the bib PRE is still 750790b3….
- Re-run the cert with both spliced files.

Relevant files:
- C:\Users\redgi\Projects\namcg-lab@gpu\proposals\265-b-nonconstant-theta\proposal-r1.md
- C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk265\gkid.py
- C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk265\gkvar.py
- C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk265\cert_out.txt
