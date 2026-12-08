VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/1

## Verdict
The mathematics checks out and the splice is clean, but one load-bearing input is not stated in the text. S₂ has many other symmetries that are not inherited from S, and each of them gives an equally good "one-particle space". So 𝔥_P is singled out only by the inherited-symmetry restriction together with the trace form, and the text must say so.

## Source reading
- **Mode:** digest + targeted reads. This is not a full scan.
  - `make_digest --check` printed DIGEST CURRENT, with tree-hash 20d0891f and `dirty-chapters: yes`. The dirty state is item 181, uncommitted and expected.
  - Following CLAUDE.md 3(d) as amended on 2026-10-15, I read the affected passages directly.
- **Why no full scan is needed:** ordinal 106 is not a cadence point; I do not issue a milestone verdict; and the package changes no definition, assumption, scope or status passage.
- **Read in full:**
  - appH L1–230: the ledger label, the Free/Poisson paragraph, the general sector, the rank-4 stationary point, Weyl pairs, trace, local form, the per-order paragraph, and the start of rotation cuts.
  - appH L1090–1333: items 174, 176 and 179, the L1307–1321 requirement, and the Missing step.
  - ch03 L125–199: `eq:Smatrix` and `def:matrix-coords-ext`.
  - ch17 L372–393 and L668–676.
  - reports/ledger.md entries 179 and 181.
  - MILESTONE.md, and every file in the proposal folder that I used.
- **Hashes re-checked:**
  - PRE appH is 933c6dcb…, 1,110,647 B.
  - The bib is 998b517f…, 42,597 B.
  - HEAD is d61f8db.
- No file was unreadable.

## Claim under review
- **Problem A** (appH L15–17, verbatim): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." ch17 L377 gives the same status: "OPEN; CRITICAL PATH for the matrix-derived label".
- **Original target:** the Missing step (appH L1323–1330), an error-controlled identification of the K₀ inclusion with H_D or U_ent.
- **This package's target:** the L1317 requirement, which has three parts:
  1. H_quad;
  2. a G₋-intertwining isometry from H₋ into the fluctuation one-particle space that carries 𝓛 to "the standard subspace";
  3. K₀ restricted to its image.
- **What it claims:** claims 1–8 as summarised in the dispatch: S₂ and 𝖪; the factorization 𝒴; the stabilizer; j_P and 𝔥_P; the intertwiners and 𝓛_P; the vacuum as a restriction; the bounded negative; and the vector dichotomy.

## Checks performed
**Reproduction pack.** I re-ran it in an out-of-repo mirror.
- `s182_sym.py` and `s182_num.py` give ALL PASS, and their outputs are byte-identical to the shipped `.out` files (sha1 092d5081… and 69add476…).
- `make182.py` reproduces INS 946d5387… (12,589 B, 69 CRLF) and POST 505960e4… (1,123,236 B), and prints MAKE182 DONE.
- Discrepancy: the pack says 26 PASS lines, but `s182_sym.out` has 24 PASS lines plus ALL PASS (finding m6).

