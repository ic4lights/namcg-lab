> **Provenance note (orchestrator, 2026-12-28).** The task output file for this review was empty (a known failure mode in this environment), so this file is a transcription of the gatekeeper's reply as delivered to the orchestrator, not an extraction from the raw transcript. The agent had not fully terminated at transcription time (it had stopped with background work of its own still running), so this may be an interim capture; if a later notification supersedes it, that version is authoritative. HTML entities from the delivery channel have been converted back to their literal characters.

VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: PRIOR-CLAIM-ERROR, RESEARCHER-DECISION | PROGRESS: improving | OPEN: 2/1

## Verdict

The mathematics of package 316 r2 is sound and every number reproduces under my own independent code, but the shipped payload carries two blocking cross-referencing defects — its own opening referent points at the wrong paragraph, and the chosen insertion point silently breaks 18 existing numeral-qualified ordinal references inside Problem A — so it must not be spliced as it stands.

## Source reading

**Digest + targeted reads. The mandatory full scan (protocol 3(a), ordinal 227) was NOT completed and I do not claim it.**

- `python scripts/make_digest.py --check` prints `DIGEST CURRENT`, but per the known behaviour of this permanently-dirty tree that is vacuous evidence of freshness; I re-hashed the anchor myself and it matches the orchestrator's pin.
- Manifest: 30 files under `chapters/`, 2,229,329 B total. `chapters/appH-microscopic-proofs.tex` alone is 1,788,675 B. A genuine full read of every manifest file is not completable in this review's budget, so I state "digest + targeted reads" explicitly rather than implying otherwise.
- What I did do across the whole manifest: a mechanical terminology/claim sweep over all 30 `chapters/**/*.tex` files (results below), plus a full structural analysis of `chapters/appH-microscopic-proofs.tex` (all 296 `\paragraph` openings, all 12 `\section` boundaries, all 116 numeral-qualified ordinal references).
- Full reads of the passages the payload depends on: `chapters/appH-microscopic-proofs.tex` L2714–2782, L2881–2960, L2928–2940, and the Problem A ledger entry L12–30; `chapters/ch17-agenda.tex` §§`sec:ch17-order` and `sec:ch17-done`.
- No file was unreadable. `reports/ledger.md` has no 316 entry yet (r2 is not integrated), which is expected.

## Claim under review

Round 2 of `proposals/316-omega-eps-quasi-free-state` ships one 2318-byte CRLF payload (`payload_316r2.tex`, sha256 `0c697ef58663d21aa248a09b1e254e191ba66aa35e1e2663b316d0ebe166332b`) to be inserted immediately before `chapters/appH-microscopic-proofs.tex` L2932. It records, for the first-order deformed Gaussian operator at the constant block with one mode and \(b_2=0\):

- **E1** — \(\mathcal O_\epsilon^{\mathrm T}C_0\mathcal O_\epsilon=\mathrm{diag}(M_\epsilon^{-1/2},M_\epsilon^{1/2})\), \(M_\epsilon=O_\epsilon^{\mathrm T}\Delta_\Pi O_\epsilon\);
- **E2** — the creation block \(\beta_\epsilon^{\mathrm{cr}}=\tfrac12(O_\epsilon-\Delta_\Pi^{1/2}O_\epsilon\Delta_\Pi^{-1/2})\), vanishing at \(O_\epsilon=1\) or \([O_\epsilon,\Delta_\Pi]=0\);
- **E2b** — at every finite matrix size the mean number operator of \(\omega_0\) in \(\omega_0\circ\alpha_\epsilon\) equals \(\mathrm{Tr}(\Delta_\Pi^{1/2}(\beta_\epsilon^{\mathrm{cr}})^{\mathrm T}\Delta_\Pi^{-1/2}\beta_\epsilon^{\mathrm{cr}})\);
- **N1 (bounded)** — for \(\Xi=[T_\kappa,1_R]\) with \(\kappa\) on pairs at separation \(b\) crossing \(\partial R\), that sum is quadratic in \(\epsilon\) on the range computed and increases under lattice refinement at fixed box for \(n\le256\) (d=1), \(n\le12\) (d=2), \(n\le8\) (d=3);
- two new bounded relaxations: physical-width smoothing leaves the appH-L2765 class (residual 0.375–0.780), while a within-class windowed weight keeps residual 0 and monotonicity (growth 1.852 vs 1.841 sharp).

