VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/0

## Verdict

The second-order boundary-transport derivation is correct, honestly scoped, and fully reproducible: the ε² coefficient `B₂ = W·n` with `W = ½v₁(v₁·∇μ) + μ[½(v₁·∇)v₁ − v₂ + ½v₁ div v₁]` is a valid consequence of the pullback expansion and the divergence identity `I₂ = div W`, the ε coefficient reduces exactly to the corpus first-order transport of item (ii), and the package claims no closure and no label change.

## Source reading

**digest + targeted reads** (NOT a full scan). `make_digest.py --check` printed `DIGEST CURRENT`, but on this permanently-dirty tree that is weak evidence, and the frontier's own post-341 pass recorded `DIGEST STALE (head changed); NOT relied on`. I re-hashed and re-read every anchor from live bytes. Files read in full or in the relevant ranges: `chapters/appH-microscopic-proofs.tex` L11-26 (Problem A ledger), L2223-2297 (Jordan-cut / Darboux structural identity, the A1 spectral-measure record at L2282/L2289), L3557-3634 (constant-block lift, **item (ii) Cut L3577-3588**), L3702-3780 (340 second-order symbol), L3782-3841 (341 operator identity), L3843-3876 (Missing step), L10270-10281 (G-derived Missing-step-(i) gate); `chapters/ch17-agenda.tex` L387-409 (Problem A criterion); `reports/ledger.md` L11143/L11147; `reports/graph/frontier.yaml` `generated`/`recommended_dispatch_post341`/`gate_2`/`gate_3`; `proposals/341-*` folder listing. No file was unreadable.

**Full-scan determination.** This proposal triggers **none** of the protocol-3 mandatory full-scan conditions: (b) not a milestone; (c) it is additive and changes no definition, assumption, scope statement or status passage; (d) the digest is current and `chapters/` is committed/clean. Condition (a) ("every 5th integrated item") is carried-over bookkeeping: the frontier (`gate_3_reading_question_within_core`) ties the undischarged protocol-3(a) scan debt to the **reading-question (S)** structural gate, which 342 does not touch. I therefore do **not** claim a full scan; the verification below (extensive targeted reads + independent re-derivation + full reproduction pack + compile certificate) is what supports this bounded claim.

## Claim under review

**Claim.** For `F_ε = id + εv₁ + ε²v₂` with `v₁ = θ₀b`, `v₂ = h` (the 340 symbol), and `R_ε = F_ε⁻¹(R)`:
`⟨φ,1_{R_ε}ψ⟩ = ⟨φ,1_Rψ⟩ − ε∫_{∂R}(v₁·n)μ dσ + ε²∫_{∂R}B₂ dσ + O(ε³)`, with `B₂ = W·n` as above. Bounded sub-lemma; Problem A stays OPEN.

**Original target.** AVENUE 1 / chain 4, Problem A: the cut boundary transport gates Problem A missing step (i), which gates Problem G-derived. `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.` (appH L15-24, quoted verbatim and confirmed.) This is a bounded piece of the "orders beyond the first" clause of route-(b) sub-problem 1, **not** the target.

## Checks performed

**Reproduction pack (re-run, not inherited).**
- `verify_342_r1.py`: **31 checks, 0 failures, exit 0**, matching `output_verify_342_r1.txt`. Teeth **D1-D6 all fire** (each check is `ok` iff the perturbation *breaks* a covered case, i.e. fires; a vacuous tooth would print `FAIL`). Coverage manifest confirmed: 3 dims (2/3/4), 5 flows, 3 μ, 7 disc cases, 6 teeth. E1/E2 fire (bound holds outside the layer, disagreement inside it).
- `make_payload_342_r1.py`: `GENERATE OK`; `SELFTEST PASS (23 positive controls)`; PRE pin OK; anchor unique at line 3843; 22 payload guards `CLEAN` with all `CTRL-* FIRED`.
- Compile certificate (re-run out-of-repo): `CERT PASS`, `rc=[0,0,0,0]`, 0 undefined citations/references/multiply-defined, **Overfull hbox total 1, >2.0pt 0, max 0.245pt** (the single box is pre-existing; the payload adds none above 2pt), probe `boundary transport of the cut form` = 1, `git diff --check rc=0`, trailing-space control `FIRED`.

