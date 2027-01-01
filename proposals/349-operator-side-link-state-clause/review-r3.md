# VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict

MAJOR 1 is discharged exactly as required — the two qualifier phrases are installed byte-for-byte from my round-2 snippet, the guards carrying them have teeth, my own certificate reproduces the margin baseline, and I re-derived the whole of the changed claim independently and found it correct and in fact stronger than verified; MINOR 1 and MINOR 2 are discharged; three of the four discrepancies the researcher reported are decided in its favour and two require my frozen round-2 record to be corrected, and the fourth (the weights) is right in its substance but incomplete in one respect that I record below. **The text is ready for the integrator.**

## Source reading

**Digest + targeted reads. No full scan performed**, and I verified the non-necessity myself rather than accepting the dispatch's assertion.

Digest status: `python scripts/make_digest.py --check` prints `DIGEST STALE (head changed)` — the digest records head `6c47888`, current HEAD is `aceff22`. I checked what moved: `git log 6c47888..HEAD -- chapters/ bib/` is **empty**, and `git diff --stat 6c47888 aceff22` touches only `proposals/`, `reports/`, `scripts/`. So the digest's chapter TOC and `chapters-hash` are still current for navigation; only its `head` field is stale. `git status --porcelain -- chapters/ bib/ scripts/ namcg-book7.tex MILESTONE.md reports/ namcg-book7.pdf` is **empty**, so `chapters/` is committed and clean, not dirty.

Protocol gates, each checked rather than assumed:
- **3(c) does not fire.** The r2→r3 payload diff is +7/−7 lines over 2 hunks, entirely inside S4 at payload lines 78 and 89, +54 B. Lines 1–77 and 91–103 are byte-identical to round 2. The payload contains 0 `\label`, 0 `\cite`, 0 `\input`; its declared-class scope statement (lines 4–8) and its status closer (lines 102–103) are unchanged. Adding a hypothesis qualifier to one claim in an unintegrated draft changes no definition, no labelled assumption, no programme scope statement and no status passage.
- **3(a) does not fire.** `reports/ledger.md` tail: "Next free ledger ordinal 246; next proposal ID 349 … Protocol 3(a) literal full-scan debt remains pinned at ordinal 238 and UNDISCHARGED; the next 3(a) boundary is 248, so ordinal 245 is not a boundary." Ordinal 246 is not a boundary.
- **3(b) does not fire.** `MILESTONE: none` (below).
- **3(d) does not fire.** `chapters/` is clean.

Read in full this round: `review-r2.md` (245 lines, `6e003091…`); `proposal-r3.md` (1,308 lines, `af411c66…`); `payload_src_349_r2.tex` and `payload_src_349_r3.tex` in full; `verify_major1_349_r3.py` (361 lines) in full; `check_optional_clause_349_r3.py` output; `mk_payload_349_r3.py` guard lines 87–100 and 157–169; `verify_349_r2.py` L215–232 (the weights), L370–432 (group C and the affine control), L774–812 (group G verbatim); `MILESTONE.md` L1–51; the eight recorded round-3 output logs.

Corpus passages read live: `chapters/appH-microscopic-proofs.tex` L12–24 (the Problem A ledger label), L4366–4400 (the affine-subclass paragraph: `B_ε`, `M_ε`, `M_1`, `M_2`, `Π_X`, the recorded plane-wave actions), L4396–4432 (the c-term, the positivity congruence, the spectral criterion), L4455–4500 (the composition-symbol passage, the five measured ratios, the named relaxation, the closer, and the anchor); `chapters/ch17-agenda.tex` L705–755 (`sec:ch17-done`, the eight-item enumerate); `reports/ledger.md` tail. **No file was unreadable.**

Nothing in the repository was written by me. I hashed all 50 round-1/2/3 artefacts before and after every run: **0 moved, 0 new**. The live `chapters/appH-microscopic-proofs.tex` re-hashes at the end to `dcab5d3544d8f5c7686ae089a3576b635382bc44`, 1,874,194 B, 11,808 CRLF — byte-identical to PRE. My throwaway scripts live in `C:/Users/redgi/AppData/Local/Temp/gk349r3/`; my round-2 scripts survive at `/tmp/gk349/` (relevant to D2 below).

## Claim under review

**Round-3 payload** (`payload_src_349_r3.tex`, 5,987 B, sha1 `d2157a941972b0d2395c44691fbd2f92b1ff2ea5`, 102 LF), spliced before the 93-B two-line anchor at PRE offset 594713 / PRE line 4492. Four statements in one declared class (constant-θ₀ Darboux class, Euclidean section, weights w>0, ξ=1, dressing of degree ≤2 in y, label index frozen, symbols with φ̂(0)=0). Round 3 changes **only** S4, by adding the hypothesis `M_1≠0` at the two locations MAJOR 1 names.

**Original target.** Problem A, the infrared dictionary. Verbatim from the problem-ledger appendix (`chapters/appH-microscopic-proofs.tex` L16–18), scope qualifier intact:

> Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
> Completion: PROGRAMME CONDITIONAL. The target is the Problem~A item of Section~\ref{sec:ch17-done}: Assumption~\ref{ass:dictionary} derived, or the chains of the other critical-path problems re-derived without invoking it. Neither is achieved; …

*Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.* Unchanged. `chapters/ch17-agenda.tex` L711–717 requires all eight critical-path items (A, B, C, D1, E, F, G-derived, N) DERIVED, "DERIVED means no remaining assumed premise in the claimed chain", and L705 says "Problems~H, I, and J are optional within their stated scopes" — matching the proposal's restatement exactly. The payload's closer (lines 102–103) restates all three label components verbatim; I checked it byte-for-byte. No label, priority or completion classification is proposed or changed anywhere.

Head edge `A.beyond-first-order-algebra-all-orders`, route (b) sub-problem 1. This package supplies neither `ass:dictionary` nor a critical-path derivation; it is an important sub-lemma plus a bounded negative, and round 3 sharpens one hypothesis inside it.

## Checks performed

**Reproduction pack, run by me end to end, every command hard-capped through `scripts/run_capped.py`.** All nine steps executed; nothing was split, replaced or abandoned, and no background work is left behind (one scratch run of my own exceeded the 120 s tool window, was moved to background, and I killed it and confirmed zero orphaned processes — the two failures it would have produced were bugs in my own script, diagnosed and re-run correctly below).

