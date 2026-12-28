# Proposal 303-a-t1-0-sign-s, round 1 (proposed ordinal 216)

## Result

**s = −1** under the book's printed conventions. This is an established derivation: exact operator identities plus symbolic and numerical checks.

On a constant, real, non-degenerate background Θ̄ the tree-level quadratic transfer of the plain eq:Smatrix contraction (coefficient −1/(4g²_YM)) is

  S_φ = +(1/(8π² g²_YM)) ∫ d⁴x ρ K^{αβ} ∂_α f ∂_β f,  K^{αβ} = Θ̄^{μα} η_{μν} Θ̄^{νβ},  ρ = |Pf Θ̄|^{-1}.

The coefficient is positive. This holds for:
- a Hermitian transverse fluctuation φ = W(f) (η_II = +1, def:matrix-coords-ext);
- each gauge fluctuation a_k = W(f_k) in background Feynman gauge, with weight η_kk;
- a complex adjoint field φ₁ + iφ₂ built from two transverse directions.

Put G_ρ := (ρK)^{-1}, so that |det G_ρ| = 1. Then S_φ = −(1/(8π²g²)) × [the kinetic form −∫√|g| g^{αβ}∂f∂f of eq:Smicro evaluated at g = G_ρ]. So s = −1.

**Within the current core (R0), with no reference to R1c.** K is congruent to η, so its inertia is (1−, 3+). For the sign of S_φ, Cauchy interlacing shows that the Hamiltonian of s K'^{ab}∂f∂f is bounded below in no coordinate frame. The opposite sign is bounded below in K-adapted frames.

**Consequence for R1c.** R1c in the form forwarded in A-302-1 (g^(0) := G_ρ(Θ̄), plain eq:Smatrix with its printed sign and weight) is excluded at tree level. Review-302-r3/m6 states that a wrong s cannot be absorbed while keeping (−,+,+,+). I re-derived this: the quartic term is even in η, so the alternative signature convention for the matrix contraction does not change S_φ. For the same reason, eq:Smatrix contains no sign datum that a convention for η could move.

**Fork.** s depends on one relative datum: the weight e^{iS} that the book uses for eq:Smatrix (appH L7800, definition (A)), taken together with eq:Smicro's e^{iS_L} rule (appA L162; appH L8301). I checked that s is the same in every sector computed (scalar, gauge, complex pair), so a single relative-orientation change would flip all of them together. The book already records (L7800) that the opposite quartic sign gives the complex-conjugate integral. That change is a core/definition change and is listed for the author. It is not adopted here.

**Payload.** One appH paragraph, placed before A's Missing step. It states the sign result within R0 only.

## Target and status

- **Target.** T1(0), the first dispatch of review-302-r3 (RESEARCHER-DECISION option (i)), confirmed by the AUTHOR DECISION on 302 (ledger L9750–9754: R0 adopted, R1c a live candidate "revisited after T1(0) (sign s)", R2 not taken).
- **Problem A.** appH L15–17: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- **Original target.** ch17 L721–723: "Assumption dictionary is derived, or the chains of the other items are re-derived without invoking it. Renaming the same map does not meet this item."
- **Relevant clause.** ass:dictionary (ch03 L355–360) requires the quadratic commutator term to generate eq:Smicro's kinetic term "including its sign in the signature (−,+,+,+); this is a matching condition, not an established result." ch03 L233–237 says the same.
- **Dependencies:**
  - E (Assumption ass:lorentzian), via the η contraction (ch03 L195–196);
  - N, via the L10216 kinetic-sign no-go;
  - D1, via R1c's O-unify_vac (not engaged here).
- **Critical-path set** (ch17 + ledger, re-derived): A, B, C, D1, E, F, G-derived, N. No discrepancy found.
- **Classification.** The sign is DERIVED within the stated class (tree level, second order, constant central Θ̄, printed coefficient and weight). This is a sub-lemma. Problem A stays OPEN / PROGRAMME CONDITIONAL.

## Source reading

**Digest + targeted reads.** `make_digest --check` gave DIGEST CURRENT. Per the memory note this is not evidence of freshness, so I re-hashed appH myself: e23308cf…/1723546, matching the pin.

