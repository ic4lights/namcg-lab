VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: M5 | FLAGS: AUTHOR-DECISION | PROGRESS: first | OPEN: 0/2

## Verdict
The mathematics of E1 and E2 is correct. I re-derived it independently, the reproduction pack and cert pass, and both POSTs reproduce. Two major hypothesis gaps must be fixed before the text can go to the author:
- **E1/E2 domain gap:** the domain and region hypotheses are missing (F4/P3-1/P4-3/P5-2).
- **(iii) square-integrability gap:** the "no selection removes it" claim depends on A being square-integrable, and the payload does not state this. With constant F≠0 and affine A the claim is false.

There is also a set of required notation and wording fixes. This is a structural package, so it goes to the author (M5) after revision.

## Source reading
- **Full scan (rules 3(a) and 3(c)).** It consists of the five attestations `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk293\scan-attestation-1..5-of-5.md`, all read in full:
  - appH L1-9846 in passes 1-4;
  - the 29 non-appH files in pass 5.
- **Manifest.** I re-hashed `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk293\manifest-sha1.txt` twice, at the start and again at the grounded resume. Both times 30/30 entries matched by raw-byte SHA-1 and byte count, and the manifest equals the current `chapters/**/*.tex` set (nothing unlisted, nothing missing). The scan stands.
- **Live PREs.**
  - ch06: `36b2a4de…` / 25740.
  - appH: `475b4842…` / 1648203.
- **Additional targeted reads:**
  - appH L2191-2264 (item 196);
  - appH L2416-2470 (item 203);
  - appH L2296-2301, L3402-3409, L3615-3622, L8884-8894;
  - ch06 L122-170;
  - ch03 L455-467.
- **Problem A ledger (appH L15-20), verbatim:** "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL."
- **Problem B ledger (L2608-2610), verbatim:** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL."
- **G ledger (L8855-8858), verbatim:** "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. Reduced-scope results: …"
- None of these labels is touched.

## Claim under review
**E1 (ch06, definition context of def:rhoD).** On nonconstant backgrounds, the projection restricting the fluctuations is P_f = 1_(1/2,∞)(f(J)), where f(J) is the Weyl functional calculus of the Jordan operators. It needs no selected tuple and no form, and it equals 1_R(J) when the J commute.