The payload closes by denying a continuum state, a continuum finite-energy vector state, quasi-equivalence, \(b_2\neq0\), higher orders, and closure of Problem A.

**Original target** (proposal-r2.md): derive \(\omega_\epsilon\) on \(\mathcal A^J_R\) as a state on a single Hilbert space in the continuum limit, from the matrix theory, and show it is a finite-energy vector state for the deformed operator.

**Problem A ledger entry, quoted verbatim** from `chapters/appH-microscopic-proofs.tex` L15–24:

> **Ledger label.**
> Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label.
> Completion: PROGRAMME CONDITIONAL. The target is the Problem~A item
> of Section~\ref{sec:ch17-done}: Assumption~\ref{ass:dictionary}
> derived, or the chains of the other critical-path problems re-derived
> without invoking it. Neither is achieved; the general
> matrix-to-modular map, a sub-problem of the second for the chains
> that use the algebra of Definition~\ref{def:rhoD}, remains unproved. A scope-limited Presentation-B model may retain
> Assumption~\ref{ass:dictionary} and claims no derivation from the
> matrix model.

`chapters/ch17-agenda.tex` §`sec:ch17-done`, item 1, verbatim: "Problem~A: Assumption~\ref{ass:dictionary} is derived, or the chains of the other items are re-derived without invoking it. Renaming the same map does not meet this item." The current critical-path set is A, B, C, D1, E, F, G-derived, N; H, I, J optional. The payload touches no status, priority, completion classification, assumption or scope statement, and proposes no label change. `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.`

## Checks performed

**Anchor and insertion mechanics (direct verification).** Anchor at L2932 is the single 149-byte line `\paragraph{The points where \(b\) is tangent to \(\partial R\) in the first-order change of \(P_\omega\) (derivation within the class; not closure).}`; PRE sha256 `95739b48…`, 1,788,675 B, CRLF 10,714, bare LF 0. `build_316r2.py` re-run: `BUILD OK`, `custom guards: CLEAN`, `payload guards: CLEAN`, **31 CTRL-FIRED** (11 custom + 20 kit), 0 CTRL-MISSED, `PRE 95739b48… 1788675 B`, `INS sha1 f0713ac4… 2318 B CRLF=36`, `POST sha1 7a516e09… 1790993 B`, delta **+2318** exact, anchor PRE line 2932 → POST line 2968. Payload is 2318 B, CRLF 36, bare LF 0, byte-identical to the proposal's quoted text.

**Shared tooling (author-approved 2026-11-29).** `python scripts/payload_kit.py selftest` → `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`.

**Compile certificate (direct verification).** `cert_316r2.py` re-run, exit 0: out-of-repo copy of the spliced tree, `7a516e09104d0ae75df07af719e2f231865078a6 chapters/appH-microscopic-proofs.tex (1790993 B)`, sequence pdflatex/bibtex/pdflatex/pdflatex `rc=[0,0,0,0]`, 0 undefined citations, 0 undefined references, 0 multiply defined, 0 bibtex warnings, **Overfull hbox: total 0, > 2.0pt 0, max 0.000pt**, 706 pages, both probes found exactly once, `git diff --check rc=0`, injected-trailing-space control FIRED (rc=2), scratch trees removed. `CERT PASS`. Right-margin directive satisfied on the actual POST bytes.

**Reproduction pack.** `verify_316.py` → 56 checks, 0 failures. `worst_316.py` → `worst over all three identities: 1.258e-12` at (d=1, n=64, m=6, ε=0.1); worst C/J reduction 7.433e-14 at (3,8,1,0.3) — claim 5 confirmed. `nums_316.py` at (1,8,2,0.3) → ⟨N⟩ 0.01530333048, swapped 0.1140367793 (rel 6.452), plain Frobenius 0.0306848926 (rel 1.005), wrong conjugation 0.2262 abs / 0.1665 rel — reproduces round 1 exactly. `explore_316.py` at its default (1,6,2,0.3) → `fro_beta = 0.017906649387990563`, `tr_bTb = 0.01790664938799056`, `Nmean_direct = 0.010850639277948382`, `reduction_J_err_wrong_order = 0.18219213636228676`. `smooth_316.py` → sharp 0.0385991/0.053786/0.0710711, growth 1.841, residual 0; W=0.05 growth 1.149; W=0.10 growth 1.527; W=0.20 growth 1.482; residuals 0.375–0.780. `window_316.py` → δ=0.020 gives 2/3/6 weighted pairs, 0.0301991/0.0405423/0.0559194, growth 1.852, monotone, residual 0; δ=0.005 degenerate (0 pairs).

