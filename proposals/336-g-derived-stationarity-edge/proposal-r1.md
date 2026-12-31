# Proposal 336-g-derived-stationarity-edge, round 1

## Result

**One-sentence result.** The G-derived Missing-step item (iii) stationarity condition `eq:bdy-EE` of Assumption `ass:bdy-EE` is **not derivable from anything in the current corpus** — every stationarity vocabulary in the manuscript attaches to first-law identities that are automatically stationary (Problem B's exact criterion) or to assumption-use statements, never to a derivation — but its full structural data is now established: the reading algebra (displayed vs literal reading, independence, conjunction), the tube reduction (both readings become single but *different* scalars, only the displayed reading feeds the single-condition role and fixes `K`), the emptiness of the first-law route, the exact content of the ch12 trace-condition exercise (local solvability plus asymptotic `M`-suppression, not identical `M`-independence), and the verified SdS tube geometry (closed forms, series, parameter derivatives) reproducing every recorded value of 329. Item (iii) remains **OPEN**; Problem G remains **OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL**; no label is changed.

**Summary of deliverables.**

1. A complete consumption decomposition (S1–S4) locating item (iii)'s content in S4, the microscopic-dynamics input, with S1 (matrix-theoretic state) and S2 (cut ↔ ∂M boundary data, item (i), Problem A gate) as recorded corpus absences and S3 (matrix-theoretic `S_ent`) as items (i)–(ii).
2. Established reading algebra: the displayed condition `h_ij π^ij = 0` (A) and the literal fixed-volume stationarity condition (traceless part of π vanishing, B) are independent; A∧B ⟺ π = 0; counterexamples `π = diag(0,1,−1)` (A true, B false) and `π = h = diag(−1,1,1)` (B true, A false) in an orthonormal frame; δ√|h| = ½√|h| h^ij δh_ij so fixed volume ⟺ traceless variations.
3. Established tube reduction: on a spherically symmetric tube the invariant symmetric tensors form a two-dimensional space spanned by ξξ and h; for π = P ξξ + Q h the displayed condition is the scalar −Pf+3Q = 0 and the literal condition is P = 0 (f > 0). These are different equations; B's trace is empty (does not fix K); only A supports the ch12 role "a single condition on the integration constant", through C1: K = −4πG_eff τ (329 lineage, re-derived and pack-verified B3). This sharpens 329's R1 tension without resolving it (author-gated).
4. Established vacuity transfer: by Problem B's exact criterion (appH L3774-3790, quoted verbatim below), any first-law-only "derivation" of `eq:bdy-EE` is empty (Σ(0) = Σ'(0) = 0 identically); verified at qubit level in pack Section C (Bloch state, traceless directions, Gell-Mann basis, rank/codimension facts).
5. Established verified tube geometry (pack Section B, 18 checks): K = ½f′/√f + 2√f/r_B with f′ = 2M/r² − 2Λr/3 (sign critical); Σ^ij = a_K(ξξ + (f/3)h^ij), a_K = (r_B−3M)/(r_B²f^{3/2}); ∂K/∂Λ = (9M+Λr_B³−4r_B)/(6f^{3/2}); ∂K/∂M = −a_K/r_B (zero locus: photon sphere r_B = 3M); flat series K = 2/r − M/r² + 0/r³ + (M³/2)/r⁴ + ...; AdS mass first enters at r_B^{-5} with coefficient −Mℓ³. All recorded 329 values reproduced exactly.
6. Fresh corpus census (HEAD cd4bc37 working tree): 210 `stationar*` hits with per-file counts; the symbol S_{\mathrm{HBEV}} occurs 8 times, in ch12 only; the complete label census of `eq:bdy-EE`/`ass:bdy-EE` (13 occurrences, 11 lines, 4 files) contains no derivation; ch06 L471-473 blocks importing Jacobson's maximization language; ch12 L322-326 itself warns that using S_HBEV as a dynamical principle "would confuse a boundary condition with a bulk Ward identity".
7. One correction candidate in already-merged ch12 text: the flat-space anchor "K = 2/r_B + O(r_B^{-3})" is false for M ≠ 0 (first correction is −M/r_B²; the r_B^{-3} coefficient vanishes). Non-load-bearing motivational text; trigger-3 consideration flagged in Milestone assessment; minimal replacement drafted; right-margin scanned.
8. Route map ranked derivation-first per the 2026-11-20 directive: the positive-aimed avenue is the S4 microscopic-dynamics input (gated upstream by item (i)/Problem A), with `G.1loop-eom` (untried, dispatchable) the nearest dispatchable lead; no-go-widening avenues explicitly not proposed.

**No closure is claimed.** This package computes structural data for item (iii) only; it computes nothing for items (i), (ii), (iv).

## Target and status

**Target (verbatim, appH L10096-10097, read live this round):**

> "(iii) a derivation of the stationarity condition~\eqref{eq:bdy-EE} of Assumption~\ref{ass:bdy-EE}; and (iv) the"

within the G-derived Missing-step paragraph (appH L10089-10100), which closes: "...without which \eqref{eq:Leff} stays schematic." (anchor uniqueness re-verified this round: 1 occurrence).

**Problem G ledger label (verbatim, appH L9987-9991):**

> "Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. Reduced-scope results: G-model and G-external support at most a scope-limited model; G remains OPEN and neither satisfies the matrix-derived criterion."

**Problem G Status paragraph (verbatim, appH L9998-10003):**

> "The mechanism is CLOSED CONDITIONALLY under the stated boundary entropy; derivation of the infrared entropy density and stationarity from the matrix theory is OPEN. A boundary-model or externally justified result is programme-conditional and supports only a scope-limited model."

**Chapter 17 completion criterion, item 7 (verbatim, ch17 L743-746):**

> "Problem~G-derived: the infrared boundary entropy density and stationarity relation are derived from the matrix theory, and the \(\Lambda_{\mathrm{eff}}\) scaling or value follows from them. G-model and G-external do not meet this item."

**Chapter 17 completion levels (verbatim, ch17 L505-512):** "G is DERIVED only when the entropy density and stationarity relation are derived from the matrix theory and \(\Lambda_{\mathrm{eff}}\) follows from them. A scaling selected to reproduce a target remains an input. ... boundary stationarity Assumption~\ref{ass:bdy-EE} must likewise be derived rather than retained."

**Chapter 16 inventory (verbatim, ch16 L103-104):** "\ref{ass:bdy-EE} & load-bearing & boundary stationarity sets \(\Lambda_{\mathrm{eff}}\)".

**Frontier records (re-read this round):** `gate_2_problem_G_item_iii` (frontier.yaml L25, L64): "Within G-derived, Missing-step item (iii) (the stationarity condition eq:bdy-EE) ranks ABOVE every further item-(iv) edge." `next_G1` (L263): rank 3, edge "G (Missing-step item (iii), eq:bdy-EE) - NO existing frontier edge id carries it; named by the manuscript and by the granting review", src appH L10095-10096 + review-r2 (329) L93 avenue 3 ("The upstream gating item for any conversion built on it"). `G.dim1` (L11433-11454): attempted-open, "SECOND to its own upstream gate". `G.1loop-eom` (L11455-11469): untried, dispatchable_now "yes", SME R3 lead, template Kumar-Steinacker arXiv:2312.01317 [not independently verified], missing_inputs "stationarity cannot be inherited (appH: fibre K NOT required to solve EOMs); dilaton/anharmonicity extra terms vs appH C_{mu nu lambda}=0". `G.interact` (L11470-11480): untried, item (ii).

**Dependencies.**

