VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/0

## Verdict
I re-derived every operator identity and plane-wave kernel in the payload from first principles, including off-default ξ and nearly degenerate θ0. The payload is tiered correctly: it works at the level of the operator and of gauge-invariant two-point functions, claims no entropy, and leaves the h ∉ ℝw first-order case explicitly open. Every mechanical check reproduces: the generator output, the kit selftest, PRE/INS/POST and the certificate.

## Source reading
- **Method:** digest plus targeted reads. `make_digest.py --check` printed DIGEST CURRENT. That check proves nothing on this dirty tree, so I re-hashed appH myself: `2c3008d8cf21ceca0baf18270c51a83dc8ae6e14` / 1641153 B, which matches the pin.
- **Read in full:**
  - appH L12-20: Problem A ledger label.
  - appH L1323-1335: S_2, 𝖣, the background gauge term and the ghost operator.
  - appH L2191-2302: the Darboux-tuple paragraph and the weights-dependence paragraph.
  - appH L2303-2345: "weights from the action", (i)-(iv).
  - appH L2346-2414: item 202, FP structure.
  - appH L2416-2469: item 203.
  - appH L2471-2541: item 205. Grepping "odd Moyal" lands on L2484.
  - appH L2543-2550: Missing step.
  - ch17 L387-390 and L712-716.
  - Reviews 288-r2, 289-r2 and 291-r2, all in full.
- **No full scan.** The payload adds one appH paragraph. It changes **no** definition, assumption, scope statement or status passage, and ordinal 206 is not a 3(a) cadence item (207 is). The dirty tree comes only from accepted integrations awaiting the author's commit.
- No files were unreadable.

## Claim under review
- **The claim.** Avenue A1 (from 291-r2) was to take the kernel's gauge term about Y_h so that it cancels the rotation by e^{εN_χ}. The proposal says A1 fails at first order, at the operator level. It has three parts:
  - **(ii) Transverse block.** Π δQ Π = εΠ[N_χ, Q_x]Π for every gauge term with weights w (about X, about Y_h, or any first-order change of tuple, gauge function or ξ). This block is independent of ξ, nonzero, and the only part that gauge-invariant two-point functions see.
  - **(iii) Other blocks.** With the gauge term about Y_h, the gauge-term factor n becomes −z, i.e. first order instead of third order in derivatives. The projection 1_R(J^x) does not commute with Π, so replica data of all components *can* see these blocks.
  - **h ∉ ℝw.** The kernels differ at O(ε⁰) by a gauge-function change that leaves ΠQ_xΠ unchanged. The first-order statement is not established.
- **Original target:** Problem A's Missing step.
- **Status, verbatim from the appH ledger:** "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL. The general matrix-to-modular map remains unproved." ch17:388 reads "OPEN; CRITICAL PATH for the matrix-derived label." The two agree. Current critical path: A, B, C, D1, E, F, G-derived, N. No label change is proposed.

## Checks performed
**Re-derived by hand (directive items 1-3)**

