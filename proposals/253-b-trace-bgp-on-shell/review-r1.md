VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/3

## Verdict
The central identity holds. Every equality in E3 and E4 checks out exactly, by hand and by an independent numerical construction. The payload needs three fixes before it can be accepted. Its Fisher-type definiteness claim is false unless A(X) is positive definite and the sector weights are positive. Its "degree ≤ 2" premise covers a matter term that the manuscript records as unspecified. Its "one-loop shell" is not the gauge-fixed theory's shell under any weighting that the manuscript treats as an entropy.

## Source reading
- **Mode:** digest + targeted reads. `make_digest.py --check` printed DIGEST CURRENT. The tree is dirty only from the uncommitted item-252 integration.
- **Working tree:** live `chapters/appH-microscopic-proofs.tex` has sha1 0dc6d437…, which equals the PRE pin. I read the working-tree file directly.
- **Read in full:**
  - appH L2196-2451: the Problem B entry, the missing step, the items 246/247/252 paragraphs and the anchor.
  - appH L3154-3165: the Schwinger–Dyson (SD) insertion paragraph.
  - appH L2896-2898: Euclidean section and the sector conventions.
  - appH L4809: S_matter is "a symbolic placeholder that has never been specified".
  - appH L1330-1334: finite-N ghost operator.
  - ch03 L110-175: eq:Smatrix, plus def:matrix-coords-ext (indices contracted with η).
  - ch06 L66-82: ass:EE.
  - ch17 L650-712.
  - Ledger ## 252 with its erratum.
  - review-252-r3 "Ranked open relaxations".
  - The full reproduction pack.
- **Full scan:** not required. This is a pure conditional insertion with no change to any definition, assumption, scope or status passage, so 3(c) is not triggered. The 3(a) rotation is discharged; the next one is due at 172. No unreadable files.

## Claim under review
**Claim.** Take the normalised Gaussian conical-contact class at finite N, about a background X, with background gauge fixing. Assume the tip operator is carried by a fixed displacement u, P = DA(X)[u]. Then:
- S_D = −2DΓ1[u].
- ∂_ε S_D = Tr(G1BG1P) − Tr(G1D²A[δX,u]) = −2D²Γ1[δX,u].
- On the linearised one-loop shell: ∂_ε S_D = 2D²S[δX,u] − 2⟨δJ,u⟩. The response vanishes when δJ = 0 and u is a tree zero mode.
- Tree-carried cover: S_D = −2⟨J,u⟩.
- Fixed-P companion: in ξ = (X, X⊗X), the term is a Fisher form with no null direction that has B ≠ 0.

**Original target.** Problem B missing step (appH L2225-2234): derive δS_D = 0 for the allowed fixed-volume variations, together with the area term, without presupposing the emergent metric. ch17 sequence item 5 and completion item 2 restate this.

**Ledger label, verbatim (appH L2203-2205):** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."

## Checks performed
- **Hand re-derivation (directly verified).**
  - Normalisation: ln Z_n = n ln Z_1 − ½(1/n − n)Tr(G1P) + O((1/n − n)²), so S_D = −∂_n ln Tr ρ^n|₁ = −Tr(G1P).
  - DΓ1[u] = ½Tr(A⁻¹DA[u]), so S_D = −2DΓ1[u].
  - With P(ε) = DA[u] + εD²A[δX,u], d/dε(−Tr A⁻¹P) = Tr(GBGP) − Tr(G D²A[δX,u]).
  - D²Γ1[δX,u] = −½Tr(GBGP) + ½Tr(G D²A). So E3 holds exactly.
  - E3 holds for any smooth A. Degree ≤ 2 is used only for "D²A is X-independent" and for the affine-in-ξ statement.
  - E4 is the linearisation D²S + D²Γ1 = ⟨δJ,·⟩ paired with u.
  - Tree-carried cover: (1 − n∂_n)(1/n − n)|₁ = 2, so the extra term is −2DS[u] and S_D = −2⟨J,u⟩. The signs agree with item 252.
  - E5: for A = L(ξ) affine, D²_ξΓ1[η,ζ] = −½Tr(G L₀η G L₀ζ). This is correct.
