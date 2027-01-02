VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: PRIOR-CLAIM-ERROR, RESEARCHER-DECISION | PROGRESS: first | OPEN: 0/3

## Verdict

The mathematics is sound and all four adjudicated claims survive independent re-derivation, but the payload text itself carries two defects that must be repaired before integration - a reason clause that is false as written and contradicts the display two lines below it, and a re-asserted unboundedness clause that is false on a hyperplane of k-space - so this cannot be accepted as-is.

## Source reading

**Option (ii) chosen: digest plus targeted reads. The protocol 3(a) full-scan debt REMAINS UNDISCHARGED.**

I did not perform a literal full scan. The manifest is 2326232 bytes over 30 files, of which `chapters/appH-microscopic-proofs.tex` alone is 1885536 bytes over 12013 CRLF lines; a literal scan is not completable inside this review, and the last one ran as a dedicated four-pass chain. I will not claim one.

What I did read, in full: the digest; the Problem A ledger label and its scope clause; both Problem A passages the payload touches and the whole surrounding chain (L4366-4428, L4415-4428, L4440-4499, L4499-4538, L4550-4579, L4610-4669); the Shubin claim at L4556-4561; the Weyl-calculus naming at L4160-4169; every line of `chapters/appH-microscopic-proofs.tex` containing `standard` (38 lines, all inspected); both payload sources byte-for-byte; the spliced file, splice report and certificate output; all seven scripts and all four recorded outputs; the whole of `proposals/351-different-free-part-or-no-neumann/review-r1.md` M4 and its snippet; `reports/ledger.md` at the two lines that pin the 3(a) debt; and `scripts/build_check.py`, `scripts/payload_kit.py`, `scripts/verify_pairs.py` at the relevant thresholds.

Digest status at the time I relied on it: head `6bc590c292b0cb704f9d79b96458f63badecb38b`, chapters-hash `9bad798501552600`, 30 files, `dirty-chapters: no`, no duplicate labels. I re-hashed `chapters/appH-microscopic-proofs.tex` myself rather than trust `--check` on a permanently dirty tree: 1885536 bytes, sha1 `5e68dd9d80bbf9fbd7120147bc2b0f86c6f0af56`, 12013 CRLF, 0 bare LF, no BOM. It matches the digest, so the digest is not stale for the file that matters here. No file was unreadable.

**Trigger analysis, stated so the author can check it.** 3(a): triggered, NOT discharged (below). 3(c): NOT triggered - the payload changes no definition, no assumption, no scope statement and no status passage; the definition at L4465 is preserved verbatim because site 1's anchor begins after it, no label, priority or completion classification is touched, and the scope clause at L4575-4576 is untouched. I checked this rather than accepting the proposal's assertion, and I agree with it. 3(d): NOT triggered - `dirty-chapters: no` and git confirms no chapter file is modified.

**What the undischarged 3(a) debt means for ordinal 248, without softening it.** CLAUDE.md source-reading protocol 3(a) makes a literal full scan mandatory for the gatekeeper on every 5th integrated item. Ordinal 248 is such a boundary. The debt is pinned at ordinal 238 and has now run ten items undischarged; I confirmed this rather than taking it on report: `reports/ledger.md` L11379 - "Protocol 3(a) literal full-scan debt remains pinned at ordinal 238 and UNDISCHARGED; the next boundary is 248, so ordinal 247 is NOT a boundary and one more integration reaches it." Integrating at ordinal 248 on the strength of my review would therefore be a protocol violation unless either (i) a dedicated four-pass chain discharges the debt before integration, or (ii) the author explicitly waives 3(a) for this item. My ACCEPT below is a verdict on the mathematics of this package and is not a waiver, and it is not a full scan. If neither (i) nor (ii) happens, the integration is out of protocol and should be recorded as such in the ledger rather than presented as clean.

## Claim under review

Proposal 352 round 1 is a correction package for already-merged text, not a derivation. It makes four claims the coordinator asked me to adjudicate, plus a payload.

**Original target.** Problem A, infrared dictionary. `chapters/appH-microscopic-proofs.tex` L16 - "Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label." and L17 - "Completion: PROGRAMME CONDITIONAL. The target is the Problem~A item". `Status: OPEN. Priority: CRITICAL PATH.` This package changes no status, no priority, no completion classification and no scope. It removes a false reason from two sentences inside the Problem A chain and replaces them with the true one.

The four claims, each re-derived by me independently below: (1) the corpus's stated reason is neither the KN reason nor the Weyl reason but a third rule; (2) shape (c), correcting the L4465 definition, is refuted on evidence; (3) the KN-to-Weyl bridge is resolved at `c''/4` and is separately not load-bearing; (4) the only downstream dependency on the vanishing claim is the word "therefore" at appH L4644.

## Checks performed

### Reproduction pack - reproduced exactly, all under a hard cap

