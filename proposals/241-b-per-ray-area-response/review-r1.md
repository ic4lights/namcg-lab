VERDICT: ACCEPT WITH REQUIRED REVISIONS | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/1

## Verdict

The core bounded obstruction is sound and independently re-derived — the item-240 certified per-ray root set does not determine the per-ray heat-trace constant via the Bessel-sum substitution, via the missing uniform zero channel — but the payload's stated regime criterion ("no channel below μ=1" for the sqrt regime, "a channel below μ=1" for the log regime) is contradicted by the proposal's own verification data and must be corrected before integration.

## Source reading

Digest + targeted reads. `scratch/digest.md` pin `721f6982fd816e9bf5dca15ef8c46920737f38d4` / 28,043 B verified live (360 CRLF; my first text-mode read under-counted by 360 B due to newline translation — raw byte count and sha1 match). Tree clean in `chapters/` (only `reports/ledger.md`, `reports/graph/frontier.yaml` modified; `proposals/241-*/`, `reports/sme-scout-20261219-0359.md` untracked — the expected bookkeeping set). HEAD `d1a0ba2c`, branch `local/gpu`.

**Full-scan position CONFIRMED.** The periodic 3(a) scan was discharged at ordinal 153, next due 158; item 241 at ordinal 156 < 158. No 3(c)/(d) trigger: the payload adds one conditional paragraph and one new display label; it changes no definition, assumption, scope statement or status passage; `chapters/` is clean. The frontier post240 record states the same ("the next periodic 3(a) full scan is due at ordinal 158"). No full scan performed or claimed.

Live pins all verified: appH `b6bc2d86…`/1,372,301 B/7,017 CRLF; ch17 `76e2d8bf…`/39,763 B; frontier `99f74d87…`/3,707,019 B; ledger `1adaf73e…`/1,191,156 B; proposal `a783a03e…`/31,506 B; payload `a93ff9ae…`/3,505 B; verify `ca7d8ae6…`/15,263 B; output `d71a177e…`/4,722 B; JOURNAL `795fa0c5…`/6,268 B; item-240 review-r2 `44b1e723…`/19,238 B; scout `93fe3b1b…`/48,952 B; s2 script `3f182933…`; all five `diag241_*.py` and the JOURNAL-pinned `explore241*.py` hashes match.

Hard-rule-1 re-reads done against the live tree: Problem B status L2202-2205 verbatim ("Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL."); missing step L2225-2234; Problem A missing step L2190-2197; item-235 classification L2236-2286; item-240 payload L2402-2474; computability record L2466-2469; "do not compute" closer L2469-2473; C4 n=2 closed form L2434-2442; flat-cone term L2542-2546; coefficient relation L2547-2551; first-order area response L2951-2960; the Bessel-orders mechanism at L2706 ("agrees to 10⁻¹² with a numerical sum over the Bessel orders |m+a|/n at twelve pairs"); ch17 L121-137 (Problem B criterion), L650-676 (order; ass:dictionary gating), L698-735 (critical-path list A, B, C, D1, E, F, G-derived, N). No discrepancies with the agenda or ledger.

## Claim under review

**Claim (bounded obstruction, negative-side):** the certified per-ray root set does not determine the per-ray heat-trace constant via the Bessel-sum substitution recorded at appH L2466-2469. Three facts: (1) universal sqrt divergence C_ray(X) = −(2π)^{−1/2}√X + O(1) on generic data; (2) mechanism = the missing μ=0 zero channel whose traced term e^{−x}I_0(x) ~ (2πx)^{−1/2} is non-integrable (tail ratio → 1.000); (3) a data-dependent log divergence where a sub-unit channel exists. Plus exact uniform reductions and a convergent σ=0 sub-family.

**Original target:** compute the per-ray area-response coefficient (clause T2 of the Problem B missing step). `Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL.` (appH L2203-2205, verbatim). The package delivers no coefficient, no T1, no T3, no closure; Problem B is untouched.

## Checks performed