**M3 settled by execution, as instructed.** I ran `explore_316.py` at (1,6,2,0.3) myself. Both numbers the researcher defended are real, reproducible outputs there: 0.0179066 is `fro_beta` = `tr_bTb` = Tr(βᵀβ), *not* ⟨N⟩ (0.0108506 there); 0.18219 is `reduction_J_err_wrong_order`. Round 1's figures were also correct — but at the point round 1 tested, (1,8,2,0.3), where plain Frobenius is 0.0307 and the wrong-conjugation error is 0.2262/0.1665. So the round-1 findings were right about *which point* the numbers belong to, and the researcher is right that the numbers were never invented. The defect was provenance/labelling, and `proposal-r2.md` L23–28 and L218–224 now name the point explicitly. Rule 7 satisfied.

**Independent re-derivation (my own code, `/tmp/gk316r2/gk2.py`, not importing the pack).** 14-point off-default grid extending round 1's seven, spanning d=1,2,3, m=1…6, ε=0.05…2.0:

- E1 max error ≤ 2.1e-13;
- relative discrepancy between the mode-sum ⟨N⟩ and the Shale trace ≤ **3.06e-12** (worst at (1,10,1,0.05));
- the structural identity \([\Xi,1_R]=T_w\) holds with relative residual **exactly 0** at all 14 points;
- \(O_\epsilon\) orthogonal and \(\mathcal O_\epsilon\) symplectic to ≤ 5.6e-16; \(\beta=0\) at \(O_\epsilon=1\) to ≤ 2.8e-15.

I re-derived the identity algebraically rather than taking it on trust: with \(P=1_R\), \(\Xi=[T,P]\), \(P^2=P\) and \(PTP=0\), one gets \([\Xi,P]=TP+PT\); and when \(T\) is supported entirely on pairs with exactly one endpoint in \(R\), \(TP+PT=T\) entrywise. That is *why* the residual is exactly 0, and it also explains claim 3 structurally: a ramp makes \(\mathrm{diag}(\chi)\) non-idempotent, so the residual measures precisely the loss of the projection hypothesis at appH L2765. I reproduced the smoothing residuals 0.375/0.375–0.462/0.742–0.780 and the sharp growth 1.841 with my own construction. For claim 4 I reproduced the researcher's window convention (\(|y+m/2-n/2|\le\delta n\), giving 2/3/6 pairs) and confirmed the restricted weight is still "a bounded weight \(w\) on the crossing pairs" in the sense of appH L2902, so it is genuinely inside the class.

ε-scaling check: at fixed (d,n,m), S/ε² is stable to ~2% over ε∈[0.05,0.6] (e.g. d=1,n=10,m=1: 0.21050, 0.21041, 0.21004, 0.20942, 0.20613), so "quadratic in ε on the range computed" is a correct leading-order statement.

**Notation and terminology census (direct verification).** `\beta_\epsilon^{\mathrm{cr}}` 0 prior occurrences; `\mathcal O_\epsilon` 0; `M_\epsilon` 0; `\beta_\epsilon` exactly 1 in the whole book (appH L3069, the algebra map \(\omega_0\circ\beta_\epsilon\)) — M6's `\beta_\epsilon` collision is genuinely avoided. `J_0` removed from the payload entirely in favour of "the \(\pm\mathrm i\) eigenspace splitting", with `\pm\mathrm i` 20 occurrences confirming house spelling — M6's second collision genuinely avoided. `C_0` 89 occurrences (pre-existing, inherited, not created here). `Hilbert--Schmidt` 74; `number operator` 3; `mean number` 0; `Shale` 0; `Stinespring` 0; `creation block` 0; `quasi-free` 7; `crossing` 12; `lattice spacing` 4; `complex structure` 12; `closes nothing in` 8; `close nothing in` 80; `PROGRAMME CONDITIONAL` 104. **`one-particle metric`: 0 occurrences in the entire book** (see M1 below). No `\label` in the payload; no new references; the certificate confirms 0 undefined references on the spliced file.