**Independent re-derivation (mandatory; done by hand and symbolically).**
- Inverse map: solved `F_ε(G_ε(x)) = x` order by order → `u₁ = −v₁`, `u₂ = (v₁·∇)v₁ − v₂`; verified numerically/symbolically that `F_ε(G_ε(x)) − x = O(ε³)` componentwise.
- Pullback `μ(G_ε)det∇G_ε`: ε⁰ = μ; **ε¹ = −div(μv₁)** (→ boundary `−∫(v₁·n)μ`, matching item (ii) exactly); **ε² = I₂ = a₀b₂+a₁b₁+a₂b₀** (product rule) with `a₂ = ∇μ·u₂ + ½u₁ᵀH_μu₁`, `b₂ = div u₂ + ½((div u₁)² − tr((∇u₁)²))`.
- Divergence identity `I₂ = div W`: re-derived by hand; the load-bearing auxiliary identity `div[(v₁·∇)v₁] = tr((∇v₁)²) + (v₁·∇)(div v₁)` confirmed by direct expansion. `B₂ = W·n` confirmed.
- I cross-checked the product-rule assembly (true ε² coefficient = `I₂`) on a concrete **non-radial** 3D polynomial flow (`v₁=(y+z, x−y, xz)`, `v₂=(1+x, y², z)`, `μ=x²+yz+xy`), where radial/disc cases are blind: `c1 == −div(μv₁)`, `c2 == I₂`, `I₂ == div W` all hold. (Note: an early spurious discrepancy in my own check traced to a sympy `mu.subs` double-substitution artifact in *my* script, not the proposal; the pack correctly uses function application `mu_cls(*GB)`, and direct evaluation confirms it.)

**Byte/splice accounting (recomputed independently).** PRE sha1 `acc516e7…` / 1,835,788 B / 11,159 CRLF / 0 bare LF / no BOM — byte-identical to the post-341 pin. Anchor (two-line form) occurs exactly **once** (stem alone 9×), at PRE line 3843, preceded by `CRLF CRLF`. INS sha1 `abdf69e1…` / 2,695 B / CRLF=43. POST sha1 `e3f7549e…` / 1,838,483 B; **POST = PRE + INS exactly** (1,835,788 + 2,695 = 1,838,483); recomputed-by-slicing POST is byte-identical to the on-disk spliced file; POST pure CRLF (11,202), 0 bare LF, no BOM, anchor still unique. The 45 B INS-vs-source difference is fully explained: 41 bare LF→CRLF (+41) plus the canonical blank-line join `\r\n\r\n` (+4). Line-count delta 43 matches INS CRLF=43.

**LaTeX / labels / hygiene.** `def:rhoD` (ch06 L176) and `ass:dictionary` (ch03 L362) both exist; payload defines **0** new labels (no duplicate-label risk); no process language; no `\cite` (nothing to citecheck — "no new citations" is accurate); closer `PROGRAMME CONDITIONAL` appears exactly once; `aligned`-inside-`\[...\]` matches corpus convention; support-layer inline math within the 90-byte guard.

**Consistency / no stale passages.** Grepped all 11 `beyond first order` occurrences in appH: each is either scoped `by this computation` (L3775-3776, L3836) or about a different object (selection/minimiser L2296, parametrix/Dirac/Moyal L4800-5143, algebra construction L3777/L3837) that the new paragraph does not touch. The new paragraph's scope sentence explicitly excludes the algebra/momenta/state/centre, so it does not contradict the G-derived gate's "nor orders beyond the first" (which is about the full algebra construction). Proposal's "no stale passages, additive" claim is correct.

