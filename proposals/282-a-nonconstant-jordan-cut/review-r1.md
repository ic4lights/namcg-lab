VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/0

## Verdict
I accept the package. Each central identity checks out on independent re-derivation, and the selection functional is labelled as an input. The paragraph states the first-order, Euclidean-weight and Hilbert-Schmidt-class limits, and it closes nothing. The reproduction pack, the off-default runs, my independent POST and the compile certificate all match the pack.

## Source reading
Digest + targeted reads. `make_digest.py --check` printed DIGEST CURRENT. The tree is dirty only from accepted integrations, so I re-hashed the live PRE directly: appH `0466aa29afde5b2609222458723229d7d1b9bd2a`, 1579262 B. No full scan was needed or done: this is ordinal 196, not a 5th item; it is not a milestone; and it changes no definition, assumption, scope or status passage. I read in full:
- **appH**
  - L13-48: A ledger head.
  - L136-208: order-Θ² dichotomy, pullback selection, chart-blindness, scalarity dichotomy, the rank-4 stationary point, its Weyl pairs and the local constant-Θ form, including the Heisenberg tuple at L196.
  - L1324-1336: the background gauge term and ghost operator at L1334.
  - L2183-2200: the last A paragraph, the Missing step and the B heading.
  - L2905-3013: the Jordan-cut paragraph, its nonconstant-background clause and its closer.
  - L5826-5840: the existing Stone-von Neumann use.
  - L8318-8334: replica exit (i).
- **ch06** L130-160: the `def:rhoD` context.
- **ch03** L445-470: `rem:ch3-trace-quadratic`, which assumes the irreducible Weyl representation and gives the trace normalisation.
- **ch17** L387-401 and L676-725.

No files were unreadable. I glanced at the visual lead `../visual/swarm/mail/outbox/20261226-09-w4a-left-edge.md` for triage only. Nothing from it is used as evidence.

## Claim under review
The claim has three parts:
- **(i) Exact.** For a Darboux tuple Y the Jordan operators commute and are `Ad_U`-covariant. By Stone-von Neumann every Darboux cut is an `Ad_U` image of the constant-block cut, so the only added datum is a unitary modulo phase.
- **(ii) Selection, as an input.** The Hilbert-Schmidt distance S_h with positive-definite h has critical points `h_{μν}[Y^μ, X^ν−Y^ν] = 0`. To first order the minimiser is unique, `Y−X = −θ₀P_K A`, it depends only on F (hence on C), and it fails for Lorentzian η.
- **(iii) Dressing and gauge.** There is a commuting dressing `J' = σ(J^Y)` with an explicit second-derivative remainder. Linearised gauge directions preserve the cut ranges, exactly up to degree 2 and order by order otherwise.

Target: Problem A. The appH ledger label reads verbatim: "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL." The ch17 entry reads "OPEN; CRITICAL PATH for the matrix-derived label", so there is no discrepancy. The original target is the Missing step at appH L2190-2197. The sub-step is open step (i): the `def:rhoD` algebra on nonconstant backgrounds.

## Checks performed
- **Anchor.** `\paragraph{Missing step.}\r\nAn error-controlled identification of the algebraic inclusion generated` occurs exactly once, at L2190, preceded by `\r\n\r\n`.
- **(1) Commutation.** The identities of L2922-2925 with C = iθ₀·1 give `ad_C = 0`, so `[J,J] = 0`. They also give `[J,ad] = ½(L_C+R_C) = iθ₀`. I re-derived `[J_A,ad_B]` from `[R_A,R_B] = −R_{[A,B]}`. Verified.
- **(2) Covariance and Stone-von Neumann.**
  - I checked `J^{UYU*} = Ad_U J^Y Ad_U*` by hand and with my own superoperator check (residual 3.7e-16).
  - The payload's Darboux-tuple definition states the hypotheses: constant nondegenerate θ₀, an irreducible regular Weyl representation, no multiplicity space. This matches the book's constant block (`rem:ch3-trace-quadratic`: "Assume the irreducible Weyl representation").
  - Under these hypotheses Stone-von Neumann gives existence, and Schur gives uniqueness up to phase. Verified.
  - The rank-4 Weyl pair (ζ,p), whose irreducibility is shown at L164, is a Darboux tuple on L²(ℝ²), so the "including a canonical pair" clause is correct.