**Anchor-adjacent structure (direct verification).** `\paragraph` blocks in the region: P_c L2627, P_d L2683 (items (i) L2689, (ii) L2699 "No gap; the derivative on each line", (iii) L2714, (iv) L2720 "The Poisson expansion", (v) L2736 "Modes with \(b_J=0\)", (vi) L2747 "Replica data"), P_e L2759 (items (i) L2765, (ii) L2770 "The half-space", (iii) L2782, (iv) L2796), P_f L2813, P_g L2883 (items (i) L2888, (ii) L2902 "Modes with \(b_2=0\)", (iii) L2916), P_h L2932.

## Findings

### B1 — blocking — payload line 3: the referent is wrong, and the error originated in review-r1

`proposals/316-omega-eps-quasi-free-state/payload_316r2.tex` L3 reads `Keep the notation of item~(ii) of the third preceding paragraph, with`.

**The appendix's counting convention is now settled, and it is `\paragraph`-block counting, not blank-line-block counting.** Seven independent exact resolutions, each of which matches on content and not merely on position:

| site | reference | resolves to | match |
|---|---|---|---|
| L2884 | "the three preceding paragraphs" | P_d L2683 | yes |
| L2888 | "On each line of item~(ii) of the third preceding paragraph" | P_d item (ii) L2699 | title is "No gap; the derivative **on each line**" |
| L2898 | "In the **Poisson expansion** of item~(iv) of the third preceding paragraph" | P_d item (iv) L2720 | title is "**The Poisson expansion**" |
| L2913 | "the **decomposition** taken in item~(vi) of the third preceding paragraph" | P_d item (vi) L2747 | "Replica data", states the decomposition |
| L2914 | "the **identity of restricted states** of item~(i) of the second preceding paragraph" | P_e item (i) L2765 | L2768 reads "This is an identity of restricted states" |
| L2933 | "the four preceding paragraphs" | P_d, P_e, P_f, P_g | yes |
| L2934 | "\(\kappa=0\) by item~(v) of the fourth preceding paragraph" | P_d item (v) L2736 | L2738 reads "so \(\kappa=0\)" |

House style for a one-back reference is the bare "the preceding paragraph", attested verbatim at L2760 ("Keep the notation of the preceding paragraph"), L2768 ("item~(vi) of the preceding paragraph") and L2902 ("item~(ii) of the preceding paragraph").

From the payload's position the preceding `\paragraph` blocks are P_g (1st), P_f (2nd), P_e (3rd). So "item~(ii) of the third preceding paragraph" denotes **P_e item (ii) = "The half-space"** (L2770–2780), which defines neither the map \((f,g)\mapsto(O_\epsilon f,O_\epsilon g)\) (L2905), nor \(C_0\) (L2911), nor \(\alpha_\epsilon\) (L2906), nor \(O_\epsilon\) (L2903), nor \(\sigma\) (L2905). The payload's own clause "the map \((f,g)\mapsto(O_\epsilon f,O_\epsilon g)\) **of that item**" is therefore false as shipped. The intended referent is **P_g item (ii) = "Modes with \(b_2=0\)"** (L2902–2914), which contains every symbol the payload uses: \(\Xi\), \([\Xi,1_R(J)]=T_w\), \(O_\epsilon\), \(\hat P_\epsilon\), the map, \(\alpha_\epsilon\), \(\sigma\), \(C_0\). That is the **first** preceding paragraph.

**Origin of the error, stated plainly:** `review-r1.md` finding m6 instructed this exact string ("item (ii) is the third preceding paragraph relative to the insertion point. Use 'item~(ii) of the third preceding paragraph'"), using a blank-line-block count. The researcher implemented my instruction faithfully. This is my error, not the researcher's, and it is why `PRIOR-CLAIM-ERROR` is flagged.

