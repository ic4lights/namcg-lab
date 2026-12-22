# Proposal 253-b-trace-bgp-on-shell, round 1

## Result

The package proves an exact finite-N identity in the normalised Gaussian conical-contact class. It is a positive
sub-lemma for the frontier edge `B.stationarity-trace-bgp-on-shell` (review-252-r3, ranked relaxation 1). It closes
nothing.

**Setting.** The Gaussian order is taken about a background configuration X of the bosonic part of eq:Smatrix,
with background gauge fixing and a constant regulator. Every fluctuation operator A(X) (scalar, connection, ghost)
is then a polynomial of degree at most two in X (E1). Suppose the tip operator is carried by a fixed displacement u
of the background, P(X) = DA(X)[u]. This relaxes H2 of item 252 in a specific, natural way: the tip moves with the
background.

**Exact results.**
- (E2) S_D = -Tr(G1 P) = -2 DΓ1(X)[u], where Γ1 = ½ ln det A.
- (E3) The response to X → X + ε δX, with B = DA(X)[δX], is
  ∂_ε S_D = Tr(G1 B G1 P) - Tr(G1 D²A[δX,u]) = -2 D²Γ1(X)[δX,u].
  So the response is minus twice the linearised one-loop term of the field equation at δX, paired with u.
  It vanishes for every u if and only if δX lies in ker Hess Γ1.
- (E4) On the linearised one-loop shell D²(S+Γ1)δX = δJ:
  ∂_ε S_D = 2 D²S[δX,u] - 2⟨δJ,u⟩.
  - On the sourceless shell the response is 2⟨δX, D²S u⟩. It vanishes for every on-shell δX whenever u is a
    tree-level zero mode.
  - If the cover also carries u in its action at order (1/n - n), the tree term cancels and ∂S_D = -2⟨δJ,u⟩.
    In that cover, however, S_D = -2⟨J,u⟩, which vanishes at sourceless solutions. At finite N this cover therefore
    carries no entropy. This is recorded as a limit, not a success.
- (E5) Bounded companion, with H2 kept (P fixed):
  Tr(G1 B G1 P) = -2 D²Γ1[δX,u] + Tr(G1 D²A[δX,u]).
  - In the variables ξ = (X, X⊗X) the operators are affine, and Tr(G1BG1P) is -2 times the ξ-Hessian of Γ1.
  - That Hessian is negative definite on every direction with B ≠ 0 (Fisher form ½Tr(G1BG1B) > 0).
  - So with P fixed, the Γ1-shell in ξ contains no nonzero deformation. On the X-shell the fixed-P response carries
    the extra one-propagator term Tr(G1 D²A[δX,u]).

**What this means for the target.** The target was to derive Tr(B G1 P G1) = 0 for on-shell fixed-volume
deformations. What is derived is the following:
- For a transported tip, the vanishing of the response is exactly a linearised field equation contracted with the
  tip displacement. It holds for every u on ker Hess Γ1, and on the full one-loop shell whenever u is a tree zero
  mode.
- In this class the two-propagator term, which in the Poisson limit carries the induced tensor coefficient, does not
  have to be compared with a separately computed area coefficient. It is eliminated by the field equation, and what
  remains is the tree Hessian and the source.

The fixed-volume restriction is not used. Item 246 records that the fixed-volume hypothesis does not source
stationarity, and these results are consistent with that.

**What is not derived.**
- That the cover of Tr ρ_D^n has a tip of the form DA(X)[u].
- What u is, or whether it is a tree zero mode.
- The Poisson limit.
- Assumption ass:EE.

## Target and status

- **Problem B** (appH `sec:status-B`, L2199-2205, byte-intact). Status: OPEN. Priority: CRITICAL PATH. Completion:
  PROGRAMME CONDITIONAL. "The first-law identity is established, but the stationarity condition for the tensor
  block is not derived."
- **Original target** (Missing step, appH L2225-2234). Derive δS_D = 0 from the microscopic dynamics for the allowed
  fixed-volume variations, and establish the area contribution and its relation to the emergent metric without
  presupposing that metric.
- **Ch17.** Ch17 L664-665 (sequence item 5) asks to "derive the fixed-volume tensor-block stationarity from the
  microscopic action, not only for conformal variations". Ch17 L707-710 (completion item 2) requires that ass:EE is
  no longer an assumption, that fixed-volume variations include the non-conformal tensor block, and that the
  derivation does not invoke ass:dictionary.