| command (all via `scripts/run_capped.py`) | cap | result |
|---|---|---|
| `python -I scripts/verify_pairs.py --selftest` | 180 s | `SELFTEST: 0 failure(s)`, 11 controls |
| `python -I scripts/payload_kit.py selftest` | 240 s | `SELFTEST PASS (23 positive controls fired)` |
| `python -I proposals/352-.../verify_352_r1.py` | 280 s | **100 checks, 0 failures**, 12.4 s |
| `python -I proposals/352-.../verify_352_r1_weyl.py` | 300 s | **77 checks, 0 failures** |
| `python -I proposals/352-.../verify_352_r1_bridge.py` | 300 s | **13 checks, 0 failures** |
| `python -I scripts/verify_pairs.py proposals/352-.../proposal-r1.md` | 180 s | `TOTAL: OK 33`, `RESULT: CLEAN` |
| `python -I proposals/352-.../gen_352_r1.py` | 240 s | `FAILURES: 0`, `VERDICT: ALL OK`, 38 `CTRL-FIRED` |

190 checks, 0 failures, matching every recorded output byte-for-byte. `verify_pairs` reported no `did NOT parse` line, so all 33 citation-shaped lines in the proposal were checked, not merely counted. The generator rewrote the spliced file and splice report on re-run with unchanged hashes. `verify_pairs --selftest` includes the control `zero pairs implies rc=3, no CLEAN (not vacuous)`, so the CLEAN above is not a vacuous pass.

Every run terminated with `rc=0`. No background work is live; no capped run is left non-terminating.

### Paired citations - every one checkable

Format is path, then L and line number, then a hyphen, then the verbatim text.

- `chapters/appH-microscopic-proofs.tex` L4466 - "exactly of degree one in \(y\), and the composition \(P_0^{-1}P_1\) has the"
- `chapters/appH-microscopic-proofs.tex` L4467 - "pointwise symbol \(\sigma_{P_1}/L\), because \(1/L\) is \(y\)-independent and"
- `chapters/appH-microscopic-proofs.tex` L4468 - "every Moyal correction vanishes: the symbol is an unbounded polynomial"
- `chapters/appH-microscopic-proofs.tex` L4469 - "in \(y\) at fixed \(k\ne0\). For a sequence \(\phi_n\) of"
- `chapters/appH-microscopic-proofs.tex` L4642 - "symbol of \(P_0^{-1}\) is \(1/L(k)\), which is \(y\)-independent, so every term"
- `chapters/appH-microscopic-proofs.tex` L4643 - "of the composition beyond the pointwise product \(\sigma_{P_1}/L\) carries a"
- `chapters/appH-microscopic-proofs.tex` L4644 - "\(y\)-derivative of \(1/L\) and vanishes; \(P_0^{-1}\) is therefore a Fourier"
- `chapters/appH-microscopic-proofs.tex` L4465 - "\(\sigma_{P_1}(y,k)=e^{-\mathrm ik\cdot y}P_1e^{\mathrm ik\cdot y}\) is"
- `chapters/appH-microscopic-proofs.tex` L4558 - "sharp: \(\sigma_{P_1}\) has degree two in \(k\), degree exactly one in \(y\)"
- `chapters/appH-microscopic-proofs.tex` L4164 - "\(\sigma^\mu=y^\mu+\epsilon a^\mu\) in the Weyl calculus of the constant block"
- `chapters/appH-microscopic-proofs.tex` L4639 - "in \(t\). This is the concentration step, derived rather than measured."
- `proposals/351-different-free-part-or-no-neumann/review-r1.md` L116 - "Both are the **Weyl**-rule reason: in `a⋆b = Σ_n (i/2)^n/n! θ^{αβ}(∂_y^α a)(∂_k^β b)` a y-independent left factor kills every n≥1 term."
- `proposals/351-different-free-part-or-no-neumann/review-r1.md` L122 - "**Verification.** Weyl composition equals the pointwise quotient exactly"
- `proposals/351-different-free-part-or-no-neumann/review-r1.md` L233 - "pointwise symbol \(\sigma_{P_1}/L\) under the Weyl composition rule, where"
- `proposals/352-composition-convention-clause/proposal-r1.md` L290 - "is fixed by the corpus, **there is no convention clause to write** — a clause would have to"
- `proposals/352-composition-convention-clause/proposal-r1.md` L319 - "consistent with the paragraph, imports nothing new, names no convention the corpus has not"
- `proposals/352-composition-convention-clause/proposal-r1.md` L459 - "The corpus states no pseudodifferential composition convention anywhere"
- `reports/ledger.md` L11422 - "Counters: accepted=17, UNCHANGED. No integration, no ordinal consumed, no chapters/ or bib/ change, no status label touched."

I verified each of these against the files rather than against the proposal's quotation of them. Two of the proposal's own quotations needed repair before they were checkable: it cites appH lines without the backticked path in several places, and `scripts/verify_pairs.py` still resolved all 33 of its own citation-shaped lines.

### Splice arithmetic - exact

OLD1 is 256 bytes and occurs exactly once; OLD2 is 279 bytes and occurs exactly once. Payload total 993 bytes minus replaced total 535 bytes is a delta of plus 458 bytes, matching the recorded delta and the observed 12013 to 12021 CRLF line count and 1885536 to 1885994 byte growth. `pre.replace(OLD1,payload1,1).replace(OLD2,payload2,1)` reproduces the spliced file byte-for-byte. Site 1 pins PRE L4466 and POST L4466; site 2 pins PRE L4642 and POST L4649, a shift of plus 7. Both payload files are CRLF, no bare LF, no BOM, and neither ends with CRLF - which is why the join consumes the anchor's trailing newline, and I confirmed the join context on both sides of both sites.

### Compile certificate - real, and I closed the baseline gap myself