**Required action.** Change payload L3 to `Keep the notation of item~(ii) of the preceding paragraph, with` (42→36 bytes; payload 2318→2312 B). This requires no new physics and no new assumption; it is a referent fix to attested house style. **It must be shipped together with a correction to `build_316r2.py`**, whose `REQUIRE` entry `('m6-referent', b'item~(ii) of the third preceding paragraph')` and whose structural check at L139–148 currently split on `CRLF+CRLF` (blank-line blocks) and assert `_paras[-3]`. As written the guard *enshrines* the wrong string and would either reject the corrected payload or pressure the integrator to keep the wrong text.

### B2 — blocking — the insertion point breaks 18 existing references on 17 lines

Because the convention counts `\paragraph` blocks, inserting one `\paragraph` block before L2932 shifts the referent of every later numeral-qualified ordinal whose window reaches back to L2932 or earlier. I computed the affected set exactly: of the 116 numeral-qualified "N preceding paragraph(s)" references in `chapters/appH-microscopic-proofs.tex`, 95 lie after L2932; of those, 77 target a paragraph after the insertion point and are unaffected, and **18 on 17 distinct lines are broken**:

| line | N | current referent opens at | required change |
|---|---|---|---|
| 2933 | 4 | L2759 (P_e) | four to 5 |
| 2934 | 4 | L2759 (P_e) | fourth to 5 |
| 2956 | 3 | L2813 (P_f) | third to 4 |
| 2965 | 4 | L2759 | fourth to 5 |
| 2969 | 4 | L2759 | fourth to 5 |
| 2971 | 3 | L2813 | third to 4 |
| 2971 | 2 | L2883 (P_g) | second to 3 |
| 2977 | 3 | L2813 | third to 4 |
| 2978 | 2 | L2883 | second to 3 |
| 2984 | 2 | L2883 | second to 3 |
| 2990 | 5 | L2759 | five to 6 |
| 2993 | 2 | L2932 (P_h) | second to 3 |
| 2999 | 5 | L2759 | fifth to 6 |
| 3005 | 3 | L2883 | third to 4 |
| 3006 | 5 | L2759 | fifth to 6 |
| 3033 | 2 | L2932 | second to 3 |
| 3037 | 2 | L2932 | second to 3 |
| 3063 | 3 | L2932 | third to 4 |

All 18 are inside Problem A (L2933–L3063); there is no `\section` boundary between L2932 and L3470, so the chain is contiguous. The two references that genuinely count across a section boundary (L9910, N=10, section G) are unaffected because their windows stay far downstream. Note that L3202 (N=2) is **not** affected — its target lies after the insertion point; my earlier working count of 19 was one too many and the exact figure is 18.

The researcher flagged this, declined to guess, and asked me to settle it (`proposal-r2.md` L32–35, L434–438, L534–546). Settled: the convention is `\paragraph`-block counting, the payload's own L2933/L2934 casualties are real, and there are 16 more. Their reasoning in "Special instructions" item 1 was wrong on the evidence — they asserted that L2898 must resolve to the block containing L2842 "(iv) The frozen cone"; in fact L2898 resolves to P_d item (iv) "The Poisson expansion", exactly three `\paragraph` blocks back, which is what makes the sentence make sense.

