VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/2

## Verdict
The core result holds. Conjugating by ρ^{-1/2} exactly removes the weight, and under the stated locality hypothesis H_loc and constant (or ρ-only) proper-time limits H_Λ, the scaling argument gives the flat-cone ℓ-independent coefficient × A_G(∂D). The Chapter-8 cutoff counterexample is also correct. Two required corrections remain, both one clause, no new physics: the j=0 step mis-states how the metric doubles across Π, and the new hypothesis must be tied to the locality assumption already in the appendix.

## Source reading
- **Coverage:** certified 4-pass scan of fc20cb3a plus a delta attestation (4 hunks read in full). This is not a literal full scan.
- **Attestations:** I read all four files in `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk252\scan-attestation-{1..4}-of-4.md`.
- **Base matches the scan:** HEAD's appH, normalised to CRLF, hashes to fc20cb3a9474…, 1,403,744 B. The other 29 .tex files total 420,040 B in both HEAD and the working tree.
- **Delta (`git diff -U0 -- chapters bib`):** exactly 4 hunks.
  - bib: Rivelles2003 appended (+12 lines).
  - appH L2255-2257: the item-252 qualifier.
  - appH L2372-2805: items 252-256, 434 lines.
  - appH L3523: the item-252 replacement of the old L3087.
  - Nothing else changed. I read every inserted or changed line in full.
- **Live appH:** sha1 9cc220aa… (= PRE), 1,441,707 B. The bib sha1 79a2d7dc… matches the brief.
- **Digest:** `make_digest --check` printed DIGEST CURRENT, which says nothing on this dirty tree, so I read the working-tree files directly.
- **Targeted reads:**
  - appH: L2196-2810 (Problem B entry and missing step), L2806-2940 (interface and Friedrichs paragraphs), L3190-3299, L3588-3702, L3736-3765, L3917-3933 (the existing locality assumption for jumping coefficients), L6115-6154, L96-100.
  - ch03 L105-125 (eq:LUV-def); ch08 L70-90 (eq:s-limits); ch17 L650-712.
  - MILESTONE.md; ledger ## 256; review-256-r2; the scout report T1/T4.
  - Solodukhin 2011 body text, extracted with pdftotext.
- **3(c):** not triggered, as the researcher said. The package adds one conditional paragraph and edits no definition, assumption, scope statement or status passage. 3(b) does not apply because no M-code is assigned.

## Claim under review
- **Claim.** Setting: Poisson limit, Euclidean section, Gaussian order, one loop, bosonic sectors with n_D=0, α=1. Take the doubled reduced density matrix of the DtN paragraph for a smooth bounded region D of the slice Π. Under H_loc and H_Λ, the LUV² term of S_D is (A_G(∂D)/48π)Σ w tr𝕀 Λ². It does not depend on ρ, E, the connections, extrinsic curvature or any symmetry. Item 256's equivalence (small-ball stationarity ⇔ the linearised tree-level equation, on δρ=0) then holds with its premise P_A replaced by H_loc + H_Λ.
- **Bounded finding.** If the proper-time limit depends on the Θ-magnitude of eq:LUV-def at fixed ρ, stationarity fails off the isotropic locus.
- **Original target, Problem B.** Ledger label at appH L2203-2205, verbatim: "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived." Missing step (L2225-2234): derive δS_D=0 for fixed-volume variations from the microscopic dynamics, together with the area term's relation to the emergent metric. This agrees with ch17 dependency item 5 and completion item 2 (L707-710). No discrepancy.

## Checks performed
**Reproduction pack.** Everything was re-run and matches the saved outputs byte for byte:
- verify_identities, fem_cone, fem_convergence (rc 0) and fem_sweep: all `ALL PASS`.
- check_quoted_257: 11 OK, `CTRL-FIRED`.
- `payload_kit.py selftest`: SELFTEST PASS (23 controls).
- The generator output is identical to gen_output_r1.txt: guards CLEAN, all kit controls and XCTRL fired.
- payload_r1_crlf.tex = 6d8bc053…, 9,007 B, 99 CRLF.