Read in full:
- ch03 L130–240 (eq:Smatrix, def:matrix-coords-ext, eq:Smicro and its sign sentence) and L340–470 (ass:dictionary, rem:ch3-moyal-check, rem:ch3-trace-quadratic);
- appH L94–222 (Weyl data, the rank-4 point paragraphs, per-order vanishing);
- appH L1320–1364 (quadratic fluctuations of the rank-4 point; S_2, D, background gauge term);
- appH L10213–10216 (the Presentation-B realization, the Hamiltonian lift, and the kinetic-sign no-go (i)–(iii));
- appH L7796–7800 (definition (A), the weight e^{iS_b}, and the opposite-sign remark) and L8292–8312 (the continuation rule);
- appA L162;
- the appH Problem A ledger label and Missing step (L13–21, L3030–3082);
- ch04 ass:lorentzian.

Also read: 302 proposal-r3 (§Result, §3(ii-c)), review-r3 in full, and the ledger author decision. No file was unreadable.

## Research and reasoning

### 1. Conventions used (book only)
- **Commutation relation.** [X̂^μ, X̂^ν] = iΘ^{μν} (eq:NC), with X̂ Hermitian (def:matrix-coords, def:matrix-coords-ext).
- **Index contraction.** η = diag(−1,1,1,1) contracts the matrix indices (ch03 L176–178). For D > 4 the transverse directions have η_II = +1.
- **Weyl map and trace.**
  - W(f) = ∫ d⁴k/(2π)⁴ f̃(k) e^{ik·X̄}.
  - Tr W(f)W(g) = (2π)^{-2}|Pf Θ|^{-1} ∫ fg is exact (appH L102; rem:ch3-trace-quadratic).
  - For real f, W(f) is Hermitian, so the HS pairing is positive.
- **Commutator with a coordinate.** [x^a, f]_⋆ = iΘ^{ab}∂_b f is exact (rem:ch3-moyal-check), so [X̄^a, W(f)] = iW(Θ^{ab}∂_b f).
- **Weight of eq:Smatrix.** e^{iS_b}, where S_b is "the quartic term … of Equation eq:Smatrix" (appH L7800, definition (A)). The same paragraph records that the cited reference "has the opposite sign of the quartic term; … its integral is the complex conjugate".
- **Presentation B.** The kinetic term is −g^{μν}(DΦ)†DΦ, "so that time derivatives have positive energy" (ch03 L233–235). The continuation is S_E = −iS_L, e^{iS_L} = e^{−S_E} (appA L162; appH L8301), and appH L8306 says "pins the correspondence".

**Discrepancy noted, not resolved by choice.** ch03 never states the weight of eq:Smatrix. The only place the book fixes it is the definition-(A) paragraph in Section E, which is written for D = 10 with fermions. I use that weight because it is the only printed one. If the author intends a different weight for eq:Smatrix in ch03, s flips together with it (see §5). ch03 L156 calls the term "the IKKT / reduced-Yang–Mills kinetic term" but prints no parent YM action or sign, so no internal inconsistency follows from that phrase.

### 2. The exact identity (any Hermitian background)
For Hermitian X^μ and a Hermitian fluctuation φ in a transverse direction I (η_II = +1), the quartic term gives the second-order part

  S_φ = −(1/(4g²))·2·η_{μν} Tr([X^μ,φ][X^ν,φ]) = −(1/(2g²)) η_{μν} Tr([X^μ,φ][X^ν,φ]).

**The factor 2.** It comes from the index pairs (μ,I;ν,I) and (I,μ;I,ν). Mixed placements vanish because η_{μI} = 0.

**The sign.** [X,φ] is anti-Hermitian, so Tr([X,φ]²) = −‖[X,φ]‖²_HS. Hence

  S_φ = (1/(2g²)) Σ_μ η_{μμ} ‖[X^μ,φ]‖²_HS  (exact, background-independent).

**Plain/dagger tooth.** For Hermitian φ, [X,φ]† = −[X,φ]. The dagger contraction with the same coefficient is therefore exactly −S_φ, which agrees with L10216(i).

**Complex field.** Take Φ = φ₁ + iφ₂ with φ₁, φ₂ along two transverse directions. Then Tr([X,Φ]†[X,Φ]) = −Σ_j Tr([X,φ_j]²); the cross terms cancel by cyclicity. The quartic term therefore induces +(1/(2g²)) η Tr([X,Φ]†[X,Φ]), which is the dagger form with the opposite coefficient and the same sign as the Hermitian case.

