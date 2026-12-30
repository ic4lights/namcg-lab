I have everything I need. Here is my review.

VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: RESEARCHER-DECISION | PROGRESS: first | OPEN: 0/3

## Verdict

Both top relaxations of review-r2 (325) are genuinely delivered and I re-derived every central identity independently in a different index convention — the selection-free construction holds, the centre warrant is upgraded by real hypothesis verification plus a CCR re-run whose projection case the pack does *not* exercise but which I verified myself, and the Moyal sharpening is correct and already anticipated by the corpus at appH L2516 — but the payload's displayed formal adjoint contains an **undefined symbol `V`** whose divergence term **vanishes identically for the dressed derivative**, one pack control (**B4b**) is **vacuous and cannot fail**, and the proposal's stale-passages enumeration **omits the two manuscript records (ch06 L165-170, appH L9959-9962) that characterise the same construction as selection-based**.

## Source reading

**Digest + targeted reads. No literal full `chapters/` scan was performed; protocol 3(a) is UNDISCHARGED** (scan-due ordinal 233; last literal scan ordinal 222 / gk310). I used the author-directed substitute — targeted full reads of every passage the payload relies on, plus tree-wide contradiction greps — and I state explicitly that I did **not** perform a literal full scan. The chunked-scan-agent decision remains an open carried author question and is not resolved here.

Digest status: `scratch/digest.md` head `228d735c492e711abe18f56550495ee58976efa3`, tree-hash `af113266f16893e2`, chapters-hash `2f41bf2c89ad0d31`, 30 files, **`dirty-chapters: yes`** (expected per the 2026-10-15 author directive). Its file-hash blob carries `"chapters/appH-microscopic-proofs.tex": "efdfe5ba1fb98698"`, matching the sha256 prefix I recomputed from the live bytes. I did not run `make_digest.py` (it writes). Per memory, `DIGEST CURRENT` is no evidence of freshness on this tree, so I re-hashed every pin I relied on directly. No file was unreadable.