**E2 (appH, before A's Missing step), parts (i)-(iii):**
- (i) Exact properties: unitary and affine covariance, boundedness, reality, and agreement with the joint calculus when the J commute.
- (ii) A change of tuple is a first-order gauge transformation of X's data.
- (iii) At first order, commuting dressings differ from f(J^X) by D_f of a Moyal remainder. For F≠0 no selection removes it. The difference is localised at operator level near the layer where f varies.

**Original target.** A's Missing step (appH L2595-2602) and the ch17 A criterion: ass:dictionary derived (L714-716). Problem A: `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.` Neither E1 nor E2 claims progress on either target.

## Checks performed

**Re-derivations, done by hand and verified directly:**
- **(i) Exponential identity.** k·J = ½(L_{k·X} + R_{k·X}), and L and R commute, so e^{ik·J} = L_{W_k}R_{W_k}.
- **(i) Norm bound.** ‖f(J)‖ ≤ (2π)^{-n}‖f̂‖₁, because each L_W R_W is unitary on the Hilbert–Schmidt fluctuations.
- **(i) Self-adjointness.** For real f, f̂(−k) = conj f̂(k) and (L_W R_W)* = L_{W_{−k}}R_{W_{−k}}, so f(J) is self-adjoint.
- **(i) Dagger commutation.** (W φ W)† = W_{−k} φ† W_{−k}, so f(J) commutes with φ ↦ φ†.
- **(i) Unitary covariance.** This follows from J^{UXU*} = Ad_U J Ad_U* (item 196).
- **(i) Affine covariance.** I substituted p = Mᵀk and checked that (f∘a)^(p) = f̂(M^{-T}p) e^{iM^{-T}p·c}/|det M|. This holds for any invertible M, including det M < 0.
- **(i) Commuting case.** Fourier inversion gives f(J) = ∫ f dE when the J commute, so 1_(1/2,∞)(f(J)) = E({f > ½}) = 1_R(J).
- **(ii) First-order symbol.**
  - e^{iεG} x e^{-iεG} = x + εθ₀∂G, using [x^μ, G]_⋆ = i(θ₀∂G)^μ.
  - The symbol of X in that calculus is therefore y + εθ₀(A − ∂G), and the sign is correct.
- **(iii) Expansions of J^X and J'_G.**
  - J^X = M_{x+εθA} + ε(J−M)_{θA} holds exactly, since J is linear in X.
  - J'_G = σ(J^Y) = M_{x+εθA} + ε(J−M)_{θ∂G}. This agrees with item 203 (ii) at L2433-2440.
- **(iii) Duhamel at M_x.** The Duhamel formula holds for any base point. With a commuting base and V = M_v it gives D_f[M_v] = v·∂f.
- **(iii) Plane-wave factor.** On e^{ik·y}, (J−M)_{e^{iq·y}} gives a factor cos(z/2) − 1.
  - If g ∈ L² and g ≠ 0, then ĝ ≠ 0 on a set of positive measure.
  - For k ≠ 0 with θ₀ nondegenerate, the zero set of the factor in q is null. So (J−M)_g ≠ 0.
- **(iii) Closed form.** The plane-wave formula for D_f[(J−M)_g] reproduces exactly from e^{iq·y} ⋆ ψ = e^{iq·y} ψ(y + θ₀q/2) and ∫ f̂ (ik·c) e^{ik·(y+ub)} = (c·∂f)(y+ub).
- **(iii) Support.** Both the output points and the input points of each row lie within |b| of supp ∂f, so the support statement holds in both senses.

**Counterexample found to the payload's unstated hypothesis.** Take constant F≠0 with A_α = ½F_{αβ}x^β (affine, not in L²), and G = 0:
- [J^X_μ, J^X_ν] = ¼ ad_C = 0, because C is central;
- (J−M)_{θA} = 0, because A is affine;
- so no residual exists.

The claim is true only in the Hilbert–Schmidt class of items 196 (ii) and 203, which E2 inherits through "Keep the notation…" but does not state (finding M2).

**F4 settlement (merges P3-1, P4-3, P5-2):**
- **Self-adjointness.** For unbounded, non-commuting X^μ, self-adjointness of each component does not imply that every k·X is self-adjoint. Nor does it imply strong continuity of k ↦ e^{ik·X}, which is needed for the Bochner integral to be defined.
  - In the class of item 196 (ii), X − x is bounded (Hilbert–Schmidt). There k·X is self-adjoint on D(k·x) by Kato–Rellich, and continuity in k follows from the norm-convergent Dyson series.
  - For finite matrices both properties are trivial.
  - At the rank-4 point, π supplies both.
  - For the first-order equivariant class (L7104-7189) the domains are untreated.
  - So the hypothesis must be stated in E1 itself, because def:matrix-coords says only "Hermitian".
- **Bounded regions.** If f̂ ∈ L¹, then f ∈ C₀ (Riemann–Lebesgue), so R = {f > ½} is open and bounded.
  - Conversely, every bounded open R arises this way: take f = (½ + h)ψ, with h ≥ 0 smooth, h > 0 exactly on R, and ψ ∈ C_c^∞ equal to 1 on R̄ with 0 ≤ ψ ≤ 1.
  - Half-spaces, wedges and the single-J half-line cut are therefore not in the family. The text must say "bounded".
- **Hilbert–Schmidt fluctuations.** On HS(ℋ), φ ↦ WφW is unitary for unitary W, so P_f is a genuine projection there. E1 should name this space, consistently with item 196's "Hilbert–Schmidt fluctuations". It should also define e^{ik·J} as φ ↦ W_kφW_k, so that J need not be defined on a common domain.

**Scripts:**
- `verify_293.py`, default parameters: reproduces `verify_293.out`, ALL PASS.
- **Off-default run** (seed 7177, N = 6, a different Gaussian, M = boost(−1.1)·[[0.7, 0.2], [0.1, −1.3]] with det M < 0, a different q, c and f):
  - C5 first FAILED at 1.6e-6 against a threshold of 1e-7.
  - With finer quadrature (n = 90, |k| cutoff 400) C5 passes at 4.95e-15, so the failure was quadrature resolution, not the identity.
  - The pack's C5 is under-resolved at stretched M (minor, m1).
- **Teeth controls** (scratchpad copies `C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\v_teeth.py` and `v_teeth5.py`):
  - C1 with W = e^{ik·X} (no factor ½) → FAIL at 8.7;
  - C5 with the translation dropped → FAIL at 0.43;
  - C7a with b sign-flipped → FAIL, relative error 0.54;
  - C7b with the layer thickened by only |b|/2 → FAIL at 2.7e-2.

  All controls fire. C6 only prints, and does not assert, the claims that the spectrum leaves the range and that the calculus is not multiplicative. The witnesses are present (min eigenvalue −0.21 at default and −0.07 off-default), but the assertion is missing (minor, m1).
- **Generator and kit:**
  - `make_payload_r1.py`: rc 0, byte-identical output, proposal-folder files unchanged.
  - `payload_kit.py selftest`: SELFTEST PASS, 23 controls fired.
- **Independent POSTs:**
  - ch06: the OLD text (137 B CRLF) occurs exactly once. My replace_once gives `62f38d7684fe0f4807d0befc45f75cb0e9cabc9b` / 26372, which matches.
  - appH: the full anchor occurs exactly once, directly after the item-206 closer and a blank line. My INS (src → CRLF plus one blank CRLF) is `c335c8a3…` / 5758 B with 56 CRLF, and gives POST `8a775ab3d7d3263d5df9de40f57c575bdea08f55` / 1653961, which matches. This equals the spliced file byte for byte.
- **Cert re-run** (`C:\Users\redgi\AppData\Local\Temp\claude\s\392331639496\scratchpad\cert293.log`):
  - rc [0, 0, 0, 0];
  - 0 undefined, 0 multiply defined;
  - 0 Overfull hbox (max 0.000pt);
  - 666 pages;
  - both probes found once;
  - the diff-check control fired;
  - **CERT PASS**, identical to `cert-r1.log`.

**Literature.** The payload contains no citation. Anderson (1969) and the scout's arXiv items appear only in the proposal prose and are not independently verified by me. Nothing in the payload rests on them.

## Findings
- **M1 (major; F4 + P3-1 + P4-3 + P5-2). E1 and E2 (i)/closer.** The domain hypothesis (every k·X self-adjoint, e^{ik·X} strongly continuous, Hilbert–Schmidt fluctuations) and the bounded-region restriction are missing. E1 is a core definition and currently states neither. **Required:** the Replace/with items R1 and R2 below.
- **M2 (major; new). E2 (ii)-(iii).** The non-removability for F≠0 needs A − ∂G ∈ L², i.e. square-integrable A. Constant F with affine A is a counterexample. **Required:** R3.
- **Minor, all required:**
  - F2: state F = dA;
  - F3: Duhamel variable s collides with item 203's s;
  - P2-3: rename n and the two c's;
  - P4-4: cut-function letter f clashes with F's local cutoff f(ρ);
  - P5-3: hat → tilde, per ch03's Weyl convention;
  - P5-1: "the cut" is undefined in ch06;
  - P5-4: the selection-based sentence in ch06 now reads as a competing cut;
  - P2-4: why P_f (another selection-free cut exists, at appH L2529/L2537);
  - F1 (appH L2300) and P2-1 (appH L3620): stale readings that E1 creates.
- **Minor, optional:**
  - F5: one clause noting that within the item-202 class F≠0 means off-shell;
  - P2-2 echo at L3407;
  - P4-1 echo at L8888-8889;
  - P3-3 echo at L5656, which goes to the batch.
- **Minor (pack), m1.** Raise the C5 quadrature (or assert at a resolution-matched tolerance), and make the C6 witnesses asserted checks.
- **Proposal prose (does not enter the manuscript; do not rely on it):**
  - the options-table phrase "supplies a selection-free cut for H_D" overstates the result (P2-5, P3-2);
  - the "0.85 factor = honest form of f-dependence" reading is wrong (P2-4).
- **For the batched-corrections queue, not this package:** P3-5, P5-6, P5-9, and P2-7's known items.
- **Records:** P2-6, P2-7, P3-4, P4-5, P5-7, P5-8.

**Placement decision on the stale-reading echoes.** F1 (L2300) and P2-1 (L3620) belong in **this** package. Each is a one-phrase change that E1 itself makes necessary, and leaving them out would make the manuscript inconsistent at the moment E1 lands. P2-2, P4-1 and P3-3 are optional. They are true as written, so they can go to the batch without harm. If the researcher includes them, use the snippets below.

## Scope of what is established

**Established (exact).** For coordinate matrices whose every k·X is self-adjoint and strongly continuous in k:
- f(J) is a bounded, self-adjoint, dagger-commuting operator on the HS fluctuations, built from X alone;
- it is covariant under Ad_U and under real affine maps (any invertible M);
- it equals the joint calculus when the J commute, so P_f = 1_R(J) for bounded open R;
- every bounded open R is realisable.

**Established at first order (Euclidean section, the Hilbert–Schmidt class of items 196/203, square-integrable A and ∂G):**
- a change of tuple acts as A ↦ A − ∂G on X's data;
- f(J^X) − f(J'_G) = εD_f[(J−M)_{θ(A−∂G)}];
- this is nonzero for F≠0 (that is, off-shell in the item-202 class);
- the exact plane-wave support formula holds.

**Not established:**
- P_f at first order;
- the f-dependence of replica data;
- the slice, momenta, state or algebra on nonconstant backgrounds. E1 is a **fluctuation-space cut, not a slice cut** (P2-5), so it does not by itself supply a cut for H_D;
- **ch17's Weyl map** or any item of the A criterion (P5-8);
- **covariance under non-affine relabellings**, so no diffeomorphism covariance (P5-5);
- any reflection or pairing (P3-4);
- an identification of R with a diamond (still ass:emergent-op, with the anchoring caveat P5-6);
- B's chart-wedge c_A results are not results for the def:rhoD algebra built on P_f (P3-3).

**Classification.** E1 is a definitional choice (author). E2 is a set of exact and first-order identities. Nothing is DERIVED for a critical-path target. A, B and G remain OPEN / PROGRAMME CONDITIONAL. Emergence is preserved: the definition uses X only, with no metric and no form.

**Open avenues (ranked):**
1. **O1-a.** Show that the L_UV² coefficient of the replica entropy of P_f is f-independent (for smooth f). This is the only branch compatible with B's shared single proper-time limit (L5298/L5309), because f acts on the entropy side alone (P3-2).
   - Caveat: the f-dependence sits at the Moyal scale, which is the untreated regime Λ_UV ∼ Θ^{-1/2} (L5606, L5629, L5804).
   - O1 bears on **B's c_ent** (ch17 L134-138) **and G's α₀ / σ** (L8908-8915).
2. **O1-b.** A *derived* map from the cut function f to the shared induced-side regulator (F's f(ρ), χ, κ; L8302-8309, L8481, L8498). A supplied map would be closure by scope. If the f-dependence entered as a locally varying coefficient, it would meet the bounded obstruction of L4147-4171 / L3282-3299 (P2-6).
3. Construct the slice, the momenta and the Gaussian state about X on P_f's range. This is the upstream step for H_D.
4. Electric-centre or gauge-invariant subalgebra on P_f (a1). This is compatible with E1, but per the scout it isolates the cut dependence rather than removing it.

## Recommended disposition
Revise, as r2, with the required items R1-R7 below. Re-run the generator, the kit and the cert, and fix m1. I expect r2 to be acceptable on the mathematics. It then goes to the author for D1/D2, which are structural. No label change. Not a breakthrough: it is a definitional reformulation with conditional first-order identities.

**Author decisions:**
- **D1 (adopt E1): supported**, after R1. It is emergence-preserving and Lorentz/affine covariant, and it removes h from the cut. The author should note that it is a *choice*: another selection-free cut exists (L2529).
- **D2: supported**, together with D1 (integrate both or neither).
- **D3 (dispatch only): supported**, conditional on D1. Result (iii) shows that no selection reproduces f(J^X) at Moyal order, so further A.selection-* refinements do not feed the E1 cut. The sub-chain text stays as it is, correct within its class.
- **D4 (dispatch only): supported with amendment.** The order should be:
  1. P_f at first order, then O1-a (the replica L_UV² coefficient of P_f);
  2. the slice/momenta/state construction on P_f;
  3. only then the Missing step proper.

  The proposal's "selection-free cut for H_D" skips step 2.
- **D5: defer until O1.** Agreed. Any later sentence must respect the one-sided-scheme constraint.
- **D6: report only.** There are four non-identical statements of A's target: ch17 L387-402/L714-716; appH L12, L15-20, L2595-2602; ch18 L47-48 and L66-67; and ch06 L145. Any reconciliation is author-only.

## Corrected snippet
These need no new physics. The only addition is the explicit hypothesis already used by item 196 (Hilbert–Schmidt fluctuations; self-adjoint k·X).

**R1 (E1 NEW, replacing the proposal's NEW block):**
```latex
On nonconstant
backgrounds the \(J_\mu\) do not all commute. For \(m\) coordinate
matrices for which every \(k\cdot\hat X\) is self-adjoint, with
\(e^{\mathrm ik\cdot\hat X}\) strongly continuous in \(k\), the
projection that restricts the fluctuations is defined there by the
Weyl functional calculus of their \(J_\mu\), chosen because it equals
the joint spectral projection when they commute; it uses the
coordinate matrices alone: for a bounded open region
\(R\subset\mathbb R^m\) and a real function \(\omega\) with integrable
Fourier transform \(\widetilde\omega\) and \(\{\omega>\tfrac12\}=R\),
\[
  P_\omega=1_{(1/2,\infty)}\bigl(\omega(J)\bigr),\qquad
  \omega(J)\phi=\int\frac{\mathrm d^mk}{(2\pi)^m}\,\widetilde\omega(k)\,
  W_k\phi W_k,\quad W_k=e^{\mathrm ik\cdot\hat X/2},
\]
on the Hilbert--Schmidt fluctuations needs no selected tuple and no
form on the indices, and it equals \(1_R(J)\) when the \(J_\mu\)
commute. Its dependence on \(\omega\) is a choice of that projection.
The slice, the momenta and the state on such backgrounds, and with
them the algebra, are not constructed; constructing them is part of
Problem~A.
```

**R1b (P5-4; ch06, the next sentences).**
- Replace `a\r\nfirst-order construction of a commuting dressing` with `a different,\r\nselection-based first-order construction of a commuting dressing`.
- Replace `Identifying the\r\nregion with the maximal slice` with `Identifying these\r\nregions with the maximal slice`.
- The researcher must pin the exact bytes.

**R2 (E2 opening).** Replace
`For self-adjoint coordinate matrices \(X^\mu\), a tuple \(J=(J_{\mu_1},\dots,J_{\mu_n})\) of their Jordan operators and a real function \(f\) with integrable Fourier transform \(\hat f\), put`
with
`For coordinate matrices \(X^\mu\), a tuple \(J=(J_{\mu_1},\dots,J_{\mu_m})\) of their Jordan operators on the Hilbert--Schmidt fluctuations such that every \(k\cdot X\), \(k\in\mathbb R^m\), is self-adjoint with \(e^{\mathrm ik\cdot X}\) strongly continuous in \(k\), and a real function \(\omega\) with integrable Fourier transform \(\widetilde\omega\), put`

Then, throughout E2:
- f → ω, f̂ → ω̃, P_f → P_ω, D_f → D_ω;
- d^nk/(2π)^n → d^mk/(2π)^m.

In (i), after `\(P_f=1_R(J)\) for \(R=\{f>\tfrac12\}\)` add `, which is open and bounded since \(\omega\) is continuous and vanishes at infinity; every bounded open \(R\) arises so`.

In (i), rename the affine translation c → p: `a real vector \(p\) and \(a(y)=My+p\)`, and `MJ+p`, `J^{MX+p}`.

**R3 (E2 (ii)).** Replace
`Let \(X^\mu=x^\mu+\epsilon\,\theta_0^{\mu\alpha}A_\alpha\) and let`
with
`Let \(X^\mu=x^\mu+\epsilon\,\theta_0^{\mu\alpha}A_\alpha\) with square-integrable \(A\) and \(F=\mathrm dA\), and let`

**R4 (E2 (iii)).**
- Duhamel variable s → τ: `e^{\mathrm i\tau k\cdot\mathcal M_x}…e^{\mathrm i(1-\tau)k\cdot\mathcal M_x}\,\mathrm d\tau`.
- Amplitude c → ζ: `g^\mu=\zeta^\mu e^{\mathrm iq\cdot y}`, `(\zeta\cdot\partial\omega)`.
- Replace `Since \(A-\partial G=0\) forces \(F=0\)` with `Since \(A-\partial G\) is square-integrable and \(A-\partial G=0\) forces \(F=0\)`.
- Optional (F5): add `; in the class of the paragraph on the Faddeev--Popov structure such \(X\) are not stationary`.

**R5 (E2 closer, P2-4).** Replace
`defines a cut of the fluctuation space from the coordinate matrices alone on every background,`
with
`defines a cut of the fluctuation space from the coordinate matrices alone on every background where every \(k\cdot X\) is self-adjoint, singled out among cuts without a selected tuple, such as the spectral projection of the Jordan operator of the Weyl-quantised indicator, by reproducing \(1_R(J)\) when the \(J_\mu\) commute,`

**R6 (F1, appH L2300).** Replace `is a datum of the cut and of its region algebras` with `is a datum of the Darboux-tuple cut and of its region algebras`.

**R7 (P2-1, appH L3620).** Replace `the Jordan cut not being constructed away from the constant block` with `the algebra \(\mathcal A^J_D\) not being constructed away from the constant block`.

**Optional O1 (P2-2, appH L3407-3408).** Replace `and it is not constructed here.` with `and it is not constructed here; the Weyl functional calculus of Section~\ref{sec:ch6-modular} needs no such data but does not construct \(\mathcal A^J_D\).`

**Optional O2 (P4-1, appH L8888-8889).** Replace `on nonconstant backgrounds it is not\r\nconstructed, and Section~\ref{sec:status-A} records` with `on nonconstant backgrounds it is not\r\nconstructed, that section fixes the projection there by the Weyl functional\r\ncalculus of the Jordan operators with a dependence on the cut function, and\r\nSection~\ref{sec:status-A} records`.

R6, R7, O1 and O2 have to be re-pinned in r2. Each must occur exactly once in live appH, and the r2 cert must show 0 Overfull boxes over 2pt.
