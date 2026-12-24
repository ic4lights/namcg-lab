VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M2 | FLAGS: RESEARCHER-DECISION | PROGRESS: first | OPEN: 0/3

## Verdict
The mathematics holds within its stated hypotheses and both scripts reproduce exactly, at default and off-default settings. Three things need rewording before this goes into the ledger as a verified no-go: (1) the coverage claim for Gauss-law and two-loop terms is a consequence of the locality hypothesis H_loc, and must say so; (2) "not an allowed variation as defined" is presented as a fact, but the source text is ambiguous; (3) the structural question is posed without saying that option 1 imports Jacobson's hypothesis and that option 2, as worded, assumes what it should derive.

## Source reading
**Coverage: digest plus targeted reads. Not a full scan.** A full scan is not needed: there is no payload, nothing changes in `chapters/`, and no integration ordinal is consumed. If the structural route is taken up, its package will need the 3(c) full scan.
- `make_digest.py --check` printed DIGEST CURRENT. The tree is dirty from the accepted items 266–270, as expected. I re-hashed the live files and they match the proposal:
  - appH `c1a420e0…`
  - ch06 `d56f4bf7…`
  - ch17 `76e2d8bf…`
- Read in full:
  - appH L2199–2323: the Problem B entry, the criterion and the counted family.
  - appH L3481–3767: the item-264 cut, item 265, item 266 and item 270.
  - ch06 L40–339, including ass:EE, eq:HD-boost, eq:first-law, the remainder paragraph, eq:first-law-zero, L296–303 and def:allowed.
  - ch06 L420–456 (prop:ward).
  - ch07 L250–275 (lem:arbitrary) and L455–467 (prop:mT-onshell caveat).
  - ch17 L119–137, L668–678 and L700–710.
  - review-266-r2, review-270-r3, and the item-270 proposals (grepped).
  - MILESTONE.md.
- No file was unreadable.

## Claim under review
**Claim.**
- (A) Covariance changes that stay on the vacuum map cannot supply the order-Λ² compensator −(4π/15)ℓ⁴c δ𝔖_nn. These are the Lemma V vertex response, two-loop vertices, U(N) singlet projection, and Gauss-law edge/centre terms. They reduce to item 270's isotropic no-go or to its relaxation 3.
- (B) Excitations off the map can balance only with a (ΛL)² enhancement. That balance is the Jacobson linearised Einstein equation (Proposition E), and the needed excitation is not an allowed variation. This is a STRUCTURAL stop, with no payload.

**Original target.** appH L2225–2234: derive δS_D = 0 for allowed fixed-volume variations from the microscopic dynamics, together with the area term and its relation to the emergent metric.

**Status, verbatim from appH L2203–2205:** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived." ch17 L123 reads "CRITICAL PATH; OPEN." The critical-path set re-derived from ch17 and the ledger is A, B, C, D1, E, F, G-derived, N, with no discrepancy.

## Checks performed
**Reproduction pack.** Both scripts exited 0. Outputs are identical to the recorded `_out.txt` files after stripping CR.
- Script sha1s match the proposal:
  - `vertex_split.py` 306c6d2f…
  - `power_counting.py` fca702c1…
  - outputs aad23fe2… and b198557c…
- V1: rel 1.1e-9 to 2.7e-9; control spread 0.0; tooth 1.795e-1.
- V2: λ = 0 controls are about 4e-12; the ratio dS/dJ/λ row matches; slope 1.003.
- Power counting: exponents 1.038 and 0.034; T-even control 0.0.

**Off-default runs** (scratch copies outside the repository):
- V1 with seed 9137, N = 26, k = 11, β = 3.7, background amplitude 0.2: rel ≤ 1.1e-7.
  - The first attempt at amplitude 0.4 hit a non-positive Hessian. That is a domain limit of the test, not a failure of the claim.
- V1 with seed 5, N = 16, k = 3: rel ≤ 1.7e-9.
- V2 with J₀ = 0.9, k = 0.55: controls are about 1e-11 and the slope is 0.982.
- V2 with J₀ = 0.3, k = −0.2: the slope is 1.019 and the sign of dS/dJ flips. The claim holds either way.
- Power counting, both proposed teeth fire:
  - disc region: dS_UV is about 1e-8 (zero, as C4 symmetry requires);
  - F and G supported inside D: dS_IR is about 1e-10 (zero for a local unitary).

**Independent re-derivation:**
- Lemma V is correct. A Gaussian entropy depends only on the covariance, and the covariance depends on X̄ only through the gauge-fixed Hessian, so the chain rule gives ½Tr(h DΓ[δH]).
- The consequence is item 266's candidate (i) restated: the whole vacuum-family δS_D, including the first-law term, is c δA at order Λ², so the compensator must lie off the map. Correct.
- Purity makes c(ω, N) = c(ω, −N), given that the commutant is the complement algebra. Correct.
- Proposition E:
  - (C) holding for all unit u fixes the symmetric tensor, because the products u⊗u span all symmetric tensors.
  - On 𝔍 = 0, 𝔖 = Ein(G) (appH L3599–3605) gives 8πG_eff = 2π/c, so c = 1/(4G_eff).
  - Conservation follows from the Bianchi identity.
  - The algebra checks out. It is Jacobson's equivalence and adds nothing beyond it.