- **Independent numerics (my own script, different method).** Script: `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk\gk253b.py`, seed 777. Run at N=2; N=3 (gk253b.py, N=3) was not run to completion for runtime, so N=3 and N=4 rest on the researcher's verify253 (T3 at N=2,3,4; T5 at N=2,3).
  - Operators are built directly from the action by exact polynomial stencils, not from the hand-written Hessian. The action has the η-contracted quartic term, a totally antisymmetric cubic C, and the background gauge-fixing term −(1/2g²)Tr([X^μ,a_μ])².
  - Settings: Euclidean and Lorentzian η, off-default g² of 0.7 and 1.9, m² of 0.3, 0.5 and 40.
  - Results:
    - Third differences are 1e-11 to 1e-14 and second differences are O(10), so degree ≤ 2 holds for the connection and scalar operators, including under Lorentzian contraction.
    - The E3 formula, a Richardson finite difference of S_D, and −2× the mixed Hessian of ½ln det agree to 1e-8 in every case, including indefinite and Lorentzian A.
  - **Counterexample to E5 as worded.**
    - Euclidean connection operator with m² = 0.3: A has eigenvalues in [−7.5, 35.4], and Tr(GBGB) < 0 for 7 of 20 directions B = DA[w] (minimum −44.4).
    - Lorentzian scalar operator: 3 of 20 negative.
    - With A positive definite (m² = 40): 0 of 20 negative.
- **Reproduction pack.**
  - `verify253.py`: rc 0, "ALL CHECKS PASSED (97 checks, 27 controls fired)". Output is byte-identical to `verify253_output.txt` after EOL normalisation.
  - The key invariants match: T5 sourceless dS of −5.89e-10 and −1.17e-10; teeth of 0.856, 0.708, −8.33 and −0.752; rank of DA 12 out of 136.
  - The controls have teeth. Note that verify253's `ensure_pd` forces positive-definite operators, which is why T4 never saw the sign failure.
- **Kit and generator.**
  - `payload_kit.py selftest`: SELFTEST PASS, 23 controls.
  - Generator: PRE 0dc6d437… / 1,410,190 B; INS 91c0f269… / 4,230 B with 58 CRLF; POST 9bf2fa44… / 1,414,420 B. Slicing match, all extra controls fired, files rewritten byte-identical.
  - Certificate, re-run out of repo: rc [0,0,0,0], 0 undefined, 0 multiply defined, Overfull 0 (max 0.000pt), 593 pages, probes 1 and 2, diff --check control FIRED, CERT PASS.
- **Payload mechanics.**
  - CRLF only: 58 CR, 58 LF, 58 CRLF. No BOM.
  - Anchor `\paragraph{The interface-deformed cone operator (model classification; not closure).}` occurs exactly once, at L2448.
  - The spliced file equals pre[:i] + payload + pre[i:].
  - Labels eq:Smatrix (ch03) and ass:EE (ch06:71) exist. No new label, no cite, no bib change.
  - The status line is byte-intact.
- **Literature.** The payload cites nothing. Lewkowycz–Maldacena is used in the proposal only as a structural template and was not independently verified.

## Findings
1. **Major. Location:** payload, second paragraph ("that Hessian takes the value −½Tr(G1BG1B)<0 on the direction of every deformation with B≠0"), and the regulator clause ("…to be invertible").
   - **Finding:** the strict sign holds only for positive definite A(X), and for one sector or positive weights.
   - **Reason:**
     - The payload requires only invertibility and does not state the Euclidean section, while eq:Smatrix contracts indices with Lorentzian η (def:matrix-coords-ext).
     - Counterexamples above: an indefinite Euclidean connection operator, and the Lorentzian scalar operator.
     - The scope sentence "a sum of sectors with Γ1 and S_D weighted alike" also admits ghost weight −2, for which the proposal itself (E5) makes no claim.
   - **Required action:** restrict the sign statement and its consequence to positive definite A(X), the Euclidean section η = δ, and one sector or positive weights. Replace the undefined "shell of Γ1 in the variables ξ" with "null direction of that Hessian". See the snippet.
