VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: improving | OPEN: 1/1

## Verdict

The package is a sound, honestly-bounded presentation whose mathematics I re-derived independently and whose mechanical reproduction is byte-exact and compiles clean, but one sentence of the payload asserts a false operator identity (`payload_src_347_r2.tex` L46-47) that the pack's own G10a refutes, and the pack carries one dead control that inflates its published "25 CTRL FIRED" invariant; both are two-line corrections that need no new physics.

## Source reading

**Direct targeted reads of `chapters/` — no full scan, and I do not claim one.** The digest was not load-bearing: I read every passage I rely on straight from the files.

- Working tree **clean** (`git status --porcelain` → 0 lines), so `dirty-chapters` / protocol 3(d) does not apply. `scratch/digest.md` (35,851 B, mtime 2026-12-31 21:24:56) is newer than every `chapters/*.tex`, but I did not run `make_digest.py` (it writes outside my permitted area) and did not need to.
- **Protocol 3(c): NOT triggered.** The package adds one bounded paragraph. It changes no definition (`def:rhoD` untouched), no assumption (`ass:dictionary` untouched and explicitly not derived), no existing scope statement, no status passage. The payload's closer restates appH L16-17 without altering it. ⇒ full scan not mandatory.
- **Protocol 3(a): NOT triggered by this package.** This is a revision round of a round-1 `REJECT`; nothing has been integrated, so the 5th-integrated-item counter is unaffected. I did not verify the counter itself.
- Passages read in full this round (all verbatim): appH L10-30 (ledger label), L3556-3566, L3626-3634, L3694-3700, L3890-3925, L3930-3960, L4014-4024, L4248-4290 (anchor + Missing step + route-(a) supply verdicts), L8793/8801/8805, L9197, L10072, L10253, L10327, L10680-10700; ch17 L400-414 and L698-766 (`sec:ch17-done`); ch06 L146-196 (`def:rhoD`); ch03 L356-368 (`ass:dictionary`). Plus corpus-wide literal substring surveys and a byte-level scan of the entire inserted region.
- No file was unreadable. No computation was dropped: my first buffered re-run of the pack appeared truncated mid-stream, so I re-ran it unbuffered; both runs now agree line-for-line (see Checks performed).

## Claim under review

**Claim.** A bounded paragraph for the route-(b) block of the problem-ledger appendix assembling generators and relations on the slice one-particle space: the slice CCR is exact at every order in ε; the centre clause is an exact bulk-term identity against the graph density with `B_1=0`, `B_2=-(i/2)θ_0^{μβ}∂_β|∇H_1|²`, and is density-sensitive; the dressed cut `P_ε(R)=1_{σ_ε^{-1}(R)}(J^Y)` is a PVM and `R↦P_ε(R)` a Boolean-algebra **homomorphism**, with injectivity stated as open; the cut/momentum defect `[M_χ,Π_k]=i∂_kχ` has normal datum `−n_k` and is **not** the recorded transport, whose datum is the scalar `−∫_{∂R}μ v_1·n`; all formal, no existence/convergence/positivity/self-adjointness claim.

**Original target.** Problem A, route (b) sub-problem 1 (appH L4264-4267): "constructing that algebra on nonconstant backgrounds, with its slice, canonical momenta, state and centre". appH L10690 names it explicitly: "constructing the algebra in general, with its slice, canonical momenta, state and centre, is the first sub-problem of Problem~A route~(b) and is not constructed".

**Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.** (appH L16-17, quoted verbatim.) The critical-path set re-derived from ch17 L713-752 is A, B, C, D1, E, F, G-derived, N, with H, I, J optional (ch17 L705, L764-765) — matching the current snapshot. The proposal recommends **no** label change and I concur.

## Checks performed

**Mechanical reproduction — all re-run by me, all reproduced.**

| Item | Pinned | My result |
|---|---|---|
| PRE `chapters/appH-microscopic-proofs.tex` | 1,859,491 B / `c83805d5…3af5` | identical |
| INS (CRLF payload) | 6,919 B / `d2f2e595…` | rebuilt and matched byte-for-byte |
| POST `appH-spliced-347-r2.tex` | 1,866,410 B / `959d93ec…a70` | identical; `POST == PRE[:ia]+INS+PRE[ia:]` → **True** |
| Splice arithmetic | 1,859,491 + 6,919 = 1,866,410 | **True** |
| Anchor (2-line, `\paragraph{Missing step.}` + next line) | unique, offset 580010, line 4255 | count **1** in PRE and **1** in POST; offset 580010 / line 4255; moves to POST line **4364**; payload occupies POST **4255-4363**; PRE prefix and POST suffix unchanged |
| `payload_kit.py selftest` | PASS | `SELFTEST PASS (23 positive controls fired…)` |
| Generator | 34 guards / 34 controls, 53 controls, 0 dead | identical; `GENERATE OK`; rewrote POST to the pinned hash |
| Verify pack | 299 / 274 PASS / 25 CTRL / 0 FAIL / 0 VACUOUS | identical, twice (198.9 s and 205.1 s); result lines **identical** between the buffered and unbuffered runs |
| Per-group tallies | PIN 8/3, G1 120/0, G1b 54/0, G1c 1/1, G1d 1/1, G6 13/2, G2 24/0+1/2, G3 5/2, G3b 1/0, G7 6/5, G8 18/0, G4 9/1, G9 6/2, G5 2/3, G10 5/3 | **every group matches exactly** |
| `payload_kit.py cert` | CERT PASS, 728 pp, Overfull total 1 / >2 pt 0 / max 0.245 pt | re-run independently: **identical in every field**, all five probes 1/1/1/1/3, `git diff --check rc=0`, control FIRED, scratch removed |
| Inserted-region hygiene | — | 0 `\label`, 3 `\ref` (`def:rhoD`×2, `ass:dictionary`×1, both resolve), 0 `\cite`, 0 non-ASCII, 0 BOM, CRLF-clean, no stray CR; 0 labels added or dropped corpus-wide |
| Right margin | 0 boxes > 2 pt | confirmed by my own cert run |
| r1 artifacts untouched | — | all `*_r1.*` retain Dec-31 22:13-22:17 mtimes; `verify_347_r1.py` contains **no** `or True` |