**Reproduction pack (re-run, not trusted):** `python -I verify241_r1.py` — rc=0, output BYTE-IDENTICAL to `verify241_r1_output.txt`, 12/12 checks, 11/11 controls fired. `payload_kit.py selftest`: PASS (23 positive controls). No generator script exists (payload written with in-session byte-control assertions; JOURNAL log item 11). Full `payload_kit cert` deferred to r2 (items 238/239/240 precedent) — accepted with the r2 requirements below.

**Independent re-derivation (my own scripts, `scratch/gk241/`, not re-running the pack):**
- (a) Uniform multiplicity structure: tr M − 2 = −4 sin²(nπμ) to 1.1e-13 over 200 random μ at n=1,2,3,5; M(0) = [[1, 2nπ],[0,1]] shear (d=1); M(m/n) = I to 2.2e-13 for m≠0 (d=2). Analytically established.
- (b) Density match: per-ray positive roots density 3.966 (n=2, expect 4) and 1.983 (n=1, expect 2); the roots split each uniform lattice double-root into a tight pair (verified on my n=3 probe). Consistent with 2n (d=1) vs lattice n (d=2).
- (c) Deficit identity (the only non-theorem step): (n − S(x))/e^{−x}I_0(x) on the three generic sets at x = 50, 100, 200, 300, 500 gives 0.9965–0.9998, increasing toward 1 — independently confirmed on my own scans and at x values beyond the pack's.
- (d) Non-integrability: ∫₀^X e^{−x}I_0(x)dx = 2√(X/2π) + O(X^{−1/2}) (diffs −9.99e-3 → −2.49e-3 over X=100→1600). Established.
- Set-1 regime: C(X)+√(X/2π) = −0.1079, −0.1082, −0.1082 (spread 3.65e-4) — definitively sqrt regime at μ_min = 0.44884 < 1.
- σ=0 family: |C(400)−C(100)| ≤ 2.5e-14, C/d² ∈ [−0.079572, −0.079060] — convergence and second-order vanishing confirmed; the payload states only these, not the fit constant (instruction 4 honoured).
- Root-range policy: e^{−x}I_{x/2}(x)/e^{−x}I_0(x) = 4.5e-6 at x=100 (the "~5e-5" figure is a heuristic between x=50 and 100; the 2.2X+20 range is generous and adequate).
- s2 script re-run: twelve (n,a) pairs reproduce C(n,a) = B₂(a)/(2n) − n/12 to ≤ 6.85e-13 — consistent with the proposal's "<= 1.4e-11".

**Pack integrity/teeth:** the three documented first-run defects are honestly fixed — C2 rewritten analytically (sign-change scan genuinely fails on tangential uniform roots); ker_dim via the ‖M−I‖_F dichotomy (robust at simple roots); two inverted-polarity controls corrected. All 11 controls fire with teeth (injected errors, off-default parameters). Root-scan completeness verified for the pack's data: 0 roots missed at spacing 0.005 vs 0.0005 over the full integral ranges (R up to 1340).

**Payload bytes/mechanics:** 3,505 B, 16 CRLF, no lone LF/CR, no BOM, ASCII-only, trailing blank embedded, no triple CRLF; all 11 guard tokens present. Anchor count 1 at offset 352,780, period outside the closing paren, byte-copied. POST by independent splice: 1,375,806 B / sha1 `377ed4de…` / 7,033 CRLF — matches the prediction exactly; pure insertion, join context correct. Label `eq:per-ray-bessel-sum` absent as \label and \ref across 32 files; one \label, one \eqref, no \cite. Margin: researcher's minimal-document scan reports 0 overfull/underfull; full build is the integrator's job. Closer "...which remains open.\r\n\r\n" is distinct from the items 237-240 closers (verified against the L2285-L2495 closer landscape).

