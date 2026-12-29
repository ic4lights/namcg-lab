<!-- ORCHESTRATOR PROVENANCE: transcribed verbatim on 2026-12-28 from the gatekeeper agent's
task-notification result (package 318-a-smooth-boundary-cut-growth, round 2, ordinal 229). The
gatekeeper agent is read-only (no write tools) and returns its review in the notification result,
so the orchestrator persists it here. The only transformation applied: HTML-escaped angle brackets
in the notification are restored to their literal characters. No content added, removed or reworded. -->

VERDICT: ACCEPT | MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0

## Verdict

The round-2 package closes all ten round-1 findings, and its one derivation-grade claim — that the item-228 four-fold closed form for `C_2` extends verbatim to the smooth (tanh) boundary-cut `Xi` — is correct under exactly the two hypotheses stated, which I re-derived by hand and confirmed numerically at six off-default lattice/width settings; the payload ships a green out-of-repo compile certificate, touches no status label, and is acceptable as-is.

## Source reading

**Digest + targeted reads.** No full scan performed and none claimed. Protocol 3(a) is **undischarged** (carried since ordinal 222/gk310; ledger item 228 records it as routed to the next gatekeeper item, and this item is the next one). I do not claim otherwise. The compact digest was used for navigation; every load-bearing passage was read from live bytes.

Files read in full: `proposal-r2.md` (546 lines), `review-r1.md`, `payload_318r2.tex` + `payload_318r2_src.tex`, `build_318r2.py` + output, `cert_318r2.py` + output, `r2_limit_318.py` + output, `r2_oddn_318.py` + output, `r2_growth_318.py` + output, `proposals/317-shale-closed-form-growth-control/review-r2.md` (L43 no-go class), the live-series ledger blocks `## 227` and `## 228` in `reports/ledger.md`, and the `A.omega-eps-smooth-boundary-cut` edge in `reports/graph/frontier.yaml` (L5409-5442).

Targeted reads of the manuscript: `chapters/appH-microscopic-proofs.tex` L8-31 (Problem A ledger entry), L3080-3160 (item-227 block L3089-3122, item-228 paragraph L3124-3145, anchor L3147), L3505-3516 (route (b) sub-problem 2); `chapters/ch17-agenda.tex` L386-390 and L410-414. Tree-wide grep sweeps for `tanh`, `smooth(ed) (region|profile|boundary|cut)`, `boundary profile`, and `sharp` in `chapters/*.tex` found no passage that treats a smooth region profile in the region-cut context and none that the insertion would contradict. No file was unreadable.

## Claim under review