| step | result |
|---|---|
| 0 `payload_kit.py selftest` | PASS, 23 positive controls fired |
| 1 `patch_349_r2_neg.py` | PASS, "no byte moved; already applied"; **7×** `C1 CTRL OK`, 3× `C2 CTRL OK`, `C2b`, `C3` — exactly the pack's expectation |
| 2 `fix_major2.py` | rc=1 **by design**; `AssertionError: a DIFFERENT backup already exists: … .v1.bak (96f9c49f…) vs … (1578b8a6…)`, matching `review-r2.md` L103 verbatim. Guard asserts at L110 **before** any write; 50 artefact hashes unmoved |
| 3 `mk_payload_349_r3.py` | MK PASS, 0 failures. Reproduces `payload_src_349_r3.tex` **byte-identical** to the delivered `d2157a94…` 5,987 B. `5933 − 883 + 937 = 5987`; OLD block occurs exactly once; both blocks 13 lines, ASCII, no trailing whitespace; "deleting the two inserted phrases from the NEW block reproduces the OLD block exactly"; everything outside S4 byte-identical (4,197 B head + 853 B tail) |
| 3b `check_optional_clause_349_r3.py` | CHECK PASS, 0 failures (see the adjudication section) |
| 4 `mk_gen_349_r3.py` | MKGEN PASS, 0 failures; reproduces `make_payload_349_r3.py` byte-identical (`f42aa0f0…` 37,405 B); REQ 69 / NEG 9 / BAN 22; all four `INSTALLED …` read-back lines fire |
| 5 `make_payload_349_r3.py` | GENERATOR PASS. Reproduces `appH-spliced-349-r3.tex` **byte-identical** (`09101be1…` 1,880,287 B). 100 guards (69 req + 9 neg + 22 ban), 31 injected controls, 69/69 REQ deletion controls, 155 controls fired / **0 dead**, `ECTRL-FIRED`, fixed-length-8 duplication variant **MISSED** the 33-byte corruption, `LIVE appH untouched`. My re-run diffed against `output_gen_349_r3.txt`: **identical except one dict-ordering line** in an escape-survival control |
| 5b `pins_349_r3.py` | PINS PASS, 0 failures; independent splice byte-identical to the generator's artefact |
| 5c `verify_major1_349_r3.py` | VERIFY_MAJOR1 PASS, **13 checks / 0 failures**, 4 controls fired, 12.4 s |
| 6 `verify_349_r2.py` | **88 checks / 0 failures, ALL PASS** (94.8 s on my idle machine vs the recorded 258.5 s). Diffed against `output_verify_r2_rerun_349_r3.txt` with timings stripped: **substantively identical, zero differing lines**. G2 reproduces verbatim: "NONZERO (14/16 entries of `M_1` nonzero)" and "`S_1/λ_min(K_w) = 4.3870`" |
| 6a my own `payload_kit.py cert` (fresh scratch `cert349r3gk`, 5 probes) | **CERT PASS**, rc=[0,0,0,0], 0 undefined citations, 0 undefined references, 0 multiply defined, **Overfull total 1, >2.0pt 0, max 0.245pt**, 732 pages, probes `on its members with` 1 / `is unbounded whenever` 1 / `affine subclass separates` 1 / `concentration step` 4 / `PROGRAMME CONDITIONAL` 123, `git diff --check` rc=0, trailing-space control FIRED, scratch trees removed |
| 7 `diag_349_e5.py` | failures 0; max EXP-route residual **7.546e-06**; two-route gap **1.944e-12** — every number identical to round 2; diff against the recorded log: only the wall-clock line |

The researcher's two recorded certificates (`output_cert_349_r3a.txt`, `_3b.txt`) reproduce the same sha1/size, rc sequence, 0/0/0, Overfull 1 / >2.0pt 0 / max 0.245pt, 732 pages, and probe counts 1/1/4/1/1/1/1/1/123 and 1/1/1/1/5/21/1. My independent run confirms the margin gate: **the payload introduces no Overfull \hbox above 2pt.**

**Byte-level splice, re-derived independently of the generator and of `pins_349_r3.py`.** PRE `dcab5d35…` 1,874,194 B / 11,808 CRLF; INS `35d724df…` 6,093 B / 104 CRLF at PRE offset 594713; POST `09101be1…` 1,880,287 B / 11,912 CRLF. `1,874,194 + 6,093 = 1,880,287` ✓. `11,808 + 104 = 11,912` ✓. SRC CRLF form 6,089 B, INS starts with it, 4-byte CRLF-CRLF tail: `6,089 + 4 = 6,093` ✓. `POST[:594713] + POST[594713+6093:] == PRE` **byte-for-byte** ✓; `PRE[:594713] + INS + PRE[594713:] == POST` ✓. INS occurs once in POST; the two-line anchor occurs once in PRE and once in POST, while the one-line form occurs **9** times in PRE, so the two-line anchor is necessary ✓. 0 bare LF in POST ✓. Payload occupies POST lines **4492–4595**, anchor at **4596** ✓ (I dumped and read all 105 lines).

**Independent re-derivation, on my own witnesses.** Two scratch scripts of mine, both capped, both re-run after I found and fixed two bugs in them (recorded below so the record is not corrupted):

