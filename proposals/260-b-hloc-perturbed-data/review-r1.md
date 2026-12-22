VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/3

## Verdict
The mathematics holds: I re-derived it by a different route and re-ran it at parameters the researcher did not use. Three wording problems in the payload must be fixed first. (1) The headline sentence claims more than item 259's tier supports. (2) The constant-ρ "any amplitude" sentence needs a smoothness scope. (3) The region is wrongly tied to the Jordan cut, which is not constructed away from the constant block, and Assumption ass:dictionary is left out.

## Source reading
- **Mode:** digest plus targeted reads. This is not a full scan.
  - 3(a): ordinal 175 is not a rotation item.
  - 3(c): not triggered. The package adds one conditional paragraph and edits no definition, assumption, scope, status or existing sentence.
  - 3(b): not triggered, since I assign no M-code. So no full-scan obligation arises, and this coverage is provisional in the sense of the dispatch.
- **Pins, re-hashed live:**
  - appH `dbfa6d127e668d5bc656860e80401b7c79dd1d72` (1,470,640 B) = PRE.
  - bib `184f5bf78fc2629cce5652ed874ceb6d59ee7423`, unchanged by this package.
  - `make_digest.py --check` printed DIGEST CURRENT. The tree is dirty with accepted items 252-259, and I read it directly.
- **Read in full:**
  - appH L2196-2240 (B ledger label and missing step).
  - appH L2705-3129: items 256, 257, 258 and 259, plus the anchor.
  - appH L4040-4075, including the re-tiered L4059 sentence and the constant-E display.
  - appH L4235-4252: the jump-locality paragraph.
  - appH L3515-3527: the F-gate.
  - ch17 L650-712.
  - ledger ## 256-259.
  - proposals/259 review-r2.md, plus the r1/r2 content as summarised in the ledger and in r2.
  - MILESTONE.md.
  - The full proposal and all scripts I ran.
- **Literature:** Mazzeo-Vertman (MV), arXiv:1103.0448 on ar5iv, first 100k characters, read at statement level.
- **Unreadable files:** none.

## Claim under review
- **Problem B, verbatim:** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."
- **Original target:** derive δS_D = 0 for fixed-volume (tensor-block) variations from the microscopic dynamics, without ass:EE or ass:dictionary (ch17 completion item 2).
- **Claim:** at first order about the constant block, for G = Ḡ + εg, the weight ρ, a traceless connection and E:
  - the s^{-1} coefficient of dT_n/dε is tr I · m_0 · δA_G(∂D)/(4πs) for every reading;
  - there is no s^{-1/2} term for data smooth across Π, and kinked doubled data give item 259's functional;
  - for constant ρ, the MV expansion exists at any amplitude, with C_0 = m_0 A_G/4π, G_0 = 0 and C_1 = 0.
- **Consequence claimed:** item 257's H_loc is derived at first order, so item 256's Λ_UV² small-ball equivalence rests, of item 257's two hypotheses, only on H_Λ.

## Checks performed
**1. First-variation formula, re-derived by hand.**
- Write the generalised eigenproblem as Q_ε = λN_ε. Then δλ = δQ[φ] − λδN[φ].
- The pieces are:
  - δ(√G G^{ij}) = √Ḡ(h^{ij} + wḠ^{ij}), with h^{ij} = −Ḡ^{ik}Ḡ^{jl}g_kl and w = ½tr g;
  - δN = √Ḡ w|φ|²;
  - Σλe^{-sλ}|φ|² = −∂_s k.