**Independent re-derivation.** My scripts are in `C:\Users\redgi\AppData\Local\Temp\claude\e183f96696156b12\9cd9332b-cbe9-4fa7-8f0d-ee67449c893c\scratchpad\gk\`.

- **S₂ and 𝖪** (`gk_s2.py`). I derived them by hand from −(1/4g²)Σw_μw_ν Tr(F_μνF_μν), using δF = [X_k,a_l] − [X_l,a_k] + [a_k,a_l] and the cyclic identity Tr([X,a]C) = −Tr(a[X,C]).
  - Numerically, the t² coefficient of S(X+ta), from an exact quartic fit, matches the stated 𝖪 to about 1e-12. I tested N = 3 and 6, the sign patterns (1,1,−1,1), (1,−1,−1,1), (−1,1,1,1) and (1,1,1,−1), and also non-sign weights (2,1,−3,1).
  - Control: flipping the sign of the last term gives a mismatch of 255.
- **Gauge identity.** 𝖪(Du)_k = [eom_k,u] holds for a general configuration (residual 7e-14).
  - At the background, by hand: Σ_l w_l ad_l² E₂ = (w₀−w₁)E₂ and ad_l² E₀ = 0, so eom = (w₁−w₀)ℓ²(0,0,X₂,X₃).
  - Note that w₀ = w₁ is exactly the stationarity condition of appH L150 (finding m5).
- **Feynman gauge.** The middle term equals −(1/2g²)‖Σw_l[X_l,a_l]‖²_HS (numerical residual 9e-15), so adding the gauge term removes it. The ghost operator is Σw_l ad_l², the linearized variation of the gauge function.
- **Zero modes.** [X₂,·] multiplies the kernel by −ℓ(ζ₁−ζ₁′), which vanishes only on a null set, so the gauge map is injective on HS. Constant shifts and label rotations are zero directions (orbits of stationary points), and they are not HS.
- **𝒴** (`gk_fact.py`; I also did the algebra by hand).
  - The kernel of π(g)Aπ(g)* is |a|² e^{iRe b̄(ζ−ζ′)} A(aζ,aζ′). Since q is invariant under complex a, this gives 𝒴(π(g)ψ⊗h). Numerically, with complex a (rotation plus dilation) and b ≠ 0, the error is 4e-16. A 1/|κ|² control fails (8e-2).
  - Unitarity: (ζ,ζ′) ↦ (κ,q) is a bijection off κ = 0, and d²ζ′ = |κ|²d²q.
  - [X_k,·] ↔ X_k⊗1 follows by differentiating the group intertwining, since all four generators lie in G_π.
  - Under the adjoint, κ → −κ and q → −1−q (error 1e-17).
  - Re q > −½ ⇔ |ζ| > |ζ′|, with 0 mismatches in 10⁴ samples.
  - Controls: Heisenberg fails, since ad x and ad p commute while x and p do not. Fuzzy su(2) fails, since the adjoint action contains the trivial representation.
- **Stabilizer** (by hand).
  - The brackets force c₂ = c₃ = 0, because [X₀,X₂] = iℓX₂. They also force R to be an automorphism up to sign.
  - The identity component of Aut is Inn = Ad(G_π), because all derivations are inner.
  - The W-cross terms W(Ad(b,·)E₀, E_{2,3}) force b = 0, and the Lorentzian (2,3) block forces a = ±1. The script's M^T W M confirms both.
  - With R = id, the commutant of ζ is L^∞, and the shift equations give u = c r^{iα} e^{iβφ} with β ∈ ℤ, so β is discrete. The identity component is therefore {Ad h_P^{it}}. The argument is complete for the stated class.
- **"No element of G₋ is a symmetry of S₂"** (`gk_topsym.py`). I used a different method from the researcher's: the PBW top-degree symbol of −[E_y,Q] + mᵀQ + Qm = 2λQ, which is a necessary condition, solved over (γ, m ∈ gl(4), λ).
  - For both Lorentzian placements, the only solution is γ = 0 and m = λ·1.
  - For w = (1,1,1,1), the only solution is γ₁ = m₃₂ = −m₂₃, the E₁ rotation, which acts as a positive control.
  - So label compensation and rescaling cannot rescue G₋. Adding 1⊗B on 𝔎 only shifts λ.
- **j_P.**
  - Uniqueness: the +i eigenspace lies in Π₊. The adjoint C is antilinear and commutes with the flow, so it reverses the sign of the generator. Then E₊ ⊕ E₋ = HS gives E₊ = Π₊. This is the standard argument.
  - The generator, ln(|1+q|/|q|), vanishes only on Re q = −½.
  - j_P commutes with 𝖪, the gauge map, the ghosts and π⊗1, because the flow acts on 𝔎 only.
  - The map a ↦ √2 Π_> a is isometric for Hermitian a.
- **Intertwiners.**
  - G_π: Schur.
  - G₋: commuting with L^∞(ζ), which the translations b ∈ ℂ generate, gives T ψ = ψ t(ζ). Dilation covariance with a > 0 gives t = h_υ. The classification is correct.
- **𝓛_P.**
  - It is the tensor product of standard subspaces, with Δ = Δ_{𝓛_H}⊗1 and J = J_H⊗conj.
  - Regularity comes from item 179's 𝒪 inclusion tensored with 𝔎_ℝ, and the result is cyclic.
  - The intersection: for real h, (1⊗⟨h|) maps 𝓛_P into 𝓛_H, and 𝓛_H ∩ H₋ = 𝓛 because π(0,−1)𝓛 ⊂ H₊.
  - The MN Thm 3.1 hypotheses hold for both G_π and G₋, with a trivial kernel.
- **Vacuum.** Γ of an isometry, by functoriality. It is correct, but it is automatic once any isometry exists (see Scope).
- **Bounded negative.**
  - Ad 𝒰_a ↔ e^{−iaX₂/ℓ}⊗1, and ζ₁ ranges over ℝ, so the spectrum is ℝ.
  - Incompatibility: by the uniqueness lemma, any such J equals j_P, which contradicts the spectrum ℝ.
  - The translation structure, i·sign(ζ₁−ζ₁′), commutes with G₋ (a > 0) and with the flow.
- **Vector dichotomy.** The compensating matrix diag(1,1,a,a) for a dilation has real eigenvalue a ≠ 1, so it is unitary for no inner product on ℂ⁴. The payload states this only for the two natural actions, and that scope is correct.
  - For the scalar X^I (I ≥ 4) at X^I = 0, the background stays stationary and S₂ = Tr(aΣw_l ad_l² a)/2g², by hand.
- **Splice** (`gk_splice.py`, using raw-byte constants).
  - The two-line anchor occurs once in PRE and once in POST.
  - replace(anchor, INS+anchor, 1) == POST, with delta 12,589 = |INS|.
  - The payload is all ASCII, with 0 control bytes and no bare CR or LF.
  - Backslashes: 862 in src and 862 in INS. Every macro family survived; the one "frac" without a backslash belongs to `\tfrac`.
  - The join is a blank line after the item-179 closer, and the payload ends with a blank line before `\paragraph{Missing step.}`.
- **Tooling.**
  - `payload_kit selftest` gives SELFTEST PASS, with 23 controls fired.
  - My own out-of-repo certificate over the current tree, with item 181 present, gives rc [0,0,0,0], 0 undefined, 0 multiply defined, 0 Overfull hbox, 515 pages, probe 1, diff-check clean with its control fired, and CERT PASS.
  - `git status` is unchanged afterwards.
- **Citations.** The only one is MorinelliNeeb2023Euler. It is already in the bib and was citecheck VERIFIED and read in item 179. I did not re-fetch it this round. Its use here (Thm 3.1 with the Remark 3.2 form of (b)) is the same as in item 179.
- **Wording.** There is no process language and only one closing status sentence. The refs `eq:Smatrix`, `def:matrix-coords-ext`, `def:rhoD` and `def:Uent` all exist. There is no new label.

## Findings
1. **Major — the one-particle space is not singled out by S₂ (payload L31–L49, scope sentences L66–L67).**
   - **What is missing:** S₂, the gauge map, the ghosts and Ad π(G_π) also commute with 𝒴(1⊗V)𝒴* for every unitary V of 𝔎 that commutes with h ↦ h̄(−1−·).
   - **Example:** V_s = multiplication by e^{is Im 𝗊}. It is orthogonal on the Hermitian fluctuations, because Im(−1−q) = −Im q, and its generator has a null kernel. Its unique positive complex structure gives 𝒴(H⊗L²(Im 𝗊 > 0)). That space has every P3 property: it commutes with 𝖪, the gauge map and the ghosts, carries π⊗1, has the Schur and G₋ intertwiners, admits an 𝓛_P-type subspace, and contains the Fock vacuum as a restriction.
   - **Consequence:** the properties "j_P commutes with 𝖪, the gauge map, the ghosts and π" are automatic from the factorization. They do not discriminate j_P. Only the inherited-from-S restriction selects it.
   - **Also unstated:** the Weyl symplectic form is Im⟨·,·⟩ of 𝔥_P, which is built from the trace form and j_P and is not supplied by S₂. And S₂ is not the H_quad that L1317 asks for.
   - **Why it matters:** this is a load-bearing input. The proposal lists it as one, but the payload does not, and the proposal's milestone section overstates it ("supplies H_quad", "dynamically selected").
   - **Required action:** add the sentences in the Corrected snippet. No new mathematics is needed.
2. **Minor — notation (L41–L57).** 𝔥_P (the space) sits next to h_P, the Plancherel density of L1114. The letter h also stands for vectors of H₋ in 𝒱(h) (L1185–L1191) and for h_υ. 𝖪 is also used for the kinetic tensor 𝖪^{μν} elsewhere in appH (L3366, L4337).
   - Required: rename 𝔥_P, for example to 𝔥_fl, and the unit vectors h ∈ 𝔎, for example to 𝖾 and 𝖾_υ.
   - Recommended: rename 𝖪.
3. **Minor — L31 reads as a universal statement.** "The transformations … that preserve the action and fix the background act by …" sounds like a classification of all symmetries of S. Required: change it to "Among the transformations X_k ↦ R_k^l U X_l U* + c_k (…), those that fix the background act on the fluctuations by …".
4. **Minor — a skipped step at L34.** State that the brackets force c₂ = c₃ = 0 before "commutes with X₂ and X₃". Translations in ζ shift X₂ by a constant, so this step is not vacuous.
5. **Minor — L11.** w₀ = w₁ is the stationarity condition of appH L150 itself. Say "because the point is stationary (w₀ = w₁)" so that the w₀ ≠ w₁ control is not read as an independent test.
6. **Minor — records.**
   - Reproduction pack: correct "26 PASS lines" to 24 PASS lines plus ALL PASS.
   - The proposal's summary claim 8 ("no unitary gauge-compatible G₋ action") is broader than what the payload proves. The ledger should record the scoped dichotomy (the two natural actions; inner products on ℂ⁴).
   - The ledger should also record that the paragraph supersedes the H versus End(H) remarks at L1246 and L1316 up to the multiplicity 𝔎. Recommended: add one clause in the payload pointing back to them.

## Scope of what is established
- **Exact (DERIVED within the stated class):**
  - S₂ and 𝖪 for every configuration;
  - the gauge identity, the Feynman-gauge form, the ghost operator, and injectivity of the gauge map on HS;
  - 𝒴 unitary, intertwining Ad π(g) ↔ π(g)⊗1 and ad X_k ↔ X_k⊗1, and the adjoint map;
  - the stabilizer of the class X ↦ RUXU* + c fixing the background: its identity component is the Plancherel flow, with E₁ rotations added in the Euclidean case;
  - the infinitesimal non-symmetry of all of g₋, even with label compensation and rescaling;
  - uniqueness of j_P for the flow;
  - the G_π and G₋ intertwiner classification;
  - 𝓛_P standard and regular, so MN Thm 3.1 applies on 𝔥_P (conditional on the cited theorem);
  - the bounded negative and the scoped vector dichotomy.
- **Within that class, the negative results are:** a symmetric translation spectrum on 𝔥_P, and no complex structure making both the flow and the translations positive.
- **Inputs, not derived:**
  - the inherited-symmetry class (finding 1);
  - the trace form as the real inner product, and the symplectic form derived from it;
  - the choices of h, h_υ and 𝔎_ℝ;
  - "positive" relative to a spatial x₀ translation;
  - the scalar-field reading.
- **By construction, not tested:**
  - 𝓛_P ⊇ 𝒴(𝓛⊗h), since 𝓛_P is defined as 𝓛_H⊗𝔎_ℝ;
  - the vacuum being a restriction, which holds by functoriality for any isometry.
- **Genuinely falsifiable and non-tautological** (this answers adversary-P A1, A2 and A7):
  - the factorization, whose Moyal and fuzzy controls fire;
  - the stabilizer, which could have contained G₋ and whose Euclidean E₁ control fires;
  - the translation-spectrum negative.
- **Still OPEN:**
  - H_quad, as a Hamiltonian;
  - K₀ at noncentral Θ;
  - the vacuum from the matrix integral;
  - H_D and U_ent;
  - the dictionary assumption.
- **Labels:** Problem A remains "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." This is a PROGRAMME-CONDITIONAL sub-lemma.
- **Milestone judgement:** not a milestone. M1 is not met: the package supplies a conditional, input-dependent part of the L1317 requirement, not the Missing step and not K₀. It is not a BREAKTHROUGH, and it proposes no label change. No full scan is required.
- **Open avenues, ranked:**
  1. K₀'s one-particle operator on 𝒴(H₋⊗h), which needs K₀ at operator-valued Θ.
  2. A matrix-integral weight about this point that selects j_P, or some other j_V. This would replace input (a).
  3. A gauge-invariant vector sector carrying a unitary G₋ action. This relaxes the two-action scope of the dichotomy.
  4. Matrix data that select h_υ and 𝔎_ℝ.

## Recommended disposition
Revise. Round r2 should apply finding 1 and the required minors (2, 3 and 4; 5 is recommended), then regenerate INS and POST from PRE appH 933c6dcb66bcb2906917f98bc5a52d4cb315f2b0 with the same two-line anchor, and re-certify. The bib is unchanged. Do not integrate r1, whose INS is 946d5387… and POST is 505960e4….

## Corrected snippet
These add no new mathematics or assumptions; they only state existing inputs.

After payload L49 ("…unitarily and with trivial kernel."), insert:

```latex
The same holds for \(\mathcal Y(1\otimes V)\mathcal Y^*\) for every unitary \(V\) of \(\mathfrak K\) that commutes with \(h\mapsto\bar h(-1-\cdot)\), such as multiplication by \(e^{\mathrm is\operatorname{Im}\mathsf q}\); these leave \(S_2\) invariant but are not of the class above, and their positive complex structures give other one-particle spaces with the properties stated here, so \(\mathsf j_{\mathrm P}\) is selected only by requiring a symmetry of the action that fixes the background.
```

In payload L66, after "…a spatial coordinate for the time index on \(E_2\) or \(E_3\).", insert:

```latex
The symplectic form of the Weyl operators is the imaginary part of the inner product of \(\mathfrak h_{\mathrm P}\), fixed by the trace form and \(\mathsf j_{\mathrm P}\), not by \(S_2\), and \(S_2\) is not the Hamiltonian \(H_{\mathrm{quad}}\) of the preceding paragraph.
```

If 𝔥_P and h are renamed under finding 2, apply the new names here as well.