**POST, recomputed independently.**
- I sliced `pre[:i]+payload+pre[i:]` myself. The anchor occurs exactly once and is preceded by the item-256 closer plus a blank line.
- Result: sha1 94a5260cd306c006fb66c98dc545cea67a3f4239, 1,450,714 B, equal to appH-spliced-r1.tex.
- The LaTeX block in the proposal is verbatim payload_src_r1.tex. The CRLF payload equals the source with CRLF line endings plus one blank line.

**Compile certificate.** Re-run out of the repository: rc [0,0,0,0], 0 undefined, 0 multiply defined, Overfull 0, 603 pages, probe found 1, diff-check control FIRED, CERT PASS. The tree was unchanged afterwards.

**My own re-derivations (different method, off-default parameters).**
- **Conjugation, by hand.** With φ=e^{−σ/2}ψ: −∇²φ−⟨dσ,dφ⟩ = e^{−σ/2}[−∇²ψ+(½∇²σ+¼|dσ|²)ψ]. Unitarity holds because e^{−σ}ρ=√G. With √G=ρ², σ=−ln ρ, which reproduces ω=−½d ln ρ and E of L6140-6142. ω is exact, so it is flat.
- **Conjugation, symbolic.** Separate check on a 3D non-diagonal metric with polynomial entries and ρ=e^{x1x2−x3²/2}+2, applied to two test functions: residual 0 to 1e-137. Script: `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk257\conj.py`.
- **Domain.** For a regular ρ, and for the doubled ρ that is Lipschitz across Π, multiplication by e^{±σ/2} is a bounded bijection of the form domain (H¹ closure of smooth sections away from ∂D). So Friedrichs maps to Friedrichs and heat traces agree for every n. For kinked doubled data E carries a single-layer term on Π. That term has dimension 1, so it is consistent with the s^{−1/2} statement.
- **Entropy normalisation.** ½∫_{Λ^{-2}} ds/s · tr𝕀(1/12)(1/n−n)A/(4πs), and (1−n∂_n)(1/n−n)|₁=2, give A tr𝕀 Λ²/(48π). This agrees with L3264.
- **j=0 scaling.** Once the weight is conjugated away, the constant value of ρ is not a datum. The fibre is glued without holonomy (L3262), so there is no dimension-0 Aharonov–Bohm datum. The value of G is the only dimension-0 datum (but see F1).
- **Odd j=1 coefficient vanishes for smooth data.** For smooth data the branched cover depends only on ∂D, not on the cut D, so Π supplies no preferred normal. Reversing the cyclic order gives an isometric cover. So no scalar linear in a normal vector survives.
- **Cutoff (C3), recomputed by hand.**
  - δΘ = −Θ̄FΘ̄ gives δΘ^{12} = θ₁²F₁₂.
  - δ(θ₁²+θ₂²) = 2(θ₁³F₁₂+θ₂³F₃₄), and δPf = θ₁θ₂(θ₁F₁₂+θ₂F₃₄).
  - On δρ=0 the change is 2θ₁F₁₂(θ₁²−θ₂²).
  - Rescaling: F₁₂=1/θ₁ per unit ε gives 2ε(θ₁²−θ₂²). This is consistent with the δρ=0 formula, a cross-check.
  - Both facts needed for the counterexample hold:
    - constant δΘ ⇒ 𝔍_(1) = Θ̄∂δΘ = 0;
    - constant δG ⇒ the induced metric on Π stays flat ⇒ δA|_V = 0, with the sphere critical for the chart balls.
  - Ball term: 4πℓ²/(48π) = ℓ²/12. G-volume per state: √G(2π)²/ρ = (2π)²ρ, from the L98 trace density.