### 3. Constant Θ̄: the K form
Take φ = W(f). Then [X̄^μ, φ] = iW(v^μ) with v^μ = Θ̄^{μβ}∂_β f real. So

  Tr([X̄^μ,φ][X̄^ν,φ]) = −(2π)^{-2} ρ ∫ v^μ v^ν,

and therefore

  S_φ = (1/(2g²))(2π)^{-2} ρ ∫ η_{μν} v^μ v^ν = (1/(8π²g²)) ∫ ρ K^{αβ} ∂_α f ∂_β f,

with K^{αβ} = Θ̄^{μα}η_{μν}Θ̄^{νβ}. This is the K of def:matrix-coords-ext with g → η, i.e. the K of L10216.

**Gauge sector** (appH L1329–1335 formula, valid "for every configuration"):
- At constant Θ̄, [[X_l,X_k], a_l] = 0 because the commutator is central.
- The background gauge term +(1/(2g²))‖Σ_l w_l[X_l, a_l]‖² cancels the middle term of D exactly. I re-derived this sign: the middle term is −(1/(2g²))‖G‖².
- So S_2 + gf = (1/(2g²)) Σ_k w_k Tr(a_k Σ_l w_l [X_l,[X_l,a_k]]) = (1/(8π²g²)) Σ_k η_kk ∫ ρ K ∂f_k ∂f_k.
- With the invertible reparametrization a^k = Θ̄^{kν}A_ν, the polarization form η_kl a^k a^l becomes K^{νλ}A_ν A_λ (check S6). The gauge sector is then +c ρ^{-1} G^{νλ}G^{αβ} ∂_α A_ν ∂_β A_λ with G^{..} = ρK. Compared with the Feynman-gauge form −½ g g ∂A ∂A in (−,+,+,+), the sign is the same opposite sign.

### 4. Energy and the value of s
**Inertia of K.** K = Θ̄ᵀηΘ̄ is congruent to η (Sylvester), so it has one negative and three positive eigenvalues. Also det K = −Pf⁴, so |det G_ρ| = 1 (S7).

**Boundedness criterion.** Write L = s K'^{ab} ∂_a f ∂_b f in any coordinate frame (rows of P are the covectors dt, dy^i; K' = PKPᵀ). The velocity-form Hamiltonian is H = sK'^{00} ḟ² − sK'^{ij} ∂_i f ∂_j f. For K'^{00} ≠ 0 it is bounded below iff sK'^{00} > 0 and sK'^{ij} ⪯ 0.

**s = +1 fails in every frame.** By Cauchy interlacing, the 3×3 principal block of a form with inertia (1−, 3+) has at least two positive eigenvalues. So sK'^{ij} ⪯ 0 fails for s = +1 in every frame.

**s = −1 works in adapted frames.** In K-adapted frames K' = η, which gives a positive-energy Hamiltonian.

This refines L10216(iii) for the printed normalization. L10216(iii) says the energy "is bounded below exactly for time directions inside the cone of K", where the normalization is free. With the printed normalization, there is no such direction.

**Value of s.** At g^(0) = G_ρ the eq:Smicro kinetic form for a real component is −∫√|G_ρ| G_ρ^{αβ}∂f∂f = −∫ρK∂f∂f. The transfer equals λ times this with λ = −1/(8π²g²) < 0. Hence **s = −1**. Check G5 confirms λ·8π²g² = −1.000000000000 for all six Θ̄ classes, in both the default and the off-default run.

**Convention independence.** The quartic term contains η twice, so it is invariant under η → −η. For a transverse scalar, η_II and η_μν flip together. S_φ is therefore unchanged in the (+,−,−,−) convention, and s cannot be moved by the convention for the matrix contraction. In particular, defining the scaffold with −G_ρ (signature (+,−,−,−)) gives −c G'^{-1} against the (+,−,−,−) positive form +g^{ab}: still wrong. This re-derives m6.

### 5. Fork: hypotheses, relaxations and what each gave
The result depends on the following hypotheses.
- (H1) The printed coefficient −1/(4g²) together with the weight e^{iS} of definition (A), relative to e^{iS_L} for eq:Smicro.
- (H2) The plain contraction (the only one printed).
- (H3) Hermitian matrices and fluctuations.
- (H4) The η-contraction with one negative entry.
- (H5) A constant central Θ̄.
- (H6) Tree level and second order.
- (H7) The sector: fluctuations of the matrix coordinates (transverse scalars, gauge).
- (H8) No fermions and no S_matter.

