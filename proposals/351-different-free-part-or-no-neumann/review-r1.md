> **SUPERSEDED IN PART - ORCHESTRATOR RECORD CORRECTION, 2027-01-01.**
> Read the body below with this banner. The body is UNALTERED as a historical
> record; nothing in it has been rewritten or removed.
>
> Finding M4 is correct that the corpus reason at appH L4466-4468 and L4641-4644
> does not hold, and the defect is real. THREE THINGS IN IT ARE WRONG:
>
> 1. Its identification of the reason AS the Weyl reason. The formula M4 quotes
>    is the ONE-SIDED rule, which is not a standard quantization. Under the
>    genuine Weyl product a y-independent left factor leaves the
>    -(partial_k a)(partial_y b) half, measured to be exactly half the
>    Kohn-Nirenberg correction at three k sets.
>
> 2. Its L122 verification, which is false. The evidence it cites checks a rule
>    whose own docstring at verify_351_r1.py L176 - "derivatives fall on f and
>    the k derivatives on g, as the Moyal" - mislabels that one-sided rule as
>    the Moyal bidifferential operator, while the next line of the same
>    docstring, L177 - "`moyal` above differentiates BOTH" - shows the pack knew
>    about the y-space versus phase-space distinction.
>
> 3. Its corrected snippet at L233, which attaches a Kohn-Nirenberg-defined
>    symbol to the Weyl composition rule. IT MUST NOT BE INTEGRATED.
>
> M4 headline stands; its identification of the reason, its verification and its
> snippet do not.
>
> Established by proposals/352-composition-convention-clause/review-r2.md
> (44429 B, sha1 1ef1363097a97becfca56e87e4870956aa91b398), MAJOR-3, which
> records that the orchestrator must issue this correction separately because the
> 351 review is a separate gatekeeper output and its snippet is a live
> integration hazard. The run ledger carries the same correction.
>
> The replacement correction is proposal 352, which derives the composition
> symbol RULE-FREE by direct operator composition and names no quantization
> convention, and which was accepted at round 2.
All verification is complete. No background work is left running.

VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: PRIOR-CLAIM-ERROR, RESEARCHER-DECISION | PROGRESS: first | OPEN: 0/4

## Verdict

The mathematics is sound and I re-derived its load-bearing steps independently, but four claims are mis-described or unverified by the pack's own predicates — one headline subsumption sentence, one check whose predicate does not test its conclusion, one control whose table row overstates its coverage, and one convention mismatch in previously merged manuscript text.

## Source reading

**Digest + targeted reads.** No full scan. Protocol 3(c) is not triggered: the proposal changes no definition, assumption, scope statement or status passage, and proposes no integration (L455). 3(d) is not triggered: digest current, `dirty-chapters: no`. The problem-ledger appendix's 3(a) boundary is ordinal 248 (`reports/ledger.md` normalized L11379), and 351 creates no integration, so no boundary is reached this round.

Read in full or in targeted ranges: `proposals/351-different-free-part-or-no-neumann/proposal-r1.md` (763 lines, all), `verify_351_r1.py` (structure, groups A–D, all controls, S1–S5), `output_verify_351_r1.txt`; `chapters/appH-microscopic-proofs.tex` L14–19, L4455–4499, L4568–4579, L4638–4651; `chapters/ch17-agenda.tex` L388 and L412; `reports/ledger.md` tail; `proposals/350-*/proposal-r1.md` and `review-r1.md` (targeted); `scripts/verify_pairs.py`. All files readable; nothing unreadable.

**Line-number convention, resolved.** `reports/ledger.md` is 1,829,515 B, sha1 `8209954e4d…`, LF-only but carrying **4 legacy lone CRs** at byte offsets 239278, 487516, 684912, 732712. Raw LF split gives 11377 lines; `scripts/verify_pairs.py:read_lines` normalizes CR→LF and gives **11382**. The proposal's citations use the normalized convention and are **correct**: normalized L11377 is the "Post-350 avenues as ranked by the gatekeeper…" line and contains the quoted text verbatim; normalized L11379 is the 3(a) full-scan line; normalized L11381 is the last `Counters: accepted=17 … ordinal 247` line. An earlier apparent off-by-4 was my own artifact of not normalizing the legacy CRs.

## Claim under review