- **FEM at off-default settings, my own data** (`C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk257\offdef.py`, `offdef2.py`):
  - pure drift ρ=e^{1.2y−0.7x}: d/s ≈ 0.075→0.065, so O(s) with no √s part;
  - a new anisotropic family with rotated G₀, n=2 and 3: d/s ≈ 0.40→0.34 and 0.80→0.64, so O(s);
  - kink with κ=−0.4: d/(κ√s) ≈ 0.072→0.066, linear in κ with the opposite sign, matching about 0.065;
  - a joint kink in ρ and G: also √s.
  - One run of mine used an indefinite G and blew up. That is my input error, not the package's.
  - Same-mesh F1 − F0 reaches −0.035 for strong anisotropy, so absolute values need extrapolation, as the proposal states.

**Literature.** Solodukhin 2011 (arXiv:1104.3712), read in the body:
- §2.14: "any smooth closed co-dimension two surface".
- Eq. (48): s_{d−2} proportional to the area, all other terms local, integrands even in extrinsic curvature.
- Eq. (49): the general term R^l k^{2p}.
- §3.5: the rotational-symmetry caveat.

The citation supports the structural claim as worded ("the structure of the expansion of the entropy for a smooth closed entangling surface"). It does not cover half-integer powers or jumping data, and the payload correctly assumes rather than imports those. No new BibTeX entry, so citecheck does not apply.

## Findings
**F1. Major. Location: payload, Frozen tangent cone ("which the doubling leaves continuous"; "the n-sheeted cover of ℝ⁴ with the constant metric G(y)") and the odd-data sentence ("gives the doubled data a kink on Π").**
- **Finding.** The doubled data are glued to their image under P. Components of G with exactly one index normal to Π therefore change sign across Π in the chart. At first order about the block, δG_{21}, δG_{23} and δG_{24} on Π are generically nonzero.
- **Consequences.**
  - The doubled metric is continuous only in coordinates normal to Π: it is the double of a half-space.
  - The frozen model is the cover of the double of a constant-metric half-space. That space is isometric to (ℝ⁴, G(y)), but by a piecewise-linear map, not one linear map.
  - Odd data give a jump, not only a kink, for such components. The same holds for connection coefficients under reflection of the chart alone (L3759).
- **Reason.** A jump is a dimension-0 datum in chart coordinates. The j=0 counting is valid only once the geometric statement is made. The conclusion survives: the double is flat, and the remaining jumps, in connections, have dimension ≥1.
- **Required action.** Apply snippets (a) and (b).

**F2. Major. Location: payload, H_loc sentence and the odd-data sentence. Consistency with appH L3739-3743, L3759 and L3933.**
- **Finding.** The appendix already contains three related statements:
  - L3933 states, as an assumption, a locality assumption "for coefficients that jump across the slice", with odd-dimension terms including one of order LUV "allowed by this argument and not computed".
  - L3739-3743 states the smooth-data expansion, with citation, for every regular background.
  - L3759 says the flat-cone statement is "not established" for the connection coefficients that jump under reflection of the chart alone.

  The new paragraph restates the same assumption independently and does not connect to any of these.
- **Reason.** Smallest-text and consistency rule. A reader cannot tell that H_loc is the existing assumption extended to a closed ∂D, or that it now covers, conditionally, the L3759 case.
- **Required action.** Apply snippet (c).

**F3. Minor. Location: FEM sentence "the weight ρ=r … gives the value −0.0108 at n=2".**
- **Finding.** −0.0108 is the Bessel–Poisson value computed in the script. The FEM extrapolates to −0.0079 and −0.0098.
- **Action.** Write "gives about −0.01 at n=2 in place of −1/8", or attribute −0.0108 to the Bessel problem, and update the generator's quoted-decimals guard to match.

**F4. Minor. Location: closing paragraph, "with constant proper-time limits or limits that depend on ρ alone, the premise … holds".**
- **Finding.** For ρ-dependent limits the premise holds only at constant ρ, and to first order on δρ=0.
- **Action.** Apply snippet (d). It also fixes the awkward "with the local expansion assumed above in its place".

**F5. Minor. Location: "If the limits depend on the configuration, the frozen model at y carries their values at y".**
- **Finding.** A position-dependent s_min inside a trace is a prescription. It is not a consequence of anything stated. The counterexample uses a constant δΛ and does not need it.
- **Action.** Write "If the limits depend on the configuration and enter pointwise, …".