Explored here:
- **(H4)** Relaxing to the opposite-sign convention gives the identical S_φ (evenness in η). This is a no-go in that class, at the bottom of the ranking.
- **(H5)** The HS identity of §2 is exact on every Hermitian background. In the semiclassical leaf class of def:matrix-coords-ext the kinetic tensor is K = θgθ, congruent to the induced g. Restricting η (one negative entry) to a 4-leaf gives an induced g with at most one negative eigenvalue, so K's inertia is (1−,3+) or (0−,4+). In both cases interlacing excludes boundedness for s = +1. A positive-energy plain transfer would need K of inertia (3−,1+), which no η-induced leaf supplies. This is a no-go in that class: I argued it but checked it only by the interlacing test (H4 check) on constant K, so it is not in the payload. Bottom.
- **(H2)/(H3)** The dagger contraction gives the right sign, but eq:Smatrix does not contain it for Hermitian X. A complex field built from transverse directions inherits s = −1 (checked numerically). A dagger term can only enter through S_matter (H8).
- **(H7)/(H8)** The field Φ of eq:Smicro is a complex N×4 field with internal and frame indices. It is not a fluctuation of X. Its Presentation-A carrier (Φ) (A-302-2, author-adopted) would enter through S_matter(Ψ, X̂), which the book leaves unspecified.
  - If (Φ) is assembled from transverse directions of eq:Smatrix (D > 4), then s = −1 by §2.
  - If (Φ) is an independent matter field, its kinetic sign is a datum of S_matter, not an output of eq:Smatrix.

**Ranked open avenues (derivation-first):**
1. **(H1) Relative weight orientation** (positive-aimed; author/fundamentality level).
   - s is uniform across every sector computed, so a single relative datum controls it.
   - The book records (L7800) that the opposite quartic sign defines the complex-conjugate integral, so that alternative exists as a well-defined integral.
   - Under it, s = +1 for every sector computed, and (K) of R1c holds at tree level with the correct sign.
   - Positive data to seek: a principle internal to the matrix theory that fixes the relative orientation of the matrix weight and the emergent e^{iS_L}. Examples are the time orientation of a derived modular flow (B/E), or the sign selected by the contour results of Section E (L7808, L7932, where ⟨Tr A_μA_ν⟩ ∝ e^{iπ/4}η and conjugation sends it to e^{−iπ/4}).
   - Cost: every Section-E result that consumes definition (A) must be re-read under conjugation, and so must the L10216 lift.
   - This transfers to E (signature/orientation), which is the upstream gate for this sign.
2. **(H8) (Φ)'s S_matter kinetic term** (positive-aimed in route (a), A-302-2).
   - The sign is positive if (Φ) is an independent field whose S_matter term is fixed by a principle (e.g. a supersymmetric completion).
   - It is s = −1 if (Φ) is built from transverse X-directions.
   - It needs the (Φ) construction first; gated on A-302-2's text package.
3. **(H6) Loop-induced kinetic terms** (e.g. integrating out fermions or heavy modes).
   - These could change the effective sign only if they dominated the tree term. That is beyond perturbative control in this class.
   - Low expected yield.
4. Bottom, recorded only (same no-go in a further class): (H4) the η-sign convention; (H5) noncentral or semiclassical backgrounds; complex pairs from transverse directions; fermion kinetic signs (removable by ψ̄ → −ψ̄, and they do not touch the bosonic s).

**Transfer to the upstream gate.** The open sign content now sits in (H1), the relative orientation of the matrix weight and the Presentation-B weight. This is E-type content: it concerns time orientation, not the cone. It is therefore the finding that transfers to Problem E's open step.

### 6. Literature
No new literature was imported. Steinacker2026Invitation's opposite sign is cited only as the book records it at L7800 (not independently verified here). No new BibTeX entries.

## Claim classification

