All verification is complete. D2 vacuity confirmed (28 cases, 0 fires; the substantive index identity it *should* check does hold), and the dead-code comment mismatch confirmed. Here is the full review.

---

VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: first | OPEN: 0/0

## Verdict
The central claim — that the NAMCG doubling gluing carries the *continuity* transmission data `(τ,σ)=(1,0)`, `J=identity`, genuinely escaping the item-235 attractive obstruction (which needs `σ<0`) — is mathematically sound, honestly flagged as conditional on the Friedrichs-extension step, correctly scoped so that Problem B stays OPEN, and the payload is integrable (guards clean, compiles clean); the only findings are minor proposal-record polish.

## Source reading
Digest + targeted reads. `scratch/digest.md` reported `DIGEST CURRENT` (note: vacuous on this permanently-dirty tree; I re-hashed the pins myself). Pins confirmed before anchor-critical reads: `proposal-r1.md` = sha1 `f9f4aa1d150de6e0f2882a6378df36df7b8da4d8`, 29,695 B; `chapters/appH-microscopic-proofs.tex` = sha1 `8ca118bbfc619d7108e9ef59fb921ff98df044d9`, 1,357,581 B (matches post-item-235 splice); `verify236_r1.py` = `096dd3d7…`; `verify236_r1_output.txt` = `c49e5192…`. Full scan **not** required: this is proposed integration ordinal 151 (periodic full scan due at 153, not triggered), and the package changes no definition, assumption, scope statement or status passage (insert-only conditional paragraph; Problem B label untouched). Targeted full reads: the Problem-B ledger section and every passage it cites in appH (L2195–2294, L2345–2419, L2640–2689, L2710–2784, L2960–3074); ch17 Problem-B criterion (L121–137) and order/gating (L651–676); item-235 `proposal-r3.md` + `review-r2.md` in full; `reports/ledger.md` ## 235; `reports/graph/frontier.yaml` edge `B.nonblock-h2-identify-gluing-transmission-data`; `reports/sme-scout-20261218-0859.md` in full. No unreadable files.

## Claim under review
**Claim.** The NAMCG doubling gluing (G1 pairing identification + G2 coefficient doubling) produces, on the replica cover, the *continuity* transmission data `τ=1, σ=0` with `J=identity` at every ray — the unique member of the uniform item-235 family with trivial jump matrix — so the item-235 obstruction (τ=1, σ<0 ⟹ a negative angular mode ⟹ radial form unbounded below) does **not** apply; the angular spectrum is the free cone lattice `μ²=(k/n)²≥0` and the radial form is bounded below. This supplies Problem B's missing input (2) (which transmission data / operator domain the doubling produces) **without closing Problem B**. The identification is conditional on the Friedrichs-extension step (claim 3), which is load-bearing.

**Original target.** Problem B (non-block H² locality of the emergent operator). Status verbatim from the problem-ledger appendix (appH L2203–2205): *"Status: OPEN. Priority: CRITICAL PATH. Completion: PROGRAMME CONDITIONAL. The first-law identity is established, but the stationarity condition for the tensor block is not derived."* ch17 L671–676 gating: B becomes DERIVED only after Problem A. The item-235 scope sentence the proposal must respect (appH L2283–2284): the construction does *"not identify which transmission data the NAMCG doubling gluing produces."*

