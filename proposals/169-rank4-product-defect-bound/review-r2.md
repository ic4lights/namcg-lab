VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/1

## Verdict

The core derivation is sound and I reproduce every headline identity from scratch with an independent implementation, but the package's fourth headline property — "`C_3` is Weyl-pair-invariant: it is not an ordering artifact" — rests on an invalid inference from appH L170 and is contradicted by appH L174, so one MAJOR overclaim must be corrected before the result is recorded.

## Source reading

**Digest + targeted reads.** `make_digest.py --check` printed `DIGEST CURRENT`; on this permanently-dirty tree that is weak evidence, so I re-hashed the pin myself: working-tree `chapters/appH-microscopic-proofs.tex` is sha1 `8aae9bd8a8320d2906c250e60242f121a6db621a`, 1,049,262 B, byte-identical to the item-168 POST `proposals/168-a-rank4-window-norm-comparison/appH-spliced-r2.tex` — matching the dispatch pin. No full scan is due: the protocol-3(a) scan was discharged at ordinal 93 (ledger L3460-3462, L3500; next due 98), and I verified against the proposal that it changes no definition, assumption, scope statement or status passage (it proposes no manuscript text). No file was unreadable.

Read in full: `proposal-r2.md`; `review-r1.md`; all five `r2/` files (`moy169r2.py`, `verify169r2_machinery.py`, `derive169r2_products.py`, `moy169.py`, `JOURNAL.md`). Targeted reads: appH L1-32 (Problem A ledger label), L138-229 (order-Θ² dichotomy, matrix-side selection L140, rank-4 stationary point L146-162 incl. the L160 `A`/`L` display, Weyl pairs L164-174, trace L176-188, local constant-Θ form L190-208, per-order vanishing L210-218), L728-745 (item-167/168 frozen-window HS norms), L843-854 (Missing step); `ch17-agenda.tex` L369-410; the full frontier edge block `A.map.rank4-statelevel-egorov-bridge` (`reports/graph/frontier.yaml` L359-383); `reports/ledger.md` targeted lines (ordinals 92/93, label tallies, L3444-3445, L3486). I did **not** re-read `proposal-r1.md` or `TARGET.md` in full this round — `review-r1.md`, which I read in full and which quotes all four r1 findings verbatim, was sufficient to audit their cure; I confirmed the r1 files are frozen (mtimes 14:24-14:27, all predating the r2 work at 15:05+).

## Claim under review

**Claim (proposal-r2 "Result").** For polynomial symbols of total degree ≤ 2 in the leaf coordinates `x` (pullbacks of degree ≤ 4 in `(ζ,p)`), the chart Moyal series terminates at order 4 and the leaf pullback star product is the exact finite identity `f⋆g = fg + (i/2){f,g}_Θ + B_2 + B_3 + B_4`; parity gives `[Q(f),Q(g)] = iQ({f,g}_Θ + C_3)` with `C_3 = −2iB_3`; `B_2` is symmetric and reduces to `S = ℓ²diag(1/2,−1/2,0,0)` on linear symbols; `C_3` vanishes on coordinate symbols and is nonzero on 12 unordered degree-2 pairs; and `C_3` is Weyl-pair-invariant. The r1 obstruction is withdrawn, no M2 is claimed.

**Original target.** Problem A (matrix-to-modular map), frontier edge `A.map.rank4-statelevel-egorov-bridge` (rank 1, `attempted-open`), sub-step "products of two general symbols". *Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.* Verbatim from the problem-ledger appendix (`chapters/appH-microscopic-proofs.tex` L16-20, label `app:status`, printed last): "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL. The general matrix-to-modular map remains unproved. A scope-limited Presentation-B model may retain Assumption~\ref{ass:dictionary} and claims no derivation from the matrix model." `ch17-agenda.tex` L378 agrees ("*OPEN; CRITICAL PATH for the matrix-derived label.*"). The package touches no label, and I confirmed no label text was altered anywhere in the tree.

## Checks performed