**Independent re-derivation (not relying on the pack or on the researcher's characterisation).** `scratch/gk347r2/gk_r2_core.py`, sha1 `cc51f016…b71d`, 6,552 B — **19 checks, 0 failures**:

- A1 `ρ^{-1/2}(−i∂)ρ^{1/2} = −i∂ − (i/2)∂log ρ`; A2/A2b `⟨Sf,g⟩_ρ+⟨f,Sg⟩_ρ = −i∂(ρfg)` ⇒ **S is SKEW**, with a non-vacuity assertion that it is not symmetric; A3/A3b the shift **alone** (a multiplication operator) is **SYMMETRIC** and not skew; A4/A4b the plain lift leaves residual `i(∂ρ)fg ≠ 0`; A5 adding the shift cancels that residual exactly.
- B1-B7: `B_1=0`; `B_2=−(i/2)θ_0^{μβ}∂_β|∇H_1|²`; **C16 confirmed** — `B_3=−i[θ_0^{μβ}∂_β(∇H_1·∇H_2)+(1/2)θ_0^{αβ}(∂_αv_1^μ)∂_β|∇H_1|²]`, derived with **general** functions, not a quadratic model; B4 agrees term-for-term with my round-1 R2d datum; B6 truncation order-consistent at ε¹,ε² and changes ε³; B7 `div X_1^μ=0`.
- C1-C4: conjugated lift = plain lift + shift; **"the symmetrisation shift IS `ρ^{-1/2}(−i∂_β)ρ^{1/2}`" is FALSE**; the difference is exactly `−i∂f ≠ 0`.

`scratch/gk347r2/gk_r2_identity.py`, sha1 `d8efd90a…adfe`, 1,350 B, prints `conj − shift = −I·f′  (== plain lift? True)` and `EQUAL? False`, then tracebacks on a malformed trailing line (an arity error of mine, `bil() takes 2 positional arguments but 3 were given`). The load-bearing result printed before the fault and the skew/symmetric properties were re-established cleanly in `gk_r2_core.py` A2/A3/A3b, so nothing is lost. Reported rather than dropped.

**Non-import claim (item 2) verified.** `verify_347_r2.py`'s only `open(` is L86 reading `chapters/appH-microscopic-proofs.tex`; no `exec/eval/importlib/__import__/subprocess/os.system/sys.path`; the sole `gk347` mention is a comment at L668. All `scratch/gk347/` files retain mtimes Dec-31 22:19-23:06, before the r2 work. "Did not run" is not independently verifiable but is consistent with everything I can check.

**Corpus literal counts (items 3, 4) — every figure re-derived by me.** `\mathsf T` = **49 occurrences** (35 lines); `^{\mathsf T}` = **21** (19 lines); block L8793-L8972 = **28**, of which **0** are transpose superscripts; residual outside the block and outside the transpose set = **0**, so 21+28 = 49 exactly. Braced `\mathsf{T}` and `\mathsf{\Pi}` = **0**. `Gauss-law` = **8** at exactly L3688, L3912, L5941, L6932, L7465, L7493, L7636, L7688. `density-sensitive` = **1**, at **L3904** ("The centre identification is density-sensitive.") — item 4 **VERIFIED**. `slice-generators` = 0, `M_\chi` = 0, `Boolean` = 0, `unit surface density` = 0, `slice algebra` = 0, `symmetrisation` = 0. `1_{\sigma^{-1}(R)}(J^Y)` = 5 at exactly L2289, L3577, L3848, L4017, L4142. `symmetrised` = 4 lines, `symmetrized` = 3 genuine + 1 `antisymmetrized` (L155). so(4,2) `T_a` confirmed plain at L9197, L10072, L10327; kernel `\Pi_a` at L10253.

**Patch script (item 6) verified.** `patch_proposal_347_r2.py` (sha1 `e8f91cbe…a27`, 10,770 B) opens exactly two files, both `proposal-r2.md` (L32 read, L205 write); nine `sub()` calls each asserting `count == 1`; post-conditions assert `out != orig`, no CR introduced, header unmoved. I confirmed `proposal-r2.md` (sha1 `74be7b93…293c`, 65,285 B) **is** the post-patch state: all eleven post-patch markers present exactly once, eight of nine pre-patch strings absent, `<<VERIFY` placeholders 0, CR count 0. The ninth ("P8old") is present once **by design** — P8 appends a bullet after an existing one, so its `old` string survives as a prefix. **No pre-patch backup exists**, so the draft state is unrecoverable; this is the pinned-file supersession hazard, and it is acceptable here only because the script is retained and re-running it deterministically trips its own assertions.

**Not verified:** nothing in this package cites the literature (§7: no new citation, `bib/` untouched), so `citecheck.py` was correctly not required and I ran nothing against Crossref/arXiv. I did not run `build_check.py` (it restores the tracked PDF and writes to the repo); the out-of-repo `cert` run covers compilation, undefined references and right margin instead.

## Findings

### NEW-1 — MAJOR — false operator identity, and an undeclared colliding symbol

**Location.** `payload_src_347_r2.tex` L44-51 (= POST appH L4297-4305). Repeated in `proposal-r2.md` L29-32 (Result item 2). Contradicted by the proposal's own §6(a) L301 and by the pack's G10a.

**Finding.** The payload states:

```
the momentum-side object controlled by
the same function is the symmetrisation shift
\(-\tfrac{i}{2}\partial_\beta\log\rho_\epsilon\), which is
\(\mathsf{\Pi}_\beta=\rho_\epsilon^{-1/2}(-i\partial_\beta)\rho_\epsilon^{1/2}\)
and whose formal adjoint … is minus itself
```

The symmetrisation shift is **not** the conjugated lift. `S = ρ^{-1/2}(−i∂)ρ^{1/2}` satisfies `Sf = −i∂f − (i/2)(∂log ρ)f` = (plain lift) + (shift). The shift alone is a multiplication operator.

**Reason.** Three independent confirmations. (i) My `gk_r2_core.py` C1/C2/C3/C4 and `gk_r2_identity.py` (`conj − shift = −I·f′`; `EQUAL? False`). (ii) **The pack's own G10a** (`verify_347_r2.py` L794-796) asserts `Sconj(ff) − Sshift(ff) == 0` with `Sshift(w) = −i∂w − (i/2)(dlog ρ)w` — i.e. it *proves the negation* of the payload sentence. (iii) The proposal's own §6(a) L301 writes `S = rho^{-1/2}(-i∂)rho^{1/2} = -i∂ - (i/2)(∂log rho)`, which is correct and inconsistent with the payload.

The sentence is defective under every reading. If "which is" attaches to "the momentum-side object" rather than "the symmetrisation shift", the two noun phrases are still in apposition and denote one object. And the property the sentence then attributes — "formal adjoint … is minus itself" — is true of `S` and **false of the shift alone**, which is symmetric (my A3/A3b). So a true property is attached to a mis-identified object.

**Consequence for the pack.** No green check covers this sentence, because the sentence is false and nothing asserts it; G10a/G10b prove the opposite. This is the "green checks are not coverage" lesson running in reverse, and it is the one place in the package where a 299-check pack and the integrated text disagree.

**Gatekeeper self-correction — stated plainly.** The false identification is in **my** round-1 m5 corrected snippet (`review-r1.md` L350-356): *"…is the symmetrisation shift `-(i/2)∂_β log ρ_ε`, which is `ρ_ε^{-1/2}(−i∂_β)ρ_ε^{1/2}` and is symmetric for the bilinear pairing…"*. My snippet was wrong on **two** counts. The researcher caught one — "symmetric" → "minus itself" (deviation (a), §6(a)) — and inherited the identification half verbatim. **Deviation (a) is CORRECT and my r1 snippet was WRONG on skew.** I record this so the correction is not lost and so the researcher is not credited or blamed for an error that was mine.

**Secondary defect (a fresh m2-class collision).** `𝖯𝗂` is given two different definitions in one paragraph: `𝖯𝗂_a=−i𝖳_a` (L15-16, L29) and `𝖯𝗂_β=ρ_ε^{-1/2}(−i∂_β)ρ_ε^{1/2}` (L47). The notation list at L14-17 declares exactly four new symbols — `𝖳_a`, `𝖯𝗂_a`, `M_χ`, the shift — so `𝖯𝗂_β` is an undeclared fifth symbol colliding with a declared one, with a bulk index β sitting alongside the slice index a. The corpus also uses `\Pi_a` for kernel momenta at appH L10253.

**Required action.** Replace L44-51 with the corrected text in the snippet section below (no new physics, no new assumption). Either drop the `𝖯𝗂_β` symbol — my recommendation, since it is undeclared and collides — or declare it as a fifth symbol and give it an index that cannot be read as the slice frame. If the payload text changes, the `m5 pairing wording` package guard in `make_payload_347_r2.py` and the pinned PRE/INS/POST hashes must be updated in the same step. **Whether to drop the symbol or declare it is a naming choice: `RESEARCHER-DECISION`.**

### NEW-2 — BLOCKING (standing dead-control rule) — a control that cannot fail

**Location.** `verify_347_r2.py` L106-107; recorded output line 12.

```python
ctrl("anchor uniqueness is load-bearing (a one-byte edit destroys it)",
     (b[:-1] + bytes([b[-1] ^ 0x01])).count(ANCHOR) == 1 or True)
```

**Finding.** `X == 1 or True` is unconditionally True, so this control fires whatever the file contains. It is counted in the pinned invariant "25 CTRL FIRED" that a future reviewer will diff against. It is doubly defective: the one-byte edit flips the last byte of appH, roughly 7,300 lines after the anchor at offset 580010, so it could not destroy anchor uniqueness even if the expression were live — the name mis-describes what it tests.

The genuine control is immediately below (L108-112), and the comment at L108-109 shows the author knew the control above had to be able to fail and then supplied a live one without removing the dead one:

```python
b2 = b.replace(ANCHOR, ANCHOR[:-2], 1)
ctrl("anchor count changes when the anchor is altered", b2.count(ANCHOR) == 0,
     "count unchanged; control vacuous")
```

`grep "or True"` in `verify_347_r1.py` returns nothing — new in r2. An AST scan of every `ok()`/`ctrl()` call site in `verify_347_r2.py` finds **exactly this one** syntactic tautology; I answer the researcher's request at L951-954 for the *generator* separately (34 guards / 34 controls fired / 0 dead, re-run by me).

**Required action.** Delete L106-107 and update the pinned invariants in the reproduction pack from **299 / 274 / 25** to **298 / 274 / 24**, and the per-group PIN tally from 8/3 to 8/2. The substance is unchanged — L110-112 covers anchor-uniqueness sensitivity and fires. Marked blocking because the standing rule is explicit that a dead control is blocking and because a published count that includes a non-firing control is false assurance; the mathematics is untouched.

### NEW-3 — MINOR — `G7d` name overstates its check

`verify_347_r2.py` L517-518: `ok("G7d  defect datum is nonzero for every th", any(…defect[k].subs(th_s, Q(1,3)*sp.pi) != 0 for k in (0,1)))`. The name says "for every θ"; the code substitutes one value θ = π/3 and takes an `any` over k ∈ (0,1). It establishes "at θ = π/3 at least one component is nonzero". Rename to match, or sweep several θ. The adjacent control at L513-516 does test two slots (θ = 0 and θ = π/2) and is sound.

### NEW-4 — MINOR — unfalsifiable control at G7

`verify_347_r2.py` L519-521 is a disjunction of two symbolic non-vanishing tests with `b0, b1, th_s` free. The first disjunct forces `b_1=−1/2, b_0=0`; the second forces `b_1=0, b_0=1/2`; they cannot both vanish, so the control cannot fail. Not a syntactic tautology (the AST scan does not flag it) but soft-dead. Fix: substitute the G7a/G7b witness backgrounds `b=(0,−1)` and `b=(+1,0)` before testing, or drop the `or` and test each disjunct at a fixed witness.

### NEW-5 — MINOR, proposal-internal — "196608 colliding pairs" is not a pair count

`proposal-r2.md` L46-49. From G6's construction (`verify_347_r2.py` L304-312, L329-330), `coll6` appends one entry per region whose image was already seen, so `len(coll6) = 262144 − 65536 = 196608` is the number of regions **in excess of** the distinct images, not the number of unordered colliding pairs. Since `P_6(R,IMG6)` depends only on `R ∩ IMGset6` (16 points) and `Xneg` has 18, every image class has exactly four preimages, so the unordered-pair count is `65536 × C(4,2) = 393216`. The payload contains no numbers, so this does not touch the integrated text.

On the researcher's re-check request (L948-950): the symmetric-difference property **is** general — equal images force the two regions to agree on `R ∩ IMGset6`, so their difference lies in the two off-support points — but L315-319 verify it for `coll6[0]` only. A coverage gap, not an error. Both G6 controls fire (output lines 208 and 216).

### NEW-6 — MINOR, proposal-internal — P9 runtime attribution is wrong for G2

`proposal-r2.md` L701-703 (identical text injected by patch P9): *"209.9s observed, dominated by G8's symbolic expansions (~175s) and G6's `2^18`-region enumeration (~32s); G2 is ~32s and every other group under 2s."* From the pack's own header timings (`hdr` prints `time.time() − T0`, L73-76), the group consuming the interval after its header is: **G8 = 209.4 − 34.8 = 174.6 s** ✓, **G6 = 34.0 − 1.9 = 32.1 s** ✓, but **G2 = 34.1 − 34.0 = 0.1 s** (G2-controls 0.3 s), not ~32 s. The ~32 s belongs to G6, which the same sentence already counts, so the breakdown sums to 239 s against a 209.9 s total — an internal inconsistency that should have flagged the error. "every other group under 2s" is correct (largest other is G1b at 1.6 s). Delete "G2 is ~32s and".

### NEW-7 — MINOR, dispatch-relevant — avenue 1 is mislabelled "route (a)"

`proposal-r2.md` L859 (avenue 1) and L829 (Remaining-open-step item 2) label the identification work "route (a)". In the corpus, "route (a)"/"route (b)" are used **exclusively** for the two routes of the Problem A missing step (appH L4257, L4262-4265, L4283-4284, L4287-4288; and appH L10690: *"…is the first sub-problem of Problem~A route~(b)"*). Route (a) is "a derivation of `ass:dictionary` from the matrix model that specifies the Hilbert space, the Weyl map, the continuum limit and the error at each order in Θ, and that supplies the Presentation-A carrier" (appH L4257-4262). What avenue 1 describes — proving the payload's `𝖳_a`, `𝖯𝗂_a`, `P_ε(R)`, `B^μ` coincide with the 325 first-order lifted momenta and cut — is the identification sub-step of **route (b) sub-problem 1**.

**Origin: my round-1 review L251**, which wrote *"B3 (route (a) prove-and-extend versus route (b) retitle)"*, reusing the corpus's route labels for the two B3 options. My own ranked avenue 1 (L234) carried **no** route label. The proposal inherited the collision from my L251. Second gatekeeper self-correction this round.

Why it matters: the orchestrator dispatches on avenue labels, and route (a) is separately and substantially obstructed in the integrated corpus (appH L4287-4288: the Presentation-A carrier supply is obstructed under hypotheses (H1)-(H4), the kinetic-sign datum is recorded as not derivable within the quadratic transfer class on real data, and the continuum limit is supplied only kinematically). Dispatching "proposal 348 = route (a)" would risk scoping the package against the wrong target.

**Required action.** Relabel avenue 1 and Remaining-open-step item 2 as "route (b) sub-problem 1: the identification", reserving "route (a)" for the derivation of `ass:dictionary`.

### NEW-8 — MINOR — "gated on nothing unresolved" overstates

Avenue 1 (`proposal-r2.md` L863) and my own round-1 L234 both say the identification "is gated on nothing unresolved". That is not right. The 325 lifted momenta are defined "with the positive-definite form `h` and its selection taken as inputs and the background profile `b` smooth" for "coordinate matrices within Hilbert--Schmidt distance of a Darboux tuple" (appH L3558-3560), whereas the payload's `𝖯𝗂_a=−i𝖳_a` are defined from the slice graph `Γ_ε` on the slice one-particle space; and ch06 L165-170 records that sec:status-A gives *"a different, selection-based first-order construction of a commuting dressing of the `J_μ` and of its joint spectral projections, not of the algebra"*. The identification is therefore gated on the unresolved question of whether the Darboux-class selection dressing and the slice-graph dressing are the same construction — which is precisely why the payload's own C4 is conditional and C13 marks "on nonconstant backgrounds" conditional. Proposal 348 should open by deciding whether that question is decidable within the stated hypothesis class, not assume it. (Wording correction to a claim; not research I originate.)

### Rulings on the eight adjudication items

1. **(a) Skew vs symmetric — the researcher is RIGHT and my r1 snippet was WRONG.** Re-derived at `gk_r2_core.py` A2/A2b/A3/A3b/A5. The conjugated lift is skew for the bilinear pairing `∫uvρ_ε`; the shift alone is symmetric. Recorded as a gatekeeper self-correction. **(b) Dropping "algebra" from the title — the researcher's choice is CORRECT and better than my snippet.** My round-1 route-(b) snippet titled it "Generators and relations of the Presentation-A slice algebra on nonconstant backgrounds", which names an algebra the body denies constructing — the very defect B3 identifies. `slice algebra` occurs 0 times in `chapters/`, so no established terminology is lost; the first sentence still names and denies constructing the Presentation-A algebra of `def:rhoD`; and the corpus house style for these titles carries no "algebra" (cf. appH L4028-4029). Guard `ban-algebra-title` enforces it.
2. **C16 is CORRECT** and is the researcher's own re-derivation, not an import. I re-derived it independently with **general** functions (`gk_r2_core.py` B3) and it agrees term-for-term with my round-1 R2d datum (B4). The non-import claim is verified (Checks performed).
3. **Counts are exactly right** (49 = 21 + 28, residual 0; braced forms 0). **Ruling: I do not block on this as a collision.** `\mathsf{T}_a` cannot collide literally with `\mathsf T_{ab}{}^c` (three-index torsion), `^{\mathsf T}` (transpose superscript) or `\mathsf t_a` (lowercase). I note honestly that `\mathsf{T}_a` and `\mathsf T_a` render **identically**, so the rename is source-level disambiguation only; reader-level disambiguation rests on index rank, distance (POST L4255 vs L8793-8972) and the payload's own "Four symbols are new here". Sufficient. The decision is not reopened and no disambiguation clause is needed. **But m2 is not fully closed**, because NEW-1 introduces a new collision of the same class inside the payload.
4. **VERIFIED.** `density-sensitive` occurs exactly once, at appH L3904, and the payload continues that existing distinction rather than naming a new one. The researcher's correction of its own false draft claim is right.
5. **G6 closes B1, G7 closes B2, G8 closes m3, G9 closes m4** — each with paired controls that fire. **G10 closes m5's substance but not m5 itself**, because the sentence carrying the pairing also carries NEW-1. On the vacuity hunt beyond what the proposal reports: an AST scan of all `ok()`/`ctrl()` sites finds exactly one syntactic tautology (NEW-2) and one name/scope mismatch (NEW-3); reading all 25 `ctrl(` call sites finds one further unfalsifiable control (NEW-4). No others.
6. **Verified** — `proposal-r2.md` on disk is the post-patch state, the script touches nothing else, and no pre-patch backup exists (Findings above).
7. **No material reading conflict.** Ruling passage by passage:
   - **appH L3560-3562** ("the Presentation-A algebra … is constructed on nonconstant backgrounds at first order"): no logical conflict. The payload's "It does not construct the Presentation-A algebra" has "It" = this paragraph, and L7-8 disambiguates ("the operators below are new objects on the slice one-particle space, and their identification with the first-order lifted momenta and cut recorded above is not established here"). **One wording improvement recommended:** the opening denial is unqualified while the closing denial at L101-102 is qualified ("as an operator algebra on the matrix Hilbert-Schmidt space"); aligning the opening to the closing removes the only residual friction. Wording only — `RESEARCHER-DECISION`.
   - **appH L3630** and **L3697** (the bounded lists): fully aligned. The payload's closer (L97-108) is a superset that explicitly denies constructing the state, denies addressing the identification sub-problem, denies deriving `ass:dictionary`, and leaves Problem A OPEN.
   - **appH L4020-4021** ("the momenta … are not extended beyond first order"): no conflict, **provided** the reader does not read the payload's `𝖯𝗂_a` as those momenta — which the payload expressly forbids at L7-8. This is the one place where NEW-1's symbol collision has real reading consequences: `𝖯𝗂_β` at L47 looks like a bulk-indexed version of the declared slice `𝖯𝗂_a`. Fixing NEW-1 removes the ambiguity.
   - The payload's "exact at every order" for the slice and cut (L20-21, L35) does **not** conflict with L4022-4023 ("the order-ε³ symbol is given only as a formal coefficient whose actual existence is not established"), because the payload's closer states these are formal statements establishing no existence.
8. **Sequencing confirmed, label corrected.** Queuing the identification work as a separate proposal after 347 integrates is right, and it is the correct upstream target: appH L4264-4267's sub-problem 1 requires the algebra to be constructed, and sub-problem 2 (appH L4268-4272) requires the algebra first, so the identification is upstream of both. But 348 must be scoped as **route (b) sub-problem 1**, not route (a) (NEW-7), and must not assume the two dressings coincide (NEW-8). The transfers the proposal names — G2, the homomorphism half of G6, and G9/C16 — are the right ones to carry.

### Finding-by-finding closure of round 1

| r1 finding | Class | Status | Evidence |
|---|---|---|---|
| **B1** isomorphism false | BLOCKING | **CLOSED** | Payload L73-79 narrowed to homomorphism; injectivity condition stated and marked not established; finite-spectral-support failure stated. G1b + G1c (control fires, output L194) + G6 (POS 65536/65536; NEG 262144/65536/196608; both controls fire, output L208, L216). C1 → homomorphism, C1i → **open**. Avenues 1 and 4 restated (L866-869, L875-877). |
| **B2** defect = transport false | BLOCKING | **CLOSED** | Identification deleted. Payload L81-95 states the two facts separately with different objects and different data; covector `−n_k` (free index k) vs scalar `−∫_{∂R}μ v_1·n`. G7 five controls all fire (output L270-275). C14 correctly scoped to the d=2 witness plus the type mismatch, "not a classification over all `d` and all `b`". |
| **B3** title/first-sentence overclaim | BLOCKING | **CLOSED** | Route (b) taken. Title carries no "algebra"; first sentence assembles "rather than supplying a further ingredient" and denies constructing the algebra; caveat on the reduced state and modular Hamiltonian present (L103-104); stale-passages statement corrected. |
| **M1** centre "exact at every order" | MAJOR | **CLOSED** | Payload L20-23, L40-42, L56-63: scoped to a bulk-term identity **against the graph density**; "exact at every order" dropped for the centre; appH L3904 density-dependence carried. G4 (9/1), G5 (2/3), G9 (6/2). *Dependency: the same clause block cannot be integrated until NEW-1 is fixed.* |
| **M2** "noncommutativity never reaches the cut" | MAJOR | **CLOSED** | One-clause rewrite at payload L67-70; C2 statement changed, class unchanged. |
| **m1** four-clause split | MINOR | **CLOSED** | Payload L18-20 matches appH L4266-4267 verbatim. |
| **m2** notation collisions | MINOR | **PARTIALLY CLOSED** | Rename implemented and guarded (4 guards, controls fire); corpus check exactly right. Residual: NEW-1's undeclared `𝖯𝗂_β` is a new collision of the same class. |
| **m3** C9 coverage attribution | MINOR | **CLOSED** | New G8 (18 PASS) covers nonconstant `v_1=θ_0b`, `b=A−∇G`, d=2 and d=3, faces **and** Gauss, `div v_1≠0` asserted (printed `−c0+c1`, `−c0+c1−e1`), Jacobian load-bearing, residual asserted O(ε²) not zero. C9 reclassified; limitation recorded. |
| **m4** G4 truncates the flux | MINOR | **CLOSED** | Recorded as a limitation **and** converted to content by G9: order-consistent through ε², changes `B_3` (control fires, output L318), `B_3` re-derived with the full flux. |
| **m5** pairing not stated | MINOR | **PARTIALLY CLOSED** | Pairing stated and the property stated **correctly** (skew); G10 (5/3) with paired controls firing (output L335, L336, L338); G10d records the reverse conjugation and my round-1 first-pass assertion as incorrect and **not** inherited; no self-adjointness claim. Residual: the sentence carrying the pairing carries NEW-1. |
| **m6** "mis-description" unproven | MINOR | **CLOSED** | Phrase dropped; C4 → **conditional**; payload keeps "is thereby accounted for". |
| **m7** "not a restatement" overstates | MINOR | **CLOSED** | C5 → "a one-line proportionality, **not** a new structural link"; §3 matches. |
| **m8** inclusion mis-described | MINOR | **CLOSED** | Payload L102-103 names the inclusion generated by `K_0` or `[\hat X,\Phi]`, matching appH L4268-4270; round-1 phrase removed. |
| **m9** digest figure stale | MINOR | **CLOSED** | Corrected; I re-verified the pins myself (Checks performed). |
| **m10** ch06/appH tier drift | MINOR, pre-existing | **OPEN — correctly queued for the author** | Not acted on; neither passage edited. Correct handling: it is a pre-existing drift between **merged** prose, and resolving it would change what the corpus records as constructed. See below. |

**Count: 12 CLOSED, 2 PARTIALLY CLOSED (both awaiting the same NEW-1 correction), 1 OPEN and correctly queued.** Round 1 had 15 open findings (3 blocking, 2 major, 10 minor); round 2 leaves 1 blocking + 1 major, neither in the core derivation, and reopens nothing. Hence `PROGRESS: improving`.

**m10, stated precisely for the author.** Three voices: **appH L3560-3562** and **appH L10690** both assert a first-order construction of the Presentation-A algebra on nonconstant backgrounds within the Darboux class (with `h` and its selection as inputs, `b` smooth); **ch06 L162-164** denies it ("The slice, the momenta and the state on such backgrounds, and with them the algebra, are not constructed"), and ch06 L165-170 partially reconciles by recording sec:status-A's content as "a different, selection-based first-order construction … not of the algebra". **appH L4020-4021** is consistent with all three. The payload does **not** worsen the drift: it denies constructing the algebra, states its operators are new and unidentified, and leaves Problem A OPEN, so appH L10690's "is not constructed" remains true after integration. The residual is a reading tension between the new paragraph title and ch06 L162-164. I record it and recommend — without originating the resolution — that whichever tier is adopted, ch06 L162-164 is the passage to update.

## Scope of what is established

**Proved (established identities, re-derived by me independently of the pack):**
- The slice CCR `[z^a,𝖯𝗂_b]=iδ_{ab}`, `[𝖯𝗂_a,𝖯𝗂_b]=0` and `𝖳_a(x^s−Γ_ε)=0` for the graph-tangent lift, exact at every order in ε with no remainder (G2, six `(d,s,N)` cases). **Conditional on the slice-graph hypothesis** — this is a hypothesis class, not a derivation.
- `ρ_ε^{-1/2}(−i∂)ρ_ε^{1/2} = −i∂ − (i/2)∂log ρ_ε`; skew for the bilinear pairing `∫uvρ_ε` with no residual bulk term; the plain lift leaves residual `i(∂ρ)fg`; the reverse conjugation differs by `i∂log ρ`. **DERIVED**, formal-adjoint identities only. **No** self-adjointness or Hermitian-ness claim, correctly.
- `B^μ=−iX_ε^{μβ}∂_β log ρ_ε` with `div X_ε^μ=0`; `B_1=0`; `B_2=−(i/2)θ_0^{μβ}∂_β|∇H_1|²`; and C16's full-flux `B_3`. **DERIVED** as a bulk-term identity against the **graph** density.
- The dressed cut is a PVM, the three relations hold exactly at every order, and `R↦P_ε(R)` is a Boolean-algebra **homomorphism** (pullback of the constant-block PVM along `σ_ε`). **DERIVED.**
- `s_1=v_1=θ_0b` (matches appH L3954); the O(ε) transport for nonconstant `v_1` in d=2 and d=3 by two independent routes. **DERIVED** at O(ε) only.
- The truncation `X_ε→θ_0` is order-consistent through ε² and changes `B_3`. **DERIVED.**

**Bounded negatives (exact hypotheses, and what they do NOT close):**
- **Non-injectivity (C1i).** Holds for any `σ_ε` and any `J^Y` whose spectral measure does not see `σ_ε^{-1}(R) △ σ_ε(R')` for `R≠R'` — in particular for any Jordan tuple with **finite spectral support**. This is a finite-model dichotomy (G6), **not** a statement about the corpus's actual `J^Y`, whose spectral measure is not computed. It does **not** close the cut clause and does **not** rule out any route the manuscript keeps open.
- **Normal-data non-coincidence (C14).** Holds for the d=2 unit-circle witness and by the covector/scalar type mismatch, which is general. It is **not** a classification over all `d` and all `b`. It corrects a specific identification; it is **not** a no-go theorem about a route class.

**Conditional / open:**
- **C4** (the 325 "up to that tilt and the induced density" restriction is accounted for) — **conditional**; the identification with the 325 lifted momenta is not established.
- **C13** ("on nonconstant backgrounds" in the route-(b) sense) — **conditional** on the constant-`θ_0` Darboux class with a slice-graph dressing.
- **C11** (`Q_X` resolvent-series convergence) — **unresolved step**, carried from 346; the state clause remains formal.
- **C12** — existence, convergence, positivity and self-adjointness are **not claimed**, correctly.
- **C10** — scope limitation, not a claim.

**What is NOT established, and must not be read as established:** no construction of the Presentation-A algebra of `def:rhoD`; no operator algebra on the matrix Hilbert-Schmidt space; no multiplication, closure, involution or inclusion; no `ρ_D`, `H_D`, `S_D`; no identification of `𝖳_a`, `𝖯𝗂_a`, `P_ε`, `B^μ` with the 325 objects; no centre beyond first order; no cut/momentum cross-relation; `ass:dictionary` not derived. **Route (b) sub-problem 1 is not advanced to a derivation and remains OPEN.** This package is PROGRAMME-CONDITIONAL in the strongest sense: it supplies no step of the missing step, and says so.

**Route (b) sub-problem 1. Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.**

**Relaxations that could still favour the infrared / full-GR derivation, ranked** (per the 2026-10-15 directive; none is research I originate):

1. **The identification of the slice objects with the 325 first-order lifted momenta and cut, and extension of appH L3560-3562 beyond first order** (route (b) sub-problem 1 — *not* route (a); see NEW-7). Largest available advance; would convert C4 to established. **But it is gated on the open question NEW-8 names** — whether the Darboux-class selection dressing and the slice-graph dressing are the same construction — which ch06 L165-170 currently records as "a different … construction". A proposal that opens by deciding whether that question is decidable is more likely to succeed than one that assumes it.
2. **`Q_X` resolvent-series convergence** (C11, carried from 346). Independent of 1 and 3, can run in parallel, and it is the single thing keeping the state clause formal — so it is the cheapest route to converting a formal clause into a substantive one.
3. **Injectivity of `R↦P_ε(R)` for the corpus's actual `J^Y` and `σ_ε`**, or the precise hypothesis. G6 supplies the exact dichotomy and both witnesses, so the open content is only the spectral measure of `J^Y`, which appH L3573-3576 already constrains. Well-posed, clean answers in both directions.
4. **The cut/momentum cross-relation.** Currently unnamed; G7 bounds what it cannot be.
5. **Centre beyond first order via the `log ρ_ε` lever**, with the density-dependence of appH L3911-3913 settled rather than carried. G9/C16 supplies `B_3` as an input, not the step.
6. **The identification sub-problem** (appH L4268-4272), gated on 1.
7. *(Recorded, not proposed.)* Extending C14 to a classification over all `d` and all `b`, and pushing the G6 injectivity analysis to further finite models. Both sharpen statistics of objects the integrated text records as carrying no data for the target; the type obstruction and the dichotomy are already general. Correctly deprioritized by the proposal under the 2026-11-20 derivation-first directive.

**Formal-caveat discipline: satisfied.** The payload's closer (L97-108) denies existence, convergence, positivity and self-adjointness; denies resolving `Q_X` convergence; denies constructing the algebra as an operator algebra or the algebraic inclusion; denies supplying the reduced state or modular Hamiltonian; denies extending the centre beyond first order; denies addressing the identification sub-problem; and denies deriving `ass:dictionary`. The claim table classes C10-C13 correctly. I found no unconditional assertion in the new text that the ledger or the assumption records treat as conditional.

**Tier audit of existing prose in scope: no new flag.** ch06 L162-164 and appH L3560-3562/L10690 are pre-existing tier drift (m10), queued for the author, not caused by 347. The corpus's own conditional markers (`ass:dictionary` not derived; Problem A OPEN; PROGRAMME CONDITIONAL) are respected everywhere the payload touches them.

**No label change.** The payload's closer restates appH L16-17 verbatim ("leaves Problem~A OPEN, CRITICAL PATH for the matrix-derived label, and its completion PROGRAMME CONDITIONAL"). No status, priority or completion classification is added, removed or changed anywhere in the package. The critical-path set I re-derived from ch17 L713-752 is A, B, C, D1, E, F, G-derived, N with H, I, J optional — matching the proposal's L795-797.

**Emergence.** Spacetime and the metric remain emergent throughout. Nothing in this package makes them fundamental, and no `REJECT` trigger on that ground arises. No `STRUCTURAL` item is raised, and I concur.

**Milestone triggers, assessed independently against `MILESTONE.md`:**
1. *Derives an important remaining step* — **does not fire.** Route (b) sub-problem 1 remains open and the package derives no step of it; the payload assembles data "rather than supplying a further ingredient".
2. *New no-go ruling out a class of routes the manuscript keeps open* — **does not fire.** C1i and C14 are corrections to two specific assertions and a finite-model dichotomy, not no-go theorems over a route class; the manuscript keeps open no route that either closes.
3. *An already merged or accepted claim is wrong* — **does not fire.** I verified directly that `chapters/appH-microscopic-proofs.tex` contains **0** occurrences of every payload probe (`Slice generators and relations`, `homomorphism of Boolean algebras`, `the defect is not the transport`, `carried by a finite set`, `M_\chi`, `Boolean`, `unit surface density`, `slice-generators`), so the round-1 corrected snippet was **never integrated**. The false identity in NEW-1 is in un-integrated payload text and originated in my own un-integrated round-1 review. Nothing merged is wrong ⇒ **no `PRIOR-CLAIM-ERROR`**. The corpus records consumed were re-read and are correct as stated.
4. *Status/priority/completion-classification change* — **does not fire.** None proposed ⇒ **no `LABEL-CHANGE-PROPOSED`**, **no `AUTHOR-DECISION`** from me. m10 is a prose-tier question queued by the proposal, not a label change proposed by this package.
5. *Structural change to the core, or a scope change making a critical-path dependency optional* — **does not fire.**

Category: **routine** — "restatements with sharper scope", plus one verified identity (C15) and two bounded negatives (C1i, C14). Round 1's assessment stands. `MAX_ROUNDS` is 4 and this is round 2; `PROGRESS: improving`, so extension would be permitted if the revisions require a further round.

**`SME-CONSULT`: not raised.** Nothing load-bearing depends on a literature or field-context question. §7 introduces no citation, `bib/` is untouched, and every mathematical ingredient (pullback of a spectral measure, the chart CCR of a graph, the divergence theorem, conjugation of a first-order operator by a positive function) is standard and verifiable by re-derivation, which I performed.

## Recommended disposition

**Revise, then integrate.** Do not integrate `payload_src_347_r2.tex` as submitted.

The mathematics that survives is worth integrating: after the corrections this is a genuine, bounded contribution — an every-order assembly of generators and relations on the slice one-particle space, with identities I re-derived off the pack defaults, two false round-1 claims deleted, three integrated records reproduced from first principles, and a claim table that classifies its own output honestly. The mechanical package is excellent and I am not questioning it: every pin reproduces byte-exact, the pack re-runs to identical stdout twice, the generator's 34 guards and 53 controls fire with 0 dead, the splice arithmetic is right in both directions, and my independent out-of-repo compile certificate reproduces the persisted one in every field (`CERT PASS`, 728 pages, 0 undefined references, 0 boxes above 2 pt, max 0.245 pt).

Two corrections are required before acceptance, both small:

1. **NEW-1 (major).** Replace `payload_src_347_r2.tex` L44-51 with the corrected text below; update the `m5 pairing wording` guard and re-pin PRE/INS/POST. This closes NEW-1 and simultaneously completes m2 and m5.
2. **NEW-2 (blocking).** Delete `verify_347_r2.py` L106-107 and update the pinned invariants to 298 / 274 / 24 and PIN 8/2.

NEW-3 through NEW-8 are minor and proposal-internal except NEW-7, which should be fixed before proposal 348 is dispatched, because the orchestrator routes on avenue labels.

`RESEARCHER-DECISION` is raised for three wording choices that change no status, priority, completion label, Chapter 17 scope, critical-path set or core assumption: (i) drop the undeclared `𝖯𝗂_β` symbol or declare it as a fifth symbol with a non-colliding index; (ii) qualify the payload's opening denial (L5-6) to match the closing denial (L101-102), removing the only residual friction with appH L3560-3562; (iii) relabel avenue 1 and Remaining-open-step item 2 from "route (a)" to "route (b) sub-problem 1". All three favour the infrared derivation: (i) and (ii) protect the integrated text from a misreading that would make the slice momenta look identified with the 325 objects when they are not, and (iii) prevents proposal 348 from being scoped against the separately obstructed route (a). No `AUTHOR-DECISION`, no `LABEL-CHANGE-PROPOSED`, no `BREAKTHROUGH`, no `SME-CONSULT`. m10 remains queued for the author as the proposal has it.

## Corrected snippet

No new physics and no new assumption. Only the algebra of NEW-1 is used. Line numbers refer to `payload_src_347_r2.tex` (= POST appH L4297-4305 for the first block).

**NEW-1 — replace L44-51.** Recommended variant, which drops the undeclared and colliding `𝖯𝗂_β` symbol and keeps the declared four-symbol list at L14-17 intact:

```latex
\(\mathrm{div}\,X_\epsilon^\mu=0\), and the momentum-side object controlled by
the same function is the \(\rho_\epsilon^{1/2}\)-conjugated lift
\(\rho_\epsilon^{-1/2}(-i\partial_\beta)\rho_\epsilon^{1/2}
=-i\partial_\beta-\tfrac{i}{2}\partial_\beta\log\rho_\epsilon\), the plain lift
plus the symmetrisation shift. Its formal adjoint for the bilinear pairing
\(\int u\,v\,\rho_\epsilon\) used above is minus itself, with no residual bulk
term, while the plain lift \(-i\partial_\beta\) alone leaves the residual
\(i\,\partial_\beta\log\rho_\epsilon\). Since
```

Every clause of this replacement is one I verified: the identity is A1/C1; "the plain lift plus the symmetrisation shift" is C1; the skew property with no residual bulk term is A2/A2b; the plain-lift residual is A4/A4b; "alone" distinguishes the two objects and is required, because the shift by itself is symmetric (A3/A3b). The payload's later references remain correct: "the symmetrisation shift" at L17 and "the momentum shift likewise begins at second order" at L58 both denote `−(i/2)∂_β log ρ_ε`, as before.

Alternative variant, if the symbol is preferred (this is the `RESEARCHER-DECISION`): keep `𝖯𝗂_β` but state the identity and add it to the declaration —

```latex
… and the momentum-side object controlled by
the same function is the \(\rho_\epsilon^{1/2}\)-conjugated lift
\(\mathsf{\Pi}_\beta=\rho_\epsilon^{-1/2}(-i\partial_\beta)\rho_\epsilon^{1/2}
=-i\partial_\beta-\tfrac{i}{2}\partial_\beta\log\rho_\epsilon\), the plain lift
plus the symmetrisation shift, whose formal adjoint …
```

with L14 changed from "Four symbols are new here" to "Five symbols are new here" and `𝖯𝗂_β` listed. **This variant needs an extra clarification that the recommended one does not:** the corpus already uses `\Pi_a` for kernel momenta at appH L10253, and `𝖯𝗂_a` (slice index `a`) and `𝖯𝗂_β` (bulk index `β`) would then be two distinct operators under one symbol in one paragraph. I mark that as an added burden, not an added assumption.

**NEW-1, related — payload L101-102 (optional, wording only).** To remove the residual friction with appH L3560-3562 identified in ruling 7, align the opening denial at L5-6 with the closing one, e.g. change L5-6 from "It does not construct the Presentation-A algebra of Definition~\ref{def:rhoD}: the operators below are" to "It does not construct the Presentation-A algebra of Definition~\ref{def:rhoD} as an operator algebra: the operators below are". No new physics; the closing paragraph already says exactly this.

**NEW-2 — delete `verify_347_r2.py` L106-107**, keeping L108-112. Then update `proposal-r2.md` L96-107 (reproduction pack) from `299 / 274 / 25` to `298 / 274 / 24` and the PIN tally from `8/3` to `8/2`; the generator's `token-count pins` guard must be updated in the same step, and PRE/INS/POST re-pinned only if the payload text changes under NEW-1.

**NEW-5 — `proposal-r2.md` L46-49**, replace "196608 colliding pairs, each colliding pair differing entirely off the spectral support" with "196608 regions collide with an earlier one (every image has exactly four preimages, so 393216 unordered colliding pairs, each differing entirely off the spectral support)".

**NEW-6 — `proposal-r2.md` L701-703**, delete "G2 is ~32s and", giving "…and G6's `2^18`-region enumeration (~32s); every other group is under 2s."

**NEW-7 — `proposal-r2.md` L829 and L859**, replace "route (a)" with "route (b) sub-problem 1: the identification".

**NEW-8 — `proposal-r2.md` L863**, replace "Gated on nothing unresolved." with "Gated on the open question of whether the slice-graph dressing reproduces the Darboux-class selection dressing of appH L3557-3562, which ch06 L165-170 records as a different construction; proposal 348 should open by deciding whether that is decidable within the stated hypothesis class."

**NEW-3 / NEW-4 — `verify_347_r2.py` L517-518 and L519-521**, rename `G7d` to match what it tests, and substitute the G7a/G7b witness backgrounds into the L519-521 control before the disjunction.

Relevant absolute paths: `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\347-presentation-a-algebra-assembly\payload_src_347_r2.tex`, `…\verify_347_r2.py`, `…\make_payload_347_r2.py`, `…\proposal-r2.md`, `…\appH-spliced-347-r2.tex`, `…\review-r1.md`, `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex`, `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\ch06-entanglement-equilibrium.tex`, `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\ch17-agenda.tex`, `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\ch03-matrix-action.tex`, `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk347r2\gk_r2_core.py`, `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk347r2\gk_r2_identity.py`, `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk347r2\gk_verify_rerun_u.txt`, `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk347r2\gk_cert_rerun.txt`.