- **Dependencies.**
  - Ch17 L671-676: a derivation of B that still invokes ass:dictionary is DERIVED only after A.
  - The area half is gated on the Problem F map (appH "Which first law" paragraph).
  - This package uses neither: it works at finite N in matrix variables.
- **Frontier edges.**
  - `B.stationarity-trace-bgp-on-shell` (rank 10, untried): attempted here.
  - `B.stationarity-fixedvolume-class-in-fluctuation-space`, bundled: answered negatively as a dependency. The identity
    does not consume it, and the class is not identified.
- **Classification:** PROGRAMME-CONDITIONAL. The package derives a sub-lemma within a stated class, not the missing
  step.
- **Discrepancies flagged:** none between ch17 and appH on B's label.
  - The frontier caveat says "P is an INPUT of the replica prescription, so selecting P to make Tr(B G1 P G1) = 0
    hold would be a fit". This package does not select P to fit. It assumes a structural form, P = DA(X)[u], and
    states it as a hypothesis.

## Source reading

Digest + targeted reads (`make_digest.py --check`: DIGEST CURRENT; dirty-chapters: yes; the live appH was read
directly and its sha1 0dc6d437... equals the dispatch PRE pin).

Read in full:
- **appH:**
  - L2196-2450: Problem B entry, the three item-246/247/252 paragraphs, and the N1 qualifier at L2254-2257.
  - L2832-2960: Which first law; replica insertion identity; replica cone coefficient; normalisation of the tensor
    kinetic term against the area coefficient; gauge parameter; fermionic content; fermion gluing; spin term.
  - L3154-3330: Schwinger–Dyson insertion; measure Jacobians; replica built from the matrix algebra; Dirac fields on
    it; Rényi trace of the constant-Θ state; rotation-covariant δρ = 0 directions.
- **ch03:** L120-175 (eq:Smatrix).
- **ch17:** L650-710.
- **ledger:** ## 246, ## 247, ## 251, ## 252 (including the ERRATUM to 246/247).
- **Item 252:** proposals/252-b-stationarity-derivation/review-r3.md, "Scope of what is established" and "Ranked open
  relaxations".
- **Frontier:** reports/graph/frontier.yaml `recommended_next_target_post252`, with its caveats and successors.
- **Scout:** reports/sme-scout-20261221-1544.md, S1-S10.

`label_index` was run for eq:Smatrix (defined ch03:143) and ass:EE (defined ch06:71), and the B-section uses were
read. No unreadable files.

## Research and reasoning

### 0. Choice of route, and avoiding repetition

The Poisson-limit translation of the target ("G_A = G_T with m_T = 0") has already been computed for several
replicas:
- the fixed-state replica: c_A - c_T = 4 - n_D;
- the algebra replica: (14 - N_s - 4n_D)/4;
- the smooth first-order cone.

All of these are on the record (appH L2928-3000, L3188-3230). Recomputing another coefficient pair would extend a
statistic that is already on the record, which is deprioritized under the 2026-11-20 directive.

The item-252 no-go holds under H1-H6, and H2 (fixed P) is what makes the all-B condition fail. So the derivation-
first route is to ask which structural form of P turns "on-shell" into an identity. Scout S2 (Lewkowycz–Maldacena)
suggests the natural candidate: a tip carried by a background deformation, so that the entropy is a derivative of an
effective action along the tip direction. I use S2 only as structure. Nothing is imported, and no metric enters:
every object below is a finite-N matrix object.

### 1. Degree of the fluctuation operators (E1)

Write S = S_YM + S_C with:
- S_YM = -(1/4g²) Tr[X^μ,X^ν][X_μ,X_ν] (quartic);
- S_C = (1/3!) Tr(C_μνλ [X^μ,X^ν] X^λ) (cubic).

The Gaussian-order operators are as follows:
- **Connection.** Hess S plus the background gauge-fixing term -(1/2)Tr([X^μ,a_μ])². Explicitly,
  (A a)_ν = Σ_μ([a^μ,F_μν] + [X^μ,[a^μ,X_ν]] + [X^μ,[X^μ,a_ν]]) + i C_μλν[a^μ,X^λ] + [X_ν,[X^μ,a_μ]] + m² a_ν.
  - Hess S_YM is quadratic in X.
  - Hess S_C is linear in X.
  - The gauge-fixing term is quadratic in X.
