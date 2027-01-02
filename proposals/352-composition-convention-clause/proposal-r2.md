# Proposal 352-composition-convention-clause, round 2

Gatekeeper input: `proposals/352-composition-convention-clause/review-r1.md` L1 - "VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: PRIOR-CLAIM-ERROR, RESEARCHER-DECISION | PROGRESS: first | OPEN: 0/3"

This file is a new round. `proposal-r1.md` (57867 B, sha1 `13c69261580b3d2c69c761fc68f43442571efeb4`) and `review-r1.md` (42590 B, sha1 `6e1f29b1e15d78a100436b309b4c58e1723a9583`) are untouched.

## Result

Round 2 delivers the two payload-text repairs the gatekeeper required and the six record corrections, and it adds one new derivation that the round-1 package did not have.

**Established (new in round 2).** The corrected composition statement at site 1 is now supported by a *rule-free* derivation. Define the operator

```latex
\mathcal M[\sigma](y,k) \;:=\; \bigl(P_0[\sigma(y,k)\,e^{\mathrm i k\cdot y}]\bigr)\,e^{-\mathrm i k\cdot y},
```

applied by direct operator composition, with **no composition rule invoked and no quantization named**. Then, for the corpus `P_0`, `P_1`:

- `\mathcal M[1] = L(k)` (check R0a), matching the corpus's own `L(k)` at `chapters/appH-microscopic-proofs.tex` L4214 - "\(L(k)=\sum_lp_l^2=k^{T}K_wk\), \(K_w=\theta_0^{T}w\theta_0\), reproducing the";
- `\mathcal M[y_0] - L\,y_0 = -2\mathrm i k_0` (check R0c), so `\mathcal M` is not multiplication by `L`;
- on symbols of `y`-degree `\le 1` the matching matrix is `5\times5` with `\det = L(k)^5`, nonzero for `k \ne 0`, so the solution `\sigma_T` of `\mathcal M[\sigma_T] = \sigma_{P_1}` is **unique** (check R1);
- that unique solution **is** `\sigma_{P_1}/L-\mathrm i\,\nabla_k(1/L)\cdot\nabla_y\sigma_{P_1}`, exactly, at all 10 (weight, `\kappa`) configurations (checks R2, R4);
- the `y`-derivatives therefore **do** fall on `\sigma_{P_1}`, and the `k`-derivatives **do** fall on `1/L` (checks S3a, S2).

This is the positive control the dispatch asked for: a test that **fails on the round-1 wording and passes on the round-2 wording**. Check S1 asserts that the literal reading of the rejected clause gives the pointwise product, and that product does **not** solve the rule-free equation; check S1c asserts the rule-free solution does. Neither direction is vacuous: R2d proves the S1 residual is not the correction itself but differs from it by a factor of `L`.