Six statements (R1–R7 with R5b), each scoped, testing 349 avenue 3 — "a different free part or no Neumann series" — promoted to head dispatch. **No manuscript payload is proposed** (L455); the folder holds only `proposal-r1.md`, `verify_351_r1.py`, `output_verify_351_r1.txt`.

Original target, Problem A, the infrared dictionary. **Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.** Three sources re-read and agreeing, no discrepancy:

- `chapters/appH-microscopic-proofs.tex` L16-17 — "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. / Completion: PROGRAMME CONDITIONAL."
- `chapters/ch17-agenda.tex` L388 — "\emph{OPEN; CRITICAL PATH for the matrix-derived label.} A"
- `chapters/appH-microscopic-proofs.tex` L4575-4576 — "leaves Problem~A OPEN, CRITICAL PATH for the matrix-derived label, and its / completion PROGRAMME CONDITIONAL."

I verified all three verbatim myself. The named future anchor (appH L4571-4574) also exists verbatim. Note `ch17-agenda.tex` L412 carries the same emphatic phrase; the proposal's citation of L388 is correct.

## Checks performed

**Reproduction pack — run first, matches.**
`timeout 300 python -I scripts/run_capped.py --timeout 280 -- python -I -u proposals/351-different-free-part-or-no-neumann/verify_351_r1.py` → `rc=0`, `checks: 37 failures: 0`, elapsed 61.3 s, `VERIFY_351_R1 PASS`, `run_capped: rc=0 wall=62.3 s`. Matches the recorded output exactly (37/0; 28 PASS + 9 CTRL-OK).

**Citations.** `python -I scripts/verify_pairs.py proposals/351-…/proposal-r1.md` → `TOTAL: OK 30`, `RESULT: CLEAN`. Zero NOTFOUND/NOFILE/RANGE, so every cited file exists and every quote was found at its cited lines. I re-checked by hand the three status quotes, the future anchor, and the ledger pair.

**Shared tooling.** `python -I scripts/payload_kit.py selftest` → `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`, RC=0. **`payload_kit cert` is not applicable**: there is no payload, no generator and no spliced file, and the proposal proposes no manuscript payload. No BibTeX changes, so `citecheck.py` is not applicable.