**Round-2 claim (the package's only derivation-grade fact).** The item-228 four-fold closed form

`C_2 = ½[Tr(Ξ²) − Tr(Δ_Π^{1/2} Ξ Δ_Π^{-1/2} Ξ)] = ¼ Tr[(Ξ − Δ_Π^{1/2} Ξ Δ_Π^{-1/2})²] = ½(||Δ_Π^{1/4} Ξ Δ_Π^{-1/4}||_F² − ||Ξ||_F²) = ½ Σ_{i<k} (√λ_i−√λ_k)²/√(λ_iλ_k) |Ξ_ik|²`

applies to the smooth-cut `Ξ = [T, χ_s]`, `χ_s[y] = ½(1−tanh((y−n/2)/δ_s))`, `w[y] = −½(χ_s[y]−χ_s[y+m])`, `T[y,y+m]=T[y+m,y]=w[y]`, because its hypotheses are exactly real antisymmetry of `Ξ` and positive definiteness of `Δ_Π`; Richardson-verified to rel ≤ 3×10⁻⁹. Everything else is conditional/numerical growth data over the ranges computed.

**Original target.** `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.` (appH L16-17, verbatim; ch17 L388 `\emph{OPEN; CRITICAL PATH for the matrix-derived label.}`). The target edge's own success criterion, quoted verbatim from `reports/graph/frontier.yaml` L5411 (sourced from 317 proposal-r2 L397-400): *"a `C_2` that converges, or grows sub-polynomially, under refinement."* This package does not establish either convergence or sub-polynomial growth.

## Checks performed

**Reproduction pack — all five commands re-run independently, all byte-identical to the saved outputs.**

- `python scripts/payload_kit.py selftest` → `SELFTEST PASS (23 positive controls fired; splice/replace/bib invariants hold)`.
- `r2_limit_318.py`, `r2_oddn_318.py`, `r2_growth_318.py` → byte-identical outputs, `ALL CHECKS PASS`.
- `build_318r2.py` → byte-identical output: `custom guards: CLEAN`; `custom positive controls: 22 fired, 0 dead`; `payload guards: CLEAN` plus 22 `CTRL-FIRED` kit lines; S1-S7 PASS with mutating controls FIRED; payload rewritten byte-identically (confirmed with `cmp`). **0 dead controls** — the item-117 requirement holds.
- `cert_318r2.py` → **independently re-run, exit 0, output identical to the saved file**: `CERT_RESULT PASS`, rc=[0,0,0,0], 0 undefined references, 0 undefined citations, 0 multiply defined, **Overfull hbox total 0 / >2pt 0 / max 0.000pt**, 708 pages, 5/5 PDF probes present, `git diff --check` clean with the trailing-space control firing (rc=2), scratch trees removed. The margin check is absolute (0 total), so it satisfies the 2pt directive against any baseline.

**Pins re-hashed from live bytes at the end of the review** (the tree is permanently dirty, so `make_digest --check` carries no weight):

- PRE `chapters/appH-microscopic-proofs.tex`: sha256 `679206c9dc85d4ef31d0068d3dd9545720831b7805226496967c6229b1bbd51c`, 1,792,406 B, CRLF 10,772, bare LF 0, no BOM — **matches the recorded PRE pin and ledger item 228's POST pin**.
- Anchor: the full line `\paragraph{Overall sign of the tree-level transfer of the quartic term on a constant background (not closure).}` occurs **exactly once**, at L3147. The payload is not already present.
- Payload: sha256 `f9f0795541c36cf62fa8422caa054a9860719d3f9cb0cde3ca6d7590ae08c5ad`, 4,995 B, CRLF 20, bare LF 0, pure ASCII, no BOM, ends `\r\n\r\n`.
- Zero `\label`, `\ref`, `\eqref`, `\cite` in the payload; zero occurrences of `Status`, `Priority`, `Completion`, `CRITICAL`, `PROGRAMME`, `OPEN`; appH status census 11/11/11 unchanged by construction. `citecheck.py` and `label_index.py` are genuinely inapplicable (no bib change, no labels).

**Independent re-derivation of the central claim (my own algebra, not the researcher's).** With `O_ε = expm(εΞ) = 1 + εΞ + O(ε²)` and `Y := Δ_Π^{1/2} Ξ Δ_Π^{-1/2}`, the creation block is `β = ε(Ξ−Y)/2 + O(ε²)`, so `S(ε) = ε² Tr(Δ_Π^{1/2} βᵀ Δ_Π^{-1/2} β) + O(ε³)`. Setting `K = Y − Ξ` and using `Ξᵀ = −Ξ` gives `Kᵀ = Ξ − Δ_Π^{-1/2} Ξ Δ_Π^{1/2}`, hence `C_2 = ¼ Tr[(Δ_Π^{1/2}ΞΔ_Π^{-1/2} − Ξ)²]`; expanding gives `½[Tr Ξ² − Tr(Δ_Π^{1/2}ΞΔ_Π^{-1/2}Ξ)]`; with `A = Δ_Π^{1/4}ΞΔ_Π^{-1/4}` the conjugation form follows; in `Δ_Π`'s eigenbasis the spectral form follows. **All four forms confirmed. Sharpness of `1_R`, the projection property, crossing-pair locality and any bound on `||Ξ||` are not used** — the hypotheses are exactly real antisymmetry of `Ξ` and positive definiteness of `Δ_Π`, as the payload states.

**Independent numerical verification at off-default parameters** (my own code, importing nothing from the pack). Six settings — d=1 (n,m,δ_s) = (20,5,3.0), (40,7,0.7), (24,1,4.0), (18,3,1.0); d=2 (5,2,1.5), (6,2,0.8): all four closed forms agree to ≤5.3×10⁻¹⁴ relative; `S(ε)/ε²` converges monotonically to `C_2^{trace}` and the Richardson rel error drops 1.2×10⁻⁸ → 3.0×10⁻⁹ when ε halves, exactly the 4× expected of a first-order extrapolator's O(ε²) residual — a genuine ε→0 limit, not a fitted coincidence.

**Independent verification of the reflection/complement identities** at seven off-default (n,m,k) = (19,3,7), (20,5,7), (23,2,11), (26,4,9), (31,5,12), (40,7,17), (24,3,6): `max|Ξ − Ξ_complement| = 0.0` exactly; `max|Ξ' + RΞR| = 0.0` exactly; `max|R Δ_Π^{1/2} R − Δ_Π^{1/2}| ≤ 3.3×10⁻¹⁵`; `C_2(first k) = C_2(complement) = C_2(reflection) = C_2(n−k)` with worst relative spread 1.7×10⁻¹⁴. I also checked the algebraic premise: for the box Laplacian `RLR = L` exactly (tridiagonal(2,−1) is reversal-invariant and its diagonal is uniformly 2, corners included), and `R_total = kron(R,…,R)` commutes with `Δ_Π = kron(L,…,L)`. I additionally checked the positive-definiteness hypothesis is genuinely satisfied: min eigenvalue 2.68×10⁻¹ at n=5 down to 1.49×10⁻⁴ at n=256, always > 0.

**Independent band-fraction reproduction.** My own `W(r) = (1−√r)²/√r` computation reproduces every band number in the payload and script exactly (n=32 sharp 0.4127/0.4760/0.1113; δ_s=2 0.1960/0.6397/0.1643; δ_s=5 0.0039; n=128 sharp 0.5110/0.3670/0.1220; δ_s=2 0.2862/0.5343/0.1794; δ_s=5 0.2021/0.6041/0.1938; δ_s=n/4 0.6322 and 0.6703 at r≥0.1), the band sum normalises to 1, and the item-228 four-band statistic reproduces at n=64,m=6 → `0.492 0.390 0.102 0.016` and n=256,m=26 → `0.566 0.316 0.096 0.022`, matching ledger item 228's recorded 0.882 at both sizes.

**Independent extension of the "below sharp" claim beyond the tested rule.** The script asserts 0 violations only at b=0.1. I extended to b ∈ {0.05, 0.1, 0.2} × five δ_s rules (1, 2, 5, n/4, m) × n ∈ {16,…,256}: **0 violations in every family**. The payload's scoped statement is therefore supported beyond the separation rule the script tests. I also confirmed the IR share at δ_s=2 stays below the sharp value at *every* computed n (16, 24, 32, 48, 64, 96, 128), not just the printed ones.

**Construction consistency.** I verified that the payload's `Ξ = [T, χ_s]` with `T[y,y+m] = w[y]` gives `Ξ[y,y+m] = 2w[y]²`, which at δ_s→0 on a crossing pair gives `|Ξ| = 1/2` and `||Ξ||_F² = m/2` — exactly the area law item 228 records. The smooth construction therefore reduces to the recorded sharp case, which is a non-trivial internal consistency check the pack does not state and I performed.

**Literature.** No new or changed BibTeX entry; the payload contains no `\cite`. `citecheck.py` not run because there is nothing to check — recorded as "not applicable", not as "checked".

## Findings

No blocking and no major findings. Seven minor findings, **none requiring a payload edit**; the first four are record-level and belong in the ledger entry, not in the manuscript text.

**M1 — minor. Location:** `proposal-r2.md` Round-2 changes table, F4 row (and D6). **Finding:** the α values for b≠0.1 differ between review-r1 F4 and the r2 refit (δ_s=n/4: −0.683 → −0.240 at b=0.05, +0.218 → +0.134 at b=0.2; δ_s=m: +0.366 → +0.381, +0.016 → +0.029), while b=0.1 matches exactly (+0.096, −0.011). **Reason:** the r2 script saves `m = round(0.1n)`; r1 apparently used a different rounding (the two differ at n=16, 48, 96, 128). D6 records the discrepancy honestly and cites only saved numbers per rule 7, so nothing wrong is shipped — but two different numbers for "the same" measurement now exist in the record. **Required action:** none for the payload. The ledger entry for ordinal 229 should state that the r1 b≠0.1 α values are superseded by the r2 refit under the saved convention `m = round(0.1n)`, so a later integrator does not cite both as one measurement.

**M2 — minor. Location:** payload L15 (band sentence). **Finding:** the two δ_s=n/4 points are paired as one family, "for n=32,128", but `r2_growth_318.py` L108-111 hard-codes different separations: `(1, 32, 8, 8.0)` and `(1, 128, 13, 32.0)` — m=8 (=n/4) at n=32 against m=13 (=round(0.1n)) at n=128. **Reason:** the claim ("most weight at r≥0.1") is true at both points and the numbers are correct, but a reader who applies the only separation rule the payload states ("separation m proportional to n", L11) would compute m=3 at n=32 and not reproduce 0.63. **Required action:** none for the payload; the ledger entry must record both separations (m=8 at n=32; m=13 at n=128) so the pairing is not later read as a single-separation family.

**M3 — minor. Location:** payload L11 and L16. **Finding:** "rising with n at δ_s=2 from 0.018 to 0.48" and "that share grows with n (0.0013→0.29)" are trend statements over sequences that are not monotone. The δ_s=2 ratio is 0.0183 at n=16 and 0.0181 at n=24 (a 1% dip before the 26× rise); the IR share dips from 0.3008 at n=64 to 0.2428 at n=96. **Reason:** the parenthetical endpoints are accurate and the trends are real, so nothing is overstated in substance; but the payload is explicit about non-monotonicity at L12 ("the sequence is not monotone") and silent here. **Required action:** none. Optional one-word tightening if the author ever revisits the paragraph ("rises overall with n", "grows overall with n"); I do not require it and the integrator should not apply it, since the accepted text must be exactly the payload.

**M4 — minor. Location:** payload L7. **Finding:** "flat in δ_s down to 10⁻⁴" reports only the lower end of the tested range. `r2_limit_318.py` L164 tests `ds in (1e-2, 1e-3, 1e-4)` — three points on [10⁻⁴, 10⁻²]. **Reason:** flatness is not tested above 10⁻², where the profile is manifestly different; a reader could extrapolate. L10's global hedge ("over the ranges computed") covers it. **Required action:** none. Optional: "flat in δ_s over the computed range 10⁻⁴ to 10⁻²".

**M5 — minor. Location:** payload L8, reflection clause. **Finding:** "the reflection y↦n−1−y conjugates Ξ to −RΞR with R commuting with Δ_Π" is exact for the box Laplacian but is a property of that operator, not of a general positive-definite Δ_Π; the payload states it without that qualification. **Reason:** the sentence describes the computed lattices, and I verified `RLR = L` algebraically and `RD^{1/2}R − D^{1/2} ≤ 3.3×10⁻¹⁵` numerically, so it is true where it is made. **Required action:** none. Recorded so a future move to a non-box regulator re-checks it.

**M6 — minor (attribution note, no action). Location:** payload L4. **Finding:** the payload attributes both relaxed clauses to "the no-cancellation statement of that paragraph". Clause 1 (projection) is in that paragraph's own hypothesis, `Ξ=[T_κ,1_R]` at appH L3126; clause 2 (crossing-pair support) is written in the *preceding* paragraph at appH L3112-3113, and reaches L3143 only through its referent "the ε² growth recorded above". **Reason:** the attribution is accurate under the natural reading, and the statement is conservative in the direction review-r1 F10 required (it places the construction *outside* the class, weakening nothing). **Required action:** none. Recorded as a referent-fragility note in the ledger style of item 228's F12, so a re-order is caught.

**M7 — minor (planning record, not manuscript). Location:** `reports/graph/frontier.yaml` L5409-5442. **Finding:** the edge `A.omega-eps-smooth-boundary-cut` is recorded `state: untried`, but it has now been tried and its `requires_symbols` first clause ("the C_2 closed form of item 228 evaluated for that cut") is discharged, while the second ("a bound or a sub-polynomial growth under refinement") is not. **Required action:** route to the orchestrator/pathfinder to record a partial advance; this is a planning record, carries no status label, and is not a gatekeeper correction. The proposal itself correctly leaves the target OPEN.

## Prior findings re-verification (F1-F10)

| # | r1 severity | Status at r2 | Key check I performed |
|---|---|---|---|
| F1 | major | **Addressed** | Payload L6-L8 reclassifies the δ_s→0 limit and states the 35.7% even-n deficit, the boundary-site value 1/2, and the odd-n identity. Real limit control present with teeth: `PC-B 'limit equals sharp' control fires on genuine even-n limit: True`. I reproduced the deficit (0.3570; C_2 0.2771923 vs sharp 0.4311107), confirmed exactly one site differs at δ_s=10⁻⁴, confirmed odd-n agreement (2.2×10⁻¹⁵, 2.0×10⁻¹⁵) and re-derived the complement/reflection identity exactly at seven off-default (n,m,k). The reclassification is correct: the odd-n agreement genuinely *is* the identity. |
| F2 | major | **Addressed** | Payload L3 names the lattice-site convention explicitly (δ_s/n→0; δ_s∝n is fixed physical width). L11 states the smaller-C_2 fact at every computed n through 256 with ratios; L13 states the larger fitted exponent. Both facts appear together. I independently confirmed 0 violations of C_2^{smooth} < C_2^{sharp} across b ∈ {0.05,0.1,0.2} and all five δ_s rules through n=256, and the quoted ratios (0.018→0.4786; ≤8.2×10⁻⁴ at δ_s=n/4; ~10⁻² at δ_s=m). |
| F3 | major | **Addressed** | The mechanism paragraph is dropped, not reclassified; payload L15-L16 carries the band data and says explicitly "whether this distribution controls the fitted exponent is not established". "One lattice site" is replaced by the area law m/2 (L17); "low-frequency part" is gone. "Derivation-grade" is on the FORBID guard list and is claimed only for the closed-form extension. I reproduced every band number with my own code and the item-228 two-band statistic exactly. |
| F4 | major | **Addressed** | Payload L12 uses review-r1's required wording essentially verbatim, including the b-dependence (−0.24, −0.01, +0.13) and "the sequence is not monotone". "Essentially constant" is on the FORBID list and absent. I confirmed the non-monotone sequence and the sign flip with b. The b≠0.1 convention discrepancy is recorded, not hidden (D6) — see M1. |
| F5 | major | **Addressed** | Payload L11 scopes the growth claim to "(d=1, n≤256, separation m proportional to n)"; L14 states the d=2 reversal (sharp +1.82 against +1.04 and +1.34) with the clamped-separation caveat ("separation clamped to one lattice site over 5≤n≤8, where the physical separation decreases"). I verified all six numbers against the script. The direction claim is correct: at δ_s=2 the exponent rises above sharp in d=1 (+2.21 vs +0.5) and falls below it in d=2 (+1.34 vs +1.82). |
| F6 | minor | **Addressed** | `C2_spec` now uses prefactor 0.25 for the i<k sum, matches `C2_trace` to 7.7×10⁻¹⁶, `C2_spec(0.5)/C2_trace = 2.000000`, the r1 artifact 0.862221 is explicitly reproduced and explained as the 0.5-over-all reading, and PC-C/PC-E fire. r1 scripts left untouched (D4), so my byte-identical reproduction of them still holds. |
| F7 | minor | **Addressed** | Payload L17 qualifies by regime ("reduced by an order of magnitude only for δ_s≳m") and records the n-dependence (0.046→4.67 over 16≤n≤128, faster than sharp, remaining below it). I confirmed the sharp area law m/2 exactly at n=32,64,128,256, the ratios at n=64,m=6 (0.8304/0.6944/0.4106/0.0463) and that the smooth norm stays below sharp at all four computed n. |
| F8 | minor | **Addressed** | Payload L18 makes the tension conditional ("conditional on the dictionary consuming only sharp regions, which is not established"); "resolvable" is on the FORBID list. I re-read appH L3505-3516 in full: route (b) sub-problem 2 asks for an error-controlled identification of the K_₀-generated inclusion with H_D of a causal diamond or with U_ent[I(A:B)], and states no exclusion of smoothed regions. The conditional premise is correct. |
| F9 | minor | **Addressed** | The target's own criterion is quoted verbatim in the proposal (L50, L84-86) and cross-checked against `frontier.yaml` L5411: "a `C_2` that converges, or grows sub-polynomially, under refinement". Payload L12 uses exactly that language and denies establishing it. The parent edge's criterion is not used as the target's. |
| F10 | minor | **Addressed** | Payload L4-L5 states **both** relaxed clauses with measured values (max|χ_s²−χ_s| = 1/4, measured 0.250000; w nonzero on all n−m pairs, measured 29 vs 3 at n=32,m=3) and states "The class and its statement are unchanged, and nothing below extends, weakens or closes it". A FORBID guard `(?i)clos\w*\s+Problem~?A` makes any closure wording unbuildable. I verified both measured values independently. See M6 for the attribution note. |

No prior finding was reopened, and no earlier finding was converted into a new one.

## Payload and certificate verdict — integration note

**The payload is acceptable as-is. No edit is required, and no edit should be made.** The accepted text is exactly `proposals/318-a-smooth-boundary-cut-growth/payload_318r2.tex`, spliced immediately before the unique anchor.

- **Anchor:** the full line `\paragraph{Overall sign of the tree-level transfer of the quartic term on a constant background (not closure).}` at `chapters/appH-microscopic-proofs.tex` L3147, occurring exactly once (verified from live bytes at the end of this review). The proposal's instruction (vi) is correct: use the full line, not review-r1's prefix quote.
- **Expected PRE pin:** sha256 `679206c9dc85d4ef31d0068d3dd9545720831b7805226496967c6229b1bbd51c`, 1,792,406 B, CRLF 10,772, bare LF 0, no BOM.
- **Expected payload pin:** sha256 `f9f0795541c36cf62fa8422caa054a9860719d3f9cb0cde3ca6d7590ae08c5ad`, 4,995 B, CRLF 20, pure ASCII, no BOM, ends `\r\n\r\n`.
- **Expected POST pin (verify after splice):** sha256 `5be30a0035bd9fbe4273b8cfdeb64edf296c691954a805bcd52b66d70e221a2a`, **1,797,401 B**, delta **+4,995** (pure insertion, 0 deletions), 10,793 lines (+20), paragraph blocks 298 → 299. Payload at POST L3147-3166; anchor moves to POST L3167. The referent paragraph ("the paragraph on the closed form of the first-order mean number", item 228) sits at POST L3124-3146, immediately before the payload, so the backwards reference is correct.
- **Certificate:** `CERT_RESULT PASS`, rc=[0,0,0,0], 0 undefined refs/citations, 0 multiply defined, **0 Overfull hbox (max 0.000pt)**, 708 pages, 5/5 probes, `git diff --check` clean.
- **Labels:** the payload adds no `\label`, `\ref`, `\eqref` or `\cite`; `bib/` is untouched; appH status census stays 11/11/11.
- **No label change:** the payload contains zero occurrences of `Status`, `Priority`, `Completion`, `CRITICAL`, `PROGRAMME` or `OPEN`. It changes, adds and removes **no** status, priority or completion classification, and it does not claim Problem A is closed — its closer is "closes nothing in Problem~A." **Problem A stays `Status: OPEN. Priority: CRITICAL PATH for the matrix-derived label. Completion: PROGRAMME CONDITIONAL.`** (appH L16-17; ch17 L388 unchanged). Spacetime and the metric remain emergent; the package touches neither.

## Scope of what is established

**DERIVED (established identities, unconditional within their stated hypotheses).**
1. The item-228 four-fold closed form for `C_2` extends verbatim to the smooth-cut `Ξ = [T, χ_s]`, because its hypotheses are exactly real antisymmetry of `Ξ` and positive definiteness of `Δ_Π`. Re-derived by hand and confirmed numerically at six off-default settings to ≤5.3×10⁻¹⁴, with Richardson convergence at the expected O(ε²) rate. This is the package's only derivation-grade fact and the object any bound or convergence proof for a smooth cut must start from.
2. Exact structural identities on the computed lattices: the complement profile leaves `Ξ` invariant exactly; `Ξ' = −RΞR`; `R` commutes with the box Laplacian exactly; hence `C_2(first k) = C_2(first n−k)`. The odd-`n` agreement between the smooth limit and the sharp cut is therefore an identity, not a numerical coincidence.

**CONDITIONAL / NUMERICAL (ranges computed only).** All growth data: `C_2^{smooth} < C_2^{sharp}` at every computed d=1 size through n=256 with m ∝ n (verified by me across three separation rules and five width rules); fitted exponents (including the near-zero δ_s=n/4 value at b=0.1, which is a 7-point fit on a non-monotone sequence and whose sign moves with b); the d=2 reversal, which carries the clamped-separation caveat (m=1 over 5≤n≤8); band fractions; the area-law reduction regime δ_s ≳ m; the 35.7% even-`n` deficit. No bound, no convergence, no sub-polynomial growth, no mechanism.

**NOT ESTABLISHED.** The causal link between the spectral distribution over eigenvalue ratios and the fitted exponent (the payload says so explicitly). Whether the dictionary consumes only sharp regions (appH L3505-3516 states no exclusion, so the tension is conditional). The continuum limit of the sum. `b_2 ≠ 0`. Orders beyond first in ε.

**OPEN, and the target is unchanged.** "A `C_2` that converges, or grows sub-polynomially, under refinement" for the smooth cut — or a derivation that it does not — remains open. This package supplies derivation-grade data for the named target and discharges the first clause of the frontier edge's `requires_symbols`, not the edge itself. Problem A is PROGRAMME-CONDITIONAL here and stays OPEN.

**Relaxations that could still favour the infrared / full-GR derivation, ranked (my ranking, consistent with ledger item 228 and the proposal's own list):**
1. **Compact-support profile at fixed physical width** (δ_s = cn with χ exactly 1 away from the boundary and exactly 0 beyond a thin collar). Most promising: it removes the global-ramp 35.7% deficit by construction, keeps the physical-width scaling the data associates with α≈0, and — because the closed form transfers verbatim to any real antisymmetric `Ξ=[T,χ]` — needs no new closed-form work, only the Richardson check and a growth run.
2. **Resolve which regions the dictionary actually consumes** (appH L3505-3516). Gating rather than a derivation, but decisive in one direction: if smoothed regions are admissible, avenue 1 becomes the sharp attack; if not, the cut-profile clause is closed off.
3. **The observable clause** (relative entropy, covariance, or `U_ent[I(A:B)]` instead of the mean number). Independent object; the rank-2 frontier edge here is blocked on "a source statement of which observable the dictionary actually consumes", which is the same missing input as avenue 2.
4. **Cancellation at O(ε³) or beyond first order.** Not in the proposal's ranked list but recorded at ledger item 228 as avenue 2 and not excluded by this package; the item-228 C3 control's 0.528% deviation is direct evidence of genuine higher-order terms, so this is a concrete handle rather than a speculation.
5. **A different regulator Δ_Π.** The only route that could turn the spectral-distribution observation into a theorem in either direction; highest cost. The band fractions are the input it would re-measure.
6. **Extending the no-go class.** Deprioritized, and correctly so: this package does not revive it, and under the derivation-first dispatch priority it is the weakest use of effort while 1-5 are open.

Within-core relaxations worth naming for the loop (not originated here): avenue 1 relaxes the *cut* hypothesis while keeping every algebraic hypothesis of the closed form intact; avenue 5 relaxes the *regulator* hypothesis, which is the only one whose relaxation could change the closed form's spectral content rather than just the weight pattern.

## Recommended disposition

**Integrate as-is.** Splice `payload_318r2.tex` before the unique anchor at appH L3147 with no textual change; verify the POST pin `5be30a00…` / 1,797,401 B / +4,995 B before and after; run `scripts/build_check.py` and confirm 0 Overfull hbox above 2pt. Carry findings M1, M2 and M6 into the ledger entry for ordinal 229 (superseded α values, the two band separations, the referent note) and route M7 to the orchestrator/pathfinder. Do not apply M3-M5 to the payload.

Counters for the ledger: accepted = 3 (ordinals 227, 228, 229); no label change; no author decision needed; no milestone trigger fired (I checked M1-M5 of `MILESTONE.md` independently: no step derived, no new no-go, no prior accepted claim found wrong, no status/priority/completion proposal, no structural or scope change). No `BREAKTHROUGH`: the closed-form extension is a genuine but bounded application of an established identity to a new cut profile; it derives no critical-path step, warrants no label change, and does not materially change what the infrared or full-GR derivation can achieve.

**Protocol 3(a) remains undischarged** and is routed forward to the next gatekeeper item. The structural issue the author was flagged at ledger item 228 stands: a literal 30-file scan (~2.23 MB, ~620k tokens) is not achievable inside one review context, and the substitute (targeted full reads of every affected passage plus tree-wide contradiction greps, stated explicitly in each review) is what was done here.

## Corrected snippet

**None required.** The payload is accepted byte-for-byte as written. For the record only, and explicitly *not* to be applied by the integrator, the three optional tightenings that would address M3, M4 and M5 without new physics or new assumptions are:

- L7: `flat in \(\delta_s\) down to \(10^{-4}\)` → `flat in \(\delta_s\) over the computed range \(10^{-4}\) to \(10^{-2}\)`
- L11 / L16: `rising with \(n\)` / `grows with \(n\)` → `rises overall with \(n\)` / `grows overall with \(n\)`
- L8: `with \(R\) commuting with \(\Delta_\Pi\)` → `with \(R\) commuting with the box \(\Delta_\Pi\) used here`

Each is a precision edit to already-true statements; none changes a claim, a hypothesis or a scope limit.