**Relation to 340/341 (the dispatch question).** The cut-form computation uses only (i) the 340 **symbol** `σ = y + ε(θ₀b) + ε²h` to define `R_ε = σ⁻¹(R)`, and (ii) the flat Weyl spectral measure (A1: `J^Y_μ` acts as multiplication by `y`, appH L2282; joint projections `1_{σ⁻¹(R)}(J^Y)`, L2289). It does **not** invoke the Moyal-remainder operator `(𝓙−ℳ)_σ`. The 341 identity `J^X_μ − J'_μ = ε(𝓙−ℳ)_{(θ₀b)^μ} + ε²(𝓙−ℳ)_{h^μ} + O(ε³)` records the *same* symbol data at the operator level. So **341 is genuinely not a computational input**; the derivation is **not mis-scoped**. The payload's phrasing ("the same data the operator identity of the preceding paragraph records at the operator level") is accurate and does not over-claim a dependency. This correctly refines the frontier's looser "341 is the direct input" framing (ledger L11143).

## Findings

- **Minor (verification-completeness, non-blocking).** `verify_342_r1.py` Section B builds the full pullback and computes the true ε² coefficient `c2B` but only asserts it *involves* `v₂`; it does not assert `c2B == I₂/div W`. The link "true ε² coefficient = I₂" is therefore verified only indirectly (Section C disc moments + the standard product rule). I verified it independently on a non-radial 3D flow. *Optional enhancement:* add `check c2B == divW` in Section B. Does not block acceptance.
- **Minor (coverage, non-blocking).** The full boundary transport (Section C) is exercised only in 2D (disc cases); 3D/4D (Section A) verify only the divergence identity. Adequate because the formula is dimension-agnostic and the divergence identity holds in 2/3/4D, but a 3D box/annulus case would strengthen it. Non-blocking.
- **Process note (not a finding against 342).** The protocol-3(a) full-scan debt is carried by the reading-question (S) structural gate (frontier `gate_3`); this bounded additive proposal neither triggers nor discharges it.

No blocking findings. No major findings.

## Scope of what is established

- **DERIVED (established, under stated assumptions).** The second-order boundary-transport expansion; `B₂ = W·n`; the `W` formula; the divergence identity `I₂ = div W`; the auxiliary identity `div[(v₁·∇)v₁] = tr((∇v₁)²) + (v₁·∇)(div v₁)`; the ε¹ coefficient = corpus first-order transport, independent of `v₂`. These hold relative to **A1** (flat Weyl spectral measure — a consumed corpus record, appH L2282/L2289), **conditional on A2** (invertibility of `F_ε` for ε small / smooth profile, the same implicit-function regime as item (i)) and **A3** (piecewise-smooth boundary, μ smooth enough for the divergence theorem).
- **Established scoping statements.** Consumes `v₂ = h` from 340; same symbol data as 341 at operator level (not a computational dependency); momenta/state/centre/algebra **not** extended beyond first order; `O(ε³)` symbol not derived; `ass:dictionary` not derived; identification sub-problem not addressed; does **not** release the G-derived Missing-step-(i) gate.
- **OPEN / PROGRAMME CONDITIONAL.** Problem A (`ass:dictionary`) remains OPEN, CRITICAL PATH for the matrix-derived label, PROGRAMME CONDITIONAL. G-derived Missing step (i) remains gated by Problem A (appH L10277-10281). The original route-(b) sub-problem 1 target (the full Presentation-A algebra on nonconstant backgrounds with slice, momenta, state, centre, and the cut/∂M identification) is **not** closed. Still OPEN: **yes**.
- **No-go / relaxation avenues:** N/A (positive result). The proposal's own "Remaining open step" list (momenta/state/centre to second order; `O(ε³)` symbol; full algebra; identification/route-(a)) is accurate and correctly ranked as beyond this sub-lemma.

## Recommended disposition

**Integrate as ordinal 239** (package 342-a-second-order-cut). The paragraph is mathematically correct, honestly scoped, additive (`POST = PRE + INS`), compiles with no right-margin breach, introduces no new labels or citations, and closes with the single scoped status sentence consistent with the 340/341 closers. No by-slug record is needed (this is a positive bounded derivation, not a negative result). The two minor verification-completeness items above are optional enhancements for a future round, not prerequisites for integration.

## Corrected snippet

None needed — no required corrections. The payload text may be integrated verbatim.