**Independent re-derivations (all mine, not the researcher's characterizations).**

- **R2 threshold, re-derived from scratch.** `|(1−t)/t| < 1` ⟺ `|1−t| < |t|`. For `t > 0`: if `t ≥ 1` it reduces to `−1 < 0` (true); if `0 < t < 1` it gives `t > 1/2`. For `t < 0`: `1−t < −t` gives `1 < 0` (false). So the condition holds **exactly** for `t > 1/2`. The pack's 8-point sign test agrees. The limit itself: along the ray `k^TM_2k` is quadratic in `y_0`, `k^TM_1k` affine, `k^TK_wk` constant, so the ratio tends to `|(1−t)ε²c₂| / |tε²c₂| = |(1−t)/t|` with `ε²` cancelling — matching the eps-independence claim.
- **R3(i) determinant**, verified at two new weight sets: `det(1+t·ε·Da) = (1−4tεy_0)(1+tε)³`, `M_t` symmetric elementwise, determinant identity residual 0.
- **R5 truncation and D3**, verified at new weights: `deg_y σ = 2` (WD, W1) and `0` (W3), all third `y`-derivatives vanishing, 6/6 combinations.
- **KN composition rule**, sign re-derived from the example `∂_0 ∘ (mult by y_0) = 1 + y_0∂_0`, giving `(a#b) = Σ_β (1/β!)(∂_k^β a)(−i∂_y)^β b`.
- **R4's recorded numbers reproduced exactly** at the pack's own parameters (see m3).

**Mutation battery** — four mutants of the pack, each run to completion under a cap, written to `scratch/gk351b/mut/`:

| mutant | CTRL-B2 | CTRL-C0 | CTRL-D0 | B2/B3b | D2/D3 | result |
|---|---|---|---|---|---|---|
| Mut1: D2 reverted to `moyal` | OK (blind) | OK (blind) | **DEAD** | — | **FAIL ×2** | 3 failures |
| Mut2: `lim` → `(1−t)/t³` (unnamed) | **OK (blind)** | OK | OK | **FAIL ×2** | — | 2 failures |
| Mut3: CTRL-B2 conjunct 1 deleted | OK | OK | OK | — | — | **37/0 PASS** |
| Mut4: `moyal_ps` ≡ `moyal` (global) | OK | **DEAD** | **DEAD** | — | — | 5 failures |

**Off-default coverage at parameters the pack never used.** Weights `NEW1=(7/5,1/3,5,2)`, `NEW2=(3,3/2,1/7,11/2)`, `E=(1/7,−2/3,3/10)`, `T=(3/4,5/3,−3/4,9/5)`, ray extended to `y_0=10^6`. My `y_0=1000` values match the pack's exactly (delta 0 on all rows).

**Not independently verified.** The two arXiv records cited from `reports/sme-scout-20270101-0924.md` L196-197 (Pilipović–Prangoski, arXiv:1904.11065, and the asymptotic-expansion warning): the proposal states at L118-120 that it did not re-fetch them, and I did not fetch them either. Marked **not independently verified**. They are consistent with R5 as argued at L113-118, and R5 does not claim a parametrix from ellipticity. Also not separately opened by me: `reports/graph/frontier.yaml` L28/L44 (6.7 MB), `reports/run-20270101-1529.md` L276-279, `proposals/349-*/review-r3.md` L200/L210, `proposals/350-*/review-r1.md` L102 — all four are covered by verify_pairs' OK 30 / CLEAN.

**Right margin.** Not applicable: no LaTeX payload is proposed, so there is no candidate to compile and no build_check baseline to compare against. I did not run `build_check.py`; the tree is clean and no chapter file is touched.

**Capped / non-terminating runs — disclosure.** Six runs did not terminate. Exact commands and caps:

1. `python scripts/run_capped.py --timeout 110 -- python scratch/gk351/probe4.py` → `rc=124`, wall 110.3 s.
2. `timeout 280 python -I scripts/run_capped.py --timeout 250 -- python -I -u scratch/gk351b/gkD.py` → `rc=124`, wall 250.2 s. GK-D4 completed; GK-D5 (full-expression `cancel`) and GK-D6 cut off. Superseded by gkI.py.
3. `timeout 285 python -I scripts/run_capped.py --timeout 275 -- python -I -u scratch/gk351b/gkE.py` → `rc=124`, wall 275.3 s. GK-E1 completed for NEW1 (Weyl == pointwise: True); E2/E3 cut off. Superseded by gkF.py and gkI.py.
4. `timeout 230 python -I scripts/run_capped.py --timeout 215 -- python -I -u scratch/gk351b/gkG.py` → `rc=124`, wall 215.2 s. `sp.cancel` on the full 8-variable remainder does not terminate — an **independent reproduction of the pack's own S5 disclosure**.
5. `timeout 200 python -I scripts/run_capped.py --timeout 185 -- python -I -u scratch/gk351b/gkH.py` → `rc=124`, wall 185.2 s. Hung building the remainder for the generic mixed dressing WD, which the pack itself never builds (S5 records WD as the dropped run).
6. `timeout 170 python -I scripts/run_capped.py --timeout 155 -- python -I -u scratch/gk351b/gkI.py` → `rc=124`, wall 155.4 s. The decisive W1 slice completed; the W3 slice was cut off. W3's remainder is identically zero, so that row carries no information.

Completed: `gkA.py` (rc=0, 19.3 s), `gbB.py` (rc=0, 48.3 s), `gkF.py` (F1+F2, 34.3 s), `gkI.py` (decisive row), all four mutants, `verify_351_r1.py`, `verify_pairs.py`, `payload_kit.py selftest`. **No background work is left running.**

One flaw in my own probes, recorded for honesty: my first numeric rank probe was degenerate (rank 0, not 3) because at `t=3/2, ε=−2/3` the extra factor `(1+tε)` also vanishes — a defect in my probe, not in the proposal; the symbolic claims passed. My first GK-D4 also used a wrong denominator (ε=1 instead of ε=eps); the corrected version reproduces the pack exactly.

## Findings

### M1 — MAJOR — R1's headline subsumption sentence is asserted, not derived, and contradicts the proposal's own scope instruction

**Location:** `proposal-r1.md` L23-26; cf. L134-136, L710-713; pack S2 at `verify_351_r1.py` L748-751; `chapters/appH-microscopic-proofs.tex` L4571-4574.

**Finding.** R1 states: "Lemma C's conclusion therefore re-derives for **every** `y`-independent free part with **no weight hypothesis at all**. 350's weight-invariance result is the special case in which the translation action factorizes." Two defects.

*(a) The re-derivation is not performed.* R1 establishes a **symbol-level** fact: the Moyal corrections to the composition symbol vanish for a y-independent left factor. Lemma C's conclusion, as the integrated text records it, is an **operator-norm** one — appH L4571-4574: "remains open as a route to the **operator-norm Neumann criterion**". A symbol-level fact does not yield an operator-norm relative bound; that is precisely the estimate 350 shows no factorizing weight supplies (`reports/ledger.md` normalized L11377, item 3 of the post-350 ranking). The proposal's own L710-713 says R1 "is **not** a new theorem about operators, and it does **not** close the composition-symbol gap", and pack S2 repeats it. The headline's "therefore re-derives" is in tension with the proposal's own instruction to the gatekeeper at L713 ("Do not let R1 be quoted as closing anything").

*(b) The subsumption compares two different objects.* 350's result 8 is weight-invariance of the obstruction under **weights** whose translation action factorizes (appH L4573-4574: "rules out for every weight whose translation action factorizes"; 350 `proposal-r1.md` L374). R1's hypothesis is **y-independence of the free-part symbol** `f`. 350's verified factorizing members `u = exp(−ρ·y)` and `u = ⟨y⟩^{−σ}` are y-**dependent** (350 `proposal-r1.md` L80-81). So "the special case in which the translation action factorizes" is neither a specialization of, nor comparable to, "`f` y-independent".

**Reason.** This is the package's only claim of subsuming an accepted prior result, and it is load-bearing for the dispatch's framing of avenue 3 as a generalization.

**Required action.** Delete or conditionalize L25-26 and align L23-24 with L710-713. Smallest correction in the snippet section. No new physics.

### M2 — MAJOR — D3's predicate does not test D3's conclusion. The conclusion is TRUE; I proved it.

**Location:** `verify_351_r1.py` L722-740 (predicate L737-738, message L728-731); `proposal-r1.md` L67-69; invariant table L566; pack S5 at L756-760.

**Finding.** D3 asserts "R is NOT a polynomial in y and some third y-derivative of R is nonzero", but its predicate is `pdeg(denw,Y)>=1 and pdeg(denw,K)>=1 and pdeg(numw,Y)>=1 and R1w!=0 and Rw!=0`, with `(numw,denw) = sp.fraction(sp.together(Rw))`. `together` does **not** cancel common factors, so a denominator of y-degree 10 is fully compatible with R being a polynomial. The invariant-table row L566 states the control's purpose as excluding "a remainder that is secretly a polynomial" — which this predicate cannot exclude. The pack's own S5 discloses that `sp.cancel(R)` on the WD dressing did not terminate (capped 280 s, rc=124) and that `together+fraction` was used instead, so the unreduced form was a known substitution rather than an oversight. My capped runs 2 and 4 independently reproduce that non-termination.

**Independent verification — the conclusion holds.** On a reduced slice (`k = KS`, `y₁=y₂=y₃=1/3`, `y₀` free) the cancelled remainder has `deg(num,den) = (5,6)` with `gcd = 1`, hence is not a polynomial in `y₀`. A polynomial in `y` restricts to a polynomial on every slice, so R is not a polynomial in `y` (`scratch/gk351b/gkI.py`, W1 corpus witness at NEW1; the pack's own unreduced bidegree (9,10)/(9,10) reproduced exactly).

**Required action.** Add the reduced-slice test to the predicate (it terminates: ~5 s to build R, then a fast univariate cancel), or weaken the message to "the unreduced `together` denominator has y-degree 10; non-polynomiality is not tested here". Row L566 must then match. No new physics.

### M3 — MAJOR — CTRL-B2 is mis-described; two of its three conjuncts are tautological, and it is blind to unnamed wrong limits and to the measured data

**Location:** `verify_351_r1.py` CTRL-B2 block; `proposal-r1.md` invariant table L559; L742 ("CTRL-B2 is the control; run it").

**Finding.** `lim = sp.simplify((1 - t) / t)` is a hardcoded literal containing no `eps`. Conjunct 1, `lim.subs(eps=1/4) - lim.subs(eps=-3/5) == 0`, is a **tautology** for any eps-free expression and cannot fail. Conjuncts 2-3 compare `lim` with two further hardcoded literals. CTRL-B2 never references the measured `table`, so it cannot detect a wrong measured limit.

Mutation evidence: **Mut2** (unnamed wrong form `(1−t)/t³`) leaves CTRL-B2 reporting CTRL-OK — the pack fails only on B2 and B3b, so an unnamed wrong threshold is **not** excluded, contradicting the direction at L742 and the table's "excludes" column. **Mut3** (conjunct 1 deleted) still gives 37/0 PASS with CTRL-B2 firing, so conjunct 1 is not load-bearing.

The real protection is **B2** (row L558), which does have teeth: under Mut2 both B2 and B3b fail.

**Required action.** Reword row L559 and either make CTRL-B2 reference the measured `table` or drop "provably **not** either wrong form". No new physics.

### M4 — MAJOR — appH states a Weyl composition reason while fixing the Kohn–Nirenberg convention in the same paragraph (PRIOR-CLAIM-ERROR, scoped)

**Location:** `chapters/appH-microscopic-proofs.tex` L4464-4469 and L4641-4645.

**Finding.** L4464-4465 defines "its **standard symbol** σ_{P_1}(y,k)=e^{−ik·y}P_1e^{ik·y}", which is the Kohn–Nirenberg symbol. L4466-4468 then asserts "the composition P_0^{-1}P_1 has the pointwise symbol σ_{P_1}/L, because 1/L is y-independent and **every Moyal correction vanishes**", and L4642-4644 repeats the reason as "every term of the composition beyond the pointwise product σ_{P_1}/L carries a **y-derivative of 1/L** and vanishes". Both are the **Weyl**-rule reason: in `a⋆b = Σ_n (i/2)^n/n! θ^{αβ}(∂_y^α a)(∂_k^β b)` a y-independent left factor kills every n≥1 term. Under the **KN** rule the derivatives are reversed, and with `a = 1/L` the correction is

  `−i Σ_j (∂_{k_j} 1/L)(∂_{y_j} σ_{P_1}) − ½ Σ_{j,l} (∂²_{k_jk_l} 1/L)(∂_{y_jy_l} σ_{P_1}) − …`

which does **not** vanish. Since `deg_y σ_{P_1} = 1` the series truncates at `|β| = 1` and the correction is y-independent.

**Verification.** Weyl composition equals the pointwise quotient exactly (pack C1: forward correction 0 operations vs 452 reversed; my `gkF.py` F1 confirms at three weight sets). KN correction nonzero, `deg_y = 0`, y-independent — confirmed at NEW1, NEW2 and the 350 pack's W_OFF, by my independent derivation and by GK-A2 in the earlier pass. `deg_y σ_{P_1} = 1` confirmed, matching the corpus's "exactly of degree one in y".

**Scope of the defect — the corpus's conclusion survives.** `σ_{P_1}/L` is degree 1 in `y` and the KN correction is degree 0, so "the symbol is an unbounded polynomial in `y` at fixed `k≠0`" (L4468-4469) is unaffected, and with it the unboundedness-on-`L²` conclusion at L4470-4473, which is separately **derived** by the concentration step at L4619-4639 ("derived rather than measured"). What is not exact is the stated equality and its stated reason.

**Why it matters here.** Proposal R1 and pack S2 (L748-751) explicitly build on "the corpus's own recorded reason at appH L4466-4468 generalized along its single hypothesis". R1's own claim — that the **Moyal** corrections vanish for a y-independent left factor — is true and concerns the Weyl product; but the proposal never states which composition convention it is in, and the convention the corpus fixes at L4465 is the other one.

**Required action.** A convention clause at L4466-4468 and the same at L4642-4644 (snippet below). This is a correction to previously merged text, hence `PRIOR-CLAIM-ERROR`; it is **not** caused by 351 and does **not** block 351. Note the proposal's L502-506 claim "No integrated sentence is made false by anything in this package" remains correct — the defect pre-exists 351.

### m1 — MINOR — CTRL-C0's stated coverage is a *global* revert, not any revert

`verify_351_r1.py` L603-608 compares `moyal` with `moyal_ps` on the fixed mixed pair `(k^T M_1 k, 1/L)` and never references D2's `rem` dict. **Mut1** (D2 locally reverted) leaves CTRL-C0 firing CTRL-OK; D2 and D3 fail and CTRL-D0 goes CTRL-DEAD. **Mut4** (global revert) takes CTRL-C0 CTRL-DEAD. So the pair statement at L93-94 and the direction at L744 are correct, but invariant-table row L563 ("excludes: a silent revert to the R7 bug") overstates CTRL-C0 alone: it excludes a revert of the *product function*, not a revert inside D2. My earlier lean that CTRL-C0 is "not a revert guard" is **too strong** and I withdraw it — Mut4 proves it has real teeth.

### m2 — MINOR — the pin table's ledger line count uses a different convention from the citations

Pin-table row L256 records 11377 lines (raw LF count) while the citations use verify_pairs' CR-normalized count (11382). See Source reading. The citation is correct; only the table's count is convention-mismatched, and a reader cross-checking it against a citation is off by up to 4 lines after the first legacy CR. One cell.

### m3 — MINOR — R4's illustrative "sup already exceeds 1 at t=1" is not stable across weights and eps

I reproduced the pack's recorded values **exactly** at its own parameters: W_OFF, t=1, ε=1/4 → max|ρ| = **1.1034** at y₀=1 (pack: 1.103); ε=−3/5 → max = **5.2791** at y₀=0 (pack: 5.279). On a longer ray `y₀ ∈ {0,1,10,100,1000,10⁴,10⁵,10⁶}` at off-default parameters the sup exceeds 1 in only **4 of 9** rows: it fails at NEW1 ε=1/7 (0.6462), NEW2 ε=1/4, −3/5, 1/7 (0.5785, 0.9742, 0.3929) and W_OFF ε=1/7 (0.7007). Separately, on the pack's own sampled ray, **2 of 24** (weight, ε, t) rows have sup not strictly exceeding the asymptotic limit (NEW2, ε=1/7, t=5/3: 0.3998 vs 0.4; t=9/5: 0.4443 vs 0.4444) — the ratio approaches the limit from *below* there.

R4 as written (L50-58) is **accurate and explicitly scoped** to "one ray, one sample point, one witness, one dressing", and its conclusion ("the asymptotic limit is not the supremum"; "no Neumann series can be read off the limit alone") is unaffected. Required action: one additive caveat that these features are parameter-dependent, so R4 is not read as a feature of the mechanism.

### m4 — MINOR — "left parametrix" side is not matched by the computation

D2 computes `σ ⋆ (1/σ) − 1 = R`, i.e. `Op^w(σ)∘Op^w(1/σ) = I + Op(R)`. That makes `Op^w(1/σ)` a parametrix from the **right** of `Op^w(σ)`, while proposal L63-64 and the D2 message say "exact **left** parametrix". Terminology varies; the check and the word should agree. One word.

### Blocking findings

**None.** The pack reproduces at 37/0; every load-bearing identity I re-derived holds; D3's conclusion is true though unverified by its predicate; no label is changed or proposed; emergence is preserved (L125-127: "Every construction here is internal operator calculus on the symbol of P_X in the declared class. Nothing introduces a fundamental, non-emergent spacetime or metric."); no spacetime or metric is made fundamental or non-emergent anywhere in the package.

## Scope of what is established

**Problem A — Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.** (appH L16-17; ch17 L388; appH L4575-4576 — three sources agree, no discrepancy.) Nothing in 351 changes a label, and none is proposed.

**DERIVED, verified by me:**
- R2: `σ_{P_X} − σ_{F_t} = (1−t)ε²k^TM_2(y)k + iQ` exact for every `t`, no composition remainder (linearity of the symbol map); the pointwise ratio tends to `(1−t)/t` independently of `ε`; `|(1−t)/t| < 1` **exactly** for `t > 1/2`. Threshold re-derived from scratch and confirmed.
- R3(i): `det(1+tεDa) = (1−4tεy_0)(1+tε)³` on the corpus witness, so the degeneracy hyperplane relocates to `y_0 = 1/(4tε)` for every `t ≠ 0` and is never removed. **WITNESS-SCOPED** (`a⁰=−2y_0²`, `a^l=y_l`), per the proposal's own L722-723. Not a statement about arbitrary dressings.
- R5: `deg_y σ_{P_X} ≤ 2` exactly, so the Moyal product truncates at `n=2`; `R` nonzero on the corpus witness (`|R| = 0.0435968`) and identically zero on the affine control.
- R5/D3, **added by me**: `R` is genuinely not a polynomial in `y` (reduced y₀-slice `deg(num,den) = (5,6)`, `gcd = 1`). The pack's predicate does not establish this, but the claim is true.

**DERIVED, trivially, verified:** R6 — `F = P_X`, `V = 0` makes the Neumann series `P_X^{-1}`, so the resolvent is an input. Note the pack's C3 check itself is a tautology (`sigD − sigD` and `Σ(−1)^n·0`); the content is definitional and the proposal classes it as a process classification, not mathematics. Honest, but C3 has no teeth.

**ESTABLISHED but convention-dependent:** R1's symbol-level vanishing of the Weyl corrections for a y-independent left factor. True for the Weyl rule; **not exact** under the KN rule the corpus fixes at appH L4465 (M4). Does **not** supply the operator-norm relative bound and does **not** subsume 350's result (M1).

**MEASUREMENT, verified at the pack's parameters, parameter-dependent in general:** R4.

**PROGRAMME-CONDITIONAL / still OPEN:** the operator-norm relative bound; convergence of `Σ_n(−R)^n` in either direction ("relocated, not removed" — the proposal makes no convergence claim in either direction, L75); invertibility of `P_X` as an operator; the state clause beyond the affine subclass; the Presentation-A algebra as an operator algebra; the algebraic inclusion generated by `K_0`; the identification sub-problem; the centre beyond first order; a dynamical continuum limit; `ass:dictionary`. The proposal lists all of these at L129-136 and I concur. Pack hypothesis S1 (scalar reduction with the label index frozen) appears in no integrated text and must travel with any statement drawn from this pack.

**Rankings of relaxations that could still favour the infrared / full-GR derivation.** Named, not originated — I am not designing these routes:

1. **R5's relocated convergence question — most promising.** D3 now yields an *explicit* rational remainder on the corpus witness (unreduced bidegree (9,10) in (y,k); reduced y₀-slice (5,6), gcd 1) that genuinely does not truncate. Whether `Σ_n(−R)^n` converges is a well-posed question about a concrete object, strictly more tractable than the relative-bound hypothesis NAMCG has never stated. This is the only place in the package where a named missing step becomes an explicit computation.
2. **Breaking R3(i)'s degeneracy off the corpus witness.** R3(i) is witness-scoped by the proposal's own instruction (L722-723); the hyperplane `y_0 = 1/(4tε)` comes from `a⁰ = −2y_0², a^l = y_l`. R2 supplies a family with `t > 1/2` where the asymptotic Neumann condition holds. The hypothesis a within-core route could relax is the **dressing itself**: any `Da` with `det(1 + tεDa(y)) ≠ 0` on the relevant region keeps the asymptotic gain and removes the degeneracy. Cheap, within-core, directly on the gating step.
3. **Route (a), deriving `ass:dictionary` from the matrix model** — the ledger's rank 1 (normalized L11377, item 1). 351 correctly records route (a) and route (b) as **alternatives** for the same Problem A item, not a dependency chain (`reports/run-20270101-1529.md` L276-279), so avenue 3 does not conflict with it. Still blocked on the carrier, a dynamical continuum limit and the kinetic-sign datum, all missing (appH L4730).
4. **Relaxing y-independence of the free part.** R1's whole conclusion needs `f` y-independent; R4 shows the asymptotic limit does not control the pointwise sup. Allowing y-dependent `f` reintroduces composition corrections — precisely R5's parametrix territory.
5. **A change of space to a NON-factorizing norm** (rank 4) — survives only for non-factorizing weights per 350; least developed.
6. **A weaker topology** (rank 5), then **extending the no-go to non-factorizing weights** (rank 6, least promising).

The ledger records at normalized L11377 that the pathfinder's pre-350 ranking put route (a) at 6 and avenue 1 at 1, while the gatekeeper's post-350 ranking puts route (a) at 1; "the two advisory rankings disagree and neither is authoritative." I do not resolve that disagreement; ranking 1 and 2 above are mine and are offered as observations on which hypotheses the proposal's own results expose.

## Recommended disposition

**Revise; do not integrate.** The proposal itself proposes no manuscript payload (L455) and touches no file outside its folder — verified: the folder holds only `proposal-r1.md`, `verify_351_r1.py`, `output_verify_351_r1.txt`. The mathematics is sound and the scope discipline is unusually good (the "Special instructions for the gatekeeper" section at L706-735 is exactly the right set of limits, and I found no instance where the package exceeds them). The defects are in two control descriptions, one predicate, and one headline sentence — all fixable without new physics.

Request the four revisions M1–M4. M1–M3 and m1–m4 return to the **researcher** (`RESEARCHER-DECISION`): they are wording, predicate and control-description choices that change no status, priority, completion label, Chapter 17 scope, the critical-path set, a core assumption or merged text. **M4 routes separately** to the integrator and author as a correction to previously merged text (`PRIOR-CLAIM-ERROR`); it is not caused by 351 and must not be bundled into it, since 351 proposes no payload.

No label change is proposed by this package and none is warranted by my findings. No milestone trigger fires: no critical-path step is derived, no label change is warranted, and this is a bounded, honestly-reported test of avenue 3 that relocates a convergence question rather than resolving one.

## Corrected snippet

All four corrections need **no new physics and no new assumptions**.

**M1 — `proposal-r1.md` L23-26.** Replaces the unsupported subsumption with what is established:

```
Lemma C's symbol-level mechanism therefore re-derives for **every**
`y`-independent free part with **no weight hypothesis at all**. That is a
statement about the composition symbol only. It does not supply the
operator-norm relative bound, and it does not subsume 350's
weight-invariance result: 350's hypothesis concerns a norm weight whose
translation action factorizes, not `y`-independence of a free-part symbol,
and the two are not comparable statements. Checks C1, C2, CTRL-C1.
```

**M2 — `verify_351_r1.py`, appended inside the D2 loop after L702 and added to the D3 predicate at L737-738.** Terminates (~5 s to build `R`, then a fast univariate cancel):

```python
    # D3 slice test: a polynomial in y restricts to a polynomial on every
    # slice, so a non-polynomial slice PROVES R is not a polynomial in y.
    # together() does not cancel, so its denominator degree proves nothing.
    _sl = dict(KS)
    _sl.update({Y[1]: sp.Rational(1, 3), Y[2]: sp.Rational(1, 3),
                Y[3]: sp.Rational(1, 3)})
    _ns, _ds = sp.fraction(sp.cancel(sp.together(R.subs(_sl))))
    rem[tag] = (R1, R, val, q0, _ds != 1)
```

and in the D3 predicate add `and rem["W1 corpus witness"][4]`. Row L566 then reads: *"denominator `y`-degree 10 unreduced, **and** the reduced `y_0`-slice has `gcd = 1` and nonconstant denominator | a remainder that is secretly a polynomial"*.

**M3 — `proposal-r1.md` L559.** Replaces the overstated row:

```
| CTRL-B2 | the limit **literal** is `(1-t)/t` and is not either NAMED wrong
form `(1-t)/t^2` or `(1-t)/(t eps^2)` | a redraft carrying one of those two
named forms in the literal. It does **not** test the measured table and does
**not** exclude an unnamed wrong limit; **B2** is the check that does |
```

**M4 — `chapters/appH-microscopic-proofs.tex` L4466-4468.** Convention clause; the same clause is needed at L4642-4644. Kept short for right-margin discipline, but **any integration requires a `build_check.py` run against the 2pt overfull baseline — I have not compiled this**:

```latex
exactly of degree one in \(y\), and the composition \(P_0^{-1}P_1\) has the
pointwise symbol \(\sigma_{P_1}/L\) under the Weyl composition rule, where
\(1/L\) is \(y\)-independent; under the standard rule the correction
\(-\mathrm i\nabla_k(1/L)\cdot\nabla_y\sigma_{P_1}\) is nonzero but
\(y\)-independent, so the conclusion is unchanged: the symbol is an unbounded
polynomial in \(y\) at fixed \(k\ne0\).
```

## Plain statements

1. **Nothing in this package changes a status, priority or completion label, and none is proposed.** Problem A remains **OPEN**, **CRITICAL PATH for the matrix-derived label**, completion **PROGRAMME CONDITIONAL**. I re-read all three recording sources (appH L16-17, ch17 L388, appH L4575-4576) and they agree; there is no discrepancy to flag. R5's convergence question is relocated, not removed, and the package makes no convergence claim in either direction.

2. **No manuscript file is touched, no payload is proposed, and no build or compile certificate is therefore applicable this round.** `payload_kit.py selftest` passes; `payload_kit.py cert` is not applicable because no payload, generator or spliced file exists. The six non-terminating runs listed above are the only unfinished computations, each is recorded with its exact command and cap, and **no background work is left running**. The one manuscript defect I found (M4) pre-exists this package, sits in already-merged text, and is surfaced as `PRIOR-CLAIM-ERROR` for separate routing rather than bundled into 351.