- **Scalar and ghost.** □_X φ = Σ_μ[X^μ,[X^μ,φ]] (+ m²), which is quadratic in X.

So A(X) = A_0 + A_1(X) + A_2(X,X), and A is affine in ξ = (X, X⊗X). D²A[v,u] = 2A_2(v,u) does not depend on X. A
constant regulator m², or a restriction to an X-independent subspace such as the traceless matrices, keeps this
structure.

Checks:
- verify253 T1: the third finite difference of A(X+tV) is 0 to 1e-9 relative, and the second difference is nonzero.
- A_conn without gauge fixing equals the Hessian of S_tree (5-point stencil, N = 2, 3).
- Tooth: ln det A has a nonzero third difference.

### 2. Entropy as a derivative of the one-loop functional (E2)

In the normalised class of item 252, S_D = -Tr(G1 P). This holds to first order in (1/n - n) for any cover whose
sheet partial trace of the contact operator is P.

verify253 T2 checks this:
- two covers (P⊗E_11 and (P/n)⊗I_n) are compared with explicit integer-n covers at n = 2, 3;
- (1 - n∂_n)W at n = 1 is evaluated by finite difference and equals -Tr(G1P) to 1e-8.

With P = DA(X)[u]: DΓ1[u] = ½Tr(A⁻¹ DA[u]), so S_D = -2 DΓ1(X)[u] (T2 checks this against a finite-difference
derivative of ½ ln det).

### 3. The response (E3)

Since u is fixed, d/dε of S_D(X+εδX) = -2 D(DΓ1[u])[δX] = -2 D²Γ1(X)[δX,u]. Expanding:

D²Γ1[δX,u] = -½Tr(G B G P) + ½Tr(G D²A[δX,u]),

where B = DA[δX] and P = DA[u]. Hence ∂_ε S_D = Tr(GBGP) - Tr(G D²A[δX,u]). The second term is exactly
-Tr(G1 ∂_ε P): the tip change that H2 drops.

verify253 T3 checks this:
- N = 2, 3, 4; two background scales; scalar and connection sectors with the cubic term.
- It compares the finite-difference response, the analytic Hessian, an independent mixed finite difference of
  ½ ln det, and the split Tr(GBGP) - Tr(G dP). Agreement is to 1e-5 relative.
- Teeth:
  - the fixed-P response differs from the transported response in every case;
  - a generic symmetric P is not DA(X)[u] for any u (range deficiency: rank of DA is 12 out of 136 symmetric
    dimensions at N = 2, the 4 translations being in the kernel; relative residual 0.98).

For weighted sums over sectors, the statement holds by linearity when Γ1 = Σ w_s ½ ln det A_s and
S_D = -Σ w_s Tr(G_s P_s) are weighted alike (T5 checks the scalar+connection sum).

### 4. On the shell (E4)

Define J(X) := D(S + Γ1)(X). Every X is then a solution with this source, which is not a restriction. Linearise:

D²S[δX,·] + D²Γ1[δX,·] = ⟨δJ,·⟩.

Pairing with u gives -2D²Γ1[δX,u] = 2D²S[δX,u] - 2⟨δJ,u⟩. If δJ = 0 and D²S u = 0, then D²S[δX,u] = ⟨δX, D²S u⟩ = 0
by symmetry of the Hessian. So ∂S_D = 0.

Tree-carried cover. Take the cover action nS(X) + (1/n - n)DS(X)[u] + O((1/n - n)²). The extra contribution to W_n
is -(1/n - n)DS[u]. Since (1 - n∂_n)(1/n - n)|_{n=1} = 2, S_D gains -2DS[u], so S_D = -2⟨J,u⟩ and ∂S_D = -2⟨δJ,u⟩.

verify253 T5 checks this at N = 2, 3 and g² = 0.5, 2:
- **Zero modes.** Translations X^μ → X^μ + c^μ 1 are exact zero modes of Hess S and of Hess Γ1, and are projected
  out. The first run did not project them, and the solver returned translation-dominated, vacuous values of about
  1e-14. That run was rejected and this check was added.
- **Non-vacuity.** |∂S| is between 3.8 and 24.7, and |2⟨δJ,u⟩| between 0.05 and 4.1.
- **Agreement.** Both shell formulas agree with the finite-difference response to 1e-5.
- **Nontrivial sourceless instance.** The tree mass is tuned so that u0 is an exact tree zero mode, and the coupling
  g² is root-found so that Hess(S/g² + Γ1) has a kernel vector δX0 with B ≠ 0. Then ∂S_D = -6e-10 (N = 2) and
  -1e-10 (N = 3).