**F6. Minor (style).** The payload adds a sixth consecutive Problem-B paragraph ending "Problem~B remains open and PROGRAMME CONDITIONAL." This is house style, already flagged in attestation-1 #15. No action is required here.

**On the Chapter-8 question (task 1).**
- **No integrated text is made false.** The replica-cone paragraph fixes "one proper-time limit … per sector … for constant Λ_UV,s" (L3255), and L6151 says "for a constant LUV". Item 255 states "fixed proper-time limits" (L2698-2699). Item 256 inherits the fixed coefficient through its premise ("the flat-cone coefficient of the paragraph on the replica cone coefficient").
- **What remains is a convention gap.** ch08 eq:s-limits ties s_min to eq:LUV-def, which is defined for a c-number constant Θ and says nothing about variations.
- **Classification.** Not PRIOR-CLAIM-ERROR, not M3. Under the autonomy directive the convention question is resolved by the researcher's Decision 5 (record the constraint in the B ledger and leave ch08 unedited). I agree with that decision. No flag is needed.

**On H_loc (task 2).** It is honestly an assumption: "Assume that…", "They do not prove the local expansion". Solodukhin eqs. (48)-(49) exist and say what the payload attributes to them, for smooth closed surfaces, in the entropy expansion. Plausible sources of a proof are heat-trace expansions for cone-edge operators. None is claimed.

## Scope of what is established
**Established identities:**
- the exact conjugation e^{σ/2}O_s e^{−σ/2} = −∇²_G+E, with ω=½dσ flat, together with unitarity and preservation of the form domain;
- equality of heat traces on every cover;
- G-volume per matrix state = (2π)²ρ;
- the first-order variation of the Θ-magnitude on δρ=0 and along the rescaling;
- the rescaling counterexample's two facts (𝔍_(1)=0 and δA|_V=0).

**Conditional (PROGRAMME-CONDITIONAL), on H_loc and H_Λ:**
- the LUV² term = flat-cone coefficient × A_G(∂D) for smooth bounded D, with no symmetry;
- absence of an s^{−1/2} term for smooth data;
- hence item 256's small-ball equivalence without P_A, for the doubled-replica entropy, also using ass:dictionary, ass:emergent-op and ass:lorentzian.

**Bounded no-go (exact class).** Poisson limit, constant block, δρ=0, first order, the LUV² term, and a limit depending on the Θ-magnitude at fixed ρ. Off the isotropic locus, small-ball stationarity then fails along the constant relative rescaling. Constant limits or ρ-only limits relax it.

**Numerical support (2D model, not proof):** O(s) remainder for asymmetric smooth data; O(√s) term linear in the kink.

**Open:**
- equality with the ass:EE entropy;
- a bounded-region subsystem of the matrix algebra;
- a proof of H_loc;
- the electric centre, the proper-time limits and the coefficient (F-gated);
- Moyal corrections;
- the order-LUV term of odd data, the log and finite terms, Dirac fields, second order;
- ass:EE itself.

Problem B: Status OPEN, Priority CRITICAL PATH, Completion PROGRAMME CONDITIONAL, unchanged.

**Milestone.** None.
- Not M1: the area step rests on assumed H_loc and H_Λ, and on a replica entropy not identified with ass:EE.
- Not M2: the cutoff constraint is a bounded convention constraint inside the existing B setting. It does not rule out a route the manuscript keeps open.
- Not M3, M4 or M5.
- Not a BREAKTHROUGH.

**Open relaxations, ranked:**
1. **The cut sector.** A relational or spectral-projector bounded-region subsystem of the matrix algebra, with its LUV² entropy equal to this replica entropy for LUV⁻¹ ≪ ℓ (B.relational-wedge extended to closed ∂D; the KSG constraint applies).
2. **Fix the proper-time limits from the matrix cell count.** A ρ-only cutoff keeps the route, and this is within the core. Relaxing H_Λ by derivation is F/N-gated.
3. **Prove H_loc for doubled data with kinks and jumps.** Cone-edge heat-trace expansions are the likely tool. Also compute the s^{−1/2} coefficient and test whether its first variation on small balls vanishes on δρ=0. It is order LUV, but it is not shown to be stationary.
4. **The state term and one-loop balance** (H6).
5. **Covariant extension about nonconstant backgrounds** (H3), the τ sector, and second order.
6. **The Lorentzian reading / equality with ass:EE** (E-gated).