**Required action (researcher's choice, RESEARCHER-DECISION).** Either (a) ship the 18 ordinal increments above with the payload — mechanical, fully verifiable, but it edits 17 lines of existing correct text; or (b) re-anchor the payload to a position with zero collateral. I do not choose between them; (a) touches more existing text and (b) changes the logical position of the record. Whichever is chosen, the integrator must re-derive the affected set from live bytes rather than from this table, since another chain's integration may have moved these lines.

### M1 — major — "the Hilbert--Schmidt norm in the one-particle metric of \(\omega_0\)" is not supported and is checkably misleading

Payload L21–23. Two problems.

First, **"one-particle metric" has 0 occurrences in the entire manuscript** (83 uses of "one-particle" across `chapters/`, none of them "metric"). The gloss introduces a term of art the book has never used, so a reader cannot check it against anything.

Second, the identification is not the one a reader would test. I verified numerically at (d=1, n=24, m=5, ε=0.7):

```
trace D^1/2 b^T D^-1/2 b   = 0.16618332758
||beta||_F^2               = 0.611530809715   ratio 0.2717
||D^1/4 b^T D^-1/4||_F^2   = 0.16618332758   ratio 1
||D^-1/4 b   D^1/4||_F^2   = 0.16618332758   ratio 1
```

So the trace *is* a Hilbert–Schmidt norm — but of the \(\Delta_\Pi^{\pm1/4}\)-conjugated \(\beta\), not of \(\beta\) "in a metric". The single-metric weighted form \(\mathrm{Tr}(\beta^{\mathrm T}\Delta_\Pi^{-1/2}\beta)\) that the gloss invites is a *different* number. As written the sentence states a checkable identification that does not hold in the natural reading.

**Required action.** Delete the gloss (smallest accurate record; no new physics, no new assumption). Optionally, if the norm statement is wanted, replace it with the identity I verified: the trace equals \(\lVert\Delta_\Pi^{-1/4}\beta_\epsilon^{\mathrm{cr}}\Delta_\Pi^{1/4}\rVert^2\). I do not recommend that option — it introduces a fractional power of \(\Delta_\Pi\) the manuscript does not otherwise use.

### m1 — minor — "quadratic in \(\epsilon\)" is a leading-order statement

My ε-scaling runs show S/ε² drifting ~2% over ε∈[0.05,0.6] at four (d,n,m). The payload's "on the range computed" qualifier makes this honest, and round 1 accepted the same phrasing, so no action is required; "behaves as \(\epsilon^2\) to leading order on the range computed" would be marginally more precise. Researcher's call.

### m2 — minor — repeated closing status clause

The payload's closing "…and closes nothing in Problem~A." repeats the clause that ends the immediately preceding paragraph, L2930 ("…derive the dictionary assumption, and close nothing in Problem~A."). The two are separated only by the payload body. CLAUDE.md asks for one scoped status sentence; consider dropping the payload's trailing clause, since the sentence before it already carries the same denial for the same problem. Wording choice — researcher's call.

### m3 — informational — "creation block"

0 prior occurrences in the book. Standard Bogoliubov vocabulary and the payload defines it by the displayed formula, so this is acceptable as it stands.

### Findings that are closed, with no action

- **M1 (r1)** — the unsourced 0.0118/0.0129/0.0146 and "factor ~3 at n=32" are struck from the payload; the payload contains no such figures. The only numerals in the payload are the three range bounds \(n\le256\)/\(n\le12\)/\(n\le8\), which I reproduced from `verify_316.py` P6, and "within half a lattice spacing", which I verified independently: \(|m/n-0.1|\le 1/(2n)\) holds at every d=1 point tested (n=16: 0.025 vs 0.03125; n=32: 0.0062 vs 0.0156; n=64: 0.0062 vs 0.0078; n=128 and 256 tighter). Rule 7 satisfied.
- **M2 (r1)** — the corrected statement is right and now dimension-aware: in d=2,3 with \(m=\max(1,\mathrm{round}(0.1n))\) the separation stays at one lattice site for \(n\le12\) / \(n\le8\), so the physical separation decreases with the box, while in d=1 it stays within half a lattice spacing of \(b\). Verified against the P6 rows.
- **M3 (r1)** — settled by execution as instructed; see above. The researcher's reconciliation is correct and round 1's figures were correct at their own point. Neither number reaches the payload.
- **M4 (r1)** — no divergence is asserted anywhere in the payload; the claim is growth under refinement plus an explicit denial of taking the continuum limit of the sum. Correct.
- **M5 (r1)** — the mean-number equality is scoped to "every finite matrix size" and the quasi-equivalence clause is gone. Correct.
- **M6 (r1)** — both symbol collisions genuinely avoided; verified by whole-book census.
- **m1, m2, m5, m7 (r1)** — "on the range computed", "over the ranges computed (…)", "the identity behind the covariances asserted above" (accurate: L2766 asserts exactly the covariances of the vacuum of \(-\partial_2^2+O_\epsilon^{\mathrm T}\Delta_\Pi O_\epsilon\)), and the precision figure moved to proposal text only. All correct. The `worst_316.py` figure 1.258e-12 reproduces exactly; my own grid's worst is 3.06e-12 at a point outside their sixteen, so their sentence "1.3e-12 or better across the sixteen tested points" is correctly scoped and round 1's 3.3e-12 was not contradicted so much as narrowed.
- **m4 (r1)** — `explore_316.py` provenance now correctly described; no 13-digit coincidence claimed.
- **m6 (r1)** — **reopened against me**; see B1.
- **m3 (r1)** — the contrast is correctly stated as a prefactor, not an exponent; my smoothing runs confirm growth 1.841 → 1.149/1.527/1.482.

## Scope of what is established

**Derived and verified (established identities, not conditional):**

- \([\Xi,1_R]=T_w\) for \(\Xi=[T_w,1_R]\) with \(1_R T_w 1_R=0=(1-1_R)T_w(1-R)\) and \(T_w\) supported on crossing pairs. I re-derived this algebraically (\([\Xi,P]=TP+PT=T\)) and confirmed relative residual exactly 0 at 14 off-default points across d=1,2,3. This is the load-bearing structural fact of the package and it is genuinely derived, not assumed.
- E1, E2, E2b as finite-matrix identities: E1 ≤ 2.1e-13, E2b ≤ 3.06e-12 relative over my grid; \(\beta=0\) at \(O_\epsilon=1\) and at \([O_\epsilon,\Delta_\Pi]=0\) to 1e-15; \(O_\epsilon\) orthogonal and symplectic to 1e-16. These hold as statements about the finite matrix model.

**Conditional / finite-matrix only:**

- The mean-number equality and the growth statement hold at finite matrix size on the tested ranges (\(n\le256\) d=1, \(n\le12\) d=2, \(n\le8\) d=3, ε≤2.0). The payload says so and denies the continuum limit. Classified correctly.
- "Quadratic in ε" is a leading-order statement (S/ε² stable to ~2% over ε∈[0.05,0.6]).

**Bounded results (new in r2, both verified by me independently):**

- Relaxation 2 (physical-width smoothing): leaves the appH-L2765 class. Residual 0.375–0.780, growth 1.841 → 1.149/1.527/1.482. This is the sharpest available localisation of which hypothesis in L2765 carries E1b — the projection idempotency, not the antisymmetry.
- Relaxation 1 (within-class windowed weight): residual stays exactly 0 and monotonicity survives; growth 1.852 vs 1.841 sharp. **The growth is therefore not an artifact of the crossing set having \(2m\sim0.2n\) elements** — it survives when the weighted set is thinned to a fixed physical window. This is a real constraint on the target and is correctly scoped as inside the appH-L2902 class.

**Open:**

- Problem A remains OPEN, CRITICAL PATH for the matrix-derived label, PROGRAMME CONDITIONAL. Nothing here derives Assumption~`ass:dictionary`, derives the general matrix-to-modular map, or constructs \(\omega_\epsilon\) as a state on a single Hilbert space in the continuum. No label change is proposed and none is made.

**Relaxations that could still favour the infrared / full-GR derivation, ranked (per the 2026-10-15 directive):**

1. **Most promising — attack the projection hypothesis directly.** The smoothing result isolates \(1_RT1_R=0=(1-1_R)T(1-1_R)\) with \(1_R\) an actual projection as the exact carrier of E1b. A route that constructs a *bona fide* projection (or a controlled approximate one with a quantified defect) compatible with the emergent region would convert the finite-matrix identity into something with a continuum claim attached. The residual 0.375–0.780 is the quantitative target to beat.
2. **Second — the windowed-weight result says the growth is prefactor-level, not exponent-level.** If the infrared derivation needs the Shale-type sum to stay finite, the question becomes whether *any* admissible weight on the crossing pairs gives a bounded sum under refinement. Relaxation 1 shows thinning buys a prefactor; a weight decaying fast enough in the separation might do better, and that is a well-posed question inside the existing class with no new assumptions.
3. **Third — extend the monotonicity evidence to larger \(n\) in d=2,3.** Currently \(n\le12\) and \(n\le8\), with the physical separation *decreasing* with the box, so the d=2,3 evidence cannot support any continuum statement. Larger d=2,3 runs would either strengthen or honestly weaken the "all three dimensions" clause.
4. **Least promising for the target — the \(\pm\mathrm i\) eigenspace / creation-block formulation.** It is clean and the identity is verified, but it is a restatement of the same finite-matrix fact and does not by itself move any missing step.

## Recommended disposition

**Do not integrate as it stands. Revise.** The package is mathematically sound and the reproduction pack, guards and compile certificate are all genuinely green under my own re-runs; the two blocking findings are cross-referencing defects, not mathematical ones. Both are cheap to fix relative to the value of the result.

- B1: one-word payload edit plus the matching guard/check correction in `build_316r2.py`. No new physics, no new assumption.
- M1: delete an unsupported gloss. No new physics.
- B2: researcher chooses between shipping the 18 ordinal increments and re-anchoring. This is a packaging/notation decision that changes no status, priority, completion label, Chapter 17 scope, critical-path set or core assumption, so it returns to the researcher, not to the author.

Re-run `build_316r2.py`, `cert_316r2.py` and `payload_kit.py selftest` after the edits, and re-derive the affected-reference set from live bytes before splicing.

## Corrected snippet

No new physics and no new assumption is needed for B1 or M1. Both corrections are referent/wording only.

**B1 — payload line 3.** Replace

```
Keep the notation of item~(ii) of the third preceding paragraph, with
```

with

```
Keep the notation of item~(ii) of the preceding paragraph, with
```

(42 → 36 bytes; payload 2318 → 2312 B; CRLF count unchanged at 36.) The attested forms are `chapters/appH-microscopic-proofs.tex` L2902 "item~(ii) of the preceding paragraph" and L2760 "Keep the notation of the preceding paragraph".

**B1 — matching guard correction in `proposals/316-omega-eps-quasi-free-state/build_316r2.py`.** The `REQUIRE` entry must become

```python
('m6-referent', b'item~(ii) of the preceding paragraph'),
```

and the structural check at L139–148 must count `\paragraph` blocks, not blank-line blocks, and must assert on the *first* preceding block. Corrected:

```python
# m6: verify the referent structurally, not by line number.  The appendix counts
# \paragraph blocks (attested at L2884, L2888, L2898, L2913, L2914, L2933, L2934);
# from the insertion point the FIRST preceding block must be the one whose item (ii)
# "Modes with b_2=0" defines O_\epsilon, the map (f,g)->(O_\epsilon f, O_\epsilon g),
# alpha_\epsilon and C_0.
_i = pre.index(anchor)
_head = pre[:_i].rfind(b'\\paragraph{')
_first = pre[_head:_i]
assert b'(ii) \\emph{Modes with \\(b_2=0\\).}' in _first, _first[:200]
assert b'(f,g)\\mapsto(O_\\epsilon f,O_\\epsilon g)' in _first, _first[-200:]
```

with an injected positive control proving the assert fires when the block is replaced by the P_e head (the "half-space" paragraph), per the generator join-guard discipline.

**M1 — payload lines 21–23.** Replace

```
\(\mathrm{Tr}\left(\Delta_\Pi^{1/2}(\beta_\epsilon^{\mathrm{cr}})^{\mathrm T}
\Delta_\Pi^{-1/2}\beta_\epsilon^{\mathrm{cr}}\right)\), the Hilbert--Schmidt
norm in the one-particle metric of \(\omega_0\), and it is finite there.
```

with

```
\(\mathrm{Tr}\left(\Delta_\Pi^{1/2}(\beta_\epsilon^{\mathrm{cr}})^{\mathrm T}
\Delta_\Pi^{-1/2}\beta_\epsilon^{\mathrm{cr}}\right)\), and it is finite there.
```

The trace expression itself is unchanged and independently verified; only the unsupported metric gloss is removed. (The optional replacement "which equals the Hilbert--Schmidt norm \(\lVert\Delta_\Pi^{-1/4}\beta_\epsilon^{\mathrm{cr}}\Delta_\Pi^{1/4}\rVert^2\)" is also verified — ratio exactly 1.000000 — but adds a fractional power of \(\Delta_\Pi\) absent from the manuscript, so deletion is preferred.)

**B2 — not supplied by me.** The choice between shipping the 18 ordinal increments in the table above and re-anchoring the payload is a packaging decision for the researcher; I have given the exact affected set and the counting rule, not a replacement derivation.