- **Teeth.**
  - same δX0 with a generic u: ∂S = 0.86 and 0.71;
  - off-shell δX with u0: ∂S = -8.3 and -0.75;
  - off-shell δX in the tree-carried case: ∂S ≠ -2⟨δJ,u⟩.

### 5. Gauge-orbit transport (consistency)

verify253 T6 checks two consistency properties of the identity:
- **Orbit-dependent tip.** For u(X) = [Λ,X], the transported tip P = [ad Λ, A], so S_D ≡ 0 (to 1e-13).
- **Fixed u versus transported u.**
  - With u held at [Λ,X̄], the identity gives a nonzero -2D²Γ1[δX,u]. This is the tooth.
  - That value is cancelled exactly by the transport term -2DΓ1[Du·δX] (to 1e-13).
  - This confirms the general rule δS_D = -2D²Γ1[δX,u] - 2DΓ1[Du[δX]] for an X-dependent u.

### 6. Fixed P (E5): the bounded companion

With P = L(w), w = Dξ[u], fixed, and A affine in ξ:

Tr(GBGP) = -2 ∂_s∂_t ½ln det(A + sB + tP) = -2 D²_ξΓ1[δξ,w],

and -D²_ξΓ1[δξ,δξ] = ½Tr(GBGB) = ½‖G^{1/2}BG^{1/2}‖² > 0 for B ≠ 0. verify253 T4 checks this: the second derivative
identity holds, and the ratio Tr(GBGB)/Tr(BB) is positive over 20 random directions in each sector. So "on-shell for
Γ1 in ξ" is vacuous with positive weights.

Ghost weights: an earlier draft claimed that the ghost-weighted form (connection + ghost × (-2)) is indefinite. At 40
samples it was positive at every point, so the claim was dropped and the payload makes no claim on it. This bounds
the H2-kept route:
- hypothesis class: H1, H2, H3, H5 of item 252, plus "shell" read in the variables in which A is affine, plus
  positive weights;
- the relaxation that defeats it is the transported tip (H2 relaxed), which is the main result.

### 7. Hypothesis list of the obstruction that remains, and avenues explored

The positive identity reduces the target to two open inputs: (a) the tip has the form DA(X)[u]; (b) for sourceless
vanishing, u is a tree zero mode, or the tree term is carried. Each hypothesis and its relaxation:

| Hypothesis | Relaxation | Explored here? | Outcome |
|---|---|---|---|
| H2 fixed P | transported tip P = DA(X)[u] | yes | positive identity (E3, E4) |
| H4 all-B | on-shell class | yes | exact: ker Hess Γ1 (all u); tree-zero-mode u on the full shell |
| fixed P with ξ-shell | (bounded) | yes | vacuous for positive weights (E5) |
| tree not in the tip | tree-carried cover | yes | ∂S = -2⟨δJ,u⟩, but S_D = -2⟨J,u⟩ = 0 at solutions: finite-N degeneracy |
| u regular (finite N) | singular u (continuum cone, Poisson limit) | no | open; this is where a nonzero area term with on-shell stationarity could come from (LM-type: entropy as a tip boundary term) |
| tip form unproven | show the Tr ρ_D^n cover is background-carried | no | open; the algebra replica is the candidate (X_n background), but its N = ∞ normalisation is not the n-copy class |
| u tree zero mode | identify u for the replica | no | open; for the Poisson-structure cone f = r^{n-1}, the first-order 𝔍 = θ̄∇(ln r) ≠ 0 (hand computation, not in payload), so that u is not a tree zero mode, and the tree term 2⟨δX, D²S u⟩ is the residual |
| fixed-volume class | identify it in fluctuation space | partly | not needed by the identity; not identified |

### 8. Literature

- Lewkowycz–Maldacena, arXiv:1304.4926. Used only as a structural template (entropy as the derivative of the action
  along the tip direction; extremality from the equations of motion). Scout-verified at abstract level; I did not
  re-fetch it. It is not cited in the payload, and its content is not independently verified here.
- Jacobson 2016 (arXiv:1505.04753) and Speranza (arXiv:1602.01380, scout S4). Not used as inputs. The S4 constraint
  (non-geometric first-variation terms off conformality) is consistent with E4: the residual 2⟨δX, D²S u⟩ is a
  non-area term.