- Item (iii) is gated on item (i) (cut ↔ ∂M identification) through the Problem A dependency recorded at appH L10040-10042 (verbatim): "The matrix-derived route through Assumption~\ref{ass:Sent-density} therefore depends on Problem~A, and a derivation chain recorded without this dependency is incomplete." Problem A ranks above all G-derived edges (frontier L11452).
- Item (iii)'s first-law route is governed by Problem B's exact criterion (appH L3774-3790), quoted in full in Research and reasoning §5.
- Per ch17 item 7, even a full derivation of item (iii) does not make G-derived DERIVED: the entropy density (items (i)-(ii)) and the Λ_eff consequence (item (iv)) are jointly required.

**Classification of this package's effect on the target:** item (iii) remains OPEN; G remains PROGRAMME CONDITIONAL; no status, priority or completion label is changed or proposed for change.

## Source reading

**Mode: digest + targeted reads.** `scratch/digest.md` was read at session start. The tree is permanently dirty, and per the standing memory note `make_digest --check` is vacuous as freshness evidence on this tree; accordingly **every quote, anchor, line number and count in this proposal was re-verified directly against the working-tree files at HEAD cd4bc37 during this round** (the census counts were recomputed this round with the exact commands recorded in Verification scripts).

Files and ranges read in full or in targeted ranges this round (all under `C:\Users\redgi\Projects\namcg-lab@gpu`):

- `chapters/appH-microscopic-proofs.tex`: L158-169 (ass:dictionary pullback class), L408-415 ("The matrix measure supplies no selection weight."), L3737-3791 (Problem B ledger label, first-law identity, Missing step, exact criterion paragraph), L9984-10049 (Problem G ledger label, Status, bounded obstruction, Problem A dependency), L10085-10133 (Missing step, Relative-entropy paragraph, "supplies no state on that space" L10127), L10201 (paragraph tail, verbatim re-read this round), L10552/L10605-10607 (f = 1-2M/r house usage).
- `chapters/ch12-hbev.tex`: L70-129 (eq:induced, eq:K, eq:GHY-again, eq:SHBEV), L160-274 (eq:BY, ass:bdy-EE/eq:bdy-EE L184-193, tube anchors L195-200, thm:Leff, proof sketch, dimensional remark, "What the theorem does not claim"), L318-326 (S_D/S_HBEV table tail + Ward sentence), L350-377 (exercises incl. the trace-condition item L364-367).
- `chapters/ch17-agenda.tex`: L495-512 (G completion levels), L713-752 (DERIVED definition + critical-path enumerate; item 7 at L743-746).
- `chapters/ch16-falsifiers.tex`: L100-105 (inventory rows).
- `chapters/ch06-entanglement-equilibrium.tex`: L468-475 (maximum-vs-saddle caveat, verbatim re-read this round).
- `MILESTONE.md`: full (5 triggers; routine list).
- `reports/graph/frontier.yaml`: targeted reads only (file too large for a full read): L25, L64, L259-268 (gate records, chain-2 queue, next_G1, not_queued, derivation-first qualification), L11433-11480 (G.dim1, G.1loop-eom, G.interact).
- `reports/ledger.md`: records 327-335 region (by-slug records; targeted).
- `proposals/329-g-dim1-boundary-to-bulk-conversion/review-r2.md`: L25-54 (recorded values, hand re-derivations, anchors, ranked avenues).
- `namcg-book7.tex`: L1-40 (preamble geometry for the margin scan).
- Whole-directory census scripts run over `chapters/*.tex` (commands in Verification scripts).

No file in the reading list was unreadable. No full scan of every `chapters/**/*.tex` is claimed; this proposal changes no definition, assumption, scope statement or status passage, so the full-scan triggers of the source-reading protocol do not apply.

## Research and reasoning

### 1. What eq:bdy-EE is and why it matters

Assumption `ass:bdy-EE` (ch12 L184-193) states, verbatim: "The physical vacuum is a stationary point of \(S_{\mathrm{HBEV}}\) at fixed boundary volume element, in the sense that the trace-adjusted boundary stress vanishes," displayed as eq:bdy-EE: `h_{ij}\pi^{ij}=0`, where π^ij is given by eq:BY (ch12 L171-179):

```latex
\pi^{ij}=\frac{1}{8\pi G_{\mathrm{eff}}}\left(K^{ij}-K h^{ij}\right)-T_{\mathrm{bdy}}^{ij}-\frac{2}{\sqrt{|h|}}\frac{\delta S_{\mathrm{ent}}}{\delta h_{ij}}
```

(quoted from the file; notation as in ch12). It is load-bearing (ch16 L103-104: "boundary stationarity sets Λ_eff"), required by ch17 item 7 and by ch17 L510-512 ("must likewise be derived rather than retained"), and it is the upstream gate for every item-(iv) conversion (frontier L11441, L11452; 329 review-r2 L93 avenue 3). ch12's proof sketch uses it at L235: "Imposing~\eqref{eq:bdy-EE} fixes the constant."

### 2. Consumption decomposition: where item (iii)'s content lives

A derivation of eq:bdy-EE "from the matrix theory" consumes four objects:

- **S1 — a matrix-theoretic vacuum state.** Corpus absence, recorded: appH L10127: "it supplies no state on that space" and "The state, l_c and the subgroup of the frame average are therefore supplied inputs; none is fixed by the integral here."; appH L408: "The matrix measure supplies no selection weight."
- **S2 — boundary data via the dictionary** (cut ↔ ∂M identification): item (i), gated on Problem A (appH L10040-10042, quoted above; also appH L10034-10036: "reducing it to the local form~\eqref{eq:Sent-exp} requires a dictionary-type identification of the cut with \(\partial M\), which is not derived").
- **S3 — the matrix-theoretic boundary entropy density**: items (i)-(ii) (interacting condensate sector, α₁, α₂; appH L10093-10096).
- **S4 — the stationarity mechanism itself**: the dynamical statement whose boundary variation yields the trace condition. **This is item (iii)'s content**, and it has no starting point anywhere in the corpus (census, §7).

Items (i)-(ii) are the entropy-density side (S1-S3); item (iii) is S4. This package establishes everything that is *knowable about S4 without solving it*: its reading algebra, its reduction on the tube, its vacuity via the first law, its exercise content, and the geometry on which it would act. The positive-aimed follow-up must supply S4 from microscopic dynamics.

### 3. Reading algebra (established; pack checks A1-A5)

Fixed boundary volume element means δ√|h| = 0; since δ√|h| = ½√|h| h^ij δh_ij (pack A2, numeric with finite-difference check, positive-definite diagonal h with rational entries, six random traceless variations plus a non-traceless tooth), fixed-volume variations are exactly the traceless variations, so literal stationarity requires the traceless part of π^ij to vanish.

The displayed condition A: `h_ij π^ij = 0`, and the literal condition B: traceless part of π^ij = 0, are **independent**; A∧B ⟺ π^ij = 0 (pack A3: symbolic solve of A∧B gives only π = 0). Counterexamples in an orthonormal frame (h^i_j = diag(−1,1,1)): π = diag(0,1,−1) has A true, B false; π = h has B true, A false (trace = −1+1+1 = 1 ≠ 0).

On a spherically symmetric tube (ξ = ∂_t the timelike Killing field, f = f(r_B)), the invariant symmetric two-tensors form a two-dimensional space with basis {ξξ, h} (equivalently {ξξ, q}, q^ij = h^ij + f⁻¹ξξ the inverse sphere metric; pack A4a: q^ij = diag(0, 1/r², 1/(r²s²))). Writing π = P ξξ + Q h (pack A4e: the change of basis aξξ + c q gives P = a + c/f, Q = c, verified by symbolic solve):

- trace: π^i_i = −Pf + 3Q (pack A4b), so **A ⟺ −Pf + 3Q = 0**;
- traceless part: P·E with E = ξξ + (f/3)h, and E ≠ 0 for f > 0 (pack A4c/A4d: E^tt = 2/3, E^θθ = f/(3r²) ≠ 0), so **B ⟺ P = 0** (f > 0).