- **`gk_indep_r3.py`** — 28 checks. `S = DaᵀW + WDa` is identically symmetric on all 16 entries for a symbolically generic `Da`, and `S = (WDa) + (WDa)ᵀ` exactly, with diagonal `S_mm = 2w_m Da_mm` never skew; teeth: `WDa` is *not* identically symmetric. The linear map `Da ↦ S` has **rank 10**, so `dim{S=0} = 16 − 10 = 6` exactly; `Da = W⁻¹B` with `B` antisymmetric solves `S = 0` identically; `Da = 0` is a solution; perturbing `Da[0,0]` by 1/7 leaves the subvariety. On the affine subclass the sandwich `θ₀ᵀFθ₀` is **constant**, which is why its Moyal commutator vanishes (corpus appH L4400–4402) — I checked this rather than assuming it. **`P_1`'s 21 coefficients are homogeneous linear in `Da`** (`P_1(λDa) = λP_1(Da)` coefficientwise) and **independent of the constant term** of the dressing. On all six pattern solutions `M_1` is 0/16 and the raw-Moyal `P_1` is 0/21; the six have **rank 6**, so they span the solution subspace. On a **generic** symbolic member (all six `B` free) `M_1` is 0/16 and `P_1` is 0/21, with all four `a^l` nonconstant and nonzero — an interior point. The same holds on **my own round-2 weights** (5/3, 2, 11/4, 2/3). Off the subvariety a generic `Da` gives 16/21 nonzero `P_1` coefficients. Corpus datum re-derived from the raw star product: `P_1 e^{ik·y} = (kᵀM_1k)e^{ik·y}` with residual **0**, and `kᵀM_1k = 2(θ₀k)ᵀw Da θ₀k` (appH L4398–4399) with residual **0**; `M_1` symmetric; polarization `(1/2)∂²(zᵀM_1z)/∂z_p∂z_q = (M_1)_pq`, so the form vanishes identically iff `M_1 = 0`. Lemma A spot-check: residual **exactly 0** on a degree-3 field at `t = 3/7`, symbolically; `B[P_1] = 0` as a polynomial.
- **`gk_fix3.py`** — 9 checks, after I fixed my two bugs. I verified that the `nm=1` Moyal truncation used by `verify_major1_349_r3.py` is **exact, not an approximation**, in these commutators: `nm=1` and `nm=3` give the same `P_1` on the affine witness with a degree-3 field (even orders cancel in a commutator; the `n=3` order needs a third derivative of `a`, which is zero for affine and quadratic `a`). On a **quadratic** dressing `deg q_1 = [1]` and the unshifted form is genuinely false, while on the **affine** subclass `q_1` is constant on 16/16, `r_1 = 0`, `D_v = 0` identically — so the payload's scoping of the falsity to "whenever `D_vφ` is non-constant" is correct and has teeth on both sides.

**My two own bugs, recorded.** (i) I first wrote the antisymmetry test as `K − Kᵀ = 0`, which equals `2K` for a skew `K`; the correct test is `K + Kᵀ = 0`. (ii) I first ran the unshifted-form teeth test on the *affine* dressing, where `D_v ≡ 0` makes the two forms coincide, so the "teeth" check correctly came out zero — my test was ill-posed, not the package wrong. Neither bug touches the proposal; both are why I re-ran rather than reported the first result.

**Hypothesis-carrying audit of the whole payload.** Every boundedness assertion now carries its hypothesis: line 46 "unbounded on `L²` whenever `D_vφ≠0`"; lines 59–60 "`T_1` is unbounded on the zero-mode subspace whenever `D_vφ≠0`"; line 61 "on the affine subclass `D_v` vanishes identically and `T_1` is bounded" (a positive claim, needing none); lines 79–80 "on its members with `M_1≠0`. There `P_1` acts as … hence is unbounded"; line 89 "unbounded whenever `M_1≠0`". **No unqualified unboundedness assertion remains anywhere in the payload.** This is the internal-consistency property MAJOR 1 was raised for, now satisfied at all five locations.

**Rule 7 digit scan.** r2: **83** digit runs (matching the 83 recorded in `review-r2.md`); r3: **87**; delta exactly `{'0': 2, '1': 2}` — the four structural digits of the two inserted `M_1\ne0`. All runs are in `{0,1,2,3}`: `\theta_0`, `\xi=1`, `\deg a\le2`, `n\ge3`, `n=3`, subscripts 0/1/2, `t²/2`. **No measured number enters the payload.** The word "five" remains sourced from appH L4471 ("for `n=1,…,5`"). Hygiene: 0 `\label`, 0 `\cite`, two `\ref` targets (`ass:dictionary`, `def:rhoD`), displays 6/6, inlines 80/80 balanced (78 in r2, +2 for the two inserted `\(M_1\ne0\)`), longest inline 70 B and pre-existing, 0 non-ASCII bytes, 0 trailing-whitespace lines, no BOM. No process language ("as proposed", "the researcher", "round 2") anywhere in the payload.

**Label sites.** `ass:dictionary` defined once at `chapters/ch03-matrix-action.tex:362`; `def:rhoD` once at `chapters/ch06-entanglement-equilibrium.tex:176`; `sec:ch17-done` once at `chapters/ch17-agenda.tex:711`. I re-grepped all three. No duplicate introduced.

**Citations.** The payload cites nothing and `bib/` is untouched (`git status` clean), so `citecheck.py` had no entry to run. **No literature was consulted and I claim no citation check.**

**Not verified by me:** the corpus's measured numbers (16.8→65.9, 2.83, 1.89, `r*=1/0.7`) are corpus records I did not re-measure — and the payload carries none of them.

## Findings

### MAJOR 1 — DISCHARGED

Both required phrases are installed verbatim from my round-2 snippet, in the review's `\ne0` form: payload line 78–79 "…the two conclusions recorded above, on its members with `\(M_1\ne0\)`. There `\(P_1\)` acts as the degree-two homogeneous multiplier `\(k^{T}M_1k\)`, hence is unbounded on `\(L^2\)`…", and line 89 "…the ratio is constant while `\(P_1\)` is unbounded whenever `\(M_1\ne0\)`." The builder slices both blocks out of `review-r2.md` by fence markers rather than retyping them, pins the review by its real sha1 prefix `6e003091` and 245-line count, asserts the OLD block occurs exactly once, and proves that deleting the two inserted phrases recovers the OLD block exactly — so the change is the two phrases and nothing hidden. Two REQ and two NEG guards carry them; the NEG regexes are deliberately backslash-free (`[.]`, not `\.`) applying the round-2 dead-guard lesson, and `mk_gen_349_r3.py` reads all four **back out of the edited generator** and tests them against the delivered bytes. Both new NEG controls report `ECTRL-FIRED` and both "misses the round-3 payload" lines fire on my re-run.