- Jacobson–Visser (scout S7). Not used. The identity does not need a fixed-volume constraint.

### 9. Comparison with the original target

- **T1 (stationarity).** Derived in the class: for the transported tip, on ker Hess Γ1 for all u, and on the
  sourceless full one-loop shell for tree-zero-mode u. This is not derived for the actual Tr ρ_D^n cover.
- **T2 (area).** Untouched. Indeed the finite-N tree-carried cover shows that a regular u gives no tree entropy.
- **T3 (map g⁽⁰⁾ → g).** Untouched.
- **Fixed-volume / non-conformal tensor block.** Not addressed. The identity is blind to fixed volume.

## Claim classification

- E1 (degree ≤ 2 in X for scalar, connection with background gauge fixing, and ghost operators of bosonic
  eq:Smatrix): **established** (algebra + T1).
- E2 (S_D = -2DΓ1[u] for P = DA[u]): **established** within the normalised class (item-252 hypotheses H1, H3, H5 and
  the continuation).
- E3 (∂S_D = -2D²Γ1[δX,u] = Tr(GBGP) - Tr(G D²A)): **established** (calculus + T3).
- E4 (shell formulas; vanishing for tree-zero-mode u; tree-carried S_D = -2⟨J,u⟩): **established** (algebra + T5).
- E5 (fixed-P Fisher form, vacuous ξ-shell): **established** for one sector or positive weights. For ghost weights:
  **unresolved** (no claim).
- The tip of the Tr ρ_D^n cover is DA(X)[u]: **unresolved / hypothesis**.
- The replica u is a tree zero mode: **unresolved**. For the Poisson-structure cone it is not (hand check, proposal
  only, not in payload).
- Poisson-limit reading (the two-propagator term carries c_T; G_A versus G_T is not needed in the transported
  class): **conjecture / interpretation**. It is not in the payload.

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`. Pure insertion. No existing text is replaced.

**Anchor:** the unique line `\paragraph{The interface-deformed cone operator (model classification; not closure).}`
- It is at PRE L2448, count = 1, and is preceded by a CRLF blank line.
- The payload is inserted immediately before it, so it directly follows the item-252 paragraph, whose closer
  "...Problem~B remains open and PROGRAMME CONDITIONAL." ends at L2446.
- Kept: everything.
- New text: POST L2448-2505.
- Labels: \eqref{eq:Smatrix} (ch03:143) and \ref{ass:EE} (ch06:71), both verified to exist once.
- No new \label, no \cite, no bib change.

```latex
\paragraph{The response with the tip carried by a displacement of the background, and its vanishing on the one-loop shell (derivation within the class; not closure).}
Keep the normalised class of the preceding paragraph at finite \(N\), with the Gaussian order taken
about a configuration \(X=(\hat X^\mu)\) of the bosonic part of Equation~\eqref{eq:Smatrix}, background
gauge fixing, and a constant regulator where one is needed for each fluctuation operator \(A(X)\) to be
invertible. The bosonic action is a polynomial of degree four in the matrices, so the operators of the
scalar, connection and ghost sectors are polynomials of degree at most two in \(X\); the cubic term
contributes a part linear in \(X\). Write \(S\) for the bosonic action,
\(\Gamma_1(X)=\tfrac12\ln\det A(X)\) for one sector and \(D\) for the derivative along a displacement
of \(X\), and let the tip operator be carried by a fixed displacement \(u\) of the background,
\[
  P(X)=DA(X)[u] ,
\]
so that \(P\) changes with the background. This relaxes the hypothesis of the preceding paragraph that
\(P\) is independent of \(\varepsilon\). Then \(S_D=-\operatorname{Tr}(G_1P)=-2\,D\Gamma_1(X)[u]\), and for
\(X\mapsto X+\varepsilon\,\delta X\), with \(B=DA(X)[\delta X]\),
\[
  \partial_\varepsilon S_D
  =\operatorname{Tr}(G_1BG_1P)-\operatorname{Tr}\bigl(G_1\,D^2A[\delta X,u]\bigr)
  =-2\,D^2\Gamma_1(X)[\delta X,u]
\]
exactly, where \(D^2A\) does not depend on \(X\). The response is therefore minus twice the
linearisation at \(\delta X\) of the one-loop term \(D\Gamma_1\) of the field equation, paired with
the displacement that carries the tip.
It vanishes for every such \(u\) if and only if \(\delta X\) lies in the kernel of the Hessian of
\(\Gamma_1\). Every \(X\) solves the one-loop equation \(D(S+\Gamma_1)(X)=J\) for one source \(J\);
if \(\delta X\) solves the linearised equation with source \(\delta J\), then
\[
  \partial_\varepsilon S_D=2\,D^2S(X)[\delta X,u]-2\langle\delta J,u\rangle .
\]
On the sourceless shell the response is \(2\langle\delta X,D^2S(X)\,u\rangle\), which vanishes for
every such \(\delta X\) whenever \(u\) is a zero mode of the tree-level Hessian. The term in
\(D^2S\) is absent for a cover whose action also carries \(u\) at order \(\tfrac1n-n\), that is
\(nS(X)+(\tfrac1n-n)\,DS(X)[u]\). There \(\partial_\varepsilon S_D=-2\langle\delta J,u\rangle\), but
also \(S_D=-2\langle J,u\rangle\), which vanishes at every sourceless solution, so at finite \(N\)
that cover carries no entropy there.