These are different scalar equations (pack A5: B leaves the trace free — d/d(K·b) of the trace is 3 ≠ 0 — while A fixes the combination; only A, with eq:BY and h^i_i = 3, gives C1: K = −4πG_eff τ, τ the trace of the remaining eq:BY terms; pack B3 verifies C1 symbolically with real K and positive G_eff, τ).

**Consequence (established):** on the symmetric tube the two readings are single equations but distinct; B's trace is empty and B does not fix K, so B cannot play the ch12 role ("a single condition on the integration constant ... That constant is Λ_eff", ch12 L198-200); A plays that role through C1. This sharpens 329's R1 (two-readings tension) with a precise algebraic statement of what is at stake, but does not resolve R1: the choice of operative reading is author-gated (frontier L11445 records R1 as "SURFACED FOR THE AUTHOR"; 329 adopted reading A on four corpus grounds, wording not edited).

### 4. The operative reading used in this package

Per 329's recorded analysis (review-r2 L90-96 and R1 finding), **reading A (the displayed trace condition) is taken as operative** for the structural data in this package, with the tension flagged for the author (see Author decision needed). Grounds recorded in 329 and re-checked here: (1) eq:bdy-EE is *displayed* as `h_ij π^ij = 0` and the assumption text says "in the sense that the trace-adjusted boundary stress vanishes" — the displayed equation is the stated content; (2) ch12's single-condition role and thm:Leff's conclusion require a condition that fixes K, which B does not (§3); (3) C1 (K = −4πG_eff τ) is derivable from A + eq:BY + h^i_i = 3; (4) the Exercise-4/trace-condition claim (constrains Λ_eff rather than M) is a statement about the displayed trace condition. No wording of ass:bdy-EE is edited by this package.

### 5. Vacuity of the first-law route (established identity; transfer conditional; pack Section C)

Problem B's exact criterion (appH L3774-3790, verbatim, key sentences):

> "Write \(H_D^{(0)}=-\ln\rho_D^{(0)}\) and, for a path \(\rho_\epsilon\) of states, \(\Sigma(\epsilon)=-S(\rho_\epsilon)+\langle H_D^{(0)}\rangle_\epsilon\). Then \(\Sigma(0)=0\) and \(\Sigma'(0)=0\) identically, \(\Sigma\) being the relative entropy \(S(\rho_\epsilon\|\rho_D^{(0)})\): the fixed-algebra first law above is the automatic stationarity of a nonnegative functional, carries no stationarity information, and \(\delta S_D=0\) is exactly the additional condition \(\delta\langle H_D^{(0)}\rangle=0\). \(\delta S_D=0\) cannot hold on all traceless symmetric variations unless \(H_D^{(0)}\) is a multiple of the identity ... the allowed class then lies in the codimension-one subspace of dimension \(N(N+1)/2-2\) ... the non-scalar-ness of \(H_D^{(0)}\) is not derived here."

The identity Σ(0) = Σ'(0) = 0 is state-independent algebra (pack C1a/C1b verify it at qubit level: Bloch state with r = 0.6, H₀ = −ln ρ₀, family ρ_ε = (ρ₀ + εX + ε²Y)/Tr, Σ(0) = Σ'(0) = 0, Σ ≥ 0, first law dS/dε|₀ = Tr(ρ′₀H₀) with Tr(X) = 0.0194, S(ρ₀) = 0.5004). Pack C2-n2/n3 verify the codimension facts: for non-scalar H₀ the kernel of δρ ↦ Tr(δρ H₀) on the traceless symmetric subspace has codimension 1; for H₀ = Id all pairings vanish.

**Transfer to item (iii) (conditional):** any proposed derivation of eq:bdy-EE whose only input is a first law / variational identity of the S_HBEV or S_D type is empty — the stationarity is automatic. The content of a genuine derivation must be the boundary analogue of δ⟨H^(0)⟩ = 0, i.e. a dynamical condition on the geometric boundary block coming from the microscopic theory (S4); and if the derivation is to hold under *all* traceless variations, the same criterion forces either a scalar boundary modular exponent or a codimension-one allowed variation class. This transfer is conditional until the tube cut is identified with ∂M (item (i), Problem A gate), because the variation class on the boundary side is only defined through that identification.

Corpus support that this is the intended architecture: ch12 L322-326 (verbatim): "Using \(S_{\mathrm{HBEV}}\) to kill \(m_T\) would confuse a boundary condition with a bulk Ward identity. The architecture is intentional." And ch06 L471-473 (verbatim): "That \(S_D\) is a maximum rather than a saddle. Jacobson's original language is maximization at fixed volume; the identities used below need only first-order stationarity." — the maximization-language route is explicitly disowned by the corpus.

### 6. Verified tube geometry and the exact content of the trace-condition exercise (established; pack Section B)

Geometry (conventions of eq:induced and eq:K, K_ij = ∇_(μ n_ν) e^μ_i e^ν_j, plus-sign convention as in ch12; n_r = 1/√f; verified by programmatically computed Christoffels, pack B1):

- f = 1 − 2M/r − Λr²/3; **f′ = 2M/r² − 2Λr/3** (sign critical: with the wrong sign, none of the recorded 329 values reproduces; pack B1 and B2e1-5).
- K = ½f′/√f + 2√f/r_B; K_ijK^ij = ¼f′²/f + 2f/r_B²; R^(3) = 2/r_B² (pack B1b/B1c; all recorded 329 values reproduced: de Sitter (0, 0.07, 1.7): K = 1.09503589, K_ijK^ij = 0.64706208, R₃ = 0.69204153; SdS (0.37, 0.11, 1.9): K = 0.77535708, Σ² = 0.06676911; flat case A (r_B = 1, M = 0): K = 2, Λ_eff = 0; case B: K = 2, Λ_eff = −0.25, R = −1 = 4Λ; AdS (ℓ = 1, M = 0, r_B = 10): K = 3.005012).
- Σ^ij = a_K(ξ^iξ^j + (f/3)h^ij) with a_K = (r_B − 3M)/(r_B²f^{3/2}) (pack B1c, both components via radsimp).
- ∂K/∂Λ = (9M + Λr_B³ − 4r_B)/(6f^{3/2}) (numeric −1.772057 at the SdS point; pack B4a, symbolic + numeric).
- ∂K/∂M = (3M − r_B)/(r_B³f^{3/2}) = −a_K/r_B (numeric −0.348343 at the SdS point; zero locus r_B = 3M, the photon sphere; pack B4b).
- Series (pack B2b/B2c/B2d): flat (Λ = 0): K = 2/r − M/r² + 0/r³ + (M³/2)/r⁴ + (5M⁴/4)/r⁵ + ...; AdS M = 0: K = 3/ℓ + ℓ/(2r²) + 0/r³ + (ℓ³/8)/r⁴ + ...; AdS M ≠ 0: the u³ coefficient (r^{-3}) is exactly 0 and mass first enters at u⁵ (r^{-5}) with coefficient −Mℓ³ (numeric cross-check: K(ℓ = 1, M = 0.1, r_B = 10) = 3.005011373 vs pure AdS 3.005012267, difference −8.94e−7).

**Exercise content (established).** The ch12 trace-condition exercise (L364-367: "Reduce~\eqref{eq:bdy-EE} on a spherically symmetric tube \(r=r_B\) in Schwarzschild--de Sitter and show that it constrains \(\Lambda_{\mathrm{eff}}\) rather than \(M\)") holds in the following precise sense, and not in a stronger one:

- **Local solvability (holds):** ∂K/∂Λ ≠ 0 generically (pack B4a numeric; B4c: K is strictly decreasing in Λ on the relevant domain, f > 0), so given (M, r_B, τ) the displayed trace condition A (equivalently C1: K = −4πG_eff τ) determines Λ_eff locally and uniquely by the implicit function theorem; pack B4c verifies the round trip by bisection (Λ ∈ (−0.5, 0.4), recovers Λ = 0.11 to 1e−9) and the FD slope match −(∂K/∂M)/(∂K/∂Λ) to 1e−3 at dM = 1e−4.
- **Asymptotic M-suppression (holds):** the M-dependence of K is subleading at large r_B in both asymptotics: order r_B^{-2} with coefficient −M in flat space, order r_B^{-5} with coefficient −Mℓ³ in AdS (pack B2b/B2d). So the Λ_eff condition is dominated by the geometric/Λ sector at large tubes.
- **Identical M-independence (fails):** ∂K/∂M = −a_K/r_B ≠ 0 except exactly on the photon sphere r_B = 3M (pack B4b). M does not drop out of the condition; it is only asymptotically suppressed and locally solvable-around.

This is the exact content the DRAFT insertion records; it neither claims the exercise is false nor strengthens it beyond what is verified.

### 7. Corpus-absence census (established; fresh counts at HEAD cd4bc37)

Recomputed this round with the recorded commands (Verification scripts):

- `tationar` (catches stationary/stationarity/stationar-): **210** hits in `chapters/*.tex`: appH 171, ch06 10, ch17 10, ch12 7, ch14 2, ch18 2, and exactly 1 each in appE, appJ, ch01, ch02, ch05, ch07, ch11, ch16; **zero** in ch03, ch04, ch08, ch09, ch10, ch13, ch15.
- Symbol `S_{\mathrm{HBEV}}`: **8** occurrences, in **ch12 only**. The 9 `HBEV` occurrences outside ch12 (appB L215, appE L201, appH L9984 section title and L10129 def:HBEV reference, ch01 L288, ch02 L190, ch08 L276, ch11 L356, ch16 L284) are name/acronym/label references, none a variational use.
- Complete label census of `eq:bdy-EE`/`ass:bdy-EE` (13 occurrences on 11 lines, 4 files): definitions ch12 L185 (ass) and L190 (eq); uses ch12 L198 (tube reduction), L204 (thm:Leff hypothesis), L235 (proof sketch), L241 (proof sketch), L365 (exercise prompt); appH L10097 (Missing step, both labels), L10201 (non-discharge statement, ass); ch16 L103 (inventory); ch17 L511 (agenda requirement). **None is a derivation**: every non-defining site is a statement, an assumption-use, a missing-step reference, an inventory row or an agenda requirement.
- `saddle`: appH 25, ch06 1 (the disownership caveat, quoted in §5), ch09 2; `xtremis`: appH 3; `maximum`: appD 2, appH 9, ch06 1; `minimi`: appH 26. None attaches a variational principle to S_HBEV or to eq:bdy-EE.

**Bounded negative (precise hypothesis class).** Within the hypothesis class "the current corpus as it stands at HEAD cd4bc37", no derivational content for eq:bdy-EE exists: the assumption is nowhere derived, the functionals that could stationarize are either first-law-automatic (§5) or explicitly disowned as dynamical principles (ch12 L322-326), and the only stationarity statements about the boundary are uses of the assumption. This is a census over the corpus, not a no-go for the programme: it bounds what is *currently available*, not what is derivable from the matrix theory once S1-S4 are supplied. Per the author directive, the bound is recorded together with the ranked open avenues (§9).

### 8. ch12 anchor observation (correction candidate; non-load-bearing assessment)

The tube-anchor sentence at ch12 L195-197 currently reads "with \(K=2/r_B+O(r_B^{-3})\) in asymptotically flat space". By the verified flat series (pack B2b: coefficients [0, 2, −M, 0, M³/2] in u = 1/r_B), the expansion is K = 2/r_B − M/r_B² + 0/r_B³ + (M³/2)/r_B⁴ + ..., so for M ≠ 0 the first correction is −M/r_B² and the stated O(r_B^{-3}) remainder is false (it would require the r_B^{-2} coefficient to vanish, which holds only for M = 0). The AdS anchor "K=3/\ell_{\mathrm{AdS}}+O(r_B^{-2})" is correct (first correction ℓ/(2r_B²); with M ≠ 0 mass still enters only at r_B^{-5}).

Assessment: the sentence is motivational text introducing the reduction claim ("reduces to a single condition on the integration constant"); the reduction itself is independently verified (pack B4c local solvability; C1 chain) and does not depend on the stated K expansion. The correction is a series-coefficient correction to non-load-bearing text. A minimal replacement is drafted in Proposed changes (Change 2), anchored on the unique string "K=2/r_B+O(r_B^{-3})" (1 occurrence in `chapters/`; "2/r_B" itself occurs exactly once in all of `chapters/`, re-verified this round, so no stale copies exist elsewhere). Whether this engages MILESTONE trigger 3 ("already-merged/accepted claim wrong") is for the gatekeeper; my assessment is routine (MILESTONE routine list: "dimensional or sign corrections to non-load-bearing text"). It is presented as a candidate, not integrated, and no status or label is touched.

### 9. Route map (derivation-first ranking, per the 2026-11-20 directive)

For each avenue: what it would yield, its hypotheses, and its rank. Positive-aimed avenues (success criterion: derivation-grade data for a named missing step) rank above avenues whose only plausible outcome is the same no-go in a wider named class, which are recorded at the bottom and not proposed as the next package.

**Rank 1 — S4 microscopic-dynamics input (the true content of item (iii)).** Success criterion: a derivation of the boundary stationarity scalar from the matrix-theoretic dynamics whose boundary variation produces it — the boundary analogue of δ⟨H^(0)⟩ = 0 (§5), not an assumption, not a first law (vacuous). Hypotheses it must satisfy: it needs S1 (a state; corpus absence appH L10127, L408) and S2 (the cut ↔ ∂M identification; item (i), Problem A gate, appH L10040-10042) and S3 (the entropy density; items (i)-(ii)). **This avenue is gated upstream**: Problem A ranks above all G-derived edges (frontier L11452), and the 2026-11-20 directive says to attack the upstream gating problem before running further dependent edges. What transfers from this package when it lands: the reading algebra (§3) fixes which scalar must be derived; C1 fixes its relation to K; §5 fixes the exact additional condition to derive; §6 fixes the geometry on which it will act; the vacuity criterion kills any first-law-only proposal instantly. Status: **not proposed as the next package** (upstream gate), recorded as the target.

**Rank 2 — G.1loop-eom (untried, dispatchable now).** Frontier L11455-11469: boundary stationarity as one-loop EOM stationarity on the product background, template Kumar-Steinacker arXiv:2312.01317 [not independently verified], with the appH product-background supertrace/factorization passages. Recorded caveats (verbatim from missing_inputs): "stationarity cannot be inherited (appH: fibre K NOT required to solve EOMs); dilaton/anharmonicity extra terms vs appH C_{mu nu lambda}=0". Success criterion: a one-loop effective-action stationarity whose boundary-block variation yields the scalar of §3 reading A. This is the nearest dispatchable positive-aimed lead for item (iii), but it exceeds this package's evidence boundary (it requires the one-loop computation itself and resolution of the two recorded caveats); it is recorded for the orchestrator's queue, not attempted here. Note: the frontier closure_note for this edge cites appH L8392-8393, which is STALE (that region is a heat-kernel table); the live pointer for item (iii) is appH L10095-10097 (re-verified this round). frontier.yaml is outside my writable folder; recorded for the orchestrator.

**Rank 3 — cut-state computation for Σ(ε) (needs item (i)).** Success criterion: explicit evaluation of the relative-entropy functional of §5 on the cut-state family, with the traceless-variation kernel computed on the actual cut algebra. Blocked by S2 (Problem A gate). The qubit-level template exists (pack Section C) but the tube cut ↔ ∂M identification is unavailable, so any computation here would be for an auxiliary algebra, not for the boundary class — recorded, not pursued.

