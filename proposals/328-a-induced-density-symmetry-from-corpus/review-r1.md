VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/2

## Verdict

The corpus-absence evidence, the divergence identity, the reality chain and the two-density contrast all re-derive correctly under my own independent checks, but the headline is stated and classified more strongly than the argument supports (a corpus-absence claim is reported as "not derivable", class *established*), and the headline reduction lemma carries a false gloss on (L-1) plus an unproved "iff".

## Source reading

**Digest + targeted reads.** No full scan claimed or required: the package ships no manuscript edit and changes no definition, assumption, scope statement or status passage, so protocol 3(c) is not triggered; this is not an integration, so 3(a) does not apply. `chapters/` is clean (`git status --porcelain chapters/` → 0 lines), HEAD `2de51a3`. I did **not** re-run `make_digest.py` (read-only); per standing memory a digest line is not evidence of freshness here, so I re-hashed every load-bearing pin from live bytes instead (below). No file was unreadable.

Read in full or at the relied-upon ranges: `proposals/328-.../proposal-r1.md` (all 809 lines); `chapters/appH-microscopic-proofs.tex` L1–40, L2215–2239, L2644–2661, L2893–2922, L3556–3745; `chapters/ch17-agenda.tex` L680–764; `proposals/327-.../proposal-r4.md` (claim table rows 1–24, L366–400, and all `(H1)`–`(H3)` sites); `proposals/327-.../review-r4.md` L91–147; `reports/ledger.md` L9986–10069; `reports/graph/frontier.yaml` L5971–6010 (edge `A.route-b.induced-density-symmetry-from-corpus`, fields printed in full); `MILESTONE.md`.

## Claim under review

**Claim.** The symmetry clause (that the induced density on the lifted one-particle space is a symmetric multiplication operator in the graph basis) is not obtainable from the integrated corpus; it reduces to two named links (L-1) multiplication operator in the graph basis and (L-2) a real graph basis; the corpus's `div(θ₀b) = ½θ₀F` re-derives from its own definitions; `½θ₀F` is real conditional on Euclidean conventions; and the one-particle-space density (D-1) is `1+O(ε²)` under 325 provenance while the cut-relabeling Jacobian (D-2) carries a nonzero first-order coefficient.

**Original target.** Problem A, route (b), Missing-step sub-problem 1.

`Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.` `Completion: PROGRAMME CONDITIONAL.` — quoted verbatim from the problem-ledger appendix, `chapters/appH-microscopic-proofs.tex` L16–22:

> Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
> Completion: PROGRAMME CONDITIONAL. The target is the Problem~A item
> of Section~\ref{sec:ch17-done}: Assumption~\ref{ass:dictionary}
> derived, or the chains of the other critical-path problems re-derived
> without invoking it. Neither is achieved; the general
> matrix-to-modular map, a sub-problem of the second for the chains
> that use the algebra of Definition~\ref{def:rhoD}, remains unproved.

Scope qualifier retained: "A scope-limited Presentation-B model may retain Assumption~\ref{ass:dictionary} and claims no derivation from the matrix model." Critical-path set re-derived from `ch17-agenda.tex` L720–752: **A, B, C, D1, E, F, G-derived, N**; H, I, J optional (L705); A and E unplaced in the sequence (L688–693). The appendix headings read "Problem D" (L7385) and "Problem G" (L9984), so the `D1`/`G-derived` vs `D`/`G` naming discrepancy the proposal flags is real and remains author-carried.

## Checks performed

**Reproduction pack, re-run by me (not taken on report).**

| command | my result | pack's expected |
|---|---|---|
| `python -I -B .../verify_328_r1.py` | exit 0, `--- summary: 34 checks, 0 failures ---`, all 34 `PASS` | matches |
| `python -I -B .../verify_328_r1.py --selftest` | exit 0, 5 `FIRED` (S1–S5), `--- selftest summary: 5 perturbations, 0 dead controls ---` | matches |
| `python -I scripts/payload_kit.py selftest` | `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)` | kit alive, no DEAD control |