**Reproduction pack (re-run, all through `scripts/run_capped.py`, no IO-encoding override needed).**
- `python scripts/payload_kit.py selftest`: `SELFTEST PASS (23 positive controls fired)`. The package ships no payload, generator or spliced file, so the `cert` line is inapplicable — noted, not a gap.
- `verify169r2_machinery.py`: `MACH169 PASS=17 FAIL=0 TEETH_FIRED=7`, rc=0, wall 2.2 s — **matches the claim exactly**. All 7 teeth fire.
- `derive169r2_products.py`: `PROD169 PASS=7 FAIL=0 TEETH_FIRED=3`, rc=0, wall 42.8 s — **matches the claim exactly**. All 3 teeth fire.
- The r1-era subset bug is genuinely fixed: the source reads `NQ = len(lin)` (= 4), and `tooth-c3gen`/`tooth-term` iterate `range(NQ, nsym)` and fire, which they could not do under `NQ = len(quad)`.
- r1 finding 3 cured: all four `r2/*.py` files contain **zero bytes > 127**, so no console encoding can fail; both scripts ran clean with rc=0 under the default console.
- The dispatch's "`T.inv()` outside `tooth-r1`" requirement is satisfied: `.inv(` occurs exactly once in the whole `r2/` tree, at `verify169r2_machinery.py:157`, inside `tooth-r1`.
- Round-1 oracle `scratch/gk169/indep_check169.py` re-run against the current tree: 17/17 PASS.

**Independent re-derivation** — `scratch/gk169/indep_check169r2.py`, written by me on a deliberately different code path from `moy169r2.py` (derivative tensors by `sympy.Poly` coefficient extraction rather than iterative differentiation; Moyal terms by explicit enumeration over the **full** 4×4 index grid with runtime pruning on a **runtime-scanned** nonzero-θ set, no hardcoded `PAIRS`; the leaf star product evaluated numerically at random points of Ω with the inverse chart obtained by **numerically solving** the 2×2 system of appH L156; termination tested at chart order **6**, not assuming 4; **two** values of ℓ). Result: `INDEP169R2 PASS=29 FAIL=0 TEETH_FIRED=5`, rc=0. At both ℓ = 1.0 and ℓ = 2.3 and at random points of Ω:
- **Termination**: chart orders 5 *and* 6 vanish on all 196 ordered pairs — the order-4 bound is real, not assumed.
- **appH L162 reproduced from scratch**: linear pairs = `[fg, (i/2)Θ_kl, S_kl, 0, 0]` with `S = ℓ²diag(1/2,−1/2,0,0)`. I also hand-enumerated the n = 2 term: for `x_0` the valid same-block combos `(02)(20), (13)(31), (20)(02), (31)(13)` each give θ-product −1 and derivative product ℓ², so `t_2 = (−1/8)(−4ℓ²) = +ℓ²/2 = S_00`; for `x_1` four combos give `t_2 = −ℓ²/2 = S_11`; `x_2, x_3` are linear so `t_2 = 0`. (My first pass missed the same-block combos and got ℓ²/4; full enumeration corrected it — the scripts are right.)
- **Parity** `t_n(g,f) = (−1)^n t_n(f,g)` on all 196 pairs, orders 0-6; I re-derived the argument independently (the nonzero-θ index set is closed under component swap because θ is antisymmetric, so reversal maps a combo to one with θ-product `(−1)^n`).
- **Exact commutator** `f⋆g − g⋆f = i{f,g}_Θ + 2B_3` on all 196 pairs; and `C_3 = −2iB_3` is the consistent definition.
- **`C_3` vanishes** on all 4×14 coordinate-symbol pairs.
- **Counts**: `C_3` nonzero on exactly **24 ordered = 12 unordered** quadratic×quadratic pairs, antisymmetric; `B_4` nonzero somewhere (order-4 termination sharp).
- **Representative values** at both ℓ: `C_3(x_0², x_0x_2) = 3ℓ³x_2/2` and `x_0²⋆(x_0x_2) = x_0³x_2 + iℓx_0²x_2 + 2ℓ²x_0x_2 + 3iℓ³x_2/4`.
- **Coefficient set**: |coefficients|/ℓ³ ∈ {0, 1/2, 1, 3/2} (0 = channel absent), linear in `(x_2,x_3)`.
- **The chart carries the constant bivector to Θ**: `Θ^{02} = θ^{ab}∂_a x_0 ∂_b x_2 = −ℓ²ζ_1 = ℓx_2 = Θ_02`, as appH L158 states. The Poisson tensor in the coordinate basis is the structure function; no matrix inverse enters.
- **The r1 artifact re-confirmed as an artifact**: at `(ℓ,x_2) = (1,3)`, `(Θ⁻¹)_02 = −0.12` while `Θ_02 = 3` and the exact commutator state value is `3i = iΘ_02`. The r1 "factor ~25" is fully explained by the misidentification.
- **My own positive controls all fire** (corrupted `θ^{02}` breaks the `S_00` record; cubic chart symbols `z_1³, p_1³` have a nonzero order-3 term; quartic `z_1⁴, p_1⁴` reach order 4; sign-flipped `p_2` breaks the round trip; doubled `c_02²` breaks `Θ_02`). Two of these initially failed and the fault was mine, not the package's: `F = G = −(ζ·p)³` has a vanishing order-3 term because `Σ_{nz} θ^{ab}g_a g_b = 0`, and a degree-3 pair cannot reach order 4.
- **Cross-implementation agreement**: my `B_3(x_0², x_0x_2)` and the researcher's symbolic `3iℓ³x_2/4` agree to 1e-9 at a test point.