**Rank 4 — the reading question R1 (author/STRUCTURAL-gated).** Sharpened, not resolved, by this package: §3 establishes precisely what is at stake (B's trace is empty; only A feeds the single-condition role; A∧B ⟺ π = 0 is strictly stronger than anything stated). The operative-reading choice changes what "derive eq:bdy-EE" means for item (iii) and for any future S4 derivation. Author decision needed; no wording edited (frontier L11445: "wording NOT edited"; author/M5 territory per the external-lead disposition at frontier L11454).

**Rank 5 (bottom, on the record, NOT proposed) — G-external scope-limited model.** Outcome: the same bounded negative in a class the manuscript already records as not meeting the criterion (ch17 L502-504; appH L9989-9991). Per the directive, avenues whose only plausible outcome is the same no-go in a further named class are not proposed while anything positive-aimed is open.

**Also on the record, NOT proposed (no-go-widening).** (a) Extending the corpus census to further files or to `reports/`/`proposals/`: the 13-occurrence label census of §7 is already complete over `chapters/`, and a wider scan sharpens a statistic of an object the integrated text records as carrying no data for the target. (b) First-law variants of a derivation of eq:bdy-EE: all vacuous by the exact criterion (§5); enumerating variants is no-go-widening, not derivation.

### 10. Comparison with the original target

Original target (ch17 item 7 + appH Missing step (iii)): a derivation of the stationarity relation from the matrix theory. This package delivers: the complete structural data of the target (reading algebra, reduction, vacuity criterion, exercise content, geometry), a bounded negative on derivability from the current corpus with its hypothesis class stated, one verified correction candidate in non-load-bearing merged text, and a derivation-first route map for the follow-up. It does **not** deliver the derivation; item (iii) and Problem G are unchanged in every label.

## Claim classification

| # | Claim | Tag |
|---|-------|-----|
| C-1 | Reading algebra: A ⟺ −Pf+3Q=0, B ⟺ P=0 (f>0), A∧B ⟺ π=0, independence counterexamples; δ√|h| identity and fixed-volume ⟺ traceless | established (pack A1-A5, symbolic + numeric) |
| C-2 | Tube reduction: both readings single but different scalars; B's trace empty; only A feeds the single-condition role via C1 (K = −4πG_eff τ) | established on the symmetric tube (pack A4, A5, B3); the *role assignment* it supports is ch12's own text |
| C-3 | First-law route to eq:bdy-EE is empty (Σ(0)=Σ'(0)=0 identically); content must be the boundary analogue of δ⟨H^(0)⟩=0 | established identity at qubit level (pack C1); **conditional** as a constraint on the boundary variation class until item (i) identifies the cut with ∂M |
| C-4 | Codimension facts: kernel of δρ ↦ Tr(δρ H₀) on traceless symmetric variations has codim 1 for non-scalar H₀, all pairings vanish for H₀ = Id | established at qubit level (pack C2-n2/n3); the non-scalar-ness of the boundary modular exponent is **not derived** (corpus records the same limitation for Problem B, appH L3790) |
| C-5 | SdS tube geometry: K closed form, f′ sign, Σ^ij form, a_K, ∂K/∂Λ, ∂K/∂M = −a_K/r_B, photon-sphere locus, flat/AdS series incl. AdS mass at r^{-5} | established (pack B1-B2, symbolic + numeric; all recorded 329 values reproduced) |
| C-6 | Exercise content: local solvability for Λ_eff + asymptotic M-suppression hold; identical M-independence fails | established (pack B4a-B4c) |
| C-7 | Corpus absence: no derivation of eq:bdy-EE exists in `chapters/` at HEAD cd4bc37 (13-occurrence census; 210 stationar* hits; S_HBEV ch12-only) | established census over the stated corpus; **bounded** — not a no-go for the matrix theory |
| C-8 | ch12 flat anchor "2/r_B+O(r_B^{-3})" is false for M ≠ 0; minimal replacement drafted | established (series computation, pack B2b); load-bearing status **conditional on gatekeeper judgment** (my assessment: non-load-bearing, routine) |
| C-9 | Operative reading A for this package's structural data | **input** (329 recorded analysis, re-checked; author-gated R1 unresolved) |
| C-10 | S4 microscopic-dynamics derivation exists in the matrix theory once S1-S3 land | conjecture/mechanism (the programme's own hypothesis; no evidence derived here) |
| C-11 | G.1loop-eom as nearest dispatchable positive-aimed lead | **input** (frontier record; template citation Kumar-Steinacker 2312.01317 not independently verified; recorded caveats stand) |
| C-12 | Item (iii) remains OPEN; G remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL; ch17 item 7 requires items (i)-(iv) jointly | established (manuscript text quoted verbatim) |

## Proposed changes

**Disposition (text-only round).** Per the precedent of 329, 333, 334, 335: this round ships DRAFT blocks in this proposal only. No payload file, no splice, no compile certificate is produced now; if the gatekeeper issues ACCEPT for exactly the text below, integration proceeds through `scripts/payload_kit.py` (splice_before / replace_once anchors, byte accounting, out-of-repo compile certificate) with the anchors re-verified against the tree at integration time. I have made no edit under `chapters/` or `bib/`.

### Change 1 — appH insertion (two paragraphs after the Missing-step paragraph)

**File:** `chapters/appH-microscopic-proofs.tex`

**Anchor (exists, verified unique this round):** insert immediately **before** the line beginning `\paragraph{Relative entropy of a cut state against a Gaussian reference` (1 occurrence in the file). Equivalently: the inserted block goes immediately after the Missing-step paragraph's final sentence "without which \eqref{eq:Leff} stays schematic." (1 occurrence; the paragraph break between them is preserved).

**Kept:** the entire Missing-step paragraph is unchanged; the Relative-entropy paragraph and everything after it are unchanged; no label is touched; ch12 is untouched by this change.

**DRAFT payload (verbatim; CRLF when integrated; references as they will appear in the book):**

```latex
\paragraph{Two readings of the stationarity condition and the emptiness of the first-law route (structural data; exact algebra).}
Assumption~\ref{ass:bdy-EE} imposes stationarity of \(S_{\mathrm{HBEV}}\) of~\eqref{eq:SHBEV} at fixed boundary volume element, stated as the displayed trace condition \(h_{ij}\pi^{ij}=0\) of~\eqref{eq:bdy-EE} for the boundary stress~\eqref{eq:BY}. Read literally, fixed-volume-element stationarity under \(\delta\sqrt{|h|}=\tfrac12\sqrt{|h|}\,h^{ij}\,\delta h_{ij}\) requires the traceless part of \(\pi^{ij}\) to vanish; the displayed and literal conditions are independent, and their conjunction is \(\pi^{ij}=0\) (exact algebra). On a spherically symmetric tube the invariant symmetric tensors form the two-dimensional space spanned by \(\xi^i\xi^j\) and \(h^{ij}\), and for \(\pi^{ij}=P\,\xi^i\xi^j+Q\,h^{ij}\) the displayed condition is the scalar \(-Pf+3Q=0\) while the literal condition is the scalar \(P=0\) for \(f>0\), with \(f=f(r_B)\): on the symmetric tube both readings are single equations, but they are different equations, the literal one leaves the trace \(h_{ij}\pi^{ij}\) free and hence does not fix \(K\), and only the displayed one feeds the role assigned in Chapter~\ref{ch:hbev} of a single condition fixing the integration constant, since with~\eqref{eq:BY} and \(h^i{}_i=3\) it gives \(K=-4\pi G_{\mathrm{eff}}\,\tau\), where \(\tau\) is the trace of the remaining terms of~\eqref{eq:BY} (exact). The first-law route to~\eqref{eq:bdy-EE} is empty by the exact criterion recorded for Problem~B in Section~\ref{sec:status-B}: the functional \(\Sigma(\epsilon)=-S(\rho_\epsilon)+\langle H^{(0)}\rangle_\epsilon\) relative to a fixed reference state satisfies \(\Sigma(0)=\Sigma'(0)=0\) identically, so a derivation must supply the boundary analogue of \(\delta\langle H^{(0)}\rangle=0\), here a dynamical condition on the geometric boundary block, and stationarity under all traceless variations would force either a scalar boundary modular exponent or a codimension-one allowed variation class (exact at the qubit level; conditional as a constraint on the boundary class until the tube cut is identified with \(\partial M\), which is missing step (i)).

\paragraph{Tube geometry behind the trace-condition exercise (structural data; exact).}
For the tube \(r=r_B\) in \(g=-f\,\mathrm{d}t^2+f^{-1}\mathrm{d}r^2+r^2\mathrm{d}\Omega^2\) with \(f=1-2M/r-\Lambda r^2/3\), the conventions of~\eqref{eq:induced} and \eqref{eq:K} give \(K=\tfrac12 f'/\sqrt f+2\sqrt f/r_B\) with \(f'=2M/r^2-2\Lambda r/3\), and the traceless extrinsic curvature takes the form \(\Sigma^{ij}=a_K\,(\xi^i\xi^j+\tfrac{f}{3}\,h^{ij})\) with \(a_K=(r_B-3M)/(r_B^2f^{3/2})\) (exact). Moreover \(\partial K/\partial\Lambda=(9M+\Lambda r_B^3-4r_B)/(6f^{3/2})\) and \(\partial K/\partial M=-a_K/r_B\), the latter vanishing exactly on the photon sphere \(r_B=3M\); the mass enters \(K\) only at order \(r_B^{-5}\) in AdS (coefficient \(-M\ell_{\mathrm{AdS}}^3\)) versus order \(r_B^{-2}\) in asymptotically flat space (coefficient \(-M\)). The claim that~\eqref{eq:bdy-EE} constrains \(\Lambda_{\mathrm{eff}}\) rather than \(M\), posed as a trace-condition exercise in Chapter~\ref{ch:hbev}, holds on this geometry as local solvability of the displayed trace condition for \(\Lambda_{\mathrm{eff}}\) at fixed \((M,r_B)\), with the \(M\)-dependence asymptotically suppressed, and not as an identical \(M\)-independence (exact). Missing step (iii) is the microscopic-dynamics input itself. It remains OPEN, no assumption is discharged, and Problem~G remains open and PROGRAMME CONDITIONAL.
```

**Macro/style checks done:** `G_{\mathrm{eff}}` (appH house macro; `\Geff` is ch12-only, 0 occurrences in appH); `\mathrm{d}` with braces (house style, e.g. appH L7362, L8853); `\ell_{\mathrm{AdS}}` matches ch12 L197; labels referenced: `ass:bdy-EE`, `eq:SHBEV`, `eq:bdy-EE`, `eq:BY`, `ch:hbev`, `sec:status-B`, `eq:induced`, `eq:K` — all verified defined exactly once in the current tree (ass:dictionary-family check pattern used: label_index grep per label); no new label is introduced; no hard-coded numbers; the status sentence pattern matches appH L10201 ("Problem~G remains open and PROGRAMME CONDITIONAL.").

**Scope of the inserted text (what it does not claim):** it does not claim eq:bdy-EE is derived; it does not claim the reading question is resolved (reading A is used as operative, consistent with 329, with the tension recorded for the author); it does not claim the codimension transfer beyond the conditional tag; it changes no status, priority or completion label.

### Change 2 — ch12 minimal correction candidate (single fragment)

**File:** `chapters/ch12-hbev.tex`

**Anchor (exists, verified unique this round):** the string `K=2/r_B+O(r_B^{-3})` occurs exactly once in `chapters/` (ch12 L196). The surrounding sentences are kept verbatim.

**Replacement fragment (old → new):**

- old: `\(K=2/r_B+O(r_B^{-3})\) in asymptotically flat space and`
- new: `\(K=2/r_B-M/r_B^{2}+O(r_B^{-4})\) in asymptotically flat space (exactly \(2/r_B\) for \(M=0\)) and`

**Resulting sentence (full context, for the gatekeeper):**

> "On an asymptotically simple tube of radius \(r_B\), with \(K=2/r_B-M/r_B^{2}+O(r_B^{-4})\) in asymptotically flat space (exactly \(2/r_B\) for \(M=0\)) and \(K=3/\ell_{\mathrm{AdS}}+O(r_B^{-2})\) in AdS, equation \eqref{eq:bdy-EE} reduces to a single condition on the integration constant in the bulk Einstein equation with a cosmological term. That constant is \(\Lambda_{\mathrm{eff}}\)."

**Kept:** the AdS anchor, the reduction claim, "That constant is Λ_eff.", and everything else in ch12. **Justification:** pack B2b (flat series coefficients [0, 2, −M, 0, M³/2]) — the stated O(r_B^{-3}) remainder is false for M ≠ 0; the replacement is exact to the computed order (the r_B^{-3} coefficient is 0, so the remainder after −M/r_B² is genuinely O(r_B^{-4})). **Trigger-3 flag:** this is already-merged text containing a false series claim; see Milestone assessment for my routine/non-load-bearing assessment and the gatekeeper's decision. **Not a status change; not a label change.**

### Stale-passage check

- `2/r_B` occurs exactly once in all of `chapters/` (ch12 L196) — re-verified this round; no other file carries the flat K expansion.
- The 13-occurrence label census (§7) confirms no other passage states or uses the K expansion in a way Change 2 would stale.
- No other correction candidate was found in the passages read.

### Frontier bookkeeping observation (for the orchestrator; not actionable by me)

`G.1loop-eom`'s closure_note (frontier L11466) cites "appH L8392-8393" for item (iii); that region is stale (heat-kernel table). The live pointer is appH L10095-10097 (verified). `reports/graph/frontier.yaml` is outside my writable folder; recorded only.

## Verification scripts

**Pack:** `proposals/336-g-derived-stationarity-edge/verify_336_r1.py` (28,025 bytes, sha256 `487c36a55b79dd2054627eaeb228357bd79a60a7740537999fc796773643987c`). 31 checks in three sections: A (reading algebra, 9 checks), B (tube geometry and C1/C2 chain, 18 checks), C (qubit-level first-law vacuity and codimension, 4 checks). Deterministic (seeds: `random.seed(336)`, `np.random.default_rng(336/338/339)`). ASCII-only source.

**Reproduction pack (exact commands and expected invariant outputs):**

```
cd proposals/336-g-derived-stationarity-edge
python -I -B verify_336_r1.py
```
Expected: 31 lines of the form `[ok] <cid> ...`, then
`BATTERY: 31/31 checks passed, 0 failed.` and `RESULT: ALL CHECKS PASS`, exit code 0.
Captured output: `output_verify_336_r1.txt` (2,904 bytes, sha256 `3e3a5fc8ffd5b71df0e1b122e39b2600c47e0a44b638d945b9fc53e29ada69a7`).

```
python -I -B verify_336_r1.py --selftest
```
Expected: 11 lines of the form `[fired] <perturbation> ...`, then
`SELFTEST: 11/11 perturbations fired.` and `SELFTEST: ALL PERTURBATIONS FIRED`, exit code 0.
Captured output: `output_verify_336_r1_selftest.txt` (1,073 bytes, sha256 `c76552bdd5b4982ec9bf4064dbe603183589f8d2986dcaca7abe860528f237c6`).
The 11 perturbations (each must flip its check to fail when injected): A1 Jacobi factor-2; A2 skip-traceless-projection recomputation; A3 claim B(π_A); A4 contradictory Eq(1/2, 0) cross-tensor span; B1 K sign flip; B2 drop −Mu² term; B3 −2πGτ coefficient; B4 wrong ∂K/∂Λ formula; B5 spurious +K/3 in C2; C1 unprojected direction; C2 rank-2 kernel.

**Key numeric invariants for mechanical re-check (off-default values the gatekeeper may substitute):**

- B4a: ∂K/∂Λ at (M, Λ, r_B) = (0.37, 0.11, 1.9): numeric **−1.772057** (< 0).
- B4b: ∂K/∂M at the same point: numeric **−0.348343**; identity ∂K/∂M = −a_K/r_B; zero locus r_B = 3M.
- B4c: bisection round trip recovers Λ = 0.11 to 1e−9; FD slope matches −(∂K/∂M)/(∂K/∂Λ) to 1e−3 at dM = 1e−4.
- B2b flat series coefficients in u = 1/r_B: [0, 2, −M, 0, M³/2] (u³ coefficient exactly 0).
- B2d AdS: u³ coefficient 0; u⁵ coefficient −Mℓ³; numeric K(ℓ=1, M=0.1, r_B=10) = 3.005011373 vs pure AdS 3.005012267.
- B2e: recorded 329 values reproduced (de Sitter K = 1.09503589, K_ijK^ij = 0.64706208, R₃ = 0.69204153; SdS K = 0.77535708, Σ² = 0.06676911; case B K = 2, K_ijK^ij = 1.5, Σ² = 1/6, Λ_eff = −0.25; AdS K = 3.005012).
- C1b: Tr(X) = 0.0194, S(ρ₀) = 0.5004 at r = 0.6.
- B5: C2 identity (Λ_eff = ½R^(3) − ⅓K² + ½Σ² + 8πG T_nn, external 3+1 calibration as in 329) residual exactly 0 after `expand`.
- B6: Λ_eff = Λ at the five recorded points.

**Environment:** Python 3.11.9, sympy 1.14.0, numpy 2.4.6. Known sympy subtlety: symbol assumptions affect `subs` matching (Symbol('ell') ≠ Symbol('ell', positive=True) under substitution); call sites pass dictionaries of the actual assumed symbols. On a different sympy version, re-check B2e values first.

**Census commands (re-run for §7 counts):** from `chapters/`:

```
python -I -B -c 'import os,re; ...'   # pattern "tationar" per file -> 210 total; per-file dict as quoted
python -I -B -c '...'                 # pattern r"S_\{\\mathrm\{HBEV\}\}" -> {ch12: 8}
python -I -B -c '...'                 # patterns "saddle"/"xtremis"/"maximum"/"minimi" (IGNORECASE) per file
grep -n "eq:bdy-EE\|ass:bdy-EE" chapters/*.tex   # 13 occurrences on 11 lines (label census)
```

(The full one-liners are in the session transcript; the counts above are the invariants to reproduce. The exact S_HBEV pattern matters: plain "HBEV" also matches 9 name/acronym references outside ch12, enumerated in §7.)

**Anchor uniqueness checks (re-run before any integration):**

```
grep -c "without which \\eqref{eq:Leff} stays" chapters/appH-microscopic-proofs.tex      # 1
grep -c "\\\\paragraph{Relative entropy of a cut state against a Gaussian reference" chapters/appH-microscopic-proofs.tex   # 1
grep -c "K=2/r_B+O(r_B^{-3})" chapters/ch12-hbev.tex                                     # 1
grep -c "2/r_B" chapters/*.tex                                                            # 1 total (ch12 L196)
```

**Right-margin scan (author directive 2026-11-26).** The DRAFT blocks of Changes 1-2 were compiled in a scratch output directory **outside the repository** (temp dir, deleted afterwards): minimal document replicating the book geometry (`\documentclass[11pt,openright]{book}`; geometry paperwidth=7in, paperheight=10in, inner=0.9in, outer=0.45in → textwidth 5.65in; lmodern, T1, microtype, amsmath/amssymb/amsthm/mathtools, setspace `\setstretch{1.12}`, `\emergencystretch 2em`), containing both DRAFT paragraphs with their `\paragraph` titles and the Change-2 replacement sentence, with cross-references replaced by same-length proxy macros (two-digit equation numbers, letter section). Two `pdflatex -interaction=nonstopmode -halt-on-error` passes: **0 Overfull \hbox (any size), 0 Underfull \hbox, 0 errors**, 2-page PDF; scanner positive control (synthetic "Overfull \hbox (5.2pt too wide)" line) fires. Scan result: the DRAFT adds no Overfull \hbox above 2pt (indeed none at all) in the proxy build. The definitive check is `python scripts/build_check.py` at integration time (not run by me: builds inside the repository are outside my mandate and the integrator owns the build).

## Decisions Taken

1. **Operative reading: A (the displayed trace condition `h_ij π^ij = 0`).** Reason: it is the displayed content of the assumption; it is the only reading that feeds ch12's single-condition role (B's trace is empty, §3); C1 derives from A; the exercise claim is about A. Rejected alternatives: (a) treating both readings as operative — algebraically inconsistent unless π = 0, which is strictly stronger than anything the corpus states (pack A3); (b) treating B as operative — would make ch12's reduction claim and thm:Leff unsupported (no K-fixing). Consistent with 329's recorded operative-reading choice; the R1 tension is **not** resolved here and is referred to the author (the wording of ass:bdy-EE is untouched; author/M5 territory).
2. **Census scoped to `chapters/` at HEAD cd4bc37 working tree.** Reason: the missing-step target is a manuscript-internal derivation requirement; all counts recomputed this round rather than copied from the pre-compaction session (rule 5). Rejected alternative: widening the census to `reports/` and `proposals/` — no-go-widening per the 2026-11-20 directive, and those files are records about the manuscript, not derivational content.
3. **No G.1loop-eom computation in this package.** Reason: the one-loop effective-action computation plus resolution of the two recorded caveats ("stationarity cannot be inherited"; "dilaton/anharmonicity extra terms vs appH C_{mu nu lambda}=0") exceeds the evidence boundary at which derivations, sources and caveats remain trackable; the package already carries the full structural data, the census, the geometry pack and the correction candidate. Recorded as Rank 2 dispatchable follow-up with the stale-pointer observation for the orchestrator.
4. **ch12 anchor observation presented as a scoped, non-load-bearing correction candidate with a trigger-3 flag.** Reason: the false series claim is real and verified (rule 6: report honestly); the sentence is motivational and the reduction claim it introduces is independently verified; MILESTONE's routine list covers "dimensional or sign corrections to non-load-bearing text". Rejected alternative: silent omission — the inaccuracy bears directly on this package's target passage and would resurface in any future tube computation. The gatekeeper decides whether trigger 3 engages; I make no status or label claim either way.
5. **B-criterion transfer classified conditional, not established.** Reason: the algebraic identity is established (qubit-level verified), but its application as a constraint on the *boundary* variation class requires the cut ↔ ∂M identification (item (i), Problem A gate); presenting the transfer as established would smuggle in S2. The DRAFT text carries the conditional tag explicitly.
6. **Text-only disposition (no payload/splice/cert this round).** Reason: precedent 329/333/334/335; the gatekeeper reviews mathematics first, and the payload kit runs at integration against the then-current tree. If ACCEPT is issued for exactly the DRAFT text, integration uses `payload_kit.py` with the anchors quoted above, re-verified at integration time.

## Milestone assessment

**No MILESTONE trigger fires on this package's own results.** The package derives no previously-missing step (item (iii) remains open), issues no new no-go ruling out a route class the manuscript keeps open (the census is bounded to the current corpus and is consistent with the manuscript's own recorded OPEN status), changes no label, and changes no core structure.

**Trigger-3 consideration (gatekeeper to adjudicate).** Change 2 identifies a false series claim in already-merged ch12 text ("K=2/r_B+O(r_B^{-3})"). Two readings:

- *Routine (my assessment):* the sentence is non-load-bearing motivational text; the correction is a series-coefficient correction, explicitly on MILESTONE's routine list ("dimensional or sign corrections to non-load-bearing text"); the claim it introduces (single condition fixing Λ_eff) is verified independently (pack B4c) and is untouched by the correction.
- *Trigger 3 ("already-merged/accepted claim wrong"):* the text is merged and the claim is false for M ≠ 0; if the gatekeeper judges the anchor load-bearing (e.g. because downstream text quotes the expansion), the immediate-stop routing applies and the orchestrator/author decide.

I do not decide this; the correction is presented as a candidate with full evidence either way. No breakthrough is claimed: nothing here closes a missing step or supplies a derivation-grade input for one; the deliverables are structural data, a bounded negative with a ranked route map, and a correction candidate.

## Status-label recommendation

**None.** No status, priority or completion-classification label is changed, proposed for change, or implied by this package. The critical-path list re-derived from ch17 L720-752 this round is the current eight-item set: **A, B, C, D1, E, F, G-derived, N** (matching the standing scope statement). Item (iii) remains OPEN within G-derived; G remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL per appH L9987-9991 (quoted verbatim above). If the gatekeeper accepts Change 1 and Change 2, the inserted text itself states "It remains OPEN, no assumption is discharged, and Problem~G remains open and PROGRAMME CONDITIONAL" — a status *statement* consistent with the existing labels, not a label change.

## Author decision needed

**R1 — the operative reading of ass:bdy-EE (carried from 329; sharpened, not resolved, by this package).** The assumption's prose ("stationary point ... at fixed boundary volume element, in the sense that the trace-adjusted boundary stress vanishes") admits two readings that this package proves are *different equations* on a symmetric tube: A (displayed trace condition, −Pf+3Q=0) and B (literal traceless-part vanishing, P=0). Only A fixes K and feeds ch12's single-condition role; B's trace is empty; A∧B ⟺ π=0 is strictly stronger than anything stated. The author must decide which reading the derivation programme targets, because item (iii)'s future S4 derivation must derive *that* scalar. This package uses A as operative (Decision 1) with the tension flagged; no wording of the assumption is edited (author/M5 territory; frontier L11445 records R1 as surfaced-for-the-author). Effect if the author chose B or A∧B instead: the DRAFT insertion's tube-reduction and C1 sentences would need corresponding re-scoping (B: no K-fixing, so ch12's reduction claim itself would need review; A∧B: strictly stronger assumption, thm:Leff hypothesis would change). Rejected default: deciding this myself — it changes the target's meaning, which is scope, not routine choice.