- T-even squeeze: for a real state with real symmetric Q and real K, ⟨[Q, K]⟩ = 2i Im⟨QK⟩ = 0. Correct.

**Citations, abstract level only:**
- arXiv:1312.1183 (Casini, Huerta, Rosabal) exists. Its abstract says ambiguities are local on the boundary, with the qualifier "in the continuum limit".
- arXiv:1506.05792 (Donnelly and Wall, PRD 94, 104053) exists and contains the quoted contact-term sentence. Its setting is Maxwell theory.
- The extension of either to U(N) matrix edge sectors is not supported by them, and I have not independently verified it.

**Not applicable.** No kit, certificate or Overfull check applies, because there is no payload.

## Findings
**F1. Major. Corollary T, Lemma G, claims 5–6 and the headline (A).**
- *Finding.* The reduction "two-loop, singlet projection and edge terms enter only through ∫c_tot(ω, N) dA" follows directly from H_loc: if the Λ² entropy is assumed to be a pointwise local functional, every contribution is one. It is a correct bookkeeping, not a result about those mechanisms. The load-bearing premises are H_loc at all loop orders, the Poisson limit, and purity with commutant equal to the complement algebra.
- *What lies outside them.* Contributions that are not pointwise:
  - non-planar, UV/IR-mixing contributions at loop level, which are generic in matrix and noncommutative theories and are the sector the IKKT literature ties to induced gravity (field context, not independently verified here);
  - θ-scaled derivative terms when Λ²θ ≫ 1;
  - a matrix subsystem that does not factorise;
  - the non-abelian matrix edge sector, which CHR (a continuum-limit statement) and Donnelly–Wall (Maxwell) do not establish.
- *Overstated test.* "This is the content of Corollary T in a model where it can be computed exactly" (§2) overstates V2. V2 has no Λ and no area term; it tests only the on-map structure and the loop ordering.
- *Required action.* Record (A) as: conditional on H_loc (all loop orders), the Poisson limit with θ-scaled derivative terms dropped, purity with commutant = complement, and the CHR/DW edge-locality extrapolation. Name the excluded non-local and UV/IR-mixing sector. Remove the V2 sentence.

**F2. Major. §5 and claim 10, "not an allowed variation as defined".**
- *Finding.* The source is ambiguous, and the proposal reads it one way.
  - Ambiguous: ass:EE's "preserve the local vacuum character of ρ" (ch06 L81–82) is Jacobson-type wording, and the Case-2 excitation is Hadamard by construction.
  - "Not first order uniformly in Λ" does not exclude a first-order variation at fixed Λ; a Λ² coefficient is still first order.
  - ch07 L458–464 (the item-269 text) already says "first-order variations of the state give variations of the kind used here". The proposal did not read this.
  - Supporting the exclusion: "Let ρ be the vacuum state" (L72–73); "Stationarity is therefore a property of ρ, not an extra thermodynamic axiom" (L42–46); "functionals of the same fluctuation δΦ" (L301–303, which the proposal cites as L292–295); and ch17 L127–129, "without importing Jacobson's hypothesis".
- *Required action.* Restate claim 10 as: "excluded under the reading fixed by ch06 L42–46 and L301–303 and ch17 L127–129. The 'local vacuum character' wording alone does not exclude it." Cite ch07 L458–464.

**F3. Major. Posing of the structural question.**
- *Option 1 (ass:EE as an equation on pairs).*
  - It imports Jacobson's hypothesis, which ch17 L127–129 requires B to do without. ass:EE stays an assumption, so ch17 L706 ("B is a lemma") cannot be met. It cannot move B toward DERIVED. Proposition E is then Jacobson's derivation transplanted to the emergent metric: an output of a postulate, which is closure by assumption if presented as deriving B.
  - It also puts at risk the leverage of prop:ward and Theorem mT (ch06 L301–303, L452–455). An independent excitation could absorb any residual, including an m_T term, unless it is constrained. So positive impact is not shown.
  - It keeps spacetime emergent.
- *Option 2 as worded (restrict def:allowed to δ𝔖_uu = 0).*
  - On 𝔍 = 0 this imposes δEin(G)_uu = 0, the linearised vacuum Einstein-type condition, as an admissibility condition. That is closure by assumption for the full-GR route.
  - It would also have to be reconciled with lem:arbitrary (ch07 L259–265).
  - The non-circular version is restriction to solutions of a derived, loop-corrected background equation. That is H4: within the core and not structural. Item 265 already shows the tree-level equation does not give δ𝔖 = 0.