The necessity of the qualifier is not cosmetic and I re-derived it independently: on the 6-dimensional subvariety `{Da : DaᵀW + WDa = 0}` (rank of the map is 10, so the kernel is exactly 6-dimensional) `M_1 = θ₀ᵀSθ₀ = 0` and the **raw-Moyal** `P_1` is the zero differential operator, so `P_1` is trivially bounded there and the round-2 sentence was false over the declared class. Off the subvariety `P_1` and `M_1` are nonzero again (two rational perturbations: 1/16 and 2/16 nonzero), so the subvariety cuts the class in two rather than collapsing it. The fix needs **no new physics and no new assumption**: `M_1≠0` is the pack's own `nzM1 > 0` (G2, `verify_349_r2.py` L793–797, which reproduces 14/16 on my re-run) and appH L4394's recorded object, and `M_1` symmetric with `kᵀM_1k ≡ 0 ⟺ M_1 = 0` by polarization means no second condition is needed.

### MINOR 1 — DISCHARGED

Pack step 2 is relabelled **ONE-SHOT** at `proposal-r3.md` L913 with my exact replacement block, including the restore-first precondition and the statement that steps 3–7 independently pin the effect. I executed it as printed: rc=1, the `AssertionError` matches `review-r2.md` L103 verbatim, and 50 artefact hashes did not move. My round-2 required action was "none for integration"; it is met.

### MINOR 2 — DISCHARGED

Confirmed as I recorded it: `proposal-r2.md` L524 reads "**Two** verification defects of my own" over **three** bold-led bullets. Round 3 does not rewrite it (correct — it is a historical record my review quotes by line number) and carries its own §9 at L623 headed "**Eight** verification defects of my own this round" over exactly **8** numbered bullets, with L627 stating "The count in this header matches the number of bullets below." Verified by counting. The lesson is applied forward, which is what a no-action observation should produce.

### MINOR 3 (new, proposal-side, no required action) — a mis-stated subject in §1

**Location:** `proposal-r3.md` L190–192.

**Finding:** "the payload carries `\ne0` exactly **2** times and `\neq` **0** times". Measured on the delivered bytes: the round-3 payload carries `\ne0` **7** times (5 pre-existing in r2 plus the 2 new) and `\neq` **0** times. The **2** is the count in the NEW *block*, which is what the builder actually asserts — `mk_payload_349_r3.py` L91 reads `note(NEW.count("\\ne0") == 2, "the NEW block carries exactly two \\ne0")`, and its recorded output says "the NEW block carries exactly two `\ne0`".

**Reason it is MINOR:** the audit trail is correct; only the proposal bullet's subject is wrong, and a later reader checking the bullet against the payload would find 7 and suspect drift. This is the same species as the researcher's own §9 item 2 (a wrong expectation about the digit-run count), one step over.

**Required action: none for integration.** Smallest correction, for the record: "the NEW block carries `\ne0` exactly 2 times (the payload carries 7: the 5 pre-existing plus these 2) and `\neq` 0 times".

### MINOR 4 (new, proposal-side, no required action) — the evidence cell is narrower than the claim column

**Location:** `proposal-r3.md` claim-classification table row 5 (L704), echoed at §1 N3 (L259–263) and §10 (L1216).

**Finding:** the claim column reads "On **every** member of that subvariety the raw-Moyal `P_1` is the zero differential operator … and annihilates a degree-3 test field", classified **established**, with the evidence "N3, seven members including an interior point". `verify_major1_349_r3.py` N3 samples **seven points** (the full-`B` member and the six patterns); it does not by itself establish the universal, and the full-`B` member is a linear combination of the six patterns, so it adds no dimension.

**Reason:** the universal statement is nevertheless **true**, and I closed the gap myself rather than asking for it: `P_1`'s 21 coefficients are homogeneous **linear** in `Da` on the affine subclass and independent of the constant term (`P_1(λDa) = λP_1(Da)` coefficientwise; adding constants `c^l` changes nothing), the six pattern solutions have **rank 6** in the 16-dimensional Jacobian space and therefore **span** the 6-dimensional solution subspace, and a **generic** symbolic member with all six `B` free gives `M_1` 0/16 and `P_1` 0/21. So the claim needs no new physics; it needs its evidence cell to say so.

**Required action: none for integration** — the payload asserts nothing about the whole subvariety, and MAJOR 1's discharge needs only the *existence* of the failure set, which is established. Smallest correction: append to that evidence cell "; the universal form follows because `P_1`'s coefficients are homogeneous linear in `Da` on the affine subclass and the six patterns have rank 6, hence span the solution subspace (gatekeeper r3, independently re-derived)", or restrict the claim column to "on the seven tested members, including a rank-6 spanning set". I do not require a new round for this: the review record now carries the closure.

### Observation, no finding — one weak control in `verify_major1_349_r3.py`