I re-ran the certificate rather than reading its output. `CERT PASS`; `Overfull hbox: total 1, above 2.0pt: 0, max 0.245pt`; `Output written: 734 pages, 5074891 bytes`; probes 2/1/1; `git diff --check` rc=0; the injected trailing-space control fired at rc=2, so the git-diff leg is not vacuous; scratch trees removed; wall 20.8 s. The certificate runs out of repo, asserts the scratch tree is outside the repository root, and uses the same 2.0 pt threshold.

**Do I accept an out-of-repo certificate in place of `build_check`? Yes, for this package, with one condition.** The certificate is a stronger instrument than `build_check` for a payload that does not exist in the tree: it compiles the spliced file out of repo, so it cannot be satisfied by a tree that was never modified, its probe leg checks that the payload text actually reached the PDF, and its git-diff leg has a fired control. `build_check` cannot be run against text that is not in `chapters/`, and running it would require writing to `chapters/`, which I am not permitted to do. The condition is that the integrator still runs `scripts/build_check.py` after integration, because only that checks the real tree, the real CRLF endings and the real tracked-PDF restore path. One technicality to record: `scripts/build_check.py` L83 - "OVERFULL_FAIL_PT = 2.0" and L102 - "w2 = [o for o in overfull if o[0] >= 2.0]", which fails on boxes at or above 2.0 pt, while `compile_cert` counts strictly above `fail_pt`. A box of exactly 2.0 pt would pass the certificate and fail the build. Immaterial here - the maximum is 0.245 pt - but the two thresholds are not the same predicate and the integrator should not read the certificate as covering that case.

**The pack ships no baseline.** The proposal asserts at L462 that the corrected text adds no overfull box "against an unmodified-tree baseline with identical numbers", and ships neither the baseline command nor its output. I produced the baseline myself: same certificate with `replacements` empty against the unmodified tree gives `total 1, above 2.0pt: 0, max 0.245pt, 734 pages, CERT PASS`. The claim is therefore substantively true and the splice adds zero new overfull boxes, but it was not reproducible from the pack alone. See MINOR-5.

### Independent re-derivation - my own code, nothing imported from the proposal's symbol machinery

I wrote `scratch/gk352/gkM_indep.py`, `gkN*.py`, `gkO_cert.py`, `gkP_ygrad.py`, `gkQ_zero.py`, `gkR_groupB.py` and `gkS_bridge.py`. Each check below states what it covers; symbolic output is a check, not a proof.

**Corpus records reproduced by my own builder.** `P_0` symbol `= k0^2 + k1^2/2 + 2k2^2 + 3k3^2`, matching the recorded `L(k)`; `P_0` is a 4-term operator, so the silently-zero-operator bug class is absent; `det(1+εDa) = (1−4εy_0)(1+ε)^3`; the sandwich component `(θ_0^T F θ_0)^{01} = 1−4y_0`; affine `P_1` symbol `= 2k_0^2 + 4k_2^2 + 3k_3^2` with y-degree 0.

**Claim 1 - the corpus's reason is a third rule. Verified.**

I computed the composition symbol with **no composition rule at all**: for constant-coefficient `P_0` I solved `P̂_0(∂+ik)v = σ_{P_1}` by a y-degree ansatz and read off the symbol of the solution. It equals `σ_{P_1}/L − i∇_k(1/L)·∇_yσ_{P_1}` at four configurations - the corpus witness at κ=3, at κ=0, and two of my own weights at κ=2 and κ=1 - with the correction nonzero and y-independent in each, y-degree of `σ_{P_1}` equal to 1, `∇_y^2σ_{P_1} = 0`, k-degree of `σ_{P_1}` equal to 2, and y-degree of the composition symbol equal to 1. This is rule-free, so it does not inherit any convention assumption.

On the pair `(a = 1/L, b = σ_{P_1})`: the one-sided rule gives exactly the pointwise product, which is the corpus's reason; the antisymmetrized Moyal product does not; the rule-free direct symbol does not; and the one-sided rule does not equal the direct symbol. On `(a = k_0, b = y_0)` the exact operator product has KN symbol `k_0y_0 − i`, Weyl symbol `k_0y_0 − i/2`, one-sided `k_0y_0`, and my antisymmetrized Moyal `k_0y_0 − i/2` - so the one-sided rule matches **neither** KN, Weyl nor anti-KN, and my antisymmetrized Moyal reproduces the exact Weyl symbol. The corpus's stated equality is false under both conventions the corpus could be read as using.

**Off-default coverage - values I used, not the corpus witness alone.** Weights `W_DEF = [1/2, 1, 3/2, 2]` (corpus), `W_OFF = [5/3, 2, 11/4, 2/3]`, `W_INT = [1, 2, 3, 4]`, and my own `MYW1` and `MYW2` at κ=2 and κ=1. Dressings κ ∈ {0,1,2,3}. k sets: the corpus `KS = {1/2, −1/3, 1, 1/5}` and `KS2 = {3/7, −5/2, 1/3, 4/9}`, plus my own `KS3 = {−7/4, 11/3, −1/5, 2/7}`, plus a random grid. Corrections at each: KN `−360000i/4532641` at KS and `−2400451200i/1640817049` at KS2, reproducing the recorded values exactly; Weyl exactly half at both, `−180000i/4532641` and `−1200225600i/1640817049`. At my own KS3: KN `5856903360000i/3103717257169`, Weyl `2928451680000i/3103717257169` - the halving holds at a k set neither the pack nor the corpus uses. Homogeneity: the correction is homogeneous of k-degree −1 (`c(λk)/c(k) = 1/λ` at MYW1) while `σ_{P_1}/L` is not, so the homogeneity control has teeth.