- *Classification.* This is STRUCTURAL (a core definition and assumption), routed to the fundamentality agent. As posed, it is not within the pre-approved envelope (M5): option 2 is circular and option 1's impact is unshown.
- *Required action.* Rewrite the "Author decision needed" section with these points. Rank H4 ahead of any structural reading.

**F4. Minor. Lemma V's definition of V₃.**
In background gauge, the gauge-fixing term Σ[X̄_μ, a^μ] and the ghost operator also depend on X̄. DΓ must be the derivative of the full gauge-fixed Hessian. The content is unchanged.

**F5. Minor. V1 is a mechanics check.**
`S_of` uses only the covariance, so displacement invariance is built in rather than tested. The g = λ = 0 control is trivially constant because K does not depend on φ. Describe V1 as a check of the Gaussian first law and of chain-rule consistency.

**F6. Minor. Citations.**
- "Item 270 already lists isotropic Gauss-law edge count" cites proposal-270-r1. Cite the accepted class instead (appH L3720–3721 and L3761–3765; review-270-r3). An isotropic count that depends only on the value of ω does fall inside that class.
- Add CHR's continuum-limit qualifier and DW's Maxwell scope.

## Scope of what is established
**Established (exact or elementary):**
- Lemma V at Gaussian order, with F4 applied.
- Claim 11 (T-even squeezes give first-order δS_D = 0 on a real vacuum).
- Proposition E as an algebraic equivalence.
- The model results of V2.

**Bounded no-go (M2), PROGRAMME-CONDITIONAL.** Class:
- item 265's H1–H8 with the two-jet qualifier;
- H_loc at all loop orders;
- the Poisson limit with θ-scaled derivative terms dropped;
- a pure global state with commutant = complement;
- the item-264 cut taken as the ass:EE vacuum (an input);
- the item-270 prescriptions;
- order Λ² and the Euclidean section.

Within this class, covariance changes that stay on the vacuum map cannot supply the compensator unless the total density c_tot is orientation-dependent, which is item 270's relaxation 3 and remains open. These changes are the one-loop vertex response, two-loop and higher vertices, singlet projection, and local edge/centre densities. The order-Λ² limitation for Hadamard off-map excitations (Lemma S) is power counting with a lattice illustration, not a proof.

**Not established.** No compensator; ass:EE is not derived. Problem B stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label change; not a breakthrough.

**Open relaxations, ranked:**
1. **H4:** a loop-corrected background equation at order Λ² whose Einstein coefficient matches c. This is the non-circular form of option 2. F-gated, within the core.
2. **Orientation-dependent c_tot(ω, N)** (item 270 relaxation 3). Script the l ≥ 3 argument and the completeness of the basis.
3. **Non-pointwise (UV/IR-mixing, non-planar) loop contributions** in the matrix model. These are outside H_loc and therefore not covered here; the hypothesis to relax is H_loc.
4. **Replica selection at (6,2)**, where c^sm = 0 and c₂ becomes leading (F-coupled).
5. **The Lorentzian sign** (E-gated).
6. **Option 1 as a STRUCTURAL package** from the fundamentality agent. It must handle the ch06/ch07 leverage and state that it does not make B a lemma. Lowest priority.

## Recommended disposition
Revise and record in the ledger only; nothing to integrate.
- The researcher, or the orchestrator's ledger text if it adopts the wording below verbatim, must apply F1–F3. F4–F6 are recommended.
- **RESEARCHER-DECISION.** Choose the next route:
  - (a) H4 within the core (recommended);
  - (b) relaxation 2;
  - (c) send option 1 to the fundamentality agent, with a full scan and ch07 analysis.
- No AUTHOR-DECISION is needed now: nothing changes a label, and nothing structural is proposed in this package.

## Corrected snippet
This is ledger wording, not manuscript text, and adds no new assumptions:

"271 (B): bounded no-go, M2, PROGRAMME-CONDITIONAL.
- Class: item-265 H1–H8 with the two-jet qualifier; H_loc at all loop orders; the Poisson limit with θ-scaled derivative terms dropped; a pure global state with commutant = complement; the item-264 cut as the ass:EE vacuum (input); the item-270 prescriptions; order Λ²; the Euclidean section.
- Result: vacuum-map covariance changes (the vertex response, i.e. item 265's defect itself; higher loops; singlet projection; local edge densities) reduce to item 270's isotropic class or its relaxation 3.
- Not covered: non-local or UV/IR-mixing loop terms; non-abelian matrix edge sectors (CHR/DW are continuum and Maxwell results).
- Off-map Hadamard excitations: power counting only.
- The Jacobson pair reading imports Jacobson's hypothesis (ch17 L127–129) and does not make B a lemma. Restricting to δ𝔖 = 0 is circular; its non-circular form is H4.
- B remains OPEN."

**Relevant files**
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\271-b-covariance-change\proposal-r1.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\271-b-covariance-change\vertex_split.py`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\271-b-covariance-change\power_counting.py`
- My off-default copies and outputs: `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\r271\`