## Checks performed
**Directly verified:**
- **Pack re-run.** `python -I verify236_r1.py` → 17/17 PASS, exit 0, output byte-identical to the pinned `verify236_r1_output.txt`.
- **Off-default σ-sign probe (independent, my own script).** For `σ∈{−3.7,−0.037,−12.5,0,0.5,3.0}` solving the *true* equation `T(iν)=2`: the verdict (attractive root vs none) flips exactly with `sgn σ`; reproduces the researcher's roots (ν≈1.8607, 0.1091, 6.250000037; worst residual 5.96e-8). Confirms the D5 correction (solve `T(iν)=2` directly, not the tanh form) is right and that `σ=0` has **no** attractive root.
- **Pack teeth.** G-ctrl controls fire; a wrong-coefficient root is caught (residual 2.06 in the true equation); the D5 false-obstruction bug class is demonstrated (the tanh equation fires for σ>0 at ν≈0.427/1.525 where the true equation is silent) and the corrected equation is silent for σ≥0. Parameter ranges covered for A3/A4 (n=2..6), B1 (σ∈[−0.01,−6]), C1 (n=2,3,4), D1 (n=1..7); linear claims A5/E1/E2 sampled (analytic facts are linear, acceptable).
- **Bibliography.** All 6 records in `bib-insert-r1.bib` → `citecheck.py` = VERIFIED (existence/metadata). Krainer2021 independently confirmed by arXiv fetch (2107.01239, Thomas Krainer, math.AP, 2021, full title matches). The payload cites none of them (no `\cite`), so content-support is not load-bearing; the proposal's contextual literature statements defer to the scout's stated verification levels and are **not independently verified beyond that**.
- **Anchor / payload.** Anchor `\paragraph{Which first law is established (conditional; not closure).}` unique at appH L2288; payload is insert-only before it. Standalone compile of the payload (replicated preamble) → 0 Overfull \hbox, 0 undefined refs, 0 errors. `payload_kit.py selftest` → SELFTEST PASS (23 controls). `payload_kit.py` guards on the payload (CRLF, 1,887 B, 21 backslashes) with the **wrapped** closer `Problem~B remains open\r\nand PROGRAMME CONDITIONAL.\r\n\r\n` → **CLEAN**, all 22 positive controls CTRL-FIRED (bom, bare-lf, bare-cr, control-byte, double-blank, trailing-ws, label, display/inline/brace-balance, long-inline, non-ascii, start, closer, closer-count, closure-claim, process-language, new-label, escape-tail, inline-split, double-backslash-cmd, orphan-name).
- **Mathematics re-derived independently** (not relying on the researcher's characterization): at `(1,0)`, `T(μ)=2cos(μπ)`; branch equation `T(μ)=2cos(πk/n)` ⟺ `T_{2n}(T/2)=1` ⟺ `cos(2nμπ)=1` ⟺ `μ∈ℤ/n`, spectrum `{(k/n)²}≥0`; `T(iν)=2cosh(νπ)≥2` with equality only at ν=0, and branch targets ≤2, so no attractive root (ν=0 is the zero mode `μ²=0`, a masked boundary case is *not* hiding here); item-235 identity `(cosh2x−1)/sinh2x=tanh x` re-derived — obstruction needs `σ<0`, so `σ=0` escapes it; H¹ sections give trace matching `[u]=0` across rays (Fubini/AC: a jump puts a delta in the distributional derivative); the Friedrichs/`L²`-operator equation forces `[∂_n u]=0` (else a surface delta, not `L²`) ⟹ `J=identity` ⟹ `(τ,σ)=(1,0)`, unique in the family (F1); radial form bounded below since `λ=1/4−μ²≤1/4` (sharp Hardy; at `λ=1/4` form `=∫|g'|²≥0`, uniform over apex extensions); Dirac monodromy `−e^{2πin(±1/2)}=(−1)^{n+1}` (D1) matches appH ~L2404/~L2670.
- **Consistency with item 235.** The proposal does not misstate item-235: the obstruction is quoted as requiring `σ<0`, item-236's `σ=0` data genuinely sit outside it, and item-235 claim 16 ("which transmission data the NAMCG gluing produces", unresolved) is resolved *conditionally* here. The item-235 scope sentence stays accurate (the identification is conditional, not a closure).
- **Hard-rule compliance.** No status/priority/completion label change (Problem B verbatim status preserved; classification PROGRAMME-CONDITIONAL). No closure by scope (proposal explicitly states it does not close Problem B; ch17 L671–676 gating respected). Emergent spacetime preserved (data derived from the microscopic doubling, not a presupposed background metric). Derivation-first: the Friedrichs step is a new unproven input, so the result is labelled CONDITIONAL and its discharge is the named next step — correctly prioritized. Rules 6/7: claim types classified in the claim table (1,2,5,8,9 established; 3,4,6 conditional; 7 "established given 4"; 10 unresolved); no invented citations/numbers.

**Not independently verified (marked):** literature content-support (payload does not cite it); full-book splice certificate (the payload is self-contained — no `\ref`/`\cite`/long inline math — and the standalone compile + guards are clean; the full `build_check.py` splice cert is the integrator's job, as the proposal states).

## Findings
All minor; no blocking or major findings.

1. **Severity: minor — Location:** `verify236_r1.py` check **D2**. **Finding:** D2 is a tautology: it sets `order=abs(j/n+sgn*0.5)` (always ≥0) then tests `if order < -1e-12`, which can never fire (confirmed: 28 cases, 0 fires). It inflates the "17/17" count. **Reason:** same class as item-235 review R4 (vacuous check). The *substantive* content D2 should verify — the Dirac cone orders matching the index identity `|j/n±1/2| = |ℓ±(n−1)/2|/n` (appH ~L2670) — is true (I confirmed it holds) but is not what the code tests. **Required action (recommended, non-blocking):** replace with the index-identity check (snippet below) or delete D2 so the count is honest. Claim 5 is independently supported by the recorded Dirac gluings (appH L3044) and D1, so this does not undermine the result.

2. **Severity: minor — Location:** `verify236_r1.py` L264–265, `lambda_of`. **Finding:** dead code — never called (the script uses `lam`, L269, which is correct: `-(mu2-0.25)=1/4−μ²`). Its inline comment states `lambda = ... = 1/2 - mu^2`, contradicting the correct `1/4−μ²`. **Reason:** hygiene; a misleading comment on an uncalled helper. **Required action (recommended):** delete `lambda_of` or fix the comment to `1/4−μ²`.

3. **Severity: minor — Location:** proposal Results section headline ("is identified"; "the data are *determined* by the doubling construction…, not chosen"). **Finding:** the headline reads stronger than the conditional classification; the conditionality (claim 3, Friedrichs) is carried by the claim table, the payload scope sentence, and the PROGRAMME-CONDITIONAL classification, but not by the Results headline. **Reason:** the dispatch requires the result to be labelled CONDITIONAL where the Friedrichs extension is load-bearing; that requirement **is** met in the authoritative places, so this is a summary-wording tension, not an overclaim in the integrated text. **Required action (recommended):** add an explicit conditional marker to the headline, e.g. *"…is identified, given the stated form-domain (Friedrichs) hypothesis."*

4. **Severity: minor — Location:** payload closing vs. the immediately preceding item-235 payload closing (consecutive paragraphs in appH). **Finding:** both end with a near-identical scoped status sentence ("…Problem~B remains open and PROGRAMME CONDITIONAL."). **Reason:** this follows the section's one-scoped-status-sentence-per-conditional-paragraph convention, but the review methodology flags repeated closing status lines on consecutive paragraphs. **Required action (none required):** integrator should be aware; if the orchestrator prefers, vary the second closing's wording. Not blocking.

5. **Severity: minor — Location:** proposal documentation (no payload_kit guard run / compile certificate / payload byte-count convention recorded, unlike item-235) and Special-instructions text. **Finding:** the proposal does not record a `payload_kit` guard run or compile certificate, and its Special-instructions refer to "the single display `\(\tau=1,\sigma=0\)`" although the payload contains no display math (all inline). **Reason:** I supplied both myself (guards CLEAN with the wrapped closer; standalone compile 0 Overfull/0 errors), so the payload is integrable; the gap is documentation, and the "display" mention is cosmetic. **Required action (recommended):** record the guard run + certificate and the correct **wrapped-closer** `GuardConfig` (the contiguous docstring form would fail-closed); drop the "display" wording.

## Scope of what is established
**Proved / DERIVED (within the stated flat-cone model and the Friedrichs hypothesis):** given the recorded doubling structure (G1 pairing + G2 coefficient doubling) **and** the hypothesis that the one-loop operator is the Friedrichs extension of the doubled-coefficient form on H¹, the transmission data are `(τ,σ)=(1,0)`, `J=identity` — the unique uniform-family member with trivial jump matrix; the attractive `σ<0` uniform data are excluded; the angular spectrum is the free cone lattice `μ²=(k/n)²≥0`; the radial form is bounded below (`λ≤1/4`, uniform over apex extensions); the Dirac monodromy is `(-1)^{n+1}`. This is a derivation-grade **input** to Problem B's missing input (2), not a derivation of Problem B.

**Conditional:** the entire identification is conditional on claim 3 (Friedrichs extension = a standard replica-path-integral identification, but an *assumption* about the NAMCG path integral). It is correctly labelled conditional and classified PROGRAMME-CONDITIONAL.

**Open / still OPEN:** Problem B remains **OPEN** (verbatim status above). ch17 L671–676: B is DERIVED only after Problem A; this package does not touch that gating. The conditional step is not discharged.

**Ranked open avenues** (per the author directive; each correctly scoped, none penalized):
1. **Discharge the Friedrichs conditional (claim 3)** — establish from the matrix action that the one-loop operator is the Friedrichs extension on H¹. *Most promising:* it is the only avenue whose success criterion is positive derivation-grade data for the same named missing step (it would convert the conditional identification into an established one). Upstream of everything else here.
2. **Connection-sector transmission data** (index-dependent, outside the uniform scalar family) — needed for the full Problem-B input (2).
3. **Per-ray / non-uniform transmission data** — the uniform model class is a restriction; the scout's closing note warns any successful identification must produce `τ≠1` data or escape the uniform class.
4. **4D matrix-fibre lift** — the flat-cone identification must lift to the 4D derivation.
5. **Redirected polyhomogeneous expansion** — the item-235 no-go redirected this; bounded value for B.
6. **Dirac half of the locality assumption (L)** — separate from the scalar identification.

Avenues 1–3 are the ones that favour the infrared/full-GR derivation directly (1 first).

## Recommended disposition
**Integrate as-is at ordinal 151.** The payload is correct, honestly scoped, and integrable. Integrator notes (non-blocking): (a) use the **wrapped-closer** `payload_kit.GuardConfig` (`closer=b'Problem~B remains open\r\nand PROGRAMME CONDITIONAL.\r\n\r\n'`, `closer_token=b'Problem~B remains open'`) — the contiguous docstring form fails closed; (b) re-verify the anchor against the live tree at splice time (another chain may have moved L2288); (c) record payload byte counts (CRLF 1,887 B, 21 backslashes) and run `python scripts/payload_kit.py check_payload` on the final bytes; (d) run `python scripts/build_check.py` after splicing for the full-book right-margin certificate. No label change; no closure by scope. The five minor findings are proposal-record polish for the researcher to address opportunistically; none blocks integration.

## Corrected snippet
No corrected manuscript LaTeX is needed — the payload is correct as drafted. The only corrections below are to the proposal's verification script and summary wording (no new physics, no extra assumptions).

**Finding 1 — substantive D2 replacement** (verifies the Dirac cone-order index identity, appH ~L2670, instead of the tautology; needs no new physics):
```python
# D2 (substantive): Dirac cone orders |j/n +- 1/2| equal |ell +- (n-1)/2|/n  (appH ~L2670)
ok = True
for n in (2, 3, 5):
    for ell in range(-3, 4):
        for sgn in (+1, -1):
            j = ell - sgn * 0.5                    # j = ell -/+ 1/2
            lhs = abs(j / n + sgn * 0.5)
            rhs = abs(ell + sgn * (n - 1) / 2) / n
            if abs(lhs - rhs) > 1e-12:
                ok = False
check("D2", "Dirac cone-order index identity", ok)
```
(I confirmed this identity holds for the tested range, so the check has teeth and passes.)

**Finding 3 — Results headline tightening** (proposal text only):
> "The NAMCG doubling gluing is identified — given the stated form-domain (Friedrichs) hypothesis — as carrying the continuity transmission data `τ=1, σ=0`, `J=identity`; the data are determined by the doubling construction under that hypothesis, not chosen."

**Finding 2 — dead code:** delete `lambda_of` (L264–265) or correct its comment to `lambda = 1/4 - mu^2`.