**Weyl-symbol tool, validated before use.** I implemented the kernel formula `σ^w(x,k) = Σ_α (−1)^{|α|} ∂_z^α[c_α(x+z/2)e^{−ik·z}]|_{z=0}` myself. It reproduces the pack's recorded values exactly on four operators: `σ^w(D_0) = k_0`, `σ^w(M_{y0}) = y_0`, `σ^w(M_{y0}D_0) = y_0k_0 + i/2` and `σ^w(D_0M_{y0}) = k_0y_0 − i/2`, and `σ^w(M_{y0^2}∂_0^2) = −k_0^2y_0^2 − 2ik_0y_0 + 1/2`, matching the bridge's matched symbol.

**Claim 2 - shape (c) is refuted for this paragraph. Verified, and I found the argument is sound but narrower than a reader might assume.** Conjugation-on-1 equals the KN polynomial rule on both `P_0` and `P_1` at all four κ, and is non-vacuous: for `c(y_1)∂_1` conjugation-on-1 gives `i c k_1` while my kernel-formula Weyl symbol gives `i c k_1 − c'/2`, so the two routes differ by `c'/2` and group B genuinely selects KN rather than being a tautology. Two corrections to the record here. First, the proposal's control B2c must use a coefficient in the **same** variable as the derivative; for `c(y_0)∂_1` the Weyl symbol has no `−c'/2` term at all, and a control written with that operator would have been vacuous. My first attempt at this check was mis-specified in exactly that way and I caught it only by re-deriving. Second, and this is new: on the corpus witness the KN and Weyl symbols of `P_1` **coincide**. The bridge truncates to zero because y-degree 1 kills every order-2 term and the order-1 term vanishes since `∇_yσ_{P_1} = (−4k_1^2, 0, 0, 0)` carries no `k_0` dependence. So L4465's formula is numerically right for this witness under either reading, and shape (c) is refuted on the general ground (conjugation is not Weyl ordering), not on any witness-level discrepancy. That does not weaken the proposal - it never claimed a witness discrepancy, and at L915 it scopes shape (c) correctly - but it does mean shape (c) would have been a numerical no-op here, which is an additional reason not to expand scope for it.

**Claim 3 - the bridge is resolved at `c''/4` and not load-bearing. Verified.** I derived the bridge operator `σ^w = exp[(i/2)∂_k·∂_y]σ^{KN}` independently and confirmed its order-2 term is `−(1/8)Σ_{j,l}∂_{k_jk_l}∂_{y_jy_l}`, which for `c(y)∂_0^2` with KN symbol `−c k_0^2` gives `c''/4`; with `c = y_0^2`, `c'' = 2`, giving `1/2`, matching my kernel-formula value. So `c''/4` is correct and both `c''/6` and `−c''/4` are wrong. It is not load-bearing: `∇_y^2σ_{P_1} = 0` and `∇_y^2σ_{T_1} = 0`, so the series truncates at first order and the second-order coefficient never enters the correction the payload writes. The 9x9 solve's `det = I` I did not re-run as a solve; I re-derived the same coefficient by the exponential route and got the same `1/2`, which is the stronger check because it does not share the solve's basis.

**Claim 4 - the only downstream dependency is "therefore" at L4644. Verified by my own corpus scan.** Counts over all 30 files, my own regexes: `pointwise symbol` 1 (inside site 1); `σ_{P_1}/L` 2 (both inside the two sites); `P_0^{-1}P_1` 3 (L4466 site 1; L4560 the Shubin claim; L4645 the `T_1` chain); `T_1=` 2 (L3423 unrelated, L4645); `Moyal correction vanishes` 1; `one-sided` 3 (L439, L7205, L7209, all unrelated); `standard symbol` 1 (L4464); `Kohn` 0, `Nirenberg` 0, `anti-Weyl` 0, lowercase `weyl` 0, `Weyl` 189, `Moyal` 114, `moyal` 7, `star product` 7, `composition` 44. Every one of the 44 `composition` lines was inspected: all 13 outside appH are the substring inside "decomposition"; of the 31 inside appH, the remainder are composition laws of shifts and unitaries (L1734, L1739, L1793, L1997, L2141, L2913, L2928, L3039, L3267), a function composition in a flow (L4075-4076), the two sites, and "decomposition" or chapter references. The Shubin claim at L4558-4561 is grounded on the degree structure (`deg_k = 2`, `deg_y = 1`, `∇_y^2 = 0`), all of which I re-verified at my own weights, and the correction preserves k-homogeneity −1 and y-boundedness, so it is unaffected. The `T_1` chain at L4645-4653 needs only that `P_0^{-1}` is a Fourier multiplier, which the corrected site-2 text now grounds correctly on constant coefficients instead of on the false vanishing - a genuine improvement, not merely a repair. L4419 (`P_X` a self-adjoint Fourier multiplier) is the affine subclass and is not a dependency.

### Adjudication of the 351 review's M4 - the 352 researcher is right

I was told not to assume either side. I do not. I traced M4 to its evidence.

M4's headline is correct: the corpus's reason is not the KN reason. But M4's identification of the reason **as the Weyl reason** is false, and so is its verification sentence at L122. The formula M4 quotes at L116 puts all y-derivatives on the left factor and all k-derivatives on the right; that is the **one-sided** rule, not the antisymmetrized Moyal product, which splits each order n between the two factors with binomial coefficients and alternating signs. Under the genuine Weyl product a y-independent left factor leaves the `−(∂_k a)(∂_y b)` half, which is exactly what I measured: the Weyl correction is nonzero and exactly half the KN one at three k sets. So "a y-independent left factor kills every n≥1 term" is a property of the one-sided rule only.

I located the root cause in the 351 pack rather than inferring it. `proposals/351-different-free-part-or-no-neumann/verify_351_r1.py` L176 - "derivatives fall on f and the k derivatives on g, as the Moyal" and L177 - "bidifferential operator requires." define `moyal_ps`, so the docstring names the rule it implements; the implementation at L192 - "df = sp.diff(f, *(Y[j] for j in al)) if n else f" and L193 - "dg = sp.diff(g, *(K[j] for j in be)) if n else g" then puts `df = sp.diff(f, *(Y[j] for j in al))`, `dg = sp.diff(g, *(K[j] for j in be))`. That is the one-sided rule with the label "Moyal bidifferential operator" attached. C1 at L609-617 asserts the correction vanishes under it. So M4's "Verification" cites a check of a mislabelled rule. This is the same bug class the 352 researcher documented and corrected in their own group D. M4's KN series at L118 is correct, and M4's `deg_y σ_{P_1} = 1` is correct.

M4's snippet at L231-238 is unsound as literally written and must not be integrated: it attaches the KN-defined `σ_{P_1}` to "the Weyl composition rule" and then to "the standard rule" in the same breath, which is incoherent, and it repeats the false unboundedness clause. The 352 proposal's refusal to propose it (L305-313) is correct.

### Vacuous-guard audit - the class the coordinator asked me to look for

I looked for silently-zero operators specifically, and found one in my own work and two in the record.

- **In my own script, found and fixed.** My check `ok("M3b ...", sp.simplify(weyl_sym({ZERO:Y[0]}))-Y[0])==0` was mis-parenthesized: `ok` received the raw expression as its condition and the comparison to zero was discarded, so it passed unconditionally. A script whose operator is silently zero passes every check it ran. I fixed the parenthesization and added `assert cond is not None` inside `ok` so a missing condition is now an error rather than a pass. My mis-specified B2c analogue (Claim 2 above) is the same class in a different guise: the control was written against the wrong operator and would have passed without testing anything.
- **In the 351 record.** `moyal_ps` is a one-sided rule presented as the Moyal bidifferential operator. Not a zero operator, but a mislabelled one, which is worse for a reader because it looks like independent confirmation.
- **In the 352 pack, not vacuous.** The controls I checked have teeth: control C1c breaks on a wrong power of `−i`; B20 and B21 fail for the order-0 and order-1 truncations, so B22 is selecting something; B8 fails for the y-degree-2 symbol used in the matching, so the truncation premise is not vacuous; D1e is the relabelling control; and the corpus builder's `P_0` is a 4-term operator rather than zero. The generator fires 19 controls per site and I saw all 38.
- **Not vacuous by construction.** `verify_pairs` fails closed with rc=3 on zero parsed pairs, and `compile_cert`'s git-diff leg has a fired trailing-space control.

### Citations and literature

No new or changed BibTeX entries are in this package, so `scripts/citecheck.py` has nothing to check and I ran none. The package introduces no citations. I independently confirmed the corpus vocabulary claims rather than accepting the survey's table. I did not fetch external literature: the proposal makes no external claim, and the pseudodifferential facts I needed I re-derived from the corpus's own definitions. Nothing here is marked "not independently verified" on the strength of an unchecked source.

## Findings

### MAJOR-1 - the payload's reason clause is false as written, self-contradictory, and presupposes a convention the package's own survey says does not exist

**Severity:** major. **Location:** `proposals/352-composition-convention-clause/payload_src_r1.tex` L2-3 and `payload_src_r1_site2.tex` L2-3.

**Finding.** The corpus text being replaced is `chapters/appH-microscopic-proofs.tex` L4466 - "exactly of degree one in \(y\), and the composition \(P_0^{-1}P_1\) has the". The payload's own first line is `proposals/352-composition-convention-clause/payload_src_r1.tex` L1 - "exactly of degree one in \(y\). The symbol of \(P_0^{-1}\) is \(1/L(k)\)," and the defective clause is at L2-3 - "which is \(y\)-independent but \(k\)-dependent, so under the standard rule the" / "derivatives fall on \(1/L\) and not on \(\sigma_{P_1}\), and the composition". Site 2's defective clause is at `proposals/352-composition-convention-clause/payload_src_r1_site2.tex` L2-3 - "make the composition pointwise: under the standard rule the derivatives fall on" / "\(1/L\) instead, and the correction is nonzero but \(y\)-independent."

**Reason.** Three separate defects. (i) The clause "the derivatives fall on \(1/L\) and not on \(\sigma_{P_1}\)" is false. Under the rule the payload's own display comes from, the composition symbol is `Σ_α (1/α!)(∂_k^α a)(D_y^α b)` with `a = 1/L` and `b = σ_{P_1}`: the k-derivatives fall on `1/L` **and the y-derivatives fall on `σ_{P_1}`**. I verified this rule-free, by solving the constant-coefficient equation directly, and the solution contains `∇_yσ_{P_1}`. (ii) The clause is self-contradictory: taken literally it says the y-derivatives vanish, which would make the composition pointwise, and the very next words deny that. The display two lines below it contains `\nabla_y\sigma_{P_1}`, so the payload contradicts itself inside one paragraph. (iii) "the standard rule" names a convention with a definite article while the package's own Task 1 establishes that none exists: `proposals/352-composition-convention-clause/proposal-r1.md` L459 - "The corpus states no pseudodifferential composition convention anywhere", with `Kohn` 0, `Nirenberg` 0, `anti-Weyl` 0 and `standard symbol` 1 across 30 files, and `the standard rule` 0 prior hits. Meanwhile the corpus does name a competing convention 300 lines earlier at `chapters/appH-microscopic-proofs.tex` L4164 - "\(\sigma^\mu=y^\mu+\epsilon a^\mu\) in the Weyl calculus of the constant block". The corrected formula is convention-specific - under the Weyl rule the correction is exactly half, which I measured at three k sets - so a reader who takes "the standard rule" to mean the Weyl calculus the book names will compute a different number and find the display wrong by a factor of 2. This also undercuts shape (b)'s stated justification at `proposals/352-composition-convention-clause/proposal-r1.md` L319 - "consistent with the paragraph, imports nothing new, names no convention the corpus has not" - because the payload text as written does not name the rule it uses.

**Required action.** Repair the clause at both sites so that it states which derivatives fall on which factor. The smallest fix needs no new physics and names no convention, so it does not escalate the package to STRUCTURAL. See the Corrected snippet section. If instead the researcher prefers to name the convention explicitly (Kohn-Nirenberg), that is a notation-scope statement about the book, which the proposal itself at L856-858 assigns to the fundamentality agent and which would make the package STRUCTURAL with a mandatory 3(c) full scan; that is an author decision, not a researcher wording choice. I flag this as RESEARCHER-DECISION only for the wording, and the author owns the naming option.

### MAJOR-2 - the payload re-asserts an unboundedness clause that is false on a hyperplane of k-space

**Severity:** major. **Location:** `proposals/352-composition-convention-clause/payload_src_r1.tex` L10-11, replacing `chapters/appH-microscopic-proofs.tex` L4468-4469.

**Finding.** The payload ends `The symbol is still an unbounded` / `polynomial in \(y\) at fixed \(k\ne0\).` This is inside the replaced block, not merely preserved: the corpus clause at L4468-4469 is "every Moyal correction vanishes: the symbol is an unbounded polynomial" / "in \(y\) at fixed \(k\ne0\)."

**Reason.** The composition symbol's y-gradient is `∇_yσ_{P_1}/L`, because the correction is y-independent. I measured `∇_yσ_{P_1} = (−4k_1^2, 0, 0, 0)` at the corpus witness, `(−56k_1^2/3, 0, 0, 0)` at MYW1 and `(−24k_1^2, 0, 0, 0)` at MYW2. This vanishes identically on the hyperplane `{k_1 = 0}`, where the composition symbol is y-independent and hence bounded in y. The hyperplane minus the origin is a 3-dimensional set of nonzero k, so the quantifier "at fixed `k\ne0`" includes points where the clause is false. The degree statement is true and I verified it: y-degree of `σ_{P_1}` is 1 at all four κ and both of my own weight sets. The pointwise-in-k unboundedness is not. Mitigation, stated plainly so the author can weigh it: the clause is inherited from merged text rather than introduced here, no conclusion depends on it, and the load-bearing unboundedness is the concentration step at `chapters/appH-microscopic-proofs.tex` L4639 - "in \(t\). This is the concentration step, derived rather than measured." - which the payload does not touch. The proposal's own claim table is also accurate on this point: L455 claims only that "the composition symbol keeps y-degree 1", and L456 claims the conclusion is "unaffected", neither of which asserts unboundedness at every nonzero k. The defect is in the payload text, not in the analysis.

**Required action.** Scope the clause. One clause, no new physics. See the Corrected snippet.

### MAJOR-3 - the 351 review's M4 is partly false and its snippet must not be integrated (record correction, no chapter change)

**Severity:** major, on the record. **Location:** `proposals/351-different-free-part-or-no-neumann/review-r1.md` L116, L122 and L231-238.

**Finding and reason.** As set out in the adjudication above. M4's L116 identifies the corpus's reason as the Weyl reason on the strength of a formula that is the one-sided rule; L122 asserts "Weyl composition equals the pointwise quotient exactly", which I measured to be false at three k sets; and the evidence it cites, pack C1, checks a rule whose docstring mislabels it: `proposals/351-different-free-part-or-no-neumann/verify_351_r1.py` L176 - "derivatives fall on f and the k derivatives on g, as the Moyal". Note that the same docstring at L177-179 correctly warns that the y-space `moyal` "is NOT the composition symbol of two symbols", so the 351 pack knew about the y-space versus phase-space distinction and then attached the Moyal name to the one-sided phase-space rule. The 352 proposal is correct on all three points.

**Required action.** Correct the 351 review record: M4's headline stands, its Weyl identification and its Verification sentence do not, and its snippet at L231-238 is not to be integrated. This is a gatekeeper-output correction, so no `chapters/` change is needed and no status label is involved. I record it under FLAGS `PRIOR-CLAIM-ERROR` because a previously issued gatekeeper claim is wrong.

### MINOR-1 - stale self-documentation in the pack

`proposals/352-composition-convention-clause/verify_352_r1.py` L37 - "NOT ESTABLISHED HERE, and not claimed: the Kohn-Nirenberg to Weyl symbol bridge" and L40 - "different sign convention); all three are recorded in proposal-r1.md as UNRESOLVED" still record the bridge as unresolved. The proposal at L374-408 resolves it at `c''/4` and `verify_352_r1_bridge.py` decides it. A reader of the script alone gets the wrong record. Fix the docstring.

### MINOR-2 - an unsupported associativity sub-claim

`proposals/352-composition-convention-clause/proposal-r1.md` L279 - "a standard quantization: it is not KN, not Weyl, not anti-KN, and it is not associative in the" asserts the one-sided rule is not associative. My tests do not support this: 1547 structured triples plus 4508 random one-dimensional triples at orders 8 and 10, all associative, zero counterexamples. I initially believed the claim too, from a hand computation in which I dropped a power; re-checking showed the rule is associative on every triple tested. Strike the clause, or supply a proof or counterexample. The main claim - that the rule is not a standard quantization - is independently verified without it and stands.

### MINOR-3 - a character count labelled as bytes

`proposals/352-composition-convention-clause/survey_352_r1.py` L33 - "% (len(files), sum(len(t) for t in texts.values())))" sums `len(t)` over UTF-8-decoded text, which is a character count, while the printed label says bytes. The on-disk total is 2326232 bytes against the reported 2326226, a six-character gap from 22190 CRLF pairs counted as one character each. The substantive counts are unaffected. Relabel the output or count bytes.

### MINOR-4 - a wrong count in the notation survey

`proposals/352-composition-convention-clause/proposal-r1.md` L791 - "tokens against the corpus and passes, and `\nabla` itself has 102 hits with `\nabla_y` used at" records 102 hits. The corpus has 215 occurrences of the substring (145 in appH) and 130 on a word-boundary regex. The substantive parts of D6 are confirmed and are what matter: `\nabla_k` has 0 prior hits, `\nabla_y` has 1 at `chapters/appH-microscopic-proofs.tex` L3971, and `\nabla H_1\cdot\nabla H_2` appears at L4105. Correct the 102.

### MINOR-5 - no baseline compile artifact in the pack

The proposal asserts at L462 a baseline with identical numbers but ships neither the command nor the output. I produced it (see above). Add the baseline command and its output to the reproduction pack so the next reader does not have to.

### MINOR-6 - two different pairing conventions inside the pack

Group D's one-sided rule contracts with `θ_0` while group H's antisymmetrized product uses the δ pairing. The conclusions are pairing-independent and I verified the important ones both ways, but the pack should say so explicitly, because a reader comparing D1 with H3 will otherwise think they share a pairing. My own first attempt at `moyal_anti` copied the θ_0 contraction and produced a y-dependent result that looked like a refutation; it was my bug, and the δ pairing is the correct one for the antisymmetrized Moyal product.

### Observation, not a finding

`chapters/appH-microscopic-proofs.tex` L4465 equates an operator-valued expression to a function: "L4465 - \"\(\sigma_{P_1}(y,k)=e^{-\mathrm ik\cdot y}P_1e^{\mathrm ik\cdot y}\) is\"". The standard reading is "applied to 1", which is the reading the proposal itself uses and which my conjugation-on-1 check reproduces. Pre-existing, preserved verbatim, not worsened by this package.

## Scope of what is established

**Established by this package, and re-derived by me independently.** The KN composition symbol of `P_0^{-1}P_1` is `σ_{P_1}/L − i∇_k(1/L)·∇_yσ_{P_1}`, verified rule-free by direct solution of the constant-coefficient equation at four weight and κ configurations. The corpus's stated vanishing reason is false under both the KN rule and the genuine antisymmetrized Weyl product, and holds only under a one-sided rule the corpus never names. The Weyl composition correction is nonzero and exactly half the KN one. The bridge's second-order coefficient is `c''/4`, with `c''/6` and `−c''/4` wrong, and it is not load-bearing for Problem A. Conjugation-on-1 is the KN symbol and differs from Weyl ordering by `c'/2`. The correction is y-independent, k-homogeneous of degree −1, and preserves y-degree 1, so the Shubin mapping claim and the concentration step are unaffected. `P_0^{-1}` is a Fourier multiplier because `P_0` has constant coefficients.