**Not verified / leads:** scout routes R2 (metric graph) and R3 (zeta-determinant) are leads only, not independently verified against primary sources — the proposal records them as such (claim #13); no citation is load-bearing; no BibTeX changes, so no citecheck required.

## Findings

**F1 — Severity: major (required revision). Location: payload line 8 (regime sentence 1) and line 13 (regime sentence 2).** The stated criterion is contradicted by the proposal's own data. Sentence 1: "When the root set carries no channel below μ=1 … the integral diverges." But all three sqrt-diverging sets carry channels below μ=1: verify C7/C8 set 1 has μ_min = 0.44884, and the researcher's own `diag241_dichotomy.py` cases 2-4 have μ_min = 0.97968, 0.99625, 0.97656 — all < 1, all sqrt-divergent (C(400) ≈ −7.95 vs predicted −7.979). Only μ_min ≈ 0.17 (the C9 case) and the σ=0 family (μ_min → 0) show the log regime. Sentence 2: "Where the data do carry a channel below μ=1, that deficit is cancelled … and a logarithmic divergence remains" — false for set 1 (μ_min = 0.44884 < 1, deficit NOT cancelled, sqrt regime, residual spread 3.65e-4). The parenthetical "so that tr M(0)≠2" is a false equivalence (μ_min < 1 does not imply tr M(0)=2; tr M(0)≠2 does not imply μ_min ≥ 1). The actual observed separator is whether the root set carries a channel shadowing the uniform zero channel (μ_min close to 0 relative to the lattice spacing), not μ=1; the exact threshold is not established by the checked data. **Required action:** restate both sentences in terms of the measured fact, bounded to the checked data (corrected snippet below). No new physics or assumptions.

**F2 — Severity: minor (required revision, mechanical). Location: payload line 14.** "each to 10^{-11} or better" is false for the twisted constant at (n,a) = (3, 0.2): the verify C6 diff is 1.40e-11 > 1e-11. **Required action:** "each to 1.5×10^{-11} or better" (or carry the proposal's "<= 1.4e-11").

**F3 — Severity: minor (optional clarification). Location: payload lines 2, 5, 8.** The equation's sum bound "∑_{μ_k>0}" (and "at a certified root μ_k>0") excludes the μ=0 channel, but the payload's uniform sentence includes it ("the root μ=0 has d=1 … so the sum is e^{−x}[I_0+2∑]"). Applied literally to uniform data the equation omits I_0 and does not reproduce the plane identity; the pack's own C5 includes the zero channel. The mechanism sentence resolves the intent, so this is not misleading, but the smallest-accurate-record standard favours consistency. **Suggested action:** write μ_k ≥ 0 in both places (immaterial for per-ray data, which have no zero root), or add a clause that the zero channel enters with d=1 when tr M(0)=2.

**F4 — Severity: minor (observation, proposal record). Location: proposal "The missing ingredient" section.** The limit-point/limit-circle record is cited as "L2274-2278"; it is actually at L2267-2273 (L2274-2278 is the τ=1, σ<0 branch statement). The Source-reading range L2255-2284 covers it. No manuscript impact.

**F5 — Severity: minor (observation, pack record). Location: verify241_r1.py C9-ctrl.** The control label says "the generic (mu_min>1) data" but generic[0] has μ_min = 0.44884 < 1. The control fires (teeth intact as a sqrt-vs-log discriminator) but the label repeats F1's mis-statement. Fix if the pack is touched in r2.

**F6 — Severity: minor (observation). Location: payload lines 13-15.** "The obstruction belongs to the representation and not to the class", "they locate the missing ingredient in the radial contribution at the apex of the sub-unit channel", and "inherited from the displacement of the certified roots from the uniform lattice" are stated declaratively, while the proposal's claim table classifies the representation-defect reading as conditional (#11) and the apex-mechanism as conjecture (#12). The supporting evidence (uniform constants reproduced; σ=0 convergence; limit-circle record at L2267-2273) is adjacent and genuine, and the final status sentence is correctly scoped, so I do not require a change; a hedge ("the evidence indicates…", "they point to … as the missing ingredient") would match the proposal's own classification. Researcher's wording call.

**F7 — Severity: minor (observation, context for future work).** The pack's root-scan policy (sign-change detection, fixed spacing 0.005) is complete for its three generic sets over the full integral ranges (verified 0 missed vs 0.0005 up to R=1340), so F1-F3 do not affect the pack's numbers. But the policy would fail on data whose root pairs tighten below the grid: my independent n=3 probe (FAM4) missed 64% of roots at 0.005, and even a 0.0005 scan was incomplete, leaving its deficit behaviour inconclusive. The universality of −(2π)^{−1/2} beyond the three checked sets therefore remains untested — consistent with the proposal's "conjecture" classification and the payload's honest "every data set checked" phrasing (instruction 3 honoured; I do not require a fourth family, and the payload's phrasing should be kept). Any future generalization claim would need a scan-completeness argument.

**F8 — Severity: minor (observation). Location: payload line 15.** "they hold for every n≥1": the numerical verification covers n=1,2 (divergence claims) and n=1,2,3 (uniform reductions). The n-independence rests on the structural mechanism (the zero-channel deficit and the 2n-vs-n density match are n-independent), which is sound, but the strictest reading bounds the verified instances. Acceptable as a scope statement; noted for the record.

No blocking findings: the reproduction pack is byte-identical, all controls fire, POST/anchor/label/byte mechanics all verify, and the central derivation is independently sound.

## Scope of what is established

**Proved/established (numerically, with positive controls, on the checked data):** the uniform analytic structure (a); the density match (b); the deficit identity on the three generic certified sets (c); the non-integrability of e^{−x}I_0(x) (d); the sqrt divergence C_ray(X) = −(2π)^{−1/2}√X + O(1) on those three sets; the log regime with constant dC/dlogX on the one checked sub-unit-channel set; the exact uniform reductions (plane identity, C(n,0), C(n,a)); the σ=0 sub-family convergence and second-order vanishing; the conventions' reproduction of the item-240 C4 n=2 closed form. **DERIVED (model-internal, bounded):** the certified root set does not determine the heat-trace constant via this representation on generic certified data — a representation-level obstruction, not a no-go theorem on the data class (no_gos_summary stays 56).

**Conditional:** "the obstruction belongs to the representation and not to the class" (continuity argument on the σ=0 family; claim #11). **Conjecture/mechanism:** the missing ingredient is the apex (radial) contribution in the sub-unit angular channel (claim #12, supported by the limit-circle record at L2267-2273, not derived); the universality of the coefficient beyond the three sets; the log-regime generality. **Not verified:** scout routes R2, R3 (leads only). **Open:** Problem B's original target — the per-ray area-response coefficient is not computed; T1, T2, T3 all undelivered; Problem B remains OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL, and any DERIVED status remains gated by Problem A and the Problem F map (ch17 L671-676).

**Still OPEN — relaxations that could favour the infrared / full-GR derivation, ranked (per the 2026-10-15 directive; consistent with the proposal's "Remaining open step" and the scout's ranking):**
1. **Apex-channel completion (positive-aimed; the direct repair; = scout R1, Krein/Falomir-Pisani radial bridge).** Determine the radial operator in each per-ray angular channel including the apex coupling, fix its self-adjoint extension for the limit-circle range 0 ≤ μ < 1, and compute the sub-unit-channel contribution to the heat-trace constant. Success criterion: finite C_ray on generic certified data reproducing (1/12)(1/n−n) at uniform data. Most promising — it is the named missing input and the published machinery (limit-circle theory) exists.
2. **Gelfand-Yaglom / zeta-determinant route (scout R3; lead only, not independently verified).** Compute the spectral determinant of the per-ray radial operator directly from the transfer matrix; the n=2 closed form makes the first non-uniform instance computable.
3. **Metric-graph heat trace (scout R2; lead only, not independently verified).** Cycle-graph representation with 2n jump vertices; combinatorial constant term.
4. Root analysis of tr Q = ±2 beyond n=2 (negative-aimed; KLP/Vertman caution; on the record, not proposed while 1-3 are open).
5. Per-ray analogue of the item-235 τ=1 imaginary-μ branch (negative-aimed; outside the registered no-go class; unresolved).

Within-core routes could relax the model-class hypotheses (jumping potentials, matrix fibre, Dirac sector) — named without originating that research.

## Recommended disposition

**Revise, then integrate.** The package is a genuine, well-supported redirection: it removes the Bessel-sum substitution as a route to clause T2 on the per-ray class and names the input that replaces it, with the mechanism verified on the checked data and the uniform reductions exact. It does not overclaim closure, does not touch any label, and keeps Problem B open. The single substantive defect (F1) is a mis-stated regime criterion contradicted by the proposal's own data; it is a wording correction, not a mathematical failure. After F1 (and the mechanical F2), the payload is ready for r2 certification and integration at ordinal 156.

**r2 requirements (explicit):**
- **R1 (content, required):** correct the two regime sentences per the snippet below; keep "the same on every data set checked" (the honest phrasing per instruction 3 — do not strengthen to universality).
- **R2 (mechanical, required):** fix "each to 10^{-11} or better" → "each to 1.5×10^{-11} or better" (F2).
- **R3 (optional):** sum-bound clarification μ_k ≥ 0 or a zero-channel clause (F3); fix the C9-ctrl label and the L2274-2278 → L2267-2273 citation slip in the records (F4, F5).
- **R4 (certification):** `payload_kit` guards with positive controls including escape-tail + backslash-survival (item-144 class; avoid the ledger ## 235 false-positive class).
- **R5 (certification):** GuardConfig adapted to THIS payload's distinct closer ("…which remains open.\r\n\r\n"; distinct from the items 237-240 closers).
- **R6 (certification):** out-of-repo compile certificate on the spliced file (rc, 0 undefined refs/cites, 0 overfull \hbox > 2pt vs baseline, page count, text probes).
- **R7 (certification):** splice accounting — re-verify the anchor byte-copy (period outside the paren) and the POST (1,375,806 B / `377ed4de…` / 7,033 CRLF) at integration; recompute if appH has moved (pin currently unchanged).
- **R8 (record hygiene):** JOURNAL append-only with old hashes recorded and a byte backup before the append.

## Corrected snippet

No new physics and no new assumptions; the corrections restate what the verification measured. Replace payload line 8's regime clause and line 13's second clause as follows.

**Line 8, from:**
```
When the root set carries no channel below \(\mu=1\), so that \(\operatorname{tr}M(0)\neq2\) and the zero angular channel of the uniform cone has no per-ray counterpart, the integral diverges, and the coefficient of the divergence is the same on every data set checked while the additive constant is data dependent:
```
**to:**
```
When the certified roots carry no channel near the bottom of the spectrum standing in for the uniform cone's zero angular channel — the three data sets checked have \(\operatorname{tr}M(0)\neq2\), smallest root \(\mu_{\min}\ge0.44\), and positive-root sum equal to the uniform sum minus its \(\mu=0\) term — the integral diverges, and the coefficient of the divergence is the same on every data set checked while the additive constant is data dependent:
```

**Line 13, from:**
```
Where the data do carry a channel below \(\mu=1\), that deficit is cancelled at leading order and a second, data-dependent logarithmic divergence remains, with \(\mathrm dC_{\mathrm{ray}}/\mathrm d\log X\) constant in \(X\), inherited from the displacement of the certified roots from the uniform lattice.
```
**to:**
```
Where the data do carry a channel close to \(\mu=0\) — the sub-family checked has \(\mu_{\min}=0.17\) — that deficit is cancelled at leading order and a second, data-dependent logarithmic divergence remains, with \(\mathrm dC_{\mathrm{ray}}/\mathrm d\log X\) constant in \(X\), inherited from the displacement of the certified roots from the uniform lattice.
```

**Line 14 (F2), from** "each to \(10^{-11}\) or better" **to** "each to \(1.5\times10^{-11}\) or better".

**Line 5/8 (F3, optional), from** `\sum_{\mu_k>0}` **and** "at a certified root \(\mu_k>0\)" **to** `\sum_{\mu_k\ge0}` **and** "at a certified root \(\mu_k\ge0\)" (immaterial for per-ray data; makes the uniform reduction follow from the same equation).

Verification artifacts kept for the author: my independent scripts are under `C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk241\` (`gk_independent.py`, `gk_fam4.py`, `gk_scan_check.py`, `gk_fam4b.py`); the researcher's margin-scan temp directory `C:\Users\redgi\AppData\Local\Temp\margin241r1\` remains for author cleanup. I ran no git write commands and no `build_check.py`/`make_digest.py`.