With \(P\) held fixed at its value at \(\varepsilon=0\), the response is
\[
  \operatorname{Tr}(G_1BG_1P)=-2\,D^2\Gamma_1(X)[\delta X,u]+\operatorname{Tr}\bigl(G_1\,D^2A[\delta X,u]\bigr).
\]
In the variables \(\xi=(X,X\otimes X)\), in which \(A\) is affine, it is \(-2\) times the mixed Hessian
of \(\Gamma_1\) in \(\xi\), and that Hessian takes the value \(-\tfrac12\operatorname{Tr}(G_1BG_1B)<0\)
on the direction of every deformation with \(B\neq0\). With \(P\) fixed, the shell of \(\Gamma_1\) in
the variables \(\xi\) therefore contains no deformation with \(B\neq0\), and on the shell in \(X\) the
response is the expression above for \(\partial_\varepsilon S_D\) plus the term
\(\operatorname{Tr}(G_1\,D^2A[\delta X,u])\), which the tip that moves with the background removes.
The identities were checked numerically at \(N=2,3,4\) for the scalar and connection
sectors with the cubic term, and on the one-loop shell at \(N=2,3\).

These statements are for finite \(N\), the Gaussian order of the bosonic action with background gauge
fixing, first order in \(\varepsilon\), one sector or a sum of sectors with \(\Gamma_1\) and \(S_D\)
weighted alike, a tip of the stated form and the continuation in \(n\) of the paragraph on the replica
insertion identity. They do not show that the cover of \(\operatorname{Tr}\rho_D^n\) has a tip of this
form, do not identify \(u\) or show that it is a zero mode of the tree-level Hessian, and do not use or
identify the fixed-volume class. They do not treat ghost-weighted sums as entropies or the Poisson
limit, and they do not derive Assumption~\ref{ass:EE}. Problem~B remains open and PROGRAMME
CONDITIONAL.
```

**Stale passages elsewhere:** none.
- The item-252 scope sentence (appH L2438-2447) says the condition Tr(B G1 P G1) = 0 is not derived "from the
  matrix dynamics". That remains true for fixed P, so it is not stale.
- The item-252 statement "δS_D = 0 is, in the normalised class, the single linear condition Tr(B G1PG1) = 0" is for
  ε-independent P, which the new paragraph states explicitly. No edit is required.

## Verification scripts

Folder: `proposals/253-b-trace-bgp-on-shell/`.

| File | sha1 | Size | What it checks |
|---|---|---|---|
| `verify253.py` | d383f438a84a05a7dd8c4b2e09f1cc18d35e3921 | 22,796 B | T1-T6 above; 97 checks, 27 positive controls (teeth) |
| `verify253_output.txt` | fcbf5fd610766179c85ee4df50c8dd621b8932d1 | | its output |
| `gen_payload_253.py` | a4a5e2c2eaf53d78c09c16dd633ff67343abd33e | 5,109 B | kit generator: PRE pin, kit guards + 22 kit controls, extra guards (each with a positive control), splice, independent POST |
| `gen_output_r1.txt` | | | generator output |
| `payload_src_r1.tex` | aacb780894f676faf72e3b9b50ba35f3712d29c6 | 4,172 B | LF source |
| `payload_r1_crlf.tex` | 91c0f2693a23c197aec37123278a41f35dcb2a26 | 4,230 B, 58 CRLF | CRLF payload |
| `appH-spliced-r1.tex` | 9bf2fa4464db7913c8cb034eefdff1b442f4e624 | 1,414,420 B | spliced file for the certificate |
| `cert_253_output.txt` | | | out-of-repo compile certificate |

The extra guards in `gen_payload_253.py` are: backslash survival (\rho → CR and \langle → TAB controls), label words,
single PROGRAMME, no-label/no-cite, display balance (4/4), and source line length.

Reproduction pack (run from the repo root):

```
python proposals/253-b-trace-bgp-on-shell/verify253.py
  -> last line: ALL CHECKS PASSED (97 checks, 27 controls fired)    [rc 0, about 1-2 min]
     key invariants:
     T2 S_D=(1-n d_n)W|_1 = -Tr(G P): 5.94251751 vs 5.94251750 (both covers)
     T3 resp = -2 Hess_X Gamma1[dX,u], N = 2,3,4, scalar and connection, relative 1e-5
     T5 on shell: dS = 2 D2S[dX,u] - 2<dJ,u>; tree carried: dS = -2<dJ,u>; |dS| in [3.8, 24.7]
     T5 sourceless shell + tree-zero-mode tip: dS = -5.9e-10 (N=2), -1.2e-10 (N=3); teeth 0.86, 0.71, -8.3, -0.75
     T6 gauge-orbit tip S_D = 0 to 1e-13; transport term cancels the fixed-u Hessian to 1e-13
     INFO line (no claim): conn+ghost(-2) weighted Fisher form 40/40 positive