| claim | class |
|---|---|
| S_φ = (1/2g²) Σ η_μμ ‖[X^μ,φ]‖²_HS on every Hermitian background | established identity |
| S_φ = (8π²g²)^{-1} ∫ ρ K ∂f∂f on constant Θ̄ (Schwartz symbols) | established derivation (uses the exact Weyl trace and commutator identities already in the book) |
| gauge sector, background Feynman gauge, same sign; a^k = Θ̄^{kν}A_ν gives a K polarization form | established derivation |
| complex transverse pair gives the dagger form with coefficient +1/(2g²), same sign | established identity |
| dagger contraction of Hermitian φ gives the opposite sign | established identity (agrees with L10216(i)) |
| for s = +1, H is unbounded below in every frame; for s = −1 it is bounded in K-adapted frames | established (Cauchy interlacing) |
| s = −1 relative to eq:Smicro at g^(0) = G_ρ, under the printed coefficient and the e^{iS} weight of definition (A) | established derivation, conditional on the book's printed conventions (H1) |
| R1c (as forwarded) excluded at tree level | established consequence of s = −1 and m6 |
| s invariant under η → −η | established identity |
| semiclassical-leaf extension (any η-induced leaf) | conditional argument (interlacing); not in the payload |
| (H1) flip yields s = +1 uniformly | conditional (computed sectors only); a core change |
| orientation fixed by a matrix-internal principle | conjecture / unresolved |
| ass:dictionary, its sign clause, and Problem A | unresolved |

## Proposed changes

**File:** `chapters/appH-microscopic-proofs.tex`.
- **Position.** Insert immediately before A's Missing step, after the item-215 paragraph, whose last sentence ends "…derive the dictionary assumption, and close nothing in Problem~A.".
- **Anchor** (full; it occurs once in PRE, at byte offset 459311, line 3061):
  `\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\ref{sec:ch17-done}:`
- **What is replaced.** Nothing. All existing text is kept. The payload ends in CRLF CRLF, so the blank line before the anchor is kept.