**Conditional or scoped, and how.** The corpus-absence claims (rows 9 and 10 of the claim table) are corpus facts over the searched classes, not theorems about pseudodifferential analysis; the proposal says so at L459-460 and L917-918, and I confirm the scan. Shape (c) is refuted **for this paragraph** only; it says nothing about whether some other paragraph should use a Weyl symbol, and on this witness the two symbols coincide, so shape (c) would have been a numerical no-op here. The unboundedness of the composition symbol in y holds wherever `∇_yσ_{P_1} ≠ 0` and fails on `{k_1 = 0}`. The corrected statement is a statement about the composition symbol of `P_0^{-1}P_1` under the rule the paragraph's own L4465 definition fixes; it is not a statement about the Weyl calculus the corpus names at L4164, where the correction is half as large.

**Derivation status.** This is a correction package, not a derivation. It is DERIVED in the sense that the corrected identity is proved and re-proved rule-free, and PROGRAMME-CONDITIONAL in the sense that nothing here closes anything. Problem A remains `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.` with `Completion: PROGRAMME CONDITIONAL.` No status, priority, completion classification, Chapter 17 scope or core assumption is touched, and nothing here makes spacetime or the metric fundamental - emergence is preserved.

**What remains open, ranked.** (1) **Most promising: the composition-convention gap itself.** The book defines symbols by KN conjugation at appH L4465 and names the Weyl calculus at L4164, and never states which rule composes symbols. The corrected text now makes this consequential rather than latent, because the correction differs by a factor of 2 between the two. A one-clause convention statement would remove a real ambiguity and unblock every future convention-sensitive pseudodifferential statement in the book. Per the proposal's own analysis at L854-858 this is a notation-scope decision belonging to the fundamentality agent, and it would make the package STRUCTURAL with a mandatory 3(c) full scan - so it is an author decision, and I am not proposing it as research. (2) **The `{k_1 = 0}` hyperplane.** If any downstream argument needs unboundedness at a specific k, that k must be checked off the hyperplane. Nothing in the current chain does; the concentration step is unaffected. (3) **The bridge machinery becomes load-bearing only for y-degree-2 symbols.** It is closed and correct, and the natural next use is any future step whose symbol has y-degree 2, where the `c''/4` coefficient would enter. (4) **Lowest priority: the associativity sub-claim**, which should be struck or proved.