(The Change-2 trigger-3 question is routed to the gatekeeper per Milestone assessment, not to the author, unless trigger 3 is judged to engage.)

## Remaining open step

To close the original target of item (iii) — "a derivation of the stationarity condition eq:bdy-EE ... from the matrix theory" (ch17 item 7 + appH Missing step) — the following remains, in dependency order:

1. **Item (i) / Problem A (upstream gate):** derive the cut ↔ ∂M identification so that the boundary variation class and the cut state are defined (appH L10040-10042 dependency; Problem A ranks above all G-derived edges). Without it, §5's conditional transfer cannot be applied and no boundary variational statement has a defined domain.
2. **S1 — a matrix-theoretic state:** the corpus records that the matrix integral supplies no state and no selection weight (appH L10127, L408). A derivation must start from a candidate state or selection principle established, not supplied.
3. **Items (ii)/(iii) jointly — S3 and S4:** the interacting condensate sector (α₁, α₂) and the microscopic-dynamics input: the boundary variation of the matrix-theoretic effective action must yield the stationarity scalar of the operative reading (per Decision 1, reading A: −Pf+3Q=0, equivalently via C1 the condition K = −4πG_eff τ), with the first-law route excluded by §5's vacuity criterion. This is the missing step itself; nothing in this package substitutes for it.
4. **R1 resolution:** the author's operative-reading choice fixes which scalar step 3 must produce.
5. **For G-derived DERIVED (not item (iii) alone):** item (iv) conversion (R2 reconciled, 329) and Λ_eff following from the derived inputs (ch17 item 7: "G-model and G-external do not meet this item").