`N3b-CTRL` (L324–327) states "the degenerate member has EXACTLY zero nonzero `P_1` coefficients while the pack's member has at least one" but its condition tests only `len(nzpack) >= 1`. It is **not vacuous** (it would fail if the pack's member had zero), and the other half is asserted by N3's `len(nz) == 0`, so nothing is unguarded; the message simply over-describes the condition. No action.

### Surfaced to the author, not findings against this package

- **appH L4464–4468 composition-symbol gap** — pre-existing, out of scope per the dispatch, unchanged by round 3, status "mitigated, not closed" as I recorded in round 2. No finding, and I do not re-adjudicate it.
- **appH L4469–4472 needs no correction.** I re-read it with the new qualifier in mind, because it is the nearest merged text to MAJOR 1's defect class. Its "so `P_1` is unbounded on `L²`" is premise-anchored on the *quadratic witness's* growing ratios (16.8→65.9), with the affine case recorded separately as the constant 2.83; it does not assert unboundedness over the affine subclass, and appH L4392–4399 records `M_1` without asserting unboundedness there. So no merged claim is wrong and `PRIOR-CLAIM-ERROR` is not raised.
- **Pre-existing corpus notation drift** at appH L4429 (ν in the formula, "k" in the prose). Not touched.

## Adjudication of D1, D2, D3 and the declined optional clause

My standing rule, `review-r2.md` L120: *a mis-citation in a frozen review is reported, not defended.* Applied to myself first.

### D1 — the line-length figure. My record is wrong; the researcher and the orchestrator are each right about a different object.

Measured on the bytes:

| object | figure |
|---|---|
| longest **changed** line, LF payload source (`payload_src_349_r3.tex` line 89) | **79 B** (up from 65 B) |
| other changed lines, LF source | 76, 78, 77, 71, 74, 32 B |
| longest line of my round-2 NEW block as fenced in `review-r2.md` L205–217 | **79 B** (L211 and L216) |
| the same line in the **spliced CRLF** file (POST line 4580) | **80 B** (79 + the trailing CR) |
| longest line anywhere in the payload, both rounds | **98 B** (line 1, the `\paragraph` title), unchanged |

So: **`review-r2.md` L220's "longest new line is 76 characters" is wrong.** 76 B is the length of the *first* line of the NEW block (`review-r2.md` L205 = payload line 78), not the longest; I appear to have measured the first line and generalised. The researcher's **79 B** is correct for the LF source, which is the object line-length discipline is stated about. The orchestrator's **80 B** is correct for the CRLF spliced file. All three figures are reproducible; two denote different representations of the same line and one is simply an error. The byte arithmetic closes on the researcher's figures: `(76−79)+(78−77)+(77−69)+(71−68)+(74−50)+(79−65)+(32−25) = +54` ✓, matching the SRC and POST deltas.

**Effect: none**, as the dispatch says — the file-wide maximum is 98 B and unchanged, and my own certificate run reports Overfull total 1, >2.0pt **0**, max **0.245pt**, 732 pages, identical to the round-2 baseline. **Correction to my record: `review-r2.md` L220's "76 characters" is struck; the figure is 79 B in the LF source (80 B in the CRLF spliced file).** The researcher's builder is the right instrument here: it prints every NEW-block line length and asserts `<= 80`, which is the check I should have run.

### D2 — the weights. The researcher is right that my attribution is wrong; I correct it. One qualification, in the researcher's favour but incomplete.

`verify_349_r2.py` L221 reads `Wq = [sp.Rational(1, 2), 1, sp.Rational(3, 2), 2]`. The pack's weights are **(1/2, 1, 3/2, 2)**. My `review-r2.md` L91 says I built the counterexample "with **the pack's own weights** `\(w=(5/3,2,11/4,2/3)\)`". The attribution is **wrong**, and it is the third mis-citation of this kind in this chain. Reported, not defended.

**The qualification the researcher's §7.2 misses.** The numbers `(5/3, 2, 11/4, 2/3)` are not invented and are not unsourced: they are exactly the weights my own throwaway gatekeeper scripts used. `/tmp/gk349/indep4.py` **L27** reads `Wq=[Rational(5,3),Rational(2),Rational(11,4),Rational(2,3)]`, and the same line appears at `indep1.py` L52, `indep2.py` L51 and `indep3.py` L29. So my L91 sentence is true as a statement about what `indep4.py` used and false only in calling them "the pack's". The researcher's repo-wide grep could not find them because they live outside the repository — which also makes their `D-R3-3` reason for not re-running `indep4.py` ("it was a throwaway script, is not in the repository, and **cannot be re-run by the gatekeeper**") **half wrong**: it is not in the repository, but it is on disk at `/tmp/gk349/`, I have now read it, and it can be re-run. I did not need to: I re-derived the counterexample independently, which is stronger than re-running a script whose weights I had mis-attributed.

**Does the counterexample still hold under the correct attribution? Yes — verified, not accepted.** The dispatch expected survival on the ground that the zero condition depends only on `W` being invertible and diagonal. I confirmed the mechanism and then tested it:

- *Mechanism.* `S_mn = (DaᵀW)_mn + (WDa)_mn = w_n Da_nm + w_m Da_mn`. So `S = 0` is the linear system "`WDa` antisymmetric", whose solution space is `W⁻¹·{antisymmetric}` for **any** invertible diagonal `W`. The weights rescale the parametrisation and never change the solution set's dimension (6) or the vanishing of `P_1`, which is linear in `Da`.
- *Test on the pack's weights.* With `W = diag(1/2, 1, 3/2, 2)` and a **full** antisymmetric `B` (all six entries nonzero), the degenerate member is an interior point of the declared class with all four components nonconstant and nonzero: `a⁰ = 2y₁+4y₂+6y₃`, `a¹ = −y₀+4y₂+5y₃`, `a² = −4y₀/3−8y₁/3+4y₃`, `a³ = −3y₀/2−5y₁/2−3y₂`. `M_1` is 0/16 and the raw-Moyal `P_1` is 0/21 coefficients. The researcher's construction is **stronger** than mine was: mine had `a², a³` constant.
- *Test on my weights.* The identical conclusion holds on `W = diag(5/3, 2, 11/4, 2/3)`. Weight-independence confirmed on both sides.
- *The count and the universal form.* The researcher's "all 7 members" is correct as a count (full-`B` plus the six patterns, and the script prints all seven). I went beyond it to a **generic** symbolic member and to the linearity-plus-spanning argument, so the universal statement is established (see MINOR 4).

**Correction to my record: `review-r2.md` L91's "with the pack's own weights `\(w=(5/3,2,11/4,2/3)\)`" is struck; those are the gatekeeper's own `indep1–indep4` weights (`/tmp/gk349/indep4.py` L27), and the pack's weights are `(1/2, 1, 3/2, 2)` at `verify_349_r2.py` L221. The counterexample and its conclusion are unaffected and are now verified on both weight sets.**

### D3 — CONFIRMED. The researcher's self-correction is right.

Measured on both payloads: `\ref{ass:dictionary}` once, `\ref{def:rhoD}` once, **zero** `\ref{sec:ch17-done}`, zero `\label`, zero `\cite`. `proposal-r2.md` L636–644 does claim "the payload adds **three** uses" and lists all three. `sec:ch17-done` is referenced by the **anchor** — the second line of the 93-B two-line anchor, PRE L4493, which is pre-existing 348 text — not by the payload. So the payload adds **two** uses, defines **zero** labels and cites nothing. All three labels are defined exactly once at the sites the researcher gives (I re-grepped: ch03:362, ch06:176, ch17:711). No duplicate is introduced and `ban:new-label` enforces it. **No manuscript effect; corrected in `proposal-r3.md` §7.4 rather than carried forward, which is the right handling.**

### The declined optional clause — the DECLINE IS ACCEPTED and is right. The stated ground overstates by one word, and I correct the proposal's §2(a).

**The algebra, which I verified independently.** With `W = diag(w)`, `(DaᵀW)ᵀ = WᵀDa = WDa`, so `Sᵀ = WDa + DaᵀW = S`: **`S` is identically symmetric for every `Da`**, not merely on the subvariety. The diagonal is `S_mm = 2w_m Da_mm`, never skew. Hence "S antisymmetric" ⟺ `S = −Sᵀ = −S` ⟺ `2S = 0` ⟺ **`S = 0`** in characteristic 0.

So the dispatch's summary is correct: my optional descriptor described the vanishing condition as antisymmetry of an object that is always symmetric, which is equivalent to saying it vanishes exactly when it vanishes. **The decline is acceptable and I do not require the clause.**

**Where §2(a) of the proposal overstates.** It says "The snippet's descriptor is **false** as written" and that installing it "would put a false statement into the manuscript". That is too strong. The sentence "`M_1` vanishes exactly when `Daᵀw + w\,Da` is antisymmetric" is a **true** equivalence, given that `S` is always symmetric and `θ₀` is non-degenerate. The defect is different and still real: the descriptor is **vacuous as a characterisation and misleading in its natural reading**. It presents as a structural condition a property equivalent to the very vanishing it is meant to explain, and it invites the reader to infer that `S` can be a nonzero skew matrix, which is impossible. The accurate charge is *vacuous and mis-describes the object*, not *false*.

This distinction matters for the record, because the proposal parallels it to the round-1 MINOR-3 snippet, which I withdrew at L122 as genuinely false (it instructed inserting "the analogous **constant-derivative** operator" for `D_v^{(2)}`, whose q-part has degree [1] — a straightforwardly false statement that would have entered integrated text had it been followed). Lumping the two together would overstate this one and, worse, train a future reader to discount the round-1 withdrawal. **Smallest correction: §2(a)'s "is false as written" → "is vacuous as a descriptor and mis-describes an identically symmetric object as capable of being skew"; and "would put a false statement into the manuscript" → "would put a vacuous and misleading descriptor into the manuscript".** No new physics, no new assumption. No required action for integration; the payload is unaffected either way.

**The rest of §2 checks out.** (b) `dim{S=0} = 16 − 10 = 6`: I verified the map `Da ↦ S` has rank **10**, so the kernel is exactly 6-dimensional, and `Da = W⁻¹B` with `B` antisymmetric is an exact parametrisation on which `WDa = B` *is* antisymmetric. (c) "and then `P_1` vanishes identically" is true but strictly more than MAJOR 1's required action asks for, and CLAUDE.md asks for "the smallest text that accurately records the result". The rejected alternative (installing a *corrected* clause naming `W Da`) is correctly rejected on the three grounds given, and recording the corrected wording so it stays available at the cost of one re-pin and one certificate is the right way to leave an optional item open.

**The correct skew object is `W Da`**, since `S = (WDa) + (WDa)ᵀ` is twice the symmetric part of `WDa`. That is what my round-2 **finding** text at L89 says, and the researcher is right that L89 and L222 disagree — 133 lines apart in the same document, with the snippet the one that would have been integrated. **Correction to my record: `review-r2.md` L222's optional descriptor is withdrawn as vacuous and mis-descriptive; L89's finding text stands and is correct.** This is a **fifth** gatekeeper-side error in this chain (after the four I reported at L243), and the first with a concrete consequence of the kind the researcher identifies. It has none on any integrated claim, so `PRIOR-CLAIM-ERROR` is not raised: a review is not merged text, and round 2 was never integrated.

### One precision note on my own record, so it is not corrupted in turn

`proposal-r3.md` §6 quotes "Round 2 recorded 129.5 s for the same 88 checks". That is correct: `output_verify_349_r2.txt` L122 reads `elapsed : 129.5s`. My `review-r2.md` L53 says "ALL PASS (119 s)", which denotes **my own round-2 re-run's** wall clock, not the recorded elapsed. Both numbers are right for what they denote; the proposal's comparison (129.5 recorded r2 vs 258.5 recorded r3 re-run) is the apples-to-apples one, and my re-run at 94.8 s on an idle machine confirms the variation is machine load, since every group is uniformly faster and the substantive diff is empty.

## Scope of what is established

**DERIVED within the declared class** (constant-θ₀ Darboux class, Euclidean section, weights `w>0`, ξ=1, dressing of degree at most two in y, the scalar reduction with the label index frozen at a fixed value, symbols with φ̂(0)=0, unweighted `L²(ℝ⁴,dy)`, `P_X = P_0 + εP_1 + ε²P_2` with `P_0 = Σ_l w_l ad²_{y^l}` as free part, and `D_vφ ≠ 0` for the chosen `v` where that statement is used):

- the exact Moyal truncation for `deg a ≤ 2` and its failure at cubic degree (S1);
- the translation identity `P_1φ_t = (P_1φ + tD_vφ)_t` **exactly**, with no inequality beyond the triangle inequality, and the falsity of the unshifted form precisely when `D_vφ` is non-constant (S2, Lemma A) — I re-verified the residual is exactly 0 symbolically on both an affine and a quadratic dressing;
- `P_1` unbounded on `L²` whenever `D_vφ ≠ 0`, at a rate linear in `t` (S2);
- `T_1φ_t = (T_1φ + tP_0⁻¹D_vφ)_t` as an `L²` identity, because `∫P_1φ = ∫D_vφ = 0` for **every** Schwartz φ (S3, Lemma B);
- `T_1` unbounded on the zero-mode subspace whenever `D_vφ ≠ 0`; `P_0φ_t = (P_0φ)_t`; `P_1` admits no finite relative bound (S3, Lemma C);
- `P_2φ_t = (P_2φ + tD_v^{(2)}φ + (t²/2)Q_vvφ)_t` with `D_v^{(2)}` affine-coefficient and `Q_vv` constant-coefficient (S3, Lemma D);
- the affine separation: `P_1` unbounded via `kᵀM_1k` **on the members with `M_1 ≠ 0`**, `T_1 = π_1/L` bounded, `P_2` constant-coefficient so `Q_vv ≡ 0`, and the criterion available (S4).

**Newly established this round, and DERIVED (not conditional):**
- `S = DaᵀW + WDa` is **identically symmetric** for every `Da` when `W` is diagonal, and `S = (WDa) + (WDa)ᵀ`;
- `{Da : S = 0}` is a **6-dimensional linear subspace** (the map has rank 10), contains `Da = 0`, is parametrised exactly by `Da = W⁻¹B` with `B` antisymmetric, on which `WDa = B` **is** antisymmetric, and meets the interior of the declared class (all four components nonconstant);
- on that subvariety `M_1 = 0` and the **raw-Moyal `P_1` is the zero differential operator** — verified at seven sampled members, at a **generic** symbolic member, and in general by the linearity of `P_1`'s coefficients in `Da` together with the rank-6 spanning of the six patterns;
- the conclusion is **weight-independent** for any positive diagonal `W`, verified on both the pack's `(1/2,1,3/2,2)` and my `(5/3,2,11/4,2/3)`;
- off the subvariety `S`, `M_1` and `P_1` are nonzero again, so the subvariety is proper and cuts the class in two.

**Bounded negative, unchanged in scope.** Within the class above, the analytic-perturbation relative-boundedness hypothesis is unavailable **for this decomposition**, and the operator-norm Neumann criterion fails for every `ε≠0` whenever `Q_vvφ ≠ 0`. **This closes nothing** (hard rule 3). The class of the no-go is exactly the declared class; it is not a statement about arbitrary dressings, norms, decompositions or topologies. Round 3 sharpens one hypothesis inside it and widens nothing.

**CONDITIONAL / not derived:** every statement beyond the affine subclass; the availability of `εS_1 + ε²S_2 < λ_min(K_w)`, which rests on the corpus at appH L4428–4440 and not on 349; the resolvent-series convergence beyond the affine subclass; the identification sub-problem; the Presentation-A algebra as an operator algebra; the reduced state and modular Hamiltonian of `def:rhoD`; extension of the centre beyond first order; any Lorentzian section; and **`ass:dictionary`, derived nowhere**.

**Status.** Problem A remains **Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.** No label, priority or completion classification is proposed or changed. The critical-path set is re-derived from the live sources: A, B, C, D1, E, F, G-derived, N required; H, I, J optional within their stated scopes.

**Relaxations that could still favour the infrared / full-GR derivation, ranked** (unchanged from round 2 L161–166; I name the hypothesis each relaxes without developing any as research). Round 3 does not move this ranking, but it sharpens item 6's caution:

1. **Bounded-geometry / weighted-norm symbol class** — appH L4473–4475 names and leaves open "a bounded-geometry hypothesis, symbols with bounded derivatives in weighted norms". Relaxes exactly the hypothesis Lemma C consumes. **Most promising**: the manuscript's own named relaxation, attacks the load-bearing hypothesis directly, and the payload explicitly leaves it open.
2. **Change the norm rather than the symbol class** — modulation-space / FBI-type norms or weights `(1+|y|)^{-s}`. Relaxes the space, not the coefficients. Lemma A's identity is norm-free, so this attacks only Lemma C and the Neumann criterion, not S2.
3. **A different free part, or no Neumann series** — Lemma C is scoped "for this decomposition". Treating the full `P_X` as free, or using a parametrix instead of a Neumann series, sidesteps the relative-bound hypothesis entirely.
4. **A weaker topology** — convergence sector-wise or in the strong operator topology is not killed by `‖εT_1 + ε²T_2‖ = ∞`. The payload's lines 75–76 already keep this honest.
5. **Route (a), independent of the no-go** — deriving `ass:dictionary` from the matrix model. Not a relaxation but the other branch of the Problem A item, and the highest-value target overall; per the 2026-11-20 derivation-first directive it outranks further edges on the dependent problem.
6. **Further restriction of the dressing class** — **least promising**, and round 3 is a caution against it in a new guise: the `M_1 = 0` subvariety shows that "restrict further" can remove the very conclusion being sought, since on 6 of the 16 dimensions of affine Jacobians `P_1 ≡ 0`.

Within-core routes could relax, without my originating them: the norm (2), the decomposition/free part (3), the topology (4), or the coefficient class (1).

## Recommended disposition

**ACCEPT. Integrate as-is.** Say so explicitly: **the text is ready for the integrator.** The integrator must splice `proposals/349-operator-side-link-state-clause/payload_src_349_r3.tex` (5,987 B, `d2157a94…`) and must **not** splice any round-1 or round-2 payload; the round-2 pins (`1578b8a6…`, `40aa39a6…`, `a554e2d2…`, 1,880,233 B) are superseded. Expected POST: `09101be1…`, 1,880,287 B, 11,912 CRLF, payload at lines 4492–4595, anchor at 4596.

The package is coherent and consequential for what it claims to be: one declared class, one set of translation identities, one witness family, one anchor, one hypothesis fix. No separation or consolidation is requested and the bundle size is appropriate. Round 3 discharges all three round-2 findings, each re-verified by me against the delivered bytes rather than accepted from the proposal's disposition table. The four new guards are installed the right way round (read back out of the edited generator and tested against the delivered bytes), the duplication guard still varies its span and still misses the fixed-length-8 variant on the historical 33-byte corruption, and the researcher's §9 records eight of its own defects with four admitted to having been caught by reading rather than by control — which is the discipline this chain needs after five gatekeeper-side record errors.

**Milestone triggers, against `MILESTONE.md` as written.** M1 no — round 3 derives no remaining step; Problem A stays OPEN, the state clause beyond the affine subclass is open, `ass:dictionary` derived nowhere. M2 no — nothing new is ruled out: the operator-norm Neumann criterion was already recorded as unavailable at appH L4472–4473, the bounded-geometry relaxation is explicitly left open, and the new mathematics is a counterexample to a sentence in an unintegrated draft. M3 no — no merged or accepted claim is shown wrong; the false sentence was never integrated, and appH L4469–4472 is premise-anchored on the quadratic witness and stands. M4 no — no status, priority or completion-classification change is proposed. M5 no — additive, no structural change to the core, no scope change making a critical-path dependency optional, and spacetime remains emergent throughout (every object is a symbol on the Euclidean section of the constant-θ₀ Darboux class; no claim about the fundamental status of the metric). "Routine items that are NOT milestones: … restatements with sharper scope" covers this round exactly.

**No stop condition fires.** Pre-flight is clean: `chapters/` committed and not dirty, branch `local/gpu` (not `main`), build passing (`rc=[0,0,0,0]`, 732 pages, 0 undefined references). `MAX_ROUNDS` is not reached and `PROGRESS: improving` keeps the budget open.

**No `LABEL-CHANGE-PROPOSED`** (the closer restates the ledger verbatim). **No `AUTHOR-DECISION`**. **No `PRIOR-CLAIM-ERROR`** (no merged or integrated claim is wrong). **No `SME-CONSULT`** (nothing in the verdict turns on a literature question; the payload cites nothing and both `\ref`s resolve). **No `RESEARCHER-DECISION`** — the researcher's D-R3-1 decline of my optional clause is ratified here, so no choice is left open. **No `BREAKTHROUGH`**: round 3 derives no new mathematics for the target, attaches a hypothesis its own pack already carried, and my standing BREAKTHROUGH definition excludes corrections and bounded no-go results. The author should nonetheless note, as rounds 1 and 2 did, that the operator-side link of the state clause is closed on one side by derivation rather than by measurement, and that the degenerate 6-dimensional set on which the separation fails is now identified rather than silently included.

## Corrected snippet

Three proposal-side corrections, **no new physics, no new assumption, no manuscript effect**. None is required for integration; all three are recorded so the frozen chain does not accumulate errors.

**(1) `review-r2.md` L220 — struck and replaced.** "longest new line is 76 characters" → the longest changed line is **79 B** in the LF payload source (line 89, up from 65 B), **80 B** in the CRLF spliced file; the file-wide maximum is 98 B (line 1) in both rounds.

**(2) `review-r2.md` L91 — struck and replaced.** "with the pack's own weights `\(w=(5/3,2,11/4,2/3)\)`" → "with the gatekeeper's own `indep4.py` weights `\(w=(5/3,2,11/4,2/3)\)` (`/tmp/gk349/indep4.py` L27); the pack's weights are `(1/2,1,3/2,2)` at `verify_349_r2.py` L221". The counterexample and its conclusion are unaffected and are now verified on both weight sets.

**(3) `review-r2.md` L222 — the optional descriptor is withdrawn.** It named `Daᵀw + w\,Da`, which is identically symmetric, so "antisymmetric" there is equivalent to "zero" and the clause was vacuous rather than informative. The correct skew object is `W\,Da`, which is what L89's finding text says. L89 stands.

**For `proposal-r3.md` (researcher-side, optional):**
- L190–192: "the payload carries `\ne0` exactly 2 times" → "the NEW block carries `\ne0` exactly 2 times (the payload carries 7: the 5 pre-existing plus these 2) and `\neq` 0 times".
- L293 (§2(a)): "The snippet's descriptor is **false** as written" → "The snippet's descriptor is **vacuous** as written: it is a true equivalence, but it names antisymmetry of an identically symmetric object, so it conveys nothing and invites the false inference that `S` can be skew"; and L298–300 "would put a false statement into the manuscript" → "would put a vacuous and misleading descriptor into the manuscript". Keep the round-1 MINOR-3 parallel only as a failure *class* (a snippet narrower or other than its finding), not as a failure of truth value.
- L704 (claim table, row 5): append to the evidence cell "; the universal form follows because `P_1`'s coefficients are homogeneous linear in `Da` on the affine subclass and the six patterns have rank 6, hence span the solution subspace (gatekeeper r3, independently re-derived)".

## What I require of the author

**Nothing that needs an author decision.** Five items are reported for the record, three of them corrections to my own frozen round-2 review:

1. **My round-2 review contains three errors this round surfaced, all in the researcher's favour, and I report rather than defend them.** (a) L220's "longest new line is 76 characters" is wrong; the figure is 79 B in the LF source (80 B in the CRLF spliced file), and 76 B is the *first* line of the NEW block. (b) L91 attributes to the pack weights that are my own `indep4.py` weights; the pack's are `(1/2,1,3/2,2)` at `verify_349_r2.py` L221. The counterexample survives and is now verified on both weight sets. (c) L222's optional descriptor named an identically symmetric object as capable of being antisymmetric, making the clause vacuous. Together with the four errors I reported at round-2 L243, that is **seven gatekeeper-side record errors across this chain**. None affects any integrated claim, so `PRIOR-CLAIM-ERROR` is not raised — but the pattern is worth the author's attention: my snippets and my attributions have been the least reliable artefact in this pipeline, twice in a way that would have put a false or vacuous statement into the manuscript had they been followed literally.
2. **The researcher's §7.2 is right in substance and incomplete in one respect.** The weights `(5/3,2,11/4,2/3)` are not unsourced: they are my own `indep1–indep4.py` weights at `/tmp/gk349/`, outside the repository, which is why a repo-wide grep cannot find them. The same fact falsifies the `D-R3-3` claim that `indep4.py` "cannot be re-run by the gatekeeper". I re-derived the counterexample independently instead, which is the stronger check.
3. **The researcher's §2(a) overstates by one word.** My optional descriptor was vacuous, not false. The decline is still right, and the corrected wording it records (naming `W\,Da`) is still the right form if the author ever wants the clause.
4. **Two MINORs I raise carry no required action** (MINOR 3, the mis-stated `\ne0` subject; MINOR 4, the evidence cell narrower than its claim). Both are proposal-side, both have zero manuscript effect, and the universal statement MINOR 4 concerns is true and now established by me. I do not require another round.
5. **Two pre-existing corpus items remain open and are not this package's to fix:** the appH L4464–4468 composition-symbol gap (status "mitigated, not closed", out of scope per the dispatch) and the appH L4429 ν/k notation drift. appH L4469–4472 needs **no** correction — I re-read it specifically because it is the nearest merged text to MAJOR 1's defect class, and its unboundedness conclusion is premise-anchored on the quadratic witness.