## Recommended disposition

**Revise, then integrate.** Do not integrate the payload as it stands. The mathematics is sound and the package is worth integrating - it removes a false reason from two sentences in a critical-path chain and, at site 2, replaces a non-sequitur with a correct grounding. Apply the two payload-text repairs in the Corrected snippet, fix MINOR-1 and MINOR-2 in the proposal and scripts, and re-run the generator and the certificate; the repairs are prose-only and change no mathematical content, so no re-derivation is needed beyond a byte-level re-pin of the anchors. MINOR-3 through MINOR-6 are record hygiene and can ride along or be deferred.

Two sequencing conditions before integration. First, the 3(a) full-scan debt must be discharged by a dedicated chain or explicitly waived by the author, as stated in Source reading; my review is not a full scan and is not a waiver. Second, the integrator must run `scripts/build_check.py` against the real tree after integration, because the out-of-repo certificate does not check the real tree, the real CRLF endings or the tracked-PDF restore.

The M4 record correction (MAJOR-3) should be issued independently of this package's integration, since the 351 review is a separate gatekeeper output and its snippet is a live integration hazard.

## Corrected snippet

Both repairs are prose-only. No new physics, no new assumption, no new convention name, and no change to any displayed formula. The site-1 display is unchanged and remains `σ_{P_1}/L − i∇_k(1/L)·∇_yσ_{P_1}`.