**Additional independent check (appH L160).** With the differential realization `E_0 = ζ·∇+1`, `E_1 = ζ_2∂_1 − ζ_1∂_2`, the manuscript's `A = i − X_0/ℓ`, `L = −X_1/ℓ` give `ζ_1A + ζ_2L = −i(ζ_1²+ζ_2²)∂_1 = |ζ|²p_1` **exactly** — the `+i` in `A` is genuine (it cancels the constant in `E_0`). The manuscript record is correct and the package's classical inverse chart is its classical limit.

**Frozen-record integrity.** The r1 comment typo (review-r1 finding 4) is still present in the frozen `explore_product_structure.py` L37 — correctly *not* silently edited. r1 mtimes 14:24-14:27, untouched.

**Not verified / not applicable.** Literature: the proposal uses no citation and marks the two scout leads (arXiv:2508.19968; DOI 10.1002/cpa.3160320304) as unused and not independently verified — rule 8 satisfied; there are no BibTeX entries, so `citecheck.py` is inapplicable. Right-margin discipline and the build scan are inapplicable (no `.tex` in the package). The claim C9 (the `B_2` ↔ appH L140 matrix-selected correction match) is **not** verified by me either; I accept the proposal's own decision to leave it conditional.

## Findings

**1. MAJOR** — Location: `proposal-r2.md` "Result" item 4, and claim-classification row C8.
**Finding:** The claim "`C_3` is Weyl-pair-invariant: it is not an ordering artifact", justified by "`Q_{α,n} = Q` exactly on this class (a reading of appH L170)", is an invalid inference.
**Reason:** appH L170 gives `Q_{α,n}(f) = Q(f)` for `f` of degree at most 2 in `(x_0,x_1)` with smooth coefficients in `(x_2,x_3)` — a statement about the **input** symbols `f, g`. `C_3` is read off the **product** symbol `f⋆g`, which has degree at most 4 in `x` and lies outside that class: for the package's own representative pair, `x_0²⋆(x_0x_2)` contains `x_0³x_2`, of degree 3 in `(x_0,x_1)`. So `Q_{α,n}` and `Q` need not agree on it, and the symbol of the (Weyl-pair-independent) operator product is quantization-map dependent. The manuscript says exactly this: appH L170 limits the invariance claim to "the same product `x_k⋆x_l`, with the same `S`, and the same order-Θ² part of the star product on Ω", and appH L174 states the opposite at the next order — "The order-Θ³ part is therefore fixed only up to this two-parameter family of equivalences." `C_3 = −2iB_3` *is* order-Θ³ data. appH L172 makes the mechanism concrete: `Q_{α,n}(f) − Q(f) = −(1/12)ℓ³Re[(α−in)(∂_0−i∂_1)³f]`, and `(∂_0−i∂_1)³(x_0³x_2) = 6x_2 ≠ 0`. (Caveat I state plainly: L172 is exact for *cubic* symbols, so this exhibits the gap in the inference, not a proof that the family shifts `C_3` for these pairs; that computation is not in the package.) The classification row hedges C8 as an "established *reading*", but the Result-section statement is unqualified and the gloss "not an ordering artifact" is precisely the scope claim that fails.
**Required action:** Withdraw or restate Result item 4 at the operator level, and reclassify C8 as open. See the corrected snippet. No new physics is needed.