2. **Major. Location:** payload, first paragraph ("The bosonic action is a polynomial of degree four in the matrices, so the operators of the scalar … sectors are polynomials of degree at most two").
   - **Finding:** eq:Smatrix contains S_matter(Ψ, X̂), which appH L4809 records as an unspecified placeholder. Its X-degree is not given.
   - **Reason:** E1 holds for the Yang–Mills and cubic terms, for the connection and ghost operators, and for a scalar entering only through commutators (Σ_μ[X^μ,[X^μ,·]], cf. L1334). It does not hold for "the bosonic action" of eq:Smatrix as written.
   - **Required action:** restrict to the Yang–Mills and cubic terms and to a commutator-coupled scalar. Say that the matter term is not covered.
3. **Major. Location:** payload heading and the passage "Every X solves the one-loop equation D(S+Γ1)(X)=J … On the sourceless shell".
   - **Finding:** in the gauge-fixed theory, the one-loop field equation needs the ghost sector at weight −2 in Γ1. E4 then needs S_D to carry the same ghost weight. The payload itself does not treat that as an entropy.
   - **Reason:**
     - With positive weights, the "one-loop shell" is the shell of a truncated functional, not the field equation of the gauge-fixed theory.
     - With the physical weights, S_D is ghost-weighted.
     - So the payload's own scope never contains an entropy on the physical one-loop shell at the same time. As worded ("its vanishing on the one-loop shell"), the payload overstates this.
   - **Required action:** add one sentence stating the ghost weighting and its consequence (snippet). In the heading, "one-loop shell" may stay only together with that sentence.
4. **Minor. Location:** "whenever u is a zero mode of the tree-level Hessian".
   - **Finding:** zero modes generated by symmetries give S_D = 0 identically.
     - Translations: P = 0.
     - At tree solutions, gauge modes u = [Λ,X]: P = [ad Λ, A], so Tr(G1P) = 0. Verified by hand and by T6.
   - **Reason:** the vanishing statement is non-vacuous for the entropy only when u is a non-symmetry zero mode. The pack's sourceless instance creates its zero mode with an added tree mass term, which is not part of eq:Smatrix.
   - **Required action:** add the clause in the snippet. Optionally add "with a tree mass term added" to the numerical-check sentence.
5. **Minor. Location:** "On the sourceless shell".
   - **Finding:** only δJ = 0 is used. The later phrase "sourceless solution" means J = 0.
   - **Required action:** write "for \(\delta J=0\)" in the first use.
6. **Minor. Location:** proposal, frontier mapping (not in the payload).
   - **Finding:** the package relaxes review-252-r3 relaxation 2 (drop H2) jointly with relaxation 1 (H4); it is not relaxation 1 alone.
   - **Required action:** none for the payload. Correct this in the ledger entry.

There are no label changes, no closure claim, no process language and only one closing status sentence. The anchor, CRLF and right margin are verified. The paragraph does not contradict or supersede the item-252 text, which is stated for ε-independent P, or the recorded G_A/G_T comparisons. I found no stale passages.

## Scope of what is established
**Proved exactly (finite N, Gaussian order, first order in ε, continuation as in item 252).**
- For any smooth invertible A and a transported tip P = DA(X)[u]:
  - S_D = −2DΓ1[u];
  - ∂_ε S_D = −2D²Γ1[δX,u] = Tr(GBGP) − Tr(G D²A);
  - the linearised-shell form 2D²S[δX,u] − 2⟨δJ,u⟩;
  - the tree-carried cover has S_D = −2⟨J,u⟩, which is 0 at J = 0.
- Degree ≤ 2 holds for the connection operator (with background gauge fixing), the ghost operator and a commutator-coupled scalar of the Yang–Mills plus cubic action, for either η.
- The fixed-P Fisher sign holds only for positive definite A with positive weights.

**Conditional or open.**
- That the cover of Tr ρ_D^n has a tip of the form DA(X)[u].
- What u is, and whether a non-symmetry tree zero mode with S_D ≠ 0 exists for eq:Smatrix.
- The ghost/entropy weighting tension of Finding 3.
- The fixed-volume class.
- The area term.
- The Poisson limit.
- ass:EE.

**Classification (derivation-first directive).** This is a conditional reformulation, a correctly scoped sub-lemma. It is not derivation-grade input for the B missing step. All of the content needed for δS_D = 0 sits in the unproven tip form and the choice of u.

