VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/0

## Verdict
I accept it. I re-derived the straightening, the edge estimate, Kato–Rellich existence, the Duhamel trace and the s^{-1} contraction by hand. I also checked the point-reflection cancellation and the Lipschitz remainder. All of these hold within the stated class (planar frozen model, compactly supported first-order data). Every reproduction-pack invariant and hash matched, and the wording claims neither closure nor the curved-∂D (balls) case.

## Source reading
Digest + targeted reads; this is not a full scan.
- **Digest:** `make_digest.py --check` printed DIGEST CURRENT. The tree is dirty only from the uncommitted integrations 266–274, so I read the working-tree files directly.
- **Live pins, re-hashed:**
  - appH `9338f06baeb6d5819aa03a6d4628c3eaa7c6d6e5`, 1,549,001 B (matches);
  - bib `2773ecfe179dcf7de3884ed17a9f6cba53962bec` (matches; untouched).
- **Full-scan rules:** no 3(a) scan is owed (ordinal 189; the next is at 192). 3(c) does not apply. The payload is one conditional appH paragraph. Its "the covariant extension is defined as U_ε^{-1}D(K_0)" is a working definition inside that paragraph, and it is identified with the item-274 edge condition. No manuscript definition, assumption, scope or status passage changes.
- **Read in full:**
  - appH L3768–3972 (the item-273 Adler–Zee paragraph, the whole item-274 paragraph and the anchor);
  - the sec:status-B ledger label and its Missing step (L2200–2236);
  - ch17 Problem B (L121–137) and the completion criterion and sequence (L655–712);
  - review-274 r2 (C9 and avenues 1–2);
  - the proposal, the payload source and both scripts.
- **Grepped:** every "less singular" occurrence in chapters/, to look for stale sentences.

## Claim under review
- **Claim.** About the flat planar n-sheeted Dirac cone (antiperiodic gluing, less singular extension) with compactly supported first-order frame, weight and connection data:
  1. an explicit unitary straightening U_ε carries the covariant domain to D(K_0);
  2. Kato–Rellich gives existence at small finite amplitude;
  3. dT_n/dε = 2s Tr_rel(V̂K_0e^{-sO_0}) = (n²−1)/(6n)·δA_G/(4πs) + O(1) for base-smooth data, and the remainder is O(s^{-1/2}) for Lipschitz doubled data;
  4. shear, normal and mixed components, bending, weight and connection do not enter the s^{-1} coefficient.
- **Original target.** The item-273 qualifier (L3820–3821): "For n_D>0 this also takes the local expansion … to hold for the Dirac sectors with the antiperiodic gluing, which is not derived here."
- **Status (ledger, verbatim):** `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.` ch17: "CRITICAL PATH; OPEN." The critical-path set in ch17 (A, B, C, D1, E, F, G-derived, N) agrees with CLAUDE.md; I found no discrepancy.

## Checks performed
**Re-derived by hand**

*Straightening.*
- For constant symmetric s, x = (1+εs)x′ gives ∂_{x′} = (1+εs)∂_x, so γ^i∂_{x′_i} = K_ε exactly. The Jacobian is constant, with det = 1+O(ε²) since tr s = 0.
- For y-dependent s(y): ∂_{y′} = ∂_y + (∂_y s)u′·∂_u. This only adds O(|u|)∂_u terms and leaves the tangential block at u = 0 unchanged.
- U_ε is unitary: a spinor rotation, a pullback with √Jacobian, and the density half-density factor. It lifts to the n-sheeted cover because it is isotopic to the identity and fixes Σ.
- The adapted frame puts E_3 and E_4 in TΣ. The normal block λR_φ(1+s) is a polar decomposition, so after straightening only λR_φ remains at u = 0. Both λK_N and γ¹γ²K_N are skew; I checked (γ¹γ²K_N)* = −γ¹γ²K_N.