- **(3) Selection.**
  - First variation: δS = 2h Tr(i[G,Y^μ]D^ν) = 2i h Tr(G[Y^μ,D^ν]). The h[Y,Y] part vanishes by symmetry, leaving −2i h Tr(G[Y^μ,X^ν]). My own finite-difference check gives −292.208874 (numeric) against −292.208874 (formula).
  - The critical condition `h[Y, X−Y] = 0` has exactly the form Σ w_l[X_l, a_l] of L1334, with background Y, fluctuation a = X−Y and w → h. Note that L1334's w_l are the signs of the Lorentzian contraction, so positive-definite h is the Euclidean-section version. The payload says "with weights h" and lists the Lorentzian form as untreated, which is correct.
  - The Gram-matrix argument for exact reduction holds.
  - The first-order Moyal expansion of C − iθ₀ gives `iθ^{μα}θ^{νβ}F_{αβ}`.
  - Conjugation gives `e^{iG}xe^{-iG} = x + θ∂G`, and K = θᵀhθ is positive definite.
  - The Euler-Lagrange equation ∂K(∂G−A) = 0 gives Y−X = θ(∂G−A) = −θP_K A. The sign checks.
  - Fourier: (P_K A)_β = K^{αγ}k_α(k_γÂ_β − k_βÂ_γ)/(kKk) = −iK^{αγ}k_γF̂_{αβ}/(kKk) with F̂ = i(kÂ−kÂ). This matches the payload.
  - −h ad ad = −h(iθ∂)(iθ∂) = K∂∂ = Δ_K. Verified.
  - The linearised critical condition h[x,θb] = iK∂b matches the Euler-Lagrange equation.
  - With Lorentzian η, K is congruent to η and so indefinite, and S is unbounded below. Verified.