Spacetime remains emergent throughout: every object above is defined on the matrix theory's boundary/cut data, with the tube geometry of §6 as emergent-background data, never as a fundamental metric.

## Special instructions for the gatekeeper

**Scope limits.** This package computes structural data for item (iii) only. It computes nothing for items (i), (ii), (iv) (adversary-G3 compliance): no cut-state algebra, no interacting-sector computation, no conversion. The DRAFT insertion must not be read as, or extended into, a derivation of eq:bdy-EE; its own final sentence disclaims discharge.

**What must not be asserted.** (1) That eq:bdy-EE is derived, or that item (iii) or Problem G moves toward closure beyond the structural-data tier. (2) That reading A is author-approved (R1 is open). (3) That the codimension transfer is established for the boundary class (it is conditional on item (i)). (4) That the ch12 correction is non-load-bearing (my assessment; you decide; trigger-3 flag stands). (5) That the census is a no-go for the matrix theory (it is a corpus census with a stated hypothesis class). (6) Any status, priority or completion-label change.

**Re-check list (all were verified live this round at HEAD cd4bc37; re-verify before ACCEPT):**

- The f′ sign: f′ = 2M/r² − 2Λr/3 (the minus on the Λ term is load-bearing; with the wrong sign no recorded 329 value reproduces — pack B1/B2e).
- Flat series [0, 2, −M, 0, M³/2] and AdS u³ = 0 / u⁵ = −Mℓ³ (pack B2b/B2c/B2d) — these carry Change 2's justification.
- ∂K/∂Λ = (9M+Λr_B³−4r_B)/(6f^{3/2}) and ∂K/∂M = −a_K/r_B with a_K = (r_B−3M)/(r_B²f^{3/2}) (pack B4a/B4b).
- C1 under reading A: K = −4πG_eff τ from eq:BY + h^i_i = 3 + h_ijπ^ij = 0 (pack B3; note the pack declares Ksym unrestricted real and G_, tau_ positive — the sign structure is the check).
- Census counts: 210 / per-file dict / S_HBEV {ch12: 8} / 13 label occurrences on 11 lines (commands above; the S_HBEV pattern must be the exact macro form).
- Anchor uniqueness: the four grep counts above; re-run at integration time against the live tree (another chain may have moved text).
- Verbatim quotes: appH L9987-9991, L9998-10003, L10040-10042, L10089-10100, L10201 tail, L3774-3790; ch12 L184-200, L235, L322-326, L364-367; ch16 L103-104; ch17 L505-512, L743-746; ch06 L471-473; frontier L25, L64, L263, L11433-11480.
- The DRAFT payload text character-for-character against the scanned version: the margin scan used same-length reference proxies; the DRAFT above carries the real `\ref`/`\eqref` targets (ass:bdy-EE, eq:SHBEV, eq:bdy-EE, eq:BY, ch:hbev, sec:status-B, eq:induced, eq:K — all verified defined once); if you accept, run the payload-kit certificate on the spliced files, which is the definitive margin check.
- Selftest teeth: 11 perturbations, each injected perturbation must flip its check (the A4 perturbation is a contradictory constant equation Eq(1/2, 0), deliberately robust; the A2 perturbation is a genuine recomputation without the traceless projection, not a forced flag).

**Known limitations of the pack (stated, not hidden).** (1) B5/B6 use C2, the external 3+1 identity calibrated to the corpus K-convention (329 lineage) — it is an input-tier identity, not a corpus derivation, and the DRAFT does not use it. (2) The qubit-level checks C1/C2 verify the *algebra* of §5, not the existence of a boundary modular exponent. (3) The census counts words/symbols, not mathematical content; the load-bearing absence claim is the 13-occurrence label census plus the ch06/ch12 disownership quotes, not the raw 210 count. (4) The margin scan is a proxy build (reference-length proxies, isolated paragraphs); the build_check certificate at integration is definitive.