*C9 consistency.* There is no conflict with item 274.
- C9 says the less-singular domain is not invariant under non-conformal normal maps. That is exactly why D_ε := U_ε^{-1}D(K_0) ≠ D(K_0).
- Item 274 rules out a fixed domain *for K_ε*. Here the fixed domain belongs to the conjugated operator U_εK_εU_ε^{-1}, so the moving domain is carried by U_ε.
- At each y, D_ε is the pullback of the standard less-singular domain by (1+s(y)). This differs from the frozen-model map λR_φ(1+s) by a conformal map, which keeps the domain (C9's own statement). So D_ε is item 274's covariant condition.
- Item 274's sentence "neither applies … along directions that change the shape of the normal planes" concerns the fixed-domain and Friedrichs route, and it stays true.

*Sympy check (mine)*, for general α, β, λ, φ, with s = [[α,β],[β,−α]]:
- λR_φ(1+s) acting on Φ = (0, z̄^{-a}) gives a term ∝ aλ(α−iβ)e^{-iφ} z̄^{-a-1}. It is of order r^{-a-1} and vanishes iff s = 0.
- λR_φ alone annihilates Φ.
- [Z,K_0] = γ^i s_ij∂_j with Z = −(su)·∇.
- ZΦ ∝ a(α−iβ) z z̄^{-a-1}, and K_N(ZΦ) ∝ z̄^{-a-1} is not L². This is C4c/C9.

*Edge estimate.*
- Cross term: γ^μ (μ tangential) commutes with γ¹γ² (γ^{3,4} = σ₃⊗τ), so it preserves D(K_N). Then Re⟨K_Nw, iγ·p w⟩ = −Re⟨iγ·p w, K_Nw⟩, which gives zero cross term. Hence ‖K_pw‖² = ‖K_Nw‖² + |p|²‖w‖², and ‖K_Nw_p‖ ≤ ‖K_pw_p‖.
- Minimal domain: ‖∇w‖ = ‖K_Nw‖ there (twisted, K_N² = Δ).
- Singular part: one singular function per block and spinor label, Φ ~ r^{-|a|}, with r∇(χΦ) ~ r^{-|a|} ∈ L².
- So ‖χr∇_uw_p‖ ≤ C(‖K_pw_p‖ + ‖w_p‖), and Plancherel in y gives the 4D estimate.
- By dilation covariance the constant in front of ‖K_0w‖ scales with the cut-off radius. "Small amplitude and small first derivatives" is therefore a sufficient hypothesis, giving relative bound < 1, and is stated conservatively.

*Boundary form.* For the explicit singular parts Φ⊗f(y), the flux through |u| = r is O(r^{1−2|a|}) → 0 (|a| < ½). The minimal-domain parts follow by graph-norm continuity of the K_0-bounded form. Kato–Rellich applied to i(K_0+W) then holds.

*Trace class and Duhamel.*
- Pick ψ ∈ C_c^∞ equal to 1 near the support of the coefficients. Then V̂K_0e^{-sO_0} = (V̂e^{-sO_0/2})(ψK_0e^{-sO_0/2}).
- The first factor is Hilbert–Schmidt (HS), because ∫|c|²·diag(∂e^{-sO}∂) converges:
  - |u|²·r^{-2|a|-2} for the O(|u|)∂_u terms;
  - r^{-2|a|} for tangential derivatives and for K_N, since the leading singular term is annihilated.
- The second factor is HS (∫ψ²·diag(Oe^{-sO}) converges). So the product is trace class.
- Duhamel on the fixed form domain (type (B)), d/dε Tr e^{-sO_ε} = s Tr({K_0,V̂}e^{-sO_0}) = 2s Tr(V̂K_0e^{-sO_0}), with the sign checked.

*s^{-1} contraction.*
- ∫d²p/(2π)² p_νp_λ e^{-sp²} = δ/(8πs²), and tr(γ^μγ^λX) = δ^{μλ}tr X. Together with 2s·(−c_μ^μ) these give −c_μ^μ C_N/(4πs).
- The adapted tangential frame gives δ√h = −tr c.
- Mixed terms: odd in p, or tr τ_{1,2} = 0.
- λK_N and φγ¹γ²K_N give Tr(K_N²e^{-sO_N}) = ∂_s Tr_rel e^{-sO_N} = 0. The relative trace is s-independent by scaling, and the K_NK_T cross term is odd in p.

*Per-block constant.* Analytically, the less-singular critical mode adds ½∫e^{-z}(I_{-ν}−I_ν)dz = (1/π)sin(νπ)·πν/sin(νπ) = |a| to the componentwise-regular value a²−|a|, giving a². This agrees with N1/T1 and with item 274's (n²−1)/(12n) per two-component block.

*Point reflection.*
- Γ = γ¹γ²γ³γ⁴ is the lift of x → −x, which is a rotation by π in both planes. It anticommutes with γ^a, commutes with γ¹γ² and is central for the gluing.
- Operators of the form (γ∂)(γ∂)e^{-sO_0} have even densities.
- Odd-Clifford order-zero terms B (Dirac operator with spin and internal connection; Yukawa dropped in the setting) have odd densities.
- The y-dependence is exact by translation invariance (multiplication operator times translation-invariant kernel), so only u-parity is needed.
- The u-linear terms and order-zero terms at u = 0 therefore vanish. The quadratic remainders give O(1), and Lipschitz data give O(s^{-1/2}) using the finite moments ∫|u||d̂|.

**Scripts** (re-run; outputs diffed byte-for-byte):
- `verify_straightening.py`: 29 PASS, identical to the shipped output.
- `verify_densities.py`: 90 PASS, identical, including the same IntegrationWarning.
- **Off-default runs (mine):**
  - N1 for a = 0.49, 0.05, −0.47 and 0.375 gives a² to 4e-11 or better.
  - The N5 moments at a = 0.45 and 0.49 use a power-adapted substitution, z = t^{1/(e+1)} with z^e the power at the tip.
- **IntegrationWarning assessment: benign.** The 'drr' k=1 integrand at a = 0.45 is z^{-0.95}, which the t⁴ substitution leaves as t^{-0.8}. With my substitution I get 5.28497 with error 2e-10 and no warning. At a = 0.49 the exponents −0.99 produce scipy roundoff warnings. Integrability for |a| < ½ is analytic (r^{-2|a|}dr), and the constants grow like 1/(1−2|a|). Since |a_k| ≤ (n−1)/(2n), this is finite for every n.
- `make_payload_r1.py`: rc = 0 and output identical. It regenerates:
  - src `cb32c556…`;
  - INS `9ce8ad03c9d63219ec922260ce3e38f991e27edf`;
  - spliced file `70babee6fd28fcf71c0a9a5c120b25894546cc88`.
- `payload_kit.py selftest`: SELFTEST PASS, 23 controls fired.

**Independent POST** (my own slicing):
- The anchor occurs once, at PRE L3969, preceded by `ITIONAL.\r\n\r\n`.
- INS is 8,939 B: 94 CRLF, 0 bare LF, ASCII only, ending `CONDITIONAL.\r\n\r\n`. It is the LF source plus one trailing newline.
- POST is `70babee6fd28fcf71c0a9a5c120b25894546cc88`, 1,557,940 B, byte-equal to appH-spliced-r1.tex.

**Out-of-repo certificate** (my run, twice): CERT PASS.
- rc = [0,0,0,0];
- 0 undefined citations or references; 0 multiply defined;
- Overfull hbox total 0, max 0.000pt; 635 pages;
- probes 2/1/3; the diff-check control fired.

**Wording and LaTeX.**
- The only labels are ass:dictionary, ass:emergent-op, ass:lorentzian and ass:EE, all existing. There are no cites and no bib change.
- There is no process language, and the paragraph has a single closer. Its closer repeats the preceding paragraph's, which is the established appH convention.
- The item-273 premise is mentioned once in the payload. That mention carries "at first order about the frozen model" and is preceded by the explicit exclusion of curved ∂D and the balls.
- Stale-text check: the item-273 "which is not derived here" and item 274's "do not prove … existence of the extension on a nonconstant background" both remain literally true, since they describe those paragraphs' own statements. No other "less singular" passage is contradicted.

**Literature:** none cited, so none to verify. Kato–Rellich and Duhamel are textbook results.

## Findings
- **Note (no action): equality of conditionally convergent splits.** In the display, the split 2s Tr(δK…) − 2s Tr([Z,K_0]…) is meaningful only with the angular integration taken first. The payload says this explicitly ("not absolutely integrable and vanish only after the integration over the angle; the left side converges absolutely"). The absolutely convergent left side carries the result.
- **Note (no action): "order at most r^{-|a|}" on the minimal domain.** "The functions of that domain are of order at most r^{-|a|}" holds pointwise for the singular parts only. For the minimal-domain parts it holds through graph-norm continuity of the boundary form, as re-derived above. It is acceptable as a summary.
- **Note (no action): sketched functional analysis.** The Fourier direct integral, the graph-continuity of the singular coefficient, and the ψ-factorisation for trace class are standard. I re-derived each one, and none hides an assumption.

No blocking, major or minor findings.

## Scope of what is established
- **Exact:**
  - the harmful/harmless classification;
  - the constant-shear intertwining and [Z,K_0];
  - the identification of U_ε^{-1}D(K_0) with item 274's covariant condition.
- **Derived within the class** (planar frozen model, compactly supported data, smooth on the base or Lipschitz as stated, antiperiodic gluing and its pairing):
  - existence of the covariant less-singular extension at small finite amplitude;
  - the domain-variation first-variation formula;
  - dT_n/dε = (n²−1)/(6n)·δA_G/(4πs) + O(1), or O(s^{-1/2}) for Lipschitz data.
- **Status:** PROGRAMME-CONDITIONAL (ass:dictionary, ass:emergent-op, ass:lorentzian). It supplies the item-273 n_D > 0 premise only at first order about the planar model.
- **Still open:**
  - curved closed ∂D at the constant block (the balls of item 273);
  - second order and the s^0 terms;
  - the Dirac s^{-1/2} kink coefficient;
  - P and L_0 with a jump;
  - edge modes and Moyal corrections;
  - matrix-state selection;
  - ass:EE.
- **Problem B** remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change.
- **Remaining avenues, ranked:**
  1. A constant-block Dirac structure for curved closed ∂D (localised straightening on a tube with relative bound ≲ κδ, plus Gaussian bounds). This would transfer this formula to item 273's balls.
  2. The Dirac kink coefficient c_{-1/2} for L = 1 − 2N̂N̂ᵀ.
  3. Matrix-state selection of pairing and extension. This is gated by Problem A.
  4. Second order and s^0.
  5. P or L_0 with a jump.

## Recommended disposition
Integrate as-is, as ordinal 189. Integrator instructions:
- **File:** `chapters/appH-microscopic-proofs.tex` only. Leave `bib/namcg.bib` unchanged at `2773ecfe179dcf7de3884ed17a9f6cba53962bec`.
- **PRE:** re-hash first. It must be sha1 `9338f06baeb6d5819aa03a6d4628c3eaa7c6d6e5`, 1,549,001 B. Abort if it differs.
- **Anchor:** `\paragraph{The interface-deformed cone operator (model classification; not closure).}`. It must occur exactly once (PRE line 3969).
- **Splice:** insert the bytes of `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\275-b-dirac-ext-domain-variation\payload_r1_crlf.tex` immediately before the anchor, as `pre[:i] + INS + pre[i:]`.
  - INS is sha1 `9ce8ad03c9d63219ec922260ce3e38f991e27edf`, 8,939 B, CRLF.
  - Equivalently, after the PRE check, replace the file with `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\275-b-dirac-ext-domain-variation\appH-spliced-r1.tex`.
- **POST:** must be sha1 `70babee6fd28fcf71c0a9a5c120b25894546cc88`, 1,557,940 B, with the new paragraph at POST L3969–4062 and the anchor at L4063.
- **Afterwards:** run `python scripts/build_check.py`. It must report 0 undefined references and no Overfull \hbox over 2pt.

## Corrected snippet
None required.