**Site 1**, replacing `payload_src_r1.tex` lines 2-3 (MAJOR-1) and lines 10-11 (MAJOR-2). Current text, verbatim from the payload:

```latex
which is \(y\)-independent but \(k\)-dependent, so under the standard rule the
derivatives fall on \(1/L\) and not on \(\sigma_{P_1}\), and the composition
does not have the pointwise symbol.
```

Proposed, keeping the line length inside the right-margin discipline and introducing no new notation beyond what the display already uses:

```latex
which is \(y\)-independent but \(k\)-dependent, so the composition does not
have the pointwise symbol: in the rule for the symbol defined above, the
\(k\)-derivatives fall on \(1/L\) and the \(y\)-derivatives on \(\sigma_{P_1}\).
```

and the closing sentence, currently:

```latex
The symbol is still an unbounded
polynomial in \(y\) at fixed \(k\ne0\).
```

proposed, scoped to where it is actually true:

```latex
The symbol is still a polynomial of degree one in \(y\), hence unbounded in
\(y\) wherever \(\nabla_y\sigma_{P_1}\ne0\).
```

**Site 2**, replacing `payload_src_r1_site2.tex` lines 2-3 (MAJOR-1). Current text, verbatim:

```latex
make the composition pointwise: under the standard rule the derivatives fall on
\(1/L\) instead, and the correction is nonzero but \(y\)-independent.
```

Proposed:

```latex
make the composition pointwise: the \(k\)-derivatives fall on \(1/L\) and the
\(y\)-derivatives on \(\sigma_{P_1}\), so the correction is nonzero but
\(y\)-independent.
```

If the researcher instead wants to name the convention, the minimal accurate naming is to replace "the standard rule" with "the Kohn-Nirenberg rule" at both sites. That is accurate - I verified conjugation-on-1 is the KN symbol at all four κ - but it introduces the words "Kohn" and "Nirenberg" into the corpus for the first time, and by the proposal's own argument at L854-858 that is a notation-scope statement for the author and the fundamentality agent, not a researcher wording choice. I record both options and do not choose between them; my recommendation is the unnamed version above, because it is the smallest text that makes the stated reason true and it keeps the package out of STRUCTURAL scope.