**Established.** The scoped unboundedness statement is true on its whole asserted domain, and the round-1 statement is false on a set the round-1 quantifier includes. `\nabla_y\sigma_{P_1} = (-4k_1^2,0,0,0)` at the corpus witness (check T1, matching the gatekeeper's independent measurement), which vanishes identically on `{k_1 = 0}`. At `k = (2/5, 0, -3/4, 1)` one has `L = 557/200 \ne 0` and `y`-degree `0`, so the round-1 phrase "at fixed `k\ne0`" covers a point where it is false (checks T2, T3, T4, T6). The round-2 clause "unbounded in `y` wherever `\nabla_y\sigma_{P_1}\ne0`" is verified on 16 on-hyperplane and 48 off-hyperplane configurations with 0 violations (check T5), with a teeth control on the affine subclass (T5c) and an exclusion of the `k=0` degeneracy (T6c).

**Struck.** The round-1 claim that the implemented one-sided rule "is not associative" is withdrawn (MINOR-2). My own re-test finds no counterexample in the exact regime: 125 monomial triples and 60 low-degree random triples, each re-tested from `nmax=3` to `nmax=5`, 0 violations and 0 survivors (check U1), with a control catching 4/4 on a deliberately non-associative operation (U1c). Truncation validity is now stated as an explicit scope condition rather than left implicit.

**Two corrections to the review's own stated reasons.** MINOR-3's cause is not the CRLF pairs (a CRLF pair is 2 bytes and 2 decoded characters, so it cannot open a gap); it is 3 non-ASCII characters. MINOR-4's 130 and round 1's 215 are both correct and measure different predicates; round 1's 102 is wrong under either. Neither correction changes a substantive claim.

**Not established, and not claimed.** Nothing here closes any problem. No status, priority or completion label is changed or proposed. The corrected text is a correction to the *reason* given in two merged sentences; it does not derive the Problem~A target, and it does not touch the concentration step at `chapters/appH-microscopic-proofs.tex` L4639 - "in \(t\). This is the concentration step, derived rather than measured."

## Target and status

The package targets already-merged text inside the Problem~A ledger section of the problem-ledger appendix. Its current status, read from the tree on this task:

`chapters/appH-microscopic-proofs.tex` L16 - "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label."

`chapters/appH-microscopic-proofs.tex` L17 - "Completion: PROGRAMME CONDITIONAL. The target is the Problem~A item"

**Original target** (Chapter 17 / problem-ledger): Assumption~\ref{ass:dictionary} derived, or the chains of the other critical-path problems re-derived without invoking it. **This package does not address that target.** It is a `PRIOR-CLAIM-ERROR` correction: a false *reason* attached to a correct displayed formula, at two sites in a critical-path chain.

**Classification: PROGRAMME-CONDITIONAL.** The package is text correction plus verification. It derives no new step toward the matrix-derived label, discharges no dependency, and changes no label. The two sites it repairs sit inside a chain whose completion remains open.

**Dependencies.** None upstream. The repair is local to the two sentences and to the vocabulary the surrounding paragraph already uses; it introduces no new assumption, no new notation beyond what the existing display at `chapters/appH-microscopic-proofs.tex` L4465 - "\(\sigma_{P_1}(y,k)=e^{-\mathrm ik\cdot y}P_1e^{\mathrm ik\cdot y}\) is" already uses, and no new convention name.

**Discrepancy flagged.** None found between Chapter 17 and the problem-ledger appendix on this target. The ledger labels quoted above are the ones in the tree.

## Source reading

**Digest + targeted reads.** Not a full scan.

- `scripts/make_digest.py --check` prints `DIGEST CURRENT`. On this permanently-dirty tree that is not evidence of freshness, so the load-bearing pins were re-hashed directly instead: `chapters/appH-microscopic-proofs.tex` is 1885536 B, sha1 `5e68dd9d80bbf9fbd7120147bc2b0f86c6f0af56`, 12013 CRLF, 0 bare LF, no BOM.
- Read in full: `review-r1.md` (the dispatch target), `proposal-r1.md`, both round-1 payload sources, both round-2 payload sources, `gen_352_r2.py`, `cert_352_r2.py`, `verify_352_r2.py`, and the four round-2 output records.
- Targeted reads of every passage cited or edited below, each confirmed by search to occur once at the cited line.
- Corpus-wide counts (vocabulary, `\nabla`, convention names) were recomputed mechanically by `survey_352_r1.py` over all 30 `chapters/*.tex` files; that is a count, not a reading.

**Protocol 3(a) full-scan debt: UNDISHARGED, and nothing in this package assumes otherwise.**

`reports/ledger.md` L11379 - "Protocol 3(a) literal full-scan debt remains pinned at ordinal 238 and UNDISCHARGED; the next boundary is 248, so ordinal 247 is NOT a boundary and one more integration reaches it."

`proposals/352-composition-convention-clause/review-r1.md` L19 - "My ACCEPT below is a verdict on the mathematics of this package and is not a waiver, and it is not a full scan."

I re-verified the quoted ledger line at its current location rather than taking it on report. The counters line has since moved and now reads:

`reports/ledger.md` L11422 - "Counters: accepted=17, UNCHANGED."

**Consequence, stated plainly.** Integrating this package consumes ordinal 248, which is a protocol 3(a) boundary. Integration therefore requires either (i) a dedicated full-scan chain discharging the debt first, or (ii) an explicit author waiver of 3(a) for this item. A gatekeeper review is neither. If neither happens, the integration is out of protocol and should be recorded as such rather than presented as clean. I have written nothing that presumes the scan was done.

## Research and reasoning

### MAJOR-1: the false clause, and why the repair is true

The round-1 payload said, at site 1, that "under the standard rule the derivatives fall on `1/L` and not on `\sigma_{P_1}`". Three defects, all confirmed by the gatekeeper at `proposals/352-composition-convention-clause/review-r1.md` L137 - "**Reason.** Three separate defects."

(i) *False.* Under the rule the payload's own display comes from, the composition symbol is `\sum_\alpha (1/\alpha!)(\partial_k^\alpha a)(D_y^\alpha b)` with `a = 1/L`, `b = \sigma_{P_1}`. The `k`-derivatives fall on `1/L` **and** the `y`-derivatives fall on `\sigma_{P_1}`.

(ii) *Self-contradictory.* Taken literally the clause says the `y`-derivatives vanish, which would make the composition pointwise - and the display two lines below contains `\nabla_y\sigma_{P_1}`, so the paragraph contradicts itself.

(iii) *Presupposed convention.* "the standard rule" carries a definite article while the package's own Task 1 establishes that none exists:

`proposals/352-composition-convention-clause/proposal-r1.md` L459 - "The corpus states no pseudodifferential composition convention anywhere"

Recomputed this round over all 30 files: `Kohn` 0, `Nirenberg` 0, `Kohn-Nirenberg` 0, `anti-Weyl` 0, `standard symbol` 1, `the standard rule` 0 (check V4). Meanwhile the corpus does name a competing convention elsewhere in the same file:

`chapters/appH-microscopic-proofs.tex` L4164 - "\(\sigma^\mu=y^\mu+\epsilon a^\mu\) in the Weyl calculus of the constant block"

Under the Weyl rule the correction is exactly half, so a reader who takes "the standard rule" to mean the calculus the book names would compute a different number and find the display wrong by a factor of 2.

**Why I did not simply adopt the reviewer's sentence.** A repaired sentence whose truth I had only asserted by citing the reviewer is not a repair. So I derived the corrected statement from scratch, without any rule.

*The rule-free route.* `\mathcal M` above is `P_0` conjugated by the plane wave `e^{\mathrm i k\cdot y}`, read off the corpus's own definition of the symbol, quoted above under Target and status. It involves no product rule, no ordering convention, and no name. On `y`-degree `\le 1` symbols - exactly the class `\sigma_{P_1}` belongs to, since the corpus says it "is exactly of degree one in `y`" - `\mathcal M` acts linearly on the five coefficients `(1, y_0, y_1, y_2, y_3)`, and the matching matrix has determinant `L(k)^5`. Checks R0a, R0b, R0c, R1 verify the three structural facts and the nondegeneracy symbolically. Given `k \ne 0` the solution is unique, and R2 verifies symbolically that it equals the payload's display, with R4 repeating the verification at 10 (weight, `\kappa`) configurations.

*The two halves, separately controlled.* The `k`-derivative half is check S3a: the correction is homogeneous of `k`-degree `-1`, i.e. built from `\nabla_k(1/L)`. The `y`-derivative half is check S2: perturbing `\sigma_{P_1} \mapsto \sigma_{P_1} + c\,y_0` shifts the composition symbol by `c\,y_0/L-\mathrm i\,c\,\partial_{k_0}(1/L)`, which is not the pointwise shift `c\,y_0/L` (control S2c) and introduces no `y`-dependence beyond `c\,y_0/L` (control S2d), so the correction stays `y`-independent at every perturbation. Check S3b is the complement: on the affine subclass, where `\sigma_{P_1}` has `y`-degree 0, the correction vanishes identically - so the `\nabla_y` dependence is real and not an artifact of the witness.

*What the repair says.* `proposals/352-composition-convention-clause/review-r1.md` L221 - "have the pointwise symbol: in the rule for the symbol defined above, the". The rule is identified by the paragraph's own preceding definition, not by a name. No convention is named, so defect (iii) is removed by construction rather than by choice of article.

*Decisions on the naming option.* The review records at L254 that the minimal accurate naming would be "the Kohn-Nirenberg rule", and explicitly does not choose. I take the unnamed version. Reasons: it is the smallest text that makes the stated reason true; it introduces no notation the corpus has not fixed, which keeps the package out of `STRUCTURAL` scope and out of a mandatory 3(c) full scan; and the rule-free derivation above makes the unnamed phrasing *more* than adequate, since the displayed formula is now justified without any rule at all. Rejected alternative: naming the rule. It would be accurate - conjugation-on-1 is the KN symbol at all four `\kappa`, which the gatekeeper verified independently - but it is a notation-scope statement about the corpus, and by the package's own argument at `proposals/352-composition-convention-clause/proposal-r1.md` L856 - "corresponding rule. Cost: introduces a convention the corpus has not fixed, which is a scope" that belongs to the author and the fundamentality agent, not to a researcher wording choice.

### MAJOR-2: the unscoped unboundedness

The round-1 payload closed with "The symbol is still an unbounded polynomial in `y` at fixed `k\ne0`." The gatekeeper's reason, at `proposals/352-composition-convention-clause/review-r1.md` L147 - "**Reason.** The composition symbol's y-gradient is" - is that the composition symbol's `y`-gradient is `\nabla_y\sigma_{P_1}/L`, because the correction is `y`-independent, and that gradient vanishes identically on `{k_1 = 0}`.

I reproduced the gradient independently: `\nabla_y\sigma_{P_1} = (-4k_1^2, 0, 0, 0)` at the corpus witness (check T1), agreeing with the gatekeeper's measurement. The hyperplane minus the origin is a 3-dimensional set of nonzero `k`. At the concrete point `k = (2/5, 0, -3/4, 1)` the symbol `L` equals `557/200 \ne 0` (check T6) while the composition symbol has `y`-degree 0 (checks T2, T3). Check T4 is the explicit control that the round-1 clause is false there.

The repair scopes the claim to where it holds: `proposals/352-composition-convention-clause/review-r1.md` L235 - "The symbol is still a polynomial of degree one in \(y\), hence unbounded in". The scoped statement is then verified on its **whole** asserted domain, not sampled: check T5 tests all 16 (weight, label) configurations on `{k_1 = 0}` - requiring `y`-constancy - and all 48 (weight, label, `k`) configurations off it - requiring `y`-degree exactly 1 with a nonzero `y`-gradient. 0 violations. Two controls keep T5 from passing vacuously: T5c applies the same degree predicate to the affine subclass and reports a violation, and T6c records that at `k=0` the symbol `L` vanishes, which is why the origin is excluded rather than papered over.

**What is not claimed.** The degree statement is a statement about the composition symbol of `P_0^{-1}P_1` under the rule the paragraph's own definition fixes. It is not a statement about the Weyl calculus the corpus names elsewhere in the same file, quoted above under MAJOR-1, where the correction is half as large. And the load-bearing unboundedness in the surrounding argument is the concentration step, quoted in the Result section, which this package does not touch.

### MINOR-1: stale record in the round-1 script docstring

`proposals/352-composition-convention-clause/review-r1.md` L161 - "still record the bridge as unresolved." Fixed. The docstring of `verify_352_r1.py` now records that the Kohn-Nirenberg-to-Weyl bridge is resolved at `c''/4` and decided by `verify_352_r1_bridge.py`, while keeping the genuinely unresolved items unresolved. Pre-edit bytes preserved as `verify_352_r1_r1orig.py` (19942 B, sha1 `85bbe9c3149e459d058bbf1f42f55c4f7000bd6b`); the patched file is `verify_352_r1.py` (20834 B, sha1 `d62423d713f850e1050caee8f370db086c8edf03`). The bridge remains resolved-but-not-load-bearing: `\nabla_y^2\sigma_{P_1} = 0`, so the second-order coefficient never enters.

### MINOR-2: the associativity claim is struck

The round-1 assertion is quoted by the gatekeeper at:

`proposals/352-composition-convention-clause/review-r1.md` L165 - "a standard quantization: it is not KN, not Weyl, not anti-KN, and it is not associative in the"

and it sits in the round-1 proposal at:

`proposals/352-composition-convention-clause/proposal-r1.md` L279 - "a standard quantization: it is not KN, not Weyl, not anti-KN, and it is not associative in the"

The gatekeeper's re-test found 1547 structured plus 4508 random one-dimensional triples at orders 8 and 10, all associative, zero counterexamples, and asked me to strike the clause or supply a proof.

I struck it, and re-tested my own implementation rather than only accepting the reviewer's. The result is check U1 with the following scope discipline:

| class | triples | regime | `nmax=3` | survives to `nmax=5` | claim read off |
|---|---|---|---|---|---|
| P monomials, total degree `\le 2` | 125 | exact | 0 violations | 0 | **asserted**: no counterexample found |
| Q random, total degree `\le 2` | 60 | exact | 0 violations | 0 | **asserted**: no counterexample found |
| X random, total degree `\le 4` | 16 | inexact at `nmax=3` | 0 violations | 0 | **reported, not asserted** |
| R corpus pair `(1/L, \sigma_{P_1})` | 6 | inexact, no re-test | 0 violations | n/a | **disclosed, no claim either way** |

The reason class X and class R carry no claim is *truncation validity*, which round 1 left implicit. The implemented one-sided rule is a series truncated at `nmax`. For operands on which it terminates - low-degree polynomials - the truncated answer **is** the rule's answer, so a violation found there is real and a clean result there is meaningful. For `1/L`, which is rational in `k`, the series does not terminate: the `nmax=3` answer is the truncated rule's, not the rule's, and neither a violation nor a clean result licenses a claim. Class X exists precisely to show that a single-order test can manufacture a counterexample. The disclosure is printed by the script itself, not only by this document.

Control U1c: the same lhs-rhs test applied to a deliberately non-associative bilinear operation catches 4/4 probe triples, so U1 passing is not a vacuous pass.

The main claim - that the implemented rule is not a standard quantization - is independent of associativity and stands on checks D1, S3a, S3b and the round-1 groups A-G.

### MINOR-3: bytes vs characters, with a correction to the stated cause

`proposals/352-composition-convention-clause/review-r1.md` L169 - "The on-disk total is 2326232 bytes against the reported 2326226, a six-character gap from 22190 CRLF pairs counted as one character each."

The numbers are confirmed and the label was wrong: `survey_352_r1.py` summed `len(t)` over UTF-8-decoded text, which is a character count, under a label saying bytes. Fixed by counting both and labelling both.

**The stated cause is not correct, and I record the measurement instead.** A CRLF pair is 2 bytes on disk and 2 characters after decoding, so counting 22190 CRLF pairs as one character each cannot produce a 6-byte gap - it would produce a 22190-character gap. The measured cause is 3 non-ASCII characters, each stored in 3-byte UTF-8 and decoded as 1 character, so each opens a 2-byte gap: `3 \times 2 = 6`. The three are:

`chapters/appH-microscopic-proofs.tex` L11199 - "\emph{Variational rigidity of the frame-averaged decoupling locus.}"

`chapters/ch05-lorentz-decomposition.tex` L360 - "“2” is only a metric-sector target."

The appH line carries U+2014; the ch05 line carries U+201C and U+201D. Check V1 prints all three with their code points. Pre-edit bytes preserved as `survey_352_r1_r1orig.py` (3413 B, sha1 `9944a7fb0602a977b1983f6b2199298cd14fa7d7`); current `survey_352_r1.py` is 4414 B, sha1 `ce190ee3dec3f90c9546efa7e6fd92e9f2ef8cde`.

### MINOR-4: the `\nabla` count, reconciled

`proposals/352-composition-convention-clause/proposal-r1.md` L791 - "tokens against the corpus and passes, and `\nabla` itself has 102 hits with `\nabla_y` used at" records 102. That number is wrong and is corrected.

**Both published numbers are right; they measure different predicates.** Python's `\b` treats the underscore as a word character, so the word-boundary regex `\nabla\b` misses every `\nabla_...` occurrence. Measured this round (check V2): substring 215 (145 in `appH`), word-boundary 130, `\nabla_` 85, letter-lookahead 215. The identity `215 - 130 = 85` is asserted by the script, so the reconciliation is checkable rather than asserted. The gatekeeper's 130 is the word-boundary count; round 1's 102 matches neither.

The substantive parts of D6 are unaffected and are what matter: `\nabla_k` has **0** prior hits under either predicate, and `\nabla_y` has 1, at `chapters/appH-microscopic-proofs.tex` L3971 - "\[\partial_\epsilon[\eta(\sigma_\epsilon(y))]=V_\epsilon\cdot\nabla_y[\eta(\sigma_\epsilon(y))]\]". Check V3 asserts both.

### MINOR-5: the baseline artifact

`proposals/352-composition-convention-clause/review-r1.md` L177 - "The proposal asserts at L462 a baseline with identical numbers but ships neither the command nor the output." Shipped. `cert_352_r2.py` now has a `baseline` mode (empty `replacements`), and its output is `output_cert_352_r2_baseline.txt` (970 B). Baseline: `Overfull hbox: total 1, > 2.0pt 0, max 0.245pt`, `734 pages, 5073834 bytes`, probe `every Moyal correction vanishes` present 1 time, and the script asserts that phrase is **absent** from the spliced bytes - a two-sided probe leg, so the baseline cannot pass by the same route as the splice.

**Disclosed limitation.** `scripts/payload_kit.py` injects the `git diff --check` control only when `replacements` is non-empty, so baseline mode carries no git-diff control. The splice mode does carry one and its control fired (rc=2). The baseline's purpose is the overfull and page-count comparison, which it supplies.

### MINOR-6: the pairing distinction

`proposals/352-composition-convention-clause/review-r1.md` L181 - "Group D's one-sided rule contracts with `θ_0` while group H's antisymmetrized product uses the δ pairing." Recorded explicitly in the pack, because a reader comparing D1 with H3 would otherwise think they share a pairing. Group D's `moyal_ps` contracts derivative indices with `theta_0`; group H's `moyal_anti` pairs the same index with the **Kronecker delta**. They are different bilinear maps. The conclusions are pairing-independent, and the important ones were verified both ways: D1's assertion is pairing-free, D1c is `\theta_0`-specific, and D1e uses no `\theta`. Notes added to the docstrings of `moyal_ps` in `verify_352_r1.py` and `moyal_anti` in `verify_352_r1_weyl.py`. Pre-edit bytes of the latter preserved as `verify_352_r1_weyl_r1orig.py` (22948 B, sha1 `3fa877737d80bd75c9dfea526d769cd34d58ee60`), recovered by reversing the patch and verified against the recorded sha1.

### MAJOR-3: record correction, no payload change

The coordinator confirmed this is a record correction, not a payload change, so no action is taken here. For the record: the 351 gatekeeper's M4 snippet is unsound as literally written, and the correction should be issued independently of this package's integration, since the 351 review is a separate gatekeeper output and its snippet is a live integration hazard.

### The one-word deviation, reverted

I had written "in the **composition** rule for the symbol defined above" where the review prescribes "in the rule for the symbol defined above". I reverted to the reviewer's verbatim text and re-ran everything. Deviating from a reviewer's prescribed repair creates a new adjudication item for no mathematical gain: the rule is already identified by the paragraph's own preceding definition, so the word "composition" adds nothing load-bearing. Verified programmatically at the end of the round: review site-1 clause verbatim **True**, review MAJOR-2 clause verbatim **True**, site-2 MAJOR-1 sentence verbatim **True**, and the string `composition rule` **not** present in either payload source.

## Claim classification

| # | Claim | Class | Support |
|---|---|---|---|
| 1 | `\mathcal M[1] = L(k)` for the corpus `P_0` | established identity | R0a, symbolic; corpus `L(k)` at appH L4214 |
| 2 | The `5\times5` matching matrix has `\det = L^5`, so `\sigma_T` is unique on `y`-degree `\le 1` | established identity | R1, symbolic |
| 3 | The unique rule-free solution equals `\sigma_{P_1}/L-\mathrm i\,\nabla_k(1/L)\cdot\nabla_y\sigma_{P_1}` | established identity | R2, R4 (10 configurations), symbolic |
| 4 | The `k`-derivatives fall on `1/L` | established identity | S3a (`k`-homogeneity `-1`) |
| 5 | The `y`-derivatives fall on `\sigma_{P_1}` | established identity | S2 perturbation; S1 refutation of the pointwise reading |
| 6 | `\nabla_y\sigma_{P_1} = (-4k_1^2,0,0,0)` at the corpus witness | established identity | T1; independently measured by the gatekeeper |
| 7 | The round-1 unboundedness clause is false at some nonzero `k` | established counterexample | T2, T3, T4, T6 at `k=(2/5,0,-3/4,1)`, `L=557/200` |
| 8 | The round-2 scoped clause holds on its whole asserted domain | established, over the tested configurations | T5 (64 configurations, 0 violations), T5c, T6c |
| 9 | The corpus fixes no composition convention | established as a **corpus fact** | exhaustive count over 30 files (V4). Not a theorem about pseudodifferential analysis |
| 10 | The one-sided rule is associative | **struck**; no claim either way | U1 finds no counterexample in the exact regime; U1c has teeth. Classes X and R carry no claim (truncation validity) |
| 11 | The one-sided rule is not a standard quantization | established | D1, S3a, S3b, round-1 groups A-G; independent of 10 |
| 12 | The corrected text compiles and adds no Overfull hbox above 2pt | established **by out-of-repo certificate only** | `CERT_352_R2_SPLICE: PASS`, max 0.245pt; baseline identical. **Conditional on the integrator running `scripts/build_check.py`** |
| 13 | The KN-to-Weyl bridge at `c''/4` | established, not load-bearing | `verify_352_r1_bridge.py`, 13/0; `\nabla_y^2\sigma_{P_1}=0` |
| 14 | The Problem~A target is achieved | **not claimed** | - |

## Proposed changes

One manuscript file changes. Two sites, both in `chapters/appH-microscopic-proofs.tex`. No other file in `chapters/`, `bib/`, `figs/` or the tracked PDF is touched. No `\ref` is added, so no new label is introduced and no duplicate label is possible.

### Site 1 - the block to be replaced

**Anchor, quoted boundary.** The block occurs exactly once in PRE. Its first line is:

`chapters/appH-microscopic-proofs.tex` L4466 - "exactly of degree one in \(y\), and the composition \(P_0^{-1}P_1\) has the"

and it is bounded on the left by the tail of the preceding line and on the right by the remainder of its last line.

Replaced (PRE lines 4466-4469, 256 B):

```latex
exactly of degree one in \(y\), and the composition \(P_0^{-1}P_1\) has the
pointwise symbol \(\sigma_{P_1}/L\), because \(1/L\) is \(y\)-independent and
every Moyal correction vanishes: the symbol is an unbounded polynomial
in \(y\) at fixed \(k\ne0\).
```

Kept unchanged: `chapters/appH-microscopic-proofs.tex` L4465 - "\(\sigma_{P_1}(y,k)=e^{-\mathrm ik\cdot y}P_1e^{\mathrm ik\cdot y}\) is" (left join, verified), and the remainder of L4469 " For a sequence \(\phi_n\) of" (right join, verified), together with the display and everything after it.

Inserted (`payload_src_r2.tex`, 733 B, 11 CRLF, no trailing newline):

```latex
exactly of degree one in \(y\). The symbol of \(P_0^{-1}\) is \(1/L(k)\),
which is \(y\)-independent but \(k\)-dependent, so the composition does not
have the pointwise symbol: in the rule for the symbol defined above, the
\(k\)-derivatives fall on \(1/L\) and the \(y\)-derivatives on
\(\sigma_{P_1}\). Its standard symbol is
\[
  \sigma_{P_1}/L-\mathrm i\,\nabla_k(1/L)\cdot\nabla_y\sigma_{P_1},
\]
truncating at first order because \(\sigma_{P_1}\) has degree one in \(y\). The
correction is nonzero and \(y\)-independent, so \(1/L\) being \(y\)-independent
does not make the composition pointwise. The symbol is still a polynomial of
degree one in \(y\), hence unbounded in \(y\) wherever \(\nabla_y\sigma_{P_1}\ne0\).
```

The displayed formula is **unchanged from round 1** and unchanged from the manuscript's existing intent; the repair is prose only.

### Site 2 - the block to be replaced

**Anchor, quoted boundary.** Bounded on the left by:

`chapters/appH-microscopic-proofs.tex` L4641 - "Third, the obstruction sits on the composition, not on \(P_1\) alone. The"

and on the right by the remainder of the fourth replaced line, " Hence \(T_1=P_0^{-1}P_1\) obeys". Both joins verified. Its first line is:

`chapters/appH-microscopic-proofs.tex` L4642 - "symbol of \(P_0^{-1}\) is \(1/L(k)\), which is \(y\)-independent, so every term"

Replaced (PRE lines 4642-4645, 279 B):

```latex
symbol of \(P_0^{-1}\) is \(1/L(k)\), which is \(y\)-independent, so every term
of the composition beyond the pointwise product \(\sigma_{P_1}/L\) carries a
\(y\)-derivative of \(1/L\) and vanishes; \(P_0^{-1}\) is therefore a Fourier
multiplier and commutes with translation.
```

Inserted (`payload_src_r2_site2.tex`, 367 B, 5 CRLF, no trailing newline):

```latex
symbol of \(P_0^{-1}\) is \(1/L(k)\), which is \(y\)-independent. That does not
make the composition pointwise: the \(k\)-derivatives fall on \(1/L\) and the
\(y\)-derivatives on \(\sigma_{P_1}\), so the correction is nonzero but
\(y\)-independent.
\(P_0^{-1}\) is a Fourier multiplier because \(P_0\) has constant coefficients,
and it commutes with translation.
```

The round-1 site-2 text was a non-sequitur: it justified "Fourier multiplier" by a vanishing correction. The round-2 text grounds it on constant coefficients, which is the actual reason, and separately states that `y`-independence of `1/L` does not make the composition pointwise.

### Byte accounting

```
PRE   sha1 5e68dd9d80bbf9fbd7120147bc2b0f86c6f0af56  1885536 B  12013 CRLF
INS1  sha1 5dc113b5e16a2a6b41f6d4faeefa4005897e1ea7  733 B   (site 1, appH L4466-4469)
INS2  sha1 6e693099b53bf445859d12754eff3936a8354da0  367 B   (site 2, appH L4642-4645)
POST  sha1 2facdcda4aeea6198a92bbae25f39228d3232d27  1886101 B  12023 CRLF
delta = +565 B   (= 1100 B inserted - 535 B removed)
site 1 PRE line 4466 -> POST line 4466
site 2 PRE line 4642 -> POST line 4650
```

Both payload sources are CRLF, UTF-8 without BOM, with no trailing newline; both were regenerated and re-normalized this round. POST has 0 bare LF and no trailing whitespace.

### Stale passages elsewhere

The associativity assertion and the `\nabla` count of 102 in the round-1 proposal are now superseded by this file. `proposal-r1.md` is **not edited** - it is the round-1 record and stays intact. The integrator must not import the round-1 payload sources `payload_src_r1.tex` or `payload_src_r1_site2.tex`; only `payload_src_r2.tex` and `payload_src_r2_site2.tex` are live.

### Right-margin discipline

No inline formula in either payload exceeds the surrounding line style; the longest inserted line is 84 characters (`degree one in \(y\), hence unbounded in \(y\) wherever \(\nabla_y\sigma_{P_1}\ne0\).`). The compile certificate reports `Overfull hbox: total 1, > 2.0pt 0, max 0.245pt` for the spliced tree and the **identical** numbers for the unmodified baseline, so the payload adds no overfull box at all. The single baseline box is pre-existing.

## Verification scripts

All paths are relative to `proposals/352-composition-convention-clause/`. Every run below was executed under `scripts/run_capped.py` with the stated cap. No run is left non-terminating and no background work is live.

| script | what it checks | checks | failures | cap | wall |
|---|---|---|---|---|---|
| `gen_352_r2.py` | payload guards, escape-eating, anchors, splice, byte accounting | 49 OK / 0 FAIL, 38 `CTRL-FIRED` | 0 | 280 s | 0.3 s |
| `cert_352_r2.py splice` | out-of-repo compile of the spliced file, probe leg, git-diff leg with fired control | `CERT PASS` | 0 | 560 s | 20.8 s |
| `cert_352_r2.py baseline` | out-of-repo compile of the **unmodified** tree, two-sided probe leg | `CERT PASS` | 0 | 560 s | 20.8 s |
| `verify_352_r2.py` | groups R, S, T, U, V (round-2 mathematics and counts) | 51 | 0 | 560 s | 32.3 s |
| `verify_352_r1.py` | round-1 groups A-G, re-run after the MINOR-1 and MINOR-6 edits | 100 | 0 | 560 s | 13.3 s |
| `verify_352_r1_weyl.py` | round-1 Weyl/antisymmetrized groups, re-run after MINOR-6 | 77 | 0 | 560 s | 1.8 s |
| `verify_352_r1_bridge.py` | the KN-to-Weyl bridge at `c''/4` | 13 | 0 | 560 s | 0.8 s |
| `patch_352_r2_pairs.py` re-run | the 11 citation repairs are already in place; shaped == parsed on every line; teeth control fires | 2 OK + 1 CTRL | 0 | 120 s | 0.2 s |
| `patch_352_r2_pairs_roundtrip.py` | the 11 repairs are exactly reversible and reproduce both recorded hashes | 3 OK | 0 | 120 s | 0.2 s |
| `verify_352_r2_docchain.py` | all four document patches reverse to the first draft and re-apply byte-for-byte; pins no digest of the proposal itself | 7 OK + 1 CTRL | 0 | 200 s | 0.2 s |
| `recover_352_r2_pairs_v1.py` | recovers the original 14895 B bytes of `patch_352_r2_pairs.py` from the session transcript; the 14893 B version was written by a byte patch and appears in no Write record, so this run reports 1 HIT and 1 MISS and exits rc=2 by design | 1 HIT, 1 MISS | 0 | 200 s | 0.3 s |
| `recover_352_r2_pairs_v1b.py` | reconstructs the 14893 B version deterministically and asserts its recorded hash | 2 OK | 0 | 120 s | 0.2 s |
| `fix_352_r2_table_counts.py` | corrects three check-count cells at the source and cross-checks every count cell in the two recording patches against its saved output | 5 OK, 3 skipped | 0 | 120 s | 0.2 s |
| `reverse_352_r2_last.py`, `revert_352_r2_chain_note.py` | tooling that reverses an applied document patch against a pinned digest, so a patch can be corrected and re-applied without leaving a stale statement | n/a, tooling | n/a | 120 s | 0.2 s |

**Total: 241 checks, 0 failures.**

### Positive controls that fail on the old wording and pass on the new

The dispatch required one per revision. Each is a control whose *condition is the rejected statement*, so it fires only if the old wording were still in force.

- **MAJOR-1, generator level.** `gen_352_r2.py` carries `FORBID` patterns `under the standard rule`, `and not on`, and `at fixed \(k\ne0\)`. Each is run against the **actual round-1 payload files**, not a synthetic string, and each is asserted to fire; 38 `CTRL-FIRED` lines are printed. A `REQUIRE` pattern per site asserts the new clause is present. If the round-1 wording were spliced, the run would `FAIL`.
- **MAJOR-1, mathematical level.** Check S1: the literal reading of the rejected clause gives the pointwise product, and `M[pointwise] - sigma_{P_1}` is `16\mathrm i k_0k_1^2/(2k_0^2+k_1^2+4k_2^2+3k_3^2)`, nonzero. Control S1c: the rule-free solution *does* solve, so S1 is not vacuous. Control R2d: the residual is not the correction (they differ by a factor of `L`), so R2c tests the equation rather than restating the formula.
- **MAJOR-2, mathematical level.** Check T4 is literally named "THE ROUND-1 CLAUSE IS FALSE THERE" and asserts `k != 0 (L = 557/200) but deg_y = 0`. Check T5 asserts the scoped clause on 64 configurations; T5c proves the predicate has teeth on the affine subclass.
- **Vocabulary level.** `gen_352_r2.py` runs 3 vocabulary controls against the corpus `\command` inventory (219 distinct commands) to catch the escape-eating failure mode recorded in memory; all 3 fired.

### Reproduction pack

Interpreter: the repository's `python`. Re-run commands, from the repository root, with the expected invariant output for each.

```
python scripts/run_capped.py --timeout 280 -- python proposals/352-composition-convention-clause/gen_352_r2.py
```
Expect `FAILURES: 0`, `VERDICT   : ALL OK`, and the four pin lines above with `POST  sha1 2facdcda4aeea6198a92bbae25f39228d3232d27  1886101 B`. The generator re-pins PRE by sha1 and refuses to splice if the tree has moved.

```
python scripts/run_capped.py --timeout 560 -- python proposals/352-composition-convention-clause/cert_352_r2.py splice
```
Expect `CERT_352_R2_SPLICE: PASS`, `Overfull hbox: total 1, > 2.0pt 0, max 0.245pt`, `Output written: 734 pages`, six probes each `\>= 1`, `control (trailing space injected): git diff --check rc=2 -> FIRED`. Scratch directory is created under the system temp dir, outside the repository, and removed; the certificate prints `scratch trees removed: True`.

```
python scripts/run_capped.py --timeout 560 -- python proposals/352-composition-convention-clause/cert_352_r2.py baseline
```
Expect `CERT_352_R2_BASELINE: PASS`, the **same** `total 1, > 2.0pt 0, max 0.245pt`, `734 pages, 5073834 bytes`, and `baseline probe 'every Moyal correction vanishes' absent from the spliced bytes: True`.

```
python scripts/run_capped.py --timeout 560 -- python proposals/352-composition-convention-clause/verify_352_r2.py
```
Expect `checks run : 51`, `failures   : 0`, `VERDICT    : ALL PASS`, and the class table above with `survivors P=0 Q=0` and `0 violations: []`.

```
python scripts/run_capped.py --timeout 560 -- python proposals/352-composition-convention-clause/verify_352_r1.py
python scripts/run_capped.py --timeout 560 -- python proposals/352-composition-convention-clause/verify_352_r1_weyl.py
python scripts/run_capped.py --timeout 560 -- python proposals/352-composition-convention-clause/verify_352_r1_bridge.py
```
Expect `100 / 0`, `77 / 0`, `13 / 0`, each `ALL PASS`.

Shared tooling:

```
python scripts/payload_kit.py selftest
python scripts/verify_pairs.py --selftest
python scripts/verify_pairs.py proposals/352-composition-convention-clause/proposal-r1.md proposals/352-composition-convention-clause/proposal-r2.md
```
Expect `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`, `SELFTEST: 0 failure(s)`, and `TOTAL: OK 67` / `RESULT: CLEAN` with no unparsed citation-shaped line, broken down as `proposal-r1.md: OK 33` and `proposal-r2.md: OK 34`.

Captured outputs are committed alongside the scripts: `output_gen_352_r2.txt`, `output_cert_352_r2_splice.txt`, `output_cert_352_r2_baseline.txt`, `output_verify_352_r2.txt`, `output_verify_352_r1.txt`, `output_verify_352_r1_weyl.txt`, `output_verify_352_r1_bridge.txt`, `output_verify_pairs_352_r1.txt`, `output_verify_pairs_352_r2.txt`, `output_patch_352_r2_pairs.txt`, `output_patch_352_r2_pairs_rerun.txt`, `output_patch_352_r2_pairs_roundtrip.txt`, `output_patch_352_r2_recording.txt`, `output_patch_352_r2_recording2.txt`, `output_patch_352_r2_chain_note.txt`, `output_patch_352_r2_docchain_update.txt`, `output_verify_352_r2_docchain.txt`, `output_recover_352_r2_pairs_v1.txt`, `output_recover_352_r2_pairs_v1b.txt`, `output_fix_352_r2_table_counts.txt`, `output_revert_352_r2_chain_note.txt`, `output_reverse_352_r2_recording.txt`.

### The citation check on this proposal, and two defects it exposed

`scripts/verify_pairs.py` was run on this file as well as on `proposal-r1.md`. The first draft gave `TOTAL: OK 24` together with `WARNING: 10 citation-shaped line(s) did NOT parse`, at document lines 60, 74, 78, 94, 102, 125, 176, 210, 252 and 404. The dispatch requires round 1's standard to be kept - `RESULT: CLEAN` with no unparsed citation-shaped line - so the draft did not meet it and was repaired rather than submitted.

**Root cause, read off the checker rather than guessed.** The pair regex's quote capture is greedy to end of line, so a line carrying two citations parses exactly one pair and the second is never checked; the shaped-fragment regex counts citations per line, and the checker warns whenever the two counts differ. A location reference with no quoted text at all is unparsed by construction. Ten lines of the draft had one of the two shapes.

**Fix.** `patch_352_r2_pairs.py` applies 11 exactly-once replacements. Crowded citations were split onto separate lines. Bare location references were given paired quotes. References to passages already quoted earlier in this document were turned into named prose back-references, so no citation is duplicated and none is left unchecked. The two site headings were stripped of the citation shape, with machine-checkable anchors added on the first replaced line of each site; those anchors are quoted under Proposed changes. One of the 11 was not a citation defect at all: the threshold paragraph carried the two `scripts/build_check.py` lines on one line, so the second sat inside the greedy capture and had never been checked.

**Verification of the fix, four ways.** First, the patched file gives `OK 34` and `RESULT: CLEAN` with no warning, and every line satisfies shaped-count == parsed-count - 34 citation-shaped fragments, tested with the checker's own regexes imported from the shared tool so the predicate cannot drift from it. Second, a teeth control: the same predicate fires on a synthetic two-citation line, so a clean result is not a vacuous one. Third, `patch_352_r2_pairs_roundtrip.py` applies the 11 replacements backwards to reconstruct the first draft and forwards again, asserting the recorded hashes: backwards gives 47094 B and sha1 `f236988f3cddb3ab38906f19ea15abce1863be5a`, forwards gives 47834 B and sha1 `0336c7c5902e57b9d767469157443058bf790ef2`, byte-for-byte equal to the file on disk. That regenerates the evidence a successful application run would have supplied, without overwriting anything. Fourth, and stronger: `verify_352_r2_docchain.py` reverses **all four** later document patches - the 11 citation repairs, the 4 recording replacements, the replacements of `patch_352_r2_recording2.py` and the chain note itself - and asserts the result is the 47094-byte first draft carrying exactly the 10 unparsed lines listed above, then re-applies them forward and asserts the re-applied bytes equal the file on disk. It exec's each patch's replacement list out of the patch script rather than copying it, so the check cannot drift from the edits it verifies, and it pins no digest of the proposal, so it stays valid as this document grows. Its teeth control is two-sided: the predicate is clean on disk and fires on the reversed first draft. Note that three of this patch's own anchors lie inside spans inserted by the recording patch; that is safe precisely because reversal runs in reverse chronological order, and the chain check is what demonstrates it. `patch_352_r2_docchain_update.py` keeps that CHAIN list honest: it parses every `patch_352_r2_*.py` in this folder with `ast` and requires CHAIN to equal the set of scripts that bind TARGET to this document and write it, excluding the two preserved `_v1_` byte copies by name. A textual version of that test produced four false positives and then one false negative; the structural version is what ships, and it carries a control that rejects a script which binds TARGET but never writes it.

**Two defects in the patch script itself, corrected and recorded here rather than buried.** Its first version's docstring claimed idempotence; it was not idempotent. Re-running it on the patched file gave 11 `FAIL ... (count 0)` lines and `rc=1`, preserved in `output_patch_352_r2_pairs.txt`. The script was rewritten so that an old-count of 0 with a new-count of exactly 1 is reported `APPLIED-SKIPPED` and exits 0; the replay is `output_patch_352_r2_pairs_rerun.txt`, giving `0 applied, 11 already in place` and `VERDICT: ALL OK (idempotent re-run)`. Separately, the rewrite imported the checker from `scripts/`, which wrote a bytecode cache file into the repository's `scripts` directory - a filesystem write outside this proposal folder. It is git-ignored, so `git status` is unaffected and no tracked file changed, but it should not have happened; `sys.dont_write_bytecode` is now set before the import so it cannot recur. The pre-rewrite bytes were also not copied before the edit, contrary to the pinned-file supersession rule. `recover_352_r2_pairs_v1.py` recovers the original 14895 B version, sha1 `f5398a078d397a642c53c8987e3567f516873ee7`, from the session transcript, and `recover_352_r2_pairs_v1b.py` reconstructs the 14893 B version, sha1 `4514f8fea14776e9eddd7da2325529686f2b8c0e`, deterministically by re-applying the one-character fix and asserting that hash. Both are preserved as `patch_352_r2_pairs_v1_f5398a07.py` and `patch_352_r2_pairs_v1_4514f8fe.py`, and all 11 replacement names are confirmed present in the current script.

**Hash chain for `patch_352_r2_pairs.py`, end to end.** `f5398a07...` 14895 B, original; `4514f8fe...` 14893 B, after the stray-period fix; `7de74202...` 15817 B, the idempotence rewrite; `ef9e94a4...` 16103 B, after the bytecode guard, which is the version on disk.

### One correction made while recording this round

The first version of this document's verification table reported three check counts that the saved outputs did not contain: the `patch_352_r2_pairs.py` re-run row said 3 OK where the saved run prints 2 OK and 1 `CTRL-FIRED`; the `verify_352_r2_docchain.py` row said 7 OK where the saved run prints 7 OK and 1 `CTRL-FIRED`; and the `recover_352_r2_pairs_v1.py` row said 1 OK with 0 failures where that run reports 1 HIT and 1 MISS and exits rc=2 by design. A count the saved output does not contain is the failure mode this round exists to prevent, so the cells were corrected **at the source** - in the two recording patches - and the patches re-applied, rather than corrected in the document and left inconsistent with the script that produced it. `fix_352_r2_table_counts.py` makes the correction and then cross-checks every count cell in both patches against its saved output, so a future edit cannot reintroduce an unsourced number. Its first version guarded the correction with a positional character comparison, which reported 8721 differing positions for a one-cell edit because every position after an insertion shifts; that guard failed a correct edit and was replaced by a field-level check that splits both rows on the table delimiter and requires exactly one differing field, run before anything is written. The pre-edit bytes of both patches are preserved as `patch_352_r2_recording_v1.py` and `patch_352_r2_recording2_v1.py`, and the corrected-but-extended versions as `_v2.py`.

Two further defects found and fixed while recording this round are noted where they occurred: the false idempotence claim in `patch_352_r2_pairs.py`, and the bytecode-cache write into the repository's `scripts` directory.

### Capped and dropped runs

One run was dropped and is disclosed here rather than silently omitted.

- **Dropped.** A standalone probe of the two candidate associativity counterexamples from the round-1 hand computation, run as an inline heredoc under `scripts/run_capped.py --timeout 420`. Result: `run_capped: CAPPED rc=124 wall=420.2s (timeout=420.0s, tree killed)`. The process tree was killed at the cap; the output was lost to pipe buffering, so nothing was recovered from it. This is recorded as a **non-terminating run with its exact command and cap**, per the execution-cap directive. It was replaced, not retried: the in-script group U re-tests both candidates inside `verify_352_r2.py` at `nmax=3` and `nmax=5` across 201 triples, which is both faster and reproducible from a committed file. The round-1 candidates are therefore answered by U1 (no survivor in the exact regime) rather than by the dropped probe.

No other capped or dropped runs. No background work is live.

### Reproducing the document edits from the file on disk

`proposal-r2.md` was edited four times after its first draft: by `patch_352_r2_pairs.py` (11 replacements, the citation repairs), by `patch_352_r2_recording.py` (4 replacements, recording that round), by `patch_352_r2_recording2.py` (4 replacements, registering the chain check, the recovery scripts and the count correction), and by this note. All four are exactly-once and exactly reversible, and `verify_352_r2_docchain.py` checks that without pinning a digest of this document, so it stays valid as the proposal grows. It reverses the four patches in reverse order, asserts the result is the 47094-byte first draft carrying exactly the 10 unparsed citation-shaped lines recorded above, then re-applies them forward and asserts the re-applied bytes equal the file on disk. It exec's each patch's replacement list out of the patch script rather than copying it, so the check cannot drift from the edits it verifies, and `patch_352_r2_docchain_update.py` keeps its CHAIN list equal to the set of document patches actually on disk. Run it as:

```
python scripts/run_capped.py --timeout 200 -- python proposals/352-composition-convention-clause/verify_352_r2_docchain.py
```

### Threshold technicality, carried forward

`scripts/payload_kit.py`'s `compile_cert` counts Overfull boxes **strictly above** `fail_pt`, while the build checker uses a different predicate. Its threshold is set at:

`scripts/build_check.py` L83 - "OVERFULL_FAIL_PT = 2.0"

and the filter that fails the build is:

`scripts/build_check.py` L102 - "w2 = [o for o in overfull if o[0] >= 2.0]"

which fails on boxes at or above 2.0 pt. A box of exactly 2.0 pt would pass the certificate and fail the build. Immaterial here - the maximum is 0.245 pt - but the two are not the same predicate, and the certificate should not be read as covering that case.

## Decisions Taken

1. **Unnamed rule at both sites** (the review's `RESEARCHER-DECISION`). Chosen: the unnamed phrasing the review prescribes. Reason: smallest true text; introduces no notation the corpus has not fixed; keeps the package out of `STRUCTURAL` scope; and the new rule-free derivation makes the unnamed phrasing fully justified rather than merely silent. Rejected: naming "the Kohn-Nirenberg rule", which is accurate but is a notation-scope statement about the corpus belonging to the author and the fundamentality agent.
2. **Reverted my one-word deviation.** Restored the review's verbatim "in the rule for the symbol defined above" in place of my "in the composition rule for the symbol defined above". Reason: byte-identity with the prescribed repair removes a new adjudication item at zero mathematical cost. Rejected: keeping "composition", which is slightly more explicit but re-opens wording the gatekeeper has already fixed.
3. **Struck the associativity claim rather than defending it.** Reason: my own re-test found no counterexample in the exact regime, and the gatekeeper's independent test found none either. Rejected: narrowing to "not associative at `nmax=3`", which would be true but would enshrine a truncation artifact as a property of the rule.
4. **Made truncation validity an explicit scope condition** for classes X and R instead of reporting clean results from them. Reason: for non-terminating operands the truncated answer is not the rule's answer, in either direction.
5. **Added the rule-free derivation (group R) rather than relying on the reviewer's assertion.** Reason: a repaired sentence whose truth is only cited is not verified. Rejected: adopting the review's sentence with the round-1 evidence alone.
6. **Corrected the review's stated causes for MINOR-3 and MINOR-4 while confirming its numbers.** Reason: rule 6 - report honestly when a stated reason is wrong, without letting that obscure that the measurement stands. Rejected: silently accepting either stated cause.
7. **Shipped the baseline artifact with its limitation disclosed** rather than adding a git-diff leg the kit does not provide in baseline mode. Reason: the kit's behaviour is shared tooling; working around it inside a proposal script would fork the instrument.
8. **Kept `proposal-r1.md` intact** and recorded superseded passages here instead. Reason: the round-1 record is the auditable history the gatekeeper re-verifies against.
9. **Preserved pre-edit bytes of every edited script** as `*_r1orig.py` and recorded both hashes. Reason: the pinned-file supersession rule; an in-place edit destroys the auditable old version.

## Milestone assessment

**Routine. No `MILESTONE.md` trigger fires.**

No critical-path step is derived. No missing link is closed. The package corrects a false *reason* attached to an already-correct displayed formula, strikes one unsupported claim, and fixes six record items. The Problem~A target - Assumption~\ref{ass:dictionary} derived, or the other critical-path chains re-derived without it - is untouched and remains open. No label change is warranted, and none is made.

The one thing worth recording for the author is not a milestone but a **hazard the round removed**: the merged text asserted that "every Moyal correction vanishes", which is false, and a reader relying on it would have drawn a wrong conclusion about the composition step. That hazard is removed by this package. It does not advance the derivation.

## Status-label recommendation

**None. No label is changed, and none is proposed.**

Critical-path list re-derived from the current sources on this task: Chapter 17 requires A, B, C, D1, E, F, G-derived and N at the full-GR / matrix-derived scope, with H, I and J optional within their stated scopes; the problem-ledger appendix records Problem~A as `chapters/appH-microscopic-proofs.tex` L16 - "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label." This package edits text inside the Problem~A section but changes no label, no priority and no completion classification, and proposes none.

## Author decision needed

**None blocking.** Integration requires no author decision on the mathematics.

Two items are recorded for the author's awareness, neither of which blocks:

1. **The protocol 3(a) sequencing condition.** Integrating this package consumes ordinal 248, a full-scan boundary, with the debt pinned at ordinal 238 and undischarged. Either a dedicated scan chain runs first or the author waives 3(a) for this item. The gatekeeper's review is explicitly neither. This is an orchestrator/author scheduling decision, not a mathematics one.
2. **The convention-naming option remains open.** The unnamed phrasing ships. If the author or the fundamentality agent later wants the corpus to name its composition convention, that is a scope statement about notation and would make such a package `STRUCTURAL` with a mandatory 3(c) full scan. Nothing here forecloses it.

## Remaining open step

For **this package**, nothing: the two repairs are byte-final, verified, and compiling out of repo. The remaining work is procedural - the 3(a) condition, then integration, then `scripts/build_check.py` against the real tree.

For the **target the package sits inside**, the open step is unchanged and is not advanced here: Problem~A requires Assumption~\ref{ass:dictionary} derived from the matrix model, or the other critical-path chains re-derived without invoking it. Correcting the stated reason for a composition step does not do either.

## Special instructions for the gatekeeper

**Scope limits.** This is a revision round on a `PRIOR-CLAIM-ERROR` correction. It originates no new physics, no new assumption and no new convention. The displayed formula at site 1 is unchanged from round 1 and from the manuscript's existing intent. Do not read the new group R as a new result about the programme; it is a verification of the *reason* the repaired sentence gives, derived rule-free so that the sentence does not depend on a convention the corpus never fixed.

**What must not be asserted.**
- That Problem~A, or any problem, is closer to closed.
- That the corpus "has" a standard composition rule. It does not; that was defect (iii).
- That the one-sided rule is associative. The claim is struck; U1 supports only "no counterexample found in the exact regime".
- That the scoped unboundedness clause is a theorem about all pseudodifferential symbols. It is a statement about this composition symbol under the paragraph's own definition.
- That the certificate substitutes for `scripts/build_check.py`. It does not, and the condition below is part of the package.

**Two conditions carried forward, in substance.**
1. The protocol 3(a) full-scan debt remains **undischarged**, pinned at ordinal 238 with the boundary at 248. Integration at ordinal 248 requires a dedicated scan chain or an explicit author waiver. The gatekeeper's review is neither. Nothing in this package assumes the scan was done.
2. The integrator must run `scripts/build_check.py` against the real tree after integration. The out-of-repo certificate does not check the real tree, the real CRLF endings, or the tracked-PDF restore path. Note also the `>= 2.0` vs `> 2.0` predicate difference recorded above.

**What to re-check.**
- The rule-free derivation, independently. Group R is the new mathematics and is the load-bearing addition. In particular R1 (`\det = L^5`), R2 (the match), and the two non-vacuity controls R2c/R2d.
- The `FORBID` controls in `gen_352_r2.py`, which are run against the real round-1 payload files rather than synthetic strings.
- The struck associativity claim and the truncation-validity scope condition on classes X and R.
- The two corrections to the review's own stated reasons (MINOR-3 cause, MINOR-4 predicates). If you disagree that a CRLF pair cannot open a byte gap, say so and I will re-measure; the measurement is in check V1 and is reproducible from the committed script.
- The reverted one-word deviation, to confirm the payload is byte-identical to the prescribed snippets.

**Re-verification already performed on my side.** All four verification scripts re-run after every edit (241 checks, 0 failures); both certificate modes re-run after the final payload revert; `payload_kit.py selftest` and `verify_pairs.py --selftest` re-run; `verify_pairs.py` re-run on `proposal-r1.md` at `TOTAL OK 33, RESULT CLEAN` and on this file at `TOTAL OK 34, RESULT CLEAN` with no unparsed citation-shaped line.

## Sequencing conditions for the integrator

Carried forward verbatim in substance from `proposals/352-composition-convention-clause/review-r1.md` L201 - "Two sequencing conditions before integration."

1. The protocol 3(a) full-scan debt must be discharged by a dedicated chain or explicitly waived by the author. The gatekeeper's review is not a full scan and is not a waiver.
2. The integrator must run `scripts/build_check.py` against the real tree after integration, because the out-of-repo certificate does not check the real tree, the real CRLF endings or the tracked-PDF restore.

Additional integrator notes specific to this package: import only `payload_src_r2.tex` and `payload_src_r2_site2.tex`; re-pin PRE by sha1 `5e68dd9d80bbf9fbd7120147bc2b0f86c6f0af56` before splicing and abort if the tree has moved; preserve CRLF and write UTF-8 without BOM; expect POST sha1 `2facdcda4aeea6198a92bbae25f39228d3232d27` at 1886101 B.