- **(4) Dressing.**
  - For affine f the odd Moyal terms cancel and higher terms vanish, so J f = σf.
  - The second-order term ½·2·(½)(i/2)²θθ∂∂σ∂∂f gives −⅛θθ(∂∂σ)∂∂. As a cross-check it reproduces the book's gf − ¼θ₂²Δf for g = x₃²+x₄².
  - The remainder E has coefficients linear in ∂²σ, so it is first order in the background gradient. [J',E] has the same order and type as ¼ad_C. The "no obstruction at first order" wording is therefore accurate. The existence of some commuting J' is trivial once Y is given; the content is the explicit form of E, and the payload states that form.
- **(5) Gauge behaviour.** For quadratic σ, ad^X is an exact first-order differential operator. Supports are preserved: if u = 0 a.e. outside R, then ∇u = 0 a.e. there. The claim covers only degree ≤ 2 exactly and the Moyal expansion term by term, and it is stated as covariance (cut → Ad_U cut), not invariance. Verified.
- **(6) Route (c).** It is rejected correctly: a recovery map or conditional expectation needs the subalgebra the package is constructing. This appears only in the proposal, not the payload.
- **Scripts.**
  - `verify_282.py` (sha1 bec9ba5c…) with default parameters: SUMMARY 29/29 PASS, byte-identical to `verify_282.out`.
  - Off-default run (scratch copy `C:/Users/redgi/AppData/Local/Temp/claude/s/392331639496/scratchpad/v282_off.py`): grid n=8 with a different box, seeds shifted in V1/V4, a near-degenerate h (eigenvalue about 1e-4), and θ₀ with weak 12/34 coupling and θ^{34} = 0.05. Result: 29/29 PASS. V4.2 min 1.59e-2 ≥ 0, V4.4 2.0e-14, V4.6 0.89, V4.7 S < 0.
- **Generator and kit.**
  - `payload_kit.py selftest`: SELFTEST PASS (23 controls).
  - `make_payload_r1.py` (sha1 b916dc90…) writes only into the proposal folder. Guards CLEAN, all controls FIRED, INS 69b1bb7a…/8085 B, POST 3597d100…/1587347 B.
  - My own POST, spliced from the live PRE and the LF source: INS `69b1bb7a56da21b829227a6da2b5d65d5eb2aaba`/8085, POST `3597d10035291fa224c7d302a8c02e3ead17b95a`/1587347. This matches the pack. The join is `A.\r\n\r\n` + payload + `\r\n\r\n\paragraph{Missing s…`, with no bare LF, no non-ASCII bytes and no trailing whitespace.
  - `payload_kit.py cert` run out of repo: rc [0,0,0,0], 0 undefined citations or references, 0 multiply defined, Overfull total 0 (>2pt: 0), 647 pages, probe 1, diff-check control FIRED, CERT PASS.
- **Right margin.** Zero Overfull boxes. The longest inline math (the first-variation expression) sets within the line.
- **Labels.** `sec:status-B`, `ass:emergent-op` and `def:rhoD` are each defined exactly once. The package adds no labels, citations or bib entries.
- **Literature.** No new citations, so `citecheck` was not applicable. Stone-von Neumann is used uncited, as at L5836.

## Findings
No blocking or major findings. The minor items below are optional and not required; they are recorded for a later correction batch.

- **Minor, optional: causal clause.** Location: (iii), "Since ½(σ⋆f+f⋆σ)=σf for affine f, the operators J'_μ=σ^μ(J^Y) commute, …". The affine identity explains why J^X − J' annihilates affine images. It does not explain why J' commutes, which holds because J' is a function of a commuting tuple. Nobody will be misled. Smallest fix if revised: "The operators J'_μ=σ^μ(J^Y) commute, and since ½(σ⋆f+f⋆σ)=σf for affine f, J^X_μ−J'_μ annihilates …".
- **Minor, optional: θ₀ left implicit.** Location: (ii), "on Darboux tuples Y with Y−X Hilbert–Schmidt". The θ₀ is fixed in the preceding sentence and only implied here. A possible fix is "on Darboux tuples Y with this θ₀ and Y−X Hilbert–Schmidt".
- **Minor, optional: Laplacian sign.** Location: "Δ_K = −h ad ad is the matrix Laplacian of x". The ghost operator of L1334 is h ad ad = −Δ_K. The formula is explicit, so there is no ambiguity; only the name's sign convention differs.
- **Minor, follow-up, not this package: stale wording elsewhere.** After integration, ch06 L143-146 ("the algebra is not constructed") and appH L8325-8327 ("on nonconstant backgrounds it is not constructed") stay literally true, since the construction needs an input and holds only to first order. A one-clause pointer to the new paragraph could go to a later correction batch. That would touch a definition-context passage and so trigger rule 3(c).

## Scope of what is established
- **Exact identities (C1, C2, C4, C5).** Commutation and covariance of the Darboux-tuple Jordan cut; the first-variation formula and the critical-point = background-gauge condition; covariance; reduction to package 281 at constant Θ.
- **Exact given a standard theorem (C3).** Darboux cuts form one `Ad_U` orbit, so the added datum is a unitary modulo phase.
- **Conditional on the input (C6, C7).** The first-order unique minimiser −θ₀P_K A, which depends only on C; its dependence on h; the failure for Lorentzian η.
- **Exact for polynomial symbols, asymptotic otherwise (C9, C10).** The dressing and the preservation of cut ranges.
- **Input (C8).** Selection by S_h with positive-definite h.
- **Open.** Derivation of the selection from the matrix theory; existence and uniqueness beyond first order; the Lorentzian weights; backgrounds outside the class, including the rank-4 point; the state about X; the electric centre and gauge-invariant subalgebra; any modular identification.

Classification: PROGRAMME-CONDITIONAL. Problem A stays OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. No label changes.

Next avenues, ranked:
1. **Remove input C8.** Test whether the critical condition `h[Y, X−Y] = 0` is the Faddeev-Popov background-gauge slice of the Gaussian integral about X, with h fixed to the Euclidean-section δ of the action rather than chosen freely. This would replace a free input with the action's own contraction.
2. **Gauge-invariant subalgebra and electric centre** on the transported cut, using C2, C5 and C10.
3. **Nonlinear existence and uniqueness** by an implicit-function or Moser argument on the unitary orbit, with Δ_K elliptic.
4. **Gaussian state and first-order area-term shift** on the transported cut. This is gated on B's hypotheses.
5. **Lorentzian weights.** Gated on Problem E. Currently only the no-minimum statement exists.

## Recommended disposition
Integrate as-is.

Integrator instructions:
1. Re-hash the live `chapters/appH-microscopic-proofs.tex`. It must be sha1 `0466aa29afde5b2609222458723229d7d1b9bd2a`, 1579262 B. If it differs, stop and re-anchor.
2. Confirm the two-line anchor `\paragraph{Missing step.}` / `An error-controlled identification of the algebraic inclusion generated` occurs exactly once.
3. Insert `proposals/282-a-nonconstant-jordan-cut/payload_r1.crlf.tex` (sha1 `69b1bb7a56da21b829227a6da2b5d65d5eb2aaba`, 8085 B, CRLF) immediately before the anchor. Equivalently, copy `appH-microscopic-proofs-spliced-r1.tex`.
4. The POST must be sha1 `3597d10035291fa224c7d302a8c02e3ead17b95a`, 1587347 B.
5. Run `python scripts/build_check.py`. It must show 0 undefined or multiply-defined references and no Overfull \hbox above 2pt.
6. Refresh the digest. No other file changes. ch06 and appH L2997-3001 and L8325-8327 stay untouched.

Ledger wording: "196 | 282-a-nonconstant-jordan-cut r1 | ACCEPT | appH sec:status-A, new paragraph before Problem A's Missing step: Jordan cut on nonconstant backgrounds through a Darboux tuple. Exact commutation, Ad_U covariance and Stone-von Neumann orbit (one unitary mod phase); Hilbert-Schmidt selection S_h with positive-definite h (input) whose critical points are the background gauge condition, unique first-order minimiser Y-X = -theta_0 P_K A depending only on C, no minimum for Lorentzian eta, rank-4 point outside class; commuting dressing with exact second-order remainder for quadratic symbols; linearised gauge range preservation. PROGRAMME-CONDITIONAL; Problem A remains OPEN; no label change."

## Corrected snippet
None required.