**2. MINOR** — Location: `proposal-r2.md` "Result" item 2, versus its own section 3.
**Finding:** Result item 2 says the appH L210-218 per-order vanishing "is exactly the linear-symbol special case of this identity"; section 3 says the reverse ("This is the linear special case of appH L210-218"). The two contradict each other, and Result item 2 has the direction backwards.
**Reason:** appH L210-218 extends `[X_k, Q(f)] = iQ(Θ_kl ∂_l f)` to *every* smooth `f` of polynomial growth, so it is a **generalisation** of the package's `C_3`-vanishing statement (which is restricted to a degree-≤2 second slot), not a special case of it. The mathematics is consistent either way — I verified `C_3` vanishing on all 4×14 coordinate-symbol pairs independently, and it is implied by appH L210-218 — only the stated relation is inverted. Since the ledger/frontier record will quote one of the two sentences, the inversion matters.
**Required action:** Restate Result item 2 to match section 3. See the corrected snippet.

**3. MINOR (informational, no action in this package)** — Location: `proposals/169-rank4-product-defect-bound/review-r1.md` L9 (frozen record).
**Finding:** The round-1 review quotes the appH sha1 as `8aae9bd8a8320d4906…`; the true hash, and the frontier and ledger records, carry `8aae9bd8a8320d2906…` (a "4" where it should be "2").
**Reason:** Verified by re-hashing the working tree and comparing with `reports/graph/frontier.yaml` and `reports/ledger.md`.
**Required action:** None for this proposal (`review-r1.md` is a frozen audit record and I do not edit it). The orchestrator should not propagate the typo into the item-169 ledger entry.

## Scope of what is established

**Established identities/derivations (verified by me independently, on a different implementation, at two values of ℓ and random points of Ω).**
- The degree-≤2 class terminates the chart Moyal series at order 4 (orders 5 and 6 vanish on all 196 pairs), giving the exact finite product `f⋆g = fg + (i/2){f,g}_Θ + B_2 + B_3 + B_4` on Ω (`r² > 0`).
- The parity structure and hence the exact commutator identity `[Q(f),Q(g)] = iQ({f,g}_Θ + C_3)`, `C_3 = −2iB_3`.
- `B_2` symmetric; on linear symbols it reduces to the integrated record `S = ℓ²diag(1/2,−1/2,0,0)` (appH L162) — a from-scratch reproduction, not a re-run of the researcher's setup.
- `C_3` vanishes whenever one slot is a coordinate symbol (4×14 pairs); `C_3` is nonzero on exactly 12 unordered / 24 ordered degree-2 pairs, all `O(ℓ³)`, linear in `(x_2,x_3)` with |coefficients|/ℓ³ ∈ {1/2, 1, 3/2}; the representative product is exact.
- The corrected machinery reproduces appH L150/L156/L158/L162/L176 on both the chart and leaf sides, with the structure function (never a matrix inverse) as the Poisson tensor. The r1 obstruction is genuinely withdrawn and is caught by a positive control.
- **Scope qualifier that must travel with all of the above:** the class is *polynomial symbols of total degree ≤ 2 in `x`*, bounded and stated exactly; the identities are exact on that class only, with no convergence or remainder statement for general smooth symbols.

**Conditional.** C9 — the identification of `B_2` with the appH L140 matrix-selected correction. Correctly left conditional by the proposal; I did not verify it either. It remains a well-defined follow-up.

**Open / not established.** C8 — Weyl-pair invariance of `C_3` (finding 1); appH L174 records the order-Θ³ part as fixed only up to the two-parameter family. C10 — general smooth symbols (formal series, bounds). C11 — the chart-vs-frozen gap for general degree-2 symbols. The HS/window norm estimates for `C_3` (deferred, D4).

**DERIVED or PROGRAMME-CONDITIONAL?** The verified content is a **DERIVED bounded sub-step within a PROGRAMME CONDITIONAL problem**: it derives exact identities for a stated class; it does not derive the Missing step. **Problem A stays OPEN / CRITICAL PATH for the matrix-derived label / PROGRAMME CONDITIONAL**; no label is touched, and nothing is identified with `H_D` or `U_ent`, no `(α,n)`/ordering/κ selection is made, and spacetime remains emergent. The frontier target itself is legitimate: `missing_inputs` (frontier L370) and `lead_for_researcher` lead (ii) (L379) name "products of two general symbols", and `post93_note` (L383) records that items 166/167/168 treated products of the *frozen* comparison defect symbols — which appH L732-736 confirms (`‖Q(x_0)Q(x_0) − Q(x_0 ⋆_{Θ(x_*)} x_0)‖²_HS`). This package attacks a different, genuinely new object.