```latex
\paragraph{Overall sign of the tree-level transfer of the quartic term on a constant background (not closure).}
Let \(\bar X^\mu\) be Hermitian with \([\bar X^\mu,\bar X^\nu]=\mathrm i\bar\Theta^{\mu\nu}\), where \(\bar\Theta\) is constant, real and non-degenerate, in the irreducible Weyl representation of Remark~\ref{rem:ch3-trace-quadratic}, with the matrix indices contracted by \(\eta\) as in Equation~\eqref{eq:Smatrix}.
For a Hermitian Hilbert--Schmidt fluctuation \(\varphi\) along a transverse direction of Definition~\ref{def:matrix-coords-ext}, which has \(\eta_{II}=+1\), the second-order part of the quartic term of Equation~\eqref{eq:Smatrix}, with its printed coefficient, is
\[
S_\varphi=-\frac{1}{2g_{\mathrm{YM}}^2}\,\eta_{\mu\nu}\operatorname{Tr}\bigl([\bar X^\mu,\varphi][\bar X^\nu,\varphi]\bigr)
=\frac{1}{2g_{\mathrm{YM}}^2}\sum_\mu\eta_{\mu\mu}\bigl\|[\bar X^\mu,\varphi]\bigr\|_{\mathrm{HS}}^2 ,
\]
since the commutator of two Hermitian operators is anti-Hermitian; this identity holds on every Hermitian background.
For \(\varphi=W(f)\) with a real Schwartz symbol \(f\), the identity \([\bar X^\mu,W(f)]=\mathrm iW(\bar\Theta^{\mu\beta}\partial_\beta f)\) and the trace pairing of the paragraph on explicit Weyl data give, exactly,
\[
S_\varphi=\frac{1}{8\pi^2g_{\mathrm{YM}}^2}\int\mathrm d^4x\,\rho\,K^{\alpha\beta}\,\partial_\alpha f\,\partial_\beta f,
\qquad
K^{\alpha\beta}=\bar\Theta^{\mu\alpha}\eta_{\mu\nu}\bar\Theta^{\nu\beta},
\qquad
\rho=\lvert\operatorname{Pf}\bar\Theta\rvert^{-1},
\]
with a positive coefficient.
The gauge fluctuations carry the same sign: with the background gauge term of the paragraph on quadratic fluctuations of the rank-\(4\) point, and \(\mathsf a_k=W(f_k)\), the quadratic part is the same expression summed over \(k\) with the weights \(\eta_{kk}\), and with \(\mathsf a^k=\bar\Theta^{k\nu}A_\nu\) the polarisation form \(\eta_{kl}\mathsf a^k\mathsf a^l\) becomes \(K^{\nu\lambda}A_\nu A_\lambda\).
A complex field \(\varphi_1+\mathrm i\varphi_2\) built from two transverse directions gives the dagger contraction with coefficient \(+1/(2g_{\mathrm{YM}}^2)\) and the same sign, whereas the dagger contraction of a Hermitian fluctuation with the printed coefficient gives the opposite sign.
The tensor \(K\) is congruent to \(\eta\), with one negative and three positive eigenvalues.
In a coordinate frame, the Hamiltonian density of a Lagrangian density \(s\,K'^{ab}\partial_af\,\partial_bf\), with \(K'\) the components of \(K\) in that frame, is bounded below, for \(K'^{00}\neq0\), exactly when \(sK'^{00}>0\) and the spatial block \(sK'^{ij}\) is negative semidefinite.
By Cauchy interlacing that block of \(K'\) has at least two positive eigenvalues, so for the sign of \(S_\varphi\), \(s=+1\), the energy is bounded below in no frame, while for \(s=-1\) it is bounded below in frames adapted to the cone of \(K\).
The quartic term is even in \(\eta\), so the opposite sign convention for the matrix contraction gives the same \(S_\varphi\).
Hence, with the weight \(e^{\mathrm iS}\) used for Equation~\eqref{eq:Smatrix} in the paragraph on the regulated Lorentzian integral at finite \(N\) in Section~\ref{sec:status-E}, and the rule \(S_E=-\mathrm iS_L\) of Appendix~\ref{app:seeley-dewitt} by which the kinetic term of Equation~\eqref{eq:Smicro} has positive energy, the transferred kinetic form is \(-1\) times the positive-energy form \(-\rho K^{\alpha\beta}\partial_\alpha f\,\partial_\beta f\) built on the cone of \(K\).
The escape of the paragraph on the kinetic-sign content of Assumption~\ref{ass:dictionary} in Section~\ref{sec:status-N} that takes the cone of \(K\) as the kinetic structure of Equation~\eqref{eq:Smicro} therefore needs, in addition, the reversal of this overall sign.
These are exact operator identities for Schwartz symbols at tree level and second order, with symbolic and truncated-Fock numerical checks.
They do not treat loops, the fermions, the matter term of Equation~\eqref{eq:Smatrix}, nonconstant backgrounds beyond the identity for \(S_\varphi\) in Hilbert--Schmidt norms, or the field \(\Phi\) of Equation~\eqref{eq:Smicro}, which is not a fluctuation of the matrix coordinates; they do not fix the weight of Equation~\eqref{eq:Smatrix}, derive the dictionary assumption or its sign, and this paragraph does not close Problem~A.
```

**Notes on the payload:**
- **Labels used**, all verified to exist exactly once: rem:ch3-trace-quadratic (ch03 L451), eq:Smatrix (L143), def:matrix-coords-ext (L173), eq:Smicro (L221), sec:status-E (appH L7787), app:seeley-dewitt (appA L2), ass:dictionary (ch03 L346), sec:status-N (appH L9992). The kit's label guard checks them against all chapter labels. No new label is added.
- **Named paragraphs referenced.**
  - "the paragraph on explicit Weyl data" is appH L94 ("Explicit Weyl data and per-order error…").
  - "the paragraph on quadratic fluctuations of the rank-4 point" is L1327.
  - "the paragraph on the regulated Lorentzian integral at finite N" is L7799.
  - "the paragraph on the kinetic-sign content of Assumption ass:dictionary" is L10215.
- **No R1c wording.** The payload contains no G_ρ, no scaffold and no g^(0) :=. The extra guard checks this and has a positive control.
- **Stale passages elsewhere.** None. ch03 L233–237 and ass:dictionary L355–360 call the sign "part of the unproved dictionary … remains to be derived". That stays true: the payload derives the sign of the transfer, not the dictionary sign.
- **L10216(iii) wording.** "free in sign for every class member" refers to the sign as a datum under free normalization. The payload adds the printed-normalization value without contradicting it. No replacement is needed.

## Verification scripts