**What genuinely redirects the target.** In the transported class, the two-propagator obstruction recorded by item 252 becomes a statement about the field equation. The open question becomes structural: is the replica tip background-carried? It is no longer a comparison of coefficients. The finite-N degeneracy of the tree-carried cover also shows that a regular u cannot supply the area term.

**Status.** PROGRAMME-CONDITIONAL. Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. This is not a breakthrough, and no label change is warranted.

**Ranked open relaxations (most promising first).**
1. **Derive the tip form P = DA(X)[u] for an actual Tr ρ_D^n cover**, with a normalisation matching the n-copy class. The algebra replica, whose cover is a background X_n, is the candidate. This is matrix-side and ungated, and it would make E3/E4 apply to the entropy itself.
2. **Resolve the weighting tension of Finding 3.** Decide whether a gauge-invariant entropy assignment for the ghost sector (edge or contact treatment) makes the physical one-loop shell and S_D carry the same weights. Without this, E4 never reaches the physical shell.
3. **Singular (continuum) u.** Find a tip boundary term that lifts the finite-N degeneracy S_D = −2⟨J,u⟩ while E3 continues to hold. This is gated on F for the emergent-metric reading.
4. **Evaluate the residual 2⟨δX, D²S u⟩** for the first-order Poisson-structure cone u on the fixed-volume TT class. This is positive-aimed but could come out negative.
5. **Identify the fixed-volume class in fluctuation space.**
6. **Second order in ε, H1 (non-Gaussian contact) relaxations, and the ghost-weighted Fisher sign.** Record only; no package proposed.

## Recommended disposition
Revise. Apply the snippet below, regenerate with gen_payload (round 2), and re-certify. After that, the payload can be integrated at ordinal 168 without any further mathematical change.

## Corrected snippet
No new physics is needed. The only extra assumption made explicit is positive definiteness of A(X), which is required for the sign statement only.

(a) Replace the opening setting, from "with the Gaussian order taken" through "contributes a part linear in \(X\).", with:
```latex
Keep the normalised class of the preceding paragraph at finite \(N\), with the Gaussian order taken
about a configuration \(X=(\hat X^\mu)\) of the Yang--Mills and cubic terms of
Equation~\eqref{eq:Smatrix}, background gauge fixing, and a constant regulator where one is needed
for each fluctuation operator \(A(X)\) to be invertible. These terms are polynomials of degree four
and three in the matrices, so the connection operator, the ghost operator and the operator
\(\sum_\mu[\hat X^\mu,[\hat X^\mu,\cdot\,]]\) of a scalar that enters only through commutators are
polynomials of degree at most two in \(X\), the cubic term contributing a part linear in \(X\); the
matter term of Equation~\eqref{eq:Smatrix} is not specified and is not covered.
```
(b) After the display \(\partial_\varepsilon S_D=2\,D^2S(X)[\delta X,u]-2\langle\delta J,u\rangle\), replace "On the sourceless shell the response is … tree-level Hessian." with:
```latex
For \(\delta J=0\) the response is \(2\langle\delta X,D^2S(X)\,u\rangle\), which vanishes for
every such \(\delta X\) whenever \(u\) is a zero mode of the tree-level Hessian; zero modes generated
by translations, and at tree-level solutions by gauge transformations, give
\(\operatorname{Tr}(G_1P)=0\) and hence \(S_D=0\). For the one-loop equation of the gauge-fixed
action \(\Gamma_1\) contains the ghost sector with weight \(-2\), and these statements then hold for
\(S_D\) weighted alike, which is not treated here as an entropy.
```
(c) In the fixed-P paragraph, replace "and that Hessian takes … contains no deformation with \(B\neq0\), and" with:
```latex
and, on the Euclidean section \(\eta=\delta\) with \(A(X)\) positive definite and for one sector or
positive weights, that Hessian takes the value \(-\tfrac12\operatorname{Tr}(G_1BG_1B)<0\) on the
direction of every deformation with \(B\neq0\), so that it has no null direction with \(B\neq0\); the
sign fails for an indefinite \(A(X)\). With \(P\) fixed,
```
followed by the existing words "on the shell in \(X\) the response is …".

Relevant files:
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\253-b-trace-bgp-on-shell\proposal-r1.md`
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\253-b-trace-bgp-on-shell\payload_src_r1.tex`
- `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex` (anchor L2448)
- `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\gk\gk253b.py` (independent check)