**Avenues that could still favour the derivation, ranked** (pointers from the live records, not originated here):
1. **The Weyl-pair status of `C_3`** (finding 1) — cheapest and most decision-relevant: decide whether the two-parameter family shifts `C_3` at exactly its own order. A defect object whose leading order is gauge-ambiguous is not yet an input to anything downstream.
2. **General-symbol product control with explicit remainder bounds** (C10) — the named upstream gating step for the Missing step and the derivation-first priority; it is the template the parity/termination structure above would have to control.
3. **The chart-vs-frozen gap for general degree-2 symbols** (C11) — the natural bridge connecting `B_n`, `C_3` to the integrated item-166/167/168 frozen-window defect symbols and their HS norms.
4. **The symbol-level match with the appH L140 matrix-selected `B_2`** (C9) — would upgrade a conditional to established; the proposal records that L140's index conventions are the obstacle.
5. **HS/window norm estimates for `C_3`** (D4, deferred) — analysis-heavy and downstream of 1-3.
6. **The continuum limit** — the one ch17-named completion component (`ch17` L390-392) with no routable edge anywhere on the frontier (`post93_note` lead (i)); it would have to be originated as a new edge, not run from this one.

## Recommended disposition

**Nothing is integration-ready as manuscript text this round, and I concur with D3.** The package proposes no payload, and a sub-step payload on the strength of a round-1 history that produced an artifact would be the wrong move. The correct disposition is:

1. **Revise the proposal** to cure findings 1 and 2 (both are wording/classification corrections needing no new physics), then re-issue.
2. **Record the round as a derivation-only entry** in `reports/ledger.md` and the frontier: DERIVED bounded sub-step on `A.map.rank4-statelevel-egorov-bridge`, PROGRESS improving, Problem A labels untouched, with the C8 item listed as OPEN (not as established). Do not carry the review-r1 hash typo (finding 3).
3. **If a conditional paragraph is later wanted** next to the appH L218 closer, it must (a) omit the Weyl-pair-invariance claim or state it as open, (b) be scoped as exact identities on the stated polynomial degree-≤2 class with no convergence claim, (c) keep C9 conditional, (d) identify nothing with `H_D`/`U_ent` and select no `(α,n)`/ordering/κ, and (e) close with one scoped status sentence leaving Problem A OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL. That is a separate round with its own gatekeeper ACCEPT before any integration.

## Corrected snippet

No manuscript text is proposed, so there is no manuscript snippet. These are the smallest corrections to the *proposal* text; both need no new physics and add no assumption.

**Finding 1** — replace "Result" item 4 with:

> 4. On this class the quantization **operators** agree across the Weyl-pair family: `Q_{alpha,n}(f) = Q(f)` exactly for every `f` of degree at most 2 in `(x_0,x_1)` with smooth coefficients in `(x_2,x_3)` (appH L170), and the whole degree-`<= 2` class qualifies, so the operator product `Q(f)Q(g)` is Weyl-pair independent. The **symbol** of that product is not shown to be: `f star g` has degree at most 4 in `x` and lies outside the class where appH L170 gives the equality, and appH L174 records that the order-`Theta^3` part is fixed only up to the two-parameter family of equivalences. Whether `C_3` is invariant under that family is **open**; no ordering selection is made here.

and change classification row C8 to:

> | C8 | `C_3` is Weyl-pair-invariant | **open** (the operator product is Weyl-pair independent by appH L170; the symbol-level `C_3` is not, and appH L174 records the order-`Theta^3` part as fixed only up to the family) |

**Finding 2** — in "Result" item 2, replace the second sentence with:

> The per-order vanishing `[X_k, Q(f)] = i Q(Theta_kl d_l f)` of appH L210-218 holds for every smooth `f` of polynomial growth, so it **generalises** this statement; the degree-`<= 2` restriction here is the special case (as section 3 states).

---
Journal and verification script persisted at `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk169\journal-r2.md` and `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk169\indep_check169r2.py` (re-runnable: `PYTHONIOENCODING=utf-8 python scripts/run_capped.py --timeout 600 python scratch/gk169/indep_check169r2.py`, 29/29 PASS, 5 teeth, rc=0). The round-1 oracle `scratch/gk169/indep_check169.py` still passes 17/17. I made no write outside `scratch/gk169/`.