- **`verify_303.py`** (sha1 3dce78435f73818afc934b85898219653431582e). It runs these sections:
  - S1–S7, symbolic for generic Θ:
    - the star commutator;
    - plain = −K and dagger = +K;
    - the coefficient +1/(8π²g²);
    - inertia (1,3);
    - the gauge polarization form K;
    - det K = −Pf⁴.
  - W1–W2: Weyl normalization of the Gaussian (thermal) test operators against the book's (2π)^{-2}|Pf|^{-1}.
  - N, operator-level on a truncated two-mode Fock space, with X^μ = L ξ and L J Lᵀ = Θ̄ by Darboux/Schur:
    - six Θ̄ classes (SD, ASD, generic non-self-dual, |E| = |B| misaligned null non-SD, magnetic- and electric-dominated);
    - η and δ contractions, plain and dagger;
    - the Euclidean tooth (δ plain gives a positive Euclidean action);
    - the full gauge quadratic expansion plus the gf term (three classes, four distinct f_k);
    - the complex pair.
    - The analytic side is an independent closed-form Gaussian integral in x-coordinates.
  - H1–H4: boundedness in 4000 random frames (s = +1: 0/4000), the dagger sign bounded in some frames, adapted frames, and interlacing.
  - G1–G6: guard teeth (both outcomes of each predicate, a flipped prediction rejected, G_ρ Lorentzian with |det| = 1, λ = −1, s = −1).
- **`make_payload_r1.py`**: PRE pin, kit guards with all positive controls, backslash survival with an injected-control, the no-R1c guard with its control, and the canonical splice.
- **`payload_src_appH_r1.tex`, `payload_appH_r1.crlf.tex`, `appH-microscopic-proofs-spliced-r1.tex`, `cert-r1.log`**.

**Reproduction pack** (run from the repo root; ≤ 10 min each):
```
python -W error::RuntimeWarning proposals/303-a-t1-0-sign-s/verify_303.py
  -> 54 check lines PASS + "ALL PASS" (grep -c PASS = 55), "RESULT s ... = -1", "ALL PASS"; G5 line: -1.000000000000 x6; H1 (0)
python -W error::RuntimeWarning proposals/303-a-t1-0-sign-s/verify_303.py --seed 9119 --N 30 --b1 1.1 --b2 0.8 --g 1.7
  -> 54 checks PASS, ALL PASS, s = -1 (off-default: seed, truncation, both betas, g_YM)
python proposals/303-a-t1-0-sign-s/make_payload_r1.py
python scripts/payload_kit.py cert <scratch-outside-repo> chapters/appH-microscopic-proofs.tex=proposals/303-a-t1-0-sign-s/appH-microscopic-proofs-spliced-r1.tex --probe "Overall sign of the tree-level transfer"
```
Kit lines (from `make_payload_r1.out` and `cert-r1.log`):
```
payload guards: CLEAN
CTRL-FIRED bom, bare-lf, bare-cr, control-byte, double-blank, trailing-ws, label:no-such-label-kit,
  display-balance, inline-balance, brace-balance, long-inline, non-ascii, start, closer, closer-count,
  closure-claim, process-language, new-label, escape-tail, inline-split, double-backslash-cmd,
  orphan-name, token-count:\varphi   (23/23 FIRED)
escape-survival: CLEAN ; CTRL-FIRED escape-survival
guard no-R1c: CLEAN ; CTRL-FIRED no-R1c
PRE   sha1 e23308cfbee821b4166329eeada55eaffda6d512  1723546 B
INS   sha1 01ff6832f33fcdd901077d4f3cb5ae025f2993b6  4374 B  CRLF=28
POST  sha1 d895229f95635b0f95bf30824eb99eeb4af5720f  1727920 B
anchor PRE line 3061, POST line 3089 ; payload POST lines 3061-3088
POST recomputed by slicing: sha1 d895229f95635b0f95bf30824eb99eeb4af5720f  1727920 B
CERT: rc=[0,0,0,0]; undefined cit/ref 0; multiply defined 0; Overfull hbox total 0, >2.0pt 0, max 0.000pt;
  686 pages; probe 1; git diff --check rc=0 (control FIRED); scratch removed; CERT PASS
```
Token pins: `\varphi` = 12 and `\bar` = 14 in the payload. No BibTeX change, so citecheck does not apply.

## Decisions Taken

1. **Which fluctuation defines s.** Option (a): define s by the fluctuations of the matrix coordinates (transverse scalars, gauge in background Feynman gauge), since those are what eq:Smatrix's quartic term acts on. Covering all three sectors removes ambiguity. Rejected:
   - (b) postulating a complex Φ with a plain contraction, which is not real and so not an action term;
   - (c) inventing an S_matter, which would be an inserted sign.