python proposals/253-b-trace-bgp-on-shell/gen_payload_253.py
  -> payload guards: CLEAN; 22 kit CTRL-FIRED; 6 extra CTRL FIRED
     PRE   sha1 0dc6d437120c7cfbb92c6105a7d52646d00b4443  1410190 B
     INS   sha1 91c0f2693a23c197aec37123278a41f35dcb2a26  4230 B  CRLF=58
     POST  sha1 9bf2fa4464db7913c8cb034eefdff1b442f4e624  1414420 B
     anchor PRE line 2448, POST line 2506; payload POST lines 2448-2505
     POST independently recomputed by slicing: MATCH

python scripts/payload_kit.py cert <scratch-outside-repo> \
   chapters/appH-microscopic-proofs.tex=proposals/253-b-trace-bgp-on-shell/appH-spliced-r1.tex \
   --probe "tip carried by a displacement" --probe "one-loop shell"
  -> sequence rc=[0, 0, 0, 0]; undefined citations 0, undefined references 0, multiply defined 0
     Overfull hbox: total 0, > 2.0pt 0, max 0.000pt; 593 pages; probes 1 and 2
     git diff --check rc=0; trailing-space control FIRED; CERT PASS
```

Parameter coverage:
- N = 2, 3, 4 (T3); N = 2, 3 (T5, T6).
- Background scales 0.4 and 1.0; g² = 0.5 and 2.
- Cubic term on throughout. Regulator m² chosen per background (constant, so affine structure is preserved).

Off-default probes are welcome: any seed, N, or m² should keep T1-T6. The identity is algebraic, so a failure would
be a counterexample.

Counterexample teeth (27):
- fixed-P versus transported response (T3, 12 cases);
- generic P not in Ran DA (T3);
- ln det non-quadratic (T1, 2);
- off-shell δX (T5, 4 + 2);
- generic u at the sourceless δX0 (T5, 2);
- fixed u on the gauge orbit (T6, 4).

## Decisions Taken

1. **Route.** I relaxed H2 jointly with H4 (transported tip plus shell) rather than attempting H4 with P fixed.
   - The fixed-P version reduces to the Fisher form, whose ξ-kernel is trivial (E5), so it can only reproduce the
     codimension-one hyperplane already on record.
   - I rejected a further Poisson-limit c_A versus c_T computation, because it would extend a statistic already on
     record for three replicas.
2. **Scope of the payload.** The payload is finite-N only. The Poisson-limit reading (the two-propagator term
   carries c_T, and G_A = G_T is not needed in the transported class) is kept out of the payload and labelled as
   interpretation, because no Poisson-limit instance of the transported-tip class is computed.
3. **Ghost indefiniteness.** Dropped after 40/40 positive samples. No claim is made.
4. **Tree-carried cover.** It is included, with its degeneracy (S_D = -2⟨J,u⟩), stated as a limit. It is the honest
   finite-N reading of the LM structure, and it shows that the area term needs a non-regular (continuum) u.
5. **Fixed-volume edge.** Recorded as not consumed. The identity does not need it, and I do not invent a
   finite-N volume functional.
6. **Placement.** The new paragraph goes directly after the item-252 paragraph, whose class it extends. The anchor
   is the same unique line item 252 used.

## Milestone assessment

Routine. This is a positive sub-lemma that relaxes H2 and H4 of the item-252 bounded no-go within a stated class. No
critical-path step is derived, because the tip form and u for the Tr ρ_D^n cover are unproven. Not a breakthrough.
Suggested code: none (no M-trigger). If the gatekeeper reads E5 as narrowing a merged claim, note that it narrows
nothing merged: the item-252 text is explicitly for ε-independent P.

## Status-label recommendation

From ch17 L650-710 and the ledger, the critical-path set is A, B, C, D1, E, F, G-derived and N. Affected label:
Problem B. Recommendation: unchanged (OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL). No label change is proposed.

## Author decision needed

None.

## Remaining open step

Ranked derivation-first.

1. **Show the Tr ρ_D^n cover's tip is background-carried, and identify u.** This means proving that the
   normalised-class contact operator of the actual replica is DA(X)[u]. The candidate is the replica built from the
   matrix algebra (appH L3188ff), whose cover is a background X_n.
   - Needed: a finite-N (or controlled N → ∞) normalisation that matches the n-copy class.
   - Outcome: positive. This would make E3/E4 apply to the actual entropy.
   - Ungated: it is matrix-side only.
2. **Evaluate the residual 2⟨δX, D²S u⟩ in the Poisson limit**, for u the first-order Poisson-structure cone
   (𝔍[u] = θ̄∇ ln r ≠ 0) and δX on the fixed-volume TT class.
   - This is the exact place where "m_T = 0" lives in the transported class.
   - A vanishing on the fixed-volume class would be the target.
   - Outcome: positive-aimed, and possibly negative.
3. **Continuum (singular) u.** Show that the tip contribution of a singular u gives the area term while E3 still
   holds (LM-type boundary term), so that the finite-N degeneracy of the tree-carried cover is lifted.
4. **Identify the fixed-volume class in fluctuation space** (the bundled edge). It is not needed by the identity.
   It is needed only to connect to the ch17 wording "fixed-volume variations include the non-conformal tensor
   block".
5. **Record only (bottom).** Whether the ghost-weighted Fisher form is indefinite. This is a statistic of the
   H2-kept route; it is not proposed as a package.

Item 3 transfers upstream: whether a singular tip yields the area term is the T2 half, gated on the Problem F map for
its emergent-metric reading.

## Special instructions for the gatekeeper

- **Do not assert** that δS_D = 0 is derived for the Tr ρ_D^n cover, or that fixed-volume stationarity of the tensor
  block is derived. The tip form P = DA(X)[u] is a hypothesis.
- **Re-check E3 by hand.** S_D(X) = -Tr(A⁻¹DA[u]) with u fixed. Its derivative is
  Tr(A⁻¹BA⁻¹DA[u]) - Tr(A⁻¹D²A[δX,u]). Compare this with D²(½ ln det A) = -½Tr(GBGP) + ½Tr(G D²A).
- **Re-check E4 tree-carried.** (1 - n∂_n)(1/n - n)|₁ = 2 gives -2DS[u]. Its consequence S_D = -2⟨J,u⟩, which
  vanishes at sourceless solutions, is stated in the payload as a limitation.
- **Check the T5 non-vacuity line.** The translations are projected. An unprojected solve is vacuous (this was found
  and fixed in development; see JOURNAL.md).
- **The connection operator** in verify253 is built from the explicit Hessian formula and checked against the
  5-point stencil of S_tree. The gauge-fixing sign convention only needs to make A quadratic in X, which holds for
  any sign.
- **Consistency with the recorded G_A ≠ G_T comparisons** (appH L2928ff, L3188ff). The payload makes no claim about
  them. Those comparisons assume eq:first-law-zero with an area-proportional δS, for other replicas. Please confirm
  that the payload does not read as contradicting or superseding them.
- **Right margin.** The cert shows 0 Overfull boxes. All inline math is at most 90 bytes (kit long-inline guard),
  and the longest body source line is 112 B.