- These give dT/dε = −s∫[(h + wḠ)D + w∂_sR + tr E·R]. Every sign matches the proposal.
- The connection term is tr A_i(∂_i − ∂'_i)k at coincidence, which vanishes. Verified.

**2. Cone identity q_n = 0, by two independent routes.**
- *Analytic consistency route (mine).* Leave q = s∫D_μμ free. With ∫D_μν = δ_μν q/(8πs²) (by SO(2) invariance and the symmetry of D), the contraction gives dT/dε = tr_∥g(m_0 − q)/(8πs).
- A constant g is a linear map that lifts to the cover. The cover of a plane with any constant metric is the standard cone, so the exact answer is m_0 tr_∥g/(8πs). That forces q = 0.
- The same algebra reproduces the pack's CTRL-Q residual: −tr_∥g/(56πs) at q = 1/7.
- *Eigen-sum route.* ∫|∇φ|² = λ by Green, and the tip boundary terms vanish on the Friedrichs domain, so ∫D_λλ = −∂_s m_0 = 0.
- *Off-default numerics.* `verify_260_moments.py --nlist 4,0.8,2.5 --slist 0.2,3.3` gives ALL PASS:
  - |q| ≤ 1.6e-13;
  - D_rr = m_0/2 = −D_χχ, so the zero is a genuine cancellation;
  - CTRL-M fired six times and CTRL-Q fired.
- *Coefficient.* −s[−tr_∥ m_0 + …] = m_0(½tr_∥g)/(4πs). Verified.
- *E term.* −m_0 tr E/4π at s^0, the same sign as L4059ff. Verified.

**3. The s^{-1/2} parity argument, re-derived.**
- The density pairing is ∫c(x)·dens₀(x). The densities belong to the unperturbed (constant-block, curved Σ) operator, so the step is linear in the data.
- (a) R_π lifts to an isometry of cone_n × plane. It maps u → −u and leaves R, D_ab and D_μν invariant (two normal indices). So the Taylor-linear terms vanish.
- (b) The first-order Duhamel term flips sign, because the K-terms and the measure factor are odd. The exception is D_μa^{(K)}, which is even under R_π. It vanishes by y-translation invariance together with y → −y, since K^{ab}∂_a∂_b is even. Verified.
- In Fermi coordinates of Σ ⊂ Π ⊂ flat ℝ⁴ the only datum of dimension one is K. The normal of Π is parallel. Verified.
- Kinked data contribute |u¹|k, which is even, and that is item 259's functional. Consistent.

**4. MV hypotheses for constant ρ at any amplitude.**
- ar5iv text: an asymptotically admissible metric is g = g₀ + h, with g₀ admissible and h smooth or polyhomogeneous, |h|_{g₀} → 0. The heat kernel (Prop. 3.4) is built in that class. Thm 1.3 concerns the Friedrichs Hodge Laplacian, with log index set ℓ + m − b even. The indicial roots are assumed constant. A trivial fibration is **not** required.
- Fermi-coordinate terms:
  - the extrinsic-curvature terms are O(r);
  - the normal-connection term r²A_a dχ dy^a has g₀-norm O(r);
  - the fibre circle has fixed length 2πn, so the indicial roots are constant.
- So the hypotheses hold, **provided the metric on the cover is smooth.** That proviso is the subject of F2.
- C_1 = 0: the K-terms are odd under u → −u. The normal-connection term is even under u → −u but odd under y → −y. Both maps are symmetries of the zeroth-order model. Verified.

**5. Off-default FEM: n = 3, R = 1.5, NR32 (my runs; each case about 380 s in parallel).** ΔD = D − D_base on the same mesh:

| Case | ΔD | Reading |
|---|---|---|
| smooth, amp 0.7 | ΔD/√s = 0.070, 0.071, 0.071, 0.072, 0.072 | constant, so no s^{-1/2} term; leading ratio 1.2668 vs base 1.2664 with F_Σ = 1.14, so the perturbed area is carried |
| smoothodd, amp 0.6 | ΔD = −0.0005 … −0.0011 | proportional to √s, so no s^{-1/2} term |
| kinkb | ΔD = −0.093, −0.096, −0.097, −0.097, −0.097, against the prediction −0.1188 | right sign, flat in s, about 19% low; the same mesh deficit as the researcher's n = 2 NR32 run (−0.098 vs −0.1197), which their NR44 extrapolation moves to −0.1115 |

**6. Tooling.**
- `payload_kit selftest`: SELFTEST PASS (23 controls).
- Generator: rc = 0, output identical to `gen_output_r1.txt`. 32 FIRED, 0 DEAD. Regenerated artifacts are byte-identical.
- `check_quoted_260.py`: QUOTE-CHECK ALL OK, with CTRL1-3 fired.
- `fem_summary_260.py`: ALL PASS.
- My own POST recompute:
  - anchor count 1, at a line start, preceded by a blank line;
  - INS `698686f821c9ecfabb920515227150a5e7c31581`, 7,902 B, 90 CRLF, 0 bare LF, ASCII only, no BOM, 380 backslashes surviving;
  - POST `39470856f5f03f48e7b662c14c43e3024a45956b`, 1,478,542 B, equal to `appH-spliced-r1.tex`.
- Certificate, out of repo: rc = [0,0,0,0]; 0 undefined, 0 multiply defined; bibtex 0 warnings; Overfull total 0 (> 2 pt: 0); 611 pp; diff-check control FIRED; CERT PASS.
- `git status`: unchanged by my runs.
- No new BibTeX entry, so citecheck is not required. `MazzeoVertman2012` was already VERIFIED in review 259.

## Findings
**F1 (major). The headline tier is stronger than item 259's.**
- *Location:* payload sentence "At first order about the constant block the local expansion … is derived through the order \(s^{-1/2}\), and … only the proper-time limits remain."
- *Finding:* in item 259 the same words were backed by MV existence with an O(|ln s|) remainder. Here no existence or remainder statement is given for dT_n/dε. That covers the connection sector, nonconstant weight, E, kinked doubled data, and even the smooth scalar sector, because D1 rejects differentiating MV in ε. Only the coefficients of the parametrix are derived. The scope sentence discloses the missing remainder bound, but the headline asserts the expansion itself, and the Consequence and ledger line repeat "rests only on H_Λ".
- *Required action:* apply snippet A, and mirror it in the proposal's Consequence wording.

**F2 (major). The constant-ρ, any-amplitude sentence is not scoped to smooth data on the cover.**
- *Finding:* for readings R1/R2 with G not invariant under P, the doubled metric is kinked. MV needs h smooth or polyhomogeneous, and item 259's functional gives C_1 ≠ 0 through tr k_∥ and k_νν. "For such smooth \(G\) … \(C_1=0\)" is therefore false if G is read as the data, which is the natural reading because the sentence directly follows the kink sentence.
- *Required action:* apply snippet B, in two places.

**F3 (major). The region is tied to the Jordan cut away from the constant block.**
- *Location:* "The region is a region of the joint spectrum of the \(J_\mu\) of the paragraph on the Jordan cut".
- *Finding:* at first order C^{μν} is no longer central. L2997-3001 states that A^J_D then needs further data "and it is not constructed here". So for perturbed data the region is a region of the chart, which uses ass:dictionary, as items 256 and 257 state (L2798, L2902-2903). The payload omits ass:dictionary, which gates the DERIVED label through Problem A (ch17 L674-676), while the proposal's own Consequence correctly lists it.
- *Required action:* apply snippet C.

**F4 (minor). The weight/E sentence is false for kinked data as written.**
- *Location:* "The weight and \(E\) enter at order \(s^0\) … this holds for every reading."
- *Finding:* for kinked doubled data the weight enters at s^{-1/2} through κ_σ.
- *Required action:* apply snippet D.

**Not findings:**
- The L4059 and item 257/259 scope sentences stay true as scoped, and nothing integrated is contradicted.
- There is exactly one status sentence, no label, no process language, and Overfull is 0.

## Scope of what is established
**Established (exact):**
- the first-variation formula, including for Lipschitz coefficients;
- the connection drops out at first order;
- q_n = 0 and the frozen moments;
- the s^{-1} contraction m_0 δA_G/4π, to which neither the normal nor the mixed components of g contribute.

**Derived within the class, at the parametrix level:**
- the s^{-1} coefficient for every reading;
- C_1' = 0 for data smooth across Π;
- the kink term is item 259's functional.

No remainder bound is given, and existence at first order is not established.

**Derived at item 259's tier (MV existence plus parametrix values):** constant ρ, scalar and ghost operators, any amplitude, data on the cover smooth across Π.

**PROGRAMME CONDITIONAL:**
- the formula for δS_D|_{Λ²};
- item 256's Λ²-level small-ball equivalence, which now rests on H_Λ plus the parametrix remainder, with ass:dictionary, ass:emergent-op and ass:lorentzian.

**Still open:**
- identification with ass:EE (E-gated);
- the coefficient value (F-gated);
- tensor-block stationarity itself.

Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change.

**Milestone: none.**
- Not M1: B's missing step still requires H_Λ, the ass:EE identification and the A/E/F gates. This is a sub-lemma under an assumed premise, as with the item 256/257 precedents.
- Not M2: there is no no-go.
- Not M3: nothing integrated is falsified.
- Not a breakthrough.

**Open relaxations, ranked (most promising first):**
1. **H_Λ from the matrix algebra** (a ρ-only regulator). At first order the Λ² coefficient is exactly δA_G, with no dependence on ρ or E, so any ρ-only limit preserves the equivalence.
2. **Remainder bound for the density parametrix.** MV's polyhomogeneous heat kernel, paired with smooth functions, plausibly suffices for the smooth scalar sector. Not verified.
3. **Reading selection (h1): R3 or the mean versus R1/R2.** At Λ² the three readings now agree. They differ only at Λ_UV.
4. **Jordan cut for perturbed or nonconstant Θ.** This would remove the ass:dictionary dependence that F3 makes visible; it touches Problem A.
5. **Connection sector and nonconstant ρ beyond first order; second order; Dirac fields; Moyal corrections.**

## Recommended disposition
Revise. For r2:
1. Apply snippets A-D verbatim to `payload_src_r2.tex`.
2. Regenerate with new PRE-pinned hashes. Add `ass:dictionary` to the label-verification list.
3. Re-run `check_quoted`, the certificate and the POST recompute.
4. Update Consequence and claims 7-8 to match F1 and F3.

No new mathematics is required.

## Corrected snippet
No extra assumptions are introduced. Snippet C restores an assumption that the setting already uses.

**A (F1).** Replace the sentence beginning "At first order about the constant block the local expansion" with:
```latex
At first order about the constant block the coefficients of the local expansion assumed in the paragraph on
locality of the \(\LUV^2\) term are thus obtained through the order \(s^{-1/2}\), and of the two hypotheses under
which that paragraph gives the fixed-volume stationarity of the \(\LUV^2\) term on small balls, only the proper-time
limits remain once the remainder of the parametrix is bounded.
```

**B (F2).**
- Replace "For such smooth \(G\), of any amplitude, the torus" with "For such \(G\), of any amplitude, with data on the cover smooth across \(\Pi\), the torus".
- In the scope sentence, replace "for smooth \(G\) with constant \(\rho\)" with "for \(G\) with constant \(\rho\) and data on the cover smooth across \(\Pi\)".

**C (F3).** Replace "The region is a region of the joint spectrum of the \(J_\mu\) of the paragraph on the Jordan cut; its identification with a diamond of Assumption~\ref{ass:EE} uses Assumption~\ref{ass:emergent-op}," with:
```latex
The region is a region of the chart of the Poisson limit, which uses Assumption~\ref{ass:dictionary}, the Jordan
cut not being constructed away from the constant block; its identification with a diamond of
Assumption~\ref{ass:EE}, like that of \(G\) with the emergent metric, uses Assumption~\ref{ass:emergent-op},
```

**D (F4).** Replace "The weight and \(E\) enter at order \(s^0\), … replica cover. Since the doubled metric is continuous at \(\partial D\), this holds for every reading." with:
```latex
The weight and \(E\) do not enter this coefficient; for data smooth across \(\Pi\) they enter at order \(s^0\),
\(E\) through the term recorded for a constant endomorphism in the paragraph on locality of the coupling on the
replica cover. Since the doubled metric is continuous at \(\partial D\), the coefficient of \(s^{-1}\) is the same
for every reading.
```

Relevant paths:
- Proposal: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\260-b-hloc-perturbed-data\proposal-r1.md`
- My off-default FEM outputs: `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk260\{base_n3,smooth_n3,kinkb_n3,sodd_n3}.out`