1. **Reduction.**
   - F(Q_{g_{h'}}, e^{−εN}J'_h e^{εN}) = F(e^{εN}Q_{g_{h'}}e^{−εN}, J'_h).
   - Expanding with Q_{g_{h'}} − Q_{g_h} = −εQ_x δg Q_x gives δQ = ε([N, Q_x] − Q_x δg Q_x). Cross terms are O(ε²).
   - The signs match item 205's display.
2. **The gauge term about Y_h.**
   - i[χ, x^μ]_⋆ = θ0^{μα}∂_αχ = s^μ. Hence Y_{h'} − Y_h = −εs, and δ𝖦 = −Σ ad_{s^μ} = −[i ad_χ, 𝖦_x] by Jacobi.
   - For antihermitian M, δ𝖦^* = −[M, 𝖦^*]. Hence δ𝖦^*𝖦 + 𝖦^*δ𝖦 = −[M, 𝖦^*𝖦], so δg = −ξ⁻¹[i ad_χ, 𝖦^*𝖦]. Confirmed.
   - Since N − i ad_χ = −𝓛_s, δ𝖯 = ε[N, 𝖣] − εξ⁻¹[𝓛_s, 𝖦^*𝖦]. Confirmed.
   - Independently, I built δg for real χ = e_q + e_{−q} from both the e_q and e_{−q} parts of δ𝖦. Its k→k+q entry is ξ⁻¹·2 sin(z/2)(p₂p₂ᵀ − p₁p₁ᵀ), which matches. Together with n(P(k) − P(k+q)), the gauge part is −ξ⁻¹z(p₁p₁ᵀ − p₂p₂ᵀ).
   - The transport reading G ↦ Ge^{ε𝓛_s} is correct, because 𝓛_s is antihermitian for divergence-free real s.
3. **Transverse block.**
   - Π δg Π = 0 uses only 𝖦_xΠ = 0 and Π𝖦_x^* = 0 for the ε⁰ gauge function with weights w.
   - Q_x = Π/L + ξ(1−Π)/L commutes with Π.
   - The plane-wave value n(1/L_k − 1/L_{k+q})Π(k+q)Π(k) is independent of ξ.
   - It is nonzero: two rank-3 projections in 4D cannot have orthogonal ranges, and |2 sin(z/2)| < |z| for z ≠ 0.
   - O T_x = 0 ⇔ O = OΠ. Smeared f_{μν} vanish on gauge directions because the commutators are central.
   - δQ is already O(ε), so only the zeroth-order gauge invariance of O matters. The first-order statement is therefore consistent.
4. **The choice of N is not unique, and this does not matter.** The dressing fixes N only up to the commutant of J^x (4×4 matrix-valued multiplications M_f). That freedom leaves F unchanged but could in principle shift the transverse block. I checked whether a k-independent C (f = e^{iqy}C) can cancel Π(k+q)(n + C)Π(k) over 200 sampled k. The least-squares relative residual is 0.9987: it cannot. Analytically, as k → λk with λ → ∞, n grows without bound while C stays fixed.
5. **1_R(J^x) does not commute with Π.** 1̂_R is entire, and 1̂_R(0) = |R| > 0, so it is nonzero on a dense set. Continuity then forces p_k ∥ p_{k'} for all k', which is false because θ0 is nondegenerate. Verified. The payload words this as "can depend": a possibility, not a computed entropy (item 2 of the directive).
6. **h ∉ ℝw.**
   - ΠQ^hΠ = Π/L for any positive-definite h. I solved P y = Πb by hand, with y = b/L + αu.
   - The mixed block Π/(1−Π) is nonzero.
   - The payload says (ii) "is not established" for this case, and the closer lists "treat the first-order terms for weights not a multiple of w" as untreated. It is not claimed (item 3 of the directive).
7. **h = √ξ w.** ξ⁻¹𝖦_h^*𝖦_h = 𝖦_w^*𝖦_w, and S_{ch} = cS_h gives Y_h = Y_w. Verified.

**Scripts**
- **`verify_292.py`:** rc 0, 38 OK, ALL CHECKS PASS. The output equals the shipped `verify_292.out` apart from timings. Hashes: script `90f5663e…`, output `c6694acc…`.
- **My own script** (`C:/Users/redgi/AppData/Local/Temp/claude/s/392331639496/scratchpad/gk292/gk_check.py`):
  - Settings: ξ ∈ {0.05, 50, 1}; θ0 including (1, 0.01) and (0.02, 3) with an off-block entry.
  - The first-principles δg, δ𝖯 and transverse block all hold. The commutant check is item 4 above.
- **C10 at off-default parameters** (`C:/Users/redgi/AppData/Local/Temp/claude/s/392331639496/scratchpad/gk292/c10_off.py`):
  - With ξ = 0.05 at θ = (1, 0.05), and ξ = 50: the gauge-term contribution to F₀₁ is 4.6e-16 and 1.9e-17, against a rotation term of about 2e-3.
  - The zero is structural, pointwise and not a cancellation: Q₁v₁ = v₁/L₁ and p·v = 0.
- **Is the C10 switch from a⁰ to a² legitimate? Yes.**
  - At ξ = 1 the a⁰ entry is (p₁₀² − p₂₀²)/(L₁L₂), which vanishes when q₁ = 0. That is exactly the first configuration.
  - I confirmed that a² vanishes in the same way at ξ = 1 with q₃ = 0. In that case |Ag| = 0 for both q = (0,0,0.6,0) and q = (0.5,0.2,0,0).
  - So each teeth observable depends on the configuration. The three shipped configurations are all non-degenerate for a²: the third has q₃ = 0 but ξ = 1/3. The switch removes a structural zero, not a real failure, and no identity check is weakened.

**Mechanics**
- `make_payload_r1.py`: rc 0, output byte-identical to `make_payload_r1.out`.
- `payload_kit.py selftest`: SELFTEST PASS, 23 controls fired.
- **My own splice:**
  - SRC `bd6df0d3…` / 6997 B: ASCII, no BOM, no CR.
  - INS = LF→CRLF of the source plus a blank line = `3657846f76ca5f515676e6f71dac37e4bf0c495b` / 7050 B. That is 52 CRLF, 0 bare LF, 0 trailing whitespace, and 434 = 434 backslashes, and it is byte-equal to the shipped file.
  - The full anchor occurs once; the bare `\paragraph{Missing step.}` occurs 9 times.
  - POST = `475b4842d060c3327152dbbce90be1c8f381b57b` / 1648203 B, which equals the spliced file and equals 1641153 + 7050.
  - Joins: the item-205 closer, a blank line, the payload, a blank line, the Missing step.
- **Certificate** (mine, at `C:/Users/redgi/AppData/Local/Temp/claude/s/392331639496/scratchpad/gk292/cert.log`):
  - rc [0,0,0,0]; 0 undefined or multiply-defined references.
  - Overfull hbox: total 0, max 0.000pt. Right margin OK.
  - 664 pages; both probes found once; diff-check control FIRED; CERT PASS.

**Text checks**
- **Emergence:** w = δ is the auxiliary Euclidean contraction of the matrix action, and no metric is made fundamental.
- **Notation:** sans-serif 𝖦_Y does not occur elsewhere in sec:status-A; it occurs only around L7099, in another section. It fits the existing 𝖣, 𝖺, 𝗎, 𝖯 (item 202's 𝖯 = 𝖣_X + ξ⁻¹G_h^*G_h) and avoids both uses of G_h.
- **Labels and citations:** none, and no bib change.
- **No process language.**
- **Closer:** one scoped status sentence ending "close nothing in Problem~A", with no repeated status line.

## Findings
None of the findings is blocking or major. The minor ones below are optional and do not affect the verdict.

- **minor (optional), payload L183.** "weights not a multiple of w in the gauge function are treated in (iii)" sits a little awkwardly next to the closer's "do not … treat the first-order terms for weights not a multiple of w". (iii) does treat the O(ε⁰) statements, so this is not wrong. If the researcher revises anyway: Replace `are treated in (iii)` with `are considered in (iii)`.
- **minor (observation), payload (ii).** "it is fixed by the generator N_χ" holds for the chosen N. N is unique only up to the commutant of J^x. My check (item 4) shows that this freedom cannot remove the transverse block, so the claim stands and no text change is needed.
- **minor (script only), verify_292.py.**
  - The L332 comment ("q has a 2,3-part in every case below") is the real condition only for configurations 1 and 2. Configuration 3 has q₃ = 0 and is nonzero only because ξ = 1/3.
  - The L283 `* 0` is a dead expression.
  - Neither affects any claim.
- **Scope note, for the ledger and for later packages, not for the text.** The A1 no-go excludes cancellation at the operator level and any change, from switching the gauge term, in gauge-invariant two-point functions. It does **not** exclude an accidental cancellation in dF for the replica data of all components. The payload's closer ("do not compute replica traces or entropies for this kernel") already says so. The ledger wording below keeps that tier.

## Scope of what is established
**Established (exact operator and plane-wave identities, formal at k = 0 and k + q = 0):**
- δg = −ξ⁻¹[i ad_χ, 𝖦^*𝖦];
- δ𝖯 = ε[N, 𝖣] − εξ⁻¹[𝓛_s, 𝖦^*𝖦] and its plane-wave matrix;
- Π δQ Π = εΠ[N, Q_x]Π for every first-order change of a gauge term with ε⁰ weights w, at any ξ, with the nonzero value n(1/L_k − 1/L_{k+q})Π(k+q)Π(k);
- gauge-invariant linear functions see only ΠQΠ;
- the factor −z versus n on the blocks involving 1−Π;
- [1_R(J^x), Π] ≠ 0;
- for h ∉ ℝw, the O(ε⁰) statements.

**Conditional:** the first-order reduction. Its inputs are a differentiable F that is invariant under unitaries, as in item 205.

**Unresolved:**
- the replica or entropy effect of either block;
- ghost cut data;
- first order for h ∉ ℝw;
- the Lorentzian section, O(ε²), and regularised kernels.

**Classification.** PROGRAMME-CONDITIONAL sub-lemma plus a bounded no-go for A1. Its exact class is (H1)-(H5):
- (H1) a Gaussian kernel 𝖣_X + ξ⁻¹𝖦^*𝖦;
- (H2) first order in ε;
- (H3) Euclidean section, constant-block base, ε⁰ gauge weights w, any ξ;
- (H4) the item-203 commuting dressing;
- (H5) F invariant under unitaries and differentiable.

Within that class it is exact at the operator level and for gauge-invariant two-point functions, and it says nothing about all-component replica data. It does not cover:
- kernels whose ε⁰ gauge weights are not a multiple of w;
- non-quadratic or nonlocal gauge fixing;
- other dressings;
- kernels built about Y_h rather than X, i.e. 𝖣_{Y_h}. This last case makes the data trivially equal to the constant-block data and discards A, so it is not a promising relaxation.

**Problem A stays OPEN, CRITICAL PATH for the matrix-derived label, PROGRAMME CONDITIONAL.** No label change.

**Open avenues after this no-go, ranked:**
1. **R2: gauge-invariant (electric-centre) region algebra of the dressed cut.** Test whether εΠ[N_χ, Q_x]Π is an edge term there. This transfers directly, it can give positive derivation-grade data, and it also bears on the selection question (see the strategic note).
2. **A2: a commuting dressing whose h-variation is a relabelling plus a boundary-local term.** The criterion is now sharp: the plane-wave factor γ(q,k)(L_k − L_{k+q}) on the transverse block.
3. **Ghost cut data.** At most these can remove the non-transverse part. They cannot touch the residual.
4. **A4: the proper-time L_UV² coefficient of the transverse residual.** This quantifies the residual but cannot remove it.
5. **A3: O(ε²).** Expected to give another no-go.

Further variants of the gauge term (other backgrounds, weights near w, other ξ) are closed by (ii) and should not be proposed.

**Strategic note (advisory).** Items 288/202, 289/203, 291/205 and now 292 constrain the selection/weights route from four sides:
- the measure supplies no selection;
- h enters the dressed cut only through the remainder (𝒥−𝓜)_s;
- that remainder is nonzero on curved edges in the computed class;
- the kernel's gauge term cannot cancel it, and its gauge-invariant part lives in the dressing.

A2 and R2 can still produce positive derivation-grade data. Even at best, though, they would show that the h-dependence is an edge or boundary effect. That would make the selection irrelevant at leading order; it would not derive it. Everywhere in this chain the selection by S_h and its weight requirements remain inputs (items 200 and 202). Meanwhile Problem A's actual Missing step, the identification with H_D or U_ent for the general model, has not been touched by this sub-chain.

The evidence therefore supports sending the **selection input itself** (the Darboux-tuple selection by S_h as the gating input of the cut) to a fundamentality review. The question is whether the region algebra of the cut can be defined gauge-invariantly without any selection; that is the core-level form of R2. Running R2 as a research package and the fundamentality review in tandem looks more efficient than deepening A2, A4 or A3.

## Recommended disposition
Integrate as-is, as ordinal 206.

**Integrator instructions (run alone):**
1. Re-hash `chapters/appH-microscopic-proofs.tex`. It must be `2c3008d8cf21ceca0baf18270c51a83dc8ae6e14` / 1641153 B. If it differs, stop and re-anchor.
2. Use the FULL anchor, which occurs once: `b'\\paragraph{Missing step.}\r\nAn error-controlled identification of the algebraic inclusion generated'` (Problem A's Missing step, PRE L2543). It must be directly preceded by the item-205 closer "…derive the dictionary assumption, and close nothing in Problem~A." and a blank line. The bare `\paragraph{Missing step.}` occurs 9 times; never anchor on it.
3. Splice `proposals/292-a-kernel-gauge-about-Yh/payload_r1.crlf.tex` (sha1 `3657846f76ca5f515676e6f71dac37e4bf0c495b`, 7050 B) with `replace(anchor, INS + anchor, 1)`.
4. Expected POST: `475b4842d060c3327152dbbce90be1c8f381b57b` / 1648203 B, byte-equal to `appH-microscopic-proofs-spliced-r1.tex`. Keep CRLF and no BOM. If appH has moved, splice INS unchanged and check POST size = PRE size + 7050.
5. Run `python scripts/build_check.py`. Expect 0 undefined or multiply-defined references and no Overfull \hbox above 2pt. Then refresh the digest.
6. Touch no status, priority or completion line. Make no bib change. Leave everything uncommitted for the author.

**Ledger wording (ASCII; assert the block ends with \n before appending):**

"206 - 292-a-kernel-gauge-about-Yh (researcher; r1 ACCEPT): appH sec:status-A, new paragraph after item 205, before Problem A's Missing step. Gauge term of the Gaussian kernel taken about the selected tuple Y_h: exact delta g = -xi^-1 [i ad_chi, G^*G], delta P = eps[N_chi, D_x] - eps xi^-1 [L_s, G^*G] (plane-wave factor -z on the gauge term vs n = 2 sin(z/2) - z about X). Exact: the transverse block Pi dQ Pi = eps Pi[N_chi, Q_x] Pi is the same for every first-order change of a gauge term with eps^0 weights w (tuple, gauge function, xi), xi-independent and nonzero, value n(1/L_k - 1/L_{k+q}) Pi(k+q)Pi(k); gauge-invariant linear functions see only Pi Q Pi. Off-transverse blocks: Y_h gauge term enters at first order in derivatives instead of third; 1_R(J^x) does not commute with Pi, so all-component replica data can see them (not computed). h not prop. to w in the gauge function: eps^0 gauge-function change, Pi Q_x Pi unchanged; first order not established (off shell). Bounded no-go for A1 at operator and gauge-invariant two-point level within (H1)-(H5); all-component replica data and ghosts untreated; differentiable, unitarily invariant F as input. PROGRAMME-CONDITIONAL; Problem A remains OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL; no label change. appH PRE 2c3008d8cf21ceca0baf18270c51a83dc8ae6e14 / 1641153 B -> POST 475b4842d060c3327152dbbce90be1c8f381b57b / 1648203 B."

## Corrected snippet
None required. The optional wording for L183 is given under Findings.

Files:
- C:/Users/redgi/Projects/namcg-lab@gpu/proposals/292-a-kernel-gauge-about-Yh/proposal-r1.md
- C:/Users/redgi/Projects/namcg-lab@gpu/proposals/292-a-kernel-gauge-about-Yh/payload_r1.crlf.tex
- C:/Users/redgi/Projects/namcg-lab@gpu/proposals/292-a-kernel-gauge-about-Yh/appH-microscopic-proofs-spliced-r1.tex
- C:/Users/redgi/AppData/Local/Temp/claude/s/392331639496/scratchpad/gk292/gk_check.py
- C:/Users/redgi/AppData/Local/Temp/claude/s/392331639496/scratchpad/gk292/c10_off.py
- C:/Users/redgi/AppData/Local/Temp/claude/s/392331639496/scratchpad/gk292/cert.log