## New scan-surfaced findings (delta)
- **S1 (minor).** The item-256 scope sentence (L2795-2797) does not name fixed proper-time limits, whereas item 255 does (L2698-2699). It is not false, because the premise inherits L3255. The 257 paragraph supplies the condition explicitly.
- **S2 (minor, tier of existing text).** L3739 asserts the cover heat-trace expansion as a cited fact ("is then a sum … [Solodukhin2011]"). The cited work gives the structure for smooth closed surfaces without proof. After 257 the appendix would carry the same structure as a fact (L3739) and as an assumption (new paragraph). I recommend re-anchoring L3739 to the locality assumption, routed to the researcher.
- **S3 (minor).** L3759's "not established for them here" should be read together with the new paragraph (F2).
- **Hunk checks.**
  - Hunk L2255-2257 and the referent at L2397-2400 resolve attestation-1 findings 1 and 2.
  - Hunk L3523 qualifies the old L3087 sentence. The display just above it still carries no qualifier, which is attestation-2 finding 1, already accepted at item 252.
  - Spot re-derivations found no error in the delta mathematics:
    - the P=μA₁², μA₁ and 0 criteria and the branch-support exclusion;
    - the variance identity and the 2κ_D contributions;
    - the δA_G(Σ) prefactor −2/θ₂, consistent with L3653;
    - the (4π/15)ℓ⁴∂₁𝔍¹ coefficient.
  - The Rivelles2003 bib entry is well-formed; citecheck VERIFIED at item 256.

## Recommended disposition
Revise. Apply F1 and F2 (snippets a–c), and preferably F3–F5. Regenerate the payload and re-run the generator (update the NEED and quoted-decimal guards as needed), the quote-check and the certificate. Report the new INS and POST hashes. No label change, no closure claim. Anchor, CRLF, margin, labels and cite have all been verified.

## Corrected snippet
No extra assumptions; these are wording corrections only.

(a) Replace "At \(j=0\) the only datum … with area element \(\mathrm dA_G(y)\)." with:
```latex
At \(j=0\) the only datum is the value of \(G\) on \(\partial D\): the doubled metric is the
double of the half-space, continuous across \(\Pi\) in coordinates normal to \(\Pi\), although
in the chart its components with one index normal to \(\Pi\) change sign there. At
\(y\in\partial D\) the frozen model is the \(n\)-sheeted cover of the double of a half-space with
the constant metric \(G(y)\), which is \(\mathbb R^4\) with that metric, branched over the tangent
plane of \(\partial D\), and a linear map carries it to the flat cone of angle \(2\pi n\) times a
plane, with area element \(\mathrm dA_G(y)\).
```
(b) Replace "gives the doubled data a kink on \(\Pi\), whose normal is a preferred direction;" with:
```latex
gives the doubled data a kink on \(\Pi\), or a jump of a coefficient of dimension at least one,
and the normal of \(\Pi\) is then a preferred direction;
```
(c) After "Equations~(48)--(49) of~\cite{Solodukhin2011}" insert:
```latex
for smooth data, and, for coefficients that jump across the slice, the locality assumption of
the paragraph on the reduced density matrix along directions that break the reflection of the
slice below, here for the closed surface \(\partial D\)
```
(d) Replace the first sentence of the closing paragraph with:
```latex
Under these hypotheses, with constant proper-time limits, or with limits that depend on \(\rho\)
alone at first order on \(\delta\rho=0\) about the constant block, the local expansion assumed
above takes the place of the premise of the preceding paragraph for the replica entropy of this
reduced density matrix at order \(\LUV^2\).
```

Files:
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\257-b-pa-locality\proposal-r1.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\257-b-pa-locality\payload_src_r1.tex`
- `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex`