**Protocol 3(c): not triggered.** The payload is one additive paragraph (54 source lines / 55 CRLF) spliced before the Missing-step anchor. It changes no definition, no assumption, no existing scope statement and no status passage: appH L3558-3560, L3612 and L3621-3623 all remain true as written (the proposal's own "Must NOT be asserted" (vi) enforces this), and the closer restates Problem A's status unchanged. The transported→derived-within-class upgrade is in the *warrant*, recorded in new text with its own scope sentence — the 325 precedent (one additive paragraph, no 3(c) trigger) applies. I flag for the orchestrator that this upgrade should be recorded in `reports/ledger.md` so it is traceable (Finding m5).

Read in full this package: `proposal-r1.md` (all 816 lines); the whole proposal folder (`verify_326_r1.py` 733 lines, `make_payload_326_r1.py`, `payload_src_326_r1.tex`, all four captures, the spliced artifact); `proposals/325-a-nonconstant-background-algebra-lift/review-r2.md` (in full) and `proposal-r2.md` §Remaining open step; `proposals/324-a-matrix-to-modular-map/review-r1.md` L60-97; `MILESTONE.md` (in full); `chapters/appH-microscopic-proofs.tex` L1-25, L2245-2339, L2503-2524, L2674-2689, L2980-3049, L3552-3666, L9950-9967; `chapters/ch06-entanglement-equilibrium.tex` L158-179; `chapters/ch17-agenda.tex` L700-769; `reports/graph/frontier.yaml` (edge records L5863-5889, L2256, sibling/serial notes); `reports/ledger.md` L9956-9979.

## Claim under review

**Problem A (infrared dictionary).** Problem-ledger appendix, `sec:status-A`, appH L15-17, quoted verbatim from the live bytes:

> `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.`

`Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.` (the ledger qualifier "for the matrix-derived label" is part of the status and is not normalised here).

**Original target.** ch17 `sec:ch17-done` item 1 (L721-723): "Problem~A: Assumption~\ref{ass:dictionary} is derived, or the chains of the other items are re-derived without invoking it. Renaming the same map does not meet this item." Label criterion (L713-718): the label applies "only if all the critical-path problems below are DERIVED", DERIVED meaning "no remaining assumed premise in the claimed chain".

**Critical-path set re-derived from the manuscript on this task** (ch17 L720-752): A, B, C, D1, E, F, G-derived, N. Problems H, I, J remain optional within their stated scopes (L705, L764-765). This matches CLAUDE.md rule 1; **no discrepancy** between the agenda and the problem-ledger appendix on this target.

**The pursued clause.** Route (b) Missing-step sub-problem 1, appH L3647-3648 verbatim: "constructing that algebra on nonconstant backgrounds, with its slice, canonical momenta, state and centre". Standing caveat, appH L3653-3655 verbatim: "Neither sub-problem is part of the statement of Assumption~\ref{ass:dictionary}, and the two do not meet the item by themselves". F/G dependencies, appH L3656-3661 verbatim: the Problem F chain "uses Assumption~\ref{ass:dictionary} to attribute the heat kernel of Chapter~\ref{ch:heat-kernel} to Presentation~A", and the Problem G chain "requires an identification of a Presentation-A cut with \(\partial M\) without Assumption~\ref{ass:dictionary}".

**The two claims.** (1) The five-ingredient 325 construction (appH L3568-3615) is a function of `b = A − ∂G` alone; the `S_h`-selection buys canonicity, not constructibility, and the construction is well defined at every gauge-orbit point of the constant block. (2) The dressed Gauss-law centre is *derived* rather than carried along: the lifted one-particle data satisfy the constant-block centre theorem's (appH L3001-3003) hypotheses at first order, the CCR linear algebra re-runs to give the centre as the momenta in the closure of the projection of the range of `iθ_0^{αβ}∂_ασ^μ∂_β` onto the relabelled cut, the first-order formal adjoint is `−D^G − iε div V`, and the boundary term is the dressed normal electric flux with the corpus caveat preserved. Plus (3) the Moyal remainder starts at `θ_0^3` with universal `θ_0^2` cancellation.

**Insertion anchor — verified.** `ANCHOR = b"\\paragraph{Missing step.}\r\nEither route of the Problem~A item of Section~\\ref{sec:ch17-done}:"` occurs **exactly once** in the live PRE (I counted it independently: `pre.count(ANCHOR) == 1`), at PRE L3636-3637; I read L3636 and confirm it is `\paragraph{Missing step.}`. The one-line stem occurs **9** times, which is why the two-line anchor is required and why G1's control is real. Position confirmed by the generator: payload at POST L3636-3690, anchor PRE L3636 → POST L3691. The payload is **not** yet in the live tree (probe `Orbit covariance and the dressed centre` counts **0** in `chapters/appH-microscopic-proofs.tex`).

## Checks performed

**Reproduction pack, re-run first, in the proposal folder. No repository file was written** (`git status --porcelain` unchanged before and after: only the pre-existing `M chapters/appH-microscopic-proofs.tex`, `M reports/graph/frontier.yaml`, `M reports/ledger.md`; my scripts went to git-ignored `scratch/`).

- `verify_326_r1.py`: rc 0, output **byte-identical** to `output_verify_326_r1.txt` (sha256 `b8e5c6fe1b8d0668…`, 6,485 B), final line `--- summary: 59 checks, 0 failures ---`, 59 PASS lines, 0 FAIL. **One dead control found** (Finding M2, B4b); the other ten controls all fire with non-vacuous values (A/CTRL 9, B3b nonzero, C1b `−3I·th³/2`, C2b 5.00e-03, C4e 0-with-teeth, D1c 3.50, D1e 6.97e-01, D2b nonzero residual).
- `make_payload_326_r1.py`: rc 0, guards **CLEAN**, exactly **22 CTRL-FIRED** (I counted the capture independently), G2 `diff: {}` with the item-144 CR-eating control `YES`, G1 stem 9 / anchor 1 with the non-unique-splice control raising, G3 S1/S2/S3 `YES` with all three perturbation controls `NO`. Both artifacts rewritten **byte-identically**: `appH-spliced-r1.tex` sha256 `a453e02377ed4506…` / 1,819,768 B, `output_payload_r1.txt` sha256 `31372c613a3fa78d…` / 1,812 B.
- **PRE pin verified against the live tree**: `chapters/appH-microscopic-proofs.tex` sha1 `c676abd35f9cfce817b9fcf0df7046170e57ef8e`, 1,816,389 B, 10,915 CRLF — exactly the generator's pin; the generator fails closed on mismatch and did not raise. Independent slice recomputation (`pre[:i] + payload + pre[i:]`) agrees with `splice_before`.
- `scripts/payload_kit.py selftest`: `SELFTEST PASS (23 positive controls fired)`, exit 0.
- **Compile certificate re-run in a fresh out-of-repo directory** (`gk326r1-certA`): **CERT PASS**, rc `[0,0,0,0]`, undefined citations 0 / references 0 / multiply-defined 0 / "There were undefined" 0, bibtex `Warning--` 0, **Overfull \hbox total 1, > 2.0pt 0, max 0.245pt**, 714 pages / 4,958,131 B, probe found **1**, `git diff --check` rc=0 with the trailing-space control rc=2 FIRED, scratch trees removed. Output **byte-identical** to `output_cert_r1.txt` (sha256 `2a899b31022a1bf0…`, 727 B). **Right-margin discipline satisfied**: the payload adds no box above the 2pt threshold and the max (0.245pt) equals the recorded 325 baseline, so the baseline box is unchanged.
- `scripts/citecheck.py`: **not applicable** — the payload contains no `\cite`, no BibTeX entry is added or changed, `bib/` is unmodified. Nothing in the literature was checked because the payload makes no citation claim; no citation is "not independently verified" because none is made.
- `scripts/build_check.py` was **not** run (exclusive integrator step; it restores the tracked PDF). The out-of-repo certificate is the equivalent evidence for the candidate bytes.
- Label/hygiene audit, independent of the kit: `ass:dictionary` defined exactly once, `sec:ch17-done` exactly once, **no duplicate labels** anywhere in `chapters/`; payload_src has no BOM, no non-ASCII, no bare LF, no trailing whitespace, displays balanced 2/2, inlines balanced 21/21, longest line 78, 0 `\label`, 0 `\cite`, one `\ref{ass:dictionary}`.
- **Rule 7 numeric audit**: I machine-checked 41 numbers/hashes quoted in the proposal against the captures and the live files — every one matches (59 checks, 3,379 B / CRLF=55, 1,819,768 B, all four PRE/INS/POST hashes, the five artifact sha256s, anchor 3636→3691, 714 pages, 0.245pt, and every residual/ratio/control value B1b 0.9952, B5 3.76, B6 45/0.804, C2 4.24e-12, C2b 5.00e-03, C3 7.20e-13, D1b 5.66e-16, D1c 3.50, D1d 5.55e-16, D1e 6.97e-01, D2c 2.22e-16 / 9.87e-01, D3 4.04, C4c's coefficient expression). **No invented number found.**

**Independent re-derivations** (my own scripts, `scratch/gk326/`; convention deliberately *different* from the pack — 4D with `θ_0^{03}=τ`, `θ_0^{12}=σ` instead of `θ_0^{12},θ_0^{34}`, and slice coordinate index 0 instead of 1):

| # | what I re-derived | result |
|---|---|---|
| 1 | IFT nondegeneracy: full contraction `θ_0^{ab}∂_a∂_bλ` vs the single row `θ_0^{SL,a}∂_SL∂_aλ` | full contraction **= 0**; single-row correction **= −ετ ∂_0∂_3λ**, generically nonzero. **B1a's single-row-vs-contraction distinction confirmed**; consistent with appH L3572-3573 |
| 2 | `div(θ_0(A−∂G)) = ½θ_0F` with `F = dA` in the standard convention; orbit invariance; the forced factor ½ | residual **0**; orbit-invariant **0**; dropping ½ **fails**. (My first attempt showed a spurious residual — that was *my* index bug, `sp.diff(A[a],y[b])` is `∂_bA_a`; corrected and confirmed. The pack's B3 is also correct: its `F` carries the opposite index order on *both* sides, so the verified equation is equivalent, and it uses the antisymmetry relabelling non-trivially) |
| 3 | Dressed-derivative orbit shift `D^{G+λ}_μ − D^G_μ = −iεθ_0^{ab}θ_0^{μc}(∂_a∂_cλ)∂_b` | residual **0** |
| 4 | **NEW — not in the pack**: `div V^{(μ)}` for the dressed derivative's own coefficient `V^{(μ)}_β = θ_0^{αβ}θ_0^{μν}∂_αb_ν` | **= 0 for all four μ**, by antisymmetry of `θ_0^{αβ}` against the symmetric Hessian `∂_α∂_βb_ν` — the payload's own B2 mechanism. Contrast: `div(θ_0b) ≠ 0` (= ½θ_0F). **This is the basis of Finding M1** |
| 5 | Moyal: oddness under `θ→−θ`; remainder `θ^1`, `θ^2`, `θ^3`; linearity in the dressing; degree-2 exactness; degree-3 control; affine symbol exact at **all** orders; θ³-coefficient independence from the affine part of σ | `C(−θ)+C(θ) = 0`; `θ^1 = 0`, `θ^2 = 0`; `θ^3/e = I(0.03125 sin(0.7x₁)sin(0.5x₂) + 0.1295 cos(0.7x₁)cos(0.5x₂))` — **identical to the pack's C4c in a different symbol convention**; `c₃(2e)−2c₃(e) = 0`; degree-2 residual **0**; degree-3 control `−3I·th³/2`; affine residual **0**; θ³-coefficient unchanged by the affine part **0**. **C4a-e and C1/C1b confirmed**; 5h is a check I added |
| 6 | Formal adjoint `wD^Gψ − adj(w)ψ = ∂₁F₁ + ∂₂F₂`, `adj = −D^G − iε(div V)w` | residual **0**; the omit-`divV` control fires with residual `Iε(∂₁V₁+∂₂V₂)ψw`. **D2/D2b confirmed** |
| 7 | **NEW — the CCR centre with the projection genuinely exercised** (`H = R^9`, `dim V = 5`, `rank D = 3`, range(D) ⊄ V, verified `range(D) ⊄ V` numerically) | centre subspace **= P_V(range D)** exactly (principal angles all 1.000000000), `dim centre = rank D = 3 = rank P_V(range D)`; both controls fire (field outside the commutant 6.63; momentum outside `P_V(range D)` 1.05); the pack's degenerate case (range D ⊂ V) reproduced. **This discharges the gap Finding m1 identifies in D1** |
| 8 | Slice-height law `h_{G+λ} − h_G = ε(θ_0∂λ)_2 + O(ε²)` analytically | confirmed by the graph equation `y₂ = −ε(θ_0b)_2(y₁,h,y₃,y₄)`; the `O(ε²)` remainder carries `∂_2(θ_0b)_2`, explaining the pack's deviation ratio 3.76 ∈ (2,8) |

**Corpus contradiction check (substitute protocol).** Tree-wide greps for `carried along`, `selection taken as|selected tuple`, `electric centre`, `centre of the subalgebra`, `any Darboux tuple`, `orbit-invariant`, `div V|vector field` across all 30 `chapters/*.tex`. Results: `carried along` occurs only at appH L3011 (constant-block automorphism — a different statement) and L3612 (325's warrant); `electric centre` is fenced consistently at L2296, L2501, L2573, L2625, L2681, L2757, L2811, L2881, L2930, L2987, L3628 and ch06 L141; `orbit-invariant` occurs nowhere (new phrase, no conflict); the only `div V` occurrences are appH L2831 (a general vector field on Π for `D_V`) and L3264 (the conformal Killing field of the double cone) — **neither is the payload's `V`**, which is the basis of Finding M1. The two records that *do* conflict in emphasis are ch06 L165-170 and appH L9959-9962 (Finding M3). I also confirmed appH L2290 is the corpus source of the payload's dressed-derivative form, and appH L4392 / ch06 L133 `J_μ = ½(L_{X^μ}+R_{X^μ})` settle the `J^X−J'` vs `ad^X` distinction that Finding m2 turns on.

## Findings

**No blocking finding. Three major findings.** Five minor/trivial observations follow.

### M1 — major. Undefined symbol `V` in the payload's displayed formal adjoint, and the `−iε div V` term vanishes identically for the dressed derivative

**Location.** `payload_src_326_r1.tex` L32-41 (POST ≈ L3667-3676); proposal §2 "First-order adjoint and flux" (L293-305); claim 12; Decisions Taken 4; Special instructions re-check (3).

**Finding.** Two defects in one sentence.

*(a) Undefined symbol.* The payload displays

```
  -\mathrm i\,\theta_0^{\alpha\beta}\,\partial_\alpha\sigma^\mu\,
  \partial_\beta-\mathrm i\epsilon\,\operatorname{div}V,
```

but **never defines `V`** — not in the payload, not in the 325 paragraph it follows (appH L3557-3635, which I read in full), not in the Missing-step paragraph that follows. The corpus's only `div V` occurrences denote different objects: appH L2831 (`\mathcal D_V=V\cdot\partial+\tfrac12\operatorname{div}V` "for a vector field \(V\) of \(\Pi\)") and appH L3264 ("the conformal Killing field \(V\) of the double cone"). In the window appH L3540-3640 the bare symbol `V` occurs 4 times, all unrelated (a potential `V`, an observable `⟨V⟩_G`, "first order in \(V\)"). The integrated text would therefore contain a displayed formula with an unparseable symbol, which the integrator cannot fix without inventing content.

*(b) The term is vacuous in the application.* The only natural reading of `V` — the proposal's own C2 decomposition (L268-270: "the constant-block part `i theta_0^{mu b} d_b` … plus the correction `i eps theta_0^{ab} theta_0^{mu nu} (d_a b_nu)(d_b f)`") — gives `D^G_μ = iθ_0^{μβ}∂_β + iεV^{(μ)}_β∂_β` with `V^{(μ)}_β = θ_0^{αβ}θ_0^{μν}∂_αb_ν`, and then

```
div V^{(μ)} = θ_0^{μν} θ_0^{αβ} ∂_α∂_β b_ν = 0
```

identically, by the antisymmetry of `θ_0^{αβ}` against the symmetric Hessian — **the payload's own B2 mechanism**. I verified this symbolically for all four μ in an independent convention (check 4 above), and confirmed the contrast `div(θ_0b) = ½θ_0F ≠ 0`. The pack's D2/D2b use *generic* `V₁,V₂` (sympy Functions), so D2b's control fires there; for the dressed derivative it cannot fire, because `div V = 0`. Hence the proposal's emphasis that "the density weight `w` is load-bearing … pinned by control D2b" (L296-298) does not transfer to the case the payload attributes it to.

**Reason.** The payload attributes the adjoint to "the integration by parts of **the dressed derivative**", so the symbol must be parseable for that operator and the stated correction must be real. As written the sentence is unparseable and presents a correction that is identically zero in the application. The formula `−D^G − iε div V` is not *false* — it is the correct formal adjoint of the variable-coefficient class, which D2 verifies exactly — so this is a notation/vacuity defect, not a false central step, and the centre derivation (the headline of relaxation 2) does not depend on it.

**Required action.** Define `V` from the dressed derivative's own coefficients and record that its divergence vanishes here. Corrected LaTeX in the "Corrected snippet" section. **No new physics and no new assumption**: the definition is the proposal's own C2 coefficient (L268-270), and the vanishing is an immediate consequence of the payload's own B2 antisymmetry, which I verified. Equally acceptable and smaller: drop the `−iε div V` term and state the adjoint as `−D^G` at this order. The researcher must choose (see FLAGS). **After the revision the whole certificate chain must be re-run** (new INS/POST hashes, guards, controls, and a fresh out-of-repo compile certificate), because the payload bytes change.

### M2 — major. Dead control B4b: the pack reports 59 checks but B4b cannot fail

**Location.** `verify_326_r1.py` L209-220; capture line `B4b/CTRL constant lam: shift of D vanishes PASS -> 0`; proposal "Parameter-coverage note" L577-578 ("every numerical check has either an exact symbolic counterpart or a fired control (B3b, C1b, C2b, C4e, D1c, D1e, D2b, **B4b**)"); claim 17; Result §(1) L46-47.

**Finding.** The control is built as

```python
lamc = sp.Symbol("lc")
dsGl_c = [sp.diff(y[mu] + eps*sum(T[mu,c]*(bG[c] - sp.diff(lamc, y[c])) ...), y[a]) ...]
DG0_c  = ... dsGl_c ...
DGc    = ... y[mu] + eps*sum(T[mu,c]*bG[c]) ...
report("B4b/CTRL ...", sp.simplify(DG0_c - DGc) == 0, ...)
```

`sp.diff(lamc, y[c])` is **identically 0** (`lamc` is a bare Symbol with no `y` dependence), so `dsGl_c` is *the same expression* as the one `DGc` is built from. The check compares an expression with itself: it evaluates to `0` by construction and **can never fail**. It provides no evidence about B4.

**Reason.** The dispatch requires that every numeric control fire, on the principle that a guard which cannot fail is not a check. The proposal counts B4b among the fired controls and the pack's parameter-coverage discipline (memory: verify-pack parameter coverage, item 117 r1) exists precisely to exclude vacuous tests. The effective count is **58**, not 59.

**Required action.** Either rebuild B4b so it can fail — e.g. assert that the *claimed* shift formula `−iεθ_0^{ab}θ_0^{μc}(∂_a∂_cλ)∂_b` evaluates to zero for constant `λ` and to a nonzero value for a `λ` with `∂∂λ ≠ 0`, rather than re-deriving the same expression twice — or withdraw the B4b control claim and restate the summary as 58 effective checks. **No mathematical claim is affected**: I verified B4 independently (check 3, residual 0, different index convention), and the constant-`λ` limit of the claimed formula is zero because `∂_a∂_cλ = 0`.

### M3 — major. The stale-passages enumeration omits the two manuscript records that characterise the same construction as selection-based

**Location.** Proposal "Stale passages elsewhere (notes only; NO replacement proposed)" L501-516; `chapters/ch06-entanglement-equilibrium.tex` L165-170; `chapters/appH-microscopic-proofs.tex` L9959-9962.

**Finding.** The proposal enumerates three stale passages (appH L3621-3623, L3558-3560, L3612). It omits two further records of the *same* construction:

- **ch06 L165-170**: "Section~\ref{sec:status-A} records, under a selection taken as an input and for coordinate matrices within Hilbert--Schmidt distance of a Darboux tuple (…), a different, **selection-based** first-order construction of a commuting dressing of the \(J_\mu\) and of its joint spectral projections, not of the algebra."
- **appH L9959-9962**: "…and Section~\ref{sec:status-A} records, **under a selection taken as an input** and for coordinate matrices within Hilbert--Schmidt distance of a Darboux tuple, a first-order construction of a commuting dressing of the Jordan operators and of its joint projections, not of the algebra)."

The verify script **pins the ch06 passage** (`A/verbatim ch06: b'Section~\ref{sec:status-A} records, under a selection taken as an'  PASS found 1`), so the researcher read it; it is simply not carried into the staleness list. Meanwhile relaxation 1 — the package's first headline — says the selection is not invoked and "buys canonicity … and not constructibility". ch06 L169's unqualified "selection-based" is set up in explicit contrast to the Weyl-functional-calculus cut at ch06 L159, which "needs no selected tuple and no form"; that contrast is exactly what relaxation 1 weakens.

**Reason.** Neither record is *falsified*: appH L3559 still says the selection is "taken as … inputs", and the construction still consumes a Darboux tuple (only the *minimiser property* is not invoked), so "selection-based" and "under a selection taken as an input" remain defensible descriptions of the 325 paragraph. But after integration a reader reconciling ch06 L169 with the new appH paragraph ~6,400 lines later finds an unexplained tension on the package's own headline claim, and the proposal's consistency record — which exists to prevent exactly that — does not name it. This is the same class of gap as the one review-r2 (325) recorded for appH L2296 versus the 325 construction.

**Required action.** Add both passages to the proposal's stale-passages note with an explicit statement that they remain true as records of what 325 took as inputs, together with the precise sense in which relaxation 1 qualifies them (the ingredients do not consume the `S_h`-minimiser property; a Darboux tuple is still required, and appH L2312-2317 / L2332 record that the resulting cut does depend on `h`). Flag ch06 L169's "selection-based" characterisation for the author and for the sibling chain — note that review-r2 (325) L133 already defers the optional ch06 edit to the sibling, so **no ch06 edit is made or requested here**. No payload text change and no manuscript change are required by this finding; the fix is to the proposal's record and to the orchestrator's integration note.

### m1 — minor. D1a's label "closure/projection nontrivial" is misleading; the gap is discharged by my independent check

**Location.** `verify_326_r1.py` L520-522; capture line `D1a rank D = 2 < m = 7 (closure/projection nontrivial)`; proposal L283-288; Decisions Taken 9.

**Finding.** In the D1 model `D : R³ → R⁷ = V`, so `range(D) ⊂ V`: the projection onto `V` is the **identity** and the closure is **trivial** (finite dimension). The label claims both are nontrivial. The proposal's prose is honest about this ("The model exercises the case `range(D)` subspace `V`, where the projection is the identity"), but the check name and the capture line a reader sees are not.

**Reason.** The dressed case genuinely needs the projection: `V` is the relabelled-cut space (functions supported in `σ^{-1}(R)`) while `D^G` involves derivatives, so `range(D^G) ⊄ V` in general. Decisions Taken 9 rejects extending D1 and inherits "the corpus theorem's own generality".

**Required action.** None for the manuscript. **I discharge the gap myself**: my check 7 builds a model with `range(D) ⊄ V` (`H = R^9`, `dim V = 5`, `rank D = 3`, membership tested numerically) and verifies that the centre subspace equals `P_V(range D)` **exactly** (principal angles all 1), `dim centre = rank D = 3`, with both controls firing. So the corpus formula "the closure of the projection of that range onto `V`" (appH L3002) is correct in the projection case, and the dressed statement's inheritance of it is warranted. I also derived the generic CCR computation by hand and confirm it: commutant fields `= V ∩ (range D)^⊥`; central momenta `= V ∩ (V ∩ (range D)^⊥)^⊥ = V ∩ closure(V^⊥ + range D) = closure(P_V(range D))`. **Recommended**: rename the D1a label to "rank D < dim V (commutant nontrivial)" in a future round; not required now.

### m2 — minor. The proposal attributes the Moyal refinement to appH L3621's remainder, which is a different object

**Location.** Proposal "Stale passages elsewhere" L503-509; claim 16; payload L44-48.

**Finding.** The note says the new paragraph "refines … the order structure of the remainder (starts at `theta_0^3`)" of appH L3621-3623. But appH L3621's "the Moyal remainder of second order in derivatives" is, per appH L3566-3567 and the exact formula at appH L2285,

```
J^X_\mu-J'_\mu=-\tfrac18\,\theta_0^{\alpha\beta}\theta_0^{\gamma\delta}\,(\partial_\alpha\partial_\gamma\sigma^\mu)\,\partial_\beta\partial_\delta
```

which is the **Jordan** (symmetrised, `J_μ = ½(L+R)`, appH L4392 / ch06 L133) difference: **even in θ, of order `θ_0²`, and it does not start at `θ_0³`**. The payload's sentence is about the **commutator** `ad^X_μ = σ^μ⋆f − f⋆σ^μ`, which is odd in θ, equals `iθ_0^{αβ}∂_ασ^μ∂_βf` exactly for degree ≤ 2 (appH L2290), and whose remainder is "the sum of the odd terms of order at least three of the Moyal expansion of `i ad_χ`" (appH L2516, verbatim). The corpus already distinguishes the two objects and already records the 326 result at L2516.

**Reason.** The payload's qualifier "**of the dressed commutator**" is therefore load-bearing: without it the sentence would contradict appH L2285/L3567. My checks 5a-5h confirm the commutator statement independently (oddness `C(−θ)+C(θ)=0`; `θ^1=θ^2=0`; `θ^3` linear in the dressing and independent of the affine part of σ; degree-2 exactness; affine exactness at all orders).

**Required action.** No payload change — the qualifier is present and the statement is true. Correct the proposal's note so it does not attribute the refinement to appH L3621's remainder; state instead that it refines the warrant of 325 ingredient (v) (the commutator/`ad^X` side) and is consistent with, and a re-derivation of, the corpus record at appH L2516. **The qualifier must not be dropped in any later revision.**

### m3 — minor. "a function of the first-order profile `b = A − ∂G` alone" is loose

**Location.** Payload L2-3; proposal Result §(1) L19-24; claim 1.

**Finding.** The five ingredients also consume the Darboux tuple `Y` (`J^Y_μ`, and the symbols `σ^μ` of `X^μ` in *Y's* Weyl calculus, appH L3563-3564), the region `R`, `θ_0` and `ε`. "Alone" overstates the dependency list.

**Reason.** The load-bearing content — that no *selection/minimiser* input is consumed — is stated precisely in the payload's next clause and I confirm it by my own reading of all five ingredients (appH L3568-3615): (i) uses `J^Y`, `σ^2`, `b` and the **commuting**-tuple property ("the one commuting tuple `J^Y`", L3573-3576); (ii) uses `1_{σ^{-1}(R)}(J^Y)` and `(θ_0b·n)`; (iii) uses the Weyl isometry of `Y` and `b`; (iv) uses the Gaussian kernel about `X`; (v) uses the dressed derivative and the relabelled cut. **None invokes the `S_h`-minimiser property.** The E1-E5 audit in the pack is only string-presence checking, so the proposal is right to ask for this re-check; the re-check passes.

**Required action.** None required. Optional: "a function of the first-order profile `b` and the Darboux data, with no selection input".

### m4 — minor. "any Darboux tuple on the gauge orbit" must be read as well-definedness, not output-independence

**Location.** Payload L4-5; proposal claim 18 and Result §(1) L23-24; appH L2312-2317, L2332.

**Finding.** appH L2312-2317 records that for general `A` the cuts of `Y_h` and `Y_{h'}` differ by more than a relabelling unless `(P_K−P_{K'})A = 0`, and L2332 records that "`h`, up to a positive factor, is a datum of the Darboux-tuple cut and of its region algebras, not a choice that leaves them unchanged". So the orbit representative **does** affect the output cut. The payload's permissive "may be any Darboux tuple" does not claim otherwise, and the proposal's claim 18 correctly classifies it as "well-definedness at every orbit point of the class".

**Reason.** A reader could take "may be any" as independence. The payload's own density sentence is consistent with L2332 (the first-order Jacobian depends on `F` alone, hence is orbit-invariant, while the cut is not), so there is no contradiction — only an ambiguity.

**Required action.** None required. A one-clause qualifier ("the construction is well defined at every orbit point; the resulting cut depends on the representative") would remove it. This is a wording choice for the researcher (see FLAGS).

### m5 — minor. appH L3612 "carried along" versus the payload's "need not be carried along": compatible, but record the upgrade

**Location.** Payload L24-25; appH L3612; appH L3011; review-r2 (325) Finding 2 and its Required action.

**Finding / judgment requested (Special instructions re-check 6).** My judgment: **compatible, not contradictory.** "Need not be" is modal; 326's own flux sentence keeps "as at the constant block, formally and modulo the generators that vanish on the boundary"; appH L3612 remains a true record of what 325's warrant was; and appH L3011 is a different statement (the constant-block automorphism moving the centre, "carried along, not fixed"). I concur with Decisions Taken 11: refinement, not correction.

**Reason.** review-r2 (325) Finding 2 required that the "Transported, not derived" classification "stay visible … so the transported status is not laundered into an established one downstream". The proposal keeps it visible: claim 11 is "conditional, DERIVED-within-class", with the note "the formula is not new, the warrant is", and Special instructions (ii) forbids asserting the formula is new. That is not laundering.

**Required action.** None to the payload. **Orchestrator**: record in `reports/ledger.md` that ingredient (v)'s warrant moves from *transported* (325, claim 10) to *derived-within-class, conditional* (326, claim 11), with the class limits, so the upgrade is traceable and the 325 classification is not silently overwritten.

### m6 — trivial. Two identical closers ~55 lines apart

The 325 closer (POST L3633-3634) and the payload closer (POST L3689-3690) are the same sentence. This follows the CLAUDE.md one-scoped-status-sentence-per-contiguous-block convention and the 325 precedent, and they are not on consecutive paragraphs. Noted only; no action.

### m7 — trivial. Closedness hypothesis (a) needs a uniformity input the payload does not restate

The payload/proposal argue closedness of the lifted test space from "the induced density `1 + O(ε)`, bounded above and below by continuity and positivity at ε = 0". That needs a uniformity input (bounded `R` / compact support); the corpus supplies bounded `R` at appH L3014 ("For a bounded open `R`") but the payload does not restate it. A cleaner route exists (the relabelled cut is the range of a spectral projection of the commuting tuple `J^Y`, hence closed), which I do not require the researcher to adopt. Noted for the record.

### Compliance with the proposal's own "Must NOT be asserted" list — all seven honoured

Checked against the payload text: (i) no closure of sub-problem 1 or Problem A — the payload says "they do not derive Assumption~\ref{ass:dictionary} or close anything in Problem~A. Problem~A remains OPEN; its completion remains PROGRAMME CONDITIONAL."; (ii) the centre **formula** is not claimed new — it is presented as the output of re-running the constant-block theorem, matching appH L3002 and L3607-3610 verbatim in structure (Decisions Taken 9's amendment landed); (iii) the flux identification is kept formal with the caveat verbatim ("formally and modulo the generators that vanish on the boundary", guard G3/S2 enforces it); (iv) the state is not constructed; (v) no label change anywhere; (vi) appH L3621 and L3558-3560 are not asserted false; (vii) no claim that the remainder vanishes at `θ^3` for every dressed symbol. **Serial confluence honoured**: the cut half (item 196 / proposal 282) is not re-attempted, the bare connection-sector electric centre is not constructed (fence appH L3612-3615 respected, and the payload states the confluence distinction explicitly), and the two edges are not merged — consistent with the frontier record `conflates_with` at frontier.yaml L5881 ("both are chain 4, serial, and are nev[er merged]"). **Standing caveat honoured**: the payload does not claim either sub-problem meets the item. **No status, priority or completion label is changed or proposed** anywhere in the payload or the proposal.

## Scope of what is established

**Proved / established (exact identities, verified by me independently of the pack).**
- `div(θ_0∂λ) = 0` (antisymmetry against the Hessian); `div(θ_0(A−∂G)) = ½θ_0F`, `F = dA`, with the factor ½ forced; hence the first-order Jacobian density of the relabelling is **orbit-invariant and determined by the background curvature alone**. This is the one genuinely new exact identity in the package and it is correct.
- The IFT nondegeneracy correction under the orbit is a **single row** of `θ_0` against the Hessian, `−εθ_0^{SL,a}∂_SL∂_aλ`, generically nonzero, while the **full contraction vanishes**. The slice moves; the nondegeneracy is an open condition preserved for ε small. The researcher's self-correction (Decisions Taken 2) is honest and the corrected claim is the one in the payload.
- The dressed-derivative orbit shift `= −iεθ_0^{ab}θ_0^{μc}(∂_a∂_cλ)∂_b`, a genuine second-order operator.
- The Moyal commutator is **odd in θ universally**; the remainder beyond the Poisson part has no `θ^1` or `θ^2` term and begins at `θ^3`, linear in the dressing and independent of the affine part of the symbol; degree ≤ 2 symbols are exact at all orders; affine symbols are exact. **This re-derives, and is consistent with, the corpus record at appH L2516.**
- The formal adjoint identity `wD^Gψ − adj(w)ψ = ∂₁F₁ + ∂₂F₂` with `adj = −D^G − iε(div V)w`, the density weight load-bearing for a **generic** variable-coefficient `V`.
- The selection audit: **none of the five ingredients (appH L3568-3615) invokes the `S_h`-minimiser property**; well-definedness uses the Darboux/commuting-tuple property. The selection buys canonicity (appH L2278, L2266, L2300), not constructibility.
- **NEW (mine, discharging the pack's D1 gap):** with `range(D) ⊄ V`, the CCR centre equals `closure(P_V(range D))` exactly, `dim centre = rank D`, both controls firing. The corpus formula at appH L3002 is correct in the projection case, which is the case the dressed statement needs.

**Conditional (holds only under the stated hypotheses; class = coordinate matrices within Hilbert–Schmidt distance of a Darboux tuple, `b` smooth, first order in the background gradient, ε small, Euclidean signature).**
- Well-definedness of all five ingredients at every gauge-orbit point of the constant block (regime-limited: the orbit must stay in the Darboux/HS neighbourhood and the smooth-`b` regime).
- The lifted one-particle data satisfy the constant-block centre theorem's hypotheses at first order: closedness via the induced-density bound (needs the bounded-`R` uniformity input, m7); Weyl-isometry transport is a **corpus record** (appH L3589-3591), not re-derived; the first-order operator structure is exact from the symbol definition.
- The centre formula on the dressed tuple: **DERIVED-within-class, conditional** — hypotheses verified + the corpus theorem applied + CCR re-run. The **formula is not new**; the warrant is. This upgrades 325 claim 10 from "Transported, not derived" to "derived-within-class, conditional", and the upgrade is honest provided the class limits travel with it (m5).
- The boundary term as the dressed normal electric flux: **conditional/formal**, with the corpus caveat "formally, modulo the generators that vanish on the boundary" preserved verbatim.
- **Not established for the dressed derivative as stated:** the payload's `−iε div V` adjoint term (M1 — `V` undefined; the term vanishes identically for the dressed `V`).

**Open / unresolved (nothing closed).**
- The identification of the lifted quasi-free state with the state prepared by the background dynamics (appH L3598-3604, "not constructed here").
- Orders beyond the first in the background gradient; ledger items 213 (tangency/Hurwitz–Trotter) and 215 (third-term order) remain unaddressed.
- The corpus's square-integrable `A` class (appH L2266); general non-Darboux backgrounds; the Lorentzian form; the `R_b` cover lift.
- Missing-step sub-problem 2 (the error-controlled matrix-to-modular identification), gated on sub-problem 1 per review-r1 (324) L75: "Upstream of **both** branches for the general target: without it there is no inclusion to identify. Heaviest construction, but the true gating step under the derivation-first directive."
- The bare connection-sector electric centre and any gauge-invariant subalgebra on the noncommuting background (fenced appH L3612-3615; owned by the sibling edge).

**DERIVED or PROGRAMME-CONDITIONAL: PROGRAMME-CONDITIONAL.** This is a bounded positive construction inside the 325 class. It removes one input and upgrades one warrant; it does not derive sub-problem 1's original target (appH L3647-3648: "with its slice, canonical momenta, state and centre" — the state is still not constructed), still less Problem A. Per CLAUDE.md rule 3 no conditional result closes a problem. Problem A remains, verbatim from appH L15-17: **`Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.`** No label change is proposed, made, or warranted. Spacetime and the metric remain emergent throughout; the payload is continuum algebra on the Darboux class inside the existing programme.

**No-go content:** none. Both relaxations are positive.

**Relaxations that could still favour the infrared / full-GR derivation**, ranked as I judge them (named from the current sources — review-r2 (325) L110-118, proposal-r2 (325) §Remaining open step, review-r1 (324) L74-79 — not originated here):
1. **The state identification** (the named missing sub-step; appH L3598-3604). Ranked first by this package and I concur: it is the only remaining ingredient of sub-problem 1's target clause that is *named as not constructed*, it consumes this package's machinery directly (graph-restriction one-particle space, induced density, the 325 split at appH L3600-3602), and without it sub-problem 1 cannot feed the modular/entropy chains.
2. **Second order in the background gradient / ledger items 213 and 215.** This package fixes the exact starting point (the remainder begins at `θ_0³`, checks C4a-e), so the next order is now bounded rather than open-ended.
3. **The square-integrable `A` class** (appH L2266, L2649) in place of "smooth". Would align the construction with the corpus hypotheses and remove the boundedness presupposition; the derivative/uniformity clause (m7, and review-r2 (325) Finding 1) would then also need a uniformity statement. Ranks below 1-2 because it widens a hypothesis class rather than deriving a named missing sub-step (derivation-first directive, 2026-11-20).
4. **Sub-problem 2** (downstream, gated on 1). Its remaining routes (beyond-Gaussian, H5 — STRUCTURAL and author-gated) consume whatever sub-problem 1 produces. What transfers, as the proposal records: the selection-free construction widens the tuples for which the algebra exists without a canonicity input; the derived centre gives the Gauss-law centre on that algebra; the orbit-covariance laws and `div(θ_0b) = ½θ_0F` are the covariance structure any error-controlled identification must respect.
5. **The hypothesis-class weakend points visible inside this package** (which a within-core route could relax, named without originating the research): the *smoothness* of `b` (relaxation 3 above); the *uniformity* behind the induced-density bound (m7); the *first-order* truncation in the background gradient; and the *Darboux/HS* restriction on the tuple itself (the corpus already has one selection-free route, the Weyl functional calculus of appH L2679-2680, which needs "no selected tuple and no form" but carries a dependence on `ω` and does not construct the slice, momenta, state or algebra).

**Bottom of the record** (not to be re-attempted while 1-4 are open): the item-217 constant-block diamond class (bounded negative, forbidden as a re-attempt, ledger operational consequence D4); the bare noncommuting electric centre without dressing (fenced appH L3612-3615; sibling edge).

**Milestone assessment (fresh, against MILESTONE.md triggers 1-5; I did not inherit the researcher's "none").** **No trigger fires.** (1) No important remaining step for a Chapter 17 critical-path problem is derived: sub-problem 1's target clause is not completed (the state is not constructed; the class stays bounded), so no step of A is derived. (2) No new no-go. (3) No merged or accepted claim is wrong: appH L3011, L3559, L3566-3567, L3612, L3621-3623 and L2285/L2290/L2516 all remain true; the three self-corrections (Decisions Taken 2-4) were to the researcher's own pre-proposal working claims and never reached merged text — the corrections are honestly recorded and the payload carries the corrected versions (I verified each: the payload says the slice *moves* and the nondegeneracy "changes by O(ε)", not that it is invariant; it says the remainder begins at `θ_0³`; the adjoint carries the density weight in D2). **No `PRIOR-CLAIM-ERROR`.** (4) No status, priority or completion-classification change is proposed. (5) No structural change; no critical-path dependency is made optional; spacetime stays emergent. **No `BREAKTHROUGH`**: under the 2026-10-14 directive a bounded positive derivation inside an existing class, which removes an input and upgrades a warrant without deriving the missing step, is not a noteworthy verified advance; the centre formula is the corpus theorem's, and the selection removal buys well-definedness at every orbit point rather than a new capability. Consistent with the 325 precedent ("not a milestone, not a label change, not a breakthrough"). The package is nonetheless **real progress on a rank-1 edge** and is not "routine" in the MILESTONE.md sense. **No `SME-CONSULT`**: no literature question arises; the payload cites nothing external and every mathematical input is corpus-internal or standard Moyal algebra.

## Recommended disposition

**Revise, then integrate.** The core results are sound and independently verified; three specified corrections are necessary before acceptance (M1 payload text, M2 control or count, M3 record). Do **not** integrate the certified bytes as they stand: the payload's adjoint display carries an undefined symbol.

Steps for the researcher (round 2):
1. **M1** — apply the corrected snippet (or the smaller alternative of dropping the `div V` term). Choose which; both are acceptable and neither adds physics.
2. **M2** — rebuild B4b so it can fail, or withdraw the B4b control claim and restate the summary count (58 effective checks). Do not leave a vacuous control counted as fired.
3. **M3** — add ch06 L165-170 and appH L9959-9962 to the stale-passages note with an explicit truth statement and the precise sense in which relaxation 1 qualifies them; flag ch06 L169's "selection-based" for the author and the sibling chain. **No ch06 edit** (deferred to the sibling per review-r2 (325) L133).
4. Optional (m2, m3, m4): correct the Moyal attribution in the stale-passages note; tighten "alone"; add the well-definedness qualifier to "any Darboux tuple". None conditions the next verdict.
5. **Re-run the full certificate chain after any payload byte change**: generator (guards, 22 controls, G1/G2/G3, PRE pin — it fails closed), then a **fresh** out-of-repo compile certificate, and report the new INS/POST hashes. The current certificate certifies bytes that M1 will change.

Steps for the integrator (who runs alone and owns the build), after round 2 is accepted:
1. Re-verify the anchor against the **current working tree** at integration time, not `HEAD`; the generator fails closed on a PRE mismatch, so re-running it is itself the guard. The PRE will have moved if any other chain integrates first.
2. Confirm guards CLEAN, 22 `CTRL-FIRED`, G1 stem 9 / anchor 1, G3 all `YES` with perturbation controls `NO`, and that the artifacts match the new hashes.
3. Run `python scripts/build_check.py` (exclusive step) and confirm no Overfull `\hbox` above 2pt against the recorded baseline (current: total 1, above 2pt 0, max 0.245pt).
4. Keep CRLF, UTF-8 without BOM. Do not reflow: guard G3 enforces verbatim containment of the three load-bearing snippets, and per m2 the qualifier "of the dressed commutator" must survive any edit.
5. Record in `reports/ledger.md` the ingredient-(v) warrant upgrade (transported → derived-within-class, conditional) per m5, and the protocol-3(a) UNDISCHARGED status carried through this ordinal.
6. Per the 2026-10-15 author directive, uncommitted `chapters/` changes are expected; review against the working tree, not `HEAD`.

**My `ACCEPT WITH REQUIRED REVISIONS` is a review verdict, not merge approval. Only the author merges.**

## Corrected snippet

For **Finding M1** only. No new physics and no new assumption: `V_β = θ_0^{αβ}θ_0^{μν}∂_αb_ν` is the ε-correction coefficient of the proposal's own C2 decomposition (proposal L268-270), and `div V = 0` follows from the payload's own B2 antisymmetry mechanism, which I verified symbolically for all four μ (check 4). Replace payload lines 32-41 (from `onto the relabelling cut.` through `the generators that vanish on the boundary.`) with:

```latex
onto the relabelling cut. The integration by parts of the dressed
derivative against the flat density produces, at first order, the
formal adjoint
\[
  -\mathrm i\,\theta_0^{\alpha\beta}\,\partial_\alpha\sigma^\mu\,
  \partial_\beta-\mathrm i\epsilon\,\operatorname{div}V,
\qquad
  V_\beta=\theta_0^{\alpha\beta}\theta_0^{\mu\nu}\partial_\alpha b_\nu ,
\]
whose second term vanishes here, since
\(\operatorname{div}V=\theta_0^{\mu\nu}\theta_0^{\alpha\beta}
\partial_\alpha\partial_\beta b_\nu=0\) by the antisymmetry of
\(\theta_0\) against the Hessian of \(b\); the boundary term is then
the dressed normal electric flux, the identification holding, as at
the constant block, formally and modulo the generators that vanish on
the boundary.
```

Longest line 70 characters (within the payload's current 78); displays and inlines stay balanced; no new `\label`, `\cite` or `\ref`. **Smaller acceptable alternative** (a strictly weaker claim, equally defensible): delete `-\mathrm i\epsilon\,\operatorname{div}V` from the display and replace the following clause with "the formal adjoint at this order is `-\mathrm i\,\theta_0^{\alpha\beta}\,\partial_\alpha\sigma^\mu\,\partial_\beta`, the divergence term of the variable-coefficient form vanishing by the antisymmetry of `\theta_0`". Guard G3/S2 ("formally and modulo the generators that vanish on the boundary") must be preserved verbatim in either version, and the closer sentence must be unchanged.

No corrected snippet is required for M2 or M3: M2 is a script/count correction and M3 is a proposal-record addition, neither of which touches the manuscript.

Files relevant to this review (all absolute):
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\326-a-darboux-lift-relaxation\proposal-r1.md` (sha256 `856742739d54b46e…`, 53,824 B — confirmed)
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\326-a-darboux-lift-relaxation\verify_326_r1.py` (`12cfad94c00f9ba9…`, 34,563 B; re-run green, output byte-identical to the capture; dead control at L209-220)
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\326-a-darboux-lift-relaxation\make_payload_326_r1.py` (`d2f51103555d1b6a…`; re-run byte-identical)
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\326-a-darboux-lift-relaxation\payload_src_326_r1.tex` (`5b06c2e495f11682…`, 3,323 B LF; the `div V` display at L35-38)
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\326-a-darboux-lift-relaxation\appH-spliced-r1.tex` (`a453e02377ed4506…`, 1,819,768 B; = PRE + INS exactly)
- `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\appH-microscopic-proofs.tex` (L15-17, L2245-2339, L2285, L2290, L2503-2524, L2674-2689, L2831, L3001-3003, L3011, L3264, L3557-3635, L3636-3661, L4392, L9959-9962)
- `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\ch06-entanglement-equilibrium.tex` (L133, L158-173)
- `C:\Users\redgi\Projects\namcg-lab@gpu\chapters\ch17-agenda.tex` (L705, L713-718, L720-752, L764-765)
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\325-a-nonconstant-background-algebra-lift\review-r2.md` (L100-101, L110-118, L133) and `proposal-r2.md` (§Remaining open step)
- `C:\Users\redgi\Projects\namcg-lab@gpu\proposals\324-a-matrix-to-modular-map\review-r1.md` (L74-79)
- `C:\Users\redgi\Projects\namcg-lab@gpu\MILESTONE.md` (triggers 1-5, routine list)
- `C:\Users\redgi\Projects\namcg-lab@gpu\reports\graph\frontier.yaml` (L5863-5889 edge + `conflates_with` L5881; L2256 sibling)
- `C:\Users\redgi\Projects\namcg-lab@gpu\reports\ledger.md` (L9956-9979)
- My independent check scripts (git-ignored, re-runnable): `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk326\gk_independent_326.py`, `gk2_326.py`, `gk3_326.py`, `gk4_326.py`, `gk5_326.py`, `gk6_part7.py`, `gk7_part7.py`, `gk8_part7.py`