2. **Weight convention.** I used the only printed weight for eq:Smatrix (definition (A), e^{iS_b}). The absence of a weight statement in ch03 is recorded as a discrepancy, not resolved by choice. Both possibilities are stated (§5, avenue 1).
3. **Payload framing.** R0 only. The payload states the sign and its consequence for the existing L10216 escape ("cone of K as the kinetic structure"), which is the R0 counterpart of R1c. It does not mention R1c or G_ρ. The R1c consequence is recorded here for the author.
4. **Semiclassical-leaf extension.** Kept out of the payload, because only constant K was checked numerically. Recorded in §5 as a conditional argument.

## Milestone assessment

Routine, with an M5-relevant input. This is a sub-lemma, not a breakthrough. It decides the author-retained R1c candidate negatively at tree level under the printed conventions. The only route that revives R1c (the (H1) orientation flip) is a core change, so the author should see this result next to A-302-1. I do not claim an M-trigger beyond forwarding.

## Status-label recommendation

Current critical-path set (ch17 L716+, ledger): A, B, C, D1, E, F, G-derived, N. Affected labels: none. A stays "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." No change is recommended.

## Author decision needed

These are decisions that preserve emergence and concern the core. Neither is taken here.
- **A-303-1 (follow-up to A-302-1).** R1c as forwarded fails at tree level: s = −1 under the printed coefficient and weight.
  - Options:
    - (i) keep R0 and drop R1c (default; no change);
    - (ii) keep R1c alive only together with a relative-orientation change: the opposite sign of the quartic term in eq:Smatrix, or equivalently e^{−iS_b} in definition (A). The book records (L7800) that this gives the complex-conjugate integral. Every Section-E result consuming definition (A) and the L10216 lift would have to be re-read under conjugation. That is a fundamentality-level package and needs a matrix-internal reason for the orientation, or it is a renaming of a sign;
    - (iii) leave the sign to the S_matter term of (Φ) (A-302-2), where it would be a datum unless fixed by a principle.
  - Recommendation: (i) now. Queue a fundamentality scoping of (ii) only if an internal orientation principle (avenue 1) is found.
- **Weight statement.** Whether ch03 should state the weight of eq:Smatrix explicitly. Currently the weight is fixed only in Section E's definition (A). This would be a text clarification without new physics, but it touches a core definition passage, so it is the author's call.

## Remaining open step

Problem A's original target is unchanged. Either:
- (a) derive ass:dictionary, including its sign clause, which under printed conventions now has a fixed wrong value for every quadratic transfer of the coordinate fluctuations on constant Θ̄; or
- (b) re-derive the other chains without it.

For the sign specifically, one of the following is needed:
- a matrix-internal principle fixing the relative orientation of the matrix weight and e^{iS_L} (avenue 1, E-gated);
- a derived S_matter kinetic term for (Φ) with its sign (avenue 2, gated on A-302-2);
- control of loop terms (avenue 3).

## Special instructions for the gatekeeper

- **Re-derive these by hand:**
  - the factor 2 and the sign in §2 (anti-Hermiticity);
  - the trace pairing sign;
  - the gauge middle-term cancellation (the sign of the gf term);
  - the interlacing argument;
  - λ = −1/(8π²g²).
- **Run off-default values yourself** (other seed, N, β, g). Run also a Θ̄ with |Pf| ≪ 1, which the class set does not include. Check that the truncation tail stays negligible: e^{−βN} ≪ 1.
- **Verify the payload's references:** "the weight e^{iS} used for eq:Smatrix" (L7800 definition (A)) and the appA rule (L162). The payload must not be read as fixing the weight; it says so explicitly.
- **Must not be asserted:**
  - that R1c is adopted or excluded in manuscript text (the payload is R0-only);
  - that the sign clause of ass:dictionary is derived;
  - that loops, fermions, S_matter or Φ are covered;
  - that the semiclassical-leaf extension is established.
- **L10216(iii).** Check for consistency with "free in sign for every class member": that clause concerns normalization freedom, while the payload gives the printed-normalization value.
- **Anchor.** Must be re-verified against the live tree at integration: PRE e23308cf…/1723546.