`payload_kit.py cert`, the generator, `citecheck.py`, `label_index.py` and the build/right-margin scan are **not applicable**: no payload, no splice, no generator, no `\cite`, no new label, no candidate bytes.

**Pins, re-hashed from live bytes.** `appH` `360180a3619eddab` / 1,820,239 B; `ch17` `d21372c7cf796f05` / 40,850 B; `verify_328_r1.py` `d80a93f075270ab5` / 26,021 B; `patch_verify_328_r1.py` `8a3eb5caab58087d` / 2,672; `patch_add_a16_328_r1.py` `69073ccfd0411f43` / 1,868; `patch_proposal_a16_328_r1.py` `95bc55bf90b7ae54` / 6,425; both output files match. `proposal-r1.md` `999e354d633d5792` / 51,564 B. Every table entry matches. One script in the folder is not in the table: `patch_add_pin_328_r1.py`, 1,285 B, `3724222b3fdcabb4` (F6).

**Independent re-derivations (my own code, not the pack's).**

- 4D symbolic, `θ₀` built antisymmetric by construction: `div(θ₀b) − ½θ₀F = 0` with `b = A − ∂G`, `F_{αβ} = ∂_αA_β − ∂_βA_α`. Symmetric-`θ₀` teeth: residual nonzero. `div(θ₀∂λ) = 0`. The `½` and the `G`-cancellation both require antisymmetry; constancy is required to pull `θ₀` through `∂_α`. **Confirmed.**
- Sign convention: forward `det(DT_ε)` first-order coefficient `+28/25`, pullback `det(DT_ε)^{-1}` gives `−28/25`. The proposal's stated convention is **correct**.
- E1 independently: `w = sqrt(1+|∇(εη)|²)` expands to `1 + O(ε²)`, `dw/dε|₀ = 0`. **Confirmed**, and the provenance flag is honest (see below).

**Independent corpus probes.**

- `graph basis`: **0** occurrences across all `chapters/*.tex`. **Confirmed.**
- `basis` in `appH` L3556–3700: **0**; across `appH`: 52 *lines*, 61 substring occurrences, 49 word occurrences (F5). **Confirmed** as an absence.
- Stronger probe I added: `orthonormal`, `eigenbasis`, `span`, `frame`, `complete set`, `resolution of the identity` are **all 0** in L3556–3700 (32/12/112/425/0/0 across `appH`). This **strengthens** the (L-2) absence beyond what the pack checks.
- `induced density` tied to the graph restriction occurs only at L3595–3597 and L3663–3664. The other `appH` occurrences (L5329, L6671) are the Wald/Iyer–Wald entropy density — a different object. No formula for (D-1) anywhere.
- `Jacobian density of the relabelling` occurs only at L3653 and L3658; **no statement anywhere in `chapters/` links it to the induced density.** The (D-1)/(D-2) non-identification is **confirmed**.
- No graph-volume formula `sqrt(1+|∇h|²)` exists in `chapters/`; it is at `proposals/325-a-nonconstant-background-algebra-lift/verify_325_r1.py` L461, L485. The provenance-conditional flag on row 11 is **accurate**.
- `appH` L2225 (`θ₀` constant, nondegenerate; `[Y^μ,Y^ν] = iθ₀^{μν}`, `Y^μ` self-adjoint), L2649 (`X^μ = x^μ + εθ₀^{μα}A_α`, `A` square-integrable, `F = dA`), L2902 (`Ξ` real antisymmetric), L2905 (`O_ε` real orthogonal) — all read and as described.

**The (H1) flag, verified.** `frontier.yaml` L5980 `named_as` does end "…and it is hypothesis (H1) of the 327 conditional sub-lemma, recorded at ledger L10051-10052 as unproved and as the corpus absence." 327 `proposal-r4.md` L381 (row 13) is "(H1) `ω_prep` quasi-free … **unresolved** — the corpus absence; the gating hypothesis"; L374 (row 6) is the *model* component. Ledger L10055 "(H1) is unproved and is the corpus absence" refers to `ω_prep`. **The misattribution flag is correct.** `frontier.yaml` L5991's "It is NOT an accepted bounded no-go, no class bounds it" is also verbatim, and `rank_post337: 1` / `state: untried` / `closure_relevance: gate` are confirmed at L5979/L5994/L5996.

**Not verified:** no literature is cited or relied on, so no external record was checked; nothing in the package depends on one.

## Findings

**F1 — major. The headline negative is stated and classified more strongly than the argument supports.**
*Location:* `proposal-r1.md` L20–21, L349–351, claim-table row 13 (L421, class **established**).
*Finding:* What is proved is an **absence** result: the corpus records no formula for (D-1), no named basis, no pairing recorded on the lifted space, and no identification of (D-1) with (D-2). Non-derivability in the strict sense needs a counter-model — a reading of the recorded statements in which the clause fails — or a metatheorem; neither is constructed. The proposal's own ranked avenue 2 (construct a real graph basis from the commuting spectral data at `appH` L3573–3576) is a route that could supply (L-2) *from corpus data plus standard spectral theory*, which a strict non-derivability reading excludes. The repository draws exactly this distinction itself at `appH` L3735: "that is a corpus-absence claim and not a theorem, and the two conclusion types are not interchangeable."
*Reason:* "cannot be derived from the corpus alone: it would require assuming itself" (L349–351) assumes the very decomposition it is proving — that no other route exists.
*Required action:* restate the headline and row 13 in the absence form (snippet below). The class may stay **established**, attached to the absence statement, not to a non-derivability theorem.

**F2 — major. The gloss on (L-1) is false, and the reduction is stated as an "iff" when only one direction is proved.**
*Location:* `proposal-r1.md` L321–327 ("holds **iff** … (L-1) … — i.e. `M_ρ` is diagonal in that basis, hence symmetric"), Result item 1 (L37–48, "reduces *exactly*").
*Finding (a):* The parenthetical is not what the pack checks and is generally false. D1–D5 compute the Gram/basis-representation matrix `W_{ij} = Σ_p ρ_p e_{pi}e_{pj} = E^T diag(ρ) E` (`verify_328_r1.py` L353, L360, L372). That matrix is symmetric by commutativity and is **not** diagonal for the pack's own sine-mode basis (n=6, k=3, generic `ρ`); no check anywhere asserts or needs diagonality. And "acts as a multiplication operator in the graph basis" does not mean "is diagonal in the graph basis": multiplication by a non-constant function is diagonal in a position basis, not in an arbitrary graph basis.
*Finding (b):* Only sufficiency is established. The converse — that the clause *requires* (L-1)+(L-2) — is not proved; the clause could hold under weaker hypotheses (a real structure rather than a globally real basis, or Hermitian rather than transpose symmetry). Further, D3's failure of transpose symmetry follows from the **sesquilinear pairing** bundled with the complex basis, not from complexness alone (a complex basis with a bilinear pairing still gives symmetric `W`); the table records the pairing correctly, but the prose "(L-2) the graph basis is real — so transpose symmetry is the relevant symmetry" conflates basis-reality with pairing type.
*Reason:* the load-bearing mechanism (commutativity of pointwise multiplication) is correct and I re-derive it; the defect is in the statement wrapped around it.
*Required action:* replace "iff"/"exactly" with the one-directional statement, delete the "diagonal … hence symmetric" gloss, and separate basis-reality from pairing type (snippet below).

**F3 — minor. Claim 3 over-states the inner-product absence.**
*Location:* claim-table row 3 (L411), §4 L343–344.
*Finding:* `appH` L2905 records a pairing on the constant-block slice — "the symplectic form `σ((f₁,g₁),(f₂,g₂)) = ⟨f₁,g₂⟩ − ⟨g₁,f₂⟩`" for test functions on `Π` — and L3589–3591 transports the constant-block symplectic form by the Weyl isometry. As written, "The corpus records no Hilbert inner product on the lifted one-particle space" reads as "no pairing anywhere", which L2905 contradicts at the constant block.
*Required action:* scope row 3 to "no formula for the induced density and no pairing recorded **on the lifted** one-particle space (the constant-block pairing at `appH` L2905 is recorded on `Π`)".

**F4 — minor. D5 is non-discriminating and unperturbed.**
*Location:* `verify_328_r1.py` L390–402; `proposal-r1.md` L317–319, L475.
*Finding:* Both D5 residuals vanish identically by commutativity of scalar multiplication, so the check cannot distinguish "the weighting matters" from "the weighting does not matter" — it is a consistency check, not teeth. No self-test perturbation touches D1, D2, D4 or D5 (S3 covers D3 only).
*Required action:* optional for the record, but recommended: add a discriminating instance (an operator `T` symmetric for the unweighted real product but not for the `ρ`-weighted one, or conversely) so the claim is visibly a fact about `M_ρ` rather than a triviality, plus a perturbation for D5.

**F5 — minor. "52 times across `appH`" is a line count, not an occurrence count.**
*Location:* `proposal-r1.md` L26, L340, row 2 (L410); `verify_328_r1.py` L189–190.
*Finding:* A16 counts lines (52); the substring occurs 61 times, the word 49 times (my count). The load-bearing part — 0 in L3556–3700 — holds under every counting method, and my stronger probe (F-checks above) confirms it for six further basis-synonym terms.
*Required action:* say "on 52 lines" or give the occurrence count; optionally record the stronger probe, which improves the (L-2) evidence.

**F6 — minor. Four line citations have drifted, and one script is unlisted.**
*Location:* `proposal-r1.md` L162–165 (ledger "next proposal ID 327" is at L9991, not L9987), L146 ("(H1) is unproved …" is at L10055, not L10050–10051), L143 (N1 is at L10029–10035, not L10025–10031), and the pin table L523–530 (omits `patch_add_pin_328_r1.py`, 1,285 B, `3724222b3fdcabb4`).
*Finding:* All substance verified at the shifted lines; the drift is cosmetic. The unlisted script is a one-shot that added the `patch_proposal_a16` row and self-documents.
*Required action:* correct the four citations and add the missing pin row.

**F7 — minor (observation; materially affects the edge's rank rationale).** The package flags the (H1) misattribution but does not record a second, larger problem with the same edge. Post-327-N1 the sub-lemma's first-order split is stated for **every** `W` as `C_p + [C_0,Ξ] + W^T C_0 + C_0 W` (327 row 21, L389), and the headline cancellation rests only on `W` being **shared** (row 11, L379, "unaffected by the symmetry of `W`"). So the symmetry clause is **not gating** for the sub-lemma's split; it is needed only to reduce to the anticommutator form `{W,C_0}` (row 22). Combined with the confirmed fact that the clause is not a labeled hypothesis, the edge's `rank_reason` ("it attacks a NAMED hypothesis of the conditional sub-lemma", `frontier.yaml` L5997) and `named_as`'s "would move the sub-lemma from conditional to derived" (quoting 327 `review-r4.md` L111) are wrong on both counts. The proposal's own framing does not repeat the overstatement, but it also does not record the narrowing.
*Required action:* add one sentence to the record noting that post-N1 the symmetry clause is not gating for the sub-lemma's first-order split, so the loop should not re-mint or re-rank the edge as a gate on the strength of that clause. This is an advisory-record correction, not an author decision, and it changes no status, priority or completion label.

**No blocking finding.** No DEAD control, no `CERT FAIL`, no hash mismatch, no false central step.

## Scope of what is established

**Proved, and re-derived by me independently:**
- `div(θ₀b) = ½θ₀F`, `F = dA`, from `θ₀` constant + antisymmetric, `b = A − ∂G`, `F_{αβ} = ∂_αA_β − ∂_βA_α` (4D symbolic). The `½` and the `G`-cancellation both require antisymmetry; constancy is required separately.
- Orbit invariance `div(θ₀∂λ) = 0`.
- The forward/pullback sign convention (`+½θ₀F` vs `−½θ₀F`).
- `θ₀` real from `[Y^μ,Y^ν] = iθ₀^{μν}` with `Y^μ` self-adjoint (commutator of self-adjoints is skew-adjoint).
- The corpus-absence facts: no formula for (D-1); `graph basis` 0 across `chapters/`; `basis`, `orthonormal`, `eigenbasis`, `span`, `frame` all 0 in `appH` L3556–3700; no pairing recorded on the lifted space; no statement anywhere in `chapters/` identifying (D-1) with (D-2); no graph-volume formula in `chapters/` (it is 325's, at `verify_325_r1.py` L461/L485).
- The trichotomy's *mechanism*: `W_{ij} = ⟨e_i, ρe_j⟩` is symmetric by commutativity of pointwise multiplication; reality of `W` needs real `ρ`; with a sesquilinear pairing and real `ρ`, `W` is Hermitian and transpose symmetry fails. **One direction only** (see F2).
- The (H1) misattribution flag (F7 above adds the gating narrowing).

**Conditional:**
- Reality of `½θ₀F`: conditional on the Euclidean reality conventions; the "symbol of a self-adjoint is real" step is not a recorded sentence. Correctly classified **conditional** (row 7), not promoted.
- (D-1) `= 1 + O(ε²)` trivial at first order: **input**, 325 provenance, not the corpus. Correctly classified (row 11). The corpus *does* record the slice as a graph "of first-order height `−ε(θ₀b)₂`" (L3569–3570), which makes the `O(ε)` height a corpus fact; only the density *formula* is 325's. The proposal could say this — it would sharpen row 11 without promoting it.
- The (D-1)/(D-2) first-order contrast: conditional on the 325 formula for (D-1). The proposal is explicit that it does **not** prove the two are distinct as operators.

**Open / not established:**
- (L-1) and (L-2): both **unresolved**. Nothing supplies either.
- The clause itself: neither derived nor refuted.
- `dC^prep/dε|₀`, `ω_prep`, `ω_lift = ω_prep`: unchanged and open (327 row 17; ledger L10052–10054).

**DERIVED or PROGRAMME-CONDITIONAL: PROGRAMME-CONDITIONAL.** I concur with the proposal's own classification. Nothing here is DERIVED toward the missing step. Problem A stays `Status: OPEN`, `Priority: CRITICAL PATH for the matrix-derived label`, `Completion: PROGRAMME CONDITIONAL`. The standing caveat at `appH` L3719–3721 is honoured: even a sub-problem 1 closure would not close Problem A. Spacetime and the metric remain emergent.

**Does this redirect the target?** Partly, and I score it honestly. The corpus-absence headline by itself carries no derivation-grade data. What *does* redirect is (i) the named decomposition — the loop now knows the corpus must supply an operator identity (L-1), a constructed real basis (L-2), or a formula for (D-1), rather than "the symmetry clause"; and (ii) the exposed (D-1)/(D-2) conflation, which is a genuine consistency hazard affecting 327's row 10 and the frontier edge's subject. Under the 2026-11-20 derivation-first directive this is diagnostic, not a derivation, and it does not outrank a positive package.

**Relaxations that could still favour the infrared / full-GR derivation, ranked (the loop follows these; I score, I do not originate):**
1. **Derive a formula for (D-1) and/or its relation to (D-2)** (proposal avenue 3). I rank this **first**, above the proposal's own ordering: the conflation is the load-bearing defect this package exposed, resolving it either supplies the missing data or shows the clause is vacuous-at-order, and avenue 1 cannot mean anything until the object is fixed. Correctly scoped as positive-aimed.
2. **Derive the density factor in the restricted lifted covariance** (proposal avenue 1; the same target from the covariance side). Correctly scoped. Must resolve item 1 as a precondition.
3. **Construct a real graph basis from the commuting spectral data** (proposal avenue 2), with recorded reality and orthonormality. Supplies (L-2) directly. Corpus support the proposal under-weights: `appH` L2902 (`Ξ` real antisymmetric), L2905 (`O_ε` real orthogonal, preserves `σ`), L3573–3576 (cut, slice coordinate and slice tuple are functions of the one commuting tuple `J^Y`, spectral projections commute), L3589–3591 (Weyl isometry transports the constant-block symplectic form).
4. **Record the Darboux-class reality conventions** (proposal avenue 4). Promotes row 7 from conditional to established. Documentation step, lowest impact, cheap.
5. *A relaxation I name but do not develop:* (L-2) could be weakened from "a globally real graph basis" to "a real structure (antiunitary conjugation) on the lifted one-particle space", since transpose symmetry is a statement about a real formulation rather than about a basis per se. The corpus has reality data at L2902/L2905 and a `P`-isometry at L2921–2922 that a within-core route could consume. Whether this relaxation is available is a research question, not a gatekeeping one.

The proposal's "on the record, NOT proposed" list (widening the negative to other classes; positing a basis and calling it derived) is correctly scoped and correctly deprioritized. I concur.

## Recommended disposition

**(b) Record by slug in `reports/ledger.md`, after the F1/F2 corrections are applied. No ordinal is consumed; 234 stays free.** I confirm the four grounds rather than accepting them: (i) no manuscript edit, no payload, no LaTeX, no compile certificate exists, so there is nothing to integrate; (ii) no missing step is derived, so no status, priority or completion classification may move (CLAUDE.md rules 2 and 3); (iii) the trichotomy is pure linear algebra about a Gram matrix and the corpus-absence facts are, by the package's own framing, absence claims; (iv) the one item with independent future value — the (D-1)/(D-2) distinction — is not yet a result, only an exposed hazard, and belongs in the record as a lead, not in the manuscript.

No part of this package merits a manuscript passage now. If a later round integrates, the full out-of-repo compile certificate is a precondition and the integrator must re-verify every anchor against the **working tree**, not `HEAD`.

**Milestone: none.** Fresh assessment against all five `MILESTONE.md` triggers, independently: (1) no remaining step derived — the named missing step `dC^prep/dε|₀` is untouched, and the `div` identity re-derived here is already in the corpus at L3657, so it is a consistency confirmation; (2) **no no-go** — a corpus-absence claim scoped to HEAD `2de51a3` rules out no class of routes; the frontier itself records "It is NOT an accepted bounded no-go, no class bounds it" (L5991), and the proposal's own avenues 1–4 are live routes, so trigger 2 does not fire and this is **not** an M2; (3) no merged or accepted claim is wrong — the `div` identity is confirmed, the misattribution lives in an advisory planning record, and 327's row 10 already carried the qualifier "conditional on the corpus-induced-density reading" (`review-r4.md` L104), so **no `PRIOR-CLAIM-ERROR`**; (4) no status, priority or completion change proposed or made; (5) no structural change, no critical-path dependency made optional, spacetime and the metric emergent. This is the listed non-milestone class: a bounded negative plus a diagnostic localisation, with a genuine but non-gating sub-result.

**No `BREAKTHROUGH`** (and none is flagged). **No `LABEL-CHANGE-PROPOSED`**, **no `AUTHOR-DECISION`**, **no `RESEARCHER-DECISION`** — F1–F7 are corrections to the package's own wording and classification and return to the researcher. **No `SME-CONSULT`**: the verdict rests entirely on internal corpus mathematics and repository records; nothing turns on a literature or field-context question.

For the author/pathfinder, separately from the verdict: the frontier edge `A.route-b.induced-density-symmetry-from-corpus` carries two documented defects in its own fields — the `(H1)` misattribution (L5980) and a `rank_reason` (L5997) that calls the clause "a NAMED hypothesis of the conditional sub-lemma" when it is a model component and, post-N1, not gating. Correcting the edge is advisory bookkeeping and needs no author decision, but the rank should not be re-defended on those grounds.

## Corrected snippet

No new physics and no new assumption is required for any finding below.

**F1 — headline (`proposal-r1.md` L20–29), replacing the first sentence and the closing sentence of the Result block:**

```
**The corpus records no data from which the symmetry clause follows without
additionally supplying (L-1) or (L-2). This is a corpus-absence claim over the
recorded corpus at HEAD `2de51a3`: it is not a proof of non-derivability, not a
refutation, and not a no-go over any theory class.** The corpus records the
induced density only as an *attribute* of the lifted one-particle space and as a
CCR-correction factor; it records **no formula** for the density, **no basis**
(the phrase "graph basis" occurs **0** times across `chapters/*.tex`, and
`basis`, `orthonormal`, `eigenbasis` and `span` are each absent from the entire
Darboux-lift region L3556-3700), **no pairing recorded on the lifted
one-particle space** (the constant-block pairing at `appH` L2905 is recorded on
`Pi`), and it does **not** identify the one-particle-space density with the
cut-relabeling Jacobian density. A strict non-derivability would require a
counter-model, which this package does not construct; the clause may well be
derivable from the corpus plus a construction the corpus does not record.
```

**F1 — claim-table row 13 (L421), restated:**

```
| 13 | The corpus records no formula for (D-1), no basis, no pairing on the lifted one-particle space, and no identification of (D-1) with (D-2); hence the clause does not follow from the recorded corpus without (L-1) or (L-2) | **established** as a corpus-absence claim; NOT a theorem of non-derivability, NOT a refutation |
```

**F2 — the reduction (`proposal-r1.md` L321–327), replacing the "iff" paragraph:**

```
**Consequence (the reduction; one direction).** If **(L-1)** the density enters
as pointwise multiplication by `rho`, so that its matrix in the graph basis is
`W_ij = <e_i, rho e_j>`, and **(L-2)** the graph basis is real -- equivalently,
the transpose formalism `M_e^T C_e M_e` of the 327 model has a real structure,
so that transpose symmetry rather than Hermitian symmetry is the relevant
condition -- then `W` is real and symmetric, because
`W_ji = <e_j, rho e_i> = <e_i, rho e_j> = W_ij` by commutativity of pointwise
multiplication. Reality of the covariance factor needs `rho` real; transpose
symmetry does not (D2). The converse is **not** claimed: the clause could hold
under weaker hypotheses, for instance a real structure rather than a globally
real basis. In a complex basis with **sesquilinear** pairing and real `rho`,
`W` is Hermitian and transpose symmetry fails (D3); the failure there is a
consequence of the pairing, not of complexness alone, since a complex basis
with a bilinear pairing still gives a symmetric `W`.

The corpus supplies neither (L-1) nor (L-2), so the clause does not follow from
the recorded corpus without adding one of them.
```

**F3 — claim-table row 3 (L411), restated:**

```
| 3 | The corpus records no formula for the induced density and no pairing recorded on the lifted one-particle space (the constant-block pairing at `appH` L2905 is recorded on `Pi`), and does not identify (D-1) with (D-2) | **established** (corpus absence; **A7** + full read of L3556-3700) |
```

**F7 — one sentence to add at the end of Discrepancy 1 (L147):**

```
 A second narrowing: post-N1 (327 rows 21-22) the sub-lemma's first-order split
 is stated for **every** `W` as `C_p + [C_0,Xi] + W^T C_0 + C_0 W`, and the
 cancellation rests only on `W` being shared (row 11), so the symmetry clause is
 not gating for that split; the frontier edge's `rank_reason` calling it "a
 NAMED hypothesis of the conditional sub-lemma" is wrong on both counts.
```